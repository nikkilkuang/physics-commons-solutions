> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 5b: numerical part (Sec. 6) of "ring horizons and the AdS5 Grey Galaxy phase diagram"

Referee without prior involvement. Started 2027-01-01 05:42:45 UTC, finished 2027-01-01 06:31:27 UTC (`date -u`). I read `task.md`, `README.md`, `solution.md` (Secs. 0-3 and 6), the code in `solution/code/` and the data in `solution/data/`. I did not read the earlier reviews.
My scripts and their output are in `reviews/review5b_scripts/`. Nothing outside `reviews/` was changed. "Ratio" means S/S*_K; solutions are given as (kappa, Omega1, Omega2).

## Verdict

**Yes, the numerics support S<S*_K for every computed solution.** With my own S*_K I reproduce the ratios of all 2565 solutions used. My own integration of the first law agrees with theirs, and my own curvature and Komar code confirms the charges of the 13 solutions I tested. The largest ratios are 0.679 (one spin), 0.733 (two spins) and 0.516 (equilibrium Saturns). I estimate that the errors I found shift these three values by less than 1 %; the distance to 1 is at least 27 %. I found no fatal error.

**Three statements claim more than the data show:**
- The limit Omega1 -> 1 for two spins: the quoted range rests on an undisclosed selection of fits (M1).
- The coverage statement for hot Saturns is false as written (M2).
- The interpolation test for two spins leaves out the region with the largest ratios (M3).

In addition, 87 % of the solutions come from runs that are not documented (M4).

**Wording I consider justified:** "For all 2565 computed stationary solutions S/S*_K <= 0.733, with a numerical error below about 1 % at the largest values. For Omega1 -> 1, extrapolation gives about 0.70-0.75 for one spin and 0.75-0.83 for two spins (Omega2 about 1.2). This is numerical evidence along lines in parameter space, not a proof. For two spins the region Omega1 < 1.1, 1.0 < Omega2 < 1.3 at small kappa is covered by a few lines only."

**Not justified:** "<~ 0.8" and "margin about 20 %" for the limit (the data allow 0.83 and 17 %); "the margin of Lemma 4 is positive for all of them" for the 295 Saturns; "lists start, options and path of every run".

## Findings

### FATAL
None.

### MUST FIX

**M1. Merger at Omega2=1.2: half of the fits were dropped for a reason the text does not give, and the range 0.781-0.801 is too narrow.**
- *Where:* 6.6 (table, "The cold end", conclusion), Sec. 0 table, 6.7(1), 6.8, README; `limit_table.py` line 74.
- *What is wrong:* the code keeps a fit only if `0<v[0]<L[0]['kap'] and v[3]<1.5e-2`. The text mentions only the second condition (error above 1.5 %), which no fit at Omega2=1.2 violates. The first condition removes 12 of the 24 fits, all those with p=2 or free p, because they give kappa* between -0.66 and -1.17. On every set of points these fits have a smaller residual than the accepted ones (rms 5e-4 to 5e-3 against 5e-3 to 1e-2). The free-exponent fit printed in `limit_table.txt` has kappa*=-1.145 and ratio 0.732.
- *Size:* I repeated the fits with kappa* >= 0 imposed (`merger12.py`). Fits within 1.5 times the best rms give kappa* = 0.008-0.149 and ratio 0.753-0.826. Four of the six free-exponent fits go to kappa* -> 0, ratio 0.826. Extrapolating the maxima of the finite-Omega1 lines to Omega1=1 (`seq.py`) gives 0.754-0.835, depending on the assumed power of Omega1-1; the power 0.5 fits best and gives 0.829-0.835.
- *Fix:* state both conditions, impose kappa* >= 0 in the fit, and quote 0.75-0.83. A bound without any fit: at Omega2=1.2 a membrane with kappa >= 0 has r <= 0.529, so the ratio at the merger is at most 0.827. Replace "<~0.8" and "about 20 %" by "<~0.83" and "about 17 %" everywhere. S<S*_K is not endangered.

