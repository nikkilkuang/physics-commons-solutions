"""Funnel search with jump moves, version 7 (everything not mentioned here is evo6: engines, racing of children, funnels, persistence).

New: the operator 'jump' (jump.py: 1-3 coils created anew or taken from other own designs; two coils merged; one coil split).
  * parents of jumps: the funnels of this run and an external pool of own designs (cfg 'parents'), which is not part of the run itself
  * jump children are raced against each other (quantiles within the kind of move), not against their mature parent
  * tabu: a child that lands in a funnel that is already known (cfg 'tabu': own archives) is dropped unless it is better than the best member known there
  * coil library: all coils of the external pool, one entry per distinct coil shape (without external pool: of the 300 best funnels of the run, renewed every 3000 starts)
usage: CUDA_VISIBLE_DEVICES=g python evo7.py OUT SEED HOURS CONFIG.json [STRIDE]"""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evo6, jump, screen, jumpwork
from concurrent.futures import ProcessPoolExecutor
import multiprocessing
from evo6 import *


def pool(spec):
    """[[glob, n, r, Fmax], ...] -> list of (x, F, src, counter), the n best designs per archive that are at least r apart, deduplicated over all archives"""
    out, DD, SL, nd = [], [], np.zeros((1024, 4)), 0
    for pat, n, r, fm in spec:
        for g in sorted(glob.glob(pat)):
            z = np.load(g); X = z['x']; M = json.loads(str(z['meta']))
            if not len(M): continue
            F = np.array([m['F'] for m in M]); F = np.where(np.isfinite(X).all(1), F, 1e9); o = [i for i in np.argsort(F) if F[i] < fm]; D = gen.desc(X[o]) if o else []; k = 0
            for i, d in zip(o, D):
                if k >= n: break
                x = X[i]; c = x[:396].reshape(4, 3, 33); lk = np.round(gen.linking(np.swapaxes(c @ gen.Q0.T, 1, 2), gen.AXC)); cur = np.r_[1.0, x[396:]]
                if cur.max() > 1.4958 * abs(lk @ cur) * 1.003: continue                        # 2 MA rule
                sl = np.sort(d[:, 0]); q = np.where(np.abs(SL[:nd] - sl).max(1) < r)[0]                  # necessary condition: sorted lengths agree
                if len(q) and gen.ddist(d, np.array([DD[j] for j in q])).min() < r: continue
                if nd == len(SL): SL = np.concatenate([SL, np.zeros_like(SL)])
                SL[nd] = sl; nd += 1; DD.append(d); out.append((x, float(F[i]), M[i].get('src', g), M[i].get('counter', -1))); k += 1
    o = np.argsort([a[1] for a in out]); return [out[i] for i in o]


def library(P, tol=0.15):
    """distinct coils (length, |centroid|, radius of gyration) of the designs of a pool, with their current relative to the largest current of the design"""
    C, I, D = [], [], []
    for x, *_ in P:
        c = gen.centroid_canon(x[:396].reshape(4, 3, 33)); cur = np.r_[1.0, x[396:]]; d = gen.desc(np.r_[c.ravel(), x[396:]])[0]
        for i in range(4):
            if D and np.abs(np.array(D) - d[i]).max(1).min() < tol: continue
            D.append(d[i]); C.append(c[i]); I.append(cur[i] / cur.max())
    return np.array(C), np.array(I)


_ex = None
def workers(n=5):
    """processes that build the jump children (NumPy only; they must not touch the GPU)"""
    global _ex
    if _ex is None:
        os.environ['JAX_PLATFORMS'] = 'cpu'; os.environ['CUDA_VISIBLE_DEVICES'] = ''; _ex = ProcessPoolExecutor(n, mp_context=multiprocessing.get_context('spawn'))
        M = sys.modules['__main__']; f, M.__file__ = getattr(M, '__file__', None), None                      # the children must not import the main program again: its JAX client starts 400 threads per process (container limit 8192)
        [r.result() for r in [_ex.submit(jumpwork.ping, k) for k in range(4 * n)]]; M.__file__ = f
    return _ex


