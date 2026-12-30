import numpy as np
from glue import *
import J1 as mod
# Section 11 numbers: J_1 with eta cut at half the hole distance, m=1e-6 and 1e-9 (my chi is a different, C^infty cut-off)
for m in (1e-6,1e-9):
    worst=0
    for name,P in [('n=3',polygon(3)),('n=4',polygon(4)),('n=5',polygon(5)),('n=6',polygon(6)),('tetra',SOL['tetra']),('cube',SOL['cube'])]:
        for s in (0.5,0.8,1.25,2.0):
            cf=Conf(P,m,s)
            half=cf.R*cf.beta*8/2
            if 2*cf.r1>half*0.9: print(name,s,m,'annulus does not fit'); continue
            cf.beta=half/cf.D   # eta supported in rho<=half
            if half/2<2*cf.r1:  # keep eta=1 on annulus: use sharp comparison only on annulus + outer without plateau
                pass
            a,o=mod.J1(cf) if half/2>2*cf.r1 else (mod.J1(cf)[0],0)
            pred=-16*PI*cf.B*cf.Ms*cf.gam/cf.A
            worst=max(worst,abs(float((a+o)/pred-1)))
    print('m=%.0e worst relative deviation %.2e'%(m,worst))