**M2. Coverage (ii) for Saturns is false as written.**
- *Where:* 6.5, "kappa >= 2 Omega1: 295 solutions, S/S*_K <= 0.497, and the margin of Lemma 4 is positive for all of them".
- *What is wrong:* the 295 are a mixture of 162 solutions with Omega2=0, kappa >= 2 Omega1 and 133 with Omega2>0 and only kappa >= Omega1. For 7 of the latter the margin is negative, down to -0.0142 at (2.0,1.4,1.70). `sec6_numbers.txt` reports this minimum itself.
- *Size:* with kappa >= 2 Omega1 for all Saturns there are 198 solutions with ratio <= 0.363 and margin >= 0.0118, so the statement is true for these. The 7 exceptions have ratios of 0.35-0.38 and satisfy S<S*_K by direct comparison.
- *Fix:* quote the 198 solutions, and treat Omega2>0, Omega1 <= kappa < 2 Omega1 by direct comparison, as 6.4 does.

**M3. The interpolation test for two spins leaves out the solutions with the largest ratios.**
- *Where:* 6.4 "Between the lines"; `folddbl.py` (`W0,W1,KM=.66,2.2,.3`).
- *What is wrong:* only rings with kappa/Omega1 > 0.30 and 0.66 < rho/Omega1 < 2.2 enter the fit and the leave-one-line-out test. The text says "near the fold" and gives no limits. Outside are 328 of the 1482 two-spin rings, among them 40 of the 50 largest ratios and the record 0.7329; the largest ratio inside is 0.7098.
- *Size:* the quoted errors (2 %, 8 %, 30 %), which I can reproduce, say nothing about the region that matters most. The lines are sparse there too: between Omega2=1.0 and 1.3 the rings with Omega1 <= 1.1 and kappa < 0.6 have only Omega2 = 1.0, 1.2, 1.25 (3 rings) and 1.3, and for Omega1 <= 1.03 only 1.0 and 1.2. At Omega1=1.05 the line maxima are 0.667, 0.684, >=0.625, 0.469 at Omega2=1.0, 1.2, 1.3, 1.5.
- *My test in that corner* (`corner.py`): with one line at Omega2=1.2 left out, interpolation in Omega1 predicts its maximum to 2 %. Interpolation in Omega2 between the lines at Omega1=1.05 and 1.10 (kappa 0.34-0.42) is off by 5-10 %. So S<S*_K is safe between the lines (1.1 times 0.733 is 0.81), but the largest ratio over all Omega2 is not known better than this.
- *Fix:* state the limits of the fit, give a test for the left-out corner, and add lines at Omega2=1.1 and 1.25 for Omega1=1.03-1.07. Without them, say that the maximum over Omega2 is known only on the computed lines.

**M4. Most runs are not documented.**
- *Where:* `data/runs.txt`, `data/start/`; README and `data/README.txt`, which say that every run used is listed and stored there.
- *What is wrong:* 152 of the 183 ring and Saturn runs used are in neither place. They hold 2243 of the 2565 solutions (87 %), including the three records (A101r, X12s, T105b). The limit runs LT4, LT11, LT12, LT12b and LT125, which supply the coldest strings at Omega2=0, 1.1, 1.2 and 1.25, are missing as well. The option MPF=14 used for X12s is not explained in `ringpath.py`.
- *Fix:* regenerate both from the final set of runs, and let a script check that every tag in `rows_*.json` and in `LINES` is present.

### SHOULD FIX

**S1. The field equations are satisfied less well than 6.2(3) suggests.**
- *What is wrong:* the text divides |R_ab+4g_ab| by 4 max|Riemann|. Compared with |R_ab|=4, the record ring has a median residual of 2.5 % and 6 % in its two patches (table in C). The Saturn with the largest ratio (T105b) has a median of 40 % in the whole patch around the hole. The cold-end ring K120j (0.2421,1.2,1.4), which passes the cut with z=0.094, has a median of 95 % in its second patch.
- So "the large values occur at single points close to the horizon of the coldest solutions" is wrong: for these solutions they fill a whole patch. The 19 solutions tested in 6.2(3) include no ring at the cold end of a line.
- *Saturns do not always converge:* I compared R_ab+4g_ab (median of the Frobenius norm) at the same points on the authors' coarse and finer grids (`sat_conv.py`). Around the hole it falls by a factor of 3 for T112 and T105. It rises from 0.010 to 0.034 and from 0.008 to 0.033 in patches 1 and 2 of T105. For TK112b (0.8248,1.12,1.0) it stays the same in patches 3 and 4 (0.014 and 0.015; 0.092 and 0.083), with the same tensor structure (median cosine 0.88 and 0.93). The authors' own curvature code confirms the unchanged size for TK112b (`sat_theirs.py`). Here the DeTurck vector tends to a small non-zero field. A likely reason is that the finer run takes the coarse solution as its reference metric and inherits its defects; I did not prove this. In `resolution.txt` max xi^2 does not fall for 6 of 8 Saturns either.
- *Size:* the charges react much less. My Komar charges are constant to 0.5 % or better, except 0.6 % (J1, cold end of A110c) and 0.7 % (J2, K120j). With a stricter cut (z<0.01, kappa error <3e-4) the largest ratios are 0.679, 0.731 and 0.506, so the conclusion does not depend on the bad solutions.
- *Fix:* give the residual relative to 4 as well, correct the sentence, mention the missing convergence for Saturns, and tighten the cut to z<0.01 (this removes 231 of 2176 rings and 83 of 389 Saturns).

