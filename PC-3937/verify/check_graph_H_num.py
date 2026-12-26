# Written by the separate review agent (Claude Code, Claude Opus 5.5) during the deep review of PC-3937, not by the solver.
# Unchanged from the review except for these two comment lines and the pass criterion appended at the end (added during the
# preparation of the submission): the residual must fall by a factor between 8 and 12 per factor 10 in T, i.e. be O(1/T).
# Numeric high-precision check of (13): T^3 (H - 2 - k/T^2) -> (-Lap z - 2k z - 16 F) on the graph s = s_T + z/T.
import sympy as sp, mpmath as mp
mp.mp.dps = 60
s, x, e = sp.symbols('s x e', positive=True)
def H_graph(rfun, G, sT, z, F):
    r = rfun(s); U = 1 + F/r**3
    g = [U**4, U**4*r**2, U**4*r**2*G**2]
    sq = U**6*r**2*G
    grad = [1, -e*sp.diff(z, x), 0]
    up = [grad[i]/g[i] for i in range(3)]
    norm = sp.sqrt(sum(up[i]*grad[i] for i in range(3)))
    H = (sp.diff(sq*up[0]/norm, s) + sp.diff(sq*up[1]/norm, x))/sq
    return H.subs(s, sT + e*z)
z = sp.cos(x) + sp.Rational(1, 3)*sp.sin(2*x)
F = sp.Rational(1, 5) + sp.Rational(1, 7)*sp.cos(x)
cases = [(0, sp.exp, sp.Integer(1), lambda T: sp.log(T)),
         (-1, sp.cosh, sp.cosh(x), lambda T: sp.acosh(T)),
         (1, sp.sinh, sp.sin(x), lambda T: sp.asinh(T))]
for k, rf, G, sTf in cases:
    H = H_graph(rf, G, sTf(1/e), z, F)
    lap = sp.diff(z, x, 2) + sp.diff(G, x)/G*sp.diff(z, x)
    coef = -lap - 2*k*z - 16*F
    fH = sp.lambdify((x, e), H, 'mpmath'); fc = sp.lambdify(x, coef, 'mpmath')
    for xv in [mp.mpf('0.3'), mp.mpf('1.1')]:
        out = []
        for T in [mp.mpf(10)**3, mp.mpf(10)**4, mp.mpf(10)**5]:
            val = (fH(xv, 1/T) - 2 - k/T**2)*T**3
            out.append(mp.nstr(val - fc(xv), 6))
        print('k=%2d x=%s  T^3(H-2-k/T^2) - predicted, T=1e3,1e4,1e5:' % (k, mp.nstr(xv, 2)), out)

# Pass criterion, added during the preparation of the submission (not part of the review's script):
# in every case the residual must be O(1/T), i.e. fall by a factor between 8 and 12 per factor 10 in T.
for k, rf, G, sTf in cases:
    H = H_graph(rf, G, sTf(1/e), z, F)
    lap = sp.diff(z, x, 2) + sp.diff(G, x)/G*sp.diff(z, x)
    coef = -lap - 2*k*z - 16*F
    fH = sp.lambdify((x, e), H, 'mpmath'); fc = sp.lambdify(x, coef, 'mpmath')
    for xv in [mp.mpf('0.3'), mp.mpf('1.1')]:
        res = [abs((fH(xv, 1/T) - 2 - k/T**2)*T**3 - fc(xv)) for T in [mp.mpf(10)**3, mp.mpf(10)**4, mp.mpf(10)**5]]
        assert all(8 < res[i]/res[i + 1] < 12 for i in range(2)) and res[-1] < mp.mpf('1e-3'), (k, xv, res)
print('pass: in all 6 cases the residual is O(1/T), so (13) holds with the stated coefficient')
