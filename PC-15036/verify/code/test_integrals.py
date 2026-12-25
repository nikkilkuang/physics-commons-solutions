import random, sys
from flint import fmpq
import mpmath as mp
from integrals import *
mp.mp.dps = 40
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
R = Red(fmpq(289, 97))
d = R.d
def rel(kind, a, b):
    """return combination that must vanish; a=(a1,a2,a3), b=(b1,b2,b3). kind=(i,j): d/dk_i.(k_i-k_j), j=i means d/dk_i.k_i"""
    i, j = kind
    a = list(a); b = list(b)
    def S(c, da=(0,0,0), db=(0,0,0)):
        if c == 0: return (fmpq(0), fmpq(0))
        x = R.I(*(a[k]+da[k] for k in range(3)), *(b[k]+db[k] for k in range(3)))
        return (c*x[0], c*x[1])
    e = lambda k, s=1: tuple(s if m == k else 0 for m in range(3))
    add = lambda u, v: tuple(p+q for p, q in zip(u, v))
    tot = []
    others = [k for k in range(3) if k != i]
    bl = lambda p, q: 3 - p - q          # index of B between k_p,k_q
    if i == j:
        tot.append(S(d - 2*a[i] - sum(b[bl(i, k)] for k in others)))
        tot.append(S(2*a[i], e(i)))
        for k in others:
            c = b[bl(i, k)]
            tot.append(S(-c, e(i, -1), e(bl(i, k)))); tot.append(S(c, e(k, -1), e(bl(i, k))))
    else:
        k = [m for m in others if m != j][0]
        tot.append(S(d - a[i] - b[bl(i, k)] - 2*b[bl(i, j)]))
        tot.append(S(-a[i], e(i), e(bl(i, j), -1))); tot.append(S(a[i], add(e(i), e(j, -1))))
        c = b[bl(i, k)]
        tot.append(S(-c, (0,0,0), add(e(bl(i, k)), e(bl(i, j), -1)))); tot.append(S(c, (0,0,0), add(e(bl(i, k)), e(bl(j, k), -1))))
    return sum((t[0] for t in tot), fmpq(0)), sum((t[1] for t in tot), fmpq(0))
bad = 0; n = 0; nz = 0
for t in range(1500):
    a = [random.randint(-2, 4) for _ in range(3)]; b = [random.randint(-3, 4) for _ in range(3)]
    kind = (random.randint(0, 2), random.randint(0, 2))
    r = rel(kind, a, b); n += 1
    if R.I(*a, *b) != (0, 0): nz += 1
    if r != (0, 0): bad += 1; print('FAIL', kind, a, b, r) if bad < 5 else None
print('IBP identities tested', n, 'nonzero integrals', nz, 'failures', bad)
# absolute normalisation: I(1,1,1;1,1,0) at d->3 equals [4 pi int k^2dk/(k^2+1) (J/..)^2]/pi^{9/2}, J=2 pi^2 atan(k)/k
eps = fmpq(1, 10**8); R3 = Red(3 - 2*eps); dd = mp.mpf(3) - 2*mp.mpf(1)/10**8
c = R3.I(1,1,1,1,1,0)
val = mp.mpf(int(c[0].p))/int(c[0].q)*T_num(dd)**3 + mp.mpf(int(c[1].p))/int(c[1].q)*K3_num(dd)
exact = 4*mp.pi*(2*mp.pi**2)**2*(mp.pi/2)**3/3/mp.pi**mp.mpf(4.5)
print('I(1,1,1;1,1,0):', mp.nstr(val, 15), ' direct integral:', mp.nstr(exact, 15))
