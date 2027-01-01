#!/usr/bin/env python3
"""numbers of the final statement for one dimension -> solution/tables/headline_d{D}.json (version of 13:45 UTC, after the third review):
 protocol: error (a); kw_free: (a) with a free k^(2-2alpha) amplitude; k1_03: error (b), additional k^1 term, prior width .3 per model; k1_01: the same with width .1; k1_free: the same without prior; k05_03: k^0.5, width .3; k14_03: k^1.4 (.3) in place of k^(2-2alpha);
 ..._qh: with two higher cubic terms, K4^2 k^(2w) and K6 k^4 (prior .3 each); k1_03_k06, k1_03_k10, protocol_k06, protocol_k10: windows; onepower: one isotropic power k^q with free q; k2only, kwonly
 usage: headline.py D models Lmin [kmax]"""
import sys,json,os,numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); m1=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]) if len(sys.argv)>4 else .8; SZ=[8,12,16,24,32,48,64,96,128,192,256]; PUB={4:(.2537,.0008),5:(.232,.007),6:(.197,.008),2:(.3869,.0004),3:(.3135,.0015)}[D]; b=1/D; PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07)
X=Data(D,m1,SZ); r=dict(D=D,models=m1,kmax=km,bound=b,published=PUB,date=os.popen('date -u +%Y-%m-%dT%H:%M:%SZ').read().strip())
def fit(k): R=X.select(kmax=k,Lmin=Lm); return Fit(X,R),R
F,R=fit(km); r['L']={m:sorted({int(q[0][1]) for q in R if q[0][0]==m}) for m in F.ms}; r['rows']=len(R)
def put(k,o,**kw):
    a,e=float(o['alpha']),float(o['err']); r[k]=dict(alpha=round(a,5),err=round(e,5),dev=round((a-b)/e,2),upper95=round(a+1.645*e,4),lower95=round(a-1.645*e,4),pub_dev=round((PUB[0]-a)/np.hypot(e,PUB[1]),2),chi2=round(float(o['c2']),1),ndf=o['nd'],sd=o['sd'],**kw); print(k,r[k],flush=True)
o=F.run(PT,sds=SD,nb=300); put('protocol',o,stat=round(float(o['stat']),5),w=round(float(o['w']),4))
put('kw_free',F.run(PT[:-1]+['iw'],sds=SD)); put('k1_03',F.run(PT+['i1~.3'],sds=SD)); put('k1_01',F.run(PT+['i1~.1'],sds=SD)); put('k1_free',F.run(PT+['i1'],sds=SD)); put('k05_03',F.run(PT+['i0.5~.3'],sds=SD)); put('k14_03',F.run(PT[:-1]+['i1.4~.3'],sds=SD))
for k in (.6,1.0): G,_=fit(k); n=f'_k{int(10*k):02d}'; put('protocol'+n,G.run(PT,sds=SD)); put('k1_03'+n,G.run(PT+['i1~.3'],sds=SD))
QH=['q~.3','h~.3']; S2=(.0025,.005,.0075)+SD[1:]; put('protocol_qh',F.run(PT+QH,sds=S2)); put('kw_free_qh',F.run(PT[:-1]+['iw']+QH,sds=S2)); put('k1_03_qh',F.run(PT+['i1~.3']+QH,sds=S2)); put('k05_03_qh',F.run(PT+['i0.5~.3']+QH,sds=S2)); put('kwonly_qh',F.run(['iw','cw','c4~.3']+QH,sds=S2)); put('k2only_qh',F.run(['i2','cw','c4~.3']+QH,sds=S2))
C4=['cw','c4~.3']; put('k2only',F.run(['i2']+C4,sds=SD)); put('kwonly',F.run(['iw']+C4,sds=SD))
f=lambda q: (lambda o: o['c2']+0*q)(F.run([f'i{q:.4f}']+C4,sds=(F.sd0,))); F.sd0=o['sd']; qs=np.arange(.4,3.01,.2); v=[f(q) for q in qs]; i=int(np.argmin(v)); m=minimize_scalar(f,bounds=(max(.2,qs[i]-.2),qs[i]+.2),method='bounded'); q0=m.x; h=.05; cur=(f(q0+h)-2*f(q0)+f(q0-h))/h**2; eq=np.sqrt(2/cur); o0=F.run([f'i{q0:.4f}']+C4,sds=SD); op=F.run([f'i{q0+h:.4f}']+C4,sds=(o0['sd'],)); om=F.run([f'i{q0-h:.4f}']+C4,sds=(o0['sd'],)); s=(op['alpha']-om['alpha'])/(2*h); o0['err']=float(np.hypot(o0['err'],s*eq)); put('onepower',o0,q=round(float(q0),3),eq=round(float(eq),3))
json.dump(r,open(f'./data/an/evonly/h_{'_'.join(m1)}_d{D}_L{Lm}.json','w'),indent=1)
