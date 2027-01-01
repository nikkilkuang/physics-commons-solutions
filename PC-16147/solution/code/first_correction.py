"""The first correction to the semiclassical (Gutzwiller-Voros) spectrum, of relative order 1/k, computed with the true operator.

A wave exp(ikS)[a_0 + a_1/(ik) + ...] solves the Helmholtz equation if  2 grad S.grad a_j + a_j Lap S = - Lap a_(j-1)  along every ray, and on a Dirichlet sphere the reflected
amplitudes are minus the incoming ones at every order. With g = J^(-1/2) (J = growth of the cross section of the ray tube since the last reflection) one bounce y -> x gives
      a_0(x) = - g(x) a_0(y),        a_1(x) = - g(x) [ a_1(y) - (1/2) int_0^l (Lap a_0)(z(s)) / g(z(s)) ds ],       z(s) = y + s (x-y)/l,
where a_0(z) = g(z) a_0(y(z)) is the field between the spheres (y(z): last reflection point of the ray through z). So the one-bounce operator is L_k + L1_k/(ik) + O(1/k^2); L1 has the same phases and
amplitudes as L, but the basis polynomial p(y(x)) is replaced by  -(1/2) int Lap[g p(y(.))]/g ds.  The Laplacian is taken by differences of fourth order in space; every
point needs its own ray (chain.py). A simple zero k of det(1-L_k) with left and right null vectors u, v moves by  dk = - <u,L1 v> / (ik <u,L' v>).

usage: first_correction.py two d                       two-sphere orbit alone, against the exact two-sphere resonances (two_sphere_shift.py)
       first_correction.py exact d irr m,q,n [kmin kmax nmax] [--save out.npz] [--folder ../data]   predicted against observed shift (exact minus semiclassical) for the exact poles in ../data
       first_correction.py large d irr list.npz k m,q,n number [--dense] [--strip C0,C1]   predicted k*dk for the listed zeros next to k (with -C1 < Im k < -C0)
       first_correction.py memory d irr list.npz k m number   k*dk with memory m-1, m, m+1: size of the finite-memory term and its factor per letter
       first_correction.py count d irr list.npz a b m,q,n   number of zeros of det(1-L_k) and of det(1-L_k-L1_k/(ik)) in a < Re k < b (winding numbers), largest |ratio of the two - 1| on the boundary
The brackets <u, v> are bilinear (no complex conjugation).
Finite memory m: the amplitudes carry the phase difference between the true wave front and its m-letter approximation. This shifts the zeros of L_k by an amount of order k*exp(-2 m lambda) and L1 returns
the opposite amount, so that k*dk = c + e_m. e_m grows like k^2 and falls per letter by a factor that differs from zero to zero (mode memory: in A2 about 106, 225, 338 at d/R = 6, 8, 10, range 61 to 357).
At large k the memory m is chosen so that e_m is negligible; the comparison with exact poles is not affected, because e_m is contained in the observed difference too."""
import os,sys; os.environ.setdefault('OPENBLAS_NUM_THREADS','1'); os.environ.setdefault('NUMBA_NUM_THREADS','1')
import numpy as np, scipy.linalg as sla, time, glob
from numba import njit, prange
from semiop import SemiOp, chains, source, guess, polyidx, cheb
from chain import solve_chain, tube_area_last_leg
import tetra
@njit(cache=True)
def _phi(x,y,n,ia,ib,out):
    T1=np.empty(n+1); T2=np.empty(n+1); T1[0]=1; T2[0]=1
    if n>0: T1[1]=x; T2[1]=y
    for j in range(2,n+1): T1[j]=2*x*T1[j-1]-T1[j-2]; T2[j]=2*y*T2[j-1]-T2[j-2]
    for j in range(len(ia)): out[j]=T1[ia[j]]*T2[ib[j]]
