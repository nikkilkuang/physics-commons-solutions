#!/usr/bin/env python3
"""alpha when the exponent w = 2 - 2 alpha of the fast terms is tied to alpha inside the likelihood (in all other fits w is fixed at the self-consistent value).
 For fixed w the fit gives alpha^, e and the restricted likelihood REML; the marginal posterior is ln p(alpha) = -1/2 [REML + ((alpha - alpha^)/e)^2 + 2 ln e] at w = 2 - 2 alpha, summed over the grid of the width of d_n (flat prior in alpha and in ln width).
 usage: tiedw.py D models Lmin kmax [slow exponents of further rows, e.g. 0.35: only these rows are calculated] -> data/an/tiedw_D.txt (markdown line per form), data/an/tiedw_D.json"""
import sys,json,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.0075,.01,.015,.02,.03,.04,.05,.07,.1,.14)
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); out={}
for nm,T in ([(f'(b2) with k^{q}',PT+[f'i{q}~.3']) for q in sys.argv[5:]] or (('(a)',PT),('(b)',PT+['i1~.3']),('(b2)',PT+['i0.5~.3']))):
    o=F.run(T,sds=SD); c,e=o['alpha'],o['err']; g=np.linspace(c-4.5*e,c+4.5*e,37); l=np.full((len(g),len(SD)),-np.inf)
    for i,a in enumerate(g):
        if not .02<a<.6: continue
        for j,s in enumerate(SD): r=F.run(T,w=2-2*a,sds=(s,)); l[i,j]=-.5*(r['reml']+((a-r['alpha'])/r['err'])**2+2*np.log(r['err']))
    p=np.exp(l-l.max()).sum(1); p/=p.sum(); m=p@g; s=np.sqrt(p@(g-m)**2); q=np.interp(.95,np.cumsum(p)-p/2,g); out[nm]=dict(alpha=float(c),err=float(e),tied=float(m),etied=float(s),upper95=float(q)); print(f"| {D} | {nm} | {c:.4f}({1e4*e:.0f}) | {m:.4f}({1e4*s:.0f}) | {q:.3f} |",flush=True)
json.dump(out,open(f'./data/an/tiedw_{D}.json','w')) if len(sys.argv)<6 else json.dump({q:out[f'(b2) with k^{q}'] for q in sys.argv[5:]},open(f'./solution/tables/headline_tq{D}.json','w'),indent=1)
