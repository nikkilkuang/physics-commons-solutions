"""Symbolic check for Remark 3 of Section 4.6: the surface of revolution with profile (rho,z,t)(s) and
   alpha' = cos(alpha)/rho, z' = -sec(alpha)+rho' tan(alpha), t' = tan(alpha)-rho' sec(alpha)
has unit speed and a mean curvature vector h = gamma'' + (rho'/rho) gamma' - e_rho/rho parallel to the null vector (cos a, sin a, -1).
Caps: rho' = 1, z' = t' = p(s) gives h = (p'+p/rho)(0,1,1)."""
import sympy as sp
s=sp.symbols('s'); r=sp.Function('r')(s); a=sp.Function('a')(s); p=sp.Function('p')(s)
rp=r.diff(s); sub={a.diff(s):sp.cos(a)/r}
zp=-1/sp.cos(a)+rp*sp.tan(a); tp=sp.tan(a)-rp/sp.cos(a)
S=lambda e: sp.simplify(sp.trigsimp(sp.expand(sp.simplify(e.subs(sub)))))
print('unit speed - 1 =',S(rp**2+zp**2-tp**2-1))
hr=r.diff(s,2)+(rp**2-1)/r; hz=zp.diff(s)+rp*zp/r; ht=tp.diff(s)+rp*tp/r
c1=S(hz*sp.cos(a)-hr*sp.sin(a)); c2=S(ht*sp.cos(a)+hr); c3=S(hr**2+hz**2-ht**2)
print('h x (cos a, sin a, -1) components:',c1,c2,'  |h|^2 =',c3)
# caps
R=s; h=(sp.Integer(0)+(1-1)/R, p.diff(s)+p/R, p.diff(s)+p/R)
print('cap: h =',h)
ok=all(sp.simplify(x)==0 for x in (S(rp**2+zp**2-tp**2-1),c1,c2,c3))
print('ALL PASS' if ok else 'FAIL'); raise SystemExit(0 if ok else 1)
