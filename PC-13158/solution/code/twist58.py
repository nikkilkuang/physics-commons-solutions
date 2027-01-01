"""Diagonal cylinders with an odd number N of sites, momentum pi +- pi/N: twist-field levels with spin +-1/2.  On the Ashkin-Teller (orbifold) line the sector psi -> -psi contains, besides the partner levels at K=0, the Z2-odd states of the twisted
sector, weights (9/16,1/16) and (1/16,9/16): dimension 5/8 for every xi, spin +-1/2, two of each (one per twist field).
Matrix-free, written from the model definition (test_odd.py), no code of tmd.c used: state = one digit per site (0: no dimer on the upper bonds, 1: up-left, 2: up-right), site by site application of V, Arnoldi in the momentum sector.
usage: twist58.py N xi:T[,xi:T...] [k]    (momentum K=2 pi k/N, default k=(N+1)/2; k=0: comparison with data/odd)"""
import os
for _v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(_v,"1")
import sys,json,numpy as np
class Op:
    def __init__(s,N,k):
        s.N=N; A=np.zeros((1,0),np.int8)
        for i in range(N):      # valid states: up-right of i and up-left of i+1 share a site
            B=np.repeat(A,3,0); d=np.tile(np.arange(3,dtype=np.int8),len(A)); ok=np.ones(len(B),bool) if i==0 else ~((B[:,-1]==2)&(d==1)); A=np.concatenate([B,d[:,None]],1)[ok]
        A=A[~((A[:,-1]==2)&(A[:,0]==1))]; pw=3**np.arange(N,dtype=np.int64)[::-1]; s.ix=A@pw; inv=np.full(3**N,-1,np.int32); inv[s.ix]=np.arange(len(A)); s.n=len(A)
        B=np.where(A==1,2,0)+np.where(np.roll(A,1,1)==2,1,0); s.sh=inv[B@pw]; s.tr=inv[np.roll(A,1,1)@pw]; s.ph=np.exp(2j*np.pi*k/N); s.k=k      # shift by one bond; translation by one site
    def proj(s,x):
        y=x.copy(); t=x
        for _ in range(1,s.N): z=np.empty_like(t); z[s.tr]=t; t=z*np.conj(s.ph); y=y+t
        return y/s.N
    def V(s,xi,W,x):
        N=s.N; v=np.zeros(3**N,x.dtype); v[s.ix]=x; U={}      # U[p,f]: p type of the last site (1: up-right, 2: down-right, 0: else), f type of the first site (1: up-left, 2: down-left, 0: else)
        for i in range(N):
            sh=(3**i,3,3**(N-1-i)); new={}
            src=[((0,None),v)] if i==0 else list(U.items())
            for (p,f),a in src:
                a=a.reshape(sh)
                for b in (0,1,2):
                    if not a[:,b].any(): continue
                    for o,w in (((0,xi),(1,1.),(2,1.)) if b==0 else ((0,1.),)):
                        if i and p==1 and b==1: w=w*W      # up-right of i-1 with down-left of i
                        if i and p==2 and o==1: w=w*W      # down-right of i-1 with up-left of i
                        q=1 if o==2 else 2 if b==2 else 0; g=(1 if o==1 else 2 if b==1 else 0) if i==0 else f
                        if (q,g) not in new: new[q,g]=np.zeros(sh,x.dtype)
                        new[q,g][:,o]+=w*a[:,b]
            U={k:z.reshape(-1) for k,z in new.items()}
        r=0
        for (p,f),a in U.items(): r=r+a[s.ix]*(W if (p==1 and f==2) or (p==2 and f==1) else 1.)
        return r
    def apply(s,xi,W,x): y=s.V(xi,W,x); z=np.empty_like(y); z[s.sh]=y; return z
def levels(op,xi,T,m=60,nev=4,tol=1e-10):
    W=np.exp(1/T); rng=np.random.default_rng(1); q=op.proj(rng.random(op.n)+1j*rng.random(op.n)); Q=[q/np.linalg.norm(q)]; H=np.zeros((m+1,m),complex)
    for j in range(m):
        y=op.proj(op.apply(xi,W,Q[j]))
        for _ in range(2):
            for i in range(j+1): h=np.vdot(Q[i],y); H[i,j]+=h; y-=h*Q[i]
        b=np.linalg.norm(y); H[j+1,j]=b
        if j>=8 and j%4==0 or b<1e-12 or j==m-1:
            e,S=np.linalg.eig(H[:j+1,:j+1]); o=np.argsort(-abs(e))[:nev]; res=abs(b*S[-1,o]/np.linalg.norm(S[:,o],axis=0))/abs(e).max()
            if res.max()<tol or b<1e-12: break
        Q.append(y/b)
    return e[o],res
if __name__=='__main__':
    N=int(sys.argv[1]); k=int(sys.argv[3]) if len(sys.argv)>3 else (N+1)//2; op=Op(N,k)
    for j in sys.argv[2].split(','):
        xi,T=map(float,j.split(':')); e,res=levels(op,xi,T); print(json.dumps(dict(N=N,xi=xi,T=T,k=k,states=op.n,lnq=[float(np.log(abs(a))) for a in e],phase=[float(np.angle(a)/np.pi) for a in e],res=float(res.max()))),flush=True)
