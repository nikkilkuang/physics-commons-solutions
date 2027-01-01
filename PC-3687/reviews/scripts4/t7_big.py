import sys; sys.path.insert(0,'reviews/scripts4')
import t7_r41 as T
from rlib import *
import math
k=int(sys.argv[1]); setdps(90+int(1.3*math.sqrt(k))); T.FM=fm(); T.pi=acb.pi(); h=T.h
g=lambda s: T.Phi(s,T.tofs(s,k)).real
a,b=acb(0),q(1,4)
for _ in range(60):
    m=mid((a+b)*h)
    if g(m)>0: a=m
    else: b=m
s=mid((a+b)*h); t=T.tofs(s,k)
print('start',complex(s),complex(t))
e=acb(arb(10)**(-25)); T.e=e
for i in range(25):
    f,fs,ft,fss,fst=T.der(s,t); det=fs*fst-ft*fss
    aa=(f*fst-ft*fs)/det; bb=(fs*fs-f*fss)/det
    s=mid(s-aa); t=mid(t-bb)
    if abs(complex(aa*acb(10)**30))<1 and abs(complex(bb*acb(10)**30))<1: break
L=t.log()
print('k=%d iter %d: s*=%.8f%+.1ei t*=%.10f%+.1ei omega*=%.6f in (k-1,k): %s'%(k,i,complex(s).real,complex(s).imag,complex(t).real,complex(t).imag,complex((s+t-k)*L).real,k-1<complex(t).real<k))
