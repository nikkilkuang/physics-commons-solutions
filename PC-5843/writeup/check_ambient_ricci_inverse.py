"""Reconstruct minimal horizon data from the algebraic curvature of spacetime."""

from itertools import combinations, product

import sympy as sp

Q = sp.Rational
v, radial, coordinate, phi, psi = coords = sp.symbols('v r x phi psi',real=True)
indices = range(5)
bivectors = list(combinations(indices,2))


def ambient_tensor(metric, point, active=(1,2)):
    """Covariant Riemann from the two metric jets, retaining all 5D components."""
    inverse = metric.subs(point).inv()
    first = {i: metric.diff(coords[i]).subs(point) for i in active}
    second = {(i,j):metric.diff(coords[i],coords[j]).subs(point)
              for i,j in product(active,repeat=2)}

    def d(i,a,b):
        return first[i][a,b] if i in active else 0

    def dd(i,j,a,b):
        return second[i,j][a,b] if i in active and j in active else 0

    lower = {(i,j):sp.Matrix([(d(i,j,k)+d(j,i,k)-d(k,i,j))*Q(1,2) for k in indices])
             for i,j in product(indices,repeat=2)}
    upper = {ij:inverse*value for ij,value in lower.items()}
    entries = {}
    for i,j in bivectors:
        for k,l in bivectors:
            if (k,l)<(i,j):
                entries[i,j,k,l] = entries[k,l,i,j]
                continue
            derivative = (dd(j,k,i,l)+dd(i,l,j,k)-dd(j,l,i,k)-dd(i,k,j,l))*Q(1,2)
            entries[i,j,k,l] = sp.factor(derivative+lower[j,k].dot(upper[i,l])-lower[i,k].dot(upper[j,l]))

    def riem(i,j,k,l):
        if i==j or k==l:
            return 0
        left, right = sorted((i,j)),sorted((k,l))
        return ((1 if i<j else -1)*(1 if k<l else -1)*entries[*left,*right])

    ricci = sp.Matrix(5,5,lambda i,j:sp.factor(sum(inverse[a,b]*riem(a,i,b,j)
                                                     for a,b in product(indices,repeat=2))))
    return inverse,(inverse*ricci).applyfunc(sp.factor),riem


def projected_scalar(inverse, mixed, riem, n, a, b):
    identity = sp.eye(5)
    normal = (mixed-a*identity)*(mixed-b*identity)/((n-a)*(n-b))
    spatial = ((identity-normal)*inverse).applyfunc(sp.factor)
    return sp.factor(sum(spatial[i,k]*spatial[j,l]*riem(i,j,k,l)
                         for i,j,k,l in product(indices,repeat=4) if i!=j and k!=l))


def gaussian_metric(sigma, polynomial, mass, electric, shift, coupling=sp.S.One):
    x = coordinate
    gram = sp.Matrix([[mass*sigma-electric**2/sigma**2,-electric*shift/sigma**2],
                      [-electric*shift/sigma**2,4*coupling**2*sigma/mass-shift**2/sigma**2]])
    cut = sp.diag(sigma/(4*coupling**2*polynomial),1,1)
    cut[1:,1:] = gram
    h = sp.Matrix([-sigma.diff(x)/sigma,gram[0,0]/sigma,gram[0,1]/sigma])
    metric = sp.zeros(5)
    metric[2:,2:] = cut
    metric[0,0] = -radial**2*electric**2/sigma**4
    metric[0,1] = metric[1,0] = 1
    metric[0,2:] = (radial*h).T
    metric[2:,0] = radial*h
    return metric


def minimal_metric(U,V,W):
    x = coordinate
    disc = U*W-V**2/4
    polynomial = x**3-U*x*x+V*x-W
    return gaussian_metric(x,polynomial,4*U,2*sp.sqrt(disc),x-V/(2*U))


def gutowski_reall():
    """The full black hole in the regular metric of hep-th/0401042, section 4."""
    R,z = radial,coordinate
    R0 = 2/sp.sqrt(5)
    f = 1-R0**2/R**2
    large_lambda = 1+R0**6/R**4-R0**8/(4*R**6)
    spin_term = -R**2*(1+2*R0**2/R**2+3*R0**4/(2*R**2*(R**2-R0**2)))/2
    cross = sp.factor(-f**2*spin_term)
    metric = sp.zeros(5)
    metric[0,0] = -f**2
    metric[0,1] = metric[1,0] = 1/sp.sqrt(large_lambda)
    metric[0,3] = metric[3,0] = cross*z
    metric[0,4] = metric[4,0] = cross
    metric[2,2] = R**2/(4*(1-z*z))
    metric[3,3] = R**2*(1-z*z+large_lambda*z*z)/4
    metric[3,4] = metric[4,3] = R**2*large_lambda*z/4
    metric[4,4] = R**2*large_lambda/4
    return metric,{R:R0,z:0}


def recover(mixed, intrinsic):
    eigen = sorted(mixed.eigenvals())
    n,a,b = eigen if len(eigen)==3 else (eigen[0],eigen[1],eigen[1])
    D = (a-n)/6
    W = (b-n)/6
    V = 6*W-D-3-intrinsic/2
    U = (D+V**2/4)/W
    return tuple(map(sp.factor,(U,V,W)))


