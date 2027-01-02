"""(version 3: niches = topology classes; version 2: engine lm_engine2, staged penalty weights, multiplier updates in the last stage, island exchange)
Racing search with an archive: random starts from many coil-type families + mutations / crossovers of archive members.

Every candidate start is reproducible from (seed, counter) plus the archive (saved in the shards).
usage: CUDA_VISIBLE_DEVICES=g python evo.py OUT SEED HOURS CONFIG.json
config keys: fams {family: weight}, ops {operator: weight}, import [dirs] (other runs of this project whose results seed the archive)
"""
import os, sys, time, json, glob
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, jax, jax.numpy as jnp
jax.config.update('jax_compilation_cache_dir', '/workspace/jax_cache')
import coilbase as cb, lm_engine2 as le, starts, flip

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
        c = np.zeros((3, 33)); R0 = rng.uniform(p['R0a'], p['R0b'])
        if p.get('big', 0) and rng.random() < p['big']:      # long coil reaching from the machine axis to R ~ 2-2.6
            Ri, Ro = rng.uniform(-0.35, 0.45), rng.uniform(1.9, 2.7); R0 = 0.5 * (Ri + Ro); a = 0.5 * (Ro - Ri); b = rng.uniform(0.9, 1.35)
        c[:, 0] = R0 * er + 0.05 * rng.normal() * ez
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


def mutate(rng, op, arch, p, other=None):
    def pick():
        n = len(arch); r = rng.random()
        k = int(n * r ** 2.5) if rng.random() < 0.7 else int(rng.integers(min(n, 12)))
        return min(k, n - 1)
    ia = pick(); A = arch[ia]
    c = centroid_canon(np.array(A['x'][:396]).reshape(4, 3, 33)); cur = np.concatenate([[1.0], A['x'][396:]])
    par = [A]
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
        i = rng.integers(4); ch = str(rng.choice(list('MMSSSEDR')))
        c[i] = coil_random(rng, ch, p); cur[i] = rng.uniform(0.5, 1.0) if ch in 'SED' else cur[i]
        return finish(rng, c, cur), par
    if op == 'cross':
        if other is not None and rng.random() < 0.4: D = other[int(rng.integers(min(len(other), 20)))]
        else: D = arch[pick()]
        par.append(D)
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
    if op == 'flip':        # push two coils (or a coil and its image) through each other at a contact
        for _ in range(int(rng.choice([1, 1, 2]))):
            ks = flip.contacts(c, 0.16); ks = [k for k in ks if k['ang'] > 15] or ks
            if not ks: break
            k = ks[rng.integers(len(ks))]
            c = flip.flip(c, k, float(rng.choice([0.1, 0.18, 0.3, 0.6])), share=float(rng.choice([0.0, 0.5, 1.0])))
        return finish(rng, c, cur, False), par
    if op == 'swap':
        i, j = rng.permutation(4)[:2]; cur[i], cur[j] = cur[j], cur[i]
        if rng.random() < 0.5:
            c[i] = rigid(rng, c[i], 0.05, 0.1); c[j] = rigid(rng, c[j], 0.05, 0.1)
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


_ax_t = np.linspace(0, 2 * np.pi, 120, endpoint=False)
AXC = np.array([starts._axis(p) for p in _ax_t])


def canon(x):
    """topology signature: sorted linking numbers of the four coils with the plasma axis (standard orientation counted +1).
    All coils are reversed (t -> -t) when the total linked current is negative: J is unchanged, the flux becomes positive."""
    import topo
    x = np.array(x, float); c = x[:396].reshape(4, 3, 33)
    g = np.einsum('iak,qk->iqa', c, B96); cur = np.concatenate([[1.0], x[396:]])
    lk = np.array([-int(round(topo.linking(g[i], AXC))) for i in range(4)])
    if lk @ cur < 0:
        c[:, :, 1::2] *= -1; lk = -lk
    return x, ','.join(str(v) for v in sorted(lk.tolist(), reverse=True))


class Archive:
    """niches (topology classes), each a list sorted by F with one representative per local minimum"""
    def __init__(self, nmax=150, tolF=0.15, tolL=0.05):
        self.n = {}; self.nmax, self.tolF, self.tolL = nmax, tolF, tolL

    def add(self, e):
        x, key = canon(e['x']); L = np.sort(lengths(x)); e = dict(e, x=x.tolist(), L=L.tolist(), niche=key)
        arch = self.n.setdefault(key, [])
        for k, a in enumerate(arch):
            if abs(a['F'] - e['F']) < self.tolF and np.max(np.abs(np.array(a['L']) - L)) < self.tolL:
                if e['F'] < a['F']: arch[k] = e; arch.sort(key=lambda t: t['F'])
                return False
        arch.append(e); arch.sort(key=lambda t: t['F']); del arch[self.nmax:]
        return any(e is a for a in arch)

    def best(self):
        return min((v[0]['F'] for v in self.n.values() if v), default=0.0)

    def pick_niche(self, rng, tau, allowed=None):
        ks = [k for k in self.n if len(self.n[k]) >= 3 and (allowed is None or k in allowed)]
        if not ks: return None
        f = np.array([self.n[k][0]['F'] for k in ks]); w = np.exp(-(f - f.min()) / tau) + 0.02
        return ks[rng.choice(len(ks), p=w / w.sum())]

    def top(self, n=6):
        al = sorted((a for v in self.n.values() for a in v), key=lambda t: t['F']); return al[:n]


