"""Check the full nonlinear STU equations on the first two highest harmonics of (409)."""

import mpmath as mp

from check_charged_modes import cone_polynomial
from stu_quadratic_exact import prove_coefficients


def trace(matrix):
    return matrix[0, 0]+matrix[1, 1]


def determinant(matrix):
    return matrix[0, 0]*matrix[1, 1]-matrix[0, 1]*matrix[1, 0]


def monomial_hessian(beta, gamma):
    return mp.matrix([[beta**2, beta*gamma], [beta*gamma, gamma*(gamma-1)]])


def physical_rows(a, centered, n, j):
    """48 times the metric row and the two centered Maxwell rows at order n."""
    basis = mp.matrix([[1/mp.sqrt(2), 1/mp.sqrt(6)],
                       [-1/mp.sqrt(2), 1/mp.sqrt(6)], [0, -2/mp.sqrt(6)]])
    c = mp.matrix(centered)
    L = a*j*(j+1)
    v = L-n*n
    mixed = v*v+(1-4*L)*v-L
    matrix = mp.matrix(3)
    matrix[0, 0] = a**4*cone_polynomial(n+1, 1/a, 0, j*(j+1))-24*mp.fdot(c, c)*L*L
    projected = basis.T*c
    matter = (v*v-(1+2*a)*n*n/3)*mp.eye(2)+4*n*n*basis.T*mp.diag(c)*basis
    for i in range(2):
        matrix[i+1, 0] = mixed*projected[i]/3
        matrix[0, i+1] = -8*mixed*projected[i]
        for h in range(2):
            matrix[i+1, h+1] = matter[i, h]
    return matrix, basis


def nonlinear_equations(a, centered, n, j, seed, correction, at):
    """Densitized coordinate formula in P=s+S, Q=v+V; evaluate at P=0, Q=1."""
    C = 1/a
    beta_seed, gamma_seed = C*n, C*n-j
    c = centered
    unit = mp.eye(2)

    def metric(u):
        return (monomial_hessian(C, C)
                + seed[0]*u*monomial_hessian(C+beta_seed, C+gamma_seed)
                + correction[0]*u**2*monomial_hessian(C+2*beta_seed, C+2*gamma_seed))

    def differential(terms, beta, gamma, u):
        # terms are the Taylor coefficients of F around "at".
        # Compute grad and Hessian of exp(beta P) Q^gamma F(u),
        # with u=amplitude exp(beta_seed P) Q^gamma_seed.
        offset = u-at
        value = mp.polyval(terms[::-1], offset)
        first = mp.polyval([k*v for k, v in enumerate(terms) if k][::-1], offset)
        second = mp.polyval([k*(k-1)*v for k, v in enumerate(terms) if k >= 2][::-1],
                            offset)
        euler, euler2 = u*first, u*u*second+u*first
        grad = mp.matrix([beta*value+beta_seed*euler, gamma*value+gamma_seed*euler])
        pp = beta**2*value+2*beta*beta_seed*euler+beta_seed**2*euler2
        pq = (beta*gamma*value+(beta*gamma_seed+gamma*beta_seed)*euler
              +beta_seed*gamma_seed*euler2)
        qq = (gamma*(gamma-1)*value+(2*gamma-1)*gamma_seed*euler
              +gamma_seed**2*euler2)
        return grad, mp.matrix([[pp, pq], [pq, qq]])

    log_volume = mp.taylor(lambda u: mp.log(-determinant(metric(u))), at, 6)

    def ricci(u):
        hessian = differential(log_volume, 0, 0, u)[1]
        hessian[1, 1] -= 2*C-2   # det h = x^2 Q^{-2} det(metric)
        return -metric(u)**-1*hessian/2

    scalar = mp.taylor(lambda u: 2*trace(ricci(u)), at, 4)

    def scalar_hessian(u):
        return metric(u)**-1*differential(scalar, -C, -C, u)[1]

    w = mp.taylor(lambda u: trace(scalar_hessian(u))/2-8*determinant(ricci(u))/3,
                  at, 2)
    inv = metric(at)**-1
    gradient = differential(scalar, -C, -C, at)[0]
    minimal = (trace(inv*differential(w, -2*C, -2*C, at)[1]+ricci(at)*scalar_hessian(at))
               +(gradient.T*inv*gradient)[0]/2)

    def forms(u):
        inverse = metric(u)**-1
        return [inverse*(mp.matrix([[0, 0], [0, -C*c[i]]])
                         +seed[i+1]*u*monomial_hessian(beta_seed, gamma_seed)
                         +correction[i+1]*u*u*monomial_hessian(2*beta_seed, 2*gamma_seed))
                for i in range(3)]

    def stress_density(u):
        total = mp.matrix(2)
        for field in forms(u):
            half_trace = trace(field)/2
            total += half_trace*(field-half_trace*unit)-determinant(field)*unit/6
        h = metric(u)
        return determinant(h)*total*h**-1

    stress = 0
    for row in range(2):
        for col in range(2):
            terms = mp.taylor(lambda u: stress_density(u)[row, col], at, 2)
            hessian = differential(terms, -C, -C-2+row+col, at)[1]
            stress += hessian[row, col]
    stress /= determinant(metric(at))
    gravity = -2*minimal+48*stress

    fields = forms(at)
    mean_det = sum(determinant(field) for field in fields)/3
    R = ricci(at)
    maxwell = []
    for i, field in enumerate(fields):
        terms = mp.taylor(lambda u: trace(forms(u)[i]), at, 2)
        laplace = trace(inv*differential(terms, -C, -C, at)[1])
        wedge = trace(R)*trace(field)-trace(R*field)
        maxwell.append(laplace-2*wedge/3+4*(determinant(field)-mean_det))
    # Independent species coordinates for comparison with (340).
    return mp.matrix([gravity, (maxwell[0]-maxwell[1])/mp.sqrt(2),
                      (maxwell[0]+maxwell[1]-2*maxwell[2])/mp.sqrt(6)])


