"""Order (GM xi)^3 of the loops on Schwarzschild WITHOUT a tide: dimensional regularisation (the code of the near zone, Sec. 4) against partial waves in strictly four dimensions.
At this order the region r -> 0 produces the same worldline operators (coefficient (GM)^3, two derivatives) as in the problem with a tide.

1. Residues of 1/eps in dimensional regularisation.  The region r -> infinity gives +16/3 per physical state: the leading heat-kernel term is -(xi^3/6 pi) int d^3x sqrt(h)/N^3, its
   M^3 part is -(64/3) int dr/r.  A worldline operator adds a pole at r -> 0.  From eq. (9), K = 4p ln(1/xi) <-> pole p/eps:  scalar (8 pi) <phi phi>(0) = (8 pi)(-1/4 pi) = -2 ,
   Weyl fermion -pi tr[gamma^0 S(0)] = +1 .  Photon and graviton: none, if the operators int R and int R_vv are the only ones and have no effect.
2. Finite part of graviton - N_g(d)/N_ph(d) photon (N = number of physical states in D=d+1; the pole at r -> infinity cancels for every d) against
   sum_l (2l+1) [Regge-Wheeler + Zerilli] - 2 sum_l (2l+1) [photon] at order M^3 in D=4: physical modes, no gauge, no dimensional continuation.
usage: tide_free.py [nworkers]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import sympy as sp, mpmath as mp
from concurrent.futures import ProcessPoolExecutor
mp.mp.dps = 70; NM = 3; R = mp.mpf(60); KM = 420; LM = 24
# ---------------- partial waves: d^2 psi/dr*^2 = (1 + V) psi, V = sum_j M^j v_j r^(-2-j); ln[psi_regular(R)/psi_asymptotic(R)] at order M^3
def pot(kind, l):
    L = mp.mpf(l*(l+1))
    if kind != 'Z': s = mp.mpf(kind); return [L, 2*s-2*L, -4*s, mp.mpf(0)]                       # V = f (L/r^2 + 2 sigma M/r^3), sigma = 1-s^2
    c = mp.mpf((l-1)*(l+2))/2; num = [c*c*(1+c), 3*c*c, 9*c, mp.mpf(9)]; den = [mp.mpf((j+1)*(-1)**j)*(3/c)**j/c**2 for j in range(NM+1)]
    g = [2*sum(num[i]*den[j-i] for i in range(j+1)) for j in range(NM+1)]                        # Zerilli: 2 f [c^2(1+c)+3c^2 u+9c u^2+9u^3]/(c+3u)^2/r^2, u = M/r
    assert abs(g[0]-L) < mp.mpf(10)**(-50)*L; return [L]+[g[j]-2*g[j-1] for j in range(1, NM+1)]
def frob(l, v):
    """regular solution psi_n = sum_p ln^p r sum_k a[n][p][k] r^(l+1-n+k), evaluated at R"""
    P = NM+2; a = [[[mp.mpf(0)]*(KM+1) for _ in range(P)] for _ in range(NM+1)]
    for n in range(NM+1):
        for k in range(KM+1):
            e = l+1-n+k; S = []
            for p in range(P):
                t = a[n][p][k-2] if k >= 2 else mp.mpf(0)
                for j in range(1, n+1):
                    q = e+j; A = a[n-j]; c0 = A[p][k]; c1 = A[p+1][k]*(p+1) if p+1 < P else 0; c2 = A[p+2][k]*(p+1)*(p+2) if p+2 < P else 0
                    d2 = q*(q-1)*c0+(2*q-1)*c1+c2; d1 = q*c0+c1; t += v[j]*c0+(4*d2-2*d1 if j == 1 else -4*d2+4*d1 if j == 2 else 0)
                S.append(t)
            D = e*(e-1)-v[0]; low = lambda p: (p+1)*(p+2)*a[n][p+2][k] if p+2 < P else 0
            if D != 0:
                for p in range(P-1, -1, -1): a[n][p][k] = (S[p]-low(p)-((2*e-1)*(p+1)*a[n][p+1][k] if p+1 < P else 0))/D
            else:                                                                               # resonance: one more logarithm
                for p in range(P-2, -1, -1): a[n][p+1][k] = (S[p]-low(p))/((2*e-1)*(p+1))
                a[n][0][k] = mp.mpf(1 if n == 0 and e == l+1 else 0)
                if e == -l: assert abs(a[n][1][k]) < mp.mpf(10)**(-50), 'logarithm in the static response'
    lg = mp.log(R); return [sum(lg**p*sum(a[n][p][k]*R**(l+1-n+k) for k in range(KM+1)) for p in range(P)) for n in range(NM+1)]
def asym(v):
    """growing solution e^r r^(2M) sum_k b_k(M) r^-k at R"""
    mul = lambda x, y: [sum(x[i]*y[n-i] for i in range(n+1)) for n in range(NM+1)]; q = lambda *x: [mp.mpf(i) for i in x]
    c2 = {0: q(1,0,0,0), 1: q(0,-4,0,0), 2: q(0,0,4,0)}; c1 = {0: q(2,0,0,0), 1: q(0,-4,0,0), 2: q(0,2,-8,0), 3: q(0,0,-4,16)}
    c0 = {2: [-v[0], -v[1]*0, mp.mpf(-8), mp.mpf(0)], 3: q(0,0,8,0), 4: q(0,0,0,-16), 5: q(0,0,0,0)}
    for j in range(1, NM+1): c0[2+j][j] -= v[j]
    b = [q(1,0,0,0)]
    for k in range(1, 119):
        s = q(0,0,0,0)
        for c, o, w in ((c2, 2, lambda i: i*(i+1)), (c1, 1, lambda i: -i), (c0, 0, lambda i: 1)):
            for j, m in c.items():
                i = k+1-o-j
                if 0 <= i < k: s = [x+y for x, y in zip(s, mul(m, [w(i)*z for z in b[i]]))]
        b.append([x/(2*k) for x in s])
    u = [sum(b[k][n]*R**(-k) for k in range(len(b))) for n in range(NM+1)]; lg = 2*mp.log(R); return [mp.exp(R)*x for x in mul(u, [lg**n/mp.factorial(n) for n in range(NM+1)])]
def coef(a):
    v = pot(*a); L3 = lambda z: (lambda w: w[3]-w[1]*w[2]+w[1]**3/3)([t/z[0] for t in z]); return a, mp.nstr(L3(frob(a[1], v))-L3(asym(v)), 50)
def pw(nw):
    jobs = [(k, l) for l in range(1, LM+1) for k in (0, -3, 'Z') if l >= (1 if k == 0 else 2)]
    with ProcessPoolExecutor(nw) as ex: C = {a: mp.mpf(c) for a, c in ex.map(coef, jobs, chunksize=2)}
    for l in (2, 3): assert abs(C[('Z', l)]-C[(-3, l)]-(mp.mpf(12)/((l-1)*l*(l+1)*(l+2)))**3/3) < 1e-40                       # Chandrasekhar's relation between the two parities
    g = lambda l: C[(-3, l)]+C[('Z', l)]-2*C[(0, l)]; K = 12; A = mp.matrix(K, K); b = mp.matrix(K, 1)                       # tail: sum_k a_k (l+1/2)^(-2k), k >= 2
    for i in range(K):
        b[i] = g(LM-i)
        for k in range(K): A[i, k] = (LM-i+mp.mpf(1)/2)**(-2*(k+2))
    a = mp.lu_solve(A, b); return sum((2*l+1)*g(l) for l in range(2, LM+1))-6*C[(0, 1)]+sum(2*a[k]*mp.zeta(2*k+3, LM+mp.mpf(3)/2) for k in range(K))
# ---------------- loops in d = 3-2 eps
def loop(a):
    import loops, spinor
    s, sg = a; E = sp.Rational(sg, 10**12); d = 3-2*E; tag = 'tf%s_%d' % (s, sg+1)
    if s == 'W': return a, mp.nstr(spinor.main('E', E, '0', 1, order=(3,0), cx=(d-1)/(d-2)), 60)
    return a, mp.nstr(loops.numeric(loops.total(s, E, 0, order=(3,0), tag=tag), E), 60)
if __name__ == '__main__':
    nw = int(sys.argv[1]) if len(sys.argv) > 1 else 3; x = mp.mpf(10)**(-12); F = {}
    for a in [(s, sg) for s in (0, 3, 'W', 1, 2) for sg in (1, -1)]: k, v = loop(a); mp.mp.dps = 70; F[k] = mp.mpf(v)
    print('1. residue of 1/eps (dimensional regularisation)      from r -> infinity     from r -> 0    expected from r -> 0')
    for s, name, n, e in ((0, 'scalar', 1, -2), (3, '2-form', 1, -2), ('W', 'Weyl fermion', -2, 1), (1, 'photon', 2, 0), (2, 'graviton', 2, 0)):
        r = (F[(s, 1)]-F[(s, -1)])*x/2; print('   %-14s %18s %28s %18s %14d' % (name, mp.nstr(r, 13), mp.nstr(mp.mpf(16*n)/3, 8), mp.nstr(mp.chop(r-mp.mpf(16*n)/3, 1e-15), 10), e)); assert abs(r-mp.mpf(16*n)/3-e) < 1e-15
    N = lambda s, d: d-1 if s == 1 else (d+1)*(d-2)/2; t = [F[(2, sg)]-N(2, 3-2*sg*x)/N(1, 3-2*sg*x)*F[(1, sg)] for sg in (1, -1)]; dr = (t[0]+t[1])/2; p = pw(nw); ex = mp.mpf(56)/27+8*mp.pi**2/3
    print('2. finite part, graviton - photon:  loops', mp.nstr(dr, 20), '  partial waves', mp.nstr(p, 20), '  56/27 + 8 pi^2/3 =', mp.nstr(ex, 20)); assert abs(dr-ex) < 1e-18 and abs(p-ex) < 1e-15; print('all agree')