**S2. No resolution test at the record solution.**
- *Where:* 6.2(4) and "At the maxima of the lines a finer grid changes it by less than 0.002".
- *What is wrong:* there is no finer-grid run for X12s, X10s or X10t. The only comparison is X12r against X12s at (0.2087,1.0211): S +0.09 %, J1 -0.25 %, J2 +0.60 %.
- *My test:* I solved X12s again on the grid 22,26,58 (stored: 20,24,52), first with the stored solution as reference metric, then once more with the result as its own reference. Both solves converged.
  - S changes by +0.24 % and then +0.34 % in total, J1 by +0.09 % and +0.11 %, J2 by +0.8 % and +1.2 %. The ratio stays at 0.733 (0.7330 with the stored Phi), because the shifts in S and in S*_K cancel.
  - The Komar spread falls from 1.7e-3 to 2.1e-4 (J1) and from 2.0e-3 to 4.4e-4 (J2). The median residual falls from 0.10 to 0.028 in patch 1, but only from 0.23 to 0.19 in patch 2.
  - The kappa error is 1.4e-3, outside the authors' cut, against 8e-4 on the stored grid. So neither grid resolves this ring well.
  - On the coarser grid 18,22,46 Newton did not converge.
- *Fix:* add a run that meets the cut (more points near the inner axis), and quote 0.733 with an error of about 0.005.

**S3. Several "interior" maxima are smaller than the error quoted for the cold ends.**
- *Where:* 6.4 ("all other lines have passed their maximum"), 6.5 ("interior").
- *What is wrong:* the ratio falls by less than 1 % from the maximum to the coldest solution for (Omega1,Omega2) = (1.05,1.5) 0.00 %, (2,1.8) 0.11 %, (1.1,1.6) 0.12 %, (1.2,1.4) 0.30 %, (1.2,1.3) 0.43 %, (1.4,1.25) 0.49 %, (1.3,1.15) 0.61 %, (1.7,1.1) 0.88 %, (1.02,0) 0.94 %, and for the Saturn lines at Omega1=1.12 with Omega2=0, 0.5, 1: 0.93 %, 0.33 %, 0.66 %. The text gives an uncertainty of about 0.01 at the cold ends. At (1.2,1.4) the fall begins where z rises from 0.01 to 0.09.
- On all other lines with an interior maximum the ratio falls by 1.2-27 %, and I consider these maxima real.
- *Fix:* mark these lines as "flat at the cold end".

**S4. The largest limit ratios come from strings that fail the cut of 6.2.**
- *Where:* 6.6 table; `limit_table.py` (`KMAX=4e-3`), `foldline.py` and `folddbl.py` (kappa error only, no cut in xi^2).
- *What is wrong:* the text states the weaker kappa cut but not its effect. The values 0.731 (Omega2=1.1) and 0.727 (1.2) belong to strings with kappa error 3.5e-3 and 3.9e-3 and xi^2 = 2.5 and 6.9. For Omega2 = 0, 0.5, 1, 1.1, 1.2 only 25/31, 8/15, 12/18, 3/18, 18/55 strings pass the standard cut.
- *Size:* with kappa error <1e-3 the merger ranges become 0.700-0.746, 0.700-0.752 and 0.716-0.781 for Omega2 = 0, 0.5, 1 (text: 0.712-0.742, 0.716-0.750, 0.733-0.779).
- *Fix:* give both versions and quote the wider range.

