"""report section on the semi-ghost landscape (limit between small coils only): values of the known families, closings of the one minimum below the best known value by crossing sides, search for new minima  ->  docs/semi.md, analysis/semi.json"""
import os, sys, json, glob, collections
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, ghostramp as gr, fineclass
OTHER = {}                                                                  # lowest minimum outside the submitted arrangement, per landscape (log J)
W = '/workspace/'; BEST = -22.8553; z = np.load(W + 'runs/th_calib/semi1.npz'); X, P, V, F, GH = z['x'], z['phi'], z['viol'], z['fam'], z['ghost']; o = []
K = np.load(W + 'runs/tabu_r_known.npz', allow_pickle=True); pg = {k: float(K['phi'][K['fam'] == k].min()) for k in set(K['fam'])}; fam = {}
for k in range(F.max() + 1):
    m = (F == k) & (V < 3e-3); fam[k + 1] = dict(ghost=pg.get(k, -23.093), semi=float(P[m].min()) if m.any() else None, descents=int((F == k).sum()))
ok = np.where((V < 3e-3) & (P < -22.3))[0]; ok = ok[np.argsort(P[ok])]; D = gen.desc(X[ok]); R = []
for a, i in enumerate(ok):
    j = [r for r in R if gen.ddist(D[a], D[r[:1]]).min() < 0.05]
    if j: j[0].append(a)
    else: R.append([a])
mins = [(float(P[ok[r[0]]]), sorted({int(F[ok[a]]) + 1 for a in r}), len(r)) for r in R]; e = lambda v: '%.2fe-10' % (np.exp(v) * 1e10)
def closed_():
    """minima reached from the designs that converged at the full limits (runs/sm_c0, runs/sm_c1)"""
    X, P, C = [], [], []
    for d, pl, sel in (('sm_c0', 'pool', None), ('sm_c1', 'pool2', None)):
        a, b = np.load(W + 'runs/%s/semi.npz' % d), np.load(W + 'runs/%s/%s.npz' % (d, pl)); w = a['why'] > 0; X.append(a['x'][w]); P.append(a['phi'][w]); C.append(b['F'][w])
    n = len(np.load(W + 'runs/sm_c0/pool.npz')['F']) + len(np.load(W + 'runs/sm_c1/pool.npz')['F']); X, P, C = np.concatenate(X), np.concatenate(P), np.concatenate(C); D = gen.desc(X); R = []
    for i in np.argsort(P):
        j = [r for r in R if gen.ddist(D[i], D[r[0]][None]).min() < 0.05 or (abs(P[i] - P[r[0]]) < 0.012 and gen.ddist(D[i], D[r[0]][None]).min() < 0.1)]
        if j: j[0].append(i)
        else: R.append([i])
    raw = len(np.load(W + 'runs/semi_s/closed_raw.npz')['P']); R = [r for r in R if len(r) > 1 or P[r[0]] < -22.5]
    return '{:,}'.format(raw), '{:,}'.format(n), len(R), '\n'.join('| %s | %d | %s |' % (e(P[r[0]]), len(r), e(C[r].min())) for r in R[:8])

KN = {'1,1': ('large loop around plasma and axis', 'large loops around plasma and axis'), '1,2': ('loop with two turns around the axis', 'loops with two turns around the axis'), '1,0': ('coil around the plasma only', 'coils around the plasma only'), '0,1': ('ring around the axis', 'rings around the axis'), '0,0': ('small loop', 'small loops')}
def kind_(a): c = collections.Counter(a.split()); return ', '.join('%d %s' % (c[q], KN[q][c[q] > 1]) for q in KN if c[q])


