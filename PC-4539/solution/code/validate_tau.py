"""tau_alpha(T) at s=0 (scalar model, L=64) for the two rejected readings of the kernel, (b) 'OB' and (c) 'sym' of solution.md 1.1, against the data digitised from Fig. 1(b) of arXiv:2209.08861.  usage: validate_tau.py [nproc]"""
import numpy as np, epm, sys, os, time, json
from multiprocessing import Pool
ref={0.1:8.713,0.06:28.91,0.04:114.3,0.03:427.7,0.025:1225,0.02:5776,0.018:1.448e4,0.015:8.428e4,0.013:4.413e5}
def job(a):
    T,var,L,nor,seed=a
    rng=np.random.default_rng(seed); s=epm.init_sigma(L,rng); N=L*L
    epm.run_ev(L,T,s,int(rng.integers(1<<62)),60*N,var)           # equilibration: 60 events per site
    t0=ref[T]; tg=t0*np.linspace(0.02,3.0,150); P=[]; ev=[]
    for o in range(nor):
        n,p,ce=epm.run_pers(L,T,s,int(rng.integers(1<<62)),tg,var); P.append(p); ev.append(n/(tg[-1]*N))
    P=np.array(P); m=P.mean(0); tau=np.interp(0.5,m[::-1],tg[::-1]); ts=[np.interp(0.5,q.mean(0)[::-1],tg[::-1]) for q in np.array_split(P,8)]
    chi=N*P.var(0); return T,var,tau,np.std(ts)/np.sqrt(8),np.mean(ev),chi.max(),tg[chi.argmax()]/tau
if __name__=='__main__':
    t0=time.time(); jobs=[(T,v,64,48,i+100*j) for i,T in enumerate(ref) for j,v in enumerate(('OB','sym'))]
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 16) as p: R=p.map(job,jobs,chunksize=1)
    print('T      variant tau      err     ref      ratio   k(0)       k*tau  chi4*  t*/tau')
    for r in sorted(R,key=lambda r:(r[1],-r[0])): print('%.3f %5s %9.4g %8.2g %9.4g %6.3f %9.3e %6.3f %6.1f %5.2f'%(r[0],r[1],r[2],r[3],ref[r[0]],r[2]/ref[r[0]],r[4],r[4]*r[2],r[5],r[6]))
    json.dump(R,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/validate_tau.json'),'w')); print('%.1fs'%(time.time()-t0))
