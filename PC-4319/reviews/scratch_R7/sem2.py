# Own spectral-element solver for the gauge-fixed problem (6.1),(7.1) with TWO holes at +-R e_3, static, axisymmetric, reflection symmetric.
# Metric N^2dtau^2+u^4|dx|^2 as in (5.4) with the cut-offs of the text. Unknown: frame components a0=k_tt/N^2, (a1,a2,a3,a4)=(rho rho, zz, rho z, phi phi)/u^4.
import numpy as np, math, scipy.sparse as sps, scipy.sparse.linalg as spl
from glue import Jet,chi012,chi
from scipy.optimize import brentq
def gll(p):
    x=np.concatenate([[-1],np.polynomial.legendre.Legendre.basis(p).deriv().roots().real,[1]]); return np.sort(x)
def lagr(xn,xq):
    V=np.polynomial.legendre.legvander(xn,len(xn)-1); Vi=np.linalg.inv(V); A=np.polynomial.legendre.legvander(xq,len(xn)-1)
    D=np.array([np.polynomial.legendre.legval(xq,np.polynomial.legendre.legder(np.eye(len(xn))[k])) for k in range(len(xn))]).T
    return A@Vi,D@Vi
class Par:
    def __init__(s,m,sp,r1=None):
        s.m=m; s.s=sp; s.sigma=.25; s.beta=.25; s.D=(s.sigma*m)**(1/3); s.R=sp*s.D; s.c=s.sigma/s.R; s.r1=r1 or min(m**.5,.2*s.D*min(sp,1.0))
        c,R=s.c,s.R; s.mu=brentq(lambda mu:mu-m*(1-R*R/4)*(1-mu*c)**3/(1+mu*c),0,2*m,xtol=1e-30,rtol=1e-15); mu=s.mu
        s.PhiR=1+R*R/4; s.N0R=(1-R*R/4)/s.PhiR; s.A=1/((1-mu*c)**2*s.PhiR); s.B=s.N0R*(1-mu*c)/(1+mu*c); s.Ms=s.A*mu
        s.mup=mu/(1-mu*c); s.mum=mu/(1+mu*c); s.gamma=-R/(1-R**4/16)+mu*s.sigma/R**2
def fields(P,xx,zz):
    """xx=rho, zz = z-R (offset from the hole centre). returns N,u, dlogN, dlogu (x,z), E in frame, Theta frame, w"""
    n=xx.size; e=np.eye(3); Z0=np.zeros((3,3,n))
    z=[Jet(xx.copy(),np.repeat(e[0][:,None],n,1),Z0),Jet(np.zeros(n),np.repeat(e[1][:,None],n,1),Z0),Jet(zz.copy(),np.repeat(e[2][:,None],n,1),Z0)]
    rho=(z[0]*z[0]+z[1]*z[1]+z[2]*z[2]).pw(.5); Ha=.5*rho.inv()
    Zx=z[2]+P.R; r2=z[0]*z[0]+z[1]*z[1]+Zx*Zx; Zb=z[2]+2*P.R
    Hb=.5*(z[0]*z[0]+z[1]*z[1]+Zb*Zb).pw(-.5)
    Phi=1+r2*.25; N0=(2-Phi)*Phi.inv()
    H=Ha+Hb
    if r2.v.max()>.25: H=H*chi((r2+1e-300).pw(.5),.5)
    psi=1+P.mup*H; phi=1-P.mum*H; No=N0*phi*psi.inv(); uo=psi*Phi.pw(-.5)
    Ni=P.B*(1-P.mu*Ha)*(1+P.mu*Ha).inv(); ui=P.A**.5*(1+P.mu*Ha)
    rv=rho.v; r1=P.r1; I=np.eye(3)[:,:,None]
    if rv.max()<=r1*(1+1e-9): N,u=Ni,ui; inner=True
    elif rv.min()>=2*r1*(1-1e-9): N,u=No,uo; inner=False
    else: ch=chi(rho,r1); N=(No*No+ch*(Ni*Ni-No*No)).pw(.5); u=(uo.pw(4)+ch*(ui.pw(4)-uo.pw(4))).pw(.25); inner=False
    if inner: Et=np.full(n,3.); Eij=3*np.repeat(I,n,2)
    else:
        Pp=N*u; a=u.g/u.v; b=Pp.g/Pp.v; lu=np.einsum('iik->k',u.h); lP=np.einsum('iik->k',Pp.h)
        Eij=(-(u.h/u.v+Pp.h/Pp.v)+3*(a[:,None]*b[None]+b[:,None]*a[None])+I*(lu/u.v+lP/Pp.v-2*(a*b).sum(0)+3*u.v**4))/u.v**4; Et=3+4*u.v**-5*lu
    th=np.zeros((5,n))
    if rv.min()<8*P.mu:
        ph=P.A*z[2]*(1+P.mu**2/4*(rho*rho).inv()); a=ui.g/ui.v; G=2*(a[:,None]*ph.g[None]+ph.g[:,None]*a[None]-I*(a*ph.g).sum(0))
        Tt=2*(Ni.g*ph.g).sum(0)/ui.v**4/Ni.v; Tij=2*(ph.h-G)/ui.v**4; c=chi012(rv/(4*P.mu))[0]
        T=np.array([Tt,Tij[0,0],Tij[2,2],Tij[0,2],Tij[1,1]]); th=c*T
    w=np.minimum(1,P.m+rv)
    return N.v,u.v,N.g[[0,2]]/N.v,u.g[[0,2]]/u.v,np.array([Et,Eij[0,0],Eij[2,2],Eij[0,2],Eij[1,1]]),th,w
