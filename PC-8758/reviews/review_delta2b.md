> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Last short check, part 2: d = 6 with L = 48 and the claim there

Referee with a fresh context. Start 2027-01-01 04:13 UTC; first version of this report 04:27 UTC, numbers and line references checked once more until 04:28 UTC. Reviewed: `<run>/reviews/delta3_frozen` (frozen 04:12:53 UTC), block means `<run>/data/red/d6m*.npz`, raw runs `<run>/data/d6/d6m0_L48_b0.bin`, `b1.bin`. Own programs: `<run>/reviews/delta2b_work/` (`reffit.py` and the scripts that use it). S = line of solution.md, A = line of appendix.md, R = line of README.md in the frozen copy.

## Verdict

**Pass with corrections.** The runs with L = 48 are sound, and all values of alpha(6) are reproduced, most of them within 0.001, the one without a prior on b within 0.0021. The numbers on d = 6 in the text agree with `tables/`; one sentence is out of date, because it belongs to L <= 32 (C6). The other corrections concern omissions. Several of them make d = 6 look a little safer than it is (C1, C5, C8), one is the same omission at d = 5 (C2), and one is a gap in the list of variations (C3).

## Question 5: **keep "none yet"**

The statement for d = 6 would not be a result of the simulations. In the main form (b2) the error is the assumed prior: measured by 1/error^2, 89 % of what this form knows about alpha(6) comes from the prior on b (1242 in total, 140 without this prior). The quoted confidence level therefore follows the chosen width: 0.017, 0.028, 0.048 and 0.085 for the widths 0.15, 0.3, 0.6 and none. The larger lattice, [words removed for the publication: a reference to the run's instructions], does not carry the statement either: without L = 48 form (b2) gives 0.186 +- 0.031 and the same answer, "consistent", and that was rightly not enough for a claim. The size L = 48 exists for one model, with two runs and 26 blocks; the second model stops at the published size, so above L = 32 there is no test with two models. The answer "consistent" says almost nothing about the question: in form (b2) alpha = 1/6 and alpha = 0.197 differ by a likelihood ratio of 1.2, and the rule would say "consistent" with a probability of about 0.73 if alpha(6) were 0.206 and 0.55 if it were 0.22 (average over the prior). At d = 4 and 5 there is at least a conditional result (without a slow term the published values are 4.5 and 3.9 combined errors too high; they need a certain b). At d = 6 there is none: even form (a) lies between the two values, 0.9 errors above 1/6 and 1.8 combined errors below 0.197(8), and the amplitude that 0.197 needs, 0.16 +- 0.09, is less than 2 errors from zero. Finally the stability [words removed for the publication: a reference to the run's instructions] is not there: single correction powers, which the data at d = 6 cannot reject, lie 2.6 and 4.7 errors above 1/6, and with the k^4 term of the other forms still 2.6 and 3.5 for k <= 1.0, with a chi^2 only 1 and 3 higher than form (a) (see C1). Leaving these forms out is justified by the data at d = 2 to 4, not by those at d = 6.

What speaks for "raise", so that the authors can weigh it: the formal conditions of referee B are met (the change by L = 48 is -1.4 and -0.7 of its standard error, and the text says that the error is the prior), and with a k^2 and a k^(2 - 2 alpha) term the verdict "consistent" does not depend on the prior width (0.9 to 0.3 errors above 1/6 for every width from 0 to none). So "raise" would not state something false. It would call an assumption a partial result. Point 6 already reports everything the data show; nothing is lost by "none yet".

The reason is not the lattice size alone. At d = 4 the size exceeds the published one by the same factor 1.5 and for one model only. The difference is that at d = 4 the data restrict b (error of alpha 0.007 without the prior and 0.0064 with it, from the text), and at d = 6 they do not (0.085 against 0.028).

**What would change my answer:** a measurement of b at d = 6. My forecast of the error of (b2): now 0.0284; with m = 1 at L = 48 as accurate as m = 0 0.027; with both models at L = 48 and 16 times the length 0.021; with a common b known to 0.07 0.013 (then 1/6 and 0.197 are 2.3 errors apart). More runs at L = 48 do not help.

**What is wrong with `an/edit_claim6.py`** (in case the claim is raised later):

1. "Partial result for d = 4, 5 and 6" puts d = 6 under the next sentence, "The result is which correction decides the question and how large it would have to be". This is not true at d = 6 (b = 0.16 +- 0.09).
2. "stayed 'none yet' until the runs with L = 48" (README, status.json) says that these runs changed the evidence. In form (b2) they changed the error from 0.031 to 0.028.
3. The new sentences do not say "within form (b2)" and do not name the single powers (2.6 and 4.7 errors, C1), nor that L = 48 means one model and two runs. The published excess (3.8 of its errors above 1/6) is not given; the statement gives it only for d = 4 and 5.
4. S464 ("At d = 6 this only repeats the prior on the slow term") stays and then contradicts the claim. The headline of status.json would claim d = 6 without giving its value.

## Corrections

