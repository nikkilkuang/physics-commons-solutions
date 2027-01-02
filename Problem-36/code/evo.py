"""Racing search with an archive: random starts from many coil-type families + mutations / crossovers of archive members.

Every candidate start is reproducible from (seed, counter) plus the archive (saved in the shards).
usage: CUDA_VISIBLE_DEVICES=g python evo.py OUT SEED HOURS CONFIG.json
config keys: fams {family: weight}, ops {operator: weight}, import [dirs] (other runs of this project whose results seed the archive)
"""
import os, sys, time, json, glob
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, jax, jax.numpy as jnp
jax.config.update('jax_compilation_cache_dir', '/workspace/jax_cache')
import coilbase as cb, lm_engine as le, starts

B96 = cb.basis(96)[0]; B96d = cb.basis(96)[1]


# ------------------------------------------------------------------ single coil generators
def frame(phi):
    return np.array([np.cos(phi), np.sin(phi), 0.0]), np.array([0, 0, 1.0]), np.array([-np.sin(phi), np.cos(phi), 0])


def fit(gam):
    """Fourier fit of sampled closed curve gam[n,3] -> [3,33]"""
    n = len(gam); f = np.fft.rfft(gam, axis=0) / n
    c = np.zeros((3, 33)); c[:, 0] = f[0].real
    for k in range(1, 17):
        c[:, 2 * k - 1] = -2 * f[k].imag; c[:, 2 * k] = 2 * f[k].real
    return c


def coil_random(rng, ch, p, phi=None):
    t = np.arange(256) * 2 * np.pi / 256
    if phi is None: phi = rng.uniform(0, np.pi / 2)
    er, ez, ep = frame(phi)
    if ch in 'MR':
        r = rng.uniform(p['rmin'], p['rmax'])
        a = r * (1 + p['ell'] * rng.uniform(-1, 1)); b = r * (1 + p['ell'] * rng.uniform(-1, 1))
        Q = starts.rot_about(er, p['tilt'] * rng.normal()) @ starts.rot_about(ez, p['tilt'] * rng.normal())
        c = np.zeros((3, 33))
        c[:, 0] = rng.uniform(p['R0a'], p['R0b']) * er + 0.05 * rng.normal() * ez
        c[:, 2] = a * (Q @ er); c[:, 1] = (1 if ch == 'M' else -1) * b * (Q @ ez)
    elif ch in 'SE':   # saddle loop (E: figure eight)
        th = rng.uniform(0, 2 * np.pi)
        nrm = np.cos(th) * er + np.sin(th) * ez; tp = -np.sin(th) * er + np.cos(th) * ez
        r = rng.uniform(p['srmin'], p['srmax']); dist = rng.uniform(0.35, 0.8)
        Q = starts.rot_about(ep, 0.3 * rng.normal()) @ starts.rot_about(tp, 0.3 * rng.normal())
        sg = rng.choice([-1.0, 1.0])
        a = r * (1 + 0.4 * rng.uniform(-1, 1)); b = r * (1 + 0.4 * rng.uniform(-1, 1))
        c = np.zeros((3, 33)); c[:, 0] = starts._axis(phi) + dist * nrm
        if ch == 'S':
            c[:, 2] = a * (Q @ ep); c[:, 1] = sg * b * (Q @ tp)
        else:
            c[:, 2] = 1.5 * a * (Q @ ep); c[:, 3] = sg * 0.8 * b * (Q @ tp); c[:, 1] = 0.12 * (Q @ nrm)
    elif ch == 'D':    # double poloidal loop
        r = rng.uniform(0.5, 0.8); d = rng.uniform(0.05, 0.3) * rng.choice([-1, 1]); e = rng.uniform(0, 0.15)
        ph = phi + d * np.cos(t + rng.uniform(0, 2 * np.pi)); R0 = rng.uniform(0.95, 1.1)
        rr = r * (1 + e * np.cos(t + rng.uniform(0, 2 * np.pi)))
        R = R0 + rr * np.cos(2 * t); z = rr * np.sin(2 * t)
        c = fit(np.stack([R * np.cos(ph), R * np.sin(ph), z], 1))
    elif ch == 'H':    # helical: one toroidal turn, m poloidal turns
        m = int(rng.choice([1, 3, -1, -3])); a = rng.uniform(0.45, 0.75); th = m * t + rng.uniform(0, 2 * np.pi)
        R = 1.0 + a * np.cos(th); z = a * np.sin(th); sg = rng.choice([-1, 1])
        c = fit(np.stack([R * np.cos(t), R * np.sin(t), z], 1)[::sg])
    elif ch == 'P':    # large loop above / below / outside, inclined, not linking the plasma
        R = rng.uniform(0.6, 1.9); z0 = rng.uniform(0.5, 1.1); sg = rng.choice([-1, 1]); tl = 0.25 * rng.normal(size=2)
        x = R * np.cos(t); y = R * np.sin(t)
        c = fit(np.stack([x + 0.2 * rng.normal(), y + 0.2 * rng.normal(), z0 + tl[0] * x + tl[1] * y], 1)[::sg])
    for k in range(1, 7):
        s = p['noise'] / k ** 1.5
        c[:, 2 * k - 1] += s * rng.normal(size=3); c[:, 2 * k] += s * rng.normal(size=3)
    return c


