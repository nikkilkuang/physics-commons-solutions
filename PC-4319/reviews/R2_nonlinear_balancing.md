# Referee report R2: approximate solution, nonlinear problem, balancing, existence, isometry group

**Date:** 2026-12-30, started 08:10 UTC, finished 08:42 UTC (`date -u`).
**Reviewed file:** `reviews/solution_v1_reviewed.md` (406 lines). Line numbers below refer to it.
**Scope:** Sections 1, 5, 7, 8, 9, 10, and whether Theorem 1.2 follows from the parts. Proposition 6.1, Lemma 3.2, Lemma 3.3 and
Proposition 4.6 were assumed as stated; I checked that they are applied within their hypotheses. This is not a review of the linear theory.

## 0. Result in brief

(ASCII notation: gt is the glued metric g-tilde, D_g is the operator called calligraphic D in Section 8, eps_m, chi, eta, ... as in the text.)

- FATAL: none. MAJOR: 1 (last clause of part 4 of the theorem; complete repair given). MINOR: 4. TYPO/notation: 2.
- Given the linear theory, parts 1-3 of Theorem 1.2, finiteness of Isom(M,h), absence of an **axial** Killing field and
  Corollary 1.3 follow.
- The clause "no Killing field, axial **or otherwise**" does not follow from what is written if "Killing field" means a Killing field of h.
  It is true, and Issue 1 contains a proof.
- There is no step in my scope that I could not follow.

## 1. What I checked and how

Every formula and estimate in Sections 5, 7, 8, 9, 10 was rederived by hand. In addition I wrote independent scripts (folder
`reviews/scratch_R2`, outputs in `out_*.txt`; each runs in at most about 90 s). They do not use the author's code.

| Script | Check | Result |
|---|---|---|
| `s1_symbolic_sec5.py` | Ein+3g formulas and the F, K, E_tautau decomposition of 5.2(c), against a brute-force 4D Ricci tensor on random rational 2-jets (exact arithmetic); (5.1), (5.3), exact formulas for e, X_+ + X_-, d_R log N_0, one-centre identity | all exact |
| `s2_lemma81.py` | Lemma 8.1 with B = 0.7, 1, 1.6, random affine k, random direction, **non-radial** cut-off, random Psi singular at 0 | agrees to 2e-9; spatial affine part gives 0 (4e-10) |
| `s3_pairing.py`, `s3c_pairing.py` | J_1 of the true glued metric: generic 4D curvature by 8th-order finite differences in 80-bit arithmetic with step-size control, C-infinity cut-off, randomly rotated configurations | table below |
| `s4_scaling.py`, `s4b_51a.py` | Lemma 5.1(a),(b) and 5.2(b),(c): suprema of the ratios, with derivatives j = 0,1,2 (5.2(b): j = 0), as m goes to 0 | bounded |
| `s5_exponents.py` | all powers of m, recomputed from the integrals in exact fractions | Section 3 |
| `s6_Ta_and_sec10.py` | tr T_a = 0 and div T_a = 0 (evaluated to over 100 digits at a random point), first-order expansion of T_a (symbolic), first identity in (5.6) (quadrature), rank of (U,t) -> (t+U p_a)_a | confirmed; rank 6 of 6 for all n >= 3 tested, 5 of 6 for n = 2 |
| `s7_killing_boundary.py` | counterexamples to the inference in Issue 1 | confirmed |
| `s8_schw_kernel.py` | spot check outside my scope: decaying kernel of L_S by spectral collocation, both parities, l <= 4 | dimension 1 for l = 1 even, 0 otherwise |
| `s9_J2_operator.py` | size of (D_gt - D_in)T_a and L(eta_a T_a); Lemma 3.3 on the glued metric | bounds confirmed; adjoint defect equals int<Zu,v> to 5 digits |

J_1/(mD), computed against the predicted -16 pi B M_* gamma/(A m D). "Annulus" is the converged finite-difference value; the last
column includes the outer region.

| config, m | s | annulus | predicted | (J_1 - pred)/m^(3/2) |
|---|---|---|---|---|
| triangle, 1e-9 | 0.5 | -175.92121 | -175.92658 | +0.067 |
| triangle, 1e-9 | 1 | -0.00025 | +0.00015 | -0.005 |
| triangle, 1e-9 | 2 | +87.96068 | +87.96425 | -0.045 |
| triangle, 1e-11 | 0.5 | -175.92854 | -175.92907 | +0.006 |
| tetrahedron, 1e-10 | 0.5 | -175.92673 | -175.92842 | +0.022 |
| hexagon, 1e-10 | 2 | +87.96331 | +87.96444 | -0.024 |

