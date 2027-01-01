#!/usr/bin/env python3
"""forecast of the error of the transfer estimate (section 9h, transfer3.py) for a list of runs: isotropic part = known function + changes c1 k + c2 k^2 (part common to the models: prior width sc, half difference: sh = .04) + c4 k^4 (.05); cubic terms, d_n as in the protocol.
 usage: fc_transfer.py D 'm:L:hours,...' [more run lists]   ; hours on 16 threads; other settings as in fc_slow.py"""
import sys,numpy as np
sys.path.insert(0,'./src'); from forecast3 import orbits,Z,AL,U
U[(6,0)][64]=1100.; U[(4,0)][192]=27.
def fc(D,runs,sc,sh=.04,km=.8,sd=.01,floor=2e-4):
    z=Z[D]; w=2-2*AL[D]; ms=sorted({m for m,_,_ in runs}); nM=len(ms); by={}
    for m,L,h in runs:
        u=U[(D,m)][L]; nrep=max(1,min(16,int(3600*h/u/10))); N=max(3600*h/u-5*nrep,.3*3600*h/u); x=km*L/(2*np.pi)
        for o,c in orbits(D,int(x),int(x*x+1e-6)).items():
            n2=sum(v*v for v in o); k=2*np.pi*np.sqrt(n2)/L
            if k<=km+1e-9:
                e=np.hypot(2.5/np.sqrt(N*c/2*n2**(z/2)),floor)
                if e<.05: by.setdefault(o,[]).append((m,L,k,e))
    T=['i1','i2','i4','cw','c4']; n=nM+len(T)*nM; F=np.zeros((n,n))
    for o,R in by.items():
        if len({r[1] for r in R})<2: continue
        n2=sum(v*v for v in o); K4=sum(v**4 for v in o)/n2**2-3/(D+2); X=np.zeros((len(R),n)); un=np.array([(16/r[1])**w for r in R]); V=sd**2*np.outer(un,un)+np.diag([r[3]**2 for r in R])+100.
        for i,(m,L,k,e) in enumerate(R):
            q=ms.index(m); X[i,0]=2*np.log(L/16)
            if q: X[i,q]=1
            for t,nm in enumerate(T): X[i,nM+t*nM+q]={'i1':k,'i2':k*k,'i4':k**4,'cw':K4*k**w,'c4':K4*k**4}[nm]
        F+=X.T@np.linalg.solve(V,X)
    v=sc**2*np.ones((nM,nM))+(sh**2*(nM/(nM-1)*(np.eye(nM)-np.ones((nM,nM))/nM)) if nM>1 else 0); Vi=np.linalg.inv(v+1e-12*np.eye(nM))
    for t in (0,1): i=nM+t*nM; F[i:i+nM,i:i+nM]+=Vi
    for t,s in ((2,.05),(4,.3)): i=nM+t*nM; F[range(i,i+nM),range(i,i+nM)]+=1/s**2
    return np.sqrt(np.linalg.inv(F)[0,0])
D=int(sys.argv[1]); print('runs | hours | error for sc = .03, .05, .1, .2')
for s in sys.argv[2:]: r=[(int(a),int(b),float(c)) for a,b,c in (x.split(':') for x in s.split(','))]; print(s,'| %.1f | '%sum(x[2] for x in r)+' | '.join('%.4f'%fc(D,r,q) for q in (.03,.05,.1,.2)),flush=True)
