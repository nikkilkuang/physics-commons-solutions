"""Mass founder search, version 10: the staged clan search (evo9) fed by a very large number of random founders of all coil types and mixtures (gen.generic_family, arbitrary closed curves included).

Measured (code/mass_test.py, 2,560 generic founders, 300 iterations): 90% of the final best 2% are among the best 23% after 20 iterations, 21% after 40, 14% after 100.  So 75% of the founders are
cut after 20 iterations and 55% of the rest after 40: about 35 iterations per founder instead of 100.  Founders are compared within groups of the same kind of large coils (gen.big_key).
All ghost and true funnels known from earlier runs are tabu (cfg tabu_ghost, tabu_true), so the effort goes to designs that no earlier generator produced.
usage: CUDA_VISIBLE_DEVICES=g python evo10.py OUT SEED HOURS CONFIG.json"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evo9, linkgpu
from evo9 import *
CUT = {20: 0.25, 40: 0.45}


def admissible(pk):
    """can a design with these plasma links obey the 2 MA rule?  (largest current <= 1.4958 |sum link x current|, ratio of the currents at most 3)"""
    l = np.array([int(v) for v in pk.split(',')]); return max((np.where(s * l > 0, 1.0, 1 / 3) * s * l).sum() for s in (1, -1)) >= 0.67


class Mass(Staged):
    def __init__(self, out, seed, cfg): self.ff, self.fr, self.hn, self.ht = deque(), deque(), {}, {}; super().__init__(out, seed, cfg); self.cut = {int(k): v for k, v in cfg.get('cut', CUT).items()}

    def fget(self):
        while len(self.ff) < 12: k = self.st['fk'] = self.st.get('fk', 0) + 1; self.ff.append(self.ex.submit(jumpwork.founders, (self.seed, k, 64)))
        while self.ff and (self.ff[0].done() or not self.fr):
            L = self.ff.popleft().result()
            if 'maxT' in self.cfg and len(L): t = linkgpu.complexity(np.array([l[0] for l in L])); L = [l for l, v in zip(L, t) if v <= self.cfg['maxT']]           # founders whose coils are not linked
            self.fr.extend(L)
            while len(self.ff) < 12: k = self.st['fk'] = self.st.get('fk', 0) + 1; self.ff.append(self.ex.submit(jumpwork.founders, (self.seed, k, 64)))
        return self.fr.popleft()


    def new_start(self):
        n = self.st['counter']; r = np.random.default_rng([self.seed, n, 5]).random()
        if r < self.cfg.get('pfound', 0.0):                                  # part of the coarse slots reserved for founders, whatever the clans want
            return self.founder_job()
        return super().new_start()

    def founder_job(self):
        c = self.st['counter']; self.st['counter'] += 1; x, fam = self.fget(); g = gen.big_key(fam); return x, dict(counter=c, tr=[], par=[], Fp=None, free=False, op='random', fam=fam, key='g_' + g, gh=True, rk=['f_' + g]), 0

    def add(self, e, count=True, m=None):
        if count and m is not None and m.get('clan') is None:
            pk = gen.canon(e['x'])[1]
            if not admissible(pk): return False, None
        return super().add(e, count, m)

    def thr(self, key, f, q):
        h = self.st['hist'].setdefault(key, []); h.append(round(min(f, 99.0), 3)); n = self.hn[key] = self.hn.get(key, 0) + 1
        if len(h) > 400: del h[:-400]
        if key not in self.ht or n % 20 == 0: self.ht[key] = float(np.quantile(h, q)) if len(h) >= 12 else 1e9
        return self.ht[key]

    def judge(self, P, F, coarse, X, J, T):
        for i in np.where(P.busy)[0]:
            m = P.meta[i]; it = int(P.its[i])
            if it in self.cut and m['Fp'] is None and m['op'] == 'random':
                f = float(F[i]); f = f if np.isfinite(f) and f < 1e8 else 99.0
                if f > self.thr(m['key'] + '@%d' % it, f, self.cut[it]): P.busy[i] = False; self.stat(m, 'cut%d' % it)
        super().judge(P, F, coarse, X, J, T)


def main():
    evo6.Bandit = Mass; evo6.main()


if __name__ == '__main__': main()
