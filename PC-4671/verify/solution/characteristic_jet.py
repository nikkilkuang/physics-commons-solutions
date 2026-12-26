"""Direct curvature test of the four-derivative bound on a complex null phase."""

from fractions import Fraction as Q
from math import factorial

from curvature_functional import make_g, matrix
from tensor_check import Jet, inverse2, tensor_residual


def product(u, v):
    a, b = u
    c, d = v
    return a*c-b*d, a*d+b*c


def derivative(pair, i):
    return tuple(f.derivative(i) for f in pair)


def null_phase(g, seed):
    # The positive Hessian at the origin has determinant one. Solve S_y = W S_x
    # along the branch W=(H_xy+i sqrt(det H))/H_xx, with complex Cauchy data.
    H = matrix(lambda i,j: g.derivative(i).derivative(j))
    delta = H[0][0]*H[1][1]-H[0][1]**2-1
    assert (0,0,0) not in delta.c
    root = Jet.number(1)
    term = Jet.number(1)
    for d in range(1, Jet.order+1):
        term = term*delta*Q(3-2*d,2*d)
        root += term
    inv = H[0][0].inverse()
    slope = H[0][1]*inv, root*inv
    phase = (Jet({(1,0,0): Q(1), (3,0,0): Q(seed,5)}),
             Jet({(2,0,0): Q(1,seed+1)}))
    for j in range(Jet.order):
        rhs = product(slope, derivative(phase,0))
        for f,r in zip(phase,rhs):
            for i in range(Jet.order-j):
                val = r.c.get((i,j,0),0)
                if val:
                    f.c[i,j+1,0] = val/(j+1)
    # Check in the original inverse matrix, off the point through degree seven.
    U = inverse2(H)
    components = [derivative(phase,i) for i in range(2)]
    tests = [product(components[i],components[j]) for i in range(2) for j in range(2)]
    for part in range(2):
        eikonal = sum(U[i][j]*tests[2*i+j][part] for i in range(2) for j in range(2))
        assert all(i+j>=Jet.order for i,j,_ in eikonal.c)
    return phase, H


def test(seed, jet_phase):
    Jet.order, Jet.eps_order = 8,1
    phase, H = null_phase(make_g(seed),seed)
    if not jet_phase:
        phase = tuple(Jet({p:v for p,v in f.c.items() if sum(p[:2])==1}) for f in phase)
    eps = Jet({(0,0,1):Q(1)})
    power = Jet.number(1), Jet()
    coefficients = {}
    for degree in range(1,9):
        power = product(power,phase)
        if degree < 4:
            continue
        vals = []
        for f in power:
            perturb = matrix(lambda i,j: eps*f.derivative(i).derivative(j))
            # At the point the residual consumes six derivatives of the metric.
            Jet.order=6
            metric = matrix(lambda i,j: H[i][j]+perturb[i][j])
            vals.append(tensor_residual(metric).c.get((0,0,1),Q(0))/factorial(degree))
            Jet.order=8
        coefficients[degree] = tuple(vals)
    active = [d for d, pair in coefficients.items() if any(pair)]
    if jet_phase:
        assert active==[4], active
    else:
        assert 6 in active and 8 not in active, active
    print(f"Mixed Hessian {seed}, {'eikonal jet' if jet_phase else 'point-null linear phase'}: "
          f"nonzero powers among 4..8 = {active}; "
          f"leading coefficient (Re, Im) = {coefficients[max(active)]}")


if __name__ == '__main__':
    for s in (1,3):
        test(s,True)
    test(1,False)
