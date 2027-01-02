"""Evolutionary racing search, version 4.

Pool A (coarse engine) screens new starts for 100 iterations, survivors continue in pool B (fine engine, stiffer penalties,
multiplier updates).  Starts: random coil families, or mutations / crossovers of archive members.  The archive has one list
per topology signature (linking numbers with the plasma axis) and, in addition, a coarse diversity list.
Everything is reproducible in distribution from the seed; every stored design has (src, counter) and its parents.
usage: CUDA_VISIBLE_DEVICES=g python evo4.py OUT SEED HOURS CONFIG.json
"""
import os, sys, time, json, glob
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp
jax.config.update('jax_compilation_cache_dir', '/workspace/jax_cache')
import coilbase as cb, lm_engine3 as le, starts, flip
from evo3 import random_start, mutate, canon, lengths

CH = 10
#              L    M    K    cc   cs   unif  vmin D4
RHO = np.array([50., 20., 80., 2e5, 5e3, 1e-3, 1e3, 1e2])


class Archive:
    def __init__(self, nmax=150):
        self.fine, self.div, self.nmax = {}, {}, nmax

    @staticmethod
    def _add(arch, e, L, tolF, tolL, nmax):
        for k, a in enumerate(arch):
            if abs(a['F'] - e['F']) < tolF and np.max(np.abs(a['_L'] - L)) < tolL:
                if e['F'] < a['F']: arch[k] = e; arch.sort(key=lambda t: t['F'])
                return False
        arch.append(e); arch.sort(key=lambda t: t['F']); del arch[nmax:]
        return any(e is a for a in arch)

    def add(self, e):
        x, key = canon(e['x']); L = np.sort(lengths(x)); e = dict(e, x=x, L=[round(float(v), 4) for v in L], niche=key, _L=L)
        new = self._add(self.fine.setdefault(key, []), e, L, 0.15, 0.05, self.nmax)
        self._add(self.div.setdefault(key, []), e, L, 1e9, 0.3, 60)
        return new, key

    def best(self):
        return min((v[0]['F'] for v in self.fine.values() if v), default=0.0)

    def pick_niche(self, rng, tau):
        ks = [k for k in self.fine if len(self.fine[k]) >= 3]
        if not ks: return None
        f = np.array([self.fine[k][0]['F'] for k in ks]); w = np.exp(-(f - f.min()) / tau) + 0.01
        return ks[rng.choice(len(ks), p=w / w.sum())]

    def pool(self, rng, key):
        return self.fine[key] if rng.random() < 0.6 or len(self.div[key]) < 3 else self.div[key]

    def top(self, n):
        return sorted((a for v in self.fine.values() for a in v), key=lambda t: t['F'])[:n]

    def dump(self):
        al = {id(a): a for d in (self.fine, self.div) for v in d.values() for a in v}
        return [{k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in a.items() if k != '_L'} for a in sorted(al.values(), key=lambda t: t['F'])]


class Pool:
    def __init__(self, E, B, stage):
        self.E, self.B, self.stage = E, B, stage            # stage: list of (iteration, penalty factor)
        lam0 = E.zero_lam(); r0 = jnp.asarray(RHO)
        s0 = jax.eval_shape(lambda x: E.init_state(x, r0, lam0), jnp.zeros(E.n))
        self.s = {k: jax.tree.map(lambda a: jnp.zeros((B,) + a.shape, a.dtype), v) for k, v in s0.items()}
        self.lam = jax.tree.map(lambda a: jnp.zeros((B,) + a.shape), lam0)
        self.its = np.zeros(B, int); self.busy = np.zeros(B, bool); self.meta = [None] * B; self.trace = [[] for _ in range(B)]

        def step(s, lam, mask, X, reval, upd, rho):
            def w(m, a, b): return jnp.where(m.reshape((-1,) + (1,) * (a.ndim - 1)), b, a)
            lam = {k: w(mask, w(upd, lam[k], jnp.maximum(lam[k] + s['cons'][k], 0.0)), jnp.zeros_like(lam[k])) for k in lam}
            s = dict(s); s['x'] = w(mask, s['x'], X); re = mask | reval | upd
            s['F'] = jnp.where(re, jnp.inf, s['F']); s['g'] = w(re, s['g'], jnp.zeros_like(s['g'])); s['H'] = w(re, s['H'], jnp.zeros_like(s['H']))
            s['mu'] = jnp.where(mask, 0.5, jnp.where(re, jnp.minimum(s['mu'], 10.0) * 5, jnp.minimum(s['mu'], 1e6))); s['nu'] = jnp.where(re, 2.0, s['nu'])
            s = jax.vmap(lambda s, r, l: E.run(s, r, l, CH))(s, rho, lam)
            q, i = s['cons'], s['info']; m = lambda z: jnp.maximum(z, 0.0)
            v = (m(q['L']) + 0.7 * jnp.max(m(q['M']), -1) + 0.4 * jnp.max(m(q['K']), (-1, -2)) + 30 * jnp.max(m(q['cc']), (-1, -2))
                 + 15 * jnp.max(m(q['cs']), (-1, -2)) + 5 * jnp.max(m(0.13 - i['vmin']), -1) + 5 * jnp.max(m(i['d4'] - 1), -1))
            return s, lam, jnp.log(s['J']) + 2 * v
        self.step = jax.jit(step)

    def load(self, slots, items):
        """items: list of (x, meta, its, trace)"""
        for i, (x, meta, its, tr) in zip(slots, items):
            self._X[i] = x; self._mask[i] = True; self.meta[i] = meta; self.its[i] = its; self.trace[i] = list(tr); self.busy[i] = True

    def begin(self):
        self._X = np.zeros((self.B, self.E.n)); self._mask = np.zeros(self.B, bool)

    def dispatch(self, al0=None, ale=30):
        f = np.zeros(self.B)
        for a, m in self.stage: f[self.its >= a] = m
        rev = np.isin(self.its, [a for a, _ in self.stage[1:]]) & ~self._mask
        upd = (self.its >= al0) & ((self.its - al0) % ale == 0) & ~self._mask if al0 else np.zeros(self.B, bool)
        self.s, self.lam, self.Fm = self.step(self.s, self.lam, jnp.asarray(self._mask), jnp.asarray(self._X), jnp.asarray(rev), jnp.asarray(upd), jnp.asarray(RHO[None] * f[:, None]))
        self.its = self.its + CH * self.busy

    def collect(self):
        F = np.asarray(self.Fm); F = np.where(np.isfinite(F), F, 1e9)
        for i in np.where(self.busy)[0]: self.trace[i].append(round(float(F[i]), 4))
        return F


