"""n^(-2al) d/dt int_0^{2pi} f_i''^2 dx at t=0 for f1=cos(nx)/n^2, f2=(3+sin nx)/n^2 (and half-period offset), own code; limit 2 pi p(1) theta_other."""
import numpy as np, numba; numba.set_num_threads(32)
from scipy.special import gamma
from cd_periodic import CD
import sys
al=float(eval(sys.argv[1])); cache={n:CD(16*n if n>16 else 512, al, (1,1)) for n in (16,64,128)}
if 1:
    for th in ((1,1),(1,2),(1,-1)):
        out=[]
        for n in (16,64,128):
            S=cache[n]; S.th=th; S.filt[:]=1; x=S.x
            f=np.array([np.cos(x)/n,(3+np.sin(x))/n]); v=S.rhs(f); r=2*n*n*2*np.pi*(S.d(f,2)*S.d(v,2)).mean(1); out.append(r)
        p1=2*gamma(1-2*al)*np.sin(np.pi*al)
        f=np.array([np.cos(x)/n,(3-np.cos(x))/n]); v=S.rhs(f); h=2*n*n*2*np.pi*(S.d(f,2)*S.d(v,2)).mean(1)
        print(f"al={al:.4f} th={th}: n=16,64,128 lower "+" ".join(f"{r[0]:+.4f}" for r in out)+"  upper "+" ".join(f"{r[1]:+.4f}" for r in out)+f"  limits {2*np.pi*p1*th[1]:+.4f} {2*np.pi*p1*th[0]:+.4f}   half-period offset (n=128): {h[0]:+.1e} {h[1]:+.1e}")
