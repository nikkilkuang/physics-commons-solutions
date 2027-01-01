import sys; sys.path.insert(0,'reviews/scripts_pie')
import lib_as as A
A.c1=2.1667j
from t16_brs import brs
from multiprocessing import Pool
def j(k0): return k0,[q for sd in (1,2) for q in brs('II',k0,n=500,ymax=0.30,seed=sd)]
if __name__=="__main__":
    with Pool(6) as p: R=p.map(j,[200,300,400,500,700,1000,1400,2000,3000,5000,10000,20000],chunksize=1)
    print("(3) M_II: branch points in D per window |Re t-k0|<1.2 (reduced function)")
    for k0,L in R:
        U=[]
        for q in L:
            if abs(q[1].imag)<0.25 and all(abs(q[1]-u[1])>1e-3 for u in U): U.append(q)
        print(f"   k0={k0}: "+", ".join(f"{q[1].real:.3f}{'' if abs(q[1].imag)<1e-6 else '+%.3fi'%q[1].imag}(s={q[0].real:.2f})" for q in sorted(U,key=lambda q:q[1].real)))
