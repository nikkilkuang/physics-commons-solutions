"""Basin hopping between deep minima with the batched polisher (deep.py).  Every slot of the batch carries one child = changed copy of a known minimum (deepgen.py); it is stopped as soon as it has fallen
into a known minimum, is hopeless for its age, or has converged to a new minimum, which then joins the list of parents.
usage: CUDA_VISIBLE_DEVICES=g python deephop.py OUT RANK NRANK HOURS SEED
files: OUT/ref.npz (from deephop_init.py: start minima x, phi, J, src in one frame; donors dx, dphi, dsrc), OUT/min_<rank>.npz + .jsonl (new minima of this process: final and start coils; seed, parent, donor,
change), OUT/log_<rank>.jsonl (one short line per child), OUT/run_<rank>.npz (running children), OUT/weights.json (optional: weights of the kinds of change), OUT/STOP
A child is a function of (SEED, RANK, counter), its parent, its donor and its kind; all are in the log."""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp, deep, deepgen as dg, gen
from deepsearch import Slots
B = int(os.environ.get('B', '128')); NIT = 20; NK = 16; TAU = float(os.environ.get('TAU', '0.01'))
AGES = [40, 80, 120, 200, 300, 460, 700, 1000, 1500, 2200]; CUT = [float(v) for v in os.environ.get('CUT', '4,1.2,0.6,0.25,0.14,0.08,0.045,0.03,0.02,0').split(',')]
KNOWN, DMM, CONV, KEEPMIN = 8e-4, 1.2e-3, 1.2e-4, 0.1          # recognition of a known minimum (phi, rms distance in m), convergence per 100 iterations, new minima are kept up to this distance from the best


class Minima:
    """known minima of all processes: start list, own ones, those of the other processes (read again every few minutes)"""
    def __init__(self, out, rank, nrank):
        z = np.load(out + '/ref.npz', allow_pickle=True); self.out, self.rank, self.nrank = out, rank, nrank; self.ref = z['x'][0]; self.ids = ['i:%d' % k for k in range(len(z['x']))]; self.x = list(z['x']); self.phi = list(z['phi']); self.src = list(z['src']); self.don = z['dx']; self.nread = {r: 0 for r in range(nrank)}; self.own = []; self.cnt = {}; self.hits = {}; self.read()
    def read(self):
        for r in range(self.nrank):
            f = '%s/min_%d.npz' % (self.out, r)
            if (r == self.rank and self.own) or not os.path.exists(f): continue
            try: z = np.load(f)
            except Exception: continue
            n = self.nread[r]
            for k in range(n, len(z['x'])): self.ids.append('%d:%d' % (r, k)); self.x.append(z['x'][k]); self.phi.append(float(z['phi'][k])); self.src.append('')
            self.nread[r] = len(z['x'])
            if r == self.rank: self.own = [dict(x=z['x'][k], x0=z['x0'][k], phi=float(z['phi'][k])) for k in range(len(z['x']))]
    def frame(self, x):
        c, cur = dg.split(self.ref); d, cd = dg.split(x); e, ce, _ = gen.align(c, cur, d, cd); return dg.join(e, ce)
    def known(self, x, phi):
        """number of the known minimum at which a design has arrived (None: none)"""
        p = np.array(self.phi); m = np.where(np.abs(p - phi) < KNOWN)[0]
        if not len(m): return None
        y = self.frame(x); best = (DMM, None)
        for k in m[np.argsort(np.abs(p[m] - phi))][:40]:
            d = np.sqrt((dg.dist(y, self.x[k])[:, 0] ** 2).mean())
            if d < best[0]: best = (d, int(k))
            if d < 0.5e-3: break
        return best[1]
    def add(self, x, x0, phi, row):
        k = len(self.own); self.own.append(dict(x=x, x0=x0, phi=phi)); self.ids.append('%d:%d' % (self.rank, k)); self.x.append(x); self.phi.append(phi); self.src.append(''); f = '%s/min_%d.npz' % (self.out, self.rank); np.savez(f + '.tmp.npz', x=np.array([o['x'] for o in self.own]), x0=np.array([o['x0'] for o in self.own]), phi=np.array([o['phi'] for o in self.own])); os.replace(f + '.tmp.npz', f); self.nread[self.rank] = k + 1
        with open('%s/min_%d.jsonl' % (self.out, self.rank), 'a') as g: g.write(json.dumps(dict(id=self.ids[-1], phi=round(phi, 7), **row)) + '\n')
    def parent(self, rng):
        p = np.array(self.phi); c = np.array([self.cnt.get(i, 0) for i in self.ids]); w = np.exp(-(p - p.min()) / TAU) / np.sqrt(1 + c / 200); return int(rng.choice(len(p), p=w / w.sum()))
    def donor(self, rng, a):
        """another minimum (half of the cases) or any design of the donor pool, in the common frame"""
        if rng.random() < 0.5 and len(self.x) > 1:
            p = np.array(self.phi); w = np.exp(-(p - p.min()) / 0.05); w[a] = 0; b = int(rng.choice(len(p), p=w / w.sum())); return self.x[b], self.ids[b]
        b = int(rng.integers(len(self.don))); return self.don[b], 'd:%d' % b