So sign, coefficient and the O(m^(3/2)) error of J_1 are confirmed. The outer contribution approaches the value I computed by hand,
m^2 D r_1^(-1) (-16 pi/s^2 + 20 pi s).

Three remarks on my own numerics. (i) `s3_pairing.py` uses finite differences also just outside 2r_1; its "out" column is polluted by
stencils that reach into the cut-off zone and should be ignored. `s3c_pairing.py` replaces it by the exact outer formula. (ii) Its rows
m = 1e-5 and 1e-7 lie outside the range where the proof applies, see Issue 4. (iii) In `out_s4.txt` the entries for 5.1(a), j = 2, at m = 1e-13 are
roundoff; `s4b_51a.py` repeats that test with a cancellation-free formula for e and the ratios are bounded.

## 2. Issues

### Issue 1. MAJOR as worded (short complete repair below; the headline claim is not affected)
**Location:** Theorem 1.2(4), second sentence (line 33); Section 10, first and last paragraphs (lines 355, 369).

**Problem.** "The isometry group of (M,h) is finite. In particular (M,h,N) has no Killing field, axial or otherwise." On a manifold with
boundary a Killing field of h need not be tangent to the boundary; then it generates no isometries of (M,h), and finiteness of Isom(M,h)
says nothing about it. This already happens for static triples with Lambda = 3:

- de Sitter hemisphere: h has a 6-dimensional Killing algebra, only 3 dimensions of it are tangent to the horizon;
- Nariai, h = dr^2 + g_{S^2}/3, N = sin(sqrt3 r): d/dr is a Killing field of h with d/dr(N) nonzero on the horizons.

Section 10 starts from a one-parameter **group** of isometries and uses phi^t(S_a) = S_a in an essential way. So it excludes exactly
the Killing fields tangent to dM (in particular all axial ones, and all that preserve N), and no others.

**Repair A (wording).** Say "no Killing field tangent to dM, in particular none that preserves N and no axial one".

**Repair B (proves the sentence as it stands).**
*Lemma. Let (M,h,N) be a static triple with Lambda = 3 and S a boundary component with Gauss curvature K_G > 3 everywhere. Then every
Killing field K of the interior satisfies K(N) = 0.*
Proof. K solves a linear ODE along curves transverse to dM, so it extends smoothly to M. Put f = K(N). Applying L_K to (1.1) gives
Hess f = f(Ric - 3h). The trace of (1.1) gives R_h = 6. S is totally geodesic, since Hess N = 0 where N = 0. The trace of Hess f over TS
is Delta_S f = f(R_h - Ric(n,n) - 6) = -Ric(n,n) f, and the Gauss equation 6 = 2K_G + 2Ric(n,n) turns this into
Delta_S f = (K_G - 3) f. Multiply by f and integrate over S: f = 0 on S. For X tangent to S, 0 = Hess f(X,n) = X(n f), so n(f) is constant
on S, and so is n(N), which is nonzero. With c = n(f)/n(N), the function f - cN has vanishing 1-jet on S and solves
Hess u = u(Ric - 3h), a linear ODE along curves, so f = cN on M. At an interior maximum of N we have f = dN(K) = 0, so c = 0. QED

*Application.* By |nabla^i u| <= C eps_m w^(nu-i), i <= 2, the horizons S_a have K_G = (4M_*^2)^(-1)(1+o(1)), which exceeds 3 for small m.
So any Killing field K of h satisfies K(N) = 0, is tangent to dM, is complete, and generates isometries; as Isom(M,h) is finite, K = 0.

*Bonus.* If xi = a d_t + X is a Killing field of the static spacetime -N^2dt^2 + h, then X(t,.) is a Killing field of h for each t, so
X = 0 and a is constant. So the only Killing fields of the static spacetime are multiples of d_t. This is the statement a
relativist will want, and it does not follow from finiteness of Isom(M,h) alone.

(I checked Delta_S f = (K_G - 3) f on the two examples above, where K_G = 1 and 3, consistent with the lemma not applying to them.)

### Issue 2. MINOR
**Location:** Proposition 7.2, continuity of lambda (lines 306-308).

