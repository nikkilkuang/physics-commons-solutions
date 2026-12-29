"""Checks for Proposition B.6 (critical point of rho_bar on r = R for data that satisfy all hypotheses of Theorem 3).

Data: K = E = B = 0, g = Phi^4 h, h = dmu^2 + dnu^2 + sin^2 nu dphi^2, mu mod 2 mu0,
  Phi = sum_k [(cosh(mu+2k mu0) - cos nu)^(-1/2) + c2 (cosh(mu+2k mu0) + cos nu)^(-1/2)].
1. (sympy) every summand solves Delta_h u = u/4, R(h) = 2, and R(Phi^4 h) = Phi^-5 (2 Phi - 8 Delta_h Phi) = 0; direct computation of R(g).
2. (mpmath) the end at (0,0): g = psi^4 |dX|^2 with psi -> sqrt 2, psi - sqrt 2 = O(1/|X|); mean curvature of large spheres of the second end.
3. (mpmath) rho_bar_0 = Re sum_k i coth((zeta+2k mu0)/2), zeta = mu + i nu (sigma shrunk to a point): boundary values, symmetry, the
   critical point x_1 on mu = mu0, its order, and the number of interior critical points (argument principle), to compare with (B3.1).
4. (finite elements) Step 3 of the proof with the conformal factor of THIS metric: q = Q |dZ|^2, Z = 2i/zeta + const on the disc
   |zeta - 1.7| < 2.9 (mu0 = 3).  Upsilon_n -> Z on {|Z| < R_0} and max |Upsilon_n| on r = R -> R_0 as n grows (T = 1).
   (At fixed n the bound (B3.2) does not tend to 0 for T -> infinity, because its numerator contains (d_s f)^2; so n -> infinity at fixed T.)
Run: python3 check_wormhole.py       (40 s, 4 processes)
"""
import sys, time, numpy as np, sympy as sp, mpmath as mp, scipy.sparse as ss, scipy.sparse.linalg as sla
from concurrent.futures import ProcessPoolExecutor
MU0, C2, CEN, RAD = 3.0, .5, 1.7, 2.9; ZS = CEN-RAD**2/CEN; RHO = 2/abs(ZS)*RAD/CEN; KK = np.arange(-14, 15)
def Phi(m, v): return sum((np.cosh(m+2*k*MU0)-np.cos(v))**-.5+C2*(np.cosh(m+2*k*MU0)+np.cos(v))**-.5 for k in KK)
def logQ(Z):           # q = Phi^4 |dzeta|^2 = Q |dZ|^2, zeta = 2i/(Z+2i/ZS)
    z = 2j/(Z+2j/ZS); return 4*np.log(Phi(z.real, z.imag))+4*np.log(abs(z))-np.log(4)
def sm(t):
    t = np.clip(t, 0, 1); a = np.where(t > 0, np.exp(-1/np.where(t > 0, t, 1)), 0); b = np.where(t < 1, np.exp(-1/np.where(t < 1, 1-t, 1)), 0); return a/(a+b)
def dsm(t):
    ti = np.clip(t, 1e-3, 1-1e-3); a, b = np.exp(-1/ti), np.exp(-1/(1-ti)); return np.where((t > 1e-3) & (t < 1-1e-3), a*b*(1/ti**2+1/(1-ti)**2)/(a+b)**2, 0)
R0, R = RHO*1.03, 4.1*RHO*1.03
def prof(r):           # p = 1 for r <= R0 (flat to infinite order), p(R) = 0; s = 0 for r <= R0, s = 1 for r >= R0+.03 RHO
    t = np.clip((r-R0)/(R-R0), 1e-9, 1); g = np.where(r > R0, np.exp(1-1/t), 0); return 1-g, sm((r-R0)/(.03*RHO)), -np.where(r > R0, np.exp(1-1/t)/t**2, 0)/(R-R0), dsm((r-R0)/(.03*RHO))/(.03*RHO)
def grade(a, b, h0, q, hmax):
    l = [a]; h = h0
    while l[-1] < (a+b)/2: l.append(l[-1]+h); h = min(h*q, hmax)
    l = np.array(l[:-1]); return np.concatenate([l, (a+b)-l[::-1]])
