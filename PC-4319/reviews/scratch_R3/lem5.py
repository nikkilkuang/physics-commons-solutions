import numpy as np, sys
from glue import *
rng=np.random.default_rng(3)
def rdirs(n):
    v=rng.normal(size=(3,n)); return (v/np.sqrt((v**2).sum(0))).astype(LD)
def nrm(j): # sup norms of value, grad, hess of a list of jets
    v=max(abs(q.v) for q in j) if False else None
def sup(q): return float(np.max(q))
def jn(jets):
    a0=np.max([np.abs(q.v) for q in jets],0); a1=np.max([np.abs(q.g).max(0) for q in jets],0); a2=np.max([np.abs(q.h).max((0,1)) for q in jets],0)
    return a0,a1,a2
def Efield(cf,Z,a=0):
    f=cf.fields(Z,a); Et,E=EinP3(f['gt'],f['gs']); return Et,E,f
def Emax(cf,Z,a=0):
    Et,E,f=Efield(cf,Z,a); return np.maximum(np.abs(Et),np.abs(E).max((0,1))),f
def dE(cf,Z,h,a=0):
    out=0
    for i in range(3):
        dz=np.zeros_like(Z); dz[i]=h
        Ep,Es,_=Efield(cf,Z+dz,a); Em,Es2,_=Efield(cf,Z-dz,a)
        out=np.maximum(out,np.maximum(np.abs(Ep-Em),np.abs(Es-Es2).max((0,1)))/(2*h))
    return out
def w_of(cf,Z,a=0):
    d=np.min([np.sqrt(((Z+(cf.q[a]-cf.q[b])[:,None])**2).sum(0)) for b in range(cf.n)],0)
    return np.minimum(1,cf.m+d),d
for name,P in [('n=3',polygon(3)),('n=5',polygon(5)),('dodeca',SOL['dodeca'])]:
  for m in (1e-9,1e-11,1e-13,1e-15):
    mx={}
    ok=True
    for s in (0.5,1.0,1.37,2.0):
        cf=Conf(P,m,s)
        if 4*cf.r1>cf.beta*cf.D: ok=False; break
        D,r1,mu,bD=cf.D,cf.r1,cf.mu,cf.beta*cf.D
        def upd(k,v): mx[k]=max(mx.get(k,0),float(v))
        n=4000
        # 5.1(a)
        rho=np.exp(rng.uniform(float(np.log(4*mu)),float(np.log(2*bD)),n)).astype(LD); Z=rho*rdirs(n)
        f=cf.fields(Z); et=f['gto']-f['gti']; es=f['gso']-f['gsi']
        a0,a1,a2=jn([et,es])
        upd('51a0',np.max(a0/(D*rho))); upd('51a1',np.max(a1/D)); upd('51a2',np.max(a2*rho/D))
        # 5.1(b)
        rho=(r1*(1+rng.uniform(size=n))).astype(LD); Z=rho*rdirs(n); f=cf.fields(Z)
        z=f['z']; zp=z[0]*cf.P[0][0]+z[1]*cf.P[0][1]+z[2]*cf.P[0][2]
        l1=-cf.A**2*(cf.R/(1+cf.R**2/4)+2*mu*cf.sig/cf.R**2)
        et=f['gto']-f['gti']-2*cf.B**2*cf.gam*zp; es=f['gso']-f['gsi']-l1*zp
        a0,a1,a2=jn([et,es]); upd('51b0',np.max(a0)/r1**2); upd('51b1',np.max(a1)/r1); upd('51b2',np.max(a2)); upd('l1/D',abs(l1/D))
        # 5.1(c)
        rho=np.exp(rng.uniform(float(np.log(4*mu)),np.log(0.7),n)).astype(LD); Z=rho*rdirs(n)
        w,d=w_of(cf,Z); X=Z+cf.q[0][:,None]; ax=np.sqrt((X**2).sum(0)); sel=(ax<=.5)&(d>=4*mu)
        f=cf.fields(Z[:,sel]); w=w[sel];ax=ax[sel]
        a0,a1,a2=jn([f['gt']-1,f['gs']-1]); den=cf.m/w+(ax+w)**2
        upd('51c0',np.max(a0/den)); upd('51c1',np.max(w*a1/den)); upd('51c2',np.max(w**2*a2/den))
        # 5.2(b)
        rho=(r1*(1+rng.uniform(size=n))).astype(LD); Z=rho*rdirs(n)
        e,_=Emax(cf,Z); upd('52b0',np.max(e)*r1/D); upd('52b1',np.max(dE(cf,Z,r1*LD(1e-4)))*r1**2/D)
        # 5.2(c)
        rho=np.exp(rng.uniform(float(np.log(2*r1)),np.log(1.6),n)).astype(LD); Z=rho*rdirs(n)
        w,d=w_of(cf,Z); X=Z+cf.q[0][:,None]; ax=np.sqrt((X**2).sum(0)); sel=(d>=2*r1*(1+LD(1e-3)))&(ax<1.99)
        Z=Z[:,sel]; w=w[sel]; ax=ax[sel]
        e,_=Emax(cf,Z); den=cf.m*(D/w**2+1/w)
        upd('52c0',np.max(e/den)); 
        # derivative with step prop to w
        dd=0
        hh=w*LD(1e-4)
        for i in range(3):
            dz=np.zeros_like(Z); dz[i]=hh
            Ep,Es,_=Efield(cf,Z+dz); Em,Es2,_=Efield(cf,Z-dz)
            dd=np.maximum(dd,np.maximum(np.abs(Ep-Em),np.abs(Es-Es2).max((0,1)))/(2*hh))
        upd('52c1',np.max(w*dd/den)); upd('E|x|>1',np.max(np.where(ax>=1,e,0)))
        nu=-LD(1)/10; eps=D*r1**(1-nu)
        upd('52d',max(np.max(w**(2-nu)*e)/eps, float(3*r1**(2-nu)/eps)))
    print(name,'m=%.0e'%m, 'ok' if ok else 'conditions of 5.1 violated', ' '.join('%s=%.3g'%(k,v) for k,v in mx.items()),flush=True)
