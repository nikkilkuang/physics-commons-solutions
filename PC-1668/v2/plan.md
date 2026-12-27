# plan.md: PC-001668 follow-up (Theorem A unconditional and self-contained)

Status words: OPEN, WRITTEN (in the draft, not yet passed by a reviewer), DONE (passed), FAILED (with reason). Times are UTC.

## Exact target statement

**Theorem A.** Let (M_K, g_K, K_K) be the complete two-ended t_BL = 0 slice of Kerr with M = 1, a = 3/5, S its
bifurcation sphere, r_+ = 9/5, A = 72 pi/5. There is eps_0 > 0 such that for every eps in (0, eps_0) there are smooth,
complete, asymptotically flat vacuum data (M, g, K) with:
1. (g, K) = (g_K, K_K) on {r < r_1} and on the other Kerr end, r_1 > r_+ fixed;
2. outside a compact set of the designated end, (g, K) is the BL t = 0 slice of Kerr with mass 1 - eps and the same
   signed angular momentum, so m = 1 - eps;
3. S is a connected outermost MOTS (theta_+ = theta_- = 0) and strictly minimizes area among enclosures;
4. the data may be taken with no continuous symmetry (in particular no U(1));
5. on the gluing shell the data converge to Kerr in every fixed C^k, as O(sqrt(eps)).
**Corollary.** Any J determined by the fields (or jets) on S with J = |J_KN| on Kerr horizon sections gives J(S) = 3/5,
right-hand side 1, m^2 = (1 - eps)^2 < 1.

"Unconditional" means: every step is proved in the document, or is a literally quoted published theorem whose hypotheses
are all checked in the document. No "standard extension" is left.

## Checklist

