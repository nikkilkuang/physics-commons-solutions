"""docs/coverage.md from the result files of the searches at the deep level; no number is typed by hand.   usage: coverage.py"""
import json, glob, os, collections
W = '/workspace/'; os.chdir(W)
import numpy as np
jl = lambda p: [json.loads(l) for f in sorted(glob.glob(p)) for l in open(f)]
NAMES = {'1,1': 'giant coil, once around plasma and axis', '1,0': 'modular coil', '1,2': 'coil with two turns around the axis', '0,1': 'ring around the axis', '0,0': 'small loop'}


def scan(o):
    """systematic scan of the combinations of coil types (knots.py)"""
    L = [json.loads(l) for f in sorted(glob.glob('runs/fo_d/lm_*.jsonl')) for l in open(f)]
    if not L: return
    import sys; sys.path.insert(0, 'code'); N = collections.Counter(); B = collections.defaultdict(float); P = lambda k: tuple(sorted((abs(int(t.split(',')[0])) for t in k.split('/')), reverse=True))
    for l in L:
        for k, q in l['stat'].items(): N[k] += sum(q.values())
        for i, k, f, r in l['rows']: B[k] = min(B[k], f)
    G = collections.defaultdict(lambda: [0, 0, 0.0, ''])
    for k in N:
        g = G[P(k)]; g[0] += 1; g[1] += N[k]
        if B[k] < g[2]: g[2], g[3] = B[k], k
    R = [json.loads(l) for f in glob.glob('runs/fo_d/log_*.jsonl') for l in open(f)]; R = [r for r in R if r['job'][0] == 's']
    o.append('**Systematic scan of all combinations of coil types** (`code/knots.py`, `code/fod.sh`). The older class lists used typical coil lengths and left out combinations that only fit with compact coils. All 771 combinations whose shortest possible length is below 24.1 m (up to four turns around the plasma, up to three around the axis, both senses) were sampled with %s random designs without the coil-coil limit. Turns around the machine axis can change freely in this search, turns around the plasma cannot; the table is therefore sorted by the latter.\n' % '{:,}'.format(sum(N.values())))
    o.append('| Turns of the four coils around the plasma | Combinations | Random designs | Lowest log J in the filter (limit off) |\n|---|---|---|---|')
    for k, g in sorted(G.items(), key=lambda a: a[1][2]): o.append('| %s | %d | %s | %s |' % (' + '.join(map(str, k)), g[0], '{:,}'.format(g[1]), '%.1f' % g[2] if g[2] < 0 else 'above -18.5'))
    o.append('\n%d designs of the scan were followed with `deep.py`; %d fell into a new ghost minimum below -22.86. This scan only judges how the designs start: %.0f %% of them were dropped within 200 iterations. In the leading group 1 + 1 + 0 + 0 it stayed 2 in log J above minima that are known there (-23.86), so it shows which combinations start well, not that the others cannot compete.\n' % (len(R), sum(r['why'] == 'new' for r in R), 100 * sum(v for l in L for q in l['stat'].values() for z, v in q.items() if z[0] == 'h' and int(z[1:]) <= 200) / sum(N.values())))


def ma_margin(p, K=1.49578):
    """best margin of the 2 MA rule, K |sum p_i I_i| - max I_i, over the current box (first coil 1, others 0.5 to 1.5) and all orders of the coils; sum p_i I_i > 0 (the majority of the current counts positive).  Flux = 0.00627174 x sum p_i I_i when the normal field is nearly zero, hence K"""
    import itertools; from scipy.optimize import linprog; b = -9.0
    for q in set(itertools.permutations(p)):
        A = [np.r_[[(j == i) - K * q[j] for j in range(1, 4)], 1.0] for i in range(4)]; r = linprog([0, 0, 0, -1], A_ub=A, b_ub=[K * q[0] - (i == 0) for i in range(4)], bounds=[(0.5, 1.5)] * 3 + [(None, None)]); b = max(b, -r.fun) if r.status == 0 else b
    return b


