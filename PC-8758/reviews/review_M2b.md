> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Referee report M2b: d = 5, corrected draft (confirmation review)

Reference: `reviews/m2b_snapshot/` (draft of 10:42 UTC). Report finished 2026-12-31, 11:06 UTC (last paragraph, on rule slips, corrected 11:10 UTC). Scripts: `reviews/m2b_work/`.

## Verdict

**PASS WITH CORRECTIONS. No blocking finding. Five sentences must be changed (new findings 1-5); no new runs are needed.**

- The blocking finding of the first report is resolved. The bold line now quotes both errors with their conditions.
- The repair of the aliasing factor is right.
- The time-shift argument of section 4b is right. I tested it with a small simulation.
- What is still too strong is the use of the d = 2 validation. It carries most of the argument for the assumed form, and the text describes it more favourably than its own tables, the plan and the third model allow.
- A stricter version of the d = 2 test (table under finding 1) supports the main conclusion. I recommend adding it.

My own fit code gives 0.2038(53), chi^2 = 120/114, for the protocol form. All tables of sections 6c, 6d, 6e, 6g, 6h and 7b that I ran again reproduce.

## Findings of the first report

| # | status | lines in the draft | remark |
|---|---|---|---|
| 1 (blocking) | resolved | 7, 10, 229-241, 421-453 | Leftover: line 88 (new finding 13). |
| 2 | resolved | `src/aliascorr.py` 20-23; draft 371 | See next section. |
| 3 | resolved | 9 | Section 6e is named. The sentence added after it is too strong: new finding 1. |
| 4 | resolved | 7, 233-234, 349-359 | The exponent from the ratio is reported and the prior 0.3 is used. |
| 5 | resolved | 92, 160, 174-175, 239, 374 | Rows renamed; "w=1.07 in every term" and the alternative truth added. |
| 6 | resolved | 25 | Both numbers agree with the source. |
| 7 | partly resolved | 65-69 and 531 good; 11 and 245 not | Line 245 again says that an isotropic k^(2-2 alpha) term "must be present (section 4a)". Line 11 adds a support that does not hold. New findings 3 and 8. |
| 8 | resolved | 287-347 | |
| 9 | partly resolved | 5, 65, 81 good; 241 not | The average over q still depends on the lower end of the grid: new finding 7. |

### Aliasing factor for m = 0 at (1,0,..)

My own sum over the images uses the measured S(k) at the zone boundary and the measured power of the mode itself:

| set | M | applied now (%) | my value (%) | old version (%) |
|---|---|---|---|---|
| d = 5, L = 48 | 24 | 3e-7 | 6e-7 | 0.18 |
| d = 5, L = 64 (queued) | 32 | 4e-8 | 7e-8 | 0.92 |
| d = 6, L = 48 (queued) | 16 | 3e-7 | 3e-7 | 16 |
| d = 4, L = 96 (queued) | 48 | 3e-8 | 5e-8 | 25 |
| d = 4, L = 128 (queued) | 64 | 5e-9 | 8e-9 | 485 |

The reduced files of the snapshot carry the new factor. In these sets the correction of the other low modes, up to (4,0,..), is now below 0.02 % at d = 4 and 5, and below 0.07 % at d = 6.

## New findings

### 1. MUST FIX: the d = 2 calibration is described only by the rows that suit the protocol (lines 9, 246, 453)

The text says that the simpler forms are too high by 0.008 to 0.017 and have a much worse chi^2. Two rows of the draft's own tables do not fit this:

| form | L = 16-48: deviation, chi^2/ndf | L = 32-256: deviation, chi^2/ndf |
|---|---|---|
| protocol | -0.0018(18), 466/39 | -0.0004(7), 737/454 |
| one power + k^4 | +0.0057(8), 483/39 | +0.0022(4), 749/454 |
| k^2 only | -0.0008(6), 2534/39 | +0.0023(2), 4300/454 |

- "One power + k^4" is not much worse at d = 2. At d = 5 it is the form with the best likelihood, and it gives 0.229(17) (line 241).
- With a model error of 0.1 % per point, which brings chi^2/ndf to about 1 for L = 16-48, it has chi^2 = 33/39 and the protocol has 29/39.
- "k^2 only" gives the right alpha with a very bad chi^2. So a right alpha at d = 2 does not prove that the form is right.
- The row "w=1.07 in every term" is +0.0178, so the range ends at 0.018.
- The d = 5 range in line 9, "0.215 to 0.232", leaves out "k^2 only" (0.2064(25), 2.6 errors above 1/5). It also does not say how far these fits lie above 1/5: 1.7 to 8 of their own errors.

