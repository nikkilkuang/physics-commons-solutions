"""Scan of the power-mean exponent on J_LOGO: per network and per family ensemble; paired to alpha=1."""
import sys,os;sys.path.insert(0,'/workspace/code')
import numpy as np, suite, cmp2
S=[s.split('=') for s in sys.argv[1:]]
AL=(0.1,0.25,0.35,0.5,0.7,1.0,1.5,3.0)
P=((0.5e-5,1e-5,2e-5),(1e-4,))
for n,s in S:
    LR,cls=cmp2.load(s)
    ref={p:cmp2.logo(LR,cls,1.0,'class',p) for p in P}
    print(n,'a=1:',' '.join(f"{ref[p]['J']:.3f}" for p in P),'|',end=' ')
    for a in AL:
        o={p:cmp2.logo(LR,cls,a,'class',p) for p in P}
        print(f"a={a}: "+' '.join(f"{o[p]['J']-ref[p]['J']:+.3f}±{(o[p]['J_boot']-ref[p]['J_boot']).std():.3f}" for p in P),end=' | ')
    print(flush=True)