def evo_new():
    """end of the best designs of the evolution runs with tabu list (runs/sp_e*, runs/sp_f*) compared with the list of all other runs"""
    KX, KP, X, P, m = [], [], [], [], 0
    for f in [W + 'runs/th_calib/semi1.npz'] + sorted(glob.glob(W + 'runs/sm_*/semi.npz')) + sorted(glob.glob(W + 'runs/sp_*/semi.npz')):
        q = np.load(f); ok = (q['viol'] < 3e-3) & (q['phi'] < -21.8) & (q['why'] > 0 if 'why' in q.files else True); c = '/sp_e' in f or '/sp_f' in f
        if c: m += len(q['phi']); ok &= q['phi'] < -22.3; X.append(q['x'][ok]); P.append(q['phi'][ok])
        else: KX.append(q['x'][ok]); KP.append(q['phi'][ok])
    KX, KP, X, P = np.concatenate(KX), np.concatenate(KP), np.concatenate(X), np.concatenate(P); K, D = gen.desc(KX), gen.desc(X); new = [i for i in range(len(P)) if not ((gen.ddist(D[i], K) < 0.05) & (np.abs(KP - P[i]) < 0.05)).any()]
    return 'of their %s best designs, followed in the same way, %d ended below 2.07e-10, %s.' % ('{:,}'.format(m), len(P), 'all of them in minima that were known before' if not new else '%d of them in minima that were not known before, lowest %s' % (len(new), e(min(P[i] for i in new))))


def cross_new():
    """how many minima below -22.3 from the exchange of coils (runs/sq_cross*, followed in runs/sp_k*) are not on the list of all other runs"""
    KX, KP, X, P, m = [], [], [], [], 0
    for f in [W + 'runs/th_calib/semi1.npz'] + sorted(glob.glob(W + 'runs/sm_*/semi.npz')) + sorted(glob.glob(W + 'runs/sp_*/semi.npz')):
        q = np.load(f); ok = (q['viol'] < 3e-3) & (q['phi'] < -21.8) & (q['why'] > 0 if 'why' in q.files else True); c = np.array(['sq_cross' in str(a) or 'sq_mix' in str(a) for a in q['src']]) if '/sp_k' in f else np.zeros(len(q['phi']), bool); m += int(c.sum())
        KX.append(q['x'][ok & ~c]); KP.append(q['phi'][ok & ~c]); X.append(q['x'][ok & c & (q['phi'] < -22.3)]); P.append(q['phi'][ok & c & (q['phi'] < -22.3)])
    KX, KP, X, P = np.concatenate(KX), np.concatenate(KP), np.concatenate(X), np.concatenate(P); K, D = gen.desc(KX), gen.desc(X); new = [i for i in range(len(P)) if not ((gen.ddist(D[i], K) < 0.05) & (np.abs(KP - P[i]) < 0.05)).any()]
    g = []
    for i in sorted(new, key=lambda i: P[i]):                                # the same new minimum is found more than once
        if not any(gen.ddist(D[i], D[j][None]).min() < 0.05 and abs(P[i] - P[j]) < 0.05 for j in g): g.append(i)
    return 'The %s different designs of these searches that passed all limits of the filter were followed with the batched SQP engine; %s ended below 2.07e-10, %s.' % ('{:,}'.format(m), '{:,}'.format(len(P)), 'all of them in minima that the other searches know' if not new else '%d of them in %s (%s; the nearest known minima differ by %.2f in the descriptors and %.2f in log J), all others in minima that the other searches know' % (len(new), 'one minimum that can be called new' if len(g) == 1 else '%d minima that can be called new' % len(g), e(min(P[i] for i in new)), *(lambda i: (lambda d: (d.min(), abs(KP[d.argmin()] - P[i])))(gen.ddist(D[i], K)))(g[0])))


