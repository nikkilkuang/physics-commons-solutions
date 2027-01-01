> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 7: are the points of reviews 6a and 6b fixed? New errors? Claim. (PC-006469, frozen copy scratch/review7)

Start 2027-01-01 10:06:58 UTC, end 2027-01-01 10:24:26 UTC. Own scripts: `scratch/r7/scripts/`; reruns in a copy (`scratch/r7/run`), their output in `scratch/r7/out/`.
"l." = line of `solution/solution.md`. Nothing in the frozen copy was changed.

## Verdict
1. All MUST FIX items of 6a and 6b are resolved. All SHOULD FIX items are resolved except 6b-S6, which is resolved only in part.
2. No fatal error. The changes introduced one MUST FIX (N1): Sec. 6.2(5) gives a wrong, much too short list of the lines that are in no first-law loop, and says that the second test includes them. The numbers quoted for both tests are right. I found no sign that S < S* is affected.
3. Two SHOULD FIX: N2 (an inaccurate sentence on rings against limit strings) and N3 (origin of the range 0.76–0.87 not stated). The rest is minor.
4. The claim "partial result" is justified once N1 is corrected. It need not be weaker.

## Status of 6a
| Item | Status | Where; remark |
|---|---|---|
| M1 merger fits | resolved | l.676 (formula; merger assumed at Ω₂=1.1, 1.15; E_in is the evidence), l.665, l.680 (12 of 24, 14 of 24 fits); agrees with limit_table.txt; 0 and 5 of 212 recounted |
| M2 rings against strings | resolved | l.572, values recomputed; rest: n4 |
| M3 test of J₁ | resolved | l.624, l.540; agree with check_monotone.txt |
| M4 README "every ring" | resolved | README l.4; rest: n9 |
| S1 a–e | resolved | l.682, 698; l.678; l.684 (0.677/0.631, 0.723/0.657 as in limit_table.txt); l.684, but N2; l.31, but n1. Origin of the range: N3 |
| S2 | resolved | README l.61, l.698, l.28 |
| S3 | resolved | l.651; all end-point identities and the domain verified with sympy |
| S4 | resolved | l.29, l.628, README l.15 |
| S5 | resolved | l.18, 33, 46–47; README l.10, 62, 63 |
| S6 | resolved | (6.5) l.670–674, l.680; formula correct |
| S7, S8 | resolved | l.570 "[A]", l.567 |
| S9 | resolved | l.211; same definition as thermo.py |
| S10 | resolved | l.678 = limit.txt |
| m1 | open by design | README l.6 still says "None yet"; replace before submission |
| m2–m11 | resolved | l.585, 628, 633, 308, 692, 478, 439, 20, 434/443/404/8, 572/488, 652; rests: n3, n5 |

## Status of 6b
| Item | Status | Where; remark |
|---|---|---|
| M1 | resolved | l.678 |
| M2 | resolved | l.576–577; largest near hole 0.746 at (1.03,1.25); the four lines named have none (S off by a factor 2.2–11, J₁ by 30–870) |
| M3 | resolved | l.444; recounted: 320 + 12, 271 of the 320 at the end of their run |
| S1 | resolved | 646 (593), 1405 (1311), 308, 2359 (2179), 2691, 3018 recounted; K105j, K107h attached |
| S2 | resolved | all 67 entries of 6.4, 15 of 6.5, 15 of 6.3 recomputed: every mark follows the definition; rest: n5 |
| S3, S4, S5 | resolved | l.680; l.665–668; l.676 |
| **S6** | **partly** | second test added, but the list of lines is wrong: N1 |
| S7 | resolved | the README command now gives the stored output exactly; l.633 |
| S8 | resolved | l.624 |
| S9 | resolved | README l.61; agrees with table 6.2(4); finer grids change S/S* at the maxima by ≤ 0.0011 |
| S10 | resolved | data/README.txt; rest: n7 |
| S11 | resolved | README l.49; rest: n6 |
| minor 1–11 | resolved | l.488; 674; rows 1.02, 1.4; 478; 486; data/README + limit_inner.py (139 states agree with their records); 482; 0.87; check_helical rerun identical; README l.51–58; 684 |

## New findings
### FATAL
None.

