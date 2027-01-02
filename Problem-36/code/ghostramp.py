"""Global search at the deep level in two steps (deep.py).
  ghost step:  descent with the coil-coil limit switched off.  Coils may pass through each other, so there are few minima, and they are reached from far away.  The value log J of a ghost minimum is the
               value this family could have if the limit cost nothing; only families below the best known value can matter.
  ramp step:   the limit is closed slowly (from CC0 to 0.095 m in NR iterations) from every new ghost minimum: as it is, and with every combination of its crossings led past each other on the other side;
               then the descent goes on at the full limit until convergence.
usage: CUDA_VISIBLE_DEVICES=g python ghostramp.py OUT RANK NRANK HOURS POOL.npz       (POOL: x [n,399], src; rank r takes the designs r, r+NRANK, ...; environment KNOWN=dir,dir: known ghost minima)   or POOL = founders:SEED (random start designs, founders.py) or POOL = hop:SEED:DIR[,DIR] (changed ghost minima, ghosthop.py)
files: OUT/gmin_<r>.npz/.jsonl (ghost minima), OUT/min_<r>.npz/.jsonl (true minima below BEST + KEEP; same format as deephop.py), OUT/log_<r>.jsonl (every finished job), OUT/STOP
Restart: finished jobs are in the log, waiting jobs are rebuilt from the lists; running ones start again."""
import os, sys, json, time, itertools, heapq
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp, deep, gen
B = int(os.environ.get('B', '128')); NIT = 10; CC0, NR = 0.02, int(os.environ.get('NR', '200')); BEST = float(os.environ.get('BEST', '-22.8553')); KEEP = float(os.environ.get('KEEP', '0.15')); NV = int(os.environ.get('NV', '24'))
GAGES = [60, 120, 200, 300, 400, 600, 800]; GCUT = [float(v) for v in os.environ.get('GCUT', '-19.5,-21.0,-22.0,-22.6,-22.8,-22.9,-22.95').split(',')]          # ghost step: ages and largest value allowed there
TRUE = bool(os.environ.get('TRUE'))          # TRUE=1: search at the full coil-coil limit (no closings): the 'ghost' lists then hold designs at the true limits
if TRUE: GAGES = [30, 60, 120, 200, 300, 400, 600, 800, 1200, 2000]
RCUT = [float(v) for v in os.environ['RCUT'].split(',')] if os.environ.get('RCUT') else None          # ramp step: largest values at the ages 80, 160, 200, 201, 300, 400, 550 (designs that became good were far below)
RAGES = [40, 80, 120, 160, 200, 300, 400, 550, 750, 1000, 1400, 2000]


def label(x):
    import gather; return str(gather.label(np.asarray(x)[None])[0])


def _ph(t, d=0):
    K = np.arange(1, 17.0); a = t * K + d * np.pi / 2; m = np.zeros(33); m[1::2] = np.sin(a) * K ** d; m[2::2] = np.cos(a) * K ** d; m[0] = d == 0; return m


def refine(c, k, it=15):
    """exact closest approach near the contact k of gen.contacts (Newton); returns the contact with exact d, unit direction e (the common normal of both curves) and the positions s, t"""
    i, j = k['i'], k['j']; A, C = c[i], c[j] * gen.T4[k['G']][:, None]; s, t = 2 * np.pi * k['p'] / gen.N, 2 * np.pi * k['q'] / gen.N
    for _ in range(it):
        r = A @ _ph(s) - C @ _ph(t); a, b = A @ _ph(s, 1), -(C @ _ph(t, 1)); H = np.array([[a @ a + r @ (A @ _ph(s, 2)), a @ b], [a @ b, b @ b - r @ (C @ _ph(t, 2))]]); w = np.linalg.eigvalsh(H)
        if w[0] < 1e-3 * w[1]: H += np.eye(2) * (1e-3 * w[1] - w[0])
        h = -np.linalg.solve(H, np.array([r @ a, r @ b])); m = np.abs(h).max(); h *= min(1, 0.05 / max(m, 1e-12)); s += h[0]; t += h[1]
        if m < 1e-12: break
    r = A @ _ph(s) - C @ _ph(t); d = np.linalg.norm(r); n = np.cross(A @ _ph(s, 1), C @ _ph(t, 1)); n /= max(np.linalg.norm(n), 1e-300); n *= 1.0 if r @ n >= 0 else -1.0; return dict(k, d=float(d), e=n if k['ang'] > 10 else r / max(d, 1e-12), p=s * gen.N / (2 * np.pi), q=t * gen.N / (2 * np.pi))


