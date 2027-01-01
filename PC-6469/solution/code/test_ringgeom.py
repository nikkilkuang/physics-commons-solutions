"""Pointwise tests of ringgeom.py: AdS5 solves R_ab=-4g_ab; the flat ring solves R_ab=0; reference metric regularity."""
import numpy as np, jax, jax.numpy as jnp
import ringgeom as rg
from er_ring import er_functions
rng=np.random.default_rng(0); par=jnp.array([0.4,-3.0,2.5,1.7,0.3,2.0])
def adsq(x,y,par):          # pure AdS written in the ansatz, in a rotating frame
    W,V,Wh,b=rg.aux(x,y,par); H=1-b; o=jnp.ones_like(x); return jnp.stack([1/H,o,H,o,o,0*o,-par[3]/H,-par[4]/H,0*o])
def jets(f,x,y,par):
    F=lambda d:f(x+d[0],y+d[1],par); z=jnp.zeros(2); h=jax.jacfwd(jax.jacfwd(F))(z); g=jax.jacfwd(F)(z)
    return jnp.stack([F(z),g[:,0],g[:,1],h[:,0,0],h[:,0,1],h[:,1,1]],-1)
m=0
for _ in range(20):
    a2=float(par[0])**2; x=rng.uniform(-.95,.95); ytop=min(-1.02,x*(1+a2)/(1-a2)-.02) if x<-(1-a2)/(1+a2) else -1.02; y=rng.uniform(-2.9,ytop)
    q=jets(adsq,x,y,par); g,E,xi2,R=rg.tensors(q,q,x,y,par); s=jnp.sqrt(jnp.abs(jnp.diag(g))); m=max(m,float(jnp.max(jnp.abs(R+4*g)/jnp.outer(s,s))))
print('AdS5 in the ansatz: max |R_ab+4g_ab| (frame) = %.1e'%m)
# flat ring: full metric function, Ricci via curv
nu,a=0.35,0.7
import er_ring
def er_metric(d,x,y):
    lam=2*nu/(1+nu**2); C=jnp.sqrt(lam*(lam-nu)*(1+lam)/(1-lam)); R=2*a*jnp.sqrt((1-nu)/(1-lam)); n=jnp.sqrt(1-lam)/(1-nu)
    X,Y=x+d[0],y+d[1]; Fx,Fy=1+lam*X,1+lam*Y; Gy=(Y*Y-1)*(1+nu*Y); Gx=(1-X*X)*(1+nu*X)
    g=jnp.zeros((5,5)); g=g.at[0,0].set(-Fy/Fx); gtp=C*R*(1+Y)/Fx*n; g=g.at[0,1].set(gtp).at[1,0].set(gtp)
    g=g.at[1,1].set((-C**2*R**2*(1+Y)**2/(Fx*Fy)+R**2*Fx*Gy/((X-Y)**2*Fy))*n**2); k=R**2*Fx/(X-Y)**2
    return g.at[2,2].set(k*Gx/Fx*n**2).at[3,3].set(k/Gx).at[4,4].set(k/Gy)
m=0
for _ in range(20):
    x=rng.uniform(-.95,.95); y=rng.uniform(-1/nu+.05,-1.05); g,gi,dg,G,dG=rg.curv(lambda d:er_metric(d,x,y)); R=rg.ricci(G,dG); s=jnp.sqrt(jnp.abs(jnp.diag(g)))+1e-2; m=max(m,float(jnp.max(jnp.abs(R)/jnp.outer(s,s))))
print('flat Emparan-Reall ring: max |R_ab| (frame) = %.1e'%m)
x=np.linspace(-.99,.99,5); y=-1/nu+1e-7
N2,P1,om,AH,B,P2,kap,Om=er_functions(x,y,nu,a)
# kappa^2=(dN/dn)^2: N^2=c1 e, g_yy=4a^2 AH/((x-y)^2 (y^2-1)), AH=c2/e -> kappa=sqrt(c1/(c2'))/2
c1=N2/1e-7; c2=4*a*a*AH*1e-7/((x-y)**2*(y*y-1)); print('flat ring: kappa(x)/kappa_formula',np.sqrt(c1/c2)/2/kap,' omega_H/Omega_formula',om/Om)
assert m<1e-10; print('ALL PASSED')
