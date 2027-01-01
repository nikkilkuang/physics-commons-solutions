"""Local geometry for AdS5 black rings in ring coordinates (x,y), t-phi block co-rotating with the horizon.

Pure AdS5:  ds^2 = W^-2 [ -V^2 dt^2 + 4a^2( (y^2-1)dpsi^2 + dy^2/(y^2-1) + dx^2/(1-x^2) + (1-x^2)dphi^2 ) ],
   W = x(1+a^2) - y(1-a^2),   V = x(1-a^2) - y(1+a^2).
   infinity: W=0;  psi-axis: y=-1;  phi-axis: x=+1 (inner disc), x=-1 (outer);  ring horizon: y=yh<-1.
Ansatz with nine functions q=(T,P1,A,B,P2,F,W1,W2,Q); H=1-b vanishes linearly at y=yh, b=O(W^4) at infinity:
   ds^2 = W^-2 { -V^2 H T dt^2 + 4a^2[ (y^2-1)P1 e1^2 + (1-x^2)P2 e2^2 + A dy^2/((y^2-1)H) + B dx^2/(1-x^2) + 2F dx dy ] },
   e1 = dpsi - H W1 dt,   e2 = dphi - H W2 dt + (y^2-1) Q e1.
Einstein-DeTurck residual: E_ab = R_ab + 4 g_ab - nabla_(a xi_b), xi^a = g^bc (Gamma - Gammabar)^a_bc.
Coordinates are ordered (t,psi,phi,x,y).  par = (a, yh, kappa, Omega1, Omega2, c).
"""
import os
os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=true')
import jax, jax.numpy as jnp
jax.config.update('jax_enable_x64',True)
if os.environ.get('JAX_CACHE'): jax.config.update('jax_compilation_cache_dir',os.environ['JAX_CACHE']); jax.config.update('jax_persistent_cache_min_compile_time_secs',0.5)   # optional: keep compiled code in this folder
NF=9

def aux(x,y,par):
    a,yh,kap,O1,O2,c=par; a2=a*a; W=x*(1+a2)-y*(1-a2); V=x*(1-a2)-y*(1+a2); Wh=x*(1+a2)-yh*(1-a2)
    b=(W/Wh)*((W/(W+c*a2))*((Wh+c*a2)/Wh))**3
    return W,V,Wh,b

def refq(x,y,par):
    """functions of the reference metric (regular on all axes and on the horizon with surface gravity kappa)"""
    a,yh,kap,O1,O2,c=par; a2=a*a; W,V,Wh,b=aux(x,y,par); Vh=x*(1-a2)-yh*(1+a2)
    Hp=(1-a2)*(4/Wh-3/(Wh+c*a2)); Th=16*a2*kap**2/(Vh**2*Hp**2*(yh**2-1)); o=jnp.ones_like(x)
    return jnp.stack([1+b*(Th-1),o,1-b*(y-yh)/(-1-yh),o,o,0*o,-O1*o,-O2*o,0*o])

def er_polys(x,y,nu):
    """balanced flat ring in closed form: lapse^2, P1, omega/Omega_H, A/H, B, P2 (lam=2nu/(1+nu^2))"""
    l=2*nu/(1+nu**2); F=1+l*x; n2=nu**2; n3=nu**3; n4=nu**4
    K=(n4*(y*y-y)+n3*(2*x*x*y+2*x*x-8*x*y+3*y*y+2*y-1)+n2*(-2*x*x*y+6*x*x-4*x*y-4*x+3*y*y+1)+nu*(-4*x*y+4*x+y*y-1)-y+1)
    s=(1-nu)*(1+n2); N2=(1-y)*(1+nu*y)*F*s/K; P1=K/((1-nu)*s*F*(1-y)); o=(x-y)**2/K
    yh=-1/nu; x0=0.0; K0=(n4*(yh*yh-yh)+n3*(3*yh*yh+2*yh-1)+n2*(3*yh*yh+1)+nu*(yh*yh-1)-yh+1); oh=yh**2/K0      # omega_H from x=0 (constant on the horizon)
    return N2,P1,o/oh,F/(1-l)*(1-nu)/(1+nu*y),F/(1-l)*(1-nu)/(1+nu*x),(1+nu*x)/(1-nu),K

