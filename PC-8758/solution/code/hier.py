#!/usr/bin/env python3
"""alpha with the size of the isotropic correction terms learned from the spread over many models (hierarchical fit), instead of a fixed prior.
 Same model as protocol.py; the prior widths tau_w (k^w) and tau_s (additional slow term k^p) are parameters with a flat prior on a grid; weights = restricted likelihood of all data; result = average over the grid.
 env KAPPA (default 0): the amplitudes of one term in the models are mu + delta_m with delta_m ~ N(0,tau^2), mu ~ N(0,(KAPPA tau)^2): KAPPA > 0 allows a part that is equal in all models (invisible in model comparisons).
 usage: hier.py D models Lmin kmax p[,p2..] [L-list] [alpha_ref]   (p = exponent of the slow term)"""
import sys,os,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); ps=[float(v) for v in sys.argv[5].split(',')]; SZ=[int(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 and sys.argv[6] else [8,12,16,24,32,48,64,96,128,192,256]; ref=float(sys.argv[7]) if len(sys.argv)>7 else 1/D
X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); TW=[.02,.05,.1,.15,.2,.3]; TS=[0,.02,.05,.08,.12,.17,.23,.3,.4]; SD=(.005,.01,.015,.02,.03); KP=float(os.environ.get('KAPPA','0'))
def T_(t,tau): return [f'{t}~{tau}']+([f'M{t}~{KP*tau}'] if KP>0 else [])
print(f'd={D} models {F.ms} L={sorted({r[0][1] for r in R})} k<={km} rows={len(R)} reference {ref:.4f} kappa={KP}',flush=True)
def gw(T): T=np.array(T,float); g=np.gradient(T); return g/g.sum() # flat prior in tau on an uneven grid
def summ(V,W): W=W/W.sum(); a=(W*V[...,0]).sum(); return a,np.sqrt((W*(V[...,1]**2+(V[...,0]-a)**2)).sum()),W
for p in ps:
    V=np.zeros((len(TW),len(TS),4))
    for i,tw in enumerate(TW):
        for j,ts in enumerate(TS):
            o=F.run(['i2','i4~.05','cw','c4~.3']+T_('iw',tw)+(T_(f'i{p}',ts) if ts else []),sds=SD); V[i,j]=o['alpha'],o['err'],o['reml'],o['c2']
    r=V[...,2]-V[...,2].min(); W=np.exp(-r/2)*gw(TW)[:,None]*gw(TS)[None]
    a,e,Wn=summ(V,W); i0=int(V[:,0,2].argmin()); a0,e0,_=summ(V[:,:1],np.exp(-(V[:,:1,2]-V[:,0,2].min())/2)*gw(TW)[:,None])
    print(f'slow term k^{p}: alpha={a:.4f}({e:.4f}) (alpha-ref)/err={(a-ref)/e:+.1f} | without slow term, tau_w averaged: {a0:.4f}({e0:.4f})')
    print('   tau_s      '+' '.join(f'{t:8.2f}' for t in TS)); print('   weight     '+' '.join(f'{v:8.3f}' for v in Wn.sum(0))); m=r.min(0); print('   -2lnREML   '+' '.join(f'{v:8.2f}' for v in m)); b=r.argmin(0); print('   alpha      '+' '.join(f'{V[b[j],j,0]:8.4f}' for j in range(len(TS)))); print('   err        '+' '.join(f'{V[b[j],j,1]:8.4f}' for j in range(len(TS))))
    print('   tau_w      '+' '.join(f'{t:8.2f}' for t in TW)); print('   weight     '+' '.join(f'{v:8.3f}' for v in Wn.sum(1)),flush=True)
