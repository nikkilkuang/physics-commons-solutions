#!/usr/bin/env python3
"""check16: identities of Section 16 (purely electric static horizons with one Killing field).

Everything is computed from the three-dimensional metric in coordinates (phi,x,y),
    gamma = V^2 (dphi + a dy)^2 + exp(2 s)(dx^2 + dy^2),      V, s, a, psi functions of (x,y),
with the usual coordinate formulas for the Christoffel symbols, the Ricci tensor, the Hessian and the divergence.
The field equations (1.8), (1.9) with A = 0, e = 1, Gamma = psi^2 are solved for the second derivatives at one point
(gauge s = ds = 0, a = 0 at the point); nothing of the derivation in the text is used. The identity of Lemma 16.3 is
verified a second time from the structure equations (16.9) alone, together with the table in its proof.
All statements are identities of rational functions; the program verifies them symbolically (sympy, exact).
Exit status 0 if and only if everything is as expected.
"""
import sys
import sympy as sp

x, y, ph = sp.symbols('x y phi', real=True)
co = (ph, x, y)
V, s, a, ps = [sp.Function(n)(x, y) for n in ('V', 's', 'a', 'psi')]
R = sp.Rational
ok = True


def report(name, good):
    global ok
    ok = ok and bool(good)
    print(('OK    ' if good else 'WRONG ') + name, flush=True)


# ---------------------------------------------------------------- three-dimensional geometry
g = sp.Matrix([[V**2, 0, V**2*a], [0, sp.exp(2*s), 0], [V**2*a, 0, V**2*a**2 + sp.exp(2*s)]])
gi = sp.simplify(g.inv())
rt = V*sp.exp(2*s)                                   # sqrt(det gamma)
assert sp.simplify(g.det() - rt**2) == 0
G = [[[sum(gi[i, l]*(sp.diff(g[l, j], co[k]) + sp.diff(g[l, k], co[j]) - sp.diff(g[j, k], co[l])) for l in range(3))/2
       for k in range(3)] for j in range(3)] for i in range(3)]


def ricci(j, k):
    r = 0
    for i in range(3):
        r += sp.diff(G[i][j][k], co[i]) - sp.diff(G[i][j][i], co[k])
        for l in range(3):
            r += G[i][i][l]*G[l][j][k] - G[i][k][l]*G[l][j][i]
    return r


def hess(f, j, k):
    return sp.diff(f, co[j], co[k]) - sum(G[i][j][k]*sp.diff(f, co[i]) for i in range(3))


def lap(f):
    return sum(sp.diff(rt*gi[i, j]*sp.diff(f, co[j]), co[i]) for i in range(3) for j in range(3))/rt


Gam = ps**2
eq0 = lap(Gam) - (-2 + 2/Gam)                                                          # (1.8), A = 0, e = 1
eqs = {(j, k): ricci(j, k) - (hess(Gam, j, k)/Gam - sp.diff(Gam, co[j])*sp.diff(Gam, co[k])/(2*Gam**2) + g[j, k]/(2*Gam**2))
       for j in range(3) for k in range(j, 3)}                                         # (1.9), A = 0, e = 1

# ---------------------------------------------------------------- jets at the point
S0, V0, p1, p2, u1, u2, h1, h2, k = sp.symbols('psi0 V0 p1 p2 u1 u2 h1 h2 k', real=True)
q = {}                                                # names of the derivatives at the point


def D(f, i, j):
    return sp.diff(f, x, i, y, j) if i + j else f


tw = sp.Function('kap')(x, y)                         # d a/dx = kap exp(2s): eta = dphi + a dy, d eta = kap vol_B
names = {}
for f, n in ((ps, 'ps'), (V, 'V'), (s, 's'), (tw, 't')):
    for o in range(4):
        for j in range(o + 1):
            names[(n, o - j, j)] = sp.Symbol('%s_%d%d' % (n, o - j, j), real=True)


