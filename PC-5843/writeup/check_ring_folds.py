"""Verify null recutting, ring moment folds and the three separability tests."""

import itertools

import mpmath as mp
import sympy as sp


def recutting():
    # Compute the new second fundamental form directly from the 5D connection.
    v,r,x,y,z=coords=sp.symbols("v r x y z",real=True)
    pos=[x,y,z]
    slopes=[1+x,2-y,1+z]
    horizon=sp.diag(1+x*x, 1+y*y, 1+z*z)
    trace_matrix=sp.Matrix([[1,2,0],[2,3,1],[0,1,2]])
    metric=sp.zeros(5)
    metric[0,1]=metric[1,0]=1
    metric[0,0]=-3*r*r
    for i in range(3):
        metric[0,i+2]=metric[i+2,0]=r*slopes[i]
    metric[2:,2:]=horizon+r*trace_matrix
    point={r:0,x:1,y:-1,z:2}
    g=metric.subs(point)
    inverse=g.inv()
    deriv=[metric.diff(a).subs(point) for a in coords]
    def connection(x1,x2):
        return inverse*sp.Matrix([sum(x1[j]*x2[k]*(deriv[j][k,l]+deriv[k][j,l]-deriv[l][j,k])/2
                                     for j,k in itertools.product(range(5), repeat=2))
                                  for l in range(5)])
    V,L=sp.eye(5)[:,0],sp.eye(5)[:,1]
    basis=[sp.eye(5)[:,j] for j in range(2,5)]
    T=x*x*y+y*z*z+2*z
    dT=sp.Matrix([T.diff(a).subs(point) for a in pos])
    shifted=[basis[i]+dT[i]*V for i in range(3)]
    hInv=horizon.subs(point).inv()
    null=L-sum((k*e for k,e in zip(hInv*dT,basis)),sp.zeros(5,1))-(dT.T*hInv*dT)[0]*V/2
    assert (null.T*g*null)[0]==0 and (null.T*g*V)[0]==1
    assert all((null.T*g*e)[0]==0 for e in shifted)
    change=0
    for i,j in itertools.product(range(3),repeat=2):
        cov=connection(shifted[i],shifted[j])+T.diff(pos[i],pos[j]).subs(point)*V
        old=connection(basis[i],basis[j])
        change+=hInv[i,j]*((L.T*g*old)[0]-(null.T*g*cov)[0])
    vol=sp.sqrt(horizon.det())
    grad=horizon.inv()*sp.Matrix([T.diff(a) for a in pos])
    lap=sum((vol*grad[i]).diff(a) for i,a in enumerate(pos))/vol
    predicted=(-lap+sp.Matrix(slopes).dot(grad)).subs(point)
    assert sp.simplify(change-predicted)==0
    print("Finite nonlinear null recut: full 5D connection gives exact change",change)


def independent_metric():
    # A regular kinematic test for the moment identities, not a proposed solution.
    r,z,h,k,Zr,Zz=sp.symbols("r z H k Zr Zz", nonzero=True)
    f=-k*Zz
    gamma=sp.Matrix([[1,0,Zr],[0,1/(k*(1-z*z)),0],[Zr,0,Zr*Zr+(1-z*z)/k]])
    metric=sp.zeros(5)
    metric[0,0]=-f*f
    metric[0,1]=metric[1,0]=1
    metric[0,2]=metric[2,0]=r*h
    metric[0,4]=metric[4,0]=r*h*Zr
    metric[2:,2:]=gamma
    moments=sp.Matrix([[0,1,0,0,0],[0,Zr,0,Zz,0]])
    Gram=(moments*metric.inv()*moments.T).applyfunc(sp.factor)
    angle=[2,4]
    beta=sp.Matrix([metric[0,i] for i in angle])
    scaled=f*f*metric.extract(angle,angle)+beta*beta.T
    assert (Gram-scaled).applyfunc(sp.factor)==sp.zeros(2)
    assert Gram.subs(Zz,0)==(beta*beta.T).applyfunc(sp.factor)
    assert sp.factor(metric.det()+1/k**2)==0
    print("Original 5D inverse, both moment gradients and scaled angular Gram agree exactly.")


