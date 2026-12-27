"""Checks of Appendix A of proof.md (PC-3937, revision 1): the end-approximation estimates of Part II, Section 3.

Written in revision 1, after the AI verification report on the issue, by a review agent (Claude Code, Claude Opus 5.5),
not by the solver. It shares no code with the run. It checks identities, constants and examples that Appendix A uses,
with SymPy and mpmath (and one finite-difference toy example with numpy/scipy). It is not part of the proof.

Run:  python3 -I check_appendix_a.py      (exit 0 = all checks passed; about half a minute)
"""
import math
import random
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.linalg import solve_banded

N_OK, N_FAIL = 0, 0


def check(label, ok, info=''):
    global N_OK, N_FAIL
    if ok:
        N_OK += 1
    else:
        N_FAIL += 1
    print(('ok    ' if ok else 'FAIL  ') + label + (('  [' + info + ']') if info else ''))


# ---------------------------------------------------------------------------------------------- tensor calculus
r, x, y = sp.symbols('r x y', positive=True)
X = (r, x, y)
n = 3
SIGMA = {1: sp.sin(x), 0: sp.Integer(1), -1: sp.sinh(x)}   # hat g = dx^2 + sigma(x)^2 dy^2, Gauss curvature k


def background(k):
    b = sp.diag(1 / (r**2 + k), r**2, r**2 * SIGMA[k]**2)
    return b, b.inv()


def christoffel(g, gi):
    """Gam[a][b][c] = Gamma^a_{bc} of the metric g (inverse gi)."""
    dg = [[[sp.diff(g[i, j], X[c]) for c in range(n)] for j in range(n)] for i in range(n)]
    return [[[sp.simplify(sum(gi[a, l] * (dg[l][bb][c] + dg[l][c][bb] - dg[bb][c][l]) for l in range(n)) / 2)
              for c in range(n)] for bb in range(n)] for a in range(n)]


def hess(f, G):
    return sp.Matrix(n, n, lambda c, d: sp.diff(f, X[c], X[d]) - sum(G[a][c][d] * sp.diff(f, X[a]) for a in range(n)))


def lap(f, gi, G):
    H = hess(f, G)
    return sum(gi[c, d] * H[c, d] for c in range(n) for d in range(n))


def cov1(e, G):
    """De[c][a][b] = nabla_c e_ab."""
    return [[[sp.diff(e[a, bb], X[c]) - sum(G[d][c][a] * e[d, bb] + G[d][c][bb] * e[a, d] for d in range(n))
              for bb in range(n)] for a in range(n)] for c in range(n)]


def cov2(De, G):
    """DDe[d][c][a][b] = nabla_d nabla_c e_ab."""
    return [[[[sp.diff(De[c][a][bb], X[d])
               - sum(G[f][d][c] * De[f][a][bb] + G[f][d][a] * De[c][f][bb] + G[f][d][bb] * De[c][a][f]
                     for f in range(n))
               for bb in range(n)] for a in range(n)] for c in range(n)] for d in range(n)]


def linear_scalar(e, gi, G):
    """(DR)_b e = div div e - Lap tr e + 2 tr e  (Ric_b = -2b), from covariant derivatives."""
    De = cov1(e, G)
    DDe = cov2(De, G)
    divdiv = sum(gi[a, c] * gi[bb, d] * DDe[c][d][a][bb] for a in range(n) for bb in range(n)
                 for c in range(n) for d in range(n))
    tr = sum(gi[a, bb] * e[a, bb] for a in range(n) for bb in range(n))
    return divdiv - lap(tr, gi, G) + 2 * tr, De, tr


