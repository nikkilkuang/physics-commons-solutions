"""Newton at fixed xi on a sequence of resolutions.  usage: refine.py in.npz out_prefix xi K1 K2 ...   prints convergence data and invariants"""
import sys,time,numpy as np
from u1solver import *
from cont import fast_jac,res,info
def remap(S0,u0,S1):
    u=np.zeros(S1.n)
    for f in FIELDS:
        d={m:i for i,m in enumerate(S1.modes[f])}; a0=S0.off[f][0]; a1=S1.off[f][0]
        for i,m in enumerate(S0.modes[f]):
            if m in d: u[a1+d[m]]=u0[a0+i]
    return u
def newton_fixed(S,u,ref,xi,tol=1e-11,it=16,verbose=True):
    M=None; last=np.inf; t=time.time()
    for k in range(it):
        r=res(S,u,ref,xi); nb=np.linalg.norm(r)
        if verbose: print('     it',k,'|r| %.2e t=%.1f'%(nb,time.time()-t)); sys.stdout.flush()
        if nb<tol or (k>3 and nb>0.5*last and nb<1e-9): break
        if M is None or nb>0.1*last: J=fast_jac(S,S.jet(u),ref,xi); M=np.linalg.inv(J)
        last=nb; d=-M@r; nd=np.linalg.norm(d); u=u+min(1,1.0/nd)*d
    return u,nb,(J,M)
def invariants(S,u,xi):
    """gauge-invariant numbers: volume, extremal values of Gam, int |A|^2, max |A|^2"""
    j=S.jet(u); g=sym(j)[:,:,0]; gi,det=inv3(g); A=j[7:10,0]; uu=np.einsum('abN,aN,bN->N',gi,A,A); G=j[0,0]; dv=np.sqrt(det)*S.w
    V=dv.sum(); return V,(G*dv).sum()/V,(uu*dv).sum()/V,(G*G*dv).sum()/V
if __name__=='__main__':
    z=np.load(sys.argv[1]); xi=float(sys.argv[3]); a,p,q,K0=float(z['a']),int(z['p']),int(z['q']),int(z['K']); S0=Sector(p,q,K0); u=z['u']
    for K in map(int,sys.argv[4:]):
        t0=time.time(); S=Sector(p,q,K); ref=refconn(S,S.project_fields(family_vals(S,a*a,1/a**2))); u=remap(S0,u,S); u,nb,_=newton_fixed(S,u,ref,xi,verbose=False)
        print('n=%d K %d unknowns %d nodes %d |r| %.1e'%(p,K,S.n,S.N,nb),info(S,u,ref,xi),' inv (Vol,<Gam>,<|A|^2>,<Gam^2>)',' '.join('%.9f'%v for v in invariants(S,u,xi)),'t=%.0f'%(time.time()-t0)); sys.stdout.flush()
        np.savez('%s_K%d.npz'%(sys.argv[2],K),u=u,xi=xi,a=a,p=p,q=q,K=K); S0=S
