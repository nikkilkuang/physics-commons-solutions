# precompute f(s) and beta(s) on a fixed s-grid (t-independent), upper half plane only
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, time
from fast import fs, beta_np
h=0.08
XMIN=-62.0
nx=int(round((0.32-XMIN)/h)); xs=0.3123-h*np.arange(nx)[::-1]
ys=h*(np.arange(int(46/h))+0.5)            # symmetric grid: y=+-h/2,...
if __name__=="__main__":
    t0=time.time()
    X,Y=np.meshgrid(xs,ys,indexing='ij'); S=X+1j*Y
    F=np.empty_like(S)
    for i in range(0,nx,20): F[i:i+20]=fs(S[i:i+20])
    B=beta_np(S)
    np.savez('reviews/scripts2_thm2/grid.npz',F=F,B=B)
    print(S.shape,time.time()-t0)
