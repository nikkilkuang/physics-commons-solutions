**May the deliverables be handed over as they are? Yes after the corrections listed.** No finding touches a statement or a proof. This verdict is for `reviews/material9/new/`. Findings 1 to 5 (sentences in `status.json`, `README.md`, the novelty note and the last paragraph of Section 3.6 of `extension.md`) should be corrected before the release; the others are small. The author made the corrections while I was working. I compared that state (12:48 UTC, check sums in Section 8) with the material: it may be handed over as it is.

sha256 of the files that I read: `README.md` b08464ffa8f749cbe2282de647abbe9694e51adaa9a161b91bbfeba9ed953c82, `solution/extension.md` 788efa40c205d0e5841861aef2659a5eac537272bf6ef93cb90dc2eba00d9f66, `solution/slope_bound.md` 4ee7a363b337c0f15f5ee170dd8fda5afa133360f7edcb2cf31d454cd5aeab30. Also read: `status.json` 1affba9c9bbfb4fb..., `plan.md` bc1afde1dbf9b8ee..., `solution/solution.md` 54a9c42d8eea9da5..., `solution/notes/novelty_extension.md` c1b958c980d1c4dc...

Start: Fri Jan 1 12:04:47 UTC 2027. End: Fri Jan  1 13:05:24 UTC 2027.

Referee: AI agent (Claude Opus 5.6) with a fresh context. Programs and outputs: `reviews/ext_W/`.

## 1. Findings

Kinds as in the instructions. In the order of importance.

