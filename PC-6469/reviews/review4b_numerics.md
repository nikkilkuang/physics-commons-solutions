> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 4b: the numerical part (Sec. 6) of `solution/solution.md`

Start: Thu Dec 31 19:29:59 UTC 2026. End: Thu Dec 31 20:51:56 UTC 2026 (both from `date -u`).

Reviewed: Sec. 6, Sec. 0 as far as it quotes Sec. 6, the table of 4.3, and Lemma 5 as used in Sec. 6. I worked in a copy (`scratch/review4b/`). My scripts are in `my/`, my runs in `solution/data/R*.jsonl` of that copy.
I changed nothing else. This report refers to the state of 19:31 UTC. While I worked, the main agent added new runs (I05c, I07s, I28s, I03, I05s, F03) to the original folder and an option (MXO) to the solver. I use some of the new runs as a check in findings 1, 4 and 5 and say so there.

Words used below. "Ratio" = S/S*_K. "kerr" = relative error of the surface gravity recomputed from a solution. z = max(ξ²)·min(1,S^{2/3}), as in 6.2. "Data cut" = kerr<10⁻³ and z<0.1, as in 6.2(2).
"Grid 12-22-24" = numbers of points in the two x-patches and in y.

## Verdict on the six items

1. **Thermodynamics.** Correct: with my own S*_K and my own start value for Φ I get the author's Φ to 0.4 % or better for all three families, and the largest ratios of 6.3 and 6.4 to within 0.0002.
2. **Solutions.** The coded equations, the boundary conditions and the extraction of κ, S, J₁, J₂ are right; finer grids lower the two largest ratios slightly (0.665 → 0.660, 0.661 → 0.655).
3. **Accuracy.** The "1 %" and "3 %" survive my re-solves, but none of the author's tests reaches the region with the largest ratios, the M=10 comparison is reported for 4 of 10 points only, and the data cut hides rings with a ratio up to 0.69.
4. **Fold tables.** Good to about 0.005 where solutions surround the fold; elsewhere they contain unmarked extrapolations, and new solutions show errors of about 0.01 for two spins with Ω₁ ≤ 1.07 and probably for one spin at E=150.
5. **Limit Ω₁ → 1.** The reduction and its first law are right, and 0.73 at Ω₂=0 is solid to about 0.01; 0.71 lies outside the stated data cut and is not the largest value (I get 0.73–0.74 on finer grids), and "about 0.8" is a hand estimate that I can confirm only as 0.77–0.83.
6. **Coverage.** I found no region where S>S*_K is likely, but several uncovered regions are not named in 6.7, and Sec. 0 is slightly too strong in two places.

**No fatal finding.** All my own numbers support S<S*_K. The findings concern numbers and statements that must be corrected.

## Findings

### Must fix

**1. "Doubly spinning rings (≤ 0.67)" is not true for the rings that were computed.**
Place: Sec. 0 item 4; 6.4 first paragraph ("the largest ratio is 0.661"); table row "1.05 | 1.2 | 0.51–3.00 | 0.512 | 60.9 | 0.585 | coldest"; 6.4 Coverage (ii) ("S/S*_K ≤ 0.652"); 6.8 ("≤ 0.67 for the computed solutions of finite charge").
Reason: the run I05 follows the line (Ω₁,Ω₂)=(1.05,1.2) down to κ=0.264, not only to 0.51. The colder part is dropped because kerr is 2·10⁻³ to 8·10⁻³. On it the ratio rises to 0.684. I solved this part again on finer grids:

| κ | grid | S | J₁ | J₂ | kerr | z | E | ratio |
|---|---|---|---|---|---|---|---|---|
| 0.3400 | 14-26-30 | 18.411 | 62.07 | 2.071 | 1.8e-3 | 0.007 | 71.8 | 0.659 |
| 0.3120 | 14-26-30 | 19.223 | 63.91 | 2.179 | 1.2e-3 | 0.007 | 73.9 | 0.671 |
| **0.2904** | 14-26-30 | 19.740 | 65.29 | 2.225 | **7.7e-4** | **0.010** | 75.4 | **0.679** |
| 0.2642 | 14-26-30 | 20.164 | 66.44 | 2.220 | 1.6e-3 | 0.012 | 76.7 | 0.688 |
| 0.2642 | 16-28-32 | 20.079 | 66.64 | 2.192 | 2.0e-3 | 0.013 | 76.8 | 0.686 |
| **0.2548** | 16-28-32 | 19.977 | 68.03 | 2.121 | **6.0e-4** | **0.002** | 78.2 | **0.682** |
| 0.2500 | 16-28-32 | 19.884 | 68.85 | 2.081 | 2.2e-3 | 0.013 | 79.0 | 0.678 |