def geo(a,b,fac):
    k=max(1,int(math.ceil(math.log(b/a)/math.log(fac)-1e-9))); return [a*(b/a)**(j/k) for j in range(k+1)]
class Mesh:
    def __init__(s,P,p,fac=2.0,ncut=4,na1=3,na2=2,nq=None):
        s.P=P; s.p=p; q=P.R; mu=P.mu; xn=gll(p); nq=nq or p+3; g,wg=np.polynomial.legendre.leggauss(nq); s.xn=xn
        bre=[mu/2,mu/2*1.35,mu/2*1.9]+geo(mu/2*1.9,4*mu,1.7)[1:]; bre+=[4*mu*(1+k/ncut) for k in range(1,ncut+1)]
        ro=.5*q
        if P.r1>8*mu*1.01: bre+=geo(8*mu,P.r1,fac)[1:]
        assert P.r1>=8*mu*0.999
        bre+=[P.r1*(1+k/ncut) for k in range(1,ncut+1)]
        assert 2*P.r1<ro*1.0001,(2*P.r1,ro)
        if ro>2*P.r1*1.01: bre+=geo(2*P.r1,ro,fac)[1:]
        # angular elements: arc part by polar angle vt about origin, plane part by theta
        vt=np.linspace(0,math.pi/2,na1+1); thc=math.pi-math.atan(2.); tp=np.linspace(thc,math.pi,na2+1)
        ang=[('arc',vt[i],vt[i+1]) for i in range(na1)]+[('pl',tp[i],tp[i+1]) for i in range(na2)]
        def theta(a,t):
            v=a[1]+(a[2]-a[1])*(t+1)/2
            return np.arctan2(2*np.sin(v),2*np.cos(v)-1) if a[0]=='arc' else v
        def rout(a,th): return q*(-np.cos(th)+np.sqrt(np.cos(th)**2+3)) if a[0]=='arc' else -q/np.cos(th)
        el=[]; T1,T2=np.meshgrid(xn,xn,indexing='ij')
        for i in range(len(bre)-1):
            for a in ang:
                th=theta(a,T2); r=bre[i]*(bre[i+1]/bre[i])**((T1+1)/2); el.append((r*np.sin(th),r*np.cos(th)))
        for (t0,t1) in ((0,.5),(.5,1)):
            for a in ang:
                th=theta(a,T2); t=t0+(t1-t0)*(T1+1)/2; r=ro**(1-t)*rout(a,th)**t; el.append((r*np.sin(th),r*np.cos(th)))
        ob=geo(2*q,.5,fac)+[.5+.5*k/ncut for k in range(1,ncut+1)]+[1.5,2.]
        for i in range(len(ob)-1):
            for a in ang[:na1]:
                v=a[1]+(a[2]-a[1])*(T2+1)/2; r=ob[i]*(ob[i+1]/ob[i])**((T1+1)/2); el.append((r*np.sin(v),r*np.cos(v)-q))
        s.el=el; ne=len(el); X=np.array([e[0].ravel() for e in el]); Z=np.array([e[1].ravel() for e in el])
        # merge nodes: key by relative rounding in local scale
        sc=np.maximum(np.hypot(X,Z),1e-300); keys={}; s.ids=np.zeros(X.shape,int); pts=[]
        lr=np.log(sc); th=np.arctan2(X,Z)
        from scipy.spatial import cKDTree
        F=np.stack([lr.ravel(),np.cos(th).ravel(),np.sin(th).ravel()],1); tree=cKDTree(F); lab=-np.ones(F.shape[0],int); c=0
        prs=tree.query_ball_point(F,1e-7)
        for i in range(F.shape[0]):
            if lab[i]<0:
                for j in prs[i]: lab[j]=c
                pts.append((X.ravel()[i],Z.ravel()[i])); c+=1
        s.ids=lab.reshape(X.shape); s.nn=c; s.pts=np.array(pts)
        L,DL=lagr(xn,g); s.N=np.einsum('ai,bj->abij',L,L).reshape(nq*nq,-1); N1=np.einsum('ai,bj->abij',DL,L).reshape(nq*nq,-1); N2=np.einsum('ai,bj->abij',L,DL).reshape(nq*nq,-1); wq=np.outer(wg,wg).ravel()
        s.Q=[]
        for e in range(ne):
            x,z=X[e],Z[e]; xq,zq=s.N@x,s.N@z; J=np.array([[N1@x,N2@x],[N1@z,N2@z]]); det=J[0,0]*J[1,1]-J[0,1]*J[1,0]
            iJ=np.array([[J[1,1],-J[0,1]],[-J[1,0],J[0,0]]])/det
            Gx=iJ[0,0][:,None]*N1+iJ[1,0][:,None]*N2; Gz=iJ[0,1][:,None]*N1+iJ[1,1][:,None]*N2
            s.Q.append((xq,zq,np.abs(det)*wq,np.stack([s.N,Gx,Gz],1)))
        s.constraints()
    def constraints(s):
        P=s.P; x,z=s.pts.T; n=s.nn; r=np.hypot(x,z); R=np.hypot(x,z+P.R); eps=1e-7
        ax=np.abs(x)<eps*r; pl=np.abs(z+P.R)<eps*P.R; hh=np.abs(r/(P.mu/2)-1)<1e-6; hc=np.abs(R/2-1)<1e-6
        ro,co,va=[],[],[]; c=0
        def add(rows,vals):
            nonlocal c
            for a,b in zip(rows,vals): ro.append(a); co.append(c); va.append(b)
            c+=1
        for i in range(n):
            b=5*i
            if hh[i] or hc[i]:
                nx,nz=(x[i]/r[i],z[i]/r[i]) if hh[i] else (x[i]/R[i],(z[i]+P.R)/R[i])
                if ax[i]: add([b,b+2],[1,1]); add([b+1,b+4],[1,1])
                else:
                    # K = a0 n n + k t t ; t=(-nz,nx)
                    add([b,b+1,b+2,b+3],[1,nx*nx,nz*nz,nx*nz]); add([b+1,b+2,b+3],[nz*nz,nx*nx,-nx*nz]); add([b+4],[1])
            elif ax[i]: add([b],[1]); add([b+1,b+4],[1,1]); add([b+2],[1])
            elif pl[i]: add([b],[1]); add([b+1],[1]); add([b+2],[1]); add([b+4],[1])
            else:
                for k in range(5): add([b+k],[1])
        s.C=sps.csr_matrix((va,(ro,co)),shape=(5*n,c)); s.nd=c