@njit(parallel=True,cache=True)
def _corr(A,X,cc,n0,G,nc,n,ia,ib,tq,wq,a,h0,out,res):
    """A source, X end point, cc centres of the reflecting spheres, n0 first guess of the normals; xi = G (normal at the last sphere) - nc : patch coordinates of the last reflection point"""
    N=cc.shape[1]; Np=len(ia)
    for i in prange(A.shape[0]):
        nn=n0[i].copy(); L,r=solve_chain(A[i],X[i],cc[i],nn); res[i]=r; y=cc[i,N-1]+nn[N-1]; w=X[i]-y; l=np.sqrt((w*w).sum()); w/=l; f=np.empty(Np); lap=np.empty(Np); lg=np.log(1+l/a)
        def_xi=G[i]@nn[N-1]-nc[i]; f0=np.empty(Np); _phi(def_xi[0],def_xi[1],n,ia,ib,f0)
        for q in range(len(tq)):
            e=np.exp(tq[q]*lg); s=a*(e-1); ws=wq[q]*a*e*lg; z=y+s*w; g0=1/np.sqrt(tube_area_last_leg(A[i],z,cc[i],nn)); h=min(h0,s/6)
            for p in range(Np): lap[p]=-90*f0[p]*g0
            for j in range(3):
                for o,c in ((1,16.),(-1,16.),(2,-1.),(-2,-1.)):
                    zz=z.copy(); zz[j]+=o*h; mm=nn.copy(); solve_chain(A[i],zz,cc[i],mm); gz=1/np.sqrt(tube_area_last_leg(A[i],zz,cc[i],mm)); x=G[i]@mm[N-1]-nc[i]; _phi(x[0],x[1],n,ia,ib,f)
                    for p in range(Np): lap[p]+=c*f[p]*gz
            for p in range(Np): out[i,p]+=-0.5*ws*lap[p]/(12*h*h)/g0
class SemiOp1(SemiOp):
    """SemiOp with the first correction: L1(k,irr)"""
    def __init__(self,d,m,q,n,nq=12,h0=0.01,a=0.4,**kw):
        super().__init__(d,m,q,n,**kw); C=self.C; W=self.W; Nn=len(self.nodes); A=[];cc=[];n0=[]
        for i,w in enumerate(W):
            for t in range(4):
                if t==w[0]: continue
                P=(t,)+w[:m+1]; A.append(source(C,t,w[0])); cc.append([C[s] for s in P[1:-1]]); n0.append(guess(C,P))
        nb=len(A); XB=(self.nc[:,None,:]*np.sqrt(1-(self.rad[:,None]**2)*(self.nodes**2).sum(1)[None])[...,None]+self.rad[:,None,None]*np.einsum('wia,na->wni',self.E,self.nodes)+C[[w[m] for w in W]][:,None,:])[self.rows]
        rep=lambda v:np.ascontiguousarray(np.repeat(np.array(v)[:,None],Nn,axis=1).reshape((nb*Nn,)+np.array(v).shape[1:]))
        G=np.einsum('bia,bji->baj',self.E[self.cols],tetra.OMAT[self.gs])/self.rad[self.cols][:,None,None]; nc=np.einsum('bia,bi->ba',self.E[self.cols],self.nc[self.cols])/self.rad[self.cols][:,None]      # xi = E^T (O^T n - nc)/rad
        x,wq=np.polynomial.legendre.leggauss(nq); ia=np.array([i[0] for i in self.idx]); ib=np.array([i[1] for i in self.idx]); out=np.zeros((nb*Nn,self.Np)); res=np.empty(nb*Nn)
        _corr(rep(A),np.ascontiguousarray(XB.reshape(-1,3)),rep(cc),rep(n0),rep(G),rep(nc),n,ia,ib,(x+1)/2,wq/2,a,h0,out,res); self.PhiC=out.reshape(nb,Nn,self.Np); self.res1=res.max()
    def first(self,k,irr):
        P=self.PhiY; self.PhiY=self.PhiC
        try: return self.dense(k,irr)
        finally: self.PhiY=P
