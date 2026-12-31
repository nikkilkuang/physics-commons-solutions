"""High precision Taylor integrator for x'=P(x,y), y'=Q(x,y), P in span of x^a y^b (a<=4,b<=2), Q (a<=5,b<=2) (gmpy2)."""
import gmpy2
from gmpy2 import mpfr
def setprec(bits): gmpy2.get_context().precision=bits
# monomials available as series products
MONS=[(0,0),(1,0),(2,0),(3,0),(4,0),(5,0),(0,1),(1,1),(2,1),(3,1),(0,2),(1,2)]
class Field:
    def __init__(s,P,Q):
        s.P={k:mpfr(v) for k,v in P.items() if v!=0}; s.Q={k:mpfr(v) for k,v in Q.items() if v!=0}
        for k in list(s.P)+list(s.Q): assert k in MONS,k
        used=set(s.P)|set(s.Q); s.used=used
    def __call__(s,x,y):
        f=lambda D: sum((c*x**a*y**b for (a,b),c in D.items()),mpfr(0))
        return f(s.P),f(s.Q)
    def jac(s,x,y):
        dx=lambda D: sum((c*a*x**(a-1)*y**b for (a,b),c in D.items() if a),mpfr(0))
        dy=lambda D: sum((c*b*x**a*y**(b-1) for (a,b),c in D.items() if b),mpfr(0))
        return dx(s.P),dy(s.P),dx(s.Q),dy(s.Q)
    def series(s,x0,y0,N,sg=1):
        X=[x0];Y=[y0]
        S={m:[] for m in MONS}
        def conv(A,B,k):
            t=mpfr(0)
            for i in range(k+1): t+=A[i]*B[k-i]
            return t
        P=list(s.P.items());Q=list(s.Q.items())
        S[(0,0)]=[mpfr(1)]+[mpfr(0)]*N
        for k in range(N):
            S[(1,0)]=X;S[(0,1)]=Y
            S[(2,0)].append(conv(X,X,k)); S[(3,0)].append(conv(S[(2,0)],X,k)); S[(4,0)].append(conv(S[(2,0)],S[(2,0)],k))
            S[(5,0)].append(conv(S[(4,0)],X,k)); S[(1,1)].append(conv(X,Y,k)); S[(2,1)].append(conv(S[(2,0)],Y,k))
            S[(3,1)].append(conv(S[(3,0)],Y,k)); S[(0,2)].append(conv(Y,Y,k)); S[(1,2)].append(conv(S[(0,2)],X,k))
            a=mpfr(0)
            for m,c in P: a+=c*S[m][k]
            b=mpfr(0)
            for m,c in Q: b+=c*S[m][k]
            X.append(sg*a/(k+1)); Y.append(sg*b/(k+1))
        return X,Y
def horner(A,h):
    t=mpfr(0)
    for a in reversed(A): t=t*h+a
    return t
def step(F,x,y,sg,N,tol):
    X,Y=F.series(x,y,N,sg)
    m1=max(abs(X[N]),abs(Y[N]));m2=max(abs(X[N-1]),abs(Y[N-1]))
    h=None
    for m,n in((m1,N),(m2,N-1)):
        if m>0:
            hh=gmpy2.exp(gmpy2.log(tol/m)/n)
            h=hh if h is None else min(h,hh)
    if h is None or h>mpfr(5): h=mpfr(5)
    return X,Y,h
def to_section(F,x,y,Xs,sg=1,N=40,tol=None,ywin=None,maxsteps=4000,first=True,box=50):
    """integrate (time direction sg) until x crosses one of the values in Xs={name:(X,ylo,yhi)}; returns list with first hit (name,y,dirsign,x,y at end)"""
    n=0
    while n<maxsteps:
        A,B,h=step(F,x,y,sg,N,tol)
        x1=horner(A,h);y1=horner(B,h)
        best=None
        for nm,(xs,ylo,yhi) in Xs.items():
            if (x-xs)*(x1-xs)<0 or x1==xs:
                lo,hi=mpfr(0),h
                # Newton with bisection safeguard
                dA=[k*A[k] for k in range(1,len(A))]
                t=h*(xs-x)/(x1-x)
                s0=x-xs
                for it in range(200):
                    f=horner(A,t)-xs
                    if f*s0>0: lo=t
                    else: hi=t
                    d=horner(dA,t)
                    tn=t-f/d if d!=0 else (lo+hi)/2
                    if not(lo<=tn<=hi): tn=(lo+hi)/2
                    if abs(tn-t)<=abs(h)*mpfr(2)**(-gmpy2.get_context().precision+12): t=tn;break
                    t=tn
                yy=horner(B,t)
                if ylo<yy<yhi and (best is None or t<best[0]): best=(t,nm,yy,1 if x1>x else -1)
        if best is not None: return best[1],best[2],best[3],x1,y1,n
        x,y=x1,y1;n+=1
        if abs(x)>box or abs(y)>box*20: return 'exit',y,0,x,y,n
    return 'max',y,0,x,y,n
