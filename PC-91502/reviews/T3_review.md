# Review of T3: "No three domains near three matched balls, and no near-spherical triple at all for large q"

Scope: sections 3.1, 3.2, 3.3 (Theorem 3, Theorem 4, Lemmas 3.1, 3.2), Lemma 3.3 and Lemma 3.4. Not reviewed: the certificate code of section 3.4; M2 Theorem 1 and T2 Lemmas A, C themselves (taken as given, only their use was checked).

**Version reviewed.** I read the file at `solution/T3_no_triple_near_balls.md`. During the review it was moved to `solution/notes/T3_no_triple_near_balls.md` (md5 6e5fe394888d06051105fff9db3ca166). I re-read the moved file completely: the mathematics is unchanged, only a 4-line header was added. Line numbers below refer to the moved file.
That header says the note is superseded by `solution/solution.md`, whose "statements and numbering differ", and mentions a new Lemma 5.3. **I have not read `solution.md`; nothing below is a verdict on it.**

---------------------------------------------------------------------------------------------------
## 1. Overall verdict: PASS WITH FIXES

* **Theorem 3 (local obstruction), Lemma 3.1, Lemma 3.2: correct.** I re-derived every step and confirmed the key identities numerically on non-spherical domains. No gap found.
* **Theorem 4: not proved as stated.** The proof breaks for compact sets RR that contain pairs with lambda != 1 accumulating at lambda = 1 (finding 1). With a small restriction of the hypothesis the proof is complete (given Proposition 3).
* **Lemma 3.3, Lemma 3.4: correct** (one numerical constant needs a word of justification, finding 3).

---------------------------------------------------------------------------------------------------
## 2. Findings

### Finding 1 — MAJOR (must be fixed; the fix is short). Lemma C is not uniform as lambda -> 1.
*Location:* section 3.2, line 35, "Lemmas A and C hold with lambda_k -> lambda_* instead of a fixed lambda (the forms in their proofs depend continuously on lambda)"; statement of Theorem 4, line 29.

This is right for Lemma A, and for Lemma C if lambda_* != 1. It is not justified for Lemma C if lambda_* = 1 and lambda_k != 1.
At lambda = 1 the form B_0 is coercive only in L^2, while the errors in (7) of T2 contain |eta_k||phi|_{H^1}. On order n
    B_0(kappa,Y) = g_n (kappa,Y),   g_n = lambda F [ eta d_0 d_n/s^2 - 1 ].
If eta_k d_0(s) > 0, then g_n passes through 0 near n_c = s^2/(eta_k d_0(s)) -> infinity. The "finite set Z" of the case lambda != 1 escapes to infinity, and the test function phi = -kappa/F of the case lambda = 1 does not control frequencies of order 1/|eta_k|.

*Explicit admissible set for which the argument fails (d=3).* Fix a radius s that is non-resonant for lambda=1, let lambda_N = 1 + s^2/(d_0(s)d_N(s)) -> 1 and RR = {(1,s)} u {(lambda_N,s): N >= N_0}. This is compact and all its pairs are regular, so Theorem 4 claims to cover it. But G_N(s)=0 at lambda_N, so for the sectoral harmonic kappa = Y_{N,N}
    B_0(kappa,.) = 0 exactly,    |B_1(kappa,.)| = O(N^{-1/2}),
because cos(theta) Y_{N,N} has norm (2N+3)^{-1/2}. Hence no lower bound that is uniform in k exists and o(1) errors cannot be absorbed.

Quantitatively, let sigma := inf_{|kappa|=1} sup_phi |(B_0,B_1)(kappa,phi)| / (|phi|_{L2}+|eta||phi|_{H1}), the norm of (7) in T2. I computed sigma for finite eta (v8, v13, v17, v18) and its limit from the principal symbols (v19), at 11 radii between 0.2 and 12 in each dimension:

| case | limit of sigma as lambda -> 1 |
|---|---|
| d=2, either sign of eta d_0(s) | positive at all 11 radii (slow convergence at s=2.2: 0.16 at n_c=800, limit 0.089) |
| d=3, eta d_0(s) < 0 | positive at all 11 radii |
| d=3, eta d_0(s) > 0 | **zero at all 11 radii**; rate approaching abs(eta)^{1/2} where d_0(s) < 0 (9 radii), abs(eta) where d_0(s) > 0 (s=4, 6.8) |

I do not claim that the conclusion of Theorem 4 is false near lambda = 1, only that it is not proved there.

*Required fix.* Assume that either lambda = 1 for all pairs of RR, or lambda != 1 for all pairs of RR (by compactness |lambda-1| >= c in the second case). A union of two such sets is also fine, since the three domains share one lambda. In the proof replace the quoted sentence by: "Either lambda_k = lambda_* = 1 for all k, or lambda_* != 1. In the second case g_n^{(k)} -> g_n with error o(1)(1+n) and |g_n| >= c(1+n) for n >= n_0, so the proof of Lemma C applies with (I_s) at lambda_*." The correction recorded in the header of the moved file is equivalent to this and is adequate. The title and every summary of Theorem 4 must carry the same restriction.

*Optional extension (sketch only, not needed).* Lemma C stays uniform near lambda = 1 when (lambda-1)d_0(s) <= 0, because then |g_n| >= c(1+|eta|n). For d=2 it should also hold for the other sign by testing with B_0 and B_1 together: at the critical frequency the two couplings of B_1 have different moduli, because d_0^2+d_0+s^2 > 0 for all s. For d=3 and (lambda-1)d_0(s) > 0 a new idea would be needed.

### Finding 2 — minor. Relative error on D_n.
*Location:* Step 3, line 96, "-D_n(r_j)(1+O(eps^2))P_n'^{(i)}". D_n(r_j) may vanish (n = lambda d_n), so the error is not relative. *Fix:* write -(D_n(r_j)+O(eps^2 r_j^{2n}))P_n'^{(i)}. The bounds used afterwards, including n=2 in Step 4, are unchanged.

### Finding 3 — minor. The constant 0.33 in Lemma 3.3 (iii), d=3.
*Location:* line 131, "lambda>=0.33/r_3 by (ii)". With only lambda < 0.5618, (ii) gives 0.237/r_3. *Fix:* add "in the second alternative of (ii) lambda <= 1/r_3 < 1/z_2 < 0.13, so 1-lambda > 0.87 and lambda > 0.334/r_3". (Even 0.237 is enough: the middle term becomes 0.055 and the sum stays below 1.3 < 3.)

### Finding 4 — minor. Use of [WY, Lemma 4.1] beyond its statement.
*Location:* line 79, (3.4). [WY, Lemma 4.1] is stated for axisymmetric displacements and, for E_1, for n >= 1. T3 uses it for arbitrary kappa and also for n = 0. This is legitimate: the derivation uses only the eigenvalues of the spherical Laplacian and is valid for n >= 0. *Fix:* say so in one sentence. (I re-derived (3.4), including signs, directly from the definition of NN, and tested it for non-axisymmetric shapes.)

### Finding 5 — minor. Uniformity in k of the maps NN, HH, KK.
*Location:* Step 2. NN, HH, c_0 and the constant in (3.5) depend on (lambda_k, r_j(lambda_k)). *Fix:* add "uniform for (lambda,s) near (lambda_*,r_j), by continuity".

### Finding 6 — cosmetic.
(a) k is both the wave number and the sequence index, C both the dipole parameter (it enters g in (N5)) and a generic constant; (N1) is missing from the list. (b) Line 38: the formula for a_00^{(j)} omits a factor 1+O(eps). (c) Line 110: for Wu–Yang pairs x_3^{(0)} is not free; it is determined by the order-2 equation and has size varpi. (d) Line 137: give the d=3 numbers in the text, not only a reference to a script.

---------------------------------------------------------------------------------------------------
## 3. Answers to the questions

