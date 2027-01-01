> **Note added for the submission.** Report of a referee of the run: a subagent of the run (Claude Opus 5.6) that started with a fresh context. It is the same model as the solver, not an independent reviewer. The report concerns the text and data at the time it was written; later changes are in the later reports, `log.md` and `solution/solution.md`. It refers to files of the run that are not all part of these materials (for example the brief it was given). Kept as written, except for the edits listed in `EDITS.md` (the container path of the run replaced by `<run>`; bracketed markers).

# Short second check of the last data and of the changed texts (fresh context)

Start: 2027-01-01 01:04:35 UTC. End: see last line. Reviewed: `<run>/reviews/delta_frozen` (01:04 UTC). "S 43" = line 43 of solution.md, "A 316" = line 316 of appendix.md. All fits below were made with my own program (`delta_work/myfit.py`, written from section 3 of solution.md and section 4c of appendix.md; gls.py was not imported, except in `run17.py`, which only confirms my numbers). Numbers in brackets are errors of the last digits.

## 1. Verdict

**Pass with corrections.** The runs with L = 128 are sound, the new numbers at d = 4 are right, and the claim ("partial result" for d = 4 and 5, "the data do not decide") stays right. One statement about the rule is false and must be corrected before the text is final (finding 1). Findings 2 to 5 should go in with the same edit. No new run is needed.

## 2. What must be changed, in order of importance

### 1. MUST FIX: "the only variation that goes beyond 2 errors" is false. The selection of modes that was fixed in advance goes beyond it as well

Where: S 43 ("One variation outside these tables goes beyond it"), S 311 ("two variations"), S 312, S 452 ("the only variation with a k^2 term that goes beyond 2"), S 134 ("section 5 gives the results of the alternatives"). README, "Limitations", says nothing about it.

What is wrong: `tables/modesel.txt` (= A 318 to 325) contains four more values of form (b2) with a k^2 term that lie 2.0 errors or more above 1/4. No text gives their distance from 1/4.

| modes, k <= 0.8 | weight n0 | (b2), authors | errors above 1/4 | (b2) + two higher cubic terms, authors | errors above 1/4 | mine |
|---|---|---|---|---|---|---|
| all 432 | 150 (standard) | 0.2660(67) | **+2.4** | 0.2687(61) | **+3.1** | 0.2659(67), 0.2688(60) |
| all 432 | 1000 | 0.2643(67) | **+2.1** | 0.2624(61) | **+2.0** | 0.2643(68), 0.2627(62) |
| 168 (main) | 150 | 0.2588(68) | +1.3 | 0.2584(64) | +1.3 | 0.2587(69), 0.2588(65) |

- The first row is the rule that S 132 describes as written down before any data at the large sizes were looked at ("every mode in the window that was measured at two sizes is used"). By the rule of point 1 that analysis does not give "consistent". The main text leaves this row out. It shows only 0.2643 +- 0.0067 and does not say that this is 2.1 errors above 1/4.
- The appendix has one more case: 0.2790(110) in A 1387 (measured slow amplitude, slow exponent 0.2, last column), 2.6 errors above 1/4.

Is the limit to 168 modes justified? Only in part:
- *Against 432 modes with n0 = 150: yes.* In my synthetic data (final design, alpha = 1/4, b = 0) chi^2/ndf is 1.3 to 1.5 (12 sets), and the scatter of alpha in units of the quoted error is 0.98 against 0.67 for the other variants (28 sets). So the quoted errors are too small there, and "+3.1" overstates the distance.
- *Against 432 modes with n0 = 1000: no.* A 316 says itself that chi^2 and errors are right in this variant. I find the same: scatter 0.68, as for 168 modes. The largest of my 28 synthetic values is +1.6 errors, the real one is +2.1. So the synthetic test does not choose between 0.2588 and 0.2643.
- *A better argument exists and is missing in the text.* In smaller windows all modes and the limited selection agree: k <= 0.5: 0.2589(79) (139 modes) and 0.2581(86) (40); k <= 0.6: 0.2570(77) (241) and 0.2568(78) (72), all with n0 = 1000, about +1 error. At k <= 0.8 with 432 modes chi^2 is 2052/1836 (p = 3e-4), 1.12 per degree of freedom against 1.00 to 1.06 in the authors' synthetic data. So the excess comes from modes with |n|^2 > 66 and k between 0.6 and 0.8, where the form describes the data less well.