**C1 (necessary). S434 and S61.** The single powers with a k^4 term are quoted only for k <= 0.8. The table at A580 has 0.1870(78), +2.6, and 0.2063(113), +3.5, for k <= 1.0, with chi^2 168 and 170 against 167 for 165 degrees of freedom (my fits: 0.1869(78), 0.2063(113)). S434: "With this k^4 term the two slower powers lie 1.4 and 1.9 errors above 1/6 for k <= 0.8, but 2.6 and 3.5 for k <= 1.0, with a chi^2 at most 3 higher than that of form (a)". S61, at the end: "The data at d = 6 do not exclude them by chi^2, also not with a k^4 term in addition (1.4 to 3.5 errors above 1/6)."

**C2 (necessary). The same omission at d = 5: S45, S393, R40, status.json line 26.** "1.0 and 2.4" holds for k <= 0.8. For k <= 1 it is 1.2 and 3.7 with chi^2 0 and 2 higher (A577; my fits: 0.2033(26), 0.2134(37), chi^2 406 and 408 against 406). Text: "falls from 3.9 and 9.7 errors to 1.0 and 2.4 (for k <= 1: 1.2 and 3.7)".

**C3 (necessary). A1893.** "The table lists every fit with a k^2 term in the tables of this work": the fits to the models with weak evaporation are missing and are not named among the exclusions. `tables/evtab.txt`, `headline_ev.json`: d = 4 form (a) 0.2712(46) and 0.2986(49), +4.6 and +9.9; form (b2) for p- = 1/32 0.3248(182), +4.1; fast terms free 0.3004(165) and 0.3121(175), +3.1 and +3.5; d = 5 form (a) 0.2414(87), +4.8. Add to the sentence "Left out are": "the fits to the models with weak evaporation (up to 4.1 errors above 1/4 in form (b2); main text, section 4), which these forms do not describe,".

**C4 (recommended). S59 and S429.** "At least 0.82" is not a lower bound. It is the average over the prior with independent amplitudes in the two models. It is 0.76 if the amplitude is common to both models, 0.2 for b = -0.3, and 1.00 for b = 0.16, which these data require if 0.197 is right. S46 quotes for d = 4 and 5 only the second kind of number (0.92 to 0.99); the average there is 0.923 and 0.625 (A1845). Text for S59: "the rule would give the same answer with a probability of 0.8 on average over the prior of the slow term, and of 1.00 for the amplitude that these data then require." Add to S46: "(on average over the prior 0.92 and 0.62)".

**C5 (recommended). A1985.** "At d = 4 and 5, without the set, form (b2) gives 0.2588 and 0.2107" leaves out d = 6, where the change is largest. Add: "at d = 6 form (b2) gives 0.1859 and form (a) 0.1871; this change of form (a), 0.012, is larger than its error with all data, 0.009". The sentence before ("All these changes are smaller than the errors") does not hold for this row of the table.

**C6 (necessary). S453.** "changes alpha(6) by at most 0.002" belongs to L <= 32. Add: "(L <= 32; for the runs with L = 48 up to 0.004 in form (b2) and 0.005 in form (a), appendix, section 12)".

**C7 (recommended). A1935.** The closing paragraph speaks of d = 4 and 5 only. Add: "At d = 6 form (a) with a fixed slow term b = 0.1 lies 2.2 to 2.4 errors above 1/6, and k^2 alone with L <= 32 2.1."

**C8 (recommended). S428.** "the largest excess is 1.8 errors, 0.1767 +- 0.0055 with the k^2 term as the only isotropic correction and the simplest cubic one": for k <= 0.8. For k <= 1.0 I find 0.1746 +- 0.0026 for the same form, 3.1 errors above 1/6, but with chi^2 = 200 for 165 (p = 0.03). Say "(k <= 0.8)", and give the other window after checking it with `gls.py`.

**C9 (recommended). A876.** Two saved forecasts are named, the outcome of one is given. The other (`tables/d6_pred48.txt`, L = 24 to 48, m = 0): forecast 0.1433(43) in form (a), 0.1429(46) in form (b2), measured 0.1364(34), lower by 1.3 and 1.1 combined errors. Add this sentence, and that in the table of effective exponents forecast and measurement share the data at L = 32 (this is said only for the first test).

**C10 (small).**
- S61: "lie higher: k^2 alone 1.4". k^2 alone gives 0.174, less than form (a) and (b2). Write "lie more errors above 1/6".
- S464: "so no form excludes it" -> "so neither of these two forms excludes it". k^2 alone with the two higher cubic terms gives 0.1705(46) (`headline_d6.json`), 2.9 combined errors below 0.197(8).
- S470: "At the sizes reached there is no excess that could shrink" -> "In this observable there is no excess at the sizes reached". Single modes near a diagonal reach 0.235(6) at d = 5, and the width of m = 1 has 0.2004(48) (S150 and the table after S151). R26 is worded correctly.
- S473: the posing paper uses its second reading only above four dimensions and says itself that 7/(4d + 10) lies 6 % above the stationary value at d = 4. Add "(the paper applies this reading only to d > 4)".
- S488: "small enough to tell the two apart": 3.3 errors, but 2.5 if the error of the published value is included.
- S328: give chi^2 with 0.2694 +- 0.0063 (2656 for 2299 degrees of freedom), because the rule speaks of acceptable variations.

