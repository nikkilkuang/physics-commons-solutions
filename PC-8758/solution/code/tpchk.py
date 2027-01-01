#!/usr/bin/env python3
"""quick look at tpoly output: means with errors, ratios to t00 with paired errors. usage: tpchk.py PREFIX(with %s) nskip-fraction cols"""
import sys,numpy as np; sys.path.insert(0,'./src'); from ana import read
pre,sk,cols=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(','); X={}
tags=sys.argv[4].split(',') if len(sys.argv)>4 else ['t00','t05','t10','t15']
for t in tags:
    d,c,a=read(pre%t); n=a.shape[0]; a=a[int(sk*n):]; n=a.shape[0]; nb=min(40,max(4,n//20)); k=[c.index(x) for x in cols]; X[t]=a[:n//nb*nb][:,:,k].reshape(nb,n//nb,-1,len(k)).mean(1).reshape(-1,len(k)); b=X[t]; print(t,n,nb,' '.join(f'{x}={m:.5f}({e:.5f})' for x,m,e in zip(cols,b.mean(0),b.std(0,ddof=1)/len(b)**.5)))
for t in tags[1:]:
    r=np.log(X[t].mean(0)/X[tags[0]].mean(0)); J=(X[t].sum(0)-X[t])/(X[tags[0]].sum(0)-X[tags[0]]); n=len(J); J=np.log(J); e=((n-1)/n*((J-J.mean(0))**2).sum(0))**.5; e1=np.hypot(X[t].std(0,ddof=1)/X[t].mean(0),X[tags[0]].std(0,ddof=1)/X[tags[0]].mean(0))/n**.5; print('ln',t,'/',tags[0],' '.join(f'{x}={m:+.4f}({q:.4f}; unpaired {abs(u):.4f})' for x,m,q,u in zip(cols,r,e,e1)))
