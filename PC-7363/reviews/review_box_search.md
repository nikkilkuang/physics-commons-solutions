> AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. (Header added by the submitter; absolute paths of the run's container made relative, see `EDITS.md`.)

Time (date -u): start Fri Jan  1 00:53:22 UTC 2027, final version Fri Jan  1 01:35:13 UTC 2027
sha256 of V/solution/solution.md: ea4cb5c10e0a8808550ed3799624889fed2c4c9932dc8a8b6b56bd3cbf2a37f2

# Review of the search over the whole parameter boxes (Secs. 5.3 and 6.1), PC-007363

V = reviews/reviewed_versions/final_5. All verdicts refer to V only. No new simulations were made. Numbers marked "own" come from my scripts in reviews/scratch_B; these import nothing from V.

## Verdicts

| question | verdict | findings |
|---|---|---|
| 1. Does the search support "no larger values within about .1 in alpha_d and .01 in Sigma_d"? | PASS WITH CORRECTIONS. Supported for both families. | X1, X2 |
| 2. Tables and numbers | PASS WITH CORRECTIONS. Every number reproduced; the corrections concern statements about errors and about the members at the edge of the window. | X7, X8 |
| 3. Rules of plan.md | PASS WITH CORRECTIONS. Applied, but three deviations are not reported in the text. | X1, X3, X4 |
| 4. One-sided test of M_3 | PASS WITH CORRECTIONS. Described correctly; what it can show is not said. | X5 |
| 5. Agreement of Secs. 0, 8, 10, README.md, status.json, figure; claim | PASS WITH CORRECTIONS. "Partial result" is still right. | X2, X6, X9 to X13 |

I found no gap that changes the answer "no", a bound, or the claim "partial result". The weakest points are X1 and X2: the members with the largest raw alpha_d of (F) and, counting the older scans, at p = 200 were not run directly, and the text does not say so. My surfaces give no larger maximum there.

## Errors and omissions

**X1. Best raw member of (F) left out of the direct runs (5.3, 6.1; plan.md 23:06).**
The plan asks for direct runs of "the best three designs by raw values"; the condition alpha_KS >= 1.05 alpha_d stands there only in the replacement rule. The text counts alpha_KS > alpha_d as admissible, but takes only members with 1.05 as candidates (it says so, without naming a consequence).
Evidence: the admissible member of (F) with the largest raw alpha_d is (5.677, -.298, -.387, -.012), seed 310038: alpha_d = 37.705, Sigma_d = .107, alpha_KS/alpha_d = 1.046. It was not run directly. g_1 itself has the ratio 1.046 and would not pass the condition either. At p = 200 the second largest, (2.541, .167, -.475, -.006), 39.005, .072, ratio 1.008, was left out in the same way. In all, 11 (p = 200) and 7 (F) admissible members have a ratio below 1.05.
Effect: none on the statement. My surfaces give 37.65 to 37.67(2) for the first and 38.96(1) for the second, and with alpha_KS > alpha_d alone the maxima over the box stay at 39.00 to 39.02 and 37.71 to 37.75.
Correction: say in both paragraphs which members the condition removes, and run the member of (F) directly.

**X2. 150 older members of the family are not mentioned in 5.3, but 89 of them are in figure 1 (5.3, caption of figure 1).**
runs/surf_a.jsonl (60 members, U = 8192) and runs/surf2_a.jsonl (90, U = 16384) belong to the same family. 81 of them lie in the box (64 admissible). They are not among the 615, and 5.3 does not mention them (Sec. 4 names the two files only as input of another check).
Evidence: one of them, (2.614, -.083, -.308, -.012), alpha_KS/alpha_d = 1.070, has the largest raw alpha_d of all 765 members: 39.076, Sigma_d = .095. My surface gives 38.94 to 38.96(1) there, so this is most likely the scatter of a single fold (U = 8192). None of the 150 has Sigma_d >= .38.
The figure shows 658 members: 569 of the 615 and 89 of these 150, 27 of them outside the box. The caption says "simulated over its whole parameter box (Sec. 5.3)".
Correction: one sentence in 5.3 (these members exist, why they are not counted, their largest value); run the member with 39.076 directly or quote the surface value; caption: "658 members, 27 of them from earlier scans outside the box".

**X3. Test 1 of the plan is not reported; "passed" is not literally true for one of four surfaces (plan.md, outcome 00:51; 6.1).**
Evidence (boxfit1.log, boxfit2.log, boxfit200.log; recomputed): alpha at fixed overlap, rms deviation of the new members from the old surface against its leave-one-out error:
(F), alpha_d fit: .225 (27 members of the first step), .171 (all 85), against .130. (F), Sigma_d fit: .072 against .089. p = 200: .070 against .105 and .144 against .162.
Own analysis of the first case: the excess comes from 13 members with alpha_KS < 39.5, which the old design excluded (rms .347); the other 72 give .112.
Correction: one sentence in 6.1 with these numbers, and the same in plan.md instead of "passed".

**X4. Tolerance at p = 200 (Sec. 0 item 1, 5.3, README.md).**
plan.md (23:47) fixes .05 in alpha_d and .010 in Sigma_d and says that 5.3 states the maxima "with these tolerances". The text states .1. The reason is given only in log.md (00:51). The change is on the safe side.
Correction: name the deviation and its reason in 5.3. My surfaces would also support .05 (99.9 % of the draws below 39.03, limit 39.06).

**X5. What the test of M_3 can show (5.3, Sec. 8).**
The numbers are right: 309 members with alpha_d >= 34 (280 admissible, 22 with alpha_KS <= alpha_d, 7 at the edge of the window), none above M_3, smallest distance .0141 at alpha_d = 37.08. "One-sided" is right, and so is "had no part in the search for M_3". Not said:
(a) The test could fail only if the maximum found were lower than it is by at least the distance. It gives no limit for how much the true maximum lies above M_3.
(b) Smallest distance by density: .059 (34 to 35), .039 (35 to 36), .029 (36 to 37), .014 (37 to 38), .016 (38 to 38.5), .029 (38.5 to 39); median .086; 19 of 309 within .03. Above 39.0 there are two members (distance .10), above 39.01 none. So M_3 at the higher densities is not tested.
(c) The contact weights of table 5.2, known before, come as close: A = 3 .0145, A = 2.8 .019. The values of M_3 between 34 and 44 come from ascents that started at A = 2.5 or 3, which belong to this family (other starts gave less). So the test covers the kind of weight for which the search was least likely to fail.
(d) No member has an empty bin (smallest f: .36 of the mean). The search failure reported in Sec. 8 (a), on the finer grids, concerned weights with many empty bins.
Correction: add in Sec. 8 "(smooth weights without empty bins, densities up to 39.0; the test would have shown only a maximum found too low by more than .014 to .06, and says nothing about weights with empty bins)".

**X6. Two versions of the kernel in the joint set at p = 200 (5.3, Sec. 4 "Window bias").**
The 255 older members were made before 2026-12-31 07:56 UTC with the first kernel (neighbours drawn with replacement, W = 512; U = 8192 for 60, 16384 for 195), the 360 new ones with the corrected kernel. 5.3 gives only the settings of the new ones. Sec. 4 still says that the response surfaces at p = 200 have "a uniform offset of about +.02"; for the joint set this is no longer true.
Evidence, own: older minus new members +.019(4) in alpha_d and -.0022(4) in Sigma_d; control with (F), one kernel: +.001(4), -.0003(5). Singles no. 1 and 2 for alpha_d and no. 1 for Sigma_d are older members.
Effect: far below the tolerances. Correction: one sentence in 5.3 and in Sec. 4.

**X7. Error statements for single folds and surfaces (5.3, 6.1).**
(a) "Typical error .05 in alpha_d, from the scatter around the surfaces" does not contain an error that neighbouring members share. Cubic over the window .75 to .95, smoothed over members, minus direct runs: +.056, +.065, +.083, +.071, +.064 for the contact weights A = 2.65, 2.8, 3, 3.5, 4; -.02 to -.04 at fa4 and the two best fitted candidates at p = 200; -.035 to -.046 at the three single members of (F).
(b) The bootstrap errors do not contain the misfit of the polynomials: 39.15(7) against 38.62 in the direct run (8 errors), 37.55(14) against 37.12 (3), 37.52(6) against 37.65 (2).
(c) The leave-one-out errors of the new surfaces (alpha at fixed overlap, degree 3 / 4: .277 / .215 at p = 200, .302 / .151 for (F)) are not given, although they are larger than those of the older fits (.105, .162; .130, .089).
Correction: add (c) and one clause each for (a) and (b).

**X8. Members with the lowest point at the edge of the window (5.3, 6.1).**
"alpha_d <= 38.5 and Sigma_d <= .33 there" (6.1: <= 36.4, <= .28): the first is a valid upper limit. The second is not, because Sigma grows towards the fold (dSigma = -e dalpha); the value at the edge is a lower estimate. With e <= .08 there, a fold lower by .5 would add at most .04, so these members stay far below the maxima.
One of the 7 at p = 200 is not at the edge: seed 20028, (3.522, .390, .069, -.089), alpha_KS = 48.5, has alpha = 36.21, 35.98, 36.11, 36.89, ... at Q = .95, .92, .89, .86. The fold is inside (35.98, Sigma_d about .34); the cubic fails there (rms residual .39). No table entry changes.
Correction: "Sigma = ... at the lowest measured point"; "6 members, and one for which the cubic fails".

**X9. Coverage of the earlier reviews (Sec. 0 Status; Sec. 8, first bullet of "What each conclusion rests on" and "Reviewed with own code").**
"Independent reviews exist of item 1", "Reviewed with own code: item 1 of Sec. 0" and "at p = 200 they were confirmed by ... the first reviewer's own code" were true before item 1 contained the sentence on the search. That review is of 2026-12-31 09:21 UTC; the search was made after 23:06 UTC.
Sec. 8 (e) and status.json say correctly that the search was not repeated. Sec. 0 and README.md, which both quote its result, say it only through "(e) ... (list in Sec. 8)".
Correction: "item 1 without the search over the whole box", and name the search in (e) in Sec. 0 and README.md. After this check one may add: stored data analysed again with own code, no run repeated.

## Wording

**X10.** "Finds no larger values within about .1 in alpha_d and .01 in Sigma_d" (Sec. 0, README.md) can be read as a distance. Better: "finds no value larger by more than about .1 in alpha_d and .01 in Sigma_d". For (F) add the value found: the largest Sigma_d is .4245(9), .004(1) above g_2. The same passage calls g_2 the weight with the largest Sigma_d.

**X11.** "The weights with the largest complexities have thresholds 5.9 to 6.7 (5.4 to 6.3) below the largest one" gives the range of the weights run directly. Own surface: all weights with Sigma_d within .01 of the largest have alpha_d = 31.4 to 34.0 (p = 200) and 30.6 to 33.1 (F), i.e. 5.0 to 7.6 and 4.6 to 7.2 below. The conclusion is the same.

**X12.** Sec. 10: queue/done/7394_box200.sh is a record, not a command to repeat: it changes to code, waits for runs/box/boxfold.log, which is not in the package, and boxtop.py appends to the stored files. Sec. 8 (e) omits the changed surf.py and figure.py and the function boxtab. U = 16384 of the members at p = 800 is given only in Sec. 10, not in 6.1.

**X13.** (a) "U = 65536 for members that need densities above 44": it is one member, seed 240162, (3.733, .093, -.322, -.132), alpha_KS = 24.0, not admissible and at the edge of the window; it influences nothing. (b) "No candidate has a larger alpha_d than fa4": 39.0105(55) against 39.0097(54), i.e. equal. (c) Column "by the fit": for the single members this is the cubic through their own seven overlaps.

## What I checked

*Members.* 615 and 540 distinct parameter points, all in the boxes, seven overlaps each, no weight with a zero; stored alpha_KS equal to own values (relative 4e-15). All 480 members of the first step are exactly the points of the Sobol sequences (seeds 23, 24), all 240 of the second step exactly those that the rule and the seeds 31 to 34 prescribe; none dropped or added. The cut 25 < alpha_d < 40 in boxtop.py, not documented, removed nothing.

*Tables.* Own cubic, minimum from the roots of the derivative. Both member tables, 608 / 577 / 31 / 7 and 527 / 517 / 10 / 13, 104 and 115 members in neither region, and all limits quoted for the members not counted: identical. All 24 direct runs (432 rows) and fa4, fS4, g_1, g_2: alpha_d, Sigma_d, Q_d, alpha_KS as printed, errors within one unit of the last digit. Fitted maxima and bootstrap errors as in the stored files; own maximization of the same polynomials agrees within .013. Second test of the plan passed with room: largest Sigma_d .131 (limit .34) for (F), .294 (.35) and .156 (.24) at p = 200. Replacement rule not met.

*Coverage.* Unit cube: distance to the nearest member .14 (median), .26 (99 %), .36 (largest), .42 on faces and corners; 5 to 22 members within 2 % of each face, 2 to 3 near two faces at once. So corners are extrapolated. None comes near the maxima: largest Sigma_d at an admissible corner .404(13) and .386(14); corners with alpha_d >= 37.9 (p = 200) have alpha_KS < alpha_d.

*Own surfaces* (Gaussian processes, all faces, edges and corners included):

| largest over the box | p = 200: alpha_d | Sigma_d | (F): alpha_d | Sigma_d |
|---|---|---|---|---|
| known maximizer, direct runs | 39.010(5) | .4514(9) | 37.722(5) | .4208(8) |
| raw folds only | 38.98(1) | .4524(7) | 37.81(4) | .4255(11) |
| the same, rougher kernel (Matern 5/2) | 38.99(1) | .4524(10) | 37.77(3) | .4253(15) |
| one surface per overlap, no member excluded, fold of degree 3 to 5 | 38.97 to 38.98 | .449 to .452 | 37.72 to 37.74 | .423 to .426 |
| raw folds and direct runs, 5 to 95 % | 38.98 to 39.01 | .451 to .456 | 37.71 to 37.74 | .424 to .428 |
| chance of more than known + .1 / + .01 | 0 of 4000 | .003 | 0 of 4000 | .009 |

Leave-one-out rms .042 in alpha_d and .005 in Sigma_d. Direct runs against the surface from raw folds: rms .037 and .056 in alpha_d (largest .17, at the degree-3 candidate of (F)), .002 and .003 in Sigma_d. The 64 admissible members of X2, not used in the fits, agree within .05 to .06 and .005 to .006 (rms). The chances assume the fitted smoothness (shortest correlation length: .2 to .3 of the side, along A and B); a narrower peak between the members cannot be excluded by any analysis of these data.

*Fold below the window.* For all members with Sigma_d >= .42 (p = 200) or .40 (F), and with alpha_d >= 38.5 or 37, alpha(Q) is still rising at Q = .75 (by at least .13 from .79 to .75). No sign of a second, lower minimum.

## Not checked

- No run was repeated and the population code was not tested again. My surfaces are independent in method, not in data.
- The curves below Q = .75 (stored only for seven weights at p = 200, none of them a new member).
- The maxima M_l and the bounds for the families, except for the comparison of X5; all parts of the text that do not concern the search.
- soltables.py, boxfit.py, boxtop.py and figure.py were read, not run; the figure was not drawn again; the commands of Sec. 10 were not run.

## Notes on this check

- Interim notes stood in this file while I worked. Some of their time labels were estimates; this version replaces them. log.md (01:19 and 01:24 UTC) shows that the authors read the notes and have since run the two members of X1 and X2 directly. Those runs are not in V. I have not looked at their results and they play no part here.
- For comparison with them, the values my surfaces predict, written to scratch_B/pred_two_members.txt at 01:27 UTC (raw folds and direct runs of V): (2.614, -.083, -.308, -.012) at p = 200: alpha_d = 38.96(1), Sigma_d = .105(1); (5.677, -.298, -.387, -.012) of (F): 37.65(2), .109(1).
- Besides V I read log.md, for the dates of the kernel change and the reason for the tolerance.
- Rule "one process at a time": kept, except that two of my single-threaded runs overlapped for about 15 s (01:11:20 to 01:11:36 UTC). Each script stayed below two minutes; two runs were stopped by my limit of 118 s and repeated in a faster version.