**Q1 (Theorem 4 from its ingredients): correct after a fix (finding 1).**
* Different centres: covered. The far field is non-zero by Lemma A (A(s_j) != 0, resp. a_00 != 0), so closures intersect and mutual distances are bounded. The limits A(s_j)/|x-a_j| (d=3) and log|x-a_j| (d=2, the ratios of the a_00^{(j)} tend to 1) then force a_j = 0. The phase from the translation tends to 1.
* Far field possibly zero: excluded, not assumed.
* Equal limit radii: Lemma C, correct for lambda_* != 1 and for lambda_k = 1; **gap for lambda_* = 1 with lambda_k != 1**.
* Three different limit radii: Theorem 1 gives lambda_* < 1 and C > 0 (so lambda_* = 1 is impossible here); lambda_k < 1 eventually, hence s_j <= 51 < z_16 (51.0435 for d=2, 51.8170 for d=3).
* Sequences leaving compact sets: cannot happen (RR compact, centres translated back). Quantifiers: the contradiction argument does give delta and q_0 uniform over RR.
* Lemma A is used only at radii with mu_n(s) != 0. Lemma C is used after translation, for domains close to the sphere centred at 0, as required.

**Q2 (Steps 0 and 1): correct.** Step 0: data and order-1 coefficients of the translated static fields are as stated (b for d=2, -Ab for d=3, A != 0), and Brouwer applies. Step 1: kappa_* = A/3 and kappa_* = -pi/8 are confirmed by hand and numerically. All quantities claimed to be o(varpi) are, including the order-1 components orthogonal to cos(theta). For d=3, P_3^{(1)} and P_2^{(0)} are of exact size varpi, but they belong to the other parity class and never enter the order-2 equation.

**Q3 (Step 2): correct.** (3.4) has the right sign and multipliers; (3.5) is right.
* Lemma 3.1: the rotation trick, the holomorphic extension and the Schur averaging are right. Closeness of the rotated E_1^0 is not needed because KK is linear in its second argument and NN(E_1^0 o e^{tL},0) = 0 also for complex t.
* Lemma 3.2: M <= tau+kappa(sigma) holds, with kappa(sigma) of order sigma/s.

**Q4 (Step 3): correct.** (3.6), (3.7), the limits (3.3), g in both dimensions, a_{n+1}^2/a_n^2 <= (j+1)/j, the C(1+K)^{1/2} bound uniform in m, the harmless factor (n+1)^{1/2} (t_2 < t_3), and the interpolation with t_1 = t_0^{1/4}t_3^{3/4} are all right. t_3 < g makes the upward iteration converge; t_3 < r_2 keeps the analytic extension at s = r_2. Order n=2 is rightly excluded (DU_2 = 0 exactly, by translation invariance) and replaced by the gauge.

**Q5 (Step 4): complete.** The chain n = 4,6,8,... gives x_3^{(0)} = o(varpi). The terms s_i enter only the order-1 equation. The order-2 equation contains nothing else of size varpi, and D_2 is evaluated at r_j(lambda_k) -> r_j, so (N4) applies.

**Q6 (only D_2, D_3 used; Wu–Yang pairs): legitimate, and Wu–Yang pairs are not excluded.**
D_1 is used for one thing: the common fields extend analytically across |x| = r_2 down to |x| = t_0, with r_1 < t_0 < min(r_2,g). This is needed both for E_0, E_1 in Z at s = r_2 and for |x|_{t_3} < infinity.
For a Wu–Yang pair r < R, C = -M < -R^d, two things fail:
1. The fields are only known outside D_1 near |x| = r, so E_i in Z is not available at s = r.
2. Decisively, **the iteration of Step 3 fails**: M > R^d gives g < r, so no weight t_3 with |x|_{t_3} < infinity satisfies t_3 < g. The recurrence must then be solved forwards (that is the contraction of [WY]). The order-2 equation determines x_3^{(0)} of size varpi, so "x_3^{(0)} = o(varpi)" is false and there is no contradiction.

(N4) does hold for the Wu–Yang pairs I computed, so (N5) is what separates the two regimes.

**Q7: Lemma 3.3 and Lemma 3.4 correct** (finding 3 for one justification). All inequalities and constants were recomputed in both dimensions. In Lemma 3.4 the limits f_N -> d(2N^2-d)/N^2 (N >= 2) and f_0 -> -infinity are right. Lemma 3.4 does not help with finding 1: near lambda = 1 the pairs are regular, but not uniformly.

