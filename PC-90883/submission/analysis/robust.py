"""How much does the gain depend on details of the simulation? The same validation events with worse measurements, given to both trained networks (diagnosis only, nothing is trained or chosen).

  python robust.py --networks FOLDER --seed K --reference FOLDER --reference-seed R --out DIR [--groups 2] [--device cpu] [--only name ...]

Every change is made on the raw input columns of the file, so that both prediction programs (used unchanged) see the same worse event:
  momentum      extra error of 0.3% on every track momentum (the resolution of simulated tracks is about 0.4-0.5%, so about 20% worse)
  impact        extra error of 0.66 times the nominal resolution on the impact parameter of every track, across the beam and along it (20% worse)
  calibration   all log-likelihood ratios of the identification multiplied with 0.8 (another calibration of the 160 columns; the information stays)
  swapped       3% of the tracks get the identification values of another track (of any event) with similar momentum and polar angle: a real loss of information
  photons       extra error of 2% on every cluster energy
  lost          2% of the tracks and 5% of the clusters removed at random
  all           all of these together
The number of events per setting is 102,400 times --groups. Random numbers: fixed seed 4242."""
import argparse, json, os, subprocess, sys, time
sys.path.insert(0, '/workspace/final'); sys.path.insert(0, os.environ.get('TASK_DIR', '/task'))
import numpy as np, pyarrow as pa, pyarrow.parquet as pq
import features as F
import check

VAL = '/data/TFlaT_validation_samples.parquet'
at = {k: i for i, k in enumerate(F.TV)}


def lab(T):
    p = T[..., at['useCMSFrame(p)']]
    return F.to_lab(F.vectors(p, T[..., at['useCMSFrame(cosTheta)']], T[..., at['useCMSFrame(phi)']]), np.sqrt(p * p + F.MPI ** 2))


def sigmoid(x):
    return np.where(x > 0, 1 / (1 + np.exp(-np.abs(x))), np.exp(-np.abs(x)) / (1 + np.exp(-np.abs(x))))


def momentum(T, C, E, rng, size=0.003):
    f = np.where(T[..., 1] > 0, 1 + size * rng.standard_normal(T.shape[:2]), 1)
    T[..., 1] *= f; T[..., at['clusterEoP']] /= f


def impact(T, C, E, rng, size=0.66):
    real = T[..., 1] > 0; L = lab(T); pt, p = np.hypot(L[..., 0], L[..., 1]), np.sqrt((L ** 2).sum(-1))
    beta = p / np.sqrt(p * p + F.MPI ** 2); s = 1 / np.maximum(p * beta * (pt / np.maximum(p, 1e-9)) ** 1.5, 1e-3)
    sd = np.sqrt(15e-4 ** 2 + (np.where(T[..., at['nPXDHits/2']] > 0, 21e-4, 75e-4) * s) ** 2)            # cm, as in data.py
    n = np.stack([-L[..., 1], L[..., 0]], -1) / np.maximum(pt, 1e-9)[..., None]                               # across the track, in the transverse plane
    e = (size * sd * rng.standard_normal(sd.shape))[..., None] * n; z = size * sd / np.maximum(pt / np.maximum(p, 1e-9), 0.05) * rng.standard_normal(sd.shape)
    d = np.concatenate([e, z[..., None]], -1); d = (d - d[:, :1]) * real[..., None]
    T[..., at['dxdiff']:at['dzdiff'] + 1] += d


