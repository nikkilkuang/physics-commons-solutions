#!/usr/bin/env python3
"""quick look at the main forms for one dimension; writes nothing. usage: quick.py D models Lmin kmax [Lmax]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); LX=int(sys.argv[5]) if len(sys.argv)>5 else 10**6
X=Data(D,ms,[L for L in (8,12,16,24,32,48,64,96,128,192,256) if Lm<=L<=LX]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); a=['i2','i4~.05','cw','c4~.3','iw~.1']; print('sizes',{m:[L for (q,L) in X.sets if q==m] for m in ms})
for nm,T in (('(a)',a),('(a)+q,h',a+['q~.3','h~.3']),('k^w free',a[:4]+['iw']),('(b)',a+['i1~.3']),('(b2)',a+['i0.5~.3']),('(b2)+q,h',a+['i0.5~.3','q~.3','h~.3']),('b free',a+['i0.5']),('iw free, b .3',a[:4]+['iw','i0.5~.3']),('both free',a[:4]+['iw','i0.5']),('common .1',a+['Mi0.5~.1']),('common free',a+['Mi0.5']),('k^w only',['iw','cw','c4~.3']),('k^2 only',['i2','cw','c4~.3'])):
    o=F.run(T); print(f"{nm:14s} alpha {o['alpha']:.4f} +- {o['err']:.4f}  (alpha-1/d)/err {(o['alpha']-1/D)/o['err']:+.1f}  chi2 {o['c2']:.0f}/{o['nd']} sd {o['sd']}  -2lnL {o['reml']:.1f}")