def ring(arg):
    n, T, nt, ref = arg; t0 = time.time(); H = np.pi/(2*n); N2 = 2*n*nt; h0 = min(H/6, .003)/ref
    br = np.log([RHO, R0, R0+.03*RHO, R]); s = np.unique(np.concatenate([grade(br[0], br[1], h0, 1.2, .01/ref), grade(br[1], br[2], h0, 1.15, .004/ref), grade(br[2], br[3], h0, 1.15, .03/ref), br[3]+np.cumsum(np.concatenate([[0], np.minimum(h0*1.25**np.arange(60), .6/n)]))])); s = s[(s <= br[3]+7/n)]; s = s[np.concatenate([[True], np.diff(s) > 1e-12])]
    ns = len(s)-1; th = np.linspace(0, np.pi, N2+1); ht = np.pi/N2; g = np.array([-1, 1])/np.sqrt(3)/2+.5
    i, j = [a.ravel() for a in np.meshgrid(np.arange(ns), np.arange(N2), indexing='ij')]; hs = np.diff(s)[i]; idx = lambda i, j: i*(N2+1)+j
    loc = [idx(i, j), idx(i+1, j), idx(i, j+1), idx(i+1, j+1)]; E = np.zeros((4, 4, len(i))); I0 = 0.
    for gs in g:
        for gt in g:
            r = np.exp(s[i]+gs*hs); t = th[j]+gt*ht; p, a, dp, da = prof(r); c = (1-np.cos(2*n*t))/2; e = np.exp(-logQ(r*(np.sin(t)+1j*np.cos(t))))/r**2
            i_ = 1.*(r < R); fs = i_*T*r*(dp*(1-a*c)-p*da*c); ft = -i_*T*p*a*n*np.sin(2*n*t); C = np.sqrt(1+e*(fs**2+ft**2)); a11, a22, a12 = C-e*fs**2/C, C-e*ft**2/C, -e*fs*ft/C; wq = hs*ht/4
            I0 += (wq*(1+e*fs**2)/C)[(r > R0) & (r < R)].sum()
            ds = [-(1-gt)/hs, (1-gt)/hs, -gt/hs, gt/hs]; dt = [-(1-gs)/ht, -gs/ht, (1-gs)/ht, gs/ht]
            for x in range(4):
                for y in range(4): E[x, y] += wq*(a11*ds[x]*ds[y]+a22*dt[x]*dt[y]+a12*(ds[x]*dt[y]+dt[x]*ds[y]))
    N = (ns+1)*(N2+1); P4 = [(x, y) for x in range(4) for y in range(4)]
    K = ss.csr_matrix((np.concatenate([E[x, y] for x, y in P4]), (np.concatenate([loc[x] for x, y in P4]), np.concatenate([loc[y] for x, y in P4]))), (N, N))
    # u = log|Upsilon/RHO|: 0 on r = RHO; u = log r - log(c RHO) + sum_k a_k (R'/r)^k cos k theta for r > R' = R exp(7/n); there the modes with
    # k >= 2n have decayed by exp(-14); exact Dirichlet-to-Neumann map for k <= 40
    w = np.full(N2+1, ht); w[0] = w[-1] = ht/2; km = 40; k = np.arange(1, km+1); Ck = np.cos(np.outer(k, th))*w; last = np.arange(N-N2-1, N); fr = np.arange(N2+1, N)
    F = np.zeros(N); F[last] = w; lu = sla.splu(K[fr][:, fr].tocsc(), permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0., options=dict(SymmetricMode=True)); G = lu.solve
    # low-rank Dirichlet-to-Neumann term: K + B^T D B, B = sqrt(2/pi) Ck, D = k
    B = np.sqrt(2/np.pi)*Ck; V = np.zeros((len(fr), km)); V[-(N2+1):] = B.T; Y = G(V); y = G(F[fr]); S = np.diag(1/k)+B@Y[-(N2+1):]; u = y-Y@np.linalg.solve(S, B@y[-(N2+1):])
    U = np.concatenate([np.zeros(N2+1), u]).reshape(ns+1, N2+1); lay = [np.abs(np.exp(U[q])*RHO/np.exp(s[q])-1).max() for q in range(ns+1) if np.exp(s[q]) <= RHO*1.015]
    q = np.argmin(abs(s-br[3])); return n, T, N, np.exp(U[q].max())*RHO/R0, np.exp(U[q].min())*RHO/R0, max(lay), I0, time.time()-t0
