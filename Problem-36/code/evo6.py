"""Funnel-bandit search, version 6 (pools, engines, racing rules and moves of evo5; new archive and effort allocation).

A *funnel* is a set of designs whose coil descriptors (length, |centroid|, radius of gyration of the four coils) lie within RHO_F of the
best member.  Effort (children) goes to funnels in proportion to exp(-(projected F)/tau), where
   projected F = best F - GAIN * (improvement during the second half of the effort spent so far; a prior for young funnels),
so new or still improving funnels are deepened and exhausted ones are left alone.  Inside a funnel the entries are kept separately for
every value of the total coil-coil linking (crossings inside the central bundle).

usage: CUDA_VISIBLE_DEVICES=g python evo6.py OUT SEED HOURS CONFIG.json      (resumable from OUT/state.json + OUT/archive.npz)
"""
import os, sys, time, json, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')      # 16 cores only: never let BLAS take all visible cores
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evo5
from evo5 import *


class Funnel:
    def __init__(self, fid, t=0, hist=None): self.id, self.t, self.hist, self.fine, self.c = fid, t, hist or [], [], None

    def arrays(self):
        if self.c is None: self.c = (np.array([e['D'] for e in self.fine]), np.array([e['F'] for e in self.fine]), np.array([e['T'] for e in self.fine]))
        return self.c

    def add(self, e, nT=12, nmax=60, tol=0.08, tolF=0.3):
        """nT entries per linking class, nmax in total"""
        if self.fine:
            D, F, T = self.arrays(); k = np.where((T == e['T']) & (np.abs(F - e['F']) < tolF))[0]
            if len(k): k = k[gen.ddist(e['D'], D[k]) < tol]
            if len(k):
                if e['F'] >= F[k].min(): return False
                e['n'] = 0.5 * max(self.fine[j]['n'] for j in k); kk = set(k.tolist()); self.fine = [a for j, a in enumerate(self.fine) if j not in kk]
        self.fine.append(e); self.fine.sort(key=lambda a: a['F']); self.c = None
        same = [a for a in self.fine if a['T'] == e['T']]
        if len(same) > nT: self.fine.remove(same[-1])
        del self.fine[nmax:]
        if self.fine[0] is e: self.hist.append([self.t, round(e['F'], 4)])
        return any(a is e for a in self.fine)

    PRIOR = 0.6                                                       # typical gain of a funnel during its first ~80 children (measured: 0.1-0.5)

    def gain(self, t0=80.0):
        prior = self.PRIOR
        F = self.fine[0]['F']; h = [f for t, f in self.hist if t <= self.t / 2]; g = (h[-1] if h else self.hist[0][1]) - F if self.hist else 0.0
        return max(g, prior * np.exp(-self.t / t0))

    def pick(self, rng, Tin, n0):
        D, F, T = self.arrays(); idx = np.arange(len(F))
        if rng.random() < 0.5:                                             # first a linking class, then a member
            cl = [c for c in np.unique(T) if F[T == c].min() < F.min() + 1.0]; idx = np.where(T == cl[rng.integers(len(cl))])[0]
        w = np.exp(-(F[idx] - F[idx].min()) / Tin) / (1 + np.array([self.fine[i]['n'] for i in idx]) / n0)
        return self.fine[idx[rng.choice(len(idx), p=w / w.sum())]]


