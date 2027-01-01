# Referee report: the simulations in d = 3 (Secs. 8, 10-12, 14, and the bullets of Sec. 15 that refer to them)

Text reviewed: `scratch/review_f/solution_frozen.md`. Code and data as found in `solution/code` and `solution/data` at 14:20-14:40 UTC.
My own files are in `scratch/review_f/own/` (file names in brackets below). `l` stands for ln t / l_0; `D` for -d<g>/d ln l.
**[V]** = verified by me with my own code or my own evaluation of the data. **[R]** = author's script re-run. **[read]** = only read.

## Verdict

* The solvers are right. My own solver (explicit, double precision, no tolerance) and my own static solver reproduce the author's curves, jumps and thresholds for the same noise. Every table of Secs. 10-12 follows from the stored data, with the exceptions named below.
* **No fatal error.** That both mean-field laws fail near the singularity in d = 3 is well supported.
* The statements about the singularity itself are sharper than the data. `h_c(r=-0.65) = -0.0165(3)` and the drift `0.019(3)` come from requiring the drift to be constant, so its constancy is an input, not a result. No run was made at that field.
* `phi = 1.14(7)` is not produced by any script; the same six fields give me 1.22(3) with h_c free.
* One statement of Sec. 14 ("density changes of about 2 %" on the path mu_1 = 0) is wrong by a factor of 2.7 and leaves out a 20 % change of the attraction.
* Sec. 8 overstates how long L1 lasts ("every decay, up to 3 l_0").

## FATAL

None found.

## MAJOR

**M1. Sec. 12 "At the singularity", Sec. 8 (paragraph after the first table; second table, row 3): h_c and the drift law.**
What is wrong:
1. *Circular.* h_c is defined as the field where D(l2) = D(l1) (`drift_hc.py`). Curves above h_c die out and curves below it grow, so such a field always exists. "At h_c it leaves the plateau with a nearly constant slope ... This is what scaling predicts" is therefore not a test. The text states the criterion but not this consequence.
2. *No run at h_c.* The simulated fields are -0.014, -0.016, -0.018, -0.020. The value 0.019(3) is an interpolation between -0.016, where **all 16 runs were ended by the stop criterion** (mean velocity below 1e-7, practically at rest) between l = 111 and 650, and -0.018, where the samples decay. The text does not say this. At -0.016 no box has stopped moving at l = 100, but 19 %, 38 % and 75 % have at l = 140, 200 and 280, so the late values are carried by a minority of the samples. [V: `t7_stop.out`, `t20_fsdrift.out`]
   In fairness: the *average* D shows no significant size dependence. At h = -0.016 and l = 50 I find 0.025(8) for L = 64 (32 own samples, 69 % at rest), 0.013(4) for L = 128 and 0.0159(9) for L = 256. So this is a statement about precision and disclosure, not evidence of a bias.
3. *The error bar is statistical only.* Two other estimates lie slightly higher. The decay times give -0.0161(2) (see M2). The static thresholds h_J(L) at r = -0.65 give -0.0158(3) with the published exponent beta delta/nu = 1.28 held fixed (chi2 = 0.2 for 2 d.o.f.), and -0.0148 to -0.0166 for exponents 1.16 to 1.4; since the published exponent is uncertain by about 0.28, this one does not contradict -0.0165. The drift criterion itself moves from -0.0153 to -0.0165 as the times increase. [V: `t13_misc.out`, `t11_phi.out`]
4. *The exponent of the drift depends on h_c.* Fitting D ~ l^-p (p = theta if (12.2) holds) to the interpolated data for 13 <= l <= 280 gives:

| assumed h_c | -0.0150 | -0.0156 | -0.0160 | -0.0163 | -0.0165 | -0.0168 |
|---|---|---|---|---|---|---|
| p | 0.50 | 0.29 | 0.14 | 0.01 | -0.07 | -0.20 |
| D at l = 280 | 0.002 | 0.005 | 0.009 | 0.014 | 0.020 | 0.032 |

   So within the author's own +-0.0003, D(280) varies by more than a factor of 2, and for h_c = -0.0163(5) the time dependence alone allows theta between 0 and about 0.3 (mean field: 2). "Simulation of (U): theta = 0.02" (first table of Sec. 8) uses in addition g_c = -0.09. [V: `t6_drift.out`]
