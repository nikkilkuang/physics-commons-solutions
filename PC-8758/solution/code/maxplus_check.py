#!/usr/bin/env python3
"""checks on small lattices that the pure growth models are zero-temperature directed polymers: t(x,h) = half-sweep at which site x reaches height h obeys the max-plus recursion
   t(x,h+1) = max[ t(x,h) + 2, max_{y nn x} t(y, h+1-m) + 1 ] + 2 g(x,h+1),  g = number of failed attempts (independent geometric variables),   RSOS |dh|<=m (m>=1)
   t(x,h+2) = max_{y nn x} t(y,h+1) + 1 + 2 g(x,h+2)                                                                                             single step (m=0)
 half-sweeps: even sites are updated at even half-sweeps, odd sites at odd ones. The simulation and the recursion use the same random bits; the g are taken from the bits by counting failed attempts after the site has become free.
 usage: maxplus_check.py"""
import itertools,random
def run(D,L,m,p,T,seed):
    rng=random.Random(seed); S=list(itertools.product(range(L),repeat=D)); nb={s:[tuple((s[i]+(d if i==j else 0))%L for i in range(D)) for j in range(D) for d in (1,-1)] for s in S}; par={s:sum(s)%2 for s in S}
    bits={}; h={s:(par[s] if m==0 else 0) for s in S}; t={(s,h[s]):-2 if par[s]==0 else -1 for s in S}
    if m==0:
        for s in S: t[(s,h[s])]=-10
    for k in range(T):                               # simulation
        new=[]
        for s in S:
            if par[s]!=k%2: continue
            b=rng.random()<p; bits[(s,k)]=b
            if b and all((h[y]>=h[s]+1-m) if m else (h[y]==h[s]+1) for y in nb[s]): new.append(s)
        for s in new: h[s]+=1 if m else 2; t[(s,h[s])]=k
    G=[]; bad=0; n=0                                # recursion with the same bits
    st=1 if m else 2; u={s:{(par[s] if m==0 else 0):t[(s,par[s] if m==0 else 0)]} for s in S}; order=sorted(((v,s,hh) for (s,hh),v in t.items() if v>=0))
    for v,s,hh in order:
        if m: free=max([u[s][hh-1]+2]+[u[y].get(hh-m,-10**9)+1 if hh-m>0 else -10**9 for y in nb[s]])
        else: free=max([u[y][hh-1]+1 if (hh-1)>1 or par[s]==1 or True else 0 for y in nb[s]])
        k=max(free,par[s]); k+=(k-par[s])%2; g=0
        while not bits.get((s,k),True): k+=2; g+=1
        u[s][hh]=k; n+=1; bad+=(k!=v); G.append(g)
    return n,bad,sum(G)/len(G),h
for D,L,m in ((1,12,1),(1,12,2),(2,8,1),(2,8,3),(2,8,0),(3,6,1),(3,6,0),(4,4,1)):
    for p in (.25,.5,.75):
        n,bad,g,h=run(D,L,m,p,160,seed=D*100+L+m*7+int(p*8)); print(f'd={D} L={L} m={m} p={p}: {n} growth events, {bad} differ from the recursion; mean g={g:.3f} (geometric {(1-p)/p:.3f})')
