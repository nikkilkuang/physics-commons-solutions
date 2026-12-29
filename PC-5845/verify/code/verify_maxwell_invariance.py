#!/usr/bin/env python3
"""
Algebraic facts used in Lemma 11 of solution.md (invariance of the Maxwell field under Killing
fields of the metric).  All checks are pointwise linear algebra in an orthonormal frame
(signature -+++, epsilon_{0123} = +1), done exactly with sympy.

 (M1) With E_i = F_{i0}, B_i = (1/2) eps_{ijk} F_{jk}, bold F := E + i B in C^3, the tensor
          T_F(u,v) = g(i_u F, i_v F) - (1/2)|F|^2 g(u,v),   |F|^2 = (1/2) F_{ab} F^{ab},
      has T_00 = |F|^2/2-type components that are functions of the Hermitian matrix F F^dagger only:
          T_00 = (1/2) tr(F F^dagger),   T_ij = -Re(F_i conj F_j) + delta_ij T_00,
          T_0i = (1/2) eps_{ijk} Im(F_j conj F_k)     (up to the overall sign fixed below),
      and conversely F F^dagger is determined by T.  Hence T_F = T_F' with F != 0 implies
      bold F' = e^{i theta} bold F.
 (M2) The duality rotation F -> cos(theta) F + sin(theta) *F multiplies bold F by a phase
      (so "bold F' = phase x bold F" is the same as "F' is a duality rotation of F"), and ** = -1.
 (M3) For a 1-form theta: theta ^ F = 0 and theta ^ *F = 0 is a linear system for theta whose 8x4
      matrix A satisfies det(A^T A) = (E^2+B^2)^2 (I1^2 + 4 I2^2), I1 = B^2 - E^2, I2 = E.B: it has
      rank 4 iff F is non-null.  For a null F = l ^ p it has the one-dimensional kernel theta = l.
 (M4) If F = xi^flat ^ p (null field with principal null direction xi), then F and *F vanish on
      pairs of vectors orthogonal to xi (i.e. tangent to a null hypersurface with normal xi).
"""
import itertools
import sympy as sp

eta = sp.diag(-1, 1, 1, 1)


def eps4(a, b, c, d):
    return sp.LeviCivita(a, b, c, d)


def hodge(F):                       # (*F)_{ab} = (1/2) eps_{abcd} F^{cd}
    Fup = eta * F * eta             # indices raised (eta is its own inverse)
    S = sp.zeros(4, 4)
    for a in range(4):
        for b in range(4):
            S[a, b] = sp.Rational(1, 2) * sum(eps4(a, b, c, d) * Fup[c, d] for c in range(4) for d in range(4))
    return S


def stress(F):                      # T_ab = F_ac F_b^c - (1/4) eta_ab F_cd F^cd
    Fup = eta * F * eta
    inv = sum(F[c, d] * Fup[c, d] for c in range(4) for d in range(4))
    T = sp.zeros(4, 4)
    for a in range(4):
        for b in range(4):
            T[a, b] = sum(F[a, c] * (F * eta)[b, c] for c in range(4)) - sp.Rational(1, 4) * eta[a, b] * inv
    return T.applyfunc(sp.expand)


E = sp.symbols('E1:4', real=True)
B = sp.symbols('B1:4', real=True)


def Fmat(E, B):
    F = sp.zeros(4, 4)
    for i in range(3):
        F[i + 1, 0] = E[i]; F[0, i + 1] = -E[i]
    for i in range(3):
        for j in range(3):
            F[i + 1, j + 1] = sum(sp.LeviCivita(i, j, k) * B[k] for k in range(3))
    return F


F = Fmat(E, B)
T = stress(F)
bF = [E[i] + sp.I * B[i] for i in range(3)]
H = sp.Matrix(3, 3, lambda i, j: sp.expand(bF[i] * sp.conjugate(bF[j])))
ok = True
# (M1)
r00 = sp.simplify(T[0, 0] - sp.Rational(1, 2) * sum(H[i, i] for i in range(3)))
rij = [sp.simplify(T[i + 1, j + 1] - (-sp.re(H[i, j]) + (1 if i == j else 0) * T[0, 0])) for i in range(3) for j in range(3)]
r0i = [sp.simplify(T[0, i + 1] - sp.Rational(1, 2) * sum(sp.LeviCivita(i, j, k) * sp.im(H[j, k]) for j in range(3) for k in range(3)))
       for i in range(3)]
