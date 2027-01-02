"""Island search, version 5.

Lessons used here (measured on the shards of evo3/evo4, see log.md): the final success of a mutated child (F < F_parent - 0.02) is
almost independent of its rank after 30-100 iterations, but children that fall back to the parent or that are still far above the
parent after 100-150 iterations never succeed.  Hence no rank racing for children; they are stopped by comparison with the parent
and by duplicate detection.  Random starts are raced by quantiles.
Coarse engine up to iteration 100, fine engine afterwards.  Four sub-batches with two in flight keep the GPU busy.
All decisions are deterministic functions of (seed, results); no wall-clock decision influences the search inside an island.

usage: CUDA_VISIBLE_DEVICES=g python evo5.py OUT SEED0 STRIDE HOURS CONFIG.json     (islands SEED0, SEED0+STRIDE, ...)
"""
import os, sys, time, json, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')      # 16 cores only: never let BLAS take all visible cores
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp
jax.config.update('jax_compilation_cache_dir', '/workspace/jax_cache')
import lm_engine3 as le, starts, gen, linkgpu
from collections import deque
from concurrent.futures import ThreadPoolExecutor

CH = 10
#              L    M    K    cc   cs   unif  vmin D4
RHO = np.array([50., 20., 80., 2e5, 5e3, 1e-3, 1e3, 1e2])
STAGES = [(0, 0.5), (40, 1.0), (110, 3.0)]
AL0, ALE = 120, 30
FAMS = {'MMMS': 2, 'MMSS': 1.5, 'MMMM': 0.7, 'MSSS': 1.5, 'MMDS': 0.7, 'DMSS': 0.7, 'DSSS': 0.7, 'MMSE': 0.5, 'MMME': 0.4, 'MMMR': 0.4, 'MRSS': 0.7,
        'MMRS': 0.5, 'DDSS': 0.5, 'MMSP': 0.4, 'MSSP': 0.4, 'HSSS': 0.3, 'MMHS': 0.3, 'MSSE': 0.4, 'MMSW': 0.7, 'MMWW': 0.7, 'MSWW': 0.7, 'MWWW': 0.5, 'DSWW': 0.3}
OPW = {'random': 0.03, 'noise': 0.05, 'rigid': 0.16, 'replace': 0.06, 'cross': 0.08, 'flip': 0.09, 'swap': 0.02, 'reflect': 0.07, 'blend': 0.08, 'current': 0.01, 'tiny': 0.01, 'relax': 0.34}


