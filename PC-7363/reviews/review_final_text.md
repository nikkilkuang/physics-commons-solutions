> AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. (Header added by the submitter; absolute paths of the run's container made relative, see `EDITS.md`.)

Thu Dec 31 19:29:15 UTC 2026 (`date -u` at the start; finished Thu Dec 31 19:54:43 UTC 2026)
sha256 of V/solution/solution.md: 587f15b4292d58ea2ced4a5106413a95f5811bc5e9ab11e47643308838b079b1
(V = reviews/reviewed_versions/final_4)

# Check of the last changes, final_3 to final_4 (PC-007363)

I took no part in the work. No simulation was made: only derivations, exact calculations and short scripts on the stored data (a temporary folder). Line numbers refer to V/solution/solution.md. "Second stage" means the ascents over all occupied bins with the full derivative (ubfull.py) that follow the Newton steps (localmax.py).

## Verdicts

| item | verdict | findings |
|---|---|---|
| 1. Corrections L1 to L15 | **PASS WITH CORRECTIONS** | 12 of 15 right and complete (table in part D); not complete: L5 (F1 to F3), L10 (F9), L11 (F6) |
| 2. Sec. 4, "The full derivative" | **PASS** | the formula is right in every factor and sign; wording only (F13) |
| 3. Sec. 6.2, search for the maxima of B_3 | **PASS WITH CORRECTIONS** | the tables agree with the logs; three statements go beyond the data or leave data out (F1, F2, F3); F7, F11, F12 |
| 4. Consistency | **PASS WITH CORRECTIONS** | all tables and all bounds reproduced; F4, F5, F6, F8 to F10, F14, F15 |
| 5. Claim, list of what is not reviewed | **PASS WITH CORRECTIONS** | "partial result" and its two reasons are right; the list in Sec. 8 is complete except for three scripts, the one in status.json is not (F6) |

**No finding changes the answer, a bound or a margin.** Even with an allowance of .12 instead of .05 the bounds for alpha_d >= 37.5 would be .47, .57, .78, 1.03 for p = 400 to 3200 (interval.py on a private copy), against Sigma_d(h) = .892, 1.147, 1.406, 1.622.

## A. Errors, and statements that the stored data do not support

### F1 (medium-low). "These weights satisfy the first-order conditions for a maximum of B_3 over all weights on the grid" says more than was tested

*Where:* 6.2, line 568. response_last_changes.md, L5: "Refilling the empty bins lowers B_3 (reopen.py)".

*What is wrong:*
- (a) The second stage moves only the occupied bins. For the empty bins V contains no result: runs/rough/reopen.log, named in runs/INDEX.md, does not exist, and 6.2 marks this passage as open. The response nevertheless states the result as a fact. log.md (18:33 UTC) has one test with 4 seeds, at p = 800, alpha = 40 only: -.003, -.024, -.11 for refills of .001, .01, .05 of the mean.
- (b) The second stage is finished only at alpha = 38.5, 40, 42 for p = 800, 1600, 3200. At the other entries of the table only 9 to 12 smooth directions were followed to their end (one step of the second stage so far at (3200, 37.6)).
- (c) The logs show that a step along the computed derivative brings no further gain (last line searches: at most .0004(14)). They do not show that the derivative vanishes within its error. Its last mean square is .3 to 5.3 times the printed noise, for example 6.9e-5 against 1.3e-5 at (1600, 42), where it was 1.8e-4 at the start.

*Correction:* "At the densities with a third value no step along the derivative raises B_3 by more than its error of about .001; to this accuracy the weights are stationary with respect to the occupied bins." Add the empty bins when reopen.log exists, for the entries tested. Word the response in the same way.

### F2 (medium-low). A stored measurement that gives a larger remaining gain is not mentioned

*Where:* Sec. 4 (b); 6.2, lines 559 to 568 and 585; response L5.

*What is wrong:* rough3.py estimates in another way what the Newton steps left. It multiplies all occupied bins except the four at contact by exp(+-s) with random signs. Results at alpha = 40 (rough3.log, rough3.jsonl), next to the rise that the second stage found from the same weights:

| p | estimate, s = .1 | estimate, s = .05 | rise found by the second stage |
|---|---|---|---|
| 800 | .021(4) | .005(1) | .0046(10) |
| 1600 | .081(13) | .022(4) | .0049(10) |
| 3200 | .120(21) | .027(6) | .0064(14) |

At p = 1600 and 3200 the estimate at s = .05 is about four times the rise found, and at s = .1 it exceeds the allowance. The text and the response do not say this; rough3.py appears only in lists, as a "test of fullgrad.py". The response adds that the allowance was kept "by a rule fixed before these runs". log.md (17:29 UTC) says of the first runs under that rule: "Taken at face value this would exceed the allowance", and explains them by terms of third order. The rule is not violated, because it speaks of values of B_3 actually reached, but a reader of the deliverables cannot know any of this. No such measurement is stored for the weights after the second stage.

*Own re-analysis:* at p = 800 the 56 directions are stored at both steps, so the third-order term can be removed direction by direction. The estimate for s -> 0 is then .010(3), larger than at s = .05 and twice the rise found. The computed derivative agrees with the measured one there (sum of squares 4.2e-4, its noise included, against 5.7(1.3)e-4; slope .95). So terms of third order are not the whole explanation; a likely further reason is that the estimate assumes uncoupled bins. For p = 1600 and 3200 the single directions at s = .1 are not stored, and this cannot be decided.

*Correction:* give the numbers and the explanation in 6.2. Better: repeat rough3.py at s = .05 from the weights after the second stage, which is the direct test. The answer does not depend on it: with the allowance .08 that the rule foresees the bounds are .44, .53, .74, .99.

### F3 (medium-low). Patterns of empty bins are not compared like for like; "largest gain +.0005(7)" holds only for single changes

*Where:* 6.2, line 570 and table ("No pattern exceeds the value of the table"); Sec. 8, line 702 ("no tested change of the pattern of empty bins gave a higher value within the errors (largest gain +.0005(7))"); status.json, "verified".

*What is wrong:* the annealed patterns carry a smoothed profile that was not optimized for them. The value of the table belongs to a weight whose bins were adapted one by one. pat3.log contains the fair comparison, but the text leaves it out:

| B_3 at alpha = 40, same smooth profile | p = 800 | p = 1600 | p = 3200 |
|---|---|---|---|
| stored pattern | .1905(11) | .3935(8) | .6134(13) |
| best other pattern, new seeds | .1919(8) | .3929(8) | .6174(10) |
| difference | +.001(1) | -.001(1) | +.004(2) |

So at p = 3200 a pattern annealed for the density 80 lies .004(2) above the stored one. It is the best of 56, and the difference is small against the allowance, but "+.0005(7)" does not cover it.

*Correction:* add the row of the stored pattern to the table. In Sec. 8 write "largest gain +.0005(7) for single changes, +.004(2) for other patterns with the same profile".

### F4 (low). Test of the population code: status.json reports as done what the text calls in progress, and two stored tests that seem to contradict it are not explained

*Where:* status.json, "verified" ("agrees with finite differences in 56 random directions and in small test models"); Sec. 4, line 255; runs/rough/full_test_3200.log and full_test_800_eps25.log.

*What is wrong:* runs/rough/full_dirs_800.log is not in V, so the first half of the claim has no stored evidence. full_test_3200.log shows .363(44) predicted against .040(37) measured along the part k = 3, and .627(81) against .343(35) along the sum. The cause seems harmless: each direction is the mean of the same samples from which the prediction is made, so their noise counts in full. The other file was made with a single eps, without the extrapolation. Nothing in V says so.

*Own re-analysis* (derivative reconstructed from the first step of the second stage, against rough3.jsonl): correlation .82 at p = 800 for s -> 0 (.86 is the most that the noise allows), slope .95. For s = .05: .81 (of .92) at p = 1600 and .58 (of .86) at p = 3200, slopes 1.5 and 1.4. So the claim is right at p = 800 and supported on the other two grids; the slope of 1.5(2) at p = 1600 is unexplained. The seven small models in full_small.log agree within 1.7 errors.

*Correction:* store the log, give p = 1600 and 3200 as well, and say in runs/INDEX.md what the two full_test files can show.

### F5 (low). One old value is left
6.2, line 543: "M_3 = .303 at 37.7 and .139 at 40" for p = 200. Table 5.4 now has 0.140(1) at 40. *Correction:* .140.

### F6 (low). The lists of what nobody else has reviewed differ (L11)
*Where:* status.json, first open issue, (e), against Sec. 8, line 713. The response says "the same list".
status.json names kprof.py, which does not exist in V/solution/code, and omits blx.c, fullgrad_small.py, check_fullgrad.py and the function common of interval.py. Both lists omit contactmax.py, mkstart5.py and bcheck_more.py, which are also newer than the second review (the last two are named in response_corrections.md; the first by file time). *Correction:* write one list and copy it.

### F7 (low). The start weight of the exchange test at p = 800 cannot be identified
swap.log and swap.jsonl give as start "patreg(fullgrad(localmax t=best step 2) step 2) seed 1, round 0". V has neither a script patreg.py nor a row with this label. log.md (19:11 UTC) says that two rows of ub3loc.jsonl "that only repeated an evaluation of a stored weight" were removed. *Correction:* say in runs/INDEX.md that it is the weight of step 2 of the second stage, if that is so, or restore the rows.

### F8 (low). status.json contradicts itself and the text
"15 corrections accepted, being worked in" stands next to "The installed text (19:24 UTC) contains the 15 corrections". "Newton steps with the full derivative ... at most .032" now misleads: these steps use finite differences in 9 to 12 directions. ".614 to .619" at p = 3200 is .620 in 6.2. *Correction:* update the three places.

### F9 (nit). .698(2) is left
5.4, line 350, gives Sigma_d = .698(2) for h_.85 with contact factor 2.5; the table of 6.2 (line 592) has 0.698(5). Same case as L10. *Correction:* .698(5).

### F10 (nit). Double rounding in the two-stage table
At p = 800 it prints .321 (38.5) and .204 (40). The stored values are .32048 and .20453, and the M_3 table has 0.320 and 0.205. *Correction:* round once, from the stored values.

## B. Wording and completeness

- **F11** (6.2, lines 559 to 568). ".009" cannot be read from the two-stage table, whose largest second-stage difference is .006. It is .2157(7) -> .2243(7) at (1600, 42), counted from the start weight evaluated again. Say this, and that the second value is the largest of several noisy evaluations. That is why the third value at p = 3200 can be lower (.821 -> .818, .621 -> .620): the same start weights evaluated again give .8146(10) and .6137(10). "Two to five steps": the finished second-stage runs have two to four.
- **F12** (6.2, line 546). "N: improved with Newton steps and the full derivative" is not true at p = 400 and at 37.6. Only the best k was improved (at (800, 37.6) the best two), so the entries of a row are not comparable: at p = 3200, alpha = 40 the values for k = 100 and 105 were .590 and .589 before the steps, now .621 N and .589.
- **F13** (Sec. 4, lines 246 to 254). (a) T_x and T_y must be the *leaves* at depth l; with all l generations I(x;T_y) would be I(x;y). (b) "gets the factor 1 + sum_e phi(b_e)": to first order. (c) "There are (2 alpha)^(k+1) such edges": on average. (d) "to nine digits": nine decimals, i.e. 8 and 7 significant digits. (e) Say that the exact test covers one weight and one direction.
- **F14** (Sec. 4, line 273; Sec. 8, line 707). "B_3 of the best weights at alpha = 37.6: .393(7) ... .815(12) ... against .389(2), .817(2)": the best weights of that version; now .400 and .821. Add "at that time".
- **F15** (small references). The raw-data list of 5.4 (line 355) lacks runs/rough/ub3loc.jsonl, the source of the new p = 200 values. rough3.py names rough3fit.py, which is not in V. The table of patterns does not say that only 14 patterns per grid were annealed for the densities 20 and 80. The "45 to 60 random changes" are drawn with repetition: at p = 800 an empty pair can be removed in only 16 ways.

## C. Still open in this version, not counted as findings

- The two marked passages, the second stage at the other densities, and the clean-copy test of the final version (cleancopy_3.log and cleancopy_3_g1.log do not exist yet).
- For the passage on refilled bins: at an empty bin the derivative of B_l behaves like c log f_b. In four small exact models I found c = +.14 to +.47 (l = 1, 2; own/emptybin.py). Wherever c > 0 the derivative tends to -infinity at an empty bin for *any* pattern, so its sign says nothing about the quality of the pattern. The evidence is in the finite refills and the exchange tests.
- After this check the list in Sec. 8 can say: formula of the full derivative verified independently; stored data of the second stage and of the pattern tests re-analysed; population code, ascents and pattern tests not repeated by anybody.

## D. What was derived or recomputed

**Corrections L1 to L15**

| finding | right? | complete? |
|---|---|---|
| L1 | yes, in 5.4, 6.2, 8 and README | yes |
| L2 | yes, now worded as still to be done | yes; the test itself is outstanding |
| L3 | yes; all 16 values reproduced from bcheck_newton.jsonl | yes |
| L4 | yes; k is bracketed at every density of both tables; 87 and 3 ascents confirmed; only M_0(42) at p = 3200 rose | yes |
| L5 | in the main | **no** (F1, F2, F3) |
| L6 | yes; two or three steps with line search everywhere, four or five steps in all at 37.6 and 40 | yes |
| L7, L8, L9 | yes (bound at p = 400: .4013 unrounded) | yes |
| L10 | yes | **no** (F9) |
| L11 | yes in Secs. 0 and 8 and in README | **no** (F6) |
| L12 | yes; own estimate .506 | yes |
| L13 | yes in 6.2 | yes; similar wording elsewhere, F14 |
| L14, L15 | yes | yes |
| part D of that report | yes: 44 at p = 800, .402, .52 and .68 | one value left (F5) |

**The formula (item 2).** Put df = f phi with sum_a n f_a phi_a = 0. Only the change of the tree law counts. For an edge from generation k to k+1 (H from P_{l-k}) let U^1 and U^0 be the posterior at its upper end when the root is known and when nothing is known from above, and U, U' as in the text. With "log U H" for E log sum_a U(a) H(a-b), the coefficients of phi(b) are

    d E H(nu_{l+1}):   (2 alpha)^(k+1) [ log U' H - log U^1 H ] ,   k = 0, ..., l
    d I1_l:            G[delta_0,P_l]  and, for k >= 1,   (2 alpha)^k [ log U^1 H - log U^0 H ]
    d L_l:             G[P_l,P_l]      and, for k >= 1, 2 (2 alpha)^k [ log U H - log U^0 H ]

In -dE H - alpha (2 dI1_l - dL_l) the terms with U^1 (and G[delta_0,P_l]) and with U^0 cancel. What remains is alpha (G[P_l,P_l] - 2 G[P_{l+1},P_l]) and, for k >= 1, (2 alpha)^(k+1) [log U H - log U' H]. This is the printed formula, with its prefactors, the factor (2 alpha)^k, the signs and the stated cancellations. The version for a general degree law in check_fullgrad.py follows in the same way.

*Exact tests.*
- check_fullgrad.py, run again (25 s): same output as the stored log. It tests what the text says: the version for a general degree law, p = 5, l = 1 and 2, one weight, one direction. It does not test the Poisson version directly, nor the population code.
- Own test A, without this script (own/exactA.py): general degree laws, up to 3 children, p = 5, 6, 7, one weight with an empty pair, l = 1 and 2, every direction. The reference comes from joint probability tables in absolute coordinates with a complex-step derivative. Largest difference 1.2e-16. The authors' case gives .022298797964 and .001810399831.
- Own test B (own/exactB.py): the Poisson version, order by order in 2 alpha, p = 4, 5, 6, l = 1, 2, 3, up to order 9. Largest difference 8e-16.
- fullgrad.py and blx.c read: they implement this formula. blx.c compiles.

**Tables, bounds and logs.** On a private copy: soltables.py reproduces every table line and every generated number of the text. interval.py gives all bounds, ends of the range and tolerated errors of Secs. 0, 5.4, 6.2 and 8 and of README. famd.py gives .37, kscan.py the k table, figure.py an identical picture. The two-stage table, the numbers of steps, the largest rises (.032, .009, .002 at p = 200) and all rows of the pattern table agree with the logs. Table of the last derivatives (F1): lastgrad.py; F2: gain1.py; F4: dirtest.py.

## E. Not checked

- No simulation, ascent or search was repeated. Whether any maximum is the global one is open; so is whether better patterns exist than those tried.
- The population kernels were only read and compiled; fullgrad.py, ubfull.py, pat3.py, swapstat.py, reopen.py and rough3.py were not run.
- Of the commands in Sec. 10 only soltables, interval, figure, kscan, famd and check_fullgrad were run.
- Sec. 9 and the literature; everything unchanged since final_3; the passages that are still open.
- Outside the files named in the task I read log.md (entries of 10:46 and 13:01 and from 14:16 to 19:29 UTC), review_M2.md and review_final_T.md (quoted values) and the file times in code. They were used only for references and context.
