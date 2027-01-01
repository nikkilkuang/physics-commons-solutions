> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 8: first-law tests (Sec. 6.2(5)) and the remaining points of review 7 (PC-006469, frozen copy scratch/review8)

Start 2027-01-01 10:47:02 UTC, end 2027-01-01 10:55:35 UTC. Own scripts: `scratch/r8/scripts/`, their output: `scratch/r8/out/`, rerun in a copy: `scratch/r8/run/`. Nothing in review8 was changed. "l." = line of `solution/solution.md`.

## Verdict
1. N1 is resolved. Every number in item 5 of Sec. 6.2 (l.479–486) agrees with `check_lines.txt` and `tables6.txt`, except one rounding (m1), and `check_lines.py` computes what the text says. Nothing in it is false.
2. The item leaves out two things that a reader needs: the rings with the largest S/S* (0.712–0.733) are on no line of the tables and in none of the three tests (S1), and the second test never compares a line with Ω₂>0 with the line Ω₂=0 (S2). I made both tests; they close.
3. No error of Φ of a credible size can affect S<S*. With S, J₁, J₂ fixed, S>S* would need a true Φ below 0.27 of the value used at the record ring, and a still smaller one at every other ring; for no Saturn is S>S* even with Φ=0.
4. The claim is justified as worded (question 4).

Findings: FATAL 0, MUST FIX 0, SHOULD FIX 3, MINOR 5.

## FATAL
None.

## MUST FIX
None.

## SHOULD FIX
**S1. Sec. 6.2(5), l.480–484: the record ring is in none of the tests, and the text does not say so.**
All counts in item 5 refer to the lines of the tables in 6.3–6.5. About 600 of the 2063 rings and 150 of the 308 Saturns used are on no such line (spin-up runs, runs at fixed κ, runs along the maxima). Among them are all rings with S/S* > 0.712: the runs X12r and X12s (Ω₂=1.2, Ω₁=1.019–1.029, κ=0.204–0.233), which include the headline value 0.733. They hang on the line (1.03,1.2) at one end only (the one stored loop with X12r is at this starting point, κ=0.2347). The same holds for X10r, X10s, X10t (Ω₂=1, Ω₁=1.0155–1.03, up to 0.709).
My test at fixed κ (e²J₁ interpolated between the run, the lines Ω₁=1.03–1.1 and the limit string):
- X12r against (1.03,1.2), κ=0.216–0.233: defect of Φ at most 1.1·10⁻⁵.
- X10r, X10s, X10t against (1.03,1), κ=0.477–0.495: at most 3.7·10⁻⁴.
- For κ<0.214 (the last three points of X12r and all of X12s, S/S*=0.726–0.733) no line is as cold. There only the limit string is available: (Ω₁−1)Φ/f goes smoothly from 1.0204 (κ=0.216) to 1.0177 (κ=0.204) and tends to 1, as it must. This is a consistency check, not a closed test.

*Add after "no line of Saturns is in such a loop.":* "The rings with the largest ratios (S/S*_K > 0.712, runs X12r and X12s with Ω₂=1.2, Ω₁<1.03) are on none of these lines and in no loop over different lines; they hang on the line (1.03,1.2) at one end. At fixed κ their Φ agrees with that line within 1.1·10⁻⁵ for κ ≥ 0.216. For the coldest ones (κ=0.204–0.213, among them the record ring) there is no neighbouring line; (Ω₁−1)Φ/f, with f from the limit string, continues smoothly there (1.0204 at κ=0.216, 1.0177 at κ=0.204)."
(Numbers from `scratch/r8/scripts/record.py`; add the test to `check_lines.py` or cite this review.)

**S2. Sec. 6.2(5), l.482–484: the second test never compares Ω₂>0 with Ω₂=0.**
`test()` leaves out the lines with Ω₂=0 when Ω₂ varies (`which==1 or k[1]>0`). So an error in the step from Ω₂=0 that is common to all lines with the same Ω₁ is not seen in this direction. The text says only of three Saturn lines that the step in Ω₂ which connects them with the net is untested; the reader concludes that it is tested for all others. For Ω₁=1.3 it is tested neither by a loop nor by the second test, only indirectly by the cruder comparison (1.2,1.4)–(1.3,1.4).
My test, Φ(Ω₁,w)−Φ(Ω₁,0) against −∫₀^w J₂dΩ₂, w = the smallest Ω₂>0 in the table, J₂/Ω₂ continued to Ω₂=0 from the two or three lowest lines:

| Ω₁ | 1.03 | 1.05 | 1.07 | 1.1 | 1.15 | 1.2 | 1.3 | 1.4 | 1.7 | 2 | 2.8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| largest defect / Φ (at 7 values of κ over the common range) | 9.9·10⁻⁴ | 7.3·10⁻⁴ | 5.7·10⁻⁴ | 3.7·10⁻⁴ | 1.9·10⁻⁴ | 1.1·10⁻⁴ | 8.9·10⁻⁴ | 2.6·10⁻⁴ | 7·10⁻⁶ | 1.2·10⁻⁴ | 1.9·10⁻⁴ |

