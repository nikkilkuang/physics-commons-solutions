#!/usr/bin/env python3
"""comparison of the independent simulator (vecsim) with the production data including the correlations between the mode powers: chi2 = d^T C^-1 d with the correlation matrix of the production blocks. usage: cmpvec_cov.py D m L file.."""
import sys,numpy as np; sys.path.insert(0,'./src'); from rd import read
from scipy.stats import chi2 as X2
D,m,L=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]); A=[]
for f in sys.argv[4:]: d,c,a=read(f); A.append(a.mean(0)) # one value per replica (independent)
A=np.concatenate(A); z=np.load(f'./data/red/d{D}m{m}_L{L}.npz'); c2=[str(x) for x in z['cols']]; B=z['B'];W=z['W']
for lab,sel in (('mode powers',lambda x:x[0]=='P'),('w2, w3, w4 and mode powers',lambda x:x[0]=='P' or x in ('w2','w3','w4'))):
    nm=[x for x in c if sel(x) and x in c2]; i=[c.index(x) for x in nm]; j=[c2.index(x) for x in nm]; a=A[:,i]; b=B[:,j]; ma=a.mean(0); mb=(b*W[:,None]).sum(0)/W.sum(); ea=a.std(0,ddof=1)/len(a)**.5; eb=np.sqrt(((W[:,None]*(b-mb))**2).sum(0)*len(W)/(len(W)-1))/W.sum()
    R=np.corrcoef(b.T); Ra=np.corrcoef(a.T); e=np.hypot(ea,eb); C=R*np.outer(ea,ea)+R*np.outer(eb,eb); x=ma-mb; q=x@np.linalg.solve(C,x); print(f'd={D} m={m} L={L}: {lab}: {len(nm)} observables, {len(a)} replicas; chi2 without correlations {((x/e)**2).sum():.1f}, with {q:.1f} (p = {X2.sf(q,len(nm)):.2f}); largest single deviation {abs(x/e).max():.1f}; mean relative deviation of the powers {100*np.average([(ma/mb-1)[k] for k in range(len(nm)) if nm[k][0]=="P"],weights=[(mb/e)[k]**2 for k in range(len(nm)) if nm[k][0]=="P"]):+.3f} %')