**A fairer test.** The d = 2 errors are about 25 times smaller than the d = 5 errors at L = 16, but only 5 times smaller at L = 48. So the d = 2 fit leans on the smallest size much more than the d = 5 fit does. I gave the d = 2 data the errors of the d = 5 data (same L, same |n|) and fitted again. The noise of the d = 2 data in these numbers is only 0.0005.

| form | alpha - 0.3869 for m = 1, 0 (quoted error) | range over four model sets and two weightings |
|---|---|---|
| protocol | -0.006(8) | -0.006 to +0.004 |
| protocol + k^1 (prior 0.3) | -0.016(17) | -0.018 to -0.008 |
| k^2 only | -0.002(4) | -0.002 to +0.012 |
| one power, q = 1.4 (best q) | +0.011(5) | +0.008 to +0.013 |
| k^(2-2 alpha) only | +0.018(6) | +0.011 to +0.020 |
| k^1.07 only | +0.024(6) | +0.012 to +0.026 |

So the protocol form stays within its quoted error, and the forms with one slow power are too high. But "right within 0.002" does not hold for data like those at d = 5.

**To resolve:** use the wording proposed below for item 1, change lines 246 and 453 in the same way, and add this table or an equivalent one.

### 2. MUST FIX: the second reference value for alpha(2) is missing (lines 9, 379)

- `plan.md`, amendment 3 (09:42, before the data) names two values: 0.3869(4), and 0.389 from beta = 0.2414(2). The criterion was agreement within 2 combined errors. The draft quotes only the first, which is the closer one.
- beta = 0.2414(2) gives alpha = 0.3889(3). The protocol value 0.3865(7) is about 3 combined errors below it, so the criterion is not met for this reference. "One power + k^4" gives 0.3891(4), which agrees with it.
- 0.3869(4) comes from a width fit without the additive constant (arXiv:1611.08445, Eq. 5). This is the type of fit that section 4d criticises at d = 4.
- The effect is small. The forms with one slow power stay too high, by 0.006 to 0.016.

**To resolve:** quote both references, both deviations and the missed criterion. Use "alpha(2) = 0.387 to 0.389" in the statement. The headline in `status.json` has the same gap.

### 3. MUST FIX: the growth velocity does not support the assumed isotropic exponent (line 11)

- v(L) also contains the cubic term. The project's own estimate (`src/epstein.py`, d = 5) gives a response of -8.1 to the cubic and +6.0 to the isotropic term. The amplitudes are 0.72 and about 0.07, so the cubic part is about 14 times larger. The velocity therefore cannot test the isotropic exponent.
- The scan in 6g does not single out 1.6. For L >= 6 and one term the best exponent is 2.5, and 1.6 is worse by 2.5. With a second-order term all exponents from 1.0 to 3.5 are equally good (chi^2 = 4.6 to 3.2).
- The value 0.215(9) depends on the assumed exponent: 0.247, 0.221, 0.194, 0.180 for 1.25, 1.5, 2.0, 2.5, all with acceptable chi^2 (lines 328-332). Line 347 does not say this.

**To resolve:** delete "and by the growth velocity (section 6g)" in line 11, and add the range to line 347.

### 4. MUST FIX: "slower terms are excluded at d = 2" is wrong (line 523)

The ratio table excludes a *single* slow power. With k^2 present, k^1 describes the d = 2 data almost as well as k^1.23:

| d = 2 data | chi^2/ndf with k^2 and k^1.23 | chi^2 with k^2 and k^1 | chi^2 with k^2 and k^0.5 |
|---|---|---|---|
| ratio m = 1 / m = 0, k <= 0.6 | 285.8/218 | 287.4 | not run |
| ratio m = 3 / m = 0, k <= 0.4 | 199.5/115 | 199.7 | not run |
| global fit, k <= 0.8 | 736/452 | 743 | 764 |
| global fit, k <= 0.4 | 302/278 | 303 | 306 |

