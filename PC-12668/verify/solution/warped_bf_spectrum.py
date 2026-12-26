"""Enclose the physical spectrum of the finite warped five-dimensional throat.

All bounds use rational Jacobi coefficients, exact rational functions of the
warp p and elementary rational bounds on log k. The floating Ritz problem only
supplies a trial vector. Time, angles and length use the conventions of (4).
"""

import numpy as np
import sympy as sp
from sympy.polys.fields import field

from toric_energy import eig
from spectrum_check import physical_root

F, p = field('p', sp.QQ)
S = sp.QQ
zero = F.zero
indices = range(3)


def trial(k, m, n):
    rho, directions, _ = eig(float(k), n, mode=m)
    vector = directions[:, 0] / max(abs(directions[:, 0]))
    # The denominator is identical for every component, so its value cancels.
    coeff = [[int(v) for v in row] for row in np.rint(10**14*vector).reshape(4,n)]
    center = S(int(round(10**9*rho[0])), 10**9)
    return coeff, center


def angular_forms(k, m, coefficients, center):
    # The phase is exp(i m psi) and the common power x^((m-2)/2) is stripped.
    # Using w=i psi gives real rational components. Norms undo this constant
    # coordinate change by using the absolute inverse metric in every slot.
    k = S(k)
    slope = k-1/k
    x = (k-p)/slope
    q = S(m-2,2)
    B = p**2/4
    g = (p**2/(4*x*(1-x)), -k**3*x/p, (1-x)/(k**3*p))
    inv = [1/v for v in g]
    positive = (inv[0], -inv[1], inv[2])

    def deriv(v):
        return -slope*v.diff(p)

    def partial(i,v):
        if i == 0:
            return deriv(v)+q*v/x
        return m*v if i == 1 else zero

    # Evaluate the endpoint-adapted polynomials symbolically.
    t = sp.Symbol('t')
    def from_poly(coeff):
        value = sum(v*sp.jacobi(j, 0, m-2, t) for j,v in enumerate(coeff))
        result = zero
        for c in sp.Poly(value,t).all_coeffs():
            result = (2*x-1)*result + S.from_sympy(c)
        return result

    a,b,c,d = map(from_poly,coefficients)
    P = x*d
    H = [[zero for j in indices] for i in indices]
    H[0][0] = a/(4*x)+b/2+c*x
    H[0][1] = H[1][0] = (a+b*x)/2
    H[1][1] = a*x
    def tracefree(T):
        tr = sum(inv[i]*T[i][i] for i in indices)
        for i in indices:
            T[i][i] -= g[i]*tr/3
    tracefree(H)

    def unit(flag, value):
        return value if flag else zero
    dg = list(map(deriv,g))
    G = [[[inv[l]*(unit(i == 0 and j == l, dg[l])+unit(j == 0 and i == l,dg[l])
                     -unit(l == 0 and i == j,dg[i]))/2
           for j in indices] for i in indices] for l in indices]
    D = [[[inv[l]*((partial(i,H[l][j])+partial(j,H[l][i])-partial(l,H[i][j]))/2
                    -sum(H[l][u]*G[u][i][j] for u in indices))
           for j in indices] for i in indices] for l in indices]
    # det G is constant; the divergence uses ordinary derivatives of mixed
    # components followed by the connection on the remaining covector slot.
    divH = [sum(partial(j,inv[j]*H[j][i]) for j in indices)
            -sum(G[l][j][i]*inv[j]*H[j][l] for l in indices for j in indices)
            for i in indices]
    gradP = [partial(i,P) for i in indices]
    # U = sqrt(3) X, as a covector. This solves the warp constraint (18).
    U = [B*(divH[i]-gradP[i]) for i in indices]
    divU = sum(partial(i,inv[i]*U[i]) for i in indices)
    flux = B*divU+3*P/4
    JU = [-partial(i,flux) for i in indices]

    # L_H = 2 B TF E at zero eigenvalue; isotropic stresses drop out.
    JH = [[zero for j in indices] for i in indices]
    bp = deriv(B)/B
    for i in indices:
        for j in range(i,3):
            ric = sum(partial(l,D[l][i][j]) for l in indices)
            ric -= sum(D[l][j][u]*G[u][i][l]+G[l][j][u]*D[u][i][l]
                       for l in indices for u in indices)
            hessP = partial(i,gradP[j])-sum(G[l][i][j]*gradP[l] for l in indices)
            eij = ric-hessP+bp*(D[0][i][j]-(unit(i==0,gradP[j])+unit(j==0,gradP[i]))/2)
            eij -= H[i][j]/(8*B**2)
            JH[i][j] = JH[j][i] = 2*B*eij
    tracefree(JH)
    def pairing(h,u,g,v):
        return (sum(positive[i]*positive[j]*h[i][j]*g[i][j] for i in indices for j in indices)/2
                +S(4,3)*sum(positive[i]*u[i]*v[i] for i in indices))
    Hr = [[JH[i][j]-center*H[i][j] for j in indices] for i in indices]
    Ur = [JU[i]-center*U[i] for i in indices]
    return [x**(m-2)*form for form in
            (pairing(H,U,H,U),pairing(H,U,JH,JU),pairing(Hr,Ur,Hr,Ur))]