class Pool:
    def __init__(self, E, B):
        self.E, self.B = E, B
        lam0 = E.zero_lam(); r0 = jnp.asarray(RHO); s0 = jax.eval_shape(lambda x: E.init_state(x, r0, lam0), jnp.zeros(E.n))
        self.s = {k: jax.tree.map(lambda a: jnp.zeros((B,) + a.shape, a.dtype), v) for k, v in s0.items()}
        self.lam = jax.tree.map(lambda a: jnp.zeros((B,) + a.shape), lam0); self.clear()

    def clear(self):
        self.its = np.zeros(self.B, int); self.busy = np.zeros(self.B, bool); self.meta = [None] * self.B
        self.X = np.zeros((self.B, self.E.n)); self.mask = np.zeros(self.B, bool); self.flying = False
        self.rl = np.zeros((self.B, 5)); self.rlen = np.zeros(self.B, int); self.lw = np.zeros((self.B, self.E.P)); self.con = np.ones(self.B)      # con: 0 switches the coil-coil limit off for this slot (meta 'gh')

    def load(self, slots, items):
        for i, (x, meta, its) in zip(slots, items): self.X[i] = x; self.mask[i] = True; self.meta[i] = meta; self.its[i] = its; self.busy[i] = True; self.con[i] = 0.0 if meta.get('gh') else 1.0; self.relax(i, meta.get('relax') if its == 0 else None)

    def relax(self, i, r):
        """r = dict(L, M, K, cc, I: temporary widening of the limits; w: amplitude and seed of a smooth random re-weighting of the surface; n: iterations)"""
        self.rl[i] = [r[k] for k in ('L', 'M', 'K', 'cc', 'I')] if r else 0; self.rlen[i] = r['n'] if r else -1; self.lw[i] = 0
        if r and r['w']:
            g = np.random.default_rng(r['ws']); ph, th = self.E.grid; f = 0
            for m in range(4):
                for n in range(-3, 4):
                    if m or n > 0: f = f + g.normal() / (1 + 0.3 * (m + abs(n))) * np.cos(m * th - 2 * n * ph + g.uniform(0, 2 * np.pi))
            self.lw[i] = r['w'] * f / f.std()

    def dispatch(self, step):
        f = np.zeros(self.B)
        for a, m in STAGES: f[self.its >= a] = m
        clr = (self.its == self.rlen) & ~self.mask; rev = (np.isin(self.its, [a for a, _ in STAGES[1:]]) & ~self.mask) | clr; upd = (self.its >= AL0) & ((self.its - AL0) % ALE == 0) & ~self.mask
        self.s, self.lam, self.Fm = step(self.s, self.lam, jnp.asarray(self.mask), jnp.asarray(self.X), jnp.asarray(rev), jnp.asarray(upd), jnp.asarray(RHO[None] * f[:, None]), jnp.asarray(self.rl), jnp.asarray(clr), jnp.asarray(self.lw), jnp.asarray(self.con))
        self.its = self.its + CH * self.busy; self.mask = np.zeros(self.B, bool); self.flying = True

    def collect(self):
        F = np.asarray(self.Fm); F = np.where(np.isfinite(F), F, 1e9)
        for i in np.where(self.busy)[0]: self.meta[i]['tr'].append(round(float(F[i]), 3))
        return F


SOFT = None                                                               # soft spacing: constant weight of the coil-coil penalty, no multipliers; a crossing of two coils costs ~6e-5 * SOFT in log J, a long overlap much more


def make_step(E):
    soft = SOFT
    def step(s, lam, mask, X, reval, upd, rho, rl, clr, lw, con):
        def w(m, a, b): return jnp.where(m.reshape((-1,) + (1,) * (a.ndim - 1)), b, a)
        ini = {k: jnp.zeros_like(lam[k]) - (rl[:, i].reshape((-1,) + (1,) * (lam[k].ndim - 1)) if i >= 0 else 0.0) for k, i in (('L', 0), ('M', 1), ('K', 2), ('cc', 3), ('cs', -1))}
        if soft: rho = rho.at[:, 3].set(soft)
        rho = rho.at[:, 3].multiply(con)
        ini['I'] = rl[:, 4]; ini['lw'] = lw; ini['N'] = jnp.zeros_like(lam['N']) - rl[:, 4:5]; up = {k: jnp.maximum(lam[k] + s['cons'][k], 0.0) if k in s['cons'] and not (soft and k == 'cc') else lam[k] for k in lam}
        lam = {k: w(clr, w(mask, w(upd, lam[k], up[k]), ini[k]), jnp.zeros_like(lam[k])) for k in lam}
        s = dict(s); s['x'] = w(mask, s['x'], X); s['J'] = jnp.where(mask, jnp.inf, s['J']); re = mask | reval | upd       # J of the previous occupant must not survive (a NaN design never gets a step accepted)
        s['F'] = jnp.where(re, jnp.inf, s['F']); s['g'] = w(re, s['g'], jnp.zeros_like(s['g'])); s['H'] = w(re, s['H'], jnp.zeros_like(s['H']))
        s['mu'] = jnp.where(mask, 0.5, jnp.where(re, jnp.minimum(s['mu'], 10.0) * 5, jnp.minimum(s['mu'], 1e6))); s['nu'] = jnp.where(re, 2.0, s['nu'])
        s = jax.vmap(lambda s, r, l: E.run(s, r, l, CH))(s, rho, lam)
        q, i = s['cons'], s['info']; m = lambda z: jnp.maximum(z, 0.0)
        v = (m(q['L']) + 0.7 * jnp.max(m(q['M']), -1) + 0.4 * jnp.max(m(q['K']), (-1, -2)) + (0.5 * i['parts'][..., 3] if soft else 30 * con * jnp.max(m(q['cc']), (-1, -2)))
             + 15 * jnp.max(m(q['cs']), (-1, -2)) + 5 * jnp.max(m(0.13 - i['vmin']), -1) + 5 * jnp.max(m(i['d4'] - 1), -1) + 3 * jnp.max(m(q['N']), -1))
        return s, lam, jnp.log(s['J']) + 2 * v
    return jax.jit(step)


