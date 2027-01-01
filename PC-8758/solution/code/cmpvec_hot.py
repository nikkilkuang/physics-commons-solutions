#!/usr/bin/env python3
"""comparison of the independent simulator (vecsim) with the production data, second version of cmpvec_cov.py: the covariance of the mean of the independent runs is taken from their own replicas (not: production correlations times replica errors,
 which misjudges nearly degenerate combinations such as w2 against w4 when a replica error is 10 % off). chi2 = d^T (S_a/n_a + S_b/n_b)^-1 d, F test of Hotelling with the smaller number of degrees of freedom. usage: cmpvec_hot.py D m L file.."""
import sys,numpy as np; sys.path.insert(0,'./src'); from rd import read
from scipy.stats import f as FD
D,m,L=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]); A=[]
for f in sys.argv[4:]: d,c,a=read(f); A.append(a.mean(0))
A=np.concatenate(A); z=np.load(f'./data/red/d{D}m{m}_L{L}.npz'); c2=[str(x) for x in z['cols']]; B=z['B']; W=z['W']
for lab,sel in (('mode powers',lambda x:x[0]=='P'),('w2, w3, w4',lambda x:x in ('w2','w3','w4')),('w2, w3, w4 and mode powers',lambda x:x[0]=='P' or x in ('w2','w3','w4'))):
    nm=[x for x in c if sel(x) and x in c2]; i=[c.index(x) for x in nm]; j=[c2.index(x) for x in nm]; a=A[:,i]; b=B[:,j]; ma=a.mean(0); mb=(b*W[:,None]).sum(0)/W.sum(); na=len(a); nb=len(W); Ca=np.cov(a.T)/na; Y=W[:,None]*(b-mb); Cb=Y.T@Y*nb/(nb-1)/W.sum()**2
    x=ma-mb; q=x@np.linalg.solve(Ca+Cb,x); p=len(nm); nu=na-1; F=q*(nu-p+1)/(nu*p); e=np.sqrt(np.diag(Ca+Cb)); print(f'd={D} m={m} L={L}: {lab}: {p} observables, {na} replicas: T^2 {q:.1f}, p = {FD.sf(F,p,nu-p+1):.2f}; largest single deviation {abs(x/e).max():.1f}: '+' '.join(f'{n}{v:+.1f}' for n,v in zip(nm,x/e)))