| # | Step | Routine? | Status |
|---|---|---|---|
| P1 | Conventions; constraint densities; relation (H, M_j) <-> Chrusciel-Delay (J, rho); KID equations | yes | DONE, passed by reviewers C (round 1) and E (round 2); later changes passed by F (round 3) (sol. 2.1, 2.3; check 2) |
| P2 | KIDs on the Kerr annulus are exactly span{(N, beta eta), (0, eta)} | no | DONE, passed by reviewers A and C (round 1), D and E (round 2); later changes passed by F (round 3) (sol. 2.4 and App. B; route A; route B as check 8; Weyl invariant now proved, check 11) |
| P3 | Projected solver at the Kerr reference: exact theorem quoted, each hypothesis checked | no | DONE, passed by reviewers A and C (round 1), D and E (round 2); later changes passed by F (round 3) (sol. 4.1-4.3: route A, all hypotheses hold; only existence and uniform bounds are taken from the source, see the notes below; App. A: route C as a second proof, A.3-A.6 rewritten after round 1). M1 DONE |
| P4 | What the quoted theorem does not state: continuity in the base data, uniqueness; and what its authors leave to the reader: differentiability of the nonlinear map, smoothness across the boundary | no | DONE, passed by reviewers A and C (round 1), D and E (round 2); later changes passed by F (round 3) (sol. 4.4: route A; sol. 6.4: route B; both kept) |
| P5 | Detection of the residual by the two pairings (Gram determinant) | yes | DONE, passed by reviewers C (round 1) and E (round 2); later changes passed by F (round 3) (sol. 4.5; exact positivity, no Gram determinant needed) |
| P6 | Exact compact linearized waves (algebraic right inverse) and formula (1) with R1-R6 in full | no | DONE, passed by reviewers B and C (round 1), E (round 2) and F (round 3) (sol. 5.1-5.6: route A; route C as check 5) |
| P7 | Ring values, e_1 + e_2 < 0 (exact rationals) | yes | DONE, passed by reviewers B and C (round 1), E (round 2) and F (round 3) (sol. 5.7; check 6) |
| P8 | b_0 = (-1, 0): Green identity for the Kerr family | no | DONE, passed by reviewers B and C (round 1), E (round 2) and F (round 3) (sol. 6.1: route A; check 7) |
| P9 | Taylor expansion (2) and the degree argument, in full | yes | DONE, passed by reviewers B and C (round 1), E (round 2) and F (round 3) (sol. 6.2-6.3) |
| P10 | Horizon: H > 0, theta_+ > 0, outermost, strict area minimization, finite-perimeter version | yes | DONE, passed by reviewers C (round 1) and E (round 2); later changes passed by F (round 3) (sol. 7) |
| P11 | No continuous symmetry (time graph in the outer exact Kerr region) | yes | DONE, passed by reviewers C (round 1) and E (round 2); later changes passed by F (round 3) (sol. 8) |
| P12 | Corollary arithmetic; open exterior conditions | yes | DONE, passed by reviewers C (round 1) and E (round 2); later changes passed by F (round 3) (sol. 9) |
| P13 | Optional: strictly future cut (theta_- < 0), only if short | no | DONE, passed by reviewers C (round 1) and E (round 2); later changes passed by F (round 3) (sol. 10: route A) |
| P14 | Scripts that reproduce every number and check every algebraic identity | yes | DONE (verify/run.sh, all pass) |
| P15 | Fresh-context reviews: (a) P3-P4, (b) full draft, (c) re-review after fixes | - | DONE. Round 1: B PASS, C and A PASS AFTER MINOR FIXES. Round 2: E (full text) PASS AFTER MINOR FIXES, D (solver) PASS, first proof of Prop. 4.2 PASS AFTER MINOR FIXES. Round 3 (04:56-05:31): F (all changes, then the full text) PASS for Theorem A items 1-5, the Corollary and Corollary 10.1; "Is Theorem A proved unconditionally? Yes."; five minor and thirteen typographical findings. All findings of all rounds fixed. The last wording changes (`reviews/changes_after_round3.md`) were reviewed in round 4 (P17) |
| P16 | Numerical test of Proposition 4.2 on the Kerr shell itself (four of six reviewers list it as not checked). Time box 1.5 h. Evidence only | - | DONE at 05:58 (axisymmetric data, both KIDs): `solution/verify/evidence_kerr_solver/` |
| P17 | Round 4: fresh-context review of the exact final text: do the pieces fit together; all changes after round 3. Time box 1.5 h | - | DONE at 06:09 (reviewer G, `reviews/round4_G_joints.md`): PASS for Theorem A items 1-5 and the Corollary, PASS AFTER MINOR FIXES for Corollary 10.1; "Is Theorem A proved unconditionally? Yes."; seven minor and six typographical findings, all fixed by 06:19 |
| P18 | Round 5: short fresh-context review of the new numerical test (P16) and of the 18 edits made after round 4. Time box 45 min | - | DONE at 07:39 (reviewer H, `reviews/round5_H_evidence.md`; the time box was exceeded, because the reviewer planted 23 errors and tested other meshes and another x(r)): the numbers are right and support what Section 11 claims; no fatal or major finding; seven minor and two typographical findings, none affects the proof, all fixed by 07:41 |
| P19 | Round 6: short fresh-context check of exactly the changes made after round 5 (six passages, README and scripts of the test), because a false sentence had come in through an edit after an earlier round (H, F3). Time box 20 min | - | DONE at 08:06 (reviewer I, `reviews/round6_I_changes.md`): no fatal or major finding, nothing touches the proof; the repairs of F1–F9 are made; five minor points (sentences on the numerical test that claimed too much or were incomplete), four typographical ones and one of wording; all fixed |
| P20 | Last check: a fresh reader compares exactly the sentences changed after round 6 (three passages of the text, main README, README of the numerical test with one new run) with the outputs and the reports. No new computation. Time box 15 min | - | DONE at 08:27 (reviewer J, `reviews/round7_J_last_edits.md`): no fatal or major finding, nothing touches the proof; every number in the changed passages agrees with the outputs; the Corollary justifies the sentence on the first question; eight small findings (three minor, three typographical, two of wording), all fixed |
| P21 | Round 8: the horizon argument was part of four full reads (C, E, F, G), but no reviewer had it as their own step. A fresh reviewer gets only Sections 1, 2, 7 to 10 as their step (outermost, area-minimizing, no symmetry, Corollary, strictly future cut), and the two passages changed after round 7. Time box 40 min | - | DONE at 09:14 (reviewer K, `reviews/round8_K_horizon.md`): no gap found. PASS for item 1 near S, item 3, the Corollary and Corollary 10.1; PASS AFTER MINOR FIXES for item 4 and the paragraph on exterior conditions (one point: closeness in every C^k, not only in C^2). Four minor and four typographical findings, all fixed |
| P22 | Round 9, last review: the waves and the final solve (Sections 5 and 6: formula (1), R1-R6, degree argument) had only one reviewer with this as their own step (B, round 1); the solver had two, and the second one found an error that the first had missed. A fresh reviewer gets this step on the final text, and the ten passages changed after round 8. Time box 45 min | - | DONE at 09:45 (reviewer L, `reviews/round9_L_waves.md`): no error found. PASS for Proposition 5.1 (formula (1)), Section 5.7, Lemma 6.1, Sections 6.2 and 6.3, and Section 6.4, each given the solver; PASS AFTER MINOR FIXES for the ten passages changed after round 8 (two of my edits claimed a little too much). Two minor and three typographical findings, all fixed |
| P23 | Round 10: the gluing step (Section 4 with the quotation, the hypothesis table and the first proof; Appendices A and B) as a separate step on the final text. It had two dedicated reviewers (A, D), but only in rounds 1 and 2; the first proof was rewritten after that and was since then only part of full reads (F, G). The ten passages changed after round 9 are included. Time box 50 min | - | DONE at 10:30 (reviewer M, `reviews/round10_M_gluing.md`): no gap found; "Is Proposition 4.2 proved unconditionally? Yes, by Appendix A." PASS for the quotation, for Lemma 4.1 with Lemma 2.2 and Appendix B, for the second proof (Appendix A), for Lemma 4.3, for Section 6.4 and for the ten passages changed after round 9; PASS AFTER MINOR FIXES for the table (row H14) and for the first proof (one step in the printed proof of the source theorem needs a small correction for base data other than Kerr; now corrected in Section 4.4). Three minor and seven typographical findings, none affects Theorem A, all fixed |

