# Reviews of the self-contained proof (AI reviewers with fresh context)

Each reviewer started without any knowledge of the run. Each was given only the written document, the opened sources and the check
scripts, was told not to read the earlier package, the log, the plan or other reviews, and was asked to *find the gap*. (Exception:
reviewers I and J, who checked only the changes after rounds 5 and 6, were given the reports that led to these changes.) Each wrote
its own test scripts. The briefs are in `briefs.md`. No human has reviewed this work.

| Round | Reviewer | Text reviewed | Task | Report | Verdict |
|---|---|---|---|---|---|
| 1 | A | `solution_as_reviewed_round1.md` | projected solver: Sections 2.4, 4, 6.4, Appendices A and B, against the text of gr-qc/0301073v2 | `round1_A_solver.md` | PASS AFTER MINOR FIXES; five minor findings, four typographical ones |
| 1 | B | same | waves, formula (1), Lemma 6.1, final solve: Sections 5 and 6 | `round1_B_waves.md` | PASS; six typographical findings |
| 1 | C | same | the full document (milestone M2) | `round1_C_full.md` | PASS AFTER MINOR FIXES; five minor findings, eight typographical ones (report amended by the reviewer at 03:16) |
| 2 | E | `solution_as_reviewed_round2.md` | the full document after the fixes (milestone M2) | `round2_E_full.md` | PASS AFTER MINOR FIXES for Theorem A, the Corollary and Corollary 10.1; no gap found; five minor findings, three typographical ones |
| 2 | D | `solution_as_reviewed_round2D.md` | projected solver again, with Appendix A as rewritten after round 1: Sections 2.3, 2.4, 3, 4, 6.4, Appendices A and B | `round2_D_solver.md` | PASS for Appendix A, for Lemma 2.2 with Appendix B, (4.1) and Lemma 4.3, and for Section 6.4; PASS AFTER MINOR FIXES for the first proof of Proposition 4.2; three minor findings, two typographical ones |
| 3 | F | `solution_as_reviewed_round3.md`, with the lists of all changes `changes_after_round2_E.md` and `changes_after_round2_D.md` | every passage changed after round 2, then one full read | `round3_F_changes.md` | PASS for Theorem A (all items), the Corollary and Corollary 10.1; "Is Theorem A proved unconditionally? Yes." PASS AFTER MINOR FIXES for the document; five minor findings, thirteen typographical ones |
| 4 | G | `solution_as_reviewed_round4.md`, with the list `changes_after_round3.md` | do the pieces fit together: hypotheses of every statement at every place of use, order of the choices, all changes after round 3, compatibility with known theorems, cold read | `round4_G_joints.md` | PASS for Theorem A (all items) and the Corollary; PASS AFTER MINOR FIXES for Corollary 10.1 (wording); "Is Theorem A proved unconditionally? Yes."; seven minor findings, six typographical ones |
| 5 | H | `solution_as_reviewed_round5.md`, with the list `changes_after_round4.md` | the new numerical test (`solution/verify/evidence_kerr_solver/`): is it right, what can it detect; and the 18 edits made after round 4 | `round5_H_evidence.md` | Numerical test: the numbers are right and support what Section 11 claims, inside the axisymmetric class; no fatal or major finding. Edits: true and consistent with the text, except that two of them omit a condition (F3) and two need a small correction (F4, F8). Seven minor and two typographical findings, none affects the proof |
| 6 | I | `solution_as_reviewed_round6.md`, with the list `changes_after_round5.md` | exactly the changes made after round 5: six passages of the text, the README and the scripts of the numerical test, a few sentences of the main README | `round6_I_changes.md` | no fatal or major finding, nothing touches the proof; the repairs of F1–F9 are made, that of F7 only in part (I4); five minor points (sentences on the numerical test that claimed too much or were incomplete), four typographical ones and one of wording; all fixed |
| 7 | J | `solution_as_reviewed_round7.md`, with the lists `changes_after_round6.md` and `changes_after_round6_test_readme.diff` | exactly the sentences changed after round 6, compared with the outputs and the reports; no computation | `round7_J_last_edits.md` | no fatal or major finding, nothing touches the proof; every number in the changed passages agrees with the outputs; the Corollary justifies the sentence on the first question; eight small findings (three minor, three typographical, two of wording), all fixed |
| 8 | K | `solution_as_reviewed_round8.md`, with the list `changes_after_round7.md` | the horizon argument as a separate step: the data near S, outermost, area-minimizing, no continuous symmetry, the Corollary and the exterior conditions, the strictly future cut (Sections 1, 2.1, 2.2, 2.4, 7 to 10); and the two passages changed after round 7 | `round8_K_horizon.md` | no gap found. PASS for item 1 near S, item 3, the Corollary and Corollary 10.1; PASS AFTER MINOR FIXES for item 4 and the paragraph on exterior conditions (one point: closeness in every C^k, not only in C^2). Four minor and four typographical findings, all fixed |
| 9 | L | `solution_as_reviewed_round9.md`, with the list `changes_after_round8.md` | the waves and the final solve as a separate step, for the second time: Sections 5 and 6 (formula (1), R1–R6, Lemma 6.1, the expansion of the charges, Brouwer and degree), with Sections 2.1, 2.3 and 3; and the ten passages changed after round 8 | `round9_L_waves.md` | no error found. PASS for Proposition 5.1 (formula (1)), Section 5.7, Lemma 6.1, Sections 6.2 and 6.3, and Section 6.4, each given the solver; PASS AFTER MINOR FIXES for the ten passages changed after round 8 (two of my edits claimed a little too much). Two minor and three typographical findings, all fixed |
| 10 | M | `solution_as_reviewed_round10.md`, with the list `changes_after_round9.md` and the source Chruściel–Delay (page texts and TeX file) | the gluing step as a separate step on the final text: the quotation, the table H1–H17, the kernel, both proofs of Proposition 4.2 (Section 4, Appendices A and B), Lemma 4.3 and Section 6.4; and the ten passages changed after round 9 | `round10_M_gluing.md` | no gap found; "Is Proposition 4.2 proved unconditionally? Yes, by Appendix A." PASS for the quotation, for Lemma 4.1 with Lemma 2.2 and Appendix B, for the second proof (Appendix A), for Lemma 4.3, for Section 6.4 and for the ten passages changed after round 9; PASS AFTER MINOR FIXES for the table (row H14) and for the first proof (one step in the printed proof of the source theorem needs a small correction for base data other than Kerr; now corrected in Section 4.4). Three minor and seven typographical findings, none affects Theorem A, all fixed |

