"""Lemma 3 (ii),(iii): measured sup of |ratio-1| * |zeta|^{1/2}, |zeta|  and |s|^{1/2}; uniformity in the argument."""
import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
import math, cmath
ctx.prec=900
pie=(arb.pi()*arb(1).exp()).sqrt()
def rel(z,R,al):  # helper
    return z
print("(ii) f(-zeta^2)/(sqrt(pi e) zeta^2 e^{-2 zeta}) - 1 , Re zeta>=1")
print(" |zeta|   max over arg of |dev|   *|zeta|^{1/2}   *|zeta|    (argmax: zeta)")
for R in (1.5,3,6,12,25,50,100,200,400):
    best=(0,None)
    amax=math.acos(min(1,1/R))
    for i in range(-24,25):
        a=amax*i/24
        z=C(cmath.rect(R,a)); 
        val=f_fun(-z*z)/(pie*z*z*(-2*z).exp())-1
        d=float(abs(val).mid()); 
        if d>best[0]: best=(d,complex(z.real.mid(),z.imag.mid()) if False else cmath.rect(R,a))
    print(f"{R:7.1f}   {best[0]:.5f}   {best[0]*R**.5:.4f}   {best[0]*R:.4f}   {best[1]:.3f}")
# (iii): T_-(s): evaluate from its definition by integrating along gamma_-  (independent of the formula)
def Tm(s,sgn=-1):
    """T_- = int_{gamma_-} z^{-s} h dz : path from 1 leaving to the left, then Im z<0, to infinity"""
    s=C(s)
    def h(z): return (1-z)**(-fmpq(7,2))*(-z/(1-z)).exp()
    # path : 1-x (x:0->1/2), arc below from 1/2 to -i.. choose: from 1 left to 1/2, then line to 1/2 - i*?, then ray to infinity
    J=acb(0,1)*sgn
    def F(z): return (-s*z.log())*1, h(z)
    f1=lambda x,_: ((-s*(1-x).log()).exp()*h(1-x))*(-1)          # z=1-x, x from 0 to 1/2
    # near x=0 h ~ x^{-7/2} e^{-1/x}: cut at tiny x (super-exponentially small)
    x0=acb(fmpq(1,900))
    I=acb.integral(f1,x0,acb(fmpq(1,2)),rel_tol=arb(2)**-150,abs_tol=arb(2)**-200)
    f2=lambda y,_: (-s*(acb(fmpq(1,2))+J*y).log()).exp()*h(acb(fmpq(1,2))+J*y)*J
    I+=acb.integral(f2,acb(0),acb(2),rel_tol=arb(2)**-150,abs_tol=arb(2)**-200)
    z0=acb(fmpq(1,2))+J*2
    # ray to infinity z=z0/u, u from 1 to 0 ; z^{-s-7/2} decays; map u=v^2
    def f3(v,_):
        u=v*v; z=z0/u
        # (1-z)^{-7/2} on the lower side: 1-z has arg in (0,pi) for Im z<0 -> principal branch ok
        return (-s*(z0.log()-u.log())).exp()*h(z)*(z0/(u*u))*2*v
    I+=acb.integral(f3,acb(fmpq(1,10**6)),acb(1),rel_tol=arb(2)**-100,abs_tol=arb(2)**-150)
    return I
ctx.prec=300
print("\n(iii) identity sin(pi s) f = (e^{-i pi s}T_- - e^{i pi s}T_+)/(2i) by direct contour integration of T_+-")
I=acb(0,1)
for s in (0.3+0.2j,0.8-1.1j,2.6+0.9j,5.3+0.1j,3.0+4.0j):
    a=Tm(s,-1); b=Tm(s,+1); S=C(s)
    l=(acb.pi()*S).sin()*f_fun(S); r=((-I*acb.pi()*S).exp()*a-(I*acb.pi()*S).exp()*b)/(2*I)
    print("  s=",s," |l-r|/|l| =",float((abs(l-r)/abs(l)).mid()))
    print("     T_-/(sqrt(pi e)s e^{2i sqrt s}) =", complex(float((a/(pie*S*(2*I*S.sqrt()).exp())).real.mid()),float((a/(pie*S*(2*I*S.sqrt()).exp())).imag.mid())))
# uniform asymptotics: with f known, use  T_- for |s| large via H? -> T_- = -e^{i pi s}H - f and H=int_0^inf x^{-s}h(-x)dx for -5/2<Re s<1 ;
# for all Re s: solve from f and its conjugate relation is not possible, so test the consequence used in the paper:
ctx.prec=1500
print("\n sin(pi s)f(s) versus leading form, sup over arg s in [-pi/2,pi/2]:  dev = |lhs-lead| / (|s|^{1/2} max(|e^{-i pi s+2i sqrt s}|,|e^{i pi s-2 i sqrt s}|))")
for R in (2,5,10,30,100,300,1000):
    best=0;arg=0;bnd=0
    for i in range(-40,41):
        a=math.pi/2*i/40; s=C(cmath.rect(R,a)); rs=s.sqrt()
        l=(acb.pi()*s).sin()*f_fun(s)
        A=(-I*acb.pi()*s+2*I*rs).exp(); B=(I*acb.pi()*s-2*I*rs).exp()
        lead=pie*s*(A-B)/(2*I)
        m=max(float(abs(A).mid().log()),float(abs(B).mid().log()))
        d=abs(l-lead)/arb(m).exp()/arb(R).sqrt()
        d=float(d.mid()); 
        if d>best: best,arg=d,a
        bnd=max(bnd,float((abs(l)/((1+abs(s))*(arb.pi()*abs(s.imag)).exp())).mid()))
    print(f" |s|={R:5d}  dev={best:.4f} (arg s={arg:.2f})   sup |sin(pi s)f|/((1+|s|)e^(pi|Im s|)) = {bnd:.4f}")
print("\n last formula of (iii), |Im t|<=1: sup |sin(pi t)f(t)+sqrt(pi e)t sin(pi t-2 sqrt t)|/|t|^{1/2}")
for T in (1,2,5,20,100,500,2000):
    best=0
    for k in range(0,21):
        for it in (-1,-0.5,-0.25,0,0.25,0.5,1):
            t=C(complex(T+k/20,it)); 
            d=abs((acb.pi()*t).sin()*f_fun(t)+pie*t*(acb.pi()*t-2*t.sqrt()).sin())/abs(t).sqrt()
            best=max(best,float(d.mid()))
    print(f" Re t={T:5d}: {best:.4f}")
