# Lemma 3 (ii),(iii); (3.4),(3.5)
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
from lib2 import *
import math, cmath, random
random.seed(2)
ctx.prec = 300
sqpe = (acb.pi()*acb(1).exp()).sqrt()
print("== (3.4),(3.5) at random points")
def G(s,t): s=A(s);t=A(t); return (1-s).gamma()*t.rgamma()*(1-s-t).rgamma()
def r(s,t):
    s=A(s);t=A(t); sn=(t*acb.pi()).sin()
    r0=sn/acb.pi()*(beta(s)-beta(1-t))
    K=f(s)+f(t)-fmh()
    return r0+sn*K/(25*acb.pi()*(s+HALF)*(t+HALF))
def rhs34(s,t):
    s=A(s);t=A(t); return (s+HALF)*(t+HALF)*t.gamma()*(1-s).rgamma()/4*(4*G(s,t)+1+r(s,t))
def rhs35(s,t):
    s=A(s);t=A(t);w=s+t;pi=acb.pi()
    return (pi*w).sin()+s.gamma()*t.gamma()*w.rgamma()/pi*(pi*s).sin()*(pi*t).sin()*((beta(s)+beta(t))/4+(f(s)+f(t)-fmh())/(100*(s+HALF)*(t+HALF)))
e4=e5=0
for _ in range(300):
    s=complex(random.uniform(-8,8),random.uniform(-3,3)); t=complex(random.uniform(0.05,12),random.uniform(-3,3))
    n=C(N2(s,t)); e4=max(e4,abs(C(rhs34(s,t))-n)/abs(n))
    lhs=C(acb.pi()*N2(s,t)*(A(s)+A(t)).rgamma()/((A(s)+HALF)*(A(t)+HALF)))
    e5=max(e5,abs(C(rhs35(s,t))-lhs)/abs(lhs))
print("  max rel err (3.4) %.1e (3.5) %.1e"%(e4,e5))
print("== Lemma 3(ii): sup over Re zeta>=1, |zeta|=R of |f/(sqrt(pi e) z^2 e^{-2z})-1| * |zeta|^{1/2} and *|zeta|")
for R in [2,4,8,16,32,64,100]:
    best=0;arg=None
    amax=math.acos(1/R)
    for k in range(0,41):
        th=amax*k/40
        z=R*cmath.exp(1j*th)
        zz=A(z); s=-zz*zz
        ctx.prec=400+int(8*R)
        val=f(s)/(sqpe*zz*zz*(-2*zz).exp())-1
        v=abs(C(val))
        if v>best: best=v;arg=th
    print("  R=%4d  sup dev=%.4f  *R^.5=%.3f  *R=%.3f at arg=%.3f"%(R,best,best*R**.5,best*R,arg))
ctx.prec=300