def tight_():
    """the landscape in which only coils around the plasma may pass through each other (FREE=plasma; runs/sp_*, runs/sq_*)"""
    import gather; X, P = [], []; n = k = 0
    for f in sorted(glob.glob(W + 'runs/sp_*/semi.npz')): q = np.load(f); i = (q['why'] > 0) & (q['phi'] < -21.6) & (q['viol'] < 3e-3); X.append(q['x'][i]); P.append(q['phi'][i]); k += len(q['phi'])
    cr = nj = cl = m1 = m2 = m3 = 0
    for f in glob.glob(W + 'runs/sq_*/log.jsonl'):
        a = [json.loads(l) for l in open(f) if l.strip()]; v = sum(a[i]['done'] for i in range(len(a)) if i + 1 == len(a) or a[i + 1]['t'] < a[i]['t'])
        if 'cross1' in f: cr += v; nj = nj or len(np.load(W + 'runs/semi_s/cross_pairs.npz')['jobs'])
        elif 'cross2' in f: cl += v
        elif 'mix1' in f: m1 += v
        elif 'mix2' in f: m2 += v
        elif 'mix3' in f: m3 += v
        else: n += v
    ev = [json.load(open(f)) for f in sorted(glob.glob(W + 'runs/semi_[ef]/state.json'))]; more = ''
    if cr: u = np.load(W + 'runs/semi_s/cross_pairs.npz'); more += ' Then the coils of the known minima were exchanged systematically: the two large loops of one minimum with the two small ones of another, %s of the %s ordered pairs of %d minima, those with the lowest sum of their values first (`code/semi_cross.py`); and one large loop of a minimum with a large loop of another, %s of %s designs. Half known, half random designs followed: the two small loops of a known minimum with two new random large loops (%s designs), the two large loops of a known minimum with new random small ones (%s designs), and the small loops of the eight lowest minima with random large loops of a much wider range of shapes (%s designs; `code/semi_mix.py`). %s' % ('{:,}'.format(cr), '{:,}'.format(nj), len(u['phi']), '{:,}'.format(cl), '{:,}'.format(len(np.load(W + 'runs/semi_s/cross_large.npz')['jobs'])), '{:,}'.format(m1), '{:,}'.format(m2), '{:,}'.format(m3), cross_new())
    if m1 + m3 and os.path.exists(W + 'analysis/recapture2.json'):
        u = json.load(open(W + 'analysis/recapture2.json'))['cuts']; a, b = u['random large loops -22.5'], u['random large loops -22.3']
        more += ' The searches with two random large loops are a further sample for the completeness of the list (`code/recapture2.py`): below 1.69e-10 they reached %d of the %d minima known from all other searches, %d times in all, and %s unknown one; below 2.07e-10 %d of %d and %s unknown (the one just named is counted as a variant of a known one here), which gives an estimate of %.0f and %.0f minima in all. Two coils of every such design come from a known minimum, so these are lower estimates, too.' % (a['both'], a['list'], a['hits'], 'no' if not a['only_sample'] else str(a['only_sample']), b['both'], b['list'], 'no' if not b['only_sample'] else str(b['only_sample']), a['estimate'], b['estimate'])
    if ev: more += ' %s evolution run%s from random starts searched this landscape with all known minima on the tabu list (`code/evo15.py`, `code/semi_loop2.sh`; %.0f million iterations, %s designs); %s' % ({1: 'One', 2: 'Two'}[len(ev)], 's' if len(ev) > 1 else '', sum(a['nit'] for a in ev) / 1e6, '{:,}'.format(sum(a['counter'] for a in ev)), evo_new()) + ' In the first round of one of them (refusal radius 0.15) five clans with random start designs ran to below 2.07e-10 next to the minimum of the submitted design before they were refused.'
    X, P = np.concatenate(X), np.concatenate(P); D = gen.desc(X); R = []
    for i in np.argsort(P):
        j = [r for r in R if abs(P[i] - P[r[0]]) < 0.03 and gen.ddist(D[i], D[r[0]][None]).min() < 0.06]
        if j: j[0].append(i)
        else: R.append([i])
    sub = gen.desc(X[[np.argmin(P)]]); oth = [r for r in R if gen.ddist(D[r[0]], sub).min() > 0.07]; lab = gather.label(X[[r[0] for r in oth]]); K = {}
    for r, a in zip(oth, lab): K.setdefault(a, []).append(float(P[r[0]]))
    lo = min(min(v) for v in K.values()); OTHER['tight'] = lo; return ('A tighter variant of the same idea (`FREE=plasma`): only coils that go around the plasma may pass through each other, rings and small loops keep their distance from all coils. The basin of the submitted design has the same minimum there. All 1,235 converged closed designs and %s changed copies of the minima they lead to were followed (%s batched descents, with those named next).%s The lowest minimum for every combination of coil types, without the basin of the submitted design (minima within a descriptor distance of 0.07 of its lowest one):\n\n| Coils | Minima below 4.2e-10 | Lowest J |\n|---|---|---|\n' % ('{:,}'.format(n), '{:,}'.format(k), more)
        + '\n'.join('| %s | %d | %s |' % (kind_(a), len(v), e(min(v))) for a, v in sorted(K.items(), key=lambda q: min(q[1]))) + ('\n\nAgain nothing else comes below 1.186e-10.' if lo > BEST else '\n\n%d minima lie below 1.186e-10.' % sum(x < BEST for v in K.values() for x in v)))


