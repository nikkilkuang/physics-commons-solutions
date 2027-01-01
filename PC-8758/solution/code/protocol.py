#!/usr/bin/env python3
"""runs the fit protocol of plan.md (primary fit + all variations). usage: protocol.py D [models] [L-list] [kmax]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit,fmt,coef
D=int(sys.argv[1]); ms=(sys.argv[2] if len(sys.argv)>2 else '1,0').split(','); SZ=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 and sys.argv[3] else [8,12,16,24,32,48,64,96,128,192]; LM={2:32,3:24,4:24,5:16,6:12}[D]; KM=float(sys.argv[4]) if len(sys.argv)>4 else 0.8
X=Data(D,ms,SZ); print('sets',{f'{m}:{L}':len(v[2]) for (m,L),v in X.sets.items()}); have=sorted({L for _,L in X.sets}); PT=['i2','i4~.05','cw','c4~.3','iw~.1']
def go(name,sel,terms=PT,**kw):
    R=X.select(**{**dict(kmax=KM,Lmin=LM),**sel})
    if len(R)<12: print(f'{name:34s} too few rows'); return None
    try: o=Fit(X,R).run(terms,**kw)
    except Exception as e: print(f'{name:34s} failed {e}'); return None
    print(f'{name:34s} {fmt(o,D)}',flush=True); return o
p=go('PRIMARY',{},nb=300); print('   ',coef(p)); big=max(L for L in have); above=[L for L in have if L>=LM]
go('k<=0.6',dict(kmax=.6)); go('k<=1.0',dict(kmax=1.0)); go('smallest size dropped',dict(Lmin=above[1])); lo=[L for L in have if L<LM]
if lo: go(f'L>={lo[-1]}',dict(Lmin=lo[-1]))
go('largest size dropped',dict(Lmax=above[-2]))
for m in ms: go(f'model {m} alone',dict(models=[m]))
go('terms i2,cw only',{},['i2','cw']); go('k^w,cubic,d_n: w=2 (k^2 kept)',{},w=2.0); go('extra terms q,h',{},PT+['q~.3','h~.3']); go('iw prior .05',{},['i2','i4~.05','cw','c4~.3','iw~.05']); go('iw prior .2',{},['i2','i4~.05','cw','c4~.3','iw~.2']); go('slow term k^1 prior .05',{},PT+['i1~.05']); go('|n|>=2',dict(nmin=2.0)); go('|n|>=2.4',dict(nmin=2.4)); go('sd=0.03 fixed',{},sds=(.03,)); go('sd=0.005 fixed',{},sds=(.005,))
print('--- additional variations, not part of the protocol fixed at 08:59'); S5=(.005,.01,.015,.02,.03,.05)
go('d_n width ~ (2/|n|)^1',{},sds=S5,sdp=1.0); go('d_n width ~ (2/|n|)^2',{},sds=S5,sdp=2.0); go('d_n nearly free (sd=0.1)',{},sds=(.1,)); go('no d_n (sd=0)',{},sds=(1e-6,)); go('k^w,cubic,d_n: w=1.0 (k^2 kept)',{},w=1.0); go('k^w,cubic,d_n: w=1.3 (k^2 kept)',{},w=1.3); go('k<=0.8, |n|<=4',dict(n2max=16.5))