The two rows in bold pass the author's own data cut. Five more of my solutions, with kerr up to 4.6·10⁻³, scatter around this curve by up to 0.006. So the ratio levels off at 0.68–0.69 for κ=0.25–0.27. This is far below 1, but above the quoted 0.67. Two new runs of the author, which appeared while I was writing, confirm this. I evaluated them with my own Φ and S*_K. I05c gives 0.680–0.685 on the same line for κ=0.25–0.286. I03 follows the line (1.03,1.1):

| κ | S | J₁ | J₂ | kerr | z | E | ratio |
|---|---|---|---|---|---|---|---|
| **0.4360** | 30.967 | 166.30 | 2.999 | **7.8e-4** | **0.001** | 181.8 | **0.679** |
| 0.4182 | 31.836 | 169.59 | 3.091 | 1.3e-3 | 0.002 | 185.4 | 0.687 |
| 0.3854 | 32.811 | 175.97 | 3.122 | 2.0e-3 | 0.004 | 192.0 | 0.695 |
| 0.3604 | 32.600 | 181.19 | 2.963 | 3.5e-3 | 0.008 | 197.2 | 0.689 |

So the largest ratio of a computed doubly spinning ring is now 0.695. It was 0.688 on the line at Ω₁=1.05, so it grows towards Ω₁=1.
Smallest fix: take I03 and a finer run of the line (1.05,1.2) into the tables, write "≤ 0.70", say that the ratio still grows for Ω₁ → 1, and correct 0.652 in Coverage (ii).

**2. The limit solutions of 6.6 do not obey the data cut stated in 6.2(2).**
Place: 6.2(2) "A solution is used only if …"; table of 6.6; "the largest ratio found among limit solutions is 0.71".
Reason: `limit_table.py` uses kerr<4·10⁻³ and no limit on ξ². Only `data/README.txt` says so. For these solutions the factor s in 6.2(2) is 1, because S → ∞. Then 44 of the 124 solutions in the table violate 6.2(2), with ξ² up to 8.7. For Ω₂=0.5 to 1.3 they are exactly the coldest ones, on which the last ratio of each row and the merger fits depend:

| Ω₂ | used | outside 6.2(2) | largest ξ² | coldest in the table: κ, ratio, kerr, ξ² | coldest inside 6.2(2): κ, ratio |
|---|---|---|---|---|---|
| 0 | 28 | 5 | 8.7 | 0.945, 0.648, 8e-4, 0.11 | 0.957, 0.639 |
| 0.5 | 15 | 7 | 5.5 | 0.837, 0.670, 4e-3, 5.5 | 0.876, 0.639 |
| 1 | 18 | 6 | 2.9 | 0.525, 0.687, 4e-3, 2.9 | 0.570, 0.649 |
| 1.1 | 11 | 9 | 1.6 | 0.406, 0.694, 4e-3, 1.6 | 0.456, 0.653 |
| 1.2 | 28 | 11 | 0.43 | 0.200, 0.712, 4e-3, 0.43 | 0.300, 0.651 |
| 1.3 | 12 | 6 | 0.41 | 0.159, 0.571, 3e-3, 0.41 | 0.248, 0.564 |
| 1.5 | 12 | 0 | 0.005 | 0.200, 0.434, 6e-4, 0.003 | same |

6.2(8) quotes 2·10⁻³ as the worst first-law error "where the κ error is below 10⁻³". For the other solutions used, `limit_table.txt` shows 1.6 % (Ω₂=1.2) and 3.3 % (Ω₂=1.3).
The numbers themselves hold: I solved (κ,Ω₂)=(0.2010,1.2) again on the grid 22-26-30 and got S_e=1.2725, f=0.17602, ratio 0.7121 (author 0.7121).
Smallest fix: state the weaker cut in 6.6 and in 6.2(2), and give kerr and ξ² of the coldest solution of each row.

**3. The accuracy tests do not reach the region of the largest ratios.**
Place: 6.2(3) and 6.2(4).
Reason: among the 589 pairs of ring solutions with z<0.1 in the resolution test, none has Ω₁<1.09 and κ<1. None of the 1590 ring loops has an end point with Ω₁<1.09 and κ<1.3. All largest ratios of 6.3 and 6.4 lie there. The loop numbers also look larger than they are: 952, 638 and 69 loops come from only 136, 57 and 13 pairs of runs.
My re-solves fill the gap:

| state | author: grid, S, J₁, z, ratio | mine: grid, S, J₁, z, ratio |
|---|---|---|
| ring (κ,Ω₁)=(0.9211,1.03) | 12-22-24, 23.837, 137.22, 0.079, **0.6648** | 14-26-28, 23.536, 136.64, 0.017, **0.6600**; other reference metric: 23.564, 136.67, 0.019, 0.6605; grid 20-32-34: 23.573 and 23.642, 136.79 and 136.89, 0.030, 0.6605 and 0.6616 |
| ring (0.6483,1.05,0.7) | 12-22-24, 15.686, 58.706 (J₂ 0.7028), 0.039, **0.6613** | 14-24-26, 15.500, 58.822 (J₂ 0.6860), 0.028, **0.6554** |
| ring (0.2642,1.05,1.2) | 12-22-24, 19.906, 65.883 (J₂ 2.187), 0.062, 0.6843 | see finding 1 |
| Saturn (1.3577,1.12) | 8-10-12-22-12-16, 3.4072, 7.1996, 0.082, **0.4922** | 8-12-14-26-14-20, 3.4126, 7.2078, 0.041, **0.4925** |

So the errors are 0.2–1.3 % in S and up to 1.2 % in J₁. This agrees with "3 % for 0.03<z<0.1". The stored S scatters by about ±0.5 % from one κ to the next near these states. A quoted maximum therefore picks an upward fluctuation. The effect on the ratio is below 1 %.
Smallest fix: add these pairs (or own ones) to 6.2(3), say where the pairs and loops lie, and give the number of independent pairs of runs.

**4. Rows E=100 and E=150 of the fold table in 6.3 are extrapolations. The text calls them "at the cold edge of the data".**
Place: 6.3 "For E ≥ 0.1 the folds lie between own solutions"; "The rows E ≥ 100 lie at the cold edge of the data"; "a linear extrapolation of the last rows in Ω₁−1 gives 0.72–0.73".
Reason: the folds are at κ=0.853 (Ω₁=1.038) and κ=0.845 (Ω₁=1.031). The coldest stored solutions near them have κ=0.920 (Ω₁=1.03), 0.872 (1.05) and 0.945 (Ω₁ → 1). So the folds are about 5 % and 8 % colder than any stored solution with nearly the same Ω₁. The test `inside` in `foldline.py` passes only because it accepts neighbours within ±0.08 in 1/Ω₁², so the line Ω₁=1.07 counts as a neighbour of Ω₁=1.03. The first sentence is therefore wrong for these rows.
I followed the line Ω₁=1.03 down to κ=0.891 and solved the last point on several grids:

| grid | S | J₁ | max ξ² | ratio at κ=0.8907, E=153–154 |
|---|---|---|---|---|
| 14-26-28 | 24.80 | 141.6 | 0.18 | 0.676 |
| 16-28-30 (two reference metrics) | 24.69–24.73 | 141.5–141.6 | 0.26–0.28 | 0.674 |
| 20-32-34 (two reference metrics) | 24.36–24.62 | 140.9–141.6 | 0.37–0.39 | 0.668–0.672 |
| 14-40-28 (new run F03 of the author) | 24.36 | 141.3 | 0.33 | 0.668 |

The finest grid is the best one: there my own Ricci test gives the smallest violation (finding 10). So my first grid gives a ratio that is too high by 0.004–0.008 here, and the author's grid (12-22-24) is coarser still. At κ=0.9211 this effect is smaller (finding 3). With the finer values I made a different fit (radial basis functions for S and J₁ directly):

| E | text | mine |
|---|---|---|
| 50 | 0.654 | 0.654–0.655 |
| 100 | 0.672±0.002 | 0.667–0.671 |
| 150 | 0.682±0.0035 | 0.671–0.677 |

So the row E=150 is probably too high by 0.005–0.01. My folds are at κ=0.855–0.873. That is still 2–4 % colder than my coldest solution, so my values are extrapolations as well.
The extrapolation to Ω₁=1 is not a confirmation of 0.73: the pairs of rows (50, 100) and (100, 150) of the table give 0.714 and 0.727. With √(Ω₁−1) in place of Ω₁−1 they give 0.76 and 0.78. My values give 0.69–0.71 and 0.72–0.75.
Smallest fix: mark both rows like the row E=10 of the Saturn table, raise the spread to 0.01, and drop the extrapolation or give its range.