def scalar_first_order(b, gi, G, e):
    """Exact t-coefficient of R(b + t e), from the coordinate formula R = g^{ij}(d_k G^k_ij - d_j G^k_ik + GG - GG)."""
    gi1 = -gi * e * gi
    db = [[[sp.diff(b[i, j], X[c]) for c in range(n)] for j in range(n)] for i in range(n)]
    de = [[[sp.diff(e[i, j], X[c]) for c in range(n)] for j in range(n)] for i in range(n)]
    G1 = [[[sum(gi1[a, l] * (db[l][bb][c] + db[l][c][bb] - db[bb][c][l])
                + gi[a, l] * (de[l][bb][c] + de[l][c][bb] - de[bb][c][l]) for l in range(n)) / 2
            for c in range(n)] for bb in range(n)] for a in range(n)]

    def ric(GA, GB, GC):   # d_k GA^k_ij - d_j GA^k_ik + GB^k_kl GC^l_ij - GB^k_jl GC^l_ik
        return sp.Matrix(n, n, lambda i, j: sum(sp.diff(GA[kk][i][j], X[kk]) - sp.diff(GA[kk][i][kk], X[j])
                                                for kk in range(n))
                         + sum(GB[kk][kk][l] * GC[l][i][j] - GB[kk][j][l] * GC[l][i][kk]
                               for kk in range(n) for l in range(n)))
    zero = [[[0] * n for _ in range(n)] for _ in range(n)]
    Ric0 = ric(G, G, G)
    Ric1 = ric(G1, G1, G) + ric(zero, G, G1)
    return (sum(gi1[i, j] * Ric0[i, j] + gi[i, j] * Ric1[i, j] for i in range(n) for j in range(n)),
            sum(gi[i, j] * Ric0[i, j] for i in range(n) for j in range(n)), Ric0)


def riemann_down(g, G):
    """R_{abcd} = g_ae R^e_{bcd}, with R^a_{bcd} = d_c G^a_db - d_d G^a_cb + G^a_ce G^e_db - G^a_de G^e_cb."""
    Rup = [[[[sp.diff(G[a][d][bb], X[c]) - sp.diff(G[a][c][bb], X[d])
              + sum(G[a][c][e] * G[e][d][bb] - G[a][d][e] * G[e][c][bb] for e in range(n))
              for d in range(n)] for c in range(n)] for bb in range(n)] for a in range(n)]
    return [[[[sp.simplify(sum(g[a, e] * Rup[e][bb][c][d] for e in range(n)))
               for d in range(n)] for c in range(n)] for bb in range(n)] for a in range(n)]


mp.mp.dps = 40
PTS = [(sp.Rational(7, 2), sp.Rational(3, 5), sp.Rational(-2, 7)), (sp.Rational(11, 3), sp.Rational(6, 5), sp.Rational(1, 3)),
       (sp.Rational(29, 4), sp.Rational(-4, 9), sp.Rational(5, 2))]


def numeric_zero(expr, tol=1e-28):
    worst = 0
    for p in PTS:
        v = abs(sp.N(expr.subs(dict(zip(X, p))), 40))
        worst = max(worst, float(v))
    return worst < tol, worst


def test_tensor(k):
    """A symmetric test perturbation with all six components nonzero, nonradial (no meaning beyond being generic)."""
    E = sp.zeros(n, n)
    E[0, 0] = (1 + x * y) / r**5
    E[0, 1] = E[1, 0] = sp.cos(y) / r**2 + x**2 / r**3
    E[0, 2] = E[2, 0] = y * sp.sin(x + y) / r
    E[1, 1] = (x - y**2) * r**0 / r**1
    E[1, 2] = E[2, 1] = sp.exp(x - y) * r**(-sp.Rational(1, 2))
    E[2, 2] = (2 + sp.cos(x * y)) * r**(-sp.Rational(3, 2)) * (1 + k * x**2)
    return E


