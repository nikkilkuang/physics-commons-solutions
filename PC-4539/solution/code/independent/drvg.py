import os
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np, ctypes, sys, json, time
HERE=os.path.dirname(os.path.abspath(__file__))
lib=ctypes.CDLL(os.path.join(HERE,'libpopf.so'))
dptr=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS'); iptr=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS')
fptr=np.ctypeslib.ndpointer(dtype=np.float32,flags='C_CONTIGUOUS')
lib.runf.argtypes=[ctypes.c_int,ctypes.c_int,fptr,fptr,fptr,dptr,iptr,ctypes.c_long,ctypes.c_int,ctypes.c_long,ctypes.c_int,ctypes.c_double,ctypes.c_uint64,fptr,dptr,dptr,dptr,dptr,dptr]
def kernel(L):
    n=np.arange(L); q2=2-2*np.cos(2*np.pi*n/L); s=np.sin(2*np.pi*n/L)
    qx2=q2[:,None]*np.ones((1,L)); qy2=q2[None,:]*np.ones((L,1)); ss=s[:,None]*s[None,:]
    q4=(qx2+qy2)**2; q4[0,0]=1
    a=-(qx2-qy2)**2/q4; d=-4*qx2*qy2/q4; c=-2*ss*(qx2-qy2)/q4
    a[0,0]=d[0,0]=c[0,0]=0
    ga,gd,gc=[np.fft.ifft2(x) for x in (a,d,c)]
    assert max(abs(x.imag).max() for x in (ga,gd,gc))<1e-14
    ga,gd,gc=ga.real,gd.real,gc.real
    return ga/abs(ga[0,0]), gc/0.5, gd/abs(gd[0,0]), (abs(ga[0,0]),abs(gd[0,0]),gc[0,0])
def mats(L):
    N=L*L; NP=(N+15)//16*16
    gxx,gxy,gyy,on=kernel(L)
    X,Y=np.divmod(np.arange(N),L)
    dx=(X[None,:]-X[:,None])%L; dy=(Y[None,:]-Y[:,None])%L   # [j,i] : i-j
    out=[]
    for g in (gxx,gxy,gyy):
        A=np.zeros((N,NP)); A[:,:N]=g[dx,dy]; out.append(A)
    return N,NP,out,on
def run(L,T,a1=0.,a2=0.,c1=0.,c2=0.,e=0.,M=1000,evs=60,K=4,ng=1,nexp=4,beta=2.0,kappa=0.5,cq=0.5,thr=0.5,seed=1,amp=0.2,blk=1.0,quad=None):
    """T=np.inf allowed. evs: events per site; blk: events per site per block"""
    N,NP,(Gxx,Gxy,Gyy),_=mats(L)
    rng=np.random.default_rng([seed,L,M,12345])
    st=np.zeros((M,4,NP)); xi=rng.standard_normal((M,2*N))
    F=[[Gxx[:,:N],Gxy[:,:N]],[Gxy[:,:N],Gyy[:,:N]]]
    G=-np.block(F); w,v=np.linalg.eigh(G); ok=w>1e-10
    # sigma = amp*(-G)^{1/2} xi : equal elastic energy in every non-zero mode of the kernel; Phi = amp^2 |P xi|^2
    R=(v[:,ok]*np.sqrt(w[ok]))@v[:,ok].T; s0=amp*(xi@R); st[:,0,:N]=s0[:,:N]; st[:,1,:N]=s0[:,N:]
    Phi=np.ascontiguousarray(amp**2*((xi@v[:,ok])**2).sum(1))
    th=rng.random((M,N))*2*np.pi
    st[:,2,:N]=-np.sin(th); st[:,3,:N]=np.cos(th)
    nk=max(1,int(round(blk*N/K))); B=int(round(evs*N/(nk*K)))
    dp=np.array([0. if np.isinf(T) else 1./T,e,a1,c1,a2,c2,beta,kappa,cq]+(list(quad) if quad is not None else [0,0,0,0,0,1,1])); ip=np.array([ng,nexp],dtype=np.int32)
    lr=np.zeros(B); anc=np.zeros((B,B)); dg=np.zeros((B,6))
    LW=np.zeros(M); t0=time.time()
    st=st.astype(np.float32)
    rc=lib.runf(N,NP,*[x.astype(np.float32) for x in (Gxx,Gxy,Gyy)],dp,ip,M,K,nk,B,thr,seed,st,Phi,lr,anc,dg,LW); assert rc==0
    return dict(lr=lr,anc=anc,dg=dg,st=st,Phi=Phi,N=N,NP=NP,bl=nk*K/N,t=time.time()-t0,F=F,LW=LW)
def summary(r,burn=20.,lags=(0,2,5,10,15,20)):
    bl=r['bl']; b0=int(np.ceil(burn/bl)); B=len(r['lr']); x=r['lr'][b0:]
    n=len(x); nb=8; m=n//nb; bb=x[n-nb*m:].reshape(nb,m).mean(1) if m>0 else x
    lam=x.mean(); err=bb.std(ddof=1)/np.sqrt(len(bb))
    ks={}
    for lg in lags:
        l=int(round(lg/bl)); v=[r['anc'][b+l,b] for b in range(b0,B-l)]
        if len(v)>0: ks[lg]=1/np.mean(v)
    return lam,err,ks
if __name__=='__main__':
    # kernel checks
    for L in (2,4,6,8):
        N,NP,(Gxx,Gxy,Gyy),on=mats(L)
        G=np.block([[Gxx[:,:N],Gxy[:,:N]],[Gxy[:,:N],Gyy[:,:N]]])
        ev=np.linalg.eigvalsh(G)
        print('L',L,'on-site raw',on,'sym',abs(G-G.T).max(),'rowsum',max(abs(Gxx.sum(1)).max(),abs(Gxy.sum(1)).max(),abs(Gyy.sum(1)).max()),
              'onsite block',G[0,0],G[0,N],G[N,N],'eig max/min',ev.max(),ev.min(),'zero modes',(abs(ev)<1e-10).sum(),'smallest nonzero',np.sort(-ev[abs(ev)>1e-10])[:4])
