"""start designs for ghostramp.py made from known ghost minima: whole coils are replaced, exchanged, merged, split or moved (POOL = hop:SEED:DIR[,DIR...]).
Parents: the ghost minima of the given ghostramp directories and of the running search, drawn by family (families = clusters of the coil descriptors, Boltzmann weight of the lowest value of the family), and with
probability POOLP designs of the start pool.  New coils come from a library (coils of ghost minima, coils of the pool, random coils) and are chosen by the residual that is left after a linear fit of the
currents (screen.py).  Child i of seed s is a function of (s, i) and of the lists of parents at that time; its parents are recorded by name."""
import os, sys, json, glob, time, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, starts, jump, screen, reconnect
KINDS = dict(rec1=0.24, rec2=0.18, rec1r=0.08, rec2b=0.06, merge=0.05, split=0.05, graft=0.04, cross=0.10, rigid=0.06, noise=0.04, blend=0.05, ref=0.04, swap=0.01, recon=0.08); TRUE = bool(os.environ.get('TRUE')); POOLP = float(os.environ.get('POOLP', '0.2')); TEMP = float(os.environ.get('TEMP', '0.3')); 
if TRUE: KINDS.update(rec1=0.26, rec2=0.10, rec2b=0.06, rec1r=0.02, split=0.02, merge=0.01, graft=0.03, cross=0.12, flip=0.08, roll=0.04, recon=0.06, rigid=0.10, blend=0.06, ref=0.06, swap=0.02)          # search at the true limits: the sides of the crossings matter
if os.environ.get('FOUND'): KINDS = {**{k: 0.0 for k in KINDS}, 'found': 1.0}          # fresh random designs only (founders.py)
if 'KINDSET' in os.environ: KINDS = {a.split(':')[0]: float(a.split(':')[1]) for a in os.environ['KINDSET'].split(',')}
LOOPS = int(os.environ.get('LOOPS', '0')); DFAM = 0.15; DKN = float(os.environ.get("DKN", "0.1")); PAUSE = float(os.environ.get('PAUSE', '6'))


def load(dirs):
    X, P, I = [], [], []
    for d in dirs:
        for f in sorted(glob.glob(d + '/gmin_*.npz')):
            r = f.split('gmin_')[-1][:-4]; z = np.load(f); X += list(z['x']); P += list(z['phi']); I += ['%s:g%s:%d' % (d, r, k) for k in range(len(z['x']))]
    return X, P, I


def order(c, cur):
    """a reference coil for which all currents lie in [0.5, 1.5] becomes the first one (if there is one); currents clipped"""
    cur = np.maximum(cur, cur.max() / 2.98); r = [i for i in range(4) if cur[i] * 1.5 >= cur.max() * 0.999 and cur[i] * 0.5 <= cur.min() * 1.001]; i = r[0] if r else int(np.argmin(np.abs(cur - np.sqrt(cur.max() * cur.min())))); q = [i] + [z for z in range(4) if z != i]; c, cur = c[q], cur[q]; return c, np.r_[1.0, np.clip(cur[1:] / cur[0], 0.502, 1.498)]


def free_loop(rng):
    """ellipse of any orientation near the plasma (the saddle loops of gen.py all lie nearly tangential to it)"""
    t = np.arange(64) * 2 * np.pi / 64
    while True:
        k = int(rng.integers(len(screen.X))); n = screen.NRM[k] / np.linalg.norm(screen.NRM[k]); q = rng.normal(size=(3, 3)); q = np.linalg.qr(q)[0]; a, b = rng.uniform(0.34, 0.85, 2); o = screen.X[k] + rng.uniform(0.25, 1.1) * n
        p = o + a * np.cos(t)[:, None] * q[0] + b * np.sin(t)[:, None] * q[1]
        if np.sqrt(((p[:, None] - screen.X[None]) ** 2).sum(-1)).min() > 0.25: c = np.zeros((3, 33)); c[:, 0] = o; c[:, 2] = a * q[0]; c[:, 1] = b * q[1]; return c


NEG = bool(os.environ.get('NEG'))


def signed(x):
    """turns of the four coils around the plasma, with sign (majority of the current positive)"""
    import fineclass; w = fineclass.windings_fast(np.asarray(x)[None])[0, :, 0]; return w if w @ np.r_[1.0, x[396:]] >= 0 else -w