# ------------------------------------------------------------------------- A0: background, radial formulas, charts
print('A0. Background b = dr^2/(r^2+k) + r^2 hat g, radial formulas and charts')
beta, s_, k_, L = sp.symbols('beta s k L', real=True)
f = sp.Function('f')
BG = {}
for k in (1, 0, -1):
    b, gi = background(k)
    G = christoffel(b, gi)
    BG[k] = (b, gi, G)
    Rd = riemann_down(b, G)
    resid = [numeric_zero(Rd[a][bb][c][d] + (b[a, c] * b[bb, d] - b[a, d] * b[bb, c]))
             for a in range(n) for bb in range(n) for c in range(n) for d in range(n)]
    check('k=%2d: b has constant sectional curvature -1 (R_abcd = -(b_ac b_bd - b_ad b_bc)), so Ric_b = -2b, R_b = -6' % k,
          all(q[0] for q in resid), 'max residual %.1e at 3 points' % max(q[1] for q in resid))
    V = sp.sqrt(r**2 + k)
    lapf = sp.simplify(lap(f(r), gi, G) - ((r**2 + k) * f(r).diff(r, 2) + (3 * r + 2 * k / r) * f(r).diff(r)))
    check('k=%2d: Lap_b f(r) = (r^2+k) f\'\' + (3r + 2k/r) f\'  (A0.1)' % k, lapf == 0)
    bar = sp.simplify((-8 * lap(r**(-beta), gi, G) + 24 * r**(-beta)) / (8 * r**(-beta))
                      - (3 + 2 * beta - beta**2 - k * beta * (beta - 1) / r**2))
    check('k=%2d: (-8 Lap_b + 24) r^-beta = 8 r^-beta (3 + 2beta - beta^2 - k beta(beta-1)/r^2)  (A0.1, A2)' % k, bar == 0)
    HV = hess(V, G)
    check('k=%2d: Hess_b V_b = V_b b and Lap_b V_b = 3 V_b, V_b = sqrt(r^2+k)  (A0.2, A5(b))' % k,
          all(sp.simplify(HV[i, j] - V * b[i, j]) == 0 for i in range(n) for j in range(n))
          and sp.simplify(lap(V, gi, G) - 3 * V) == 0)
    Hr = hess(r, G)
    # b-orthonormal components of Hess r: diag(r, V^2/r, V^2/r); |dr|_b = V
    comps = [sp.simplify(Hr[0, 0] * (r**2 + k)), sp.simplify(Hr[1, 1] / r**2), sp.simplify(Hr[2, 2] / (r**2 * SIGMA[k]**2))]
    check('k=%2d: Hess_b r = diag(r, V^2/r, V^2/r) in a b-orthonormal frame, |dr|_b = V_b  (A1(a))' % k,
          sp.simplify(comps[0] - r) == 0 and sp.simplify(comps[1] - V**2 / r) == 0 and sp.simplify(comps[2] - V**2 / r) == 0
          and all(sp.simplify(Hr[i, j]) == 0 for i in range(n) for j in range(n) if i != j)
          and sp.simplify(gi[0, 0] - V**2) == 0)
    # V_b dvol_b = r^2 dr dA_hat
    check('k=%2d: V_b dvol_b = r^2 dr dA_hatg, i.e. V_b^2 det(b) = r^4 sigma(x)^2  (A4(e), A5(c))' % k,
          sp.simplify(V**2 * b.det() - r**4 * SIGMA[k]**2) == 0)

c_beta = 3 + 2 * beta - beta**2
check('3 + 2beta - beta^2 = (3 - beta)(1 + beta) > 0 for -1 < beta < 3', sp.expand(c_beta - (3 - beta) * (1 + beta)) == 0)
check('on [3/2, 2] the barrier constant decreases from 15/4 to 3, so c_beta = 4(3+2beta-beta^2) >= 12  (A2)',
      c_beta.subs(beta, sp.Rational(3, 2)) == sp.Rational(15, 4) and c_beta.subs(beta, 2) == 3
      and sp.solve(sp.diff(c_beta, beta), beta) == [1])

# A0.3 / A3: radial comparability on balls of radius 2 for r(p) >= 20: s(r) = int dr/V_b
sfun = {1: (mp.asinh, mp.sinh), 0: (mp.log, mp.exp), -1: (mp.acosh, mp.cosh)}
worst_lo, worst_hi = mp.mpf(1), mp.mpf(0)
for k, (S, Sinv) in sfun.items():
    for j in range(0, 121):
        rp = mp.mpf(20) * mp.power(10, mp.mpf(j) / 20)
        lo, hi = Sinv(S(rp) - 2) / rp, Sinv(S(rp) + 2) / rp
        worst_lo, worst_hi = min(worst_lo, lo), max(worst_hi, hi)
