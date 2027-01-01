"""Ratio S/S*_K for ALL rows of the reviewed tables with my own S*_K, and a brute-force maximisation for a sample."""
import json,numpy as np,time
from sstar_own import *
D='scratch/review5/solution/data/'; A=[]
for n in ('rings','saturns'):
    z=json.load(open(D+'rows_%s.json'%n))['rows']
    for t in z:
        for r in z[t]: A.append((n,t,r))
t0=time.time(); out=[]
for n,t,r in A:
    s,ph,h=sstar(r['delta'],r['J1'],r['J2']); out.append((r['S']/s,ph,r['ratio'],s/r['Sst']-1))
o=np.array(out); print('rows',len(o),'time %.0f'%(time.time()-t0)); print('phases',dict(zip(*np.unique(o[:,1],return_counts=True)))); print('max |S*_own/S*_theirs-1| = %.2e'%np.nanmax(np.abs(o[:,3])),' nan',np.isnan(o[:,0]).sum())
fam=np.array([('sat' if a[0]=='saturns' else 'ds' if a[2]['O2']>0 else 'ss') for a in A])
for f in ('ss','ds','sat'):
    i=np.where(fam==f)[0]; k=i[np.argsort(-o[i,0])][:5]; print(f,len(i),'largest:'); [print('    %-7s (%.4f,%.4f,%.3f) own ratio %.5f theirs %.5f phase %d E %.5g S %.5g J1 %.5g J2 %.4g'%(A[j][1],A[j][2]['kap'],A[j][2]['O1'],A[j][2]['O2'],o[j,0],o[j,2],o[j,1],A[j][2]['delta']+A[j][2]['J1']+A[j][2]['J2'],A[j][2]['S'],A[j][2]['J1'],A[j][2]['J2'])) for j in k]
# brute force on 36 solutions: 6 largest + 6 random of each family
rng=np.random.default_rng(5); w=0
for f in ('ss','ds','sat'):
    i=np.where(fam==f)[0]; k=list(i[np.argsort(-o[i,0])][[0,3,8,20,40,80]])+list(rng.choice(i,6,replace=False))
    for j in k:
        r=A[j][2]; E=r['delta']+r['J1']+r['J2']; b=brute(E,r['J1'],r['J2'],n=24,seed=int(j)); w=max(w,abs(b/r['Sst']-1)); print('  brute %-3s %-7s (%.4f,%.4f,%.3f) E %.5g  S* theirs %.8g  brute %.8g  rel %.1e  ratio %.4f'%(f,A[j][1],r['kap'],r['O1'],r['O2'],E,r['Sst'],b,b/r['Sst']-1,r['S']/b))
print('largest |brute/theirs-1| %.1e'%w)