class Jumper(Bandit):
    def __init__(self, out, seed, cfg):
        self.P = pool(cfg.get('parents', [])); self.lib = library(self.P[:cfg.get('nlib', 300)], 0.1) if self.P else None
        T = pool(cfg.get('tabu', [])); DT = gen.desc(np.array([t[0] for t in T])) if T else None; self.tab = (DT, np.array([t[1] for t in T]), np.sort(DT[:, :, 0], 1)) if T else None
        self.clib = 0; super().__init__(out, seed, cfg); self.scr, self.nscr, self.buf, self.old = None, 0, deque(), []; self.ex = workers(); self.h.update(pscr=cfg.get('pscreen', 0.65), pj=cfg.get('pjump', 0.25), Tp=cfg.get('Tparent', 0.6), pext=cfg.get('pext', 0.6), njump=cfg.get('njump', 0))
        self.info = 'parents %d (F %.2f..%.2f) library %d coils tabu %d' % (len(self.P), self.P[0][1] if self.P else 0, self.P[-1][1] if self.P else 0, len(self.lib[0]) if self.lib else 0, len(self.tab[1]) if self.tab else 0)

    def add(self, e, count=True):
        if self.cfg.get('near'):                                              # [file, index, radius]: search inside one funnel only
            if not hasattr(self, 'nD'): z = np.load(self.cfg['near'][0]); self.nD = gen.desc(gen.canon(z['x'][self.cfg['near'][1]])[0])[0]
            if gen.ddist(self.nD, gen.desc(gen.canon(e['x'])[0])[0][None])[0] > self.cfg['near'][2]: e.pop('T', None); return False, None
        if self.cfg.get('only') and gen.canon(e['x'])[1] not in self.cfg['only']: e.pop('T', None); return False, None        # restrict the run to some classes of plasma links
        if count and self.tab is not None:
            D = gen.desc(gen.canon(e['x'])[0])[0]; r = self.cfg.get('rtabu', 0.45); k = np.where(np.abs(self.tab[2] - np.sort(D[:, 0])).max(1) < r)[0]; k = k[gen.ddist(D, self.tab[0][k]) < r] if len(k) else k
            if len(k) and e['F'] > self.tab[1][k].min() - 0.02: self.st['ntabu'] = self.st.get('ntabu', 0) + 1; e.pop('T', None); return False, None
        return super().add(e, count)

    def candidates(self, rng, p):
        """library coils, slightly moved library coils, long library coils with a grafted extra loop and random coils; cfg 'pooln': numbers of the last three"""
        L = self.lib[0]; nl, ng, nr = self.cfg.get('pooln', [800, 0, 0]); C = list(L[rng.permutation(len(L))[:1900]]) + [gen.rigid(rng, L[rng.integers(len(L))], 0.15, 0.3) for _ in range(nl)]
        big = np.where(gen.lengths(np.concatenate([np.repeat(L.reshape(len(L), 1, -1), 4, 1).reshape(len(L), -1), np.ones((len(L), 3))], 1))[:, 0] > 5.0)[0]
        for _ in range(ng if len(big) else 0):
            g = jump.graft(rng, L[big[rng.integers(len(big))]])
            if g is not None: C.append(g)
        for _ in range(nr): q = starts.draw_params(rng); q['big'] = p['big']; C.append(gen.coil_random(rng, str(rng.choice(list('MSEDWPH'), p=[0.15, 0.36, 0.05, 0.03, 0.29, 0.09, 0.03])), q))
        return np.array(C)

    def submit(self):
        """order one jump child from the worker processes (parent, kind of move and candidate pool are fixed now, the child is used later)"""
        jc = self.st['jc'] = self.st.get('jc', 0) + 1; rng = np.random.default_rng([self.seed, jc, 7]); p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0]))
        if not self.P and (self.lib is None or jc - self.clib > 1500): self.lib = library([(f.fine[0]['x'],) for f in sorted(self.K.values(), key=lambda f: f.fine[0]['F'])[:self.cfg.get('nlib', 300)]], 0.1); self.clib = jc
        if self.scr is None or self.nscr >= 1500:                       # new pool of candidate coils, written for the workers
            Q = screen.Candidates(self.candidates(rng, p)); self.scr = '%s/cand_%d.npz' % (self.out, jc); np.savez(self.out + '/cand_tmp.npz', C=Q.C, b=Q.b, L0=self.lib[0], L1=self.lib[1]); os.replace(self.out + '/cand_tmp.npz', self.scr); self.nscr = 0; self.old.append(self.scr)
            if len(self.old) > 4: os.path.exists(self.old[0]) and os.remove(self.old[0]); del self.old[0]
        self.nscr += 1
        if self.P and (not self.K or jc < self.h['njump'] or rng.random() < self.h['pext']):
            F = np.array([a[1] for a in self.P]); w = np.exp(-(F - F.min()) / self.h['Tp']); x, F0, src, cn = self.P[rng.choice(len(F), p=w / w.sum())]
        else:
            fs = sorted(self.K.values(), key=lambda f: f.fine[0]['F'])[:60]; F = np.array([f.fine[0]['F'] for f in fs]); w = np.exp(-(F - F.min()) / self.h['Tp']); e = fs[rng.choice(len(fs), p=w / w.sum())].fine[0]; x, F0, src, cn = e['x'], e['F'], e['src'], e['counter']
        kd = self.cfg.get('kinds'); kd = str(rng.choice(list(kd), p=np.array(list(kd.values())) / sum(kd.values()))) if kd else None
        self.buf.append(([src, cn, round(F0, 3)], self.ex.submit(jumpwork.work, (self.seed, jc, np.array(x), (src, cn), p, kd, self.scr if rng.random() < self.h['pscr'] else None, self.scr, self.cfg.get('mlink', 0.0), self.cfg.get('pbeam', 0.6)))))

    def new_start(self):
        c = self.st['counter']; rng = np.random.default_rng([self.seed, c, 5])
        if self.queue or not (self.P or self.K) or c < self.h['ninit'] or not (c < self.h['njump'] or rng.random() < self.h['pj']): return super().new_start()
        self.st['counter'] += 1
        while len(self.buf) < self.cfg.get('nbuf', 200): self.submit()
        self.submit(); par, fu = self.buf.popleft(); ci, cur, kind, lab = fu.result(); m = dict(counter=c, tr=[], par=[par], Fp=None, free=bool(rng.random() < 0.04), op='jump', fam=kind.rstrip('b'), rk=[lab])
        if rng.random() < 0.5: self.add_relax(rng, m, c); m['rk'] = [lab, 'jump+r']
        return np.concatenate([ci.reshape(-1), cur[1:]]), m, 0


def main():
    evo6.Bandit = Jumper; evo6.main()


if __name__ == '__main__': main()
