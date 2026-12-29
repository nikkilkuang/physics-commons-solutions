# Review, round 4, reviewer I: the final text as a whole

Started 2026-12-29 05:48 UTC, finished 07:17 UTC (times from `date -u`). Fresh context. Of `/workspace/scratch/` I read only `common.txt` and `r4_I.txt`; I read nothing of `/workspace/reviews/`, `log.md`, `plan.md`.

**Result in one line.** I could not refute any verdict. Findings: FATAL 0, GAP 0, MINOR 3, COSMETIC 6. Six of the nine (M1, M2, C1, C2, C3, C6) are already corrected; open are M3, C4, C5.

**Versions.** The findings were made on the versions of 05:47 UTC (`carryover.md`, `map.md`), 05:11 UTC (`short_version.md`) and 06:14 UTC (`README.md`). At 06:53 UTC `carryover.md` and `map.md` were changed. I compared the new files with my copies of the old ones, word by word: apart from "280" -> "420" in the check after Lemma B.4 (06:14 UTC), the changes are exactly the corrections of M1, M2, C1, C2, C3, and they are right. I then read the new `carryover.md` once more completely. At 07:03 UTC one row of `map.md` was changed again; this corrects C6. At 07:10 UTC B1a "Used in", B8 "The boundary term" and three rows of `map.md` were changed, and `checks/check_coupling.py` was added: they now separate the properties of the coupling that need rho_bar <= 4R (N <= 3M, and N = delta, w = 0 where lambda >= lambda_1) from those that hold for every Y > 0 (N >= delta, (4.4), Y > delta where w > 0, (N5)). I checked this against [A 4.1, 4.2, 5, 6.1-6.4, 11.5, 11.6] and read the script; it is right, and more precise than my own M1. At 07:11 UTC "(6.5) (Lemma 6.3)" was added to B4(i) and to the row A4(i) of the map as one more place with the frame e_1; also right (the terms there carry the factors 1-k and S/W).

[A] = Part II of `prior/package/proof.md`; "l." = line of `proof.md`; "B..." = section of `section11/carryover.md`.

## 1. What I read

- `proof.md`: completely (1758 lines); Appendix A and Section 11 twice.
- `carryover.md`: completely, four times (the last time the version of 06:53 UTC), and the passages that were changed later. `map.md`, `short_version.md`, `README.md`: completely, at least twice.
- `prior/maintainer_reply.md`, for the remark on A1 that B1a quotes. It is quoted correctly.
- Scripts line by line: `orbit_hp.py`, `orbit_fem.py`, `check_random_surfaces.py`, `check_disc_case.py`, `check_interface_flux.py`, `check_b6_harmonics.py`, `check_b2_bound.py`. The other scripts once, quickly. All saved outputs.
- Sources that I opened: arXiv:2206.07884 (Theorem 1.8 and Section 2), arXiv:1111.5888 (Theorem 1.1), arXiv:0710.3680 (Theorem 2.7 and (2.46)), arXiv:1810.03003 (Section 2, (2.1)-(2.7)), and the seven Wikipedia articles named in B.R.

## 2. Why each verdict is right (own words, after re-deriving the argument)

**A1, first half (B1a), with changes: right.** In the weak equation the test functions are free on sigma. A quasiconformal map straightens the structure of qbar (reflected across sigma and Gamma; p-th power at an exceptional orbit), and Weyl's lemma gives rho_bar = Re h(w) near every point, for every measurable qbar. O minus Gamma is connected and rho_bar is unbounded, so h is nowhere constant and rho_bar is open off Gamma, also at sigma, because Re h is even there. So the maximum m over B_R sits on r = R at an angle in (0, pi). There the explicit barrier outside has the slope 2 sin(theta) - 2m/(pi R sin(theta)), which must be >= 0; so m <= pi R. Nothing about qbar inside B_R is used except ellipticity.

