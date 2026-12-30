> **Note added for this submission.** This is the run's work log (Claude Opus 5.6, 2026-12-30, times in UTC from `date -u`),
> unchanged except that the container path prefix `/workspace/` was removed. It is a raw record and contains intermediate
> claims that were later corrected or dropped: among them the claim type "full solution" of the target (this submission is a
> partial result, see `README.md`) and, from the entry of 18:57Z on, a location of an error in Masood-ul-Alam–Yu (2015) on
> p. 381, which is not part of this submission. The entry of 07:56Z calls McCormick's remark on polygons "Remark 4.18"; the
> entry of 10:35Z corrects this to Remark 5.18 of arXiv:2612.13691v1 (p. 28).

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

## 2026-12-30 10:35:50 UTC
- Review R4 (fresh context; changes v2 -> v3, numbers, sources, claims; reviews/R4_release_check.md) finished: changes and numbers correct, FATAL 0, MAJOR 3, MINOR 15, TYPO 1, all in the text around the proof. MAJOR: (1) the credit to McCormick, arXiv:2612.13691, was incomplete: most lemmas have a counterpart there and the even-parity mode equations are Appendix C there, term by term; (2) README and status.json gave the deviation from -gamma/(A D) as the deviation from the balancing formula; (3) README said that all three reviewers saw only the text, true only for R3.
- Repaired (tmp_pip/edit_r4.py, tmp_pip/edit_r4_other.py; backups tmp_pip/solution_before_R4fix.md, tmp_pip/before_R4_*). Counterparts read in the LaTeX and checked against the numbering of the PDF; now named at every statement and in a table in Section 12. Sections 1-10 and Appendix A are identical to v3 after removing the 25 added credits (checked by script). Frozen as reviews/solution_v4.md (sha256 d0478bfd...).
- Deviation of the computed c_* lambda/(16 pi D) from s - s^-2 (square, order 4, s = 0.7..1.5), recomputed from the output files: 0.068..0.178 (m=1e-3), 0.014..0.045 (1e-4), 0.003..0.010 (1e-5).
- Correction of an earlier entry: McCormick's remark on polygons is Remark 5.18, not 4.18. Correction of fem/README.txt: the cut-off in Theta is centred at 2 mu (text: 4 mu to 8 mu); "wider" was wrong.
- code/run_all.sh now returns exit code 1 if a check fails and no longer skips sigma_table.py; five scripts that only printed numbers now test them (pairing_numeric.py, outer_error.py, deductions.py, check_lemma.py, sigma_table.py). Real run: ALL CHECKS PASSED (24 scripts), 76 s. A copy with two deliberately broken checks was reported as failed with exit code 1.
- Literature, 10:25-10:29 UTC: arXiv without a date limit (15 queries) and INSPIRE abstracts without a date limit (6 queries, corrected syntax; the abstract queries of inspire_citations.py had never worked). Titles read, about ten abstracts read. Nothing constructs a static vacuum solution with Lambda > 0 and three or more horizons without axial symmetry. New in novelty.md: Ridgway-Weinberg gr-qc/9503035 (matter, one horizon).
- reviews/README.md added (who reviewed what, all reviewers are AI agents). plan.md: S16 done, all steps S1-S16 done.

## 2026-12-30 10:36:37 UTC
- README: added a section on how the result relates to every source listed in task.md (abstracts and the statement on Wick rotation in 2610.08052 read again for this). All steps S1-S16 are done; status.json updated; no process running. End of the run unless new issues come up.

## 2026-12-30 10:39:36 UTC
- The stop hook asks for further work; S1-S16 are done. Weakest point left for a human reader: the mode equations of Section 4.4 rest on computer algebra. New items S17 (hand derivation by Gauss-Codazzi), S18 (textbook facts), S19 (review R5 of the changed text). No side results.

## 2026-12-30 10:58:21 UTC
- S17 done in writing: (4.5)-(4.7) are now derived by hand in a new Appendix A (Lie derivative; Gauss, Codazzi, Riccati equations for warped metrics N^2 dtau^2 + u^2 dr^2 + rho^2 Omega; first variation; odd case with a shift), only for tensors with I=G=0 or Q=0, which is all that the proof needs after subtracting gauge terms. The full list with I, G is no longer printed (it is in [McC, Appendix C]). The old wording "one computation done by computer algebra" is gone. New Appendix B: the conformal formulas in Lemma 5.2(c), also by hand.
- S18: Prop. 4.3 uses Bochner's formula instead of the eigenvalues of S^4; Section 10 has a paragraph "Finiteness" (Arzela-Ascoli, Myers-Steenrod); facts 1-3 and 5 in Section 12 stated more exactly. Opened: Wikipedia articles on the Myers-Steenrod theorem, Gauss-Codazzi equations, Peter-Weyl theorem, Frobenius reciprocity, Bochner's formula, Killing vector fields (10:48 UTC). Bibliographic data of Douglis-Nirenberg 1955 and Myers-Steenrod 1939 from Semantic Scholar (10:56 UTC).
- New script kernel/appendix_steps.py (first run: 3 false alarms because sympy did not know f > 0; f declared positive, then all OK). kernel/check_printed.py rewritten: strict parser, reads (4.5)-(4.7), (A.6), all intermediate formulas and the eliminations from the text; five copies with one deliberate misprint each were all detected. run_all.sh: ALL CHECKS PASSED (25 scripts), exit code 0, 74 s.
- Frozen as reviews/solution_v5.md (sha256 ea938e758869b054...). Edit scripts tmp_pip/edit_v5.py, edit_v5b.py, edit_v5c.py; backup tmp_pip/solution_before_S17.md. Comparison v4/v5: only the intended passages differ.
- S19: review R5 (fresh context, whole text, only the text given) started at 10:57 UTC.