def exact_minimal_controls():
    reference,point = gutowski_reall()
    n,a,b = -Q(25,2),-Q(1,2),sp.S.One
    expected = {n:2,a:1,b:2}
    inv,mixed,riem = ambient_tensor(reference,point)
    assert mixed.eigenvals()==expected
    screen = projected_scalar(inv,mixed,riem,n,a,b)
    assert screen==6
    assert recover(mixed,screen)==(Q(17,4),Q(11,2),Q(9,4))
    print('Full regular Gutowski-Reall metric: dimensionless Ricci multiplicities',expected,
          'and projected scalar',screen)

    for U,V,W in [(Q(929,225),Q(27,5),Q(9,4)),(Q(14,3),Q(56,9),Q(64,27))]:
        metric = minimal_metric(U,V,W)
        point = {radial:0,coordinate:1}
        D = U*W-V**2/4
        electric,magnetic = 4*D,4*(W-D)
        scalar = -20+(magnetic-electric)/2
        a0 = -scalar-24
        n0,b0 = a0-3*electric/2,a0+3*magnetic/2
        predicted = {n0:2,a0:1,b0:2}
        expected_cut = 2*(6*W-D-3-V)
        for higher in (False,True):
            test = metric.copy()
            if higher:
                # These free transverse coefficients change the actual 5D Riemann.
                for j,k in combinations(range(2,5),2):
                    test[j,k] += radial*(j+k+coordinate)+radial**2*j*k
                    test[k,j] = test[j,k]
                test[0,0] += radial**3*coordinate
                test[0,3] += radial**2*(2-coordinate)
                test[3,0] = test[0,3]
            inv,mixed,riem = ambient_tensor(test,point)
            assert mixed.eigenvals()==predicted
            screen = projected_scalar(inv,mixed,riem,n0,a0,b0)
            assert screen==expected_cut and recover(mixed,screen)==(U,V,W)
            if not higher:
                old_component = riem(1,2,1,3)
            else:
                assert riem(1,2,1,3)!=old_component
        if U==Q(929,225):
            assert predicted==expected and screen==Q(31,5)
            t = sp.Symbol('t')
            cubic = t**3-U*t*t+V*t-W
            assert [sp.sign(cubic.subs(t,z)) for z in (0,1,Q(13,8),4)]==[-1,1,-1,1]
        print('Recovered physical root coefficients from full tensor, also after transverse perturbation:',U,V,W,'cut scalar',screen)


def matter_and_multiplicities():
    # The varying scalar fixture uses a physical interval containing x=0.
    x=coordinate
    offsets=[Q(1,2),sp.S.One,sp.Integer(2)]
    H=sp.prod(x+u for u in offsets)
    M=sp.Integer(13)
    P=H-M*x*x-1/M
    assert P.subs(x,-Q(1,2))<0<P.subs(x,0) and P.subs(x,1)<0
    sigma=H**Q(1,3)
    metric=gaussian_metric(sigma,P,4*M,sp.Integer(2),x)
    inv,mixed,_=ambient_tensor(metric,{radial:0,x:0})
    assert all(mixed[i,j]==0 for i,j in product(indices,repeat=2)
               if i!=j and (i<3 or j<3))
    # Gauge and scalar gradients, computed independently from the published potentials.
    cut=metric[2:,2:].subs({radial:0,x:0})
    grad=[sp.log(sigma/(x+u)).diff(x).subs(x,0) for u in offsets]
    energy=sum(t*t for t in grad)/cut[0,0]
    mag=[]
    for u in offsets:
        # F_xy, F_xz from A^i = (k dy + x dz)/(x+u), normalized by the scalar.
        normalized = u*sp.Matrix([(-2/(x+u)**2).subs(x,0),(u/(x+u)**2).subs(x,0)])
        mag.append(sp.Matrix([0,-normalized[1],normalized[0]]))
    Bsum=sum((m.T*cut*m)[0] for m in mag)
    A=-Q(4,3)*sum(offsets)-(Bsum-12)/6
    n=A-6
    spatial=(A+Bsum/2)*sp.eye(3)+sp.diag(energy/2,0,0)
    for m in mag:
        spatial-=m*(m.T*cut)/2
    assert (mixed[2:,2:]-spatial).applyfunc(sp.factor)==sp.zeros(3)
    assert mixed[0,0]==mixed[1,1]==n
    radial_value=spatial[0,0]
    assert energy>0 and min(sp.factor(radial_value-z) for z in spatial[1:,1:].eigenvals())>0
    print('Three-distinct STU scalars: independent gauge potentials and scalar gradients reproduce the full spacetime Ricci block. Largest eigenvalue is simple.')

    # Traces that read the potential uniquely after collapse or at homogeneity.
    e,B,U=sp.symbols('e B U')
    A=-4*U/3-(B-3*e)/6
    n,a,b=A-3*e/2,A,A+B/2
    assert sp.factor(n+a+b+4*U)==0
    assert sp.factor((a-n)*Q(2,3)-e)==0
    delta_0,C2,alpha,g,s1,s2,s3=sp.symbols('Delta C2 alpha g s1 s2 s3',positive=True)
    numerator=4*g*g*delta_0**2/C2+C2*alpha**2
    assert sp.factor(numerator.subs({C2:4*g*g*s1,delta_0**2:4*g*g*(s1*s3-s2*s2/4),alpha:s2/(2*s1)})-4*g*g*s3)==0
    E=sp.Symbol('E')
    D=E/4;W=(E+1)/4;r=3*E/2-6
    V=6*W-D-3-r/2;U=(D+V*V/4)/W
    t=sp.Symbol('t')
    assert sp.factor(t**3-U*t*t+V*t-W-(t-1)**2*(t-W))==0
    epsilon=sp.Symbol('epsilon')
    V=2*W+1+epsilon
    assert sp.factor(1-(D+V*V/4)/W+V-W-(1-(1+epsilon)**2)/(4*W))==0
    print('Potential trace, first integral of the minimal horizon, homogeneous double root, and regular Ricci-only ambiguity verified exactly.')


if __name__=='__main__':
    exact_minimal_controls()
    matter_and_multiplicities()
