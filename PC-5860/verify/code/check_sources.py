"""Numerical test of Lemma 3.4 WITH sources: the best constant in ||U||_n <= C (D_n(U)+<F>_n) for the evolution of (3.1) from the axis.
The map F -> U (zero axis data) is linear, and the unit ball of <F>_n is spanned by its extreme points.  Hence it is enough to compute
  K_out = sup over j in {a,b,c,h}, d'>=1/n, d>=d' of N(d) for the source F_j = delta(d-d')/weight, weight = d'^{1/2} (a,b,h), 1 (c);
  K_in  = sup over j, d of  sum_i q_i(d) int_0^{1/n} |G_ij(d,d')| rho_j(d') dd',   rho_a=rho_b=n^{3/2}, rho_h=n^{3/2}(n d')^2, rho_c=n
          (an upper bound for the contribution of all sources with sup part <= 1 that live in d'<=1/n);
  K_dat = sup over the four axis data (a0,b0,c0,h2) with D_n=1, one at a time.
G(d,d') = Phi(d) Phi(d')^{-1} is the propagator of the homogeneous system in the variables (a,a_d,...,h,h_d); a delta source in the equation for
f makes f_d jump by 1.  The lemma says that K_out, K_in, K_dat stay bounded as n -> infinity (n theta_0 > 1.5 is assumed, so that both the
region n d < 1 and the region n d > 1 exist).   usage: check_sources.py z n1,n2,...  [workers]"""
import os; os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import sys, numpy as np
from scipy.integrate import solve_ivp
from check_matching import setup, rhs
J=[1,3,5,7]; NAMES='abch'
def weights(d,n):
    w=np.sqrt(d+1/n); m=np.minimum(1,n*d); return np.array([w*n,w/m,w*n,w/m,n+0*w,1/m,w*n/m**2,w/m])
def flow(z,n,d,x0):
    """propagator from d[0] to the points of d: array (8,8,len(d)), columns = unit initial data at d[0]"""
    lam,dl,E,th0,al=setup(z)
    # columns are scaled so that all of them have energy of order one
    sc=np.array([1/n,1,1/n,1,1/n,1,1/n,1.]); y0=np.concatenate([[x0],np.diag(sc).ravel()])
    s=solve_ivp(rhs,(d[0],d[-1]),y0,args=(n,z,lam,dl,E),method='DOP853',rtol=1e-9,atol=1e-13,t_eval=d)
    return s.y[1:].reshape(8,8,-1)/sc[None,:,None], s.y[0]
