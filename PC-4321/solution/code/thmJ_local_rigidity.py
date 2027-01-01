#!/usr/bin/env python3
"""Near-horizon geometries close to BTZxS2 (Theorem J).  Commands (default: all):
  lin    exact (sympy): linearisation of (D4)-(D6) and of the two ring conditions at BTZxS2, transversality at Lambda=0
  lam0   exact (sympy, python-flint): Lambda=0 solutions near AdS3xS2: Phi=0 (every lambda) and the rational family for |lambda|=1
  coef   prints the coefficients of the polynomials g, n, p of Lemma J3
  num    numerical: dimension of the kernel of the linearisation as a function of H, compared with (J1)-(J3)
  order0 numerical: the same test with the linearised 5D equations of part C (deform_lin.py) at order n=0
  nonlin numerical: nonlinear system near BTZxS2: size of the obstruction, minimisation from random points
  excl   exact (python-flint) and numerical: the excluded values |lambda|=(J-4)/2, J=j(j+1), j>=3 (remark at the end of J.4)
Normal form: d_1=k, C^2=1, x in [-1,1], Gamma=e^U, P=|k|^2=e^Pi, Q=(1-x^2)theta.  sigma = sign of c."""
import sympy as sp, sys, time
R=sp.Rational; x,e=sp.symbols('x epsilon'); t0=time.time(); OK=[]
def rep(txt,ok): OK.append(bool(ok)); print('  %-6s%s   [%.0fs]'%('ok' if ok else 'FAIL',txt,time.time()-t0),flush=True)
def rhs(Ga,P,Ph,Q,c,be,l,mu):
    D=lambda f: sp.diff(f,x); ct=c+mu*Ph**2; bt=be+4*c*Ph+R(4,3)*mu*Ph**3; X=R(4,3)*(Q*D(Ph)**2/P+ct**2/(Ga*P))
    return (-2+2*l*Ga+P/Ga+R(8,3)*Ph**2/Ga+X, bt**2/(Ga*P**2)+2*l*Ga-P/Ga-4*Q*D(Ph)**2/P-R(4,3)*Ph**2/Ga+X, -ct*bt/(Ga*P**2)-Ph/Ga-2*mu*Ph*ct/(Ga*P)), bt
def lin():
    mu,c0,l0,ch,bh,lh=sp.symbols('mu c0 l0 chat betahat lhat'); u,p,f,q=[sp.Function(n)(x) for n in ('u','pi','phi','q')]; D=lambda z: sp.diff(z,x)
    bse={l0:(1-R(4,3)*c0**2)/2}; th0=1-3*l0; Q0=th0*(1-x**2)                       # Gamma0=P0=1, 2l-1+(4/3)c0^2=0
    (RU,RP,RF),bt=rhs(sp.exp(e*u),sp.exp(e*p),e*f,Q0+e*q,c0+e*ch,e*bh,l0+e*lh,mu); d1=lambda z: sp.expand(sp.diff(z,e).subs(e,0).doit())
    z0=[sp.simplify(z.subs(e,0).doit().subs(bse)) for z in (RU,RP,RF)]; rep('BTZxS2 is a solution',z0==[0,0,0])
    b=c0**2; K=R(8,3)*c0*ch+2*lh; nu=4*b+1+2*mu*c0
    rep('delta R_U = 2 l u + (pi-u) - (4/3) b (u+pi) + K',sp.simplify((d1(RU)-(2*l0*u+(p-u)-R(4,3)*b*(u+p)+K)).subs(bse))==0)
    rep('delta R_Pi= 2 l u - (pi-u) - (4/3) b (u+pi) + K',sp.simplify((d1(RP)-(2*l0*u-(p-u)-R(4,3)*b*(u+p)+K)).subs(bse))==0)
    rep('delta R_Phi= -nu phi - c0 betahat, nu=4b+1+2 mu c0',sp.simplify(d1(RF)+nu*f+c0*bh)==0)
    w=sp.Function('w')(x); rep('w=u-pi: delta(R_U-R_Pi)=-2w;  delta R_U = -2 theta0 u - 2 l w + K',sp.simplify(d1(RU)-d1(RP)+2*(u-p))==0 and sp.simplify((d1(RU).subs(p,u-w)-(-2*th0*u-2*l0*w+K)).doit().subs(bse))==0)
    rep('linearised ring condition: delta(bt/(Gamma P^2)) = betahat+4 c0 phi',sp.simplify(d1(bt/(sp.exp(e*u)*sp.exp(2*e*p)))-(bh+4*c0*f))==0)
    bb,s=sp.symbols('b sigma'); sb=sp.sqrt(bb); th=2*bb-R(1,2); rep('theta0=2b-1/2, l=1/2-2b/3, dtheta0/dl=-3',sp.simplify((1-3*(R(1,2)-2*bb/3))-th)==0)
    J=sp.symbols('J'); L=sp.symbols('Lam')                                                          # L=lambda*sigma, mu*sigma=2L/sqrt3
    nub=4*bb+1+2*(2*L/sp.sqrt(3))*sb; m=sp.diff(nub-J*th,bb)*(-R(3,2)); at=lambda z: sp.simplify(z.subs(bb,R(3,4)))
    rep('Lambda=0 (b=3/4): nu=4+2 lambda sigma;  d(nu-J theta0)/dl=2(J-1) if nu=J',sp.simplify(at(nub)-(4+2*L))==0 and sp.simplify(at(m).subs(L,(J-4)/2)-2*(J-1))==0)
    rep('1+2 mu c0 vanishes at Lambda=0 iff lambda sigma=-1/2',sp.solve(at(1+2*(2*L/sp.sqrt(3))*sb),L)==[-R(1,2)])
    al=sp.symbols('alpha')
    rep('w=P_j, theta0=2/J: u=P_j/3 solves theta0(((1-x^2)u\')\'+2u)=-2 l w (j>=2; for j=1 l=0)',sp.simplify((th0*(2-J)/3+2*l0).subs(l0,(1-2/J)/3))==0)
    # period condition for u=P_j: delta Q''=6 l u, delta Q(+-1)=0 => delta theta(+-1)=0 for j>=2; j=1: delta theta=-l x
    for j in range(0,8):
        P=sp.legendre(j,x); c1,c2=sp.symbols('c1 c2'); q_=sp.integrate(sp.integrate(6*P,x),x)+c1*x+c2; s_=sp.solve([q_.subs(x,1),q_.subs(x,-1)],[c1,c2]); dth=sp.cancel(q_.subs(s_)/(1-x**2))
        if j>=2: OKj=dth.subs(x,1)==0 and dth.subs(x,-1)==0
        elif j==1: OKj=sp.simplify(dth+x)==0
        else: OKj=sp.simplify(dth+3)==0
        OK.append(OKj)
    rep('delta theta(+-1)=0 for u=P_j, 2<=j<=7; delta theta=-l x for u=x; -3l for u=1',all(OK[-8:]))
    rep('u=pi=alpha x violates the condition of equal periods: jump 2 alpha (3+2l/theta0)',sp.simplify((3*al*x+2*l0*al*x/th0).subs(x,1)-(3*al*x+2*l0*al*x/th0).subs(x,-1)-2*al*(3+2*l0/th0))==0)