check('for r(p) in [20, 2e7] and |s - s(p)| < 2, all k: r/r(p) lies in (1/8, 8)  (A0.3)',
      worst_lo > mp.mpf(1) / 8 and worst_hi < 8, 'min %.4f, max %.4f' % (worst_lo, worst_hi))

# ------------------------------------------------------------------------------- A1: cutoff derivatives are O(1)
print('A1. The cutoff chi = chi_0(r/L): |grad chi|_b and |Hess chi|_b are O(1), not small')
rho = sp.symbols('rho', positive=True)
c1, c2 = sp.symbols('c1 c2', real=True)   # chi_0'(rho), chi_0''(rho)
# b-orthonormal components, with V^2/L^2 = rho^2 + k/L^2, r/L = rho:
grad2 = c1**2 * (rho**2 + k_ / L**2)
H00 = c2 * (rho**2 + k_ / L**2) + c1 * rho
H11 = c1 * (rho**2 + k_ / L**2) / rho
for k in (1, 0, -1):
    b, gi, G = BG[k]
    chi0 = sp.Function('chi0')
    chi = chi0(r / L)
    g2 = sp.simplify(sum(gi[a, c] * sp.diff(chi, X[a]) * sp.diff(chi, X[c]) for a in range(n) for c in range(n)))
    Hc = hess(chi, G)
    sub = {sp.Subs(sp.Derivative(chi0(sp.Symbol('_xi_1')), sp.Symbol('_xi_1')), sp.Symbol('_xi_1'), r / L): c1}
    d1 = sp.diff(chi0(rho), rho).subs(rho, r / L)
    d2 = sp.diff(chi0(rho), rho, 2).subs(rho, r / L)
    rep = lambda ex: sp.simplify(ex.replace(lambda q: q == d2, lambda q: c2).replace(lambda q: q == d1, lambda q: c1)
                                 .subs(r, rho * L))
    ok = (sp.simplify(rep(g2) - grad2.subs(k_, k)) == 0
          and sp.simplify(rep(Hc[0, 0] * (r**2 + k)) - H00.subs(k_, k)) == 0
          and sp.simplify(rep(Hc[1, 1] / r**2) - H11.subs(k_, k)) == 0
          and sp.simplify(rep(Hc[2, 2] / (r**2 * SIGMA[k]**2)) - H11.subs(k_, k)) == 0)
    check('k=%2d: |grad chi|^2 = chi0\'^2 (rho^2 + k/L^2), Hess chi = diag(chi0\'\'(rho^2+k/L^2) + chi0\' rho, '
          'chi0\'(rho^2+k/L^2)/rho [x2]), rho = r/L' % k, ok)


def chi0_num(t):           # smooth step: 1 for t <= 1, 0 for t >= 2
    def psi(z):
        return mp.e**(-1 / z) if z > 0 else mp.mpf(0)
    return psi(2 - t) / (psi(2 - t) + psi(t - 1))


sups = []
for Lv in (10, 100, 10**4):
    sg, sh = 0, 0
    for i in range(1, 400):
        t = 1 + mp.mpf(i) / 400
        d1v, d2v = mp.diff(chi0_num, t, 1), mp.diff(chi0_num, t, 2)
        for k in (1, 0, -1):
            q = t**2 + mp.mpf(k) / Lv**2
            sg = max(sg, abs(d1v) * mp.sqrt(q))
            sh = max(sh, mp.sqrt((d2v * q + d1v * t)**2 + 2 * (d1v * q / t)**2))
    sups.append((Lv, float(sg), float(sh)))
check('sup over L<r<2L of |grad chi|_b and |Hess chi|_b for a fixed smooth profile, L = 10, 100, 1e4: '
      'L-independent to within 1% and of order one',
      all(abs(a[1] - sups[-1][1]) < 1e-2 * sups[-1][1] and abs(a[2] - sups[-1][2]) < 1e-2 * sups[-1][2] for a in sups)
      and sups[-1][1] > 1 and sups[-1][2] > 1, '; '.join('L=%g: %.3f, %.3f' % a for a in sups))

