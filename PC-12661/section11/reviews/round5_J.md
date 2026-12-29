# Round 5, review J: the mathematics of the final text (Appendix B)

Started 2026-12-29 06:53 UTC, finished 07:21 UTC. Scratch directory: /tmp/refJ_round5 (own scripts in /tmp/refJ_round5/code).

**Versions.** `carryover.md` and `map.md` were changed while I was reading (07:02 and 07:11 UTC). I read the version of 06:53 completely, then every changed passage of the version of 07:11 (md5 c216f140... for carryover.md, 00750d29... for map.md; short_version.md 7c6caa16..., unchanged). Line numbers below refer to the version of 07:11 unless stated otherwise.

**Result in one line.** FATAL 0, GAP 0, MINOR 1 (already corrected in the version of 07:11), COSMETIC 4 (one already corrected). No verdict could be refuted. Three central bounds (B1a, Lemma B.4, (B2.2)) were confirmed by an independent, shorter argument (Section 2).

## 1. Findings

**MINOR 1. The list of places that use the coupling bounds was incomplete.** (Version of 06:53: carryover.md, B1a "Used in", l.82, and B8 "The boundary term", l.338; map.md, row "users of (N1)-(N4)", l.17.)
The bound of D after (11.12) (proof.md l.1352-1353, "D <= C[1 + (1/delta + M) X_0]") uses C_S <= 2 + 2 S^2/W and S^2/W = N S^2/(NW) <= 3M S^2/(NW), so it uses N <= 3M. The old text named only (11.10) and (11.11). Lemma 6.2(ii) uses f N <= 3TM in the boundary term as well; only 6.2(i) was named. No effect on a verdict: the constant depends on delta and M only.
*State:* corrected at 07:11, before I reported it. I checked the new paragraph against [A 4.1-4.2], 6.1-6.4 and 11.3-11.6. The division is right: only "N <= 3M" and "N = delta, w = 0 where lambda >= lambda_1" need Y <= 2 Y_max. N >= delta, (4.4), "Y > delta where w > 0" (from G_gamma(Y) <= Y^gamma for all Y) and (N5) follow from (4.3). The list of users of N <= 3M, namely (6.3), (6.7), (11.11), the bound of D, and (11.13) through 6.2(i), is complete as far as I can see. `checks/check_coupling.py`, re-run from a copy, gives the saved output.

**COSMETIC 1.** map.md (version of 06:53), l.14: "inputs have df != 0 on sigma". For solutions df != 0 on sigma too (normal derivative). Meant: f need not be constant on sigma. *State:* corrected at 07:11.

**COSMETIC 2.** map.md l.22, row "A1, second half", last column: "the statement has no meaning as it stands". In B1b and in the Outcome the statement is true if O-hat is a disc. Fix: "if O-hat is not a disc, the statement has no meaning as it stands".

**COSMETIC 3.** carryover.md l.21 ("Both hold if O-hat is a disc") and short_version.md l.5 ("two hold if ... is a disc"): the bound |z_bar| < 8R needs a normalization of the additive constant. In Part I it is z_bar = 0 on Sigma; B1b says "let z_bar = 0 on one of them", but the two summaries do not. Fix: add "(with z_bar = 0 on one of the sigma_i)".

**COSMETIC 4.** carryover.md l.211, last sentence of the first paragraph of the "Complement": "The repairs need neither of the two." It is not clear what "the two" are. Fix: "The repairs use neither Proposition B.6 nor Proposition B.6'."

## 2. The places I attacked hardest, and what happened

**(1) B1a, Lemma B.4, (B2.2): bounds of rho_bar, z-hat and critical points for every topology and every measurable qbar.**
(a) I re-derived the proofs in the text; no error. (Steps 1-3; the kernel integral (2/pi) log((1+t)/(1-t)); tan maps |Re| < pi/4 into the unit disc, Schwarz-Pick, |sec^2| >= 1 - |tan|^2; 1 + 2pi < 2.7^2.)
(b) *Independent proof with better constants.* For r > R write rho_bar = r sin(theta) + sum b_n r^-n sin(n theta) (theta = polar angle). Test (B0.3) with a radial cut-off times rho_bar. For every R'' > R this gives
0 <= int_{B_R''} |d rho_bar|^2 dA = (pi/2) [ R''^2 - sum n b_n^2 R''^(-2n) ], hence sum n b_n^2 R^(-2n) <= R^2.
By Cauchy-Schwarz, for r > R:
 - |d Zbar^e/dZ - 1| <= R^2/(r^2 - R^2). This is (B2.2) without the factor 4; so all critical points have r <= sqrt(2) R.
 - |Zbar^e - Z| <= R (-log(1 - R^2/r^2))^(1/2). So |zbar^e| <= 2.54 R on r = 2R, and |z-hat| <= 2.54 R in Lemma B.4 (text: 4.2 R).
 - With Lemma B.2 (the maximum over B_tR lies on r = tR): rho_bar <= min_t [ t + (-log(1 - t^-2))^(1/2) ] R = 2.25 R on B_R (text: pi R).
