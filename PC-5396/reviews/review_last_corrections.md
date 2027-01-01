# Check of the last corrections (`work/solution_v3` → `solution`)

Referee with a fresh context (AI agent), 2026-12-31. Object: `diff -r work/solution_v3 solution`, `README.md`, `status.json` (`solution.md` md5 92cab6a8…, `verify.py` 60eb60ba…, `status.json` as of 12:43 UTC).

## Verdict

**The corrections are right, and the claim "full solution" is not affected.** I found no false sentence in the changed text and no check that became weaker. All ten data files are the same as in `solution_v3`. The new program `compare_published.py` is correct, and its results support sections 5.2 and 7. I found five small points; none affects a result. Points 1 and 2 concern the strength of two checks, points 3–5 the description of what was changed and reviewed.

## Problems, by severity

1. **`solution/verify.py`, lines 308 and 310: some contradictory rows still pass.** The new count sees only lines that begin with "|" and are not of the form "||…" or "|-…". A second row "entropic, 138 orbits" is now rejected in the normal form, but still accepted if it is indented by one blank, begins with "||" or "|-", or has no first "|". By the rules of GitHub Markdown all four are shown as table rows. The present text has no such line.
   *Correction (tested in a copy: all four rejected, self test passes):* in line 310 also require `len(part('## 1.', '## 2.').split('\n| outcome', 1)[1].split('\n\n')[0].split('\n')) == 6`.
2. **`solution/search/compare_published.py`, lines 6 and 89: the positive control for the 13-variable inequality (S) is weak.** If A, B, a, b, o, p, s, t, u are empty, (S) is exactly the Zhang–Yeung inequality with (A,B,C,D)=(c,C,q,r). So the six orbits excluded by ZY give a negative value even if the program handles a nonempty L wrongly. I tested this: a damaged copy that skips every K except the smallest still prints "the statements in solution.md are confirmed". The program itself is right (see below); only its control does not show it.
   *Correction (tested: the right program passes, the damaged one stops):* before line 95 add `assert job((exe,'13',[(0,55,25,49)[m&3] for m in CARDLEX],''))[0]==-84`. This is an arbitrary function of two labels; −84 comes from brute force over all K and all groupings, and with L empty the minimum is −54.
3. **`reviews/response_to_followup.md`, line 46: wrong place of the evidence.** It says that "the same script" shows that (S) excludes none of the 26 orbits left by ZY. The script tests only nine of them. The statement is true (I get minimum 0 for all 26); the evidence is in `work/ineq13` and `work/ineq13b`. *Correction:* say so.
4. **`reviews/response_to_followup.md`: the list of changes is incomplete.** `README.md`, line 11, refers to it for what was changed. Not listed: `solution.md` lines 289 (number of queries, arXiv:2612.42440), 298 (preprint 2612.08293) and 341 (two sources). *Correction:* add one row.
5. **State of the reviews.** `README.md`, line 11, does not say that the seven corrections had not been reviewed (`status.json` does). `solution.md`, line 322, calls `review_final_changes.md` the last report. *Correction:* now name this report in all three files; `status.json`: seven reviews, and delete "without a further review".

Matters of taste: the docstring of `verify.py` (item E) lacks the remark of section 8 that the minima in `violations.json` are not checked; line 289 should say "after the follow-up reviews" (the ten queries were made before the last check was finished); line 298 does not say who named the preprint, and I could not check it.

## What I checked, and how

* **Text.** Every changed sentence against its source: Construction 2 a) and Lemma 7 of arXiv:2607.16773 (the hypothesis is as stated, and its left side is 0 here), Corollaries F and G of arXiv:2512.02767, Claim 44 (iii) of arXiv:2509.12439, the inequality in arXiv:2612.42440 (it is MMRV, term by term), repository and commit of issue #10743, number of queries (12+8+9+10=39 in the log).
* **53 inequalities (question 2a).** Own parser of the TeX source: all 53 agree in every sign and coefficient. No formula of the paper with more than four variables is missing; (**) at TeX line 2284 is ZY for groups, and the formulas after it hold only with the copied variable. The paper's own proofs, checked exactly, confirm that all 53 are valid as printed. (The second display of (3.2), TeX line 1296, repeats a term; the list has the right form.)
* **(S) (2b).** Parsed from the LaTeX of `proof.md`: 28 terms, identical to `value13` and to the formula in the C program; 34 against 33 at the matroid given there.
* **Exactness (2c).** The argument in the C header is correct: replacing L by a larger closed set K cannot lower the value, and the true L gives equality. Tests of nonempty L: 40 arbitrary functions of two labels against brute force over all 4^13 groupings, and five arbitrary functions of five labels against a local search. My program and the project's agree with these in all cases.
* **Results (2d).** Own program over all 32 subsets for every variable, without the reduction to closed sets:

  | types | 53 inequalities | (S) |
  |---|---|---|
  | 333, 419, 612, 1313, 346, 492, 973, 1000 | minimum 0 | minimum 0 |
  | 981 | only "3.11 L" (−1) and "3.20 L1" (−2) | minimum 0 |
  | the other 17 types that ZY does not exclude | 2 to 12 violated | minimum 0 |
  | controls excluded by ZY | 52 or 53 violated (40 types) | −1 (15 types) |
  | linear controls | minimum 0 (30 types) | minimum 0 (12 types) |

  Each of the 53 is violated by at least 40 control types. J, F and C, run as further controls, exclude the types stated in section 6. All 5,525 minima (2,443 of them negative) equal those of the project's program. The nine types also satisfy Claim 44 (iii) and all Ingleton inequalities.
* **`verify.py` (3).** ALL CHECKS PASSED (4 s). Self test: 3,829 changed inputs, 3,816 rejected, 13 other rays; 348 = 292 + 56, as in section 8. Of 13 changed tables for section 1 it rejects 9; the other 4 are point 1. No older check is weaker.
* **`python3 -O` (3).** With `-O`, `-OO` and `PYTHONOPTIMIZE=1` all 19 scripts that use or import the guard stop. The other three (`verify.py`, `run_normaliz.py`, `tables.py`) contain no `assert`, and `verify.py` still rejects a wrong table under `-O`.
* **Shell scripts.** `extra_checks.sh` with stub programs: exit 1 for each of the ten possible failures and for a failing compiler. I ran its ten programs one by one: all ok (`compare_published.py`: 68 s on 10 processes). The data files of the last full rebuild (`work/rebuild_n4`) and its scripts are identical to the present ones.
* **`README.md`, `status.json` (4).** Accurate apart from point 5. They do not claim more than the text proves.

## Not checked, and remarks

* Proofs of J, F, C and of the Fact, unchanged text and code, literature search. I did not run `reproduce.sh`, or `extra_checks.sh` as a whole with the real programs (more than 10 processes), or the second program for the local cones.
* I found no polymatroid that satisfies all ZY instances and violates (S), which would be a better control: none among 319 tested, although J, F or C excludes 317 of them.
* I changed no project file; `log.md` and `status.json` were updated by the author while I worked. For about two minutes up to 14 worker processes ran instead of 10, because `verify.py` starts 8 or 9 itself. Scratch files: `work/review_last_corrections/`.