# ---------------------------------------------------------- A1(b), A5(a)-(b): linearization, commutator, divergence
print('A1(b), A5. Linearization (DR)_b, commutator with chi, divergence identity (test perturbations, 3 points each)')
for k in (1, 0, -1):
    b, gi, G = BG[k]
    E = test_tensor(k)
    DRf, De, tr = linear_scalar(E, gi, G)
    R1, R0, Ric0 = scalar_first_order(b, gi, G, E)
    ok, w = numeric_zero(R1 - DRf)
    check('k=%2d: d/dt R(b + t e)|_0 = div div e - Lap tr e + 2 tr e' % k, ok, 'max residual %.1e' % w)
    # commutator [DR, chi] e
    chi = sp.exp(-r / 3) * (1 + r**2) / 5           # a radial test function (any radial function will do)
    DRchi, _, _ = linear_scalar(chi * E, gi, G)
    dive = [sum(gi[c, a] * De[c][a][bb] for c in range(n) for a in range(n)) for bb in range(n)]
    gchi = [sum(gi[a, c] * sp.diff(chi, X[c]) for c in range(n)) for a in range(n)]
    Hc = hess(chi, G)
    comm = (2 * sum(dive[a] * gchi[a] for a in range(n))
            - 2 * sum(gi[a, c] * sp.diff(chi, X[a]) * sp.diff(tr, X[c]) for a in range(n) for c in range(n))
            + sum(gi[a, c] * gi[bb, d] * Hc[a, bb] * E[c, d] for a in range(n) for bb in range(n) for c in range(n)
                  for d in range(n))
            - lap(chi, gi, G) * tr)
    ok, w = numeric_zero(DRchi - chi * DRf - comm)
    check('k=%2d: (DR)(chi e) - chi (DR)e = 2 (div e)(grad chi) - 2<dchi, dtr e> + <Hess chi, e> - (Lap chi) tr e  (A1(b))'
          % k, ok, 'max residual %.1e' % w)
    # divergence identity with V_b, and for k = 1 also with a nonradial static potential
    pots = [('V_b', sp.sqrt(r**2 + k))] + ([('r cos x', r * sp.cos(x))] if k == 1 else [])
    for name, V in pots:
        HV = hess(V, G)
        if name != 'V_b':
            check('k= 1: Hess_b (r cos x) = (r cos x) b (a static potential of hyperbolic space)',
                  all(sp.simplify(HV[i, j] - V * b[i, j]) == 0 for i in range(n) for j in range(n)))
        U = [V * (dive[a] - sp.diff(tr, X[a])) + tr * sp.diff(V, X[a])
             - sum(E[a, bb] * gi[bb, c] * sp.diff(V, X[c]) for bb in range(n) for c in range(n)) for a in range(n)]
        divU = sum(gi[a, bb] * (sp.diff(U[bb], X[a]) - sum(G[c][a][bb] * U[c] for c in range(n)))
                   for a in range(n) for bb in range(n))
        ok, w = numeric_zero(divU - V * DRf)
        check('k=%2d: div_b U_b(V,e) = V (DR)_b e with V = %s, U_b = V(div e - dtr e) + (tr e)dV - e(grad V, .)  (A5(b))'
              % (k, name), ok, 'max residual %.1e' % w)

# ---------------------------------------------------------------- A5(a): the quadratic remainder, random jets
print('A5(a). Quadratic remainder |R_{b+e} + 6 - (DR)_b e| <= C (|e||D^2e| + |De|^2 + |e|^2): random 2-jets')
mp.mp.dps = 90


