"""Checks for sections 1, 6 and 8 of solution.md.
(A) (remark in section 8) LO Remark 3.10 read literally forces zero mass: on Schwarzschild of mass M, along a t=const slice, for gauges V'(v), U'(u):
    lam_S' = d_u lam + F' d_v lam. With d_v log lam = O(r^{-w-1}) and lam-1/2 = O(r^{-w}), w>1, one gets M=0. Shown symbolically: the
    u-derivative term is -(m/(2 r^2))(1+o(1)) and cannot be cancelled.
(B) Energy identity along causal geodesics: E=lam*vdot-nu*udot obeys dE/ds = -r vdot^2 phi_v^2 + r udot^2 phi_u^2.
(C) d_u(r lam)=d_v(r nu)=-Omega^2/4 and the two Raychaudhuri equations in the form used (no sign assumption on lam, f).
(D) d_u m, d_v m in the metric form (1.1), no sign assumption.
(E) (E1) and (E2) from (1.1), with theta=r phi_v/lam, zeta=r phi_u/nu.
(F) d_u is parallel along outgoing cones and W^{-1} d_u is geodesic (used for the affine length in the definition of complete null infinity).
(G) geodesic equations of the four-dimensional metric -W du dv + r^2 (dtheta^2 + sin(theta)^2 dphi^2) from its Christoffel symbols: the equations
    for u and v in the form used in (B) and in the Lean definition CauchyDev.CausalGeodesic, and the conservation of the angular momentum."""
import sys, site
sys.path.append(site.getusersitepackages())
import sympy as sp
ok = True
def z(name, e):
    global ok; s = sp.simplify(e); ok &= (s == 0); print(('ok   ' if s == 0 else 'FAIL '), name, '' if s == 0 else s)
# (A)
r, m = sp.symbols('r m', positive=True); lam, nu = sp.Rational(1,2), -sp.Rational(1,2); f = 1-2*m/r
lam_u = (2*m/r)/(f*r)*lam*nu
print('(A) d_u lam at lam=1/2, nu=-1/2:', sp.series(lam_u.subs(r, 1/sp.Symbol('x', positive=True)), sp.Symbol('x', positive=True), 0, 4), ' (x=1/r)')
# (B),(C): metric form. unknowns r(u,v), W=Omega^2(u,v), phi(u,v)
u, v, s = sp.symbols('u v s'); R = sp.Function('r')(u,v); W = sp.Function('W')(u,v); P = sp.Function('phi')(u,v)
Ru, Rv = R.diff(u), R.diff(v)
eqs = {R.diff(u,2): Ru*W.diff(u)/W - R*P.diff(u)**2, R.diff(v,2): Rv*W.diff(v)/W - R*P.diff(v)**2, R.diff(u,v): -W/(4*R)-Ru*Rv/R}
z('(C) d_u(r r_v) = -W/4', (R*Rv).diff(u).subs(eqs)+W/4); z('(C) d_v(r r_u) = -W/4', (R*Ru).diff(v).subs(eqs)+W/4)
z('(C) d_u(r_u/W) = -r phi_u^2/W', (Ru/W).diff(u).subs(eqs)+R*P.diff(u)**2/W); z('(C) d_v(r_v/W) = -r phi_v^2/W', (Rv/W).diff(v).subs(eqs)+R*P.diff(v)**2/W)
Mm = R*(1+4*Ru*Rv/W)/2            # m from 1-2m/r = -4 r_u r_v/Omega^2, no sign assumption
z('(D) d_u m = -2 r^2 r_v phi_u^2/W', Mm.diff(u).subs(eqs)+2*R**2*Rv*P.diff(u)**2/W); z('(D) d_v m = -2 r^2 r_u phi_v^2/W', Mm.diff(v).subs(eqs)+2*R**2*Ru*P.diff(v)**2/W)
fm = 1-2*Mm/R; thm, zem = R*P.diff(v)/Rv, R*P.diff(u)/Ru
z('(E1) d_u lam = (mu/(f r)) lam nu', R.diff(u,v).subs(eqs)-(1-fm)/(fm*R)*Ru*Rv)
z('(E2) d_v m = f lam theta^2/2', Mm.diff(v).subs(eqs)-fm*Rv*thm**2/2); z('(E2) d_u m = f nu zeta^2/2', Mm.diff(u).subs(eqs)-fm*Ru*zem**2/2)
# (F) d_u is parallel along outgoing cones: Christoffel symbols Gamma^a_{uv}, a=u,v, of the metric -W du dv vanish
gq = sp.Matrix([[0,-W/2],[-W/2,0]]); gqi = gq.inv(); co = [u,v]
Gq = lambda a,b,c: sum(gqi[a,d]*(gq[d,b].diff(co[c])+gq[d,c].diff(co[b])-gq[b,c].diff(co[d])) for d in range(2))/2
z('(F) Gamma^u_uv', Gq(0,0,1)); z('(F) Gamma^v_uv', Gq(1,0,1)); z('(F) Gamma^u_uu = d_u log W', Gq(0,0,0)-W.diff(u)/W); z('(F) Gamma^v_uu', Gq(1,0,0))
ud, vd, L = sp.symbols('ud vd L')      # udot, vdot, angular momentum; metric -W du dv + r^2 dS^2, thdot = L/r^2
# geodesic equations from the Lagrangian (1/2)(-W udot vdot + r^2 thdot^2)
udd = -W.diff(u)/W*ud**2 - 2*Rv*L**2/(R**3*W); vdd = -W.diff(v)/W*vd**2 - 2*Ru*L**2/(R**3*W)
Edot = (Rv.diff(u)*ud+Rv.diff(v)*vd)*vd + Rv*vdd - (Ru.diff(u)*ud+Ru.diff(v)*vd)*ud - Ru*udd
z('(B) dE/ds', Edot.subs(eqs) - (-R*vd**2*P.diff(v)**2 + R*ud**2*P.diff(u)**2))
z('(B) norm conserved', (-(W.diff(u)*ud+W.diff(v)*vd)*ud*vd - W*(udd*vd+ud*vdd)) + (-2*L**2/R**3)*(Ru*ud+Rv*vd))
# (G) the same geodesic equations from the Christoffel symbols of the four-dimensional metric
th, ph, td, pd = sp.symbols('theta varphi td pd'); X4 = [u, v, th, ph]; V4 = [ud, vd, td, pd]
g4 = sp.Matrix([[0,-W/2,0,0],[-W/2,0,0,0],[0,0,R**2,0],[0,0,0,R**2*sp.sin(th)**2]]); g4i = g4.inv()
G4 = lambda a,b,c: sum(g4i[a,d]*(g4[d,b].diff(X4[c])+g4[d,c].diff(X4[b])-g4[b,c].diff(X4[d])) for d in range(4))/2
acc = [-sum(G4(a,b,c)*V4[b]*V4[c] for b in range(4) for c in range(4)) for a in range(4)]
L2 = R**4*(td**2+sp.sin(th)**2*pd**2)      # square of the angular momentum
z('(G) equation for u', acc[0]-udd.subs(L, sp.sqrt(L2))); z('(G) equation for v', acc[1]-vdd.subs(L, sp.sqrt(L2)))
z('(G) angular momentum conserved', sum(L2.diff(X4[a])*V4[a] for a in range(4)) + L2.diff(td)*acc[2] + L2.diff(pd)*acc[3])
print('ALL OK' if ok else 'FAILED'); sys.exit(not ok)