def topoint(e):
    """replace a_x by kap exp(2 s) and all derivatives by symbols, in the gauge a = a_y = 0, s = s_x = s_y = 0"""
    e = e.doit()
    rep = {}
    for o in range(4, 0, -1):
        for j in range(o, -1, -1):
            i = o - j
            if i >= 1:
                rep[D(a, i, j)] = sp.diff(tw*sp.exp(2*s), x, i - 1, y, j)
            else:
                rep[D(a, 0, j)] = 0                    # gauge along the line x = 0: a(0,y) = 0
    for o in range(4, 0, -1):
        for j in range(o + 1):
            e = e.subs(D(a, o - j, j), rep[D(a, o - j, j)])
    e = e.subs(a, 0).doit()
    for o in range(3, 0, -1):
        for j in range(o + 1):
            for f, n in ((ps, 'ps'), (V, 'V'), (s, 's'), (tw, 't')):
                e = e.subs(D(f, o - j, j), names[(n, o - j, j)])
    e = e.subs({ps: S0, V: V0, s: 0, tw: names[('t', 0, 0)]})
    e = e.subs({names[('s', 1, 0)]: 0, names[('s', 0, 1)]: 0})
    return e.subs({names[('ps', 1, 0)]: p1, names[('ps', 0, 1)]: p2, names[('V', 1, 0)]: V0*u1, names[('V', 0, 1)]: V0*u2})


N = names
E0 = sp.together(topoint(eq0))
Es = {kk: sp.together(topoint(v)) for kk, v in eqs.items()}
unknown = [N[('ps', 2, 0)], N[('ps', 0, 2)], N[('V', 2, 0)], N[('V', 0, 2)], N[('V', 1, 1)], N[('s', 2, 0)], N[('t', 1, 0)], N[('t', 0, 1)]]
hrel = [N[('ps', 2, 0)] - N[('ps', 0, 2)] - 2*h1, N[('ps', 1, 1)] - h2]
sol = sp.solve([sp.numer(E0)] + [sp.numer(v) for v in Es.values()] + hrel, unknown + [N[('ps', 1, 1)]], dict=True)
assert len(sol) == 1
sol = {kk: sp.cancel(v) for kk, v in sol[0].items()}
t0 = N[('t', 0, 0)]
report('equations (1.8), (1.9) with A = 0 determine all second derivatives except the trace-free part h of Hess psi',
       all(sp.cancel(sp.together(e.subs(sol))) == 0 for e in [E0] + list(Es.values())))
report('d(psi^2 V^3 kap) = 0  (kap = k/(psi^2 V^3), k constant)',
       all(sp.cancel(sol[N[('t',) + ij]]/t0 + 2*p/S0 + 3*u) == 0 for ij, p, u in (((1, 0), p1, u1), ((0, 1), p2, u2))))

X, U, S = p1**2 + p2**2, u1**2 + u2**2, p1*u1 + p2*u2
om = p1*u2 - p2*u1
de = k**2/(2*V0**4*S0**4)
tk = {t0: k/(S0**2*V0**3)}
Dpsi = (-1 + S0**-2 - X)/S0 - S
DV = -2*S/S0 - S0**-4/2 + de
report('(16.2) Gauss curvature of B', sp.cancel((-(sol[N[('s', 2, 0)]] + N[('s', 0, 2)]).subs(sol) - ((Dpsi - S)/S0 + S0**-4/4 + 3*de/2)).subs(tk)) == 0)
lapp = sol[N[('ps', 2, 0)]] + sol[N[('ps', 0, 2)]]
lapV = sol[N[('V', 2, 0)]] + sol[N[('V', 0, 2)]]
report('(16.2) Lap_B psi and Lap_B V', sp.cancel((lapp - Dpsi).subs(tk)) == 0 and sp.cancel((lapV/V0 - DV).subs(tk)) == 0)
report('(16.2) trace-free Hessian of V = -(2V/psi) (trace-free Hessian of psi)',
       sp.cancel((sol[N[('V', 2, 0)]] - sol[N[('V', 0, 2)]])/2 + 2*V0/S0*h1) == 0 and sp.cancel(sol[N[('V', 1, 1)]] + 2*V0/S0*h2) == 0)

# ---------------------------------------------------------------- the first derivatives of (1.8): third derivatives of psi
d0 = [sp.numer(sp.together(topoint(sp.diff(eq0, z)))) for z in (x, y)]
sol3 = sp.solve(d0, [N[('ps', 3, 0)], N[('ps', 0, 3)]], dict=True)[0]


def val(e):
    """value at the point of an expression in the functions, modulo the field equations and their first derivatives"""
    e = topoint(e).subs(sol3).subs(sol).subs(tk)
    return sp.cancel(sp.together(e))


