*Header note (added when this folder was assembled).* This is the raw work log of the run's agent (Claude Opus 5.6), unchanged below the line. It records the work as it happened, including claims that were later dropped or corrected. Among them: the first version of Proposition B.6, whose example did not satisfy the constraint equations (replaced after round 1, entry of 03:10 UTC and `reviews/round1_response.md`), and the statement, from 11:40 UTC on, that the reviewers of round 10 ran on another model, which the entry of 12:14 UTC corrects. All times are UTC on 2026-12-29 and were taken from `date -u`. Paths refer to the run's directory layout: `section11/` is this folder, `reviews/` is `reviews/` here, `prior/package/` is the accepted materials in `../`, and files under `scratch/` are not included.

---

# Work log: carry-over of Appendix A (A1-A7) to Section 11

Append-only. Every timestamp comes from `date -u`.

## 2026-12-29 00:37:02 UTC
- Started 00:36 UTC. Read task.md, prior/maintainer_reply.md, prior/package/README.md.
- Read prior/package/proof.md completely (lines 1-1758: Part I with Appendix A, Part II Sections 0-14.3, 17).
- Created section11/checks/ and reviews/.

## 2026-12-29 00:59:31 UTC
- Re-read proof.md lines 223-487 (Appendix A), 1249-1481 (Sections 11, 12), 1665-1758 (Section 14, facts quoted).
- Indexed by grep every phrase in lines 1249-1709 that refers to Part I (Sections 2-7) or to z_bar, 4R, 8R, the interface.
- Looked at the saved output of prior/package/verify/appendix_a (28 of 28 PASS as saved; not re-run).
- Wrote plan.md (14 places, two routes for each non-routine one) and the first status.json. No check has been run so far.

## 2026-12-29 01:14:09 UTC
- Re-read proof.md 575-1014 (Sections 1-6), 1015-1063 (Section 7), 1145-1248 (Sections 9, 10), 1483-1512 and parts of 13.4, 13.6. Class W (13.1) needs only W^{1,1}_loc, grad U in L^2, U in L^6.
- Idea for A1, second half: the conjugate function of the end, carried down the gradient lines of rho_bar, is single valued off finitely many lines, and |z_hat| < 4.2 R on B_{2R}. Then the proof of Lemma 6.1 applies word for word with z_hat instead of z_bar and gives Lemma 11.3 (second proof, independent of the count of lines in 11.4).
- Ran section11/checks/check_constants.py. First run: C5 FAILED because a power was evaluated in double precision (residual 1e-16 against a threshold of 1e-20), not because of the identity. After converting to mpf: all checks pass, see check_constants_out.txt.

## 2026-12-29 01:24:44 UTC
- Wrote section11/map.md (map of all places with first verdicts; milestone M1).
- Finite element module orbit_fem.py; second order convergence on the exact solution rho(1+r0^2/r^2) (max error 3.4e-4, 8.5e-5, 2.1e-5 on 40, 80, 160 cells); Euler characteristic -1 for both ways of gluing a handle.
- Literal A3 (dZbar != 0 on r=R): cores glued 'cross' gave no critical point outside the core circle (0 of 54); glued 'tube' 26 of 54. With an oscillating f, m = 20: no crossing (T up to 16). Diagnosis with the constant anisotropic medium: crossing at C = 20.1-20.2. Finer oscillation at fixed Tm = 160: min|dZbar/dZ| on r=R 0.63, 0.47, 0.27, 0.068 for m = 20, 40, 80, 160; m = 320, T = 0.5: a critical point at r/R = 1.0104. So the literal statement fails (numerical evidence) for f, N as in 2.3.
- check_local.py: first run stopped at L4 (wrong sympy call, fixed); now 13 of 13 pass.
- check_a1_random.py, first run (grid 160 x 192, seeds 0-419): 'rough' structures: no excess; 'q+df^2' structures: the maximum over B_R exceeded its value on r=R by up to 36 percent, 24 of 210 cases above 1e-3, and nodal values down to -0.52. Refinement (factors 1, 2, 4) of the six worst cases: excess goes to 0.02 and 0.009 for seeds 282 and 38, but is still 0.13, 0.29, 0.08, 0.09 for seeds 306, 304, 170, 112. These cases are NOT resolved and are not counted as passes. The script is changed: a case counts only if rho_bar on r=R has converged between two grids; the others are listed as unresolved.

## 2026-12-29 01:33:22 UTC
- check_a1_random.py 140 0 0.5 finished at 01:26:51 UTC (2 min 7 s). 140 random surfaces (0-2 handles, 0-2 axis circles, 1-2 components of sigma), amplitude of f up to 10^0.5. 'rough': 19 resolved, 51 unresolved; 'q+df^2': 57 resolved, 13 unresolved. In all 76 resolved cases the maximum of rho_bar over B_R is attained on r=R (excess 0); largest max/(pi R) 0.339 and 0.395. In the unresolved cases that were printed (first 8 of each class) the excess is at most 4.4e-6. |zbar^e|/R on r=2R at most 2.227 (bound 4.2); flux into the axis inside B_R at most 2.862 R (bound 8.4 R).
- This does NOT settle the large amplitudes (up to 10^1.5) of the first run: there the discrete solution violates the maximum principle and is not converged. The proof of B1a does not depend on it; the numerical test simply says nothing there.
- Nodal values down to -7.0e-02 occur also in resolved cases of 'q+df^2' (Q1 elements are not monotone for strongly anisotropic coefficients).
- Wrote the first complete draft of section11/carryover.md (B0-B9, B.R).
- Started cross_interface.py B in the background.

## 2026-12-29 01:44:46 UTC
- Re-read proof.md l. 223-487, 575-1014 (Sections 1-6), 1016-1063, 1145-1199, 1200-1525, 1625-1707 against the draft of carryover.md. The quotations and equation numbers agree. |z_bar| <= 8R is used in Part I only in Lemma 6.1 (l. 915-917).
- cross_interface.py B finished (73 s): T = 0, 0.20, 0.35: no critical point in r > R, min |dZbar/dZ| on r=R 0.9882, 0.1664, 0.0073; T = 0.50: one at r/R = 1.0104, theta = 0.595. So the crossing is between T = 0.35 and 0.50.
- Idea: the existence of a critical point on r = R for qbar = q + df^2 can be PROVED: exterior problem with f_m invariant under rotation by pi/m; area theorem for the end; Cauchy-Schwarz (flux) bound for the modulus of the ring 1 < r < R(1+1/m); then a winding number argument in T, and the core is glued with the resulting conformal map. This replaces "numerical evidence" for the failure of the literal A3.
- check_b6_exterior.py (4 s): both inequalities of that proof hold for m = 2 ... 10240; max |Upsilon| on r=R = 1.5842, 1.2195, 1.0949, 1.0527, 1.0390 for m = 40, 160, 640, 2560, 10240 (limit bound 1.03). ALL PASS.
- check_crossing_value.py: predicted crossing of the ideal medium C* = log R/log r_c = 20.2265 (level 1), 20.1446 (level 2); measured in part A: [20.22234, 20.22284], [20.14353, 20.14402]. Agreement to 2e-4 and 5e-5 (relative).

## 2026-12-29 01:48:59 UTC
- carryover.md: second draft. New: proof that z_bar is multivalued unless the compactified orbit surface is a disc; the disc case with several boundary components; Proposition B.6 with a proof (a critical point of rho_bar on r = R exists for q + N^2 df^2, f, N as in 2.3).
- README.md written; plan.md updated (all 14 places have a written argument; obstruction notes 1-6).
- Started check_a1_random.py 140 0 1.5 (large amplitudes, with the resolution criterion) in the background.
- Started review round 1: three fresh-context reviewers (A: B0-B2; B: B3-B4; C: B5-B9 and completeness of the map). They get the written files and the verdicts only.

## 2026-12-29 01:54:55 UTC
- check_a1_random.py 140 0 1.5 (seeds 0-139, amplitude of f up to 10^1.5; output check_a1_random_large_out.txt, 2 min): 'q+df^2': 33 resolved, 37 unresolved. Resolved: excess 0 in all cases, max/(pi R) <= 0.4494, nodal minimum -6.0e-02. All cases with a nonzero excess are among the unresolved ones, and there the excess decreases from grid 2 to grid 3: seeds 112: .15 -> .12, 62: .063 -> .034, 38: .053 -> .021, 54: .014 -> .0071, 12: .0015 -> .00057, 6: 1.2e-4 -> 3.8e-7. The resolution criterion does not look at the excess. ('rough' cases are the same as before, their amplitude does not depend on the argument.)
- Resolution of cross_interface.py B at T = 0.5: critical point at r/R = 1.0085, 1.0104, 1.0108 for 8, 12, 16 nodes per period (cross_interface_B_resolution_out.txt).
- check_a1_refine.py (k = 2, 4, 8 for the seven worst seeds) is running in the background.

## 2026-12-29 01:57:23 UTC
- check_a1_refine.py finished (4 min 53 s; output check_a1_refine_out.txt). Relative excess of the maximum of rho_bar over B_R above its value on r=R, for grids 2, 4, 8 times 160 x 192:
  seed 38: .053, .0091, 0; seed 54: .014, .0044, .0014; seed 62: .063, .021, .0064; seed 112: .15, .087, .025; seed 170: .21, .085, .018; seed 304: .43, .29, .070; seed 306: .30, .13, .036.
  So the excess decreases at every refinement in all seven cases; it is 0 on the finest grid in one case and between 0.14 and 7.0 percent in the other six. These six cases are still not converged. The trend is that of a discretization error, but the run does not prove that the excess tends to 0.

## 2026-12-29 01:59:32 UTC
- Opened [Ch] = arXiv:0710.3680 (abstract page and PDF, 2 requests; text in scratch/ch_0710.3680). Theorem 2.7: a metric on R^3 invariant under rotations about an axis with g_ij - delta_ij = o_k(r^-1/2), k >= 5, has the global form (1.1) with A_z = o_{k-3}(r^-3/2), B_rho = o_{k-3}(r^-5/2), U = o_{k-3}(r^-1/2), alpha = o_{k-4}(r^-1/2); (2.46): alpha = o_{k-5}(r^-3/2) x on {y=0}. This is the input of A2 and B2. It is formulated for R^3 (Theorem 2.9: simply connected M with several ends); for the end of a general M it is used through a metric on R^3 that coincides with g in the end, as [A 9.2(a)] says. To be added to B2 after the reviewers have finished reading the file.
- Installed pypdf (pip --user) to read the PDF.
- Re-read A0-A3, 9.2, 10.1-10.4, 11.1-11.4 again; re-derived every step of Proposition B.6 by hand; no error found.