**A1, second half (B1b), fails unless O-hat is a disc; with changes in general: right.** If Zbar were single valued, it would take every value off finitely many horizontal slits exactly once (count near infinity), so the interior of O would be a plane domain. Every boundary circle carries axis points or infinity, so every component of the complement meets the connected set iR plus infinity. So there is one boundary circle, and O-hat is a disc. If it is a disc, z_bar is constant on each sigma_i, but next to the maximum point of rho_bar on sigma_i, z_bar takes larger and smaller values. So the maximum of z_bar over B_R is not on sigma, and the old proof works. In general, the conjugate function of the end is bounded on r = 2R by |z| plus the conjugate Poisson integral of |rho_bar - rho| <= pi R, that is by 2R + 2R log 3, and it is constant along gradient lines. All but finitely many of these run from Gamma to infinity and leave B_2R. This is Lemma B.4, and it is what the argument of Lemma 6.1 needs.

**A2 (B2), one change: right.** All of A2 takes place in the end, where qbar = q. The odd reflection of rho_bar - rho has a Laurent series in 1/Z whose coefficients have the parity that the symmetry rho -> -rho requires. This is all that A2 takes from (F3). (B2.2) (tan maps the strip |Re| < pi/4 into the disc; Schwarz-Pick) shows that the barred chart exists for r > 2.7R, which is enough for limits L -> infinity.

**A3 (B3), true on a disc; false in general as stated; with changes for w: right.** A3 gets its contradiction from injectivity. The local isothermal coordinate w is injective by construction, so the same two cases (k >= 3; k = 2 with the inner sector) give dw != 0 from both sides. Zbar = h(w) is not injective at a zero of h', and nothing keeps such zeros away from r = R. The counterexample is sound: if f oscillates fast in theta, the ring R_0 < r < R becomes conformally thin, so r = R moves to |Upsilon| = R_0 and leaves the critical point x_1 of the problem f = 0 outside; for f = 0 it is inside; the zeros of dZbar/dZ depend continuously on the amplitude and cannot come from infinity by (B2.2). So one of them crosses r = R. The Misner type data satisfy all hypotheses of Theorem 3 and have such an x_1 by the reflection mu -> -mu.
*Proposition B.6':* for solutions, N = delta and 0 <= f <= T for r >= R/4, so on the scale R the function delta f is of size delta T/R. Barrier, small perturbation theorem and W^{2,p} estimate give qbar -> q in C^{0,1/2} there, and (B2.2) for the limit, with the radius 0.4R, leaves |dZbar/dZ| >= 5/21 - o(1) on r >= R.

**A4(i) (B4), verbatim: right.** It is an inequality between densities at one point of M, from (3.4), (1.5), (2.7). In 11.5, 11.6 and Lemma 6.2 the frame occurs only with the factors S/W and 1-k, which vanish where grad f = 0.

**A4(ii) (B4), with changes: right.** Near Gamma and the poles the invariant smooth functions are the smooth functions of t^2. The odd reflection makes rho_bar = t h_1(t^2, .) smooth, and b = t beta. So Y = h_1/beta is smooth on M up to Sigma, and up to r = R from inside, and it is positive by Lemma B.3(a) and Lemma 11.1(iii). The field is then smooth on a compact manifold with boundary, and the classical divergence theorem applies. At the poles f = T on sigma is really needed for Y > 0; the text says so.

**A5 (B5), with changes: right.** Steps 1-3 of A5 use only a symmetric, elliptic C^1 matrix and test functions that are free on one side. Both are available in every chart of a finite atlas of D_a, in charts at sigma, and on the slices at the exceptional orbits (average the test functions).

**A6 (B6), one change: right.** Only the step from gradients to functions is not local. The Poincare inequality on the connected set O intersect B_R with zero trace on Gamma replaces the angular one.

**A7 (B7), verbatim: right.** The estimates are local in the three-manifold; for large j_a the region contains no exceptional orbit, and it meets Sigma in two caps per component.

**Constants and order (B8): right.** pi R replaces 4R everywhere; the constant of Lemma 11.3 becomes absolute; the smallness of eps_1 for the crude energy bound does not involve j_a, so the choice of j_a is not circular; C_10 does not depend on R_1 and R, because the term CR in (11.13) is absorbed by R <= R_1^2.

