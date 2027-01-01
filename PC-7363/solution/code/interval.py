"""Bounds of Sigma_d(f) for ALL weights with alpha_d(f) >= lo, from the largest values M_l(alpha) found for max_f B_l(alpha;f) on a grid of densities ((B), (6), (6') of solution.md, Sec. 3).
 (6)  l = 0: B_0(alpha;f)/alpha does not increase with alpha  =>  Sigma_d(f) <= (a'/a) M_0(a) for alpha_d(f) in [a,a'].
 (6') any l: for alpha_d(f) in [a,a']  Sigma_d(f) <= (M_l(a') + r log p)/(1+r), r = (a'-a)/a.
 (iii) M_l(a) < 0  =>  no weight has alpha_d(f) >= a, so the grid of densities may end there.
 On every interval the smallest of these numbers is taken, and the chain of intervals with the smallest maximum; two standard errors are added to every M_l, and for l >= 1 also an allowance for the incomplete maximization (function allowance).
 usage: interval.py [runs dir]            all statements of solution.md
        interval.py runs p lo [l l ...]   one statement (p = 160, 300: theta = 2 pi/16, 2 pi/30), using only the listed l"""
import json, os, re, sys, numpy as np
ANG = {160: 16, 300: 30}
def allowance(p, l):
    """added to every M_l besides two standard errors. l = 0: 0 (exact gradient). l >= 1: the ascents use only the explicit part of the gradient and finitely many patterns of empty bins, so they end below the true maxima:
    by .001-.003 at p = 200 and by up to .03 on the finer grids (Newton steps, localmax.py, and ascents with the full derivative, ubfull.py; their results are included in the maxima); annealed patterns gave up to .05 more than random ones, the values of different annealed patterns lie within .003 of their mean (pat3.py). Allowance: .01 at p <= 300, .05 at p >= 400 (also for the family (F), famb.py)"""
    return 0. if l == 0 else (.01 if p < 400 else .05)
def load(R, qd=20):
    out = []; J = lambda fn: [json.loads(l) for l in open(os.path.join(R, fn))] if os.path.exists(os.path.join(R, fn)) else []
    for fn in ("ubmax.jsonl", "ubstart.jsonl", "ubmax5.jsonl", "ubmax6.jsonl", "ubstart_c.jsonl", "ubstart_f.jsonl", "ublocal.jsonl", "ubang.jsonl", "rough/ub3.jsonl", "rough/ub3loc.jsonl", "rough/ub200.jsonl", "rough/rs.jsonl", "rough/rsopt.jsonl", "rough/block.jsonl"):      # ascents of B_l (rs: scan of rough weights, evaluation only, l = -1)
        out += [dict(r, rough=fn.startswith("rough")) for r in J(fn)]
    for fn in ("mask", "mask2", "mask1all", "mask400", "mask800", "mask1600", "mask3200", "mask160", "mask300", "evol", "opt"):      # ascents of B_0 from weights with empty or suppressed bins (maskscan.py, maskevol.py, maskopt.py)
        out += [dict(p=r["p"], qd=ANG.get(r["p"], 20), alpha=r["alpha"], l=0, B=[r["B0"]], err=[r["err"]], rough=True, start="%s:%d" % (r["kind"], r["k"]), empty=len(r["empty"]), f=r["f"]) for r in J("rough/"+fn+".jsonl")]
    fn = os.path.join(R, "ubline.log")          # evaluations along paths between end points of ascents: further lower estimates of every M_l
    if qd == 20 and os.path.exists(fn):
        for x in open(fn):
            m = re.match(r"p=(\d+) a=([\d.]+) t=\S+ contact \S+ : (.*?)\(err ~([\d.]+)\)", x)
            if m: B = [float(v) for v in re.findall(r"B\d=(-?[\d.]+)", m[3])]; out.append(dict(p=int(m[1]), alpha=float(m[2]), l=-1, B=B, err=[float(m[4])]*len(B)))
    return [r for r in out if (r.get("qd") or ANG.get(r["p"], 20)) == qd]
def maxima(B, p):
    """{alpha: {l: (largest B_l, its error)}} for the l that were maximized at this alpha: at least one ascent of this B_l (p >= 400: at least one from a weight with empty bins); the maximum is taken over all evaluated weights"""
    g = {}
    for a in sorted({r["alpha"] for r in B if r["p"] == p}):
        S = [r for r in B if r["p"] == p and abs(r["alpha"]-a) < 1e-9]
        for l in range(8):
            v = [(r["B"][l], r["err"][l]) for r in S if len(r["B"]) > l]
            if v and any(r["l"] == l and (r.get("rough") or p < 400) for r in S): g.setdefault(a, {})[l] = max(v)
    return g