`scratch_a/` to `scratch_m/` contain the reviewers' own scripts, unchanged. (`scratch_h/` has about 160 MB, because it contains exported data, `*.npz`.)

## What was done with the findings of round 1

- B, T1–T6: all fixed (undefined or doubly used symbols, description of checks 5 and 7, docstrings).
- C, F1: "outermost" is now defined in Section 1, and Section 7.2 covers every domain that reaches into M_+, also those that cross S.
- C, F2: "enclosure" is now defined in Section 1, and Section 7.3 covers unbounded sets of finite perimeter and finite added volume.
- C, F3: complete list of the textbook facts in Section 11 ("What the proof rests on") and A.6.
- C, F4: coordinates, choice of eta and the class of data are stated in Section 9.
- C, F13: every script now tests its statements and prints True/False; `run.sh` fails on any False, crash, or script without a test. A copy with two planted errors failed as it should.
- C, F5–F12: all fixed.
- A, F1: the first proof of Proposition 4.2 used the Hölder part of the source with equal exponents t = s and the weight ψ = e^(-s/x). For this ψ the interior estimate needs t < s. First repair (in the text given to reviewer D): t = 1/2, s = 1, with the remark that the source does not cover t = s. The author then saw that this remark was unfair to the source, which changes ψ by a power of x for this purpose (p. 26). Final repair: Section 4.1 says so, and the first proof takes smoothness from Section A.5 and does not use the Hölder statements. Appendix A was never affected.
- A, F2: new row H17 with the weight conditions of the abstract theorems.
- A, F3, F4, F5, F8: already corrected in the text after the reports of B and C (constant in (4.2), solution in the uniqueness ball, covering radii, list of textbook facts). For the second point I cited CD Proposition G.1; reviewer E found that this does not give the bound that is needed, see E, 5 below.
- A, F6, F7, F9: one sentence each in Appendix A, in A.5 and 6.4, and in Appendix B.
- C (section 4 of the report) names two external inputs that could be removed. Both are gone: (2.12) is now proved by computer algebra (check 11), and the Schauder theory for Douglis–Nirenberg systems is replaced by an elementary argument (A.5).

