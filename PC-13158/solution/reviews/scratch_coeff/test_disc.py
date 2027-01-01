# compare chiral polynomials in the t-frame with Ward identities / the C-library correlators at a point
from disc import *
import test_corr_fn as T
mp.mp.dps=90
import disc
x='0.14'
for ch in ((1,1,4),(1,-1,4),(-1,1,1),(1,4,1)):
    t1,t2=mp.mpf('0.41'),mp.mpf('0.17'); u=(t1-t2)/(1-t1*t2)
    w=lambda t:(1-t)/(1+t); z=[w(t1)**2,w(t2)**2,mp.mpf(1)]
    C=Chiral(x,ch,(0,0,0))
    ev=lambda P: mp.fsum(v*t1**k[0]*t2**k[1]*u**k[2] for k,v in P.items())
    for s in ((0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)):
        if any(abs(ch[i])!=1 for i in s): continue
        r=T.ward(1,ch,0,x,sum(1<<i for i in s),z); print(ch,s,mp.nstr(ev(C.corr(s)),14),mp.nstr(r,14))
