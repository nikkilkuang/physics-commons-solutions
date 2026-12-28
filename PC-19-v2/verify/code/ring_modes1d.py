"""Bead (cos K chi) zero modes of the exact M=8 ring family, separated: unknown radial functions (b,c,e)(r)=r^K * polynomial(r^2),
collocation of the five linearised equations in coordinates (log r, chi); smallest singular value versus real K.
usage: ring_modes1d.py c Kmin Kmax nK [n]"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, numpy as np
_a=sys.argv; sys.argv=['x']
from ring_modes import Ring
from res3_gen import res3
sys.argv=_a
def cheb(n,x):
    th=np.arccos(np.clip(x,-1,1)); k=np.arange(n); T=np.cos(np.outer(th,k)); s=np.sin(th)[:,None]; T1=k*np.sin(np.outer(th,k))/s; T2=(x[:,None]*T1-k**2*T)/(1-x*x)[:,None]; return T,T1,T2
class Bead:
    def __init__(s,c,n=30,M=8.0,mp=None,bg=None):
        m=mp or 2*n+10; x=np.cos(np.pi*(np.arange(m)+.5)/m); s.y=(x+1)/2; s.L=np.log(s.y)/2; s.n=n; s.M=M      # y=r^2
        T,T1,T2=cheb(n,x); s.T,s.T1,s.T2=T,2*T1,4*T2      # derivatives in y
        L=s.L; R=Ring(c) if bg is None else bg; eps=1e-4
        # background derivatives in L by spectral fit in y
        p,A,B=R.fields(L); Z=np.tanh(L); y=s.y; dy=2*y     # E=(A-B)/Z^2 from a fit weighted with Z^2 (no cancellation error at the axis)
        co=[np.linalg.lstsq(T,v,rcond=1e-13)[0] for v in (B,p)]+[np.linalg.lstsq(T*(Z**2)[:,None],A-B,rcond=1e-13)[0]]; F0=(B,p,None)
        val=[]
        for q in co:
            v,v1,v2=T@q,s.T1@q,s.T2@q; val+= [v,v1*dy,0*v,v2*dy**2+v1*2*dy,0*v,0*v]
        s.fiterr=max(np.abs(T@co[0]-B).max(),np.abs(T@co[1]-p).max(),np.abs(Z**2*(T@co[2])-(A-B)).max())
        Z=-np.tanh(L); W=1/np.cosh(L)**2; G=(Z,-W,0*L,-W/Z,0*L,W,-np.tanh(L),0*L); F,J=res3(val,G,1.,2.,M); s.F=F; s.J=J; s.G=G; s.w=np.sqrt(np.sqrt(1-x*x)*np.pi/m/2)
    def matrix(s,K):
        y,L=s.y,s.L; rK=y**(K/2); T,T1,T2=s.T,s.T1,s.T2
        f=rK[:,None]*T; f1=rK[:,None]*(K*T+2*y[:,None]*T1); f2=rK[:,None]*(K*K*T+2*K*2*y[:,None]*T1+4*y[:,None]*T1+4*(y**2)[:,None]*T2)
        D={0:f,1:f1,2:-K*f,3:f2,4:-K*f1,5:-K*K*f}; Q=np.zeros((5,len(y),3*s.n)); wt=s.w/np.sqrt(1e-3+s.G[5])
        for (i,v),val in s.J.items():
            if v>=18: continue
            q,d=divmod(v,6); Q[i][:,q*s.n:(q+1)*s.n]+=(np.broadcast_to(val,y.shape)*wt)[:,None]*D[d]
        W=np.zeros((3*len(y),3*s.n)); 
        for q in range(3): W[q*len(y):(q+1)*len(y),q*s.n:(q+1)*s.n]=f*s.w[:,None]
        q_,R_=np.linalg.qr(W); u,sv,v=np.linalg.svd(R_); k=sv>1e-8*sv[0]; P=v[k].T/sv[k]
        return Q.reshape(-1,3*s.n)@P
    def smin(s,K,nv=2): return np.linalg.svd(s.matrix(K),compute_uv=False)[-nv:][::-1]
if __name__=='__main__':
    c,K1,K2,nK=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); n=int(sys.argv[5]) if len(sys.argv)>5 else 30
    B=Bead(c,n); print('c',c,'background residual',max(np.abs(B.F[i]).max() for i in range(5)),'fit error',B.fiterr)
    for K in np.linspace(K1,K2,nK): print('  K %.4f  smin %.4e %.4e'%(K,*B.smin(K)))
