"""Check of the recorded ancestry of the submitted design, from the first random start design to the coils of submission/.
usage: python chain.py build                                  collects starts, results, donors and records of every step from runs/ -> repro/chain.npz, repro/chain.json (run once by the author)
       python chain.py starts                                 CPU, seconds: makes every start design again from its seed and its parents and compares it with the recorded one
       CUDA_VISIBLE_DEVICES=g python chain.py links OUT       GPU, minutes: repeats every descent from its recorded start design and compares the values on the way and the result with the records
       CUDA_VISIBLE_DEVICES=g python chain.py through OUT     GPU: the whole way from the seed of the first random design, every step starting from the result of the step before as computed here
                                                              (donor designs of exchanged sections come from the file), then the exact finishing -> OUT/coils.json, judged by check.py
Steps: founder (evo12.py: random start design of a combination of coil types; Levenberg-Marquardt, coarse grid to iteration 100, then fine grid, no coil-coil limit), evo (same descent from a changed copy),
ghost (ghostramp.py: descent of deep.py without the coil-coil limit), ramp (slow closing of the limit, with crossings led past each other), hop (deephop.py: changed copy of a known minimum, descent at the full
limits), finish (polish7.py, then the polygons of check.py)."""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; sys.path.insert(0, W + 'code'); MODE = sys.argv[1] if len(sys.argv) > 1 else ''
if MODE in ('build', 'starts'): os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np
F_J, F_X = W + 'repro/chain.json', W + 'repro/chain.npz'
HAGES = [40, 80, 120, 200, 300, 460, 700, 1000, 1500, 2200]; GAGES = [60, 120, 200, 300, 400, 600, 800]; RAGES = [40, 80, 120, 160, 200, 300, 400, 550, 750, 1000, 1400, 2000]          # iterations at which the searches wrote down their values


# ---- start designs: functions of seed and parents ------------------------------------------------------------------------------------------------------------------------------------------------
def start_founder(s, par=None, don=None):
    """evo9.Staged.new_start, branch of a new clan"""
    import evo12, gen, starts; rng = np.random.default_rng(s['seed']); p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); f = s['founders']; fam = str(rng.choice(list(f), p=np.array(list(f.values())) / sum(f.values()))); ci, cur = evo12.random_start(rng, fam, p); m = dict(op='random')
    if rng.random() < 0.5: evo12.evo5.Island.add_relax(type('S', (), dict(seed=s['seed'][0]))(), rng, m, s['seed'][1])
    return np.concatenate([ci.reshape(-1), cur[1:]]), dict(fam=fam, relax=m.get('relax'))


def start_evo(s, par, don=None, ncl=0):
    """evo9.Staged.new_start, branch of a changed copy.  ncl: number of linking classes among the designs of the parent funnel at that time (not recorded; 0: the draw did not ask for it)"""
    import evo12, gen, starts; rng = np.random.default_rng(s['seed']); p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); u = rng.random(); rng.random()          # jump or copy; choice of the funnel
    first = rng.random() < 0.5
    if first and ncl > 1: rng.integers(ncl)
    rng.random(); op = s['ops'][0][rng.choice(len(s['ops'][0]), p=np.array(s['ops'][1]))]; ci, cur = gen.mutate(rng, 'tiny' if op == 'relax' else op, par, don, p); m = dict(op=op)
    if op == 'relax' or (op not in ('tiny', 'current') and rng.random() < 0.35): evo12.evo5.Island.add_relax(type('S', (), dict(seed=s['seed'][0]))(), rng, m, s['seed'][1])
    return np.concatenate([ci.reshape(-1), cur[1:]]), dict(op=op, relax=m.get('relax'), copy=bool(u >= s['pj']), asked=bool(first))


def start_ghost(s, par, don=None): return np.array(par), {}
def variants_first(x, rng, NV=24):
    """ghostramp.variants as it was before 2 h 55 min on 1 Jan 2027 (git a5ca15c): crossings are changed with gen.flip (bumps of fixed size between the nearest nodes), not with exact contact points"""
    import gen, itertools; c = x[:396].reshape(4, 3, 33); ks = [k for k in gen.contacts(c, 0.11) if k['ang'] > 20]; ks.sort(key=lambda k: k['d']); ks = ks[:10]; S = [s for r in range(len(ks) + 1) for s in itertools.combinations(range(len(ks)), r)]; n1 = 1 + len(ks); out = []
    if len(S) > NV: S = S[:n1] + [S[i] for i in sorted(n1 + rng.permutation(len(S) - n1)[:max(NV - n1, 0)])]
    for s in S:
        d = c.copy()
        for i in s: d = gen.flip(d, ks[i], 0.18, share=0.5)
        out.append((s, np.r_[d.ravel(), x[396:]]))
    return out, [(k['i'], k['j'], k['G'], round(k['d'], 3), round(k['ang'])) for k in ks]


