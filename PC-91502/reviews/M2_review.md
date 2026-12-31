# Referee report on `solution/M2_count_and_linear_map.md`

**Overall verdict: PASS WITH FIXES.** Theorem 1, Lemmas 1–3, section 1.6 and Proposition 2 are correct; I found no gap in their proofs and no counterexample. The fixes concern statements around them: one missing hypothesis and one overclaim in section 5, two remarks after Proposition 2 that are false as literally written, and one unjustified "iff".

Second referee, independent of the authors and of the interrupted first review. Reviewed version: md5 f462c8b4f68b1a2f5c17f9c975f511af (173 lines). [WY] = arXiv:2612.38270v2. Scripts are in `reviews/scratch_M2b/` unless another folder is named.

---

## 1. Findings

### Required

**F1. Section 5, second paragraph: "at any remaining configuration (lambda<1, C>0)" is not what is proved.** *Moderate: scope claim false as written, theorem unaffected.*
Proposition 2 assumes that the radii are non-resonant. A matched triple with mu_N(r_j)=0 for some N>=2 is not covered; the map L_{r_j} is not even defined at order N there. Two other places have the same problem:
- section 3, "Consequently": "amplitudes of additional resonances" is listed among the extra parameters, which contradicts the standing assumption;
- section 4, row 2 ("second (static) resonance ... same"): stated as a verdict, but not proved.

*Fix, either:* (a) write "at any remaining **non-resonant** configuration", drop the resonance amplitudes from the list and mark row 2 as "expected, not proved"; *or* (b) add the following count, which needs neither (i), nor G_n != 0, nor non-resonance.
> The components of order <=N of LL h are 4N+2 numbers and depend only on h_{j,n}, n<=N+1, that is on 3(N+2) numbers. Hence the range (and its closure) has codimension >= N-4 for every N, so it is infinite. A resonance at one radius changes this by finitely many amplitudes and solvability conditions. Reference fields with finitely many multipoles only enlarge the band width.

Side remark: b_n(r_j)=0 is harmless, because the multipliers extend continuously (d_n -> infinity). By Theorem 1 the only real exclusion for a triple is mu_n(r_j)=0 with n>=2.

**F2. Section 5, second paragraph: "so a fixed-point construction with finitely many parameters is impossible there"; also the title, "is not available".** *Moderate: this is the headline conclusion and it overstates.*
What is proved is that the linearization at three concentric balls, plus any finite-rank term, has no right inverse. So the contraction scheme of [WY] cannot be set up at that reference configuration. This does not make every fixed-point construction impossible: another (non-spherical) reference configuration, contrast that is not large, or a smaller codomain are not addressed.
*Fix:* say exactly that, e.g. "so the Wu–Yang scheme, which inverts this linearization, cannot be carried out there even with finitely many extra parameters". Title: "Why the Wu–Yang mechanism does not supply a third nested domain".

**F3. Section 3, Remark (1) (two domains: "finite-dimensional kernel and cokernel") is false for one weight t, and is not covered for lambda=1.** *Minor.*
The two-term recurrence has limiting weighted multiplier (t*/t)^2 with t* = r_1 sqrt(kappa_*), where kappa_* = [2(1-rho^d)/(d(1-rho^2))] R^d/|C| is the constant of [WY, Lemma 4.3] (for d=2, t* = rR/sqrt|C|). At t=t* the range is not closed. For every Wu–Yang pair kappa_*<1, so t* lies inside the allowed interval (0,r_1). Numerically, for the M1 pair with d=2 (t* = 0.785 r_1), the smallest singular value of the N x (N+2) tail section at t* is 1.26, 0.645, 0.326, 0.164, 0.082 for N=50,...,800, i.e. ~1/N; at 1.2 t* and 0.8 t* it stays near 3.8 and 4.7 (`v11b_pair_tail.py`). For lambda=1 the limits of the multipliers vanish and "the same computation" does not apply; [WY, Lemma 4.4] is needed.
*Fix:* add "for lambda != 1 and t != r_1 sqrt(kappa_*)".

