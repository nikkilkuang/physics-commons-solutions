"""c7: statements around Theorem 4.1(ii).
 (1) scaling: h = C r^5 (original) <-> h_0 = C r^4 (rescaled); A_0 <= C_eps r^4 (rescaled) = C_eps r^6 (original); H_d <= Lam/r <-> H_d <= Lam.
 (2) X_{r,eps} in B_r(3, r/4): for metrics g = delta + r^2 h2 (h2 a random smooth symmetric tensor field) compute the parallel surfaces of S_1 by integrating geodesics;
     sup of |gamma_d/(1+d)^2 - sigma| and |H_d - 2/(1+d)| over d <= 1/4 divided by r^2 must stay bounded as r -> 0.
 (3) h(r) <= r/4 cannot simply be dropped (Remark 1 of 4.6): in the flat model gamma_d = (1+d)^2 gamma_0 leaves [1/3,3] at d = sqrt(3)-1 = 0.732.
 (4) the upper bound gamma_d <= Lam gamma_0 in (4.13) is not needed: only J <= C is used, and J(x,d) <= J(x,0) exp(Lam d) <= 1.1 exp(Lam k) <= 1.1 exp(1/4) for d <= k <= 1/(4 Lam).
 (5) the heuristic sentence at the beginning of 4.5 ("a surface that touches S_r from outside and has H >= 0 can leave S_r only slowly, by about rho^2/r at distance rho"):
     linearised: u >= 0, u(0) = 0, Lap u <= H_S = 2.  Such u can have spikes of any height arbitrarily close to 0.  The sentence is true in measure, not pointwise.
 (6) DEC algebra for (alpha): R >= |K|^2-(tr K)^2 >= -(2/3)(tr K)^2."""
import numpy as np, sympy as sp, sys
from scipy.integrate import solve_ivp
ok = True
def rep(n, c):
    global ok; ok &= bool(c); print(('ok   ' if c else 'FAIL ')+n)
r, C, L = sp.symbols('r C L', positive=True)
rep('(1) scaling', sp.simplify(C*r**5/r-C*r**4) == 0 and sp.simplify(C*r**4*r**2-C*r**6) == 0 and sp.simplify((L/r)*r-L) == 0)
# (2)
rng = np.random.default_rng(0); y = sp.symbols('y0:3', real=True); eps = sp.symbols('eps')
cf = rng.normal(size=(6, 4)); mon = [1, y[0]*y[1], sp.sin(y[2]+y[0]), y[1]**2-y[2]]; ent = [sum(float(cf[i, a])*mon[a] for a in range(4)) for i in range(6)]
h2 = sp.Matrix([[ent[0], ent[1], ent[2]], [ent[1], ent[3], ent[4]], [ent[2], ent[4], ent[5]]])*sp.Rational(1, 4); g = sp.eye(3)+eps*h2
gf = sp.lambdify((*y, eps), g, 'numpy'); dgf = [sp.lambdify((*y, eps), g.diff(v), 'numpy') for v in y]
def rhs(t, z, e):
    x, v = z[:3], z[3:]; G = np.array(gf(*x, e), float); D = np.array([np.array(f(*x, e), float) for f in dgf])       # D[k,i,j] = d_k g_ij
    a = np.einsum('kij,k,j->i', D, v, v)-.5*np.einsum('kij,i,j->k', D, v, v); return np.concatenate([v, -np.linalg.solve(G, a)])
def expo(th, ph, d, e):
    n = np.array([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)]); G = np.array(gf(*n, e), float); w = np.linalg.solve(G, n); w /= np.sqrt(w@G@w)
    if d == 0: return n
    return solve_ivp(rhs, (0, d), np.concatenate([n, w]), args=(e,), rtol=1e-11, atol=1e-13).y[:3, -1]
def gam(th, ph, d, e, q=1e-4):
    a, b = (expo(th+q, ph, d, e)-expo(th-q, ph, d, e))/(2*q), (expo(th, ph+q, d, e)-expo(th, ph-q, d, e))/(2*q)/np.sin(th); G = np.array(gf(*expo(th, ph, d, e), e), float)
    return np.array([[a@G@a, a@G@b], [a@G@b, b@G@b]])
