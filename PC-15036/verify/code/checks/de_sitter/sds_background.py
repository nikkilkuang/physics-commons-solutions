"""Schwarzschild-de Sitter in D=d+1 dimensions, isotropic coordinates:  ds^2 = -N^2 dt^2 + A^2 dx^2 ,  N^2 = 1 - 2m/rho^(d-2) - h rho^2 ,  rho = r A(r).
Lambda = d(d-1)h/2.  Every function is a double series  sum c_nk m^n h^k r^(n(2-d)+2k)  with exact rational coefficients at rational d."""
import sympy as sp
def make(d, NN=2, KK=2):
    d = sp.Rational(d); idx = [(n, k) for n in range(NN+1) for k in range(KK+1)]; NT = NN+KK; one = {(0, 0): sp.Integer(1)}
    ex = lambda n, k: n*(2-d)+2*k
    def mul(a, b):
        c = {}
        for (n, k), x in a.items():
            for (p, q), y in b.items():
                if n+p <= NN and k+q <= KK: c[(n+p, k+q)] = c.get((n+p, k+q), 0)+x*y
        return c
    def add(*ts):
        c = {}
        for co, a in ts:
            for k, v in a.items(): c[k] = c.get(k, 0)+co*v
        return c
    def fun(a, cs):
        assert a.get((0, 0), 0) == 0; out = {(0, 0): cs[0]}; p = one
        for k in range(1, NT+1): p = mul(p, a); out = add((1, out), (cs[k], p))
        return out
    exp = lambda a: fun(a, [1/sp.factorial(k) for k in range(NT+1)])
    log = lambda F: fun(add((1, F), (-1, one)), [sp.Integer(0)]+[sp.Rational((-1)**(k+1), k) for k in range(1, NT+1)])
    theta = lambda a: {k: ex(*k)*v for k, v in a.items()}                                  # r d/dr
    m1, h1 = {(1, 0): sp.Integer(1)}, {(0, 1): sp.Integer(1)}; a = {}                       # a = ln A
    f_of = lambda a: add((1, one), (-2, mul(m1, exp(add((2-d, a))))), (-1, mul(h1, exp(add((2, a))))))
    for tot in range(1, NT+1):                                                             # d ln rho/d ln r = sqrt f
        s = exp(add((sp.Rational(1, 2), log(f_of(a)))))
        for (n, k) in idx:
            if n+k == tot and s.get((n, k), 0) != 0: a[(n, k)] = s[(n, k)]/ex(n, k)
    U = add((sp.Rational(1, 2), log(f_of(a)))); E = lambda cU, ca: exp(add((cU, U), (ca, a))); W = E(1, d-2); tU, ta = theta(U), theta(a)
    sig = {k: (d-1)*v for k, v in mul(W, add((2, mul(tU, ta)), (d-2, mul(ta, ta)))).items()}
    return dict(d=d, idx=idx, ex=ex, a=a, U=U, Lam=d*(d-1)/2, W=W, sig=sig, NAd=E(1, d), AdN=E(-1, d), g_el=E(-1, d-2), g_mag=E(1, d-4))
def on_shell(b):
    """field equations of  W R[g] + g^ij S_ij - 2 Lambda N A^d  (see sds_vertices.py): d_i d_j W - delta d^2 W + delta S_kk/2 - S_ij - delta Lambda N A^d = 0"""
    d, bad = b['d'], []
    for (n, k) in b['idx']:
        if (n, k) == (0, 0): continue
        e = b['ex'](n, k); w = b['W'].get((n, k), 0); s = b['sig'].get((n, k), 0); l = b['NAd'].get((n, k-1), 0) if k else 0
        bad += [w*e-w*e*(e+d-2)+s/2-b['Lam']*l, w*e*(e-2)-s]
    return all(sp.nsimplify(x) == 0 for x in bad)
