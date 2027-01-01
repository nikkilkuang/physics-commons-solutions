"""Claim [N] of 5.1: d ln[(-det h)|K|^2]/d ln r > 0 for strings along c1 d_phi1+c2 d_phi2 at any (r,theta) for |Omega_i|<=1. Own metric (GPP form); adversarial minimisation by differential evolution, 40-digit recheck."""
import numpy as np, mpmath as mp, sys, time
np.seterr(all='ignore')
def lnF(r,s2,a,b,ea,eb,m,O1,O2,c1,c2,X=np):
    """(-det h)*|K|^2 with K=(1,O1,O2), C=(0,c1,c2); s2=sin^2 theta"""
    k2=1-s2; Xa,Xb=ea*(2-ea),eb*(2-eb); W=s2/Xa+k2/Xb; U=(r*r+b*b)*s2+(r*r+a*a)*k2; eK=W-a*s2*O1/Xa-b*k2*O2/Xb; eC=-a*s2*c1/Xa-b*k2*c2/Xb; g1,g2=(r*r+a*a)*s2/Xa,(r*r+b*b)*k2/Xb; f=2*m/U
    kk=f*eK*eK-W*(1+r*r)+g1*O1*O1+g2*O2*O2; kc=f*eK*eC+g1*O1*c1+g2*O2*c2; cc=f*eC*eC+g1*c1*c1+g2*c2*c2; return (kc*kc-kk*cc),-kk
def par(P,sa,sb):
    r0=10**P[:,0]; ea,eb=10**P[:,1],10**P[:,2]; a,b=sa*(1-ea),sb*(1-eb); m=(r0**2+a*a)*(r0**2+b*b)*(1+r0**2)/(2*r0**2); r=np.sqrt(r0**2*(1+10**P[:,3])); s2=np.sin(P[:,4])**2; O1,O2=np.tanh(P[:,5]),np.tanh(P[:,6]); return r,s2,a,b,ea,eb,m,O1,O2,np.cos(P[:,7]),np.sin(P[:,7])
def T(r0,a,b): return r0*(1+r0**2)*(1/(r0**2+a*a)+1/(r0**2+b*b))-1/r0
def obj(P,sa,sb):
    q=par(P,sa,sb); h=1e-5; D0,N0=lnF(*q); Dp,Np=lnF(q[0]*(1+h),*q[1:]); Dm,Nm=lnF(q[0]*(1-h),*q[1:]); g=(np.log(Dp*Np)-np.log(Dm*Nm))/(2*h); ok=(N0>1e-7*(1+q[0]**2))&(Np>0)&(Nm>0)&(D0>0)&(Dp>0)&(Dm>0)&(T(10**P[:,0],q[2],q[3])>0); return np.where(ok,g,1e3)
LO=np.array([-3,-4,-4,-4,0,-9,-9,0.]); HI=np.array([3,0,0,8,np.pi/2,9,9,np.pi]); rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); t0=time.time(); best=1e9
while time.time()-t0<float(sys.argv[2] if len(sys.argv)>2 else 70):
    sa,sb=rng.choice([-1,1]),rng.choice([-1,1]); n=400; P=rng.uniform(LO,HI,(n,8)); v=obj(P,sa,sb)
    for _ in range(250):
        i,j,k=[rng.permutation(n) for _ in range(3)]; Q=np.where(rng.uniform(size=(n,8))<.8,.4*P[v.argmin()]+.6*P[i]+.7*(P[j]-P[k]),P); Q=np.clip(Q,LO,HI); u=obj(Q,sa,sb); t=u<v; P[t]=Q[t]; v[t]=u[t]
    t=v.argmin()
    if v[t]<best: best=v[t]; print('min dln/dlnr = %.4e  signs %d %d'%(best,sa,sb),'lr+ %.2f l(1-a) %.2f l(1-b) %.2f ly %.2f th %.3f O1 %.6f O2 %.6f al %.3f'%(*P[t,:5],np.tanh(P[t,5]),np.tanh(P[t,6]),P[t,7]),'N/(1+r2) %.2e'%(lnF(*par(P[t:t+1],sa,sb))[1][0]/(1+par(P[t:t+1],sa,sb)[0][0]**2)),flush=True); keep=(P[t].copy(),sa,sb)
# recheck in 40 digits
mp.mp.dps=40; P,sa,sb=keep; f=[mp.mpf(float(z)) for z in P]; r0=mp.mpf(10)**f[0]; ea,eb=mp.mpf(10)**f[1],mp.mpf(10)**f[2]; a,b=int(sa)*(1-ea),int(sb)*(1-eb); m=(r0**2+a*a)*(r0**2+b*b)*(1+r0**2)/(2*r0**2); r=mp.sqrt(r0**2*(1+mp.mpf(10)**f[3])); q=(mp.sin(f[4])**2,a,b,ea,eb,m,mp.tanh(f[5]),mp.tanh(f[6]),mp.cos(f[7]),mp.sin(f[7])); g=lambda L:(lambda z:mp.log(z[0]*z[1]))(lnF(r*mp.exp(L),*q)); print('40 digits:',mp.nstr(mp.diff(g,0),10),' |K|^2=',mp.nstr(lnF(r,*q)[1],8))