5. *Alternatives are not discussed.* My fits to the curve at h = -0.016 (increments between times, 16 samples):

| form | l = 13-360, chi2/d.o.f. | l = 6-360 |
|---|---|---|
| c + A/l^2 (mean-field law plus constant, free amplitude) | 1115/10 | 5912/13 |
| c + A/l^0.5 | 243/10 | 1560/13 |
| c - b ln l | 12.9/10 | 230/13 |
| c + A exp[-(l/tau)^beta], tau = 39, beta = 0.57 (l = 6-360) | 0.5/8 | 4.2/11 |

   So **1/l^2 plus a constant is excluded** (also at -0.014 and -0.018), but a stretched approach to a finite plateau fits this curve at least as well as the logarithmic drift.

*Established:* L1 fails at the shifted singularity. The best evidence is static: at r = -0.65 J falls only from 1.36 to 1.29 between L = 16 and 128 (with mean-field exponents it would fall by a factor of 8), and the total drop is 1.43-1.45 for all fields from -0.055 to -0.018, i.e. 1/delta = 0.00(1). *Only suggested:* the law -b ln ln t and the value of b.
*Smallest fix:* quote h_c(r=-0.65) = -0.0163(5); say that constancy of the drift was used to find it; say that at -0.016 the boxes come to rest, from l = 110 on; give the drift as about 0.015 for 13 <= l <= 100 at the simulated field -0.016; replace "is replaced by a drift that cannot be distinguished from" by "the data are compatible with a drift ...; they exclude 1/l^2 plus a constant, but not a small power or a slow approach to a finite plateau". Better: also run h = -0.0165 at L = 256. The final (12.1), h_c = -0.017(2), is not affected.

**M2. Sec. 12 "Time scale", Sec. 8 first table: phi = 1.14(7), "phi = 1.0-1.2".**
The text says "a fit to the last six fields". I find no script or output with this number. The 1.14(8) in `window_rc.out` is a fit to the *four* L = 128 fields, with h_c = -0.0170(12). My fits to the six fields (`t11_phi.out`) [V]:

| h_c | free: -0.0161(2) | -0.0150 fixed | -0.0160 fixed | -0.0165 fixed | -0.0170 fixed |
|---|---|---|---|---|---|
| phi | 1.22(3) | 1.37(3) | 1.23(1) | 1.16(2) | 1.07(3) |
| chi2/d.o.f. | 2.7/3 | 30/4 | 2.9/4 | 11.3/4 | 64/4 |

(Relative error floor 1 %, as in `window_rc.py`.) The value h_c = -0.0165 used for the local exponents is mildly disfavoured by the decay times themselves (chi2 = 11.3 for 4). There is also a finite-size effect at L = 128: at h = -0.02 and l = 384 <g> is -0.16(14) for L = 128 (only 9 of 16 samples have crossed zero at l = 400) and -0.52(4) for L = 256 (all have). The point h = -0.024 in the fit is from L = 128.
*Smallest fix:* phi = 1.2(1), range 1.0-1.4 when h_c is varied between -0.017 and -0.015, and give the fit in a script. The conclusion (far from 1/6, compatible with 1.33(23)) stays and becomes stronger.

**M3. Sec. 14, third bullet: "On the path mu_1 = 0, for |sigma| <= 0.1 sigma_G (density changes of about 2 %)".**
2 % is the density change at *fixed attraction*, and that does not keep mu_1 = 0: it changes r by 0.36, more than half the way to the shifted singularity. With the author's derivatives (`a3_scales.out`), staying on mu_1 = 0 needs d ln n = 5.5 % *and* d ln(u_0/k_BT) = 20 % (opposite signs) for 0.1 sigma_G. [V: `t9_path.py`]
In the same way, the lines of the table at r = -0.65 are far from the MCT A3 point of this fluid: about -7 % in density and +40 % in u_0/k_BT for the singularity itself, -13 % and +61 % for the row sigma = -0.12 sigma_G, by linear extrapolation. This should be said, because it matters more for an experiment than the shift in sigma alone.
*Smallest fix:* replace the bracket by "(density changes of about 5 % together with changes of the attraction of about 20 %)" and add the position of the r = -0.65 line.