## 3. Items that were to be checked with particular care

| Item | Result |
|---|---|
| Outcome table and the two paragraphs after it | agree with B1-B8. I went through all statements that A1-A7 prove: exactly the two named ones fail as stated |
| B1a "Used in" | correct and complete in the version of 07:10 UTC; the first version was correct, but not complete (M1) |
| Lemma B.4 and the sentence after it | correct: the kernel integral is (2/pi) log((1+t)/(1-t)), at t = 1/2 this gives 2R log 3; 2 + 2 log 3 = 4.1972. "420 random surfaces ... 2.29" agrees with the saved lists (2.2914, seed 112) |
| B2 "Used in", remark on (F5) | true. The orbit metric is (Sigma_*/r^2)(d rho^2 + dz^2), so alpha_0 = U_0 + (1/2) log(Sigma_*/r^2); U_0 = -m_0/r + O(r^-2) and (1/2) log(Sigma_*/r^2) = +m_0/r + O(r^-2), so alpha_0 = O(r^-2), and the flux is that of 4 grad U_0, 16 pi m_0 |
| B3, items 1-6 | re-derived; correct. Item 5: alpha = -k log|w| + Lipschitz, flux 2 pi * 2 pi * 2k rho_bar(x_i) = 8 pi^2 k rho_bar(x_i). The numbers -1.73, -6.35, -14.73, "less than 1e-5", 15.0796 agree with the output (differences 4.3e-8, 3.7e-8, 6.3e-6; the last one with the larger number of modes, with the smaller one it is 3.3e-4). The word "interface" there is now explained (C2) |
| "Checks" after Proposition B.6 | all numbers agree with the saved outputs (one last digit was wrong and is corrected, C3) |
| Step 1 of the proof of B.6(a) | correct: the exterior Riemann map with derivative 1 at infinity is unique up to an additive constant; centring the disc at 0 fixes it, and it is imaginary by the symmetry; dZ/dZ_old and rho/rho_old are 1 + O(r^-2), and alpha = 0 on the axis is preserved |
| Steps 2-5 of B.6(a), and B.6(b) | re-derived; correct. Step 5: if D_t had no zero on |Z| = R for 0 < t < 1, the number of zeros in |Z| > R would be constant there; it is 0 near t = 0 and at least 1 near t = 1 (Hurwitz) |
| B6, Step 2, sentence in brackets | correct: with a cut-off chi(r/k), the bad term is bounded by the integral of phi^2/r^2 over k < r < 2k, hence by the Dirichlet integral over this ring, which tends to 0 |
| B8, both tables | compared line by line with [A 11.6] and [A 6.6]: correct |
| B.R, [Ki] | accurate. Theorem 1.8 assumes that A, F and also u are C^{m,gamma} on each side and that the interfaces are C^{m+1,gamma}, 0 < gamma <= 1/4, and gives C^{m+1,gamma}. The text says that u in C^{m,gamma} is a hypothesis and that the induction starts from De Giorgi-Nash |
| B.R, Wikipedia entry | accurate. "Equivalent form" is right for the area theorem. Rellich-Kondrachov is stated there for 1 <= p < n; W^{1,2} in W^{1,p}, p < 2, gives compactness in L^2 in dimension 2 |
| B.R, [Wa], Alessandrini-Nesi, [Ch] | accurate |

## 4. map.md, short_version.md, README.md

I compared every sentence with `carryover.md`. No claim is stronger than what is proved there. What is proved, what fails and why, and what is only computed is clear in all three. What is not known is said in README.md, in `short_version.md` and, since 06:53 UTC, in the main text (M2). The three passages of Appendix A that README.md calls outdated are the right ones; I found no other one, also not in the front matter of `proof.md`. A sentence that can be misread: M3 (README.md). (Two others, C1 in the map and C2 in the main text, are corrected.)

