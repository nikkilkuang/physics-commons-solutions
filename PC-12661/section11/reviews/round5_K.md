# Round 5, reviewer K: README.md, all numbers, the test on random surfaces, and the passages of `carryover.md` changed last

Started 2026-12-29 07:37 UTC, last change of this report 08:05 UTC (times from `date -u`). I worked on a private copy taken at 07:37:24 UTC; at 08:05:14 UTC README.md and all files in `section11/` and `section11/checks/` still had the same sha256 sums. Scratch directory: `/tmp/refK_round5` (own programs in `own/`, reruns in `rerun/`). Line numbers "README l. n", "carryover l. n" are those of the files; "l. n" alone is `prior/package/proof.md`.

## Result

**FATAL 0, GAP 0, MINOR 2, COSMETIC 5. I could not refute anything that I was asked to attack.**

| Item of my brief | Verdict |
|---|---|
| 1(a) B2, second proof, (B2.3) | NOT REFUTED |
| 1(b) B1a "Used in", rows of map.md, B8 "The boundary term", B4(i) last sentences | NOT REFUTED |
| 1(c) paragraph after the outcome table | NOT REFUTED |
| 2 README.md: numbers, files, commands | NOT REFUTED; two places should be corrected (MINOR 1, 2) |
| 3 `check_random_surfaces.py`, `orbit_hp.py` | NOT REFUTED |
| 4 numbers quoted in carryover.md | NOT REFUTED (all agree; the word "surfaces" in l. 119 falls under MINOR 1) |
| 5 agreement of the four texts; claims of README | NOT REFUTED (sentences that can be misread: COSMETIC 1-4) |

## Findings

**MINOR 1. "560 random surfaces" are 560 cases on 420 different surfaces.**
Places: README l. 43 ("on the 560 random surfaces"), README table l. 63-68 (column "Surfaces": 70, 70, 210, 210), carryover l. 119 ("on the 560 random surfaces"), and the last PASS line of `check_b2_bound.py`.
The lists small and medium and the q + df^2 part of large_000 use the same 70 seeds 0, 2, ..., 138, and `setup(seed, AMP)` draws the geometry and the modes of f before the amplitude. So rows 1 and 2 of the table are the first 70 surfaces of row 3 again, with the same f up to a constant factor (seed 0: factors 0.612, 1.516, 9.284). I compared geometry and modes for all 560 cases: 140 cases repeat an earlier one in this sense, 420 remain. (These have 402 different geometries, because 19 seeds give the half plane without handles and holes.)
No verdict depends on it. Fix: write "Cases" instead of "Surfaces", and "560 cases on 420 random surfaces; rows 1 and 2 are the first 70 surfaces of row 3, with smaller multiples of the same f".