def place(c, ks, goal, w=0.25, rounds=4):
    """move the coils so that the signed distance of every contact of the list takes its goal value (negative: on the other side), with bumps at the contacts only"""
    t = np.arange(gen.N) * 2 * np.pi / gen.N; bump = lambda p: np.exp((np.cos(t - 2 * np.pi * p / gen.N) - 1) / w ** 2)[:, None]; U = np.zeros((len(ks), 4, 3, 33)); ks = [dict(k) for k in ks]; goal = np.asarray(goal)
    for k, u in zip(ks, U): u[k['i']] += gen.fit(0.5 * k['e'][None] * bump(k['p'])); u[k['j']] -= gen.fit(0.5 * (gen.T4[k['G']] * k['e'])[None] * bump(k['q']))
    for _ in range(rounds):
        d = np.zeros(len(ks)); A = np.zeros((len(ks), len(ks)))
        for m, k in enumerate(ks):
            if _: r = refine(c, k); k.update(p=r['p'], q=r['q'], e=r['e'] if r['e'] @ k['e'] >= 0 else -r['e'])
            T, a, b = gen.T4[k['G']], _ph(2 * np.pi * k['p'] / gen.N), _ph(2 * np.pi * k['q'] / gen.N); d[m] = k['e'] @ (c[k['i']] @ a - T * (c[k['j']] @ b)); A[m] = [k['e'] @ (u[k['i']] @ a - T * (u[k['j']] @ b)) for u in U]
        if np.abs(d - goal).max() < 1e-3: break
        h = np.linalg.solve(A.T @ A + 1e-4 * np.eye(len(ks)), A.T @ (goal - d)); h *= min(1.0, 0.25 / max(np.abs(h).max(), 1e-9)); c = c + np.tensordot(h, U, 1)
    return c, float(np.abs(d - goal).max())


def crossings(c, dmax=0.11, angle=20):
    """contacts of the design: exact distances, double entries removed; (crossings = angle above the given one, others = nearly parallel passages)"""
    L = []
    for k in gen.contacts(c, dmax):
        r = refine(c, k)
        if r['d'] > dmax or any(r['i'] == q['i'] and r['j'] == q['j'] and r['G'] == q['G'] and abs((r['p'] - q['p'] + 64) % 128 - 64) < 2 and abs((r['q'] - q['q'] + 64) % 128 - 64) < 2 for q in L): continue
        L.append(r)
    L.sort(key=lambda k: k['d']); return [k for k in L if k['ang'] > angle], [k for k in L if k['ang'] <= angle]


def variants(x, rng, dflip=0.03, dmin=0.024):
    """the ghost design and its copies with crossings led past each other on the other side: list of (flipped crossings, x).  Coils that (nearly) intersect are first set dmin apart: the direction of the distance is undefined there"""
    c = x[:396].reshape(4, 3, 33); ks, pa = crossings(c); ks = ks[:10]; pa = pa[:6]; S = [s for r in range(len(ks) + 1) for s in itertools.combinations(range(len(ks)), r)]; n1 = 1 + len(ks)
    if len(S) > NV: S = S[:n1] + [S[i] for i in sorted(n1 + rng.permutation(len(S) - n1)[:max(NV - n1, 0)])]
    out = []
    for s in S:
        y, e = place(c, ks + pa, [-dflip if i in s else max(k['d'], dmin) for i, k in enumerate(ks + pa)]) if len(ks + pa) else (c, 0.0); out.append((s, np.r_[y.ravel(), x[396:]]))
    return out, [(k['i'], k['j'], k['G'], round(k['d'], 4), round(k['ang'])) for k in ks]


