"""Strict leave-one-group-out: every group is scored by a network that never saw it (runs D1v3-w-x<GROUP>), paired with the multi-class shortcut."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, suite, cmp2
from synth import GROUPS, FAMILIES
def strict(a,fprs):
    pb,sf={},{}
    for g,fs in GROUPS.items():
        LR,cls=cmp2.load('D1v3-w-x'+g);b=cmp2.lse(LR['bkg'],np.zeros(len(cls)),a)
        for f in fs: pb[f]=b;sf[f]=cmp2.lse(LR[f],np.zeros(len(cls)),a)
    suite.FPRS=fprs
    return suite.metrics({'bkg':b,**sf},per_family_bkg=pb)
for a in (0.5,1.0):
    for p in ((0.5e-5,1e-5,2e-5),(1e-4,)):
        s=strict(a,p);m=cmp2.logo(*cmp2.load('D1v3-w'),a,'class',p)
        print(f"alpha {a} fpr {p[len(p)//2]:.0e}: strict {s['J']:.3f}±{s['J_sigma']:.2f} multi-class {m['J']:.3f} diff {s['J']-m['J']:+.3f}±{(s['J_boot']-m['J_boot']).std():.3f}",' '.join(f'{k}:{v:.3g}/{m["tpr_1e-5_percent"][k]:.3g}' for k,v in s['tpr_1e-5_percent'].items()))
