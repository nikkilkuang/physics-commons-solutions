#!/usr/bin/env python3
"""Computer-assisted proof of Theorem B2: even zero-dipole solutions of (B1)-(B4) with |lambda|=1, Lambda=-1 and Gamma(0)=g exist.
Usage: python3 thmB_lambda1_proof.py g [g ...]     g = a key of the table MEMBERS below (needs python-flint; 25-60 s per value on 12 processes)
       python3 thmB_lambda1_proof.py eqs           symbolic checks: the function rhs() below is the right-hand side of (B2)-(B4); the identity of B.4
All bounds are computed with Arb balls.  The argument is written out in B.4.

[0,1] is divided into pieces: centre (y=x), k middle pieces (y=x-X_j), pole (y=1-x).  Unknowns p (8+8k numbers):
  Ps=Phi(1); Q0,F0,Ph0 = values at x=0; for every j the 8 values (Q,Q',Ga,be,F,al,Phi,m) at X_j; Q1=-Q'(1), F1=F(1), G1=Ga(1), f1=-Phi'(1),
with al=Q F'/F, be=Q Ga'/Ga, m=Ga F Phi'.  G(p)=0 are the 8(k+1) matching conditions at the ends of the pieces."""
import sys,time
from multiprocessing import Pool
from flint import acb,arb,acb_poly,acb_series,arb_mat,ctx
ctx.prec=420
MU2=MU20=acb(4)/3; L=acb(1); RB=arb('1e-12'); ball=lambda x: acb(arb(x.mid(),RB),arb(0,RB)); MU2B=ball(arb(4)/3)       # RB: radius of the polydiscs
# ---------------------------------------------------------------- formal power series
class FS:
    __slots__=('s',)
    def __init__(a,s): a.s=s
    def __add__(a,b): return FS(a.s+(b.s if isinstance(b,FS) else acb_series([acb(b)])))
    __radd__=__add__
    def __neg__(a): return FS(-a.s)
    def __sub__(a,b): return a+(-b)
    def __mul__(a,b): return FS(a.s*(b.s if isinstance(b,FS) else acb_series([acb(b)])))
    __rmul__=__mul__
    def inv(a): return FS(1/a.s)
    def integ(a): return FS(a.s.integral())
    def avg(a): return FS(acb_series([x/(k+1) for k,x in enumerate(a.s.coeffs())]))
    def mulx(a): return FS(acb_series([acb(0)]+a.s.coeffs()))
# ---------------------------------------------------------------- polynomial of degree <=N plus a tail (degrees >N) with l^1_rho norm <= e
class Alg:
    def __init__(s,N,rho): s.N=N; s.rho=rho; s.pw=[arb(1)]
    def power(s,k):
        while len(s.pw)<=k: s.pw.append(s.pw[-1]*s.rho)
        return s.pw[k]
    def norm(s,c,start=0):
        t=arb(0)
        for k,a in enumerate(c): t+=abs(a)*s.power(k+start)
        return t
def lp(a): return [acb(0)]*a
class TS:
    __slots__=('A','p','e','n')
    def __init__(s,A,p,e): s.A=A; s.p=p if isinstance(p,acb_poly) else acb_poly(p); s.e=e; s.n=None
    def norm(s):
        if s.n is None: s.n=s.A.norm(s.p.coeffs())
        return s.n
    def __add__(s,o):
        if not isinstance(o,TS): return TS(s.A,s.p+acb_poly([acb(o)]),s.e)
        return TS(s.A,s.p+o.p,s.e+o.e)
    __radd__=__add__
    def __neg__(s): return TS(s.A,-s.p,s.e)
    def __sub__(s,o): return s+(-o)
    def __mul__(s,o):
        if not isinstance(o,TS): c=acb(o); return TS(s.A,s.p*acb_poly([c]),s.e*abs(c))
        q=(s.p*o.p).coeffs(); N=s.A.N
        return TS(s.A,q[:N+1],s.A.norm(q[N+1:],N+1)+s.norm()*o.e+o.norm()*s.e+s.e*o.e)
    __rmul__=__mul__
    def inv(s):                       # q = truncation of 1/p; 1/(p+w) = q/(1-u), u = 1-(p+w)q has only degrees >N
        N=s.A.N; c=s.p.coeffs(); c+=lp(N+1-len(c)); old=ctx.cap; ctx.cap=N+1; q=(1/acb_series(c)).coeffs(); ctx.cap=old
        r=TS(s.A,q,arb(0)); full=(s.p*r.p).coeffs(); eps=s.A.norm(full[N+1:],N+1)+s.e*r.norm()
        if not (eps<1): raise ValueError('inverse not controlled')
        return TS(s.A,q,r.norm()*eps/(1-eps))
    def integ(s):
        c=s.p.coeffs(); N=s.A.N; d=[acb(0)]+[a/(k+1) for k,a in enumerate(c)]; e=s.e*s.A.rho/(N+2)
        if len(d)>N+1: e+=abs(d[N+1])*s.A.power(N+1); d=d[:N+1]
        return TS(s.A,d,e)
    def avg(s): return TS(s.A,[a/(k+1) for k,a in enumerate(s.p.coeffs())],s.e/(s.A.N+2))
    def mulx(s):
        c=[acb(0)]+s.p.coeffs(); N=s.A.N; e=s.e*s.A.rho
        if len(c)>N+1: e+=abs(c[N+1])*s.A.power(N+1); c=c[:N+1]
        return TS(s.A,c,e)
    def at(s,y):
        b=(s.e*(abs(y)/s.A.rho)**(s.A.N+1)).upper(); return s.p(acb(y))+acb(arb(0,b),arb(0,b))
