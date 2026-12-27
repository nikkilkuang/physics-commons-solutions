"""Check 11: the Weyl invariant (2.12), as an identity of rational functions in (m, a, r, z).

Kerr metric in Boyer-Lindquist coordinates (t, r, z = cos theta, phi).  Everything is done in the
fraction field QQ(m, a, r, z): no floating point, no sample points.

  the form -N^2 dt^2 + A_1 dr^2 + A_2 dz^2 + X^2 (dphi + beta dt)^2 of Section 2.2,
  Ric = 0,
  I_1 = R_{abcd} R^{abcd}           = Re 48 m^2/(r + i a z)^6,
  I_2 = R_{abcd} (*R)^{abcd}        = (sign) Im 48 m^2/(r + i a z)^6   (the sign depends on the orientation).
"""
import itertools
import sys
import time

from sympy.combinatorics.permutations import Permutation
from sympy.polys.domains import QQ
from sympy.polys.fields import field

t0 = time.time()
F, m, a, r, z = field("m,a,r,z", QQ)
ZERO, ONE = F(0), F(1)

Sig = r**2 + a**2 * z**2
Del = r**2 - 2 * m * r + a**2
s2 = 1 - z**2
D = (r**2 + a**2) ** 2 - a**2 * Del * s2

g = [[ZERO] * 4 for _ in range(4)]
g[0][0] = -(1 - 2 * m * r / Sig)
g[0][3] = g[3][0] = -2 * m * a * r * s2 / Sig
g[1][1] = Sig / Del
g[2][2] = Sig / s2
g[3][3] = D * s2 / Sig
# the ADM form of Section 2.2: -N^2 dt^2 + A_1 dr^2 + A_2 dz^2 + X^2 (dphi + beta dt)^2
N2, bet, X2 = Sig * Del / D, -2 * m * a * r / D, D * s2 / Sig
ok0 = g[0][0] == -N2 + bet**2 * X2 and g[0][3] == bet * X2 and g[3][3] == X2
print("-N^2 dt^2 + A_1 dr^2 + A_2 dz^2 + X^2 (dphi + beta dt)^2 is the Boyer-Lindquist form identically:", ok0, flush=True)
det_block = g[0][0] * g[3][3] - g[0][3] ** 2
assert det_block == -Del * s2
gi = [[ZERO] * 4 for _ in range(4)]
gi[0][0] = g[3][3] / det_block
gi[3][3] = g[0][0] / det_block
gi[0][3] = gi[3][0] = -g[0][3] / det_block
gi[1][1] = 1 / g[1][1]
gi[2][2] = 1 / g[2][2]
for i in range(4):
    for j in range(4):
        assert sum((gi[i][k] * g[k][j] for k in range(4)), ZERO) == (ONE if i == j else ZERO)

gens = [None, r, z, None]


def d(f, i):
    return ZERO if gens[i] is None or f == 0 else f.diff(gens[i])


R4 = range(4)
dg = [[[d(g[i][j], k) for k in R4] for j in R4] for i in R4]
# Christoffel symbols, first index lowered, then raised
Gl = [[[(dg[i][j][k] + dg[i][k][j] - dg[j][k][i]) / 2 for k in R4] for j in R4] for i in R4]
Gu = [[[sum((gi[i][l] * Gl[l][j][k] for l in R4 if gi[i][l] != 0), ZERO) for k in R4] for j in R4] for i in R4]
# second derivatives of g for the lowered Riemann tensor
ddg = {}
for i in R4:
    for j in range(i, 4):
        for k in R4:
            for l in R4:
                ddg[i, j, k, l] = ddg[j, i, k, l] = d(dg[i][j][k], l)
pairs = list(itertools.combinations(R4, 2))
Rm = {}
for (i, j) in pairs:
    for (k, l) in pairs:
        if (k, l) < (i, j):
            Rm[i, j, k, l] = Rm[k, l, i, j]
            continue
        v = (ddg[i, l, j, k] + ddg[j, k, i, l] - ddg[i, k, j, l] - ddg[j, l, i, k]) / 2
        for p in R4:
            v += Gl[p][j][k] * Gu[p][i][l] - Gl[p][j][l] * Gu[p][i][k]
        Rm[i, j, k, l] = v


def riem(i, j, k, l):
    if i == j or k == l:
        return ZERO
    s = 1
    if i > j:
        i, j, s = j, i, -s
    if k > l:
        k, l, s = l, k, -s
    v = Rm[i, j, k, l]
    return v if s == 1 else -v


print(f"Riemann tensor computed ({time.time() - t0:.1f} s)", flush=True)
ric_ok = True
for j in R4:
    for l in range(j, 4):
        v = sum((gi[i][k] * riem(i, j, k, l) for i in R4 for k in R4 if gi[i][k] != 0), ZERO)
        ric_ok &= v == 0
print("Ric = 0 identically:", ric_ok, flush=True)

# mixed components R^{ab}_{cd} for a<b, c<d
Rup = {}
for (i, j) in pairs:
    for (k, l) in pairs:
        v = ZERO
        for p in R4:
            if gi[i][p] == 0:
                continue
            for q in R4:
                if gi[j][q] == 0 or p == q:
                    continue
                w = riem(p, q, k, l)
                if w != 0:
                    v += gi[i][p] * gi[j][q] * w
        Rup[i, j, k, l] = v
I1 = sum((Rup[p + q] * Rup[q + p] for p in pairs for q in pairs), ZERO) * 4

# dual: (*R)^{ab}_{cd} = (1/2) eps^{ab ef} R_{ef cd};  eps^{abcd} = -[abcd]/sqrt(-g), sqrt(-g) = Sigma (coordinates t,r,z,phi)
assert -det_block * g[1][1] * g[2][2] == Sig**2


def sign4(idx):
    return Permutation(list(idx)).signature()


I2 = ZERO
for p in pairs:
    rest = tuple(x for x in R4 if x not in p)
    s = sign4(p + rest)
    for q in pairs:
        # (*R)^{p}_{q} = s/Sigma * R_{rest q}; contract with R^{q}_{p}
        if Rup[q + p] != 0:
            I2 += s * riem(rest[0], rest[1], q[0], q[1]) * Rup[q + p]
I2 = 4 * I2 / Sig

# 48 m^2/(r + i a z)^6 = 48 m^2 (r - i a z)^6 / Sigma^6
re6 = im6 = ZERO
binom = [1, 6, 15, 20, 15, 6, 1]
for k in range(7):
    term = binom[k] * r ** (6 - k) * (a * z) ** k
    # (-i)^k
    if k % 4 == 0:
        re6 += term
    elif k % 4 == 1:
        im6 -= term
    elif k % 4 == 2:
        re6 -= term
    else:
        im6 += term
W_re = 48 * m**2 * re6 / Sig**6
W_im = 48 * m**2 * im6 / Sig**6
ok1 = I1 == W_re
ok2 = I2 == W_im or I2 == -W_im
print("I_1 = Re 48 m^2/(r+iaz)^6 identically:", ok1)
print("I_2 = +-Im 48 m^2/(r+iaz)^6 identically:", ok2, "(sign %s)" % ("+" if I2 == W_im else "-"))
print("I_2 is not identically zero:", I2 != 0)
print(f"time {time.time() - t0:.1f} s")
sys.exit(0 if ok0 and ric_ok and ok1 and ok2 and I2 != 0 else 1)
