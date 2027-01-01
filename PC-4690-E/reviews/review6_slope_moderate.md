# Review 6: Sections 1 and 2 of `slope_bound.md` and `certify_slope.py` (moderate alpha)

**Verdict: yes, the proof of Proposition S.1 is complete provided that the run ends with VERIFIED.** I found no gap and no error in the program that could make a wrong statement pass. The two ranges of alpha fit together, but for c > 0.34 the text quotes a fact that is not in the quoted statement (finding 1; true, one sentence is missing). The other findings are small and change nothing in the proof.

Reviewer: AI agent (Claude Opus 5.6), fresh context. Start: Fri Jan 1 05:33:32 UTC 2027. End: Fri Jan  1 06:32:07 UTC 2027 (both from `date -u`).

sha256 of the reviewed files (the same at the start and at the end of the review):

```
129d6018166bced9c08389555c3d03dd554a43ae28bbfee3fb2cb93e96c309b9  scratch/stretch/sharp/final/slope_bound.md
bfaa1da96040109f699c9c2763801595d78537eb6ba1674be80f6d43a75843b5  scratch/stretch/sharp/final/certify_slope.py
2e4c112d97da8bdf8422005090693189e14d7da5efbecb9819e6f875de7324ae  scratch/stretch/sharp/final/run1/certify_slope.py
e431d05db06c0042e302efcb784e03174812153b0890536fe04d761286018bb4  solution/extension.md
0277fe63357d3605e79804b77c4e567dcea9dea877f85f6b3ad8cd593d57e580  solution/code_extension/certify_family.py
46d3e30a59d20a0d95a4354e92c069dc4a2224522b3380fb9bca5258b1680da8  solution/code_extension/family_fourier.py
```

The copy used by the run differs from the reviewed program only in the docstring, comments and three error texts (I compared the syntax trees).

## Findings

1. **slope_bound.md, line 67 ("for c > 0.34 we have a_* = a_0(c) <= a_1(c)"). Unclear: a quoted fact that is not in the quoted statement.** Proposition 3.3(iv) says only a_* >= a_0(c). Proposition S.3 needs a >= a_*, and with the statement alone a_* could be larger than a_1(c), which would leave a_1(c) < alpha < a_* open. The equality is true: in the mode alpha the last cell of a strip ends exactly at a_0 (`certify_family.py`, lines 646–647), and in `data_extension/strips.json` the last path value equals a_0 in all 349 strips of this mode. One sentence with this reason is missing. This concerns Theorem S, not Proposition S.1.

2. **Line 55 ("With L(a_0) > 4 from (a)"). Unclear.** Part (a) gives L > 4 up to a_*, so one needs (lower end of the block) <= a_*. The text does not say that the lower end a_0 of the blocks in the mode omega is the a_0(c) of (3.1). It is (3.6 for c <= 0.28, 3.8 above). At the single value c = 0.28 in the blocks that begin at c_- = 0.28, the lower end is 3.8, while (3.1) gives a_0(0.28) = 3.6, so (a) as written does not give L(3.8) > 4 there. This is not needed: a_1(0.28) = 3.85 belongs to the left column, and the blocks of [0.2, 0.28] cover [3.6, 3.85].

3. **Line 61 ("The remarks on rounding in Section 3.6 apply"). Unclear.** Section 3.6 uses "in all cells n <= 103" for 3(4n+1)u < 2^-40. The new cells already have n = 134 (N = 317) near c = 0.06. The inequality holds for n <= 682, so nothing breaks, but the sentence must say this.

4. **Line 51 ("to a number omega_e > 0"). Unclear.** In the mode omega the program checks omega < pi (line 51 of the program) but never omega > 0, which Lemma S.2 needs (alpha > 0). It follows from alpha(omega_e) >= a_1 > 0 in (S3), from tau > 0, and because omega decreases along the chain. The text should say so.

5. **Line 51 ("By Lemma 3.2(b)"). Unclear (formal).** Lemma 3.2(b) is stated for strips, which begin at sigma_0 = pi/2 by definition (Section 3.2). The chains here begin at omega_b < pi/2. The proof of Lemma 3.2(b) does not use sigma_0, so half a sentence is enough.

6. **Line 39 ("The cells below are not connected with the Hopf point"). Typo.** The blocks in the mode alpha for c >= 0.34 begin at the Hopf point.

7. **Program, lines 65 and 216–218. Error without consequence.** `%.4f` rounds to nearest. So the line "P' - 4 >= ..." can state more than was verified: the region c in [0.5, 0.6] has at present the smallest bound 0.002387695, which would be printed as 0.0024. Also `err` is the midpoint of a ball and not an upper bound, so "error <= ..." is only a description. The proof uses only the sign. Round down when the table is inserted in Section 2.

