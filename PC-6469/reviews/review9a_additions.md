> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 9a: additions to Sec. 6.2(5) after review 8 (PC-006469, frozen copy scratch/review9)

Start 2027-01-01 11:03 UTC, end 11:11 UTC. Own scripts and output: `scratch/r9a/` (`mys.py`, `ally.py`, `owna.py`, `fac.py`, `loops.py`; in a copy of code and data: `run/code/r9b.py`, `r9dense.py`, `r9cov.py`, `r9crude.py`, `r9o13.py`). Nothing in review9 was changed. "l." = line of `solution/solution.md`.

## Verdict
1. `check_phi.py` computes what it is meant to compute; parts (a) and (b) rerun identically, and my own code reproduces (a) and (c). S<S*_K is not touched by anything below.
2. Two sentences of the new paragraphs are wrong as written: what "these tests" leave out (M1) and what the last reviewer did (M2). Two quoted bounds are slightly exceeded between the sampled κ (S4).
3. The margin "0.27 of Φ" is right, but it is presented without its scale: at the ring with the largest ratio Φ is only 1.8 % of E, so S*_K would be reached by an error of 1.3 % in E (S1).
4. The claim ("Partial result ... Not a proof.") is justified as worded. README, Sec. 0, Sec. 6.8 and status.json agree with each other in all numbers I compared.

Findings: FATAL 0, MUST FIX 2, SHOULD FIX 4, MINOR 5.

## FATAL
None.

## MUST FIX
**M1. l.486, "These tests leave out the step from Ω₂=0 to the first line with Ω₂>0."** False for two of the three tests.
- Closed loops: the graph of `covered()`, evaluated for the legs along Ω₂, has the spin-up legs that start at Ω₂=0 on closed loops for 7 of the 11 values of Ω₁: 1.05 (Ω₂=0-0.7, at κ=0.823 and 1.651), 1.07, 1.1, 1.15, 1.2 (0-1.2), 1.4 (0-1.25), 1.7 (0-1.5). Example: run Z105 starts at Ω₂=0 and meets K105a at Ω₂=0.4 with a defect of 3e-5. Not on loops: Ω₁=1.03, 1.3, 2, 2.8 and all Saturns.
- Cruder version: it uses (1.12,0) and (1.2,0) as partners of the Saturns (1.12,0.5) and (1.2,0.5) (9 comparisons, defects up to 2.7e-4).
- Only the second test leaves the step out (`which==1 or k[1]>0` in `test()`).

*Replace by:* "The second test leaves out the step from Ω₂=0 to the lines with Ω₂>0. This step lies on closed loops for Ω₁=1.05, 1.07, 1.1, 1.15, 1.2, 1.4 and 1.7, but not for Ω₁=1.03, 1.3, 2, 2.8 and not for the Saturns."

**M2. l.490, "(The last reviewer repeated the tests of this item with independent scripts, ...)".** Overstated. According to `review8_firstlaw.md` the reviewer rebuilt the graph of the loops and the overlap rule with own code, but reran `check_lines.py` unchanged and only read `test()`, `table()` and `crude()` line by line; S*_K was programmed independently for 32 solutions, the factor 0.27 checked that way for six. For the coldest rings of l.488 he had "a consistency check, not a closed test".
*Replace by:* "(Review 8 checked this item: loops, overlaps and the tests of the last three paragraphs with own scripts, the second and the cruder test by reading the code and rerunning it, `reviews/review8_firstlaw.md`.)"

## SHOULD FIX
**S1. l.490 (and "verified" in status.json): the margin is given without its scale, and two phrases say more than is shown.**
- At the ring with the largest ratio Φ=9.297, E=509.4, E−J₁−J₂=22.41. True Φ = 0.271 of the value used means E smaller by 6.78: 1.3 % of E, 30 % of E−J₁−J₂. "0.27" alone reads as if E could be wrong by a large factor. The direct test of E (item 9) ends at E=75 for two spins and has differences up to 1.4 % of E, so it cannot decide the sign at this ring. There the sign rests on the first law, S and J_i.
- "does not depend on such a bound": it does need one, only a weak one (error of Φ below 73 %). The heading "How wrong could Φ be?" is not answered; what is computed is how wrong Φ would have to be.

*Replace the first three sentences by:* "*How wrong would Φ have to be?* A defect is no bound for the error of Φ, because errors common to neighbouring lines cancel in it. But for the sign of S*_K−S a crude bound is enough: at fixed S, J₁, J₂ the ring with the largest ratio would reach S*_K only if the true Φ were 0.27 of the value used here, every other ring only if it were still smaller, and every Saturn only if it were negative. At this ring Φ is 1.8 % of E, so this is a change of E by 1.3 %, or of E−J₁−J₂ by 30 %; the direct test of E in (9) does not reach this size."

