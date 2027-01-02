"""Arrangement search, version 11 (funnel bandit of evo6; everything not mentioned here is unchanged).

Why (log.md, 31 Dec 2026): coils cannot pass through each other at the true limits, so every way of leading the coils past each other ("arrangement") is a separate basin.  Earlier versions defined a
funnel by the shapes of the coils only (length, |centroid|, radius of gyration).  Around the best design there are more than 15 arrangements with nearly equal shapes; all but the best were dropped as
duplicates before they had been developed, and several had been seen only once.
Here a funnel = shape cluster AND link signature (link numbers of every coil pair with its four images, independent of the order of the coils, code/linksig.py).  Every arrangement gets its own effort.

New operators: 'restore' (a ghost funnel of cfg 'gmap' - spacing limit off - is taken back to the true limits after random changes of the relative position of its coils) and 'arr' (the same random changes
applied to a true design).  usage: CUDA_VISIBLE_DEVICES=g python evo11.py OUT SEED HOURS CONFIG.json"""
import os, sys, json, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evo5, evo6, evo7, linkgpu, mutwork
from evo6 import *
from mutwork import arrange
MOD = 10 ** 6; _G = {}
for _k, (_i, _j, _g) in enumerate(linkgpu.PAIRS): _G.setdefault((min(_i, _j), max(_i, _j)), []).append(_k)


def code(X):
    """complexity * 10^6 + checksum of the link signature"""
    L = linkgpu.links(X); return np.array([int(np.abs(l).sum()) * MOD + zlib.crc32(' '.join(sorted(''.join('%+d' % v for v in sorted(l[k])) for k in _G.values())).encode()) % MOD for l in L])


linkgpu.complexity = code                                                  # evo5 asks for linkgpu.complexity when it resumes and at 200 and 300 iterations


AK = {'plain': 0.0, 'rigid': 0.2, 'noise': 0.1, 'roll': 0.27, 'flip': 0.25, 'rollflip': 0.18}


