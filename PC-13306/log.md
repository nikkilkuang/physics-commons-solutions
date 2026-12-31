> **Header note (added for the submission).** This is the run's raw work log (append-only, times from `date -u`),
> unchanged below the line. It records intermediate states and claims that were later changed, among them the claim
> "none yet" until 15:23 UTC. "The brief" means the run's instructions, which are not included; `src/` (the run's
> downloads) is not included in this folder either. The last entry is of 19:19:40 UTC; the run ended by itself at
> 19:20:31 UTC.

---

# Work log — PC-13306

All timestamps are from `date -u`.

## 2026-12-31T14:30:45Z — start
- Read task.md. Downloaded arXiv:2509.01687 source (e-print, 119131 bytes) and PDF (916980 bytes) to src/2509.01687/.
- Tools: Python 3.12, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, numba 0.61.2, python-flint 0.9.0, matplotlib 3.11.2.

## 2026-12-31T14:31:17Z — plan written
- Read pp. 1-11 of 2509.01687 (tex and PDF numbering). Wrote plan.md.
- Observation by hand: linearisation about a flat gap of width d gives disc = (th1+th2)^2 (M-a)^2 - 4 th1 th2 m^2; negative at M=a iff th1*th2>0. The authors' regime k=n, gap n^-2 has k*gap -> 0, where disc -> (th1-th2)^2 m^2 >= 0. To be checked numerically before it is used.

## 2026-12-31T14:41:15Z — conventions, linear strip system, heuristic growth (S0, S1, part of S3)
- S0: num/check_sign_kernel.py. For an ellipse, (1.5) equals **+**sum theta oint K dz (8 digits). The minus sign printed in (1.6)/(1.13) is inconsistent with (1.5); it amounts to theta -> -theta, harmless for a statement that only assumes th1*th2>0.
- S3: num/strip.py (closed forms, unstable band; output out_strip.txt), num/strip_rhs_check.py (output out_strip_rhs_check.txt): the Jacobian of the NONLINEAR contour-dynamics RHS at the flat strip agrees with -ik A(k) to <= 5.3e-9 (after removing the common Galilean shift) for alpha=0.05,0.1,1/6, th=(1,1),(1,2),(1,-1). Growth rates agree to 7 digits; (1,-1) neutral.
- First version of strip_rhs_check.py (mpmath quadrature) timed out at 110 s and verified nothing; replaced by the vectorised version.
- S1: num/heuristic_growth.py (output out_heuristic_growth.txt), n = 8..4096. Quarter offset: n^(-2al) d/dt int f_i''^2 tends to 2 pi Mhat(1)*theta_other (n=4096: 2.0976 vs 2.1007 at al=0.05; 4.5075 vs 4.5210 at al=0.1; 8.4426 vs 8.5082 at al=1/6). Fitted exponents on n=256..4096: 0.1057, 0.2087, 0.3483 (2al = 0.1, 0.2, 0.3333; still pre-asymptotic). Self parts 0; half-period and in-phase offsets 0 to rounding. th=(1,-1): opposite signs.
  First version used a uniform grid that did not resolve the n^-2 gap and timed out; replaced by graded panels.
- In the authors' regime (scaled wavenumber 1/n) the linear flow is bounded uniformly in n when th1 != th2 (sup_t 2-norm 6.16 for (1,2), 4.24 for (1,3)): the n^(2 alpha) growth is transient there. So the heuristic alone cannot give ill-posedness when th1 != th2.

## 2026-12-31T14:44:08Z — novelty check (S2) and literature
- arXiv API searches (scripts num/arxiv_search.py, num/arxiv_search2.py; outputs src/search/). Nothing on same-sign exterior touches. Semantic Scholar lists 2 citers (2611.31923, 2512.16128); the other three named in the brief were checked through arXiv abstracts.
- Opened and searched the full text of 2305.02427, 1508.07613, 2611.31923, 2512.16128, 2306.04193, 1904.13380 (keywords touch/ill-posed/contact). 2611.31923 and 2512.16128 only quote Theorem 1.6 of 2509.01687 for touching patches. 2305.02427 Thm 1.2 is ill-posedness for non-patch solutions on the half-plane.
- 1904.13380 (Hunter-Shu-Zhang), Section 4, eq. (4.4): linear stability of two flat GSQG fronts, same discriminant as mine after Theta_+ = th2, Theta_- = -th1 (up to constants). They note stability when Theta_+Theta_->0, i.e. th1*th2<0. So the LINEAR strip instability is known; must be cited. No nonlinear or touching statement there.
- Not visited: OpenAlex, openrsi.foundation (not on the allowed list).

## 2026-12-31T14:48:40Z — first full draft of solution.md; reviews started
- solution/solution.md: Theorem (a) norm inflation at every touching pair, (b) dense non-existence; Proposition 2.1 (key) by blow-up/compactness; Section 4 data. Status: NOT yet reviewed, so the claim field stays "none yet".
- num/symbolic_checks.py (output out_symbolic_checks.txt): identity behind (3.6), S_i, N^2=-s^2, exp formula, q/p = G: all True. Check (B) first returned False with abstract sympy functions (unevaluated Subs); it is True with generic polynomials (23 free coefficients).
- Two fresh-context reviewers started in parallel: A = Sections 1-3, B = Sections 0, 4, 5, 7. Reports go to reviews/.

