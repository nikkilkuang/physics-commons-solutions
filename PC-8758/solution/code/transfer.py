#!/usr/bin/env python3
"""is the isotropic correction the same function of k at d=2 (alpha known) and at d=D? For every single power k^p: deviation of the fitted alpha from the known value at d=2, with the errors of the data of dimension D,
 and the fitted alpha at d=D minus this deviation. If the isotropic corrections of both models were the same functions of k in both dimensions, the last column would not depend on p.
 usage: transfer.py D models Lmin Lmax [alpha2]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); La,Lb=int(sys.argv[3]),int(sys.argv[4]); a2=float(sys.argv[5]) if len(sys.argv)>5 else .3869; SZ=[8,12,16,24,32,48,64,96,128,192,256]; SD=(.0005,.001,.002,.005,.01,.015,.02,.03,.05,.07)
Y=Data(D,ms,SZ); X=Data(2,ms,SZ)
for q in list(X.sets):
    if q not in Y.sets: del X.sets[q]; continue
    n2=Y.n2[Y.idx[q]]; u=np.unique(n2); le=np.array([np.log(Y.e[q][n2==v]).mean() for v in u]); X.e[q]=np.exp(np.interp(np.log(X.n2[X.idx[q]]),np.log(u),le))
RX=X.select(kmax=.8,Lmin=La,Lmax=Lb); RY=Y.select(kmax=.8,Lmin=La,Lmax=Lb); FX,FY=Fit(X,RX),Fit(Y,RY); print(f'd=2 ({len(RX)} points) and d={D} ({len(RY)} points), models {ms}, sizes d=2: {sorted({r[0][1] for r in RX})}, d={D}: {sorted({r[0][1] for r in RY})}')
print(f'| isotropic term | alpha(2) - {a2} | chi^2/ndf | alpha({D}) | chi^2/ndf | alpha({D}) minus the deviation at d = 2 | amplitudes at d = 2: m = 0; m = 1 | at d = {D}: m = 0; m = 1 |\n|---|---|---|---|---|---|---|---|')
for ex,lab in ((['c4~.3'],'k^{p}'),(['i4~.05','c4~.3'],'k^{p} and k^4 (prior 0.05)')):
    for p in (1.0,1.07,1.2,1.4,1.6,1.8,2.0):
        o=[F.run([f'i{p}','cw']+ex,sds=SD) for F in (FX,FY)]; f=lambda q,m: (lambda i: f"{q['p'][i]:+.3f}({q['e'][i]:.3f})")(q['nm'].index(f'i{p}[{m}]')); g=lambda q: '; '.join(f(q,m) for m in ('0','1') if m in ms); print(f"| {lab.format(p=p)} | {o[0]['alpha']-a2:+.4f}({o[0]['err']:.4f}) | {o[0]['c2']:.0f}/{o[0]['nd']} | {o[1]['alpha']:.4f}({o[1]['err']:.4f}) | {o[1]['c2']:.0f}/{o[1]['nd']} | {o[1]['alpha']-o[0]['alpha']+a2:.4f} | {g(o[0])} | {g(o[1])} |",flush=True)