- alpha(2) hardly depends on the second exponent: 0.3856 to 0.3868 for q = 0.5 to 2.5. So d = 2 supports "k^2 and a second isotropic term". It does not support the exponent 2 - 2 alpha in particular.
- The ratio cannot see a term that is common to the models. Section 6h says so, 7b does not.
- "As assumed" is true at d = 2 only. At d = 5 the same ratio gives q = 0.65 and 0.70 for k <= 0.6 and 0.8, where 1.6 is worse by 3.1 and 2.4 (q = 1.30 for k <= 1.0). The d = 2 data with d = 5 errors give 1.20 (0.80..1.60), in agreement with 1.23.

**To resolve:** "A single isotropic power slower than about k^1.3 is excluded at d = 2. With k^2 present the exponent of the second term is only weakly constrained (k^1 fits nearly as well as k^1.23), but alpha(2) hardly depends on it."

### 5. MUST FIX: the third model's k^(2-2 alpha) amplitude is not reported (lines 7, 453)

The bold line calls the prior width 0.1 "the size found at d = 2". This rests on -0.09(2) and +0.05(2) for m = 1 and 0. The m = 3 runs give -0.17(3) alone and -0.16(2) in the joint fit.

| prior width at d = 5 | error, amplitudes independent | error, amplitudes of the two models correlated (0.8) |
|---|---|---|
| 0.10 | 0.0053 | 0.0059 |
| 0.16 | 0.0063 | 0.0071 |
| 0.20 | 0.0069 | 0.0078 |

**To resolve:** report the third amplitude, and say in the bold line that the error is 0.007 for twice the prior width.

### Minor

6. **Lines 7 and 10, "a slow term".** The error 0.015 is for k^1 only. A term k^0.5 of the same width gives 0.022, a limit of 0.240 and a tension of 1.2. With a free k^1 amplitude the error is 0.019, so "of free size" in `status.json` is not right. "Amplitude up to about 0.3" should read "Gaussian prior of width 0.3 per model".
7. **Lines 241 and 243.** For "one power + k^4" the best q is always the lower end of the grid. The average is 0.2127(86), 0.2289(174), 0.2513(307) for a grid from 1.0, 0.5, 0.3. Say so. Also give the dREML values (-5.1, -7.8) instead of "slightly better", and note that they are weak evidence: the d = 2 data with d = 5 errors give -3.0 and -3.4 for the same forms, which are too high there.
8. **Line 245.** The isotropic quartic coefficient is 0.10(9) (line 65), compatible with zero. Write "is expected" instead of "must be present".
9. **Line 247.** The fall of the one-power result is significant: -0.0095(31) and -0.0162(68) for k^1.07 when k <= 0.8 is reduced to 0.7 and 0.6. It is absent for one power + k^4 (0.243, 0.252, 0.244 for q = 0.5). For completeness: the window k <= 0.9 gives the protocol 0.2079(48).
10. **Lines 412-419.** The chi^2 of the three-model fit, 1773/657, is not commented. Single models have 1.14 to 1.29 per degree of freedom, so most of the misfit appears only when the models share s_n and d_n.
11. **Line 359.** "1.3 to 1.85" does not reproduce. I get 1.30 for k <= 1.0 and 1.70 (1.45..2.00) for k <= 1.1.
12. **Line 7.** The first limit is 0.2126, so 0.213.
13. **Line 88.** "The uncertainty of all correction terms" should be "of the correction terms in the fit, within their priors".
14. **`src/aliascorr.py` line 21.** The error of the continuation is not "a few per cent": `alias_cmp.py` shows up to a factor 2 in S(k). It is harmless, because the correction of these modes is 3e-4 % or less.

## Answers on the new sections

**4b: right.**
- In the stationary state the growth equation gives Re<h_n^* (grad h)^2_n> = (2 nu k^2 P_n - 2 D/L^d)/lambda exactly, at any L. The term k^(2-alpha) cancels at first order in c.
- Test: d = 2, m = 0 and 1, L = 16, 32, 64, k <= 0.3. A fit with k^2, white noise and a cubic term has chi^2 = 4.1/4 and 3.6/4. With k^(2-alpha) in place of k^2 it is 50/4 and 75/4. With both, the k^(2-alpha) amplitude is +0.01(3) and +0.04(2), against -0.53(8) and -0.60(7) for k^2.
- What is left over: a k^2 term of the same form as the Laplacian term (absorbed by i2), white noise of relative order k^(d+2 alpha), and higher terms from k^3.4 on. Nothing is left at or below k^(2-alpha).
- The argument covers the definition of the height only. It does not exclude a slow correction coupling, as section 4a says.

