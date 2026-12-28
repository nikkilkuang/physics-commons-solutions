"""Exact ADM data of the seeds (variables x, j; parameters u, w = sqrt t), derived from ringpoly.py with exact FLINT polynomial algebra.
Facts established here by exact division/factorization (asserts), with A1, A2, A3, O1, O2, H as in ringpoly.py, a = 1-x^2, R = 1+x+c j:
  f_phph = k^2 j A1/(u^2 H R^2 n^2 d^2), f_phps = k^2 j a A3/(u H R^2 n^2 d), f_psps = k^2 a A2/(H R^2 n^2)          [n = 1-nu, d = (1-u)(1-ut)]
  A1 A2 - j a A3^2 = 4 (1-ut)(1-u)^2 n^2 H E5                                                                        (E5 > 0)
  shift  n = (T + om^A m_A)/L :  om^ph = -(R^2 C0/k) W3/E5 ,  om^ps = -(R^2 C0/k) w (2+c j) W2/E5 ,  C0 = lam s u
  lapse  L^2 = (1-j) u (1-u)^2 (1-ut) s0 (2+c j)(1+ut y) H/E5 ,   s0 = (1+ux)(1+utx), y = -1-c j
  om^A = Om^A + (1-j) Y^A ,  Om^A = C0 o_A/k,  Y^A = (C0/k) y_A/E5
Every polynomial is stored as {(i, l): [(pow_u, pow_w, integer), ...]} with a common denominator u^e."""
import os, sys, pickle, time
import flint
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ringpoly
CACHE = os.path.join(HERE, "ringadm.pkl")
def build(verbose=True):
    P = ringpoly.load(); ctx = flint.fmpz_mpoly_ctx.get(['x', 'j', 'u', 'w'], 'degrevlex'); x, j, u, w = ctx.gens(); one = ctx.constant(1)
    def topoly(nm):
        d, e = P[nm]; dd = {}
        for (a, b), L in d.items():
            for k, l, c in L: dd[(a, b, k, l)] = dd.get((a, b, k, l), 0)+c
        return ctx.from_dict(dd), e
    def q(num, den):
        a_, r = divmod(num, den); assert r == 0; return a_
    t = w*w; lam = u*(1+t); nu = u*u*t; n = 1-nu; d = 1-lam+nu; a = 1-x*x; assert d == (1-u)*(1-u*t)
    A1, e1 = topoly('A1'); A2, e2 = topoly('A2'); A3, e3 = topoly('A3'); O1, f1 = topoly('O1'); O2, f2 = topoly('O2'); H, e4 = topoly('H'); Hyx, e5 = topoly('Hyx'); PN, ep = topoly('PN')
    assert (e1, e2, e3, f1, f2, e4, e5, ep) == (2, 0, 1, 1, 0, 0, 0, 2)
    E5 = q(A1*A2-j*a*A3*A3, 4*(1-u*t)*(1-u)**2*n**2*H)                      # over u^2
    W3 = q(A2*O1-a*A3*O2, 2*(1-u)*H)                                        # over u
    W2 = q(A1*O2-j*A3*O1, -2*w*(1-u*t)*(1-u)**2*(2*u+(1-u)*j)*H*(-1))       # over u^2 ; (2+c j) = (2u+(1-u)j)/u
    # om^ph = -(R^2 2 lam s/k) n^2 d (A2 O1 - a A3 O2)/(A1 A2 - j a A3^2)
    #       = -(R^2 2 lam s/k) n^2 (1-u)(1-ut) (2(1-u) H W3/u)/(4(1-ut)(1-u)^2 n^2 H E5/u^2) = -(R^2 lam s u/k) W3/E5
    # om^ps = -(R^2 2 lam s/k) n^2 (A1 O2 - j A3 O1)/(...) = -(R^2 2 lam s/k) 2 w (1-ut)(1-u)^2 (2u+(1-u)j) W2/(4(1-ut)(1-u)^2 E5)
    #       = -(R^2 lam s/k) w (2u+(1-u)j) W2/E5 = -(R^2 lam s u/k) w (2+c j) W2/E5
    Ru = u*(1+x)+(1-u)*j                                                    # u R
    F1 = Ru*Ru*W3                                                           # over u^2 (relative to E5): om^ph = -(C0/k) F1/(u^2 E5)
    F2 = Ru*Ru*w*(2*u+(1-u)*j)*W2                                           # om^ps = -(C0/k) F2/(u^3 E5)
    at1 = lambda p: p.compose(x, one, u, w, ctx=ctx)
    # values at the horizon j = 1 : -F1/(u^2 E5), -F2/(u^3 E5) are independent of x
    def ratio_const(F, E):
        c, f1_ = F.factor(); 
        g = F.gcd(E); nu_, de_ = q(F, g), q(E, g)
        assert all(k[0] == 0 and k[1] == 0 for k in nu_.to_dict()) and all(k[0] == 0 and k[1] == 0 for k in de_.to_dict()); return nu_, de_
    n1, d1 = ratio_const(at1(F1), at1(E5)); n2, d2 = ratio_const(at1(F2), at1(E5))
    # o_ph = -n1/(u^2 d1), o_ps = -n2/(u^3 d2);  y_ph/E5 := (-F1/u^2 - o_ph E5)/((1-j) E5) = (-F1 d1 + n1 E5)/(u^2 d1 (1-j) E5)
    y1 = q(-F1*d1+n1*E5, 1-j); y2 = q(-F2*d2+n2*E5, 1-j)
    out = {'A1': (A1, 2), 'A2': (A2, 0), 'A3': (A3, 1), 'H': (H, 0), 'Hyx': (Hyx, 0), 'O1': (O1, 1), 'O2': (O2, 0), 'PN': (PN, 2),
           'E5': (E5, 0), 'W3': (W3, 0), 'W2': (W2, 0), 'y1': (y1, 2), 'y2': (y2, 3), 'n1': (n1, 2), 'd1': (d1, 0), 'n2': (n2, 3), 'd2': (d2, 0)}
    res = {}
    for nm, (p, e) in out.items():
        t_ = {}
        for (i, l, k, m), c in p.to_dict().items(): t_.setdefault((i, l), []).append((k, m, int(c)))
        res[nm] = (t_, e)
        if verbose: print("%4s terms %5d deg %s /u^%d" % (nm, len(p), p.degrees(), e), (str(p) if len(p) < 12 else ''))
    tmp = CACHE+".%d.tmp" % os.getpid(); open(tmp, "wb").write(pickle.dumps(res)); os.replace(tmp, CACHE); return res      # atomic replacement
def load(): return pickle.load(open(CACHE, "rb")) if os.path.exists(CACHE) else build(False)
if __name__ == "__main__":
    t0 = time.time(); build(); print("built in %.1f s" % (time.time()-t0))