# ---------------------------------------------------------------- the tensors of the text, as functions of (x,y)
E2 = sp.exp(2*s)
pf = (sp.diff(ps, x), sp.diff(ps, y))
uf = (sp.diff(V, x)/V, sp.diff(V, y)/V)
# covariant Hessian on (B, exp(2s)(dx^2+dy^2))
Hb = lambda f: ((sp.diff(f, x, 2) - sp.diff(s, x)*sp.diff(f, x) + sp.diff(s, y)*sp.diff(f, y)),
                (sp.diff(f, x, y) - sp.diff(s, y)*sp.diff(f, x) - sp.diff(s, x)*sp.diff(f, y)),
                (sp.diff(f, y, 2) + sp.diff(s, x)*sp.diff(f, x) - sp.diff(s, y)*sp.diff(f, y)))
H11, H12, H22 = Hb(ps)
N1 = (H11 - H22)/2 - (pf[0]*uf[0] - pf[1]*uf[1])/2          # N_xx = -N_yy (coordinate components)
N2 = H12 - (pf[0]*uf[1] + pf[1]*uf[0])/2                    # N_xy
omf = (pf[0]*uf[1] - pf[1]*uf[0])                           # omega * exp(2s)


def Mv(c, v):
    """components (index down) of (N + c omega J) v for a covector v, J v = (-v_2, v_1)"""
    return ((N1*v[0] + N2*v[1] - c*omf*v[1])/E2, (N2*v[0] - N1*v[1] + c*omf*v[0])/E2)


def divH(w, f):
    """three-dimensional divergence of the horizontal invariant vector field f * w^i (w a covector on B)"""
    # horizontal lift of w^x d_x + w^y d_y is w^x d_x + w^y (d_y - a d_phi)
    Wx, Wy = f*w[0]/E2, f*w[1]/E2
    comp = (-a*Wy, Wx, Wy)
    return sum(sp.diff(rt*comp[i], co[i]) for i in range(3))/rt


n1 = h1 - (p1*u1 - p2*u2)/2
n2 = h2 - (p1*u2 + p2*u1)/2
NN = 2*(n1**2 + n2**2)

# (16.4): gradient of omega
vv = DV
al4, be4 = (U + vv)/2, X/S0 - (-1 + S0**-2 - X)/(2*S0) + S/2
m1, m2 = u1 + 2*p1/S0, u2 + 2*p2/S0
z1, z2 = n1*m1 + n2*m2 + al4*p1 + be4*u1, n2*m1 - n1*m2 + al4*p2 + be4*u2
report('(16.4) gradient of omega', sp.cancel(val(sp.diff(omf/E2, x)) - (-z2 - om*u1)) == 0 and sp.cancel(val(sp.diff(omf/E2, y)) - (z1 - om*u2)) == 0)
# (16.5): divergence of N on (B,g); for a trace-free symmetric tensor and g = exp(2s)(dx^2+dy^2) it is exp(-2s) d_j N_ij
s1, s2 = al4*p1 + be4*u1, al4*p2 + be4*u2                                              # the vector S of (16.4)
dN = (sp.diff(N1, x) + sp.diff(N2, y), sp.diff(N2, x) - sp.diff(N1, y))
rN = (-(n1*u1 + n2*u2)/2 + R(3, 2)*s1 - om*u2/2 + 3*om*p2/(2*S0), -(n2*u1 - n1*u2)/2 + R(3, 2)*s2 + om*u1/2 - 3*om*p1/(2*S0))
report('(16.5) div N', all(sp.cancel(val(dN[i]) - rN[i]) == 0 for i in (0, 1)))
P = ps*((pf[0]**2 + pf[1]**2)/E2 + 1) + 1/ps
Y = V**2 + 4*ps**4*V**2*(uf[0]**2 + uf[1]**2)/E2 + k**2/V**2
Mp = Mv(R(1, 2), pf)
Mu = Mv(R(1, 2), uf)
report('Remark 1: dP = 2 psi M+ p', all(val(sp.diff(P, z) - 2*ps*Mp[i]) == 0 for i, z in enumerate((x, y))))
report('Remark 1: dY = -16 psi^3 V^2 M+ u', all(val(sp.diff(Y, z) + 16*ps**3*V**2*Mu[i]) == 0 for i, z in enumerate((x, y))))