8. **Program, lines 69–70 (`alpha`). Robustness, without consequence.** `min` and `max` skip a NaN that is not the first value. If a ball for tau contained 0, its quotient would be NaN and (S3) could be accepted without that piece. This cannot happen here: tau - E/16 > 0 was checked on the whole cell before. In the two blocks where I measured them, these balls had lower bounds above 0.22 and radii below 1.1e-4, and my own values confirm (S3) in all 112 blocks of this mode. A line `need(tau > 0)` would remove the question.

9. **Section 6, line 189. Unclear.** The example `alpha 0.5 0.505 0 4.85` does not reach 4.85. The block becomes inefficient and ends at alpha = 3.3389 (37 cells). The program prints this, but the comment in the text suggests the whole block.

10. **Section 5, line 178 (outside my task, seen in passing). Wrong numbers without consequence.** For c near 0.8 the text says M is about 160 at alpha = 4 and about 3000 at alpha = 5.7. I get 262 at alpha = 4 (c in [0.7995, 0.8]) and 4443 at alpha = 5.7 (c in [0.7999, 0.8]).

11. **Junction with Section 3. Not checked by me.** By (S1) the numbers a_1(c) are doubles. The doubles of 4.3, 4.85, 5.1 and 5.35 are smaller than the decimals by 2e-16 to 4e-16. So `check_slope_tail.py` must use the same doubles, not exact decimals, or there are tiny uncovered intervals. I was not allowed to read that program; the reviewer of Section 3 should look.

## Answers to the questions

**1. Proof.**

* (a) is correct on the whole range pi/2 < alpha <= a_*, for all c <= 0.34 (at c = 0.34 the path parameter is omega by the convention of (3.1)).
* Lemma S.2 follows from Lemmas 3.1(a) and 2.3(b), (c) and Theorem 2.6. It is a statement about single points, so the ends of the ranges cause no problem. At the ends of a cell the one-sided derivative of tau equals that of 2 pi/P, because P is C^1. The condition omega < pi is essential (the faster orbits are also zeros of H), and it is checked.
* Hypotheses on the whole cell: tau > 0 in `contraction`; s > 0 in `Cell.tangent`, in the first cell through (vii) for T > -1/2; omega < pi in line 51, with the error E/16 included; for alpha > 0 see finding 4.
* (S2) is right. tau = 2 pi/P gives P' = -2 pi (d_T tau)/(d tau^2); rho of (3.18) is in units of T, so the factor 1/d is needed; the radii E/16 and rho/16 belong to the weight 16 of tau.
* (d) is complete. For fixed c the number R is the same in all cells of a block, the centres on a common edge are the same elements (shorter ones are filled with zeros, never cut), alpha(omega) is C^1 with negative derivative, and (S3) gives all of [a_0, a_1].
* All cases of c and alpha are covered: REGIONS equals table (S1), the lower ends equal a_0(c) for 0.06 < c <= 0.34, and the a_1 of the two tables agree (checked by a script).

**2. Program.**

* `SlopeCell` uses `Cell` correctly: order of calls, `coef[0][q][p]` for T^p R^q, `par` = (midpoint, d), d < 0 in the mode omega, E and rho in units of the norm. The rho in line 56 equals the one of `Cell.tangent` (compared on one cell, 12 digits).
* The 12 x 3 and the 16 pieces cover [-1/2, 1/2]; all comparisons are between balls and are true only if certain.
* A cell is accepted only after `contraction` and `tangent` have finished; the two checks of (S3) are outside of the `try`, so a failure ends the block. `job` catches only ArithmeticError and LinAlgError and then reports failure. Every other exception ends `main` without the last line.
* `covered` is correct (proof: induction over the boxes sorted by their lower end, on each elementary interval of c).

**3. Choice of the cells.** No influence on validity. Centres, steps, cutoffs and A_N are only proposals; symmetry and all inequalities are checked afterwards. With a centre that was wrong by 1e-2 or 3e-6 the program stopped. With an error of 2e-9 it accepted cells with larger radii, and the true values were inside.

**4. Independent checks.** See the next section.

## What I recomputed

*Own solver* (`orbit.py`, no import from the reviewed programs): simulation of the delay equation, then trigonometric collocation for x itself with a phase condition; L' from the linearised system, compared with difference quotients. Tests: c = 1 gives L = 4 and P' = 4; 401 and 801 points agree to 1e-10.

Pairs (c, alpha) in verified blocks (`low`, `err` from the file):

