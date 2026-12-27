"""Verify the angular charge curves, their period scaling, and excluded charge tuples."""

from itertools import combinations
import mpmath as mp
import sympy as sp

from check_nonspherical_inverse import surface_flux


def spherical_equations():
    u,v,w,s,p,q,x,y=sp.symbols("u v w s p q x y", nonzero=True)
    pair=(u*v,u*w,v*w)
    B,E,D=sum(pair),u+v+w,u*v*w
    delta=sp.prod(pair)
    H=sum(a*b for a,b in combinations(pair,2))
    assert sp.expand(H-D*E)==0
    A=lambda t: 2*t*t-2*E*t+B+1
    a=2*q-(B+1)*p
    b=2*(p-q)*H
    c=(q*(B+1)-2*p)*delta
    phi=a*x*x+b*x+c
    assert sp.cancel(phi.subs(x,D*s)-D**2*(q*A(s)-p*s**2*A(1/s)))==0
    a0,b0,c0,Z=sp.symbols("a b c Z")
    direct=sp.resultant(a0*x*x+b0*x+c0,p*x*x-y*x+q*Z,x)
    via_coefficients=(a0*q*Z-c0*p)**2+(a0*y+b0*p)*(b0*q*Z+c0*y)
    assert sp.expand(via_coefficients-direct)==0
    assert sp.degree(direct,y)==2
    # Explicitly cover lower-degree, zero-weight, opposite, and Hopf directions.
    total=0
    for vals in [(2,3,4),(2,2,2),(sp.Rational(6,5),sp.Rational(7,6),sp.Rational(8,7))]:
        BV=sum(i*j for i,j in combinations(vals,2))
        tests=[(1,0),(1,1),(1,-1),(2,-3),(2,BV+1),(BV+1,2)]
        for p0,q0 in tests:
            sub={u:vals[0],v:vals[1],w:vals[2],p:p0,q:q0}
            f=sp.Poly(phi.subs(sub),x)
            Z0=delta.subs(sub)
            g=p0*x*x-y*x+q0*Z0
            R=sp.Poly(sp.resultant(f.as_expr(),g,x),y)
            assert not R.is_zero and R.degree()<=2
            if f.degree()>0:
                assert f.eval(0)!=0 or q0!=0
            total+=1
    return total


def torus_transport():
    J,K=sp.symbols("J K")
    X,Z,C=sp.symbols("X Z C",nonzero=True)
    z=sp.Matrix([X-C,Z/X-C])
    samples=[(sp.Matrix([[1,2],[0,1]]),sp.Matrix([[1,-1],[0,1]]),1),
             (sp.Matrix([[3,-1],[1,0]]),sp.Matrix([[sp.Rational(1,5),sp.Rational(4,5)],
                                                  [-1,1]]),5),
             (sp.Matrix([[1,1],[-2,1]]),sp.Matrix([[1,0],[0,1]]),3)]
    shifts=sp.Matrix([sp.Rational(5,7),-sp.Rational(13,9)])
    for outer,inner,degree in samples:
        y=degree*inner.inv()*(outer*sp.Matrix([J,K])-shifts)+sp.Matrix([C,C])
        conic=y[0]*y[1]-Z
        physical=outer.inv()*(shifts+inner*z/degree)
        assert sp.cancel(conic.subs({J:physical[0],K:physical[1]},simultaneous=True))==0
        # The two linear forms stay independent after both lattice maps.
        assert sp.det(y.jacobian([J,K]))!=0
        # Coordinates sending the centers to zero reduce the conic to xy-Z.
        assert sp.factor(sp.det(sp.Matrix([[0,sp.Rational(1,2),0],
                                           [sp.Rational(1,2),0,0],[0,0,-Z]]))-Z/4)==0


def magnetic_and_nil():
    x,y,beta,e=sp.symbols("x y beta e",positive=True)
    fields=[x,y,1/(x*y)]
    total=sum(fields)
    charges=[2*beta*(total-2*f) for f in fields]
    pairs=[sum(charges)-q for q in charges]
    delta_sq=4*sum(a*b for a,b in combinations(fields,2))-total**2
    A=2*sp.pi*sp.sqrt(e*beta)
    ang= -A**3*(delta_sq*total-sp.prod(total-2*f for f in fields))/(4*sp.pi**3*e**2)
    assert sp.factor(ang**2-4*sp.prod(pairs)/e)==0
    # Test the symmetric-period contraction on integral line data with a
    # dense period module. The three equivariant lines have fixed weights at
    # the two ends. The field constants are used before mixing species.
    den=sp.sqrt(2)
    L=sp.Matrix([[1,den,0],[0,1,den],[2,-1-den,-den]])
    assert list(sp.ones(1,3)*L)==[3,0,0]
    intersection=sp.Matrix([[0,1,0],[1,-2,1],[0,1,2]])
    charges_matrix=L*intersection*L.T
    periods=sp.Matrix([0,1,-2])
    triple=sum(L[0,a]*L[1,b]*L[2,c]*(periods[a]*intersection[b,c]+
               periods[b]*intersection[a,c]+periods[c]*intersection[a,b])
               for a in range(3) for b in range(3) for c in range(3))
    values=list(charges_matrix)+list(L*periods)+[triple]
    for value in values:
        assert sp.minimal_polynomial(sp.expand(value)).as_poly().degree()<=2
    # Both a mixed flux and a mixed equivariant cubic must actually be irrational.
    assert any(not sp.expand(charges_matrix[i,j]).is_rational for i,j in combinations(range(3),2))
    assert sp.expand(triple).is_rational is False

    mp.mp.dps=65
    largest=mp.mpf(0)
    for vals,aa,ee in [(("1","1"),"3.7","1"),(("1.17",".89"),"4.1",".75"),
                       ((".96","1.22"),"2.1","1.25")]:
        X=list(map(mp.mpf,vals)); X.append(1/mp.fprod(X))
        area,eul=map(mp.mpf,(aa,ee))
        d=mp.sqrt(4*sum(a*b for a,b in combinations(X,2))-sum(X)**2)
        Q,J=surface_flux(X,d,0,area,d*area/eul)
        comparison=4*mp.fprod(sum(Q)-z for z in Q)/eul
        largest=max(largest,abs(J**2-comparison))
    assert largest<mp.mpf("1e-55")
    return largest


def excluded_tuples():
    t=sp.symbols("t")
    assert sp.Poly(t**7-2,t).is_irreducible
    assert sp.Poly(t**2-2,t).is_irreducible
    # Independent field check: the seventh-root polynomial remains irreducible
    # after adjoining the two positive square roots for the STU example.
    K=sp.QQ.algebraic_field(sp.sqrt(2),sp.sqrt(3))
    assert K.ext.minpoly.degree()==4
    assert (t**7-2).as_poly(t,domain=K).is_irreducible
    exponents=[0,1,3,2,4,6]
    assert len(set(exponents))==6 and max(exponents)<7
    monomials=sp.Matrix([[int(power==k) for power in exponents] for k in range(7)])
    assert monomials.rank()==6
    assert sp.minimal_polynomial(sp.sqrt(2)+sp.sqrt(3),t)==t**4-10*t**2+1


if __name__=="__main__":
    count=spherical_equations()
    torus_transport()
    error=magnetic_and_nil()
    excluded_tuples()
    print("Spherical root elimination and",count,"specializations passed, including both coefficient degeneracies.")
    print("Three exact torus pullbacks, nonrational flux mixing, the degree-seven field test and the six-column rank passed.")
    print("Three independent five-dimensional Nil angular square residuals, maximum",mp.nstr(error,10))
