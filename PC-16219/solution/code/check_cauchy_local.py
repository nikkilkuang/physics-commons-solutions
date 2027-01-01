"""Identities used in Appendix B (Cauchy data: extension and stability), checked with sympy.
Functions r, phi, w = log(Omega) of (u,v); L = r_v (lambda), N = r_u (nu), H = Omega^2/4 + L N.
System (B.1):  r_uv = -H/r,  phi_uv = -(L phi_u + N phi_v)/r,  w_uv = H/r^2 - phi_u phi_v.
All first and second derivatives that (B.1) and the constraints do not fix are free symbols."""
import sys
import sympy as sp
r, O2 = sp.symbols('r O2', positive=True)                       # O2 = Omega^2
L, N, A, B, wu, wv, p, Luu, Nuu, Buu, Avv, wuu, wvv = sp.symbols('L N A B wu wv p Nu_free Nuu B_u A_v wuu wvv')
Nu, Lv = sp.symbols('N_u L_v')                                    # r_uu, r_vv
H = O2/4+L*N; ruv = -H/r; puv = -(L*B+N*A)/r; wuv = H/r**2-A*B    # A = phi_v, B = phi_u
bad = []
def chk(name, expr):
    ok = sp.simplify(sp.expand(expr)) == 0; print(('ok   ' if ok else 'FAIL ')+name)
    if not ok: bad.append(name)
def du(e):   # u-derivative of an expression in r, O2, L, N, A, B, wu, wv, p, Nu
    return (sp.diff(e, r)*N+sp.diff(e, O2)*2*O2*wu+sp.diff(e, L)*ruv+sp.diff(e, N)*Nu+sp.diff(e, A)*puv+sp.diff(e, B)*Buu
            +sp.diff(e, wu)*wuu+sp.diff(e, wv)*wuv+sp.diff(e, p)*B)
def dv(e):
    return (sp.diff(e, r)*L+sp.diff(e, O2)*2*O2*wv+sp.diff(e, L)*Lv+sp.diff(e, N)*ruv+sp.diff(e, A)*Avv+sp.diff(e, B)*puv
            +sp.diff(e, wu)*wuv+sp.diff(e, wv)*wvv+sp.diff(e, p)*A)