def lam0():
    mu,E=sp.symbols('mu E',positive=True); C=lambda k:(E**k+E**-k)/2; S=lambda k:(E**k-E**-k)/2; F1=C(3)-x*S(3); F2=C(1)+x*S(1); Q=1-x**2; D=lambda z: sp.diff(z,x)
    Ga,P=F1*F2,F2/F1; (a,b_,c_),_=rhs(Ga,P,sp.Integer(0),Q,sp.sqrt(3)/2,0,0,mu)
    rep('Phi=beta=0, Lambda=0, every lambda: Gamma=F1 F2, P=F2/F1, c=sqrt3/2 solve (D4)-(D6)',all(sp.simplify(z)==0 for z in (D(Q*D(Ga)/Ga)-a,D(Q*D(P)/P)-b_,c_)))
    k2=sp.cancel(Ga**2*P); rep('equal periods: Gamma^2 P takes the same value at x=+-1',sp.simplify(k2.subs(x,1)-k2.subs(x,-1))==0)
    la,q=[sp.cancel(S(k)/C(k)) for k in (3,1)]; H=lambda z:1-q*z; F=lambda z:1+la*z; fl=lambda z: z.subs(x,-x)
    rep('extremal dipole ring (arXiv:1104.2260, section 4.2; F=1+la x, H=1-q x, la=tanh 3eps, q=tanh eps): Gamma(-x)/(F H), P(-x)F/H constant, F(1)H(1)^3=F(-1)H(-1)^3',
        all(sp.simplify(sp.diff(z,x))==0 for z in (fl(Ga)/(F(x)*H(x)),fl(P)*F(x)/H(x))) and sp.simplify(F(1)*H(1)**3-F(-1)*H(-1)**3)==0)
    rational()