**F4. Section 3, Remark (3): "the same matrices M_n appear for each m" is false for d=3.** *Minor; the conclusion stands.*
For azimuthal index m the coefficients become (n-m)/(2n-1) and (n+m+1)/(2n+3) (basis P_n^m); the multipliers K_n^-+ are unchanged (`v12_nonaxisym.py`, m=1,2, error 1e-31). So the matrix is M_n diag(1,(n-m)/n,(n+m+1)/(n+1)) for n>m, and its second column vanishes for n=m.
*Fix:* "the same matrices up to non-zero column factors (n>|m|)". The m=0 sector alone already gives infinite codimension.

**F5. Section 3, "Triple map": the "iff" is not justified, because q^1_0 is dropped with the comment "keeping it only adds equations".** *Minor; the omission is harmless, but for a reason the text does not give.*
For every s, lambda and h, exactly: q^1_0 = 2 q^0_1 (d=2) and q^1_0 = q^0_1 (d=3), since K_0^+ = -2 resp. 3A and G_1 = -1 resp. A (`v1c_low_orders.py`, symbolic; `v4_*.txt`, numerical). This is the linearized flux identity behind [WY, `lem:missing`]. So the omitted rows are multiples of kept rows: the kernel is unchanged, and the range only gains two scalar conditions, y^1_0 = kappa y^0_1 and z^1_0 = kappa z^0_1 with kappa = 2 resp. 1.
*Fix:* add this sentence.

### Recommended (cosmetic or clarifying)

**F6. Section 2, symmetry formula.** (N-2)/|G| is right for **finite** G. For d=3 the symmetry group of the incident wave is O(2), which is infinite; there an orbit with finite stabilizer is infinite and the formula has no meaning (the cost 1/|H| against 2/|G|=0 shows that the count is then worse, not better). Add "finite".

**F7. Definition and section 1.6: orders n>=2.** Compatibility is the right notion (see question 1). Please add that at a radius with mu_n(s)=0, n>=2, the fields E_0,E_1 exist but are not unique, and that sharing them still forces the same (A,C). For such radii the eps->0 limit of the actual scattering field can contain, or be dominated by, the order-n multipole, so Theorem 1 does not describe every possible static limit of a triple. Section 5 should list as not covered: resonant radii of order n>=2, static limits that are not balls, and eps not small.

**F8. Section 1.2.** R is defined through d_1 = s b_1'/b_1, but the formula R = 2 int_0^s is claimed on every interval, i.e. across zeros of b_1. True, because R = s^p[(s^2-d+1)b_1^2 + p s b_1 b_1' + s^2 b_1'^2] is smooth and R' = 2s^{d-1}b_1^2 holds without division. Write R this way. (Only the first interval is used later.)

**F9. Line 94, "every monotonicity/convexity claim".** `check_T1_shape.py` tests turning-point counts and the inner/outer separation for C != 0. It does not test Lemmas 2 and 3, C=0, the d=3, lambda<1 sign counts, or 1.6. Say what it tests.

**F10. Line 95, "Three compatible radii do occur".** The document has only floating-point evidence. The claim is true: `v10_certify_triple.py` gives an interval (Arb, Krawczyk) certificate for both quoted triples, in boxes of radius 1e-20, with C>0 and lambda<1. Cite it or a similar check; it shows that Theorem 1(b) is sharp.

**F11. Proposition 2 (ii), hypothesis on U_n.** The document does not say whether it is ever satisfied. It is, on all 70 known matched triples with r_3<=22 (section 4 below), for the orders tested (n<70).

---

## 2. Answers to the five questions

