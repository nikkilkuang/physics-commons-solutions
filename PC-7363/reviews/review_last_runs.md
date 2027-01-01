> AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. (Header added by the submitter; absolute paths of the run's container made relative, see `EDITS.md`.)

Fri Jan  1 05:20:51 UTC 2027 (started Fri Jan  1 05:10 UTC 2027)
sha256 of reviewed_versions/final_7/solution/solution.md: 24470dd833cc814846f1845e2d95fc1b810559b3f64935719da1147ec1720074

# Check of the last additions to PC-007363 (Secs. 6.1 and 4, and the sentences that refer to them)

Names: g_1, g_2; a3, a4, aL = maxima of the surfaces of degree 3, 4 and of the local surface for alpha_d; ar1, ar2, ar3, ax = single members; s3, s4, sL, sr1, sr2, sr3 the same for Sigma_d; ap1, ap2, sp1, sp2, sp3 = the five members with large predicted values. My scripts and outputs are in reviews/scratch_E. No simulations were made.

## Verdicts

1. Numbers in (A) and (B): **PASS WITH CORRECTIONS.** Every entry of the tables in (A) is right. Three numbers of the new sentence in Sec. 4 are wrong (Z6, Z7).
2. Claims and omissions: **PASS WITH CORRECTIONS.** One argument does not support what it is used for (Z2), one paragraph calls g_2 one of the two best weights, which it is not (Z3), and two facts about the linear model are left out (Z4, Z5).
3. The 15 corrections: **PASS WITH CORRECTIONS.** Eleven are made as the answers say. Y7 (Z5), Y12 (Z15), Y14 (Z6, Z7) and Y15 (Z1) are not complete; a remainder of Y3 is left in plan.md (Z11).
4. Agreement of the documents: **PASS WITH CORRECTIONS.** "Partial result" is right. Sec. 8 states correctly which runs nobody else has seen; Sec. 0 and README.md do not (Z1), and status.json gives a wrong count (Z9).

I found nothing that changes the answer, a bound, or the values of g_1 and g_2. The conclusion for (F) rests on the bound B_3 and not on these runs.

## Errors

**Z1. Sec. 0 ("Status") and README.md ("Claim type"): 225 runs that nobody had seen are not excepted from the check.** Both read as if all runs of the other candidates had been checked; they say that "the runs of the other candidates at p = 1600 and the planted runs" were analysed again in review_finer_grid.md.
- Evidence: of the 333 runs of other candidates at p = 1600, 90 (the five members) were made after that check, as were 99 runs at p = 800 and all 36 at p = 3200, together 225. Sec. 0, item 2 uses them ("Twenty weights", "at p = 1600 and 3200"). Point (b) of the list in Sec. 0 does not name the runs of the candidates at p = 3200 at all. README.md names them under "not repeated", but does not say that nobody had seen them. Sec. 8 (b) is right. In plan.md, item 13, the gap shows only in the times ("checked ... at 03:40 UTC", "extended 04:15 UTC").
- Correction, in both places: "... except 225 runs made after that check (five further members, nine added points, two candidates at p = 3200)". If this report is cited: their stored data were analysed again here with own code, without new runs. In Sec. 0 (b) write "at p = 1600 and 3200".

**Z2. Sec. 6.1, "Members not run directly": "A second argument does not use the model: the bound B_3 changes little and smoothly over the whole box".** The numbers are right (-.021 to -.003 and -.010 to .000), but this is not an argument for the maxima of alpha_d and Sigma_d.
- B_3 is stored only for alpha = 37.5 to 42. The weights with the largest Sigma_d have alpha_d = 31 to 33. For the 40 designs with 8.5 < B < 11.5 the value at 37.5 is at most .04, so it says nothing about a complexity of .42.
- It is a change of an upper bound at fixed density and does not follow the changes that were measured. Its smooth part (linear fit through the 128 designs at 37.5; single designs scatter about it by .002, at most .007) is the same for all ten weights of the first list, -.0053 to -.0055, while their alpha_d changes by -.054 to -.155 and their Sigma_d by -.002 to -.007. In the second list Sigma_d mostly rises, while B_3 falls.
- Correction: delete "A second argument ...", or write: "The bound B_3 itself has no outliers in its grid dependence (...); this supports the bound below, not the values of the maxima." The statement for the members not run then rests on the linear model alone, as Sec. 8 says.

**Z3. Sec. 6.1, "The two best weights of each kind at p = 3200" and "the two with the largest Sigma_d have alpha_d = 31.8".** g_2 is not one of the two weights with the largest Sigma_d.
- Evidence: at p = 1600 it is sixth, after sL .4255(15), s3 .4247(14), sr2 .4236(13), s4 .4229(11), sr1 .4226(14); at p = 800 it is fifth. The second one, s3, has alpha_d = 31.39.
- Left out: s3 lies only .0008(19) below sL at p = 1600 (.0007(15) at p = 800) and was not run at p = 3200. So the runs do not show which weight has the largest Sigma_d there.
- Correction: title "The maxima of the two local surfaces at p = 3200"; last sentence "... g_2 and the weight with the largest Sigma_d at p = 800 and 1600 have alpha_d = 31.8"; add the sentence on s3. The comparison is not affected.

**Z4. Sec. 6.1 and plan.md: the test of the linear model mixes two fits, and the sign of the largest deviation is missing.** "14 of the 15 follow it ... rms .010" belongs to the fit without a3. "Within 2.1 combined errors" belongs to the fit with a3 (rms .015, chi^2/dof 2.6, errors scaled up by 1.6).
- Evidence: for the fit without a3 boxfiner.log itself gives 2.6 errors for ap1 (my errors: 2.7; +.035(13)). The limit of three errors in the rule is still respected.
- The sign: the threshold of ap1 falls by .033 *less* than the model says, and ap1 is a near neighbour of g_1 (difference in B, B1, B2, C: .30, .05, .01, .00). The changes of the two, -.054(11) and -.102(10), differ by .048(15), more than three errors. So near the maximum of alpha_d the model is good to about .03, not .01, and it can be too low there. The text only says that it is too high at small B.
- Consequence: none at the tolerance .1. The largest prediction for a member without a direct run, 37.48, would become about 37.51, against 37.62 for g_1.
- Correction: give both numbers (2.1 and 2.6 errors), the sign, and this accuracy.

**Z5. plan.md, "Outcome of the update of 03:42 UTC" (and answer to Y7): "the variation of the changes among the candidates for alpha_d is .081 instead of .088".** The two members run in the same step are left out.
- Evidence: with them the changes run from -.155 (a3) to -.054 (ap1), variation .101(14). That is not less than the tolerance .1, as the rule of 02:04 UTC asks for neighbouring candidates (the outcome counts a3 as one of them). Without a3, whose alpha_d is .66 below that of g_1, it is .057. In the second list the variation grows from .011 to .021 in alpha_d and from .002 to .004 in Sigma_d. (.081 comes from rounded values; unrounded it is .080.)
- Correction: state .101(14), and that the rule is met only without a3 (or within the error).

**Z6. Sec. 4: "For the weights of table 5.1 ... moves alpha_d by at most .014 and Sigma_d by at most .001".** Wrong for Sigma_d. Table 5.1 also contains h_.75, h_.85 and h_.90.
- Evidence: h_.90 changes by -.0015 (quartic) and +.0026 (parabola), h_.85 by -.0015 (without the outer overlaps); the same with the function fold of qfit.py. The .001 holds for the other seven weights; .014 is right for all ten.
- Correction: "... Sigma_d by at most .001 (.0026 for the three diluted weights)".

**Z7. Sec. 4: "In all tables of Secs. 5 to 7 (96 weights and grids ...)" and ".0060".** I get 96, and all quoted limits, only if two sets are left out: the five folds of final_mix.jsonl (column "with contact peak" of the comparison in 6.2) and the two new ones at p = 3200.
- With them there are 103, and the limit for a parabola becomes .0063 (m80, p = 800; .0062 at p = 3200). The other limits stay: .026, .0023, .0074, .036, .0022.
- The sentence also contradicts "Total numerical error" in the same section: "+-.005 on all grids (spread between fits of degree 2, 3 and 4 included)" for the diluted weights of 6.2. The step function of 6.2 changes by -.0065 and -.0073 with a quartic (p = 800, 3200) and by +.0060 with a parabola (p = 800), the version with contact peak by +.0063. For h itself and its strictly positive version +-.005 holds (at most .0044).
- Correction: 103 and .0063, and restrict +-.005 to these two.

**Z8. Sec. 0, item 2: the largest Sigma_d "stays .004 above it at p = 1600 and 3200".** At p = 1600 the difference is .0033(9) (.0034 from the table), i.e. .003. Correction: "stays .003 to .004 above it".

**Z9. status.json, open_issues (b): "the runs of the other candidates ... at p=1600 and 3200 (225 of these runs, made after the last check ...)".** Only 126 of the 225 are on these grids (90 + 36); 99 are at p = 800. Correction: "225 runs at p=800, 1600 and 3200". The sentence on the check of these runs, "except the last five members", should also except the nine added points of a3.

**Z10. Sec. 8 (e) and status.json: the function finest of soltables.py is missing** in the list of code that nobody else has checked ("boxtab, finer and brackets"). It makes the table for p = 3200. (I recomputed that table with own code and found no error.)

**Z11. plan.md, "Outcome of item 13" (a): "five of six candidates within three errors of g_2".** The same sentence now gives .0033(9) for sL, which is more than three errors. Correction: "four of six"; sL is the candidate that the rule wants named as the largest, and 6.1 does this.

## Questions of wording

**Z12. "The order of the weights is the same ... in alpha_d and in Sigma_d" (6.1).** True for alpha_d in both lists and for Sigma_d in the second. In the first list g_1 and a3 change places in Sigma_d: g_1 - a3 = +.0028(12) at p = 800 and -.0017(11) at p = 1600, change -.0046(16). It has no consequence; say which quantity is meant for which list.

**Z13. "These tables show that the values of four fixed functions converge".** For Sigma_d of g_2 and sL the step from p = 1600 to 3200 (+.0022, +.0026) is larger than the one from 800 to 1600 (+.0012, +.0010). This is within the errors (about .002), and the two are not independent (same random numbers). Better: "agree with convergence within .035 in alpha_d and .003 in Sigma_d".

**Z14. Two generalizations in "Members not run directly".** "For these five members are too high by up to .13": true for four; the single fold of ap2 is .05 too *low* (37.603 against 37.651). "So at small B the predicted thresholds are too high" rests on one weight, a3.

**Z15. Answers to Y3 and Y12.** README.md says "same code and grids"; it does not name the population sizes, as the answer claims, nor the single seed. The common random numbers are mentioned only for sL and g_2. The same holds for ar1 with these two, ar3 and ap2, s3 and s4, sr1 and sr2; one sentence would do.

## What I confirmed (own code)

- Table of 20 weights: 140 entries, none differs. Table for p = 3200: 32 entries, all within one unit of the last digit (chi^2 within .2). Table of direct runs at p = 800: 60 entries, none differs. Table of the planted runs: all entries, the overlaps included (within .003; .011 in alpha, .033 for g_1 at p = 3200).
- All job lists and results agree one to one: 225, 180, 243 and 36 runs; no failed points; |q - Q| <= .0002.
- "Weights run directly": .036(9), .009(11), both limits 37.59, .0037(4), .0033(9), no other weight more than .003 above g_2, thresholds 5.0 to 6.4 below g_1. At p = 3200: .026(18), .011(11), .0039(7), at most 1.3 combined errors from the expected values.
- "Members not run directly": .047(11), .033(16), .0041(20), the predicted values, .13 and .012, 3 of 510 in the convex hull, 37.48 and .429 (the same with the fit without a3). boxfiner.py, run on the stored data, gives exactly boxfiner.log.
- a3: 37.119(9) with six overlaps and 37.111(5) with nine at p = 800; 36.956(7) at p = 1600; change -.155(9).
- Row "admissibility": 1.008, 1.035 to 1.08 with exactly the seven other candidates (four of 5.3, three of 6.1), 1.10 or more for all others, Q_d >= .76.
- The replacement rule is not met by any weight. No weight contradicts the bound: those with alpha_d >= 37.5 have Sigma_d <= .125 on all grids.

## Not checked

- The runs themselves, the kernel, the return codes and the clean-copy test. Nothing was simulated.
- That the rules in plan.md were written before the runs: all files of the frozen copy have the same date, and log.md was excluded.
- The table of the bound B_3 and everything else outside the brief.
