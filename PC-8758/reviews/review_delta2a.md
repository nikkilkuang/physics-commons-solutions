> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Last short check, part 1: d = 4 with L = 192, and the changed text

Start 02:43:30 UTC, end 03:04 UTC, 1 January 2027. Fresh context, own fit program (marginal covariance, no import of gls.py). All line numbers refer to the frozen copy `<run>/reviews/delta2_frozen`.
"dev" = (alpha - 1/4)/error, "pub" = (0.2537 - alpha)/combined error.

## Verdict: PASS WITH CORRECTIONS

All values of alpha(4) are right; my program gives the same numbers in every row I recomputed. The claim ("alpha(d) <= 1/d is consistent with the data at d = 4 and 5, and so are the published values, in fits with a k^2 term") stays right. No new run is needed. Five places in the text are wrong or incomplete (1 to 5). The first one is the same kind of mistake that the second check found: the text again names one single variation beyond 2 errors, and there are more.

## A. Must be changed

**1. solution.md line 44: "With the modes of the main fits one kind of variation outside these tables goes beyond it" is false.** With a k^2 term and the modes of the main fits, these also lie more than 2 errors above 1/d:

| variation at d = 4 | alpha(4) | dev | source |
|---|---|---|---|
| slow exponent 0.2, slow amplitude from skewness and powers, full likelihood | 0.2797(105) | +2.8 | appendix.md line 1473, last column |
| slow exponent 0.35, the same | 0.2633(63) | +2.1 | appendix.md line 1474, last column |
| form (a) with the slow amplitude fixed at b = 0.1 | 0.2542(16) | +2.6 | solution.md line 253, own fit 0.2542(16) |
| form (b2) with k^0.35 in place of k^0.5 and w tied to alpha in the likelihood | 0.2664(81) | +2.0 | own fit |

The case of the slow exponent 0.2 was named in review_delta.md (finding 1, line 24, and answer 9, case iii, line 89) and was not worked in. Solution.md line 326 quotes only the other likelihood column for these two rows (0.2715(118) and 0.2597(66), +1.8 and +1.5). For b = 0.1 the text says "the published value" at d = 4 (line 253) but gives the distance from 1/d only at d = 5 (2.9, lines 50 and 253).
In the same line the sentence before is also wrong: "alpha - 1/d stays below 2 standard errors for all windows and forms in the tables of sections 5 and 6". The table of section 5 (line 317) contains 2.3.

Suggested text for line 44: "With it, and with the modes of the main fits, alpha - 1/d stays below 2 standard errors in all rows of the tables of sections 5 and 6 (with all modes up to 2.3, see above). Outside these tables several variations at d = 4 go beyond 2 errors, none beyond 3: a prior of -0.2 +- 0.1 for the amplitude of the k^(2 - 2 alpha) term in both models (2.4); a slow term with a smaller exponent, whose amplitude is taken from the skewness and the powers in the full likelihood (2.8 for k^0.2, 2.1 for k^0.35; 1.8 and 1.5 in the simpler calculation); k^0.35 in form (b2) with w tied to alpha (2.0); and form (a) with the slow amplitude fixed at b = 0.1, which the measurements at d = 3 and 4 allow (2.6; at d = 5 2.9)."
Also: line 321 ("Two further variations"), line 326 (add 0.2797 +- 0.0105 and 0.2633 +- 0.0063), line 455 (end), line 253 (add "2.6 errors above 1/4"), README.md lines 31, 36 and 41.
Line 13 and README.md line 14 should then read "At d = 4 it is close to the limit, and some variations go beyond it (up to 2.8 errors)" and not only "close to the limit in some variations".

**2. "1.7 to 2.6 at d = 4, depending on the modes and the window" is too narrow.** Places: solution.md lines 49, 252, 325, 455; status.json line 5; the lower end also in solution.md line 15 and README.md line 16 ("1.7 to 4.5"). The range was taken from the windows k <= 0.5, 0.6 and 0.8 only (modesel2.py, derived.py). The authors' own table in appendix 6i (from line 560) gives, for form (a) with free k^(2 - 2 alpha) amplitude, 0.3 for k <= 0.4, 2.8 for k <= 0.7 and 4.1 for k <= 1. My fits: 0.29, 1.66 (0.5), 2.57 (0.6), 2.75 (0.7), 2.59 (0.8), 4.14 (1.0, bad chi^2). The window k <= 0.4 was named in review_delta.md (finding 3).
Suggested text: "only 1.7 to 2.8 at d = 4 for windows from k <= 0.5 to k <= 0.8 and both selections of modes (main fit: 2.6); for k <= 0.4 the error is too large to say anything (0.3)". In line 15 and README line 16 add "for windows k <= 0.5 to 0.8". At d = 5 the number 2.5 is stable: own fits 2.4, 2.5, 2.5, 3.0 for k <= 0.5, 0.65, 0.8, 1.0.