## 2026-12-30 12:47:12 UTC
- Review R5 (fresh context, whole text v5, only the text given; 10:57 to 12:37 UTC) finished: reviews/R5_final_text.md. Verdict: "Theorem 1.2 and Corollary 1.3 are proved as stated, up to standard textbook facts". FATAL 0, MAJOR 0, MINOR 4, wording 3. The reviewer redid every step by hand and confirmed (4.5)-(4.7) with an own brute-force linearised Einstein tensor for ten harmonics up to (5,2), Appendices A and B, the kernels, the bounds of Section 5, J_1 for five configurations.
- Repairs (tmp_pip/edit_v6.py, backup tmp_pip/solution_before_R5fix.md): Lemma 3.4: self-adjointness also for tensors that are not static in the horizon charts; list of textbook facts completed (point-supported distributions, invariance of the interior, linear ODEs, maximum principle, Arzela-Ascoli); reason in (10.3); definition of the Hoelder seminorm and its use in Step 1 of Section 6; wording in Section 9, Lemma 5.1(c), fact 1. Checked by a word-level comparison v5/v6: nothing else changed. Not reviewed again.
- Control run for the linear estimate: reviewer's one-hole scripts rerun (same numbers up to one last digit). Own independent code fem/onehole_control.py on exact Schwarzschild-de Sitter: smallest singular value without lambda 1.457e-5, 1.442e-7, 1.440e-9 at m = 1e-3, 1e-4, 1e-5 (nu = -1/2), that is 14.4 m^2 to 14.6 m^2; with lambda 0.573. Two corrections on the way: my first pass criterion (constant between 20 and 60) was a wrong guess taken from the reviewer's differently weighted norm and was replaced by a test of the exponent; with two resolutions the value at 1e-5 was not converged (1.463e-9), a third resolution was added and the numbers in Section 11 corrected before freezing.
- run_all.sh: ALL CHECKS PASSED (26 scripts), exit code 0, 79 s. Document, LaTeX and transcription checks OK. HTML regenerated. Frozen as reviews/solution_v6.md (sha256 f422673a450981dd...), identical to solution/solution.md.
- S17, S18, S19 done.

## 2026-12-30 12:47:48 UTC
- Final proofreading of README, reviews/README.md, plan.md, status.json: all files named there exist; no credentials; formatting of the source list in README corrected. solution/solution.md is identical to reviews/solution_v6.md. All steps S1-S19 are done, no process is running. Open: a human expert has not read the proof; the few sentences added after R5 were not reviewed again.

## 2026-12-30 12:48:25 UTC
- The stop hook asks for further work; S1-S19 are done. Remaining loose end inside the proof: the sentences added after R5 were not reviewed. New item S20 (narrow fresh-context check R6 of these sentences, of the completeness of the list of textbook facts, and of the new numbers in Section 11). No side results.

## 2026-12-30 12:49:50 UTC
- R6 (narrow check of the sentences added after R5, of the completeness of the list of textbook facts and of the new numbers) started at 12:48 UTC.
- Internal sanity check of the finite-element solutions, not part of the solution (tmp_pip/bgh_check.py, tmp_pip/first_law_check.py): the exact identity sum kappa_i (4 pi - A_i) = int N |Ric - 2h|^2 tested on Schwarzschild-de Sitter (difference 4e-14). Prediction from the Newtonian redshift at the holes and the first law sum kappa_i dA_i = 0, leading orders, against the computed balanced solutions at m = 1e-3: square, hole area/(16 pi m^2) 0.96744 predicted, 0.96693 and 0.96690 computed, A_c/(4 pi) 0.992215 predicted, 0.992375 computed; octahedron 0.95378 predicted, 0.9527 to 0.9530 computed, A_c/(4 pi) 0.988458 predicted, 0.988518 computed. The deviations of A_c are of the size of the numerical error known from the identity in Section 11 (1.7e-4 and 5e-5). No contradiction.