def random_start(rng, fam, p):
    nm = sum(ch in 'MRD' for ch in fam)
    slots = (np.arange(nm) + 0.5 + p['jit'] * rng.uniform(-1, 1, nm) + p['off'] * rng.uniform(-1, 1)) * (np.pi / 2) / max(nm, 1)
    im = 0; c = np.zeros((4, 3, 33)); cur = np.zeros(4)
    for i, ch in enumerate(fam):
        ph = None
        if ch in 'MRD': ph = slots[im]; im += 1
        c[i] = coil_random(rng, ch, p, ph)
        cur[i] = 1 + p['dcur'] * rng.normal() if ch in 'MR' else rng.uniform(0.5, 1.0)
    return finish(rng, c, cur)


def finish(rng, c, cur, perm=True):
    """random choice of the current reference coil"""
    o = rng.permutation(4) if perm else np.arange(4)
    c = c[o]; cur = cur[o]
    cur = np.clip(cur / cur[0], 0.52, 1.48); cur[0] = 1.0
    return c, cur


# ------------------------------------------------------------------ mutation operators
def centroid_canon(c):
    """replace every coil by the symmetry copy whose centroid lies in phi in [0,pi/2] (keeps J)."""
    c = c.copy()
    for i in range(4):
        x, y = c[i, 0, 0], c[i, 1, 0]
        for g in range(4):
            T = cb.T_GROUP[g]
            if T[0] * x >= 0 and T[1] * y >= 0:
                c[i] *= T[:, None]; break
    return c


def rigid(rng, ci, st, sr):
    cc = ci[:, 0].copy(); ax = rng.normal(size=3)
    Q = starts.rot_about(ax, sr * rng.normal())
    d = Q @ ci; d[:, 0] = cc + st * rng.normal(size=3)
    return d


def is_modular(ci):
    """crude: does the coil encircle the axis (winding in the local R-z plane)"""
    g = ci @ B96.T
    R = np.hypot(g[0], g[1]); ph = np.arctan2(g[1], g[0]); ax = np.array([starts._axis(p) for p in ph])
    a = np.unwrap(np.arctan2(g[2] - ax[:, 2], R - np.hypot(ax[:, 0], ax[:, 1])))
    return abs(a[-1] - a[0]) > np.pi


