import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, warnings, time
warnings.filterwarnings('ignore')
import scan_thin_saturn as A
from multiprocessing import Pool
# DE over (log r+, log(1-|a|), log(1-|b|), log y, chi) with signs of a and of b*J2r; count NaNs explicitly; wider box in y
lo=np.array([-4,-7,-6,-3.,0.]); hi=np.array([2,0,0,11.,1.])
def job(z):
    eps,seed=z; rng=np.random.default_rng(seed); n=200; sa=rng.choice([-1,1]); s2=[-1,1][seed%2]; nan=[0,0,0]
    def f(P):
        o=np.full(len(P),1e9); one=np.ones(len(P))
        for i,r in A.saturns(10**P[:,0],sa*one,10**P[:,1],one,10**P[:,2],10**P[:,3],eps*one,P[:,4],s2*one):
            g=r[:,11]; nan[0]+=np.isnan(g).sum(); nan[1]+=len(g); o[i]=np.fmin(o[i],np.where(np.isfinite(g),g,1e9))
        return o
    P=rng.uniform(lo,hi,(n,5)); v=f(P)
    for _ in range(60):
        i,j,k=[rng.permutation(n) for _ in range(3)]
        Q=np.where(rng.uniform(size=(n,5))<.8,P[np.argmin(v)]*.5+P[i]*.5+.7*(P[j]-P[k]),P); Q=np.clip(Q,lo,hi); u=f(Q); b=u<v; P[b]=Q[b]; v[b]=u[b]
    t=np.argmin(v); return eps,v[t],sa,s2,P[t],nan[0],nan[1]
if __name__=='__main__':
    t=time.time(); eps=[float(x) for x in sys.argv[1:]]
    with Pool(3) as p: w=p.map(job,[(e,100*k+i) for k,e in enumerate(eps) for i in range(9)],chunksize=1)
    for e in eps:
        c=[q for q in w if q[0]==e]; o=min(c,key=lambda q:q[1]); P=o[4]
        print('eps=%.3f: min gain %.4f at r+=%.3g sgn a=%+d 1-|a|=%.3g 1-b=%.3g x/x+-1=%.3g chi=%.3f s2=%+d | analytic corner 3/(8eps)-1=%.4f | NaN %d of %d'%(e,o[1],10**P[0],o[2],10**P[1],10**P[2],10**P[3],P[4],o[3],3/(8*e)-1,sum(q[5] for q in c),sum(q[6] for q in c)),' t=%.0f'%(time.time()-t))
