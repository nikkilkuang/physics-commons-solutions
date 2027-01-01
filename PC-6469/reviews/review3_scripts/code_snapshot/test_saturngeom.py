"""Tests of saturngeom.py: consistency of ring and polar patches, smooth reference metric, exact solutions (AdS5, Schwarzschild-AdS5-like limit)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from saturngeom import *
import numpy as np
par=jnp.array([.3,-4.,3.,1.4,.3,4.,.012]); rng=np.random.default_rng(0); a=.3; bad=0
def jac(u,w): return jax.jacfwd(lambda z: jnp.stack(xy(z[0],z[1],a)))(jnp.array([u,w]))
m1=m2=m3=0
for _ in range(12):
    u=rng.uniform(.013,.04); w=rng.uniform(.02,.98); x,y=xy(u,w,a); uu,ww=uw(x,y,a); m1=max(m1,abs(uu-u)+abs(ww-w)); J=jac(u,w); L=np.eye(5); L[3:,3:]=J
    q4=jnp.array(rng.uniform(.5,1.5,9)); M=ring_to_polar(x,y,par); q3=np.array(q4); q3[[2,3,5]]=M@np.array(q4)[jnp.array([2,3,5])]; g4=pmetric(q4,u,w,par); g3=L.T@np.array(smetric(jnp.array(q3),x,y,par))@L; m2=max(m2,np.abs(g3/g4-1)[np.abs(g4)>1e-12].max())
    g4=pmetric(refP(u,w,par),u,w,par); g3=L.T@np.array(smetric(refS(x,y,par),x,y,par))@L; m3=max(m3,np.abs(g3-g4).max()/np.abs(g4).max())
print('inverse map %.1e, tensor transformation %.1e, reference metric in both patches %.1e'%(m1,m2,m3)); assert max(m1,m2,m3)<1e-9
def jet(f,p,q): z=jnp.array([p,q]); g=lambda z:f(z[0],z[1],par); d=jax.jacfwd(g)(z); h=jax.jacfwd(jax.jacfwd(g))(z); return jnp.stack([g(z),d[:,0],d[:,1],h[:,0,0],h[:,0,1],h[:,1,1]],-1)
# the residual is a tensor: compare it in both patches for q=q_ref+perturbation smooth in (x,y)
f3=lambda x,y,par: refS(x,y,par)*(1+.1*jnp.sin(x+.3*y)*jnp.arange(1,10)/9)
def f4(u,w,par):
    x,y=xy(u,w,par[0]); q=f3(x,y,par); M=ring_to_polar(x,y,par); z=jnp.linalg.solve(M,q[jnp.array([2,3,5])]); return q.at[jnp.array([2,3,5])].set(z)
m=0
for _ in range(6):
    u=rng.uniform(.014,.04); w=rng.uniform(.1,.9); x,y=xy(u,w,a); L=np.eye(5); L[3:,3:]=jac(u,w)
    E3=tensors_m(smetric,jet(f3,x,y),jet(refS,x,y),x,y,par); E4=tensors_m(pmetric,jet(f4,u,w),jet(refP,u,w),u,w,par); m=max(m,np.abs(L.T@np.array(E3[1])@L-np.array(E4[1])).max()/np.abs(np.array(E4[1])).max(),abs(E3[2]/E4[2]-1))
print('Einstein-DeTurck tensor in both patches: relative difference %.1e'%m); assert m<1e-7
# surface gravity of the reference metric on both horizons
def kapc(w,q):
    uc=par[6]; h1=1/uc+4/(1-uc); x,y=xy(uc,w,a); Hr=1-aux(x,y,par[:6])[3]; return .5*(1+uc)*h1*jnp.sqrt(Hr*q[0]*uc/q[2])
def kapr(x,q):
    yh=par[1]; a2=a*a; W=x*(1+a2)-yh*(1-a2); V=x*(1-a2)-yh*(1+a2); Hp=(1-a2)*(4/W-3/(W+par[5]*a2))*jnp.sqrt(1-bc_u(-a2*(x+yh)/(x-yh),par[6])); return V*Hp*jnp.sqrt(q[0]*(yh*yh-1)/q[2])/(4*a)
e=max([abs(kapc(w,refP(par[6]*(1+1e-13),w,par))/par[2]-1) for w in (.05,.4,.9)]+[abs(kapr(x,refS(x,par[1]*(1-1e-9),par))/par[2]-1) for x in (-.9,0.,.8)]); print('kappa of the reference metric on both horizons: relative error %.1e'%e); assert e<2e-6
print('ALL PASSED')
