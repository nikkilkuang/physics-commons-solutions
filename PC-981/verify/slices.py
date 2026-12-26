"""One-dimensional Chebyshev ball arithmetic at a fixed real time S: all background functions of the exact polynomials q_a,H_a
(certify_background.approx) as polynomials in eta with a uniform error on D1.  Used by certify_residual.py and kmatrix.py."""
import fc, certify_background as cb; from fc import *; from flint import arb_poly
G={}
def lau(c): return arb_poly([v/2 for v in c[:0:-1]]+[c[0]]+[v/2 for v in c[1:]])
class P1:
    """real polynomial sum c_n T_n(w) (list of balls) + error e, |error|<=e on D1"""
    __slots__=('c','e')
    def __init__(s,c,e=0): s.c=c; s.e=arb(e)
    def norm(s,err=True): return up(sum((abs(v)*h for v,h in zip(s.c,G['ch'])),arb(0))+(s.e if err else 0))
    def __add__(s,o): n=max(len(s.c),len(o.c)); z=arb(0); a=s.c+[z]*(n-len(s.c)); b=o.c+[z]*(n-len(o.c)); return P1([x+y for x,y in zip(a,b)],up(s.e+o.e))
    def __neg__(s): return P1([-x for x in s.c],s.e)
    def __sub__(s,o): return s+(-o)
    def sc(s,k): k=arb(k); return P1([x*k for x in s.c],up(s.e*abs(k)))
    def __mul__(s,o):
        n1,n2=len(s.c)-1,len(o.c)-1; p=lau(s.c)*lau(o.c); m=n1+n2; r=[p[m]]+[2*p[m+k] for k in range(1,m+1)]; e=arb(0)
        if s.e>0 or o.e>0: e=up(s.norm(False)*o.e+o.norm(False)*s.e+s.e*o.e)
        return P1(r,e).tr()
    def tr(s):
        """cut at degree N, round coefficients to midpoints; everything dropped goes to e"""
        N=G['N']; ch=G['ch']; c=s.c; k=[v.mid() for v in c[:N+1]]; d=sum((abs(v)*h for v,h in zip(c[N+1:],ch[N+1:])),arb(0))+sum((abs(v-m)*h for v,m,h in zip(c,k,ch)),arb(0)); return P1(k,up(s.e+d))
def full(p,o):
    """exact product of exact polynomials (no truncation, no rounding to midpoints)"""
    assert not p.e>0 and not o.e>0; m=len(p.c)+len(o.c)-2; r=lau(p.c)*lau(o.c); return P1([r[m]]+[2*r[m+k] for k in range(1,m+1)])
