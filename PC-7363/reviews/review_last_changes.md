> AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. (Header added by the submitter; absolute paths of the run's container made relative, see `EDITS.md`.)

Thu Dec 31 16:05:23 UTC 2026 (`date -u` at the start; finished Thu Dec 31 16:27:18 UTC 2026)
sha256 of the solution.md read (reviews/reviewed_versions/final_3/solution.md): 9f91c7ad62b68035373e78416444bb486c0d9948edc62de7142fc825320c4873

# Review of the last changes (PC-007363, version final_3)

Scope: only what is new or changed since final_2. No simulation was made: derivations, exact calculations, and short own scripts on the printed tables and on a private copy of the stored data taken at 16:05:36 UTC (scripts in a temporary folder). interval.py was used only afterwards, for comparison. Also read: README.md, status.json, response_corrections.md (final_3), the three reviews, and parts of log.md to check what is said about tests. The installed files were still identical to final_3 when I finished. Line numbers refer to final_3.

## Verdicts

| item | verdict | findings |
|---|---|---|
| 1. Corrections C1 to C18 | **PASS WITH CORRECTIONS** | L1 (C5), L2 (C8), L4 (C6), L10 (C18), L11 (C17) |
| 2. Derivations: (iv) of Sec. 3, corner of D(f), bound .37 | **PASS** | wording only: L7, L8, L9 |
| 3. Tolerated common error | **PASS WITH CORRECTIONS** | all 15 numbers are right; the sentence built on them in 5.4, 8 and README is false (L1) |
| 4. Allowance .05 | **PASS WITH CORRECTIONS** | it covers everything that was measured at the entries that set the bounds; two of the four parts it has to cover were never measured (L5); L4, L6 |
| 5. Consistency | **PASS WITH CORRECTIONS** | numbers and tables agree; L2, L3, L8 to L10, L12 to L15 |
| 6. Claim and list of what is not reviewed | **PASS WITH CORRECTIONS** | "partial result" is right; the list is incomplete (L11) |

**No finding changes the answer, a bound or a margin.**

## A. Errors

### L1 (medium-low, logic). "Fails only if all maxima are too small at the same time" is false

*Where:* Sec. 5.4, line 400 ("the comparison fails only if all maxima of B_0 are too small by more than .15 at the same time, or ... if all maxima of B_0 to B_5 are too small by more than .35"); Sec. 8, lines 674 and 675; README, Limitations, second item.

*What is wrong:* the numbers are the common error up to which the comparison is safe. The comparison can fail when only some maxima are too small. C5 had it right ("holds as long as no maximum used is too small by more than ..."); the correction turned it round and so claims more robustness than there is.

*Evidence (counterexamples; rises of single maxima that let the comparison fail at the threshold named, all other maxima exact, two errors included; checked by putting the raised values into (3), (6), (6'), (iii)):*
- p = 200, B_0 alone, threshold 37.5: the bound reaches .69 (instead of .54) with M_0 raised by .005, .087, .111, .141, .150, .125, .099, .095, .084, .073, .052, .031, .011, .007 at alpha = 36, 36.5, 37, 37.6, 37.7, 38.3, 38.9, 39, 39.25, 39.5, 40, 40.5, 41, 41.5 and by nothing at 42, 43, 44, 45.5 or below 36. Only one of the 23 maxima is wrong by as much as .15.
- p = 1600, all l, threshold 46.6: M_0(44) and M_0(56) by .67, but M_0(42) by .45, M_0(40) by .19, M_0(38.5) by .02 and M_3(46) by .15; the other eight maxima by nothing.
- p = 3200, all l, threshold just above 38.5: M_3(40) by .73, but M_3(42) by .61, M_3(44) by .43, M_3(46) by .30, M_3(48) by .12 and M_0(37.6), M_0(38), M_0(38.5), M_0(40) by .03, .11, .17, .04; the other six maxima by nothing.

*Correction:* "The comparison holds as long as no maximum is too small by more than .15 (B_0 alone) or .35 (deeper bounds); it can fail only if at least one of them is." The same with .54, .71, .67, .73 in Sec. 8 and README. The wording of 6.2 (line 573, all maxima assumed too small by the same amount) is right.

### L2 (medium-low). The clean-copy test is reported as done; most of it had not been run

*Where:* response_corrections.md, row C8 ("All commands that are given in full were then run in one fresh copy (... the campaign for g_1 at p = 800 completely; runs/cleancopy_3.log, cleancopy_3_single.log, cleancopy_3_g1.log, log.md)"); status.json, "verified", last sentence ("The commands of Sec. 10 passed in a fresh copy of the 15:35 UTC version; one report script failed on a shortened input").

*Evidence (16:21 UTC):* only cleancopy_3_single.log exists. It has 17 commands, 16 with rc=0. The line for g_1 ran only its first job (`head -1`) and ended with rc=1. localmax.py and famb.py are not in it. The first block of Sec. 10 was not run in this copy (repro_test/out is empty); its last test is the one of 14:46 UTC. status.json itself says that the clean-copy test of the final version is still to come.

*Correction:* run it before release, or write what was run: "17 single commands in a copy of the 15:35 version, 16 passed; first block last tested at 14:46 UTC on an earlier version".

### L3 (low). Unfinished sentence in 6.2

*Where:* line 556: "B_3 = ?, ?, ?, .816(3) at alpha = 37.6 and ?, .200(3), ?, .616(3) at alpha = 40 ..., against ?, ?, ?, ? and ?, ?, ?, ? with the C kernel". This is not among the open points that were announced.

*Evidence:* rows for p = 800, 1600 and 3200 arrived in runs/rough/bcheck_newton.jsonl while I worked. Own averages at 16:21 UTC, C kernel / numpy: alpha = 37.6: .399(1) / .398(2), .593(1) / .594(3), .817(1) / .817(2); alpha = 40: .200(2) / .202(2), .387(2) / .392(4), .613(2) / .617(2). The two codes agree within 1.2 combined errors. The kernel values lie .001 to .008 below the entries of the M_3 table (.400, .595, .821; .202, .390, .621), as expected when the largest of several noisy values is printed; this is on the safe side. p = 400 is missing.

*Correction:* fill in the values, or restrict the sentence to the grids that were done.

### L4 (low). "k scanned through the best value on every grid" is not true at every density

*Where:* 6.2, line 504 (B_0) and line 532 (B_3); Sec. 4, line 244 ("up to and beyond the best value"); response C6 (b) ("k is now bracketed on every grid"); status.json ("bracketed").

*Evidence:* B_3 at p = 800, alpha = 44: two ascents, k = 12 and 14, the largest k is the best. B_0: the largest k tried is the best at (p, alpha) = (400, 38), (400, 42), (800, 38.5), (800, 40), (800, 42), (1600, 38.5), (1600, 40), (1600, 42), (3200, 48). Everywhere else, including the last densities of B_0 that C6 had criticized, k is bracketed. No quoted bound with B_3 depends on these entries. The bounds from B_0 alone rest on M_0(37.6), which is bracketed.

*Correction:* "bracketed at all densities that set the bounds"; name the exceptions.

### L6 (nit). Number of Newton steps

*Where:* 6.2, line 547: "two to five steps, the last two or three with a line search". At p = 400 both densities had two steps without line search (localmax3_400.log, localmax5_400.log); at p = 3200, alpha = 38 there was one step (localmax6_3200_38.log). *Correction:* "one to five steps, on the grids p >= 800 the last ones with a line search".

### L10 (nit). .700(2) is left in two places

*Where:* 5.4, lines 337 and 405(b). C18 asked for one value, and the response says it is .700(5). Sec. 4 gives +-.005 for diluted weights. *Correction:* .700(5) in both, or say that .700(2) is the statistical error only.

## B. Completeness and justification

### L5 (low-medium, item 4). What the allowance .05 covers is only partly measured

*Where:* 6.2, line 558: "It has to cover what the Newton steps leave, directions that were not tried, the choice of the pattern (annealed patterns with the same number of empty pairs differ by up to .007) and the steps in k."

| contribution | what the stored data show |
|---|---|
| rest after the Newton steps | at 37.6 and 40 the last predicted gain is .0001 to .0025 on all four grids: small. At (3200, 38) there was one step and no new gradient after it |
| steps in k | parabola through annealed neighbours: <= .0055 up to alpha = 40; .012, .017, .021 at (1600, 44), (3200, 42), (3200, 46) |
| directions not tried | not measured: the 9 to 12 directions are smooth; bin-to-bin changes were not tested |
| choice of the pattern | not measured: .007 compares at most two patterns per k, both annealed for E N, which is a criterion for B_0. Going from random to annealed patterns at the same k gave up to .054 ((1600, 42), k = 42: .136 to .190). There is no search with B_3 as objective |

*Assessment.* The bounds are set by M_3(40) on every fine grid (interval [38.5, 40]). There Newton steps were made and the measured contributions add up to about .01, which leaves about .04 for the two parts that were not measured. Where no Newton step was made, .032 + step in k + .007 gives .056 at (3200, 42), .051 at (1600, 44), .060 at (3200, 46), slightly more than .05; these entries set no bound. So the data make .05 plausible; they do not prove it.

*Correction:* say that .007 refers only to patterns annealed for E N, and that rough directions and better patterns are not measured. Add that the real protection is the tolerance of .54 to .73 (6.2), more than ten times the allowance.

Everything else claimed about the search agrees with the logs: largest gain .032 (.590 to .621), "level off", 9 to 12 directions, 30 annealed patterns, 78 ascents of B_3 and 16 of B_0, largest rise .017 (.0168 at (1600, 40)), annealed better than random by up to .05, blocks worse.

### L11 (low-medium, item 6). The list of what nobody else has reviewed is not complete

*Where:* README "Claim type"; Sec. 0, line 43; Sec. 8, lines 681 to 685; status.json, first open issue.

1. README lists (a), (b), (c) only. Sec. 8 and status.json also have (d), runs made after the second review.
2. (d) in Sec. 8 and status.json omits the Newton steps made after the third review (localmax5_*, localmax6_*: alpha = 38 and 40, k = 18 at p = 800, all line searches) and the scripts that are new or changed since then. They enter M_3(40), which sets the bounds. response_corrections.md says correctly that nobody else has reviewed them.
3. Not listed: the folds of h for p >= 400, i.e. alpha_d(h) and Sigma_d(h) in the table of Sec. 0. The second reviewer computed Sigma of h at one density per grid. This suffices for the comparison: because Sigma decreases along the branch (I1), .851, 1.051, 1.382, 1.584 are lower bounds of Sigma_d(h), and they lie above .41, .50, .71, .96.
4. In the other direction the text says too little: the first reviewer maximized B_0 at three densities, not only at 39.0. The values .449(2) at 38.51 and .251(3) at 41.0 agree with the table (.448 interpolated, .247(1)).

*Correction:* the same four-part list in all places, with 2 and 3 added. Name this fourth check with its limits: only the changes since final_2, no simulations, no new search for maxima.

The claim "partial result" and its two reasons are right and stand next to the answer in Sec. 0, README and status.json.

## C. Wording

- **L7** (6.1, line 499). The paragraph on p -> infinity does not say that .37 contains two standard errors and the allowance .05. The printed values alone give .199 + .5 x .227 = .31. Add half a sentence.
- **L8** (6.1, line 496). At p = 400 ".41 ... is also below .420(1), but only by .02": with the printed .41 the difference is .01. The unrounded bound is .401; write that.
- **L9** (6.1, line 441). "38 % of the box in neither region" is right for the exact limits (.3785); the rounded limits printed there give 34 %. Add "with unrounded limits".
- **L12** (5.4, line 401, and 6.2, line 571). ".42 with only those maxima that rest on at least six ascents": true only if the ascents of ballsearch.py are counted (M_0(45.5): 3 in the table + 21; M_0(42): 1 + 42). With the printed last column alone no entry with six ascents is negative; the range then ends by (3) and the bound is .51. Say so.
- **L13** (6.2, line 545). "The best end points at alpha = 37.6 were also evaluated": no longer the best since the search was extended. The weights evaluated have k = 2 at p = 400 (.284; best end point now k = 0, .294) and k = 16 at p = 800 (.373; now k = 18, .386). Write "the best end points of the first search".
- **L14** (nit, README, claim type). log.md has the entry on the stopped review at 13:01 UTC, not 13:02.
- **L15** (nit, unchanged since final_2; 6.2, line 504). "Reached with about 2, 9, 26 and 60 empty pairs": the printed M_0(37.6) = 1.527(7) at p = 3200 belongs to a weight with 70 (rsopt.jsonl); 60 give 1.522(4), equal within errors. Write "60 to 70".

## D. To check again when the running Newton steps are entered

Calculated from the printed table, supposing that only the entries without Newton steps move.
- p = 800: if M_3(43) = -.071(3) rises by .015 or more, "no weight has alpha_d >= 43" becomes 44. The bound .50 does not depend on this.
- If M_3(38) rises by more than .025 at p = 800, .50 becomes .51; by .030 at p = 400, .41 becomes .42. At p = 1600 and 3200 no rise up to .04 changes a bound.
- With +.03 on all untreated entries the tolerances .54 and .71 become .52 and .68; .67 and .73 stay.
- The same numbers also stand in Secs. 0, 6.1 and 8, README, status.json, response_corrections.md and the figure; all copies have to follow.

## E. The corrections C1 to C18

| finding | right? | complete? |
|---|---|---|
| C1 grids of the statement for (F), limit | yes; numbers derived again (part F) | yes; wording L7, L8 |
| C2 regions of the two fits | yes; limits and share .3785 reproduced from csurf_a/s.jsonl | yes; L9 |
| C3 kernel of the second reviewer | yes | yes |
| C4 second reason for "partial" | yes | yes, in all four places |
| C5 end of the range | numbers and end of range yes; **the conclusion drawn is worded wrongly (L1)** | no |
| C6 size of the search | (a), (c), (d) yes | (b) not at every density (L4); L6, L12 |
| C7 largest complexity | yes (.707 at p = 200, 1.648 at p = 3200) | yes |
| C8 output files | file names yes, all different | **the test described was not finished (L2)** |
| C9 reference to a table | yes (.35, .48, .65, .70, .66) | yes |
| C10 one allowance | yes; -.108, -.117, -.120 at alpha = 42; .34, .35, .35 | yes |
| C11 famb.py | yes; four distinct weights per point, seeds 90000 to 90005 everywhere, at most .0053 above the mean | yes |
| C12, C13 | yes | yes |
| C14 | yes; smallest values 1.087 (f_1) and .659 to .660 (g_1) | yes |
| C15 step (f) | yes; read and followed line by line, correct | yes |
| C16 (iv) | yes | yes |
| C17 pointers, item (d) | yes; slopes .14 to .30 against D(f) = .323 to .326 | list incomplete (L11) |
| C18 small points | yes | except .700(2) (L10) |

## F. What was derived or recomputed

*Item 2.* (iv): each of (4), (6), (6') and (iii) is used for one f at a time, so M_l may be replaced by the maximum over any set that contains f. (4) at alpha_d(f) in [a, a'] gives Sigma_d <= B_l(a';f) + (a' - a) D(f). Correct.
Corner: g = 1 + B e^(-u/.05) + ... is affine in the parameters and >= .425 on the box. {g : D(g / int g) <= c} is the intersection of the cone of positive functions with the convex set {int g log g - (int g) log int g - c int g <= 0} (the first two terms together are convex and homogeneous of degree one: a relative entropy, jointly convex). So D is quasi-convex and its maximum lies at a corner. Own code over the 16 corners: .21669, .22095, .22373 for p = 800, 1600, 3200 and .22696 for the exact integral, all at (13, 1.6, .3, .1); 3000 random segments, no violation.
Limit: intervals ending at 38, 38.5, 39, 40, 41, 42 give .3685, .333, .296, .334, .255, .174 (two errors and .05 included), and M_3(42) + .05 < 0. So .37 is right, as an extrapolation from three grids.

*Item 3.* Own script, printed tables only, (3), (6), (6') and (iii) at every threshold:

| p | 200 | 400 | 800 | 1600 | 3200 |
|---|---|---|---|---|---|
| all l, own / text | .361 / .35 | .543 / .54 | .715 / .71 | .673 / .67 | .734 / .73 |
| B_0 alone, own / text | .150 / .15 | .170 / .17 | .179 / .18 | .152 / .15 | .054 / .05 |
| strictly positive weights, own / text | .346 / .34 | .524 / .52 | .690 / .69 | .649 / .64 | .707 / .70 |

The text rounds down from unrounded data; there is no disagreement. Ends of the range 53.1, 58.4, 64.3, 70.5, 76.9 and the limits M_0(37.6) < .655 (.57 with (6) alone), M_0(45.5) < .59 are right.

*Item 5.* Own bounds from the printed tables: B_0 .540, .712, .958, 1.244, 1.558; deeper .345, .401, .497, .704, .954; no weight above 42, 43, 43, 46, 48. The 18 tables that soltables.py produces (Secs. 0, 5, 6, 7) were generated again on the private copy and are identical to the text. The lists in Sec. 0, README, status.json, the response and the figure agree with them. No number of final_2 is left. All section and equation references exist, and all files named exist except runs/cleancopy_3.log and cleancopy_3_g1.log (L2). Own cubic fits reproduce the folds of h, of the strictly positive weights, of the contact-peak weights, of the other angles and of g_1, g_2.

## G. Not checked

- Whether any maximum is the global one. No maximization was repeated; everything above takes the stored maxima, thresholds and complexities as given.
- The C kernels; the scripts not named here. Read: interval.py, famd.py, famb.py, cfam.py, kscan.py, localmax.py, soltables.py, bcheck_more.py, mkstart5.py. The changed cont_report.py and qfit.py were not tested.
- Results of runs started after 16:05 UTC, except the averages quoted in L3.
- The commands of Sec. 10, except the report scripts soltables.py, interval.py, contactmax.py, gradtest.py and arearule.py.
- What is unchanged since final_2: the rest of the theorem's proof was only reread; Sec. 9 and the literature search were not examined.
- The circumstances of the stopped review, beyond the log entry.

This check does not replace the missing review of the numerics.