class Arr(Bandit):
    def __init__(self, out, seed, cfg):
        self.G = None; self.pb, self.ff, self.fbuf = deque(), deque(), deque()
        if cfg.get('gmap'): z = np.load(cfg['gmap']); o = np.argsort(z['F']); self.G = (z['x'][o], z['F'][o], np.zeros(len(o)))
        super().__init__(out, seed, cfg); self.info = 'ghost funnels %d (%.2f..%.2f)' % (len(self.G[1]), self.G[1][0], self.G[1][-1]) if self.G else ''
        self.ex = evo7.workers(cfg.get('nwork', 6))
        if self.G and 'ng' in self.st: n = self.st['ng']; self.G[2][:len(n)] = n[:len(self.G[2])]

    def centers(self):
        if self.cen is None: self.cen = (list(self.K), np.array([f.fine[0]['D'] for f in self.K.values()]), np.array([f.fine[0]['T'] for f in self.K.values()]))
        return self.cen

    def add(self, e, count=True):
        if not np.isfinite(e['x']).all(): e.pop('T', None); return False, None
        x, pk = gen.canon(e['x']); T = int(e.pop('T')) if 'T' in e else int(code(x)[0]); e.update(x=x, D=gen.desc(x)[0], T=T, niche='%s|%d' % (pk, T), rec=False); e.setdefault('n', 0.0)
        if self.cfg.get('only') and pk not in self.cfg['only']: return False, None
        if 'maxT' in self.cfg and T // MOD > self.cfg['maxT']: self.st['nlinked'] = self.st.get('nlinked', 0) + 1; return False, None          # cfg maxT 0: only designs whose sixteen coils are not linked with each other
        fid = e.get('fid') if not count else None; fresh = False
        if fid is None and self.K:
            ids, C, S = self.centers(); k = np.where(S == T)[0]
            if len(k): d = gen.ddist(e['D'], C[k]); q = int(d.argmin()); fid = ids[k[q]] if d[q] < self.RHO_F else None
        if fid is None: fid = self.nid; fresh = True
        self.nid = max(self.nid, fid + 1); f = self.K.get(fid)
        if f is None: f = self.K[fid] = Funnel(fid, *self.fmeta.get(str(fid), (0, None))) if hasattr(self, 'fmeta') else Funnel(fid)
        e['fid'] = fid; old = f.fine[0]['F'] if f.fine else None; h0 = list(f.hist); new = f.add(e, nT=14, nmax=14)
        if not count: f.hist = h0 or f.hist
        if fresh and count: self.cen = None; e['fresh'] = True
        if f.fine and f.fine[0] is e:
            self.cen = None; e['rec'] = old is not None and e['F'] < old - 0.01
            if count: self.merge(fid)
        if count and e['F'] < self.st['best'] - 0.01: self.st['best'] = e['F']; self.st['ibest'] = self.st['nit']
        if e.pop('fresh', False): self.st['nfresh'] = self.st.get('nfresh', 0) + 1; e['rec'] = e['F'] < self.st['best'] + 0.8                   # a new arrangement near the top counts as a success of its operator
        return new, e['fid']

    def merge(self, fid):
        ids, C, S = self.centers(); i = ids.index(fid); d = gen.ddist(C[i], C); d[i] = 9; d[S != S[i]] = 9
        for j in np.where(d < self.MERGE)[0]:
            a, b = self.K[fid], self.K[ids[j]]
            if a.t < b.t: a.hist = b.hist if b.fine[0]['F'] <= a.fine[0]['F'] else b.hist + [[b.t, a.fine[0]['F']]]
            a.t = max(a.t, b.t)
            for e in b.fine: e['fid'] = fid; h = list(a.hist); a.add(e, nT=14, nmax=14); a.hist = h
            del self.K[ids[j]]; self.cen = None

    def weights(self):
        fs = list(self.K.values()); pr = np.array([f.fine[0]['F'] - self.h['G'] * f.gain() for f in fs]); o = np.argsort(pr)[:self.cfg.get('nact', 300)]; w = np.exp(-(pr[o] - pr[o[0]]) / self.h['tau'])
        return [fs[i] for i in o], w / w.sum(), pr[o]

    def new_start(self):
        """children are planned nbuf ahead and built by worker processes; they are used in the order of planning"""
        while len(self.pb) < self.cfg.get('nbuf', 384): self.pb.append(self.plan())
        m, j = self.pb.popleft(); return (j.result() if hasattr(j, 'result') else j), m, 0

    def fnew(self):
        while len(self.ff) < 14: k = self.st['fk'] = self.st.get('fk', 0) + 1; self.ff.append(self.ex.submit(mutwork.founders, (self.seed, k, 64, self.cfg.get('pgen', 0.6), self.fn, self.fw)))
        while not self.fbuf or (len(self.fbuf) < 64 and self.ff and self.ff[0].done()):
            L = self.ff.popleft().result(); t = code(np.array([l[0] for l in L])) // MOD if 'maxT' in self.cfg else np.zeros(len(L)); self.fbuf.extend([l for l, v in zip(L, t) if v <= self.cfg.get('maxT', 0)])
            while len(self.ff) < 14: k = self.st['fk'] = self.st.get('fk', 0) + 1; self.ff.append(self.ex.submit(mutwork.founders, (self.seed, k, 64, self.cfg.get('pgen', 0.6), self.fn, self.fw)))
        return self.fbuf.popleft()

    def plan(self):
        c = self.st['counter']; self.st['counter'] += 1; rng = np.random.default_rng([self.seed, c]); m = dict(counter=c, tr=[], par=[], Fp=None, free=False); u = rng.random(); g = self.cfg.get
        if self.queue: x, par = self.queue.popleft(); return dict(m, op='import', fam='import', par=par, free=True), x
        pn, pr, pa = g('pnew', 0.0), g('prestore', 0.25) if self.G else 0.0, g('parr', 0.2)
        if not self.K or u < pn:                                             # a new random founder (all coil types); with cfg maxT only starts that obey it
            x, fam = self.fnew(); m.update(op='random', fam='new', kind=fam)
            if rng.random() < 0.5: self.add_relax(rng, m, c)
            return m, x
        if u < pn + pr:                                                      # a ghost funnel goes back to the true limits
            X, F, n = self.G; w = np.exp(-(F - F[0]) / g('taug', 0.4)) / (1 + n / g('ng0', 300)); q = int(rng.choice(len(F), p=w / w.sum())); n[q] += 1; kd = 'plain' if n[q] == 1 else str(rng.choice(list(AK), p=np.array(list(AK.values())) / sum(AK.values())))
            m.update(op='restore', fam='g%d' % q, Fp=self.st['best'] + g('dfp', 0.5), par=[['gmap', q, round(float(F[q]), 3)]], rk=['restore:' + kd]); j = self.ex.submit(mutwork.child, (rng.spawn(1)[0], 'arr:' + kd, X[q], None, None))
            if rng.random() < 0.3: rk = m['rk']; self.add_relax(rng, m, c); m['rk'] = rk + ['restore+r']
            return m, j
        fs, w, _ = self.weights(); f = fs[rng.choice(len(fs), p=w)]; f.t += 1; A = f.pick(rng, self.h['Tin'], self.h['n0']); A['n'] += 1; xd = None; p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0]))
        m.update(fam=f.id, Fp=A['F'], par=[[A['src'], A['counter'], round(A['F'], 3)]])
        if u < pn + pr + pa:
            kd = str(rng.choice(['roll', 'flip', 'rollflip', 'rigid'], p=[0.35, 0.35, 0.2, 0.1])); m.update(op='arr', rk=['arr:' + kd]); j = self.ex.submit(mutwork.child, (rng.spawn(1)[0], 'arr:' + kd, A['x'], None, None))
            if rng.random() < 0.3: rk = m['rk']; self.add_relax(rng, m, c); m['rk'] = rk + ['arr+r']
            return m, j
        op = str(self.on[rng.choice(len(self.on), p=self.ow)]); m['op'] = op
        if op in ('cross', 'blend'):
            h = f if op == 'blend' or rng.random() < 0.4 else fs[rng.choice(len(fs), p=w) if rng.random() < 0.5 else rng.integers(len(fs))]
            D = h.pick(rng, 2 * self.h['Tin'], 1e9); xd = D['x']; m['par'].append([D['src'], D['counter'], round(D['F'], 3)])
        j = self.ex.submit(mutwork.child, (rng.spawn(1)[0], 'tiny' if op == 'relax' else op, A['x'], xd, p))
        if op == 'relax' or (op not in ('tiny', 'current') and rng.random() < 0.35): self.add_relax(rng, m, c)
        return m, j

    @staticmethod
    def gpu(P, step):
        P.dispatch(step); F = P.collect(); X = J = None; T = {}; late = np.where(P.busy & np.isin(P.its, (100, 150, 200, 300)))[0]
        if len(late): X = np.asarray(P.s['x']); J = np.asarray(P.s['J'])
        ok = [i for i in late if F[i] < 1e8]
        if ok: T = dict(zip(ok, code(X[ok])))
        return F, X, J, T

    def judge(self, P, F, coarse, X, J, T):
        for i, t in T.items(): P.meta[i]['code'] = int(t)
        if 'maxT' in self.cfg:
            for i, t in T.items():
                if t // MOD > self.cfg['maxT'] and P.its[i] in (100, 150): P.meta[i]['Fp'], P.meta[i]['free'] = -99.0, False                    # stopped by the comparison with the parent
        super().judge(P, F, coarse, X, J, T)

    def dup(self, m, F, D):
        """falls back to a design that is already known in this arrangement"""
        t = m.get('code'); f = self.K.get(m['fam'])
        if f is None or not f.fine or f.fine[0]['T'] != t:                   # restored ghost, or the child has left the arrangement of its parent: compare with the nearest funnel of its own
            ids, C, S = self.centers(); k = np.where(S == t)[0]
            if not len(k): return False
            d = gen.ddist(D, C[k]); f = self.K[ids[k[int(d.argmin())]]]
        E, Fe, _ = f.arrays(); d = gen.ddist(D, E); return bool(np.any((d < 0.03) & (F > Fe - 0.01) & (F < Fe + 0.4)))

    def save(self):
        if self.G: self.st['ng'] = self.G[2].tolist()
        K = self.K
        if len(K) > 2500:
            keepf = {f.id for f in sorted(K.values(), key=lambda f: f.fine[0]['F'])[:1000]} | {f.id for f in sorted(K.values(), key=lambda f: f.fine[0]['F'] - self.h['G'] * f.gain())[:1000]}; K = {k: f for k, f in K.items() if k in keepf}; self.cen = None
        self.K = {}; self.K.update(K); lim = len(self.K); s = super().save
        if lim > 700:                                                        # the base class would forget funnels beyond 700: hand them over in a dictionary that reports a small length
            class Big(dict):
                def __len__(self): return 1
            k = self.K; self.K = Big(k); s(); self.K = k
        else: s()

    def top(self, n=8):
        fs = sorted(self.K.values(), key=lambda f: f.fine[0]['F'])[:14]; w = self.weights() if self.K else ([], [], [])
        lab = lambda f: '%s|%d.%03d' % (f.fine[0]['niche'].split('|')[0].replace(',', ''), f.fine[0]['T'] // MOD, f.fine[0]['T'] % 1000)
        act = [(f.id, lab(f), round(f.fine[0]['F'], 2), f.t, round(f.gain(), 2), round(float(p), 2)) for f, p in list(zip(w[0], w[1]))[:5]]
        return ['funnels', len(self.K), 'arrangements', len({f.fine[0]['T'] for f in self.K.values()}), 'fresh', self.st.get('nfresh', 0)] + [(f.id, lab(f), round(f.fine[0]['F'], 3), f.t) for f in fs] + ['active'] + act


def main():
    evo6.Bandit = Arr; evo6.main()


if __name__ == '__main__': main()
