# Referee report M2-1 on `solution/solution.md` (PC-013158)

Reviewed: the packaged draft of 2026-12-31 07:46:46 UTC. Review run 07:47-08:10 UTC, 1-2 threads, no network. Scratch files: a temporary folder (not included).

## (a) Verdict

The transfer matrices, the stored data and the perturbation-theory coefficients are correct, and the data are compatible with Ashkin-Teller (AT) for 0.2 <= xi <= 1.8. The write-up overstates how precisely and how independently this has been tested: three error bars rest on fit variations that were discarded without saying so, the 1e-4 to 1e-5 precision depends on AT input to the correction terms, and several listed "checks" have little or no power. Major revision of the claims; no recomputation of the levels needed.

## (b) Problems

No fatal problem found.

### Major

**1. Fit variations are silently discarded, and they are the ones with the largest shifts.** (Section 1 "largest shift among ten variations"; Section 4; `code/record.py`, function `tot`)
`tot` keeps a variation only if `conv` is true and chi2/n < 3. The text never says so. From `data/record/*.json`:

| xi | discarded | stored values of the discarded fits |
|---|---|---|
| 0.2 | l>=8, s=3, diagonal only | l>=8: chi2 214/76; diagonal only: ratio-1 = -0.0015(9), c-1 = -0.0012(9) |
| 0.3 | l>=8, diagonal only | l>=8: chi2 357/76; diagonal only: ratio-1 = -0.0018(8), c-1 = -0.0023(12) |
| 0.6 | diagonal only | chi2 74/35; x_sigma-1/8 = -0.00013(3), c-1 = -0.0010(2) |

"Ten variations" is therefore false for 3 of the 8 points. The diagonal-only fits fail because diagonal data fix only gamma0^2, weakly, so the Gauss-Newton step in gamma0 oscillates. I held gamma0 fixed, which makes them converge, and took the value with the best evidence. Quoted total error -> error including this variation:

| xi | x_sigma | x_t/4x_p | x_p | c |
|---|---|---|---|---|
| 0.2 | 5e-5 -> 13e-5 | 5e-4 -> 12e-4 | 15e-5 -> 40e-5 | unchanged |
| 0.3 | 4e-5 -> 7e-5 | 3e-4 -> 6e-4 | 9e-5 -> 18e-5 | unchanged |
| 0.6 | 1e-5 -> 8e-5 | unchanged | unchanged | 1e-4 -> 4e-4 |

The headline x_sigma = 0.12501(1) at xi = 0.6 is the most affected. The converged fits remain roughly compatible with AT: the largest deviations are c-1 = -0.0003(1), 2.6 sigma, at xi = 0.6 and x_t/4x_p-1 = -0.0015(7), 2.3 sigma, at xi = 0.2, with errors that are too small because gamma0 is held fixed. The conclusion survives; the quoted errors do not.
*Fix:* make these fits converge, include them, state every exclusion and its reason, and say that l>=8 does not fit at xi = 0.2 and 0.3.

**2. "Prediction before computation" does not test the theory, and its worst result is not disclosed.** (Section 5, item 1)
- *No discriminating power.* A polynomial in 1/N through the last 6 sizes (N = 8..18), with no CFT input, predicts all N = 20 levels for xi = 0.6-1.8 to within 0.2e-6; with 7 sizes, within 0.1e-6. The CFT-based fit misses by up to 0.9e-6 for xi = 0.8-1.8 and by 5e-6 at xi = 0.6. The step from 18 to 20 tests smoothness only.
- *Omitted failure.* For xi = 0.6 the text gives only "largest deviation 5e-6". That is **-9.0 predicted standard deviations** (x_plaq), with +3.5 for x_t. `log.md` (07:32:18) says "pull -9, so quoted fit errors are too small there". The text quotes pulls for the good cases and an absolute number for the bad one.
- *Omitted cases.* The same file holds true predictions for xi = 2.2 and 2.6, whose data existed before the draft was packaged. Pulls are +0.5 to +1.7. All 16 residuals for xi = 1.4-2.6 are positive, so they are not independent successes.

*Fix:* drop this as evidence for the theory (keep it as a data-consistency check), quote the -9 and +3.5 pulls, list all eight xi.