# ---------------------------------------------------------------- the equations
def rhs(Ga,Q,Phi,G,E,sig,tau,m):
    q=acb(4)/3; P2G=Phi*Phi*G; mm=m*m*G*E; s2=sig*sig*Q*E
    return (2*L*Ga-q*P2G+q*mm-(2*q*MU2)*s2-(q*q*MU2)*(tau*tau*Ga),           # (Q F'/F)'
            2*L*Ga+Q*G*G*E+2*q*P2G+q*mm+(q*MU2)*s2+(-2),                      # (Q Ga'/Ga)'
            -(Phi*G)-(2*MU2)*(Phi*sig)-(q*MU2)*(sig*tau*Ga))                   # (Ga F Phi')'
def step(kind,st,P):
    """one application of the integrated system to st=(Ga,F,Phi'); returns the new triple and all functions"""
    Ga,F,f=st; Ps=P['Ps']
    if kind=='p':
        Qp=(6*L*Ga+(-2)).integ()+P['Q1']; th=Qp.avg(); Q=th.mulx(); K=th.inv(); D=f.avg(); dl=D.mulx(); chi=D*K
        Ga0,F0,m0=P['G1'],P['F1'],P['G1']*P['F1']*P['f1']
    else:
        Qp=(6*L*Ga+(-2)).integ()+P['Qp']; Q=Qp.integ()+P['Q']; K=Q.inv(); dl=f.integ()+(P['Phi']-Ps); chi=dl*K
        Ga0,F0,m0=P['Ga'],P['F'],P['m']
    Phi=dl+Ps; G=Ga.inv(); E=F.inv(); sig=chi*(Phi+Ps)*F; tau=chi*dl*(Phi+2*Ps)*F; m=Ga*F*f       # sig=ct F/(mu Q), tau=(3/(4mu)) bt F/Q
    R2,R3,R4=rhs(Ga,Q,Phi,G,E,sig,tau,m); mn=R4.integ()+m0
    if kind=='p': ah,bh=R2.avg(),R3.avg(); al,be=ah.mulx(),bh.mulx(); La,Lb=ah*K,bh*K             # al/Q, be/Q
    else: al,be=R2.integ()+P['al'],R3.integ()+P['be']; La,Lb=al*K,be*K
    Gn,Fn=(Ga*Lb).integ()+Ga0,(F*La).integ()+F0                                                  # coefficient n of the output depends on coefficients <n of the input only
    return (Gn,Fn,mn*Gn.inv()*Fn.inv()),[Q,Qp,Ga,be,F,al,Phi,m]
def formal(kind,P,N):
    i0=(P['G1'],P['F1'],P['f1']) if kind=='p' else (P['Ga'],P['F'],P['m']/(P['Ga']*P['F'])); st=tuple(FS(acb_series([acb(a)])) for a in i0); old=ctx.cap
    for k in range(1,N+1): ctx.cap=k+1; st,d=step(kind,st,P)                  # pass k makes the coefficients of order <=k final
    ctx.cap=old; return [(u.s.coeffs()+lp(N+1))[:N+1] for u in st]
