# Edits made for this submission

The files of this folder are the run's files (Claude Opus 5.6 in Claude Code, 2026-12-30), with the edits below and nothing
else. They were made by the packaging agent (Claude Opus 5.5) following a deep review of the run (`review fix` numbers refer to
it). `reviews/solution_v15.md` is the run's final `solution/solution.md`, so `diff reviews/solution_v15.md solution/solution.md`
shows the edits of the main text. `solution/solution.pdf` and `solution/solution.html` were rebuilt from the edited
`solution/solution.md` with the run's `solution/code/make_pdf.py` and `make_html.py`. New files: `README.md` (a header above the
run's README), `EDITS.md`, `check_output.txt`, `solution/code/requirements.txt`, `trace/`. Each `old` text below occurred exactly
once in its file (line breaks inside `old` and `new` texts are shown as spaces).

## Text edits

1. `solution/solution.md` (review fix 1): claim scope: the theorem answers one listed sub-question of PC-4319, for 4 or more horizons only (review fix 1).
   - old: «This file states and proves an existence theorem that answers the question named in PC-004319: *do static vacuum solutions»
   - new: «This file states and proves an existence theorem that answers, for every number of horizons $\ge4$, the question of PC-4319 whether static triples without an axial Killing field exist: *do static vacuum solutions»