def moment(v,k):
    # dx = -dp/(k-1/k). The regular tensor contractions cancel every
    # endpoint denominator. The only remaining pole may be at p=0.
    k = S(k)
    (((d,),c),) = v.denom.terms()
    constant, logfactor = S.zero,S.zero
    for (l,),a in v.numer.terms():
        j = l-d+1
        if j:
            constant += a*(k**j-k**(-j))/j
        else:
            logfactor += 2*a
    return tuple(t/(c*(k-1/k)) for t in (constant,logfactor))


def log_interval(k,terms=300):
    z = (k-1)/(k+1)
    low = 2*sum(z**(2*j+1)/(2*j+1) for j in range(terms))
    return low,low+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))


def enclose(k,m,n):
    k = S(k)
    coef,center = trial(k,m,n)
    K,N,W = [moment(v,k) for v in angular_forms(k,m,coef,center)]
    ell = log_interval(k)
    def ends(v):
        return [v[0]+v[1]*t for t in ell]
    norm = ends(K)
    assert min(norm)>0
    r = [v/z for v,z in zip(ends(N),norm)]
    residual = [v/z for v,z in zip(ends(W),norm)]
    # Unique negative eigenvalue in this real Fourier sector by the stationary
    # index count; the rest of the spectrum is nonnegative, including gauges.
    assert max(r)<0 and min(residual)>=0
    lo, hi = min(r)-max(residual)/(-max(r)),max(r)
    return lo,hi,max(residual)


def rounded_bound(v, digits, upper=False):
    scale = 10**digits
    frac = sp.Rational(str(v))*scale
    units = int(sp.ceiling(frac) if upper else sp.floor(frac))
    sign = '-' if units < 0 else ''
    a,b = divmod(abs(units), scale)
    return f'{sign}{a}.{b:0{digits}d}'


def run():
    from canonical_index_rate import verify as verify_rates
    table = {}
    physical = {}
    for m in range(2,40):
        lo,hi,residual2 = enclose(S(2),m,12)
        # Retain exact bounds for every comparison. Only display rounding
        # occurs in the printed intervals, and it is directed outwards.
        assert hi-lo < S(1,10**7)
        reference, errors = physical_root(2.,22,.93,mode=m)
        assert float(lo)-2e-9 < reference < float(hi)+2e-9
        assert max(errors) < 2e-6
        table[m] = lo,hi
        physical[m] = reference
        print(f'm={m}, mass in [{rounded_bound(lo,10)},{rounded_bound(hi,10,True)}]; '
              f'independent electric mass {reference:.12f}; '
              f'strong residual norm {float(residual2)**.5:.4g}',flush=True)
    bf = -S(1,4)
    assert all(table[m][1] < bf for m in range(2,39))
    assert bf < table[39][0] <= table[39][1] < 0
    assert table[15][1] < min(lo for m,(lo,hi) in table.items() if m != 15)
    for m in range(20,38):
        assert table[m][1] < table[m+1][0]
    verify_rates(table,physical)
    print('74 oscillatory real polarizations, two with distinct real inward roots; '
          'largest -lambda at weight 15. All exact rational comparisons passed.')


if __name__ == '__main__':
    run()
