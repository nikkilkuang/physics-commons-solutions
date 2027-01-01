#!/usr/bin/env python3
"""greedy allocation of machine time for the slow amplitude rho from the skewness (error forecast of src/skewfc2.py): starts from the present data, doubles the set with the best gain per core hour until the budget is spent.
 usage: skewopt.py D pure ev q-list minblock ws w 'set=corehours,...' budget1,budget2,... (sets: model_L; costs = core hours of the PRESENT data of that set)"""
import sys,subprocess,importlib.util,numpy as np
A=sys.argv[1:8]; cost={s.split('=')[0]:float(s.split('=')[1]) for s in sys.argv[8].split(',')}; B=[float(x) for x in sys.argv[9].split(',')]
sys.argv=['skewfc2.py']+A+['S']; sp=importlib.util.spec_from_file_location('fc','./src/skewfc2.py'); fc=importlib.util.module_from_spec(sp); sp.loader.exec_module(fc)
n={k:1. for k in cost}
def spec(n): return ','.join(f"{k.split('_')[0]}:{k.split('_')[1]}:{k.split('_')[0]}:{k.split('_')[1]}:{v**-.5:.4f}" for k,v in n.items() if v!=1)
def e(n): return fc.err(spec(n),0)
spent=0; cur=e(n); print(f'present: error of rho {cur:.4f}')
for b in B:
    while True:
        best=None
        for k in cost:
            c=cost[k]*n[k]
            if spent+c>b: continue
            t=dict(n); t[k]*=2; v=e(t); g=(cur**-2-v**-2 if v>cur else (v**-2-cur**-2))/c
            if v<cur and (best is None or g>best[0]): best=(g,k,v,c)
        if best is None: break
        _,k,cur,c=best; n[k]*=2; spent+=c
    print(f'budget {b:5.1f} core hours, spent {spent:5.1f}: error of rho {cur:.4f};  multiples: '+' '.join(f'{k}x{v:.0f}' for k,v in n.items() if v>1),flush=True)
