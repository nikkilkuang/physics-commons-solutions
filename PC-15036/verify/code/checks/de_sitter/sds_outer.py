"""Contribution of r -> infinity to the limit d -> 3 of the dimensionally regularised determinant on Schwarzschild-de Sitter, order M^3 h^2, from the physical modes in D = n+2 = d+1 dimensions.
Radial potentials: Kodama-Ishibashi (hep-th/0305147) for gravity (tensor, vector, scalar type), Maxwell vector/scalar type, minimal scalar;  f = 1-2M/r^(n-1)-h r^2.
WKB to fourth order in derivatives for nu = l+(n-1)/2 -> infinity.  With n = 2+delta the sum over types of degeneracy*ln det contains C(delta) nu^(-1-2 delta), and sum_nu nu^(-1-2 delta) = 1/(2 delta)+...
C(0) = 0, so the contribution is C'(0)/2."""
import mpmath as mp
NN, KK = 3, 2; one = {(0, 0, 0, 0): mp.mpf(1)}
# {(i,j,a,b): c} = c M^i h^j x^(-i(n-1)+2j+a) (1+x^-2)^(b/2) , r = nu x , powers of nu understood
def mul(A, B):
    C = {}
    for (i, j, a, b), x in A.items():
        for (k, l, c, e), y in B.items():
            if i+k <= NN and j+l <= KK: q = (i+k, j+l, a+c, b+e); C[q] = C.get(q, 0)+x*y
    return C
def add(*ts):
    C = {}
    for co, A in ts:
        for k, v in A.items(): C[k] = C.get(k, 0)+co*v
    return C
def ddx(A, n):
    C = {}
    for (i, j, a, b), x in A.items():
        q = (i, j, a-1, b); C[q] = C.get(q, 0)+(-i*(n-1)+2*j+a)*x
        if b: q = (i, j, a-3, b-2); C[q] = C.get(q, 0)-b*x
    return C
def power(A, p, lead):                                                # ((1+x^-2)^lead + A)^p , A = O(M,h)
    C = {}; w = dict(one)
    for k in range(NN+KK+1):
        for (i, j, a, b), x in w.items(): q = (i, j, a, b+int(2*(p-k))*lead); C[q] = C.get(q, 0)+mp.binomial(p, k)*x
        w = mul(w, A)
    return C
def integral(A, n):                                                   # order M^3 h^2 , int_0^oo dx x^e (1+x^-2)^(b/2), analytically continued
    t = mp.mpf(0)
    for (i, j, a, b), x in A.items():
        if (i, j) == (3, 2) and not (b >= 0 and b % 2 == 0): e = -3*(n-1)+4+a; t += x*mp.gamma((e-b+1)/2)*mp.gamma(-(e+1)/2)/(2*mp.gamma(-mp.mpf(b)/2))
    return t
