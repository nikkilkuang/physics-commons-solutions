"""gamma^4 g coefficient E5 of the energy level (operators O,O,O,O,V): four-fold complex integral, parallel over the 65 sectors, quadrature kjs2.py.  Equal regulator directions of the four O (rule for levels |2>+-|-2>, see kjs.coef).
 usage: t5c.py x nproc ["dict(K=..,TH=..,NG=..)" [output file]]      -> data/hpt/kjs/OOOOV2.jsonl (accuracy tests with other settings: data/tests/e5_quadrature.jsonl)"""
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[_k]='1'
import kjs,kjs2,numpy as np,itertools,math
from multiprocessing import Pool
x=float(sys.argv[1]); nproc=int(sys.argv[2]); kjs2.Q.update(dict(K=30,TH=.4,NG=9,NMAX=3e5)); kjs2.Q.update(eval(sys.argv[3]) if len(sys.argv)>3 else {})
kjs.PMAX=8; q=x**.5; ch=[(1.,0.),(1.,0.),(-1.,0.),(-1.,0.),(-4.,0.)]; d=(1.,1.,1.,1.); NO=6
ML=[tuple(b)+(0,) for b in itertools.product((0,1),repeat=4)]; MR=[tuple(1-t for t in M[:4])+(0,) for M in ML]
def part(i): t=time.time(); kjs.SUB=[i]; r=kjs.J_AB(x,2*q,2*q,ch,ML,MR,d,NO); return i,r,time.time()-t
if __name__=='__main__':
    t0=time.time(); A=B=None; n=0
    with Pool(nproc,maxtasksperchild=4) as P:
        for i,(a,b_,b,c,no),t in P.imap_unordered(part,range(64,-1,-1)):      # expensive sectors first
            n+=1
            if A is None: A,B=a,b_
            else:
                for s in A: A[s]=A[s]+a[s]; B[s]=B[s]+b_[s]
            if n%8==0: print(n,'sectors, last','%.0fs'%t,'total %.0fs'%(time.time()-t0),flush=True)
    T=kjs.J_comb(4,len(ML),A,B,b,c,NO)*6; nf=2**-2.5/(2*np.pi)**4*(-1)*(-1)**5/math.factorial(5)*5; r=dict(x=x,lev='t',ops='OOOOV',Q=kjs2.Q,E={},poles={})
    for g,c2a in (('row',1),('diag',-1)): ph=np.array([1. if c2a==1 else {0:1.,2:-1.}[(2*sum(M)-4)%4] for M in ML]); v=(T@ph)*nf; r['E'][g]=v[-1].real; r['poles'][g]=[float('%.1e'%abs(u)) for u in v[-4:-1]]; r.setdefault('imag',{})[g]=abs(v[-1].imag)
    r['sec']=round(time.time()-t0); print(json.dumps(r)); open(sys.argv[4] if len(sys.argv)>4 else os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/OOOOV2.jsonl','a').write(json.dumps(r)+'\n')
