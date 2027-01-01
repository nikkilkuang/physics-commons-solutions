#!/usr/bin/env python3
"""Is the quoted error of the slow amplitude right? Synthetic block data (generator of src/covtest.py, correlations as estimated from the real data) for the design of the real sets, with alpha = 1/d and a slow term b k^0.5 that is equal in both models. Each set is fitted with form (a) plus one free common amplitude b (no prior), as in
 the row "k05_commonfree" of src/headline.py, and with form (b2). Printed for every true b: mean of the fitted b, its scatter, mean quoted error, fraction of sets with b/error above 1, 2 (upper side) and below -2, and the same mean and scatter for alpha.
 usage: slowcal.py D models L-list Lmin kmax ntrial nproc b1,b2,... [observed b/error: fraction of sets at or above it] [widths of the true k^(2-2alpha) amplitudes, common part, e.g. .05,.1 (default); the part of each model has half this width; the fit has a prior of width .1]"""
import sys,time,numpy as np
from concurrent.futures import ProcessPoolExecutor as PP
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Ls=[int(x) for x in sys.argv[3].split(',')]; Lm=int(sys.argv[4]); km=float(sys.argv[5]); nt=int(sys.argv[6]); npr=int(sys.argv[7]); BS=[float(v) for v in sys.argv[8].split(',')]; ob=float(sys.argv[9]) if len(sys.argv)>9 else None; KW=[float(v) for v in (sys.argv[10] if len(sys.argv)>10 else '.05,.1').split(',')]
a0=1/D; w=2-2*a0; PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07); X0=Data(D,ms,Ls); N2=X0.nlim(km)
def one(a):
    seed,b,kw=a; rng=np.random.default_rng(seed); S={}; dn=rng.normal(size=len(X0.orbs))*.012; s0=-(D+2*a0)/2*np.log(X0.n2); f=rng.normal(size=4)
    for i,m in enumerate(ms):
        g=rng.normal(size=4)
        for L in Ls:
            q=(m,L)
            if q not in X0.sets: continue
            o,B,W=X0.sets[q]; ix=X0.idx[q]; J=np.nonzero(X0.n2[ix]<=N2)[0]; ix=ix[J]; k=2*np.pi*np.sqrt(X0.n2[ix])/L; K4=X0.K4[ix]; n=len(W)
            t=2*a0*np.log(L/16)+s0[ix]+(.05+.1*i)*k**2+kw*(f[0]+.5*g[0])*k**w+.03*(f[1]+.5*g[1])*k**4+(.6+.03*g[2])*K4*k**w+.15*(f[2]+.3*g[3])*K4*k**4+b*k**.5+dn[ix]*(16/L)**w
            C=X0.rho[np.ix_(ix,ix)]; ev,U=np.linalg.eigh(C); Z=rng.normal(size=(n,len(ix)))@(U*np.sqrt(np.maximum(ev,1e-3))).T; S[q]=([o[j] for j in J],np.exp(t)*(1+X0.e[q][J]*np.sqrt(n)*Z),np.ones(n))
    X=Data(D,ms,Ls,sets=S); F=Fit(X,X.select(kmax=km,Lmin=Lm)); r=F.run(PT+['Mi0.5'],sds=SD); j=r['nm'].index('Mi0.5[all]'); q=F.run(PT+['i0.5~.3'],sds=SD); return (r['p'][j],r['e'][j],r['alpha']-a0,r['err'],q['alpha']-a0,q['err'])
if __name__=='__main__':
    t0=time.time()
    with PP(npr) as p: R={(c,b):np.array(list(p.map(one,[(9000+i,b,c) for i in range(nt)],chunksize=1))) for c in KW for b in BS}
    print(f"d={D}, sizes {({m:[L for L in Ls if (m,L) in X0.sets] for m in ms})}, k <= {km}, |n|^2 <= {N2:.0f}, {nt} data sets per row, {time.time()-t0:.0f} s",file=sys.stderr)
    print('| width of the true k^(2 - 2 alpha) amplitudes | true b (both models) | fitted b: mean | scatter | quoted error | b/error > 1 | > 2 | < -2 |'+(f' >= {ob} |' if ob else '')+' alpha with free b: mean deviation | scatter | quoted error | form (b2): mean deviation | scatter | quoted error | within 1 / 2 errors |'); print('|'+'---|'*(15+bool(ob)))
    for c,b in R:
        v=R[(c,b)]; z=v[:,0]/v[:,1]; n=np.sqrt(nt); d,e=v[:,4],v[:,5]
        print(f"| {c:g} | {b:+.2f} | {v[:,0].mean():+.3f}({v[:,0].std(ddof=1)/n:.3f}) | {v[:,0].std(ddof=1):.3f} | {v[:,1].mean():.3f} | {np.mean(z>1):.2f} | {np.mean(z>2):.2f} | {np.mean(z<-2):.2f} |"+(f" {np.mean(z>=ob):.2f} |" if ob else '')+f" {v[:,2].mean():+.4f}({v[:,2].std(ddof=1)/n:.4f}) | {v[:,2].std(ddof=1):.4f} | {v[:,3].mean():.4f} | {d.mean():+.4f}({d.std(ddof=1)/n:.4f}) | {d.std(ddof=1):.4f} | {e.mean():.4f} | {np.mean(abs(d)<e):.2f} / {np.mean(abs(d)<2*e):.2f} |")