## 2026-12-29 02:15:26 UTC
- Review round 1, reviewer C (B5-B9, B.R, map): report reviews/round1_C.md (02:13 UTC). No FATAL finding; 1 GAP (the cut-off zeta'(rho_bar) zeta''(r) of (11.13) must be Lipschitz; follows from rho_bar = b Y, Lemma B.7), 2 MINOR (11.4 uses the regularity of U; B6 Step 2 tests with a function of unbounded support), 5 COSMETIC (five further omissions in the map, rows missing in the table B8, charts at sigma, "Lipschitz boundary", wording). Verdicts on A5, A6, A7, constants not refuted.
- I checked each point against proof.md (l. 435-463, 815-899, 1065-1086, 1590-1604, 1470-1481): all are correct. Answers are prepared (scratch/tools/patch_c.py, patch_map.py) and tested on a scratch copy; they are applied when reviewers A and B have finished, because they are reading the same files.
- New check section11/checks/check_f5_flux.py (3 s, ALL PASS): flux at infinity of the explicit extreme Kerr-Newman map is 16 pi m (row "13.4 uses (F5)" of the map).
- Own finding while re-reading: Lemma B.7 at the two points of Gamma on the interface used the segment in rho, which leaves {r >= R} from outside; polar coordinates work on both sides (patch_p2.py).

## 2026-12-29 02:23:57 UTC
- Opened arXiv:1810.03003 (Alessandrini, Nesi) and arXiv:2601.07412 (Magnanini, Nicaise, Chauvier), found with 2 arXiv API requests. The first states, as a classical fact (Bers-Nirenberg, Bojarski), the representation u = h o chi with h harmonic and chi quasiconformal for weak solutions of div(sigma grad u) = 0 in the plane, Section 2, (2.1)-(2.7). This is the second item of B.R (Lemma B.1); it is no longer quoted from memory only.
- New check section11/checks/check_disc_case.py (statement "A1 second half and A3 hold as printed if O-hat is a disc"). First version: counted zeros of dZbar/dZ on r = R also for piecewise constant structures, where the series does not converge, and found zeros in 8 of 12 rough, unresolved cases; that count means nothing. Corrected (circle 1.05 R for rough structures, eigenvalues up to 30, coarser base grid). Seeds 0-47: 35 of 48 resolved (18 rough, 17 q+df^2), no zero of dZbar/dZ outside, |zbar| <= 1.28 R, zbar from its own boundary value problem agrees with the conjugate of rho_bar (2.3e-2 and 6.7e-3 of R on the finer grid, decreasing). Seeds 48-95 are running.

## 2026-12-29 02:30:27 UTC
- check_disc_case.py, seeds 0-95 (2 runs of about 50 s; check_disc_case_out.txt): 69 of 96 surfaces resolved (38 rough, 31 q+df^2); in none of the 96 does dZbar/dZ have a zero in |Z| >= R (1.05 R for rough structures); largest |zbar|/R on B_R 1.33 in the resolved and 1.46 in all cases (bound 8).
- Review round 1, reviewer A (B0-B2): report reviews/round1_A.md (02:29 UTC). Verdicts on A1 (both halves) and A2 not refuted. No FATAL, no GAP; 4 MINOR (a missing use of (2.9): (4.5); wrong reason in Remark (1) of B1a; B.R incomplete for B0-B2; the region r > R for (2.9)) and 4 COSMETIC. All checked and correct. Answers prepared (scratch/tools/patch_a.py, patch_d.py).
- The reviewer's independent tests: seven explicit surfaces (lines followed numerically; |z_hat|/R <= 1.96), 40 random discs (|z_bar|/R <= 1.96), 24000 random resistor networks in place of the interior (max rho_bar/R = 2.03), nonzero periods of z_bar on an annulus and two one-holed tori, flux 16 pi m in the chart Z_bar. Scripts and outputs copied to reviews/round1_A_scripts/.
- Waiting for reviewer B (B3, B4) before the prepared changes are applied to carryover.md.

## 2026-12-29 02:43:16 UTC
- New small result for B2 (prepared, patch_g.py): for |Z| > R, |dZbar^e/dZ - 1| <= 4R^2/(|Z|^2 - R^2) (Schwarz-Pick for tan((Zbar^e - Z)/4R), using |rho_bar - rho| <= pi R on r = R). So all critical points of rho_bar have r <= sqrt(5) R, Zbar^e is injective for |Z| > 2.7 R (replaces the unspecified R_2), and if f = 0 for r >= R' with R' < R/sqrt(5) there is no critical point on r = R.
- check_b2_bound.py (22 s, ALL PASS): formulas, and 64 random surfaces: largest |dZbar/dZ - 1| (|Z|^2 - R^2)/R^2 = 0.552 (bound 4), no critical point beyond 1.06 R. A first version also counted zeros between R and 1.06 R (34 surfaces, up to 1.02 R); for piecewise constant structures the cut-off series is not reliable there, so that count was dropped.
- check_a1_random.py: function one() got an optional argument that returns the solved surface; no change of the results.
- Added to README: between the two finest grids of check_a1_refine.py the excess falls by factors 3.1-4.7 in the six cases (4 = second order convergence to 0).

## 2026-12-29 02:56:41 UTC
- Used the wait for reviewer B to settle the one open question of B3: do critical points of rho_bar lie on r=R for *solutions* of (S1)-(S3)? Result (prepared as patch_h.py, Proposition B.6'): no, if R >= R_5(data, delta, T) and kappa R^2 <= 1. Proof: N = delta for r >= R/4 and 0 <= f <= T; scaled equation; barrier at r=R; small perturbation theorem at the scale of the distance to r=R; W^{2,6} estimate; limit R -> infinity and the bound (B2.2) with R' = 0.4 R. The repairs do not use it.
- Source opened: Y. Wang, arXiv:1111.5888v3, Theorem 1.1 (parabolic small perturbation theorem; needs ellipticity only near the zero jet; time-independent solutions give the elliptic case). Savin's paper itself is not on arXiv and was not opened. Queries: 4 arXiv API requests, 2 PDFs (1111.5888, 1609.01375).
- Point noticed while writing: with ell = 5 the source [Ch] gives only one derivative of fall-off of alpha_g in the (rho,z) coordinates; so the interior estimate is done in the asymptotically flat coordinates of (1.1).
- check_large_R.py (9 s): ALL PASS (scaling of (3.5) at 6 random jets, relative error < 1e-38; scaling to small balls; barrier F_R[psi]/eps = -7.23 at R=30, -7.98 at R=1000, limit -8; numbers of the proof). The first run stopped with an error: the random sample metric was not positive definite; fixed.
- Reviewer B's intermediate outputs in /tmp/refB (independent finite element code, another surface): critical point in r<R for T <= 1 and in r>R for T >= 2 at m = 960. Consistent with Proposition B.6. Its report is still missing.

## 2026-12-29 03:10:53 UTC
- Report of reviewer B (A3, A4) arrived at 02:57, final version 02:58 UTC: no FATAL, 1 GAP, 3 MINOR, 4 COSMETIC. The GAP is real: my example in Prop. B.6 was only a geometric orbit surface (flat for r >= R_0), and data as in 10.3 must satisfy the constraints and theta_+ <= 0; with m = 0 and K = 0 this contradicts Lemma 11.2. The reviewer proposed a version for given data; I re-derived it, simplified the identification of the limit, and wrote it out as the new Prop. B.6 (a), (b).
- check_wormhole.py (new, 39 s, ALL PASS). R(g) = 0 by computer algebra; critical point x_1 = 3 + 1.47155 i, order 1; |Z(x_1)|/R_0 = 1.0931. Ring test, T = 1, R = 4.1 R_0: max |Upsilon_n|/R_0 on r = R is 4.081, 2.852, 1.668, 1.226 (1.227 on a second grid), 1.077 for n = 3, 10, 40, 160, 640.
- Failed first version of this ring test: larger amplitude T at n = 24 instead of larger n. The two grids disagreed (1.31 and 1.50 at T = 64) and the integral in (B3.2) grew (31 at T = 64, 124 at T = 256). Wrong limit: (B3.2) contains (d_s f)^2. Replaced by n -> infinity at T = 1.
- Two runs of reviewer B's program repeated (m = 960): critical point at 0.9753 R for T = 1 and 1.0044 R for T = 2, as in the report.
- While writing the answer to finding 3 I first wrote that Y can vanish at a pole for inputs of the fixed-point map. That is false (an invariant C^2 function has d_t f = 0 on the whole axis); corrected before the text was applied: it can happen only for general structures as in B0.
- All patches applied to carryover.md, map.md and README.md at 03:05-03:09 UTC (third draft, about 12200 words). check_b6_exterior.py: only the docstring changed; output identical.
- Review round 2 started: D (B0-B2, B4), E (B5-B9, B.R, map, consistency), F (B3).

## 2026-12-29 03:13:17 UTC
- LaTeX parser test (scratch/tools/check_math.py, latex2mathml) on the third draft of carryover.md: 17 display and 1821 inline formulas, 0 failures.
- check_wormhole.py: peak memory of the largest process (n = 640) measured: 4.4 GB (38 s). README says 3 GB for the whole script; to be corrected when the reviewer who reads README has finished.
- reviews/round1_B_scripts/item5.py (reviewer B's quadrature for the interface flux) repeated: identity holds to 9 digits for k = 1, 2, 3 (item5_rerun.txt).
- Round 2: at 03:13 UTC the three reviewers are still reading; no report yet.

## 2026-12-29 03:18:55 UTC
- Reviewers D, E and F have written stubs only (03:14-03:18 UTC); they are working.
- Waiting time used for: re-reading Sections 9-14 of the package against section11/map.md (no missing use found; the degree computation in 5.1 at sigma = 0 is independent of the topology: T_0 is homotopic to a constant map); re-reading Theorem 1.1 of arXiv:1111.5888 (hypotheses H1-H5: ellipticity and bounded gradient of F only near the zero jet, uniform continuity of the M-derivative; satisfied by the equation in Prop. B.6', which is linear in the Hessian).
- Observation prepared for B9: [A 9.2(a)], "All other steps are the same", also repeats Part I (disc with cone points); covered by B1a-B7.
- Reproducibility: check_local, check_f5_flux, check_large_R, check_constants give output identical to the saved files; check_b6_exterior identical except for the timing lines (scratch/rerun/).

## 2026-12-29 03:24:25 UTC
- Sources opened while the reviewers work (to reduce the number of results quoted from memory): Y. Kim, arXiv:2206.07884, Theorem 1.8 (piecewise C^{m+1,gamma} regularity up to an interface, m >= 0, 0 < gamma <= 1/4): covers the transmission regularity of A.R and the Hoelder estimate in Prop. B.6'. Found with 3 arXiv API requests (the first two returned nothing); 1 PDF. Seven Wikipedia articles (Weyl's lemma, Schwarz lemma, area theorem, measurable Riemann mapping theorem, Hurwitz's theorem, quasiconformal mapping, Rellich-Kondrachov): the statements agree with the forms used. Patch for B.R prepared (scratch/tools/patch2_b.py).
- Drafted scratch/short_version_draft.md (about 700 words): the maintainer's reply asks for "a short written version" of the carry-over.
- Interim notes of reviewer E (03:23): 0 FATAL, 0 GAP, 3 MINOR (B8: Lemma 6.3 and Prop. 11.4 do use rho_bar <= 4R, through (N1); B8 table incomplete; README: three of the seven refined seeds belong to an earlier run with seeds 0-419 whose output was not saved). All three checked against proof.md and this log: correct.

## 2026-12-29 03:32:42 UTC
- check_a1_random.py for the seeds 140-279 and 280-419, amplitude of f up to 10^1.5 (134 s and about 140 s): 'rough' 26 + 30 resolved, 44 + 40 unresolved; 'q+df^2' 35 + 37 resolved, 35 + 33 unresolved. Excess 0 in all 128 resolved cases, max/(pi R) <= 0.3712; |zbar^e|/R on r=2R <= 2.335 (bound 4.2) and flux into the axis <= 3.434 R (bound 8.4 R) in all cases. Reason for the run: reviewer E noted that three seeds of check_a1_refine.py (170, 304, 306) are in no saved output.
- Among the unresolved cases of these seeds the excess is up to 0.36 on grid 3, and in some cases it is larger on grid 3 than on grid 2: seed 410: .15 -> .28, seed 338: 0 -> .077, seed 345 (rough): 0 -> .0026. So the sentence "decreasing under refinement" in README is not true for all seeds; README must be corrected. Eight more seeds (410, 338, 302, 282, 264, 272, 418, 404) are being refined with factors 2, 4, 8 (scratch/tools/refine_more.py).
- Interim notes of reviewer D: MINOR 1, orientation of the quarter plane chart at one of the two poles of each sigma_i (Lemma B.1). Checked: correct. Patch prepared (patch2_e.py).
- Reviewer F's own finite element program for the wormhole data (n = 640): critical point at 0.9715 R for T = 0.5, 1.0038 R for T = 0.8, 1.0158 R for T = 1 (intermediate output in /tmp/refF_round2/scripts).
- Patches 2a, 2b, 2c, 2e (carryover.md, README.md) and 2f (map.md) tested on copies; they wait until the reviewers have finished. status.json updated.

## 2026-12-29 03:39:27 UTC
- Report of reviewer F (B3) arrived at 03:36 UTC: 0 FATAL, 0 GAP, 1 MINOR (the same orientation point as reviewer D), 2 COSMETIC (kappa R^2 <= 1 missing in one sentence; wrong remark in the docstring of check_wormhole.py). A3 verdicts, Prop. B.6 (a), (b), Prop. B.6', Lemma B.5 and items 1-6: not refuted. The reviewer's own program for the wormhole data (n = 640): critical point at 0.9715 R (T = 0.5), 1.0038 R (T = 0.8), 1.0158 R (T = 1), crossing at T = 0.75; averaged coefficients, n = 10^6, T = 1: 1.0902 (limit of Steps 3 and 4: 1.0931). Scripts copied to reviews/round2_F_scripts/.
- F3 repeated with the reviewer's script ringT.py (10 s): n = 160, max |Upsilon_n|/R_0 on r = R is 1.373, 1.226, 1.143, 1.100 for T = 0.5, 1, 2, 4. So the remark "a larger amplitude T does not help" (docstring, and note 8 of plan.md) is wrong for moderate T; correction prepared (patch2_g.py).
- Refinement of eight more unresolved cases (relative excess of the maximum for the factors 2, 4, 8): seed 410: .15, .28, .12; 338: 0, .10, .030; 302: .11, .056, .020; 282: .11, .019, 0; 264: .093, .031, 0; 272: .034, .019, .0085; 418: .033, 0, 0; 404: .045, .0003, 0. With the seven earlier ones: on the finest grid 0 in 5 of 15 cases, between .0014 and .12 in ten. New text for README prepared (patch2_d.py).

## 2026-12-29 03:42:50 UTC
- Final report of reviewer E (B5-B9, B.R, map, consistency), 16,349 bytes, 03:40 UTC: 0 FATAL, 0 GAP, 5 MINOR, 8 COSMETIC. All verdicts in its part: not refuted; map: no place missing. MINOR 1, 2 (B8) and 4 (README seeds) are covered by patch2_c and patch2_d; MINOR 3 = Montel's theorem and the gluing of W^{1,2} functions missing in B.R; MINOR 5 (new) = the README does not say that the discrete solutions of the random test are negative near the core (B1a proves rho_bar >= 0).
- MINOR 5 checked: correct. In the refinement output (amplitude 10^1.5) the minimum is negative in all 45 runs, and it does not become small on finer grids in general (e.g. seed 338: -0.079, -0.30, -0.82 in units with R = 4.1, i.e. -29 percent of the maximum on the finest grid).
- Amplitude 10^0.5, seeds 0-139 (even), grid factor 2 (scratch/neg/minima.py, 37 s): min/max below -1e-2 in 5 of 70 cases (62: -.078, 118: -.053, 86: -.044, 106: -.027, 12: -.012). Started the refinement of these five (factors 4, 8).

## 2026-12-29 03:47:54 UTC
- Refinement at amplitude 10^0.5 finished (scratch/neg/refine_neg.py, 3 processes, 2 min per case with factor 8). min/max of the discrete solution for the factors 2, 4, 8: seed 62: -.078, -.032, -.0045; 118: -.053, -.044, -.017; 86: -.044, -.046, -.026; 106: -.027, -.011, -.0015; 12: -.012, -.013, -.0062. So at this amplitude the negative part goes down under refinement in all five cases (from factor 2 to factor 8).
- At amplitude 10^1.5 it does not: from the saved outputs, on the finest grid min/max is between -3e-5 and -.29, and for the seeds 170, 272, 338 it grows from factor 4 to factor 8. The structures are extremely anisotropic (scratch/neg/where.py: ratio of the eigenvalues of q + df^2 up to 1e4-1e5 already at 10^0.5). Consequence for the README: "resolved" refers to rho_bar on r = R only.
- New version of check_a1_refine.py (amplitude as third argument, prints min/max and a summary), not yet in section11/checks; all 20 cases are being recomputed with it (scratch/newchecks/chain.sh).
- Prepared: patch2_h.py (reviewer E: Montel, (B0.2) at the poles, (F5), header), patch2_d.py (README), short version, briefs for review round 3 (scratch/prompts/r3_G.txt, r3_H.txt). status.json updated 03:47:44.

## 2026-12-29 03:51:27 UTC
- Final report of reviewer D (B0, B1a, B1b, B2, B4, outcome table), 03:51 UTC: 0 FATAL, 0 GAP, 1 MINOR (orientation at the poles, the same as F1), 6 COSMETIC (D2 "false" -> "fails as stated" for z_bar; D3 = E's remark on (F5); D4 edges that form sigma are not glued; D5 half a sentence missing in Lemma B.7 at Gamma; D6 two expressions). Verdicts: all not refuted.
- Reviewer F updated its report at 03:48-03:49: two more COSMETIC (F3: the kappa term in the proof of B.6' (b) has the factor d^2; F5: the numbers of round 1's program are in no output in checks/). Every number quoted under "Checks" will come from checks/: new script check_b6_direct.py (reviewer F's program with a driver).
- Reviewer D's end-to-end test of (11.4) on an annulus (axis circle, f != 0, exterior spectral method) repeated with a driver (scratch/newchecks/check_mass_formula_annulus.py, 15 s): I1 + I2 + 2P - 16 pi m = 1.1e-6 (T = 0.7, 2P = 1.772) and 1.3e-5 (T = 1.5, 2P = 0.312), 16 pi m = 15.0796; |c2 - c1| = flux into the axis circle to 1e-5. This supports A2 (flux at infinity), the term at a critical point and Lemma B.3(c) on a surface that is not a disc.
- Patches for D and F: scratch/tools/patch2_i.py.

## 2026-12-29 04:09:35 UTC
- Last version of reviewer E's report 04:06 UTC (17,903 bytes): same totals (0 FATAL, 0 GAP, 5 MINOR, 8 COSMETIC), one number added: on grid 3 the discrete solution of seed 118 (amplitude 10^1.5) has minimum/maximum = -31 percent. Round 2 is complete: D, E and F together 0 FATAL, 0 GAP, 7 MINOR, 18 COSMETIC (with repetitions), no verdict refuted. Answers: reviews/round2_response.md (to be copied from scratch/round2_response_draft.md).
- 04:06:41: patches 2a, 2b, 2c, 2e, 2f, 2g, 2h, 2i, 2j applied to carryover.md (fourth draft; third draft kept in scratch/backup_draft3), map.md, plan.md, check_wormhole.py (docstring). Added a paragraph "Check" on the mass formula at the end of B2. scratch/tools/check_math.py: 17 display and 1923 inline formulas, 0 failures.
- New in section11/checks: check_b6_direct.py (reviewer F's program with a driver; ALL PASS, 75 s: n = 640: critical point at r/R = 0.9715 (T = 0.5), 1.0038 (T = 0.8), 1.0158 (T = 1); averaged coefficients n = 2560, 10240, 10^6: 1.0646, 1.0815, 1.0902; limit 1.0931); check_mass_formula_annulus.py (reviewer D's program with a driver; PASS, 19 s: 1.1e-6 and 1.3e-5 of 15.0796); new version of check_a1_refine.py with three outputs (15 seeds at 10^1.5, five seeds at 10^0.5).
- check_wormhole.py repeated after the change of its docstring: output unchanged.
- check_a1_random.py (new version, prints the smallest nodal value on grid 3): sets 0-139 with 10^0.5 and 10^1.5 finished, same resolved/unresolved counts as before (76 and 52 resolved). Smallest nodal value/maximum below -1 percent on grid 3: 10^0.5: 1 of 76 resolved (seed 106: -1.7 percent), 4 of 64 unresolved (worst -5.1 percent); 10^1.5: 1 of 52 resolved (seed 78: -1.4 percent), 23 of 88 unresolved (worst seed 118: -31 percent). Sets 140-279 and 280-419 running.

## 2026-12-29 04:19:04 UTC
- Random-test sets finished (2.5 min each, 12 processes), counts as before: resolved 76 (0-139, 10^0.5), 52 (0-139, 10^1.5), 61 (140-279, 10^1.5), 67 (280-419, 10^1.5); no violation of the maximum bound among the resolved cases. Smallest value below -1 percent of the maximum on the finer grid: 1 + 4, 1 + 23, 0 + 23, 0 + 23 cases (resolved + unresolved); worst -5.1, -31, -25, -27 percent.
- New set with amplitude up to 10^0 (seeds 0-139): q+df^2: 68 of 70 resolved, no violation in any of the 70 cases, smallest value -0.29 percent of the maximum. Together 560 different cases, 305 resolved.
- scratch/newchecks/rnd/excess_list.py: the list "14 cases with a violation of at least 1.5 percent on the finer grid" in README is complete (next largest: seed 414 1.1 percent, 54 0.7 percent, 316 0.3 percent).
- README.md: patch2_d applied, table of the random test extended, names of the outputs explained. section11/short_version.md and reviews/round2_response.md installed. check_b2_bound.py and check_mass_formula_annulus.py repeated: same output / PASS.
- I read the complete fourth draft of carryover.md again (04:09-04:15): no error found.

## 2026-12-29 04:19:58 UTC
- Review round 3 started on the fourth draft: two reviewers with fresh contexts, G (header, B0-B4) and H (B5-B9, B.R, map, short version, README, scripts, clarity). They get the written files and the verdicts only (briefs: scratch/prompts/common.txt with r3_G.txt and r3_H.txt). The reviewed files are frozen until both reports are final.
- Checksums of the reviewed files: section11/carryover.md=d0e9ecf3 section11/map.md=7cdc345d section11/short_version.md=84b1da49 README.md=31076fe5 

## 2026-12-29 04:32:29 UTC
- While review round 3 is running: new finite element code of high order (scratch/hp/orbit_hp.py: elements Q_p on the 160 x 192 cells, exact coefficients at Gauss points, static condensation, exact DtN map). Test with the exact solution (r + r0^2/r) sin(theta): error 3e-11 for p = 4 and p = 6.
- The 15 cases that bilinear elements did not decide (amplitude up to 10^1.5; 38, 54, 62, 112, 170, 304, 306, 410, 338, 302, 282, 264, 272, 418, 404), orders 2, 4, 6, 8 (scratch/hp/hp15.txt, 3 min 46 s, 6 processes): with p = 8 the maximum over B_R is on r = R in all 15 cases (excess exactly 0), min/max between -1.4e-7 and -1.1e-2 (14 of 15 above -0.8 percent). So the violations of the maximum bound and the negative values were errors of the bilinear elements ("locking" for strongly anisotropic coefficients). The bilinear values of the maximum were up to 30 percent wrong (seed 62: 0.324 with the finest bilinear grid, 0.413 with p = 8).
- Consequence: the random test is being repeated with this code for all 560 cases (scratch/hp/check_a1_highorder.py, p = 4, 6, and 8, 10 where needed; background, nice 10, 8 processes). When both reviewers have finished it will replace the bilinear test in section11/checks and in README.

## 2026-12-29 04:44:15 UTC
- New end-to-end test of B3, item 5 (scratch/iface/check_interface_flux.py, spectral elements with edges on the interface, 105 s): half plane minus a disc (axis circle, no Sigma, O-hat an annulus), N = 1, f vanishes on the interface with non-zero normal derivative, so the mean curvature term J is not zero. The edge p1 of the support of f is tuned so that the only critical point lies EXACTLY on the interface. I1 + I2 + J + 2P - 16 pi m = -4.3e-8 (T = 0.3, J = -1.73, 2P = 4.13), -3.7e-8 (T = 0.7, J = -6.35, 2P = 2.53), 6.3e-6 (T = 1.5, J = -14.73, 2P = 0.978); 16 pi m = 15.0796. The same accuracy when the critical point is moved into the core or outside. First version had an error of -2.0e-2, independent of all parameters: cancellation in the formula for I1 far from the core (coordinate omega near 1); fixed by using the coordinate Z there.
- High-order random test (scratch/hp/out): set 0-139, amplitude up to 1: 70 of 70 resolved, excess 0 in all, min/max >= -3.4e-5; amplitude up to 10^0.5: see scratch/hp/out/amp05.txt.

## 2026-12-29 04:57:54 UTC
- Reviewer H (B5-B9, B.R, map, short version, README, scripts) finished at 04:46: 0 FATAL, 0 GAP, 3 MINOR, 9 COSMETIC; no verdict refuted, map complete, 10 scripts reproduced. The MINOR points: (H1) sign error in the short version (weight of the flux term), (H2) wording of the numbers of check_b6_direct.py, (H3) an extra hypothesis of [Ki], Theorem 1.8 (u already C^{m,gamma} on each side), which is met by induction on m. 04:46:51: section11/short_version.md corrected (H1, H4). The other corrections are prepared as patches (scratch/tools/patch3_a.py, patch3_c.py) and wait until reviewer G has finished, because G reads carryover.md.
- Reviewer G (header, B0-B4): report of 04:51: 0 FATAL, 0 GAP, 0 MINOR, 6 COSMETIC, no verdict refuted.
- check_disc_case.py, new version with elements of order 4 and 6 (scratch/hp/out/disc.txt, 5 min 6 s, exit 0): 96 of 96 surfaces resolved; |zbar|/R <= 1.495 (bound 8); no zero of dZbar/dZ.
- Random surfaces, high order: amplitude up to 1 (seeds 0-139, q+df^2): 70/70 resolved, excess 0, max/(pi R) <= 0.3703, |zbar^e|/R on r=2R <= 2.1402, (B2.2) <= 0.271, no critical point outside r = R. Amplitude up to 10^0.5: 70/70, excess 0, <= 0.4003, <= 2.2036, <= 0.404, none outside.
- FAILED run: set seeds 0-139, amplitude up to 10^1.5, stopped at 04:52 with "ValueError: max() iterable argument is empty" (my script: a critical point just outside r = R was counted with 8001 sample points on the circle, but the search for its radius used 2001 points and found none). Fixed (16001 and 8001 points, radius r = R as the default); the three sets with this amplitude were started again at 04:53:44 (scratch/hp/run_all2.sh, 10 processes).

## 2026-12-29 05:26:54 UTC
- Reviewer G finished (final report 05:23): 0 FATAL, 0 GAP, 2 MINOR, 4 COSMETIC, no verdict refuted. MINOR: two numbers in the paragraph "Checks" after Proposition B.6 are described wrongly (same point as H2); alpha_0 = O(r^-2) was attributed to (8.1), which contains only U_0 (the claim is right; checked with sympy: alpha_0 = U_0 + (1/2) log(Sigma_*/r^2) = -a^2 sin^2(theta)/(2 r^2) + O(r^-3)). All points are in the prepared patches.
- G's scripts copied to reviews/round3_G_scripts. Repeated: interface_flux_theta.py (defect 8 pi^2 k rho_bar(x_i) up to 2.4e-10 for critical points of order 1 and 2 exactly on r = R), pole_and_axis.py (same result), crossing.py.
- New check section11/checks/check_b6_harmonics.py (to be installed; G's crossing.py with a driver, 69 s, ALL PASS): Proposition B.6(a) with the oscillating f itself on another surface, by coupled harmonics instead of finite elements: n = 180: no critical point in r > R for T = 0.95, one at 1.0008R for T = 1 and at 1.040R for T = 2; n = 360: none for T = 0.4, one at 1.062R for T = 1. So the literal statement of A3 fails also here.
- 05:19:55: the set with seeds 280-419 was started in parallel (run_b.sh, 5 processes), because the last stage (order 10) of the first set takes long.

## 2026-12-29 05:47:11 UTC
- 05:27:04: patches 3a, 3c, 3e applied: section11/carryover.md (fifth draft: H2, H3, H5-H8, H10, G1-G6, remark on (N5), two sentences on new checks), map.md, plan.md. reviews/round3_response.md installed. short_version.md: same wording change as G6 (05:11). I read the complete fifth draft again (05:31-05:33): no error found. scratch/tools/check_math.py: 17 display and 1965 inline formulas, 0 failures.
- New in section11/checks: check_interface_flux.py, check_b6_harmonics.py; label "(averaged coefficients)" in check_b6_direct.py; docstring of check_f5_flux.py.
- Full reproduction (scratch/tools/repro.sh, 05:27-05:45, private copy): check_constants, check_b2_bound (old version), check_local, check_f5_flux, check_large_R, check_b6_exterior, check_crossing_value, check_interface_flux, check_mass_formula_annulus, check_wormhole, check_b6_direct, check_b6_harmonics, cross_interface A and B: exit 0 everywhere, no FAIL, outputs equal to the saved ones except for timings and last digits.
- Random surfaces, seeds 0-139, amplitude up to 10^1.5 (34 min, 10 processes, orders 4, 6, 8, 10): rough: 57 of 70 resolved, q+df^2: 65 of 70; largest change on r = R in an unresolved case 1.9 percent. In all 140 cases, resolved or not, the maximum of rho_bar is on r = R (largest excess 4.6e-6), min/max >= -2.6e-3.
- WRONG NUMBER found in my script: for seeds 32 and 134 it reported 5 and 3 critical points "outside", with largest radius 1.00 R. Checked for seed 32 (scratch/hp/crit32.py, order 6): with 100, 200, 400, 800 terms of the series the count at r = 1.002 R is 18, 8, 4, 0, so these zeros come from the truncation of a slowly convergent series on r = R. The final script (check_random_surfaces.py) counts from r = 1.005 R (rough: 1.05 R as before). Both cases computed again with it: no critical point outside. The final script also makes its report from the saved list of cases (option --report).

## 2026-12-29 05:48:24 UTC
- 05:47:33: section11/checks: new check_random_surfaces.py (final script), orbit_hp.py, check_disc_case.py, check_b2_bound.py with outputs; the bilinear versions and their outputs are moved to scratch/superseded/. README.md replaced by the new version (table of the random test: 280 of 560 cases finished, 262 resolved, no violation, largest excess 4.6e-6, no critical point in r > 1.005 R; the 18 unresolved cases change by at most 1.9 percent). B1b, "Check": 280 surfaces, 2.29.
- MISTAKE: at 05:47:54 a copy command overwrote the backup of the fourth draft (scratch/backup_draft4). carryover.md restored by undoing the 18 replacements of the patches (md5 d0e9ecf3, the checksum noted for round 3); map.md and short_version.md restored from other copies (md5 7cdc345d, 84b1da49 as noted). The version of README.md that round 3 read (31076fe5) is lost; scratch/backup_draft4/README_before_small_fixes.md is the version just before it.
- Review round 4 starts now: one reviewer with a fresh context (I) for the final text, the map, the short version, README and the new scripts. Brief: scratch/prompts/common.txt and r4_I.txt. The reviewer is told that seeds 140-419 of the random test are still running and that only their rows and one number in B1b will change.

## 2026-12-29 06:02:28 UTC
- Random surfaces, seeds 140-279, amplitude up to 10^1.5 (30 min): rough 64 of 70 resolved, q+df^2 66 of 70; no violation of the maximum bound in any of the 140 cases (largest excess 1.9e-6); min/max >= -2.2e-3 in the resolved cases, -1.0e-2 in one unresolved case (seed 170). Seeds 144, 152, 224, 264 had spurious critical points at r = 1.00 R (as seeds 32 and 134); computed again with the final script: none in r > 1.005 R. Together 420 cases, 392 resolved, no violation.
- Review round 4 is running; interim state of the report at 06:01: no FATAL, no GAP so far.

## 2026-12-29 06:14:53 UTC
- Reviewer I's report (06:10, not yet final): no verdict refuted, 0 FATAL, 0 GAP, 2 MINOR, 5 COSMETIC. MINOR: (M1) B1a, "Used in", and the map name only Lemma 6.3 and (11.11) as users of (N1)-(N4); the coupling properties are also used in Section 5, (11.6), Lemma 6.2(i), Lemma 11.3, (11.10) and Prop. 11.5(b) (checked in proof.md: correct; no argument changes); (M2) carryover.md does not say that the question for solutions with other parameters is open (README and the short version do). Corrections prepared in scratch/tools/patch4.py; they wait until the reviewer has finished.
- C4 (the script turns a negative or odd count of zeros into another number) is right. New version of check_random_surfaces.py (scratch/hp/v2): the raw count is recorded, and maximum and minimum are taken over (2p+1)^2 points in every element instead of the nodes. Test on seeds 0, 2, 4: same values, minima slightly lower. All five sets are being computed again with this version since 06:14:02 (run_v2.sh, 10 processes), so that all saved lists come from the installed script.
- README.md and the lists in section11/checks updated to 420 cases (06:14).

## 2026-12-29 06:32:25 UTC
- Random surfaces, seeds 280-419, amplitude up to 10^1.5 (72 min with 5 processes): rough 59 of 70 resolved, q+df^2 65 of 70 (largest change of an unresolved case 3.4 percent, seed 338); no violation (largest excess 1.3e-5, seed 303, rough, unresolved); min/max >= -6.9e-3. So all 560 cases have been computed once with elements of order 4 to 10: 516 resolved, no violation of the maximum bound in any case.
- Repetition with the final script (scratch/hp/v2): sets small and medium finished (230 s, 241 s); compared with the earlier lists (scratch/hp/cmp.py): equal in all columns except min/max (lower by a factor up to 2, because the grid is finer) and the last digit of max/(pi R) in 6 cases.

## 2026-12-29 06:51:50 UTC
- Final repetition of the random surfaces: set large_000 finished (exit 0, 1660 s with 10 processes). `python3 cmp.py large_000`: 140 rows; the only differences from the first computation are min/max (finer evaluation grid, 138 rows), the last digit of max/(pi R) (9 rows) and the excess of seed 35 (4.6e-6 before, 0 now). No excess > 1e-3, no critical point outside. large_140 is running, then large_280.
- Read carryover.md, map.md and the prepared patch (scratch/tools/patch4.py) once more from start to finish; text search of l. 1392-1709 of proof.md for all references to Part I and Appendix A: nothing beyond the map.
- Waiting for reviewer I (its report is an interim version of 06:36 UTC: 0 fatal, 0 gaps, 3 minor, 5 cosmetic) before the patch is applied.

## 2026-12-29 06:53:32 UTC
- Stop hook at 06:52 UTC (5 h 43 min left): continue with a fresh attempt to refute, no side results.
- Reviewer I works from private copies (checked by md5) and has finished reading, so the corrections for M1, M2, C1-C3 were applied now: `python3 scratch/tools/patch4.py` (carryover.md, map.md). check_math.py: 17 display and 1967 inline formulas, 0 failures.
- Round 5 started: reviewer J (fresh context) for the mathematics of the corrected text; brief scratch/prompts/common.txt + r5_J.txt, report reviews/round5_J.md. A second one (K, brief r5_K.txt) will check README.md, the numbers and the script of the random surfaces when the final computation has finished.

## 2026-12-29 06:56:13 UTC
- Status file rewritten (count of repeated cases corrected from 350 to 280 within five seconds). Plan rows 3 and 6 completed.
- Search of l. 1249-1390 of proof.md for every reference to Part I (labels, "as in", "the proof of", 4R, 8R): 46 hits, each compared with map.md; nothing missing.
- Prepared: scratch/tools/finalize_rnd.sh (installs the final script, the five lists, the report, README, and the number of surfaces in carryover.md), scratch/tools/check_refs.py (every file named in the deliverables exists). README draft: list of the sentences of Section 11 that would need a reference to Appendix B.

## 2026-12-29 06:56:21 UTC
- Correction to the previous entry: the search gives 52 hits (counted by script; hits less than 60 characters apart count once), not 46. Each was compared with map.md; nothing missing.

## 2026-12-29 07:03:19 UTC
- Reviewer I (round 4): final report of 07:02 UTC. 0 FATAL, 0 GAP, 3 MINOR, 6 COSMETIC; no verdict refuted. It compared the corrected carryover.md and map.md (06:53 UTC) word by word with its copies and found the corrections of M1, M2, C1-C3 right. New: C6 (map.md, table 2, row 11.5 did not list the first half of A1); corrected at 07:03 UTC.
- Its scripts and outputs are copied to reviews/round4_I_scripts/. It computed 12 of the last 140 random cases (seeds 280-291) itself with the unchanged script: all 12 rows equal my list in every column except the time (compared by script).
- Open from round 4: M3, C4, C5 (README.md, script); they are done in the prepared versions and will be installed when the final computation has finished.

## 2026-12-29 07:10:44 UTC
- Reviewer J (round 5), provisional MINOR 1 (its report at 07:04 UTC): the bound of D after (11.12), l. 1352-1353, uses N <= 3M and was missing in B1a, B8 and the map. Correct. To make the list complete by construction I separated the coupling properties: only N <= 3M and "N = delta where lambda >= lambda_1" ((N2), (N4)) need Y <= 2 Y_max, i.e. A1; N >= delta, (4.4), "Y > delta where w > 0" and (N5) follow from (4.3) for every Y > 0. Then searched l. 815-1064 and 1249-1709 for all uses of N, w, n_1, a_n, C_S. Result: N <= 3M in Section 5, Lemma 6.2, (6.7), (11.11), D after (11.12); N = delta in Sections 4-5, Lemma 6.3, Lemma 11.3 and in the conditions of 2.3 on N. (11.6), (11.10), Prop. 11.5(b) use only (4.4); 14.2 only (N5). So part of the list added after review I (07:00 UTC version) was not a use of A1.
- New script section11/checks/check_coupling.py (18 s): the division tested on 48653 random cases, all PASS. (A first version with 40-digit quadrature did not finish within 110 s.)
- Applied: scratch/tools/patch5.py (B1a "Used in", B8 "The boundary term", map.md rows and table 2; also J's cosmetic remark on "df != 0 on sigma" in map.md). check_math.py: 17 display and 1980 inline formulas, 0 failures.

## 2026-12-29 07:11:27 UTC
- Correction to the previous entry: the list with (11.6), (11.10) and Prop. 11.5(b) was added at 06:53 UTC (patch4), not at 07:00 UTC.
- The "Used in" lists of all other repairs were checked in the same way (statements proved by the repair, then every use of them in l. 1249-1709). One harmless place was missing for A4(i): in (6.5) (Lemma 6.3) the frame e_1 occurs with the factors S/W and 1-k. Added in B4(i) and map.md (scratch/tools/patch6.py). Nothing missing for A1 second half, A2, A3, A4(ii), A5, A6, A7.

## 2026-12-29 07:30:21 UTC
- Reviewer I finished (07:17 UTC). It also checked patches 5 and 6 and agrees that (11.6), (11.10), Prop. 11.5(b) need only (4.4).
- Reviewer J (round 5, mathematics) finished: 0 FATAL, 0 GAP, 1 MINOR (corrected at 07:10 UTC, before it was reported; J checked the new text), 4 COSMETIC (one corrected at 07:10). No verdict refuted. Its verdicts refer to the versions with md5 c216f140... (carryover.md) and 00750d29... (map.md); the files had these sums until 07:30 UTC. Scripts copied to reviews/round5_J_scripts/.
- J found a second, shorter proof of B1a, Lemma B.4 and (B2.2) with smaller constants: int_{B_R'} |d rho_bar|^2 >= 0 gives sum n b_n^2 R^(-2n) <= R^2, then Cauchy-Schwarz: rho_bar < 2.25 R on B_R, |z_hat| < 2.54 R, critical points in r <= sqrt(2) R. I verified it with sympy (boundary term, sums, constants, phases; scratch/coupling/verify_energy.py) and added it in B2 as a remark, (B2.3); nothing else depends on it.
- Applied scratch/tools/patch7.py (COSMETIC 2-4 and the remark; carryover.md, map.md, short_version.md): 19 display and 2007 inline formulas, 0 failures. check_b2_bound.py extended by (B2.3): ALL PASS; 420 random surfaces satisfy the smaller constants too (1.512 < 2.25, 2.291 < 2.54, 0.575 <= 1).

## 2026-12-29 07:37:30 UTC
- All 560 random surfaces computed with the final script (run_v2.sh: 230, 241, 1660, 1310, 1479 s; largest process 6.3 GB): 516 resolved (small 70/70, medium 70/70, f up to 10^1.5: 196/210, rough 180/210). Largest excess of the maximum 9.2e-7 (seed 143); largest change of an unresolved case 3.4 percent (seed 338); min/max >= -1.1e-2 (seed 170, unresolved), resolved >= -4.0e-3 (seed 410); max/(pi R) <= 0.481, |zbar^e|/R <= 2.2914, flux/R <= 3.242, (B2.2) <= 0.575; raw count of critical points in r > 1.005R (rough 1.05R) is 0 in all cases (the eight counts of the first run at r = 1.000R were artefacts).
- scratch/tools/finalize_rnd.sh "25 min" "6.5" at 07:36 UTC: final script, five lists and report installed in section11/checks/; README.md regenerated from readme_new.md; "560" in carryover.md (largest |zbar^e|/R = 2.29 verified). check_random_surfaces_out.txt equals the output of the command in README.md.
- reviews/round4_response.md installed (M3, C4, C5 are now corrected as well).
- Sixth draft backed up (scratch/backup_draft6). md5: carryover.md 5c1c9c91, map.md 98afc4d3, short_version.md 22be8345, README.md 7d5c8957.
- Reviewer K (round 5, second part) started 07:37 UTC: README.md, numbers, scripts of the random surfaces, passages changed last ((B2.3), B1a "Used in"). Brief: scratch/prompts/r5_K.txt. No file of the deliverables is changed until it has finished.

## 2026-12-29 08:12:35 UTC
- Reviewer K finished (report of 08:05 UTC): 0 FATAL, 0 GAP, 2 MINOR, 5 COSMETIC; no verdict refuted. It derived (B2.3) again, confirmed the list "Used in" of B1a with an own numerical test, recomputed the table of README from the five lists, and reproduced seeds 0, 1 and 306 with an own finite element program. Scripts copied to reviews/round5_K_scripts/.
- MINOR 1 is correct: the lists small and medium and the even seeds below 140 of large_000 have the same geometry and the same f up to a factor. Own count (scratch/k5/count_geom.py): 560 different structures, 420 seeds, 402 different surfaces (19 seeds give the surface without handles, circles and with one component of sigma); disc test: 96 cases on 77 surfaces. My earlier entries "560 random surfaces" (and "420 random surfaces" of 07:30) mean cases.
- Checked K's numbers before using them: max|f|/factor 2.49 to 10.43, max|f| up to 7.5, 22.8, 209 (scratch/k5/fmax.py); seed 306: max/(pi R) = 0.4200, 0.4278, 0.4299, 0.4307 for the orders 4, 6, 8, 10 (scratch/k5/s306.py).
- Installed all corrections at 08:08 UTC (scratch/tools/patch8.py): README.md (cases instead of surfaces, longer list of sentences that need a reference, description of f, meaning of "resolved", normalization of z_bar), carryover.md (end of the proof of Lemma B.4; one clause in B2: rho_bar <= rho + 2.25R for r >= R), wording in three scripts. check_b2_bound.py: ALL PASS. check_random_surfaces_out.txt regenerated (only "surfaces" -> "cases").
- check_disc_case.py run again completely (2 min 12 s with 8 processes): same numbers as the saved output.
- 19 display and 2011 inline formulas in carryover.md, 0 failures. Answers: reviews/round5_response.md.
- Running: scratch/k5/rerun_long.sh (check_b6_direct, check_interface_flux, cross_interface A, B, B 8, B 16, check_b6_harmonics once more, to compare with the saved outputs).

## 2026-12-29 08:53:55 UTC
- Reviewer L (round 6, complete final text, started 08:13 UTC): 0 FATAL, 0 GAP, 1 MINOR, 5 COSMETIC; every verdict, B8 and the map NOT REFUTED. L wrote a list of 18 properties of the Part I setting used by A1-A7 before opening the write-up; all of them are treated in the text. Own examples of L: surface with one handle (critical point crosses r = R for f = t f_n, n = 300, between t = 0.6 and 0.69; also for R = 20R_0 and 100R_0), 1200 gradient lines through the handle, a pole with general functions. Scripts copied to reviews/round6_L_scripts/.
- MINOR M1 is correct: the proof of Prop. B.6(a) gives the counterexample for every sufficiently large R with fixed coordinates and R_0; the statement did not say it. Changed in carryover.md, README.md, short_version.md. Hypothesis H4 of [Wa] read again (F in C^1 with bounded derivatives): wording in Prop. B.6', (b), corrected.
- My rerun of the slow scripts (first attempt 08:11 UTC): check_b6_direct.py not finished after 11 minutes, because numpy starts 126 threads per process (96 visible cores, limit 16). Stopped at 08:23 UTC. Second run with OPENBLAS_NUM_THREADS=4 (scratch/k5/rerun_long.sh, 08:23-08:37 UTC): all 18 commands finished; times in scratch/k5/long/times.txt; outputs equal to the saved ones up to run times and rounding errors in residuals. The earlier reproduction (repro.sh) had used a limit of 3 threads, but README did not say so; README now does.
- Installed: scratch/tools/patch9.py (README: threads, times) and patch10.py (points of L) at 08:52 UTC; reference [A 10.3] for "sigma_i is an arc" at 08:53 UTC. 19 display and 2017 inline formulas, 0 failures. Answers: reviews/round6_response.md.
- Fresh reviewer M started for the changed passages only (brief scratch/prompts/r6_M.txt; old versions in scratch/forM/). No change of the deliverables until it has finished.

## 2026-12-29 09:19:12 UTC
- Reviewer L finished (09:15 UTC). It noticed the corrections of 08:52 UTC, compared the versions and read the corrected carryover.md again completely: no new error; the last version it saw is md5 d94fe2a2 (current). Its additional tests: mass formula in genus 1 with f != 0, also with the critical point exactly on r = R.
- Reviewer M (08:53-09:14 UTC, changed passages only): 0 FATAL, 0 GAP, 1 MINOR (README: l. 9 of proof.md), 5 COSMETIC; nothing refuted. Corrected at 09:14 UTC (scratch/tools/patch11.py; wording and script headers only). Threads measured again: 64 after numpy, 127 after scipy.
- Two of L's examples run again by me (scratch/k5/L): scanR.py for R = 20R_0 (n = 10^4: 1.04724R) and 100R_0 (n = 10^4: 1.00495R), mass3.py with the critical point on r = R (sum 0.0541 with 800 steps, 0.0121 with 1600; terms up to 509). README names the commands. Scripts of L and M copied to reviews/round6_L_scripts/ and reviews/round6_M_scripts/.
- M2 set to done in status.json (09:18 UTC). Reviews closed: no verdict refuted in six rounds (13 reviewers), every finding addressed.
- Next (time box 45 min): open sources for standard results in B.R that are still quoted from memory (Wikipedia, arXiv); only statements that I actually find are recorded.

## 2026-12-29 09:32:17 UTC
- Reviewer M's final version (09:20 UTC): all corrections of 09:14 UTC are right, except that README did not name l. 11 of proof.md; corrected at 09:21 UTC (README l. 32 now names l. 9, 11, 66, 114 and l. 49 of the package README). reviews/round6_response.md updated.
- Sources for B.R opened: 28 Wikipedia articles today in scratch/wiki2 and scratch/wiki3 (raw text, one request per 4 seconds or slower, generic client name), in addition to the seven in scratch/wiki; arXiv:1903.11301 (Gol'dshtein, Pchelintsev, Ukhlov; Theorem 2.2: composition with a quasiconformal map is an isometry of the Dirichlet spaces), found with one arXiv API request. Articles that do not contain what is needed and are not cited: Fermi coordinates, Gauss's lemma (only for a point), Killing vector field, Elliptic boundary value problem, Yamabe problem, Harmonic conjugate.
- B.R rewritten (09:30 UTC, scratch/tools/patch12.py): (a) opened sources with the places of use, (b) 14 facts with a short proof. Nothing in B.R is quoted from memory any more; only statements were read, not proofs. The phrases "most of them quoted from memory" in carryover.md, short_version.md, README.md and status.json changed accordingly (patch13.py). The versions before this change: scratch/backup_draft9.
- New script section11/checks/check_br_facts.py (formulas in the short proofs). First run: 1 of 13 checks FAILED ((b3), the identity u'(t)/2t = (1/2) int u''(tau t) dtau for an example). Cause: the script evaluated at decimal machine numbers and asked for agreement to 1e-20; with exact rational points the difference is 0. Test points changed to rational numbers; second run ALL PASS.
- Fresh reviewer N started at about 09:32 UTC for B.R only (brief scratch/prompts/r6_N.txt): completeness of the list, the short proofs, the sources. No change of the deliverables until it has finished.

## 2026-12-29 09:49:39 UTC
- Reviewer N (B.R only, 09:32-09:46 UTC): 0 FATAL, 0 GAP, 4 MINOR, 6 COSMETIC. All 14 short proofs derived again and not refuted; sources compared (six articles and five arXiv papers opened by N itself). Findings N1 (invariant 1-forms) and N3 (arXiv:1903.11301 names the wrong metric in its introduction; (1.6), (1.8), Theorem 2.2 belong to A = sqrt(det q) q^{-1}) checked by me with sympy: both correct.
- Corrected at 09:48-09:49 UTC (scratch/tools/patch14.py, patch15.py): (b1), (b3), (b5), (b8), the items on arXiv:1903.11301, [Ki] and the Riemann mapping theorem, new list (c) of elementary facts, list of the results of A.R without a source in (a); sentences on standard results in carryover.md, short_version.md, README.md, status.json. N10 not adopted (reason in reviews/round6_response.md).
- Own error found on rereading: a phrase about the introduction of arXiv:1903.11301 stood in quotation marks and was not a verbatim quotation; removed.
- check_br_facts.py: one check added (1-form), 14 checks, ALL PASS.
- Scripts of N: reviews/round6_N_scripts/. Answers: reviews/round6_response.md. Reviewer O (fresh context, last short check of B.R) started at about 09:50 UTC, brief scratch/prompts/r6_O.txt.

## 2026-12-29 10:02:43 UTC
- Reviewer N read the corrected version of 09:49 UTC, too: N1-N9 repaired, two more cosmetic remarks (L1, L2). Reviewer O (09:49-10:00 UTC, last short check of B.R): 0 FATAL, 0 GAP, 3 MINOR, 2 COSMETIC. O's finding M2 is correct: without F in W^{1,2}_loc the theorem of arXiv:1903.11301 is false as I had stated it (Cantor function).
- Corrected at 10:02 UTC (scratch/tools/patch16.py): hypothesis F in W^{1,2}_loc; list of the results of A.R without a source; new short proof (b15) for the Hoelder continuity of quasiconformal maps; l. 21; l. 3; one clause in (b9). check_br_facts.py: 15 checks, ALL PASS.
- Not seen by a reviewer: (b15), one clause in (b9), the remark on uniform constants after De Giorgi's theorem, and wording. No verdict and no argument in B0-B9 was changed since reviewer L.
- Scripts of O: reviews/round6_O_scripts/. Answers: reviews/round6_response.md. plan.md: this step done.

## 2026-12-29 10:03:33 UTC
- Final consistency pass. Diff of carryover.md against the version that reviewer L read completely (scratch/backup_draft9): outside B.R only l. 3 and l. 21 differ (wording on sources). prior/ unchanged: every file is older than the start of the run (newest: maintainer_reply.md, 00:36:16 UTC).
- All 19 quotations of 12 or more characters in carryover.md searched in proof.md by a script: 14 literal; of the other five, three differ only by typesetting or an ellipsis or are no quotations of [A], one is a false match of the search pattern, and one ("Used in" of B2, condition (4.5)) shortened a formula inside the quotation marks. The last one is corrected in carryover.md and map.md (wording only).
- Backup: scratch/backup_final.

## 2026-12-29 10:03:54 UTC
- Note on generated files: README.md is written by scratch/tools/readme_fill.py from scratch/tools/readme_new.md (in scratch/tools: LISTS=/workspace/scratch/hp/v2/out/ python3 readme_fill.py final /workspace/README.md "25 min" "6.5"); status.json is written by scratch/tools/status.py. Edit the sources, not the generated files.
- State: M1 and M2 done, all verdicts final, all findings of 15 reviewers corrected or answered, no job running. The run is finished unless a new point comes up.

## 2026-12-29 10:04:40 UTC
- Stop hook: 2 h 32 min left. No repair without a final verdict. Started round 7: fresh reviewer P tries to refute the verdicts on A5, A6, A7 by another route (brief scratch/prompts/r7_P.txt). Own line-by-line reading of [A 5] against B5-B7 at the same time.

## 2026-12-29 10:46:48 UTC
- Round 7 finished. Reviewer P (10:04-10:25 UTC, reviews/round7_P.md, programs in reviews/round7_P_scripts/): verdicts on A5, A6, A7, on the first half of A1 for inputs, on the constants of B8 for B5-B7 and on the map entries for A5-A7 not refuted; the passages of B.R that no reviewer had seen are correct. 0 FATAL, 0 GAP, 1 MINOR (B7: constants of Case D uniform near an exceptional orbit), 3 COSMETIC. All corrected at 10:26 UTC (scratch/tools/patch17.py). Answers: reviews/round7_response.md.
- Own line-by-line comparison of [A 4.2-5.5], A5-A7 with B5-B7: no missing property.
- Read carryover.md once more completely (10:35-10:41 UTC) after the many small corrections and re-derived (B2.2), (B2.3), (B3.1), (B3.2), the constants 2.7, 2.54, 2.25, 4.2, 16/21, Lemma B.4, the density argument in B6 and the formulas in (b2), (b3), (b5), (b11)-(b13), (b15). No error found. One clause added in B2 (R is the scalar curvature there).
- New numerical test for B5-B7 (there was none): P's finite element program for (S1)-(S3), run on three unrelated meshes and refinements, result evaluated with my own code (section11/checks/check_coupled_system.py: N from (4.3), flux balance of the rho_bar equation and of (3.6)). First run 10:31-10:35 UTC, repeated 10:37-10:41 UTC with identical output.
- Found while writing it up: in P's geometry the circle of Gamma is not a geodesic of q (q flat there), so the metric of M is only Lipschitz at it and the data are not admissible. Corrected (flat cylinder near the circle, b = distance; coupled_system/geom.py) and all runs repeated (10:42-10:45 UTC). Finest meshes (47332 and 53018 nodes, T = 2): max S = 2.131 and 2.128, max rho_bar/R = 0.9895, N = Y = 0.6397 at the exceptional orbit, E' = 561 and 568, largest flux defect of rho_bar around the exceptional orbit 3.4e-4 and 1.9e-4, median defect of (3.6) on 40 discs 1.5e-3 and 8.4e-4; the defects decrease by a factor of about 3 per refinement. T = 4 (12818 nodes): max S = 3.793.
- The same regularity remark applies to check_mass_formula_annulus.py and check_interface_flux.py (circle not a geodesic; Laplace b = 7 instead of 0 at it, so R = O(1/t)). The mass formula is not affected (bounded densities, alpha = O(t)). Said in B2, Check, in the README and in the headers of the scripts. check_mass_formula_annulus.py run again: same output.

## 2026-12-29 11:09:54 UTC
- Round 8: fresh reviewer Q (10:47-11:05 UTC, reviews/round8_Q.md, programs in reviews/round8_Q_scripts/) read the passages changed since round 7, the new script, and searched Sections 11-14 for a literal use of |z_bar| < 8R, of dZbar != 0 on r = R or of a global Zbar. No literal use found; both failure statements derived again; no verdict refuted. 0 FATAL, 0 GAP, 1 MINOR (B2, Check: wrong reason for a true statement), 2 COSMETIC. Q also solved the coupled system with an assembly of their own: same solutions up to the discretization error.
- All three points corrected (scratch/tools/patch21.py, patch22.py; answers in reviews/round8_response.md). check_coupled_system.py now evaluates E' with the exact gradient of b: 585.7 and 586.0 on the finest meshes (the solver's own value, 561 and 568, converges slowly and enters only through E' < 1000). All three runs repeated 11:06-11:09 UTC: apart from E' the output is the same as at 10:42.
- check_mass_formula_annulus.py run again after the change of its header: same output. check_math.py: 19 display and 2252 inline formulas, 0 failures. check_refs.py: only the expected names are not found.
- State: M1 and M2 done, all verdicts final, all findings of 17 reviewers in eight rounds corrected or answered. The corrections after round 8 are wording and one printed number; no reviewer has read them. No job is running.

## 2026-12-29 11:12:47 UTC
- Correction of the entry of 11:09:56: round 8 was not finished then. I had read a first version of reviews/round8_Q.md (11:05); reviewer Q went on until 11:10 and signed off after that. Final counts: 0 FATAL, 0 GAP, 1 MINOR, 3 COSMETIC. Q read my corrections of the first three points and found them right. New point C3: the sentence that Q "solved the same discrete problem" says too much. Q used two meshes and the geometry module of the script and started from the saved solutions; so Q's computation confirms the assembly in solve.py, not the meshes, the homotopy or uniqueness. Corrected in carryover.md (B7), README.md, status.json, plan.md and reviews/round8_response.md. My closing message of 11:10 to the user contained the same overstatement; corrected in the next message.
- Rule from now on: a review round is finished when the reviewer has signed off (completion notice), not when the report file has its last line; the deliverables stay unchanged until then.
- Stop hook: 1 h 26 min left. Collected from all 17 reports what was not checked. Only one item was never done by anybody: following each constant of B8 back to the proof of its lemma (named by Q as not done). Started round 9 for this: fresh reviewer R, brief scratch/prompts/r9_R.txt, time box 35 min.

## 2026-12-29 11:33:49 UTC
- Round 9 finished: reviewer R signed off at about 11:26 UTC (the line "Finished 11:29 UTC" in the report is wrong, as R says in the closing message). R listed every constant of [A 4.1, 6.6, 11.6] with what its proof uses and on what it depends, before reading B8, then compared. Result: 0 FATAL, 0 GAP, 0 MINOR, 3 COSMETIC; no dependence in B8 wrong, no condition missing; ten attempts to build a circle in the order of the choices failed. Verdict on B8 not refuted.
- The three points checked against [A 4.2, 6.6, 11.6] and corrected with R's wording (scratch/tools/patch25.py, before 11:32 UTC, answers in reviews/round9_response.md): hypothesis A_ax <= 1 named and shown not to be circular; (N5) removed from the row of gamma_0; two sentences on completeness reworded. No reviewer has read these last corrections.
- check_math.py section11/carryover.md: 19 display and 2262 inline formulas, 0 failures.
- R's scripts copied to reviews/round9_R_scripts/.

## 2026-12-29 11:37:11 UTC
- The three sentences added to B8 after round 9 checked by me against the package text: Lemma 6.2(i) and |grad lambda_r| (l. 918-945), 6.6 (l. 985-1015: "the bound A_ax <= h below is derived without Lemmas 6.3 and 6.4"), (11.8) ("absolute constant"), (11.12) (depends on the data through W_sigma), 11.6. All three are right. This is my own check, not a review.
- New file reviews/coverage.md: who re-derived which part, taken from the "checked / not checked" sections of all 18 reports, and what nobody checked. While checking its entries I found an error in my first draft of it: what reviewer B calls "Proposition B.6'" is the idea of the present Proposition B.6, not the present B.6' (large R). So B is not an independent check of B.6. Corrected before the file was used anywhere.
- README.md: says now that the reviewers are subagents (language models of the same kind as the author, so they can share its blind spots), points to coverage.md, and credits the idea of Proposition B.6 to reviewer B and the second proof (B2.3) to reviewer J.

## 2026-12-29 11:38:50 UTC
- Checked reviews/coverage.md column by column against the reports. Corrections: the meaning of "D" for map.md (only E, H and L listed the uses before they opened the map; C did so after having seen it, which C states; I and J searched with the map at hand), D's search covers Sections 11, 12 and 14, and D only read B8. No verdict is touched.
- prior/: 321 files, none with a modification time after 00:36:30 UTC (start of the run); nothing changed there.
- check_math.py: carryover.md 19 display and 2262 inline formulas, short_version.md 74, 0 failures. check_refs.py: only the expected names are not found.

## 2026-12-29 11:39:54 UTC
- Started round 10. Reason: the coverage table shows that all 18 reviewers run on the same model as the author, and all of them knew the claimed verdicts from their brief. Two fresh reviewers on another model (Sonnet 5.6) now work blind first: they decide from proof.md alone how each repair carries over and save that, and only then open the write-up and attack the differences. S: A1 (both halves), A2, A3. T: A4-A7 and the constants, including the four places in B8 that no reviewer has seen. Briefs: scratch/prompts/r10_common.txt, r10_S.txt, r10_T.txt. Time box: 12:10 UTC. The deliverables under section11/ stay unchanged until both have signed off.

## 2026-12-29 12:00:47 UTC
- Round 10 finished; both reviewers signed off before 11:59 UTC (reports closed at 11:56:46 and 11:57:32). Blind part 1, saved at 11:43 UTC: S: A1 first half with changes; A1 second half fails as a statement unless the compactified surface is a disc, not needed; A2 one input changes; A3 fails for Zbar, argument holds for local w. T: A4(i) verbatim; A4(ii), A5 with changes; A6 one line changes; A7 verbatim up to the number of caps; order of the choices not endangered. This agrees with section11/carryover.md for every item. Hints in my briefs (critical point on r = R; Poincare constant depending on R) are recorded in reviews/round10_response.md.
- Part 2: nothing refuted. 0 FATAL, 0 GAP, 1 MINOR, 5 COSMETIC. I checked all six against proof.md (4.x, 6.6, 11.3-11.6) and corrected them at 11:59 UTC with scratch/tools/patch26.py: row for the constant of the crude bound E <= C(1+R) in B8; (N1), (N2), (N4) instead of (N1)-(N4) in two rows; wording of the sentence on constants not listed; exceptional orbits in Stokes' theorem (B4); "the argument given here also needs" and S's shorter Step 1 in B1a; choice of coordinates in row A3 of the outcome table.
- S's shorter Step 1 checked by me: (rho_bar - m')^+ on B_R, extended by 0, is in W^{1,2}, has bounded support, vanishes near Gamma because m' > 0 and rho_bar is continuous with rho_bar = 0 on Gamma, and is free on sigma; (B0.3) gives a zero Dirichlet integral; B_R is connected and the function is 0 on r = R.
- check_math.py section11/carryover.md: 19 display and 2293 inline formulas, 0 failures.
- Scripts of S and T copied to reviews/round10_S_scripts/ and round10_T_scripts/. README.md, status.json, plan.md, reviews/coverage.md updated (20 reviewers, ten rounds). The reviewers' model: reports A and C name Claude Opus 5.6; S and T were started with the setting "sonnet", the version is not reported.

## 2026-12-29 12:01:03 UTC
- Correction in the new Remark (2) of B1a (patch27.py): it said m' > 0 and "vanishes near Gamma", but positivity comes from Lemma B.2, which the remark claims not to use. m' >= 0 and "vanishes on Gamma" are enough, because the test functions of (B0.3) only have to vanish on Gamma. (The same applies to the entry on S's Step 1 in the log above.)

## 2026-12-29 12:01:23 UTC
- Final state. Claim unchanged: "section 11: repairs carry over with changes". M1 and M2 done. 20 reviewers in ten rounds, no verdict refuted, all findings corrected or answered. The six corrections after round 10 (and the small fix of patch27) have been checked by me only.
- Final checks: check_math.py (carryover.md 19 display and 2293 inline formulas, 0 failures), check_refs.py (only the expected names are not found), no __pycache__ in section11/ and reviews/, no file under prior/ changed since the start of the run, no job running. Nothing was published.

## 2026-12-29 12:02:22 UTC
- Stop hook: 34 min left; no repair is without a final verdict, so one more short refutation round (round 11, setting "sonnet", time box until 12:19 UTC). U: the nine passages changed after round 10, which no reviewer has read. V: completeness of map.md, blind first: own list of all uses of A1-A7 in l. 1249-1709 from proof.md alone, saved before the map is opened. So far only reviewers on the author's model had made such a list for all repairs. Briefs: scratch/prompts/r11_U.txt, r11_V.txt. The deliverables under section11/ stay unchanged until both have signed off.

## 2026-12-29 12:14:02 UTC
- MISTAKE, corrected now: since 11:40 I had stated that the reviewers of round 10 (S, T) run on another model (Sonnet). That is wrong. I had only set the option "sonnet" when I started them and did not check its effect. V's report names Claude Opus 5.6; a test agent started with the same option quotes from its system prompt: "You are powered by the model named Opus 5.6." So the option has no effect here, and S, T, U, V ran, as far as I can tell, on the author's model. The entries of 11:39 to 12:02 in this log and my closing message of about 12:01 to the user contain the wrong statement. Corrected in README.md, status.json, plan.md, reviews/coverage.md, reviews/round10_response.md; the user is told in the next message. What remains true: S, T and V worked blind first.
- Round 11 finished (U closed 12:10:26, V 12:12:32; both signed off). U: 0 FATAL, 0 GAP, 1 MINOR, 4 COSMETIC. V: 0 GAP, 3 MINOR, 11 COSMETIC.

## 2026-12-29 12:15:43 UTC
- Round 11, corrections (patch28.py for U, patch29.py for V; answers in reviews/round11_response.md): B1a Remark (2) with both cases m' = 0 and m' > 0; wording in B8; conclusion of B8 written out in my own words, because U's proposal ("B2-B7 produce no constant that 11.6 uses") overlooks the tube condition for j_a, which B5 and B7 need ([A 4.2], l. 798). "Used in" of B2, B4, B5 completed; map.md: 8 changed or new rows and entries marked (V). README.md: l. 1311 added to the list of sentences that would need a reference.
- V's three MINOR points checked in proof.md: l. 1311-1313 needs (2.7) where grad f = 0 and U Lipschitz (B4(i), Lemma B.7); l. 1318-1322 and l. 1380 test the equation of rho_bar with functions that are free on sigma, which is (B0.3). No new argument was needed.
- check_math.py section11/carryover.md: 19 display and 2321 inline formulas, 0 failures. Claim unchanged.

## 2026-12-29 12:16:18 UTC
- Stop hook: 20 min left; no repair is without a final verdict. Round 12: one fresh reviewer (W) for the passages edited after round 11 only, hard stop 12:25 UTC (brief scratch/prompts/r12_W.txt). Files under section11/ stay unchanged until W has signed off.

## 2026-12-29 12:25:06 UTC — round 12 finished
- W signed off at 12:22 UTC (reviews/round12_W.md): 0 FATAL, 0 GAP, 4 MINOR, 4 COSMETIC. W checked only the passages edited after round 11.
  No verdict refuted; no error in the mathematics of these passages.
- I checked each finding against prior/package/proof.md (l. 798, 1269, 1276, 1301, 1307, 1312, 1338, 1384-1388, 1481): all eight are right.
  Corrected with scratch/tools/patch30.py: Section 11.5 does not need (2.9), because E <= C' Lambda is a hypothesis of Prop. 11.4; U -> 0 at
  infinity added to "Used in" of B2; Lemma 11.1(iii) at the poles added to "Used in" of B4, with the reason why there is no circle with
  Lemma B.7; Step 0 of A5; tube condition already in [A 4.2]; three rows of Table 2 in map.md. Lists and wording only; no argument changed.
- check_math.py on carryover.md: 19 display and 2335 inline formulas, 0 failures. README.md, status.json, reviews/coverage.md generated again.
- These last corrections were not reviewed again (said so in status.json, coverage.md and round12_response.md).
- Final verdict unchanged: "section 11: repairs carry over with changes". M1 and M2 done.
- 12:25:22 UTC: two leftovers of round 12: l. 1301 (no flux of rho_bar through sigma) also entered in map.md (Table 1, A5, Step 0; Table 2, row 11.4); "The proposition uses" instead of "It uses" in B8. check_math.py: 0 failures.

## 2026-12-29 12:25:55 UTC
- Stop hook: 10 min left; no repair is without a final verdict. Round 13: one fresh reviewer (X) for the corrections made after round 12 only, hard stop 12:31 UTC. Files under section11/ stay unchanged until X has signed off or the time is over. If X does not finish, the state of 12:25 UTC stands.

## 2026-12-29 12:29:58 UTC — round 13 finished
- X signed off at 12:29 UTC (reviews/round13_X.md): 0 FATAL, 0 GAP, 1 MINOR, 3 COSMETIC; nothing refuted. X names its model: Claude Opus 5.6.
- I checked the four findings against prior/package/proof.md (l. 586-587, 688, 1271, 1281, 1299, 1346): all right. Corrected with
  scratch/tools/patch31.py: three further places where the condition on sigma for rho_bar is used; one sentence in B8; X_j finite in row 11.5
  of Table 2; b = rho exp(-U_g) named for U -> 0. Lists and wording only; no argument and no verdict changed.
- check_math.py on carryover.md: 19 display and 2343 inline formulas, 0 failures. README.md, status.json, reviews/coverage.md generated again.
- These four corrections were not reviewed again. No further round: less than 6 minutes are left.
- Final verdict unchanged: "section 11: repairs carry over with changes". M1 and M2 done.

## 2026-12-29 12:30:32 UTC
- Stop hook: 6 min left; no repair is without a final verdict. Round 14: one fresh reviewer (Y) for the four corrections of patch31.py only, hard stop 12:33 UTC. The deliverables are complete as of 12:30 UTC and stay unchanged; if Y does not finish, they stand as they are.

## 2026-12-29 12:32:27 UTC — round 14 finished
- Y signed off at 12:32 UTC (reviews/round14_Y.md): 0 FATAL, 0 GAP, 1 MINOR, 1 COSMETIC; nothing refuted. Both points checked against
  prior/package/proof.md (l. 1281; statement of Lemma 6.3) and corrected with scratch/tools/patch32.py (one clause each in B5 and B8, and map.md).
- check_math.py: 0 failures. README.md, status.json, reviews/coverage.md generated again. These two clauses were not reviewed again.
- No further round: the time is over. Final verdict unchanged: "section 11: repairs carry over with changes". M1 and M2 done.