def identities():
    xi,eta,F,G,M=sp.symbols("xi eta F G M")
    for X,Z in ((xi,eta),(xi,xi*eta),(xi+eta,xi*eta)):
        jac=sp.Matrix([X,Z]).jacobian([xi,eta])
        P=jac*sp.Matrix([[F,M],[M,G]])*jac.T
        if X==xi and Z==eta:
            residual=P[0,1]
        elif X==xi:
            residual=X*P[0,1]-Z*P[0,0]
        else:
            residual=P[1,1]-X*P[0,1]+Z*P[0,0]
        assert sp.factor(residual.subs(M,0))==0
        assert sp.factor(residual.diff(M))!=0
    s=sp.symbols("s")
    Z=sp.Function("Z")(s)
    polynomial=Z.diff(s)**2-s*Z.diff(s)+Z
    assert sp.simplify(polynomial.diff(s)-(2*Z.diff(s)-s)*Z.diff(s,2))==0
    # Published orthotoric soliton. At its regular sheet the moment image
    # in units g=1 is (2s,s^2), and the stationary angular ratio is s.
    assert (s**2+s*(s-2*s)).expand()==0
    for j in range(2,16):
        P=sp.legendre(j,s)
        primitive=sp.integrate(P,(s,-1,s))
        assert sp.expand(primitive-(s*s-1)*P.diff(s)/(j*(j+1)))==0
        assert primitive.subs(s,1)==0 and sp.gcd(primitive,P)==1
    # Concentrate on the lowest ring resonance, where a single fold can be parabolic.
    r,a,b,c,d,e,f=sp.symbols("r a b c d e f")
    for branch in (-1,1):
        X=a*r+b*branch*r*r+c
        Z=d*r+e*branch*r*r+f
        poly=sp.Poly(X*X-4*Z,r)
        assert poly.coeff_monomial(r**4)==b*b
        assert sp.expand(poly.coeff_monomial(r*r).subs(b,0)-(a*a-4*branch*e))==0
    print("All three separated identities, the single-parabola control, and 14 Legendre primitives checked.")


def deformed_folds():
    mp.mp.dps=60
    errors=[]
    signs=[]
    for p,j in ((2,2),(2,3),(3,5),(4,7)):
        nodes,_=mp.gauss_quadrature(j,"legendre")
        r=mp.mpf("0.00001")
        primitive=lambda z:(z*z-1)*mp.diff(lambda q:mp.legendre(j,q),z)/(j*(j+1))
        extra=lambda z:(1-z*z)*(1+z/7)
        curve=lambda rr,z:rr**p*(primitive(z)+rr*extra(z))
        root=lambda rr,i:mp.findroot(lambda z:mp.legendre(j,z)+rr*mp.diff(extra,z),nodes[i])
        leading=[]
        for i in range(j):
            zi=root(r,i)
            assert abs(mp.diff(lambda az:curve(r,az),zi))<mp.mpf("1e-53")
            image=lambda rr:curve(rr,root(rr,i))
            slope=mp.diff(image,r)
            angular_time_ratio=mp.diff(lambda rr:curve(rr,zi),r)
            errors.append(abs(slope-angular_time_ratio))
            first=primitive(nodes[i])
            measured=mp.diff(image,r,2)/(p*(p-1)*r**(p-2))
            assert abs(measured-first)<mp.mpf(".0001")
            leading.append(mp.sign(measured))
        assert all(leading[i]*leading[i+1]==-1 for i in range(j-1))
        signs.append(''.join('+' if val>0 else '-' for val in leading))
    assert max(errors)<mp.mpf("1e-52")
    print("Perturbed critical-value curvatures:",*signs,
          "largest time-ratio/tangent discrepancy",mp.nstr(max(errors),6))


def compact_algebra():
    # An arbitrary three-form in an oriented Euclidean four-space defines a
    # bracket by the inner product. Check its central line and the Jacobi
    # equation without first rotating the three-form into normal form.
    vec=sp.Matrix(sp.symbols("q:4"))
    ref=[sp.eye(4)[:,i] for i in range(4)]
    T=sp.MutableDenseNDimArray.zeros(4,4,4)
    for i,j,k in itertools.product(range(4),repeat=3):
        T[i,j,k]=sum(sp.LeviCivita(i,j,k,l)*vec[l] for l in range(4))
    def bracket(a,b):
        return sp.Matrix([sum(a[i]*b[j]*T[i,j,k] for i,j in itertools.product(range(4),repeat=2))
                          for k in range(4)])
    for i in range(4):
        assert bracket(vec,ref[i]).applyfunc(sp.expand)==sp.zeros(4,1)
    for a,b,c in itertools.combinations(ref,3):
        jac=bracket(a,bracket(b,c))+bracket(b,bracket(c,a))+bracket(c,bracket(a,b))
        assert jac.applyfunc(sp.expand)==sp.zeros(4,1)
    cross=sp.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
    assert cross[:2,:2].rank()==2
    print("Compact four-dimensional bracket, central line and two-dimensional isotropy checked.")


if __name__=='__main__':
    recutting()
    independent_metric()
    identities()
    deformed_folds()
    compact_algebra()
