# Review F: passages changed after review E (exponents in d = 3, 4, 5; final states in d = 3; stop test)

Text checked: scratch/review_f/solution_snap.md (identical to solution/solution.md at 05:37 UTC), README.md and status.json of 05:24-05:25 UTC. Own code and own runs: scratch/review_f/own_f/. Primed units of Sec. 13 (noise 1 per site); x = |h - h_c|; "drop field" = field of the largest static drop of a sample.

**Verdict.** No FATAL and no MAJOR finding, 13 MINOR ones. Every number in the changed passages agrees with the .out files, and my own code gets the same values from the stored data. The exponents and the conclusion "not those of L1 and L2" stand. What is missing are statements about data that fit less smoothly than the text says: the decays give a larger 1/delta than the final states, which is an effect of the window used (1), the excess of F_s/v in the last stage goes on growing (2), the innermost points of the r_c argument are left out where they differ (4).

**Answers to the brief.**
(a) Yes, both; see "Checked and found right".
(b) 1/delta(d = 3) = 0.015(15): large enough, but it rests on the assumption of a regular part, and the h_c used is not the one of the section (5). "r_c close to -2.75": right, argument incomplete (4). Table for d = 4, 5: all errors large enough (1, 10, 11). "Confirmed at fixed field within 8 %": the numbers are right; the comparison shows that F_s is the same function of <g> and v, not by itself that it is linear in v (3).
(c) Review E is worked in correctly except for three leftovers (3c, 8, 9). Two places became worse: a bold sentence of Sec. 8 (7) and the caption of Fig. 6 (6). No contradiction between Summary, Sec. 8, 9(vii), 12, 13, 15, README and status.json in the numbers; one in the wording (8).
(d) See 1, 2, 3, 7, 12.

## Findings

### 1. MINOR (worth doing): the decays give a larger 1/delta than the final states, in every set; the text does not say so. It is an effect of the window
Place: Sec. 13, tables "final states" and "collapse", Fig. 6; 1/delta = 0.10(2), 0.17(2) in the last table, Sec. 8, README, status.json.
Values of the text: 0.131, 0.114, 0.099 | 0.172 from the final states, 0.171, 0.145, 0.125 | 0.197 from the decays at the same r (d = 4 | d = 5, r = -2.04). The difference is 0.025-0.04, 1.3-2 times the quoted error; g_c free does not remove it. With 1/delta of the final states the deviation is 2.1-2.4 % and 3.2 % instead of 0.3-1.3 %. The text only says that the decays "do not determine 1/delta well".
Cause (own collapse code): the upper part of the window, 1 < y < 2. There the curve with the largest distance is at l = 12-25 in d = 4 and only l = 5-14 in d = 5. Results for two windows (1/delta, phi, deviation):

| | r | final states | -0.8 < y < 2 (text) | -0.8 < y < 1 | the same with 1/delta of the final states |
|---|---|---|---|---|---|
| d = 4 | -2.65 | 0.131 | 0.170, 0.935, 0.9 % | 0.185, 0.936, 0.6 % | 0.933, 1.4 % |
| | -2.70 | 0.114 | 0.145, 0.972, 0.3 % | 0.144, 0.972, 0.2 % | 0.970, 0.8 % |
| | -2.75 | 0.099 | 0.124, 1.020, 1.3 % | **0.105**, 1.019, 1.1 % | 1.018, 1.1 % |
| d = 5 | -2.00 | 0.187 (own run) | 0.215, 0.901, 0.7 % | 0.217, 0.901, 0.2 % | 0.898, 1.0 % |
| | -2.04 | 0.172 | 0.197, 0.903, 1.3 % | **0.173**, 0.900, 0.7 % | 0.900, 0.7 % |
| | -2.08 | 0.147 (own run) | 0.183, 0.923, 2.3 % | 0.141, 0.914, 1.1 % | – |

At the r closest to r_c the 1/delta of the decays thus falls with the upper end of the window, 0.124, 0.105, 0.092 in d = 4 and 0.197, 0.173, 0.156 in d = 5 for y < 2, 1, 0.5 (the lower end matters less: 0 < y < 2 gives 0.129 and 0.201, -0.95 < y < 0.5 gives 0.091 and 0.155; these are all the windows I tried). It scatters by +-0.02 around the value of the final states; phi does not change. So there is no contradiction, 0.10(2) and 0.17(2) can stay, and theta = 1/(delta phi) for y < 1, 0.103 and 0.192, is the one measured at the critical field. What remains, 0.144 against 0.114 at r = -2.70, belongs to r > r_c, where the final states are no power law either. For 1/delta = 1/3, phi free, the deviation in this window is 1.7-3.1 %, so the final states are still needed to exclude it.
Smallest fix: one sentence: "The 1/delta of the decays depends on the window: 0.125, 0.105, 0.092 at r = -2.75 and 0.197, 0.173, 0.156 at r = -2.04 if y < 2, 1, 0.5. This is around the values of the final states; phi does not depend on it". Better still: use y < 1 in the table and in Fig. 6c, d.