class Niche:
    """fine: best representative of every distinct design (descriptor distance > tol); div: coarse cells for diversity"""
    def __init__(self): self.fine, self.div, self.c = [], [], None

    def arrays(self):
        if self.c is None: self.c = (np.array([e['D'] for e in self.fine]), np.array([e['F'] for e in self.fine]))
        return self.c

    def add(self, e, nfine, ndiv, tol=0.08, tolF=0.3, cell=0.25):
        new = True
        if self.fine:
            D, F = self.arrays(); d = gen.ddist(e['D'], D); k = np.where((d < tol) & (np.abs(F - e['F']) < tolF))[0]
            if len(k):
                new = False
                if e['F'] < F[k].min():
                    e['n'] = 0.5 * max(self.fine[j]['n'] for j in k); self.fine = [a for j, a in enumerate(self.fine) if j not in set(k)] + [e]
                    self.fine.sort(key=lambda a: a['F']); self.c = None
        if new: self.fine.append(e); self.fine.sort(key=lambda a: a['F']); del self.fine[nfine:]; self.c = None; new = any(a is e for a in self.fine)
        if self.div:
            d = gen.ddist(e['D'], np.array([a['D'] for a in self.div])); k = np.where(d < cell)[0]
            if len(k):
                if e['F'] < min(self.div[j]['F'] for j in k): self.div = [a for j, a in enumerate(self.div) if j not in set(k)] + [e]
            else: self.div.append(e)
            self.div.sort(key=lambda a: a['F']); del self.div[ndiv:]
        else: self.div = [e]
        return new

    def pick(self, rng, T, n0, pdiv=0.35):
        L, T = (self.div, 2 * T) if rng.random() < pdiv else (self.fine, T)
        F = np.array([a['F'] for a in L]); w = np.exp(-(F - F.min()) / T) / (1 + np.array([a['n'] for a in L]) / n0)
        return L[rng.choice(len(L), p=w / w.sum())]


