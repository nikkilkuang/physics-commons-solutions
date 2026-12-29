"""Static scale-invariant Einstein-Maxwell solutions for the profile a/r with an extremal horizon instead of the axis (section 5'''.2, Theorem 10).
Part 1: the identities and inequalities used in the proof (sympy).   Part 2: the family, by integration out of the throat (scipy; proved enclosures of a: horizon_bound.py).
Part 3: tidal force on an observer who falls through the horizon.
usage: python3 scale_invariant_horizon.py        (about 15 s)"""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def part1():
    s, r = sp.symbols('s r', positive=True); al, be, ep, ps = [sp.Function(n)(s) for n in ('alpha', 'beta', 'epsilon', 'psi')]
    # field equations from the metric ds^2=-al^2 dt^2/r^2+be^2 dr^2/r^2+ds^2+ep^2 dphi^2, A=(psi/r) dt:  R_ab+3 g_ab-2(F_ac F_b^c-g_ab F^2/4)=0
    t, ph = sp.symbols('t phi'); x = [t, r, s, ph]; g = sp.diag(-al**2/r**2, be**2/r**2, 1, ep**2); gi = g.inv(); A = [ps/r, 0, 0, 0]
    Gam = [[[sum(gi[i, l]*(sp.diff(g[l, j], x[k])+sp.diff(g[l, k], x[j])-sp.diff(g[j, k], x[l])) for l in range(4))/2 for k in range(4)] for j in range(4)] for i in range(4)]
    Rie = lambda i, j, k, l: sp.diff(Gam[i][j][l], x[k])-sp.diff(Gam[i][j][k], x[l])+sum(Gam[i][k][m]*Gam[m][j][l]-Gam[i][l][m]*Gam[m][j][k] for m in range(4))
    R4 = [[[[Rie(i, j, k, l) for l in range(4)] for k in range(4)] for j in range(4)] for i in range(4)]
    Ric = sp.Matrix(4, 4, lambda j, l: sum(R4[i][j][i][l] for i in range(4))); F = sp.Matrix(4, 4, lambda i, j: sp.diff(A[j], x[i])-sp.diff(A[i], x[j])); Fu = gi*F*gi.T; F2 = sum(F[i, j]*Fu[i, j] for i in range(4) for j in range(4))
    Ein = Ric+3*g-2*(F*gi*F.T-g*F2/4)
    k1, k2, k3, Y, p, e = sp.symbols('k1 k2 k3 Y p e'); N = p*p; pos = dict(positive=True)
    rhs = {k1: k2*k3-k1**2+2*e**2, k2: k1*k3-k2**2, k3: k1*k2-k3**2+Y*(1-2*N), Y: -2*k2*Y, p: e-k1*p, e: -(k2+k3)*e}      # claimed equations (constraints used)
    C1 = k1-k2-2*p*e; C2 = k1*k2+k1*k3+k2*k3+Y*(1-N)+e**2-3; d = lambda X: sum(sp.diff(X, v)*w for v, w in rhs.items())
    # substitute alpha'=k1 alpha etc. in the Einstein tensor in the orthonormal frame
    a0, b0, c0 = sp.symbols('a0 b0 c0', positive=True)
    sub2 = {sp.diff(al, s, 2): a0*(rhs[k1]+k1**2), sp.diff(be, s, 2): b0*(rhs[k2]+k2**2), sp.diff(ep, s, 2): c0*(rhs[k3]+k3**2)}; sub1 = {sp.diff(al, s): a0*k1, sp.diff(be, s): b0*k2, sp.diff(ep, s): c0*k3, sp.diff(ps, s): a0*e}; sub0 = {al: a0, be: b0, ep: c0, ps: a0*p}
    fr = sp.diag(r/a0, r/b0, 1, 1/c0); E = (fr*Ein.subs(sub2).subs(sub1).subs(sub0)*fr).applyfunc(lambda z: sp.simplify(z.subs(b0, 1/sp.sqrt(Y))))
    red = lambda z: sp.simplify(sp.reduced(sp.expand(z), [C1.subs(k1, k1), C2], k1, k2, k3, Y, p, e, order='grevlex')[1]) if sp.expand(z).is_polynomial(k1, k2, k3, Y, p, e) else z
    G = sp.groebner([C1, C2], k1, k2, k3, Y, p, e, order='grevlex'); rem = lambda z: sp.simplify(G.reduce(sp.expand(sp.powsimp(z)))[1])
    res = []
    for i in range(4):
        for j in range(i, 4):
            z = sp.simplify(E[i, j]); q0 = sp.simplify(z/sp.sqrt(Y)) if i != j else z; res.append((i, j, rem(q0)))
    print("Einstein equations modulo the constraints (all must be 0):", [z for *_, z in res])
    print("Maxwell equation ((beta eps e)'=0):", sp.simplify(rhs[e]+(k2+k3)*e), "  constraints preserved:", rem(d(C1)), rem(d(C2)))
    lam = k3-k2; K = k1+k2+k3; print("(S lambda)'-S Y(1-2N):", sp.expand(rem(d(lam)+K*lam-Y*(1-2*N))), "  (beta p)'-beta e(1-2p^2):", rem(d(p)+k2*p-e*(1-2*N)), "  k2'-k2 lambda-2pe k3:", rem(rhs[k2]-k2*lam-2*p*e*k3))
    # Kretschmann scalar from the Riemann tensor = 4T, T = (k2k3+2e^2)^2+2(k1k3)^2+(k1k2+Y(1-2N))^2+(k1k2+Y)^2+(k2k3)^2+8 Y N e^2
    ginv = [gi[i, i] for i in range(4)]; gd = [g[i, i] for i in range(4)]; Kr = sum(gd[i]*ginv[j]*ginv[k]*ginv[l]*R4[i][j][k][l]**2 for i in range(4) for j in range(4) for k in range(4) for l in range(4) if R4[i][j][k][l] != 0)
    Kr = sp.simplify(Kr.subs(sub2).subs(sub1).subs(sub0).subs(b0, 1/sp.sqrt(Y))); T = (k2*k3+2*e**2)**2+2*(k1*k3)**2+(k1*k2+Y*(1-2*N))**2+(k1*k2+Y)**2+(k2*k3)**2+8*Y*N*e**2
    print("R_abcd^2-4T:", rem(Kr-4*T))
    a1, a2, a3, X, z, w = sp.symbols('a1 a2 a3 X z w', nonnegative=True)                     # a1=k2k3, a2=k1k3, a3=k1k2, X=Y(1-N), z=e^2, w=YN<=X;  a1+a2+a3+X+z=3
    T1 = (a1+2*z)**2+2*a2**2+(a3+X-w)**2+(a3+X+w)**2+a1**2+8*w*z; print("T in the new variables:", sp.expand(T1.subs({a1: k2*k3, a2: k1*k3, a3: k1*k2, X: Y*(1-N), z: e**2, w: Y*N})-T))
    D = sp.Poly(sp.expand(4*(a1+a2+a3+X+z)**2-T1.subs(w, X)), a1, a2, a3, X, z); print("4(a1+a2+a3+X+z)^2-T(w=X): all coefficients >= 0:", all(c >= 0 for c in D.coeffs()), "  coefficients of a1^2, X^2, z^2, Xz:", [D.coeff_monomial(m) for m in (a1**2, X**2, z**2, X*z)])
    k0, l, Y0 = sp.symbols('kappa0 l Y0', positive=True); d2, d3, dp, dY, de = sp.symbols('d2 d3 dp dY de'); eps = sp.Symbol('eps'); pt = {k2: eps*d2, k3: eps*d3, p: 1/sp.sqrt(2)+eps*dp, Y: Y0+eps*dY, e: k0/sp.sqrt(2)+eps*de}; pt[k1] = pt[k2]+2*pt[p]*pt[e]
    lin = lambda z: sp.simplify(sp.diff(z.subs(pt), eps).subs(eps, 0)); print("linearised about the throat: k2':", lin(rhs[k2]), "  k3':", lin(rhs[k3]), "  p':", sp.expand(lin(rhs[p])), "  (throat: kappa0^2=6-Y0; residual of the constraint:", sp.simplify(C2.subs(pt).subs(eps, 0).subs(k0, sp.sqrt(6-Y0))), ")")
    s2 = {k1: k2+2*p*e}; C3 = C2.subs(s2); dC = sum(sp.diff(C3, v)*rhs[v].subs(s2) for v in (k2, k3, Y, p, e)); print("(5.29) is a first integral of (5.30): dC/ds =", sp.expand(dC))
    u = sp.Symbol('u', positive=True); print("(l^2-1)(l+2)-2 Y0/kappa0^2 at l=1/u, u=kappa0^2/6, minus (1-u)(1+3u)/u^3:", sp.simplify((1/u**2-1)*(1/u+2)-2*(1-u)/u-(1-u)*(1+3*u)/u**3))
