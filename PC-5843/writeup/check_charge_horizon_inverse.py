"""Check the end spinor integral and the inverse from charges to horizon parameters."""

from itertools import combinations, product

import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_page_area import kappa_squared


def clifford_symbols():
    pauli = [
        sp.Matrix([[0, 1], [1, 0]]),
        sp.Matrix([[0, -sp.I], [sp.I, 0]]),
        sp.diag(1, -1),
    ]
    tensor = sp.kronecker_product
    gamma = [tensor(sp.I * pauli[1], sp.eye(2))]
    gamma += [tensor(pauli[0], matrix) for matrix in pauli]
    gamma += [tensor(pauli[2], sp.eye(2))]
    upper = [-gamma[0], *gamma[1:]]
    spatial = range(1, 4)
    for b, c in combinations(range(5), 2):
        left = sp.zeros(4)
        for a in spatial:
            if a not in (b, c):
                left += 2 * gamma[a] * gamma[a] * upper[b] * upper[c]
            if a == b:
                left -= 4 * gamma[a] * upper[c]
            if a == c:
                left += 4 * gamma[a] * upper[b]
        expected = sp.zeros(4)
        if (b, c) == (0, 4):
            expected = 6 * upper[b] * upper[c]
        if b in spatial and c in spatial:
            expected = -6 * upper[b] * upper[c]
        assert left == expected
    for b in spatial:
        terms = [(a, gamma[a] * gamma[b]) for a in spatial if a != b]
        assert sum((gamma[a] * pair for a, pair in terms), sp.zeros(4)) == 2 * gamma[b]
        assert sum((pair * gamma[a] for a, pair in terms), sp.zeros(4)) == -2 * gamma[b]
    # The two signs of the spherical Killing spinor give opposite curls.
    eta = sp.Matrix([0, 0, 1, 0])
    for sign in (-1, 1):
        plus = sp.I * sp.Rational(sign, 2) * gamma[0] * eta
        chi = eta + plus
        assert (chi.conjugate().T * upper[0] * chi)[0] == sp.I * sign
        hopf = [(eta.T * gamma[0] * gamma[a] * eta)[0] for a in spatial]
        for a, b in combinations(spatial, 2):
            derivative = -sp.I * sign * (eta.T * gamma[a] * gamma[b] * eta)[0]
            dual = sum(sp.LeviCivita(a, b, c) * hopf[c - 1] for c in spatial)
            assert derivative == -sign * dual
    return [mp.matrix([[complex(x) for x in row] for row in mat.tolist()]) for mat in gamma]