Map: the line numbers that I looked up (about 40) are right. I searched l. 1249-1707 for every reference to Sections 2-7 and to the labels (N1)-(N6), (F1)-(F5), (2.x)-(7.x). Every place where A1-A7 are used is in table 1 of the map. (The places of M1, which use only a conclusion, were missing before 06:53 UTC.) In table 2 one entry was missing (C6, corrected at 07:03 UTC).

## 5. Scripts

Runs from a private copy, at most 3 processes:

| Script | Result |
|---|---|
| `check_b2_bound.py`, `check_local.py`, `check_constants.py`, `check_f5_flux.py`, `check_large_R.py`, `check_b6_exterior.py`, `check_mass_formula_annulus.py`, `check_coupling.py` | same results as the saved outputs, all PASS |
| `check_interface_flux.py`, `check_b6_harmonics.py`, `check_crossing_value.py`, `check_wormhole.py`, `check_b6_direct.py`, `cross_interface.py A` and `B` (the last ones with at most 3 processes) | same numbers (only rounding residuals, a sign of zero and times differ), all PASS where the script has a criterion |
| `check_random_surfaces.py 0 4 0.5 all` | the four rows equal the saved rows (seeds 0, 2 medium; 1, 3 large) in every digit, apart from the times |
| `check_disc_case.py 4 0` | all resolved, no violation |
| own re-computation of the large lists (raw counts, finer sampling) | 113 saved rows with last order 6 computed again (91 of `..._large_000.csv`, 22 of `..._large_140.csv`): all equal. The other 167 cases of these two lists, and 56 cases of the small and medium lists, at order 4 (raw counts and finer sampling only) |
| own run of pending cases | seeds 280-291 (6 with f, amplitude up to 10^1.5; 6 rough), unchanged script: all 12 resolved (10 with order 6, 2 with order 10), excess 0 in all, smallest value / maximum -5.3e-4, largest value of abs(zbar^e)/R 2.23, no critical point outside; raw counts also 0 |
| README table | recomputed from the csv files with my own code: all entries agree (420 surfaces, state of 06:14 UTC) |

*Do the six scripts test what README.md says?* Yes.

*Can a violation go unnoticed?*
- *Maximum bound: practically not.* The excess is the maximum over all nodes in B_R, including those on r = R, divided by the maximum over the nodes on r = R, minus 1. So it is >= 0 by definition, and "0" means that the maximum over the nodes lies on r = R. It is reported for every case, resolved or not. Only nodes are tested; so I also evaluated the discrete solution at (2p+3)^2 points of every element: the excess computed with all these points is 0 in the 348 cases of my runs, except for 4e-7 for seed 170 and 8.4e-4 for seed 272 at order 4 (at order 10, the order of the saved row, the excess at the nodes is 0 in both).
- *"Resolved"* compares rho_bar at the 193 cell corners on r = R only. It says nothing about the accuracy inside. Since the unresolved cases are reported too, nothing is hidden.
- *Critical points:* the counter sets a negative count to 0 (C4). I computed the raw counts on r = 1.005R, 1.02R, 1.05R, 1.2R in 348 cases (113 of them at the order of the saved row, the others mostly at order 4). They are exactly 0 on all these circles, with one exception: seed 199 (rough, eigenvalues up to 735, not resolved) has at order 4 one critical point at 1.006R (raw count 2 on 1.005R, 0 on 1.0075R and beyond); at order 6 the count on 1.005R is 0. README.md counts critical points of rough cases only in r > 1.05R, so this contradicts nothing, and nothing was hidden by the cut-off at 0. (On r = R itself the raw counts are meaningless, up to 19; the docstring says so.)
- The tests stay far from the bounds (max/(pi R) <= 0.48; |zbar^e|/R <= 2.3 against 4.2; (B2.2) <= 0.6 against 4), and none of the random cases has a critical point clearly outside. So they support the statements, not the constants; and they do not test (B2.1), r <= sqrt(5) R, with a critical point outside. (`check_b6_direct.py` and `cross_interface.py` have such points.)
- *Lower bound rho_bar >= 0:* see M3.

