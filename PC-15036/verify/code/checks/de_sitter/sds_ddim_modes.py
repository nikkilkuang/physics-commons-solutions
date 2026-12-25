"""Single radial determinants on Schwarzschild-de Sitter in D = 4+delta dimensions (physical modes, xi=1), order M^3 h^2, for delta -> 0.  Compared with the values strictly in D=4 (sds_modes.py):
equal for photon and graviton (nothing is left at r -> 0); for the l=0 mode of a minimal scalar they differ by the finite remainder of the 1/delta pole of its running response."""
from math import comb
from flint import arb, ctx
NN, KK = 3, 2; ORD = [(i, j) for j in range(KK+1) for i in range(NN+1)]; Z = arb(0); cs = lambda i, j: comb(i+j, i)*2**i
def mul(a, b):
    c = {}
    for (i, j), x in a.items():
        for (k, m), y in b.items():
            if i+k <= NN and j+m <= KK: c[(i+k, j+m)] = c.get((i+k, j+m), Z)+x*y
    return c
def add(*ts):
    c = {}
    for co, a in ts:
        for k, x in a.items(): c[k] = c.get(k, Z)+co*x
    return c
def potential(kind, l, n):
    """V/f = sum v_ij M^i h^j r^(-2-i(n-1)+2j)"""
    one = {(0, 0): arb(1)}; X = {(1, 0): arb(2)}; Y = {(0, 1): arb(1)}; f = add((1, one), (-1, X), (-1, Y)); rf = add((n-1, X), (-2, Y)); k2 = l*(l+n-1)
    if kind == 'scalar': return add((k2, one), (n*(n-2)/4, f), (n/2, rf))
    if kind == 'Maxwell V': return add(((l+1)*(l+n-2), one), ((n-2)*(n-4)/4, f), ((n-2)/2, rf))
    if kind == 'Maxwell S': return add((k2, one), ((n-2)*n/4, f), (-(n-2)/2, rf))
    if kind == 'gravity V': return add((k2+n*(n-2)/4, one), (-n*(n-2)/4, Y), (-3*n*n/4, X))
    m = k2-n; X2 = mul(X, X)                                          # gravity S
    Q = add((16*m**3+4*n*(n+2)*m*m, one), (n**4*(n+1)**2, mul(X2, X)), (n*(n+1)*(4*(2*n*n-3*n+4)*m+n*(n-2)*(n-4)*(n+1)), X2), (-12*n*m*((n-4)*m+n*(n+1)*(n-2)), X),
            (-n**3*(n+2)*(n+1)**2, mul(X2, Y)), (12*n*n*(n+1)*(n-2)*m, mul(X, Y)), (-4*(n-2)*(n-4)*m*m, Y))
    z = n*(n+1)/(2*m); inv = p = one
    for k in range(1, NN+1): p = mul(p, X); inv = add((1, inv), ((k+1)*(-z)**k, p))
    return add((1/(16*m*m), mul(Q, inv)))
