"""Newton-Krylov refinement of the data: usage newton3.py in.npz nf Mp out.npz [steps]"""
import sys,time; from lin3 import *; import scipy.linalg as sl
D0=Data.load(sys.argv[1]); nf=int(sys.argv[2]); Mp=int(sys.argv[3]); out=sys.argv[4]; steps=int(sys.argv[5]) if len(sys.argv)>5 else 2; t0=time.time(); say=lambda *a: print('[%.0f]'%(time.time()-t0),*a,flush=True)
D=D0.emb(nf); sphi,tt,lam=3.,.35,5.; G=Grid(2*nf+60); say('grid',G.shape,G.P); W=G.W.ravel()
@nb.njit(parallel=True,cache=True)
def mult(x,gi,v,out):
    n=x.shape[1]
    for e in range(len(gi)):
        g,i=gi[e]
        for b in nb.prange(64):
            lo=b*n//64; hi=(b+1)*n//64
            for p in range(lo,hi): out[g,p]+=x[e,p]*v[i,p]
def compress(X):
    o={}
    for k,x in X.items(): gi=np.array([(g,i) for g in range(11) for i in range(11) if np.any(x[g,i])]); o[k]=(np.array([x[g,i] for g,i in gi]),gi) if len(gi) else None
    return {k:v for k,v in o.items() if v is not None}
def app(U,X,u):
    v=U.values(G,u); Z=np.zeros_like(v)
    for (kp,k),(x,gi) in X.items(): mult(x,gi,v[k],Z[kp])
    return U.project(G,Z)
def oldgrid(G):
    from u1solver import Sector
    o=ops.Grid.__new__(ops.Grid); o.Nx=G.NX; o.N1=G.N1; o.N2=G.N2; S=o.S=Sector(1,1,4,o.Nx,1); S.ph1=0*S.x; S.ph2=0*S.x; S.N=len(S.x); o.x=S.x; o.w=S.w; A,Bb=np.meshgrid(G.t1,G.t2,indexing='ij'); o.t1,o.t2=A.ravel(),Bb.ravel(); o.Np=len(o.t1); o.P=o.Np*o.Nx; o.T={}; return o
S1,f,mx,_=weights(D0,Grid(2*D0.n+20),16); say('weight: scale %.3f, largest %.3f'%(f,mx))
# preconditioner: LU on degree <= Mp, diagonal on the rest
Gs=Grid(2*Mp+44); q=G2(D0,Gs,second=False); XA,XC,_,_=coefs(q,S1,Gs,sphi,tt,lam); o=oldgrid(Gs); Us=Unk(Mp); J=assemble(o,Us.B,Us.B,{k:np.moveaxis(v.reshape(11,11,Gs.Nx,o.Np),3,2) for k,v in add(XA,XC).items()}); LU=sl.lu_factor(J,overwrite_a=True,check_finite=False); del J,XA,XC,q; say('preconditioner ready, size',Us.N)
U=Unk(nf); ident=lambda B:[(b[0],b[1],b[2]) for b in B.blk]; pos={}
for b in Us.B.blk: pos[b[0],b[1]]=b
low=np.zeros(U.N,int)-1
for b in U.B.blk:
    s=pos.get((b[0],b[1]))
    if s: low[b[3]:b[3]+s[4]]=np.arange(s[3],s[3]+s[4])
il=np.where(low>=0)[0]; ih=np.where(low<0)[0]; l=U.B.lv*(U.B.lv+2.0); first=np.isin(U.B.ty,(3,4,9,10)); say('unknowns',U.N)
def D1(u):          # flat first-order operator (orientation OR): (a,q)->(*da+dq,-div a) with constant coefficients in the E-frame, on the first-order components
    X={}; 
    for a in range(3):
        x=np.zeros((11,11))
        for i in range(3):
            for k in range(3): x[7+i,7+k]+=OR*eps[i,a,k]
        x[7+a,10]+=1; x[10,7+a]-=1; X[a]=x
    return X
for st in range(steps):
    q=G2(D,G); R=rows(q,q.residual(),S1.jets(G,0)[0].ravel(),sphi,tt); say('step',st,'weighted residual |F| = %.3e'%np.sqrt(((R**2).sum(0)*W).sum()),'max %.1e'%np.sqrt((R**2).sum(0)).max()); XA,XC,s1,tau=coefs(q,S1,G,sphi,tt,lam); pbar=(s1**2*np.trace(q.gi)/3*W).sum(); sbar=(s1*np.trace(q.Y)/3*W).sum(); X=compress(add(XA,XC)); del XA,XC; geo=(q.R,q.phi,q.Aa,q.sg); del q
    b=-U.project(G,R[None]); say('projected residual %.3e'%np.linalg.norm(b),'pbar %.2f sbar %.2f'%(pbar,sbar))
    dg=np.where(first,1/np.maximum(sbar*np.sqrt(l),1),1/(.5*pbar*l+20))
    def prec(r):
        x=np.zeros_like(r); y=np.zeros(Us.N); y[low[il]]=r[il]; x[il]=sl.lu_solve(LU,y,check_finite=False)[low[il]]; x[ih]=dg[ih]*r[ih]; return x
    # right-preconditioned GMRES
    m=70; V=[b/np.linalg.norm(b)]; Z=[]; H=np.zeros((m+1,m)); beta=np.linalg.norm(b)
    for k in range(m):
        z=prec(V[k]); w=app(U,X,z); Z.append(z)
        for i in range(k+1): H[i,k]=w@V[i]; w=w-H[i,k]*V[i]
        H[k+1,k]=np.linalg.norm(w); V.append(w/H[k+1,k]); y,res,_,_=np.linalg.lstsq(H[:k+2,:k+1],np.r_[beta,np.zeros(k+1)],rcond=None); rr=np.linalg.norm(H[:k+2,:k+1]@y-np.r_[beta,np.zeros(k+1)])/beta
        if k%10==9: say('  gmres',k+1,'%.1e'%rr)
        if rr<3e-3: break
    u=sum(c*z for c,z in zip(y,Z)); say('gmres',k+1,'rel %.1e'%rr,'|u| %.2e'%np.linalg.norm(u)); v=U.values(G,u,False)[0]; RR,phi,Aa,sg=geo; sh=np.sqrt(s1**2/sg); sa=np.sqrt(s1/sg)*tau
    h=es('mij,mN->ijN',BT,v[:6])*sh; g=es('iaN,ijN,jbN->abN',RR,np.eye(3)[:,:,None]+h,RR); w,Q=np.linalg.eigh(np.moveaxis(g,2,0)); Y=np.moveaxis(es('pab,pb,pcb->pac',Q,w**-.5,Q),0,2); phi=phi+sh*v[6]/sphi; Aa=Aa+es('iaN,iN->aN',RR,sa*v[7:10]); sh_=lambda a:a.reshape(a.shape[:-1]+G.shape); say('sup |h| %.1e, |q| %.1e'%(np.sqrt((h**2).sum((0,1))).max(),abs(sa*v[10]).max()))
    D=Data(nf).fit(G,sh_(Y),sh_(np.exp(-phi)),sh_(Aa)); D.save(out); del X,V,Z
q=G2(D,G); R=rows(q,q.residual(),S1.jets(G,0)[0].ravel(),sphi,tt); say('final weighted residual |F| = %.3e'%np.sqrt(((R**2).sum(0)*W).sum()),'max %.1e'%np.sqrt((R**2).sum(0)).max()); print(D.spec())