def R_from_jets(g0, g1, g2):
    gi_ = g0**-1
    dgi = [-gi_ * g1[kk] * gi_ for kk in range(3)]
    Gm = [[[sum(gi_[a, l] * (g1[bb][l, c] + g1[c][l, bb] - g1[l][bb, c]) for l in range(3)) / 2
            for c in range(3)] for bb in range(3)] for a in range(3)]
    dG = [[[[sum(dgi[kk][a, l] * (g1[bb][l, c] + g1[c][l, bb] - g1[l][bb, c])
                 + gi_[a, l] * (g2[kk][bb][l, c] + g2[kk][c][l, bb] - g2[kk][l][bb, c]) for l in range(3)) / 2
             for c in range(3)] for bb in range(3)] for a in range(3)] for kk in range(3)]
    Rs = 0
    for i in range(3):
        for j in range(3):
            t = sum(dG[kk][kk][i][j] - dG[j][kk][i][kk] for kk in range(3))
            t += sum(Gm[kk][kk][l] * Gm[l][i][j] - Gm[kk][j][l] * Gm[l][i][kk] for kk in range(3) for l in range(3))
            Rs += gi_[i, j] * t
    return Rs


# hyperbolic upper half space b = |dX|^2 / X_3^2 at the point (0, 0, 1): its 2-jet
I3 = mp.eye(3)
Z = mp.zeros(3, 3)
b0, b1 = I3, [Z, Z, -2 * I3]
b2 = [[Z, Z, Z], [Z, Z, Z], [Z, Z, 6 * I3]]
check('jet formula reproduces R_b = -6 at (0,0,1) of the upper half space', abs(R_from_jets(b0, b1, b2) + 6) < mp.mpf(10)**-80)
rng = random.Random(3937)


def rand_sym(scale):
    A = mp.matrix(3, 3)
    for i in range(3):
        for j in range(i, 3):
            A[i, j] = A[j, i] = mp.mpf(rng.gauss(0, 1))
    return A * (scale / mp.norm(A))


ratios = {'full': 0, 'no e.D2e': 0, 'no De^2': 0}
for trial in range(240):
    a = mp.mpf(10)**rng.uniform(-6, math.log10(0.3))
    bs = mp.mpf(10)**rng.uniform(-6, 3)
    cs = mp.mpf(10)**rng.uniform(-6, 6)
    if trial < 20:      # make sure the extreme corners are sampled
        a, bs, cs = [(mp.mpf('1e-6'), mp.mpf('1e-6'), mp.mpf('1e6')), (mp.mpf('1e-6'), mp.mpf('1e3'), mp.mpf('1e-6')),
                     (mp.mpf('0.3'), mp.mpf('1e3'), mp.mpf('1e6')), (mp.mpf('0.3'), mp.mpf('1e-6'), mp.mpf('1e-6'))][trial % 4]
    e0 = rand_sym(a)
    e1 = [rand_sym(bs) for _ in range(3)]
    e2 = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(i, 3):
            e2[i][j] = e2[j][i] = rand_sym(cs)

    def Rt(t):
        return R_from_jets(b0 + t * e0, [b1[i] + t * e1[i] for i in range(3)],
                           [[b2[i][j] + t * e2[i][j] for j in range(3)] for i in range(3)])
    tt = mp.mpf(10)**-25
    DRe = (Rt(tt) - Rt(-tt)) / (2 * tt)
    Q = abs(Rt(1) + 6 - DRe)
    ratios['full'] = max(ratios['full'], Q / (a * cs + bs**2 + a**2))
    ratios['no e.D2e'] = max(ratios['no e.D2e'], Q / (bs**2 + a**2))
    ratios['no De^2'] = max(ratios['no De^2'], Q / (a * cs + a**2))
check('240 random 2-jets (|e| in [1e-6, 0.3], |De| in [1e-6, 1e3], |D^2e| in [1e-6, 1e6]): '
      '|Q| / (|e||D^2e| + |De|^2 + |e|^2) stays bounded', ratios['full'] < 50, 'max %.2f' % ratios['full'])
check('the bound is sharp in form: dropping |e||D^2e| or |De|^2 from it fails by many orders of magnitude',
      ratios['no e.D2e'] > 1e8 and ratios['no De^2'] > 1e8,
      'max ratios without them: %.1e, %.1e' % (ratios['no e.D2e'], ratios['no De^2']))