def tidal(Y0, A=1e-7, u0=-150.):
    """geodesic with zero angular momentum, at rest at s=2/kappa0 outside the starting point of the numerical solution; E=1, dtau=V dlambda, a=V ds/dtau, c=(beta/r) V dr/dtau.  Along it the component
    R(T,phi,T,phi)=-(d^2 eps/dtau^2)/eps, and V^2 R=k3 (k1-k2 c^2)-(k1 k2+Y(1-2N)) a^2.  Returns gamma, V^2 R/(kappa0 k3) (expected 1-gamma) and d ln R/d ln V (expected gamma-2) at ln V=u0"""
    k0 = np.sqrt(6-Y0); l = max(np.roots([1, 2, -1, -2-2*Y0/(6-Y0)]).real); d2, d3 = A, l*A; dp = -A/(np.sqrt(2)*k0*(l+2)); de = -(d2+d3)/(np.sqrt(2)*l); Ys = Y0-2*Y0*A/(l*k0)
    bg = solve_ivp(rhs, (0, 60/k0), [d2, d3, np.log(Ys), (1/np.sqrt(2)+dp)*Ys**-.5, np.log(k0/np.sqrt(2)+de), 0.], method='DOP853', rtol=1e-12, atol=1e-15, dense_output=True, events=(lambda s, v: v[2]+12.)); T0 = 2/(k0*(l+2))
    def back(s):
        if s < 0: x = np.exp(l*k0*s); return k0*(1-A*x*(1/l+1/(l+2))/k0), A*x, l*A*x, Y0-2*Y0*A*x/(l*k0), T0*A*x                    # linear solution in the throat
        k2, k3, lY, P, le, _ = bg.sol(s); Y = np.exp(lY); p = P*np.exp(lY/2); return k2+2*p*np.exp(le), k2, k3, Y, 1-2*p*p
    def f(t, v): s, u, a, c = v; k1, k2, k3, Y, D = back(s); y = np.sqrt(Y); du = k1*a-y*c; return [a, du, du*a-k1+k2*c*c, du*c+y-k2*a*c]
    ev = lambda t, v: v[1]-u0; ev.terminal = True; z = solve_ivp(f, (0, 1e5), [bg.t[np.argmax(bg.y[0] > .1)], 0., 0., 0.], method='DOP853', rtol=1e-11, atol=1e-13, events=ev, dense_output=True); R = []
    for t in (z.t[-1]-3., z.t[-1]): s, u, a, c = z.sol(t); k1, k2, k3, Y, D = back(s); R.append((u, np.log(k3*(k1-k2*c*c)-(k1*k2+Y*D)*a*a), np.log(k0*k3), a*a+c*c-1+np.exp(2*u)))
    return l*k0*k0/6, np.exp(R[1][1]-R[1][2]), (R[1][1]-R[0][1])/(R[1][0]-R[0][0])-2, max(abs(R[0][3]), abs(R[1][3]))
