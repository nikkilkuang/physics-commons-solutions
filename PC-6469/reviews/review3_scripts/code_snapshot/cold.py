"""thermodynamics on the cold-ring lines (fixed Omega1), attached to the kappa=1.5 line"""
import sys; from phi_net import *
base=['L15','C15','M15','L13','L11']; tags=base+sys.argv[1:]
Q=paths(tags,kmax=3e-3,xmax=2.); D,loops=net(Q,'L15',seed(Q['L15']))
for t in sys.argv[1:]:
    if t in D: print(t); show([r for r in rows(Q[t],D[t])])
    else: print(t,'not attached')
for l in loops:
    if l[0] in sys.argv[1:]: print('loop',l[0],l[1],l[2:5],'defect %.1e rel %.1e'%l[5:])