def rigorous(kind,P,N,rho):
    """enclosures of the 8 functions on the piece: Taylor coefficients <=N plus tail; the tail is proved by T(B_r) in B_r"""
    A=Alg(N,rho); c=formal(kind,P,N); st,_=step(kind,tuple(TS(A,ci,arb(0)) for ci in c),P); r=[arb((x.e*2).upper()) for x in st]
    for it in range(25):
        st,d=step(kind,tuple(TS(A,ci,ri) for ci,ri in zip(c,r)),P); e=[x.e for x in st]
        if all(bool(x<=y) for x,y in zip(e,r)):
            for x,ci in zip(st,c):                                                             # sanity check: the coefficients <=N are a fixed point
                cx=x.p.coeffs(); cx+=lp(N+1-len(cx)); assert all(a.overlaps(b) for a,b in zip(cx,ci)),'coefficients not final'
            return d,r
        r=[arb((arb.max(x,y)*arb('1.25')).upper()) for x,y in zip(e,r)]
    raise ValueError('no self-map '+kind)
# ---------------------------------------------------------------- pieces and starting values (double precision, from thmB_lambda1_numerics.py)
# g: (Ps,Q0,F0,Ph0, Q1,F1,G1,f1), centre (end point, rho), middle pieces [(X_j, half length, rho)], pole (length, rho); all in units of 1/1000
MEMBERS={
'0.28':((-0.3339994772089,0.1713655138417,2.074981319421,-0.01657657576254,0.29238514367,1.020714298707,0.3684503830933,0.0249936402945),(400,600),[(520,120,240),(720,80,200)],(200,330)),
'0.30':((-0.3133093564602,0.1675274445345,2.090747176038,0.05519500861518,0.3691236737442,1.209515832736,0.309310461327,7.12066262929e-05),(400,600),[(575,175,350)],(250,400)),
'0.32':((-0.2936332817631,0.1619273190922,2.220090321236,0.100989384473,0.4347999668132,1.438012776104,0.258198898832,-0.01133597311897),(350,520),[(480,130,260),(690,80,200)],(230,380)),
'0.35':((-0.2628351842125,0.1531217497875,2.642710311021,0.141846655933,0.525070184068,1.942498139108,0.1889904533836,-0.003781407610228),(300,450),[(420,120,240),(620,80,200),(750,50,120)],(200,330))}
def geometry(g):
    q=lambda k: arb(k)/1000; _,c,mid,p=MEMBERS[g]; L=[('c',arb(0),q(c[0]),q(c[1]))]+[('m',q(x),q(y),q(r)) for x,y,r in mid]+[('p',arb(1),q(p[0]),q(p[1]))]
    ends=[0,c[0]]+[x+y for x,y,r in mid]+[1000]; assert all(x-y==e for (x,y,r),e in zip(mid,ends[1:])) and 1000-p[0]==ends[-2]; return L
SG=[1,-1,1,-1,1,-1,1,-1]
def index(k,i):               # positions in p of the unknowns of piece i (0=centre, 1..k middle, k+1 pole)
    return [0,1,2,3] if i==0 else [0]+list(range(4+8*k,8+8*k)) if i==k+1 else [0]+list(range(8*i-4,8*i+4))
def params(kind,q,g):
    z=acb(0)
    if kind=='c': return dict(Ps=q[0],Q=q[1],Qp=z,Ga=g,be=z,F=q[2],al=z,Phi=q[3],m=z)
    return dict(zip(('Ps','Q1','F1','G1','f1') if kind=='p' else ('Ps','Q','Qp','Ga','be','F','al','Phi','m'),q))
def ser(x): a,b=x.mid().man_exp(); c,d=x.rad().man_exp(); return tuple(int(t) for t in (a,b,c,d))      # enclosing transport of balls between processes (the radius may grow by a relative 2e-9)
def des(t): return arb(arb(t[0])*arb(2)**t[1],arb(t[2])*arb(2)**t[3])
def load(v): return [acb(des(a),des(b)) for a,b in v]
def values(job):
    """values of the 8 functions at the ends of piece i (left end, right end; derivatives with respect to x)"""
    global MU2
    i,q,g,N,rig=job; kind,_,y,rho=geometry(g)[i]; MU2=MU2B if rig==2 else MU20; P=params(kind,load(q),ball(arb(g)) if rig==2 else acb(arb(g)))      # rig=2: also g and mu^2 are complex balls of radius RB
    if rig: d=rigorous(kind,P,N,rho)[0]; ev=lambda u,t: u.at(t)
    else:
        c=formal(kind,P,N); old=ctx.cap; ctx.cap=N+1; d=step(kind,tuple(FS(acb_series(ci)) for ci in c),P)[1]; ctx.cap=old; ev=lambda u,t: acb_poly(u.s.coeffs())(acb(t))
    v=[ev(u,y) for u in d] if kind=='c' else [ev(u,-y) for u in d]+[ev(u,y) for u in d] if kind=='m' else [s*ev(u,y) for s,u in zip(SG,d)]
    return [(ser(x.real),ser(x.imag)) for x in v]
