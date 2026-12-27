"""Tensor symbols, parameter domain and the gauge-invariant scale functional."""
from itertools import combinations, combinations_with_replacement

import sympy as sp


def symbol_test(f, radii, shift, angular):
    dim = 5
    h = sp.diag(radii[0], radii[0], radii[1], radii[1])
    J = sp.zeros(4)
    J[0, 1], J[1, 0] = radii[0], -radii[0]
    J[2, 3], J[3, 2] = radii[1], -radii[1]
    theta = sp.Matrix([1, *shift])
    g = -f**2*theta*theta.T
    g[1:, 1:] += h/f
    inv, hinv = g.inv(), h.inv()
    F = sp.zeros(5)
    sym = list(combinations_with_replacement(range(dim), 2))
    two = list(combinations(range(dim), 2))
    spatial = list(combinations(range(4), 2))
    for k, (i, j) in enumerate(two):
        F[i, j], F[j, i] = k-3, 3-k
    xi = sp.Matrix([0, 0, *angular])
    xs = xi[1:, :]
    xu = inv*xi
    Fup = inv*F*inv
    K = g[0, 1:].T

    def entries(H, B, Jvar):
        return sp.Matrix([H[i, j] for i, j in sym]+[B[i, j] for i, j in two]
                         +[Jvar[i, j] for i, j in spatial])

    def operator(H, B, Jvar):
        trh = sp.trace(inv*H)
        hx = H*xu
        einstein = xi*hx.T+hx*xi.T-xi.dot(xu)*H-trh*xi*xi.T
        bianchi = [xi[i]*B[j, k]+xi[j]*B[k, i]+xi[k]*B[i, j]
                   for i, j, k in combinations(range(dim), 3)]
        maxwell = xi.T*(inv*B*inv-inv*H*Fup-Fup*H*inv+trh*Fup/2)
        df = -H[0, 0]/(2*f)
        delta_K = H[0, 1:].T
        delta_h = (df*g[1:, 1:]+f*H[1:, 1:]+(delta_K*K.T+K*delta_K.T)/f
                   -df*K*K.T/f**2)
        christ = [sp.Matrix(4, 4, lambda i, j: sum(hinv[i, k]*(
                    xs[a]*delta_h[j, k]+xs[j]*delta_h[a, k]-xs[k]*delta_h[a, j]
                  )/2 for k in range(4))) for a in range(4)]
        parallel = [xs[a]*Jvar-christ[a].T*J-J*christ[a] for a in range(4)]
        return sp.Matrix([einstein[i, j] for i, j in sym]+bianchi+list(maxwell)
                         +[p[i, j] for p in parallel for i, j in spatial])

    # Natural equations annihilate the simultaneous gauge symbol, which acts
    # nontrivially on the Maxwell and Kähler tensors as well as on the metric.
    gauge_columns = []
    for Y in sp.eye(dim).columnspace():
        dual, iF, iJ = g*Y, F.T*Y, J.T*Y[1:, :]
        H = xi*dual.T+dual*xi.T
        B = xi*iF.T-iF*xi.T
        Jvar = xs*iJ.T-iJ*xs.T
        assert operator(H, B, Jvar).is_zero_matrix
        gauge_columns.append(entries(H, B, Jvar))
    gauge = sp.Matrix.hstack(*gauge_columns)
    assert gauge.rank() == 5
    cols = []
    for group, pairs in enumerate((sym, two, spatial)):
        for i, j in pairs:
            H, B, Jvar = sp.zeros(5), sp.zeros(5), sp.zeros(4)
            mat = (H, B, Jvar)[group]
            mat[i, j] = 1
            mat[j, i] = 1 if group == 0 else -1
            cols.append(operator(H, B, Jvar))
    matrix = sp.Matrix.hstack(*cols)
    # Exact ranks. The DomainMatrix rational implementation avoids expression growth.
    assert matrix.to_DM().rank() == 26
    assert matrix.col_join(gauge.T).to_DM().rank() == 31


def geometry_and_scale():
    t, p, a, c, D, d2, grad, G, scale = sp.symbols("t p a c D d2 grad G scale", positive=True)
    kappa_squared = -9*p**2+6*p*(1+t)**2-(1+t)**3*(t-sp.Rational(1, 3))
    assert sp.factor(kappa_squared.subs({p: a*a, t: 2*a})-(1-a)**3*(1+3*a)/3) == 0
    assert sp.factor(kappa_squared.diff(p)-6*((1+t)**2-3*p)) == 0
    rho = c*d2/(3*(D-scale*c))
    # On f=c, d_eta rho = rho * grad, grad = (d_eta Delta_2)/Delta_2.
    level = sp.diag(rho*(1+scale*rho)/c, (rho/G+rho*grad**2/(1+scale*rho))/c,
                    rho*G/c)
    volume2 = (rho/c)**3*(1+scale*rho+G*grad**2)
    assert sp.factor(level.det()-volume2) == 0
    log_slope = sp.factor(sp.diff(volume2, c).subs(c, 0)/(2*volume2.subs(c, 0)))
    assert sp.factor(log_slope-scale*(sp.Rational(3, 2)+d2/(6*(1+G*grad**2)))/D) == 0
    print("The regular parameter domain connects to its diagonal, and the horizon "
          "lapse-level volume derivative of the physical scale mode is strictly positive.")


if __name__ == "__main__":
    symbol_test(sp.Rational(3, 5), (2, 3), (1, 0, -1, 2), (1, -2, 3))
    symbol_test(sp.Rational(7, 4), (1, 4), (-2, 1, 0, 1), (0, 1, 0))
    geometry_and_scale()
    print("At two exact stationary symbols, 31 tensor components give rank 26 "
          "before the gauge slice and rank 31 after it. All five gauge columns "
          "are annihilated by all principal equations.")