comp=[(0,0),(1,1),(3,3),(1,3),(2,2)]
EK=np.zeros((5,4,4))
for c,(a,b) in enumerate(comp): EK[c,a,b]=1; EK[c,b,a]=1
def maps(lnN,lnu,xq):
    """T[q,c,a,b,jet,comp]: covariant derivative (factor u^-2 removed) as linear map of jets (value,d_rho,d_z)"""
    n=xq.size; ph=np.zeros((4,n)); ph[1],ph[3]=2*lnu; nu=np.zeros((4,n)); nu[1],nu[3]=lnN
    T=np.zeros((n,4,4,4,3,5)); d=np.eye(4); d[0,0]=0
    for c in range(5):
        K=EK[c].copy(); a0=K[0,0]; K[0,0]=0
        T[:,1,:,:,1,c]+=EK[c]; T[:,3,:,:,2,c]+=EK[c]
        v=np.einsum('jn,ji->ni',nu,K)-a0*nu.T; T[:,0,0,:,0,c]+=v; T[:,0,:,0,0,c]+=v
        S=np.zeros((4,4)); S[1,2]=S[2,1]=K[1,1]-K[2,2]; S[2,3]=S[3,2]=K[1,3]; T[:,2,:,:,0,c]+=S[None]/xq[:,None,None]
        pK=np.einsum('dn,dj->nj',ph,K)
        t=-np.einsum('in,cj->ncij',ph,K)-np.einsum('jn,ic->ncij',ph,K)+np.einsum('ci,nj->ncij',d,pK)+np.einsum('cj,ni->ncij',d,pK)
        T[...,0,c]+=t
    return T
