import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, suite, cmp2, glob, os
from synth import FAMILIES
P=((0.5e-5,1e-5,2e-5),(1e-4,))
T='D1v3-w+D1v3-w-s1001+D1v3-w-s1002'
LR,cls=cmp2.load(T);t={k:cmp2.lse(LR[k],np.zeros(8),.5) for k in ['bkg']+FAMILIES}
S={'teacher':t}
LR1,_=cmp2.load('D1v3-w');S['one big net']={k:cmp2.lse(LR1[k],np.zeros(8),.5) for k in ['bkg']+FAMILIES}
for d in sorted(glob.glob('/workspace/runs/S10k-*/score.npz')):
    Z=np.load(d);S[d.split('/')[-2]]={k:Z[k].astype(np.float64) for k in ['bkg']+FAMILIES}
R={}
for n,s in S.items():
    for p in P:
        suite.FPRS=p;R[n,p]=suite.metrics(s)
for n in S: print(f'{n:12s}',' '.join(f"[{p[-1]:.0e}] J_all {R[n,p]['J']:.3f} vs teacher {R[n,p]['J']-R['teacher',p]['J']:+.3f}±{(R[n,p]['J_boot']-R['teacher',p]['J_boot']).std():.3f}" for p in P))