## 6. Findings

(The quotations are from the versions before 06:53 UTC. The status is the one at 07:17 UTC. M3 and C5 refer to the version of `README.md` of 06:14 UTC.)

**FATAL:** none. **GAP:** none.

**M1 (MINOR), B1a "Used in", and `map.md`, table 1, row "11.3, l. 1291 (Lemma 6.3 ...); 11.5, (11.11)".** The first half of A1 also enters through the properties (N1), (N2), (N4) of the coupling, which [A 4.2] proves for Y <= 2 Y_max. Both texts named only Lemma 6.3 and (11.11) as places that use them. Missing were: Lemma 6.2 (f N <= 3TM in (6.3)), hence (6.4) and (11.13); Lemma 11.3, l. 1299 (Omega_a in B_{R/4} is (N4)); the bound of D after (11.12), l. 1352-1353 (N <= 3M); and the conditions of [A 2.3] on N (constant near Gamma and for r >= R/4), which a solution has to satisfy in Lemma 11.2 and (11.5). All of them use only the conclusion, so no argument was missing and no verdict changes; but the map claims to list every place. *Correction of my interim report:* there I also named (11.6), (11.10) and Proposition 11.5(b). They use only (4.4), which follows from (4.3) for every Y > 0, so they are not uses of A1. **Status: corrected** at 06:53 UTC, and more precisely at 07:10 UTC. I checked the present list and its line numbers (l. 1252, 1290, 1291, 1293, 1299, 1332-1333, 1338, 1352-1353, 1380, 1390): right and complete.

**M2 (MINOR), B3, "Complement" (or the paragraph after the outcome table).** The main text does not say that it is open whether a *solution* of (S1)-(S3) can have a critical point on the interface when R is not large or kappa R^2 > 1. README.md and `short_version.md` say it. In the main text the reader finds a counterexample that is not a solution and a positive result for some solutions, and has to infer that the rest is not known. *Fix:* add to "Complement": "Whether a solution can have a critical point on the interface for other values of the parameters is not known, and the repairs do not need to know it." **Status: corrected at 06:53 UTC** ("Whether it can fail for a solution with other parameters is not known to me.").

**M3 (MINOR), README.md, paragraph after the table of the random surfaces.** "... their numbers are less accurate, but they show no violation either" does not fit the sentence "rho_bar >= -1.1 percent of its maximum" before it: B1a proves rho_bar >= 0, and in the unresolved case seed 170 the discrete rho_bar is -1.1 percent of its maximum. This is not an error of the write-up but one of the discretization, and I checked this: there rho_bar falls from 18 percent of its maximum to 0 within one cell (eigenvalue of A about 840), and the polynomials oscillate next to this layer (extrema -0.97, +1.17, +0.49, +0.69 percent on the low side, for p = 6). As usual for such undershoots, it does not become smaller when the order grows (-0.96, -1.07, -1.05 percent for p = 6, 8, 10) or when all cells are halved (-0.99 percent for p = 6). In all resolved cases the smallest value is -0.22 percent (seed 188). (In the first 280 cases the smallest value was -0.3 percent; seed 170 came with the update of 06:14 UTC.) *Fix:* "... they show no violation of the maximum bound. In one of them (seed 170) the discrete rho_bar is slightly negative, -1.1 percent of its maximum: an undershoot of the polynomials next to a layer that the grid does not resolve." **Status: open.**

**C1 (COSMETIC), `map.md`, row A3 / Lemma 11.2:** "it can be restored for solutions with large R, Prop. B.6'" omits the second condition, kappa R^2 <= 1. **Status: corrected at 06:53 UTC.**

**C2 (COSMETIC), B3, item 5, last bracket:** "the only critical point lies exactly on the interface". In `check_interface_flux.py` the interface is not r = R but consists of the two arcs {phi = p_1}, {phi = p_2} from the axis to the circle of the axis (the docstring says so, and says why this is enough). In a section on r = R this can be misread. **Status: corrected at 06:53 UTC**; the new sentences describe the script correctly.