def main():
    out, seed, hours, cfg = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), json.load(open(sys.argv[4]))
    BA, BB = cfg.get('BA', 512), cfg.get('BB', 256); os.makedirs(out, exist_ok=True)
    EA = le.Engine(ngk=256, nq=96, nphi=16, nth=36, ng=128, M0=5.345, K0=5.24)
    EB = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24)
    A = Pool(EA, BA, [(0, 0.5), (60, 1.0)]); Bp = Pool(EB, BB, [(0, 1.0), (150, 3.0)])
    MA, KA = [30, 60, 100], cfg.get('keepA', [0.5, 0.35, 0.35]); MB, KB = [160, 250, 400], cfg.get('keepB', [0.4, 0.3, None])
    fams = cfg['fams']; fn = list(fams); fw = np.array([fams[k] for k in fn], float); fw /= fw.sum()
    ops = cfg['ops']; on = list(ops); ow = np.array([ops[k] for k in on], float); ow /= ow.sum()
    st = dict(counter=0, hist={}, nfin=0, opstat={}, nit=0, wall=0.0); AR = Archive(cfg.get('nmax', 150)); TAU = cfg.get('tau', 1.0); ban = cfg.get('ban', [])
    queue = []; sf = out + '/state.json'
    if os.path.exists(sf):
        st = json.load(open(sf))
        for e in json.load(open(out + '/archive.json')): AR.add(e)
    else:
        for d in cfg.get('import', []):
            for e in json.load(open(d + '/archive.json'))[:cfg.get('nimport', 300)]:
                queue.append((np.array(e['x']), dict(counter=st['counter'], fam='import', par=[[e.get('src', d), e['counter'], round(e['F'], 3)]]))); st['counter'] += 1

    def new_start():
        if queue: x, m = queue.pop(0); return x, m, 0, []
        counter = st['counter']; st['counter'] += 1
        rng = np.random.default_rng([seed, counter]); p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); op = on[rng.choice(len(on), p=ow)]
        nk = AR.pick_niche(rng, TAU) if op != 'random' else None
        if nk is None or st['nfin'] < cfg.get('ninit', 200):
            fam = fn[rng.choice(len(fn), p=fw)]; c, cur = random_start(rng, fam, p); par = []
        else:
            (c, cur), pr = mutate(rng, op, AR.pool(rng, nk), p, AR.pool(rng, AR.pick_niche(rng, TAU)))
            fam = op + ':' + nk; par = [[q['src'], q['counter'], round(q['F'], 3)] for q in pr]
        return np.concatenate([c.reshape(-1), cur[1:]]), dict(counter=counter, fam=fam, par=par), 0, []

    thr = {}
    def judge(pool, F, miles, keep, tag):
        """returns (failed slots, passed-final slots)"""
        bad, fin = [], []; fb = AR.best()
        for i in np.where(pool.busy)[0]:
            if pool.its[i] not in miles: continue
            m = miles.index(pool.its[i]); f = float(F[i]); h = st['hist'].setdefault(pool.meta[i]['fam'] + tag, [[] for _ in miles])[m]; h.append(round(f, 3))
            if len(h) > 1000: del h[:300]
            if keep[m] is None: fin.append(i); continue
            if f > 1e8: bad.append(i); continue
            if pool.meta[i]['fam'] == 'import' and tag == 'A': ok = True
            else: ok = len(h) <= 15 or f <= np.quantile(h, keep[m]) or f < fb + 0.03
            if m == len(miles) - 1 and tag == 'A' and ok: fin.append(i)
            elif not ok: bad.append(i)
        return bad, fin

    wait = []; rows, xs = [], []; shard = len(glob.glob(out + '/shard_*.npz')); t0 = tl = lastex = time.time(); nit = 0; host = 0.0
    buf = [new_start() for _ in range(BA)]
    log = open(out + '/log.txt', 'a'); print('start', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), sys.argv, file=log, flush=True)
    A.begin(); Bp.begin(); pend = None; stall = 0.0
    def finish(i, F, X, J, tr, meta):
        row = dict(meta, F=float(F), J=float(J), trace=tr[::2]); rows.append(row); xs.append(X); st['nfin'] += 1
        x, nk = canon(X); row['niche'] = nk; new = False
        if nk not in ban: new, _ = AR.add(dict(F=float(F), J=float(J), x=x, fam=meta['fam'], par=meta['par'], src=out, counter=meta['counter']))
        q = st['opstat'].setdefault(meta['fam'].split(':')[0], [0, 0, 0.0]); q[0] += 1; q[1] += int(new); q[2] = min(q[2], round(float(F), 3))
    while time.time() - t0 < hours * 3600 and not os.path.exists(out + '/STOP'):
        # choose the pool: B when it is nearly full, otherwise A
        free = np.where(~Bp.busy)[0]
        if len(free) and wait:
            wait.sort(key=lambda w: w[3][-1]); take = wait[:len(free)]; del wait[:len(free)]; Bp.load(free, take)
        useB = Bp.busy.mean() > 0.85
        P = Bp if useB else A
        if not useB:
            fa = np.where(~A.busy)[0]
            while len(buf) < len(fa): buf.append(new_start())
            A.load(fa, [buf.pop(0) for _ in fa])
        P.dispatch(170 if useB else None); P.begin(); nit += CH * int(P.busy.sum())
        # host work while the GPU is busy: prepare further starts
        th = time.time()
        while len(buf) < cfg.get('nbuf', 200) and time.time() - th < 0.6: buf.append(new_start())
        F = P.collect(); th = time.time()
        if useB: bad, fin = judge(P, F, MB, KB, 'B')
        else: bad, fin = judge(P, F, MA, KA, 'A')
        for i in bad: P.busy[i] = False
        late = [i for i in bad if useB and P.its[i] >= 250]
        if fin or late:
            idx = fin + late; Xf = np.asarray(P.s['x'][jnp.asarray(idx)]); Jf = np.asarray(P.s['J'][jnp.asarray(idx)])
            for k, i in enumerate(idx):
                if useB: finish(i, F[i], Xf[k], Jf[k], P.trace[i], P.meta[i])
                else: wait.append((Xf[k], P.meta[i], int(P.its[i]), P.trace[i]))
                P.busy[i] = False
            if len(wait) > 600: wait.sort(key=lambda w: w[3][-1]); del wait[600:]
        host += time.time() - th
        if time.time() - lastex > cfg.get('exchange_s', 1200):
            lastex = time.time()
            for d in cfg.get('peers', []):
                try:
                    for e in json.load(open(d + '/archive.json'))[:cfg.get('nex', 10)]: AR.add(e)
                except Exception as ex: print('exchange failed', repr(ex)[:100], file=log, flush=True)
        if time.time() - tl > 60:
            dt = time.time() - tl; tl = time.time(); st['nit'] += 0
            if rows:
                np.savez('%s/shard_%05d.npz' % (out, shard), x=np.array(xs), rows=json.dumps(rows))
                if len(rows) >= 2000: shard += 1; rows, xs = [], []
            st['nit_total'] = st.get('nit_total', 0) + nit - st.get('_last', 0); st['_last'] = nit; st['wall'] += dt
            for nme, ob in (('state.json', st), ('archive.json', AR.dump())):
                json.dump(ob, open(out + '/' + nme + '.tmp', 'w')); os.replace(out + '/' + nme + '.tmp', out + '/' + nme)
            b = AR.best()
            print(time.strftime('%H:%M:%S', time.gmtime()), 'starts', st['counter'], 'fin', st['nfin'], 'it/s %.0f' % (nit / (time.time() - t0)), 'wait', len(wait), 'host %.2f' % (host / (time.time() - t0)),
                  'top', [(round(a['F'], 3), '%.2e' % a['J'], a['fam']) for a in AR.top(4)], 'niches', {k: (len(v), round(v[0]['F'], 2)) for k, v in sorted(AR.fine.items(), key=lambda t: t[1][0]['F'])[:14]}, 'ops', st['opstat'], file=log, flush=True)
            if cfg.get('stall_h') and st['nfin'] > 500:
                if b < st.get('sbest', 0) - 0.01: st['sbest'] = b; stall = 0.0
                else: stall += dt
                if stall > cfg['stall_h'] * 3600: print('stalled', file=log, flush=True); open(out + '/DONE', 'w').write(str(b)); break
    st['_last'] = 0; json.dump(st, open(sf, 'w'))


if __name__ == '__main__': main()