### 2. MINOR: in the last stage the excess of F_s/v at fixed field does not stop at 10-30 % or 20-40 %
Place: Sec. 9(vii), Test 3(b) ("higher, by 20-40 %"; "the ratio rises to 1.1-1.3"); Sec. 15 and status.json ("10-30 % larger").
`matchstop` was evaluated only down to <g> = -0.599. The same files give, for the stop at c = 1e-3, the ratio 1.41(28), 1.54(24), 2.2(6) at <g> = -0.601, -0.603, -0.605 (v = 1.0e-3, 7e-4, 4e-4), and for c = 3e-4 1.44(32), 1.60(24), 2.2(6). `match` has two more rows in friction_rate.out that the text does not mention, v = 5.6e-4 and 3.2e-4: 1.44(26) against 0.80(12) and 1.25(23) against 0.60(13), ratio 1.8 and 2.1. (Errors are large, and below v = 5e-4 the error of the static branch adds to them; down to 7e-4 the trend is clear in both runs.)
Smallest fix: "rises from 1.1 to about 1.5 at v = 7e-4 and is still growing" in Test 3(b), Sec. 15 and status.json.

### 3. MINOR: what the stop test confirms
Place: "This is the direct confirmation of (9.5) at fixed field"; Sec. 15 "At fixed h it is confirmed"; "the two agree within 6 % down to v = 5.6e-3".
(a) (9.5) is the linear law F_s = Lambda v. The ratio compares F_s/v at the same <g> *and the same v*, so it is 1 for any law F_s = f(<g>, v), also for the square-root law. It shows that the law is the same for a falling and a resting field; the linearity comes from part (a). The stored data allow the stronger statement: F_s/v after the stop, divided by the constant-rate value at a speed about 4 times smaller, is 0.98, 0.96, 0.86, 0.82, 0.89, 0.89, 0.89, 0.83 at <g> = -0.05, -0.1, -0.2, -0.3, -0.4, -0.5, -0.54, -0.57. A square-root law would give about 4.
(b) The deviation is small, but not statistical: 0.94, 0.92, 0.93, 0.95, each +-0.01, at <g> = -0.2 to -0.5.
(c) friction_rate.out has a row v = 1.8e-2, <g> = -0.51: 0.558(11) against 0.629(31), 11 % apart. So "within 6 %" holds for v = 1e-2 and 5.6e-3 only (leftover of review E, finding 10).
Smallest fix: "So F_s depends on <g> and v in the same way as for a falling field, and the linear law found in (a) holds at fixed field too: F_s/v agrees within 18 % with the constant-rate value at a speed four times smaller"; "agree within 11 %".

### 4. MINOR: r_c from the final states: right, but incomplete
Place: Sec. 13, "For r = -2.75 in d = 4 its local exponent is 0.10 at all x from 0.01 to 0.13 ... So r_c is close to -2.75, which agrees with the value above and does not use beta/nu".
* For r = -2.65 and -2.70 the evidence includes the innermost interval, x = 0.005-0.01 (0.172, 0.129). For r = -2.75 and for d = 5 this interval is left out without notice. It gives 0.083(4) and 0.151(5), i.e. there the exponent *falls* towards the singularity. This helps the argument: growth at -2.70 and fall at -2.75 put r_c between them, and in d = 5 slightly above -2.04.
* No run has r < -2.75, so the text gives no lower bound. Own runs (own program, own noise, L = 24, 3 samples each): at r = -2.75 0.092(13), 0.098(4), 0.102(2), 0.099(1) for x = 0.01 to 0.13, fit 1/delta = 0.099-0.103, which confirms the table; at r = -2.80 0.067(20), 0.075(13), 0.087(3), 0.091(2), 0.092(1) for x = 0.005 to 0.13, fit 0.087-0.091. So at -2.80 the exponent falls, and the claim holds.
* beta/nu is not used, but the published beta delta/nu is, through the shift of h_c. Harmless: without the shift r = -2.75 gives 0.095, 0.103, 0.103, 0.102, 0.097.
Smallest fix: quote the innermost value for all four sets; "uses published exponents only through the small shift of h_c".

