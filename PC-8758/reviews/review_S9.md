> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Third review (S9): methods, d = 5 result with L = 64, tests for slow corrections

**Verdict: PASS WITH CORRECTIONS. One finding is blocking: error (c) must not stay in the statement as it is.**

- The main sentence holds: alpha(5) <= 1/5 is consistent with the data, and the published excess is not confirmed.
- The published value 0.232(7) is not excluded if all models share a slow isotropic correction. The statement must say this.
- Error (c), its limit 0.212 and the "3.2 combined standard errors" are not supported. They follow from an assumption about a part that the data cannot see.
- Several sentences in sections 4, 7, 9, 11 and 13 say more than the tables. They are listed below.
- No new simulations are needed for the corrections.

Reviewed: `reviews/s9_snapshot/solution.md` (version 13:03 UTC). Numbers in brackets are errors of the last digits. "Own code" means fits that I wrote myself. They use the reduced data of the snapshot.

## Findings

### 1. BLOCKING. Error (c) is an assumption, not a measurement (statement, figure, sections 5, 7e, 9a)

The code does what section 5 says. The amplitude of the slow term is b_m = b_0 + g_m. Both parts get the same width s.

The comparison of models measures only the differences g_m. They are small (s about 0.03). The common part b_0 drops out of every comparison. The text says so. Still, the fit gives b_0 the same small width. This makes the error small.

Same code (`hier.py` terms), same data, only the width of b_0 changed:

| width of b_0 | k^1 term: alpha(5) | 95 % limit | published value higher by | -2 ln(evidence) | k^0.5 term: alpha(5) | 95 % limit |
|---|---|---|---|---|---|---|
| 0 | 0.2010(54) | 0.210 | 3.5 errors | 0 | 0.2007(55) | 0.210 |
| s (the document) | 0.2013(65) | 0.212 | 3.2 | +0.1 | 0.2010(72) | 0.213 |
| 2 s | 0.2018(77) | 0.214 | 2.9 | +0.3 | 0.2018(99) | 0.218 |
| 10 s | 0.2027(95) | 0.218 | 2.5 | +1.3 | 0.2055(170) | 0.2335 |
| 0.3 | 0.2043(128) | 0.225 | 1.9 | +1.9 | 0.2092(222) | 0.246 |
| 1.0 | 0.2049(136) | 0.227 | 1.8 | +4.2 | 0.2137(273) | 0.259 |

What this shows:

- **The data do not choose the width of b_0.** With a wide prior the 14 models give b_0 = +0.04(13) for k^1 and +0.11(23) for k^0.5. The "necessary size" of section 7d (0.15 to 0.27) is allowed.
- **The "24 units of -2 ln L" in 9a concern the individual parts only.** A common part of width 0.3 is worse by 1.9 units. So the sentence "the free slow term of error (b) is larger than anything the models show" is wrong for the common part.
- **The failing case of the synthetic test is the one that the real data allow.** The table in 9a has the row "s = 0.05, b_0 = 0.15 in all models": 75 % within 2 errors. The k^1 fit of the real data (`isoamp.py`) gives amplitudes that are all positive, with mean 0.150 and standard deviation 0.048, and alpha = 0.2191(62). Its chi^2 is 615. The k^2 fit has 619 with the same number of parameters. The text does not connect the two tables.
- **I repeated the test with this k^1 fit as the truth** (alpha = 0.2198, 14 models, 119 data sets). Error (c) returns 0.205 on average and quotes 0.0074. The true value is above the "95 % limit" in about 70 % of the sets. With a common part of width 0.3 the fit returns 0.212 and quotes 0.0127. The true value is then above the limit in 12 %.
- **The assumption fails for the one correction that is well measured.** For the cubic amplitude the common part is 0.69 and the spread 0.03 in the ten ordinary models (0.76 and 0.13 in all 14).
- **The dependence on the assumption was known.** The log (11:00 UTC) has 0.2013(54), 0.2039(86) and 0.2064(108) for a common part of 0, 1 and 2 times the spread (ten models, L <= 48). It also names the cubic term at d = 2 as an example of an amplitude that is nearly equal in all models. The document reports neither.