The value at Ω₁=1.3 is no effect of the S² spin: on the line (1.3,0) the runs with other start values (L13–L23, B22) differ from run A130 by 0.8–2.0·10⁻³, which the one-spin loops already show (largest 2.5·10⁻³).

*Add after "for Saturns (63 tests) to 1.6·10⁻³ at worst.":* "Lines with Ω₂>0 are not compared with Ω₂=0 in this test. A separate comparison (J₂/Ω₂ continued to Ω₂=0 from the lowest lines with Ω₂>0) closes to 1.0·10⁻³ or better for all Ω₁ from 1.03 to 2.8."
*Also replace the end of l.484* "for the three Saturn lines without a partner the step in Ω₂ that connects them with the net is not tested either" *by* "If larger steps in Ω₂ and, as neighbours, the less accurate solutions (z<0.1) are admitted, these three Saturn lines can be followed to their largest S/S*_K as well: the defect is at most 2·10⁻⁴ for (1.4,0.7) against Ω₂=0, 1.4·10⁻³ for (2,1) against Ω₂=0 and 3·10⁻⁴ for (2,1.8) against (2,1); (1.12,1.25) can be followed to κ=0.71 (4.3·10⁻³, against (1.12,1))." (Scripts `sat.py`, `sat3.py`; details under question 2. Then "From these end points on" must be restricted to the rings and to the Saturn (1.12,1.25) at κ<0.71.)

**S3. Sec. 6.2(5), l.486: the last paragraph gives the weaker of two arguments, and treats a defect as if it were the error of Φ.**
A defect compares neighbouring lines. It contains the interpolation error, it does not see an error common to both lines, and errors add up along the net. So "0.003" and "0.014" are no bounds for the error of S/S*. The exact statement is much stronger and needs no such bound. I solved S*(E−(1−x)Φ, J₁, J₂)=S for x (x = true Φ divided by the value used) for all 2371 solutions, and checked six of them with an S* programmed independently: the largest x is 0.271 (record ring); for Saturns x<0 throughout (with Φ=0 S/S* is 0.81–0.86 for the three checked).
*Add at the end of l.486:* "A defect is not a bound for the error of Φ, because errors common to neighbouring lines cancel in it. But the sign of S*_K−S does not depend on such a bound: with S, J₁, J₂ fixed, S would exceed S*_K only if the true Φ were less than 0.27 of the value used (record ring; for all other rings the factor is smaller still), and for no Saturn even with Φ=0."

## MINOR
- **m1.** l.484: "(1.4, 1.5) (κ=0.69 instead of 0.64)": the stored value is 0.6953. Write 0.70.
- **m2.** l.486: "to 0.014" is right as an upper bound (3.5·10⁻² × 0.546 × 0.733). The defect belongs to (1.1,1.3)–(1.1,1.6) at κ=0.289, where the change would be 0.006–0.009, and its estimated interpolation error is 3.3·10⁻², as large as the defect. Write "to at most 0.014; this defect is explained by its interpolation error (3.3·10⁻²)".
- **m3.** l.482, "on 41 of the 56 lines": for (2.8,1) this rests on one comparison, at κ=1.44 with the distant line Ω₁=1.2 (defect 5.6·10⁻³); at the maximum (κ=2.155) there is none. Add "(for (2.8,1) by a single comparison)". My comparison with (2.8,0) closes to 1.9·10⁻⁴ for κ=1.91–3.47.
- **m4.** l.484, "at any κ to 1.4·10⁻²": `crude()` only uses κ at or above that of the largest S/S*. Write "at any κ above it".
- **m5.** data/runs.txt, header (rest of n6): "25 no options besides the grid (21 of these not even the grid…)" must be **32**. Besides the 21 empty ones there are U17, U20, U20h, I28h and the seven Saturn runs S20, S21, SA07h, SA16h, SA20h, SA28h, SA38h with only NS=…

## Question 1: is item 5 true?
- *Numbers:* all counts, medians, quantiles and maxima of l.479–486 compared with the stored output: correct, except m1. Rerun from a copy: byte-identical.
- *`covered()`:* I rebuilt the graph in another way (nodes = all stored points and crossings, placed on every leg they lie on; edges between neighbours; bridges). Same result: the same 13 of 15 lines with one spin and 17 of 56 with Ω₂>0 in loops, with the same coldest κ to 0.001 (for example (1.05,0) 0.823, (1.1,1.2) 0.500, (1.4,1.25) 0.840, (1.7,1.5) 1.020), none of the 7+8 Saturn lines (that graph is a tree). So 4/9/2 and 5/12/39 are right.
- *`dirs()`:* 53 of 111, 67 of 98, 32 of 32 confirmed. My own rule gave 52, 59, 32; the nine differences are loops my rule missed because κ is stored with four decimals.
- *`test()`, `table()`, `crude()`:* formulas and selection read line by line; they do what the text says (but see S2, m3, m4).
- *d ln S*/d ln Φ:* recomputed with an independent S* for 32 solutions: 0.351–0.532. Record ring 0.357; cold rings (κ=0.150–0.159) 0.386–0.388; Saturns (0.777,1.12,1) 0.417, (0.600,1.12,1.25) 0.409, (1.357,1.075,0) 0.377. S/S* agrees with the stored values to five digits. "0.35 to 0.55" is right.

