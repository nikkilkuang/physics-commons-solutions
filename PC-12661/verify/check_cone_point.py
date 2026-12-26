"""Test of the extra term 8 pi^2 (1-1/p) rhobar(e) in the mass formula for manifolds with an exceptional orbit e of order p
(solution.md, Section 9.2, formula (9.1)).
Example: Brill-Lindquist metric g=phi^4 delta on R^3 minus p-1 points of the axis, invariant under a group Z_p of conformal rotations about
the circle {rho=1,z=0} that permutes the p ends.  M = quotient by Z_p: complete, one asymptotically flat end, scalar curvature 0, K=0,
b_1(M)=0, pi_1(M)=Z_p (p=2: the RP^3 geon).  The circle is an exceptional orbit of order p.
With W=(Z-1)/(Z+1), Z=rho+iz (unit disc), w=exp(2 pi i/p):  rho=(1-|W|^2)/|1-W|^2,  rho(T^k Z)=(1-|W|^2)/|1-w^k W|^2,
  phi=sum_k (rho(T^k Z)/rho)^(1/2),  m=2 sum_{k=1}^{p-1} 1/sin(pi k/p),
  rhobar=sum_k rho(T^k Z)=p Re((1+W^p)/(1-W^p)),  rhobar(e)=p,  b=phi^2 rho,  U=log(rhobar/b).
Claim: 16 pi m = 2*int_M |grad U|^2 dx + 8 pi^2 (1-1/p) rhobar(e),  int_M ... dx = (2 pi/p) int_disc |grad_W U|^2 rhobar d^2W.
usage: python3 check_cone_point.py"""
import os
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np
from numpy.polynomial.legendre import leggauss
def integral(p,nr=400,nt=400):
    # fundamental sector |arg W|<pi/p; the end W=1 is the only singular point of the boundary: nodes are graded towards it.
    x,wx=leggauss(nr); y,wy=leggauss(nt)
    # radius s=1-|W|, angle t: substitution s=u^3, t=(pi/p)*v^3 resolves the corner at W=1
    u=(x+1)/2; wu=wx/2; v=(y+1)/2; wv=wy/2
    s=u**3; ws=3*u**2*wu; t=np.pi/p*v**3; wt=np.pi/p*3*v**2*wv
    S,T=np.meshgrid(s,t,indexing='ij'); r=1-S; W=r*np.exp(1j*T); om=np.exp(2j*np.pi/p*np.arange(p))
    A=0;B=0;Az=0;Bz=0
    for o in om:
        d=1-o*W; a=np.abs(d); A=A+a**-2.; B=B+1/a
        # d/dW of |d|^2=d*conj(d) is -o*conj(d)
        Az=Az+o*np.conj(d)*a**-4.; Bz=Bz+0.5*o*np.conj(d)*a**-3.
    UW=Az/A-2*Bz/B                       # dU/dW;  |grad U|^2=4|dU/dW|^2
    # rhobar=p(1-|W|^(2p))/|1-W^p|^2, computed without cancellation:
    rb=p*(-np.expm1(2*p*np.log1p(-S)))/np.abs(1-W**p)**2
    f=4*np.abs(UW)**2*rb*r
    return 2*np.einsum('ij,i,j',f,ws,wt)*2*np.pi   # factor 2: t -> -t; one sector = the quotient
ok=True
for p in (2,3,4,5,7):
    m=2*np.sum(1/np.sin(np.pi*np.arange(1,p)/p))
    I1,I2=integral(p),integral(p,700,700); rhs=2*I2+8*np.pi**2*(1-1/p)*p
    print(f"p={p}: m={m:.10f} 16 pi m={16*np.pi*m:.10f}  2*int|grad U|^2={2*I2:.10f}  cone term={8*np.pi**2*(p-1):.10f}  sum={rhs:.10f}  rel.err={abs(rhs/(16*np.pi*m)-1):.1e} (quadrature change {abs(I1-I2)/I2:.1e})")
    ok&=abs(rhs/(16*np.pi*m)-1)<1e-7
print("ALL PASSED" if ok else "FAILED")
