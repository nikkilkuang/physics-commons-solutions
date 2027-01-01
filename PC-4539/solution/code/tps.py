"""Independent check of the cloning results: transition-path sampling (TPS) of trajectories of length t_obs weighted by e^{-sK}, scalar model, with replica exchange in s.
Own numba implementation; it shares only the tabulated kernel with the C code.  Start: sigma_xy = 0.2 (-1)^(x+y) (both codes).
Half of the independent copies start from the trajectory without events, half from an unbiased one; both must give the same averages (convergence test).
Move: choose one of 20 check points uniformly, keep the past, regenerate the future, accept with min(1,e^{-s dK}); then swap neighbouring replicas with min(1,e^{(s_a-s_b)(K_a-K_b)}).
Compared with guided cloning (epm.gtime): <K>_s, ln Z(s) (TPS: thermodynamic integration of <K>), law of K.
usage: tps.py L T r0*t smax nrep nsweep nproc out.json"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, numba as nb, kernel
from multiprocessing import Pool
@nb.njit(cache=True)
def prop(sig,L,T,G,tleft):
    """Gillespie dynamics for a time tleft; returns the number of events"""
    N=L*L; r=np.empty(N); K=0
    for i in range(N): x=1-abs(sig[i]); r[i]=np.exp(-x**1.5/T) if x>0 else 1.0
    while True:
        R=0.0
        for i in range(N): R+=r[i]
        tleft-=np.random.exponential(1/R)
        if tleft<0: return K
        u=np.random.random()*R; j=0; c=r[0]
        while c<u and j<N-1: j+=1; c+=r[j]
        z=np.random.exponential(1.0); d=(z+abs(sig[j])-1)*(1.0 if sig[j]>=0 else -1.0); ip=np.random.randint(G.shape[0]); jx,jy=j//L,j%L; K+=1
        for a in range(L):
            for b in range(L):
                i=a*L+b; sig[i]+=d*G[ip,(a-jx)%L,(b-jy)%L]; x=1-abs(sig[i]); r[i]=np.exp(-x**1.5/T) if x>0 else 1.0
@nb.njit(cache=True)
def tps(L,T,G,tobs,nchk,S,nsw,seed,s0,cold):
    np.random.seed(seed); N=L*L; nr=len(S); C=np.zeros((nr,nchk+1,N)); K=np.zeros((nr,nchk+1)); C2=np.zeros((nchk+1,N)); K2=np.zeros(nchk+1); out=np.empty((nsw,nr)); acc=np.zeros(nr); sw=np.zeros(nr); lab=np.arange(nr)
    for q in range(nr):
        C[q,0]=s0
        for c in range(nchk):
            C[q,c+1]=C[q,c]                                             # cold start: the trajectory without events
            if not cold: K[q,c+1]=K[q,c]+prop(C[q,c+1],L,T,G,tobs/nchk)
    for m in range(nsw):
        for q in range(nr):                                              # replica at position q has s=S[q], stored in slot lab[q]
            p=lab[q]; a=np.random.randint(nchk); C2[a]=C[p,a]; K2[a]=K[p,a]
            for c in range(a,nchk): C2[c+1]=C2[c]; K2[c+1]=K2[c]+prop(C2[c+1],L,T,G,tobs/nchk)
            if np.random.random()<np.exp(-S[q]*(K2[nchk]-K[p,nchk])):
                acc[q]+=1
                for c in range(a,nchk): C[p,c+1]=C2[c+1]; K[p,c+1]=K2[c+1]
        for q in range(m%2,nr-1,2):
            if np.random.random()<np.exp((S[q]-S[q+1])*(K[lab[q],nchk]-K[lab[q+1],nchk])): sw[q]+=1; h=lab[q]; lab[q]=lab[q+1]; lab[q+1]=h
        for q in range(nr): out[m,q]=K[lab[q],nchk]
    return out,acc/nsw,2*sw/nsw
NCHK=20
@nb.njit(cache=True)
def brute(L,T,G,tobs,nt,seed,s0,kmax):
    np.random.seed(seed); h=np.zeros(kmax,np.int64); w=np.empty(L*L)
    for m in range(nt): w[:]=s0; h[min(kmax-1,prop(w,L,T,G,tobs))]+=1
    return h
def bjob(a): L,T,t,nt,sd=a; G=np.array([kernel.ob_kernel(L,(k+.5)*np.pi/128) for k in range(64)]); return brute(L,T,G,t/np.exp(-1/T),nt,sd,start(L),4000)
def start(L): return 0.2*(-1.0)**np.add.outer(np.arange(L),np.arange(L)).ravel()
def sgrid(smax,nr): return smax*np.linspace(0,1,nr)**1.5                      # denser near s=0, where K fluctuates most
def job(a): L,T,t,S,ns,sd=a; G=np.array([kernel.ob_kernel(L,(k+.5)*np.pi/128) for k in range(64)]); return tps(L,T,G,t/np.exp(-1/T),NCHK,S,ns,sd,start(L),sd%2==1)
if __name__=='__main__':
    L=int(sys.argv[1]); T=float(sys.argv[2]); t=float(sys.argv[3]); S=sgrid(float(sys.argv[4]),int(sys.argv[5])); ns=int(sys.argv[6]); npr=int(sys.argv[7]); t0=time.time(); N=L*L; job((4,1.0,1.0,S[:3],10,1))
    with Pool(npr) as p: R=p.map(job,[(L,T,t,S,ns,100+c) for c in range(npr)],chunksize=1)
    A=np.array([r[0][ns//5:] for r in R]); k=A.mean(1)/(N*t); m=k.mean(0); e=k.std(0,ddof=1)/npr**.5; lz=-np.array([np.concatenate([[0],np.cumsum(.5*(kk[1:]+kk[:-1])*np.diff(S))]) for kk in k])*N*t; acc=np.mean([r[1] for r in R],0); sw=np.mean([r[2] for r in R],0)
    kc=np.array([k[q::2].mean(0) for q in (0,1)]); ec=np.array([k[q::2].std(0,ddof=1)/(len(k)//2)**.5 for q in (0,1)])                       # hot / cold starts separately
    out=dict(k_hot=kc[0].tolist(),k_cold=kc[1].tolist(),e_hot=ec[0].tolist(),e_cold=ec[1].tolist(),L=L,T=T,t=t,s=S.tolist(),k=m.tolist(),err=e.tolist(),lnZ=lz.mean(0).tolist(),lnZerr=(lz.std(0,ddof=1)/npr**.5).tolist(),chi=(A.reshape(-1,len(S)).var(0)/(N*t)).tolist(),acc=acc.tolist(),swap=sw.tolist(),nsweep=ns,ncopies=npr,Khist=[[a.tolist() for a in np.unique(A[:,:,q],return_counts=True)] for q in range(len(S))])
    json.dump(out,open(sys.argv[8],'w'))
    for q in range(len(S)): print('TPS L=%d T=%.2f r0t=%.2f s=%.4f: <k>/r0=%.4f(%.4f) lnZ=%.2f(%.2f) hot|cold start %.3f(%.3f)|%.3f(%.3f) r0*chi=%.2f acc=%.3f swap=%.2f'%(L,T,t,S[q],m[q],e[q],out['lnZ'][q],out['lnZerr'][q],kc[0,q],ec[0,q],kc[1,q],ec[1,q],out['chi'][q],acc[q],sw[q]))
    print('%.0fs'%(time.time()-t0))