def refq_er(x,y,par):
    """reference metric: balanced flat ring, re-boosted to sinh^2(alpha)=1+3R^2 (thin AdS5 ring, R=2a/(1-a^2)) and blended into AdS5.
    blend be: 1+O((y-yh)^2) at the horizon, O(W^4) at infinity.  Regular on all axes; surface gravity exactly kappa."""
    a,yh,kap,O1,O2,c=par; a2=a*a; W,V,Wh,b=aux(x,y,par); H=1-b; nu=-1/yh; l=2*nu/(1+nu**2); F=1+l*x; Vh=x*(1-a2)-yh*(1+a2)
    N2,P1,o,AH,B,P2,K=er_polys(x,y,nu); _,P1h,_,_,_,_,Kh=er_polys(x,yh,nu); z=(W/(W+c*a2)*(Wh+c*a2)/Wh)**4; be=z*(2-z)
    sg=1+(12*a2/(1-a2)**2)*(1-((y-yh)/(-1-yh))**4); sh=1+12*a2/(1-a2)**2; Q1=1+(P1-1)*sg; Q1h=1+(P1h-1)*sh; N2=N2*P1/Q1; o=o*(P1/Q1)*(Q1h/P1h)
    c1=(1-yh)*nu*F*(1-nu)*(1+nu**2)/Kh*P1h/Q1h; c2=F*(1-nu)/((1-l)*nu); ks2=Vh**2*c1*(yh**2-1)/(16*a2*c2)
    one=jnp.ones_like(x); T=((1-be)+N2*be)/H*(1+b*(kap**2/ks2-1)); return jnp.stack([T,1+(Q1-1)*be,H*(1+(AH-1)*be),1+(B-1)*be,1+(P2-1)*be,0*one,O1*(o*be-1)/H,-O2*one,0*one])

def clen(c,x):
    """Chebyshev series in x"""
    b0=b1=0.0*x
    for k in range(c.shape[0]-1,0,-1): b0,b1=c[k]+2*x*b0-b1,b0
    return c[0]+x*b0-b1

def refq_fit(x,y,par,th):
    """refq_er times smooth factors exp(blend*p_j(x)) for P1,A,B,P2; th[0..3]: Chebyshev coefficients of p_P1, p_A, p_P2 and s with
    p_B=p_P2+(1-x^2)s.  Axes stay regular, the surface gravity stays exactly kappa.  th=0 gives refq_er."""
    a,yh,kap,O1,O2,c=par; a2=a*a; q=refq_er(x,y,par); W,V,Wh,b=aux(x,y,par); z=(W/(W+c*a2)*(Wh+c*a2)/Wh)**4; be=z*(2-z); g=1-((y-yh)/(-1-yh))**2
    p1,pA,p2,s=[clen(th[k],x) for k in range(4)]; qh=refq_er(x,yh*(1-1e-12),par); Ah=qh[2]*jnp.exp(pA)
    return jnp.stack([q[0]*(1+b*(jnp.exp(pA)-1)),q[1]*jnp.exp(be*p1),q[2]*jnp.exp(be*(p1+(pA-p1)*g)),q[3]*jnp.exp(be*(p2+(1-x*x)*s)),q[4]*jnp.exp(be*p2),q[5],q[6],q[7],q[8]])