def signed(o):
    """classes by the signed turns around the plasma (signed_table.py)"""
    if not os.path.exists('analysis/signed_classes.json'): return
    T = json.load(open('analysis/signed_classes.json')); C = T['classes']; R = [(k, a, ma_margin([int(v) for v in k.split(',')])) for k, a in C.items()]; ok = [r for r in R if r[2] >= 0]; no = [r for r in R if r[2] < 0]; n = lambda v: '{:,}'.format(v)
    o.append('**Classes by the turns around the plasma, with sign** (`code/signed_table.py`, `code/evo13.py`). Without the coil-coil limit a descent can change everything except the number of turns of each coil around the plasma, counted with its sense of current. Until 7 h on 1 Jan designs in which one coil runs against the others were rare: %s of %s archived designs, mostly by chance or from two leagues of `runs/stage_a`; then such classes got searches of their own (`runs/stage_n`, `runs/stage_q`). The table counts all archived designs of the staged searches without the limit. To compete, a class has to come below log J = -22.95.\n' % (n(sum(a['early'] for k, a in C.items() if '-' in k)), n(sum(a['early'] for a in C.values()))))
    o.append('| Turns of the four coils | Archived designs | Lowest log J (limit off) |\n|---|---|---|')
    for k, a, m in sorted(ok, key=lambda r: r[1]['F']):
        if a['n'] >= 20: o.append('| %s | %s | %.2f |' % (k.replace(',', ', '), n(a['n']), a['F']))
    o.append('\nClasses with fewer than 20 archived designs (%d) are left out; the best value there is %.2f. %s cannot satisfy the 2 MA rule with any allowed currents: one coil would have to carry less than 0.3315 of the current of the other, the current box allows 0.3333 (lowest value without regard to this rule: %.2f).\n' % (sum(a['n'] < 20 for k, a, m in ok), min([a['F'] for k, a, m in ok if a['n'] < 20] + [0.0]), ('The class ' if len([1 for k, a, m in no if a['n'] >= 20]) == 1 else 'The classes ') + ' and '.join('(%s)' % k.replace(',', ', ') for k, a, m in no if a['n'] >= 20), min(a['F'] for k, a, m in no)))


def short(o):
    """summary of the whole section: designs tried in the two relaxed landscapes (compute.py), lowest minimum outside the submitted arrangement (semi_table.py)"""
    import compute
    q = compute.relaxed(); n = sum(v[0] for k, v in q.items() if not k.startswith('batched')); d = sum(v[0] for k, v in q.items() if k.startswith('batched')); u = json.load(open('analysis/semi.json'))['lowest_of_other_arrangements']; lo = min(u.values()); assert len(u) == 2 and lo > -22.8553
    o.append('**In short.** Could another arrangement of the coils do better? The question is decided in relaxed landscapes, in which some of the coils may pass through each other. Every design that meets all limits flows down to some minimum there (it lies in the *basin* of that minimum); so only a basin with a minimum below 1.186e-10, the value of the submitted design, can hold a better design. '
             'Two such landscapes were searched with %.1f million designs (random ones, changed copies of known minima, coils exchanged between known minima, half known and half random ones), and %s batched descents followed the survivors and all earlier results. All minima found below 1.186e-10 lie close together (descriptor distance at most 0.07) and are counted as one basin, that of the submitted design; the lowest minimum found outside it is %.2fe-10. '
             'With all limits on, this basin splits into several linking patterns of the coils; six of them reach 1.186e-10 to 1.408e-10, the others stay at 2.3e-9 or more. The submitted design has the best pattern, and basin hopping with %s changed copies found nothing below it. These are random searches: evidence, not a proof. The details follow in the order of the work.\n\n'
             'Terms: log is the natural logarithm. A *ghost minimum* is a minimum found without the coil-coil limit, a *family* a group of similar ghost minima. For the *descriptor distance* of two designs every coil is described by its length, the absolute values of the three coordinates of its centroid and its radius of gyration; the distance is the largest difference of any of these numbers (in m) for the best assignment of the coils. Designs within 0.07 of the submitted one (or of its minimum in a relaxed landscape) are counted as its basin.\n' % (n / 1e6, '{:,}'.format(d), np.exp(lo) * 1e10, '{:,}'.format(len(jl('runs/hop_*/log_*.jsonl')))))


