"""High-order (spectral) finite elements on a flat torus / strip / parallelogram tiled by unit cells, each cell with or without a circular hole; metric e^{2w} delta (referee code).
Used by l3_*.py.  Solves  div((eps^2+|grad v|^2) grad v) = 0 (metric e^{2w} delta) with Dirichlet / natural conditions."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(k,'1')
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spl
from numpy.polynomial import legendre as Le
def gll(p):
    c=np.zeros(p+1); c[p]=1; x=np.r_[-1,np.sort(Le.legroots(Le.legder(c))),1]; return x
def bary(x): 
    d=x[:,None]-x[None]+np.eye(len(x)); return 1/np.prod(d,1)
def lag(x,y):                      # interpolation matrix from nodes x to points y, and derivative
    P=Le.legvander(x,len(x)-1); Q=Le.legvander(y,len(x)-1); D=np.stack([Le.legval(y,Le.legder(np.eye(len(x))[k])) if k else 0*y for k in range(len(x))],1)
    Pi=np.linalg.inv(P); return Q@Pi,D@Pi
class Surf:
    def __init__(s,nx,ny,holes,w,p=8,q=None,nxi=2,etab=(0,.2,.5,1.),shear=0.0,perx=True,pery=True):
        """holes: dict (i,j)->(radius); w: function returning (w,wx,wy,lap w)"""
        s.p=p; q=q or p+6; s.q=q; s.w=w; g=gll(p); gx,gw=Le.leggauss(q); s.gx,s.gw=gx,gw; s.B,s.D=lag(g,gx); s.DG=lag(gx,gx)[1]
        s.nx,s.ny,s.shear,s.perx,s.pery=nx,ny,shear,perx,pery
        maps=[]; s.tag=[]            # each element: function (r,s in [-1,1]) -> X, X_r, X_s ; tag: hole id if s=-1 side lies on a hole
        for i in range(nx):
            for j in range(ny):
                c=np.array([i+.5+shear*(j+.5),j+.5]); cor=[c+np.array([a+shear*b,b]) for a,b in ((.5,-.5),(.5,.5),(-.5,.5),(-.5,-.5))]
                if (i,j) in holes:
                    R=holes[(i,j)]
                    for k in range(4):
                        A,Bp=cor[k],cor[(k+1)%4]; tA=np.arctan2(*(A-c)[::-1]); tB=np.arctan2(*(Bp-c)[::-1]); tB+=2*np.pi*(tB<tA)
                        for a in range(nxi):
                            for b in range(len(etab)-1):
                                x0,x1,e0,e1=a/nxi,(a+1)/nxi,etab[b],etab[b+1]
                                def f(r,z,A=A,Bp=Bp,tA=tA,tB=tB,x0=x0,x1=x1,e0=e0,e1=e1,c=c,R=R):
                                    x=x0+(x1-x0)*(1+r)/2; e=e0+(e1-e0)*(1+z)/2; th=tA+(tB-tA)*x
                                    C=c[:,None]+R*np.array([np.cos(th),np.sin(th)]); Cp=R*(tB-tA)*np.array([-np.sin(th),np.cos(th)])
                                    S=A[:,None]+(Bp-A)[:,None]*x; Sp=(Bp-A)[:,None]*np.ones_like(x)
                                    return (1-e)*C+e*S,((1-e)*Cp+e*Sp)*(x1-x0)/2,(S-C)*(e1-e0)/2
                                maps.append(f); s.tag.append(((i,j),R) if b==0 else None)
                else:
                    for a in range(nxi):
                        for b in range(nxi):
                            def f(r,z,a=a,b=b,A=cor[3],U=cor[0]-cor[3],W=cor[2]-cor[3]):
                                x=(a+(1+r)/2)/nxi; y=(b+(1+z)/2)/nxi
                                return A[:,None]+U[:,None]*x+W[:,None]*y,U[:,None]*np.ones_like(x)/(2*nxi),W[:,None]*np.ones_like(x)/(2*nxi)
                            maps.append(f); s.tag.append(None)
        s.maps=maps; n=p+1; Rg,Sg=[a.ravel() for a in np.meshgrid(g,g,indexing='ij')]; s.ne=len(maps)
        Xn=np.array([f(Rg,Sg)[0] for f in maps])            # (ne,2,n^2)
        # canonical coordinates for gluing
        yy=Xn[:,1]; xx=Xn[:,0]-shear*yy; cx,cy=xx.copy(),yy.copy()
        if perx: cx=np.where(np.abs(cx-nx)<1e-9,0,cx)
        if pery: cy=np.where(np.abs(cy-ny)<1e-9,0,cy)
        key=np.round(np.stack([cx.ravel(),cy.ravel()],1)*1e7).astype(np.int64)+0; un,inv=np.unique(key,axis=0,return_inverse=True); s.con=inv.reshape(s.ne,-1); s.N=len(un); s.xn=np.zeros((s.N,2)); s.xn[s.con.ravel()]=np.stack([Xn[:,0].ravel(),Xn[:,1].ravel()],1)
        s.un=un/1e7
        Rq,Sq=[a.ravel() for a in np.meshgrid(gx,gx,indexing='ij')]; s.W=np.outer(gw,gw).ravel()
        s.Br=np.kron(s.D,s.B); s.Bs=np.kron(s.B,s.D); s.B0=np.kron(s.B,s.B)
        X,Xr,Xs=[np.array(a) for a in zip(*[f(Rq,Sq) for f in maps])]; s.Xq=X; det=Xr[:,0]*Xs[:,1]-Xr[:,1]*Xs[:,0]; s.sgn=np.sign(det); assert np.all(np.abs(det)>1e-9) and np.all(s.sgn==s.sgn[:,:1])
        s.rx,s.ry,s.sx,s.sy=Xs[:,1]/det,-Xs[:,0]/det,-Xr[:,1]/det,Xr[:,0]/det; s.det=np.abs(det); s.dA0=s.det*s.W
        s.w0,s.wx,s.wy,s.wl=w(X[:,0],X[:,1]); s.e2=np.exp(-2*s.w0)
        s.Dr=np.kron(s.DG,np.eye(q)); s.Ds=np.kron(np.eye(q),s.DG)
    def nodes_hole(s,ij):
        r=[]
        for e,t in enumerate(s.tag):
            if t is not None and t[0]==ij: r.append(s.con[e].reshape(s.p+1,-1)[:,0])
        return np.unique(np.concatenate(r))
    def grad(s,v):
        V=v[s.con]; a=V@s.Br.T; b=V@s.Bs.T; return s.rx*a+s.sx*b,s.ry*a+s.sy*b
    def gradq(s,f):               # gradient of a function given at the quadrature nodes
        a=f@s.Dr.T; b=f@s.Ds.T; return s.rx*a+s.sx*b,s.ry*a+s.sy*b
    def solve(s,dn,dv,epss,verbose=False):
        """dn: Dirichlet nodes, dv: values.  Continuation in eps.  yields (eps,v)"""
        free=np.setdiff1d(np.arange(s.N),dn); n2=s.con.shape[1]; I=np.repeat(s.con,n2,1).ravel(); Jx=np.tile(s.con,(1,n2)).ravel()
        Gx=s.rx[:,:,None]*s.Br[None]+s.sx[:,:,None]*s.Bs[None]; Gy=s.ry[:,:,None]*s.Br[None]+s.sy[:,:,None]*s.Bs[None]
        def mat(c,vx=None,vy=None,c2=None):
            M=np.einsum('eqi,eqj->eij',Gx*(c*s.dA0)[:,:,None],Gx,optimize=True)+np.einsum('eqi,eqj->eij',Gy*(c*s.dA0)[:,:,None],Gy,optimize=True)
            if vx is not None:
                H=Gx*vx[:,:,None]+Gy*vy[:,:,None]; M+=np.einsum('eqi,eqj->eij',H*(c2*s.dA0)[:,:,None],H,optimize=True)
            return sps.csr_matrix((M.ravel(),(I,Jx)),shape=(s.N,s.N))
        def res(v,eps):
            vx,vy=s.grad(v); c=(eps**2+s.e2*(vx**2+vy**2))*s.dA0; r=np.einsum('eq,eqi->ei',c*vx,Gx,optimize=True)+np.einsum('eq,eqi->ei',c*vy,Gy,optimize=True)
            R=np.zeros(s.N); np.add.at(R,s.con.ravel(),r.ravel()); return R,vx,vy
        en=lambda v,eps:(lambda g:np.sum((eps**2+s.e2*(g[0]**2+g[1]**2))**2/s.e2*s.dA0))(s.grad(v))
        v=np.zeros(s.N); v[dn]=dv; A=mat(np.ones_like(s.w0)); v[free]=spl.spsolve(A[free][:,free].tocsc(),-(A@v)[free])
        for eps in epss:
            for it in range(80):
                R,vx,vy=res(v,eps); nr=np.abs(R[free]).max(); 
                if nr<1e-13*(1+eps**2): break
                H=mat(eps**2+s.e2*(vx**2+vy**2),vx,vy,2*s.e2); d=np.zeros(s.N); d[free]=spl.spsolve(H[free][:,free].tocsc(),-R[free]); E0=en(v,eps); st=1.0; sl=4*(R@d)
                while st>1e-6 and en(v+st*d,eps)>E0+1e-4*st*sl+1e-14*abs(E0): st/=2
                v=v+st*d
                if np.abs(st*d).max()<1e-13: break
            if verbose: print('   newton',eps,it,nr)
            yield eps,v.copy()
    def refine_quad(s,m):
        """return a copy of the geometry with composite quadrature (m x m Gauss blocks per element) for evaluating integrals of piecewise smooth functions"""
        gx,gw=Le.leggauss(8); x=((np.arange(m)[:,None]*2+1+gx)/m-1).ravel(); wq=np.tile(gw/m,m); g=gll(s.p); B,D=lag(g,x); D2=None
        P=Le.legvander(g,s.p); D2=np.stack([Le.legval(x,Le.legder(np.eye(s.p+1)[k],2)) if k>1 else 0*x for k in range(s.p+1)],1)@np.linalg.inv(P)
        return x,wq,B,D,D2
    def second(s,v,m):
        """v, Dv, D^2 v (Euclidean, by the chain rule with exact second derivatives of the map), quadrature data on the composite nodes"""
        x,wq,B,D,D2=s.refine_quad(m); Rq,Sq=[a.ravel() for a in np.meshgrid(x,x,indexing='ij')]; W=np.outer(wq,wq).ravel()
        h=1e-5; out=[]
        V=v[s.con].reshape(s.ne,s.p+1,s.p+1); f=lambda A,C:np.einsum('ai,eij,bj->eab',A,V,C,optimize=True).reshape(s.ne,-1)
        v0,vr,vs,vrr,vrs,vss=f(B,B),f(D,B),f(B,D),f(D2,B),f(D,D),f(B,D2)
        X,Xr,Xs=[np.array(a) for a in zip(*[g_(Rq,Sq) for g_ in s.maps])]
        # second derivatives of the map by complex-free central differences of the analytic first derivatives (4th order)
        def dd(i,which):
            e=lambda t:np.array([g_(Rq+(t if i==0 else 0),Sq+(t if i==1 else 0))[which] for g_ in s.maps]); hh=1e-3
            return (8*(e(hh)-e(-hh))-(e(2*hh)-e(-2*hh)))/(12*hh)
        Xrr,Xrs,Xss=dd(0,1),dd(1,1),dd(1,2)
        det=Xr[:,0]*Xs[:,1]-Xr[:,1]*Xs[:,0]; rx,ry,sx,sy=Xs[:,1]/det,-Xs[:,0]/det,-Xr[:,1]/det,Xr[:,0]/det
        vx,vy=rx*vr+sx*vs,ry*vr+sy*vs
        a=vrr-(vx*Xrr[:,0]+vy*Xrr[:,1]); b=vrs-(vx*Xrs[:,0]+vy*Xrs[:,1]); c=vss-(vx*Xss[:,0]+vy*Xss[:,1])
        vxx=a*rx*rx+2*b*rx*sx+c*sx*sx; vxy=a*rx*ry+b*(rx*sy+ry*sx)+c*sx*sy; vyy=a*ry*ry+2*b*ry*sy+c*sy*sy
        return X,np.abs(det)*W,v0,vx,vy,vxx,vxy,vyy
    def bdry(s,v,ij):
        """on the hole ij: points, Euclidean arclength weights, v, v_r (radial derivative), v_tau"""
        out=[]
        for e,t in enumerate(s.tag):
            if t is None or t[0]!=ij: continue
            R=t[1]; X,Xr,Xs=s.maps[e](s.gx,-np.ones(s.q)); V=v[s.con[e]].reshape(s.p+1,s.p+1); v0=s.B@V[:,0]; vr=s.D@V[:,0]
            Ds0=lag(gll(s.p),np.array([-1.0]))[1][0]; vs=s.B@(V@Ds0); det=Xr[0]*Xs[1]-Xr[1]*Xs[0]
            vx=(Xs[1]*vr-Xr[1]*vs)/det; vy=(-Xs[0]*vr+Xr[0]*vs)/det; c=np.array([ij[0]+.5+s.shear*(ij[1]+.5),ij[1]+.5]); er=(X-c[:,None])/R
            out.append((X,np.hypot(Xr[0],Xr[1])*s.gw,v0,vx*er[0]+vy*er[1],-vx*er[1]+vy*er[0],er,np.full(s.q,R)))
        return [np.concatenate([o[k] for o in out],-1) for k in range(7)]
def trigw(rng,nx,ny,amp,K=2,ncos=5,pery=True):
    co=[(rng.normal()*amp/np.sqrt(ncos),rng.integers(-K,K+1),rng.integers(0,K+1),rng.uniform(0,2*np.pi)) for _ in range(ncos)]
    def w(x,y):
        a=b=c=d=0
        for A,k,l,ph in co:
            kx,ky=2*np.pi*k/nx,(2*np.pi*l/ny if pery else np.pi*l/ny*.83); th=kx*x+ky*y+ph
            a=a+A*np.cos(th); b=b-A*kx*np.sin(th); c=c-A*ky*np.sin(th); d=d-A*(kx**2+ky**2)*np.cos(th)
        o=0*x; return a+o,b+o,c+o,d+o
    return w
