import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
setdps(110)
s=acb('10.3');t=acb('-0.6')
print(complex(q(1,4).hypgeom_2f1(-s,-t,1-s-t,regularized=True)),complex(reg2f1(-s,-t,1-s-t)))
for k in (4,5,6,10,20,40,100):
    s=newton(NA,acb(k)-t,t); print(k,s is not None and complex(s))