# ------------------------------------------------------------------- A2, A4: constants of the maximum principle
print('A2, A4. Constants of the maximum principle, the barrier and the conformal identity')
dl, uu, C1s, Ls, r1s, al = sp.symbols('delta u C_1 L r_1 alpha', positive=True)
K = dl / (24 - dl)
check('K_L = delta/(24 - delta) solves (24 - delta)K - delta = 0, and delta/12 - K_L = delta(12 - delta)/(12(24 - delta)) >= 0 for delta <= 12',
      sp.simplify((24 - dl) * K - dl) == 0 and sp.simplify(dl / 12 - K - dl * (12 - dl) / (12 * (24 - dl))) == 0)
A = 2**beta * C1s * Ls**(beta - al) / 12
check('barrier amplitude A = 2^beta C_1 L^(beta-alpha)/12: 12 A (2L)^-beta = C_1 L^-alpha, and A r_1^-beta >= C_1 L^-alpha/12 '
      'iff 2L >= r_1', sp.simplify(12 * A * (2 * Ls)**(-beta) - C1s * Ls**(-al)) == 0
      and sp.simplify(A * r1s**(-beta) / (C1s * Ls**(-al) / 12) - (2 * Ls / r1s)**beta) == 0)
cub = 10 + 10 * uu + 5 * uu**2 + uu**3
check('(1+u)^5 - 1 - 5u = u^2 (10 + 10u + 5u^2 + u^3), the cubic is increasing (discriminant of its derivative < 0) '
      'with value 4 at u = -1 and 16.375 at u = 1/2', sp.expand((1 + uu)**5 - 1 - 5 * uu - uu**2 * cub) == 0
      and sp.discriminant(sp.diff(cub, uu), uu) < 0 and cub.subs(uu, -1) == 4 and cub.subs(uu, sp.Rational(1, 2)) == sp.Rational(131, 8))
# (12) from (11): the conformal law R(U^4 g) = U^-5 (-8 Lap U + R U) on b (k = 0, -1) with a nonradial test U
for k in (0, -1):
    b, gi, G = BG[k]
    Ut = 1 + sp.sin(x) * sp.cos(2 * y) / r**3 + 1 / (5 * r**2)
    gt = Ut**4 * b
    git = gt.inv()
    Gt = christoffel(gt, git)
    _, Rt0, _ = scalar_first_order(gt, git, Gt, sp.zeros(3, 3))
    ok, w = numeric_zero(Rt0 - Ut**-5 * (-8 * lap(Ut, gi, G) - 6 * Ut))
    check('k=%2d: R(U^4 b) = U^-5 (-8 Lap_b U + R_b U) for a nonradial test U (the law behind (12))' % k, ok,
          'max residual %.1e' % w)

# -------------------------------------------------------------------------- A5(c): exponent bookkeeping, dyadic sum
print('A5(c), A6. Exponent bookkeeping of the dyadic sum')
T, D, w_ = sp.symbols('T D w', positive=True)
for k in (1, 0, -1):
    vol = w_ * sp.integrate(r**2 / sp.sqrt(r**2 + k), (r, T, 2 * T))
    check('k=%2d: vol_b{T < r < 2T} / (w T^2) -> 3/2 as T -> oo (a shell needs O(T^2) unit balls)' % k,
          sp.limit(vol / (w_ * T**2), T, sp.oo) == sp.Rational(3, 2))
ok = True
for bv in (sp.Rational(8, 5), sp.Rational(7, 4), sp.Rational(19, 10), 2):
    per_ball = T * T**(-2 * bv)           # V_b ~ T times |e|(|D^2e|+...) ~ T^(-2 beta), unit volume
    shell = sp.simplify(per_ball * T**2)  # O(T^2) balls
    ok &= sp.simplify(shell - T**(3 - 2 * bv)) == 0
    tot = sp.summation((2**sp.Symbol('j', integer=True) * D)**(3 - 2 * bv), (sp.Symbol('j', integer=True), 0, sp.oo))
    ok &= sp.simplify(tot - D**(3 - 2 * bv) / (1 - 2**(3 - 2 * bv))) == 0
    ok &= sp.simplify(sp.integrate(r**(2 - 2 * bv), (r, D, sp.oo)) - D**(3 - 2 * bv) / (2 * bv - 3)) == 0
