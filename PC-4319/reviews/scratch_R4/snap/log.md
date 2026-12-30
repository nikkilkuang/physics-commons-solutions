# Work log (append-only; all timestamps from `date -u`)

## 2026-12-30 07:36:54 UTC — start
- Read task.md. Target: rigorous construction of static vacuum dS triples (M,h,N) with >=3 nondegenerate BH horizons and no axial Killing field.
- Next: download and read the listed sources.

## 2026-12-30 07:56:07 UTC — sources, plan, balance condition
- Downloaded LaTeX+PDF of all six arXiv sources (2610.34555, 2611.31019, 2612.13691, 2612.29932, 2610.08052, 2309.04238) to sources/.
- Read McCormick 2612.13691 in full. It glues Schwarzschild balls on an axis with O(2) symmetry; its Remark 4.18 says a regular polygon with dihedral symmetry "should give further solutions ... we do not pursue this further here". All constructions known to Tian 2612.29932 (18 Dec 2026) are axisymmetric.
- Wrote plan.md.
- code/balance/flat_force.py (sympy, exact): for every affine k, -int<DEin(chi k), d_3 hhat> V d^3z = -8 pi V^-1 d_3 k_tautau(0); 28 monomials, all OK. Run: python3 flat_force.py tt ; python3 flat_force.py sp (7 s each).
- code/balance/pairing_numeric.py (independent numerics with exact second-order jets): obstruction integral of the explicit glued metric vs -16 pi V_a M_a gamma, gamma = -R + sigma m/R^2, sigma = sum_{b!=a} 1/(2|p_a-p_b|). Configurations tri, square, tetra, octa, cube, ico; m = 1e-6..1e-15; s = 0.5,0.8,1,1.25,2. Relative agreement ~2e-3 at m=1e-6, ~2e-5 or better at 1e-9. Output in out_pairing_*.txt. Sign change at s=1 (R^3 = sigma m). Took 79 s for six jobs in parallel.
- Cross-check: for two holes sigma = 1/4, so d^3 = 8R^3 = 2m = m_+ + m_-, agreeing with LeFloch-Rozoy 2610.34555.
- First arXiv novelty script was slow (API latency) and is still running in the background.