### 5. MINOR: 1/delta = 0.015(15) in d = 3
Place: Sec. 12, "Height".
* h_c = -0.0153 is not the value of this section, -0.0158(3) at r = -0.65. final_states.py leaves out fields below -0.0075 on the upper side; for h_c = -0.0158 and -0.0163 this removes the first point, so there only three points are fitted, not "all four", and the innermost exponent is missing. With h_c = -0.0158 and the fourth point (h = -0.0076, no L = 128 sample has jumped there) I get x = 0.0082, 0.0142, 0.0242, 0.0392, D = 1.461, 1.480, 1.505, 1.538, local exponents 0.025, 0.031, 0.045, and 1/delta = 0.020, 0.014, 0.007 for c = 0.5, 0.75, 1. Use these.
* Without a regular part one power gives 0.033 with an rms of 0.004, which is outside 0.015(15). Say that the data require c: with c free the fit gives c = 0.8, 1/delta = 0.012, rms 0.0002. In d = 4 and 5 no regular part is used and the reader will ask why; there the fit gives c = -0.03 (r = -2.75) and -0.12, i.e. none is needed (c = 0.5 would give 0.083 and 0.151, with a 7 and 4 times larger rms).
* Size of the error: r = -0.64 and -0.68 (stored relaxations, static branch interpolated in r) give 0.024-0.008 and 0.019-0.002 for c = 0.5-1. So 0.015(15) is large enough, also for the error of r_c.

### 6. MINOR: caption of Fig. 6
"(c), (d) ... with the exponents of the second table": since the table of the final states was added, it is the third. The figure now shows two values of 1/delta for the same system, 0.099 and 0.172 in (a), 0.12 and 0.20 in (c), (d), without a word; finding 1 removes this.

### 7. MINOR: bold answer of Sec. 8 has lost its subject
"... what has been seen is the end of L1 in d = 4. They hold at a distance |sigma| >> sigma_G from it." "They" and "it" no longer refer to anything in the sentence before. Fix: "Both laws hold at a distance |sigma| >> sigma_G from the singularity."

### 8. MINOR: status.json still has the old wording
"about half of the motion follows a falling field without delay"; the text now says "within about one l_0" (review E, finding 6).

### 9. MINOR: the decays separate below y = -0.8
Sec. 13 "the decays fall on one curve"; the window is given only in brackets. At y = -1 the curves are 5 % apart in ln l in d = 4 and d = 5, which is visible in Fig. 6c, d, and the static end values are y = -1.14, -1.17, -1.20 and -1.49, -1.53, -1.57 (review E, finding 10). With 1/delta of the final states they coincide (-1.07 three times; -1.41, -1.40, -1.40), so the change of finding 1 cures this too. Otherwise: "above y = -0.8".

### 10. MINOR: h_c in d = 4 is used in two ways
The text concludes that h_c lies between the drop field (-0.7388) and the extrapolated field (-0.7369), but final states and decays are evaluated with the latter. With -0.7379 the deviation at r = -2.75 falls from 1.3 to 0.6 %, phi = 0.986 and 1/delta = 0.118 instead of 1.020 and 0.125 (own fit; the .out has the same line); in the window of finding 1 0.4 %, 0.983, 0.102. This is the quoted 0.98(5), so nothing changes; but say why 0.98 is quoted and not the 1.02 of the row closest to r_c.
(The conclusion itself is right. With the program of the text, 12 samples with L = 16 and 6 with L = 24 at h = -0.7369 have the same <g> as L = 32: 0.641(26), 0.651(12), 0.658(11) at l = 150. So the fall of theta_loc there is not an effect of the size.)

### 11. MINOR: "with the changes due to r ... in the errors": in d = 5 the change of theta and 1/delta with r was not measured
Static branches and relaxations at the critical field exist only for r = -2.04. The rows r = -2.00 and -2.08 of the collapse are one sample each, L = 24 at -2.04 three samples (not said). Own runs (L = 12, 2 samples each): 1/delta = 0.187 and 0.147, g_c = -0.32 and -0.45, theta_loc = 0.23-0.24 and 0.19-0.21 (l = 12-26) at r = -2.00 and -2.08. So +-0.03 in r_c means +-0.015 in both, and the quoted errors are large enough. But "g_c = -0.33 for all r" is off at -2.08: with -0.45 this row becomes 1/delta = 0.162, phi = 0.931, theta = 0.174.
In d = 4 the text no longer says that at r = -2.70 theta_loc is not constant: 0.128, 0.131, 0.140, 0.162, 0.22 at l = 12, 26, 57, 124, 250. This is a part of the error 0.02 of theta; one sentence.