**S5. Counts from different versions of the data.** Sec. 0 says "about 2350" solutions, 6.2 says 2552 of 2879. The files now hold 2565 rows from 2964 records: 694 rings with Omega2=0 (the text counts the 682 from one-spin runs), 1482 with Omega2>0 (1481 in the text, 1478 in `sec6_numbers.txt`), 225+164 Saturns. In 6.4 the entry (1.10,1.30) is now 0.6447 at kappa=0.202, so "3.3 % at Omega1=1.1" becomes 3.5 %. The README calls this an interim version; the numbers must agree before release. *Fix:* run all table scripts once on the frozen data and insert the numbers by script.

**S6. Saturn lines labelled 1.05 and 1.07 are at Omega1=1.0550 and 1.0750** (6.5 table, headline and (Omega1-1)^2 J1 series). Omega1-1 is off by 10 % and 7 %, which matters in a limit Omega1 -> 1. *Fix:* print three decimals.

**S7. E=0.5 is missing in the Saturn fold table without a remark.** `foldsat.txt` says "not bracketed for 2 of 6 fits". The spread in kappa (up to +-0.54, at E=0.05) is not shown either. *Fix:* add both.

**S8. The tenth published ring at M=10.** 6.2(6) says it "lies at a colder ring than my lines reach". arXiv:1412.5680 gives 0.6 <= kappa <= 2.0 for its ten solutions, and the lines reach kappa=0.535 at E=10. Interpolating their lines I get J=7.505, A=13.70 at kappa=0.6; the published coldest point is (7.542, 11.69), an area 15 % smaller. It lies close to the continuation of the curve A(J) and would need kappa of about 0.50. *Fix:* state this discrepancy.

**S9. Conical defects are not stored for every solution, and one solution violates the cut.** 6.1 says they "are stored and restricted". 322 of the 2565 rows (188 rings, 134 Saturns, from 31 early runs) have no entry, and `good()` then assumes 0. The limit strings at Omega2=0.5, 1, 1.3 and 1.5 have none either. I computed them for the last stored state of these 31 runs (`axes_own.py`): 30 are below 7e-4. S9 at (2.0,1.4,0), which is in the tables with ratio 0.42, has 6.3e-3, above the limit of 5e-3; the authors' own function `axesS` gives the same value. *Fix:* compute and store them, and drop that solution.

**S10. J1 turns down again on the cold side systematically at high energy.** 6.3 reports 73 of 96 cases with one minimum. Of the 23 exceptions 22 are at E >= 50: 3, 4, 5, 5, 5 of 6 fits at E=50, 100, 150, 200, 300. The effect is at most 1.1e-3. At Omega1=1.03 and 1.02 the coldest rings have kappa/Omega1=0.756 and 0.813, so the range down to 0.68 is extrapolated there. *Fix:* say that for E >= 150 the assumption of Lemma 5 is not verified below kappa/Omega1 of about 0.76.

**S11. Accuracy statement in the README.** "Within 2 % at the coldest ends and within 0.1 % elsewhere" disagrees with `resolution.txt`: the largest Saturn difference (2.4 % in S) is at a hot solution (10,3.8,0), and one-spin rings with z=1e-3 to 1e-2 differ by up to 0.7 % in S and 1 % in J1. *Fix:* quote the table of 6.2(4).

### MINOR
1. 6.4: `folddbl.txt` reports ratios up to 12 % above the fold value (Omega1=1.2, s=0.8) and monotonic J1 in only 48 of 60 cases. The text says only "not accurate enough"; give the numbers.
2. 6.1 does not give the blending function b, the constant c and the grid maps, and the `.npz` files do not contain the reference metric. So xi cannot be recomputed from the stored solutions.
3. 4.2 gives J1 >= 2.8 Jhat for all rings; the minimum is 2.79 with two spins (2.87 with one).
4. 6.2(5): the largest one-spin loop defect is 2.5e-3 in `tables6.txt`, 2e-3 in the text. 6.2(2): the 90 % quantile of z is 1.3e-2, "<1e-2" in the text.
5. 6.6: "p between 1.6 and 1.9" does not fit the values printed in `limit_table.txt` (1.57 at Omega2=1.1; 1.95 at 1.2, from the fit with negative kappa*).
6. `merger()` replaces the membrane function by its tangent at kappa*. At the coldest string with Omega2=0 the neglected term is about 20 % of the gap. With the exact function I get kappa* of about 0.86 and ratio 0.726 there, inside the quoted range.
7. 6.4, cold ends: at (1.2,1.2) the hole has a kappa 2.6 % lower, not 3-8 %. The other 24 lines satisfy the statement.

## What I verified, and how