def lndet(kind, l, delta, order=(3, 2), R=50, KM=420, KA=118, prec=700):
    ctx.prec = prec; n = 2+arb(delta); v = potential(kind, l, n); lam = v[(0, 0)]; q = (lam+arb(1)/4).sqrt(); a = {}; b = {}; tiny = lambda x: abs(float(x.mid())) < 1e-60
    for (i, j) in ORD:                                                # regular solution: r^(1/2+q-i(n-1)+2j+k)
        A = [Z]*(KM+1); e0 = arb(1)/2+q-i*(n-1)+2*j
        for k in range(KM+1):
            if (i, j, k) == (0, 0, 0): A[0] = arb(1); continue
            e = e0+k; t = A[k-2] if k >= 2 else Z
            if i: g = e+(n-1); t += a[(i-1, j)][k]*(2*g*(g-1)-2*(n-1)*g)
            if j: g = e-2; t += a[(i, j-1)][k]*(g*(g-1)+2*g)
            for x in range(i+1):
                for y in range(j+1):
                    if x+y == 0: continue
                    if k >= 2: t += a[(i-x, j-y)][k-2]*cs(x, y)
                    if (x, y) in v: t += a[(i-x, j-y)][k]*v[(x, y)]
            D = e*(e-1)-lam
            if tiny(D): assert tiny(t), 'logarithm at r=0'; A[k] = Z                         # exact resonance with vanishing source
            else: A[k] = t/D
        a[(i, j)] = A
    for (i, j) in ORD:                                                # decaying solution: e^-r r^(-i(n-1)+i+3j-k)
        B = [Z]*(KA+1); s0 = -i*(n-1)+3*j+i
        def g(C, top, q, co):
            k = round(float((top-q).mid())); return C[k]*co(q) if 0 <= k <= KA else Z
        for k in range(KA+1):
            if (i, j, k) == (0, 0, 0): B[0] = arb(1); continue
            s = s0-k; t = -g(B, s0, s+1, lambda q: q*(q-1)-lam) if k else Z
            def dd(C, top, al, c2, c1): q0 = s-1-al; return g(C, top, q0, lambda q: c2)+g(C, top, q0+1, lambda q: -2*q*c2-c1)+g(C, top, q0+2, lambda q: q*(q-1)*c2+q*c1)
            if i: t += dd(b[(i-1, j)], s0+(n-1)-1, -(n-1), 2, -2*(n-1))
            if j: t += dd(b[(i, j-1)], s0-3, 2, 1, 2)
            for x in range(i+1):
                for y in range(j+1):
                    if x+y == 0: continue
                    C, top = b[(i-x, j-y)], s0+x*(n-1)-x-3*y; t += g(C, top, s-1+x*(n-1)-2*y, lambda q: cs(x, y))
                    if (x, y) in v: t += g(C, top, s+1+x*(n-1)-2*y, lambda q: v[(x, y)])
            if i == 0 and k == 3*j: assert tiny(t), 'logarithm at infinity'; B[k] = Z
            else: B[k] = t/(-2*s)
        b[(i, j)] = B
    R = arb(R); P = lambda e: (e*R.log()).exp(); u = {}; w = {}; ex = (-R).exp()
    for (i, j) in ORD:
        e0 = arb(1)/2+q-i*(n-1)+2*j; p = P(e0); x0 = x1 = Z
        for k in range(KM+1): x0 += a[(i, j)][k]*p; x1 += a[(i, j)][k]*(e0+k)*p/R; p = p*R
        s0 = -i*(n-1)+3*j+i; p = P(s0); g0 = g1 = Z
        for k in range(KA+1): g0 += b[(i, j)][k]*p; g1 += b[(i, j)][k]*(s0-k)*p/R; p = p/R
        u[(i, j)] = (x0, x1); w[(i, j)] = (ex*g0, ex*(g1-g0))
    A = add((1, mul({k: x[1] for k, x in u.items()}, {k: x[0] for k, x in w.items()})), (-1, mul({k: x[0] for k, x in u.items()}, {k: x[1] for k, x in w.items()})))
    W = mul(A, {(0, 0): arb(1), (1, 0): -2*P(-(n-1)), (0, 1): -R*R}); Y = {k: x/W[(0, 0)] for k, x in W.items() if k != (0, 0)}; T = dict(Y); p = dict(Y)
    for k in range(2, NN+KK+1): p = mul(p, Y); T = add((1, T), (arb((-1)**(k+1))/k, p))
    return T[order]
def limit(kind, l, digits=20):
    ctx.prec = 700; d = arb(10)**-digits; return (lndet(kind, l, d)+lndet(kind, l, -d))/2
if __name__ == '__main__':
    for kind, l in (('scalar', 0), ('scalar', 1), ('Maxwell V', 1), ('Maxwell S', 1), ('gravity V', 2), ('gravity S', 2)): print('%-10s l=%d  limit D->4: %s' % (kind, l, limit(kind, l).mid().str(22, radius=False)), flush=True)
