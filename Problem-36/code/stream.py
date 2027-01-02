"""Filter for the hop search (ghosthop.py) with successive halving: B designs are in work all the time; every call gives each of them 20 iterations of the coarse LM engine (prelm.py).  A design is dropped as soon as its value is
above the threshold of its age, and the place is filled with a new child at once.  Thresholds from runs/th_calib/early.npz (1,536 children): 95, 90, 93, 97 % of the designs that end below -21.85 pass the ages 20, 40, 60, 80,
but only 45, 21, 15, 10 % of all.  Mean cost 35 instead of 140 iterations per child.   Used by ghostramp.py with STREAM=1.
At the true limits one third of the children starts with 20 iterations without the coil-coil limit (ghost start, marked *), so that coils can still pass through each other."""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp, ghosthop
TRUE = ghosthop.TRUE; NS = 20; FREE = -999
TH = {int(a): float(b) for a, b in (q.split(':') for q in os.environ.get('TH', '20:-16,40:-20.2,60:-21.3,80:-21.65,100:-21.78,140:-21.85').split(','))}; LAST = max(TH)
KN = {int(a): float(b) for a, b in (q.split(':') for q in os.environ['KN'].split(','))} if 'KN' in os.environ else {60: 0.25, 100: 0.16, LAST: 0.10}                                            # expected further gain: a known design in the neighbourhood that is better than value - gain makes a design superfluous
FW0 = float(os.environ.get('FW0', '0.5')); LOGA = int(os.environ.get('LOGA', '80')); GS = float(os.environ.get('GS', '0.33')) if TRUE else 0.0


class Known:
    """known minima of the search: parents and minima found so far by all processes (read again every 30 s)"""
    def __init__(self, dirs, out): self.dirs, self.out, self.t = dirs, out, 0.0; self.read()
    def read(self):
        if time.time() - self.t < 30: return
        import gen; X, P, _ = ghosthop.load(list(self.dirs) + [self.out]); self.P = np.array(P); self.D = gen.desc(np.array(X)) if X else np.zeros((0, 4, 5)); self.t = time.time()
    def basin(self, x, phi, dd):
        import gen; m = np.where((self.P <= phi + 0.003) & (self.P >= phi - 0.5))[0]; return len(m) > 0 and gen.ddist(gen.desc(x[None])[0], self.D[m]).min() < dd


def run(out, rank, dirs, q, r, busy, B):
    """the filter: a process of its own (within one process the GPU programmes of two threads share one queue, and the deep engine waited up to 30 s for ten iterations)"""
    import prelm
    if jax.default_backend() != 'gpu': raise SystemExit('filter: no GPU')
    P = prelm.PreLM(B); go = jax.jit(jax.vmap(P.one, (0, 0, 0, 0, None)), static_argnums=(4,)); K = Known(os.environ['KNOWN'].split(',') if os.environ.get('KNOWN') else dirs, out); X = np.zeros((B, 399)); mu = np.full(B, 0.5); age = np.full(B, FREE); info = [None] * B; buf = []; stat = {}; rows = []; top = -1; t0 = t1 = time.time(); n = dict(made=0, done=0, known=0, passed=0); f_ = '%s/lm_%d.jsonl' % (out, rank)
    while not (os.path.exists(out + '/STOP') or os.path.exists(out + '/STOP%d' % rank)):
        free = np.where(age == FREE)[0]
        while len(buf) < len(free): buf += q.get()
        for k in free: i, x, s = buf.pop(0); g = np.random.default_rng([i, 5]).random() < GS; X[k], mu[k], age[k], info[k] = x, 0.5, -NS if g else 0, (i, s + ('*' if g else '')); n['made'] += 1; top = max(top, i)
        f = np.where(age < 40, FW0, 1.0); con = np.where(age < 0, 0.0, 1.0) if TRUE else np.zeros(B); x, F, mu_ = go(jnp.asarray(X), jnp.asarray(con), jnp.asarray(mu), jnp.asarray(f), NS); x, F, mu = np.array(x), np.nan_to_num(np.array(F), nan=99.0, posinf=99.0), np.array(mu_); bad = ~np.isfinite(x).all(1) | ~np.isfinite(mu); x[bad] = X[bad]; F[bad] = 99.0; mu[bad] = 0.5
        X = x; age = age + NS; K.read()
        for k in range(B):
            a = int(age[k])
            if a not in TH: continue
            i, s = info[k]; z = None; kind = s.split()[2] + ('*' if s[-1] == '*' else '')
            if F[k] > TH[a]: z = 'h%d' % a
            elif a in KN and K.basin(X[k], F[k] - KN[a] - 0.003, ghosthop.DKN): z = 'k'; n['known'] += 1
            elif a == LAST: z = 'p'; n['passed'] += 1; r.put((float(F[k]), i, X[k].copy(), s))
            if z:
                age[k] = FREE; n['done'] += 1; w = stat.setdefault(kind, {}); w[z] = w.get(z, 0) + 1
                if a >= LOGA or z == 'k': rows.append([i, kind, round(float(F[k]), 2), z])
        if time.time() - t1 > 10: r.put(dict(n)); t1 = time.time()
        if time.time() - t0 > 30:
            with open(f_, 'a') as g: g.write(json.dumps(dict(top=top, stat=stat, rows=rows)) + '\n')
            stat, rows, t0 = {}, [], time.time()
        while busy.value and not os.path.exists(out + '/STOP%d' % rank): time.sleep(0.05)          # the deep engine has the GPU