def scans_():
    """searches for further minima of this landscape: designs, passed, minima (from the logs of the streams runs/ss_*, all deep descents runs/sm_*/semi.npz)"""
    kinds = [('random designs of any kind (`founders.py`)', ['ss_cal'], ''), ('random designs with two large loops around the plasma (`skeleton.py`)', ['ss_skel', 'ss_skel2', 'ss_skel3', 'ss_skel7', 'ss_skel9', 'ss_skel10'], ''), ('random designs, wider mixture: one to three large loops, rings, coils with two turns', ['ss_skel4', 'ss_skel5', 'ss_skel6', 'ss_calAB'], ''), ('changed copies of known minima (`semi_hop.py`)', ['ss_hop'], '')]; T = []
    for name, pat, _ in kinds:
        n = k = m = 0; fs = [f for f in sorted(glob.glob(W + 'runs/ss_*/log.jsonl')) if any(os.path.basename(os.path.dirname(f)) == q or q == 'ss_hop' and os.path.basename(os.path.dirname(f)).startswith(q) for q in pat)]
        for f in fs:
            a = [json.loads(l) for l in open(f) if l.strip()]; seg = [a[i] for i in range(len(a)) if i + 1 == len(a) or a[i + 1]['t'] < a[i]['t']]; cal = os.path.basename(os.path.dirname(f)).startswith('ss_cal'); n += sum(q['done'] for q in seg); k += sum(q['died'].get('k', 0) for q in seg); m += 0 if cal else sum(q['passed'] for q in seg)
        T.append((name, n, k, m))
    X, P, O, N = [], [], [], 0
    for f in [W + 'runs/th_calib/semi1.npz'] + sorted(glob.glob(W + 'runs/sm_*/semi.npz')):
        q = np.load(f); w = q['why'] if 'why' in q.files else np.full(len(q['phi']), 3); i = (w > 0) & (q['phi'] < -22.3) & (q['viol'] < 3e-3); X.append(q['x'][i]); P.append(q['phi'][i]); O += ['/sm_k' in f] * int(i.sum()); N += len(w)
    X, P, O = np.concatenate(X), np.concatenate(P), np.array(O); D = gen.desc(X); R = []
    for i in np.argsort(P):
        j = [r for r in R if abs(P[i] - P[r[0]]) < 0.03 and gen.ddist(D[i], D[r[0]][None]).min() < 0.06]
        if j: j[0].append(i)
        else: R.append([i])
    sub = gen.desc(X[[np.argmin(P)]]); same = lambda r: gen.ddist(D[r[0]], sub).min() <= 0.07; oth = [r for r in R if not same(r)]; import gather; lab = gather.label(X[[r[0] for r in oth]]); K = {}
    for r, a in zip(oth, lab): K.setdefault(a, []).append((float(P[r[0]]), len(r)))
    nm = {'1,1': ('large loop around plasma and axis', 'large loops around plasma and axis'), '1,2': ('loop with two turns around the axis', 'loops with two turns around the axis'), '1,0': ('coil around the plasma only', 'coils around the plasma only'), '0,1': ('ring around the axis', 'rings around the axis'), '0,0': ('small loop', 'small loops')}
    def kind(a): c = collections.Counter(a.split()); return ', '.join('%d %s' % (c[q], nm[q][c[q] > 1]) for q in nm if c[q])
    t = 'Search for further minima of this landscape. The exploration engine judges new designs here (20 iterations at a time, a falling limit at every age), the survivors are followed with the batched SQP engine (%s descents in all, `code/semi_stream.py`, `code/hop_loop.sh`, `code/semi_deep.py`); besides, %s designs of all archives were screened and one evolution run was made (`code/semi_screen.py`, `code/evo14.py`).\n\n| Start designs | Number | Arrived in a known minimum during the scan | Passed all limits (the different ones of them were followed) |\n|---|---|---|---|\n' % ('{:,}'.format(N), '{:,}'.format(36184 + 41870))
    t += '\n'.join('| %s | %s | %s | %s |' % (a, '{:,}'.format(n), '{:,}'.format(k) if k else '-', '{:,}'.format(m)) for a, n, k, m in T)
    hit = lambda c: (sum(1 for r in R if P[r[0]] < c), sum(1 for r in R if P[r[0]] < c and O[r].any()), sum(int(O[r].sum()) for r in R if P[r[0]] < c), sum(1 for r in R if P[r[0]] < c and O[r].sum() == 1))
    a, b, h, o1 = hit(-22.5); t += '\n\nBelow 1.69e-10 %d different minima are known; the scans reached %d of them, %d times in all, %d of them only once. The lowest minimum for every combination of coil types, without the basin of the submitted design (minima within a descriptor distance of 0.07 of its lowest one):\n\n| Coils | Minima below 2.1e-10 | Lowest J, limit between small coils only |\n|---|---|---|\n' % (a, b, h, o1)
    t += '\n'.join('| %s | %d | %s |' % (kind(a), len(v), e(min(v)[0])) for a, v in sorted(K.items(), key=lambda q: min(q[1])))
    lo = [float(P[r[0]]) for r in oth]; OTHER['semi'] = min(lo); t += '\n\n%s' % ('None of them is below 1.186e-10, the value of the submitted design, so none of these basins can hold a better design.' if min(lo) > BEST else '%d of them lie below 1.186e-10.' % sum(v < BEST for v in lo))
    c = json.load(open(W + 'analysis/recapture.json')) if os.path.exists(W + 'analysis/recapture.json') else None
    if c:
        u, v = c['-22.5'], c['-22.3']; t += '\n\nFor designs with two large and two small loops the three ways of searching can be compared (`code/recapture.py`): below 1.69e-10 %d minima are known; %d were reached from the evolution runs and archives, %d from random designs (all %d of them known from the first), %d from changed copies (%d of them known). Below 2.07e-10 the numbers are %d; %d; %d (%d); %d (%d). The random designs are the only independent sample: every minimum they reached was known before. A capture-recapture estimate from the archives and the changed copies gives %.0f and %.0f minima in all; since the copies start from known minima, these are lower estimates. So the minima that are easy to reach are known; some with small basins may be missing.' % (u['known'], u['A'], u['B'], u['both'], u['hops'], u['hops_and_A'], v['known'], v['A'], v['B'], v['both'], v['hops'], v['hops_and_A'], u['estimate_A_hops'], v['estimate_A_hops'])
    return t