---------------------------------------------------------------------------------------------------
## 4. Independent checks (own code, `reviews/scratch_T3/`)

| what | script | result |
|---|---|---|
| limits (3.3), g, (3.8), psi' numerator, a_n ratio, Lemma 3.4 limit (sympy) | v1 | all confirmed (the "False" printed for g^2 is a sign slip in my test; the printed DU, DV give DU/DV = +g^2, as T3 uses) |
| every constant of Lemma 3.3 | v2 | confirmed; 0.33 needs finding 3 |
| (3.6), all orders, generic non-symmetric shapes and data, d=2, C>0, s=r_2 and r_3 | tsolve, v3 | residual scales like delta^2 (factor 0.0100 per decade squared) at every order, n=2 included |
| (3.6), non-axisymmetric shapes, d=3, s=r_2 and r_3 | d3, v6 | same; also component by component in m at n=2 |
| decay rate of Lemma 3.1 (free-boundary solve h=HH(E_0) with x_n of size delta t_1^n) | np2, v4b | abs(f_n) <= C (n+1)^3 t_1^n delta^2 with one C for t_1/s = 0.4–0.8 at r_2 and 0.4–0.6 at r_3 (my iteration did not converge for larger ratios at r_3). Consistent with the lemma |
| Schur average, complex points, exceptional pair of T2 | v12 | confirmed |
| Step 0/1, d=2, non-symmetric D_1, eps down to 1e-8 | v5 | P_2^{(1)}/varpi = -0.449 at 1e-8, equal to the exact prefactor, which tends to -pi/8 like 1/log; all other data o(varpi) |
| Step 0/1, d=3, non-axisymmetric D_1 | v7 | P_2^{(1)}/eps^2 = A/3 to 7 digits for the ball at eps=1e-4 (with A replaced by that of D_1 for the perturbed domain); orthogonal order-1 part O(eps^4) |
| A' = -+G_0, C' = K_1^-, convergence in (3.3) | v14 | confirmed (c = 1) |
| all matched triples with r_3 < z_16 (floating point) | trip, v9 | exactly one for each of the 560 index triples, d=2 and d=3; Lemma 3.3 and (N2)–(N5) hold for all |
| obstruction constant (distance of the order-2 forcing from the range of (3.7)) | v16 | positive for all 1120 triples, min 2.1e-3 (d=2), 3.4e-3 (d=3); small when U_n(r_2) is close to U_n(r_3) for an even n >= 4, so (N3) is really needed |
| end-to-end nonlinear test, d=2, eps>0: minimise the mismatch of the E_1-responses of D_2, D_3 over all common fields | v11, v11b | C>0: min/varpi = 311, 282, 251, 235 at eps = 3e-3, 1e-3, 1e-4, 1e-5, unchanged with more modes |
| same for a Wu–Yang pair (control) | v11, v11b | at eps=1e-5 from 100 to 13.8 (10 modes) and 0.32 (16 modes), i.e. tending to 0 as expected. Not usable: the eps=1e-3 run and the 22-mode run (Gauss–Newton not converged) |
| 24 Wu–Yang pairs, lambda = 0.4, 0.7, 1.6, 2.5 | v10 | g/r between 0.82 and 0.9995, always < 1; forcing in the range up to 1e-7 |
| uniformity of Lemma C near lambda = 1 | v8, v13, v17, v18, v19 | finding 1 |

Values from my triple list, for comparison with the certificate: smallest relative gap of U_n (n != 2): 3.55e-4 for d=2 (triple 6,12,13, n=5) and 4.02e-4 for d=3 (triple 6,8,14, n=26); smallest relative gap of D_2: 0.179 and 0.025; min g/r_1: 2.68 and 4.00; min g/r_2: 2.49 and 3.73. The d=2 values agree with the text of section 3.4.

**Limits of this review.** The numerical checks are floating point and are not proofs; the triple search used a finite grid with sign changes. Proposition 3 rests on the certificate, which I did not audit.