### A. S*_K (item 1): correct
- Own implementation of the Kerr-AdS5 formulas plus gas cone (`sstar_own.py`): largest relative difference to the stored S*_K 4.2e-15 over all 2565 rows. All rows are in the phase "one Omega=1 plus gas".
- Direct maximisation over hole parameters and gas charges for 36 solutions (12 per family, including the largest ratios): agreement to 1.2e-8.
- Largest ratios: A101r (0.8574,1.0200,0) 0.67927; X12s (0.2040,1.0192,1.2) 0.73290; T105b (1.3575,1.0550,0) 0.51571; TK112d (0.7768,1.12,1.0) 0.49943.

### B. First law and start value (item 2): correct
- Own integration of dPhi along the runs (`firstlaw_own.py`), increments of Phi relative to Phi against theirs: 131 ring runs, median of the run maxima 6.3e-7, worst 1.9e-4; 44 Saturn runs, median 3.3e-6, worst 8.2e-5. With a cruder interpolation (PCHIP) the worst values are 1.5e-3 and 1.1e-3.
- Start values: Phi/((TS+Omega J)/2) extrapolated to 1/Omega1^2 -> 0 must give 1 (flat Smarr relation). I find 1 within 0.5 % for rings (136 solutions) and 1.1 % for Saturns (53 solutions). An error of this size matters only at small E.

### C. Stored solutions (item 3)
Own metric evaluation and curvature code (`mymetric.py`; AdS5 is reproduced to 2e-15), 200 random points per patch. |R_ab+4g_ab| is the largest component in an orthonormal frame, to be compared with |R_ab|=4. The Komar column is the relative spread between the horizon and surfaces outside.

| solution | median by patch | max | Komar charges | kappa error |
|---|---|---|---|---|
| K110c (0.5707,1.1,1.0) | 2.6e-4 / 4.0e-4 | 5.2e-3 | J1 6e-5, J2 7e-5 | 1.3e-6 |
| A110c (0.9185,1.1,0) | 9.2e-5 / 5.6e-5 | 6.3e-3 | J1 2e-6 | 2.9e-6 |
| A101r (0.8574,1.02,0), record, one spin | 1.9e-2 / 3.9e-2 | 0.76 | J1 7.6e-5 | 4.2e-4 |
| K103k (0.2308,1.03,1.2) | 2.5e-3 / 1.1e-3 | 2.6e-2 | J1 2.3e-5, J2 1.4e-5 | 1.6e-5 |
| **X12s (0.2040,1.0192,1.2), record** | **0.10 / 0.23** | **1.5** | **J1 1.7e-3, J2 2.0e-3** | 8.3e-4 |
| X10t (0.4771,1.0152,1.0) | 2.0e-2 / 3.8e-2 | 5.9 | J1 5.3e-4, J2 4e-5 | 1.3e-5 |
| A110c (0.5108,1.1,0), cold end | 2.3e-3 / 4.0e-2 | 6.5 | J1 6.2e-3 | 1.4e-4 |
| K107f (0.1553,1.07,1.3), cold end | 5.1e-3 / 3.2e-2 | 1.3 | J1 2.7e-4, J2 3.0e-4 | 2.6e-4 |
| K110g (0.2025,1.1,1.3), cold end | 6.1e-3 / 0.11 | 1.7 | J1 9.8e-4, J2 1.1e-3 | 9.5e-6 |
| K120j (0.2421,1.2,1.4), cold end | 0.26 / **3.8** | 64 | J1 4.2e-3, J2 6.9e-3 | 3.2e-4 |
| T112 (1.1739,1.12,0), Saturn | 2.0e-2 / 6.6e-3 / 6.7e-3 / **0.85** | 4.0 | J1 ring 1e-4, hole 1.2e-3 | 3.9e-4 |
| T105b (1.3575,1.055,0), record, Saturn | 1.7e-3 / 2.5e-3 / 1.8e-2 / **1.6** | 5.0 | J1 ring 8e-5, hole 7e-4 | 2.1e-5 |
| TK112d (0.7768,1.12,1.0), Saturn | 6.1e-4 / 1.7e-3 / 1.6e-3 / 4.0e-2 | 0.61 | J1 ring 3e-5, hole 5e-4; J2 4e-4, 5e-4 | 6.6e-5 |