def low_():
    """closings of all different minima below the best known value (runs/th_calib/semi_low.npz) and of the lowest minima with rings (semi_ring.npz)"""
    a, t = np.load(W + 'runs/th_calib/semi_close_low.npz'), []; ok = a['viol'] < 3e-3; n = len(np.load(W + 'runs/th_calib/semi_low.npz')['phi']); b = np.array([a['phi'][ok & (a['fam'] == k)].min() for k in range(n)]); lim = np.sort(b)
    xl = np.load(W + 'runs/th_calib/semi_low.npz'); Dl = gen.desc(xl['x']); gl = []
    for i in np.argsort(xl['phi']):                                            # groups with the criterion of scans_(): distance 0.06, log J within 0.03
        if not any(abs(xl['phi'][i] - xl['phi'][j]) < 0.03 and gen.ddist(Dl[i], Dl[j][None]).min() < 0.06 for j in gl): gl.append(i)
    t.append('Below 1.186e-10 %d variants of this minimum are known (%d groups by the wider criterion, distance 0.06, of the counts below), all within a descriptor distance of 0.07 of the lowest one. Each was closed with all 16 combinations of sides (`code/semi_low.py`, `code/semi_close.py`, %d closings, the six best of each continued to %s iterations). The best closings of %d of them end between %.4fe-10 and %.3fe-10 in the batched engine (the submitted design has 1.1859e-10 there), %d of them within 0.05 %% of the submitted design and %s below it; the last one ends at %.3fe-10.'
             % (n, len(gl), len(a['phi']), '{:,}'.format(int(a['its'].max())), int((b < -22.84).sum()), np.exp(lim[0]) * 1e10, np.exp(lim[b[np.argsort(b)] < -22.84].max()) * 1e10, int((b < BEST + 5e-4).sum()), 'none' if lim[0] > BEST - 1e-4 else '%d' % int((b < BEST - 1e-4).sum()), np.exp(lim[-1]) * 1e10))
    cm = np.load(W + 'runs/th_calib/close_more.npz'); import linktype; g = linktype.groups(W + 'runs/th_calib/semi_close_low.npz'); sb = json.load(open(W + 'submission/coils.json')); t0 = linktype.ltype(np.r_[np.array(sb['coils']).ravel(), np.array(sb['currents'])[1:]]); assert g[0][2] == t0 and all(len(u[3]) == n for u in g)
    t.append('Sorted by how the coils are linked (`code/linktype.py`), all closings below 2.07e-10 show %d different linking patterns, and every one of them was reached from all %d variants. Their lowest values: %s. The first is the pattern of the submitted design. The other eight combinations, those with crossing D on the other side, are poor local minima: %d of these closings continued for %s iterations without any threshold (`code/close_more.py`) stay at %.1fe-9 or more.' % (len(g), n, ', '.join('%.3fe-10' % (np.exp(u[0]) * 1e10) for u in g), len(cm['phi']), '{:,}'.format(50 * len(cm['tr'])), np.exp(float(cm['phi'].min())) * 1e9))
    v, nc = [], 0
    for s in ('', '1'):
        r, q = np.load(W + 'runs/th_calib/semi_close_ring%s.npz' % s), np.load(W + 'runs/th_calib/semi_ring%s.npz' % s); nc += len(r['phi']); v += [(float(q['phi'][k]), min([float(p) for p, f, u in zip(r['phi'], r['fam'], r['viol']) if f == k and u < 3e-3] + [9.0])) for k in range(len(q['phi']))]
    m = len(v); low = [x for x in v if x[1] < -22]; high = min(x[1] for x in v if x[1] >= -22)
    t.append('The low values of the designs with rings around the axis cannot be used. There the rings and the large loops pass through each other at 5 to 13 places (basin of the submitted design: 4), and this is expensive to undo: %d low minima with rings (%s to %s) were closed in %d ways (`runs/th_calib/semi_close_ring.npz`, `semi_close_ring1.npz`); %d of them end at %s or more at the full limits, %s. In the other kinds the crossings cost a factor of 1.05 to 1.4.'
             % (m, e(min(x[0] for x in v)), e(max(x[0] for x in v)), nc, m - len(low), e(high), 'one reaches %s' % e(low[0][1]) if low else 'none reaches less'))
    return '\n\n'.join(t)



