"""Independent computation of rho_bar for one of the random surfaces: own code (reviewer K).
Triangular Lagrange elements of order k (each cell of an own grid is cut into 2 triangles), own gluing of the slits by explicit coordinate rules, exterior region
r > R meshed up to r = 12 R (graded) with the Robin condition d_x(u-rho) = -(u-rho) there (exact for the first mode, error of the second mode 12^-4);
no Dirichlet-to-Neumann map, no static condensation, scipy's splu.  Only setup() (geometry and coefficients) is taken from the script under review."""
import sys, os, time
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
sys.path.insert(0,'/tmp/refK_round5/section11/checks')
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spla
import check_random_surfaces as C
R, r0 = C.R, C.r0
def lattice(k): return [(a,b) for a in range(k+1) for b in range(k+1-a)]
def basis(k, X, Y):
    """values and derivatives at (X,Y) in the reference triangle of the Lagrange basis on the lattice (a/k,b/k)"""
    L=lattice(k); P=np.array(L)/k; e=[(i,j) for i in range(k+1) for j in range(k+1-i)]
    V=np.array([[x**i*y**j for i,j in e] for x,y in P]); Ci=np.linalg.inv(V)
    M=np.stack([X**i*Y**j for i,j in e],-1)
    Mx=np.stack([i*X**max(i-1,0)*Y**j if i else 0*X for i,j in e],-1); My=np.stack([j*X**i*Y**max(j-1,0) if j else 0*X for i,j in e],-1)
    return M@Ci, Mx@Ci, My@Ci
def triquad(n):
    x,w=np.polynomial.legendre.leggauss(n); x=(x+1)/2; w=w/2
    A,B=np.meshgrid(x,x,indexing='ij'); W=np.outer(w,w)*(1-A); return A.ravel(), (B*(1-A)).ravel(), W.ravel()
