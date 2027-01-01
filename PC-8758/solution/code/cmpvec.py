#!/usr/bin/env python3
"""compare all common columns of vecsim runs with the reduced production data. usage: cmpvec.py D m L file.."""
import sys,numpy as np
sys.path.insert(0,'./src'); from rd import read
D,m,L=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]); A=[];w=[]
for f in sys.argv[4:]:
    d,c,a=read(f); A.append(a.mean(0)); w+= [a.shape[0]]*a.shape[1]; T=(a[-1,0,1]-a[0,0,1])
A=np.concatenate(A); w=np.array(w,float); mu=(A*w[:,None]).sum(0)/w.sum(); n=len(w); e=np.sqrt(((w[:,None]*(A-mu))**2).sum(0)*n/(n-1))/w.sum()
z=np.load(f'./data/red/d{D}m{m}_L{L}.npz'); c2=[str(x) for x in z['cols']]; B=z['B'];W=z['W']; mu2=(B*W[:,None]).sum(0)/W.sum(); n2=len(W); e2=np.sqrt(((W[:,None]*(B-mu2))**2).sum(0)*n2/(n2-1))/W.sum(); s=[];show=[]
for x in c:
    if x in ('t','h') or x not in c2: continue
    i,j=c.index(x),c2.index(x); r=mu[i]/mu2[j]-1; er=np.hypot(e[i]/mu[i],e2[j]/mu2[j]); s.append(r/er); show.append(f'{x}:{100*r:+.2f}({100*abs(er):.2f})%')
s=np.array(s); print(f'd={D} m={m} L={L}: {len(s)} observables, chi2={np.sum(s**2):.1f} (correlated), max |dev| {np.abs(s).max():.1f} sigma; '+' '.join(show[:8]))