So the three statements are confirmed. This argument does not need Steps 2 and 3 of A1 or Schwarz-Pick; the authors may use it as a simplification, but nothing requires it.
(c) *Adversarial test* (`markov_interior.py`, `markov_interior2.py`, `energy_bound.py`). I replaced B_R by an arbitrary symmetric Markovian form with killing on the half circle r = R (nonlocal conductances C_ij >= 0, killing k_i >= 0). The trace on r = R of the Dirichlet form of any orbit surface (handles, circles and arcs of the axis, several Sigma_i, cone points) with any measurable qbar is of this type. I maximized the quantities with a gradient method (gradients checked by difference quotients) from about 14000 random starts in total (40 to 80 nodes). Largest values found: rho_bar/R = 2.000 (text: pi); |zbar^e|/R on r = 2R 2.500 (text 4.2; my bound 2.54); radius of a critical point 1.25 R (text sqrt(5) R; my bound sqrt(2) R); |dZbar^e/dZ - 1| (r^2 - R^2)/(4R^2) = 0.244 at r = 1.3R and 0.248 at r = 2.2R (text 1; my bound 0.25). In 3000 random interiors sum n a_n^2 <= 1, a_n = b_n R^(-n-1) (lattice version of n), was never violated. Critical points with r > R do occur, which agrees with the negative verdict on A3.

**(2) "z_bar is multivalued unless O-hat is a disc"; "A1 second half and A3 hold as printed if O-hat is a disc".** Both re-derived. The first: argument principle, Z_bar injective, every boundary circle meets Gamma or infinity. The second also by another route: in the disc case Z_bar is injective, so the complement of the image of {|Z| > R} in the doubled plane is a continuum of capacity R, symmetric under reflection, that contains the image of B_R and the pole of the sigma_i with z_bar = 0. Its diameter is at most 4R. So |z_bar| <= 4R and rho_bar <= 2R on B_R for every N_Sigma, with exceptional orbits, and for measurable qbar. A zero of d Z_bar in the interior would contradict injectivity, so A3 follows as printed. The case N_Sigma = 0 does not occur (Theorem 3 assumes Sigma nonempty).

**(3) Proposition B.6.** (b): R(g) = 0, two ends, theta_+ < 0, K = E = B = 0, annulus, symmetry, order of x_1 from (B3.1) (total 3 = 2 + 1): all hypotheses of Theorem 3 hold. (a): f_n is smooth on M up to r = R and satisfies (2.5); N = 1 satisfies the conditions of [A 2.3]; the freedom Z -> Z + ib + O(1/Z) in the choice of the coordinates is the one that [A 9.2(a)] uses, and it keeps the fall-off. I re-derived (B3.2), the area/capacity bound, the limit F = (R/R_0) Z, (i), (ii), the maps Theta_n, Hurwitz, and the crossing argument (a zero on the axis is excluded by Lemma B.3(a)). No error.

**(4) Proposition B.6'.** Scaling of (3.5) re-derived (delta R times the equation; the terms kappa R^2/delta and K_R = R K are right). Barrier, radii of the balls, Taylor step, W^{2,6} step, limit, 16/21 and 5/21: correct. I opened [Wa] and [Ki]. [Wa, Theorem 1.1] needs H1-H5 with phi = 0; they hold (F is linear in the Hessian, C^1 in all variables with uniform bounds because l >= 5 in (1.1), elliptic for |Du| <= 1), and its conclusion includes ||u||_{C^2} <= delta', as used. [Ki, Theorem 1.8] with (1.8), (1.13), (1.15) is quoted correctly (gamma <= 1/4, interface C^{m+1,gamma}, u assumed C^{m,gamma}).

