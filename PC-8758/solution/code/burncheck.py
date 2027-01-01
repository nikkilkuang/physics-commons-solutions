#!/usr/bin/env python3
"""is the discarded start-up phase long enough? For every production set: mean relative deviation of the powers P_n (all modes with |n|^2 <= n2max, weighted with their statistical weight) in the first and in the last part of each run from the mean of the run set;
 the error comes from the scatter between runs (or replicas when there are fewer than 6 runs), so correlations between modes are included. usage: burncheck.py nparts n2max D:m:L [...]"""
import sys,glob,re,numpy as np
sys.path.insert(0,'./src'); from rd import read
nt=int(sys.argv[1]); n2=int(sys.argv[2]); tot=[]
print(f'{nt} parts, |n|^2 <= {n2}'); print('| set | runs x replicas | part / L^z | first part, % | second part, % | last part, % | first part of w2, % |'); print('|---|---|---|---|---|---|---|')
for a in sys.argv[3:]:
    D,m,L=a.split(':'); D=int(D); L=int(L); F=sorted(glob.glob(f'./data/d{D}/d{D}m{m}_L{L}_b[0-9]*.bin')); X=[]; ev=0; ln=[]; seeds=[]
    for f in F:
        d,c,A=read(f); ev=int(d['every']); n=len(A)//nt
        if n<1: continue
        ix=[i for i,x in enumerate(c) if x[0]=='P' and sum(int(v)**2 for v in x[1:].split('.'))<=n2]; iw=c.index('w2'); q=np.array([A[i*n:(i+1)*n][:,:,ix+[iw]].mean(0) for i in range(nt)]); ln.append(n) # part, replica, quantity
        X.append(q)
    R=sum(q.shape[1] for q in X); U=[q.mean(1) for q in X] if len(X)>=6 else [q[:,r] for q in X for r in range(q.shape[1])]; U=np.array(U); mu=U.mean((0,1)); Y=U/mu-1; e2=Y[:,:,:-1].var((0,1)); w=1/e2; w/=w.sum(); Z=(Y[:,:,:-1]*w).sum(-1); k=len(Z); z=Z-Z.mean(1,keepdims=True)*0
    s=lambda i:(100*z[:,i].mean(),100*z[:,i].std(ddof=1)/np.sqrt(k)); W=Y[:,:,-1]; f=s(0); tot.append((f[0],f[1],a)); g=(100*W[:,0].mean(),100*W[:,0].std(ddof=1)/np.sqrt(k))
    print(f"| {a} | {len(X)} x {X[0].shape[1]} | {np.mean(ln)*ev/L**(2-1/D):.1f} | "+' | '.join(f'{v:+.2f}({e:.2f})' for v,e in (s(0),s(1),s(nt-1)))+f' | {g[0]:+.2f}({g[1]:.2f}) |',flush=True)
v=np.array([t[0]/t[1] for t in tot]); print(f'first part: mean deviation in errors {v.mean():+.2f} +- {1/np.sqrt(len(v)):.2f}, chi2 {np.sum(v**2):.1f}/{len(v)}')
