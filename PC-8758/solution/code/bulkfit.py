#!/usr/bin/env python3
"""spectrum-constrained fit (cross-check, added after the protocol): the finite-size functions s_n are not free but approach the bulk power law,
 s_n = S0 - (d+2 alpha) ln|n| + K4(n) (a1 |n|^-x + a2 |n|^-(x+2)) + t_n,  t_n ~ N(0, [tau (2/|n|)^y]^2) for |n|>=2, free for |n|<2; everything else (k-dependent corrections, d_n) as in the protocol fit.
 tau, sd by restricted likelihood; x on a grid (likelihood). usage: bulkfit.py D models kmax Lmin [L-list]   env: TERMS=.. (comma list), W=.."""
import sys,os,numpy as np, scipy.linalg as sl
sys.path.insert(0,'./src'); from gls import Data,Fit
PT=['i2','i4~.05','cw','c4~.3','iw~.1']
def fit(X,R,terms=PT,w='auto',x=1.8,taus=(.001,.002,.004,.008,.016),sds=(.005,.01,.015,.02,.03),y=2.0,nfree=2.0,a0=None):
    D=X.D; F=Fit(X,R); n2=X.n2[F.u]; ln=np.log(n2); K4=X.K4[F.u]; al=a0 or .95/D; best=None; G=np.eye(F.no)[F.oi]; yv=F.y+D*G@ln/2; yw=F.Q@yv
    for it in range(5 if w=='auto' else 1):
        ww=2-2*al if w=='auto' else float(w); Aw,nm,pr=F.assemble(terms,ww); np_=len(pr); Aw=Aw.copy(); Aw[:,0]-=F.Q@(G@ln)
        extra=F.Q@np.array([np.ones(len(yv)),G@(K4*n2**(-x/2)),G@(K4*n2**(-x/2-1))]).T; A=np.hstack([Aw[:,:np_],extra,Aw[:,np_:]]); prx=np.concatenate([pr,[0,0,0]]); q=len(prx); F0=A.T@A; b0=A.T@yw; yy=float(yw@yw); best=None
        for tau in taus:
            tn=np.where(n2>=nfree**2-1e-9,tau*(2/np.sqrt(n2))**y,1.0)
            for sd in sds:
                g=np.concatenate([np.array([1/v**2 if v>0 else 0.0 for v in prx]),1/tn**2,np.full(F.no,1/sd**2)]); c=sl.cho_factor(F0+np.diag(g),lower=True); p=sl.cho_solve(c,b0); c2=yy-b0@p; reml=c2+F.ldC+2*np.log(np.diag(c[0])).sum()+2*np.log(prx[prx>0]).sum()+2*np.log(tn).sum()+2*F.no*np.log(sd)
                if best is None or reml<best[0]: best=(reml,p,c,c2,tau,sd)
        if abs(best[1][0]-al)<2e-5: break
        al=float(np.clip(best[1][0],.02,.45))
    reml,p,c,c2,tau,sd=best; C=sl.cho_solve(c,np.eye(len(p))); e=np.sqrt(np.diag(C)); return dict(alpha=p[0],err=e[0],reml=reml,c2=c2,n=len(yv),nd=len(yv)-int((prx==0).sum())-int((n2<nfree**2-1e-9).sum()),tau=tau,sd=sd,w=ww,p=p[:q],e=e[:q],nm=nm+['S0','a1','a2'],t=p[q:q+F.no],et=e[q:q+F.no],n2=n2,u=F.u,x=x)
if __name__=='__main__':
    D=int(sys.argv[1]); ms=sys.argv[2].split(','); km=float(sys.argv[3]); Lm=int(sys.argv[4]); SZ=[int(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 else [8,12,16,24,32,48,64,96,128,192]; X=Data(D,ms,SZ)
    def show(lab,o): print(f"{lab:36s} alpha={o['alpha']:.4f}({o['err']:.4f}) (alpha-1/d)/err={(o['alpha']-1/D)/o['err']:+.1f} chi2/ndf={o['c2']:.0f}/{o['nd']} tau={o['tau']} sd={o['sd']} w={o['w']:.3f} rows={o['n']} REML={o['reml']:.1f}",flush=True)
    R=X.select(kmax=km,Lmin=Lm); xs=[1.2,1.5,1.8,2.1,2.5,3.0]; O=[fit(X,R,x=x) for x in xs]
    for x,o in zip(xs,O): show(f'x={x}',o)
    r=np.array([o['reml'] for o in O]); pw=np.exp(-(r-r.min())/2); pw/=pw.sum(); a=np.array([o['alpha'] for o in O]); e=np.array([o['err'] for o in O]); m=(pw*a).sum(); print(f'   averaged over x: alpha={m:.4f}({np.sqrt((pw*(e**2+(a-m)**2)).sum()):.4f}), mean x={(pw*np.array(xs)).sum():.2f}'); o=O[int(r.argmin())]; xb=xs[int(r.argmin())]; print('   ',' '.join(f'{n}={v:.3f}({q:.3f})' for n,v,q in list(zip(o['nm'],o['p'],o['e']))[1:]))
    show('iw prior 1',fit(X,R,x=xb,terms=['i2','i4~.05','cw','c4~.3','iw~1'])); show('iw prior 0.02',fit(X,R,x=xb,terms=['i2','i4~.05','cw','c4~.3','iw~.02'])); show('+slow k^1 prior .05',fit(X,R,x=xb,terms=PT+['i1~.05'])); show('+slow k^0.5 prior .05',fit(X,R,x=xb,terms=PT+['i0.5~.05'])); show('w=1.0',fit(X,R,x=xb,w=1.0)); show('w=2.0',fit(X,R,x=xb,w=2.0))
    for k2 in (.6,1.0): show(f'k<={k2}',fit(X,X.select(kmax=k2,Lmin=Lm),x=xb))
    show('t_n free for |n|<3',fit(X,R,x=xb,nfree=3.0)); show('t_n width y=1',fit(X,R,x=xb,y=1.0))
    for m in ms: show(f'model {m} alone',fit(X,X.select(kmax=km,Lmin=Lm,models=[m]),x=xb))
