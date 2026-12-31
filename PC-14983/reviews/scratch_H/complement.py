# 3.5 (2) / Lemma 10: omega=(omega_1,omega_2,omega_3) on the 4-dimensional space B_p (first row of A = 0) has a 1-dimensional kernel = tangent of the branch,
# so omega is injective on EVERY 3-dimensional complement of the tangent; a fixed complement stays a complement for nearby Qbar.
import sympy as sp
x,y,t=sp.symbols('x y t')
R=sp.Rational
def setup(l,c,h):
    # lines l_i = y + c_i x + h_i  (as at p, 2.5 (c)), field (3.1)
    L=[y+c[i]*x+h[i] for i in range(3)]
    P=sum(l[i]*sp.prod([L[j] for j in range(3) if j!=i])*sp.diff(L[i],y) for i in range(3))
    Q=sum(-l[i]*sp.prod([L[j] for j in range(3) if j!=i])*sp.diff(L[i],x) for i in range(3))
    return L,sp.expand(P),sp.expand(Q)
def omega(l,c,h,qd):
    # omega_k(qdot): restriction of (qhat+eta*qdot).grad(line through the two perturbed saddles) to that line = eta*omega_k*S_k+O(eta^2)
    L,P,Q=setup(l,c,h); eta=sp.Symbol('eta')
    V={}
    for (i,j) in ((0,1),(0,2),(1,2)):
        s=sp.solve([L[i],L[j]],[x,y],dict=True)[0]; v=(s[x],s[y])
        J=sp.Matrix([[sp.diff(P,x),sp.diff(P,y)],[sp.diff(Q,x),sp.diff(Q,y)]]).subs({x:v[0],y:v[1]})
        dv=-J.inv()*sp.Matrix([qd[0].subs({x:v[0],y:v[1]}),qd[1].subs({x:v[0],y:v[1]})])
        V[(i,j)]=(v,dv)
    out=[]
    for k in range(3):
        o=[ij for ij in V if k in ij]; (a,da),(b,db)=V[o[0]],V[o[1]]
        # line L_k^eta = y+(c_k+eta*m1)x+h_k+eta*m0 through both perturbed vertices
        m1,m0=sp.symbols('m1 m0')
        e=[da[1]+c[k]*da[0]+m1*a[0]+m0, db[1]+c[k]*db[0]+m1*b[0]+m0]
        s=sp.solve(e,[m1,m0],dict=True)[0]; m1v,m0v=s[m1],s[m0]
        # first order in eta of (qhat+eta qdot).grad L^eta on L^eta=0: param x -> y=-(c_k+eta m1)x-h_k-eta m0
        yy=-(c[k]+eta*m1v)*x-h[k]-eta*m0v
        F=((P+eta*qd[0])*(c[k]+eta*m1v)+(Q+eta*qd[1])).subs(y,yy)
        F1=sp.expand(sp.diff(F,eta).subs(eta,0))
        S=sp.expand((x-a[0])*(x-b[0]))
        w=sp.simplify(F1/S); assert not w.has(x), w
        out.append(w)
    return out
def Bp_point(l,c,h):
    # translate so that the critical point of P is at 0; return (A21,A22,b1,b2)
    L,P,Q=setup(l,c,h)
    s=sp.solve([sp.diff(P,x),sp.diff(P,y)],[x,y],dict=True)[0]
    h2=[h[i]+s[y]+c[i]*s[x] for i in range(3)]
    L,P,Q=setup(l,c,h2)
    pt=[sp.diff(Q,x).subs({x:0,y:0}),sp.diff(Q,y).subs({x:0,y:0}),P.subs({x:0,y:0}),Q.subs({x:0,y:0})]
    assert sp.diff(P,x).subs({x:0,y:0})==0 and sp.diff(P,y).subs({x:0,y:0})==0
    return h2,pt
basis=[(sp.Integer(0),x),(sp.Integer(0),y),(sp.Integer(1),sp.Integer(0)),(sp.Integer(0),sp.Integer(1))]
T0=None
for (l,c,h) in (((3,1,4),(-1,R(3,10),R(7,5)),(0,1,0)),((R(303,100),1,R(405,100)),(R(-101,100),R(29,100),R(141,100)),(0,1,0)),((R(3,2),1,R(17,10)),(-1,0,1),(0,-1,0)),((2,5,1),(-2,R(1,2),1),(1,0,0))):
    h2,pt=Bp_point(l,c,h)
    M=sp.Matrix([omega(l,c,h2,b) for b in basis]).T       # 3 x 4
    ker=M.nullspace(); tan=sp.Matrix([pt[0],pt[1],2*pt[2],2*pt[3]])
    print('l',l,'rank of omega on B_p:',M.rank(),'| kernel dim',len(ker),'| tangent (A,2b) in kernel:',sp.simplify(M*tan)==sp.zeros(3,1),'| tangent',[sp.N(v,4) for v in tan])
    # a fixed complement: the coordinate subspace of the first case with the largest tangent component removed
    if T0 is None:
        k=max(range(4),key=lambda i:abs(sp.N(tan[i]))); T0=k
    minor=M.extract([0,1,2],[i for i in range(4) if i!=T0]).det()
    print('    fixed complement = coordinates without no.',T0,': det of omega on it =',sp.N(minor,5),' tangent component',sp.N(tan[T0],4))
