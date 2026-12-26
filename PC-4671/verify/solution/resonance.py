"""Exact nonlinear angular-degree obstruction and the first resonant branch.

The first calculation keeps the highest power of w for an input w^m.
The second uses both affine divergences, retaining the full angular polynomial.
"""
import sympy as sp
from indicial import z, m, k, eigenvalue

cubic = 6*k**3 - 22*k**2 + 10*k - 1


def factored(mat):
    return mat.applyfunc(sp.factor)


def top_coefficients():
    # X = diag(r,w), Y = eps*w^m/r. Write U = X * sum(C_n Y^n) * X/r
    # at the top degree in w. The update to the Hessian is rank one.
    A = sp.Matrix([[1,1], [1,1-k]])
    B = sp.diag(0, m*(m-1))
    Cs = [A, factored(-A*B*A), factored(A*B*A*B*A)]
    ones = sp.ones(2,1)

    def powers(h, n):
        return sp.Matrix([-h-n, n*m])

    Bs, scalar = [], []
    for n, C in enumerate(Cs):
        p = factored(-(C*(powers(1,n)+ones)+C.diagonal().T)/2)
        curv = factored(p*powers(1,n).T+sp.diag(*p))
        Bs.append(curv)
        scalar.append(sp.factor(2*curv.trace()))

    def gradflux(h, f):
        return [factored(sum((Cs[j]*powers(h,n-j)*f[n-j] for j in range(n+1)),
                             sp.zeros(2,1))) for n in range(3)]

    def div(h, vec):
        return [sp.factor((powers(h,n)+ones).dot(v)) for n,v in enumerate(vec)]

    gr = gradflux(1,scalar)
    lap = div(2,gr)
    det = [sum(Bs[j][0,0]*Bs[n-j][1,1]-Bs[j][0,1]*Bs[n-j][1,0]
               for j in range(n+1)) for n in range(3)]
    potential = [sp.factor(lap[n]/2-sp.Rational(8,3)*det[n]) for n in range(3)]
    flux = gradflux(2,potential)
    for n in range(3):
        flux[n] += sum((Bs[j]*gr[n-j] for j in range(n+1)),sp.zeros(2,1))
    return div(3,flux)


def master_series(nstep, profiles, parameter, reducer=sp.expand, *, with_scalar=False):
    """Stripped coefficients of the master residual on a homogeneous series.

    The term at eps^j in the input potential is r^(1+j*nstep)*profiles[j].
    The term at eps^j in the residual is r^(-3+j*nstep) times the output.
    Set reducer to polynomial remainder arithmetic for an algebraic parameter.
    """
    count = len(profiles)-1
    angular = parameter*(1-z*z)
    base = sp.Matrix([[1,z],[z,z*z+angular]])
    expand = reducer

    def der(val, weight, axis):
        dz = sp.diff(val,z)
        return expand(dz if axis == 1 else weight*val-z*dz)

    hessians = [sp.zeros(2)]
    for n in range(1,count+1):
        weight = 1+n*nstep
        grad_p = [der(profiles[n],weight,i) for i in range(2)]
        hessians.append(sp.Matrix(2,2,lambda i,j: der(grad_p[j],weight-1,i)))
    U = [base]
    for n in range(1,count+1):
        update = sum((U[n-j]*hessians[j] for j in range(1,n+1)),sp.zeros(2))
        U.append((-update*base).applyfunc(expand))
    B = []
    for n,C in enumerate(U):
        weight = n*nstep
        P = [-sum(der(C[i,j],weight+1,j) for j in range(2))/2 for i in range(2)]
        B.append(sp.Matrix(2,2,lambda i,j: der(P[i],weight,j)))
    scalar = [2*b.trace() for b in B]

    def gradflux(f, weight):
        q = [sp.Matrix([der(v,weight+n*nstep,i) for i in range(2)]) for n,v in enumerate(f)]
        return [sum((U[j]*q[n-j] for j in range(n+1)),sp.zeros(2,1)).applyfunc(expand)
                for n in range(count+1)]

    def div(v, weight):
        return [sum(der(q[i],weight+n*nstep,i) for i in range(2)) for n,q in enumerate(v)]

    grad_scalar = gradflux(scalar,-1)
    lap = div(grad_scalar,-1)
    potential = []
    for n in range(count+1):
        det = sum(B[j][0,0]*B[n-j][1,1]-B[j][0,1]*B[n-j][1,0] for j in range(n+1))
        potential.append(expand(lap[n]/2-sp.Rational(8,3)*det))
    flux = gradflux(potential,-2)
    for n in range(count+1):
        flux[n] += sum((B[j]*grad_scalar[n-j] for j in range(n+1)),sp.zeros(2,1))
    residual = [expand(v) for v in div(flux,-2)]
    return (scalar, residual) if with_scalar else residual


def master_coefficients(degree, p, parameter, count=2):
    """E(g0+eps*r^degree*p(z)) coefficients through eps^count."""
    return master_series(degree-1,[0,p]+[0]*(count-1),parameter)


