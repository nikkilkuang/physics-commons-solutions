"""Periodic orbits of the four-sphere billiard in the fundamental domain and the symmetry-reduced
Gutzwiller-Voros cycle expansion (independent of the transfer-operator code)."""
import numpy as np, numba as nb, sys, time
from numba import njit, prange
import tetra
from chain import _basis

def necklaces(n, kk=3):
    """primitive necklaces (Lyndon words) of length <= n over {0..kk-1}, Duval's algorithm"""
    out=[[] for _ in range(n+1)]; w=[-1]
    while w:
        w[-1]+=1; m=len(w); out[m].append(tuple(w))
        while len(w)<n: w.append(w[-m])
        while w and w[-1]==kk-1: w.pop()
    return out

@njit(cache=True)
def _cyc(cc, O, n, maxit=60):
    """closed orbit with x_{N}=O x_0. cc (N,3) centres; n (N,3) normals (guess, overwritten). O maps point 0 to point N"""
    N=cc.shape[0]
    T=np.empty((N+1,3,2)); x=np.empty((N+1,3)); e=np.empty((N,3)); l=np.empty(N); P=np.empty((N,3,3))
    um=1.0
    for it in range(maxit):
        for j in range(N): x[j]=cc[j]+n[j]; _basis(n[j],T[j])
        x[N]=O@x[0]; T[N]=O@T[0]
        for j in range(N):
            d=x[j+1]-x[j]; l[j]=np.sqrt((d*d).sum()); e[j]=d/l[j]
            for a in range(3):
                for b in range(3): P[j,a,b]=((1.0 if a==b else 0.0)-e[j,a]*e[j,b])/l[j]
        H=np.zeros((2*N,2*N)); g=np.zeros(2*N)
        A=np.zeros((N,2,2)); B=np.zeros((N,2,2))
        for j in range(N):
            ein = e[j-1].copy() if j>0 else O.T@e[N-1]
            Pin = P[j-1].copy() if j>0 else O.T@P[N-1]@O
            df=ein-e[j]
            g[2*j:2*j+2]=T[j].T@df
            nd=(n[j]*df).sum()
            A[j]=T[j].T@(Pin+P[j])@T[j]
            A[j,0,0]-=nd; A[j,1,1]-=nd
            B[j]=-(T[j].T@P[j]@T[j+1])
            H[2*j:2*j+2,2*j:2*j+2]+=A[j]
            jn=(j+1)%N
            H[2*j:2*j+2,2*jn:2*jn+2]+=B[j]
            H[2*jn:2*jn+2,2*j:2*j+2]+=B[j].T
        u=np.linalg.solve(H,-g)
        um=np.abs(u).max(); sc=1.0 if um<0.3 else 0.3/um
        for j in range(N):
            nn=n[j]+sc*(T[j]@u[2*j:2*j+2]); n[j]=nn/np.sqrt((nn*nn).sum())
        if um<2e-15: break
    # transfer matrix of the second variation, over one (reduced) period
    M=np.eye(4)
    for j in range(N):
        Bi=np.linalg.inv(B[j]); Bm=B[j-1] if j>0 else B[N-1]
        S=np.zeros((4,4)); S[0,2]=1;S[1,3]=1
        S[2:4,0:2]=-(Bi@Bm.T.copy()); S[2:4,2:4]=-(Bi@A[j])
        M=S@M
    return l.sum(), M, um

@njit(parallel=True, cache=True)
def _all(cc, O, n0, L, M, um):
    for i in prange(cc.shape[0]):
        l,m,u=_cyc(cc[i],O[i],n0[i]); L[i]=l; M[i]=m; um[i]=u

def orbits(d, nmax, verbose=False):
    """returns list over n: dict(words, L, lam (N,2) complex expanding eigenvalues, h (perm index))"""
    C=tetra.centers(d); nk=necklaces(nmax); res=[None]
    for n in range(1,nmax+1):
        W=np.array(nk[n],dtype=np.int64)
        N=len(W); sph=np.empty((N,n+1),dtype=np.int64); h=np.empty(N,dtype=np.int64)
        st0=(0,1,2,3)
        # vectorised state propagation
        st=np.tile(np.array(st0),(N,1)); sph[:,0]=st[:,1]
        prev=np.empty(N,dtype=np.int64); 
        for j in range(n):
            a,b,c,e=st.T.copy(); s=W[:,j]
            new=np.where((s==0)[:,None],np.stack([b,a,c,e],1),np.where((s==1)[:,None],np.stack([b,c,a,e],1),np.stack([b,e,a,c],1)))
            st=new; sph[:,j+1]=st[:,1]
        # h maps the initial state to the final state
        h=np.array([tetra.PIDX[tuple(x)] for x in st])
        O=tetra.OMAT[h]
        cc=C[sph[:,:n]]
        nxt=C[sph[:,1:]]; prv=np.concatenate([np.einsum('nji,nj->ni',O,C[sph[:,n-1]])[:,None],C[sph[:,:n-1]]],1)
        a=(nxt-cc)/d+(prv-cc)/d; n0=a/np.linalg.norm(a,axis=-1)[...,None]
        L=np.empty(N); M=np.empty((N,4,4)); um=np.empty(N)
        _all(cc,O.copy(),n0.copy(),L,M,um)
        ev=np.linalg.eigvals(M); idx=np.argsort(-np.abs(ev),axis=1)[:,:2]
        lam=np.take_along_axis(ev,idx,1)
        res.append(dict(W=W,L=L,lam=lam,h=h,um=um.max()))
        if verbose: print(n,N,"max Newton step",um.max(),flush=True)
    return res

if __name__=='__main__':
    d=float(sys.argv[1]); nmax=int(sys.argv[2])
    t=time.time(); R=orbits(d,nmax); print("time",time.time()-t)
    for n in range(1,min(nmax,3)+1):
        r=R[n]
        for i in range(len(r['L'])):
            print(''.join(map(str,r['W'][i])), "%.6f"%r['L'][i], np.round(r['lam'][i],4), tetra.PERMS[r['h'][i]])
    print("number of primitive orbits per length:",[len(R[n]['L']) for n in range(1,nmax+1)], "total",sum(len(R[n]['L']) for n in range(1,nmax+1)))
