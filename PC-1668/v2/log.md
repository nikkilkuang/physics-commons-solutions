# Work log, PC-001668 follow-up run (target: Theorem A unconditional and self-contained)

Append-only. All timestamps from `date -u`.

## 2026-12-27T01:52:18Z start
- Read task.md, prior/checker_limits.md, prior/package/README.md, prior/package/proof.md (all), prior/review.md (all), prior/package/check_output.txt.
- Next: download Chrusciel-Delay gr-qc/0301073 (TeX source and PDF) and Corvino-Schoen gr-qc/0301071; write plan.md.

## 2026-12-27T02:00:28Z sources opened, plan written
- Downloaded arXiv:gr-qc/0301073v2 (TeX + PDF, 87 pages) and arXiv:gr-qc/0301071v1 (TeX + PDF, 28 pages). Read Chrusciel-Delay sections 1-5, 8.1-8.2, 8.9 (pp. 52-57), Appendices A, B, C, D, G; Corvino-Schoen sections 1, 2, 4, 5.
- Theorem numbers in the PDF: 3.6 (p. 13), 3.7 (p. 13), 3.9 (p. 14), Prop. 3.16 (p. 17), Prop. 3.17 (p. 18), 3.19 (p. 19), 5.9 (p. 25), Prop. 5.10 (p. 26), Cor. 5.11 (p. 27), Prop. G.1 (p. 77).
- Findings: (i) the text before Theorem 5.9 says psi = e^{s/x}; the theorem's formulas (correction = e^{-2s/x} Phi^2 P^*(Y,N)) and Theorem 3.9 force psi = e^{-s/x}; (ii) continuity of the solution in the base data (K,g) is nowhere stated; Theorem 8.1 and section 8.9 use it silently; (iii) differentiability of the nonlinear map ("weighted Moser inequalities") and Prop. 5.10 ("details are left to the reader") are not written out there.
- Idea: an implicit-function argument at the fixed Kerr reference (unknowns: squared wave amplitudes and the potential (Y,N); parameter sqrt(eps)) avoids continuity in the base data and the degree. Will give both.
- Wrote plan.md and status.json.

## 2026-12-27T02:10:21Z independent checks of the algebra (solution/verify)
- check_kerr.py (1.5 s, 60 digits): Kerr slice vacuum to 4e-60; N DH + 2 Y^j DM_j = div B holds for random variation jets with (N, beta d_phi) and (0, d_phi) to 7e-60, which tests the KID equations and my flux formula together; H(S_r) formula to 4e-62.
- check_wave_symbolic.py (5.5 s): exact Gauss identity R1 and second-order terms R2 reproduced on a general background, written independently of the prior q1_symbolic.py.
- check_wave_numeric.py A|B|C (7-8 s each, run in parallel): the 24 x 24 algebraic right inverse solves L_n(corr) = S to 1e-10 .. 3e-16; the corrected wave satisfies the linearized constraints to <= 5e-9 (n=16) .. 1e-11 (n=128); charges / limit of (1): case A n=128: 1.003612, 0.999975; case B n=128: 1.002282, 0.999962; case C (ergoregion, E/|spin| = -0.0507) n=512: 0.997300, 0.999997. Numerical illustration only.
- check_numbers.py: exact ring values -2475/16861, 2280/48413, sum -81379095/816291593 < -1/11; A = 72 pi/5; slack 12/5; right side 1.
- check_flux.py (10 s): flux of the Kerr family derivative at fixed a m is -16 pi (first KID) and 0 (second KID) at r = 1.81, 3, 20, 1000 (18 digits), so b_0 = (-1, 0). Spin p = -a m.

## 2026-12-27T02:15:56Z two more checks
- check_kid.py (0.6 s, exact rationals at r=2, z=1/3): Ricci flat; I_1 = Re W_1 and |I_2| = |Im W_1| for W_1 = 48 M^2/(r+iaz)^6; the linear conditions (L_xi g = 0), + (L_xi Riem = 0), + (L_xi nabla Riem = 0) on the 20-dimensional 1-jet of xi leave dimensions 10, 4, 2. So a Kerr neighbourhood has at most two independent Killing fields. This is an independent confirmation of the KID lemma.
- check_future_cut.py (0.1 s): at the bifurcation sphere of the slice, the operator -Lap - Ric(nu,nu) applied to v = sqrt(Sigma_+) equals ((r_+-r_-)/2) d_r D/(2D)/sqrt(Sigma_+) = 0.422 .. 0.435 > 0 (four angles, 12 digits); theta_- of an ingoing-Kerr v = const cut of the future horizon is about -1.0 .. -1.1. Supports the optional section on strictly future cuts.

