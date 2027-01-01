#!/usr/bin/env python3
"""relaxation check: integrated autocorrelation time of low-mode powers in units of L^z (z=2-1/d) and drift between the first and the last quarter of the records. usage: relax.py D m L [pattern]"""
import sys,glob,re,numpy as np
sys.path.insert(0,'./src'); from rd import read; from ana import clusters
D=int(sys.argv[1]); m=sys.argv[2]; L=int(sys.argv[3]); pat=sys.argv[4] if len(sys.argv)>4 else 'b*'
F=sorted(glob.glob(f'./data/d{D}/d{D}m{m}_L{L}_{pat}.bin')); jobs=open('./data/jobs.txt').read(); ev=burn=None
A=[];S=[]
for f in F:
    d,c,a=read(f); A.append(a); S.append(int(d['seed']))
    q=re.search(rf'-burn (\d+) .*-every (\d+) .*{re.escape(f.split("/")[-1])}',jobs)
    if q: burn,ev=int(q.group(1)),int(q.group(2))
n=min(a.shape[0] for a in A); lab=clusters(S); X=np.concatenate([np.mean([a[:n] for a,q in zip(A,lab) if q==l],0) if lab.count(l)>1 else [a[:n] for a,q in zip(A,lab) if q==l][0] for l in sorted(set(lab))],1); Lz=L**(2-1/D)
print(f'd={D} m={m} L={L}: {len(F)} files, {n} records x {X.shape[1]} replicas, every {ev} sweeps = {ev/Lz:.2f} L^z, burn-in {burn} = {burn/Lz:.2f} L^z, length per replica {n*ev/Lz:.0f} L^z')
for name in ['P'+'.'.join(['1']+['0']*(D-1)),'P'+'.'.join(['1','1']+['0']*(D-2)),'P'+'.'.join(['2']+['0']*(D-1)),'P'+'.'.join(['2','1','1']+['0']*(D-3)),'w2']:
    if name not in c: continue
    x=X[:,:,c.index(name)]; mu=x.mean(); y=x-mu; v=(y*y).mean(); r=[]; t=1; tau=0.5
    while t<n//4 and t<200:
        rho=(y[:-t]*y[t:]).mean()/v; tau+=rho; r.append(rho)
        if t>6*tau: break
        t+=1
    q=max(1,n//4); a=x[:q].mean(0); b=x[-q:].mean(0); dd=(a-b).mean()/mu; e=(a-b).std(ddof=1)/np.sqrt(x.shape[1])/mu; f8=max(1,n//16); a8=x[:f8].mean(0); e8=a8.std(ddof=1)/np.sqrt(x.shape[1])/mu
    print(f'   {name}: tau_int={tau*ev/Lz:.3f} L^z, rho(1)={r[0]:.3f}, first quarter - last quarter = {100*dd:+.2f}({100*e:.2f}) %, first {f8} records - mean = {100*(a8.mean()/mu-1):+.2f}({100*e8:.2f}) %')