To be fair: when the limit was decided (23:27), the three values seen were all below 2 errors, and the reason (chi^2) was a good one. The excess appeared when m = 1 at L = 128 was complete. But then it has to be said.

Suggested for S 43: "Two variations outside these tables go beyond it. (i) The limit on the modes at d = 4 (section 3) was set after the data had been seen. With all 432 modes in the window, the selection fixed in advance, form (b2) gives 0.2660 +- 0.0067, 2.4 errors above 1/4 (3.1 with two higher cubic terms); the quoted errors are too small there. With correlations tied more strongly to class averages, which passes the test with synthetic data, it gives 0.2643 +- 0.0067 and 0.2624 +- 0.0061, 2.1 and 2.0 errors above. In the windows k <= 0.5 and 0.6 all modes give the same as the limited selection, about 1 error above. (ii) If the amplitude ..." (continue as now).

Suggested for S 311: "three variations". S 312: give both rows with their distances from 1/4. S 452: "2.5 errors above 1/4; the fits with all 432 modes also go beyond 2 (section 5)". README, Limitations: one sentence with the same content. The limit 0.270 should be called the limit for the modes used; with all modes it is 0.272 to 0.279.

### 2. The sign of a slow term at d = 4 is described slightly too weakly

Where: S 46, 53, 233, 249, 279, 447; A 508 ("by 1.5 to 2 standard errors"). "Not established" and "weak" stay right. What is missing is that the strength depends on the modes, in the same direction as finding 1. One common amplitude b without prior, k <= 0.8:

| modes | n0 | b (errors from zero) | with higher cubic terms |
|---|---|---|---|
| 168 | 150 | 0.166(84), 2.0 | 0.171(81), 2.1 |
| 432 | 1000 | 0.228(84), 2.7 | 0.206(78), 2.6 |
| 432 | 150 (errors too small) | 0.242(83), 2.9 | 0.267(77), 3.5 |

For k <= 0.6 with all modes b is +0.14(10) to +0.16(9), 1.5 to 1.7 errors. T for 432 modes (n0 = 1000): with w free -4.1 (prior 0.1) and -0.9 (no prior), whole range -7.9 to -0.3. So "at most 23 in all variants" (S 46) holds only for the 168 modes; with 432 modes the largest ratio is about 50 (w = 1.7, which fits badly).

Suggested for S 53 and S 233, after "b = 0.168 +- 0.078": "(2.6 to 2.7 standard errors with all 432 modes and correlations tied to class averages)". S 46: "at most 23 in all variants with the modes used here".

### 3. "Too high by 2.2 combined errors without a slow term" (d = 4) depends on the modes and on the window

Where: S 15, 48, 251, 445; README line 16; status.json, headline ("b=0 puts the published values 2.2 ... too high").

The number 2.2 belongs to form (a) with free k^(2 - 2 alpha) amplitude, k <= 0.8, 168 modes. The authors' own table A 499 to 506 gives 0.2494(33) for k <= 0.5 and 0.2540(57) for k <= 0.4, that is 1.3 and 0.0 combined errors. With 432 modes I get 0.2509(22) (n0 = 150) and 0.2503(22) (n0 = 1000), that is 1.2 and 1.4. Form (a) itself gives 3.7 and 3.9 in place of 4.2. So at d = 4 "too high without a slow term" rests mainly on the narrow prior of the k^(2 - 2 alpha) term.

Suggested for S 48: "With b = 0 the published value is too high by 4.2 combined errors at d = 4 in form (a), but only by 1.2 to 2.2 if the amplitude of the k^(2 - 2 alpha) term is free (2.2 in the main fit; less in smaller windows or with all modes)". Same change in S 15, S 251, S 445, README and status.json.

### 4. The main text does not say that the main fits at d = 4 have a poor chi^2

Where: S 134 ("For them the synthetic test gives the right chi^2 and errors") and section 5. A reader takes S 134 for a statement about the real fit. The real values are 1205/1044 for (a) and 1191/1044 for (b2), p = 4e-4 and 1e-3, 1.15 per degree of freedom against 1.05 in synthetic data. They stand only in the appendix.

