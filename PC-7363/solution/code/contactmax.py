"""Positions of the two maxima in the contact family (weights 1 at |a| > d, A at |a| = d) for theta = pi/10, 2 pi/16, 2 pi/30, with the dependence on the fit: polynomials of degree 2, 3, 4 in A on all windows of neighbouring values of A
that contain the largest measured value and at least one point on each side; accepted if chi^2 per degree of freedom <= 2 and the maximum lies inside. Quoted: centre of the accepted values; error: half their range plus the median statistical error.
usage: contactmax.py [runs directory]"""
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qfit import load, result, near
R = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '../runs', '')
def data(fn):
    g = load(R+fn); D = []
    for k in g:
        v = near(g[k]); nq = len({r['Q'] for r in v})
        if nq >= 4: m, er, ok, ns, n = result(v, 3 if nq >= 5 else 2); D.append((float(k[1].split('c=')[1]), m[0], er[0], m[2], er[2]))
    return np.array(sorted(D))
def scan(x, y, e, nmin=5, nmax=9, B=200):
    rng = np.random.default_rng(0); i0 = int(np.argmax(y)); out = []
    for i in range(len(x)):
        for j in range(i+nmin, min(len(x), i+nmax)+1):
            if not (i < i0 < j-1): continue
            for dg in (2, 3, 4):
                if j-i < dg+2: continue
                X, Y, E = x[i:j], y[i:j], e[i:j]; x0 = X.mean(); g = np.linspace(X[0], X[-1], 1601)-x0; f = lambda z: g[np.argmax(np.polyval(np.polyfit(X-x0, z, dg, w=1/E), g))]+x0
                a = f(Y); c = (((Y-np.polyval(np.polyfit(X-x0, Y, dg, w=1/E), X-x0))/E)**2).sum()/(j-i-dg-1)
                if c <= 2 and X[0]+1e-6 < a < X[-1]-1e-6: out.append((a, np.std([f(Y+E*rng.normal(size=j-i)) for _ in range(B)]), c, X[0], X[-1], dg))
    return out
def quote(o): a = np.array([t[0] for t in o]); s = np.array([t[1] for t in o]); return (a.max()+a.min())/2, (a.max()-a.min())/2+np.median(s)
if __name__ == "__main__":
    for lab, fn in (("theta = pi/10, p = 200", "contact_fine.jsonl"), ("theta = 2 pi/16, p = 160", "ang16.jsonl"), ("theta = 2 pi/30, p = 300", "ang30.jsonl")):
        D = data(fn); print(lab)
        for nm, c in (("alpha_d", 1), ("Sigma_d", 3)):
            o = scan(D[:, 0], D[:, c], D[:, c+1]); q = quote(o); print("   %s is maximal at A = %.2f(%.2f): %d accepted fits, positions %.3f to %.3f, statistical errors %.3f to %.3f" % (nm, *q, len(o), min(t[0] for t in o), max(t[0] for t in o), min(t[1] for t in o), max(t[1] for t in o)))
