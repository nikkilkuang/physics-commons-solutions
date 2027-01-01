import time
from flint import acb, arb, ctx
from nz import NA, NB, NI, jets, mid, nmax_for
from track import *
ctx.prec=200
t=acb(-0.55,0.01); s=acb(8.3,0.2)
for prec in (80,120,200):
    ctx.prec=prec
    a=time.time()
    for _ in range(10): jets(NI,s,t)
    print(prec, nmax_for(complex(s)), (time.time()-a)/10)
ctx.prec=120
half=arb(1)/2
n=[0]
def rec(t,s): n[0]+=1
r=arb(0.0934)
a=time.time()
s0=f0_real(-half+r); print('f0',time.time()-a, complex(s0))
a=time.time()
s1=follow(arc(-half,r,0,arb.pi()*0.9),s0,record=rec); print(n, time.time()-a, complex(s1))
n[0]=0; a=time.time()
s1=follow(arc(-half,r,arb.pi()*0.9,arb.pi()*0.99),s1,record=rec); print(n, time.time()-a, complex(s1))
n[0]=0; a=time.time()
s1=follow(arc(-half,r,arb.pi()*0.99,arb.pi()*0.999),s1,record=rec); print(n, time.time()-a, complex(s1))