## What was done with the findings of round 2

- E, 1 (list of inputs incomplete): the list "What the proof rests on" in Section 11 is now ordered by section and contains every item that E names; A.6 is extended. "Kerr is vacuum" is now supported by check 11 (exact) in Section 2.2 and in row H3; the 4-metric is written out in Section 2.2, and check 11 also proves that its two forms agree.
- E, 2 (inequality never stated): stated as (1.1) with the branch condition before the Corollary, as in the problem text; the bifurcation sphere is included explicitly, with a pointer to Corollary 10.1 for the other reading.
- E, 3 ("same signed angular momentum"): explained in item 2 of Theorem A.
- E, 4 (Corollary 10.1 used terms defined for S only): the sides, "outermost" and "enclosure" are now defined for S_eta; the function that replaces r in Sections 7.2 and 7.3 is written down.
- E, 5 (first proof of Proposition 4.2; the source bounds (δK, δg), not (Y, N)): correct. The solution and its bound are now obtained by a contraction in the space of (Y, N), from CD Theorem 3.6 and Lemma A.4. The second proof (Appendix A) was never affected.
- E, 6-8 (typographical): ring values refer to Section 5.7, more double meanings of letters are listed in Section 2.5, the operator in Section 10 is written as acting on f, and Section 12 says what issue #8757 is.
- D, 1 (wrong sentence about the Hölder part of the source): the same error that the author had found in the meantime; the paragraph had been rewritten before the report came in (see A, F1). D's exponents agree with the new text.
- D, 2 (smoothness for every k with one δ does not follow from the printed Proposition 5.10): the first proof takes smoothness from Section A.5 since the same rewrite. D offers a second repair from the source alone (CD Proposition 3.17 (2) with the Hölder weight ψφ^(3/2)); it is not needed.
- D, 3: the same as E, 5.
- D, 4: concerned a displayed formula that is no longer in the text.
- D, 5 and part 5 of the report: the missing standard facts are added to A.6.
- D, 6: pages 50 and 55 of the source added as further places where continuity is used without proof. The text now says that the first proof is not independent of Appendix A.

## What was done with the findings of round 3

None of them says that a step of the proof is wrong. All are fixed (`tools/apply_fixes_F.py`).

- F1 (two standard facts missing in the list of Section 11): added. Appendix B now also says that Theorem A does not need the reduction to acausal hypersurfaces, because the graph of Section 8 is a level set of a time function, as the reviewer suggested.
- F2 (leftover sentence: Section A.5 "proves" (O3)): corrected. (O3) is not proved, it is not needed.
- F3 (sentence on the model run too strong): replaced by the error ranges at the printed points; near the cut-off the error is not resolved.
- F4 (status line out of date): updated.
- F5 (η(ε) → 0 needed for the data of item 4): now stated in Section 8.
- F6–F18: fixed. For F13 the equation (A.15) is now (A.13a), so that (A.14) keeps its number. F16 had been fixed in the meantime.
- Section 5 of the report (places where the reader stops): the meaning of r on S_eta, a formula for the leaves in Section 10, and the theorem number in Hirsch–Huang are added.

The reviewer could not compare (1.1) with the wording of the problem, because its brief did not allow it to read the problem file. The author compared them: they agree.

Independent computations of reviewer F (scripts in `scratch_f/t/`): Section 10 at finite η in coordinates that are regular on the bifurcation sphere (50 digits), Lemma 6.1 (charge (−1, 0) per unit of ε), and formula (1) for the raw wave in three cases (r = 1.9 with both signs, r = 20.2). All agree with the text.

## Changes after round 3

`changes_after_round3.md` lists every change made after the text that reviewer F read. Besides the fixes above these are: the definition of the weighted Hölder spaces that occur in the quotations (Section 4.1), one sentence on sets described by r (Section 1), the paragraph "Order of the choices" (Section 6.2), and the paragraph on related work (Section 12). Reviewer G checked all of them (round 4).