**3. "Independent free parameters; none of the relations is imposed" is misleading, and the precision is conditional on AT.** (Section 1 Method, Section 4)
- In `ffit.model` the size dependence is generated from x_t(l) = 4x_p(l), x_plaq(l) = 1/(4x_p(l)), AT exponents and AT structure constants. Only a constant offset per level is free. This is a legitimate consistency test, but it is not independent of AT.
- The reference fit has **144 parameters for 59 data**. The text never gives the first number.
- For xi >= 0.8 the posterior width follows the hand-set prior width k_G. Example, x_t/4x_p at xi = 1.4: 0.0014, 0.0022, 0.0032 for k_G = 2, 4, 8.
- Without AT structure the errors are 5-140 times larger. The author's own exponents-only fits give x_sigma to 0.0014-0.0033 and x_t/4x_p to 1-2.5%. My own exact solves (diagonal data, N <= 20, five sets of correction exponents containing at least two powers) scatter over:

| xi | x_sigma | x_t/4x_p |
|---|---|---|
| 0.6 | 0.1245-0.1254 | 0.998-1.001 |
| 1.0 | 0.1243-0.1256 | 0.995-1.008 |
| 1.4 | 0.1234-0.1247 | 0.990-1.012 |

*Fix:* put both precisions in the main result ("x_sigma to 0.001-0.003 and x_t/4x_p to 1-2.5% without AT input; the quoted errors only if the corrections are those of AT"), and give the parameter count.

**4. The injection test is a tautology.** (Section 4, "Would a violation be seen?")
A shift that is the same at all sizes is exactly the design-matrix column of delta_sigma, so with a flat prior the response must be 1. I repeated it at xi = 1.0 with deliberately wrong theory (S_j = 0; chi2 186/59; x_t/4x_p biased by -0.0036(7)): the response is still 1.000. A size-dependent violation 0.002(l/20)^(-0.3) gives response 0.79, 0.72, 0.60 at xi = 0.6, 1.0, 1.4, and at xi = 1.4 chi2 only moves from 1.6 to 2.9.
*Fix:* claim only that the prior on delta is not restrictive, or inject size-dependent violations and report those numbers.

**5. chi2/n and "one gamma0 for everything" are weaker than presented.** (table in Section 1; Section 5, item 3)
chi2/n = 1/59 is not an error, but it is not a quality measure either: there are more parameters than data, and the assumed noise 3e-7 is about 20 times the rms residual at xi = 1.0. I replaced S_j by wrong values (packaged code):

| xi | true S_j | S_j = 0 | diagonal sign flipped | S_j doubled |
|---|---|---|---|---|
| 0.6 | 14 | 103 | 33 (not converged) | 240 |
| 1.0 | 1.1 | 186 | 87 | 35 |
| 1.4 | 1.6 | 91 | 67 | 34 |

(chi2 for 59 data.) The data do support the gamma^2 terms and their sign, which is a real result the paper should show. But at xi = 1.0 and 1.4 a factor-2 mismatch between the doublet splitting and the second-order shifts still gives chi2/n < 1 (log-evidence worse by only 7 and 3).
*Fix:* show this table, restrict the "one gamma0" claim to where it is tested, and drop or explain the chi2/n column.

**6. Side checks are reported only where they work.**
- Section 3.2, slope ratio: quoted for xi = 0.4-1.0. Omitted: xi = 0.2 gives 2.922(8) against 2.945, a **2.8 sigma** miss; also omitted are 0.3, 1.4 and 1.8.
- Section 2, x_t from slopes: quoted for xi <= 1.0. Omitted: 0.798(21) at 1.4 and 0.743(50) at 1.8 (levels: 0.785, 0.715). The xi = 1.8 fit is bad (chi2 57/14), and the difference grows steadily from xi = 0.6 to 1.8.
- Section 4, exponents-only table: starts at 0.3 because `levels.py` finds no acceptable fit at 0.2. Not stated.
- Section 4, raw values: only the diagonal range 0.986-1.011 is given. The row geometry at L = 18 gives 0.948-1.008.

*Fix:* give all eight points for every check.