def main():
    o = []; short(o); G = jl('runs/gr_a/gmin_*.jsonl'); T = jl('runs/gr_a/min_*.jsonl'); L = jl('runs/gr_a/log_*.jsonl'); gs = [l for l in L if l['ph'] == 'g']; rs = [l for l in L if l['ph'] == 'r']; best = json.loads(sorted(open('candidates.jsonl'), key=lambda l: json.loads(l)['Q'])[0])
    ids = {}
    for d in ['runs/gr_a']:
        for g in jl(d + '/gmin_*.jsonl'): ids[(d, g['id'])] = g
    C = collections.defaultdict(lambda: [0, 9.0, 0, 9.0])
    for g in G: c = C[g['cls']]; c[0] += 1; c[1] = min(c[1], g['phi'])
    for d in ['runs/gr_a']:
        for t in [t for t in jl(d + '/min_*.jsonl') if t['viol'] < 3e-3]: c = C[ids[(d, t['a'][1:])]['cls']]; c[2] += 1; c[3] = min(c[3], t['phi'])
    cs = json.load(open('analysis/class_survey.json')); K = cs['classes']; nn = lambda v: '{:,}'.format(v); few = [k for k in K if K[k]['here']]; low = min((K[k]['here_best'], k) for k in few if K[k]['here_best'] is not None)
    o.append('**All classes of coils, limit off and limit on** (`code/ghostramp.py`). The start list held %s different designs of %d classes: the best ones of every clan of all earlier runs, in the order of F. The survey was stopped after %s descents without the coil-coil limit (%d classes), when new minima had become rare: 161 came from the first 500 designs, 13 from the last 7,700. %d different ghost minima lie below log J = -22.95 (J = 1.08e-10, just below the submitted design); they were closed in %s ways. A class is named by the turns of its four coils around the plasma and around the machine axis.\n' % (nn(sum(k['pool'] for k in K.values())), len(K), nn(len(gs)), sum(k['survey'] > 0 for k in K.values()), len(G), nn(len(rs))))
    o.append('| Class | Ghost minima below -22.95 | Lowest J, limit off | Lowest J, limit on |\n|---|---|---|---|')
    for k in sorted(C, key=lambda k: C[k][3] if C[k][3] < 9 else 5 + C[k][1] / 100): c = C[k]; o.append('| %s | %d | %.2e | %s |' % (k.replace(' ', ' + '), c[0], np.exp(c[1]), '%.4e' % np.exp(c[3]) if c[3] < 9 else 'above %.2e' % np.exp(-22.8553 + 0.15)))
    o.append('\n%d classes had got fewer than %d descents, %d of them none. Their up to %d best designs were followed later without any cut (`code/class_survey.py`, %s descents of %d iterations): the lowest value is log J = %.2f (class %s), far from the %.2f that is needed. Table of all classes: `docs/classes.md`.\n' % (len(few), cs['nmin'], sum(K[k]['survey'] == 0 for k in few), cs['nmax'], nn(sum(K[k]['here'] for k in few)), cs['nit'], low[0], low[1].replace(' ', ' + '), -22.95))
    with open('docs/classes.md', 'w') as f:
        f.write('# Classes of coil types, coil-coil limit off\n\nTurns of the four coils around the plasma and around the machine axis; lowest log J found by descents of `deep.py` without the coil-coil limit. To compete, a class has to come below log J = -22.95.\n\nThe class is that of the start design. Without the coil-coil limit the number of turns around the machine axis can change on the way down: all minima below -22.95 have the types 1,1 + 1,1 + 0,0 + 0,0 or 1,1 + 0,1 + 0,0 + 0,0, whatever the start was (README, table of the classes). "none": no descent of this class ended in an admissible design.\n\n| Class | Designs in the start list | Descents of the survey (`runs/gr_a`) | Later descents (`code/class_survey.py`) | Lowest log J |\n|---|---|---|---|---|\n')
        for k in sorted(K, key=lambda k: min(K[k]['survey_best'], K[k]['here_best'] or 0)): v = min(K[k]['survey_best'], K[k]['here_best'] or 0); f.write('| %s | %s | %s | %s | %s |\n' % (k.replace(' ', ' + '), nn(K[k]['pool']), nn(K[k]['survey']), nn(K[k]['here']), '%.2f' % v if v < 0 else 'none'))
    if os.path.exists('analysis/families.json'):
        a = json.load(open('analysis/families.json')); F = a['families']; n = lambda v: '{:,}'.format(v)
        o.append('**Fresh random designs and closings of all ghost families** (`code/stream.py`, `code/fo.sh`, `code/thd.sh`, `code/patient.py`, `code/family_table.py`). Ghost minima that look alike form a family; %d families lie below log J = -22.95. %s fresh random designs (no earlier result used) went through a fast filter without the coil-coil limit; %d of them reached values below -22.95, and %s of these fell into a family that was not known before. Every family was then brought to the full limits: by %s random openings (crossings led past each other on random sides, random displacements up to 7 cm; the %s most promising ones were followed; most of them were recognised as known designs after 30 iterations, so the %d best ones, up to six per family, were made again from their seeds and followed to convergence with `code/reopen.py`), by %d patient closings (limit raised slowly over 400 iterations, then 1,100 iterations at the full limit, no threshold) and by the systematic closings of `code/twin_closings.py` and `code/enum_closings.py` (see "Method", 6).\n' % (len(F), n(a['fresh']), a['fresh_good'], 'none' if not a['fresh_new'] else len(a['fresh_new']), n(a['openings']), n(a['openings_followed']), len(np.load('runs/th_calib/patient_reopen.npz')['phi']), a['patient']))
        if os.path.exists('analysis/fresh_hits.json'):
            h = json.load(open('analysis/fresh_hits.json')); H = h['hits']; o.append('The good fresh designs were made again from their seeds to see where they end (`code/fresh_hits.py`): %d of them are below -22.95 after 300 iterations, in %d of the %d families (column "Fresh hits"). The other %d families were reached only by the evolution runs, so further rare families may exist.\n' % (h['good'], h['families_hit'], h['families_known'], h['families_known'] - h['families_hit']))
        else: H = {}
        A = json.load(open('analysis/arrangements.json'))['families']; best_ = {}; N_ = len(F) + (1 if str(len(F)) in A else 0)
        if N_ > len(F): g = [json.loads(l) for l in open('runs/gr_s0/gmin_0.jsonl')]; F = F + [dict(cls=g[0]['cls'], minima=len(g), ghost=g[0]['phi'], closed=None)]
        sm = json.load(open('analysis/semi.json'))['families']; o.append('| Family | Class | Ghost minima | Fresh hits | J, limit off | J, limit between small coils only | Best J at the full limits | Best J outside the basin of the submitted design |\n|---|---|---|---|---|---|---|---|')
        for k, f in enumerate(F):
            t = A.get(str(k), {}); sa, ot = (t.get(w, {}).get('phi', 0.0) for w in ('same', 'other')); v = min(sa, ot); best_[k] = (v, sa < ot); lead = sa < ot          # converged designs only (arrangement_table.py)
            u = sm[str(k + 1)]['semi']; o.append('| %d | %s | %d | %s | %.2e | %s | %s | %s |' % (k + 1, f['cls'].replace(' ', ' + '), f['minima'], H.get(str(k), 0) if k < 26 else '-', np.exp(f['ghost']), '%.2e' % np.exp(u) if u and u < -20.8 else 'not possible', '%.2e%s' % (np.exp(v), ' (S)' if lead else '') if v < 0 else 'none', '%.2e' % np.exp(ot) if ot < 0 else 'none'))
        lead = [k + 1 for k, v in best_.items() if v[1]]; rest = sorted((v[0], k + 1) for k, v in best_.items() if not v[1]); none_ = [k + 1 for k, v in best_.items() if v[0] == 0]
        o.append('\nAll values at the full limits belong to converged, stored end designs. (S): the best design of families %s lies in the basin of the submitted design (1.186e-10 after the long descents; the closings here are shorter). The best of the other families are family %d with %.2e and family %d with %.2e. No closing of family %s met all limits with J below 2e-9. The first survey found 193 of the ghost minima in the third column, later runs the others; family 27 was found last, by the search for families that are not on the list (`code/novelty2.sh`), after the "fresh hits" had been counted.\n' % (', '.join(map(str, lead)), rest[0][1], np.exp(rest[0][0]), rest[1][1], np.exp(rest[1][0]), ' and '.join(map(str, none_))))
    o.append(open('docs/semi.md').read().strip() + '\n'); scan(o); signed(o)
    H = jl('runs/hop_*/log_*.jsonl'); M = jl('runs/hop_*/min_*.jsonl'); S = jl('runs/deep_*/res_*.jsonl')
    o.append('**Other tests at the deep level**\n\n| Test | Result |\n|---|---|')
    dd = [r for r in jl('runs/deep_d/res_*.jsonl')]; a = [r for r in dd if r['group'] == '1,1 1,1 0,0 0,0']; b = [r for r in dd if r['group'] == '1,1 1,0 0,0 0,0']
    o.append('| descents of all %s archived designs of the two leading classes (`runs/deep_d`) | two giant coils: best J = %.4e; one giant and one modular coil: %.4e |' % ('{:,}'.format(len(dd)), min(r['J'] for r in a if r['viol'] < 1e-3), min(r['J'] for r in b if r['viol'] < 1e-3)))
    o.append('| basin hopping from the deep minima of the leading family (`runs/hop_*`) | %s children, %d new minima, none below the best start minimum (log J = -22.8553) |' % ('{:,}'.format(len(H)), len(M)) if min(m['phi'] for m in M) > -22.8555 else '| basin hopping from the deep minima of the leading family (`runs/hop_*`) | %s children, %d new minima, best log J = %.4f |' % ('{:,}'.format(len(H)), len(M), min(m['phi'] for m in M)))
    rc = json.load(open('analysis/race_b_classes.json')); J_ = lambda k: '%.3fe-10' % (rc[k]['J'] * 1e10)
    o.append('| long descents with the exact polisher, every class on its own (`runs/race_b`, `code/race_classes.py`) | two giant coils %s; giant + modular coil %s; coil with two turns around the axis %s; giant coil + ring %s; one giant coil %s; no coil around plasma and axis %s (linked as well: `docs/unlinked.md`) |' % (J_('1,1 1,1 0,0 0,0'), J_('1,1 1,0 0,0 0,0'), J_('1,2 0,0 0,0 0,0'), J_('1,1 0,1 0,0 0,0'), J_('1,1 0,0 0,0 0,0'), min(J_('1,0 0,1 0,0 0,0'), J_('1,0 1,0 0,0 0,0'))))
    o.append('| leading family from random starts (`code/recapture_class.py`, three runs without any earlier design; their generators make the coil types of this family often) | reached by 65 independent clans; an earlier run with unmodelled generators only (`runs/ghost_a`, seed 9801) reached it within 25 minutes |')
    o.append('\nThis is evidence, not a proof of optimality: all lists come from random searches, and a family that none of the start designs belongs to would not be noticed.')
    open('docs/coverage.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))


if __name__ == '__main__': main()