Suggested for section 5: "chi^2 is 1191 for 1044 degrees of freedom (p = 0.001), more than the 1.05 per degree of freedom of the synthetic data. With two higher cubic terms it is 1082, as expected, and alpha is the same, 0.2584 +- 0.0064."

### 5. Sentences about the width that the new data made out of date

- S 160: "For m = 0 they lie well below 1/d." The table above it now has 0.2232(35) for 64 -> 128 and 0.2463(97) for 96 -> 128; the last one is 0.4 errors below 1/4. Suggested: "For m = 0 they lie well below 1/d up to L = 96 and rise with L = 128 (0.2232(35) for 64 -> 128; 0.2463(97) for 96 -> 128 cannot be distinguished from 1/4)."
- S 40 quotes only two pairs for the width of m = 1, both above 1/4, and not the new ones, both below. Add: "and 0.2474(56) between 64 and 128".

### 6. Small points

- A 294: the two tables with synthetic data are not "of the same design" as the final data. They were made when m = 1 ended at L = 96 (ndf 1404 and 876, not 1836 and 1044). The run for the final design exists (`data/an/covtest_L128_est.txt`: (b2) within 1 / 2 errors in 77 / 100 %, chi^2/ndf 1.05) but is quoted only in log.md. Quote it.
- The calibration of 00:48 (`slowcal.py`) is right but stands only in log.md. Add to S 233 or A 508: "In synthetic data without a slow term b lies 2 or more errors above zero in 2 to 5 % of the sets."
- S 433: "chi^2 = 416" for 336 values stands without comment (p = 0.002 if errors and correlations were known exactly). In my synthetic data the same quantity is 364 +- 27, and 4 % of the sets reach 415, so it is no alarm. Say so.
- S 433: "forecast saved before the runs started" is true for the effective exponents, not for the z values printed there. These were calculated afterwards (`predtest.py`) from the same fits. Add: "(saved: effective exponents 0.2428(9) and 0.2347(8) in form (a); measured 0.2434(16) and 0.2360(11))".
- S 55, "by 4 to 6 standard errors": with the new value at d = 4 it is 3.6 errors (3.4 combined). Write "3.5 to 6".
- S 318 has 0.2646 +- 0.0006, both tables have 0.2646(5).

## 3. Answers to the nine questions

1. **New runs: sound.** 16 runs per model, 16 different seeds, 5469 and 2786 records, 1617 and 824 L^z, 155 blocks each (10 and 5 L^z). Start-up 4.93 L^z. Correlation time of the slowest mode 0.8 to 1.0 L^z. First and last sixth of the runs agree with the mean (16 quantities, largest deviation 2.2 errors), no trend. Errors from blocks and from the 16 runs agree; chi^2 between runs has p = 0.07 to 0.97. Correlation of neighbouring blocks at most +0.15 for |n| = 1 and +0.19 for w^2 at m = 1, so these errors are up to about 15 % too small; blocks twice as long give the same alpha. The npz files agree with the raw series within 0.006 % for |n|^2 <= 66 (the aliasing correction does no harm). The lattice split used is the one tested in log.md. For 168 modes the correlations are known well enough: (b2) is 0.2587, 0.2585, 0.2574 and 0.2587 with n0 = 150, n0 = 1000, class averages only, and no correlations.
2. **Modes at d = 4:** see finding 1. The claim does not depend on the choice, but the verdict of the rule does.
3. **Forecasts: right.** The files are from 19:04:47 and 19:04:50, the first run started at 22:00:52. A 418 to 428 quotes them correctly. predtest.py shares no data between fit and test and adds the two covariances correctly. Own calculation: (a) z = +0.6 / +0.9, chi^2 = 415/336; (b2) +0.2 / +0.8, 411; k^1.07 alone -7.6 / -1.6, 644; k^2 alone +2.5 / -1.3, 436. The reading is right.
4. **alpha(4): reproduced.** (a) 0.2459(17), chi^2 1206/1044; (b2) 0.2587(69), 1193/1044. All other rows of the table of section 5 that I repeated (17) agree within 0.0003.
5. **Sign of a slow term:** b and T reproduced (section 4); strength see finding 2; calibration right.
6. **Sentences:** the Statement, sections 5 and 7, README and status.json agree with the tables, except for findings 1, 3 and 5 and the small points.
7. **Corrections after the full review:** B1 to B5 and A1 to A3 are included and right. The tables of slowshare.py, powprof.py, widthexp.py, the column k^1.07 and the column of -2 ln L were repeated with own code and agree.
8. **Models with evaporation: the reading is right.** Table of section 10c reproduced from the block means. With p- = 1/8 both models are smooth, 1/16 is close to the transition at d = 4. The argument about the sign holds: a simple crossover from the transition makes P(ev)/P(pure) fall steadily (seen for p- = 1/16: -0.39, -0.74, -0.99 at d = 3, m = 1) and makes alpha too small, while the observed ratio rises again and alpha is too large.
9. **Claim: still right.** "Consistent" fails at d = 4 (i) for a prior centre of -0.2 (+2.5, said), (ii) with all 432 modes (+2.0 to +3.1, not said), (iii) for the slow exponent 0.2 in the last column of the skewness table (+2.6, not said), and (iv) for single powers (said). With the tied exponent it is at the limit (+2.0, said). At d = 5 it fails only for single powers (said).