def one(a):
    z,n=a; lam,dl,E,th0,al=setup(z); assert n*th0>1.5; u2=(1+dl)/(2*E); e=0.02/n; di=np.geomspace(e,1/n,121); 
    # x(d)=1-u2 d^2+f2 d^4/12+...: from x''=p0'(x)/(2E)=(-x(1+dl x^2)+dl x(1-x^2))/E, linearised at x=1
    f2=(-(1+3*dl)+(dl-3*dl))*(-u2)/E; x0=1-u2*e*e+f2/12*e**4
    Pi,xi=flow(z,n,di,x0); do=np.concatenate([np.geomspace(1/n,min(6/n,th0),60),np.linspace(min(6/n,th0),th0,max(300,int(6*n*th0)))[1:]]) if 6/n<th0 else np.linspace(1/n,th0,400)
    Po,xo=flow(z,n,do,xi[-1]); qo=weights(do,n); qi=weights(di,n); Ko=(0,'',0,0); Kj=[]
    idx=np.unique(np.concatenate([np.arange(0,60,3),np.linspace(60,len(do)-2,80).astype(int)])) if len(do)>140 else np.arange(0,len(do)-1,3)
    best=np.zeros(4); arg=[None]*4
    for i in idx:
        G=np.linalg.solve(Po[:,:,i].T,np.eye(8)).T[:,J]           # Phi(d')^{-1} e_j
        wt=np.array([do[i]**.5]*2+[1]+[do[i]**.5])
        for j in range(4):
            U=np.tensordot(G[:,j],Po[:,:,i:],axes=(0,1)); N=np.sum(qo[:,i:]*np.abs(U),axis=0)/wt[j]; k=int(np.argmax(N))
            if N[k]>best[j]: best[j]=N[k]; arg[j]=(do[i]*n,do[i+k])
    # inner sources
    rho=np.array([n**1.5+0*di,n**1.5+0*di,n+0*di,n**1.5*(n*di)**2]); inv=np.array([np.linalg.solve(Pi[:,:,k],np.eye(8)[:,J]) for k in range(len(di))])  # (d',8,4)
    wq=np.gradient(di); wq[0]=(di[1]-di[0])/2+di[0]; wq[-1]=(di[-1]-di[-2])/2
    kin=np.zeros(4); T=Pi[:,:,-1]
    Gout=np.einsum('ikd,kl,plj->idpj',Po[:,:,::max(1,len(do)//600)],T,inv)                 # (i,d,d',j)
    I=np.einsum('idpj,jp,p->idj',np.abs(Gout),rho,wq); kin=np.max(np.einsum('id,idj->dj',qo[:,::max(1,len(do)//600)],I),axis=0)
    for k in range(3,len(di),4):
        Gi=np.einsum('il,plj->ipj',Pi[:,:,k],inv[:k+1]); w2=np.gradient(di[:k+1]); w2[0]=(di[1]-di[0])/2+di[0]; w2[-1]=(di[k]-di[k-1])/2
        kin=np.maximum(kin,np.einsum('i,ipj,jp,p->j',qi[:,k],np.abs(Gi),rho[:,:k+1],w2))
    # axis data (even solutions, any c0)
    mu=2*lam/E; M1=mu*(1+z); kd=[]
    for a0,b0,c0,h2 in ((n**-.5,0,0,0),(0,n**-.5,0,0),(0,0,1/n,0),(0,0,0,n**1.5)):
        t1=2*np.sqrt(z)*(1+dl)/(E*(1+z))   # V=O(d^2) does not enter at this order
        a2=(-(n*n+2*n)*a0-M1*(b0+c0))/6; b2=(-(n*n+n)*b0+2*n*a0+M1*(b0+c0))/4; c2=(-n*n*c0+2*n*b0-M1*(b0+c0))/2
        y=np.array([a0+a2*e*e,2*a2*e,b0+b2*e*e,2*b2*e,c0+c2*e*e,2*c2*e,h2*e*e,2*h2*e])
        kd.append(max(np.max(np.sum(qi*np.abs(np.tensordot(y,Pi,axes=(0,1))),axis=0)),np.max(np.sum(qo*np.abs(np.tensordot(T@y,Po,axes=(0,1))),axis=0))))
    return n,best,arg,kin,np.array(kd)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    z=float(sys.argv[1]); ns=[float(v) for v in sys.argv[2].split(',')]; W=int(sys.argv[3]) if len(sys.argv)>3 else 4
    print('z=%.10f alpha=%.8f theta0=%.6f ; columns: source in the equation for a,b,c,h'%(z,setup(z)[4],setup(z)[3]))
    with ProcessPoolExecutor(W) as P: res=list(P.map(one,[(z,n) for n in ns[::-1]],chunksize=1))[::-1]
    for n,b,arg,kin,kd in res:
        print('n=%8.2f  K_out %6.3f %6.3f %6.3f %6.3f  K_in %6.3f %6.3f %6.3f %6.3f  K_dat %6.3f %6.3f %6.3f %6.3f  worst at (n d\', d): %s'%((n,)+tuple(b)+tuple(kin)+tuple(kd)+(' '.join('(%.1f,%.2f)'%v for v in arg),)),flush=True)
    A=np.array([[max(r[1]),max(r[3]),max(r[4])] for r in res]); print('maximum over n: K_out %.3f, K_in %.3f, K_dat %.3f ; at the largest n: %.3f %.3f %.3f'%(tuple(A.max(0))+tuple(A[-1])))
