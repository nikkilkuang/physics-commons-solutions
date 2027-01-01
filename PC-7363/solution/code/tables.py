"""Regenerates every table of solution.md from the raw run files. usage: tables.py [datadir] [section ...]"""
import json, sys, os, collections, numpy as np
from qfit import load, result, near
D = sys.argv[1] if len(sys.argv) > 1 else "../runs"; want = sys.argv[2:]; path = lambda n: os.path.join(D, n)
def sec(name): return (not want or name in want)
def rows(fn): return [json.loads(l) for l in open(path(fn))]
def foldtable(fn, order=None, deg=None):
    """deg=None: cubic alpha(Q) fit when >=5 distinct overlaps are available, else quadratic"""
    if not os.path.exists(path(fn)): print("  (no data file %s)" % fn); return
    g = load(path(fn)); ks_ = sorted(g, key=lambda k: (order.index(k[0]) if order and k[0] in order else 99, k[0], k[2], k[3]))
    print("%-7s %-26s %5s %7s %5s %4s | %-13s %-13s %-14s %-8s %s" % ("name", "weight", "p", "U", "seeds", "pts", "alpha_d", "Q_d", "Sigma_d", "e_d", "alpha_KS"))
    for k in ks_:
        m, er, ok, ns, n = result(g[k], deg or (3 if len({r['Q'] for r in g[k]}) >= 5 else 2)); v = g[k]
        print("%-7s %-26s %5d %7d %5d %4d | %7.3f(%.3f) %6.4f(%.4f) %7.4f(%.4f) %.5f %.1f%s" % (k[0], k[1][-26:], k[2], k[3], ns, n, m[0], er[0], m[1], er[1], m[2], er[2], m[3], v[0]['KS'], "" if ok else "  MIN AT EDGE"))
if sec("p200"): print("\n== Key weights at p=200 (final200b.jsonl) =="); foldtable("final200b.jsonl", ["flat", "fopt", "f1", "f2", "fa4", "fS4", "fS"])
if sec("uscan"): print("\n== Population-size scaling, corrected kernel (uscan2.jsonl) =="); foldtable("uscan2.jsonl")
if sec("contact") and os.path.exists(path("contact_fine.jsonl")):
    print("\n== Contact family, fine scan (contact_fine.jsonl) =="); foldtable("contact_fine.jsonl"); g = load(path("contact_fine.jsonl")); A = []; al = []; S = []; ea = []; eS = []
    for k in g: m, er, ok, ns, n = result(g[k]); A.append(float(k[1][2:])); al.append(m[0]); S.append(m[2]); ea.append(er[0]); eS.append(er[2])
    A, al, S, ea, eS = map(np.array, (A, al, S, ea, eS)); rng = np.random.default_rng(0)
    for lab, y, ey, lo, hi in (("alpha_d", al, ea, 2.1, 3.1), ("Sigma_d", S, eS, 3.9, 5.3)):
        s = (A > lo) & (A < hi); x = A[s]; x0 = x.mean(); o = []; dg = 3 if lab == "alpha_d" else 2
        for b in range(400):
            c = np.polyfit(x-x0, y[s]+(ey[s]*rng.normal(size=s.sum()) if b else 0), dg); xx = np.linspace(x.min(), x.max(), 2001)-x0; i = np.argmax(np.polyval(c, xx)); o.append((xx[i]+x0, np.polyval(c, xx[i])))
        o = np.array(o); print("max of %s in the contact family: A*=%.3f(%.3f), value %.4f(%.4f)" % (lab, o[0, 0], o[1:, 0].std(), o[0, 1], o[1:, 1].std()))
def argmax_table(fn, getx, windows, lab, local=False):
    """fold per weight, then polynomial maximum of alpha_d and Sigma_d over the scan variable, bootstrap errors"""
    g = load(path(fn)); T = []
    for k in g:
        v = near(g[k]) if local else g[k]; m, er, ok, ns, n = result(v, 3 if len({r['Q'] for r in v}) >= 5 else 2); T.append((getx(k), m[0], er[0], m[2], er[2], ok))
    T.sort(); [print("  %s=%-6g alpha_d %.3f(%.3f) Sigma_d %.4f(%.4f)%s" % (lab, *t[:5], "" if t[5] else "  MIN AT EDGE")) for t in T]; T = np.array(T, float); rng = np.random.default_rng(0)
    for name, c, lo, hi, dg in windows:
        s = (T[:, 0] >= lo) & (T[:, 0] <= hi) & (T[:, 5] > 0); x = T[s, 0]; x0 = x.mean(); y = T[s, c]; ey = T[s, c+1]; o = []
        for b in range(400):
            q = np.polyfit(x-x0, y+(ey*rng.normal(size=s.sum()) if b else 0), dg, w=1/ey); xx = np.linspace(x.min(), x.max(), 2001)-x0; i = np.argmax(np.polyval(q, xx)); o.append((xx[i]+x0, np.polyval(q, xx[i])))
        o = np.array(o); print("max of %s: %s*=%.3f(%.3f), value %.4f(%.4f)" % (name, lab, o[0, 0], o[1:, 0].std(), o[0, 1], o[1:, 1].std()))
if sec("cont1") and os.path.exists(path("Bscan1600.jsonl")):
    print("\n== One-parameter continuum family 1+B exp(-u/.05), p=1600 (Bscan1600.jsonl) =="); argmax_table("Bscan1600.jsonl", lambda k: float(k[1][4:].split(",")[0]), (("alpha_d", 1, 2.9, 6.6, 3), ("Sigma_d", 3, 6.4, 12.1, 3)), "B")
