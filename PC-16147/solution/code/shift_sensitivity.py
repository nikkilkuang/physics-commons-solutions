"""How far does a relative change of order 1/k of every bounce move the semiclassical zeros? The next order of the short-wave expansion multiplies the amplitude of a bounce by
1 + i c/k with a real function c of order one that is invariant under T_d. Here c is replaced by several test functions of the flight length theta and of the amplitude, normalised to
mean 1 or to mean 0 and variance 1, and the zeros of det(1-L') are computed again by Newton iteration on the full matrix. Printed: k*(shift), real and imaginary part.
If the matrices amplified the change (non-normality), k*|shift| would grow with k.     usage: shift_sensitivity.py d irr list.npz k m,q,n number"""
import os,sys; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, scipy.linalg as sla, time
from semiop import SemiOp
d,irr,f,k0=float(sys.argv[1]),sys.argv[2],sys.argv[3],float(sys.argv[4]); q=tuple(int(x) for x in sys.argv[5].split(',')); n=int(sys.argv[6]); S=SemiOp(d,*q); t=time.time(); am=S.amp.copy(); th=S.theta
z=np.load(f)['z']; C={6:.7,8:.56,10:.47}[int(d)]; z=z[(z.imag>-C)&(z.real>=k0)]; z=z[np.argsort(z.real)][:n]; N=lambda x:(x-x.mean())/x.std(); a=np.abs(am)
def newton(k,tol=1e-9):
    for it in range(10):
        L,dL=S.dense(k,irr,True); st=1/np.trace(sla.lu_solve(sla.lu_factor(np.eye(len(L))-L,check_finite=False),dL,check_finite=False)); k+=st
        if abs(st)<tol: return k
    return np.nan
base=[]
for x in z: S.amp=am; base.append(newton(x))
base=np.array(base); print(f"d/R={d:g} {irr} {q}: {len(z)} zeros {z[0].real:.6g} <= k <= {z[-1].real:.6g}")
for name,c in (('c = 1',np.ones_like(th)),('c = (theta-mean)/sd',N(th)),('c = (amplitude-mean)/sd',N(a)),('c = cos(40 theta)*sqrt2',np.sqrt(2)*np.cos(40*th))):
    o=[]
    for x in base: S.amp=am*(1+1j*c/x.real); o.append((newton(x)-x)*x.real)
    o=np.array(o); print(f"   {name:28s} k*Re: mean {o.real.mean():+.3f}, rms {np.sqrt((o.real**2).mean()):.3f}, max |.| {abs(o.real).max():.3f};   k*Im: mean {o.imag.mean():+.3f}, rms {np.sqrt((o.imag**2).mean()):.3f}, max |.| {abs(o.imag).max():.3f};   k*|shift|: rms {np.sqrt((abs(o)**2).mean()):.3f}, max {abs(o).max():.3f}   (failed {np.isnan(o).sum()})",flush=True)
print(f"   {time.time()-t:.0f} s")
