"""Tensorial model (solution.md, Section 6.2, 'Overstress cap'): the 2N x 2N kernel matrix is symmetric and negative semidefinite with on-site block -1, so the elastic
energy Phi=-<sigma,G^+ sigma> changes at every event by exactly (z-1)^2-p_j^2 (start: zero stress).  Checks this on 4000 events at L=6, 8."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tens
rng=np.random.default_rng(1)
for L in (6,8):
    a,b,c=tens.kernel(L,'cs1','comp5'); N=L*L; ix=np.arange(N)//L; iy=np.arange(N)%L; dx=(ix[:,None]-ix[None])%L; dy=(iy[:,None]-iy[None])%L
    G=np.block([[a[dx,dy],b[dx,dy]],[b[dx,dy],c[dx,dy]]]); w=np.linalg.eigvalsh(G); Gp=np.linalg.pinv(G,rcond=1e-9,hermitian=True)
    x=np.zeros(2*N); th=rng.uniform(0,2*np.pi,N); dev=0; Phi=lambda x:-x@Gp@x
    for k in range(4000):
        j=rng.integers(N); n=np.array([-np.sin(th[j]),np.cos(th[j])]); p=n[0]*x[j]+n[1]*x[N+j]; z=rng.exponential(); s=1 if p>0 else -1 if p<0 else rng.choice([-1,1]); D=(z+abs(p)-1)*s; P0=Phi(x)
        x=x+D*(G[:,j]*n[0]+G[:,N+j]*n[1]); th[j]=rng.uniform(0,2*np.pi); dev=max(dev,abs(Phi(x)-P0-((z-1)**2-p*p)))
    print('L=%d asym %.1e eigenvalues [%.3f, %.1e] on-site (%.3f,%.3f,%.3f) Phi/N=%.3f max deviation of the identity %.1e'%(L,abs(G-G.T).max(),w[0],w[-1],a[0,0],b[0,0],c[0,0],Phi(x)/N,dev))