**Change.** Take (c) out of the statement, the figure and 7e. The alternative is a common part of width 0.3: 0.204(13) with the project's code, 0.199(13) with mine (d_n scaled as in finding 3). This is practically error (b), and the text should say so. Show the table above. Delete the sentence about "anything the models show". Say that the 14 models limit only differences between models. `status.json` and `README.md` repeat the value 0.201 +- 0.0065 and need the same change.

### 2. MUST FIX. The conditions of (a) and (b) are incomplete (statement, 7e)

The second reviewer asked for these conditions (`review_M2b.md`, "The statement" and minor point 6). They are missing again.

- **(a) also needs a prior of width 0.1 on the k^(2 - 2 alpha) amplitude.** With a free amplitude the table in 7d gives 0.2037(104). Then the limit is 0.221, and the published value is 2.3 errors higher, not 3.6.
- **(b) "free amplitude (prior width 0.3)" contradicts itself.** With a free amplitude I get 0.2077(168), limit 0.235, 1.3 errors. With k^0.5 in place of k and width 0.3: 0.2079(205), limit 0.242, 1.1 errors.
- **The window matters for (b).** The text shows k <= 0.6 only for (a). For (b) I get 0.2147(164), limit 0.242, 1.0 errors. With a free k^(2 - 2 alpha) amplitude: 0.2240(167), 0.4 errors.
- **At k <= 0.6 the narrow prior of k^4 matters, too.** The protocol gives 0.1980(51), 0.2034(68) and 0.2095(85) for widths 0.05, 0.15 and 0.5. At k <= 0.8 it changes nothing (0.2010 to 0.2014).
- **The statement does not mention the forms with one isotropic power slower than k^2.** They give 0.210 to 0.230. Section 7d says that the likelihood does not reject them.
- **"L = 16 to 64" holds for m = 0 only,** with half of the planned runs (259 L^z). m = 1 ends at L = 48.
- **"An assumption supported by several tests (sections 4 and 9)" is too strong.** The tests remove temperature as a source and limit differences between models. None of them limits a common slow term at the size that matters (findings 1, 4 to 7).

**Change.** Use the wording at the end of this report. Add rows to 7e: k^(2 - 2 alpha) amplitude free; (b) with k <= 0.6; (b) with k^0.5.

### 3. MUST FIX. The fit of 14 models has a bad chi^2, and the text does not say so (9a, 4c)

- chi^2 is 619/469 for the k^2 line (p = 4e-6) and about 610/469 for the fit of error (c). The ten ordinary models alone are fine: 434/409 (p = 0.19).
- The cause is the term d_n. It is taken equal in all models. To first order, as in 4c, it must be proportional to the coupling of the model. The cubic amplitude runs from 0.62 to 1.03.
- With d_n scaled by the cubic amplitude my own fit improves from chi^2 = 576 to 475 for 469 degrees of freedom. alpha changes only from 0.2024(36) to 0.2017(36).
- The two models of the main fit have nearly equal cubic amplitudes. Their result does not change: 0.2031(44) and 0.2030(44).

**Change.** Scale d_n with the coupling, correct the formula in 4c, and quote chi^2 with every joint fit. Or use the ten ordinary models only.

### 4. MUST FIX. d = 5: the text quotes the most favourable pair, and "needs a slow term" is conditional (9b)

Pure pairs:

- The text quotes only 3/0, 0.00(9). For k <= 0.8 this is the smallest of the four values.
- The best measured pair is m = 1 / m = 0. These are the two models of the main fit. Its k^0.4 term is -0.142(61), -0.092(51) and -0.066(33) for k <= 0.6, 0.8 and 1.0. These are 2.3, 1.8 and 2.0 errors. My own fits give 2.8, 2.6 and 2.8 errors.
- For k <= 0.8 the pair 2/0 has +0.155(93) and the pair 3/1 +0.090(89).
- The first reviewer asked for the ratio of the main pair to be reported (`review_M2.md`, finding 4).

Evaporation:

- The exponent is not known. For k <= 0.8 all exponents from 0.4 to 1.6 fit almost equally well (chi^2 = 36.2 to 39.6 for m = 0). An exponent of 1.6 is the normal correction of the protocol with a changed amplitude.
- The result depends on the prior of width 0.05 for k^4. With a free k^4 amplitude and k <= 0.7, fits without a slow term are good: chi^2 = 29/28 (m = 0) and 30/28 (m = 1). The slow term is then -0.30(15) and -0.16(18). For k <= 0.8 it is -0.41(10) and -0.39(11).

**Change.** Quote all four pairs. Write that the response needs one more isotropic term besides k^2 and a small k^4 term, with an exponent between 0.4 and 1.6, and that this is seen clearly only for windows up to k = 0.8 or more. Say what the control shows: a difference of 0.3 to 0.4 between models would be seen; a difference of 0.1 would not be clear.

### 5. MUST FIX. d = 2: the result depends on window and prior, one data set is left out, the explanation does not follow (9b)

Amplitude of the extra k^0.77 term in the response to p- = 1/32. The fits are those of `resptab.py`; my script gives the same numbers for the prior 0.05. "Free" means a prior of width 5 for k^4:

| model, k^4 term | k <= 0.2 | k <= 0.3 | k <= 0.4 | k <= 0.5 | k <= 0.6 |
|---|---|---|---|---|---|
| m = 0, prior 0.05 | -0.126(37) | -0.050(16) | **-0.005(10)** | +0.008(9) | +0.006(8) |
| m = 0, free | -0.175(58) | -0.155(40) | -0.090(22) | -0.066(14) | -0.023(10) |
| m = 1, prior 0.05 | -0.164(40) | -0.114(17) | **-0.053(11)** | -0.027(9) | -0.030(9) |
| m = 1, free | -0.194(59) | -0.147(42) | -0.151(23) | -0.098(14) | -0.066(10) |

- The text quotes only the two bold values.
- For k <= 0.4 and a free k^4 term, chi^2 falls from 195 to 178 (m = 0) and from 207 to 164 (m = 1) with the extra term. The pure pair 1/0 does not need it: -0.019(18). So a term with the same sign as at d = 5 is present at d = 2 as well. It is smaller. The exponents 0.77 and 1.23 fit almost equally well.
- A further d = 2 data set is not mentioned: m = 0 with p- = 1/16 (L = 32, 64, 128). With the fit of the text it gives the opposite sign, +0.139(20) for k <= 0.4, with chi^2 = 57/41. With a free k^4 term it gives -0.03(5). The log has the first result (12:28 UTC).
- Linearity in p- is not tested. The runs for it were removed from the queue (log, 11:50 UTC).
- "So the slow term is a property of high dimensions" does not follow. The roughening transition as the reason does not follow either; the text itself says that it has no calculation. The log has an estimate of the temperature effect on the hierarchical lattice (12:28 UTC): it grows with d by a factor of only 3 to 5. This belongs in the text.

**Change.** Show both widths of the k^4 prior and several windows. Report p- = 1/16. Delete the two sentences on high dimensions and on the roughening transition. Say that the response at d = 2 is not understood.

### 6. MUST FIX. Relaxation times: the sentence on d = 2 is not true, and the test is weaker than it looks (9d)

- **"At d = 2 the same analysis ... gives 1.999(2) ... and 1.998(2)" describes a different fit.** With the terms named in the text (k^2, k^4, cubic, d_n) the project's code gives at d = 2: 2.0154(11) with chi^2 = 252/48 for C = 0.5, and 2.0137(12) with 190/48 for C = 0.3. These are more than 10 errors from 2. The quoted values need an additional k^(2 - 2 alpha) term. Their chi^2 is 149/48 and 115/48.
- **C = 0.7 fails at d = 2 in both versions** (chi^2 = 4799/48 and 4691/48). The log says so (12:13 UTC), the text does not.
- **The last two columns of the d = 5 table are all negative** (-0.03 to -0.14). At d = 2 the same term is -0.23(1) and -0.19(1) for C = 0.5 in my fits. "Zero within 0.5 to 2.2 standard errors" hides this.
- **The blind spot is described correctly, but it is larger than the text suggests.** Let a slow coupling change P_n by a factor A(L) that is the same for all n. By tilt invariance tau_n changes by A^(-1/2), and tau_n P_n^(1/2) does not change at all. This is the leading effect of a coupling with a small exponent. The log expects a bound of only about 0.2 on a k^1 term. The calibration runs with evaporation were dropped for this reason (log, line 285).

