"""Checks for Lemma 10.1 of solution.md (Killing fields of h preserve N if some horizon has Gauss curvature > 3).
(1) For a static triple (Lambda=3): R_h = 6, horizons totally geodesic, Ric(n,n) = 3 - K_G on a horizon, on the exact examples
    de Sitter, Schwarzschild-de Sitter (symbolic mass) and Nariai.
(2) The boundary identity Delta_S f = (K_G-3) f for f = K(N) on the examples that do have Killing fields transverse to the
    boundary: de Sitter hemisphere (K_G = 1) and Nariai (K_G = 3).  This shows the hypothesis K_G > 3 is needed.
(3) Commutation: Hess(K N) = (K N)(Ric - 3h) on both examples."""
import sympy as sp
th, ph, r, z = sp.symbols('theta phi r z', real=True); m = sp.symbols('m', positive=True)
def geom(h, X):
    n = len(X); hi = h.inv(); G = [[[sum(hi[k, l]*(sp.diff(h[l, i], X[j]) + sp.diff(h[l, j], X[i]) - sp.diff(h[i, j], X[l])) for l in range(n))/2 for j in range(n)] for i in range(n)] for k in range(n)]
    Ric = sp.Matrix(n, n, lambda i, j: sp.simplify(sum(sp.diff(G[k][i][j], X[k]) - sp.diff(G[k][i][k], X[j]) + sum(G[k][k][l]*G[l][i][j] - G[k][j][l]*G[l][i][k] for l in range(n)) for k in range(n))))
    return hi, G, Ric
def hess(F, G, X): n = len(X); return sp.Matrix(n, n, lambda i, j: sp.diff(F, X[i], X[j]) - sum(G[k][i][j]*sp.diff(F, X[k]) for k in range(n)))
def killing(h, V, X): n = len(X); return sp.Matrix(n, n, lambda i, j: sp.simplify(sum(V[k]*sp.diff(h[i, j], X[k]) + h[k, j]*sp.diff(V[k], X[i]) + h[i, k]*sp.diff(V[k], X[j]) for k in range(n))))
def run(name, h, N, X, V=None, S=None, KG=None):
    hi, G, Ric = geom(h, X); st = sp.simplify(hess(N, G, X) - N*(Ric - 3*h)); Rh = sp.simplify(sum(hi[i, j]*Ric[i, j] for i in range(3) for j in range(3))); assert Rh == 6
    print(f'{name}: static equations', st == sp.zeros(3), ', R_h =', Rh, end='')
    if KG is not None: Rnn = sp.simplify(Ric[0, 0]*hi[0, 0]); z = sp.simplify((Rnn - (3 - KG)).subs(S)); print(', Ric(n,n)-(3-K_G) on the horizon =', z, end=''); assert z == 0
    if V is not None:
        f = sp.simplify(sum(V[k]*sp.diff(N, X[k]) for k in range(3))); c = sp.simplify(hess(f, G, X) - f*(Ric - 3*h)) == sp.zeros(3)
        h2 = h[1:, 1:].subs(S); X2 = X[1:]; _, G2, _ = geom(h2, X2); f0 = f.subs(S); lap = sp.simplify(sum(h2.inv()[i, j]*hess(f0, G2, X2)[i, j] for i in range(2) for j in range(2)))
        print(', K Killing', killing(h, V, X) == sp.zeros(3), ', Hess(KN) identity', c, ', Delta_S f - (K_G-3) f =', sp.simplify(lap - (KG - 3)*f0), ', f on horizon =', sp.simplify(f0), end=''); assert sp.simplify(lap - (KG - 3)*f0) == 0
    print()
# de Sitter: r = polar angle, N = cos r; Killing field rotating the pole towards the horizon: V = cos(th) d_r - cot(r) sin(th) d_th
run('de Sitter ', sp.diag(1, sp.sin(r)**2, sp.sin(r)**2*sp.sin(th)**2), sp.cos(r), (r, th, ph), (sp.cos(th), -sp.cos(r)/sp.sin(r)*sp.sin(th), 0), {r: sp.pi/2}, 1)
run('Nariai    ', sp.diag(1, sp.Rational(1, 3), sp.sin(th)**2/3), sp.sin(sp.sqrt(3)*r), (r, th, ph), (1, 0, 0), {r: 0}, 3)
f = 1 - 2*m/r - r**2; rb = sp.symbols('r_b', positive=True)
run('SdS       ', sp.diag(1/f, r**2, r**2*sp.sin(th)**2), sp.sqrt(f), (r, th, ph), None, {m: (rb - rb**3)/2, r: rb}, 1/rb**2)
