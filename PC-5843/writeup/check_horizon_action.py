"""Limiting horizon data and the period/transport arguments of Section 14."""
import sympy as sp


def unequal_speed():
    gamma, delta, speed, grad = sp.symbols("Gamma delta C grad", positive=True)
    horizon_electric = delta/gamma**2
    k_square = speed**2*gamma-delta**2/gamma**2
    # d log(Delta) - beta = -(d Gamma + k-flat)/Gamma, k(Gamma)=0.
    W = horizon_electric**2+(grad+k_square)/gamma**2
    assert sp.factor(W-speed**2/gamma-grad/gamma**2) == 0
    left, right = sp.symbols("left right", positive=True)
    gap = W.subs({grad: 0, gamma: left})-W.subs({grad: 0, gamma: right})
    assert sp.factor(gap-speed**2*(right-left)/(left*right)) == 0


def central_drift():
    delta, b = sp.symbols("delta b", positive=True)
    # In an oriented physical orthonormal coframe Z1=dy3 and j0=-dy1^dy2.
    m = sp.diag(1, 1, 1+b**2/delta**2)
    unit_kernel = -1/sp.sqrt(m.det())
    drift = b/(delta**2+b**2)
    ratio = -b/(delta*sp.sqrt(delta**2+b**2))
    assert sp.simplify(ratio*unit_kernel-drift) == 0
    assert sp.simplify(m[2, 2]*unit_kernel**2-1) == 0
    # If the limiting drift does not commute with a generator, boundedness
    # alone does not remove a logarithmic phase.
    c, k = sp.symbols("c k", positive=True)
    rotating = sp.Matrix([sp.cos(k*sp.log(c)), sp.sin(k*sp.log(c))])
    rotation = sp.Matrix([[0, -1], [1, 0]])
    assert c*rotating.diff(c)-k*rotation*rotating == sp.zeros(2, 1)
    assert sp.trigsimp(rotating.dot(rotating)) == 1
    # In a varying level basis, only the lattice-normalized combinations
    # give the same primitive rotations at every positive radius.
    basis = sp.Matrix([[1+c, c], [c**2, 1+c+c**2]])
    periods = basis.inv()
    assert periods.subs(c, 0) == sp.eye(2)
    assert (basis*periods-sp.eye(2)).applyfunc(sp.factor) == sp.zeros(2)
    assert periods.diff(c).subs(c, 0) != sp.zeros(2)


if __name__ == "__main__":
    unequal_speed()
    central_drift()
    print("Unequal-axis lapse-speed gap, homogeneous central drift, logarithmic "
          "countercheck and smooth primitive period normalization: exact.")
