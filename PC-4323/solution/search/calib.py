# known horizons H_n (stored in solution/one_u1/data) in the variables of pqsearch: smallest residual at several resolutions
import os,sys,json
cpu=sorted(os.sched_getaffinity(0)); os.sched_setaffinity(0,{cpu[(int(sys.argv[2]) if len(sys.argv)>2 else 15)%len(cpu)]})
import numpy as np
from scipy.special import eval_jacobi,gammaln
from pqsearch import PQ
def stored(n):
    d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','one_u1','data','ubar_n%d.json'%n))); return {k:{int(j):np.array([float.fromhex(h) for h in v]) for j,v in d[k].items()} for k in 'tsr'}
def ev(c,n,X,TH):
    o=0*X
    for j,v in c.items():
        a,b=j,j*n
        for l,q in enumerate(v):
            if abs(q)<1e-17: continue
            C=np.exp(.5*(gammaln(l+a+b+1)+gammaln(l+1)-gammaln(l+a+1)-gammaln(l+b+1))); o=o+q*C*X**(b/2)*(1-X)**(a/2)*eval_jacobi(l,a,b,2*X-1)*np.cos(j*TH)
    return o
def project(n,D):
    U=stored(n); t,s,r=[ev(U[k],n,D.X,D.TH) for k in 'tsr']; I=2*np.pi*np.sum(D.W**2*np.exp(s)/(2*D.L)); P=np.sqrt(n)/(4*np.pi)*I; m=2*np.sqrt(n)*P
    F=[t+np.log(np.cosh(r)),np.log(m/np.cosh(r)),.5*(s+np.log(np.cosh(r))-np.log(4)),m*np.tanh(r)]; B=D.B[0]*D.W[:,None]; return np.append(np.concatenate([np.linalg.lstsq(B,f*D.W,rcond=None)[0] for f in F]),m*m),8*P*P
if __name__=='__main__':
    for n in eval(sys.argv[1]):
        for NR,NK in ((10,4),(16,6),(24,9),(34,12)):
            D=PQ(n,1,NR,NK); c,vol=project(n,D); f0=np.linalg.norm(np.array(D.resid(c))); c1,f,k=D.solve(c,it=40,maxamp=1e4); I=D.invariants(c1); print('n=%d NR=%d NK=%d unknowns %d: residual of projection %.3e, after least squares %.3e, vol/16pi^2 %.6f (exact %.6f), max alpha/V %.3f'%(n,NR,NK,D.N,f0,f,I['vol'],vol/8,I['aV'])); sys.stdout.flush()
