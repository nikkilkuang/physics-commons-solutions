"""Computer algebra checks of the identities used in the end criteria (sections 8,9 of solution.md).
Double null coordinates (u,v), ds^2=-Om du dv+r^2 dOmega (Om=2 g r_v), Einstein-scalar equations with Ric=2 dphi dphi:
  r_uv=-(Om/(4r))(1+4 r_u r_v/Om) ,   r_uu=r_u Om_u/Om-r phi_u^2 ,  r_vv=r_v Om_v/Om-r phi_v^2 ,  r phi_uv+r_u phi_v+r_v phi_u=0.
First these equations are derived from the metric, then the identities (E1)-(E7) are checked modulo them."""
import sympy as sp
u,v,th=sp.symbols('u v theta'); r,Om,ph=[sp.Function(n)(u,v) for n in('r','Om','phi')]
# --- Ricci tensor of the metric
X=[u,v,th,sp.Symbol('ps')]; G=sp.zeros(4); G[0,1]=G[1,0]=-Om/2; G[2,2]=r**2; G[3,3]=r**2*sp.sin(th)**2; Gi=G.inv()
Ga=[[[sum(Gi[a,d]*(sp.diff(G[d,b],X[c])+sp.diff(G[d,c],X[b])-sp.diff(G[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
Ric=lambda b,c: sp.simplify(sum(sp.diff(Ga[a][b][c],X[a])-sp.diff(Ga[a][b][a],X[c])+sum(Ga[a][a][d]*Ga[d][b][c]-Ga[a][c][d]*Ga[d][b][a] for d in range(4)) for a in range(4)))
D=sp.diff; E=[Ric(0,0)-2*D(ph,u)**2,Ric(1,1)-2*D(ph,v)**2,Ric(2,2)]
ruv=-(Om/(4*r))*(1+4*D(r,u)*D(r,v)/Om); ruu=D(r,u)*D(Om,u)/Om-r*D(ph,u)**2; rvv=D(r,v)*D(Om,v)/Om-r*D(ph,v)**2; puv=-(D(r,u)*D(ph,v)+D(r,v)*D(ph,u))/r
sub=lambda e:e.subs({D(r,u,2):ruu,D(r,v,2):rvv,D(r,u,v):ruv,D(ph,u,v):puv})
print('Einstein equations uu,vv,thth:',[sp.simplify(sub(sp.expand(e)))==0 for e in E])
# --- Bondi quantities: u proper time at the centre, ds^2=-g gb du^2-2 g du dr+..., r_u=-gb/2, Om=2 g r_v, y=gb/g=1-2m/r
gb=-2*D(r,u); g=Om/(2*D(r,v)); y=gb/g; Z=D(r,v)/y; f=r*D(ph,u)/D(r,u); w=r*D(ph,v)/D(r,v)
z=lambda e:sp.simplify(sub(sub(sp.expand(sp.simplify(e)))))==0; R=D(r,u); 
print('(E1) y=1-2m/r=g^{ab}r_a r_b                 ',sp.simplify(y-(-4*D(r,u)*D(r,v)/Om))==0)
print('(E2) r dy/dr|_v=1-(1+f^2)y                   ',z(r*D(y,u)/R-1+(1+f**2)*y))
print('(E3) dlnZ/dlnr|_v=f^2                        ',z(r*D(Z,u)/(R*Z)-f**2))
print('(E4) d_v ln gb=(1-y)Z/r                      ',z(D(gb,v)/gb-(1-y)*Z/r))
print('(E5) d_v d_u ln gb=(Z gb/(2r^2))(2(1-y)-f^2) ',z(sp.diff(sub(D(gb,v)/gb),u)-(Z*gb/(2*r**2))*(2*(1-y)-f**2)))
print('(E6) d_u(r phi_v)=r_v f gb/(2r)              ',z(D(r*D(ph,v),u)-D(r,v)*f*gb/(2*r)))
m=r*(1-y)/2; print('(E7) dm/dr|_v=f^2 y/2, dm/dr|_u=w^2 y/2      ',z(D(m,u)/R-f**2*y/2),z(D(m,v)/D(r,v)-w**2*y/2))
# --- (E8): h=d_r(r phi): D h_r=((g-gb)/r)h_r+(Psi/(2r^2))(g Psi^2-3(g-gb)),  D=d_u-(gb/2)d_r, Psi=h-hb, in Bondi coordinates (u,r)
U,x=sp.symbols('u r',positive=True); h,gg,Gb,hb=[sp.Function(n)(U,x) for n in('h','g','G','hb')]; Ps=h-hb
rules=[(D(gg,x),gg*Ps**2/x),(D(Gb,x),(gg-Gb)/x),(D(hb,x),Ps/x)]; rhs=(gg-Gb)*Ps/(2*x)      # D h=rhs;  d_r(D h)=D h_r-(Gb_r/2)h_r
def red(e):
    for _ in range(3): e=e.subs(rules)
    return sp.expand(e)
lhs=red(sp.diff(rhs,x))+red(D(Gb,x))/2*D(h,x); print('(E8) equation for h_r                        ',sp.simplify(lhs-((gg-Gb)/x*D(h,x)+Ps/(2*x**2)*(gg*Ps**2-3*(gg-Gb))))==0)