def taylor(q,f0,C,B,M=5):
    """Taylor coefficients in y=1-x of Gamma, P, f (Phi=(sqrt3/2)f, c=(sqrt3/2)C, beta=B, mu^2=4/3, Lambda=0) for the solution that is regular at y=0 with Gamma=1, P=q, f=f0 there; also those of Gamma f and Gamma^2 P"""
    G,P,F=[sp.Integer(1)],[q],[f0]
    mul=lambda a,b,m: [sum((a[i] if i<len(a) else 0)*(b[k-i] if k-i<len(b) else 0) for i in range(k+1)) for k in range(m)]; can=lambda z: sp.cancel(sp.together(z))
    def inv(a,m):
        r=[1/a[0]]
        for k in range(1,m): r.append(can(-sum((a[i] if i<len(a) else 0)*r[k-i] for i in range(1,k+1))/a[0]))
        return r
    for k in range(1,M):
        gi,pi=inv(G,k),inv(P,k); f2=mul(F,F,k); fp=[(i+1)*(F[i+1] if i+1<len(F) else 0) for i in range(k)]; ff=mul(fp,fp,k); Qf=[0]+[2*ff[i-1]-(ff[i-2] if i>1 else 0) for i in range(1,k)]
        ct=[f2[i]+(C if i==0 else 0) for i in range(k)]; f3=mul(f2,F,k); bt=[f3[i]+3*C*(F[i] if i<len(F) else 0)+(B if i==0 else 0) for i in range(k)]; gp=mul(gi,pi,k); QP=mul(Qf,pi,k); X=[a+b for a,b in zip(QP,mul(mul(ct,ct,k),gp,k))]
        PG=mul(P,gi,k); fg=mul(f2,gi,k); W=mul(gp,pi,k); b2=mul(mul(bt,bt,k),W,k); cb=mul(mul(ct,bt,k),W,k); fg1=mul(F,gi,k); fc=mul(mul(F,ct,k),gp,k)
        RU=[PG[i]+2*fg[i]+X[i]-(2 if i==0 else 0) for i in range(k)]; RP=[b2[i]-PG[i]-3*QP[i]-fg[i]+X[i] for i in range(k)]; RF=[-cb[i]-fg1[i]-2*fc[i] for i in range(k)]
        der=lambda r: mul([r[i]/sp.Integer(i+1) for i in range(k)],[R(1,2)**(i+1) for i in range(k)],k)
        G.append(can(mul(G,der(RU),k)[k-1]/k)); F.append(can(mul(P,der(RF),k)[k-1]/k)); P.append(can(mul(P,der(RP),k)[k-1]/k))
    return G,P,F,[can(z) for z in mul(F,G,5)],[can(z) for z in mul(mul(G,G,5),P,5)]
def coef():
    """the polynomials g, n, p of Lemma J3 in terms of q, f0, s=C+f0^2, t=beta+3 C f0+f0^3"""
    q,f0,s,t=sp.symbols('q f0 s t'); C=s-f0**2; G,P,F,N,Pn=taylor(q,f0,C,t-3*C*f0-f0**3)
    for nm,L in (('g',G[:3]),('n',N[:3]),('p',Pn)):
        for i,c in enumerate(L): print('  %s%d = %s'%(nm,i,sp.factor(c)))
def rational():
    """mu^2=4/3, Lambda=0: exact check of the rational solution of Lemma J3"""
    import flint
    q,f0,C,B,y=sp.symbols('q f0 C B y'); G,P,F,N,Pn=taylor(q,f0,C,B); can=lambda z: sp.cancel(sp.together(z))
    rep('Taylor coefficients at the pole: Gamma_3=Gamma_4=0, (Gamma f)_3=(Gamma f)_4=0',G[3]==0 and G[4]==0 and N[3]==0 and N[4]==0)
    ctx=flint.fmpq_mpoly_ctx.get(['q','f0','C','B','y'],'lex'); q_,_,C_,B_,y_=[ctx.gen(i) for i in range(5)]; one=ctx.from_dict({(0,)*5:flint.fmpq(1)})
    def conv(L,k): p=sp.Poly(sp.expand(sp.cancel(sum(c*y**i for i,c in enumerate(L))*q**k)),q,f0,C,B,y); return (ctx.from_dict({m:flint.fmpq(int(c.p),int(c.q)) for m,c in p.terms()}),k)      # (numerator, power of q in the denominator)
    dq=lambda L: max(int(sp.degree(sp.denom(sp.together(z)),q)) for z in L); g,n,p=conv(G[:3],dq(G[:3])),conv(N[:3],dq(N[:3])),conv(Pn,dq(Pn))
    def add(*L): K=max(k for _,k in L); return (sum((z*q_**(K-k) for z,k in L),0*one),K)
    def mu_(*L):
        z,k=one,0
        for a in L: z,k=(z*a[0],k+a[1]) if isinstance(a,tuple) else (z*a,k)
        return (z,k)
    ne=lambda a: (-a[0],a[1]); d=lambda a: (a[0].derivative(4),a[1]); Q=2*y_-y_**2; two=2*one
    W=add(mu_(d(n),g),ne(mu_(n,d(g)))); CT=add(mu_(C_,g,g),mu_(n,n)); BT=add(mu_(B_,g,g,g),mu_(3*C_,n,g,g),mu_(n,n,n))
    E1=add(mu_(p,g,g,d(mu_(Q,d(g)))),ne(mu_(p,g,Q,d(g),d(g))),mu_(two,g,g,g,p),ne(mu_(p,p)),ne(mu_(two,n,n,p)),ne(mu_(Q,W,W,g)),ne(mu_(CT,CT)))
    E2=add(mu_(g,g,g,d(mu_(Q,d(p))),p),ne(mu_(g,g,g,Q,d(p),d(p))),ne(mu_(two,g,g,p,p,d(mu_(Q,d(g))))),mu_(two,g,p,p,Q,d(g),d(g)),ne(mu_(BT,BT)),mu_(p,p,p),mu_(two,Q,W,W,g,p),mu_(n,n,p,p),ne(mu_(CT,CT,p)))
    E3=add(mu_(g,g,d(mu_(Q,W)),p),ne(mu_(g,g,Q,W,d(p))),mu_(CT,BT),mu_(n,p,p),mu_(two,n,CT,p))
    rep('mu^2=4/3, Lambda=0: Gamma=g, f=N/g, P=p/g^2 solve (D4)-(D6) identically in q,f0,C,B',E1[0]==0 and E2[0]==0 and E3[0]==0)
    # the numerators above are those of (D6),(D5),(D4): check with a random rational point and sympy
    v={q:R(7,5),f0:R(2,7),C:-R(3,4),B:R(1,6)}; gy,ny,py=[sum(c.subs(v)*y**i for i,c in enumerate(L)) for L in (G[:3],N[:3],Pn)]; m=2/sp.sqrt(3); s3=sp.sqrt(3)/2; sb=lambda z: z.subs(y,1-x)
    (a,b_,c_),_=rhs(sb(gy),sb(py/gy**2),s3*sb(ny/gy),1-x**2,s3*v[C],v[B],0,m); D=lambda z: sp.diff(z,x); QQ=1-x**2; Ga_,P_,Ph_=sb(gy),sb(py/gy**2),s3*sb(ny/gy)
    rep('direct check of (D4)-(D6) at a rational point',all(sp.simplify(z)==0 for z in (D(QQ*D(Ga_)/Ga_)-a,D(QQ*D(P_)/P_)-b_,D(QQ*D(Ph_)/P_)-c_)))
    # base points C=+-1 (AdS3xS2: q=1,f0=0,B=0) and first derivatives with respect to the data
    for s in (1,-1):
        bs={q:1,f0:0,C:s,B:0}; T=[[sp.expand(sum(sp.diff(c,v_).subs(bs)*y**i for i,c in enumerate(L))) for L in (G[:3],N[:3],Pn)] for v_ in (q,f0,C,B)]; base=[sum(c.subs(bs)*y**i for i,c in enumerate(L)) for L in (G[:3],N[:3],Pn)]
        # delta U=dg, delta Pi=dp-2dg (base 1), delta f=dN
        U=[sb(t[0]) for t in T]; PI=[sb(t[2]-2*t[0]) for t in T]; f=[sb(t[1]) for t in T]; ra=[sp.integrate((1 if i==3 else 0)+3*s*f[i],(x,-1,1)) for i in range(4)]; jump=lambda z: sp.expand(z.subs(x,1)-z.subs(x,-1)); rb=[jump(2*U[i]+PI[i]) for i in range(4)]
        nu=4+2*s; rep('c=%+d sqrt3/2: base AdS3xS2; differentials of the ring conditions w.r.t. (q,f0,C,beta): %s, %s = 2(1-3/nu)dbeta, 2(dq-3 sigma dC)'%(s,ra,rb),[sp.expand(z) for z in base]==[1,0,1] and ra==[0,0,0,2-R(6,nu)] and rb==[2,0,-6*s,0])