o.append('**Limit on between the small coils only** (`code/semi.py`, `code/semi_minima.py`). Without any limit the small coils lie on top of each other, and opening this contact costs a factor of 2 in every family; the crossings of the giant coils cost much less. Therefore the 27 families were '
         'followed once more with the coil-coil limit acting between coils that link neither the plasma nor the machine axis (images included), all other pairs free: %d descents from all their ghost minima, the small coils moved apart to six sides. A design at the full limits always lies above a minimum of this landscape, '
         'so a family needs a value below 1.186e-10 here to compete. Minima found:\n\n| J, limit between small coils only | Families that lead there |\n|---|---|\n' % len(P) + '\n'.join('| %s | %s |' % (e(v), ', '.join(map(str, f))) for v, f, n in mins[:10])
         + '\n\nThese descents miss minima: some families have designs at the full limits (table above) that are better than their value here. Therefore the same was done from every design that ever converged at the full limits (`code/semi_pool.py`, `code/semi_deep.py`): %s end designs of all deep runs, %s different ones with J below 4.2e-10 followed. '
         'They end in %d minima; the lowest are\n\n| J, limit between small coils only | Designs that lead there | Best J of them at the full limits |\n|---|---|---|\n%s\n\nOnly the first is low enough to compete with the submitted design, and the submitted design lies in its basin. So does the best design with other coil types (one giant and one modular coil, 1.33e-10): when coils may pass through each other, the number of their turns around the machine axis can change.' % closed_())
