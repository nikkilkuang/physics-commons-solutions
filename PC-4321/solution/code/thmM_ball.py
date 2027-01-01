#!/usr/bin/env python3
"""Part M: ball arithmetic for the zero-dipole near-horizon equations (B1)-(B4), |lambda|=1, Lambda=-1, with complex Gamma(0)=g  (library),
and the certificate for the member g_c = 0.30-0.10i:
  python3 thmM_ball.py [OUT.json]     Newton-Kantorovich certificate; writes centre and radius of the 88 parameters (default thmM_gc.json)

Method as in the proof of Theorem B2 (thmB_lambda1_proof.py): [0,1] is divided into a centre piece (y=x), k middle pieces (y=x-X_j) and a pole piece (y=1-x).  Unknowns p (8k+8 numbers):
  Ps=Phi(1); Q(0),F(0),Phi(0); for every j the values (Q,Q',Ga,be,F,al,Phi,m) at X_j; -Q'(1),F(1),Ga(1),-Phi'(1);    al=Q F'/F, be=Q Ga'/Ga, m=Ga F Phi'.
G(p;g)=0 are the 8(k+1) matching conditions at the ends of the pieces.  First derivatives with respect to p and g are carried along (class Du).
Every bound that is converted to a floating-point number passes through up(), which rounds upwards and raises an error if the bound is not finite."""
if not __debug__: raise SystemExit('the assert statements of this program are part of the proof: do not run it with python -O')
import os,sys,time,json,math
os.environ.setdefault('PREC','192')
from flint import acb,arb,acb_poly,acb_series,acb_mat,arb_mat,ctx,fmpq
ctx.prec=int(os.environ['PREC'])
MU2=acb(4)/3; L=acb(1); HERE=os.path.dirname(os.path.abspath(__file__))
def up(x):
    """floating-point upper bound of a ball; error if it is not finite"""
    v=float(arb(x).upper())
    if not math.isfinite(v): raise ValueError('bound is not finite')
    return (v*(1+1e-12) if v>=0 else v*(1-1e-12))+1e-300
lo=lambda x: -up(-arb(x))
def mx(l): return max([up(x) for x in l])                 # maximum of upper bounds (never ignores nan: up() raises)
U_=lambda x: arb(up(x))
box=lambda r: acb(arb(0,up(r)),arb(0,up(r)))              # square that contains the disc |z|<=r
mid=lambda z: acb(z.real.mid(),z.imag.mid())
# ---------------------------------------------------------------- formal power series, and polynomials of degree <=N plus a tail (degrees >N) with norm sum |a_n| rho^n <= e
class FS:
    __slots__=('s',)
    def __init__(a,s): a.s=s
    def __add__(a,b): return FS(a.s+(b.s if isinstance(b,FS) else acb_series([acb(b)])))
    def __neg__(a): return FS(-a.s)
    def __mul__(a,b): return FS(a.s*(b.s if isinstance(b,FS) else acb_series([acb(b)])))
    def inv(a): return FS(1/a.s)
    def integ(a): return FS(a.s.integral())
    def avg(a): return FS(acb_series([x/(k+1) for k,x in enumerate(a.s.coeffs())]))
    def mulx(a): return FS(acb_series([acb(0)]+a.s.coeffs()))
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
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,TS): c=acb(o); return TS(s.A,s.p*acb_poly([c]),s.e*abs(c))
        q=(s.p*o.p).coeffs(); N=s.A.N
        return TS(s.A,q[:N+1],s.A.norm(q[N+1:],N+1)+s.norm()*o.e+o.norm()*s.e+s.e*o.e)
    __rmul__=__mul__
    def __pow__(s,k):
        r=s
        for _ in range(k-1): r=r*s
        return r
    def inv(s):                                           # q = truncation of 1/p; 1/(p+w)=q/(1-u), u=1-(p+w)q contains only degrees >N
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
        """value at the real number y, |y|<=rho"""
        t=U_(abs(y)/s.A.rho); assert t<=1; return s.p(acb(y))+box(s.e*t**(s.A.N+1))
