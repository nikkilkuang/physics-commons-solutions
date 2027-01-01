#!/usr/bin/env python3
"""alpha with a slow isotropic term of FREE amplitude per model (no prior) next to k^2, k^4 (.05) and k^(2-2alpha) (.1), with the two higher cubic terms q, h (.3). Also the amplitudes and, for a given reference value of alpha, chi2 of the fit with alpha fixed.
 usage: flex.py D models Lmin kmax alpha_ref [exponents] [Lmax]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); ref=float(sys.argv[5]); E=[float(v) for v in (sys.argv[6] if len(sys.argv)>6 else '0.5,0.63,0.8,1.0,1.1,1.25').split(',')]; LX=int(sys.argv[7]) if len(sys.argv)>7 else 10**9
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256,384,512]); F=Fit(X,X.select(kmax=km,Lmin=Lm,Lmax=LX)); B=['cw','c4~.3','q~.3','h~.3']; SD=(.0025,.005,.0075,.01,.015,.02,.03,.04,.05,.07,.1,.14)
def fixed(T,al,sd):
    yw=F.yw; F.yw=F.yw-F.Q@(2*al*np.log(F.L/16)); Aw,nm,pr=F.assemble(T,2-2*al); pr=pr.copy(); pr[0]=1e-6; p,c,c2,_=F.solve(Aw,Aw.T@Aw,Aw.T@F.yw,float(F.yw@F.yw),pr,sd); F.yw=yw; return c2,dict(zip(nm,p))
print(f'd={D}, models {F.ms}, L={sorted({int(l) for l in F.L})}, k <= {km}, {len(F.y)} points'); print(f'| slow term | alpha | chi^2/ndf | amplitudes, m = '+'; '.join(F.ms)+f' | chi^2 with alpha = {ref} fixed | amplitudes then |\n|---|---|---|---|---|---|')
T0=['i2','i4~.05','iw~.1']+B; sd0=F.run(T0,sds=SD)['sd']
for q in [None]+E:
    T=T0+([f'i{q}'] if q else []); o=F.run(T,sds=(sd0,)); d={n:(v,e) for n,v,e in zip(o['nm'],o['p'],o['e'])}; c2,p=fixed(T,ref,sd0); g=lambda s: '; '.join(s(m) for m in F.ms) if q else '-'
    print(f"| {'none' if q is None else f'k^{q}'} | {o['alpha']:.4f}({o['err']:.4f}) | {o['c2']:.0f}/{o['nd']} | "+g(lambda m: '%+.3f(%.3f)'%d[f'i{q}[{m}]'])+f" | {c2:.0f} | "+g(lambda m:'%+.3f'%p[f'i{q}[{m}]'])+' |',flush=True)
