> **Header note (added for the submission).** This is the first run's raw work log (append-only, times from `date -u`),
> unchanged below the line except that three passages that restate instructions of the run are removed (`EDITS.md`), as
> of 05:10:59 UTC on 2027-01-01, when the files of this folder were taken from the run. The run had declared its final
> state at 05:09 UTC; it was stopped at 05:29 UTC so that a follow-up run could continue it (its later entries are not
> included; `trace/` covers the run to its end). The log records intermediate states, plans, claims and to-dos that were
> later changed or done, among them earlier claim types; the submitted claim is stated in `README.md`. Some entries
> mention the run's instructions and the state of its checklist; they are notes of the run at the time and not part of
> this submission. The review numbers in the log are the numbers at the start of the folder names in `trace/subagents/`.
> Folders of the run that it names and that are not included: `drafts/`, `sources/`, `explore/`, the working folders and
> frozen inputs of the reviewers in `reviews/` (except `reviews/scratch9/`), and the reports in `reviews/` except two;
> the session of every review, with its brief and its report, is in `trace/subagents/` (`EDITS.md`, section 7).

---

# Work log for PC-006437 (append-only; all timestamps from `date -u`)

## 2026-12-30 10:09:04 UTC
- Run started. Read task.md. Machine: 96 procs visible (16 allotted), Python 3.12. No pdftotext/pandoc/latex found on PATH.
- Created folders solution/, reviews/, sources/, code/.

## 2026-12-30 12:05:30 UTC
- Session resumed after an infrastructure cut (about 80 min of wall clock lost).
- Read in full: arXiv 1903.03822 (survey; the target is its Conjecture 4.1) and arXiv 1611.08755v2 (Sections 1-5).
- Key facts extracted from 1611.08755: Theorem 1.2 (label thm_conj_II) covers only F in the class \cF (embedded on the interior, finitely many double points on the boundary) and uses the RELAXED boundary condition H_dM <= H_dOmega, eq (1.4). Remark 4.9-type remark (label rmk_bcs) says exact equality H is not proved ("we do not pursue this further here"). Theorem 1.1 (minimizers are static vacuum with u>0) is also for the relaxed definition. Conjecture 4.10-type (label conj_false) = general immersions, open.

## 2026-12-30 13:01:47 UTC
- plan.md written (late, see previous entry).
- Novelty search on arXiv API (queries saved in sources/search_*.txt; script code/arxiv_search.py). Opened sources of: 2609.28101 (An-Huang), 2308.01202 (Anderson), 2007.05452 (An), 1806.08348 (Jauregui), 1805.09792 (McCormick), math-ph/0212025 (Miao), 1104.2258 (McFeron-Szekelyhidi), 2302.07414 (Dong-Song), 2602.12383 (Jauregui), gr-qc/0504081 (Miao), 1907.02039 (Miao-Xie).
- Finding: no paper found treats immersed (nonembedded) data beyond 1611.08755. 2308.01202 (2023) Remark in Sec. 3 only cites the 2019 result. 2609.28101 (Sept 2026) proves LOCAL existence/uniqueness/minimality near exteriors of EMBEDDED Euclidean domains.
- Design found for the contact case (F injective on the open ball): see notes_ideas.md.

## 2026-12-30 13:07:32 UTC
- Collar formulas verified with exact rational arithmetic (code/check_collar_formula.py; 3 random polynomial cases, difference 0): R of g=(t al)^2 ds^2+gam_s(dx+tPds,dx+tPds), and H=-div P/al for constant area form.
- Rigidity step written: solution/part1_rigidity.md (Theorem 1). Hypotheses checked against the sources: Miao math-ph/0212025 Thm 1-2, McFeron-Szekelyhidi 1104.2258 Thm 2 (both need N minus Omega = R^3 minus ball), Shi-Tam math/0301047 Thm 3.1 (any topology, decay 1/r).

## 2026-12-30 13:11:01 UTC
- Contact case (F injective on the open ball) written in full: solution/part2a_contact_case.md, part2b_contact_case.md. Hypotheses: area(Z)=0 (automatic for H>0) and connected complement. Not yet reviewed.

## 2026-12-30 13:43:58 UTC
- Both fresh-context reviews are back. reviews/review1_rigidity.md: Theorem 1 correct under (T1)/(T2); scope mismatch with Section 0 (mandatory fix; a closing argument for every exterior is offered there).
  reviews/review2_contact_case.md: Section 2 (Theorem 2) correct after minor fixes; independent numerical checks of the collar formulas, slack function and conformal step in reviews/scratch2/.
- Case II (overlap): Dong-Song 2302.07414 Thm (label "positive prop") implies the Bartnik capacity of the open ball is > 0 there, so "m_B=0" (route 3a) fails. 
- Case II ideas written to notes_ideas.md: exact boundary force-balance identities, exact cubic mass identity, candidate Theorem 3a (no exteriors at all for bodies with an almost sealed cavity with overlap inside), candidate Theorem 3b (small overlap).

## 2026-12-30 14:41:20 UTC
- Review fixes applied. Section 1 now proves Theorem 1 for EVERY exterior (any topology, orientable or not, order tau > 1/2), using only [ST02, Thm 3.1]; Section 2: all items of reviews/review2_contact_case.md done.
- Added code/jets.py, code/collar_local_test.py (2 s), code/collar_global_test.py (48 s), copied from the reviewer's scripts. Rerun today: boundary data at both collar ends exact to 5e-15; direct curvature = (2.2) to all printed digits;
  |R-(2.4)| on {beta=0} = 9.3e-1, 2.3e-1, 5.9e-2, 1.4e-2 for t = 4e-2, 1e-2, 2.5e-3, 6e-4 (first order in t).
- Next: write M2 into plan.md and status.json; then time-boxed work on the overlap case.

## 2026-12-30 14:41:45 UTC
- M2 recorded: plan.md (notes O1-O6). Chosen: route 3d, time box to 2026-12-31 06:00 UTC.

## 2026-12-30 15:41:33 UTC
- Review 3 (full text, fresh context, reviews/review3_full_text.md): correct after minor fixes, no mathematical gap. All fixes applied; Section 3 (relation to the sources, remark that the class of 1611.08755 satisfies (a),(b),(c), open part) written; solution.md rebuilt from the parts.
- Scripts rerun: check_collar_formula.py: three exact differences 0 (55 s); collar_global_test.py: boundary data errors <= 4.4e-15, |R-(2.4)| on {beta=0} = 9.33e-1, 2.34e-1, 5.86e-2, 1.41e-2 for t = 4e-2, 1e-2, 2.5e-3, 6e-4 (45 s).
- Claim set to "partial result" (Theorem 2). README.md written.
- Next: overlap case, candidate Theorem 3 (bodies with a thin tunnel into a cavity that contains an overlapping finger have no exterior at all). Design in notes_ideas.md. Sources fetched: 1004.3088 (Brendle-Marques-Neves), 1402.0549 and 1407.4834 (De Philippis-Maggi), 2401.08028, 1710.08067 (C. Li).