# ---------------------------------------------------------------- dual numbers
def prom(x,like):
    if not isinstance(x,acb) or isinstance(like,acb): return x
    return FS(acb_series([x])) if isinstance(like,FS) else TS(like.A,[x],arb(0))
def ad(x,y):
    if isinstance(x,acb) and not isinstance(y,acb): x,y=y,x
    return x+y
def ml(x,y):
    if isinstance(x,acb) and not isinstance(y,acb): x,y=y,x
    return x*y
class Du:
    """value v and first derivatives d[k] (dictionary; missing = 0)"""
    __slots__=('v','d')
    def __init__(s,v,d=None): s.v=v; s.d={k:prom(x,v) for k,x in d.items()} if d else {}
    def __add__(a,b):
        if not isinstance(b,Du): return Du(a.v+b,a.d)
        d=dict(a.d)
        for k,x in b.d.items(): d[k]=ad(d[k],x) if k in d else x
        return Du(ad(a.v,b.v),d)
    __radd__=__add__
    def __neg__(a): return Du(-a.v,{k:-x for k,x in a.d.items()})
    def __sub__(a,b): return a+(-b)
    def __mul__(a,b):
        if not isinstance(b,Du): return Du(a.v*b,{k:x*b for k,x in a.d.items()})
        d={k:ml(x,b.v) for k,x in a.d.items()}
        for k,x in b.d.items():
            t=ml(a.v,x); d[k]=ad(d[k],t) if k in d else t
        return Du(ml(a.v,b.v),d)
    __rmul__=__mul__
    def inv(a):
        w=1/a.v if isinstance(a.v,acb) else a.v.inv(); w2=-(w*w); return Du(w,{k:ml(x,w2) for k,x in a.d.items()})
    def lin(a,f): return Du(getattr(a.v,f)(),{k:getattr(x,f)() for k,x in a.d.items()})
    def integ(a): return a.lin('integ')
    def avg(a): return a.lin('avg')
    def mulx(a): return a.lin('mulx')
# ---------------------------------------------------------------- the equations in integral form (the functions rhs, step are those of thmB_lambda1_proof.py, where `eqs` checks rhs against (B2)-(B4))
def rhs(Ga,Q,Phi,G,E,sig,tau,m):
    q=acb(4)/3; P2G=Phi*Phi*G; mm=m*m*G*E; s2=sig*sig*Q*E
    return (2*L*Ga-q*P2G+q*mm-(2*q*MU2)*s2-(q*q*MU2)*(tau*tau*Ga), 2*L*Ga+Q*G*G*E+2*q*P2G+q*mm+(q*MU2)*s2+(-2), -(Phi*G)-(2*MU2)*(Phi*sig)-(q*MU2)*(sig*tau*Ga))
def step(kind,st,P):
    Ga,F,f=st; Ps=P['Ps']
    if kind=='p':
        Qp=(6*L*Ga+(-2)).integ()+P['Q1']; th=Qp.avg(); Q=th.mulx(); K=th.inv(); D=f.avg(); dl=D.mulx(); chi=D*K
        Ga0,F0,m0=P['G1'],P['F1'],P['G1']*P['F1']*P['f1']
    else:
        Qp=(6*L*Ga+(-2)).integ()+P['Qp']; Q=Qp.integ()+P['Q']; K=Q.inv(); dl=f.integ()+(P['Phi']-Ps); chi=dl*K
        Ga0,F0,m0=P['Ga'],P['F'],P['m']
    Phi=dl+Ps; G=Ga.inv(); E=F.inv(); sig=chi*(Phi+Ps)*F; tau=chi*dl*(Phi+2*Ps)*F; m=Ga*F*f
    R2,R3,R4=rhs(Ga,Q,Phi,G,E,sig,tau,m); mn=R4.integ()+m0
    if kind=='p': ah,bh=R2.avg(),R3.avg(); al,be=ah.mulx(),bh.mulx(); La,Lb=ah*K,bh*K
    else: al,be=R2.integ()+P['al'],R3.integ()+P['be']; La,Lb=al*K,be*K
    Gn,Fn=(Ga*Lb).integ()+Ga0,(F*La).integ()+F0
    return (Gn,Fn,mn*Gn.inv()*Fn.inv()),[Q,Qp,Ga,be,F,al,Phi,m]
