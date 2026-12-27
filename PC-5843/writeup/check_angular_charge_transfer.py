"""Angular momenta from a horizon, equivariant flux, and finite-charge recognition.

The horizon data and the radial-gauge regularization are from 2311.06124.
The independent reference charges are from hep-th/0601156, section 3.
Units have inverse AdS length g=1 and charges in units of pi/(4G).
"""
from itertools import combinations, permutations

import mpmath as mp
import sympy as sp

from check_page_area import angular_potential, horizon_geometry, kappa_squared


def intrinsic_angular_charges(a, b, charges, order):
    """Integrate the Komar, kinetic, and Chern-Simons three-forms separately."""
    terms = mp.zeros(3, 2)
    nodes, weights = mp.gauss_quadrature(order, 'legendre')
    for y, weight in zip(nodes, weights):
        mean, gap = (a + b) / 2, (a - b) / 2
        G = (1 - y*y) * (mean + gap*y)
        Q = 1 - mean - 3*gap*y
        H = mp.fprod(Q + charge for charge in charges)
        D3 = 1 - 2*Q + a*b - a*a - b*b + sum(t*t for t in charges)/6
        sigma = mp.matrix([(1-y)/a, (1+y)/b])
        tau = G * mp.matrix([1/a, -1/b])
        h = 3*mp.sqrt(kappa_squared(a,b,charges))/(4*H) * (D3*sigma - 3*(a-b)*tau)
        volume, electric = horizon_geometry(y, a, b, charges)
        potentials = [angular_potential(y, a, b, charges, i) for i in range(3)]
        slopes = [mp.matrix([mp.diff(lambda x: angular_potential(x,a,b,charges,i)[j], y)
                             for j in range(2)]) for i in range(3)]
        for axis in range(2):
            terms[0,axis] += weight * volume * h[axis]
            terms[1,axis] += weight * 2 * sum(p[axis]*e for p,e in zip(potentials,electric))
            for i, j, k in permutations(range(3)):
                wedge = potentials[j][1]*slopes[k][0] - potentials[j][0]*slopes[k][1]
                terms[2,axis] += weight * potentials[i][axis] * wedge/3
    return terms


def klr_observables(mu, s):
    pairs = sum(x*y for x,y in combinations(mu,2))
    prod = mp.fprod(mu)
    D = mp.fprod(1+x for x in mu)
    q = [mu[i]+(mu[i]*(mu[(i+1)%3]+mu[(i+2)%3])-mu[(i+1)%3]*mu[(i+2)%3])/2
         for i in range(3)]
    spins = [pairs/2+prod+(t-1)*D for t in (s,1/s)]
    return q,spins


def compare_coordinates():
    mp.mp.dps = 70
    a0, b0 = mp.mpf(5)/17, mp.mpf(8)/17
    k = [mp.mpf(1)/20, -mp.mpf(1)/9, mp.mpf(11)/180]
    examples = [(a0,b0,[mp.mpf(0)]*3), (a0,b0,k), (b0,a0,k),
                (mp.mpf('.3'),mp.mpf('.3'),[mp.mpf(1)/18]*2+[-mp.mpf(1)/9])]
    maximum = mp.mpf(0)
    dropped = []
    for a,b,charges in examples:
        assert kappa_squared(a,b,charges)>0
        mu = [(1+a+b+t)/(3*mp.sqrt(a*b))-1 for t in charges]
        _,expected = klr_observables(mu, mp.sqrt(b/a))
        for order, tolerance in [(18,mp.mpf('1e-15')), (36,mp.mpf('1e-32'))]:
            parts = intrinsic_angular_charges(a,b,charges,order)
            # The 2024 phase generators have opposite signs to the 2006 inertial axes.
            discrepancy = max(abs(sum(parts[:,i])+expected[i]) for i in range(2))
            assert discrepancy < tolerance, (a,b,order,discrepancy)
        maximum = max(maximum,discrepancy)
        dropped.append(max(abs(parts[2,i]) for i in range(2)))
    assert min(dropped)>mp.mpf('.01')
    return maximum,min(dropped)