def solve(seed, AMP, k, m=1, ext=36, rout=12., verbose=True):
    t0=time.time(); (Nx,Nt,holes,handles),A,kind,par=C.setup(seed,AMP)
    # own grid: every cell of the original grid is divided into m x m cells; x-nodes outside: graded
    hx=(np.log(R)-np.log(r0))/Nx/m; NX=Nx*m; NT=Nt*m; ht=np.pi/NT
    xi=np.log(r0)+hx*np.arange(NX+1); q=np.linspace(0,1,ext+1); L=np.log(rout)
    # exterior nodes: first step about hx, growing
    lo,hi=1.0001,2.
    for _ in range(200):
        g=(lo+hi)/2; s=hx*(g**ext-1)/(g-1)
        if s>L: hi=g
        else: lo=g
    st=hx*g**np.arange(ext); st*=L/st.sum(); xe=np.log(R)+np.cumsum(st); xs=np.concatenate([xi,xe]); NA=NX+ext
    act=np.ones((NA,NT),bool)
    for i0,i1,j0,j1,typ in holes: act[i0*m:i1*m,j0*m:j1*m]=False
    I,J=np.where(act); I=np.repeat(I,2); J=np.repeat(J,2); up=np.tile([0,1],len(I)//2)
    # triangle 0: corners (I,J),(I+1,J),(I,J+1);   triangle 1: corners (I+1,J+1),(I,J+1),(I+1,J)
    lat=np.array(lattice(k)); nl=len(lat)
    gi=np.where(up[:,None]==0,k*I[:,None]+lat[:,0],k*(I[:,None]+1)-lat[:,0]); gj=np.where(up[:,None]==0,k*J[:,None]+lat[:,1],k*(J[:,None]+1)-lat[:,1])
    W=k*NT+1; H=k*NA+1; nid=gi*W+gj; nmax=W*H; extra=nmax
    parent={}
    def find(a):
        while parent.get(a,a)!=a: a=parent[a]
        return a
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b: parent[max(a,b)]=min(a,b)
    for (k1,a1,k2,a2,n,typ) in handles:
        n_=n*m*k; i1,j1,i2,j2=k1*m*k,a1*m*k,k2*m*k,a2*m*k
        # two copies of the nodes inside each slit: 'below' keeps the number, 'above' gets a new one
        offs={}
        for (ii,jj) in ((i1,j1),(i2,j2)):
            offs[(ii,jj)]=extra-(ii*W+jj); extra+=n_+1
            sel=(gi==ii)&(gj>jj)&(gj<jj+n_)&(I[:,None]*k>=ii)               # triangles above the slit
            nid[sel]+=offs[(ii,jj)]
        below1=lambda s: i1*W+j1+s; above1=lambda s: i1*W+j1+s+(offs[(i1,j1)] if 0<s<n_ else 0)
        below2=lambda s: i2*W+j2+s; above2=lambda s: i2*W+j2+s+(offs[(i2,j2)] if 0<s<n_ else 0)
        for s in range(n_+1):
            if typ=='cross': union(below1(s),above2(s)); union(above1(s),below2(s))       # going up through slit 1 one comes out above slit 2
            else: union(below1(s),below2(n_-s)); union(above1(s),above2(n_-s))            # half turn
    if parent:
        keys=np.array(list(parent.keys())); vals=np.array([find(a) for a in keys]); mp=np.arange(extra); mp[keys]=vals; nid=mp[nid]
    # Dirichlet nodes: axis, circles of the axis
    dmask=np.zeros((H,W),bool); dmask[:,0]=dmask[:,-1]=True
    for i0,i1,j0,j1,typ in holes:
        if typ=='D': dmask[i0*m*k:i1*m*k+1,j0*m*k:j1*m*k+1]=True
    D=np.zeros(extra,bool); D[np.where(dmask.ravel())[0]]=True
    # assembly
    qx,qy,qw=triquad(k+2); B,Bx,By=basis(k,qx,qy); hh=np.diff(xs)[I]; sg=np.where(up==0,1.,-1.); x00=np.where(up==0,xs[I],xs[I+1]); t00=np.where(up==0,J*ht,(J+1)*ht)
    rows=[];cols=[];dat=[]
    for c in range(0,len(I),20000):
        sl=slice(c,c+20000); X=x00[sl,None]+sg[sl,None]*hh[sl,None]*qx; Y=t00[sl,None]+sg[sl,None]*ht*qy
        inside=I[sl]<NX; a=np.ones_like(X); b=np.ones_like(X); d=np.zeros_like(X)
        if inside.any(): a[inside],b[inside],d[inside]=A(X[inside],Y[inside])
        w=qw*(hh[sl,None]*ht); Gx=(sg[sl]/hh[sl])[:,None,None]*Bx; Gy=(sg[sl]/ht)[:,None,None]*By
        Kx=(a*w)[...,None]*Gx+(d*w)[...,None]*Gy; Ky=(d*w)[...,None]*Gx+(b*w)[...,None]*Gy
        K=np.einsum('eqi,eqj->eij',Gx,Kx,optimize=True)+np.einsum('eqi,eqj->eij',Gy,Ky,optimize=True)
        n_=nid[sl]; rows.append(np.repeat(n_,nl,1).ravel()); cols.append(np.tile(n_,(1,nl)).ravel()); dat.append(K.ravel())
    M=sps.coo_matrix((np.concatenate(dat),(np.concatenate(rows),np.concatenate(cols))),shape=(extra,extra)).tocsr()
    # outer boundary: d_x u = 2 rho - u  at r = rout*R ;  1d mass matrix of order k
    r1=rout*R; gx,gw=np.polynomial.legendre.leggauss(k+3); gx=(gx+1)/2; gw=gw/2; eq=np.arange(k+1)/k; V=np.vander(eq,k+1); B1=np.vander(gx,k+1)@np.linalg.inv(V)
    top=(k*NA)*W+np.arange(W); rhs=np.zeros(extra); mr=[];mc=[];md=[]
    for j in range(NT):
        nn=top[k*j:k*j+k+1]; mm=(B1.T*(gw*ht))@B1; mr.append(np.repeat(nn,k+1)); mc.append(np.tile(nn,k+1)); md.append(mm.ravel()); rhs[nn]+=(B1.T*(gw*ht))@(2*r1*np.sin(ht*(j+gx)))
    M2=M+sps.coo_matrix((np.concatenate(md),(np.concatenate(mr),np.concatenate(mc))),shape=(extra,extra)).tocsr()
    used=np.zeros(extra,bool); used[nid.ravel()]=True; fr=np.where(used&~D)[0]
    lu=spla.splu(M2[fr][:,fr].tocsc(),permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0.,options=dict(SymmetricMode=True)); u=np.zeros(extra); v=lu.solve(rhs[fr]); v+=lu.solve(rhs[fr]-M2[fr][:,fr]@v); u[fr]=v
    # evaluation
    inn=I<NX; ue=u[nid[inn]]; fine=lattice(2*k); fx=np.array(fine)/(2*k); Bf,_,_=basis(k,fx[:,0],fx[:,1]); mx=mn=0.; arg=None
    for c in range(0,len(ue),50000):
        vv=ue[c:c+50000]@Bf.T
        if vv.max()>mx: mx=vv.max(); e,p=np.unravel_index(vv.argmax(),vv.shape); e+=c; arg=(x00[inn][e]+sg[inn][e]*hh[inn][e]*fx[p,0], t00[inn][e]+sg[inn][e]*ht*fx[p,1])
        mn=min(mn,vv.min())
    trace=u[(k*NX)*W+np.arange(W)]                                 # nodes on r = R
    BB=np.vander(np.arange(2*k+1)/(2*k),k+1)@np.linalg.inv(V); mR=max((BB@trace[k*j:k*j+k+1]).max() for j in range(NT))
    # sine coefficients on r = R from the trace (Gauss quadrature)
    n=np.arange(1,401); a=np.zeros(400)
    for j in range(NT):
        t=ht*(j+gx); a+=(2/np.pi)*(np.sin(np.outer(n,t))*(gw*ht))@(B1@trace[k*j:k*j+k+1])
    a[0]-=R
    th=np.linspace(0,np.pi,1441); zb=2*R*np.cos(th)-(a*np.cos(np.outer(th,n))*2.**(-n)).sum(1)     # conjugate of a_n (R/r)^n sin n theta is -a_n (R/r)^n cos n theta
    # check of the sign: d_theta zbar = - r d_r rhobar
    flux=-(M@u)[D].sum()      # includes the part of the axis outside r = R
    flR=sum(((gw*ht)*0).sum() for _ in [0])
    # flux through r = R from the coefficients: int_0^pi d_x u dtheta = 2R - sum_{n odd} 2 a_n
    fluxR=2*R-2*a[(n%2)==1].sum()
    Wc=[1.06,1.1,1.2,1.4,1.7,2.,5**.5,3.,5.]; ph=np.linspace(-np.pi,np.pi,1441); b2=0
    for c in Wc:
        W_=c*np.exp(1j*ph); gam=a*(-1j)*(1j)**n                     # a_n r^-n sin(n theta) = Re(gam Z^-n), Z = i r e^{-i theta}: Z^-n = (i)^-n r^-n e^{i n theta}, so gam = a_n (-i) i^n
        b2=max(b2,(abs((n*gam/R*W_[:,None]**(-n-1.)).sum(1))*(c*c-1)).max())
    return dict(seed=seed,kind=kind,k=k,m=m,unknowns=len(fr),max_piR=mx/(np.pi*R),arg=(float(np.exp(arg[0])/R),float(arg[1])),excess=mx/mR-1,min_over_max=mn/mx,zb=np.abs(zb).max()/R,flux=fluxR/R,b2=b2,a=a[:6]/R,trace=trace[::k*m]/R,t=time.time()-t0)
if __name__=='__main__':
    seed=int(sys.argv[1]); AMP=float(sys.argv[2])
    last=None
    for km in sys.argv[3:]:
        k,m=map(int,km.split('x')); d=solve(seed,AMP,k,m); tr=d.pop('trace')
        print({q:(np.round(v,6).tolist() if isinstance(v,np.ndarray) else (round(v,6) if isinstance(v,float) else v)) for q,v in d.items()}, 'change of the trace', None if last is None else float(np.abs(tr-last).max()/tr.max()),flush=True); last=tr