check('for beta = 8/5, 7/4, 19/10, 2: per ball T^(1-2beta), per shell T^(3-2beta), dyadic sum D^(3-2beta)/(1-2^(3-2beta)), '
      'and int_D^oo r^(2-2beta) dr = D^(3-2beta)/(2beta-3)', ok)
check('the tail exponent 3 - 2beta is negative exactly when beta > 3/2, and 3 - 2alpha < 3 - 2beta when beta < alpha',
      sp.solve(3 - 2 * beta < 0, beta) == (sp.Rational(3, 2) < beta) & (beta < sp.oo))

# ------------------------------------------------------------------ A2: a radial toy example of (11) (k = 0, g_L = b)
print('A2. Toy example: radial (11) on the k = 0 background with g_L = b and a bump defect d on L < r < 2L')


def toy(Lv, dmax, betav, shape):
    """-8(u_ss + 2u_s) + (24 + d)u = -d in s = log r on [0, log(400 L)], u_s(0) = 0 (Neumann), u = 0 at the end."""
    s_end = math.log(400 * Lv)
    N = 60000
    h = s_end / N
    s = np.linspace(0.0, s_end, N + 1)
    rr = np.exp(s)
    t = rr / Lv
    bump = np.where((t > 1) & (t < 2), np.exp(-1.0 / np.clip((t - 1) * (2 - t), 1e-300, None) + 4.0), 0.0)
    d = dmax * bump * (np.cos(3 * np.pi * t) if shape == 'oscillating' else 1.0)
    # matrix of -8(u'' + 2u') + (24 + d)u with central differences; Neumann by a ghost point at s = 0
    lo = -8 * (1 / h**2 - 1 / h) * np.ones(N + 1)
    di = (16 / h**2 + 24 + d)
    up = -8 * (1 / h**2 + 1 / h) * np.ones(N + 1)
    ab = np.zeros((3, N + 1))
    ab[0, 1:] = up[:-1]
    ab[1, :] = di
    ab[2, :-1] = lo[1:]
    ab[0, 1] = up[0] + lo[0]                 # ghost u_{-1} = u_1
    ab[1, N], ab[2, N - 1] = 1.0, 0.0        # Dirichlet u_N = 0
    rhs = -d.copy()
    rhs[N] = 0.0
    u = solve_banded((1, 1), ab, rhs)
    K = dmax / (24 - dmax)
    weighted = np.max(np.abs(u) * rr**betav) / (2**betav * dmax * Lv**betav / 12)
    window = (rr > 8 * Lv) & (rr < 20 * Lv)
    r3u = (u * rr**3)[window]
    return np.max(np.abs(u)) / K, weighted, (r3u.max() - r3u.min()) / max(abs(r3u).max(), 1e-300)


res = []
for Lv in (10.0, 100.0, 1000.0):
    for shape in ('bump', 'oscillating'):
        m1, m2, flat = toy(Lv, 1e-3, 1.75, shape)
        res.append((Lv, shape, m1, m2, flat))
check('toy (11), L = 10, 100, 1000, beta = 7/4: sup|u| <= K_L and sup r^beta |u| <= 2^beta delta L^beta/12 (the constants '
      'of A2 with C_1 L^-alpha = delta = sup|d|)', all(q[2] <= 1 and q[3] <= 1 for q in res),
      'largest ratios %.3f and %.3f' % (max(q[2] for q in res), max(q[3] for q in res)))
check('toy (11): beyond 2L the solution is r^-3 times a constant (to 1e-3 on 8L < r < 20L), as (-Lap_b + 3)u = 0 there',
      all(q[4] < 1e-3 for q in res))

print('\n%d checks passed, %d failed' % (N_OK, N_FAIL))
sys.exit(1 if N_FAIL else 0)