def full_surface(z, handedness, spin, response, currents, scalars, gamma):
    """Direct five-dimensional connection in an orthonormal frame on R x S^3.

    The physical coframe is prescribed exactly at finite z. Its radial derivative
    and its Lie brackets give the connection before the cutoff limit is taken.
    """
    upper = [-gamma[0], *gamma[1:]]
    metric = [-1, 1, 1, 1, 1]
    spatial = range(1, 4)
    eta = mp.diag(metric[:4])
    deformation = eta * response / 2
    change = mp.eye(4) + z**4 * deformation

    def round_scales(x):
        return mp.diag([x / (1 + x*x/4)] + [x / (1 - x*x/4)] * 3)

    def physical_frame(x):
        return round_scales(x) * (mp.eye(4) + x**4 * deformation)**-1

    frame = physical_frame(z)
    inverse = frame**-1
    frame_d = mp.matrix([[mp.diff(lambda x: physical_frame(x)[i, j], z)
                          for j in range(4)] for i in range(4)])
    brackets = [[[mp.mpf(0) for _ in range(5)] for _ in range(5)] for _ in range(5)]
    for a, b in combinations(range(4), 2):
        # Cross product in the left- or right-invariant sphere frame.
        ya, yb = frame[1:, a], frame[1:, b]
        cross = [ya[1]*yb[2]-ya[2]*yb[1], ya[2]*yb[0]-ya[0]*yb[2],
                 ya[0]*yb[1]-ya[1]*yb[0]]
        entries = 2 * handedness * inverse * mp.matrix([0, *cross])
        for c in range(4):
            brackets[a][b][c] = entries[c] * metric[c]
            brackets[b][a][c] = -brackets[a][b][c]
    radial = -z * inverse * frame_d
    for a, b in product(range(4), repeat=2):
        brackets[4][a][b] = metric[b] * radial[b, a]
        brackets[a][4][b] = -brackets[4][a][b]

    total_A = mp.matrix(4, 1)
    graviphoton = mp.matrix(5, 5)
    potential = mp.mpf(0)
    for current, scalar in zip(currents, scalars):
        value = mp.exp(z*z*scalar)
        potential += value / 6
        tangential = frame.T * mp.matrix(current)
        total_A += z*z * tangential
        field = mp.zeros(5)
        for a in range(4):
            field[4, a] = -2*z*z*tangential[a]
            field[a, 4] = -field[4, a]
        spatial_curvature = mp.zeros(4)
        for a, b, c in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]:
            spatial_curvature[a, b] = -2*handedness*z*z*current[c]
            spatial_curvature[b, a] = -spatial_curvature[a, b]
        field[:4, :4] = frame.T * spatial_curvature * frame
        graviphoton += field / (3 * value)

    connection = []
    for a in range(4):
        rotation = mp.zeros(4)
        for b, c in combinations(range(5), 2):
            omega = (brackets[a][c][b] - brackets[c][b][a] + brackets[b][a][c])/2
            rotation += omega * upper[b] * upper[c] / 2
        flux = mp.zeros(4)
        for b, c in combinations(range(5), 2):
            if a not in (b, c):
                flux += 2 * gamma[a] * upper[b] * upper[c] * graviphoton[b, c]
        flux -= 4 * sum((upper[c]*graviphoton[a, c] for c in range(5)), mp.zeros(4))
        connection.append(rotation + 1j * flux/8 + potential*gamma[a]
                          - 1j * total_A[a]*mp.eye(4)/2)
    leading = mp.matrix([0, 0, *spin])
    leading /= mp.norm(leading)
    secondary = 1j * handedness * gamma[0] * leading / 2
    chi = leading/mp.sqrt(z) + secondary*mp.sqrt(z)
    surface = mp.zeros(4)
    for a in spatial:
        operator = sum((change[b, a]*connection[b] for b in range(4)), mp.zeros(4))
        surface += gamma[4]*gamma[a]*operator
    result = (chi.H * surface * chi)[0].real * ((1-z*z/4)/z)**3
    hopf = [(leading.H*gamma[0]*gamma[a]*leading)[0].real for a in spatial]
    stress = response[0, 0] + sum(response[0, a]*hopf[a-1] for a in spatial)
    stress += sum(metric[a]*response[a, a] for a in range(4))/4
    expected = -stress + handedness*sum(j[0] for j in currents)/2
    return result, expected


def surface_checks(gamma):
    mp.mp.dps = 82
    u = [mp.mpf(2)/5, mp.mpf(-1)/7, -mp.mpf(9)/35]
    assert abs(sum(u)) < mp.eps
    B = mp.matrix([[9, 2, -1, 3], [2, 1, 4, 3], [-1, 4, 3, 1], [3, 3, 1, 2]])/13
    B[0, 0] = sum(B[i, i] for i in range(1, 4)) + sum(x*x for x in u)/3
    currents = [[mp.mpf(t)/11 for t in row] for row in
                [[-3, 1, 4, -6], [-2, 3, -1, 3], [4, 5, -2, 4]]]
    maximum = mp.mpf(0)
    for hand, spin in product([-1, 1], [(1, 0), (1+2j, 2-3j)]):
        coarse, exact = full_surface(mp.mpf('1e-4'), hand, spin, B, currents, u, gamma)
        fine, same = full_surface(mp.mpf('1e-12'), hand, spin, B, currents, u, gamma)
        assert abs(same-exact) < mp.mpf('1e-70')
        assert abs(coarse-exact) < mp.mpf('2e-7')
        assert abs(fine-exact) < mp.mpf('2e-23'), (fine, exact)
        maximum = max(maximum, abs(fine-exact))
    return maximum