**5. The two-spin fold table in 6.4 has unmarked extrapolations, too small errors, and a wrong conclusion for Ω₁ ≤ 1.1.**
Place: table "Ω₁ \ s"; "the half spread is ≤ 0.003 unless given"; "At fixed Ω₁ the ratio at the fold hardly depends on the S² spin"; Coverage (i).
(a) No doubly spinning solution has Ω₁>2.8 or Ω₁<1.05. For s<1 the rows 10.00, 4.00 and 1.03 therefore rest on the flat rings, the limit strings and the fit. The entries (2.8, s ≤ 0.7), (2.0, s ≤ 0.5) and (1.05, s=0.9 and s ≤ 0.5) are outside the convex hull of the finite solutions. The table does not mark this. The largest E of a doubly spinning solution is 67, but the row 1.03 has E=158–194.
(b) `data/folddbl.txt` contains a test in which one line is left out. It shows errors up to 10 % in S and in the ratio: 10 % for (2.0,0.6) and (1.4,2.5), 8 % for (1.1,1.0) and (1.4,1.1). 6.3 reports this test for one spin. 6.4 does not mention it.
(c) My own fit (S, J₁, J₂/Ω₂ interpolated directly) agrees within 0.003 for 1.2 ≤ Ω₁ ≤ 2 and s ≥ 0.5. It differs by more than the quoted error at the edges. The last column is the same fit with the new runs I03, I05s, I07s and my rings of finding 1 added:

| (Ω₁, s) | text | mine, data of 19:31 | mine, with new runs |
|---|---|---|---|
| (4, 0.35) | 0.392±0.008 | 0.408 | |
| (2.8, 0.35) | 0.420±0.009 | 0.438 | |
| (2.0, 0.35) | 0.471±0.003 | 0.480 | |
| (1.1, 0.95) | 0.619±0.005 | 0.628–0.629 | 0.627–0.629 |
| (1.1, 0.9) | 0.621±0.003 | 0.626–0.628 | 0.625–0.626 |
| (1.07, 0.95) | 0.634±0.007 | 0.643–0.644 | 0.645 |
| (1.05, 0.95) | 0.646±0.008 | 0.653–0.655 | 0.658 |
| (1.05, 0.9) | ~0.652±0.002 | 0.652–0.655 | 0.658 |
| (1.05, 0.40) | 0.662±0.001 | 0.669–0.672 | 0.670–0.672 |
| (1.03, 0.40) | 0.674±0.002 | 0.686–0.688 | 0.686–0.687 |
| (1.03, 0.35) | ~0.678±0.000 | 0.692–0.693 | 0.692 |

(d) The new runs decide between the two fits, because neither fit had used them. At (κ,Ω₁,Ω₂)=(0.4514,1.03,1.1), s=0.38, the solution has the ratio 0.671. The fits of `folddbl.py` give 0.657–0.660 there, with S too low by 3.2 %. Mine give 0.668–0.671. On the line (1.05,0.35) near the fold (κ=0.832–0.838, s=0.92) the solutions have 0.659–0.661. `folddbl.py` gives 0.624–0.652, mine 0.652–0.654. So the dip of the table at s=0.90–0.95 for Ω₁ ≤ 1.1 is an artefact of the fit, and the quoted errors are too small there.
(e) At Ω₁=1.03 the ratio on the line Ω₂=1.1 reaches 0.695, against about 0.67–0.68 at the fold without S² spin. At Ω₁=1.05 it goes from 0.656 to 0.68–0.69 (finding 1). So close to Ω₁=1 the S² spin does raise the ratio, by about 0.02–0.03. The limit problem shows the same trend (0.73 → 0.76 → about 0.79).
Smallest fix: fit again with the new runs, mark the extrapolated entries, report the left-out-line test, give ±0.01 at the edges and for Ω₁ ≤ 1.1, and restrict the sentence on the S² spin to 1.2 ≤ Ω₁ ≤ 1.7.

**6. The comparison with the published M=10 rings covers 4 of 10 points, and one omitted point disagrees by 2.2 %.**
Place: 6.2(5) "to 0.02–0.11 % on both branches"; 4.3(ii) "between 1.24 at ε = 0.12".
Reason: `m10.py` stops at κ=0.86 and κ=1.5. On the fat branch only J=7.4119 is compared, next to the cusp at J=7.408. The stored solutions allow more (own area minus published area):

