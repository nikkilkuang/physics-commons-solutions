"""Linearised Einstein-frame system (g=Gamma^2 gamma, phi=ln Gamma, A, q) at a numerical horizon, in an orthonormal frame g^{-1/2}E, with weights; Galerkin matrices in the class of symmetry group of order 16.
Orthonormal components (11): h33,(h11+h22)/r2,(h11-h22)/r2,r2 h12,r2 h13,r2 h23, sphi*phi, a1,a2,a3, q ; basis functions Re[kap T e^{ict}], orthonormal in L^2 (measure of total mass 1)."""
import os,sys,time
NT=int(os.environ.get('NT','8')); os.environ.setdefault('OPENBLAS_NUM_THREADS',str(NT))
import numpy as np, numba as nb
nb.set_num_threads(NT)

from u1solver import Sector
es=np.einsum; r2=np.sqrt(2.0); eps=np.zeros((3,3,3))
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): eps[a,b,c]=1; eps[b,a,c]=-1
cs=-2*eps; OR=-1      # orientation: the horizon satisfies OR*eps_abc E_b A_c + ... = 2 z^2 A
BT=np.zeros((6,3,3)); BT[0,2,2]=1; BT[1,0,0]=BT[1,1,1]=1/r2; BT[2,0,0]=1/r2; BT[2,1,1]=-1/r2; BT[3,0,1]=BT[3,1,0]=1/r2; BT[4,0,2]=BT[4,2,0]=1/r2; BT[5,1,2]=BT[5,2,1]=1/r2
# scalar type, frame charge, parity in al, kap vector
def e(*p):
    v=np.zeros(11,complex)
    for i,z in p: v[i]=z
    return v
