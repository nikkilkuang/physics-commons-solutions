> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Review A: data and numbers (fresh context)

Referee A, 2026-12-31, start 22:22 UTC, report finished 22:50 UTC. Reviewed: `<run>/reviews/full_frozen` (d = 4: L <= 96, d = 5: L <= 64, d = 6: L <= 32), block means in `<run>/data/red`, raw d = 6 files in `<run>/data/d6`. Part: questions 3, 4, 5, the d = 6 part of question 2, and the prior of the isotropic k^(2 - 2 alpha) amplitude. All fits were made with my own program (`full_work_A/myfit.py`, written from section 3 of solution.md; gls.py was read and run only afterwards, to explain differences). S = line of solution.md, A = line of appendix.md in the frozen copy.

## 1. Verdict

| d | verdict | reason in one line |
|---|---|---|
| 4 | **pass with corrections** | alpha(4) and all variations reproduced; one column of the slow-term table is wrong (finding 1) |
| 5 | **pass with corrections** | alpha(5) and all variations reproduced; the test at L = 64 was not a forecast (finding 2) |
| 6 | **pass with corrections** | the raw data are sound, alpha(6) reproduced; the statement must say that its error is the assumed prior (finding 4) |

**The claim may be extended to d = 6**, in the weak wording of point 6 of the statement and with findings 3 to 6 included. [words removed for the publication: a reference to the run's instructions] At d = 6 the largest size is L <= 32 in both cases.

## 2. Blocking findings

None. Findings 1 to 3 are wrong or misleading as printed and must be corrected before the text is final. They do not change any claim.

## 3. Other findings

### Wrong or misleading as printed

**1. The column "change of chi^2 for b = 0.05, 0.1, 0.2, 0.3" is an artefact** (S178-184, S188; `tables/bslope.txt`, `src/bslopetab.py`). It prints -5, -7, -7, +0 at d = 3, -3, -6, -10, -12 at d = 4 and +0, +0, -7, -7 at d = 6. Read as usual, -12 is a preference of 3.5 standard errors for b = 0.3 at d = 4, that is for alpha(4) = 0.272. There is no such preference. I ran the authors' own gls.py with the exponent w and the width sd of d_n held fixed:

| d | table | chi^2 at fixed w and sd | restricted -2 ln L, w = 2 - 2 alpha |
|---|---|---|---|
| 2 | +1, +3, +14, +31 | +1.2, +4.3, +16.0, +35.1 | +1.0, +3.8, +14.6, +32.3 |
| 3 | -5, -7, -7, +0 | -1.4, -0.9, +5.7, +19.6 | -2.1, -2.3, +2.8, +14.5 |
| 4 | -3, -6, -10, -12 | -0.3, -0.2, +1.5, +4.9 | -1.2, -1.9, -1.8, +0.2 |
| 5 | -1, -1, -2, -2 | -0.1, -0.1, +0.1, +0.6 | -0.3, -0.4, -0.5, -0.2 |
| 6 | +0, +0, -7, -7 | 0.0, +0.1, +0.1, +0.2 | 0.0, +0.1, +0.1, +0.1 |

Causes: at d = 3 and 4 w follows alpha (at d = 4 from 1.51 to 1.46); at d = 6 sd jumps from 0.02 to 0.03 on its grid between b = 0.1 and 0.2; chi^2 alone leaves out the determinants. Correction: print the change of the restricted -2 ln L with w and sd fixed (at fixed w and sd it equals the change of chi^2), and in S188: "(-2 ln L changes by less than 2 for b up to 0.2 at d = 4 and up to 0.3 at d = 5 and 6)". The conclusion of the paragraph becomes stronger. The author's live file `solution/tables/bslope.txt` was changed in this way while I was working; its numbers agree with my third column.

**2. The test at d = 5, L = 64 was not a forecast** (S343: "forecasts written down before the large runs were analysed"). There is no `an/pred_*` file for d = 5, and `data/an/predict_d5_64.txt` is of 18:31 UTC, after the runs. log.md line 312 describes the first test at about 12:05 UTC, after a fit with 8 of 16 runs at L = 64 (12:03) had been seen; line 731 repeats it with all runs. Suggested: "d = 5, L = 64 (made after the data had been seen): the fits of L = 16 to 48 describe L = 64, but all correction forms do so". For d = 4 and 6 the wording is right.

**3. The single free power at d = 6 is not determined** (S325, S329-331; A716 against A670). The main text gives 0.189 +- 0.019. The appendix gives 0.242 +- 0.047 for the same form in section 8d. My profile: q = 0.5, 1, 1.5, 2, 2.5 gives alpha = 0.303(34), 0.225(18), 0.200(13), 0.187(11), 0.179(9), and -2 ln L changes by less than 3 over this range. So 0.019 is only the linearised error at the chi^2 minimum for one fixed sd (`src/onepw.py`), and the main text quotes the value nearest to form (a). Suggested: "a free power is not determined: between the exponents 0.5 and 2.5 alpha goes from 0.30 to 0.18 with a change of -2 ln L below 3 (0.189 +- 0.019 at the chi^2 minimum, 0.242 +- 0.047 in the appendix, section 8d)". At d = 5 the free power is determined: my profile gives 0.208(4), the text 0.2076(36).

### To be added or weakened

**4. d = 6: the error of form (b2) is the assumed prior** (S36, S323). I computed the shift of the fitted alpha caused by a slow term b k^0.5 common to both models. Form (a) shifts by 0.094 b, 0.114 b, 0.136 b at d = 4, 5, 6, form (b2) by 0.019 b, 0.068 b, 0.132 b. So form (b2) removes 80 %, 41 % and 3 % of such a term. At d = 6 the prior alone gives 0.136 x 0.3/sqrt(2) = 0.029 of the total 0.031. S361 says so; the statement only gives the error without this prior (0.18). Add to point 6: "At d = 6 the data contain practically no information on the slow term; the error 0.031 is the assumed prior width 0.3 translated into alpha." The upper limit 0.237 should read "within this form".

**5. d = 6: power of the rule** (S36). Only S321 says that the rule would call the data "consistent" with a probability of 0.85 or more even if 0.197 is exactly right. My value is 0.85 averaged over the prior, 0.99 or more for b = 0 or 0.07. This belongs in point 6, as it stands in point 1 for d = 4 and 5.

**6. d = 6: "consistent in every row"** (S320: "at most 1.6 errors") is true for the table of section 7. Appendix 8c contains two variations of form (a) at 2.0 errors: |n| >= 2.4 (0.2052(189), 2.04; I get the same number) and "terms i2, cw only". Section 8d has single powers at 2.1 to 3.4. Suggested addition: "two of the variations of form (a) in the appendix (section 8c) reach 2.0 errors, the single powers more".

**7. T is uncertain by about 2** (S206, S26). With the pooled correlation matrix I reproduce the table. With the matrix of each data set, shrunk in the same way, T at d = 4 is -0.6 to -2.1 (prior 0.1) and -0.1 to -0.8 (free). "|T| is at most 1.6 for all treatments of the fast terms" is right, but the treatment of the correlations matters as much. Suggested: "|T| below about 2 means no preference"; in S26 "likelihood ratios below 3" for "below 2.5".

**8. T is a profile likelihood ratio and not a Bayes factor** (S196). The definition is fair: same data, determinant, flat columns and priors. But b has no prior in S1, so the large b that S1 needs at d = 5 (0.25 to 0.33) costs nothing. With the prior of width 0.1 of the variation in S267 it would cost (0.28/0.1)^2 = 8. One sentence is enough.

**9. The variation "one slow amplitude, prior width 0.1"** (S30, S224, S267, S280). The numbers are right and the wording is conditional, as it should be. That it was added at 21:02 UTC after the data had been seen is said only for d = 6 (S318). Add to S30: "(variation added at 21:02 UTC, after the data had been seen)".

**10. The amplitude at d = 1 cannot be assigned to the k^(2 - 2 alpha) term** (S88, S207, A80, A1128). At alpha = 1/2 both 2 - 2 alpha and 2 alpha are 1. The k^1 term may equally be the continuation of the slow term (exponents 0.77, 0.63, 0.5 at d = 2, 3, 4). Suggested: "At d = 1 the exponents 2 - 2 alpha and 2 alpha coincide, so this shows that an isotropic term of size 0.2 occurs, not which operator causes it."

**11. The amplitudes at d = 2 "with a slow term"** (A66, A70-71, A80). They were fitted with ONE slow amplitude for both models, which the column does not say. With one per model, as in form (b2), I get -0.26(7) and +0.10(7) instead of -0.15(6) and -0.01(6). So "amplitudes of 0.1 to 0.2 occur" should be "up to about 0.25", and the argument in A1128 against the published alpha(3) holds for m = 0 but not for m = 1 (-0.35(6) against -0.26(7)).

**12. "gives a correction"** (A64) should be "can give a correction". The power counting is right (the variance of the slopes on scales above 1/k is proportional to k^(2 - 2 alpha)), but at d = 1 the model m = 0 has the response -1.00 and the amplitude 0.

**13. Prior centre -0.2** (S361, A81). At d = 6 form (b2) goes down, to 0.176(31) (also in the authors' own output), not up. Form (a) goes down everywhere, to 0.240(2), 0.194(4), 0.176(13). Suggested: add the d = 6 value and "form (a) falls by 0.004 to 0.010".

**14. Forecast tests count one error twice** (A345, A616, S343). Forecast and measurement both contain P at the smaller size, but their errors are added as independent. With the correct covariance: d = 4 (64 -> 96) form (a) -0.7 and -0.6, (b2) -0.9 and -0.9, k^(2 - 2 alpha) alone -2.6 (m = 0) and -3.4 (m = 1); d = 6 (24 -> 32) form (a) +1.0 (m = 0) and +0.7 (m = 1). The reading stays right; the single power is disfavoured slightly more than stated.

**15. A329 ("before the complete runs with L = 96 were analysed")** should repeat the disclosure of log.md line 388: trial fits at 14:01 and 14:03 with the first minutes of L = 96, m = 0 had been seen.

### Small points

- **16.** A1457: at d = 6, L = 32 (blocks of 5 L^z) the errors are too small by 12-18 % for |n| = 1, 7-10 % for |n|^2 = 2 and about 5 % for |n|^2 = 3, not "no change" for |n|^2 >= 2. Effect on alpha(6): none (section 4).
- **17.** A1538: add the comparison of first and second half at d = 6: chi^2 = 19.9 for 8 sets (p = 0.011), with both signs. At L = 24 the second half is higher in both models (w^2: 2.5 and 2.0 standard errors).
- **18.** A147: gls.py also raises eigenvalues of the correlation matrices below 0.05 to 0.05; this is not mentioned.
- **19.** A555: m = 2 and 3 were run at L = 12 as well.
- **20.** S323 "errors of the lowest modes of up to 5 %": the |n| = 1 modes at L = 32 (5.2 and 5.5 %) are left out by the 5 % rule. With them alpha(6) is the same.
- **21.** S207 "T is only between -0.3 and +0.7" for k <= 0.5 holds for L >= 24. For L >= 32 and 48 the scan (A, section 10b) gives -1.2 to +3.6.
- **22.** S7, S15, S36, README lines 3, 10, 14, status.json: "not yet reviewed" and "no referee has seen it yet" are out of date now.

## 4. Answers and what I computed

**Question 3, values of alpha.** Mine / authors; error in units of the last digits.

| fit | d = 4 | d = 5 | d = 6 |
|---|---|---|---|
| (a) | 0.2440(21) / 0.2441(21) | 0.2015(40) / 0.2006(40) | 0.1850(134) / 0.1871(127) |
| chi^2/ndf of (a) | 843/708 / 794/708 | 378/337 / 366/337 | 30/48 / 36/48 |
| (b2) | 0.2500(91) / 0.2488(92) | 0.2070(192) / 0.2064(191) | 0.1838(315) / 0.1858(311) |
| chi^2/ndf of (b2) | 838/708 / 790/708 | 375/337 / 364/337 | 30/48 / 36/48 |
| (a), pooled correlations as in A147 | 0.2439(21), 807/708 | 0.2004(41), 378/337 | 0.1863(133), 30/48 |
| (b2), pooled correlations | 0.2478(93) | 0.2046(191) | 0.1855(314) |
| (a), free k^w amplitude | 0.2456(33) / 0.2455(34) | 0.2040(88) / 0.2035(88) | 0.1662(573) / 0.1689(595) |
| (b2), slow amplitudes free | 0.2514(102) / 0.2500(103) | 0.2139(300) / 0.2137(294) | 0.123(170) / 0.124(178) |
| (b2), k^w prior 0.3 | 0.2494(112) / 0.2478(112) | 0.2068(194) / 0.2059(192) | 0.1833(330) / 0.1853(326) |
| (b2), k^w free | 0.2486(134) / 0.2464(134) | 0.2063(198) / 0.2050(197) | 0.1671(606) / 0.1694(626) |
| (b2), common amplitude, prior 0.1 | 0.2473(71) / 0.2466(72) | 0.2025(114) / 0.2020(113) | 0.1847(190) / 0.1868(186) |
| (b2), largest size out | 0.2561(139) / 0.2558(138) | 0.1882(217) / 0.1938(217) | 0.1585(357) / 0.1576(355) |
| (b2), m = 1 / m = 0 alone, mine | 0.2640(140) / 0.2398(120) | 0.2207(280) / 0.2054(259) | 0.1765(432) / 0.1831(438) |
| k^(2 - 2 alpha) alone | 0.2528(7) / 0.2528(7) | 0.2074(19) / 0.2073(19) | 0.1961(126) / 0.1975(115) |

All other rows of the tables of sections 5 to 7 were repeated and agree equally well. The differences come from the treatment of the correlation matrices (all below one error; largest for single models at d = 5) and, at d = 6, from the grid of sd (0.03 instead of 0.02).

**Question 3, raw data at d = 6: sound.**
- Files complete, seeds distinct, total lengths as in table 8a. Block means and errors of the npz files reproduced from the raw files; aliasing correction at most 0.1 %.
- Start-up: burn-in 4.8 L^z, correlation times 1.2 to 1.7 L^z for |n| = 1. Dropping 5 or 10 L^z more: (a) 0.1843, 0.1853, (b2) 0.1822, 0.1836.
- Drift: see finding 17. alpha from the first / second half of all runs: (a) 0.183(14) / 0.188(15), (b2) 0.182(32) / 0.187(33).
- Parallel runs: 64 chi^2 tests, smallest p = 0.021. First-look against production runs: p = 0.39, 0.53, 0.74.
- Block length: with blocks of 20 L^z (a) 0.1837(125), (b2) 0.1816(310); with errors enlarged as in finding 16 (a) 0.1850(137), (b2) 0.1838(317).
- Independent simulator, L = 12: p = 0.47 and 0.44.
- Lattice split: in the stored growth tests the modes |n|^2 <= 3 are low at the last time, by 7.8(41) % (m = 0) and 11.3(48) % (m = 1), together 3.0 standard errors before counting the number of tests. I therefore ran the production split against another split in the steady state at L = 16: -0.4(12) % and -2.9(21) % for these modes, +0.02(15) % and -0.03(19) % for all 32. No effect; this could be added to the row S340.
- alpha(6) rests mainly on L = 24 -> 32: only 2 and 5 orbits per model enter at L = 12 and 16. Without L = 24: 0.179(18); without L = 32: 0.160(21).
- The change by L = 32 is 1.75 (a) and 1.63 (b2) standard errors: "1.7" is right.

**Question 2, d = 6.** "alpha(6) <= 1/6 is consistent with the data, and so is the published 0.197(8)" follows: +1.4 errors in form (a), +0.5 in (b2) in my fits. The strength is right if findings 4 and 5 are added.

**Question 4.** The files for d = 4 (14:10, 15:00, 19:04) and d = 6 (19:36, 22:17) were written before the data they predict were complete, and use smaller sizes only. The numbers in the tables agree with them. The reading is right for d = 4 and d = 6; d = 5 see finding 2.

**Question 5.**
- alpha(b) reproduced: 0.2440 + 0.094 b, 0.2015 + 0.114 b, 0.185 + 0.136 b. b for the published values: 0.103(24), 0.266(70), 0.09(11).
- T, own program: d = 4 -0.3 to +0.7 (prior 0.1), 0.0 to +0.2 (free); d = 5 +1.2 to +1.3 and +0.2 to +0.6, tied +1.8 and +1.5; d = 6 -0.1 to +0.1, tied and free +0.5; d = 3 +2.6 to +5.9 and -10.7 to -7.6. Agrees with the table.
- Expected separation of S1 and S2: 0.2 to 1.1 standard errors at d = 4 and 5, below 0.1 at d = 6. So "the data describe both equally well" follows, and it is a statement about missing power. At d = 6 it carries no information.
- "Consistent with alpha <= 1/d" follows, and that values well above 1/d are equally consistent is said clearly (S25, S26, S354).
- Coverage and power by linear propagation, own program: a common slow term of +0.3 shifts form (b2) by -0.020 (d = 5) and -0.040 (d = 6), authors -0.019 and -0.037. If the published values are right with the b they need, the rule says "consistent" with probability 0.99 at d = 4 and 5 (authors 0.97 to 0.99).

**Prior of the k^(2 - 2 alpha) amplitude.** The new argument is right as power counting (finding 12). The number at d = 1 is convincing: an own simulation gives -0.225(1) for m = 1 (L = 256; -0.223(2) at L = 128) and -0.002(2) for m = 0; its interpretation is not (finding 10). Slope responses at d = 3 to 5 and the fourth order of v(u) at d = 3 (ratio 0.094(2), 0.029(2)) reproduced. The consequences for alpha(4) and alpha(5) are stated correctly: with centre -0.2 I get 0.2561(93) and 0.2076(191) with pooled correlations, 0.2585(92) and 0.2100(192) with my own; authors 0.2572(93) and 0.2094(191).

## 5. Not checked

Literature values and wording outside my part (referee B); raw data at d = 4 and 5; full fits at d = 2 and 3 with my own program (only the amplitudes at d = 2 and T at d = 3); the synthetic data themselves (only by linear propagation); skewness and evaporation analyses, so also the column "measured amplitude" of the slow-term table; figures; the slope response at d = 1 and 2; runs with L = 48 (d = 6) and L = 128, 192 (d = 4).

How I worked: everything I wrote is in `<run>/reviews/full_work_A/`, including own short runs at d = 1 and at d = 6, L = 16. Nothing else was changed. Deviations from the rules: the first complete fit took 3 min instead of 2; for about 2 s three processes ran at the same time; a few commands of some seconds ran without `nice`.