def product_and_reflection():
    x, y, z, s = sp.symbols('x y z s', nonzero=True)
    w = [x,y,z]
    D = sp.prod(1+t for t in w)
    S2 = x*y+y*z+z*x
    j0 = S2/2+x*y*z
    q = [t*(1+sum(w))-t*t-S2/2 for t in w]
    C = 1+sum(q)
    assert sp.factor(C+j0-D)==0
    J = [j0+(u-1)*D for u in (s,1/s)]
    assert sp.factor((C+J[0])*(C+J[1])-sp.prod(C-h for h in q))==0
    area_squared=(1+sum(w))*x*y*z-S2**2/4-(s+1/s-2)*D
    assert sp.factor(sum(a*b for a,b in combinations(q,2))-sum(J)-area_squared)==0
    m,n,u=sp.symbols('m n u', nonzero=True)
    proj = m*J[0]+n*J[1]
    assert sp.factor(s*(proj-u) - (m*D*s*s-((m+n)*C+u)*s+n*D))==0
    # Difference of the two uncentered cubic charge products. Ordered scalar
    # gaps let us check strict positivity without a numerical inequality.
    a,b,lo=sp.symbols('a b lo', positive=True)
    mu=sp.Matrix([lo,lo+a,lo+a+b])
    one=sp.ones(3,1)
    center=lambda vec:vec-one*sum(vec)/3
    h=center(mu)
    N=sp.factor(h.dot(h))
    c=sp.factor(sum(t**3 for t in h))
    delta=a*b*(a+b)
    v=(center(h.multiply_elementwise(h))-c/N*h).applyfunc(sp.factor)
    V=sp.factor(v.dot(v))
    assert sp.factor(V-delta**2/(3*N))==0
    assert sp.factor(sum(t**3 for t in v)+V**2/N)==0
    xi=1+sum(mu)/3-c/N
    gap=2*V*(xi*xi-V/(3*N))
    low=1+lo+2*a*a*(a+b)/(3*N)
    high=1+lo+2*a*(a+b)**2/(3*N)
    assert sp.factor(xi-delta/(3*N)-low)==0
    assert sp.factor(xi+delta/(3*N)-high)==0
    assert sp.factor(gap-2*V*low*high)==0
    subs={x:mu[0],y:mu[1],z:mu[2]}
    q_orig=sp.Matrix([item.subs(subs,simultaneous=True) for item in q])
    assert (center(q_orig)-xi*h+v).applyfunc(sp.factor)==sp.zeros(3,1)
    # Expand the change of the product via Newton's third identity, keeping
    # the common mean out of this symbolic comparison.
    assert sp.factor(h.multiply_elementwise(h).dot(v)-V)==0
    return gap, (a,b,lo)


def signed_hopf_twist():
    # Compute k wedge dk and its Hodge scale in coordinates (t,v,phi,psi),
    # v=sin(theta)^2. The volume density in these coordinates is 1/2.
    v=sp.symbols('v',positive=True)
    metric=sp.diag(-1,1/(4*v*(1-v)),v,1-v)
    assert sp.factor(metric.det()+sp.Rational(1,4))==0
    for first,second in [(1,1),(1,-1),(-1,1),(-1,-1)]:
        K=sp.Matrix([1,0,first,second])
        k=metric*K
        dk=sp.Matrix(4,4,lambda i,j:(int(i==1)*k[j].diff(v)-int(j==1)*k[i].diff(v)))
        for a,b,c in combinations(range(4),3):
            star=sum(K[d]*sp.LeviCivita(d,a,b,c) for d in range(4))/2
            wedge=k[a]*dk[b,c]+k[b]*dk[c,a]+k[c]*dk[a,b]
            assert sp.factor(wedge-2*first*second*star)==0


