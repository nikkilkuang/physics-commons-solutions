"""Zeros k of det(1-L_k) (semiclassical resonances) in windows, from eigenvalues of L at window centres."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, scipy.linalg as sla
import tetra
from semiop import SemiOp

def reduced(S,irr,k0,mumin,rmax=None):
    """eigen-decomposition of L(k0); returns mu and the matrices A1,A2,A3 of the Taylor expansion of
    exp(-i delta lbar) L(k0+delta) in the biorthogonal eigenbasis (only |mu|>mumin kept)."""
    lb=S.lmean; w=S.amp*np.exp(1j*k0*S.theta); th=1j*(S.theta-lb)
    def mat(ww):
        B=np.matmul(S.Pp[None]*ww[:,None,:],S.PhiY); Bk=S._rep(B,irr)
        bs=Bk.shape[1]; Nw=len(S.W); M=np.zeros((Nw,bs,Nw,bs),complex)
        for i in range(len(Bk)): M[S.rows[i],:,S.cols[i],:]+=Bk[i]
        return M.reshape(Nw*bs,Nw*bs)
    L=mat(w)
    mu,V=np.linalg.eig(L)
    keep=np.where(np.abs(mu)>mumin)[0]; keep=keep[np.argsort(-np.abs(mu[keep]))]
    Vi=np.linalg.inv(V) if False else None
    # left eigenvectors through the solution of V^T y = e_j restricted to the kept ones
    lu=sla.lu_factor(V.T); E=np.zeros((len(mu),len(keep)),complex); E[keep,np.arange(len(keep))]=1
    U=sla.lu_solve(lu,E).T                      # rows: left vectors, U V[:,keep] = 1
    Vr=V[:,keep]
    A=[np.diag(mu[keep])]
    for p in range(1,4): A.append(U@(mat(w*th**p)@Vr))
    return mu[keep],A

def window(S,irr,k0,half,C,mumin=None,itmax=12,info=None):
    """zeros with |Re k-Re k0|<=half, -C<=Im k<=0.2"""
    eta=-k0.imag; lb=S.lmean
    if mumin is None: mumin=0.6*np.exp(-lb*1.08*max(C-eta,0.0))
    mu,A=reduced(S,irr,k0,mumin)
    return solve_reduced(mu,A,k0,half,C,lb,info=info)

def newton(S,irr,k,it=8):
    """polish one zero with the full matrix (Newton on the Rayleigh functional, inverse-iteration vectors)"""
    x=y=None
    for j in range(it):
        L,dL=S.dense(k,irr,True); G=np.eye(len(L))-L; lu=sla.lu_factor(G)
        if x is None:
            rng=np.random.default_rng(1); x=rng.normal(size=len(L))+0j; y=x.copy()
            for _ in range(2):
                x=sla.lu_solve(lu,x); x/=np.linalg.norm(x); y=sla.lu_solve(lu,y,trans=1); y/=np.linalg.norm(y)
        x=sla.lu_solve(lu,dL@x); x/=np.linalg.norm(x); y=sla.lu_solve(lu,dL.T@y,trans=1); y/=np.linalg.norm(y)
        st=(y@(G@x))/(y@(-dL@x)); k=k-st
        if abs(st)<1e-12*max(1,abs(k)): break
    return k

# ---------------- iterative version for large matrices ----------------
import scipy.sparse.linalg as spla
def reduced_sparse(S,irr,k0,mumin,nev0,tol=1e-6):
    lb=S.lmean; th=1j*(S.theta-lb); w=S.amp*np.exp(1j*k0*S.theta)
    import scipy.sparse as sp
    Nw=len(S.W); o=np.lexsort((S.cols,S.rows)); ptr=np.concatenate([[0],np.cumsum(np.bincount(S.rows,minlength=Nw))])
    def mat(ww):
        Bk=S._rep(np.matmul(S.Pp[None]*ww[:,None,:],S.PhiY),irr); bs=Bk.shape[1]
        return sp.bsr_matrix((Bk[o],S.cols[o],ptr),shape=(Nw*bs,Nw*bs))
    L=mat(w); LH=L.conj().T.tocsr(); L=L.tocsr(); n=L.shape[0]; nev=min(nev0,n-3)
    rng=np.random.default_rng(0); v0=rng.normal(size=n)+1j*rng.normal(size=n)
    while True:
        ncv=min(n-1,max(2*nev+10,40))
        mu,V=spla.eigs(L,k=nev,which='LM',ncv=ncv,tol=tol,v0=L@(L@v0))
        if np.abs(mu).min()<mumin or nev>=n-3: break
        nev=min(int(nev*1.5)+5,n-3)
    mul,U=spla.eigs(LH,k=nev,which='LM',ncv=ncv,tol=tol,v0=LH@(LH@v0))
    V=V[:,np.abs(mu)>mumin*0.999]; U=U[:,np.abs(mul)>mumin*0.999]
    # equalise the dimensions (edge of the kept set)
    r=min(V.shape[1],U.shape[1])
    if V.shape[1]!=U.shape[1]:
        i1=np.argsort(-np.abs(mu[np.abs(mu)>mumin*0.999]))[:r]; i2=np.argsort(-np.abs(mul[np.abs(mul)>mumin*0.999]))[:r]; V=V[:,i1]; U=U[:,i2]
    U=U.conj().T; X=np.linalg.inv(U@V)
    A0=X@(U@(L@V)); m2,Q=np.linalg.eig(A0); Qi=np.linalg.inv(Q)
    A=[np.diag(m2)]
    for p in range(1,4): A.append(Qi@(X@(U@(mat(w*th**p)@V)))@Q)
    return m2,A,nev

_nev={}
def window_sparse(S,irr,k0,half,C,mumin=None,nev0=None,itmax=12,second_order_only=False):
    eta=-k0.imag; lb=S.lmean
    if mumin is None: mumin=0.75*np.exp(-lb*1.05*max(C-eta,0.0))
    key=(irr,); nev0=nev0 or _nev.get(key,24)
    mu,A,nv=reduced_sparse(S,irr,k0,mumin,nev0); _nev[key]=max(int(1.25*len(mu))+6,12)
    return solve_reduced(mu,A,k0,half,C,lb,itmax)

# ---------------- zeros of the reduced problem: many expansion points + argument principle ----------------
def _shift(A,c):
    """Taylor coefficients (A'_q = q-th derivative) of F(c+z) from those of F(x)=sum_p A_p x^p/p!"""
    P=len(A); out=[]
    for q in range(P):
        f=1.0; T=A[q].astype(complex)
        for p in range(1,P-q): f=f*c/p; T=T+f*A[q+p]
        out.append(T)
    return out
def _poly(A,x,q=0):
    """F(x) (q=0) or F'(x) (q=1)"""
    f=1.0; T=A[q].astype(complex)
    for p in range(1,len(A)-q): f=f*x/p; T=T+f*A[q+p]
    return T
def winding(A,lb,x0,x1,y0,y1,known=(),maxpt=30000):
    """number of zeros of D(x)=det(e^{i x lb} F(x) - 1) in the rectangle [x0,x1]x[y0,y1] by the argument principle.
    known: zeros already found (inside or near the rectangle). The winding number is computed for D(x)/prod_j(x-z_j), which is smooth on the
    contour unless a zero was missed there, and the known zeros inside are added: far fewer points, same criterion (a missed zero gives +1,
    a spurious or doubly counted one -1 relative to the number of known zeros inside).
    Phases of neighbouring points are unwrapped with the logarithmic derivative D'/D = tr[(M-1)^{-1} M'] (trapezoidal prediction); a segment is
    halved until |h||(D'/D)_a-(D'/D)_b| < 2 (then the prediction error of a zero near the segment is < 0.6 rad) and prediction and measured phase
    (mod 2 pi) agree to 0.8 rad.
    Returns (number of zeros, number of points)."""
    r=A[0].shape[0]; I=np.eye(r); ar=np.arange(r); Z=np.array(known,complex)
    def f(x):
        e=np.exp(1j*x*lb); F=_poly(A,x); lu,p=sla.lu_factor(e*F-I,check_finite=False); d=np.diag(lu); s=np.prod(d/np.abs(d)); s=-s if np.sum(p!=ar)%2 else s
        g=np.trace(sla.lu_solve((lu,p),e*(_poly(A,x,1)+1j*lb*F),check_finite=False))
        if len(Z): q=x-Z; s=s*np.prod(np.abs(q)/q); g=g-np.sum(1/q)
        return s/abs(s),g
    nx=max(6,int(np.ceil((x1-x0)/0.12))); ny=max(5,int(np.ceil((y1-y0)/0.12)))
    P=[complex(x,y0) for x in np.linspace(x0,x1,nx+1)]+[complex(x1,y) for y in np.linspace(y0,y1,ny+1)[1:]]+[complex(x,y1) for x in np.linspace(x1,x0,nx+1)[1:]]+[complex(x0,y) for y in np.linspace(y1,y0,ny+1)[1:]]
    V=[f(q) for q in P[:-1]]; V.append(V[0]); tot=0.0; n=len(P)-1; st=[(P[i],P[i+1],V[i],V[i+1],0) for i in range(len(P)-1)]
    while st:
        a,b,fa,fb,lev=st.pop(); h=b-a; ph=np.angle(fb[0]/fa[0]); pr=(h*(fa[1]+fb[1])/2).imag; ph+=2*np.pi*np.round((pr-ph)/(2*np.pi))
        if (abs(h)*abs(fa[1]-fb[1])<2.0 and abs(ph-pr)<0.8) or lev>40: tot+=ph
        else:
            c=(a+b)/2; fc=f(c); n+=1; st+=[(a,c,fa,fc,lev+1),(c,b,fc,fb,lev+1)]
            if n>maxpt: raise RuntimeError("winding: too many points")
    ins=int(((Z.real>x0)&(Z.real<x1)&(Z.imag>y0)&(Z.imag<y1)).sum()) if len(Z) else 0
    return int(round(tot/(2*np.pi)))+ins,n
PAIR=4e-3      # zeros closer than this are tested with the whole reduced matrix
EDGE=2e-3      # zeros up to this distance outside the window are handed to the driver, which compares neighbouring windows at their joint
NEAR=80; FAC=[1.0]
for _i in range(1,41): FAC.append(FAC[-1]*_i)
def _cells(A,lb,half,C,eta,hx,hy,itmax,tol):
    """zeros from expansion points on a grid of cells hx x hy (half sizes) covering |Re|<=half, -C<Im<0.
    At every expansion point c the matrix F(c) is diagonalized; each eigenvalue gives first-order starting values; Newton on the two-sided
    Rayleigh functional in the eigenbasis. For r>120 the NEAR closest eigenvalues are treated exactly and all others by a Schur
    complement (second order in the distance from c), so that one zero has the same position from every expansion point."""
    r=A[0].shape[0]; nx=int(np.ceil(half/hx-1e-9)); ny=int(np.ceil(C/2/hy-1e-9)); xs=(-half+half/nx)+2*half/nx*np.arange(nx); ys=-C+(C/ny)*(np.arange(ny)+0.5)+eta; out=[]
    for x in xs:
        for y in ys:
            c=complex(x,y); e=np.exp(1j*c*lb); Fs=_shift(A,c); w,Q=np.linalg.eig(Fs[0]); Qi=np.linalg.inv(Q); wm=w*e; idx=np.where(np.abs(wm)>0.05)[0]
            if len(idx)==0: continue
            B1=Qi@Fs[1]@Q; g=np.diag(B1)/w+1j*lb                                          # d ln(eigenvalue)/dx
            T=[]
            for n in (-1,0,1): t=-(np.log(wm[idx])+2j*np.pi*n)/g[idx]; ok=(np.abs(t.real)<1.6*half/nx+0.04)&(np.abs(t.imag)<0.8*C/ny+0.04); T+= [(i,s) for i,s in zip(idx[ok],t[ok])]
            if not T: continue
            B=[None,B1]+[Qi@M@Q for M in Fs[2:]]; dg=[None]+[np.diag(M) for M in B[1:]]; deg=len(B)-1
            sm=lambda L,z:sum(z**q/FAC[q]*L[q] for q in range(1,deg+1)); ds=lambda L,z:sum(z**(q-1)/FAC[q-1]*L[q] for q in range(1,deg+1))
            for i,t in T:
                if r<=120: N=np.arange(r); O=N[:0]
                else: o=np.argsort(np.abs(w-w[i])); N=o[:NEAR]; O=o[NEAR:]
                ix=np.ix_(N,N); b0=np.diag(w[N]); b=[None]+[M[ix] for M in B[1:]]; I=np.eye(len(N)); jj=int(np.where(N==i)[0][0]); X=I[:,jj].astype(complex); Y=X.copy(); z=t; good=False
                if len(O): no=np.ix_(N,O); on=np.ix_(O,N); u=[None]+[M[no] for M in B[1:]]; v=[None]+[M[on] for M in B[1:]]; do=[None]+[M[O] for M in dg[1:]]
                for it in range(itmax):
                    ez=np.exp(-1j*(c+z)*lb); G=b0+sm(b,z)-ez*I; dG=ds(b,z)+1j*lb*ez*I; S=G
                    if len(O): U=sm(u,z); V=sm(v,z); Do=w[O]+sm(do,z)-ez; S=G-(U/Do)@V
                    Ss=S+1e-13*I; X=np.linalg.solve(Ss,dG@X); Y=np.linalg.solve(Ss.T,dG.T@Y); X/=np.linalg.norm(X); Y/=np.linalg.norm(Y); den=Y@(dG@X)
                    if len(O): yu=(Y@U)/Do; vx=V@X; den=den-((Y@ds(u,z))/Do)@vx-yu@(ds(v,z)@X)+(yu*(ds(do,z)+1j*lb*ez)/Do)@vx
                    st=(Y@(S@X))/den; z=z-st
                    if abs(st)<1e-10: good=True; break
                    if abs(z-t)>0.3: break
                if good and abs(z-t)<0.25: out.append((abs(z),c+z))
    out.sort(key=lambda q:q[0]); keep=[]                                                  # nearest expansion point first (most accurate)
    for _,z in out:
        if all(abs(z-u)>tol for u in keep): keep.append(z)
    return np.array(keep,complex)
def _polish(z,A,lb,known=(),itmax=15):
    """Newton iteration z -> z - 1/tr[(M-1)^(-1) M'] for det(M(z)-1) = 0, M = e^(i z lb) F(z), with the whole reduced matrix. known: zeros that are divided out of the determinant, so that the iteration can
    only end in another zero. Returns None if it does not converge to a point closer than PAIR to the start."""
    I=np.eye(A[0].shape[0]); z0=z
    if any(abs(z-y)<1e-6 for y in known): z=z+1e-5*(1+1j)
    for _ in range(itmax):
        e=np.exp(1j*z*lb); F=_poly(A,z); s=1/(np.trace(np.linalg.solve(e*F-(1-1e-14)*I,e*(_poly(A,z,1)+1j*lb*F)))-sum(1/(z-y) for y in known)); z=z-s          # (1e-14: never exactly singular)
        if abs(s)<1e-9: return z if abs(z-z0)<PAIR else None
        if abs(z-z0)>5*PAIR: return None
    return None
def _merge(z,t,A,lb,near,edge):
    """The positions of one zero from two expansion points can differ by more than the tolerance of _cells (by up to 1e-3 if 1000 eigenvalues are significant). Every pair closer than t is therefore tested with the
    whole reduced matrix: the first zero is iterated (_polish), and with this zero divided out the iteration is repeated from the second position. If it ends in another zero nearby (closer than PAIR), both are listed
    (a real close pair), otherwise the second position is a double entry and is dropped. Outside the window (not near) one zero of the pair is dropped without test.
    Zeros close to the boundary of the window (edge) are iterated too, because their position decides whether they are counted."""
    keep=[]
    for x in z:
        if edge(x): y=_polish(x,A,lb); x=x if y is None else y
        u=[i for i,y in enumerate(keep) if abs(x-y)<=t]
        if u and not near(x): continue
        if u:
            for i in u: y=_polish(keep[i],A,lb); keep[i]=keep[i] if y is None else y
            x=_polish(x,A,lb,known=[keep[i] for i in u])
            if x is None: continue
        if all(abs(x-y)>=1e-7 for y in keep): keep.append(x)
    return np.array(keep,complex)
def solve_reduced(mu,A,k0,half,C,lb,itmax=14,info=None,check=True):
    """all k with |Re(k-k0)|<=half, -C<=Im k<0 for which exp(i(k-k0)lb) F(k-k0) has eigenvalue 1; F given by its Taylor matrices A.
    check=True: the number of zeros must equal the winding number of the determinant; on disagreement the grid of expansion points is
    refined. All pairs of zeros closer than PAIR are tested with the whole reduced matrix (_merge), so that no zero is listed twice. A window whose count still disagrees raises an error
    (reported as failed by the drivers)."""
    if len(mu)==0: return np.array([],complex)
    eta=-k0.imag; inside=lambda z:(np.abs(z.real)<=half)&(z.imag>=-C+eta); r=len(mu); npt=0; n=None; zz=np.array([],complex)
    for lev,(h0,tol) in enumerate(((0.125,1e-4),(0.0625,6e-5),(0.04,3e-5),(0.025,1e-5))):
        z=_merge(_cells(A,lb,half,C,eta,h0,1.5*h0,itmax,tol),PAIR,A,lb,lambda x:abs(x.real)<half+5*EDGE and x.imag>-C+eta-5*EDGE,
                 lambda x:abs(abs(x.real)-half)<EDGE or abs(x.imag+C-eta)<EDGE)
        if check and n is None: n,npt=winding(A,lb,-half,half,-C+eta,eta+0.05,known=z)
        zz=z; z=z[inside(z)] if len(z) else z
        if not check or len(z)==n: break
    if info is not None: info.update(winding=n if check else None,npt=npt,level=lev,found=len(z),r=r,edge=k0+zz[(np.abs(zz.real)>half)&(np.abs(zz.real)<=half+EDGE)&(zz.imag>=-C+eta)])
    if check and len(z)!=n: raise RuntimeError(f"count mismatch: {len(z)} zeros, winding {n}")
    z=k0+z; return z[np.argsort(z.real)] if len(z) else z

def joints(res,half):
    """The position of a zero from two neighbouring windows differs by up to ~1e-4 (up to 1e-3 deep in a wide strip). A zero that close to their joint can be listed by both
    windows or by none. Every window also returns its zeros up to zeros.EDGE = 2e-3 outside. Here the two views of the neighbourhood of a joint (distance < EDGE) are matched one to one, closest pairs first,
    up to the distance EDGE: a zero listed by both windows is removed once, a zero that each window sees on the other side is added once. Returns (index of result, zero) to
    remove, zeros to add with their run, and zeros that only one window sees although they are closer than EDGE/2 to the joint (should be empty)."""
    by={(r[0],round(r[1],6)):j for j,r in enumerate(res)}; rem=[]; add=[]; odd=[]
    for r in res:
        j=by.get((r[0],round(r[1]+2*half,6)))
        if j is None or len(r)<5 or len(res[j])<5: continue
        q=res[j]; J=r[1]+half; near=lambda z:z[np.abs(z.real-J)<EDGE]
        L=[(z,True) for z in near(r[2])]+[(z,False) for z in near(r[4])]; R=[(z,True) for z in near(q[2])]+[(z,False) for z in near(q[4])]          # (position, listed by this window)
        P=sorted((abs(a[0]-b[0]),i,m) for i,a in enumerate(L) for m,b in enumerate(R)); ul=set(); ur=set()
        for s,i,m in P:
            if s>=EDGE: break
            if i in ul or m in ur: continue
            ul.add(i); ur.add(m)
            if L[i][1] and R[m][1]: rem.append((j,R[m][0]))
            elif not L[i][1] and not R[m][1]: add.append((r[0],L[i][0]))
        odd+=[a[0] for i,a in enumerate(L) if i not in ul and abs(a[0].real-J)<EDGE/2]+[b[0] for m,b in enumerate(R) if m not in ur and abs(b[0].real-J)<EDGE/2]
    return rem,add,odd

# ---------------- block (BLAS3) two-sided subspace iteration ----------------
_rk={}
RESTOL=1e-4
def missing(L,VR,UL,mumin,p=24,q=8,seed=1):
    """Largest eigenvalue modulus of L outside the subspace spanned by VR (UL VR = 1: UL are the dual left vectors). q random vectors are multiplied p times by the deflated operator (1-VR UL) L; the Ritz values of
    the last block converge to the largest eigenvalues that the subspace does not contain."""
    rng=np.random.default_rng(seed); n=L.shape[0]; q=min(q,n-VR.shape[1])
    if q<=0: return 0.0
    P=lambda Z: Z-VR@(UL@Z); Z=P(rng.normal(size=(n,q))+1j*rng.normal(size=(n,q)))
    for i in range(p):
        Z=sla.qr(Z,mode='economic',check_finite=False)[0]; Y=P(L@Z)
        if i<p-1: Z=Y
    return float(np.abs(np.linalg.eigvals(Z.conj().T@Y)).max())
def reduced_block(S,irr,k0,mumin,s=6,seed=0,info=None):
    """dominant part (|mu|>mumin/2) of L(k0) by two-sided subspace iteration. Accepted only if every Ritz pair with
    |mu|>mumin has relative residual < RESTOL on both sides, the block is larger than the number of non-small values, and no eigenvalue
    with |mu|>mumin is left outside the subspace (missing)."""
    import scipy.sparse as sp
    lb=S.lmean; th=1j*(S.theta-lb); w=S.amp*np.exp(1j*k0*S.theta)
    Nw=len(S.W); o=np.lexsort((S.cols,S.rows)); ptr=np.concatenate([[0],np.cumsum(np.bincount(S.rows,minlength=Nw))])
    def mat(ww):
        Bk=S._rep(np.matmul(S.Pp[None]*ww[:,None,:],S.PhiY),irr); bs=Bk.shape[1]
        return sp.bsr_matrix((Bk[o],S.cols[o],ptr),shape=(Nw*bs,Nw*bs)).tocsr()
    L=mat(w); LH=L.conj().T.tocsr(); n=L.shape[0]; key=(irr,n)
    rng=np.random.default_rng(seed); r=min(_rk.get(key,60),n); V=U=None; tries=0; miss=0; out=0.0
    qr=lambda X: sla.qr(X,mode='economic',check_finite=False)[0]
    while True:
        if V is None:
            V=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r)); U=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r))
        elif V.shape[1]<r:
            e=r-V.shape[1]; V=np.hstack([V,rng.normal(size=(n,e))+1j*rng.normal(size=(n,e))]); U=np.hstack([U,rng.normal(size=(n,e))+1j*rng.normal(size=(n,e))])
        for i in range(s):
            V=L@V; U=LH@U
            if i%2==1: V=qr(V); U=qr(U)
        if s%2: V=qr(V); U=qr(U)
        UH=U.conj().T; X=UH@V; lu=sla.lu_factor(X,check_finite=False); dg=np.abs(np.diag(lu[0]))
        if dg.min()>1e-7*dg.max(): UL=sla.lu_solve(lu,UH,check_finite=False); VR=V          # well conditioned: cheap LU
        else:
            W,sg,Zh=sla.svd(X); kp=sg>1e-9*sg[0]; UL=(W[:,kp].conj().T@UH)/sg[kp][:,None]; VR=V@Zh[kp].conj().T
        A0=UL@(L@VR); mu,Q=np.linalg.eig(A0); a=np.abs(mu); Qi=np.linalg.inv(Q)
        big=np.where(a>mumin)[0]
        X=VR@Q[:,big]; rr=np.linalg.norm(L@X-X*mu[big],axis=0)/np.linalg.norm(X,axis=0)/a[big]
        Y=(Qi[big]@UL).conj().T; rl=np.linalg.norm(LH@Y-Y*mu[big].conj(),axis=0)/np.linalg.norm(Y,axis=0)/a[big]
        res=max(rr.max(),rl.max()) if len(big) else 0.0
        n_tail=int((a>mumin*0.35).sum()); tries+=1
        if (n_tail<0.85*r or r>=n) and res<RESTOL:        # complete? (a direction lost in the biorthogonalization, or never seen, would not be noticed by the residuals)
            out=missing(L,VR,UL,mumin)
            if out<mumin: break
            r=min(n,int(r*1.5)+10); miss+=1
            if tries>25: raise RuntimeError(f"subspace incomplete: eigenvalue of modulus {out:.3g} missing")
            continue
        if tries>25: raise RuntimeError("no convergence")
        if n_tail>=0.85*r and r<n: r=min(n,int(r*1.5)+10)
        elif tries>=2 and n_tail<0.6*r and res>=RESTOL:
            # block much larger than the number of significant eigenvalues: the dual basis is dominated by rounding noise
            # of the nearly nilpotent rest. Restart from the leading Ritz vectors with a smaller block.
            r=max(int(1.3*n_tail)+6,n_tail+3); o2=np.argsort(-a)[:r]; V=qr(VR@Q[:,o2]); U=qr((Qi[o2]@UL).conj().T); r=V.shape[1]
    _rk[key]=min(n,int(1.25*n_tail)+12)
    if info is not None: info.update(res=res,r=r,n_tail=n_tail,tries=tries,nbig=len(big),out=out,miss=miss)
    kp=np.argsort(-a)[:max(int((a>mumin*(0.75 if n>1000 else 0.5)).sum()),1)]      # work/test_keep.py: zeros move by < 2e-4, counts unchanged
    A=[np.diag(mu[kp])]
    for p in range(1,4): A.append((Qi@(UL@(mat(w*th**p)@VR))@Q)[np.ix_(kp,kp)])
    return mu[kp],A

def window_block(S,irr,k0,half,C,mumin=None,itmax=14,info=None):
    lb=S.lmean; eta=-k0.imag
    if mumin is None: mumin=0.75*np.exp(-lb*1.05*max(C-eta,0.0))
    mu,A=reduced_block(S,irr,k0,mumin,info=info); return solve_reduced(mu,A,k0,half,C,lb,itmax,info=info)
