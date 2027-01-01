# Item 1: Steps 3,4, Remark 2.1.  Points that-t_k, sign checks, branch point pairs near sigma_k, their distance.
import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
import math
setdps(110)
h=q(1,2)
def bis(fun,a,b,n=400):
    fa=fun(a).real; 
    for _ in range(n):
        m=mid((a+b)*h); fmv=fun(m).real
        if (fmv>0)==(fa>0): a=m
        else: b=m
        if abs(complex(b-a))<1e-95: break
    return mid((a+b)*h)
def that(k):
    # (2.14)
    g=lambda tau: 1+(k+1-tau+h)*tau-1/(k+1-tau)
    return bis(g,acb(-2)/k,acb(0))-h
def sigma(k,t):
    return newton(NA,acb(k)-t,t)
ths=[]
for k in range(3,61): ths.append((k,that(k)))
ok=all(float(complex(ths[i][1]).real)<float(complex(ths[i+1][1]).real) for i in range(len(ths)-1))
print('that_k increasing for k=3..60:',ok, ' last:',complex(ths[-1][1]).real)
bad=[]
for k,t in ths:
    if k<4: continue
    X=acb(k)+1-(t+h)
    a=X-q(1,4); b=X+q(1,4)
    Fa=F(a,t).real; Fb=F(b,t).real
    s=bis(lambda s:F(s,t),a,b) if ((Fa>0)!=(Fb>0)) else None
    if s is None: bad.append((k,'no sign change')); continue
    dsF=ds(F,s,t).real; dtF=dt(F,s,t).real
    sp=-dtF/dsF
    I=(sigma(k,t),sigma(k+1,t))
    inside = complex(I[0]).real<complex(s).real<complex(I[1]).real
    if not (dsF<0 and sp>0 and inside and abs(complex(s+t-(k+h)))<=.25): bad.append((k,complex(s),complex(dsF),complex(sp),inside))
print('Step 3 failures for k=4..60:',bad)
