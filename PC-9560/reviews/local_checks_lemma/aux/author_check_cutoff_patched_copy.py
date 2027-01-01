"""Checks for the cut-off lemma of Section 4 (Lemma 4.5).   usage: check_cutoff.py [part ...]   (default: all parts)
 sym : exact (CAS) check of div Z = K, of the boundary identities <Z,n> = -k_g on Dirichlet and Neumann boundaries, and of identity (L3)
 max : phi'^2 - (3/2) psi'' <= 3 pi^2/4 for phi = cos(pi x/2), psi = phi^2 (exact), 3 pi^2/4 < 8
 pde : spectral solution v of the regularized 4-Laplace equation on curved rectangles (K != 0, k_g != 0), J(Phi) computed directly and compared with the bound
 fem : the statement of the lemma on random surfaces with holes (P1 elements, minimum of J over all admissible Phi)"""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]
import sys, numpy as np
parts=sys.argv[1:] or ['sym','max','pde','fem']; ok=True
def rep(c,s):
    global ok; ok&=bool(c); print(('ok   ' if c else 'FAIL ')+s)
if 'sym' in parts or 'max' in parts: import sympy as sp
if 'max' in parts:
    X=sp.symbols('X',real=True); ph=sp.cos(sp.pi*X/2); q=sp.diff(ph,X)**2-sp.Rational(3,2)*sp.diff(ph**2,X,2)
    S=sp.simplify(q-(3*sp.pi**2/4-sp.Rational(5,4)*sp.pi**2*sp.sin(sp.pi*X/2)**2)); rep(S==0,"phi'^2-(3/2)psi'' = 3 pi^2/4 - (5/4) pi^2 sin^2(pi x/2) <= 3 pi^2/4"); rep(3*sp.pi**2/4<8,'3 pi^2/4 < 8')
if 'sym' in parts:
    import random; random.seed(7)
    x,y,eps,p,sg=sp.symbols('x y epsilon p sigma',positive=True); w=sp.Function('w')(x,y); v=sp.Function('v')(x,y); phi=sp.Function('phi'); E=sp.exp(2*w)
    grad=lambda f:(sp.diff(f,x)/E,sp.diff(f,y)/E); dot=lambda a,b:E*(a[0]*b[0]+a[1]*b[1]); div=lambda a:(sp.diff(E*a[0],x)+sp.diff(E*a[1],y))/E
    wx,wy=sp.diff(w,x),sp.diff(w,y); K=-(sp.diff(w,x,2)+sp.diff(w,y,2))/E
    D=lambda a,b:tuple(a[0]*sp.diff(b[i],x)+a[1]*sp.diff(b[i],y)+(wx*a[0]+wy*a[1])*b[i]+(wx*b[0]+wy*b[1])*a[i]-(a[0]*b[0]+a[1]*b[1])*(wx,wy)[i] for i in (0,1))   # nabla_a b
    al=sp.Function('alpha')(x,y); nu=(sp.exp(-w)*sp.cos(al),sp.exp(-w)*sp.sin(al)); Z=[a-b*div(nu) for a,b in zip(D(nu,nu),nu)]
    rep(sp.simplify(div(Z)-K)==0,'div(D_nu nu - nu div nu) = K for every unit field nu')
    # boundary {y=0}, W = {y>0}, outer conormal n = -e^{-w} d_y, k_g = -e^{-w} w_y.   <Z,n> = -e^{w} Z^y
    kg=-sp.exp(-w)*wy; Zn=-sp.exp(w)*Z[1]
    dirich=Zn.doit().subs([(sp.diff(al,x),0),(al,sp.pi/2)]); neum=Zn.doit().subs([(sp.diff(al,x),0),(al,0)]); neum2=Zn.doit().subs([(sp.diff(al,x),0),(al,sp.pi)])
    rep(all(sp.simplify(q+kg)==0 for q in (dirich,neum,neum2)),'<Z,n> = -k_g if nu is normal (Dirichlet) or tangent (Neumann, both directions) to the boundary')
    # identity (L3): the equation is used in the form  t div nu + m d_nu t = 0, m = 1+(p-2) eta
    t=sp.sqrt(dot(grad(v),grad(v))); nuv=[a/t for a in grad(v)]; eta=t**2/(eps**2+t**2); m=1+(p-2)*eta; pp=(p-1)/(p-2); gt=grad(t); dnt=dot(nuv,gt); perp2=dot(gt,gt)-dnt**2; dn=div(nuv)
    s_=sp.symbols('s_'); f1=sp.diff(phi(s_),s_).subs(s_,v); f2=sp.diff(phi(s_),s_,2).subs(s_,v); psi=phi(v)**2; psi1=2*phi(v)*f1; psi2=2*f1**2+2*phi(v)*f2
    etap=2*eps**2*t/(eps**2+t**2)**2; Zv=[a-b*dn for a,b in zip(D(nuv,nuv),nuv)]; gP=grad(phi(v)*sp.sqrt(eta))
    expr=dot(gP,gP)-(dot(grad(psi*eta),Zv)+pp*div([eta*psi1*a for a in grad(v)])+eta*t**2*(f1**2-pp*psi2)-pp*psi1*etap*t*dnt-psi*etap/t*(dnt**2*(m-(1-eta)/2)+perp2*(1+eta)/2))
    pde=t*dn+m*dnt; vyy=sp.symbols('vyy'); q=lambda:sp.Rational(random.randint(1,9)*random.choice((-1,1)),random.randint(2,7))
    for trial in range(3):
        J={(F,i,j):q() for F,n in ((w,1),(v,2)) for i in range(n+1) for j in range(n+1-i)}; pv=[4,sp.Rational(5,2),sp.Rational(13,2)][trial]; ev=q()**2; fv=[q() for _ in range(3)]
        def at(ex,vy):
            rp=[]
            for F,n in ((v,2),(w,1)):
                for tot in range(n,0,-1):
                    for i in range(tot,-1,-1):
                        d=F; d=sp.diff(d,x,i) if i else d; d=sp.diff(d,y,tot-i) if tot-i else d; rp.append((d,vy if (F==v and i==0 and tot==2) else J[(F,i,tot-i)]))
            return ex.doit().subs([(f2,fv[2]),(f1,fv[1]),(phi(v),fv[0])]).subs(rp).subs([(v,J[(v,0,0)]),(w,0)]).subs({p:pv,eps:ev})
        sol=sp.solve(sp.together(at(pde,vyy)),vyy)[0]; r=at(expr,sol); rep(abs(sp.N(r,40))<1e-30,f'identity (L3) at a random jet, p = {pv}')