Mm = lambda v: Mv(-R(3, 2), v)
lin = lambda al, be: (al*pf[0] + be*uf[0], al*pf[1] + be*uf[1])
ids = {
    '(a)': ((0*ps, ps**2), -R(1, 2)*V**2*ps**3, lambda c: V0**2*S0**4*(NN - 3*om**2*c)),
    '(b)': ((1 + 0*ps, 2*ps), -R(1, 3)*V**2*ps**3, lambda c: V0**2*S0**3*(NN - R(11, 6)*om**2*c)),
}
for nm, ((al, be), f, rhs) in ids.items():
    dv = val(divH(Mm(lin(al, be)), f))
    report('identity %s of Lemma 16.2' % nm, sp.cancel(dv - rhs(1)) == 0)
    report('   control: a changed coefficient (1 per cent) is detected in %s' % nm, sp.cancel(dv - rhs(R(101, 100))) != 0)
c = sp.Symbol('c')
# W = V^{-1} Z of 16.2, taken from its definition
divW = val(divH(Mm((-R(1, 3)*c*(pf[0] + 2*ps*uf[0]) + R(1, 2)*ps**2*uf[0], -R(1, 3)*c*(pf[1] + 2*ps*uf[1]) + R(1, 2)*ps**2*uf[1])), V**2*ps**3))
report('(16.7) divergence of W, c an arbitrary constant', sp.cancel(divW - V0**2*S0**3*((c - S0)*NN + (3*S0 - R(11, 6)*c)*om**2)) == 0)
report('   control: 3 psi replaced by 2 psi is detected', sp.cancel(divW - V0**2*S0**3*((c - S0)*NN + (2*S0 - R(11, 6)*c)*om**2)) != 0)

# general identity (16.6) for v = al p + be u with arbitrary functions al, be of (psi, V); it is equivalent to Lemma 16.1, since p and u are independent if omega != 0
alf, bef = sp.Function('al')(ps, V), sp.Function('be')(ps, V)
al0, alp, alv, be0, bep, bev = sp.symbols('al0 alp alv be0 bep bev')


def val2(e):
    e = e.doit()
    zz, ww = sp.symbols('zz ww')
    for F, (f0, fp, fv) in ((sp.Function('al'), (al0, alp, alv)), (sp.Function('be'), (be0, bep, bev))):
        e = e.replace(lambda t: isinstance(t, sp.Subs) and t.has(F),
                      lambda t: fp if t.expr.has(sp.Derivative) and t.point[0] == ps else fv)
        e = e.subs({sp.Derivative(F(ps, V), ps): fp, sp.Derivative(F(ps, V), V): fv}).subs(F(ps, V), f0)
    return val(e)


dv = val2(divH(Mm(lin(alf, bef)), V*ps**3))
gp = ((h1 + Dpsi/2, h2), (h2, -h1 + Dpsi/2))                                                     # grad p
gu = tuple(tuple(-2/S0*((h1, h2), (h2, -h1))[i][j] + (DV/2 if i == j else 0) - (u1, u2)[i]*(u1, u2)[j] for j in range(2)) for i in range(2))
pv, uv = (p1, p2), (u1, u2)
grad = [[al0*gp[i][j] + be0*gu[i][j] + pv[j]*(alp*pv[i] + alv*V0*uv[i]) + uv[j]*(bep*pv[i] + bev*V0*uv[i]) for j in range(2)] for i in range(2)]
v = [al0*pv[i] + be0*uv[i] for i in range(2)]
Jm = ((0, -1), (1, 0))
Nm = ((n1, n2), (n2, -n1))
Mmm = [[Nm[i][j] - R(3, 2)*om*Jm[i][j] for j in range(2)] for i in range(2)]
qv = [2*uv[i] + 3*pv[i]/S0 for i in range(2)]
Jv = (-v[1], v[0])
rhs = V0*S0**3*(sum(Mmm[i][j]*grad[i][j] for i in range(2) for j in range(2)) - om*sum(qv[i]*Jv[i] for i in range(2)))
report('(16.6) (and so Lemma 16.1) for v = al p + be u, al, be arbitrary functions of (psi,V)',
       sp.cancel(sp.together(dv - rhs)) == 0)

