#!/usr/bin/env python3
"""alpha as a function of a given slow amplitude: the term b k^p (default p = 0.5) with the same fixed b in all models is subtracted from ln P, then form (a) is fitted.
 Prints alpha, chi^2 for b = -.1 ... .5, the slope d alpha / d b, and the amplitude that the published value (and 1/d) would need.
 usage: bslope.py D models Lmin kmax [p]   -> markdown rows"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); p=float(sys.argv[5]) if len(sys.argv)>5 else .5
PUB={4:(.2537,.0008),5:(.232,.007),6:(.197,.008),2:(.3869,.0004),3:(.3135,.0015)}[D]; PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07)
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); y0=F.y.copy(); out=[]
for b in (-.1,0,.05,.1,.2,.3,.4,.5):
    F.y=y0-b*F.k**p; F.yw=F.Q@F.y; o=F.run(PT,sds=SD); out.append((b,o['alpha'],o['err'],o['c2'],o['reml'],o['sd'],o['nd']))
b=np.array([q[0] for q in out]); a=np.array([q[1] for q in out]); s,c=np.polyfit(b,a,1); e=out[1][2]
print(f'| {D} | '+' | '.join(f'{q[1]:.4f} ({q[3]:.0f})' for q in out)+f' | {out[1][2]:.4f} | {s:.3f} | {(PUB[0]-c)/s:+.2f} +- {np.hypot(PUB[1],e)/s:.2f} | {(1/D-c)/s:+.2f} +- {e/s:.2f} |')
