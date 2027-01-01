#!/usr/bin/env python3
"""exponent w of the fast terms as a free parameter (not tied to alpha): restricted likelihood on a grid of w, mean and error of w and of alpha; then 1 - w/2 is an estimate of alpha from the cubic term alone. Terms: forms (a), (b2), each without and with the two higher cubic terms.
 grid of w: 0.5 to 2.5 (0.9 to 2.3 until 19:50 UTC; it cut the distribution at d=2, third look, B4)
 usage: wfree.py D models Lmin kmax"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; Q=['q~.3','h~.3']; SD=(.0025,.005,.0075,.01,.015,.02,.03,.04,.05,.07,.1,.14)
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); print('| d | form | self-consistent alpha | w free | 1 - w/2 | alpha with w free | alpha with w tied to 2 - 2 alpha |')
for nm,T in (('(a)',PT),('(b2)',PT+['i0.5~.3']),('(a) + cubic',PT+Q),('(b2) + cubic',PT+['i0.5~.3']+Q)):
    o=F.run(T,sds=SD); W=np.linspace(.5,2.5,81); R=np.array([[(lambda r:(r['reml'],r['alpha'],r['err']))(F.run(T,w=w,sds=(s,))) for s in SD] for w in W]); l=-.5*R[:,:,0]; p=np.exp(l-l.max()); q=p.sum(1); q/=q.sum(); mw=q@W; sw=np.sqrt(q@(W-mw)**2); P=p/p.sum(); a=(P*R[:,:,1]).sum(); sa=np.sqrt((P*(R[:,:,2]**2+(R[:,:,1]-a)**2)).sum())
    g=np.linspace(o['alpha']-5*o['err'],o['alpha']+5*o['err'],201); t=np.zeros(len(g))
    for j in range(len(SD)):
        re,al,er=(np.interp(2-2*g,W,R[:,j,i]) for i in range(3)); t+=np.exp(-.5*(re+((g-al)/er)**2+2*np.log(er))-l.max())
    t/=t.sum(); m=t@g; s=np.sqrt(t@(g-m)**2); print(f"| {D} | {nm} | {o['alpha']:.4f}({1e4*o['err']:.0f}) | {mw:.3f}({1e3*sw:.0f}) | {1-mw/2:.4f}({1e4*sw/2:.0f}) | {a:.4f}({1e4*sa:.0f}) | {m:.4f}({1e4*s:.0f}) |",flush=True)
