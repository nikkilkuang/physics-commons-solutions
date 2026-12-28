"""Exact integer polynomials for the PS seeds in the variables (x, j; u, w), t = w^2, y = -1-(1-u) j/u, from the raw metric
(ps_metric.py).  Everything is derived here with FLINT polynomials; every division is checked to be exact.
A dictionary entry NAME -> (poly, du) means NAME = poly/u^du.  With c = (1-u)/u, R = x-y, n = 1-nu, d = 1-lam+nu, s^2 = (1-u^2)(1-u^2t^2),
and PS scale k:
  g_tt = -Hyx/H,  g_t,phi = k*2*lam*s*j*O1/(d*H),  g_t,psi = k*2*lam*s*(1-x^2)*O2/H,
  g_phiphi = k^2 j A1/(H R^2 n^2 d^2),  g_psipsi = k^2 (1-x^2) A2/(H R^2 n^2),  g_phipsi = k^2 j (1-x^2) A3/(H R^2 n^2 d),
  g_xx = 2k^2 H/(n^2 R^2 (1-x^2) s0),  g_jj = 2k^2 H c^2/(n^2 R^2 * G1),   s0 = (1+ux)(1+utx),
  -G(y) = (y^2-1)(1+uy)(1+uty) = c j (2+c j) (1-u)(1-j) (1+ut y),
  P = g^-1(k,k) = R^2 n^2 * PN/( 2 k^2 G(x) (-G(y)) H ) * (sign handled below),   k = 2 dphi - dpsi."""
import os, sys, pickle
import flint
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "ringpoly.pkl")
def build():
    ctx = flint.fmpz_mpoly_ctx.get(['x', 'y', 'u', 'w'], 'degrevlex'); x, y, u, w = ctx.gens(); one = ctx.constant(1)
    t = w*w; lam = u*(1+t); nu = u*u*t; rnu = u*w; S2 = (1-u*u)*(1-u*u*t*t)
    def H(a, b): return 1+lam**2-nu**2+2*lam*nu*(1-a*a)*b+2*a*lam*(1-b*b*nu*nu)+a*a*b*b*nu*(1-lam**2-nu**2)
    def G(a): return (1-a*a)*(1+lam*a+nu*a*a)
    def J(a, b): return (1-a*a)*(1-b*b)*lam*rnu*(1+lam**2-nu**2+2*(a+b)*lam*nu-a*b*nu*(1-lam**2-nu**2))
    def F(a, b):
        return (G(a)*(1-b*b)*(((1-nu)**2-lam**2)*(1+nu)+b*lam*(1-lam**2+2*nu-3*nu**2))
                + G(b)*(2*lam**2+a*lam*((1-nu)**2+lam**2)+a*a*((1-nu)**2-lam**2)*(1+nu)
                        + a**3*lam*(1-lam**2-3*nu**2+2*nu**3)-a**4*(1-nu)*nu*(-1+lam**2+nu**2)))
    def q(num, den):
        a, r = divmod(num, den); assert r == 0; return a
    n2 = (1-nu)**2; d = 1-lam+nu; Hxy, Hyx = H(x, y), H(y, x); Fxy, Fyx, Jxy = F(x, y), F(y, x), J(x, y)
    op = (1+y)*(1+lam-nu+x*x*y*nu*(1-lam-nu)+2*nu*x*(1-y)); os_ = (1-x*x)*y*rnu
    # mostly-plus:  g_phiphi = -[4 lam^2 S2 op^2/d^2 (x-y)^2 n2 + 2 Fxy Hxy]/(Hxy Hyx (x-y)^2 n2)   etc.  (k=1)
    A1 = q(q(-(4*lam**2*S2*op**2*(x-y)**2*n2+2*d*d*Fxy*Hxy), Hyx), 1+y)
    A3 = q(q(q(-(4*lam**2*S2*op*os_*(x-y)**2*n2+2*d*Jxy*(x-y)*Hxy), Hyx), 1+y), 1-x*x)
    A2 = q(q(-(4*lam**2*S2*os_**2*(x-y)**2*n2-2*Fyx*Hxy), Hyx), 1-x*x)
    O1, O2 = q(op, 1+y), q(os_, 1-x*x)
    # inverse angular block: G^AB = Hyx*adj(B)/det B with B11=-2Fxy, B22=2Fyx, B12=-2J(x-y) over (x-y)^2 n2 Hyx, and
    # B11*B22-B12^2 = -4 G(x)G(y) n2 Hxy Hyx  =>  G^phiphi = B22 (x-y)^2/(-4 G(x)G(y) Hxy) ...
    B11, B22, B12 = -2*Fxy, 2*Fyx, -2*Jxy*(x-y)
    assert B11*B22-B12*B12 == -4*G(x)*G(y)*n2*Hxy*Hyx
    PN = 4*B22+4*B12+B11                          # P = PN (x-y)^2/(-4 G(x) G(y) Hxy)
    W = ctx                                       # substitute y = -1-(1-u) j/u, reuse variable y as j
    def sub(p):
        deg = p.degrees()[1]; out = ctx.constant(0); Yn = -u-(1-u)*y; pw = [one]
        for _ in range(deg): pw.append(pw[-1]*Yn)
        by = {}
        for (i, j_, k, l), c in p.to_dict().items(): by.setdefault(j_, {})[(i, 0, k+deg-j_, l)] = c
        for j_, dd in by.items(): out += ctx.from_dict(dd)*pw[j_]
        # remove common powers of u
        m = min(k for (i, j_, k, l) in out.to_dict()) if out != 0 else 0; m = min(m, deg)
        return ctx.from_dict({(i, j_, k-m, l): c for (i, j_, k, l), c in out.to_dict().items()}), deg-m
    res = {}
    # g_phiphi = (1+y) A1/(...) = -c j A1/(...): absorb -c = -(1-u)/u
    for nm, p, ex in [('H', Hxy, 0), ('Hyx', Hyx, 0), ('A1', -(1-u)*A1, 1), ('A2', A2, 0), ('A3', -(1-u)*A3, 1), ('O1', -(1-u)*O1, 1), ('O2', O2, 0), ('PN', PN, 0)]:
        a, e = sub(p); res[nm] = (a, e+ex)
    out = {}
    for nm, (p, e) in res.items():
        t_ = {}
        for (i, j_, k, l), c in p.to_dict().items(): t_.setdefault((i, j_), []).append((k, l, int(c)))
        out[nm] = (t_, e); print(nm, "terms", len(p), "deg", p.degrees(), "u-power", e)
    tmp = CACHE+".%d.tmp" % os.getpid(); open(tmp, "wb").write(pickle.dumps(out)); os.replace(tmp, CACHE)      # atomic: safe if another process reads the file
    return out
def load():
    return pickle.load(open(CACHE, "rb")) if os.path.exists(CACHE) else build()
if __name__ == "__main__":
    import time; t0 = time.time(); build(); print("built in %.1f s" % (time.time()-t0))