**Change.** Use the same terms at both d. With the k^(2 - 2 alpha) term d = 5 gives 2.027(14), 2.018(14) and 2.010(15). Quote chi^2 and the failure at C = 0.7. Give the expected power of the test. `status.json` repeats "1.999(2) at d=2".

### 7. MUST FIX. The hierarchical lattice is a hint, not support for a limit (4e, 4f, 10)

The numbers in 4f are right (see question 2 below). The use is too strong.

- The hierarchical lattice has no transverse space. It has only two perturbations: the distribution of the energies and the temperature. Gradient terms, anisotropy and correlated disorder cannot occur in it. So it cannot say that no other slow correction exists on Z^d.
- z = 2 - alpha is put in by hand.
- "The only correction slower than L^(-1.3) in this range of alpha" holds for alpha = 0.20 to 0.25, not for the whole table.
- At d = 2 the estimate can be compared with data, and the agreement is not good. The hierarchical value is 1.14, the assumed value 1.23. The table in section 10 prefers 1.5 to 1.8. For prior width 0.3 chi^2 is 1781 for k^1.2 and 1766 for k^1.6. After scaling with chi^2/ndf = 2.7 this is about 2.4 standard errors. The text says only that k^1 is worse.
- 4e: "it would act on P_n" should be "it could act on P_n". For the single-step model at d = 1 the effect is exactly zero. For d > 1 the identification of evaporation with temperature is an analogy. No derivation is given.

**Change.** Replace the last sentence of 4f by: "In this approximation the leading correction from the shape of the disorder has omega = 1.3 to 1.4. The lattice does not contain other perturbations, so this is a hint and not a limit." Add the d = 2 comparison to section 10.

### 8. MUST FIX. Two statements on arXiv:1210.2512 (4d, 11a)

- "which is not included in the quoted error 0.0008" is not in the paper. The caption of its Table II calls the errors statistical. The paper does not say whether they were enlarged. The number 2.05 may be chi^2/ndf or its square root.
- 11a: the fit with a short-scale part gives C = -0.007(22) for L = 8 to 64. So it is not shown that the missing constant causes the value 0.2537. Shown are the bad chi^2 (35/13) and the fall from 0.2537 to 0.2508 and 0.2473 when L = 8 and 12 are left out.

**Change.** Correct both. Quote also the second set of values in the text of the paper: chi = 0.2532(5), omega = 1.14(5).

### 9. MUST FIX. Sentences that say more than the tables (7d, 9a, 9c, 13)

- **7d, last bullet.** "No sign of a term as slow as k^1 with the necessary size (0.15 to 0.27) is found in the direct tests of section 9." The tests cannot see a common term of this size. In the k^1 fit of 9a all 14 amplitudes are positive with mean 0.15.
- **9a.** The text comments only on the k^2 line. The other two lines give 0.2091(45) and 0.2191(62) with a slightly smaller chi^2. The 14 models do not choose between the forms.
- **9c.** "The slow term is zero within its error of 0.12 to 0.16 in all cases" holds for k <= 0.8 and a k^4 prior of 0.05. For k <= 0.6 two of the four values are +0.47(25) and +0.58(37). With a k^4 prior of 0.5 and k <= 0.8 the four values are -0.06(26), +0.51(30), +0.58(33) and +0.62(37). The errors are as large as the size that matters.
- **13.** "The absence of a slower isotropic correction at d = 5 within the limits given in section 9."

**Change.** Say in all four places that the tests limit the differences between models at a level of about 0.1 to 0.2 and do not limit a common term. Remove the sentence in 13 from the list "supported by simulations".

### Minor findings

