"""Second stage of the random-start searches run_search.py (K = d/dphi1) and run_pq.py (K = p d/dphi1 + q d/dphi2): every case that was accepted by the first stage but not recognised as a member of the family D is solved again.
Step 1: Levenberg-Marquardt with small damping at a higher resolution.  Step 2 (only if step 1 does not reach D and the residual is below 1e-2): Newton's method with the exact Hessian of |r|^2/2 and a trust region; it is needed near
AdS2xS^3 and near members of D with a zero mode, where |r| vanishes to higher order and the first method creeps.  Step 3: higher resolution.
usage: refine.py tag [processes]     (reads cand_<tag>.pkl, candpq_<tag>.pkl)
Printed: |r|, volume/16 pi^2 - 1, br = measure of d lnGamma ^ d ln|K| (0 iff there is a second Killing field), range of Gamma.   Class D: |r| < 1e-5, |volume/16pi^2-1| < 1e-7 and (br < 1e-3 or Gamma constant within 0.2 per cent)."""
import os,sys,pickle,time
from multiprocessing import get_context
def one(a):
    i,kind,c=a; cpu=sorted(os.sched_getaffinity(0)); os.sched_setaffinity(0,{cpu[i%len(cpu)]})
    import numpy as np
    from scipy.optimize import minimize
    if kind=='K0':
        from zsearch import Disc
        cl,m,dy,f,f2,I,u=c; lab='K=(1,0) m=%d dyonic=%s'%(m,dy); mk=lambda q:Disc(q[0],q[1],m,dy=dy); kw={}; R=[(9,4),(14,7),(20,10)]; small=(12,5)
    else:
        from pqsearch import PQ
        cl,p,q_,dy,f,f2,I,u=c; lab='K=(%d,%d)'%(p,q_); mk=lambda q:PQ(p,q_,q[0],q[1],dy=dy); kw=dict(maxamp=400); R=[(10,4),(17,7),(24,10)]; small=(12,5)
    import jax,jax.numpy as jnp
    D=[d for d in (mk(R[0]),mk(R[1])) if d.N==len(u)][0]; out=['%s, class "%s", |r| %.1e'%(lab,cl,min(f,f2))]; t=time.time()
    def note(tag,u,f):
        J=D.invariants(u); out.append('%s |r| %.1e vol-1 %.1e br %.1e G [%.5f,%.5f] (%.0fs)'%(tag,f,J['vol']-1,J['br'],J['G'][0],J['G'][1],time.time()-t))
        return f<1e-5 and abs(J['vol']-1)<1e-7 and (J['br']<1e-3 or J['G'][1]/J['G'][0]<1.002)
    E=mk(R[1]); u=D.convert(u,E) if E.N!=D.N else u; D=E; u0=u
    for k in range(3):
        u,f,it=D.solve(u,it=120,tol=1e-15,lm0=1e-12,**kw)
    ok=note('step 1, %s:'%(R[1],),u,f)
    if not ok and f<1e-2:
        E=mk(small); v=u0; w=np.zeros((E.nf,E.n)); V=(v if kind=='K0' else v[:-1]).reshape(D.nf,D.n)
        for a_,l in enumerate(E.lab):
            if l in D.lab: w[:,a_]=V[:,D.lab.index(l)]
        u=w.ravel() if kind=='K0' else np.append(w.ravel(),v[-1]); D=E; S=1e6
        fun=jax.jit(lambda c:.5*jnp.sum(D.resid(c,1.0)**2)); gr=jax.jit(jax.grad(fun)); he=jax.jit(jax.jacfwd(jax.grad(fun)))
        for k in range(60):
            try: s=minimize(lambda c:S*float(fun(c)),u,jac=lambda c:S*np.array(gr(c)),hess=lambda c:S*np.array(he(c)),method='trust-exact',options=dict(maxiter=60,gtol=1e-14,initial_trust_radius=.01,max_trust_radius=.3))
            except ValueError: break                                         # the trust-region subproblem fails when the Hessian is singular to rounding; keep the last point
            u=s.x
            if s.nit<3 or 2*s.fun/S<1e-22: break
        ok=note('step 2, %s:'%(small,),u,np.sqrt(2*float(fun(u))))
    if f<1e-2:
        E=mk(R[2]); u=D.convert(u,E); D=E
        for k in range(2): u,f,it=D.solve(u,it=60,tol=1e-15,lm0=1e-12,**kw)
        ok=note('step 3, %s:'%(R[2],),u,f)
    cls='D' if ok else ('no solution (|r| stays large)' if f>1e-2 else 'OPEN')
    return i,cls,'\n     '.join(out)
if __name__=='__main__':
    tag=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 6; jobs=[]; cnt={}
    for f,k in (('cand_%s.pkl'%tag,'K0'),('candpq_%s.pkl'%tag,'PQ')):
        if os.path.exists(f): jobs+=[(k,c) for c in pickle.load(open(f,'rb'))]
    jobs=[(i,)+j for i,j in enumerate(jobs)]
    with get_context('spawn').Pool(n) as p:
        for i,cls,s in p.imap(one,jobs): cnt[cls]=cnt.get(cls,0)+1; print('%2d -> %s: %s'%(i,cls,s)); sys.stdout.flush()
    print('cases',len(jobs),cnt)
