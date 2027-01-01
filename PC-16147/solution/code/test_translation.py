"""quadrature translation vs the recursion (low k) and vs Graf-type sums in high precision (large k, large m)"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import numpy as np, mpmath as mp
from exact import *
def recursion_mp(k,d,m,ls,lps,dps):
    """E^m_{l'l} for the requested l,l' by the same recursion in multiprecision (stable enough with many digits)"""
    mp.mp.dps=dps; k=mp.mpc(k); L=max(max(ls),max(lps)); Lb=2*L+4; z=k*d; h=[-1j*mp.exp(1j*z)/z,-mp.exp(1j*z)*(z+1j)/z**2]
    for l in range(1,Lb): h.append((2*l+1)/z*h[l]-h[l-1])
    c=[(-1)**l*mp.sqrt(2*l+1)*h[l] for l in range(Lb+1)]
    for mm in range(m):
        f=mp.sqrt(mp.mpf(2*mm+2)/(2*mm+3)); n=[mp.mpc(0)]*(Lb+1)
        for l in range(mm+1,Lb-mm): n[l]=(mp.sqrt(mp.mpf((l+mm)*(l+mm+1))/((2*l-1)*(2*l+1)))*c[l-1]+mp.sqrt(mp.mpf((l-mm)*(l-mm+1))/((2*l+1)*(2*l+3)))*c[l+1])/f
        c=n
    a=[mp.sqrt(mp.mpf((n+1)**2-m*m)/((2*n+1)*(2*n+3))) if n>=m else mp.mpf(0) for n in range(2*L+4)]; p=[mp.mpc(0)]*(Lb+2); c=c+[mp.mpc(0)]; out={}
    for n in range(m,L+1):
        if n in ls:
            for lp in lps: out[lp,n]=complex(c[lp])
        q=[mp.mpc(0)]*(Lb+2)
        for l in range(m,2*L-n+1): q[l]=(-a[l]*c[l+1]+(a[l-1]*c[l-1] if l>m else 0)+(a[n-1]*p[l] if n>m else 0))/a[n]
        p,c=c,q
    return out
for k,m,dps in ((60-0.35j,0,40),(60-0.35j,7,40),(60-0.35j,20,60),(300-0.35j,3,60),(300-0.35j,30,90),(300-0.35j,60,140)):
    kr=k.real; L=int(np.ceil(kr+4.5*kr**(1/3)+4)); X=Exact(6.0,'A2',L,m+1); X.setk(k); jl=sph_j_all(L,k); hl=X.hl; T=X.PA[m]@(X.PB[m]*X.H)
    ls=[m+1,m+20,int(0.6*kr),int(0.95*kr)]; ls=[l for l in ls if l<=L]; R=recursion_mp(k,6,m,ls,ls,dps); e=[abs(T[lp,l]-jl[lp]*v/hl[l]) for (lp,l),v in R.items()]; s=max(abs(jl[lp]*v/hl[l]) for (lp,l),v in R.items())
    print(f"k={kr:g} m={m}: max abs error {max(e):.1e}, largest element {s:.1e}, max|T_m| {np.abs(T).max():.2e}",flush=True)
d=wigner_d(2*np.pi/3,240,240); o=max(np.abs(d[l,240-l:240+l+1,240-l:240+l+1]@d[l,240-l:240+l+1,240-l:240+l+1].T-np.eye(2*l+1)).max() for l in (5,60,150,240)); print("Wigner d(120 deg) orthogonality up to l=240: %.1e"%o)
