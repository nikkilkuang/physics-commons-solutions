#!/usr/bin/env python3
"""cubic amplitudes cw_m (coefficient of K4 k^(2-2a)) of several models from one joint protocol fit with common s_n; ratio R = cw_m/cw_base and the change of a slow term k^ws expected if all models lie on one trajectory: b0 (R^(ws/w) - 1).
 usage: cubamp.py D models kmax Lmin ws b0"""
import sys,numpy as np; sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); km=float(sys.argv[3]); Lm=int(sys.argv[4]); ws=float(sys.argv[5]); b0=float(sys.argv[6])
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); o=F.run(['i2','i4~1','cw','c4~.3','iw~.1','q~.3','h~.3'],sds=(.0025,.005,.01,.02,.03,.05,.07))
print(f'd={D} k<={km} L>={Lm}: alpha {o["alpha"]:.4f}({o["err"]:.4f}) chi2 {o["c2"]:.0f}/{o["nd"]} sd {o["sd"]}  keys {[k for k in o if k not in ("alpha","err","c2","nd","sd")][:20]}')
from gls import coef
P={n:(v,e) for n,v,e in zip(o['nm'],o['p'],o['e'])}; w=o['w']; c={m:next((P[k] for k in P if k.startswith('cw') and k[2:].strip('_:') in (m,'m'+m)),None) for m in ms}
if any(v is None for v in c.values()): print(coef(o)); sys.exit()
print(' '.join(f'cw[{m}]={c[m][0]:+.4f}({c[m][1]:.4f})' for m in ms))
for m in ms:
    b=ms[0] if m[0]=='0' else [x for x in ms if x[0]=='1'][0] if m[0]=='1' and any(x[0]=='1' for x in ms) else ms[0]
    if m!=b: r=c[m][0]/c[b][0]; print(f'  {m}/{b}: R = {r:.2f}, length ratio R^(1/w) = {abs(r)**(1/w):.2f}, expected change of the slow term {b0*(abs(r)**(ws/w)-1):+.3f}')
