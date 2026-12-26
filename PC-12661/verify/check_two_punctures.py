"""Harmonic maps with two punctures and charge (Section 13): F(c) = min I over maps with axis values c0,c1,c2.
Coordinates rho=d sqrt((x^2-1)(1-y^2)), z=d x y; punctures at z=+-d. Bilinear elements on a graded mesh for
U-U_ref, and for X,X',V in chi=chi_ref+f X, psi=psi_ref+f X', v=v_ref+f^2 V (f ~ rho^2 at the axis), so every
discrete map is admissible and its energy is an upper bound of F (up to quadrature errors).
Checks: Majumdar-Papapetrou (F=|q1|+|q2| for every distance), F>=m0(c0,c2), F nondecreasing in the distance.
usage: python3 check_two_punctures.py [near]     (near: six cases close to the Majumdar-Papapetrou case)"""
import os; os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, sys
from multiprocessing import Pool
def m0(J,Q2): return np.sqrt(0.5*(Q2+np.sqrt(Q2**2+4*J**2)))
def JQ(cm,cp):
    v,c,p=cm; V,C,P=cp; return 0.25*(v-V+p*C-c*P),0.5*(c-C),0.5*(p-P)
def upper(cm,J,Qe,Qb):            # c_+ from c_- and the charges of the puncture
    v,c,p=cm; C=c-2*Qe; P=p-2*Qb; return (v+p*C-c*P-4*J,C,P)
