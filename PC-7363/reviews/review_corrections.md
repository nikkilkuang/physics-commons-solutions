> AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. (Header added by the submitter; absolute paths of the run's container made relative, see `EDITS.md`.)

# Review of the corrections (PC-007363)

Reviewer: independent referee without prior knowledge of the work, 2026-12-31, started about 14:45 UTC, report finished 15:17 UTC.
Reviewed version: reviews/reviewed_versions/final_2 (solution.md sha256 a5912999..., README.md bd0ef3bc...; both identical to the files in solution and the run folder at 15:17 UTC; status.json was updated at 14:48 UTC, I read the updated file, sha256 d12b40f9...).
Read: task.md, solution.md, README.md, status.json, response_final.md, review_final_T.md, review_M2.md, response_M2.md, solution/code, solution/runs, the figure, the LaTeX of 2109.13645 and 2303.14879, and the logs of the authors' clean-copy tests (runs, repro_test). Not read: log.md, plan.md, draft/.
Own scripts and output: reviews/scratch_C/own. No new simulations were made: everything below is derivation, exact enumeration, or re-analysis of the stored data.

## 1. Verdicts

| point | verdict |
|---|---|
| 1. Proof of the theorem (Sec. 3), step (f) | **PASS.** Every step is correct, also the changed one. Only wording (C15). |
| 2. Comparison logic: (5), (6), (6'), (iii), "How wrong could the maximum be?", finer grids | **PASS WITH CORRECTIONS.** All inequalities and quoted numbers are right. The condition that closes the range of densities is missing in the two "what would spoil it" statements (C5), the size of the search behind the controlling entries is not stated (C6), and one sentence points to the wrong table (C9). |
| 3. Family (F): Sec. 0 item 2, Sec. 6.1 | **PASS WITH CORRECTIONS.** The bound .31 follows from famb.jsonl, and the conclusion follows on p = 800, 1600, 3200. Sec. 0 claims it for "all grids up to 3200 states" and, by omission, for functions on the circle (C1). g_1 and g_2 are not shown to be the maximizers over the stated box (C2). |
| 4. Strictly positive weights | **PASS.** The weights are what the text says, and all folds and margins reproduce. One sentence is missing (C14). |
| 5. Answers to F1-F9 | **PASS WITH CORRECTIONS.** Most are true. Not fully true: F2 (C1, C2), F3 "every quoted bound" (C10), F5 "and in the README" (C4), F6 b and c (C7, C13), F9 b (C2). |
| 6. Consistency of the documents | **PASS WITH CORRECTIONS.** Tables, README, status.json and figure agree with the data. Stated more strongly than shown: C1, C3, C4, C7, and the sentence on the clean-copy test (C8). |

**No finding changes the answer on the grids p = 200 to 3200.** None requires a new computation (C8 requires a repetition of three commands). The first four concern what is claimed, and by whom it was checked.

## 2. Findings, by severity

### C1 (medium, scope). The statement about the maximizers of (F) is claimed on more grids than were examined, and the limit is not discussed

*Sentences.*
- Sec. 0: "This holds ... for a family of bounded functions on the circle, on all grids up to 3200 states (item 2)".
- Item 2: "So no maximizer of Sigma_d in (F) is a maximizer of alpha_d." (no grid named in this sentence)
- Sec. 8: "The statement about the maximizers of (F) on each grid rests in addition on the theorem and on the maxima of B_3".
- status.json: "every member of that family with alpha_d>=37.5 has Sigma_d<=.31" (no grid named).

*What is wrong.*
1. B_3 was maximized over (F) only at p = 800, 1600, 3200 (runs/famb.jsonl). p = 400 is a grid of table 6.1 but is not covered. There the statement is still true, for another reason that the text does not give: the bound for *all* weights is .4012, below Sigma_d(g_2, p = 400) = .4195(9), and alpha_d(g_1, p = 400) = 37.968(6). The margin is only .018.
2. The item is about functions on the circle, but for p -> infinity only the values of two fixed functions are extrapolated. For the maximizers nothing is said. (6') cannot supply it, because it contains r log p: the bound *grows*, .3001, .3017, .3091 for p = 800, 1600, 3200, although the maxima of B_3 fall.

*Repair (derived and computed, Dfam.py).* Use (4) with D(f) instead of its bound: for alpha_d(f) in [a,a'],

    Sigma_d(f) <= M_3(a') + (a'-a) max_(F) D(f) ,

which contains no log p. The largest D(f) over the box is .2167, .2209, .2237 for p = 800, 1600, 3200 and .2261 for p = 12800, at the corner (B,B1,B2,C) = (13, 1.6, .3, .1). With two errors and .01 added this gives Sigma_d <= .324, .318, .318 for alpha_d >= 37.5. Since the maxima of B_3 change by at most .003 from p = 1600 to 3200, "no maximizer of Sigma_d in (F) is a maximizer of alpha_d" can then be stated for the functions on the circle with the same standing as the extrapolated values 37.59 and .424.
Otherwise write "on the grids p = 800, 1600 and 3200" in all four places.

### C2 (medium-low). g_1 and g_2 are not shown to be the maximizers over the box of (F)

*Sentences.* Sec. 0, item 2: "let g_1 and g_2 be the weights with the largest alpha_d and the largest Sigma_d, determined at p = 800". Table of 6.1: "g_1: alpha_d-maximizer", "g_2: Sigma_d-maximizer", with "The parameter box is B in [3.2, 13], B1 in [-.3, 1.6], B2 in [-.6, .3], C in [-.1, .1]". README: "the weights with the largest alpha_d and with the largest Sigma_d (determined at p = 800 ...)".

*What is wrong.* This is the defect of F9 b, which was corrected in 5.3 but not here. From csurf_a.jsonl and csurf_s.jsonl (boxes.py, cdesigns.py):

| surface | B | B1 | B2 | C | share of the box |
|---|---|---|---|---|---|
| alpha_d | 3.21 to 6.76 | -.30 to .79 | -.59 to .10 | -.05 to .08 | 10 % |
| Sigma_d | 6.51 to 12.93 | .00 to 1.59 | -.59 to .30 | -.10 to .10 | 53 % |

38 % of the box lies in neither region. Nothing contradicts the statement (the largest alpha_d among the 90 designs of the second surface is 35.60), but it is not shown.

*Consequence.* None for the conclusion, which uses only that g_1 and g_2 are members of (F). *Correction:* state the regions as in 5.3 and write "the best weights of two fits".

### C3 (medium-low). The independence of the check of the family bound is overstated

*Sentences.* Sec. 8: "Reviewed with own code: ... and the bound for the family (F) (reviews/review_final_T.md)". status.json: "Reviewer T, own code: theorem, ..., maximum of B_3 over the bounded family".

*What is wrong.* review_final_T.md says "famB.py: **kernel of the authors**", and under "What I could not check": "My bound for the family (F) uses the kernel of the authors for B_3 (checked at the best points at alpha = 37.5 with own kernel ...)". So two values were checked with own code (.222(4) at p = 1600, .220(9) at p = 3200). The search was made with own designs but with the authors' kernel, at p = 1600 and 3200 only, and at p = 3200 not at alpha = 39. p = 800 was not examined. Sec. 6.1 describes this correctly ("confirmed two of the values with own code").

*Correction.* Sec. 8 and status.json: "bound for (F) at p = 1600 and 3200, own designs, kernel of the authors, two values with own kernel".

### C4 (medium-low). README and status.json give the missing review as the only reason for "partial result"; the scope is not next to the answer

*Sentences.* README, first line: "Result: no, claimed as a partial result (theta = pi/10, rotationally invariant m = 1 cavity description; an independent review of part of the numerics is missing ...)", and "Therefore no full solution is claimed." status.json: "Answer: no; claimed as a partial result, because an independent review of part of the numerics is missing." response_final.md, F5: "Stated next to the answer in Sec. 0 and in the README."

*What is wrong.* task.md asks about weights on [0, 2 pi). For all bounded functions of a continuous angle "nothing is established" (Sec. 0). That is a second and independent reason for "partial", and it would remain if the missing review were done and passed. Sec. 0 says it next to the answer. README says it only in the fourth item of "Limitations", and status.json only under "open_issues".

*Correction.* Add to both headlines: "shown for the p-state models and for one family of bounded functions; open for all bounded functions of a continuous angle".

### C5 (low-medium). Two statements about what would spoil the conclusion omit the condition that closes the range

*Sentences.* Sec. 5.4: "The deeper bounds leave more room: the comparison fails only if one of the maxima used there is too small by more than .35." Sec. 8: "What is needed is, by (6') for neighbouring densities a < a', M_3(a') < S - r (log p - S)".

*What is wrong.* The comparison also needs a density at which some M_l is negative; otherwise weights beyond the last density are not covered. Sec. 8 lists it for B_0 at p = 200, but not in these two places, and its reserve is much smaller than the numbers quoted: M_3 = -.106 (p = 400, alpha = 43), -.087 (800, 43), -.152 (1600, 46), -.113 (3200, 48), before errors and allowance. For p = 200, M_5(42) = -.014, which is -.002 after errors and allowance, so "no weight has alpha_d(f) >= 42.0" holds with almost no reserve.

*Repair (closure.py).* The range closes without any numerical maximum: B_0 <= log p - alpha D(f), and D(f) >= D(flat) = log(p/(p-2d+1)), so no weight has alpha_d above 53.1, 58.4, 64.3, 70.5, 76.9 for p = 200 to 3200. Combining this with (6) and (6') at all densities of the tables, the comparison holds as long as no maximum used (of B_0 or B_l, at any density) is too small by more than the following amount. All of them may be wrong by this amount at the same time (S lowered and the maxima raised by two errors, no other allowance):

| p | 200 | 400 | 800 | 1600 | 3200 |
|---|---|---|---|---|---|
| B_0 and deeper bounds, h | .361 | .543 | .727 | .673 | .755 |
| B_0 alone, h | .150 | .170 | .179 | .152 | .054 |
| B_0 and deeper bounds, strictly positive weight | .345 | .524 | .703 | .649 | .728 |
| B_0 alone, strictly positive weight | .135 | .151 | .155 | .127 | .028 |

So the text's .36, .55, .73, .79, .76 survive nearly unchanged. At p = 1600 the critical density is then 46.6, at the upper end of the range, and .79 becomes .67. One sentence is enough.

### C6 (low-medium). The size of the search behind the entries that set the bounds is not stated

*Sentences.* Table of M_3 in 6.2, last column "ascents at 37.6" (12, 14, 15, 16). Sec. 8: "On the finer grids ... the search is smaller (tables of 6.2 and 7)". Table text: "k scanned through the best value".

*What is missing (ascents.py, kscan3.py, kbracket.py, kinterp.py; stored data only).*
- The quoted bounds .41, .49, .68, .94 are set by the interval [38.5,40], i.e. by M_3(40), found in 7, 9, 10, 11 ascents. M_3(38) rests on 3 ascents on every grid. The end of the range rests on 7, 3, 4, 6 ascents (p = 400 to 3200).
- The Newton step that measured the gap of .02 was made only at 37.6.
- At p = 800 the annealed patterns end at k = 16 empty pairs, and the largest k is the best (B_3 = .334, .357, .375 for k = 12, 14, 16 at 37.6). The maximum in k is not bracketed there by annealed patterns. A random pattern with k = 19 gives .345.
- At p = 1600, alpha = 40, the entry that sets .68, a parabola through the annealed patterns (.352, .359, .206 at k = 39, 45, 50) has its top at .381, k = 42. Together with the Newton gap this uses about .04 of the allowance of .05.
- "k scanned through the best value" is not true for B_0 at the last densities: p = 3200, alpha = 60: two ascents, k = 35 and 55, -.572 and -.835; p = 1600, alpha = 56: the best k is the smallest tried (12).

*Consequence.* The allowance .05 is sufficient for everything in the data, but with little reserve at one entry. The conclusion tolerates errors of .54 to .75 (C5). *Correction:* give the number of ascents at each density, or at least at 40 and at the last one, and say that .05 also has to cover the scan in k.

### C7 (low-medium). A false statement in the new text of 6.2

*Sentence.* "In fact the largest complexity found, that of h, grows by .19, .25, .26, .22 per doubling of p from p = 200 to 3200". README: "The largest complexity found grows with the number p of states (.70 at p = 200, 1.62 at p = 3200)".

*What is wrong.* h does not have the largest complexity found. The comparison table of the same section has larger values in its last column (.936 to 1.648 for p >= 400), and table 5.1 has h_.75 with .7065(9) at p = 200. Largest fitted values over all stored folds (largest.py, own fit): .7065, .9364, 1.1607, 1.4188, 1.6480, with increments .23, .22, .26, .23.

*Correction.* "the complexity of h grows by ...", and in the README ".71 ... 1.65" or "the complexity of the diluted weight".

### C8 (low-medium). Three documented commands fail when Sec. 10 is followed in order; the sentence on the clean-copy test says more than its log

*Sentences.* status.json: "Clean-copy test of all documented commands passed at 2026-12-31 14:46 UTC." Sec. 10: "All commands are run inside `solution/code`", with `bound0.py ... out.jsonl` as the first run and later "`python3 qfit.py out.jsonl` fits the fold", `python3 cont_report.py out.jsonl`, `python3 famb.py report out.jsonl`.

*What is wrong.*
- 14 command lines of Sec. 10 append to the same file out.jsonl. Once bound0.py has written its row there, the three report commands stop: qfit.py and cont_report.py with KeyError 'name', famb.py report with KeyError 'stage'. I reproduced this with stored rows (own/mixtest); with a separate file each of the three works.
- The log of the 14:46 test (runs/cleancopy_2.log, 21 runs, all passed) contains the first block of Sec. 10, mkeps.py, one qrun.py and a reduced famb.py run. The 20 lines under "Single measurements" are otherwise not in it. They were run afterwards (repro_test/out_single, 14:48 to 14:58 UTC): 16 of 18 passed, and the two that end with a report failed for the reason above. The failure of qfit.py is not visible there, because it was not run.

*Correction.* A different output name in each line, a repetition of the three lines, and a sentence in status.json that says what was tested. No number of the text is affected.

### C9 (low). A reference to the wrong table

*Sentence.* 6.2: "So on every grid every weight that maximizes Sigma_d, or comes within the margin of the last but one column, has a threshold below 37.5".

The table "Strictly positive weights" was inserted between the comparison table and this sentence. Its last but one column is p = 1600. Write "within the margin for l <= 3 of the comparison table (.35, .48, .66, .73, .68)".

### C10 (low). Two different allowances for M_3 at p >= 400

*Sentences.* 6.2: "All bounds for p >= 400 in this document therefore contain an allowance of .05 for every M_3". Sec. 0: "(.01 at p = 200, .05 for p >= 400, Sec. 6.2)". response_final.md, F3: "of every quoted bound: .05 for M_3 at p >= 400".

6.1 uses .01 for the family (F) at p = 800 to 3200. The smaller value is justified there, because (F) has four parameters, but the sentences are false as written. .01 is also smaller than the leave-one-out error of the surface (.011 to .014) quoted in the same paragraph. The better argument is the room: the maxima could be larger by .13 (alpha = 38; .17 or more at all other densities up to 40) before the comparison with g_2 fails. With .05 the bound would be about .34 to .35, still below .42, but the range would have to be closed at a density above 41, because M_3(41) + .05 > 0.

### C11 (low). Description of famb.py

*Sentence.* 6.1: "the three best points of the refitted surface and the three best designs re-evaluated with six times as many samples; largest of these six values quoted".

- The three surface points are one point. In all 18 cases their coordinates agree to 2 x 10^-5 of the box width (famthree.py). So four weights are evaluated, one of them with three seeds, and this one always wins.
- The same three seeds are used at every density and grid, and the same one of them gives the largest value in all 18 cases. The errors of the 18 entries are therefore correlated. The quoted values are high by about .003 to .007, which is on the safe side.
- At all 18 densities the maximum of B_3 lies on the edge B1 = -.3 of the box. The text says this only for g_1. The bound .31 belongs to this box, not to a wider one.

### C12 (low). "The only region where a larger value is possible"

*Sentence.* Sec. 8 and status.json: "259 of them from the boundary of the only region where a larger value is possible".

This is true only for the 140 starts at alpha = 38.9 (level .425, maximum .418). For the other 119 the ball belongs to the levels .67, .45 and 0 at alpha = 37.6, 42 and 45.5, far above the maxima .529, .166, -.126. Its relative entropy is .0233, .0156, .0166, where "a larger value is possible" would need .0270, .0224, .0194. Write "of the region in which a value would change the conclusion"; for alpha = 42 give the level .45.

### C13 (low). A value of the authors attributed to the second reviewer

*Sentence.* 6.2: "The second reviewer tested this with own code ...: just above the threshold Sigma = .636(5), .825(3), 1.120(5) for p0 = 200, 400, 800".

The middle value is the authors' own fold (table "A fixed pattern has a limit", p = 1600), and the review marks it "(fold of the text)". So only the two outer values are independent, and the middle one is at the threshold, not above it.

### C14 (low). For the class f > 0 the weights with a large threshold must be strictly positive too

Sec. 1: "the weights to which they are compared are given in both versions, with zeros and strictly positive". The conclusion for the class of 2109.13645 also needs a strictly positive weight with alpha_d >= 37.5, and this is not mentioned. It is true: the smallest values at allowed distances are 1.09 for f_1 and .66 for g_1 on all grids (minvals.py). One sentence in 5.4 or 6.2.

### C15 (low, wording of the proof). Step (f)

- "the law of the same posterior nu without conditioning on the true value of x": in (a) a posterior is "seen from the true value of x", and in these coordinates the unconditioned law is P_l itself. Say "in fixed coordinates, x uniform; equivalently the average of P_l over the p shifts". I checked this equivalence numerically.
- R denotes three things: the recursion (R), the reference measure R of Sec. 2, and R_l.
- "Each term is an average of entropies of posteriors": L(P,P) is one only as a combination, I(x_1;Y_2) - H(x_1|Y_1) + H(x_1|Y_1,Y_2). Shorter: L = int dR Z log Z, with Z log Z bounded and continuous.
- "therefore R_l converges weakly" uses that differences of convex functions are dense in the continuous functions on the simplex.

### C16 (low). (6') and (iii) for a family

Both are stated with M_l = the maximum over *all* weights, and 6.1 uses them with the maximum over (F). This is valid, because (4) and the argument of (iii) hold for each f separately. One sentence: "the same holds for every subset of weights".

### C17 (low). Where the missing review should be mentioned

Sec. 0 (Status), Sec. 8, README and status.json say clearly that the search for the maxima has not been repeated by anybody else. The bold conclusions of 5.4 and 6.2 and the last sentence of Sec. 7 do not. A pointer to Sec. 8 is enough.
The list "Not repeated by anybody else" in Sec. 8 omits runs that are newer than the second review: the family at p = 800, and the folds of the strictly positive weights on the finer grids and at the other angles. For the finer grids an independent check does exist and is worth citing: the second reviewer's own-kernel values .868(4), 1.077(5), 1.267(5), 1.484(5) at (p, alpha) = (400, 15.5), (800, 17.0), (1600, 18.5), (3200, 20.0) fit the new folds, .873, 1.123, 1.381, 1.596 at 15.47, 16.79, 18.12, 19.58, with slopes .14, .22, .30, .27 per unit of alpha, all below D(f) = .32 to .33, as (4) requires.

### C18 (nits)

- 5.4: "M_0(37.6) < .667": the exact limit is .6665, and .656 if Sigma_d(h_.85) is lowered by two errors. [37.5,37.6] is not mentioned there (its limit .688 is weaker).
- (5): "min_l" over infinitely many l should be "inf_l".
- Sec. 4: "g_2 at 31.5.. Diluted weights" (double period).
- Sec. 4, second review: "(1), (2), (2'), (3) by exact enumeration (4000 cases, p = 2 to 7)": the 4000 cases belong to (1) and to L = I(Y_1;Y_2); the others were tested for p = 3 to 7 without a number. The same in status.json ("inequalities (4000 exact enumerations)").
- Sec. 8: "Items 1 and 2 ...: *only* on fold runs of explicit weights", followed by "rests in addition on the theorem".
- Figure 1, right: at p = 200 the deeper bound is from B_1 to B_5, not from B_3.
- 1.046(2), 1.388(2) in Sec. 4 against 1.045, 1.389 in 6.2 for the same runs; M_0(38.9) = .418(1) in the text of 5.4, .417(1) in the table; Sigma_d(h_.85) = .700(2) in 5.4 and Sec. 8, .700(5) in Sec. 0 and 6.2.
- 6.2: 83 % at p = 400 belongs to the end point of the ascent; for the entry with the largest B_3 it is 81 %.
- "grids of 200 to 3200 states": five grids, a factor of two apart.
- README and Sec. 7: "positive weight ... at the forbidden distances" can be read as |x| < theta. Write "at the distances emptied in h".
- `python3 qfit.py` from the command line fits parabolas, while the tables use cubics. The last digits differ (.8757 against .873 for the strictly positive weight at p = 400). Say so in Sec. 10.

## 3. Answers to F1-F9 (point 5)

| finding | is the answer true? |
|---|---|
| F1 | Yes. All numbers reproduce; class remark, paragraphs, table rows and README are there. |
| F2 | Yes for the wording about two fixed functions and for the bound on three grids; see C1, C2. |
| F3 | Yes for the bounds over all weights (.35, .41, .49, .68, .94 reproduced; M_3(43), M_3(44) at p = 400 from 7 ascents each). "Every quoted bound" is not true (C10). |
| F4 | Yes. .667, .578, .77, 1.47 are correct; the closing condition is missing (C5). |
| F5 | Sec. 0 yes; README only under Limitations (C4). |
| F6 | a yes (all ten numbers recomputed); b see C7; c see C13. |
| F7 | Yes, the repair is correct. |
| F8 | Yes. |
| F9 | a, c, d, f to o yes. b only for 5.3 (C2). e yes, with 81 % instead of 83 % for the largest B_3 at p = 400. |

## 4. What I verified independently

**Theorem and inequalities (own derivation of every line; own exact enumeration, stepf.py, for five small models with p = 3, 4, 5 and l = 0, 1, 2).**
- P_l(dnu) = p nu(0) R_l(dnu), and R_l is the average of P_l over the p shifts: deviation at most 9 x 10^-12.
- For 2000 random convex functions per model E g never increases with l under R_l. Under P_l it increases for 790 to 1240 of the 2000. So the old sentence was false and the new one is right.
- E log Z[P] = 2 alpha L(delta_0,P) - I(x; observations): agreement to 10^-10.
- By hand: (a) to (e), (2'), (3), (3'), (4) with both parts of its proof, right-continuity of P* in alpha, (B), (5), (6), (6'), (iii), and the added remark Sigma_d >= 0. All correct. I found no hidden assumption: zeros of f are harmless (L <= D(f) < infinity), and no supremum has to be attained.
- check_bound.py and check_identity.py rerun, with the results stated in the text.

**Comparison (own code room.py and closure.py, numbers typed from the printed tables; interval.py rerun).**
- All bounds: p = 200 .5404 and .345; >= 38.9 .420 and .233; >= 34.5 .532; p = 400 .712, .401; 800 .958, .485; 1600 1.244, .674; 3200 1.558, .933; p = 160 .519; p = 300 .736. The quoted values are these, rounded up.
- Limits .6665, .578, .7699, 1.4676. Rooms .55, .73, .79, .76, and .53, .71, .76, .74 for the strictly positive weights. All ten margins of the comparison table and all ten of the strictly positive table.

**Family (F).**
- famb.jsonl: 3564 evaluations, 18 pairs (p, alpha) with 128 + 64 + 6 each, all inside the box, l = 3. Own (6') gives .3001, .3017, .3091 and no member with alpha_d >= 41.
- A second analysis of the same evaluations with a Gaussian process instead of the cubic surface (gpfam.py): the largest mean lies .003 to .007 below the quoted maxima, and the largest mean plus three standard deviations is also below them. The values that would spoil the comparison are .32 to .34 (alpha = 38 to 39) and .22 to .26 (40).
- csurffit.py and surffit.py reproduce the fitted maximizers. The extrapolations of 6.1 follow from the table. The planted runs of g_1 decay at alpha = 37.5 on all four grids (stored log).

**Strictly positive weights.**
- All nine .npy files are symmetric, have mean 1, vanish exactly for |a| < d, are positive at every allowed distance, and have the ratio .001, .003 or .01 to the other values. They are the stated diluted weights, and mkeps.py regenerates them.
- Own cubic fits of the stored folds: Sigma_d = .685, .873, 1.123, 1.381, 1.596 at 16.80, 15.47, 16.79, 18.12, 19.58; eps = .003 and .01: .669 at 17.00 and .636 at 17.52; other angles: .616 at 10.31 and .922 at 27.60. All minima lie inside the measured window. alpha_KS/alpha_d is between 1.38 and 2.28, so the transitions are discontinuous.
- The LaTeX of 2109.13645 supports the class remark ("H_1 = O(1)" acts on the acceptable configurations only).

**Documents.**
- soltables.py regenerates every row of every table literally. figure.py regenerates the figure pixel by pixel. The short lists in README and status.json agree with the tables. Every file named in the four documents exists. "Thirty times" and "in progress" are gone everywhere.
- The numbers of 6.2 on p exp(-2 alpha D), log p - alpha D and 83, 66, 60, 56 %; the counts 259 = 56 + 140 + 42 + 21 and 37; the four largest single values of the ball search.

## 5. What I could not check

- Whether the maxima of B_0 to B_5 over all weights are global, and the thresholds and complexities themselves. This was out of scope, and the documents say it is not independently reviewed (C3, C17 for the exceptions). My verdict on point 2 is conditional on these maxima, with the tolerances of the table in C5.
- The maximum of B_3 over (F) beyond the stored evaluations. Both analyses use the kernel of the authors.
- quick_check.py, check_convex.py (stored log read, not rerun; stepf.py tests the same claim exactly), the search part of famb.py, and the Monte Carlo runs. The commands that I ran in my copy (soltables, tables, interval, figure, surffit, csurffit, famb report, fullreport, check_bound, check_identity, mkeps) worked. For the simulations I only read the logs of the authors (C8).
- Everything that refers to log.md or plan.md, the history of the stopped review, the literature search, and statements in Sec. 9 on papers other than the two sources.
