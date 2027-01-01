#!/usr/bin/env python3
"""evaporating models alone: alpha for form (a), form (b2) and for forms with free amplitudes of the fast terms. usage: evalone.py D models Lmin kmax"""
import sys; sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); SD=(.0025,.005,.01,.015,.02,.03,.05,.07,.1); QH=['q~.3','h~.3']
for n,T in (('(a)',['i2','i4~.05','cw','c4~.3','iw~.1']),('(b2)',['i2','i4~.05','cw','c4~.3','iw~.1','i0.5~.3']),('fast free',['i2','i4','cw','c4~.3','iw']+QH),('fast free + k^0.5 free',['i2','i4','cw','c4~.3','iw','i0.5']+QH),('fast free, k^3 (1), k^2w (1), k^0.5 (1)',['i2','i4~1','cw','c4~.3','iw','i3~1','i0.5~1']+QH)):
    o=F.run(T,sds=SD); c=' '.join(f'{a}={v:+.2f}({e:.2f})' for a,v,e in zip(o['nm'],o['p'],o['e']) if a.split('[')[0].split('~')[0] in ('i2','iw','i0.5','i4')); print(f"| {D} | {','.join(ms)} | L >= {Lm}, k <= {km} | {n} | {o['alpha']:.4f}({1e4*o['err']:.0f}) | {o['c2']:.0f}/{o['nd']} | {c} |",flush=True)