**1. `status.json`, `open_issues`, third entry: "solution/solution.md is unchanged since the reviews and since the submission as #17213". ERROR.**
Reason: both referees read the version b1cc27b94ed0... (they quote the hash). The present file is 54a9c42d8eea...; it was changed at 21:46 UTC on 2026-12-31, when their seven remarks were worked in. I compared the two versions: Sections 0, 1.2, 1.3 (one remark, Figure 1), 2 (credit), 5.3 ("bounded inverse theorem"), 9, 10 and the references are different; no statement, no formula and no step of a proof; programs, centres and outputs of the main result are identical to the reviewed ones. So the error has no consequence for the mathematics, but the sentence says that the referees saw this file. (Its source is the entry in `log.md` "byte-identical to the backup of the reviewed text (sha256 54a9c42d...)". The two edits named in the repair are those that the saved text of #17213 mentions.)
Repair: "Main result: no open issue. After its two reviews only wording, credit, remarks on earlier work, one name in the list of inputs and Figure 1 were changed in solution/solution.md (2026-12-31 21:46 UTC; compared in reviews/review9_last_check.md). The file is unchanged since then; #17213 is this text with two small edits." Add a correcting line to `log.md`.

**2. `README.md`, Reviews, row `review3_final.md`: "the rewritten text as a whole | yes"; `status.json`: "for the rewritten text as a whole (review3_final.md): all 'yes, proved'". OVERSTATED.**
Reason: the verdict of that report is "Given Proposition 3.3, Proposition 5.1 and Lemmas 4.1 to 4.5, Theorem E is proved by this text: yes", together with "Changed places in Sections 4 and 5: correct". Sections 3.4 to 3.6 and the program were "only read for the interface". (These parts have their own reports, so no part is without a review. `plan.md`, row E-G, has the same shortening.)
Repair, README: "extension: the rewritten text, with Propositions 3.3, 5.1 and Lemmas 4.1 to 4.5 taken as given; the changed places in Sections 4 and 5 | yes". status.json: "and for the rewritten text, given Propositions 3.3, 5.1 and Lemmas 4.1 to 4.5 (review3_final.md)".

**3. The second certificate: `README.md`, row `review5_second_program.md`; `extension.md`, last paragraph of Section 3.6; `status.json`, "program checked in reviews/review5_second_program.md". UNCLEAR.**
Reason: that report checked the version *before* the corrections (own_cert.py 61d83331..., own_strip.py 250d865b...). The version that ran (2611e6b4..., 36e6806a...) was corrected by the author of the text, who also wrote the driver; only `log.md` and, for the driver, the docstring of `own_all.py` say so. A reader must think that the program ran as a referee had left or approved it. I have now checked the corrections, the driver and the output (Section 3), so the claim itself is right.
Repair, README: "With the corrections recommended there (made by the author, checked in `review9_last_check.md`) it verified all 479 strips (...)". `extension.md`: "With the corrections recommended there, which the author of this text made and which are checked in `reviews/review9_last_check.md`, it verified all 479 strips of the partition in `strips.json` (21618 cells of its own, ...)". `status.json`: "program checked in reviews/review5_second_program.md; the corrections, made by the author, and the driver in reviews/review9_last_check.md".

**4. `README.md`, Reviews, last sentence: "What was changed after the last report (title, explanations, the repaired test, this file) was not read by a referee." OUTDATED, and it was incomplete.**
Reason: these changes are read now. The list left out the changes in `solution.md` after its two reports (finding 1), the corrections of the passages on μ ≤ π/2 after `review5_literature.md`, and the new paragraph in Section 3.6 of `extension.md`. I have read all of them.
Repair: a new row "`review9_last_check.md` | what was changed after these reports, in all texts; the corrections and the output of the second certificate program; this file, `status.json`, `plan.md` | no error in the changed statements and proofs; thirteen findings on the accompanying files, tests and notes", and as the last sentence "After this report only the corrections listed there were made."

**5. `solution/notes/novelty_extension.md`, Section 4 (changed after review 8): "For $c=0$ the bound $P'\ge4$ is a part of `solution.md` (#17213), and $P'>4$ follows from $L'>0$ (#148 and #11278)". ERROR WITHOUT CONSEQUENCE.**
Reason: `solution.md` proves the strict inequality: Proposition 6.1(i) says "$P'(\alpha)>4$ for all $\alpha>\pi/2$", and Theorem 1(c) has "$>4k+1$ if $k\ge1$". The sentence in the version of review 8 was right.
Repair: "For $c=0$ the bound $P'>4$ is a part of `solution.md` (#17213, Proposition 6.1(i)); it also follows from $L'>0$ (#148 and #11278), because $L>4$."

**6. `extension.md`, Section 9, table of tests, rows `recompute_curve.py` ("for 30 cells in 10 strips") and `sample_cells.py` ("at 107 random points ... the zeros of $H$ agree with the time integration"). UNCLEAR (tests only, not a step of the proof).**
Reason: this is the hole that review 8 (no. 3) found in the supplement; it also exists in the extension. In `data_extension/tests/recompute_curve.txt` $R_4$ is `nan` in 7 of the 30 cells (the script discards its own value if it is below $10^{-10}$), so it was compared in 23 cells. In `sample_cells.txt` the last column is `nan` at 14 of the 107 points (the script integrates in time only for $\alpha>2.2$).
Repair: "$T_4$ and $R_4$ of the program are 1.4 to 48 times too large ($R_4$ in 23 cells; in the other 7 it is below $10^{-10}$, too small for this test)", and "the zeros of $H$ agree with the time integration up to $2\cdot10^{-13}$ (at the 93 points with $\alpha>2.2$)".

**7. `plan.md`, row E-H: "VERIFIED: 798 boxes 04:55 UTC". ERROR WITHOUT CONSEQUENCE.**
Reason: by `log.md` the run at 04:55 had 342 boxes; the version with 798 boxes is from 05:33. In the same row, "refereed 08:09 and 09:10 UTC": these are the times at which first versions were seen; the two reports end at 08:17 and 09:21. (Likewise "(02:05 UTC)" for the report on the curve in rows E-B and E-G; it ends at 03:14.)
Repair: "798 boxes 05:33 UTC"; "refereed 08:17 and 09:21 UTC"; "(02:05 UTC, final version 03:14 UTC)".

**8. `plan.md`, Section 3, item 2: "a program written by a referee: requested in the review." OUTDATED.**
Repair: "a program written by a referee verified all 348 cells (`reviews/review1_computer.md`)." Item 7 should name this report.

**9. `README.md`, Reviews, first sentence: "the programs of the referees in its subfolders". ERROR WITHOUT CONSEQUENCE.**
Reason: the programs of `review1_analysis.md` are in `scratch/review_v1/A/work/`, as the report says; `scratch/` is not in the table of files.
Repair: copy this folder to `reviews/review1_analysis_code/`, or add "(those of `review1_analysis.md` in `scratch/review_v1/A/work/`)".

**10. `README.md`, Reviews, row `review4_changes.md`: "yes". UNCLEAR.**
Reason: this referee was not asked whether a theorem is proved, but whether the changes are right. The report says "mathematically correct" and has 16 findings on wording and credit, among them two overstated sentences and one wrong theorem number. `status.json` has the right words.
Repair: "no mathematical error; 16 findings on wording and credit".

**11. `README.md`, Limitations: "Nothing is said about stability, connecting orbits, or the monotonicity of L itself for large α (only of αL)." UNCLEAR.**
Reason: this reads as if $L'>0$ were proved for moderate α in all cases. For $c>0.34$ only $(αL)'>0$ is proved, also for moderate α ($L'>0$ follows only in the mode ω of Proposition 3.3, that is, for $c\le0.34$); `extension.md`, Section 8: "We do not prove that $L$ itself increases for $0<c<1$."
Repair: "Nothing is said about stability or connecting orbits. That L itself increases is proved here only for c ≤ 0.34 and moderate α; in all other cases only αL is treated."

**12. `status.json`, `novelty`: "New: ... (2) the same for the whole class 0<c<=1". UNCLEAR.**
Reason: two sentences later the same field says "Known before: c=1".
Repair: "(2) the same for 0<c<1".

**13. `README.md`, Reviews, text after the table: "Two remarks without consequence about `certify_slope.py` (nos. 7 and 8 in `review6_slope_moderate.md`) are answered in the text of the supplement". ERROR WITHOUT CONSEQUENCE.**
Reason: only the first half of no. 7 (rounding to the nearest decimal) is answered, in S8. The second half is not: the number after "error <=" in `slope_output.txt` is the rounded midpoint of a ball, not an upper bound.
Repair: add in S8 after "are rounded to the nearest decimal": "; the numbers after 'error <=' are rounded midpoints of balls, for information only (the program uses them only to choose the mesh)".

## 2. Task 1: what was changed after review 8

I read every line of the diff between `material8/` and `material9/new/` (`solution/` and `README.md`). Changed are: `README.md`; `extension.md` (only the new last paragraph of Section 3.6); `slope_bound.md`; `notes/novelty_extension.md`; `code_slope/tests/recompute_near.py` and its output; one row of `data_slope/tests/plant_near.txt`; the two lists of check sums. No program of a proof, and no output of such a program, is different. `NEW_SHA256SUMS`: 87 files, all OK. Until 12:44 UTC the files in `` were identical to `material9/new/`.

**(a) The nine findings of review 8** are resolved in substance:

| No. | Where | Result |
|---|---|---|
| 1 | new section Reviews of `README.md`; names the wrong factor in `large` and nos. 7, 8 of review 6 | resolved; for the new section see findings 2, 4, 9, 10, 13 |
| 2 | `README.md`, Reading order: three places that the second half uses from the first | resolved, true |
| 3 | function `sixth` in the test | resolved for the supplement, see (b); the same hole is in the extension, finding 6 |
| 4 | S1, paragraph after the table of the four parts | resolved, true |
| 5 | S6.7, item 7 | resolved, see (c) |
| 6, 7 | S8 (no hashes in `slope_output.txt`, recalculated blocks, rounding); S2(d) (why $\tau>0$) | resolved, true, see (c) |
| 8 | title, first bullet of S1, `README.md` (method 4, table of files) | resolved |
| 9 | (S35) | resolved |

**(b) `sixth` is right.** By hand: with $Y=\sqrt c\,y$ the equation has the factor $(1+y)(1-cy)=1+\sqrt\rho\,Y-Y^2$, the coefficients of $Y$ are $\sqrt s\,z_k$ (odd) and $4\sqrt\rho\,s\,z_k$ (even), and division by $\sqrt s$ and $4\sqrt\rho\,s$ gives exactly (S14). The sixth derivative is Cauchy's integral over the circle with radius $\frac12$ (weight $720\cdot2^6/24$ and $u^{-6}$ at 24 points); the nodes, $\omega=(\alpha_m+Td)\tau$ and $\rho$ are those of the cell. Own calculation (`sixth_own.py`): (S14) evaluated literally with truncated power series in 300 bits. Relative difference to `sixth` in the $\ell^1$ norm at most $4\cdot10^{-57}$ at 21 points of three cells. Quotients (bound of the program)/(own value) for the first two cells: $T_6$ 5.053 and 11.283, $R_6$ 12.642 and 12.863, as in the recorded table. I ran the script again for all seven cells; every number agrees with `recompute_near.txt`. The changed row of `plant_near.txt` ("factor 720 ... 4 lines") is reproduced.

**(c) The new sentences in `slope_bound.md`.**
* S1, what is computer-assisted: true. S1, what S4 to S6 use from S2 and S3: complete. In the text, Lemma S.2 (S4), the remark after Proposition S.3 (S6.1) and `numbers` (S6.7) are the only references back; in the programs, `check_near_one_tail.py` imports only `numbers`, and `certify_near_one.py` imports nothing from the first half.
* S2(d), parenthesis: true; the program requires $\bar\tau-\frac E{16}>0$ on the whole cell.
* S6.7, item 7: the substitution is allowed. $\bar F$ enters Lemma S.11 and $\mathcal M_0,\mathcal M_1$ only as a bound for $|F|$. I checked the numbers of the item by hand.
* S8: true. The stored copies `run_programs/` differ from `code_slope/` only in comments, docstrings and three error messages (own comparison of the syntax trees); the hashes at the head of `near_output.txt` are those of the stored programs; the statement about 48 blocks is that of review 8; the last column of the table in S2, calculated again from `slope_blocks.jsonl`, is rounded down in all seven rows (all other columns and the table in S5 agree as well).

**(d) Corrections that were made after earlier reports and had not been read again:** `solution.md` (finding 1) and the passages on $\mu\le\frac\pi2$ in `extension.md`, the novelty note and `README.md`. The only new mathematical statement in `solution.md` is a remark in Section 9 (not used in the proof): the planar curves of the constructed branch cover $\mathbb R^2\setminus\{0\}$. It is right: the winding number about a given point is 0 near the Hopf point and 1 for large $\alpha$, and the curves depend continuously on $\alpha$. All 13 corrections of `review5_literature.md` are in the texts. The 16 findings of `review4_changes.md` are worked in too.

## 3. Task 2: the second certificate

**(a) The corrections: right.** `own.py` is unchanged. Finding 1: all maxima that enter a bound (`Z0`, the norm of $A$, `K`, the remainders of the phases) are now formed by `largest` with `arb.max`; I tested it with ties below double precision, overlapping balls, NaN and infinity (NaN and infinity are refused). The factors $1+2^{-40}$, $1+2^{-30}$ that were dropped are no longer needed. Findings 2 to 4: `check` with `sys.exit` instead of `assert`, comparison with table (3.1), hash of the four programs in every line. Finding 5: "(part)" if the run does not begin at the Hopf point (and a run that I stopped after five cells prints "(part)", not VERIFIED). Finding 6: `check_chain` tests the beginning at $\frac\pi2$, no gap, the same nodes on common edges, the direction and the end. Finding 7: `need` instead of `assert` for the centres and for $A$. No new error; the `assert`s that are left concern only proposals (Newton, step length, padding).

**(b) The driver.** With a stub in place of `own_strip.py` I tried 18 cases (`stub/driver_tests.txt`): a strip that returns False or None, raises an exception or `SystemExit`, is only a part, or reports other end points; a missing, doubled, failed or foreign line in the output file; a list with a gap, with another end, another $a_0$ or another path parameter; `python -O`; a program file that changes during the run. The last line "ALL STRIPS VERIFIED" appears only in the two cases in which it is right (everything good; a missing line is calculated again).

**(c) The output** (`strips/check_all.txt`; own program, nothing imported from the driver): 479 lines, every strip exactly once, all verified; one version hash, 2123008c70010b6e..., equal to that of the present four programs; end points, path parameter and $a_0$ equal `strips.json` and table (3.1); no gap from 0 to 1. 21618 cells, largest $Z$ 0.948 (strip 122), smallest margin of (3.12) 0.0064 (strip 477); `all_strips.err` is empty; the output ends at 12:04:01 UTC. So the quoted numbers are right. ("340779 s of CPU time" in the last line is running time and includes a pause of 3.5 hours; it is not quoted in the texts.)

**(d) Strips that I ran again:** 21 strips from all parts of [0,1], 1126 cells. Number, interval of c, cells, time: 0 [0.0, 0.0011] 184, 1821 s; 14 [0.020121, 0.022025] 143, 1602 s; 30 [0.060379, 0.063587] 95, 849 s; 45 [0.115576, 0.119701] 63, 480 s; 60 [0.179603, 0.183766] 49, 277 s; 87 [0.27699, 0.28] 42, 180 s; 105 [0.306139, 0.307608] 46, 210 s; 122 [0.330143, 0.331492] 49, 219 s; 129 [0.339448, 0.34] 46, 188 s; 130 [0.34, 0.3412] 29, 147 s; 165 [0.390007, 0.391708] 25, 158 s; 200 [0.463806, 0.466455] 20, 75 s; 238 [0.596041, 0.600301] 18, 63 s; 265 [0.7093, 0.7124] 22, 91 s; 293 [0.7961, 0.8] 24, 83 s; 310 [0.824, 0.8255] 33, 127 s; 350 [0.884, 0.8855] 35, 126 s; 400 [0.9318, 0.932632] 55, 228 s; 440 [0.965729, 0.966595] 52, 228 s; 477 [0.998345, 0.999243] 48, 185 s; 478 [0.999243, 1.0] 48, 186 s. The result line, the line before it and the messages of the failed tries are identical to the record in every digit; only the running times are different. Strip 0 is one of the 14 strips (0 to 13) during which the run was paused for 3.5 hours.

## 4. Task 3: README.md, status.json, plan.md

Compared sentence by sentence with the 15 reports, the data and (for times) `log.md`. Apart from findings 1 to 4 and 7 to 13 I found everything in order, in particular: the table has one row for each of the 15 reports; 440 and 14 strips, 28 statements, four misleading places, nine findings; 348, 35031, 67447, 1913 and 21618 cells; 479 strips, 2304 and 154 blocks; 997, 798 and 960 boxes; largest $Z$ 0.972; 35 planted errors, all noticed (14 + 21); 102 planted, 100 noticed (17 + 38 + 47); the times 21:46, 00:18, 03:09, 08:42, 09:40, 10:58, 12:04 UTC; about 64 h and 16 h (63.5 and 16.4 from the data), 10 to 13 h (13.3); every file that is named exists. The statements on $c=0$, $c=1$, $0<c<1$ and $\mu\le\frac\pi2$ agree in `README.md`, `status.json`, `extension.md` (Sections 0, 1.2, 8), `slope_bound.md` (S1) and `solution.md` (Sections 0, 1, 9), except for finding 12. Limitations that the reports name (Arb, python-flint, numpy and BLAS are trusted; Cao 1996 not opened; preprints known only from abstracts) are stated.

## 5. Task 4: reproduction

In a writable copy of `solution/`, with one process each. All commands work as described.

| Command | Result | Time |
|---|---|---|
| `data_extension/SHA256SUMS` (31 files), `data_slope/SHA256SUMS` (37 files) | all OK | |
| `certify_curve.py ../data/centers.json 1` | ALL 348 CELLS VERIFIED; output identical to `curve_output.txt` | 193 s |
| `check_tail.py` | output identical to `tail_output.txt` | < 1 s |
| `check_tail_family.py 1000 1 tail.json` | VERIFIED, 997 boxes; `tail.json` identical | 23 s |
| `certify_family.py all part.json 1 0/20` | VERIFIED (part): 24 strips, 1818 cells, max Z 0.969; all entries of `part.json` equal every 20th entry of `data_extension/strips.json`, except the times | 1408 s |
| `check_slope_tail.py 1000 1` | VERIFIED, 798 boxes; text identical except for the time | 19 s |
| `check_near_one_tail.py 1` | VERIFIED, 960 boxes; text identical except for the time | 69 s |
| `certify_slope.py alpha 0.5 0.505 0 4.85` | ends at 3.3389, 37 cells, all end points as in `slope_blocks.jsonl` | 30 s |
| `certify_near_one.py 0 0.005 0 4.5` | 18 cells; the end points before 4.5 as in `near_blocks.jsonl` | 59 s |
| `tests/compare_slope.py 1` | ALL INEQUALITIES TRUE; output identical | 17 s |
| also (Section S7): `recompute_slope.py`; `compare_near_tail.py 20 1`; `recompute_near_tail.py 1 12` | outputs identical to the stored ones | 33 s; 114 s; 89 s |
| also (`extension.md`, Section 9): `recompute_curve.py 1`; `sample_cells.py 1` | outputs identical to the stored ones, with the `nan` entries of finding 6 | 128 s; 125 s |

## 6. What I did not check

* The proofs, except where a changed sentence uses them. The mathematics of `own_cert.py` beyond the changed lines (see `review5_second_program.md`).
* The complete runs of `certify_family.py`, `certify_slope.py`, `certify_near_one.py` and of the second certificate: for the strips and blocks that I did not run I rely on the records.
* Statements about the literature against the sources, the state of Physics Commons, all links (no network), and the records of the earlier searches. For the search of 12:05 UTC see Section 8.
* Arb/python-flint, numpy, BLAS, the processor. The second certificate uses the same Arb as the first one.
* The other tests (`sample_*`, `plant_*` except one case, and those of the extension except two): only outputs and, in part, the code.
* `prior/`; `log.md` only in part.

## 7. Conditions

At most four computing processes at the same time, except for about four seconds at 12:24 UTC (five, by mistake); comparisons of a few seconds ran in addition. I changed no file outside `reviews/ext_W/` and this report. One deviation: by mistake I wrote a temporary file `/tmp/a_list` and removed it in the same command. I also read files that are not on the list of material: `task.md`, `solution/` (comparison with `material9/new/`), `scratch/review_v1/` (for finding 1), `scratch/stretch/lit/gh4/` (the saved text of #17213) and `scratch/novelty/final1205/`.

## 8. Addendum: the corrected files (state of 12:48 UTC)

The author read the first complete version of this report and corrected the files in ``. I compared them word by word with the material at 13:00 UTC (`ext_W/addendum/`). sha256: `README.md` 88cf8f8c7a96cbb0..., `status.json` dbe689a8d50ae406..., `plan.md` 8974395ad28341a6..., `solution/extension.md` a61379a0e7571799..., `solution/slope_bound.md` 40da63e8980b3932..., `solution/notes/novelty_extension.md` 9b021a1feb38d2fb..., `solution/code_extension/tests/recompute_curve.py` 8a52668e032d5ef2...; `solution/solution.md`, all programs of the proofs and their outputs are unchanged. The check sums in `solution/` (31 and 37 files) are right.

* **The corrections of all 13 findings are made, and they are right.** For finding 9 the programs are now in `reviews/review1_analysis_code/` (identical to the folder in `scratch/`). Only the last part of finding 7, which I added later (the time 02:05 UTC in rows E-B and E-G of `plan.md`), is not worked in; this does not matter.
* **One correction goes beyond my repair (finding 6):** `recompute_curve.py` has a new function `fourth`, which calculates $T_4$ and $R_4$ with 400 bits in all 30 cells. It is right. By hand: Cauchy's integral over the circle with radius $\frac12$, weight $24\cdot2^4/24$ and $u^{-4}$ at 24 points, for (3.2) divided by $\sqrt s$ (odd) or $s$ (even), with the four nodes of the cell. Own calculation (`addendum/fourth_own.py`, truncated power series, 300 bits) in four cells, at 9 points and for both derivatives: the same values in double precision. The quotients for ($T_4$, $R_4$) are (47.585, 461.820), (6.109, 426.143), (1.440, 8.555) and (5.601, 7.647), as in the new output. I ran the new test completely: the output is identical to the stored one, without `nan`. Where the old test had a value, old and new agree up to two units in the last printed digit, except for $T_4$ and the numbers that depend on it in one cell near the Hopf point, where the old test left out some points. The new sentence in Section 9 of `extension.md` ($T_4$ 1.4 to 48 times, $R_4$ 3 to 770 times, more than 50 times only in the very narrow strips) is right. `plant_curve.txt` has one changed line (the same error is noticed by the same tests); I did not run `plant_curve.py`.
* **New entries in the novelty note** (searches of 12:05 to 12:07 UTC): in the saved results I found nothing on this equation or class that is newer than #17213 (I read the titles and three abstracts; no search of my own).
* With this addendum the last sentence of the section Reviews in `README.md` ("After the last report only the corrections listed in it were made") is true. Changes after 13:00 UTC are not covered.
