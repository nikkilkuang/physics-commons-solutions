#!/usr/bin/env python3
"""ln P_a/P_b averaged over the direction in shells of k (no fit, no alpha): growth models, and polymers at temperature T against T=0 (paired). Shows whether the response settles to a constant at small k.
 usage: respshell.py D a:b [a:b ..] [tp:t10 ..]"""
import sys,numpy as np; sys.path.insert(0,'./src'); from gls import Data
from tpratio import paired
D=int(sys.argv[1]); E=[.09,.12,.17,.24,.33,.42,.52,.65,.8,1.0]; ALL=[16,24,32,48,64,96,128]
def out(name,k,v,e):
    k,v,e=map(np.array,(k,v,e)); s=[]
    for a,b in zip(E[:-1],E[1:]):
        m=(k>=a)&(k<b)
        if m.any(): w=1/e[m]**2; s.append(f'{(v[m]*w).sum()/w.sum():+.4f}({w.sum()**-.5:.4f}) @{(k[m]*w).sum()/w.sum():.2f}')
        else: s.append('-')
    print(f'| {name} | '+' | '.join(s)+' |')
print(f'd={D}\n| response | '+' | '.join(f'k {a}-{b}' for a,b in zip(E[:-1],E[1:]))+' |\n|'+'---|'*len(E))
for p in sys.argv[2:]:
    k=[];v=[];e=[]
    if p[:3]=='tp:':
        for L in [16,24,32,48]+([64] if D==2 else []):
            nm,o=paired(D,L,[p[3:]]); a,b,_=o[p[3:]]
            for i,n in enumerate(nm):
                if n[0]=='P': k.append(2*np.pi*np.sqrt(sum(int(x)**2 for x in n[1:].split('.')))/L); v.append(a[i]); e.append(b[i])
        out('polymer '+p[3:],k,v,e); continue
    a,b=p.split(':'); X=Data(D,[a,b],ALL)
    for L in ALL:
        if (a,L) not in X.sets or (b,L) not in X.sets: continue
        ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}
        for i in set(ia)&set(ib): k.append(2*np.pi*np.sqrt(X.n2[i])/L); v.append(X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]]); e.append(np.hypot(X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]))
    out(f'{a} / {b}',k,v,e)