def first_pass(d, r, k, job):
    """was this closing made by the first version?  (n0.json: number of ghost minima found before the repair; their second pass has job names with q)"""
    f = '%s%s/n0.json' % (W, d); return os.path.exists(f) and job[0] == 'r' and int(k) < json.load(open(f)).get(str(r), 0)


def start_ramp(s, par, don=None):
    import ghostramp; V, ks = (variants_first if s.get('version') == 'first' else ghostramp.variants)(np.asarray(par), np.random.default_rng(s['seed'])); return np.asarray(V[s['variant']][1]), dict(info='flips %s' % list(V[s['variant']][0]))
def start_hop(s, par, don=None):
    import deepgen; rng = np.random.default_rng(s['seed']); rng.random(); rng.random()                                     # choice of the parent, choice of the kind of change
    if s['donor']:
        if rng.random() < 0.5: rng.random(); ok = not s['donor'].startswith('d:')
        else: ok = s['donor'] == 'd:%d' % int(rng.integers(s['ndonors']))
        assert ok, 'another donor than recorded'
    x, i = deepgen.child(rng, np.asarray(par), don, s['kind']); return x, dict(info=i['info'], amp=i['amp'])
START = dict(founder=start_founder, evo=start_evo, ghost=start_ghost, ramp=start_ramp, hop=start_hop)