def mutate(rng, op, arch, p):
    def pick():
        n = len(arch); r = rng.random()
        k = int(n * r ** 2.5) if rng.random() < 0.7 else int(rng.integers(min(n, 12)))
        return min(k, n - 1)
    ia = pick(); A = arch[ia]
    c = centroid_canon(np.array(A['x'][:396]).reshape(4, 3, 33)); cur = np.concatenate([[1.0], A['x'][396:]])
    par = [ia]
    if op == 'noise':
        amp = float(rng.choice([0.01, 0.03, 0.06, 0.12])); sub = rng.random(4) < rng.choice([0.3, 1.0]); sub[rng.integers(4)] = True
        for i in range(4):
            if sub[i]:
                for k in range(0, 9):
                    s = amp / max(k, 1) ** 1.0
                    if k == 0: c[i, :, 0] += s * rng.normal(size=3)
                    else:
                        c[i, :, 2 * k - 1] += s * rng.normal(size=3); c[i, :, 2 * k] += s * rng.normal(size=3)
        cur = cur * (1 + 0.1 * rng.normal(size=4))
        return finish(rng, c, cur, rng.random() < 0.5), par
    if op == 'rigid':
        for i in rng.permutation(4)[:rng.integers(1, 3)]:
            c[i] = rigid(rng, c[i], rng.choice([0.03, 0.1, 0.2]), rng.choice([0.05, 0.2, 0.5]))
            c[i, :, 1:] *= 1 + 0.15 * rng.normal()
        cur = cur * (1 + 0.1 * rng.normal(size=4))
        return finish(rng, c, cur, rng.random() < 0.5), par
    if op == 'replace':
        i = rng.integers(4); ch = str(rng.choice(list('MMSSSED')))
        c[i] = coil_random(rng, ch, p); cur[i] = rng.uniform(0.5, 1.0) if ch in 'SED' else cur[i]
        return finish(rng, c, cur), par
    if op == 'cross':
        ib = pick(); D = arch[ib]; par.append(ib)
        d = centroid_canon(np.array(D['x'][:396]).reshape(4, 3, 33)); cd = np.concatenate([[1.0], D['x'][396:]])
        m = rng.integers(1, 3)
        ii = rng.permutation(4)[:m]
        # choose the donors closest in position with prob 1/2, else random
        for i in ii:
            if rng.random() < 0.5:
                j = int(np.argmin(np.linalg.norm(d[:, :, 0] - c[i, :, 0], axis=1)))
            else: j = int(rng.integers(4))
            c[i] = d[j]; cur[i] = cd[j]
        return finish(rng, c, cur), par
    if op == 'current':
        cur = cur * np.exp(0.3 * rng.normal(size=4))
        return finish(rng, c, cur), par
    if op == 'reflect':     # move one coil to another symmetric copy after shift, i.e. change crossing topology
        i = rng.integers(4)
        c[i] = rigid(rng, c[i], 0.35, 0.3); cur[i] *= np.exp(0.2 * rng.normal())
        return finish(rng, c, cur), par
    raise ValueError(op)


def lengths(x):
    c = np.asarray(x[:396]).reshape(4, 3, 33)
    v = np.einsum('iak,qk->iqa', c, B96d)
    return np.linalg.norm(v, axis=-1).mean(1) * 2 * np.pi


def arch_add(arch, e, nmax=600, tolF=0.01, tolL=0.06):
    """arch sorted by F; keep one representative per local minimum (same sorted lengths)"""
    L = np.sort(lengths(e['x'])); e = dict(e, L=L.tolist())
    for k, a in enumerate(arch):
        if np.max(np.abs(np.array(a['L']) - L)) < tolL and abs(a['F'] - e['F']) < 0.15:
            if e['F'] < a['F']:
                arch[k] = e; arch.sort(key=lambda t: t['F'])
            return False
    arch.append(e); arch.sort(key=lambda t: t['F'])
    del arch[nmax:]
    return any(e is a for a in arch)


