import sys,glob,numpy as np
sys.path.insert(0,'./src'); from rd import read
F=sys.argv[1:]; A=[read(f) for f in F]; c=A[0][1]; n=min(a[2].shape[0] for a in A); X=np.concatenate([a[2][:n] for a in A],1); print(n,'records',X.shape[1],'replicas')
for nm in c[:12]:
    x=X[:,:,c.index(nm)]; mu=x.mean()
    if abs(mu)<1e-12: continue
    t=np.linspace(-.5,.5,n); sl=(t[:,None]*(x-x.mean(0))).sum(0)/(t*t).sum()/mu; q=n//4; d=(x[:q].mean(0)-x[-q:].mean(0))/mu; print(f'  {nm}: slope over the run {100*sl.mean():+.3f}({100*sl.std(ddof=1)/np.sqrt(len(sl)):.3f}) %, first-last quarter {100*d.mean():+.3f}({100*d.std(ddof=1)/np.sqrt(len(d)):.3f}) %')