# ---------- numerical test: collocation of the nonlinear system (D4)-(D6), (R-a), (R-b) ----------
def exceptional(lam,sg,jmax=12):
    """H in (4/3,4) with (J1), (J2) or (J3) for the sign sg of c"""
    import math
    m=2*lam/math.sqrt(3); out=[]
    for j in range(1,jmax+1):
        J=j*(j+1)
        if j>=2: out.append((4*J/(4+J),'J1',j))
        A,B,C_=1+J/2,2*m*sg,4-2*J; d=B*B-4*A*C_
        for rt in {(-B+math.sqrt(d))/(2*A),(-B-math.sqrt(d))/(2*A)}:
            if rt>0: out.append((rt*rt,'J2',j))
    if 1+2*m*sg/2<1 and -2*m*sg>0: out.append((4*m*m,'J3',0))
    return sorted(z for z in out if 4/3+1e-9<z[0]<4-1e-9)
class Coll:
    """Legendre coefficients of U,Pi,Phi up to degree M, then c,beta,l; residuals at M+1 Gauss nodes and the two ring conditions"""
    def __init__(s,M,lam):
        import numpy as np; from numpy.polynomial import legendre as L
        s.np=np; s.M=M; s.mu=2*lam/np.sqrt(3); s.x,s.w=L.leggauss(M+1); I=np.eye(M+1); s.V=L.legvander(s.x,M); s.D=np.stack([L.legval(s.x,L.legder(I[k])) if k else 0*s.x for k in range(M+1)],1); s.D2=np.stack([L.legval(s.x,L.legder(I[k],2)) if k>1 else 0*s.x for k in range(M+1)],1)
        s.e1=np.ones(M+1); s.em=(-1.)**np.arange(M+1); s.xf,s.wf=L.leggauss(2*M+20); s.Vf=L.legvander(s.xf,M)
    def theta(s,g,x):          # g=-2+6 l Gamma on the fine grid -> theta=q/(1-x^2), q', theta(1), theta(-1), where q''=g, q(+-1)=0 (g projected on Legendre polynomials, integrated exactly)
        np=s.np; from numpy.polynomial import legendre as L
        n=s.M+15; c=(np.arange(n+1)+.5)[:,None]*((L.legvander(s.xf,n).T*s.wf)@g); q=L.legint(c,2); a,b=L.legval(1.,q),L.legval(-1.,q); q=q.astype(complex) if np.iscomplexobj(q) else q; q[0]-=(a+b)/2; q[1]-=(a-b)/2
        dq=L.legder(q); return (L.legval(x,q)/(1-x*x)).T,L.legval(x,dq).T,-L.legval(1.,dq)/2,L.legval(-1.,dq)/2
    def res(s,z):              # z: one column per point
        np=s.np; one=z.ndim==1; z=z.reshape(len(z),-1); x=s.x[:,None]; M=s.M; u,p,f=z[:M+1],z[M+1:2*M+2],z[2*M+2:3*M+3]; c,be,l=z[3*M+3:]; U,Pi,F=s.V@u,s.V@p,s.V@f; dU,dP,dF=s.D@u,s.D@p,s.D@f; G,P=np.exp(U),np.exp(Pi)
        th,dQ,tp,tm=s.theta(-2+6*l*np.exp(s.Vf@u),s.x); Q=(1-x**2)*th; ct=c+s.mu*F**2; bt=be+4*c*F+4/3*s.mu*F**3; X=4/3*(Q*dF**2/P+ct**2/(G*P))
        rU=dQ*dU+Q*(s.D2@u)-(-2+2*l*G+P/G+8/3*F**2/G+X); rP=dQ*dP+Q*(s.D2@p)-(bt**2/(G*P**2)+2*l*G-P/G-4*Q*dF**2/P-4/3*F**2/G+X); rF=(dQ*dF+Q*(s.D2@f)-Q*dF*dP)/P-(-ct*bt/(G*P**2)-F/G-2*s.mu*F*ct/(G*P))
        ra=s.w@(bt/(G*P**2)); rb=2*(s.e1-s.em)@u+(s.e1-s.em)@p-2*np.log(tp/tm); r=np.concatenate([rU,rP,rF,ra[None],rb[None]]); return r[:,0] if one else r
    def jac(s,z):
        np=s.np; h=1e-30; return s.res(z[:,None]+1j*h*np.eye(len(z))).imag/h
    def base(s,H,sg):          # Gamma=P=1
        np=s.np; z=np.zeros(3*s.M+6); b=1/H; z[-3]=sg*np.sqrt(b); z[-1]=.5-2*b/3; return z
