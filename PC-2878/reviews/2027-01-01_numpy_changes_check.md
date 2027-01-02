> **Header note (added for the submission).** This is the report of a checker of the changes after that audit of the
> run: a subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief
> written by the run; it is not an independent review. The report is unchanged below the line, except that the container
> path of the run folder is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were
> when it was written; what it asked for was done by the run afterwards, as `../log.md` records. Its working folder
> (`reviews/scratch_*/`) is not included; its session record is in `../trace/subagents/` (see `README.md` in this
> folder). Folders and files of the run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level
> `independent/`, `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Check of the changes made after the audit: `theorem4_numpy.py`, its test, `solution.md`, `README.md`

Checker: an independent agent with a fresh context, 1 January 2027, 23:01 to 23:26 UTC (`date -u`).
Folder: `archive/numpy_check/`; my scripts and their outputs: `work/` there. No file outside `work/` was changed (an empty `code/num/__pycache__`, made by my first run, was removed again).

## Verdicts

1. **Program: every change is harmless for the proof.** No change lets the program accept something that it did not accept before, and no number changes. `complete` does what its docstring says, for both lists of tasks. c1, c3, c5, c6 and (by comments) c4, c10 are carried out correctly. Two new comments are not: the docstring of `inner` (c2, see b1) and the sentence on decimal fractions in the header (c7, see b2).
2. **Test: no check passes always, and each new check fails when the condition that it names is removed.** All 122 entries of `MUTATIONS` occur exactly once. But three conditions of c8 are covered only in part (b3, b4, b5): the use of `complete` in `main`, the maximum over the 32 parts of s in (E), the height of the last level in `outer`. Other conditions that decide are not covered either (b6), the most important ones are those on G in `ray`.
3. **§12 (iv), (v): mathematically correct, and they describe the program**, apart from one sentence in the introduction of §12 that is not true for (v) (b7), one incomplete sentence (b13) and small omissions (c). (i)-(iii) hold for the numpy program where the text says so; all numbers agree.
4. **§10, §0, README: mostly supported, but seven statements are wrong, too strong or not up to date** (b8-b12, b14, b15).

## (a) Errors

None: no error in the program, in the mathematics of §12 (iv), (v), or in the test that makes a result wrong.

## (b) Statements that are wrong, incomplete or not supported; conditions that the test does not cover

Program (`program_new.py`)

- **b1, lines 751-752** (docstring of `inner`): "number of boxes of (D, p) that were accepted; number of *those* that contain no admissible energy". The two numbers count different boxes (488 and 108; line 764 counts a box as empty before `orbit` is called, and such a box is never accepted). Better: "number of boxes that contain no admissible energy".
- **b2, lines 13-14**: "Other decimal fractions (0.7, 0.05, ...) occur only where nothing depends on their exact value." Not true for 0.8 in line 352: the estimate needs a number >= 4/5, as the new comment in line 351 says itself. (I listed all literals: not exact are 0.8 in line 352, 0.05 in 467 and 645, 0.7 and 0.004 in 642; only 0.8 matters.) Better: add "except 0.8 in neck_table, see there".

Test (`test_theorem4_numpy.py`): conditions that can be removed or weakened without being noticed

- **b3, use of `complete` in `main`** (program lines 810, 816). The check "decision: list of tasks" (test lines 635-636) calls `complete` with a list of its own. If ` or not complete(tasks, 6, 5)` or ` or not complete(tasks, 3, 4)` is deleted, the test passes; it even passes if both are deleted *and* the last part of p is left out in the list of (O) (`range(31)` in line 807). So remark c5 is carried out in the program but not protected by the test. The unused parameter `lost=None` of `run` (test line 613) suggests that this check was planned.
- **b4, (E)** (program lines 770-771). The orbits that "decision: (T), (E)" uses (test lines 583-591) are constant in s. So the test does not notice if the maximum over the 32 parts of s is replaced by the first part or even by the minimum (complete test, 300 points, no violation).
- **b5, last level of `outer`** (program line 517). Removing the limit is noticed, `2**(J+1)` instead of `2**J` is not. This would be a real error: for h >= 2^(J+1) the tables return the entries of the midpoints (for the part of level 15 that contains 0.3 they give 0.20001).
- **b6, not named in c8, but also unnoticed** (complete test with 300 points, unless stated otherwise):
  - program line 711: each of the three conditions on G, `(G.lo > 0)`, `((G-32*P*cost).lo > 0)` and `((GW-32*P*cost).lo > 0)`, can be deleted (`test_inner` with 300 points; the only check of this line, "accepted cells", needs rows in which G fails and F does not, and it has none). These are the conditions on G in (I) and (A). The condition on FW is covered (344 violations);
  - program line 714: `n.hi` for `n.lo` in `beyond`; a ray would count as finished in a cell that still contains points with |u| <= 0.6k. "points on proved rays" (test line 452) asks only whether the cell was visited, not whether it is good (asking this too is not enough with 300 points, `work/beyond.txt`; rows with p up to 1/2 show it, `work/beyond2.py`);
  - program line 763: `GL.hi` for `GL.lo`; boxes with admissible energies would be thrown away;
  - program lines 73 and 372: the checks of the divisor (c6) and of SPLIT;
  - program line 494, `okG`: noticed by 1 of 1500 comparisons or by none, depending on the random numbers.

Checks that close these gaps, tried on the program (no violation) and on the changed programs (violations each time): `work/extra_checks.py` for b3, b4, b5 (a `complete` that returns False for one of the two lists; an orbit that is too large in one part of s only; the largest h that `examine` gets); `work/gcheck.py` for line 711 ("accepted cells" with rows that have p between 1/4 and 1/2, where (5.6) fails and (5.5) does not); `work/beyond2.py` for line 714.

Text (`solution_new.md`)

- **b7, line 432** (introduction of §12): "They only serve to get by with fewer boxes." Plausible for (i)-(iv). But nothing in the files says that (v) saves boxes; it treats all parts of [0, pi/2] at once instead of step by step (docstring of the program, lines 5-8), apparently because this suits numpy's arrays. Better: "(i)-(iv) only serve to get by with fewer boxes, (v) to treat all parts of the interval at once."
- **b8, line 310**: "808,725 values for (I) and (A) in **all** accepted parameter boxes". `rays_all_boxes.py` skips a box if 1000 random attempts give no admissible parameter. The sister script with the same rule reports "without a usable point 39" of 488, and the 167,558 points of the log belong to about 445 boxes (400 points per box, 94 % of them with |u| <= 0.6k). My own count with this rule for the slab 14/64 <= p <= 15/64: no admissible parameter in 14 of its 32 accepted boxes (`work/skipped_14.txt`). So about 40 boxes at the critical energy were not compared.
- **b9, line 311**: "among its own checks is one of **every** accepted parameter box". The audit report says: for 80 of 976 draws (two per box) no admissible parameter was found. So this is not true for about 40 boxes, probably the same ones.
- **b10, line 310**: "2,110,845 points". The log that is there now (`numpy_dev/sample_boxes.txt`, 23:04 UTC) gives 722,628 + 266,307 + 1,122,573 = 2,111,508 (three random points in every box, these lie in the region); the other number is perhaps that of an earlier run.
- **b11, line 311 and `README_new.md` line 37**: "Its eleven remarks concern comments, one check that `main` lacked ..., and conditions ... whose removal the test did not notice." c4 (small boxes can fail), c6 (division by a negative number), c9 (tolerance of the test), c10 (`Pool.map` may wait for ever) and c11 (denormal operands) are something else. "**both** checks are added": only one check is named before. "done" (README) is not quite true as long as b3-b5 are open.
- **b12, line 309**: "(O) with 3,083,982 boxes" is the number of boxes *examined*, including those that were halved (program line 500); 1,543,015 were finished (audit report, line `outer` of its table). For the first proof the text gives the numbers of finished boxes, so the numbers cannot be compared as they stand.
- **b13, line 461**, last sentence of (iv): right for (5.1)-(5.3) (in 80,000 random boxes a derivative had no enclosure exactly where U or Delta may vanish, `work/derivs.py`). Not complete for (12.1): there y = Y/(xp), so nothing has an enclosure if the box contains x = 0; then not "the interval evaluation alone" but no neck criterion at all is used.
- **b14, line 310**: "the enclosures of **all** formulas with values computed from the Hamiltonian". (1.5) and the functions of p are compared with closed formulas typed again (test lines 52-56, 213-216), the elementary functions with mpmath.

README (`README_new.md`)

- **b15, line 25**: `numpy_only/` is "the quickest one to run". Line 95 says that the second proof takes about 1 min with 4 threads (numpy: about 4 min with 4 processes). "The easiest one to run", as in line 45, is right. The same for "The shortest way to repeat the computations" in `solution_new.md` line 45: "the simplest way".

## (c) Suggestions

- Program line 500 (`outer`): the result is None also after 300 divisions; the number 300 in line 517 has no comment (it is the only limit for Y).
- Program line 531 (`level`): "where this is not certain" can be read as "where Gamma > Gamma_L is not certain"; say "where Im(u/k) < 1 is not certain". Line 634 (`orbit`): "because it makes these enclosures longer" -> "because a long one would make these enclosures longer". The statement itself is true: for D = 0.02, p = 0.2272 the levels (4,5), (4,7) succeed, (5,8), (6,8), (8,9), (14,14) fail.
- Program line 796 (`complete`): it tests equality (nothing missing and nothing else), and it does not look at the name of the function in the task.
- §12 (v), line 463: "for all parameters of the box" -> "... with Gamma > Gamma_L" (the same point as c3; otherwise G is not defined). For the convergence add that for each s the possible values of b form a convex set (E is convex), so bounded derivatives give a Lipschitz constant. Line 464: a rectangle that fails is replaced by the enlarged image, at most ten times; otherwise the parameter box is halved. And say that the third run also makes f continuous on [alpha_-, alpha_+], so that it has a zero there (as in §7); the mean in (7.3) comes from this run too.
- §12 (iv), line 458: name the reasons for the two cases, x <= 4 (Lemma 1(c)) and R < R_L (Lemma 1(a)); line 461: kappa <= 1 is used. One could add why f is differentiable in the box: an enclosure of a derivative exists only if the denominators are bounded away from 0.
- §10, line 308: "every result of numpy's double precision operations is widened" -> "every result of an interval operation"; raw operations occur where they are exact or only choose something.
- `README_new.md` line 107: "All commands of this section ... were run ... 19:40 to 20:27" is no longer true for the new commands (the later sentence says so): "All other commands". Line 45 and solution line 308: "828 lines" changes if comments are corrected; the page numbers of the PDF in line 44 and the size "2.2 MB" should be checked again.
- The logs for numpy 1.26.4 and 2.2.6 that I saw (22:17 to 22:46) belong to the audited program; only the run with 2.6.0 (23:00 to 23:03) has the final one. The numbers cannot differ, but `data/numpy_only.txt` should come from the final program.
- Test line 570: after the shift by 1 the enclosure of f(alpha_-) is [-2.3, 0.6], so its sign is open, not positive. Good enough for the check.

## Point by point

**1. Program.** `diff` read line by line; 15 changed places. Harmless, because:
- line 73: raises an exception where the program went on before. All exact divisors in the program are positive, so it never happens.
- lines 469-470: only with `record`, which only the test passes.
- line 517: a further reason to return None, i.e. NOT PROVED; 300 < 400 = `len(finished)`, so the IndexError of c1 cannot occur any more.
- lines 795-797, 810, 816: a further condition for PROVED. `complete` does what its docstring says for both lists: I took the two lists that `main` really hands to `Pool.map` (32 and 44 tasks): True for (6, 5) and (3, 4); False after removing any single task, and after removing any single part of D from any task; the parts are distinct and have the total area 1/4 (`work/tasks_check.py`).
- everything else is comments and docstrings. Comments 252, 351, 371 and the docstrings of `level`, `orbit`, `main` are true (b1, b2 are not).
- `work/same_numbers.py`: audited and new program give identical results on 4 slabs of `outer` (93 parts) and 3 slabs of `inner` (7 parts), including the largest values bit for bit. The complete run of the final program that was made elsewhere (`numpy_dev/final/run_numpy2.6.0.txt`, 23:00-23:03) has 3,083,982 and 488+108 boxes as in the audit.

| remark | carried out | |
|---|---|---|
| c1 | yes | line 252, and the limit 300 in line 517 |
| c2 | partly | line 371 right; `inner`: b1 |
| c3 | yes | lines 531-532, 631; not in §12 (v), see (c) |
| c4 | yes, comment | lines 634-635, true (checked with the boxes of the audit) |
| c5 | yes | lines 795-797, 807-810, 814-816; not protected by the test: b3 |
| c6 | yes | line 73 |
| c7 | nearly | line 351 right; header: b2 |
| c8 | mostly | see 2 |
| c9 | yes | test lines 404-405 |
| c10 | yes, comment | lines 801-802, true (small example: `work/poolkill.py`) |
| c11 | nothing was changed | nothing was needed |

**2. Test.** `test_decisions` takes 5 s, all its checks hold for the program. With my own removed or weakened conditions (`work/my_mutants.py`, `my_mutants2.py`; outputs `mutants_1.txt` to `mutants_3.txt`) these checks fail as they should: signs of f (also with the wrong end of the enclosure), each of the four inclusions and each of the three rows in `orbit`, (T), the bounds 0.03 and 0.1 for constant orbits, Im u < k (removed, `<=`, nan), both halves of the cube root, `rays` ignored, the last level of `rays`, results None, the sum of the areas, `A.lo > 0` (also if A is tested only at the midpoint, or A instead of A'), `l` too large, nan accepted in line 484. `test_outside` notices `inside=True` everywhere (55 violations in the run of the author). The complete list of planted errors was run elsewhere at the same time: "planted errors: 122, missed: 0" (`numpy_dev/final/mutate.txt`, 23:14); complete test there: 6,899,895 comparisons, 0 violations.

Not noticed: see b3-b6. Still open of c8: the use of `complete` in `main` (b3), the maximum over s in (E) (b4), the height of the last level of `outer` (b5). Everything else in c8 is covered.

**3. §12.**
- (iv): the two cases, the variables and the bounds are those of `outer_box` (lines 376-400): (1.2) with Delta >= (1-r)^2 for p <= 15/64, r <= 16 (15/64)^2 kappa = 0.879 kappa < 1; (1.6) for p >= 15/64, R = z^2 R_L <= R_L. |U| >= t_1 x enters only `direct(..., True)` (and the rule for empty boxes), never the mean value form. theta is fixed for the box, the bracket is tested on the whole box. The table of m_g always uses (1.6), rightly, because there R <= R_L.
- (v): correct. Let I run through the functions with I(0) = 0, I' in E. For each s the values I(s) fill a rectangle, so the values of b are a compact convex set, on which Im u < k is verified (`level` gives nan otherwise, and nan never passes the comparisons). So G - g_0 is Lipschitz in b there, the iteration converges uniformly, the limit solves the equation, and its derivative stays in the closed rectangles. Row 3 gives this for all alpha in [alpha_-, alpha_+], so f is continuous there; rows 1 and 2 give the signs. The program does exactly this (lines 636-658).
- (i)-(iii) for the numpy program: (12.1) is `neck`; table in steps of 1/32 (NZ = 32, index rounded down); (12.2), (12.3) are `Equation`, `field`; n <= 8 and the two tail sums are `tide_rest` (checked numerically); 256 cells, 32 parts; 0 <= t <= 3/4, both grids; (12.4) is `DQ, mean`; rho starts from [0, 16]; (5.10) not used, only the estimate after it. One nuance, line 434: in the numpy program Y does not run through the whole interval of (5.1) in one box; it is divided like the other variables (as (iv) says).

**4. §10, §0, README.** Supported: 828 lines, the arithmetic, 3,083,982 / 488 / 108 boxes, about 4 min with 4 processes (231 s and 204 s in the logs), about 11 min with one (654 s), the same numbers with numpy 1.26.4, 2.2.6, 2.6.0, 808,725 values, 122 planted errors, "no independent check of the formulas", what the README says about IEEE operations. Not supported or too strong: b8-b12, b14, b15.

## What I read and ran

Read completely: both versions of the program and of the test, the audit report, the differences of `solution.md` and `README.md`; in `solution_new.md` §§0-8, 12 and the items on the proofs in §10; `README_new.md` lines 20-140. In addition, because §10 refers to them: `numpy_dev/checks/*.py` and the logs in `numpy_dev/`. No other report was read.
Not checked: `code/arb/theorem4.py`, the statements about other proofs, the sections of the text that did not change, a complete run of my own.