def calibration(T, C, E, rng, size=0.8):
    q = T[..., 4:9]; w = np.where(q > 0, np.maximum(q, 1e-300) ** size, 0); s, s0 = w.sum(-1, keepdims=True), q.sum(-1, keepdims=True)
    T[..., 4:9] = np.where(s > 0, w / np.where(s > 0, s, 1) * s0, 0)
    for d in ('TOP', 'ARICH'):
        a, b = at[f'pidPairProbabilityExpert(321, 211, {d})'], at[f'pidPairProbabilityExpert(211, 321, {d})']
        miss = (T[..., a] == 0) & (T[..., b] == 0); x = size * F.lnratio(T[..., a], T[..., b], 700.0)
        T[..., a], T[..., b] = np.where(miss, 0, sigmoid(x)), np.where(miss, 0, sigmoid(-x))
    for k in at:
        if k.startswith('pidPair') and not (('321' in k) and ('TOP' in k or 'ARICH' in k)):
            q = T[..., at[k]]; T[..., at[k]] = np.where(q == 0, 0, sigmoid(size * F.lnratio(q, 1 - q, 700.0)))


def swapped(T, C, E, rng, share=0.03, near=100):
    ids = [i for k, i in at.items() if k.endswith('ID') or k.startswith('pidPair')]; assert len(ids) == 16
    ev, tr = np.nonzero(T[..., 1] > 0); L = lab(T)[ev, tr]; p = np.sqrt((L ** 2).sum(-1)); o = np.lexsort((p, np.digitize(L[:, 2] / p, np.linspace(-1, 1, 21))))       # neighbours in this order: same bin of the polar angle, similar momentum
    values = T[ev, tr][:, ids]; pos = np.flatnonzero(rng.random(len(o)) < share); donor = np.clip(pos + rng.integers(1, near + 1, len(pos)) * rng.choice([-1, 1], len(pos)), 0, len(o) - 1)
    T[ev[o[pos], None], tr[o[pos], None], ids] = values[o[donor]]


def photons(T, C, E, rng, size=0.02):
    C[..., 0] *= np.where(C[..., 0] > 0, 1 + size * rng.standard_normal(C.shape[:2]), 1)


def lost(T, C, E, rng, tracks=0.02, clusters=0.05):
    real, rc = T[..., 1] > 0, C[..., 0] > 0
    keep = real & (rng.random(real.shape) > tracks); keep |= real & ~keep.any(1)[:, None]                     # an event keeps at least one track
    kc = rc & (rng.random(rc.shape) > clusters)
    E[:, 1] -= (real & ~keep).sum(1) / 6; E[:, 0] -= (rc & ~kc).sum(1) / 8
    for A, k in ((T, keep), (C, kc)):
        o = np.argsort(~k, axis=1, kind='stable'); A[:] = np.take_along_axis(A * k[..., None], o[..., None], 1)
    a, b = at['dxdiff'], at['dzdiff'] + 1; T[..., a:b] -= T[:, :1, a:b] * (T[..., 1] > 0)[..., None]          # positions relative to the track that is the first one now


def pt_sum(T):
    """Sum of the lab pT of all tracks but the first one: this is what the column ptTracksRoe holds."""
    L = lab(T); return (np.hypot(L[..., 0], L[..., 1]) * (T[..., 1] > 0))[:, 1:].sum(1)


def changed(X, functions, rng):
    T, C, E = X[:, :270].reshape(-1, 10, 27).copy(), X[:, 270:390].reshape(-1, 20, 6).copy(), X[:, 390:].copy(); s = pt_sum(T)
    for h in functions: h(T, C, E, rng)
    if functions: E[:, 4] += pt_sum(T) - s
    return np.concatenate([T.reshape(len(X), -1), C.reshape(len(X), -1), E], 1)


SETTINGS = {'unchanged': [], 'momentum': [momentum], 'impact': [impact], 'calibration': [calibration], 'swapped': [swapped], 'photons': [photons], 'lost': [lost], 'all': [lost, momentum, impact, calibration, swapped, photons]}


def write(path, groups, functions):
    f = pq.ParquetFile(VAL); cols = F.names(); rng = np.random.default_rng(4242); w, y = None, []
    for g in range(groups):
        t = f.read_row_group(g, columns=cols + ['qrCombined']); X = np.stack([t[k].to_numpy() for k in cols], 1).astype(np.float64)
        Z = changed(X, functions, rng); assert np.isfinite(Z).all()
        u = pa.table({k: Z[:, i] for i, k in enumerate(cols)}); w = w or pq.ParquetWriter(path, u.schema); w.write_table(u, row_group_size=len(X)); y.append(t['qrCombined'].to_numpy())
    w.close(); return np.concatenate(y).astype(np.uint8)