def num():
    """dimension of the kernel of the linearisation at BTZxS2 as a function of H, compared with (J1)-(J3)"""
    import numpy as np; g=.6180339887498949
    for lam in (0.,1.,.5,1.5):
        for sg in (1,-1):
            C=Coll(14,lam); sv=lambda H: np.linalg.svd(C.jac(C.base(H,sg)),compute_uv=False); s3=lambda H: sv(H)[-2]          # (3M+5)x(3M+6): kernel dimension = 1 + number of zero singular values
            Hs=np.linspace(4/3+.004,3.49,460); al=[sv(H)[-2:] for H in Hs]; mx=max(a[1] for a in al); pr=[a[0] for a in al]; found=[]
            for i in range(1,len(Hs)-1):
                if pr[i]<pr[i-1] and pr[i]<=pr[i+1]:
                    a,b=Hs[i-1],Hs[i+1]                                       # golden section (the singular value is V-shaped)
                    for _ in range(50):
                        c,d=b-g*(b-a),a+g*(b-a); a,b=(a,d) if s3(c)<s3(d) else (c,b)
                    h=(a+b)/2
                    if s3(h)<1e-7: found+=[h]*(int(sum(sv(h)<1e-7))-1)
            ex=[z[0] for z in exceptional(lam,sg) if 4/3+.004<z[0]<3.49]; ok=mx<1e-10 and len(found)==len(ex) and all(abs(a-b)<1e-6 for a,b in zip(found,ex))
            rep('lambda=%g, c%s0: kernel dimension 2 for H<3.49, plus 1 for each of H=%s'%(lam,'>' if sg>0 else '<',', '.join('%.6f'%z for z in found)),ok)
