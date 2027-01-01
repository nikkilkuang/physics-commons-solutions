#!/usr/bin/env python3
"""Test of the forms (a) and (b2) on synthetic data with known alpha and a known slow correction. Block data are drawn for every run set with the blocks, orbits, relative errors and correlations of the real data (as in synth2.py).
 truth: k^2, k^4, k^(2-2alpha), cubic terms, random d_n, plus b_m k^q. Printed: mean deviation from the true alpha, scatter, mean quoted error, fraction within 1 and 2 quoted errors, for both forms.
 usage: synth3.py D models L-list Lmin kmax ntrial nproc [alpha]"""
import sys,numpy as np
from concurrent.futures import ProcessPoolExecutor as PP
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Ls=[int(x) for x in sys.argv[3].split(',')]; Lm=int(sys.argv[4]); km=float(sys.argv[5]); nt=int(sys.argv[6]); npr=int(sys.argv[7]); a0=float(sys.argv[8]) if len(sys.argv)>8 else 1/D
X0=Data(D,ms,Ls,shrink='class'); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07); w=2-2*a0
CF=[('no slow term',.5,lambda r:(0.,0.)),('k^0.5, +0.1 in both models',.5,lambda r:(.1,.1)),('k^0.5, random per model, width 0.3',.5,lambda r:tuple(.3*r.normal(size=2))),('k^0.5, random, width 0.3, equal in both',.5,lambda r:(lambda v:(v,v))(.3*r.normal())),('k^0.3, +0.1 in both',.3,lambda r:(.1,.1)),('k^0.3, -0.3 in both (as with evaporation)',.3,lambda r:(-.3,-.3)),('k^0.5, +0.3 in both',.5,lambda r:(.3,.3))]
RT={}
def root(q): # transposed square root of the correlation matrix of a set; the same for all data sets, so it is calculated once
    if q not in RT: ix=X0.idx[q]; ev,U=np.linalg.eigh(X0.rho[np.ix_(ix,ix)]); RT[q]=(U*np.sqrt(np.maximum(ev,1e-3))).T
    return RT[q]
def one(a):
    c,seed=a; q0,f_=CF[c][1:]; rng=np.random.default_rng(seed); f=rng.normal(size=8); dn=rng.normal(size=len(X0.orbs))*.012; S={}; b=f_(rng); s0=-(D+2*a0)/2*np.log(X0.n2)
    for i,m in enumerate(ms):
        g=rng.normal(size=8); i2=.05+.1*(m=='0')
        for L in Ls:
            q=(m,L)
            if q not in X0.sets: continue
            o,B,W=X0.sets[q]; ix=X0.idx[q]; k=2*np.pi*np.sqrt(X0.n2[ix])/L; K4=X0.K4[ix]; n=len(W)
            t=2*a0*np.log(L/16)+s0[ix]+i2*k**2+.05*(f[0]+.5*g[0])*k**w+.03*(f[1]+.5*g[1])*k**4+(.6+.03*g[2])*K4*k**w+.15*(f[2]+.3*g[3])*K4*k**4+b[i]*k**q0+dn[ix]*(16/L)**w
            Z=rng.normal(size=(n,len(ix)))@root(q); S[q]=(o,np.exp(t)*(1+X0.e[q]*np.sqrt(n)*Z),np.ones(n))
    X=Data(D,ms,Ls,sets=S); F=Fit(X,X.select(kmax=km,Lmin=Lm)); r=F.run(PT,sds=SD); s=F.run(PT+['i0.5~.3'],sds=SD); return r['alpha']-a0,r['err'],s['alpha']-a0,s['err'],s['c2']/s['nd']
if __name__=='__main__':
    print(f'd={D}, models {ms}, L={Ls}, k <= {km}, true alpha {a0:.4f}, {nt} data sets per case\n| slow term in the synthetic data | (a): mean deviation | scatter | quoted error | within 1 / 2 errors | (b2): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf |\n|---|---|---|---|---|---|---|---|---|---|',flush=True)
    for q in X0.sets: root(q)
    with PP(npr) as p:
        for c in range(len(CF)):
            r=np.array(list(p.map(one,[(c,5000+i) for i in range(nt)],chunksize=4))); o=[]
            for j in (0,2): d,e=r[:,j],r[:,j+1]; o.append(f'{d.mean():+.4f} | {d.std():.4f} | {e.mean():.4f} | {np.mean(abs(d)<e):.2f} / {np.mean(abs(d)<2*e):.2f}')
            print(f'| {CF[c][0]} | {o[0]} | {o[1]} | {r[:,4].mean():.2f} |',flush=True)