**C3 (COSMETIC), "Checks" after Proposition B.6:** |Z(x_1)|/R_0 = 1.187 should be 1.186. The saved output shows 1.1865, which is itself rounded; the value is 1.19832/1.01 = 1.18646. **Status: corrected at 06:53 UTC.**

**C4 (COSMETIC), `check_random_surfaces.py`, function `run`:** `nz = max(0, oo.zeros_outside(...)[0]//2)` turns a negative count into 0 and an odd one into the next smaller number. Such counts would show that the argument principle failed numerically, and should be reported. (`check_disc_case.py` does it correctly with `nz != 0`.) *Fix:* store the raw count, and count a case with a raw count different from 0. Cases with raw counts different from 0 are rare: one in the 348 cases that I computed, see Section 5. **Status: open.**

**C5 (COSMETIC), README.md, "Reproduce the checks":** "The saved output of `X.py` is `X_out.txt`" does not hold for `cross_interface.py` (`cross_interface_A_out.txt`, `cross_interface_B_out.txt`, `cross_interface_B_resolution_out.txt`), and the commands for the random surfaces write `small.csv`, `medium.csv`, ... while the saved lists are called `check_random_surfaces_small.csv`, ... The new script `check_coupling.py` is not in the table yet. **Status: open.**

**C6 (COSMETIC), `map.md`, table 2, row 11.5.** The row listed A4(i), A4(ii), A3 and (2.9), but not A1 (first half), which enters there through N <= 3M and Lemma 6.3, as B8, "The boundary term", says. **Status: corrected at 07:03 UTC.**

## 7. What I did not check

- The proofs of the standard theorems listed in A.R and B.R, and the proofs in the opened papers (I read the statements only).
- The sources that B.R says were not opened (Savin; Li-Vogelius; Li-Nirenberg), and [Me], [CN].
- The code of the scripts that my brief does not name was read only once and quickly. I did not run `cross_interface.py B 8` and `B 16`, and of `check_disc_case.py` only 4 of the 96 surfaces.
- README.md on the first version of the test with bilinear elements (255 of 560 cases undecided, 36 percent), and the program `reviews/round1_B_scripts/` that "Checks" mentions: both are in directories that I was told not to read. Run times and memory in README.md.
- Random surfaces with seeds 280-419: the announced update of README.md and of the saved lists had not appeared at my last look (07:17 UTC). Of these 140 cases I computed 12 (Section 5). After the update the README table, the paragraph after it, and in `carryover.md` the numbers "420" and "2.29" after Lemma B.4 should be compared with the lists once more (`check_random_surfaces.py --report` prints all of them).
- Whether Sections 10-14 of [A] are correct beyond the places that A1-A7 touch.

## 8. Verdict per item

| Item | Verdict |
|---|---|
| A1, first half: with changes (B1a) | NOT REFUTED |
| A1, second half: true on a disc, fails otherwise, with changes in general (B1b, Lemma B.4, second proof of Lemma 11.3) | NOT REFUTED |
| A2: one change (B2) | NOT REFUTED |
| A3: true on a disc; fails in general (Proposition B.6); with changes for w (Lemma B.5) | NOT REFUTED |
| A3 for solutions with large R and kappa R^2 <= 1 (Proposition B.6') | NOT REFUTED |
| A4(i): verbatim | NOT REFUTED |
| A4(ii): with changes (Lemma B.7) | NOT REFUTED |
| A5: with changes (B5) | NOT REFUTED |
| A6: one change (B6) | NOT REFUTED |
| A7: verbatim (B7) | NOT REFUTED |
| No uniform constant is spoiled, and the order of the choices is unaffected (B8) | NOT REFUTED |
| The map is complete | version before 06:53 UTC: NOT REFUTED BUT INCOMPLETE (M1: places that use only a conclusion were missing; no repair and no argument was missing). Present version (07:11 UTC): NOT REFUTED |
| Overall: "section 11: repairs carry over with changes" | NOT REFUTED |

END OF REPORT