# ---------------------------------------------------------------- 16.3: complex notation, structure equations (16.9), Lemma 16.3
class C:
    """complex quantity re + i im, with real expressions re, im"""
    def __init__(z, re, im=0): z.re, z.im = sp.sympify(re), sp.sympify(im)
    def __add__(z, t): t = t if isinstance(t, C) else C(t); return C(z.re + t.re, z.im + t.im)
    __radd__ = __add__
    def __neg__(z): return C(-z.re, -z.im)
    def __sub__(z, t): return z + (-t if isinstance(t, C) else C(-t))
    def __rsub__(z, t): return C(t) - z
    def __mul__(z, t): t = t if isinstance(t, C) else C(t); return C(z.re*t.re - z.im*t.im, z.re*t.im + z.im*t.re)
    __rmul__ = __mul__
    def bar(z): return C(z.re, -z.im)
    def abs2(z): return z.re**2 + z.im**2


def ReP(z, t): return (z*t.bar()).re                       # Re(z tbar)


def Phi_(a_, u_, sg, de_):                                  # (16.8)
    r = ReP(a_, u_)
    return sg**2*(u_ + R(1, 2)*a_) - sg*u_ - de_*a_ - u_.abs2()*a_ + 2*r*a_ - 3*a_.abs2()*u_ - r*u_


def J_(a_, u_, n_, w_, sg, de_):                            # (16.10)
    return n_*(a_.bar()*(4*a_.abs2() + 4*u_.abs2() + 4*sg + 3*sg**2 + 2*de_) + 2*u_.bar()*(a_.abs2() + sg - sg**2) + 3*w_*(a_.bar() - 2*u_.bar())) \
        + w_*(6*(a_.abs2() + sg + sg**2)*a_ - 2*Phi_(a_, u_, sg, de_) + w_*(3*a_ + 5*u_))


Q8 = sp.Matrix([[16, -12, 6, -12, 0], [-12, 112, 0, 2, -72], [6, 0, 4, -6, -6], [-12, 2, -6, 14, 13], [0, -72, -6, 13, 76]])
report('Lemma 16.3: leading principal minors of 8Q = 16, 1648, 2560, 9232, 99072', Q8.is_symmetric() and [Q8[:m, :m].det() for m in range(1, 6)] == [16, 1648, 2560, 9232, 99072])


def Qf(a_, u_, n_, w_, sg, de_, q8=Q8, extra=(14, 4, R(15, 4), R(1, 2))):                                          # right side of (16.11), without V psi^8
    zz = [n_*a_.bar(), n_*u_.bar(), Phi_(a_, u_, sg, de_), w_*a_, w_*u_]
    return sum(q8[i, j]*ReP(zz[i], zz[j]) for i in range(5) for j in range(5))/8 + n_.abs2()*(extra[0]*sg**2 + extra[1]*de_) + w_.abs2()*(extra[2]*sg + extra[3]*de_)


# as functions of (x,y): components with respect to the frame exp(-s) d_x, exp(-s) d_y
es = sp.exp(-s)
aF, uF, nF = C(pf[0]/ps*es, -pf[1]/ps*es), C(uf[0]*es, -uf[1]*es), C(N1/ps/E2, -N2/ps/E2)
wF, sF, dF = C(0, omf/E2/ps), ps**-2, k**2/(2*V**4*ps**4)
# values at the point
a0, u0, n0, w0, sg0, de0 = C(p1/S0, -p2/S0), C(u1, -u2), C(n1/S0, -n2/S0), C(0, om/S0), S0**-2, de
r0 = ReP(a0, u0)


def dd(F, sign):                                            # (nabla_1 + i sign nabla_2) F at the point; the connection vanishes there because ds = 0
    F = F if isinstance(F, C) else C(F)
    d = [[val(sp.diff(part, zz)) for zz in (x, y)] for part in (F.re, F.im)]
    return C(d[0][0] - sign*d[1][1], d[1][0] + sign*d[0][1])


def same(z, t): t = t if isinstance(t, C) else C(t); return sp.cancel(sp.together(z.re - t.re)) == 0 and sp.cancel(sp.together(z.im - t.im)) == 0


