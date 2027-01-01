"""Random-start search for horizons with e=1 on S^3 invariant under K=p d/dphi1+q d/dphi2 without fixed points.  usage: run_pq.py seconds tag seed "[(p,q,dyonic),...]" [number of jobs [processes]]
With the environment variable CHIR=1 the same for K=p d/dphi1-q d/dphi2 (other sign of k0).  conv = number of runs that end with |r| <= 0.3; the class bad contains the runs that are not yet decided (see refine.py, continue_undecided.py).
Classes of the converged solutions as in run_search.py: D (volume and second Killing field at the resolution of the search), D_refined (after refinement), vol (volume 16 pi^2, second Killing field not confirmed), cand (other volume), bad."""
import os,sys,time,pickle
from multiprocessing import get_context
def inD(I,tol): return abs(I['vol']-1)<tol and (I['br']<.05 or I['G'][1]/I['G'][0]<1.02)
def work(a):
    seed,p,q,dy,T=a
    cpu=sorted(os.sched_getaffinity(0)); os.sched_setaffinity(0,{cpu[seed%len(cpu)]})      # one CPU per process, before jax is imported
    from pqsearch import PQ,np
    D=PQ(p,q,10,4,dy=dy); D2=PQ(p,q,17,7,dy=dy); rng=np.random.default_rng(seed); t0=time.time(); st=dict(n=0,conv=0,D=0,D_refined=0,vol=0,cand=0,bad=0); C=[]
    while time.time()-t0<T:
        amp=np.exp(rng.uniform(np.log(.1),np.log(2.5))); dec=rng.uniform(.5,2); u=D.start(rng,amp,dec); st['n']+=1
        c,f,k=D.solve(u,it=80,maxamp=400)
        if not np.isfinite(f) or f>.3: continue
        st['conv']+=1; I=D.invariants(c)
        if f<1e-2 and inD(I,1e-3): st['D']+=1; continue
        c2,f2,k2=D2.solve(D.convert(c,D2),it=60,maxamp=400)
        if not np.isfinite(f2) or f2>max(1e-6,.1*f): st['bad']+=1; C.append(('bad',p,q,dy,f,f2,I,c)); continue
        I2=D2.invariants(c2)
        if not inD(I2,1e-4): c2,f2,k2=D2.solve(c2,it=200,tol=1e-14,lm0=1e-10,maxamp=400); I2=D2.invariants(c2)     # slow convergence along a zero mode
        if inD(I2,1e-4): st['D_refined']+=1; continue
        k='vol' if abs(I2['vol']-1)<1e-4 else 'cand'; st[k]+=1; C.append((k,p,q,dy,f,f2,I2,c2))
    return a,st,C
if __name__=='__main__':
    T=float(sys.argv[1]); tag=sys.argv[2]; s=int(sys.argv[3]); L=eval(sys.argv[4]); n=int(sys.argv[5]) if len(sys.argv)>5 else 12
    jobs=[(1000*s+i,)+tuple(L[i%len(L)])+(T,) for i in range(n)]
    with get_context('spawn').Pool(int(sys.argv[6]) if len(sys.argv)>6 else n) as p: R=p.map(work,jobs,chunksize=1)
    tot={}; al={}
    for a,st,C in R:
        d=tot.setdefault(a[1:4],dict())
        for k,v in st.items(): d[k]=d.get(k,0)+v; al[k]=al.get(k,0)+v
    for k,v in sorted(tot.items()): print('(p,q)=(%d,%d) dyonic=%s'%k,v)
    print('all',al); cand=[c for r in R for c in r[2]]; pickle.dump(cand,open('candpq_%s.pkl'%tag,'wb'))
    for c in sorted(cand,key=lambda c:(c[0],c[6]['vol'])): print(c[0],'(p,q)=(%d,%d) dyonic=%s'%c[1:4],'res %.1e -> %.1e'%(c[4],c[5]),{k:(round(float(v),7) if not isinstance(v,tuple) else tuple(round(x,4) for x in v)) for k,v in c[6].items()})
