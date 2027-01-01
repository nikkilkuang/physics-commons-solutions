"""The cases of run_pq.py that refine.py calls "no solution (|r| stays large)": 4 of candpq_r3.pkl (k0 < 0) and 6 of candpq_plus.pkl (k0 > 0).  Their minimisation has not converged; here it is continued from the stored point
at the resolution (10,4): Levenberg-Marquardt and a trust region method with the exact Hessian of |r|^2/2 in turn.
usage: continue_undecided.py seconds [processes]
Printed: |r|, largest and smallest Gamma, volume/16 pi^2, k0, br = measure of d lnGamma ^ d ln|K| (0 iff there is a second Killing field) at the start and at the end; gradient = |grad(|r|^2/2)| at the end."""
import os,sys,pickle,time
from multiprocessing import get_context
def one(a):
    f,i,c,T,cpu=a; os.sched_setaffinity(0,{cpu}); os.environ['CHIR']='1' if 'plus' in f else '-1'       # before pqsearch is imported
    import numpy as np, jax, jax.numpy as jnp
    from scipy.optimize import minimize
    from pqsearch import PQ
    k,p,q,dy,f1,f2,I,u=c; D=PQ(p,q,10,4,dy=dy); assert D.N==len(u); t0=time.time(); r0=float(np.linalg.norm(np.array(D.resid(u)))); I0=D.invariants(u); r=r0
    fun=jax.jit(lambda u:.5*jnp.sum(D.resid(u)**2)); gr=jax.jit(jax.grad(fun)); he=jax.jit(jax.jacfwd(jax.grad(fun))); still=0
    while time.time()-t0<T and still<2 and r>1e-10:
        old=r; v,g,it=D.solve(u,it=100,maxamp=1e6,tol=1e-14,lm0=1e-3)
        if np.isfinite(g) and g<r: u,r=v,float(g)
        try:
            s=minimize(lambda c:float(fun(c)),u,jac=lambda c:np.array(gr(c)),hess=lambda c:np.array(he(c)),method='trust-exact',options=dict(maxiter=60,gtol=1e-13,initial_trust_radius=.1,max_trust_radius=2.))
            if np.isfinite(s.fun) and np.sqrt(2*s.fun)<r: u,r=s.x,float(np.sqrt(2*s.fun))
        except ValueError: pass
        still=still+1 if r>old*(1-1e-8) else 0
    J=D.invariants(u); F=lambda I:'Gamma [%.3g, %.3g] vol %.3g k0 %.2g br %.1e'%(I['G'][0],I['G'][1],I['vol'],I['k0'],I['br'])
    return '%s case %d, K=(%d,%d): |r| %.4f -> %.3e   %s  ->  %s   gradient %.1e, %s (%.0fs)'%(f,i,p,-q if 'plus' in f else q,r0,r,F(I0),F(J),np.linalg.norm(np.array(gr(u))),'no further decrease' if still>1 else 'stopped by the time limit' if r>1e-10 else 'solved',time.time()-t0),(f,i,r,u)
if __name__=='__main__':
    T=float(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 10; cpu=sorted(os.sched_getaffinity(0)); jobs=[]
    for f in ('candpq_r3.pkl','candpq_plus.pkl'):
        for i,c in enumerate(pickle.load(open(f,'rb'))):
            if min(c[4],c[5])>5e-2: jobs.append((f,i,c,T,cpu[len(jobs)%len(cpu)]))
    out=[]
    with get_context('spawn').Pool(n,maxtasksperchild=1) as P:
        for s,o in P.imap(one,jobs): print(s,flush=True); out.append(o)
    print('cases',len(jobs)); pickle.dump(out,open(os.environ.get('OUT','/dev/null'),'wb'))