Ph0 = Phi_(a0, u0, sg0, de0)
report('(16.8): Phi = -2 S/psi with the vector S of (16.4)', same(Ph0, C(-2*s1/S0, 2*s2/S0)))
report('(16.9), 1st line: derivatives of a', same(dd(aF, -1), 2*n0 + a0*u0 - a0*a0) and same(dd(aF, 1), sg0**2 - sg0 - 2*a0.abs2() - r0))
report('(16.9), 2nd line: derivatives of u', same(dd(uF, -1), -4*n0 - 2*a0*u0 - u0*u0) and same(dd(uF, 1), de0 - sg0**2/2 - 2*r0 - u0.abs2()))
report('(16.9), 3rd line: derivatives of sigma and delta', same(dd(sF, 1), -2*sg0*a0.bar()) and same(dd(dF, 1), -4*de0*(a0 + u0).bar()))
report('(16.9), 4th line: derivative of n', same(dd(nF, 1), -(a0 + R(1, 2)*u0).bar()*n0 - R(3, 4)*Ph0 - R(1, 2)*w0*u0 + R(3, 2)*w0*a0))
report('(16.9), 5th line: derivative of w', same(dd(wF, 1), -(2*a0 + u0)*n0.bar() + R(1, 2)*Ph0.bar() - (a0 + u0).bar()*w0))
JF = J_(aF, uF, nF, wF, sF, dF)
dJ = val(divH((JF.re*sp.exp(s), -JF.im*sp.exp(s)), ps**8))                                                        # covector with coordinate components exp(s)(Re, -Im); W = psi^8 J
report('(16.11) from the 3-dimensional metric: divergence of W = psi^8 J', sp.cancel(sp.together(dJ - S0**8*Qf(a0, u0, n0, w0, sg0, de0))) == 0)
Qc = Q8.copy(); Qc[3, 4] += R(1, 10); Qc[4, 3] += R(1, 10)
report('   control: 13 replaced by 13.1 in 8Q is detected', sp.cancel(sp.together(dJ - S0**8*Qf(a0, u0, n0, w0, sg0, de0, Qc))) != 0)
report('   control: 15/4 replaced by 3.74 is detected', sp.cancel(sp.together(dJ - S0**8*Qf(a0, u0, n0, w0, sg0, de0, extra=(14, 4, R(374, 100), R(1, 2))))) != 0)

# second verification: from the structure equations (16.9) alone; a, abar, ... as independent variables
za, zab, zu, zub, zn, znb, sg, zd = ZV = sp.symbols('a abar u ubar n nbar sigma delta')
cc = lambda e: sp.expand(e).subs({za: zab, zab: za, zu: zub, zub: zu, zn: znb, znb: zn}, simultaneous=True)
Re = lambda e: (sp.expand(e) + cc(e))/2
w_ = (za*zub - zab*zu)/2
ru = (za*zub + zab*zu)/2
na, nu = za*zab, zu*zub
Ph = sp.expand(sg**2*(zu + za/2) - sg*zu - zd*za - nu*za + 2*ru*za - 3*na*zu - ru*zu)
rule = {za: sg**2 - sg - 2*na - ru, zab: 2*znb + zab*zub - zab**2, zu: zd - sg**2/2 - 2*ru - nu, zub: -4*znb - 2*zab*zub - zub**2, sg: -2*zab*sg, zd: -4*(zab + zub)*zd,
        zn: -(zab + zub/2)*zn - R(3, 4)*Ph - w_*zu/2 + R(3, 2)*w_*za}