**7. Provenance statements.**
- Section 3.3 says the row-geometry sign "was computed before the row data were analysed". Not true for xi = 1.0: the row scan was written at 06:55 and `log.md` 07:00:08 already discusses its averaged columnar gap; the calculation is logged at 07:12:11. It is true for the other xi (row files from 07:12:51 on).
- `log.md` 07:37 lists three changes made after the fits disagreed with AT or with the model at small xi (b2 prior, the added (1,2) operator, the interpolation that had shifted c by +0.005). Each looks justified, but the analysis was not blind and the text does not say so.

*Fix:* correct the sentence; add a short paragraph on post-hoc changes.

**8. A reader cannot reproduce the numbers from the package as it stands.**
- Every packaged script imports from `src`, not from its own directory. `src/ffit.py` was edited at 07:54, after packaging (new prior widths for gamma^4 and gamma^6), so running the packaged `record.py` now changes the errors for xi >= 0.6 (x_sigma posterior at xi = 1.8: 7.5e-4 instead of 5.9e-4). With paths redirected to an isolated copy, the packaged code reproduces the stored record to all printed digits.
- No compile command and no `libtm.so`/`libtmd.so`.
- `run_small.sh` and `run_mid.sh` read two job lists in a temporary folder, which are not included (these two scripts are not part of these materials either).
- `cptv_table.py` writes `cptv_{kind}_{i}.json`; the fit reads `cptv_{kind}.json`. The merge step is missing.
- Outputs of `test_tm.py`, the sector part of `test_tmd.py`, `slopes.py` and `levels.py` are quoted but not stored.

*Fix:* relative paths, build line, job lists, merge step, stored outputs, one "how to reproduce" paragraph.

**9. [P] is used for things that are not proved.** (Section 8)
- "The level assignment by symmetry": symmetry fixes the sector, not the operator. The thermal operator (both geometries) and the polarization in the row geometry (same sector, first against second gap) are identified by ordering and numerics.
- "The perturbative coefficients given the CFT" are numerical zeta-regularised sums.

*Fix:* mark both [N].

### Minor

10. **Section 2, K = pi sector: the statement is wrong.** The eigenvalues q of Q = SV are real and come in pairs +-|q| (I find q/q0 = +-0.952862 for N = 8, xi = 1, T = 0.4793), not imaginary. The code uses M = (S V S^-1)V = -Q^2 and picks its negative eigenvalues, mu = -q^2. Only |q| enters, so no number changes.
11. **Section 3.1**: "the slowest correction in the problem for all but the smallest xi" fails near the Potts end. 16x_p - 2 is below x_p for x_p < 2/15 and below 2x_p for x_p < 1/7. True in the range of the table.
12. **Section 3.2**: the sign of the (0,2) effect on sigma is left as "+-". The code uses +. I confirm + from the decoupled-Ising point; state it.
13. **Section 5, item 2**: say that for xi <= 0.4 the diagonal x_sigma lies above 1/8 (0.1266, 0.1255, 0.1251), and why.
14. **Section 6**: three of seven T_c differ from Alet et al. by more than their +-0.0002 (xi = 0.2: -3.6e-4; 0.4: +2.5e-4; 1.0: -2.9e-4). Comment on it. Use the free-fit T_c at xi = 0.2, as for the other rows.
15. **Section 7, missing comparison**: Fig. 9 of Morita et al. includes v = 0, z = 0.2, which is exactly xi = 0.2 here. Read off the figure: x_nem about 0.31, x_t about 1.21-1.25, x_col about 0.15. Compare with 0.3198, 1.2786, 0.12505. Also mention that they find x_t/4 different from x_nem for v >= 0.8.
16. **Scope**: data for xi = 2.2-4.0 are in the package but not discussed. The same fit gives (posterior widths only) x_sigma = 0.1253(10), 0.1256(16), 0.1261(30) and x_t/4x_p = 0.996(7), 0.996(12), 0.989(22) for xi = 2.2, 2.6, 3.0. At xi = 3.5, which the log places on the first-order side, it still returns "compatible" (delta_sigma = +0.0025(54)). The method loses its power towards the end point; say so. The question asks about the whole segment, and this draft covers T_c = 0.40-0.61 of roughly 0.3-0.65.
17. **xi = 0.2, N = 20**: only three temperatures, spaced 0.002. The interpolation error, measured on N = 18, is 0.2-0.6e-6 for x_p, x_t, x_plaq, up to twice the assumed noise.