| mode | c | alpha | P' - 4 | other |
|---|---|---|---|---|
| omega | 0.064540 | 3.606146 | 14.509237 | L' = 2.936190, L = 7.9209 |
| omega | 0.130041 | 3.721991 | 8.203720 | L' = 1.454014, L = 6.7919 |
| omega | 0.229017 | 3.782374 | 3.959163 | L' = 0.606783, L = 5.6641 |
| omega | 0.283087 | 3.987014 | 2.727020 | L' = 0.348197, L = 5.3388 |
| alpha | 0.335003 | 4.023157 | 1.958596 | low 1.15215, err 0.7790 |
| alpha | 0.345084 | 3.246129 | 2.020785 | low 1.18459, err 0.7930 |
| alpha | 0.377158 | 3.264289 | 1.689406 | low 0.89333, err 0.7807 |
| alpha | 0.595749 | 3.703073 | 0.418008 | low 0.11026, err 0.2604 |
| alpha | 0.601714 | 3.863332 | 0.385101 | low 0.07155, err 0.2883 |
| alpha | 0.630311 | 3.983427 | 0.305694 | low 0.01362, err 0.2800 |
| alpha | 0.743236 | 2.825171 | 0.163691 | low 0.02162, err 0.0534 |
| alpha | 0.777986 | 4.277994 | 0.081053 | low 0.04371, err 0.0275 |
| alpha | 0.782497 | 4.706118 | 0.070818 | low 0.04200, err 0.0263 |

The difference quotients agree with these values to 6 digits.

* **All 651 blocks in the file at 06:22 UTC**, 3342 points (the four corners and one or two random points per block): no violation of P' - 4 >= low, or of L' > 0 and L > 4.
* **(S3) for all 112 blocks in the mode omega**, at both ends of c: alpha(omega_b) <= a_0 - 0.0010 and alpha(omega_e) >= a_1 + 0.00024.
* **Single cells.** I ran seven blocks (four in the mode alpha, three in the mode omega) with the program and compared centres and radii with my orbits at 1053 points, and at 620 of them also the enclosure of (S2) in its box: no violation. The largest quotients (true error)/(radius) were 0.065 for tau, 0.013 for d_T tau, 0.13 for s.
* **Largest alpha.** The block c in [0.7999, 0.8], alpha in [5.6, 5.7] was verified (23 cells). At the end low = 0.0524; my value at (0.8, 5.7) is 0.05245.
* **Truth of the proposition.** 396 orbits for 0 <= c <= 0.8, pi/2 < alpha <= a_1(c): the smallest P' - 4 is 0.0259 (c = 0.8, near the Hopf point), the smallest L' for c <= 0.34 is 0.197.
* **Reproduction.** Three lines of `slope_blocks.jsonl`, recomputed with the reviewed files, agree in every number except the time.
* **State of the file at 06:22 UTC.** 651 lines, none failed, paths and parents consistent. With my own coverage check the five regions with c <= 0.34 are complete; the other six are not finished.
* **`covered`** agrees with a brute-force check in 60000 random configurations (gaps, overlaps, different widths, early ends, one-ulp defects; 18949 covered, 41051 not).
* **`main` with artificial jobs.** VERIFIED appeared in the three cases without a defect and in none of the six with one (a block that always fails in each mode, a failure only at large alpha, a ValueError, a dead process, a range of c that is one ulp too short).

*Planted errors* in copies of the program (block c in [0.5, 0.505], alpha in [2.2, 2.6], or c in [0.3, 0.302] in the mode omega):

| planted error | result |
|---|---|
| wrong sign in (S2); d omitted; tau instead of tau^2 | the program stops |
| mode omega: start too late, end too early | the program stops at (S3) |
| d^2; tau^3; -3 instead of -4; factors 2 and 3 of the derivative omitted; R replaced by -R; pieces of half the size; ends exchanged in `alpha` | the program accepts, but the comparison with my orbits shows the error (points outside, in this order: 220 of 220, 220 of 220, 200 of 220, 77 of 240, 24 of 240, 5 of 240; the last error shows in the values of (S3)) |
| rho/1000 or rho = 0 in (S2) | the program accepts, and the comparison with the enclosures does **not** show it |

The last line is a limit of all tests by sampling: the true error of d_T tau was at most 1.3 % of rho/16. The size of the radii rests on Section 3.4 of extension.md, not on tests.

## What I did not check

* Whether the run finishes, and the result table, which is not in the text yet.
* Section 3 of slope_bound.md and `check_slope_tail.py` (finding 11); Sections 4 to 6 except for findings 9 and 10.
* The proofs in extension.md. I read Sections 1 to 3 and `certify_family.py` line by line for their use here, and took the statements and the bounds (3.14) to (3.20) as given.
* Arb, python-flint, numpy and OpenBLAS, including the assumption of Section 3.6 on matrix products.
* Which copy of `certify_family.py` the running process has loaded: the output does not record it. The three reproduced blocks speak for the reviewed one. I suggest that the program print the sha256 of its modules.

My programs and outputs are in `reviews/ext_S_moderate/`.
