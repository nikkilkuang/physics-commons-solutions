#!/usr/bin/env python3
"""How many orbits can the fits use? The correlations between the orbits are estimated from the blocks of the runs, and the largest sizes have only 130 to 160 blocks. Synthetic block data with known alpha are drawn for the design of the
 real sets and analysed exactly as the real ones, for several orbit selections (|n|^2 <= n2max) and weights n0 of the class averages in the correlation matrix (gls.py). The truth has k^2, k^(2-2alpha), cubic terms, random d_n and a slow term b k^0.5 per model.
 Printed for the forms (a) and (b2): mean deviation from the true alpha, scatter, mean quoted error, fraction within one and two quoted errors, chi^2/ndf.
 usage: covtest.py D models L-list Lmin kmax ntrial nproc truth variants...   truth: 'est' (correlations as estimated from the real data) or 'class' (their averages over classes of |n|^2); variant: n2max:n0 ; env SLOW: width of the slow term (default 0)"""
import sys,os,time,numpy as np
from concurrent.futures import ProcessPoolExecutor as PP
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Ls=[int(x) for x in sys.argv[3].split(',')]; Lm=int(sys.argv[4]); km=float(sys.argv[5]); nt=int(sys.argv[6]); npr=int(sys.argv[7]); truth=sys.argv[8]; VA=[tuple(float(y) for y in v.split(':')) for v in sys.argv[9:]]
a0=1/D; w=2-2*a0; sb=float(os.environ.get('SLOW','0')); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07); X0=Data(D,ms,Ls,n0=1e9 if truth=='class' else 150.0); N2=max(v[0] for v in VA)
def one(seed):
    rng=np.random.default_rng(seed); S={}; dn=rng.normal(size=len(X0.orbs))*.012; s0=-(D+2*a0)/2*np.log(X0.n2); f=rng.normal(size=4); b=sb*rng.normal(size=2)
    for i,m in enumerate(ms):
        g=rng.normal(size=4)
        for L in Ls:
            q=(m,L)
            if q not in X0.sets: continue
            o,B,W=X0.sets[q]; ix=X0.idx[q]; J=np.nonzero(X0.n2[ix]<=N2)[0]; ix=ix[J]; k=2*np.pi*np.sqrt(X0.n2[ix])/L; K4=X0.K4[ix]; n=len(W)
            t=2*a0*np.log(L/16)+s0[ix]+(.05+.1*i)*k**2+.05*(f[0]+.5*g[0])*k**w+.03*(f[1]+.5*g[1])*k**4+(.6+.03*g[2])*K4*k**w+.15*(f[2]+.3*g[3])*K4*k**4+b[i]*k**.5+dn[ix]*(16/L)**w
            C=X0.rho[np.ix_(ix,ix)]; ev,U=np.linalg.eigh(C); Z=rng.normal(size=(n,len(ix)))@(U*np.sqrt(np.maximum(ev,1e-3))).T; S[q]=([o[j] for j in J],np.exp(t)*(1+X0.e[q][J]*np.sqrt(n)*Z),np.ones(n))
    out=[]
    for n2,n0 in VA:
        X=Data(D,ms,Ls,sets=S,n0=n0); F=Fit(X,X.select(kmax=km,Lmin=Lm,n2max=n2)); r=F.run(PT,sds=SD); q=F.run(PT+['i0.5~.3'],sds=SD); out.append((r['alpha']-a0,r['err'],r['c2']/r['nd'],q['alpha']-a0,q['err'],q['c2']/q['nd'],r['nd']))
    return out
if __name__=='__main__':
    t0=time.time()
    with PP(npr) as p: R=np.array(list(p.map(one,range(7000,7000+nt),chunksize=1)))
    print(f"d={D}, models {ms}, sizes {({m:[L for L in Ls if (m,L) in X0.sets] for m in ms})}, k <= {km}, true alpha {a0:.4f}, slow term of width {sb}, true correlations: {truth}, {nt} data sets, {time.time()-t0:.0f} s"); print('| n2max | n0 | ndf | (a): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf | (b2): mean deviation | scatter | quoted error | within 1 / 2 errors | chi^2/ndf |'); print('|'+'---|'*13)
    for i,(n2,n0) in enumerate(VA):
        o=[]
        for j in (0,3): d,e,c=R[:,i,j],R[:,i,j+1],R[:,i,j+2]; o.append(f'{d.mean():+.4f}({d.std(ddof=1)/np.sqrt(nt):.4f}) | {d.std(ddof=1):.4f} | {e.mean():.4f} | {np.mean(abs(d)<e):.2f} / {np.mean(abs(d)<2*e):.2f} | {c.mean():.2f}')
        print(f"| {n2:.0f} | {n0:.0f} | {R[0,i,6]:.0f} | {o[0]} | {o[1]} |")
    if len(VA)>1 and 'DIFF' in os.environ: # env DIFF=1: how much do the variants differ in the same data set?
        print(); print('| n2max, n0 against the first variant | (a): mean difference | scatter of the difference | (b2): mean difference | scatter of the difference | (b2): distance from 1/d in errors above 2 in the second variant |'); print('|'+'---|'*6)
        for i,(n2,n0) in list(enumerate(VA))[1:]: x=R[:,i,0]-R[:,0,0]; y=R[:,i,3]-R[:,0,3]; print(f"| {n2:.0f}, {n0:.0f} | {x.mean():+.4f} | {x.std(ddof=1):.4f} | {y.mean():+.4f} | {y.std(ddof=1):.4f} | {np.mean(R[:,i,3]/R[:,i,4]>2):.3f} |")
