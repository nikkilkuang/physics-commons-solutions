from core import *
import time
for n in (20,60,100,200):
    for pr in (128,256,512,1024):
        ctx.prec=pr
        s=acb(n+0.37,0.2); t=acb(-0.1,0.3)
        t0=time.time()
        for _ in range(20): v=N1(s,t)
        dt=(time.time()-t0)/20
        print(n,pr,"%.2e s"%dt,"rel acc bits",v.rel_accuracy_bits())