| branch | J | published A_H | difference |
|---|---|---|---|
| thin | 7.4181, 7.4984, 7.6116 | 17.247, 15.227, 12.801 | 0.0 to +0.1 % |
| thin | 7.7541 | 10.247 | −0.03 to −0.05 % |
| thin | **7.9054** | 8.167 | **−2.2 %** (own 7.990) |
| fat | 7.4119 | 17.412 | 0.0 to +0.1 % |
| fat | 7.4324 | 16.713 | −0.2 to +0.1 % |
| fat | 7.4472 | 16.240 | −0.4 % (stored solutions with z up to 0.1) |
| fat | 7.4673, 7.5424 | 15.338, 11.692 | not reached (κ<0.75) |

At κ=2.00 I get the published area (8.162) but J=7.893 instead of 7.905. So the last digitised point may be misread. It is used in 4.3(ii): it gives (S/S_lead−1)/ε=1.89, while the four other thin points give 1.61–1.65. With the own rings the factor at ε=0.12 is 1.21, not 1.24.
Smallest fix: list all ten points with the result, and correct or drop the value 1.24.

**7. "≈ 0.79" for Ω₂=1.1 and 1.2 and "≈ 0.8 for all Ω₂" have no script and no error.**
Place: 6.6 "extrapolating by hand gives …"; Sec. 0 item 4; 6.8.
Reason and my numbers:
- Ω₂=1.1: my own merger fit, which reproduces the values of the text for Ω₂ ≤ 1 (see item 5 below), gives κ*=0.337–0.338, r*=0.483–0.485, ratio 0.783–0.785.
- Ω₂=1.2: this fit fails. I cooled the string further than the author: κ=0.188, 0.181, 0.174, 0.168 give ratios 0.719, 0.723, 0.727, 0.727 (f from the first law; with the direct f 0.719, 0.725, 0.731, 0.747; kerr 3–6·10⁻³; grid 22-26-30). On the grid 24-28-32 I get 0.729 at κ=0.174, 0.729 and 0.735 at κ=0.168 (two reference metrics), 0.736 at κ=0.165 and 0.741 at κ=0.162, with the direct f and kerr 3.3–4.7·10⁻³. So the largest ratio among limit solutions is now 0.73–0.74, not 0.71, and it still rises slowly. Kerr membranes exist here only for κ ≤ 0.164. Continuing S_e and J_e linearly to the membrane curves gives κ* between 0.07 and 0.13, r* between 0.48 and 0.51, and a ratio between 0.78 and 0.81.
- κ* falls with Ω₂ (0.86, 0.78, 0.46, 0.34, about 0.1), so the merger line should reach κ=0 a little above Ω₂=1.2. The membranes with κ=0 have ratio 0.827 at Ω₂=1.20 and 0.766 at Ω₂=1.25. The author has no string between Ω₂=1.2 and 1.3. I followed the line Ω₂=1.25 from κ=0.40 to 0.18. There the ratio rises from 0.560 to 0.642 (kerr ≤ 3.2·10⁻³). At κ=0.2 it is 0.712 for Ω₂=1.20, 0.694 for 1.218 and 0.633 for 1.25. So at fixed κ the ratio falls beyond Ω₂=1.2, and the largest values lie at Ω₂ ≈ 1.1–1.2, close to the merger.
So "about 0.8" is reasonable, with an uncertainty of about ±0.03. A value close to 1 would need r* close to 1. All mergers have r*=0.43–0.51, so nothing points to that.
Also, "with r<r* and therefore a smaller ratio" is true for Ω₂ ≤ 1 only. At Ω₂=1.2 the membranes that continue the string have r growing from 0.44 at κ=0.156 to 0.529 at κ=0. They are Kerr holes, so S<S*_K is not affected.
Smallest fix: put the estimate into `limit_table.py`, quote 0.77–0.83, and correct the sentence.

**8. Uncovered regions that 6.7 and Sec. 0 do not name.**
Place: 6.7; 6.4 Coverage (iii); 6.5; Sec. 0 item 4.
- Rings close to Ω₁=1. One spin: Ω₁<1.03 was computed only at κ=4.5. Two spins: nothing below Ω₁=1.05 (E above about 70); the new run I03 now covers one line at Ω₁=1.03. Everywhere else there is only the fit between these lines and the limit strings.
- Limit strings: none for Ω₂=1.1 with κ<0.41, for Ω₂=1.2 with κ<0.20, for 1.2<Ω₂<1.3 and for Ω₂>1.5. (My additional strings in finding 7 cover a part of this.)
- Doubly spinning rings with κ ≥ Ω₁: "S/S*_K ≤ 0.540" is the maximum of the sample, not of the region. For Ω₂ → 0 the family joins the singly spinning one, which has 0.598 at (κ,Ω₁)=(1.045,1.03).
- Lemma 5 needs J₁ to grow all the way to the coldest rings. This is tested only inside the fits. For rings colder than all solutions (κ/Ω₁ below 0.53 to 0.89, depending on Ω₁) it is an assumption. The last sentence of 6.3 should list it.
- Saturns: 6.5 has no coverage paragraph. It gives neither the case κ ≥ 2Ω₁ (151 solutions with Ω₂=0, ratio ≤ 0.363, margin m ≥ 0.012) nor a test that J₁ grows away from the fold.
- Sec. 0 says "with energies from 0.01 to 300". This holds for one spin only, and E>149 only for thin rings at κ=4.5. The range is 0.07–67 for two spins and 0.02–30 for Saturns.
Smallest fix: one line for each item.

