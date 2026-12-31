"""External check of the linear matrix A of solution.md, Section 3, Step 6, against published numbers.
Hunter-Shu-Zhang, arXiv:1904.13380, pp. 24-25, two flat fronts with opposite jumps (= two half-planes of equal strength with a gap), half-distance h:
  Euler (their alpha=2, here alpha -> 0):   unstable for 0 < h|xi| < 0.63923
  SQG   (their alpha=1, here alpha -> 1/2): unstable for 0 < h|xi| < 0.71129, largest growth rate at h|xi| = 0.51756
Here the gap is 1, so h = 1/2. The closed forms of p, q, a are evaluated in 40-digit arithmetic at alpha = eps and alpha = 1/2 - eps; the error is O(eps)."""
from mpmath import mp, mpf, gamma, sin, pi, sqrt, besselk, findroot, diff, exp, log, euler
mp.dps=40
def p(k,al): return 2*gamma(1-2*al)*sin(pi*al)*k**(2*al-1)
def q(k,al): return 2*sqrt(pi)/gamma(al)*(k/2)**(al-mpf(1)/2)*besselk(mpf(1)/2-al,k)
def a(al):   return -sqrt(pi)*gamma(al-mpf(1)/2)/gamma(al)
def s2(k,al): return q(k,al)**2-(p(k,al)-a(al))**2                 # s^2 for theta_1 = theta_2 = 1; growth rate = k*sqrt(s2)
def edge(al,k0=1.3):                                                # upper edge of the unstable band: q = a - p
    return findroot(lambda k:q(k,al)+p(k,al)-a(al),k0)
def kmax(al,k0=1.0): return findroot(lambda k:diff(lambda x:x*x*s2(x,al),k),k0)
if __name__=="__main__":
    f=lambda x: mp.nstr(x,8)
    print("  limit                 eps      edge/2       published    argmax/2     published")
    for e in (mpf(10)**-3,mpf(10)**-6,mpf(10)**-9):
        print(f"  alpha = eps          {mp.nstr(e,1):7s}  {f(edge(e)/2):11s}  0.63923      {f(kmax(e)/2):11s}  (not given)")
    for e in (mpf(10)**-3,mpf(10)**-6,mpf(10)**-9):
        al=mpf(1)/2-e; print(f"  alpha = 1/2 - eps    {mp.nstr(e,1):7s}  {f(edge(al)/2):11s}  0.71129      {f(kmax(al)/2):11s}  0.51756")
    # roots of the published discriminants themselves, x = h|xi|: Euler (p. 24) exp(-4x) = (1-2x)^2; SQG (4.5) K_0(2x)^2 = (log x + gamma)^2
    xE=findroot(lambda x:exp(-2*x)-(2*x-1),0.64); xS=findroot(lambda x:besselk(0,2*x)-(log(x)+euler),0.71)
    xm=findroot(lambda x:diff(lambda y:y*y*(besselk(0,2*y)**2-(log(y)+euler)**2),x),0.52)
    print(f"  roots of the published formulas: Euler edge {f(xE)}, SQG edge {f(xS)}, SQG maximum {f(xm)}")
    e=mpf(10)**-9; print(f"  difference to the matrix A at eps = 1e-9: {mp.nstr(edge(e)/2-xE,2)}, {mp.nstr(edge(mpf(1)/2-e)/2-xS,2)}, {mp.nstr(kmax(mpf(1)/2-e)/2-xm,2)}")
    print("  range of the Theorem (nothing published to compare with):")
    for al in (mpf(1)/100,mpf(1)/20,mpf(1)/10,mpf(1)/6): print(f"  alpha = {mp.nstr(al,4):9s}             {f(edge(al)/2):11s}               {f(kmax(al)/2)}")
    # sign of s^2 inside and outside the band, and stability for opposite strengths
    for al in (mpf(10)**-9,mpf(1)/6,mpf(1)/2-mpf(10)**-9):
        k1=edge(al); ks=[k1*j/200 for j in range(1,600) if j!=200]
        print(f"  alpha = {mp.nstr(al,4):9s}: s^2 > 0 at all grid points below the edge: {all(s2(k,al)>0 for k in ks if k<k1)}; s^2 < 0 at all grid points above: {all(s2(k,al)<0 for k in ks if k>k1)}")