## 2026-12-27T02:36:23Z full self-contained draft written; M1 done
- solution/solution.md assembled from solution/parts/*.md by solution/parts/build.sh (780 lines): statement; conventions; Lemma 2.2 (KIDs); annulus; Section 4 = literal quote of Chrusciel-Delay Theorem 5.9, Prop. 5.10, Cor. 5.11 (gr-qc/0301073v2, pp. 25-27) and the hypothesis table H1-H16 with page and equation numbers (milestone M1); Prop. 4.2 (solver with parameters, continuity in the base data) with two proofs; waves, formula (1), R1-R6; b_0; expansion (2); Brouwer/degree; second final step by the implicit function theorem; horizon; no symmetry; Corollary; optional strictly future cut; Appendix A (direct proof of the solver); Appendix B (KID extension).
- No hypothesis of Theorem 5.9 / Cor. 5.11 fails. Not stated there: continuity in the base data (H16). Left to the reader there: differentiability of the nonlinear map, Prop. 5.10. All three proved in Section 4.4 and Appendix A.
- New check_appendix.py (5 s): identities (A.2), (A.3), scaling identity and (A.11) to 1e-60; formula (2.4) of Chrusciel-Delay annihilates e_1 = (-beta d_phi, N), e_2 = (-d_phi, 0) to 2.5e-60; adjoint identity with the flux (2.9) for random (Y,N,Q,h) to 1.3e-61.
- solution/verify/run.sh runs all 10 jobs in parallel in 9.4 s; output in solution/verify/check_output.txt: ALL CHECKS PASSED.
- Next: two fresh-context reviews: (a) Section 4 + Appendices A, B + Lemma 2.2 (projected solver); (b) full draft.

## 2026-12-27T02:40:39Z draft proofread; round 1 of fresh-context reviews started
- Proofread solution.md from start to end. Small fixes: the source's equation numbers in the table are now marked (CD 2.1), (CD 2.4); the sign convention of the angular momentum is spelled out in Section 9. No mathematical change.
- Re-ran solution/verify/run.sh: all 10 jobs pass, 8 s.
- Snapshot given to the reviewers: reviews/solution_as_reviewed_round1.md. Three reviewers with fresh context, written files only (no prior/, no log, no plan): (A) projected solver: Section 4, Lemma 2.2, Appendices A and B, Section 6.4, against the text of gr-qc/0301073v2; (B) waves, formula (1), flux, final solve: Sections 5 and 6; (C) the full draft (milestone M2). Reports: reviews/round1_A_solver.md, round1_B_waves.md, round1_C_full.md.

## 2026-12-27T02:49:25Z while round 1 of the reviews runs: two reductions of outside input
- New check_weyl.py (4.5 s): in the fraction field QQ(m,a,r,z), Ric = 0 and the two quadratic curvature invariants of Kerr are Re and +Im of 48 m^2/(r+iaz)^6, identically. So (2.12) is no longer only quoted (Abdelqader-Lake) and sampled at one point. Added to verify/run.sh (11 jobs, all pass) and to Section 11 of the document.
- Appendix A rewritten in two places. (a) A.3: the interior regularity step is now written out with one localized energy inequality (A.10) and difference quotients. (b) A.5: smoothness of the correction is now an L^2 bootstrap with the same inequality and the multiplication rule H^s . H^t -> H^-sigma in dimension 3; the interior Schauder theory for Douglis-Nirenberg systems (a book I had not opened) is no longer used. Index bookkeeping checked by tools/bootstrap_indices.py (holds for m >= 3; m >= 4 is used).
- These changes are after the snapshot given to the round 1 reviewers, so they need a review of their own (round 2).
- README.md written (status: under review). plan.md: P1-P13 marked WRITTEN, review pending.

## 2026-12-27T02:50:53Z literature re-check (three arXiv API requests, 4 s apart; tools/arxiv_query.sh)
- Queries: abs "Penrose inequality" AND "angular momentum"; abs "Penrose inequality"; abs "constraint equations" AND gluing AND Kerr; newest first. Titles and dates only were read.
- Nothing newer than arXiv:2512.06918v4 on the Penrose inequality with angular momentum; the papers of late 2026 with "Penrose inequality" in the abstract (for example 2610.20559, 2611.08609, 2611.33076, 2612.04138) do not mention angular momentum in the abstract search. No overlap with Theorem A found.

## 2026-12-27T03:08:39Z round 1, reviewer B (waves, formula (1), flux, final solve): PASS
- Report: reviews/round1_B_waves.md; own scripts in reviews/scratch_b/. No GAP, ERROR or UNCLEAR item. The reviewer derived (1) in two further ways and measured it with own code on the actual rings (for example ring 1, n = 1e5: (-0.146738, 1.000000) against the limit (-0.146747, 1)), found L_n R_n S - S = 0 in exact arithmetic, integrated the flux exactly (-16 pi and 0), and ran a nonlinear end-to-end test of (2) (agreement 7e-10; the correction W was not part of that test).
- Six TYPO-level findings, all fixed: undefined b_0 and E_i; double use of delta (tube half-width is now ell), e_1, e_2 (entries of q_i are now kappa-hat_i) and p (angular momentum is now j); wording of checks 5 and 7; two docstrings with old numbers.
- All 11 checks re-run after the edits: pass.
- Waiting for reviewers A (solver) and C (full draft).

## 2026-12-27T03:13:46Z round 1, reviewer C (full draft, milestone M2): PASS AFTER MINOR FIXES
- Report: reviews/round1_C_full.md; own scripts in reviews/scratch_c/. "I found no error in the mathematics and no step that breaks Theorem A." Independent confirmation in a Kruskal-type chart of Section 10 (H(S_eta) = eta h + ..., theta_+ = 0, theta_- < 0).
- MINOR findings and what was done: F1 "outermost" was not defined and domains that cross S were not covered: definition added in Section 1, Section 7.2 rewritten for every domain that reaches M_+. F2 "enclosure" was not defined and unbounded sets of finite perimeter were not covered: definition added, Section 7.3 extended (coarea cut), new (7.4). F3 list of textbook facts incomplete: complete list in Section 11 ("What the proof rests on") and A.6. F4 Section 9: coordinates, eta(eps) -> 0 for item 4, and the class of data are now stated. F13 some scripts printed values without a test: every script now prints True/False per statement (53 statements), run.sh is strict; a copy with two planted errors made it fail as it should.
- TYPO findings F5-F12: all fixed (norm of the projection in (4.2); explicit E^{ij}, now tested by check 2 on a random background; smoothness at the axis shown; wording in 4.3 and 6.4; foliation in Section 10).
- Check 9(b) is now quantitative: h recovered from theta_- of the cut v = const in ingoing Kerr coordinates to 15 digits (0.422668419148337 at theta = 0.3).
- run.sh: 11 jobs, ALL CHECKS PASSED: 53 statements tested, 10 s.
- Reviewer A (solver) still running. Round 2 will cover the rewritten parts (A.3, A.5, A.6, 7.2, 7.3, 9, 11).

## 2026-12-27T03:18:35Z reviewer C's final version of the report (amended after 03:10)
- F3 (two more textbook facts), F10 (one more sentence) and F13 (check 8) were extended; all three additions are now covered. The reviewer's three planted errors (wrong coefficient in R1, wrong lapse in the flux, 47 instead of 48 in (2.12)) are now flagged by checks 4, 7, 8.
- Own re-reading while waiting: Section 4.4 now says why the source's solution lies in the uniqueness ball (CD Proposition G.1, pp. 77-78, gives the bound uniformly in the base data); A.3 covering radii corrected (charts have bounded distortion); Section 9: remark that the usual Penrose inequality is respected.

### 2026-12-27T03:22:28Z — cross references, idea paragraph
* Added a short paragraph "Idea of the proof" to Section 1 (`parts/00_head.md`); no change of content.
* New helper `tools/check_refs.py`: every cited section, lemma, proposition, corollary, equation number and check number of
  `solution.md` exists; no duplicate equation tags; no unbalanced $ or braces. The two "unresolved" entries it prints
  (Section 8.9 and (2.13)) are references to the sources (CD p. 57; Beig-Chrusciel), not to this document.
* Re-read the complete document once more (Sections 1-13, Appendices A, B) by hand, with the exponents in A.3-A.6 recomputed: no new problem found.
* Reviewer A (projected solver) has not reported yet.

### 2026-12-27T03:26:36Z — small edits while reviewer A works
* Weight operator of Chrusciel-Delay renamed to Phi_varphi in my own text (Sections 4.4, 6.4, Appendix A), so that it cannot be confused with the density map Phi of (2.2). Quotations keep the symbol of the source.
* Section 1: "future" defined (theta_+ = 0 >= theta_-), with a pointer to Section 10 for theta_- < 0.
* Section 12: one arXiv API request (id_list with 4 identifiers, http 200, 8139 bytes, `sources/related_abs/related.xml`) to open the abstracts of the four related papers again. Descriptions made precise: the theorem of Green-Hollands-Ishibashi-Wald is about asymptotically AdS black holes.
* Briefs for round 2 drafted in `tools/prompts_round2.md`.
* `tools/check_refs.py` after the rebuild: no missing internal reference, no duplicate tag, nothing unbalanced.
* 2026-12-27T03:27:49Z: `tools/check_pages.py` (python3 -I): all page numbers quoted from gr-qc/0301073v2 checked against the text extracted from the PDF. Two entries looked up by hand: the proof of CD Theorem 8.1 is on pp. 36-37 (no string "Theorem 8.1" on p. 37), and p. 57 belongs to Section 8.9 and says "continuity shows existence of an a". Both references are right.
* Section 13: remark that the constants of the weighted solver are huge (e^4000 at the inner edge of C), so that eps_0 from this proof would be extremely small.

### 2026-12-27T03:29:49Z — a caveat in the source about Sobolev bootstraps
* Re-reading the source: pp. 14-15 "In our set-up this does not work, because the coefficients of the equations do not have enough regularity for the bootstrap" and p. 18 "the bootstrap does not appear to work for solutions in Sobolev spaces". Appendix A.5 is a bootstrap in Sobolev spaces, so this had to be examined.
* Result: no conflict with A.5. The reason given is the limited regularity of the coefficients (base data of finite differentiability). For smooth base data the only coefficients of limited regularity are functions of the solution and improve with it. Index count (`tools/bootstrap_indices.py`): all products are in H^(-sigma) for m >= 3, not for m = 2; A.5 starts at m = 4 (k = 2). Independent argument: H^5 x H^6 is in C^(3,1/2) x C^(4,1/2) in dimension 3, so the classical interior theory applies as well (the source does this in CD Proposition 3.17).
* A remark at the end of A.5 and a sentence in Section 4.3 (O3) now say this, with the quotations. `tools/check_quotes.py`: all 10 quoted phrases found in the TeX source.

### 2026-12-27T03:31:59Z — reproduction and rendering
* `bash verify/run.sh` from a copy of `solution/` in another directory: exit 0, 53 statements tested, same True/False lines as the packaged output, 11.8 s wall clock. Copy deleted.
* `tools/check_latex.py` (latex2mathml from PyPI): all 2052 formulas of solution.md and README.md parse; only standard macros.
* README: table "Where the points raised about the earlier package are answered".
* Source, Proposition G.1 re-read: its proof gives ||delta x|| <= 2 C_1 ||delta f|| uniformly in the base data, with delta x in the space on which the inverse acts, as used in Section 4.4.

### 2026-12-27T03:33:17Z — round 2 begins: reviewer E (full document, milestone M2)
* Snapshot `reviews/solution_as_reviewed_round2.md` (sha256 2b71b558ecd097ac...), text after all fixes of reviewers B and C, with the notation table (2.5) and the remark on the source's bootstrap caveat (end of A.5).
* Reviewer A (round 1, projected solver) is still running numerical tests. Brief D (second look at the solver) starts when A has reported.

### 2026-12-27T03:36:16Z — typeset copy, and one sentence after the round 2 snapshot
* `pip install --user pypandoc_binary` (pandoc 3.9). `solution/parts/build_html.py` writes `solution/solution.html` (MathML, 818 kB, 0 warnings, 5 tables, 2102 formulas). For this the obsolete macro \rm was replaced by \mathrm in the parts (typesetting only).
* Change made after the snapshot given to reviewer E: one sentence at the start of Section 10 (the corollary also covers a J that is calibrated only on horizon cross-sections that do not meet the bifurcation sphere). A later reviewer has to see it.

### 2026-12-27T03:38:16Z — is there a correction to the quoted source?
* arXiv API request at 03:37 timed out (30 s, 0 bytes). Then two abstract pages, 5 s apart (http 200): gr-qc/0301073 (v2 of 11 Jul 2003 is the latest version; journal reference Mem. Soc. Math. France 94 (2003) 1-103; no erratum mentioned) and gr-qc/0309001 (the authors' follow-up on manifold structures; only the abstract page opened; not used).
* README: suggested order for a human check (six points). plan.md: obstruction notes written.
* 2026-12-27T03:38:57Z: compared the statement with Theorem A of `prior/package/proof.md` (I.2). Items 1-5 are the same; item 4 is stronger here (no continuous symmetry, before: no axial symmetry). The convergence on the end, part of the earlier item 5, was proved in Section 9 but not stated; added to item 5 (second change after the round 2 snapshot).
* 2026-12-27T03:41:09Z: `check_kerr.py` and `check_appendix.py` (random fields) run with three other seeds (11, 222, 3333): all statements True, exit 0. Test copies deleted.
* The quotation of CD Theorem 5.9 and Corollary 5.11 in Section 4.1 compared once more with the TeX source (`grqc.tex`, labels theor:6.9, C6.11): identical in wording and formulas.
* 2026-12-27T03:42:12Z: more changes after the round 2 snapshot: schematic of the shell in Section 3 (plain text), "does not meet S for small eta" in Section 10, wording "table H1-H16" in the introduction, pointer to Section 9 in the proof of item 5.

### 2026-12-27T03:50:16Z — reviewer A (round 1, projected solver) has reported; all findings fixed
* Report `reviews/round1_A_solver.md` (244 lines), on the round 1 text: PASS AFTER MINOR FIXES. Five MINOR and four TYPO findings. Appendix A with Section 6.4 is called complete and correct. The reviewer re-derived Appendix A and checked the identities with their own code (residuals <= 4e-15; (A.11) to 2.3e-15; Lemma 6.1 as a bulk integral: -1.0000000000 and -5e-18).
* F1 (a real gap in the FIRST proof of Proposition 4.2): I had used the Hölder part of the source with equal exponents s = t = 1. The argument of the source needs t < s: (CD 5.13)=(CD B.4), p. 61, with Definition 3.12, p. 16, asks that x^(-3) e^((t-s)/x) is bounded; and (CD 3.25), p. 17, asks that the integral of x^8 e^((2s-4t)/x) near x = 0 is finite, so t >= s/2. I checked both conditions myself in the source. Repair: s = 1, t = 1/2 (new paragraph "The Hölder exponent t" in 4.1, H11, H12, (O3)). The second proof (Appendix A) does not use this and is not affected.
* F2: the weight conditions of the abstract theorems of the source were not in the table. New row H17. The table of milestone M1 is now H1-H17.
* F6, F7, F9: one sentence each (identification of vectors and covectors by g_*, regularity statement applied to eps*y(tau), patching of local Killing fields in Appendix B). F3, F4, F5, F8 had already been fixed after the reports of B and C.
* Not checked by A: Section 5, Sections 7-10, the flux proof of Lemma 6.1 (only its value), Morrey's book, the full proofs of CD Theorem 3.6 and Proposition G.1. A saw the older version of A.5 (Schauder estimates); the present A.3, A.5, A.6 (L2 bootstrap) have to be read by a new reviewer (D).
* One long inline command (heredoc script that would have written the edits) was refused by the harness and did not run. The edits were made with script files instead: `tools/apply_fixes_A.py`, `apply_fixes_A2.py`, `apply_fixes_A3.py` (run once each). Rebuild: pandoc 0 warnings, `tools/check_refs.py` clean.
* New paragraph in Section 11 on the reviewer's eigenvalue computation (evidence only). Before the text is frozen I re-run that computation myself; see the next entry.

### 2026-12-27T03:57:48Z — eigenvalue evidence re-run and corrected; reviewer D started
* I re-ran reviewer A's Galerkin code (`reviews/scratch_a/a8_chunk.py`) before citing it. First run (mesh h = 0.25, angular degree 4): 2.9e-9 and 2.3e-7 as smallest values, NOT the 2.9e-10 and 3.4e-9 of the report. Angular degrees 6 and 8 gave the same, so the angular resolution was not the reason.
* Reason: the radial mesh. With h = 0.125 all values of the report are reproduced exactly. With h = 0.0625 (cut-off x = 0.06, azimuthal number 0): 1.2e-14, 1.8e-11, then 5.85e-8, 5.4e-7. So two values tend to 0 and the third has converged (5.87e-8 at h = 0.125, 5.85e-8 at h = 0.0625). Azimuthal numbers 1, 2, 3: smallest 4.06e-9 (same at h = 0.0625), 5.49e-7, 2.54e-6.
* I compared the code with (CD 2.4), with the change of variables dr = x^2 d sigma and with the measure, by reading it: correct.
* Section 11: paragraph rewritten with my converged numbers, marked as evidence and not proof. Code and outputs copied to `solution/verify/evidence_eigenvalues/` (not part of `run.sh`; 1 to 3 minutes for each value of m).
* While these ran I re-read Sections 2, 4, 5.1-5.6, 6, 7-9 and Appendices A, B line by line. No new error found.
* Rebuild: pandoc 0 warnings; `check_refs.py` clean; `check_latex.py` 2192 formulas, 0 problems.
* Snapshot for reviewer D: `reviews/solution_as_reviewed_round2D.md`, 892 lines, sha256 a4743465ac33487b... Brief: `tools/prompt_round2_D_final.md` (given inline). Reviewer D started at about 03:58 UTC. Reviewer E is still running.

### 2026-12-27T04:05:10Z — correction: an unfair remark about the source removed; first proof made independent of the Hölder statements
* CORRECTION of my own text (and of the entry of 03:50 above). In the repair of finding F1 of reviewer A, I had written in Section 4.1, in the README and in plan.md that "the argument that the source indicates does not cover t = s". This is unfair to the source. On p. 26, just before CD Proposition 5.10, it says that e^(s/x) can be replaced by x^(2a) e^(s/x) in CD Theorem 5.9 ("we leave the details to the reader") and that this is needed for the passage to Hölder spaces. With psi = x^n e^(-t/x), which matches the Sobolev weight x^(-n) e^(t/x) printed in CD Proposition 5.10, the interior estimate holds with equality.
* Found by re-reading p. 26 while waiting for the reviewers. Checked by exponent bookkeeping (`tools/check_hoelder_weights.py`): for psi = x^n e^(-t/x) the conditions (CD B.4)/Def. 3.12, (CD 3.20), (CD 3.25) hold for t = 1/2, 1, 2; for psi = e^(-1/x) all three hold for t = 1/2 and 3/4 and fail for t = 1/4, 1, 5/4.
* What was and what was not wrong: the restriction 1/2 <= t < 1 for the weight psi = e^(-1/x) that I keep is right, so the mathematics of the first proof was right after the first repair. The remark about the source was wrong.
* Final repair: Section 4.1 now describes what the source says and how I read CD Proposition 5.10. The first proof of Proposition 4.2 no longer uses the Hölder statements at all: from the source it takes existence (CD Theorem 5.9), the uniform isomorphism (CD Theorem 3.6) and the bound of CD Proposition G.1; smoothness on the closed shell, flatness at its boundary and item 4 come from Section A.5. Rows H2, H11, H12 and (O3) adapted; README, plan.md, reviews/README.md corrected.
* Rebuild: pandoc 0 warnings, references clean, 2204 formulas, 0 problems.
* Consequence for the reviews: reviewer D is reading the snapshot with the wrong remark. The passages changed after that snapshot (4.1 "The Hölder statements", H2, H11, H12, (O3), first proof of Proposition 4.2) have to be read by a further reviewer (round 3, changes only; brief `tools/prompt_round3.md`).

### 2026-12-27T04:12:11Z — statements about sources re-checked; formula (1) tested at the actual tubes
* After the correction above I re-checked my other statements about sources against their text. (O1): fair; the source uses continuity of the finite-dimensional maps on p. 37 (Theorem 3.19 needs it through Lemma 3.18, p. 19) and p. 57 ("continuity shows existence of an a") without proof. (O2), (O3), pages and equation numbers of row H17, Definition 5.3 (H4), Theorem 3.6 ("bounded independently of (K, g)", p. 13), Proposition G.1: right. `tools/check_quotes.py`: 12 of 12 phrases found.
* Two statements made more precise: (a) remark at the end of A.5: the source says on p. 18, for the case "when all the objects at hand are smooth", that a bootstrap does not appear to work in Sobolev spaces; the text now says so. (b) Section 12 and plan.md: Corvino-Schoen prove their Theorem 2 near Minkowski data and add a remark on the changes for the general case; the second half was missing.
* Abstracts of the four related papers read again (`sources/related_abs/related.xml`): my one-line descriptions agree with them, or (Hirsch-Huang) with what the earlier run recorded from the full text.
* Reviewer E (still running) wrote an independent code for the exact wave V_n and tested formula (1) at the two actual tubes of Section 5.7, half-width 1/1000. I ran it again (`tools/rerun_c10/`, 62 s and 52 s): the same digits. Largest relative deviation of q(V_n) from (1): 2.7e-4 at n = 64000 (tube 1), 5.8e-5 at n = 6.4e6 (tube 2). Quotients -0.1468 and 0.0471, as in the table of Section 5.7. Added to Section 11 as an illustration; code and outputs in `solution/verify/evidence_waves/`.
* Text changed after both round 2 snapshots so far: Section 4.1 (Hölder statements), rows H2, H11, H12, (O3), first proof of Proposition 4.2, remark in A.5, two evidence paragraphs in Section 11, half a sentence in Section 12.

### 2026-12-27T04:15:51Z — Reviewer E (round 2, full document): pass after minor fixes
* Reviewer E (round 2, fresh context, full document as of 03:33) has reported: `reviews/round2_E_full.md`. Verdict: Theorem A (items 1-5), the Corollary and Corollary 10.1 all PASS AFTER MINOR FIXES. It was asked to assume a gap; it found no wrong step and no missing step. No FATAL, no MAJOR.
* Findings: (1) the list 'What the proof rests on' is incomplete; Section 2.2 and row H3 cite the floating-point check 1 for 'Kerr is vacuum' (the exact statement is check 11). (2) the proposed inequality and the branch condition are never written out before the Corollary. (3) 'same signed angular momentum' in item 2 has no pointer to its definition. (4) Corollary 10.1 uses terms that are defined for S only. (5) first proof of Proposition 4.2: CD Prop. G.1 bounds the correction, not (Y,N). (6)-(8) typos.
* Its own computations agree with the text; the normalized charges of the exact waves in the two actual tubes at n = 1.6e6 are (-0.146799, 1) and (0.047139, -1), c = 10.034.
* Next: check each finding against the current text and fix it. Reviewer D (solver) is still running.

### 2026-12-27T04:20:04Z — Findings of reviewer E fixed
* All eight findings of reviewer E checked against the current text and fixed (`tools/apply_fixes_E.py`, `tools/apply_fixes_E2.py`, first tried on a copy). None changes a statement of Theorem A.
* Finding 5 is correct. I checked it in the source: on p. 14 CD Proposition G.1 is applied with V_x = the space of (δK, δg), so its bound is a bound for the correction and not for (Y, N), which the first proof of Proposition 4.2 needs. My earlier sentence ("which also gives ||y(b)|| <= ...") was wrong. New argument: contraction y -> y - Df_b(0)^{-1}[f_b(y) + pi_b psi^{-2} Psi(b)] in the ball of radius R_1 of Y_b, with CD Theorem 3.6 for the inverse and Lemma A.4 for the Lipschitz bound of Df_b. This gives existence, the bound and (4.2) from the same two facts.
* Finding 1: the list of inputs in Section 11 is now ordered by section; I went through all sections again to look for further unlisted facts and found none beyond those named by E. The 4-metric is written out in Section 2.2; check 11 now also proves that -N^2 dt^2 + ... + X^2 (dphi + beta dt)^2 is the Boyer-Lindquist form (exact).
* Finding 2: inequality and branch condition copied from the problem text as (1.1).
* Finding 4: Corollary 10.1 now defines the two sides of S_eta, and the function that replaces r in Sections 7.2 and 7.3.
* `bash solution/verify/run.sh`: 54 statements, all True, 12.4 s. pandoc 0 warnings, check_refs: nothing missing, check_latex: 2309 formulas, 0 problems.
* These changes will be read by the round 3 reviewer (changes only).

### 2026-12-27T04:26:09Z — Wave test with one common n; preparation of round 3
* Re-ran reviewer E's test with one common frequency n = 1.6e6 for both tubes (`tools/rerun_c10/common_1.txt`, `common_2.txt`, about 30 s each): same digits. Normalized charges (5.18): (-0.146799, 1) and (0.047139, -1), sum (-0.09966, 0), c = 10.034. The proof fixes one n for both tubes, so this is the relevant case. Added to `solution/verify/evidence_waves/` (`common_n.py`, run again from there, same digits) and one sentence in Section 11. Illustration only.
* Citations of CD Section 8.9 (p. 57) and of the proof of CD Theorem 8.1 (p. 37) looked up again in the page text: right. The page checker had an old entry for (CD 2.9) (p. 6 instead of p. 7); the document gives no page for it.
* `tools/make_round3.py` and `tools/prompt_round3_final.md` prepared: word-level lists of all changes since the two round 2 texts, and the brief for a third reviewer (changes in detail, then one full read).
* Reviewer D is still at work.

### 2026-12-27T04:29:20Z — Typographical replacement of one LaTeX command
* Typography only: `\operatorname{X}` replaced by `\mathrm{X}` with thin spaces in all parts (91 places, `tools/opname.py --go`). Reason: as far as I remember, GitHub's Markdown viewer rejects `\operatorname` and shows an error instead of the formula; not tested here. Rendered text of the HTML version before and after is identical apart from spaces; 2314 formulas, 0 problems; pandoc 0 warnings. The change lists for round 3 apply the same replacement to the older texts, so it does not clutter them; the brief says so.

### 2026-12-27T04:38:01Z — Model test of the projected solver (code of reviewer D), run again
* Reviewer D (still at work) wrote an independent end-to-end test of the solver of Appendix A in a spherically symmetric model (Painlevé-Gullstrand slice of Schwarzschild, 3 < r < 6, one KID, K != 0; 60-digit Galerkin). I read the code and ran it again (`tools/rerun_d7/`, parameters 0.09 0.8 and 0.05 0.5, about 1 and 2.5 minutes): same digits as the reviewer's outputs. Corrections of the iteration 3.4e-2, 4.8e-6, 9.9e-10, 2.0e-13; charge -4 eps (1 + 7.9e-5), the analogue of Lemma 6.1; residual of (4.1) at points with x > 0.28: 3e-3 to 0.16 on the coarse mesh, 1e-5 to 4.3e-3 on the fine mesh.
* Added as `solution/verify/evidence_solver/` and a short paragraph in Section 11, marked as illustration. It is not used in the proof.
* The final status will list "no human has checked the proof" under open_issues.

### 2026-12-27T04:56:40Z — Reviewer D (draft report): no gap; remaining additions made; round 3 started
* Reviewer D (round 2, solver): draft report read at 04:53 (`reviews/scratch_d/draft.md`; the final file is not written yet). Verdicts: Appendix A PASS; Lemma 2.2 with Appendix B, (4.1), Lemma 4.3 PASS; Section 6.4 PASS; first proof of Proposition 4.2 PASS AFTER MINOR FIXES. No FATAL, no MAJOR.
* Its findings 1 (my wrong sentence about the Hölder part of the source), 2 (smoothness for every k with one delta) and 3 (bound for (Y,N), same as E, 5) concern the text of 03:57 and were already fixed. Finding 4 concerns a formula that is no longer there. Finding 5: missing standard facts, now added to A.6. Remarks: pages 50 and 55 of the source looked up and added in (O1); one sentence says that the first proof is not independent of Appendix A (`tools/apply_fixes_D2.py`).
* D recomputed the eigenvalues of Section 11 with an independent code and my x(r): 5.846e-8, 4.059e-9, 5.488e-7 against 5.849e-8, 4.059e-9, 5.491e-7 here; two values go to 0. One sentence added in Section 11.
* D proved "at most two KIDs" independently in exact arithmetic mod 2^31-1 at three points (dimensions 10, 4, 2, 2, 2).
* Checks: 54 statements True; 2343 formulas, 0 problems; 12 of 12 quotations found; pandoc 0 warnings.
* Text frozen as `reviews/solution_as_reviewed_round3.md` (sha256 ee9114b2...), change lists `reviews/changes_after_round2_E.md` (35 changes) and `..._D.md` (21 changes). Reviewer F (fresh context) started at 04:56: every change in detail, then one full read.

### 2026-12-27T05:04:21Z — Own full read of the document; final report of reviewer D
* The final report of reviewer D (`reviews/round2_D_solver.md`) is in: same verdicts and the same findings as its draft; nothing new to fix.
* While reviewer F is at work, I read the whole of `solution/solution.md` once more from beginning to end and re-derived by hand: (2.3), the limit in Section 2.3, the proof of Lemma 2.2, (5.4)/(5.5), (5.9)-(5.11), formula (1) from (5.5), (5.17), (5.19), (6.5), (6.7)/(6.8), (7.1), the first effect in Section 10, (A.2), (A.3), the index counts of A.3 and A.5, and the multiplication rule of A.6. No error found.
* One gap in the presentation: the weighted Hölder spaces in the quoted statements (CD Prop. 5.10, Cor. 5.11) were not defined. Definition added in Section 4.1 from pp. 58 and 27 of the source; the proof does not use these spaces. This is a change after the text that reviewer F reads.
* plan.md: obstruction note added on CD Proposition G.1 (bounds (delta K, delta g), not (Y, N)); row P15 updated.
* Checks after the change: pandoc 0 warnings; 2350 formulas, 0 problems; references complete.

### 2026-12-27T05:16:09Z — Related work and small clarifications while reviewer F is at work
* Section 1: one sentence added (sets described by r alone are subsets of M_+; r is also defined on the other side of S).
* Section 12, related work: compared with the review of the earlier package (`prior/review.md`, `prior/checker_limits.md`) and with `prior/package/proof.md`, Section I.9. Added Huang-Schoen-Wang, arXiv:1008.4996 (abstract page opened, `sources/abs_1008.4996/`). Opened the arXiv source of Green-Hollands-Ishibashi-Wald, arXiv:1512.02644 (`sources/ghiw_src/`), and quoted their remark in the introduction that "by the same construction, we could obtain another perturbation" of negative energy "whenever $T^a$ is spacelike": the negative-energy wave in the ergoregion is anticipated there, and the document now says so. README adapted.
* `reviews/briefs.md`: the briefs given to the six reviewers, copied from the session record.
* `tools/check_tables.py`: every table row in the HTML version has the right number of cells.
* Network: two requests to arxiv.org (05:14:51 and 05:15:27).
* All of this is after the text that reviewer F reads (`reviews/solution_as_reviewed_round3.md`); no step of the proof is touched. Reviewer F is still at work.

### 2026-12-27T05:34:29Z — Round 3 finished; Theorem A is unconditional; milestone M2
* Reviewer F (round 3) finished at 05:31: `reviews/round3_F_changes.md` (128 lines). Verdict: PASS for Theorem A items 1-5, the Corollary and Corollary 10.1; "Is Theorem A proved unconditionally? Yes."; PASS AFTER MINOR FIXES for the document. No FATAL, no MAJOR; 5 minor, 13 typographical findings. F redid all changed passages and the whole proof by hand, ran the author's 11 checks from a private copy, and wrote own codes: Section 10 at finite eta in coordinates regular on the bifurcation sphere (50 digits; H(S_eta)/eta agrees with the formula to 6 digits), Lemma 6.1 (-0.99999 at eps = 1e-4), formula (1) for the raw wave in three cases, 200 random metrics for the matrix of Lemma 5.2.
* All findings fixed (`tools/apply_fixes_F.py`, 27 replacements, first tested without writing). The only additions with mathematical content follow the reviewer's own proposals: t - eta f is a time function (so Theorem A does not need the reduction to acausal hypersurfaces in Appendix B), eta(eps) -> 0 in Section 8, a formula for the leaves in Section 10, the reason for (CD B.1) in row H17.
* The reviewer could not read the problem file. I compared (1.1) and its hypotheses with the problem statement in task.md: they agree.
* Hirsch-Huang, arXiv:2510.10306: source opened (`sources/hh_src/`, one request at 05:30:50); the statement used in Section 12 is Theorem 7 and the paragraph after it.
* Claim switched to "unconditional" in solution.md, README.md, plan.md and status.json (`tools/finalize_texts.py --go`, `tools/write_status_final.py --go`), after the review and after all findings were fixed.
* **Milestone M2 reached** (due 13:51 UTC). M1 was reached before 02:36 UTC (due 07:51 UTC). No milestone was missed.
* Final checks: `bash solution/verify/run.sh` 54 statements, all True, exit 0; 2404 formulas, 0 problems; 12 of 12 quotations found; no unresolved internal reference; pandoc 0 warnings.
* Changes made after the text that F read: `reviews/changes_after_round3.md` (21 places, wording and the additions named above). They were not reviewed again.

### 2026-12-27T05:35:41Z — End of the run
* README.md and status.json now name the two real errors that the reviews found in the first proof of Proposition 4.2 (round 1: weights with equal exponents t = s; round 2: CD Proposition G.1 cited for a bound on (Y, N)). Both passages were replaced before the final review; the direct proof in Appendix A was not affected.
* Rebuild of `solution/solution.md` gives the identical file (sha256 107cb4970d8ed2d5...). The canary line of task.md occurs in no other file.
* State at the end: M1 and M2 done; optional strictly future cut done (Corollary 10.1); no open finding. Open issues in status.json: no human check; eps_0 not quantified, one parameter value only.
* I stop here, about 20 hours before the deadline. The target is reached, and the instructions exclude side results.

### 2026-12-27T05:38:51Z — Round 4 started: review of the exact final text
The run goes on. The last entry said that I stop; the stop hook asked me to continue with the next unfinished item.
Every row of plan.md is done, but one thing was still open: the text was edited after the third review (21 changes), and nobody
had read the edited version. So a fourth review with fresh context was started on the exact final text.

- Before freezing the text I checked the order in which the constants are chosen (is anything chosen in terms of something
  that is fixed later?). I found no circularity. The order was not written down in one place, so I added the paragraph
  "Order of the choices" at the start of Section 6.2. That is change 22.
- Frozen text: `reviews/solution_as_reviewed_round4.md`; list of changes: `reviews/changes_after_round3.md`.
- Question to the reviewer: do the pieces fit together (hypotheses of each lemma at each place of use, order of the choices,
  the 22 changes, compatibility with known theorems, a cold read). Report will be `reviews/round4_G_joints.md`.
- No new results are planned.

### 2026-12-27T05:58:18Z — Numerical test of Proposition 4.2 on the Kerr shell
Numerical test of the projected solver on the Kerr shell itself (evidence, not part of the proof), done while the fourth review runs.

- Why: I compared the lists "what I did not check" of the six reports. Every part of the proof was re-derived by at least one
  reviewer, but four of them (A, B, C, E) say that the nonlinear projected solve of Proposition 4.2 was never computed on the real
  background. The stored model run has spherical symmetry and one KID only.
- What: `solution/verify/evidence_kerr_solver/kerr_solver.py`: axisymmetric data on the shell of the text, K != 0, both KIDs, fields
  depending on r and z; base data of Section 3 without the waves. The matrix of L_0 is reviewer A's code, everything nonlinear is new code.
- Result: the iteration of A.4 contracts with a factor proportional to eps (corrections 4.2e-1, 9.2e-6, 3.3e-11 at eps = 1e-4);
  charges/eps = (-0.9999965, 0.0000000), Lemma 6.1 says (-1, 0); if a is kept fixed: (-0.9999966, 0.6000000), expected (-1, 0.6);
  (4.1) holds pointwise up to 2.1e-4 for 1.95 < r < 21.4.
- Failed attempts, for the record: the first version diverged. Cause: the pointwise residual uses four derivatives, the matrix two on
  each side; with the C^4 function x(r) of the old code the quadrature errors are larger than the small eigenvalues of L_0 (about 6e-8).
  With an analytic x(r) both forms agree to 3e-6 and the iteration works. This concerns the test code only; in the proof x is smooth.
- Also: README.md, step 4 of the method: the sign with which the waves enter is now stated ("minus its own pair"). The proof had it right.

### 2026-12-27T06:06:49Z — Numerical test, part 2: the last step in the axisymmetric class
Second part of the numerical test (case V of `kerr_solver.py`): the last step of Section 6 with real data, in the axisymmetric class.

- An axisymmetric perturbation of size s is added to Kerr in 5.5 < r < 9.5; the mass of the outer Kerr end is adjusted (same m*a) until both
  charges vanish. Then the corrected data are vacuum (Lemma 4.3). Largest |Psi| on the shell: 2.8e-4 before, 1.5e-9 after (s = 0.002).
- The outer mass is 1 + 5.48 s^2. It goes up. That is the sign one expects for axisymmetric perturbations; a negative value would have
  pointed to a sign error in the chain (charges, Lemma 6.1, energy of a perturbation).
- The code has a self-test (difference formula against the definition for large perturbations; constraint map against reviewer A's code): 2e-14.
- All outputs were produced again with the final version of the script; no digit changed.
- I decided against a full three-dimensional run with the high-frequency waves. It would test nothing that is not already covered by the
  separate tests (charges of the waves; solver; last step), and it would be a project of its own.

### 2026-12-27T06:20:28Z — Round 4 finished, findings fixed; an error in the new test found and corrected; round 5 started
Round 4 is finished (report `reviews/round4_G_joints.md`, 06:09): PASS for Theorem A items 1-5 and for the Corollary; PASS AFTER MINOR FIXES for
Corollary 10.1 (wording). "Is Theorem A proved unconditionally? Yes." The reviewer checked 43 uses of a statement away from its proof and found no place
where the pieces do not fit. Seven minor and six typographical findings, all fixed (details in `reviews/README.md`).

- The most useful finding is F4: the text now says what the Corollary does not cover, a J that also depends on the exterior of S.
- Round 4 also confirmed all changes made after round 3, including the paragraph on the order of the choices.

An error in my new numerical test, found by an independent check of my own and corrected:
- I wrote `check_export.py`, which takes only the values of the corrected g and K and recomputes the constraints with other formulas. For case V it found
  1.05e-5 where the solver had reported 1.5e-9.
- Cause: the profile of the perturbation, a sixth power of a quadratic polynomial, was evaluated from its expanded form of degree 12, with rounding errors
  of about 1e-5. The Taylor coefficients used by the solver were then not those of a smooth function. My first explanation (elements that contain
  a breakpoint of the cut-off) was wrong; comparing both codes node by node showed the real cause.
- After the correction both codes find 1.47e-9. Cases J and A do not use this profile; their outputs did not change by a digit.

A short fifth review was started at 06:20: only the new test and the 18 edits made after round 4 (`reviews/changes_after_round4.md`).

### 2026-12-27T07:40:53Z — Round 5 finished: the numerical test is confirmed, its limits are now stated; one sentence in Section 9 was false as written and is corrected
Round 5 (reviewer H: only the new numerical test and the 18 edits made after round 4) is finished. Report `reviews/round5_H_evidence.md`. No fatal or major finding, none concerns
a step of the proof. The numbers of the test are right and support what Section 11 claims, inside the axisymmetric class. Seven minor and two typographical findings; all fixed.

What was wrong or missing in my texts:
- Section 9, *Scope*, and Section 13 (added after round 4) said "The Corollary excludes every J that is determined by the data at S". Without the condition "with the Kerr-Newman value on Kerr-Newman
  horizons" this is false (J = 0). The Corollary itself has the condition. Corrected there and in README.md.
- I had called the two codes of the test independent. Their routines for the geometry (inverse metric, Christoffel symbols, Ricci tensor, covariant derivatives) are the same up to names; I had written mine after
  reading reviewer A's. Now stated. `check_export.py` and the reviewer's own program use other formulas and confirm the result.
- To leading order the charges do not depend on the correction (that is Lemma 2.1). With no correction at all the code gives (-0.9999911, 0). So the charges test Lemmas 2.1 and 6.1, not the solver. The solver is
  tested by the contraction and by (4.1). Now stated.
- Cases J and A have an extra symmetry; only N and Y^phi occur. In case V all four components occur; the script now prints (4.1) there as well (largest relative error 6.2e-2, on a finer mesh 2.9e-2).
- I had written to the user that the test never uses two of the four components. That is true only for cases J and A; corrected at once.

A gap of the test, closed: the reviewer planted 23 errors. Five were not detected by any output: four errors in P_0^*, and a harmless O(eps) change of the measure in the charges. `selftest.py` has two new parts: P_0^* is the adjoint of the linearized constraint map on general
backgrounds (relative difference at most 3e-14), and the matrix of L_0 is the integral of |T_0 y|^2 for all four components (below 1e-15). They show the four errors and two others.

The x(r) of the text: with an x(r) close to it the script did not work on the standard mesh. My first two explanations (quadrature; the map r(sigma) too coarse) were incomplete or wrong. The cause is resolution: near the bend
of x(r) the correction varies fast. On finer meshes the iteration contracts and the charge is right (-0.9999967 for a bend of width 0.1; reviewer H, with a C^infinity function that is equal to the distance near the
boundary: -1.0000033 at mesh width 0.05). The option XBEND was added to the script. With 0 iterations the script ended with a KeyError; fixed.

Own full re-read of the document during the round: no mathematical error. One addition: the Corollary now says that it answers the stricter version of the problem (issue #6270 in the problem file), and
"modulus of the angular momentum of the designated end".

All outputs of the test were produced again with the final scripts. Cases J and A: no digit changed. The changes after round 5 (`reviews/changes_after_round5.md`) were not reviewed again.

### 2026-12-27T08:17:01Z — Round 6 finished; ten small findings fixed; one more run; own re-read; last check started
Reviewer I (round 6) checked exactly the changes made after round 5. Report `reviews/round6_I_changes.md` (08:06). No fatal or major finding; nothing touches the proof; the repairs of F1–F9 are made. Ten small findings, all on the
description of the numerical test or on the wording of the scope: five minor, four typographical, one of wording. All are fixed (`tools/apply_fixes_I.py`, `tools/apply_readme_bif.py`, patch 15 in `tools/kerr_solver_dev/`); list in `reviews/README.md`.

Three of them were real errors of mine in sentences on the evidence:
- "An error in the lower-order terms of P_0^* does not spoil the final data" is false if the iteration does not converge (reviewer I planted such an error). Condition added.
- "Two other programs confirm this" covered four values; they confirm two of them (one more is confirmed by one program).
- "This is resolved for x ≥ 0.06": when I compared the printed values on the three meshes, some values at x = 0.06 still differ by up to a factor of 10. Correct is x ≥ 0.08 (10 % agreement). The reviewer had seen only a part of this.

New run (307 s): the solver with an x(r) close to the one of Section 3 on a finer mesh (h = 0.12). The largest relative error of (4.1) for 1.95 < r < 21.4 is 1.4e-3, after 43 (h = 0.3) and 1.1e-1 (h = 0.2). So this test is now resolved. The two older
runs with this x(r) were repeated, because the first line of the output now names the option: all other digits are the same.

I read `solution/solution.md` once more from the first to the last section (except the comparison with the literature, which had not changed): no error found. By hand I recomputed, among others, the signs in (2.7), (5.5) and (6.8), the ring value κ₁ and the sum κ₁ + κ₂, the first variation in Section 10, the exponents in
(A.5), (A.11), (A.12) and in the bootstrap of A.5.

`verify/run.sh`: 54 statements, all passed, exit 0. Text checks (references, formulas, tables, quotations, page numbers, numbers of the evidence paragraph): no problem.

A slip in the procedure, to be complete: at 07:40 I replaced the folder of the numerical test when the report file of reviewer H had appeared, but before H had finished. H worked from a snapshot, so nothing was lost, and H also looked at the new version.

Next (P20): a last fresh reader compares the sentences changed today after 08:06 with the outputs. No new computation, 15 minutes. Reason: twice a false sentence came in through an edit made after a review.

### 2026-12-27T08:48:19Z — Round 7 finished, last runs, final state (P20)
Reviewer J compared exactly the sentences changed after round 6 with the outputs and the reports. Report `reviews/round7_J_last_edits.md` (08:27). No fatal or major finding; nothing touches the proof; every number in the changed passages agrees with
the outputs. To the direct question whether the Corollary justifies "the answer to the first question of the problem is negative in its stricter version": yes. Eight small findings (three minor, three typographical, two of wording), all fixed, mostly with the
reviewer's own wording (`tools/apply_fixes_J.py`, `tools/apply_xtext_J.py`); list in `reviews/README.md`. I added "if no further condition is put on the exterior" to the sentence on the first question.

Finding J2 (my last run used an x(r) that is only close to the one of Section 3) led to four more runs with a C^infinity function that has the properties of Section 3 exactly (new option XBEND=text, patch 16; the function is checked against 60-digit
arithmetic). Result, case J, eps = 1e-4, x_min = 0.04, degree 9 in z, splines of degree 11, h = 0.2 / 0.12 / 0.08 / 0.05 (2, 4, 6 and 9 minutes): first contraction factor 9.1e-2 / 2.6e-3 / 2.8e-4 / 1.8e-5; first charge / eps -0.9473175 / -0.9982133 / -0.9998160 / -0.9999957; largest relative error of (4.1) for 5 < r < 10: 1.3 / 2.4e-3 / 1.5e-4 / 1.2e-4, and for 2.2 < r < 5, where part of the bend of x(r) lies: 5.7e5 / 2.8e5 / 5.1e4 / 1.2e4 (part of the outer bend, 10 < r < 21.4: 1.4e6 / 6.0e5 / 2.5e5 / 2.4e4). So the iteration contracts and the charge approaches the expected value, but (4.1) is not resolved in the bend.
So the numerical test with exactly the weights of the text is only partly successful: this is a limit of the uniform mesh, and it is said in Section 11. The proof does not use any of these runs.

With the new version of the script the cheap case J, the self-test and the coarse run with XBEND=0.1 give the stored outputs again, digit for digit.

Two runs that I had started at 08:28 were stopped by me at 08:30, because the mesh was built too slowly; restarted with a faster version of the same function.

The table in `reviews/README.md` was broken (blank lines before the rows of rounds 5 and 6); repaired. `tools/check_md_tables.py` looks for this in all files.

The sentences changed after round 7 were compared with the outputs by a script (`tools/check_sec11_numbers.py`) and read by me, but not reviewed again.

State at the end: both milestones done; Theorem A proved without conditions in one self-contained text; the optional corollary on a strictly future cut is included; no finding is open. No human has checked the proof. Nothing was published.

### 2026-12-27T08:50:47Z — P21: a dedicated review of the horizon argument
All items of plan.md were done at 08:48 and 17 hours are left. I looked for the weakest point in the coverage of the reviews instead of adding results. Two gaps:

* The horizon argument (Section 7), which the target names as one of its parts, and what is built on it (Sections 8, 9, 10) were read four times as part of the full document (C, E, F, G), but no reviewer had them as their own step. The solver had two such reviewers (A, D), the waves one (B).
* The two passages of the text changed after round 7 (Section 9, scope; Section 11, four new runs) were read only by me.

New item P21: a fresh reviewer (K) gets exactly this step and these two passages. Brief: `tools/prompt_round8.md` (also in `reviews/briefs.md`), frozen text: `reviews/solution_as_reviewed_round8.md`. Before that I read Sections 7 to 10 again myself and found no error. No new results are planned.

### 2026-12-27T09:21:50Z — Round 8 finished: no gap in the horizon argument (P21)
Reviewer K (round 8, the horizon argument as the only step) finished at 09:14. Report `reviews/round8_K_horizon.md`. No gap found. PASS for item 1 near S, item 3 (outermost, strictly area-minimizing), the Corollary and Corollary 10.1; PASS AFTER MINOR FIXES for item 4 and the paragraph
on exterior conditions, both because of one point: Section 8 said that the data without symmetry are close to the old ones in C^2, but item 5 and Section 9 need every C^k. The claim is true (smooth dependence on the parameters on a compact set); the text now says so. Eight findings in all
(four minor, four typographical), all fixed, mostly with the reviewer's wording (`tools/apply_fixes_K.py`); list in `reviews/README.md`, word-by-word list in `reviews/changes_after_round8.md`. The two passages changed after round 7 are correct; for two numbers the reviewer could not find
the source, it is now named.

Before two formulas proposed by the reviewer went into the text I checked them with my own code (`tools/round8/check_K_formulas.py`): the reason for the inequality in (7.1), and the direct formula for the second effect in Section 10.

What the reviewer computed independently: Kerr in Kruskal-type coordinates and the induced data near S; Section 10 at three finite values of eta; the KID equations for Taylor jets without Appendix B (dimension 2, and 0 for N = 0 on the graph of Section 8); the weighted norm of Section 9; random competitors for 7.2 and 7.3.

To be complete: the reviewer reported that they ran `rm -rf __pycache__` in their own scratch folder, although the brief forbids deleting. According to their listing no such folder existed, so nothing was removed. Outside their folder and the report, only files of mine changed in that time.

Own checks during the review, no change of the proof:
* Section 12 against the stored sources: the two quotations from Green et al., Theorem 7 of Hirsch-Huang and the paragraph after it, Theorem 2 of Corvino-Schoen and the remark on the general case, (A.2) of Abdelqader-Lake, Case 2 of Beig-Chrusciel, the abstracts, the journal data of Chrusciel-Delay: all as stated.
* The three other paragraphs of Section 11 on numerical evidence against their outputs, by a new script (`tools/check_sec11_evidence.py`): all numbers agree. One sentence in `solution/verify/evidence_eigenvalues/README.md` was not exact (changing lmax from 4 to 6 changes the seventh eigenvalue by 0.05 %, not only "the last digit
shown"), and the two outputs for lmax = 4, h = 0.25 were missing there; corrected and added.
* `solution.html`: structure and formulas complete (`tools/check_html.py`). `verify/run.sh` from a copy in another folder: all 54 statements, same output.

After the fixes: `verify/run.sh` exit 0, 54 statements; all text checks without a problem.

The changes after round 8 were not read by a reviewer: they are the reviewer's own wording, two formulas checked by a script, and one quotation compared by a script. All items of plan.md are done.

### 2026-12-27T09:23:22Z — P22: a second dedicated review of the waves and the final solve
New item P22, the last review. When I listed which reviewer had which section as their own step, the picture was: solver two (A, D), horizon one (K), waves and final solve one (B, in round 1), plus five full reads. In the solver the second dedicated review found an error that the first one had missed. So the waves and the
final solve (Sections 5 and 6: formula (1), R1-R6, degree argument), which are the core of the construction, get a second dedicated reviewer (L), on the final text. The same reviewer checks the ten passages changed after round 8. Brief: `tools/prompt_round9.md`; frozen text: `reviews/solution_as_reviewed_round9.md`.

Before that I derived Sections 5 and 6.1 to 6.3 again line by line (Gauss equation with the test case of round spheres, both second-order rows, the weights of the 24 x 24 system, the transposition, the path argument, the order of every term in (2), the inverse matrix and the degree): no error.

### 2026-12-27T09:47:23Z — Round 9 finished: no error in the waves and the final solve (P22)
Reviewer L (round 9, the waves and the final solve as the only step, on the final text) finished at 09:46. Report `reviews/round9_L_waves.md` (09:45). No error found: PASS for Proposition 5.1 (formula (1)), Section 5.7, Lemma 6.1, Sections 6.2 and 6.3 and Section 6.4, each given the solver. With their own code, and
without using formula (1), L obtained from the nonlinear constraint map the charges (-0.146846, 0.999998) for the exact wave in tube 1 (n = 64000; formula (1): (-0.146855, 1)) and (0.047105, -1.000000) in tube 2 (n = 1.6e6; formula (1): (0.047095, -1)), and for the interpolation (-1.0000000000, 0).

The review of my ten edits after round 8 was useful: two of them claimed a little too much. (a) Section 8 said that the changed data "depend smoothly on (eta, epsilon), also at epsilon = 0"; this is true where they are changed, which is all that is used, but false for the data as a whole. (b) Section 10 gave incomplete reasons for a
correct formula. My script had tested the formula, not the reasons. Both are repaired with the reviewer's wording, and so are three typographical points and a list of small gaps in the notation (`tools/apply_fixes_L.py`; word-by-word list `reviews/changes_after_round9.md`).

After the fixes: `verify/run.sh` exit 0, 54 statements; references, formulas, tables, HTML version, quotations, page numbers and the numbers of all paragraphs on numerical evidence: no problem. L changed nothing outside their folder and the report.

Coverage now: every part of the proof had at least one reviewer with this part as their own step (solver A and D, waves and final solve B and L, horizon K) and five full reads or reads for consistency (C, E, F, G and mine). All items of plan.md are done, no finding is open. The changes after round 9 are in the reviewer's own wording and were not
reviewed again. I stop here: a further round would only polish the wording. No human has checked the proof. Nothing was published.

### 2026-12-27T09:51:40Z — P23: a dedicated review of the gluing step on the final text
New item P23. My last entry said that I would stop; I had not listed one thing. The gluing step is the target of this run (item 1), and the two reviewers who had it as their own step (A, D) read it only in rounds 1 and 2. Both found a real error in the first of its two proofs. After that this proof was rewritten, and since then it was
only part of two full reads (F, G). The waves and the horizon have both had a dedicated reviewer on the final text; the gluing step has not. So reviewer M gets exactly this: the quotation, the table of hypotheses, the kernel, both proofs of Proposition 4.2 (Section 4, Appendices A and B), Section 6.4, and the ten passages changed after round 9. Brief: `tools/prompt_round10.md`; frozen text: `reviews/solution_as_reviewed_round10.md` (identical to `solution/solution.md` at 09:49).

Before that I read Section 4.1 to 4.4 and Appendix A again in full and derived (A.2), Lemma A.1 (a) to (c), Step 1 of Lemma A.2, (A.5) and the contraction estimates again by hand: no error.

### 2026-12-27T10:36:44Z — Round 10 finished: no gap in the direct proof of the gluing step; a slip in the printed proof of the source found and corrected (P23)
Reviewer M (round 10, the gluing step as the only step, on the final text) finished at 10:32. Report `reviews/round10_M_gluing.md` (10:30). To the question "Is Proposition 4.2 proved unconditionally?" the report answers: "Yes, by Appendix A." No gap was found in the direct proof. PASS for the quotation, the kernel (Lemma 4.1, Lemma 2.2, Appendix B), Appendix A, Lemma 4.3, Section 6.4 and
all ten passages changed after round 9; PASS AFTER MINOR FIXES for the table (row H14) and for the first proof.

Main finding (F1), new to me: one step in the printed proof of the source is not correct for base data other than the reference data. Theorem 3.6 of Chrusciel-Delay, which the first proof uses, refers to the proof of their Theorem 3.4 (p. 12). There the weak equation (3.7) is stated for all test fields, but a minimizer on the complement of K_0 satisfies it only for test fields in that complement.
The theorem stays true (the equation holds up to an element of K_0, which is smooth). I checked the slip in the source, derived the correction again and tested its algebra in a finite-dimensional model (`tools/round10/check_O4.py`: residuals 2e-14; the correction term is not zero for b different from b_*). It is now point (O4) of Section 4.3, with the correction in Section 4.4. The direct
proof is not affected, because it solves the linear equation only at the reference data.

Row H14 of the table was not complete: two hypotheses of the abstract theorems behind the quoted theorem (a condition on Ric(g_0), and the differentiability of the nonlinear map) had no row. Both hold; the row is completed. So the table of milestone M1 is complete only since 10:34. The other findings are wording. All are fixed (`tools/apply_fixes_M.py`, `apply_fixes_M2.py`; word-by-word
list `reviews/changes_after_round10.md`, 12 places).

After the fixes: `verify/run.sh` exit 0, 54 statements (screen output: `tools/last_run_1037.txt`); references, formulas, tables, HTML version, quotations, page numbers (three new ones added to the script) and the numbers of the paragraphs on numerical evidence: no problem. M changed nothing outside their folder and the report.

Coverage now: each of the three parts of the proof had a reviewer with this part as the only step on the final text: horizon K (round 8), waves and final solve L (round 9), gluing step M (round 10); before that A and D (gluing step), B (waves), and four full reads (C, E, F, G). The changes after round 10 are in the reviewer's wording apart from names of variables and connecting words, and were not
reviewed again. All items of plan.md are done, no finding is open. No human has checked the proof. Nothing was published.