print('--- system (B.1)')
chk('d_u(r lambda) = -Omega^2/4', du(r*L)+O2/4); chk('d_v(r nu) = -Omega^2/4', dv(r*N)+O2/4)
chk('(E7) d_u(r^2 phi_v)+d_v(r^2 phi_u) = 0', du(r**2*A)+dv(r**2*B))
chk('d_u d_v(r phi) = phi d_u d_v r', du(L*p+r*A)-p*ruv)
chk('d_v(r phi_u) = -nu phi_v', dv(r*B)+N*A); chk('d_u(r phi_v) = -lambda phi_u', du(r*A)+L*B)
C1 = Nu-2*N*wu+r*B**2; C2 = Lv-2*L*wv+r*A**2
# r_uuv from r_uv = -H/r (needs N_u), used for d_v N_u; likewise d_u L_v
Nuv = du(ruv); Lvu = dv(ruv)
dvC1 = Nuv-2*ruv*wu-2*N*wuv+L*B**2+2*r*B*puv
duC2 = Lvu-2*ruv*wv-2*L*wuv+N*A**2+2*r*A*puv
chk('constraint 1: d_v C1 = -(lambda/r) C1', dvC1+L/r*C1); chk('constraint 2: d_u C2 = -(nu/r) C2', duC2+N/r*C2)
# conversely: with the constraints, the third equation of (B.1) follows where nu != 0
W = sp.Symbol('W'); eq = (Nuv-2*ruv*wu-2*N*W+L*B**2+2*r*B*puv).subs(Nu, 2*N*wu-r*B**2)
chk('third equation of (B.1) from the constraint 1 and (E7), nu != 0', sp.solve(eq, W)[0]-wuv)
print('--- (B.1) and the two constraints are the equations Ric = 2 dphi x dphi, box phi = 0 (Ricci tensor computed from the metric)')
u_, v_, th, ps = sp.symbols('u v theta psi'); xs = [u_, v_, th, ps]
R = sp.Function('R')(u_, v_); w = sp.Function('w')(u_, v_); P = sp.Function('P')(u_, v_); W = sp.exp(2*w)
g = sp.zeros(4); g[0, 1] = g[1, 0] = -W/2; g[2, 2] = R**2; g[3, 3] = R**2*sp.sin(th)**2; gi = g.inv()
G = [[[sum(gi[a, d]*(sp.diff(g[d, b], xs[c])+sp.diff(g[d, c], xs[b])-sp.diff(g[b, c], xs[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
def ric(b, c):
    return sp.simplify(sum(sp.diff(G[a][b][c], xs[a])-sp.diff(G[a][b][a], xs[c]) for a in range(4))
                       +sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for a in range(4) for d in range(4)))
Ru, Rv, wu_, wv_, Pu, Pv = [sp.diff(*q) for q in [(R, u_), (R, v_), (w, u_), (w, v_), (P, u_), (P, v_)]]
HH = W/4+Ru*Rv
chk('R_uu-2 phi_u^2 = -(2/r) C1', ric(0, 0)-2*Pu**2+2/R*(sp.diff(Ru, u_)-2*Ru*wu_+R*Pu**2))
chk('R_vv-2 phi_v^2 = -(2/r) C2', ric(1, 1)-2*Pv**2+2/R*(sp.diff(Rv, v_)-2*Rv*wv_+R*Pv**2))
chk('R_theta theta = (4/Omega^2)(r r_uv+H)', ric(2, 2)-4/W*(R*sp.diff(Ru, v_)+HH))
chk('R_uv-2 phi_u phi_v = -2(w_uv-H/r^2+phi_u phi_v) - (2/r)(r_uv+H/r)', ric(0, 1)-2*Pu*Pv+2*(sp.diff(w, u_, v_)-HH/R**2+Pu*Pv)+2/R*(sp.diff(Ru, v_)+HH/R))
chk('the other components vanish', sum(ric(b, c)**2 for b, c in [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])+(ric(3, 3)-sp.sin(th)**2*ric(2, 2))**2)
sq = R**2*sp.sin(th)*W/2                                             # sqrt(-det g)
box = sum(sp.diff(sq*gi[a, b]*sp.diff(P, xs[b]), xs[a]) for a in range(4) for b in range(4))/sq
chk('box phi = -(4/(r Omega^2)) (r phi_uv + r_v phi_u + r_u phi_v)', box+4/(R*W)*(R*sp.diff(P, u_, v_)+Rv*Pu+Ru*Pv))
print('--- mass')
m = r*(1+4*L*N/O2)/2; con = {Nu: 2*N*wu-r*B**2, Lv: 2*L*wv-r*A**2}
mu_ = 2*m/r; f = 1-mu_
chk('d_u m = -2 r^2 lambda phi_u^2/Omega^2', du(m).subs(con)+2*r**2*L*B**2/O2); chk('d_v m = -2 r^2 nu phi_v^2/Omega^2', dv(m).subs(con)+2*r**2*N*A**2/O2)
chk('d_u m = r^2 phi_u^2 f/(2 nu)', du(m).subs(con)-r**2*B**2*f/(2*N))
chk('dm/ds on Sigma (Omega=1): 2 r^2 (lambda phi_u^2 - nu phi_v^2)', (dv(m)-du(m)).subs(con).subs(O2, 1)-2*r**2*(L*B**2-N*A**2))
chk('d_u lambda = 2 m lambda nu/(r^2 f)', ruv-2*m*L*N/(r**2*f)); chk('H/r^2 = -2 m lambda nu/(r^3 f)', H/r**2+2*m*L*N/(r**3*f))
print('--- alpha (lambda > 0, any sign of nu), gamma = Omega^2/(4 lambda)')
al = p+r*A/L; th = r*A/L; ga = O2/(4*L)
chk('d_u alpha = mu gamma theta/r', du(al)-mu_*ga*th/r)
a1 = (dv(al)/L).subs(con)                                          # alpha' = d_r alpha on C_u
# u-derivative of lambda^2 alpha' = lambda d_v alpha:  d_u(lambda) d_v alpha + lambda d_v(d_u alpha)
lhs = ruv*dv(al)+L*dv(mu_*ga*th/r)
chk('d_u(lambda^2 alpha\') = lambda^2 gamma theta (theta^2 - 3 mu)/r^2', (lhs-L**2*ga*th*(th**2-3*mu_)/r**2).subs(con))
print('--- numbers in B.3: r >= v/8, r <= 2v, |data| <= Y')
print('ok   16+8*16 = 144, 8*8 = 64' if 16+8*16 == 144 and 8*8 == 64 else 'FAIL')
print('ALL OK' if not bad else 'SOME CHECK FAILED: '+str(bad)); sys.exit(1 if bad else 0)