Db = lambda e: sum(sp.diff(e, v_)*f_ for v_, f_ in rule.items())
d_ = lambda A: Re(Db(sp.expand(A)) + (8*zab + zub)*A)
zero = lambda e: sp.expand(e) == 0
report('(16.9), 5th line follows from w = (a ubar - abar u)/2 and the other lines', zero(Db(sp.expand(w_)) + (2*za + zu)*znb - cc(Ph)/2 + (zab + zub)*w_))
n2_, w2_, Phb, wb = zn*znb, -w_**2, cc(Ph), -w_
B_ = na + sg + sg**2
tab = {
    1: (B_*(zab*zn + R(3, 2)*w_*za), n2_*(4*na + 2*sg + 2*sg**2) + 2*Re(zn*zab**2*wb) - w2_*(2*na + sg/2 + sg**2/2)),
    2: (zn*(zab*(nu - sg**2/4 + zd/2) + zub*(na + sg - sg**2)/2),
        n2_*(-2*na - 3*ru + 2*nu - 2*sg + R(3, 2)*sg**2 + zd) + R(3, 8)*Ph*Phb + Re(zn*Phb*(-zab + zub/4)) + Re(zn*wb*(2*zab**2 + 2*zab*zub - zub**2/4))
        - w2_*(3*na + R(3, 2)*ru + nu/8 + R(3, 2)*sg - R(23, 16)*sg**2 - zd/8)),
    3: (w_*Ph, Ph*Phb/2 - Re(zn*Phb*(2*zab + zub)) - Re(zn*wb*(4*zab**2 - 2*zab*zub + zub**2)) - w2_*(9*na + ru + R(5, 2)*nu + sg + R(5, 4)*sg**2 + R(7, 2)*zd)),
    4: (w_**2*za, -Re(zn*wb*(4*zab**2 + 2*zab*zub)) + w2_*(-na + 3*ru + 2*sg - 2*sg**2)),
    5: (w_**2*zu, -Re(zn*wb*(4*zab*zub + 2*zub**2)) + w2_*(-2*ru + nu + sg**2 - 2*zd)),
    6: (w_*zab*zn, -n2_*(2*na + ru) + Re(zn*zab*Phb)/2 - Re(zn*wb*(5*zab**2 + zab*zub/2)) + w2_*(R(3, 4)*na + R(5, 4)*ru + R(3, 4)*sg - R(3, 4)*sg**2)),
    7: (w_*zub*zn, -n2_*(2*ru + nu) + Re(zn*zub*Phb)/2 - Re(zn*wb*(4*zab*zub - R(3, 2)*zub**2)) + w2_*(-nu/4 + R(3, 8)*sg**2 - R(3, 4)*zd)),
}
report('Lemma 16.3, table: d[A_1], ..., d[A_7]', all(zero(d_(A) - t) for A, t in tab.values()))
cf = {1: 4, 2: 4, 3: -2, 4: 3, 5: 5, 6: 3, 7: -6}
Jc = zn*(zab*(4*na + 4*nu + 4*sg + 3*sg**2 + 2*zd) + 2*zub*(na + sg - sg**2) + 3*w_*(zab - 2*zub)) + w_*(6*B_*za - 2*Ph + w_*(3*za + 5*zu))
report('J = 4 A_1 + 4 A_2 - 2 A_3 + 3 A_4 + 5 A_5 + 3 A_6 - 6 A_7', zero(Jc - sum(cf[i]*tab[i][0] for i in tab)))
total = n2_*(2*na - 3*ru + 14*nu + 14*sg**2 + 4*zd) + Ph*Phb/2 + R(3, 2)*Re(zn*zab*Phb) + Re(zn*wb*(-3*zab**2 + zab*zub/2 - 18*zub**2)) \
    + w2_*(-R(11, 4)*na - R(5, 4)*ru + 11*nu + R(9, 4)*sg + R(3, 4)*sg**2 + 2*zd)
report('Lemma 16.3, the sum of the table', zero(sum(cf[i]*tab[i][1] for i in tab) - total))
report('Lemma 16.3, the two relations for Re(Phi wbar abar), Re(Phi wbar ubar)', zero(Re(Ph*wb*zab) - w2_*(3*na + ru + sg - sg**2)) and zero(Re(Ph*wb*zub) - w2_*(2*ru - nu + sg**2/2 - zd)))
zz = [zn*zab, zn*zub, Ph, w_*za, w_*zu]
Qt = sum(Q8[i, j]*Re(zz[i]*cc(zz[j])) for i in range(5) for j in range(5))/8 + n2_*(14*sg**2 + 4*zd) + w2_*(R(15, 4)*sg + zd/2)
report('(16.11) from the structure equations (16.9)', zero(d_(Jc) - Qt))
report('   control: the coefficient 5 of w^2 u in J replaced by 4 is detected', not zero(d_(Jc - w_**2*zu) - Qt))

# ---------------------------------------------------------------- the second Killing field
Z = (-pf[1]/V, pf[0]/V)                                                            # covector V^{-1} J dpsi on B
xi = (-a*Z[1]/E2, Z[0]/E2, Z[1]/E2)                                                # horizontal lift
gxi = [[val(sp.diff(Z[j], z)) for j in range(2)] for z in (x, y)]                    # nabla_i xi_j at the point (ds = 0 there)
half = (Dpsi - S)/2                                                                # (D - 2S)/2, since Dpsi = D - S
JN = ((-n2, n1), (n1, n2))                                                          # J_jk N_ik
Jg = ((0, 1), (-1, 0))                                                              # J_jk g_ik = J_ji
Ju = [[(-p2*(u1, u2)[i], p1*(u1, u2)[i])[j] - (-u2*(p1, p2)[i], u1*(p1, p2)[i])[j] for j in range(2)] for i in range(2)]   # J_jk (u_i p_k - p_i u_k)
report('(16.17) gradient of xi (for general N, omega)',
       all(sp.cancel(gxi[i][j] - (JN[i][j] + half*Jg[i][j] - Ju[i][j]/2)/V0) == 0 for i in range(2) for j in range(2)))