### MUST FIX
**N1. Sec. 6.2(5), l.479–480: wrong list of lines "in no loop"; "A second test includes them" is not true for all.**
I rebuilt the net (phi_net.py) with the loops stored in rows_rings.json and rows_saturns.json.
- Two spins: 34 of the 56 lines with Ω₂>0 in the table of 6.4 have no stretch in a closed loop (the text names four, plus three cold parts): (1.03; 0.4, 0.7, 1.1, 1.15, 1.25), (1.05; 1, 1.1, 1.2), (1.07; 0.4, 1), (1.1; 0.4, 1.3, 1.6), (1.15,0.4), (1.2; 0.4, 1.3, 1.8) and 17 of the 19 lines with Ω₁ ≥ 1.3 (all but (1.4,1.25), (1.7,1.5); (1.7,0.6) has a single overlap of two runs at κ=2.23). On 15 of the other 22 the loops end hotter than the maximum, partly by little, partly by much ((1.1,1.2): κ ≥ 0.50, maximum at 0.344).
- One spin: all 15 lines of 6.3 are in loops, but on 10 of them (Ω₁=1.03 and 1.15–2.8) these end hotter than the maximum (by 2–31 % in κ), not only on (1.03,0). Here the second test does reach all maxima of the table.
- Saturns: none with Ω₂>0 is in a loop; for Ω₂=0 only Ω₁=1.2, 1.4, 2, 2.8 at κ ≥ 3, 2, 4, 6.
- 77 of the 98 two-spin loops and 17 of the 32 Saturn loops compare two overlapping runs on the same line. They test S only, not "S, J₁, J₂ and the interpolation together".
- check_lines.py has no test for the rings (1.05,1.5), (1.1,1.6), (2.8,1.8) and the Saturns (1.2,0.5), (1.2,1), (1.4,0.7), (2,1), (2,1.8). On (1.03,1.15) it ends at κ=0.349 in the coarser version, 0.498 otherwise (maximum 0.702 at 0.314), on the Saturns with Ω₁=1.12, Ω₂>0 at κ=1.35–1.40 (maxima at 1.136, 0.777, 0.600; the second is the 0.499 Saturn). It also ends well before the maximum on (1.2,1.4), (1.2,1.8), (1.3,1.4), (1.4,2), (1.7,1.9), (2,1.8), (2,2.2), and by 1–8 % in κ on (1.03,1.25), (1.05,1.25), (1.07,1.3), (1.4,1.5) and the Saturns (1.2,0), (1.4,0).
- 45 comparisons (34 rings, 11 Saturns) with an estimated interpolation error above 2·10⁻³ are discarded; the text does not say so. Their defects reach 3.5·10⁻².
- In the author's favour: the method is sound (errors common to neighbouring lines cancel in part), all quoted numbers are those of the output, and the rerun is identical. My own two-point test closes to 4·10⁻³ for the cold Saturns with Ω₁=1.12, Ω₂>0 and to 1.3·10⁻³ for (1.2,0.5)–(1.2,1). The largest defect (7.8·10⁻³) changes by several 10⁻³ with the interpolation variable, which supports "interpolation dominates".

*Replacement for "This tests … coldest Saturns. A second test includes them (`check_lines.py`):"*
"77 of the 98 two-spin loops and 17 of the 32 Saturn loops compare two runs on the same line and test only S; the others test S, J₁, J₂ and the interpolation together. Most cold parts are not tested in this way. For one spin the loops end hotter than the maximum on 10 of the 15 lines. Of the 56 lines with Ω₂>0 in the table of 6.4, 34 hang on the net at one point only, among them (1.03,1.1), (1.03,1.15), (1.03,1.25), (1.05,1), (1.05,1.1), (1.05,1.2), (1.07,1), (1.1,1.3) and all with Ω₁ ≥ 1.3 except (1.4,1.25) and (1.7,1.5); on 15 of the other 22 the loops end hotter than the maximum. No Saturn with Ω₂>0 is in a loop, and for Ω₂=0 only the hot parts of four lines. A second test covers most of these lines (`check_lines.py`):"
*Add at the end of l.480:* "Comparisons with an estimated interpolation error above 2·10⁻³ are not counted (34 for rings, 11 for Saturns). The second test does not reach the rings (1.05,1.5), (1.1,1.6), (2.8,1.8), the Saturns (1.2,0.5), (1.2,1), (1.4,0.7), (2,1), (2,1.8), nor the coldest parts of (1.03,1.15) (κ<0.35), of the Saturns with Ω₁=1.12, Ω₂>0 (κ<1.35) and of (1.2,1.4), (1.2,1.8), (1.3,1.4), (1.4,2), (1.7,1.9), (2,1.8), (2,2.2). There Φ has no independent check, apart from overlaps of runs on the same line."

### SHOULD FIX
**N2. Sec. 6.6, l.684: "for Ω₂ ≥ 1.2 rings at finite Ω₁ lie above the strings with the same (κ,Ω₂), by up to 0.09 (Sec. 6.4)".** Not true in general at Ω₂=1.2: at κ=0.231, Ω₁=1.07 the ring has 0.615, the string 0.693. The 0.09 is not in 6.4 (largest difference there 0.057); it comes from a hot ring (κ=1.15, Ω₁=Ω₂=1.2: 0.471 against 0.379).
*Replacement:* "for Ω₂ ≥ 1.25 the rings at finite Ω₁, and at Ω₂=1.2 those at the maxima near Ω₁=1, lie above the strings with the same (κ,Ω₂), near the cold ends by up to 0.08 (0.649 against 0.572 at κ=0.187, Ω₁=1.1, Ω₂=1.3)."

