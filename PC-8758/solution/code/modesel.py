#!/usr/bin/env python3
"""d=4: dependence of alpha on the modes used (|n|^2 <= n2max; 0: every mode in the window that was measured at two sizes, the selection fixed in advance) and on the weight n0 of the class averages in the correlation matrix (see src/covtest.py). Main choice: 66, 150. Writes solution/tables/headline_ms.json. usage: modesel.py [D models Lmin kmax n2list]"""
import sys,json,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]) if len(sys.argv)>1 else 4; ms=(sys.argv[2] if len(sys.argv)>2 else '1,0').split(','); Lm=int(sys.argv[3]) if len(sys.argv)>3 else 24; km=float(sys.argv[4]) if len(sys.argv)>4 else .8; NL=[int(x) for x in (sys.argv[5] if len(sys.argv)>5 else '36,66,0').split(',')]
a=['i2','i4~.05','cw','c4~.3','iw~.1']; FO={'a':a,'b2':a+['i0.5~.3'],'aqh':a+['q~.3','h~.3'],'b2qh':a+['i0.5~.3','q~.3','h~.3']}; J={}; SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14); S2=(.0025,.005,.0075)+SD[1:] # grids of the width of d_n as in src/headline.py
print('| modes | n0 | number of modes, at most | (a) | chi^2/ndf | (b2) | chi^2/ndf | (a) with two higher cubic terms | chi^2/ndf | (b2) with the same | chi^2/ndf |'); print('|'+'---|'*11)
for n0 in (150.,1000.):
    X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256],n0=n0)
    for n2 in NL:
        F=Fit(X,X.select(kmax=km,Lmin=Lm,n2max=n2+.5 if n2 else 1e9)); c=[]
        for k,T in FO.items(): o=F.run(T,sds=S2 if k.endswith('qh') else SD); c.append(f"{o['alpha']:.4f}({o['err']*1e4:.0f}) | {o['c2']:.0f}/{o['nd']}"); J[f"{f'n{n2}' if n2 else 'all'}w{n0:.0f}.{k}"]=dict(alpha=float(o['alpha']),err=float(o['err']),c2=float(o['c2']),nd=int(o['nd']),dev=float((o['alpha']-1/D)/o['err']))
        print((f"| |n|^2 <= {n2} | " if n2 else '| all | ').replace('| |n|','| \\|n\\|')+f"{n0:.0f} | {F.no} | "+' | '.join(c)+' |',flush=True)
json.dump(J,open('./solution/tables/headline_ms.json','w'),indent=1)