class Store:
    """append-only list of designs: <name>_<rank>.npz (x, phi) + .jsonl"""
    def __init__(self, out, name, rank, nrank):
        self.out, self.name, self.rank, self.nrank = out, name, rank, nrank; self.x, self.phi, self.rows = [], [], []; self.D = np.zeros((0, 4, 5)); self.P = np.zeros(0); self.nr = [0] * nrank; self.all = []; f = self.f(rank)
        if os.path.exists(f + '.npz'): z = np.load(f + '.npz'); R = [json.loads(l) for l in open(f + '.jsonl')]; n = min(len(R), len(z['x'])); self.x, self.phi, self.rows = list(z['x'][:n]), list(z['phi'][:n]), R[:n]
        self.read()
    def f(self, r): return '%s/%s_%d' % (self.out, self.name, r)
    def read(self):
        """descriptors of the designs of all processes"""
        for r in range(self.nrank):
            if r == self.rank: X, P = self.x[self.nr[r]:], self.phi[self.nr[r]:]
            else:
                try: z = np.load(self.f(r) + '.npz'); X, P = list(z['x'][self.nr[r]:]), list(z['phi'][self.nr[r]:])
                except Exception: continue
            if len(X): self.all += [(x, p, '%s:g%d:%d' % (self.out, r, self.nr[r] + k)) for k, (x, p) in enumerate(zip(X, P))]; self.D = np.concatenate([self.D, gen.desc(np.array(X))]); self.P = np.r_[self.P, P]; self.nr[r] += len(X)
    def known(self, x, phi, dp, dd):
        m = np.where(np.abs(self.P - phi) < dp)[0]; return len(m) > 0 and gen.ddist(gen.desc(x[None])[0], self.D[m]).min() < dd
    def basin(self, x, phi, dd):
        """is there a design at least as good (to 0.003) within the descriptor distance dd?"""
        m = np.where((self.P <= phi + 0.003) & (self.P >= phi - 0.5))[0]; self.hit = None
        if not len(m): return False
        d = gen.ddist(gen.desc(x[None])[0], self.D[m]); k = int(d.argmin()); self.hit = int(m[k]); return bool(d[k] < dd)
    def add(self, x, phi, row):
        self.x.append(x); self.phi.append(phi); self.rows.append(row); f = self.f(self.rank); np.savez(f + '.tmp.npz', x=np.array(self.x), phi=np.array(self.phi)); os.replace(f + '.tmp.npz', f + '.npz')
        with open(f + '.jsonl', 'a') as g: g.write(json.dumps(row) + '\n')
        self.read(); return len(self.x) - 1


