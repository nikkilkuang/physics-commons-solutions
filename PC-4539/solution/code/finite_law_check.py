"""Check of finite_law.job (non-uniform blocks) against brute force at small times, L=6, T=1 (solution.md, 5.3).  usage: finite_law_check.py"""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, finite_law as fl, epm; from multiprocessing import Pool
fl.epm.G2(6,64,fl.V); fl.epm.G2(8,64,fl.V)
def bf(a):
    L,T,t,seed,n=a; rng=np.random.default_rng(seed); W=fl.steady(L,T,n,rng); return np.array([epm.run_K(L,T,W[m],int(rng.integers(1<<62)),t*np.exp(1/T),1,fl.V)[0] for m in range(n)])
if __name__=='__main__':
    with Pool(12) as p:
        s0=W=fl.steady(6,1.,400,np.random.default_rng(1)); k0=float(np.exp(1-(1-np.minimum(abs(s0),1))**1.5).mean()); print('k0=%.3f'%k0)
        for t in (.5,2.0):
            K=np.concatenate(p.map(bf,[(6,1.,t,i,20000) for i in range(24)])).astype(float)
            for s in (.05,.2,.4):
                w=np.exp(-s*K); z=np.log(w.mean())+36*t; e=w.std()/w.mean()/len(w)**.5; ess=w.sum()**2/(w*w).sum()
                o=[]
                for x,af in ((1.,.6),(0.,.6),(.4,.6)):
                    J=[dict(L=6,T=1.,t=t,s=s,M=4000,k0=k0,ka=.6*k0,kmax=3*k0,aa=.3,af=af,x=x,seed=100+r) for r in range(4)]; R=p.map(fl.job,J); o.append('x=%.1f: %.3f(%.0f) k=%.3f'%(x,fl.lme([r['lnZ'] for r in R]),1000*np.std([r['lnZ'] for r in R])/2,np.mean([r['k'] for r in R])))
                print('t=%g s=%g brute force lnZ+N r0 t = %.3f(%.0f) k=%.3f ESS %.0f | '%(t,s,z,1000*e,(w*K).sum()/w.sum()/36/t,ess)+' ; '.join(o),flush=True)
