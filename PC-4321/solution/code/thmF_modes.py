#!/usr/bin/env python3
"""Numerical exponents of transverse modes about U(1)^2 near-horizon geometries with sections S^1 x S^2 (part F.5).  Lambda=-1.
Gauge: g = 2 Gam(x) dv dr + r^2 V dv^2 + 2 r H_a dx^a dv + gam_ab dx^a dx^b, A = r a_v dv + a_a dx^a, a=(x,1,2); a mode of order n multiplies every field by r^n (smooth in x).
The full 5D Einstein-Maxwell-CS equations are linearised pointwise (complex step) on N Gauss-Legendre nodes: 20N equations for 14N nodal values.
An exponent is a value of n where the smallest singular value of this matrix vanishes; the reflection R splits the unknowns into even and odd ones.

  thmF_modes.py test A B            type I at lambda=1, l/B^2=0.7: exponents in (A,B) against the exact roots of (C3)
  thmF_modes.py exact LAM L         test of the eigenvalue routine used by "near": type I, l/B^2=L: all exact exponents in (0.45,3.05) against those returned (about 40 s)
  thmF_modes.py zd G0 PAR A B       zero-dipole horizon of B.4 (lambda=1) with Gam(0)=G0; PAR=+1/-1 (R-even / R-odd modes)
  thmF_modes.py sq T LAM PAR A B    inhomogeneous horizon with dipole charge (Phi=beta=0), amplitude T, any lambda
  thmF_modes.py near zd G0 PAR | near sq T LAM PAR     all exponents in (0.4,5.6) by an eigenvalue method (about 25 s), and those next to 1..5
  thmF_modes.py near zd G0 PAR 12      the same for (0.4,12.6) and 1..12, with finer grids (zero-dipole horizons only; about 60 s)
  thmF_modes.py n1 zd G0 | n1 sq T LAM    kernel at n=1 after fixing the cross-section by  Gam^(1/2) S1 = const"""
import os
for _k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import sys, itertools, numpy as np, warnings; warnings.filterwarnings('ignore')
from scipy.optimize import minimize_scalar
from scipy.linalg import solve_triangular
leg=np.polynomial.legendre; S3=np.sqrt(3.0); LC=np.zeros((5,)*5)
for q in itertools.permutations(range(5)): LC[q]=np.linalg.det(np.eye(5)[list(q)])
def residual(g,d1,d2,A1,A2,Lam,lam):
    """E_ab = R_ab-Lam g_ab-2(F_ac F_b^c-g F^2/6),  M^b = nabla_a F^ab - lam/(2 sqrt3) eps^{b....}F F, from the 2-jets of g and A at M points"""
    gi=np.linalg.inv(g); dgi=-np.einsum('mab,mbcd,mce->maed',gi,d1,gi)
    T=(d1+np.einsum('mdcb->mdbc',d1)-np.einsum('mbcd->mdbc',d1))/2; Gam=np.einsum('mad,mdbc->mabc',gi,T)
    dT=(d2+np.einsum('mdcbe->mdbce',d2)-np.einsum('mbcde->mdbce',d2))/2; dG=np.einsum('made,mdbc->mabce',dgi,T)+np.einsum('mad,mdbce->mabce',gi,dT)
    Ric=np.einsum('mabca->mbc',dG)-np.einsum('mabac->mbc',dG)+np.einsum('maad,mdbc->mbc',Gam,Gam)-np.einsum('macd,mdba->mbc',Gam,Gam)
    F=np.einsum('mba->mab',A1)-A1; dF=np.einsum('mbac->mabc',A2)-A2; Fuu=np.einsum('mac,mcd,mbd->mab',gi,F,gi); F2=np.einsum('mab,mab->m',F,Fuu)
    E=Ric-Lam*g-2*(np.einsum('mac,mcd,mbd->mab',F,gi,F)-g*F2[:,None,None]/6)
    div=np.einsum('maca,mcd,mbd->mb',dgi,F,gi)+np.einsum('mac,mcda,mbd->mb',gi,dF,gi)+np.einsum('mac,mcd,mbda->mb',gi,F,dgi)+np.einsum('md,mdb->mb',np.einsum('maad->md',Gam),Fuu)
    return E,div+lam/(2*S3)*np.einsum('nabcd,mab,mcd->mn',LC,F,F)/np.sqrt(-np.linalg.det(g))[:,None]
