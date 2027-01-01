"""Fermat chains: rays from a fixed point A, reflected at prescribed spheres, to a fixed point B (numba)."""
import numpy as np, numba as nb
from numba import njit, prange

@njit(cache=True, fastmath=False)
def _basis(n, T):
    # orthonormal tangent basis T[:,0],T[:,1] at unit vector n
    if abs(n[0])<0.6: a0,a1,a2=1.0,0.0,0.0
    elif abs(n[1])<0.6: a0,a1,a2=0.0,1.0,0.0
    else: a0,a1,a2=0.0,0.0,1.0
    p=a0*n[0]+a1*n[1]+a2*n[2]
    t0=a0-p*n[0]; t1=a1-p*n[1]; t2=a2-p*n[2]
    r=np.sqrt(t0*t0+t1*t1+t2*t2); t0/=r;t1/=r;t2/=r
    T[0,0]=t0;T[1,0]=t1;T[2,0]=t2
    T[0,1]=n[1]*t2-n[2]*t1; T[1,1]=n[2]*t0-n[0]*t2; T[2,1]=n[0]*t1-n[1]*t0

@njit(cache=True)
def solve_chain(A, B, cc, n, maxit=30):
    """cc: (N,3) centres of the N reflecting spheres, n: (N,3) unit normals (initial guess, overwritten).
    Returns (length, residual)."""
    N=cc.shape[0]
    x=np.empty((N+2,3)); x[0]=A; x[N+1]=B
    if N==0:
        return np.sqrt(((A-B)**2).sum()), 0.0
    T=np.empty((N,3,2)); e=np.empty((N+1,3)); l=np.empty(N+1)
    H=np.empty((N,2,2)); Bk=np.empty((N,2,2)); g=np.empty((N,2)); u=np.empty((N,2))
    Cp=np.empty((N,2,2)); dp=np.empty((N,2))
    res=1.0
    for it in range(maxit):
        for j in range(N): x[j+1]=cc[j]+n[j]
        for j in range(N+1):
            d=x[j+1]-x[j]; l[j]=np.sqrt(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]); e[j]=d/l[j]
        for j in range(N): _basis(n[j],T[j])
        gmax=0.0
        for j in range(N):
            for a in range(2):
                s=0.0
                for i in range(3): s+=T[j,i,a]*(e[j,i]-e[j+1,i])
                g[j,a]=s; gmax=max(gmax,abs(s))
            nd=0.0
            for i in range(3): nd+=n[j,i]*(e[j,i]-e[j+1,i])
            ta0=T[j,0,0]*e[j,0]+T[j,1,0]*e[j,1]+T[j,2,0]*e[j,2]; ta1=T[j,0,1]*e[j,0]+T[j,1,1]*e[j,1]+T[j,2,1]*e[j,2]
            tb0=T[j,0,0]*e[j+1,0]+T[j,1,0]*e[j+1,1]+T[j,2,0]*e[j+1,2]; tb1=T[j,0,1]*e[j+1,0]+T[j,1,1]*e[j+1,1]+T[j,2,1]*e[j+1,2]
            i0=1/l[j]; i1=1/l[j+1]
            H[j,0,0]=(1-ta0*ta0)*i0+(1-tb0*tb0)*i1-nd
            H[j,1,1]=(1-ta1*ta1)*i0+(1-tb1*tb1)*i1-nd
            H[j,0,1]=-ta0*ta1*i0-tb0*tb1*i1; H[j,1,0]=H[j,0,1]
            if j<N-1:
                for a in range(2):
                    for b in range(2):
                        s=0.0; pa=0.0; pb=0.0
                        for i in range(3):
                            s+=T[j,i,a]*T[j+1,i,b]; pa+=T[j,i,a]*e[j+1,i]; pb+=T[j+1,i,b]*e[j+1,i]
                        Bk[j,a,b]=-(s-pa*pb)*i1
        # block Thomas: H u = -g
        for j in range(N):
            M00=H[j,0,0];M01=H[j,0,1];M10=H[j,1,0];M11=H[j,1,1]; r0=-g[j,0]; r1=-g[j,1]
            if j>0:
                # subtract Bk[j-1]^T * Cp[j-1], Bk[j-1]^T*dp[j-1]
                b=Bk[j-1]; c=Cp[j-1]
                M00-=b[0,0]*c[0,0]+b[1,0]*c[1,0]; M01-=b[0,0]*c[0,1]+b[1,0]*c[1,1]
                M10-=b[0,1]*c[0,0]+b[1,1]*c[1,0]; M11-=b[0,1]*c[0,1]+b[1,1]*c[1,1]
                r0-=b[0,0]*dp[j-1,0]+b[1,0]*dp[j-1,1]; r1-=b[0,1]*dp[j-1,0]+b[1,1]*dp[j-1,1]
            det=M00*M11-M01*M10
            dp[j,0]=(M11*r0-M01*r1)/det; dp[j,1]=(-M10*r0+M00*r1)/det
            if j<N-1:
                b=Bk[j]
                Cp[j,0,0]=(M11*b[0,0]-M01*b[1,0])/det; Cp[j,0,1]=(M11*b[0,1]-M01*b[1,1])/det
                Cp[j,1,0]=(-M10*b[0,0]+M00*b[1,0])/det; Cp[j,1,1]=(-M10*b[0,1]+M00*b[1,1])/det
        u[N-1]=dp[N-1]
        for j in range(N-2,-1,-1):
            u[j,0]=dp[j,0]-Cp[j,0,0]*u[j+1,0]-Cp[j,0,1]*u[j+1,1]
            u[j,1]=dp[j,1]-Cp[j,1,0]*u[j+1,0]-Cp[j,1,1]*u[j+1,1]
        um=0.0
        for j in range(N): um=max(um,abs(u[j,0]),abs(u[j,1]))
        sc=1.0 if um<0.3 else 0.3/um
        for j in range(N):
            for i in range(3): n[j,i]+=sc*(T[j,i,0]*u[j,0]+T[j,i,1]*u[j,1])
            r=np.sqrt(n[j,0]**2+n[j,1]**2+n[j,2]**2)
            for i in range(3): n[j,i]/=r
        res=gmax
        if um<3e-15: break
    L=0.0
    for j in range(N): x[j+1]=cc[j]+n[j]
    for j in range(N+1):
        d=x[j+1]-x[j]; L+=np.sqrt(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])
    return L,res