def order0():
    """independent test: the linearised 5D field equations of part C (deform_lin.py) at order n=0, i.e. for perturbations of the near-horizon data.  The kernel for given l contains
    diffeomorphisms of S1xS2 and gauge transformations: dimension 4 for l>=2, 3 for l=1, 2 for l=0 (rescaling of z, constant A_z; Lambda and the flux through S2 are fixed).
    It must be larger exactly at (J1), (J2) with j=l and, for l=0, at (J3)"""
    import numpy as np, pickle, os, subprocess; here=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(here,'deform_rows.pkl')
    if not os.path.exists(P): subprocess.check_call([sys.executable,os.path.join(here,'deform_lin.py')],stdout=subprocess.DEVNULL)
    n,L,h,F0,E,B,k2,lc,mu=sp.symbols('n L h F0 E B k2 Lambda mu'); rows=pickle.load(open(P,'rb'))['rows']; bg={n:0,F0:0,E:0,B:1,k2:2-h**2/2,lc:-(h**2-R(4,3))/2}; g=.6180339887498949
    for l in range(0,6):
        keep=[0,1,4,7,10,11] if l==0 else [i for i in range(14) if l>1 or i not in (8,9)]
        M=sp.Matrix([r for r in ([sp.sympify(row[i]).subs(bg).subs(L,l*(l+1)) for i in keep] for _,key,row in rows if l or not key[1]) if any(z!=0 for z in r)]); f=sp.lambdify((h,mu),M,'numpy'); gen=2 if l==0 else 3 if l==1 else 4
        for lam in (0.,1.,.5,1.5,.8):
            for sg in (1,-1):                                                   # sg = sign of c in part D; h/B=-sg sqrt(H)
                sv=lambda H: np.append(np.linalg.svd(np.array(f(-sg*np.sqrt(H),2*lam/np.sqrt(3)),float),compute_uv=False),np.zeros(len(keep)))[:len(keep)]
                Hs=np.linspace(4/3+.004,3.9,400); pr=[sv(H)[-gen-1] for H in Hs]; mx=max(sv(H)[-gen] for H in Hs[::20]); found=[]
                for i in range(1,len(Hs)-1):
                    if pr[i]<pr[i-1] and pr[i]<=pr[i+1]:
                        a,b=Hs[i-1],Hs[i+1]
                        for _ in range(45):
                            c,d=b-g*(b-a),a+g*(b-a); a,b=(a,d) if sv(c)[-gen-1]<sv(d)[-gen-1] else (c,b)
                        if sv((a+b)/2)[-gen-1]<1e-7: found+=[(a+b)/2]*(int(sum(sv((a+b)/2)<1e-7))-gen)
                ex=[z[0] for z in exceptional(lam,sg) if z[2]==l and 4/3+.004<z[0]<3.9]; ok=mx<1e-10 and len(ex)==len(found) and all(abs(a-b)<1e-6 for a,b in zip(ex,found)); OK.append(ok)
                if not ok or found: print('  %-6sl=%d lambda=%g sigma=%+d: kernel dimension %d, larger at H=%s'%('ok' if ok else 'FAIL',l,lam,sg,gen,', '.join('%.6f'%z for z in found)),'' if ok else 'expected %s; %.1e'%(ex,mx),flush=True)
def nonlin():
    """nonlinear system with fixed scale (mean of U = 0) and fixed l"""
    import numpy as np; from scipy.optimize import least_squares; rng=np.random.default_rng(1)
    def solve(C,z,free): f=lambda y: C.res(np.where(free,np.put_along_axis(v:=z.copy(),np.flatnonzero(free),y,0) or v,z)); jf=lambda y: C.jac(np.where(free,np.put_along_axis(v:=z.copy(),np.flatnonzero(free),y,0) or v,z))[:,free]; r=least_squares(f,z[free],jf,method='lm',xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=400); z=z.copy(); z[free]=r.x; return z,np.sqrt(2*r.cost)
    print('  (a) smallest residual if one coefficient is kept fixed, divided by l*s (it must stay away from 0 for l,s -> 0)')
    for lam,sg,j in ((0.,1,0),(1.,1,2),(1.,-1,1),(.3,1,0)):
        C=Coll(10,lam); M=C.M; idx=[('w_1',None)]+([('Phi_%d'%j,2*M+2+j)] if j else [])
        for nm,k in idx:
            tab=[]
            for l0 in (1e-4,1e-3,1e-2):
                for s in (.02,.05,.1):
                    H=1/(.75*(1-2*l0)); z=C.base(H,sg); free=np.ones(len(z),bool); free[[0,3*M+5]]=False
                    if k is None: z[1]=s/3; z[M+2]=-2*s/3; free[M+2]=False          # Pi_1 kept fixed
                    else: z[k]=s; free[k]=False
                    z,r=solve(C,z,free); tab.append(r/(l0*s))
            print('     lambda=%g, c%s0, %-6s: '%(lam,'>' if sg>0 else '<',nm)+' '.join('%.3f'%t for t in tab),flush=True); OK.append(min(tab)>.2*max(tab)>0)
    print('  (b) minimisation from random points at distance about 0.05')
    for lam,sg in ((0.,1),(1.,1),(1.,-1),(.3,1)):
        for l0 in (.01,.05,.1):
            C=Coll(10,lam); M=C.M; H=1/(.75*(1-2*l0)); cnt=[0,0,0]
            for t in range(12):
                z=C.base(H,sg); free=np.ones(len(z),bool); free[[0,3*M+5]]=False; z[:-3]+=np.concatenate([.05*rng.standard_normal(M+1)/(1+np.arange(M+1))**2 for _ in range(3)]); z[0]=0; z[-3:-1]+=.05*rng.standard_normal(2)
                z,r=solve(C,z,free); dev=np.abs(z-C.base(H,sg)).max(); cnt[0 if r<1e-9 and dev<1e-6 else 1 if r<1e-9 else 2]+=1
            rep('lambda=%g, c%s0, |Lambda|Gamma=%g (H=%.4f): BTZxS2 %d, other solution %d, no solution (local minimum) %d'%(lam,'>' if sg>0 else '<',l0,H,*cnt),cnt[1]==0 and cnt[0]>=6)