class Feed:
    """same interface as ghosthop.Feed: next(known) gives the best waiting child that passed the filter"""
    def __init__(self, H, out, rank, nrank, pool, first, nw=None, B=256, fcut=None):
        import multiprocessing as mp; self.out, self.rank = out, rank; nw = nw or int(os.environ.get('NW', '5')); lib = '%s/lib_%d.npz' % (out, rank); np.savez(lib, C=H.C.C, b=H.C.b); cx = mp.get_context('spawn'); self.q, self.r, self.busy = cx.Queue(24), cx.Queue(), cx.Value('i', 0); self.wait = []; self.n = {}
        self.pr = [cx.Process(target=run, args=(out, rank, H.dirs, self.q, self.r, self.busy, B), daemon=True)]; self.pr[0].start(); os.environ['JAX_PLATFORMS'] = 'cpu'
        self.pr += [cx.Process(target=ghosthop.worker, args=(H.seed, rank, nrank, w, nw, first, H.dirs + [out], pool, lib, self.q), daemon=True) for w in range(nw)]; [p.start() for p in self.pr[1:]]; os.environ.pop('JAX_PLATFORMS')
    def start(self, basin): pass
    def stop(self):
        self.busy.value = 0; open('%s/STOP%d' % (self.out, self.rank), 'w').close(); self.pr[0].join(40); os.remove('%s/STOP%d' % (self.out, self.rank))
    def drain(self):
        import queue
        while True:
            try: a = self.r.get_nowait()
            except queue.Empty: break
            if isinstance(a, dict): self.n = a
            else: self.wait.append(a)
        self.wait.sort(key=lambda a: a[0]); del self.wait[512:]
        if not self.pr[0].is_alive(): raise RuntimeError('the filter process has ended')
    def next(self, basin):
        self.drain()
        while self.wait:
            f, i, x, s = self.wait.pop(0)
            if basin(x, f - KN.get(LAST, 0.1) - 0.003, ghosthop.DKN): continue
            return i, x, s + ' F %.2f' % f
        return None


def first(f):
    """number of the next child after a restart"""
    return 1 + max([json.loads(l)['top'] for l in open(f)] + [-1]) if os.path.exists(f) else 0


def table(out):
    """yield of the kinds of changes: shares that die at the ages, that are known, that pass"""
    import glob, collections; S = collections.defaultdict(collections.Counter)
    for f in glob.glob(out + '/lm_*.jsonl'):
        for l in open(f):
            for k, q in json.loads(l)['stat'].items(): S[k].update(q)
    H = sorted({r for q in S.values() for r in q if r[0] == 'h'}, key=lambda r: int(r[1:]))
    for k, q in sorted(S.items()): n = sum(q.values()); print('%-7s %8d  ' % (k, n) + '  '.join('%s %.4f' % (r, q[r] / n) for r in H + ['k', 'p']))


if __name__ == '__main__': table(sys.argv[1])
