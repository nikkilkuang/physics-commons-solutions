"""Smallest eigenvalues of the quadratic form Q(X)=int |L_X gamma|^2+|L_X Gam|^2+|L_X A|^2 relative to int |X|^2 (norms with gamma, measure of the unit S^3) on vector fields X=X^a E_a, X^a harmonics of level <= L.
A Killing field of the data (gamma,Gam,A) gives the eigenvalue 0.   usage: no_killing.py coef.npz L [step]      step: charges of X under K=6d1+d2 are treated mod `step` (all fields have charges divisible by step)"""
import sys,time,numpy as np,scipy.linalg as sl
from numpy.polynomial.legendre import leggauss
from fields import *
cs=np.zeros((3,3,3))
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): cs[a,b,c]=-2; cs[b,a,c]=2                # [E_a,E_b]=cs_abc E_c
def frame(x,p1,p2):
    """E_a^i, i=(x,phi1,phi2)"""
    s=np.sqrt(x*(1-x)); c,sn=np.cos(p1+p2),np.sin(p1+p2); y=1-x; o=0*x
    return np.array([[2*s*sn,-c*x/s,c*y/s],[-2*s*c,-sn*x/s,sn*y/s],[o,1+o,1+o]])
def run(D,L,n=6,step=1,nev=8,Nx=None,Np=None):
    Nx=Nx or L+18; Np=Np or 2*L+36; t,w=leggauss(Nx); X0=(1+t)/2; ang=2*np.pi*np.arange(Np)/Np; tab={}
    modes=[(m,k,l) for m in range(-L,L+1) for k in range(-L,L+1) if abs(m)+abs(k)<=L for l in range((L-abs(m)-abs(k))//2+1)]
    # vector fields: complex basis X^3=mode (frame charge 0), X^W: X^1-iX^2=mode; use complex combinations E3, W=E1-iE2, Wb with K-charge n*m+k, minus (n+1), plus (n+1)
    BV=[(a,md,n*md[0]+md[1]+{0:0,1:-(n+1),2:(n+1)}[a]) for a in (0,1,2) for md in modes]; EIG=[]
    for cl in range(step):
        I=[b for b in BV if b[2]%step==cl]; m_=len(I); Q=np.zeros((m_,m_),complex); M=np.zeros((m_,m_),complex)
        for ix in range(Nx):
            x=np.full(Np*Np,X0[ix]); p1=np.repeat(ang,Np); p2=np.tile(ang,Np); F=FD[ix]=FD.get(ix) or real_components(evaluate(D,x,p1,p2)); E=frame(x,p1,p2)
            P={}
            for (M_,N_) in {(abs(b[1][0]),abs(b[1][1])) for b in I}: PR=ortho(M_,N_,(L-M_-N_)//2,2*X0[ix:ix+1]-1); pre=mul(pw(X0[ix:ix+1],M_/2,-1),pw(X0[ix:ix+1],N_/2,1))*np.sqrt(2.0**(M_+N_+1)); P[M_,N_]=[mul(pre,q)[:,0] for q in PR]
            ph={(m,k):np.exp(1j*(m*p1+k*p2)) for (m,k) in {b[1][:2] for b in I}}
            g=np.zeros((3,3,len(x))); dg=np.zeros((3,3,3,len(x))); A=np.array([F['A%d'%(a+1)][0] for a in range(3)]); dA=np.array([np.einsum('aiN,iN->aN',E,F['A%d'%(b+1)][1]) for b in range(3)]).swapaxes(0,1); dG=np.einsum('aiN,iN->aN',E,F['Gam'][1])
            for a in range(3):
                for b in range(3): f=F['g%d%d'%(min(a,b)+1,max(a,b)+1)]; g[a,b]=f[0]; dg[:,a,b]=np.einsum('ciN,iN->cN',E,f[1])
            ca=np.linalg.cholesky(np.moveaxis(g,2,0)); ci=np.moveaxis(np.linalg.inv(ca),0,2); T=[('t',a,b) for a in range(3) for b in range(a,3)]; R=np.empty((m_,10,len(x)),complex); V=np.empty((m_,3,len(x)),complex)
            for r,(a,(m,k,l),q) in enumerate(I):
                f=P[abs(m),abs(k)][l]; e=ph[m,k]; v=f[0]*e; dv=np.array([f[1]*e,1j*m*v,1j*k*v]); dE=np.einsum('aiN,iN->aN',E,dv); c={0:(0,0,1),1:(1,-1j,0),2:(1,1j,0)}[a]     # X=v*(E3 | E1-iE2 | E1+iE2)
                S=np.zeros((3,3,len(x)),complex); La=np.zeros((3,len(x)),complex); LG=0
                for d in range(3):
                    if c[d]==0: continue
                    S+=c[d]*v*dg[d]; La+=c[d]*v*dA[d]; LG=LG+c[d]*v*dG[d]
                    for i in range(3):                  # -gamma([X,E_i],E_j)-(i<->j), [X,E_i]=X^d cs_die E_e-E_i(X^d)E_d
                        for j in range(3):
                            u=-sum(cs[d,i,h]*g[h,j] for h in range(3))*v*c[d]+c[d]*dE[i]*g[d,j]; S[i,j]+=u; S[j,i]+=u
                        La[i]+=-sum(cs[d,i,h]*A[h] for h in range(3))*v*c[d]+c[d]*dE[i]*A[d]
                on=np.einsum('aiN,ijN,bjN->abN',ci,S,ci); R[r]=np.array([on[a_,b_]*(1 if a_==b_ else np.sqrt(2)) for _,a_,b_ in T]+list(np.einsum('aiN,iN->aN',ci,La))+[LG]); V[r]=np.einsum('iaN,i,N->aN',np.moveaxis(ca,0,2),np.array(c),v)
            R=R.reshape(m_,-1); V=V.reshape(m_,-1); wt=w[ix]/2/len(x); Q+=wt*(R.conj()@R.T); M+=wt*(V.conj()@V.T)
        EIG+=list(sl.eigh(Q,M,eigvals_only=True,subset_by_index=[0,min(nev,m_)-1]))
    return np.sort(EIG)[:nev]
if __name__=='__main__':
    D=dict(np.load(sys.argv[1])); L=int(sys.argv[2]); st=int(sys.argv[3]) if len(sys.argv)>3 else 1; FD={}; t0=time.time(); ev=run(D,L,step=st); print('%s L=%d: smallest eigenvalues of Q'%(sys.argv[1],L),' '.join('%.3e'%v for v in ev),' t=%.0f'%(time.time()-t0))