if 'pde' in parts:
    def cheb(N):
        th=np.pi*np.arange(N+1)/N; X=np.cos(th); c=np.r_[2,np.ones(N-1),2]*(-1)**np.arange(N+1); dX=X[:,None]-X[None]; Dm=np.outer(c,1/c)/(dX+np.eye(N+1)); Dm-=np.diag(Dm.sum(1))
        wq=np.zeros(N+1); vv=np.ones(N-1); kk=np.arange(1,N//2)
        for k in kk: vv-=2*np.cos(2*k*th[1:-1])/(4*k*k-1)
        vv-=np.cos(N*th[1:-1])/(N*N-1); wq[0]=wq[-1]=1/(N*N-1); wq[1:-1]=2*vv/N
        return (X+1)/2,2*Dm,wq/2
    N=30; X1,D1,q1=cheb(N); X,Y=np.meshgrid(X1,X1,indexing='ij'); I=np.eye(N+1); Dx=np.kron(D1,I); Dy=np.kron(I,D1); Q=np.kron(q1,q1); xx,yy=X.ravel(),Y.ravel()
    bx=(xx==0)|(xx==1); by=((yy==0)|(yy==1))&~bx
    for lab,wf in (('w1',lambda x,y:.5*np.sin(2*x+3*y)),('w2',lambda x,y:-.8*np.exp(-4*((x-.3)**2+(y-.2)**2))+.4*x*y),('w3',lambda x,y:.6*np.cos(4*x)*y-.5*x)):
        w=wf(xx,yy); e2=np.exp(-2*w); L1=.8
        for ep in (.3,.03):
            v=L1*xx
            for it in range(60):
                vx,vy=Dx@v,Dy@v; s=ep**2+e2*(vx**2+vy**2); F=Dx@(s*vx)+Dy@(s*vy)
                Jm=Dx@(s[:,None]*Dx+2*(e2*vx)[:,None]*(vx[:,None]*Dx+vy[:,None]*Dy))+Dy@(s[:,None]*Dy+2*(e2*vy)[:,None]*(vx[:,None]*Dx+vy[:,None]*Dy))
                F[bx]=(v-L1*xx)[bx]; Jm[bx]=np.eye(len(v))[bx]; F[by]=vy[by]; Jm[by]=Dy[by]
                dv=np.linalg.solve(Jm,-F); v=v+dv
                if np.abs(dv).max()<1e-11: break
            vx,vy=Dx@v,Dy@v; t2=e2*(vx**2+vy**2); eta=t2/(ep**2+t2); Phi=np.cos(np.pi*v/(2*L1))*np.sqrt(eta)
            wx,wy=Dx@w,Dy@w; lap=Dx@wx+Dy@wy
            V=lambda f:f.reshape(N+1,N+1)
            i0=np.where(X1==0)[0][0]; i1=np.where(X1==1)[0][0]
            Jv=Q@((Dx@Phi)**2+(Dy@Phi)**2-lap*Phi**2)+q1@(-(V(wx*Phi**2))[i0])+q1@((V(wy*Phi**2))[:,i1]-(V(wy*Phi**2))[:,i0])     # Phi = 0 at x=1
            dA=np.exp(2*w); bound=.75*np.pi**2/L1**2*(Q@(eta*t2*dA))+9*ep**2*np.pi**2/(4*L1**2)*(Q@(np.sin(np.pi*v/(2*L1))**2*eta**2*dA)); Kr=(-lap*e2).min(),(-lap*e2).max()
            rep(Jv<=bound,f'{lab}, eps={ep}: J(Phi) = {Jv:.5f} <= bound {bound:.5f}   (K in [{Kr[0]:.1f},{Kr[1]:.1f}], Newton steps {it+1}, min |Dv| on x=0: {np.sqrt(V(t2)[i0].min()):.3f}; min |Dv| over ALL nodes: {np.sqrt(t2.min()):.3f})')
if 'fem' in parts:
    import scipy.sparse as sps, scipy.sparse.linalg as spl
    from scipy.sparse.csgraph import dijkstra
    n=48; nx,ny=n+1,n; h=1/n; X,Y=np.meshgrid(np.arange(nx)/n,np.arange(ny)/n,indexing='ij'); idx=np.arange(nx*ny).reshape(nx,ny); N=nx*ny; rng=np.random.default_rng(3); worst=-1e9; used=indef=0; viol=0
    while used<40:
        w=np.zeros((nx,ny)); amp=rng.choice([.3,.8,1.8])
        for _ in range(rng.integers(2,9)):
            cx,cy,s=rng.uniform(-.1,1.1),rng.uniform(0,1),rng.uniform(.06,.35); w+=rng.uniform(-amp,amp)*np.exp(-((X-cx)**2+((Y-cy+.5)%1-.5)**2)/(2*s*s))
        cell=np.ones((n,ny),bool); diag=np.zeros(N)
        for _ in range(rng.integers(0,4)):
            i0,j0,wi,wj=rng.integers(5,38),rng.integers(0,ny),rng.integers(3,12),rng.integers(3,16)
            if i0+wi>=n-2 or not cell[np.ix_(range(i0-2,i0+wi+2),(j0-2+np.arange(wj+4))%ny)].all(): continue
            cell[np.ix_(range(i0,i0+wi),(j0+np.arange(wj))%ny)]=False
            for i in (i0,i0+wi):
                for j in (j0,j0+wj): diag[idx[i,j%ny]]-=np.pi/2                 # exterior angle at the corners of the hole
        I,J=np.nonzero(cell); a,b,c,d=idx[I,J],idx[I+1,J],idx[I+1,(J+1)%ny],idx[I,(J+1)%ny]; act=np.zeros(N,bool); act[np.r_[a,b,c,d]]=True; wv=w.ravel(); R_,C_,V_=[],[],[]
        for T,G in ((np.array([a,b,c]),np.array([[-1,0],[1,-1],[0,1]])/h),(np.array([a,c,d]),np.array([[0,-1],[1,0],[-1,1]])/h)):
            S=G@G.T*h*h/2; gw=sum(np.outer(wv[T[k]],G[k]) for k in range(3))@G.T*h*h/2
            for i in range(3):
                for j in range(3): R_.append(T[i]);C_.append(T[j]);V_.append(S[i,j]+(gw[:,i]+gw[:,j])/3)
        A=sps.csr_matrix((np.concatenate(V_),(np.concatenate(R_),np.concatenate(C_))),shape=(N,N))+sps.diags(diag)
        ew=np.exp(w); r_,c_,l_=[],[],[]; na=act.reshape(nx,ny)
        for di,dj in ((1,0),(0,1),(1,1),(1,-1)):
            i,j=np.nonzero(na[:nx-di]); i2,j2=i+di,(j+dj)%ny; g=na[i2,j2].copy()
            if di and dj: g&=cell[np.minimum(i,n-1),(j if dj>0 else (j-1)%ny)]
            i,j,i2,j2=i[g],j[g],i2[g],j2[g]; r_.append(idx[i,j]);c_.append(idx[i2,j2]);l_.append(h*np.hypot(di,dj)*(ew[i,j]+ew[i2,j2])/2)
        dist=dijkstra(sps.csr_matrix((np.concatenate(l_),(np.concatenate(r_),np.concatenate(c_))),shape=(N,N)),directed=False,indices=idx[0],min_only=True)
        rho=rng.uniform(.3,.98)*min(dist[act].max(),dist[idx[-1]].min()); f=act&(dist<rho); f[idx[0]]=False; f=np.nonzero(f)[0]
        if len(f)<40: continue
        Af=A[f][:,f].toarray(); Af=(Af+Af.T)/2
        try: L_=np.linalg.cholesky(Af)
        except np.linalg.LinAlgError: indef+=1; continue                     # indefinite form: infimum -infinity, nothing to test
        rhs=-A[f][:,idx[0]]@np.ones(ny); U=np.zeros(N); U[idx[0]]=1; U[f]=np.linalg.solve(Af,rhs); used+=1
        ratio=(U@(A@U))/(.75*np.pi**2*(wv[act&(dist<rho)]*0+np.exp(2*wv[act&(dist<rho)])).sum()*h*h/rho**2); worst=max(worst,ratio); viol+=ratio>1
    rep(viol==0,f'{used} random surfaces with definite form ({indef} indefinite, infimum -infinity): largest (min J)/(bound) = {worst:.3f}')
print('ALL PASS' if ok else 'SOME CHECK FAILED'); sys.exit(0 if ok else 1)