class Island:
    def __init__(self, out, seed, cfg, seeds=None):
        self.out, self.seed, self.cfg = out, seed, cfg; os.makedirs(out, exist_ok=True); r = np.random.default_rng([seed, 999999937])
        h = dict(tau=float(r.choice([1.0, 2.0, 3.0])), Tin=float(r.choice([0.3, 0.6, 1.0])), n0=float(r.choice([10, 30, 100])), ninit=int(r.choice([400, 1000, 2500])))
        fw = {k: v * float(np.exp(0.7 * r.normal())) for k, v in cfg.get('fams', FAMS).items()}; ow = {k: v * float(np.exp(0.3 * r.normal())) for k, v in cfg.get('ops', OPW).items()}
        ban = [k for k in cfg.get('ban', []) if r.random() < cfg.get('pban', 1.0)]; h.update(cfg.get('hyper', {}))
        self.h = dict(h, ban=ban); self.fn, self.fw = list(fw), np.array(list(fw.values())); self.fw /= self.fw.sum(); self.on, self.ow = list(ow), np.array(list(ow.values())); self.ow /= self.ow.sum()
        self.st = dict(counter=0, nit=0, hist={}, op={}, nadd=0, best=0.0, ibest=0, wall=0.0); self.N = {}; self.rows, self.xs = [], []; self.wait = deque(); self.queue = deque()
        self.shard = len(glob.glob(out + '/shard_*.npz'))
        if os.path.exists(out + '/state.json'):
            self.st = json.load(open(out + '/state.json')); z = np.load(out + '/archive.npz'); meta = json.loads(str(z['meta']))
            if len(meta):
                for x, m, T in zip(z['x'], meta, linkgpu.complexity(z['x'])): self.add(dict(m, x=x, T=int(T)), False)
        else:
            for f, n, *nk in cfg.get('import', []):         # [archive.json or archive.npz (glob), number, optional niche]
                for g in sorted(glob.glob(f)):
                    if g.endswith('.npz'): z = np.load(g); L = [dict(m, x=x) for m, x in zip(json.loads(str(z['meta'])), z['x'])]
                    else: L = json.load(open(g))
                    L = [dict(e, niche=e.get('niche') or gen.canon(e['x'])[1]) for e in L] if nk else L
                    for e in [e for e in L if not nk or e['niche'].split('|')[0] == nk[0]][:n]: self.queue.append((np.array(e['x']), [[e.get('src', g), e.get('counter', -1), round(e['F'], 3)]]))
            self.h['ninit'] = max(self.h['ninit'], len(self.queue) + cfg.get('nrand', 0)) if self.queue else self.h['ninit']

    # ---------------------------------------------------------------- archive
    def add(self, e, count=True):
        x, pk = gen.canon(e['x']); T = e.pop('T') if 'T' in e else int(linkgpu.complexity(x)[0]); key = '%s|%d' % (pk, T)       # plasma links | sum of |coil-coil links|
        e.update(x=x, D=gen.desc(x)[0], niche=key); e.setdefault('n', 0.0); e['rec'] = False
        if key in self.h['ban'] or pk in self.h['ban']: return False, key
        nc = self.N.setdefault(key, Niche()); e['rec'] = bool(nc.fine) and e['F'] < nc.fine[0]['F'] - 0.01; new = nc.add(e, self.cfg.get('nfine', 120), self.cfg.get('ndiv', 40))
        if count and e['F'] < self.st['best'] - 0.01: self.st['best'] = e['F']; self.st['ibest'] = self.st['nit']
        if count and e['rec'] and e['F'] < self.st['best'] + self.cfg.get('watch', 0.7): self.st['ibest'] = self.st['nit']          # any competitive niche still improving
        return new, key

    def pick_niche(self, rng):
        ks = [k for k in self.N if self.N[k].fine]
        if not ks: return None
        f = np.array([self.N[k].fine[0]['F'] for k in ks]); w = np.exp(-(f - f.min()) / self.h['tau']) + 0.002
        return ks[rng.choice(len(ks), p=w / w.sum())]

    def new_start(self):
        c = self.st['counter']; self.st['counter'] += 1; rng = np.random.default_rng([self.seed, c]); m = dict(counter=c, tr=[], par=[], Fp=None, free=bool(rng.random() < 0.06))
        if self.queue: x, par = self.queue.popleft(); return x, dict(m, op='import', fam='import', par=par, free=True), 0
        p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); op = self.on[rng.choice(len(self.on), p=self.ow)]; nk = self.pick_niche(rng)
        if op == 'random' or c < self.h['ninit'] or nk is None:
            fam = self.fn[rng.choice(len(self.fn), p=self.fw)]; ci, cur = gen.random_start(rng, fam, p); m.update(op='random', fam=fam)
            if rng.random() < 0.5: self.add_relax(rng, m, c)
        else:
            A = self.N[nk].pick(rng, self.h['Tin'], self.h['n0']); xd = None; A['n'] += 1; m.update(op=op, fam=nk, Fp=A['F'], par=[[A['src'], A['counter'], round(A['F'], 3)]])
            if op in ('cross', 'blend'):
                D = self.N[nk if op == 'blend' or rng.random() < 0.6 else self.pick_niche(rng)].pick(rng, 2 * self.h['Tin'], 1e9); xd = D['x']; m['par'].append([D['src'], D['counter'], round(D['F'], 3)])
            ci, cur = gen.mutate(rng, 'tiny' if op == 'relax' else op, A['x'], xd, p)
            if op == 'relax' or (op not in ('tiny', 'current') and rng.random() < 0.35): self.add_relax(rng, m, c)
        return np.concatenate([ci.reshape(-1), cur[1:]]), m, 0

    def add_relax(self, rng, m, c):
        """temporarily changed limits: length, msc, curvature, coil-coil, current box relaxed by r (negative: tightened), or re-weighted surface"""
        ch = lambda v: float(rng.choice(v)); kind = rng.choice(5, p=[0.22, 0.1, 0.08, 0.12, 0.48]); r = dict(L=0.0, M=0.0, K=0.0, cc=0.0, I=0.0, w=0.0, ws=[self.seed, c], n=int(rng.choice([10, 20, 40])))
        if kind in (0, 4): r['L'] = ch([-3.0, -1.5, 1.0, 2.0, 4.0, 8.0])
        if kind in (1, 4): r['cc'] = ch([-0.08, -0.04, 0.04, 0.08])
        if kind == 4: r['M'] = ch([-1.0, 0.0, 1.0, 3.0]); r['K'] = ch([-1.0, 0.0, 2.0, 4.0]); r['w'] = ch([0.0, 0.0, 1.0])
        if kind in (2, 4): r['I'] = ch([-0.2, 0.3, 1.0])
        if kind == 3: r['w'] = ch([0.8, 1.4, 2.0])
        m['relax'] = r
        if m['op'] == 'relax': m['rk'] = [k + '%g' % r[k] for k in ('L', 'cc', 'M', 'K', 'I', 'w') if r[k]] + ['n%d' % r['n'], 'kind%d' % kind]
        else: m['rk'] = [m['op'] + '+r']

    def stat(self, m, what):
        q = self.st['op'].setdefault(m['op'], {}); q[what] = q.get(what, 0) + 1
        for k in m.get('rk', []): q = self.st.setdefault('rk', {}).setdefault(k, {}); q[what] = q.get(what, 0) + 1

    def dup(self, m, F, D):
        """falls back to a design that is already in the archive"""
        nc = self.N.get(m['fam'])
        if nc is None or not nc.fine: return False
        E, Fe = nc.arrays(); d = gen.ddist(D, E); return bool(np.any((d < 0.03) & (F > Fe - 0.01) & (F < Fe + 0.4)))

    @staticmethod
    def gpu(P, step):
        """one chunk on the GPU (runs in a separate thread, so that the bookkeeping of the other batches overlaps with it)"""
        P.dispatch(step); F = P.collect(); X = J = None; T = {}; late = np.where(P.busy & np.isin(P.its, (100, 150, 200, 300)))[0]
        if len(late): X = np.asarray(P.s['x']); J = np.asarray(P.s['J'])
        fin = [i for i in late if P.its[i] >= 200 and F[i] < 1e8]
        if fin: T = dict(zip(fin, linkgpu.complexity(X[fin])))
        return F, X, J, T

    def judge(self, P, F, coarse, X, J, T):
        """advance the bookkeeping of a finished chunk; frees slots; returns survivors of the coarse stage"""
        act = [i for i in np.where(P.busy)[0] if P.its[i] in (60, 100, 150, 200, 300)]
        if not act: return
        late = [i for i in act if P.its[i] >= 100]
        if late: D = dict(zip(late, gen.desc(X[late])))
        for i in act:
            m, f, it = P.meta[i], float(F[i]), int(P.its[i]); stop = f > 1e8 or not np.isfinite(f); dupl = False
            if m['Fp'] is None:                                  # random start: quantile racing within the family
                if it < 200 or it == 200:
                    h = self.st['hist'].setdefault(m['fam'] + str(it), []); h.append(round(f, 3)); del h[:-400]
                    stop |= m['op'] != 'import' and not m['free'] and len(h) > 8 and f > np.quantile(h, {60: 0.5, 100: 0.4, 150: 0.5, 200: 0.5}[it])
                elif m['free'] and m['op'] != 'import': self.st.setdefault('freej', []).append([m['fam'], m['tr'][5], m['tr'][9], m['tr'][14], m['tr'][19], round(f, 3)])
            elif not m['free']:
                if it == 60: stop |= f > m['Fp'] + 2.5
                elif it in (100, 150):
                    dupl = self.dup(m, f, D[i]); stop |= dupl or f > m['Fp'] + (1.0 if it == 100 else 0.5)
                elif it == 200:                                    # 20,388 finished children: F(200) - F(300) = 0.01 (median), 0.03 (75%): only candidates for the funnel's best and children that still improve go on
                    fb = self.N[m['fam']].fine[0]['F'] if m['fam'] in self.N else 0; cv = m['tr'][16] - f; pr = f - 1.5 * cv; stop |= not (pr < fb + 0.02 or (cv > 0.03 and pr < min(m['Fp'], fb + 0.5)))
            if stop: self.stat(m, 'dup%d' % it if dupl else 'cut%d' % it)
            if it >= 200 and f < 1e8:                              # archive
                e = dict(F=f, J=float(J[i]), x=X[i].copy(), op=m['op'], fam=m['fam'], par=m['par'], src=self.out, counter=m['counter'], T=int(T[i]))
                new, key = self.add(e); m['niche'] = key
                if e.pop('rec', False): self.stat(m, 'rec')
                if new or (m['Fp'] is not None and f < m['Fp'] - 0.02) or f < self.st['best'] + 0.02:
                    self.rows.append(dict(counter=m['counter'], op=m['op'], fam=m['fam'], par=m['par'], F=round(f, 5), J=float(J[i]), niche=key, its=it, tr=m['tr'][::2], **({'relax': m['relax']} if 'relax' in m else {}), **({'rk': m['rk']} if m['op'] == 'jump' and 'rk' in m else {}))); self.xs.append(X[i].copy())
                if it == 300 or stop:
                    self.stat(m, 'fin'); stop = True
                    if m['Fp'] is not None:
                        if f < m['Fp'] - 0.02: self.stat(m, 'succ')
                        elif abs(f - m['Fp']) <= 0.02: self.stat(m, 'same')
                        if m['free']: self.st.setdefault('free', []).append([m['op'], round(m['Fp'], 3), m['tr'][5], m['tr'][9], m['tr'][min(14, len(m['tr']) - 1)], round(f, 3)])
            if stop: P.busy[i] = False
            elif coarse and it == 100: self.wait.append((X[i].copy(), m, 100)); P.busy[i] = False

    # ---------------------------------------------------------------- persistence
    def save(self):
        if self.rows:
            np.savez('%s/shard_%05d.npz' % (self.out, self.shard), x=np.array(self.xs), rows=json.dumps(self.rows))
            if len(self.rows) >= 3000: self.shard += 1; self.rows, self.xs = [], []
        ks = sorted(self.N, key=lambda k: self.N[k].fine[0]['F']); fb = self.N[ks[0]].fine[0]['F'] if ks else 0            # forget hopeless classes
        for r, k in enumerate(ks):
            if r >= 60 and self.N[k].fine[0]['F'] > fb + 4: del self.N[k]
        al = {id(a): a for v in self.N.values() for a in v.fine + v.div}; al = sorted(al.values(), key=lambda a: a['F']); keep = ('F', 'J', 'op', 'fam', 'par', 'src', 'counter', 'n', 'niche')
        meta = [{k: a[k] for k in keep if k in a} for a in al]
        np.savez(self.out + '/tmp.npz', x=np.array([a['x'] for a in al]) if al else np.zeros((0, 399)), meta=json.dumps(meta)); os.replace(self.out + '/tmp.npz', self.out + '/archive.npz')
        for nme, ob in (('state.json', self.st), ('archive.json', [dict(m, x=a['x'].tolist()) for m, a in zip(meta[:60], al)])):
            json.dump(ob, open(self.out + '/' + nme + '.tmp', 'w')); os.replace(self.out + '/' + nme + '.tmp', self.out + '/' + nme)

    def top(self, n=8):
        return [(k, len(v.fine), round(v.fine[0]['F'], 3)) for k, v in sorted(self.N.items(), key=lambda t: t[1].fine[0]['F'])[:n]]

    def run(self, As, Bs, sA, sB, log, stopfile, tend, nfly=3):
        """True when the island has converged"""
        for P in As + Bs: P.clear()
        fly = deque(); st = self.st; t0 = tl = time.time(); n0 = st['nit']; lastB = False; cfg = self.cfg; tm = dict(gpu=0.0, new=0.0, judge=0.0); ex = ThreadPoolExecutor(1)
        while True:
            while len(fly) < nfly:                                 # next batch: fine engine whenever it can be filled, otherwise coarse engine; the order depends on the results only
                P = None; ib = [p for p in Bs if not p.flying]; ia = [p for p in As if not p.flying]
                for p in ib:
                    fill = p.busy.sum() + len(self.wait)
                    if fill >= 0.9 * p.B and (not lastB or len(self.wait) > 1.5 * p.B or not ia): P = p; break
                if P is None and ia: P = ia[0]
                if P is None: P = ib[0]
                lastB = P in Bs; free = np.where(~P.busy)[0]; t = time.time()
                if lastB: P.load(free, [self.wait.popleft() for _ in range(min(len(free), len(self.wait)))])
                else: P.load(free, [self.new_start() for _ in free])
                P.flying = True; st['nit'] += CH * int(P.busy.sum()); fly.append((P, ex.submit(self.gpu, P, sB if lastB else sA))); tm['new'] += time.time() - t
            P, fu = fly.popleft(); t = time.time(); R = fu.result(); P.flying = False; t1 = time.time(); self.judge(P, R[0], P in As, *R[1:]); tm['gpu'] += t1 - t; tm['judge'] += time.time() - t1
            now = time.time(); end = now > tend or os.path.exists(stopfile)
            conv = st['nit'] - st['ibest'] > max(cfg.get('pmin', 1.5e6), cfg.get('pfrac', 0.4) * st['nit']) or st['nit'] > cfg.get('nmax', 2.5e7)
            if now - tl > 60 or end or conv:
                st['wall'] += now - tl; tl = now; self.save()
                op = {k: '%d/%d/%d/%d/%d' % (sum(c for a, c in v.items() if a[:3] == 'cut'), sum(c for a, c in v.items() if a[:3] == 'dup'), v.get('fin', 0), v.get('succ', 0), v.get('rec', 0)) for k, v in st['op'].items()}
                print(time.strftime('%H:%M:%S', time.gmtime()), 'isl', self.seed, 'starts', st['counter'], 'Mit %.2f' % (st['nit'] / 1e6), 'it/s %.0f' % ((st['nit'] - n0) / (now - t0)), ' '.join('%s %.2f' % (k, v / (now - t0)) for k, v in tm.items()), 'wait', len(self.wait),
                      'niches', self.top(), 'cut/dup/fin/succ/rec', op, file=log, flush=True)
            if conv or end:
                for _, fu in fly: fu.result()
                ex.shutdown(); return conv