def formal(kind,P,N):
    """coefficients of orders <=N of the unique formal solution (pass k makes the coefficients of order <=k final)"""
    i0=(P['G1'],P['F1'],P['f1']) if kind=='p' else (P['Ga'],P['F'],P['m']*((P['Ga']*P['F']).inv()))
    st=tuple(Du(FS(acb_series([a.v])),{k:FS(acb_series([x])) for k,x in a.d.items()}) for a in i0); old=ctx.cap
    for k in range(1,N+1): ctx.cap=k+1; st,d=step(kind,st,P)
    ctx.cap=old; co=lambda s: (s.s.coeffs()+lp(N+1))[:N+1]
    return [(co(u.v),{k:co(x) for k,x in u.d.items()}) for u in st]
def rigorous(kind,P,N,rho):
    """enclosures of the 8 functions and of their derivatives: Taylor coefficients of orders <=N and tails, proved by a self-map"""
    A=Alg(N,rho); c=formal(kind,P,N); mk=lambda rv,rd: tuple(Du(TS(A,ci[0],rv[i]),{k:TS(A,x,rd[i][k]) for k,x in ci[1].items()}) for i,ci in enumerate(c))
    st,_=step(kind,mk([arb(0)]*3,[{k:arb(0) for k in ci[1]} for ci in c]),P); rv=[U_(x.v.e*2) for x in st]; rd=[{k:U_(x.d[k].e*2) for k in x.d} for x in st]
    for it in range(40):
        st,d=step(kind,mk(rv,rd),P)
        if all(bool(x.v.e<=y) for x,y in zip(st,rv)) and all(bool(x.d[k].e<=y[k]) for x,y in zip(st,rd) for k in x.d):
            for x,ci in zip(st,c):
                for a,b in [(x.v,ci[0])]+[(x.d[k],ci[1][k]) for k in x.d]:
                    ca=a.p.coeffs(); ca+=lp(N+1-len(ca)); assert all(u.overlaps(v) for u,v in zip(ca,b)),'coefficients not final'
            return d,mk(rv,rd)
        gr=lambda x,y: U_(arb.max(x,y)*arb('1.25')); rv=[gr(x.v.e,y) for x,y in zip(st,rv)]; rd=[{k:gr(x.d[k].e,y[k]) for k in x.d} for x,y in zip(st,rd)]
    raise ValueError('no self-map '+kind)
# ---------------------------------------------------------------- pieces: centre (y=x), middle (y=x-X_j), pole (y=1-x); units 1/1000: (half) lengths and radii rho
NMID=10; H_=40; C_=100; P_=100; RHO=dict(c=300,m=120,p=250)   # thmM_orders.py uses smaller radii
def pieces(): return [('c',0,C_,RHO['c'])]+[('m',C_+H_+2*H_*i,H_,RHO['m']) for i in range(NMID)]+[('p',1000,P_,RHO['p'])]
def geometry(): return [(k,arb(x)/1000,arb(y)/1000,arb(r)/1000) for k,x,y,r in pieces()]
SG=[1,-1,1,-1,1,-1,1,-1]                                  # signs of the 8 functions when d/dy=-d/dx
def index(k,i): return [0,1,2,3] if i==0 else [0]+list(range(4+8*k,8+8*k)) if i==k+1 else [0]+list(range(8*i-4,8*i+4))
def params(kind,q,g):
    z=Du(acb(0)); return dict(Ps=q[0],Q=q[1],Qp=z,Ga=g,be=z,F=q[2],al=z,Phi=q[3],m=z) if kind=='c' else dict(zip(('Ps','Q1','F1','G1','f1') if kind=='p' else ('Ps','Q','Qp','Ga','be','F','al','Phi','m'),q))
