#!/usr/bin/env python3
"""alpha when the second isotropic term is k^p with a wide prior (one coefficient per model), next to k^2 and k^4 (prior .05); cubic terms and d_n as in the protocol. usage: slowp.py D models Lmin kmax [L-list] [ref]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); SZ=[int(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 and sys.argv[5] else [8,12,16,24,32,48,64,96,128,192,256]; ref=float(sys.argv[6]) if len(sys.argv)>6 else 1/D
X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); print(f'd={D} models {F.ms} L={sorted({r[0][1] for r in R})} k<={km} rows={len(R)} reference {ref:.4f}')
print('| second isotropic term | '+' | '.join(f'prior width {p}' for p in (.1,.2,.3,1.0))+' | -2lnREML at .1, .3 | chi2 at .3 |'); print('|---|---|---|---|---|---|---|')
for p in (.5,1.0,1.2,1.3,1.4,1.5,1.6,1.8):
    c=[];rm=[]
    for s in (.1,.2,.3,1.0):
        o=F.run(['i2','i4~.05','cw','c4~.3',f'i{p}~{s}']); c.append(f"{o['alpha']:.4f}({o['err']:.4f})"); rm.append((o['reml'],o['c2'],o['nd']))
    print(f'| k^{p} | '+' | '.join(c)+f' | {rm[0][0]:.1f}, {rm[2][0]:.1f} | {rm[2][1]:.0f}/{rm[2][2]} |',flush=True)
