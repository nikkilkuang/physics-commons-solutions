#!/usr/bin/env python3
"""amplitude of an additional slow isotropic term c_m k^p next to the protocol terms, measured in every dimension: the total amplitude per model, i.e. including a part that is common to all models.
 (1) alpha free; (2) alpha = known value with its error (d = 2, 3), where the L dependence at fixed n is an extra constraint. errors are multiplied by sqrt(chi2/ndf) if that is above 1.
 usage: slowdim.py D:Lmin:known:err:p1,p2,.. ...   (known = 0: only (1)); dimensions without enough data are skipped"""
import sys,os,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; ms=['1','0']
print('| d | L | alpha | extra term | c, m = 0 | c, m = 1 | c k^p at k = 0.5, m = 0; m = 1 | alpha of the fit | chi^2 with; without the term |'); print('|---|---|---|---|---|---|---|---|---|')
for a in sys.argv[1:]:
    q=a.split(':'); D,Lm=int(q[0]),int(q[1]); a0,e0=float(q[2]),float(q[3]); P=q[4].split(',')
    if not all(sum(os.path.exists(f'./data/red/d{D}m{m}_L{L}.npz') for L in (12,16,24,32,48,64,96,128))>2 for m in ms): continue
    X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); R=X.select(kmax=.8,Lmin=Lm)
    if len({r[0][0] for r in R})<len(ms) or len({r[0][1] for r in R})<3: continue
    F=Fit(X,R); Ls=sorted({int(r[0][1]) for r in R})
    def out(o,o0,lab,al,p):
        d=dict(zip(o['nm'],zip(o['p'],o['e']))); f=np.sqrt(max(1,o['c2']/o['nd'])); c=[(d[f'i{p}[{m}]'][0],d[f'i{p}[{m}]'][1]*f) for m in ('0','1')]; h=.5**float(p)
        print(f"| {D} | {Ls[0]}-{Ls[-1]} | {lab} | k^{p} | "+' | '.join(f'{v:+.3f}({e:.3f})' for v,e in c)+' | '+'; '.join(f'{v*h:+.3f}({e*h:.3f})' for v,e in c)+f" | {al+o['p'][0]:.4f}({o['e'][0]*f:.4f}) | {o['c2']:.0f}; {o0['c2']:.0f} ({o0['nd']} d.o.f.) |",flush=True)
    o0=F.run(PT,sds=SD)
    for p in P: out(F.run(PT+[f'i{p}'],sds=SD),o0,'free',0.0,p)
    if a0>0: # known alpha: subtract it, prior width e0 on the difference
        y=F.yw.copy(); F.yw=y-F.Q@(2*a0*np.log(F.L/16)); w=2-2*a0; asm=F.assemble
        def A(terms,ww): Z,nm,pr=asm(terms,ww); pr=pr.copy(); pr[0]=e0; return Z,nm,pr
        F.assemble=A; o0=F.run(PT,w=w,sds=SD)
        for p in P: out(F.run(PT+[f'i{p}'],w=w,sds=SD),o0,f'{a0:g}({e0*1e4:.0f})',a0,p)
        F.yw=y; F.assemble=asm
