#!/usr/bin/env python3
"""compare growth from a flat surface at L=64, d=5 (m=0) for two lattice splits (lanes): w2, w3, w4, mean height at equal times and mode powers averaged over |n|^2 shells. files data/splittest/d5m0_L64_s*_seed.bin"""
import sys,glob,numpy as np,re
sys.path.insert(0,'./src'); from rd import read
G={}
for f in sorted(glob.glob('./data/splittest/d5m0_L64_s*_*.bin')):
    s,sd=re.search(r'_s(\d+)_(\d+)\.bin',f).groups(); d,c,a=read(f); G.setdefault(s,[]).append(a.mean(1)); C=c
ks=sorted(G); A={k:np.array(v) for k,v in G.items()}; print({k:v.shape for k,v in A.items()},C[:8])
print('quantity at time t: difference split1 - split2 in % (mean over seeds), in errors')
for t in range(A[ks[0]].shape[1]):
    o=[]
    for j in range(1,5): x,y=[A[k][:,t,j] for k in ks]; e=np.sqrt(x.var(ddof=1)/len(x)+y.var(ddof=1)/len(y)); o.append(f'{C[j]}: {100*(x.mean()-y.mean())/y.mean():+.4f} ({(x.mean()-y.mean())/e:+.1f})')
    print(f"{A[ks[0]][0,t,0]:.0f} | "+' | '.join(o))
P=[j for j,x in enumerate(C) if x[0]=='P']; n2=np.array([sum(int(v)**2 for v in C[j][1:].split('.')) for j in P]); from math import factorial
def mult(o):
    from collections import Counter
    v=[int(x) for x in o[1:].split('.')]; p=factorial(len(v)); 
    for q in Counter(v).values(): p//=factorial(q)
    return p*2**sum(1 for x in v if x)
mu=np.array([mult(C[j]) for j in P],float); sh=[(1,4),(5,9),(10,16),(17,25),(26,36),(37,49),(50,64)]
print('shell | multiplicity | ln P(split 1)/P(split 2) at the times, in errors (scatter between seeds)')
for a,b in sh:
    m=(n2>=a)&(n2<=b); r=[]
    for t in range(A[ks[0]].shape[1]): x,y=[(A[k][:,t][:,P][:,m]*mu[m]).sum(1) for k in ks]; d=np.log(x.mean()/y.mean()); e=np.sqrt(x.var(ddof=1)/len(x)/x.mean()**2+y.var(ddof=1)/len(y)/y.mean()**2); r.append(f'{d:+.4f} ({d/e:+.1f})')
    print(f'{a}-{b} | {mu[m].sum():.0f} | '+' '.join(r))
