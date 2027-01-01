"""Family (F), limit p -> infinity: inequality (4) in the form  Sigma_d(f) <= M_3(a') + (a'-a) max D(f)  for alpha_d(f) in [a,a'], where M_3 and the maximum of D run over the parameter box of (F) only ((iv) in Sec. 3 of solution.md).
It contains no log p (unlike (6')), so it can be followed to p -> infinity. D(f) = sum_a n f_a log f_a.
The maximum of D over the box lies at one of the 16 corners: g = 1 + B exp(-u/l) + ... is linear in (B,B1,B2,C) and positive at the 16 corners, hence on the whole box, and D(g/int g) is quasi-convex in g > 0,
because {g : D(g/int g) <= c} is the cone over the convex set {f : D(f) <= c}.
usage: famd.py [runs dir]      reads famb.jsonl (maxima of B_3 over the box, from famb.py)"""
import sys, os, json, itertools, numpy as np
from cfam import cfam, cfam_cell
from famb import LO, HI
from interval import allowance
D = lambda f: float(np.mean(np.where(f > 0, f*np.log(np.maximum(f, 1e-300)), 0))); V = list(itertools.product(*zip(LO, HI)))
def corners(p, w=cfam): v = [D(w(z, p)) for z in V]; i = int(np.argmax(v)); return v[i], V[i], min(v)
def M3(FB, p):          # {alpha: largest B_3 over the box + two standard errors + allowance}
    return {b: max(r['B'][3]+2*r['err'][3] for r in FB if r['p'] == p and r['alpha'] == b and r['stage'] == 3)+allowance(p, 3) for b in sorted({r['alpha'] for r in FB if r['p'] == p})}
def chain(m, dm):          # [(a, a', bound)] up to the first density with a negative maximum
    A = sorted(m); end = [b for b in A if m[b] < 0]
    return ([(a, b, m[b]+(b-a)*dm) for a, b in zip(A[:-1], A[1:]) if b <= end[0]], end[0]) if end else ([], None)
def limit(FB, p=51200):          # p -> infinity: at every density the largest maximum of the stored grids (p >= 800), and D at p = 51200
    M = [M3(FB, q) for q in sorted({r['p'] for r in FB})]; dm = corners(p)[0]; c, end = chain({b: max(m[b] for m in M) for b in set.intersection(*(set(m) for m in M))}, dm); return c, end, dm
if __name__ == "__main__":
    R = sys.argv[1] if len(sys.argv) > 1 else "../runs"; FB = [json.loads(x) for x in open(os.path.join(R, "famb.jsonl"))]; rng = np.random.default_rng(1)
    for p in (800, 1600, 3200, 6400, 12800, 25600, 51200):
        a = np.minimum(np.arange(p), p-np.arange(p)); dm, z, lo = corners(p); low = min(cfam(z, p)[a >= p//20].min() for z in V); ran = max(D(cfam(LO+(HI-LO)*rng.random(4), p)) for _ in range(500 if p <= 3200 else 50))
        print("p=%d: largest D(f) at the 16 corners %.4f at (B,B1,B2,C) = %s (largest of random members %.4f, smallest corner %.4f); smallest value of a corner weight at an allowed distance %.2f%s" % (p, dm, np.round(z, 2).tolist(), ran, lo, low, "; cell averages %.4f" % corners(p, cfam_cell)[0] if p == 3200 else ""))
        if p in {r['p'] for r in FB}:
            c, end = chain(M3(FB, p), dm)
            print("   every member with alpha_d >= 37.5 has Sigma_d <= %.4f, none has alpha_d >= %g   %s" % (max(t[2] for t in c), end, ["[%g,%g] %.3f" % t for t in c]) if end else "   range of densities incomplete")
    c, end, dm = limit(FB); print("p -> infinity (largest maxima of the three grids, D = %.4f): Sigma_d <= %.4f, none has alpha_d >= %g   %s" % (dm, max(t[2] for t in c), end, ["[%g,%g] %.3f" % t for t in c]))
