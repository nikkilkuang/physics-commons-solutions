#!/usr/bin/env python3
"""single isotropic powers against form (a) in shrinking windows (fourth review, N1 and N2): own code, width of the random mode term d_n common to all forms of one row (the best one of form (a)).
 k107 = the exponent 1.07 published for the width of the restricted solid-on-solid model at d = 5 (arXiv:cond-mat/0105158; 1.11 at d = 4, arXiv:1210.2512); added after finding B5 of the full review
 usage: onepw.py D models Lmin kmax[,kmax..] -> data/an/onepw_D.txt and one json line per window"""
import sys,json,numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); L0=int(sys.argv[3]); KM=[float(x) for x in sys.argv[4].split(',')]
SZ=[8,12,16,24,32,48,64,96,128,192,256]; SD=(.005,.0075,.01,.015,.02,.03,.04,.05,.07,.1,.14); C=['cw','c4~.3']; PT=['i2','i4~.05','cw','c4~.3','iw~.1']; B2=PT+['i0.5~.3']
X=Data(D,ms,SZ); out=[]
for km in KM:
    F=Fit(X,X.select(kmax=km,Lmin=L0)); a=F.run(PT,sds=SD); s=(a['sd'],); b=F.run(B2,sds=SD); kw=F.run(['iw']+C,sds=s); kwo=F.run(['iw']+C,sds=SD); k1=F.run(['i1.07']+C,sds=s)
    f=lambda q: F.run([f'i{q:.4f}']+C,sds=s)['c2']; qs=np.arange(.3,3.4,.2); v=[f(q) for q in qs]; i=int(np.argmin(v)); q0=minimize_scalar(f,bounds=(max(.1,qs[i]-.2),qs[i]+.2),method='bounded').x; h=.05
    cu=(f(q0+h)-2*f(q0)+f(q0-h))/h**2; eq=np.sqrt(2/cu) if cu>0 else float('nan'); o=F.run([f'i{q0:.4f}']+C,sds=s); sl=(F.run([f'i{q0+h:.4f}']+C,sds=s)['alpha']-F.run([f'i{q0-h:.4f}']+C,sds=s)['alpha'])/(2*h); et=float(np.hypot(o['err'],sl*eq))
    r=dict(D=D,kmax=km,a=float(a['alpha']),ea=float(a['err']),c2a=float(a['c2']),nd=int(a['nd']),sd=float(a['sd']),b2=float(b['alpha']),eb2=float(b['err']),kw=float(kw['alpha']),ekw=float(kw['err']),dkw=float(kw['c2']-a['c2']),dkwo=float(kwo['c2']-a['c2']),sdo=float(kwo['sd']),k107=float(k1['alpha']),ek107=float(k1['err']),dk107=float(k1['c2']-a['c2']),one=float(o['alpha']),eone=et,eq=float(eq),q=float(q0),done=float(o['c2']-a['c2'])); out.append(r); print(json.dumps({k:(round(v,5) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
json.dump(out,open(f'./data/an/onepw_{D}.json','w'))