def grid(B, p, ls):          # used by figure.py: {alpha: (value+2 errors+allowance, l, value, error)} for the best l in ls
    return {a: min((v[l][0]+2*v[l][1]+allowance(p, l), l, *v[l]) for l in ls if l in v) for a, v in maxima(B, p).items() if any(l in v for l in ls)}
def bound(G, p, lo, ls, gap=allowance):
    """best chain of intervals covering alpha_d >= lo (any two densities of the grid may be the ends of an interval; the largest bound of the chain is minimized).
    returns the list of (a, a', bound, rule) and the density above which no weight has its threshold (None: grid incomplete)"""
    m = {a: {l: v[0]+2*v[1]+gap(p, l) for l, v in G[a].items() if l in ls} for a in G}; m = {a: v for a, v in m.items() if v}; A = [lo]+[a for a in sorted(m) if a > lo+1e-9]; best = {lo: (-9., None, None)}
    for a1 in A[1:]:
        for a in A:
            if a >= a1: break
            r = (a1-a)/a; c = [((v+r*np.log(p))/(1+r), "(6') l=%d" % l) for l, v in m[a1].items()]
            c += [(a1/b*m[b][0], "(6)" if b == a else "(6) from %g" % b) for b in m if b <= a+1e-9 and 0 in m[b]]          # (6) holds for every alpha_d >= b
            s = min(c); v = max(best[a][0], s[0])
            if a1 not in best or v < best[a1][0]: best[a1] = (v, a, s)
    E = [a for a in A[1:] if min(m[a].values()) < 0]
    if not E: return [], None
    end = min(E, key=lambda a: (best[a][0], a)); out = []; a = end
    while a != lo: out.append((best[a][1], a, *best[a][2])); a = best[a][1]
    return out[::-1], end
def thin(G, p, lo, ls, gap=allowance):
    """largest bound of the best chain, the density above which no weight has its threshold, the chain"""
    out, end = bound(G, p, lo, ls, gap); return (max(o[2] for o in out) if out else None), (min(a for a in G if any(l in ls and v[0]+2*v[1]+gap(p, l) < 0 for l, v in G[a].items())) if out else None), out
def ascents(R, B, p):
    """{(alpha, l): number of ascents of B_l at this density} (Newton steps, localmax.py, and what starts from their results, ubfull.py, are not counted). At p = 200 the ascents of ballsearch.py are counted too (their values are not used in maxima)"""
    n = {}; fn = os.path.join(R, "ballsearch.jsonl")
    for a, l in [(r["alpha"], r["l"]) for r in B if r["p"] == p and not str(r.get("start", "")).startswith(("localmax", "fullgrad"))]+([(json.loads(x)["alpha"], 0) for x in open(fn)] if p == 200 and os.path.exists(fn) else []): n[(a, l)] = n.get((a, l), 0)+1
    return n
def searched(G, n, nmin):
    """only those maxima that rest on at least nmin ascents"""
    H = {a: {l: v for l, v in G[a].items() if n.get((a, l), 0) >= nmin} for a in G}; return {a: v for a, v in H.items() if v}
def last(p):
    """by (3) B_0(alpha;f) <= log p - alpha D(flat) for every f, so no weight has its threshold above this density, whatever the maxima are (d = p/20 at theta = pi/10, d = 10 at the other angles)"""
    d = 10 if p in ANG else p//20; return np.log(p)/np.log(p/(p-2*d+1))
def endroom(G, p, S):
    """end of the range of densities: for alpha_d >= a (6) gives Sigma_d <= (last(p)/a) M_0(a), which is below S as long as M_0(a) < S a/last(p). Returns a = first density with M_0 < 0, this limit, the value found"""
    a = min(a for a in G if 0 in G[a] and G[a][0][0]+2*G[a][0][1] < 0); return a, S*a/last(p), G[a][0][0]
