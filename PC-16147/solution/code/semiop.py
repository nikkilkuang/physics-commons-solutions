"""Semiclassical (Gutzwiller-Voros) transfer operator with symbolic memory for the four-sphere billiard.

A wave on sphere s_0 with past word P=(s_{-m},...,s_0) and future word F=(s_1,...,s_q) is written
   f(y) = a_W(y) exp(i k S_P(y)),   W=(P;F),  a_W polynomial of total degree <= n on a small patch of the sphere.
One bounce:  a_{W'}(x') = - sum_t exp(i k [S_{P+}(x')-S_{P'}(x')]) J^{-1/2}(x') a_W(y(x')),  W=(t,W'[:-1]), P+=(t,P').
S_P(y) = length of the Fermat chain from a virtual source inside s_{-m} through s_{-m+1..-1} to y.
Sector alpha: equivariant functions A_{gW}(g y)=D_alpha(g) A_W(y); one representative word per S4 orbit.
"""
import numpy as np, itertools
from numba import njit, prange
import tetra
from chain import solve_chain, tube_area_last_leg

F_SRC=0.55; F_OFF=0.25      # virtual source position inside the first sphere of a past word (free numerical parameters)

def words(length):
    """canonical representatives (first occurrences in order 0,1,2,3) of words with adjacent letters distinct"""
    out=[(0,1)]
    for _ in range(length-2):
        new=[]
        for w in out:
            mx=max(w)
            for s in range(min(mx+2,4)):
                if s!=w[-1]: new.append(w+(s,))
        out=new
    return out

def canon(w):
    """returns (canonical word, permutation g with w = g(canonical))"""
    mp={}; 
    for s in w:
        if s not in mp: mp[s]=len(mp)
    rest=[s for s in range(4) if s not in mp]
    for s in rest: mp[s]=len(mp)
    g=[0]*4
    for s,i in mp.items(): g[i]=s
    return tuple(mp[s] for s in w), tuple(g)

def source(C,a,b):
    """virtual source in sphere a for a wave travelling to sphere b, symmetric under exchange of the two other spheres"""
    d=np.linalg.norm(C[b]-C[a]); e=(C[b]-C[a])/d
    oth=[s for s in range(4) if s not in (a,b)]; mid=(C[oth[0]]+C[oth[1]])/2-C[a]
    p=mid-(mid@e)*e; p/=np.linalg.norm(p)
    return C[a]+F_SRC*e+F_OFF*p

def guess(C,seq):
    """initial normals at the interior spheres of seq"""
    n=[]
    for j in range(1,len(seq)-1):
        v=(C[seq[j-1]]-C[seq[j]])+(C[seq[j+1]]-C[seq[j]]); n.append(v/np.linalg.norm(v))
    return np.array(n).reshape(-1,3)

@njit(parallel=True, cache=True)
def _batch(A,B,cc,n0,S,Y,J,res,wantJ):
    for i in prange(A.shape[0]):
        n=n0[i].copy(); L,r=solve_chain(A[i],B[i],cc[i],n)
        S[i]=L; res[i]=r
        N=cc.shape[1]
        if N>0: Y[i]=cc[i,N-1]+n[N-1]
        if wantJ: J[i]=tube_area_last_leg(A[i],B[i],cc[i],n)

def chains(A,B,cc,n0,wantJ):
    M=len(A); S=np.empty(M); Y=np.zeros((M,3)); J=np.ones(M); res=np.empty(M)
    if M: _batch(np.ascontiguousarray(A),np.ascontiguousarray(B),np.ascontiguousarray(cc),np.ascontiguousarray(n0),S,Y,J,res,wantJ)
    return S,Y,J,res

def polyidx(n): return [(a,b) for s in range(n+1) for a in range(s,-1,-1) for b in [s-a]]
def cheb(xi,n,idx):
    """values of T_a(xi1)T_b(xi2)"""
    T1=np.empty(xi.shape[:-1]+(n+1,)); T2=T1.copy(); x=xi[...,0]; y=xi[...,1]
    T1[...,0]=1;T2[...,0]=1
    if n>0: T1[...,1]=x;T2[...,1]=y
    for j in range(2,n+1):
        T1[...,j]=2*x*T1[...,j-1]-T1[...,j-2]; T2[...,j]=2*y*T2[...,j-1]-T2[...,j-2]
    a=np.array([i[0] for i in idx]); b=np.array([i[1] for i in idx])
    return T1[...,a]*T2[...,b]

