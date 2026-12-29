# values of the program under review for each order separately
import sys, os
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'/tmp/refK_round5/section11/checks')
import numpy as np, check_random_surfaces as C
seed=int(sys.argv[1]); AMP=float(sys.argv[2]); last=None
for p in map(int,sys.argv[3:]):
    r=C.run((seed,p,AMP)); print(p, {k:(round(float(r[k]),6) if k not in ('kind',) else r[k]) for k in ('kind','mx','exc','neg','zb','flux','b2','nz','t')}, 'change', None if last is None else float(np.abs(r['tr']-last).max()/r['tr'].max()), flush=True); last=r['tr']
