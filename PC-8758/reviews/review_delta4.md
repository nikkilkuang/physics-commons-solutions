> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Review of the last additions (delta 4), fresh-context referee

Start 06:13:31 UTC, 1 January 2027; this version written 06:18:06 UTC.

**Verdict: PASS WITH CORRECTIONS.** The numbers in the three tables reproduce. No finding is blocking and no conclusion on alpha changes. Findings 1 to 3 concern statements that say more than the data show.

## Findings

1. **Section 12, row "do parallel runs agree?", last sentence ("So the errors taken from blocks are right within a few percent on average"); the same sentence in `plan.md`, item 13. Too general. Not blocking.** The average is taken over up to 32 modes per set and is dominated by the higher ones. The lowest modes at d = 5 do not follow it, and this is visible in the last column of the project's own table: pooled over the ten sets with the weights (runs - 1), F of the mode (1,0,...) is 1.67 (chi^2 = 90.4 for 54, Gaussian p = 0.0014). My own program, with exchange of blocks between runs (the better p-value, because there are few blocks), for 8 of the 10 sets at d = 5:
   - |n|^2 = 1: F = 1.73, expected 1.02 +- 0.26, p = 0.017
   - |n|^2 = 2: F = 1.54, expected 1.03 +- 0.25, p = 0.036
   - |n|^2 = 3: F = 1.07, p = 0.52
   - L = 64 alone, |n|^2 = 1: 1.93 (m = 1, p = 0.084) and 2.12 (m = 0, p = 0.016)

   So at d = 5 the true errors of the lowest modes are probably 1.3 (|n| = 1) and 1.2 (|n|^2 = 2) times the quoted ones. The evidence is 2 to 2.5 standard errors, not more; nine such pooled values were looked at. It fits two statements in the same section (errors for |n| = 1 smaller by 5-10 % with blocks of 5 L^z; 12-18 % too small at d = 6, L = 32). With blocks of 10 in place of 5 L^z my F for |n| = 1 at d = 5, m = 0, L = 64 falls from 2.18 to 1.43. For |n| = 1 at d = 4 F is 1.18 (p = 0.14; the set m = 1, L = 64 has 2.38, p = 0.001), at d = 6 0.88 (p = 0.71).
   **Effect on alpha: none that matters** (own refit). d = 5, errors of |n| = 1 times 1.29 in all sets: (a) 0.2006(40) unchanged, (b2) 0.2063(190) -> 0.2079(193); times 1.42 at L = 64 only: 0.2007(40), 0.2077(191). d = 4: (b2) 0.2568(64) -> 0.2568(65).
   Proposed wording: "right within a few percent on average over the modes of the fit; for the modes |n| = 1 at d = 5 the variance ratio is 1.7 +- 0.3, so their errors are probably too small by a factor 1.3; enlarging them moves alpha(5) in form (b2) by +0.0016."

2. **Section 11c, "Checks of these runs": the errors of the plain averages are too small, and a disagreement inside the plain program is not stated. Not blocking.** The text compares the first and the later plain runs only with the fast program. Compared with each other, the first and later runs of the same plain program differ by 3.4 errors (L = 16: 0.7257(22) and 0.7163(16)) and by 3.8 errors (d = 6: 64.621(22) and 64.728(17)). All plain runs together: chi^2 = 39.6 for 20 (p = 0.006) and 26.4 for 15 (p = 0.034). The four plain runs at L = 12 also scatter too much, chi^2 = 14.6 for 3 (p = 0.002), which is not mentioned although the same fault of the fast runs at L = 16 is. Errors from the scatter of the runs:

   | case | quoted | from the scatter |
   |---|---|---|
   | plain, L = 12 | 0.6253(9) | (19) |
   | plain, L = 16, all | 0.7200(13) | (18) |
   | plain, d = 6, all | 64.690(14) | (19) |
   | fast, L = 16, data used | 0.7175(12) | (24) |

   With these errors the programs still agree (L = 16: +0.8 in place of +1.4 errors; d = 6: -0.3), so the check is passed, with an accuracy 1.4 to 2 times lower than stated. Blocks of the plain runs are 12 L^z or longer and the burn-in is 2.9 L^z or more, so I found no cause in the programs; the text should say that the first runs remain unexplained. The repetition was triggered by the deviation, which makes the differences look somewhat larger than they are.

3. **`solution/tables/d4_top32.txt`: the rows "blocks of 2.0 / 4.0 / 5.0 L^z" test nothing and their labels are wrong. Not blocking.** `ana.load` allows at most 64 blocks per run. For d = 4, m = 1, L = 32 I get the same 256 blocks of 122 L^z for every requested length from 1.5 to 20 L^z. These three rows are the row "as used" printed again, and "blocks of 1.5 L^z" in the rows of the single runs is also wrong (122 L^z). Remove the three rows or give the true length. The text of section 12 quotes only the rows that do test something (without the set; errors times 1.3), and these numbers are right.