def charge_polynomials():
    s, r, t, E, B, D, C, j, k = sp.symbols('s r t E B D C j k', nonzero=True)
    A = lambda x: 2*x*x - 2*E*x + B + 1
    p, q = A(s), sp.expand(s*s*A(1/s))
    x = s+1/s
    c = 1/(E-x)
    a, b = c/s, c*s
    P = 3*c*c*(B-E*x+x*x-1)
    assert sp.factor(s*a*(P+3*(a-b))/(3*c**3)-p)==0
    assert sp.factor(s*b*(P-3*(a-b))/(3*c**3)-q)==0
    L = sp.Poly(sp.expand(s*(p*(j+C-D*s)+q*(k+C-D/s))), s)
    assert L.degree() == 4 and L.LC()==-2*D and L.TC()==-2*D
    assert sp.factor(L.as_expr()-s**4*L.as_expr().subs({s:1/s, j:k, k:j}, simultaneous=True))==0
    specialized = L.as_expr().subs({j:D*r-C, k:D/r-C})
    assert sp.factor(specialized - s*D*(r-s)*(p-q/(r*s)))==0
    for e1, e2 in product([-1, 1], repeat=2):
        h1, h2, charge = sp.symbols('h1 h2 charge')
        gap = h1+h2+charge-e1*h1-e2*h2-e1*e2*charge
        targets = {(1,1):0,(-1,-1):2*(h1+h2),(-1,1):2*(charge+h1),(1,-1):2*(charge+h2)}
        assert sp.expand(gap-targets[e1,e2])==0



def concavity_checks():
    E, B, x = sp.symbols('E B x', positive=True)
    W = (B+3)*x-4*E
    delta = (B-1)*sp.sqrt(x*x-4)/W
    Y = 2*(x*x-E*x+B-1)/W
    L = B+3-E*x
    N = B*B+10*B+21-4*E*E-3*(B+3)*x*x+2*E*x**3
    assert sp.factor(sp.diff(delta,x)*sp.sqrt(x*x-4)-4*(B-1)*L/W**2)==0
    derivative = sp.diff(sp.diff(Y,x)/sp.diff(delta,x),x)/sp.diff(delta,x)
    assert sp.factor(derivative+W**3*N/(8*(B-1)**2*L**3))==0
    assert sp.factor(sp.diff(N,x)+6*x*L)==0
    m,v,w = sp.symbols('m v w', positive=True)
    U = [m,m+v,m+w]
    subs = {E:sum(U), B:sum(a*b for a,b in combinations(U,2)), x:m+1/m}
    endpoint = (3*(m*m-1)**2*(2*m*m-1)/m**2 +
                2*(m*m-1)*(4*m**4-m*m-1)*(v+w)/m**3 +
                4*(m*m-1)*(v*v+w*w)+(11*m**4-4*m*m-3)*v*w/m**2 +
                4*m*(v*v*w+v*w*w)+v*v*w*w)
    assert sp.factor(N.subs(subs)-endpoint)==0
    assert sp.factor(L.subs(subs)-(m-1/m)*(v+w)-v*w)==0
    # Recover concavity directly from unordered intrinsic parameters and finite
    # divided slopes. Includes tiny spins, equal charges, and distinct charges.
    mp.mp.dps=55
    triples=[('1.01','1.01','1.01'),('1.2','1.200001','3.2'),
             ('1.1','2.3','1.5'),('6','4','7')]
    smallest = mp.inf
    total = 0
    for triple in triples:
        u = list(map(mp.mpf,triple))
        points = []
        for i in range(-30,31):
            s = mp.exp(mp.mpf(i)/31*mp.log(min(u)))
            c = 1/(sum(u)-s-1/s)
            a,b = c/s,c*s
            ks = [3*c*value-1-a-b for value in u]
            den = [1-(a+b)/2+kappa for kappa in ks]
            P = sum(i*j for i,j in combinations(den,2))/3+3*(a-b)**2/4
            p,q = a*(P+3*(a-b)), b*(P-3*(a-b))
            points.append(((p-q)/(p+q),(p*s+q/s)/(p+q)))
        points.sort()
        slopes = [(y1-y0)/(x1-x0) for (x0,y0),(x1,y1) in zip(points,points[1:])]
        for first, second in zip(slopes,slopes[1:]):
            assert first>second
            smallest=min(smallest,first-second)
            total+=1
    return total,smallest



