> AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. (Header added by the submitter; absolute paths of the run's container made relative, see `EDITS.md`.)

Fri Jan  1 03:41:31 UTC 2027 (started Fri Jan 1 03:23 UTC 2027)
sha256 of reviewed_versions/final_6/solution/solution.md: 003339b3d24b0bbff59926cd7df3ac852d9d12e61256c8b62321cd2eb312b77d

# Check of the new step in Sec. 6.1 ("The other candidates on a finer grid", "Thresholds by planted runs")

Names: g_1, g_2; a3, a4, aL = maxima of the surfaces of degree 3, 4 and of the local surface for alpha_d; ar1, ar2, ar3, ax = single members; s3, s4, sL, sr1, sr2, sr3 the same for Sigma_d. My scripts and outputs are in reviews/scratch_L. No simulations were made.

## Verdicts

1. Do the runs at p = 1600 support what is said? **PASS WITH CORRECTIONS.** The order and the tolerances (.1, .01) hold, also with my own surfaces. The text leaves out that one of the 15 weights does not follow the linear model, that the model extrapolates for nearly all other members, and that weights with equal overlaps and seeds share their random numbers (Y1, Y2, Y3).
2. Tables and numbers: **PASS WITH CORRECTIONS.** Both tables are right in every entry. Wrong: one error bar (Y4) and a row of the table of checks that no longer fits the runs (Y5).
3. Rules of plan.md: **PASS WITH CORRECTIONS.** All rules were applied and none is triggered. One is reported with the wrong quantity (Y7), and one addition is not reported as such (Y8).
4. Planted runs: **PASS WITH CORRECTIONS.** They support "to about .1". The description of what was known before is incomplete (Y6).
5. Other documents: **PASS WITH CORRECTIONS.** "Partial result" is right. What nobody else has repeated is stated correctly and consistently in Secs. 0 and 8, README.md, status.json and plan.md. Three sentences are stronger than the data (Y9, Y10).

I found no gap that changes the answer, a bound, or the values of g_1 and g_2. The conclusion "no maximizer of Sigma_d in (F) is a maximizer of alpha_d" does not use this step; it rests on the bound B_3.

## Errors

**Y1. Sec. 6.1, "A linear function of the four parameters describes the changes ... with rms residuals of .017".** One of the 15 weights does not follow it, and this is not said.
- Evidence: a3 (B = 4.64, the smallest B of all) deviates by -.040, 3.7 times its error; if it is left out of the fit, by -.054. chi^2 per degree of freedom is 2.7 in my fit and 3.2 in the output of boxfiner.py. Without a3 it is .9, with rms .010. For Sigma_d the model is adequate (chi^2/dof 1.0, rms .0013).
- Consequence: alpha_d falls faster at small B than the model says. Predicted thresholds there are too high, so this cannot hide a new maximum.
- Correction: "describes the changes of 14 of the 15 weights within their errors (rms .010 in alpha_d); the maximum of the surface of degree 3 for alpha_d, which has the smallest B, falls by .05 more."

**Y2. Sec. 6.1, "Added to the single folds of all 517 admissible members, it gives no new maximum".** The predicted values are given without errors, only the first one of each kind is discussed, and the reach of the model is not stated.
- The second largest predicted Sigma_d, .432, belongs to a member that was never run directly: (B, B1, B2, C) = (9.22, .35, -.22, .00), single fold .4268, predicted change +.005. It lies .006 above the largest direct value and on the limit .4220 + .010 of the replacement rule. Its error is at least .005, and the three largest single folds of Sigma_d came out .007 to .013 lower in the direct runs, so this is no contradiction, but the text should mention it.
- The model extrapolates for nearly all members: of the other 510 admissible members (7 of the 15 weights are members themselves) only 3 lie in the convex hull of the 15 weights. For 316 of the 517 the predicted change of Sigma_d is outside the range that was measured (-.007 to +.003).
- The conclusion holds. I fitted own surfaces (Gaussian processes through the single folds and the direct runs, offset between the two fitted; for Sigma_d only members above .33) and added the linear change with its covariance, misfit included. Largest values over the box at p = 1600, 5 to 95 %: alpha_d 37.61 to 37.67 and Sigma_d .425 to .430, that is at most .05 and .008 above g_1 and g_2. (p = 800: 37.71 to 37.76 and .424 to .427.) The ranges cover five variants for alpha_d and three for Sigma_d. A sixth variant for alpha_d, fitted only to members above 34.5 and with very long correlation lengths, gave no usable upper limit; with all members as data the same lengths give 37.61 to 37.65.
- Further support from stored data that the text does not use: for the 128 designs of famb.jsonl, spread over the whole box, B_3 at fixed density changes from p = 800 to 1600 by -.021 to -.003, linear in the parameters to .002. So the grid effect on the bound has no outliers anywhere in the box.
- Correction: give the errors (.05 and .005 of a single fold; near the maxima about .01 to .02 and .001 to .002 of the model), name the member with .432, say that the model extrapolates, and base the sentence on a surface, or cite the ranges above.

**Y3. Sec. 6.1, "all candidates agree with g_2 within three errors".** This treats the errors as independent. They are not.
- Evidence: qrun.py sets the seed of the population from the seed number and Q only. So g_2 and sL, s3 and s4, sr1 and sr2 (same six overlaps) were run with the same random numbers; aL, a3 and ar3 share 5 or 6 overlaps. The residuals of alpha and Sigma in the three pairs are correlated by .5 to .8 on both grids.
- Compared point by point, Sigma_d(sL) - Sigma_d(g_2) is .0038(5) at p = 800 and .0035(10) at p = 1600. So sL has a really larger complexity on both grids, by .004, and the two do not agree within three errors.
- The seven changes of Sigma_d of the candidates for Sigma_d (+.001 to +.003) are four independent sets, not seven.
- Between the two grids there is no correlation (.08 and -.02), so the errors of the changes are right.
- Correction: "except for single member no. 3, all candidates differ from g_2 by less than .004", and one sentence on the shared random numbers.

**Y4. Secs. 6.1, plan.md (outcome), status.json: ".0034(14) above g_2".** The errors in the table, (15) and (11), give (19); my own fold errors give (17). The 14 comes from boxfiner.py, whose function fold() leaves out the scatter of the points around the cubic. In the same way ".0062(15)" in plan.md should be (16). Correction: .0034(19), or .0035(10) with the explanation of Y3.

**Y5. Sec. 4, table of checks, row "admissibility of the explicit weights".** "alpha_KS/alpha_d ... 1.05 for fa4; 1.13 or more for all others" is wrong for three weights of the tables in 6.1, which this row includes: ax 1.047 and 1.040, a3 1.063 and 1.059, a4 1.068 and 1.062 (p = 800 and 1600). The lower limit 1.035 stays right. Correction: add these three.

**Y6. Sec. 6.1 (planted runs) and plan.md, rule of 02:08 UTC: what was known before.** The text names only the decay of g_1 at 37.50, p = 3200. plan.md says "Missing: g_2 altogether, and runs above the thresholds".
- decay_g1.log also holds the decays of g_1 at 37.50 for p = 800 and for p = 1600 (two seeds); Sec. 6.2 quotes them. The new lower run at p = 1600, 37.52, is only .02 above them, so its result was practically known.
- At p = 800 the independent numpy code had already bracketed both thresholds (indep.log, quoted in Sec. 4): g_1 decays at 37.4 and stays at 38.1, g_2 decays at 31.5 and stays at 32.2.
- Correction: state both. The second point strengthens the check, because it does not use the kernel.

**Y7. plan.md, outcome of item 13: "The changes ... That is less than the tolerances .1 and .01 (the exception ...)".** The rule asks for the *variation* of the changes among neighbouring candidates, not for their size. Five of the eight changes in alpha_d exceed .1 in size (-.102, -.106, -.106, -.111, -.163). The variation is .088 for the candidates for alpha_d, a3 included (.036 without it), and .011 for those for Sigma_d; in Sigma_d it is .005 and .002. So the rule is met, and no exception is needed. Correction: replace the sentence.

**Y8. plan.md and Sec. 6.1: an addition to the rule is not reported.** The linear model and its use for the 517 members are not in the rule. They now carry the main argument for the members that were not run. (log.md, read after my judgment: boxfiner.py was written when 27 of 234 runs were finished.) Correction: one sentence in both places. The other deviation, three lower overlaps for a3, is reported.

**Y9. README.md ("the best 15 weights keep their order at p = 1600") and Sec. 6.1, "Bound for the whole family" ("the order of the best candidates does not change").** True only within the errors. In Sigma_d, s4 moves from sixth to fourth place (+.0031(13)). In alpha_d the order is strictly the same. Correction: add "within the errors", as in Sec. 0.

**Y10. "The 15 best weights" (Sec. 0, README.md, status.json).** They are the 15 weights that were run directly, not the 15 best: 54 of the 517 members have a larger single-fold alpha_d than a3 (37.12). status.json also says that the 15 "were then run" after the rule was written; this is true for 13. The runs of g_1 and g_2 are older, and the rule quotes their values. Correction: "the 15 weights run directly", and in status.json "the 13 other candidates".

## Questions of wording

**Y11. "carries over to p = 1600" against "They do not show where the maximizers of (F) are on the finer grids".** Both are right, but they need a link: the check gives the *values* of the maxima at p = 1600 within the tolerances, not their place, and nothing for p = 3200. "g_1 has the largest alpha_d" holds only within the errors: with a parabola instead of a cubic aL lies .018 above g_1 at p = 1600. Extrapolated with the law a + b/p^2 of the text both have the same limit, 37.587(11) and 37.587(10).

**Y12. Scope of the planted runs.** README.md calls them "a second method". They use the same kernel, grid and population sizes as the folds and one seed per density (two for 37.50), so they test the control of the overlap only. Say so, and point to the numpy runs at p = 800 (Y6). In status.json "(brackets .20 to .24 wide)" can be read as including p = 200, where they are .11 to .35 wide.

**Y13. Maximum of the surface of degree 3.** Both lists contain such a weight; write "for alpha_d". Its fold at p = 800 also lies next to the edge (Q_d = .837, lowest overlap .834; a fit of degree 4 puts it on the edge), so 37.119 is an upper estimate there, and the change -.163 compares six overlaps with nine. With the same six overlaps p = 1600 gives 36.958(11), so the effect is small (.01 or less). "The table above" should be named, because the table of the planted runs now stands in between.

**Y14. Sec. 4, "Other fit degrees (2, 4) or dropping the outer overlaps move alpha_d by <= .013 and Sigma_d by <= .0015".** Not valid for the runs of 6.1: up to .019 (a3) and .0017 (s4) at p = 1600, and .027 for g_1 at p = 3200 with a parabola. Restrict the sentence or change the numbers.

**Y15. Sec. 8, "What each conclusion rests on".** The statement for p = 1600 is missing there: it rests on 15 direct runs and on a linear model for all other members. That no fresh reader had seen the new paragraphs is said only in status.json. After this check Secs. 0 and 8 and README.md should say that the stored data of these runs were analysed again, without new runs.

## What I confirmed

- All 15 rows of the table at p = 1600 (values, changes, errors, alpha_KS) with own code; alpha_KS also from the formula (F). The printed tables are identical to the output of finer and brackets in soltables.py.
- 243 jobs and 243 results with the stated settings. The p = 800 runs have the same weights, overlaps and seeds, except for the nine added points of a3. No failed points, |q - Q| <= .0002.
- The other numbers of the two paragraphs: .009(11) and .036(9), 5.3 to 6.2, 37.60 and .436, .10 to .12, .20 to .24, 5.8 to 5.9.
- Replacement rule not met by any candidate. No contradiction: candidates with alpha_d >= 37.5 have Sigma_d <= .122, and those with the largest Sigma_d have alpha_d <= 32.6.
- Planted runs: all 11 as planned. The upper runs are long enough: with the rate taken from the decaying runs, a threshold more than .01 above their density would have shown up within 450 or 600 iterations. Their overlaps after t = 90 agree with the stable branch of the fold curves within .001 to .003, which corresponds to .005 to .011 in alpha (.033 for g_1 at p = 3200). So these runs support the folds better than the brackets alone show.

## Not checked

- The runs themselves, the kernel, the return codes and the clean-copy test. Nothing was simulated.
- The bounds B_3 and everything outside the brief.
- From the frozen copy it cannot be seen that the rules were written before the runs, because all files there have the same date. log.md and the dates of the working files, looked at after my judgment, agree with it: rule and start of the grid runs 02:04 UTC, rule for the planted runs 02:08, last grid run 03:11, last planted run 03:19.
- My surfaces assume a smooth dependence on the parameters and the linear change of Y1. They are an estimate, not a search at p = 1600.