**(5) Local form, positivity, steps called "verbatim".** Lemma B.1 (normalization with one and two reflections, F^p at e_l, averaging of test functions, the two different quarter planes at the poles of Sigma_i), B.2, B.3, B.5, B.7, B3 items 1-6 with the flux 8 pi^2 k rho_bar(x_i), (B3.1) through the double-double: re-derived, no error. A4(i) is pointwise. A7: local in M; 2 N_Sigma caps; no exceptional orbit in the region. Section 5 of the package contains no use of z_bar. A6: only Step 2 changes; (B6.1) and the density of functions with bounded support are correct.

**(6) B8.** Both tables compared with [A 6.6] and [A 11.6]. The smallness condition on epsilon_1 for the crude bound of E depends on R, T, M only, so the choice of j_a is not circular. R >= R_5 and epsilon_1 <= 2T/R^2 can be added without a conflict (R_1 large; epsilon_1 last).

## 3. Search for uses of A1-A7 in Sections 11-14
I read l.1249-1709 and searched them by pattern for references to Sections 2-7, (N1)-(N5), (F1)-(F5), 4R, 8R, the interface and the conjugate function. Apart from MINOR 1, I found no use that map.md does not list. The line numbers in map.md are right, including the new ones (1252, 1352-1353, 1380). In 12.4 and 13.1, W requires only grad U in L^2, U in L^6, potentials in W^{1,1}_loc and finite I, so local charts in W^{1,2} are enough (B3, item 6).

## 4. Passages changed last
- B3 item 5, last bracket: agrees with the saved output (J = -1.732985, -6.353189, -14.725884; differences -4.3e-08, -3.7e-08, +6.3e-06; 16 pi m = 15.079645; the last one with orders 36 x 22). I re-ran the script from a copy with orders 16 x 11: J = -1.732959, -6.353105, -14.725873, differences 3.6e-07, 1.7e-05, 5.2e-03. At this low order the script prints "SOME FAILED", because its tolerances are for higher orders. For T = 1.5 the difference falls with the order (5.2e-03, 3.3e-04, 6.3e-06).
- "Checks" after Proposition B.6: every number agrees with the saved outputs of check_wormhole, check_b6_direct, check_b6_harmonics, check_b6_exterior, cross_interface. I re-ran check_b6_exterior and the first part of check_b6_harmonics (n = 180, T = 0.95, 1, 2) from copies: same numbers. The others were not re-run. check_large_R, check_b2_bound and check_coupling were also re-run from copies: same output.
- First paragraph of the "Complement": correct and consistent with short_version.md; see COSMETIC 4.
- New text of 07:11 (B1a "Used in", B4(i), B8, map.md): correct.

## 5. Agreement of the three files
carryover.md, map.md and short_version.md give the same verdicts. I found no claim stronger than what is proved. Sentences that can be misread: COSMETIC 2, 3, 4.

## 6. Not checked
- README.md and all numbers from the random surfaces (not my part); check_random_surfaces was not read.
- The source code of most checks. I read check_interface_flux, check_mass_formula_annulus and check_coupling, and parts of check_b6_direct and check_wormhole. check_wormhole, check_b6_direct, cross_interface and check_mass_formula_annulus were not re-run; check_disc_case did not finish within my limit of one minute.
- The reference to `reviews/round1_B_scripts/` (I was not allowed to open that directory).
- The proofs of the quoted standard theorems, and the sources in B.R other than [Wa] and [Ki].
- Section 5 of the package beyond the places that A5-A7 touch; A8, A9; Section 13 beyond the search for uses.
- My maximization in Section 2(1)(c) is numerical (local optimizer, random starts); it proves nothing. The bounds in 2(1)(b) are proved.

## 7. Verdict per item

| Item | Verdict of the text | My result |
|---|---|---|
| A1, first half | with changes (B1a) | NOT REFUTED (confirmed by a second proof) |
| A1, second half | true if disc; fails as stated otherwise; with changes (B1b, B.4) | NOT REFUTED (disc case and B.4 confirmed by a second proof) |
| A2 | one change (B2) | NOT REFUTED ((B2.2) confirmed by a second proof) |
| A3 | true if disc; fails in general (B.6); holds for large R (B.6'); with changes (B.5) | NOT REFUTED |
| A4(i) | verbatim | NOT REFUTED |
| A4(ii) | with changes (B.7) | NOT REFUTED |
| A5 | with changes | NOT REFUTED |
| A6 | one change | NOT REFUTED |
| A7 | verbatim | NOT REFUTED |
| B8, constants and order of choices | not affected | NOT REFUTED |
| The map is complete | | version of 06:53: NOT REFUTED BUT INCOMPLETE (MINOR 1); version of 07:11: NOT REFUTED |

END OF REPORT
