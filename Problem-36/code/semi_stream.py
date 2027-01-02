"""fresh random designs in the semi-ghost landscape (limit on between small coils only), exploration engine with successive halving: 384 designs are in work all the time, 20 iterations per call; a design above the threshold of its age is dropped
and the place filled with a new one.  No earlier result is used: the start designs come from founders.py (half: random class of coil types; half: generic mixtures), or from classgen.py for the classes given, or from skeleton.py ("skel", "skel2", "skel4", "skel6", "skel5", "skel5:AB": only the kinds A and B), or from semi_hop.py ("hop:<parents.npz>"), or from a complete list ("cross:<list.npz>", semi_cross.py; ends with the list), or from semi_mix.py ("mix:giants:<list.npz>", "mix:twins:<list.npz>").
CUDA_VISIBLE_DEVICES=g python semi_stream.py OUT SEED HOURS [CLASS;CLASS;...]       e.g. "1,1 1,1 0,0 0,0;1,1 1,0 0,0 0,0"
KNOWN=file (x, phi): designs that arrive near one of these minima leave (counted in log.jsonl, key hits).   TH=age:value,...  thresholds (TH=none N: no thresholds, N designs to age 500, traces kept: calibration).   OUT/pass.npz: x, F, src ('<out>:<seed>:<index>'), kind; OUT/log.jsonl: counters.  Restart continues with the next index."""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
NS, FREE, B, NW = 20, -1, int(os.environ.get('B', '384')), int(os.environ.get('NW', '4'))
CAL = os.environ.get('TH', '').startswith('none'); NCAL = int(os.environ['TH'].split()[1]) if CAL else 0
TH = {500: 1e9} if CAL else {int(a): float(b) for a, b in (q.split(':') for q in os.environ.get('TH', '20:-4.5,40:-10.5,60:-12.5,100:-15,140:-16.5,200:-18.3,300:-19.8,400:-20.6,500:-21.1,600:-21.4').split(','))}; LAST = max(TH)


def worker(seed, w, nw, first, cls, q):
    import founders, skeleton, semi_hop, semi_cross, semi_mix; mix = cls[0].split(':') if cls and cls[0].startswith('mix:') else None; hop = cls[0][4:] if cls and cls[0].startswith('hop:') else None; cross = cls[0][6:] if cls and cls[0].startswith('cross:') else None; i = first + (w - first) % nw; L = []; skel = cls in (['skel'], ['skel2'], ['skel4'], ['skel6']) or len(cls) == 1 and cls[0].startswith('skel5')
    while True:
        if cross and semi_cross.make(i, cross) is None: q.put(L); q.put(None); return          # end of the list
        try: x, s = semi_mix.make(seed, i, mix[1], mix[2]) if mix else semi_cross.make(i, cross) if cross else semi_hop.make(seed, i, hop) if hop else (skeleton.make4(seed, i) if cls == ['skel4'] else skeleton.make6(seed, i) if cls == ['skel6'] else skeleton.make5(seed, i, cls[0][6:]) if cls[0].startswith('skel5') else skeleton.make(seed, i, cls == ['skel2'])) if skel else founders.make(seed, i, cls[i % len(cls)] if cls else None); L.append((i, x, s.split(' ', 2)[2]))
        except Exception as e: print('design', i, repr(e)[:120], flush=True)
        i += nw
        if len(L) >= 16: q.put(L); L = []