**Problem.** The idea is right, and F_s does what is needed: in the coordinates (tau_S, y) it is the identity near S_a, precisely because (5.1)
fixes the surface gravity independently of s. But the last sentence skips four points: the weighted norm and the ball in which the
fixed point is unique depend on s; the constraint int<v,Theta_s> = 0 depends on s; Proposition 6.1 gives invertibility only for zero second
component; continuity of the nonlinear term in s is not mentioned.

**Repair.** Let A_s(v,lambda) be the displayed operator. It is bijective onto C^{0,alpha}_G x R, because F_s^*Theta_s has nonzero pairing with
itself, so any second component can be reached. Let G_s(v) be the first component of A_s^{-1}(-E_s - Q_s(v), 0). It is defined on the
whole ball, without the constraint on v, and is a 1/2-contraction also on the ball of radius 2C_1 eps_m in the pulled-back norm |.|_s, which is
continuous in s. For s near s_0 the fixed point v_0 at s_0 lies in that ball, and
|v_s - v_0|_s <= 2|G_s(v_0) - G_{s_0}(v_0)|_s -> 0. Continuity of lambda follows from the second component of A_s^{-1}.

### Issue 3. MINOR
**Location:** Title, Corollary 1.3 (line 35).

**Problem.** "Black-hole horizon" and "cosmological horizon" are never defined, so "n black-hole horizons" is not literally contained in Theorem 1.2.

**Repair.** One sentence is enough. For example: max N = 1+o(1), so the normalised surface gravity |dN|/max N tends to 1 < sqrt3 on S_c and is
about 1/(4m) > sqrt3 on S_a (sqrt3 is the Nariai value). Or: K_G tends to 1 < 3 on S_c, and K_G > 3 on S_a.

### Issue 4. MINOR
**Location:** Section 8, line 322: "It equals 1 ..., in particular on {rho_a <= 2r_1}".

**Problem.** This needs 2r_1 <= beta D/2, that is m <= (beta/4)^6 sigma^2. That is 8.4e-9 for the triangle, 3.1e-9 for the hexagon and 4.5e-10
for the 12-gon. The condition is not stated. It matters to anyone who tests the formula: with the eta_a of the text and the triangle I find
J_1/(mD) = -204.2 instead of -175.9 at m = 1e-7, s = 0.5, and about 0 at m = 1e-5. It is harmless for the theorem, since m_0 is not explicit.

**Repair.** List the condition among the smallness assumptions on m in Section 5.1.

### Issue 5. MINOR
**Location:** Notation, line 39.

**Problem.** C is said not to depend on m and s; it does depend on P (through n, sigma, beta), G, alpha and chi. The dependence is strong: the
commutator zone in J_2 has constant about 2.4e4 for the triangle (`s9`). So m_0 depends on P, as the theorem allows.

### Issue 6. TYPO/notation
The same letters are used for different objects: calligraphic L for the Lie derivative and for the linear operators (L_omega g_0 next to
L_0 k, L_S, L_fl); G for the group and a mode function; K for the bilinear form in 5.2(c) and the Killing fields; calligraphic Q for a finite
set and the quadratic remainder; H for a horizon and the potential.

### Issue 7. TYPO
**Location:** Section 11, row `pairing_numeric.py`.
The script uses a C^4 polynomial cut-off and eta = chi(2 rho/(half the distance of the holes)), not the chi and eta_a of the text. The leading
term does not depend on this, but the table should say so.

## 3. Steps verified as correct

**Section 1.** Scaling in Lambda. Lemma 1.1, both parts. Three points of S^2 are never collinear. sigma is independent of a. The theorem is precise and
answers the question posed (three or more black holes, no axial Killing field), subject to Issues 1 and 3.

**Section 5.**
- (5.1) is equivalent to A mu = m B; its right side maps [0,2m] into itself, so mu exists, is unique and is smooth in s. (5.2), (5.3).
- G-invariance of (5.4); gt = g_0 for |x| >= 1; hypotheses of 2.3 hold with rho_0 = mu/2 and the same tau-period for all s.
- Lemma 5.1(a)-(c): exact e; p_a.grad H^(a)(q_a) = -sigma/(2R^2), with (A2) used correctly; gamma and its expansion;
  l_1 = -A^2(R/Phi(q_a) + 2 mu sigma/R^2); all remainders, using m D <= r_1^2.
- Lemma 5.2(a)-(d): the exact formula for E in (c), including mu_+ - mu_- = 2c mu_+ mu_- and the cancellation for one centre; all cases for F;
  eps_m = sigma^(1/3) m^(5/6+|nu|/2), and each of the three regions in (d).