## Question 2: untested stretches
No stretch is left on which an error of Φ could matter for S<S* (S3). Not named in the text: the runs of S1, the steps of S2, and short ends colder than the maximum, for example (1.15,0) κ<0.58, (1.3,0.85) κ<0.61, (1.03,1.1) κ<0.38 and the Saturn (1.2,1) κ<0.93, where the ratio is below the maximum of the line.
Own tests of Saturns the text calls untested (J₂/Ω₂ as a polynomial in Ω₂²; a second version with the shape known from the spin-up run gives the same within 4·10⁻⁴):

| comparison | κ | defect / Φ | effect on S/S* |
|---|---|---|---|
| (1.4,0)–(1.4,0.7) | 1.55–2.0 | at most 2·10⁻⁴ | < 0.0001 |
| same, z<0.1 | 1.20 | −6·10⁻⁴ | 0.0001 |
| (2,0)–(2,1) | 2.18–4.0 | −1.4·10⁻³ at the cold end | 0.0003 |
| (2,1)–(2,1.8) | 2.18–4.0 | at most 2·10⁻⁴ | < 0.0001 |
| same, z<0.1 | 1.86 (the maximum) | −2.5·10⁻⁴ | < 0.0001 |
| (2,0)–(2,1.8), z<0.1 | 1.99 | −1.7·10⁻³ | 0.0003 |
| (1.12,1)–(1.12,1.25) | 0.78; 1.14 | −4.3·10⁻³; −4·10⁻⁴ | 0.0008; 0.0001 |
| same, z<0.1 | 0.71 | −4.3·10⁻³ | 0.0008 |

Below κ=1.14 only two lines with Ω₁=1.12 exist, and the two-line interpolation alone costs about 1·10⁻³ at κ=1.14, so part of the 4·10⁻³ is interpolation error. I cannot separate the rest: the solutions of (1.12,1.25) between κ=0.8 and 1.2 have z=0.01–0.02, and an error of S of some 0.1–1 % there would have a similar effect. `crude()` stops at κ=1.33 on (1.12,1.25) only because the gap between its solutions with z<0.01 (0.70 to 1.33) is just above its limit; the solutions with z<0.1 fill this gap and give the same defect.
Without any check remains, for the Saturns, only the coldest solution of (1.12,1.25), κ=0.60. The change of S/S* that corresponds to these defects is below 0.001, against a margin of 0.5.

## Question 3: points of review 7
| Item | Status |
|---|---|
| N2 | resolved (l.690); recounted: 193 rings with Ω₂ ≥ 1.25, all above the strings, by 0.028–0.074 with the stored ratio of the strings (direct f); at Ω₂=1.2 the six maxima with Ω₁ ≤ 1.2 lie above, by 0.013–0.020 |
| N3 | resolved (l.688, origin of both ranges) |
| n1 | resolved (1.165 in l.31 and 688) |
| n2 | resolved ("agree to about 3 %", l.682) |
| n3 | resolved (l.651) |
| n4 | resolved (l.578, "as far as both exist and Ω₁ ≤ 1.3"; 0.637) |
| n5 | resolved (note above the table of 6.3) |
| n6 | partly: start files of Z13, Z15j correct and present; the number 25 is wrong (m5) |
| n7 | resolved (data/README.txt l.18, 26) |
| n8 | resolved (l.33, README l.63) |
| n9 | resolved (README l.4) |

## Question 4: the claim
Yes. "Partial result: lemmas under stated assumptions (gas; first law with one term per horizon), leading-order matched asymptotics, and numerics without rigorous error bounds. Not a proof." is justified by the manuscript as it stands. It matches l.15, 18 and 33, README l.3–4 and l.61–69. None of the findings above is a condition for it. One formal step: README l.6 still reads "None yet: the final independent review of this text is running"; replace the line by the claim, otherwise README and claim field contradict each other.

## Not checked
- The PDE solver, the accuracy of S, J₁, J₂ themselves (the margin in S3 holds at fixed S, J₁, J₂), and the start values of Φ.
- Secs. 1–5, the literature quotations, the extrapolation Ω₁ → 1 (only the strings as end points of my tests), the fold fits.
- The factor d ln S*/d ln Φ for all solutions (32 of 2371; the full range is from the rerun of the author's script).
- Review 7 points only as far as listed; 6a and 6b were not reopened.