### Minor

**9. The accuracy of J₂ is not given.** Place: table in 6.2(3). The same pairs differ in J₂ by up to 5.8 % at (0.500,1.100,1.05), 4.6 % at (0.525,1.19,1) and 3.9 % at (0.457,1.1,1). For Saturns the largest difference is 0.3 %. The effect on the ratio is small because (Ω₂−1)J₂ is small. Fix: add a column.

**10. z is only a rough error measure.** Place: 6.2(2), 6.2(3). In my re-solves z=0.079, 0.039, 0.062 and 0.082 went with errors in S of 1.3, 1.2, 1.3 and 0.2 %. For the limit string of finding 2, ξ²=0.35 went with 0.1 %. At (κ,Ω₁)=(0.8907,1.03) the maximum of ξ² even rises on finer grids, from 0.18 (14-26-28) to 0.37 (20-32-34). But the violation of the Einstein equations falls: the median of |R_ab+4g_ab| from 2.0·10⁻² to 4.7·10⁻³ and its 90 % value from 1.9 to 0.45. Fix: say so, and compare two grids for the solutions that carry a conclusion.

**11. Near the fold the Einstein equations are violated at order one at single points close to the horizon.** Place: 6.2. I computed R_ab+4g_ab in an orthonormal frame at random points off the grid. For (κ,Ω₁)=(0.873,1.05) the median is 0.02, the 90 % value 3 and the maximum 19. For (0.92,1.03) the 90 % value falls from 0.67 to 0.2 and the maximum from 5 to 1.4 on my finer grid. So this is a resolution effect in a small region, and S and J change by about 1 % only. Fix: one sentence, because a reader may take ξ² ≈ 0.02 for the size of the local error.

**12. The text does not say how E was checked independently of the first law.** Place: 6.1 "Energy". E comes only from the first law. `ringsolve.py` has a function `boundary` that computes E and J₁ from the Weyl tensor at infinity, but no script uses it and the text does not mention it. I ran it with its default settings:

| (κ,Ω₁) | E at infinity | E from the first law | J₁ at infinity | J₁ at the horizon |
|---|---|---|---|---|
| (3.0, 1.157) | 2.697 | 2.679 | 1.796 | 1.805 |
| (4.5, 1.022) | 65.4 | 64.8 | 61.2 | 60.8 |
| (1.5, 1.227) | 2.87 | 2.744 | 1.639 | 1.649 |

So for well resolved thin rings E is confirmed to 1–5 %. For the other three states I tried the result depends on the settings by 10 % or more, and my own version of this test was not better. The indirect checks are stronger: M=10, and lim e²J₁ = lim eΦ in the limit problem (10⁻⁴). Fix: mention these checks in 6.1.

**13. Counting.** Place: Sec. 0 "about 1950 stationary solutions". 6.3–6.5 give 846+1118+252+63=2279 solutions. The smaller number counts different parameter values (I find 1968). Fix: say so.

**14. The Smarr test in `ps_flat.py` tests nothing.** T and Ω_i are computed there from the first law, and the scaling direction of the first law is the Smarr relation. The result is right all the same: closed formulas for T, Ω₁, Ω₂ agree with it to 3·10⁻¹² for 40 random members. Fix: change the comment.

**15. The list of boundaries for Saturns out of equilibrium is not complete.** Place: 6.5 "Saturns that are not in equilibrium", cases (1) to (3). The case where the ring and the hole touch is missing. I tested it with the exact flat solution at 2·10⁶ random members of the three-parameter family. S is below the entropy of the static hole of the same mass everywhere (largest ratio 0.9999, for a ring far away). When the two horizons nearly touch (gap below 0.3 % in the rod coordinate), the ratio is at most 0.32. So the case is harmless for small Saturns. For Saturns of AdS size it is an assumption. Fix: name it as a fourth case.

