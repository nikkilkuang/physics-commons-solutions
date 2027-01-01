"""Local geometry for AdS5 black Saturns with one horizon Killing field K=d_t+Omega1 d_psi+Omega2 d_phi (common T and Omega_i).

Ring patches: ring coordinates (x,y) as in ringgeom.py.  Hole patch: polar coordinates (u,w) of the conformal ball,
   u=rho^2=-a^2(x+y)/(x-y),  w=cos^2(theta)=X^2/rho^2;  x=(a^2-u)/Sig, y=-(a^2+u)/Sig, Sig=sqrt((a^2+u)^2-4a^2 u w), x-y=2a^2/Sig.
   Pure AdS5: ds^2=-((1+u)/(1-u))^2dt^2+4u/(1-u)^2[w dpsi^2+(1-w)dphi^2]+(1-u)^-2[du^2/u+u dw^2/(w(1-w))].
The hole horizon is u=uc.  Hr=1-br vanishes on the ring horizon, Hc=1-bc on the hole horizon, bc=(uc/u)((1-u)/(1-uc))^4.
Functions q=(T,P1,A,B,P2,F,W1,W2,Q); H=Hr Hc:
  t-phi block (all patches): -(V/W)^2 H T dt^2 + g1 P1 e1^2 + g2 P2 e2^2, e1=dpsi-H W1 dt, e2=dphi-H W2 dt+(y^2-1)Q e1, g1,g2 the AdS5 values;
  ring patches: k[A dy^2/((y^2-1)Hr)+B dx^2/(1-x^2)+2F dxdy],  k=4a^2/W^2;
  hole patch:   k4[A du^2/(u Hc)+u B dw^2/(w(1-w))+2F du dw],   k4=(1-u)^-2.
par=(a,yh,kappa,Omega1,Omega2,c,uc)
"""
from ringgeom import *
from ringgeom import refq_er as _ringref

def bc_u(u,uc): return (uc/u)*((1-u)/(1-uc))**4
def uw(x,y,a):
    a2=a*a; D=x-y; u=-a2*(x+y)/D; return u,(y*y-1)*a2/(D*D*u)
def xy(u,w,a):
    a2=a*a; s=jnp.sqrt((a2+u)**2-4*a2*u*w); return (a2-u)/s,-(a2+u)/s

def smetric(q,x,y,par):
    a=par[0]; W,V,Wh,b=aux(x,y,par[:6]); Hr=1-b; u=-a*a*(x+y)/(x-y); H=Hr*(1-bc_u(u,par[6])); T,P1,A,B,P2,F,W1,W2,Q=q; Y2=y*y-1; X2=1-x*x; k=4*a*a/W**2
    e0=jnp.array([1.,0,0,0,0]); e1=jnp.array([-H*W1,1.,0,0,0]); e2=jnp.array([-H*W2-Y2*Q*H*W1,Y2*Q,1.,0,0]); dx=jnp.array([0,0,0,1.,0]); dy=jnp.array([0,0,0,0,1.])
    return (-V**2*H*T/W**2*jnp.outer(e0,e0)+k*Y2*P1*jnp.outer(e1,e1)+k*X2*P2*jnp.outer(e2,e2)+k*A/(Y2*Hr)*jnp.outer(dy,dy)+k*B/X2*jnp.outer(dx,dx)+k*F*(jnp.outer(dx,dy)+jnp.outer(dy,dx)))

def pmetric(q,u,w,par):
    a=par[0]; x,y=xy(u,w,a); W,V,Wh,b=aux(x,y,par[:6]); Hc=1-bc_u(u,par[6]); H=(1-b)*Hc; T,P1,A,B,P2,F,W1,W2,Q=q; k=1/(1-u)**2; Y2=4*a*a*u*w/((a*a+u)**2-4*a*a*u*w)
    e0=jnp.array([1.,0,0,0,0]); e1=jnp.array([-H*W1,1.,0,0,0]); e2=jnp.array([-H*W2-Y2*Q*H*W1,Y2*Q,1.,0,0]); du=jnp.array([0,0,0,1.,0]); dw=jnp.array([0,0,0,0,1.])
    return (-(1+u)**2*k*H*T*jnp.outer(e0,e0)+4*u*w*k*P1*jnp.outer(e1,e1)+4*u*(1-w)*k*P2*jnp.outer(e2,e2)+k*A/(u*Hc)*jnp.outer(du,du)+k*u*B/(w*(1-w))*jnp.outer(dw,dw)+k*F*(jnp.outer(du,dw)+jnp.outer(dw,du)))