**3. "All 432 modes in the window, the selection fixed in advance" is no longer that selection.** Places: solution.md lines 43, 317, 318, README.md line 35, appendix.md lines 324, 327, 334, 335. With L = 192 the rule "in the window at two sizes or more" gives 448 modes: 16 modes with |n|^2 = 150 to 160 (m = 0, L = 128 and 192) come in. modesel2.py, tallmodes.py and morecubic.py cut them off with a limit typed by hand (149.5). The synthetic test that is quoted for these fits (appendix.md line 359, 2299 degrees of freedom) used all 448. Values with 448 modes:

| n0 | (b2) | dev | (b2) with two higher cubic terms | dev |
|---|---|---|---|---|
| 150 | 0.2604(61) | +1.7 | 0.2624(57) | +2.2 |
| 1000 | 0.2606(62) | +1.7 | 0.2594(58) | +1.6 |

The conclusion does not change. Either remove the limit 149.5, or write "432 of the 448 modes that are now in the window at two sizes (|n|^2 <= 149; with all 448: 1.7 and 2.2, or 1.7 and 1.6 errors)". Line 312 is right as it stands ("that have k <= 0.8 at L = 96").

**4. The range for all modes is given in three ways.** solution.md line 455 says "1.7 to 1.8", lines 312 to 318 say 1.7 to 2.3, line 13, README.md lines 14 and 35 and status.json give 1.8 (or 1.9 and 1.8). Line 320 says "With all modes and L <= 128 the rule did not give 'consistent'; with L = 192 it does, but only just"; for the variant with 2.3 it still does not.
Suggested text, line 455: "1.7 to 2.3 if all modes in the window are used (1.7 to 1.8 in the variant whose errors are right in synthetic data)". Line 320: "with L = 192 it does in three of the four variants, but only just (1.7 to 1.9; the fourth gives 2.3, with errors that are too small)". Line 13 and README line 14: "1.7 to 2.3 errors, 1.8 in the variant with the right errors".

**5. solution.md lines 40 and 147, appendix.md line 276: "all these direction-averaged local exponents lie below 1/d" holds only for the points that are drawn.** figure_local.py leaves out shells with an error above 0.012 and bins with an error above 0.006, and the text does not say so. I calculated all shells with weights that cancel K4 and K6: 4 of 72 at d = 4 and 1 of 34 at d = 5 lie above 1/d, all at low |n|^2 and large sizes: m = 0, L = 96 to 128, |n|^2 = 2 to 4: 0.268(12), +1.6 errors; the others 0.252(18), 0.2515(65), 0.260(27) and, at d = 5, 0.2017(100), at most +0.4 errors.
Suggested text: "All direction-averaged local exponents with errors below 0.006 (the points of the figure) lie below 1/d; single shells with larger errors at the largest sizes scatter above it, by at most 1.6 errors."

## B. Should be changed

**6. Single correction powers (solution.md line 44 and section 6, README.md line 37).** The forms with "one correction power" have no k^4 term, all other forms have one (prior width 0.05). The comparison is therefore not equal, and the result depends on it. Own fits, k <= 0.8:

| form | without k^4 (as in the text) | with k^4 (prior 0.05) | form (a), chi^2 |
|---|---|---|---|
| d = 5, k^(2 - 2 alpha) | 0.2073(19), +3.9, chi^2 366 | 0.2041(39), +1.05, chi^2 365 | 366 |
| d = 5, k^1.07 | 0.2252(26), +9.7, chi^2 383 | 0.2131(55), +2.4, chi^2 364 | 366 |
| d = 4, k^(2 - 2 alpha) | 0.2519(4), +5.1, chi^2 1471 | 0.2468(7), -4.4, chi^2 1398 | 1397 |
| d = 4, k^1.07 | 0.2647(5), chi^2 1960 | 0.2524(9), +2.6, chi^2 1425 | 1397 |