**MINOR 2. README l. 34: the list of sentences of Section 11 that would need a reference to Appendix B is not complete.**
Compared with the rows of map.md that have the verdict "with changes", and with "Used in" of B4 in carryover.md, these are missing: l. 1276 (alpha = 0 on Gamma; B4), l. 1316 (Sobolev inequality on {rho_bar > Lambda} across the interface; B3, item 3), l. 1328 and 1349 (integration by parts and Stokes in (11.10), (11.12); B4), l. 1378 (the cut-off zeta'(rho_bar) zeta''(r) in (11.13); B4).
(l. 1301, 1332-1333, 1352-1353 and 1384 use only the bound of Lemma 11.1(ii) or N <= 3M and need no reference of their own. In Section 12, l. 1397-1401, 1429-1435 and 1472 need B3, item 6; README speaks of Section 11 only.)
Fix: add these lines, or write "the main sentences ...; the complete list is map.md".

**COSMETIC 1. README l. 65-67, "amplitude of f <= 1" (10^0.5, 10^1.5).** The number is the factor in front of a sum of 12 modes with standard normal coefficients, not a bound of |f|. The maximum of |f| over B_R is 2.5 to 10.4 times larger: up to 7.5, 22.8 and 209 in the three rows (in 51 of the 70 cases of row 1 it is > 1). Also, f does not vanish on r = R, and on the surfaces with handles f is a function of (r, theta) that jumps across the glued slits. So it is not an f as in (2.5). This makes the test more general, not weaker (B0 allows every measurable structure), but a reader of README will think of (2.5). Fix: one sentence.

**COSMETIC 2. README l. 70, "by at most 9e-07 of its value".** The value is 9.2e-07 (seed 143), as in the table (l. 68).

**COSMETIC 3. README l. 61, "resolved".** The change between the last two orders is not a bound for the remaining error, because the convergence is slow for strongly anisotropic structures. Example seed 306 (resolved, last change 0.39 percent): max rho_bar/(pi R) = 0.4200, 0.4278, 0.4299, 0.4307 for the orders 4, 6, 8, 10, and flux/R = 2.066, 1.997, 1.977, 1.970; the limit is probably another few tenths of a percent away. Seed 1 behaves in the same way (changes on r = R: 1.57, 0.61, 0.36 percent). No bound in the table is near, so nothing changes. Fix: "(the remaining error can be somewhat larger)". In the same table, the column (B2.2) is a maximum over nine circles 1.06R <= |Z| <= 5R; only the docstring says so.

**COSMETIC 4. README l. 57, "both statements that fail in general hold as printed".** The bound of z_bar also needs z_bar = 0 on one of the sigma_i; carryover l. 21, map.md l. 22 and short_version l. 5 say this, README does not. The 96 structures of this test are moderate (eigenvalues <= 30, factor of f <= 10^0.5).

**COSMETIC 5. carryover l. 141-145, "A second proof of Lemma 11.1(ii) ...".** The second half of that lemma (rho_bar <= rho + 4R for r >= R) is not mentioned. It follows in one line: for R <= r <= 7R/5, rho_bar < 2.25R <= rho + 2.25R; for r >= 7R/5, (B2.3) gives |rho_bar - rho| <= 0.85R.

## What I checked

### 1(a) Formula (B2.3)
Derived again by hand, for a measurable qbar as in B0 on any orbit surface:
- chi(r) rho_bar has bounded support, vanishes on Gamma, is in W^{1,2} and free on sigma, so it is admissible in (B0.3). Only chi' in {r > R} enters, where qbar is conformal to the flat metric, so the measurability of qbar inside and the topology play no role.
- Sign and value of the boundary term: + int rho_bar d_r rho_bar r dtheta = (pi/2)[R'^2 - sum n b_n^2 R'^(-2n)]; for n = 1, (r^2 + b_1)(1 - b_1/r^2) = r^2 - b_1^2/r^2. Own quadrature with random coefficients agrees to 15 digits.
- |b_n| = |gamma_n|. R' -> R by monotone convergence. Cauchy-Schwarz with sum n x^n = x/(1-x)^2 and sum x^n/n = -log(1-x), x = R^2/r^2.
- Constants: 2 + (log 4/3)^(1/2) = 2.53636 < 2.54; 7/5 + (log 49/24)^(1/2) = 2.24485 < 2.25 (the best radius is 1.353R, with 2.24196, so 7/5 is a good choice); R^2/(r^2 - R^2) < 1 for r > sqrt(2) R.
- Lemma B.2 on B_{7R/5}: the maximum exists, is not attained at an inner point off Gamma, and rho_bar = 0 on Gamma. The transfer to Lemma B.4 uses the last point of the line on r = 2R, as in the first proof.
- The argument is not circular: the expansion in (B2.1) does not use B1a; only (B2.2) does.

### 1(b) "Used in" of B1a, map.md, B8, B4(i)
- From (4.3), by hand: N >= delta, (4.4) with w in [0,2] and 0 < g <= 1, Y > delta where w > 0, and (N5) hold for every Y > 0. N <= 3M and (N2), with the statements on b, r and the energy in (N4), use Y <= 2 Y_max. ((N6), which is not mentioned, also needs no bound.) Own numerical test in log scale, with another function varpi than `check_coupling.py`, wider ranges of the parameters, and two functions c_M (the same as there, and the extreme case min(y, 2M)): 41600 evaluations for each, no violation of the first group for any Y, none of the second group for Y <= 2 Y_max, and for Y > 2 Y_max 8049 and 4724 violations of its two properties (extreme case: 8217 and 4821).
- Places: I searched l. 762-1014 and l. 1249-1709 (by a program, for every occurrence of M, w, N = delta, Y_max, (N1)-(N6), (4.3), (4.4)) and read the lines found. The lists in carryover.md and the rows in map.md are complete and the line numbers are right. (11.6) and (11.10) use only (4.4), l. 1697 only (N5).
- B8 "The boundary term": agrees with my reading of l. 1307-1353 (the lambda_r-term and A_0 come from Lemma 6.3, N <= 3M occurs in (11.11) and after (11.12)). B4(i): in (6.3), (6.5), (11.10), (11.11) the frame occurs only with S/W or 1 - k; k = W^(-2), so both vanish where grad f = 0; C_S = 1 there in (11.1).

### 1(c)
|z_bar| < 8R changes if a constant is added to z_bar, so it needs the normalization; dZ_bar != 0 does not. The sentence names the right one. I also derived again that z_bar has no maximum on another sigma_i (k + 1 is even, so Im h takes both signs).

### 2 README.md
- All entries of the table and all numbers of the paragraph, recomputed from the five csv files with own code: 516 of 560 resolved (70/0/0, 70/0/0, 163/20/13, 128/31/21), excess > 0 only for the seeds 143, 303, 363, largest last change 3.43 percent (338), minima -0.40 percent (410) and -1.1 percent (170), max rho_bar = 1.512R, 2.29, 3.24, 0.58, no critical point outside. All agree (up to COSMETIC 2).
- All files and directories named in README, carryover, map, short_version and in the headers of the scripts exist (names only; I did not open anything in the directories closed to me).
- Commands run from the private copy. Output as saved, up to run times and last digits: check_constants, check_b2_bound, check_local, check_f5_flux, check_coupling, check_large_R, check_crossing_value, check_b6_exterior, check_mass_formula_annulus, check_wormhole, and `check_random_surfaces.py --report`. For these scripts the times in README are right or on the safe side (check_crossing_value took 2 s instead of 15 s).
- Random surfaces, run again: seeds 0 and 2 (medium), 142 and 143 (large): every column identical except the seconds.
- Parts of longer commands: check_b6_harmonics, case n = 360: identical. check_interface_flux with the lower orders 16 x 10: same values to 4-5 digits, and the defect of the mass formula decreases with the order as it should (T = 1.5: 5e-3, then 3.3e-4 and 6.3e-6 in the saved output).
- The three passages of Appendix A that README l. 32 calls outdated are quoted exactly (l. 292, 477, 484). I found no fourth one in Appendix A.

### 3 The test on random surfaces
Read line by line: `check_random_surfaces.py`, `orbit_hp.py`, and the parts of `orbit_fem.py` that they use. Right: A = sqrt(det) qbar^(-1) for q + df^2 and for "rough" (det A = 1); natural condition on sigma_1 and on the further components; zero on the axis and on the circles; static condensation; Dirichlet-to-Neumann matrix and right-hand side on r = R; Laurent coefficients; zbar^e on r = 2R; flux from the reactions; argument principle without rounding.
*Can a violation go unnoticed?* The maximum is taken over (2p+1)^2 points in every element, including the edge r = R. So "excess" cannot be negative, and 0 means that the maximum is on r = R. Larger values would be printed, also for unresolved cases. What the test does not see: critical points in R < r < 1.005R (1.05R), and any error common to all orders. README says the first.
*Topology.* From the element connectivity alone I computed, for all 420 seeds, Euler characteristic, orientation, connectedness and boundary circles: always 1 - 2(handles) - (circles), oriented, connected, right number of circles. All 18 types occur.
*Independent computation* (own triangular Lagrange elements, own gluing, exterior meshed to r = 12R instead of the Dirichlet-to-Neumann map; only the random geometry and coefficients come from `setup()`):

| Case | Program | max/(pi R) | zbar^e/R | flux/R | (B2.2) |
|---|---|---|---|---|---|
| seed 0, medium | own, order 4 | 0.35605 | 2.0551 | 2.1203 | 0.1776 |
| | saved | 0.35608 | 2.0550 | 2.1201 | 0.1775 |
| seed 1, rough, eigenvalue 302 | own, order 4, cells halved | 0.3549 | 1.9820 | 1.9140 | 0.0924 |
| | reviewed program, order 6 / 10 | 0.3551 / 0.3566 | 1.9816 / 1.9786 | 1.9131 / 1.8996 | 0.0932 / 0.0957 |
| seed 306, large (factor 17.2) | own, order 4 / 5 / 6 | 0.4167 / 0.4227 / 0.4261 | 1.9401 / 1.9262 / 1.9184 | 2.093 / 2.042 / 2.013 | 0.286 / 0.293 / 0.297 |
| | reviewed program, order 6 / 8 / 10 | 0.4278 / 0.4299 / 0.4307 | 1.9143 / 1.9093 / 1.9075 | 1.997 / 1.977 / 1.970 | 0.299 / 0.301 / 0.302 |

Both programs move towards the same values. Seed 306 is the case where bilinear elements violate the maximum bound most (next paragraph). In my program its excess is 4.9e-3, 1.4e-4, 0, 0 for the orders 3, 4, 5, 6: the violation is a discretization error.
*Bilinear elements.* With order 1 on the same grid I get an excess > 1e-3 in 21 of the 560 cases, at most 23.7 percent (seed 306); all 21 are of the kind q + df^2 in the lists with factors up to 10^1.5. This supports the last paragraph of README; its own numbers (255 undecided, 36 percent) belong to an older program and I could not check them.

### 4 Numbers in carryover.md
Every number that carryover.md quotes from a script (l. 119, 153, 179, 215 and the paragraph on (B2.3)) was compared with the saved outputs. All agree.

### 5 Agreement of the texts
README, short_version, map and carryover give the same verdict for each of A1-A7, the same reason for each change, and the same conditions for Proposition B.6' (kappa R^2 <= 1 is the same as epsilon_1 <= 2T/R^2). I found no claim in README that is stronger than what carryover.md proves. In particular README says clearly that the counterexamples are not solutions of the coupled system, and what is not known.

## What I did not check
- Not run: check_b6_direct, check_disc_case, cross_interface A and B, and check_interface_flux with the printed orders (all longer than one minute). I only compared their saved outputs with the texts. I read these programs, except check_disc_case, only in part.
- The five lists were not recomputed completely (four cases with the program itself, three cases with mine).
- README sentences on older computations: maxima over the nodes (1.4e-5, -1.05 percent), 255 undecided cases, 36 percent, the closer look at seed 170. Their sources are in directories that I may not read.
- B3, B5-B7, B.6 and B.6' were read, but not attacked; they are not part of my task. B0, B1a and B1b were checked as far as (B2.3), the list "Used in" and the disc case need them.
- The standard theorems (A.R, B.R) and the literature. I used no network.
- Some of my background jobs took longer than one minute (up to about 3 minutes), with at most 6 processes at a time. I changed no file under `/workspace` except this report.

END OF REPORT
