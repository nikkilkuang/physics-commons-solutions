# Independent check (reviewer-written) of identity (3.10) in solution.md 3.6 (Theorem 5), and of the
# lambda > 0 remark, by jet elimination.  Unlike the run's check_minprinciple.py this script:
#  - uses the warped-product formulas for g = h + N^2 dtheta^2 (Ric, Hess, Laplacian) instead of 3D Christoffels,
#  - works with N and u themselves (not logs),
#  - imposes ALL equations (D-part, theta-theta part, (1.1)) and ALL their first derivatives, solved by linsolve,
#  - keeps the conformal factor A, dA, Hess A at the point fully general.
import sympy as sp, itertools, sys, time
t0 = time.time()
x, y = sp.symbols('x y', real=True)
lam = sp.Symbol('lam', real=True)
A, N, u = [sp.Function(s)(x, y) for s in ('A', 'N', 'u')]
X = (x, y)
e2A = sp.exp(2*A)
# Christoffel symbols of h = e^{2A}(dx^2 + dy^2)
Ax, Ay = sp.diff(A, x), sp.diff(A, y)
Gam = {(0, 0, 0): Ax, (0, 0, 1): Ay, (0, 1, 1): -Ax, (1, 0, 0): -Ay, (1, 0, 1): Ax, (1, 1, 1): Ay}
def G(k, i, j):
    i, j = min(i, j), max(i, j)
    return Gam[(k, i, j)]
def hessh(f, i, j): return sp.diff(f, X[i], X[j]) - sum(G(k, i, j)*sp.diff(f, X[k]) for k in range(2))
def laph(f): return sp.exp(-2*A)*(sp.diff(f, x, 2) + sp.diff(f, y, 2))
def doth(f, k): return sp.exp(-2*A)*(sp.diff(f, x)*sp.diff(k, x) + sp.diff(f, y)*sp.diff(k, y))
Kh = -sp.exp(-2*A)*(sp.diff(A, x, 2) + sp.diff(A, y, 2))
hmat = [[e2A, 0], [0, e2A]]
# (E_2): u(Ric_g - lam g) = 2 Hess_g u, warped product with 1-dim fibre
eqs = []
for (i, j) in ((0, 0), (0, 1), (1, 1)):
    eqs.append(u*(Kh*hmat[i][j] - hessh(N, i, j)/N - lam*hmat[i][j]) - 2*hessh(u, i, j))
eqs.append(u*(-N*laph(N) - lam*N**2) - 2*N*doth(N, u))          # theta-theta
lapg = lambda f: laph(f) + doth(N, f)/N                           # Laplacian of g on theta-invariant f
eqs.append(u*lapg(u) + doth(u, u) + lam*u**2 - 1)                 # (1.1) with mu = 1
# jets
J = {}
def jet(fn, a, b):
    return J.setdefault((fn, a, b), sp.Symbol('%s%d%d' % (fn, a, b), real=True))
def tojet(e):
    e = e.doit()
    rep = {}
    for D in e.atoms(sp.Derivative):
        c = {x: 0, y: 0}
        for v, k in D.variable_count: c[v] += k
        rep[D] = jet(D.expr.func.__name__, c[x], c[y])
    e = e.xreplace(rep)
    return e.xreplace({A: jet('A', 0, 0), N: jet('N', 0, 0), u: jet('u', 0, 0)})