## 2026-12-31T14:53:39Z — S11: nonlinear two-patch contour dynamics (num/two_patches.py, outputs num/out_tp_*.txt)
- Two unit discs at gap d, upper one with a bump of H2 size b=0.1 at scale d; each datum evolved with and without the bump; response = ||kappa^(b)-kappa^(0)||/b. alpha=1/6, th=(1,1), rescaled time tau=t/d^(2al).
- Response of curve 2 at tau=4: 0.627 (d=1e-2), 1.232 (1e-3), 1.646 (1e-4), 1.795 (1e-5); linear strip: 1.845. At tau=8, d=1e-5: 5.746/5.811 against 5.955/6.039 (within 4%). So the nonlinear dynamics converges to the linear strip prediction as d -> 0.
- Refinement d=1e-3 (N 620 -> 1238, dt 0.2 -> 0.1): responses change in the 4th digit (4.6399 -> 4.6406 at tau=12).
- d=1e-2 at tau=12 (t=2.6) the base run itself becomes singular-looking (norm 172); not trustworthy and not used.
- th=(1,2), d=1e-4: 16.3/11.5 at tau=8 against linear 24.4/17.3 (same trend; gap has already changed by 29%).
- th=(1,-1): linear theory bounded. Response follows it at early times (d=1e-4, tau=2: 0.594/0.860 against 0.575/0.819). Later the BASE run without bump grows (norm ~8 at t~0.4). Checked: resolved (refinement agrees to 4-5 digits) and a function of physical t, not of d (d=1e-3: 8.157 at t=0.400; d=1e-4: 7.087 at t=0.371). Ordinary O(1)-time dipole dynamics, consistent with Theorem 1.6.
- First version of the script compared kappa-1 instead of the difference to the no-bump run; that quantity is dominated by the smooth O(t) evolution and was no test. Outputs of that version deleted, script fixed (it also had half the intended number of nodes).

## 2026-12-31T14:57:09Z — S11 completed, bookkeeping
- Final rows of th=(1,1), alpha=1/6, d=1e-5 (num/out_tp_a16_11_1e-5.txt, 67.6 s): response of curve 2 at tau=10: 11.133 (linear 11.575), tau=12: 21.518 (linear 22.481), i.e. within 4.3%.
- th=(1,-1), alpha=1/6, d=1e-5 (out_tp_a16_1m1_1e-5.txt, 48.4 s): response stays below 1 up to tau=8 (0.808/0.852; linear 0.641/0.768). No growth, as the linear theory says for opposite signs.
- alpha=0.1, th=(1,1), d=1e-4 (out_tp_a10_11_1e-4.txt, 22.5 s): agreement with linear theory only at early times (tau=2: 0.356/0.948 vs 0.394/1.075) and clearly worse later (tau=12: 1.654/1.664 vs 5.113/5.210). The time unit is d^(0.2)=0.158, so tau=12 is t=1.90, and the gap has fallen to 0.533 d: this d is not yet in the asymptotic regime. This run neither confirms nor contradicts the theorem; a check at alpha=0.1 would need a much smaller d.
- Output of num/check_sign_kernel.py saved (num/out_check_sign_kernel.txt), re-run agrees with the entry of 14:41Z.
- notes_M1.md written (definitions and theorem quoted with equation numbers, heuristic step by step, novelty note).
- solution.md: Section 6 now has the numerical table; Section 5 corrected (wavenumber of order 1/n; for th1=th2 the limiting matrix is nilpotent, growth ~ t n^(2 alpha)). Both edits were made after the reviewers had been started; Sections 0-4 are unchanged since then.
- plan.md: checklist updated, obstruction note on the heuristic regime added.

## 2026-12-31T15:03:37Z — alpha=0.1 follow-up (smaller gaps)
- Commands: python3 two_patches.py 0.1 1 1 {1e-4,1e-5,1e-6} 0.1 8 {2,4,9} 0.5 0.2 -> num/out_tp_a10_11_*_ref05.txt (9.6 s, 61.3 s, 154.6 s). ref=0.5 halves the node density; at d=1e-4 it reproduces the ref=1 run to 3 digits (tau=8: 1.1385/1.1828 vs 1.1384/1.1828).
- Response of curve 2, d=1e-4, 1e-5, 1e-6, linear: tau=4: 0.898, 1.097, 1.211, 1.306; tau=6: 0.986, 1.297, 1.513, 1.728; tau=8: 1.183, 1.674, 2.031, 2.418.
  The deviation at tau=8 falls 1.235 -> 0.744 -> 0.387 (factors 0.60, 0.52 per decade; d^(2 alpha) would give 0.63). So the poor agreement at d=1e-4 noted above was pre-asymptotic; the trend is towards the linear theory.
