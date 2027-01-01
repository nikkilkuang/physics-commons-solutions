"""Route B and C for the dimension of the forward-trapped set in the section of the posing paper
(rays started parallel to -z above one sphere, coordinates x,y).
B: true boundaries of the regions with >=T prescribed reflections -> area A and diameter; sums of A^s and diam^s.
C: box counting of the trapped set (points with T_c prescribed reflections)."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1'); os.environ.setdefault('NUMBA_NUM_THREADS','3')
import sys, numpy as np
from numba import njit, prange
from scipy.optimize import brentq
import tetra
from chain import _basis
@njit(cache=True)
def solve_plane(B,cc,n):
    """incoming direction -z (plane wave), reflections at cc, end point B; returns nothing, n overwritten"""
    N=cc.shape[0]; e=np.empty((N+1,3)); l=np.empty(N+1); x=np.empty((N+2,3)); T=np.empty((N,3,2))
    e[0,0]=0;e[0,1]=0;e[0,2]=-1.0; x[N+1]=B
    for it in range(40):
        for j in range(N): x[j+1]=cc[j]+n[j]; _basis(n[j],T[j])
        for j in range(1,N+1):
            d=x[j+1]-x[j]; l[j]=np.sqrt((d*d).sum()); e[j]=d/l[j]
        H=np.zeros((N,2,2)); Bk=np.zeros((N,2,2)); g=np.zeros((N,2)); u=np.zeros((N,2)); Cp=np.zeros((N,2,2)); dp=np.zeros((N,2))
        for j in range(N):
            df=e[j]-e[j+1]; g[j]=T[j].T@df; nd=(n[j]*df).sum(); i0=0.0 if j==0 else 1/l[j]; i1=1/l[j+1]
            ta=T[j].T@e[j]; tb=T[j].T@e[j+1]
            for a in range(2):
                for b in range(2):
                    dl=1.0 if a==b else 0.0; H[j,a,b]=(dl-ta[a]*ta[b])*i0+(dl-tb[a]*tb[b])*i1-nd*dl
            if j<N-1:
                pb=T[j+1].T@e[j+1]; S=T[j].T@T[j+1]
                for a in range(2):
                    for b in range(2): Bk[j,a,b]=-(S[a,b]-tb[a]*pb[b])*i1
        for j in range(N):
            M=H[j].copy(); r=-g[j].copy()
            if j>0: M-=Bk[j-1].T@Cp[j-1]; r-=Bk[j-1].T@dp[j-1]
            Mi=np.linalg.inv(M); dp[j]=Mi@r; Cp[j]=Mi@Bk[j]
        u[N-1]=dp[N-1]
        for j in range(N-2,-1,-1): u[j]=dp[j]-Cp[j]@u[j+1]
        um=np.abs(u).max(); sc=1.0 if um<0.3 else 0.3/um
        for j in range(N):
            v=n[j]+sc*(T[j]@u[j]); n[j]=v/np.sqrt((v*v).sum())
        if um<3e-15: break
@njit(parallel=True,cache=True)
def regions(C,W,nb,out,ctr):
    """W (N,T) sphere sequences; out (N,nb,2) boundary points, ctr (N,2)"""
    N,T=W.shape
    for i in prange(N):
        cc=np.empty((T-1,3)); n=np.empty((T-1,3))
        for j in range(T-1): cc[j]=C[W[i,j]]
        B=C[W[i,T-1]].copy()
        for j in range(T-1):
            a=(np.array([0,0,1.0])*np.sqrt(((C[1]-C[0])**2).sum()) if j==0 else C[W[i,j-1]]-cc[j]); b=C[W[i,j+1]]-cc[j]; v=a/np.sqrt((a*a).sum())+b/np.sqrt((b*b).sum()); n[j]=v/np.sqrt((v*v).sum())
        solve_plane(B,cc,n); ctr[i,0]=cc[0,0]+n[0,0]; ctr[i,1]=cc[0,1]+n[0,1]
        if nb>0:
            y=cc[T-2]+n[T-2]; e=B-y; e=e/np.sqrt((e*e).sum()); Q=np.empty((3,2)); _basis(e,Q); n0=n.copy()
            for q in range(nb):
                ph=2*np.pi*q/nb; n[:]=n0
                # tangent ray: end point at the rim seen from the current last reflection point (iterate twice)
                for it in range(3):
                    y=cc[T-2]+n[T-2]; w=B-y; D=np.sqrt((w*w).sum()); w/=D; a=Q[:,0]*np.cos(ph)+Q[:,1]*np.sin(ph); a=a-(a*w).sum()*w; a/=np.sqrt((a*a).sum())
                    sa=1/D; P=B-w*sa+a*np.sqrt(1-sa*sa)      # tangent point
                    solve_plane(P,cc,n)
                out[i,q,0]=cc[0,0]+n[0,0]; out[i,q,1]=cc[0,1]+n[0,1]
def frame(d):
    C=tetra.centers(d); top=C[3]/np.linalg.norm(C[3]); z=np.array([0,0,1.]); v=np.cross(top,z); s=np.linalg.norm(v); K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); R=np.eye(3)+K+K@K*((1-top@z)/s**2)
    return C@R.T
def seqs(T):
    W=np.array([[3]])
    for _ in range(T-1): W=np.array([list(w)+[s] for w in W.tolist() for s in range(4) if s!=w[-1]])
    return W
if __name__=='__main__':
    d=float(sys.argv[1]); C=frame(d); Tm=int(sys.argv[2]); Tc=int(sys.argv[3]); nb=24; prev=None
    for T in range(3,Tm+1):
        W=seqs(T); out=np.empty((len(W),nb,2)); ctr=np.empty((len(W),2)); regions(C,W,nb,out,ctr)
        p=out-ctr[:,None]; A=0.5*np.abs((p[:,:,0]*np.roll(p[:,:,1],-1,1)-p[:,:,1]*np.roll(p[:,:,0],-1,1)).sum(1)); dm=np.sqrt(((p[:,:,None]-p[:,None])**2).sum(-1)).max((1,2))
        if prev is not None:
            sA=brentq(lambda s:np.log((A**s).sum()/(prev[0]**s).sum()),0.01,2); sD=brentq(lambda s:np.log((dm**s).sum()/(prev[1]**s).sum()),0.01,2)
            print(f"d/R={d:g} B: T={T-1},{T} regions {len(W)}: area exponent {sA:.5f} (x2 = {2*sA:.5f})  diameter exponent {sD:.5f}",flush=True)
        prev=(A,dm)
    W=seqs(Tc); ctr=np.empty((len(W),2)); regions(C,W,0,np.empty((len(W),0,2)),ctr); L=np.log(d-1+np.sqrt((d-1)**2-1)); res=[]
    x=ctr-ctr.min(0); rng=np.random.default_rng(0); js=np.arange(2,Tc-3); ns=8     # box sizes over (Tc-5) factors exp(L), ns steps each, averaged over shifts
    eps=np.exp(-L*np.arange(2*ns,(Tc-3)*ns+1)/ns); N=[]
    for e in eps:
        c=[]
        for _ in range(4): q=np.floor(x/e+rng.random(2)).astype(np.int64); c.append(len(np.unique(q[:,0]*4000000007+q[:,1])))
        N.append(np.mean(c))
    lN=np.log(N); le=np.log(1/eps); sl=[(lN[i+ns*(Tc-5)]-lN[i])/(le[i+ns*(Tc-5)]-le[i]) for i in range(len(eps)-ns*(Tc-5))]; f=np.polyfit(le,lN,1)[0]
    print(f"d/R={d:g} C: box counting, {len(W)} points, {Tc-5} factors of Lambda={np.exp(L):.2f}, boxes {eps[-1]:.1e}..{eps[0]:.1e}: end-to-end slope {np.mean(sl):.4f}, least squares {f:.4f}",flush=True)