def common(G, p, S, lo, ls=tuple(range(8)), step=.002):
    """largest delta such that every weight with alpha_d >= lo still has Sigma_d < S if ALL maxima M_l (l in ls) are too small by delta at the same time (two standard errors are added besides, no allowance).
    For a weight with threshold x the following are upper bounds of Sigma_d: (6) (x/a) M_0(a) for a <= x; (6') (M_l(a')+r log p)/(1+r), r = (a'-x)/x, for a' >= x; and log p - x D(flat) from (3). A threshold above a density with M_l < 0 does not occur.
    returns delta and the threshold x at which the comparison fails first"""
    L = np.log(p); x = np.arange(lo, last(p)+step, step)
    def worst(delta):
        b = L*(1-x/last(p)); dead = np.zeros(len(x), bool)
        for a, v in G.items():
            for l, (m, e) in v.items():
                if l not in ls: continue
                m = m+2*e+delta; k = x <= a; r = (a-x[k])/x[k]; b[k] = np.minimum(b[k], (m+r*L)/(1+r)); k = x >= a
                if l == 0: b[k] = np.minimum(b[k], x[k]/a*m)
                if m < 0: dead |= k
        b[dead] = -9; i = int(np.argmax(b)); return b[i], x[i]
    if worst(0.)[0] >= S: return None, worst(0.)[1]
    u, v = 0., 3.
    for _ in range(40): m = (u+v)/2; u, v = (m, v) if worst(m)[0] < S else (u, m)
    return u, worst(v)[1]
def below(G, p, S, ls, step=.05):
    """smallest a (grid of step) such that every weight with alpha_d >= a has Sigma_d < S"""
    a = 46.0 if p not in ANG else {160: 33., 300: 75.}[p]; best = None
    while a > 10:
        s, end, _ = thin(G, p, a, ls)
        if s is not None and s < S: best = (a, s)
        elif best: break
        a = round(a-step, 4)
    return best
def say(G, p, lo, ls, S=None, full=True):
    s, end, out = thin(G, p, lo, ls)
    if s is None: print("p=%d, l in %s: range of densities incomplete" % (p, ls)); return
    print("p=%d, l in %s: every weight with alpha_d >= %.2f has Sigma_d <= %.4f; no weight has alpha_d >= %.2f" % (p, ls, lo, s, end))
    if full: print("    "+"  ".join("[%.2f,%.2f] %.3f %s" % (o[0], o[1], o[2], o[3]) for o in out))
    if S: b = below(G, p, S, ls); print("    Sigma_d >= %.3f is excluded for every weight with alpha_d >= %.2f" % (S, b[0]) if b else "    %.3f not excluded anywhere" % S)
if __name__ == "__main__":
    R = sys.argv[1] if len(sys.argv) > 1 else "../runs"
    if len(sys.argv) > 3: p = int(sys.argv[2]); say(maxima(load(R, ANG.get(p, 20)), p), p, float(sys.argv[3]), tuple(map(int, sys.argv[4:])) or tuple(range(8)))
    else:
        B = load(R); G = maxima(B, 200)
        for lo, ls, S in ((37.5, (0,), .698), (38.9, (0,), .484), (38.9, (1, 2, 3, 4, 5), .484), (37.5, (1, 2, 3, 4, 5), .698)): say(G, 200, lo, ls, S)
        for p, S in ((400, .88), (800, 1.13), (1600, 1.40), (3200, 1.60)): G = maxima(B, p); [say(G, p, 37.5, ls, S) for ls in ((0,), (0, 3))]
        for p, lo, S in ((160, 28.7, .628), (300, 63.7, .93)): say(maxima(load(R, ANG[p]), p), p, lo, (0,), S)
        print("\nend of the range of densities, the bounds from those maxima only that rest on at least six ascents, and the common error of all maxima that the comparison tolerates (S: Sigma_d of the diluted weight minus two errors):")
        for p, lo, S in ((200, 37.5, .696), (400, 37.5, .88), (800, 37.5, 1.13), (1600, 37.5, 1.40), (3200, 37.5, 1.60), (160, 28.7, .616), (300, 63.7, .92)):
            b = load(R, ANG.get(p, 20)); G = maxima(b, p); a, lim, v = endroom(G, p, S); s, end, _ = thin(searched(G, ascents(R, b, p), 6), p, lo, tuple(range(8)))
            print("p=%d: no weight has alpha_d > %.1f by (3) alone; Sigma_d < %.3f for alpha_d >= %g as long as M_0(%g) < %.3f (found %.3f).  At least six ascents: %s" % (p, last(p), S, a, a, lim, v, "Sigma_d <= %.4f for alpha_d >= %g, none has alpha_d >= %g" % (s, lo, end) if s is not None else "range incomplete"))
            S = {200: .690, 400: .882, 800: 1.137, 1600: 1.396, 3200: 1.612, 160: .618, 300: .930}[p]
            for nm, ls in (("B_0 alone", (0,)), ("B_0 and the deeper bounds", tuple(range(8)))): t = common(G, p, S, lo, ls); print("       %s: alpha_d >= %g and Sigma_d >= %.3f excluded as long as all maxima are too small by less than %s" % (nm, lo, S, "%.3f (fails first at alpha_d = %.1f)" % t if t[0] is not None else "0"))
