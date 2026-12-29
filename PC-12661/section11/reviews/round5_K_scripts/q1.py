# order-1 (bilinear) elements on the same 160 x 192 cells for the same cases: does the discrete solution violate the maximum bound, and by how much?
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,time; sys.path.insert(0,'/tmp/refK_round5/section11/checks')
import numpy as np, check_random_surfaces as C
from orbit_hp import OrbitHP
from concurrent.futures import ProcessPoolExecutor
def one(a):
    s,AMP=a; (Nx,Nt,h,k),A,kind,par=C.setup(s,AMP); o=OrbitHP(C.r0,C.R,Nx,Nt,h,k,1,nmax=96); u=o.solve(A); m=u[o.used].max(); mR=u[o.top].max(); return s,AMP,kind,par,m/mR-1,u[o.used].min()/m,m/(np.pi*C.R)
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); AMP=float(sys.argv[3]); kinds=sys.argv[4]; t=time.time()
    S=[s for s in range(a,b) if kinds=='all' or s%2==0]
    with ProcessPoolExecutor(6) as ex: r=list(ex.map(one,[(s,AMP) for s in S]))
    with open(f'/tmp/refK_round5/own/q1_{AMP}_{a}.txt','w') as f:
        for q in r: f.write(' '.join(map(str,q))+'\n')
    for kind in ('rough','q+df^2'):
        q=[x for x in r if x[2]==kind]
        if q: print(kind,len(q),'cases; excess > 1e-3:',sum(x[4]>1e-3 for x in q),'; largest',sorted([(round(x[4],4),x[0]) for x in q])[-3:],'; min/max',min(x[5] for x in q),'; max/(pi R)',max(x[6] for x in q))
    print(f'{time.time()-t:.0f} s')
