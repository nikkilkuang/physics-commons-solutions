"""Classical quantities of the four-sphere repeller from transfer operators on the symbolic patches (route A).
 gamma_0 : escape rate,            sum_t J^{-1} exp(gamma*theta) has leading eigenvalue 1
 s_A     : area exponent,          sum_t J^{-s}                  has leading eigenvalue 1   (posing paper's "d_H")
 s_1     : diameter exponent,      sum_t |D psi_t e|^s                      on functions of (point, direction e) has leading eigenvalue 1:  sum over words of alpha_1^s
 s_2     : lower exponent,         sum_t |det D psi_t| |D psi_t e|^(s-2)    on functions of (point, direction e) has leading eigenvalue 1:  sum over words of alpha_2^s
           (integral over the initial direction of |J_w e|^-s, J_w=(D psi_w)^-1, which is between |J_w|^-s and C_s |J_w|^-s for 0<s<1)
 s_2 <= Hausdorff dimension <= box dimension <= s_1  (solution.md 2.2).
y=psi_t(x') is the contraction x'->y on the spheres along the leaf with past word (t,P').
The derivative D psi_t is written in orthonormal frames of the tangent planes AT THE POINTS x' and y (review 1: with the frames of the patch centres s_1 was wrong by 1.3e-4).
usage: classical.py d   (prints all quantities for several memories m, numbers of future symbols q (patch size), degrees n)"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla
from scipy.optimize import brentq
from numba import njit, prange
import tetra
from chain import solve_chain, _basis
from semiop import SemiOp, source, guess, canon, cheb

@njit(cache=True)
def dpsi(A,B,cB,cc,n0):
    """derivative of B(on sphere cB) -> last reflection point y, as a 3x3 matrix acting on tangent vectors at B"""
    n=n0.copy(); solve_chain(A,B,cc,n); N=cc.shape[0]
    p=A.copy(); q=cc[0]+n[0]; v=q-p; v=v/np.sqrt((v*v).sum()); T=np.empty((3,2)); _basis(v,T); dx=np.zeros((3,2)); dv=T.copy()
    M0=np.zeros((3,2)); M1=np.zeros((3,2)); y=np.zeros(3)
    for j in range(N+1):
        q=(cc[j]+n[j]) if j<N else B; nn=n[j] if j<N else B-cB
        t=np.sqrt(((q-p)**2).sum()); vn=(v*nn).sum(); dx2=dx+t*dv
        for a in range(2):
            nd=0.0
            for i in range(3): nd+=nn[i]*dx2[i,a]
            for i in range(3): dx2[i,a]-=nd/vn*v[i]
        if j==N: M1=dx2; break
        if j==N-1: M0=dx2.copy(); y=q.copy()
        dv2=np.empty((3,2))
        for a in range(2):
            s=0.0
            for i in range(3): s+=nn[i]*dv[i,a]+v[i]*dx2[i,a]
            for i in range(3): dv2[i,a]=dv[i,a]-2*(nn[i]*s+vn*dx2[i,a])
        v=v-2*vn*nn; dx=dx2; dv=dv2; p=q
    G=M1.T@M1; return M0@np.linalg.inv(G)@M1.T, y

def tframe(E,n):
    """orthonormal frame of the plane orthogonal to the unit vector n, next to the frame E (3x2) of the patch centre (polar decomposition)"""
    P=E-np.outer(n,n@E); w,V=np.linalg.eigh(P.T@P); return P@(V/np.sqrt(w))@V.T
class Classical:
    def __init__(self,d,m=4,n=3,nphi=24,q=1):
        S=self.S=SemiOp(d,m,q,n); C=S.C; W=S.W; nb=len(S.rows); Nn=len(S.nodes); self.nphi=nphi
        self.lam=lambda w: self._lead(w)
        # derivative of psi in the local frames of the representative patches
        th=np.pi*np.arange(nphi)/nphi; e=np.stack([np.cos(th),np.sin(th)],0)      # directions mod pi
        self.norm=np.empty((nb,Nn,nphi)); self.ang=np.empty((nb,Nn,nphi)); self.sv=np.empty((nb,Nn,2))
        for b in range(nb):
            w=W[S.rows[b]]; t=[t for t in range(4) if t!=w[0]][int((S.rows[:b]==S.rows[b]).sum())]
            Pp=(t,)+w[:m+1]; A=source(C,t,w[0]); cc=np.array([C[s] for s in Pp[1:-1]]); n0=guess(C,Pp); cB=C[w[m]]
            for i in range(Nn):
                x=S.nc[S.rows[b]]*np.sqrt(1-S.rad[S.rows[b]]**2*(S.nodes[i]**2).sum())+S.rad[S.rows[b]]*S.E[S.rows[b]]@S.nodes[i]
                D,y=dpsi(A,cB+x,cB,cc,n0)
                O=tetra.OMAT[S.gs[b]]; D2=(O@tframe(S.E[S.cols[b]],O.T@(y-C[w[m-1]]))).T@D@tframe(S.E[S.rows[b]],x)        # 2x2 in orthonormal frames at y and x (g^{-1} applied on the image)
                v=D2@e; self.norm[b,i]=np.sqrt((v**2).sum(0)); self.ang[b,i]=np.arctan2(v[1],v[0]); self.sv[b,i]=np.linalg.svd(D2,compute_uv=False)
        self.J=1/S.amp**2
    def _mat(self,w):
        """operator on functions of the point only, weights w (nb,Nn)"""
        S=self.S; B=np.matmul(S.Pp[None]*w[:,None,:],S.PhiY); return B
    def lead(self,w):
        S=self.S; Bk=S._rep(self._mat(w),'A1'); bs=S.Np; Nw=len(S.W); M=np.zeros((Nw,bs,Nw,bs))
        for i in range(len(Bk)): M[S.rows[i],:,S.cols[i],:]+=Bk[i].real
        ev=np.linalg.eigvals(M.reshape(Nw*bs,-1)); return ev[np.argmax(np.abs(ev))].real
    def lead_dir(self,s,which=1):
        """leading eigenvalue of f -> sum_t |D psi e|^s f(y,[D psi e]) (which=1) or with the weight |det D psi| |D psi e|^(s-2) (which=2); power iteration, spectral in the angle"""
        S=self.S; nphi=self.nphi; Nw=len(S.W); nb,Nn=len(S.rows),len(S.nodes)
        jj=np.arange(-(nphi//2-1),nphi//2)                               # exp(2 i j phi)
        F=np.exp(2j*jj[:,None]*np.pi*np.arange(nphi)[None]/nphi).conj()/nphi   # values->coefficients
        E=np.exp(2j*self.ang[...,None]*jj)                               # (nb,Nn,nphi,nj)
        wt=self.norm**s if which==1 else self.sv.prod(-1)[...,None]*self.norm**(s-2); c=np.zeros((Nw,S.Np,nphi)); c[:,0]=1.0; lam=0
        for it in range(400):
            cf=np.einsum('wpa,ja->wpj',c,F)                              # coefficients in the angle
            g=np.einsum('bnp,bpj->bnj',S.PhiY,cf[S.cols]); val=wt*np.einsum('bnj,bnaj->bna',g,E).real
            v=np.zeros((Nw,Nn,nphi)); np.add.at(v,S.rows,val); c2=np.einsum('pn,wna->wpa',S.Pp,v)
            l2=np.linalg.norm(c2)/np.linalg.norm(c); c=c2/np.linalg.norm(c2)*1.0
            if abs(l2-lam)<1e-13*l2: break
            lam=l2
        return l2
if __name__=='__main__':
    d=float(sys.argv[1])
    for (m,n,nphi,q) in [(2,3,16,1),(2,3,16,2),(3,3,16,1),(3,4,24,1),(3,3,24,2),(4,3,24,1)]:
        c=Classical(d,m,n,nphi,q); th=c.S.theta
        g=brentq(lambda g:c.lead(np.exp(g*th)/c.J)-1,0.1,2.5,xtol=1e-13); sA=brentq(lambda s:c.lead(c.J**(-s))-1,0.05,1.0,xtol=1e-13)
        s1=brentq(lambda s:c.lead_dir(s)-1,0.1,2.0,xtol=1e-12); s2=brentq(lambda s:c.lead_dir(s,2)-1,0.1,0.95,xtol=1e-12)
        print(f"d/R={d:g} m={m} q={q} n={n} nphi={nphi}: gamma0={g:.8f}  s_A={sA:.8f}  2 s_A={2*sA:.8f}  s_1={s1:.8f}  s_2={s2:.8f}  sv ratio max/min over one step {(c.sv[...,0]/c.sv[...,1]).max():.3f}",flush=True)
