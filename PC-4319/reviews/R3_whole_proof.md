# Referee report R3: the whole proof

- **Date (`date -u`):** Wed Dec 30 2026, review from 09:05 to 09:54 UTC
- **File reviewed:** `reviews/solution_v2_reviewed.md` (459 lines)
- **sha256:** `2b9709940558b9b9c91e4e7f77fa4c1d7e3394bf42fce0eefd7ec674aedda222` (same before and after the review)
- **Scripts and outputs:** `reviews/scratch_R3/` (all written for this review; nothing from `code` was opened or used)

## Verdict

**Theorem 1.2 is proved as stated**, up to the textbook facts the file names; I found no fatal or major problem, and the few minor points below change no statement and no estimate.

| FATAL | MAJOR | MINOR | TYPO |
|---|---|---|---|
| 0 | 0 | 5 | 2 |

I followed every step. There is no step that I had to count as "not done".

## Issues

### MINOR

1. **Lines 206–207, 226, 234 (range in Lemma 5.1(a)).** The exact formulas for `e` in the proof use (5.3), which holds only where `chi_0 = 1`, that is `|x| <= 1/2`. Lemma 5.1(a) is stated for `|z| <= 2 beta D`, but the third smallness condition `R + beta D <= 1/2` puts only `{rho_a <= beta D}` into `{|x| <= 1/2}`.
   *Consequence:* none. The second condition `4 r_1 <= beta D` is equivalent to `D <= sigma beta^2/16`, and this forces `R + 2 beta D <= 0.0101` for every configuration I tested: n-gons for all n from 3 to 1999 and n = 10^4, 10^5, 10^6, the five Platonic solids, cuboctahedron, icosidodecahedron (`cond51.py`, `groups.py`, `groups2.py`). Also, only `|z| <= beta D` is used later (Lemma 5.2(b), Proposition 8.2).
   *Repair:* write `R + 2 beta D <= 1/2` in line 206, or `|z| <= beta D` in line 226.

2. **Line 117 (proof of Lemma 3.4).** The `L^2` estimate is stated "for regular tensors", but closedness of `P(H^2_G)` needs it for all tensors in `H^2_G`. It holds there (interior `L^2` estimate, or density).
   *Repair:* "for tensors in `H^2_G`".

3. **Line 280 (Step 1 of Proposition 6.1).** An interior Schauder estimate on `B(x)` needs the right side on a larger concentric ball, while the two inclusions (`B(x)` in `{min rho_a >= 4 mu}` and in `{min rho_a <= r_1}`) are given for `B(x)` only. They also hold for `2B(x)`: starting from `6 mu` one stays above `5.1 mu`, starting from `8 mu` one stays below `9.2 mu <= 16 mu <= r_1`.
   *Repair:* one sentence.

4. **Lines 36 and 38.** "By part 5, `S_c` is a cosmological horizon and `S_a` are black-hole horizons" is true only after `m_0` has been decreased, because part 5 is a statement about the limit `m -> 0`. The same reduction of `m_0` is made, correctly, in Section 10 (line 384).
   *Repair:* "after decreasing `m_0`".

5. **Lines 5 and 424–431 against 63, 117, 168, 180, 315.** The claim "self-contained up to the textbook facts listed in Section 12" is slightly too strong. Not listed there: (i) smooth rotation-invariant tensors in polar coordinates (an even smooth function of `s` is a smooth function of `r`); (ii) the functional-analytic standard facts (compact embedding, index under compact perturbation, contraction principle); (iii) the mode equations (4.5), (4.6) and Appendix A, whose derivation is by computer algebra and is not shown. I derived (iii) independently and all formulas are right.
   *Repair:* add one item to the list, and say that (4.5), (4.6) and Appendix A are a direct computation, checked by computer algebra.

### TYPO

1. **Line 440:** pointer to `novelty.md`, a file outside this text. It has no role in the proof.
2. **Notation used twice:** `beta` (growth exponent in Lemma 4.5, configuration constant in 5.1) and `kappa` (surface gravity in (2.2), ratio `kappa_s` in Section 7).

## Verdict for each statement

