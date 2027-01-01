# d=4, all modes measured at two sizes, k <= .8: do further terms of higher order (isotropic k^6, K4 k^6, K6 k^w-type terms) bring alpha to the value of the limited selection?
import sys,numpy as np; sys.path.insert(0,'./src'); import gls; from gls import Data,Fit
_b=Fit.basis
def basis(s,t,w):
    k,K4,K6=s.k,s.K4,s.K6
    ex={'u':lambda:K6*k**(3*w),'v':lambda:K4**3*k**(3*w),'r':lambda:K4**2*k**4,'z6':lambda:K6*k**6,'y6':lambda:K4**2*k**6}
    return ex[t]() if t in ex else _b(s,t,w)
Fit.basis=basis
LX=int(sys.argv[1]) if len(sys.argv)>1 else 192; SD=(.0025,.005,.0075,.01,.015,.02,.03,.04,.05,.07)
B=['i2','i4~.05','cw','c4~.3','iw~.1']; qh=['q~.3','h~.3']; V={'base':B,'+q,h':B+qh,'+q,h,i6,c6':B+qh+['i6~.05','c6~.3'],'+q,h,K4^2k^4':B+qh+['r~.3'],'+q,h,K4^3k^3w':B+qh+['v~.3'],'+q,h,K6k^6':B+qh+['z6~.3'],'+q,h,i6,c6,K4^2k^4,K4^3k^3w,K6k^6,K4^2k^6':B+qh+['i6~.05','c6~.3','r~.3','v~.3','z6~.3','y6~.3']}
for n0,sel in ((150.,None),(1000.,1e9)):
    X=Data(4,['1','0'],[L for L in (24,32,48,64,96,128,192) if L<=LX],n0=n0); F=Fit(X,X.select(kmax=.8,Lmin=24,n2max=sel))
    for nm,T in V.items():
        a=F.run(T,sds=SD); b=F.run(T+['i0.5~.3'],sds=SD); print(f"{'limited' if sel is None else 'all'} {F.no} n0 {n0:.0f} | {nm} | (a) {a['alpha']:.4f}({a['err']*1e4:.0f}) chi2 {a['c2']:.0f}/{a['nd']} sd {a['sd']} | (b2) {b['alpha']:.4f}({b['err']*1e4:.0f}) {(b['alpha']-.25)/b['err']:+.1f} chi2 {b['c2']:.0f} sd {b['sd']}",flush=True)