4. **Section 12 and `status.json`, field `verified` ("parallel runs of all 32 data sets of the main fits agree within their errors"). Slightly too strong. Not blocking.** One set has p = 0.003. The chance that the smallest of 32 p-values is 0.003 or less is 9 %, so the set is not alarming, and all 32 p-values together are compatible with a uniform distribution (Kolmogorov-Smirnov p = 0.44). But the other end is not mentioned in the text: d = 4, m = 0, L = 48 has F = 0.70 and p = 0.998, a scatter that is too small. Two sets that far out in the two tails have a chance of about 1 %. Proposed wording: "parallel runs of the 32 data sets agree within their errors on average; one set has p = 0.003 (chance 9 % among 32), and the lowest modes at d = 5 scatter more than their errors".

5. **`plan.md`, O16, last sentence ("at d = 5 its forecast error is already 0.17"). Condition missing. Not blocking.** 0.17 holds only with additional runs with evaporation 1/32 AND nine times the present statistics at L <= 32 (log.md, 18:42 entry; solution.md, section 9, says it correctly). With the present plain data the log gives a limit of 0.23. Add "even with nine times the present statistics".

6. **`plan.md`, O17 (ii): chi^2 of the correction-factor fit is 1.0 for 2, not 1.1** (appendix 11c: 1.0; own fit: 1.02 at alpha = 0.525). Trivial. The other two are right (own fit: 2.25 at 0.103; 0.01 at 0.223). O17 could add that the last two forms have second minima (0.059 with chi^2 = 4.8; 0.451 with 0.04), which makes its point stronger.

## Checked with own code or own calculation

- **Tables of 11c:** `chkplain.py` and `dpstart.py` give the printed tables exactly; means, errors and chi^2 of the plain runs recomputed from `plain.txt`. 3.2 and 2.9 errors: right (3.3 and 2.9 from rounded values). chi^2 of the four fast runs at L = 16: 13.1 for 3 with weights by length (text: 12.7).
- **Start-up of the polymer:** own averages minus the stationary value: d = 5, L = 16: +0.035(40) for 0.9 to 3 L^z and +0.001(41) for 3 to 5.3 L^z; d = 6, L = 12: -0.010(38) and +0.003(36). So 3 L^z is enough to 0.05 % of w^2 at these sizes. The width is already final at 0.5 L^z. 1280 and 640 samples: right (the two replicas of a run at d = 5 are uncorrelated, -0.03).
- **Parallel runs, own analysis of variance, F averaged over the modes (table of the project in brackets):** d = 4, m = 1: L = 32 1.64-1.67 (1.65), L = 128 1.00 (1.00); d = 4, m = 0: L = 32 1.00 (1.02), L = 48 0.70 (0.70); d = 5, m = 0, L = 64 1.15 (1.13); d = 5, m = 1, L = 64 0.97 (1.11, few blocks, other weights); d = 6, m = 0, L = 24 1.14-1.17 with blocks of 10-20 L^z (1.17). `runscatter.py` reproduces its table file.
- **O16:** 89 %, 0.028, 0.08, 0.009, 10 %, 1.4 / 2.6 / 4.7, 0.021 and 0.013 agree with solution.md (Statement, sections 4 and 7) and review_delta2b.md; 1 - (0.0284/0.0843)^2 = 0.89. The obstruction is supported. 0.021 leaves 0.197 only 1.4 errors above 1/6, so "do not decide it" is right.
- **O17:** site-energy share of w^2 for the second polymer 0.61 to 0.52 (d = 5, L = 8 to 32) and 0.66 to 0.61 (d = 6): "more than half at every size" is right. "Neither reproduced nor refuted" is supported.
- **Skewness sentence, section 9:** agrees with log.md. `skewfc2.py` run again with the existing 1/64 sets as templates, twice the response for 1/32 and all errors divided by 3: error of rho = b/Delta 0.24, with the present errors 0.41. That is an error of b of 0.12 to 0.17 for |Delta| = 0.49 to 0.7 (Delta for 1/32 at d = 5 is my assumption; it was not measured). So "not +-0.07" is supported; the exact 0.17 I could not reproduce, because the command line is not in the log.

- **Raw against reduced files of `data/chk`** (own reading):

```
plain.txt equals raw outputs: True 44 44
d6 L8 new: raw mean of runs [64.7103 64.704  64.68   64.7123] reduced 64.7015 0.0083 [((15516, 1), '133', '13'), ((15298, 1), '133', '13')]
5 16 files 640 different seeds 640 max difference raw-reduced 3.814697265625e-06
6 12 files 640 different seeds 640 max difference raw-reduced 3.814630858300916e-06
```

## Not checked

- The reduced production files `data/red/d5mdp3_*`, `d6mdp3_*` were used as they are, not reduced again from the raw files.
- The plain programs were read only for burn-in, block length and error formula. No simulation was run.
- The two sets d = 5, L = 16 (two runs each) are missing in my own pooled test; they are in the value 1.67 from the project's table.
- The refits use the project's fit program (`gls.py`) with changed errors, not an own one.
- Sentences of O16 and O17 on what the published paper contains.
