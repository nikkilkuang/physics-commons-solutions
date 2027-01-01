"""Independent count: winding number of det(1-L_k) with the FULL matrix (no spectral reduction, no Taylor expansion in k) around
k in [a,a+w], Im k in [-C,0.05], against the production list.  usage: test_count_full.py d irr a w C m,q,n [list.npz]"""
import os,sys; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, scipy.linalg as sla, time, glob
from semiop import SemiOp
d,irr,a0,w,C=int(sys.argv[1]),sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); q=tuple(int(x) for x in sys.argv[6].split(',')); S=SemiOp(float(d),*q); t0=time.time(); npt=0
def f(k):
    global npt; npt+=1; L,dL=S.dense(k,irr,True); n=len(L); lu,p=sla.lu_factor(np.eye(n)-L,check_finite=False); dg=np.diag(lu); s=np.prod(dg/np.abs(dg)); s=-s if np.sum(p!=np.arange(n))%2 else s
    return s,-np.trace(sla.lu_solve((lu,p),dL,check_finite=False))
def seg(a,b,n):
    P=[a+(b-a)*i/n for i in range(n+1)]; V=[f(x) for x in P]; st=[(P[i],P[i+1],V[i],V[i+1]) for i in range(n)]; tot=0.0
    while st:
        x,y,fx,fy=st.pop(); h=y-x; ph=np.angle(fy[0]/fx[0]); pr=(h*(fx[1]+fy[1])/2).imag; ph+=2*np.pi*np.round((pr-ph)/2/np.pi)
        if (abs(h)*abs(fx[1]-fy[1])<0.6 and abs(ph-pr)<0.6) or abs(h)<1e-9: tot+=ph
        else: c=(x+y)/2; fc=f(c); st+=[(x,c,fx,fc),(c,y,fc,fy)]
    return tot
c=[complex(a0,-C),complex(a0+w,-C),complex(a0+w,0.05),complex(a0,0.05),complex(a0,-C)]; N=sum(seg(c[i],c[i+1],max(6,int(np.ceil(abs(c[i+1]-c[i])/0.1)))) for i in range(4))/(2*np.pi)
F=[sys.argv[7]] if len(sys.argv)>7 else sorted(glob.glob(f'../data/d{d}_{irr}_full_*.npz')); z=np.load(F[0])['z']; n=((z.real>a0)&(z.real<=a0+w)&(z.imag>=-C)).sum()
print(f"d={d} {irr} k in [{a0:.10g},{a0+w:.10g}] C={C} {q}: winding number of the full determinant {N:.6f}, zeros in the list {n}   ({npt} points, {time.time()-t0:.0f}s)",flush=True)
