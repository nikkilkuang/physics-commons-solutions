"""Exact series engine: elements of Q[eta][[rho]] rho^m, truncated.  l=1.
Toric Kähler data in the (psi,phi) basis: moment maps X1=rho, X2=rho*eta;  a=b=A^2 (NH base F=rho^2, G=a(1-eta^2)).
"""
from flint import fmpq_poly as Pz, fmpq as Q
ZERO=Pz([0]); ONE=Pz([1]); ETA=Pz([0,1]); W=Pz([1,0,-1])   # W=1-eta^2
class S:
    __slots__=('v','c')                       # sum_{i} c[i] rho^{v+i}, known up to order v+len(c)-1
    def __init__(s,v,c): s.v=v; s.c=c
    def top(s): return s.v+len(s.c)           # first unknown order
    def __add__(s,o):
        if not isinstance(o,S): o=const(o,s.top())
        t=min(s.top(),o.top()); v=min(s.v,o.v)
        return S(v,[s[i]+o[i] for i in range(v,t)])
    def __getitem__(s,i):
        j=i-s.v
        return s.c[j] if 0<=j<len(s.c) else ZERO
    def __neg__(s): return S(s.v,[-x for x in s.c])
    def __sub__(s,o): return s+(-o)
    def __mul__(s,o):
        if not isinstance(o,S): return S(s.v,[x*o for x in s.c])
        n=min(len(s.c),len(o.c)); r=[ZERO]*n
        A=[(i,x) for i,x in enumerate(s.c[:n]) if x!=0]; B=[(i,x) for i,x in enumerate(o.c[:n]) if x!=0]
        for i,x in A:
            for j,y in B:
                if i+j>=n: break
                r[i+j]=r[i+j]+x*y
        return S(s.v+o.v,r)
    __rmul__=__mul__
    def d2(s): return S(s.v-1,[x.derivative() for x in s.c])                       # (1/rho) d_eta
    def d1(s): return S(s.v-1,[x*(s.v+i)-ETA*x.derivative() for i,x in enumerate(s.c)])   # d_rho-(eta/rho) d_eta
    def drho(s): return S(s.v-1,[x*(s.v+i) for i,x in enumerate(s.c)])
    def deta(s): return S(s.v,[x.derivative() for x in s.c])
    def strip(s):
        c=list(s.c); v=s.v
        while c and c[0]==0: c.pop(0); v+=1
        return S(v,c)
    def ev(s,rho,eta):
        r=0
        for i,x in enumerate(s.c):
            t=0
            for co in reversed(x.coeffs()): t=t*eta+type(rho)(int(co.p))/type(rho)(int(co.q))
            r+=t*rho**(s.v+i)
        return r
def const(q,top):  # constant (poly or number) known to order 'top'
    p=q if isinstance(q,Pz) else Pz([Q(q) if not isinstance(q,Q) else q])
    return S(0,[p]+[ZERO]*(max(top,1)-1))
def inv_unit(s):   # inverse of a series whose leading coefficient is a nonzero CONSTANT polynomial
    n=len(s.c); a0=s.c[0]; assert a0.degree()==0 and a0!=0
    ia=1/a0.coeffs()[0]; r=[Pz([ia])]
    for k in range(1,n):
        t=ZERO
        for j in range(1,k+1):
            if s.c[j]!=0: t=t+s.c[j]*r[k-j]
        r.append(-t*ia)
    return S(-s.v,r)
def geometry(a,qs,nmax):
    """qs: dict n->poly for w=sum rho^n q_n ; returns dict of geometric series with nmax terms of relative accuracy"""
    n=nmax
    w=S(2,[qs.get(i,ZERO) for i in range(2,2+n)])
    w1,w2=w.d1(),w.d2(); H=[[w1.d1(),w1.d2()],[w1.d2(),w2.d2()]]
    pad=lambda v,p: S(v,[p]+[ZERO]*(n))
    G0=[[pad(1,ONE),pad(1,ETA)],[pad(1,ETA),pad(1,ETA*ETA+W*a)]]
    mm=lambda A,B:[[A[i][0]*B[0][j]+A[i][1]*B[1][j] for j in range(2)] for i in range(2)]
    B=mm(H,G0)                                       # starts at rho^1
    one=const(1,n+1)
    X=[[one+B[0][0],B[0][1]],[B[1][0],one+B[1][1]]]
    det=X[0][0]*X[1][1]-X[0][1]*X[1][0]
    di=inv_unit(det.strip() if det.v<0 else det)
    adj=[[X[1][1],-X[0][1]],[-X[1][0],X[0][0]]]
    G=mm(G0,adj); G=[[G[i][j]*di for j in range(2)] for i in range(2)]
    d=lambda i,u: u.d1() if i==0 else u.d2()
    P=[(d(0,G[i][0])+d(1,G[i][1]))*Q(-1,2) for i in range(2)]
    M=[[d(i,P[j]) for j in range(2)] for i in range(2)]                 # M[i][j]=d^i P_j
    R=(M[0][0]+M[1][1])*2
    Ric=[[G[j][0]*M[0][i]+G[j][1]*M[1][i] for j in range(2)] for i in range(2)]
    def divgrad(A,u):
        g=[d(0,u),d(1,u)]
        return d(0,A[0][0]*g[0]+A[0][1]*g[1])+d(1,A[1][0]*g[0]+A[1][1]*g[1])
    lam=divgrad(G,R)*Q(1,2)-(M[0][0]*M[1][1]-M[0][1]*M[1][0])*Q(8,3)
    E=divgrad(G,lam)+divgrad(Ric,R)
    detG0=S(2,[W*a]+[ZERO]*n)                        # det G = detG0/det
    return dict(w=w,G=G,P=P,M=M,R=R,Ric=Ric,lam=lam,E=E,detfac=di,H=H,detG_over_W=S(2,[Pz([a])]+[ZERO]*n)*di)
def ceig(N,K,a):
    M=Q(N-1)**2; Y=M-a*K
    return Y**4/2-(4*a+5)/3*Y**3-(20*K*a**2+10*K*a-16*a-11)/6*Y**2+(2*a+1)*(7*K*a-2)/3*Y+K*a*(2*a+1)*(6*K*a**2+3*K*a-4)/6
_leg=[ONE,ETA]
def leg(k):
    while len(_leg)<=k:
        n=len(_leg)-1; _leg.append((ETA*_leg[n]*(2*n+1)-_leg[n-1]*n)*Q(1,n+1))
    return _leg[k]
def to_leg(p):
    c={}; 
    while p!=0:
        k=p.degree(); l=leg(k); x=p.coeffs()[k]/l.coeffs()[k]; c[k]=x; p=p-l*x
    return c
def solve(a,q2,nmax,verbose=False,extra=None):
    """recursive solution; q2 polynomial for n=2; extra: dict n->poly in kernel at higher resonances"""
    qs={2:q2}; res={}
    for n in range(3,nmax+1):
        geo=geometry(a,qs,n)            # need E at order rho^{n-4}; leading E order is rho^{-3}
        F=geo['E'][n-4]
        c=to_leg(F); q=ZERO; mn=None
        for k,x in c.items():
            ev=ceig(n,Q(k*(k+1)),a)
            if ev==0:
                assert x==0,('obstruction',n,k,x); continue
            q=q-leg(k)*(x/ev)
        if extra and n in extra: q=q+extra[n]
        qs[n]=q
        if verbose: print(n,'deg',q.degree(),flush=True)
    return qs