def rhs(s, v):
    k2, k3, lY, P, le, lep = v; Y = np.exp(lY); p = P*np.exp(lY/2); e = np.exp(le); k1 = k2+2*p*e; return [k1*k3-k2*k2, k1*k2-k3*k3+Y*(1-2*p*p), -2*k2, np.exp(le-lY/2)*(1-2*p*p), -(k2+k3), k3]
def solution(Y0, A=1e-7, rtol=1e-12):
    """one member of the family (variables k2, k3, ln Y, P=beta p, ln e, ln epsilon); A: size of the perturbation of the throat at the starting point"""
    k0 = np.sqrt(6-Y0); l = max(np.roots([1, 2, -1, -2-2*Y0/(6-Y0)]).real); d2, d3 = A, l*A; dp = -A/(np.sqrt(2)*k0*(l+2)); de = -(d2+d3)/(np.sqrt(2)*l); dY = -2*Y0*A/(l*k0)
    ev = lambda s, v: v[2]+50.; ev.terminal = True; Ys = Y0+dY
    z = solve_ivp(rhs, (0, 2000), [d2, d3, np.log(Ys), (1/np.sqrt(2)+dp)*Ys**-.5, np.log(k0/np.sqrt(2)+de), 0.], method='DOP853', rtol=rtol, atol=1e-15, events=ev); k2, k3, lY, P, le, lep = z.y; Y = np.exp(lY); p = P*np.exp(lY/2); e = np.exp(le); k1 = k2+2*p*e; N = p*p
    T = (k2*k3+2*e*e)**2+2*(k1*k3)**2+(k1*k2+Y*(1-2*N))**2+(k1*k2+Y)**2+(k2*k3)**2+8*Y*N*e*e; C = k1*k2+k1*k3+k2*k3+Y*(1-N)+e*e-3
    return dict(a=P[-1], beta0=Y0**-.5, eps0=np.exp(-lep[-1]-lY[-1]/2), K=4*T.max(), chi=p.max(), E2=(e*e+Y*N).max(), C=np.abs(C).max(), end=(k1[-1], k2[-1], k3[-1]), mono=bool(np.all(np.diff(k2) > -1e-8) and np.all(np.diff(p) < 1e-8)))
