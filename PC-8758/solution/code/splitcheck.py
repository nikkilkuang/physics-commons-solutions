#!/usr/bin/env python3
"""evaluates splitcheck.sh: differences between two lattice splits at equal times. usage: splitcheck.py D m L A B"""
import sys,glob,numpy as np,re
sys.path.insert(0,'./src'); from rd import read
from math import factorial
from collections import Counter
D,m,L,A,B=sys.argv[1:6]; T={}
for x in (A,B): F=sorted(glob.glob(f"./data/splittest/d{D}m{m}_L{L}_s{x.replace(',','')}_*.bin")); T[x]=np.array([read(f)[2].mean(1) for f in F]); C=read(F[0])[1]
a,b=T[A],T[B]; P=[j for j,x in enumerate(C) if x[0]=='P']; O=[[int(v) for v in C[j][1:].split('.')] for j in P]; n2=np.array([sum(v*v for v in o) for o in O]); mu=[]
for o in O:
    p=factorial(len(o))
    for q in Counter(o).values(): p//=factorial(q)
    mu.append(p*2**sum(1 for v in o if v))
mu=np.array(mu,float); z=[]; out=[]
def cmp(x,y): e=np.sqrt(x.var(ddof=1)/len(x)/x.mean()**2+y.var(ddof=1)/len(y)/y.mean()**2); d=x.mean()/y.mean()-1; return d,d/e
for j in range(1,5):
    r=[cmp(a[:,t,j],b[:,t,j]) for t in range(a.shape[1])]; out.append(f"{C[j]} "+' '.join(f'{100*d:+.3f}%({s:+.1f})' for d,s in r)); z+=[r[0][1],r[-1][1]]
ed=np.quantile(n2,[0,.2,.4,.6,.8,1]).astype(int); ed[0]-=1
for lo,hi in zip(ed[:-1],ed[1:]):
    s=(n2>lo)&(n2<=hi)
    if not s.any(): continue
    r=[cmp((a[:,t][:,P][:,s]*mu[s]).sum(1),(b[:,t][:,P][:,s]*mu[s]).sum(1)) for t in range(a.shape[1])]; out.append(f"|n|^2 {lo+1}-{hi}: "+' '.join(f'{100*d:+.2f}%({q:+.1f})' for d,q in r)); z+=[r[0][1],r[-1][1]]
print(f'd={D} m={m} L={L}: {A} ({len(a)} seeds) against {B} ({len(b)} seeds), times {a[0,:,0].astype(int)}; largest deviation {max(np.abs(z)):.1f} errors'); print('   '+'\n   '.join(out))