def jets_of_order(k): return [jet(f, a, k - a) for f in ('A', 'N', 'u') for a in range(k + 1)]
E0 = [sp.expand(tojet(e)) for e in eqs]
E1 = [sp.expand(tojet(sp.diff(e, v))) for e in eqs for v in X]
o2, o3 = jets_of_order(2), jets_of_order(3)
s2 = sp.linsolve(E0, o2)
assert s2 != sp.EmptySet, 'second-order system inconsistent'
s2 = dict(zip(o2, list(s2)[0]))
free2 = sorted({s for v in s2.values() for s in v.free_symbols} & set(o2), key=str)
print('second-order jets left free:', free2)
E1s = [sp.together(e.xreplace(s2)) for e in E1]
E1s = [sp.expand(sp.fraction(e)[0]) for e in E1s]
s3 = sp.linsolve(E1s, o3)
assert s3 != sp.EmptySet, 'third-order system inconsistent'
s3 = dict(zip(o3, list(s3)[0]))
free3 = sorted({s for v in s3.values() for s in v.free_symbols} & set(o3), key=str)
print('third-order jets left free:', free3, ' (%.0f s)' % (time.time() - t0))
def onshell(e):
    e = tojet(e)
    e = e.xreplace(s3)
    e = e.xreplace(s2)
    return sp.together(e)
n, L = sp.log(N), sp.log(u)
Zf = u**2*doth(n, L); Af = doth(u, u); Yf = u**2*doth(n, n)
Q = u*sp.sqrt(N)*Zf
LQ = lapg(Q) + 2*doth(L, Q)
lhs = onshell(u**2*LQ/(u*sp.sqrt(N)))
dQ = [onshell(sp.diff(Q, v)) for v in X]
print('jets in u^2 LQ/(uN^1/2) before dQ = 0:', sorted(lhs.free_symbols & (set(o2) | set(o3)), key=str))
# impose dQ = 0 (linear in the free second-order jets)
cand = [s for s in free2 if any(sp.diff(d, s) != 0 for d in dQ)]
print('second-order jets that occur in dQ:', cand)
crit = None
for pair in itertools.combinations(cand, 2):
    try:
        sol = sp.solve(dQ, list(pair), dict=True)
    except Exception:
        continue
    if sol:
        crit = sol[0]; break
assert crit is not None
val = sp.factor(sp.together(lhs.xreplace(crit)))
left = sorted(val.free_symbols & (set(o2) | set(o3)), key=str)
print('jets left after dQ = 0 (must be none):', left)
Aj, Yj, Zj = [tojet(e) for e in (Af, Yf, Zf)]
claim = -(8*Zj**2 - 12*Zj**3 - 9*Yj*Zj + 12*Yj*Zj**2 - sp.Rational(3, 4)*Yj**2*Zj + 2*(1 - Aj)*Yj)/(Yj - 4*Zj + 4*Aj)
r1 = sp.simplify(sp.fraction(sp.together(val.subs(lam, 0) - claim))[0])
print('(3.10), lambda = 0, residual:', r1)
# denominator check: u^2 |zeta|^2 = Y - 4Z + 4A
zeta2 = tojet(u**2*doth(n - 2*L, n - 2*L))
print('u^2|zeta|^2 - (Y - 4Z + 4A):', sp.simplify(zeta2 - (Yj - 4*Zj + 4*Aj)))
# lambda > 0 remark: at dQ = 0 and Z = 0.  Rotate so that dn is along x: n01 = 0, then Z = 0 means L10 = 0, i.e. u10 = 0, N01 = 0
v0 = sp.together(val.xreplace({jet('N', 0, 1): 0, jet('u', 1, 0): 0}))
Aj0, Yj0 = [e.xreplace({jet('N', 0, 1): 0, jet('u', 1, 0): 0}) for e in (Aj, Yj)]
Lam = lam*jet('u', 0, 0)**2
rem = -(2 - 2*Aj0 - Lam)*(2*Aj0*Lam + (1 - Lam)*Yj0)/(Yj0 + 4*Aj0)
r2 = sp.simplify(sp.fraction(sp.together(v0 - rem))[0])
print('lambda > 0 remark (Z = 0), residual:', r2)
ok = (r1 == 0) and (r2 == 0) and not left
print('INDEPENDENT CHECK', 'OK' if ok else 'FAILED', ' (%.0f s)' % (time.time() - t0))
sys.exit(0 if ok else 1)