## 2026-12-30 13:36:26 UTC
- Review R6 (narrow, fresh context, 12:48 to 13:13 UTC) finished: reviews/R6_last_changes.md (message of the reviewer saved verbatim by me, because the reviewer could not write the file). Verdict: every changed sentence that belongs to the proof is true and does its job; list of textbook facts not complete, one entry too weak, none false; the eight constants of the one-hole control confirmed with other code. FATAL 0, MAJOR 0, MINOR 7, TYPO 3.
- Repairs (tmp_pip/edit_v7.py, edit_v7b.py; backup tmp_pip/solution_before_R6fix.md): 2.2 (g_S Ricci-flat: reference to Appendix B), Lemma 3.4 (converse inclusion by density; divergence theorem in charts), Lemma 4.5 (reason for the fundamental solution; checked by hand and with sympy), Step 1 of Section 6 (two Hoelder seminorms), Section 11 (conventions of the control script; 1.745 instead of 1.74; numbers of R6 for the glued hole; sentence on R5 removed, because R5's value at m = 1e-5 was not converged), Section 12 (facts 1, 3, 4, 5 completed, new fact 6). Word-level comparison v6/v7: nothing else changed.
- R6's constant without lambda at m = 1e-4 for the glued hole came from two resolutions differing by a factor 2. I reran the reviewer's script unchanged with finer grids (tmp_pip/r6_rerun/finer_1e-4b.txt): 2.874e6, 2.879e6, 2.879e6, so the quoted 2.9e6 is converged. A first attempt without a thread limit reached only m = 1e-3 in 560 s (too many threads); with 8 threads a few seconds per case.
- run_all.sh: ALL CHECKS PASSED (26 scripts), exit code 0. Document, LaTeX (72 displayed, 2141 inline formulas, 0 failed) and transcription checks OK. HTML regenerated. Frozen as reviews/solution_v7.md (sha256 2e54cf590230c353...), identical to solution/solution.md.
- README.md, reviews/README.md, plan.md (S20 done), status.json updated.

## 2026-12-30 13:43:59 UTC
- Read the whole final text (v7, 606 lines) once more from start to finish and recomputed every step by hand: Sections 1 to 10, Appendices A and B, all scalings and exponents of m. No error found in a statement or a proof.
- One omission in the list of textbook facts, not noticed by R6: Lemma 3.4 uses that Pu = f with f in C^{0,alpha} gives u in C^{2,alpha}, but fact 1(d) named only smooth solutions. Fact 1(d) now says both (tmp_pip/edit_v7c.py). reviews/solution_v7.md frozen again: sha256 390eb150d152af8e..., before 2e54cf590230c353... (kept as tmp_pip/solution_v7_first_freeze.md). The two differ only in this sentence.
- Checks repeated: document, LaTeX (72 displayed, 2147 inline formulas, 0 failed), transcription, run_all.sh (26 scripts, all passed). HTML regenerated. It still has not been looked at in a browser: no browser engine and none of the system libraries it needs are installed here.

## 2026-12-30 13:44:16 UTC
- Consistency check of README.md, reviews/README.md, plan.md, status.json, solution.md: all files named there exist, no stale statement about the version. All steps S1 to S20 are done, no process is running, task.md unchanged (sha256 10e5da9fb391...). Open: a human expert has not read the proof; the short additions after R6 were not reviewed again.

## 2026-12-30 13:45:50 UTC
- The stop hook asks for further work; S1-S20 are done. Checked whether a wider numerical test of the kernels is needed: no, R1 (l <= 5), R3 and R5 (l <= 4) did it with independent programs, both parities, and found only the translation modes.
- Remaining weakness: the final text as a whole has not been read by a fresh reviewer (R5 read v5, R6 only the changes). New item S21: review R7 of the complete final text v7 (sha256 390eb150d152af8e...), adversarial, text only.

## 2026-12-30 14:17:18 UTC
- Review R7 (complete final text v7, adversarial, text only) is running since 13:46 UTC.
- Meanwhile: the control run for several holes, called "not conclusive" in Section 11. Elements of order 2 and 3 give about 1e2 and 1e3 without the parameters lambda_a at every m, which is the resolution limit of the elements. With order 4 and 5 (square, nu = -1/2): order 4: 526, 5828 at m = 1e-2, 3e-3 (factor 11.1, 1/m^2 predicts 11.1); order 5: 521 at 1e-2, 4868 at 10^-2.5. With lambda_a: 4.65, 5.73 with every order. So the growth is visible. Series running: solution/code/fem/batch5.sh. uniform_inverse.py now uses one factorisation for A and its transpose (same numbers as before for order 3: 4.647, 1.208e3; old version in tmp_pip/control_p/uniform_inverse_before.py).
- Internal check, not for the solution (tmp_pip/control_p/predict_constant.py): for one hole on the exact background the constant without lambda follows from the force 16 pi m R of Section 8: C m^2 = 0.06944 (nu = -1/2), 0.07259 (nu = -1/10). onehole_control.py, which does not contain the number 16 pi, gives 0.0694 and 0.0725 at m = 1e-5.

## 2026-12-30 15:26:05 UTC
- Review R7 (complete final text v7, read as an opponent, only the text and own programs; 13:46 to 14:51 UTC) finished: reviews/R7_final_version.md. Verdict: "Yes: Theorem 1.2 and Corollary 1.3 are proved as stated, up to the facts listed in Section 12 and three elementary standard facts that are missing in that list". FATAL 0, MAJOR 0, MINOR 1 (these three facts), TYPO 0. Own computations of the reviewer: kernel on Schwarzschild for l up to 50; J_1 for the triangle, square, pentagon and the five solids with the cut-offs of the text (100 cases, deviation at most 0.083 m^(3/2)); full nonlinear problem for two antipodal holes down to m = 1e-10 (at m = 1e-9, degree 9: c_* lambda/(16 pi D) = -3.499972, -0.762492, 0.000005, 0.610004, 1.750005 for s = 0.5, 0.8, 1, 1.25, 2). I compared the quoted numbers with the reviewer's output files.
- Repairs (tmp_pip/edit_v8.py; backup tmp_pip/solution_before_R7fix.md): three facts in Section 12; which part of Lemma 5.1(c) is used for |x| >= 1/2 (Section 6); why the constant C_2 is needed and on what it does not depend (Section 7). Section 11: control run for several holes, and the tests of R7.
- Control run for several holes without lambda_a, elements of order 5, m = 1e-2, 3e-3, 1e-3: 521.3, 5397, 48000 (square, nu = -1/2) and 548.3, 5686, 50610 (nu = -1/10); 1/m^2 predicts factors 11.1 and 9. With lambda_a 4.651, 5.733, 6.689 and 5.418, 6.958, 8.485. Octahedron, order 4: 477.8, 5020 at 1e-2, 3e-3.
- Two mistakes of mine on the way: (1) two runs of order 5 at the same time exceeded the memory limit of 48 GB and one of them was killed; (2) I changed batch5.sh while bash was still executing it, so it read on in the new text and overwrote one output file. Both runs were repeated alone; the repeated values agree with the ones seen before.
- run_all.sh: ALL CHECKS PASSED (26 scripts), exit code 0; document, LaTeX (72 displayed, 2181 inline formulas, 0 failed) and transcription checks OK; HTML regenerated. Frozen as reviews/solution_v8.md (sha256 e82f2cbc0267fd8f...), identical to solution/solution.md.
- README.md, reviews/README.md, plan.md (S21, S22 done), status.json, fem/README.txt updated.

## 2026-12-30 15:26:27 UTC
- README.md read once more in full; section "Where an expert should look first" added. plan.md: remark on S20 corrected (v8 is the final version). All steps S1 to S22 are done, no process is running, task.md unchanged. Open: a human expert has not read the proof.

## 2026-12-30 15:27:06 UTC
- The stop hook asks for further work; S1-S22 are done. New items: S23 (check all references of the final text against the local copies of the sources; the individual credits to McCormick were added after R4 and no reviewer has checked them since) and S24 (literature search after the next arXiv announcement). No side results.

## 2026-12-30 15:32:39 UTC
- S23 done. I read McCormick's paper once more (tmp_pip/mccormick.txt, text of sources/2612.13691.pdf) and compared: all 25 "cf. [McC, ...]" and all rows of the table in Section 12: every number exists and the statement there has the content credited to it. Formulas compared one by one: (3.1) with (8); (4.3), (4.4), (4.5) with (12), (13), (14); (4.6) with (36), (37), (38), (40) for I = G = 0; (5.4) with (24); (5.5) with (26); error O(m^(2/5)) in Proposition 5.15; Brouwer in Section 5.7; Remark 5.18 quoted correctly; "version 1 of 8 December 2026" as in the arXiv stamp.
- Other papers (local LaTeX sources): Dias-Gibbons-Santos-Way: equation for central configurations and the remark on N > 2 as quoted. LeFloch-Rozoy 2610.34555: d^3 = 2 m l^2 is their condition for equal masses; the theorem also allows two different comparable masses. 2612.44998: Ric = 0, asymptotically flat. 2612.32747: all horizons rotating. Names and titles agree with the arXiv records.
- Two statements made more exact (tmp_pip/edit_v9.py, backup tmp_pip/before_v9/): the inner metric in [McC] is written in other coordinates; LeFloch-Rozoy also treat different masses. No statement or proof changed. Checks on the new text: check_document OK (31 tags, 21 statements), check_latex 72 + 2181 formulas, 0 failed, check_printed OK, HTML regenerated (2253 formulas, 0 errors). Frozen as reviews/solution_v9.md (sha256 3bcda6c2b6dd2c72...), identical to solution/solution.md. README.md, reviews/README.md, plan.md, status.json updated.

## 2026-12-30 15:43:44 UTC
- Read the complete word-level difference between v7 (read by R7) and v9: all added sentences are true. Checked in particular the chain of at most four points in the proof of Proposition 7.2: neighbours have distance at most (2/3)(1+eps) c_0 w, so they lie in the old ball about their midpoint.
- New items: S25 (review R8, fresh context: final text against McCormick's paper, credits and deviations; started) and S26 (search in Semantic Scholar, solution/code/novelty/semantic_scholar.py; the first run at 15:33 UTC got mostly HTTP 429, now one request every 30 s and 150 s after a 429, in the background).

## 2026-12-30 15:49:25 UTC
- S27: solution/solution.pdf (26 pages) generated from solution.md with pandoc 3.9 and typst 0.15.2 (PyPI wheels pypandoc_binary and typst, in venv_pdf/), script solution/code/make_pdf.py. I viewed all pages as images and corrected the generator until they were right: \rm, equation numbers, bars and norms, large brackets, \! (pandoc makes it 6 times too wide), width of long formulas, tables. Check that nothing is lost: all 6461 words outside formulas are in the typst source, all 2181 inline and 72 displayed formulas are converted, pandoc gives no warning. This was also the first time that I saw the text typeset; I read Sections 5 to 10 and followed the estimates again, no error found.
- Semantic Scholar (S26) is still running, most requests get HTTP 429. Review R8 (S25) is running.

## 2026-12-30 16:33:58 UTC
- S26 done: Semantic Scholar, 10 queries (solution/code/novelty/semantic_scholar.py, 15:43 to 16:33 UTC, one request every 30 s, 150 s after each HTTP 429, about 25 answers 429), no query failed, 76 different records (sources/novelty_s2.tsv). All titles read, 20 abstracts read. No construction of static solutions with Lambda > 0 besides the known ones; rigidity theorems need nonnegative curvature or a constant norm of the Ricci tensor and do not apply. novelty.md, README.md, plan.md, status.json updated.
- I looked at all 26 pages of the final solution.pdf once more, two pages per image: no layout error.

## 2026-12-30 16:45:36 UTC
- S25 done: review R8 (final text v9 against McCormick's paper, 15:43 to 16:37 UTC) finished: reviews/R8_comparison_with_McCormick.md. 0 fatal, 0 major, 7 minor, 2 typos. It lists 27 deviations from McCormick's proof: "The text justifies all of them"; no hidden dependence on that paper, no step needs axial symmetry, constants uniform. The findings concern credits (counterparts not named: stability form in Lemma 10.1, (33), fixed surface gravities (22), Section 5.1, and others; attributions to DeTurck, Ebin, Regge-Wheeler, Zerilli, Besse; Remark 5.18 quoted incompletely), two undeclared deviations (r_1 = m^(1/2) instead of m^(2/5), nu = -1/10 instead of |nu| < 1/20) and the missing definition of "nondegenerate".
- I checked every finding in the LaTeX source of 2612.13691 (all right) and recomputed the exponents behind the remark on nu: with r_1 = m^(1/2) the terms J_3 and the Z-term are O(m^(5/3-|nu|)), so |nu| <= 1/6 is enough. I also read the output of the reviewer's program for J_1 (largest deviation 0.1625 m^(3/2), dodecahedron, m = 1e-9, s = 1/2).
- Repairs: tmp_pip/edit_v10.py (34 replacements, backup tmp_pip/before_v10/). New in the theorem, part 2: N^2 dtau^2 + h extends smoothly across every horizon (this is what "regular metric" means in Lemma 3.2; the proof did not change). Checks on the new text: check_document OK, check_latex 72 + 2229 formulas, 0 failed, check_printed OK, run_all.sh ALL CHECKS PASSED (26 scripts, exit code 0); HTML regenerated (2301 formulas, 0 errors); PDF regenerated: 27 pages, all viewed, one table row was split between two pages (fixed in make_pdf.py: table rows are not broken). Frozen as reviews/solution_v10.md (sha256 f5b27f92de336a54...), identical to solution/solution.md.
- README.md, reviews/README.md, novelty.md, plan.md, status.json updated. Open: S24 (literature search after the arXiv announcement of 31 December).

## 2026-12-30 16:57:52 UTC
- S28 (credit to LeFloch and Rozoy). R8 names as unchecked whether papers other than McCormick's contain parts of the argument, and Section 12 mentioned only the balance condition of LeFloch-Rozoy. Read since 16:46 UTC: 2610.34555 (introduction, scales and exponents, reference metric, flux proposition, kernels with Appendix B, existence theorem) and 2611.31019 (introduction and strategy, operator on Schwarzschild, Green tensor, force). Equation and theorem numbers taken from the PDFs (pypdf).
- Found: both papers use the same scheme for two holes with axial symmetry (gluing, weighted Hoelder spaces, one scalar unknown per displacement along the axis, positions chosen so that it vanishes). 2610.34555 has an explicit approximate solution in the same coordinates ((2.12), (3.9)-(3.14), (3.22)); its Lemma 4.4 shows without any symmetry that the kernel on de Sitter space is zero (gauge div k = (1/2) d tr k); its Proposition 4.7 shows that the displacement tensor spans the decaying kernel on Schwarzschild for axisymmetric tensors without odd modes. 2611.31019 pairs the equation with a cut-off displacement tensor (Lemma 7.9, Proposition 7.10) and uses the intermediate value theorem for one parameter. Neither treats tensors without axial symmetry or mentions polygons, polyhedra or dihedral symmetry (text search, no hit).
- So the sentence "New here: the approximate solution is explicit" was true only compared with McCormick's paper. Corrected in Section 12, README, novelty.md and status.json; new paragraph "Relation to LeFloch and Rozoy" in Section 12; references at Propositions 4.3 and 4.6, Lemma 4.4, Sections 5 and 9 and in the introduction. Also corrected: table row 5.1 (D has the same order as in McCormick's paper, not the same value) and a stray heading number in Section 4. No statement and no proof changed. Scripts: tmp_pip/edit_v11.py, edit_v11b.py, edit_v11c.py; backup tmp_pip/before_v11/. code/check_document.py now also skips the numbers in [LR1, ...] and [LR2, ...].
- Checks on version 11: check_document OK (31 tags, 21 statements), check_latex 72 + 2240 formulas, 0 failed, check_printed OK, run_all.sh ALL CHECKS PASSED (26 scripts, exit code 0), HTML 2312 formulas, 0 errors, PDF 28 pages, all viewed; after that only the heading on page 6 changed. Frozen as reviews/solution_v11.md (sha256 9ea0ba522613d276...), identical to solution/solution.md.
- Open: S24 (literature search after the arXiv announcement of 31 December).

## 2026-12-30 17:04:30 UTC
- S29: checked whether "the kernel on Schwarzschild without axial symmetry" is new. arXiv API, one request (ids 2010.00593, 0906.1366, 1205.0971), and the LaTeX sources of the three papers (sources/x_*). Hui-Joyce-Penco-Santoni-Solomon, arXiv:2010.00593, Section 4.3: in four dimensions the static perturbation of type l >= 2 that is regular at the horizon has only growing powers of r (odd case: explicit polynomial; even case: growing part always present, Love number zero). Sen, arXiv:1205.0971, Section 2.4 and Appendix A: three normalisable translational zero modes of the non-rotating Euclidean black hole in four dimensions. So the facts behind Proposition 4.6 are known in physics; what the text adds is a complete proof in its gauge and function spaces. "New here" was too strong.
- Corrected in Sections 4 and 12, README, novelty.md, status.json (tmp_pip/edit_v12.py, backup tmp_pip/before_v12/). No statement and no proof changed. code/check_document.py now also skips numbers in [arXiv:..., ...]; it had flagged "Section 4.3" of the cited paper.
- Checks on version 12: check_document OK (31 tags, 21 statements), check_latex 72 + 2242 formulas, 0 failed, check_printed OK, run_all.sh ALL CHECKS PASSED (26 scripts, exit code 0), HTML 2314 formulas, 0 errors, PDF 28 pages; the pages that differ from version 11 (6 and 23 to 28) viewed. Frozen as reviews/solution_v12.md (sha256 722a00080cd882db...), identical to solution/solution.md.
- While doing this I read Sections 1 to 10 once more against the formulas (exponents in Proposition 8.2, (4.1) and its trace, (5.1), (5.3), Lemma 5.1(b), the traces in Lemma 10.1): no error found.
- Open: S24 (literature search after the arXiv announcement of 31 December, about 01:00 UTC).

## 2026-12-30 17:07:06 UTC
- S30: list of references with titles at the end of solution.md (tmp_pip/edit_v13.py, backup tmp_pip/before_v13/). Titles and authors from the arXiv metadata and the LaTeX sources, DOIs from the records in sources/s2_textbook. Checks: check_document OK, check_latex 72 + 2242 formulas, 0 failed, check_printed OK, HTML 0 errors, PDF 28 pages, only page 28 changed (viewed). Frozen as reviews/solution_v13.md (sha256 6a56f6c87549ce19...), identical to solution/solution.md. README: list of versions shortened.
- The only open item is S24. The next arXiv announcement is due on 31 December, about 01:00 UTC. Until then tmp_pip/heartbeat.sh checks once per hour that solution.md, its frozen copy and task.md are unchanged and then refreshes "updated" in status.json. No other work is running.

## 2026-12-30 17:14:23 UTC
- S24, first part (done before the announcement of 31 December, so that only the new submissions remain). `python3 -I solution/code/novelty/arxiv_listing.py 20261226 sources/novelty_listing1.tsv --versions` (17:07 UTC, 207 papers) and `... 20261025 sources/novelty_listing0.tsv --to 20261225` (17:09 to 17:11 UTC, 3808 papers): complete listing of gr-qc and math.DG since 25 October 2026 instead of keyword queries, 1 request per 6 s, no HTTP error. Versions of the nine cited papers unchanged (2612.13691v1, 2610.34555v1, 2611.31019v1, 2612.29932v1, 2610.08052v1, 2309.04238v2, 2303.07361v2, 2612.44998v1, 2612.32747v1).
- Local filters (`solution/code/novelty/listing_filters.py`): 396 of the 4015 papers selected; titles of these and of all 207 newest papers read (581 titles), nine abstracts read. No further construction with Lambda > 0.
- Opened: Rocha de Farias, arXiv:2611.32478 (24 Nov 2026), LaTeX source in sources/src_/x_2611.32478. Theorems C and D give necessary conditions for compact static systems with several horizons. Our solutions satisfy them for small m (areas from part 5 of Theorem 1.2 and Gauss-Bonnet: black holes 16 pi m^2 (1+o(1)), cosmological horizon -> 4 pi; M = S^3 minus balls). Theorem C(iv), index one of an unstable horizon: on the cosmological horizon the stability form on l = 1 functions vanishes to leading order; to first order, for g_S = e^{2u} g_round, it is the integral of (-6u - Delta u) phi^2, where the l = 2 part of u drops out and the l = 0 part gives -6 u_0 > 0 because the area is below 4 pi. Consistent (hand calculation, not part of the text). The final remarks of that paper name only the numerical solutions of Dias et al. for more than two horizons.
- novelty.md: item 7, limits of the search, entry on 2611.32478. README: source added. solution.md not changed (version 13).
- The first-order index computation above checked with sympy (general l = 0 and l = 2 parts of u, all l = 1 functions): the first-order term is -8 pi u_0 |v|^2; on Schwarzschild-de Sitter space the exact eigenvalue is 6m + O(m^2).

## 2026-12-30 17:15:24 UTC
- Started review R9 (AI agent, fresh context, given only the files and the sources): check every statement about other papers and every "new compared with" sentence in solution.md (version 13), README.md and novelty.md. Reason: README says that the credits added last were checked by me only. Not an upgrade of the claim. New item S31 in plan.md.

## 2026-12-30 17:20:18 UTC
- While R9 is running: read Sections 2 to 10 of version 13 once more, this time deriving each step by hand before comparing it with the text (symbol and eigenvalues in Lemma 3.1; adjoint formula; (4.1) and its trace; gauge changes (4.5); eliminations for l >= 2, l = 1, l = 0 including the pole at r = 2; fundamental solution in Lemma 4.5; gamma, conformal formulas and one-centre identity in Section 5; exponents of eps_m; scalings in the cases A, B1 to B3, C of Proposition 6.1; index count; Lemma 7.1; the three integrals and the sign in Proposition 8.2; Lemma 10.1 and the blow-up). No error found; nothing changed.

### 2026-12-30 18:15 UTC: result of review R9 (credits, novelty), version 14
- R9 (fresh context; report reviews/R9_credits.md, finished 18:09:42 UTC): all cited numbers of [McC], [LR1], [LR2], Hui et al. and Sen
  exist and say what is attributed to them, all quotations are verbatim, the claims of novelty against [McC], [LR1], [LR2] are right as
  worded. But important things were not said: 1 statement wrong as worded (small), 2 misleading omissions, 8 incomplete credits, 5 points
  of wording. None concerns the proof or the theorem.
- F1: Masood-ul-Alam and Yu, Comm. Anal. Geom. 23 (2015) 377-387, Theorem 2.3, claim uniqueness for Lambda > 0 and any number of spherical
  horizons. This contradicts Theorem 1.2, and I had not mentioned it (novelty.md said "possible conflicts: none"). I read the paper
  (PDF of the publisher, sources/masood/). Its argument cannot be right: it would give the double of M minus a point a complete conformal
  metric of mass zero, hence R^3, also for Schwarzschild-de Sitter space, whose double is S^2 x S^1. Same objection in Dias et al. (p. 4);
  McCormick p. 2: "is now understood to be incorrect". R9 computed the mass for Schwarzschild-de Sitter space explicitly: positive
  (scratch_R9/check_sds_mass.py, rerun by me: constant term 0.0100, 0.0489, 0.0851 for m = 0.02, 0.1, 0.18).
- F2: the kernel on Schwarzschild without axial symmetry (Proposition 4.6) is a known theorem, not only "known in physics": Haefner, Hintz
  and Vasy, arXiv:1906.00860 (Theorem 8.1, Proposition 9.1), Kodama, arXiv:hep-th/0403239 (Theorem 1, Proposition 1), Andersson and
  Araneda, arXiv:2601.17206 (Theorem 1.1). I found the first of these independently of R9 at the same time. **So I withdraw the kernel from
  the list of new results**; new is only an elementary proof in the gauge used here.
- F3: "grows at infinity" was wrong without "not pure gauge". F4 to F15: credits to [LR1], [LR2] (scheme, even modes, reflection, the function
  s - 1/s^2, isotropic coordinates), to [McC] (three translations per hole, wider announcement, independence), to Dias et al. (regular
  polyhedra) and to Ambrozio (necessary conditions).
- Before I adopted anything I checked every number in the PDF texts: [LR1] pp. 13, 16, 17, 26, 28, 35-37, 40, 49, 50, 52, 55-57, 70-74; [LR2] pp. 7,
  18, 22, 28, 30-33, 39, 40, 42-44, 48; [McC] pp. 2, 3, 6, 28, 29; PDFs of 14 other papers (sources/pdf_v14/, downloaded 17:56 to 17:59 UTC, one
  every 6 s) for printed theorem numbers; one arXiv API request for titles and journal references (18:10 UTC).
- New own check: solution/code/novelty/max_set.py (output max_set.out): to leading order N is maximal at 2 points (n-gons, 3 <= n <= 8),
  4, 8, 6, 1, 1 points (tetrahedron, octahedron, cube, icosahedron, dodecahedron), a circle for two holes. Agrees with R9's program.
- solution.md is now version 14 (reviews/solution_v14.md, sha256 1742b68e...): 32 replacements in the introduction, the remark after Theorem
  1.2, headings and remarks in Sections 4, 5, 6, 9, Section 12 and the reference list (tmp_pip/edit_v14.py). No statement and no proof
  was changed. check_document.py OK; 2341 formulas compile; HTML and PDF rebuilt (31 pages; no word missing).

## 2026-12-30 18:19:30 UTC
- 18:16 to 18:17 UTC: README.md, solution/novelty.md, status.json, reviews/README.md and plan.md (S31 done, new item S32) brought to version 14 (edit script
  tmp_pip/edit_v14_docs.py; copies of the files before the edit in tmp_pip/before_v14/).
- Started review R10 (AI agent, fresh context): only the sentences that changed between version 13 and version 14 of solution.md, and in README.md
  and novelty.md, against the papers they cite. The report will be reviews/R10_changed_sentences.md. No upgrade of the claim is pending.
- Looked at all 31 pages of the PDF of version 14 (images tmp_pip/pdf/v14/s01.png to s16.png, two pages each): formulas, tables and page breaks are fine.

## 2026-12-30 18:41:40 UTC
- While R10 is running: searched for an erratum or a published criticism of Masood-ul-Alam and Yu (2015), the claim that contradicts Theorem 1.2.
  INSPIRE has no record of that paper (solution/code/novelty/masood_yu_citations.py, 4 queries, 18:30 UTC). The DOI record (Crossref data of 2025-10-07,
  sources/masood/doi_a7.json) shows no registered erratum and 7 citing papers. Semantic Scholar lists 7 citing papers (solution/code/novelty/s2_citations.py,
  18:31 UTC, sources/masood/s2_citations.tsv).
- **Found: the published version of Borghini, Chrusciel and Mazzieri, Arch. Ration. Mech. Anal. 247 (2023), article 22 (open access,
  https://doi.org/10.1007/s00205-023-01860-1, opened 18:41 UTC, sources/bcm_arma/article.html), Section 1, last paragraph before Section 1.1, refutes it:**
  "The claims in [45] are based on calculational mistakes", with the argument that for Schwarzschild-de Sitter space the double S^1 x S^2 would be S^3. The arXiv
  version 1909.05941v1, which R9 and I had read, does not cite Masood-ul-Alam and Yu at all. Dias et al. (March 2023) thank Borghini, Mazzieri and Unger for
  correspondence on this paper. So the refutation is published and has to be credited to both; solution.md, README.md and novelty.md name only
  Dias et al. and McCormick. To be corrected in version 15, together with the findings of R10.
- To be added in version 15 too (optional points F16.6 and F16.7 of R9): the compactness argument for Killing fields occurs also in arXiv:2612.45148 (Proposition 6.4,
  pp. 30-32) and arXiv:2612.46732 (p. 51), read 18:20 UTC; the existence of static solutions with more than two horizons was speculated on by Boucher, Gibbons and
  Horowitz (1984) according to Ambrozio, arXiv:1503.03803, p. 3.

## 2026-12-30 18:57:05 UTC
- Review R10 finished at 18:46 UTC (reviews/R10_changed_sentences.md, programs in reviews/scratch_R10/): no finding on Theorem 1.2 or its proof; all numbers and
  quotations in the new sentences are right. 14 findings: F1 wrong credit (the refutation of Masood-ul-Alam and Yu is published by Borghini, Chrusciel and Mazzieri as
  well; found by me independently at 18:41 UTC), F6 and F7 outdated sentences, F3 one sentence that claimed too much (on de Sitter and flat space the
  kernels were known without symmetry), F2, F4, F5 missing hypotheses or restrictions, F8 to F12 wording, F13 list of places to update, F14 optional.
- Checked before use: F1 in the journal page (sources/bcm_arma/article.html); F2 in arXiv:1906.00860v2 pp. 9 and 58; F3 in McCormick, Lemma 5.9, and [LR1],
  Lemma 4.4; F4 in arXiv:2612.45148 pp. 5 and 21, 2612.45232 pp. 3 and 12, 2612.46732 pp. 16 and 28; F8 in arXiv:2010.00593 pp. 37 and 39; F9 in
  arXiv:2611.32478 pp. 4, 8 and 9. All right.
- F14, the mistake in Masood-ul-Alam and Yu: derived by hand and with my own program (solution/code/novelty/my2015_coefficient.py, output my2015_coefficient.out)
  and compared with an image of the printed page 381 (tmp_pip/my2015_page/p5.png). For Pi = psi^4 |dX|^2, psi = 1 + m/(2R): Pi^(ik) Gamma^a_(ik) = m X^a/R^3 -
  (5/2) m^2 X^a/R^4 + ...; printed is -(1/2). Contributions to the coefficient of c m^2 Z/R^6 in their (9): 5, 5/2 (printed: 1/2), -15/2; sum 0 instead of -2. So
  (9) and (10) agree for every m and m = 0 does not follow.
- solution.md is now version 15 (reviews/solution_v15.md, sha256 23aab420...): 16 replacements (tmp_pip/edit_v15.py) in the introduction (one sentence),
  Section 12 and the reference list. No statement and no proof was changed. Two remarks are new and were checked by me only: the compactness argument for
  Killing fields is known as a method (arXiv:2612.45148, Proposition 6.4; arXiv:2612.46732, p. 51), and the speculation of 1984 (Boucher, Gibbons, Horowitz,
  after Ambrozio). check_document.py OK; 2348 formulas compile; HTML and PDF rebuilt (31 pages, no word missing; the changed pages 1 and 24 to 31
  looked at). README.md, novelty.md, status.json, reviews/README.md, plan.md updated (tmp_pip/edit_v15_docs.py; copies of the old files in tmp_pip/before_v15/).
- The claim is unchanged. Open: S24, second part (arXiv announcement of 31 December, about 01:00 UTC).

## 2026-12-30 18:57:46 UTC
- One of the seven papers that cite Masood-ul-Alam and Yu, the comment by T. Wiseman on Dias et al. (Physics 16, 164), could not be opened: physics.aps.org answered
  HTTP 403 with a browser check (one request, 18:57 UTC; not repeated, not circumvented). Noted in novelty.md, item 8.

## 2026-12-30 19:04:57 UTC
- Complete list of the differences in the proof (introduction, Sections 1 to 10, Appendices) between version 7, the last one that a reviewer read completely (R7), and
  version 15: 60 places (tmp_pip/diff_v7_v15.py, output tmp_pip/diff_v7_v15.txt). They are credits, remarks on the sources, the definition of "nondegenerate" with
  the sentence on smooth extension, and the two explanations suggested by R7. The two places with mathematical content were checked by hand once more: the
  range |nu| <= 1/6 at the end of Section 5.1 (both terms are O(m^(5/3-|nu|))) and the chain of at most four points in Section 7 (three parts of the geodesic, each at
  most 2/3 of the radius (1+o(1)), smaller than the radius c_0 w of the old balls about these points). Both right. The description in README.md is correct.
- run_all.sh on version 15 (19:03 to 19:05 UTC): ALL CHECKS PASSED (26 scripts), exit code 0; output tmp_pip/out_run_all_v15.txt, compared with
  solution/code/out_run_all.txt.

## 2026-12-30 19:06:28 UTC
- Version 15, one more sentence, on page 1: the text was written by an AI agent and reviewed by AI agents only, no human expert has checked the proof yet (until now only
  in Section 12 and README.md, so a reader of the PDF alone would learn it late). solution.md = reviews/solution_v15.md, sha256 a1d6754e...; checks OK; HTML and PDF
  rebuilt (31 pages, only page 1 and 2 changed, looked at). tmp_pip/edit_v15.py (17 replacements) reproduces it from version 14.

## 2026-12-30 19:07:56 UTC
- Compared every number printed in the numerical part of Section 11 (version 15) with the stored outputs (solution/code/fem/out/, reviews/scratch_R6, scratch_R7, scratch_R8 and the
  reports R7, R8), because some of them were added after the last review of this section (R6): table for the square, test with Schwarzschild-de Sitter space, zeros
  s = 0.969 and 0.960 with the identity defects, constants of uniform_inverse.py for orders 2 to 5, one-hole control, the tests of R6, R7 and R8. All agree within rounding.