def main():
    import multiprocessing as mp; out, seed, hours = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); cls = sys.argv[4].split(';') if len(sys.argv) > 4 else []; os.makedirs(out, exist_ok=True); fl, fp = out + '/log.jsonl', out + '/pass.npz'
    first = 1 + max([json.loads(l)['top'] for l in open(fl)] + [-1]) if os.path.exists(fl) else 0; PX, PF, PI, PK, T0 = [], [], [], [], []
    if os.path.exists(fp): z = np.load(fp); PX, PF, PI, PK = list(z['x']), z['F'].tolist(), z['idx'].tolist(), z['kind'].tolist(); T0 = list(z['tr']) if 'tr' in z.files else [np.full(30, 99.0)] * len(PX)
    os.environ['JAX_PLATFORMS'] = 'cpu'; cx = mp.get_context('spawn'); q = cx.Queue(64); pr = [cx.Process(target=worker, args=(seed, w, NW, first, cls, q), daemon=True) for w in range(NW)]; [p.start() for p in pr]; os.environ.pop('JAX_PLATFORMS')
    import jax, jax.numpy as jnp, lm_engine3 as le, prelm, evo14
    if jax.default_backend() != 'gpu': raise SystemExit('no GPU')
    E = le.Engine(ngk=256, nq=96, nphi=16, nth=36, ng=128, M0=5.345, K0=5.24); lam0 = E.zero_lam(); RHO = prelm.RHO
    def one(x, con, mu, f):
        lam = dict(lam0, cc=jnp.where(con[:, None] > 0, lam0['cc'], -5.0)); r = RHO * f; s = E.run(E.init_state(x, r, lam, mu0=mu), r, lam, NS); q, i = s['cons'], s['info']; m = lambda z: jnp.maximum(z, 0.0)
        v = m(q['L']) + 0.7 * jnp.max(m(q['M'])) + 0.4 * jnp.max(m(q['K'])) + 30 * jnp.max(m(q['cc']) * con[:, None]) + 15 * jnp.max(m(q['cs'])) + 5 * jnp.max(m(0.13 - i['vmin'])) + 5 * jnp.max(m(i['d4'] - 1)) + 3 * jnp.max(m(q['N'])); return s['x'], jnp.log(s['J']) + 2 * v, jnp.minimum(s['mu'], 10.0)
    go = jax.jit(jax.vmap(one)); X = np.zeros((B, 399)); mu = np.full(B, 0.5); age = np.full(B, FREE); idx = np.full(B, -1); kind = [''] * B; con = np.ones((B, evo14.NP)); tr = np.full((B, 30), 99.0); buf = []; n = dict(made=0, done=0, passed=0); died = {}; top = first - 1; t0 = ts = time.time(); T = list(T0)
    KNF = os.environ.get('KNOWN'); GAP = {200: 0.5, 300: 0.4, 400: 0.3, 500: 0.2, 600: 0.15}; hits = {}; ended = 0
    if KNF: import gen; z = np.load(KNF); KD, KP = gen.desc(z['x']), z['phi']          # a design that has come near a known minimum (descriptor distance below 0.05, value at most GAP above it) is counted as a hit of this minimum and leaves
    def known(x, f, a):
        e = gen.ddist(gen.desc(x[None])[0], KD); j = np.where((e < 0.05) & (KP < f + 0.03) & (KP > f - GAP[a]))[0]; return int(j[np.argmin(e[j])]) if len(j) else -1
    while time.time() - t0 < 3600 * hours and not os.path.exists(out + '/STOP') and not (CAL and n['done'] >= NCAL):
        free = np.where(age == FREE)[0]
        while len(buf) < len(free) and ended < NW:
            g = q.get()
            if g is None: ended += 1
            else: buf += g
        if ended == NW and not buf and len(free) == B: break
        for k in free[:min(len(buf), len(free))]: idx[k], X[k], kind[k] = buf.pop(0); mu[k], age[k] = 0.5, 0; con[k] = evo14.mask(X[k]); n['made'] += 1; top = max(top, int(idx[k]))
        x, F, m_ = go(jnp.asarray(X), jnp.asarray(con), jnp.asarray(mu), jnp.asarray(np.where(age < 40, 0.5, 1.0))); x, F, m_ = np.array(x), np.nan_to_num(np.array(F), nan=99.0, posinf=99.0), np.array(m_); bad = ~np.isfinite(x).all(1) | ~np.isfinite(m_); x[bad] = X[bad]; F[bad] = 99.0; m_[bad] = 0.5; X, mu = x, m_; emp = age == FREE; age += NS; age[emp] = FREE
        for k in np.where(~emp)[0]:
            a = int(age[k]); tr[k, a // NS - 1] = F[k]
            if a % 100 == 0: con[k] = evo14.mask(X[k])                         # coil types may have changed
            if a not in TH: continue
            if KNF and a in GAP and F[k] < -21.0:
                j = known(X[k], F[k], a)
                if j >= 0: hits[j] = hits.get(j, 0) + 1; died['k'] = died.get('k', 0) + 1; age[k] = FREE; n['done'] += 1; continue
            if F[k] > TH[a]: died[a] = died.get(a, 0) + 1; age[k] = FREE; n['done'] += 1
            elif a == LAST: PX.append(X[k].copy()); PF.append(float(F[k])); PI.append(int(idx[k])); PK.append(kind[k]); T.append(tr[k].copy()); age[k] = FREE; n['done'] += 1; n['passed'] += 1
        if time.time() - ts > 60:
            ts = time.time(); np.savez(out + '/tmp.npz', x=np.array(PX).reshape(-1, 399), F=np.array(PF), idx=np.array(PI, int), kind=np.array(PK, str), src=np.array(['%s:%d:%d' % (out, seed, i) for i in PI], str), tr=np.array(T).reshape(-1, 30)); os.replace(out + '/tmp.npz', fp)
            open(fl, 'a').write(json.dumps(dict(t=round(ts - t0), top=top, died=died, hits=hits, **n)) + '\n'); print('%.0f s  %s  known %d  %.1f designs/s  best %s  below -22: %d' % (ts - t0, n, died.get('k', 0), n['done'] / (ts - t0), np.round(np.sort(PF)[:4], 2), (np.array(PF) < -22).sum()), flush=True)
    np.savez(out + '/tmp.npz', x=np.array(PX).reshape(-1, 399), F=np.array(PF), idx=np.array(PI, int), kind=np.array(PK, str), src=np.array(['%s:%d:%d' % (out, seed, i) for i in PI], str), tr=np.array(T).reshape(-1, 30)); os.replace(out + '/tmp.npz', fp); open(fl, 'a').write(json.dumps(dict(t=round(time.time() - t0), top=top, died=died, hits=hits, **n)) + '\n'); print('end', n, flush=True); [p.terminate() for p in pr]


if __name__ == '__main__': main()