if __name__ == '__main__':
    out, seed, hours, cfg = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), json.load(open(sys.argv[4]))
    B = int(os.environ.get('BATCH', 384)); CH = 10
    MILE = [30, 60, 100, 160, 250, 400]
    KEEP = cfg.get('keep', [0.5, 0.35, 0.35, 0.4, 0.3, None])
    AL0, ALE = 170, 30                       # multiplier updates every ALE iterations from AL0 on
    os.makedirs(out, exist_ok=True)
    E = le.Engine(ngk=cfg.get('ngk', 512), newton=False, M0=5.345, K0=5.24)
    #             L    M    K    cc   cs   unif  vmin D4
    RHO = np.array([50., 20., 80., 1e5, 5e3, 1e-3, 1e3, 1e2])
    STAGE = [(0, 0.5), (60, 1.0), (150, 3.0)]   # penalty multiplier from iteration on
    one = lambda s, r, l: E.run(s, r, l, CH)
    run = jax.jit(jax.vmap(one))
    fams = cfg['fams']; fn = list(fams); fw = np.array([fams[k] for k in fn], float); fw /= fw.sum()
    ops = cfg['ops']; on = list(ops); ow = np.array([ops[k] for k in on], float); ow /= ow.sum()
    st = dict(counter=0, hist={}, nfin=0, opstat={}); AR = Archive(cfg.get('nmax', 150)); queue = []; TAU = cfg.get('tau', 1.0); allowed = cfg.get('niches')
    sf = out + '/state.json'
    if os.path.exists(sf):
        st = json.load(open(sf))
        for e in json.load(open(out + '/archive.json')): AR.add(e)
    else:
        for d in cfg.get('import', []):
            for e in json.load(open(d + '/archive.json'))[:cfg.get('nimport', 400)]:
                queue.append((np.array(e['x']), dict(src=e.get('src', d), counter=e['counter'], fam=e['fam'])))
        print('queued for re-optimisation', len(queue), flush=True)

    def new_start(counter):
        if queue:
            x, org = queue.pop(0); return x, 'import', [org]
        rng = np.random.default_rng([seed, counter])
        p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); op = on[rng.choice(len(on), p=ow)]
        nk = AR.pick_niche(rng, TAU, allowed) if op != 'random' else None
        if nk is None or st['nfin'] < cfg.get('ninit', 150):
            fam = fn[rng.choice(len(fn), p=fw)]
            c, cur = random_start(rng, fam, p); return E.pack(c, cur), fam, []
        ok = AR.pick_niche(rng, TAU, allowed)
        (c, cur), par = mutate(rng, op, AR.n[nk], p, AR.n[ok])
        return E.pack(c, cur), op + ':' + nk, [[q['src'], q['counter'], round(q['F'], 3)] for q in par]

    lam0 = E.zero_lam(); r0 = jnp.asarray(RHO)
    s0 = jax.eval_shape(lambda x: E.init_state(x, r0, lam0), jnp.zeros(E.n))
    s = {k: jax.tree.map(lambda a: jnp.zeros((B,) + a.shape, a.dtype), v) for k, v in s0.items()}
    lamB = jax.tree.map(lambda a: jnp.zeros((B,) + a.shape), lam0)

    @jax.jit
    def refill(s, lam, mask, X, reval, upd):
        """mask: restart from X; upd: multiplier update; reval: merit changed, re-evaluate at the current point"""
        def w(m, a, b): return jnp.where(m.reshape((-1,) + (1,) * (a.ndim - 1)), b, a)
        lam = {k: w(mask, w(upd, lam[k], jnp.maximum(lam[k] + s['cons'][k], 0.0)), jnp.zeros_like(lam[k])) for k in lam}
        s = dict(s); s['x'] = w(mask, s['x'], X); re = mask | reval | upd
        s['F'] = jnp.where(re, jnp.inf, s['F'])
        s['g'] = w(re, s['g'], jnp.zeros_like(s['g'])); s['H'] = w(re, s['H'], jnp.zeros_like(s['H']))
        s['mu'] = jnp.where(mask, 0.5, jnp.where(re, jnp.minimum(s['mu'], 10.0) * 5, jnp.minimum(s['mu'], 1e6))); s['nu'] = jnp.where(re, 2.0, s['nu'])
        return s, lam

    @jax.jit
    def metric(s):
        """log J plus violations weighted with typical (over-estimated) sensitivities"""
        q, i = s['cons'], s['info']; m = lambda z: jnp.maximum(z, 0.0)
        v = (m(q['L']) + 0.7 * jnp.max(m(q['M']), -1) + 0.4 * jnp.max(m(q['K']), (-1, -2)) + 30 * jnp.max(m(q['cc']), (-1, -2))
             + 15 * jnp.max(m(q['cs']), (-1, -2)) + 5 * jnp.max(m(0.13 - i['vmin']), -1) + 5 * jnp.max(m(i['d4'] - 1), -1))
        return jnp.log(s['J']) + 2 * v

    meta = [None] * B; its = np.zeros(B, int); trace = [[] for _ in range(B)]
    mask = np.ones(B, bool); Xn = np.zeros((B, E.n)); t0 = time.time(); tl = t0; nit = 0; rows, xs = [], []; lastex = t0
    shard = len(glob.glob(out + '/shard_*.npz'))
    log = open(out + '/log.txt', 'a'); print('start', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), sys.argv, file=log, flush=True)
    while time.time() - t0 < hours * 3600 and not os.path.exists(out + '/STOP'):
        for i in np.where(mask)[0]:
            x, fam, par = new_start(st['counter']); Xn[i] = x
            meta[i] = dict(counter=st['counter'], fam=fam, par=par); its[i] = 0; trace[i] = []; st['counter'] += 1
        reval = np.isin(its, [a for a, _ in STAGE[1:]]); upd = (its >= AL0) & ((its - AL0) % ALE == 0)
        s, lamB = refill(s, lamB, jnp.asarray(mask), jnp.asarray(Xn), jnp.asarray(reval), jnp.asarray(upd))
        mult = np.zeros(B)
        for a, m in STAGE: mult[its >= a] = m
        s = run(s, jnp.asarray(RHO[None] * mult[:, None]), lamB); F = np.asarray(metric(s)); nit += CH * B; its += CH
        mask[:] = False; fin = []; fb = AR.best()
        for i in range(B):
            f = round(float(F[i]), 4) if np.isfinite(F[i]) else 1e9
            trace[i].append(f)
            if its[i] in MILE:
                m = MILE.index(its[i]); h = st['hist'].setdefault(meta[i]['fam'], [[] for _ in MILE])[m]; h.append(f)
                if len(h) > 1500: del h[:500]
                if KEEP[m] is None: mask[i] = True; fin.append(i)
                elif f > 1e8: mask[i] = True
                elif len(h) > 20 and f > np.quantile(h, KEEP[m]) and not f < fb + 0.03 and not (meta[i]['fam'] == 'import' and m < 3):
                    mask[i] = True
                    if m >= 4: fin.append(i)
        if fin:
            Xf = np.asarray(s['x'])[fin]; Jf = np.asarray(s['J'])[fin]
            for k, i in enumerate(fin):
                row = dict(meta[i], F=float(F[i]), J=float(Jf[k]), trace=trace[i][::2]); rows.append(row); xs.append(Xf[k]); st['nfin'] += 1
                xc, nk = canon(Xf[k]); row['niche'] = nk
                if (allowed is None or nk in allowed) and nk not in cfg.get('ban', []):
                    new = AR.add(dict(F=float(F[i]), J=float(Jf[k]), x=xc.tolist(), fam=meta[i]['fam'], par=meta[i]['par'], src=out, counter=meta[i]['counter'], niche=nk))
                else: new = False
                q = st['opstat'].setdefault(meta[i]['fam'].split(':')[0], [0, 0, 0.0]); q[0] += 1; q[1] += int(new); q[2] = min(q[2], round(float(F[i]), 3))
        if time.time() - lastex > cfg.get('exchange_s', 900):      # island exchange
            lastex = time.time()
            for d in cfg.get('peers', []):
                try:
                    for e in json.load(open(d + '/archive.json'))[:cfg.get('nex', 20)]: AR.add({k: v for k, v in e.items() if k != 'L'})
                except Exception as ex: print('exchange failed', ex, file=log, flush=True)
        if time.time() - tl > 60:
            tl = time.time()
            if rows:
                np.savez('%s/shard_%05d.npz' % (out, shard), x=np.array(xs), rows=json.dumps(rows))
                if len(rows) >= 2000: shard += 1; rows, xs = [], []
            for nme, ob in (('state.json', st), ('archive.json', AR.top(100000))):
                json.dump(ob, open(out + '/' + nme + '.tmp', 'w')); os.replace(out + '/' + nme + '.tmp', out + '/' + nme)
            print(time.strftime('%H:%M:%S', time.gmtime()), 'starts', st['counter'], 'fin', st['nfin'], 'it/s %.0f' % (nit / (time.time() - t0)), 
                  'top', [(round(a['F'], 3), '%.2e' % a['J'], a['fam']) for a in AR.top(4)], 'niches', {k: (len(v), round(v[0]['F'], 2)) for k, v in sorted(AR.n.items(), key=lambda t: t[1][0]['F'])}, 'ops', st['opstat'], file=log, flush=True)
            if cfg.get('stall_h') and st['nfin'] > 500:       # stop an island that no longer improves
                b = AR.best()
                if b < st.get('sbest', 0) - 0.01: st['sbest'] = b; st['stime'] = 0
                else:
                    st['stime'] = st.get('stime', 0) + 60
                    if st['stime'] > cfg['stall_h'] * 3600: print('stalled', file=log, flush=True); break
