"""K-bead zero modes of the exact M=8 ring family (T^2-symmetric): second smallest singular value of the wedge Jacobian at the ring solution
of amplitude c (phi on the axis circle = -2c) as a function of the real bead number K.   usage: ring_modes.py c K1 K2 nK [nx nc]"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys
_a=sys.argv; sys.argv=['x']
from wedgeM import *
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
sys.argv=_a
class Ring:
    """exact family: phi=log(cosh(T+c)/cosh(T-c)), S=cosh(T+c)^2/(2 cosh(T-c)^3), be^2=S e^{T-5c}, al^2=S e^{-T+5c}, dt=S dT, log r=-int be dT"""
    def __init__(s,c,n=6001,TM=22.0):
        T=np.linspace(-TM,TM,n); lc=lambda x: np.logaddexp(x,-x)-np.log(2); s.c=c
        ph=lc(T+c)-lc(T-c); lS=2*lc(T+c)-3*lc(T-c)-np.log(2); lb=(lS+T-5*c)/2; la=(lS-T+5*c)/2
        b0=np.exp(lb[0]); lr=-(cumulative_simpson(np.exp(lb),x=T,initial=0)+b0)       # be ~ e^{T}: the tail integral equals be(-TM)
        s.lr=lr[::-1]; s.f=[CubicSpline(np.log(-s.lr[::-1]),v) for v in (ph,la,lb)]
    def fields(s,L):
        """phi, A, B at log r = L<0"""
        x=np.log(-np.minimum(L,-1e-12)); x=np.clip(x,np.log(-s.lr[-1]) if s.lr[-1]<0 else -30,np.log(-s.lr[0])); ph,la,lb=[f(x) for f in s.f]; L=-np.exp(x)
        return ph,la-np.log(1/np.cosh(L)),lb-np.log(-np.tanh(L))
def ringstate(K,c,nx,nc,apex,kap=0.8):
    D=WedgeM(K=K,nx=nx,nc=nc,kap=kap,skew=0.0,apex=apex); R=Ring(c); G,(L,psi,g,dg,r)=D.geom(D.S,D.C); ph,A,B=R.fields(L); Z=G[0]; E=(A-B)/Z**2
    cf=D.fit(lambda S,C:A,lambda S,C:ph,lambda S,C:E); return D,cf
if __name__=='__main__':
    c,K1,K2,nK=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); nx,nc=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (20,7)
    for K in np.linspace(K1,K2,nK):
        D,cf=ringstate(K,c,nx,nc,(4,8,1)); r,J=D.jac(cf,1.,2.,8.0); n=3*D.nb; Q=J[:,:n]
        # metric normalisation: orthonormalise columns w.r.t. field values
        W=np.concatenate([np.concatenate([D.M[0] if i==j else 0*D.M[0] for i in range(3)],1) for j in range(3)])*np.tile(D.w,3)[:,None]
        q,R_=np.linalg.qr(W); u,s,v=np.linalg.svd(R_); k=s>1e-9*s[0]; P=v[k].T/s[k]; sv=np.linalg.svd(Q@P,compute_uv=False)
        print('c %.3f phi_ring %.3f K %.4f residual %.1e  smallest sv %.3e %.3e %.3e'%(c,-2*c,K,np.linalg.norm(r),sv[-1],sv[-2],sv[-3]),flush=True)
