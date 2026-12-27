"""Localized end comparison. Two evaluations of the Hessian of its Carleman weight."""

import itertools

import mpmath as mp
import sympy as sp


def cubic_identities():
    # Traceless real species circle, any radius and any choice of phase origin.
    t, u, slope, c, c_ref = sp.symbols("t u slope c c_ref", real=True)
    n = [sp.sqrt(sp.Rational(2, 3))*sp.cos(t+2*sp.pi*j/3) for j in range(3)]
    cubic = sp.trigsimp(sum(x**3 for x in n), method="fu")
    assert sp.trigsimp(cubic-sp.cos(3*t)/sp.sqrt(6), method="fu") == 0
    assert sp.trigsimp(cubic.diff(t)**2-9*(sp.Rational(1, 6)-cubic**2)) == 0
    # t_branch = U^2 |d_H phase|^2 / 4 and c = c_ref-3 t_branch / U^3.
    branch = u**3*(c_ref-c)/3
    rhs = 36*branch*(sp.Rational(1, 6)-c*c)/u**2
    for sign in [-1, 1]:
        end = sign/sp.sqrt(6)
        predicted = 12*u*(end-c)**2*(end+c)
        assert sp.expand(rhs.subs(c_ref, end)-predicted) == 0


def permutation_sign(i, j, k):
    if len({i, j, k}) < 3:
        return 0
    return 1 if (j-i) % 3 == 1 else -1


def weight_in_frame(z, quat):
    # E_0 = partial_r, E_1,E_2 = z times the horizontal quaternion fields,
    # E_3 = z^2 times the unit Hopf generator. d is the real quaternion component.
    exps = [1, 1, 2]
    d = quat[0]
    first = [-v/d for v in quat[1:]]
    grad = mp.matrix([1]+[z**p*v for p, v in zip(exps, first)])
    bracket = [[[mp.mpf(0) for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for i, p in enumerate(exps, 1):
        bracket[0][i][i] = -p
        bracket[i][0][i] = p
    for i, j, k in itertools.permutations(range(3)):
        bracket[i+1][j+1][k+1] = (2*permutation_sign(i, j, k)
                                  * z**(exps[i]+exps[j]-exps[k]))
    Hess = mp.zeros(4)
    for i, j in itertools.product(range(4), repeat=2):
        if i == 0:
            second = -exps[j-1]*grad[j] if j else 0
        elif j == 0:
            second = 0
        else:
            a, b = i-1, j-1
            unscaled = (-(i == j)-first[a]*first[b]
                        + sum(permutation_sign(a, b, k)*first[k] for k in range(3)))
            second = z**(exps[a]+exps[b])*unscaled
        correction = sum((bracket[i][j][k]-bracket[j][k][i]+bracket[k][i][j])
                         * grad[k]/2 for k in range(4))
        Hess[i,j] = second-correction
    return grad, Hess


def coordinate_geometry(y):
    # On the hemisphere w>0 use the three imaginary quaternion coordinates.
    r, x1, x2, x3 = y
    vec = mp.matrix([x1, x2, x3])
    w = mp.sqrt(1-mp.fdot(vec, vec))
    round_metric = mp.eye(3)+vec*vec.T/w**2
    frame3 = mp.matrix([[w, -x3, x2], [x3, w, -x1], [-x2, x1, w]])
    hopf = round_metric*frame3[:,2]
    spatial = mp.exp(2*r)*(round_metric-hopf*hopf.T)+mp.exp(4*r)*hopf*hopf.T
    metric, frame = mp.zeros(4), mp.zeros(4)
    metric[0,0], frame[0,0] = 1, 1
    for i, j in itertools.product(range(3), repeat=2):
        metric[1+i,1+j] = spatial[i,j]
        frame[1+i,1+j] = frame3[i,j]*mp.exp(-(1+(j == 2))*r)
    return metric, frame


def coordinate_weight(y):
    return y[0]+mp.log(1-sum(v*v for v in y[1:]))/2


def derivative(f, y, i):
    return mp.diff(lambda t: f(y[:i]+(t,)+y[i+1:]), y[i])


def check_wedge():
    mp.mp.dps = 80
    worst, smallest = mp.mpf(0), mp.inf
    for index in (2, 7, 31, 511):
        d = mp.mpf(1)/index
        z = d/128
        vec = [v*mp.sqrt(1-d*d)/7 for v in (2, 3, 6)]
        y = (-mp.log(z), *vec)
        grad, hess = weight_in_frame(z, [d, *vec])
        metric, frame = coordinate_geometry(y)
        dg = [derivative(lambda y: coordinate_geometry(y)[0], y, i) for i in range(4)]
        dw = mp.matrix([derivative(coordinate_weight, y, i) for i in range(4)])
        grad_vector = metric**-1 * dw
        h = mp.zeros(4)
        for i, j in itertools.product(range(4), repeat=2):
            h[i,j] = (derivative(lambda v: derivative(coordinate_weight, v, j), y, i)
                      -sum(grad_vector[k]*(dg[i][k,j]+dg[j][k,i]-dg[k][i,j])/2
                           for k in range(4)))
        worst = max(worst, mp.norm(frame.T*h*frame-hess), mp.norm(frame.T*dw-grad),
                    mp.norm(frame.T*metric*frame-mp.eye(4)))
        # Minimize the symbol bracket over the full real characteristic sphere.
        # The orthogonal basis is obtained directly from a Householder reflector.
        length = mp.norm(grad)
        v = grad+mp.matrix([length, 0, 0, 0])
        orth = mp.eye(4)-2*v*v.T/mp.fdot(v, v)
        screen = orth[:,1:]
        tangent_min = mp.eigsy(screen.T*hess*screen, eigvals_only=True)[0]
        smallest = min(smallest, length**2*tangent_min+(grad.T*hess*grad)[0])
    assert worst < mp.mpf('1e-52'), worst
    assert smallest > mp.mpf('0.9'), smallest
    return worst, smallest


if __name__ == "__main__":
    cubic_identities()
    err, symbol = check_wedge()
    print("Exact cubic branch identities at both repeated-charge extrema.")
    print("Four shrinking angular cutoffs, maximum coordinate/frame discrepancy", mp.nstr(err, 6))
    print("Smallest bracket after minimization over all characteristic directions", mp.nstr(symbol, 9))