def legendre_coeffs(poly):
    result = {}
    poly = sp.expand(poly)
    while poly != 0:
        ell = sp.degree(poly,z)
        basis = sp.legendre(ell,z)
        coeff = poly.coeff(z,ell)/basis.coeff(z,ell)
        result[ell] = sp.factor(coeff)
        poly = sp.expand(poly-coeff*basis)
    return result


def resultant_check():
    e0,e1,e2 = top_coefficients()
    assert e0 == 0
    assert sp.factor(e1-eigenvalue(m,m*(m+1),k)) == 0
    for deg in (2,3,4):
        measured = master_coefficients(deg,z**deg,sp.Rational(2,5))[2].coeff(z,2*deg)
        assert measured == e2.subs({m:deg,k:sp.Rational(2,5)})
    common = m**2*(m-1)**2*(k-1)
    p = sp.cancel(6*e1/common)
    q = sp.cancel(3*e2/(2*common))
    result = sp.Poly(sp.resultant(p,q,k),m,domain=sp.ZZ)
    reduced = result.exquo(sp.Poly((m+1)**2,m)).primitive()[1]
    if reduced.LC() < 0:
        reduced = -reduced
    residues = [int(reduced.eval(j)) % 7 for j in range(7)]
    assert reduced.degree() == 20 and 0 not in residues
    print("Top-degree resultant, normalized quotient: degree", reduced.degree())
    print("Residues for m=0,...,6 modulo 7:", residues)


def branch_check(degree, ell, polynomial, left, right):
    assert polynomial.subs(k,left)*polynomial.subs(k,right) < 0
    assert sp.count_roots(polynomial,left,right) == 1
    print(f"Resonance ({degree},{ell}) in ({left},{right}); polynomial: {polynomial}")
    # There are no extra low-jet freedoms in the triangular space.
    for m0 in range(2,degree+1):
        for l0 in range(m0):
            if (m0,l0)==(2,0) or (m0,l0)==(degree,ell):
                continue
            assert sp.gcd(eigenvalue(m0,l0*(l0+1),k),polynomial,k) == 1
    eps0,eps1,eps2 = master_coefficients(degree,sp.legendre(ell,z),k)
    assert eps0 == 0
    assert sp.factor(eps1 - eigenvalue(degree,ell*(ell+1),k)*sp.legendre(ell,z)) == 0
    assert sp.rem(eps1,polynomial,k) == 0
    correction = 0
    print(f"For s=0, eps^2*r^{2*degree-1} correction coefficients modulo the cubic:")
    for j, forcing in sorted(legendre_coeffs(eps2).items()):
        ev = eigenvalue(2*degree-1,j*(j+1),k)
        coeff = sp.factor(sp.rem(-forcing*sp.invert(ev,polynomial,k),polynomial,k))
        print(f"  P_{j}: {coeff}")
        correction += coeff*ev*sp.legendre(j,z)
    assert sp.rem(sp.expand(eps2+correction),polynomial,k) == 0


def independent_root_bounds(degree, low, high, decimal_bounds):
    from fractions import Fraction as F
    if degree == 3:
        poly = lambda x: ((6*x-22)*x+10)*x-1
    else:
        poly = lambda x: ((-75*x+213)*x-135)*x+23
    lo, hi = F(low), F(high)
    sign = poly(lo) > 0
    assert (poly(hi)>0) != sign
    for _ in range(60):
        mid = (lo+hi)/2
        if (poly(mid)>0) == sign:
            lo = mid
        else:
            hi = mid
    scale = 10**12
    lower = (lo*scale).__floor__()
    upper = (hi*scale).__ceil__()
    assert (lower,upper) == decimal_bounds
    print(f"k in ({lower}/10^12, {upper}/10^12) by exact rational bisection.")


def high_angular_branch_check():
    n,t = sp.symbols("n t",positive=True)
    expr = 6*eigenvalue(n+1,n*(n+1),1-t/n)
    p3 = sp.cancel(-expr.subs(t,3)*n**2/(3*(n+1)**2))
    p5 = sp.cancel(expr.subs(t,5)*n**2/(5*(n+1)**2))
    for p in (p3,p5):
        assert sp.degree(p,n)==4
        assert all(c>0 for c in sp.Poly(p.subs(n,n+9),n).all_coeffs())
    assert sp.factor(sp.limit(expr/n**4,n,sp.oo)-3*t*(t-4)*(t-2)*(t+2)) == 0
    # Independent polynomial root count for the first member.
    lo,hi = sp.Rational(4,9),sp.Rational(2,3)
    assert sp.count_roots(eigenvalue(10,90,k),lo,hi) == 1
    print("High odd modes: opposite signs at k=1-5/n and 1-3/n for all n>=9.")


if __name__ == "__main__":
    resultant_check()
    high_angular_branch_check()
    odd = 23-135*k+213*k*k-75*k**3
    for data in [
        (3,2,cubic,sp.Rational(1,7),sp.Rational(1,6),(143573873253,143573873254)),
        (4,3,odd,sp.Rational(2,7),sp.Rational(3,10),(287854226376,287854226377)),
    ]:
        branch_check(*data[:5])
        independent_root_bounds(data[0],str(data[3]),str(data[4]),data[5])