def orders(digits): return [int(digits/math.log10(float(rho/y)))+2 for kind,_,y,rho in geometry()]
def ends(kind,d,y):
    """values (and derivatives) of the 8 functions at the ends of a piece (left end first)"""
    ev=lambda u,t,s=1: (s*u.v.at(t),{k_:s*x.at(t) for k_,x in u.d.items()})
    return [ev(u,y) for u in d] if kind=='c' else [ev(u,-y) for u in d]+[ev(u,y) for u in d] if kind=='m' else [ev(u,y,s) for s,u in zip(SG,d)]
def evalG(p,g,NN,der=True):
    """G(p;g) and DG(p;g)"""
    k=len(NN)-2; one=acb(1); V=[]; n=8*k+8; val=[]; J=[[acb(0)]*n for _ in range(n)]
    for i,(kind,x,y,rho) in enumerate(geometry()): V.append(ends(kind,rigorous(kind,params(kind,[Du(p[j],{j:one} if der else {}) for j in index(k,i)],Du(g)),NN[i],rho)[0],y))
    for i in range(k+1):
        for t,(a,b) in enumerate(zip(V[i][-8:],V[i+1][:8])):
            val.append(a[0]-b[0])
            for sg,(v,d) in ((1,a),(-1,b)):
                for kk,x in d.items(): J[8*i+t][kk]=J[8*i+t][kk]+sg*x
    return val,J
# ---------------------------------------------------------------- approximate solution (not rigorous) and certificate
def start(p8,g,NN):
    """starting values at the X_j by expansion from the left; p8=(Phi(1),Q(0),F(0),Phi(0),-Q'(1),F(1),Gamma(1),-Phi'(1))"""
    geo=geometry(); k=len(geo)-2; p=[acb(z) for z in p8[:4]]+[acb(0)]*(8*k)+[acb(z) for z in p8[4:]]
    for i in range(k):
        kind,x,y,rho=geo[i]; P=params(kind,[Du(p[j]) for j in index(k,i)],Du(acb(g))); c=formal(kind,P,NN[i]+40); old=ctx.cap; ctx.cap=NN[i]+41; d=step(kind,tuple(Du(FS(acb_series(ci[0]))) for ci in c),P)[1]; ctx.cap=old
        p[8*i+4:8*i+12]=[mid(acb_poly(u.v.s.coeffs())(acb(geo[i+1][1]-x))) for u in d]
    return p
def refine(p,g,NN,tol):
    """chord iteration with the approximate inverse of a low-order Jacobian"""
    _,J=evalG(p,g,orders(9)); n=len(p); A=acb_mat([[mid(x) for x in r] for r in J]).inv(); A=acb_mat([[mid(A[i,j]) for j in range(n)] for i in range(n)]); m=1
    for it in range(12):
        v=evalG(p,g,NN if m<1e-7 else orders(20),False)[0]; m=mx([abs(mid(x)) for x in v]); dx=A*acb_mat([[mid(x)] for x in v]); p=[mid(x-dx[i,0]) for i,x in enumerate(p)]
        if m<tol: break
    return p,m
def certify(p,g,r0,NNv,NNj):
    """kappa=max_i sum_j |1-A DG|_ij w_j/w_i on the box |p_j-p0_j|<=r0 (squares), Y=max_i |A G(p0)|_i/w_i, 0<w_i<=1/2.  kappa<1 and b=Y/(1-kappa)<=r0: exactly one zero in |p_j-p0_j|<=r0 w_j, and |p_j-p0_j|<=b w_j there"""
    n=len(p); bx=lambda x: acb(x.real+arb(0,r0),x.imag+arb(0,r0)); v=evalG(p,g,NNv,False)[0]; _,J=evalG([bx(x) for x in p],g,NNj)
    M=acb_mat([[mid(x) for x in q] for q in J]).inv(); A=acb_mat([[mid(M[i,j]) for j in range(n)] for i in range(n)]); T=A*acb_mat(J); K=[[up(abs(acb(int(i==j))-T[i,j])) for j in range(n)] for i in range(n)]; w=[0.5]*n
    for _ in range(60): w=[sum(a*b for a,b in zip(r,w)) for r in K]; m=max(w); w=[max(a/m,1e-3)/2 for a in w]
    kap=mx([sum((arb(a)*arb(b) for a,b in zip(r,w)),arb(0))/arb(c) for r,c in zip(K,w)]); Av=A*acb_mat([[z] for z in v]); Y=mx([abs(Av[i,0])/arb(w[i]) for i in range(n)])
    return kap,w,(up(arb(Y)/(1-arb(kap))) if kap<1 else math.inf)
