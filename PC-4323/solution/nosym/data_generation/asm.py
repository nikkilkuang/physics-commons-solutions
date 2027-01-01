import os, numba as nb, numpy as np
nb.set_num_threads(int(os.environ.get('NT','6')))
@nb.njit(parallel=True,fastmath=True,cache=True)
def block(Ap,Am,Ttr,ktr,fac,ntr,sttr,Mte,nte,stte,n1,n2,J):
    """Ap[nu,N,K], Am ; trial jets Ttr[b,N,K,l] ; test Mte[r,l',N] ; n1[b,r], n2[b,r] frequency indices ; J real"""
    nb_=Ttr.shape[0]; Nx=Ap.shape[1]; K=Ap.shape[2]; nr=Mte.shape[0]
    for b in nb.prange(nb_):
        L=ntr[b]; G=np.empty((Nx,L),np.complex128)
        for r in range(nr):
            for N in range(Nx):
                for l in range(L): G[N,l]=0
                for k in range(K):
                    a=Ap[n1[b,r],N,k]; c=Am[n2[b,r],N,k]
                    if a==0 and c==0: continue
                    for l in range(L):
                        t=Ttr[b,N,k,l]; G[N,l]+=a*t+c*np.conj(t)
            for lp in range(nte[r]):
                for l in range(L):
                    s=0.0
                    for N in range(Nx): s+=Mte[r,lp,N].real*G[N,l].real-Mte[r,lp,N].imag*G[N,l].imag
                    J[stte[r]+lp,sttr[b]+l]=s*fac[b]
