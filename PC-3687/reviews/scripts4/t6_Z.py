# 6.3(v): non-real singular points Z of the zero functions of N_I; numbering jumps across the arc through z
import sys; sys.path.insert(0,'reviews/scripts4')
from t6_pf import *
import random, cmath, math
setdps(50)
def dd(s,t):
    f0=NI(s,t); fp=NI(s+e,t); fm_=NI(s-e,t); gp=NI(s,t+e); gm=NI(s,t-e)
    fpp=NI(s+e,t+e); fpm=NI(s+e,t-e); fmp=NI(s-e,t+e); fmm=NI(s-e,t-e)
    return f0,(fp-fm_)/(2*e),(gp-gm)/(2*e),(fp-2*f0+fm_)/(e*e),(fpp-fpm-fmp+fmm)/(4*e*e)
def newton2(s,t):
    for i in range(50):
        f,fs,ft,fss,fst=dd(s,t); det=fs*fst-ft*fss
        try: a=(f*fst-ft*fs)/det; b=(fs*fs-f*fss)/det
        except ZeroDivisionError: return None
        A=abs(complex(a));B=abs(complex(b))
        if A!=A or B!=B: return None
        m=max(A,B)
        if m>1: a=mid(a/m);b=mid(b/m)
        s=mid(s-a); t=mid(t-b)
        if abs(complex(s))>40 or abs(complex(t))>40: return None
        if max(A,B)<1e-18: return complex(s),complex(t)
    return None
random.seed(int(sys.argv[1])); Z=[]
for _ in range(int(sys.argv[2])):
    r=newton2(acb(random.uniform(-6,6),random.uniform(-3,3)),acb(random.uniform(-6,3),random.uniform(0,3)))
    if r is None: continue
    s,t=r
    if abs(t)>7: continue
    if t.imag<0: s,t=s.conjugate(),t.conjugate()
    if any(abs(t-y[1])<1e-7 and abs(s-y[0])<1e-7 for y in Z): continue
    Z.append((s,t))
Z.sort(key=lambda x:(abs(x[1]+.5)))
for s,t in Z: print('Z: t=%.6f%+.6fi s=%.5f%+.5fi'%(t.real,t.imag,s.real,s.imag))