def main():
    out, rank, nrank, hours, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); M = Minima(out, rank, nrank); D = deep.Deep(); S = Slots(D, B); t0 = time.time(); tend = t0 + 3600 * hours; lg = '%s/log_%d.jsonl' % (out, rank); cnt = 0; X0 = np.zeros((B, 399)); val = [None] * B; stat = {}; W = dict(dg.KINDS); nch = nnew = 0; tot = 0.0; best0 = min(M.phi); saved = time.time(); buf = []
    if os.path.exists(lg):
        for l in open(lg):
            r = json.loads(l); cnt = max(cnt, r['n'] + 1); M.cnt[r['a']] = M.cnt.get(r['a'], 0) + 1
    def soft(x, xi, mu, amp):
        """displacement drawn from the Gaussian distribution with the inverse of (Gauss-Newton Hessian + mu metric) as covariance, scaled to the largest displacement amp: far along soft directions, little along stiff ones"""
        R, A, AI, _ = D.F.resid_jac_fast(x); J = jnp.sum(R * R); A = jnp.concatenate([A.reshape(R.shape[0], 396), AI], 1); L = jnp.linalg.cholesky(D.addD(2 / J * (A.T @ A), D.metric(D.nodes(x[:396].reshape(4, 3, 33))), mu)); d = jax.scipy.linalg.solve_triangular(L.T, xi, lower=False); u = jnp.sqrt(jnp.max(jnp.sum(jnp.einsum('iak,qk->iqa', d[:396].reshape(4, 3, 33), D.F.B0) ** 2, -1))); return x + d * amp / u
    soft = jax.jit(jax.vmap(soft)); ck = '%s/run_%d.npz' % (out, rank)
    if os.path.exists(ck):
        q = np.load(ck, allow_pickle=True); m = len(q['x'])
        if m: S.put(np.arange(m), q['x'], [json.loads(str(a)) for a in q['info']], q['its']); X0[:m] = q['x0']; cnt = max(cnt, int(q['cnt']))
    while time.time() < tend and not os.path.exists(out + '/STOP'):
        free = [k for k in range(B) if S.info[k] is None]
        if len(free) >= 8 or (free and S.S is None):
            if os.path.exists(out + '/weights.json'):
                try: W = json.load(open(out + '/weights.json'))
                except Exception: pass
            ks = list(W); pr = np.array([W[q] for q in ks], float); pr /= pr.sum(); new = []; I = []; sf = []
            for k in free:
                rng = np.random.default_rng([seed, rank, cnt]); a = M.parent(rng); kind = str(rng.choice(ks, p=pr)); y = b = None
                if kind in ('section', 'coil', 'blend'): y, b = M.donor(rng, a)
                try: x, i = dg.child(rng, M.x[a], y, kind)
                except Exception as e: x, i = np.array(M.x[a]), dict(amp=0.0, info=repr(e)[:60])
                if kind == 'soft': sf.append((len(new), rng.normal(size=399), i['mu'], i['amp']))
                if not np.all(np.isfinite(x)): x = np.array(M.x[a])
                new.append(x); I.append(dict(n=cnt, a=M.ids[a], b=b, kind=kind, amp=i['amp'], info=i['info'], at=[])); cnt += 1; M.cnt[M.ids[a]] = M.cnt.get(M.ids[a], 0) + 1
            for z in range(0, len(sf), NK): q = sf[z:z + NK]; p = q + [q[0]] * (NK - len(q)); Y = np.asarray(soft(*(jnp.asarray(np.array(v)) for v in ([new[u[0]] for u in p], [u[1] for u in p], [u[2] for u in p], [u[3] for u in p]))));  [new.__setitem__(u[0], Y[v]) for v, u in enumerate(q) if np.all(np.isfinite(Y[v]))]
            new = np.array(new); S.put(np.array(free), new, I); X0[free] = new
        H = S.run(NIT); v, J, vi = H['phi'][-1], H['J'][-1], H['viol'][-1]; tot += NIT * B; x = None; best = min(M.phi)
        for k in range(B):
            I, n = S.info[k], int(S.its[k])
            if I is None or n not in AGES: continue
            if x is None: x = np.asarray(S.S['x'])
            c = AGES.index(n); p = float(v[k]) if np.isfinite(v[k]) else 99.0; gain = (I['at'][-1] - p) / (n - AGES[c - 1]) * 100 if I['at'] else 9.0; I['at'].append(round(p, 5)); why = None; m = None
            if p > best + CUT[c]: why = 'cut'
            elif n >= 80:
                m = M.known(x[k], p)
                if m is not None: why = 'known'
                elif (n >= 200 and gain < CONV and vi[k] < 3e-3) or c == len(AGES) - 1: why = 'new'
            if why is None: continue
            row = dict(n=I['n'], a=I['a'], b=I['b'], kind=I['kind'], amp=I['amp'], its=n, phi=round(p, 5), why=why); nch += 1; q = stat.setdefault(I['kind'], [0, 0, 0, 0]); q[0] += 1; q[1] += n
            if m is not None: row['m'] = M.ids[m]; M.hits[M.ids[m]] = M.hits.get(M.ids[m], 0) + 1; q[2] += M.ids[m] != I['a']
            if why == 'new' and p < best + KEEPMIN: y = M.frame(x[k]); M.add(y, X0[k].copy(), p, dict(J=float(J[k]), viol=float(vi[k]), its=n, a=I['a'], b=I['b'], kind=I['kind'], amp=I['amp'], info=I['info'], n=I['n'], seed=[seed, rank, I['n']], at=I['at'], time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))); nnew += 1; q[3] += 1; row['m'] = M.ids[-1]
            buf.append(json.dumps(row)); S.info[k] = None
        if time.time() - saved > 120 or os.path.exists(out + '/STOP') or time.time() > tend:
            with open(lg, 'a') as f: f.write(''.join(b + '\n' for b in buf)); buf = []
            act = [k for k in range(B) if S.info[k] is not None]; np.savez(ck + '.tmp.npz', x=np.asarray(S.S['x'])[act], x0=X0[act], its=S.its[act], info=np.array([json.dumps(S.info[k]) for k in act]), cnt=cnt); os.replace(ck + '.tmp.npz', ck); saved = time.time(); M.read(); o = np.argsort(M.phi)[:6]
            print(time.strftime('%H:%M:%S', time.gmtime()), '%d children, %d minima (%d new here), %.0f it/s | best %s |' % (nch, len(M.x), nnew, tot / (time.time() - t0), ' '.join('%s %.5f' % (M.ids[k], M.phi[k]) for k in o)), 'kinds (children, its, other known, new):', ' '.join('%s %d/%d/%d/%d' % (q, *stat[q]) for q in stat), flush=True)


if __name__ == '__main__': main()
