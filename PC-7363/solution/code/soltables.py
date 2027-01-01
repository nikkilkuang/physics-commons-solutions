"""The tables of solution.md, in the form printed there, from the raw runs. usage: soltables.py [runs directory] [output directory]
(writes one markdown file per table and prints them; the rows of the fitted maximizers in 5.3 and 6.1 come from surffit.py and csurffit.py, see Sec. 10)"""
import warnings; warnings.filterwarnings('ignore')
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import sys, json, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qfit import load, result, near
R = os.path.join(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '../runs'), ''); T = os.path.join(os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else 'soltables'), ''); os.makedirs(T, exist_ok=True); rows = lambda fn: [json.loads(l) for l in open(R+fn)] if os.path.exists(R+fn) else []
def pm(x, e, d): return "%.*f(%d)" % (d, x, max(1, round(e*10**d)))
def w(name, L): open(T+name+'.md', 'w').write("\n".join(L)+"\n"); print("==", name); print("\n".join(L))
# 5.1
lab = dict(flat="flat (no bias)", fopt="f^opt, published", f1="f_1 (A = 2.5)", f2="f_2 (A = 4.6)", fa4="fa4: at the fitted alpha_d-maximizer, 4 parameters", fS4="fS4: at the fitted Sigma_d-maximizer, 4 parameters", fS="fS: end of a Sigma_d-ascent, 91 free bins")
from qrun import weight
def Dkl(f): f = f/f.mean(); return float(np.mean(np.where(f > 0, f*np.log(np.maximum(f, 1e-300)), 0)))
g = load(R+'final200b.jsonl'); L = ["| weight | alpha_d | Sigma_d | Q_d | e_d | alpha_KS | S_tot | S_int |", "|---|---|---|---|---|---|---|---|"]
lab.update(h75="h_.75: diluted, 75% of the distances allowed", h85="h_.85: diluted, 85%", h90="h_.90: diluted, 90%"); g.update(load(R+'rough/final_h.jsonl'))
for n in lab:
    for k in g:
        if k[0] == n: m, er, ok, ns, N = result(g[k], 3); st = np.log(200)-m[0]*Dkl(weight(k[1].replace("../runs/", R), 200)); L.append("| %s | %s | %s | %.3f | %.4f | %.1f | %.3f | %.3f |" % (lab[n], pm(m[0], er[0], 3), pm(m[2], er[2], 4), m[1], m[3], g[k][0]['KS'], st, st-m[2]))
w('T51', L)
# 5.2
g = load(R+'contact_fine.jsonl'); A = sorted((float(k[1][2:]), k) for k in g); L = ["| A | alpha_d | Sigma_d | Q_d | alpha_KS |", "|---|---|---|---|---|"]
for a, k in A:
    if a in (1, 1.5, 2, 2.2, 2.35, 2.5, 2.65, 2.8, 3, 3.5, 4, 4.25, 4.5, 4.75, 5, 5.25, 6): m, er, ok, ns, N = result(g[k], 3); L.append("| %g | %s | %s | %.3f | %.1f |" % (a, pm(m[0], er[0], 3), pm(m[2], er[2], 4), m[1], g[k][0]['KS']))