def newton(S,k,irr,tol=1e-10):
    """zero of det(1-L_k) next to k, with its left and right null vectors: returns k, u, v, L'"""
    for it in range(12):
        L,dL=S.dense(k,irr,True); lu=sla.lu_factor(np.eye(len(L))-L,check_finite=False,overwrite_a=True); rng=np.random.default_rng(1); v=rng.normal(size=len(L))+0j; u=v.copy()
        for _ in range(3): v=sla.lu_solve(lu,v,check_finite=False); v/=np.linalg.norm(v); u=sla.lu_solve(lu,u,trans=1,check_finite=False); u/=np.linalg.norm(u)
        st=(u@v-u@(L@v))/(u@(dL@v)); k+=st                                            # u^T (1-L) v = st * u^T L' v
        if abs(st)<tol*max(1,abs(k)*1e-6): break
    return k,u,v,dL
_sub={}
def newton_sparse(S,k,irr,tol=1e-6,res=1e-9):
    """the same as newton for large matrices: the eigenvalue of L_k next to 1 with its left and right eigenvector from two-sided subspace iteration (all eigenvalues of larger modulus
    are in the subspace); accepted if both relative residuals are < res. The subspace is kept for the next zero."""
    key=(irr,S.m); qr=lambda X:sla.qr(X,mode='economic',check_finite=False)[0]; rng=np.random.default_rng(0); rnd=lambda n,r:rng.normal(size=(n,r))+1j*rng.normal(size=(n,r))
    for it in range(4):
        L,dL=S.sparse(k,irr,True); L=L.tocsr(); dL=dL.tocsr(); LH=L.conj().T.tocsr(); n=L.shape[0]
        if key not in _sub: _sub[key]=(qr(rnd(n,120)),qr(rnd(n,120)))
        V,U=_sub[key]
        for rep in range(40):
            for j in range(6):
                V=L@V; U=LH@U
                if j%2: V=qr(V); U=qr(U)
            UH=U.conj().T; lu=sla.lu_factor(UH@V,check_finite=False); mu,Q=np.linalg.eig(sla.lu_solve(lu,UH@(L@V),check_finite=False)); r=len(mu); i=np.argmin(abs(mu-1)); v=V@Q[:,i]
            u=sla.lu_solve(lu,np.linalg.solve(Q.T,np.eye(r)[i]),trans=1,check_finite=False)@UH; rr=np.linalg.norm(L@v-mu[i]*v)/np.linalg.norm(v); rl=np.linalg.norm(u@L-mu[i]*u)/np.linalg.norm(u)
            if max(rr,rl)<res: break
            if (abs(mu)>0.55).sum()>0.75*r: e=int(0.4*r)+20; V=qr(np.hstack([V,rnd(n,e)])); U=qr(np.hstack([U,rnd(n,e)]))
        else: raise RuntimeError(f'no convergence {rr:.1e} {rl:.1e} r={r}')
        _sub[key]=(V,U); st=(1-mu[i])*(u@v)/(u@(dL@v)); k+=st
        if abs(st)<tol: break
    return k,u,v,dL
def shift_sparse(S,k,irr):
    k,u,v,dL=newton_sparse(S,k,irr); P=S.PhiY; S.PhiY=S.PhiC
    try: L1=S.sparse(k,irr).tocsr()
    finally: S.PhiY=P
    return k,-(u@(L1@v))/(1j*k*(u@(dL@v)))
def shift(S,k,irr,tol=1e-10):
    k,u,v,dL=newton(S,k,irr,tol); return k,-(u@(S.first(k,irr)@v))/(1j*k*(u@(dL@v)))