**S2. l.486, Saturns: 5.1e-3 measures the assumption of a constant J₂/Ω₂, and the range in κ is not given for five of the eight lines.**
- With one line only, J₂/Ω₂ is taken as constant from 0 to Ω₂ (docstring; not in the text). This concerns (1.4,0.7) at all κ, (2,1.8) for κ<2.184 and the rings (2.8,1) for κ<1.92. On (2,1.8) at κ=2.19 the defect is 5.2e-3 with one line and 1.6e-3 with two. So "closes to 5.1e-3" is no fair measure of Φ: wherever two or three lines exist, the largest defect is 1.6e-3.
- The common range with Ω₂=0 ends at κ=1.334 for Ω₁=1.12 and at 1.282 for Ω₁=1.2. The largest S/S*_K of these five lines lies at κ=1.136, 0.777, 0.600, 1.092, 0.931, that of (2,1.8) at 1.861. Only on (1.4,0.7) and (2,1) is it inside the range. On all 11 lines of rings it is inside.

*Replace by:* "For the Saturns (from Ω₂=0 to each of the 8 lines) it closes to 1.6·10⁻³ where two or three lines with Ω₂>0 exist. Where there is only one, J₂/Ω₂ is taken as constant: (1.4, 0.7), 7·10⁻⁴, and (2, 1.8) at κ<2.18, 5.2·10⁻³, most of it from this assumption. The comparison reaches down to κ=1.33 for Ω₁=1.12, 1.28 for Ω₁=1.2, 1.545 for (1.4, 0.7), 2.184 for (2, 1) and 1.983 for (2, 1.8); the largest S/S*_K lies in this range only for (1.4, 0.7) and (2, 1)."

**S3. l.488: the resolution of the test for the 13 coldest rings is missing.** "At most 2.5e-4" is right, but the continuation by 6 % has an error of the same size. With the line continued by its spline or by quadratic or cubic fits to its last 6 or 10 points, my defect at the ring with the largest ratio is +2.5e-4, +0.3e-4, -0.2e-4, +0.2e-4 (stored: -0.8e-4). At κ=0.2087, where runs X12r and X12s (different grids) meet, J₁ differs by 0.25 % and the stored defect is +1.5e-4 and -2.5e-4.
*Add:* "This is also the resolution of the test there: another continuation of the line changes the defect by up to 3·10⁻⁴, and two grids at the same ring (κ=0.2087) by 4·10⁻⁴."

**S4. l.486: "closes to 9.5·10⁻⁴ or better for the rings", "5.1·10⁻³ or better for the Saturns".** These are maxima over nine values of κ per line, which the text does not say, and both are exceeded in between. With 161 values of κ and the same formula: rings 1.06e-3 at (1.3,0.45), κ=1.193, and 1.01e-3 at (1.03,0.4), κ=0.843; Saturns 5.2e-3 at (2,1.8), κ=2.184. The stored table gives only 1.1e-4 for (1.3,0.45), because its nine κ miss the place. The reason there is not the step in Ω₂: on the line (1.3,0) the runs BF2 and L13 differ in Φ by 6-8e-4 from run A130 (defect at the points of A130 below 1e-4, at those of BF2 and L13 -6.4e-4 and -7.7e-4), and the spline through all of them overshoots to 1.06e-3. Review 8 had 9.9e-4 and 8.9e-4 at Ω₁=1.03 and 1.3.
*Replace by:* "to 1.1·10⁻³ for the rings (11 values of Ω₁ from 1.03 to 2.8; at Ω₁=1.3 the defect comes from the different values of Φ of the runs on the line Ω₂=0)", for the Saturns the text of S2; use about 150 values of κ in `check_phi.py` (costs seconds).

**Combined text for l.486 (M1, S2, S4, m2):** "The second test leaves out the step from Ω₂=0 to the lines with Ω₂>0. This step lies on closed loops for Ω₁=1.05, 1.07, 1.1, 1.15, 1.2, 1.4 and 1.7, but not for Ω₁=1.03, 1.3, 2, 2.8 and not for the Saturns. I tested it separately, with J₂/Ω₂ continued to Ω₂=0 from the two or three lowest lines with Ω₂>0. Relative to Φ it closes to 1.1·10⁻³ for the rings (11 values of Ω₁ from 1.03 to 2.8, in each case down to the κ of the largest S/S*_K; at Ω₁=1.3 the defect comes from the different values of Φ of the runs on the line Ω₂=0). For the Saturns (from Ω₂=0 to each of the 8 lines) it closes to 1.6·10⁻³ where two or three lines exist. Where there is only one, J₂/Ω₂ is taken as constant: (1.4, 0.7), 7·10⁻⁴, and (2, 1.8) at κ<2.18, 5.2·10⁻³, most of it from this assumption. The comparison reaches down to κ=1.33 for Ω₁=1.12, 1.28 for Ω₁=1.2, 1.545 for (1.4, 0.7), 2.184 for (2, 1) and 1.983 for (2, 1.8); the largest S/S*_K lies in this range only for (1.4, 0.7) and (2, 1)."

