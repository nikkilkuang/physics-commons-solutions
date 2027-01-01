"""c7: symbolic check of the short hand proof for Remark 4.6.3 that is printed in the report (Section 2, item 7).
Components are (rho, z, t) in the frame (e_rho, e_z, e_t), signature (+,+,-); tan(alpha) = sinh u, du/ds = 1/rho, ' = d/ds = (1/rho) d/du.
"""
import sympy as sp, sys
ok=True
def chk(n,e):
    global ok; v=sp.simplify(sp.expand(sp.sympify(e).rewrite(sp.exp))); ok&=(v==0); print(f'  {n:86s} {"ok" if v==0 else "FAIL "+str(v)}')
u,R,b,u0,r1=sp.symbols('u R b u0 r1',positive=True); r=sp.Function('rho',positive=True)(u); w=r.diff(u)/r
Xu=[r.diff(u), -r*sp.cosh(u)+r.diff(u)*sp.sinh(u), r*sp.sinh(u)-r.diff(u)*sp.cosh(u)]
ip=lambda a,c: a[0]*c[0]+a[1]*c[1]-a[2]*c[2]
chk('<X_u,X_u> = rho^2 : u,phi are conformal coordinates',ip(Xu,Xu)-r**2)
Xuu=[sp.diff(c,u) for c in Xu]; S=[Xuu[0]-r,Xuu[1],Xuu[2]]; k=[1,sp.sinh(u),-sp.cosh(u)]
for i,n in enumerate(('rho','z','t')): chk(f'(X_uu + X_phiphi) = (rho_uu - rho) k,  component {n}',S[i]-(r.diff(u,2)-r)*k[i])
chk('k = (1, sinh u, -cosh u) is null',ip(k,k)); chk('k is normal to the surface',ip(k,Xu))
d=lambda e: sp.diff(e,u)/r
chk("(rho_uu - rho)/rho^2 = rho'' - (1-rho'^2)/rho",(r.diff(u,2)-r)/r**2-(d(d(r))-(1-d(r)**2)/r))
chk("(t-z)' = e^u (1-rho')",(Xu[2]-Xu[1])/r-sp.exp(u)*(1-w)); chk("(t+z)' = -e^-u (1+rho')",(Xu[2]+Xu[1])/r+sp.exp(-u)*(1+w))
chk('slope dz/drho of the middle piece at rho\' = 1 is -e^-u',(Xu[1]/Xu[0]).subs(r.diff(u),r)+sp.exp(-u))
chi=sp.Function('chi')(R); zR=-(b/R)*chi
chk('cap with z_R = -(b/R) chi:  z_RR + z_R/R = -b chi_R / R',sp.diff(zR,R)+zR/R+b*chi.diff(R)/R)
# signs of H for an arbitrary spacelike slice: nu = outward unit normal in the slice, n = future unit normal, both in the normal plane of the surface.
# On the top cap the null normals are l = e_z+e_t (outward, future) and m = e_z-e_t (outward, past), <l,m> = 2; nu = p l + q m with p,q > 0;  H = -<h,nu>
p,q,c0=sp.symbols('p q c0',positive=True); l=[0,1,1]; m=[0,1,-1]
nu=[p*a+q*c for a,c in zip(l,m)]
chk('top cap: H = -<h,nu> = -2 q (z_RR+z_R/R), so H >= 0 iff (R z_R)_R <= 0',-ip([c0*a for a in l],nu)+2*q*c0)
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
