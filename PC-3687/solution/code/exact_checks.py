"""Exact (rational) checks. M_I: R_n(t)=[(n+1/2)(t+1/2)+1] n a_n(t)-b_n(t), sum a_n v^n=((1-v/4)/(1-v))^t, b_n=(3/4)[v^(n-1)] of the same/(1-v/4).
M_II: R_n(t)=(n+1/2)(t+1/2)[(t)_n/(n-1)!+(-1)^n/4]-kappa_n/100, kappa_n=L_{n-1}^{(5/2)}(1)."""
from fractions import Fraction as Fr
import sympy as sp
NM=40; q=Fr(1,4)
def mul(p,r):
    o=[Fr(0)]*(len(p)+len(r)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(r): o[i+j]+=a*b
    return o
def add(p,r,c=1): n=max(len(p),len(r)); return [(p[i] if i<len(p) else 0)+c*(r[i] if i<len(r) else 0) for i in range(n)]
# h'=t h (3/4)/((1-v)(1-v/4)) => n a_n = (3/4) t sum_j e_j a_{n-1-j}, e_j=[v^j]1/((1-v)(1-v/4))=(1-4^{-j-1})/(3/4)
a=[[Fr(1)]]
for n in range(1,NM+1):
    s=[Fr(0)]
    for j in range(n): s=add(s,a[n-1-j],(1-q**(j+1)))
    a.append([Fr(0)]+[c/n for c in s])
b=[None]+[ [Fr(3,4)*c for c in  __import__('functools').reduce(lambda x,y:add(x,y),[[q**(n-1-j)*c for c in a[j]] for j in range(n)])] for n in range(1,NM+1)]
RI=[None]+[add(mul([Fr(2*n+1,4)+1,Fr(2*n+1,2)],[n*c for c in a[n]]),b[n],-1) for n in range(1,NM+1)]
kap=[None,Fr(1),Fr(5,2)]
for m in range(1,3000):          # (m+1)L_{m+1}=(2m+1+al-x)L_m-(m+al)L_{m-1}, al=5/2,x=1
    kap.append(((2*m+Fr(5,2))*kap[m+1]-(m+Fr(5,2))*kap[m])/(m+1)) if m<=60 else None
import flint
flint.ctx.prec=8000   # the forward recurrence loses about 1.3 bits per step in ball arithmetic
K=[None,flint.arb(1),flint.arb(5)/2]
for m in range(1,3000): K.append(((2*m+flint.arb(5)/2)*K[m+1]-(m+flint.arb(5)/2)*K[m])/(m+1))
def rising(n):
    p=[Fr(1)]
    for i in range(n): p=mul(p,[Fr(i),Fr(1)])
    return p
def fact(n): return 1 if n<2 else n*fact(n-1)
RII=[None]
for n in range(1,NM+1):
    p=[c/fact(n-1) for c in rising(n)]; p[0]+=Fr((-1)**n,4); p=mul([Fr(2*n+1,4),Fr(2*n+1,2)],p); p[0]-=kap[n]/100; RII.append(p)
def shift(p,h):
    o=[Fr(0)]
    for c in reversed(p): o=add(mul(o,[h,Fr(1)]),[c])
    return o[:len(p)]
def deg(p): return max(i for i,c in enumerate(p) if c!=0)
if __name__=="__main__":
    for nm,R in (("M_I",RI),("M_II",RII)):
        print(nm,"degree of R_n = n+1 for n<=%d:"%NM,all(deg(R[n])==n+1 for n in range(1,NM+1)),"; all coefficients of R_n(1/2+x) > 0:",all(all(c>0 for c in shift(R[n],Fr(1,2))[:n+2]) for n in range(1,NM+1)),"; min R_n(1/2):",min(float(shift(R[n],Fr(1,2))[0]) for n in range(1,NM+1)))
    x=sp.symbols('t'); P=lambda p: sum(sp.Rational(c.numerator,c.denominator)*x**i for i,c in enumerate(p))
    print("M_I : R_1 =",sp.factor(P(RI[1])),"; R_2 =",sp.factor(P(RI[2])),"; resultant =",sp.resultant(P(RI[1]),P(RI[2]),x))
    print("M_II: R_1 =",sp.expand(P(RII[1])),"; R_2 =",sp.expand(P(RII[2])),"; resultant =",sp.resultant(P(RII[1]),P(RII[2]),x))
    print("R_n^I(1/2) >= b_n(1/2)/4:",all(shift(RI[n],Fr(1,2))[0]>=shift(b[n],Fr(1,2))[0]/4>0 for n in range(1,NM+1)))
    r=[(abs(K[n])/flint.arb(n)**(flint.arb(5)/4)) for n in range(1,3001)]; mx=max(float(v.abs_upper()) for v in r[1:])
    print("max |kappa_n|/n^(5/4), 2<=n<=3000 (ball arithmetic):",mx,"at n =",2+[float(v.mid()) for v in r[1:]].index(max(float(v.mid()) for v in r[1:])),"; kappa_1..5 =",[str(kap[i]) for i in range(1,6)])