## Routes for the non-routine steps

**P2 (KIDs).** Time box 1 h.
- Route A: KID -> spacetime Killing field (Moncrief; Beig-Chrusciel), then the complex Weyl invariant 48M^2/(r+iaz)^6 has
  independent gradients, so xi^r = xi^z = 0, then the block Killing equations.
- Route B: exact linear algebra at one rational point: the integrability conditions on the 10 initial jets have rank 8.
- Route C: solve the KID equations directly on the slice by Fourier modes in phi and power series in (r, z).

**P3 (projected solver).** Time box 5 h (milestone M1 at 07:51).
- Route A: Chrusciel-Delay Theorem 5.9 with Proposition 5.10 and Corollary 5.11 (exponential weights), literally.
- Route B: their abstract Theorems 3.6 and 3.9 with Propositions 3.16 and 3.17, checking the weight conditions by hand.
- Route C: direct proof in our setting: rescaled metric x^{-4} g has bounded geometry, exponential weight e^{-1/x}; Hardy
  and Killing-operator inequalities near the boundary; Rellich; Riesz; scaled interior estimates. To be an appendix.
- Route D: Corvino-Schoen section 4 with the closing Remark of 4.3 (the earlier run's route, now only a fallback).

**P4 (continuity in the base data).** Time box 2 h.
- Route A: uniform bound on the inverse (Chrusciel-Delay Theorem 3.6) + uniqueness in a uniform ball => continuity.
- Route B: avoid it: implicit function theorem at the fixed Kerr reference, with the squared wave amplitudes among the
  unknowns and tau = sqrt(eps) as the parameter. Then no degree and no nearby base data are needed.
- Route C: compactness: bounded solutions along b_j -> b have weak limits that solve the limit problem; uniqueness.

**P6 (waves and formula (1)).** Time box 4 h.
- Route A: exact algebraic right inverse on Fourier mode n (24 x 24 prolonged adjoint system), then the exact Gauss
  identity for the raw wave, then the H^1 x L^2 bound of the charge form.
- Route B: WKB expansion to order n^{-L}, then the linear projected solver of P3 on a subannulus.
- Route C (check only, not a proof): build the corrected wave numerically on a tube and compare its charge with (1).

**P8 (b_0).** Time box 1 h.
- Route A: Green identity on [r_a, R], flux conserved, limit R -> infinity.
- Route B: exact integration in z of the flux at finite r with computer algebra.
- Route C: Komar/Smarr identities for the Kerr family.

**P13 (strictly future cut).** Time box 1.5 h, only after M2.
- Route A: push the slice to the future near the bifurcation sphere along a timelike field, compactly supported in
  {r < r_1}; theta_+ and H are controlled by one derivative at the bifurcation sphere.
- Route B: explicit slice in ingoing Kerr coordinates.
- Route C: drop it and say so.

## Obstruction notes
No route that was started has failed. Points where the first plan was not enough, or a route was dropped:
- **P3, route D (Corvino-Schoen as the input): dropped.** Their Theorem 2 has a clause on the cokernel, but the proof is written out
  near Minkowski data, with a remark on the changes for the general case. This was not worked out here, because routes A and C do not need it.
- **P4: the quoted theorem does not contain continuity in the base data.** Chrusciel-Delay use such continuity in their own applications
  without proof (pp. 37, 57). It had to be proved (sol. 4.4) and is also avoided (sol. 6.4).
- **P4: the source says that a bootstrap "does not appear to work for solutions in Sobolev spaces" (p. 18).** This looked like an
  obstruction for sol. A.5. It is none for smooth base data in dimension 3: the coefficients of limited regularity are functions of the
  solution and improve with it, and the products close for k >= 2 (index count: with the sharp multiplication theorem it fails for m = 2 and holds for m >= 3; with the simple rule of A.6 it holds for m >= 4, where A.5 starts).
- **P4: the first version of sol. A.5 used Schauder theory for Douglis-Nirenberg systems.** Correct but not elementary; replaced by an L^2
  argument with difference quotients after round 1.
- **P3/P4: the Hölder part of the quoted theorem cannot be used with equal exponents if the weight psi = e^(-s/x) is kept.** Reviewer A found
  that the first version of the first proof did this (t = s = 1). For this psi the interior estimate (CD B.4) with Def. 3.12 needs t < s, and
  (CD 3.25) needs t >= s/2 (`tools/check_hoelder_weights.py`). The source avoids the restriction by changing psi by a power of x (p. 26, details
  left to the reader). My first correction said that the source does not cover this case; that was wrong and is removed. The first proof
  now takes smoothness from sol. A.5 and does not use the Hölder statements at all.
- **P4: the inverse function theorem of the source (CD Prop. G.1, pp. 77-78) does not give the bound on the potentials that continuity needs.**
  On p. 14 it is applied with the correction (delta K, delta g) as the unknown, so it bounds (delta K, delta g) and not (Y, N). The first proof
  cited it for a bound on (Y, N); this was my error, found by both reviewers of round 2 (E,5 and D,3). Replaced by a contraction argument in the
  space of the potentials (sol. 4.4), from the uniform isomorphism CD Theorem 3.6 and the derivative bounds of Lemma A.4. The second proof
  (Appendix A) and the second final step (sol. 6.4) were not affected.
- **P2, route B** (linear algebra at one point) only bounds the dimension for the point tested. It is kept as a check, not as the proof.
- **P10: the first version of "outermost" covered only surfaces outside S** (found by reviewer C). The proof now covers all domains that
  reach into M_+.