**M4. Sec. 8, first sentence: the laws hold "in the first stage of every decay, up to ln t = 3 l_0".**
This is true at mu_1 = 0 (<g> = 0.43 against 0.44 at l = 3). At r = -0.65 it is not: <g> = 0.748 against 0.444 at l = 3 (+68 %), and the slope is 41 % of that of L1. There <g> is within 20 % of 4/l^2 only up to l = 2.2. The second table of the same section says "until 2-3". [V: `t14_L1.out`]
*Smallest fix:* "up to ln t = 2 l_0 (3 l_0 at mu_1 = 0)".

**M5 (small, but a calculation must be repeated). Sec. 12 "Mechanism", Fig. 3b: 91(20) for the relaxation at L = 16.**
In 2 of the 96 samples (numbers 7 and 28) the relaxation run was cut at its time limit of 4000 after a drop of 0.012 and 0.015 instead of 1.36. Their "durations" (1027 and 1581) are meaningless. Without them the value is **65(7)**. The exponent between L = 16 and 32 is then 2.0(2) instead of 1.55(34), and the point in Fig. 3b falls below the line of slope 1.6. All runs at L = 32 and 64 are complete, so the quoted 1.57(12) and 1.62(20) stand. Between L = 32 and 64 medians instead of means give 1.7 for (U) and 2.0 for the relaxation, so z depends on the measure of duration by up to 0.4. [V: `t12_aval.py`, `t13_misc.out`]

## MINOR

