import json,numpy as np,sys,os
d='scratch/review9/solution/data/'
pi=np.pi
def zof(r): return r['xi2']*min(1.,r['S']**(2/3))
R=json.load(open(d+'rows_rings.json'))['rows']; T=json.load(open(d+'rows_saturns.json'))['rows']
for n,Q in (('rings',R),('sat',T)):
    A=[dict(r,t=t) for t in Q for r in Q[t]]; B=[r for r in A if zof(r)<.01]
    print(n,len(A),len(B)); 
    if n=='rings': print('  one spin',sum(r['O2']==0 for r in B),'two',sum(r['O2']>0 for r in B), 'dist',len({(round(np.log(r['kap']),4),round(np.log(r['O1']-1),4),round(r['O2'],4)) for r in B}))
    else: print('  one spin',sum(r['O2']==0 for r in B),'two',sum(r['O2']>0 for r in B), 'dist',len({(round(np.log(r['kap']),4),round(np.log(r['O1']-1),4),round(r['O2'],4)) for r in B}))
    B=sorted(B,key=lambda r:-r['ratio']); print('   top:',[(r['t'],round(r['kap'],4),round(r['O1'],4),r['O2'],round(r['ratio'],4)) for r in B[:26]])
B=[dict(r,t=t) for t in R for r in R[t] if zof(r)<.01]
X=[r for r in B if r['ratio']>.7]
from collections import Counter
print('ratio>.712:',Counter(r['t'] for r in B if r['ratio']>.712)); print('ratio>.7',Counter(r['t'] for r in X))
print('nonX max',sorted([(round(r['ratio'],5),r['t'],round(r['kap'],4),round(r['O1'],4),r['O2']) for r in B if r['t'][0]!='X'])[-6:])
for t in ('X12r','X12s','X10r','X10s','X10t','X07','X10','X12'):
    if t in R: q=[r for r in R[t] if zof(r)<.01]; print(t,len(q),[(round(r['kap'],4),round(r['O1'],5),round(r['ratio'],5)) for r in q][:3],'...',(round(q[-1]['kap'],4),round(q[-1]['O1'],5),round(q[-1]['ratio'],5)) if q else '')
print('O1<1.03:',Counter(r['t'] for r in B if r['O1']<1.02995))