def lndet(n, P):
    """ln det = nu^(5-3(n-1)) (C0 + C1/nu^2 + C2/nu^4) for 1+V = (1+P[0]) + P[1]/nu^2 + P[2]/nu^4 ;  S^2 + dS/dr* = 1+V"""
    f = add((1, one), (-2, {(1, 0, 0, 0): mp.mpf(1)}), (-1, {(0, 1, 0, 0): mp.mpf(1)})); fi = power(add((1, f), (-1, one)), -1, 0)
    p0 = {k: v for k, v in P[0].items() if k[:2] != (0, 0)}; S = [power(p0, mp.mpf(1)/2, 1)]; si = power(p0, -mp.mpf(1)/2, 1)
    for k in range(1, 5):
        r = add((1, P[k//2] if k in (2, 4) else {}), (-1, mul(f, ddx(S[k-1], n))), *[(-1, mul(S[i], S[k-i])) for i in range(1, k)]); S.append(add((mp.mpf(1)/2, mul(r, si))))
    return [integral(mul(S[k], fi), n) for k in (0, 2, 4)]
def potentials(n):
    X = {(1, 0, 0, 0): mp.mpf(2)}; Y = {(0, 1, 0, 0): mp.mpf(1)}; f = add((1, one), (-1, X), (-1, Y)); rf = add((n-1, X), (-2, Y)); q0 = (n-1)**2/4      # l(l+n-1) = nu^2-q0
    pre = lambda A: mul(mul(f, {(0, 0, -2, 0): mp.mpf(1)}), A); mk = lambda k0, km={}: [pre(one), pre(k0), pre(km) if km else {}]; o = {}
    o['scalar'] = mk(add((-q0, one), (n*(n-2)/4, f), (n/2, rf)))
    o['Maxwell V'] = mk(add((-q0+n-2, one), ((n-2)*(n-4)/4, f), ((n-2)/2, rf))); o['Maxwell S'] = mk(add((-q0, one), ((n-2)*n/4, f), (-(n-2)/2, rf)))
    o['gravity T'] = mk(add((-q0+n*(n-2)/4, one), (-n*(n+2)/4, Y), (n*n/4, X))); o['gravity V'] = mk(add((-q0+n*(n-2)/4, one), (-n*(n-2)/4, Y), (-3*n*n/4, X)))
    X2 = mul(X, X); q2 = add((4*n*(n+2), one), (-12*n*(n-4), X), (-4*(n-2)*(n-4), Y)); h1 = add((n*(n+1)/2, X))                                            # Q/(16 H^2), H = m+h1, m = nu^2-q0-n
    q1 = add((4*n*(n+1)*(2*n*n-3*n+4), X2), (-12*n*n*(n+1)*(n-2), X), (12*n*n*(n+1)*(n-2), mul(X, Y)))
    o['gravity S'] = mk(add((-q0-n, one), (mp.mpf(1)/16, q2), (-2, h1)), add((mp.mpf(1)/16, q1), (-mp.mpf(1)/8, mul(q2, h1)), (3, mul(h1, h1)))); return o
def degeneracies(n):
    """harmonics on S^n: nu^(n-1) (d0+d1/nu^2+d2/nu^4)"""
    al = (n-2)/2; g1 = -al*(4*al*al-1)/12; g = [1, g1, g1*g1/2-7*al/480+al**3/12-al**5/10]; q0 = (n-1)**2/4                                             # Gamma(l+n-1)/Gamma(l+1)
    m = lambda p, q: [p[0]*q[0], p[0]*q[1]+p[1]*q[0], p[0]*q[2]+p[1]*q[1]+p[2]*q[0]]; c = -q0+n-2; inv = [1, -c, c*c]
    return {'S': [2/mp.gamma(n)*x for x in g], 'V': [2/mp.gamma(n-1)*x for x in m(m(g, [1, -q0, 0]), inv)], 'T': [(n+1)*(n-2)/mp.gamma(n)*x for x in m(m(g, [1, -q0-n, 0]), inv)]}
TYPES = {'scalar': [('scalar', 'S')], 'photon': [('Maxwell V', 'V'), ('Maxwell S', 'S')], 'graviton': [('gravity T', 'T'), ('gravity V', 'V'), ('gravity S', 'S')]}
def outer(field, e=mp.mpf(10)**-20):
    """returns C'(0)/2, C(0) and the D=4 coefficients of nu^2, nu^0, nu^-2 of ln det for each type"""
    with mp.workdps(90):
        C = {}; det = {}
        for s in (1, -1):
            n = 2+s*e; pot = potentials(n); D = degeneracies(n); C[s] = mp.mpf(0)
            for w, g in TYPES[field]: c = lndet(n, pot[w]); d = D[g]; det[(w, s)] = c; C[s] += d[0]*c[2]+d[1]*c[1]+d[2]*c[0]
        return (C[1]-C[-1])/(4*e), (C[1]+C[-1])/2, {w: [(x+y)/2 for x, y in zip(det[(w, 1)], det[(w, -1)])] for w, _ in TYPES[field]}
if __name__ == '__main__':
    for fld in TYPES:
        o, c0, det = outer(fld); print(fld, ' outer part', mp.nstr(o, 20), ' C(0) = %s' % mp.nstr(c0, 3))
        for w, c in det.items(): print('    %-10s ln det at D=4 for large nu: (%s) nu^2 + (%s) + (%s)/nu^2' % ((w,)+tuple(mp.nstr(mp.chop(x, mp.mpf(10)**-30), 15) for x in c)))
