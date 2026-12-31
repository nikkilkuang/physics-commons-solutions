from d1_ode import *
import time
F=field({})
t=time.time()
for a in AR:
    yu,e1=arc((F,a,'u')); ys,e2=arc((F,a,'s'))
    gi=g[line[a]]; xs=XS[a]; yc=gi[0]+gi[1]*xs+gi[2]*xs*xs
    print(a, "%.3e %.3e  err %.1e %.1e"%(yu-yc,ys-yc,e1,e2))
print(time.time()-t)
