"""Selection on suite v7 exactly as declared in plan.md section 8 (v7, same rule as v6): 8 candidates (3-seed ensembles), J_LOGO at 1e-5; within 1 sigma (paired) of the best -> the simpler one."""
import sys,json;sys.path.insert(0,'/workspace/code')
import numpy as np,cmp2
P=((0.5e-5,1e-5,2e-5),(1e-4,));L={k:cmp2.load('+'.join(f'{k}1v7-w-s{s}' for s in (1000,1001,1002))) for k in 'CD'}
order=[(k,m,a) for k in 'CD' for a,m in ((1,'class'),(1,'group'),(.5,'class'),(.5,'group'))]                     # simplest first
r={o:[cmp2.logo(*L[o[0]],o[2],o[1],fp) for fp in P] for o in order};best=max(order,key=lambda o:r[o][0]['J'])
print('best:',best)
for o in order:
    d=r[o][0]['J']-r[best][0]['J'];s=(r[o][0]['J_boot']-r[best][0]['J_boot']).std();d4=r[o][1]['J']-r[best][1]['J'];s4=(r[o][1]['J_boot']-r[best][1]['J_boot']).std();f=cmp2.full(*L[o[0]],o[2],o[1],P[0])
    print(f"{o[0]} exponent {o[2]} {o[1]}-equal: J_LOGO {r[o][0]['J']:.3f}, minus best {d:+.3f} +- {s:.3f}{'  <- within 1 sigma' if o!=best and -d<=s else ''} | at 1e-4 {r[o][1]['J']:.3f} ({d4:+.3f} +- {s4:.3f}) | J_all {f['J']:.3f} | "+' '.join(f'{k}:{v:.3g}' for k,v in r[o][0]['tpr_1e-5_percent'].items()),flush=True)
sel=next(o for o in order if o==best or r[best][0]['J']-r[o][0]['J']<=(r[o][0]['J_boot']-r[best][0]['J_boot']).std());print('SELECTED by the declared rule:',sel)