## 2026-12-30 08:04:14 UTC — novelty check, kernel algebra, approximate solution
- Novelty: two arXiv passes (24 + 10 queries, 2026-11-20..2026-12-31). First pass took 8 min 53 s (API latency, five or more HTTP 429, one query failed and was reworded in pass 2). No non-axisymmetric static solution with Lambda>0 and >=3 horizons found. Opened 2612.46732, 2612.45148, 2612.45232, 2610.10425, 2610.18219, 2610.29882 sources: closed Einstein 4-manifolds, toric or glued from Kerr/Chen-Teo; no static claim. Written up in solution/novelty.md.
- code/kernel/even_general.py (12 s), odd_general.py (4 s): linearised Einstein tensor in spherical modes for symbolic l, M, Lambda: OK. First run of odd_general.py reported a mismatch in the trace-free component: my guessed sign was wrong (correct: +(f Phat)'/2). The (r,phi) equation used in the proof was right from the start.
- code/kernel/nonaxisym.py: same equations on non-axisymmetric harmonics (l,m)=(1,1),(2,1),(2,2),(3,2), all seven radial functions together: OK.
- code/kernel/deductions.py: every reduction step for l>=2, l=1, l=0 on Schwarzschild: OK.
- code/balance/outer_error.py (<1 s): exact outer error formula agrees with the full Einstein tensor to 6e-19 (relative, long double); matching remainder / (rho^2+mD) <= 2.03; sup w^(2-nu)|E|/eps_m between 134 and 142 for m=1e-6..1e-15 (bounded, as claimed).

## 2026-12-30 08:09:34 UTC — full draft of the proof
- solution/solution.md written: complete draft (statement, lift and spaces, gauge-fixed equation, three model kernels, explicit approximate solution, uniform linear estimate, projected problem, balancing formula, existence, finite isometry group).
- M1 complete: novelty in solution/novelty.md; balance condition in solution/solution.md Sections 5 and 8, code/balance/.
- Next: fresh-context reviews (linear theory Sections 2-6 for M2; whole proof; adversarial check of single steps).

## 2026-12-30 08:14:42 UTC — reviews started, correction of a number
- 08:10 UTC: froze the draft as reviews/solution_v1_reviewed.md and started two fresh-context reviewers in parallel: R1 (linear theory, Sections 2-4 and 6) and R2 (Sections 1, 5, 7-10). Reports will be reviews/R1_linear_theory.md and reviews/R2_nonlinear_balancing.md.
- CORRECTION to the 07:56 entry: the agreement of the pairing check was stated too optimistically ("~2e-3 at m=1e-6, ~2e-5 or better at 1e-9"). Recomputed from the output files with code/balance/summarize_pairing.py: worst relative deviation 4.0e-3 at m=1e-6 and 5.2e-5 at m=1e-9 (s != 1, six configurations; the output is printed to 3 decimals, so the second number is at rounding level). At s=1, where the prediction is 0, |J/(mD)| <= 0.053 and 0.001. Section 11 of solution.md corrected too.
- plan.md: S1, S2 marked done; S3-S14 marked "written, not yet reviewed".

## 2026-12-30 08:20:27 UTC — transcription checks while the reviews run
- README.md written (states that nothing is claimed yet).
- solution.md: added Appendix A with the complete mode equations (the terms in I, G that (4.6) leaves out).
- code/kernel/check_printed.py (14 s): parses the LaTeX printed in Appendix A and (4.6) and compares with the brute-force linearised Einstein tensor. First run: MISMATCH in component (theta,phi), because I had printed E_tf* = (f Phat)'/2 instead of (f Phat)'/(2 r^2). Fixed, now all ten components OK. The proof does not use this component.
- code/balance/check_conformal.py: first version (generic functions + simplify) ran over 2 min and was stopped; rewritten with symbolic 2-jets, five parts in parallel, 1.8 s. All formulas of Lemma 5.2(c) OK (conformal formulas, F_ij, E_tautau, one-centre identity).

## 2026-12-30 08:25:50 UTC — wider novelty check
- INSPIRE-HEP: first script inspire_search.py had wrong syntax for citation queries (returned 25517 unrelated records; ignored). Second script inspire_citations.py with record ids worked: 2612.13691 is cited only by Tian 2612.29932.
- Opened arXiv:2303.07361 (Dias-Gibbons-Santos-Way 2023; missed so far): numerical static binaries; gives the Newton-Hooke condition for N static black holes and mentions N>2 as a possible extension. For equal masses at R p_a it is R^3 = sigma M, identical to our leading-order balance (python check: max deviation 5e-15 over 2 points, 3..7-gons, 5 Platonic solids). Now cited in solution.md Section 12, novelty.md, README.md.
- Opened arXiv:2612.44998 (nonexistence, asymptotically flat) and arXiv:2612.32747 (Alexakis, extension of rotational symmetry; sketch for Lambda != 0): the latter assumes rotating horizons (T not identically 0 on the bifurcation sphere), so static solutions are outside its scope. No conflict.
- solution.md, Prop. 7.2: added the missing detail for continuity in s (contraction on a slightly larger ball, equivalence of the pulled back norms).

## 2026-12-30 08:49:08 UTC — review R2 received and worked in; finite-element test started
- reviews/R2_nonlinear_balancing.md (fresh context, Sections 1, 5, 7-10): no fatal error. One MAJOR (as worded): "no Killing field, axial or otherwise" does not follow from a finite isometry group, because a Killing field of h need not be tangent to the boundary (de Sitter hemisphere and Nariai are counterexamples to the inference). Four MINOR, two TYPO.
- Repair (suggested by R2, checked by me by hand and with code/killing/check_lemma.py): new Lemma 10.1: if one horizon has Gauss curvature > 3, every Killing field K of h satisfies K(N)=0 and is tangent to the boundary. Theorem 1.2(4) now says: no nonzero Killing field of h at all, finite isometry group, and the static spacetime has only constant multiples of d_t. New part 5 (max N -> 1, Gauss curvatures 1 and 1/(4m^2)) defines cosmological/black-hole horizon and supplies the hypothesis of the lemma.
- Also fixed: smallness conditions on m listed in 5.1 (16 mu <= r_1, 4 r_1 <= beta D, R + beta D <= 1/2); continuity of lambda in s rewritten with the bijective operator A_s; dependence of C on P, G, alpha, chi stated; notation (Lie for Lie derivatives, script R for the quadratic remainder, sans-serif K for the bilinear form, Sigma for a horizon in (2.2)).
- New independent test (not part of the proof): code/fem/. Finite elements for the full nonlinear projected problem of Prop. 7.2 (JAX for the pointwise algebra, own isoparametric Lagrange elements, Netgen mesh, Pardiso). First attempts with NGSolve symbolic forms were far too slow (240 elements did not finish in 100 s) and one variant crashed; rewritten.
- Test with a known solution (test_sds.py, m=0.05): Newton converges quadratically to Schwarzschild-de Sitter; relative error of the hole area 2.0e-2 (p=2), 1.8e-3 (p=3), 6.2e-4 (p=3, finer), -2.5e-4 (p=4).
- First values for the square, m=1e-3, p=3: c_* lambda/(16 pi D) = (-1.153,-1.138) at s=0.7 (gamma formula -1.203), (-0.353,-0.393) at s=0.85 (-0.463). Batch for m=1e-3,1e-4,1e-5 is running.

## 2026-12-30 09:04:59 UTC
- Review R1 (fresh context, linear theory: Sections 2-4 and 6 of the frozen v1) finished: reviews/R1_linear_theory.md. Verdict: "Proposition 6.1 is proved as written", given textbook interior elliptic theory and Lemma 5.1(c). FATAL 0, MAJOR 0, MINOR 8, TYPO 2. It recomputed the kernel on Schwarzschild for l=0..5 (one element per l=1 even harmonic, none otherwise), Lemma 3.3 on non-Einstein metrics, and the uniform bound for one centred hole (m from 1e-2 to 1e-8).
- All ten items repaired in the live solution.md (script tmp_pip/edit_r1.py, backup tmp_pip/solution_before_R1fix.md): definition of regular metric, balls B(x) and overlap of the charts, remark that the system is not strongly elliptic, H^2_G and the averaging argument in Lemma 3.4, details in Lemma 4.5, character weight and completeness in Prop. 4.6, normalisation in (4.6), eta=1 on supp Theta in Step 2, reason for limit != 0 in Case C, letter p, distributional solutions in Section 12.
- MILESTONE M2 (linear theory with the symmetry imposed, passed by a fresh-context reviewer): DONE, before its due time 2026-12-30 19:36 UTC.
- Finite-element test: the "inverted element" failures for small m came from too coarse curved elements at the tiny holes; finer Netgen settings crashed Netgen ("more elements on face", double free). Fixed by building structured spherical layers (prisms cut into tetrahedra, geometric radii) between radius 0.3*(hole distance) and the horizon (code/fem/fe3d.py). Self-test: volumes and areas right to 1.6e-5 (p=4) also for hole radius 5e-6. Test with the exact solution m=0.05: hole-area error 5.2e-3 (p=2), -1.7e-4 (p=3) (old mesh: 2.0e-2, 1.8e-3). Outputs from the old mesh moved to code/fem/out/old_mesh/. Series for the square restarted.

## 2026-12-30 09:20:02 UTC
- Finite-element series for the square finished, all 15 runs converged (code/fem/batch1.sh, table in code/fem/out/table_square_p3.txt; cubic elements). Mean of c_* lambda/(16 pi D) minus (-gamma/(A D)): +0.042..+0.065 (m=1e-3), +0.018..+0.019 (m=1e-4), +0.003..+0.021 (m=1e-5, there the two holes differ by up to 0.045, so discretisation error dominates).
- Order 4 at s=1 (batch2.sh): c_* lambda/(16 pi D) = 0.0881,0.0880 (m=1e-3); 0.0209,0.0207 (m=1e-4); 0.00462,0.00460 (m=1e-5). Leading term s-s^-2 = 0. Ratios 4.2 and 4.5 per decade, so the deviation decreases roughly like m^(2/3) = D^2; the proof needs and proves only O(m^(1/6)).
- Zero of lambda for the square, m=1e-3, cubic elements (find_zero.py): s_m = 0.9694; holes +-0.0029 about the mean zero; identity A_c + sum A_a/(4m) = 3 int N holds to 1.7e-4; hole areas 0.96693, 0.96690 times 16 pi m^2; cosmological area 0.99238 * 4 pi.
- Octahedron, m=1e-3: values at s=0.9 (-0.187,-0.195,-0.202), 1.0 (+0.126,+0.120,+0.111), 0.962 (+0.0084,+0.0076,+0.0006); then the run STOPPED with "inverted element" (bad outer mesh for that s). Mesh builder now retries with a slightly smaller mesh size; run repeated (batch3.sh).
- New test code/fem/uniform_inverse.py: constant of the linear estimate (Prop. 6.1) in weighted L2 norms for several holes. First values, square, nu=-0.1, quadratic elements: 5.4, 8.4, 11.5, 14.2, 16.3 for m=1e-2..1e-6; the increments shrink by about 0.8 per decade, as expected near the exceptional weight 0. The control without the parameters lambda gives about 100-150 for all m, NOT the expected growth: the translation mode is not resolved well enough by quadratic elements. To be repeated with higher order.
- Opened the last source of task.md: Lucietti, GRG 58, 79 (2026), doi 10.1007/s10714-026-03584-5 (web page). Added to README and novelty.md.
- Review R3 of the whole revised proof (reviews/solution_v2_reviewed.md, sha256 2b970994...) is running since 09:05 UTC.

## 2026-12-30 09:27:11 UTC
- Octahedron, m=1e-3, cubic elements (find_zero.py after the mesh retry was added; at the last s three meshes were rejected, the fourth was valid): zero at s_m = 0.9603; three holes of the octant: c_* lambda/(16 pi D) = +0.0030, +0.0022, -0.0051 about the mean zero; hole areas 0.95279, 0.95304, 0.95273 times 16 pi m^2; identity A_c + 6 A/(4m) = 3 int N holds to 5.4e-5; cosmological area 0.98852 * 4 pi.
- uniform_inverse.py, quadratic elements, constant C(m) of the linear estimate with the parameters lambda_a, m = 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, (1e-8): square nu=-0.5: 4.60, 6.65, 8.21, 9.14, 9.67, (10.15); square nu=-0.1: 5.37, 8.45, 11.53, 14.16, 16.30, (19.42); octahedron nu=-0.5: 5.78, 8.09, 9.96, 11.07, 11.69. Bounded as predicted by Prop. 6.1; for nu=-0.1 the approach to the limit is slow (weight close to 0). Control without the parameters still about 100 for all m: not informative with quadratic elements, see previous entry.
- check_printed.py adapted to the new wording before (4.6) and run again: Appendix A and (4.6) OK.

## 2026-12-30 09:37:49 UTC
- arXiv searched again (code/novelty/arxiv_final.py, submissions from 2026-12-25 to now, 7 queries, 5 s apart, no errors): one paper not seen before (2612.42883, Unruh-DeWitt detectors in Melvin spacetime), unrelated. No newer work on static multi-horizon solutions.
- Control of uniform_inverse.py with cubic elements, square, nu=-0.1: with lambda 5.42 (m=1e-2) and 11.59 (m=1e-4), the same as with quadratic elements (5.37, 11.53); without lambda 1.3e3 and 1.1e3 instead of 1e2: the control is limited by the resolution of the translation tensors, as suspected.
- New tools: code/check_latex.py (compiles all formulas with KaTeX: 1146 different formulas of solution.md, 0 errors), code/make_html.py (self-contained HTML version with MathML). They use a separate environment venv_katex (PyPI package markdown-katex).

## 2026-12-30 09:49:48 UTC
- Square, elements of order 4, all 15 combinations of m = 1e-3, 1e-4, 1e-5 and s = 0.7, 0.85, 1, 1.2, 1.5 (batch2.sh, batch4.sh; table code/fem/out/table_square_p4.txt): the two holes agree to 0.0008; c_* lambda/(16 pi D) minus (-gamma/(A D)) = 0.040..0.062 (1e-3), 0.012..0.013 (1e-4), 0.0027..0.0035 (1e-5) for all s.
- code/run_all.sh run for the first time: ALL CHECKS PASSED, 84 s on 8 processes (output code/out_run_all.txt).
- Code moved next to the solution: solution/code/; code is now a symbolic link to it.
- solution.md: Section 11 got the finite-element test (numbers taken from the output files by a script), Section 12 a paragraph on what is proved and what is numerical. Both are outside the proof and later than the frozen v2 that reviewer R3 reads.
- Own finding while re-reading: the condition R + beta D <= 1/2 in Section 5.1 is too weak for "g_out - g_0 = O(m) for 1/2 <= |x| <= 1" (the holes must stay away from |x| = 1/2). For small m this is automatic since R -> 0; the condition will be changed to R + beta D <= 1/4 together with the repairs from R3.

## 2026-12-30 09:56:49 UTC
- Review R3 (fresh context, whole revised proof, file reviews/solution_v2_reviewed.md) finished: reviews/R3_whole_proof.md. Verdict: "Theorem 1.2 is proved as stated", FATAL 0, MAJOR 0, MINOR 5, TYPO 2; every step followed. It covered Lemma 10.1, Section 9 part 5 and the continuity argument in Section 7, which had been changed after R2. Own checks of the reviewer include a direct count of the Schwarzschild kernel for l=0..7 and an end-to-end test of Sections 6-8 for one displaced hole (c_* dlambda/dR = 16 pi up to 2.9e-6 at m=1e-6).
- All seven items repaired in solution.md (tmp_pip/edit_r3.py, backup tmp_pip/solution_before_R3fix.md): R + beta D <= 1/4, hence |x| <= 1/2 for rho_a <= 2 beta D; H^2 estimate for tensors in H^2_G; balls 2B(x); "after decreasing m_0"; two more items in the list of textbook facts and a remark that the mode equations are a computer-algebra computation; letters beta and kappa no longer used twice. Word-level comparison of v2 and the new file (tmp_pip/worddiff.py): only these changes, the finite-element paragraph in Section 11 and the paragraph on proved/numerical in Section 12. Frozen as reviews/solution_v3.md.
- CLAIM upgraded from "none yet" to "full solution" of the target (existence question named in PC-004319), as the rules allow: target proved in full and passed a fresh-context review. The classification problem as a whole stays open; README and status.json say so.
- Next: a last fresh-context check of the changes v2 -> v3 and of the consistency of the deliverables.
