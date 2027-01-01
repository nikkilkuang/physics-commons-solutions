"""Random-start search for horizons with e=1 on S^3 invariant under K=d/dphi1 and the rotations phi2 -> phi2+2pi/m.  usage: run_search.py seconds tag [seed [processes]]   (14 jobs of the given number of seconds)
Classes of the converged solutions: D = volume 16 pi^2 (relative 1e-3, after refinement 1e-5) AND a second Killing field: br<.05, where br = max |d ln Gamma ^ d ln|K|| (relative; 0 iff Gamma and |K| have the same level sets),
or Gamma constant within 2 per cent (AdS2xS^3).   vol = volume 16 pi^2 after refinement but br>=.05 (the volume alone does not separate D from branches that leave D).   cand = other volume.   bad = no convergence after refinement."""
import os,sys,time,pickle
from multiprocessing import get_context
def inD(I,tol): return abs(I['vol']-1)<tol and (I['br']<.05 or I['G'][1]/I['G'][0]<1.02)
def work(a):
    seed,m,dy,T=a
    cpu=sorted(os.sched_getaffinity(0)); os.sched_setaffinity(0,{cpu[seed%len(cpu)]})      # one CPU per process, before jax is imported
    from zsearch import Disc,np
    D=Disc(9,4,m,dy=dy); D2=Disc(14,7,m,dy=dy); rng=np.random.default_rng(seed); t0=time.time(); st=dict(n=0,conv=0,D=0,D_refined=0,vol=0,cand=0,bad=0); C=[]
    while time.time()-t0<T:
        amp=np.exp(rng.uniform(np.log(.1),np.log(3))); dec=rng.uniform(.5,2)
        u=(rng.normal(size=(D.nf,D.n))*amp/np.array([(1+l[0]+l[1])**dec for l in D.lab])[None,:]).ravel(); st['n']+=1
        c,f,k=D.solve(u,it=80)
        if not np.isfinite(f) or f>1e-3: continue
        st['conv']+=1; I=D.invariants(c)
        if inD(I,1e-3): st['D']+=1; continue
        c2,f2,k2=D2.solve(D.convert(c,D2),it=60)
        if not np.isfinite(f2) or f2>max(1e-6,.05*f): st['bad']+=1; C.append(('bad',m,dy,f,f2,I,c)); continue
        I2=D2.invariants(c2)
        if not inD(I2,1e-5): c2,f2,k2=D2.solve(c2,it=200,tol=1e-14,lm0=1e-10); I2=D2.invariants(c2)     # slow convergence along a zero mode of D (e.g. m=3, G+/G-=1.4226)
        if inD(I2,1e-5): st['D_refined']+=1; continue
        k='vol' if abs(I2['vol']-1)<1e-5 else 'cand'; st[k]+=1; C.append((k,m,dy,f,f2,I2,c2))
    return a,st,C
if __name__=='__main__':
    T=float(sys.argv[1]); tag=sys.argv[2]; jobs=[]
    s=int(sys.argv[3]) if len(sys.argv)>3 else 0
    for i,(m,dy) in enumerate([(1,False),(2,False),(3,False),(4,False),(1,True),(2,True),(3,True)]*2): jobs.append((1000*s+i,m,dy,T))
    with get_context('spawn').Pool(int(sys.argv[4]) if len(sys.argv)>4 else 14) as p: R=p.map(work,jobs,chunksize=1)
    tot={}; al={}
    for a,st,C in R:
        k=(a[1],a[2]); d=tot.setdefault(k,dict())
        for q,v in st.items(): d[q]=d.get(q,0)+v; al[q]=al.get(q,0)+v
    for k,v in sorted(tot.items()): print('m=%d dyonic=%s'%k,v)
    print('all',al); cand=[c for r in R for c in r[2]]; pickle.dump(cand,open('cand_%s.pkl'%tag,'wb'))
    for c in sorted(cand,key=lambda c:(c[0],c[5]['vol'])): print(c[0],'m=%d dyonic=%s'%c[1:3],'res %.1e -> %.1e'%(c[3],c[4]),{k:(round(float(v),7) if not isinstance(v,tuple) else tuple(round(x,4) for x in v)) for k,v in c[5].items()})