def load_gc(fn=None):
    """(g_c, the 88 parameters as balls that contain the solution)"""
    D=json.load(open(fn or os.path.join(HERE,'thmM_gc.json'))); assert D['ok']; f=lambda a: arb(a[0])*arb(2)**a[1]; r=arb(0,D['r']); return acb(arb(fmpq(*D['g'][0])),arb(fmpq(*D['g'][1]))),[acb(f(z[0])+r,f(z[1])+r) for z in D['p']]
# ---------------------------------------------------------------- background functions with x-derivatives (used by thmM_orders.py, thmM_large_n.py)
def background(i,p,g,N):
    """piece i: enclosures (TS in the local variable y) of Q,Q',Gamma,1/Gamma,Gamma',F,1/F,F',c=(Phi-Phi*)/Q,Phi',Phi*,mu; derivatives with respect to x.  K=1/Q (pole: K=y/Q)"""
    geo=geometry(); k=len(geo)-2; kind,_,y,rho=geo[i]; P=params(kind,[Du(p[j]) for j in index(k,i)],Du(g)); d,st=rigorous(kind,P,N,rho); Ga,F,f=[x.v for x in st]; Q,Qp,_,be,_,al,Phi,m=[x.v for x in d]; Ps=p[0]; A=Ga.A; sg=-1 if kind=='p' else 1; G=Ga.inv(); E=F.inv()
    if kind=='p':
        Qp=(6*Ga+(-2)).integ()+P['Q1'].v; th=Qp.avg(); Q=th.mulx(); K=th.inv(); D=f.avg(); chi=D*K; dl=D.mulx(); Phi=dl+Ps
        sig=chi*(Phi+Ps)*F; tau=chi*dl*(Phi+2*Ps)*F; m=Ga*F*f; R2,R3,R4=rhs(Ga,Q,Phi,G,E,sig,tau,m); La,Lb=R2.avg()*K,R3.avg()*K
    else: K=Q.inv(); dl=Phi+(-Ps); chi=dl*K; La,Lb=al*K,be*K
    cst=lambda a: TS(A,[a],arb(0)); s=lambda u: u*sg
    return kind,A,K,dict(Q=Q,Q1=s(Qp),G=Ga,iG=G,G1=s(Ga*Lb),F=F,iF=E,F1=s(F*La),c=chi,Phi1=s(f),Phis=cst(Ps),mu=cst(MU2.sqrt())),Phi
if __name__=='__main__':
    t=time.time(); D=json.load(open(os.path.join(HERE,'thmM_data.json'))); gq=D['gc']['g']; g=acb(arb(fmpq(*gq[0])),arb(fmpq(*gq[1]))); NN=orders(36); p=start([acb(*z) for z in D['gc']['p8']],g,NN); p,m=refine(p,g,NN,1e-34); print('approximate solution: |G|=%.1e, orders %s'%(m,NN),round(time.time()-t,1),'s',flush=True)
    r0=1e-30; kap,w,b=certify(p,g,r0,NN,orders(12)); ok=kap<1 and b<=r0; print('certificate at g_c=0.30-0.10i: kappa=%.2e, distance of the zero <= %.2e w_j (w_j<=1/2), box %.0e: %s'%(kap,b,r0,'CERTIFIED' if ok else 'FAILED'),round(time.time()-t,1),'s')
    ex=lambda a: tuple(int(t) for t in a.man_exp()); f=lambda z: (ex(z.real.mid()),ex(z.imag.mid())); json.dump(dict(g=gq,ok=bool(ok),r=r0,kappa=kap,p=[f(z) for z in p]),open(sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'thmM_gc.json'),'w'))