## MINOR
- **m1.** l.488: "15 rings" and "13 coldest ones" count one ring twice each (κ=0.4862 in X10r and X10s, κ=0.2087 in X12r and X12s): 14 and 12 different ones. Write "15 solutions" and "13 coldest solutions".
- **m2.** l.486, 488: say that the defects are relative to Φ (as in the paragraph on the second test).
- **m3.** l.490: "at most 0.004" is the product of two maxima of different solutions; solution by solution the largest change is 0.0027. Write 0.003.
- **m4.** l.439 (Sec. 6.1) calls 6.2(5) an "independent check of E", l.31 takes the error of the ratio "from the first law". Both clash with "a defect is no bound for the error of Φ". Write in l.439 "checks of E are 6.2(5) (consistency of S and J_i only), (6) and (9)", in l.31 "The estimated error of the ratio is ...".
- **m5.** `check_phi.txt`, part (c), counts 2063+308=2371 solutions; text, README and status.json have 2359. The difference is the 12 start points with Ω₂=0 (l.444). Add this to the docstring. After this review the last entry of "open_issues" and "reviews 1-8" in status.json need an update.

## Questions
**1.** Numbers of l.479-490 compared with `tables6.txt`, `check_lines.txt` and `check_phi.txt`: all agree with the stored output (but see S4). In particular: 95 % and maximum of the loops, 4/9/2, 5/12/39, 15/41/5, the end points of the cruder test, 2.8e-4 (15), 2.2e-5 (5), 2.5e-4 (13), 6 % (6.4), κ=0.204-0.216, 1.545, 2.184, 1.983, 0.271, 0.35-0.55. "S/S*_K > 0.712 on none of the lines" is right (18 solutions, all X12r or X12s; the best one on a line has 0.7118). "In no loop over different lines" is right (X10r and X12r have a loop only at their start points on Ω₁=1.03).
- *(a)* Signs and measure are right: with p=e²J₁ and x=e/(e+0.2), J₁dΩ₁ = p/e²·0.2/(1-x)² dx, ΔΦ=-∫J₁dΩ₁ at fixed κ. Recomputed from the raw records with own quadrature along the runs and the line: Ω₂=1, at most 2.8e-4 (stored 2.8e-4); Ω₂=1.2, five rings, 1.8e-5 (2.2e-5); continued line, 2.5e-4 (2.5e-4). The step at fixed κ is 2-48 % of Φ, so this is a real test.
- *(b)* Formula right (J₂dΩ₂ = (J₂/Ω₂) d(Ω₂²)/2). See M1, S2, S4.
- *(c)* y = true Φ / Φ used, from S*_K(E-(1-y)Φ,J₁,J₂)=S; S*_K grows with E, so S<S*_K exactly for a true Φ above yΦ. Direction and "every other ring only if it were still smaller" are right: I solved for y for all 2371 entries with a vectorised bisection (S*_K from `gg_entropy.py`): largest 0.2706 (ring with the largest ratio), next 0.2695; y<0 for 1400 of 2063 rings and for all 308 Saturns (largest -0.179).

Five solutions with my own S*_K (maximum of S over (r₊,a,b) with q-q_hole in the gas cone, SLSQP from 40 starts; a random search over the full cone with free signs of J_g finds nothing larger):

| solution (κ,Ω₁,Ω₂) | S*_K own / stored | S/S*_K | y | d ln S*/d ln Φ |
|---|---|---|---|---|
| ring (0.2040, 1.0192, 1.2), largest ratio | 89.047769 / 89.047769 | 0.7329 | 0.2706 | 0.357 |
| ring (0.4775, 1.0155, 1) | 89.296135 / 89.296135 | 0.7089 | 0.2002 | 0.359 |
| ring (0.8574, 1.02, 0), largest with one spin | 56.661663 / 56.661663 | 0.6793 | 0.1231 | 0.366 |
| Saturn (1.3575, 1.075, 0), largest Saturn | 11.732138 / 11.732138 | 0.5074 | -0.3170 | 0.377 |
| Saturn (0.7931, 1.2, 1), largest y of the Saturns | 4.628322 / 4.628322 | 0.4737 | -0.1791 | 0.450 |

In terms of E: the smallest relative change of E that gives S=S*_K is 1.2 % among the rings ((0.4775, 1.0155, 1), E=662) and 6.6 % among the Saturns; relative to E-J₁-J₂ it is at least 30 % and 46 %.

**2.** Energies, ratios, limits and their ranges (0.679, 0.733, 0.507; 346, 509, 22.2; 0.70-0.76, 0.76-0.87; 353, 662, 41.9; 2359; margins 26, 25, 24-30, 13-24 %) are the same in README, Sec. 0, 6.3-6.8 and status.json as far as they occur there. The claim has the same wording in README and status.json. Only m4, m5 and the scale of S1 remain.

**3.** Overstated: M2, and the two phrases in S1. The claim itself is not; no finding here is a condition for it.

## Not checked
- The PDE solutions, S, J₁, J₂ themselves, the start values of Φ. Everything in (c) holds at fixed S, J₁, J₂.
- `check_lines.py` was read, not rerun; its numbers were compared with the stored output only. For M1 I reused its graph with another output filter, not an own graph.
- The complete part (c) of `check_phi.py` was not rerun (replaced by the bisection above).
- Secs. 1-5, 6.3-6.6 (only the numbers named above), the literature, the rest of README.
