> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Referee report M2: d = 5, code and fit

Reference: snapshot of 10:08 UTC in `reviews/m2_snapshot/`. Report finished 2026-12-31, about 10:30 UTC. Scripts: `reviews/m2_work/`.

## Verdict

**PASS WITH CORRECTIONS. The statement as worded is not supported; finding 1 is blocking.**

- "alpha(5) <= 1/5 is consistent with the data" is supported.
- The error 0.005, the 95 % limit 0.212 and the "3.2 combined standard errors" are not. They hold only for one assumed form of the isotropic correction. The same 148 points, fitted with the project's own code, also accept alpha = 0.2225(72) or 0.2324(40) with a good chi^2.
- The simulator and the fit code are correct.
- The reduction has one bug, in the aliasing factor of m = 0. It is harmless here (alpha changes by 0.00004), but it corrupts the larger m = 0 sets now in the queue, by up to a factor 5.8 (finding 2).
- The corrections to the d = 5 statement are changes of wording and numbers. They need no new runs.

## My own fit

Own code (`m2_work/myfit.py`, marginal-covariance form, own correlation model), k <= 0.8, L >= 16, m = 0 and 1 together:

| form | alpha(5) | chi^2/ndf |
|---|---|---|
| terms and priors of section 4c | 0.2023 +- 0.0052 (stat 0.0038) | 125/114 |
| the same plus isotropic k^1 (prior 0.3) | **0.197 +- 0.015** | 121/114 |
| one isotropic power k^1.07, no k^2, no k^4 | 0.2316 +- 0.0038 | 138/114 (p = 0.06) |

The first line confirms the project's 0.2037(53). The second is the value and error I would quote.

## Findings

### 1. BLOCKING: the quoted error is not a total error, so the limit and the 3.2 sigma are conditional (draft lines 7 and 10)

Line 7 says that 0.005 "includes the uncertainty of the correction terms". It includes only amplitudes inside narrow priors (0.1 on k^(2-2 alpha), no slower term).