if __name__=='__main__':
    mode,d=sys.argv[1],float(sys.argv[2]); t0=time.time()
    if mode=='two':
        l0=d-2; L0=d-1+np.sqrt((d-1)**2-1)
        for p in ((2,1,4),(3,1,4),(3,1,6)):
            for nq,h0 in ((12,.01),(20,.005)):
                S=SemiOp1(d,*p,nq=nq,h0=h0); e=[i for i in range(len(S.rows)) if S.rows[i]==0 and S.cols[i]==0][0]; o=[]
                for k0 in (20.,100.,1000.):
                    k=(np.pi*round(k0*l0/np.pi)-1j*np.log(L0))/l0; w=S.amp[e]*np.exp(1j*k*S.theta[e]); B=(S.Pp*w)@S.PhiY[e]; dB=(S.Pp*(w*1j*S.theta[e]))@S.PhiY[e]; B1=(S.Pp*w)@S.PhiC[e]
                    mu,V=np.linalg.eig(B); i=np.argmin(abs(abs(mu)-1)+0*abs(mu)); v=V[:,i]; u=np.linalg.inv(V)[i]; mu=mu[i]; o.append((abs(mu**2-1),k.real*(-(u@B1@v)/(1j*k*(u@dB@v)))))
                print(f"d/R={d:g} two-sphere orbit, {p}, {nq} points per flight, h={h0}: "+'; '.join(f"k={k0:g}: |mu^2-1|={a:.1e}, k*dk={b.real:+.5f}{b.imag:+.5f}i" for k0,(a,b) in zip((20,100,1000),o))+f"   {time.time()-t0:.0f} s",flush=True)
    if mode=='exact':
        irr=sys.argv[3]; p=tuple(int(x) for x in sys.argv[4].split(',')); a,b,nm=(float(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7])) if len(sys.argv)>7 and sys.argv[5][0]!='-' else (2.,1e9,10**9)
        z=np.concatenate([np.load(f)['z'] for f in sorted(glob.glob(os.path.join(sys.argv[sys.argv.index('--folder')+1] if '--folder' in sys.argv else '../data',f'exact_d{d:g}_{irr}_*.npz')))]); z=np.sort_complex(z); full=z; z=z[(z.real>a)&(z.real<b)]; z=z[np.unique(np.linspace(0,len(z)-1,min(nm,len(z))).round().astype(int))]
        S=SemiOp1(d,*p); K=[];O=[];Pr=[]; lost=[]; used=[]
        for ke in z:
            ks,dk=shift(S,ke+{6:.18,8:.115,10:.088}[int(d)]/ke.real,irr)
            if abs(ks-ke)>3/ke.real: lost.append(ke); continue
            K.append(ks.real); O.append(ke-ks); Pr.append(dk); used.append(ke)
        K,O,Pr=map(np.array,(K,O,Pr)); r=O-Pr; print(f"d/R={d:g} {irr} {p}: {len(K)} exact poles, {len(lost)} without semiclassical zero within 3/k {np.round(lost,3).tolist()}; residual of the rays {S.res1:.0e}; {time.time()-t0:.0f} s\n| k | poles | observed k*(k_exact-k_GV): median, range of the real part; range of the imaginary part | predicted: median, range; range | k*abs(observed-predicted): median, largest | k^2*abs(observed-predicted): median, largest |\n|"+'---|'*6)
        g=lambda x:f"{np.median(x.real):+.4f}, {x.real.min():+.4f} to {x.real.max():+.4f}; {x.imag.min():+.4f} to {x.imag.max():+.4f}"
        for lo,hi in ((2,10),(10,20),(20,50),(50,100),(100,200),(400,600),(900,1100)):
            m=(K>lo)&(K<=hi)
            if m.sum(): q=abs(r[m]); print(f"| {lo}-{hi} | {m.sum()} | {g(K[m]*O[m])} | {g(K[m]*Pr[m])} | {np.median(K[m]*q):.1e}, {(K[m]*q).max():.1e} | {np.median(K[m]**2*q):.2f}, {(K[m]**2*q).max():.2f} |")
        sc=np.array(used)-O; dm=min((np.sort(abs(sc-x))[1] for x in sc),default=0) if len(sc)>1 else 0; print(f'smallest distance of two semiclassical zeros used: {dm:.3f}')
        if '--save' in sys.argv: np.savez(sys.argv[sys.argv.index('--save')+1],exact=np.array(used),semiclassical=sc,predicted=Pr,mqn=np.array(p))
        print('largest k^2*abs(observed-predicted): '+'; '.join(f"{K[i]**2*abs(r[i]):.2f} at {used[i]:.4f} (nearest other pole at distance {np.sort(abs(full-used[i]))[1]:.3f}, k*observed {K[i]*O[i]:.3f}, k*predicted {K[i]*Pr[i]:.3f})" for i in np.argsort(-K**2*abs(r))[:4]))
    CS={6:.7,8:.56,10:.47}; E0={6:(.0255,1.15e5),8:(.0551,1.15e6),10:(.0041,1.15e6)}; FA={6:106.,8:225.,10:338.}          # median of |e_5| at k = E0[1] and factor per letter (mode memory, A2)
    def zeros_near(f,k0,nm,strip): z=np.load(f)['z']; z=z[(z.imag>-strip[1])&(z.imag<-strip[0])&(z.real>=k0)]; return z[np.argsort(z.real)][:nm]
    if mode=='large':
        irr,f,k0=sys.argv[3],sys.argv[4],float(sys.argv[5]); p=tuple(int(x) for x in sys.argv[6].split(',')); nm=int(sys.argv[7]); D=int(d); strip=tuple(float(x) for x in sys.argv[sys.argv.index('--strip')+1].split(',')) if '--strip' in sys.argv else (0.,CS[D])
        z=zeros_near(f,k0,nm,strip); S=SemiOp1(d,*p); o=[]; miss=[]
        for x in z:
            k,dk=shift(S,x,irr,1e-6) if '--dense' in sys.argv else shift_sparse(S,x,irr)
            if abs(k-x)>1e-2: miss.append(x); continue
            o.append(k.real*dk)
        q=np.array(o); e=E0[D][0]*(z[0].real/E0[D][1])**2/FA[D]**(p[0]-5)
        print(f"d/R={d:g} {irr} {p}: {len(q)} zeros {z[0].real:.7g} <= k <= {z[-1].real:.7g} (interval {z[-1].real-z[0].real:.2g}), {z.imag.min():.3f} <= Im k <= {z.imag.max():.3f}; predicted k*dk: real part median {np.median(q.real):+.4f}, range {q.real.min():+.4f} to {q.real.max():+.4f}; imaginary part median {np.median(q.imag):+.4f}, rms {np.sqrt((q.imag**2).mean()):.4f}, range {q.imag.min():+.4f} to {q.imag.max():+.4f}; k*abs(dk): rms {np.sqrt((abs(q)**2).mean()):.4f}, largest {abs(q).max():.4f}; finite-memory term (estimate) {e:.1e}; {len(miss)} zeros missed; {time.time()-t0:.0f} s")
    if mode=='memory':
        irr,f,k0,m,nm=sys.argv[3],sys.argv[4],float(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]); z=zeros_near(f,k0,nm,(0.,CS[int(d)])); V=[]
        for mm in (m-1,m,m+1):
            S=SemiOp1(d,mm,1,4); o=[]
            for x in z: k,dk=shift(S,x,irr,1e-6) if mm<=m else shift_sparse(S,x,irr); o.append((k,k.real*dk))
            V.append(np.array(o)); print(f"d/R={d:g} {irr} k={z[0].real:.7g}, {len(z)} zeros, m={mm}: median of k*Re(dk) {np.median(V[-1][:,1].real):+.4f}; {time.time()-t0:.0f} s",flush=True); del S
        a,b,c=(v[:,1] for v in V); q=abs(a-b)/abs(b-c); K=z.real*(V[1][:,0]-V[2][:,0])+b-c
        print(f"factor per letter |c_{m-1}-c_{m}|/|c_{m}-c_{m+1}|: median {np.median(q):.0f}, range {q.min():.0f} to {q.max():.0f}; |c_{m}-c_{m+1}|: median {np.median(abs(b-c)):.4f}, largest {abs(b-c).max():.4f}; remaining term at m={m+1}: about {np.median(abs(b-c))/np.median(q):.1e}\n"
              f"k*|position of the corrected zero with m={m} minus that with m={m+1}|: median {np.median(abs(K)):.1e}, largest {abs(K).max():.1e}")
    if mode=='count':
        irr,f,a,b=sys.argv[3],sys.argv[4],float(sys.argv[5]),float(sys.argv[6]); p=tuple(int(x) for x in sys.argv[7].split(',')); C=CS[int(d)]-0.01; q=np.load(f); z=q['z']; assert any(lo<=a and b<=hi for lo,hi in q['runs']),'the window is not inside an interval of the list'
        S=SemiOp1(d,*p); n=int(((z.real>a)&(z.real<b)&(z.imag>-C)).sum()); y1=0.05; h=0.04
        def det(M,dM):                                                                        # phase, log|det|, d/dk log det of det(1-M)
            lu,pv=sla.lu_factor(np.eye(len(M))-M,check_finite=False,overwrite_a=True); D=np.diag(lu).copy(); return (-1)**int((pv!=np.arange(len(pv))).sum())*np.prod(D/abs(D)),np.log(abs(D)).sum(),-np.trace(sla.lu_solve((lu,pv),dM,check_finite=False))
        def ev(k):
            L,dL=S.dense(k,irr,True); P=S.PhiY; S.PhiY=S.PhiC
            try: L1,dL1=S.dense(k,irr,True)
            finally: S.PhiY=P
            u=det(L,dL); v=det(L+L1/(1j*k),dL+dL1/(1j*k)-L1/(1j*k*k)); return u,v,v[0]/u[0]*np.exp(v[1]-u[1])
        cor=[a-1j*C,b-1j*C,b+1j*y1,a+1j*y1,a-1j*C]; P=[]
        for u,v in zip(cor[:-1],cor[1:]): m=int(np.ceil(abs(v-u)/h)); P+=[u+(v-u)*i/m for i in range(m)]
        E=[ev(k) for k in P]; P.append(P[0]); E.append(E[0]); R=[abs(e[2]-1) for e in E]; w=[]
        # the phase between two points is unwrapped with the logarithmic derivative (trapezoidal prediction); a segment is halved until prediction and measured phase agree (criterion of zeros.winding)
        st=[(P[i],P[i+1],E[i],E[i+1],0) for i in range(len(P)-1)]; tot=np.zeros(2); npt=len(P)-1
        while st:
            u,v,e,f,lev=st.pop(); x=v-u; q=[]; good=True
            for j in (0,1):
                ph=np.angle(f[j][0]/e[j][0]); pr=(x*(e[j][2]+f[j][2])/2).imag; ph+=2*np.pi*np.round((pr-ph)/(2*np.pi)); q.append(ph); good&=abs(x)*abs(e[j][2]-f[j][2])<2.0 and abs(ph-pr)<0.8
            if good: tot+=q; continue
            if lev>30: raise RuntimeError('winding number: no convergence')
            c=(u+v)/2; g=ev(c); npt+=1; R.append(abs(g[2]-1)); st+=[(u,c,e,g,lev+1),(c,v,g,f,lev+1)]
        w=tot/(2*np.pi)
        print(f"d/R={d:g} {irr} {p} [{a:.10g},{b:.10g}] Im k > -{C:g}: zeros in the list {n}, of det(1-L) {w[0]:.4f}, of det(1-L-L1/(ik)) {w[1]:.4f}; largest |ratio-1| on the boundary {max(R):.4f}; {npt} points, {time.time()-t0:.0f} s")