def psi(qr, y):
    """eps of section 7.1 and the contribution of every event to it (for paired errors)."""
    t = 2.0 * y - 1; r = np.abs(qr); b = np.digitize(r, [0.1, 0.25, 0.45, 0.6, 0.725, 0.875]); q = np.sign(qr)
    n = np.bincount(b, minlength=7); D = np.bincount(b, q * t, 7) / np.maximum(n, 1); s = D[b] * np.abs(D[b]) + 2 * np.abs(D[b]) * (q * t - D[b])
    return float((n * D * np.abs(D)).sum() / len(y)), s


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--networks', required=True); ap.add_argument('--seed', required=True); ap.add_argument('--reference', required=True); ap.add_argument('--reference-seed', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--groups', type=int, default=2); ap.add_argument('--device', default='cpu'); ap.add_argument('--only', nargs='*', default=list(SETTINGS)); a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True); env = dict(os.environ, OMP_NUM_THREADS='10', TF_CPP_MIN_LOG_LEVEL='3', **({'CUDA_VISIBLE_DEVICES': '-1'} if a.device == 'cpu' else {})); rows, base = {}, None
    for name in a.only:
        start = time.time(); p = os.path.join(a.out, name + '.parquet'); y = write(p, a.groups, SETTINGS[name]); q = []
        for prog, folder, seed in (('/workspace/final/predict.py', a.networks, a.seed), ('/workspace/reference_tflat/predict_reference.py', a.reference, a.reference_seed)):
            o = p.replace('.parquet', '_qr.parquet'); cmd = [sys.executable, '-W', 'ignore', prog, '--data', p, '--seed', seed, '--out', o, '--networks', folder] + (['--device', a.device] if 'final' in prog else [])
            r = subprocess.run(cmd, env=env, capture_output=True, text=True); assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-3000:]
            u = pq.read_table(o); q.append(u['qr'].to_numpy()); os.remove(o)
        os.remove(p); (e1, s1), (e2, s2) = psi(q[0], y), psi(q[1], y); base = base or (e1, e2, s1, s2); N = len(y)
        err = lambda s, s0, e, e0: float(np.std(s / e0 - s0 * e / e0 ** 2) / N ** .5)          # noqa: E731  paired error of e/e0
        z = s1 / e2 - s2 * e1 / e2 ** 2; z0 = base[2] / base[1] - base[3] * base[0] / base[1] ** 2
        rows[name] = dict(method=e1, reference=e2, gain=100 * (e1 / e2 - 1), gain_error=100 * float(np.std(z) / N ** .5), gain_change=100 * (e1 / e2 - base[0] / base[1]), gain_change_error=100 * float(np.std(z - z0) / N ** .5),
                          method_change=100 * (e1 / base[0] - 1), method_change_error=100 * err(s1, base[2], e1, base[0]), reference_change=100 * (e2 / base[1] - 1), reference_change_error=100 * err(s2, base[3], e2, base[1]), events=N)
        r = rows[name]; print(f"{name:15s} method {e1:.4f} ({r['method_change']:+.2f} +- {r['method_change_error']:.2f}%)  TFlaT {e2:.4f} ({r['reference_change']:+.2f} +- {r['reference_change_error']:.2f}%)  gain {r['gain']:+.2f} +- {r['gain_error']:.2f}%, change {r['gain_change']:+.2f} +- {r['gain_change_error']:.2f}  [{time.time() - start:.0f} s]", flush=True)
        json.dump({'seed': int(a.seed), 'reference_seed': int(a.reference_seed), 'rows': rows}, open(os.path.join(a.out, 'robust.json'), 'w'), indent=1)
