import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, suite, json
from synth import FAMILIES, GROUPS
rid=sys.argv[1]
Z=np.load(f'/workspace/runs/{rid}/logr.npz');LR={k:Z[k].astype(np.float64) for k in Z.files}
print('single class log r_f as score: TPR(%) at 1e-5 per family')
for i,f in enumerate(FAMILIES):
    r=suite.metrics({k:LR[k][:,i] for k in ['bkg']+FAMILIES},boot=False)
    print(f'{f:3s} J {r["J"]:.3f} ',' '.join(f'{k}:{v:.3g}' for k,v in r['tpr_1e-5_percent'].items()))
print('power means over all classes, LOGO and all')
def pm(l,cols,a):
    l=l[:,cols]
    if a==0: return l.mean(1)
    m=(a*l).max(1,keepdims=True);return (m[:,0]+np.log(np.exp(a*l-m).mean(1)))/a
for a in (0,0.1,0.25,0.5,1,2,5):
    r=suite.metrics({k:pm(LR[k],list(range(7)),a) for k in ['bkg']+FAMILIES},boot=False)
    pb,sf={},{}
    for g,fs in GROUPS.items():
        c=[i for i,f in enumerate(FAMILIES) if f not in fs];b=pm(LR['bkg'],c,a)
        for f in fs: pb[f]=b;sf[f]=pm(LR[f],c,a)
    r2=suite.metrics({'bkg':b,**sf},boot=False,per_family_bkg=pb)
    # group-balanced power mean: average within group first
    gs=[[i for i,f in enumerate(FAMILIES) if f in fs] for fs in GROUPS.values()]
    print(f'alpha {a}: J_all {r["J"]:.3f} J_LOGO {r2["J"]:.3f}',' '.join(f'{k}:{v:.3g}' for k,v in r2['tpr_1e-5_percent'].items()))
