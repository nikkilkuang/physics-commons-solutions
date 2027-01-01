import sys,numpy as np,time,warnings; warnings.filterwarnings('ignore')
from e4_global import *
k=int(sys.argv[1]); a,b=float(sys.argv[2]),float(sys.argv[3]); Ns=[int(v) for v in sys.argv[4:]]; t0=time.time()
def val(de,N,u=None):
    d=Dom(k,de,N); u=newton(d,guess(d) if u is None else u); r=analyse(d,u); I=d.int; w=np.outer(d.w1,d.w2).ravel()*d.J
    # signed scalar: mean of C11 weighted near theta~0.7
    m=I&(r['theta']>.3)&(r['theta']<1.0); return np.sum((r['C11']*w)[m])/np.sum(w[m]),d,u,r
for N in Ns:
    x0,x1=a,b; f0,_,u,_=val(x0,N); f1,d,u,r=val(x1,N)
    for _ in range(12):
        x2=x1-f1*(x1-x0)/(f1-f0); x0,f0=x1,f1; x1=x2; f1,d,u,r=val(x1,N,u)
        if abs(x1-x0)<1e-11: break
    m=(d.int)&(r['theta']>.1)&(r['theta']<1.2); I=d.int; Cn=abs(r['T'][I]).max(); i=np.argmax(r['Om'])
    # relative size of trace-free residual away from the pole
    print('k=%d N=%d delta*=%.8f c1=%.6f Gamma in [%.5f,%.5f] max|C11|(.1<th<1.2)=%.2e  max|T| over all interior nodes=%.2e  nu(hole)-1: %.1e  argmax Om: theta=%.3f, nu=%.3f, max nu=%.5f [%.0fs]'%(k,N,x1,r['c1'],r['G'].min(),r['G'].max(),abs(r['C11'][m]).max(),Cn,abs(r['nu'][d.hole]-1).max(),r['theta'][i],r['nu'][i],r['nu'].max(),time.time()-t0)); sys.stdout.flush()
    np.savez('sol_k%d_N%d.npz'%(k,N),u=u,delta=x1,k=k,N=N)
