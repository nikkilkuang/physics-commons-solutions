#!/usr/bin/env python3
"""omega free: primary fit (terms, window and sizes of protocol.py) repeated for fixed correction exponents w on a grid; restricted likelihood profile and the likelihood-weighted alpha.
 also the fit with completely free n-dependent corrections (sd large). usage: omega_scan.py D [models] [L-list] [kmax] [Lmin]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit,fmt
D=int(sys.argv[1]); ms=(sys.argv[2] if len(sys.argv)>2 else '1,0').split(','); SZ=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 and sys.argv[3] else [8,12,16,24,32,48,64,96,128,192]; KM=float(sys.argv[4]) if len(sys.argv)>4 else 0.8; LM=int(sys.argv[5]) if len(sys.argv)>5 else {2:32,3:24,4:24,5:16,6:12}[D]
X=Data(D,ms,SZ); R=X.select(kmax=KM,Lmin=LM); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; out=[]
print('sets',sorted({r[0] for r in R}),'rows',len(R))
for lab,terms,sds in (('primary terms',PT,(.005,.01,.015,.02,.03)),('primary terms, iw flat-ish (prior 1)',['i2','i4~.05','cw','c4~.3','iw~1'],(.005,.01,.015,.02,.03)),('free n-dependence (sd=0.3)',PT,(.3,))):
    print(lab); ws=[.4,.6,.8,1.0,1.2,1.4,1.6,1.8,2.0001,2.4,2.8]; A=[]
    for w in ws:
        o=Fit(X,R).run(terms,w=w,sds=sds,a0=0.95/D); A.append((w,o['alpha'],o['err'],o['reml'],o['c2'],o['nd'],o['sd']))
    A=np.array(A); r=A[:,3]-A[:,3].min(); p=np.exp(-r/2); p/=p.sum(); mean=(p*A[:,1]).sum(); sd=np.sqrt((p*(A[:,2]**2+(A[:,1]-mean)**2)).sum())
    for a,q,pp in zip(A,r,p): print(('   w=%.1f alpha=%.4f(%.4f) dREML=%.1f weight %.2f chi2/ndf=%.0f/%d sd=%.3f'%(a[0],a[1],a[2],q,pp,a[4],a[5],a[6])) if len(sds)>1 else ('   w=%.1f alpha=%.4f(%.4f) chi2/ndf=%.0f/%d sd=%.3f'%(a[0],a[1],a[2],a[4],a[5],a[6])))
    if len(sds)==1: print('   (no average over w: with a fixed large width of d_n the restricted likelihoods of different w are not comparable)'); continue
    print('   averaged over w with REML weights: alpha = %.4f +- %.4f ; mean w = %.2f +- %.2f'%(mean,sd,(p*A[:,0]).sum(),np.sqrt((p*A[:,0]**2).sum()-(p*A[:,0]).sum()**2)))