class Bandit(Island):
    RHO_F, MERGE = 0.45, 0.25

    def __init__(self, out, seed, cfg):
        self.K, self.cen, self.nid = {}, None, 0; super().__init__(out, seed, cfg)
        if not os.path.exists(out + '/state.json'): self.import_div(cfg.get('import_div', [])); self.h['ninit'] = len(self.queue) + cfg.get('nrand', 0)
        self.h.update(tau=cfg.get('tau', 0.5), Tin=cfg.get('Tin', 0.3), n0=cfg.get('n0', 20.0), G=cfg.get('gain', 2.0))

    # Island.__init__ calls add() while resuming: entries carry their funnel id
    def centers(self):
        if self.cen is None: self.cen = (list(self.K), np.array([f.fine[0]['D'] for f in self.K.values()]))
        return self.cen

    def add(self, e, count=True):
        if not np.isfinite(e['x']).all(): e.pop('T', None); return False, None
        x, pk = gen.canon(e['x']); T = int(e.pop('T')) if 'T' in e else int(linkgpu.complexity(x)[0]); e.update(x=x, D=gen.desc(x)[0], T=T, niche='%s|%d' % (pk, T), rec=False); e.setdefault('n', 0.0)
        if pk in self.h['ban']: return False, None
        fid = e.get('fid') if not count else None
        if fid is None and self.K:
            ids, C = self.centers(); d = gen.ddist(e['D'], C); k = int(d.argmin()); fid = ids[k] if d[k] < self.RHO_F else None
        if fid is None: fid = self.nid
        self.nid = max(self.nid, fid + 1); f = self.K.get(fid)
        if f is None: f = self.K[fid] = Funnel(fid, *self.fmeta.get(str(fid), (0, None))) if hasattr(self, 'fmeta') else Funnel(fid)
        e['fid'] = fid; old = f.fine[0]['F'] if f.fine else None; h0 = list(f.hist); new = f.add(e)
        if not count: f.hist = h0 or f.hist
        if f.fine[0] is e:
            self.cen = None; e['rec'] = old is not None and e['F'] < old - 0.01
            if count: self.merge(fid)
        if count and e['F'] < self.st['best'] - 0.01: self.st['best'] = e['F']; self.st['ibest'] = self.st['nit']
        return new, e['fid']

    def merge(self, fid):
        ids, C = self.centers(); i = ids.index(fid); d = gen.ddist(C[i], C); d[i] = 9
        for j in np.where(d < self.MERGE)[0]:
            a, b = self.K[fid], self.K[ids[j]]
            if a.t < b.t: a.hist = b.hist if b.fine[0]['F'] <= a.fine[0]['F'] else b.hist + [[b.t, a.fine[0]['F']]]
            a.t = max(a.t, b.t)
            for e in b.fine: e['fid'] = fid; h = list(a.hist); a.add(e); a.hist = h
            del self.K[ids[j]]; self.cen = None

    def weights(self):
        fs = list(self.K.values()); pr = np.array([f.fine[0]['F'] - self.h['G'] * f.gain() for f in fs]); o = np.argsort(pr)[:80]; w = np.exp(-(pr[o] - pr[o[0]]) / self.h['tau'])
        return [fs[i] for i in o], w / w.sum(), pr[o]

    def new_start(self):
        c = self.st['counter']; self.st['counter'] += 1; rng = np.random.default_rng([self.seed, c]); m = dict(counter=c, tr=[], par=[], Fp=None, free=False)
        if self.queue: x, par = self.queue.popleft(); return x, dict(m, op='import', fam='import', par=par, free=True), 0
        p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); op = self.on[rng.choice(len(self.on), p=self.ow)]
        if op == 'random' or c < self.h['ninit'] or not self.K:
            fam = self.fn[rng.choice(len(self.fn), p=self.fw)]; ci, cur = gen.random_start(rng, fam, p); m.update(op='random', fam=fam)
            if rng.random() < 0.5: self.add_relax(rng, m, c)
        else:
            fs, w, _ = self.weights(); f = fs[rng.choice(len(fs), p=w)]; f.t += 1; A = f.pick(rng, self.h['Tin'], self.h['n0']); A['n'] += 1; xd = None
            m.update(op=op, fam=f.id, Fp=A['F'], par=[[A['src'], A['counter'], round(A['F'], 3)]])
            if op in ('cross', 'blend'):
                g = f if op == 'blend' or rng.random() < 0.4 else fs[rng.choice(len(fs), p=w) if rng.random() < 0.5 else rng.integers(len(fs))]
                D = g.pick(rng, 2 * self.h['Tin'], 1e9); xd = D['x']; m['par'].append([D['src'], D['counter'], round(D['F'], 3)])
            ci, cur = gen.mutate(rng, 'tiny' if op == 'relax' else op, A['x'], xd, p)
            if op == 'relax' or (op not in ('tiny', 'current') and rng.random() < 0.35): self.add_relax(rng, m, c)
        return np.concatenate([ci.reshape(-1), cur[1:]]), m, 0

    def dup(self, m, F, D):
        f = self.K.get(m['fam'])
        if f is None: return False
        E, Fe, _ = f.arrays(); d = gen.ddist(D, E); return bool(np.any((d < 0.03) & (F > Fe - 0.01) & (F < Fe + 0.4)))

    def import_div(self, spec):
        """[glob, n, r]: the best designs of every archive that are at least r apart in descriptor space"""
        for pat, n, r in spec:
            for g in sorted(glob.glob(pat)):
                if g.endswith('.npz'): z = np.load(g); X = z['x']; M = json.loads(str(z['meta']))
                else: M = json.load(open(g)); X = np.array([e['x'] for e in M])
                ok = np.isfinite(X).all(1); X = X[ok]; M = [m for m, k in zip(M, ok) if k]; D = gen.desc(X); keep = []
                for i in np.argsort([m['F'] for m in M]):
                    if len(keep) >= n: break
                    if not keep or gen.ddist(D[i], D[keep]).min() > r: keep.append(i)
                for i in keep: self.queue.append((X[i], [[M[i].get('src', g), M[i].get('counter', -1), round(M[i]['F'], 3)]]))

    @property
    def N(self): return self.K                                        # Island.judge / dup look up self.N[m['fam']].fine

    @N.setter
    def N(self, v): pass

    def save(self):
        if self.rows:
            np.savez('%s/shard_%05d.npz' % (self.out, self.shard), x=np.array(self.xs), rows=json.dumps(self.rows))
            if len(self.rows) >= 3000: self.shard += 1; self.rows, self.xs = [], []
        if len(self.K) > 700:                                          # forget funnels that are neither among the deepest nor among the best projections
            keepf = {f.id for f in sorted(self.K.values(), key=lambda f: f.fine[0]['F'])[:300]} | {f.id for f in sorted(self.K.values(), key=lambda f: f.fine[0]['F'] - self.h['G'] * f.gain())[:300]}
            self.K = {k: f for k, f in self.K.items() if k in keepf}; self.cen = None
        inj = self.out + '/inject.json'                                # designs handed over from other runs while this one is running
        if os.path.exists(inj):
            L = json.load(open(inj)); os.replace(inj, inj + '.%d.done' % self.st['counter'])
            for e in L: self.queue.append((np.array(e['x']), [[e.get('src', 'inject'), e.get('counter', -1), round(e['F'], 3)]]))
        al = sorted((a for f in self.K.values() for a in f.fine), key=lambda a: a['F']); keep = ('F', 'J', 'op', 'fam', 'par', 'src', 'counter', 'n', 'niche', 'fid')
        meta = [{k: a[k] for k in keep if k in a} for a in al]; self.st['funnels'] = {str(f.id): [f.t, f.hist[:1] + f.hist[1:][-60:]] for f in self.K.values()}
        np.savez(self.out + '/tmp.npz', x=np.array([a['x'] for a in al]) if al else np.zeros((0, 399)), meta=json.dumps(meta)); os.replace(self.out + '/tmp.npz', self.out + '/archive.npz')
        top = []                                                        # archive.json: best entries, at most 6 per funnel
        cnt = {}
        for m, a in zip(meta, al):
            cnt[a['fid']] = cnt.get(a['fid'], 0) + 1
            if cnt[a['fid']] <= 6: top.append(dict(m, x=a['x'].tolist()))
            if len(top) >= 60: break
        for nme, ob in (('state.json', self.st), ('archive.json', top)):
            json.dump(ob, open(self.out + '/' + nme + '.tmp', 'w')); os.replace(self.out + '/' + nme + '.tmp', self.out + '/' + nme)

    def top(self, n=8):
        fs = sorted(self.K.values(), key=lambda f: f.fine[0]['F'])[:n]; w = self.weights() if self.K else ([], [], [])
        act = [(f.id, f.fine[0]['niche'].split('|')[0].replace(',', ''), round(f.fine[0]['F'], 2), f.t, round(f.gain(), 2), round(float(p), 2)) for f, p in list(zip(w[0], w[1]))[:5]]
        return [(f.id, f.fine[0]['niche'], len(f.fine), round(f.fine[0]['F'], 3), f.t) for f in fs] + ['active'] + act


