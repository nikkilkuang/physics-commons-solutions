"""2.6: bound |G|<=24 for 0<|tau|<1/100 and dist(s, spec K(x))>=1/4 (tested with the sufficient condition dist(s,[1/3,oo))>=1/4, and at points between
   lattice zeros).  The statement s=k-t+o(1) for |s|>25/|tau|>2500 cannot be tested numerically in a meaningful way: the shift is exponentially small there."""
import cmath, math, time, random
from mylib import *
t0=time.time(); setprec(200); random.seed(1)
def G(s,t):
    s=acb(s);t=acb(t); return complex(acb(3)/4*Q.hypgeom_2f1(1-s,1-t,2-s-t,regularized=True)/Q.hypgeom_2f1(-s,-t,1-s-t,regularized=True))
m=0;m2=0;n1=n2=0
for _ in range(1500):
    t=-0.5+0.0099*math.sqrt(random.random())*cmath.exp(2j*math.pi*random.random()); s=complex(random.uniform(-60,60),random.uniform(-20,20))
    if s.real>0 and abs(s.imag)<0.26: continue
    m=max(m,abs(G(s,t))); n1+=1
for _ in range(300):
    t=-0.5+0.0099*math.sqrt(random.random())*cmath.exp(2j*math.pi*random.random()); k=random.randint(3,60); s=complex(k-t.real+random.uniform(0.3,0.7),random.uniform(-0.3,0.3))
    m2=max(m2,abs(G(s,t))); n2+=1
print("max |G|: %.3f over %d points off the half line, %.3f over %d points between lattice zeros (k>=3); bound in the text 24"%(m,n1,m2,n2))
print("time",time.time()-t0)