def solve(q1,q2,d,nx=(24,34),ny=44,verbose=False):
    """q1=(J,Qe,Qb) of the lower puncture, q2 of the upper one"""
    c0=(0.,0.,0.); c1=upper(c0,*q1); c2=upper(c1,*q2)
    # mesh: x=1+t, geometric grading at x=1, and w=1/x for large x ; y graded at +-1
    gx=np.concatenate([[0],np.geomspace(1e-5,1,nx[0])]); xs=1+gx
    xs=np.concatenate([xs,np.geomspace(2,2e4,nx[1]+1),[1e5,1e6]])
    xs=np.unique(xs); gy=np.concatenate([[0],np.geomspace(1e-5,1,ny//2)]); ys=np.unique(np.concatenate([-1+gy,1-gy]))
    # use coordinate X with x=1/(1-X): bilinear in (X,y)
    Xs=1-1/xs; g,w=np.polynomial.legendre.leggauss(3); g=(g+1)/2; w=w/2
    nX,nY=len(Xs),len(ys); idx=lambda i,j:i*nY+j
    I,J_=np.meshgrid(np.arange(nX-1),np.arange(nY-1),indexing='ij'); I=I.ravel();J_=J_.ravel()
    hX=Xs[I+1]-Xs[I]; hY=ys[J_+1]-ys[J_]
    P=[];
    for a,wa in zip(g,w):
        for b,wb in zip(g,w):
            P.append((np.stack([(1-a)*(1-b),(1-a)*b,a*(1-b),a*b]),np.stack([-(1-b),-b,1-b,b]),np.stack([-(1-a),1-a,-a,a]),a,b,wa*wb))
    nodes=np.stack([idx(I,J_),idx(I,J_+1),idx(I+1,J_),idx(I+1,J_+1)])
    X=np.concatenate([Xs[I]+a*hX for *_,a,b,_ in P]); y=np.concatenate([ys[J_]+b*hY for *_,a,b,_ in P]); wq=np.concatenate([ww*hX*hY for *_,ww in P])
    # distances to the corners without cancellation
    omy=np.concatenate([(1-ys[J_])-b*hY for *_,a,b,_ in P]); opy=np.concatenate([(1+ys[J_])+b*hY for *_,a,b,_ in P])
    x=1/(1-X); xm1=X*x; dxdX=x**2
    N=np.concatenate([np.repeat(p[0][:,None],len(I),1) for p in P],1); NX=np.concatenate([p[1][:,None]/hX for p in P],1); NY=np.concatenate([p[2][:,None]/hY for p in P],1)
    nod=np.tile(nodes,(1,len(P))); nq=len(X); rows=np.tile(np.arange(nq),4); n=nX*nY
    B =sp.csr_matrix((N.ravel(),(rows,nod.ravel())),shape=(nq,n))
    Bx=sp.csr_matrix(((NX/dxdX).ravel(),(rows,nod.ravel())),shape=(nq,n)); By=sp.csr_matrix((NY.ravel(),(rows,nod.ravel())),shape=(nq,n))
    x2=xm1*(x+1); y2=omy*opy; sx=np.sqrt(x2); sy=np.sqrt(y2); rho=d*sx*sy
    W=np.sqrt(wq*dxdX*2*np.pi*d/(8*np.pi))
    # a=cos(theta_+)=(xy-1)/(x-y), b=cos(theta_-)=(xy+1)/(x+y);  1-a=(x+1)(1-y)/(x-y), 1+a=(x-1)(1+y)/(x-y)
    xmy=xm1+omy; xpy=xm1+opy
    a=(x*y-1)/xmy; b=(x*y+1)/xpy; ax=y2/xmy**2; ay=x2/xmy**2; bx=-y2/xpy**2; by=x2/xpy**2
    oma=(x+1)*omy/xmy; opa=xm1*opy/xmy; omb=xm1*omy/xpy; opb=(x+1)*opy/xpy
    f=oma*opa+omb*opb; fx=-2*a*ax-2*b*bx; fy=-2*a*ay-2*b*by
    pts=[(1.,1.),(-1.,1.),(-1.,-1.)]; cs=[c2,c1,c0]
    lin=lambda k: np.linalg.solve(np.array([[1,p,q] for p,q in pts]),np.array([c[k] for c in cs]))
    L1=lin(1);L2=lin(2); chr_=L1[0]+L1[1]*a+L1[2]*b; psr=L2[0]+L2[1]*a+L2[2]*b
    mon=[(i,j) for i in range(4) for j in range(4-i)]
    A=[];rhs=[]
    for (p,q),c in zip(pts,cs):
        A.append([p**i*q**j for i,j in mon]); rhs.append(c[0])
        A.append([i*p**(i-1)*q**j if i else 0 for i,j in mon]); rhs.append(-c[1]*L2[1]+c[2]*L1[1])
        A.append([j*p**i*q**(j-1) if j else 0 for i,j in mon]); rhs.append(-c[1]*L2[2]+c[2]*L1[2])
    co=np.linalg.lstsq(np.array(A,float),np.array(rhs,float),rcond=None)[0]; assert np.allclose(np.array(A) @ co,rhs)
    va=sum(k*(i*a**(i-1)*b**j if i else 0) for k,(i,j) in zip(co,mon)); vb=sum(k*(j*a**i*b**(j-1) if j else 0) for k,(i,j) in zip(co,mon))
    # reference omega must vanish like rho^3 at the axis: use exact cancellation through a,b only
    s1=max(m0(q1[0],q1[1]**2+q1[2]**2),1e-3); s2=max(m0(q2[0],q2[1]**2+q2[2]**2),1e-3)
    Rp=d*xmy; Rm=d*xpy; e=1+s2/Rp+s1/Rm; Ur=-np.log(e); Urx=(s2*d/Rp**2+s1*d/Rm**2)/e; Ury=(-s2*d/Rp**2+s1*d/Rm**2)/e
    chx=L1[1]*ax+L1[2]*bx; chy=L1[1]*ay+L1[2]*by; psx=L2[1]*ax+L2[2]*bx; psy=L2[1]*ay+L2[2]*by
    vrx=va*ax+vb*bx; vry=va*ay+vb*by
    z=np.zeros(4*n); fixU=np.zeros(4*n,bool); fixU[[idx(nX-1,j) for j in range(nY)]]=True
    D=lambda c:sp.diags(c)
    def resid(z,jac=True):
        u,Xc,Xp,V=z[:n],z[n:2*n],z[2*n:3*n],z[3*n:]
        U=Ur+B @ u; Ux=Urx+Bx @ u; Uy=Ury+By @ u
        X0,X1,X2=B @ Xc,Bx @ Xc,By @ Xc; Y0,Y1,Y2=B @ Xp,Bx @ Xp,By @ Xp; V0,V1,V2=B @ V,Bx @ V,By @ V
        ch=chr_+f*X0; ps=psr+f*Y0
        cx=chx+fx*X0+f*X1; cy=chy+fy*X0+f*X2; px=psx+fx*Y0+f*Y1; py=psy+fy*Y0+f*Y2
        vx=vrx+2*f*fx*V0+f*f*V1; vy=vry+2*f*fy*V0+f*f*V2
        ox=vx+ch*px-ps*cx; oy=vy+ch*py-ps*cy
        k1=np.exp(U)/rho; k2=k1**2
        r=[W*sx*Ux,W*sy*Uy,W*sx*k2*ox,W*sy*k2*oy,W*sx*k1*cx,W*sy*k1*cy,W*sx*k1*px,W*sy*k1*py]
        if not jac: return r
        O=None
        def row(U_=O,c_=O,p_=O,v_=O): return [U_,c_,p_,v_]
        dcx=D(fx) @ B+D(f) @ Bx; dcy=D(fy) @ B+D(f) @ By; dvx=D(2*f*fx) @ B+D(f*f) @ Bx; dvy=D(2*f*fy) @ B+D(f*f) @ By
        J=[row(D(W*sx) @ Bx),row(D(W*sy) @ By),
           row(D(2*r[2]) @ B, D(W*sx*k2) @ (D(px*f) @ B-D(ps) @ dcx), D(W*sx*k2) @ (D(ch) @ dcx-D(cx*f) @ B), D(W*sx*k2) @ dvx),
           row(D(2*r[3]) @ B, D(W*sy*k2) @ (D(py*f) @ B-D(ps) @ dcy), D(W*sy*k2) @ (D(ch) @ dcy-D(cy*f) @ B), D(W*sy*k2) @ dvy),
           row(D(r[4]) @ B,D(W*sx*k1) @ dcx),row(D(r[5]) @ B,D(W*sy*k1) @ dcy),
           row(D(r[6]) @ B,O,D(W*sx*k1) @ dcx),row(D(r[7]) @ B,O,D(W*sy*k1) @ dcy)]
        return r,sp.bmat(J,format='csr') if True else None
    zero=sp.csr_matrix((nq,n))
    hist=[]
    for it in range(60):
        r,Jm=resid(z); r=np.concatenate(r); E=float(r @ r); hist.append(E)
        if Jm.shape[1]<4*n: Jm=sp.hstack([Jm,sp.csr_matrix((Jm.shape[0],4*n-Jm.shape[1]))]).tocsr()
        free=np.flatnonzero(~fixU); Jf=Jm[:,free]; G=Jf.T @ r; H=(Jf.T @ Jf).tocsc(); dg=H.diagonal(); 
        H=H+sp.diags(1e-10*dg+1e-14*dg.max()); s_=1/np.sqrt(H.diagonal()); Hs=(sp.diags(s_) @ H @ sp.diags(s_)).tocsc()
        st=-s_*spl.spsolve(Hs,s_*G); dec=-(G @ st); t=1.
        while t>1e-6:
            z2=z.copy(); z2[free]+=t*st; rr=np.concatenate(resid(z2,False)); E2=float(rr @ rr)
            if np.isfinite(E2) and E2<=E-1e-4*t*dec: break
            t/=2
        else: break
        z=z2
        if verbose: print(it,E,E2,t)
        if E-E2<1e-8*max(E,1e-3): break
    J,qe,qb=JQ(c0,c2)
    return E2,m0(J,qe**2+qb**2),m0(q1[0],q1[1]**2+q1[2]**2)+m0(q2[0],q2[1]**2+q2[2]**2)
def job(a):
    q1,q2,d=a; return solve(q1,q2,d)
if __name__=="__main__":
    ds=[0.02,0.1,0.5,2.0,10.0]
    cases=[("MP, equal signs",(0,1.,0),(0,.6,0),ds),("opposite charges",(0,1.,0),(0,-.6,0),ds),("orthogonal charges",(0,1.,0),(0,0,1.),ds),
           ("Kerr, parallel spins",(1.,0,0),(.5,0,0),ds),("Kerr, opposite spins",(1.,0,0),(-.7,0,0),ds),
           ("general 1",(.4,.5,.2),(-.3,.3,-.6),ds),("general 2",(-.5,.3,.0),(.6,-.2,.7),ds)]
    if len(sys.argv)>1 and sys.argv[1]=="near":      # tight regime: close to the Majumdar-Papapetrou case, small spins
        ds=[0.02,0.5,10.0]
        cases=[("near MP 1",(.3,1.,0),(.2,.6,0),ds),("near MP 2",(.3,1.,0),(-.2,.6,0),ds),("near MP 3",(.5,1.,0),(-.3,1.,0),ds),
               ("near MP 4",(.4,1.,0),(0,1.,.3),ds),("near MP 5",(.6,1.,0),(.3,.9,.3),ds),("near MP 6",(0.,1.,0),(.4,.6,0),ds)]
    ok=True
    jobs=[(c[1],c[2],d) for c in cases for d in c[3]]
    with Pool(5) as p: res=p.map(job,jobs,chunksize=1)
    for i,c in enumerate(cases):
        print(c[0],"q1=%s q2=%s"%(c[1],c[2])); prev=0
        for d,(F,m,su) in zip(c[3],res[i*len(ds):(i+1)*len(ds)]):
            print("   distance %6.2f  F=%.6f  m0(total)=%.6f  sum of the single masses=%.6f"%(2*d,F,m,su))
            if F<m*(1-1e-4) or F<prev*(1-1e-4) or F>su*(1+3e-3): ok=False
            prev=F
    print("PASS" if ok else "FAIL")
