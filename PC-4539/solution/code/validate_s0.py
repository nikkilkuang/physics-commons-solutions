"""Validation at s=0: tau_alpha(T) (persistence = 1/2) of the scalar model, L=64, against Fig. 1(b) of arXiv:2209.08861
(vector figure digitised with a script of the run's working folder, not included; same model as App. A.1 of arXiv:2305.00219).  usage: validate_s0.py out.json L nor"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm
from multiprocessing import Pool
ref={0.1:8.713,0.06:28.91,0.04:114.3,0.03:427.7,0.025:1225,0.02:5776,0.018:1.448e4,0.015:8.428e4,0.013:4.413e5}
def job(a):
    T,L,seed,nor=a; rng=np.random.default_rng(seed); s=epm.init_sigma(L,rng); N=L*L; epm.run_ev(L,T,s,int(rng.integers(1<<62)),40*N,'OBc'); tg=ref[T]*np.linspace(0.02,1.8,90)
    return T,np.mean([epm.run_pers(L,T,s,int(rng.integers(1<<62)),tg,'OBc')[1] for _ in range(nor)],0).tolist(),tg.tolist()
if __name__=='__main__':
    out,L,nor=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); t0=time.time(); epm.G2(L,64,'OBc'); J=[(T,L,7919*i+k,nor) for i,T in enumerate(ref) for k in range(16)]
    with Pool(16) as p: R=p.map(job,J,chunksize=1)
    f=lambda p,t:float(np.interp(0.5,p[::-1],t[::-1])); res={}
    for T in ref:
        q=[r for r in R if r[0]==T]; ts=[f(r[1],r[2]) for r in q]; tau=f(np.mean([r[1] for r in q],0).tolist(),q[0][2]); err=np.std(ts,ddof=1)/len(ts)**.5
        res[T]=dict(tau=tau,err=err,ref=ref[T],persistence=np.mean([r[1] for r in q],0).tolist(),t=q[0][2]); print('T=%.3f tau_alpha=%.4g(%.2g)  published %.4g  ratio %.3f(%.0f)'%(T,tau,err,ref[T],tau/ref[T],1e3*err/ref[T]))
    json.dump(res,open(out,'w')); print('%.0fs'%(time.time()-t0))
