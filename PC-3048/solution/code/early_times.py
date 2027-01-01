"""Error of the time step of relax.py at early times (Secs. 11, 12): <g> for steps of 1 %, 0.5 % and 0.25 % of l (relax.py uses 1 %), 3 noise samples and their negatives, and the linear extrapolation to 0.   usage: early_times.py"""
import numpy as np, lattice_sor as F, multiprocessing as mp
def one(j):
    L,a,r,h,sd,frac,sg=j; s=F.noise(L,a,sd)*np.float32(sg); t,_,_=F.run(L,a,r,h,sd,10.0,dl=0.1,frac=frac,tol=5e-4,om=1.4,s=s); x=np.arange(1,10.01,0.5); return np.interp(x,t[:,0],t[:,1])
if __name__=='__main__':
    x=np.arange(1,10.01,0.5); T=(2,2.5,3,3.5,4,5,6,8,10)
    with mp.get_context('fork').Pool(3) as p:
        for (L,a,r,h) in ((64,0.5,0.0,0.0),(64,1.0,-0.65,-0.016)):
            old=None
            for frac in (0.01,0.005,0.0025):
                m=np.mean(p.map(one,[(L,a,r,h,5000+k,frac,sg) for k in range(3) for sg in (1,-1)]),0); v=np.array([m[int(round((l-1)/.5))] for l in T]); print(f'L={L} a={a} r={r} h={h}  step {frac:.4f} l:  <g> at l = 2, 2.5, 3, 3.5, 4, 5, 6, 8, 10: '+' '.join('%.4f'%y for y in v),flush=True)
                if frac==0.0025: print('                             extrapolated to step 0:                         '+' '.join('%.4f'%y for y in 2*v-old),flush=True)
                old=v
