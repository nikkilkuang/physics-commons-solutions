"""Scalar algebraic inversion and the sharp circle of STU solutions at fixed Ricci spectrum."""
from itertools import product

import sympy as sp

from check_ambient_ricci_inverse import ambient_tensor, bivectors, coordinate, gaussian_metric, gutowski_reall, radial
from check_stu_polar_spacetime import cartesian_metric, phi

Q = sp.Rational


def reduced(matrix):
    return matrix.applyfunc(lambda entry: sp.factor(sp.expand(entry)))


def identities():
    h, u, p, m, q, e = sp.symbols("h u p m q e", nonzero=True)
    n, B = sp.symbols("n B")
    ys = m-e
    gram = sp.Matrix([[ys, -2*q], [-2*q, 4*(1-p)]])
    physical_mass = (e+q*q)/(1-p)
    assert sp.factor(gram.det().subs(m, physical_mass)-4*e*p) == 0
    variance = h*h/3-u
    jac = variance*p
    t2 = 4*p*h*h/9
    normal_norm = ys+t2
    Bsum = 3*ys-4*h*q+4*(1-p)*(h*h-2*u)
    flux_gram = sp.Matrix([[3, h], [h, h*h-2*u]])*gram
    assert sp.factor(flux_gram.trace()-Bsum) == 0
    assert sp.factor(flux_gram.det().subs(m, physical_mass)-24*e*jac) == 0
    curl = sp.Matrix([2*sp.sqrt(p)*e*h, -2*sp.sqrt(p)*e])
    curl2 = (curl.T*gram.adjugate()*curl)[0]/(4*e*p)
    assert sp.factor(curl2/e-ys+4*h*q-4*(1-p)*h*h) == 0
    observed_p = 3*(Bsum-curl2/e-2*normal_norm+8*u+8*jac/3)/(16*u)
    assert sp.factor(observed_p-p) == 0
    assert sp.factor((3*ys+4*(1-p)*(h*h-2*u)-Bsum)/(4*h)-q) == 0
    # Eliminate the magnetic eigenvalues from the two-dimensional trace and determinant.
    first, second = sp.symbols("a b")
    alpha = 3*e/2
    gaps = (alpha+first)*(alpha+second)
    zz = alpha+first+second+4*jac
    assert sp.factor((gaps-alpha*zz).subs(first*second, 6*e*jac).expand().subs(first*second, 6*e*jac)) == 0
    a0 = -4*u/3-(B-3*e)/6
    assert sp.factor(a0-alpha+(2*a0+B/2)+4*u) == 0
    w = q-2*h*(1-p)/3
    v = p/(1-p)
    assert sp.factor(Bsum.subs(m,physical_mass)-3*(1+v)*w*w-3*e*v-8*jac/v) == 0
    print("Ricci product, curl normalization, both principal root coefficients and the fixed-spectrum level equation are exact.")


def exterior_square(matrix):
    return sp.Matrix([[matrix[i,k]*matrix[j,l]-matrix[i,l]*matrix[j,k] for k,l in bivectors]
                      for i,j in bivectors])