if __name__ == "__main__":
    part1(); print("\n    Y0      beta0          a     a/beta0      eps0   max R_abcd^2   max chi   max E^2  constraint  k_i at the boundary   k2 rises, chi falls")
    for Y0 in (5.9999, 5.99, 5.9, 5.5, 5, 4, 3.6799932, 3, 2, 1, .5, .2, .1, .05, .01, 1e-3, 1e-4):
        z = solution(Y0); print("%9.5f %8.4f %11.6f %9.6f %10.6f %11.4f %10.6f %9.5f    %.0e    %.8f %.8f %.8f  %s" % (Y0, z['beta0'], z['a'], z['a']/z['beta0'], z['eps0'], z['K'], z['chi'], z['E2'], z['C'], *z['end'], z['mono']))
    print("a = 0.677490746943573 (end of the horizonless branch) at Y0 = %.7f;  1/(2 sqrt 3) = %.7f, sqrt 3 = %.7f" % (brentq(lambda y: solution(y)['a']-0.677490746943573, 3, 4.5, xtol=1e-9), 12**-.5, 3**.5))
    print("accuracy: a(Y0=2) for perturbation 1e-6, 1e-7, 1e-8:", *["%.8f" % solution(2., A)['a'] for A in (1e-6, 1e-7, 1e-8)])
    print("\ntidal force for an infalling observer at V=e^-150:\n    Y0     gamma=l kappa0^2/6   V^2 R/(kappa0 k3)   1-gamma    d ln R/d ln V   gamma-2   error of the normalisation")
    for Y0 in (5.9, 5.5, 5., 4., 2., 1., .5, .1): g, q, x, er = tidal(Y0); print("%6.2f   %12.6f %18.6f %14.6f %13.5f %11.5f    %.0e" % (Y0, g, q, 1-g, x, g-2, er))