def direct_reflections():
    gapsym,variables=product_and_reflection()
    value=sp.lambdify(variables,gapsym,'mpmath')
    worst,smallest=mp.mpf(0),mp.inf
    for a,b,lo in [('.12','.3','.5'),('.02','.01','1.4'),('.2','.2','.31')]:
        a,b,lo=map(mp.mpf,(a,b,lo))
        mu=mp.matrix([lo,lo+a,lo+a+b])
        h=mu-sum(mu)/3*mp.ones(3,1)
        for s in [mp.mpf('.97'),mp.mpf(1),mp.mpf('1.04')]:
            q,J=klr_observables(mu,s)
            # Independent Householder reflection built as the signed third
            # row of an orthonormal species frame, applied to all three q_i.
            perp=mp.matrix([h[2]-h[1],h[0]-h[2],h[1]-h[0]])
            qneg=mp.matrix(q)-2*mp.fdot(q,perp)/mp.fdot(perp,perp)*perp
            residual=(1+sum(q)+J[0])*(1+sum(q)+J[1])-mp.fprod(1+sum(qneg)-t for t in qneg)
            gap=value(a,b,lo)
            assert gap>0
            worst=max(worst,abs(residual/gap-1))
            smallest=min(smallest,gap)
    assert worst<mp.mpf('1e-57')
    return worst,smallest


def wedge_component(a,b):
    # Four-dimensional orientation dr,dtheta,dphi1,dphi2.
    return a[0,1]*b[2,3]-a[0,2]*b[1,3]+a[0,3]*b[1,2] + a[2,3]*b[0,1]-a[1,3]*b[0,2]+a[1,2]*b[0,3]


def flux_transgression():
    # Verify the homotopy identity locally on arbitrary invariant forms with
    # nonconstant moments, independent of the horizon quadrature.
    r,x,phi,psi,t=sp.symbols('r x phi psi t')
    coordinates=(r,x,phi,psi)
    generator=sp.Matrix([0,0,2,-3])
    P=[]; additions=[]; moments=[]
    exterior=lambda a:sp.Matrix(4,4,lambda i,j:a[j].diff(coordinates[i])-a[i].diff(coordinates[j]))
    for i in range(1,4):
        base=sp.Matrix([i*x,r*r+i*x,(i+1)*r*x,x*x*i+r])
        change=sp.Matrix([r*x*i,i*x**2,r*r+i*x*x,x*r*i])
        additions.append(change)
        P.append(exterior(base+t*change))
        moments.append((base+t*change).dot(generator)+i)
    lhs=0; rhs=0
    for i,j,k in permutations(range(3)):
        lhs+=moments[i]*wedge_component(P[j],P[k])
        # d(moment_i * change_j) wedge P_k gives the four-derivative term.
        rhs+=2*wedge_component(exterior(moments[i]*additions[j]),P[k])
    assert sp.expand(sp.diff(lhs,t)-rhs)==0
    assert sp.expand(rhs)!=0
    # Independently integrate the equivariant cubic on the CP^2 moment
    # triangle. Cutting out two invariant polar caps after flattening the
    # curvatures gives a cobordism between two three-spheres.
    u,v=sp.symbols('u v', nonnegative=True)
    weights=(-2,1,3)
    mu=(weights[1]-weights[0])*u+(weights[2]-weights[0])*v
    charges=(1,-2,3)
    cp2=sp.integrate(sp.integrate(mu,(v,0,1-u)),(u,0,1))
    integer=sp.simplify(6*sp.prod(charges)*cp2)
    # The factor 6 includes the normalized symplectic measure 2 and the three slots.
    # The associated bundle is a projectivization; its hyperplane class
    # separately gives the first Chern number from the sum of the weights.
    expected=sp.prod(charges)*(sum(weights)-3*weights[0])
    assert integer==expected and expected!=0
    return expected


if __name__=='__main__':
    error,signal=compare_coordinates()
    print('Eight angular momenta from independent horizon integrations; maximum 36-node error',
          mp.nstr(error,8),'and smallest maximum Chern-Simons term',mp.nstr(signal,7))
    signed_hopf_twist()
    discrepancy,gap=direct_reflections()
    print('Nine reflected original KLR charge triples; maximum relative cubic-residual error',
          mp.nstr(discrepancy,8),'and smallest strictly positive residual',mp.nstr(gap,8))
    print('Exact area, angular quadratic, signed cubic, four Hopf twists and local flux transgression.')
    print('Equivariant Chern number on the punctured projective-plane example:',flux_transgression())