- (5.5), (5.6), G-invariance of Theta, c_* > 0 independent of a, m, s.

**Section 7.** Scale invariance of Ein(g) - (1/2)L_W g under joint scaling, the weights in Lemma 7.1, the contraction (m^(-|nu|) eps_m -> 0),
uniqueness in the ball, F_s is an equivariant diffeomorphism that respects regularity. Proposition 6.1 is applied with f in C^{0,alpha}_G.

**Section 8.** Lemma 8.1: DEin_fl(hhat) = -8 pi B^2 delta_0 dtau^2, both signs, factors of B, no extra delta terms (d_par of 2/|Y| is locally integrable),
gauge term drops out, spatial affine terms and constants drop out. Proposition 8.2, for |nu| = 1/10, r_1 = m^(1/2); the leading term is
of size m^(4/3), and after division by B M_* ~ m a term of size m^p contributes O(m^(p-1)):

| Term | exponent p |
|---|---|
| J_3; and the Z-term of J_2 | 5/3 - abs(nu) = 47/30 |
| J_2: 3 eta T_a ; (D_gt - D_in)T_a ; commutator | 131/60 ; 13/6 ; 91/60 = 3/2 + abs(nu)/6 |
| J_1 outside 2r_1 | 11/6 and 2 (log) |
| J_1 annulus: O(1) part of E (e', 3gt) ; quadratic terms O(D^2) | 3/2 ; 13/6 |
| J_1 annulus: DEin_in replaced by DEin_fl ; remainder of T_a ; metric and volume | 11/6 ; 11/6 ; 11/6 and 13/6 |
| A = 1+O(D^2), O(D^3) in gamma | 2 |

All exceed 4/3 and are at least 3/2, so c_* lambda = 16 pi D(s - s^(-2)) + O(m^(1/2)) is correct. I found no omitted contribution. The region rho_a <= r_1
contributes 0 because T_a is trace free. The choice r_1 = m^(1/2) is not critical: on a grid the scheme closes for r_1 = m^theta with theta
between about 0.35 and 0.65. Lemma 3.3 is applied to regular C^2 tensors, as required. Cross-check: to leading order gamma = 0 is
R^3 = sigma m, the Newtonian balance between the radial component of the attraction by the other holes and the cosmological repulsion R; for two
holes it gives d^3 = 2m.

**Section 9.** Values -7/2 and 7/4 at the ends, error O(m^(1/6)) after division by D, intermediate value theorem on the closed interval,
|s_m - 1| <= C m^(1/6). |u| <= C eps_m m^(-|nu|) -> 0, so Lemma 3.2 applies and N > 0 in the interior. Surface gravities 1 and
1/(4m) from (2.2); smoothness of h and N up to dM; topology; transitivity on S_1,...,S_n.

**Section 10** (for one-parameter groups of isometries). (10.1), including the contribution of u. (10.2), both bounds. (10.3): linear system for
(K, nabla K), C^1_loc limit, K_infinity nonzero. Convergence of flows. The identity 0 = y.(t + U p_a) - t.p_a and the linear algebra. The
argument applies to all isometries of (M,h), not only those preserving N, and to every choice of s_m.

**Spot checks outside my scope, no error found:** (2.1), (2.2), Lemmas 3.1-3.3, (4.1), Propositions 4.2 and 4.3, Step 2 of Proposition 6.1 (by hand);
Proposition 4.6 for l <= 4 and Lemma 3.3 on the glued metric (numerically). I also reran `flat_force.py tt`, `sigma_table.py`,
`outer_error.py`, `even_general.py`, `odd_general.py`, `deductions.py`; they reproduce the stated results.

## 4. Verdict

**Does Theorem 1.2 follow, given the linear theory?** Yes for parts 1-3, for the finiteness of Isom(M,h), for the absence of an axial Killing field, and for
Corollary 1.3. For the clause "or otherwise" in part 4: not as written; yes with Repair B of Issue 1, which I recommend because it also
gives the statement for the spacetime. Issues 2-7 do not affect the result.

**Limits of this review.** The verdict is conditional on Proposition 6.1 and the results it uses. The numerical checks cover J_1 for the triangle, hexagon and
tetrahedron; the full nonlinear solution u was not computed, so the bounds for J_2 and J_3 rest on the estimates, which I verified by hand.