| Statement | Verdict | What I did |
|---|---|---|
| Lemma 1.1 | correct | proof read; (A1), (A2) enumerated for n = 3..12, 17, 24, 60 and the five solids |
| 2.1–2.4, (2.1), (2.2) | correct | rederived; surface gravity `1/(4m)` comes from `theta = tau/(4m)` alone and does not depend on `u` |
| Lemma 3.1 | correct | symbol rederived; eigenvalues 1, −1, 1/2 (8 times) confirmed |
| Lemma 3.2 | correct | rederived |
| Lemma 3.3 | correct | second variation rederived, including the sign of `Z` |
| Lemma 3.4 | correct (MINOR 2) | test-tensor and averaging argument is complete: averaging a non-static `v` in a horizon chart gives an element of `H^2_G` and leaves the pairing unchanged, and the formal adjoint is elliptic, so `phi` is smooth across the horizon. Surjectivity on regular data between two horizons confirmed numerically |
| Lemma 4.1, Propositions 4.2, 4.3 | correct | rederived, including (4.1) and its trace |
| Lemma 4.4 | correct | rederived |
| Lemma 4.5 | correct | fundamental solution and all exponents rederived; numerical count l = 0..6 gives only `d phi_v` |
| Proposition 4.6 | correct | all cases rederived by computer algebra with symbolic `L`; (4.4) is used correctly (l ≥ 2: `B(2) = 0`; l = 0: `c_1 = c_2 = 0`; for l = 1 it holds automatically). Independent count for l = 0..7, both parities, gives exactly `T^(v)` |
| Lemma 5.1 | correct (MINOR 1) | rederived; all bounds for j ≤ 2 tested from m = 10^-9 to 10^-15 |
| Lemma 5.2 | correct | conformal formulas, `F_ij`, `E_tautau`, one-centre identity exact; bounds tested for j ≤ 1 |
| (5.5), (5.6) | correct | scaling rederived |
| Proposition 6.1 | correct (MINOR 3) | see next section |
| Lemma 7.1, Proposition 7.2 | correct | scaling and exponents rederived; continuity argument is complete |
| Lemma 8.1 | correct | verified for all 28 affine monomials and a random `Psi` |
| Proposition 8.2 | correct | sign, factor 16π, γ and every error exponent confirmed |
| Section 9 (parts 1, 2, 3, 5) | correct | rederived |
| Lemma 10.1 | correct | rederived; `K_S > 3` cannot be weakened to `K_S >= 3` (Nariai) |
| (10.2), (10.3), (10.4), conclusion, finiteness, spacetime | correct | rederived |
| Theorem 1.2, Corollary 1.3 | follow item by item | MINOR 4 concerns only the comment after the theorem |
| Appendix A | correct | all components, generic `L`, `M`, `Lambda` |

## Answers to the nine questions

1. **Lemma 3.4.** Complete. Coercivity is never used.
2. **Lemma 4.5, Proposition 4.6.** All kernel elements are found, for all l and both parities.
3. **Smallness conditions.** Every later use is covered: support of `Theta` (`8 mu`), `eta` in Step 2 (`8 mu <= r_1/2`), `eta_a = 1` on `{rho_a <= 2 r_1}`, disjoint balls for `F_s`, `chi_0 = 1` on `{rho_a <= beta D}`. The only mismatch is MINOR 1, without effect.
4. **Blow-up.**
   - The cases are exhaustive after passing to a subsequence: `t_j` bounded below (A); `t_j -> 0` with `t_j/m_j -> infinity` (B, split by the limit of `t_j/D_j`); `t_j/m_j` bounded (C).
   - Each limit is nonzero because the rescaled points stay in a compact set away from the singular points.
   - The limits satisfy the bounds needed in 4.2, 4.3 and 4.6 with exponent `nu` in (−1, 0).
   - `s_j` is an arbitrary sequence in the compact interval `I`, so the estimate is uniform in `s`.
   - Orthogonality passes to the limit because `Theta` has compact support in the variable `y`.
5. **Section 7.** `A_s` is bijective and continuous in `s`. `C_2` is independent of `m`, so there is no circular choice of constants. The two fixed points are compared in a ball on which the map is a contraction.
6. **Section 8.** Powers of `m` before division: main term 4/3; `J_3` and the `Z` term 47/30; the terms of `J_2` 131/60, 13/6, 91/60; `J_1` outside the annulus 11/6; `O(1)` terms on the annulus 3/2; remaining replacements at least 11/6. All errors are at least 3/2, so the relative error is `m^(1/6)`.
7. **Section 9.** The zero exists by the intermediate value theorem (−7/2 at s = 1/2, +7/4 at s = 2). Regularity, nondegeneracy, Gauss curvatures and `max N -> 1` are proved.
8. **Section 10.** Correct. Killing fields transverse to the boundary are excluded by Lemma 10.1, the others by the limit argument.
9. **Hypotheses and wording.** (A1), (A2) hold for all n-gons, n ≥ 3 (with the half-turns in `D_n`), and for the five solids. Only MINOR 4 and 5 concern wording that is slightly too strong.

## Independent checks and results

