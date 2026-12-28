"""Enclosure of the null contact (x_*, j_*, t_*): interval Newton (Krawczyk) test for F = (p, p_x, p_j) = 0, where p = PN(x,j;u(t),sqrt t) is the exact
numerator of P (ringadm.py; P = positive factor * p at free points).  Proves: in the stated box there is exactly one zero of F.  unique_on_D adds: for t in the
interval [.9458505407970484632, t_*+1e-25] every zero of F in the rectangle D of Part 5 is this one.  decreasing_on_D adds: P decreases in t on D.
Together with (C1) this proves statement (S5)(a) of Part 0 (see sec. 5.8)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import flint
from arbring import *
import ringadm; PN = ringadm.load()['PN']
def evalF(xx, jj, tl, th):
    """F and its Jacobian in (x, j, t) as balls over the box"""
    S = Seed(tl, th, ('PN',)); M0, M1 = S.pair['PN']; r = S.rad; x, j = xx, jj; dS = arb(0, 1)
    def ev(M, a, b):
        s = arb(0)
        for i in range(a, M.nrows()):
            for l in range(b, M.ncols()):
                c = 1
                for q in range(a): c *= i-q
                for q in range(b): c *= l-q
                s += c*M[i, l]*x**(i-a)*j**(l-b)
        return s
    val = lambda a, b: ev(M0, a, b)+dS*ev(M1, a, b)
    return [val(0, 0), val(1, 0), val(0, 1)], val
def tder(xx, jj, tl, th):
    """d_t of p, p_x, p_j on the box: from the first-order series evaluated on the parameter ball"""
    old = flint.ctx.cap; flint.ctx.cap = 2; T = ball(tl, th); t = arb_series([T, 1], prec=2); w = t.sqrt(); one = arb_series([1], prec=2); q = 2*(one+t); u = 2*w/(q+(q*q-4*t).sqrt())
    tab, e = PN; pu = [one]; pw = [one]
    for _ in range(17): pu.append(pu[-1]*u); pw.append(pw[-1]*w)
    out = [arb(0)]*3
    for (i, l), L in tab.items():
        s = arb_series([0], prec=2)
        for k, m, c in L: s = s+c*pu[k]*pw[m]
        d = (s*(1/u**e))[1]; out[0] += d*xx**i*jj**l
        if i: out[1] += d*i*xx**(i-1)*jj**l
        if l: out[2] += d*l*xx**i*jj**(l-1)
    flint.ctx.cap = old; return out
def krawczyk(x0, j0, t0, r):
    X, J, T = x0+arb(0, r[0]), j0+arb(0, r[1]), t0+arb(0, r[2]); Fc, _ = evalF(x0, j0, t0, t0); _, val = evalF(X, J, T.lower(), T.upper()); dt = tder(X, J, T.lower(), T.upper())
    Jm = arb_mat([[val(1, 0), val(0, 1), dt[0]], [val(2, 0), val(1, 1), dt[1]], [val(1, 1), val(0, 2), dt[2]]]); A = arb_mat([[arb(Jm[i, k].mid()) for k in range(3)] for i in range(3)]); Y = A.inv(); Y = arb_mat([[arb(Y[i, k].mid()) for k in range(3)] for i in range(3)])
    I = arb_mat([[1 if i == k else 0 for k in range(3)] for i in range(3)]); D = arb_mat([[arb(0, r[0])], [arb(0, r[1])], [arb(0, r[2])]]); K = (I-Y*Jm)*D-Y*arb_mat([[f] for f in Fc])
    new = [abs(K[i, 0]).upper() for i in range(3)]; return all(new[i] < arb(r[i]) for i in range(3)), new, Fc
def newton(x0, j0, t0, it=4):
    for _ in range(it):
        Fc, val = evalF(x0, j0, t0, t0); dt = tder(x0, j0, t0, t0); Jm = arb_mat([[val(1, 0), val(0, 1), dt[0]], [val(2, 0), val(1, 1), dt[1]], [val(1, 1), val(0, 2), dt[2]]]); s = Jm.solve(arb_mat([[f] for f in Fc]))
        x0, j0, t0 = arb((x0-s[0, 0]).mid()), arb((j0-s[1, 0]).mid()), arb((t0-s[2, 0]).mid())
    return x0, j0, t0
R_TIGHT = "1e-30"                                          # radius of the tight Krawczyk box that is used for the printed digits
def printed(v, digits=27, err="1e-26"):
    """decimal string of the centre v; checks that the string differs from every point of [v-R_TIGHT, v+R_TIGHT] by less than err"""
    s = v.str(digits, radius=False); assert bool(abs(arb(s)-v)+arb(R_TIGHT) < arb(err)); return s+" +- "+err
def unique_on_D(x0, j0, t0, r=("1e-4", "1e-4", "1e-5")):
    """(i) Krawczyk test on the box of radii r: F has exactly one zero there.  (ii) P > 0 at all points of a rectangle containing D outside this box, for all t in
    [.9458505407970484632, t0+1e-25].  Returns (ok, number of boxes used in (ii))."""
    from exterior import Exterior
    r = tuple(arb(v) for v in r); ok, _, _ = krawczyk(x0, j0, t0, r); t1 = arb("0.9458505407970484632"); t2 = t0+arb("1e-25")
    if not (ok and t0-r[2] < t1 and t2 < t0+r[2]): return False, 0
    EX = Exterior(t1.lower(), t2.upper()); st = [(-0.343, -0.189, 0.596, 0.674, 0)]; n = 0
    while st:
        a, b, c_, d, dp = st.pop(); A, B, C, E = arb(a), arb(b), arb(c_), arb(d)
        if x0-r[0] < A and B < x0+r[0] and j0-r[1] < C and E < j0+r[1]: continue
        P = EX(a, b, c_, d, 4096, phase_only=True)
        if P is not None and P > 0: n += 1; continue
        if dp > 60: return False, n
        if (b-a)*0.3 > (d-c_)*0.13: m = (a+b)/2; st += [(a, m, c_, d, dp+1), (m, b, c_, d, dp+1)]
        else: m = (c_+d)/2; st += [(a, b, c_, m, dp+1), (a, b, m, d, dp+1)]
    return True, n
def decreasing_on_D(x0, j0, t0, n=12, K=2, r=("1e-4", "1e-4", "1e-5")):
    """(i) d_t p < 0 on the same rectangle for t in [t0-.57/4096-1e-25, t0+1e-25].  (ii) p_xx > 0 and det Hess p > 0 on the Krawczyk box of radii r.
    With unique_on_D this gives p(t0, .) >= 0 on D with equality only at the contact, and p(t, .) > 0 on D for t < t0 in this range.  Returns (ok, upper bound of d_t p)."""
    a, b = t0-arb("0.57")/4096-arb("1e-25"), t0+arb("1e-25"); worst = []
    for q in range(K):
        t1, t2 = (a+(b-a)*q/K).lower(), (a+(b-a)*(q+1)/K).upper()
        for i in range(n):
            for m in range(n):
                X = ball(arb("-0.343")+arb("0.154")*i/n, arb("-0.343")+arb("0.154")*(i+1)/n); J = ball(arb("0.596")+arb("0.078")*m/n, arb("0.596")+arb("0.078")*(m+1)/n)
                worst.append(tder(X, J, t1, t2)[0].upper())
    w_ = fold(arb.max, worst); r = [arb(v) for v in r]; _, val = evalF(x0+arb(0, r[0]), j0+arb(0, r[1]), (t0-r[2]).lower(), (t0+r[2]).upper())
    return bool(w_ < 0) and bool(val(2, 0) > 0) and bool(val(2, 0)*val(0, 2)-val(1, 1)*val(1, 1) > 0), w_
if __name__ == "__main__":
    flint.ctx.prec = 200; x0, j0, t0 = newton(arb("-0.26627094"), arb("0.6349773"), arb("0.94585054"))
    ok, new, _ = krawczyk(x0, j0, t0, (arb("1e-6"), arb("1e-6"), arb("1e-7"))); print("unique zero of (p, p_x, p_j) in the box of radii 1e-6, 1e-6, 1e-7:", ok); assert ok
    ok2, n2, _ = krawczyk(x0, j0, t0, (arb(R_TIGHT),)*3); assert ok2
    for nm, v in (("x_*", x0), ("j_*", j0), ("t_*", t0)): print(nm, "=", printed(v))
    assert arb("0.9458505407970484632050") < t0-arb("1e-25") and t0+arb("1e-25") < arb("0.9458505407970484632075"); print("t_* lies in the interval TSTAR used by all certificates")
    ok3, n3 = unique_on_D(x0, j0, t0); print("no other zero of (p, p_x, p_j) in D for .9458505407970484632 <= t <= t_*:", ok3, "(%d boxes)" % n3); assert ok3
    ok4, w4 = decreasing_on_D(x0, j0, t0); print("d_t p < %s < 0 on D for t_*-.57/4096 <= t <= t_*, and Hess p > 0 near the contact:" % up(w4, 4), ok4); assert ok4