@njit(cache=True)
def tube_area_last_leg(A, B, cc, n):
    """Ray tube from the point source A along the chain; returns J = area(at B)/area(just after the last reflection)
    and the 2x2 (in tangent frames) derivative is not needed."""
    N=cc.shape[0]
    p=A.copy(); 
    q=(cc[0]+n[0]) if N>0 else B
    v=q-p; v=v/np.sqrt((v*v).sum())
    T=np.empty((3,2)); _basis(v,T)
    dx=np.zeros((3,2)); dv=T.copy()
    alast=0.0
    for j in range(N+1):
        q=(cc[j]+n[j]) if j<N else B
        t=np.sqrt(((q-p)**2).sum())
        if j==N:
            a0=_area(dx,v)
            dxn=dx+t*dv
            a1=_area(dxn,v)
            return a1/a0
        nn=n[j]; vn=v[0]*nn[0]+v[1]*nn[1]+v[2]*nn[2]
        dx2=dx+t*dv
        for a in range(2):
            nd=nn[0]*dx2[0,a]+nn[1]*dx2[1,a]+nn[2]*dx2[2,a]
            dt=-nd/vn
            for i in range(3): dx2[i,a]+=dt*v[i]
        dv2=np.empty((3,2))
        for a in range(2):
            s=0.0
            for i in range(3): s+=nn[i]*dv[i,a]+v[i]*dx2[i,a]
            for i in range(3): dv2[i,a]=dv[i,a]-2*(nn[i]*s+vn*dx2[i,a])
        v=v-2*vn*nn; dx=dx2; dv=dv2; p=q
    return 0.0

@njit(cache=True)
def _area(dx,v):
    # |v . (dx0 x dx1)| = transverse area
    c0=dx[1,0]*dx[2,1]-dx[2,0]*dx[1,1]; c1=dx[2,0]*dx[0,1]-dx[0,0]*dx[2,1]; c2=dx[0,0]*dx[1,1]-dx[1,0]*dx[0,1]
    return abs(v[0]*c0+v[1]*c1+v[2]*c2)
