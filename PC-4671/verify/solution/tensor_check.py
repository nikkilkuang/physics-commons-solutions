"""Check the master equation in four coordinates, exactly, using Taylor coefficients.

No toric curvature identity or formula for the homogeneous operator is used to
compute the measured residual. The predictions enter only in main().
"""
from fractions import Fraction as Q


class Jet:
    """Bivariate Taylor polynomial through degree 6, with one dual parameter."""
    order = 6
    eps_order = 1

    def __init__(self, coeffs=None):
        self.c = coeffs or {}

    @classmethod
    def number(cls, x):
        if isinstance(x, cls):
            return x
        return cls({(0, 0, 0): x}) if x else cls()

    def __neg__(self):
        return Jet({i: -v for i, v in self.c.items()})

    def __add__(self, other):
        other = Jet.number(other)
        ret = self.c.copy()
        for i, v in other.c.items():
            value = ret.get(i, 0) + v
            if value:
                ret[i] = value
            else:
                ret.pop(i, None)
        return Jet(ret)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-Jet.number(other))

    def __rsub__(self, other):
        return Jet.number(other) + (-self)

    def __mul__(self, other):
        if not isinstance(other, Jet):
            return Jet({i: v*other for i, v in self.c.items()}) if other else Jet()
        ret = {}
        for (i, j, n), v in self.c.items():
            for (k, l, h), w in other.c.items():
                if i+j+k+l <= self.order and n+h <= self.eps_order:
                    key = (i+k, j+l, n+h)
                    ret[key] = ret.get(key, 0) + v*w
        return Jet({i: v for i, v in ret.items() if v})

    __rmul__ = __mul__

    def __pow__(self, n):
        if n == 0:
            return Jet.number(1)
        if n < 0:
            return self.inverse() ** (-n)
        if n == 1:
            return self
        half = self**(n//2)
        square = half * half
        return square*self if n % 2 else square

    def inverse(self):
        constant = self.c[(0, 0, 0)]
        reciprocal = Q(1)/constant if isinstance(constant,(int,Q)) else constant**(-1)
        nilpotent = (-self+constant)*reciprocal
        total = term = Jet.number(1)
        for _ in range(self.order+self.eps_order):
            term = term*nilpotent
            total = total+term
        return total*reciprocal

    def derivative(self, axis):
        # Coordinates 2,3 are the torus angles and every coefficient is invariant.
        if axis >= 2:
            return Jet()
        out = {}
        for key, value in self.c.items():
            n = key[axis]
            if n:
                target = list(key)
                target[axis] -= 1
                out[tuple(target)] = n*value
        return Jet(out)


def inverse2(mat):
    a, b = mat[0]
    c, d = mat[1]
    invdet = (a*d-b*c).inverse()
    return [[d*invdet, -b*invdet], [-c*invdet, a*invdet]]


def base_hessian(A, B, scale, x0, y0, m, ell):
    # A and B denote A^2 and B^2 in the paper. Differentiate all four
    # affine logarithms in the original incident facet coordinates (x,y).
    x = x0+Jet({(1, 0, 0): 1})
    y = y0+Jet({(0, 1, 0): 1})
    r, w = (A*x+B*y)*Q(1,2), (-A*x+B*y)*Q(1,2)
    dr, dw = (A/2, B/2), (-A/2, B/2)
    eps = Jet({(0, 0, 1): 1})
    terms = [(x, (1,0), 1), (y, (0,1), 1), (x+y, (1,1), -1), (2*r, (A,B), 1)]
    coeffs = [(v.inverse()*Q(sign,2), n) for v,n,sign in terms]
    coeffs.append(((1+scale*r).inverse()*(-scale), dr))
    mat = [[sum(c*n[i]*n[j] for c,n in coeffs) for j in range(2)] for i in range(2)]
    # Add eps times the Hessian of r^(m-ell) w^ell.
    power = m-ell
    rr = power*(power-1)*r**(power-2)*w**ell if power >= 2 else Jet()
    rw = power*ell*r**(power-1)*w**(ell-1) if power and ell else Jet()
    ww = ell*(ell-1)*r**power*w**(ell-2) if ell >= 2 else Jet()
    for i in range(2):
        for j in range(2):
            mat[i][j] += eps*(rr*dr[i]*dr[j] + rw*(dr[i]*dw[j]+dw[i]*dr[j]) + ww*dw[i]*dw[j])
    return mat


def blockdiag(p, q):
    return [[p[i][j] if i < 2 and j < 2 else
             q[i-2][j-2] if i >= 2 and j >= 2 else Jet()
             for j in range(4)] for i in range(4)]


def tensor_curvature(H):
    U = inverse2(H)
    metric, inverse = blockdiag(H, U), blockdiag(U, H)
    axes = range(4)
    gamma = [[[sum(inverse[i][l]*(metric[l][h].derivative(j)
                                  + metric[l][j].derivative(h)
                                  - metric[j][h].derivative(l)) for l in axes)*Q(1,2)
               for h in axes] for j in axes] for i in axes]
    # det(metric)=1, so Gamma^i_{ij}=0 identically. Derivatives consume
    # two Taylor orders in Ricci and four more in the master equation.
    ric = [[sum(gamma[k][i][j].derivative(k) for k in axes)
            - sum(gamma[k][i][l]*gamma[l][j][k] for k in axes for l in axes)
            for j in axes] for i in axes]
    raised = [[sum(inverse[i][k]*ric[k][j] for k in axes) for j in axes] for i in axes]
    scalar = sum(raised[i][i] for i in axes)
    norm = sum(raised[i][j]*raised[j][i] for i in axes for j in axes)
    return U, raised, scalar, norm


def tensor_residual(H):
    U, raised, scalar, norm = tensor_curvature(H)

    def grad(f):
        return [sum(U[i][j]*f.derivative(j) for j in range(2)) for i in range(2)]

    def div(vector):
        return sum(v.derivative(i) for i,v in enumerate(vector))

    gr = grad(scalar)
    potential = Q(1,2)*div(gr) + (2*norm - scalar*scalar)*Q(1,3)
    flux = [sum(raised[i][j]*gr[j] for j in range(2)) for i in range(2)]
    return div(grad(potential)) + div(flux)


if __name__ == "__main__":
    from indicial import indicial, z
    import sympy as sp

    tests = [
        # A^2, B^2, scale s, point in facet moment coordinates, exponent and angle.
        (Q(1,2), Q(1,3), 0, 2, 3, 2, 0),
        (Q(1,2), Q(1,3), 0, 2, 1, 2, 2),
        (Q(2,5), Q(3,5), 0, 1, 3, 4, 1),
        (Q(2,3), Q(1,2), 0, 2, 5, 5, 3),
        (Q(1,6), Q(1,6), 0, 3, 2, 3, 2),
        (Q(1,2), Q(1,3), Q(2,7), 2, 3, 2, 0),
        (Q(1,2), Q(1,3), Q(-1,7), 3, 1, 2, 0),
    ]
    for A,B,scale,x,y,m,ell in tests:
        residual = tensor_residual(base_hessian(A,B,scale,x,y,m,ell))
        baseline = residual.c.get((0,0,0),0)
        assert baseline == 0, baseline
        if scale == 0:
            rho, angle = (A*x+B*y)/2, (-A*x+B*y)/(A*x+B*y)
            angular = (1-z*z)*((A+B)/2+(A-B)*z/2)
            predicted = rho**(m-4)*indicial(z**ell, m, angular).subs(z, angle)
            measured = residual.c.get((0,0,1),0)
            assert sp.Rational(measured) == predicted, (measured,predicted)
            print(f"A2={A} B2={B} m={m} l={ell}: tensor variation = {measured}")
        else:
            print(f"A2={A} B2={B} s={scale}: exact master residual = {baseline}")

    # A genuinely nonlinear test of the independent affine polynomial calculation.
    # At grade 2 the radial factor of E is r^(2*(m-1)-3).
    from resonance import master_coefficients
    Jet.eps_order = 2
    for k0,m,ell,x,y in [(Q(1,6),2,2,3,2), (Q(2,7),4,3,2,5)]:
        residual = tensor_residual(base_hessian(k0,k0,0,x,y,m,ell))
        rho, angle = k0*(x+y)/2, Q(y-x,y+x)
        prediction = rho**(2*m-5)*master_coefficients(m,z**ell,sp.Rational(k0))[2].subs(z,angle)
        measured = residual.c.get((0,0,2),0)
        assert sp.Rational(measured) == prediction, (measured,prediction)
        print(f"k={k0} m={m} l={ell}: quadratic tensor coefficient = {measured}")