print("(M1) T_00 - tr(H)/2 =", r00, "; T_ij + Re H_ij - delta_ij T_00 =", set(rij), "; T_0i - (1/2) eps_ijk Im H_jk =", set(r0i))
ok &= (r00 == 0 and set(rij) == {0} and set(r0i) == {0})
# converse: H from T
Hre = sp.Matrix(3, 3, lambda i, j: -T[i + 1, j + 1] + (1 if i == j else 0) * T[0, 0])
Him = sp.Matrix(3, 3, lambda i, j: sum(sp.LeviCivita(i, j, k) * T[0, k + 1] for k in range(3)))
rc = sp.simplify(Hre + sp.I * Him - H)
print("     H reconstructed from T minus H:", set(rc))
ok &= (set(rc) == {0})
# (M2)
th = sp.symbols('theta', real=True)
sF = hodge(F)
print("(M2) ** F + F =", set((hodge(sF) + F).applyfunc(sp.simplify)))
ok &= set((hodge(sF) + F).applyfunc(sp.simplify)) == {0}
Frot = sp.cos(th) * F + sp.sin(th) * sF
Erot = [Frot[i + 1, 0] for i in range(3)]
Brot = [sp.Rational(1, 2) * sum(sp.LeviCivita(i, j, k) * Frot[j + 1, k + 1] for j in range(3) for k in range(3)) for i in range(3)]
ph = [sp.expand((Erot[i] + sp.I * Brot[i]) - (sp.cos(th) + sp.I * sp.sin(th)) * bF[i]) for i in range(3)]
ph2 = [sp.expand((Erot[i] + sp.I * Brot[i]) - (sp.cos(th) - sp.I * sp.sin(th)) * bF[i]) for i in range(3)]
print("     bold F(rotated) - e^{+i theta} bold F =", set(ph), ";   bold F(rotated) - e^{-i theta} bold F =", sorted(set(ph2), key=str))
print("     (with these conventions the duality rotation by theta multiplies bold F by e^{%si theta})" % ("+" if set(ph) == {0} else "-"))
ok &= (set(ph) == {0} or set(ph2) == {0})
print("     T(rotated F) - T(F) =", set((stress(Frot) - T).applyfunc(sp.simplify)))
ok &= set((stress(Frot) - T).applyfunc(sp.simplify)) == {0}
# (M3)
t = sp.symbols('t0:4', real=True)


def wedge1_2(t, G):                 # (theta ^ G)_{abc} for a<b<c
    return [t[a] * G[b, c] + t[b] * G[c, a] + t[c] * G[a, b] for (a, b, c) in itertools.combinations(range(4), 3)]


eqs = wedge1_2(t, F) + wedge1_2(t, sF)
A = sp.Matrix([[sp.diff(e, tt) for tt in t] for e in eqs])          # 8 x 4
G = (A.T * A)
detG = sp.factor(sp.expand(G.det()))
I1 = sp.expand(sum(B[i] ** 2 - E[i] ** 2 for i in range(3)))        # (1/2) F_ab F^ab
I2 = sp.expand(sum(E[i] * B[i] for i in range(3)))                  # proportional to F . *F
print("(M3) det(A^T A) =", detG)
n2 = sum(E[i] ** 2 + B[i] ** 2 for i in range(3))
res3 = sp.expand(detG - n2 ** 2 * (I1 ** 2 + 4 * I2 ** 2))
print("     det(A^T A) - (E^2 + B^2)^2 (I1^2 + 4 I2^2) =", res3, "  (I1 = B^2 - E^2, I2 = E.B; F is null iff I1 = I2 = 0)")
ok &= (res3 == 0)
# null example F = l ^ p, l = (1,1,0,0) (null), p = (0,0,1,0)
l = [-1, 1, 0, 0]                    # l_flat for l = d_0 + d_1
p = [0, 0, 1, 0]
Fn = sp.Matrix(4, 4, lambda a, b: l[a] * p[b] - l[b] * p[a])
An = sp.Matrix([[sp.diff(e, tt) for tt in t] for e in wedge1_2(t, Fn) + wedge1_2(t, hodge(Fn))])
ker = An.nullspace()
print("     null F = l^p: rank =", An.rank(), "; kernel =", [list(k) for k in ker], " (l_flat = %s)" % l)
ok &= (An.rank() == 3 and len(ker) == 1 and sp.Matrix([l, list(ker[0])]).rank() == 1)
# (M4): vectors orthogonal to l = d_0 + d_1: spanned by l, d_2, d_3
tang = [sp.Matrix([1, 1, 0, 0]), sp.Matrix([0, 0, 1, 0]), sp.Matrix([0, 0, 0, 1])]
gen_p = sp.symbols('p2 p3 pl', real=True)                              # general p orthogonal to l: p = p2 d_2 + p3 d_3 + pl l
pfl = [-gen_p[2], gen_p[2], gen_p[0], gen_p[1]]
Fg = sp.Matrix(4, 4, lambda a, b: l[a] * pfl[b] - l[b] * pfl[a])
vals = [sp.simplify((u.T * G2 * v)[0, 0]) for G2 in (Fg, hodge(Fg)) for u in tang for v in tang]
print("(M4) F(u,v), *F(u,v) for u, v orthogonal to the null direction:", set(vals))
ok &= set(vals) == {0}
print("ALL MAXWELL-INVARIANCE CHECKS PASSED" if ok else "SOME CHECK FAILED")
raise SystemExit(0 if ok else 1)