TY=[('h33',0,0,e((0,1))),('hs',0,0,e((1,1))),('phi',0,0,e((6,1))),('a3',0,1,e((9,1))),('q',0,1,e((10,1j))),('h3W',1,0,e((4,1),(5,1j))),('h3B',-1,0,e((4,1),(5,-1j))),('hWW',2,0,e((2,1),(3,1j))),('hBB',-2,0,e((2,1),(3,-1j))),('aW',1,1,e((7,1),(8,1j))),('aB',-1,1,e((7,1),(8,-1j)))]
V1,V2=(2,-1),(0,2)
class Grid:
    def __init__(s,deg,N1=None):      # quadrature exact for integrands of total degree <= deg (charges up to deg/2 in al)
        s.Nx=deg//2+2; a=deg//2+2; b=deg*3//4+4; s.N1=4*int(np.ceil((a+1)/4)); s.N2=b+1
        S=s.S=Sector(1,1,4,s.Nx,1); S.ph1=0*S.x; S.ph2=0*S.x; S.N=len(S.x); s.x=S.x; s.w=S.w
        t1=2*np.pi*(np.arange(s.N1//4)+.5)/s.N1; t2=2*np.pi*(np.arange(s.N2)+.5)/s.N2; A,B=np.meshgrid(t1,t2,indexing='ij'); s.t1,s.t2=A.ravel(),B.ravel(); s.Np=len(s.t1); s.P=s.Np*s.Nx; s.T={}
        V=np.array([V1,V2],float); s.phi=np.linalg.solve(V,np.array([s.t1,s.t2]))      # angles phi1,phi2 at the t-points
    def tab(s,m,n,nl):
        if (m,n) not in s.T or s.T[m,n].shape[2]<nl:
            s.S.modes['tmp']=[(m,n,l) for l in range(nl)]; s.T[m,n]=s.S.build('tmp')[:4]; del s.S.modes['tmp']
        return s.T[m,n][:,:,:nl]
class Basis:
    """components of total degree <= lev ; order of the unknowns: by blocks; self.lv = degree of every basis function"""
    def __init__(B,lev,types=TY):
        B.lev=lev; ch=[]
        for al in range(-lev,lev+1):
            for be in range(-lev,lev+1):
                mu=(V1[0]*al+V2[0]*be,V1[1]*al+V2[1]*be)
                if (al,be)>=(0,0) and min(abs(mu[0]-q)+abs(mu[1]-q) for q in (0,1,-1,2,-2))<=lev: ch.append((al,be))
        B.blk=[]; k=0; lv=[]; ty=[]
        for it,(f,q,par,kap) in enumerate(types):
            for c in ch:
                if c[0]%2!=par or (c==(0,0) and q<0): continue
                mu=(V1[0]*c[0]+V2[0]*c[1],V1[1]*c[0]+V2[1]*c[1]); m,n=mu[0]-q,mu[1]-q; nl=(lev-abs(m)-abs(n))//2+1
                if nl<=0: continue
                fac=1.0 if (q!=0 or c==(0,0)) else r2
                if f=='q' and c==(0,0): continue
                B.blk.append((it,c,(m,n),k,nl,fac)); k+=nl; lv+=[abs(m)+abs(n)+2*l for l in range(nl)]; ty+=[it]*nl
        B.n=k; B.lv=np.array(lv); B.ty=np.array(ty); B.types=types; B.amx=max(abs(b[1][0]) for b in B.blk); B.bmx=max(abs(b[1][1]) for b in B.blk)
@nb.njit(parallel=True,fastmath=True,cache=True)
def block(Sp,Sm,Tt,Ttr,facr,facb,nte,ntr,stte,sttr,n1,n2,w,J):
    """Sp[nu,N,k],Sm ; test Tt[r,N,l'], trial Ttr[b,N,k,l]"""
    nr=Tt.shape[0]; nb_=Ttr.shape[0]; Nx=Sp.shape[1]; K=Sp.shape[2]
    for b in nb.prange(nb_):
        L=ntr[b]; G=np.empty((Nx,L),np.complex128)
        for r in range(nr):
            G[:]=0
            for N in range(Nx):
                for k in range(K):
                    a=Sp[n1[b,r],N,k]; c=Sm[n2[b,r],N,k]
                    if a==0 and c==0: continue
                    for l in range(L): t=Ttr[b,N,k,l]; G[N,l]+=a*t+c*np.conj(t)
            f=.5*facr[r]*facb[b]
            for lp in range(nte[r]):
                for l in range(L):
                    s=0.0
                    for N in range(Nx): u=Tt[r,N,lp]*w[N]; s+=u.real*G[N,l].real-u.imag*G[N,l].imag
                    J[stte[r]+lp,sttr[b]+l]+=s*f
def assemble(G,Bt,Bu,X):
    """matrix of int sum_{k',k} (E_k' t)_g X[k',k][g,i] (E_k u)_i ; X: dict (k',k)-> array (11,11,Np,Nx) or None"""
    A2=Bt.amx+Bu.amx; B2=Bt.bmx+Bu.bmx; e1=np.exp(1j*np.outer(np.arange(-A2,A2+1),G.t1)); e2=np.exp(1j*np.outer(np.arange(-B2,B2+1),G.t2)); ph=(e1[:,None,:]*e2[None,:,:]).reshape(-1,G.Np)/G.Np
    idx=lambda a,b:(a+A2)*(2*B2+1)+(b+B2); J=np.zeros((Bt.n,Bu.n)); pad={}
    def pads(B,key):
        o={}
        for it in range(len(B.types)):
            bl=[b for b in B.blk if b[0]==it]
            if not bl: continue
            nl=np.array([b[4] for b in bl]); T=np.zeros((len(bl),G.Nx,4,nl.max()),complex)
            for r,b in enumerate(bl): T[r,:,:,:b[4]]=np.moveaxis(G.tab(b[2][0],b[2][1],b[4]),0,1)
            o[it]=(np.array([b[1] for b in bl]),T,nl,np.array([b[3] for b in bl]),np.array([b[5] for b in bl]))
        return o
    pt=pads(Bt,0); pu=pt if Bu is Bt else pads(Bu,1)
    for kp in range(4):
        ks=[k for k in range(4) if X.get((kp,k)) is not None]
        if not ks: continue
        for ft,(ct,Tt,nt,st,fct) in pt.items():
            kt=Bt.types[ft][3]; gs=np.nonzero(kt)[0]
            for fu,(cu,Tu,nu,su,fcu) in pu.items():
                ku=Bu.types[fu][3]; is_=np.nonzero(ku)[0]; Sp=np.zeros((ph.shape[0],G.Nx,4),complex); Sm=np.zeros_like(Sp); hit=False
                for k in ks:
                    x=X[kp,k]; yp=0; ym=0; h=False
                    for g in gs:
                        for i in is_:
                            z=x[g,i]
                            if not np.any(z): continue
                            h=True; yp=yp+kt[g]*ku[i]*z; ym=ym+kt[g]*np.conj(ku[i])*z
                    if h: hit=True; Sp[:,:,k]=ph@yp; Sm[:,:,k]=ph@ym
                if not hit: continue
                n1=idx(ct[None,:,0]+cu[:,None,0],ct[None,:,1]+cu[:,None,1]); n2=idx(ct[None,:,0]-cu[:,None,0],ct[None,:,1]-cu[:,None,1])
                block(Sp,Sm,np.ascontiguousarray(Tt[:,:,kp]),Tu,fct,fcu,nt,nu,st,su,n1,n2,G.w,J)
    return J
def sqrtm(g):     # g (3,3,P): g^{1/2}, g^{-1/2}
    w,U=np.linalg.eigh(np.moveaxis(g,2,0)); s=np.sqrt(w); f=lambda d: np.moveaxis(es('pab,pb,pcb->pac',U,d,U),0,2); return f(s),f(1/s),w
def dsqrt(R,dg):   # derivative of R=g^{1/2}: solve X R+R X=dg
    w,U=np.linalg.eigh(np.moveaxis(R,2,0)); D=np.moveaxis(dg,2,0); D=es('pba,pbc,pcd->pad',U,D,U)/(w[:,:,None]+w[:,None,:]); return np.moveaxis(es('pab,pbc,pdc->pad',U,D,U),0,2)
class Geo:
    """pointwise geometry from the jets j (10,13,P) of Gam,g11,g12,g13,g22,g23,g33 (gamma),A1..3 (derivatives E_a, E_aE_b=index 4+3a+b)"""
    def __init__(s,j):
        P=j.shape[2]; ix={(0,0):1,(0,1):2,(0,2):3,(1,1):4,(1,2):5,(2,2):6}; gam=np.empty((3,3,13,P))
        for (a,b),i in ix.items(): gam[a,b]=gam[b,a]=j[i]
        G=j[0]; dph=G[1:4]/G[0]; hph=G[4:].reshape(3,3,P)/G[0]-dph[:,None]*dph[None]; s.phi=np.log(G[0]); s.z=1/G[0]; s.dph=dph
        g=G[0]**2*gam[:,:,0]; dg=np.moveaxis(G[0]**2*(gam[:,:,1:4]+2*gam[:,:,0][:,:,None]*dph[None,None]),2,0)      # dg[c,a,b]
        s.g=g; R,Y,w=sqrtm(g); s.w=w; s.R,s.Y=R,Y; gi=es('abN,bcN->acN',Y,Y); s.sg=np.sqrt(w.prod(1)); s.gi=gi
        dR=np.array([dsqrt(R,dg[c]) for c in range(3)]); dY=-es('abN,cbdN,deN->caeN',Y,dR,Y); s.dY=dY; s.dR=dR
        S=es('abd,dcN->abcN',cs,g); low=.5*(dg+np.swapaxes(dg,0,1)-np.moveaxis(dg,0,2)+S-es('bcaN->abcN',S)-es('acbN->abcN',S)); s.low=low; Gam=es('abcN,cdN->abdN',low,gi)
        s.om=es('aibN,bjN->aijN',dY,R)+es('ibN,jcN,abcN->aijN',Y,Y,low)              # g(nabla_{E_a} e_i,e_j)
        s.H=es('iaN,jbN,abN->ijN',Y,Y,hph-es('abdN,dN->abN',Gam,dph)); s.H=(s.H+np.swapaxes(s.H,0,1))/2; s.dp=es('iaN,aN->iN',Y,dph)
        A=j[7:10,0]; dA=np.moveaxis(j[7:10,1:4],1,0)      # dA[a,b]=E_a A_b
        s.A=es('iaN,aN->iN',Y,A); s.DA=es('iaN,jbN,abN->ijN',Y,Y,dA-es('abdN,dN->abN',Gam,A)); s.dlsg=.5*es('abN,cabN->cN',gi,dg)
def operator(q,s2,ds2,s1,ds1,sphi=3.0,t=1.0,lam=5.0,parts=False,dlt=0.0):
    """coefficients of the weighted operator.  second-order rows/unknowns weighted by sigma_h=(s2/sqrt g)^(1/2), first-order by t*(s1/sqrt g)^(1/2) (unknown a -> t); ds2=E_a s2.
    returns dict X for scrA and scrC (weak form for the second-order part)"""
    N=q.sg.size; I=np.eye(3); z=q.z; sh2=s2/q.sg; sh=np.sqrt(sh2); sa=np.sqrt(s1/q.sg); dlsh=.5*(ds2/s2-q.dlsg); dlsa=.5*(ds1/s1-q.dlsg)+dlt; Y,A,dp=q.Y,q.A,q.dp; O=np.zeros(N)
    # connection matrices on the 11 components: nabla_a u = E_a u + W_a u
    W=np.zeros((3,11,11,N))
    for a in range(3):
        om=q.om[a]                       # nabla_a h_ij = E_a h_ij - om_a[i,k]h_kj - om_a[j,k]h_ik  (nabla_a e_i = om_a[i,k] e_k)
        for k in range(6): h=BT[k]; W[a,:6,k]=es('mij,ijN->mN',BT,-es('ikN,kj->ijN',om,h)-es('jkN,ik->ijN',om,h))
        W[a,7:10,7:10]=-om
    XA={}; XC={}; nw=lambda:np.zeros((11,11,N)); gi=q.gi; pab=.5*s2*gi; D2=list(range(7))
    Wt=W.copy()
    for a in range(3):
        for i in D2: Wt[a,i,i]+=dlsh[a]
    ww=es('abN,bmkN->amkN',pab,Wt[:,:7,:7])
    for a in range(3):
        for b in range(3): x=nw(); x[D2,D2]=pab[a,b]; XA[1+a,1+b]=x
        x=nw(); x[:7,:7]=ww[a]; XA[1+a,0]=x
        x=nw(); x[:7,:7]=np.swapaxes(ww[a],0,1); XA[0,1+a]=x
    x=nw(); x[:7,:7]=es('amkN,amlN->klN',Wt[:,:7,:7],ww); x[D2,D2]+=lam; XA[0,0]=x
    # first-order part D1=(*da+dq, -div a), weight s1: rows i: s1/sqrtg... symmetric form sigma sqrt g D1 sigma = s1*(Y^a_i(E_a+...)) 
    def first(cf,row,col,extra=None):   # adds row<-col: cf_i nabla_{e_i}(sigma u_col)/sigma
        pass
    for a in range(3):
        x=XA[0,1+a]
        for i in range(3):
            for jj in range(3):
                for k in range(3):
                    if eps[i,jj,k]: x[7+i,7+k]+=OR*s1*eps[i,jj,k]*Y[jj,a]      # (*da)_i=eps_ijk nabla_j a_k
            x[7+i,10]+=s1*Y[i,a]; x[10,7+i]-=s1*Y[i,a]
    x=XA[0,0]; Wa=es('iaN,akmN->ikmN',Y,W[:,7:10,7:10])+0; dsa=es('iaN,aN->iN',Y,dlsa)
    for i in range(3):
        for jj in range(3):
            for k in range(3):
                if eps[i,jj,k]:
                    x[7+i,7:10]+=OR*s1*eps[i,jj,k]*Wa[jj,k]; x[7+i,7+k]+=OR*s1*eps[i,jj,k]*dsa[jj]
        x[7+i,10]+=s1*dsa[i]; x[10,7+i]-=s1*dsa[i]; x[10,7:10]-=s1*Wa[i,i]
    # scrC
    c0=nw(); c1=[nw() for a in range(3)]; V1_=2*z**3-1.5*z**4; dV=-6*z**3+6*z**4; z2=z*z; A2=(A**2).sum(0); Ric=1.5*dp[:,None]*dp[None]+V1_*I[:,:,None]-6*z2*A[:,None]*A[None]; trR=es('iiN->N',Ric); Pm=Ric-trR/4*I[:,:,None]; s12=np.sqrt(s1*s2)
    sph=sphi; BI=es('mii->m',BT)
    for k in range(6):
        h=BT[k]; pot=-I[:,:,None]*es('ijN,ij->N',Pm,h)+es('ikN,kj->ijN',Pm+.5*Ric,h)+es('ik,kjN->ijN',h,Pm+.5*Ric)-np.trace(h)*Pm-V1_*h[:,:,None]
        c0[:6,k]=s2*es('mij,ijN->mN',BT,pot); hA=es('ij,jN->iN',h,A); c0[6,k]=s2*sph*(.5*es('ij,ijN->N',h,q.H)-2*z2*es('iN,iN->N',A,hA)); c0[7:10,k]=s12/t*2*z2*(hA-.5*np.trace(h)*A)
        # q row: nabla_i h_ij A_j + h_ij(nabla_i A_j-2 phi_i A_j)-1/2 A.nabla tr h
        v=es('ij,jN->iN',h,A)-.5*np.trace(h)*A        # coefficient of nabla_i acting on the component h
        for a in range(3): c1[a][10,k]+=s12/t*es('iN,iN->N',v,Y[:,a])
        c0[10,k]+=s12/t*(es('ij,ijN->N',h,q.DA)-2*es('ij,iN,jN->N',h,dp,A)+es('iN,iaN,aN->N',v,Y,dlsh))
        # connection part: nabla_i h_ij A_j with h-> W h: (nabla_i h)_{ij}=... use component matrix W
        Wh=es('mij,amN->aijN',BT,W[:,:6,k]); c0[10,k]+=s12/t*es('iaN,aijN,jN->N',Y,Wh,A)
    c0[:6,6]=s2/sph*es('mij,ijN->mN',BT,-(dV*I[:,:,None]+12*z2*A[:,None]*A[None])); c0[6,6]=s2*.5*(6*z**3-8*z**4-8*z2*A2); c0[7:10,6]=s12/(sph*t)*4*z2*A
    for a in range(3): c1[a][10,6]+=s12/(sph*t)*2*es('iN,iN->N',A,Y[:,a])
    c0[10,6]+=s12/(sph*t)*2*es('iN,iaN,aN->N',A,Y,dlsh)
    for i in range(3):
        aa=I[i]; T_=6*z2*(A[:,None]*aa[None,:,None]+aa[:,None,None]*A[None]); c0[:6,7+i]=t*s12*es('mij,ijN->mN',BT,T_); c0[6,7+i]=t*s12*sph*4*z2*A[i]; c0[7+i,7+i]+=-2*z2*s1; c0[10,7+i]+=2*dp[i]*s1
        T_=-1.5*(dp[:,None]*aa[None,:,None]+aa[:,None,None]*dp[None])           # -(3/2)(dphi_i nabla_j phi + ..)
        v=es('mij,ijN->mN',BT,T_)*s2/sph
        for a in range(3): c1[a][:6,6]+=v*Y[i,a]
        c0[:6,6]+=v*es('aN,aN->N',Y[i],dlsh)
    for i in D2: c0[i,i]-=lam
    XC[0,0]=c0
    for a in range(3): XC[0,1+a]=c1[a]
    return XA,XC
def add(X,Y): return {k:(X.get(k,0)+Y.get(k,0)) for k in set(X)|set(Y)}
def resh(X,G): return {k:v.reshape(11,11,G.Np,G.Nx) for k,v in X.items()}