def raw_invariants(inverse, mixed, riem, basis=None):
    """Use only the raw metric and Riemann bilinear form on bivectors, in an arbitrary basis."""
    curvature = sp.Matrix([[riem(i,j,k,l) for k,l in bivectors] for i,j in bivectors])
    if basis is not None:
        wedge = exterior_square(basis)
        curvature = reduced(wedge.T*curvature*wedge)
        inverse = reduced(basis.inv()*inverse*basis.inv().T)
    def component(i,j,k,l):
        if i==j or k==l:
            return 0
        return (1 if (i<j)==(k<l) else -1)*curvature[
            bivectors.index(tuple(sorted((i,j)))),bivectors.index(tuple(sorted((k,l))))]
    ric = sp.Matrix(5,5,lambda j,l: sum(inverse[i,k]*component(i,j,k,l)
                                          for i,k in product(range(5),repeat=2)))
    T = reduced(inverse*ric)
    eigen = sorted((root for root,multiplicity in T.eigenvals().items() for _ in range(multiplicity)),
                   key=lambda value: float(value))
    n, twice_n, a, b, z = eigen
    assert n==twice_n and sp.simplify(z-n)>0
    e = sp.factor(sp.radsimp(2*(a-n)*(b-n)/(3*(z-n))))
    u = sp.factor(-(n+a+b)/4)
    A0 = n+3*e/2
    bsum = sp.factor(2*(a+b-2*A0))
    j = sp.factor((z-a-b+A0)/4)
    if e==0:
        return (u,sp.sqrt(-2*n)), None
    I = sp.eye(5)
    x = sp.Dummy("x")
    C = sp.Poly(sp.cancel(T.charpoly().as_expr().subs(sp.Symbol('lambda'),x)/(x-n)**2),x)
    cmat = sp.zeros(5)
    for coefficient in C.all_coeffs():
        cmat = cmat*T+coefficient*I
    normal = reduced(cmat/C.eval(n)*(I-C.diff().eval(n)/C.eval(n)*(T-n*I)))
    assert (normal*normal-normal).applyfunc(sp.simplify)==sp.zeros(5) and sp.simplify(normal.trace()-2)==0
    normal_nilpotent = reduced((T-n*I)*normal)
    N = exterior_square(reduced(normal*inverse))
    S = exterior_square(reduced((I-normal)*inverse))
    sectional = sp.factor((N*curvature).trace())
    curl2 = sp.factor(-4*(N*curvature*S*curvature).trace())
    D = -4*(sectional+e)
    p = sp.factor(3*(bsum-curl2/e-2*D+8*u+8*j/3)/(16*u))
    if p==0:
        hp = sp.factor((bsum-3*D+8*u)/4)
        square_sum = sp.factor(D+2*hp)
        return (u,e,hp,square_sum),normal_nilpotent
    assert sp.simplify(p)>0 and sp.simplify(1-p)>0
    h = sp.sqrt(sp.factor(3*(u+j/p)))
    y2 = D-4*p*h*h/9
    mass = e+y2
    q = (3*y2+4*(1-p)*(h*h-2*u)-bsum)/(4*h)
    recovered = tuple(map(sp.simplify,(h,u,mass,2*q/mass,e,p)))
    return recovered,normal_nilpotent


def field_controls():
    # The isotropic two-dimensional orbital Ricci fixture lies at the center of the Ricci family.
    fixtures = [
        ([Q(1,2),1,2],52,0,4),
        ([Q(1,4),2,2],64,Q(1,10),4),
        ([Q(1,10),1,10],Q(24642,175),Q(5,111),Q(12321,175)),
        ([Q(1,2),1,2],Q(1064,25),Q(2,19),Q(896,25)),
        ([1,1,1],Q(3716,225),Q(643,1858),sp.Integer(8)),
    ]
    # Mix the null, radial and both angular directions by a rational invertible transformation.
    mixing = sp.Matrix([[1,1,0,0,1],[0,1,1,0,0],[1,0,2,1,0],[0,1,0,2,1],[1,0,1,0,2]])
    assert mixing.det()!=0
    x, r = coordinate, radial
    for index,(offsets,m,tau,e) in enumerate(fixtures):
        offsets=list(map(sp.sympify,offsets)); m,tau,e=map(sp.sympify,(m,tau,e))
        H=sp.prod(x+i for i in offsets)
        P=H-m*(x+tau)**2/4-e/m
        p=P.subs(x,0)
        assert 0<p<1
        assert P.subs(x,-min(offsets))<0 and any(P.subs(x,v)<0 for v in (Q(1,2),1,2,3))
        metric=gaussian_metric(H**Q(1,3),P,m,sp.sqrt(e),x+tau)
        # Nonstationary-in-radius higher coefficients are permitted in this test of the algebraic projection.
        metric[2,2]+=r*(1+x)+r*r
        metric[3,4]+=r*(3-x)
        metric[4,3]=metric[3,4]
        metric[0,3]+=r*r*(2+x)
        metric[3,0]=metric[0,3]
        inv,T,R=ambient_tensor(metric,{r:0,x:0})
        measured,nilpotent=raw_invariants(inv,T,R,mixing if index in (0,3) else None)
        target=(sum(1/i for i in offsets),sum(offsets),m,tau,e,p)
        assert all(sp.simplify(x-y)==0 for x,y in zip(measured,target)),(measured,target)
        assert nilpotent!=sp.zeros(5) and reduced(nilpotent*nilpotent)==sp.zeros(5)
        if index==3:
            assert sorted(T.eigenvals().values())==[1,2,2]
        print("Raw five-dimensional second jet:",measured,"normal Jordan rank",nilpotent.rank())
    # Check the two polar twins and an upper pole in a regular Cartesian frame.
    poles=[(Q(7,2),Q(7,2),Q(163,48),5),(Q(163,48),Q(7,2),Q(7,2),5),
           (Q(7,2),Q(7,2),Q(-1,2),Q(3,2))]
    for h,u,polar,Tsum in poles:
        e=4*(u+Tsum)-(h-polar)**2
        assert e>0
        metric=cartesian_metric(h,u,polar,Tsum)
        inv,T,R=ambient_tensor(metric,{r:0,x:0,phi:0},(1,2,3))
        measured,_=raw_invariants(inv,T,R)
        assert measured==(u,e,h*polar,h*h+polar*polar)
    gr,point=gutowski_reall()
    inv,T,R=ambient_tensor(gr,point)
    gr_values,_=raw_invariants(inv,T,R,mixing)
    assert gr_values==(3,8,0,9)
    print("Two lower axes, an upper axis and the full regular Gutowski-Reall metric give the predicted polar or homogeneous outputs.")


