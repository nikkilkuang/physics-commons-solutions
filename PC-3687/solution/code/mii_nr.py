"""NR for M_II: for 1<=i<=12, 9 values of t in (i,i+1) and j=2..20 the number of zeros in the box j-1<Re s<j, |Im s|<1 (argument principle on the boundary) is 1; it is real because N_II(j,t) alternates in sign."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from multiprocessing import Pool
from amp2 import F_right,sinf
wr=lambda d:(d+np.pi)%(2*np.pi)-np.pi
def job(t):
    sf=sinf(t); o=[]
    for j in range(2,21):
        n=160; x=np.linspace(j-1,j,n+1); y=np.linspace(-1,1,2*n+1); z=np.concatenate([x-1j,(j+1j*y)[1:],(x[::-1]+1j)[1:],(j-1+1j*y[::-1])[1:]])
        z=np.where(np.abs(z-np.rint(z.real))<1e-12,z+1e-9,z); F=F_right(z,t,sf); d=wr(np.diff(np.angle(F))); r=np.real(F_right(np.array([j-1+1e-9,j+1e-9]),t,sf)); o.append((round(d.sum()/(2*np.pi)),np.abs(d).max(),r[0]*r[1]<0))
    return o
if __name__=="__main__":
    ts=[i+x for i in range(1,13) for x in np.linspace(0.05,0.95,9)]
    with Pool(12) as p: R=[q for o in p.map(job,ts) for q in o]
    print("NR for M_II:",len(R),"boxes, numbers of zeros found:",sorted(set(r[0] for r in R)),"; sign change between the ends in every box:",all(r[2] for r in R),"; max phase step",round(max(r[1] for r in R),2))
