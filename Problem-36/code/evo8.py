"""Clan search, version 8: many independent founders, effort by asynchronous successive halving.

Why: in every independent run of evo5..evo7 all deep funnels descend from one or two random starts (code/youth.py): the first lineage that gets good takes the
whole population over, and in a pooled run young designs never get a chance against mature ones.  About 30 founders have been followed to depth in 15 runs.
Here every founder starts its own *clan* (a small funnel bandit with the moves of evo6/evo7).  Clans compete only with clans of the same league (class of
plasma links of the founder) that have spent the same effort: a clan that has used up the children of rung k (GOALS[k], cumulative) goes on to rung k + 1 only if it
belongs to the best third of all clans that reached this point.  New founders fill the free capacity, so the effort is about the same on every rung.
Tabu: funnels that were already ripened (cfg 'tabu': states of earlier runs; and clans that finished rung 3) are closed unless the new design is better.

usage: CUDA_VISIBLE_DEVICES=g python evo8.py OUT SEED HOURS CONFIG.json      (resumable from OUT/state.json + OUT/archive.npz; stop with OUT/STOP)"""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evo6, evo7, jump, screen, jumpwork
from evo7 import *

ETA = 3
BASE = 100000                                                             # funnel id = clan id * BASE + running number
LEAGUES = {'1,1,0,0': 'A', '1,0,0,0': 'B', '1,1,1,0': 'C', '1,1,1,1': 'D', '2,0,0,0': 'E', '1,1,0,-1': 'F', '2,1,0,0': 'G'}                  # every other class: 'X'


def ripened(spec):
    """best designs of the funnels of earlier runs that have had at least tmin children: [[run directory (glob), tmin], ...] -> D [n,4,5], F [n]"""
    D, F = [], []
    for pat, tmin in spec:
        for d in sorted(glob.glob(pat)):
            if not os.path.exists(d + '/state.json'): continue
            fu = json.load(open(d + '/state.json')).get('funnels', {}); z = np.load(d + '/archive.npz'); X = z['x']; M = json.loads(str(z['meta'])); b = {}
            lk = np.array([np.round(gen.linking(np.swapaxes(x[:396].reshape(4, 3, 33) @ gen.Q0.T, 1, 2), gen.AXC)) for x in X]) if len(X) else np.zeros((0, 4)); cu = np.concatenate([np.ones((len(X), 1)), X[:, 396:]], 1); adm = cu.max(1) <= 1.4958 * np.abs((lk * cu).sum(1)) * 1.003      # 2 MA rule
            for i, m in enumerate(M):
                if 'fid' in m and adm[i] and np.isfinite(X[i]).all() and fu.get(str(m['fid']), [0])[0] >= tmin and (m['fid'] not in b or m['F'] < M[b[m['fid']]]['F']): b[m['fid']] = i
            if b: ix = list(b.values()); D.append(gen.desc(X[ix])); F += [M[i]['F'] for i in ix]
    return (np.concatenate(D), np.array(F)) if D else (np.zeros((0, 4, 5)), np.zeros(0))


class Tabu:
    def __init__(self, D, F): self.D, self.F, self.own = D, F, np.full(len(F), -1); self.S = np.sort(D[:, :, 0], 1)

    def append(self, D, F, own): self.D = np.concatenate([self.D, D[None]]); self.F = np.r_[self.F, F]; self.own = np.r_[self.own, own]; self.S = np.concatenate([self.S, np.sort(D[:, 0])[None]])

    def hit(self, D, F, own, r, need=1):
        """are there (at least `need`) ripened funnels of others within r that are not worse than F?"""
        k = np.where((np.abs(self.S - np.sort(D[:, 0])).max(1) < r) & (self.F < F + 0.02) & (self.own != own))[0]
        return len(k) >= need and int((gen.ddist(D, self.D[k]) < r).sum()) >= need


