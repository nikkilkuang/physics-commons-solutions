"""The sigma-model form (2.7) of the vacuum equations for EVERY block-diagonal metric g = G_IJ dX^I dX^J + gamma (no family is chosen).
 (A) (G^{-1} Ric)^I_J = -(1/2) Q^{-1} nabla_a(Q G^{IK} d^a G_KJ), Q = sqrt|det G|: exact test on random polynomial 2-jets in 3+2 dimensions against
     Ricci computed from Christoffel symbols.
 (B), (C): identities for functions of ONE variable v (a sum over v = rho, z gives the statements of the text); proved symbolically, with
     f = (f_AB), chi, a, r = rho arbitrary functions, tau = det f:
 (B) G = G(f, a, r) as in 2.4(d):  (r G^{-1}G')'^t_A = -((tau/r) f_AB a^B')',
     (r G^{-1}G')'^A_B = (r f^{-1} f')'^A_B + (tau/r) a^A' f_BC a^C' + a^A ((tau/r) f_BC a^C')' .
 (C) N (r Phi^{-1} Phi')' N^{-1} = [[-tr E, tau e^T f],[e, E]],  N = [[1,-chi^T],[0,1]],
     E = (r f^{-1} f')' + (r/tau) f^{-1} chi' chi'^T,   e = -((r/tau) f^{-1} chi')' ."""
import sympy as sp, random, time
T0 = time.time(); rnd = random.Random(7)
# ---------- (A)
r, z = sp.symbols('r z'); X = [sp.Symbol('X%d' % i) for i in range(3)]; co = X+[r, z]
def quad(c0): return c0+sum(sp.Rational(rnd.randint(-5, 5), rnd.randint(1, 4))*m for m in (r, z, r*r, r*z, z*z))
def testA():
    G = sp.zeros(3, 3)
    for i in range(3):
        for j in range(i, 3): G[i, j] = G[j, i] = quad(sp.Integer([-7, 5, 6][i]) if i == j else sp.Rational(rnd.randint(-3, 3), 2))
    gm = sp.Matrix([[quad(4), quad(1)], [0, quad(3)]]); gm[1, 0] = gm[0, 1]
    at = lambda e: sp.sympify(e).subs({r: 0, z: 0})
    g = sp.diag(G, gm); n = 5
    g0 = g.applyfunc(at); gi = g0.inv(); d1 = [g.applyfunc(lambda e: at(sp.diff(e, c))) for c in co]; d2 = [[g.applyfunc(lambda e: at(sp.diff(e, c, d))) for d in co] for c in co]
    dgi = [-gi*d1[c]*gi for c in range(n)]
    low = lambda a, b, c: (d1[b][a, c]+d1[c][a, b]-d1[a][b, c])/2
    dlow = lambda e, a, b, c: (d2[e][b][a, c]+d2[e][c][a, b]-d2[e][a][b, c])/2
    Ga = [[[sum(gi[a, e]*low(e, b, c) for e in range(n)) for c in range(n)] for b in range(n)] for a in range(n)]
    dG = lambda k, a, b, c: sum(dgi[k][a, e]*low(e, b, c)+gi[a, e]*dlow(k, e, b, c) for e in range(n))
    Ric = sp.Matrix(3, 3, lambda b, c: sum(dG(a, a, b, c)-dG(c, a, b, a) for a in range(n))+sum(Ga[a][a][e]*Ga[e][b][c]-Ga[a][c][e]*Ga[e][b][a] for a in range(n) for e in range(n)))
    # right side, from the 2-jets of G and gamma: (1/(Q s)) d_a( Q s gamma^{ab} G^{-1} d_b G ), s = sqrt det gamma
    Gi = G.inv(); D = -G.det()*gm.det(); gmi = gm.inv()           # Q s = sqrt(D)
    R = sp.zeros(3, 3)
    for ia, ca in enumerate((r, z)):
        for ib, cb in enumerate((r, z)):
            M = gmi[ia, ib]*Gi*G.diff(cb); R += M.diff(ca).applyfunc(at)+(at(D.diff(ca))/(2*at(D)))*M.applyfunc(at)
    return (G.applyfunc(at).inv()*Ric+R/2).applyfunc(sp.simplify) == sp.zeros(3, 3)
okA = all([testA() for _ in range(3)]); print("(A) Ricci of a block-diagonal 5-metric, 3 random 2-jets:", okA, "(%.1f s)" % (time.time()-T0), flush=True); assert okA
# ---------- (B), (C)
v = sp.Symbol('v'); F = lambda s: sp.Function(s)(v)
f = sp.Matrix([[F('f1'), F('f2')], [F('f2'), F('f3')]]); chi = sp.Matrix([F('c1'), F('c2')]); a = sp.Matrix([F('a1'), F('a2')]); q = F('q')
tau = f.det(); fi = f.adjugate()/tau; I = sp.eye(3)
zero = lambda M: M.applyfunc(lambda e: sp.numer(sp.together(sp.expand(e.doit())))).applyfunc(sp.expand) == sp.zeros(*M.shape)
G = sp.zeros(3, 3); fa = f*a; G[0, 0] = (a.T*fa)[0]-q**2/tau; G[0, 1:] = fa.T; G[1:, 0] = fa; G[1:, 1:] = f
Gi = sp.zeros(3, 3); Gi[0, 0] = -tau/q**2; Gi[0, 1:] = tau/q**2*a.T; Gi[1:, 0] = tau/q**2*a; Gi[1:, 1:] = fi-tau/q**2*a*a.T; assert zero(G*Gi-I) and zero(sp.Matrix([[G.det()+q**2]]))
B = (q*Gi*G.diff(v)).diff(v); tw = (tau/q*f*a.diff(v)).diff(v)
b1, b2 = zero(B[0, 1:]+tw.T), zero(B[1:, 1:]-(q*fi*f.diff(v)).diff(v)-tau/q*a.diff(v)*(f*a.diff(v)).T-a*tw.T); print("(B) t-A entry:", b1, "; A-B entry:", b2, "(%.1f s)" % (time.time()-T0), flush=True); assert b1 and b2
Phi = sp.zeros(3, 3); Phi[0, 0] = 1/tau; Phi[0, 1:] = -chi.T/tau; Phi[1:, 0] = -chi/tau; Phi[1:, 1:] = f+chi*chi.T/tau
Pi = sp.zeros(3, 3); Pi[0, 0] = tau+(chi.T*fi*chi)[0]; Pi[0, 1:] = chi.T*fi; Pi[1:, 0] = fi*chi; Pi[1:, 1:] = fi; assert zero(Phi*Pi-I) and zero(sp.Matrix([[Phi.det()-1]]))
N = sp.eye(3); N[0, 1:] = -chi.T; Ni = sp.eye(3); Ni[0, 1:] = chi.T
E = (q*fi*f.diff(v)).diff(v)+q/tau*fi*chi.diff(v)*chi.diff(v).T; e = -(q/tau*fi*chi.diff(v)).diff(v)
rhs = sp.zeros(3, 3); rhs[0, 0] = -E.trace(); rhs[0, 1:] = tau*(e.T*f); rhs[1:, 0] = e; rhs[1:, 1:] = E
lhs = N*(q*Pi*Phi.diff(v)).diff(v)*Ni
ok = zero(lhs-rhs); bad = rhs.copy(); bad[0, 0] = E.trace(); print("(C) matrix identity for Phi:", ok, "; control with a wrong sign fails:", not zero(lhs-bad), "(%.1f s)" % (time.time()-T0)); assert ok