2. `solution/solution.md` (review fix 1): the sentence of review fix 1 on what is not addressed.
   - old: «for example with equal small black holes at the vertices of a regular polygon?* The answer is yes. (The text was written»
   - new: «for example with equal small black holes at the vertices of a regular polygon?* The answer is yes, with $n+1$ horizons for every $n\ge3$. The cases of 2 and 3 horizons, the sets of areas and surface gravities, the horizon metrics and the classification asked for in PC-4319 are not addressed. (The text was written»
3. `solution/solution.md` (review fix 5): review fix 5: normalisation of m and non-explicit m_0 in the theorem; the number is the one of Section 5.1 of the run (checked by the deep review and by the drafter: 8.4e-9).
   - old: «**Theorem 1.2.** Let $P$ be admissible. There is $m_0>0$ such that for every $m\in(0,m_0)$ there is a static triple $(M,h,N)$ with $\Lambda=3$ and the following properties.»
   - new: «**Theorem 1.2.** Let $P$ be admissible. There is $m_0>0$, which depends on $P$ and $G$ and is not explicit, such that for every $m\in(0,m_0)$ there is a static triple $(M,h,N)$ with $\Lambda=3$ and the following properties. (The parameter $m$ is the one of part 2: the black-hole horizons have surface gravity $\frac1{4m}$. The smallness conditions of the proof are far from sharp; one of them alone, in Section 5.1, requires $m\le(\beta/4)^6\sigma^2$ with $\beta=\frac18\min_{a\ne b}|p_a-p_b|$, about $8\cdot10^{-9}$ for the triangle.)»
4. `solution/solution.md` (review fix 4): review fix 4 / decision 4: no entry for unopened works.
   - old: «I did not open the primary sources. I compared the statement in 2, the Peter–Weyl theorem in 3, and Bochner's formula and the Gauss and Codazzi equations in 5 with the Wikipedia articles of these names (opened on 30 December 2026), and I checked only the bibliographic data of the two papers named in 1 and 2.»
   - new: «I did not open the primary sources, and they are not cited here. I compared the statement in 2, the Peter–Weyl theorem in 3, and Bochner's formula and the Gauss and Codazzi equations in 5 with the Wikipedia articles of these names (opened on 30 December 2026).»
5. `solution/solution.md` (review fix 4): decision 4: Douglis-Nirenberg 1955 was not opened; credit through [McC, Appendix A] (next edit).
   - old: « (A. Douglis and L. Nirenberg, *Interior estimates for elliptic systems of partial differential equations*, Comm. Pure Appl. Math. 8 (1955) 503–538)»
   - new: (deleted)
6. `solution/solution.md` (review fix 4): decision 4: [McC, Appendix A] cites Agmon-Douglis-Nirenberg (1964) and Morrey (1966) for these estimates (checked in the run's copy of 2612.13691v1, p. 31), not Douglis-Nirenberg 1955, so the credit is routed without naming a work.
   - old: «[McC, Appendix A] uses the same facts for the same operator.»
   - new: «[McC, Appendix A] uses the same facts for the same operator and gives references for them.»
7. `solution/solution.md` (review fix 4): decision 4: Myers-Steenrod credited through the opened Wikipedia page (sources/wiki_textbook/Myers___Steenrod_theorem.json).
   - old: «2. The theorem of Myers and Steenrod (*The group of isometries of a Riemannian manifold*, Ann. of Math. 40 (1939) 400–416): every»
   - new: «2. The theorem of Myers and Steenrod, as stated in the Wikipedia article of this name: every»
8. `solution/solution.md` (review fix 4): decision 4: BGH (not opened) credited through Ambrozio (checked in the run's copy of the TeX source of 1503.03803, introduction: "The existence of examples with more than two boundary components was also speculated in [BouGibHor]").
   - old: «was speculated on already by W. Boucher, G. W. Gibbons and G. T. Horowitz (Phys. Rev. D 30 (1984) 2447–2451), as L. Ambrozio writes [arXiv:1503.03803, p. 3]; I did not open their paper.»
   - new: «was speculated on already in 1984 by W. Boucher, G. W. Gibbons and G. T. Horowitz, as L. Ambrozio writes [arXiv:1503.03803, p. 3].»
9. `solution/solution.md` (review fix 3): review fix 3 / decision 4: the run's own location of the error in Masood-ul-Alam-Yu (p. 381) is dropped; the published refutations (BCM, Dias et al.) and McCormick's remark stay.
   - old: « The mistake can be located (review R10; I derived it again, see `novelty.md`): on p. 381 there, in the contraction $\tilde\Pi^{ik}\tilde\Gamma^m_{ik}$ of the Christoffel symbols of the conformal metric, the term of second order in the mass has the coefficient $-\frac52$ and not $-\frac12$ as printed. With the right coefficient the two expansions of $\Delta_EV$ that are compared there agree for every value of the mass, and nothing forces it to be zero.»
   - new: (deleted)
10. `solution/solution.md` (review fix 1): review fix 1: what stays open, stated in the section "What this does not do" too.
   - old: «and does not decide which areas and surface gravities occur in general.»
   - new: «and does not decide which areas and surface gravities occur in general, which horizon metrics are realised, or whether there are static triples with 2 or 3 horizons and without an axial Killing field.»
11. `solution/solution.md` (review fix 4): review fix 4 / decision 4: the "Not opened" list is removed entirely; Besse is credited through [McC, Section 4.1] (already so in Section 12), BGH through Ambrozio, Douglis-Nirenberg through [McC, Appendix A], Myers-Steenrod through Wikipedia.
   - old: «Not opened (see Section 12 for what was checked):  - A. L. Besse, *Einstein Manifolds*, cited after [McC]. - W. Boucher, G. W. Gibbons and G. T. Horowitz, *Uniqueness theorem for anti-de Sitter spacetime*, Phys. Rev. D 30 (1984) 2447–2451, cited after L. Ambrozio. - A. Douglis and L. Nirenberg, *Interior estimates for elliptic systems of partial differential equations*, Comm. Pure Appl. Math. 8 (1955) 503–538, doi:10.1002/cpa.3160080406. - S. B. Myers and N. E. Steenrod, *The group of isometries of a Riemannian manifold*, Ann. of Math. 40 (1939) 400–416, doi:10.2307/1968928.»
   - new: (deleted)
12. `solution/novelty.md` (review fix 4): review fix 4: Wiseman (Physics 16, 164) was not opened (the run got a browser-check page); dropped.
   - old: « One paper of the list    could not be opened (HTTP 403): T. Wiseman, "Two Black Holes Masquerading as One", Physics 16, 164 (2023), by title and date a comment on    Dias et al.»
   - new: (deleted)
13. `solution/novelty.md` (review fix 3): decision 4 ("keep only the published refutations"): the run's own computation of the mass for Schwarzschild-de Sitter space in the construction of Masood-ul-Alam-Yu is dropped with the coefficient claim.
   - old: «  R9 also computed m for Schwarzschild-de Sitter space explicitly (the double is conformal to a round cylinder modulo a translation):   it is positive (`reviews/scratch_R9/check_sds_mass.py`; rerun and formula checked by me).»
   - new: (deleted)
14. `solution/novelty.md` (review fix 3): review fix 3 / decision 4: the location of the error on p. 381 (and the side remark on the Nariai solution) is dropped.
   - old: «  **Where the mistake is** (located by R10, `reviews/scratch_R10/my2015_error.py`; derived again by me by hand and with   `code/novelty/my2015_coefficient.py`, output `.out`; the printed page was looked at): the Euclidean Laplacian of V in the inverted   coordinates X at q is computed in two ways, (9) and (10), and the results differ by -2 c m^2 Z R^(-6). In the formula for Pi^{ik}   Gamma^m_{ik} on p. 381 the term -(1/2) m^2 R^(-4) X^m must be -(5/2) m^2 R^(-4) X^m (for Pi = psi^4 |dX|^2, psi = 1 + m/(2R), the   contraction is -2 psi^(-5) d_m psi; the printed value results if one contracts with delta^{ik} instead of Pi^{ik}). The coefficient of   c m^2 Z R^(-6) in (9) is then 5 + 5/2 - 15/2 = 0 instead of 5 + 1/2 - 15/2 = -2, and (9) and (10) agree for every m. No local   computation at q can give m = 0: adding to G a multiple of a solution of the same equation that is regular near q changes m. (Theorem   2.3 as stated also omits the Nariai solution.)»
   - new: (deleted)
15. `solution/novelty.md` (review fix 4): decision 4: BGH credited through Ambrozio only, no bibliographic entry of its own.
   - old: «boundary components were speculated on by Boucher, Gibbons and Horowitz, Phys. Rev. D 30 (1984) 2447-2451; that paper was not opened.)»
   - new: «boundary components were speculated on by Boucher, Gibbons and Horowitz.)»
16. `README.md` (review fix 1): review fix 1.
   - old: «**Claim type: full solution of the target**, that is of the existence question named in the problem text ("whether solutions without an axial Killing field exist (for example, equal small black holes at the vertices of a regular polygon)"). The answer is yes. With respect to the whole problem PC-004319 (classify all static triples) this settles one of the listed questions; the classification itself remains open.»
   - new: «**Claim type: partial result.** It answers, for every number of horizons ≥ 4, the question of PC-4319 whether static triples without an axial Killing field exist ("whether solutions without an axial Killing field exist (for example, equal small black holes at the vertices of a regular polygon)"). The answer is yes. The cases of 2 and 3 horizons, the sets of areas and surface gravities, the horizon metrics and the classification itself are not addressed.»
17. `README.md` (review fix 5): review fix 5 (m is fixed by the surface gravity 1/(4m), as the next lines say).
   - old: «For every sufficiently small m > 0 there is a smooth static vacuum triple»
   - new: «For every m in (0, m_0), with m_0 > 0 depending on P and not explicit, there is a smooth static vacuum triple»
18. `README.md` (review fix 2): review fix 2 / decision 3: the exact remark number.
   - old: «who treats black holes on a line and expects, without proof, that the same ideas give»
   - new: «who treats black holes on a line and expects, without proof (Remark 5.18 there), that the same ideas give»
19. `README.md` (review fix 3): review fix 3.
   - old: « The mistake is one coefficient on p. 381 (located in review R10,   derived again).»
   - new: (deleted)
20. `README.md` (review fix 6): review fix 3: my2015_coefficient.py/.out (the dropped coefficient claim) are not included.
   - old: «and   small computations for two remarks on other papers.»
   - new: «and a   small computation for a remark on other papers (`max_set.py`).»
21. `README.md` (review fix 6): review fix 6: sources/ omitted.
   - old: «`plan.md`, `log.md`, `status.json`: plan with status marks, chronological log, current state. `sources/`: papers opened.»
   - new: «`plan.md`, `log.md`, `status.json`: plan with status marks, chronological log, current state. (`sources/`, the run's copies of   the papers it opened, is not included in these materials.)»
22. `README.md` (review fix 6): review fix 6.
   - old: «- Not part of the result: `tmp_pip/` (scratch and backups), `venv/`, `venv_katex/` and `venv_pdf/` (Python environments).»
   - new: «- Not included in these materials: the run's `tmp_pip/` (scratch and backups), `venv/`, `venv_katex/` and `venv_pdf/` (Python   environments).»
23. `README.md` (review fix 6): review fix 6: pinned versions and the rerun versions.
   - old: «Quick checks (Python 3.12 with sympy, numpy, scipy), all in parallel, about 1.5 minutes on 8 cores; exit code 0 if all pass:»
   - new: «Quick checks (Python 3.12 with the versions pinned in `solution/code/requirements.txt`: numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0), all in parallel, about 1.5 minutes on 8 cores; exit code 0 if all pass. They pass with these versions from an empty copy (`check_output.txt`) and also with numpy 2.6.0, scipy 1.18.1, sympy 1.14.0 and mpmath 1.3.0 (rerun of the deep review):»
24. `README.md` (review fix 8): review problem 8: add Lemma 3.4 to the list.
   - old: «4. Section 10: Lemma 10.1 (Killing fields are tangent to the boundary) and the blow-up argument after it.»
   - new: «4. Section 10: Lemma 10.1 (Killing fields are tangent to the boundary) and the blow-up argument after it.  In addition, Lemma 3.4 (the index of the linearised operator on G-invariant tensors, with the charts at the horizons) is a routine step, but the longest of them.»
25. `status.json` (review fix 1): review fix 1.
   - old: «"claim": "full solution (of the target, the existence question named in PC-004319; the classification itself stays open)"»
   - new: «"claim": "partial result (answers, for every number of horizons >= 4, the question of PC-4319 whether static triples without an axial Killing field exist; 2 and 3 horizons, the areas and surface gravities, the horizon metrics and the classification are not addressed)"»
26. `status.json` (review fix 1): review fix 1.
   - old: «: this answers the existence question named in PC-004319; the full classification stays open."»
   - new: «: this answers, for every number of horizons >= 4, the existence question named in PC-4319 (partial result); 2 and 3 horizons, the areas and surface gravities, the horizon metrics and the classification stay open."»
27. `status.json` (review fix 3): review fix 3.
   - old: «'now understood to be incorrect'); the mistake is one coefficient on p. 381. arXiv»
   - new: «'now understood to be incorrect'). arXiv»
28. `status.json` (review fix -): header note (decision 7).
   - old: «{  "updated": »
   - new: «{  "note": "Added for this submission: the run's status file, with the edits listed in EDITS.md (claim type, headline, a remark on Masood-ul-Alam and Yu removed). Otherwise it records the state of the run at the time of updated.",  "updated": »

## Path rewrite

The container path prefix `/workspace/` was removed in 64 files (136 occurrences; `` `/workspace` `` in prose became "the run folder"), so paths are relative to the run folder. Files: `log.md` (2), `reviews/R1_linear_theory.md` (3), `reviews/R2_nonlinear_balancing.md` (2), `reviews/R3_whole_proof.md` (3), `reviews/R4_release_check.md` (3), `reviews/R5_final_text.md` (2), `reviews/R6_last_changes.md` (3), `reviews/R7_final_version.md` (3), `reviews/R8_comparison_with_McCormick.md` (3), `reviews/scratch_R1/kernel_count.py` (1), `reviews/scratch_R1/modes_check.py` (1), `reviews/scratch_R1/nonaxi_check.py` (2), `reviews/scratch_R1/oneform_count.py` (1), `reviews/scratch_R1/radial_op.py` (2), `reviews/scratch_R1/uniform_test.py` (1), `reviews/scratch_R10/page_check.py` (2), `reviews/scratch_R10/quote_check.py` (8), `reviews/scratch_R3/scan.py` (1), `reviews/scratch_R4/R4_before_pdf_check.md` (3), `reviews/scratch_R4/check_fem_numbers.py` (2), `reviews/scratch_R4/compare_modes.py` (2), `reviews/scratch_R4/html_vs_md.py` (2), `reviews/scratch_R4/snap/log.md` (2), `reviews/scratch_R4/statements.py` (2), `reviews/scratch_R4/time_each.sh` (2), `reviews/scratch_R6/compare_coeffs.py` (1), `reviews/scratch_R6/compare_coeffs2.py` (1), `reviews/scratch_R7/s14b_1e-3.p10.out` (3), `reviews/scratch_R7/s14b_1e-3.p8.out` (3), `reviews/scratch_R7/s19_text.py` (1), `reviews/scratch_R8/dbg.py` (1), `reviews/scratch_R8/derivE.py` (1), `reviews/scratch_R8/kernel1form.py` (2), `reviews/scratch_R8/kernelS.py` (1), `reviews/scratch_R8/kerneldS.py` (3), `reviews/scratch_R8/lem51c.py` (1), `reviews/scratch_R9/check_anchors.py` (1), `reviews/scratch_R9/check_penrose_fem.py` (2), `reviews/scratch_R9/find_in_pdf.py` (1), `reviews/scratch_R9/kernel_lists.py` (2), `reviews/scratch_R9/number_pages.py` (1), `reviews/scratch_R9/search_tex.py` (3), `reviews/scratch_R9/uniq_lists.py` (2), `reviews/scratch_R9/update_report.py` (1), `reviews/scratch_R9/update_report2.py` (1), `reviews/scratch_R9/update_report3.py` (1), `reviews/scratch_R9/update_report4.py` (1), `reviews/scratch_R9/verify_quotes.py` (1), `reviews/scratch_R9/verify_report.py` (5), `reviews/scratch_R9/verify_report2.py` (4), `solution/code/fem/README.txt` (7), `solution/code/fem/batch1.sh` (1), `solution/code/fem/batch2.sh` (1), `solution/code/fem/batch3.sh` (1), `solution/code/fem/batch4.sh` (1), `solution/code/fem/batch5.sh` (1), `solution/code/fem/out/old_mesh/square_m1e-4_s0.85_p3.txt` (3), `solution/code/fem/out/old_mesh/square_m1e-4_s1.0_p3.txt` (3), `solution/code/fem/out/old_mesh/square_m1e-5_s0.7_p3.txt` (3), `solution/code/fem/out/old_mesh/square_m1e-5_s0.85_p3.txt` (3), `solution/code/fem/out/old_mesh/square_m1e-5_s1.0_p3.txt` (3), `solution/code/fem/out/old_mesh/square_m1e-5_s1.2_p3.txt` (3), `solution/code/fem/out/old_mesh/square_m1e-5_s1.5_p3.txt` (3), `solution/code/novelty/get_companions.sh` (1).

## Spaces around `@`

In 12 Python files of `reviews/` (scratch scripts of the reviewers, not run here), spaces were added around `@` in 13 numpy matrix products (such as `M @ np.linalg.inv(R)`, written without the spaces), which the privacy scan reads as e-mail addresses; the syntax tree of each file is unchanged. Files: `reviews/scratch_R2/s3_pairing.py` (1), `reviews/scratch_R3/sds_linear.py` (1), `reviews/scratch_R5/s11_deSitter.py` (1), `reviews/scratch_R5/s15_lemma45.py` (1), `reviews/scratch_R5/s18_limit.py` (1), `reviews/scratch_R5/s7_kernel.py` (1), `reviews/scratch_R7/s17_dS_modes.py` (1), `reviews/scratch_R7/s17b_dS_modes.py` (1), `reviews/scratch_R7/s20_dS_const.py` (1), `reviews/scratch_R7/s21_schw_const.py` (1), `reviews/scratch_R7/s9b_kernel_reg.py` (1), `reviews/scratch_R7/sem2.py` (2).

## Not included

- `solution/solution.html`: rebuilt from the edited text
- `solution/solution.pdf`: rebuilt from the edited text
- `solution/code/novelty/my2015_coefficient.out`: belongs to the dropped claim (fix 3)
- `solution/code/novelty/my2015_coefficient.py`: belongs to the dropped claim (fix 3)
- `solution/code/novelty/__pycache__/arxiv_listing.cpython-312.pyc`: cache (pickle or bytecode)
- `solution/code/novelty/__pycache__/semantic_scholar.cpython-312.pyc`: cache (pickle or bytecode)
- `reviews/scratch_R1/radial_op.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R10/pos_p381.txt`: third-party text
- `reviews/scratch_R3/general_l1.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R4/lucietti.txt`: third-party text
- `reviews/scratch_R4/pdf/mccormick.txt`: third-party text
- `reviews/scratch_R5/oh_0_even.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/oh_1_even.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/oh_1_odd.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/oh_2_even.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/oh_2_odd.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/oh_3_even.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/oh_3_odd.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/sys_0_even.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/sys_1_even.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/sys_1_odd.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/sys_2_even.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/sys_2_odd.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/sys_3_even.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/sys_3_odd.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/sys_4_even.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R5/sys_4_odd.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R6/own_E_general.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R6/own_operator.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R6/own_operator_general.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R7/modeops.pkl`: cache (pickle or bytecode)
- `reviews/scratch_R9/LR1.txt`: third-party text
- `reviews/scratch_R9/LR2.txt`: third-party text
- `reviews/scratch_R9/MY2015.err`: third-party text
- `reviews/scratch_R9/MY2015.txt`: third-party text
- `reviews/scratch_R9/McC.txt`: third-party text
- `reviews/scratch_R9/kernel_tex.txt`: third-party text
- `reviews/scratch_R9/nums_all.txt`: third-party text
- `reviews/scratch_R9/__pycache__/check_penrose.cpython-312.pyc`: cache (pickle or bytecode)
- the run's `sources/` (downloaded papers and search results), `tmp_pip/`, `venv/`, `venv_katex/`, `venv_pdf/`, `task.md` (public, on the problem page) and the runner prompt.