class Clan:
    RHO_F, MERGE, NFUN, NT, NMAX = 0.45, 0.25, 40, 5, 14

    def __init__(self, cid, lg, fam, src): self.id, self.lg, self.fam, self.src = cid, lg, fam, src; self.K, self.cen, self.nid = {}, None, 0; self.t = self.done = self.rung = 0; self.state = 'run'; self.hist = []

    def centers(self):
        if self.cen is None: self.cen = (list(self.K), np.array([f.fine[0]['D'] for f in self.K.values()]))
        return self.cen

    @property
    def F(self): return min(f.fine[0]['F'] for f in self.K.values()) if self.K else 9.0

    def best(self): return min((f for f in self.K.values()), key=lambda f: f.fine[0]['F'])

    def add(self, e):
        old = self.F; fid = None
        if self.K:
            ids, C = self.centers(); d = gen.ddist(e['D'], C); k = int(d.argmin()); fid = ids[k] if d[k] < self.RHO_F else None
        if fid is None: fid = self.id * BASE + self.nid; self.nid += 1; self.K[fid] = Funnel(fid)
        f = self.K[fid]; e['fid'] = fid; new = f.add(e, nT=self.NT, nmax=self.NMAX)
        if f.fine[0] is e: self.cen = None; e['rec'] = e['F'] < old - 0.01; self.merge(fid)
        if e['F'] < old: self.hist.append([self.done, round(e['F'], 4)])
        if len(self.K) > self.NFUN:
            g = sorted(self.K.values(), key=lambda f: f.fine[0]['F']); g2 = sorted(g, key=lambda f: f.fine[0]['F'] - 2.0 * f.gain()); keep = {f.id for f in g[:self.NFUN // 2]} | {f.id for f in g2[:self.NFUN // 3]}
            self.K = {k: f for k, f in self.K.items() if k in keep}; self.cen = None
        return new, fid

    def merge(self, fid):
        ids, C = self.centers(); i = ids.index(fid); d = gen.ddist(C[i], C); d[i] = 9
        for j in np.where(d < self.MERGE)[0]:
            a, b = self.K[fid], self.K[ids[j]]
            if a.t < b.t: a.hist = b.hist if b.fine[0]['F'] <= a.fine[0]['F'] else b.hist + [[b.t, a.fine[0]['F']]]
            a.t = max(a.t, b.t)
            for e in b.fine: e['fid'] = fid; h = list(a.hist); a.add(e, nT=self.NT, nmax=self.NMAX); a.hist = h
            del self.K[ids[j]]; self.cen = None

    def weights(self, tau, G):
        fs = list(self.K.values()); pr = np.array([f.fine[0]['F'] - G * f.gain() for f in fs]); o = np.argsort(pr)[:40]; w = np.exp(-(pr[o] - pr[o[0]]) / tau); return [fs[i] for i in o], w / w.sum()

    def at(self, n):
        """best F after n finished children"""
        h = [f for d, f in self.hist if d <= n]; return min(h) if h else self.hist[0][1]

    def score(self): return self.F - max(0.0, self.at(self.done / 2) - self.F)                             # the gain of the second half of the effort is expected once more


class _N:
    """view of all funnels of all clans by funnel id (used by the racing rules)"""
    def __init__(self, C): self.C = C
    def __contains__(self, k): return isinstance(k, int) and k // BASE in self.C and k in self.C[k // BASE].K
    def __getitem__(self, k): return self.C[k // BASE].K[k]
    def get(self, k, d=None): return self[k] if k in self else d
    def items(self): return []
    def __iter__(self): return iter(())
    def __len__(self): return 0


class Clans(Island):
    def __init__(self, out, seed, cfg):
        # cap: few children in flight per clan: nearly every child of a young clan succeeds, so siblings are redundant and generations count
        self.C = {}; self.N_ = _N(self.C); self.goals = cfg.get('goals', [24, 72, 216, 648, 1944]); self.cap = cfg.get('cap', [2, 3, 6, 12, 24]); self.share = cfg.get('share', {'A': 0.6, 'B': 0.4}); self.lib = self.scr = None; self.nscr = 0; self.old = []; self.buf = deque(); self.clib = 0
        self.exp, self.gq, self.gseen = [], [], set(); ex = os.path.exists(out + '/state.json'); super().__init__(out, seed, dict(cfg, **{'import': []})); self.h.update(tau=cfg.get('tau', 0.4), Tin=cfg.get('Tin', 0.3), n0=cfg.get('n0', 20.0), G=cfg.get('gain', 2.0), pj=cfg.get('pjump', 0.25), pscr=cfg.get('pscreen', 0.85), qf=cfg.get('qfound', 0.3))
        if not ex: self.st.update(clan=0, R={}, eff={}, f0={}, jc=0, dead=0)
        fc = out + '/tabu.npz'
        if not os.path.exists(fc): D, F = ripened(cfg.get('tabu', [])); np.savez(fc, D=D, F=F)
        z = np.load(fc); self.tab = Tabu(z['D'], z['F']); self.rt = cfg.get('rtabu', 0.3); self.ex = workers(cfg.get('nwork', 5)); self.info = 'tabu funnels %d' % len(self.tab.F)
        if ex: self.resume()

    @property
    def N(self): return self.N_

    @N.setter
    def N(self, v): pass

    @property
    def K(self): return {f.id: f for c in self.C.values() for f in c.K.values()}

    def dup(self, m, F, D):
        f = self.N.get(m['fam'])
        if f is None: return False
        E, Fe, _ = f.arrays(); d = gen.ddist(D, E); return bool(np.any((d < 0.03) & (F > Fe - 0.01) & (F < Fe + 0.4)))

    # ---------------------------------------------------------------- resume: Island.__init__ loads state and archive and calls add(count=False) for every entry
    def add(self, e, count=True, m=None):
        if not np.isfinite(e['x']).all(): return False, None
        if not count: self._load = getattr(self, '_load', []); self._load.append(e); return True, None
        x, pk = gen.canon(e['x']); T = int(e.pop('T')); e.update(x=x, D=gen.desc(x)[0], T=T, niche='%s|%d' % (pk, T), rec=False, n=0.0); cid = m.get('clan')
        if cid is None:                                                     # founder?
            lg = LEAGUES.get(pk, 'X'); q = self.st['f0'].setdefault(lg, []); q.append(round(e['F'], 3)); del q[:-400]
            if lg not in self.share or len(q) < self.cfg.get('qmin', 12) or e['F'] > np.quantile(q, self.h['qf']) or self.tab.hit(e['D'], e['F'], -2, self.rt): return False, None
            cid = self.st['clan'] = self.st['clan'] + 1; cl = self.C[cid] = Clan(cid, lg, m['fam'], m['counter']); m['clan'] = cid; self.stat(m, 'clan')
        cl = self.C.get(cid)
        if cl is None or not (cl.K or cl.t == 0): return False, None
        if self.cfg.get('strict') and LEAGUES.get(pk, 'X') != cl.lg: self.st['nother'] = self.st.get('nother', 0) + 1; return False, None      # designs that changed to another class of plasma links are dropped
        if self.tab.hit(e['D'], e['F'], cid, self.rt): self.st['ntabu'] = self.st.get('ntabu', 0) + 1; return False, None
        new, fid = cl.add(e)
        if e['F'] < self.st['best'] - 0.01: self.st['best'] = e['F']; self.st['ibest'] = self.st['nit']
        return new, fid

    def resume(self):
        for k, v in self.st.pop('clans').items():
            c = self.C[int(k)] = Clan(int(k), v['lg'], v['fam'], v['src']); c.done = c.t = v['done']; c.rung, c.state, c.hist, c.nid = v['rung'], v['state'], v['hist'], v['nid']; c.fmeta = v['fun']
        for e in getattr(self, '_load', []):
            c = self.C.get(e['fid'] // BASE)
            if c is None: continue
            x, pk = gen.canon(e['x']); e.update(x=x, D=gen.desc(x)[0], niche='%s|%d' % (pk, e['T']), rec=False); f = c.K.get(e['fid'])
            if f is None: f = c.K[e['fid']] = Funnel(e['fid'], *c.fmeta.get(str(e['fid']), (0, None)))
            h = list(f.hist); f.add(e, nT=c.NT, nmax=c.NMAX); f.hist = h or f.hist
        self._load = []
        for D, F, own in self.st.pop('dyn', []): self.tab.append(np.array(D), F, own)
        for k in [k for k, c in self.C.items() if not c.K]: del self.C[k]
        for c in list(self.C.values()):
            if c.state == 'run' and c.done >= self.goals[c.rung]: self.complete(c)

    # ---------------------------------------------------------------- allocation of the effort
    def complete(self, c):
        """clan c has used up its rung"""
        G = [g.fine[0] for d in self.C.values() if d is not c and d.done > c.done for g in d.K.values() if g.t >= 60] if c.rung >= 1 else []; DG = np.array([g['D'] for g in G]); FG = np.array([g['F'] for g in G])
        while c.K and len(G):                                               # what another, more advanced clan has already ripened does not count
            f = c.best(); e = f.fine[0]
            if not np.any((FG < e['F'] + 0.02) & (gen.ddist(e['D'], DG) < 0.25)): break
            del c.K[f.id]; c.cen = None; self.st['nconv'] = self.st.get('nconv', 0) + 1; c.hist = [[0, round(c.F, 4)]] if c.K else c.hist
        if self.cfg.get('export') and c.K:                                  # designs handed over to a run with the true limits
            fs = sorted(c.K.values(), key=lambda f: f.fine[0]['F'])[:self.cfg['export']]; self.exp += [(f.fine[0], c.id, c.rung) for f in fs if f.fine[0]['F'] < c.F + 1.2]
        if c.rung >= 3:
            for f in c.K.values():
                if f.t >= 100: self.tab.append(f.fine[0]['D'], f.fine[0]['F'], c.id)
        c.state = 'wait'; s = c.score() if c.K else 9.0; R = self.st['R'].setdefault('%s%d' % (c.lg, c.rung), []); R.append([round(s, 4), c.id, round(c.F, 4), 0]); R.sort(key=lambda r: r[0]); self.promote(c.lg, c.rung)

    def promote(self, lg, k):
        R = self.st['R'].get('%s%d' % (lg, k), []); n = len(R) // ETA
        for r in R[:n]:
            if not r[3] and r[1] in self.C and self.C[r[1]].K and k + 1 < len(self.goals): c = self.C[r[1]]; r[3] = 1; c.rung = k + 1; c.state = 'run'
        for i, r in enumerate(R):                                           # clans without a chance are given up
            if not r[3] and i > n + 10 and r[1] in self.C and self.C[r[1]].state == 'wait': del self.C[r[1]]; self.st['dead'] += 1

    def choose(self):
        """league with the largest deficit; in it the clan on the highest rung that may still take a child; None: a founder is needed"""
        eff = self.st['eff']; lg = min(self.share, key=lambda l: eff.get(l, 0) / self.share[l]); eff[lg] = eff.get(lg, 0) + 1; b = None
        for c in self.C.values():
            if c.lg == lg and c.state == 'run' and c.K and c.t < self.goals[c.rung] and c.t - c.done < self.cap[c.rung] and (b is None or (c.rung, -c.t + c.done) > (b.rung, -b.t + b.done)): b = c
        return lg, b

    def ghost(self):
        """next design handed over by the ghost runs cfg 'ghost' (lowest ghost F first; every design is used once)"""
        if self.st['counter'] - self.st.get('gread', -10 ** 9) > 400 or (not self.gq and self.st['counter'] - self.st.get('gread', -10 ** 9) > 50):
            self.st['gread'] = self.st['counter']; done = self.st.setdefault('gdone', []); del done[:-4000]; files = self.st.setdefault('gfiles', [])
            for pat in self.cfg['ghost']:
                for g in sorted(glob.glob(pat + '/export_*.npz')):
                    if g in self.gseen or (g in files and g not in files[-6:]): continue
                    self.gseen.add(g); files += [g] if g not in files else []; z = np.load(g); M = json.loads(str(z['meta'])); u = set(map(tuple, done))
                    self.gq += [(m['F'], x, m) for x, m in zip(z['x'], M) if (m['src'], m['counter']) not in u]
            self.gq.sort(key=lambda t: t[0])
        while self.gq:
            F, x, m = self.gq.pop(0); k = [m['src'], m['counter']]
            if k in self.st['gdone'][-3000:]: continue
            self.st['gdone'].append(k); return x, [m['src'], m['counter'], round(F, 3)], LEAGUES.get(m['niche'].split('|')[0], 'X')
        return None

    def founder(self, rng, lg, p):
        L = lambda k: ''.join(str(s) for s in rng.choice(list('SWPE'), k, p=[0.42, 0.36, 0.11, 0.11]))
        pf = self.cfg.get('pfam', {})                                      # cfg 'pfam': weights of the founder families, e.g. {"A": [0.75, 0.17, 0.08], "B": 0.45}
        if lg == 'A': fam = str(rng.choice(['MM', 'HM', 'HH'], p=pf.get('A', [0.75, 0.17, 0.08]))) + L(2)
        elif lg == 'B': fam = ('H' if rng.random() < pf.get('B', 0.45) else 'M') + L(3)
        elif lg == 'C': fam = str(rng.choice(['MMM', 'HMM', 'HHM'], p=[0.75, 0.17, 0.08])) + L(1)
        elif lg == 'D': fam = str(rng.choice(['MMMM', 'HMMM', 'HHMM'], p=[0.7, 0.2, 0.1]))
        elif lg == 'E': fam = 'D' + L(3)
        elif lg == 'F': fam = str(rng.choice(['MMR', 'HMR', 'HRR', 'HHR'], p=[0.55, 0.2, 0.1, 0.15])) + L(1)
        elif lg == 'G': fam = str(rng.choice(['DM', 'DH'], p=[0.7, 0.3])) + L(2)
        else: fam = ''.join(str(s) for s in rng.choice(list('MHDRSWPE'), 4, p=[0.15, 0.2, 0.15, 0.15, 0.13, 0.12, 0.05, 0.05]))
        
        return fam, gen.random_start(rng, fam, p)

    def new_start(self):
        c = self.st['counter']; self.st['counter'] += 1; rng = np.random.default_rng([self.seed, c]); m = dict(counter=c, tr=[], par=[], Fp=None, free=False); p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); lg, cl = self.choose()
        if cl is None and self.cfg.get('ghost'):
            g = self.ghost()
            if g is not None: return np.array(g[0]), dict(m, op='restore', fam='ghost', par=[g[1]], key=g[2] + 'g'), 0
            o = [d for d in self.C.values() if d.state == 'run' and d.K and d.t < self.goals[d.rung]]        # no ghost design left: more children in flight for the running clans
            if not o:                                                       # ... or the best clan that waits goes on
                w = [d for d in self.C.values() if d.state == 'wait' and d.K and d.rung + 1 < len(self.goals)]
                if w: d = min(w, key=lambda d: d.score() - 0.4 * d.rung); d.rung += 1; d.state = 'run'; o = [d]; self.st['forced'] = self.st.get('forced', 0) + 1; [r.__setitem__(3, 1) for r in self.st['R']['%s%d' % (d.lg, d.rung - 1)] if r[1] == d.id]
            if o: cl = min(o, key=lambda d: (d.t - d.done) / self.cap[d.rung])
        if cl is None:
            fam, (ci, cur) = self.founder(rng, lg, p); m.update(op='random', fam=fam, key=lg + fam[:2 if lg == 'A' else 1])
            if rng.random() < 0.5: self.add_relax(rng, m, c)
            return np.concatenate([ci.reshape(-1), cur[1:]]), m, 0
        cl.t += 1
        if rng.random() < self.h['pj'] * (0.35 if cl.rung < 2 else 1.0):                                     # a jump is ordered now and used when its turn comes (fixed lag, so that the search stays reproducible)
            self.submit(cl, rng, p)
            while len(self.buf) > self.cfg.get('nbuf', 120):
                cid, par, Fj, fu = self.buf.popleft(); ci, cur, kind, lab = fu.result(); d = self.C.get(cid)
                if d is None: continue
                m.update(clan=cid, par=[par], op='jump', fam=kind.rstrip('b'), key='J' + kind.rstrip('b'), Fj=Fj, rk=[lab])
                if rng.random() < 0.5: self.add_relax(rng, m, c); m['rk'] = [lab, 'jump+r']
                return np.concatenate([ci.reshape(-1), cur[1:]]), m, 0
            cl.t += 1                                                       # start of the run: the buffer is still filling, a local child is made in addition
        fs, w = cl.weights(self.h['tau'], self.h['G']); f = fs[rng.choice(len(fs), p=w)]; f.t += 1; A = f.pick(rng, self.h['Tin'], self.h['n0']); A['n'] += 1; xd = None; op = self.on[rng.choice(len(self.on), p=self.ow)]
        m.update(op=op, fam=f.id, clan=cl.id, Fp=A['F'], par=[[A['src'], A['counter'], round(A['F'], 3)]])
        if op in ('cross', 'blend'):
            g = f
            if op == 'cross' and rng.random() < 0.7:
                if rng.random() < 0.5: g = fs[rng.integers(len(fs))]
                else: o = [d for d in self.C.values() if d.K and d.lg == cl.lg]; g = o[rng.integers(len(o))].best()
            D = g.pick(rng, 2 * self.h['Tin'], 1e9); xd = D['x']; m['par'].append([D['src'], D['counter'], round(D['F'], 3)])
        ci, cur = gen.mutate(rng, 'tiny' if op == 'relax' else op, A['x'], xd, p)
        if op == 'relax' or (op not in ('tiny', 'current') and rng.random() < 0.35): self.add_relax(rng, m, c)
        return np.concatenate([ci.reshape(-1), cur[1:]]), m, 0

    def submit(self, cl, rng, p):
        jc = self.st['jc'] = self.st['jc'] + 1
        self.pool(rng, p)
        self.nscr += 1; fs = sorted(cl.K.values(), key=lambda f: f.fine[0]['F'])[:20]; F = np.array([f.fine[0]['F'] for f in fs]); w = np.exp(-(F - F.min()) / 0.5); e = fs[rng.choice(len(fs), p=w / w.sum())].fine[0]
        kd = self.cfg.get('kinds', {'rec1': 0.45, 'rec2': 0.2, 'rec3': 0.05, 'merge': 0.12, 'split': 0.08, 'graft': 0.1}); kd = str(rng.choice(list(kd), p=np.array(list(kd.values())) / sum(kd.values())))
        self.buf.append((cl.id, [e['src'], e['counter'], round(e['F'], 3)], e['F'], self.ex.submit(jumpwork.work, (self.seed, jc, np.array(e['x']), (e['src'], e['counter']), p, kd, self.scr if rng.random() < self.h['pscr'] else None, self.scr, 0.3, 0.6))))

    def pool(self, rng, p):
        """library of own coils and candidate coils for the screening (a file read by the worker processes), renewed every 1,500 jobs"""
        jc = self.st['jc']
        if self.lib is None or jc - self.clib > 1500:
            o = sorted((c for c in self.C.values() if c.K), key=lambda c: c.F); o = o[:250]; L = library([(c.best().fine[0]['x'],) for c in o] + [(e[0],) for k in getattr(self, 'els', {}) for e in self.els[k][0][:100]], 0.1); self.lib = L; self.clib = jc; self.scr = None
        if self.scr is None or self.nscr >= 1500:
            L = self.lib[0]; nm, nr = self.cfg.get('pooln', [300, 700]); C = list(L[rng.permutation(len(L))[:900]]) + [gen.rigid(rng, L[rng.integers(len(L))], 0.15, 0.3) for _ in range(nm)]
            for _ in range(nr): q = starts.draw_params(rng); q['big'] = p['big']; C.append(gen.coil_random(rng, str(rng.choice(list('MSEDWPH'), p=[0.15, 0.36, 0.05, 0.03, 0.29, 0.09, 0.03])), q))
            Q = screen.Candidates(np.array(C)); self.scr = '%s/cand_%d.npz' % (self.out, jc); np.savez(self.out + '/cand_tmp.npz', C=Q.C, b=Q.b, L0=self.lib[0], L1=self.lib[1]); os.replace(self.out + '/cand_tmp.npz', self.scr); self.nscr = 0; self.old.append(self.scr)
            if len(self.old) > 4: os.path.exists(self.old[0]) and os.remove(self.old[0]); del self.old[0]

    # ---------------------------------------------------------------- racing (rules of evo5; founders within league, jumps relative to their parent within the kind of move)
    def judge(self, P, F, coarse, X, J, T):
        act = [i for i in np.where(P.busy)[0] if P.its[i] in (60, 100, 150, 200, 300)]
        if not act: return
        late = [i for i in act if P.its[i] >= 100]
        if late: D = dict(zip(late, gen.desc(X[late])))
        for i in act:
            m, f, it = P.meta[i], float(F[i]), int(P.its[i]); stop = f > 1e8 or not np.isfinite(f); dupl = False
            if m.get('clan') is not None and m['clan'] not in self.C: P.busy[i] = False; continue             # its clan has been given up
            if m['Fp'] is None:
                if it <= 200:
                    g = f - m.get('Fj', 0.0); h = self.st['hist'].setdefault(m['key'] + str(it), []); h.append(round(g, 3)); del h[:-400]
                    stop |= it == 100 and f > m['par'][0][2] + 4.5 if m['op'] == 'restore' else len(h) > 8 and g > np.quantile(h, {60: 0.5, 100: 0.4, 150: 0.5, 200: 0.5}[it])        # restored ghost designs are only compared at the end
            elif it == 60: stop |= f > m['Fp'] + 2.5
            elif it in (100, 150): dupl = self.dup(m, f, D[i]); stop |= dupl or f > m['Fp'] + (1.0 if it == 100 else 0.5)
            elif it == 200: fb = self.N[m['fam']].fine[0]['F'] if m['fam'] in self.N else m['Fp']; cv = m['tr'][16] - f; pr = f - 1.5 * cv; stop |= not (pr < fb + 0.02 or (cv > 0.03 and pr < min(m['Fp'], fb + 0.5)))
            if stop: self.stat(m, 'dup%d' % it if dupl else 'cut%d' % it)
            if it >= 200 and f < 1e8 and (m.get('clan') is not None or it == 300):
                e = dict(F=f, J=float(J[i]), x=X[i].copy(), op=m['op'], fam=m['fam'], par=m['par'], src=self.out, counter=m['counter'], T=int(T[i])); new, key = self.add(e, True, m)
                if e.pop('rec', False): self.stat(m, 'rec')
                if key is not None and (new or (m['Fp'] is not None and f < m['Fp'] - 0.02)):
                    self.rows.append(dict(counter=m['counter'], op=m['op'], fam=m['fam'], par=m['par'], F=round(f, 5), J=float(J[i]), niche=key, clan=m.get('clan'), its=it, tr=m['tr'][::2], **({'relax': m['relax']} if 'relax' in m else {}), **({'rk': m['rk']} if m['op'] == 'jump' else {}))); self.xs.append(X[i].copy())
            if it == 300 or (stop and it == 200):
                self.stat(m, 'fin'); stop = True
                if m['Fp'] is not None:
                    if f < m['Fp'] - 0.02: self.stat(m, 'succ')
                    elif abs(f - m['Fp']) <= 0.02: self.stat(m, 'same')
            if stop:
                P.busy[i] = False
                if m['op'] not in ('random', 'restore'):
                    c = self.C[m['clan']]; c.done += 1
                    if c.state == 'run' and c.done >= self.goals[c.rung]: self.complete(c)
            elif coarse and it == 100: self.wait.append((X[i].copy(), m, 100)); P.busy[i] = False

    # ---------------------------------------------------------------- persistence
    def save(self):
        if self.rows:
            np.savez('%s/shard_%05d.npz' % (self.out, self.shard), x=np.array(self.xs), rows=json.dumps(self.rows))
            if len(self.rows) >= 3000: self.shard += 1; self.rows, self.xs = [], []
        if self.exp:
            n = self.st['nexp'] = self.st.get('nexp', 0) + 1; np.savez(self.out + '/tmp.npz', x=np.array([e['x'] for e, _, _ in self.exp]), meta=json.dumps([dict(F=e['F'], src=e['src'], counter=e['counter'], niche=e['niche'], clan=c, rung=r) for e, c, r in self.exp])); os.replace(self.out + '/tmp.npz', '%s/export_%05d.npz' % (self.out, n)); self.exp = []
        self.nsave = getattr(self, 'nsave', 0) + 1
        if self.nsave % 3 != 1 and not os.path.exists(self.out + '/STOP'): return                                # the full state is large: every third minute, and when the run is stopped
        al = sorted((a for c in self.C.values() for f in c.K.values() for a in f.fine), key=lambda a: a['F']); keep = ('F', 'J', 'op', 'fam', 'par', 'src', 'counter', 'n', 'niche', 'fid', 'T'); meta = [{k: a[k] for k in keep if k in a} for a in al]
        st = dict(self.st, clans={str(c.id): dict(lg=c.lg, fam=c.fam, src=c.src, done=c.done, rung=c.rung, state=c.state, hist=c.hist[:1] + c.hist[1:][-80:], nid=c.nid, fun={str(f.id): [f.t, f.hist[:1] + f.hist[1:][-20:]] for f in c.K.values()}) for c in self.C.values()},
                  dyn=[[d.tolist(), float(f), int(o)] for d, f, o in zip(self.tab.D, self.tab.F, self.tab.own) if o >= 0], funnels={str(f.id): [f.t, f.hist[:1] + f.hist[1:][-20:]] for c in self.C.values() for f in c.K.values()})
        np.savez(self.out + '/tmp.npz', x=np.array([a['x'] for a in al]) if al else np.zeros((0, 399)), meta=json.dumps(meta)); os.replace(self.out + '/tmp.npz', self.out + '/archive.npz'); top, cnt = [], {}
        for m, a in zip(meta, al):
            cnt[a['fid']] = cnt.get(a['fid'], 0) + 1
            if cnt[a['fid']] <= 6: top.append(dict(m, x=a['x'].tolist()))
            if len(top) >= 60: break
        for nme, ob in (('state.json', st), ('archive.json', top)):
            json.dump(ob, open(self.out + '/' + nme + '.tmp', 'w')); os.replace(self.out + '/' + nme + '.tmp', self.out + '/' + nme)

    def top(self, n=8):
        cs = sorted((c for c in self.C.values() if c.K), key=lambda c: c.F)[:n]; run = {}
        for c in self.C.values():
            if c.state == 'run': run['%s%d' % (c.lg, c.rung)] = run.get('%s%d' % (c.lg, c.rung), 0) + 1
        return [(c.id, c.fam, c.best().fine[0]['niche'], round(c.F, 3), c.rung, c.done) for c in cs] + ['rungs'] + ['%s: n %d F %s run %d' % (k, len(R), '/'.join('%.2f' % v for v in np.quantile([r[2] for r in R], [0, 0.1, 0.33])), run.get(k, 0)) for k, R in sorted(self.st['R'].items()) if R] + ['clans', self.st['clan'], 'tabu', self.st.get('ntabu', 0), len(self.tab.F), 'conv', self.st.get('nconv', 0)]


def main():
    evo6.Bandit = Clans; evo6.main()


if __name__ == '__main__': main()
