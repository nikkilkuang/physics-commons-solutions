# Own recomputation of the closed formulas quoted in section 6 / README. Imports nothing of the author.
from fractions import Fraction as Fr
from itertools import product
from math import log
import mpmath as mp
mp.mp.dps = 40

# ---- values of m, A1/A2
def A(l):
    l1,l2,l3 = [mp.mpf(a.numerator)/a.denominator for a in l]
    return mp.log(l3**2/(l1*l2)), mp.log(l1**2/(l2*l3))
for name,l in (("(3,1,4)",(Fr(3),Fr(1),Fr(4))),("(3/2,1,17/10)",(Fr(3,2),Fr(1),Fr(17,10))),("(3,1,3)",(Fr(3),Fr(1),Fr(3))),("(4,1,3)",(Fr(4),Fr(1),Fr(3)))):
    a1,a2 = A(l)
    inL = l[2]**2>l[0]*l[1] and l[0]**2>l[1]*l[2]
    print("l=%s in Lambda: %s  l3^2=%s l1l2=%s l1^2=%s l2l3=%s  A1=%s A2=%s A1/A2=%s m=%s"%(name,inL,l[2]**2,l[0]*l[1],l[0]**2,l[1]*l[2],mp.nstr(a1,10),mp.nstr(a2,10),mp.nstr(a1/a2,10),mp.nstr(abs(mp.log(a1/a2)),14)))

# ---- polynomials as dicts (a,b)->coefficient, exact rationals
def add(*ps):
    r={}
    for p in ps:
        for k,v in p.items(): r[k]=r.get(k,Fr(0))+v
    return {k:v for k,v in r.items() if v!=0}
def mul(p,q):
    r={}
    for (a,b),u in p.items():
        for (c,d),v in q.items(): r[(a+c,b+d)]=r.get((a+c,b+d),Fr(0))+u*v
    return {k:v for k,v in r.items() if v!=0}
def sc(s,p): return {k:Fr(s)*v for k,v in p.items() if Fr(s)*v!=0}
def dx(p): return {(a-1,b):a*v for (a,b),v in p.items() if a}
def dy(p): return {(a,b-1):b*v for (a,b),v in p.items() if b}
def vstar(c,l):
    f=[{(0,1):Fr(1),(2,0):-Fr(ci)} for ci in c]; P={};Q={}
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]; pr=sc(l[i],mul(f[j],f[k])); P=add(P,pr); Q=add(Q,mul({(1,0):2*Fr(c[i])},pr))
    return P,Q
c=(0,1,3); l=(3,1,4)
P,Q=vstar(c,l)
print("v* : P*=",{k:str(v) for k,v in P.items()}," Q*=",{k:str(v) for k,v in Q.items()})
assert P=={(0,2):8,(2,1):-19,(4,0):9} and Q=={(1,2):26,(3,1):-30}
print("section 6.3 display of v* confirmed")

# ---- condition (B): 15x15 determinant, own ordering: d/dx monomials then d/dy monomials by increasing degree
MX=sorted([(a,b) for a in range(5) for b in range(3) if a+2*b-1<=2],key=lambda m:(m[0]+2*m[1],m)); MY=sorted([(a,b) for a in range(6) for b in range(4) if a+2*b-2<=2],key=lambda m:(m[0]+2*m[1],m))
print("number of monomial fields of degree<=2:",len(MX),"+",len(MY),"=",len(MX)+len(MY))
basis=[('x',m) for m in MX]+[('y',m) for m in MY]
def j(v): return [v[0 if s=='x' else 1].get(m,Fr(0)) for s,m in basis]
def lie(w,v):   # [w,v]=Dv.w-Dw.v
    return (add(mul(dx(v[0]),w[0]),mul(dy(v[0]),w[1]),sc(-1,mul(dx(w[0]),v[0])),sc(-1,mul(dy(w[0]),v[1]))),
            add(mul(dx(v[1]),w[0]),mul(dy(v[1]),w[1]),sc(-1,mul(dx(w[1]),v[0])),sc(-1,mul(dy(w[1]),v[1]))))
one={(0,0):Fr(1)}
B=[j(lie(w,(P,Q))) for w in ((one,{}),({}, {(1,0):Fr(1)}),({},one))]
# parameters of 6.3: a1 d_x, a2 x d_x, a3 y d_x ; a4 1, a5 x, a6 x^2, a7 x^3, a8 x^4, a9 y, a10 xy, a11 x^2y, a12 y^2 (d_y)
par=[('x',(0,0)),('x',(1,0)),('x',(0,1)),('y',(0,0)),('y',(1,0)),('y',(2,0)),('y',(3,0)),('y',(4,0)),('y',(0,1)),('y',(1,1)),('y',(2,1)),('y',(0,2))]
rows=[[Fr(int(basis[k]==p)) for k in range(15)] for p in par]+B
def det(M):
    M=[r[:] for r in M]; n=len(M); d=Fr(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return Fr(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            if f: M[r]=[u-f*w for u,w in zip(M[r],M[i])]
    return d
print("det of the 15x15 matrix of (B) in my ordering:",det(rows))
omitted=[k for k in range(15) if basis[k] not in par]; print("omitted monomials:",[basis[k] for k in omitted]," 3x3 minor of the brackets on them:",det([[r[k] for k in omitted] for r in B]))