def circle_controls():
    p, u = Q(1,25), Q(7,2)
    h = u
    e, j = Q(896,25), Q(7,300)
    q = 2*h*(1-p)/3
    mass=(e+q**2)/(1-p)
    assert (q,mass,2*q/mass)==(Q(56,25),Q(1064,25),Q(2,19))
    s=sp.Symbol("s")
    P=p+(h-q)*s+(u-mass/4)*s*s+s**3
    assert P.subs(s,-Q(1,2))<0 and P.subs(s,1)==-Q(121,25)
    v=p/(1-p)
    assert 3*e*v==8*j/v==Q(112,25)
    # Sample a small literal circle. The proof of its whole-circle regularity uses openness.
    import numpy as np
    B=float(Q(224,25)+Q(1,10000))
    e,j,u=map(float,(e,j,u))
    disc=np.sqrt(B*B-96*e*j)
    largest_error=0.0
    min_gap=float('inf')
    for theta in np.linspace(0.,2*np.pi,129):
        v=(B+disc*np.cos(theta))/(6*e)
        w=disc*np.sin(theta)/(6*np.sqrt(e*v*(1+v)))
        pp=v/(1+v)
        hh=np.sqrt(3*(u+j/pp))
        qq=w+2*hh*(1-pp)/3
        mm=(e+qq*qq)/(1-pp)
        scalar=np.sort(np.roots([1,-hh,u,-1]))
        assert np.isrealobj(scalar) and min(scalar)>0
        poly=[1,u-mm/4,hh-qq,pp]
        roots=np.sort(np.roots(poly))
        assert np.isrealobj(roots) and -min(1/scalar)<roots[0]<0<roots[1]<roots[2]
        min_gap=min(min_gap,min(np.diff(scalar)),min(np.diff(roots)))
        # Recompute the Einstein spectrum from a Cartesian representation of actual scalar and magnetic vectors.
        angular_t=np.array([2*np.sqrt(1-pp),0.])
        angular_y=np.array([-qq/np.sqrt(1-pp),np.sqrt(e*pp/(1-pp))])
        magnetic=angular_y[None,:]+scalar[:,None]*angular_t[None,:]
        flux=magnetic.T@magnetic
        bsum=np.trace(flux)
        A0=-4*u/3-(bsum-3*e)/6
        z=A0+bsum/2+2*pp*sum((hh/3-scalar)**2)
        n=A0-3*e/2
        orb=np.linalg.eigvalsh((A0+bsum/2)*np.eye(2)-flux/2)
        values=np.array([n,*orb,z])
        if theta==0.:
            first=values
        largest_error=max(largest_error,float(np.max(abs(first-values))))
    assert largest_error<1e-10 and min_gap>0, (largest_error,min_gap)
    print("129 independent scalar and orbit root evaluations on a fixed-Ricci circle:",
          "maximum spectrum discrepancy",largest_error,"minimum adjacent root gap",min_gap)


if __name__=="__main__":
    identities()
    field_controls()
    circle_controls()
