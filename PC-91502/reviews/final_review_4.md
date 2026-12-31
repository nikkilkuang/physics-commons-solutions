# Final review 4: `reviews/solution_reviewed_v3.md` and `README.md`

**The reviewer is an AI agent (Claude) with a fresh context. This is not a review by a human expert.**

## Overall verdict: PASS WITH FIXES

I found no error and no gap in a numbered statement or in a proof of version 3. All statements of Section 0.2 are proved as stated, given [WY] and the certificate for Proposition 5.1. The fixes concern scope statements, one factual sentence about the numerical illustration, and the README.

**Versions.** The object of this review is v3 (md5 `11f24cfb…`). The author changed `README.md` and `solution/solution.md` while I worked and froze a new version, `reviews/solution_reviewed_v4.md` (06:53, md5 `3553097e…`). It already contains changes that match an interim version of this report. I give the status in v4 for every finding. README findings refer to the state of 07:00 (md5 `02dc4bd9…`).

## Findings, most serious first

| no. | subject | affects a stated result? | status in v4 / README |
|---|---|---|---|
| 1 | README states a stronger Theorem A than v3 | yes: README against v3 | consistent with v4 |
| 2 | open case missing: rescaled radii that leave every compact set | no (scope) | **open** |
| 3 | Section 10: residual "does not decrease with N" is false for larger N | no (illustration) | **open** |
| 4 | README, Proposition 6.1: hypothesis on the radii missing | README only | **open** |
| 5 | Section 9: open case for lambda = 1 incomplete | no (scope) | fixed |
| 6 | Section 10: "proportional", "as Theorem 4.1 predicts" | no (illustration) | fixed |
| 7 | small points (a)–(e) | no | (a)–(c) fixed, (d), (e) open |

### 1. The README claims a stronger Theorem A than version 3 proves
*Place.* README, Theorem A: "one with radius in K and two with radii in [1/S, S]"; also "at least one of which has a non-resonant radius" (introduction) and "all three radii are close to resonant values" (Limitations).
*Problem.* In v3, Theorem A(a) needs all three radii in the compact set K of non-resonant radii ("whose radius lies in K"), and near resonant radii nothing is proved.
*Effect.* The README claims more than v3 proves. The stronger statement is Theorem A(a) of v4. I checked its new proof (addendum) and found no error.
*Fix.* Deliver v4 with this README. If v3 is delivered, go back to "three domains with radii in K" and "near resonant radii nothing is proved".

### 2. An open case is missing: rescaled radii that do not stay in a compact set
*Place.* Subtitle ("For large contrast, three different inclusions that are close to balls with non-resonant radii do not share a far field"); 0.3, row 4, items (i)–(vi); Section 9, "Not settled", item "Uniformity"; README, Limitations.
*Problem.* delta and q_0 depend on the compact set of rescaled radii k√q·s. For fixed k and three inclusions of fixed size, k√q·s → ∞ as q → ∞, so they leave every compact set and the theorems say nothing about them. The same holds for k√q·s → 0. The results concern inclusions of the size of the wavelength *inside* them, which are small compared with the incident wavelength. [WY] say this explicitly ("small compared with the incident wavelength, while their rescaled diameters remain of order one"). Neither v3 nor v4 nor the README does. The gap is not only formal: resonant values become dense for large radii (d = 2, lambda = 0.5: 6, 18, 65, 155 of them in [T, T+3] for T = 5, 20, 80, 200; largest gap 1.12, 0.44, 0.17, 0.09).
*Effect.* No theorem. A reader can take "large contrast" to include inclusions of fixed size.
*Fix.* Add to 0.3, Section 9 and the README: "Near-spherical triples whose rescaled radii k√q·s do not stay in a fixed compact subset of (0,∞), for example three inclusions of fixed size with q → ∞, are not covered." In v4, the sentence after Theorem A ("the only near-spherical triples that remain open at large q are …") needs "with rescaled radii in [1/S,S]".

### 3. Section 10: the residual of the triple does decrease with N
*Place.* "So the residual is proportional to the forcing ϖ, does not decrease with N, and agrees with the linear theory"; similar in the remark at the end of 4.7.
*Problem.* The table has only N = 14 and 20. The same program gives for larger N (d = 3, eps = 1e-3):

| N | 14 | 20 | 26 | 32 | 40 |
|---|---|---|---|---|---|
| residual/ϖ, nonlinear | 38.5 | 38.2 | 37.0 | 35.7 | 34.3 |
| residual/ϖ, linear | 38.2 | 38.1 | 38.1 | 38.1 | 38.1 |
| sup\|h''\| of the innermost domain | 0.17 | 0.55 | 2.0 | 3.2 | 4.4 |