- The fourth patch of a Saturn is the neighbourhood of the hole.
- S from my horizon integral agrees with the stored value to 6e-8 or better in all cases.
- Conical defects and kappa deviations from my own evaluation agree with the stored values for all 13 solutions (defects to within a factor of about 4 where they are below 1e-3). Largest defects: 2.7e-3 (T112), 2.4e-3 (T105b), 1.8e-3 (X12s, X10t, K120j).
- **Is the accuracy claim honest?** For S, J and the ratio, yes: about 0.3 % (S), 0.1 % (J1) and 1 % (J2) at the two-spin record (S2), below 0.01 % in the charges at the other ring maxima I tested, and 0.5-1 % at the cold ends (up to 3 % in J2 according to `resolution.txt`). For the local residual, no (S1).

### D. Numbers in the text (item 4)
- Checked against the data: all 13 lines of the table in 6.3, all 64 entries of the table in 6.4 (one stale, S5), all 20 lines of the table in 6.5 (labels: S6), 7 of 8 lines of the table in 6.6, and the ranges of kappa, Omega1 and E of all families. They agree.
- One spin, kappa >= 2 Omega1: 176 solutions, ratio <= 0.367, margin >= 0.0075: correct. Two spins, kappa >= Omega1: 456 solutions, ratio <= 0.574: correct.
- Every row used satisfies the cut (kappa error <1e-3, z<0.1, stored defects <5e-3; see S9 for those without an entry). Phi>0 and Omega1 >= 1.0100 for all.
- The values of (Omega1-1)^2 J1 in 6.5 agree with my interpolation to 0.4 % or better. The fold ratio Saturn/ring (0.809-0.815) and the numbers of 6.2(9) match their output files.

### E. Fits (item 5)
- The leave-one-line-out errors in `foldline.txt` and `folddbl.txt` are quoted correctly and are a meaningful test inside the fitted region (limits: M3, S10).
- The fold fits use only rings and Saturns inside the data cut; for the limit strings see S4.
- Density of lines: sufficient for one spin up to E of about 150, and for two spins with Omega2 <= 1; not sufficient to fix the maximum over Omega2 between 1.0 and 1.5 to better than 5-10 % (M3).

### F. Limit Omega1 -> 1 (item 6)
- Formula (6.3) is right: S*_K/(pi(D^2-J2^2)/D)-1 = -3.9e-3, -3.9e-5, -3.9e-7 at D=1e2, 1e4, 1e6. The membrane formulas and 2r/(1+r^2) follow from my own limit a -> 1 of Kerr-AdS5 to 1e-6. The condition on J1 holds with a factor of at least 1.998.
- Finite rings approach the limit strings: extrapolated to Omega1=1 the ratio agrees within 2e-3 at Omega2=0 (kappa 1.0-2.0), 1 (0.7, 0.9) and 1.2 (0.4, 0.6). Near the merger it has not converged (Omega2=1.2, kappa=0.23: +16 %).
- Near the merger finite rings lie above the limit string at equal kappa (X12s 0.733 against about 0.709). So the largest string value is not an upper bound for finite Omega1.
- Extrapolated line maxima for Omega2=0, 1, 1.2 with powers of Omega1-1 from 0.5 to 1: 0.701-0.737, 0.720-0.773, 0.754-0.835.
- **Is the supremum safe enough for S<S*_K?** Yes. No extrapolation I tried exceeds 0.835, and on the membrane side the ratio is exactly 2r/(1+r^2)<1. No string was computed between Omega2=1.1 and 1.2; membranes with kappa >= 0 allow at most 0.87 at Omega2=1.15.

### G. Equilibrium of the Saturns (item 7): imposed
- From `saturngeom.py` and `saturnsolve.py`: one Killing field with a single (kappa,Omega1,Omega2) is null on both horizons, and the reference metric has exactly this kappa on both.
- Numerically, kappa on ring and hole agrees with the input to 3.9e-4 (T112), 2.1e-5 (T105b) and 6.6e-5 (TK112d) at worst.
- The start value of the energy is the exact flat equilibrium Saturn with a fitted 1/Omega^2 correction, consistent with B.

## Not checked
- The proofs in Secs. 2-5, the strut runs at the end of 6.6, Saturns with unequal temperatures, the thin-ring table in 4.3.
- xi itself (the reference metric is not stored), and any run from its start; my only own solves are those in S2.
- E at infinity: I compared the text with `check_energy.txt` but did not repeat the extrapolation.
- All but about 15 of the 2565 solutions were tested only through their stored S, J1, J2 and accuracy data.
