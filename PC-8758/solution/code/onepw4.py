#!/usr/bin/env python3
"""single isotropic correction powers with the k^4 term that all other forms have (prior of width .05) in addition (finding 6 of the last check, part 1, own calculation): k^(2 - 2 alpha) and k^1.07. The width of the random mode term d_n is that of form (a), as in onepw.py.
 The fits contain no k^2 term; the k^4 term takes up part of the curvature. Writes solution/tables/headline_o4.json. usage: onepw4.py"""
import sys,json,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
SZ=[8,12,16,24,32,48,64,96,128,192,256]; SD=(.005,.0075,.01,.015,.02,.03,.04,.05,.07,.1,.14); C=['cw','c4~.3']; PT=['i2','i4~.05','cw','c4~.3','iw~.1']; J={}
print('| d | window | form (a); chi^2/ndf | k^(2 - 2 alpha) and k^4; errors above 1/d; chi^2 minus that of (a) | k^1.07 and k^4; errors above 1/d; chi^2 minus that of (a) |\n|'+'---|'*5)
for D,L0,KM in ((4,24,(.8,.6)),(5,16,(1.,.8,.65)),(6,12,(1.,.8))):
    X=Data(D,['1','0'],SZ)
    for km in KM:
        F=Fit(X,X.select(kmax=km,Lmin=L0)); a=F.run(PT,sds=SD); s=(a['sd'],); c=[]
        for nm,T in (('kw',['iw','i4~.05']+C),('k107',['i1.07','i4~.05']+C)):
            o=F.run(T,sds=s); J[f'd{D}k{km*100:.0f}.{nm}']=dict(alpha=float(o['alpha']),err=float(o['err']),dev=float((o['alpha']-1/D)/o['err']),dc=float(o['c2']-a['c2']),i4=[float(p) for p,n in zip(o['p'],o['nm']) if n.startswith('i4')]); c.append(f"{o['alpha']:.4f}({o['err']*1e4:.0f}); {(o['alpha']-1/D)/o['err']:+.1f}; {o['c2']-a['c2']:+.0f}")
        print(f"| {D} | k <= {km:g} | {a['alpha']:.4f}({a['err']*1e4:.0f}); {a['c2']:.0f}/{a['nd']} | "+' | '.join(c)+' |',flush=True)
json.dump(J,open('./solution/tables/headline_o4.json','w'),indent=1)