def main():
    out, rank, nrank, hours, pool = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]; os.makedirs(out, exist_ok=True); D = deep.Deep(); CC = D.lim['cc']; lg = '%s/log_%d.jsonl' % (out, rank); done = set(); hits = {}
    if os.path.exists(lg): done = {json.loads(l)['job'] for l in open(lg)}
    G, T = Store(out, 'gmin', rank, nrank), Store(out, 'min', rank, nrank); Q = []; t0 = time.time(); tend = t0 + 3600 * hours; stamp = lambda: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    hop = None
    if pool.startswith('hop:'):
        import ghosthop; _, seed, dirs = pool.split(':', 2); seed = int(seed); hop = ghosthop.Hop(seed, rank, dirs.split(','), os.environ.get('START', 'runs/gr_a/pool.npz')); kx, kp = ghosthop.load(os.environ['KNOWN'].split(','))[:2] if os.environ.get('KNOWN') else (hop.X, hop.P); G.D = np.concatenate([gen.desc(np.array(kx)), G.D]); G.P = np.r_[kp, G.P]          # KNOWN: other list of known minima than the parents (ghost parents, closed children)
        first = 0; f = '%s/lm_%d.jsonl' % (out, rank)
        STREAM = bool(os.environ.get('STREAM'))
        if STREAM: import stream; first = stream.first(f)
        elif os.path.exists(f): first = 1 + max([a[0] for l in open(f) for a in json.loads(l)] + [-1])
        feed = (stream if STREAM else ghosthop).Feed(hop, out, rank, nrank, os.environ.get('START', 'runs/gr_a/pool.npz'), first, fcut=float(os.environ.get('FCUT', '-21.5'))); print('hop: %d parents, %d families, first child %d' % (len(hop.X), len(hop.F), first), flush=True); feed.start(G.basin)
    elif pool.startswith('founders:'): import founders; seed = int(pool.split(':')[1]); nxt = 1 + max([int(j[1:]) for j in done if j[0] == 's'] + [rank - nrank]); new_start = lambda i: founders.make(seed, i); todo = itertools.count(nxt if (nxt - rank) % nrank == 0 else nxt + (rank - nxt) % nrank, nrank)
    else: z = np.load(pool); X, src = z['x'], z['src']; new_start = lambda i: (X[i], str(src[i])); todo = iter([i for i in range(rank, len(X), nrank) if 's%d' % i not in done])
    KN_ = not hop and bool(os.environ.get('KNOWN'))                         # pool with a list of known ghost minima (directories): designs that arrive in one of their basins are only counted
    if KN_: import ghosthop; kx, kp = ghosthop.load(os.environ['KNOWN'].split(','))[:2]; G.D = np.concatenate([gen.desc(np.array(kx)), G.D]); G.P = np.r_[kp, G.P]; print('known ghost minima', len(kp), flush=True)
    N0 = json.load(open(out + '/n0.json'))[str(rank)] if os.path.exists(out + '/n0.json') else 0
    def push(k):
        """queue the ramp jobs of the ghost minimum k"""
        x = np.asarray(G.x[k]); V, ks = variants(x, np.random.default_rng([rank, k]))
        for v, (s, y) in enumerate(V):
            j = '%s%d:%d' % ('q' if k < N0 else 'r', k, v)          # q: second pass over the ghost minima found before the flips were repaired (1 Jan, 02:55 UTC)
            if j not in done: heapq.heappush(Q, (G.phi[k] + 0.03 * len(s), j, k, list(s), y))
        return ks
    for k in range(0 if TRUE else len(G.x)): push(k); print('ghost', k, 'queue', len(Q), flush=True) if k % 50 == 49 else None
    tl = tb = time.time(); S = None; info = [None] * B; its = np.zeros(B, int); X0 = np.zeros((B, 399)); buf = []; tot = 0; saved = time.time(); st = dict(start=0, gcut=0, gknown=0, gnew=0, ramp=0, rcut=0, rknown=0, rnew=0); put_ = jax.jit(lambda S, m, N: jax.tree.map(lambda a, b: jnp.where(m.reshape((-1,) + (1,) * (a.ndim - 1)), b, a), S, N)); empty = False
    while time.time() < tend and not (os.path.exists(out + '/STOP') or os.path.exists(out + '/STOP%d' % rank)):
        free = [k for k in range(B) if info[k] is None]
        if hop and STREAM:                                                    # filter and deep engine take turns (sharing the GPU slows the deep engine down ten times): it runs when half a batch is ready, until a quarter is left
            feed.drain(); nr = B - len(free) + len(feed.wait) + (B if Q else 0)
            if not feed.busy.value:
                if nr < B // 2 and not (nr and time.time() - tl > 150): time.sleep(0.3); continue
                feed.busy.value = 1; time.sleep(1.0); tb = time.time()
            elif nr < B // 4 and time.time() - tb > 5: feed.busy.value = 0; tl = time.time(); continue
        if len(free) >= (1 if hop and STREAM else 8) or S is None or (empty and not Q):
            idx, nx, c0, dc = [], [], [], []; ng = sum(1 for I in info if I and I['ph'] == 'g')
            for k in free:
                job = None
                if Q and (ng >= B // 2 or empty): job = heapq.heappop(Q)
                elif not empty:
                    i = None
                    if hop:
                        a = feed.next(G.basin)
                        if a: i, y, sr = a                                          # nothing waiting: a closing is taken instead, or the slot stays free
                    else: i = next(todo, None)
                    if i is None: empty = not hop
                    else:
                        try: y, sr = (y, sr) if hop else new_start(i)
                        except Exception as e: done.add('s%d' % i); continue
                        if not np.all(np.isfinite(y)): continue
                        info[k] = dict(job='s%d' % i, ph='g', src=sr, at=[]); idx.append(k); nx.append(y); c0.append(CC if TRUE else -1.0); dc.append(0.0); ng += 1; st['start'] += 1; continue
                if job is None and Q: job = heapq.heappop(Q)
                if job is None: continue
                _, j, g, s, y = job; info[k] = dict(job=j, ph='r', g=g, s=s, at=[]); idx.append(k); nx.append(y); c0.append(CC0); dc.append((CC - CC0) / NR); st['ramp'] += 1
            if idx:
                N = np.repeat(np.asarray(nx[:1]), B, 0) if S is None else np.array(S['x']); N[idx] = nx; X0[idx] = nx; a, b = np.full(B, CC), np.zeros(B); a[idx] = c0; b[idx] = dc; I_ = D.init(N, a, b); m = np.zeros(B, bool); m[idx] = True; S = I_ if S is None else put_(S, jnp.asarray(m), I_); its[idx] = 0
            if all(I is None for I in info):
                if empty and not Q: break
                time.sleep(0.2 if hop else 0); continue
        S, H = D.run(S, NIT); its += NIT; tot += NIT * sum(I is not None for I in info); phi, J, vi = (np.asarray(H[q][-1]) for q in ('phi', 'J', 'viol')); x = None
        for k in range(B):
            I, n = info[k], int(its[k])
            if I is None or n not in (GAGES if I['ph'] == 'g' else RAGES): continue
            A = GAGES if I['ph'] == 'g' else RAGES; c = A.index(n); p = float(phi[k]) if np.isfinite(phi[k]) else 99.0; gain = (I['at'][-1] - p) / (n - A[c - 1]) * 100 if I['at'] else 9.0; I['at'].append(round(p, 4)); why = None; row = dict(job=I['job'])
            if I['ph'] == 'g':
                if p > GCUT[c]: why = 'cut'; st['gcut'] += 1
                elif n >= (30 if TRUE else 60 if hop or KN_ else 200):
                    if x is None: x = np.asarray(S['x'])
                    if (G.basin(x[k], p, ghosthop.DKN) if hop or KN_ else G.known(x[k], p, 2e-3, 0.02)): why = 'known'; st['gknown'] += 1; row['hit'] = G.hit if hop or KN_ else None          # number of the known minimum: parents first, then the list of this run
                    elif n < 200: pass
                    elif TRUE and p < BEST + 0.06 and abs(gain) > 2.5e-4 and n < A[-1]: pass                    # near the best value: until convergence
                    elif gain < 3e-3 or n == A[-1]:
                        if p < GCUT[-1]: why = 'new'; st['gnew'] += 1; q = G.add(x[k].copy(), p, dict(id='%d:%d' % (rank, len(G.x)), phi=round(p, 6), J=float(J[k]), viol=float(vi[k]), its=n, src=I['src'], job=I['job'], cls=label(x[k]), time=stamp())); ks = [] if TRUE else push(q); row.update(g=q, crossings=ks)
                        else: why = 'cut'; st['gcut'] += 1
                        if TRUE and why == 'new' and p < BEST + 0.06: T.add(x[k].copy(), p, dict(id='%d:%d' % (rank, len(T.x)), phi=round(p, 7), J=float(J[k]), viol=float(vi[k]), its=n, a='g%d:%d' % (rank, q), b=None, kind='hop', amp=0.0, info=I['src'], n=I['job'], seed=[pool, I['job']], at=I['at'], time=stamp()))
            else:
                lim = np.interp(n, [80, 160, 200, 201, 300, 400, 550], RCUT) if RCUT else BEST + (0.1 if n <= NR else KEEP)
                if p > lim and (n > 40): why = 'cut'; st['rcut'] += 1
                elif n >= NR + 200:
                    if x is None: x = np.asarray(S['x'])
                    if vi[k] > 3e-3: why = 'infeasible' if n == A[-1] else None; st['rcut'] += n == A[-1]
                    elif T.known(x[k], p, 6e-4, 0.004): why = 'known'; st['rknown'] += 1
                    elif (n >= NR + 200 and abs(gain) < 2.5e-4 and vi[k] < 3e-3) or n == A[-1]: why = 'new'; st['rnew'] += 1; T.add(x[k].copy(), p, dict(id='%d:%d' % (rank, len(T.x)), phi=round(p, 7), J=float(J[k]), viol=float(vi[k]), its=n, a='g%d:%d' % (rank, I['g']), b=None, kind='ramp', amp=0.0, info='flips %s' % I['s'], n=I['job'], seed=[pool, I['job']], at=I['at'], time=stamp())); row['m'] = len(T.x) - 1
                row.update(g=I['g'], s=I['s'])
            if why: row.update(ph=I['ph'], why=why, its=n, phi=round(p, 5), at=I['at']); row.update(src=I['src']) if I['ph'] == 'g' else None; buf.append(json.dumps(row)); done.add(I['job']); info[k] = None
        if time.time() - saved > 60 or (os.path.exists(out + '/STOP') or os.path.exists(out + '/STOP%d' % rank)) or time.time() > tend:
            with open(lg, 'a') as f: f.write(''.join(b + '\n' for b in buf)); buf = []
            saved = time.time(); G.read(); T.read(); o = np.argsort(G.P)[:5]; q = np.argsort(T.P)[:6]; print(time.strftime('%H:%M:%S', time.gmtime()), '%.0f it/s' % (tot / (time.time() - t0)), ' '.join('%s %d' % a for a in st.items()), 'queue %d' % len(Q), '' if not hop else 'children ' + ' '.join('%s %d' % a for a in feed.n.items()) + ' waiting %d' % len(feed.wait), '| ghost best', np.round(G.P[o], 4), '(%d)' % len(G.P), '| true best', np.round(T.P[q], 4), '(%d)' % len(T.P), flush=True)
    with open(lg, 'a') as f: f.write(''.join(b + '\n' for b in buf))
    if hop and STREAM: feed.stop()                                            # the filter ends by itself: a client of the multi-process service must not be killed in the middle of a kernel


if __name__ == '__main__': main()
