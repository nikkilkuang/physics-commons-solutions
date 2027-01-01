#!/usr/bin/env python3
"""how well do the data determine the ISOTROPIC correction? The isotropic part is one power k^q with free amplitude per model (no prior), q on a grid, plus k^4 with prior;
 cubic part and d_n with w = 2-2 alpha as in the protocol. Prints alpha(q) and the restricted likelihood of q. Second block: two free isotropic powers k^q and k^2. usage: iso_scan.py D models kmax Lmin [L-list]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); km=float(sys.argv[3]); Lm=int(sys.argv[4]); SZ=[int(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 else [8,12,16,24,32,48,64,96,128,192]; X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); qs=[.5,.75,1.0,1.25,1.5,1.75,2.0001,2.25,2.5,3.0]
def norm(terms,q): # flat amplitudes: remove the trivial dependence of the restricted likelihood on the normalisation of k^q (unit norm over the data points)
    k=np.array([r[3] for r in R]); return 0
for lab,T in (('one isotropic power k^q (flat) + k^4 (prior .05)',lambda q:[f'i{q}','i4~.05','cw','c4~.3']),('k^q (flat) + k^2 (flat) + k^4 (prior .05)',lambda q:[f'i{q}','i2','i4~.05','cw','c4~.3']),('k^q (prior 0.3) + k^2 (flat) + k^4 (prior .05)',lambda q:[f'i{q}~.3','i2','i4~.05','cw','c4~.3'])):
    print(f'd={D} k<={km} L>={Lm} rows={len(R)}: {lab}'); A=[]
    for q in qs:
        if 'i2' in T(q) and abs(q-2)<.01: continue
        F=Fit(X,R); o=F.run(T(q)); 
        # profile likelihood (marginal over the Gaussian parts, maximised over the flat ones): -2 ln L = c2 + ln det(marginal covariance)
        k=np.array([r[3] for r in R]); fl=f'i{q}' if f'i{q}' in T(q) else None; jac=2*len(ms)*np.log(np.sqrt(np.mean(k**(2*float(q))))) if fl else 0.0
        A.append((q,o['alpha'],o['err'],o['reml']-jac,o['c2'],o['nd'],o['sd'],[ (v,e) for n,v,e in zip(o['nm'],o['p'],o['e']) if n.startswith(f'i{q}')]))
    r=np.array([a[3] for a in A]); w=np.exp(-(r-r.min())/2); w/=w.sum(); al=np.array([a[1] for a in A]); er=np.array([a[2] for a in A]); m=(w*al).sum()
    for a,x,y in zip(A,r-r.min(),w): print(f"   q={a[0]:.2f} alpha={a[1]:.4f}({a[2]:.4f}) d(-2lnL)={x:5.1f} weight={y:.2f} chi2/ndf={a[4]:.0f}/{a[5]} amplitudes "+' '.join(f'{v:+.3f}({e:.3f})' for v,e in a[7]))
    print(f'   averaged over q: alpha={m:.4f} +- {np.sqrt((w*(er**2+(al-m)**2)).sum()):.4f}; q={(w*np.array([a[0] for a in A])).sum():.2f} +- {np.sqrt((w*np.array([a[0] for a in A])**2).sum()-(w*np.array([a[0] for a in A])).sum()**2):.2f}')
