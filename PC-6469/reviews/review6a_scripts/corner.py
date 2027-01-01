import json,sys,numpy as np
sys.path.insert(0,'scratch/review6/solution/code')
from limit_table import *
R=json.load(open('scratch/review6/solution/data/rows_rings.json'))['rows']
q=[(t,r) for t in R for r in R[t]]
print('rings with O1=1.05, 1.2<O2<1.3 (run, kappa, O2, ratio, kerr, xi2)')
c=sorted([(round(r['O2'],4),round(r['kap'],4),round(r['ratio'],4),'%.1e'%r['kerr'],'%.1e'%r['xi2'],t) for t,r in q if abs(r['O1']-1.05)<1e-3 and 1.2<r['O2']<1.249])
for x in c: print('  ',x)
for o in (1.2,1.25,1.3):
    c=sorted([(round(r['kap'],4),round(r['ratio'],4)) for t,r in q if abs(r['O1']-1.05)<1e-3 and abs(r['O2']-o)<1e-6 and r['kap']<.3]); print('O1=1.05 O2',o,c[:14])
# J1 condition for the fixed-kappa strings
for t in ('LT117','LT118'):
    for l in open('scratch/review6/solution/data/'+t+'.jsonl'):
        r=json.loads(l); D=2*r['f']+r['kap']*r['Se']/(2*pi)+r['O2']*r['J2e']; u=r['J2e']/D; print(t,round(r['O2'],4),'J1 factor %.3f'%(r['f']*pi*(1+u*u)/((1-u*u)**3*D*D)),end='; ')
print()
# exact count of accepted fits at Omega2=1.2 with the rule of the text
L=line(1.2); G=[r for r in L if r['kerr']<1e-3]
for lab,A in (('all',L),('strict',G)):
    V=[merger(1.2,X,n,p) for X in (A,thin(A)) for n in (4,6,8) for p in (1.5,1.75,2.,None)]
    W=[v for v in V if v[0]>0 and v[3]<1.5e-2]; B=[v for v in V if v[0]<=0]
    print(lab,len(V),'accepted',len(W),'kappa* %.3f..%.3f'%(min(v[0] for v in W),max(v[0] for v in W)),'S/S* %.3f..%.3f'%(min(v[2] for v in W),max(v[2] for v in W)),'rms %.1e..%.1e'%(min(v[3] for v in W),max(v[3] for v in W)),'| kappa*<0:',len(B),('rms %.1e..%.1e'%(min(v[3] for v in B),max(v[3] for v in B)) if B else ''))
