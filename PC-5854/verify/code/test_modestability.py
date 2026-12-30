"""Test of Lemma 14.1(ii) (solution.md, Section 14) that does not use its proof: number of unstable radial modes in a box, by the argument principle.
Wr(w,lam) = Wronskian in y = log x, at x = 1, of the solutions of (14.1) that radiate at H+ and at infinity; it is holomorphic in w (Im w > 0) and in lam.
lam_j(w), j = 1..n: eigenvalues of PA(w)P, P = projection onto the first n eigenfunctions of A(m/2) (the compression used in PC-980). prod_j Wr(w,lam_j(w)) is
holomorphic in w; its winding number along the boundary of the box -3 < Re w < 3.5, 0.05 < Im w < 3 is the number of modes in the box. The lemma says 0.
Positive control: m = 0 and lam = -6 instead of an eigenvalue. The hypothesis of the lemma is then violated and there are unstable modes. For w = i eta, (14.1) is the
self-adjoint problem -u''+(eta^2 p^2+2 s eta p')u = 6u, p = x+2+2/x; its eigenvalues grow with eta (checked here on a grid), so the number of modes on the imaginary axis
with eta > 0.05 is the number of eigenvalues < 6 at eta = 0.05 (finite differences).
usage: python3 test_modestability.py s m n          (about 20 seconds)"""
import numpy as np, sys
from scipy.linalg import eigvalsh_tridiagonal
s,m,n=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); L=max(abs(m),1); ls=np.arange(L,L+24.); N=len(ls)
C=np.diag(-m*s/(ls*(ls+1))); o=np.sqrt((ls[1:]**2-m*m)*(ls[1:]**2-1)/(4*ls[1:]**2-1))/ls[1:]; C+=np.diag(o,1)+np.diag(o,-1)        # cos(theta) in the basis of spin-s harmonics
A0=np.diag((ls+.5)**2); S2=np.eye(N)-C@C; e,U=np.linalg.eigh(A0+m*m/4*S2+s*m*C-m*m*np.eye(N)); P=U[:,:n]                         # A(m/2)
a0,a1,a2=P.T@A0@P,P.T@(2*s*C)@P-2*m*np.eye(n),P.T@S2@P
def end(kap,kp,sig,w,lam,K=2600):
    """psi and d psi/dy at z = 1 for the solution of (3.1) with psi(0) = 1, y = log z: series at z = |kappa|/80, then Runge-Kutta in y"""
    b=.5-sig-2j*w; B=1+2*b; c0=(.5-sig)**2-4j*w*(.5-sig)+2*kap*kp-lam; c1=2*kp*(2*w+1j*sig); c2=kp**2; z0=np.minimum(np.abs(kap)/80,.02); a=[np.ones_like(w)]
    for k in range(16): a.append(((k*(k-1)+B*k+c0)*a[k]+(c1*a[k-1] if k>0 else 0)+(c2*a[k-2] if k>1 else 0))/(2j*kap*(k+1)))
    p=sum(v*z0**k for k,v in enumerate(a)); q=sum(k*v*z0**k for k,v in enumerate(a)); y=np.log(z0); h=-y/K
    def f(y,p,q): z=np.exp(y); return q,(2j*kap/z-(B-1))*q-(c0+z*(c1+z*c2))*p
    for _ in range(K):
        a1_,b1=f(y,p,q); a2_,b2=f(y+h/2,p+h/2*a1_,q+h/2*b1); a3,b3=f(y+h/2,p+h/2*a2_,q+h/2*b2); a4,b4=f(y+h,p+h*a3,q+h*b3)
        p=p+h/6*(a1_+2*a2_+2*a3+a4); q=q+h/6*(b1+2*b2+2*b3+b4); y=y+h
    return p,q,b
def Wr(w,lam,s,m,K=2600):
    d=2*w-m; p,q,b=end(d,w,s,w,lam,K); uH,vH=p,q+(b-1j*d)*p; p,q,b=end(w,d,-s,w,lam,K); uI,vI=p,-(q+(b-1j*w)*p); return uH*vI-uI*vH     # u = z^b e^(i kappa/z) psi, y = -log z at infinity
t=lambda k: np.linspace(0,1,k,endpoint=False); w=np.concatenate([-3+6.5*t(1600)+.05j,3.5+1j*(.05+2.95*t(300)),3.5-6.5*t(300)+3j,-3+1j*(3-2.95*t(300))])
def winding(F): r=np.angle(np.roll(F,-1)/F); return r.sum()/(2*np.pi),np.abs(r).max()
lam=np.array([np.linalg.eigvals(a0+v*a1+v*v*a2) for v in w]); W=Wr(np.repeat(w,n),lam.ravel(),s,m).reshape(-1,n); z,st=winding(np.prod(W,axis=1))
i=np.arange(0,len(w),25); err=np.abs(Wr(w[i],lam[i,0],s,m,5200)/W[i,0]-1).max(); ok=abs(z)<1e-6 and st<2.5 and err<1e-2
print('s=%d m=%d n=%d: unstable modes in the box: %.6f (largest phase step %.2f; Wronskian changes by at most %.0e when the step is halved)'%(s,m,n,z,st,err),flush=True)
zc,sc=winding(Wr(w,np.full(len(w),-6+0j),s,0)); Y=np.linspace(-8,8,6001); hh=Y[1]-Y[0]; X=np.exp(Y); ev=[]
for eta in np.linspace(.05,1.5,30): ev.append(eigvalsh_tridiagonal(2/hh**2+eta**2*(X+2+2/X)**2+2*s*eta*(X-2/X),-np.ones(len(Y)-1)/hh**2,select='i',select_range=(0,5)))
ev=np.array(ev); cnt=int((ev[0]<6).sum()); mono=bool((np.diff(ev,axis=0)>0).all()); ok&=abs(zc-cnt)<1e-6 and cnt>0 and mono and sc<2.5
print('control, m=0, lam=-6: argument principle %.6f, eigenvalues below 6 at eta = 0.05: %d (monotone in eta: %s; lowest ones %s)'%(zc,cnt,mono,np.round(ev[0][:4],3)))
print('PASS' if ok else 'FAIL')