for sfile, lab in (("ang16.jsonl", "theta=2pi/16"), ("ang30.jsonl", "theta=2pi/30")):
    if sec("angles") and os.path.exists(path(sfile)):
        print("\n== Contact family at %s (%s) ==" % (lab, sfile)); argmax_table(sfile, lambda k: float(k[1].split("c=")[1]), (("alpha_d", 1, 1.9, 3.1, 3), ("Sigma_d", 3, 3.4, 6.1, 3)), "A", local=True)
if sec("contfinal") and os.path.exists(path("contfinal.jsonl")): print("\n== Continuum weights (contfinal.jsonl) =="); foldtable("contfinal.jsonl")
if sec("Mcurve") and os.path.exists(path("Mcurve.jsonl")):
    print("\n== M(alpha) (last iterate of each ascent) ==")
    for fn in ("fixa.jsonl", "fixa_p2.jsonl", "fixa_wild.jsonl", "fixa_wild2.jsonl", "fixa_more.jsonl", "Mcurve.jsonl", "Mcont.jsonl"):
        if not os.path.exists(path(fn)): continue
        last = {}
        for r in rows(fn): last[(r['p'], r['alpha'], r['start'], r['seed'])] = r
        for k in sorted(last, key=str): r = last[k]; h = r['f'][r['p']//20:]; print("  %-18s p=%d alpha=%.2f start %-34s it %3d Sigma %.4f(%.4f) gap %.2f KS %.0f f: %s" % (fn, k[0], k[1], k[2][-34:], r['it'], r['Sigma'], r['dS'], r['gap'], r['KS'], " ".join("%.2f" % x for x in h[:5])))

if sec("bounds") and os.path.exists(path("ubmax.jsonl")):
    print("\n== Whole class: M_l(alpha) = max_f B_l(alpha;f), all bins free (ubmax.jsonl; largest value over all ascents) ==")
    R = [r for fn in ("ubmax.jsonl", "ubstart.jsonl", "ubmax5.jsonl", "ubmax6.jsonl", "ubstart_c.jsonl", "ubstart_f.jsonl", "ubang.jsonl") if os.path.exists(path(fn)) for r in rows(fn)]; K = sorted({(r.get("qd", 20), r["p"], r["alpha"]) for r in R})
    for k in K:
        S = [r for r in R if (r.get("qd", 20), r["p"], r["alpha"]) == k]; o = []
        for l in range(6):
            v = [(r["B"][l], r["err"][l]) for r in S if len(r["B"]) > l]
            if v: b = max(v); o.append("M_%d %7.4f(%.4f)" % (l, b[0], b[1]))
        print("  theta=2pi/%d p=%-5d alpha=%-5g %s" % (k[0], k[1], k[2], "  ".join(o)))
if sec("starts") and os.path.exists(path("ubstart.jsonl")):
    print("\n== Many-start test at alpha=39.0, p=200 (ubstart.jsonl) ==")
    for l in (0, 1, 3):
        if not any(r["l"] == l for r in rows("ubstart.jsonl")): continue
        S = sorted([r for r in rows("ubstart.jsonl") if r["l"] == l], key=lambda r: -r["B"][l]); print("  l=%d, %d starts: largest %.4f, smallest %.4f (err %.4f); starts in decreasing order: %s" % (l, len(S), S[0]["B"][l], S[-1]["B"][l], S[0]["err"][l], " ".join(os.path.basename(r["start"]) for r in S)))
if sec("theorem") and os.path.exists(path("bl_conv.jsonl")):
    print("\n== B_l along the iteration from the planted start and Sigma of the fixed point, p=200 (bl_conv.jsonl; means over seeds) =="); g = collections.defaultdict(list)
    for r in rows("bl_conv.jsonl"): g[(r["name"], r["alpha"])].append(r)
    for k, v in g.items():
        B = np.mean([r["B"] for r in v], 0); pl = np.array([np.mean(r["B"][15:]) for r in v]); S = np.array([r["Sigma"] for r in v]); n = len(v)**.5
        print("  %-5s alpha=%.1f  B_0..B_5 = %s ; l=15..40: %.4f(%.4f) ; Sigma %.4f(%.4f), %d seeds" % (*k, " ".join("%.4f" % x for x in B[:6]), pl.mean(), pl.std(ddof=1)/n, S.mean(), S.std(ddof=1)/n, len(v)))
if sec("diluted"):
    print("\n== Diluted weights: folds on all grids and angles (rough/final_*.jsonl) ==")
    for fn in ("final_h", "final_hfine", "final_h70", "final_ang", "final_step", "final_hU"): print(" %s.jsonl" % fn); foldtable("rough/%s.jsonl" % fn)
if sec("masks"):
    print("\n== Largest B_0(alpha;.) by grid, density and number k of empty pairs of bins (maskscan.py, maskevol.py; rough/mask*.jsonl, evol.jsonl) =="); g = collections.defaultdict(list)
    for fn in ("mask", "mask2", "mask1all", "mask400", "mask800", "mask1600", "mask3200", "mask160", "mask300", "evol"):
        for r in (rows("rough/%s.jsonl" % fn) if os.path.exists(path("rough/%s.jsonl" % fn)) else []): g[(r["p"], r["alpha"], r["kind"], len(r["empty"]) if r["kind"] != "soft" else r["k"])].append((r["B0"], r["err"]))
    for k in sorted(g): b = max(g[k]); print("  p=%-5d alpha=%-5g %-7s k=%-3d %3d ascents: largest %.4f(%.4f), smallest %.4f" % (*k, len(g[k]), b[0], b[1], min(g[k])[0]))
if sec("all weights"):
    print("\n== Bounds for all weights (interval.py) =="); import subprocess; print(subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "interval.py"), D], capture_output=True, text=True).stdout)