def refq_dip(x,y,par,be):
    """reference metric refq_er pulled back with the map x -> xh=(x+be f)/(1+be f x), f=z(2-z) (1 on the horizon, O(W^4) at infinity):
    conformal dipole shift of the horizon S^2; be=0 gives refq_er back"""
    a,yh,kap,O1,O2,c=par; a2=a*a
    def ff(x,y): W,V,Wh,b=aux(x,y,par); z=(W/(W+c*a2)*(Wh+c*a2)/Wh)**4; return z*(2-z)
    f=ff(x,y); fx,fy=jax.grad(ff,(0,1))(x,y); d=1+be*f*x; xh=(x+be*f)/d; X=(1-be*be*f*f)/d**2          # (1-xh^2)/(1-x^2)
    xx=((1+be*fx)*d-(x+be*f)*be*(f+x*fx))/d**2; xyr=be*fy/d**2                                             # dxh/dx, (dxh/dy)/(1-x^2)
    W,V,Wh,b=aux(x,y,par); Wp,Vp,_,bp=aux(xh,y,par); T,P1,A,B,P2,F,W1,W2,Q=refq_er(xh,y,par); r=(W/Wp)**2; H,Hp=1-b,1-bp
    # the factor (1-x^2) in dxh/dy = be fy (1-x^2)/d^2 cancels the pole of dxh^2/(1-xh^2)
    hr=Hp/H; return jnp.stack([T*r*(Vp/V)**2*hr,P1*r,A*r/hr+(y*y-1)*H*r*B*xyr**2*(1-x*x)/X,B*r*xx**2/X,P2*r*X,r*B*xx*xyr/X,W1*hr,-O2*jnp.ones_like(x),Q])

REF=refq_er

def metric(q,x,y,par):
    a=par[0]; W,V,Wh,b=aux(x,y,par); H=1-b; T,P1,A,B,P2,F,W1,W2,Q=q; Y2=y*y-1; X2=1-x*x; k=4*a*a/W**2
    e0=jnp.array([1.,0,0,0,0]); e1=jnp.array([-H*W1,1.,0,0,0]); e2=jnp.array([-H*W2-Y2*Q*H*W1,Y2*Q,1.,0,0])
    dx=jnp.array([0,0,0,1.,0]); dy=jnp.array([0,0,0,0,1.])
    return (-V**2*H*T/W**2*jnp.outer(e0,e0)+k*Y2*P1*jnp.outer(e1,e1)+k*X2*P2*jnp.outer(e2,e2)
            +k*A/(Y2*H)*jnp.outer(dy,dy)+k*B/X2*jnp.outer(dx,dx)+k*F*(jnp.outer(dx,dy)+jnp.outer(dy,dx)))

def curv(gf):
    """g, ginv, Gamma, dGamma from a metric function gf(d), d=(dx,dy); derivatives only in x,y"""
    z=jnp.zeros(2); g=gf(z); d1=jax.jacfwd(gf)(z); d2=jax.jacfwd(jax.jacfwd(gf))(z)
    dg=jnp.concatenate([jnp.zeros((5,5,3)),d1],-1)                                     # dg[a,b,c]=d_c g_ab
    ddg=jnp.zeros((5,5,5,5)).at[:,:,3:,3:].set(d2)
    gi=jnp.linalg.inv(g); L=0.5*(jnp.einsum('dcb->dbc',dg)+dg-jnp.einsum('bcd->dbc',dg)) # L_dbc=1/2(d_b g_dc+d_c g_db-d_d g_bc)
    G=jnp.einsum('ad,dbc->abc',gi,L)
    dgi=-jnp.einsum('ab,bce,cd->ade',gi,dg,gi)
    dL=0.5*(jnp.einsum('dcbe->dbce',ddg)+ddg-jnp.einsum('bcde->dbce',ddg))
    dG=jnp.einsum('ade,dbc->abce',dgi,L)+jnp.einsum('ad,dbce->abce',gi,dL)
    return g,gi,dg,G,dG

def ricci(G,dG):
    return jnp.einsum('abca->bc',dG)-jnp.einsum('aabc->bc',dG)+jnp.einsum('aad,dbc->bc',G,G)-jnp.einsum('acd,dab->bc',G,G)

LOGV=int(os.environ.get('LOGV','0'))                      # 1: the unknowns are log T, log P1, log A, log B, log P2 instead of T, P1, A, B, P2 (used for cold rings near Omega1=1)
def dec(q): return jnp.concatenate([jnp.exp(q[:5]),q[5:]]) if LOGV else q