def phys(c, cur):
    """currents in units of the total current linked with the plasma (same field strength for every design)"""
    return cur / max(abs(float(screen.links(c) @ cur)), 0.3)


class Hop:
    def __init__(self, seed, rank, dirs, pool, nlib=5000, lib=None):
        self.seed = seed; self.dirs = list(dirs); self.X, self.P, self.I = load(dirs); self.n0 = len(self.X); rng = np.random.default_rng([seed, rank, 9]); z = np.load(pool); self.PX, self.PS = z['x'][:8000], z['src'][:8000]; p = starts.draw_params(rng); p['big'] = 0.5; self.p = p; self.seen = set(self.I)
        if lib: q = np.load(lib); self.C = screen.Candidates(q['C'], q['b']); self.fam(); return
        A = [np.array(self.X)[:, :396].reshape(-1, 3, 33)] if self.X else []; A.append(self.PX[:, :396].reshape(-1, 3, 33)[rng.choice(4 * len(self.PX), nlib // 2, replace=False)]); ch = list('SSSSwwWWQPaaEMRGGJA'); A.append(np.array([gen.coil_random(rng, ch[i % len(ch)], dict(starts.draw_params(rng), big=0.5)) for i in range(nlib // 2)])); A.append(np.array([free_loop(rng) for _ in range(LOOPS)])) if LOOPS else None; C = np.concatenate(A)
        L = gen.lengths(np.concatenate([np.repeat(C[:, None], 4, 1).reshape(len(C), -1), np.ones((len(C), 3))], 1))[:, 0]; C = C[(L < 16) & np.isfinite(L)]; self.C = screen.Candidates(C); self.fam()
    def add(self, x, phi, name): self.X.append(x); self.P.append(phi); self.I.append(name)
    def reread(self):
        for x, p, n in zip(*load(self.dirs)):
            if n not in self.seen: self.add(x, p, n); self.seen.add(n)
        self.fam()
    def fam(self):
        o = np.argsort(self.P); D = gen.desc(np.array(self.X)[o]); H = []; self.F = []
        for i, d in zip(o, D):
            k = int(np.argmin(gen.ddist(d, np.array(H)))) if H else -1
            if H and gen.ddist(d, np.array(H)[k:k + 1])[0] < DFAM: self.F[k].append(int(i))
            else: H.append(d); self.F.append([int(i)])
        f = np.array([self.P[q[0]] for q in self.F]); w = np.exp(-(f - f.min()) / TEMP); self.w = w / w.sum(); self.nf = len(self.X)
    def parent(self, rng):
        if rng.random() < POOLP or not self.X: k = int(rng.integers(len(self.PX))); return self.PX[k], str(self.PS[k])
        q = self.F[int(rng.choice(len(self.F), p=self.w))]; k = q[0] if rng.random() < 0.5 else q[int(rng.integers(len(q)))]; return self.X[k], self.I[k]
    def make(self, i):
        if len(self.X) > self.nf + 10: self.fam()
        rng = np.random.default_rng([self.seed, i])
        for _ in range(12):                                                       # the limit is 24.1 m: designs far above it need too many iterations
            x, s = self.child(rng, i)
            ok = os.environ.get('FOUND') or np.isfinite(x).all() and gen.lengths(x[None])[0].sum() < 26.5
            if ok and NEG: ok = signed(x).min() < 0          # search among the designs with a coil that links the plasma in the opposite sense
            if ok: break
        return (x, s) if ok or not NEG else (np.full(399, np.nan), s)
    def child(self, rng, i):
        kind = str(rng.choice(list(KINDS), p=np.array(list(KINDS.values())) / sum(KINDS.values())))
        if kind == 'found' and os.environ.get('CLS'):                              # systematic scan of all combinations of coil types (knots.py); the combination takes the place of the kind
            import knots, starts; r = np.random.default_rng([self.seed, i, 78]); p = starts.draw_params(r); p['big'] = 0.0; (c, cur), s = knots.make(r, p); return np.r_[c.ravel(), cur[1:] / cur[0]], 'hop %d:%d %s of compact' % (self.seed, i, s)
        if kind == 'found': import founders; x, s = founders.make(self.seed, i); return x, 'hop %d:%d found of %s' % (self.seed, i, ' '.join(s.split()[2:]))
        x, a = self.parent(rng); x = np.asarray(x, float); c, cur = x[:396].reshape(4, 3, 33).copy(), np.r_[1.0, x[396:]]; b = None
        if kind in ('rec1', 'rec2', 'rec2b', 'rec1r', 'merge', 'split', 'graft'):
            q = np.r_[gen.centroid_canon(c).ravel(), x[396:]]; scr = None if kind == 'rec1r' else self.C; c, cur, k = jump.jump(rng, q, self.p, None, kind[:4] if kind[:3] == 'rec' else kind, scr, screen.bn_cpu(q[:396].reshape(4, 3, 33)) if scr is not None else None, 0.0, 1.0 if kind == 'rec2b' else 0.0)
        elif kind in ('cross', 'blend'):
            y, b = self.parent(rng); y = np.asarray(y, float); d, cd = y[:396].reshape(4, 3, 33).copy(), np.r_[1.0, y[396:]]; cur, cd = phys(c, cur), phys(d, cd)
            if kind == 'cross': n = int(rng.integers(1, 3)); m, o = rng.permutation(4)[:n], rng.permutation(4)[:n]; c[m] = d[o]; cur[m] = cd[o]
            else: c, cur = gen.centroid_canon(c), cur; d, cd, _ = gen.align(c, cur, gen.centroid_canon(d), cd); f = float(rng.choice([-0.6, 0.5, 0.5, 1.6])); c = c + f * (d - c); cur = np.maximum(cur + f * (cd - cur), 0.1 * cur.max())
        elif kind == 'rigid':
            for j in rng.permutation(4)[:rng.integers(1, 3)]: c[j] = gen.rigid(rng, c[j], float(rng.choice([0.1, 0.2, 0.4])), float(rng.choice([0.2, 0.5, 1.0]))); c[j, :, 1:] *= 1 + 0.15 * rng.normal()
        elif kind == 'noise':
            am = float(rng.choice([0.05, 0.1, 0.2]))
            for j in range(4): c[j] = gen.noise(rng, c[j], am, 6, 1.5)
        elif kind == 'ref':                                                       # another coil becomes the reference: other currents are possible then
            j = int(rng.integers(1, 4)); q = [j] + [z for z in range(4) if z != j]; c, cur = c[q], cur[q]; cur = cur / cur[0] * np.exp(0.15 * rng.normal(size=4)); cur = np.r_[1.0, np.clip(cur[1:] / cur[0], 0.502, 1.498)]
        elif kind == 'close':                                                     # a ghost minimum is opened: random sides for its crossings (and sometimes for the parallel contacts), then a small displacement
            import ghostramp as gr; self.cr = getattr(self, 'cr', {}); ks, pa = self.cr[a] if a in self.cr else self.cr.setdefault(a, gr.crossings(c)); ks, pa = ks[:10], pa[:6]; L = ks + pa; u = rng.random(len(L)) < np.r_[np.full(len(ks), rng.choice([0.0, 0.2, 0.4])), np.full(len(pa), rng.choice([0.0, 0.0, 0.3]))]
            if L: o = float(rng.choice([0.03, 0.06])); c = gr.place(c, L, [-o if f else max(k['d'], o) for k, f in zip(L, u)], rounds=2)[0]
            am = float(rng.choice([0.0, 0.01, 0.02, 0.04, 0.07]))
            for j in range(4): c[j] = gen.noise(rng, c[j], am, 6, 1.5) if am else c[j]
        elif kind == 'recon':                                                     # a coil is rejoined with its own mirror image where both pass each other (reconnect.py); then a small displacement
            R = reconnect.reconnections(x, 0.3)
            if R: c = R[int(rng.integers(len(R)))][1]; cur = np.r_[1.0, c[396:]]; c = c[:396].reshape(4, 3, 33).copy()
            for j in range(4): c[j] = gen.noise(rng, c[j], 0.02 if R else 0.1, 6, 1.5)
        elif kind in ('flip', 'roll'): c, cur = gen.mutate(rng, kind, x, None, None); c, cur = np.array(c, float), np.array(cur, float)
        elif kind == 'swap': j, k = rng.permutation(4)[:2]; cur[j], cur[k] = cur[k], cur[j]
        if kind != 'ref': c, cur = order(np.asarray(c, float), np.asarray(cur, float))
        return np.r_[np.asarray(c).ravel(), cur[1:]], 'hop %d:%d %s of %s%s' % (self.seed, i, kind, a, ' and ' + b if b else '')


def worker(seed, rank, nrank, w, nw, first, dirs, pool, lib, q):
    """process that makes children rank + nrank * (w + nw * k) >= first and puts them into the queue in groups of 16"""
    H = Hop(seed, rank, dirs, pool, lib=lib); i = rank + nrank * w
    while i < first: i += nrank * nw
    t = time.time(); L = []
    while True:
        if time.time() - t > 60: H.reread(); t = time.time()
        try: x, s = H.make(i); L.append((i, x, s)) if np.isfinite(x).all() else None
        except Exception as e: print('child', i, repr(e)[:200], flush=True)
        i += nrank * nw
        if len(L) >= 16: q.put(L); L = []


class Feed:
    """children made by NW processes, first descent with the coarse engine (prelm.py); next(known) gives the best waiting child that passed the filter"""
    def __init__(self, H, out, rank, nrank, pool, first, nw=5, B=256, fcut=-20.5):
        import multiprocessing as mp, prelm; self.lib = '%s/lib_%d.npz' % (out, rank); np.savez(self.lib, C=H.C.C, b=H.C.b); os.environ['JAX_PLATFORMS'] = 'cpu'; cx = mp.get_context('spawn'); self.q = cx.Queue(24); self.pr = [cx.Process(target=worker, args=(H.seed, rank, nrank, w, nw, first, H.dirs + [out], pool, self.lib, self.q), daemon=True) for w in range(nw)]
        [p.start() for p in self.pr]; os.environ.pop('JAX_PLATFORMS'); self.P = prelm.PreLM(B); self.B, self.fcut, self.wait, self.f = B, fcut, [], '%s/lm_%d.jsonl' % (out, rank); self.n = dict(made=0, high=0, known=0, passed=0); self.lock = threading.Lock()
    def start(self, basin):
        def loop():
            while True:
                self.fill(basin); t = time.time()
                while time.time() - t < PAUSE and len(self.wait) > 16: time.sleep(0.05)          # the deep engine gets the GPU for PAUSE seconds after every batch of 256
        threading.Thread(target=loop, daemon=True).start()
    def fill(self, basin):
        """one batch of children through the coarse descent"""
        L = []
        while len(L) < self.B: L += self.q.get()
        L = L[:self.B]; x, F = self.P.run(np.array([a[1] for a in L]), ghost=not TRUE, n=(40, 100) if TRUE else (40, 60)); row = []
        for (i, _, s), y, f in zip(L, x, F):
            r = 'high' if not f < self.fcut else 'known' if basin(y, f, DKN) else 'passed'; self.n['made'] += 1; self.n[r] += 1; row.append([i, s.split()[2], round(float(f), 2), r[0]])
            if r == 'passed':
                with self.lock: self.wait.append((float(f), i, y, s))
        with self.lock: self.wait.sort(key=lambda a: a[0]); del self.wait[2 * self.B:]          # the best ones first; the others are dropped when better ones arrive
        with open(self.f, 'a') as g: g.write(json.dumps(row) + '\n')
    def next(self, basin):
        while True:
            with self.lock:
                if not self.wait: return None
                f, i, x, s = self.wait.pop(0)
            if basin(x, f, DKN): self.n['known'] += 1; continue                   # found by another design in the meantime
            return i, x, s + ' F %.2f' % f


if __name__ == '__main__':                                                        # self test: time per child, lengths
    t = time.time(); H = Hop(1, 0, sys.argv[1].split(','), 'runs/gr_a/pool.npz'); print('%d parents in %d families, %d coils in the library, %.0f s' % (len(H.X), len(H.F), len(H.C.C), time.time() - t)); t = time.time()
    for i in range(40): x, s = H.make(i); print(s, np.round(gen.lengths(x[None])[0], 1), np.round(x[396:], 2), np.isfinite(x).all())
    print('%.0f ms per child' % (25 * (time.time() - t)))
