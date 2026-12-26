"""Harmonic maps into the complex hyperbolic plane with N>=2 punctures on the axis (Section 13): energy F and the numbers b_j.
Written by an AI reviewer of Section 13, independently of check_two_punctures.py; merged unchanged except for this header.
High-order finite elements, graded at the punctures. Coordinates x=1+xi, y: rho=d sqrt((x^2-1)(1-y^2)), z=d x y; punctures at xi=0, y=y_k,
y_1=-1, y_N=1 (positions z=d y_k). Unknowns: U=Uref+w, chi=chiref+f X, psi=psiref+f P, v=Lv-Lc psi+Lp chi+f^2 V (the regular form at each rod).
The computed F is an upper bound for the minimum of I (up to the quadrature error). b_j = alpha on the inner rods, from the integral of alpha_x from infinity.
usage: imported by check_force_formula.py"""
import os; os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, time
def m0(cm,cp):
    v,c,p=cm; V,C,P=cp; Qe=(c-C)/2; Qb=(p-P)/2; J=(v-V+p*C-c*P)/4; Q2=Qe**2+Qb**2
    return np.sqrt(.5*(Q2+np.sqrt(Q2**2+4*J**2)))
def upper(cm,J,Qe,Qb):
    v,c,p=cm; C=c-2*Qe; P=p-2*Qb; return (v+p*C-c*P-4*J,C,P)
def gll(p):
    from numpy.polynomial import legendre as L
    c=np.zeros(p+1); c[p]=1; x=np.sort(np.concatenate([[-1.],np.real(L.legroots(L.legder(c))),[1.]])); return x
def lag(xn,xq):
    n=len(xn); N=np.ones((len(xq),n)); D=np.zeros((len(xq),n))
    for j in range(n):
        den=np.prod([xn[j]-xn[k] for k in range(n) if k!=j])
        N[:,j]=np.prod([xq-xn[k] for k in range(n) if k!=j],axis=0)/den
        D[:,j]=sum(np.prod([xq-xn[k] for k in range(n) if k not in(j,m)],axis=0) if n>2 else np.ones_like(xq) for m in range(n) if m!=j)/den
    return N,D