## (c) Verified independently

| Item | How | Result |
|---|---|---|
| Model and both transfer matrices | Own dense matrices written from lattice coordinates (row: no link variables, non-symmetric), against direct enumeration of all 41025 configurations of the 4x4 torus at xi = 0.7, W = 3.3 | Z = 293911.50670048 from all three; row and diagonal agree on the 6x6 torus to 4e-16 |
| Stored spectra | Same matrices against `d4`, `d6` (8 xi-N pairs, 2 T each), `d8_1.0`, `r6`, `r8` (6 pairs): lnq0, A1, pl, B1, sg, lnL0, p0, n0, pp, np | largest difference 1.1e-14 |
| Formulas for x and c | Rederived; f_inf agrees between geometries (1.0719434 and 1.0719428 at xi = 1) | correct, including sqrt2 factors |
| c without theory | Three-size fits, diagonal/row | xi = 0.6: 0.9988/0.9993; 1.0: 0.9939/1.0062; 1.8: 0.971/1.042. Opposite signs for xi >= 0.8, as Section 3.3 requires |
| Level order | Reflection-odd row levels (L = 6, 8) | lowest at x = 1.17-2.02, always above the levels used in their sector |
| S_0, S_p, S_t, S_plaq, both geometries | Explicit oscillator Fock-space sums over partitions, own finite-part extraction | equal to `cpt_table.json` to 6 decimals at x_p = 0.2207 and 0.3207; the 0.218 values for S_0, S_p, S_plaq agree with the text |
| S_sigma | Level data from my Fock-space sums (10 digits, x_p = 0.2207, up to s = 40); finite part from my own fit of the partial sums, using the project's series for the high levels | -0.020116/+0.016536 at 0.2207 (table -0.020116/+0.016537); finite part also agrees at 0.3207 |
| First-order u(x_p) | Same Fock-space code | 0.012120 and 0.006773, equal to the table |
| Sign in the diagonal geometry | By hand: 45 degrees gives O the phase i, and O is Hermitian on the cylinder, so S = cos(2 alpha) S^ab + S^mm | confirmed |
| O allowed by lattice symmetry; a, b | By hand | confirmed |
| c1 = 1/2, -1/8 and the -9/2 residue | Pole of the mode sums by hand (c1 from S_p, plus S_t for (4,0); -9/2 from S_0 and S_p of (4,0)) | confirmed |
| Spin-4 current on vertex levels | Built the weight-4 primary: eigenvalue 4(h^2 - h/4) | supports a single b4 |
| Correction l^(-x_p) | Local exponent of the doublet splitting, L = 16-18 | 0.185, 0.208, 0.222, 0.230 for xi = 0.8, 1.0, 1.4, 1.8 (x_p = 0.232, 0.218, 0.196, 0.179). Direct support, worth adding. For xi <= 0.6 it is not asymptotic (sign change with L at 0.4), so gamma0 is not cleanly measured there |
| Time stamps | File times and `sec` fields | prediction file 07:28:15; N = 20 files for 0.8, 1.0, 1.4, 1.8 written 07:30:12-07:37:10. Correct as stated. The packaged code regenerates the predictions |
| Table in Section 1 | Regenerated from the stored records | identical |
| Literature | TeX sources of all four papers | Alet et al. (L <= 16, method, table, +-0.0002, T* = 0.29(2) from x_t = 1/2), Chatelain (quote verbatim, T* = 0.34(1)), Morita et al. and Papanikolaou et al. are described correctly, apart from the omissions in item 15 |

## (d) Not checked

- Eigenvalues for N >= 10 and L >= 10 by independent code (only through the size-independent code path, the project's own tests and smoothness in N).
- The scalar second-order tables (`cptv_*.json`) away from the poles, including their twisted-sector values; the treatment near dimension 4; kappa and its prior.
- Whether the prior widths in `ffit.py` are "natural". I only varied them.
- The novelty claim and the citation searches (no network).
- Values from Morita et al. Fig. 9 are read by eye.
- Whether the transition is weakly first order with a correlation length far above 28. No finite-size study of this kind can exclude it.

Note on my own runs: some early fits used the edited `src/ffit.py`. I discarded them; every fit number above comes from the packaged version, except the one in item 8 that illustrates the difference.
