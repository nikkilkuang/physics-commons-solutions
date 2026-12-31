import sympy as sp
x,y,c,d,t,xs=sp.symbols('x y c d t xs')
c1,c2,c3,l1,l2,l3,s0,s1,s2=sp.symbols('c1 c2 c3 l1 l2 l3 s0 s1 s2')
C=[c1,c2,c3]; Lam=[l1,l2,l3]
def prod(it):
    p=sp.Integer(1)
    for q in it: p*=q
    return p
G=sum(Lam[i]*prod(c-C[j] for j in range(3) if j!=i) for i in range(3))
H=2*sum(C[i]*Lam[i]*prod(c-C[j] for j in range(3) if j!=i) for i in range(3))
S=s2+s1*c+s0*c**2
z=x*(x-d)
def hom(q):  # z^2 q(y/z) as polynomial
    q=sp.Poly(sp.expand(q),c); return sp.expand(sum(co*y**k*z**(2-k) for (k,),co in q.terms()))
Pt=hom(G); Qt=sp.expand(hom(S)+x*hom(H))
Pq=sp.expand(Pt.subs(x,d+xs).subs({xs:t*xs,y:t*y},simultaneous=True)).coeff(t,2)
Qq=sp.expand(Qt.subs(x,d+xs).subs({xs:t*xs,y:t*y},simultaneous=True)).coeff(t,2)
print('quad at q', sp.expand(Pq.subs(y,c*d*xs)-d**2*xs**2*G)==0, sp.expand(Qq.subs(y,c*d*xs)-d**2*xs**2*(S+d*H))==0)
Pp=sp.expand(Pt.subs({x:t*x,y:t*y},simultaneous=True)).coeff(t,2)
Qp=sp.expand(Qt.subs({x:t*x,y:t*y},simultaneous=True)).coeff(t,2)
print('quad at p', sp.expand(Pp.subs(y,-c*d*x)-d**2*x**2*G)==0, sp.expand(Qp.subs(y,-c*d*x)-d**2*x**2*S)==0)
# degree-of-smallness of the coefficients below (2.3): coefficient of monomials of degree 3-w is O((d+|s|)^w)
a=[sp.symbols('a1_%d'%k) for k in range(4)]; b=[sp.symbols('b1_%d'%k) for k in range(4)]
A=[None,sp.symbols('A1'),sp.symbols('A2'),sp.symbols('A3')]
a2=s2+sum(A[k]*x**k for k in (1,2,3)); 
Bk=[None]+list(sp.symbols('B1 B2 B3')); b2=s1+sum(Bk[k]*x**k for k in (1,2,3))
P0=sp.expand(z**2*sum(a[k]*x**k for k in range(4))+z*y*sum(b[k]*x**k for k in range(4)))
Q0=sp.expand(z**2*a2+z*y*b2+y**2*s0)
eps=sp.symbols('eps')
def order(e):
    e=sp.expand(e.subs({d:eps*d,s0:eps*s0,s1:eps*s1,s2:eps*s2},simultaneous=True))
    if e==0: return 'zero'
    return min(m[0] for m in sp.Poly(e,eps).monoms())
for comp,name,n in ((P0,'P',1),(Q0,'Q',2)):
    for ax in range(6):
        for by in range(3):
            deg=ax+2*by-n
            if deg<=2:
                co=sp.Poly(comp,x,y).coeff_monomial(x**ax*y**by)
                o=order(co); w=3-deg
                print(name,'x^%d y^%d'%(ax,by),'w=',w,'order',o,'ok' if (o=='zero' or o>=w) else 'BAD')