c = np.load(W + 'runs/th_calib/semi_close1.npz'); best = {}
for i in range(len(c['phi'])):
    if c['viol'][i] > 3e-3 or c['phi'][i] > 0: continue
    x = X[c['semi'][i]]; C = x[:396].reshape(4, 3, 33); cur = np.r_[1.0, x[396:]]; big = np.abs(fineclass.windings_fast(x[None])[0]).sum(1) > 0; r = sorted(np.where(big)[0], key=lambda j: -abs(cur[j])); nm = {r[0]: 1, r[1]: 2}; ks = gr.crossings(C)[0]; s = [int(a) for a in str(c['flips'][i]).strip('(),').replace(',', ' ').split()]
    def name(k):
        a, b = sorted((nm.get(k['i'], 9), nm.get(k['j'], 9))); return {(1, 1): 'D', (2, 2): 'A'}.get((a, b)) or ('B' if k is next(q for q in ks if {nm.get(q['i'], 9), nm.get(q['j'], 9)} == {1, 2}) else 'C')
    t = ''.join(sorted(name(ks[a]) for a in s)); best[t] = min(best.get(t, (9, 0)), (float(c['phi'][i]), int(c['its'][i])))
q = sorted(best.items(), key=lambda a: a[1]); q = [(t, v) for t, v in q if v[1] > 300]; rest = [v[0] for t, v in best.items() if v[1] <= 300]
o.append('Its four crossings closed slowly with all 16 combinations of sides (`code/semi_close.py`, %d closings; A: coil 2 with its own image, B and C: the closer and the wider one of the two crossings of coil 1 with coil 2 or its image, D: coil 1 with its own image):\n\n| Crossings led past on the other side | J at the full limits |\n|---|---|\n' % len(c['phi'])
         + '\n'.join('| %s | %s |' % (' + '.join(t) or 'none', '%.3fe-10' % (np.exp(v[0]) * 1e10)) for t, v in q) + ('\n| the other %d (D among them) | %s or more |' % (len(rest), '%.1fe-9' % (np.exp(float(np.load(W + 'runs/th_calib/close_more.npz')['phi'].min())) * 1e9)) if rest else ''))
o.append(low_()); o.append(scans_()); o.append(tight_()); L = [l.strip() for l in open(W + 'logs/semi_rounds.txt')] if os.path.exists(W + 'logs/semi_rounds.txt') else []; json.dump(dict(families=fam, minima=mins, closings={t: v for t, v in best.items()}, rounds=L, lowest_of_other_arrangements=OTHER), open(W + 'analysis/semi.json', 'w'), indent=1)
open(W + 'docs/semi.md', 'w').write('\n\n'.join(o) + '\n'); print('\n\n'.join(o))
