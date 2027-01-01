import sys; sys.path.insert(0,'reviews/scripts2_thm2')
from lib2 import *
import time
for prec in (64,100,160):
    ctx.prec=prec
    for s in (complex(-5,3), complex(5.3,0.2), complex(-40,20), complex(8,30), complex(0.1,0.1)):
        t0=time.time()
        for _ in range(200): x=Uf(s)
        t1=time.time()
        for _ in range(200): y=N2(s,complex(20.3,0.1))
        t2=time.time()
        print(prec,s,"Uf %.1f us"%((t1-t0)/200*1e6),"N2 %.1f us"%((t2-t1)/200*1e6), x.real.rel_accuracy_bits(), y.real.rel_accuracy_bits())
