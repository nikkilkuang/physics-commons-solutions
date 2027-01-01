#!/usr/bin/env python3
"""raw response to evaporation at d=3: R_P = ln P(ev)/P(pure), R_G = G(ev) - G(pure), G = ln tau + ln P/2, per orbit and size, with errors. usage: evraw.py D ev pure [x]"""
import sys,numpy as np
sys.path.insert(0,'./src'); import dynlib
D=int(sys.argv[1]); ev,pu=sys.argv[2],sys.argv[3]; x=float(sys.argv[4]) if len(sys.argv)>4 else .5
S={}
for m in (ev,pu):
    for L in (12,16,24,32,48,64,96,128):
        r=dynlib.reduce(D,m,L,xs=(x,))
        if r is not None: S[m,L]=r
Ls=sorted({L for m,L in S if (ev,L) in S and (pu,L) in S}); orb=sorted({o for r in S.values() for o in r['orb']},key=lambda o:(sum(v*v for v in o),o))
for nm,cf in (('R_P',(1,0)),('R_G',(.5,1))):
    print(nm+f' ({ev} / {pu}, C={x})      '+' '.join(f'L={L:<13d}' for L in Ls))
    for o in orb:
        n2=sum(v*v for v in o); t=[]
        for L in Ls:
            v=0; e2=0
            for m,s in ((ev,1),(pu,-1)):
                r=S[m,L]; i=r['orb'].index(o); v+=s*(cf[0]*r['y'][i,0]+cf[1]*r['y'][i,1]); d=cf[0]*r['dy'][:,i,0]+cf[1]*r['dy'][:,i,1]; e2+=(d**2).mean()
            t.append(f'{v:+.4f}({e2**.5:.4f})')
        print(f"  {''.join(map(str,o)):6s} n2={n2:<3d} K4={sum(v**4 for v in o)/n2**2-3/(D+2):+.2f} "+' '.join(t))