1. **Early times.** The implicit step (1 % of l) makes <g> too large by about 0.02 at l = 2. At r = -0.65 the converged value is 1.131, not 1.153; the error is 0.005 at l = 3 and negligible from l = 4 on. In the runs at r = 0 it is about 0.01 at l = 3-4, a shift of l by 0.05. The "1.02 against 1.00" of Sec. 11 is this numerical error, not an effect of fluctuations. Add a remark. [V]
2. **"The mean velocity follows the linear law (9.5)".** The local exponents of v_m against (h_c-h) are 0.82, 1.11, 1.22, 1.22, 1.25, 1.33, 0.99, 0.85, and a free fit gives 1.31(5). (8.1) predicts 1.35. (9.5) with constant density of jumps would make (h_c-h)/v_m grow like ln(1/v), by a factor of 5-7 over the table; it changes by less than a factor of 2. Write "is roughly proportional to the force, not to its square root". The local exponents of v_m are printed in `window_rc.out` for L = 128 but not mentioned in the text.
3. **kappa "between 0.07 and 0.12 ... to the end of the final decay".** At h = -0.02 it rises to 0.165 in the tail of the decay (l = 560), and at -0.016 and -0.014 it falls to 0.05-0.06 when only few sites still move. The range holds until most of the motion is over. [V]
4. **Averaged curves of finite boxes.** The decay times scatter from sample to sample by 22 % (h = -0.024, L = 128) and 18 % (h = -0.018, L = 256), which flattens the averaged curve. If the samples are aligned at their own l*, v_m is 18 % and 12 % larger. Give errors for v_m: 0.0112(8), 0.0053(2), 0.0026(3). At the last field the relative width (0.33 instead of 0.5) does not fit the master curve well; say so.
5. **r = -0.65 is not r_c = -0.66(2).** On the two sides of r_c the asymptotic behaviour differs (Sec. 12, last paragraph). Say that L <= 256 cannot tell on which side r = -0.65 lies.
6. **Scaling fit for r_c.** The same noise samples are used for all r (correlation of J between neighbouring r: 0.1-0.6), but the bootstrap treats them as independent; with chi2 = 17 for 6 d.o.f. the errors are also too small by about 1.7. Joint resampling gives r_c = -0.64 (+0.03/-0.01). The final -0.66(2) covers all this. It does rest on the published beta/nu: with 0 instead of 0.025 the last crossing is at -0.682, with 0.045 at -0.659.
7. **Field step.** The step in h differs with size (0.004, 0.002, 0.001, 0.0005 for L = 16-128). Mention it.
8. **a = 1 against a = 1/2.** Agreement within errors is right with one exception: r = -0.65, size 64, 1.347(8) against 1.229(53), 2.2 sigma.
9. **Sec. 11.** "The slope keeps its mean-field value": it is 10 % lower at h = -0.01. The correlation length 2.0 xi_0 is the value of (11.1), not a measurement. Sec. 9(vi) quotes a response "4.4 ... does not depend on a (Sec. 11)", but Sec. 11 gives 4.3 for a = 1/2 only. I measure 4.44(10) for a = 1 and 4.21(11) for a = 1/2, so the statement is right and the reference is not.
10. **Sec. 14, first bullet.** The cited simulation is near an *A4* point, where mu_3 = 0 and (E) does not apply. Its window of up to 4 decades is longer than the widest window in the table for mu_1 = 0 (2.3 decades). "Does not contradict" should become "cannot be compared directly".
11. **Sec. 14, third bullet, "the shift ... is between -0.13 and -0.44 sigma_G".** This is one dropped term (random mass) at two arbitrary cutoffs, not a range for the shift. Say so.
12. **Sec. 15, "consistent with ... the drift at the singularity".** Because of M1 this is not an independent confirmation.
13. **README and outputs.** (a) The second half of `fss.out` (a = 1/2) has no command in the README; running `fss.py` on the three `jumps_a05` files reproduces it. (b) `window_rc.out` lacks the last line for L = 256 that the README command prints (exponents 0.97 and 0.85). (c) The stop criterion differs: 2e-6 for L = 128, 1e-7 for L = 256. Mention it. (d) The error of l* = 639 is 23 in the text, 28 in the output, 26 in my resampling. (e) `figures.py` in the live directory now also draws a fourth figure. At 14:40 it stopped because `mf_jumps_p0.3_dh0.npz` was missing; with the file present (15:04) it runs through. Figs. 1-3 are produced; Figs. 2 and 3 are identical to the stored ones.

## Sec. 8, claims for d = 3

| claim | verdict |
|---|---|
| Neither law survives close to the singularity | follows (Secs. 11, 12) |
| They hold for abs(sigma) >> sigma_G | follows (Sec. 10; already good at abs(sigma) = sigma_G) |
| ... and in every decay up to 3 l_0 | too strong, M4 |
| (8.1) with theta = 0.015(12), 1/delta = 0.02(2), phi = 1.33(23) | correct arithmetic from the published exponents; for (U) a conjecture, and the text says so |
| "simulation: theta = 0.02" | not measured independently, M1 |
| "no visible change of the height" | right: 1/delta = 0.00(1) for the total drop |
| "phi = 1.0-1.2" | should be 1.0-1.4, M2 |
| "plateau that sinks by 0.02 g_0 per unit of ln ln t" | only suggested, M1 |
| final decay of fixed height 1.4 g_0 | right (1.43-1.45) |
| slope proportional to abs(delta sigma)^phi, not to the square root | right within the errors (measured exponent 1.1-1.3, about 0.9 for the last two pairs of fields) |
| mu_1 = 0: L1 until 3, arrest at 6, window at most 1.5 and closing | right |
| singularity at -0.66(2), -0.017(2) | supported |
| jumps raise phi from 0.5 to about 1.3 | 0.48 and 1.31 from the published exponents; the measured 1.2(1) supports it |

## Table of checks