def lebesgue(M):
    """upper bound of the Lebesgue constant of trigonometric interpolation at M (odd) equispaced nodes: |D(S-S_i)|/M <= min(1,1/(M|sin((S-S_i)/2)|))"""
    m=np.arange(1,(M-1)//2+1); return (1+2*np.minimum(1,1/(M*np.sin((2*m-1)*np.pi/(2*M)))).sum())*(1+1e-12)
def tint(c):
    n=len(c); R=[arb(0)]*(n+1); hb=fc.X.b/2
    for k,v in enumerate(c):
        if k==0: R[1]+=v
        elif k==1: R[2]+=v/4
        else: w=v/2; R[k+1]+=w/(k+1); R[k-1]-=w/(k-1)
    s=arb(0)
    for k in range(n,0,-1): s=s+(R[k] if k%2==0 else -R[k])
    R[0]=-s; return [v*hb for v in R]
def tdiv(F):
    """division by eta of a series vanishing at eta=0 (closed form of fc._div)"""
    n=len(F); Q=[None]*(n-1); s0=arb(0); s1=arb(0); f=2/fc.X.b
    for k in range(n-2,-1,-1): c=F[k+1] if (k+1)%2==0 else -F[k+1]; s0+=c; s1+=c*(k+1); v=(s1-s0*k)*f; v=v if k%2 else -v; Q[k]=2*v if k else v
    return Q
def tmul(c):
    n=len(c); R=list(c)+[arb(0)]; h=fc.X.b/2
    for k,v in enumerate(c):
        if k==0: R[1]+=v
        else: R[k-1]+=v/2; R[k+1]+=v/2
    return [v*h for v in R]
def eta_(p): return P1(tmul(p.c),up(p.e*fc.X.etamax)).tr()
def avg_(p,m=0):
    c=p.c
    for _ in range(m): c=tmul(c)
    c=tint(c)
    for _ in range(m+1): c=tdiv(c)
    return P1(c,up(p.e/(m+1)))
def der(p):
    assert not p.e>0; n=len(p.c)-1; s=[arb(0)]*(n+3); c=2/fc.X.b
    for k in range(n-1,-1,-1): s[k]=s[k+2]+p.c[k+1]*(2*(k+1))
    return P1([s[0]*c/2]+[v*c for v in s[1:n]])
def at0(p): return sum((c if n%2==0 else -c for n,c in enumerate(p.c)),arb(0))
def at1(p): return sum((c*t for c,t in zip(p.c,G['T1'])),arb(0))
def val(p):
    V=G['V']; n=V.nrows(); c=p.c[:n]; return arb_mat([c+[arb(0)]*(n-len(c))])*V                      # values at the nodes; only used to construct approximants, so dropping high degrees is harmless
def itp(v): c=arb_mat([v])*G['W']; return [c[0,n].mid() for n in range(c.ncols())]
def quot(num,den,M): u,v=val(num),val(den); p=P1(itp([u[0,i]/v[0,i] for i in range(u.ncols())])); p.e=up(M*(num-den*p).norm()); return p
def inv(f): v=val(f); p=P1(itp([1/v[0,k] for k in range(v.ncols())])); d=(P1([arb(1)])-f*p).norm(); assert d<arb(1)/2; p.e=up(p.norm()*d/(1-d)); return p
def expi(Gp):
    """exp(int_0^eta Gp), certified as in fc.expint"""
    I=eta_(avg_(Gp)); v=val(I); ga,gi=P1(itp([v[0,i].exp() for i in range(v.ncols())])),P1(itp([(-v[0,i]).exp() for i in range(v.ncols())])); d1,d2=abs(at0(ga)-1),abs(at0(gi)-1); r1,r2=(der(ga)-ga*Gp).norm(),(der(gi)+gi*Gp).norm(); P=M=I.norm().exp(); em=fc.X.etamax
    for _ in range(4): e1,e2=d1+em*r1*M,d2+em*r2*P; assert e1<arb(1)/2 and e2<arb(1)/2; P,M=[up(min(x,y,key=lambda t:float(t.mid()))) for x,y in((P,ga.norm()/(1-e1)),(M,gi.norm()/(1-e2)))]
    ga.e=up(P*(d1+em*r1*M)); return ga
def init(fn,semi,N,prec):
    b,mu,q,H=cb.approx(fn,semi,prec); pi=arb.pi(); n1=N+1; cs=[(pi*k/(2*n1)).cos() for k in range(4*n1)]; T=max(q.N,H.N)+N+8; sg=lambda n:-1 if n%2 else 1
    G.update(N=N,mu=mu,q=q,H=H,qS=q.dS(),HS=H.dS(),ch=coshn(3*T,fc.X.rho1),T1=chebT(T,2/fc.X.b-1)); G['V']=arb_mat([[cs[(n*(2*i+1))%(4*n1)]*sg(n) for i in range(n1)] for n in range(N+9)]); G['W']=arb_mat([[cs[(n*(2*i+1))%(4*n1)]*sg(n)*(1 if n==0 else 2)/n1 for n in range(n1)] for i in range(n1)])
def slice_(F,S):
    js=[F.par+2*k for k in range(F.K+1)]; c=[(S*j/2).cos()*(2 if j else 1) for j in js]; s=[(S*j/2).sin()*(2 if j else 1) for j in js]; return P1([sum((F.a[k,n].real*c[k]-F.a[k,n].imag*s[k] for k in range(F.K+1)),arb(0)) for n in range(F.N+1)])
def functions(S,residual=False):
    """dict of the background functions at the real time S (formulas: see certify_background.py)"""
    q,H=slice_(G['q'],S),slice_(G['H'],S); mu=G['mu']; B=2*at0(q); a0=avg_(q); i0=inv(a0); I2=up(i0.norm()**2); He=der(H)                # q,H,a0,He are exact polynomials (balls)
    a2=full(a0,a0); ph=quot(avg_(a0*He,1),a2,I2); Ps=eta_(a0*ph); gq_=a0*q; g=expi(eta_(ph)*gq_*ph); gq=g*q; ka=quot(eta_(avg_((a2*ph)*ph*gq,2)),a2.sc(2),up(I2/2)); k1=at1(ka); f=dict(q=q,H=H,i0=i0,a0=a0,phx=ph,Psi=Ps,g=g,gq=gq,kap=ka,k1=k1,B=B,I2=I2)
    if residual: qS,HS=slice_(G['qS'],S),slice_(G['HS'],S); f['rq']=qS+(P1(tmul(der(q).c))-der(q)).sc(mu)+((ka-P1([k1],ka.e))*q).sc(mu*B); f['rH']=HS+(P1(tmul(der(H).c))-der(H)).sc(mu)-(ka*Ps).sc(mu*B)
    else: iq=inv(q); f['psx']=He*iq-ph
    return f
