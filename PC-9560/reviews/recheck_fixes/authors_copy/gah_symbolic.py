"""Symbolic check for Remark 4 of Section 4.6 (part 1 with the angle alpha, tan(alpha) = sinh(u); part 2 with u: formulas (4.15), (4.16)): the surface of revolution with profile (rho,z,t)(s) and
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
# part 2: u' = 1/rho, (4.15), (4.16), null directions, conformality, explicit caps
u=sp.Function('u')(s); subu={u.diff(s):1/r}
T=lambda e: sp.simplify(sp.expand(sp.simplify(e.subs(subu)).rewrite(sp.exp)))
z1=-sp.cosh(u)+rp*sp.sinh(u); t1=sp.sinh(u)-rp*sp.cosh(u)
lam=r.diff(s,2)-(1-rp**2)/r
h1=(r.diff(s,2)+(rp**2-1)/r, z1.diff(s)+rp*z1/r, t1.diff(s)+rp*t1/r)
tests=[('unit speed',rp**2+z1**2-t1**2-1),('h_rho',h1[0]-lam),('h_z',h1[1]-lam*sp.sinh(u)),('h_t',h1[2]+lam*sp.cosh(u)),
       ("(t-z)'-e^u(1-rho')",t1-z1-sp.exp(u)*(1-rp)),("(t+z)'+e^-u(1+rho')",t1+z1+sp.exp(-u)*(1+rp))]
for n,e in tests: print(f'{n:28s}',T(e))
ok=ok and all(T(e)==0 for n,e in tests)
# caps in the planes t-z=const (sign +1) and t+z=const (sign -1): graph z=f(rho), t=sg*f(rho): induced metric flat, h = (1/rho)(rho f')'(e_z+sg e_t)
x=sp.symbols('x',positive=True); f=sp.Function('f')(x); r1,u0=sp.symbols('r1 u0',positive=True)
print('cap Laplacian:',sp.simplify(f.diff(x,2)+f.diff(x)/x-(x*f.diff(x)).diff(x)/x))
# explicit choice near the rim u=-u0 (w=1): rho=r1 exp(u+u0), z_rho = z'/rho' = -e^{-u} = -e^{u0} r1/rho
U=sp.symbols('U'); rho=r1*sp.exp(U+u0)
e1=sp.simplify((-sp.cosh(U)+sp.sinh(U)).rewrite(sp.exp)+sp.exp(u0)*r1/rho)
print('cap matching at the rim:',e1); ok=ok and e1==0
print('ALL PASS' if ok else 'FAIL'); raise SystemExit(0 if ok else 1)