class Prob:
    def __init__(s,P,p,nu=-.1,**kw):
        s.P=P; s.M=M=Mesh(P,p,**kw); s.nu=nu; nb=(p+1)**2; I,Jj,V=[],[],[]; n5=5*M.nn
        M1v,M2v=[],[]; bE=np.zeros(n5); bT=np.zeros(n5); s.dat=[]; I4=np.eye(4); s.TT=0.; s.cst=0.
        ip=np.array([1,1,1,2,1.])
        for e,(xq,zq,wq,Pq) in enumerate(M.Q):
            N,u,lN,lu,E,th,w=fields(P,xq,zq); T=maps(lN,lu,xq); nq=xq.size
            W1=N*u**2*xq*wq; W0=N*u**6*xq*wq
            Tf=T.reshape(nq,64,15); dv=np.einsum('qaabjc->qbjc',T).reshape(nq,4,15); dt=np.einsum('qcaajk->qcjk',T).reshape(nq,4,15); Tp=np.transpose(T,(0,2,3,1,4,5)).reshape(nq,64,15)  # Tp[i,j,l]=T[l,i,j]
            Q=np.einsum('q,qxa,qxb->qab',W1,Tf,.5*Tf-Tp,optimize=True)
            Q+=np.einsum('q,qxa,qxb->qab',W1,dv,dv+.5*dt,optimize=True)+np.einsum('q,qxa,qxb->qab',W1,dt,.5*dv-.5*dt,optimize=True)
            # index a: test h, b: trial k. -T_k[i,j,l]T_h[l,i,j]: Tf[(i,j,l)] of k times Tp of h -> need test on Tp
            Q+=np.einsum('q,qxa,qxb->qab',W1,Tf,Tp,optimize=True)-np.einsum('q,qxa,qxb->qab',W1,Tp,Tf,optimize=True)
            trE=E[0]+E[1]+E[2]+E[4]; tr=np.array([1,1,1,0,1.]); Rs=12-trE; Ric=E.copy()
            for c in (0,1,2,4): Ric[c]+=3-.5*trE
            Q[:,:5,:5]+=np.einsum('q,a,bq->qab',.5*W0,tr,Ric*ip[:,None])+np.einsum('q,ab->qab',W0*(3-.5*Rs),np.diag(ip))
            Jm=np.einsum('qji,kc->qjkic',Pq,np.eye(5)).reshape(nq,15,5*nb)
            Ke=Jm.reshape(-1,5*nb).T@(np.einsum('qab,qbi->qai',Q,Jm,optimize=True).reshape(-1,5*nb))
            dof=(5*M.ids[e][:,None]+np.arange(5)).ravel(); I.append(np.repeat(dof,5*nb)); Jj.append(np.tile(dof,5*nb)); V.append(Ke.ravel())
            Nn=Pq[:,0]; m0=Nn.T@((W0*w**(-2*nu-3))[:,None]*Nn); m2=Nn.T@((W0*w**(2*(nu-2)+3))[:,None]*Nn)
            M1v.append(np.einsum('ij,cd->icjd',m0,np.diag(ip)).ravel()); M2v.append(np.einsum('ij,cd->icjd',m2,np.diag(ip)).ravel())
            np.add.at(bE,dof,(Nn.T@(W0*E*ip[:,None]).T).ravel()); np.add.at(bT,dof,(Nn.T@(W0*th*ip[:,None]).T).ravel())
            if th.any():
                c=chi012(np.hypot(xq,zq)/(4*P.mu))[0]; ok=c>1e-13; s.cst+=(W0[ok]*(ip[:,None]*th[:,ok]**2).sum(0)/c[ok]).sum()*2*math.pi/(P.B*P.Ms)
            s.dat.append((W1,W0,T,E,th,N,u,dof,Pq))
        I=np.concatenate(I); Jj=np.concatenate(Jj); mk=lambda v:(M.C.T @ sps.csr_matrix((np.concatenate(v),(I,Jj)),shape=(n5,n5))@M.C).tocsc()
        s.K=mk(V); s.M1=mk(M1v); s.M2=mk(M2v); s.bE=M.C.T@bE; s.bT=M.C.T@bT
        s.scale=1/np.sqrt(np.maximum(s.M1.diagonal(),1e-300))
    def lu(s,border=True):
        S=sps.diags(s.scale); d2=1/np.sqrt(np.maximum((S@s.M2@S).diagonal()*0+ (S@abs(s.K)@S).diagonal(),1e-300)); S=sps.diags(s.scale)
        A=S@s.K@S; b=s.scale*s.bT; r=1/np.sqrt(abs(A).max(axis=1).toarray().ravel()); s.S=s.scale*r; A=sps.diags(r)@A @ sps.diags(r); b=b*r; nb=np.linalg.norm(b); s.nbT=nb
        if border: A=sps.bmat([[A,-b[:,None]/nb],[b[None]/nb,None]])
        return spl.splu(A.tocsc(),permc_spec='COLAMD')
    def solve(s,f,lu=None,g=0.):
        """K u - lam bT = f, bT.u=g"""
        lu=lu or s.LU; y=lu.solve(np.concatenate([f*s.S,[g/s.nbT]])); return y[:-1]*s.S,y[-1]/s.nbT
    def constant(s,border=True,it=60,seed=0):
        """sup |u|_{L2,nu}/|f|_{L2,nu-2} for the bordered (with lambda) or plain problem"""
        lu=s.lu(border); S=s.S; rng=np.random.default_rng(seed); n=s.K.shape[0]; ex=1 if border else 0
        M2lu=None
        x=rng.normal(size=n)*S; last=0
        def sol(f,tr):
            y=lu.solve(np.concatenate([f*S,np.zeros(ex)]),'T' if tr else 'N'); return y[:n]*S
        for k in range(it):
            f=s.M2@x; u=sol(f,False); nf=math.sqrt(x@f); c=math.sqrt(u@(s.M1@u))/nf; v=sol(s.M1@u,True); x=v/np.sqrt(v@(s.M2@v))
            if abs(c-last)<1e-6*c: break
            last=c
        return c
    def residual(s,ured,lam):
        """r(v)=int <F(g~+u)-lam Theta, v>_g dv_g in first-order weak form"""
        U=s.M.C@ured; r=np.zeros(U.size); I4=np.eye(4); mx=0
        for (W1,W0,T,E,th,N,u,dof,Pq) in s.dat:
            nq=W1.size; ue=U[dof].reshape(-1,5); jets=np.einsum('qji,ic->qjc',Pq,ue); k=np.einsum('qc,cab->qab',jets[:,0],EK); mx=max(mx,abs(k).max())
            dk=np.einsum('qcabjk,qjk->qcab',T,jets,optimize=True)/(u**2)[:,None,None,None]     # true frame derivative
            G=I4+k; Gi=np.linalg.inv(G); J=np.sqrt(np.linalg.det(G)); W=W0*J
            Cl=.5*(np.einsum('qbdc->qdbc',dk)+np.einsum('qcdb->qdbc',dk)-dk); C=np.einsum('qad,qdbc->qabc',Gi,Cl)  # C^a_bc
            # test jets
            v=np.zeros((nq,4,4,15)); v[...,:5]=np.transpose(EK,(1,2,0))[None]; dvv=(T/(u**2)[:,None,None,None,None,None]).reshape(nq,4,4,4,15)
            # Ric(g)=Ric~+D_a C^a_bc-D_c C^a_ab+CC ; pair with V^{bc}=Gi v Gi-1/2 tr(Gi v)Gi  (dv_g)
            Vf=np.einsum('qab,qbcx,qcd->qadx',Gi,v,Gi,optimize=True); t=np.einsum('qab,qabx->qx',Gi,v); V=Vf-.5*t[:,None,None,:]*Gi[...,None]
            dGi=-np.einsum('qab,qcbd,qde->qcae',Gi,dk,Gi,optimize=True); dJ=.5*np.einsum('qab,qcab->qc',Gi,dk)
            dVf=np.einsum('qcab,qbdx,qde->qcaex',dGi,v,Gi,optimize=True)+np.einsum('qab,qcbdx,qde->qcaex',Gi,dvv,Gi,optimize=True)+np.einsum('qab,qbdx,qcde->qcaex',Gi,v,dGi,optimize=True)
            dt=np.einsum('qcab,qabx->qcx',dGi,v)+np.einsum('qab,qcabx->qcx',Gi,dvv)
            dV=dVf-.5*np.einsum('qcx,qab->qcabx',dt,Gi)-.5*np.einsum('qx,qcab->qcabx',t,dGi)+np.einsum('qc,qabx->qcabx',dJ,V)
            trE=E[0]+E[1]+E[2]+E[4]; Et=np.einsum('cq,cab->qab',E,EK); Rt=Et+(3-.5*trE)[:,None,None]*I4
            Ca=np.einsum('qaab->qb',C)
            CC=np.einsum('qa,qabc->qbc',Ca,C)-np.einsum('qacd,qdab->qbc',C,C,optimize=True)
            val=np.einsum('qbc,qbcx->qx',Rt+CC,V)-np.einsum('qabc,qabcx->qx',C,dV,optimize=True)+np.einsum('qb,qcbcx->qx',Ca,dV)
            val+=3*t                                                # <3g,v>_g ; <Ein,v>_g=<Ric,v-1/2 tr v g>
            Wg=np.einsum('qaab->qb',dk)                             # W=div~ u
            dgv=np.einsum('qab,qabjx->qjx',Gi,dvv)-np.einsum('qab,qdab,qdjx->qjx',Gi,C,v,optimize=True)-np.einsum('qab,qdaj,qbdx->qjx',Gi,C,v,optimize=True)
            val+=np.einsum('qjk,qj,qkx->qx',Gi,Wg,dgv,optimize=True)
            Th=np.einsum('cq,cab->qab',th,EK); val-=lam*np.einsum('qab,qabx->qx',Th,Vf)
            np.add.at(r,dof,np.einsum('q,qx,qji->ijx',W,val,np.zeros((nq,3,Pq.shape[2]))).ravel()*0 if False else np.einsum('qjk,qji->ik',(W[:,None]*val).reshape(nq,3,5),Pq,optimize=True).ravel())
        return s.M.C.T@r,mx
    def nonlinear(s,it=30,tol=1e-11,verbose=False):
        s.LU=s.lu(True); u=np.zeros(s.K.shape[0]); lam=0.; hist=[]
        for k in range(it):
            r,mx=s.residual(u,lam); du,dl=s.solve(-r,g=-(s.bT@u)); u=u+du; lam+=dl; hist.append(lam)
            nd=math.sqrt(abs(du@(s.M1@du)))/max(math.sqrt(abs(u@(s.M1@u))),1e-300)
            if verbose: print('   it',k,'lam',lam,'max|u|',mx,'rel. step',nd,flush=True)
            if nd<tol: break
        return u,lam,mx,nd