| item | verdict | how checked |
|---|---|---|
| Code solves (U) | right | [V] own explicit solver, same noise: L = 16, 32 at r = 0 and r = -0.65, and one stored curve of `path_r0_L64`. Time of <g> = 0 agrees within about 1 %, final <g> within 0.0005 |
| Condition d<g>/dl <= 0 | harmless | [V] my scheme has no projection of an implicit solution, only sqrt(max(0,R)); same results |
| Start 4/l^2 | harmless | [V] starts at l = 0.15, 0.2, 0.25 instead of 0.5 |
| Time step, tolerance, active rows | fine at late times (early times: minor point 1) | [V] L = 64, h = -0.016, 5 samples: production settings against half the step, tolerance 1e-4, all rows active, no early stop: final <g> equal within 1e-4 |
| Single precision, stop criterion | fine at L = 64 | [V] the most critical of 3 samples started, the only one finished: stopped at l = 133 with 0.41166; my maximal static solution in double precision 0.41173 |
| Quasi-static branch | right | [V] own solver, 64 samples of L = 16 at three r: largest deviation of J 0.0004, all thresholds equal. L = 32, r = -0.6, 16 samples: mean J 1.2387 against 1.2380, one threshold differs by one field step |
| Lattice constant | no visible effect on J and h_J | [V] from the data; minor point 8 |
| Eq. (10.1), theory rows of the table | right in all digits | [V] own derivation and own quadrature (one digit differs by 0.0001) |
| Simulation row of Sec. 10 | right | [V] own simulation, 4 pairs: -0.0009, -0.0035, -0.0076, -0.0111, -0.0095, 0.0017, 0.0204 |
| (10.2) in d = 3, m^2 = 0.242 | right | [V] by hand |
| Table of Sec. 11 | right | [V] recomputed. Errors from the 6 antithetic pairs are the correct ones |
| Values of (11.1) in brackets | reproduced | [R] |
| J table, crossings, fit, h_J | right; errors are correct standard errors | [V] recomputed; [R] `fss.py` |
| Tables "At" and "Below the singularity" | right | [V] recomputed; my v_m are 1-3 % higher (other smoothing) |
| D(l), h_c from the drift | numbers right, meaning see M1 | [V], [R] |
| phi = 1.14(7) | not reproduced | [V] M2 |
| kappa, moving fraction | right (minor point 3); moving fraction / v stays between 44 and 58 for 8 <= l <= 256 at h = -0.014 to -0.018, which supports "a decreasing fraction moves at a fixed local velocity" | [V] |
| Avalanche durations, z | L = 32, 64 right; L = 16 relaxation wrong | [V] M5 |
| Published exponents and their combinations | right | [V] against the source of cond-mat/9807336 |
| Sec. 14, table | arithmetic right | [V] |
| Sec. 14, "2 %" | wrong | [V] M3 |
| Sec. 14, "2.5 to 4 decades" | as in the source | [read] cond-mat/0304192 |
| Sec. 15, activation estimate (0.0016, 0.1, sigma = -0.12) | arithmetic right | [V] by hand |
| README commands | `fss`, `drift_hc`, `log_window`, `hartree`, `avalanche_z`, `a3_scales`, `critical_relaxation`, `window_rc`, `oneloop 0`: reproduce the stored output (minor point 13) | [R] on a copy |

## Not checked

* Whether the L = 128 and L = 256 runs that stopped early at r = -0.65 had reached true static states. My static solver did not finish at these sizes in the time available. At L = 64 the stop was correct in the one case tested.
* No own run at L = 128 or 256, and no own run at h = -0.0165. My L = 64 runs (32 samples, h = -0.016 and -0.018) agree with the L = 256 drift within 1-2 sigma up to l = 100, but they are too noisy to exclude a finite-size effect of a factor 1.5. My time step there was coarse (final <g> low by 0.0005 typically and by 0.01 in the most critical sample).
* The dependence of J on the field step; the avalanche runs themselves (only their stored output); the long README commands (`relax.py`, `branch_sor.py`, `avalanche.py`), whose parameters I only compared with those stored in the data files.
* Everything outside my part: Secs. 1-7, the proofs of 9(vi), the test in 9(vii), Sec. 13.