# ---- descents ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
class Lm:
    """descent of the staged search (evo6.main, evo5.Pool): 100 iterations on the coarse grid, the rest on the fine grid"""
    def __init__(self):
        import evo5, lm_engine3 as le; self.P = evo5.Pool; EA = le.Engine(ngk=256, nq=96, nphi=16, nth=36, ng=128, M0=5.345, K0=5.24); EB = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); self.A, self.B = self.P(EA, 256), self.P(EB, 192); self.sA, self.sB = evo5.make_step(EA), evo5.make_step(EB)
    def run(self, x, its, relax=None):
        m = dict(tr=[], gh=True); m.update(dict(relax=relax) if relax else {}); self.A.clear(); self.B.clear(); self.A.load([0], [(x, m, 0)])
        for _ in range(10): self.A.dispatch(self.sA); self.A.collect()
        self.B.load([0], [(np.asarray(self.A.s['x'])[0].copy(), m, 100)])
        for _ in range((its - 100) // 10): self.B.dispatch(self.sB); F = self.B.collect()
        return np.asarray(self.B.s['x'])[0].copy(), float(np.asarray(self.B.s['J'])[0]), float(F[0]), m['tr'][::2]


class Batch:
    """descents of deep.py, as many as wanted at once (batch of 128, as in the searches: the last bits of the results may depend on the size of the batch)"""
    def __init__(self, B=128): import deep; self.D, self.n = deep.Deep(), B
    def run(self, jobs):
        """jobs: (start design, kind, iterations); returns (result, J, phi, [phi at the ages of the searches]) for each"""
        D, CC = self.D, self.D.lim['cc']; x = np.repeat(np.asarray(jobs[0][0])[None], self.n, 0); cc = np.full(self.n, CC); dc = np.zeros(self.n)
        for k, (y, kind, _) in enumerate(jobs): x[k] = y; cc[k], dc[k] = (-1.0, 0.0) if kind == 'ghost' else (0.02, (CC - 0.02) / 200) if kind == 'ramp' else (CC, 0.0)
        S = D.init(x, cc, dc); out = [None] * len(jobs); at = [[] for _ in jobs]; n = 0; t = time.time(); NIT = 10 if any(j[1] == 'ramp' for j in jobs) else 20
        while any(o is None for o in out):
            S, H = D.run(S, NIT); n += NIT; p, J = np.asarray(H['phi'][-1]), np.asarray(H['J'][-1]); X = None
            for k, (_, kind, its) in enumerate(jobs):
                if out[k] is None and n in dict(ghost=GAGES, ramp=RAGES, hop=HAGES)[kind]: at[k].append(float(p[k]))
                if out[k] is None and n == its: X = np.asarray(S['x']) if X is None else X; out[k] = (X[k].copy(), float(J[k]), float(p[k]), at[k])
        print('  batch of %d descents, %d iterations, %.0f s' % (len(jobs), n, time.time() - t), flush=True); return out


# ---- collection of the records -----------------------------------------------------------------------------------------------------------------------------------------------------------------
def build():
    import glob, lineage7; sys.argv = sys.argv[:1]; C = [json.loads(l) for l in open(W + 'candidates.jsonl')]; c = min((c for c in C if c['valid']), key=lambda c: c['Q']); tag = c['seed']; S, Z = [], {}; jl = lineage7.jl; npz = lineage7.npz; Z_ = lambda n, k, x: Z.__setitem__('%s_%d' % (n, k), np.asarray(x))
    def name(d, ref, i): return str(ref['dsrc'][int(i[2:])]) if i.startswith('d:') else str(ref['src'][int(i[2:])]) if i.startswith('i:') else '%s:%s' % (d, i)
    while True:
        tag = tag.split('<')[0]; q = tag.split(':'); k = len(S)
        if q[0] == 'finish': d, i = q[1], q[2]; z = npz('%s/p_%s.npz' % (d, i)); S.append(dict(step='finish', tag=tag, J=float(z['Je']), cfg=json.loads(str(z['cfg'])) if 'cfg' in z else None)); Z_('x0', k, z['xs']); Z_('x', k, z['xe']); tag = str(z['tag']); continue
        d = q[0]
        if os.path.exists(W + d + '/ref.npz'):
            ref = npz(d + '/ref.npz')
            if q[1] == 'i': tag = str(ref['src'][int(q[2])]); S[-1]['frame'] = bool(k); continue
            m = jl('%s/min_%s.jsonl' % (d, q[1]))[int(q[2])]; z = npz('%s/min_%s.npz' % (d, q[1])); i = int(q[2]); b = m['b']
            S.append(dict(step='hop', tag=tag, seed=m['seed'], kind=m['kind'], donor=b, donor_tag=name(d, ref, b) if b else None, ndonors=len(ref['dx']), info=m['info'], amp=m['amp'], its=m['its'], J=m['J'], phi=m['phi'], at=m['at'], command='python code/deephop.py %s %s 1 40 %d' % (d, q[1], m['seed'][0]), time=m['time'])); Z_('x0', k, z['x0'][i]); Z_('x', k, z['x'][i])
            if b: r, j = b.split(':'); Z_('don', k, ref['dx'][int(j)] if r == 'd' else ref['x'][int(j)] if r == 'i' else npz('%s/min_%s.npz' % (d, r))['x'][int(j)])
            tag = '%s:%s' % (d, m['a']); continue
        if len(q) == 3 and os.path.exists(W + '%s/gmin_%s.npz' % (d, q[1])):
            m = jl('%s/min_%s.jsonl' % (d, q[1]))[int(q[2])]; gr, gk = (int(v) for v in m['a'][1:].split(':')); g = jl('%s/gmin_%d.jsonl' % (d, gr))[gk]; X = npz('%s/gmin_%d.npz' % (d, gr))['x'][gk]; p = npz(d + '/pool.npz'); i = int(g['job'][1:]); at = next(json.loads(l)['at'] for l in open('%s/log_%d.jsonl' % (d, gr)) if json.loads(l)['job'] == g['job'])
            S.append(dict(step='ramp', tag=tag, seed=[gr, gk], variant=int(m['n'].split(':')[1]), version='first' if first_pass(d, gr, gk, m['n']) else 'exact', info=m['info'], its=m['its'], J=m['J'], phi=m['phi'], at=m['at'], command='python code/ghostramp.py %s %d 2 40 %s/pool.npz' % (d, gr, d), time=m['time'])); Z_('x', k, npz('%s/min_%s.npz' % (d, q[1]))['x'][int(q[2])])
            S.append(dict(step='ghost', tag='%s:%s' % (d, m['a']), its=g['its'], J=g['J'], phi=g['phi'], at=at, time=g['time'])); Z_('x0', k + 1, p['x'][i]); Z_('x', k + 1, X); tag = str(p['src'][i]); continue
        row = None
        for f in sorted(glob.glob(d + '/shard_*.npz')):
            z = np.load(f); R = json.loads(str(z['rows'])); j = next((j for j, r in enumerate(R) if r['counter'] == int(q[1])), None)
            if j is not None: row, x = R[j], z['x'][j]; break
        import evo5; cfg = json.load(open(d + '.json')); seed = int(json.load(open(d + '/seed.json')) if os.path.exists(d + '/seed.json') else open(d + '/log.txt').readline().split("'")[5]); r = np.random.default_rng([seed, 999999937]); [r.choice(3) for _ in range(4)]; [r.normal() for _ in cfg.get('fams', evo5.FAMS)]; ow = {o: v * float(np.exp(0.3 * r.normal())) for o, v in cfg.get('ops', evo5.OPW).items()}; w = np.array(list(ow.values()))
        e = dict(tag=tag, seed=[seed, row['counter']], its=row['its'], J=row['J'], F=row['F'], tr=row['tr'], relax=row.get('relax'), command='python code/evo12.py %s %d 40 %s.json' % (d, seed, d)); Z_('x', k, x)
        if row['op'] == 'random': lg = next(l for l, v in cfg['founders'].items() if row['fam'] in v); S.append(dict(e, step='founder', fam=row['fam'], founders=cfg['founders'][lg])); break
        assert len(row['par']) == 1, 'steps with two parents are not supported'; S.append(dict(e, step='evo', op=row['op'], ops=[list(ow), (w / w.sum()).tolist()], pj=cfg['pjump'] * 0.35)); tag = '%s:%d' % tuple(row['par'][0][:2])
    os.makedirs(W + 'repro', exist_ok=True); json.dump(dict(candidate=c['file'].replace(W, ''), sha256=c['sha256'], Q=c['Q'], steps=S), open(F_J, 'w'), indent=1); np.savez(F_X, **Z); print(len(S), 'steps', [s['step'] for s in S])


def load(): a = json.load(open(F_J)); z = np.load(F_X); return a['steps'], {k: z[k] for k in z.files}, a
def dist(a, b): import deepgen; d = deepgen.dist(a, b); return float(d[:, 0].max()), float(d[:, 1].max())


if __name__ == '__main__':
    if MODE == 'build': build(); sys.exit()
    if MODE == 'finish':                                                       # last step of 'through'
        import subprocess, finish, polish7 as p7, coilbase as cb; out = sys.argv[2]; x = np.load(out + '/x_through.npz')['x_1']; A = json.load(open(F_J)); finish.CFG.update(A['steps'][0].get('cfg') or dict(NS=800)); print('  start of the exact finishing, difference to the record %.1e' % np.abs(x - np.load(F_X)['x0_0']).max()); x, J, vio, H = finish.smooth(p7.Polisher(poly=False), x); print('  finish: smooth contacts, %d iterations, J %.6e' % (len(H), J), flush=True); y, Je, ok = finish.polygons(p7.Polisher(poly=True), x); cb.save_coils(out + '/coils.json', y[:396].reshape(4, 3, 33), np.r_[1.0, y[396:]])
        q = json.loads(subprocess.run([sys.executable, '-I', '/task/check.py', out], capture_output=True, text=True).stdout); json.dump(q, open(out + '/check_replay.json', 'w')); u, v = (np.array(json.load(open(f + '/coils.json'))['coils']) for f in (out, W + os.path.dirname(A['candidate']))); print('  end: Q', q.get('objective'), 'valid', q['valid'], '| registered: Q', A['Q'], '| largest coefficient difference %.1e m' % np.abs(u - v).max()); sys.exit()
    S, Z, A = load(); n = len(S); t0 = time.time(); dev = lambda a, b: float(np.abs(np.asarray(a) - np.asarray(b)).max()); bad = 0
    if MODE == 'starts':
        print('every start design from its seed and its parents, compared with the record (largest difference of a coefficient)')
        for k in range(n - 1, -1, -1):
            s = S[k]; par = Z.get('x_%d' % (k + 1)); don = Z.get('don_%d' % k)
            if s['step'] == 'finish': d = dev(par, Z['x0_%d' % k]); i = {}
            elif s['step'] == 'evo': i = {}; d = None
            else: x, i = START[s['step']](s, par, don); d = dev(x, Z['x0_%d' % k]) if 'x0_%d' % k in Z else None
            if s['step'] == 'founder': ok = i['fam'] == s['fam'] and i['relax'] == s['relax']; d = None
            elif s['step'] == 'evo': c = [start_evo(s, par, None, m) for m in range(1, 7)]; c = [v for _, v in c if v['op'] == s['op'] and v['relax'] == s['relax'] and v['copy']]; ok = len(c) > 0; i = c[0] if c else {}
            else: ok = (d is None or d < 1e-12) and i.get('info', s.get('info')) == s.get('info')
            bad += not ok; print('  %-7s %-28s %s  %s %s' % (s['step'], s['tag'], 'start design not recorded, parameters %s' % ('agree' if ok else 'DIFFER') if d is None else 'difference %.1e' % d, {q: v for q, v in i.items() if v is not None}, '' if ok else '  <-- FAIL'), flush=True)
        print('starts: %s, %.0f s' % ('PASS' if not bad else '%d FAILURES' % bad, time.time() - t0)); sys.exit(bad > 0)
    out = sys.argv[2]; os.makedirs(out, exist_ok=True); rep = []; res = {}
    def report(k, x, J, val, at, ref):
        s = S[k]; d = dist(x, Z['x_%d' % k]) if dev(x, Z['x_%d' % k]) else (0.0, 0.0); q = max([abs(a - b) for a, b in zip(at, ref)] + [0.0]); rep.append(dict(tag=s['tag'], step=s['step'], J=J, J_recorded=s['J'], value=val, largest_difference_on_the_way=q, rms=d[0], largest=d[1])); print('  %-7s %-28s J %.6e, recorded %.6e (ratio - 1 = %+.1e); values on the way differ by at most %.1e; coils differ by %.1e m rms, %.1e m at most' % (s['step'], s['tag'], J, s['J'], J / s['J'] - 1, q, *d), flush=True)
        json.dump(rep, open(out + '/report_%s.json' % MODE, 'w'), indent=1); np.savez(out + '/x_%s.npz' % MODE, **{'x_%d' % i: v for i, v in res.items()})
    def evo_start(k, par, L):
        """the number of linking classes in the parent funnel was not recorded: the one whose descent has the recorded values"""
        best = None; seen = []
        for m in range(1, 7):
            x, i = start_evo(S[k], par, None, m)
            if i['op'] != S[k]['op'] or i['relax'] != S[k]['relax'] or any(np.array_equal(x, y) for y in seen): continue
            seen.append(x); r = L.run(x, S[k]['its'], i['relax']); q = max(abs(a - b) for a, b in zip(r[3], S[k]['tr']))
            if best is None or q < best[0]: best = (q, r, m)
        print('  %d different start designs possible for this copy, the one for %d linking classes agrees best' % (len(seen), best[2])); return best[1]
    only = sys.argv[3].split(',') if len(sys.argv) > 3 else None; fr = next((Z['x_%d' % j] for j in range(n) if S[j]['step'] == 'ramp'), None)
    def frame(s, x):
        """order of the coils, symmetry images and start of the parameter as in the lists of the hop search (deephop.Minima.frame)"""
        import gen, deepgen as dg; return dg.join(*gen.align(*dg.split(fr), *dg.split(x))[:2]) if s['step'] == 'hop' else x
    L = Lm() if not only or 'founder' in only or 'evo' in only else None
    for k in range(n - 1, -1, -1):
        s = S[k]
        if L is None and s['step'] in ('founder', 'evo'): continue
        if s['step'] == 'founder': x, i = start_founder(s); r = L.run(x, s['its'], i['relax'])
        elif s['step'] == 'evo': r = evo_start(k, res[k + 1] if MODE == 'through' else Z['x_%d' % (k + 1)], L)
        else: break
        res[k] = r[0]; report(k, r[0], r[1], r[2], r[3], s['tr'])
    del L; D = Batch(); todo = [j for j in range(k, 0 if S[0]['step'] == 'finish' else -1, -1) if not only or S[j]['step'] in only]
    if MODE == 'links':
        J = []
        for k in todo: s = S[k]; J.append((Z['x0_%d' % k] if 'x0_%d' % k in Z else START[s['step']](s, Z['x_%d' % (k + 1)], Z.get('don_%d' % k))[0], s['step'], s['its']))
        for k, r in zip(todo, D.run(J)): res[k] = frame(S[k], r[0]); report(k, res[k], *r[1:3], r[3], S[k]['at'])
    else:
        for k in todo:
            s = S[k]; x, _ = START[s['step']](s, res[k + 1], Z.get('don_%d' % k)); r = D.run([(x, s['step'], s['its'])])[0]; y = r[0]
            if s['step'] == 'ramp': fr = y
            y = res[k] = frame(s, y); report(k, y, *r[1:3], r[3], s['at'])
    print('%s: %.0f s' % (MODE, time.time() - t0))
    if MODE == 'through' and S[0]['step'] == 'finish': del D; import subprocess; sys.stdout.flush(); subprocess.run([sys.executable, os.path.abspath(__file__), 'finish', out], check=True); print('  from the first random design to the end: %.0f s' % (time.time() - t0))          # a process of its own, as in the search: polish7.py asks XLA for deterministic operations, which works only before the first use of the GPU
