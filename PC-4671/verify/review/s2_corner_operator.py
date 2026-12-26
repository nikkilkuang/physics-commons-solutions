"""Reviewer script: corner analysis in affine (r,w) coordinates, using the toric form (2)
(itself checked against the Riemannian master expression in s1).
 (a) E(U_s)=0 for the radial (CCLP-type) family (3), general unequal parameters and s.
 (b) Linearization at g_0, equal parameters: E'[r^m P_l(z)] = r^(m-4) E_{m,l}(k) P_l(z), compare with run's (6).
 (c) Unequal parameters: leading coefficient (5) and low-degree coefficients.
"""
import sys
from sympy import symbols, Matrix, diff, simplify, expand, legendre, Rational, cancel, factor, Poly, together

r, w, z, k, s, a0, dd, eps = symbols('r w z k s a0 d eps')

def E_series(U, order):
    """U: 2x2 list of lists of eps-coefficient lists [c0,c1,..]; returns eps-coeff list of E."""
    n = order + 1
    def add(a, b): return [expand(a[i] + b[i]) for i in range(n)]
    def sc(c, a): return [expand(c * a[i]) for i in range(n)]
    def mul(a, b):
        out = [0] * n
        for i in range(n):
            if a[i] == 0: continue
            for j in range(n - i):
                if b[j] == 0: continue
                out[i + j] += a[i] * b[j]
        return [expand(x) for x in out]
    def D(a, v): return [diff(x, v) for x in a]
    xs = [r, w]
    p = [sc(Rational(-1, 2), add(D(U[i][0], r), D(U[i][1], w))) for i in range(2)]
    B = [[D(p[i], xs[j]) for j in range(2)] for i in range(2)]
    R = sc(2, add(B[0][0], B[1][1]))
    detB = add(mul(B[0][0], B[1][1]), sc(-1, mul(B[0][1], B[1][0])))
    gR = [D(R, r), D(R, w)]
    UgR = [add(mul(U[i][0], gR[0]), mul(U[i][1], gR[1])) for i in range(2)]
    Lam = add(sc(Rational(1, 2), add(D(UgR[0], r), D(UgR[1], w))), sc(Rational(-8, 3), detB))
    gL = [D(Lam, r), D(Lam, w)]
    Jv = []
    for i in range(2):
        t = add(mul(U[i][0], gL[0]), mul(U[i][1], gL[1]))
        t = add(t, add(mul(B[i][0], UgR[0]), mul(B[i][1], UgR[1])))
        Jv.append(t)
    return add(D(Jv[0], r), D(Jv[1], w))

def U0_matrix(Gz, srad=0):
    # U_s = r(1+s r) v v^t + r G b b^t, v=(1,z), b=(0,1), z=w/r
    zz = w / r
    return Matrix([[r * (1 + srad * r), r * (1 + srad * r) * zz],
                   [r * (1 + srad * r) * zz, r * (1 + srad * r) * zz**2 + r * Gz.subs(z, zz)]])

def series_U(U0, H1, order):
    # U = U0 - eps U0 H1 U0 + eps^2 U0 H1 U0 H1 U0
    terms = [U0]
    M = U0
    for j in range(1, order + 1):
        M = -M * H1 * U0
        terms.append(M)
    return [[[expand(terms[o][i, j]) for o in range(order + 1)] for j in range(2)] for i in range(2)]

if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if part in ('a', 'all'):
        Gz = (1 - z**2) * (a0 + dd * z)
        U = series_U(U0_matrix(Gz, s), Matrix([[0, 0], [0, 0]]), 0)
        E0 = E_series(U, 0)[0]
        print("(a) E(U_s) for general a0,d,s simplifies to:", simplify(together(E0)))
    if part in ('b', 'all'):
        n_, lam_ = symbols('n lam')
        X = n_**2 - k * lam_; V = 1 + 2 * k
        E6 = (3 * X**4 + 12 * k * X**3 + (12 * k**2 - 10 * V * n_**2) * X**2
              + 4 * V * (2 - 3 * k) * n_**2 * X + V * n_**2 * (3 * V * n_**2 - 4)) / 6
        Gz = k * (1 - z**2)
        U0 = U0_matrix(Gz)
        ok = True
        mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 7
        for m in range(2, mmax + 1):
            for l in range(0, m + 1):
                phi = expand(r**m * legendre(l, w / r))
                H1 = Matrix([[diff(phi, r, 2), diff(phi, r, w)], [diff(phi, r, w), diff(phi, w, 2)]])
                U = series_U(U0, H1, 1)
                E1 = E_series(U, 1)[1]
                ratio = cancel(together(E1.subs(w, z * r) / (r**(m - 4) * legendre(l, z))))
                pred = expand(E6.subs({n_: m - 1, lam_: l * (l + 1)}))
                good = expand(ratio - pred) == 0
                ok &= good
                print(f"(b) m={m} l={l}: E'/[r^(m-4)P_l] = {factor(ratio)} ; matches (6): {good}", flush=True)
        print("(b) all match:", ok)
    if part in ('c', 'all'):
        Gz = (1 - z**2) * (a0 + dd * z)
        U0 = U0_matrix(Gz)
        for (m, l) in [(3, 2), (4, 2), (4, 3), (5, 3), (5, 4), (6, 2), (6, 5)]:
            phi = expand(r**m * (w / r)**l)
            H1 = Matrix([[diff(phi, r, 2), diff(phi, r, w)], [diff(phi, r, w), diff(phi, w, 2)]])
            U = series_U(U0, H1, 1)
            E1 = E_series(U, 1)[1]
            Pz = Poly(expand(cancel(together(E1.subs(w, z * r) / r**(m - 4)))), z)
            top = Pz.degree()
            lead = factor(Pz.LC())
            pred = factor(Rational(1, 2) * dd**4 * (l - 1) * l * (l + 1) * (l + 2) * (l + 3) * (l + 4) * (l + 5) * (l + 6))
            print(f"(c) m={m}, z^{l}: degree {top} (expect {l+4}); leading {lead}; (5) predicts {pred}; match {expand(lead-pred)==0}")
        for m in (3, 4, 5):
            for (l, deg, pred) in [(1, 4, -360 * dd**3 * (m - 1)**2), (0, 2, 12 * dd**2 * m * (m - 2) * (m - 1)**2)]:
                phi = expand(r**m * (w / r)**l)
                H1 = Matrix([[diff(phi, r, 2), diff(phi, r, w)], [diff(phi, r, w), diff(phi, w, 2)]])
                U = series_U(U0, H1, 1)
                E1 = E_series(U, 1)[1]
                Pz = Poly(expand(cancel(together(E1.subs(w, z * r) / r**(m - 4)))), z)
                print(f"(c) m={m}, z^{l}: degree {Pz.degree()} (expect {deg}); top coeff {factor(Pz.LC())}; predicted {factor(pred)}; match {expand(Pz.LC()-pred)==0}")
