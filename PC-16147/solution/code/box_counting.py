"""Route C: box-counting dimension of the forward-trapped set in the section of the posing paper (rays parallel to -z, first sphere: the top one).
Points: one ray for each of the 3^(T-1) itineraries with T reflections. The number of boxes N(eps) has a log-periodic factor (period ln3/s_1 in ln(1/eps)), so slopes are
taken between box sizes that are a whole number of periods apart and averaged over the phase. Box sizes: below 1e-3 of the diameter of the set (no influence of its
outer shape) and above the size at which boxes contain single points. usage: box_counting.py d T"""
import os; os.environ.setdefault('NUMBA_NUM_THREADS','2')
import sys, numpy as np, time
from numba import njit, prange
from dimension_direct import frame, solve_plane
from analyze import DH
@njit(cache=True)
def itinerary(i,T,w):
    w[0]=3
    for j in range(1,T):
        r=i%3; i//=3; s=0
        for t in range(4):
            if t==w[j-1]: continue
            if r==0: s=t; break
            r-=1
        w[j]=s
@njit(parallel=True,cache=True)
def points(C,T,N):
    out=np.empty((N,2)); R=np.sqrt(((C[1]-C[0])**2).sum())
    for i in prange(N):
        w=np.empty(T,np.int64); itinerary(i,T,w); cc=np.empty((T-1,3)); n=np.empty((T-1,3))
        for j in range(T-1): cc[j]=C[w[j]]
        for j in range(T-1):
            a=np.array([0,0,1.0])*R if j==0 else C[w[j-1]]-cc[j]; b=C[w[j+1]]-cc[j]; v=a/np.sqrt((a*a).sum())+b/np.sqrt((b*b).sum()); n[j]=v/np.sqrt((v*v).sum())
        solve_plane(C[w[T-1]].copy(),cc,n); out[i,0]=cc[0,0]+n[0,0]; out[i,1]=cc[0,1]+n[0,1]
    return out
if __name__=='__main__':
    d=float(sys.argv[1]); T=int(sys.argv[2]); t=time.time(); N=3**(T-1); x=points(frame(d),T,N); x-=x.min(0); D=x.max(); s1=DH[int(d)]; P=np.log(3)/s1; rng=np.random.default_rng(0); ns=16; print(f"d/R={d:g}: {N} points, extent {D:.3f}, {time.time()-t:.0f}s",flush=True)
    e0=np.log(1e-3*D); J=int((e0+np.log(1)-(np.log(D)-0.80*np.log(N)/s1))/P); le=e0-P*np.arange(J*ns+ns)/ns; lN=[]
    for l in le:
        c=[]
        for _ in range(6): q=np.floor(x/np.exp(l)+rng.random(2)*1.0).astype(np.int64); c.append(len(np.unique(q[:,0]*np.int64(3037000493)+q[:,1])))
        lN.append(np.mean(np.log(c)))
    lN=np.array(lN); print(f"   boxes {np.exp(le[-1]):.1e} .. {np.exp(le[0]):.1e}, N(eps) {np.exp(lN[0]):.0f} .. {np.exp(lN[-1]):.0f}")
    for j in range(1,J+1):
        s=(lN[j*ns:j*ns+ns]-lN[:ns])/(j*P); s2=(lN[J*ns:J*ns+ns]-lN[(J-j)*ns:(J-j)*ns+ns])/(j*P); print(f"   {j} periods: from the largest boxes {s.mean():.4f} (scatter over the phase {s.std():.4f}), from the smallest {s2.mean():.4f} ({s2.std():.4f})",flush=True)