**Q1. Theorem 1, Lemmas 1–3, section 1.6: CORRECT.**
- *Identities.* (1)–(4), all derivative formulas, Lemma 2, the mu formula of Lemma 3(ii) and every equation of 1.6 were re-derived by hand and with my own sympy script. No failure.
- *Sign counts (Descartes).* d=2, C>0, lambda<1: at most 2 changes for psi', so at most 3 radii. d=3, C<0, lambda<=1: 1 change (A>0) or 2 (A<0), for either sign or zero of the s^3 coefficient, and also when the constant term vanishes at lambda=1. d=3, C>0, lambda<1: at most 2 (A>0), 3 (A<0). C=0: 1 or 2. All as stated.
- *Convexity/concavity.* psi''<0 for inner x>1 uses (lambda-1)/lambda^2<=1/4; H''>0 for inner s>sqrt3 uses 12(lambda-1)/lambda^2<=3; both need Lemma 3(i), which is proved. Outer monotonicity and the "not both kinds" chains are correct. For lambda>=1, C>0: x_c<=4 and s_c<=3 with equality at lambda=1, and b_1>0 on (0,2] resp. (0,3], so Lemma 3(ii) applies.
- *Degenerate cases.* b_0(s)=0 (F=0) and b_1(s)=0 (X=0, C=-s^d) satisfy (1) and need no separate treatment; x=-C is excluded for d=2; s^3=-C is excluded for A != 0 and is the A=0 case; C=0 and lambda=1 are covered.
- *Coverage of (lambda,A,C,d).* Complete.
- *"Compatible" is the right notion.* For every s>0 the interior solution of order 0 resp. 1 is unique up to a factor and fixes the ratio of the two exterior solutions, so (A,C) in (R u {inf})^2 is well defined for every radius, resonant or not. Sharing static fields is the same as sharing (A,C); 1.6 covers A=inf and C=inf. Only the comment in F7 is missing.

**Q2. Numerical counterexample: NONE FOUND; the earlier search is convincing, and I extended it.**
r3 (ordering patterns) and r4 (2.5 million Newton starts, projective form, so including A=inf and C=inf) are sound. r4 also works as a positive control: three differently started runs per dimension all find the same number, 35, of triples with r_3<=22. My search uses a different, open criterion on true Bessel radii (`v3_pattern.py`): 203,871 pairs (lambda,C) with C<0, C=0, or C>0 and lambda>=1, 5.9 million radii, S up to 200, including lambda-1 and C down to 1e-6 and 1e-8. Violations: 0. In the control regime (lambda<1, C>0) sequences with 0, 1 and 2 turning points all occur. For the two actual Wu–Yang pairs of M1, among all 126 radii s<=400 with the same C the closest third one misses A by a relative 2.9 (d=2) and 0.69 (d=3).
Limit of any such search: it cannot exclude non-generic (tangential) coincidences. The proof does.

**Q3. Count in section 2: CORRECT** as a count (it is labelled as one). N+2 unknown real functions, 2N equations, deficit N-2. Symmetry: orbit i has shape 1/|H_i|, equations 2/|H_i|, net cost 1/|H_i|; the sum minus 2/|G| is (N-2)/|G| with N = sum |G|/|H_i|. Needs finite G (F6).

**Q4. Proposition 2: CORRECT.**
- *Consistency with [WY].* G_n, K_n^-, K_n^+ are s^{n+p} times G_{0,n}, G_{+,n}, G_{-,n} of (eq:G); c_n^-+ agree. For the two radii of a pair, the difference of the L's equals -r^n R^p/K_n^{WY} times the residual of [WY, Lemma 4.2]; the weights of X_1, X_2 are those of h and H~ with omega=r_1/t.
- *Limits.* u, v are right in both dimensions (symbolic). C != 0 and, for d=3, A != 0 finite hold by Theorem 1, so the limit determinant is non-zero.
- *(ii).* Correct, including parity: rows of (5) couple only q^0_{n-1}, q^0_{n+1}, and the largest even index is handled separately. The translation is in the kernel: G_1 = -1 resp. A and U_2 = -C resp. 2C/A are common to compatible radii, exactly. Hence det M_2=0 always and n_0>=3.
- *(iii).* Correct: Cramer's formulas, non-triviality, independence (triangular in y^1,z^1), continuity (finitely many coordinates), closed range (intersection of kernels of continuous functionals), and the converse with the right index ranges (m>=n_0+1, tail from m>=n_0-1).
- *Omission of q^1_0.* Harmless (F5).
- *Remarks.* (2) is correct (finite-rank perturbation). (1) and (3) need F3 and F4.

