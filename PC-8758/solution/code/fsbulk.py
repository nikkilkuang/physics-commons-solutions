#!/usr/bin/env python3
"""Finite-size effect at fixed wave vector: ratio S(k; 2L, 2n)/S(k; L, n) = 2^d P_{2n}(2L)/P_n(L). It equals 1 when both sizes are in the bulk regime. usage: fsbulk.py D m1,m2 'L-2L,...' [pattern suffix]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from ana import load,mean_err,orbit
D=int(sys.argv[1]); suf=sys.argv[4] if len(sys.argv)>4 else '*'
for m in sys.argv[2].split(','):
    for p in sys.argv[3].split(','):
        a,b=[int(x) for x in p.split('-')]; R={}
        for L in (a,b):
            l,c,B,W,i=load(f'./data/d{D}/d{D}m{m}_L{L}_{suf}.bin')
            if len(B): mu,e=mean_err(B,W); R[L]={orbit(k):(mu[q],e[q]/mu[q]) for q,k in enumerate(c) if k.startswith('P')}
        if a not in R or b not in R: continue
        s=[]; f=b/a
        for o in sorted(R[a],key=lambda o:sum(v*v for v in o)):
            q=tuple(int(round(v*f)) for v in o)
            if q in R[b] and all(abs(v*f-w)<1e-9 for v,w in zip(o,q)): r=f**D*R[b][q][0]/R[a][o][0]; s.append(f"{''.join(map(str,o)).rstrip('0')}: {r:.4f}({r*np.hypot(R[b][q][1],R[a][o][1]):.4f})")
        print(f'd={D} m={m} {a}->{b}  '+'  '.join(s))