def nonlinear_check():
    mp.mp.dps = 95
    a = mp.mpf(1)/5
    n, j = 33, 71
    # The positive quadratic root evaluated without subtractive cancellation.
    A, B, C = map(mp.mpf, [691924509375, 64294134784825, -5159326816432])
    e = mp.sqrt(-2*C/(B+mp.sqrt(B*B-4*A*C)))
    centered = [e/6, 0, -e/6]
    first, basis = physical_rows(a, centered, n, j)
    relative = mp.lu_solve(first[1:, 1:], -first[1:, 0])
    seed = [mp.mpf(1), *list(basis*relative)]
    empty = [mp.mpf(0)]*4
    assert mp.norm(first*mp.matrix([1, *relative])) < mp.mpf("1e-81")
    base = nonlinear_equations(a, centered, n, j, seed, empty, 0)
    assert mp.norm(base) < mp.mpf("1e-85")

    def observe(correction, step):
        plus = nonlinear_equations(a, centered, n, j, seed, correction, step)
        minus = nonlinear_equations(a, centered, n, j, seed, correction, -step)
        return (plus-minus)/(2*step), (plus+minus-2*base)/(2*step**2)

    first_derivative, source = observe(empty, mp.mpf("1e-25"))
    assert mp.norm(first_derivative) < mp.mpf("1e-22")
    second, _ = physical_rows(a, centered, 2*n, 2*j)
    result = mp.lu_solve(second, -source)
    correction = [result[0], *list(basis*result[1:, :])]
    _, remaining = observe(correction, mp.mpf("3e-26"))
    relative_error = mp.norm(remaining)/mp.norm(source)
    assert relative_error < mp.mpf("1e-37")
    exact_intervals = prove_coefficients()
    def to_mpf(fraction):
        return mp.mpf(fraction.numerator)/fraction.denominator
    disagreement = max(abs(v-to_mpf((lo+hi)/2))
                       for v, (lo, hi) in zip(correction, exact_intervals))
    assert disagreement < mp.mpf("1e-35")
    print("Order-66 highest harmonic for unit order-33 metric input.")
    print("Metric and three centered magnetic potential coefficients:",
          ", ".join(mp.nstr(v, 17) for v in correction))
    print("Direct nonlinear curvature, stress and Maxwell evaluation: relative quadratic residual",
          mp.nstr(relative_error, 5))
    print("Absolute coefficient discrepancy from the exact independent polar calculation:",
          mp.nstr(disagreement, 5))


if __name__ == "__main__":
    nonlinear_check()
