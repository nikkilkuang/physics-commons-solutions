"""Theorem 7, exact checks (3.17) and the numbers in 3.8: (1) for g = dt^2 + t^2 gam, u = t v, gam = e^{2a}(dx^2+dy^2), v = v(x,y): u Ric - 2 Hess u and mu - 1 are t^k times the two sides of (3.17);
(2) first integral of 2 f f'' + f'^2 + 3 f^2 = 1 and the algebra v1 v2 = 1/3, v1 = v2; (3) flat solution u = s sin(psi) and its metric on R x W; (4) volume ratio 2/3; (5) sine-cone: lambda = 4, mu = 1;
(7) identities of the direct proof that a locally conformally flat solution has the form (1.2) where du is not 0; (8) identities for Proposition 8 (3.9)."""
import sympy as sp, sys
bad = []
def zero(name, e):
    e = sp.simplify(sp.expand(e)); print('%-60s %s' % (name, 'ZERO' if e == 0 else 'NONZERO '+str(e))); (e == 0) or bad.append(name)
def ricci(g, X):
    n = len(X); gi = g.inv(); G = [[[sum(gi[i, l]*(sp.diff(g[l, j], X[k])+sp.diff(g[l, k], X[j])-sp.diff(g[j, k], X[l])) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
    R = sp.zeros(n)
    for j in range(n):
        for k in range(n): R[j, k] = sum(sp.diff(G[i][j][k], X[i])-sp.diff(G[i][j][i], X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n))
    return R, G, gi
def hess(u, G, X): n = len(X); return sp.Matrix(n, n, lambda j, k: sp.diff(u, X[j], X[k])-sum(G[i][j][k]*sp.diff(u, X[i]) for i in range(n)))
def mu(u, G, gi, X): n = len(X); H = hess(u, G, X); return sum(gi[i, j]*(u*H[i, j]+sp.diff(u, X[i])*sp.diff(u, X[j])) for i in range(n) for j in range(n))
t, x, y, s, z, psi, th = sp.symbols('t x y s z psi theta', positive=True); a, v = sp.Function('a')(x, y), sp.Function('v')(x, y)
E = sp.exp(2*a); g = sp.diag(1, t**2*E, t**2*E); X = [t, x, y]; R, G, gi = ricci(g, X); H = hess(t*v, G, X)
g2 = sp.diag(E, E); _, G2, gi2 = ricci(g2, [x, y]); H2 = hess(v, G2, [x, y]); K = -(sp.diff(a, x, 2)+sp.diff(a, y, 2))/E; T = t*v*R-2*H
for i in range(3):
    for j in range(i, 3): zero('(1) E_2 component %d%d' % (i, j), T[i, j]-(t*(v*(K-3)*g2[i-1, j-1]-2*H2[i-1, j-1]) if i > 0 else 0))
lap = sum(gi2[i, i]*H2[i, i] for i in range(2)); gr = sum(gi2[i, i]*sp.diff(v, [x, y][i])**2 for i in range(2)); zero('(1) mu', mu(t*v, G, gi, X)-(v*lap+gr+3*v**2))
r = sp.symbols('r'); f = sp.Function('f')(r); zero('(2) first integral', sp.diff(f*(sp.diff(f, r)**2+f**2-1), r)-sp.diff(f, r)*(2*f*sp.diff(f, r, 2)+sp.diff(f, r)**2+3*f**2-1))
p, q = sp.symbols('v1 v2', positive=True); zero("(2) f''(l) = -f''(0)", (1-3*p**2)/(2*p)+(1-3*q**2)/(2*q)-(p+q)*(1-3*p*q)/(2*p*q)); zero('(2) equal first integrals', (p**3-p)-(q**3-q)-(p-q)*(p**2+p*q+q**2-1)); zero('(2) (v1-v2)^2 = 1-3 v1 v2 if p^2+pq+q^2 = 1', (p-q)**2-(1-3*p*q)-(p**2+p*q+q**2-1))
g = sp.diag(1, 1, s**2); X = [z, s, psi]; R, G, gi = ricci(g, X); u = s*sp.sin(psi); H = hess(u, G, X)
zero('(3) flat, Hess u = 0, mu = 1', sum(sp.Abs(e) for e in list(R))+sum(sp.simplify(e)**2 for e in list(H))+(sp.simplify(mu(u, G, gi, X))-1)**2)
zero('(4) volume ratio', (4*sp.pi/3)**2/(sp.Rational(8, 3)*sp.pi**2)-sp.Rational(2, 3))
g = sp.diag(1, sp.sin(t)**2/3, sp.sin(t)**2*sp.sin(th)**2/3); X = [t, th, psi]; R, G, gi = ricci(g, X); u = sp.sin(t)/sp.sqrt(3); T = (u*(R-4*g)-2*hess(u, G, X)).applyfunc(sp.simplify)
zero('(5) sine-cone', sum(e**2 for e in list(T))+(sp.simplify(mu(u, G, gi, X)+4*u**2)-1)**2)
zero('(6) cone volume: int u^2 dvol = (pi/2) int_axis u^2 ds on the sine-cone', sp.integrate(sp.sin(t)**2/3*4*sp.pi*sp.sin(t)**2/3, (t, 0, sp.pi))-sp.pi/2*2*sp.integrate(sp.sin(t)**2/3, (t, 0, sp.pi)))
# (7) direct proof of the local form for n = 3, m = 2 (3.8, Step 8 (i); reviews/review10_theorem7_final.md, W1).  Convention R_ijkl = P_ik g_jl + P_jl g_ik - P_il g_jk - P_jk g_il, P = Ric - (R/4) g (dimension 3), so R_ijij > 0 on the sphere.
def riem(P, g): n = 3; return lambda i, j, k, l: P[i, k]*g[j, l]+P[j, l]*g[i, k]-P[i, l]*g[j, k]-P[j, k]*g[i, l]
Rc = sp.Matrix(3, 3, lambda i, j: sp.Symbol('r%d%d' % (min(i, j), max(i, j)))); d = sp.symbols('d0:3'); U, L, c = sp.symbols('U Lambda c'); I = sp.eye(3); S = Rc.trace(); A = Rc-L*I; Ad = A*sp.Matrix(d); Rm = riem(Rc-S/4*I, I)
dS = [-2*Ad[i]/U+c*d[i] for i in range(3)]          # from (1.1) and the trace of (E_2), see (7c)
Eq = lambda i, j, k: d[i]*A[j, k]-d[j]*A[i, k]+U/4*(dS[i]*I[j, k]-dS[j]*I[i, k])-2*sum(Rm(i, j, k, l)*d[l] for l in range(3))
zero('(7a) Z = grad u: (3/2)(X(u)A(Y,grad u)-Y(u)A(X,grad u))', sum(sp.expand(sum(Eq(i, j, k)*d[k] for k in range(3))-sp.Rational(3, 2)*(d[i]*Ad[j]-d[j]*Ad[i]))**2 for i in range(3) for j in range(3)))
zero('(7b) X = grad u, Y, Z orthonormal and orthogonal to it: 3|du|^2 Ric(Y,Z)', sum(sp.expand((sum(d[i]*Eq(i, j, k) for i in range(3))).subs({d[1]: 0, d[2]: 0})-3*d[0]**2*Rc[1, 2])**2 for j, k in [(1, 2), (2, 1)]))
M, ta, ch = sp.symbols('M tau chi', positive=True); F = 1-M/r**2; X = [r, ta, ch]; g = sp.diag(1/F, F, r**2); u = r*sp.sin(ch); R, G, gi = ricci(g, X); H = hess(u, G, X); S = sp.simplify(sum(gi[i, i]*R[i, i] for i in range(3))); P = (R-S/4*g).applyfunc(sp.simplify); du = [sp.diff(u, q) for q in X]
nab = lambda B, i, j, k: sp.diff(B[j, k], X[i])-sum(G[l][i][j]*B[l, k]+G[l][i][k]*B[j, l] for l in range(3)); Rm = riem(P, g)
zero('(7) test solution: E_2 with lambda = 0', sum(sp.simplify(e)**2 for e in list(u*R-2*H)))
zero('(7c) test solution: dR + (2/u)A(grad u,.) parallel to du', sum(sp.simplify(w[i]*du[j]-w[j]*du[i])**2 for w in [[sp.diff(S, X[i])+2/u*sum(R[i, l]*gi[l, l]*du[l] for l in range(3)) for i in range(3)]] for i in range(3) for j in range(i)))
zero('(7) test solution: the identity with the Cotton tensor kept', sum(sp.simplify(du[i]*R[j, k]-du[j]*R[i, k]+u*(nab(P, i, j, k)-nab(P, j, i, k))+u/4*(sp.diff(S, X[i])*g[j, k]-sp.diff(S, X[j])*g[i, k])-2*sum(Rm(i, j, k, l)*gi[l, l]*du[l] for l in range(3)))**2 for i in range(3) for j in range(i) for k in range(3)))
cot = sp.simplify(nab(P, 0, 2, 2)-nab(P, 2, 0, 2)); print('%-60s %s' % ('(7) test solution: Cotton tensor is not 0 (not LCF)', cot)); (cot == 0) and bad.append('(7) Cotton')
# (8) identities for Proposition 8 (3.9): theta-theta part of (E_2), (1.1) on the disk, the same for the field d/dz of dr^2 + f(r)^2 dz^2 + N(r)^2 dtheta^2, Ric_rr of the 5-dimensional metric, (3.19) on the sine-cone
lam = sp.Symbol('lambda'); n, u = [sp.Function(k)(x, y) for k in ('N', 'u')]; E = sp.exp(2*a); g = sp.diag(E, E, n**2); X = [x, y, th]; R, G, gi = ricci(g, X); H = hess(u, G, X)
div = lambda F, w: (sp.diff(w*sp.diff(F, x), x)+sp.diff(w*sp.diff(F, y), y))/E
zero('(8) u^2 Ric - ... (theta,theta) = -N(div(u^2 grad N)+lambda u^2 N)', u*(u*(R[2, 2]-lam*g[2, 2])-2*H[2, 2])+n*(div(n, u**2)+lam*u**2*n)); zero('(8) N(u Lap u+|du|^2) = div(N u grad u)', n*mu(u, G, gi, X)-div(u, n*u))
f, n, v = [sp.Function(k)(r) for k in ('f', 'N', 'u')]; g = sp.diag(1, n**2, f**2); X = [r, th, z]; R, G, gi = ricci(g, X); H = hess(v, G, X)
zero("(8) (u^2 N f')' = -lambda u^2 N f", v*(v*(R[2, 2]-lam*g[2, 2])-2*H[2, 2])*n/f+(sp.diff(v**2*n*sp.diff(f, r), r)+lam*v**2*n*f)); hh = sp.diff(sp.log(v**2*n*f), r)
zero("(8) Ric_rr in dimension 5 = -H'-(sum of squares)", R[0, 0]-2*sp.diff(v, r, 2)/v+sp.diff(hh, r)+(sp.diff(f, r)/f)**2+(sp.diff(n, r)/n)**2+2*(sp.diff(v, r)/v)**2)
part = lambda j, w: v*(v*(R[j, j]-lam*g[j, j])-2*H[j, j])/w**2          # (theta,theta) and (z,z) parts of (E_2), times u
zero("(8) (u^2 (f N'-N f'))' is a combination of the two parts", sp.diff(v**2*(f*sp.diff(n, r)-n*sp.diff(f, r)), r)+f*n*(part(1, n)-part(2, f)))
c, k, T0 = sp.symbols('c k T0', positive=True); q = k*sp.coth(k*(r+T0)); zero("(8) comparison function of Step 1: v = k coth(k(t+T)) solves v' = k^2-v^2", sp.simplify((sp.diff(q, r)-k**2+q**2).rewrite(sp.exp)))
al = sp.symbols('alpha', positive=True); U = sp.sin(t)/sp.sqrt(3); J = lambda q: sp.integrate(sp.integrate(q*U, (al, 0, sp.pi)), (t, 0, sp.pi))
zero('(8) sine-cone: int N dA = 4 int u^2 N dA = int_axis u^2 ds', (J(U*sp.sin(al))-J(4*U**3*sp.sin(al)))**2+(J(U*sp.sin(al))-2*sp.integrate(U**2, (t, 0, sp.pi)))**2)
print('ALL ZERO' if not bad else 'NONZERO: '+', '.join(bad)); sys.exit(bool(bad))