**6e: the table is right and the main message is fair.** The first reason is valid for k^2, but only an expectation for the second term. The second and third reasons hold for forms with one slow power, not for one power + k^4 (findings 1, 8, 9).

**6g and 6h: the sentences agree with the tables, except for finding 11.** The limits are stated fairly, except for the dependence on the exponent in 6g (finding 3).

**7b: a useful test, but not described evenly.**
- The settings for L >= 32 were fixed before the data. The table for L = 16-48 was added later.
- Three choices favour the protocol: the reference value (2), the rows quoted (1) and the missing third amplitude (5).
- The high chi^2 does not invalidate the value of alpha. With more higher-order terms chi^2/ndf falls to 1.2 (two models) or 1.8 (three models), and alpha stays at 0.3860 to 0.3874.
- It does invalidate the quoted errors for L = 16-48 and the large dREML values as a ranking of the forms.

## The statement

| part | supported? |
|---|---|
| L range, 28 orbits (15, 8, 5) | yes, counted again |
| 0.204 +- 0.005 and +- 0.015 | yes, under the stated conditions; findings 5 and 6 for the wording |
| limits 0.212 and 0.228 | 0.213 and 0.228 |
| item 1, first two sentences | yes |
| item 1, last two sentences | no: findings 1 and 2 |
| item 2, "3.2 or 1.8" | yes (3.21 and 1.75); say that 1.8 is for a term k^1 |
| item 3 | "assumption" yes; "supported by the growth velocity" no; d = 2 only as in finding 4 |
| last line, "no evidence against it" | only for forms with k^2 and a second term |

Wording I would accept:

> **alpha(5) = 0.204 +- 0.005** if the isotropic corrections are k^2 and a k^(2 - 2 alpha) term with a Gaussian prior of width 0.1 (error 0.007 for width 0.2), **and +- 0.015** if an isotropic term proportional to k (Gaussian prior of width 0.3 per model) is added. Both are standard errors; the statistical part is 0.004. One-sided upper limits at 95 %: 0.213 and 0.228.
>
> 1. (First two sentences unchanged.) Section 6e lists fits with a simpler isotropic correction that also have an acceptable chi^2. They give 0.206 to 0.233, which is 1.7 to 8 of their standard errors above 1/5. At d = 2, where alpha is known to be 0.387 to 0.389, the forms with one slow power are too high by 0.006 to 0.018, and the form used here is right within 0.004. One simpler form (one power and k^4, 0.229(17) at d = 5) is not excluded by the d = 2 data.
> 2. (First sentence unchanged.) It lies 3.2 combined standard errors above the value found here, 1.8 if a term proportional to k is allowed, and 1.2 for a term k^0.5. (Last sentence unchanged.)
> 3. The exponent of the leading isotropic correction is not determined by the d = 5 data; it is an assumption. The validation at d = 2 supports k^2 together with a second isotropic term, but does not fix the exponent of that term.
>
> Statement 1 does not prove the bound. It says that these simulations give no evidence against it if the isotropic correction contains k^2 and a second term.

## Not checked

- The simulators, raw data and block reduction (done in the first report), except the aliasing factor.
- The tilt analysis behind the numbers in 4a, section 6f, the synthetic test (line 374) and the other rows of the table in section 7.
- d = 3, 4, 6, the directed polymer, L = 64, and any run after the snapshot.
- Citations, except footnote 31 of cond-mat/0105158, the alpha(2) and beta(2) values in arXiv:1611.08445 and arXiv:2212.03847, and the t^(-2/3) statement of arXiv:1104.2129.
- The snapshot has no velocity files. I used `data/v/` of 10:33 UTC; the tables of 6g and 7b reproduce with them.

**Rule slips on my side:**
- Between 10:50 and 10:53 UTC four of my scripts ran with several BLAS threads instead of one, for about 95 s in total. The heaviest used about 9 CPUs on average for 32 s.
- These scripts also read `data/red/` instead of the snapshot. At 10:53 I checked that all d = 2 and d = 5 files were identical. (The live `d5m3_L32.npz` changed at 10:54; none of my scripts uses it.)
- One compile (11 s, no thread limit set) wrote 25 files to the existing compiler cache `~/.cache/zig`, which is outside `reviews/`. I left them there.
- Two simulation runs took 2.4 and 2.1 minutes, slightly over the limit of about 2 minutes.
