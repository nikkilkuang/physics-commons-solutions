#!/usr/bin/env python3
"""Part N (NUMERICAL, no proof).  Step 1: smooth solutions that leave a near-horizon geometry S1xS2 of zero dipole charge along its mode of order n=1, as power series in r.

  numN_flow.py NAME N Np M FILE      horizon NAME of numN_start.json (or JSON:NAME), N Gauss-Legendre nodes, Legendre degrees < Np for the orders m>=1, orders m<=M; the series is stored in FILE (pickle).
Step 2 (summation up to the AdS5 boundary and tests) is numN_eval.py.
Environment: NPROC (processes, default 1), PREC (bits, default 420), TOL (default 1e-40), DIG (stored digits, default 80), OMP_NUM_THREADS.

Coordinates (t,r,x,phi1,phi2), S=1-x^2; conformal gauge:
  g=e^{2nu}(dr^2/r^2+dx^2/Q0(x))+G_ab,  G=diag(r,1,1) [[a,S b,c],[S b,S d,S e],[c,S e,f]] diag(r,1,1),  A=(r al,S be,ga);   a,b,d,f,al,be,nu even in x, c,e,ga odd (horizons with the reflection x -> -x).
Every field is a power series in r, coefficients u_m(x) = polynomials in xi of degree < Np, x=X(xi) a fixed odd polynomial (Chebyshev coefficients 'c' of the start file) that makes the waves equally long.
With '=r d_r, P=diag(1,0,0), G'=(r d_r+P..+..P)G, A'=(r d_r+P)A, H=G^{-1}G', K=G^{-1}G_x, l=|Lambda|, AA=A'A'+Q0 A_x A_x the field equations are ten second-order equations
  G''+(tr H/2)G'+Q0(G_xx-G_x G^{-1}G_x)+(Q0'/2+Q0 tr K/2)G_x-G'G^{-1}G'-2 l e^{2nu}G+4(AA-G tr(G^{-1}AA)/3)=0,
  A''+(tr H/2)A'+Q0(A_xx-G_x G^{-1}A_x)+(Q0'/2+Q0 tr K/2)A_x-G'G^{-1}A'-(4 lam/sqrt3) sqrt(Q0/-det G) G(A' x A_x)=0,
  nu''+Q0 nu_xx+Q0' nu_x/2+[l e^{2nu}-(tr H/2)^2-Q0(tr K/2)^2+tr H^2/4+Q0 tr K^2/4+(2/3)tr(G^{-1}AA)]/2=0,
and two constraints (function node), which are not imposed but monitored.  Order m is linear in u_m: L(m)u_m=(lower orders), L(m)=L0+m L1+m^2 L2; order 1 is the kernel of L(1)."""
import os
for _k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import sys, time, json, pickle, multiprocessing as mp_, numpy as np, scipy.linalg as sl
from flint import arb, arb_mat, arb_poly, arb_series, ctx, fmpq
HERE=os.path.dirname(os.path.abspath(__file__)); leg=np.polynomial.legendre; R3=range(3)
FN=['a','b','c','d','e','f','al','be','ga','nu']; ODD={'c','e','ga'}; SW={'b','d','e','be'}; PP=(1,0,0); TOL=float(os.environ.get('TOL','1e-40')); DIG=int(os.environ.get('DIG','80')); NPROC=int(os.environ.get('NPROC','1'))
mid=lambda v: [z.mid() for z in v]; fl=lambda v: np.array([float(z) for z in v])
# ---------------------------------------------------------------- grid
def xpoly(c):
    """X(xi)=sum c_j T_j(xi), j odd, and its first two derivatives; the coefficient of T_1 is 1-(sum of the others), so that X(1)=1 exactly"""
    T=[arb_poly([1]),arb_poly([0,1])]
    for j in range(2,len(c)): T.append(2*arb_poly([0,1])*T[-1]-T[-2])
    X=(1-sum((arb(float(z)) for z in c[3::2]),arb(0)))*T[1]
    for j in range(3,len(c),2): X=X+arb(float(c[j]))*T[j]
    return X,X.derivative(),X.derivative().derivative()
