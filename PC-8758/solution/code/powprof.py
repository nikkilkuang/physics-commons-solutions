#!/usr/bin/env python3
"""one isotropic correction power k^q alone (cubic terms as in form (a)): alpha and -2 ln L (restricted likelihood) as functions of q, to show whether the data determine a free power (finding 3 of Referee A in the full review, own check)
 usage: powprof.py > solution/tables/powprof.txt"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
SZ=[8,12,16,24,32,48,64,96,128,192,256]; SD=(.005,.0075,.01,.015,.02,.03,.04,.05,.07,.1,.14); Q=(.5,1.,1.5,2.,2.5)
print('| d | '+' | '.join(f'k^{q:g}: alpha; -2 ln L minus its minimum' for q in Q)+' |\n|---|'+'---|'*len(Q))
for D,L0 in ((4,24),(5,16),(6,12)):
    X=Data(D,['1','0'],SZ); F=Fit(X,X.select(kmax=.8,Lmin=L0)); r=[F.run([f'i{q:g}','cw','c4~.3'],sds=SD) for q in Q]; g=np.arange(.4,3.01,.1); m=min(min(F.run([f'i{q:.2f}','cw','c4~.3'],sds=SD)['reml'] for q in g),min(o['reml'] for o in r))
    print(f'| {D} | '+' | '.join(f"{o['alpha']:.4f}({1e4*o['err']:.0f}); {o['reml']-m:.1f}" for o in r)+' |',flush=True)