if __name__ == '__main__':
    out, seed, hours, cfg = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), json.load(open(sys.argv[4]))
    B = int(os.environ.get('BATCH', 512)); CH = 10
    MILE = [30, 60, 100, 160, 250, 500]
    KEEP = cfg.get('keep', [0.5, 0.35, 0.35, 0.4, 0.15, None])
    os.makedirs(out, exist_ok=True)
    E = le.Engine(order=16, nq=96, nphi=20, nth=48)
    rho = jnp.asarray([50., 10., 40., 5e4, 5e3, 1e-3]); lam = E.zero_lam()
    run = jax.jit(jax.vmap(lambda s: E.run(s, rho, lam, CH)))
    fams = cfg['fams']; fn = list(fams); fw = np.array([fams[k] for k in fn], float); fw /= fw.sum()
    ops = cfg['ops']; on = list(ops); ow = np.array([ops[k] for k in on], float); ow /= ow.sum()
    st = dict(counter=0, hist={}, nfin=0, opstat={}); arch = []
    sf = out + '/state.json'
    if os.path.exists(sf):
        st = json.load(open(sf)); arch = json.load(open(out + '/archive.json'))
    else:
        for d in cfg.get('import', []):
            for f in sorted(glob.glob(d + '/shard_*.npz')):
                z = np.load(f); rr = json.loads(str(z['rows']))
                o = np.argsort([r['F'] for r in rr])[:300]
                for i in o: arch_add(arch, dict(F=rr[i]['F'], J=rr[i]['J'], x=z['x'][i].tolist(), fam=rr[i]['fam'], src=d, counter=rr[i]['counter']))
        print('imported archive', len(arch), [round(a['F'], 3) for a in arch[:8]], flush=True)

    def new_start(counter):
        rng = np.random.default_rng([seed, counter])
        p = starts.draw_params(rng); op = on[rng.choice(len(on), p=ow)]
        if op == 'random' or len(arch) < 20:
            fam = fn[rng.choice(len(fn), p=fw)]
            c, cur = random_start(rng, fam, p); return E.pack(c, cur), fam, []
        (c, cur), par = mutate(rng, op, arch, p)
        return E.pack(c, cur), op, [round(arch[k]['F'], 3) for k in par]

    s0 = jax.eval_shape(lambda x: E.init_state(x, rho, lam), jnp.zeros(E.n))
    s = {k: jax.tree.map(lambda a: jnp.zeros((B,) + a.shape, a.dtype), v) for k, v in s0.items()}

    @jax.jit
    def refill(s, mask, X):
        def w(a, b): return jnp.where(mask.reshape((-1,) + (1,) * (a.ndim - 1)), b, a)
        s = dict(s); s['x'] = w(s['x'], X); s['F'] = jnp.where(mask, jnp.inf, s['F'])
        s['g'] = w(s['g'], jnp.zeros_like(s['g'])); s['H'] = w(s['H'], jnp.zeros_like(s['H']))
        s['mu'] = jnp.where(mask, 0.5, jnp.minimum(s['mu'], 1e6)); s['nu'] = jnp.where(mask, 2.0, s['nu'])
        return s

    meta = [None] * B; its = np.zeros(B, int); trace = [[] for _ in range(B)]
    mask = np.ones(B, bool); Xn = np.zeros((B, E.n)); t0 = time.time(); tl = t0; nit = 0; rows, xs = [], []
    shard = len(glob.glob(out + '/shard_*.npz'))
    log = open(out + '/log.txt', 'a'); print('start', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), sys.argv, file=log, flush=True)
    while time.time() - t0 < hours * 3600 and not os.path.exists(out + '/STOP'):
        for i in np.where(mask)[0]:
            x, fam, par = new_start(st['counter']); Xn[i] = x
            meta[i] = dict(counter=st['counter'], fam=fam, par=par); its[i] = 0; trace[i] = []; st['counter'] += 1
        s = refill(s, jnp.asarray(mask), jnp.asarray(Xn)); s = run(s); F = np.asarray(s['F']); nit += CH * B; its += CH
        mask[:] = False; fin = []
        for i in range(B):
            f = round(float(F[i]), 4) if np.isfinite(F[i]) else 1e9
            trace[i].append(f)
            if its[i] in MILE:
                m = MILE.index(its[i]); h = st['hist'].setdefault(meta[i]['fam'], [[] for _ in MILE])[m]; h.append(f)
                if len(h) > 2000: del h[:700]
                if KEEP[m] is None: mask[i] = True; fin.append(i)
                elif f > 1e8: mask[i] = True
                elif len(h) > 20 and f > np.quantile(h, KEEP[m]) and not (arch and f < arch[0]['F'] + 0.02):
                    mask[i] = True
                    if m >= 4: fin.append(i)
        if fin:
            Xf = np.asarray(s['x'])[fin]; Jf = np.asarray(s['J'])[fin]
            for k, i in enumerate(fin):
                row = dict(meta[i], F=float(F[i]), J=float(Jf[k]), trace=trace[i][::2]); rows.append(row); xs.append(Xf[k]); st['nfin'] += 1
                new = arch_add(arch, dict(F=float(F[i]), J=float(Jf[k]), x=Xf[k].tolist(), fam=meta[i]['fam'], src=out, counter=meta[i]['counter']))
                q = st['opstat'].setdefault(meta[i]['fam'], [0, 0, 0.0]); q[0] += 1; q[1] += int(new); q[2] = min(q[2], round(float(F[i]), 3))
        if time.time() - tl > 60:
            tl = time.time()
            if rows:
                np.savez('%s/shard_%05d.npz' % (out, shard), x=np.array(xs), rows=json.dumps(rows))
                if len(rows) >= 2000: shard += 1; rows, xs = [], []
            for nme, ob in (('state.json', st), ('archive.json', arch)):
                json.dump(ob, open(out + '/' + nme + '.tmp', 'w')); os.replace(out + '/' + nme + '.tmp', out + '/' + nme)
            print(time.strftime('%H:%M:%S', time.gmtime()), 'starts', st['counter'], 'fin', st['nfin'], 'it/s %.0f' % (nit / (time.time() - t0)), 'narch', len(arch),
                  'top', [(round(a['F'], 3), '%.2e' % a['J'], a['fam']) for a in arch[:6]], 'ops', st['opstat'], file=log, flush=True)