# resume: funnel meta data must be known before Island.__init__ re-adds the archive
_init = Island.__init__
def _binit(self, out, seed, cfg, seeds=None):
    if isinstance(self, Bandit) and os.path.exists(out + '/state.json'): self.fmeta = json.load(open(out + '/state.json')).get('funnels', {})
    _init(self, out, seed, cfg)
    if isinstance(self, Bandit) and hasattr(self, 'fmeta'): del self.fmeta; self.cen = None
Island.__init__ = _binit


def handover(I, pool, n=25, dF=1.2):
    """give the best member of every deep funnel to the pooled run (picked up by its next save())"""
    fs = sorted(I.K.values(), key=lambda f: f.fine[0]['F'])[:n]; fb = fs[0].fine[0]['F']; L = []
    for f in fs:
        if f.fine[0]['F'] < fb + dF:
            for a in f.fine[:2]: L.append(dict(F=a['F'], x=a['x'].tolist(), src=a['src'], counter=a['counter']))
    p = pool + '/inject.json'
    if os.path.exists(p): L = json.load(open(p)) + L
    json.dump(L, open(p + '.tmp', 'w')); os.replace(p + '.tmp', p)


def main():
    out, seed, hours, cfg = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), json.load(open(sys.argv[4])); os.makedirs(out, exist_ok=True); tend = time.time() + 3600 * hours
    stride = int(sys.argv[5]) if len(sys.argv) > 5 else 0                # > 0: independent runs OUT/i<seed> with seeds SEED, SEED + stride, ...
    evo5.SOFT = cfg.get('soft')
    lim = dict(dict(M0=5.345, K0=5.24), **cfg.get('lim', {}))          # 'lim': other limits (search on a relaxed or tightened problem; its designs are handed over to a run with the true limits)
    mk = lambda *d: le.Engine(**{k: v for q in d for k, v in q.items()}); EA = mk(dict(ngk=256, nq=96, nphi=16, nth=36, ng=128), lim, cfg.get('engA', {})); EB = mk(dict(ngk=512, nq=128, nphi=20, nth=48, ng=192), lim, cfg.get('engB', {}))          # 'engA', 'engB': finer engines (search inside one funnel)
    As = [Pool(EA, cfg.get('BA', 256)) for _ in range(2)]; Bs = [Pool(EB, cfg.get('BB', 192)) for _ in range(2)]; sA, sB = make_step(EA), make_step(EB); Funnel.PRIOR = cfg.get('prior', Funnel.PRIOR)
    log = open(out + ('/log_%d.txt' % seed if stride else '/log.txt'), 'a')
    print('start', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), sys.argv, 'commit', os.popen('git -C /workspace rev-parse --short HEAD').read().strip(), file=log, flush=True)
    while time.time() < tend and not os.path.exists(out + '/STOP'):
        d = '%s/i%d' % (out, seed) if stride else out
        if not os.path.exists(d + '/DONE'):
            I = Bandit(d, seed, cfg); print('bandit', seed, I.h, getattr(I, 'info', ''), 'funnels', len(I.K), 'queue', len(I.queue), file=log, flush=True)
            if I.run(As, Bs, sA, sB, log, out + '/STOP', tend) and stride:
                fs = sorted(I.K.values(), key=lambda f: f.fine[0]['F'])[:12]
                with open(out + '/summary.jsonl', 'a') as g: g.write(json.dumps(dict(seed=seed, time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), nit=I.st['nit'], starts=I.st['counter'], wall=round(I.st['wall']), ibest=I.st['ibest'],
                    best=[(f.id, f.fine[0]['niche'], round(f.fine[0]['F'], 3), f.t, np.round(np.sort(f.fine[0]['D'][:, 0])[::-1], 2).tolist()) for f in fs], op=I.st['op'])) + '\n')
                if cfg.get('pool'): handover(I, cfg['pool'])
                open(d + '/DONE', 'w').write(str(fs[0].fine[0]['F']))
        if not stride: break
        seed += stride


if __name__ == '__main__': main()