def third(j,sg,S1,S2,L,N=3):
    """exact perturbation theory at AdS3xS2 for lambda sg=(J-4)/2, l=eps^2 L, U-Pi=eps S1 x+..., Phi=(sqrt3/2) eps S2 P_j+..., c=sg sqrt3/2+..., polynomials in x over Q, linear equations solved in the Legendre basis,
    gauge: the coefficients of P_0 in U, of P_1 in U-Pi and of P_j in Phi have no corrections.  Returns the obstructions of order eps^3, i.e. the coefficients of P_1, P_1, P_j in (QU')'-R_U, (QPi')'-R_Pi, ((Q Phi'/P)'-R_Phi)*2/sqrt3;
    asserts that both ring conditions and all other components can be solved and that the obstructions of order eps, eps^2 vanish"""
    from flint import fmpq, fmpq_poly as Pq
    J=j*(j+1); lam=fmpq(sg*(J-4),2); X1=Pq([0,1]); Z=Pq([]); Le=[Pq([1]),X1]
    for k in range(1,3*j+12): Le.append((X1*Le[k]*(2*k+1)-Le[k-1]*k)*fmpq(1,k+1))
    def leg(p):
        out={}
        while p.degree()>=0: k=p.degree(); c=p[k]/Le[k][k]; out[k]=c; p=p-Le[k]*c
        return out
    def mul(*A):
        r=A[0]
        for b in A[1:]: r=[sum((r[i]*b[n-i] for i in range(n+1)),Z) for n in range(N+1)]
        return r
    add=lambda *A: [sum((a[n] for a in A),Z) for n in range(N+1)]; sc=lambda k,a: [z*k for z in a]; con=lambda k: [Pq([k])]+[Z]*N; d=lambda a: [z.derivative() for z in a]
    def ser(a,co):
        r=con(co[0]); t=con(1)
        for n in range(1,N+1): t=mul(t,a); r=add(r,sc(co[n],t))
        return r
    ex=lambda a: ser(a,[fmpq(1,k) for k in (1,1,2,6)]); ln=lambda a: ser(add(a,con(-1)),[fmpq(0)]+[fmpq((-1)**(n+1),n) for n in (1,2,3)])
    U,P,f,B=[con(0) for _ in range(4)]; C=con(sg); Q=[1-X1*X1]+[Z]*N; l=[Z,Z,Pq([L]),Z]
    def residual(n):
        G,iG,iP,Pi=ex(U),ex(sc(-1,U)),ex(sc(-1,P)),ex(P); f2=mul(f,f); ct=add(C,sc(lam,f2)); bt=add(B,sc(3,mul(C,f)),sc(lam,mul(f2,f))); df=d(f); W=mul(iG,iP,iP); X=add(mul(Q,df,df,iP),mul(ct,ct,iG,iP)); lG=mul(l,G)
        RU=add(con(-2),sc(2,lG),mul(Pi,iG),sc(2,mul(f2,iG)),X); RP=add(mul(bt,bt,W),sc(2,lG),sc(-1,mul(Pi,iG)),sc(-3,mul(Q,df,df,iP)),sc(-1,mul(f2,iG)),X); RF=add(sc(-1,mul(ct,bt,W)),sc(-1,mul(f,iG)),sc(-2*lam,mul(f,ct,iG,iP)))
        e=[add(d(mul(Q,d(U))),sc(-1,RU)),add(d(mul(Q,d(P))),sc(-1,RP)),add(d(mul(Q,df,iP)),sc(-1,RF))]; ig=mul(bt,W)[n].integral(); dQ=d(Q); tp,tm=ln([Pq([-q(1)/2]) for q in dQ]),ln([Pq([q(-1)/2]) for q in dQ]); v=lambda t: 2*U[n](t)+P[n](t)
        return [leg(z[n]) for z in e],ig(1)-ig(-1),v(1)-v(-1)-2*(tp[n]-tm[n])[0]
    for n in range(1,N+1):
        q=(mul(l,ex(U))[n]*6).integral().integral(); a,b=q(1),q(-1); Q[n]=q-(a+b)/2-X1*((a-b)/2)
        if n==1: U[1]=X1*S1*fmpq(1,3); P[1]=-X1*S1*fmpq(2,3); f[1]=Le[j]*S2
        (rU,rP,rf),_,_=residual(n); ob=(rU.pop(1,fmpq(0)),rP.pop(1,fmpq(0)),rf.pop(j,fmpq(0)))
        if n==N: return ob
        assert ob==(0,0,0); r0,s0=rU.pop(0,fmpq(0)),rP.pop(0,fmpq(0)); C[n]+=Pq([sg*r0/2]); P[n]+=Pq([(r0-s0)/2])
        for g,r,e0 in ((U,rU,2),(P,rP,2),(f,rf,J)):
            for k,c in r.items(): g[n]-=Le[k]*(c/fmpq(e0-k*(k+1)))
        b=-residual(n)[1]/(2-fmpq(6,J)); B[n]+=Pq([b]); f[n]-=Pq([sg*b/J]); a=residual(n)[2]/6; U[n]-=X1*a; P[n]-=X1*a
        z=residual(n); assert not any(z[0]) and z[1]==0 and z[2]==0