class Grid:
    """the positive ones of N Gauss-Legendre nodes xi, x=X(xi); De, Do: d/dx of even and odd functions (matrices in ball arithmetic, midpoints), de, do: the same in double precision"""
    def __init__(g,N,c):
        X=sorted([arb.legendre_p_root(N,k).mid() for k in range(N)],key=float)[N//2:]; F=[-z for z in X[::-1]]+X; g.N=N; g.h=h=len(X); g.c=np.array(c); g.Xi=X; P=xpoly(c); g.X=[P[0](z).mid() for z in X]; dX=[P[1](z) for z in X]; g.S=[(1-z*z).mid() for z in g.X]; g.x=fl(g.X); w=[]
        for i in range(N):
            p=arb(1)
            for j in range(N):
                if j!=i: p*=(F[i]-F[j])
            w.append(p.mid())
        D=[[(w[i]/w[j]/(F[i]-F[j])).mid() if j!=i else None for j in range(N)] for i in range(N)]
        for i in range(N): D[i][i]=(-sum((D[i][j] for j in range(N) if j!=i),arb(0))).mid()
        red=lambda sg: arb_mat(h,h,[((D[h+i][h+j]+sg*D[h+i][h-1-j])/dX[i]).mid() for i in range(h) for j in range(h)]); g.De,g.Do=red(1),red(-1); tn=lambda M: np.array([[float(M[i,j]) for j in range(h)] for i in range(h)]); g.de,g.do=tn(g.De),tn(g.Do); v=[]
        for i in range(N):
            p=arb(1)
            for j in range(N):
                if j!=i: p*=-F[j]/(F[i]-F[j])
            v.append(p)
        g.at0=[(v[h+i]+v[h-1-i]).mid() for i in range(h)]                                          # weights of the value at x=0 (even functions)
    def dx(g,v,odd): M=(g.Do if odd else g.De)*arb_mat(g.h,1,list(v)); return [M[i,0].mid() for i in range(g.h)]
    def integ(g,v):
        """odd antiderivative of an even function"""
        A=lambda b: [z.mid() for z in g.Do.solve(arb_mat(g.h,1,list(b)),algorithm='approx').entries()]; y=A(v)
        for _ in range(2): r=(g.Do*arb_mat(g.h,1,y)).entries(); y=[(a+c).mid() for a,c in zip(y,A([(p-q).mid() for p,q in zip(v,r)]))]
        return y
class V_:
    """vector of arb numbers with elementwise operations"""
    __slots__=('v',)
    def __init__(s,v): s.v=v
    def _b(s,o): return o.v if isinstance(o,V_) else [o]*len(s.v)
    def __add__(s,o): return V_([a+b for a,b in zip(s.v,s._b(o))])
    __radd__=__add__
    def __sub__(s,o): return V_([a-b for a,b in zip(s.v,s._b(o))])
    def __rsub__(s,o): return V_([b-a for a,b in zip(s.v,s._b(o))])
    def __mul__(s,o): return V_([a*b for a,b in zip(s.v,s._b(o))])
    __rmul__=__mul__
    def __truediv__(s,o): return V_([a/b for a,b in zip(s.v,s._b(o))])
    def __neg__(s): return V_([-a for a in s.v])
# ---------------------------------------------------------------- horizon
def horizon(g,st):
    """zero-dipole near-horizon geometry (B1)-(B4) with C^2=1, Gamma(0)=1, k=d_1: Q0=S q, Gamma=e^U, F=e^V, Phi=P0+S psi, for given lambda and l=|Lambda| (|Lambda|Gamma(0) in invariant terms).
    Start values: even Legendre coefficients in xi.  Newton in double precision, then chord iteration in high precision."""
    h=g.h; lam=st['lam']; l=st['l']; mu=2*lam/np.sqrt(3); zero=arb(0); xi=fl(g.Xi)
    def res(q,U,V,ps,P0,D,exp,x,w,mu_,l_,E):
        G=exp(U); F=exp(V); P=P0+w*ps; A1=P+P0; A2=P+2*P0; de,do=D; Px=w*de(ps)-2*x*ps; qx=de(q); Q=w*q; Qx=w*qx-2*x*q; Qxx=w*do(qx)-4*x*qx-2*q; Pxx=w*do(de(ps))-4*x*de(ps)-2*ps; cq=mu_*ps*A1/q; bq=(4*mu_/3)*ps*ps*A2/(q*q); Ux=de(U); Vx=de(V)
        Nn=(P*P/G)*4/3-(G*F*Px*Px)*4/3+(cq*cq*F*Q)*8/3+bq*bq*G*F*F*Q*Q; Rr=-2+2*l_*G+Q/(G*G*F)+(P*P/G)*8/3+(G*F*Px*Px)*4/3+(cq*cq*F*Q)*4/3
        return [Qxx+2-6*l_*G, Qx*Vx+Q*do(Vx)-(2*l_*G-Nn), Qx*Ux+Q*do(Ux)-Rr, G*F*(Pxx+(Ux+Vx)*Px)+P/G+2*mu_*P*cq*F+cq*bq*Q*G*F*F],[E(U)]
    ev=lambda c: leg.legval(xi,np.array([[a,0.0] for a in c]).ravel()); Y=np.concatenate([ev(st[k]) for k in ('q','U','V','ps')]+[[st['P0']]]); w0=fl(g.at0); Dd=(lambda v: g.de@v, lambda v: g.do@v); sp=lambda Y: (Y[:h],Y[h:2*h],Y[2*h:3*h],Y[3*h:4*h],Y[4*h]); wf=fl(g.S)
    Fd=lambda Y: (lambda r: np.concatenate(r[0]+[np.array(r[1])]))(res(*sp(Y),Dd,np.exp,g.x,wf,mu,l,lambda v: w0@v))
    def jac(Y):
        C=Y.astype(complex); J=[]
        for i in range(4*h+1): C[i]+=1e-30j; J.append(Fd(C).imag/1e-30); C[i]=Y[i]
        return np.array(J).T
    for it in range(30):
        D=np.ones(4*h+1); D[:h]=Y[:h]; A=jac(Y)*D; rs=1/np.abs(A).max(1); dY=D*np.linalg.solve(A*rs[:,None],-Fd(Y)*rs); m=max(np.abs(dY[:h]/Y[:h]).max(),np.abs(dY[h:]).max()); Y=Y+dY*min(1,0.3/m)
        if m<1e-9: break
    mua=2*arb(fmpq(int(round(lam*10**6)),10**6))/arb(3).sqrt(); la=arb(fmpq(int(round(l*10**12)),10**12)); Da=(lambda v: V_(g.dx(v.v,False)), lambda v: V_(g.dx(v.v,True))); Z=[arb(float(z)) for z in Y]; D=np.ones(4*h+1); D[:h]=Y[:h]; A=jac(Y)*D; rs=1/np.abs(A).max(1); lu=sl.lu_factor(A*rs[:,None]); last=None
    for it2 in range(80):
        e,b=res(*[V_(Z[k*h:(k+1)*h]) for k in range(4)],Z[4*h],Da,lambda v: V_([a.exp() for a in v.v]),V_(g.X),V_(g.S),mua,la,lambda v: sum((a*c for a,c in zip(g.at0,v.v)),zero)); rr=[(z*arb(float(q))).mid() for z,q in zip([z for q in e for z in q.v]+b,rs)]; mx=max(abs(z) for z in rr).mid(); f=float(mx)
        if f<1e-100 or (last is not None and it2>3 and not f<0.5*last): break
        last=f; d=-D*sl.lu_solve(lu,np.array([float(z/mx) for z in rr])); Z=[(z+arb(float(q))*mx).mid() for z,q in zip(Z,d)]
    U=fl(Z[h:2*h]); print('horizon: lambda=%g, |Lambda|Gamma(0)=%.8f, Phi*=%.8f; Newton %d steps, high precision residual %.1e; |Lambda|Gamma between %.5f and %.5f'%(lam,l,float(Z[4*h]),it+1,f,l*np.exp(U.min()),l*np.exp(U.max())),flush=True); return dict(q=Z[:h],U=Z[h:2*h],V=Z[2*h:3*h],ps=Z[3*h:4*h],P0=Z[4*h],mu=mua,l=la,lam=lam)
# ---------------------------------------------------------------- field equations at one node
_W=[None]
def dl(u):
    """r d_r of a power series (_W: multipliers of the first two coefficients, used to extract the linear operator)"""
    c=u.coeffs(); w=_W[0]; return arb_series([(k if w is None else w[k])*z for k,z in enumerate(c)],ctx.cap) if len(c)>0 else u
def node(J,S,x,Q,l,cl,M,con=False):
    """J[k]=(f,f_x,f_xx) as arb_series in r; returns the ten equations (con: and the constraints c1 (r,x) and c2 (rr-xx))"""
    Q0,Q0x,Q0xx=Q; f={}
    for k in FN: t=J[k]; f[k]=(S*t[0],S*t[1]-2*x*t[0],S*t[2]-4*x*t[1]-2*t[0]) if k in SW else t
    T=lambda q: ((f['a'][q],f['b'][q],f['c'][q]),(f['b'][q],f['d'][q],f['e'][q]),(f['c'][q],f['e'][q],f['f'][q])); VV=lambda q:(f['al'][q],f['be'][q],f['ga'][q]); g0,gx,gxx=T(0),T(1),T(2); A0,Ax,Axx=VV(0),VV(1),VV(2); nu=f['nu']
    D=lambda z,p: dl(z)+p*z if p else dl(z); gp=[[None]*3 for _ in R3]; gpp=[[None]*3 for _ in R3]
    for a in R3:
        for b in range(a,3): gp[a][b]=gp[b][a]=D(g0[a][b],PP[a]+PP[b]); gpp[a][b]=D(gp[a][b],PP[a]+PP[b])
    Ap=[D(A0[a],PP[a]) for a in R3]; App=[D(Ap[a],PP[a]) for a in R3]
    cof=lambda a,b: g0[(a+1)%3][(b+1)%3]*g0[(a+2)%3][(b+2)%3]-g0[(a+1)%3][(b+2)%3]*g0[(a+2)%3][(b+1)%3]; gi=[[None]*3 for _ in R3]
    for a in R3:
        for b in range(a,3): gi[a][b]=cof(a,b)
    det=g0[0][0]*gi[0][0]+g0[0][1]*gi[0][1]+g0[0][2]*gi[0][2]; idet=1/det
    for a in R3:
        for b in range(a,3): gi[a][b]=gi[b][a]=gi[a][b]*idet
    mm=lambda X_,Y_: [[X_[a][0]*Y_[0][b]+X_[a][1]*Y_[1][b]+X_[a][2]*Y_[2][b] for b in R3] for a in R3]; mv=lambda X_,v: [X_[a][0]*v[0]+X_[a][1]*v[1]+X_[a][2]*v[2] for a in R3]; zero=arb_series([0],M); tr=lambda H,K: sum((H[a][b]*K[b][a] for a in R3 for b in R3),zero); dot=lambda u,v: u[0]*v[0]+u[1]*v[1]+u[2]*v[2]
    Hy=mm(gi,gp); Hx=mm(gi,gx); ty=(Hy[0][0]+Hy[1][1]+Hy[2][2])/2; tx=(Hx[0][0]+Hx[1][1]+Hx[2][2])/2; N2=(2*nu[0]).exp(); kx=Q0x/2+Q0*tx; esi=(-det/Q0).rsqrt(); AA=[[None]*3 for _ in R3]
    for a in R3:
        for b in range(a,3): AA[a][b]=AA[b][a]=Ap[a]*Ap[b]+Q0*(Ax[a]*Ax[b])
    tA=tr(gi,AA)/3; yy=mm(gp,Hy); xx=mm(gx,Hx); V=mv(gi,Ap); W=mv(gi,Ax); X_=[Ap[(a+1)%3]*Ax[(a+2)%3]-Ap[(a+2)%3]*Ax[(a+1)%3] for a in R3]; gX=mv(g0,X_); gV=mv(gp,V); gW=mv(gx,W); E={}
    for a in R3:
        for b in range(a,3): E[a,b]=gpp[a][b]+ty*gp[a][b]+Q0*(gxx[a][b]-xx[a][b])+kx*gx[a][b]-yy[a][b]-2*l*(N2*g0[a][b])+4*(AA[a][b]-g0[a][b]*tA)
    Mx=[App[a]+ty*Ap[a]+Q0*(Axx[a]-gW[a])+kx*Ax[a]-gV[a]-cl*(esi*gX[a]) for a in R3]; ny=dl(nu[0]); hyy=tr(Hy,Hy)/4; hxx=Q0*tr(Hx,Hx)/4; gr=ty*ty+Q0*tx*tx
    Nq=dl(ny)+Q0*nu[2]+Q0x*nu[1]/2+(l*N2-gr+hyy+hxx+2*tA)/2; out=[E[0,0],E[0,1]/S,E[0,2],E[1,1]/S,E[1,2]/S,E[2,2],Mx[0],Mx[1]/S,Mx[2],Nq]
    if not con: return out
    return out+[(Q0*(-dl(tx)+nu[1]*ty+ny*tx-tr(Hy,Hx)/4-2*dot(V,Ax)))/S, -2*dl(ty)+3*l*N2-gr+2*(ny*ty-Q0*nu[1]*tx)-(hyy-hxx)-2*(dot(V,Ap)-Q0*dot(W,Ax))]
# ---------------------------------------------------------------- power series
ex=lambda e: (lambda t: (int(t[0]),int(t[1])))(e.man_exp()); un=lambda p: arb(p[0])*arb(2)**p[1]
def _res(i): return [ex(e) for e in _S.res1(_A[0],i,_A[1])]
def _lin(i):
    """derivatives of the ten equations at node i with respect to the 2-jet of every field at order m=0,1,2 (high precision)"""
    s=_S; g=s.g; ctx.cap=2; out=[]; Q=[z[i] for z in s.Q]; base={k:[z[0][i] for z in (s.u[k],s.ux[k],s.uxx[k])] for k in FN}; one=arb(1); zero=arb(0)
    for m in R3:
        _W[0]=[0,m]; A=[]
        for k in FN:
            for t in R3: J={a:tuple(arb_series([v,one if (a==k and j==t) else zero],2) for j,v in enumerate(b)) for a,b in base.items()}; A.append([ex((e[1] if e.length()>1 else zero).mid()) for e in node(J,g.S[i],g.X[i],Q,s.l,s.cl,2)])
        out.append(A)
    _W[0]=None; return out
class Series:
    def __init__(s,g,nh,Np):
        """order 0: the near-horizon geometry of part B in the coordinates of the header"""
        s.g=g; h=g.h; N=g.N; s.Np=Np; s.l=nh['l']; s.lam=nh['lam']; s.sig=arb(0); X,S=g.X,g.S; q,U,V,ps,P0,mu=[nh[k] for k in ('q','U','V','ps','P0','mu')]; s.cl=2*mu; G=[z.exp() for z in U]; F=[z.exp() for z in V]; P=[P0+a*b for a,b in zip(S,ps)]; A1=[z+P0 for z in P]; A2=[z+2*P0 for z in P]; d=[a/(b*c) for a,b,c in zip(q,G,F)]
        om=g.integ([-(4*mu/3)*a*a*b*c*f*f/(e*e) for a,b,c,f,e in zip(ps,A2,G,F,q)]); psx=g.dx(ps,False); a1x=[a*b-2*x*c for a,b,c,x in zip(S,psx,ps,X)]; a2=g.integ([o*y+mu*a*b*f/e for o,y,a,b,f,e in zip(om,a1x,ps,A1,F,q)]); qx=g.dx(q,False); qxx=g.dx(qx,True)
        s.Q=[mid([a*b for a,b in zip(S,q)]),mid([a*b-2*x*c for a,b,c,x in zip(S,qx,q,X)]),mid([w*a-4*x*b-2*c for w,a,b,c,x in zip(S,qxx,qx,q,X)])]; s.q=q; s.u={k:[] for k in FN}; s.ux={k:[] for k in FN}; s.uxx={k:[] for k in FN}
        z0=dict(d=d,e=[a*b for a,b in zip(d,om)],f=[f+a*b*b*z for f,a,b,z in zip(F,d,om,S)],a=[-a+z*b for a,z,b in zip(G,S,d)],b=d,c=[z*a*b for z,a,b in zip(S,d,om)],al=P,be=ps,ga=a2,nu=[z/2 for z in U])
        for k in FN: s.put(k,0,z0[k])
        r=s.residual(0,True); print('  order 0: residual of the 10 equations %.0e, of the 2 constraints %.0e'%tuple(max(abs(float(r[i][q])) for i in range(h) for q in qs) for qs in (range(10),(10,11))),flush=True)
        P=[[arb(1)]*h,list(g.Xi)]                                                                    # Galerkin projection on the degrees < Np
        for L in range(1,N): P.append([(((2*L+1)*x*a-L*b)/(L+1)).mid() for x,a,b in zip(g.Xi,P[L],P[L-1])])
        w=[(2*(1-x*x)/(N*P[N-1][i])**2).mid() for i,x in enumerate(g.Xi)]; s.par=[int(k in ODD) for k in FN]; Ls=[list(range(p,Np,2)) for p in (0,1)]; s.E=[arb_mat([[P[L][i] for L in v] for i in range(h)]) for v in Ls]; s.Pi=[arb_mat([[((2*L+1)*w[i]*P[L][i]).mid() for i in range(h)] for L in v]) for v in Ls]; s.n=[len(z) for z in Ls]; s.off=np.concatenate([[0],np.cumsum([s.n[p] for p in s.par])])
        R=s.pmap(_lin,range(h)); s.LC=[]                                                              # LC[i][q][j]=(L0,L1,L2) at node i, equation q, j=(field,jet)
        for r in R: A=[[[un(e) for e in c] for c in B] for B in r]; s.LC.append([[(lambda a0,a1,a2: (a0,((4*a1-3*a0-a2)/2).mid(),((a2-2*a1+a0)/2).mid()))(*[A[m][j][q] for m in R3]) for j in range(30)] for q in range(10)])
        f=lambda M: np.array([[float(z) for z in r] for r in M.tolist()]); BE=sl.block_diag(*[f(s.E[p]) for p in s.par]); BP=sl.block_diag(*[f(s.Pi[p]) for p in s.par]); s.L=[]
        for t in R3:
            C=np.zeros((10*h,10*h))
            for j,k in enumerate(FN):
                D1,D2=(g.do,g.de@g.do) if k in ODD else (g.de,g.do@g.de)
                for o,M in enumerate((np.eye(h),D1,D2)):
                    for q in range(10): C[q*h:(q+1)*h,j*h:(j+1)*h]+=np.array([float(s.LC[i][q][3*j+o][t]) for i in range(h)])[:,None]*M
            s.L.append(BP@C@BE)
    def pmap(s,f,it):
        global _S; _S=s
        if NPROC==1: return [f(i) for i in it]
        with mp_.get_context('fork').Pool(NPROC) as P: return P.map(f,it,chunksize=max(1,s.g.h//(4*NPROC)))
    def put(s,k,m,v):
        g=s.g; o=k in ODD; v=mid(v); vx=g.dx(v,o); s.u[k][m:]=[v]; s.ux[k][m:]=[vx]; s.uxx[k][m:]=[g.dx(vx,not o)]
    def res1(s,m,i,con):
        g=s.g; M=m+1; ctx.cap=M; J={k:tuple(arb_series([z[j][i] for j in range(M)],M) for z in (s.u[k],s.ux[k],s.uxx[k])) for k in FN}; return [e[m].mid() if e.length()>m else arb(0) for e in node(J,g.S[i],g.X[i],[z[i] for z in s.Q],s.l,s.cl,M,con)]
    def residual(s,m,con=False):
        """coefficient of r^m of the equations at all nodes"""
        global _A; _A=(m,con); return [[un(a) for a in r] for r in s.pmap(_res,range(s.g.h))]
    def mat(s,m): L=s.L[0]+m*s.L[1]+m*m*s.L[2]; rs=1/np.abs(L).max(1); A=L*rs[:,None]; cs=1/np.abs(A).max(0); return A*cs,[arb(float(z)) for z in rs],[arb(float(z)) for z in cs],rs*1.0,cs*1.0
    def setu(s,m,y,cs):
        for j,k in enumerate(FN): o=slice(s.off[j],s.off[j+1]); v=s.E[s.par[j]]*arb_mat(s.n[s.par[j]],1,[(a*b).mid() for a,b in zip(y[o],cs[o])]); s.put(k,m,[v[i,0].mid() for i in range(s.g.h)])
    def proj(s,m,R,rs):
        h=s.g.h; out=[]
        for q,k in enumerate(FN): v=s.Pi[s.par[q]]*arb_mat(h,1,[(R[i][q]-s.sig*s.u[k][m][i]).mid() for i in range(h)]); out+=[v[i,0].mid() for i in range(s.n[s.par[q]])]
        return [(a*b).mid() for a,b in zip(out,rs)]
    def constraints(s,R): return [max(abs(float(r[q])) for r in R) for q in (10,11)]
    def order1(s):
        """(L(1)-sigma)u=0 by chord iteration on the bordered system; a mode of order exactly 1 exists iff sigma=0.  Normalisation: the mean of d ln(det gamma)/dr at r=0 is 1"""
        g=s.g; h=g.h; A,rsa,csa,rs,cs=s.mat(1); n=len(rs); lu=sl.lu_factor(A); v=np.random.default_rng(1).normal(size=n)
        for _ in range(8): v=sl.lu_solve(lu,v); v/=np.linalg.norm(v)
        B=np.zeros((n+1,n+1)); B[:n,:n]=A; B[:n,n]=-rs*cs*v; B[n,:n]=v; lb=sl.lu_factor(B); y=[arb(float(z)) for z in v]; va=[arb(float(z)) for z in v]; prev=None
        for it in range(80):
            s.setu(1,y,csa); r=s.proj(1,s.residual(1),rsa)+[(sum((a*b for a,b in zip(va,y)),arb(0))-1).mid()]; mx=max(abs(z) for z in r).mid(); f=float(mx)
            if f<1e-60 or (prev is not None and f>0.5*prev and it>3): break
            prev=f; d=-sl.lu_solve(lb,np.array([float(z/mx) for z in r])); y=[(a+arb(float(b))*mx).mid() for a,b in zip(y,d[:n])]; s.sig=(s.sig+arb(float(d[n]))*mx).mid()
        ld=[]
        for i in range(h): S=g.S[i]; d,e,p,d1,e1,p1=[s.u[k][o][i] for o in (0,1) for k in ('d','e','f')]; ld.append(float((d1*p+d*p1-2*S*e*e1)/(d*p-S*e*e)))
        c=arb(float(1/(leg.leggauss(g.N)[1][h:]@np.array(ld)))); [s.put(k,1,[z*c for z in s.u[k][1]]) for k in FN]; print('  order 1: eigenvalue sigma %.1e (residual %.1e, %d steps), constraints %.1e %.1e; growth of ln det(gamma) between %.3f and %.3f'%(float(s.sig),f,it,*s.constraints(s.residual(1,True)),min(ld)*float(c),max(ld)*float(c)),flush=True)
        # ingoing coordinates phi^A=psi^A+f^A(r), f^t=1/r+beta ln r, f^1=ln r: the terms r^-2 and r^-1 of g_rr vanish iff a0-S b0+e^{2nu0}=0 and beta does not depend on x
        u=s.u; S=g.S; N=[(2*z).exp() for z in u['nu'][0]]; a0=[(u['a'][0][i]-S[i]*u['b'][0][i]) for i in range(h)]; bh=[(u['a'][1][i]-2*S[i]*u['b'][1][i]+S[i]*u['d'][1][i]+2*N[i]*u['nu'][1][i])/(2*a0[i]) for i in range(h)]
        print('  regularity at r=0: order r^-2 %.1e; constant of order r^-1: %.8f, spread over x %.1e'%(max(abs(float(a0[i]+N[i])) for i in range(h)),float(bh[h//2]),float(max(bh)-min(bh))),flush=True)
    def order(s,m,check=True):
        """order m: the nonlinear terms are evaluated once (with u_m=0), then chord iteration with the linear operator in high precision; check: recompute the residual with u_m and the constraints"""
        h=s.g.h; A,rsa,csa,rs,cs=s.mat(m); n=len(rs); lu=sl.lu_factor(A,overwrite_a=True,check_finite=False); y=[arb(0)]*n
        for k in FN: s.put(k,m,[arb(0)]*h)
        R0=s.residual(m); Lm=[[[(c[0]+m*c[1]+m*m*c[2]).mid() for c in row] for row in N] for N in s.LC]; R=R0; prev=None; f0=None
        for it in range(60):
            r=s.proj(m,R,rsa); mx=max(abs(z) for z in r).mid(); f=float(mx); f0=f0 or f
            if f==0 or f<f0*TOL or (prev is not None and it>2 and not f<0.7*prev): break
            prev=f; d=-sl.lu_solve(lu,np.array([float(z/mx) for z in r]),check_finite=False); y=[(a+arb(float(b))*mx).mid() for a,b in zip(y,d)]; s.setu(m,y,csa); V=[v for k in FN for v in (s.u[k][m],s.ux[k][m],s.uxx[k][m])]
            R=[[(R0[i][q]+sum((a*b for a,b in zip(Lm[i][q],w)),arb(0))).mid() for q in range(10)] for i,w in enumerate(zip(*V))]
        if check: R=s.residual(m,True); return f/f0,it,max(abs(float(z)) for z in s.proj(m,R,rsa)),*s.constraints(R)
    def data(s): st=lambda v: [z.str(DIG,radius=False) for z in v]; return dict(N=s.g.N,Np=s.Np,lam=s.lam,l=s.l.str(DIG,radius=False),Xi=st(s.g.Xi),c=[float(z) for z in s.g.c],q=st(s.q),u={k:[st(v) for v in s.u[k]] for k in FN})
def load(name): f,_,n=name.rpartition(':'); return json.load(open(f or os.path.join(HERE,'numN_start.json')))[n]
def run(name,N,Np,M,fn):
    t0=time.time(); st=load(name); g=Grid(N,st['c']); s=Series(g,horizon(g,st),Np); s.order1(); print('  setup %.0fs'%(time.time()-t0),flush=True)
    for m in range(2,M+1):
        p=m<4 or m%10==0 or m==M; c=s.order(m,p); q=max(abs(float(z)) for k in FN for z in s.u[k][m])
        if p: print('  order %d: relative residual %.1e (%d steps; recomputed %.1e), constraints %.1e %.1e, largest coefficient %.3e, its m-th root %.3f, %.0fs'%(m,*c,q,q**(1/m),time.time()-t0),flush=True)
        if p and m>4: pickle.dump(s.data(),open(fn,'wb'))
if __name__=='__main__':
    ctx.prec=int(os.environ.get('PREC','420'))
    if len(sys.argv)!=6: sys.exit(__doc__)
    run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
