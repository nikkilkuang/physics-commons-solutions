# (A1),(A2) by enumeration of all rotations preserving P; sigma; grad H^(a)(q_a) = -sigma/(2R^2) p_a ; smallness bound (beta/4)^6 sigma^2
import numpy as np, itertools, math
from glue import configs
C=configs()
for n in (8,9,12): C['%d-gon'%n]=np.array([[math.cos(2*math.pi*k/n),math.sin(2*math.pi*k/n),0] for k in range(n)])
def rotations(P):
    # all R in SO(3) with R P=P : determined by images of two non-parallel vectors
    n=len(P); i,j=next((i,j) for i in range(n) for j in range(n) if np.linalg.norm(np.cross(P[i],P[j]))>1e-6)
    fr=lambda a,b: np.array([a,(np.cross(np.cross(a,b),a))/np.linalg.norm(np.cross(a,b)),np.cross(a,b)/np.linalg.norm(np.cross(a,b))]).T
    F=fr(P[i],P[j]); out=[]
    for a in range(n):
        for b in range(n):
            if abs(P[a]@P[b]-P[i]@P[j])<1e-9:
                R=fr(P[a],P[b])@F.T; Q=P@R.T
                if all(min(np.linalg.norm(Q-q,axis=1))<1e-8 for q in P) and not any(np.linalg.norm(R-S)<1e-6 for S in out): out.append(R)
    return out
for name,P in C.items():
    G=rotations(P); n=len(P)
    trans=all(any(np.linalg.norm(R@P[0]-q)<1e-8 for R in G) for q in P)
    dims=[]
    for p in P:
        St=[R for R in G if np.linalg.norm(R@p-p)<1e-8]; M=np.vstack([R-np.eye(3) for R in St]); s=np.linalg.svd(M,compute_uv=False); dims.append(int((s<1e-8).sum()))
    sig=[sum(1/(2*np.linalg.norm(P[a]-P[b])) for b in range(n) if b!=a) for a in range(n)]
    err=0
    for a in range(n):
        g=sum(-(P[a]-P[b])/(2*np.linalg.norm(P[a]-P[b])**3) for b in range(n) if b!=a); err=max(err,np.linalg.norm(g+sig[a]/2*P[a]))
    beta=min(np.linalg.norm(P[0]-P[b]) for b in range(1,n))/8
    print('%-7s n=%2d |rotation group|=%3d transitive=%s dim Fix(G_p)=%s sigma=%.6f (spread %.0e) |grad+sigma/2 p|=%.0e  m-bound=%.2e'%(name,n,len(G),trans,set(dims),sig[0],max(sig)-min(sig),err,(beta/4)**6*sig[0]**2))