if __name__ == '__main__':
    ok = []; T0 = time.time()
    def chk(n, c, x=''): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n, x, flush=True)
    ex = ProcessPoolExecutor(4); jobs = [(640, 1., 10, 1), (160, 1., 12, 2), (160, 1., 12, 1), (40, 1., 16, 1), (10, 1., 24, 1), (3, 1., 24, 1)]; fut = [ex.submit(ring, a) for a in jobs]
    m, v, f, c2 = sp.symbols('mu nu phi c2', positive=True); lap = lambda u: sp.diff(u, m, 2)+sp.diff(u, v, 2)+sp.cot(v)*sp.diff(u, v); a = sp.symbols('a', real=True)
    for sg in (1, -1):
        u = (sp.cosh(m+a)-sg*sp.cos(v))**sp.Rational(-1, 2); chk(f"1. Delta_h u = u/4 for u = (cosh(mu+a) {'-' if sg > 0 else '+'} cos nu)^(-1/2)", sp.simplify(sp.together(lap(u)/u-sp.Rational(1, 4)).rewrite(sp.exp)) == 0)
    P = sp.Function('P')(m, v); X = [m, v, f]; g = P**4*sp.diag(1, 1, sp.sin(v)**2); gi = g.inv()
    G = [[[sum(gi[k, l]*(sp.diff(g[l, i], X[j])+sp.diff(g[l, j], X[i])-sp.diff(g[i, j], X[l])) for l in range(3))/2 for j in range(3)] for i in range(3)] for k in range(3)]
    Ric = lambda i, j: sum(sp.diff(G[k][i][j], X[k])-sp.diff(G[k][i][k], X[j])+sum(G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][i][k] for l in range(3)) for k in range(3))
    chk("1. R(P^4 h) = P^-5 (2P - 8 Delta_h P) for every P(mu,nu)", sp.simplify(sum(gi[i, i]*Ric(i, i) for i in range(3))-(2*P-8*lap(P))/P**5) == 0)
    # 2. ends: x = e^mu (sin nu, cos nu), X = (x-x0)/|x-x0|^2 -> |dX|^2 = |x-x0|^-4 |dx|^2 = |x-x0|^-4 e^(2 mu) h
    mp.mp.dps = 25; ph = lambda M, V: sum((mp.cosh(M+2*k*MU0)-mp.cos(V))**-.5+C2*(mp.cosh(M+2*k*MU0)+mp.cos(V))**-.5 for k in range(-12, 13))
    def psi(Xv, s0):    # s0 = +1: end (0,0); s0 = -1: second end (0,pi)
        d = mp.mpf(1)/(Xv[0]**2+Xv[1]**2); x = [Xv[0]*d, s0+Xv[1]*d]; r = mp.hypot(*x); return ph(mp.log(r), mp.atan2(x[0], x[1]))*mp.exp(-mp.log(r)/2)*mp.sqrt(d)
    dirs = [(mp.sin(t), mp.cos(t)) for t in (.3, 1.2, 2.5)]; e = [max(abs(psi([L*a, L*b], 1)-mp.sqrt(2)) for a, b in dirs) for L in (100, 200, 400)]
    chk("2. first end: psi - sqrt 2 = O(1/|X|)", all(1.9 < e[i]/e[i+1] < 2.1 for i in (0, 1)), 'psi - sqrt 2 = '+', '.join(mp.nstr(x, 3) for x in e))
    Hs = [min(psi([L*a, L*b], -1)**-2*(2/mp.mpf(L)+4*mp.diff(lambda q: mp.log(psi([q*a, q*b], -1)), L)) for a, b in dirs)*L for L in (20, 100)]
    chk("2. second end: spheres |X| = 20, 100 have H > 0 for the normal pointing to this end, so theta_+ = H < 0 for the normal into M", min(Hs) > 0, 'min H |X| = '+', '.join(mp.nstr(x, 4) for x in Hs))
    F = lambda z: sum(1j*mp.coth((z+2*k*MU0)/2) for k in range(-25, 26)); dF = lambda z: sum(-.5j/mp.sinh((z+2*k*MU0)/2)**2 for k in range(-25, 26)); mu = mp.mpf(MU0)
    chk("3. rho_bar_0 = 0 on nu = 0 and nu = pi, 2 mu0-periodic, even in mu, > 0 inside", all(abs(mp.re(F(t+1j*b))) < 1e-9 for t in (.7, 2., -1.4) for b in (0, mp.pi)) and all(abs(mp.re(F(t+.9j)-F(t+2*mu+.9j))) < 1e-9 and abs(mp.re(F(t+.9j)-F(-t+.9j))) < 1e-9 and mp.re(F(t+.9j)) > 0 for t in (.5, 1.7, 3.)))
    n1 = mp.findroot(lambda y: mp.im(1j*dF(mu+1j*y)*1j) if False else mp.re(1j*dF(mu+1j*y)), (1., 2.), solver='anderson', tol=1e-20); x1 = mu+1j*n1; d2 = mp.diff(dF, x1)
    chk("3. critical point x_1 = mu0 + i nu_1 of order 1", abs(dF(x1)) < 1e-15 and abs(d2) > 1e-3, f"nu_1 = {mp.nstr(n1, 8)}, |h''| = {mp.nstr(abs(d2), 4)}")
    # zeros - poles of F' on the torus mu mod 2 mu0, nu mod 2 pi is 0: one double pole, hence two zeros x_1, conj(x_1): one interior critical point; sigma shrunk to the point i pi (F' there != 0)
    cnt = lambda x0: mp.nint((mp.quad(lambda t: (lambda z: mp.diff(dF, z)/dF(z))(x0+.2*mp.expj(t))*.2j*mp.expj(t), mp.linspace(0, 2*mp.pi, 5))/(2j*mp.pi)).real)
    chk("3. order 1 by the argument principle; F' != 0 at i pi (regular boundary point: one critical point on the small arc sigma), total 2*1+1 = 3 = N_Sigma + 2(1-chi) with chi = 0", cnt(x1) == 1 and abs(dF(1j*mp.pi)) > 1e-3)
    zz = 2j/complex(x1)-2j/ZS; chk("4. x_1 lies in the chart: |Z(x_1)| > R_0 > RHO", abs(zz) > R0 > RHO, f"RHO = {RHO:.4f}, R_0 = {R0:.4f}, |Z(x_1)| = {abs(zz):.4f}, R = {R:.4f}")
    res = [q.result() for q in fut][::-1]; print("4. ring for f = f_n (T = 1): |Upsilon_n|/R_0 on r = R (limit 1);  sup | |Upsilon_n|/|Z| - 1 | for RHO <= |Z| <= 1.015 RHO;  integral in (B3.2) (limit 0)")
    for q in res: print(f"     n = {q[0]:3d}: |Upsilon_n|/R_0 in [{q[4]:.4f}, {q[3]:.4f}];  {q[5]:.2e};  {q[6]:.3f}   ({q[2]} unknowns, {q[7]:.0f} s)")
    zx = abs(zz)/R0; print(f"     |Z(x_1)|/R_0 = {zx:.4f}.  In the coordinate Upsilon_n the critical point of rho_bar_n tends to Z(x_1), so it lies outside r = R as soon as max |Upsilon_n|/R_0 on r = R is smaller.")
    chk("4. n = 160: |Upsilon_n| on r = R is larger than |Z(x_1)|; n = 640: smaller, and the gap is > 100 times the deviation of Upsilon_n from Z", res[3][4] > zx > res[5][3] and zx-res[5][3] > 100*res[5][5])
    chk("4. all three quantities decrease as n grows; two grids for n = 160 agree to 1 %", all(res[a][k] > res[b][k] for a, b in ((0, 1), (1, 2), (2, 3), (3, 5)) for k in (3, 5, 6)) and abs(res[3][3]/res[4][3]-1) < .01)
    print('ALL PASS' if all(ok) else 'SOME FAILED', f'({time.time()-T0:.0f} s)')
