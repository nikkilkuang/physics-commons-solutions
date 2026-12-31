# Existence of a matched triple with 0<lambda<1, C>0 in each dimension (sharpness of Theorem C; Lambda_3 is not empty): Krawczyk test in Arb ball arithmetic.
# Unknowns x=(r1,r2,r3,lambda), equations A(r1)=A(r2)=A(r3), C(r1)=C(r2)=C(r3) with A(s), C(s) from Section 1.3.
# If K(X) = m - Y f(m) + (I - Y f'(X)) (X - m) lies in the interior of the box X (Y regular), then f has exactly one zero in X.
from flint import arb, arb_mat, ctx
ctx.prec=200
N=4; RAD=1e-20
class D1:                                         # value + gradient (forward differentiation)
    def __init__(s,v,g): s.v,s.g=v,g
    def __add__(a,b): b=up(b); return D1(a.v+b.v,[x+y for x,y in zip(a.g,b.g)])
    def __neg__(a): return D1(-a.v,[-x for x in a.g])
    def __sub__(a,b): return a+(-up(b))
    def __mul__(a,b): b=up(b); return D1(a.v*b.v,[a.v*y+b.v*x for x,y in zip(a.g,b.g)])
    def __truediv__(a,b):
        b=up(b); q=a.v/b.v; return D1(q,[(x-q*y)/b.v for x,y in zip(a.g,b.g)])
    __radd__=__add__; __rmul__=__mul__
    def __rsub__(a,b): return up(b)-a
    def __rtruediv__(a,b): return up(b)/a
def up(b): return b if isinstance(b,D1) else D1(arb(b),[arb(0)]*N)
def chain(a,f,df): return D1(f(a.v),[df(a.v)*x for x in a.g])
def b01(d,s):                                     # b_0(s), b_1(s)
    if d==2:
        J=lambda n,x: x.bessel_j(arb(n))
        return chain(s,lambda x:J(0,x),lambda x:-J(1,x)), chain(s,lambda x:J(1,x),lambda x:J(0,x)-J(1,x)/x)
    S=chain(s,lambda x:x.sin(),lambda x:x.cos()); C=chain(s,lambda x:x.cos(),lambda x:-x.sin()); return S/s,(S-s*C)/(s*s)
def AC(d,s,l):
    B0,B1=b01(d,s); d0=-(s*B1/B0); d1=s*B0/B1-(d-1); mu0=(d-2)+l*d0; mu1=(d-1)+l*d1; F=1/mu0; X=d*s/mu1
    A=chain(s,lambda x:x.log(),lambda x:1/x)-F if d==2 else s*(F-1)
    return A,(X-s)*(s if d==2 else s*s),mu0,mu1,B0,B1
def f(d,x):
    v=[D1(x[i],[arb(int(k==i)) for k in range(N)]) for i in range(N)]; a=[AC(d,v[i],v[3]) for i in range(3)]
    return [a[0][0]-a[1][0],a[0][0]-a[2][0],a[0][1]-a[1][1],a[0][1]-a[2][1]],a
mat=lambda q: arb_mat(N,N,[g for t in q for g in t.g]); col=lambda q: arb_mat(N,1,[t.v for t in q])
allok=True
for d,x0 in ((2,(1.65946979,4.7100691,8.08009997,0.230334625)),(3,(2.48086956,5.48684149,8.87020746,0.305846156))):
    x=[arb(t) for t in x0]
    for _ in range(8):
        q,_a=f(d,x); dx=mat(q).solve(col(q)); x=[(x[i]-dx[i,0]).mid() for i in range(N)]
    q,_a=f(d,x); Yi=mat(q).inv(); Y=arb_mat(N,N,[Yi[i,j].mid() for i in range(N) for j in range(N)])
    X=[arb(x[i],RAD) for i in range(N)]; qX,a=f(d,X); I=arb_mat(N,N,[int(i==j) for i in range(N) for j in range(N)])
    E=I-Y*mat(qX); K=E*arb_mat(N,1,[X[i]-x[i] for i in range(N)])-Y*col(q)          # K(X)-m
    contraction=max(float(sum((abs(E[i,j]).upper() for j in range(N)),arb(0)).upper()) for i in range(N))
    inside=all(abs(K[i,0])<arb(RAD)/2 for i in range(N))                            # contraction<1 also implies that Y is regular
    nonres=all(bool(t.v!=0) for s in a for t in s[2:]); lamok=bool(X[3]>0) and bool(X[3]<1); order=bool(X[0]<X[1]) and bool(X[1]<X[2]) and bool(X[0]>0); C=a[0][1].v
    ok=inside and contraction<1 and nonres and lamok and order and bool(C>0); allok&=ok
    print('d=%d: K(X) in the interior of X: %s (row-sum norm of I-Y f\'(X): %.1e); mu_0,mu_1,b_0,b_1 != 0: %s; 0<lambda<1: %s; r1<r2<r3: %s; C>0: %s'%(d,inside,contraction,nonres,lamok,order,bool(C>0)))
    print('     r = %s, lambda = %s, C = %s, A = %s'%(', '.join(t.str(16,radius=False) for t in x[:3]),x[3].str(16,radius=False),C.str(12,radius=False),a[0][0].v.str(12,radius=False)))
print('ALL OK' if allok else 'FAILED')