## Answers to the other questions

1. **Runs: nothing wrong found.** Length 49.0 and 47.1 L^z, 4.75 L^z discarded, 26 blocks. The two runs agree: chi^2 = 38 for the 32 modes with |n|^2 <= 16 (p = 0.21, with correlations); for the other 41 modes, which are not in the fit, the differences are a little large (rms 1.27). Relative errors do not depend on the block length between 1.6 and 12 L^z (|n|^2 = 2: 3.7 to 5.1 %). The first sixth of both runs is low (|n| = 1: -34 % and -28 %; w^2: -3.5 % and -2.2 %), but so is the last sixth (-28 % and -35 %); this is scatter and no slow start. Leaving out 10 % more changes (a) by +0.0014 and (b2) by +0.0036. The form factor for 3-site blocks in `rsos.c` line 325 is right; the aliasing correction of the modes in the fit is at most 0.03 %, their errors are 0.17 % or more.
2. **alpha(6), own code** (marginal covariance, restricted likelihood, finer grid for the width of d_n):

| data | (a) | (b2) | text |
|---|---|---|---|
| all | 0.1753(92), chi^2 90/97 | 0.1769(284) | 0.1753(91), 0.1767(284) |
| without L = 48 | 0.1871(130) | 0.1859(313) | 0.1871(127), 0.1859(311) |
| L <= 24 | 0.1589(204) | 0.1577(355) | 0.1590(204), 0.1577(355) |
| errors of L = 48 times 1.3 | 0.1768(99) | 0.1785(291) | 0.1771(100), 0.1783(292) |
| each run with L = 48 alone | 0.1747(103), 0.1805(104) | 0.1773(296), 0.1766(296) | the same within 0.0001 |

   The rows of the table in section 7 that I repeated agree within 0.0012, without the prior on b within 0.0021; the single powers agree within 0.0002. Other treatments of the correlations give (b2) 0.176 to 0.179 and (a) 0.171 to 0.176. Synthetic data with the real design (60 sets per case): no bias; (b2) has scatter 0.013 and quotes 0.028.
3. **Forecast:** saved before the runs (files 22:17, start of the runs 01:35:35 and 01:47:55 in `jobs.log`), quoted correctly, "lower by 1.3 to 1.5 combined errors" is right; see C9.
4. **Sentences:** I compared the d = 6 sentences of the statement, sections 3, 7 and 9, appendix 8 and 12, README and status.json with `tables/` and my fits. Numbers agree; changes of the text: C1, C4 to C10.
6. **Posing paper:** summarised correctly (lines 413 to 455 of main.tex, mainly the subsection on the two readings). Distances of 7/(4d + 10): 1.9, 1.4, 1.0 and 14.8, 8.2, 3.4: right. Forecast for L = 96 at d = 5 with my code: error 0.0191 now, 0.0133 then, 0.032 = 2.4 errors; cost 32.6 h from the table in plan.md: right. Two wordings: C10.
7. **New tables:** right (own values for the d = 6 rows except "blocks of 4.0 L^z" and "errors times 1.6"; all within 0.0004), read fairly except C5 and C7.
8. **(i)** The sentences agree with the tables, except C2. I reproduced the values for all modes without the two higher cubic terms; I did not repeat those with them (2.2 and 1.6 errors) or those in the windows k <= 0.6 and 0.5. **(ii)** A search of all tables and headline files for alpha at least 1.7 errors above 1/d found no further fit with a k^2 term except those with evaporation (C3). **(iii)** Own fits at d = 4 with all modes: 0.2604(61) and 0.2606(62), 1.7 errors; with the prior centre -0.2 0.2692(61) and 0.2694(63), 3.1 errors, with the same chi^2 as in `combo4.txt`. Reported fairly. The rule is applied correctly: form (a), for which it was fixed, lies 2.6 errors below 1/4, so "alpha(4) > 1/4" is not allowed.

## Not checked, and limits of this check

- Not checked: the simulation code beyond the form factor, the lattice splits, the regression behind the aliasing correction, `fcjoint.py` itself, the tables for d = 4 and 5 in `topcheck` and `lmaxdep` (only the arithmetic of the sentences), the synthetic tables of the authors, the literature search, the skewness analysis, the d = 2 and 3 tests, references other than the posing paper, all figures.
- My fit is not fully blind: I read `gls.py` before I wrote my program. The program imports nothing of it and uses a different algorithm, but the recipe for the correlation matrix (class averages, 150 blocks) is the authors'.
- Breach of the rules: one of my scans ran for about 3 minutes with about 15 threads, because `OMP_NUM_THREADS=1` was not set in that call. I stopped it at 04:18 UTC and repeated it with one thread. No file outside my folder was touched, except this report.
