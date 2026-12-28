"""Exact checks for Theorem 5 (section 3.6): m = 2, mu = 1. Usage: python3 check_minprinciple.py   (about 20 s)

Everything is computed from (E_2) for g = e^{2a}(dx^2+dy^2) + e^{2n} dtheta^2, u = e^L, with a, n, L functions of x, y; no Bochner formula is assumed.
Notation: Z = u <dN,du>/N = u^2 <dn,dL>, A = |du|^2, Y = u^2 |dn|^2, Lop f = Lap_g f + 2 <dL, df>, Q = u N^{1/2} Z.
 (1) lambda = 0: identity (3.10) at points with dQ = 0 and Y - 4Z + 4A != 0.
 (2) lambda = 0: identity (3.9), Lap_g T = 2 |Hess_g u|^2 + 2 (T + T^2)/u^2 for T = A - 1.
 (2b) lambda >= 0: identity (3.15), Lap_g T = 2 |Hess_g u + (lam/4) u g|^2 + 2 (T + T^2)/u^2 for T = A + lam u^2/4 - 1 (used in 3.7).
 (3) lambda = 0: (3.14), the consequences of d kappa = 0 where dL != 0  (e1 = grad L/|grad L|).
 (4) the cone has A = Z = 1/3.
 (5) lambda > 0 (only for the remark): the value of u^2 Lop(Q)/(u N^{1/2}) at a point with dQ = 0 and Z = 0.
"""
import sympy as sp, time
t0 = time.time(); ok = True
x, y, th = sp.symbols('x y theta', real=True); lam = sp.Symbol('lam', real=True)
a, n, L = [sp.Function(f)(x, y) for f in ('a', 'n', 'L')]
X = [x, y, th]; g = sp.diag(sp.exp(2*a), sp.exp(2*a), sp.exp(2*n)); gi = g.inv(); u = sp.exp(L)
G = [[[sum(gi[i, l]*(sp.diff(g[l, j], X[k])+sp.diff(g[l, k], X[j])-sp.diff(g[j, k], X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
def ric(j, k):
    return sp.expand(sum(sp.diff(G[i][j][k], X[i])-sp.diff(G[i][j][i], X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(3)) for i in range(3)))
def hess(f, j, k): return sp.diff(f, X[j], X[k])-sum(G[i][j][k]*sp.diff(f, X[i]) for i in range(3))
def E(j, k): return sp.expand(sp.simplify((u*(ric(j, k)-lam*g[j, k])-2*hess(u, j, k))/u))          # (E_2)
def lap(f): return sp.exp(-2*a)*(sp.diff(f, x, 2)+sp.diff(f, y, 2)+sp.diff(n, x)*sp.diff(f, x)+sp.diff(n, y)*sp.diff(f, y))
def dot(f, k): return sp.exp(-2*a)*(sp.diff(f, x)*sp.diff(k, x)+sp.diff(f, y)*sp.diff(k, y))
def report(name, r):
    global ok; z = sp.simplify(r) == 0; ok = ok and z; print(name, 'residual', sp.simplify(r))
report('Laplacian used below = trace of the Hessian:', sum(gi[i, i]*hess(L, i, i) for i in range(3))-lap(L))
mu = sp.expand(sp.simplify(u*lap(u)+dot(u, u)+lam*u**2))                                             # (1.1), set equal to 1
eq = [E(0, 1), E(0, 0)-E(1, 1), sp.expand(E(2, 2)*sp.exp(2*a-2*n)), E(0, 0)+E(1, 1), sp.expand((mu-1)*sp.exp(2*a-2*L))]
names = {}
def sym(f, i, j): return names.setdefault((f, i, j), sp.Symbol('%s_%d%d' % (f, i, j), real=True))
def tosym(e):                       # derivatives -> independent symbols (jets)
    e = sp.expand(e.doit()); rep = []
    for D in e.atoms(sp.Derivative):
        c = {x: 0, y: 0}
        for v, k in D.variable_count: c[v] += k
        rep.append((D, sym(D.expr.func.__name__, c[x], c[y])))
    return e.xreplace(dict(rep)).xreplace({a: sym('a', 0, 0), n: sym('n', 0, 0), L: sym('L', 0, 0)})
# the equations fix n_xx, n_yy, n_xy, a_xx, L_yy; the first derivatives of the n- and L-equation fix the third-order terms that occur in Lap <dn,dL>
sol2 = sp.solve([tosym(e) for e in eq], [sym('n', 2, 0), sym('n', 0, 2), sym('n', 1, 1), sym('a', 2, 0), sym('L', 0, 2)], dict=True)[0]
sol3 = sp.solve([tosym(sp.diff(e, v)) for e in (eq[2], eq[4]) for v in (x, y)], [sym('n', 3, 0), sym('n', 0, 3), sym('L', 3, 0), sym('L', 0, 3)], dict=True)[0]
def onshell(e):
    e = sp.expand(tosym(sp.expand(sp.simplify(e))).xreplace(sol3)); e = sp.expand(e.subs(sol2)); return sp.expand(e.subs(sol2))
Z = sp.exp(2*L)*dot(n, L); W = sp.exp(L+n/2); Q = W*Z
LQ = onshell(sp.exp(2*L)*(lap(Q)+2*dot(L, Q))/W); dQ = [onshell(sp.diff(Q, v)/W) for v in (x, y)]
free = {sym('n', 1, 0), sym('n', 0, 1), sym('L', 1, 0), sym('L', 0, 1), sym('L', 2, 0), sym('L', 1, 1), sym('L', 0, 0), sym('a', 0, 0), sym('a', 1, 0), sym('a', 0, 1), lam}
print('jets that should have dropped out:', LQ.free_symbols-free); ok = ok and not (LQ.free_symbols-free)
crit = sp.solve(dQ, [sym('L', 2, 0), sym('L', 1, 1)], dict=True)[0]; val = sp.together(LQ.subs(crit))
As, Ys, Zs = [tosym(e) for e in (sp.exp(2*L)*dot(L, L), sp.exp(2*L)*dot(n, n), Z)]; Lam = lam*sp.exp(2*sym('L', 0, 0))
def residual(d): return sp.expand(sp.fraction(sp.together(d))[0])
claim = -(8*Zs**2-12*Zs**3-9*Ys*Zs+12*Ys*Zs**2-sp.Rational(3, 4)*Ys**2*Zs+2*(1-As)*Ys)/(Ys-4*Zs+4*As)
report('(1) identity (3.10), lambda = 0:', residual(val.subs(lam, 0)-claim))
# (2)
T = dot(u, u)-1; H2 = sum(gi[i, i]*gi[j, j]*hess(u, i, j)**2 for i in range(3) for j in range(3))
report('(2) |du|^2 identity, lambda = 0:', residual(onshell(lap(T)-2*H2-2*(T+T**2)/u**2).subs(lam, 0)))
Tl = dot(u, u)+lam*u**2/4-1; Hl = sum(gi[i, i]*gi[j, j]*(hess(u, i, j)+lam*u*g[i, j]/4)**2 for i in range(3) for j in range(3))
report('(2b) the same for lambda >= 0, T = |du|^2 + lam u^2/4 - 1:', residual(onshell(lap(Tl)-2*Hl-2*(Tl+Tl**2)/u**2)))
# (3) frame e1 = grad L/|grad L| for h; h = identity at the point, dL = (l,0), dn = (n1,n2); (3.2) in the metric h/N^2
n1, n2, h11, h12, h22 = sp.symbols('n1 n2 h11 h12 h22', real=True); l, U, N = sp.symbols('l U N', positive=True)
dL = (l, 0); dF = (-n1-2*l, -n2); q = N**2*l**2; S = N**2/U**2; w = N**2*dF[0]*l; dq = (2*q*n1+2*N**2*h11*l, 2*q*n2+2*N**2*h12*l)
dk = [q*dF[i]+dq[i]/2-2*w*dL[i]-S*dL[i] for i in range(2)]
s = sp.solve(dk+[h11+h22-(1/U**2-n1*l-2*l**2)], [h11, h12, h22], dict=True)[0]
report('(3) Hess L(e1,e2):', s[h12]); report('    Hess L(e2,e2) - <dn,dL>:', s[h22]-n1*l); report('    Hess L(e1,e1) - (1/u^2 - 2|dL|^2 - 2<dn,dL>):', s[h11]-(1/U**2-2*l**2-2*n1*l))
# (4) cone u = t/sqrt3, N = t sin(phi)/sqrt3: A = u'^2, Z = u <dN,du>/N = u u' N_t/N
t = sp.Symbol('t', positive=True); uc = t/sp.sqrt(3); report('(4) cone A - 1/3:', sp.diff(uc, t)**2-sp.Rational(1, 3)); report('    cone Z - 1/3:', uc*sp.diff(uc, t)/t-sp.Rational(1, 3))
# (5) Z = 0: put the x axis along dn, so L_x = 0
v0 = sp.together(val.subs({sym('n', 0, 1): 0, sym('L', 1, 0): 0})); c0 = [e.subs({sym('n', 0, 1): 0, sym('L', 1, 0): 0}) for e in (As, Ys)]
report('(5) lambda > 0, value at Z = 0 is -(2-2A-lam u^2)(2A lam u^2+(1-lam u^2)Y)/(Y+4A):', residual(v0+(2-2*c0[0]-Lam)*(2*c0[0]*Lam+(1-Lam)*c0[1])/(c0[1]+4*c0[0])))
print('ALL ZERO' if ok else 'NONZERO', ' (%.0f s)' % (time.time()-t0))
raise SystemExit(0 if ok else 1)
