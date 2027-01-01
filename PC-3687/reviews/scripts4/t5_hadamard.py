# 6.3(iv)(2): Hadamard product with A_n=1/(s1-f_n): uniform convergence for tau -> 0+ ; also power-type product fails
import sys; sys.path.insert(0,'reviews/scripts4')
import t5_iv as T
from rlib import *
import math,cmath,random
setdps(60)
h=T.h
s1=acb('0.2'); s=acb('1.7','0.3')
def zeros(tau,K,J):
    t=-h+acb(tau)
    lat=[]; seen=[]
    def add(z,L):
        zc=complex(z)
        for y in seen:
            if abs(y-zc)<1e-8: return
        seen.append(zc); L.append(z)
    for k in range(0,K+1):
        x=float(k)+1
        for _ in range(50): x=k+2/math.pi*math.sqrt(x)
        for d0 in (0,-.25,.25,-.5,.5,-.8):
            z=T.nw(acb(x+d0),t)
            if z is not None and complex(z).real>-3 and abs(complex(z).imag)<1e-9 and complex(z).real<K+2/math.pi*math.sqrt(K+5)+.5: add(z,lat)
    b=[]
    lam0=acb(tau).log()
    for j in range(-J,J+1):
        z=T.zeta_of(lam0+2*acb.pi()*acb(0,1)*j,t)
        if z is None: raise RuntimeError(j)
        b.append(mid(-z*z))
    return t,lat,b
print('N_II(s1,-1/2)=',complex(T.N2(s1,-h+acb(arb(10)**(-40)))) if False else '', 'expected f(s1)/100/(Gamma(1-s1)Gamma(3/2)) =',complex(fnum(s1)/100*q(3,2).rgamma()))
for tau in (1e-2,1e-3,1e-5,1e-8):
    row=[]
    for K,J in ((20,3),(40,6)):
        t,lat,b=zeros(tau,K,J)
        e=acb(arb(10)**(-20))
        f1=T.N2(s1,t); bt=(T.N2(s1+e,t)-T.N2(s1-e,t))/(2*e)/f1
        P=f1*(bt*(s-s1)).exp()
        for z in lat+b:
            y=(s-s1)/(z-s1); P=P*(1-y)*y.exp()
        N=T.N2(s,t)
        row.append((len(lat),len(b),abs(complex(P/N-1))))
    # power-type: product of (s1-f_n) over lattice bounded, over (b) ~ prod log^2/4
    divp=1.0
    for z in b[2:5] if len(b)>5 else b: divp*=abs(complex(s1-z))
    print('tau=%.0e'%tau,' (K lattice zeros, J-family, |P/N-1|):',row,'  |s1-f_0|/(log^2 tau/4)=%.3f'%(abs(complex(s1-b[len(b)//2]))/(math.log(tau)**2/4)))
