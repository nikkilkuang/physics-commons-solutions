import sys; sys.path.insert(0,'reviews/scripts2_thm2')
from lib2 import *
from tminus import *
import numpy as np, random, math
random.seed(3)
ctx.prec=700
print("== sin(pi s) f(s): contour quadrature of T_-,T_+ versus closed form (flint)")
m=0
for _ in range(60):
    R=random.uniform(100,400); a=random.uniform(-0.5,0.5)*math.pi
    s=R*complex(math.cos(a),math.sin(a))
    ex=(A(s)*acb.pi()).sin()*f(s)
    sc=(-acb.pi()*abs(s.imag)).exp()
    lhs=C(ex*sc)
    # scaled evaluation
    rs=np.sqrt(s)
    e1=np.exp(-1j*np.pi*s+2j*rs-np.pi*abs(s.imag)); e2=np.exp(1j*np.pi*s-2j*rs-np.pi*abs(s.imag))
    rhs=(np.sqrt(np.pi*np.e)*s/2j*(e1*that_minus(s)-e2*that_plus(s)))[0]
    scale=abs(s)*max(abs(e1),abs(e2))*3
    m=max(m,abs(lhs-rhs)/scale)
print("  max err / scale: %.1e"%m)
print("== uniformity of T_- ~ sqrt(pi e) s e^{2i sqrt s}(1+O(|s|^-1/2)): sup_{|arg s|<=pi/2} |that-1| * |s|^{1/2}")
for R in [1e2,1e3,1e4,1e6,1e8]:
    al=np.linspace(-np.pi/2,np.pi/2,81)
    th=that_minus(R*np.exp(1j*al))
    print("  |s|=%.0e  sup=%.5f"%(R,np.max(np.abs(th-1))*R**.5))
print("== sin(pi t) f(t) + sqrt(pi e) t sin(pi t-2 sqrt t) over |t|^{1/2}, |Im t|<=1")
for T in [1e2,1e3,1e4,1e6]:
    t=T+np.random.default_rng(0).uniform(-1,1,400)+1j*np.random.default_rng(1).uniform(-1,1,400)
    d=np.abs(sinf(t)+np.sqrt(np.pi*np.e)*t*np.sin(np.pi*t-2*np.sqrt(t)))/np.sqrt(np.abs(t))
    print("  T=%.0e  max=%.3f"%(T,d.max()))
print("== E(lambda) >= c lambda^2 / c e^{|lambda|}")
l=np.linspace(1e-4,np.pi/2,4000); E=np.sinh(l)*np.sin(l)+np.cosh(l)*np.cos(l)-1
print("  min E/l^2 on (0,pi/2]: %.4f"%np.min(E/l**2)," min over [pi/2,10] of (sinh-1)/e^l: %.4f"%np.min((np.sinh(np.linspace(np.pi/2,10,1000))-1)/np.exp(np.linspace(np.pi/2,10,1000))))
