#!/usr/bin/env python3
"""forms of the isotropic correction with and without the two higher cubic terms q = K4^2 k^(2w) and h = K6 k^4 (prior .3 each, listed as a variation in the protocol of 08:59). usage: qhforms.py D models Lmin kmax"""
import sys,numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); SD=(.0025,.005,.0075,.01,.015,.02,.03,.04,.05,.07,.1,.14)
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); C=['cw','c4~.3']; QH=['q~.3','h~.3']
FO=[('protocol',['i2','i4~.05','iw~.1']),('k^w amplitude free',['i2','i4~.05','iw']),('protocol + k^1 (.3)',['i2','i4~.05','iw~.1','i1~.3']),('protocol + k^0.5 (.3)',['i2','i4~.05','iw~.1','i0.5~.3']),('k^2 only',['i2']),('k^w only',['iw']),('k^1.07 only',['i1.07'])]
print(f'd={D}, L >= {Lm}, k <= {km}, {len(F.y)} points'); print('| isotropic terms | cubic terms as in the protocol: alpha | chi^2/ndf, width of d_n | with K4^2 k^(2w) and K6 k^4: alpha | chi^2/ndf, width of d_n |'); print('|---|---|---|---|---|')
for n,T in FO:
    c=[]
    for ex in ([],QH): o=F.run(T+C+ex,sds=SD); c.append(f"{o['alpha']:.4f}({o['err']:.4f}) | {o['c2']:.0f}/{o['nd']}, {o['sd']}")
    print(f'| {n} | '+' | '.join(c)+' |',flush=True)
c=[]
for ex in ([],QH):
    sd=F.run(['i2','iw~.1']+C+ex,sds=SD)['sd']; f=lambda q: F.run([f'i{q:.4f}']+C+ex,sds=(sd,))['c2']; m=minimize_scalar(f,bounds=(.6,2.6),method='bounded'); h=.05; eq=np.sqrt(2/((f(m.x+h)-2*f(m.x)+f(m.x-h))/h**2)); o=F.run([f'i{m.x:.4f}']+C+ex,sds=SD); s=(F.run([f'i{m.x+h:.4f}']+C+ex,sds=(o['sd'],))['alpha']-F.run([f'i{m.x-h:.4f}']+C+ex,sds=(o['sd'],))['alpha'])/(2*h); c.append(f"{o['alpha']:.4f}({np.hypot(o['err'],s*eq):.4f}), q = {m.x:.2f}({eq:.2f}) | {o['c2']:.0f}/{o['nd']}, {o['sd']}")
print('| one power k^q | '+' | '.join(c)+' |')
