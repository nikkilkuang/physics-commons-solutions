# class F: dim W, choice of the N_j, coordinate independence of (B), m under coordinate changes
import sympy as sp, random
x,y=sp.symbols('x y')
random.seed(1)
def degmon(comp,a,b): return a+2*b-(1 if comp==0 else 2)
mon2=[(comp,a,b) for comp in (0,1) for a in range(6) for b in range(4) if degmon(comp,a,b)<=2]
def j(F):
    p=[sp.Poly(sp.expand(F[0]),x,y),sp.Poly(sp.expand(F[1]),x,y)]
    return sp.Matrix([p[c].coeff_monomial(x**a*y**b) for c,a,b in mon2])
def bracket(A,B):
    # [A,B] = DB.A - DA.B
    return [sp.expand(sp.diff(B[i],x)*A[0]+sp.diff(B[i],y)*A[1]-sp.diff(A[i],x)*B[0]-sp.diff(A[i],y)*B[1]) for i in range(2)]
def vstar(c,l):
    f=[y-ci*x**2 for ci in c]
    P=sum(l[i]*f[(i+1)%3]*f[(i+2)%3] for i in range(3))
    Q=2*x*sum(c[i]*l[i]*f[(i+1)%3]*f[(i+2)%3] for i in range(3))
    return [sp.expand(P),sp.expand(Q)]
def higher(n=4,m=6):
    F=[0,0]
    for comp in (0,1):
        for a in range(9):
            for b in range(5):
                if n<=degmon(comp,a,b)<=m: F[comp]+=sp.Rational(random.randint(-9,9),7)*x**a*y**b
    return F
def push(F,M):
    # linear change (x',y')=M(x,y)
    Mi=M.inv(); X=Mi*sp.Matrix([x,y])
    G=[Fi.subs({x:X[0],y:X[1]},simultaneous=True) if hasattr(Fi,'subs') else Fi for Fi in map(sp.sympify,F)]
    R=M*sp.Matrix(G)
    return [sp.expand(R[0]),sp.expand(R[1])]
ex=[[1,0],[0,x],[0,1]]
for trial in range(4):
    c=sorted(random.sample(range(-5,6),3)); l=[sp.Rational(random.randint(1,9),random.randint(1,4)) for _ in range(3)]
    v0=vstar(c,l); h=higher(); v0=[sp.expand(v0[0]+h[0]),sp.expand(v0[1]+h[1])]
    W=sp.Matrix.hstack(*[j(bracket(e,v0)) for e in ex])
    print('c',c,'l',l,'rank W',W.rank())
    # choose 3 monomials so that projection of W on them is bijective, one of degree 1 and two of degree 2
    from itertools import combinations
    good=[S for S in combinations(range(15),3) if W.extract(list(S),[0,1,2]).det()!=0]
    pat=set(tuple(sorted(degmon(*mon2[i]) for i in S)) for S in good)
    print('  admissible triples',len(good),'degree patterns',pat)
    # random family derivative A (12 random degree<=2... plus higher) and (B)
    A=[]
    for k in range(12):
        F=[0,0]
        for (comp,a,b) in mon2: F[comp]+=random.randint(-3,3)*x**a*y**b
        hh=higher(3,5); A.append([sp.expand(F[0]+hh[0]),sp.expand(F[1]+hh[1])])
    B=sp.Matrix.hstack(*[j(a) for a in A],W)
    print('  det(B) =',sp.nsimplify(B.det()))
    # change of linear coordinates preserving (A): x'=a x+e y, y'=b y
    M=sp.Matrix([[sp.Rational(random.randint(1,5),3),random.randint(-4,4)],[0,sp.Rational(random.choice([-3,-2,-1,1,2,3]),2)]])
    v1=push(v0,M)
    # check form (A)
    lowdeg=j(v1)
    a,b=M[0,0],M[1,1]
    c1=[b/a**2*ci for ci in c]; ll=[a/b**2*li for li in l]
    vs=vstar(c1,ll)
    diff=[sp.Poly(sp.expand(v1[i]-vs[i]),x,y) for i in range(2)]
    mind=min([degmon(i,*m) for i in range(2) for m,co in diff[i].terms() if co!=0] or [99])
    print('  M',M.tolist(),' j(v1)=0:',lowdeg==sp.zeros(15,1),' min degree of v1-v*[c1,l1]:',mind)
    B1=sp.Matrix.hstack(*[j(push(a_,M)) for a_ in A],*[j(bracket(e,v1)) for e in ex])
    print('  det(B) in new coordinates =',sp.nsimplify(B1.det()),' ratio',sp.nsimplify(B1.det()/B.det()))
