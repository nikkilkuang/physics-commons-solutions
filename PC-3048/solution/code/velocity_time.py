"""Sec. 9(vii), test 3: velocity v = -d<g>/dl of (U) against l at fixed (r, h) away from the singularity, d = 3, lattice constant 1.
Printed: v, fraction of moving sites, <(dg/dl)^2>/v, logarithmic derivatives of v with respect to l and ln l.
usage: velocity_time.py L r h nsamp lmax nproc [out.npz]      stored output: velocity_time.out"""
import os
for v in ('NUMBA_NUM_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[v]='1'
import sys, time, numpy as np
import lattice_sor as F, lattice_fast as P
def one(a):
    L,r,h,s,lmax=a; t=F.run(L,1.,r,h,s,lmax,dl=.05,tol=1e-4,stop_rate=1e-8)[0]; return t[:,:7]
if __name__=='__main__':
    L,r,h,ns,lmax,npr=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); t0=time.time()
    with P.pool(npr) as p: R=p.map(one,[(L,r,h,300+k,lmax) for k in range(ns)],chunksize=1)
    gr=np.array([1,1.5,2,3,4,5,6,7,8,9,10,12,14,16,18,20,25,30,40])
    if len(sys.argv)>7: np.savez(sys.argv[7],**{f't{k}':x for k,x in enumerate(R)})
    V=np.array([np.interp(gr,x[:,0],x[:,3],right=0.) for x in R]); A=np.array([np.interp(gr,x[:,0],x[:,6],right=0.) for x in R]); K=np.array([np.interp(gr,x[:,0],x[:,4],right=0.) for x in R])
    print(f'L={L} r={r} h={h} {ns} samples {time.time()-t0:.0f} s'); print('   l     v        moving fraction   <(dg/dl)^2>/v    -dln v/dl   -dln v/dln l')
    m=V.mean(0)
    for q,l in enumerate(gr):
        if m[q]>0: d=(np.log(m[q-1])-np.log(m[q]))/(gr[q]-gr[q-1]) if q else 0; print(f'{l:5.1f}  {m[q]:.3e}  {A.mean(0)[q]:.2e}   {K.mean(0)[q]/m[q]:.3f}   {d:.3f}   {d*(gr[q]*gr[q-1])**.5 if q else 0:.2f}')