def ring_to_polar(x,y,par):
    """matrix M with (A,B,F)_ring = M (A,B,F)_polar at the same point"""
    a=par[0]; a2=a*a; D=x-y; W,V,Wh,b=aux(x,y,par[:6]); Hr=1-b; u,w=uw(x,y,a); Hc=1-bc_u(u,par[6]); Y2=y*y-1; X2=1-x*x
    ux=2*a2*y/D**2; uy=-2*a2*x/D**2                      # u=-a^2(x+y)/(x-y)
    # w=(y^2-1)/(y^2-x^2)
    E=y*y-x*x; wx=2*x*Y2/E**2; wy=2*y*X2/E**2
    r=D*D/(4*a2)                                          # k4/k = W^2/(4a^2(1-u)^2)=(x-y)^2/(4a^2)
    Auu,Bww,Fuw=1/(u*Hc),u*E*E/(Y2*X2),1.0                # w(1-w)=Y2 X2/E^2
    # g_yy: A3/(Y2 Hr) = r(Auu uy^2 A+Bww wy^2 B+2 uy wy F) etc.; the factors 1/Y2,1/X2 are cancelled analytically
    return jnp.array([[r*Y2*Hr*Auu*uy**2, r*Hr*u*4*y*y*X2/E**2, r*Y2*Hr*2*uy*wy],
                      [r*X2*Auu*ux**2,    r*u*4*x*x*Y2/E**2,    r*X2*2*ux*wx],
                      [r*Auu*ux*uy,       r*u*4*x*y/E**2,       r*(ux*wy+uy*wx)]])

def refS(x,y,par):
    """reference metric in ring patches: ring reference times small-hole factor, exact kappa on both horizons"""
    a,yh,kap,O1,O2,c,uc=par; a2=a*a; rp=par[:6]; W,V,Wh,b=aux(x,y,rp); Hr=1-b; q=_ringref(x,y,rp); u=-a2*(x+y)/(x-y); bc=bc_u(u,uc); Hc=1-bc; D=x-y
    uy=-2*a2*x/D**2; ux=2*a2*y/D**2; Y2=y*y-1; X2=1-x*x; r=D*D/(4*a2); e=r*bc/(u*Hc)      # extra (1/Hc-1) du^2/u in units of k
    A=q[2]+Y2*Hr*e*uy**2; B=q[3]+X2*e*ux**2; F=q[5]+e*ux*uy
    # surface gravities with T=q0:  ring horizon at the same x, hole horizon at the same w
    uh=-a2*(x+yh)/(x-yh); pr=Hc/(Hc+Hr); fr=1/(1-bc_u(uh,uc))
    w=(y*y-1)/(y*y-x*x); xc,yc=xy(uc,w,a); qc=_ringref(xc,yc,rp); Hrc=1-aux(xc,yc,rp)[3]; h1=1/uc+4/(1-uc); Ac=1.0; kc2=(1+uc)**2/4*h1**2*Hrc*qc[0]*uc/Ac
    T=q[0]*(1+b*pr*(fr-1))*(1+bc*(1-pr)*(kap**2/kc2-1)); return jnp.stack([T,q[1],A,B,q[4],F,q[6],q[7],q[8]])