def excl(jmax=40):
    import numpy as np; from flint import fmpq
    c,b,l,m=sp.symbols('c beta l mu'); U,Pi,F,Q=[sp.Function(n)(x) for n in ('U','Pi','F','Q')]; D=lambda z: sp.diff(z,x); G,P=sp.exp(U),sp.exp(Pi); (RU,RP,RF),bt=rhs(G,P,F,Q,c,b,l,m); ct=c+m*F**2
    CC=Q*(D(U)**2+D(U)*D(Pi)+D(Pi)**2)-D(Q)*(2*D(U)+D(Pi))+4*Q*D(F)**2/P+bt**2/(G*P**2)+4*ct**2/(G*P)+4*F**2/G+P/G+6*l*G-4
    z=D(Q*CC)-((2*Q*D(U)+Q*D(Pi)-2*D(Q))*(D(Q*D(U))-RU)+(Q*D(U)+2*Q*D(Pi)-D(Q))*(D(Q*D(Pi))-RP)+8*Q*D(F)*(D(Q*D(F)/P)-RF)); rep("identity (J13) for all functions U, Pi, Phi, Q with Q''=-2+6 l Gamma",sp.simplify(sp.expand(z.subs(sp.diff(Q,x,2),-2+6*l*G)))==0)
    good=[]; ej={}
    for j in range(3,jmax+1):
        J=j*(j+1); al,dj=fmpq(2*(J-2)*(J-6),(2*j+1)*(4*J-3)),fmpq(2*(J-2)*(J-6),9*(4*J-3))
        for sg in (1,-1):
            ej[j]=third(j,sg,fmpq(0),fmpq(1),fmpq(0))[2]
            for pt in ((1,0,0),(0,1,0),(1,1,0),(1,-1,0),(1,0,1),(0,1,1)):         # these points determine all coefficients of S1^2, S1 S2, S2^2, L (order eps^2) and S1^3, S1^2 S2, S1 S2^2, S2^3, S1 L, S2 L (order eps^3)
                s1,s2,L=map(fmpq,pt); o=third(j,sg,s1,s2,L); good.append(o==(-s1*(al*s2**2-2*L),2*s1*(al*s2**2-2*L),-s2*(dj*s1**2-ej[j]*s2**2-2*(J-1)*L)) and ej[j]>0)
    rep('orders eps, eps^2: no condition; order eps^3: S1(alpha S2^2-2 l/eps^2)=0 (twice), S2(d S1^2-e S2^2-2(J-1) l/eps^2)=0, alpha, d as in J.4, e>0, for 3<=j<=%d and both signs of c; e=%s for j=3,4,5'%(jmax,', '.join(str(ej[j]) for j in (3,4,5))),all(good))
    fl=lambda q: float(int(q.p))/float(int(q.q))
    print('  numerical continuation of the branch (collocation of the full nonlinear equations): |s1|/sqrt(l), prediction from the exact coefficients')
    for j in (3,4,5):
        J=j*(j+1); al,dj=2*(J-2)*(J-6)/((2*j+1)*(4*J-3)),2*(J-2)*(J-6)/(9*(4*J-3)); S2=np.sqrt(2/al); S1=np.sqrt((2*(J-1)+2*fl(ej[j])/al)/dj); Co=Coll(6*j-2,(J-4)/2); M=Co.M; out=[]
        for l0 in (4e-6,1e-6,2.5e-7):
            z=np.zeros(3*M+6); r=np.sqrt(l0); z[1]=S1*r/3; z[M+2]=-2*S1*r/3; z[2*M+2+j]=np.sqrt(3)/2*S2*r; z[-3]=np.sqrt(3)/2; z[-1]=l0; fr=np.ones(len(z),bool); fr[[0,3*M+5]]=False
            for _ in range(12):
                rr=Co.res(z); z[fr]-=np.linalg.lstsq(Co.jac(z)[:,fr],rr,rcond=1e-15)[0]
            out.append((abs(z[1]-z[M+2])/r,abs(Co.res(z)).max(),np.exp(Co.V@z[:M+1]).max()/np.exp(Co.V@z[:M+1]).min()-1))
        print('     |lambda|=%g: '%((J-4)/2)+', '.join('%.5f'%o[0] for o in out)+' for l=4e-6, 1e-6, 2.5e-7; predicted limit %.5f; residual <= %.0e; max Gamma/min Gamma-1 = %s'%(S1,max(o[1] for o in out),', '.join('%.1e'%o[2] for o in out)),flush=True); OK.append(max(o[1] for o in out)<1e-12 and abs(out[-1][0]/S1-1)<1e-2)
if __name__=='__main__':
    for c in sys.argv[1:] or ['lin','lam0','num','order0','nonlin','excl']: globals()[c]()
    print('ALL OK' if all(OK) else 'SOME CHECKS FAILED')