**N3. Sec. 6.6, l.682 (also l.28, 698, 710, README l.14, 61): the text does not say where the range 0.76–0.87 comes from.** It is defensible, but a reader cannot check it.
*Add after "≈ 0.85 (0.76–0.87)":* "(lower end: the largest ratio computed on a string, 0.758; upper end: 1/Ω₂ at Ω₂=1.15, the bound from (6.4) for membranes at Ω₂ ≥ 1.15)". If the author had other reasons, give those. The same for 0.70–0.76 (the fits give 0.700–0.746).

### MINOR
- n1. l.680 "between 1.15 and 1.2", but l.31 "between 1.165 and 1.2": use the latter in both.
- n2. l.676 "Both estimates of κ* agree": for Ω₂=1 and 1.1 E_in gives 0.427 and 0.319, just below the fitted ranges 0.436–0.479 and 0.329–0.346. Write "agree within 3 %".
- n3. l.645: the formula for f is correct (checked from the charges of 4.1) but is not in Sec. 4.2; "covered by Prop. 4" needs the reservation of l.585 (Ω₂ → ∞ at fixed κ).
- n4. l.572 "rings at the maxima lie below the limit strings … for Ω₂ ≤ 1.15": not at Ω₁=1.4 (0.547 against 0.539) and 1.7 (0.510 against 0.434); for Ω₂=0 and 1 at Ω₁ ≤ 1.05 no string is as cold as the maximum. Add "for Ω₁ ≤ 1.3, where both exist". 0.638 is the value with the direct f (first law: 0.637).
- n5. l.510 and the table of 6.4, Ω₁=1.07, Ω₂=0: text 0.638 (κ=0.904, E=30.8), tables6.txt 0.639 (0.895, 31.1; stored solution with Ω₁=1.06994). l.508, Ω₁=1.15: text κ up to 1.90, tables6.txt 2.30. Say that solutions slightly off the line are left out.
- n6. data/runs.txt, header: 21 lines have an empty option column, but 32 (not 21) have no option besides the grid. Z13 and Z15j give their start as "Z12i (state at …)" instead of the file name.
- n7. data/README.txt: M15 (a ring) is missing in the names; limit_inner.txt lists 7 states of LIM00, a run in superseded/ (no number in the text depends on them).
- n8. l.33, README l.63 "off by up to 11 %": this is the test in the corner Ω₁ ≤ 1.1, 1 ≤ Ω₂ ≤ 1.3; the global fit with one line left out is off by up to 20 % (l.580). Add it.
- n9. README l.4 "every ring considered here": the strut rings of 6.6 have Ω₁ ≤ 1. Write "every balanced ring considered here".

## Questions b, c, d
- b) Marks: all right. Line (1.03,1.25): 0.6767 at κ=0.167, E=214, still rising; continued linearly to κ=0 it gives 0.731–0.733, so "at most 0.74" holds under that continuation; near holes ≤ 0.746.
- c) Fits, E_in and all numbers agree with the output. No extrapolated number is presented as computed (text, README, figure).
- d) 307 runs, all files present, record counts agree, 46 without path; 27 + 146 stored states. See n6, n7.

## Claim
Justified, provided N1 is corrected: that passage now overstates a test on which the error estimate at the end of 6.2 rests. The claim need not be weaker. Recommended wording, since the lemmas for several horizons also use the first law with one term per horizon: "Partial result: lemmas under stated assumptions (gas; first law with one term per horizon), leading-order matched asymptotics, and numerics without rigorous error bounds. Not a proof." README l.6 must be replaced by the claim.

## Not checked
- The PDE solver; no solver job or README example was run (only start files and options compared with runs.txt).
- check_local, check_energy, folddbl, foldsat, m10, strut_table, thin_own, the flat-limit tests, check_sstar_max, fig_summary: not rerun (text compared with stored output only where changed; figure only viewed).
- E_in: script rerun and formula checked, the integral not programmed independently.
- Secs. 1–5 except the changed passages; literature quotations; novelty search; plan.md and log.md (not in the frozen copy).

Rerun with byte-identical output: tables6, check_lines, limit_table, limit_inner, limit, resolution, sec6_numbers, cold_ring_holes, check_corner, check_monotone, check_flat_saturns, check_helical, check_limit_background, check_seed, check_text_numbers, foldline.