class SemiOp:
    def __init__(self,d,m,q,n,rfac=1.25,verbose=False):
        self.d,self.m,self.q,self.n=d,m,q,n
        C=self.C=tetra.centers(d)
        W=self.W=words(m+q+1); self.widx={w:i for i,w in enumerate(W)}; Nw=len(W)
        self.idx=polyidx(n); Np=self.Np=len(self.idx)
        # --- patch centres: Fermat chain from the source of the past word to the centre of sphere s_q
        def centre_points(wl):
            """wl: list of words (P;F..) with |P|=m+1; returns points on s_0 for rays aimed at the centre of the last sphere"""
            A=np.array([source(C,w[0],w[1]) for w in wl]); B=np.array([C[w[-1]] for w in wl])
            cc=np.array([[C[s] for s in w[1:-1]] for w in wl]); n0=np.array([guess(C,w) for w in wl])
            # need the point on sphere s_0 = index m in the word -> interior index m-1
            pts=np.empty((len(wl),3))
            for i in range(len(wl)):
                nn=n0[i].copy(); L,r=solve_chain(A[i],B[i],cc[i],nn); pts[i]=nn[m-1]
                assert r<1e-9,(wl[i],r)
            return pts                       # unit normals
        nc=self.nc=centre_points(W)
        ext=[w+(s,) for w in W for s in range(4) if s!=w[-1]]
        ne=centre_points(ext).reshape(Nw,3,3)
        # local frames: e2 normal to the mirror plane of (2 3) for the two-letter word
        E=np.empty((Nw,3,2)); 
        for i,w in enumerate(W):
            z=nc[i]
            r=C[2]-C[3]; r=r-(r@z)*z
            if np.linalg.norm(r)<1e-3: r=np.cross(z,[0.3,0.5,0.8])
            r/=np.linalg.norm(r); E[i,:,1]=r; E[i,:,0]=np.cross(r,z)
        self.E=E
        self.rad=np.array([rfac*max(np.linalg.norm(E[i].T@(ne[i,j]-nc[i])) for j in range(3)) for i in range(Nw)])
        self.sym=[i for i,w in enumerate(W) if max(w)==1]; assert len(self.sym)==1
        # --- nodes: concentric rings, symmetric in xi2
        nr=n//2+1; nodes=[]
        rr=np.cos(np.pi*(np.arange(nr)+0.5)/(2*nr))           # Chebyshev radii in (0,1)
        nth=2*n+2
        for r0 in rr:
            for t in range(nth): 
                th=2*np.pi*(t+0.5)/nth; nodes.append((r0*np.cos(th),r0*np.sin(th)))
        nodes=self.nodes=np.array(nodes); Nn=len(nodes)
        self.Pp=np.linalg.pinv(cheb(nodes,n,self.idx))        # (Np,Nn)
        # --- transitions
        X=nc[:,None,:]*np.sqrt(1-(self.rad[:,None]**2)*(nodes**2).sum(1)[None])[...,None]+self.rad[:,None,None]*np.einsum('wia,na->wni',E,nodes)
        rows=[];cols=[];gs=[]; A=[];B=[];cc=[];n0=[];A2=[];cc2=[];n02=[]
        self.trans=[]
        for i,w in enumerate(W):
            for t in range(4):
                if t==w[0]: continue
                wp=(t,)+w[:-1]; cw,g=canon(wp); rows.append(i); cols.append(self.widx[cw]); gs.append(tetra.PIDX[g])
                Pp=(t,)+w[:m+1]
                A.append(source(C,t,w[0])); cc.append([C[s] for s in Pp[1:-1]]); n0.append(guess(C,Pp))
        self.rows=np.array(rows);self.cols=np.array(cols);self.gs=np.array(gs); nb=len(rows)
        Xs=X+C[[w[m] for w in W]][:,None,:]                  # points on the actual spheres
        XB=Xs[self.rows]                                     # (nb,Nn,3)
        rep=lambda a:np.repeat(np.array(a)[:,None],Nn,axis=1).reshape((nb*Nn,)+np.array(a).shape[1:])
        S1,Y,J,res=chains(rep(A),XB.reshape(-1,3),rep(cc),rep(n0),True)
        # reference phase of the truncated past word
        A2=[source(C,w[0],w[1]) for w in W]; cc2=[[C[s] for s in w[1:m]] for w in W]; n02=[guess(C,w[:m+1]) for w in W]
        cc2=np.array(cc2).reshape(Nw,m-1,3); n02=np.array(n02).reshape(Nw,m-1,3)
        rp=lambda a:np.repeat(np.array(a)[:,None],Nn,axis=1).reshape((Nw*Nn,)+np.array(a).shape[1:])
        S2,_,_,res2=chains(rp(A2),Xs.reshape(-1,3),rp(cc2),rp(n02),False)
        self.res=max(res.max(),res2.max())
        self.theta=S1.reshape(nb,Nn)-S2.reshape(Nw,Nn)[self.rows]
        self.amp=-1/np.sqrt(J.reshape(nb,Nn))
        # local coordinates of g^{-1} y in the patch of the representative word
        cs=C[[w[m-1] for w in W]][self.rows]                  # sphere on which y lies (s'_{-1})
        ny=Y.reshape(nb,Nn,3)-cs[:,None,:]
        ny0=np.einsum('bji,bnj->bni',tetra.OMAT[self.gs],ny)   # O^T n
        xi=np.einsum('bia,bni->bna',E[self.cols],ny0-nc[self.cols][:,None,:])/self.rad[self.cols][:,None,None]
        self.xi=xi; self.PhiY=cheb(xi,n,self.idx)              # (nb,Nn,Np)
        self.lmean=self.theta.mean()
        if verbose: print(f"d={d} m={m} q={q} n={n}: {Nw} words, Np={Np}, Nn={Nn}, chains res={self.res:.1e}, max|xi|={np.sqrt((xi**2).sum(-1)).max():.3f}, radii {self.rad.min():.2e}..{self.rad.max():.2e}")
    # ---- matrices
    def blocks(self,k,deriv=False):
        w=self.amp*np.exp(1j*k*self.theta)
        B=np.matmul(self.Pp[None]*w[:,None,:],self.PhiY)
        if not deriv: return B
        dB=np.matmul(self.Pp[None]*(w*1j*self.theta)[:,None,:],self.PhiY)
        return B,dB
    def _rep(self,B,irr):
        D=tetra.IRREPS[irr][self.gs]; dm=D.shape[1]; nb=len(B); Np=self.Np
        Bk=np.einsum('bpq,buv->bpuqv',B,D).reshape(nb,Np*dm,Np*dm)
        # projector for the two-letter word: a(xi1,-xi2) = D(sigma) a(xi1,xi2)
        Ds=tetra.IRREPS[irr][tetra.PIDX[(0,1,3,2)]]; par=np.array([(-1.0)**b for a,b in self.idx])
        P=0.5*(np.eye(Np*dm)+np.kron(np.diag(par),Ds)); s=self.sym[0]
        r=self.rows==s; c=self.cols==s
        Bk[r]=P@Bk[r]; Bk[c]=Bk[c]@P
        return Bk
    def dense(self,k,irr,deriv=False):
        dm=tetra.DIM[irr]; bs=self.Np*dm; Nw=len(self.W)
        def asm(B):
            M=np.zeros((Nw,bs,Nw,bs),complex)
            np.add.at(M,(self.rows,slice(None),self.cols),self._rep(B,irr)) if False else None
            Bk=self._rep(B,irr)
            for i in range(len(Bk)): M[self.rows[i],:,self.cols[i],:]+=Bk[i]
            return M.reshape(Nw*bs,Nw*bs)
        if deriv:
            B,dB=self.blocks(k,True); return asm(B),asm(dB)
        return asm(self.blocks(k))
    def sparse(self,k,irr,deriv=False):
        import scipy.sparse as sp
        dm=tetra.DIM[irr]; bs=self.Np*dm; Nw=len(self.W)
        def asm(B):
            Bk=self._rep(B,irr); o=np.lexsort((self.cols,self.rows))
            ptr=np.concatenate([[0],np.cumsum(np.bincount(self.rows,minlength=Nw))])
            return sp.bsr_matrix((Bk[o],self.cols[o],ptr),shape=(Nw*bs,Nw*bs))
        if deriv:
            B,dB=self.blocks(k,True); return asm(B),asm(dB)
        return asm(self.blocks(k))