def refP(u,w,par):
    """the same reference metric in the hole patch"""
    a,yh,kap,O1,O2,c,uc=par; x,y=xy(u,w,a); q=refS(x,y,par); a2=a*a; D=x-y; W,V,Wh,b=aux(x,y,par[:6]); Hr=1-b; Hc=1-bc_u(u,uc); g=_ringref(x,y,par[:6])
    # inverse Jacobian: x_u etc. from x=(a2-u)/s, y=-(a2+u)/s
    s2=(a2+u)**2-4*a2*u*w; s=jnp.sqrt(s2); su=(a2+u-2*a2*w)/s; sw=-2*a2*u/s; xu=-1/s-(a2-u)*su/s2; xw=-(a2-u)*sw/s2; yu=-1/s+(a2+u)*su/s2; yw=(a2+u)*sw/s2
    r=4*a2/(D*D); Y2=4*a2*u*w/s2; X2=4*a2*u*(1-w)/s2      # k/k4; X2=1-x^2
    Ar,Br,Fr=g[2]/Hr,g[3],g[5]; yy,xx=Ar/Y2,Br/X2; guu=r*(yy*yu**2+xx*xu**2+2*Fr*xu*yu)+bc_u(u,uc)/(u*Hc)
    gww=r*(Ar*yw**2/Y2+Br*xw**2/X2+2*Fr*xw*yw); guw=r*(yy*yu*yw+xx*xu*xw+Fr*(xu*yw+xw*yu))
    return jnp.stack([q[0],q[1],guu*u*Hc,gww*w*(1-w)/u,q[4],guw,q[6],q[7],q[8]])

def tensors_m(met,j,jb,x,y,par,lam=4.0):
    gf=lambda d: met(qloc(j,d),x+d[0],y+d[1],par); gb=lambda d: met(qloc(jb,d),x+d[0],y+d[1],par)
    g,gi,dg,G,dG=curv(gf); _,_,_,Gb,dGb=curv(gb); R=ricci(G,dG); dgi=-jnp.einsum('ab,bce,cd->ade',gi,dg,gi); D=G-Gb; dD=dG-dGb
    xi=jnp.einsum('bc,abc->a',gi,D); dxi=jnp.einsum('bce,abc->ae',dgi,D)+jnp.einsum('bc,abce->ae',gi,dD); xl=g@xi; dxl=jnp.einsum('abe,b->ae',dg,xi)+g@dxi; N=dxl.T-jnp.einsum('cab,c->ab',G,xl)
    return g,R+lam*g-0.5*(N+N.T),xi@xl
def scalesS(x,y,par):
    a=par[0]; W,V,Wh,b=aux(x,y,par[:6]); Hr=1-b; H=Hr*(1-bc_u(-a*a*(x+y)/(x-y),par[6])); Y2=y*y-1; X2=1-x*x; k=W**2/(4*a*a); return W**2/(V**2*H),k/Y2,k*Y2*Hr,k*X2,k/X2,k,k/(Y2*H),k/(X2*H),k/(X2*Y2)
def scalesP(u,w,par):
    a=par[0]; x,y=xy(u,w,a); Hc=1-bc_u(u,par[6]); H=(1-aux(x,y,par[:6])[3])*Hc; k=(1-u)**2; Y2=4*a*a*u*w/((a*a+u)**2-4*a*a*u*w); return k/((1+u)**2*H),k/(4*u*w),k*u*Hc,k*w*(1-w)/u,k/(4*u*(1-w)),k,k/(4*u*w*H),k/(4*u*(1-w)*H),k/(4*u*(1-w)*Y2)
IDS=((0,0),(1,1),(4,4),(3,3),(2,2),(3,4),(0,1),(0,2),(1,2)); IDP=((0,0),(1,1),(3,3),(4,4),(2,2),(3,4),(0,1),(0,2),(1,2))
def residualS(j,jb,x,y,par):
    E=tensors_m(smetric,j,jb,x,y,par)[1]; s=scalesS(x,y,par); return jnp.stack([s[i]*E[p] for i,p in enumerate(IDS)])
def residualP(j,jb,u,w,par):
    E=tensors_m(pmetric,j,jb,u,w,par)[1]; s=scalesP(u,w,par); return jnp.stack([s[i]*E[p] for i,p in enumerate(IDP)])