**16. "Every ring and every equilibrium Saturn has Ω₁>1" is an input, not a result.** Place: 6.8 (A). 6.1 says correctly that Ω₁>1 is built into the code. The real evidence is that the charges diverge for Ω₁ → 1. For rings 6.6 shows this. For Saturns the text has no such evidence. The stored data contain it: with four lines Ω₁=1.075–1.4 and a cubic in Ω₁−1 I get (Ω₁−1)²J₁ → 0.069, 0.062, 0.053, 0.043 at κ=1.8, 2.0, 2.4, 3.0. This is within 3 % of the value f of the limit string without a hole. So these Saturns also run to infinite charge. Fix: reword (A) and add the numbers for Saturns.

## Checked and found correct

**Item 1.**
- S*_K: my own code (Kerr–AdS₅ formulas and gas cone) against the author's at 400 random charges: largest relative difference 7·10⁻⁹. A direct maximisation over all holes plus gas at 6 charges gives the same values.
- Slopes used in Lemma 5: with my S*_K the smallest ∂S*_K/∂J₁ at fixed E and J₂ is −3.13996 for J₂=0 (bound −π) and −5.71 for J₂>0 (bound −2π), 1500 random points each.
- Start value of Φ: I integrated from κ=∞ at fixed Ω_i, where Φ follows from the thin ring. This does not use the flat fits of the author. Own Φ minus author's Φ: up to 0.03 % for one spin (Ω₁=1.05, 1.3), up to 0.4 % for two spins (11 lines), up to 0.4 % for Saturns (Ω₁=1.2–2.8). Lines whose hottest solution has κ ≤ 2.1 are too short for this test. For Ω₁=1.07 I integrated at fixed κ=2.1 from the line Ω₁=1.05 instead: Φ=0.90819, author 0.90825.
- Largest ratios with my Φ and my S*_K: (0.9211,1.03): Φ=4.1706, E=149.0, ratio 0.6648. (0.6483,1.05,0.7): Φ=2.9332, ratio 0.6614. (0.8731,1.05): ratio 0.6596. The text has the same to 0.0001.
- The energy falls with Ω₁ at fixed κ/Ω₁ everywhere in the data range for one spin. So the rings of one energy form a single curve, as the use of the fold requires. This could be added to 6.3.

**Item 2.**
- Equations: I wrote the metric of 6.1 as my own function and computed the Ricci tensor by automatic differentiation. The median of |R_ab+4g_ab| in an orthonormal frame is 3·10⁻⁴ to 5·10⁻⁴ for well resolved rings, 2·10⁻⁴ to 9·10⁻³ in all four patches of three Saturns, and 5·10⁻⁴ to 0.1 for most limit strings. (6.1) solves the equations to 2·10⁻¹⁵.
- S, κ, J₁, J₂ from my own horizon integrals equal the stored values to all printed digits: 9 rings, and ring and hole of 7 Saturns, two of them with Ω₂>0. κ is constant on the horizons to 2·10⁻³ or better.
- Axes: B/P₂−1 at x=±1 and A/(H P₁)−1 at y=−1 are 10⁻⁹ to 10⁻⁶ for thin rings and at most 10⁻² for rings near the fold. At infinity all functions have their AdS values to 10⁻¹⁵.

**Item 3.**
- Re-solves: see the table in finding 3.
- All stored records, also the dropped and superseded ones, evaluated with my Φ and S*_K. The largest ratios outside the cut are 0.667 (one spin), 0.684 (two spins, finding 1) and 0.496 (Saturns). None contradicts S<S*_K.
- Flat limit: I compared with my own exact flat solutions at equal (κ,Ω₁,Ω₂). (value/flat−1)·Ω₁² is 0.9–1.6 (S) and 2.4–2.8 (J₁) for one spin and Ω₁=2.6–4. It is 1.2–1.6 (S), 2.6–2.9 (J₁) and 1.3–1.7 (J₂) for two spins at Ω₁=2.8. For Saturns at Ω₁=3.7–4 it is 1.0–1.3 (S_ring), 0.8–1.5 (S_hole), 2.2–2.4 (J_ring) and 1.2–2.3 (J_hole). All stay finite, as they should.
- Flat Saturn formulas: the first law holds to 8·10⁻¹⁰. They give min j=0.925 and max a=0.814, as quoted in 6.2(7). There is exactly one equilibrium Saturn for each of 17 values of κ/Ω. Its largest ratio is 0.288.
- Flat rings with two spins: the map from (λ,ν) to (κ/Ω₁,Ω₂/Ω₁) has a Jacobian of one sign at 20000 members, and its boundary goes to the boundary of the quadrant. So there is one flat ring for each (κ,Ω₁,Ω₂), and no second sheet is missed at large Ω₁. This could be added to 6.4.
- Table of 4.3: all six rows for finite R come out the same with my own leading-order formulas.