So at d = 5 the excess of 3.9 errors disappears with a k^4 term; for k^1.07 it falls to 2.4, but there the argument "chi^2 larger by 17" disappears as well. At d = 4 k^(2 - 2 alpha) with k^4 gives a value below 1/4, so "give larger values" is not true for it. Add one sentence, for example: "With the k^4 term of the other forms in addition these values are 0.204 +- 0.004 and 0.213 +- 0.006 at d = 5 (about 1 and 2.4 errors above 1/5), and chi^2 is as good as in form (a) for both; at d = 4 they are 0.247 +- 0.001 (chi^2 as in form (a)) and 0.252 +- 0.001 (chi^2 larger by 28)." The fitted k^4 amplitudes are 0.01 to 0.06, inside or near the width of the prior.

**7. Direct answer (solution.md line 13, README.md line 15, status.json headline).** Justified, neither too strong nor too weak, if the condition is named. It is named in line 13 and README line 14, but not in the headline of status.json: add "in fits with a k^2 correction". I would also add why the significance is lost: at d = 4 because the error grows (0.0064 against 0.0008), not because the value falls (0.2568 is above 0.2537). README.md line 21 "the question whether these excesses survive is not decided" contradicts line 15 in its wording; write "whether these excesses are real".

**8. Probability "0.97 to 0.99" (solution.md line 45, README.md line 14, appendix.md line 1789).** The new table slowcal_d4 gives less: with true k^(2 - 2 alpha) amplitudes of width 0.1 and b = 0.1, form (b2) has bias -0.0008, scatter 0.0065 and error 0.0061, so the rule says "consistent" for alpha = 0.2537 with probability 0.92. In 40 own sets it was 0.82 +- 0.06. Write "0.92 to 0.99".

**9. Calibration, appendix.md lines 606 to 615.** Say in words what the table shows: if the k^(2 - 2 alpha) amplitudes are as large as the prior allows (width 0.1), the quoted error of b is too small by a quarter (scatter 0.095 against 0.075). Describe the generator completely: the amplitude has a common part of the given width and, in addition, a part of half this width per model.

**10. Largest size, appendix.md line 1834.** "No trend" is fair. But the step to L = 128 at d = 4 raised form (a) by about 1 error and form (b2) by 0.010 (+1.4 and +1.6 errors of the change), about as much as the step that is called a rise at d = 6. Add also that a change of form (b2) from L <= 96 to L <= 192 is known only to about +- 0.007, more than the 0.0037 in question, so this table cannot exclude a relevant trend.

**11. "The strongest sign is at d = 4: 2.1" (solution.md line 457, appendix.md line 1880).** All modes give 2.3 to 2.7 (appendix.md lines 334, 335), and at d = 3 the distance reaches 3.6 in variations (solution.md line 54). Write "in the main analysis the strongest sign ...".

**12. Small things.**
- solution.md line 322: the probability of chi^2 = 1396.6 for 1211 is 0.00016; write 0.0002, not 0.0001.
- solution.md line 443, L = 192: only the z values with the fits of L <= 128 are given. Add those of the forecast that was saved before the runs (fits of L <= 96): (a) -0.0, (b2) -0.1, k^(2 - 2 alpha) alone -2.0, k^1.07 alone -2.8.
- appendix.md line 516: say that both tests use the same new data, so they are not two independent confirmations.
- solution.md line 47: "with all modes 5 or 1.5" holds for free w; with w = 2 - 2 alpha all modes give T = -6.8, a ratio of 30 (own value -6.9). This is larger than the "at most 18".

## C. Answers to the seven questions

1. **alpha(4): values right.** Sentences on the modes: open and mostly right, but see 1, 3 and 4.
2. **Forecast L = 192: quoted correctly, reading right.** File of 31 December 19:04:46; the four runs started 00:01 to 00:17 with four different seeds and ended with return code 0. Own values: measured 0.2398(34), forecasts 0.2394(12) (a), 0.2398(20) (b2), 0.2406(5) k^2, 0.2448(6) k^(2 - 2 alpha), 0.2488(6) k^1.07. With the fits of L <= 128: z = -0.5, -0.9, -0.9, -1.7, -2.5, chi^2 194/167 for (a), which 32 blocks give with probability 0.22.
3. **Calibration: generator right, reading right** except for 8 and 9. Own generator, 40 sets each, width 0.1: b = 0: mean +0.025(15), scatter 0.096 at a quoted 0.075; b = 0.1: mean +0.113(18), scatter 0.115, more than 2 errors in 35 %; form (b2) unbiased (+0.0002), scatter 0.0078. This agrees with the table within the statistics of 40 sets.
4. **Direct answer: justified,** see 7. No variant with a k^2 term and the present data reaches 3 errors. At d = 5 the answer needs a k^2 term; with a k^4 term in its place the excess is 1.05 errors for k^(2 - 2 alpha) and 2.4 for k^1.07 (see 6).
5. **Table lmaxdep: right** (d = 4: L <= 64, 96, 128, 192 recomputed; d = 5: L <= 32, 48, 64). Reading fair, see 10.
6. **Numbers typed by hand:** no value of the version before L = 192 is left in solution.md, README.md or status.json. The wrong places are those under A and B.
7. **Findings of review_delta.md:** 2, 4, 5 and 6 are worked in rightly. Finding 1 is worked in except for its last case, the slow exponent 0.2 (lines 24 and 89 there; here 1). Finding 3 is worked in only in part (here 2).

