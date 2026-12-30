"""Referee R1: analytic ingredients of Lemma 4.5.
 (a) G_ij = -delta_ij/(4 pi |y|) + d_i d_j |y| /(16 pi) is a fundamental solution of P_fl = Delta + grad div (unit flux);
 (b) in isotropic Cartesian coordinates the coefficients of P_S - P_fl at orders 2,1,0 are O(1/|y|), O(1/|y|^2), O(1/|y|^3);
 (c) P_S(xi)=div(L_xi g_S) maps static 1-forms to static 1-forms."""
import sympy as sp, mpmath as mp
y = sp.symbols('y1:4', real=True); R = sp.sqrt(sum(t*t for t in y))
Gm = sp.Matrix(3, 3, lambda i, j: -sp.KroneckerDelta(i, j)/(4*sp.pi*R)+sp.diff(R, y[i], y[j])/(16*sp.pi))
Pfl = lambda xi: [sum(sp.diff(xi[i], y[k], 2) for k in range(3))+sp.diff(sum(sp.diff(xi[k], y[k]) for k in range(3)), y[i]) for i in range(3)]
pt = {y[0]: sp.Rational(2, 3), y[1]: sp.Rational(-1, 5), y[2]: sp.Rational(7, 4)}
print('(a) P_fl G at a rational point:', [sp.simplify(z.subs(pt)) for j in range(3) for z in Pfl([Gm[i, j] for i in range(3)])], flush=True)
# flux by product quadrature (exact for polynomials on the sphere)
import numpy as np
xg, wg = np.polynomial.legendre.leggauss(12); ph = 2*np.pi*(np.arange(24)+.5)/24
F = np.zeros((3, 3))
tr = [[sum((sp.diff(Gm[j, k], y[i])+sp.diff(Gm[i, k], y[j]))*y[i] for i in range(3)) for k in range(3)] for j in range(3)]
fn = sp.lambdify(y, tr, 'numpy')
for c, w in zip(xg, wg):
    for p in ph:
        s = np.sqrt(1-c*c); F += w*(2*np.pi/24)*np.array(fn(s*np.cos(p), s*np.sin(p), c), float)
print('    flux matrix through |y|=1:', np.round(F, 12).tolist(), flush=True)
# (b),(c): write P_S in terms of N, U: metric N^2 dtau^2 + U (dy)^2,  static 1-form
X = (sp.Symbol('tau', real=True),)+tuple(y)
N2 = ((1-1/(2*R))/(1+1/(2*R)))**2; U4 = (1+1/(2*R))**4
g = [N2, U4, U4, U4]
def Gam(c, i, j):
    s = 0
    if c == i: s += sp.diff(g[c], X[j])
    if c == j: s += sp.diff(g[c], X[i])
    if i == j: s -= sp.diff(g[i], X[c])
    return s/(2*g[c])
GG = [[[Gam(c, i, j) for j in range(4)] for i in range(4)] for c in range(4)]
xi = [sp.Integer(0)]+[sp.Function('x%d' % i)(*y) for i in range(1, 4)]
cov = [[sp.diff(xi[j], X[i])-sum(GG[c][i][j]*xi[c] for c in range(4)) for j in range(4)] for i in range(4)]
K = [[cov[i][j]+cov[j][i] for j in range(4)] for i in range(4)]
div = [sum((sp.diff(K[i][j], X[i])-sum(GG[c][i][i]*K[c][j]+GG[c][i][j]*K[i][c] for c in range(4)))/g[i] for i in range(4)) for j in range(4)]
print('(c) tau component of P_S(xi):', sp.simplify(div[0]), flush=True)
flat = Pfl(xi[1:])
rep = {}
for i in range(1, 4):
    for p in range(3):
        for q in range(p, 3): rep[xi[i].diff(y[p], y[q])] = sp.Symbol('D2_%d_%d%d' % (i, p, q))
rep1 = {xi[i].diff(y[p]): sp.Symbol('D1_%d_%d' % (i, p)) for i in range(1, 4) for p in range(3)}
rep0 = {xi[i]: sp.Symbol('D0_%d' % i) for i in range(1, 4)}
exps = {0: [], 1: [], 2: []}
for j in range(3):
    e = (div[j+1]-flat[j]).doit().subs(rep).subs(rep1).subs(rep0)
    for o, d in ((0, rep0), (1, rep1), (2, rep)):
        for s in d.values():
            c = sp.lambdify(y, sp.diff(e, s), 'mpmath')
            mp.mp.dps = 40
            v = [abs(c(*(lam*mp.mpf(t) for t in (mp.mpf('0.36'), mp.mpf('0.48'), mp.mpf('0.8'))))) for lam in (mp.mpf(10)**4, mp.mpf(10)**5)]
            if v[0] > mp.mpf(10)**(-30): exps[o].append(float(mp.log10(v[1]/v[0])))
print('(b) decay exponents of the coefficients of P_S-P_fl at orders 2,1,0 (slowest):', [round(max(exps[o]), 3) for o in (2, 1, 0)], '(claimed -1,-2,-3)')
