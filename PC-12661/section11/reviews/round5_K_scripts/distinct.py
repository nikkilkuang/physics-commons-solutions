import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,glob,csv; sys.path.insert(0,'/tmp/refK_round5/section11/checks')
import numpy as np, check_random_surfaces as C
from collections import Counter
D='/tmp/refK_round5/section11/checks/check_random_surfaces_%s.csv'
AMP=dict(small=0.,medium=.5,large_000=1.5,large_140=1.5,large_280=1.5)
geo={}; f_same=0; cases=0; amps={}
def modes(A): return [c.cell_contents for c in A.__closure__ if isinstance(c.cell_contents,list)][0]
allg=Counter(); seeds=set(); md={}
for n,a in AMP.items():
    for r in csv.DictReader(open(D%n)):
        s=int(r['seed']); (Nx,Nt,h,k),A,kind,par=C.setup(s,a); cases+=1; g=(tuple(h),tuple(k))
        assert abs(par/float(r['amplitude_or_largest_eigenvalue'])-1)<1e-3 and kind==r['kind'] and len(k)==int(r['handles']) and sum(q[4]=='D' for q in h)==int(r['axis_circles'])
        if s in geo:
            assert geo[s]==g and md[s]==modes(A); f_same+=1
        geo[s]=g; seeds.add(s); amps.setdefault(s,[]).append(par)
        if kind!='rough': md[s]=modes(A)
print('cases',cases,'; seeds',len(seeds),'; cases that repeat surface and f (up to a factor) of an earlier case:',f_same)
u=Counter(geo.values()); print('different geometries (holes and glued slits):',len(u),'; the most frequent one occurs for',u.most_common(1)[0][1],'seeds:',u.most_common(1)[0][0])
print('seeds with 3 amplitudes:',sum(len(v)==3 for v in amps.values()),'; example seed 0:',[round(v,3) for v in amps[0]])