class Prob:
    def __init__(s,cs,ys,d,p=5,q=.15,lev=7,outer=(1.,.5,.2,.05,0.)):
        s.cs=np.array(cs,float); s.ys=np.array(ys,float); s.d=d; s.p=p; N=len(ys); s.N=N
        assert len(cs)==N+1 and ys[0]==-1 and ys[-1]==1
        # x elements: (kind,a,b)
        ex=[('xi',0.,q**lev)]+[('xi',q**k,q**(k-1)) for k in range(lev,0,-1)]
        t=[.5*o for o in outer]; ex+=[('t',t[i],t[i+1]) for i in range(len(t)-1)]
        # y elements: (base,da,db)
        ey=[]
        for k in range(N-1):
            L=(ys[k+1]-ys[k])/2
            ey+=[(k,0.,L*q**lev)]+[(k,L*q**j,L*q**(j-1)) for j in range(lev,0,-1)]
            ey+=[(k+1,-L*q**(j-1),-L*q**j) for j in range(1,lev+1)]+[(k+1,-L*q**lev,0.)]
        s.ex,s.ey=ex,ey; xn=gll(p); g,w=np.polynomial.legendre.leggauss(p+3); B1,D1=lag(xn,g); nq=len(g); nn=p+1
        nX=len(ex)*p+1; nY=len(ey)*p+1; s.nX,s.nY=nX,nY; s.nn=nX*nY; s.nq=nq
        xi=np.zeros((len(ex),nq)); jx=np.zeros((len(ex),nq))
        for i,(k,a,b) in enumerate(ex):
            loc=a+(b-a)*(g+1)/2
            if k=='xi': xi[i]=loc; jx[i]=(b-a)/2
            else: xi[i]=1/loc-1; jx[i]=-(b-a)/2/loc**2      # dx = -dt/t^2 ; b<a so jx>0
        dl=np.zeros((len(ey),nq)); jy=np.zeros((len(ey),nq)); base=np.array([e[0] for e in ey])
        for i,(k,a,b) in enumerate(ey): dl[i]=a+(b-a)*(g+1)/2; jy[i]=(b-a)/2
        s.w1=w; s.xi1,s.jx1,s.dl1,s.jy1,s.base=xi,jx,dl,jy,base
        # full arrays [ex,ey,qx,qy]
        XI=np.broadcast_to(xi[:,None,:,None],(len(ex),len(ey),nq,nq)); x=1+XI; JX=np.broadcast_to(jx[:,None,:,None],XI.shape)
        ym=[np.broadcast_to(((s.ys[base]-s.ys[k])[:,None]+dl)[None,:,None,:],XI.shape) for k in range(N)]
        JY=np.broadcast_to(jy[None,:,None,:],XI.shape)
        y=np.broadcast_to((s.ys[base][:,None]+dl)[None,:,None,:],XI.shape)
        omy=-ym[-1]; opy=ym[0]; gx=XI*(2+XI); gy=omy*opy; rho2=d*d*gx*gy
        W=(d/4)*w[None,None,:,None]*w[None,None,None,:]*JX*JY
        h=[];hx=[];hy=[];Rk=[];Rx=[];Ry=[]
        for k in range(N):
            zk=d*(XI*y+ym[k]); r=np.sqrt(rho2+zk**2)
            small=rho2/(2*r*(r+np.abs(zk))); hk=np.where(zk>=0,1-small,small)
            h.append(hk); yk=s.ys[k]
            hx.append(.5*d**3*gy*(XI*yk-ym[k])/r**3); hy.append(.5*d**3*gx*(XI+(1-yk*yk)-yk*ym[k])/r**3)
            Rk.append(r); Rx.append((d*d*x*gy+zk*d*y)/r); Ry.append((-d*d*y*gx+zk*d*x)/r)
        c=s.cs
        chir=c[0,1]+sum((c[k+1,1]-c[k,1])*h[k] for k in range(N)); psir=c[0,2]+sum((c[k+1,2]-c[k,2])*h[k] for k in range(N))
        dr=lambda H,m: sum((c[k+1,m]-c[k,m])*H[k] for k in range(N))
        s.chir=(chir,dr(hx,1),dr(hy,1)); s.psir=(psir,dr(hx,2),dr(hy,2))
        S=lambda t:t*t*(3-2*t); dS=lambda t:6*t*(1-t)
        L=[]
        for m in range(3):
            L.append((c[0,m]+sum((c[k+1,m]-c[k,m])*S(h[k]) for k in range(N)),sum((c[k+1,m]-c[k,m])*dS(h[k])*hx[k] for k in range(N)),sum((c[k+1,m]-c[k,m])*dS(h[k])*hy[k] for k in range(N))))
        s.L=L
        f=sum(4*t*(1-t) for t in h); fx=sum(4*(1-2*t)*tx for t,tx in zip(h,hx)); fy=sum(4*(1-2*t)*ty for t,ty in zip(h,hy)); s.f=(f,fx,fy)
        ms=[max(m0(c[k],c[k+1]),1e-3) for k in range(N)]
        e=1+sum(m/r for m,r in zip(ms,Rk)); s.Ur=(-np.log(e),sum(m*rx/r**2 for m,r,rx in zip(ms,Rk,Rx))/e,sum(m*ry/r**2 for m,r,ry in zip(ms,Rk,Ry))/e)
        s.x,s.y,s.gx,s.gy,s.rho2,s.W=x,y,gx,gy,rho2,W; s.h=h
        # basis per element, tensor
        ne=len(ex)*len(ey); s.ne=ne; nb=nn*nn
        Nb=np.einsum('qi,rj->qrij',B1,B1).reshape(nq*nq,nb); Nx=np.einsum('qi,rj->qrij',D1,B1).reshape(nq*nq,nb); Ny=np.einsum('qi,rj->qrij',B1,D1).reshape(nq*nq,nb)
        s.Nb,s.Nx,s.Ny=Nb,Nx,Ny
        I,Jj=np.meshgrid(np.arange(len(ex)),np.arange(len(ey)),indexing='ij'); I=I.ravel();Jj=Jj.ravel()
        a,b=np.meshgrid(np.arange(nn),np.arange(nn),indexing='ij'); s.con=((I[:,None]*p+a.ravel()[None])*nY+(Jj[:,None]*p+b.ravel()[None]))
        s.fl=lambda A: np.broadcast_to(A,XI.shape).reshape(ne,nq*nq)
        fix=np.zeros(4*s.nn,bool); fix[(nX-1)*nY+np.arange(nY)]=True; s.free=np.flatnonzero(~fix)
        s.z=np.zeros(4*s.nn)
    def fields(s,z):
        n=s.nn; fl=s.fl; ij=1/fl(np.broadcast_to(s.jx1[:,None,:,None],s.x.shape)); ijy=1/fl(np.broadcast_to(s.jy1[None,:,None,:],s.x.shape))
        def ev(a):
            ze=z[a*n:(a+1)*n][s.con]; return ze @ s.Nb.T,(ze @ s.Nx.T)*ij,(ze @ s.Ny.T)*ijy
        w,X,P,V=[ev(a) for a in range(4)]
        f=[fl(t) for t in s.f]
        U=[fl(a)+b for a,b in zip(s.Ur,w)]
        chi=[fl(s.chir[0])+f[0]*X[0]]+[fl(s.chir[i])+f[i]*X[0]+f[0]*X[i] for i in(1,2)]
        psi=[fl(s.psir[0])+f[0]*P[0]]+[fl(s.psir[i])+f[i]*P[0]+f[0]*P[i] for i in(1,2)]
        L=[[fl(t) for t in l] for l in s.L]
        om=[None]+[L[0][i]-psi[0]*L[1][i]+chi[0]*L[2][i]+(chi[0]-L[1][0])*psi[i]-(psi[0]-L[2][0])*chi[i]+2*f[0]*f[i]*V[0]+f[0]**2*V[i] for i in(1,2)]
        return U,chi,psi,om,f,L,ij,ijy
    def energy(s,z):
        U,chi,psi,om,*_=s.fields(z); r2=s.fl(s.rho2); E2=np.exp(2*U[0])/r2; E4=E2**2; W=s.fl(s.W); g=[None,s.fl(s.gx),s.fl(s.gy)]
        e=sum(g[i]*(U[i]**2+E4*om[i]**2+E2*(chi[i]**2+psi[i]**2)) for i in(1,2)); return float((W*e).sum())
    def grad_hess(s,z,full):
        U,chi,psi,om,f,L,ij,ijy=s.fields(z); r2=s.fl(s.rho2); E2=np.exp(2*U[0])/r2; E4=E2**2; W=s.fl(s.W); g=[None,s.fl(s.gx),s.fl(s.gy)]
        ne,nq=W.shape; G=np.zeros((ne,nq,12)); H=np.zeros((ne,nq,12,12))
        # local vars: 0-2 U, 3-5 chi, 6-8 psi, 9-11 V
        for i in(1,2):
            gi=g[i]*W
            o1=np.zeros((ne,nq,12)); o1[...,3]=L[2][i]+psi[i]; o1[...,3+i]=-(psi[0]-L[2][0]); o1[...,6]=-L[1][i]-chi[i]; o1[...,6+i]=chi[0]-L[1][0]; o1[...,9]=2*f[0]*f[i]; o1[...,9+i]=f[0]**2
            G[...,i]+=2*gi*U[i]; H[...,i,i]+=2*gi
            G+=(2*gi*E4*om[i])[...,None]*o1; G[...,0]+=gi*(4*E4*om[i]**2+2*E2*(chi[i]**2+psi[i]**2))
            H+=(2*gi*E4)[...,None,None]*o1[...,:,None]*o1[...,None,:]
            k=8 if full else 4; t=(k*gi*E4*om[i])[...,None]*o1; H[...,0,:]+=t; H[...,:,0]+=t
            H[...,0,0]+=gi*((16 if full else 8)*E4*om[i]**2+(4 if full else 2)*E2*(chi[i]**2+psi[i]**2))
            for a,F in((3,chi),(6,psi)):
                G[...,a+i]+=2*gi*E2*F[i]; H[...,a+i,a+i]+=2*gi*E2
                t=(4 if full else 2)*gi*E2*F[i]; H[...,0,a+i]+=t; H[...,a+i,0]+=t
            if full:
                t=2*gi*E4*om[i]; H[...,3,6+i]+=t; H[...,6+i,3]+=t; H[...,6,3+i]-=t; H[...,3+i,6]-=t
        nb=s.Nb.shape[1]; n=s.nn
        gg=np.zeros(4*n); rows=[];cols=[];vals=[]
        for e in range(ne):
            Nb,Nx,Ny=s.Nb,s.Nx*ij[e][:,None],s.Ny*ijy[e][:,None]
            B=np.zeros((nq,12,4*nb)); B[:,0,:nb]=Nb;B[:,1,:nb]=Nx;B[:,2,:nb]=Ny
            f0,f1,f2=(f[k][e][:,None] for k in range(3))
            for a,o in((3,nb),(6,2*nb)): B[:,a,o:o+nb]=f0*Nb; B[:,a+1,o:o+nb]=f1*Nb+f0*Nx; B[:,a+2,o:o+nb]=f2*Nb+f0*Ny
            B[:,9,3*nb:]=Nb;B[:,10,3*nb:]=Nx;B[:,11,3*nb:]=Ny
            HB=np.matmul(H[e],B); K=B.reshape(-1,4*nb).T @ HB.reshape(-1,4*nb); ge=np.einsum('qa,qab->b',G[e],B)
            idx=np.concatenate([s.con[e]+a*n for a in range(4)]); np.add.at(gg,idx,ge)
            rows.append(np.repeat(idx,4*nb)); cols.append(np.tile(idx,4*nb)); vals.append(K.ravel())
        A=sp.csc_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(4*n,4*n)); return gg,A
    def solve(s,tol=1e-11,maxit=40,verbose=False):
        z=s.z; E=s.energy(z); full=False
        for it in range(maxit):
            g,A=s.grad_hess(z,full); fr=s.free; A=A[fr][:,fr]; g=g[fr]; D=A.diagonal(); D=np.where(D>0,D,D.max()); sc=1/np.sqrt(D)
            As=(sp.diags(sc) @ A @ sp.diags(sc)+1e-13*sp.eye(len(fr))).tocsc(); st=-sc*spl.splu(As,permc_spec='COLAMD' if False else 'MMD_AT_PLUS_A',options=dict(SymmetricMode=True),diag_pivot_thresh=0.01).solve(sc*g); dec=-(g @ st)
            t=1.; ok=False
            while t>1e-5:
                z2=z.copy(); z2[fr]+=t*st; E2=s.energy(z2)
                if np.isfinite(E2) and E2<=E-1e-4*t*dec+1e-14*abs(E): ok=True; break
                t/=2
            if verbose: print("   it",it,"full" if full else "GN","E=%.12f"%E2,"dec=%.2e"%dec,"t=%.3g"%t,flush=True)
            if not ok:
                if full: full=False; continue
                break
            z=z2; dE=E-E2; E=E2
            if abs(dec)<1e-3*max(E,1e-6): full=True
            if abs(dec)<tol*max(E,1e-6): break
        s.z=z; s.E=E; return E
    def alpha_x(s):
        U,chi,psi,om,*_=s.fields(s.z); r2=s.fl(s.rho2); E2=np.exp(2*U[0])/r2; E4=E2**2
        T=lambda i,j: U[i]*U[j]+E4*om[i]*om[j]+E2*(chi[i]*chi[j]+psi[i]*psi[j])
        x,y,gx,gy=map(s.fl,(s.x,s.y,s.gx,s.gy)); Q=gx*T(1,1)-gy*T(2,2)
        # x^2-y^2 = xi(2+xi)+gy
        den=gx+gy
        return gy/den*(x*Q-2*y*gx*T(1,2)), gx/den*(y*Q+2*x*gy*T(1,2)), T
    def b(s):
        ax,ay,T=s.alpha_x(); nq=s.nq; ax=ax.reshape(len(s.ex),len(s.ey),nq,nq)
        val=-np.einsum('eyqr,q,eq->yr',ax,s.w1,s.jx1); y=s.ys[s.base][:,None]+s.dl1
        return y,val     # b(y) = alpha(x=1,y)-alpha(inf)
def bvals(P):
    y,val=P.b(); out=[]
    for k in range(P.N-1):
        m=(y>P.ys[k])&(y<P.ys[k+1]); Lk=(P.ys[k+1]-P.ys[k]); mid=m&(np.minimum(y-P.ys[k],P.ys[k+1]-y)>0.02*Lk); out.append((val[mid].mean(),np.ptp(val[mid]),np.ptp(val[m])))
    return out