pts = [(np.arccos(rng.uniform(-.9, .9)), rng.uniform(0, 6.28)) for _ in range(5)]; tab = []
for rr in (0.4, 0.2, 0.1):
    e = rr**2; eg = eh = 0; inn = True
    for th, ph in pts:
        g0 = gam(th, ph, 0., e)
        for d in (0.125, 0.25):
            gd = gam(th, ph, d, e); q = 1e-3; H = (np.log(np.linalg.det(gam(th, ph, d+q, e)))-np.log(np.linalg.det(gam(th, ph, d-q, e))))/(4*q)
            eg = max(eg, np.abs(gd/(1+d)**2-np.eye(2)).max()); eh = max(eh, abs(H-2/(1+d))); ev = np.linalg.eigvals(np.linalg.solve(g0, gd)).real; inn &= ev.min() >= 1/3 and ev.max() <= 3 and H <= 3
    tab.append((rr, eg/e, eh/e, inn))
for t in tab: print('     r = %.2f: sup|gamma_d/(1+d)^2 - 1|/r^2 = %.3f, sup|H_d - 2/(1+d)|/r^2 = %.3f, inequalities of B_r(3,r/4): %s' % t)
rep('(2) errors O(r^2), membership for small r', tab[-1][3] and tab[-1][1] < 1.5*tab[0][1]+1 and tab[-1][2] < 1.5*tab[0][2]+1)
rep('(3) (1+d)^2 = 3 at d = 0.732 > 1/4: for h(r) > 0.74 r the exteriors X_{r,eps} are not in B_r(3,h(r))', abs((1+0.7320508)**2-3) < 1e-6)
lam = sp.symbols('lam', positive=True); rep('(4) 1.1 exp(1/4) = 1.41 <= 2 Lam', 1.1*np.exp(.25) <= 2)
# (5) u = |x|^2/2 + a [G - G(0) - grad G(0).x], G = log(1/|x-x0|), a = |x0|^2.  Lap u = 2 - 2 pi a delta_{x0} <= 2, u(0) = 0, grad u(0) = 0, u -> infinity at x0.
#     u >= 0 by hand: with z = x/|x0|, e = x0/|x0|:  -log|z-e| = -(1/2) log(1-2z.e+|z|^2) >= z.e-|z|^2/2, so u >= |x|^2/2 - a|z|^2/2 = 0.
def spike(X, Y, dist, n0):
    return .5*(X*X+Y*Y)+n0**2*(-np.log(dist)+np.log(n0)-X/n0)
for n0 in (0.1, 0.01, 0.001):
    mn = np.inf; avg = []
    for rho in (0.5, 10*n0, 2*n0, n0, n0/2, n0/10):
        g = (np.arange(1500)+.5)/1500*2*rho-rho; X, Y = np.meshgrid(g, g); D = X*X+Y*Y < rho*rho; v = spike(X, Y, np.hypot(X-n0, Y), n0)[D]; mn = min(mn, v.min()); avg.append(v.mean()/rho**2)
    hs = [spike(n0, 0., 10.**-m, n0)/n0**2 for m in (10, 100, 300)]                       # height near x0 at distance 10^-m, in units of |x0|^2: grows without bound
    rep(f'(5) x0 at distance {n0}: min u on grids {mn:.1e} >= 0; u/|x0|^2 at distance 1e-10, 1e-100, 1e-300 from x0: '+', '.join(f'{q:.0f}' for q in hs)+f' (unbounded); mean of u over D_rho / rho^2 <= {max(avg):.2f}', mn > -1e-15 and hs[2] > hs[1]+400 and hs[1] > hs[0]+200 and max(avg) < 1)
print('     so u = O(rho^2) fails pointwise for surfaces with H >= 0 and holds in measure, which is what part (b) proves and uses')
k = sp.symbols('k1:4', real=True); tr = sum(k); rep('(6) |K|^2-(tr K)^2+(2/3)(tr K)^2 >= 0', sp.simplify(sum(v**2 for v in k)-tr**2/3-sp.Rational(1, 3)*((k[0]-k[1])**2+(k[0]-k[2])**2+(k[1]-k[2])**2)) == 0)
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
