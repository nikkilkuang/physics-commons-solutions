# rows 1,2,6,8 of the second table of 6.1, exact
import sympy as sp, itertools, random
x,y=sp.symbols('x y'); random.seed(2)
mons=[(a,b,k) for k in (0,1) for b in range(0,4) for a in range(0,7) if a+2*b-(1 if k==0 else 2)<=2]
deg=lambda m:m[0]+2*m[1]-(1 if m[2]==0 else 2)
print('number of monomial fields of degree<=2:',len(mons))
def bracket(u,v): # [u,v]=Dv u - Du v
    f=lambda w,i:w[i]
    return [sp.expand(sum(sp.diff(v[i],s)*u[j]-sp.diff(u[i],s)*v[j] for j,s in enumerate((x,y)))) for i in (0,1)]
def jv(w):
    P=[sp.Poly(w[0],x,y),sp.Poly(w[1],x,y)]
    return [P[m[2]].coeff_monomial(x**m[0]*y**m[1]) for m in mons]
bad=0
for t in range(12):
    c=sorted(random.sample(range(-5,6),3)); l=[sp.Rational(random.randint(1,9),random.randint(1,5)) for _ in range(3)]
    f=[y-ci*x**2 for ci in c]
    P=sp.expand(sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))); Q=sp.expand(2*x*sum(c[i]*l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
    vs=[P,Q]
    # higher terms of degree 4 (and 5) with random coefficients
    hi=[sum(random.randint(-9,9)*x**a*y**b for b in range(0,4) for a in range(0,9) if a+2*b-s in (4,5)) for s in (1,2)]
    v0=[P+hi[0],Q+hi[1]]
    gens=[[sp.Integer(1),sp.Integer(0)],[sp.Integer(0),x],[sp.Integer(0),sp.Integer(1)]]
    W0=sp.Matrix([jv(bracket(u,v0)) for u in gens]); Ws=sp.Matrix([jv(bracket(u,vs)) for u in gens])
    assert W0.rank()==3 and Ws.rank()==3
    i1=[i for i,m in enumerate(mons) if deg(m)==1]; i2=[i for i,m in enumerate(mons) if deg(m)==2]
    n=0
    for a in i1:
        for b1,b2 in itertools.combinations(i2,2):
            d0=W0[:,[a,b1,b2]].det(); ds=Ws[:,[a,b1,b2]].det()
            if (d0!=0)!=(ds!=0): bad+=1
            n+= d0!=0
    assert n>0
print('rank 3 for v_0 and v*; a triple (degrees 1,2,2) is complementary for v_0 iff it is for v*: exceptions =',bad)
# interpolation: 12 conditions zero 1-jet at (0,0),(1,0) + 3 second derivatives data e
A=sp.symbols('A0:15'); F=[0,0]
for a,m in zip(A,mons): F[m[2]]+=a*x**m[0]*y**m[1]
eqs=[]
for k in (0,1):
    for pt in ((0,0),(1,0)):
        s={x:pt[0],y:pt[1]}
        eqs+= [F[k].subs(s),sp.diff(F[k],x).subs(s),sp.diff(F[k],y).subs(s)]
s0=sp.diff(F[1],y,2).subs({x:0,y:0})/2; s1=-sp.diff(F[1],x,y).subs({x:0,y:0}); s2=sp.diff(F[1],x,2).subs({x:0,y:0})/2   # Q=z^2 a2+z y b2+y^2 B2, z=x(x-1)
eqs+=[s0,s1,s2]
print('rank of the 15 interpolation conditions:',sp.Matrix([[sp.diff(e,a) for a in A] for e in eqs]).rank())
