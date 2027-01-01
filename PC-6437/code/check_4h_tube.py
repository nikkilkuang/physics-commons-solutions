"""Numerical test of Lemma 4.5(a) of solution.md: |T_s(Y)| <= 2 pi m s^2 + s^2 int alpha, K >= -Lam - alpha, Lam s^2 <= 1.
Conformal metrics e^{2 phi}|dx|^2 on a square, distance by fast marching (the lemma is local: T_s(Y) lies inside).
Only metrics that the grid resolves are used (|grad phi| dx <= 0.05): for steeper ones the distance is wrong near the sources,
and the apparent violations disappear under grid refinement."""
import numpy as np
from numba import njit
@njit(cache=False)
def sweep(T,fixed,c,dx):                            # fast sweeping for |grad T| = c (isotropic eikonal equation)
    n,m=T.shape
    for it in range(200):
        ch=0.0
        for (a,b) in ((1,1),(-1,1),(-1,-1),(1,-1)):
            for ii in range(n):
                i=ii if a==1 else n-1-ii
                for jj in range(m):
                    j=jj if b==1 else m-1-jj
                    if fixed[i,j]: continue
                    p=min(T[i-1,j] if i>0 else 1e9,T[i+1,j] if i<n-1 else 1e9)
                    q=min(T[i,j-1] if j>0 else 1e9,T[i,j+1] if j<m-1 else 1e9)
                    h=c[i,j]*dx
                    if abs(p-q)>=h: t=min(p,q)+h
                    else: t=0.5*(p+q+np.sqrt(2*h*h-(p-q)**2))
                    if t<T[i,j]:
                        ch=max(ch,T[i,j]-t); T[i,j]=t
        if ch<1e-7: break
    return T
rng=np.random.default_rng(7)
n=601; L=4.0; xs=np.linspace(-L,L,n); dx=xs[1]-xs[0]; X,Y=np.meshgrid(xs,xs,indexing='ij')
worst=0; worstb=0; cnt=0; used=0; skipped=0
while used<45:
    amp=rng.uniform(0.1,1.6); phi=np.zeros_like(X); lap=np.zeros_like(X); gx=np.zeros_like(X); gy=np.zeros_like(X)
    for _ in range(rng.integers(1,25)):
        a=rng.normal()*amp; s=rng.uniform(0.2,1.0); cx,cy=rng.uniform(-2.5,2.5,2)
        q=((X-cx)**2+(Y-cy)**2)/(2*s*s); g=a*np.exp(-q)
        phi+=g; lap+=g*(2*q/s**2-2/s**2); gx-=g*(X-cx)/s**2; gy-=g*(Y-cy)/s**2
    if np.max(np.hypot(gx,gy))*dx>0.05: skipped+=1; continue
    used+=1
    K=-np.exp(-2*phi)*lap; dA=np.exp(2*phi)*dx*dx
    m=int(rng.integers(1,8)); pts=rng.integers(int(.25*n),int(.75*n),size=(m,2))
    d=np.full_like(X,np.inf)
    for (i,j) in pts:
        f=np.sqrt((X-X[i,j])**2+(Y-Y[i,j])**2); fixed=f<=3*dx
        t=np.where(fixed,np.exp(phi[i,j])*f,1e9); d=np.minimum(d,sweep(t,fixed,np.exp(phi),dx))
    border=min(d[0].min(),d[-1].min(),d[:,0].min(),d[:,-1].min())
    for s in np.linspace(0.05,0.98,12)*min(border,6.0):
        T=d<s
        if T.sum()<=400: continue
        area=dA[T].sum()
        for Lam in (0.0,1/s**2):
            alpha=np.maximum(0,-K-Lam)
            worst=max(worst,area/(2*np.pi*m*s*s+s*s*(alpha*dA)[T].sum()))
        worstb=max(worstb,area/(np.pi*m*s*s+0.5*s*s*(np.maximum(0,-K)*dA)[T].sum())); cnt+=1
print("%d metrics (%d too steep ones skipped), %d cases; max area/bound = %.3f ; max area/(pi m s^2 + s^2/2 int K^-) = %.3f"%(used,skipped,cnt,worst,worstb))
assert worst<1 and worstb<1.03
print("PASS tube check")