def zero_weight_checks():
    E,B,D,C,R = sp.symbols('E B D C R', positive=True)
    V1,V2,V3 = sp.symbols('V1 V2 V3', positive=True)
    # The v_i on the collapsed-weight limit are U_i - R.
    e=3*R+V1
    b=3*R**2+2*R*V1+V2
    det=R**3+R**2*V1+R*V2+V3
    assert sp.expand(2*R**2-2*e*R+b+1-(V2+1-R**2))==0
    assert sp.factor((det/R-(b-1)/2-V3/R).subs(V2,R**2-1))==0
    h,P,Z=sp.symbols('h P Z')
    E=3+h
    B=3+2*h+P
    D=1+h+P+Z
    cap=(1+h)*Z-P**2/4
    xstar=2+cap/D
    W=(B+3)*xstar-4*E
    certified=P**3-4*P*h*Z+16*Z**2+2*h*P**2-8*h**2*Z+20*P*Z+12*P**2-8*h*Z+8*h*P-16*Z
    assert sp.factor(8*D*(2*D*(xstar**2-E*xstar+B-1)-W)/(B-1)-certified)==0
    a,b,c=sp.symbols('a b c', positive=True)
    hs=a+b+c
    ps=a*b+b*c+c*a
    zs=a*b*c
    cyc=[(a,b,c),(b,c,a),(c,a,b)]
    schur=sum((i*j)*(i*j-j*k)*(i*j-k*i) for i,j,k in cyc)
    assert sp.factor(ps**3-4*ps*hs*zs+16*zs**2-schur-7*zs**2)==0
    assert sp.factor(2*hs*ps**2-8*hs**2*zs+20*ps*zs-14*ps*zs -
                     2*sum(i**3*(j-k)**2 for i,j,k in cyc))==0
    m,v,w=sp.symbols('m v w', positive=True)
    wvals=[m-1,m+v-1,m+w-1]
    values={h:sum(wvals),P:sum(i*j for i,j in combinations(wvals,2)),Z:sp.prod(wvals)}
    assert sp.factor((cap-(m+1/m-2)*D).subs(values)+(v*w+1-m*m)**2/4)==0
    # All finite arithmetic of the ambiguity example is exact.
    wh=sp.Integer(4)
    d=(1+wh)**3
    e=3*(1+wh)
    cc=1+3*(wh+wh**2/2)
    bsum=2*cc+1
    A=lambda t:2*t*t-2*e*t+bsum+1
    inner=sp.Rational(4,5)
    outer=sp.Rational(5,8)
    assert inner*A(1/inner)/A(inner)==outer
    assert inner*outer==sp.Rational(1,2)
    b0=(1+3*wh)*wh**3-9*wh**4/4
    for ratio, momenta, area in [(inner,(63,sp.Rational(477,4)),sp.Rational(999,4)),
                                 (outer,(sp.Rational(329,8),163),sp.Rational(1823,8))]:
        assert momenta==(d*ratio-cc,d/ratio-cc)
        assert 2*momenta[0]+momenta[1]==sp.Rational(981,4)
        assert 1/ratio<1+wh and b0-d*(ratio+1/ratio-2)==area>0
    # Directly evaluate the signs at the area endpoint independently of the
    # symmetric-polynomial certificates, including approaching the scalar wall.
    ratios=[]
    for q in [('0.01','0.01','0.01'),('0.2','0.33','0.47'),('1','2','1.2'),
              ('4','4','4'),('2','2.8','3.6'),('0.25','1','1'),('1','3','5')]:
        weights=list(map(mp.mpf,q))
        u=[1+i for i in weights]
        e=sum(u)
        b=sum(i*j for i,j in combinations(u,2))
        d=mp.fprod(u)
        area=(1+sum(weights))*mp.fprod(weights)-sum(i*j for i,j in combinations(weights,2))**2/4
        assert area>0
        xmax=2+area/d
        ratio=(xmax-mp.sqrt(xmax*xmax-4))/2
        cs=1/(e-xmax)
        a,bb=cs/ratio,cs*ratio
        den=[3*cs*(i-xmax/2) for i in u]
        p0=sum(i*j for i,j in combinations(den,2))/3+3*(a-bb)**2/4
        p,q=a*(p0+3*(a-bb)),bb*(p0-3*(a-bb))
        value=d*(ratio*p+q/ratio)/(p+q)
        assert value>1
        ratios.append(value)
    return min(ratios)


