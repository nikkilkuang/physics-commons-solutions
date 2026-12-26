"""Common tools (python-flint ball arithmetic) for the DHL black-hole lapse integral at finite boundary.
  Z_C(u) = int_C dn mu(n) exp(kappa F(n;u,b)),  b=R1/R2, u=R2^2/l^2, kappa=R2^2/(8 G hbar), K=L^2/(G hbar)=8 kappa/|u|
  F = i b [(3u+4)u b n^4 - 8 pi i (u+1) n^3 - 6 u b n^2 + 8 pi i n - b] / [n^2 (u b n - 2 pi i)]
  mu = 1 ('unit', used by DHL) or mu = n^{-1}(n-n_p)^{-1/2} ('exact', the Gaussian (b,c) integral, see check_measure.py)."""
from flint import acb, arb, ctx
pi = lambda: arb.pi()
I = acb(0, 1)
def expj(x): return (I*acb(x)).exp()
def F(n, u, b):
    p = pi(); return I*b*((3*u+4)*u*b*n**4 - 8*p*I*(u+1)*n**3 - 6*u*b*n**2 + 8*p*I*n - b)/(n**2*(u*b*n - 2*p*I))
def npole(u, b): return 2*pi()*I/(u*b)
def seg_integral(n0, n1, u, b, kappa, logref, tol):
    """returns (int unit measure, int exact measure, new logref); logref = continuous log(n-n_p) at n0"""
    d = n1 - n0; npo = npole(u, b); w0 = n0 - npo
    f_unit = lambda t, _: (kappa*F(n0+t*d, u, b)).exp()
    def f_ex(t, an):
        n = n0 + t*d; r = (n-npo)/w0
        lg = r.log(analytic=bool(an))
        return (kappa*F(n, u, b) - (logref+lg)/2).exp()/n
    a = d*acb.integral(f_unit, 0, 1, rel_tol=tol, abs_tol=tol, eval_limit=400000)
    e = d*acb.integral(f_ex, 0, 1, rel_tol=tol, abs_tol=tol, eval_limit=400000)
    return a, e, logref + ((n1-npo)/w0).log()
def poly_integral(pts, u, b, kappa, bits=200):
    """pts: list of acb. First point must lie on the negative imaginary axis close to 0 (valley 0_-).  Sheet: log(n-n_p) principal at the start."""
    tol = arb(2)**(-bits); npo = npole(u, b); lr = (pts[0]-npo).log(); A = acb(0); E = acb(0)
    for p, q in zip(pts[:-1], pts[1:]):
        a, e, lr = seg_integral(p, q, u, b, kappa, lr, tol); A += a; E += e
    return A, E
def relerr(x, y):
    return float((abs(x-y)/abs(y)).upper())
