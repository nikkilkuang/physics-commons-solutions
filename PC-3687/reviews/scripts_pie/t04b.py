import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
import math, cmath
print("(ii) f(-zeta^2)/(sqrt(pi e) zeta^2 e^{-2 zeta}) - 1 , Re zeta>=1, with certified ball radius")
print(" |zeta|   max over arg of |dev|   *|zeta|^{1/2}   *|zeta|    (argmax zeta)   max ball radius | dev on the line Re zeta=1")
for R,pr in ((1.5,600),(3,600),(6,600),(12,900),(25,1500),(50,3000),(100,6000),(200,16000),(400,50000)):
    ctx.prec=pr
    pie=(arb.pi()*arb(1).exp()).sqrt()
    best=(0,None);rad=0;edge=0
    amax=math.acos(min(1,1/R))
    for i in range(-12,13):
        a=amax*i/12
        z=C(cmath.rect(R,a))
        val=f_fun(-z*z)/(pie*z*z*(-2*z).exp())-1
        A=abs(val); d=float(A.mid()); rad=max(rad,float(A.rad()))
        if d>best[0]: best=(d,cmath.rect(R,a))
        if abs(i)==12: edge=d
    print(f"{R:7.1f}   {best[0]:.5f}   {best[0]*R**.5:.4f}   {best[0]*R:.4f}   {best[1]:.3f}  {rad:.1e} | {edge:.5f}  *|zeta|={edge*R:.3f}")
