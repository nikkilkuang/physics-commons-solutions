#!/usr/bin/env python3
"""isotropic k^(2-2alpha) amplitudes iw_m of both models when alpha is given from outside (Gaussian), without and with a slow term. usage: iwfixed.py D Lmin kmax alpha err q"""
import sys,numpy as np, scipy.linalg as sl; sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); Lm=int(sys.argv[2]); km=float(sys.argv[3]); a0,ea=float(sys.argv[4]),float(sys.argv[5]); q=sys.argv[6]; X=Data(D,['1','0'],[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); w=2-2*a0
for nm,T in (('no slow term',['iw']),('one slow term, prior .1',['iw',f'Mi{q}~.1']),('one slow term, prior .3',['iw',f'Mi{q}~.3'])):
  for ex in ([],['q~.3','h~.3']):
    TT=['i2','i4~.05','cw','c4~.3']+ex+T; best=None
    for sd in (.0025,.0035,.005,.007,.01,.015,.02,.03):
        Aw,n,pr=F.assemble(TT,w); g=np.concatenate([np.where(pr>0,1/np.where(pr>0,pr,1)**2,0),np.zeros(F.no),np.full(F.no,1/sd**2)]); H=Aw.T@Aw+np.diag(g); b=Aw.T@F.yw; H[0,0]+=1/ea**2; b[0]+=a0/ea**2; c=sl.cho_factor(H,lower=True); p=sl.cho_solve(c,b); c2=F.yw@F.yw+a0**2/ea**2-b@p; reml=c2+2*np.log(np.diag(c[0])).sum()+2*F.no*np.log(sd)
        if best is None or reml<best[0]: best=(reml,p,np.linalg.inv(H),c2,sd)
    _,p,V,c2,sd=best; i=[n.index('iw[1]'),n.index('iw[0]')]; av=np.zeros(len(p)); av[i]=.5; j=[k for k,x in enumerate(n) if x.startswith('Mi')]
    print(f"d={D} alpha={a0}({ea}) {nm}{', higher cubic terms' if ex else ''}: iw m=1 {p[i[0]]:+.3f}({V[i[0],i[0]]**.5:.3f}), m=0 {p[i[1]]:+.3f}({V[i[1],i[1]]**.5:.3f}), mean {av@p:+.3f}({(av@V@av)**.5:.3f})"+(f", b {p[j[0]]:+.3f}({V[j[0],j[0]]**.5:.3f})" if j else '')+f", chi2 {c2:.0f}, sd {sd}")