At eps = 1e-5 it is 37.4 for N = 32. These values are upper bounds for the minimum, so the decrease is real; a finer angular grid gives the same values, so it is not aliasing. The minimizer uses large high-order coefficients of the innermost domain, so it leaves the C^{2,alpha}-small perturbations of Theorem 4.1. Report 2, finding 3(a), described the same effect for the pair. For d = 2 the decrease is small (eps = 1e-3: 5.16 for N = 14, 5.03 for N = 40).
*Effect.* None on Theorem 4.1.
*Fix.* "For N = 14, 20 and small eps the residual agrees with the linear value, which hardly depends on N. For larger N it decreases slowly, because the least-squares solution then uses high-order shape coefficients of the innermost domain that are not small in C^2. For the Wu–Yang pair it decreases by factors of 10 to 100 from one N to the next."

### 4. README, Proposition 6.1: the hypothesis on the radii is missing
*Place.* "If (q, λ) stays in a compact set without (1, 1), near-spherical domains with a common far field are close to one and the same ball".
*Problem.* Proposition 6.1(b) also needs radii k√q·s in [1/S, S]. Without this the sentence is not proved.
*Fix.* "If (q, λ) stays in a compact set without (1, 1) and the rescaled radii stay in a compact subset of (0, ∞), …".

### 5. Section 9: the open case for lambda = 1 is incomplete (fixed in v4 and the README)
*Place.* "For λ=1 we do not exclude three domains none of which is near-spherical."
*Problem.* Table 0.3(ii) also lists the case "or if one of the other two is not in K(S,eta_0)". Section 9 and the README omitted it.

### 6. Section 10: "proportional" and "as Theorem 4.1 predicts" (fixed in v4)
*Problem.* For d = 2 the residual is proportional to eps/(|ℓ|−A), ℓ = log(eps/2)+gamma, not to ϖ = eps/|log eps|. The two differ by a factor 1+O(1/|log eps|): 3.41, 3.20, 3.07 in the table, but 2.559, 2.559, 2.559 in the exact scale. Theorem 4.1 states non-existence; it does not predict a residual. v4 says both correctly.

### 7. Small points
* (a) Table 0.4: Theorem B also uses Lemma 3.4 (in Lemma 7.4 and Section 7.3). *Fixed in v4.*
* (b) README, Method 2: "an algebraic equation"; for d = 2 it contains a logarithm. *Fixed.*
* (c) Section 5.3: floating point numbers are also used as ball radii and box corners. Harmless, because the claims about the balls are then verified. *Fixed in v4.*
* (d) "Novelty": Theorem C and Proposition 6.1 appear neither under "New here" nor under what is taken from [WY]. *Open.*
* (e) Optional (also in report 3): det M_2 = 0 at every matched triple, because U_2 depends only on (A,C). So n_0 ≥ 3 in Proposition 8.1. *Open.*

## Part C: do the earlier findings persist in version 3?

**Not or only partly resolved:**

| finding | status in v3 |
|---|---|
| Report 1, no. 1 (lists of open cases) | Partly. Table 0.3 now lists every case that report 1 asked for. Section 9 did not for lambda = 1 (finding 5; fixed in v4). |
| Report 2, no. 3 (illustration) | Mostly. The table now shows the triple with small eps, the linear values and N. The new sentence on N repeats the problem in another form (finding 3). |
| Report 2, no. 11(c), (d) (program accepts M > 16; old comments) | Only a warning in Section 10; the program was not changed so that its md5 agrees with the stored run. Acceptable. |
| Report 3, no. 1 ("bounded q") | Mostly. Sections 6.1 and 9 are correct. The README lacks the hypothesis on the radii (finding 4), and radii → 0, ∞ are missing in the lists (finding 2). |

**Resolved:** report 1, nos. 2–8 and 9(a)–(e); report 2, nos. 1, 2, 4–10, 11(a), (b), 12; report 3, nos. 2–8. In particular: "non-resonant" and "up to finitely many numbers" in Theorem D; the derivation of (1.3) for all harmonics and its use in 3.3; the redundant hypothesis of Theorem A(c); uniformity in k; the exact form of (4.4); the general shapes and the warning about the closed range; the three steps in "Large q"; `code/cert_existence.py`.

## Addendum: the part that is new in version 4 (needed for finding 1)