def qloc(j,d):
    """second-order Taylor polynomial of the functions; j[:,k]: value,x,y,xx,xy,yy"""
    return j[:,0]+j[:,1]*d[0]+j[:,2]*d[1]+0.5*j[:,3]*d[0]**2+j[:,4]*d[0]*d[1]+0.5*j[:,5]*d[1]**2

def tensors(j,jb,x,y,par,lam=4.0,met=None,dec=dec):
    """j: jets of the unknown functions, jb: jets of the functions of the reference metric; met: metric ansatz (default: ring in global AdS5)"""
    met=met or metric; gf=lambda d: met(dec(qloc(j,d)),x+d[0],y+d[1],par); gb=lambda d: met(dec(qloc(jb,d)),x+d[0],y+d[1],par)
    g,gi,dg,G,dG=curv(gf); _,_,_,Gb,dGb=curv(gb); R=ricci(G,dG)
    dgi=-jnp.einsum('ab,bce,cd->ade',gi,dg,gi); D=G-Gb; dD=dG-dGb
    xi=jnp.einsum('bc,abc->a',gi,D); dxi=jnp.einsum('bce,abc->ae',dgi,D)+jnp.einsum('bc,abce->ae',gi,dD)
    xl=g@xi; dxl=jnp.einsum('abe,b->ae',dg,xi)+g@dxi                                     # d_e xi_a
    N=dxl.T-jnp.einsum('cab,c->ab',G,xl)                                                 # nabla_a xi_b
    return g,R+lam*g-0.5*(N+N.T),xi@xl,R

def scales(x,y,par):
    a=par[0]; W,V,Wh,b=aux(x,y,par); H=1-b; Y2=y*y-1; X2=1-x*x; k=W**2/(4*a*a)
    return W**2/(V**2*H),k/Y2,k*Y2*H,k*X2,k/X2,k,k/(Y2*H),k/(X2*H),k/(X2*Y2)

IDX=((0,0),(1,1),(4,4),(3,3),(2,2),(3,4),(0,1),(0,2),(1,2))
def residual(j,jb,x,y,par):
    E=tensors(j,jb,x,y,par)[1]; s=scales(x,y,par); return jnp.stack([s[i]*E[p] for i,p in enumerate(IDX)])

def bdy_stress(j,x,y,par):
    """T(z,z')=-C(z,n,z',n)/(16 pi Om^2), Om=W/V (boundary metric -dt^2+dOmega_3), for (z,z')=(t,t),(psi,t),(phi,t); t non-rotating.
    Tends to the holographic stress tensor (without Casimir part) as W->0."""
    a=par[0]; gf=lambda d: metric(dec(qloc(j,d)),x+d[0],y+d[1],par); g,gi,dg,G,dG=curv(gf)
    Ru=jnp.einsum('abdc->abcd',dG)-dG+jnp.einsum('ace,ebd->abcd',G,G)-jnp.einsum('ade,ebc->abcd',G,G)     # R^a_bcd = d_c G^a_bd - d_d G^a_bc + ...
    R=jnp.einsum('ae,ebcd->abcd',g,Ru); C=R+jnp.einsum('ac,bd->abcd',g,g)-jnp.einsum('ad,bc->abcd',g,g)
    om=lambda d:(lambda W,V,Wh,b:W/V)(*aux(x+d[0],y+d[1],par)); O=om(jnp.zeros(2)); dO=jnp.concatenate([jnp.zeros(3),jax.jacfwd(om)(jnp.zeros(2))]); n=gi@dO; n=n/jnp.sqrt(n@dO)
    Z=jnp.array([[1.,-par[3],-par[4],0,0],[0,1.,0,0,0],[0,0,1.,0,0]]); El=jnp.einsum('abcd,b,d->ac',C,n,n)
    return -jnp.einsum('ia,ab,b->i',Z,El,Z[0])/(16*jnp.pi*O**2),O
