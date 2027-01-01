"""Beltrami spectrum  *dA = xi (2e/Gamma) A  on the 2009 electric family (E^2=G+G-, a=sqrt G+, b=sqrt G-, ab=1 => e=1),
Fourier modes exp(i(m phi1+n phi2)).  xi=1 crossings with (m,n)!=(0,0) would signal bifurcation of horizons without U(1)^2."""
import os
for v_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(v_,'1')
import numpy as np, scipy.linalg as sl, sys
def cheb(N):
    k=np.arange(N+1); t=np.cos(np.pi*k/N); c=np.ones(N+1); c[0]=c[-1]=2; c*=(-1)**k
    X=np.tile(t,(N+1,1)).T; dX=X-X.T; D=np.outer(c,1/c)/(dX+np.eye(N+1)); D-=np.diag(D.sum(1))
    return D*2,(t+1)/2      # x in [0,1]
def spec(m,n,a,N=40):
    b=1/a; e=1.
    # Gauss-type interior nodes: use Chebyshev-Gauss points with barycentric differentiation (no endpoints)
    k=np.arange(N); t=np.cos(np.pi*(k+.5)/N); w=(-1.)**k*np.sin(np.pi*(k+.5)/N)
    dT=t[:,None]-t[None,:]+np.eye(N); D=(w[None,:]/w[:,None])/dT; np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1)); D=2*D
    x=(t+1)/2; y=1-x; s=a*x+b*y; I=np.eye(N); d=np.diag
    M,Nn=abs(m),abs(n)
    # prefactors: A1 = pf*f etc.  pf=y if m==0 ; pg=x if n==0 ; ph=y^{m==0} x^{n==0}
    pf=y if m==0 else np.ones(N); pg=x if n==0 else np.ones(N)
    ph=(y if m==0 else 1)*(x if n==0 else np.ones(N))
    dpf=-np.ones(N) if m==0 else np.zeros(N); dpg=np.ones(N) if n==0 else np.zeros(N)
    Z=np.zeros((N,N))
    # (1)  m g - n f = xi 8 e^4/s^4 h ; (2) -n h - xy g' -(|n|y-|m|x)g/2 = xi 2b^2/(a s) x f ; (3) xy f'+(|n|y-|m|x)f/2 + m h = xi 2a^2/(b s) y g
    c=(Nn*y-M*x)/2
    r2=1/(x if n==0 else 1)/1.0; r3=1/(y if m==0 else 1)/1.0
    r1=1/ph
    L=np.block([[d(-n*pf*r1), d(m*pg*r1), Z],
                [Z, -(d(x*y*pg*r2)@D+d((x*y*dpg+c*pg)*r2)), d(-n*ph*r2)],
                [d(x*y*pf*r3)@D+d((x*y*dpf+c*pf)*r3), Z, d(m*ph*r3)]])
    R=np.block([[Z,Z,d(8*e**4/s**4*ph*r1)],[d(2*b*b/(a*s)*x*pf*r2),Z,Z],[Z,d(2*a*a/(b*s)*y*pg*r3),Z]])
    if m==0 and n==0:
        # drop h (A_x=0)
        ix=np.r_[N:3*N]; jx=np.r_[0:2*N]; L=L[np.ix_(ix,jx)]; R=R[np.ix_(ix,jx)]
    ev=sl.eigvals(L,R); ev=ev[np.isfinite(ev)]; ev=ev[abs(ev.imag)<1e-6].real
    return np.sort(ev)
def sel(m,n,a,lo=0.05,hi=2.6):
    e1=spec(m,n,a,40); e2=spec(m,n,a,52); e1=e1[(e1>lo)&(e1<hi)]; e2=e2[(e2>lo)&(e2<hi)]
    return np.array([v for v in e2 if len(e1) and min(abs(e1-v))<1e-6])
def crossings(q):
    """values a=e^|eps| in (1,2] for which the equation with xi=1 has a solution with the charges q=(m,n): changes of the number of eigenvalues in (0.05,1), then bisection"""
    m,n=q; cnt=lambda a:int((sel(m,n,a,.05,3.2)<1-1e-7).sum()); A=np.linspace(1.001,2.0,41); c=[cnt(a) for a in A]; out=[]
    for i in range(len(A)-1):
        if c[i]!=c[i+1]:
            lo,hi=A[i],A[i+1]
            while hi-lo>1e-7:
                mid=(lo+hi)/2
                if cnt(mid)==c[i]: lo=mid
                else: hi=mid
            d=min(abs(sel(m,n,(lo+hi)/2,.05,3.2)-1))
            if d<1e-6: out.append(((lo+hi)/2,d))          # otherwise the number changed because an eigenvalue close to 1 (a=1: xi=1 is an eigenvalue) or a badly resolved one was not selected
    return q,out
if __name__=='__main__':
    if sys.argv[1:]==['crossings']:         # Remark 3 of Section 12.6; output: beltrami_electric.txt
        from multiprocessing import Pool
        L=[(m,n) for m in range(0,5) for n in range(-4,5) if (m,n)!=(0,0) and not (m==0 and n<0)]
        print('charges (m,n), |m|,|n|<=4, up to a common sign: values of a=e^|eps| in (1,2] with an eigenvalue xi=1 of *dA = xi(2/Gamma)A  (distance of the computed eigenvalue from 1 there)')
        with Pool(8) as p:
            for q,o in p.imap(crossings,L):
                if o: print('  ',q,'  '.join('%.4f (%.0e)'%v for v in o),flush=True)
        sys.exit()
    for a in (1.0,0.9,0.7,0.5):
        print('a=',a)
        for m in range(0,4):
            for n in range(-3,4):
                if m==0 and n<0: continue
                print('   (m,n)=',(m,n),np.round(sel(m,n,a),5)[:7])
