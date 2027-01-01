"""replace the reference metric by the low-degree part of the solution; usage regauge.py start.npz lev L0[,L0,...] out"""
import sys; from stretch import *
def levels(B): 
    L=np.empty(B.n,int)
    for c,f,(m,n),a,b in B.blk: L[a:b]=abs(m)+abs(n)+2*np.arange(b-a)
    return L
class SR(S16):
    """reference metric = metric with the coefficients zref (of a solver of level levr)"""
    def __init__(B,lev,zref=None,levr=None,**k): B._zr,B._lr=zref,levr; super().__init__(lev,**k)
    def setref(B,z=None):
        if B._zr is None: return S16.setref(B,B.z0)
        A=S16.__new__(S16) if False else None
        z=embed_level(B,B._lr,B._zr); S16.setref(B,z)
def embed_level(B,levA,zA):
    A=Blk(B,levA); d={(c,f):zA[a:b] for c,f,key,a,b in A}; o=np.zeros(B.n)
    for c,f,key,a,b in B.blk:
        if (c,f) in d: v=d[c,f]; k=min(len(v),b-a); o[a:a+k]=v[:k]
    return o
def Blk(B,lev):
    """block list of a solver of level lev (same charges v1,v2) without building tables"""
    v1,v2=B.v1,B.v2; ch=[]
    for al in range(-lev,lev+1):
        for be in range(-lev,lev+1):
            mu=(v1[0]*al+v2[0]*be,v1[1]*al+v2[1]*be)
            if ((al,be)>(0,0) or (al,be)==(0,0)) and min(abs(mu[0]-q)+abs(mu[1]-q) for q in (0,1,-1,2,-2))<=lev: ch.append((al,be))
    ch.sort(key=lambda c:(c!=(0,0),c)); o=[]; k=0
    for c in ch:
        mu=(v1[0]*c[0]+v2[0]*c[1],v1[1]*c[0]+v2[1]*c[1]); par=c[0]%2
        for f,q in CF:
            if (f in EV)!=(par==0) or (c==(0,0) and f in ('g3B','gBB')): continue
            m,n=mu[0]-q,mu[1]-q; nl=(lev-abs(m)-abs(n))//2+1
            if nl<=0: continue
            o.append((c,f,(m,n),k,k+nl)); k+=nl
    return o
def spec(B,z):
    L=levels(B); isA=np.concatenate([[b[1] in OD]*(b[4]-b[3]) for b in B.blk]); isG=np.concatenate([[b[1]=='Gam']*(b[4]-b[3]) for b in B.blk]); s=''
    for nm,m in (('g',~isA&~isG),('Gam',isG),('A',isA)): s+=' %s:'%nm+' '.join('%.0e'%np.sqrt((z[m&((L==l)|(L==l+1))]**2).sum()) for l in range(0,B.lev,4))
    return s
if __name__=='__main__':
    d=np.load(sys.argv[1]); lev=int(sys.argv[2]); t0=time.time(); l0=int(d['lev']); z0=d['z']; B=SR(lev); z=embed_level(B,l0,z0); L=levels(B); print('lev',lev,'n',B.n,'P',B.P); print('start',spec(B,z),flush=True)
    for L0 in [int(x) for x in sys.argv[3].split(',')]:
        zr=np.where(L<=L0,z,0); S16.setref(B,zr); r,xi,nb,k,LU=newton(B,z,1.0,it=12,maxstep=1.0,fac=.05); print('L0 %d res %.1e it %d'%(L0,nb,k),fmt(B.info(r,1.0)),'t=%.0f'%(time.time()-t0)); print('     ',spec(B,r),flush=True)
        if nb<1e-8: z=r; np.savez(sys.argv[4],z=z,xi=1.0,lev=lev,zref=zr)