**Q5. Section 5: first paragraph correct; second paragraph overstates (F1, F2).** The last sentence (no exclusion of a coincidental triple) is right and should stay. Other wording: F9, F10, and row 2 of the table in section 4. The table's descriptions of 2612.41111 and of the schiffers repository match the local sources; I did not review those works.

---

## 3. The AssertionError in `scratch_M2/r7_cokernel.py`

**It is a bug of the script, not a problem of Proposition 2 (iii).** The script makes the Lambda_m vanish by changing only z^1_{m+1}. The corrected data then grow by the factor |(u_2-u_1)/(v_2-v_1)|/t^2 = 11 (d=2) or 16 (d=3) per two orders relative to the weight, so they leave Y, and the Lambda_m reach 1e17 at m=24. The residual 1e-45 is relative 1e-62, i.e. roundoff at 80 digits, but the assertion uses the absolute tolerance 1e-60.
A stable version (`v6_converse.py`) corrects (y^1_{m+1},z^1_{m+1}) together so that the data stay in Y. For N=20,40,80 it gives |Lambda_m| t^-m of about 1e-80, defects of (5) and of LL(h)=(y,z) below 1e-76, and a ratio |h|/|data| that does not grow with N on random data (0.28, 0.30, 0.30 for d=2; 0.010, 0.017, 0.006 for d=3). The block n<3 has rank 3 with 4 unknowns and 6 equations: kernel 1, three further conditions.

---

## 4. What was checked independently, and how

| item | script | result |
|---|---|---|
| all identities of section 1 | `v1a_section1.py` | all pass |
| limits of U_n, V_n; exact low orders | `v1b_section3.py` (stopped by the time limit before its last d=3 items), `v1c_low_orders.py` (covers those) | all pass |
| multipliers and c_n^-+ by collocation on perturbed balls | `v4_multipliers.py` (r5 of the first referee, read and checked before use; it had no recorded output) | max error 6e-11 |
| exact counts in rational arithmetic (d=3: roots of P, with A chosen near critical values of H; d=2: zeros of psi'), lambda near and equal to 1 | `v9_exact_counts.py` | 60,187 counts, none above the claimed bound; 3 roots of P occur only for C>0, lambda<1, A<0 |
| search for three radii | `v3_pattern.py` | no violation |
| section 1.6 on true resonant radii, 1,500 lambda per case | `v7_degenerate.py` | no violation |
| hypotheses of Prop. 2 on the 35+35 known triples with r_3<=22 (list from r4, re-solved to 50 digits), orders n<70 | `v5_triples_all.py` | all non-resonant (min abs(mu_n)=0.0016); G_n != 0 (min 2.9e-5 of its limit); det M_n != 0 for n != 2 (min 4e-4 normalized); U_n never equal for n != 2 (min relative spread 0.09). So n_0=3 and the kernel is the translation only, up to the orders tested |
| converse and closed range | `v6_converse.py` | pass |
| existence of the two quoted triples | `v10_certify_triple.py` | certified |
| Remark (1), Remark (3) | `v11b_pair_tail.py`, `v12_nonaxisym.py` | F3, F4 |
| dimension bound of F1, Wu–Yang pairs of M1 | `v13_wy_examples.py` | rank 23 of 26 (N=6) and 41 of 50 (N=12), bound 3(N+2) respected |
| the document's own scripts | `check_T1.py`, `check_T1_degenerate.py`, `check_T1_shape.py` (seeds 1–4, i.e. 10,000 of the 20,000 pairs) | all pass |

Superseded scripts kept for the record: `v1_symbolic.py` (split into v1a/v1b/v1c after a timeout) and part (B) of `v11_remarks.py` (orders too low to be conclusive; replaced by v11b).

Not checked: the nonlinear part and the function-space lemmas of [WY], document T2, and completeness of the list of 35 triples.