NAMES=['V','Hx','H1','H2','gxx','gx1','gx2','g11','g12','g22','av','ax','a1','a2']
FAC={'V':0,'Hx':0,'H1':1,'H2':0,'gxx':-1,'gx1':1,'gx2':0,'g11':1,'g12':1,'g22':0,'av':0,'ax':0,'a1':1,'a2':0}   # field = (1-x^2)^FAC * smooth (regularity at the poles)
POS={'V':(0,0),'Hx':(0,2),'H1':(0,3),'H2':(0,4),'gxx':(2,2),'gx1':(2,3),'gx2':(2,4),'g11':(3,3),'g12':(3,4),'g22':(4,4)}; RP={'V':2,'Hx':1,'H1':1,'H2':1,'av':1}
def wjet(k,x): w=1-x**2; return {0:(np.ones_like(x),0*x,0*x),1:(w,-2*x,-2+0*x),-1:(1/w,2*x/w**2,2/w**2+8*x**2/w**3)}[k]
def add(name,jet,n,x,g,d1,d2,A1,A2):
    W,W1,W2=wjet(FAC[name],x); u,u1,u2=jet; m=RP.get(name,0)+n; f=W*u; fx=W1*u+W*u1; fxx=W2*u+2*W1*u1+W*u2
    if name in POS:
        for (a,b) in {POS[name],POS[name][::-1]}:
            g[:,a,b]+=f; d1[:,a,b,1]+=m*f; d1[:,a,b,2]+=fx; d2[:,a,b,1,1]+=m*(m-1)*f; d2[:,a,b,1,2]+=m*fx; d2[:,a,b,2,1]+=m*fx; d2[:,a,b,2,2]+=fxx
    else:
        b={'av':0,'ax':2,'a1':3,'a2':4}[name]; A1[:,b,1]+=m*f; A1[:,b,2]+=fx; A2[:,b,1,1]+=m*(m-1)*f; A2[:,b,1,2]+=m*fx; A2[:,b,2,1]+=m*fx; A2[:,b,2,2]+=fxx
class NH:
    """near-horizon data at the nodes: Gam, bg[name] (smooth parts), flux p: A_1 = p x + (1-x^2) a1"""
    def __init__(s,N,lam,Gam,bg,p=0.0): s.N=N; s.x,s.wq=leg.leggauss(N); s.D=diffmat(s.x); s.D2=s.D@s.D; s.lam=lam; s.Gam=Gam; s.bg=bg; s.p=p
    def base(s,dtype=float):
        M=s.N; g=np.zeros((M,5,5),dtype); d1=np.zeros((M,5,5,5),dtype); d2=np.zeros((M,5,5,5,5),dtype); A1=np.zeros((M,5,5),dtype); A2=np.zeros((M,5,5,5),dtype)
        for (a,b) in ((0,1),(1,0)): g[:,a,b]+=s.Gam; d1[:,a,b,2]+=s.D@s.Gam; d2[:,a,b,2,2]+=s.D2@s.Gam
        for k,u in s.bg.items(): add(k,(u,s.D@u,s.D2@u),0,s.x,g,d1,d2,A1,A2)
        A1[:,3,2]+=s.p; return g,d1,d2,A1,A2
    def check(s): return max(np.abs(z).max() for z in residual(*s.base(),-1.0,s.lam))
    def linop(s,n):
        x=s.x; w=1-x**2; N=s.N; h=1e-30; rows=[(i,j) for i in range(5) for j in range(i,5)]; px={0:0,1:0,2:1,3:-1,4:0}; C=np.zeros((3,14,N,20)); L=np.zeros((20*N,14*N))
        for k,name in enumerate(NAMES):
            for o in range(3):
                b=s.base(complex); jet=[np.zeros(N)]*3; jet[o]=1j*h*np.ones(N); add(name,jet,n,x,*b); E,M=residual(*b,-1.0,s.lam)
                for q,(i,j) in enumerate(rows): C[o,k,:,q]=E[:,i,j].imag/h
                C[o,k,:,15:]=M.imag/h
        for q in range(20):
            for k in range(14): L[q*N:(q+1)*N,k*N:(k+1)*N]=np.diag(C[0,k,:,q])+C[1,k,:,q][:,None]*s.D+C[2,k,:,q][:,None]*s.D2
        for q,(i,j) in enumerate(rows): L[q*N:(q+1)*N]*=(w**({2:2,-2:-1,1:1,-1:0,0:0}[px[i]+px[j]] if (i,j)!=(2,3) else 0))[:,None]     # regular scaling at the poles
        L[18*N:19*N]*=w[:,None]; return L
