#!/usr/bin/env python3
"""Test of the complete estimator (block means -> errors, correlation matrix -> fit) on synthetic data with known alpha. Block data are drawn for every run set with the same number of blocks, orbits,
 relative errors and correlations as the real data; truth = protocol terms with random amplitudes plus shapes that the fit does not contain. usage: synth2.py D models L-list Lmin kmax ntrial nproc [alpha]   env RHO as in gls.py"""
import sys,os,numpy as np
from concurrent.futures import ProcessPoolExecutor as PP
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Ls=[int(x) for x in sys.argv[3].split(',')]; Lm=int(sys.argv[4]); km=float(sys.argv[5]); nt=int(sys.argv[6]); npr=int(sys.argv[7]); A0=float(sys.argv[8]) if len(sys.argv)>8 else 1/D
X0=Data(D,ms,Ls,shrink='class'); PT=['i2','i4~.05','cw','c4~.3','iw~.1']
CF={'nominal':dict(iw=.05,i4=.03,c4=.15,sdt=.012,h=0,q=0,s=0),'extra shapes':dict(iw=.05,i4=.03,c4=.15,sdt=.012,h=.2,q=.2,s=0),'slow k^1':dict(iw=.05,i4=.03,c4=.15,sdt=.012,h=0,q=0,s=.05),
 'amplitudes as wide as the priors':dict(iw=.09,i4=.045,c4=.27,sdt=.015,h=0,q=0,s=0),
 'one power k^1.07':dict(iw=0,i4=0,c4=.15,sdt=.012,h=0,q=0,s=0,alt=(.2324,1.07,{'1':.164,'0':.279}))} # alt: alpha, exponent and amplitudes of the k^1.07 fit to the d=5 data (test asked for by the M2 referee)
def one(a):
    name,seed=a; cfg=CF[name]; alt=cfg.get('alt'); a0=alt[0] if alt else A0; w=2-2*a0; rng=np.random.default_rng(seed); f=rng.normal(size=8); dn=rng.normal(size=len(X0.orbs))*cfg['sdt']; S={}
    s0=-(D+2*a0)/2*np.log(X0.n2)
    for i,m in enumerate(ms):
        g=rng.normal(size=8); i2=0.0 if alt else .05+.1*(m=='0')
        for L in Ls:
            q=(m,L)
            if q not in X0.sets: continue
            o,B,W=X0.sets[q]; ix=X0.idx[q]; k=2*np.pi*np.sqrt(X0.n2[ix])/L; K4=X0.K4[ix]; K6=X0.K6[ix]; n=len(W)
            t=2*a0*np.log(L/16)+s0[ix]+i2*k**2+cfg['iw']*(f[0]+.5*g[0])*k**w+cfg['i4']*(f[1]+.5*g[1])*k**4+(.6+.03*g[2])*K4*k**w+cfg['c4']*(f[2]+.3*g[3])*K4*k**4+cfg['h']*(f[3]+.3*g[4])*K6*k**4+cfg['q']*(f[4]+.3*g[5])*K4**2*k**(2*w)+cfg['s']*(f[5]+g[6])*k+(alt[2][m]*k**alt[1] if alt else 0)+dn[ix]*(16/L)**w
            C=X0.rho[np.ix_(ix,ix)]; ev,U=np.linalg.eigh(C); Z=rng.normal(size=(n,len(ix)))@(U*np.sqrt(np.maximum(ev,1e-3))).T; S[q]=(o,np.exp(t)*(1+X0.e[q]*np.sqrt(n)*Z),np.ones(n))
    X=Data(D,ms,Ls,sets=S); r=Fit(X,X.select(kmax=km,Lmin=Lm)).run(PT); return r['alpha']-a0,r['err'],r['c2'],r['nd']
if __name__=='__main__':
    with PP(npr) as p:
        for name in CF:
            r=np.array(list(p.map(one,[(name,1000+i) for i in range(nt)],chunksize=4))); d,e=r[:,0],r[:,1]; print(f"d={D} m={','.join(ms)} L={sys.argv[3]} k<={km} RHO={os.environ.get('RHO','class')} truth {name}: alpha={(CF[name].get('alt') or (A0,))[0]:.4f} bias={d.mean():+.4f} scatter={d.std():.4f} quoted={e.mean():.4f} within 1 sigma {np.mean(abs(d)<e):.2f}, 2 sigma {np.mean(abs(d)<2*e):.2f}; chi2/ndf={np.mean(r[:,2]/r[:,3]):.2f}",flush=True)