| Script | Check | Result |
|---|---|---|
| `modes2.py`, `modes_nonax.py`, `misc.py` | (4.5), (4.6), Appendix A by brute-force linearisation: 6 random parameter sets (`L`; two of them also with random `M`, `Lambda`); harmonics (1,0), (1,1), (2,1), (2,2), (3,2), (3,3); l = 0 | exact (defect < 10^-168, < 10^-30, 0) |
| `deduce.py` | all reductions in Proposition 4.6 for l ≥ 2, l = 1, l = 0 | exact |
| `kernel_count.py` | direct count of regular decaying solutions of the gauge-fixed system on Schwarzschild, l = 0..7, without using the file's argument | exactly one null vector, l = 1 even, proportional to `T^(v)` (all printed digits) |
| `ds_kernel.py`, `oneforms.py` | kernels in Proposition 4.3 (l = 0..6, even part) and Lemma 4.5 (l = 0..6) | no null vector on de Sitter (the smallest singular values fall only algebraically with the resolution, as the normalisation predicts); only `d phi_v` in Lemma 4.5 |
| `onto.py` | Lemma 3.4: solvability on Schwarzschild–de Sitter, l = 0..4 | residual about 10^-14 for regular data; not solvable for data that violate the horizon condition |
| `sds_linear.py`, `neck.py` | Proposition 6.1 in the one-hole analogue (`L^2` version, `nu = -1/10`), m = 10^-2 to 10^-6 | exactly one near-null direction (l = 1, ratio 13.35 m²). For l = 0, 2 the constants fall slowly (0.145 and 0.050 at m = 10^-6) towards the positive constants 0.070 and 0.022 of the flat operator |
| `conformal.py` | conformal formulas, `F_ij`, `E_tautau`, one-centre identity | exact |
| `lem5.py` | bounds of Lemmas 5.1 and 5.2, triangle, pentagon, dodecahedron, four values of `s`, m = 10^-9 to 10^-15 | constants do not grow as m decreases. The value for Lemma 5.1(a), j = 0, at m = 10^-15 is spoiled by rounding; with 50 digits (`round51.py`) it is 12.2, as for larger m |
| `lem81.py` | Lemma 8.1 | error 2·10^-13 |
| `J1.py` | `J_1` for the glued metric, n = 3, 4, 7, tetrahedron, cube; s = 1/2, 1, 2 | annulus part divided by `-16 pi B M_* gamma/A` is 1 up to 1.3·10^-5 (m = 10^-10) and 1.3·10^-7 (m = 10^-14) for s ≠ 1; for the full `J_1`, `abs(J_1 - formula) <= 0.043 m^(3/2)` in all cases, including s = 1 |
| `general_l1.py`, `onehole_lambda.py` | end-to-end test of Sections 6–8 including the correction `u`: one hole displaced by `R`, linearised at `R = 0`, where the formula predicts `c_* dlambda/dR = 16 pi` | ratio 1.00278, 1.000287, 1.0000289, 1.0000029 for m = 10^-3, ..., 10^-6; `u` has the predicted size (1.20 `r_1^(1-nu)`) |
| `groups.py`, `groups2.py`, `cond51.py` | (A1), (A2), σ, direction of `grad H^(a)`, smallness conditions | confirmed |
| `misc.py` | symbol eigenvalues; exponents in exact arithmetic | confirmed |
| `J1_sec11.py` | size of the deviations quoted in Section 11 (with a different cut-off) | 9.9·10^-4 at m = 10^-6 and 8.6·10^-6 at m = 10^-9; the quoted 4.0·10^-3 and 5.2·10^-5 are plausible |
| `scan.py` | LaTeX balance, equation tags, references | no errors |

One intermediate failure was in my own script (a wrong index offset in the first version of `conformal.py`), not in the file.

## Limits of this review

- The textbook facts of Section 12 (Agmon–Douglis–Nirenberg/Morrey estimates, elliptic regularity, isometry group of a compact manifold with boundary) were accepted, not proved.
- The numerical checks use floating-point arithmetic, not interval arithmetic. They support the proof but are not part of it.
- The uniform estimate of Proposition 6.1 for n ≥ 3 holes was checked by reading the proof. The numerical test covers only the one-hole analogue, and in `L^2` instead of Hölder norms.
- I did not solve the nonlinear problem numerically for n ≥ 3.
- I did not run or read the author's scripts. The entries of the table in Section 11 were not reproduced, apart from the rough comparison above.
- I had no access to the cited papers. Statements about McCormick, Dias–Gibbons–Santos–Way, LeFloch–Rozoy and the other sources, and all claims of novelty, are not checked. The algebra attached to them (`R^3 = sigma m`; `sigma = 1/4`, `(2R)^3 = 2m` for two holes) is right.