def main():
    out, s0, stride, hours, cfg = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), json.load(open(sys.argv[5])); os.makedirs(out, exist_ok=True); tend = time.time() + 3600 * hours
    EA = le.Engine(ngk=256, nq=96, nphi=16, nth=36, ng=128, M0=5.345, K0=5.24); EB = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24)
    As = [Pool(EA, cfg.get('BA', 256)) for _ in range(2)]; Bs = [Pool(EB, cfg.get('BB', 192)) for _ in range(2)]; sA, sB = make_step(EA), make_step(EB)
    log = open('%s/log_%d.txt' % (out, s0), 'a'); print('start', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), sys.argv, 'commit', os.popen('git -C /workspace rev-parse --short HEAD').read().strip(), file=log, flush=True); seed = s0
    while time.time() < tend and not os.path.exists(out + '/STOP'):
        d = '%s/i%d' % (out, seed)
        if not os.path.exists(d + '/DONE'):
            I = Island(d, seed, cfg); print('island', seed, I.h, file=log, flush=True); conv = I.run(As, Bs, sA, sB, log, out + '/STOP', tend)
            if conv:
                open(d + '/DONE', 'w').write(json.dumps(I.top(20)))
                with open(out + '/summary.jsonl', 'a') as f: f.write(json.dumps(dict(seed=seed, time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), h=I.h, nit=I.st['nit'], starts=I.st['counter'], wall=round(I.st['wall']), ibest=I.st['ibest'], best=I.top(12), op=I.st['op'])) + '\n')
        seed += stride


if __name__ == '__main__': main()
