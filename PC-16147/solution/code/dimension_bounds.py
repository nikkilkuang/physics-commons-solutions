"""Two-sided bounds for the dimension of the trapped set in a cross section (see solution.md, section 2).
 For a word w let psi_w be the contraction (inverse branch), alpha1>=alpha2 its singular values.
   dim_B <= zero of P[alpha1^s] ,   dim_H >= zero of P[alpha2^s] .
 alpha1(vw)<=alpha1(v)alpha1(w), alpha2(vw)>=alpha2(v)alpha2(w): products over blocks of b steps give computable bounds
   s_low(b) <= zero P[alpha2^s] <= dim_H <= dim_B <= D_H=zero P[alpha1^s] <= s_up(b).
 Block operator: f(x) -> sum_{t1..tb} alpha_i(D psi_{t1..tb}(x))^s f(psi_{t1..tb}(x)), leading eigenvalue 1.
 Usage: dimension_bounds.py d [m n]"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys, numpy as np
from scipy.optimize import brentq
import tetra
from classical import Classical, dpsi, tframe
from semiop import source, guess, cheb
class Blocks(Classical):
    def onestep(self):
        """(nb,Nn,2,2) derivative matrices in orthonormal frames at the points, as function values at the nodes"""
        S=self.S; C=S.C; W=S.W; m=S.m; nb,Nn=len(S.rows),len(S.nodes); D2=np.empty((nb,Nn,2,2))
        for b in range(nb):
            w=W[S.rows[b]]; t=[t for t in range(4) if t!=w[0]][int((S.rows[:b]==S.rows[b]).sum())]; Pp=(t,)+w[:m+1]; A=source(C,t,w[0]); cc=np.array([C[s] for s in Pp[1:-1]]); n0=guess(C,Pp); cB=C[w[m]]
            for i in range(Nn):
                x=S.nc[S.rows[b]]*np.sqrt(1-S.rad[S.rows[b]]**2*(S.nodes[i]**2).sum())+S.rad[S.rows[b]]*S.E[S.rows[b]]@S.nodes[i]
                D,y=dpsi(A,cB+x,cB,cc,n0); O=tetra.OMAT[S.gs[b]]; D2[b,i]=(O@tframe(S.E[S.cols[b]],O.T@(y-C[w[m-1]]))).T@D@tframe(S.E[S.rows[b]],x)
        return D2
    def paths(self,bmax):
        """all b-step chains from every node: end word, end point (local coordinates), 2x2 product"""
        S=self.S; Nw,Nn=len(S.W),len(S.nodes); D1=self.onestep(); coef=np.einsum('pn,bnij->bpij',S.Pp,D1); cxi=np.einsum('pn,bna->bpa',S.Pp,S.xi)
        into=[np.where(S.rows==i)[0] for i in range(Nw)]; out=[]
        cur=[(i,S.nodes.copy(),np.tile(np.eye(2),(Nn,1,1)),i) for i in range(Nw)]           # word, points, product, start word
        for b in range(bmax):
            nxt=[]
            for (w,xi,M,w0) in cur:
                P=cheb(xi,S.n,S.idx)
                for e in into[w]: D=np.einsum('np,pij->nij',P,coef[e]); y=P@cxi[e]; nxt.append((S.cols[e],y,D@M,w0))
            cur=nxt; out.append(cur)
        return out
    def zero(self,path,which):
        S=self.S; Nw=len(S.W); Ph=[(w,w0,cheb(xi,S.n,S.idx),np.linalg.svd(M,compute_uv=False)[:,which]) for w,xi,M,w0 in path]
        def lam(s):
            A=np.zeros((Nw,S.Np,Nw,S.Np))
            for w,w0,P,sv in Ph: A[w0,:,w,:]+=S.Pp@(sv[:,None]**s*P)
            ev=np.linalg.eigvals(A.reshape(Nw*S.Np,-1)); return ev[np.argmax(np.abs(ev))].real
        return brentq(lambda s:lam(s)-1,0.2,0.8,xtol=1e-11)
if __name__=='__main__':
    d=float(sys.argv[1]); m,n=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (2,3); c=Blocks(d,m,n,16); bm=6 if m==2 else 5
    for b,p in enumerate(c.paths(bm),1): lo,up=c.zero(p,1),c.zero(p,0); print(f"d/R={d:g} m={m} n={n} blocks of {b}: s_low={lo:.6f}  s_up={up:.6f}  width {up-lo:.6f}",flush=True)
