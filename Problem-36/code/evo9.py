"""Staged clan search, version 9: founders and the first rungs in the "ghost" landscape (no spacing limit between different coils, so that coils can pass through
each other), then restoration to the true limits with many random changes of the relative position of the coils, then the later rungs at the true limits.

Why (log.md, 31 Dec 2026): random starts at the true limits end at F0 = -17 (median), without the spacing limit at -19.8; every known deep funnel is found from scratch in
the ghost landscape within minutes.  A ghost design has to be taken back to the true limits (price 0 - 2 in log J, depends on how the coils are led past each other); only a
systematic restoration of many ghost designs tells which of them is good.  New founder families copy the pattern of the own best designs: giant helical coils (1 poloidal,
1 toroidal turn), a loop around the machine axis, and twins (two adjacent small coils with opposite sense).

Every clan has a stage: 0 = ghost, 1 = true limits.  Rungs below cfg 'kr' are ghost rungs; a clan that is promoted to rung kr is restored: its best NF funnels x NV variants.
usage: CUDA_VISIBLE_DEVICES=g python evo9.py OUT SEED HOURS CONFIG.json      (resumable; archive.npz: designs at the true limits, ghost.npz: ghost designs)"""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evo8, roll, fineclass
from evo8 import *
from evo8 import _N

KINDS = ['roll', 'roll2', 'rollflip', 'flip', 'noise', 'rigid']; PK = [0.27, 0.12, 0.09, 0.15, 0.1, 0.27]            # 2,560 restorations of 40 ghost funnels (runs/rest_c): plain, rigid, roll and flip give the lowest prices


def variant(rng, x, kind):
    """a ghost design with a random change of the relative position of its coils"""
    c = x[:396].reshape(4, 3, 33).copy()
    if kind in ('roll', 'roll2', 'rollflip'):
        for _ in range(2 if kind == 'roll2' else 1): e = roll.random_roll(rng, c); c = c if e is None else e
    if kind in ('flip', 'rollflip'):
        for _ in range(int(rng.integers(1, 4))):
            ks = gen.contacts(c, 0.12); ks = [k for k in ks if k['ang'] > 15] or ks
            if ks: c = gen.flip(c, ks[rng.integers(len(ks))], float(rng.choice([0.1, 0.18, 0.3])), share=float(rng.choice([0.0, 0.5, 1.0])))
    if kind == 'noise': a = float(rng.choice([0.01, 0.02, 0.04, 0.07])); c = np.array([gen.noise(rng, ci, a, 9, 1.0) for ci in c])
    if kind == 'rigid': i = rng.integers(4); c[i] = gen.rigid(rng, c[i], float(rng.choice([0.03, 0.08])), float(rng.choice([0.05, 0.15])))
    return np.r_[c.ravel(), x[396:]]


FAM = {'A': {'MMST': 0.33, 'GMST': 0.25, 'GGST': 0.12, 'MMWT': 0.08, 'GMWT': 0.06, 'MMSW': 0.05, 'MMSS': 0.05, 'HMST': 0.03, 'MMWW': 0.03},
       'B': {'GQST': 0.3, 'GSST': 0.27, 'MSST': 0.1, 'GQWT': 0.08, 'GSSS': 0.07, 'MQST': 0.07, 'GWST': 0.05, 'HSSS': 0.03, 'HWST': 0.03}}


Clan.stage, Clan.nrest = 0, 0