Lg = [[sum(xi[i]*sp.diff(g[m, n], co[i]) + g[i, n]*sp.diff(xi[i], co[m]) + g[m, i]*sp.diff(xi[i], co[n]) for i in range(3)) for n in range(3)] for m in range(3)]
Lv = {(m, n): val(Lg[m][n]) for m in range(3) for n in range(m, 3)}
report('16.5: Lie derivative of gamma along the horizontal lift of xi: horizontal part = (2 J N - omega g)/V',
       sp.cancel(Lv[(1, 1)] + (2*n2 + om)/V0) == 0 and sp.cancel(Lv[(2, 2)] - (2*n2 - om)/V0) == 0 and sp.cancel(Lv[(1, 2)] - 2*n1/V0) == 0)
report('16.5: its KK part = 2 V xi(V) = 2 V omega, its mixed part = V^2 iota_xi d eta',
       sp.cancel(Lv[(0, 0)] - 2*V0*om) == 0 and sp.cancel(Lv[(0, 1)] + V0**2*tk[t0]*p1/V0) == 0 and sp.cancel(Lv[(0, 2)] + V0**2*tk[t0]*p2/V0) == 0)

# ---------------------------------------------------------------- the 2009 family: N = 0, omega = 0, P = b + 1/b, Y = 4 b^4
b, z = sp.symbols('b z', positive=True)
Xz = (b - z)*(z - 1/b)/z**2
Vz = 2*b**2*sp.sqrt((b - z)/(z*(b**2 - 1)))
pz = sp.sqrt(Xz)                                                                    # d psi / d(arc length)
uz = pz*sp.diff(sp.log(Vz), z)
pzz = pz*sp.diff(pz, z)
W = 2*b**2*sp.sqrt((z - 1/b)/(z*(1 - b**-2)))*R(1, 1)
report('family: P = b + 1/b, Y = 4 b^4', sp.simplify(z*(Xz + 1) + 1/z - b - 1/b) == 0 and sp.simplify(Vz**2*(1 + 4*z**4*uz**2) - 4*b**4) == 0)
wz = pz*sp.diff(sp.log(W), z)
report('family: equations on B (metric dl^2 + W^2 dtheta^2) and N = 0 (psi_ll - psi_l W_l/W = psi_l V_l/V)',
       sp.simplify(pzz + pz*wz + pz*uz - (-1 + z**-2 - Xz)/z) == 0 and sp.simplify(pzz - pz*wz - pz*uz) == 0)

# ---------------------------------------------------------------- the 2009 family with a general Killing field K = p d_phi1 + q d_phi2
xx, aa, pp, qq = sp.symbols('x a p q', positive=True)
psx = aa*xx + (1 - xx)/aa
g11, g22, gxx = 4*aa**3*(1 - xx)/psx, 4*xx/(aa**3*psx), psx**2/(xx*(1 - xx))                          # metric of Section 4 for E = 1, Gamma_+ = a^2, Gamma_- = 1/a^2
V2 = pp**2*g11 + qq**2*g22
l_ = sp.sqrt(sp.simplify(1/gxx))                                                                    # d/dl = l_ d/dx, l the arc length on B
pl, ul = l_*sp.diff(psx, xx), l_*sp.diff(V2, xx)/(2*V2)
W2 = sp.simplify(g11*g22*(1)/V2)                                                                    # length^2 of the second circle in B: (det of the torus metric)/V^2, up to a constant factor
report('family, general K: N = 0, i.e. psi_ll - psi_l W_l/W = psi_l V_l/V', sp.simplify(l_*sp.diff(pl, xx) - pl*l_*sp.diff(W2, xx)/(2*W2) - pl*ul) == 0)

print('ALL OK' if ok else 'SOMETHING IS WRONG')
sys.exit(0 if ok else 1)
