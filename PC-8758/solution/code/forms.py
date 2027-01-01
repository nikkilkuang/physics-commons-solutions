#!/usr/bin/env python3
"""dependence of alpha on the form of the ISOTROPIC correction; everything else (cubic terms, d_n, window) as in the protocol. (Table suggested by the M2 referee, reviews/m2_work/table1.py; own implementation.)
 dREML: -2 ln(restricted likelihood) relative to the protocol form, flat columns normalised to unit rms. If a reference alpha is given (d=2, 3) the deviation from it is printed.
 env ERRLIKE=5: the errors of the data are replaced by those of the d=5 data at the same L, model and |n| (used at d=2: is the form right when the data are weighted as at d=5? test proposed by the second M2 referee).
 usage: forms.py D models Lmin kmax [L-list] [alpha_ref] [Lmax]"""
import sys,os,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
from scipy.stats import chi2
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); SZ=[int(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 and sys.argv[5] else [8,12,16,24,32,48,64,96,128,192,256]; ref=float(sys.argv[6]) if len(sys.argv)>6 and float(sys.argv[6])>0 else None; Lx=int(sys.argv[7]) if len(sys.argv)>7 else 10**9
X=Data(D,ms,SZ)
if os.environ.get('ERRLIKE'):
    Y=Data(int(os.environ['ERRLIKE']),ms,SZ)
    for q in list(X.sets):
        if q not in Y.sets: del X.sets[q]; continue
        n2=Y.n2[Y.idx[q]]; u=np.unique(n2); le=np.array([np.log(Y.e[q][n2==v]).mean() for v in u]); X.e[q]=np.exp(np.interp(np.log(X.n2[X.idx[q]]),np.log(u),le))
R=X.select(kmax=km,Lmin=Lm,Lmax=Lx); F=Fit(X,R); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.0005,.001,.002,.005,.01,.015,.02,.03,.05,.07,.1,.14); base=['cw','c4~.3']
def norm(o,T): # Jacobian of flat columns
    flat={t for t in T if '~' not in t}; s=0
    for n in o['nm']:
        t,_,m=n.partition('['); 
        if t in flat: c=F.basis(t,o['w'])[F.mi==F.ms.index(m[:-1])]; s+=np.log(np.mean(c**2))
    return s
def run(T,**kw): o=F.run(T,sds=SD,**kw); o['rn']=o['reml']-norm(o,T); return o
p0=run(PT); print(f'd={D} models {ms} L={sorted({r[0][1] for r in R})} k<={km} rows={len(R)}'); print('| isotropic part | alpha | chi2/ndf (p) | dREML | '+('deviation from %.4f' % ref if ref else 'alpha - 1/d in errors')+' | amplitudes |'); print('|---|---|---|---|---|---|')
def row(lab,T,**kw):
    o=run(T,**kw); a,e=o['alpha'],o['err']; am=' '.join(f'{n}={v:+.3f}({q:.3f})' for n,v,q in zip(o['nm'],o['p'],o['e']) if n[0]=='i'); print(f"| {lab} | {a:.4f}({e:.4f}) | {o['c2']:.0f}/{o['nd']} ({chi2.sf(o['c2'],o['nd']):.2f}) | {o['rn']-p0['rn']:+.1f} | "+(f'{a-ref:+.4f}({e:.4f})' if ref else f'{(a-1/D)/e:+.1f}')+f' | {am} |',flush=True); return o
row('protocol: k^2, k^4 (.05), k^w (.1)',PT); row('k^2, k^4 (.05), k^w free',['i2','i4~.05','iw']+base); row('protocol + k^1 (prior .1)',PT+['i1~.1']); row('protocol + k^1 (prior .3)',PT+['i1~.3']); row('protocol + k^1 (.3) + k^.5 (.3)',PT+['i1~.3','i0.5~.3']); row('k^2 only',['i2']+base); row('k^w only, w=2-2alpha',['iw']+base); row('k^1.07 only (published omega)',['i1.07']+base); row('w=1.07 in every term, no k^2',['iw']+base,w=1.07)
qs=np.round(np.arange(.5,3.01,.1),2)
for ex,lab in (([],'one power k^q, q free'),(['i4~.05'],'one power k^q, q free, + k^4 (.05)')):
    O=[run([f'i{q}']+base+ex) for q in qs]; r=np.array([o['rn'] for o in O]); w=np.exp(-(r-r.min())/2); w/=w.sum(); a=np.array([o['alpha'] for o in O]); e=np.array([o['err'] for o in O]); m=(w*a).sum(); s=np.sqrt((w*(e**2+(a-m)**2)).sum()); i=int(r.argmin()); qm=(w*qs).sum(); print(f"| {lab}: q={qm:.2f}({np.sqrt((w*(qs-qm)**2).sum()):.2f}), best {qs[i]} | {m:.4f}({s:.4f}) | {O[i]['c2']:.0f}/{O[i]['nd']} ({chi2.sf(O[i]['c2'],O[i]['nd']):.2f}) | {r[i]-p0['rn']:+.1f} | "+(f'{m-ref:+.4f}({s:.4f})' if ref else f'{(m-1/D)/s:+.1f}')+' | |')
