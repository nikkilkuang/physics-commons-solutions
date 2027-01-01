#!/usr/bin/env python3
"""forecast of the total error of alpha when a slow isotropic term is allowed. model of protocol.py + slow terms with wide priors, random d_n, optional spectrum constraint (bulkfit.py).
 usage: fc_slow.py D kmax 'm:L:hours,...' [more run lists]   ; hours on 16 threads"""
import sys,numpy as np
sys.path.insert(0,'./src'); from forecast3 import orbits,Z,AL,U
U[(6,0)][64]=1100.; U[(4,0)][192]=27.
def fc(D,kmax,runs,terms,prior,sd=.01,bulk=False,tau=.004,floor=2e-4,models=None):
    z=Z[D]; w=2-2*AL[D]; ms=sorted({m for m,_,_ in runs}); by={}
    for m,L,h in runs:
        u=U[(D,m)][L]; nrep=max(1,min(16,int(3600*h/u/10))); N=max(3600*h/u-5*nrep,.3*3600*h/u); x=kmax*L/(2*np.pi)
        for o,c in orbits(D,int(x),int(x*x+1e-6)).items():
            n2=sum(v*v for v in o); k=2*np.pi*np.sqrt(n2)/L
            if k<=kmax+1e-9:
                e=np.hypot(2.5/np.sqrt(N*c/2*n2**(z/2)),floor)
                if e<.05: by.setdefault(o,[]).append((m,L,k,e))
    np_=1+len(ms)-1+len(terms)*len(ms)+(3 if bulk else 0); F=np.zeros((np_,np_)); nr=0
    for o,R in by.items():
        if len({r[1] for r in R})<2 and not bulk: continue
        n2=sum(v*v for v in o); K4=sum(v**4 for v in o)/n2**2-3/(D+2); X=np.zeros((len(R),np_)); V=np.zeros((len(R),len(R))); un=np.array([(16/r[1])**w for r in R]); V+=sd**2*np.outer(un,un)+np.diag([r[3]**2 for r in R]); V+=((tau*(4/n2))**2 if (bulk and n2>=4) else 100.0)
        for i,(m,L,k,e) in enumerate(R):
            q=ms.index(m); X[i,0]=2*np.log(L/16)-(np.log(n2) if bulk else 0)
            if q: X[i,q]=1
            for t,(name) in enumerate(terms): X[i,len(ms)+t*len(ms)+q]={'iw':k**w,'i2':k*k,'i4':k**4,'cw':K4*k**w,'c4':K4*k**4,'i1':k,'i.5':k**.5}[name]
            if bulk: X[i,-3:]=[1,K4*n2**-.9,K4*n2**-1.9]
        F+=X.T@np.linalg.solve(V,X); nr+=len(R)
    for t,name in enumerate(terms):
        if name in prior:
            for a in range(len(ms)): i=len(ms)+t*len(ms)+a; F[i,i]+=1/prior[name]**2
    return np.sqrt(np.linalg.inv(F)[0,0]),nr
if __name__=='__main__':
    D=int(sys.argv[1]); km=float(sys.argv[2]); P={'iw':.1,'i4':.05,'c4':.3}; T=['iw','i2','i4','cw','c4']
    print('runs | hours | protocol | +k^1 (prior .3) | +k^1, k^.5 (prior .3) | with spectrum constraint: protocol | +k^1 | +k^1,k^.5')
    for s in sys.argv[3:]:
        r=[(int(a),int(b),float(c)) for a,b,c in (x.split(':') for x in s.split(','))]; out=[]
        for bulk in (False,True):
            for ex in ([],['i1'],['i1','i.5']): out.append(fc(D,km,r,T+ex,{**P,'i1':.3,'i.5':.3},bulk=bulk)[0])
        print(s,'| %.1f | '%sum(x[2] for x in r)+' | '.join('%.4f'%v for v in out),flush=True)