class Staged(Clans):
    def __init__(self, out, seed, cfg):
        self.cls = dict({v: k for k, v in LEAGUES.items()}, **cfg.get('class', {}))                    # league -> plasma links of its designs; cfg 'class' adds leagues of a common founder type
        os.makedirs(out, exist_ok=True); self.kr = cfg.get('kr', 2); self.nf, self.nv = cfg.get('nf', 8), cfg.get('nv', 10); self.fam = {k: (list(v), np.array(list(v.values())) / sum(v.values())) for k, v in cfg.get('founders', FAM).items()}
        self.tabs = [self.mk(out + '/tabu_ghost.npz', cfg.get('tabu_ghost', [])), self.mk(out + '/tabu_true.npz', cfg.get('tabu_true', []))]                    # needed by resume(), which the base class calls
        super().__init__(out, seed, dict(cfg, tabu=[])); self.info = 'tabu funnels %d ghost, %d true' % tuple(len(t.F) for t in self.tabs)
        if self.st.get('share') != self.share: self.st['share'] = dict(self.share); self.st['eff'] = {}                    # new shares in the config file count from now on

    @staticmethod
    def mk(f, spec):
        if not os.path.exists(f):                                           # spec: run directories (ripened) or a file with D, F (code/tabu_union.py)
            if isinstance(spec, str): z = np.load(spec); D, F = z['D'], z['F']
            else: D, F = ripened(spec)
            np.savez(f, D=D, F=F)
        z = np.load(f); return Tabu(z['D'], z['F'])

    # ---------------------------------------------------------------- resume
    def resume(self):
        for s, D, F, own in self.st.pop('dyn2', []): self.tabs[s].append(np.array(D), F, own)
        L = self._load = getattr(self, '_load', [])
        g = self.out + '/ghost.npz'
        if os.path.exists(g):
            z = np.load(g); M = json.loads(str(z['meta']))
            if len(M): L += [dict(m, x=x, T=int(T)) for x, m, T in zip(z['x'], M, linkgpu.complexity(z['x']))]
        info = {int(k): v for k, v in self.st['clans'].items()}; running = [k for k, v in info.items() if v['state'] in ('run', 'restore')]; rq = {}
        if os.path.exists(self.out + '/restq.npz'):
            z = np.load(self.out + '/restq.npz')
            for x, (cid, F0, src, cn, kd) in zip(z['x'], json.loads(str(z['meta']))): rq.setdefault(cid, []).append((x, F0, src, cn, kd))
        for v in info.values(): v['_state'] = v['state']; v['state'] = 'hold'                    # Clans.resume() completes clans at the end of a rung: only after the stage is known
        goals, self.goals = self.goals, [10 ** 9] * len(self.goals); super().resume(); self.goals = goals
        for k, v in info.items():
            c = self.C.get(k)
            if c is None and k in rq: c = self.C[k] = Clan(k, v['lg'], v['fam'], v['src']); c.done = c.t = v['done']; c.rung, c.hist, c.nid = v['rung'], v['hist'], v['nid']; c.fmeta = {}
            if c is None: continue
            c.state, c.stage, c.rq, c.nrest = v['_state'], v.get('stage', 0), deque(rq.get(k, [])), len(rq.get(k, []))
        for c in list(self.C.values()):
            if c.state == 'restore' and c.nrest == 0: self.restored(c)
        for c in list(self.C.values()):
            if c.id in self.C and c.state == 'run' and c.done >= self.goals[c.rung]: self.complete(c)

    # ---------------------------------------------------------------- archive
    def add(self, e, count=True, m=None):
        if not np.isfinite(e['x']).all(): return False, None
        if not count: self._load = getattr(self, '_load', []); self._load.append(e); return True, None
        if 'maxT' in self.cfg and int(e['T']) > self.cfg['maxT']: self.st['nlinked'] = self.st.get('nlinked', 0) + 1; return False, None              # cfg maxT 0: only designs without linked coils
        x, pk = gen.canon(e['x']); T = int(e.pop('T')); e.update(x=x, D=gen.desc(x)[0], T=T, niche='%s|%d' % (pk, T), rec=False, n=0.0); cid = m.get('clan'); stage = 0 if m.get('gh') else 1
        if cid is None:                                                     # founder
            lg = m.get('lg') or LEAGUES.get(pk, 'X')
            if self.cls.get(lg, pk) != pk: self.st['nother'] = self.st.get('nother', 0) + 1; return False, None
            if lg in self.cfg.get('fine', {}) and fineclass.label(fineclass.windings(x[None])[0]) not in self.cfg['fine'][lg]: self.st['nother'] = self.st.get('nother', 0) + 1; return False, None
            q = self.st['f0'].setdefault(lg, []); q.append(round(e['F'], 3)); del q[:-400]
            if lg not in self.share or len(q) < 12 or e['F'] > np.quantile(q, self.h['qf']) or self.tabs[0].hit(e['D'], e['F'], -2, self.rt, self.cfg.get('ntry', 3)): return False, None
            cid = self.st['clan'] = self.st['clan'] + 1; cl = self.C[cid] = Clan(cid, lg, m['fam'], m['counter']); cl.stage, cl.rq, cl.nrest = 0, deque(), 0; m['clan'] = cid; self.stat(m, 'clan')
        cl = self.C.get(cid)
        if cl is None or cl.stage != stage: return False, None
        if self.cfg.get('strict') and self.cls.get(cl.lg, pk) != pk: self.st['nother'] = self.st.get('nother', 0) + 1; return False, None
        if cl.lg in self.cfg.get('fine', {}) and fineclass.label(fineclass.windings(x[None])[0]) not in self.cfg['fine'][cl.lg]: self.st['nother'] = self.st.get('nother', 0) + 1; return False, None        # cfg 'fine': league restricted to a multiset of (turns around the plasma, turns around the axis)
        if self.tabs[stage].hit(e['D'], e['F'], cid, self.rt, 1 if stage else self.cfg.get('ntry', 3)): self.st['ntabu%d' % stage] = self.st.get('ntabu%d' % stage, 0) + 1; return False, None
        new, fid = cl.add(e)
        if stage and e['F'] < self.st['best'] - 0.01: self.st['best'] = e['F']; self.st['ibest'] = self.st['nit']
        return new, fid

    # ---------------------------------------------------------------- allocation of the effort
    def complete(self, c):
        G = [g.fine[0] for d in self.C.values() if d is not c and d.stage == c.stage and d.done > c.done for g in d.K.values() if g.t >= 60] if c.rung >= 1 else []; DG = np.array([g['D'] for g in G]); FG = np.array([g['F'] for g in G])
        while c.K and len(G):                                               # what another, more advanced clan has already ripened does not count
            f = c.best(); e = f.fine[0]
            if not np.any((FG < e['F'] + 0.02) & (gen.ddist(e['D'], DG) < 0.25)): break
            del c.K[f.id]; c.cen = None; self.st['nconv'] = self.st.get('nconv', 0) + 1; c.hist = [[0, round(c.F, 4)]] if c.K else c.hist
        if self.cfg.get('export') and c.K and c.stage == 0:
            fs = sorted(c.K.values(), key=lambda f: f.fine[0]['F'])[:self.cfg['export']]; self.exp += [(f.fine[0], c.id, c.rung) for f in fs if f.fine[0]['F'] < c.F + 1.2]
        if c.rung >= self.cfg.get('ktabu', 3):
            for f in c.K.values():
                if f.t >= 100: self.tabs[c.stage].append(f.fine[0]['D'], f.fine[0]['F'], c.id)
        c.state = 'wait'; s = c.score() if c.K else 9.0; R = self.st['R'].setdefault('%s%d' % (c.lg, c.rung), []); R.append([round(s, 4), c.id, round(c.F, 4), 0]); R.sort(key=lambda r: r[0]); self.promote(c.lg, c.rung)

    def promote(self, lg, k):
        R = self.st['R'].get('%s%d' % (lg, k), []); n = len(R) // self.cfg.get('eta', ETA)
        for r in R[:n]:
            if not r[3] and r[1] in self.C and self.C[r[1]].K and k + 1 < len(self.goals):
                c = self.C[r[1]]; r[3] = 1; c.rung = k + 1; c.state = 'run'
                if k + 1 == self.kr: self.restoration(c)
        for i, r in enumerate(R):                                           # clans without a chance are given up
            if not r[3] and i > n + 10 and r[1] in self.C and self.C[r[1]].state == 'wait': del self.C[r[1]]; self.st['dead'] += 1

    def restoration(self, c):
        """the clan goes over to the true limits: its best ghost funnels are restored in several random variants"""
        rng = np.random.default_rng([self.seed, c.id, 77]); fs = sorted(c.K.values(), key=lambda f: f.fine[0]['F'])[:self.nf]; fs = [f for f in fs if f.fine[0]['F'] < c.F + self.cfg.get('dfr', 1.2)]
        for f in fs: self.tabs[0].append(f.fine[0]['D'], f.fine[0]['F'], c.id)                       # another clan has to be better in this ghost funnel to go on
        c.rq = deque()
        for v in range(self.nv):
            for f in fs:
                e = f.fine[0] if v < 3 or len(f.fine) < 2 or rng.random() < 0.6 else f.fine[rng.integers(min(len(f.fine), 5))]; kd = 'plain' if v == 0 else str(rng.choice(KINDS, p=PK))
                c.rq.append((np.array(e['x']) if v == 0 else variant(rng, np.array(e['x']), kd), round(e['F'], 3), e['src'], e['counter'], kd))
        c.gF = c.F; c.nrest = len(c.rq); c.stage = 1; c.K = {}; c.cen = None; c.hist = []; c.t = c.done; c.state = 'restore'; self.st['nrestored'] = self.st.get('nrestored', 0) + 1

    def restored(self, c):
        c.state = 'run'; c.t = c.done = self.goals[c.rung - 1]; self.st.setdefault('price', []).append([c.id, round(getattr(c, 'gF', 0.0), 3), round(c.F, 3)])
        if not c.K: self.C.pop(c.id, None); self.st['nfail'] = self.st.get('nfail', 0) + 1

    def choose(self):
        eff = self.st['eff']; lg = min(self.share, key=lambda l: eff.get(l, 0) / self.share[l]); eff[lg] = eff.get(lg, 0) + 1; b = None
        for c in self.C.values():
            if c.lg == lg and c.state == 'restore' and c.rq: return lg, c
        for c in self.C.values():
            if c.lg == lg and c.state == 'run' and c.K and c.t < self.goals[c.rung] and c.t - c.done < self.cap[c.rung] and (b is None or (c.rung, -c.t + c.done) > (b.rung, -b.t + b.done)): b = c
        return lg, b

    def elite(self):
        """parents of the surgery: best design per funnel, from the files of cfg 'elite' (npz with x and F or meta) and from the own clans"""
        if getattr(self, 'est', None) is None:
            X, F, K = [], [], []
            for f in self.cfg.get('elite', []):
                z = np.load(f); f0 = z['F'] if 'F' in z else np.array([a['F'] for a in json.loads(str(z['meta']))]); ok = np.where(np.isfinite(z['x']).all(1))[0]; ok = ok[np.argsort(f0[ok])[:4000]]; X += list(z['x'][ok]); F += list(f0[ok]); K += [[os.path.basename(f), int(i), round(float(f0[i]), 3)] for i in ok]
            self.est = [(x, float(f), k, LEAGUES.get(gen.canon(x)[1], 'X')) for x, f, k in zip(X, F, K)]
        own = [(np.array(f.fine[0]['x']), f.fine[0]['F'], [f.fine[0]['src'], f.fine[0]['counter'], round(f.fine[0]['F'], 3)], LEAGUES.get(f.fine[0]['niche'].split('|')[0], 'X')) for c in self.C.values() for f in c.K.values()]
        G = {}
        for e in self.est + own: G.setdefault(e[3], []).append(e)
        self.els = {}
        for k, L in G.items():
            L.sort(key=lambda e: e[1]); L = L[:1500]; F = np.array([e[1] for e in L]); w = np.exp(-(F - F.min()) / self.cfg.get('Tel', 0.6)); self.els[k] = (L, w / w.sum())
        self.nel = 0

    def surgery(self, rng, lg, p):
        """keeps the worker processes busy with surgery jobs and returns a finished founder of the class of league lg (or None)"""
        if self.scr is None or not hasattr(self, 'els') or self.nel > 1500: self.elite()
        if self.scr is None or self.nscr >= 1500: self.pool(rng, p)
        self.fbuf = getattr(self, 'fbuf', deque()); self.fq = getattr(self, 'fq', {}); kd = self.cfg.get('skinds', {'merge': 0.55, 'split': 0.2, 'graft': 0.1, 'rec2': 0.1, 'rec1': 0.05}); pc = self.cfg.get('sparent', {'A': 0.45, 'B': 0.4, 'E': 0.1, 'C': 0.05}); ks = [k for k in pc if k in self.els]
        for _ in range(3):
            if len(self.fbuf) > 150: break
            jc = self.st['jc'] = self.st['jc'] + 1; self.nscr += 1; self.nel += 1; k = str(rng.choice(ks, p=np.array([pc[k] for k in ks]) / sum(pc[k] for k in ks))); L, w = self.els[k]; e = L[rng.choice(len(L), p=w)]; q = str(rng.choice(list(kd), p=np.array(list(kd.values())) / sum(kd.values())))
            self.fbuf.append((e[2], self.ex.submit(jumpwork.work, (self.seed, jc, np.array(e[0]), tuple(e[2][:2]), p, q, self.scr, self.scr, 0.4, 0.6))))
        while self.fbuf and self.fbuf[0][1].done():
            par, fu = self.fbuf.popleft(); ci, cur, kind, lab = fu.result(); x = np.concatenate([ci.reshape(-1), cur[1:]])
            if np.isfinite(x).all(): self.fq.setdefault(gen.canon(x)[1], deque(maxlen=60)).append((x, kind.rstrip('b'), par))
        q = self.fq.get(self.cls.get(lg)); return q.popleft() if q else None

    def new_start(self):
        c = self.st['counter']; self.st['counter'] += 1; rng = np.random.default_rng([self.seed, c]); m = dict(counter=c, tr=[], par=[], Fp=None, free=False); p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); lg, cl = self.choose()
        if cl is not None and cl.state == 'restore':
            x, F0, src, cn, kd = cl.rq.popleft(); return x, dict(m, op='restore', fam=kd, clan=cl.id, par=[[src, cn, F0]], key='restore', rk=['re_' + kd]), 0
        if cl is None and lg in self.cfg.get('surg', []):                   # founder made by surgery on a good design of any class
            r = self.surgery(rng, lg, p)
            if r is not None:
                x, kd, par = r; m.update(op='random', fam='s_' + kd, lg=lg, key=lg + kd[:5], gh=True, rk=['fs_' + kd], par=[par])
                if rng.random() < 0.5: self.add_relax(rng, m, c); m['rk'] = ['fs_' + kd]
                return x, m, 0
        if cl is None and hasattr(self, 'founder_job') and self.cfg.get('generic', 1.0) > rng.random(): self.st['counter'] -= 1; return self.founder_job()          # evo10: founders of all types
        if cl is None:
            fam = str(rng.choice(self.fam[lg][0], p=self.fam[lg][1])); ci, cur = gen.random_start(rng, fam, p); m.update(op='random', fam=fam, lg=lg, key=lg + (fam[:2] + fam[-1] if lg == 'A' else fam[0] + fam[-1]), gh=True, rk=['f_' + fam])
            if rng.random() < 0.5: self.add_relax(rng, m, c); m['rk'] = ['f_' + fam]
            return np.concatenate([ci.reshape(-1), cur[1:]]), m, 0
        cl.t += 1; gh = cl.stage == 0
        if rng.random() < self.h['pj'] * (0.35 if cl.rung < 2 else 1.0):
            self.submit(cl, rng, p); self.buf[-1] = self.buf[-1] + (cl.stage,)
            while len(self.buf) > self.cfg.get('nbuf', 120):
                cid, par, Fj, fu, stg = self.buf.popleft(); ci, cur, kind, lab = fu.result(); d = self.C.get(cid)
                if d is None or d.stage != stg or d.state == 'restore': continue
                m.update(clan=cid, par=[par], op='jump', fam=kind.rstrip('b'), key='J%d' % stg + kind.rstrip('b'), Fj=Fj, rk=[lab], gh=stg == 0)
                if rng.random() < 0.5: self.add_relax(rng, m, c); m['rk'] = [lab, 'jump+r']
                return np.concatenate([ci.reshape(-1), cur[1:]]), m, 0
            cl.t += 1
        fs, w = cl.weights(self.h['tau'], self.h['G']); f = fs[rng.choice(len(fs), p=w)]; f.t += 1; A = f.pick(rng, self.h['Tin'], self.h['n0']); A['n'] += 1; xd = None; op = self.on[rng.choice(len(self.on), p=self.ow)]
        m.update(op=op, fam=f.id, clan=cl.id, Fp=A['F'], par=[[A['src'], A['counter'], round(A['F'], 3)]], gh=gh)
        if op in ('cross', 'blend'):
            g = f
            if op == 'cross' and rng.random() < 0.7:
                if rng.random() < 0.5: g = fs[rng.integers(len(fs))]
                else: o = [d for d in self.C.values() if d.K and d.lg == cl.lg]; g = o[rng.integers(len(o))].best()
            D = g.pick(rng, 2 * self.h['Tin'], 1e9); xd = D['x']; m['par'].append([D['src'], D['counter'], round(D['F'], 3)])
        ci, cur = gen.mutate(rng, 'tiny' if op == 'relax' else op, A['x'], xd, p)
        if op == 'relax' or (op not in ('tiny', 'current') and rng.random() < 0.35): self.add_relax(rng, m, c)
        return np.concatenate([ci.reshape(-1), cur[1:]]), m, 0

    # ---------------------------------------------------------------- racing
    def judge(self, P, F, coarse, X, J, T):
        act = [i for i in np.where(P.busy)[0] if P.its[i] in (60, 100, 150, 200, 300)]
        if not act: return
        late = [i for i in act if P.its[i] >= 100]
        if late: D = dict(zip(late, gen.desc(X[late])))
        for i in act:
            m, f, it = P.meta[i], float(F[i]), int(P.its[i]); stop = f > 1e8 or not np.isfinite(f); dupl = False; c = self.C.get(m.get('clan'))
            if m.get('clan') is not None and (c is None or c.stage != (0 if m.get('gh') else 1)): P.busy[i] = False; continue           # the clan has been given up or has left the ghost stage
            if m['op'] == 'restore':
                if it == 100: stop |= f > m['par'][0][2] + self.cfg.get('cutr', 3.0) or f > c.F + 2.5
                elif it in (150, 200): stop |= f > c.F + (1.8 if it == 150 else 1.2) or (it == 150 and f > m['par'][0][2] + 2.5)
            elif m['Fp'] is None:
                if it <= 200: g = f - m.get('Fj', 0.0); h = self.st['hist'].setdefault(m['key'] + str(it), []); h.append(round(g, 3)); del h[:-400]; stop |= len(h) > 8 and g > np.quantile(h, {60: 0.5, 100: 0.4, 150: 0.5, 200: 0.5}[it])
            elif it == 60: stop |= f > m['Fp'] + 2.5
            elif it in (100, 150): dupl = self.dup(m, f, D[i]); stop |= dupl or f > m['Fp'] + (1.0 if it == 100 else 0.5)
            elif it == 200: fb = self.N[m['fam']].fine[0]['F'] if m['fam'] in self.N else m['Fp']; cv = m['tr'][16] - f; pr = f - 1.5 * cv; stop |= not (pr < fb + 0.02 or (cv > 0.03 and pr < min(m['Fp'], fb + 0.5)))
            if stop: self.stat(m, 'dup%d' % it if dupl else 'cut%d' % it)
            if it >= 200 and f < 1e8 and (c is not None or it == 300):
                e = dict(F=f, J=float(J[i]), x=X[i].copy(), op=m['op'], fam=m['fam'], par=m['par'], src=self.out, counter=m['counter'], T=int(T[i])); new, key = self.add(e, True, m); c = self.C.get(m.get('clan'))
                if e.pop('rec', False): self.stat(m, 'rec')
                if key is not None and (new or (m['Fp'] is not None and f < m['Fp'] - 0.02)):
                    self.rows.append(dict(counter=m['counter'], op=m['op'], fam=m['fam'], par=m['par'], F=round(f, 5), J=float(J[i]), niche=key, clan=m.get('clan'), gh=bool(m.get('gh')), its=it, tr=m['tr'][::2], **({'relax': m['relax']} if 'relax' in m else {}), **({'rk': m['rk']} if m['op'] == 'jump' else {}))); self.xs.append(X[i].copy())
            if it == 300 or (stop and it == 200):
                self.stat(m, 'fin'); stop = True
                if m['Fp'] is not None:
                    if f < m['Fp'] - 0.02: self.stat(m, 'succ')
                    elif abs(f - m['Fp']) <= 0.02: self.stat(m, 'same')
            if stop:
                P.busy[i] = False
                if m['op'] == 'restore':
                    c.nrest -= 1
                    if c.nrest <= 0 and not c.rq: self.restored(c)
                elif m['op'] != 'random':
                    c.done += 1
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
        if self.nsave % 3 != 1 and not os.path.exists(self.out + '/STOP'): return
        keep = ('F', 'J', 'op', 'fam', 'par', 'src', 'counter', 'n', 'niche', 'fid', 'T'); top = []
        for stage, nme in ((0, 'ghost'), (1, 'archive')):
            al = sorted((a for c in self.C.values() if c.stage == stage for f in c.K.values() for a in f.fine), key=lambda a: a['F']); meta = [{k: a[k] for k in keep if k in a} for a in al]; cnt = {}
            np.savez(self.out + '/tmp.npz', x=np.array([a['x'] for a in al]) if al else np.zeros((0, 399)), meta=json.dumps(meta)); os.replace(self.out + '/tmp.npz', self.out + '/' + nme + '.npz')
            for m, a in zip(meta, al) if stage else ():
                cnt[a['fid']] = cnt.get(a['fid'], 0) + 1
                if cnt[a['fid']] <= 6: top.append(dict(m, x=a['x'].tolist()))
                if len(top) >= 60: break
        q = [(c.id,) + tuple(j) for c in self.C.values() if c.state == 'restore' for j in c.rq]; np.savez(self.out + '/tmp.npz', x=np.array([j[1] for j in q]) if q else np.zeros((0, 399)), meta=json.dumps([[j[0]] + list(j[2:]) for j in q])); os.replace(self.out + '/tmp.npz', self.out + '/restq.npz')
        st = dict(self.st, clans={str(c.id): dict(lg=c.lg, fam=c.fam, src=c.src, done=c.done, rung=c.rung, state=c.state, stage=c.stage, hist=c.hist[:1] + c.hist[1:][-80:], nid=c.nid, fun={str(f.id): [f.t, f.hist[:1] + f.hist[1:][-20:]] for f in c.K.values()}) for c in self.C.values()},
                  dyn2=[[s, d.tolist(), float(f), int(o)] for s in (0, 1) for d, f, o in zip(self.tabs[s].D, self.tabs[s].F, self.tabs[s].own) if o >= 0], funnels={str(f.id): [f.t, f.hist[:1] + f.hist[1:][-20:]] for c in self.C.values() if c.stage for f in c.K.values()})
        for nme, ob in (('state.json', st), ('archive.json', top)):
            json.dump(ob, open(self.out + '/' + nme + '.tmp', 'w')); os.replace(self.out + '/' + nme + '.tmp', self.out + '/' + nme)

    def top(self, n=7):
        g = lambda s: [(c.id, c.fam, c.best().fine[0]['niche'], round(c.F, 3), c.rung, c.done) for c in sorted((c for c in self.C.values() if c.K and c.stage == s), key=lambda c: c.F)[:n]]; run = {}
        for c in self.C.values():
            if c.state in ('run', 'restore'): k = '%s%d%s' % (c.lg, c.rung, 'r' if c.state == 'restore' else ''); run[k] = run.get(k, 0) + 1
        return ['TRUE'] + g(1) + ['GHOST'] + g(0) + ['rungs'] + ['%s: n %d F %s run %d' % (k, len(R), '/'.join('%.2f' % v for v in np.quantile([r[2] for r in R], [0, 0.1, 0.33])), run.get(k, 0)) for k, R in sorted(self.st['R'].items()) if R] + ['restoring', sum(v for k, v in run.items() if k[-1] == 'r'), 'restored', self.st.get('nrestored', 0), 'clans', self.st['clan'], 'tabu', self.st.get('ntabu0', 0), self.st.get('ntabu1', 0), [len(t.F) for t in self.tabs], 'conv', self.st.get('nconv', 0)]


def main():
    evo6.Bandit = Staged; evo6.main()


if __name__ == '__main__': main()