def horizon_checks():
    # Direct angular integration on the cut uses its metric and all three fluxes.
    mp.mp.dps = 52
    maximum = mp.mpf(0)
    samples = [(mp.mpf(5)/17, mp.mpf(8)/17, [0]*3),
               (mp.mpf(31)/100, mp.mpf(30)/100, [mp.mpf(1)/20, -mp.mpf(1)/18, mp.mpf(1)/180]),
               (mp.mpf(1)/4, mp.mpf(1)/4, [mp.mpf(1)/12, 0, -mp.mpf(1)/12])]
    for a, b, ks in samples:
        assert kappa_squared(a, b, ks)>0
        c = mp.sqrt(a*b)
        U = [(1+a+b+x)/(3*c) for x in ks]
        E, B, D = sum(U), sum(i*j for i,j in combinations(U,2)), mp.fprod(U)
        C = 1 + sum(x-1 for x in U) + sum((i-1)*(j-1) for i,j in combinations(U,2))/2
        s = mp.sqrt(b/a)
        A = lambda t: B+1-2*E*t+2*t*t
        p, q = A(s), s*s*A(1/s)
        J = intrinsic_angular_charges(a, b, ks, 36)
        observed = [-sum(J[:, i]) for i in range(2)]
        residual = s*(p*(observed[0]+C-D*s)+q*(observed[1]+C-D/s))
        assert abs(residual)<mp.mpf('3e-32')
        maximum = max(maximum, abs(residual))
        if a>b:
            r = q/(p*s)
            assert 0<r<s<1
            assert min(U)>1/r
            equal_area = (1+sum(x-1 for x in U))*mp.fprod(x-1 for x in U)
            equal_area -= (sum((i-1)*(j-1) for i,j in combinations(U,2))/2)**2
            assert equal_area>(r+1/r-2)*D
            assert abs(p*(D*r-C)+q*(D/r-C)-sum(v*w for v,w in zip((p,q), observed)))<mp.mpf('3e-32')
    return maximum


if __name__ == '__main__':
    matrices = clifford_symbols()
    charge_polynomials()
    print('Exact Clifford projection of all ten field-strength components, both Hopf curls,')
    print('the signed BPS gaps, primitive slopes and reciprocal quartic identities passed.')
    count, gap = concavity_checks()
    print('Concavity certificate and endpoint polynomial passed;', count,
          'independent divided-slope inequalities, minimum gap', mp.nstr(gap,9))
    print('Zero-weight and sharpness checks passed; smallest independently evaluated D Y at seven area endpoints:',
          mp.nstr(zero_weight_checks(),10))
    print('Four full five-dimensional surface integrals, maximum absolute cutoff discrepancy:',
          mp.nstr(surface_checks(matrices), 9))
    print('Three independent intrinsic Komar/Maxwell integrations, largest quartic residual:',
          mp.nstr(horizon_checks(), 9))