def diffmat(x):
    N=len(x); c=np.array([np.prod(x[i]-np.delete(x,i)) for i in range(N)]); D=(c[:,None]/c[None,:])/(x[:,None]-x[None,:]+np.eye(N)); np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1)); return D
ODD={'zd':{'Hx','H2','gx1','g12','ax','a2'},'sq':{'Hx','H1','gx2','g12','ax','a1'}}     # components odd under R: (x,phi2)->(-x,-phi2) for k||v ; (x,phi1)->(-x,-phi1) for k not || v
def parity_columns(N,odd,par):
    T=np.zeros((14*N,14*(N//2)))
    for b,k in enumerate(NAMES):
        for i in range(N//2): T[b*N+i,b*(N//2)+i]=1; T[b*N+N-1-i,b*(N//2)+i]=par*(-1 if k in odd else 1)
    return T
def pencil(o,T):
    a,b,c=[o.linop(n)@T for n in (1.0,2.0,3.0)]; c2=(c-2*b+a)/2; c1=b-a-3*c2; C=[a-c1-c2,c1,c2]; rn=sum(np.abs(z).max(1) for z in C); k=rn>1e-9*rn.max(); C=[z[k]/rn[k][:,None] for z in C]
    cs=np.linalg.norm(C[0]+1.5*C[1]+2.25*C[2],axis=0); C=[z/cs for z in C]; r=np.linalg.qr(np.concatenate(C,1))[1]; m=T.shape[1]; return r[:,:m],r[:,m:2*m],r[:,2*m:]
def exponents(C,a,b,h=0.01):
    f=lambda n: np.linalg.svd(C[0]+n*C[1]+n*n*C[2],compute_uv=False)[-1]; ns=np.arange(a,b+h,h)+0.00037; v=np.array([f(n) for n in ns]); good=[]; bad=[]
    for i in range(1,len(ns)-1):
        if v[i]<v[i-1] and v[i]<=v[i+1]:
            r=minimize_scalar(f,bounds=(ns[i-1],ns[i+1]),method='bounded',options=dict(xatol=1e-10)); m=max(v[i-1],v[i+1]); (good if r.fun<1e-3*m else bad).append((r.x,r.fun,m))
    return good,bad
def smin(C,n):
    """smallest singular value of C0+n C1+n^2 C2 (QR, then inverse iteration)"""
    R=np.linalg.qr(C[0]+n*C[1]+n*n*C[2],mode='r'); d=abs(np.diag(R)); R[np.diag_indices_from(R)]+=np.where(d<1e-300,1e-300,0); v=np.ones(R.shape[1])/np.sqrt(R.shape[1])
    for _ in range(4): u=solve_triangular(R,v,trans=1,check_finite=False); v=solve_triangular(R,u,check_finite=False); s=np.linalg.norm(v); v=v/s
    return 1/np.sqrt(s)
def settle(C,n):
    """nearest local minimum of the smallest singular value s, and its depth s(n)/max s(n+-0.01)"""
    s=lambda y: smin(C,y); f=s(n)
    if f>=1e-3*max(s(n-1e-3),s(n+1e-3)):          # not already a sharp zero: go downhill with growing steps until the minimum is bracketed, then minimise
        h=1e-4; l,r=s(n-h),s(n+h); d=0 if f<=min(l,r) else (1 if r<l else -1); x0,x1,f1=n,n+d*h,(r if d>0 else l)
        while d and abs(x1-n)<0.02:
            h*=1.6; x2=x1+d*h; f2=s(x2)
            if f2>=f1: break
            x0,x1,f1=x1,x2,f2
        lo,hi=(n-h,n+h) if d==0 else sorted((x0,x2)); n=minimize_scalar(s,bounds=(lo,hi),method='bounded',options=dict(xatol=1e-10)).x; f=s(n)
    return n,f/max(s(n-1e-2),s(n+1e-2))
def exponents_eig(C,a,b,tol=3e-2):
    """real n in (a,b) at which the rectangular pencil C(n)=C0+n C1+n^2 C2 has a null vector.  Candidates: eigenpairs (n,v) of two random square compressions, if n occurs (within tol) in both.
    Refinement with the full pencil: alternately v <- inverse iteration at n, n <- argmin |C(n)v|.  Kept if |C(n)v|/|v| < 0.05 of its value at n+-w, w=max(2e-4, 3 x shift of the candidate).
    About 1 % of these values are still displaced copies of a neighbouring exponent (found by a referee, reviews/review_final_1.md).  So each value is moved to the nearest minimum of the smallest
    singular value s(n) of C(n) (function settle); it is kept if s(n) < 0.2 s(n+-0.01) there, and values closer than 2e-5 are listed once.
    Returns (n, s(n)/s(n+-0.01)).  At n=1 the gauge modes form a large kernel; that cluster is returned as one entry"""
    import scipy.linalg as sl
    k,m=C[0].shape; I=np.eye(m); O=np.zeros((m,m)); ev=[]
    for seed in (0,1):
        S=np.random.default_rng(seed).normal(size=(m,k))/np.sqrt(k); A=[S@z for z in C]; P=(np.block([[O,I],[-A[0],-A[1]]]),np.block([[I,O],[O,A[2]]])); ev.append(sl.eig(*P))
    ok=lambda w: np.isfinite(w)&(abs(w.imag)<3e-2)&(w.real>a)&(w.real<b)
    out=[]; one=False
    for j,q in [(j,q) for j in (0,1) for q in np.where(ok(ev[j][0]))[0]]:
        (w0,V),wo=ev[j],ev[1-j][0]; w1=wo[ok(wo)]; z=w0[q]
        if not len(w1) or min(abs(w1-z))>tol: continue
        n=z.real; v=np.real(V[:m,q]*np.exp(-1j*np.angle(V[np.argmax(abs(V[:m,q])),q]))); v=v/np.linalg.norm(v)
        if abs(n-1)<1.5e-3: one=True; continue
        for it in range(12):
            R=np.linalg.qr(C[0]+n*C[1]+n*n*C[2],mode='r'); u=solve_triangular(R,v,trans=1,check_finite=False); v=solve_triangular(R,u,check_finite=False); v=v/np.linalg.norm(v)
            c=[z_@v for z_ in C]; p=np.polynomial.Polynomial([c[0]@c[0],2*c[0]@c[1],c[1]@c[1]+2*c[0]@c[2],2*c[1]@c[2],c[2]@c[2]]); r=p.deriv().roots(); r=r[abs(r.imag)<1e-9].real; n1=r[np.argmin(abs(r-n))]; d=abs(n1-n); n=n1
            if d<1e-11: break
        f=lambda y: np.linalg.norm(c[0]+y*c[1]+y*y*c[2]); h=max(2e-4,3*abs(n-z.real)); ratio=f(n)/max(f(n-h),f(n+h))
        if abs(n-1)<1.5e-3: one=True; continue
        if ratio<5e-2 and a<n<b and all(abs(n-o[0])>1e-6 for o in out): out.append((n,ratio))
    good=[]
    for n,_ in out:
        n,q=settle(C,n)
        if q<0.2 and a<n<b and abs(n-1)>1.5e-3 and all(abs(n-o[0])>2e-5 for o in good): good.append((n,q))
    return sorted(good+([(1.0,0.0)] if one else []))
# ---- backgrounds
def typeI(N,l,lam,p=1.0):
    """BTZ x S^2 in units with |Lambda|=1: B^2 = p^2/l"""
    B=p/np.sqrt(l); o=np.ones(N); w1=np.sqrt(2+4/3*B*B); a2=1/(4/3*B*B-1); return NH(N,lam,o,{'V':0*o,'H2':w1*o,'gxx':a2*o,'g11':a2*o,'g22':o},p=-B*a2)
def zero_dipole(N,G0):
    import thmB_lambda1_numerics as b1
    s=b1.S(14); y=2*s.t-1; T=[np.cos(k*np.arccos(np.clip(y,-1,1))) for k in range(6)]; rng=np.random.default_rng(11); g=0.30
    for trial in range(400):
        rf=lambda a: sum(a*rng.normal()/(1+k)**1.5*T[k] for k in range(1,5)); th=np.exp(np.log(10**rng.uniform(-1.3,0.2))+rf(0.3)); U=np.log(g)+rf(0.4); V=np.log(th.mean()/(4*g*g))+rf(0.4)+0.5*rng.normal()
        ps=rng.uniform(-1.3,1.3)*np.sqrt(g)*np.exp(rf(0.4)); Y,ok,nr=s.newton(np.concatenate([th,U,V,ps,[rng.uniform(-0.6,0.6)]]),g,tol=1e-9)
        if ok and s.split(Y)[0].min()>0 and s.tail(Y)<1e-3: break
    s2=b1.S(24); Y=s.interp(Y,24)
    for g in np.linspace(0.30,G0,2+int(abs(G0-0.30)/0.005)): Y,ok,nr=s2.newton(Y,g,tol=1e-11); assert ok
    x=leg.leggauss(N)[0]; t=x*x; w=1-t; D=diffmat(x); mu=b1.mu; ev=lambda a: np.polynomial.chebyshev.chebval(2*t-1,s2.coef(a)); th,U,V,ps,P0=s2.split(Y); th=ev(th); G=np.exp(ev(U)); F=np.exp(ev(V)); ps=ev(ps); Ph=P0+w*ps
    integ=lambda f: (lambda c: leg.legval(x,c)-leg.legval(0.0,c))(leg.legint(leg.legfit(x,f,N-1))); om=integ(-(4*mu/3)*ps**2*(Ph+2*P0)*G*F**2/th**2); p=th/(G*F); a2=integ(om*(D@(w*ps))+mu*ps*(Ph+P0)*F/th)
    return NH(N,1.0,G,{'V':-G+w*p,'H1':p,'H2':w*p*om,'gxx':G/th,'g11':p,'g12':p*om,'g22':F+w*p*om**2,'av':Ph,'a1':ps,'a2':a2})
def rng(x,f):
    """minimum and maximum on [-1,1], poles included, of the function with values f at the Gauss-Legendre nodes x"""
    v=leg.legval(np.linspace(-1,1,4001),leg.legfit(x,f,len(x)-1)); return v.min(),v.max()
def squashed(N,T,lam,l0=2,verbose=True):
    """Phi=beta=0:  Q=w th, Gam=e^U, P=|k|^2=Gam e^-W :  Q''=-2+6Gam, (QU')'=-2+2Gam+e^-W+(4/3)c^2 e^W/Gam^2, (QW')'=2(e^-W-1).
    Branch bifurcating from BTZ x S^2 at H=4L/(4+L), L=l0(l0+1); T = Legendre coefficient of W at l0"""
    x,wq=leg.leggauss(N); D=diffmat(x); w=1-x*x; L=l0*(l0+1); H=4*L/(4+L); B2=2/(H-4/3); G0=1/(H*B2); one=np.ones(N); P=leg.Legendre.basis(l0)(x); top=np.linalg.inv(leg.legvander(x,N-1))[-1]
    Y=np.concatenate([one*(1-3*G0),np.log(G0)*one,0*one,[np.sqrt(B2)*G0**1.5]])
    def F(Y,t):
        th,U,W,c=Y[:N],Y[N:2*N],Y[2*N:3*N],Y[3*N]; G=np.exp(U); Q=w*th; Q1=-2*x*th+w*(D@th); op=lambda f: Q1*(D@f)+Q*(D@(D@f))
        return np.concatenate([D@Q1+2-6*G,op(U)+2-2*G-np.exp(-W)-4/3*c**2*np.exp(W)/G**2,op(W)-2*(np.exp(-W)-1),[top@th,(2*l0+1)/2*(wq@(W*P))-t]])
    m=int(np.ceil(abs(T)/0.05))
    for t in np.linspace(0,T,m+1)[1:]:
        if t==T/m: Y[2*N:3*N]+=t*P
        for it in range(30):
            r=F(Y,t); C=Y.astype(complex); J=[]
            if np.abs(r).max()<1e-11: break
            for i in range(len(Y)): C[i]+=1e-30j; J.append(F(C,t).imag/1e-30); C[i]=Y[i]
            Y=Y+np.linalg.lstsq(np.array(J).T,-r,rcond=1e-14)[0]
        assert np.abs(F(Y,t)).max()<1e-9
    th,U,W,c=Y[:N],Y[N:2*N],Y[2*N:3*N],Y[3*N]; G=np.exp(U); Pk=G*np.exp(-W); dav=c/(G*Pk); q=wq@dav; ci=leg.legint(leg.legfit(x,dav,N-1)); av=leg.legval(x,ci)-leg.legval(-1.0,ci)
    if verbose: print('  c=%.8f  Gam in [%.4f,%.4f]  |k|^2/Gam in [%.4f,%.4f]  dipole charge q=%.5f'%(c,*rng(x,G),*rng(x,np.exp(-W)),q))
    return NH(N,lam,G,{'V':-G+Pk,'H2':Pk,'gxx':G/th,'g11':th/(G*Pk),'g22':Pk,'a1':(av-q*(1+x)/2)/w},p=q/2)
def roots_C3(H,lam,nmax,Lmax):
    """exact exponents of type I, units B=1"""
    mu=2*lam/S3; h=-np.sqrt(H); out=[]          # sign of h relative to B and mu: orientation used in typeI()
    for l in range(1,Lmax+1):
        K=(2-H/2)*l*(l+1); q=np.poly1d([1,2*mu,-H-2*K,-2*mu*H-2*K*mu,K*K-2*K*(2-H/2)])     # q(y)
        out+= [(1+np.sqrt(1+4*K/H))/2,(-3+np.sqrt(1+4*K/H))/2]+[(-1+np.sqrt(1+4*s/H))/2 for s in np.roots([1,-2*K-(H+4/3),K*K-(4-H)*K])]+[y/h for y in q.roots]+[-y/h-1 for y in q.roots]
    out+=[(-1+np.sqrt(5+16/(3*H)))/2,-2*mu/h,2*mu/h-1]; return sorted(float(np.real(z)) for z in out if abs(np.imag(z))<1e-12 and 0<np.real(z)<nmax)
def kernel_n1(o,odd):
    """n=1 modes with Gam^(1/2) S1 = const (S1 = trace of the first-order change of gam_ab /2; this fixes the cross-section)"""
    N=o.N; x=o.x; res={}
    f=lambda k: o.bg.get(k,np.zeros(N))*wjet(FAC[k],x)[0]; g=np.zeros((N,3,3)); idx={'gxx':(0,0),'gx1':(0,1),'gx2':(0,2),'g11':(1,1),'g12':(1,2),'g22':(2,2)}
    for k,(i,j) in idx.items(): g[:,i,j]=g[:,j,i]=f(k)
    gi=np.linalg.inv(g); S=np.zeros((N,14*N))
    for k,(i,j) in idx.items(): m=NAMES.index(k); S[:,m*N:(m+1)*N]=np.diag(gi[:,i,j]*wjet(FAC[k],x)[0]*(1 if i==j else 2)/2*np.sqrt(o.Gam))
    L=o.linop(1.0); rn=np.linalg.norm(L,axis=1); rn[rn<1e-10*rn.max()]=1; L=L/rn[:,None]
    for par in (1,-1):
        T=parity_columns(N,odd,par); A=np.vstack([L,S])@T; B=np.hstack([A,np.r_[np.zeros(len(L)),-np.ones(N)][:,None]]) if par==1 else A; u,s,vt=np.linalg.svd(B,full_matrices=False); res[par]=(s[::-1][:3],vt[::-1][:3])
    return res
if __name__=='__main__':
    m=sys.argv[1]; a=sys.argv[2:]; N=44
    if m=='test':
        l=0.7; lam=1.0; N=30; o=typeI(N,l,lam); print('type I, lambda=1, l/B^2=0.7: residual of the background %.0e'%o.check()); A,B=float(a[0]),float(a[1]); ex=[z for z in roots_C3(4/3+2*l,lam,B,12) if z>A]
        num=sorted(sum([[z[0] for z in exponents(pencil(o,parity_columns(N,ODD['sq'],p)),A,B)[0]] for p in (1,-1)],[])); print('numerical:',' '.join('%.6f'%z for z in num)); print('exact    :',' '.join('%.6f'%z for z in ex)); print('every numerical value is an exact root or n=1: max distance %.1e'%max(min(abs(z-y) for y in ex+[1.0]) for z in num)); print('exact roots not in the numerical list (closer than the scan step 0.01 to another one):',' '.join('%.6f'%y for y in ex if min(abs(z-y) for z in num)>1e-5))
    elif m=='exact':
        lam,l=float(a[0]),float(a[1]); A,B=0.45,3.05; ex=[z for z in roots_C3(4/3+2*l,lam,B,30) if z>A and abs(z-1)>2e-3]
        for N in (28,36,44):
            o=typeI(N,l,lam); num=[z[0] for p in (1,-1) for z in exponents_eig(pencil(o,parity_columns(N,ODD['sq'],p)),A,B) if z[0]!=1.0]; dev=[min(abs(z-y) for y in ex) for z in num]
            print('type I, lambda=%g, l/B^2=%g, N=%d: %d exact exponents, %d found, %d missed; %d values returned, %d spurious; largest deviation %.0e'%(lam,l,N,len(ex),sum(1 for y in ex if min(abs(y-z) for z in num)<1e-6),sum(1 for y in ex if min(abs(y-z) for z in num)>=1e-6),len(num),sum(1 for d in dev if d>=1e-6),max(d for d in dev if d<1e-6)),flush=True)
    elif m in ('zd','sq'):
        o=zero_dipole(N,float(a[0])) if m=='zd' else squashed(N,float(a[0]),float(a[1])); a=a[1:] if m=='zd' else a[2:]; par,A,B=int(a[0]),float(a[1]),float(a[2]); print(m,sys.argv[2:],'background residual (5D equations) %.0e'%o.check()); good,bad=exponents(pencil(o,parity_columns(N,ODD[m],par)),A,B)
        print('  R-%s exponents in (%g,%g):'%('even' if par==1 else 'odd',A,B),' '.join('%.5f'%z[0] for z in good),'' if not bad else ' | unresolved: '+' '.join('%.3f(%.0e)'%z[:2] for z in bad))
    elif m=='near':          # near zd G0 PAR | near sq T LAM PAR : union of the exponents found at two resolutions, and those next to the integers 1..5
        par=int(a[2] if a[0]=='zd' else a[3]); nm=int(a[3]) if a[0]=='zd' and len(a)>3 else 5; S=[]
        for N in ((28,32) if a[0]=='sq' else (40,44) if nm==5 else (56,64)):
            o=zero_dipole(N,float(a[1])) if a[0]=='zd' else squashed(N,float(a[1]),float(a[2]),verbose=False); C=pencil(o,parity_columns(N,ODD[a[0]],par)); S.append([z[0] for z in exponents_eig(C,0.4,nm+0.6)]); print('near',a,'N=%d'%N,'background residual %.0e;'%o.check(),len(S[-1]),'exponents in (0.4,%.1f)'%(nm+0.6))
        both=[x for x in S[1] if min(abs(x-y) for y in S[0])<1e-3]; single=[x for x in S[1] if x not in both]+[y for y in S[0] if min(abs(x-y) for x in S[1])>=1e-3]
        print('   found at both N (%d), largest difference %.0e:'%(len(both),max(min(abs(x-y) for y in S[0]) for x in both)),' '.join('%.4f'%z for z in both)); print('   found at one N only:',' '.join('%.4f'%z for z in sorted(single)))
        print('   nearest to 1..%d:'%nm,' '.join('%d: %.4f;'%(k,min((z for z in both+single if z!=1.0),key=lambda z:abs(z-k))) for k in range(1,nm+1)))
        print('   direct test, smallest singular value at n=k divided by its value at k+0.05:',' '.join('%d: %.0e;'%(k,smin(C,k)/smin(C,k+0.05)) for k in range(1,nm+1)))
    elif m=='n1':
        o=zero_dipole(N,float(a[1])) if a[0]=='zd' else squashed(N,float(a[1]),float(a[2])); r=kernel_n1(o,ODD[a[0]]); print('n=1',a,'background residual %.0e'%o.check())
        for p in (1,-1): print('   R-%s modes with Gam^(1/2)S1=const: smallest singular values'%('even' if p==1 else 'odd'),' '.join('%.1e'%z for z in r[p][0]),'; const of the first: %.3f'%(r[p][1][0][-1] if p==1 else 0))