10. **Section 5, change 5.** The shorter blocks are justified (question 6). But the change was made after L = 64 had been seen, and it moved alpha towards 1/5. Quote both values also in section 7. Repeat the comparison when the L = 64 runs are complete.
11. **Section 7a.** In the L = 64 runs the last time block is low: w^2 by 4.8(1.4) %. I see no drift before it. It is probably a fluctuation. Check it with the second half of the runs.
12. **7b.** The axis modes are still at 0.14 to 0.17, and (1,1,1,1,0) of m = 1 stays at 0.220(4). The protocol fit expects about this (0.17 to 0.18 and 0.217). Give these expected values. Without them "all values move towards about 0.2" is not visible in the table.
13. **7d, 9a: dREML and -2lnREML.** The restricted likelihoods of forms with different free powers depend on the unit of k. With (k/0.5)^q in place of k^q the difference between k^1 and k^2 for 14 models changes from -2 to -21 in my fits. The ordinary likelihood gives -4. Compare chi^2 + ln|V| instead. The value +7.7 for "k^w free" is not evidence against a free amplitude. The conclusion "the likelihood does not reject such forms" stays.
14. **`headline.py`.** The point s = 0 gets twice its trapezoid weight. With the correct weight error (c) is 0.0068 instead of 0.0065. The width of the k^(2 - 2 alpha) term is learned in the same way as the slow term there, not fixed at 0.1. The text does not say this. The JSON file should store chi^2.
15. **4f.** For K = 25 the solver also returns spurious complex eigenvalues with a larger modulus (0.71). Say how the right one was selected.
16. **11b.** The value 0.205(2) does not reproduce the published 0.22(1). The d-mer model uses random sequential updates with p = 1, so it is a different model. Say that the reason for 0.22 is not found.
17. **Section 1.** "Sizes up to ... L = 64 at d = 5" needs the addition from 7a: this size is mentioned for the growth regime.
18. **Section 12.** `status.json` lists an open issue that the document does not mention: independent simulator against the bit-sliced code at d = 5, L = 12, m = 0, chi^2 = 37.5 for 22 correlated values.
19. **Section 14.** "Recomputes every table and number of this document" is not true. `tables/spec.txt` has no command for 4a, 4f, the synthetic table in 9a, the d = 2 numbers in 9b, the d = 5 table in 9d, and section 12.

## Answers to the questions of the brief

1. **Section 4e: yes.** I compared a separate simulation with a separately computed recursion: d = 1, 2, 3 and 5, m = 0 to 3, p = 1/4, 1/2, 7/8, 33 cases, 228 842 events, no deviation. The document's check covers d = 1 to 4, so d = 5 is new. Temperature zero follows exactly for every p and every m. It also holds for the models of 9c. There the added waiting time depends on the time modulo q, so the weights are not independent of the path. Too strong: finding 7, last point.
2. **Section 4f: the calculation is right.** With my own method (relative accuracy kept in the tail, forward iteration of a perturbation) I get omega = 0.960, 1.139, 1.246, 1.338 and 1.414 for K = 1.7, 2.95, 5, 10 and 25. All rows agree. The T^2 law is confirmed by my own Monte Carlo for K = 8 (local exponents 1.97, 1.94, 1.86). The use is not fair as written: finding 7.
3. **Error (c): the code does what section 5 says. The learned width is not a fair error.** It hides the common part of the slow term (finding 1) and a bad chi^2 (finding 3).
4. **9b, 9c: the tables do not support the sentences as written** (findings 4, 5, 9). Other explanations of the response to evaporation are a changed amplitude of the normal k^1.6 term or a larger k^4 term. For the main result this matters in one way. The control shows that a large difference between models would be seen. It does not show that the pure models have no common slow term.
5. **9d: the test is valid in principle.** My own fits confirm the d = 5 table: 2.029(12), 2.022(13), 2.014(14). The blind spot is described correctly but too weakly (finding 6).
6. **Section 7: mostly fair.** The protocol table and the table of 14 models come out exactly when I run the scripts on the snapshot. My own code gives 0.2031(44) for the protocol, chi^2 = 288/253. chi^2 = 287/253 (p = 0.07) is acceptable. The change of the block length is justified: errors from about 16 blocks are noisy, and I estimate that this alone raises chi^2 by about 25. With the new blocks it is 8. With the L = 64 blocks as they are my refit gives 0.2011(47). With blocks merged by 2, 3 and 4 it gives 0.2013(47), 0.2039(46) and 0.2022(47). Without L = 64 it gives 0.1997(54). The conclusion does not depend on the choice. 9a and 7d need the additions of finding 9.
7. **Section 11: cond-mat/0105158 is quoted fairly. 0907.3297 is quoted fairly, with the addition of point 16.** My own version of the analysis gives 0.205(2) as in the text. For 1210.2512 see finding 8.
8. **The statement: not every sentence is supported.** The arithmetic is right. Supported are the first sentence (with the addition "not excluded") and "this does not prove the bound". Not supported or incomplete are the sizes, the conditions of (a) and (b), everything on (c), and "supported by several tests".