def orders(g,digits,least): return [max(least[kind],int(digits/float((rho/y).log()/arb(10).log()))+1) for kind,_,y,rho in geometry(g)]
def mkjob(k,i,p,g,NN,rig): return (i,[(ser(p[j].real),ser(p[j].imag)) for j in index(k,i)],g,NN[i],rig)
def evalG(pool,p,g,NN,rig):
    k=len(NN)-2; V=[load(v) for v in pool.map(values,[mkjob(k,i,p,g,NN,rig) for i in range(k+2)],1)]; out=[]
    for i in range(k+1): out+=[a-b for a,b in zip(V[i][-8:],V[i+1][:8])]
    return out
def jac(pool,p,g,NN,rig,h):
    """central difference quotients; every piece only depends on its own parameters"""
    k=len(NN)-2; key=[(i,j,sg) for i in range(k+2) for j in index(k,i) for sg in (1,-1)]; jobs=[]
    for i,j,sg in key: q=list(p); q[j]=q[j]+sg*h; jobs.append(mkjob(k,i,q,g,NN,rig))
    D=dict(zip(key,(load(v) for v in pool.map(values,jobs,1)))); n=8*k+8; J=[[acb(0)]*n for _ in range(n)]
    for i in range(k+2):
        for j in index(k,i):
            dv=[(a-b)/(2*h) for a,b in zip(D[i,j,1],D[i,j,-1])]
            if i<=k:
                for t in range(8): J[8*i+t][j]=J[8*i+t][j]+dv[len(dv)-8+t]
            if i>=1:
                for t in range(8): J[8*i-8+t][j]=J[8*i-8+t][j]-dv[t]
    return J
# ---------------------------------------------------------------- approximate zero (not rigorous) and certificate (rigorous)
def newton(pool,g,NN):
    k=len(NN)-2; a=[acb(x) for x in MEMBERS[g][0]]; p=a[:4]+[acb(0)]*(8*k)+a[4:]; geo=geometry(g)
    for i in range(k):                                                          # starting values at X_j by a non-rigorous expansion from the previous piece
        kind,x,_,_=geo[i]; P=params(kind,[p[j] for j in index(k,i)],acb(arb(g))); c=formal(kind,P,150); old=ctx.cap; ctx.cap=151; d=step(kind,tuple(FS(acb_series(ci)) for ci in c),P)[1]; ctx.cap=old
        p[8*i+4:8*i+12]=[acb(acb_poly(u.s.coeffs())(acb(geo[i+1][1]-x)).real.mid()) for u in d]
    inv=lambda: arb_mat([[x.real.mid() for x in r] for r in jac(pool,p,g,orders(g,14,dict(c=60,m=60,p=60)),False,acb((arb(10)**-12).mid()))]).inv().mid()
    A=None; last=1
    for it in range(14):
        r=evalG(pool,p,g,NN,False); m=max(float(abs(x).upper()) for x in r)
        if m<1e-45: break
        if A is None or m>1e-3*last: A=inv()
        last=m; dx=(A*arb_mat([[x.real.mid()] for x in r])).tolist(); p=[acb((x.real-dx[i][0]).mid()) for i,x in enumerate(p)]
    return p,m
def big(l):                                                                     # upper bound for the maximum of a list of balls
    t=arb(0)
    for x in l: t=arb.max(t,arb(x.upper()))
    return t
