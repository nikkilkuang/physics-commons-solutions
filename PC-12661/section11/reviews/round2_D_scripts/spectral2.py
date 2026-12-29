"""Independent test of Lemma B.7 (regularity of Y at the poles and at the two points where the axis meets r=R), of 'alpha=0 on Gamma',
and of the flux bookkeeping in (2.8) (no flux at axis and poles, flux at infinity = 16 pi m), for a NON-spherical f.
g = flat metric on r >= r0, b = rho, N = 1, qbar = q + df^2, f(x,c) smooth on {r0<=r<=R}, x=log r, c=cos(theta), f=T on r=r0, f=0 on r=R.
rho_bar = sin(theta) y(x,c), y a tensor polynomial.  If Y is smooth up to every boundary point (poles, corners) convergence is exponential.
"""
import numpy as np, sympy as sp, sys
from numpy.polynomial import legendre as Lg
r0, R, T = 1.0, 5.0, 1.7
X, c = sp.symbols('X c', real=True); r = sp.exp(X); xi = (X-sp.log(r0))/(sp.log(R)-sp.log(r0))
f = T*(1-xi)*(1+sp.Rational(3,10)*xi*c+sp.Rational(9,10)*xi*(1-xi)*c**2*2+sp.Rational(1,2)*xi*sp.sin(3*c+2*xi)*(1-xi))   # f=T on r0, 0 on R
fx, fc = sp.diff(f, X), sp.diff(f, c)
F = sp.lambdify((X, c), f, 'numpy'); FX = sp.lambdify((X, c), fx, 'numpy'); FC = sp.lambdify((X, c), fc, 'numpy')
# scalar curvature of gbar = delta + df^2 (graph in R^4): Rbar = [ (tr_gbar D2f)^2 - |D2f|^2_gbar ]/(1+|df|^2); orthonormal frame (r,theta,phi)
s = sp.sqrt(1-c**2)
frr = (sp.diff(f, X, 2)-fx)/r**2                       # f_{;rr}
ft = -s*fc; ftt = -s*sp.diff(ft, c)                      # d/dtheta = -s d/dc
Hrt = (-s*sp.diff(fx, c)-ft)/r**2                       # (f_{r theta}-f_theta/r)/r
Htt = (ftt+fx)/r**2; Hpp = (fx-c*fc)/r**2              # f_phiphi/(r sin)^2 = f_r/r + cot f_theta/r^2
g1, g2 = fx/r, ft/r; W2 = 1+g1**2+g2**2
Gi = sp.eye(3)-sp.Matrix([g1, g2, 0])*sp.Matrix([[g1, g2, 0]])/W2; D2 = sp.Matrix([[frr, Hrt, 0], [Hrt, Htt, 0], [0, 0, Hpp]])
M_ = Gi*D2; Rb = ((M_.trace())**2-(M_*M_).trace())/W2
RB = sp.lambdify((X, c), Rb, 'numpy')
def run(M, nq=220):
    lx, wx = Lg.leggauss(nq); a, b = np.log(r0), np.log(R); x = a+(b-a)*(lx+1)/2; wx = wx*(b-a)/2
    nt = 2*nq; th = (np.arange(nt)+.5)*np.pi/nt; wt = np.full(nt, np.pi/nt); C, Sn = np.cos(th), np.sin(th)
    Px = Lg.legvander(lx, M); Dx = np.stack([Lg.legval(lx, Lg.legder(np.eye(M+1)[i])) for i in range(M+1)], 1)*2/(b-a)
    Pc = Lg.legvander(C, M); Dc = np.stack([Lg.legval(C, Lg.legder(np.eye(M+1)[i])) for i in range(M+1)], 1)
    XX, CC = np.meshgrid(x, C, indexing='ij'); e2 = np.exp(-2*XX); fX = FX(XX, CC); fT = -np.sqrt(1-CC**2)*FC(XX, CC)
    CS = np.sqrt(1+e2*(fX**2+fT**2)); Axx = CS-e2*fX**2/CS; Att = CS-e2*fT**2/CS; Axt = -e2*fX*fT/CS; w = wx[:, None]*wt[None, :]
    # basis: u = sin(th) P_i(x) P_j(c): u_x = Dx_i * (sin P_j); u_th = P_i * (c P_j - sin^2 P_j')
    s0 = Sn[:, None]*Pc; s1 = C[:, None]*Pc-(Sn**2)[:, None]*Dc; n = M+1
    def form(A, B1, B2, T1, T2):  # sum_q A w (B1_i T1_j)(B2_k T2_l)
        t = np.einsum('qp,pj,pl->qjl', A*w, T1, T2, optimize=True); return np.einsum('qi,qk,qjl->ijkl', B1, B2, t, optimize=True).reshape(n*n, n*n)
    K = form(Axx, Dx, Dx, s0, s0)+form(Att, Px, Px, s1, s1); Z = form(Axt, Dx, Px, s0, s1); K = K+Z+Z.T
    e = np.ones(n); kk = np.arange(1, M+3)                                    # P_i(1)=1; sine coefficients of sin*P_j on r=R
    sc = 2/nt*np.sin(np.outer(kk, th))@s0
    ext = np.pi/2*sc.T@(kk[:, None]*sc); K += np.einsum('i,k,jl->ijkl', e, e, ext).reshape(n*n, n*n)
    rhs = np.outer(e, 2*R*np.pi/2*sc[0]).ravel(); co = np.linalg.solve(K, rhs).reshape(n, n)
    ev = lambda l, cc, dx=0, dc=0: Lg.legval2d(l, cc, Lg.legder(Lg.legder(co, dx, axis=0), dc, axis=1) if dx or dc else co)*(2/(b-a))**dx
    ys = lambda lxx, cc: ev(lxx, cc)                                          # y; Y = y/r
    # --- alpha near the axis, Y at poles and at the corners
    out = {'Y pole N': ys(-1., 1.)/r0, 'Y pole S': ys(-1., -1.)/r0, 'Y corner N': ys(1., 1.)/R, 'Y corner S': ys(1., -1.)/R}
    gl = np.linspace(-1, 1, 201); ct = np.cos(np.linspace(0, np.pi, 401)); out['min Y'] = (Lg.leggrid2d(gl, ct, co)/np.exp(a+(b-a)*(gl[:, None]+1)/2)).min()
    def alpha(l, cc):
        xx = a+(b-a)*(l+1)/2; e2_ = np.exp(-2*xx); sn2 = 1-cc**2; y = ev(l, cc); yx = ev(l, cc, 1, 0); yc = ev(l, cc, 0, 1)
        ux = np.sqrt(sn2)*yx; ut = cc*y-sn2*yc; fx_ = FX(xx, cc); ft_ = -np.sqrt(sn2)*FC(xx, cc); C2 = 1+e2_*(fx_**2+ft_**2)
        gr = e2_*(ux**2+ut**2-e2_*(fx_*ux+ft_*ut)**2/C2); return np.log(y/np.exp(xx))-.5*np.log(gr)
    eps = 1e-4; out['alpha/sin^2 at pole'] = alpha(-1., 1-eps)/(1-(1-eps)**2); out['alpha/sin^2 at corner(in)'] = alpha(1., 1-eps)/(1-(1-eps)**2)
    # --- mass formula with Gauss-Legendre nodes in c (sin(theta) dtheta = dc)
    C, wc = Lg.leggauss(200); Sn = np.sqrt(1-C**2); wt = wc/Sn; Pc = Lg.legvander(C, M); Dc = np.stack([Lg.legval(C, Lg.legder(np.eye(M+1)[i])) for i in range(M+1)], 1); th = np.arccos(C)
    XX, CC = np.meshgrid(x, C, indexing='ij'); e2 = np.exp(-2*XX); fX = FX(XX, CC); fT = -np.sqrt(1-CC**2)*FC(XX, CC)
    CS = np.sqrt(1+e2*(fX**2+fT**2)); Axx = CS-e2*fX**2/CS; Att = CS-e2*fT**2/CS; Axt = -e2*fX*fT/CS; w = wx[:, None]*wt[None, :]
    y = Px@co@Pc.T; yx = Dx@co@Pc.T; yc = Px@co@Dc.T; rho = y*Sn; rr = np.exp(XX); Y = y/rr
    I1 = (2*np.pi*Y*RB(XX, CC)*CS*rr**3*Sn*w).sum()                            # Y Rbar C_S dV, dV = 2 pi r^3 sin dx dth
    Ux = yx/y-1; Ut = -Sn*yc/y; I2 = (2*2*np.pi*rho*(Axx*Ux**2+2*Axt*Ux*Ut+Att*Ut**2)*w).sum()      # 2 int |dU|^2 dx inside
    # outside: rho_bar = r sin + sum a_k (R/r)^k sin k th
    g = sc@co.sum(0); ak = g.copy(); ak[0] -= R; m2 = 160; q, wq = Lg.leggauss(m2); tt = (q+1)/2; wq = wq/2       # t=R/r in (0,1)
    kk1 = kk; sk = np.sin(np.outer(th, kk1)); ck = np.cos(np.outer(th, kk1))
    tk = tt[:, None]**kk1; ro = R/tt[:, None]*Sn+tk@(ak[:, None]*sk.T); h_ = ro/(R/tt[:, None]*Sn); rx = R/tt[:, None]*Sn-tk@((kk1*ak)[:, None]*sk.T); rt = R/tt[:, None]*C+tk@((kk1*ak)[:, None]*ck.T)
    Ux = rx/ro-1; Ut = rt/ro-C/Sn; I3 = (2*2*np.pi*ro*(Ux**2+Ut**2)*(wq/tt)[:, None]*wt).sum()
    cs0 = np.sqrt(1+np.exp(-2*a)*FX(a, C)**2); csR = np.sqrt(1+np.exp(-2*b)*FX(b, C)**2)
    yS = Lg.legval(-1., co)@Pc.T; yR = Lg.legval(1., co)@Pc.T; dA = 2*np.pi*Sn*wt
    B1 = -2*(yS/r0*(2/r0)/cs0*r0**2*dA).sum(); B2 = 2*(yR/R*(2/R)*(1/csR-1)*R**2*dA).sum()
    fine = np.linspace(0, np.pi, 200001); rs = np.sin(fine)*Lg.legval(np.cos(fine), Lg.legval(-1., co)); B3 = 4*np.pi**2*rs.max()
    out['max rho/(pi R)'] = max((Lg.leggrid2d(gl, ct, co)*np.sin(np.linspace(0, np.pi, 401))).max(), rho.max())/(np.pi*R)
    out['terms'] = [round(v, 6) for v in (I1, I2, I3, B1, B2, B3)]; out['sum (should be 16 pi m = 0)'] = I1+I2+I3+B1+B2+B3
    return out, co
prev = None
for M in (6, 10, 16, 24, 32):
    o, co = run(M); print('degree', M); [print('   ', k, ':', v) for k, v in o.items()]