- Read the proof of Prop. 5.2, Lemma 5.1 and Prop. 4.7 in 2509.01687: L(z^t) <= M_0 on [0,T_0] with T_0, M_0 depending only on alpha, |theta|, W_0, L(z^0), and L contains 1/Delta(z^la,z^la') only for la' not in Sigma^la. So norm inflation and non-existence do not occur at opposite-sign exterior touches: the failure is due to the same-sign contact. To be added to solution.md as an attributed remark after the reviews.

## 2026-12-31T15:05:01Z — third novelty search (num/arxiv_search3.py, output src/search/arxiv3_*.txt)
- Eight further arXiv queries (norm inflation/patch, non-existence/patch, generalized SQG patch since 2025-06, unstable SQG fronts, g-SQG since 2025-09, Kelvin-Helmholtz patches, touching free boundaries, "touching patches"). Six returned nothing; the API may miss hyphenated phrases, so an empty answer is weak evidence.
- Two unfamiliar hits checked by abstract: 2608.02033 (regularity persistence for one patch boundary under an arc-chord condition) and 2611.32419 (seminar notes on vortex layer cascades). Neither treats contacts of two patches.
- Conclusion unchanged: no result on same-sign exterior contacts found.

## 2026-12-31T15:14:59Z — review A received (reviews/review_A_key_proposition.md)
- Scope: Sections 1-3 (Facts F1-F4, Proposition 2.1). Verdict: no gap found; no fatal and no must-fix objections; 9 minor ones.
- The referee's own numerics (scratch_revA/) confirm (3.6) to 1.3e-13 and (3.12) with explicit e_i to 1.5e-10, the limits (3.13a-c), Step 6, and an independent nonlinear periodic-strip code against (3.16).
- All 9 points accepted. Repairs prepared in drafts/solution_rev1.md by drafts/apply_revA.py: tau_1 = 1 also for b^2 c_phi = 5M^2; remark after Prop. 2.1 now says that the size of j is not explicit; order of quantifiers in Lemma 3.5;
  approximation step of Lemma 3.3 written out; dependence of r_1; constants C(M,R_0) in (3.13c); only alpha < 1/4 is used; transforms of K_0, K_1 as tempered distributions; wording.
- They will be moved to solution/solution.md when review B is finished, so that the file does not change under the second reviewer.

## 2026-12-31T15:23:29Z — review B received; manuscript revised
- Review B (reviews/review_B_construction.md; Sections 0, 4, 5, 7): no gap found, taking Proposition 2.1 as given. Two must-fix objections, both about wording outside the proof, both justified:
  1. "The solution map is not continuous at z0" named no target topology, and the map may be undefined at z0. What is proved is that H2 -> L^infty_t Hdot2 is not locally bounded at z0. Statement and summary rewritten; weaker metrics (d_F, D of (6.10)) moved to "not addressed".
  2. Section 5 said that frequency gap^(-1/2) does not cause ill-posedness. That is wrong for th1 = th2, where the linearised growth is ~ t n^(2 alpha). "Bounded uniformly in n" needs n >= n0(th1,th2,alpha). Section 5 rewritten, cases separated.
  Ten minor points, all accepted (definition of H2-distance, disjoint interiors in (a), Psi_delta is a diffeomorphism, order of choices in 4.2, d_F versus Hausdorff metric, limits of (b), conversion to the notation of 1904.13380, ...).
- Own checks of what the referee reported: num/heuristic_regime.py (n0 = 9.24, 59.0, 552.8 and factors 6.162, 42.02, 402.0 for th=(1,2),(1,1.1),(1,1.01), alpha=0.1; norm/n^(2 alpha) -> 2p(1) for th1 = th2: 1.43914 vs 1.43907 and 2.70823 vs 2.70824), all in agreement.
- num/symbolic_checks2.py: th1|W1|^2 - th2|W2|^2 is conserved by the linearised flow for all th1, th2; the form with cross term is conserved and positive definite iff s^2 < 0 (th1, th2 > 0); closed form of the limiting factor. All True.
- num/check_L_functional.py: L of (1.11) stays at 25.165 for opposite signs as the gap goes from 1e-1 to 1e-6 and equals 1/gap for equal signs. Supports the remark that the same-sign contact is the cause.
- solution/solution.md replaced by the revised text (drafts/solution_rev1.md; scripts drafts/apply_*.py). The version seen by reviewers A and B is kept as drafts/solution_v0_reviewed.md (sha256 dd3b7982...). Sections 1-4: no change of the argument, only details written out.
- README.md, notes_M1.md, plan.md adapted. The quotation from p. 11 of 2509.01687 in the README was compared with the source: exact.
- Claim set to "full solution": the proof (Sections 1-4) passed two fresh-context reviews. A third reviewer will read the revised text as a whole.

## 2026-12-31T15:26:06Z — while review C runs (reviewer of the final text started 15:23Z)
- Time-step check at the smallest gap: two_patches.py 0.1667 1 1 1e-5 0.1 6 10 1 0.1 (88 s, num/out_tp_a16_11_1e-5_dt01.txt). Response of curve 2 at tau=2,4,6: 1.1842, 1.7956, 3.1222 (dt=0.1) against 1.1841, 1.7952, 3.1211 (dt=0.2). So the 3-4% distance to the linear value is an effect of the finite gap, not of the time step.
- The reference list was compared with titles and abstracts of the downloaded papers: descriptions correct.
- 2512.16128 (Jeon, Zlatos), (1.3), defines the kernel as K(x) = -c_alpha/(2 alpha |x|^(2 alpha)), i.e. with the sign that is consistent with (1.5) of 2509.01687. Supports the sign remark in Section 1.

## 2026-12-31T16:30:48Z — review C received; final text
- Review C (reviews/review_C_final_text.md; whole text, README, status): no gap found, no step it could not follow; agrees with the label "full solution". One must-fix in README.md (not in the proof): for opposite signs only (a) and (b) are excluded by 2509.01687;
  continuity of the solution map in H2 is not proved there. Repaired. The reviewer had opened log.md, with its short summaries of reviews A and B, before writing down its own findings, but after its own reading and checks (disclosed in the report).
- Minor points repaired: growth in the opposite-sign runs at gap 1e-3 and 1e-4 is now disclosed in solution.md, Section 6 (it follows the base flow at fixed physical time); scope of the linearisation in Section 5; "error control" in M2 qualified (qualitative, by compactness);
  wording in the README; code copy completed; range of alpha in Section 3 (only alpha < 1/2 is needed); dependence of the threshold for j.
- Additions of my own, read and confirmed by reviewer C in its addendum: unchecked status of Theorem 1.6 of 2509.01687 stated in Section 7 and README; heuristic remark on analytic data; sign of the kernel in 2512.16128, (1.3); titles in the references.
- Reviewed versions kept: drafts/solution_v0_reviewed.md (A, B), drafts/solution_v1_reviewed_by_C.md (C). Changes since then: drafts/apply_revC.py, apply_postC.py, apply_revC_final.py.
- solution/code/ is identical to num/ (diff -rq). plan.md: all items S0-S12 done. Milestones M1 and M2 met before their due times.

## 2026-12-31T16:34:05Z — fourth novelty search (broad listing); last leftovers of review C
- Reason: several of the earlier phrase queries returned nothing, which is weak evidence. New approach: list every arXiv paper submitted since 2025-08-01 whose abstract contains SQG (45), "quasi-geostrophic" (93), or "vortex patch(es)", "patch solutions", "patch problem" (42).
  Command: python3 num/arxiv_search4.py (4 requests or fewer, 5 s apart, no errors). Result: 146 distinct papers, src/search/arxiv4_20261231T1631.txt. All titles read; 13 papers mention contact-type words (touch, contact, ill-posed, merger, collision, norm inflation, ...), snippets read.
- Abstracts of 11 borderline papers fetched in one request (num/arxiv_abstracts.py, src/search/abstracts_round4_*.txt): 2612.34984, 2612.27154, 2602.01569, 2603.12944, 2604.15568, 2510.18759, 2611.31923, 2611.23059, 2609.39580, 2610.12011, 2605.23289.
  None treats contacts of same-sign g-SQG patches. Closest in spirit: 2612.27154 (failure of continuous dependence for single Euler patches in critical Besov classes of the tangent), 2603.12944 (solution maps of smooth g-SQG solutions are not uniformly continuous in Sobolev norms), 2604.15568 (merger of patches in a coupled system from 2D MHD). Known already: 2509.01687, 2512.16128, 2611.31923.
- Conclusion: novelty statement unchanged, basis broader. README, status.json, plan.md (S2) updated.
- Review C finished: its final version (16:32Z) confirms that all its objections are repaired in the files of 16:31Z. Two leftovers done now: README "no ill-posedness theorem" instead of "statement"; solution/code/ refreshed with arxiv_search4.py and arxiv_abstracts.py.

## 2026-12-31T16:36:44Z — final reread of solution.md
- Read Sections 0-7 from the start and re-derived every step by hand: (3.5), (3.6), the gap equation and (3.9), backward characteristics, all powers of delta in Lemma 3.6 and (3.13a-c), the limits lambda_i, signs of the matrix A from (3.16), N^2, the cosh bound, (3.17), hypotheses (H0)-(H3) in 4.1 and 4.2, the order of choices in 4.2, the limiting factor and the nilpotent case in Section 5. No error found.
- Blow-up alternative checked again in the source (src/2509.01687/paper.txt, Theorem 1.6): (1.8) is sup ||z^t||_Hdot2 = infinity if T < infinity, with no second alternative such as "same-sign patches touch". So the case T_n <= 1/n in part (a) is covered as written.
- One stale sentence corrected (end of Section 6: "the two referees" -> who of A, B, C computed what). It is not part of the proof. This is the only change to solution.md after the version confirmed by review C (sha256 92e7b071...).
- 2026-12-31T16:37:01Z: scope of the reread stated exactly: the proof (Sections 1-4) and the formulas of Section 5 were re-derived; the Remark in Section 0 and the numbers in Section 6 were read, not recomputed in this pass (they were compared with the stored outputs earlier, and by reviewer C). All items of plan.md are done; no process is running.

## 2026-12-31T16:38:32Z — accepted Physics Commons results #11220 and #661 checked
- Correction of an omission: the brief says "check every one" of the closest results, including #11220 and #661. I had not read them, because the Commons website is not on the list of allowed sources. But task.md names the public repository github.com/OpenRSI-Foundation/physics-commons, and GitHub is on the list. Six read-only requests to api.github.com without login, at least 3 s apart; nothing was posted. Files: src/commons_11220/, src/commons_661/, src/commons_search/ (viewer: num/show_issue.py).
- #11220 (PC-16071, partial result, 2026-12-28): for 0 < alpha <= 1/2 and irrational alpha in (1/2,1), any strengths: if the contours are disjoint initially and their constant-speed parametrisations stay uniformly analytic on [0,T), their distances stay positive on [0,T). About collisions of analytic contours, not about touching data or H2. Consistent with our result: our data are not analytic, and nothing is claimed about collisions.
- #661 (PC-738, partial result, 2026-12-12): corotating Euler vortex pair (stationary, alpha = 0): bound for the relative velocity in a closing gap, conditional right-angle law. Not g-SQG, not a well-posedness statement.
- Only the entry texts were read, not the linked manuscripts. Neither entry implies the target, as the brief says.
- Repository search: "PC-13306" 0 hits, "PC-013306" 0 hits, "2509.01687" 0 hits; control "PC-016071" 1 hit (#11220), so the search works.

## 2026-12-31T16:39:14Z — full text of the three citers that had been checked by abstract only
- Downloaded from arXiv (3 files, 4 s apart; src/2608.17192, src/2610.32857, src/2612.35286) and searched for: touch, contact, same sign, ill-posed, Jeon, 2509.01687. All passages citing 2509.01687 read.
- 2608.17192 (forced gSQG blow-up, smooth data), p. 3: cites it for singularity formation of touching patches. 2610.32857 (self-similar gSQG patches), p. 3: same. 2612.35286 (Sadovskii patches), pp. 2-3: cites Theorems 1.6 and 1.7, "Their framework allows exterior contact, including the case of two patches of opposite sign sharing a boundary segment".
  None of them states or proves anything about contacts of same-sign patches. With 2512.16128 and 2611.31923 (read earlier) all five known citers are now checked in full text.
- Every entry of the brief's list "closest prior results (check every one)" is now checked.

## 2026-12-31T16:47:22Z — S13 opened: explicit error control
- All earlier items are done. One wording of M2 is met only qualitatively: "with error control" (status.json says: errors vanish by compactness, no explicit rate). Plan: direct proof by duality, see plan.md, S13. The reviewed proof stays as it is; the new section is added only after its own fresh-context review. The claim does not depend on it.

## 2026-12-31T16:59:36Z — S13a, S13b, S13c drafted; review D started
- drafts/section8_draft.md (sha256 000149fd7ef5f393..., copy: drafts/section8_v0_reviewed_by_D.md): Proposition 8.1 (growth lower bound with explicit powers of delta), Corollary 8.2 (rate in (a); explicit condition on the scales in (b); explicit datum: two unit circles, one with bumps at x_k = 2^(-Lk), L > 5/alpha^2). Route R1 (duality).
  Idea: test (3.12) with psi solving the adjoint linear system backwards from tau_1, band-limited near k_*, cut off at |X| = delta^(-alpha/16). d/dtau of the pairing is O(M delta^(alpha^2/2)) times the norm of psi; the pairing at tau = 0 is |b| c_1 cosh(rho_0 tau_1), at tau_1 it is at most 2 c_2 M.
- S13b, num/duality_defect.py (26 s, num/out_duality_defect.txt): dP/dtau for explicit graphs with bumps on both curves, computed from the velocity itself. The defect tends to 0 with local exponent about 2 alpha in all nine cases (alpha = 0.05, 0.1, 1/6; theta = (1,1), (1,2), (1,-1)), until rounding dominates (delta <= 1e-9 for alpha = 0.05). Controls stay away from 0: wrong sign of lambda_2 (-0.334), A instead of A^T (-0.083), slope at the centre fixed at 0.02 (tends to about 8e-4).
  What failed first: pure Python version timed out (110 s) and produced 0/0 at coinciding nodes; then cancellation errors of size delta^(-3/2+2 alpha) for delta < 1e-5 (removed by subtracting the affine part, which integrates to 0 against psi''); then a constant defect of 6e-4 that came from test data with a fixed slope, i.e. outside the hypotheses. This last one is kept as a control.
- num/dual_function.py (96 s, num/out_dual_function.txt): (8.4) agrees to 10 digits; adjoint equation (8.2) checked with convolutions in physical space, relative error <= 3.4e-7; the pairing is constant under the linear flow (relative spread <= 1.6e-16); norm of Psi_2 equals c_2.
- Review D (fresh context, written files only) started.

## 2026-12-31T17:06:42Z — S13: tests along the nonlinear flow and of the explicit datum (review D still running)
- num/check_explicit_datum.py (21 s): hypotheses of Corollary 8.2(c) in 60+ digit arithmetic. L = 181 for alpha = 1/6: admissible, b_k Lambda_k -> infinity (log2 = 9.1 at k = 2000). Rounding had first produced L = 180, the excluded borderline case: there b_k Lambda_k stays at 1/4. Kept as a control; so the strict inequality L > 5/alpha^2 is needed.
- num/pairing_nonlinear.py: the pairing P(tau) of Section 8 measured along the full nonlinear two-disc evolution (alpha = 1/6, theta = (1,1), b = 0.1, tau_1 = 8).
  In the fixed frame of the proof P/P_lin at tau = 2, 4, 6, 8: gap 1e-3: 1.055, -0.493, 0.585, -0.033; gap 1e-4: 1.025, 1.015, -0.131, -1.113; gap 1e-5: 1.006, 1.030, 1.019, 0.530. So P is nearly constant on a range of tau that grows as the gap shrinks, but it is NOT close to constant at tau = 8 for these gaps.
- Explanation, first attempt WRONG: finite-gap error of Lambda_2 (num/lambda_finite_gap.py). It scales exactly like delta^(2 alpha), but is only 0.0205 at gap 1e-4, i.e. a phase of about 0.2 at tau = 8; too small.
  Second attempt, confirmed by measurement: the discs turn about each other; the tangent at c(t) has turned by 0.86 rad at gap 1e-4, tau = 8 (t = 0.37), and by 0.44 at gap 1e-5 (t = 0.17). In coordinates along the tangent, 1 - P/P_lin = 0.061, 0.281, 0.718, 1.138 (gap 1e-4) and 0.012, 0.053, 0.142, 0.310 (gap 1e-5):
  ratio about 5 per decade up to tau = 6, consistent with a phase error proportional to t = delta^(2 alpha) tau (10^(4 alpha) = 4.6). In the proof this is covered by the slope bound S, which tends to 0. Prediction for gap 1e-6: 0.003, 0.011, 0.03, 0.07; run started.

## 2026-12-31T17:08:22Z — pairing at gap 1e-6: prediction confirmed
- num/pairing_nonlinear.py, gap 1e-6, half node density (85 s, num/out_pairing_c.txt). P/P_lin at tau = 2, 4, 6, 8: fixed frame 1.001, 1.007, 1.019, 1.015; along the tangent 0.9974, 0.9897, 0.9746, 0.9464, i.e. deviations 0.0026, 0.0103, 0.0254, 0.0536 (predicted before the run: 0.003, 0.011, 0.03, 0.07).
- Control for the resolution: gap 1e-5 with full and half node density, num/out_pairing_b.txt and num/out_pairing_d.txt.

## 2026-12-31T17:12:27Z — slip corrected: unreviewed Section 8 was in solution.md for about one minute
- At 17:11:04Z I ran drafts/apply_section8.py --write to look at a preview; the command did not restore the file afterwards. From 17:11:04Z to 17:12:17Z solution/solution.md contained Section 8 although review D is not finished (sha256 aab668ed...).
- Undone by inverting the 7 one-to-one replacements; the result has the logged sha256 2cc5f663...41960a69, so it is byte-identical to the version before. Clean copy: drafts/solution_v2_before_section8.md. The script now has --preview FILE, which cannot write into solution/.

## 2026-12-31T17:16:28Z — S13: own re-derivation of the draft, exponent check stored, queued numbers compared (review D still running)
- num/check_exponents.py (num/out_check_exponents.txt): every comparison of powers of delta in Section 8 in exact rational arithmetic, alpha = i/3600, i = 1..600: 0 violations. (First run inline at 17:10Z, now a stored script.)
- Read drafts/section8_draft.md next to Sections 1, 3, 4 of solution.md and re-derived by hand: the exponential of i xi A^T and (8.4); the adjoint equation (8.2) with its signs; (B2)-(B5) with the conditions used in Lemma 3.1; the derivation of (8.7) from (3.12); all four parts of (8.8); the closing inequality of Step D; (Q0)-(Q3) for 4.1 and 4.2 with the numerical constants (3/128 + 9/128 + 1/181 + 1/128 < 1/8, 2/3 - 1/8 > 1/2); the inequality g <= x^2(1+x^2) in (c). No error found. This is my own check, it does not replace review D.
- Queued text of Section 6, items 8-11, compared with the stored outputs. Two corrections: 3.45e-3 is now quoted as 3.5e-3; "the sum decreases with delta" was not true for alpha = 1/6, theta = (1,1), (1,2), where the sum changes sign and is not monotone (now stated).
- Added to the queued limitations: the explicit rate is very weak (alpha = 1/6, bounded curvature: Lambda = delta^(-1/360), so Lambda = 2 needs delta = 2^(-360)).

## 2026-12-31T17:27:44Z — reproduction from a clean copy (review D still running)
- Copied num/*.py into the new folder scratch_repro/ and ran 13 scripts there (2-3 threads each): check_sign_kernel, strip, strip_rhs_check, heuristic_growth, heuristic_regime, check_L_functional, symbolic_checks, symbolic_checks2, lambda_finite_gap, check_exponents, duality_defect (33 s), dual_function (80 s), check_explicit_datum (23 s). All exit codes 0, nothing on stderr for the first ten.
- 11 outputs are identical to num/out_*.txt; the other two (check_sign_kernel, heuristic_regime) differ only by the lines of the shell command "time" at the end of the stored files.
- Not repeated in this pass: the long runs two_patches.py and pairing_nonlinear.py.
- Two inexact sentences found in the draft of Section 8 (what is used from Step 5; where a is defined): drafts/pending_repairs_section8.md.

## 2026-12-31T17:34:14Z — review D received: passed, one mandatory repair outside the proofs
- reviews/review_D_error_control.md (sha256 016f465fdc39dcd1..., reviewed draft sha256 000149fd7ef5f393). Verdict: "Proposition 8.1 is proved as stated. Corollary 8.2 (a), (b) and (c) are proved. The second proof gives parts (a) and (b) of the Theorem for every touching pair. I found no gap and no wrong power of delta in the proofs."
- Must fix (outside the proofs): the remark on num/duality_defect.py. (1) For alpha = 1/6 and theta = (1,1), (1,2) the defect does not decay like delta^(2 alpha): the test graphs have slope 0.3 delta^(1/4) at the centre, which enters at first order. (2) The controls say nothing for theta = (1,-1), where A is symmetric and lambda_2 = 0. (3) Values at delta = 1e-9 are rounding noise for alpha = 0.05, 0.1. My own correction of 17:16Z had caught the first point only in part (no reason given).
- Minor: what is used from Step 5; unmentioned smallness conditions in Step B; how weak the rate is; one wording on compactness; C_* in the corollary; pointers when merging; notation (x', T, Kronecker delta).
- Optional suggestion of the referee: x_k = 2^(-(k+3)^2) in Corollary 8.2(c), one datum for all alpha.
- The referee also ran independent checks: (8.7) as an exact identity at finite delta to 1e-10; (8.4) to 5e-15; an own nonlinear evolution (P/P(0) in [1.000, 1.017] at gap 1e-6 for theta = (1,1), in [0.999, 1.024] for (1,2)).

## 2026-12-31T17:39:10Z — repairs after review D done; new explicit datum; review E started
- Text: drafts/apply_revD.py turns drafts/section8_v0_reviewed_by_D.md into drafts/section8_draft.md (sha256 346448c6...). All eight objections of D repaired. Clearer: what is used from Step 5; smallness conditions of Step B; existence of the curves x(.) in (B4); how weak the rate is (Lambda = 10 needs n >= 10^360); transpose and Kronecker symbols; C_*; (Q0) in the proof of 8.2(a).
- New datum in Corollary 8.2(c): x_1 = 2^(-16), x_(k+1) = x_k^2 instead of x_k = 2^(-Lk), L > 5/alpha^2. Same proof, but one datum for all alpha in (0,1/6] and all theta_1 theta_2 > 0. The idea of a sequence independent of alpha is from referee D (they proposed 2^(-(k+3)^2)).
- num/duality_defect.py rerun (30 s, 14 threads) with slope 0 at the centre as main series: rate delta^(2 alpha) in all nine cases (local exponents between 1e-6 and 1e-7: 0.10; 0.20-0.21; 0.33-0.35). Second series with slope 0.3 delta^(1/4) (alpha = 1/6) shows the extra term found by D. Controls now for theta = (1,1) and (1,2): -0.22/-0.33, -0.056/-0.083, fixed slope 5.8e-4/8.1e-4. Old version: drafts/duality_defect_v0_reviewed_by_D.py, drafts/out_duality_defect_v0.txt.
- num/check_explicit_datum.py rewritten for the new datum (21 s): admissible and (Q) for k = 1..10; b_k Lambda_k >= 1 from k = 8 (alpha = 1/6), 10 (1/10), 12 (1/20), 17 (1/100). Control x_k = 2^(-180k): never for k < 5000. First run stopped by Python's limit for printing long integers; fixed.
- Integrated candidate: drafts/solution_v3_candidate.md = drafts/solution_v3_reviewed_by_E.md (sha256 25e9c1cb...), README_candidate.md, status_candidate.json. solution/solution.md is still the version reviewed by A-C (2cc5f663...).
- Review E (fresh context) started: new datum, all changed passages, all inserted numbers, README and status texts.

## 2026-12-31T17:57:40Z — long runs reproduced from the clean copy (review E still running)
- scratch_repro/rerun_long.py: all 13 stored two_patches.py runs behind Section 6, item 4, repeated with 6 threads. Every printed number identical to num/out_tp_*.txt (largest difference 0.0). Wall times 5 s to .
- Together with the 13 scripts of 17:27Z everything in num/ is reproduced except the four pairing_nonlinear.py runs.
- Two commands were missing in the README although their numbers are quoted in Section 6: alpha = 0.1 at gap 1e-4, and theta = (1,-1) at gap 1e-3. Queued for the README.

## 2026-12-31T18:10:06Z — the four pairing_nonlinear.py runs reproduced too
- scratch_repro/rerun_pairing.py (6 threads, 212 s in total): out_pairing_a to out_pairing_d, every printed number identical (wall times excepted). With this every output in num/ has been reproduced from a clean copy of the scripts.

## 2026-12-31T18:10:54Z — review E received: passed; four must-fix items, all outside the proofs
- reviews/review_E_integration.md (sha256 7dcf510aa422598d...). Verdict: "Corollary 8.2(c) is proved as stated, with one datum for all alpha in (0,1/6] and all theta_1 theta_2 > 0, and I found no error in Proposition 8.1, in the changed passages of Section 8, or in the statements of the Theorem. The candidate may replace the delivered text once objections 1-4 are repaired."
- Must fix: (1) I called D's nonlinear code independent; D's own docstring says that the solver is adapted from num/two_patches.py. (2) status text "only edit since review C is one sentence" is false for the candidate. (3) 15 files missing in solution/code/. (4) my script would have left the "In progress" entry in status.json.
- Minor, ten items. The most relevant: my explanation of the drift of the pairing ("comes from the rotation") is only part of it: E's linear model gives 18-39 % from the rotation, and 81-92 % together with the stretching along the contact and the finite-gap error of Lambda_2.

## 2026-12-31T18:14:29Z — S13 finished: Section 8 is in solution.md
- All 14 objections of review E repaired. In the text: D's nonlinear code no longer called independent (solver adapted from two_patches.py); the drift of the pairing described as rotation plus stretching along the contact plus finite gap (E's linear model rerun from a copy: rotation alone 18-39 %, together 81-92 %); values quoted at delta = 1e-7 instead of 1e-8; -0.084; (H0) added to the list of what the second proof uses; delta^(2/3) <= r_0 checked in 8.2(a),(b); wording of items 11, 12 and Section 7. README: epsilon_2 = 1/4 added; "drop to about half its size or less". status.json: who checked what.
- num/check_exponents.py now has 31 comparisons (9 added, 0 violations); num/check_explicit_datum.py now tests (Q1) and (Q3) too (all true for k = 1..10; b_k Lambda_k >= 1 from k = 8, 10, 12, 17 for alpha = 1/6, 1/10, 1/20, 1/100).
- Written with drafts/apply_section8.py and drafts/apply_section8_readme.py. solution/solution.md: sha256 3bc126a4c5471df94e2d3d7cf7333ccd3dd2308cc79406fa02d89b8595a06fa1. Sections 1, 3, 5 and the references are identical to the version reviewed by A-C; Sections 2 and 4 have one pointer sentence more each.
- solution/code/ equals num/ (diff -rq: no difference). The three scripts changed after the first clean-copy rerun were run again from solution/code/: identical outputs. So every out_*.txt is reproduced.
- The repairs after review E were not reviewed again: they are wording, two trivial conditions and numerical remarks, each as proposed in the report; E stated that the candidate may replace the delivered text once objections 1-4 are repaired.
- plan.md: no open item.

## 2026-12-31T18:14:44Z — last check
- The sentence quoted in the README ("... should cause ill-posedness if the patches have an external touch") found again in src/2509.01687/paper.txt, page 11, word for word. (A first search missed it because of a line break in the extracted text.)
- No process of this run is active, no item of plan.md is open.

## 2026-12-31T18:16:16Z — deliverables compared once more with the brief and with task.md
- task.md re-read in full: problem statement, submission requirements and rules are met. Omission found against the brief ("sources used, with URLs"): eight arXiv sources in the README had only their ids. Now all ten have authors, title, id and link; titles and authors taken from the downloaded full texts in src/.
- One clarifying sentence added in solution.md, Section 7, and in the README limitations: without Theorem 1.6 of 2509.01687 the proof in 4.1 still shows that the separated pairs z0_n -> z0 have no H2 patch solution on [0,1/n] with Hdot2 norm <= n. This is what line 1 of the last step of 4.1 says; no new claim, not reviewed separately. Sections 1-6 and 8 unchanged.
- solution/solution.md: sha256 bf4e9c46940d2d670889d6055c0e002852adfb2105ef8f69e6e91f10c1b49509.
- No open item in plan.md. Nothing further is planned.

## 2026-12-31T18:20:38Z — formatting defect of solution.md found and repaired (no change of content)
- Rendered as Markdown (GitHub or any previewer), solution.md lost symbols of formulas: '_' after '|', '∂', '∫' and '*' in subscripts such as x_*, t_*, k_* were read as emphasis, and two formulas of the form [...](x,f_i(x)) became links. In total 94 characters were missing from the visible text. No reviewer could see this, because all of them read the raw file.
- Repair: drafts/fix_markdown.py puts a backslash before exactly these characters (137 '_' and 74 '*' in solution.md; 3 and 2 in README.md; 12 '_' in notes_M1.md) and a space into the two pseudo-links. Two blank lines added in Section 6, so that items 5-7 and 11-12 are list items and not running text.
- Check: drafts/compare_rendered.py compares the rendered text with the raw text from before the repair: identical in all 53192 characters, under both CommonMark conventions (GitHub's and version 0.31). Undoing the escapes gives back the old file. Old versions: drafts/solution_v5_before_markdown_escapes.md, drafts/README_before_markdown_escapes.md, drafts/notes_M1_before_markdown_escapes.md.
- First version of my checker tested the same convention twice (the installed parser markdown-it-py 4.4.0 already uses the new one); corrected before use.
- solution/solution.md: sha256 623764193073e8fbf9d1a76bf39d359c10cd07567eacfe16b15084de8d98e21a. The files in reviews/ are left as the reviewers wrote them.

## 2026-12-31T18:27:29Z — full-text search repeated with a method that cannot skip files; external check of the linear matrix; small text corrections
- Reason: `grep` in this shell is a wrapper that silently skips files containing NUL bytes. That is the case for 8 of the 10 files src/*/paper.txt (not for 2611.31923 and 2612.35286). The log does not say which command the earlier full-text searches used, so they were repeated: num/search_fulltext.py (Python; NUL bytes removed, ligatures resolved, words broken at line ends searched with and without the hyphen).
- Patterns: ill-posed; touch, contact, same/equal/like sign, external; collision, merge, opposite/different sign, unstable; instability, norm inflation, non-existence, Kelvin, Rayleigh; Jeon, 2509.01687. All hits outside 2509.01687 read, except the 98 hits of "ill-posed" in 2306.04193 (C^(2,beta) and W^(2,p) ill-posedness, single patch). Result as before: no statement on same-sign exterior contacts in any of them.
- Two README sentences made exact. (1) "They cite it for well-posedness and singularity formation only" was slightly too narrow: 2612.35286 (pp. 2-3) also notes that the framework allows exterior contact, with two patches of opposite sign as example. (2) 2611.31923 (p. 4) summarises 2509.01687 as "allowing patches to touch at a point" without the sign condition.
- Checked and added to the README: reference [21] of 2509.01687 ("J. Jeon and A. Zlatos, in preparation") is cited on p. 3 for continuous solutions with regular level sets. That fits 2512.16128. It is not announced as an ill-posedness paper.
- New external check, num/check_published_band.py: the closed forms p, q, a of the matrix A (Section 3, Step 6) against the instability thresholds printed in 1904.13380, pp. 24-25. Euler limit alpha -> 0: 0.639232 (printed 0.63923). SQG limit alpha -> 1/2: 0.711285 (printed 0.71129; their formula (4.5) has the root 0.711285) and 0.517559 (printed 0.51756). Added as item 13 in Section 6.
- (1.4) of 2509.01687 compared with the source: quoted correctly; 2000 random closed curves: smallest ratio right side / left side 1.017.
- Edits in solution.md, Section 7 (18:21Z): what (b) uses from 2509.01687 is now named exactly (definitions and (1.4)); "Constants and rates" is an item of its own. sha256 after these edits a47a2100..., after adding item 13 4724607671dd7ddcbf0267b289b301d2edfaa9e7812ebe9d70ceea53c1659186. Rendering check: nothing lost.
- All differences between the version read by reviewer E and the present solution.md were read once more, word by word: only the logged repairs and additions. The two conditions added in the proof of Corollary 8.2 were recomputed: (4.2) and x_k <= r_0/8 give delta_k^(2/3) <= x_k/4 <= r_0/32 < r_0/4.
- Correction to the entry of 17:57:40Z, where a sentence is cut off: the wall times of the 13 reruns were 4.6 s to 178.3 s.

## 2026-12-31T18:28:59Z — S14 opened: fresh-context review F of the final text
- Reason: solution.md has changed since review E (repairs, escapes, item 13 of Section 6, Section 7). No reviewer has seen the present form. Text given to F: drafts/solution_v7_given_to_F.md, sha256 4724607671dd7ddc....
- Brief: whole text, no access to earlier reviews before the own reading is finished; weight on the use of Definition 1.5, part (b), Proposition 2.1, the passages changed since E, Section 8, and the accuracy of README.md and status.json. Report: reviews/review_F_final_state.md, scripts: scratch_revF/.

## 2026-12-31T18:29:26Z — notes_M1.md compared with the authors' TeX source (review F still running)
- src/2509.01687/tex/touching_patches.tex, lines 39667 ff. (characters): the quotations of Definition 1.5, Remark 1 after it and Theorem 1.6 in notes_M1.md agree with the source.
- The TeX file has 1702 lines with commented-out text. Searched for ill-posed, unstable, same/opposite sign, touch, counterexample, open problem, conjecture, in preparation. Relevant: line 305, an unfinished sentence ("if two patches with the same strengths ... have H^2 boundaries and touch, one can use the integral form ... to show that", it ends there), and lines 844-884, an older version of the heuristic of pp. 10-11. No proof and no announcement of an ill-posedness theorem. The novelty statement is unchanged.

## 2026-12-31T19:18:12Z — review F received: passed, no gap, no must-fix item; S14 finished
- reviews/review_F_final_state.md (final version 19:17Z; first version 18:44Z, written before F opened the earlier reviews, the log or the plan). Verdict: part (a) proved given Theorem 1.6 of 2509.01687; part (b) proved without it; Propositions 2.1 and 8.1 and Corollary 8.2(a)-(c) proved. Weakest step according to F: the quadratic term (3.13c) and part (3) of (8.8); it holds, by hand and numerically.
- F's own computations (scratch_revF/): (3.6) to 2.3e-10; limit of dI/dtau from undifferentiated velocities; full nonlinear evolution of two fronts at gap 1e-7, theta = (1,2), tau = 12: 54.844 / 38.790, linear prediction 54.842 / 38.792; opposite signs bounded; the 33 stored outputs rerun, all identical.
- Four minor objections, all repaired (drafts/apply_revF.py):
  (1) Step (B4) of Section 8 used UT <= r/4 without a reason; now the reason is given (condition in (B2), UT <= r/512; recomputed).
  (2) "All outputs in num/ reproduced" was too strong when I wrote it (status.json, and the log entry of 18:10Z, "every output in num/"): two of the 15 stored two_patches.py runs had not been repeated (out_tp_a10_11_1e-4_ref05, out_tp_a16_1m1_1e-3_ref2; neither is quoted in solution.md). Repeated now by F and by me (scratch_repro/): identical. Their commands are added to the README. The current reruns of the three scripts changed later are in scratch_repro/final/ (compared: identical apart from the time lines); the README says so now.
  (3) status.json described the changes after review E incompletely; the text is rewritten.
  (4) Section 6, item 6: thresholds 9.24, 59.05, 552.8, hence n_0 = 10, 60, 553 (before: 9.2, 59, 553; n = 59 is still weakly unstable). Recomputed: s^2 < 0 for all tested n >= n_0, s^2 > 0 at n_0 - 1.
- solution/solution.md: sha256 1e64ce0138d66c6c632d9314833e5181b250f3ada0356efb764c81556a5c335a. Two lines differ from the text given to F. Rendering check: nothing lost. solution/code/ equals num/.
- Correction to the entry of 18:29:26Z: "lines 39667 ff." is a character offset in the TeX file, not a line number.
- No open item in plan.md.

## 2026-12-31T19:19:40Z — reviewer F's nonlinear two-front computation rerun and quoted in Section 6
- scratch_revF/t9_front.py: nonlinear evolution of two periodic fronts over a flat strip (graph form, Runge-Kutta, period 48 gaps), F's own code. F's report quotes the run alpha = 1/6, theta = (1,2), delta = 1e-7, b = 0.5 up to tau = 12, but its output was not in scratch_revF/. Rerun from a copy in scratch_repro/revF/: 54.8440 / 38.7897, linear system 54.8422 / 38.7922; with half the time step 54.8440 / 38.7900. Confirmed. Also theta = (1,1), delta = 1e-6, tau = 16: 29.580 / 29.600 against 29.584 / 29.601; theta = (1,-1), delta = 1e-6: at most 1 at all printed times up to tau = 24.
- What this does and does not show: flat base and periodic boundary conditions, so it tests the linearisation and the growth, not the geometry of two closed curves. That is tested by num/two_patches.py.
- solution.md, Section 6, last paragraph: F's computations added, with these numbers. sha256 c46dccc130cf64c833e9f2d0275ce6f4ff9fa8d177519a49b85ee29ab94056bd. Rendering check: nothing lost. Three lines differ from the text given to F.
- plan.md: no open item. No process of this run is active.
