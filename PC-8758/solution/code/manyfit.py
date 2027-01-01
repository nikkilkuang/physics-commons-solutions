#!/usr/bin/env python3
"""joint fit of many models: what the comparison of models does and does not say about a slow isotropic term b_m k^p, b_m = b_0 + g_m. The differences g_m ~ N(0,s^2) are learned (average over s with its likelihood, flat prior on the grid);
 the common part b_0 cannot be seen in any comparison and gets a chosen prior width W. Terms of the protocol: k^2, k^4 (.05), cubic; k^(2-2alpha) with common part (.1) and learned differences. d_n is scaled with the cubic amplitude of each model (gls.Fit.coupling).
 usage: manyfit.py D models Lmin [kmax] ; writes a table to stdout and solution/tables/headline_many_d{D}.json"""
import sys,json,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]) if len(sys.argv)>4 else .8; PUB={4:(.2537,.0008),5:(.232,.007),6:(.197,.008),2:(.3869,.0004),3:(.3135,.0015)}[D]; b=1/D; SD=(.005,.01,.015,.02,.03,.05)
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192]); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; o0=F.run(PT,sds=SD); ds=F.coupling(PT,sds=SD); o1=F.run(PT,sds=SD)
print(f'd={D}, {len(F.ms)} models, L={sorted({r[0][1] for r in R})}, k <= {km}, {len(R)} points; chi2/ndf of the fit with the terms of the protocol: {o0["c2"]:.0f}/{o0["nd"]} with equal d_n (alpha {o0["alpha"]:.4f}({o0["err"]:.4f})), {o1["c2"]:.0f}/{o1["nd"]} with d_n proportional to the cubic amplitude (alpha {o1["alpha"]:.4f}({o1["err"]:.4f}))')
print('relative cubic amplitudes: '+' '.join(f'{m}:{x:.2f}' for m,x in zip(F.ms,ds)))
TW=[.0,.03,.07,.12,.2]; TS=[0,.02,.05,.08,.12,.17,.23,.3]
def trap(T): T=np.array(T,float); w=np.zeros(len(T)); d=np.diff(T); w[:-1]+=d/2; w[1:]+=d/2; return w/w.sum()
J=dict(D=D,models=F.ms,chi2_equal=[round(o0['c2'],1),o0['nd']],chi2_scaled=[round(o1['c2'],1),o1['nd']],alpha_equal=[o0['alpha'],o0['err']],alpha_scaled=[o1['alpha'],o1['err']])
cols=[('0',lambda s:0.),('s',lambda s:s),('2 s',lambda s:2*s),('10 s',lambda s:10*s),('0.1',lambda s:.1),('0.3',lambda s:.3),('1.0',lambda s:1.)]
print(f'| slow term | width of the common part b_0 | alpha({D}) | 95 % limit | published value higher by | -2 ln(evidence) | mean width of the differences | b_0 |'); print('|---|---|---|---|---|---|---|---|')
for p in (1.0,.5):
    e0=None
    for nm,W in cols:
        V=np.zeros((len(TW),len(TS),6))
        for i,tw in enumerate(TW):
            for j,ts in enumerate(TS):
                T=PT[:-1]+['Miw~.1']+([f'iw~{tw}'] if tw else [])+([f'i{p}~{ts}'] if ts else [])+([f'Mi{p}~{W(ts)}'] if W(ts)>0 else []); q=F.run(T,sds=SD); d=dict(zip(q['nm'],zip(q['p'],q['e']))); m=[v for k,v in d.items() if k==f'Mi{p}[all]']; V[i,j]=q['alpha'],q['err'],q['reml'],q['c2'],*(m[0] if m else (0,0))
        w=np.exp(-(V[...,2]-V[...,2].min())/2)*trap(TW)[:,None]*trap(TS)[None]; ev=-2*np.log(w.sum())+V[...,2].min(); w/=w.sum(); A=(w*V[...,0]).sum(); E=np.sqrt((w*(V[...,1]**2+(V[...,0]-A)**2)).sum()); B=(w*V[...,4]).sum(); eB=np.sqrt((w*(V[...,5]**2+(V[...,4]-B)**2)).sum()); e0=ev if e0 is None else e0; s_=(w.sum(0)*TS).sum()
        J[f'k{p}_b{nm.replace(" ","")}']=dict(alpha=round(A,5),err=round(E,5),e3=round(1e3*E),upper95=round(A+1.645*E,4),dev=round((A-b)/E,2),pub_dev=round((PUB[0]-A)/np.hypot(E,PUB[1]),2),ev=round(ev-e0,1),s=round(s_,3),b0=round(B,3),eb0=round(eB,3),chi2=round((w*V[...,3]).sum(),1)); print(f'| k^{p:g} | {nm} | {A:.4f}({E:.4f}) | {A+1.645*E:.3f} | {(PUB[0]-A)/np.hypot(E,PUB[1]):.1f} errors | {ev-e0:+.1f} | {s_:.3f} | {B:+.3f}({eB:.3f}) |',flush=True)
json.dump(J,open(f'./solution/tables/headline_many_d{D}.json','w'),indent=1)
