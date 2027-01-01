"""Sec. 9(vi)(C), steps 9-11, all inequalities, in d = 2, 3, 4 with the box B, r >= 0, h != 0, periodic system of side exactly 2T (edge of b inside the system).
Written by the fresh-context reviewer (reviews/review_final_theory3.md), unchanged except for this comment.  Lam = N of the text (smallest value for which |Z| <= N sqrt(1+x^2/T^2) holds).
Expected: max(g-U) < 0, min(ginf+4+b-Z) > 0, max(g-f) <= 0, min(ginf-g^-) >= 0, max(ginf-g^+) <= 0, max(w-wbound) <= 0 up to rounding.     usage: steps_9_11.py"""
import os
for v in ('NUMBA_NUM_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[v]='1'
import numpy as np
def lap(g,a): return sum(np.roll(g,1,k)+np.roll(g,-1,k)-2*g for k in range(g.ndim))/a**2
def run(d,a,T,r,h,seed):
    n=int(round(2*T/a)); rng=np.random.default_rng(seed); s=rng.standard_normal((n,)*d)*a**(-d/2)
    q=2*np.pi*np.fft.fftfreq(n); w=(2-2*np.cos(q))/a**2; Q=sum(np.meshgrid(*([w]*d),indexing='ij'))
    Z=np.fft.ifftn(np.fft.fftn(s)/(Q+1)).real
    x=(np.arange(n)-n//2)*a; X2=sum(np.meshgrid(*([x*x]*d),indexing='ij')); env=np.sqrt(1+X2/T**2)
    Lam=max(1.0,(np.abs(Z)/env).max()); b=2+abs(h)**(1/3)+Lam*env
    lb=lap(b,a); force=lambda g:-lap(g,a)+r*g+g**3-h-s
    # evolution (explicit, small steps)
    l=0.05; g=np.full((n,)*d,4/l**2); mU=-9e9
    def step(g,dt,fl=None):
        return g-dt*np.sqrt(np.maximum(0,force(g)))
    while l<1-1e-12:
        dt=min(1.5e-3*l,1-l,0.05*a); g=step(g,dt); l+=dt; mU=max(mU,(g-(4/l**2+b+Z)).max())
    g0=4+b+Z; inB=np.ones_like(g,bool)
    for k in range(d): inB&=np.abs(np.expand_dims(x,tuple(j for j in range(d) if j!=k)))<T-1e-9      # sites with |x_i|<T ; the plane x=-T is the boundary of B
    G=max(g0[...].max(),(4+b-Z).max(),b.max(),np.abs(Z).max())
    fb=np.where(inB,g0,G); FB=lambda f:np.where(inB,force(f),0.0); M=FB(fb).max()
    # comparison: g(1+l) <= f(1+l/sqrt M); f relaxation in B
    f=fb.copy(); mF=-9e9; t=0.0; gg=g.copy(); dtg=min(0.02,0.1*a); sub=max(1,int(np.ceil(dtg/np.sqrt(M)/(0.1/(4*d/a**2+3*G*G)))))
    for i in range(int(10/dtg)):
        for _ in range(10): gg=step(gg,dtg/10)
        for _ in range(sub): f=f-dtg/np.sqrt(M)/sub*FB(f)
        mF=max(mF,((gg-f)[inB]).max())
    # static states by Newton-damped relaxation (sparse)
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    D=sp.diags([-np.ones(n-1),2*np.ones(n),-np.ones(n-1)],[-1,0,1],format='lil'); D[0,n-1]=-1; D[n-1,0]=-1; D=D.tocsr()/a**2; I=sp.identity(n)
    A=D
    for k in range(1,d): A=sp.kron(A,I)+sp.kron(sp.identity(n**k),D)
    A=A.tocsr()
    def static(bv):
        idx=np.flatnonzero(inB.ravel()) if bv is not None else np.arange(n**d); u=np.zeros(n**d)
        if bv is not None: u[~inB.ravel()]=bv
        for _ in range(200):
            F=(A@u+r*u+u**3-h-s.ravel())[idx]; J=A[idx][:,idx]+sp.diags(r+3*u[idx]**2); du=sl.spsolve(J.tocsc(),-F); m=abs(du).max(); u[idx]+=du*min(1,1.0/m if m>1 else 1)
            if m<1e-11: break
        return u.reshape((n,)*d)
    gi=static(None); gp=static(G); gm=static(-G)
    V=r+.75*gp**2; idx=np.flatnonzero(inB.ravel()); rhs=-(A[idx][:,np.flatnonzero(~inB.ravel())]@np.full((~inB).sum(),2*G)); wb=np.full(n**d,2*G); wb[idx]=sl.spsolve((A[idx][:,idx]+sp.diags(V.ravel()[idx])).tocsc(),rhs); wb=wb.reshape((n,)*d)
    print(f'd={d} a={a} T={T} r={r} h={h} seed={seed}: Lam={Lam:.2f} T^2-d*Lam={T*T-d*Lam:.1f} lap b in [{lb.min():.2f},{lb.max():.3f}] | max(g-U)={mU:+.3f} | min(ginf-(-4-b+Z))={(gi+4+b-Z).min():+.3f} | M={M:.0f} minforce={FB(fb)[inB].min():.0f} max(g-f)={mF:+.4f} | min(ginf-g^-)={(gi-gm)[inB].min():+.2e} max(ginf-g^+)={(gi-gp)[inB].max():+.2e} | max(w-wbound)={(gp-gm-wb)[inB].max():+.2e} | centre: g(11)-ginf={(gg-gi)[(n//2,)*d]:+.3f}, g+-g-={(gp-gm)[(n//2,)*d]:.2e}',flush=True)
for args in ((2,0.5,5,0.0,0.0,1),(2,0.5,5,0.3,0.7,2),(2,0.25,4,0.0,-1.5,3),(3,1.0,4,0.0,0.0,4),(3,1.0,4,0.5,-0.5,5),(4,1.0,3,0.0,0.3,6)):
    run(*args)