### 12. MINOR: Summary
"the same scaling form holds with theta = ...": in d = 4, 5 this is one decade of |delta sigma| (0.1 to 0.01). README and Sec. 15 say "effective exponents", the Summary does not. Fix: add "(effective exponents over one decade of |sigma - sigma_c|)".

### 13. MINOR: "tested for sigma <= sigma_c" (Sec. 8, README)
The final states are now tested on both sides in d = 3, 4 and 5 (Sec. 15 says so). Add "; the final states on both sides".

## Checked and found right
* *Table of the final states.* Own fit: g_c = -0.728, -0.772, -0.816, -0.325; 1/delta = 0.131, 0.114, 0.099, 0.172; rms 0.005, 0.0025, 0.0008, 0.001. Other windows (0.01-0.04, 0.005-0.05, 0.02-0.13) change 1/delta by up to 0.015 at r = -2.65, 0.005 at -2.70, 0.003 at -2.75, 0.004 in d = 5.
* *Two-sided difference.* All local exponents reproduced within 0.001; aligning each sample at its own drop changes them by 0.003 at most; h_c +-0.001 by up to 0.01 in the innermost interval, 0.005 elsewhere. d = 3: all D, exponents, the 5 and 66 %, the bound c < 1.1, and L = 64 against 128 (0.002) reproduced; the relaxations used below h_c had come to rest.
* *h_c and r_c.* From the scan: shifts 0.0011, 0.0014, 0.0019 and 0.0011 (d = 5); J(32)/J(16) gives r_c = -2.746, and -2.772 to -2.696 for beta/nu = 0.05-0.5; d = 5: -2.034.
* *At the critical field.* Own code: 0.127, 0.118, 0.115, 0.115, 0.119 and 0.227, 0.213, 0.211, 0.211, 0.213, jackknife errors up to 0.007; extrapolated field 0.114 to 0.085 and 0.209 to 0.148; L = 32, d = 5: 0.203-0.210. a = 8: 0.13, 0.10, 0.08 (error at l = 50: 0.04, 0.01, 0.01).
* *Collapse.* Own code gives 1/delta, phi, theta and the deviations of all seven fits within 0.001 and 0.1 %; 87-94 % and 31-41 % for the two sets of mean-field exponents; 3.1-6.4 % for 1/3 with phi free; +-0.034 in phi per 0.001 in h_c. theta phi column right.
* *Straight part*: heights 2.34, 2.04, 1.85, 1.63, 1.34, 1.17, ratios 7.6-8.2 and 4.7-5.6. Times at equal field: with the distance corrected, L = 64 against 32 and L = 16, 24, 32 in d = 5 agree within 3 %.
* *Units*: a = 17.2 and 579; distances 3.4e-5 to 3.4e-4 and 1.2e-9 to 1.2e-8 sigma_G; r_c(a = 8) = -1.22.
* *Published exponents* (local copy of cond-mat/9807336): beta/nu, sigma nu z, sigma beta delta, beta delta give 1/delta = 0.098, 0.16, phi = 1.04, 0.81, beta delta/nu = 1.94, 2.31, as used.
* *Test 3(b).* Own code: every value of `match` and `matchstop` within 0.01; an interval of +-0.003 instead of +-0.006 changes less than 2 % for v >= 1e-3; the samples of the stop files are the same as those of the rate files (static branches equal to 1e-6). Ratios 1.50, 1.50, 1.43 at r = -0.4; factors 1.8 and 2.0 from the shares 0.44 and 0.51; 1.5 and 2.0 measured. L = 64: agreement within the errors, as stated.
* *Consistency.* theta, 1/delta, phi are the same in Summary, Sec. 8, 12, 13, 15, README and status.json; no old value (0.94(5), 0.13(2), 0.89(5), 0.19(4), 0.21(4), 0.15(3)) is left.
* *Review E*: findings 1-5, 7, 8 and the other points of 10 are worked in correctly.

## Own runs, and what was not checked
Own static solver: my first version had a sign error in the formula for the largest root (case of three real roots). All runs made with it were discarded; the corrected one agrees with numpy.roots to 1e-14 and gives 1/delta = 0.099 at r = -2.75 with other noise and L = 24, as in the text. The own runs are small (2-3 samples per r, L = 24 in d = 4, L = 12 in d = 5) and are meant as a check of the trend with r, not as new values.
Not checked: the dynamics program itself (checked in review E; I used it for the size test in 10 and for theta in 11); the stored L = 32 (d = 4), L = 16-32 (d = 5) and all d = 3 simulations were analysed, not repeated (an own static run in d = 3, L = 64, did not finish in 3 minutes); friction_law.py data taken as stored; the collapse for a = 8 only read; everything outside the passages named in the brief.