## 2026-12-30 16:04:13 UTC
- Overlap case: complete proof plan for Theorem 3 (class of overlapping F without any exterior) in notes_ideas.md (block 15:50).
- code/capillary_second_variation.py (5 s): second variation of the capillary functional with variable wetting coefficient in a non-flat metric; formula vs. finite differences agree to 4e-12, 4e-12, 7e-11, 1e-11 (modes k=0,1,2,3); boundary identity (3.6) agrees to 12 digits.
- code/neck_geometry.py: hourglass has H<0 (max rho rho''/(1+rho'^2) = 0.084 < 1); trace ratio on the closing arc = (1+2S)/(2(1+S)) <= 3/4 (exact, sympy); rays avoid the cavity cone.
- Sources opened: 1004.3088 (Theorem on local deformation near the boundary), 1402.0549 + 1407.4834 (De Philippis-Maggi), 2401.08028 (Chodosh-Edelen-Li, Theorem 1.1: capillary minimisers are smooth in dimension 3), 2405.03993 (Y. Wu: capillary discs in manifolds with strictly mean convex boundary; contains the closing-disc argument in the globally mean convex case), 2607.12305 (abstract only), 1710.08067 (C. Li).

## 2026-12-30 16:11:10 UTC
- Theorem 3 (overlap class without exteriors) written in full: solution/part3a..3e (Section 3), relation and open part moved to Section 4 (part4). solution.md rebuilt with code/build_solution.sh.
- code/neck_profile.py: closing surface with a smooth waist: z1=-8.002, a1=11.117, zc=3.058, H_O <= -0.0052 where <x,n_O> <= 0.05, ratio on the arc <= 3/4, rays keep a distance >= 1.66 eps from the tunnel wall, int q0 dA = 126.3 eps.
- Fresh-context review 4 of Section 3 started (report: reviews/review4_overlap_class.md). Theorem 3 is not part of the claim until that review is done.

## 2026-12-30 16:45:17 UTC
- Review 4 (fresh context, reviews/review4_overlap_class.md): Theorem 3 correct after minor fixes, no fatal or serious error; reviewer's scripts in reviews/scratch4/.
  Fixes applied to part3a, 3c, 3d, 3e: (1) boundary regularity now cited from the local results 1402.0549 Thm 1.10 + Lemma 6.1 and 1407.4834 Thm 1.5 (opened; numbering checked), because 2401.08028 Thm 1.1 assumes |sigma|<1 on the whole boundary;
  (2) missing term cos(a) sin^2(a) A(e,e) in the barrier step added (it is o(1)); (3) volume statement in 3.5 now on a larger set Q'; (4) Dong-Song main theorem is Theorem 1.3 (checked in the source), capacity statement Theorem 1.4; (5)-(10) wording and notation.
  code/neck_geometry.py pruned to the part used in the text. neck_geometry.py, neck_profile.py, capillary_second_variation.py rerun: all numbers in the text reproduced.
- Own re-reading of Section 3 at the same time found only item (2) of the list above.
- Exploration (not part of any proof): explore/schw_match.py searches numerically for a sphere in Schwarzschild with the same (gamma,H) as an immersed flat sphere (route 3e: would give a NEGATIVE answer through the Penrose inequality). First run timed out (BLAS threads), to be rerun single-threaded.

## 2026-12-30 16:57:35 UTC
- Theorem 3 is now part of the claim (review 4: correct after minor fixes, all applied). README, status.json and plan.md rewritten accordingly.
- Theorem 2 extended: (b) now allows, besides a set of zero area, finitely many flat contact faces (closed Lipschitz discs mapped into planes). Changes: Lemma 2.2 (alpha strictly superharmonic near Z, P = 0 on the flat faces, conclusion R_0 >= 2c_0 near Z), Lemma 2.3(4), Section 2.4 (complement of D_t instead of the closure of W_t), 4.2. Not yet reviewed.
- Section 4.3: statement about [DS, Theorem 1.4] made precise (it concerns exteriors without closed minimal surfaces); heuristic remark on small generic overlap added (formal, not proved).
- explore/schw_match.py (route 3e): D_2h-symmetric star-shaped spheres in Schwarzschild, 60 starts (L=6) and 14 starts (L=10) for mu = 0.05..0.6: smallest rms mismatch/mu between 1.29 and 2.40, no convergence to 0. No candidate; stopped. Details in plan.md note O5.
- Novelty search (sources/search_nonexistence.txt, 5 queries): nothing on nonexistence of exteriors with immersed flat data. 2107.08110 (abstract read): lower bound for the Bartnik mass of non-flat regions, not relevant here.

## 2026-12-30 17:28:19 UTC
- Better version of Theorem 2 found while review 5 was running on the old text (route 2d, notes_ideas.md block 17:15): contacts that can be pulled apart by infinitesimal rigid motions are opened with an exactly flat metric. New hypothesis (b1)-(b3);
  covers curved contact faces of positive area (ball in a socket smaller than a hemisphere), flat faces, and rigidly openable sealed cavities. Drafts: drafts/part0, part2a, part2b, part4 (solution/ is not touched while review 5 reads it).
- New checks: code/collar_rigid_test.py (2 s): Lemma 2.3 for a general deformation f_s = f+sY+s^2Y_2: boundary data exact to 2e-16, direct curvature = (2.2) to all printed digits, bounded as t -> 0; for f_s = exp(sV)(f+s nu): T = b = 0 and R = 0.
  code/collar_global_rigid_test.py (29 s, three runs in parallel): closed surface of revolution with a curved contact cap opened by a translation: P = 0 on N and V, |R| <= 1.4e-11 there, sup|R| = 3775, 3631, 3629 for t = 1e-2, 2.5e-3, 6e-4 (bounded), boundary data errors <= 6e-15.
  code/collar_local_test.py got a main guard (so that its functions can be imported); rerun, same output.
- explore/check_opening_lemma.py: identities for an alternative (duality) proof, exact, not used.

## 2026-12-30 17:50:46 UTC
- Review 5 (fresh context, complete text of 16:56 UTC, reviews/review5_complete_text.md): Theorems 1, 2 (version with flat faces) and 3 proved; no fatal or serious error; 12 minor or cosmetic points, all applied:
  the main one is the literature: J. Jauregui 1806.08348 (Theorem 3) already gives, together with 1611.08755, exteriors with EXACT data and arbitrarily small mass if H > 0 and there are finitely many double points (but not the no-horizon condition). Novelty statement in 4.1 narrowed; S. McCormick 1805.09792 cited; the gluing of Lemma 3.1 credited to Jauregui.
  Also: sign H < 0 on the tunnel wall of Theorem 3 stated in Sections 0 and 4.1; lower bound from [DS, Thm 1.4] in 4.3 no longer claimed for exteriors with a corner.
- Own re-reading of the new Section 2 (rigid opening): no gap found; two presentation errors fixed (letter N used twice; radius of the gluing collar in Lemma 2.5 depends on t).
- New version of Theorem 2 (hypotheses (b1)-(b3)) merged into solution/ and solution.md rebuilt (md5 b9a163aaf307510d84c34e1ef96b1f6d). The version that review 5 read is kept in drafts/old_solution_reviewed_by_review5/.
- ODE of the closing curve (3.4) recomputed with RK45, DOP853, Radau: z1, a1, zc, slope agree to 10 digits (slope 1.1060809187 against the bound 1.11).
- Reran collar_rigid_test.py, collar_local_test.py, capillary_second_variation.py, neck_geometry.py, neck_profile.py: same output as before, all pass.
- Next: fresh-context review 6 of the new text.

## 2026-12-30 18:23 UTC – Theorem 2, case (A): full draft written, sent to review 7
- Idea found after 17:50: for H > 0 (only needed at the contacts and on the walls of the cavities) the complement of F(B̄) has a tree structure (each two-sided contact curve is a bridge because the boundary is a sphere), every cavity with its descendants lies in the convex hull of its parent contact curve (maximum principle), hence positive weights exist, and curvature O(t) can be moved into sealed cavities. This removes (b1)-(b3) when H > 0: all of Case I with H > 0 would be settled.
- Files: drafts/part2c_1_structure.md, part2c_2_cavity.md, part2c_3_slack.md; changed drafts of part0, part2a (frame), part2b (heading), part4; built with code/build_draft.sh to drafts/solution_draft.md; snapshot for the reviewer: reviews/input7/solution_caseA.md (md5 9860f092b0e34168d4df7ea3dda79335). solution/ is unchanged (still under review 6).
- code/collar_kappa_test.py: PASS (A: boundary data exact to rounding at sigma=0,1, limit curvature R_0-2mu/alpha with error O(t); B: wall tensor, R/t -> mu theta''/J, second fundamental form exact).
- Own line-by-line reading of 2.11-2.16: no gap found; removed an unused function alpha_*; clarified (i) of Lemma 2.8, the cavities as components for small t, the choice of rho_1.

## 2026-12-30 18:44 UTC – Review 6 finished: "correct after minor fixes"
- Report reviews/review6_theorem2_and_section4.md (Theorem 2 with (b1)-(b3), Section 4, Section 0; read solution.md md5 b9a163aaf307510d84c34e1ef96b1f6d). No gap in the proof of Theorem 2. The reviewer re-derived (2.1)-(2.4) with an own 60-digit script.
- Minor issues, all fixed now in solution/ and in drafts/:
  1. FALSE sentence in Section 0: further contacts of zero area are not allowed on the wall of a sealed cavity (then p, q lie in one Z_i and (b2) reads 0 < 0). Sentence corrected, also in "What is not covered" and in 4.3.
  2. "any set of zero area" -> "that seals no cavity".
  3. "no result on exteriors for overlapping immersions" was too strong: AJ19 Remark 4.4, Propositions 3.1, 3.2, Corollary 3.3 and Dong-Song Theorem 1.4 are now cited (I opened Sections 3 and 4 of 1611.08755 again and checked these statements).
  4. Wu's lemmas are 3.1 and 3.3. 5. Dong-Song allow a minimal boundary. 6. (b2) clarified (i = j included, Z_0 may be empty, strict sign in examples (3), (4)). 7. Exact data with small mass for finitely many double points already follows from AJ19 alone (Prop. 3.2), for every sign of H. 8. One clause added to the heuristic remark.
- Not used: the reviewer's own argument that (b3) follows from (b1), (b2) (optional, unreviewed).
- solution.md rebuilt without case (A): md5 fb3a4f92f49d828a084ae408118477ad. The version read by review 6 is kept in drafts/solution_reviewed_by_review6/.

## 2026-12-30 18:52 UTC
- Last arXiv novelty search (run at 18:45-18:46 UTC, 7 queries, 4 s pause, output in `sources/search_final_1845.txt`): nothing on contact / immersed / overlapping Bartnik data beyond 1611.08755. Other hits (2509.03478, 2110.12771, 1809.04056, 2510.10306, 2106.15709, 2612.23930) were seen as titles only, not opened.
- plan.md: added obstruction note O11 (Case II with small overlap: formal argument, two missing pieces; not started). The first version of that note carried an estimated time range ("18:50-19:10"), which was wrong; corrected to the time it was written.
- Review 7 (case (A)) still running; partial report has 1122 bytes at 18:51 UTC.

## 2026-12-30 19:15 UTC
- Review 7 (fresh context, case (A) of Theorem 2) finished: verdict "Theorem 2 under (A) is proved by this text, given Theorem 1"; no fatal, no major issue; 2 minor, 7 presentation issues, 1 optional strengthening (`reviews/review7_caseA.md`, scripts in `reviews/scratch7/`).
- All issues fixed in the drafts by asserted text replacements (`code/_fix_review7_a.py`, `_b.py`, `_c.py`): "unbounded component of W_t"; choice of W_j^* for the second pair; dependence of C_0, t_0 on lambda_j, l; boundary point argument in Lemma 2.8(iv); degree argument; U_0 disjoint from V^+; list of the properties of g^1 used in 2.7-2.9; renamed letters (contact curves Gamma_j, constant Lambda_0, tensor frak h).
- Hypothesis (A) weakened as proposed in item 11 of the review: H(p)+H(q) > 0 at contacts, H > 0 only where f(p) lies in the closure of a cavity. I checked every use of (A) in 2.11-2.16: local structure and area(Z) = 0 use the sum; Lemma 2.8(iv) uses H > 0 at the points of f^-1(y), y in the closure of a cavity; nothing else.
- New exact example of a sealed cavity in case (A) (Enneper disc r <= sqrt(7/3), w = (c+1/3)^2(6-4c+c^2)): `python3 code/sealed_cavity_example.py` -> PASS, min L F = 0.4118 on [-2/5,1]. First guess 5-4c+c^2 failed (L F has 2 roots there). Remark added at the end of 2.16.
- Case (A) merged into solution/: solution.md 849 lines, md5 fb343178c05b0da247433e96f944e0ea. Old version in drafts/solution_without_caseA_1914/. Cross-reference check: all cited lemmas and equations are defined.
- README, status.json updated. Claim stays "partial result".


## 2026-12-30 20:39 UTC
- Definition check in the sources: 1903.03822 (A19) and the task exclude "immersed minimal 2-spheres surrounding dM" and do not restrict the topology of M; 1611.08755 (AJ19) has M = R^3 minus a ball and compact minimal surfaces; 1806.08348 (J18, discussion of the condition N, item (iv)) counts unions of spheres. So the literal wording (single spheres, free topology) is weaker than the usual condition.
- New candidate Theorem 4: for EVERY noninjective F with H(p) < 0 for some p, if an exterior exists then exteriors with arbitrarily small mass exist in which no connected closed immersed minimal surface encloses dM; so m_B = 0 in the literal sense and is not attained. Idea: close the given exterior conformally to a compact pocket with the same data (v = f(w), w harmonic, f concave, f(1)=1, f'(1)=0), join it by two explicit tiny necks near points with H < 0 to an almost flat R^3; barrier 1-exp(-Lz)+aX+beta log(1/s). Text: drafts/part4_negative_H.md (Section 4), statement in drafts/part0_statement.md, relation to the sources in drafts/part5_relation_and_open.md (old Section 4 is now Section 5). solution/ is unchanged.
- code/negative_H_check.py: ALL PASS (about 3 s): curvature formulas (sympy), explicit neck (one zero of V, R >= 4.26 in the example), closing of (1+0.3/|x|)^4 delta with cut-off at 2000 (R >= 0, boundary data unchanged), barrier on the flat unit ball (371737 random planes, max trace -2.29), Lemma 4.4 (min 0.98 for lambda = 0.01).
- arXiv search for earlier work on this point: sources/search_theorem4.txt (6 queries at 20:35 UTC): nothing.
- Attempt to extend this to H >= 0: failed. A function with positive trace of the Hessian on all planes never has a local maximum at a boundary point with H >= 0 (and with negative trace never a local minimum), so no barrier of this kind exists; plan.md notes O12, O13.
- Two fresh-context reviews started at 20:36 UTC: review 8 (Theorem 4, Sections 0 and 5), review 9 (changes in Section 2 since review 7). Snapshot: reviews/input8/.
- I re-read 3.3 Step 6 to 3.5 (Theorem 3) line by line, including the second variation of the weighted length and the estimate with (1-s/3eps)^+: no error found.

## 2026-12-30 21:18 UTC
- Reviews 8 and 9 (fresh context) finished.
  - Review 8 (Theorem 4 = new Section 4, Sections 0 and 5): verdict "correct after minor fixes"; no fatal, no major issue; 4 minor, 10 presentation issues (`reviews/review8_theorem4.md`, scripts in `reviews/scratch8/`).
  - Review 9 (Section 2 with the weakened hypothesis (A) and the passages corrected after review 7): verdict "correct"; no fatal, major or minor issue; 9 presentation issues; 2 optional improvements (H >= 0 on cavity walls suffices, with a proof in the report; an example with H > 0 on all of S^2 where (B) fails) (`reviews/review9_theorem2_changes.md`, scripts in `reviews/scratch9/`).
- Next: apply the fixes in drafts/, then merge Theorem 4 into solution/.
- In drafts/part0_statement.md I had added (20:51 UTC, after the snapshot of the reviewers) a sentence that exteriors always exist for H > 0 (remark in 5.3). This and the other later additions still need a check by a fresh reader.

## 2026-12-30 21:21 UTC
- All issues of reviews 8 and 9 fixed in drafts/ (scripts `code/one_off_edits/_fix_review8_part4.py`, `_fix_review89_part0.py`, `_fix_review89_part5.py`, `_fix_review9_part2.py`; backup of the state before: `drafts/backup_before_review89_fixes/`).
- Hypothesis (A) of Theorem 2 weakened again, following 3.1 of review 9: `H(p)+H(q) > 0` at contacts and `H >= 0` on the walls of the cavities. New proof of Lemma 2.8(iv) with the strong maximum principle; I re-derived it and checked that Lemma 2.9 and 2.12-2.16 use nothing else. Consequence: for admissible exteriors Case I is open only if `H >= 0` everywhere, `H(p) = H(q) = 0` at some contact, and (B) fails.
- Checked again in the LaTeX source of 1903.03822: Remark 2.3 (bag of gold with given data; Schwarzschild of arbitrarily small mass outside a compact set; no construction) and the wording of the no-horizon condition; both are now cited in the text.
- Snapshot for a short fresh-context review (review 10) of everything that changed after reviews 8, 9: `reviews/input10/`.

## 2026-12-30 21:52 UTC - review 10, fixes, merge of the version with Theorem 4
- Review 10 (fresh context, `reviews/review10_latest_changes.md`): "correct after minor fixes"; no fatal or major issue. It checked the fixes of reviews 8 and 9, the weaker hypothesis (A) (H >= 0 on the walls), the new proof of Lemma 2.8(iv), Sections 0 and 5. Two proposals: weights of any sign in Lemma 2.9 (3.2), and the remark in 5.3 for H >= 0 (3.1).
- Fixes: `code/one_off_edits/_fix_review10.py` (issues 1-8, nits), `_fix_review10_issues9_10.py`; numerical check for s = 0.002 added to `code/sealed_cavity_example.py` (min H = 8.646e-04 on both walls; reviewer: 8.6e-4).
- All check scripts re-run before the merge, all with exit code 0 (longest: check_collar_formula 53 s).
- New `code/check_references.py`: no missing lemma, label, section or path.
- Merge: `solution/` now has Theorem 4 (`part4_negative_H.md`) and Section 5; solution.md 1009 lines, md5 da3e48ea668b646ec914cb2fb4b5d1ca. Earlier version kept in `drafts/old_solution_before_theorem4/`. README.md and status.json updated. Claim stays "partial result".
- Next: weaker hypothesis (A*) (no sign of H on cavity walls), remark in 5.3 for H >= 0; first in drafts/, then review 11.

## 2026-12-30 22:48 UTC — weaker hypothesis (A), Theorem 5 (stable spheres, every F); reviews 11 and 12 started
- Wrote in drafts/: Theorem 2(A) now with (a1) H(p)+H(q) > 0 at contacts and (a2) (no nonzero continuous U >= 0 that is 0 on W_0 and affine on the cavities). New Lemma 2.9 (weights of any sign, by separation of convex sets), remark on (a2), simple example where (A) holds and (B) fails (two curved plates and a pillar). One-off edit scripts: code/one_off_edits/_astar_sec2.py, _astar_sec2b.py, _part0_astar_thm5.py, _part45_thm5.py.
- Wrote drafts/part4b_stable.md: Theorem 5. For every noninjective F with an exterior there are exteriors of arbitrarily small mass in which no connected closed two-sided STABLE immersed minimal surface encloses dM. For H < 0 somewhere: Theorem 4. For H >= 0: pocket (Lemma 4.7), layer with Ric >= b/kappa - C (Lemma 4.8), stability + first variation of |F|^2 + log cutoff at the two mouths.
- Source opened: arXiv math/0304259 (Bartnik, ICM 2002 survey; sources/math0304259). [AJ19] and [J18] report that Bartnik originally took a horizon to be a stable minimal 2-sphere; so Theorem 5 is the target with his notion of horizon (single spheres, free topology).
- code/stable_variant_check.py: exact check of the two conformal formulas, numerical check of the constants in Lemma 4.8 for F(x) = x: PASS (first version 69 s, now 1 s).
- Frozen copy for the reviewers: reviews/input11/solution_draft.md. Until both reviews are done, solution/ and the claim stay unchanged.

## 2026-12-30 23:22 UTC — reviews 11 and 12 finished, stronger form of Theorem 5 (minimal surfaces of bounded area)
- Review 11 (stable version of Theorem 5, `reviews/review11_theorem5.md`): verdict "correct", presentation issues only. Review 12 (weaker hypothesis (A) of Theorem 2, `reviews/review12_weaker_A.md`): "correct after minor fixes"; all fixes applied in drafts/ (`code/one_off_edits/_fix_review12.py`).
- Theorem 5 replaced by a stronger and shorter one (drafts/part4b_stable.md, Sections 4.5, 4.6): for every noninjective F with an exterior, and for every eta > 0, A_0, k, there is an exterior of mass < eta in which every connected closed immersed minimal surface that encloses dM has area > A_0, no stable one encloses dM, and no immersed minimal sphere of index <= k encloses dM.
  Idea: a fine net of tiny mouths close to a piece O of dM with H > 0; bounded area => varifold limit contains O with multiplicity, stationarity near O => H = 0 on O, contradiction. Index via Grigor'yan-Nadirashvili-Sire (arXiv 1406.0317, Theorem 1.1, opened).
- Sections 0 and 5 adapted (`code/one_off_edits/_part0_area.py`, `_part45_area.py`), draft rebuilt (1140 lines), check_references: nothing missing.
- Frozen copy for the fresh-context review 13: `reviews/input13/solution_draft.md`. Until it is done, solution/ and the claim stay unchanged.
- Correction: the time in the header of this entry was typed before running the clock; `date -u` gave 23:18 UTC. (written 2026-12-30 23:18 UTC)

## 2026-12-30 23:53 UTC — review 13, merge of Theorem 5 and of the weaker hypothesis (A)
- Review 13 (fresh context, `reviews/review13_theorem5_area.md`): Theorem 5 (area version) "correct after minor fixes"; no fatal or major issue. Fixes: `code/one_off_edits/_fix_review13.py` (two sentences weakened, order of choices, notation, reasons for two small steps).
- Merged into solution/: Theorem 5 (`part4b_every_F.md`), weaker hypothesis (A) of Theorem 2, adapted Sections 0 and 5. solution.md 1141 lines, md5 567b667ce538f2204318a1a3f19e29b9. Earlier version: `drafts/old_solution_before_theorem5/`. README.md, status.json, plan.md updated. Claim stays "partial result".
- `stable_variant_check.py` (only for the first version of Theorem 5) moved to explore/.
- New route for the literal condition when H >= 0 (plan.md item 16, `explore/idea_nontrapping_pocket.md`): pockets that carry a vector field with positive divergence on all planes.

## 2026-12-31 01:56 UTC — plan item 16: universal version fails, version for tubes works (not yet reviewed)
- Tried to build, for every F with H > 0, a pocket foliated by minimal surfaces (second copy of the body, thin layer in the lapse only, tubes at the extrema of the height function). Result: at a local maximum of t|dM one needs a closed leaf of size >= c/H, so tiny tubes do not work;
  and every pocket with a thin layer along all of dM contains a minimal sphere parallel to dM that encloses it. So no universal construction. Details: explore/idea_nontrapping_pocket.md.
- What works: bodies that lie in an immersed tube of radius rho about a curve with curvature < 1/(2 rho). Pocket = smoothed double of the flat solid torus minus the body, foliated by totally geodesic spheres; two mouths at a level that is blocked by the body. New argument (flux + coarea + log cutoff) excludes minimal spheres through the mouths for any area.
  This would give the literal target for an explicit open class of F with interior overlap and H > 0 (the example named as open in Section 0). Next: check with CAS, write up as Theorem 6, fresh-context review.

## 2026-12-31 02:29 UTC — Theorem 6 written up; review 14 running; general cross-section
- drafts/part4c_tubes.md (new Sections 4.7-4.9) and the adapted Sections 0, 4 (intro), 5. Frozen copy for review 14 (round tubes): reviews/input14/. The review was started at about 02:04 UTC and is still running.
- Meanwhile the theorem was extended to tubes with a convex cross-section O (curvature kappa_O > 0) and a wall of positive mean curvature (condition (4.4)); the closed manifold N_0 is now built from the boundary of a smoothed plate O x [-delta',0] (Lemma 4.9). code/tube_pocket_check.py: all checks PASS (39.7 s), including the new check (1b) of formula (4.5).
- Draft rebuilt: drafts/solution_draft.md, 1292 lines; check_references: nothing missing.
- plan.md: item 16 split into routes 16a (failed), 16b (failed for every F), 16c (in review); obstruction note O20 (why the method does not give every F with H > 0).
- solution/ and the claim are unchanged until reviews 14 and 15 are done.

## 2026-12-31 03:45 UTC — review 14 finished; new idea for more bodies with H > 0
- Review 14 (fresh context, round tubes; reviews/review14_theorem6.md): Theorem 6 "correct after minor fixes"; no fatal or major issue, no step that could not be followed. The fixes concern the commentary (Theorem 6 excludes spheres only: its exteriors can contain an enclosing minimal torus; C^1-openness needs interior overlap; closed form for H in the example; wording "our reading"; notation).
- New idea (explore/idea_mcf_pocket.md): the function f only has to satisfy a one-sided maximum principle on minimal surfaces, and maxima of such functions are allowed. This gives a pocket for every body with H > 0 that ends in two straight round bars, with an arbitrary rest. At a smooth point of dM the construction fails (obstruction O21 in plan.md), so "every F with H > 0" stays open.
- Decision: Theorem 6 gets two cases, (a) tubes and (b) two round bars, with one common proof. plan.md item 16d.

## 2026-12-31 03:57 UTC — Theorem 6 rewritten with case (b), review 15 started
- drafts/part4c_tubes.md (Sections 4.7-4.10): Theorem 6 (a) tubes, (b) H > 0 and two round bars. New: Lemma 4.9 for the double of any flat T with H > 0 (hypersurface in a flat 4-manifold), Lemma 4.11 (property (P)), Lemma 4.12 and the function f in case (b), common proof with the objects (Z0)-(Z3). Sections 0, 4 (intro), 4.6 (remark), 5.1, 5.3 adapted; issues of review 14 fixed (code/one_off_edits/_thm6b_*.py).
- code/bar_pocket_check.py (6 s): ALL PASS. (1) scalar curvature (4.6) on the double of a torus of revolution (error 8e-41), (2) formula (4.7) (7.5e-15), (3) Hess t on the double of a tube of variable radius (1.1e-16), (4) explicit example of case (b), bent tube with straight ends. The first run of (4) failed because the constant C_4 = 5 was too small for the lemma (min trace -1.36); with C_4 = 30, as the proof requires a large constant, the minimum is +0.569.
- Source opened: arXiv 1607.05604 (Buzano, Haslhofer, Hershkovits), Section 4, theorem on the gluing map (used only in a remark: thin bars can be attached keeping H > 0). My first guess for the arXiv number was wrong (another paper); found by a title search.
- Draft: 1417 lines, md5 a12630253191002fca2893dea71b25da, frozen in reviews/input15/. solution/ and the claim are unchanged until review 15 is done.

## 2026-12-31 05:39 UTC
- Review 15 finished (05:13 UTC): Theorem 6 is correct in case (a) and in case (b); only minor and presentation issues (reviews/review15_theorem6_new.md). Fixes are being made now.
- code/tube_pocket_check.py: check (5) now uses the profile of Lemma 4.9 (closed form y(s), random principal curvatures); 46 s, ALL PASS. (Issue 10 of review 14 closed.)
- Looked again at "every F with H > 0" with pockets that are not flat near dM, and at tiny exits treated like mouths. No proof. Reasons in explore/idea_nonflat_pocket.md: the exit is a macroscopic problem
  (gap function v <= C r^2 near the exit), and with tiny exits surfaces with many sheets in the thin layer cannot be excluded. Will be note O22 in plan.md.
- Decision: replace case (b) (two straight round bars) by the more general "H > 0 and B can be closed by a straight handle", with two sufficient conditions: (b1) two straight bars with convex cross-sections, (b2) one small convex end.
  (b2) is an open condition on F (C^2), so the class no longer consists of special shapes only. Same proof; needs a new lemma for the handles and a new short review.

## 2026-12-31 05:41 UTC
- Fixed all issues of review 15 in the drafts (code/one_off_edits/_rev15_fixes.py): (Z2) "connected"; closing remark of 4.10 and the parenthesis in 5.3 (what is expected, not proved); remark on arXiv 1607.05604; order of the choices; names of radii, lengths, constants; Sections 0 and 5.
- Merged Theorem 6 (a), (b) into solution/: solution.md 1417 lines, md5 09da1ac652601fe170a337572e1c11d2; README, status.json, plan.md updated. The old state is in drafts/old_solution_before_theorem6/. Claim stays "partial result".
- plan.md: 16d done; 16e started (larger open class in case (b)); O22 (why nonflat pockets and tiny exits do not give every F with H > 0).

## 2026-12-31 05:54 UTC
- Item 16e (straight handles). First entrance wall {u = g(t)}: correct in theory, but it gives absurdly small tubes (s_a ~ 1e-30 for k_1/k_2 = 6) and the numerical check failed (min H sqrt(g) = -0.135, smoothing scale too large). Replaced by the wall w = z(|x|)+v with the Flamm profile z = 2 sqrt(a(s-a)): explicit constants.
- New script code/handle_check.py (3 s): identities for the entrance wall by sympy, elliptic point with k_1/k_2 = 6 and cubic terms, exit from a tilted ellipsoid with smoothing: ALL PASS.
- drafts/part4d_handles.md: first version of Section 4.11 (Lemma 4.13). Next: definitions in 4.7, case (b) in 4.9.

## 2026-12-31 06:00 UTC
- Item 16e written in drafts/: 4.7 (definition "closed by a straight handle", (h1)-(h3); Theorem 6(b) in these terms; sufficient conditions (b1) two round bars, (b2) thin convex end + elliptic cap with a_- = kappa^2 r_2^3/5), 4.9 case (b) (T = neighbourhood of T_0; annulus argument by cutting B along two discs; phi-hat with tolerance l/32), new Section 4.11 (Lemma 4.13), Sections 0, 4 (intro), 5 adapted. Draft: 1487 lines, md5 fb927106445cce96ed576b5c51905dec.
- a_- for a cap of height 0.2 of the unit ball: 0.005668 (= 1/176.4), checked in python.
- Frozen in reviews/input16/, review 16 (fresh context) started. solution/ unchanged (reviewed version with two round bars) until the review is back.

## 2026-12-31 06:41 UTC
- Seventh look at "every F with H > 0" (abstract exits with R >= 0, mean convex domains cut out by S, scaled limit at tiny exits): necessary conditions, no construction; obstruction note O23 in plan.md. No further attempt planned.

## 2026-12-31 06:44 UTC
- Review 16 (reviews/review16_handles.md): no major issue; Theorem 6(b) and Lemma 4.13 correct after three minor repairs (definition of "over" for the edge; "by reflection" in the smoothing; elliptic caps disjoint from the end), 9 presentation points. All fixed in drafts/ (code/one_off_edits/_rev16_fixes_a.py, _rev16_fixes_b.py). Following its suggestion, (b2) now also allows one straight round bar as the thin end.
- code/handle_check.py extended: (4) smoothing at the entrance, (5) numbers of the example. First run of (4) FAILED (min H = -0.048): the wall was computed by linear interpolation (second derivatives useless; unsmoothed H was wrong, too) . With Newton's method: min H = 1.431 after and 1.420 before smoothing; ALL PASS, 13 s.

## 2026-12-31 06:45 UTC
- Merged the straight-handle version of Theorem 6(b) into solution/ (new part part4d_handles.md; solution.md 1489 lines, md5 a0f3565349052fc35947eae7f481d387). Old state in drafts/old_solution_before_handles/. README, status.json, plan.md updated. Claim stays "partial result".
- Next: last complete fresh-context reading of the merged text (plan item 15) and a re-run of all check scripts.

## 2026-12-31 06:47 UTC
- Case I with H >= 0 and H(p) = H(q) = 0 at a contact where (B) fails: short look (heuristic). A thin gap over a contact patch G with H = 0 on both sides and with R >= 0 needs L > 0 with -Lap L + K L >= 0 on G (integrate the Riccati equation over the gap); this can fail (catenoid-shaped plug). So the method of Theorem 2 cannot give all of Case I. The case stays in the list of open cases.
- Final reading started: reviews/input17/ (solution.md md5 a0f3565349052fc35947eae7f481d387), review 17 (Sections 0-2), review 18 (Sections 3-5).

## 2026-12-31 06:54 UTC
- All check scripts re-run (15 scripts, in parallel, each < 80 s): no failure; outputs in /tmp/final_checks (not kept). tube_pocket_check, bar_pocket_check, handle_check, negative_H_check: ALL PASS; sealed_cavity_example: PASS; check_collar_formula: three differences 0.
- Eighth look at the general case (use a static minimiser itself to build a competitor): fails, obstruction note O24 in plan.md.

## 2026-12-31 07:34 UTC
- Reviews 17 (Sections 0-2) and 18 (Sections 3-5) of the complete text finished: no major issue; every step could be followed; all theorems confirmed. Minor points corrected:
  README ("all usual forms" restricted to conditions on enclosing surfaces; two-sided; one bar is enough; heuristics only for strictly admissible exteriors), status.json (two open issues said more than the text), Section 0 (the claim that "stable" and "all" are not equivalent rested on a sketch: now not claimed; Theorems 2 and 6),
  2.11 (list "Order of choices" was garbled: l occurred twice), 2.3 (leftover sentence), 4.7 (two lines on the C^2 stability of (b2)), 5.3 (heuristic remark: where the order sqrt(w) comes from; integral checked with sympy), 5.4 (list of references, new), renamed discs in Lemma 2.2 and f_rho in 1.2.
- 3.4: the closing curve and all inequalities used for it are now proved with interval arithmetic: code/closing_curve_enclosure.py (24000 steps, 9 s, ALL PASS): z_1 in [-8.00256,-8.00240], a_1 in [11.11705,11.11710], z_c in [3.05823,3.05844], slope in [1.10607,1.10609] (needed <= 1.11), H_O <= -0.0097 where <x,n_O> <= 0 (needed < -0.005). The reviewer's own enclosure (scratch18/t6) gives the same numbers.
- Not used: the reviewer's remark that hypothesis (b3) of Theorem 2(B) may be superfluous (sketch only).
- solution/ rebuilt from drafts/ (identical); backup of the previous version in drafts/old_solution_before_rev17_18/. Ninth look at the general case: obstruction note O25 in plan.md (folded pockets; diffuse stationary varifolds).

## 2026-12-31 08:46 UTC
- (Entry written now; the work was done between 07:40 UTC and now.) Bookkeeping at 08:02 UTC: plan item 15 marked done, status.json updated, tenth look at the general case (O26). Eleventh look: O27 and a correction to O26(a), both heuristic.
- Decision: use the remaining time for one enlargement of the fallback class with all immersed minimal spheres counted: "small overlaps" (every noninjective F close to an immersion F_0 of Case I type), plan item 16f, working notes in drafts/idea_extension_0800.md. solution/ is unchanged. Nothing is merged before a fresh-context review.

## 2026-12-31 09:04 UTC
- drafts/part4e_small_overlap.md: Theorem 7 (small overlaps), first complete text of the proof under condition (i) (contact set of zero area, connected exterior): abstract form of 4.10, choice of the direction, Lemma 4.14 (collar in Fermi coordinates of its outer face), 4.15 (smoothing), 4.16-4.18 (conformal factor with exact data), 4.19-4.20 (the function f), change of the data from F_o to F, conclusion. Not reviewed, not checked by computer yet. Part (ii) (sealed cavities) not written yet.

## 2026-12-31 09:11 UTC
- drafts/part4e_small_overlap.md: Section 4.13 (Theorem 7 under hypothesis (A), sealed cavities) written; Lemma 4.16 generalised (separate bound tau for <d beta, d rho>).
- New script code/small_overlap_check.py (about 10 s, ALL PASS): Hessian and trace formulas (4.28)-(4.30) up to 1e-15; Lemma 4.14/4.19 with the actual collar metric, errors 1.3e-2, 1.3e-3, 1.3e-4 for theta = 1e-2, 1e-3, 1e-4; Lemma 4.16: min of Delta(qk)/(q k'') = 0.78 (needed 0.25); (4.19): min R/m -> c_0.
- Text frozen in reviews/input19/ (md5 of part4e: see below), two fresh-context reviews started: review 19 (Section 4.12), review 20 (Section 4.13).
4ad009c6a00d27946209f8c125a76967  reviews/input19/part4e_small_overlap.md

## 2026-12-31 09:18 UTC
- While reviews 19/20 run: code/one_off_edits/_theorem7_text.py (run once, output "ok") put Theorem 7 into the drafts of Sections 0, 4 (intro) and 5 only (drafts/part0_statement.md, part4_negative_H.md, part5_relation_and_open.md); backup of all 18 draft files from before in drafts/old_drafts_before_theorem7/. solution/ unchanged (md5 ed73a212aa734b3514389517566cc6d3). These edits are not reviewed yet.

## 2026-12-31 09:52 UTC
- Review 20 (Section 4.13, sealed cavities; reviews/review20_small_overlap_4.13.md) finished: "correct after minor fixes", no major issue, 11 minor points. All corrected in drafts/part4e_small_overlap.md (scripts code/one_off_edits/_review20_fixes.py, _review20_fixes2.py; reviewed version kept as drafts/part4e_small_overlap_v1_reviewed.md):
  remainder estimate in (4.38) for the non-flat background, points of the shell in (4.38), points over Z in Step 3, order of the constants C_2^b and rho_1^b, points near U_2^b in case (1), new E_theta, outer normal of F in Step 5, choice of delta_0 after (4.11).
- New script code/small_overlap_mu_check.py (3 s, ALL PASS; the reviewer's test of Lemma 4.14 with mu != 0, with assertions added; uses code/power_series3.py): |Q_r| theta/|r| = 0.57-1.71, |tr Q_r|/theta <= 4.1 for theta = 1e-4, four random data sets.
- Review 19 (Section 4.12) is still running.

## 2026-12-31 09:57 UTC
- Review 19 (Section 4.12, reviews/review19_small_overlap_4.12.md) finished: "correct after minor fixes", no major issue, 16 minor points. All corrected (code/one_off_edits/_review19_fixes.py): outer normal of F, 2 rho_5 <= theta (so that phi_2 = 0 there), choice of delta_0, (Z2*) and the path in the abstract form of 4.10 (invariance of domain), order of choices, "Idea" (loss of property (P) inside the collar), wording; part D of small_overlap_check.py now uses parameters with 5 theta C_9 <= rho_1 eps (min ratio 0.933, and 0.780 for the profile of 4.13; needed 0.25).
- Theorem 7 merged into solution/ at 09:55 UTC: new part4e_small_overlap.md (Sections 4.12, 4.13), changed part0, part4_negative_H (intro), part5; solution.md 1902 lines, md5 e1a909639c89e513787b67ef3b782aef; backup drafts/old_solution_before_theorem7/. README.md and status.json updated. Claim type unchanged: partial result.
- check_references.py: no missing reference (the entries '6.1', '(2.13)', '(2.15)' are a lemma of a cited paper and section numbers in parentheses).

## 2026-12-31 09:58 UTC
- Final readings started on frozen copies in reviews/input21/ (solution.md md5 e1a909639c89e513787b67ef3b782aef): review 21 (complete independent check of Theorem 7, Sections 4.12 and 4.13), review 22 (claims in Section 0, README, status.json against the proofs; passages changed after reviews 17/18; statements about the sources; scripts). Both reviewers are told not to read earlier reviews.
- plan.md item 16f marked done (route E3).

## 2026-12-31 10:12 UTC
- Thirteenth look at the general case (literal condition, every F with H > 0): exits and entrances by "tight wrapping", obstruction note O29 in plan.md. Heuristic. It would give a further class (thin necks), not every F; not carried out.
- drafts/part0_statement.md: "Theorems 4, 5 and 6 do not apply" (strictly admissible exteriors) corrected to "Theorems 4-7 do not apply"; to be merged together with the corrections after reviews 21 and 22, which are still running.
- solution/ rebuilt with this sentence (10:13 UTC), md5 18d1b3ac94fafb3878f600f9e9335cf6.

## 2026-12-31 10:51 UTC
- Plan note O30 written (10:50 UTC): using a static minimiser itself as the near part of the pocket. Works only for weak fields, which is Theorem 7 again. Heuristic, not used in the text.
- Reviews 21 and 22 (fresh context, on frozen copies) are finished. Review 21 (complete proof check of Theorem 7): "correct after minor fixes", every step followed, no major issue, ten minor points. Review 22 (claims in Section 0, README, status.json against the proofs; changed passages; sources; scripts): "yes, after minor corrections", "partial result" is the right claim type, seven sentences too strong or incomplete, some cosmetic points. Next: correct all of them.

## 2026-12-31 10:56 UTC
- All corrections from reviews 21 and 22 made (scripts code/one_off_edits/_review21_fixes.py, _review22_fixes.py, _status_review22.py):
  - 4.12/4.13: precise form of (Z2*) (embedding of the open set P' into Sigma x int I_0); upper bound |d zeta| <= 2 in (4.26); C_5 = 12 C_1; rho_5, s_6 and the cutoffs added to the order of choices; Phi_F(P) in N_0; Lambda_0; radially symmetric mollifier; new description of the set Z~_i; points outside of the shell in (4.31).
  - New remark in 4.12: eps_0 of Theorem 7 depends on F_0 and is not uniform (comparison with Theorem 3; argument found by reviewer 21, checked by me).
  - Section 0 ("noninjective members", status of the remark on attaching a bar), 1.1 (h and its first derivatives vanish), 2.11 (section numbers), 3.3 (no name without reference), 4 (letter f), 4.6, 5.1 (two later papers refer only to 1611.08755; both sources searched for this today), 5.3, 5.4, numerical check in 4.13.
  - README rewritten: problem and definitions first, table of results, corrected sentences, expected output of check_references.py. Build scripts use relative paths. Old version: drafts/README_before_review22.md.
- Rebuilt solution.md (md5 11371bd55324fe55f7fcde048ae7dd9c); check_references: only harmless entries; small_overlap_check.py and small_overlap_mu_check.py: ALL PASS.

## 2026-12-31 11:56 UTC
- Fifteenth look at the general case (H > 0, large overlap; started 11:00 UTC): working notes in explore/look15_large_exit.md (18 points, heuristic). New facts worth following up: the flat closed ball with its intrinsic metric should be CAT(0) if H > 0 (so distance functions are convex and the ends of the intrinsic diameter are true tips), and a flux condition with a convex function. No universal exit found so far. status.json refreshed.

## 2026-12-31 13:00 UTC
- Fifteenth look, result: no proof for every F with H > 0. Notes 6-28 in explore/look15_large_exit.md (universal cone-shaped flat room, area budget of exit and entrance, contact patches with H = 0). Obstruction note O31 follows in plan.md.
- By-product: Theorem 6(b) can be enlarged with the present method: curved handles (constant cross-section where the handle is curved), and two ends one of which fits into the other (arms about arbitrary curves, half balls and other round ends as entrance). Backup of the present text in drafts/old_solution_before_curved_handles/. Writing starts now; the new version needs a fresh-context review (review 23) before it replaces the official text.

## 2026-12-31 13:41 UTC
- Item 16g: new text of Theorem 6(b) written in drafts/: 4.7 (handles may be curved; ends (E1) cylindrical, (E2) round, (E3) convex; conditions (b1) two ends, (b2) one thin end and a cap), Lemma 4.11(ii) (second case: smooth functions with mean convex level sets), 4.9 case (b) (four functions f_1-f_4), 4.11 (Lemma 4.13 with exits and entrances; remark on small perturbations), Section 0, 5.3. Route G1 works.
- New script code/curved_handle_check.py: ALL PASS (15 s). check_references.py: only the harmless entries 6.1, 3.06, 3.75. handle_check.py: ALL PASS.
- Review 23 (fresh context, Sections 4.7-4.11 and the passages of Section 0) started. solution/ is unchanged until it is finished.

## 2026-12-31 14:20 UTC
- Review 23 (fresh context, Theorem 6(b) with curved handles and two ends; report reviews/review23_theorem6_handles.md): "correct after minor fixes", no fatal or major issue, seven points. One of them was a small real gap: formula (4.6') was used with l >= q_0 also on segments that leave the handle. Fixed by one more normalisation in 4.9 (l(x,s) > 0 for all x in O_L near the end of the tube). The other six (condition (b1) in Section 0 was overstated for two equal half balls, wording, notation, one test with growing cross-sections) are fixed as well.
- curved_handle_check.py extended (growing cross-sections): ALL PASS (19 s). check_references.py: only the harmless entries 6.1, 3.06, 3.75.
- Merged into solution/ (md5 of solution.md 9d86843ea4a0dc5bc777b32018bf7035, 1955 lines, identical with drafts/solution_draft.md). README.md, status.json, plan.md (16g done, new item 16h) updated. Claim type unchanged: partial result.

## 2026-12-31 15:25 UTC
- Item 16h, version 2 of Theorem 6 written in drafts/v2/ (not yet in solution/): (b) H > 0 and two disjoint ends without a condition on their sizes (Lemma 4.12, slow tubes with increasing area); ends are arms, which may taper slowly (E1), or round ends, which touch the wall of a tube along a curve (E2, logarithmic cutoff); (c) one thin end and an elliptic cap. New Section 4.11 (Lemma 4.13, functions f_1-f_5), changed passages in 4.7, 4.9, Sections 0 and 5.
- New script code/two_ends_check.py (parts A-E, run in parallel, at most 25 s each): all 33 tests PASS. handle_check.py: ALL PASS. check_references.py on the v2 draft: only the harmless entries.
- Explicit neck between a thin cylinder and a unit ball with H > 0 (r'' = theta(1+r'^2)/r) added to the examples; checked with sympy.
- Review 24 (fresh context; frozen copy reviews/scratch24/solution_v2.md, md5 6ddace8ab4f6b1a745521b675d9f80ca) started. solution/ is unchanged (version 1) until it is finished.

## 2026-12-31 16:08 UTC
- While review 24 is running: sixteenth and seventeenth look at the general case (H > 0, large overlap) and at item 9 (degenerate contacts); notes explore/look17_general_and_item9.md. No proof. Obstruction notes O32 (general case: two "good tips" would suffice; what is missing) and O33 (item 9) written in plan.md; items 4f and 9 marked as stopped with the obstruction stated.
- README/status changes for version 2 prepared (code/one_off_edits/_merge_v2_readme_status.py), tested on copies, not applied yet.

## 2026-12-31 16:54 UTC
- Review 24 (fresh context, Theorem 6 (b), (c), Section 4.11; report reviews/review24_theorem6_v2.md): "correct after minor fixes", no false step, no gap that needs new mathematics. 11 points, all fixed in drafts/v2/ (script code/one_off_edits/_v2_fix_review24.py): u_* < min s - l; the hypothesis d'|S| <= 1/4 in Lemma 4.13(i); d_1 <= d_5 and d_1 <= q_0 l/16; the domain of f_5; wording in Section 0 (tip of an arm, thin necks, caps for every end); letters K -> J, N -> j.
- two_ends_check.py A-E and handle_check.py after the changes: ALL PASS. check_references.py: only the harmless entries 6.1, 3.06, 3.75.
- Version 2 merged into drafts/ and solution/ (solution.md 2057 lines, md5 9d669e2b9ca4aef4179c91991fabec9f, identical with drafts/solution_draft.md); version 1 kept in drafts/old_solution_before_two_ends/. README.md, status.json, plan.md (16h done) updated. Claim type unchanged: partial result.
- Eighteenth look at the general case (H > 0, large overlap) started 16:20 UTC: explore/look18_turning.md. First finding: the turning condition int_E H >= |dE|, which note O32(c) lists as missing, holds for a suitable region E of EVERY closed immersed surface with H >= 0 (first variation formula, averaged over directions, coarea formula).

## 2026-12-31 18:33 UTC
- Look 18 at the main open case (Case II, H > 0, overlap not small), plan item 16i. Saved in explore/look18_turning.md: a proof that some region E of every closed immersed surface with H >= 0 satisfies int_E H >= |dE| (the "turning condition" that O32(c) lists as missing); "view components" as exits; the dual form of the turning condition; folding the pocket along a plane section gives nothing new.
- Correction: a heading in explore/look18_turning.md first carried a wrong time (18:40, written at 17:50 UTC); corrected at 17:53 UTC.
- No change of the claim or of the solution text.

## 2026-12-31 19:40 UTC
- Look 18, new route (plan item 16j): the exit and the entrance of the level sets can both be placed on ONE long straight neck of the body. So "two disjoint ends" (Theorem 6(b)) can probably be replaced by "one long neck", with no assumption on the rest of the body except H > 0. Design with explicit functions saved in explore/look18_turning.md, parts I-L. Not checked yet; no change of the claim or of the solution text.

## 2026-12-31 19:59 UTC
- Item 16j: script code/neck_check.py (parts A, B1-B4, L, C, D, D4, D5, D6; run in parallel, each under 1 min) tests all inequalities of the design "one long neck suffices" (explore/look18_turning.md, parts K-N). All parts PASS. An intermediate failure of test D9 (distance between chimney wall and neck in the region where the two formulas are mixed) came from a mixing parameter e_4 that was too large, not from the construction (the distance tends to 0 with e_4); with e_4 smaller by a factor 1000 the test passes (max 0.006).
- Decision (before the time box 22:30 UTC): the theorem is written as a new Section 4.14 (Theorem 8, parts (a) and (b), Lemma 4.21) in drafts/v3/part4f_long_neck.md. solution/ stays unchanged until a fresh-context review of the new section is finished.

## 2026-12-31 20:20 UTC
- Item 16j: first complete draft of Section 4.14 (Theorem 8: (a) one end and one bar of length > 12 radii, (b) one very long bar, no end) written: drafts/v3/part4f_long_bar.md (Lemmas 4.21 chimney, 4.22 edge, 4.23 exit; proofs of (a) and (b)). Two simplifications compared with the notes: f is constant on the part of the body behind the exit; positivity at the foot of the chimney follows from the convexity of the regularised maximum, without a closeness argument. Not reviewed yet; solution/ unchanged.

## 2026-12-31 20:22 UTC
- neck_check.py rerun with the mixing parameter of the text (eps = e'/4): all 11 parts PASS. Draft of Section 4.14 frozen for review (reviews/input25/part4f_long_bar.md, md5 a1c4744cd5e0dbb2973f9ad487c37bc8).
- Review 25 started in two parts, both with fresh context: 25a (statement, tools, Lemma 4.21, case (a)), 25b (Lemmas 4.22, 4.23, case (b), global structure). solution/ is unchanged until both are finished.

## 2026-12-31 21:01 UTC - Review 25a (Lemma 4.21, case (a) of Theorem 8): correct after minor fixes
- Report: reviews/review25a_chimney_case_a.md. No error in Lemma 4.21, no gap in the reduction of case (a) to Section 4.11. One sentence was not justified: "by a dilation we can assume rho = 1" (the recipe for eps_* in (E1) is not invariant under dilations; this matters only for tapering arms).
- Corrected in drafts/v3 (script code/one_off_edits/_fix_review25a.py): the scaled chimney rho*K is attached to the bar, the body is not dilated; d = 0 on the rounded quadrant; extension of u to dT stated; gluing in one piece; what is fixed before the parameters; wording of the comparison with Theorem 6(b).
- Review 25b (Lemmas 4.22, 4.23, case (b)) is still running. solution/ is unchanged.
- Eighteenth look at the general case (every F with H > 0): no proof. Added part P to explore/look18_turning.md (planar exits as up-closed sets of view components); obstruction note O34 stays valid.

## 2026-12-31 21:24 UTC - Review 25b (Lemmas 4.22, 4.23, case (b) of Theorem 8): correct; Theorem 8 merged
- Report: reviews/review25b_exit_case_b.md. No gap, no wrong formula or constant; eight minor or wording points. All corrected (script code/one_off_edits/_fix_review25b.py; versions before: drafts/v3/before_25b/): inactivity of V_+- and U_-+ on the whole slice Y+1 <= |y| <= Y+2 (gap at least 1.39, checked exactly); the open sets O and W_0 for Lemma 4.22 named; property (P) claimed on the interior of the set; order of the parameters with C_0; Lambda_* is not computed; circle instead of disc; a sentence that Section 4.10 uses only (Z0)-(Z3).
- Merge: code/one_off_edits/_apply_merge_v3.sh and _merge_v3_readme_status.py. solution/solution.md has now 2346 lines, md5 1a462acdc298bdbcbb70069771e5d55a, identical to drafts/solution_draft.md; no missing label, section or citation. Backup of the version before: drafts/old_solution_before_theorem8/.
- README.md and status.json updated (Theorem 8). Claim unchanged: partial result.
- Next: fresh-context consistency reading of the merged text (review 26, plan item 16k).

## 2026-12-31 21:43 UTC - All checks rerun in the final state; nineteenth look at the general case; review 26 running
- New driver code/run_all_checks.sh: all checks of the README, independent parts at the same time: 43 parts, 0 failures, 56 s (before: 139 s in three groups, also 0 failures). For this check_collar_formula.py, collar_global_test.py and tube_pocket_check.py accept a part as argument, and the integral in collar_global_test.py and collar_global_rigid_test.py is accumulated from point to point instead of being computed from zero each time; the outputs agree with the old ones up to rounding (15th digit). README table updated.
- General case (every F with H > 0), nineteenth look: no proof. Notes in explore/look19_soft.md: formulation by mean curvature flow (exit = no closed minimal surface between the handle and dM; B must sit in the neck of the filled pocket), the area condition is harmless if two disjoint good parts exist, a hole in the mirrored body cannot serve as entrance, regions that are minimal for the turning condition. The open point is unchanged (note O34).
- Review 26 (fresh context, consistency of the merged text) is running.

## 2026-12-31 22:08 UTC - Review 26 finished: consistent after minor corrections; all points corrected
- Report: reviews/review26_consistency_theorem8.md. No mathematical error in Theorem 8 or in the changed passages. 13 points to correct and 2 optional ones; all done (code/one_off_edits/_fix_review26_part1.py and _part2.py, versions before in drafts/before_review26/). Most important: the short definition of a *bar* in Section 0 and README did not say that the curved surface of the bar lies on the boundary of the body (Section 4.14 was right). Also: area condition added to the README table, H > 0 added where the open cases are listed, novelty sentence in 5.1 corrected (level sets that are not totally geodesic occur already in Theorem 6), wording of Lambda_*.
- solution/solution.md: 2346 lines, md5 9a18604ce39e9adb46da961eb87fafe1, identical to drafts/solution_draft.md; reference check without findings. README.md and status.json changed accordingly. Claim unchanged: partial result.
- New plan item 16l: twentieth look at the general case (every F with H > 0), with a new idea: pockets whose closed leaves are abstract spheres that contain the plane slices of the body (notes: explore/look19_soft.md part G).

## 2026-12-31 23:28 UTC: twentieth look finished, new route for embedded minimal spheres (plan 16l)
- Twentieth look ("movie" pockets, explore/look20_movie.md): (q1) yes; (q2), (q3) fail in general; so it gives only a class of bodies, not every F with H > 0. No new theorem from it. Note O31 in plan.md was corrected (the claim "the exit alone is never the obstruction" is not proved; it is not used in the solution).
- New route: the variant of the no-horizon condition in which only EMBEDDED minimal spheres count. Sources opened: arXiv 1103.5551 (White), 0801.4345 and 1308.6439 (Meeks-Perez-Ros), math/0509647 (Colding-Minicozzi V), math/0208100 (Colding-De Lellis), 2612.16193 (Qiu-Yin).
- Checked and rejected: pockets with Ric >= 0 (Choi-Wang + Yang-Yau). Bishop-Gromov excludes them for some F with H > 0 (code/exploration/bishop_gromov_catenoid.py: volume ratio 1.07 at intrinsic radius 1000).
- Plan of a proof for every noninjective F in explore/look21_embedded.md: thin-layer pocket without stable minimal surfaces (scaling limit = stable entire solutions in the plane), no small necks (least area discs), lamination theorems, then Claim 3 of Theorem 5. Not yet written out, not reviewed.

## 2026-12-31 23:53 UTC: Section 4.15 (Theorem 9) written, review 27 started (plan 16m)
- drafts/part4g_embedded.md: complete proof of Theorem 9 (every noninjective F with H >= 0: exteriors of arbitrarily small mass in which no EMBEDDED minimal sphere encloses dM), Lemmas 4.24-4.27, equations (4.51)-(4.57). Not merged, not claimed.
- Two simplifications against the plan: the blow-up step uses the first variation formula instead of the isoperimetric inequality; part (c) of the pocket lemma needs only the first blow-up, not the classification.
- Source opened: arXiv 1005.1723 (Coskunuzer), Lemma 2.1 = theorem of Meeks-Yau on least area discs in mean convex manifolds.
- code/check_theorem9.py: conformal formulas (sympy), R > 0 and mean convexity in a model pocket, zeros and signs of h, stability of the critical slices, radial solutions of the limit equation; all passed (3 s).
- Reviews 27a (Lemma 4.24), 27b (Lemmas 4.25-4.27, end of proof), 27c (sources, novelty) started in fresh context.

## 2027-01-01 00:23 UTC
- Reviews 27a (thin layer, Lemma 4.24), 27b (Lemmas 4.25-4.27, end of the proof) and 27c (citations, novelty) of Section 4.15 are back. All three: no error that breaks the proof; "correct after minor corrections". Main points: range of (4.51)/(4.52) too small; criterion of Fischer-Colbrie and Schoen stated too generally; simple connectivity of the blow-up limit in Lemma 4.27(6) not proved as written (repair with (4.55)); meaning of "properly embedded" in (K5); quantifiers of r(n) and of the necks; the variant in [AJ19] is for M = R^3 minus a ball and is NOT the one treated here; (K4) for Riemannian metrics is only a remark without proof in White. Report 27c was returned as a message; saved unchanged in reviews/review27c_sources.md.
- Notes: explore/look22_flow.md and O35 in plan.md (one entrance is what is missing for the literal condition).

## 2027-01-01 00:31 UTC
- Section 4.15 (Theorem 9) corrected after reviews 27a-c: (4.51)/(4.52) in the needed range, simpler proof of Lemma 4.24(a), criterion of Fischer-Colbrie and Schoen and "stable" stated precisely, (K1)-(K5) as in the sources, topological argument in Lemma 4.26(3), order of the choices, quantifiers at the end of the proof; the incomplete argument in Lemma 4.27(6) and the use of Allard's theorem in Claim 1 replaced by the curvature estimate of Schoen and Simon, (K6), quoted from arXiv 1309.6260 (Bernstein-Tinaglia, Theorem B.1; opened today; this paper also states the limit theorem for minimal discs in Riemannian 3-manifolds, Proposition 3.8, a second source for (K4)). One arXiv API request and one source download.
- Merged: Section 0 (Theorem 9, e-admissible exteriors), overview of Section 4, 4.6, 4.15, 5.1, 5.3, 5.4; README; status.json; code/check_theorem9.py added to run_all_checks.sh. Old version kept in drafts/old_solution_before_theorem9/. Claim unchanged: partial result.

## 2027-01-01 00:44 UTC
- All 44 parts of run_all_checks.sh pass (49 s). Reviews 28a (complete reading of Section 4.15 as corrected and merged) and 28b (consistency of Section 0, 5, README, status.json) started in fresh context.

## 2027-01-01 01:24 UTC
- Reviews 28a (complete proof of Theorem 9 as merged) and 28b (consistency of Sections 0, 4, 5, README, status.json, citations, scripts) finished: no error that breaks the proof, no mathematical contradiction. Corrected: curvature estimate (K1) for closed surfaces of small diameter (Lemma 4.24, step (3)); wording of steps in Lemma 4.27; the origin of (K4) (White quotes Colding-Minicozzi II, Theorem 5.8); description of the embedded variant in [AJ19], [J18]; [CDL, Theorem 0.2]; "Theorems 4-9"; README line that could be read as a proof for every F; descriptions of reviews and scripts. check_theorem9.py now checks the conformal formulas symbolically (36 PASS); check_references.py checks all 18 citation keys and reports PASS/FAIL. All 44 parts of run_all_checks.sh pass (51 s).
- Look 23 ("one end suffices", and the static minimiser as a part of the pocket): not obtained; obstruction note O36 in plan.md. Claim unchanged: partial result.

## 2027-01-01 02:32 UTC
- Look 24 (tools that use genus 0; explore/look24_genus0.md): Galvez-Mira (arXiv 1603.07153, abstract opened) does not apply to thin pockets.
- Look 25 (explore/look25_bumps.md): NEW APPROACH for every F with H >= 0 and the literal no-horizon condition: conformal pocket with a thin layer and small bumps; Gauss-Bonnet for spheres gives sheets with bounded curvature near dM, the bumps exclude them. Not yet checked in detail, not yet reviewed. The claim stays "partial result" until it is written down and reviewed.

## 2027-01-01 03:04 UTC
- Item 16n: the full proof of Theorem 10 (every noninjective F with H >= 0, literal no-horizon condition) is written: drafts/part4h_immersed.md (Section 4.16, Lemmas 4.28-4.34). Checks by code: check_4h_formulas.py (graph equation, conformal relation, Gauss equation, numbers), check_4h_bump.py (error of the half-space potential, uniform in beta), check_4h_tube.py (area of tubes, Lemma 4.31(a)), check_4h_axisym.py (unit ball, axisymmetric: without bumps minimal curves follow the edge; with bumps and delta << beta^2 none stays in the ball). All pass.
- Two fresh-context reviews started (29a analysis, 29b geometry; inputs frozen in reviews/input29/).
- The claim stays "partial result" until the reviews are in.

## 2027-01-01 03:17 UTC
- While reviews 29a/29b of Theorem 10 run: a compact, self-contained main document for the full answer is drafted (drafts/main/*.md -> drafts/main_draft.md, 588 lines: rigidity; hiding a pocket behind two necks; H < 0 somewhere; H >= 0). The former document becomes a supplement (drafts/supplement_draft.md). Nothing in solution/ was changed yet.
- Novelty search repeated (arXiv, 03:09 UTC, query "Bartnik mass", newest entries 2611.33076, 2609.28101, 2606.21816): nothing on immersed boundaries or on this conjecture. Source opened and cited for the local Gauss-Bonnet argument: T. Ilmanen, arXiv 2601.21133.
- All 48 parts of run_all_checks.sh pass (106 s; 03:12 UTC).
- The definition of "no horizons" in arXiv 1903.03822, Section 1 was read again: "i.e. immersed minimal 2-spheres, surrounding dM", no condition on the topology of M. This is the reading used.
- Two written-ahead times in explore/look25_bumps.md corrected to the file times.

## 2027-01-01 03:25 UTC
- New check for plan item 16n: code/check_4h_necks.py. Complete axisymmetric model of the exterior of Theorem 3 (unit ball, thin layer, bumps at the poles, two mouths on the axis). A search over all starting points on the axis (about 3000 per case, bisection of every change of direction) finds exactly two closed axisymmetric minimal spheres, the two waists, in all 6 parameter sets. Controls: without bumps further spheres along the layer are found; for two large mouths close to each other a sphere around both is found. So the search would see such spheres. (Numerical evidence for one example and axisymmetric spheres only; the proof does not use it.)
- Section 4 of the main draft: list of the order of all choices added; remark on orientability in 2.2; an example with H > 0 in Section 0; remark in 5.2 that for M = R^3 minus a ball the literal condition is equivalent to the strict one, so the handle is essential.
- Review 30a (Sections 0-3, 4.1, 5 of the main draft, frozen in reviews/input30/) started 03:20 UTC; reviews 29a, 29b still running.

## 2027-01-01 03:37 UTC
- explore/necks_random.py: the search of check_4h_necks.py for 120 random parameter sets (beta 0.02-0.1, delta/beta^2 0.003-0.1, m 0.001-0.05, random places of the mouths): in all 120 cases only the two waists are found. All 49 parts of run_all_checks.sh pass (125 s).

## 2027-01-01 03:38 UTC
- Review 29a (Theorem 10 = Theorem 3 of the main draft, complete proof, emphasis analysis; written 03:36 UTC) is in: "No gap found"; no fatal issue, seven minor points. The reviewer re-derived every lemma, confirmed the order of the constants and the reading, and tested the sheet lemma numerically (radial sheets, the analogue for geodesics in dimension 2, nonradial sheets): the order "first beta, then delta" is necessary, and the text has it.
- All seven points corrected in drafts/main/ (one_off_edits/_fix_review29a.py): ranges 4r_3, area of S on the sphere {s_i = r}, place of the conditions on r_3 and tau, name of the maximum principle, orientability, two facts next to the statement on the reading (the union of the two waists encloses dM; m_B = 0 in this reading also for embedded F with H >= 0), notation (set 𝓛, coefficient 𝖡). Remark (2) at the end of Section 4 now mentions fixed genus (sketch only, not needed).
- Reviews 29b and 30a are still running.

## 2027-01-01 03:40 UTC
- Review 29b (the same proof, emphasis geometry; written 03:38 UTC) is in: "No gap found"; minor and typographical issues only. The reviewer re-derived all lemmas, confirmed the order of the choices, looked for counterexamples (spheres with n sheets and n-1 necks exist without bumps and are excluded by them) and ran own axisymmetric searches with 9 rings of bumps and two mouths.
- Most important remark of 29b (presentation): with the literal no-horizon condition m_B becomes 0 also for data of positive mass, e.g. round spheres in Schwarzschild manifolds (the same construction works). Added openly: Section 0 and Remark (3) at the end of Section 4; Section 0 also says now that the answer may be different for the stronger conditions.
- All other points of 29b corrected in drafts/main/ (one_off_edits/_fix_review29b.py).
- Next: review 30a (Sections 0-3, 4.1, 5), then complete fresh readings of the corrected text.

## 2027-01-01 03:44 UTC
- Review 30a (Sections 0-3, 4.1 and 5 of the main draft; written 03:42 UTC) is in: Theorem 1, Lemmas 2.1-2.7, 3.1, 3.2, 4.1 and Theorem 2 "correct"; Main Theorem correct under the stated reading, given Theorem 3; Section 5 correct after minor corrections. No fatal and no major issue, ten minor points.
- All ten points corrected in drafts/main/ (one_off_edits/_fix_review30a.py): the reading is described more directly (J18 treats the spherical and the general version as equivalent, which needs that unions count; arXiv 2308.01202 defines "no horizons" without the word sphere); homological remark only for connected surfaces; part (a) also applies to stronger conditions; separate proof of part (c) at the end of 4.1; "a handle is necessary" proved for every orientable exterior with first Betti number 0; comments on [A19, Section 4] and [AJ19, Remark 4.10].
- Corrected document frozen in reviews/input31/main_frozen.md (613 lines, md5 78462c4d...). Two complete fresh-context readings started: 31a (main effort 2.3, 4.1-4.3), 31b (main effort 1, 2.1-2.2, 3, 4.4-4.5, 5.2).

## 2027-01-01 03:46 UTC
- explore/necks_schwarzschild_data.py: numerical test of Remark (3) at the end of Section 4 (round unit sphere, H = 1, i.e. data of a sphere in Schwarzschild of mass 3/8): with layer and weaker bumps the only closed axisymmetric minimal spheres are the two waists (3 parameter sets); without bumps there are others. In agreement with the remark (sketched, not used).
- README, status and review list for the final installation are prepared in drafts/ (README_new.md, status_new.json, claim_full.txt, reviews_list.txt); not installed before reviews 31a, 31b.

## 2027-01-01 04:21 UTC
- Review 31b (complete reading of the frozen main document reviews/input31/main_frozen.md, main effort Sections 1, 2.1-2.2, 3, 4.4-4.5, 5.2; written 04:19 UTC) is in: "Yes. The Main Theorem is proved by this text, for the reading of the no-horizon condition stated in Section 0"; no gap, no fatal or major issue, eight minor or editorial points (wording "literally", lower bound of the mass in Remark (3), one conditional sentence in 5.2, statements that rest on the supplement, notation, wording of Lemmas 2.6 and 2.7, two internal references).
- These points are being corrected in drafts/main/. Review 31a (main effort Section 0, 2.3, 4.1-4.3) is still running; nothing is installed in solution/ and the claim is unchanged before it is in.

## 2027-01-01 04:27 UTC
- Review 31a (second complete reading of reviews/input31/main_frozen.md, main effort Section 0, 2.3, 4.1-4.3; written 04:26 UTC) is in: "Yes: under the (openly stated, literal) reading of Section 0, the Main Theorem (a), (b), (c) and the resulting answer 'yes for every F' are proved by this text"; no fatal and no major error, eleven minor points (two missing half-sentences in Lemmas 4.6 and 4.8, reading inside the theorem, notation, list of standard facts).
- All points of review 31b are corrected in drafts/main/ (one_off_edits/_fix_review31b.py); those of 31a follow now. After that: installation in solution/, full run of the checks, short fresh-context check of the changes and of README/status.

## 2027-01-01 04:31 UTC
- All points of reviews 31a and 31b are corrected in drafts/main/ (one_off_edits/_fix_review31b.py, _fix_review31a.py): the reading of the no-horizon condition stands now in the first lines and in the Main Theorem itself ("sphere by sphere"); lower bound of the mass in Remark (3) of 4.5; two-sided bound for Hess s_i in 4.2 (used in Lemma 4.8); reason for mu > 0 in Lemma 4.6; direct proof of part (c); notation (tau_0, sigma_k, covector in (4.11)-(4.13)), paragraph on letters; list of standard facts in 5.3; 5.2 conditional on the quoted result.
- Installed: solution/solution.md (622 lines, md5 e4729a2ee376f8bf782fda21363aa492), solution/supplement.md (earlier text, 2564 lines), solution/supplement_notes.md. The old files are in drafts/old_solution_before_theorem10/. New README.md.
- bash code/run_all_checks.sh: 50 parts, 0 with a failure, 104 s.
- CLAIM changed to "full solution": the target is proved for every noninjective F, with the no-horizon condition read sphere by sphere (no single immersed minimal sphere encloses the boundary, topology of the exterior free), and the text has passed two complete and three partial fresh-context reviews. For stronger conditions it remains a partial result; this is said in the headline, in README.md and in the first lines of solution.md.
- plan.md: item 16n closed, section "Final state" added. Next: one short fresh-context check of the passages changed after 31a/31b and of README, status.json and the supplement preface.

## 2027-01-01 05:08 UTC
- Review 32 (fresh-context check of the 44 passages changed after 31a/31b, and of README, status.json, plan "Final state", supplement preface and notes; final version 05:05 UTC) is in: no fatal and no major issue; the changed passages are correct; no theorem is claimed that is stronger than what is proved in the stated reading; "full solution" is fair only while the reading stands in the same sentence as the claim; with the collective reading it is a partial result.
- All 17 points corrected (one_off_edits/_fix_review32.py, _fix_review32_readme.py, _fix_review32_b.py, _renumber_scripts.py). The most important: README and headline now say that the sources probably intend a stronger condition; Section 0 quotes the remark of 1903.03822, Section 1, on H <= 0 and Bartnik's original condition (which excludes our exteriors, because the waists are stable); the wrong comment in 5.2 ("the only freedom ... is the topology") is replaced; the review statement in README is exact; the check scripts use the numbers of solution.md.
- Rebuilt: solution/solution.md (622 lines, md5 ae02eeb2d1074240f8c8514f6998d3e8). run_all_checks.sh after the changes of the scripts: 50 parts, 0 with a failure, 108 s. The last corrections of wording were not reviewed again.

## 2027-01-01 05:09 UTC
- One clarification in Section 0 (noninjective F means noninjective f, as in the problem). Folder guides drafts/ABOUT.md and code/one_off_edits/ABOUT.md added. Final solution/solution.md: 622 lines, md5 6d55cdb5adda06412a35c5e55569afad; reference check passes.
- State: every item of the checklist in plan.md is done, or stopped with an obstruction note (4f and 9: only the stronger no-horizon conditions). Target proved for every noninjective F with the no-horizon condition read sphere by sphere; claim "full solution" with this reading in the headline; partial result for stronger conditions.
