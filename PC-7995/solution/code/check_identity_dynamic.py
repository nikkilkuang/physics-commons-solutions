"""Dynamical test of Lemma 4.3 in the full nonlinear system, with the thin-shell code (shell_code.py, not evolve.py): along 24 particles of negligible weight that fall from a_L
towards the black hole through N shells of total energy about eta (part of them moving out, part moving in), ln eps - beta is compared with the time integral of the right side of (4.7).
Pi, E, F are sums over the shells outside the particle; F from (3.6): F = eps e^{mu+lam} [ -m(1+u^2)/(r(r-2m)) + (L/r^3)/<v>^2 ].  (4.7) holds for smooth matter;
for N shells an error O(1/N)+O(dt^2) is expected.  M'=1-eta.   usage: python3 check_identity_dynamic.py"""
import numpy as np
from numba import njit
from shell_code import step,resort,esolve
@njit(cache=True)
def sums(r,q,L,W,ep,order,Mp,n,out):
    N=len(r); m=Mp; mb=np.empty(N)
    for k in range(N): i=order[k]; mb[i]=m+.5*W[i]*ep[i]; m+=W[i]*ep[i]
    Ma=m; s=P=E=F=0.
    for k in range(N-1,-1,-1):
        i=order[k]; x=1-2*mb[i]/r[i]; nu2=1+L[i]/r[i]**2; v2=nu2+x*q[i]**2; u=np.sqrt(x)*q[i]/np.sqrt(v2); d=W[i]*ep[i]*(1+u*u)/(r[i]*x)
        g=np.exp(-(s+.5*d)); s+=d
        if i<n:
            u=np.sqrt(x)*q[i]/np.sqrt(nu2+x*q[i]**2); th=np.arctanh(u); pr=P/r[i]; rd=g*x*u                         # dr/dt=e^{mu-lam}u=g e^{-2lam} u
            B=g*x*(mb[i]/(r[i]*r[i]*x)-L[i]/(r[i]*(r[i]**2+L[i]))); dth=-B+F/r[i]-P*rd/r[i]**2
            beta=.5*np.log((r[i]-2*mb[i])/(r[i]-2*Ma))-np.log(np.cosh(th+pr)/np.cosh(th))
            out[i,0]=np.log(ep[i])-beta; out[i,1]=rd*E/((r[i]-2*mb[i])*(r[i]-2*Ma))+(np.tanh(th+pr)-u)*dth+u*(F/r[i]-P*rd/r[i]**2); out[i,2]=beta; out[i,3]=np.log(ep[i])
        P+=W[i]*q[i]; E+=W[i]*ep[i]; F+=W[i]*ep[i]*g*(-mb[i]*(1+u*u)/(r[i]*r[i]*x)+L[i]/r[i]**3/v2)
    return Ma
@njit(cache=True)
def go(r,q,L,W,Mp,n,dt,T):
    N=len(r); order=np.argsort(r); ep=np.empty(N); mi=Mp
    for i in order: ep[i]=esolve(r[i],q[i],L[i],mi,W[i]); mi+=W[i]*ep[i]
    cnt=np.zeros(1,np.int64); a=np.zeros((n,4)); b=np.zeros((n,4)); I=np.zeros(n); res=np.zeros(n); dl=np.zeros(n); db=np.zeros(n); done=np.zeros(n,np.bool_); Ma=sums(r,q,L,W,ep,order,Mp,n,a); s0=a.copy()
    for it in range(int(T/dt)):
        step(r,q,L,W,ep,order,Mp,dt,1e-3); resort(r,q,L,W,ep,order,Mp,cnt); sums(r,q,L,W,ep,order,Mp,n,b)
        for i in range(n):
            if done[i] or r[i]<=max(2.45,2*Ma+.3): done[i]=True; continue
            I[i]+=.5*dt*(a[i,1]+b[i,1]); res[i]=max(res[i],abs(b[i,0]-s0[i,0]-I[i])); dl[i]=max(dl[i],abs(b[i,3]-s0[i,3])); db[i]=max(db[i],abs(b[i,2]-s0[i,2]))
        a[:]=b
        if done.all(): break
    return res,dl,db,I,cnt[0],Ma,done.sum()
def case(eta,N,dt,seed):
    rng=np.random.default_rng(seed); n=24
    Lp=rng.uniform(13.,60.,n); sL=(Lp-np.sqrt(Lp*Lp-12*Lp))/2; rp=sL-.25; top=np.sqrt((1-2/sL)*(1+Lp/sL**2)); ep=top*(1+rng.choice([.05,.2,1.,5.],n)); x=1-2/rp; qp=-np.sqrt(ep**2-x*(1+Lp/rp**2))/x
    R=np.concatenate([rng.uniform(2.35,3.2,N//3),rng.uniform(3.,16.,N-N//3)]); Q=np.concatenate([rng.uniform(1.,25.,N//3),rng.uniform(-12.,6.,N-N//3)]); LL=rng.uniform(0.,40.,N); y=1-2/R; e=np.sqrt(y*(1+LL/R**2+y*Q*Q)); W=np.full(N,eta/e.sum())
    r=np.concatenate([rp,R]); q=np.concatenate([qp,Q]); L=np.concatenate([Lp,LL]); w=np.concatenate([np.full(n,1e-14),W]); Mp=1-eta
    res,dl,db,I,cn,Ma,dn=go(r,q,L,w,Mp,n,dt,60.)
    eta=Ma-Mp; print(f"eta={eta:.4f} N={N} dt={dt} seed={seed}: {dn} of {n} test particles finished, crossings {cn}, M_ADM={Ma:.4f};  max |change of ln eps| {dl.max():.4f} ({dl.max()/eta:.2f} eta), max |change of beta| {db.max():.4f}, max |integral| {np.abs(I).max():.4f};  largest deviation from (4.7): {res.max():.2e}, relative {res.max()/dl.max():.1e}")
if __name__=='__main__':
    for a in ((.1,1000,.01,1),(.1,2000,.005,1),(.1,4000,.0025,1),(.3,2000,.005,2),(.3,4000,.0025,2),(.01,4000,.0025,3)): case(*a)
