#!/usr/bin/env python3
"""isotropic amplitudes of all models in one joint fit with a single isotropic power (k^2, k^1.4, k^1): which models have the smallest correction? The mode term d_n is scaled with the cubic amplitude of each model (gls.Fit.coupling).
 usage: isoamp.py D models Lmin kmax [L-list]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); SZ=[int(v) for v in sys.argv[5].split(',')]; SD=(.005,.01,.015,.02,.03,.05,.07,.1,.14)
X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); F.coupling(sds=SD); wr=lambda a,n=7: ('\n'+' '*8).join(' '.join(a[i:i+n]) for i in range(0,len(a),n))
print(f'd={D}, {len(F.ms)} models, L >= {Lm}, k <= {km}, {len(R)} points')
for t in ('i2','i1.4','i1'):
    o=F.run([t,'i4~.05','cw','c4~.3'],sds=SD); d=dict(zip(o['nm'],zip(o['p'],o['e']))); a=np.array([d[f'{t}[{m}]'][0] for m in F.ms])
    print(f"k^{t[1:]}: alpha = {o['alpha']:.4f}({o['err']:.4f}), chi2/ndf = {o['c2']:.0f}/{o['nd']}, mean amplitude {a.mean():+.3f}, standard deviation {a.std(ddof=1):.3f}")
    print('  iso:  '+wr([f"{m}:{d[f'{t}[{m}]'][0]:+.3f}({d[f'{t}[{m}]'][1]:.3f})" for m in F.ms])); print('  cubic:'+' '+wr([f"{m}:{d[f'cw[{m}]'][0]:+.3f}({d[f'cw[{m}]'][1]:.3f})" for m in F.ms]))