v4 calls a radius non-resonant if b_1(s) ≠ 0 and mu_n(s) ≠ 0 for all n. It rewrites Section 3.3 so that Lemma 3.3 also holds at resonant radii that are compatible with (A,C), extends Lemma 3.4 to them, and proves Theorem A(a) in Section 7.2 with only one non-resonant radius. I checked the changed parts line by line and **found no error**. The points that carry the proof:

* At a compatible s with b_1(s) ≠ 0: Y_0 ≠ 0, b_0 mu_0 ≠ 0, b_1 mu_1 ≠ 0, and F ≠ 0 for lambda = 1. In 7.2, b_1(s) ≠ 0 follows from A(r) ≠ 0 (d = 3) or from rho E_0' = 1 (d = 2).
* (RN): the first statement by interpolation, the second by duality with the surface densities. Tested for d = 2 at a radius with J_3(s) = 0: both distances are proportional to the size of the perturbation.
* (3.4), (3.6) and both choices of the test function. (3.4) agrees with direct quadrature for non-zonal data at 9 radii with mu_N(s) = 0 or b_N(s) = 0 (relative deviation at most 6e-13).
* Lemma 3.4: (3.7), the limit d(2N²−d)/N², the zeros of b_{N+1}, and the case b_N'(s) = 0. The smallest singular value of (B_0,B_1) stays positive at 7 resonant radii (axisymmetric class, up to 700 orders), and it is 2e-9 at the known non-regular point (m = 2).
* Lemma 5.3 covers matched triples with resonant radii, because "compatible" is defined through c_0, c_1.

I read the rest of v4 only through the comparison with v3.

## What I checked and how

Scripts and outputs are in `reviews/scratch_final4/`. Numerical tests are floating point unless "Arb" is stated.

**Part A.** By hand: Theorems A(a), A(b), A(c), B(a), B(b), C, D, 4.1, Propositions 6.1, 8.1 and all lemmas, against Section 0.2 (hypotheses, quantifiers, dependence of delta, q_0, tau_0, eps_0). Tables 0.3 and 0.4, Section 9 and the README against the proofs. The facts used from [WY] against the TeX source.

**Part B.**
1. *7.2, A(c):* complete. For s = s_2 = s_3 the Dirichlet condition gives b_n(s) ≠ 0 for all n, mu_n = s b_{n−1}/b_n for n ≥ 1, and mu_0 ≠ 0 from b_1 ≠ 0 (d = 2) or compatibility (d = 3). Lemma 3.3 applies with alpha'.
2. *Theorem B(b):* quantifiers and proof correct.
3. *B_i = −(mu_n/s)∫e_nY:* by hand, and against a finite-difference solution for non-zonal displacements (`s1_Bi.py`, errors 1e-6 and 7e-6 for values of about 10).
4. *(4.4):* correct and uniform in k; used correctly in 4.6 (`s5_44_largeq.py`).
5. *"Large q" and "Combination with Theorem A(a)":* correct.
6. *Section 8.2:* Cramer formulas, determinant, prescribed Lambda_m and rank counts per azimuthal index (`s2_thmD.py`). One condition for every pair (l,m) is confirmed.
7. *5.1/5.3:* the sentences on H = 0 and on the omitted factor (1−lambda)^{1/2} are correct.
8. *`cert_existence.py`:* rigorous, and it proves what the text says. My own Krawczyk test in Arb with other unknowns gives the same two triples (`s3_krawczyk.py`).
9. *Illustration:* all rows of the table and the values for the Wu–Yang pair are reproduced. Random starting shapes (25 in total: 5 parameter sets with N = 14 or 20, 4 to 6 starts each) lead to one and the same minimum per set. Interpretation: findings 3 and 6.

**Certificate.** Program read line by line, no error found. Stored output summarized again (560 of 560 for each d, all numbers of the table). Own rerun with 7 branches: 35 of 35 index triples for d = 2, 6 sample triples for d = 3. Compared one by one with the stored run: lambda and C agree to about 1e-5 (relative), the certified gaps of U_n to 2 %, those of D_2 and g/r_1 exactly (`s11_compare_cert.py`).

**Other programs.** check_T1, T3, H, H_example, lemma52, lemma53, lemma53_all, response, ball_coefficients, resonant_forms: output identical to the stored files. check_T1_shape: consistent with a new seed.

## What I did not check

* The full certificate run (1.9 CPU hours) and the correctness of Arb.
* Proofs inside [WY], beyond the facts quoted in the text.
* Lemmas 4.2 and 4.3 numerically (by hand only).
* Novelty and references (no internet access).
* `find_triples.py` and `run_match.py` were not rerun.
* `final_review_5.md`, which appeared during this review, was not read.

I changed no existing file and wrote only this report and `reviews/scratch_final4/`.
