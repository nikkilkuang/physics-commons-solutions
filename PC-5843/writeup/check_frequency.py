"""Local identities for the rank-deficient cylinder equation at an STU ring."""
import sympy as sp


def check(expr):
    assert sp.expand(expr) == 0, expr


def divergence_and_kernel():
    s, y1, y2, y3 = coords = sp.symbols("s y1 y2 y3")
    angles = coords[1:]
    h = sp.Matrix([sp.Function(f"h{i}")(*coords) for i in range(3)])
    current = sp.Matrix([sp.Function(f"j{i}")(*coords) for i in range(3)])
    # current already includes the volume density.
    div = sum(current[i].diff(y) for i, y in enumerate(angles))
    jacobi = div - h.dot(current.diff(s)) + h.diff(s).dot(current)
    check(jacobi - (div - h.dot(current).diff(s) + 2*h.diff(s).dot(current)))

    # Lie transport in angular coordinates, with h(U)=-1.
    u1, u2 = sp.symbols("U1 U2")
    U = sp.Matrix([u1, u2, (-1-h[0]*u1-h[1]*u2)/h[2]])
    dh = sp.Matrix(3, 3, lambda i, j: h[j].diff(angles[i])-h[i].diff(angles[j]))
    B = dh - h*h.diff(s).T + h.diff(s)*h.T
    lie = sp.Matrix([
        sum(U[i]*h[j].diff(angles[i])+h[i]*U[i].diff(angles[j]) for i in range(3))
        for j in range(3)
    ])
    for term in h.diff(s)+lie-B.T*U+h.diff(s).dot(U)*h:
        assert sp.cancel(term) == 0

    # Schur complement on an arbitrary angular coframe orthonormal at a point.
    h1, h2, h3 = sp.symbols("h1 h2 h3", real=True)
    normal = sp.Matrix([h1, h2, h3])
    length_sq = normal.dot(normal)
    A = sp.eye(3)-normal*normal.T/length_sq
    assert (A*normal).applyfunc(sp.factor) == sp.zeros(3, 1)
    assert (A*A-A).applyfunc(sp.factor) == sp.zeros(3)
    rate = sp.Matrix(sp.symbols("h1_s h2_s h3_s"))
    As = sum((A.diff(hi)*ri for hi, ri in zip(normal, rate)), sp.zeros(3))
    assert (As*normal+A*rate).applyfunc(sp.factor) == sp.zeros(3, 1)
    print("Density divergence, transported null covector and rank-two variation: exact.")


def stress_moving_kernel():
    # At the chosen point beta=e3. Rotate the null direction towards e1.
    t, r, speed = sp.symbols("t r speed", positive=True)
    beta = sp.Matrix([sp.sin(speed*t), 0, sp.cos(speed*t)])
    proj = sp.eye(3)-beta*beta.T
    As = proj.diff(t).subs(t, 0)
    small, large = r**sp.Rational(5, 2), r**sp.Rational(3, 2)
    derivative = sp.Matrix([small, 0, large])
    ratio = -derivative.dot(As*derivative)/(r*small**2)
    assert sp.simplify(ratio.subs(speed, r)-2/r) == 0
    assert sp.simplify(ratio.subs(speed, small/sp.sqrt(r))-2) == 0

    # In the physical Schur complement the leading horizontal scalar gradient
    # generates a rotation by ninety degrees; this part cancels in the cross term.
    x, y, u, p, q = sp.symbols("x y u p q", real=True)
    gradient = sp.Matrix([x, y])
    quarter_turn = sp.Matrix([[0, -1], [1, 0]])
    rotation = quarter_turn*(gradient+u*sp.Matrix([p, q]))
    assert sp.expand(gradient.dot(rotation)-u*(-x*q+y*p)) == 0
    print("Moving-kernel stress: generic ratio 2/r, bounded-speed ratio 2; "
          "horizontal gradient cross term cancels exactly.")


def energy_identities():
    # The two integration-by-parts formulas hold modulo the displayed angular
    # divergences, also for a degenerate symmetric angular principal matrix.
    s, x, y = args = sp.symbols("s x y")
    spatial = [x, y]
    def function(symbol):
        return sp.Function(symbol)(*args)
    def grad(expr):
        return sp.Matrix([expr.diff(i) for i in spatial])
    def div(vector):
        return sum(entry.diff(coord) for entry, coord in zip(vector, spatial))

    a, v, first, mixed, second = map(function, ["a", "v", "A11", "A12", "A22"])
    A = sp.Matrix([[first, mixed], [mixed, second]])
    c = sp.Symbol("c", positive=True)
    tvel, dv = v.diff(s), grad(v)
    flux = A*dv
    remainder = (a*tvel).diff(s) + div(flux) - c*v
    density = a*tvel**2+dv.dot(flux)+c*v**2
    difference = 2*a*tvel**2-density
    check((a*v*tvel).diff(s)-density-v*remainder+div(v*flux))
    check(difference.diff(s)+a.diff(s)*tvel**2+dv.dot(A.diff(s)*dv)
          -2*tvel*remainder+2*div(tvel*flux))
    # Conjugation of the two radial derivatives in the frozen equation.
    field = sp.exp(-s/2)*v
    assert sp.simplify(sp.exp(s/2)*(field.diff(s, 2)+field.diff(s))
                       -v.diff(s, 2)+v/4) == 0
    print("Both cylinder energy identities and the positive conjugated mass: exact.")


if __name__ == "__main__":
    divergence_and_kernel()
    stress_moving_kernel()
    energy_identities()
