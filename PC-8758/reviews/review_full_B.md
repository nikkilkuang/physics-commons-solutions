> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Full review, Referee B: statement and text

Questions 1, 2, 6, 7, 8 and 9 of `reviews/brief_full.md`. Reviewed: the frozen copy `<run>/reviews/full_frozen` (22:22 UTC, 2026-12-31). Start 22:22 UTC, end 22:44 UTC. "sol" = solution.md, "app" = appendix.md, numbers = lines of the frozen files. Numbers in brackets are errors of the last digits. Own programs: `<run>/reviews/full_work_B/` (without project code, except `k107win.py` for B5 and `chi2cause*.py` for O10, which call the project's fit module).

I finished the analysis behind B1 to B5 at 22:30 UTC and read the earlier reviews after that. The window table in B5 and the findings O10, O16, O20 and O22 came later, with the earlier reviews known. In the folder of Referee A I saw the file names but opened no file.

## 1. Verdict

| d | claim | wording |
|---|---|---|
| 4 | **"partial result": pass** | **pass with corrections** (B1, B3, B4, B5) |
| 5 | **"partial result": pass** | **pass with corrections** (B1 to B5). The size advantage and the condition behind "consistent" are described too favourably |
| 6 | **"none yet" is right. I do not agree to extend "partial result" to d = 6 with L <= 32** | point 6 is right in both halves, but leaves out what the error consists of (O1) |

The claim line can stay as it is once B1 to B5 are corrected. Of the other findings O1, O10, O13 and O22 matter most; they should go in with the same edit.

**"Full solution" would be wrong**, for three reasons:
1. [words removed for the publication: a reference to the run's instructions] Lattices substantially larger than the published ones are reached only at d = 5, and only against the value in question. It is not met at d = 4 (L <= 96 against 128, and fewer statistics) or at d = 6 (32 against 32; the statistics of the published runs are not known).
2. No dimension is decided. If the published values were right, the rule would still say "consistent" with probability 0.97 to 0.99 (d = 4, 5) and at least 0.85 (d = 6).
3. The fits are not stable against the form of the corrections. The form fixed in advance failed at d = 3, and at d = 5 and 6 "consistent" needs the k^2 term (B5).

[words removed for the publication: a reference to the run's instructions] The claim line says so ("The data do not decide ..."), and this sentence must stay. "Negative result" would be wrong, because nothing is excluded. "None yet" would be too weak for d = 4 and 5: there are new stationary data, a second model, a check against the published widths, upper limits, and the size of the slow term that would decide the question.

**When d = 6 could be raised:** with L = 48 in the fit the sizes would exceed the published ones by a factor of 1.5, so far for one model only. I would then ask that alpha(6) does not move by much more than one standard error of such a change, and that the text says that the error is mostly the prior.

## 2. Blocking findings

All five are changes of text or tables. None needs a new run or a new fit.

### B1. "A value above 1/d can only come from the extrapolation" is wrong for the published observable (sol 9; also sol 100, 102; app 270)

The sentence "All local exponents measured directly between neighbouring sizes lie below 1/d" holds only for the low modes *averaged over directions*. In the same data:

- **The width of m = 1 at d = 4**, the observable behind 0.2537(8): 0.2517(17) for L = 32 to 64, 0.2595(47) for 48 to 64, 0.2544(41) for 48 to 96, 0.2509(74) for 64 to 96. All four are above 1/4, by 0.1 to 2.0 errors. The published fit itself gives 0.2507 for 32 to 64 and 0.2523 for 64 to 128. So with this observable the published excess does not come from the extrapolation alone.
- **Single modes of m = 1 with k <= 0.8.** At d = 4, 76 of 273 local exponents lie above 1/4, 49 of them by more than 2 errors, for example mode (4,4,4,3) with 0.2740(37) for L = 64 to 96. At d = 5, 45 of 130 lie above 1/5, 22 of them by more than 2 errors, for example (3,3,2,2,2) with 0.2349(62) for 48 to 64. The appendix lists such modes itself (app 228, 449, 451).

The live text of 22:28 now says "averaged over directions". That repairs the first half of the sentence, not the conclusion after "so".

Suggested for sol 9: "The local exponents of the low Fourier modes, averaged over directions so that the cubic terms cancel, lie below 1/d and rise towards small k (figure in section 3). For these averages a value above 1/d can only come from the extrapolation to infinite size. Other observables differ: single modes along diagonals reach 0.274(4) at d = 4 and 0.235(6) at d = 5, and the width of the restricted solid-on-solid model, the observable behind 0.2537(8), has 0.2517(17) between L = 32 and 64 and 0.2544(41) between 48 and 96."
Sol 100, 102 and app 270: "all direction-averaged local exponents of the low modes". (The width values are mine, `locw.py` and `wcheck.py`. Their block errors are reliable: neighbouring blocks have correlations below 0.1, and merging blocks by 2 or 4 does not change the errors. Please confirm them with your own program before you print them.)

### B2. The published sizes at d = 5 are wrong (sol 14, 257; README 9; app 17, 400)

- The table gives "L <= 64 (32)". App 17 and 400 say that arXiv:0907.3297 does not state for which sizes the saturated width was measured. It does (lines 367 to 369 and 500 to 506 of the text file): "The finite size scaling was done for systems of linear sizes in between Lmax (discussed earlier) and Lmin, which was 2^6 for 2d, 2^5 for 3d, 2^4 for 4d and 2^3 for 5d", with Lmax = 2^15, 2^10, 2^8, 2^6.
- So the value 0.22(1), which stands in the same row of the table, rests on stationary widths for **L = 8 to 64**. The paper names an exception for d = 4 (no saturation above L = 128) and none for d = 5. One doubt remains: at d = 2 the paper uses only L = 64 to 4096, although its Lmax there is 32768.
- At d = 5 the lattices here are therefore larger than those of the polymer, but not larger than the largest published ones. The statistics here are probably much higher: 162 and 477 L^z at L = 64, while one realization there took "a couple of weeks" and covered at most about 3 L^z.

Suggested: sol 14 and README 9: "L <= 64 (32 for 0.232(7); 8 to 64 for 0.22(1))". Sol 257: add "The widths behind 0.22(1) (arXiv:0907.3297) cover L = 8 to 64." App 17 and 400: replace the remark by "(saturated widths for L = 8 to 64 at d = 5 and 16 to 128 at d = 4)".

### B3. The fit without both priors was computed but is reported nowhere (sol 23)

Sol 23 removes one prior at a time and concludes "so the conclusions do not depend on it". The fit with both removed (`k05_bothfree` in tables/headline_d4.json, d5, d6; computed 21:31 to 22:17 UTC) is in no text. Log 870 names the key without the result:

| d | alpha, (b2) without both priors | its upper limit | upper limit quoted for (b2) |
|---|---|---|---|
| 4 | 0.248 +- 0.026 | 0.291 | 0.264 |
| 5 | 0.236 +- 0.089 | 0.382 | 0.238 |
| 6 | 0.7 +- 1.6 | none | 0.237 |

"Consistent" and "neither confirmed nor excluded" survive. The limits do not: at d = 5 and 6 they come from the priors.

Suggested for the end of sol 23: "... (upper limits 0.269 and 0.237). Removing either prior alone therefore leaves the conclusions unchanged. With both removed the data hardly restrict alpha: 0.248 +- 0.026 at d = 4, 0.24 +- 0.09 at d = 5, no result at d = 6." Add the row to the tables of sections 5 to 7.

### B4. An approach that failed its own test is used as support (sol 194)

"The same picture follows without assuming a form of the slow term: ... alpha(4) is 0.253 to 0.255 and alpha(5) 0.210 to 0.212 ... (appendix, section 9h)". The title of that section is "this approach failed its test", and it says: "By the rule fixed before the runs the approach is not used for any statement." The main text does not mention this. The fits behind the numbers have chi^2/ndf up to 99/12, and the values from the two models differ by up to 0.0275.

Suggested: delete the paragraph, or write "An estimate that transfers the measured correction curves from one dimension to another failed its test at d = 3 and is not used (appendix, section 9h)."

### B5. "Consistent" at d = 5 and 6 rests on the k^2 term, and the Statement does not say what happens without it (sol 25, 36)

- The words "that contain the k^2 term" name the condition but not its consequence. The first version of point 1 still said that fits with one correction power lie above 1/d. The fourth review asked to add by how much. Since then the sentence is gone. Sections 5 to 7 and the README give values for k^(2 - 2 alpha) and for a free power.
- The strongest case is missing in the whole main text. With the exponent 1.07, published for the width of the restricted solid-on-solid model at d = 5 (arXiv:cond-mat/0105158), the data give **alpha(5) = 0.2252(26)**, 9.7 errors above 1/5 and near 0.232(7), with chi^2 = 383/337 (p = 0.04). It stands only in app 504. Log 410 had noted "near the published 0.232(7)".
- There is a good answer, and the text does not give it either. I repeated the fit in other windows (`k107win.py`; width of d_n as in form (a); in brackets chi^2 minus that of form (a)):

| d | window | form (a) | k^1.07 alone | k^(2 - 2 alpha) alone |
|---|---|---|---|---|
| 5 | k <= 1.0 | 0.1994(34) | 0.2365(18) (+170) | 0.2124(12) (+19) |
| 5 | k <= 0.8 | 0.2006(40) | 0.2252(26) (+17) | 0.2073(19) (0) |
| 5 | k <= 0.65 | 0.1983(45) | 0.2146(40) (0) | 0.2024(29) (+1) |
| 5 | k <= 0.5 | 0.1997(54) | 0.2123(80) (+2) | 0.2036(58) (0) |
| 6 | k <= 0.8 | 0.1871(127) | 0.2225(159) (+2) | 0.1975(115) (0) |
| 6 | k <= 0.65 | 0.1769(192) | 0.1962(310) (0) | 0.1817(218) (0) |
| 4 | k <= 0.8 | 0.2441(21) | 0.2659(8) (+318) | 0.2528(7) (+34) |
| 4 | k <= 0.5 | 0.2431(23) | 0.2514(18) (+9) | 0.2459(14) (+0.5) |

- At d = 4 and 5 the values of the single powers fall when the window shrinks, those of form (a) do not. So leaving them out is justified there. At d = 6 the errors are too large to see a trend. But at d = 5 and k <= 0.65 the power 1.07 fits as well as form (a) and lies 3.7 errors above 1/5. At d = 5 and 6 the data alone do not decide between the forms. This is the one variation that would change the conclusion.

Suggested after "... that contain the k^2 term": "Fits with one correction power and no separate k^2 term give larger values: at d = 5 0.2073(19) for k^(2 - 2 alpha) with the same chi^2, and 0.2252(26) for the published exponent 1.07 with chi^2 larger by 17. These values fall when the window shrinks (0.204(6) and 0.212(8) for k <= 0.5), those of form (a) do not, so they are not used. At d = 5 the data alone do not exclude them." Add the k^1.07 column to the window tables of sections 5 to 7.

## 3. Other findings

### Statement and conclusions: too strong or incomplete

**O1. Point 6, d = 6 (sol 36, 320 to 325).** Suggested text: "**d = 6: the data do not decide, and no claim is made.** Form (b2) gives 0.186 +- 0.031 (0.6 errors above 1/6, upper limit 0.237), form (a) 0.187 +- 0.013 (1.6 errors above). By the rule of section 3 alpha(6) <= 1/6 is consistent with the data, and so is the published 0.197(8), which is 0.3 and 0.7 combined errors higher. This says little, because the rule would give the same answer with a probability of at least 0.85 if the published value were right. The error 0.031 is the prior width of the slow term translated into alpha (0.029) and the error of form (a); the data contain no information on b (error 0.18 without this prior, 0.063 without the prior on the k^(2 - 2 alpha) term). Fits with one fixed correction power lie 2.1 to 3.5 errors above 1/6 for k <= 0.8 and about one error for k <= 0.65, with nearly the same chi^2. The value rose by 1.7 standard errors when L = 32 was added. The sizes equal the published ones [words removed for the publication: a reference to the run's instructions]." After the two reports the words "not yet reviewed" and "no referee has seen it yet" must be changed (sol 15, 36; README 10, 14).

**O2. Claim line (sol 7).** Say next to the claim: "Lattices larger than those behind the published value were reached only at d = 5 (64 against 32)." The remark for d = 4 now stands ten lines below.

**O3. The limits are one-sided, and no text says so** (sol 25, 36, 216, 259, 299, 354; README 12). They are alpha + 1.645 errors. Write "one-sided 95 % upper limits". The two-sided 95 % intervals of (b2) are 0.231 to 0.267, 0.169 to 0.244 and 0.125 to 0.247.

**O4. "The data describe both equally well" (sol 26, 206).** True, but the comparison could not have decided: by the last column of its own table the two explanations are at most 1.1 standard errors apart at d = 4 to 6. Add this in both places.

**O5. "Four to six times as large" (sol 30, 192).** The ratio refers to 0.071(40) and 0.048(69), which the Statement does not quote. With the values it quotes (0.079, 0.033) a reader gets 3.5 and 8.4. The difference is only 2.5 and 2.3 combined errors; say so. The value 0.202 +- 0.011 is the row with *one common* amplitude for both models. It was added at 21:02 UTC, after the data had been seen; this is said only for d = 6 (sol 318). Say both in point 3.

**O6. "At d = 2, where the known alpha needs no slow term" (sol 34, 155, 356; app 1137, 1544).** True for the first reference only. The second one, 0.3889(3), needs b = 0.09(3). Write "where the first of the two reference values needs none".

**O7. "No significant slow term" at d = 3 (sol 33, 174).** The quoted 1.4 standard errors is one of many variants: 0.1 (fast exponent 1.2), 2.2 (blocks >= 6), 2.4 (seven models), 3.6 (fast exponent 1.6). Add "(0.1 to 3.6 in the variations, depending mostly on the exponent of the fast term)".

**O8. "This procedure has systematic errors of 0.004 or more" (sol 120).** The data show this for *at least one* of the two models. It may be m = 0 alone, which the published analysis did not use. As written it is too strong against the published value. Write "so for at least one of the two models this procedure is wrong by 0.004 or more at these sizes; for m = 1 this is not shown".

**O9. "Slow terms of very different size in the five dimensions" (sol 208).** Not supported. For d = 3 to 6 one common b = 0.13(2) fits the needed amplitudes with chi^2 = 6.2 for 3 degrees of freedom (p = 0.10). Amplitudes need not be equal in different dimensions anyway. Delete the sentence.

**O10. The column "change of chi^2" in the central table shows a preference that does not exist (sol 178 to 184, text in 188).** The table has -12 at d = 4 and -7 at d = 6 for b = 0.3, and -7 at d = 3 for b = 0.1 and 0.2. A reader takes this for a preference of about 3 standard errors for a slow term, against the text ("small changes of chi^2"). I repeated the fits with the project's module (`chi2cause2.py`) and found two causes:
- For d = 3 to 5 the exponent w = 2 - 2 alpha moves with b (at d = 4 from 1.51 to 1.46). This lowers chi^2, not the slow term.
- At d = 6 the -7 is one step of the grid for the width of d_n (0.02 to 0.03).

With w and the width held at their values for b = 0 (as in the column "the same w in both" of the direct comparison) the changes are:

| d | b = 0.05 | 0.1 | 0.2 | 0.3 |
|---|---|---|---|---|
| 2 | +1.2 | +4.3 | +16.0 | +35.1 |
| 3 | -1.4 | -0.9 | +5.7 | +19.6 |
| 4 | -0.3 | -0.2 | +1.5 | +4.8 |
| 5 | -0.1 | -0.1 | +0.1 | +0.6 |
| 6 | 0.0 | +0.1 | +0.1 | +0.2 |

alpha changes by at most 0.0006. Use these numbers. They support the text: at d = 4 to 6 the powers hardly restrict b. This should go in with the blocking corrections, because the table is the basis of point 3 of the Statement.

**O11. "In every row ... at most 1.6 errors" (sol 320).** Right for the table. The variation |n| >= 2.4 gives 0.2052(189), 2.04 errors (app 640, 653). Mention it.

### Statement: too weak

**O12. Point 2 compares unlike errors (sol 26).** "More than ten times ... the published one" compares an error that contains the freedom of the slow term with published errors that hold within one assumed form (said for d = 4 in sol 253). Within one form the errors here are 0.0021 and 0.0040, the latter smaller than the published 0.007. Add: "The published errors hold within one form of the corrections; within form (a) the errors here are 0.0021 and 0.0040."

**O13. Point 5, last item (sol 35).** "So its error is not proved to be large enough for every model of the class" is too weak. For the models with evaporation the error of (b2) *is* too small, if they belong to the class: 6 errors at d = 2 (0.4086(34) against 0.3869), 6 at d = 3 (0.3527(66) against 0.3135), 4 at d = 4 (0.325(18) against 0.2488(92)). Write this, and then: "Whether it is large enough for the two models used here is not proved."

**O22. The published values that support form (a) at d = 3 are left out (sol 119; also the lists "For S1" and "For S2" in app 1134 to 1142).** Sol 119 says "published values from three groups and different methods agree with each other". Two others do not: 0.308(2) (restricted solid-on-solid model, 1993, quoted in arXiv:0907.3297) and 0.29(1) (d-mers, stationary widths, arXiv:0907.3297). They lie 2.2 and 2.3 combined errors below 0.3135(15), and they agree with form (a) (1.3 and 1.5 combined errors from 0.3052(9)). They stand only in the table app 1337, 1338. The test failed by its own criterion, and that stays. But this failure is the reason for the change to form (b2), so the reader must know that the literature at d = 3 is divided. Add to sol 120: "Two further published values, 0.308(2) and 0.29(1), lie lower and agree with form (a)."

### Literature (question 6)

**O14. Conversions are presented as quoted values (sol 14, 50, 52, 110; README 9).** 0.206(8) and 0.198(16) are not in arXiv:0907.3297. They are 2 beta/(1 + beta) with beta = 0.115(5) and 0.11(1). The appendix and the figure mark this, the main text does not. 0.3889(3) comes from *one* beta = 0.2414(2), not from "growth exponents". The rules of the task on quoted numbers make this mark necessary. Converted in the same way, beta = 0.15(1) of arXiv:0907.3297 at d = 4 gives 0.261(15), which is missing in the "full list" (app 11.0).

**O15. The values called independent share data (sol 15, 50, 321; README 10; app 1358 "two independent values").** The averages of arXiv:2212.03847 (Table I) contain the growth exponent of the same polymer paper that gives 0.232(7) and 0.197(8) (reference [32] there): 0.130(6) as one of five values at d = 5, 0.110(7) as one of four at d = 6. At d = 5 the d-mer value 0.115(5) is in the average, too. Write "0.197(8) (stationary value; the same number from an average of growth exponents that includes the same polymer study)", and delete "independent" in app 1358.

**O16. arXiv:1210.2512 prints two results.** Table II has 0.2537(8) with omega = 1.11(9), the text below Eq. (5) has 0.2532(5) with omega = 1.14(5), and the caption of Fig. 3 has 0.2538. No text here mentions the second one. Add it at sol 46 or 253: it shows how the published error depends on the analysis.

**O17. Sources read only as an abstract.** doi:10.1103/PhysRevE.111.014147 (sol 114) is not marked in the main text; README and appendix mark it. Name it in sol 369. The origin of the bound (Gomes-Filho et al., Entropy 26, 260, arXiv:2402.15576) is cited only in the README; cite it in section 1.

**O18. "The full list is in the appendix" (sol 52).** Two studies of d = 4 found in the search could not be read and are not mentioned: doi:10.1103/PhysRevE.88.034102 (restricted solid-on-solid model in 4 + 1 dimensions) and doi:10.1103/PhysRevE.94.062149 (zero-temperature polymer in 4 + 1 dimensions). Say so; both concern exactly this question.

### Text against tables (question 7)

**O19.** Sol 323: "up to 5 %" -> "up to 5.5 %" (5.52 and 5.17 % in the table of the data). Sol 342: "at d = 6 60 to 93 %" -> "60 to 95 %" (tables/synth3_d6.txt, row without a slow term, which the range for d = 5 includes).

**O20.** The free single power at d = 6 has two values: 0.189(19) with exponent 1.9(8) in sol 325 (minimum of chi^2) and 0.242(47) with exponent 1.1(6) in app 670 (average over the likelihood). The main text quotes the lower one. Give both, or say that the exponent is not fixed by the data.

**O21.** Two variations of (b2) that Amendment 9 promises "for every dimension" are in no text, although they were computed: one smaller size added (0.2490(86), 0.2019(190), 0.1816(312)) and one common amplitude with prior width 0.3 (0.2488(97), 0.2064(224), 0.1843(415)). Both are harmless. App 543 says that all variations are in solution.md. Add the rows.

### Reader (question 8)

A KPZ physicist can follow the line of argument. Without the appendix he fails at these places:

1. "Models without evaporation" and "weak evaporation" are used in sol 33 to 35, but explained only in sol 124. Add one clause in point 5: "(rare removal of particles, probability 1/32 or 1/64)".
2. The skewness calibration (sol 33, 164) is hard to follow. In the Statement one sentence is enough: what is measured and what it is compared with.
3. "Fast terms" (sol 126 and later) is not defined. Suggested: "the terms k^2, k^4 and k^(2 - 2 alpha)".
4. "The two higher cubic terms" (sol 172, 196, 238, 250) are defined only in the appendix (K4^2 k^(2 omega) and K6 k^4).
5. The exponent w is used in sol 198 to 207 and explained in sol 344. The same letter stands for the width.
6. Sol 84 to 86: s_n, i2, i4, iw, cw, c4, g_m and d_n are not explained at the formula.
7. Sol 253: "16 degrees of freedom" cannot be understood from the formula for w^2. The published fit uses three moments with 8 parameters; say so.
8. The start-up time that was discarded (5 L^z) and the run lengths at the largest sizes are missing. One line per dimension is enough.
9. Section 1 does not say where the bound comes from (O17).
10. Internal vocabulary: [milestone label removed] (sol 68, 341), "Amendment 9" and clock times (sol 318), "protocol".
11. The Statement has about 30 lines with many numbers. Five lines at the top would help: the question, the data, the two results with their condition, and what is missing.

## 4. The Statement, sentence by sentence (question 1)

| sentence (line) | decision |
|---|---|
| claim line (7) | right; add the size condition (O2) |
| "In short", first sentence (9) | right only "if a slow correction is allowed"; add this |
| "In short", local exponents (9) | **wrong as written** (B1) |
| table (13 to 15) | alpha values and errors agree with the tables; size at d = 5 **wrong** (B2); conversions and "two sources" (O14, O15) |
| note below the table (17) | right |
| definition of the forms (23) | right; last clause holds for one prior at a time (**B3**) |
| 1: rule; -0.1 and 0.3; 0.264 and 0.238; 0.45 and 0.63; 0.287 and 0.262 (25) | right; one-sided (O3) |
| 1: "all windows and forms ... that contain the k^2 term" (25) | right but incomplete (**B5**) |
| 1: probability 0.97 to 0.99 (25) | right (app section 12: 0.991 and 0.994) |
| 2: 0.5 and 1.3 errors; ten and three times; likelihood ratio (26) | numbers right; O4, O12 |
| 3: 2.4 / 2.5, 4.2 / 3.9, b = 0.105(25) / 0.277(71), 2.9 errors (28, 29) | right |
| 3: four to six times; 0.202(11) (30) | O5 |
| 4: test at d = 3 and d = 2, origin of (b2) (31) | right and well said; that other published values at d = 3 agree with form (a) is missing (O22) |
| 5: b = 0.079(55), 0.033(104); 0.2478(66), 0.2485(74) (33) | numbers right; O7 |
| 5: evidence with evaporation (34) | right for one of two references at d = 2 (O6) |
| 5: failure of (b2) with evaporation (35) | too weak (O13) |
| 6: d = 6 (36) | right in both halves; incomplete (O1) |
| "does not prove the bound. No statement alpha(d) > 1/d ..." (38) | right by the decision rule |

## 5. What I checked

- **Local exponents** of the width and of all single modes with k <= 0.8 from the block means (`locw.py`, `locmodes.py`). My width exponent of m = 1 for L = 16 to 32, 0.2468(5), agrees with the published fit (0.2472). For m = 0 all width exponents lie below 1/d (d = 4: 0.190 to 0.213; d = 5: 0.138 to 0.161). At d = 6 the width of m = 1 gives 0.161(4), 0.170(5) and 0.182(15).
- **Runs with the project's fit module:** the table "What a slow term would do to alpha" (all values reproduced; cause of the chi^2 column, O10) and single powers in several windows (B5; the values of the project's tables are reproduced).
- **Arithmetic** behind the sentences of the Statement and of section 4 (`numchk.py`, `commonb.py`): distances, limits, probabilities, needed amplitudes, conversion of growth exponents, likelihood ratios. All right except where listed above. The prior of b alone gives an error of alpha of 0.0195, 0.0240 and 0.0290 at d = 4, 5 and 6; the quoted (b2) errors are 0.0092, 0.0191 and 0.0311. So the data limit b at d = 4, little at d = 5, not at all at d = 6.
- **Text against tables:** all tables of sections 4 to 7 and the hand-typed numbers I could trace, against tables/ and the json files. Exceptions: O19, O20.
- **Literature:** every quoted number against the text files of 1210.2512, 2611.26166, cond-mat/0105158, cond-mat/0005105, 0907.3297, 1603.08457, 1611.08445, and also 2212.03847 and 1107.2289. Values agree. Exceptions: B2, O14 to O16.
- **Computed variations** (46 entries per dimension in headline_d4/5/6.json) against the texts: B3, O21.
- **Rules of task.md:** no invented source found. O14 and O17 are the places where the rule on quoted numbers and opened sources needs a mark.
- **Figures** fig_alpha and fig_local agree with the text.

**Earlier reviews.** B2, B3 and B4 are not in them, and the sentence of B1 was written after the last one. B4 stood already in the versions of the second and third look; only its numbers were corrected there. B5 continues a request of R4. O13 goes one step beyond R4b, O1. I found no contradiction to their results.

## 6. What I did not check

- No own fit program. Apart from B5 and O10, where I ran the project's module, all fit results are read from the tables (Referee A).
- The raw data of d = 6, the dates and origin of the forecasts, the likelihood code of `s1s2.py`, and the new argument on the prior of the k^(2 - 2 alpha) term (Referee A). I checked only that the text quotes its tables correctly.
- The simulation programs; appendix sections 9a, 9b, 9e and 9f in detail; the other figures.
- Fig. 4 of arXiv:0907.3297. Only the text was read, so whether L = 64 is among its plotted points at d = 5 rests on the sentence quoted in B2.
- The search for newer literature (no network access).
- The live files after the freeze, except for the first 40 lines of solution.md.