## Statement that I would accept

> **d = 5: alpha(5) <= 1/5 is consistent with the data, and the published excess is not confirmed. The excess is not excluded if all models share a slow isotropic correction.** Two growth models were used: m = 1 with L = 16 to 48, and m = 0 with L = 16 to 64 (at L = 64 half of the planned runs).
>
> (a) 0.2014 +- 0.0047, if the isotropic corrections are k^2 and a term k^(2 - 2 alpha) whose amplitude has a Gaussian prior of width 0.1. If this amplitude is free: 0.204 +- 0.010.
>
> (b) 0.206 +- 0.014, if a term proportional to k with a Gaussian prior of width 0.3 per model is added. With k^0.5 in place of k: 0.208 +- 0.021.
>
> The upper limits at 95 % confidence are 0.209 for (a), 0.221 for (a) with a free amplitude, 0.228 for (b) and 0.242 for (b) with k^0.5. The published value 0.232(7) lies 3.6, 2.3, 1.7 and 1.1 combined standard errors higher.
>
> Fits with a single isotropic power slower than k^2 give 0.21 to 0.23. The likelihood does not reject them. They are not used because a k^2 form factor must be present.
>
> A comparison of 14 models limits how much a slow term can differ between models. It does not limit a term that is common to all models.
>
> This does not prove the bound. The exponent of the leading isotropic correction is an assumption. The growth rules exclude temperature as a source of a slower correction (section 4e). Other sources are not excluded.

If a column (c) is kept: 0.204 +- 0.013, limit 0.225, 1.9 errors, "differences between the models learned from 14 models, common part with a Gaussian prior of width 0.3".

## What I did not check

- The simulators, the raw data, the block reduction and the aliasing correction. The first reviewer checked them.
- The tilt measurements of 4a, the velocity fits of 9e, the polymer fits of 11c, and the rows of section 12 including the prediction test. I only read them.
- The d = 2 protocol and forms tables in section 10. I read them but did not run them again. At d = 2 I repeated the evaporation and relaxation-time fits.
- d = 3, 4 and 6, and sections 6 and 8.
- The skewness test, which was written to the log after the snapshot.
- The papers of Kim and of Fisher and Huse, and arXiv:2611.26166. I read the three papers named in the brief and looked up single statements in arXiv:1603.08457 and cond-mat/0606132.
- An error in the reduced data would not show up in my fits, because they use the same files.

## How I worked

- All scripts and outputs are in `<run>/reviews/s9_work/`. I changed and deleted nothing outside this folder, apart from writing this report. I did not touch the queue and used no network.
- No run was longer than 2 minutes. One run was stopped by its time limit of 115 s and repeated in a faster version.
- **One slip:** the limit of two processes was exceeded four times for a short time. Three single-threaded processes ran together for at most about 50 s, 25 s, 1 s and less than 1 s (13:10, 13:19, 13:33 and 13:37 UTC).
- Main scripts: `hiercommon.py`, `common_b0.py`, `synth_c.py` (finding 1); `main_var.py` (2); `my14.py`, `my14q.py`, `my14h.py` (1, 3); `ratiofit.py`, `evap_wide.py`, `evap_wide2.py`, `resptab_k4.py` (4, 5, 9); `dyn_snap.py`, `tau_own.py` (6); `mk_log.py`, `mc_temp.py`, `maxplus_own.py` (7, questions 1 and 2); `blocks.py`, `stat64.py` (10, 11); `effexp.py` (12); `remlunit.py` (13); `last_checks.py` (3, 14); `dmer_own.py` (16).