## What was done with the findings of round 4

Reviewer G checked 43 uses of a statement away from its proof and found no place where the pieces do not fit. No finding changes a statement or a step of the proof. All are fixed (`tools/apply_fixes_G.py`, `apply_fixes_G2.py`).

- F1 (P is the momentum in some places of Section 4): said in Section 2.5.
- F2 (order of the choices: χ and Section 10 missing): added in Section 6.2.
- F3 (Section 10: the change also reaches S and M_-): corrected in Sections 1 and 10.
- F4 (scope of the Corollary): new remark in Section 9 and new item in Section 13. The Corollary excludes every J that is determined by the data at S (and has the Kerr–Newman value on Kerr–Newman horizons; this condition was missing in the new sentence, see H, F3), not a J that also depends on the exterior. For the angular momentum of the designated end, which is 3/5 as well, the same data violate the inequality.
- F5 (two parameters called η): said in Corollary 10.1 and in Section 2.5.
- F6 (region of integration in (2.11)): added.
- F7 (first proof of Proposition 4.2: why (4.2) may be applied to y_j'): one sentence added.
- F8–F12 (notation): fixed.
- F13 (remarks on the process are not part of a journal text): they stay, because this package is for a human check; the first paragraph now says that they are not part of the proof.

Reviewer G was allowed to read the problem statement: (1.1) and the branch condition are those of the problem, and the data satisfy all its hypotheses.

Independent computations of reviewer G (scripts in `scratch_g/`): the charges of the interpolation plus two raw waves, computed directly and compared with formula (2) at three points ξ; Ric = 0 and (2.12) in exact arithmetic at random rational points; the signs of the Killing data; exact slack in Section 5.7; E − Ω_H J > 0 for the inner wave, as the area theorem requires.

## Changes after round 4

`changes_after_round4.md` lists them: the fixes above, one sentence in the idea of the proof (with which sign a wave enters the charges), and a paragraph in Section 11 on a new numerical test (`solution/verify/evidence_kerr_solver/`). The test was made because the reports of A, B, C and E, and later G, list the nonlinear projected solve on the real Kerr shell as not checked numerically.

## What was done with the findings of round 5

None of them concerns a step of the proof. All are fixed (`tools/apply_fixes_H.py`, `tools/apply_section11_H.py`, patches 10 to 14 in `tools/kerr_solver_dev/`).

- F1 (the charges do not test the solver; without any correction the first one is already −0.9999911): said in Section 11 and in the README of the test.
- F2 (cases J and A have an extra symmetry, only two of the four components of y occur; "contracts only if both codes belong to the same operator" is false): said in both places, and the sentence is replaced. The self-test has two new parts: P_0^* is the adjoint of the linearized constraint map on general backgrounds, and the matrix of L_0 is the integral of |T_0 y|² for all four components. The pointwise test of (4.1) is now also printed for case V before the mass is adjusted, where all four components occur.
- F3 ("excludes every J that is determined by the data at S" is false without the condition on Kerr–Newman horizons, J = 0 is a counterexample): the condition is added in Sections 9 and 13 and in the main README. The Corollary itself always had it.
- F4 ("minus its angular momentum" holds with the sign convention of Section 2.3): said in the idea of the proof and in the main README.
- F5 (the routines for the geometry are the same in both codes): said in Section 11, in the README of the test and in the script; the word "independent" is removed there.
- F6 (error on the coarse mesh understated): the numbers are given, and two more meshes show the convergence.
- F7 (list of what is not tested incomplete): completed.
- F8, F9 (typographical): corrected.
- Suggestion (show the size of Ψ before the mass is adjusted): done.

The reviewer planted 23 errors. Five were not detected by any output: four errors in P_0^*, and the measure of g_* instead of g' in the charges (an O(ε) change, harmless). The four errors led to the new parts of the self-test. I planted all four again, and two further ones: the new parts show all six (`tools/kerr_solver_dev/round5/plant_adj2.txt`).

I installed the new version of the test (07:40) when the report was there, but before the reviewer had finished. The reviewer had a copy of the old version, so nothing was lost, and added Section 8 on the new version: its numbers agree with the outputs, three commands reproduce the stored outputs exactly, and the new self-test catches all nine errors in P_0^* that the reviewer had planted.

Independent computations of reviewer H (scripts in `scratch_h/`): the constraints of the exported data of case V with other formulas and another way of differentiation; the masses of both Kerr ends read off from the data; a curvature invariant that shows that the corrected data are not a Kerr slice in the perturbed region; the charges of cases J and A; (4.1) at points that are not quadrature points; six random axisymmetric perturbations (the mass goes up each time); refinement of the mesh; another function x(r).

## Changes after round 5

`changes_after_round5.md` lists them: the fixes above and one addition to the paragraph *Scope* in Section 9 (the Corollary answers the stricter version of the problem, in which J is computed only from the fields induced on S; "modulus" of the angular momentum of the end). They change no statement and no step of the proof. Reviewer I checked them (round 6).

## What was done with the findings of round 6

None of them concerns the proof. All are fixed (`tools/apply_fixes_I.py`, `tools/apply_readme_bif.py`, patch 15 in `tools/kerr_solver_dev/`).

- I1 ("two other programs confirm this" claimed too much): the text now says which values they confirm, what they find for 1.95 < r < 5 and 10 < r < 21.8, and that the value on the finer mesh was confirmed by one program only (completed after round 7, see J1).
- I2 ("an error in the lower-order terms of P_0^* does not spoil the final data" is false if the iteration does not converge): the condition is added. The reviewer showed it with a planted error.
- I3 (the sentence on the x(r) of the text sounded better than the output, where the relative error of (4.1) was still 1.1e-1): I made one more run, on a finer mesh. The largest error for 1.95 < r < 21.4 goes down to 1.4e-3. The text and the README of the test now give this number.
- I4 (the list "Not tested" named only sources near the inner edge): now "sources outside 5 < r < 10", with both tubes.
- I5, I6, I7: corrected (x(r) of the text between 1/4 and 1/2 in the interior; which runs reviewer H repeated; the value of ε).
- I8 ("resolved for x ≥ 0.06"): I compared the printed values on the three meshes. At x = 0.06 some of them still depend on the mesh, by up to a factor of 10, so the sentence was wrong for the finer meshes too. For x ≥ 0.08 they agree up to 10 %. The README now says this.
- I9 (columns of the table differ in more than h; the outputs do not show the option XBEND): the header is complete, and the first line of the output shows the option. The two older runs were repeated with this change: the same digits.
- I10 ("this is the stricter version of the problem" was not exact; the second question is only half answered): Section 9 and the main README now say that the answer to the *first* question is negative in the stricter version.

Independent computations of reviewer I (scripts in `scratch_i/`): each of the 14 terms of P_0^* changed by 1 per cent or more (the new part (iii) of the self-test reacts every time); the data of case V before the mass is adjusted, checked with `check_export.py`; case V with a planted error, where the iteration does not converge; in the case that was run with both scripts (J, mesh 0.06, 0.7) the old and the new one give the same output.

## Changes after round 6

`changes_after_round6.md` lists the changes of the text: the fixes above. They change no statement and no step of the proof. Reviewer J checked them (round 7).

## What was done with the findings of round 7

None of them concerns the proof. All are fixed (`tools/apply_fixes_J.py`, `tools/apply_xtext_J.py`), mostly with the wording that the reviewer proposed. The reviewer also answered the question whether the Corollary justifies the sentence "the answer to the first question is negative in its stricter version": yes.

- J1 (Section 11: near the ends of the shell the value 1.5e-9 is not confirmed by the other programs): said, with the size of the rounding errors of each program.
- J2 (the run with an x(r) *close to* the one of Section 3 can be mistaken for a test of the x(r) of Section 3): now said in the text, and I made four more runs with a C^∞ function that has the properties of Section 3 exactly (option XBEND=text; meshes h = 0.2, 0.12, 0.08, 0.05). The first contraction factor (9.1e-2, 2.6e-3, 2.8e-4, 1.8e-5) and the error of the first charge (5.3e-2, 1.8e-3, 1.8e-4, 4.3e-6, in units of ε) get smaller with every refinement. (4.1) is resolved for 5 < r < 10 (largest error 1.2e-4 on the finest mesh), but not in the zones in which x(r) bends (there the largest error is still 1.2e4 at the inner and 2.4e4 at the outer edge). Section 11 and the README of the test say so. This is a limit of the uniform mesh; the proof does not use these runs.
- J3 (README of the test: two summary sentences do not fit the table exactly): corrected.
- J4, J5, J6 (three sentences in this file claimed a little too much): corrected.
- J7 (main README: the condition on A was not said to hold): added.
- J8 ("the first question" was not stated): it is now written out in Section 9 and in the main README. I also added "if no further condition is put on the exterior", because the second question of the problem is about such conditions.

## Changes after round 7

`changes_after_round7.md` lists them: the fixes above, and the sentences on the four new runs. No statement and no step of the proof changed. I compared the numbers with the outputs by a script (`tools/check_sec11_numbers.py`) and read the sentences again. Reviewer K checked them (round 8).

## What was done with the findings of round 8

The reviewer had the horizon argument as the only step, and took the existence of the data of Section 6 for granted. No gap was found. The reviewer derived every step of Sections 2.2, 2.4, 7, 8, 9, 10 and of Appendix B again. None of the findings changes a statement. All are fixed (`tools/apply_fixes_K.py`), mostly with the wording that the reviewer proposed.

- F1 (Section 8: closeness of the data without symmetry was stated in C^2, but item 5 of Theorem A and Section 9 need every C^k): now stated for every C^k, uniformly in ε, with the reason (smooth dependence on η and ε, difference only on a compact set).
- F2 (Section 7.3: infinite perimeter, choice of the radii, how the limit is taken): said.
- F3 (Section 10: the argument for the second effect uses that the isometry preserves ν): said; the direct formula −2K(ν, ∇_S f) is added. I checked it with my own code before it went into the text (`tools/round8/check_K_formulas.py`, 60 digits).
- F4 (the future horizon ends at S; what passes through S is its continuation): said.
- F5 ("as described in the problem file": the reader does not have this file): the condition on J is quoted.
- F6 (J_KN and "fields induced on S" not defined in Section 1): defined.
- F7 (Section 11: the value 3.6e-8 is for 1.95 < r < 21.8; it was not said where two numbers of another reviewer stand): said.
- F8 and the reading list (modified data, reason for the inequality in (7.1), why (0, X) is a KID, the flux integral in Section 9, letters with two meanings): one clause each.

Independent computations of reviewer K (scripts in `scratch_k/`): Kerr in Kruskal-type coordinates and the data that it induces near S; Section 10 at three finite values of η on 121 leaves (θ₊ = 0 up to 3e-13 on S_η, θ₋ < 0, H > 0); the KID equations solved for Taylor jets, without Appendix B (dimension 2 on the slice and on two graphs; 0 for N = 0 on both graphs, which is Lemma 8.1; Schwarzschild as a control: 4); the weighted norm of Section 9 with derivatives up to order 4 for g and 3 for K; 375 random surfaces that cross S or S_η and 1982 random enclosures, none of which violates Sections 7.2 and 7.3.

## Changes after round 8

`changes_after_round8.md` lists them: exactly the fixes above. No statement and no step of the proof changed. The formulas that were added are checked by a script; the quotation is compared with the statement of the problem by a script. Reviewer L checked them (round 9).

## What was done with the findings of round 9

The reviewer had the waves and the final solve as the only step, and took the solver (Proposition 4.2, Lemmas A.3 and A.4, (A.12), Section A.5) for granted. No error was found in Sections 5 and 6. The findings concern two of my own edits after round 8, and notation. All are fixed with the wording of the reviewer (`tools/apply_fixes_L.py`).

- F1 (Section 8, my edit after round 8: "they depend smoothly on (η, ε), also at ε = 0" is false for the data as a whole, because the amplitudes come from Brouwer's theorem and the waves have size √ε): restricted to the set where the data are changed. Only this is used.
- F2 (Section 10, my edit after round 8: the formula −2K(ν, ∇_S f) is correct, but the reasons given for it were not complete): the missing reason is added. My script had confirmed the formula, not the reasons.
- F3, F4, F5 and the reading list (letters with several meanings, density against scalar in one estimate, O(ε²) in the idea of the proof, small gaps in the notation of Sections 5 and 6): one clause each.

Independent computations of reviewer L (scripts in `scratch_l/`), with their own code for curvature and derivatives and without formula (1): the charges of the exact waves from the nonlinear constraint map, (−0.146846, 0.999998) in tube 1 at n = 64000 against (−0.146855, 1) from formula (1), and (0.047105, −1.000000) in tube 2 at n = 1.6e6 against (0.047095, −1); the matrix M_∞ of Lemma 5.2 at a point of tube 1 (rank 24, smallest singular value 0.874 in an orthonormal frame); Lemma 6.1 by direct integration, and by hand from the first law at the horizon; the expansion (2) for the interpolation and both waves at three points ξ, with the zero at (1, 1) up to 6e-8; flat space as a control (positive energy).

## Changes after round 9

`changes_after_round9.md` lists them: exactly the fixes above, in the wording of the reviewer. No statement and no step of the proof changed. Reviewer M checked them (round 10).

## What was done with the findings of round 10

The reviewer had the gluing step as the only step: the quotation, the table H1–H17, the kernel, both proofs of Proposition 4.2, Lemma 4.3 and Section 6.4. To the question "Is Proposition 4.2 proved unconditionally?" the report answers: "Yes, by Appendix A." No gap was found in the second, direct proof. All findings are fixed with the wording of the reviewer (`tools/apply_fixes_M.py`, `tools/apply_fixes_M2.py`).

- F1 (Section 4.4; not noticed in the earlier rounds): one step in the *printed proof of the source* is not correct for base data other than the reference data. CD Theorem 3.6, which the first proof uses, refers to the proof of CD Theorem 3.4 (p. 12). There the weak equation (CD 3.7) is stated for all test fields, but a minimizer on the complement of 𝒦₀ satisfies it only for test fields in that complement. The theorem remains true: the equation holds up to an element of 𝒦₀, which is smooth. I checked the slip in the source (page text and TeX file), derived the correction again, and tested its algebra in a finite-dimensional model (`tools/round10/check_O4.py`). It is now point (O4) in Section 4.3, with the correction in Section 4.4, and a second way to the same statement from Lemma A.3. The direct proof is not affected: it solves the linear equation only at the reference data.
- F2, F3, F4 (row H14 of the table): the notation of one example, the exact places in the source, and two hypotheses of the abstract theorems that had no row (the condition on Ric(g₀) in CD Theorem 3.6 and the differentiability in CD Theorem 3.9). Both hold.
- F5, F6, F7 (Section 4.4 and 4.3): the definition of P_b* and of the norms; the complete list of what the first proof takes from Appendix A; which passages of the source use a continuity argument in one parameter.
- F8, F9, F10 (Appendix A): the place of a factor 2; |u| ≤ u₀ small instead of |u| ≤ 1, so that the metric stays positive definite; the wording of a textbook fact.
- Reading list: eight short clauses (what the constants depend on, why 𝗄 is bounded, the pairs (s,t) of the bootstrap for m = 4, and others).

Independent computations of reviewer M (scripts in `scratch_m/`), with their own code: (A.11) with 60 and 330 digits up to x = 0.002 (relative differences at most 2e-56), and the limit of the scaled map at both boundaries; the inequality of Lemma A.1 (b) for supports near the boundary; the dimension of the kernel by parallel transport around five loops, without the Weyl invariants and without Appendix B (exactly 2; the next singular value is 0.115); the adjoint formula; the smallest eigenvalues of the quotient in Lemma A.2 with a C^∞ function x(r) as in Section 3 (no sign of a third kernel element); 570 products of the bootstrap; (2.12) at 12 random points. Not checked by M: the sections that K and L had, the author's check 11, the printed version of the source, a run of the nonlinear solver, the sizes of δ, R and ε₀.

## Changes after round 10

`changes_after_round10.md` lists them (12 places): the fixes above, in the wording of the reviewer apart from names of variables and connecting words. No statement and no step of the second proof changed; in the first proof one step taken from the source is corrected. These changes were not reviewed again; the new algebra is tested by a script.