w('T52', L)
# 5.4 bounds
from interval import load as loadB, maxima, thin, below, bound
B = loadB(R)      # all evaluated weights: ascents, other starts, path scans, local searches, weights with empty bins
def rowsat(p, a, l): return [r for r in B if r['p'] == p and abs(r['alpha']-a) < 1e-6 and len(r['B']) > l]
def M(p, a, l):
    S = rowsat(p, a, l)
    if not S or max(r['B'][l] for r in S) < -5: return None
    r = max(S, key=lambda r: r['B'][l]); f = np.array(r['f'][p//20:]) if 'f' in r else None; star = f is not None and float((f[1:] < .3*np.median(f)).sum()) > 0
    return r['B'][l], r['err'][l], any(q['l'] == l for q in S), star
mc = {}
for r in rows('Mcurve.jsonl'): mc[r['alpha']] = (r['Sigma'], r['dS'])
def cell(v, d=3): return "" if v is None else ("" if len(v) < 3 or v[2] else ">= ")+pm(v[0], v[1], d)+("*" if len(v) > 3 and v[3] else "")
AL = [a for a in sorted({r['alpha'] for r in B if r['p'] == 200 and 34 <= r['alpha'] <= 45.5}) if any(q['l'] >= 0 for q in rowsat(200, a, 0)+rowsat(200, a, 3))]
nasc = lambda p, a, l: sum(1 for r in rowsat(p, a, l) if r['l'] == l and not str(r.get('start', '')).startswith(('localmax', 'fullgrad')))          # number of ascents of B_l at this density (Newton steps and what starts from their results not counted)
L = ["| alpha | M_0 | M_1 | M_2 | M_3 | M_5 | M (fixed point) | ascents of B_0, B_1, B_2, B_3, B_5 |", "|---|---|---|---|---|---|---|---|"]
for a in AL:
    c = [cell(M(200, a, l)) for l in (0, 1, 2, 3, 5)]
    if sum(1 for x in c if x and not x.startswith(">=")) or a in mc: L.append("| %g | %s | %s | %s |" % (a, " | ".join(c), cell(mc.get(a)), ", ".join("%d" % nasc(200, a, l) for l in (0, 1, 2, 3, 5))))
w('TBOUND', L)
K = [r for r in rows('rough/mask.jsonl')+rows('rough/mask2.jsonl')+rows('rough/mask1all.jsonl') if r['p'] == 200 and r['kind'] in ('random', 'one')]; ks_ = sorted({len(r['empty']) for r in K}); ks_ = [k for k in ks_ if k <= 5]
L = ["| alpha | none | "+" | ".join("%d" % k for k in ks_)+" |", "|---|"+"---|"*(len(ks_)+1)]
for a in (34, 35, 36, 37.6, 38.9):
    z = [(r['B'][0], r['err'][0]) for r in rowsat(200, a, 0) if not r.get('empty') and r['l'] == 0]; c = [pm(*max(z), 3) if z else ""]
    for k in ks_: v = [(r['B0'], r['err']) for r in K if abs(r['alpha']-a) < 1e-6 and len(r['empty']) == k]; c.append(pm(*max(v), 3) if v else "")
    L.append("| %g | %s |" % (a, " | ".join(c)))
w('TMASK', L)
# 6.2 finer grids
PP = (400, 800, 1600, 3200); AA = sorted({r['alpha'] for r in B if r['p'] in PP and r.get('rough') and r['l'] == 0}); L = ["| p | "+" | ".join("M_0(%g)" % a for a in AA)+" |", "|---|"+"---|"*len(AA)]
for p in PP:
    G = maxima(B, p); L.append("| %d | %s |" % (p, " | ".join(pm(*G[a][0], 3)+" [%d]" % nasc(p, a, 0) if a in G and 0 in G[a] else "" for a in AA)))
w('TGRID0', L)
A3 = sorted({r['alpha'] for r in B if r['p'] in PP and r.get('rough') and r['l'] == 3}); L = ["| p | "+" | ".join("M_3(%g)" % a for a in A3)+" |", "|---|"+"---|"*len(A3)]
for p in PP:
    G = maxima(B, p); L.append("| %d | %s |" % (p, " | ".join(pm(*G[a][3], 3)+" [%d]" % nasc(p, a, 3) if a in G and 3 in G[a] else "" for a in A3)))
w('TGRID3', L)
H = {}
for fn in ("final_h", "final_hfine", "final_h70", "final_ang", "final_epsang", "final_mix"):
    if not os.path.exists(R+'rough/%s.jsonl' % fn): continue
    for k, v in load(R+'rough/%s.jsonl' % fn).items():
        if len({r['Q'] for r in v}) >= 5: m, er, ok, ns, N = result(v, 3); H[(k[2], k[0][:3])] = (m, er, v[0]['KS'], N)
json.dump({"%d %s" % k: [list(map(float, v[0])), list(map(float, v[1])), v[2], v[3]] for k, v in H.items()}, open(T+'h.json', 'w'))
CH = {200: ('h85', 'm85', '.85'), 400: ('h80', 'm80', '.80'), 800: ('h80', 'm80', '.80'), 1600: ('h80', 'm80', '.80'), 3200: ('h80', 'm80', '.80')}; up = lambda x: np.ceil(100*x-1e-9)/100
L1 = ["| p | every weight with alpha_d >= 37.5: Sigma_d <= (l = 0) | the same, l <= 3 | Sigma_d(h) | alpha_d(h) | Q_d(h) | alpha_KS(h) | margin, l = 0 | margin, l <= 3 | with contact peak: Sigma_d, alpha_d |", "|---|---|---|---|---|---|---|---|---|---|"]
row = dict(b=[], S=[], a=[], b3=[]); d3 = []
for p in (200,)+PP:
    G = maxima(B, p); ls3 = (1, 2, 3, 4, 5) if p == 200 else (0, 3); s0, e0, o0 = thin(G, p, 37.5, (0,)); s3, e3, o3 = thin(G, p, 37.5, ls3); s0 = 9 if s0 is None else s0; s3 = 9 if s3 is None else s3
    m, er, ks, N = H[(p, CH[p][0])]; hf = H[(p, CH[p][1])][0]
    L1.append("| %d | %.2f | %.2f | %.3f(5) | %.2f(2) | %.2f | %.0f | %.2f | %.2f | %.3f(10), %.2f(2) |" % (p, up(s0), up(s3), m[2], m[0], m[1], ks, m[2]-up(s0), m[2]-up(s3), hf[2], hf[0]))
    row['b'].append("%.2f" % up(s0)); row['b3'].append("%.2f" % up(s3)); row['S'].append("%.3f(5)" % m[2]); row['a'].append("%.2f(2)" % m[0]); v3 = [(r['B'][3], r['err'][3]) for r in rowsat(p, 37.6, 3)] or [(r['B'][3], r['err'][3]) for r in rowsat(p, 37.7, 3)]; d3.append((p, max(v3), m[2]-max(v3)[0]))
    print(p, "l=0 chain", [(round(x[0], 2), round(x[1], 2), round(float(x[2]), 3), x[3]) for x in o0]); print(p, "l<=3 chain", [(round(x[0], 2), round(x[1], 2), round(float(x[2]), 3), x[3]) for x in o3])
print("largest B_3 at 37.6 (37.7 for p=200) and Sigma_d(h) minus it", d3); nz = lambda x, d=2: ("%.*f" % (d, x)).lstrip("0"); wt = lambda name, t: (open(T+name+'.md', 'w').write(t+"\n"), print("==", name, t))
ls = lambda R0: ', '.join(x.lstrip('0') for x in R0); wt('S0LIST', ls(row['b'])); wt('S3LIST', ls(row['b3'])); wt('DIFF3', ", ".join(nz(x[2]) for x in d3)); mg = [[float(x) for x in l.split("|")[8:10]] for l in L1[2:]]; wt('MARGL0', "between %s and %s for p <= 1600 and %s at p = 3200" % (nz(min(m[0] for m in mg[:4])), nz(max(m[0] for m in mg[:4])), nz(mg[4][0]))); wt('MARGL3', "between %s and %s" % (nz(min(m[1] for m in mg[1:])), nz(max(m[1] for m in mg[1:]))))
EP = {(k[2], k[0]): result(v, 3)[0] for k, v in load(R+'rough/final_eps.jsonl').items()} if os.path.exists(R+'rough/final_eps.jsonl') else {}
PE = [EP[(p, 'e001')] for p in (200,)+PP]; bb = [[float(x) for x in l.split("|")[2:4]] for l in L1[2:]]
w('TEPS', ["| p | 200 | 400 | 800 | 1600 | 3200 |", "|---|---|---|---|---|---|", "| alpha_d | "+" | ".join("%.2f(2)" % m[0] for m in PE)+" |", "| Sigma_d | "+" | ".join("%.3f(5)" % m[2] for m in PE)+" |",
           "| margin above the bound with B_3 | "+" | ".join("%.2f" % (m[2]-b[1]) for m, b in zip(PE, bb))+" |", "| margin above the bound from B_0 alone | "+" | ".join("%.2f" % (m[2]-b[0]) for m, b in zip(PE, bb))+" |"]); wt('MARGEPS', "between %s and %s" % (nz(min(m[2]-b[1] for m, b in zip(PE, bb))), nz(max(m[2]-b[1] for m, b in zip(PE, bb))))); wt('EPSLIST', ls("%.3f" % m[2] for m in PE)); wt('EPSALIST', ", ".join("%.1f" % m[0] for m in PE))
from interval import common, searched, ascents; dn = lambda x: np.floor(100*x+1e-9)/100; SH = [H[(p, CH[p][0])][0][2]-.01 for p in (200,)+PP]          # Sigma_d(h) minus two errors
for nm, ls_, SS in (('ROOM0', (0,), SH), ('ROOM3', tuple(range(8)), SH), ('ROOM3E', tuple(range(8)), [m[2]-.01 for m in PE])): wt(nm, ", ".join(nz(dn(common(maxima(B, p), p, S, 37.5, ls_)[0])) for p, S in zip((200,)+PP, SS)))
wt('ROOM3F', open(T+'ROOM3.md').read().strip().split(', ', 1)[1]); wt('ROOM3EF', open(T+'ROOM3E.md').read().strip().split(', ', 1)[1]); wt('MLIST3', ', '.join(nz(m[1]) for m in mg)); HD = []
for p in PP: r = max(rowsat(p, 37.6, 3), key=lambda r: r['B'][3]); h_ = np.array(r['f']); f_ = np.r_[h_, h_[1:-1][::-1]] if len(h_) == p//2+1 else h_; HD.append(100*np.log(p/(p-2*(p//20)+1))/Dkl(f_))
wt('HARD', '%.0f, %.0f, %.0f, %.0f' % tuple(HD)); wt('SIX', ", ".join(nz(up(thin(searched(maxima(B, p), ascents(R, B, p), 6), p, 37.5, tuple(range(8)))[0])) for p in (200,)+PP)); wt('SALL400', nz(up(thin(maxima(B, 400), 400, 37.5, (0, 3))[0]))); u4 = float(np.ceil(1000*thin(maxima(B, 400), 400, 37.5, (0, 3))[0]-1e-9)/1000); wt('SALL400U', nz(u4, 3)); wt('SALL400D', nz(.420-u4, 3)); wt('ENDS', ", ".join("%g" % thin(maxima(B, p), p, 37.5, tuple(range(8)))[1] for p in (200,)+PP))
from kscan import table; KG = table(R); L = ["| p | alpha | largest B_3 with k empty pairs, as k: value (N: improved with Newton steps, and with the full derivative for the best k) |", "|---|---|---|"]
for p in PP:
    for a in (37.6, 40.0): g = KG[(p, a)]; L.append("| %d | %g | %s |" % (p, a, ", ".join("%d: %s%s" % (k, nz(max(g[k])[0], 3) if max(g[k])[0] >= 0 else "-"+nz(-max(g[k])[0], 3), " N" if max(g[k])[2] else "") for k in sorted(g))))
w('TKSCAN', L)
P3 = (800, 1600, 3200)
import re          # Newton steps (localmax.py): best end point of the ascents (evaluated again at step 0) and largest value reached, from the logs
NL = {(400, 37.6): ['3_400', '6_400_37.6'], (800, 37.6): ['3_800', '5_800_k18', '6_800_37.6'], (1600, 37.6): ['3_1600', '6_1600_37.6'], (3200, 37.6): ['3_3200', '6_3200_37.6']}; NW = {}; AN = (37.6, 38.0, 38.5, 40.0, 42.0, 43.0, 44.0, 46.0, 48.0)
for p in PP:
    NL[(p, 40.0)] = ['5_%d' % p, '6_%d_40' % p]
    for a in AN:
        if a not in (37.6, 40.0): NL[(p, a)] = ['6_%d_%g' % (p, a)]
ST = {}
for r in rows('rough/ub3loc.jsonl'):
    if len(r['B']) > 3: ST.setdefault((r['p'], r['alpha']), []).append(r['B'][3])
def fine(q, x): y = min(ST.get(q, [9.]), key=lambda y: abs(y-x)); return y if abs(y-x) < 6e-5 else x          # the stored value that belongs to a value in a log (rounded there to four digits)
for q, fs in NL.items():
    v = [float(x) for f in fs if os.path.exists(R+'rough/localmax%s.log' % f) for x in re.findall(r'step \d+: B_3 = (-?[\d.]+)', open(R+'rough/localmax%s.log' % f).read())]
    s0 = [float(re.findall(r'step 0: B_3 = (-?[\d.]+)', open(R+'rough/localmax%s.log' % f).read())[0]) for f in fs if os.path.exists(R+'rough/localmax%s.log' % f) and (f[0] != '6' or q[1] not in (37.6, 40.0))]          # at 37.6 and 40 the runs 6_ start from the result of earlier Newton steps
    if s0: NW[q] = (fine(q, max(s0)), fine(q, max(v)))
FW = {}          # then: ascents with the full derivative over all occupied bins (ubfull.py): start (evaluated again) and largest value reached
for p in PP:
    for a in AN:
        v = [[float(x) for x in re.findall(r'step \d+: B_3 = (-?[\d.]+)', open(R+'rough/'+fn).read())] for fn in ('full_a_%d_%g.log' % (p, a), 'full_%d_%g.log' % (p, a), 'full_c_%d_%g.log' % (p, a)) if os.path.exists(R+'rough/'+fn)]; v = [x for x in v if len(x) > 1]
        if v: FW[(p, a)] = (fine((p, a), v[0][0]), fine((p, a), max(max(x) for x in v)))
sg = lambda x: ("-" if x < 0 else "")+nz(abs(x), 3); L = ["| p | "+" | ".join("%g" % a for a in AN)+" |", "|---|"+"---|"*len(AN)]
for p in PP: L.append("| %d | %s |" % (p, " | ".join(" -> ".join([sg(x) for x in NW[(p, a)]]+([sg(FW[(p, a)][1])] if (p, a) in FW else [])) if (p, a) in NW else "" for a in AN)))
w('TNEWT', L); wt('NEWTMAX', nz(np.ceil(1000*max(b-a for a, b in NW.values())-1e-9)/1000, 3))
FC = {}          # second pass of these ascents, with the extrapolation of fullgrad.combine: start (evaluated again) and largest value reached
for p in PP:
    for a in AN:
        fn = R+'rough/full_c_%d_%g.log' % (p, a); v = [float(x) for x in re.findall(r'step \d+: B_3 = (-?[\d.]+)', open(fn).read())] if os.path.exists(fn) else []
        if len(v) > 1: FC[(p, a)] = (v[0], max(v))
if FC: print("second pass, rise per entry:", {q: (a, b, round(b-a, 4)) for q, (a, b) in FC.items()})
if all((p, 40.) in FC for p in P3):          # what the second pass at alpha = 40 found
    vs = {p: [float(x) for x in re.findall(r'step \d+: B_3 = (-?[\d.]+)', open(R+'rough/full_c_%d_40.log' % p).read())] for p in P3}; e_ = float(re.findall(r'step 0: B_3 = [\d.]+\(([\d.]+)\)', open(R+'rough/full_c_800_40.log').read())[0]); n4 = lambda x: nz(x, 4); t_ = [float(x) for x in re.findall(r'-> t = ([\d.]+)', open(R+'rough/full_c_3200_40.log').read())]; assert t_[0] > 0 and not any(t_[1:]); z = vs[3200][1:]
    lg = max(tuple(map(float, re.findall(r'gain (-?[\d.]+)\(([\d.]+)\)', open(R+'rough/full_%d_%g.log' % q).read())[-1])) for q in FW if q[1] != 40. and os.path.exists(R+'rough/full_%d_%g.log' % q))
    wt('SECPASS', "In the second pass at alpha = 40 (full_c_P_40.log) five steps from the end points of the first pass left B_3 between %s and %s at p = 800 and between %s and %s at p = 1600, with an error of %s for every value. At p = 3200 the pass started again from the weight after the Newton steps: one step raised B_3 from %s to %s(1) (mean of %d evaluations; the first pass had ended at %s), and no further step gave a gain. So to an accuracy of about .001 the weights at alpha = 40 are stationary with respect to the values of the occupied bins. At the other densities the first pass ended in the same way: the last line search along the derivative, as computed there, gave at most %s(%d) (logs full_P_ALPHA.log)." % (n4(min(vs[800])), n4(max(vs[800])), n4(min(vs[1600])), n4(max(vs[1600])), n4(e_), n4(vs[3200][0]), nz(np.mean(z), 3), len(z), nz(max(float(x) for fn in ('full_a_3200_40.log', 'full_3200_40.log') for x in re.findall(r'step \d+: B_3 = (-?[\d.]+)', open(R+'rough/'+fn).read())), 3), nz(lg[0], 4), round(1e4*lg[1])))
if FW: qm = max(FW, key=lambda q: FW[q][1]-FW[q][0]); wt('FULLWHERE', "%s -> %s at p = %d, alpha = %g" % (*[("-" if x < 0 else "")+nz(abs(x), 4) for x in FW[qm]], *qm))
if FW: wt('FULLMAX', nz(np.ceil(1000*max(b-a for a, b in FW.values())-1e-9)/1000, 3)); wt('TOTMAX', nz(np.ceil(1000*max(max(FW.get(q, (0, -9))[1], NW[q][1])-NW[q][0] for q in NW)-1e-9)/1000, 3)); print("ascents with the full derivative, rise per entry:", {q: round(b-a, 4) for q, (a, b) in FW.items()})
fd, fs = R+'rough/full_dirs_800.log', R+'rough/full_small.log'          # tests of the full derivative (fullgrad.py, fullgrad_small.py)
def dirtest(p):          # correlation and slope in random directions, for every step s in the log: {s: (correlation, slope, largest correlation that the noise allows, correlation of the explicit part alone)}
    fn = R+'rough/full_dirs_%d.log' % p; out = {}
    for t in (open(fn).read().split('finite differences s=')[1:] if os.path.exists(fn) else []):
        ms, nv = [float(x) for x in re.findall(r'odd part ([\d.e+-]+), noise of it ([\d.e+-]+)', t)[0]]; q = [(float(a), float(b)) for a, b in re.findall(r'correlation (-?[\d.]+), slope of measured on predicted (-?[\d.]+)', t)]; out[float(t.split(':')[0])] = (q[-1][0], q[-1][1], max(0, 1-nv/ms)**.5, q[0][0], ms-nv)
    return out
fe = R+'rough/full_eps_1600.log'          # growth of the implicit responses with the replacement fraction eps (fullgrad_eps.py)
if os.path.exists(fe):
    q = {int(k): float(c) for k, c in re.findall(r'along part 1, k = (\d): .*?exp\((-?[\d.]+) eps\)', open(fe).read())}
    if len(q) == 3: wt('EPSTXT', "for k = 1, 2, 3 like exp(%s eps), exp(%s eps), exp(%s eps) along the first implicit part (p = 1600, alpha = 40, eps = .25, .35, .5, .7; fullgrad_eps.py, full_eps_1600.log)" % tuple(nz(q[k], 1) for k in (1, 2, 3)))
DT = {p: dirtest(p) for p in P3}; sg2 = lambda x: ("-" if x < 0 else "")+nz(abs(x), 2)
if all(DT.values()) and os.path.exists(fs):
    q = DT[800][0.]; q16 = DT[1600].get(0.); f4 = lambda x: (sg2(x[0]), sg2(x[2]), sg2(x[1]))
    t = "Tests of the population code (alpha = 40, l = 3, weights before the second stage of 6.2). (i) In 56 random directions (independent random signs on all occupied bins except those next to contact; rough3.py, full_dirs_P.log), with finite differences extrapolated to step zero from two steps: at p = 800 the correlation between formula and measurement is %s, where the noise of the measurement allows at most %s, and the slope of measured against predicted values is %s (correlation with the explicit part alone: %s)" % (*f4(q), sg2(q[3]))
    if q16: wt('CORR16', sg2(q16[0])); wt('SLOPE16', sg2(q16[1])); wt('CMAX16', sg2(q16[2]))
    if q16: t += "; at p = 1600 they are %s (at most %s) and %s (%s)" % (*f4(q16), sg2(q16[3]))
    t += ". (With a single step of .05 this test fails on the finer grids, correlation %s at p = 1600 and %s at p = 3200, because there the term of third order in the step is larger than the derivative, see 6.2.)" % (sg2(DT[1600][.05][0]), sg2(DT[3200][.05][0]))
    m = re.findall(r'alpha=12 l=3: explicit part (-?[\d.]+)\([\d.]+\), with k <= 1..l: (.*?) ; measured (-?[\d.]+)\(([\d.]+)\)', open(fs).read())[0]; k_ = re.findall(r'(-?[\d.]+)\(([\d.]+)\)', m[1]); er = lambda x: "(%d)" % max(1, round(1000*float(x)))
    TP = {p: re.findall(r'along part (\d).*?((?:-?[\d.]+\([\d.]+\) )+); measured .*?s->0 (-?[\d.]+)\(([\d.]+)\)', open(R+'rough/full_test_%d.log' % p).read()) if os.path.exists(R+'rough/full_test_%d.log' % p) else [] for p in P3}
    if all(len(v) == 5 for v in TP.values()):
        c2 = lambda x, e: ("-" if x < 0 else "")+nz(abs(x), 2)+"(%d)" % max(1, round(100*e)); L = ["| direction | "+" | ".join("p = %d: predicted, measured" % p for p in P3)+" |", "|---|---|---|---|"]; chi = []
        for i, nm in enumerate(("explicit part", "term k = 1", "term k = 2", "term k = 3", "sum")):
            c = []
            for p in P3: a, b = re.findall(r'(-?[\d.]+)\(([\d.]+)\)', TP[p][i][1])[-1]; a, b, x, y = float(a), float(b), float(TP[p][i][2]), float(TP[p][i][3]); c.append("%s, %s" % (c2(a, b), c2(x, y))); chi.append((a-x)/np.hypot(b, y))
            L.append("| %s | %s |" % (nm, " | ".join(c)))
        w('TFULL', L); print("deviations in units of the error:", [round(float(x), 1) for x in chi]); t += " (ii) Along the parts of the derivative themselves, normalized to sum_a n f_a v_a^2 = 1, with the direction v taken from other samples than the prediction (ubfull.py test, full_test_P.log; finite differences with steps .02 and .04, extrapolated to zero):\n\n"+"\n".join(L)+"\n\n(iii)"
    else: t += " (ii)"
    t += " In small models with p = 20 states, where all terms matter (fullgrad_small.py, full_small.log): for alpha = 12, l = 3 and a random weight and direction the explicit part is %s, the sums up to k = 1, 2, 3 are %s, %s, %s, and finite differences give %s." % (sg(float(m[0])), sg(float(k_[0][0])), sg(float(k_[1][0])), sg(float(k_[2][0]))+er(k_[2][1]), sg(float(m[2]))+er(m[3])); wt('FULLTEST', t)
F2 = {}          # the same at p = 200
for fn in sorted(os.listdir(R+'rough')):
    m = re.fullmatch(r'full_200_([\d.]+)_l(\d).log', fn)
    if m: v, w_ = [[float(x) for x in re.findall(r'step \d+: B_\d = (-?[\d.]+)', open(R+'rough/'+q).read())] if os.path.exists(R+'rough/'+q) else [] for q in (fn, fn.replace('full_', 'full_c_'))]; F2[(float(m[1]), int(m[2]))] = (v[0], max(v+w_)) if len(v) > 1 else (0, 0)          # first pass, second pass (full_c_)
if F2: wt('FULL200', nz(np.ceil(1000*max(b-a for a, b in F2.values())-1e-9)/1000, 3)); wt('FULL200N', ", ".join("l = %d at alpha = %s" % (l, ls("%g" % a for a, k in sorted(F2) if k == l)) for l in sorted({k for a, k in F2}))); print("p = 200, full derivative:", F2)
RG = rows('rough/rough3.jsonl'); rg = lambda p, st, kind: ([r for r in RG if r['p'] == p and r['alpha'] == 40. and abs(r['s']-st) < 1e-9 and r['start'].startswith(kind)] or [None])[-1]          # estimate of the remaining gain from random directions (rough3.py)
def zero(p, kind):          # from two steps, direction by direction, term of third order (fourth order for tr H) removed: sum_a g_a^2 with its error, |tr H|, number of pairs; from random signs (rough3.py) without the derivative
    q = sorted([x for x in (rg(p, s_, kind) for s_ in (.025, .05, .1)) if x and 'odd' in x], key=lambda r: r['s'])[:2]
    if len(q) < 2 or q[0]['start'] != q[1]['start']: return None
    w = (q[1]['s']/q[0]['s'])**2; vn = lambda r: np.mean(np.array(r['odd'])**2)-r['g2']; o = ((w*np.array(q[0]['odd'])-np.array(q[1]['odd']))/(w-1))**2; return o.mean()-(w**2*vn(q[0])+vn(q[1]))/(w-1)**2, o.std(ddof=1)/len(o)**.5, (w*q[0]['trH']-q[1]['trH'])/(w-1), q[0]['n'], q[0]['s'], q[1]['s']          # vn: noise of the measurement in odd^2
def dtot(fn): m = re.findall(r'total (-?[\d.e+-]+), noise of the mean ([\d.e+-]+)', open(R+'rough/'+fn).read()) if os.path.exists(R+'rough/'+fn) else []; return (float(m[0][0]), float(m[0][1])) if m else None          # the same sum from the derivative (fullgrad.py): value (noise removed), noise of the mean
D0, D1 = {p: dtot('full_dirs_%d.log' % p) for p in P3}, {p: dtot('full_dirs_end_%d.log' % p) for p in P3}
if all(D0.values()) and all(D1.values()) and all(zero(p, k) for p in (800, 1600) for k in ('localmax', 'fullgrad')) and all(rg(p, .05, k) for p in P3 for k in ('localmax', 'fullgrad')):
    e4 = lambda x, e=None: "%.1f" % (1e4*x)+("" if e is None else "(%.1f)" % (1e4*e)); L = ["| alpha = 40 | p = 800 | p = 1600 | p = 3200 |", "|---|---|---|---|"]; GG = {}
    for kind, nm, D in (('localmax', 'after the Newton steps', D0), ('fullgrad', 'after the second stage', D1)):
        for s_ in ((.1, .05) if kind == 'localmax' else (.05,)): L.append("| %s: 10^4 sum_a g_a^2 from random signs, step %s | " % (nm, nz(s_, 2).rstrip("0"))+" | ".join(e4(rg(p, s_, kind)['g2'], rg(p, s_, kind)['g2err']) for p in P3)+" |")
        L.append("| the same, extrapolated to step 0 from two steps | "+" | ".join(e4(*zero(p, kind)[:2]) if zero(p, kind) else "" for p in P3)+" |"); L.append("| the same from the derivative | "+" | ".join(e4(D[p][0]) for p in P3)+" |")
        tr = {p: (zero(p, kind) or (0, 0, rg(p, .05, kind)['trH'], rg(p, .05, kind)['n']))[2:4] for p in P3}; GG[kind] = {p: D[p][0]*tr[p][1]/2/tr[p][0] for p in P3}; GG[kind+'0'] = {p: tuple(x*tr[p][1]/2/tr[p][0] for x in zero(p, kind)[:2]) for p in (800, 1600)}
        L.append("| gain n sum_a g_a^2/(2 T) with the value from the derivative | "+" | ".join(("-" if GG[kind][p] < 0 else "")+nz(abs(GG[kind][p]), 4) for p in P3)+" |")
        if kind == 'localmax': L.append("| rise of B_3 found by the second stage | "+" | ".join(nz(FW[(p, 40.)][1]-FW[(p, 40.)][0], 4) for p in P3)+" |")
    r3 = lambda s_: ", ".join(nz(rg(p, s_, 'localmax')['gain'], 3)+"(%d)" % max(1, round(1e3*rg(p, s_, 'localmax')['gainerr'])) for p in P3); wt('ROUGH01', r3(.1)); wt('ROUGH05', r3(.05)); lm = {p: GG['fullgrad0'][p][0]+2*GG['fullgrad0'][p][1] for p in (800, 1600)}; print("two-error limits of the gain left after the second stage:", {p: round(x, 5) for p, x in lm.items()})
    wt('ROUGHUP', "%s and %s" % tuple(nz(np.ceil(1e3*lm[p]-1e-9)/1e3, 3) for p in (800, 1600)))
    wt('ROUGHEND', "The rises found by the second stage are of the size that the derivative lets expect (they also contain the four bins next to contact, which rough3.py leaves out). After it the measurement without the derivative finds nothing more: with two errors added at most %s (p = 800) and %s (p = 1600) are left in these directions. (At p = 3200 a smaller step would need too many samples.)" % tuple(nz(np.ceil(1e3*lm[p]-1e-9)/1e3, 3) for p in (800, 1600)))
    w('TROUGH', L); print("gains from random directions:", GG, "steps used:", {(p, k): zero(p, k)[4:] for p in P3 for k in ('localmax', 'fullgrad') if zero(p, k)})
NC = {}          # the improved weights evaluated again: separate numpy code and C kernel (bcheck_more.py)
for r in rows('rough/bcheck_newton.jsonl'): NC.setdefault((r['alpha'], r['code'], r['p']), []).append(r['B'][3])
def nc(a, c): v = [NC.get((a, c, p), []) for p in PP]; return ls(nz(np.mean(x), 3)+"(%d)" % max(1, round(1000*np.std(x, ddof=1)/len(x)**.5)) if len(x) > 1 else "?" for x in v)
if NC: wt('NEWTCHK', "%s at alpha = 37.6 and %s at alpha = 40 for p = 400, 800, 1600, 3200, against %s and %s with the C kernel" % (nc(37.6, 'numpy'), nc(40., 'numpy'), nc(37.6, 'kernel'), nc(40., 'kernel')))
PT = {(r['p'], r['ann']): r for r in rows('rough/pat3_stat.jsonl')}; SW = {(r['p'], r['kind']): r for r in rows('rough/swap.jsonl')}          # tests of the pattern of empty bins (pat3.py, swapstat.py, reopen.py), last run of each kind
if all((p, 40.) in PT for p in P3) and all((p, k) in SW for p in P3 for k in ('near', 'far', 'add', 'drop')):
    s4 = lambda x: ("-" if x < 0 else "+")+nz(abs(x), 4); ls4 = lambda v: ", ".join(v); B3 = lambda p: PT[(p, 40.)]['B'][2:]; me = lambda k: ls4(s4(SW[(p, k)]['mean']) for p in P3); sc = lambda k: ls4(nz(SW[(p, k)]['scatter'], 4) for p in P3); bst = max(((x, e) for r in SW.values() for x, e in zip(r['again'], r['againerr'])), key=lambda t: t[0]); er = [np.mean(PT[(p, 40.)]['err'][2:]) for p in P3]
    b3 = [max((r['B'][3], r['err'][3]) for r in rows('rough/pat3.jsonl') if r['p'] == p) for p in P3]; O = [a for a in (20., 80.) if all((p, a) in PT for p in P3)]
    L = ["| B_3 at alpha = 40 | p = 800 | p = 1600 | p = 3200 |", "|---|---|---|---|", "| %d annealed patterns, same smooth profile: smallest and largest value | " % PT[(800, 40.)]['npat']+" | ".join(nz(min(B3(p)), 3)+", "+nz(max(B3(p)), 3) for p in P3)+" |",
         "| scatter between them after subtraction of the noise | "+" | ".join(nz(max(PT[(p, 40.)]['between_var'], 0)**.5, 4) for p in P3)+" |"]
    for a in O: L.append("| %d patterns annealed for the density %g instead of 40: change of the mean | " % (PT[(800, a)]['npat'], a)+" | ".join(s4(np.mean(PT[(p, a)]['B'][2:])-np.mean(B3(p))) for p in P3)+" |")
    L.append("| pattern of the best weight known before this test, with the same smooth profile | "+" | ".join(nz(PT[(p, 40.)]['B'][1], 3)+"(%d)" % max(1, round(1e3*PT[(p, 40.)]['err'][1])) for p in P3)+" |")
    L.append("| best of all these patterns, evaluated again with new seeds | "+" | ".join(nz(x, 3)+"(%d)" % max(1, round(1e3*e)) for x, e in b3)+" |")
    for k, nm in (('near', "best weight, one empty pair shifted by one to three bins: mean change"), ('far', "one empty pair exchanged with an occupied pair anywhere: mean change"), ('add', "one more empty pair: mean change"), ('drop', "one empty pair less: mean change")): L.append("| %s | " % nm+" | ".join(s4(SW[(p, k)]['mean']) for p in P3)+" |")
    L.append("| largest single change, evaluated again with new seeds | "+" | ".join("%s(%d)" % (lambda m: (s4(m[0]), round(1e4*m[1])))(max((x, e) for k in ('near', 'far', 'add', 'drop') for x, e in zip(SW[(p, k)]['again'], SW[(p, k)]['againerr']))) for p in P3)+" |"); w('TPAT', L)
    assert all(x < maxima(B, p)[40.][3][0] for (x, e), p in zip(b3, P3)); assert bst[0] < 2*bst[1]
    df_ = [(x-PT[(p, 40.)]['B'][1], (e**2+PT[(p, 40.)]['err'][1]**2)**.5) for (x, e), p in zip(b3, P3)]; s3 = lambda x: ("-" if x < 0 else "+")+nz(abs(x), 3); sp = lambda x, e: s3(x)+"(%d)" % max(1, round(1e3*e)); im = int(np.argmax([x for x, e in df_])); fa = R+'rough/full_ann80_3200_40.log'
    wt('PATTXT', "Its influence was tested at alpha = 40, the density that sets the bounds, in two ways (runs/rough/pat3.log, swap.log). (i) Patterns annealed for B_0 with different seeds got the same smooth profile (pat3.py); they were also annealed for the densities 20 and 80 instead of 40, i.e. with another weighting of the coincidences. (ii) In the best weight single empty pairs of bins were shifted, exchanged, added or removed, while the occupied bins nearby kept the local average of the weight (swapstat.py, %d to %d random changes of each kind, drawn with repetition; the errors of the mean changes, .001 to .002, are common to all changes on one grid). No pattern exceeds the value of the table for alpha = 40, but the profile of the best weight was adapted bin by bin. With the same smooth profile the best other pattern lies %s, %s, %s above the pattern of the best weight for p = 800, 1600, 3200.%s No single change raises B_3 by more than its error:" % (min(SW[(p, 'far')]['nx'] for p in P3), max(SW[(p, 'far')]['nx'] for p in P3), *[sp(*x) for x in df_],
        " An ascent with the full derivative from this pattern at p = 3200 ends at %s(1), the same value as from the pattern used before, %s(1) (full_ann80_3200_40.log; the end point is included in the table)." % (nz(max(float(x) for x in re.findall(r'step \d+: B_3 = (-?[\d.]+)', open(fa).read())), 3), nz(FW[(3200, 40.)][1], 3)) if os.path.exists(fa) else "")); wt('PATGAIN', "%s(%d) for single changes and %s for other patterns with the same smooth profile" % (nz(bst[0], 4), round(1e4*bst[1]), sp(*df_[im]).lstrip("+")))
RO = re.findall(r'p=(\d+) alpha=([\d.]+) l=3 .*?\n.*?eps 0.001: ([+-][\d.]+)\(([\d.]+)\)  eps 0.01: ([+-][\d.]+)\(([\d.]+)\)', open(R+'rough/reopen.log').read()) if os.path.exists(R+'rough/reopen.log') else []
g = {(int(x[0]), float(x[1])): x for x in RO}
if all((p, a) in g for p in P3 for a in (37.6, 40.)):
    sm = lambda v, e, d: ("-" if float(v) < 0 else "+")+nz(abs(float(v)), d)+"(%d)" % max(1, round(10**d*float(e)))
    wt('REOPENTXT', "The empty bins are wanted: if all of them get a small part of the mean weight of the occupied bins, B_3 falls (reopen.py; p = 800, 1600, 3200). With .001 of it the change is %s at alpha = 37.6 and %s at alpha = 40, with .01 it is %s and %s. (The derivative at an empty bin is not used: it behaves like a multiple of log f there and says nothing about the pattern.)" % tuple(", ".join(sm(g[(p, a)][k], g[(p, a)][k+1], d) for p in P3) for k, d in ((2, 4), (4, 3)) for a in (37.6, 40.)))
w('TGRID1', L1); w('TSUM', ["   | p | 200 | 400 | 800 | 1600 | 3200 |", "   |---|---|---|---|---|---|", "   | every weight with alpha_d >= 37.5 has Sigma_d <= (from B_0) | "+" | ".join(row['b'])+" |", "   | the same with deeper bounds | "+" | ".join(row['b3'])+" |", "   | the explicit weight h has Sigma_d = | "+" | ".join(row['S'])+" |", "   | and alpha_d(h) = | "+" | ".join(row['a'])+" |",
    "   | h with f > 0 at all allowed distances: Sigma_d = | "+" | ".join("%.3f(5)" % m[2] for m in PE)+" |", "   | and alpha_d = | "+" | ".join("%.2f(2)" % m[0] for m in PE)+" |"])
if os.path.exists(R+'rough/final_step.jsonl'):
    g = load(R+'rough/final_step.jsonl'); g.update({k: v for k, v in load(R+'rough/final_hfine.jsonl').items() if k[2] == 400}); L = ["| p | U | alpha_d | Sigma_d | Q_d | alpha_KS |", "|---|---|---|---|---|---|"]
    for k in sorted(g, key=lambda k: k[2]):
        if len({r['Q'] for r in g[k]}) >= 5: m, er, ok, ns, N = result(g[k], 3); L.append("| %d | %d | %s | %s | %.3f | %.1f |%s" % (k[2], k[3], pm(m[0], er[0], 2), pm(m[2], er[2], 3), m[1], g[k][0]['KS'], "" if ok else " (edge)"))
    w('TSTEP', L)
# 7 all weights at the other angles
L = ["| theta | p | alpha | M_0, no empty bin | one empty pair | two empty pairs | diluted weight: allowed fraction | alpha_d | Sigma_d | alpha_KS | with f > 0: alpha_d | with f > 0: Sigma_d |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]; n7 = []
for fn, qd, p, lab7, hh in (('mask160', 16, 160, "2 pi/16", ('k75', '.75')), ('mask300', 30, 300, "2 pi/30", ('k90', '.90'))):
    S = rows('rough/%s.jsonl' % fn)
    for i, a in enumerate(sorted({r['alpha'] for r in S})):
        c = [];
        for k in (0, 1, 2): v = [(r['B0'], r['err']) for r in S if r['alpha'] == a and len(r['empty']) == k]; c.append(pm(*max(v), 3) if v else ""); n7.append(len(v))
        m, er, ks, N = H[(p, hh[0])]; hp = H.get((p, "e"+hh[0][:2])); L.append("| %s | %d | %g | %s | %s |" % (lab7, p, a, " | ".join(c), "%s | %.2f(2) | %.3f(5) | %.0f | %s" % (hh[1], m[0], m[2], ks, "%.2f(2) | %.3f(5)" % (hp[0][0], hp[0][2]) if hp else " | ") if i == 0 else " | | | | | "))
E7 = [H.get((160, 'ek7')), H.get((300, 'ek9'))]
if all(E7): wt('EPS7', "Sigma_d = %.3f(5) and %.3f(5) at alpha_d = %.2f(2) and %.2f(2)" % (E7[0][0][2], E7[1][0][2], E7[0][0][0], E7[1][0][0]))
w('TB7', L); print("ascents per row (0,1,2 empty pairs)", n7)
# 6.1
if os.path.exists(R+'contfinal.jsonl'):
    g = load(R+'contfinal.jsonl'); L = ["| weight | p | U | alpha_d | Sigma_d | Q_d | alpha_KS |", "|---|---|---|---|---|---|---|"]
    for k in sorted(g, key=lambda k: (k[0], k[2])):
        if len({r['Q'] for r in g[k]}) < 4: continue
        m, er, ok, ns, N = result(g[k], 3 if len({r['Q'] for r in g[k]}) >= 5 else 2); L.append("| %s | %d | %d | %s | %s | %.3f | %.1f |%s" % (k[0].replace('g1', 'g_1').replace('g2', 'g_2'), k[2], k[3], pm(m[0], er[0], 3), pm(m[2], er[2], 4), m[1], g[k][0]['KS'], "" if ok and N >= 18 else "   (incomplete: %d points)" % N))
    w('TCONT', L)
# 6.1 bound for the whole family (F)
if os.path.exists(R+'famb.jsonl'):
    FB = rows('famb.jsonl'); AF = sorted({r['alpha'] for r in FB}); FD = {a: [] for a in AF}; L = ["| p | "+" | ".join("alpha = %g" % a for a in AF)+" | every member with alpha_d >= 37.5: Sigma_d <= |", "|---|"+"---|"*(len(AF)+1)]; sf = []
    for p in sorted({r['p'] for r in FB}):
        g = {}
        for a in AF:
            S = [r for r in FB if r['p'] == p and r['alpha'] == a and r['stage'] == 3]
            if S: r = max(S, key=lambda r: r['B'][3]); g[a] = {3: (r['B'][3], r['err'][3])}
        for a in g: FD[a].append(g[a][3][0])
        o, end = bound(g, p, 37.5, (3,)); sf.append(max(x[2] for x in o) if end else 9); L.append("| %d | %s | %.2f |" % (p, " | ".join(pm(*g[a][3], 3) if a in g else "" for a in AF), up(sf[-1])))
    w('TFAM', L); wt('SFAM', nz(up(max(sf))))
    from famd import limit; c, end, dm = limit(FB); wt('SFAMC', nz(up(max(x[2] for x in c)))); wt('FAMEND', '%g' % end); wt('FAMD', nz(np.ceil(1000*dm)/1000, 3))
    wt('FBDIFF', nz(np.ceil(1000*max(max(v)-min(v) for v in FD.values())-1e-9)/1000, 3))
    if os.path.exists(R+'famb.log'): lo = [float(x.split('rms ')[1].split(',')[0]) for x in open(R+'famb.log') if 'leave-one-out' in x]; wt('FBLOO', '%s to %s' % (nz(min(lo), 3), nz(np.ceil(1000*max(lo)-1e-9)/1000, 3)))
# 6.1 checks: cell averages, population size
L = ["| weight | p | values | U | alpha_d | Sigma_d | Q_d |", "|---|---|---|---|---|---|---|"]; T2 = []
for fn, lab2 in (('contfinal.jsonl', 'point values'), ('contcell.jsonl', 'cell averages'), ('contU.jsonl', 'point values')):
    if not os.path.exists(R+fn): continue
    g = load(R+fn)
    for k in g:
        if len({r['Q'] for r in g[k]}) < 5 or (fn == 'contfinal.jsonl' and k[2] not in (800, 1600, 3200)): continue
        m, er, ok, ns, N = result(g[k], 3); T2.append((k[0][:2].replace('g', 'g_'), k[2], lab2, k[3], pm(m[0], er[0], 3), pm(m[2], er[2], 4), "%.3f" % m[1], ns))
for t in sorted(T2): L.append("| %s | %d | %s | %d x %d | %s | %s | %s |" % (t[0], t[1], t[2], t[3], t[7], *t[4:7]))
w('TCONT2', L)
# 5.3, 6.1 search over the whole parameter box of the two four-parameter families (boxfit.py, boxtop.py, boxjobs.py)
BX = R+'box/'; nzc = lambda x: nz(np.ceil(100*x-1e-9)/100, 2); sgn = lambda v: ("%.2f" % v).replace('-0.', '-.').replace('0.', '.', 1) if abs(round(float(v), 2)) > 0 and abs(v) < 1 else "%.2f" % abs(v) if abs(v) < 1 else "%.2f" % v
def boxtab(pre, kind, regs, news, fitf, foldf, refs, tra, trs, extra=None):
    """regs: designs of the two older fits; news: new designs; refs: ((label, records of the direct run, fitted alpha_d and Sigma_d), ...) of the maximizers known before; extra: (file of the runs, {name: (label, file of the designs, True if only members with alpha_KS < 1.05 alpha_d were considered)}) of members run directly after the review"""
    if not (os.path.exists(BX+fitf) and os.path.exists(BX+foldf)): return
    import boxfit as bf; bf.setup(kind); A, S = (bf.load(R+f) for f in regs); new = sum([bf.load(BX+f) for f in news], []); al = A+S+new; X = np.array([r['psi'] for r in al]); F_ = [bf.rawfold(r['rows']) for r in al]; a = np.array([f[0] for f in F_]); Sg = np.array([f[1] for f in F_]); ins = np.array([f[4] for f in F_]); K_ = np.array([r['KS'] for r in al]); adm = ins & (K_ > a); old = np.zeros(len(al), bool)
    for O in (A, S): O = np.array([r['psi'] for r in O]); old |= np.all((X >= O.min(0)) & (X <= O.max(0)), 1)
    wt(pre+'N', str(len(al))); wt(pre+'ADM', str(adm.sum())); wt(pre+'OUT', str((~old).sum())); e_ = ~ins; c_ = ins & (K_ <= a); t_ = []
    if e_.any(): t_.append("%d have the lowest point of the cubic at the edge of the window (so alpha_d <= %.1f; Sigma <= %s at this point, and less than .05 more at a fold that lies up to .5 lower, because e < .1 and dSigma = -e dalpha)" % (e_.sum(), np.ceil(10*a[e_].max()-1e-9)/10, nzc(Sg[e_].max())))
    if c_.any(): t_.append("%d have alpha_KS <= alpha_d and are not admissible (Sigma_d <= %s)" % (c_.sum(), nzc(Sg[c_].max())))
    wt(pre+'REST', "The other %d members: %s" % ((~adm).sum(), ", and ".join(t_)))
    w('T'+pre+'A', ["| members with alpha_d >= | "+" | ".join("%g" % t for t in tra)+" |", "|---|"+"---|"*len(tra), "| number | "+" | ".join(str((adm & (a >= t)).sum()) for t in tra)+" |", "| largest Sigma_d among them | "+" | ".join(nz(Sg[adm & (a >= t)].max(), 2) if (adm & (a >= t)).any() else "-" for t in tra)+" |"])
    w('T'+pre+'S', ["| members with Sigma_d >= | "+" | ".join(nz(t, 2) for t in trs)+" |", "|---|"+"---|"*len(trs), "| number | "+" | ".join(str((adm & (Sg >= t)).sum()) for t in trs)+" |", "| largest alpha_d among them | "+" | ".join("%.1f" % a[adm & (Sg >= t)].max() if (adm & (Sg >= t)).any() else "-" for t in trs)+" |"])
    J = json.load(open(BX+fitf)); g = load(BX+foldf); how = {'3': "maximum of the surface of degree 3, whole box", '4': "maximum of the surface of degree 4, whole box", 'L': "maximum of the local surface", 'r': "single member, no. "}; Lb = []; best = {}; dv = []          # dv: direct run minus single fold for the best single members
    for (t, nm, wh), (lab, psi, rr0, fa, fS) in zip((('a', 'alpha_d', 'alpha'), ('s', 'Sigma_d', 'sigma')), refs):
        rw = []
        gx = [(k[0], v) for k, v in load(BX+extra[0]).items()] if extra and t == 'a' and os.path.exists(BX+extra[0]) else []
        for nm2, rr in [(None, rr0)]+[(k[0], v) for k, v in g.items() if k[0][0] == t]+gx:
            if len({r['Q'] for r in rr}) < 5: continue
            m, er, ok, ns, N = result(rr, 3)
            if nm2 and nm2[1] == 'x': c = max([dict(psi=q['psi'], alpha_d=f[0], Sigma_d=f[1]) for q, f in [(q, bf.rawfold(q['rows'])) for q in bf.load(R+extra[1][nm2][1])] if f[4] and q['KS'] > f[0] and (q['KS'] < 1.05*f[0] or not extra[1][nm2][2])], key=lambda c: c['alpha_d'])
            else: c = None if nm2 is None else J['raw_'+wh][int(nm2[2])-1] if nm2[1] == 'r' else J[wh+('_local' if nm2[1] == 'L' else '_%s_1.05' % nm2[1])]
            x, pa, pS = (psi, fa, fS) if c is None else (c['psi'], c['alpha_d'], c['Sigma_d'])
            rw.append((nm2 is not None, -(m[0] if t == 'a' else m[2]), "| %s | %s | %s | %.2f, %s | %s | %s | %.3f | %.1f |%s" % (nm, lab if nm2 is None else extra[1][nm2][0] if nm2[1] == 'x' else how[nm2[1]]+(nm2[2] if nm2[1] == 'r' else ''), ", ".join(sgn(v) for v in x), pa, nz(np.floor(1000*pS+.5+1e-9)/1000, 3), pm(m[0], er[0], 3), pm(m[2], er[2], 4), m[1], rr[0]['KS'], "" if ok and N >= 18 else " (incomplete: %d)" % N), m, er))
            if nm2 is not None and nm2[1] in 'rx': dv.append((abs(m[0]-pa), abs(m[2]-pS)))
        rw.sort(key=lambda q: q[:2]); Lb += [q[2] for q in rw]; best[t] = rw
    if dv: wt(pre+'DEV', "%s and %s" % (nz(np.ceil(100*max(x[0] for x in dv)-1e-9)/100, 2), nz(np.ceil(1000*max(x[1] for x in dv)-1e-9)/1000, 3)))
    er_ = re.findall(r'degree (\d): \d+ designs.*?raw - fit: alpha_d rms ([\d.]+), Sigma_d rms ([\d.]+)', open(BX+fitf.replace('.json', '.log')).read()); er_ = [er_[2*i+J[k]['degree']-2] for i, k in enumerate(('alpha_local', 'sigma_local'))]; wt(pre+'ERR', "%s in alpha_d and %s in Sigma_d" % (nz(max(float(e[1]) for e in er_), 2), nz(max(float(e[2]) for e in er_), 3)))
    fe = lambda k, v, i, d: pm(J[k][v], J[k]['sd'][i], d).replace('0.', '.', 1) if v == 'Sigma_d' else pm(J[k][v], J[k]['sd'][i], d)
    wt(pre+'FA', "%s, %s, %s" % tuple(fe(k, 'alpha_d', 4, 2) for k in ('alpha_3_1.05', 'alpha_4_1.05', 'alpha_local'))); wt(pre+'FS', "%s, %s, %s" % tuple(fe(k, 'Sigma_d', 5, 3) for k in ('sigma_3_1.05', 'sigma_4_1.05', 'sigma_local')))
    w('T'+pre, ["| largest | found as | %s | predicted alpha_d, Sigma_d | alpha_d | Sigma_d | Q_d | alpha_KS |" % ", ".join(bf.NAMES), "|---|---|---|---|---|---|---|---|"]+Lb); return a, Sg
gc = {k[0]: v for k, v in load(R+'contfinal.jsonl').items() if k[2] == 800} if os.path.exists(R+'contfinal.jsonl') else {}
if gc: cf = [json.load(open(R+'cfit_%s.json' % t)) for t in 'as']; boxtab('BOX', 'F', ('csurf_a.jsonl', 'csurf_s.jsonl'), ('csurf_box.jsonl', 'top_a.jsonl', 'top_s.jsonl'), 'boxfit2.json', 'boxfold.jsonl', [("g_%d" % (i+1), c['psi'], gc['g%d' % (i+1)], c['alpha_d'], c['Sigma_d']) for i, c in enumerate(cf)], (36, 36.5, 37, 37.5), (.36, .38, .40, .42), ('boxextra.jsonl', {'ax': ("single member with alpha_KS/alpha_d = 1.046 (added)", 'box/top_a.jsonl', True)}))
def finer(f16='boxfold1600.jsonl', files=('boxfold.jsonl', 'boxextra.jsonl'), later='boxpred.jsonl'):
    """the candidates for the maximizers of (F) at p = 800 and, for the same functions, at p = 1600 (6.1); g_1 and g_2 from contfinal.jsonl; later: members run on both grids because of a large predicted value at p = 1600 (boxfiner.py)"""
    if not os.path.exists(BX+f16): return
    lab = {'3': "maximum of the surface of degree 3", '4': "maximum of the surface of degree 4", 'L': "maximum of the local surface", 'x': "single member with alpha_KS/alpha_d = 1.046"}; G = {(k[0], k[2]): v for f in files for k, v in load(BX+f).items()}; G.update({(k[0], k[2]): v for k, v in load(BX+f16).items()}); G.update({(k[0], k[2]): v for k, v in (load(BX+later) if os.path.exists(BX+later) else {}).items()}); G.update({(k[0], k[2]): v for k, v in load(R+'contfinal.jsonl').items()}); L = []; D = {}
    for t, j, ref, nm in (('a', 0, 'g1', 'alpha_d'), ('s', 2, 'g2', 'Sigma_d')):
        rw = []
        for n in [ref]+sorted(k[0] for k in G if k[1] == 1600 and k[0][0] == t):
            if (n, 800) not in G or min(len({r['Q'] for r in G[(n, p)]}) for p in (800, 1600)) < 6 or min(len(G[(n, p)]) for p in (800, 1600)) < 18: continue
            (m8, e8, o8, n8, N8), (m6, e6, o6, n6, N6) = result(G[(n, 800)], 3), result(G[(n, 1600)], 3); D[n] = (m8, e8, m6, e6, N6, o6)
            rw.append((-m6[j], "| %s | %s | %s | %s | %+.3f | %s | %s | %+.4f | %.1f |%s" % (nm, "g_%s" % n[1] if n == ref else "single member, no. "+n[2] if n[1] == 'r' else "member with a large predicted value, no. %s (added)" % n[2] if n[1] == 'p' else lab[n[1]], pm(m8[0], e8[0], 3), pm(m6[0], e6[0], 3), m6[0]-m8[0], pm(m8[2], e8[2], 4), pm(m6[2], e6[2], 4), m6[2]-m8[2], G[(n, 1600)][0]['KS'], "" if o6 else " (minimum at the edge)")))
        L += [x[1] for x in sorted(rw)]
    w('TFINER', ["| largest | weight | alpha_d, p = 800 | alpha_d, p = 1600 | change | Sigma_d, p = 800 | Sigma_d, p = 1600 | change | alpha_KS, p = 1600 |", "|---|---|---|---|---|---|---|---|---|"]+L); return D
fin = finer()
def finest(f32='boxfold3200.jsonl'):
    """g_1, g_2 and the maxima of the two local surfaces of (F) on p = 800, 1600, 3200 and the limit of a + b/p^2 (weighted fit, error not scaled) with its chi^2 for one degree of freedom (6.1)"""
    if not os.path.exists(BX+f32) or not fin: return
    G = {(k[0], k[2]): v for k, v in load(BX+f32).items()}; C = {(k[0], k[2]): v for k, v in load(R+'contfinal.jsonl').items()}; L = []; D = {}
    if any(len(G.get((n, 3200), [])) < 18 for n in ('aL', 'sL')): return
    for n, t in (('g1', "g_1"), ('aL', "maximum of the local surface for alpha_d"), ('g2', "g_2"), ('sL', "maximum of the local surface for Sigma_d")):
        m, e, ok = result(G[(n, 3200)] if n[1] == 'L' else C[(n, 3200)], 3)[:3]; c = []
        for j, d in ((0, 3), (2, 4)):
            y = np.array([fin[n][0][j], fin[n][2][j], m[j]]); er = np.array([fin[n][1][j], fin[n][3][j], e[j]]); x = np.array([800., 1600., 3200.])**-2; A = np.stack([np.ones(3), x], 1)/er[:, None]; V = np.linalg.inv(A.T@A); b = V@A.T@(y/er); x2 = (((y-b[0]-b[1]*x)/er)**2).sum(); D[(n, j)] = (y, er, b, V[0, 0]**.5, x2); c += [pm(y[1], er[1], d), pm(y[2], er[2], d), pm(b[0], V[0, 0]**.5, d), "%.1f" % x2]
        L.append("| %s | %s |%s" % (t, " | ".join(c), "" if ok else " (minimum at the edge)"))
    w('TFINEST', ["| weight | alpha_d, p = 1600 | alpha_d, p = 3200 | alpha_d, p -> infinity | chi^2 | Sigma_d, p = 1600 | Sigma_d, p = 3200 | Sigma_d, p -> infinity | chi^2 |", "|---|---|---|---|---|---|---|---|---|"]+L); return D
fns = finest()
def brackets(files=('rough/decay_g1.log', 'rough/decay_g.log'), t0=90):
    """planted runs of g_1 and g_2 at fixed alpha (decay2.py) next to the folds of contfinal.jsonl (6.1): the threshold, and for the surviving runs the mean of the printed overlaps from iteration t0 on next to the overlap on the stable branch of the cubic alpha(Q)"""
    if not os.path.exists(R+files[1]): return
    B = {}; f = {(k[0], k[2]): v for k, v in load(R+'contfinal.jsonl').items()}; L = []; dq = []; da = []
    for fn in files:
        for l in open(R+fn):
            m = re.match(r'(g[12]) p=(\d+) alpha=([\d.]+) U=(\d+) (\w+) t_end=(\d+) q_end=([\d.]+)', l)
            if m: B.setdefault((m[1], int(m[2])), {}).setdefault((float(m[3]), m[5]), []).append((int(m[6]), np.array([float(y) for x, y in re.findall(r'(\d+):([\d.]+)', l.split('|')[1]) if int(x) >= t0]), int(m[4])))
    for n in ('g1', 'g2'):
        for p in (800, 1600, 3200):
            b = B.get((n, p), {}); lo = sorted(k for k in b if k[1] == 'DECAYS'); hi = sorted(k for k in b if k[1] == 'survives'); ot = [k for k in b if k[1] not in ('DECAYS', 'survives')]
            if not lo or not hi: continue
            v = f[(n, p)]; m, er = result(v, 3)[:2]; x, y = lo[-1], hi[0]; q = np.array([r['q'] for r in v]); c = np.polyfit(q-m[1], [r['alpha'] for r in v], 3); g = np.linspace(m[1], q.max()+.01, 2001); qb = np.interp(y[0], np.polyval(c, g-m[1]), g); tr = b[y][0][1]; dq.append(tr.mean()-qb); da.append(np.polyval(c, tr.mean()-m[1])-y[0])
            L.append("| g_%s | %d | %d | %.2f (after %s iterations) | %.2f (%d iterations) | %.3f | %.3f | %s |%s" % (n[1], p, b[y][0][2], x[0], ", ".join(str(t[0]) for t in b[x]), y[0], b[y][0][0], tr.mean(), qb, pm(m[0], er[0], 3), "" if x[0] < m[0] < y[0] and not ot else " (!)"))
    w('TBRACK', ["| weight | p | U | decays at alpha = | keeps its overlap at alpha = | mean overlap of this run | overlap on the fold curve at the same alpha | alpha_d from the fold |", "|---|---|---|---|---|---|---|---|"]+L); print("planted runs against the stable branch: overlap", np.round(dq, 4), "alpha", np.round(da, 3))
brackets()
g5 = {k[0]: v for k, v in load(R+'final200b.jsonl').items()}
def fitline(fn): m = [re.search(r'maximizer psi \[(.*?)\]\s+alpha_d ([\d.]+) Sigma_d ([\d.]+)', l) for l in open(R+fn)]; m = [x for x in m if x][0]; return [float(v) for v in m[1].split()], float(m[2]), float(m[3])
f5 = [fitline(f) for f in ('fit_a3.txt', 'fit_s_all.txt')]; b5 = boxtab('BTW', 'p200', ('surf3_a.jsonl', 'surf_s_all.jsonl'), ('surf_box.jsonl', 'top200_a.jsonl', 'top200_s.jsonl'), 'boxfit200.json', 'boxfold200.jsonl', [(n+" (tables above)", f[0], g5[n], f[1], f[2]) for n, f in zip(('fa4', 'fS4'), f5)], (37, 37.5, 38, 38.5), (.38, .40, .42, .44), ('boxextra200.jsonl', {'ax': ("single member of an earlier scan (added)", 'surf_a.jsonl', False), 'ax2': ("single member with alpha_KS/alpha_d = 1.008 (added)", 'box/top200_a.jsonl', True)}))
if b5:          # test of the maxima M_3 (5.4) with these members: distance below the curve M_3(alpha)
    from interval import grid; g3 = grid(loadB(R), 200, (3,)); xa = np.array(sorted(g3)); i5 = (b5[0] >= 34) & (b5[0] <= xa.max()); d5 = np.interp(b5[0][i5], xa, [g3[v][2] for v in xa])-b5[1][i5]; m5 = (i5.sum(), nz(np.floor(1000*d5.min()+1e-9)/1000, 3)); wt('BTWM3', "All %d members with alpha_d >= 34, admissible or not, lie below the curve M_3(alpha_d) of 5.4, by at least %s" % m5); wt('BTWM3L', "all %d members of the four-parameter family with alpha_d >= 34 lie below M_3(alpha_d), by at least %s" % m5)
# 7. other angles
for nm, fn in (('T7A', 'ang16.jsonl'), ('T7B', 'ang30.jsonl')):
    g = load(R+fn); L = ["| A | U x seeds | alpha_d | Sigma_d | Q_d | alpha_KS |", "|---|---|---|---|---|---|"]
    for k in sorted(g, key=lambda k: float(k[1].split("c=")[1])):
        a = float(k[1].split("c=")[1])
        v = near(g[k]); nq = len({r['Q'] for r in v})
        if nq < 4: continue
        m, er, ok, ns, N = result(v, 3 if nq >= 5 else 2)
        L.append("| %g | %d x %d | %s | %s | %.3f | %.1f |%s" % (a, k[3], ns, pm(m[0], er[0], 3), pm(m[2], er[2], 4), m[1], g[k][0]['KS'], "" if ok else " (minimum at the edge of the overlap window)"))
    w(nm, L)