## 4. What I computed (mine / authors)

| quantity | mine | authors |
|---|---|---|
| (b2), k <= 0.6; k <= 1.0 | 0.2571(77); 0.2563(59) | 0.2572(77); 0.2563(59) |
| (b2), smallest out; one smaller added; largest out | 0.2567(72); 0.2592(66); 0.2486(93) | 0.2567(72); 0.2593(66); 0.2486(92) |
| (b2), no prior on b; on k^w; on both | 0.2607(74); 0.2609(116); 0.2824(198) | 0.2608(73); 0.2611(116); 0.2825(196) |
| (b2), m = 1; m = 0 | 0.2654(108); 0.2567(88) | 0.2654(108); 0.2568(88) |
| (b2), prior centre -0.2 | 0.2673(69) | 0.2675(69) |
| -2 ln L for b = 0.05, 0.1, 0.2, 0.3 at d = 4 | -2.1, -3.5, -4.1, -1.7 | -2.2, -3.6, -4.2, -1.8 |
| T for w = 1.1 to 1.7, prior 0.1; no prior | -1.6 to -6.0; -0.7 to -1.8 | -1.6 to -6.3; -0.7 to -1.7 |
| T with w free, prior 0.1; no prior | -3.0; -1.2 | -2.9; -1.1 |
| k^1.07 alone at d = 5, k <= 0.8, 0.65, 0.5 | 0.2252(26), 0.2146(40), 0.2124(81) | 0.2252(26), 0.2146(40), 0.2123(80) |
| part of a slow term removed by (b2), d = 4, 5, 6 | 86, 41, 3 % | 87, 41, 3 % |
| free power at d = 6, q = 0.5; 2.5 | 0.3054(339); 0.1793(84) | 0.3060(339); 0.1795(84) |
| single modes above 1/4, m = 1; m = 0 | 295 and 11 of 873 | the same |
| (b2) with only the first / second half of the L = 128 runs | 0.2575(77) / 0.2540(75) | - |
| (b2) with 5 / 10 L^z more dropped; blocks twice as long | 0.2586 / 0.2587; 0.2592(68) | - |

## 5. Not checked

- The skewness analysis (rhojoint.py, stepR.py), so also b = 0.048(87) and 0.112(55); I only compared text and table.
- Fits at d = 2 and 3, and the synthetic data of section 12. slowcal.py was read, not run; my own synthetic data test the same quantity in another design.
- The full table of section 6 (d = 5; only (a), (b2), the single powers and the slow-term columns) and of section 7 (d = 6; the same).
- Literature, including the abstract of J. M. Kim 2020, and the figures. The lattice split only from log.md.
- The runs at L = 192 (d = 4) and L = 48 (d = 6).
- My calibration with 432 modes has only 28 data sets, one kind of truth (b = 0) and a fixed width of d_n.

Deviations from the rules: for some seconds three or four of my processes ran at the same time (short checks next to two background fits), and a few commands of one or two seconds (statistics of my own output) ran without `nice` and without OMP_NUM_THREADS=1. Everything I wrote is in `<run>/reviews/delta_work/`; nothing else was changed.

End: Fri Jan  1 01:21:59 UTC 2027.