## D. What I computed

**Main fit, d = 4, k <= 0.8, L >= 24, 168 modes, n0 = 150:**

| form | alpha(4) | dev | pub | chi^2 |
|---|---|---|---|---|
| (a) | 0.24582 +- 0.00158 | -2.65 | +4.46 | 1397/1211 |
| (b2) | 0.25683 +- 0.00642 | +1.06 | -0.48 | 1385/1211 |
| (a), two higher cubic terms | 0.24564 +- 0.00150 | -2.90 | +4.73 | 1286/1211 |
| (b2), two higher cubic terms | 0.25687 +- 0.00604 | +1.14 | -0.52 | 1277/1211 |
| (a), free k^(2 - 2 alpha) amplitude | 0.24785 +- 0.00211 | -1.0 | +2.59 | 1393/1209 |

**All modes, form (b2):**

| modes | n0 | alpha(4) | dev | two higher cubic terms | dev |
|---|---|---|---|---|---|
| 432 | 150 | 0.26154(608) | +1.90 | 0.26330(570) | +2.33 |
| 432 | 1000 | 0.26092(623) | +1.75 | 0.25959(580) | +1.66 |
| 448 | 150 | 0.26041(606) | +1.72 | 0.26242(568) | +2.19 |
| 448 | 1000 | 0.26055(623) | +1.69 | 0.25941(579) | +1.62 |

The values for 168 and 432 modes are those of the authors. If only the points with |n|^2 > 66 and k > 0.6 are left out of all modes, (b2) gives 0.2577(63), +1.2. So the sentence on the origin of the difference (solution.md line 320) is right.

**Also recomputed, in agreement with the text:**
- all rows of the table of section 5 (within 0.0002), and the prior centres of -0.2 (+2.4; +1.55 for m = 1 only, +1.9 for m = 0 only)
- w tied to alpha: 0.2606(61), and 0.2604(59) with the higher cubic terms
- windows k <= 0.4 to 1.0 in forms (a), (b2) and (a) with free amplitude
- likelihood ratio T for w = 1.1 to 1.7: 168 modes -1.3 to -5.8 (prior) and -0.6 to -1.6 (no prior), w free -2.7 and -1.1; 432 modes w free -2.9 and -0.8, tied -6.9 and -3.1 (authors -3.2, -0.8, -6.8, -2.8)
- d = 5: (a) 0.2006(40), (b2) 0.2063(190), (a) with b = 0.1 0.2120(41), and the windows 0.5 to 1.0 with single powers
- single modes: largest local exponent at d = 4 0.2740(37)
- new data set d4m0_L192: the four runs agree (chi^2 test in 8 classes of |n|^2, smallest p = 0.03), the first halves of the runs agree with the second halves (+0.9 errors for all classes together), no clear correlation of neighbouring blocks. The first block of each run is low in 7 of 8 classes, together 1.9 errors, but it does not matter: without these blocks (a) gives 0.24605(159) and (b2) 0.25728(648)

Programs and outputs: `<run>/reviews/delta2a_work/` (myfit.py, run1 to run15).

## E. Not checked

Skewness analysis and its calibration (rhojoint.py, stepR.py; numbers only read), models with evaporation, d = 2, 3 and 6, literature, raw time series and the lattice split at L = 192 (I used only the block means), tables synth3 and covtest (only read), figures except fig_alpha.png.

Deviations from the rules of the brief: two commands of about one second (reading tables, chi^2 probabilities) ran without `nice` beside two running fits. I compared six programs of `code/` with `<run>/src` (identical) and read one file of run rules outside the frozen copy; nothing there was changed. Nothing was deleted.
