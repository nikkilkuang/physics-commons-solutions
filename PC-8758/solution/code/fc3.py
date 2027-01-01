#!/usr/bin/env python3
"""d=3: can larger lattices decide between fast corrections and a slow common term k^q (q=0.63)? Fisher forecast; error model of forecast3.py.
 prints the error of alpha for several forms, and the significance of the difference between two hypotheses: H1 = protocol form fitted to the present data, H2 = alpha fixed at 0.3135 with free k^0.63 terms fitted to the present data: chi^2 by which the H1 form fails if H2 is true.
 usage: fc3.py 'm:L:hours,...' [more]   ; the present data (39 min) are always included"""
import sys,numpy as np
sys.path.insert(0,'./src'); from forecast3 import orbits
from gls import Data,Fit
D=3; z=1.69; w=1.39; sd=.01; km=.8; Q=.63
U={0:{24:1.15e-5,32:3.4e-5,48:2.2e-4,64:6.3e-4,96:.0039,128:.012,192:.075,256:.35,384:2.3,512:9.},1:{24:1.6e-5,32:4.2e-5,48:2.4e-4,64:7.8e-4,96:.0046,128:.018,192:.11,256:.5,384:3.4,512:14.}}
N0={(0,24):1091961,(0,32):729220,(0,48):342895,(0,64):336978,(0,96):76220,(0,128):44920,(1,24):777310,(1,32):600578,(1,48):309785,(1,64):270069,(1,96):65183,(1,128):29672}
X=Data(3,['0','1'],[24,32,48,64,96,128]); F=Fit(X,X.select(kmax=.8,Lmin=24)); B=['i2','i4~.05','cw','c4~.3','q~.3','h~.3']
def fitH(T,al=None):
    # least squares with fixed alpha: strong pseudo-data through a prior on alpha
    if al is None: o=F.run(T+B,sds=(.01,)); return dict(zip(o['nm'],o['p'])),o['c2']
    yw=F.yw; F.yw=F.yw-F.Q@(2*al*np.log(F.L/16)); W=2-2*al; Aw,nm,pr=F.assemble(T+B,W); pr=pr.copy(); pr[0]=1e-6; p,c,c2,_=F.solve(Aw,Aw.T@Aw,Aw.T@F.yw,float(F.yw@F.yw),pr,.01); F.yw=yw; d=dict(zip(nm,p)); d['alpha']=al; return d,c2
H1,c1=fitH(['iw~.1']); H2,c2=fitH(['iw~.1',f'i{Q}'],.3135); print('H1 alpha %.4f chi2 %.0f; H2 alpha .3135 chi2 %.0f'%(H1['alpha'],c1,c2),{k:round(v,3) for k,v in H2.items() if k[0]=='i'},{k:round(v,3) for k,v in H1.items() if k[0]=='i'})
def rows(runs):
    N=dict(N0)
    for m,L,h in runs: u=U[m][L]; nrep=max(1,min(16,int(3600*h/u/10))); N[(m,L)]=N.get((m,L),0)+max(3600*h/u-5*nrep,.3*3600*h/u)
    R={}
    for (m,L),n in N.items():
        x=km*L/(2*np.pi)
        for o,c in orbits(3,int(x),int(x*x+1e-6)).items():
            n2=sum(v*v for v in o); k=2*np.pi*np.sqrt(n2)/L; e=np.hypot(2.1/np.sqrt(n*c/2*n2**(z/2)),2e-4)
            if n2>320 and L>=256: continue
            if k<=km and e<.05: R.setdefault(o,[]).append((m,L,k,e))
    return R
def val(H,m,k,K4,K6,W): g=lambda t: H.get(f'{t}[{m}]',0.); return g('i2')*k*k+g('i4')*k**4+g('iw')*k**W+(g(f'i{Q}')*k**Q)+g('cw')*K4*k**W+g('c4')*K4*k**4+g('q')*K4**2*k**(2*W)+g('h')*K6*k**4
def fc(R,terms,prior):
    n=2+2*len(terms); I=np.zeros((n,n)); b=np.zeros(n); yy=0.
    for o,r in R.items():
        if len({x[1] for x in r})<2: continue
        n2=sum(v*v for v in o); K4=sum(v**4 for v in o)/n2**2-3/(D+2); K6=sum(v**6 for v in o)/n2**3-15/((D+2)*(D+4)); A=np.zeros((len(r),n)); un=np.array([(16/x[1])**w for x in r]); V=sd**2*np.outer(un,un)+np.diag([x[3]**2 for x in r])+100.; dy=np.zeros(len(r))
        for i,(m,L,k,e) in enumerate(r):
            A[i,0]=2*np.log(L/16); A[i,1]=m
            for t,nm in enumerate(terms): A[i,2+2*t+m]={'iw':k**w,'i2':k*k,'i4':k**4,'cw':K4*k**w,'c4':K4*k**4,'i1':k,'i.5':k**.5,'iQ':k**Q,'q':K4**2*k**(2*w),'h':K6*k**4}[nm]
            dy[i]=2*(H2['alpha']-H1['alpha'])*np.log(L/16)+val(H2,m,k,K4,K6,2-2*H2['alpha'])-val(H1,m,k,K4,K6,2-2*H1['alpha'])
        S=np.linalg.inv(V); I+=A.T@S@A; b+=A.T@S@dy; yy+=dy@S@dy
    for t,nm in enumerate(terms):
        if nm in prior: I[range(2+2*t,4+2*t),range(2+2*t,4+2*t)]+=1/prior[nm]**2
    C=np.linalg.inv(I); return np.sqrt(C[0,0]),yy-b@C@b,(C@b)[0]
T0=['iw','i2','i4','cw','c4','q','h']; P0={'iw':.1,'i4':.05,'c4':.3,'q':.3,'h':.3}
print('runs added | hours | error of alpha: protocol | +k (.3) | +k^.5 (.3) | +k^.63 free | if H2 is true: chi2 excess of the protocol form; bias of its alpha | the same for +k (.3)')
for s in ['']+sys.argv[1:]:
    r=[(int(a),int(b),float(c)) for a,b,c in (x.split(':') for x in s.split(','))] if s else []; R=rows(r); q=[fc(R,T0+e,{**P0,**p}) for e,p in (([],{}),(['i1'],{'i1':.3}),(['i.5'],{'i.5':.3}),(['iQ'],{}))]
    print(s or 'none','| %.1f | '%sum(x[2] for x in r)+' | '.join('%.4f'%x[0] for x in q)+f' | {q[0][1]:.0f}; {q[0][2]:+.4f} | {q[1][1]:.0f}; {q[1][2]:+.4f}',flush=True)