**Item 4.**
- Fold for one spin, own fit: E=0.1: 0.438; 0.5: 0.503; 1: 0.533; 2: 0.559; 5: 0.591; 10: 0.616; 20: 0.627; 30: 0.638; 50: 0.654. The text has 0.438, 0.502, 0.530, 0.560, 0.592, 0.610, 0.629, 0.640, 0.654. The published M=10 data favour 0.610.
- Fold of the Saturns, own fit with my own flat Saturns: agreement within 0.001 for E ≤ 2, 0.478–0.480 at E=5 (text 0.477), 0.494–0.498 at E=10 (text 0.492*).
- Flat fold with two spins: 0.3536 (s=1) falling to 0.3236 (s → 0, Ω₂ → Ω₁), as in 6.4.
- For 150 stored doubly spinning rings with κ<Ω₁ I followed the family at fixed (E,J₂) in my fit. All reach a fold, with κ<Ω₁ on the way. The fold has s ≥ 0.35 in 99 cases and s<0.35 in 51 cases. So a third of these rings are covered only by direct comparison, as Coverage (ii) says.

**Item 5.**
- S*_K → π(D²−J₂²)/D: with my S*_K the deviation falls like 1/D. For J₂=0.2D and 0.5D it is about 10⁻⁴ at D=10⁴ and 10⁻⁵ at D=10⁵, for J₂=0.8D eight times as much. The Kerr membrane formulas and 2r/(1+r²) agree with Kerr–AdS₅ at 1−a=10⁻⁶ to 6 digits.
- Finite rings extrapolated to Ω₁=1 with my own polynomials agree with the limit strings for κ=1.5, 2.6, 3.0, 4.5: S_e to 0.02–0.7 %, f to 0.03–0.4 %.
- First law of the limit strings, also across different Ω₂: four paths between Ω₂=1.1 and 1.5 close to 10⁻⁴ of f or better.
- Merger, own fit: 0.728–0.729 (Ω₂=0), 0.733–0.734 (0.5), 0.762 (1). The text has 0.723–0.730, 0.730–0.734, 0.757–0.763.

**Reproduction.** I deleted the caches in a second copy and ran `tables6.py all`, `foldline.py`, `foldsat.py`, `folddbl.py`, `resolution.py`, `m10.py`, `limit.py`, `limit_table.py`, `thin_own.py` and `sec6_numbers.py`. All outputs are identical to the stored files. The 52 rows of the line tables in 6.3–6.5 agree with `tables6.txt`, and the 25 rows of the fold tables in 6.3 and 6.5 and the 99 entries of the one in 6.4 agree with `foldline.txt`, `foldsat.txt` and `folddbl.txt`.

## My runs, for reuse

All are in `scratch/review4b/solution/data/`, in the author's record format. The logs are in `scratch/review4b/logs/`. Rings and limit strings were run with MODE=car MX=4 (limit strings also SPIN=2 FD=0.5 YH=0).

| file | family | path | grid | used in finding |
|---|---|---|---|---|
| RA, RH | ring, one spin | Ω₁=1.03, κ=0.9185–0.9211 and 0.921 → 0.891 | 14-26-28 | 3, 4 |
| RK, RP | ring, one spin | (0.8907,1.03) | 16-28-30, 20-32-34 | 4, 10 |
| RQ | ring, one spin | (0.9211,1.03) | 20-32-34 | 3 |
| RB | ring, two spins | (0.6456 and 0.6483, 1.05, 0.7) | 14-24-26 | 3 |
| RI, RJ | ring, two spins | (1.05,1.2), κ=0.264–0.340 and 0.250–0.264 | 14-26-30, 16-28-32 | 1 |
| RE | Saturn | Ω₁=1.12, κ=2.08 → 1.28 | 8-12-14-26-14-20 | 3 |
| RD, RN, RO | limit string | Ω₂=1.2, κ=0.235 → 0.168; κ=0.174 → 0.162 | 22-26-30, 24-28-32 | 2, 7 |
| RG, RM | limit string | κ=0.201, Ω₂=1.20 → 1.218; Ω₂=1.25, κ=0.40 → 0.174 | 18-22-26 | 7 |