def certificate(pool,p0,g,NN):
    R=RB; h=(arb(10)**-20).mid(); r=arb('1e-40'); n=len(p0); k=len(NN)-2
    G0=evalG(pool,p0,g,NN,True)
    J=[[x.real for x in row] for row in jac(pool,p0,g,NN,True,acb(h))]                                          # difference quotients, enclosures
    box=[acb(arb(x.real,R),arb(0,R)) for x in p0]; GB=evalG(pool,box,g,orders(g,12,dict(c=70,m=60,p=100)),1)   # G on the polydisc |p-p0|<=R
    evalG(pool,box,g,orders(g,12,dict(c=70,m=60,p=100)),2)                                                       # G is holomorphic in (p,g,mu^2) on the polydisc of radius R: raises ValueError if a self-map fails
    M=big([abs(a-b) for a,b in zip(GB,G0)])
    A=arb_mat([[x.mid() for x in row] for row in J]).inv().mid(); norm=lambda T: big([sum((abs(x) for x in row),arb(0)) for row in T]); An=norm(A.tolist())
    q=(h/R)**2; fd=M/R*q/(1-q); d2=(n+1)*M*r/(R-r)**2                                                           # error of the difference quotient; variation of DG over |p-p0|<=r
    kap=norm((arb_mat([[arb(int(i==j)) for j in range(n)] for i in range(n)])-A*arb_mat(J)).tolist())+n*An*(fd+d2)
    Y=norm((A*arb_mat([[x.real] for x in G0])).tolist())
    pos=[1,2]+[8*i+4+t for i in range(k) for t in (0,2,4)]+[8*k+4,8*k+5,8*k+6]                                    # Q0,F0; Q,Ga,F at X_j; Q1,F1,G1
    return bool(kap<1) and bool(Y+kap*r<r) and all(bool(p0[i].real>r) for i in pos),dict(M=M,A=An,kappa=kap,Y=Y,n=n)
def eqs():
    import sympy as sp
    global acb,MU2,L
    Ga,F,Q,Ph,Ps,dP,l,mu=sp.symbols('Ga F Q Ph Ps dP l mu'); d=Ph-Ps; ct=mu*(Ph**2-Ps**2); bt=sp.Rational(4,3)*mu*d**2*(Ph+2*Ps); chi=d/Q
    sig=chi*(Ph+Ps)*F; tau=chi*d*(Ph+2*Ps)*F; m=Ga*F*dP; q=sp.Rational(4,3)
    acb,MU2,L=sp.Integer,mu**2,l; R2,R3,R4=rhs(Ga,Q,Ph,1/Ga,1/F,sig,tau,m)                                       # the function used in the proof, evaluated on symbols
    B2=2*l*Ga-(q*Ph**2/Ga-q*Ga*F*dP**2+2*q*ct**2*F/Q+bt**2*Ga*F**2/Q**2)
    B3=-2+2*l*Ga+Q/(Ga**2*F)+2*q*Ph**2/Ga+q*Ga*F*dP**2+q*ct**2*F/Q
    B4=-Ph/Ga-2*mu*Ph*ct*F/Q-ct*bt*Ga*F**2/Q**2
    print('rhs = (B2),(B3),(B4):',[sp.simplify(a-b)==0 for a,b in ((R2,B2),(R3,B3),(R4,B4))])
    Qp,u,w=sp.symbols('Qp u w')                                                                                 # Q', u=Ga'/Ga, w=F'/F
    D=lambda e: sum(sp.diff(e,v)*r for v,r in ((Q,Qp),(Qp,-2+6*l*Ga),(Ga,Ga*u),(F,F*w),(u,(B3-Qp*u)/Q),(w,(B2-Qp*w)/Q),(Ph,dP),(dP,B4/(Ga*F)-(u+w)*dP)))
    K=Q*dP+Ph*(Q*u+Q*w-Qp)+Ps*(Q*w+Qp)-q*(Ph-Ps)*(Ph+2*Ps)*Ga*F*dP
    print("identity of B.4, K'=...:",sp.simplify(D(K)-(-2*l*Ga*Ph+8*l*Ps*Ga-2*Ps-2*(mu**2-q)*Ph*(Ph**2-Ps**2)/Ga))==0)
if __name__=='__main__':
    if sys.argv[1:]==['eqs']: eqs(); sys.exit()
    with Pool(12) as pool:
        for g in sys.argv[1:]:
            t=time.time(); NN=orders(g,34,dict(c=60,m=60,p=60)); p,m=newton(pool,g,NN); t1=time.time(); ok,b=certificate(pool,p,g,NN); f=lambda x: '%.1e'%float(x)
            print(f"Gamma(0)={g}: {'PROVED' if ok else 'NOT PROVED'}: exactly one zero of G in |p-p0|<=1e-40.  {b['n']} equations, orders {NN}; Y={f(b['Y'])}, kappa={f(b['kappa'])}, |A|={f(b['A'])}, M={f(b['M'])}  [{t1-t:.0f}+{time.time()-t1:.0f} s]")
            print('   '+'  '.join(f"{nm}={x.real.str(30,radius=False)}" for nm,x in zip(('Phi(1)','Q(0)','F(0)','Phi(0)','-Q\'(1)','F(1)','Gamma(1)','-Phi\'(1)'),p[:4]+p[-4:])),flush=True)
