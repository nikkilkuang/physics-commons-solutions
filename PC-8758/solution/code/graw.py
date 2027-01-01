#!/usr/bin/env python3
"""G_n(L) = ln tau_n + (1/2) ln P_n - 2 ln(L/16) of one model, per orbit and size, relative to the largest size; no exponent enters. usage: graw.py D model [x] """
import sys,numpy as np
sys.path.insert(0,'./src'); import dynlib
D=int(sys.argv[1]); m=sys.argv[2]; x=float(sys.argv[3]) if len(sys.argv)>3 else .5; S={L:r for L in (8,12,16,24,32,48,64,96,128,192) for r in [dynlib.reduce(D,m,L,xs=(x,))] if r is not None}; Ls=sorted(S)
orb=sorted({o for r in S.values() for o in r['orb']},key=lambda o:(sum(v*v for v in o),o)); print(f'd={D} m={m} C={x}: G_n(L)      '+' '.join(f'L={L:<13d}' for L in Ls))
for o in orb:
    n2=sum(v*v for v in o); t=[]
    for L in Ls:
        r=S[L]
        if o not in r['orb']: t.append(' '*15); continue
        i=r['orb'].index(o); v=.5*r['y'][i,0]+r['y'][i,1]-2*np.log(L/16); d=.5*r['dy'][:,i,0]+r['dy'][:,i,1]; t.append(f'{v:+.4f}({np.sqrt((d**2).mean()):.4f})')
    print(f"  {''.join(map(str,o)):6s} n2={n2:<3d} K4={sum(v**4 for v in o)/n2**2-3/(D+2):+.2f}            "+' '.join(t))
