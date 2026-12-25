"""Rational a (Theorem 3): which rational 0<a<1 are exceptional?  (1.2) needs [m(Y-1)]^2*12(1+2a)/9 = square of a rational number; so if 12(1+2a) is not a rational square, Y=1 and there is no resonance.
 Otherwise beta=sqrt(4(1+2a)/3) is rational and (1.2) is equivalent, for m in Z\\{0} of either sign, to
     (Y-(3/2)beta m+(3a+1)/2)(Y+beta m/2-(1-a)/2) = -(3a+1)(1-a)/4 ,   Y=m^2-a l(l+1).
 Times D^2 (D common denominator) this is a factorisation of a fixed integer: finitely many cases, all listed here.  Exact integer arithmetic.   usage: check_rational.py [qmax]"""
import sys
from math import gcd,isqrt,lcm
from fractions import Fraction as F
Q=int(sys.argv[1]) if len(sys.argv)>1 else 1500
def root(x):
    n,d=isqrt(x.numerator),isqrt(x.denominator); return F(n,d) if n*n==x.numerator and d*d==x.denominator else None
def divs(n):
    n=abs(n); r=[1]; p=2
    while n>1:
        if p*p>n: p=n
        e=0
        while n%p==0: n//=p; e+=1
        if e: r=[x*p**i for x in r for i in range(e+1)]
        p+=1
    return r
def res(a,b):
    """all (m,l), m>=1,l>=1 with (1.2)"""
    D=lcm(2*a.denominator,2*b.denominator); R=-(3*a+1)*(1-a)/4*D*D; assert R.denominator==1; R=R.numerator; S=set()
    for u in divs(R):
        for u in (u,-u):
            A,B=F(u,D),F(R//u,D)           # A=Y-(3/2) b m+(3a+1)/2 , B=Y+b m/2-(1-a)/2 ; B-A=2bm-(a+1)
            m=(B-A+a+1)/(2*b)
            if m.denominator>1 or m==0: continue
            m=m.numerator; L=(m*m-(B-b*m/2+(1-a)/2))/a
            if L.denominator>1 or L<2: continue
            l=(isqrt(4*L.numerator+1)-1)//2
            if l*(l+1)==L: S.add((abs(m),l))
    return sorted(S)
def brute(a,M=60,LL=200):
    S=set()
    for m in range(1,M+1):
        for l in range(1,LL+1):
            Y=m*m-a*l*(l+1)
            if (Y*(Y+2*a)-(1+2*a)*m*m)**2==F(4,3)*(1+2*a)*m*m*(Y-1)**2: S.add((m,l))
    return sorted(S)
ok=True; small=[]; exc=[]; n=0
for q in range(2,Q+1):
    for p in range(1,q):
        if gcd(p,q)>1: continue
        t=12*q*(q+2*p)
        if isqrt(t)**2!=t: continue
        a=F(p,q); b=root(4*(1+2*a)/3); n+=1; r=res(a,b)
        if q<=40: small.append((str(a),r)); ok&=brute(a)==r
        if r: exc.append((str(a),r))
ok&=brute(F(1,3),25,80)==[] and brute(F(1,5),25,80)==[]
print('denominator <=40, 12(1+2a) a square:',small); print('denominator <=%d: %d numbers with rational beta; exceptional:'%(Q,n),exc)
ok&=[x[0] for x in small]==['1/6','13/24','1/25','11/27','11/32'] and [x[0] for x in small if x[1]]==['1/6'] and (Q!=1500 or [x[0] for x in exc]==['1/6','1/96','1/361'])
print('PASS' if ok else 'FAIL'); sys.exit(not ok)