Replacing only the isotropic part, with everything else as in the protocol (project's `gls.py`, same window, `m2_work/table1.py`):

| isotropic part | alpha(5) | chi^2/ndf (p) | -2 ln(restricted likelihood), relative to protocol | above 1/5 |
|---|---|---|---|---|
| protocol | 0.2037(53) | 120/114 (0.33) | 0 | 0.7 errors |
| one power k^q, q free: q = 1.33(18) | **0.2225(72)** | 122/114 (0.29) | -5.1 (better) | 3.1 errors |
| k^1.07, the published omega (finding 6) | **0.2324(40)** | 125/114 (0.22) | -3.0 | 8 errors |
| k^(2-2 alpha) alone, the exponent of section 4a | 0.2147(30) | 123/114 (0.27) | -3.1 | 4.9 errors |
| k^2 and k^(2-2 alpha), both free, k^4 | 0.2018(120) | 118/112 (0.33) | not comparable | 0.2 errors |
| protocol + k^1 (prior 0.3) | 0.2032(148) | 118/114 (0.39) | +1.6 | 0.2 errors |

- The older correlation matrix (`RHO=0.2`) gives the same: 0.2224(72) and 0.2318(39) for lines 2 and 3.
- With q free as the primary fit, alpha - 1/5 would pass the 3-error threshold of the project's own decision rule (line 86).
- **Test with a different truth** (`m2_work/synth_alt.py`: design, noise and estimator of the project; truth = the k^1.07 fit, alpha = 0.2324; 100 trials). The protocol returns 0.2116 on average, scatter 0.0042, quoted error 0.0052, chi^2/ndf = 1.04. The truth lies more than 2 quoted errors higher in 100 % and more than 3 in 85 % of the trials. So "3.2 sigma" does not exclude 0.232 against this alternative.

**What speaks for the protocol form (not in the draft):**
- At d = 2 alpha is known, 0.3869(4). I applied the same forms to the project's d = 2 data (made after the snapshot, runs not finished), L = 16-48, k <= 0.8 (`m2_work/d2test2.py`). The protocol is off by -0.0017(17). The one-power forms are too high by 0.008 (k^1.4), 0.013 (k^(2-2 alpha)) and 0.017 (k^1.07), and have a worse chi^2 there.
- At d = 5 the k^1.07 result falls when the window shrinks: 0.232, 0.223, 0.216 for k <= 0.8, 0.7, 0.6. The protocol result stays at 0.202-0.204.
- In the synthetic test only 3 % of the trials give a protocol value as low as the observed 0.2037.

This makes the protocol form the more plausible one. It does not turn 0.005 into a total error at d = 5, because the d = 5 data cannot reject the alternatives.

**To resolve:**
- Quote both errors in the bold line, as `plan.md` line 71 already requires: 0.204 +- 0.005 (protocol form) and +- 0.015 (slow isotropic term allowed).
- Give both upper limits: 0.212 and 0.228.
- In item 2 write "3.2, or 1.8 if a slow term is allowed", and say that a fit with one isotropic power gives 0.22-0.23.
- Add the table above and the d = 2 calibration.

### 2. MUST FIX before any m = 0 set with block averages at larger L is used: wrong aliasing factor at low k (`src/aliascorr.py` lines 17, 23, 35)

`eps()` divides by S(k) of the mode itself. It takes S(k) from a regression that was fitted only for k^2 >= 0.6. All 28 orbits used at L = 48 have k^2 < 0.28, so this is an extrapolation. For m = 0 it fails: S(k) comes out too small, by a factor 1.9 for (2,2,2,2,0) and 3 x 10^5 for (1,0,0,0,0). I confirmed on the real path (`ana.load`) that the wrong factor is applied to the data.

Correction applied to P(1,0,..) of m = 0 (the true value is below 0.001 %):

| set | blocks M | applied to P(1,0,..) | other modes |
|---|---|---|---|
| d = 5, L = 48 (snapshot) | 24 | 0.18 % | 0.06 % for (4,0,..), should be 0.015 % |
| d = 5, L = 64 (queued) | 32 | 0.92 % | 0.04 % for (2,0,..) |
| d = 6, L = 48 (queued) | 16 | 16 % | 0.6 % for (2,0,..), 0.5 % for (3,0,..) |
| d = 4, L = 96 (queued) | 48 | 25 % | 0.4 % for (1,1,..) |
| d = 4, L = 128 (queued) | 64 | factor 5.8 | 3 % for (1,1,..), 1 % for (2,0,..) |

- Effect on the present result: alpha changes by 0.00004.
- m = 1 is not affected at a relevant level.
- The validation in section 7 used m = 1 at L = 24 and could not see this.

**To resolve:** use the measured power of the mode itself in the denominator (or a power law below k^2 = 0.6), reduce again, and add a test for m = 0 at low k.

### 3. MUST FIX: item 1 of the statement selects the favourable variations (line 9)

"The excess stays below 2 standard errors in the variations of section 6c" is true, but section 6e has acceptable fits far above 1/5. Per-mode fits at k <= 0.8 give 0.2209(40) (omega = 1.3, p = 0.16) and 0.2157(34) (omega = 1.6, the project's own exponent, p = 0.07). These are 5.2 and 4.6 statistical errors.
**To resolve:** name section 6e in item 1.

### 4. MUST FIX: the model ratio says more about the correction exponent than the draft reports (line 314)

The ratio P(m=1)/P(m=0) does not contain alpha. The project's `ratq.py` on the snapshot gives, for one isotropic power plus k^4 (prior):
- best q = 0.65 (0.15..1.20) for k <= 0.8; q = 2 is worse by Delta chi^2 = 4.9;
- best q = 0.60 (0.10..1.15) for k <= 0.6; q = 2 is worse by 6.5.

Without k^4 my own ratio fit gives q = 1.40 (1.25..1.50), and q = 2 is worse by 13. So the ratio asks, at 2 sigma or more, for an isotropic term slower than k^2.
- The extra k^1 term is -0.117(54) in the draft and -0.166(60) in my fit. The prior of the "slow term" variation (0.05 per model, 0.07 for the difference) is narrower than this signal.
- The ratio sees only the difference of the models. A slow term common to both is invisible.
- The two models fitted alone differ by 0.018 (draft lines 153-154) or 0.022(10) (my fit). This is probably the same signal.

**To resolve:** report q from the ratio, and use at least 0.15 as the prior of the slow term. The protocol fit then gives 0.2035(106).

### 5. MUST FIX: three rows or sentences do not test what they say

- **"w=1.0 everywhere"** (line 170, 0.2050(82)): the isotropic part is still a free k^2 plus k^1 with prior 0.1. With omega = 1.07 really in every term the result is 0.2326(40), chi^2/ndf = 129/114. The stress test with the published omega (`plan.md` step B3) is therefore missing.
- **"omega free"** (section 6d; section 8, line 321, "test (ii)"): the likelihood of omega comes from the cubic term and d_n. With these fixed at 1.6, isotropic exponents from 0.6 to 2.4 all lie within 3.8 units, and the smallest is the best. So 6d does not test the isotropic exponent.
- **Synthetic test** (line 315): the true amplitudes are drawn with about half the width of the fit priors (`synth2.py` line 9), and the "missing shapes" are of high order. It validates noise, covariance and code, not the choice of the form. Add the test of finding 1.

### 6. MUST FIX: a published d = 5 result is missing (section 1, table at line 22)

cond-mat/0105158, footnote 31 (`lit/cond-mat_0105158.txt` line 468, noted in log.md at 07:08) gives for the stationary d = 5 RSOS model: chi = 0.205 +- 0.015, omega = 1.07 +- 0.14. The first number supports the draft. The second contradicts the assumed 1.6.
**To resolve:** cite both numbers and discuss omega.

### 7. MUST FIX: section 4a is used for more than it shows (line 11 last sentence, line 273)

- The scaling argument in 4a is correct, and 4a limits it correctly: a correction with exponent 2 - 2 alpha exists; nothing excludes a slower one.
- Lines 11 and 273 then use it as the support for the *leading isotropic* exponent. That does not follow.
- The measured 1.55(12) is the exponent of the cubic term, because the isotropic part is only 0.07(7) of it.
- The limit on a slow isotropic term is quoted only for the best case, 0.0(0.14). `tilt_omega.py` also prints -0.22(0.25) (m = 1, order 10) and +0.11(0.59) (m = 0).
- Section 4b is incomplete. KPZ has no up-down symmetry, so the lattice height may also contain c (grad h)^2. By power counting this gives an isotropic term k^(2-alpha) = k^1.8. It does not change v(u), so the tilt data do not limit it and do not justify the narrow prior on iw for it. With a free amplitude the fit gives 0.2017(108).

**To resolve:** call the leading isotropic exponent an assumption, supported by the d = 2 test. State that without the narrow prior on iw the error is about 0.012.

### 8. MUST FIX: the velocity-shift estimate is not mentioned

log.md (09:20, 09:34) has an independent estimator that gave 0.143(9) and 0.114(43); it was marked "open issue" and was still open when the draft was built. The entry of 10:16 explains the low value and gives 0.2165(93) with one correction term and 0.2012(272) with two.
**To resolve:** report it, including the dependence on the second term.

### 9. MINOR

- **Range of L.** Of the 28 orbits used, 15 have only L = 32 and 48, 8 have L = 24-48, and 5 have L = 16-48. At L = 48 only k <= 0.52 enters. Line 5 ("L = 8 to 48") suggests a longer range.
- **Average over q** (line 248, 0.2320(188)): it depends on the lower end of the grid. The restricted likelihood keeps improving below q = 0.5, because k^q becomes degenerate with a constant and ln L. The profile likelihood is safer: best q near 0.75, q = 2 worse by 4.5. Line 273 ("chi^2 is nearly the same") hides the 8.6 units printed above it.
- **Cubic couplings** "1.29, 1.19, 1.11" (line 63) come from a sixth-order fit to the first tilt data. The later data exclude that order for m = 1 (chi^2 = 130 for 14 slopes at p = 4). At order 8, c/a = 1.30(21) for m = 1 and 1.30(26) for m = 0, and m = 2 is undetermined. The sign of "c/a = -1.3" does not match the formula in the same paragraph.
- **Timeline** (line 77): add that the form was chosen after fits at L <= 32 had given 0.18 to 0.24 (log 07:33, 08:43). The sizes L = 16, 24, 32 make up 6 of the 8 run sets of the final fit.

## Statements stronger than their evidence

| draft line | statement | finding |
|---|---|---|
| 7 | the error "includes the uncertainty of the correction terms"; upper limit 0.212 at 95 % | 1 |
| 10 | 0.232(7) is "3.2 combined standard errors above" | 1 |
| 9 | the excess stays below 2 standard errors in the variations | 3 |
| 11, 273 | section 4a supports the assumed leading exponent | 7 |
| 170, 175, 321 | "w=1.0 everywhere", "omega free", "test (ii)" | 5 |
| 315 | the complete estimator is tested | 5 |
| 65 | a height redefinition gives 1 + r k^2 + ... only | 7 |
| 63 | the cubic coupling is the same in the three models | 9 |
| 273 | "chi^2 is nearly the same from q = 0.5 to 2" | 9 |
| 5 | simulated "for L = 8 to 48" (15 of the 28 modes enter only at L = 32 and 48) | 9 |

## What I checked and found correct

| item | result |
|---|---|
| Update kernels, m = 0 and m = 1 | My own plain-integer code, driven by the same hashed random bits, reproduces mean height, w2, w3, w4 and all orbit powers to 4e-7 or better: 14 cases, L = 8, 12, 16. They include the lattice splits of the L = 24, 32 and 48 runs and the temporal tiles, so the periodic boundaries across the lanes are covered. |
| P_n, block form factor, orbit mean | Same test with 2 sites per block: agreement to 1e-15 (M = 4) and 1.2e-7 (M = 8). |
| Production binaries | Same configurations as a fresh build of the snapshot source, and the same output to 1e-8. This holds for the binaries of L = 24-48 and for the older ones used for L = 8-16. |
| Reduced data, L = 24-48 | My own reader of the raw files gives the same means, within the effect of block weights and the aliasing factor. |
| Seed rule in `clusters` | Correct for this generator. Correlation 0.13-0.45 for seed differences 4, 8, 12; all others 0.00 within noise. |
| Aliasing correction | Sign correct. Size correct for m = 1 and for high modes; for m = 0 at low k see finding 2. |
| Stationarity | First against second half of the runs: no consistent trend. m = 1 drifts up at L = 32 and down at L = 48, each at about 2-3 sigma. |
| Covariance | Treated correctly. Reasonable versions of the correlation matrix move alpha by up to 0.0015. |
| Mean of d_n | Allowing a non-zero common mean changes my value from 0.2023(52) to 0.2038(54). |
| Universality of s_n | Tested, and it holds: ratio chi^2/ndf = 131/127, and no additional n-dependent difference is preferred. |

## What would decide between the forms

Difference of ln P between the k^1.07 fit and the protocol fit, m = 1 / m = 0:

| mode | L = 64 | L = 96 |
|---|---|---|
| (1,1,0,0,0) | 2.1 / 1.4 % | 3.8 / 2.8 % |
| (1,1,1,0,0) | 1.5 / 0.9 % | 3.0 / 2.1 % |
| (1,1,1,1,0) | 1.0 / 0.5 % | 2.4 / 1.6 % |

At L = 48 the errors on the last two are 0.5-0.7 %. The L = 64 runs need at least that precision, and L = 96 separates the forms about twice as well.

## Not checked

- d = 4, d = 6 and the directed-polymer code and runs (except the aliasing factors in finding 2).
- The simulator at L >= 24 bit by bit (same code and splits, tested at L <= 16), and the tilt simulation code. I only reran the tilt analysis.
- `fitr.py`, `bulkfit.py` (section 6f), and the comparison with the published d = 4 fit.
- The cited literature, except footnote 31 of cond-mat/0105158 in the text copy in `lit/`.
- The raw d = 2 data. I used the project's reduced files as they were at 10:21 UTC.

Two short runs of mine (about 10 s each) used the default number of BLAS threads by mistake; the later ones used one thread.
