#!/usr/bin/env python3
"""how much of a slow term b k^0.5 that is common to both models do the fits remove by themselves? The term is added to the data (b = 0.1), w and the width of d_n are kept at the values of the fit of the real data, and the shift of alpha is divided by b (finding 4 of Referee A in the full review, own check).
 form (a): the whole shift remains. form (b2): the free slow amplitudes take up a part of it, as far as the data (not the prior) determine them.
 usage: slowshare.py > solution/tables/slowshare.txt ; also writes solution/tables/headline_sh.json"""
import sys,json,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
SZ=[8,12,16,24,32,48,64,96,128,192,256]; SD=(.005,.0075,.01,.015,.02,.03,.04,.05,.07,.1,.14); C=['i2','i4~.05','iw~.1','cw','c4~.3']; J={}
print('| d | shift of alpha in form (a) | shift of alpha in form (b2) | part of the slow term that form (b2) removes |\n|---|---|---|---|')
for D,L0 in ((2,32),(3,24),(4,24),(5,16),(6,12)):
    q={2:.77,3:.63}.get(D,.5); X=Data(D,['1','0'],SZ); F=Fit(X,X.select(kmax=.8,Lmin=L0)); y0=F.y.copy(); o={}
    for n,t in (('a',C),('b2',C+[f'i{q}~.3'])):
        r=F.run(t,sds=SD); F.y=y0+.1*F.k**q; F.yw=F.Q@F.y; s=F.run(t,w=float(r['w']),sds=(float(r['sd']),)); F.y=y0; F.yw=F.Q@F.y; r0=F.run(t,w=float(r['w']),sds=(float(r['sd']),)); o[n]=(s['alpha']-r0['alpha'])/.1
    J[f'd{D}']=dict(a=float(o['a']),b2=float(o['b2']),part=float(100*(1-o['b2']/o['a']))); print(f"| {D} | {o['a']:+.3f} b | {o['b2']:+.3f} b | {100*(1-o['b2']/o['a']):.0f} % |",flush=True)
json.dump(J,open('./solution/tables/headline_sh.json','w'),indent=1)
