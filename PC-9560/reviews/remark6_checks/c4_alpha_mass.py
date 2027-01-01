"""(f): 1. property (alpha) directly on explicit Minkowski folds (flat analogue), A_* = C r^4: the minimum of R_g * r^4 (rescaled units; R_g r^6 in the
original ones) tends to -infinity and the fold lies at distance <= rho^2/4 = O(r^4) = o(r^2) from the boundary.  (50 digits: 1-a^2 is far below double precision.)
2. m(X') > V sqrt(a^2-|b|^2) r^3 for random a>|b|, eps, c_eps.   3. the Gauss formula used in 1 against a direct curvature computation for the slice t=f."""
import numpy as np, math
import mpmath as mp
mp.mp.dps = 50
rng = np.random.default_rng(2)
V = 4*math.pi/3
ok = True
for _ in range(100000):
    b = rng.normal(size=3); a = np.linalg.norm(b)*(1+rng.exponential()*rng.choice([1e-6,1e-2,1])); e = rng.uniform(1e-6,.25); c = rng.uniform(0, V*((1+e)**3-1))
    E = (V+c)*a+8*math.pi*e; P = (V+c)*np.linalg.norm(b); ok &= E*E-P*P > V*V*(a*a-b@b)
print('2. E_eps^2-|P_eps|^2 > V^2(a^2-|b|^2) for 1e5 random parameters:', ok)
def R(G, Gp, Gpp, s, th):
    """R_g = |K|^2-(tr K)^2 for the slice t = s G(theta) of Minkowski space (vacuum)"""
    W2 = 1-G*G-Gp*Gp; assert W2 > 0
    # orthonormal frame (e_s, e_th, e_phi): df = (G, G', 0), Hess f = diag(0, (G''+G)/s, (G+cot(th) G')/s)
    H2, H3 = (Gpp+G)/s, (G+Gp/mp.tan(th))/s
    gi22 = (1-G*G)/W2; k2, k3 = H2*gi22/mp.sqrt(W2), H3/mp.sqrt(W2)        # eigenvalues of g^-1 K: 0, k2, k3
    return -2*k2*k3
# 3: direct curvature of the axisymmetric metric g = delta - df^2 by finite differences (50 digits)
def Rdirect(Gfun, s, th):
    h = mp.mpf(10)**-10
    def g(s, t):
        G, Gp = Gfun(t), mp.diff(Gfun, t); return mp.matrix([[1-G*G, -G*s*Gp, 0],[-G*s*Gp, s*s*(1-Gp**2), 0],[0,0,(s*mp.sin(t))**2]])
    def Gam(s, t):
        gi = g(s,t)**-1; d = [(g(s+h,t)-g(s-h,t))/(2*h), (g(s,t+h)-g(s,t-h))/(2*h), mp.zeros(3)]
        return [[[sum(gi[k,l]*(d[i][l,j]+d[j][l,i]-d[l][i,j])/2 for l in range(3)) for j in range(3)] for i in range(3)] for k in range(3)]
    H = mp.mpf(10)**-8
    G0 = Gam(s,th); gp, gm, tp, tm = Gam(s+H,th), Gam(s-H,th), Gam(s,th+H), Gam(s,th-H)
    dG = lambda m,k,i,j: [(gp[k][i][j]-gm[k][i][j])/(2*H), (tp[k][i][j]-tm[k][i][j])/(2*H), mp.mpf(0)][m]
    gi = g(s,th)**-1
    return sum(gi[i,j]*sum(dG(k,k,i,j)-dG(j,k,i,k)+sum(G0[k][k][l]*G0[l][i][j]-G0[k][j][l]*G0[l][i][k] for l in range(3)) for k in range(3)) for i in range(3) for j in range(3))
Gf = lambda t: mp.sin(7*t)/10+mp.cos(3*t)/20; t0, s0 = mp.mpf('1.1'), mp.mpf('1.01')
print('3. Gauss formula vs direct scalar curvature:', mp.nstr(R(Gf(t0), mp.diff(Gf,t0), mp.diff(Gf,t0,2), s0, t0), 12), mp.nstr(Rdirect(Gf, s0, t0), 12))
for r in ['0.3', '0.1', '0.03', '0.01', '0.001']:
    r = mp.mpf(r); A = r**4; rho = mp.sqrt(A/8)                              # 4 rho^2 = A/2
    hh = rho**2/4; d = (A/2/(4*mp.pi))**2                                    # 1-a^2 = d: the folded part has area <= A/2
    a2 = 1-d; a = mp.sqrt(a2); lin = 40/hh; p = mp.sqrt(d)/lin/2             # amplitude p so small that |(chi s)'| p < sqrt(1-a^2)/2
    th = [2*rho+(mp.pi-4*rho)*k/60 for k in range(61)]
    vals = [R(p/8*sg, a*s2, a*c, 1+hh/2, t) for t in th for sg in (-1, 1) for s2, c in ((1, 0), (-1, 0), (.7, 1/p), (-.7, 1/p), (.7, -1/p), (-.7, -1/p))]
    print(f'1. r={mp.nstr(r,3)}: rho={mp.nstr(rho,2)}, fold at distance <= {mp.nstr(hh/r**2,2)} r^2 from the boundary, 1-a^2={mp.nstr(d,2)}, min R_g r^4 = {mp.nstr(min(vals)*r**4,3)}, max = {mp.nstr(max(vals)*r**4,3)}')
