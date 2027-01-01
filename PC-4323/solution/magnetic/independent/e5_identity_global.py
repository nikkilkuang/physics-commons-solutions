"""Check by a referee of the run: evaluate (8.11), the maximum-principle quantities and the index count on the global k=2,3 solutions of e4_global.py (positive control for the lemma on a genuine global solution)."""
import numpy as np,sys,warnings; warnings.filterwarnings('ignore')
from e4_global import *
for fn in sys.argv[1:]:
    q=np.load(fn); d=Dom(int(q['k']),float(q['delta']),int(q['N'])); u=q['u']; r=analyse(d,u); n=d.z.size; t,f,L=u[:n],u[n:2*n],u[2*n:]
    Dx,Dy=d.Dx,d.Dy; ln=np.log(r['nu']); ok=d.int&(abs(d.z)>.15)       # away from the pole, where nu=0
    # ln nu is singular at the pole: use  nu-form of the identity: Lap ln nu = Lap nu/nu-|d nu|^2/nu^2
    nu=r['nu']; nx,ny=Dx@nu,Dy@nu; lapl=(d.Lap@nu)/nu-(nx**2+ny**2)/nu**2; G=r['G']; Om=r['Om']; Ox,Oy=(Dx@Om)/Om,(Dy@Om)/Om; tx,ty=Dx@t,Dy@t; tt=tx**2+ty**2; lx,ly=nx/nu,ny/nu
    lhs=np.exp(-L)*(lapl+Ox*lx+Oy*ly-2*(Ox*tx+Oy*ty)*(tx*lx+ty*ly)/tt); rhs=lambda m:3/G*(1-nu)*(m*nu-1); res=abs(lhs-rhs(3))[ok]; c2=abs(lhs-rhs(2))[ok]
    print(fn,'(8.11): max residual %.2e (size of rhs up to %.2e), control 2nu-1: %.2e'%(res.max(),abs(rhs(3)[ok]).max(),c2.max()),' nu in [%.2e,%.6f], nu=1 on hole to %.1e'%(nu.min(),nu.max(),abs(nu[d.hole]-1).max()))
    # 8.6 closed identity etc: total of |b|^2: int_H (2-Gam|b|^2)=0
    w=np.outer(d.w1,d.w2).ravel()*d.J; print('    int V(2-Gam|b|^2)=%.2e  relative to int 2V=%.3f;   int V(8.11)-type not needed'%(np.sum(w*np.exp(L)*r['V']*(2-G*r['X'])),2*np.sum(w*np.exp(L)*r['V'])))
    # Hessian of Omega at the pole: covariant Hessian eigenvalues, predicted V(3nu-1)=-1 in every direction
    i=np.argmin(abs(d.z)); a,b=Dx@Om,Dy@Om; Hxx=Dx@a-(Dx@L)*a/2+(Dy@L)*b/2; Hyy=Dy@b+(Dx@L)*a/2-(Dy@L)*b/2; print('    pole: Hess Omega = (%.6f, %.6f) (prediction V(3nu-1) = -1), dOmega=(%.1e,%.1e)'%((np.exp(-L)*Hxx)[i],(np.exp(-L)*Hyy)[i],a[i],b[i]))
