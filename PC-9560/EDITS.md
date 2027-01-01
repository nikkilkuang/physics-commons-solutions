# Edits against the run's files

This folder contains files of the autonomous run in their final state (the run ended by itself on 2027-01-01 at 07:44:58
UTC; the materials are made from a frozen copy of its files taken after that), with the changes listed here. Every other
file of the run in this folder is byte-identical to the run's file (`SHA256SUMS.txt`). "F" numbers refer to the fixes of
our deep review of the run, "D" numbers to the decisions of our instructions for the packaging. No mathematics was
changed; the edits are credits, the comparison with the accepted submissions #14836 and #15207 (which the run did not
see or, for #14836, saw before its acceptance), wording, and pointers to files that are not included.

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. `solution/solution.md` is, as in the run, the
concatenation of the five files of `solution/parts/`; it was joined again from the edited parts, so the edits of the
parts appear in it too.

### 1.1. `README.md` (D8: status.json is not in the materials)
Before:
```text
 The rule of `task.md` without restriction is open. `status.json` has the current state.)
```
After:
```text
 The rule of `task.md` without restriction is open.)
```

### 1.2. `README.md` (F2, D4: lead with what is new over #14836 and #15207; state plainly what is not new)
Before:
```text
## Answer in short
The candidate for the limit is the local invariant sqrt(mu(p)^2 - |J(p)|^2), the rest-mass density at p.
- For the area-outer-minimizing variant this is proved: the limit exists and has this value. (So for this variant it is not mu(p), unless J(p) = 0, and not zero, unless mu(p) = |J(p)|.)
- For the no-horizon rule of `task.md`, the value is proved as an upper bound (limsup), and as the limit if one admits only exteriors with a very weak condition on the metric near S_r.
```
After:
```text
## Answer in short
The candidate for the limit is the local invariant sqrt(mu(p)^2 - |J(p)|^2), the rest-mass density at p. Two partial results on this problem were accepted before this one, #14836 and #15207 (see "Prior art to credit"); what is new here beyond them is the following.
- For the area-outer-minimizing variant the limit exists and has this value, with no Penrose-type inequality assumed (Corollary 3.2; there is no rate). #14836 proves this limit conditionally on an unverified preprint proof of a sharp spacetime Penrose inequality (with a rate O(r^4)); #15207 proves unconditionally a lower bound with the factor sqrt(16 pi/C) (about 7e-9) and lists the limit as open. The proof uses modules adapted from the accepted, AI-checked (not refereed) solution #6081 of PC-9558, re-proved in condensed form in Appendix A. (So for this variant the limit is not mu(p), unless J(p) = 0, and not zero, unless mu(p) = |J(p)|.)
- For the no-horizon rule of `task.md`, the value is the limit if one admits only exteriors whose metric is controlled in a very thin collar of S_r (class (B) below), or only exteriors whose scalar curvature is not extremely negative near S_r (class (A) below; it contains all maximal exteriors). #15207 lists any lower bound under the no-horizon rule alone as open.
- Not new: the upper bound (limsup) for both rules, the zero limit when mu(p) = |J(p)|, E >= |P| and the observation (via Eichmair) that a small enclosing surface under the no-horizon rule has to touch S_r are in #14836 (the upper bound and the zero limits also in #15207); exteriors that obey the no-horizon rule and have arbitrarily small enclosing surfaces (Section 4.6, Remark 6) are also in #15207 (Theorem 4) and, by a related mechanism, in #2882.
```

### 1.3. `README.md` (D2, F4: the dependencies of the two classes; the outer-minimizing result with both rules imposed)
Before:
```text
   In both cases nothing is assumed about the topology or about the geometry farther out.
```
After:
```text
   (B) rests only on Theorem 3.1, Proposition 4.6 and Eichmair's existence theorem (Lemma 4.3); (A) rests in addition on the contact theorem, Proposition 4.4, a long geometric-measure-theory argument.
   In both cases nothing is assumed about the topology or about the geometry farther out.
```

### 1.4. `README.md` (F4: the limit of part 2 also holds if both rules are imposed)
Before:
```text
2. **The limit for rule (a).** lim_{r->0} m_B^(a)(S_r)/Vol = sqrt(mu(p)^2 - |J(p)|^2). No Penrose-type inequality is assumed. (Section 3)
```
After:
```text
2. **The limit for rule (a).** lim_{r->0} m_B^(a)(S_r)/Vol = sqrt(mu(p)^2 - |J(p)|^2). No Penrose-type inequality is assumed. (Section 3) The same holds if rules (a) and (b) are imposed together, because the exteriors of Theorem 2.1 obey both.
```

### 1.5. `README.md` (D8: plan.md is not in the materials; F5: same-model subagents)
Before:
```text
**Last attempts (2027-01-01):** two agents with a fresh context worked on the open case, one on a proof and one on a counterexample; neither succeeded. What they tried and where it stops: `plan.md` (Step 9), `reviews/open_case_proof_attempt/report.md`
```
After:
```text
**Last attempts (2027-01-01):** two fresh-context subagents of the same model worked on the open case, one on a proof and one on a counterexample; neither succeeded. What they tried and where it stops: `reviews/open_case_proof_attempt/report.md`
```

### 1.6. `README.md` (D8: plan.md is not in the materials; F5)
Before:
```text
**What exactly is missing:** the last section of `plan.md` gives two precise statements, a contact theorem (G1) and the existence of a tiny barrier surface around S_r (G2), which together would give the lower bound for rule (b) (this implication was checked by a fresh-context reviewer, `reviews/review_reduction_G1_G2.md`).
```
After:
```text
**What exactly is missing:** the last section of the run's plan (not included in these materials; `reviews/review_reduction_G1_G2.md` goes through it step by step) gives two precise statements, a contact theorem (G1) and the existence of a tiny barrier surface around S_r (G2), which together would give the lower bound for rule (b) (this implication was checked by a fresh-context reviewer of the same model, `reviews/review_reduction_G1_G2.md`).
```

### 1.7. `README.md` (D8: wording that repeated a phrase of the run's instructions (9-word window))
Before: a phrase of the question that had the wording of the run's instructions (described here, not quoted).
After:
```text
does m_B(S_r)/Vol converge as r -> 0, to which value (a local invariant of (g,K) at p), and how
```

### 1.8. `README.md` (F5: the reviewers are same-model subagents, not independent)
Before:
```text
All reviewers were AI agents with a fresh context; their reports are in `reviews/`.
```
After:
```text
All reviewers were AI agents with a fresh context: subagents of the same model (Claude Opus 5.6), started by the run. They are not independent, and no human has read the proofs. Their reports are in `reviews/`.
```

### 1.9. `README.md` (D8: plan.md, log.md and scratch/ are not in the materials)
Before:
```text
 (`reviews/open_case_*/`, not used). `plan.md`, `log.md`: plan and work log.
- `scratch/final/class_B_alternative_proof.md`: an independent (reviewed) barrier proof of part 3 for exteriors with a normal collar of S_r of width r^3/Lambda in which |Rm| <= Lambda r^-6 and |DRm| <= Lambda r^-9; no longer needed, because (A) contains this case (the name of the file uses an older numbering).
```
After:
```text
 (`reviews/open_case_*/`, not used).
```

### 1.10. `README.md` (D8: one run command, pinned requirements)
Before:
```text
- Checks (each under a minute, all together about two minutes): `for f in expansions quadratic_form upper_linear fillin contact second_variation cutoff thin_collar modules null_cone_sign folded_slice; do python3 solution/checks/check_$f.py; done; python3 solution/checks/gah_symbolic.py; python3 solution/checks/gah_minkowski.py; python3 solution/checks/gah_slice_check.py`
```
After:
```text
- Checks (each under a minute, all together about two minutes): `bash solution/checks/run_all.sh` (added for the submission, with the pinned `solution/checks/requirements.txt`; it runs the 14 scripts `check_expansions`, `check_quadratic_form`, `check_upper_linear`, `check_fillin`, `check_contact`, `check_second_variation`, `check_cutoff`, `check_thin_collar`, `check_modules`, `check_null_cone_sign`, `check_folded_slice`, `gah_symbolic`, `gah_minkowski`, `gah_slice_check` in this order).
```

### 1.11. `README.md` (F5)
Before:
```text
The proofs were checked by AI reviewers only.
```
After:
```text
The proofs were checked by AI reviewers only (fresh-context subagents of the same model; not independent).
```

### 1.12. `README.md` (F1, D4: #14836 accepted; #15207 added; arXiv:2504.10641 cited for #15207)
Before:
```text
Physics Commons #14836 (Huai-Ming Yu, 2026-12-30): the same upper bound for both rules, and the limit for rule (a) conditional on a preprint proof of the spacetime Penrose inequality.
```
After:
```text
Physics Commons #14836 (Huai-Ming Yu, accepted 2026-12-30): the same upper bound for both rules (error O(r^5)), the zero limit when mu(p) = |J(p)|, E >= |P| for general exteriors, the limit for rule (a) conditional on an unverified preprint proof of a sharp spacetime Penrose inequality (with rate O(r^4)), and the observation via Eichmair (arXiv:0805.4454) that under rule (b) a small area-minimizing enclosure has to touch S_r.
Physics Commons #15207 (T. Chen, accepted 2026-12-31): the upper bound and the zero limits again (error O(r^4)); for rule (a), unconditionally, liminf m_B/Vol >= sqrt(16 pi/C) sqrt(mu(p)^2 - |J(p)|^2), about 7e-9 sqrt(mu(p)^2 - |J(p)|^2), from the spacetime Penrose inequality with a suboptimal constant C of Allen-Bryden-Kazaras-Khuri (arXiv:2504.10641), and the constant 1 conditionally on a sharp Penrose inequality; a lower bound for the inner mass m_BB (another quantity); exact limits for "bounded-spinor" classes of exteriors and for spherically symmetric exteriors; and smooth graphs in Minkowski space over the round sphere that obey rule (b) and have arbitrarily small enclosing spheres (Theorem 4). It lists as open the constant 1 for rule (a) without a Penrose inequality (Corollary 3.2 here) and any lower bound under rule (b) alone. (Added in the preparation of this submission; the run did not see #15207.)
```

### 1.13. `README.md` (F1: #15207 and arXiv:2504.10641 in the sources)
Before:
```text
PC-9560, earlier partial submission (H.-M. Yu) https://github.com/OpenRSI-Foundation/physics-commons/issues/14836
```
After:
```text
PC-9560, earlier partial submissions, both accepted: H.-M. Yu https://github.com/OpenRSI-Foundation/physics-commons/issues/14836 · T. Chen https://github.com/OpenRSI-Foundation/physics-commons/issues/15207 (added for the submission) · for the comparison with #15207: B. Allen, E. Bryden, D. Kazaras, M. Khuri, *Proof of the Spacetime Penrose Inequality With Suboptimal Constant in the Asymptotically Flat and Asymptotically Hyperboloidal Regimes*, https://arxiv.org/abs/2504.10641
```

### 1.14. `README.md` (D3: neutral wording on arXiv:0910.5042)
Before:
```text
*Nonexistence of Generalized Apparent Horizons in Minkowski Space* (contradicted by our example in Section 4.6, Remark 3), https://arxiv.org/abs/0910.5042
```
After:
```text
*Nonexistence of Generalized Apparent Horizons in Minkowski Space* (the example of Section 4.6, Remark 3, appears to contradict a consequence stated there; a side remark, not used in any proof and not part of the claim), https://arxiv.org/abs/0910.5042
```

### 1.15. `solution/novelty.md` (D8: milestone label)
Before:
```text
# Novelty check (M1) — PC-009560
```
After:
```text
# Novelty check — PC-009560
```

### 1.16. `solution/novelty.md` (D8: files that are not in the materials; F1)
Before:
```text
repository of Physics Commons (read only).
```
After:
```text
repository of Physics Commons (read only). The search outputs named below (`scratch/...`) are files of the run folder that are not included in these materials. (Added in the preparation of this submission; the run did not see #15207. The entries on #15207 and the corrected status of #14836 were added then.)
```

### 1.17. `solution/novelty.md` (F1, D4: #14836 accepted 2026-12-30; what it overlaps)
Before:
```text
| **Physics Commons #14836 (PC-9560, open partial submission, 2026-12-30 07:56 UTC)** | **upper bound limsup m_B/Vol <= sqrt(mu^2-|J|^2) for both rules; outer-minimizing limit conditional on a 2026 preprint proof of the spacetime Penrose inequality; no-horizon rule with mu>|J| left open** | **direct overlap with the upper bound; must be credited** |
```
After:
```text
| **Physics Commons #14836 (PC-9560, partial result, posted 2026-12-30 07:56 UTC, accepted 2026-12-30)** | **upper bound limsup m_B/Vol <= sqrt(mu^2-|J|^2) for both rules; zero limit if mu = |J|; E >= |P|; outer-minimizing limit conditional on a 2026 preprint proof of the spacetime Penrose inequality (rate O(r^4)); under the no-horizon rule a small enclosure has to touch S_r (via Eichmair); no-horizon rule with mu>|J| left open** | **direct overlap with the upper bound, the zero limits, E >= |P| and the contact observation; credited** |
| **Physics Commons #15207 (PC-9560, partial result, accepted 2026-12-31)** | **upper bound and zero limits again; unconditionally liminf m_B^om/Vol >= sqrt(16 pi/C) sqrt(mu^2-|J|^2), about 7e-9 sqrt(mu^2-|J|^2), from the spacetime Penrose inequality with suboptimal constant of Allen-Bryden-Kazaras-Khuri (arXiv:2504.10641), the constant 1 only conditionally; inner mass m_BB; bounded-spinor and spherically symmetric classes; smooth Minkowski graphs over the round sphere that obey the no-horizon rule and have arbitrarily small enclosing spheres (Theorem 4); lists as open the constant 1 for the outer-minimizing rule without a Penrose inequality and any lower bound under the no-horizon rule alone** | **overlap with the upper bound, the zero limits and the small enclosures of Remark 6; Corollary 3.2 here is its open item 1, Theorem 4.1 a partial answer to its open item 2; credited** |
```

### 1.18. `solution/novelty.md` (F1, F3, review problem 7: #15207; no rate)
Before:
```text
1. The limit for the outer-minimizing rule without assuming a Penrose inequality (Section 3; #14836 has it conditionally on a preprint proof of the spacetime Penrose inequality).
```
After:
```text
1. The limit for the outer-minimizing rule without assuming a Penrose inequality (Section 3; #14836 has it conditionally on a preprint proof of the spacetime Penrose inequality; #15207 proves unconditionally only the lower bound with the factor sqrt(16 pi/C), about 7e-9, and lists this limit as open). There is no rate (the conditional result of #14836 has the rate O(r^4)). The proof uses modules adapted from #6081 (accepted with status AI-checked, not refereed).
```

### 1.19. `solution/novelty.md` (F1, D2: #15207 open item 2; dependencies of (A) and (B))
Before:
```text
   ((A), (B) are the classes A_r(c), B_r(Lambda,h) of Section 4.1.)
```
After:
```text
   ((A), (B) are the classes A_r(c), B_r(Lambda,h) of Section 4.1.) #15207 lists any lower bound under the no-horizon rule alone as open. (B) rests only on Theorem 3.1, Prop. 4.6 and Eichmair's theorem; (A) rests in addition on the contact theorem Prop. 4.4.
```

### 1.20. `solution/novelty.md` (D3: Remark 3 as a side remark, neutral wording)
Before:
```text
3. An explicit closed generalized apparent horizon in Minkowski space (Section 4.6, Remark 3; not used in proofs). It contradicts a consequence stated in arXiv:0910.5042. No erratum was found on 2026-12-30.
```
After:
```text
3. A side remark, not part of the claim: an explicit closed surface in Minkowski space with null mean curvature vector (Section 4.6, Remark 3; not used in any proof). It appears to contradict a consequence stated in arXiv:0910.5042; we have not examined whether other results of that paper are affected. No erratum was found on 2026-12-30.
```

### 1.21. `solution/novelty.md` (F2, D4: overlap of Remark 6 with #15207 Thm 4 and #2882)
Before:
```text
 A related mechanism for K = 0 and specially shaped spheres is in #2882 (credited there).
```
After:
```text
 A related mechanism for K = 0 and specially shaped spheres is in #2882 (credited there). Exteriors with arbitrarily small enclosing spheres under the no-horizon rule are also in #15207 (Theorem 4: graphs in Minkowski space over the round sphere); this part is not new in itself, only for general data with mu(p) > |J(p)|.
```

### 1.22. `solution/novelty.md` (F2, D4: what is not new, stated plainly)
Before:
```text
Not new: the upper bound by itself (#14836 has it).
```
After:
```text
Not new: the upper bound, the zero limit when mu(p) = |J(p)|, E >= |P| and the observation via Eichmair that a small enclosure under the no-horizon rule has to touch S_r (all in #14836; the upper bound and the zero limits also in #15207); small enclosing surfaces under the no-horizon rule (#15207, Theorem 4; #2882).
```

### 1.23. `solution/parts/01_setup.md` (F1, D4: the two accepted submissions on this problem, in the header)
Before:
```text
The lower bounds for μ(p) > |J(p)| use seven modules from the solution of Physics Commons PC-9558 (issue #6081, not refereed; Section 3.3, condensed proofs in Appendix A).
```
After:
```text
The lower bounds for μ(p) > |J(p)| use seven modules from the solution of Physics Commons PC-9558 (issue #6081, not refereed; Section 3.3, condensed proofs in Appendix A).
Earlier submissions on this problem, both accepted: Physics Commons #14836 (H.-M. Yu, accepted 2026-12-30) proves (1), the limit 0 if μ(p) = |J(p)|, and (2) conditionally on an unverified preprint proof of a sharp spacetime Penrose inequality; #15207 (T. Chen, accepted 2026-12-31) proves (1) again and, for rule (a), unconditionally liminf ≥ √(16π/𝒞)·√(μ(p)²−|J(p)|²) ≈ 7·10⁻⁹·√(μ(p)²−|J(p)|²), from the spacetime Penrose inequality with a suboptimal constant 𝒞 of Allen–Bryden–Kazaras–Khuri (arXiv:2504.10641); it lists (2), and any lower bound under rule (b) alone, as open. New here are (2) without any Penrose-type inequality (with no rate) and (3). (Added in the preparation of this submission; the run did not see #15207.)
```

### 1.24. `solution/parts/03_lower_a.md` (F1 (review: "§3.4 Remark 3"): #14836 accepted, #15207, no rate)
Before:
```text
3. A conditional version of Corollary 3.2 (under a spacetime Penrose inequality from a preprint) is in the public submission #14836; the proof above does not use any Penrose inequality.
```
After:
```text
3. A conditional version of Corollary 3.2 (under a spacetime Penrose inequality from a preprint) is in the public submission #14836 (accepted 2026-12-30), with a rate O(r⁴); the proof above does not use any Penrose inequality, and it gives no rate. The accepted submission #15207 proves for rule (a) the unconditional lower bound with the factor √(16π/𝒞) ≈ 7·10⁻⁹, from the spacetime Penrose inequality with a suboptimal constant of Allen–Bryden–Kazaras–Khuri (arXiv:2504.10641), and lists Corollary 3.2 as open. (Added in the preparation of this submission; the run did not see #15207.)
```

### 1.25. `solution/parts/04_lower_b.md` (D3: Remark 3 marked as a side remark, not part of the claim)
Before:
```text
3. *Why the contact cannot be excluded by a positive mass theorem with boundary H ≤ |tr K|.* One would like
```
After:
```text
3. *Why the contact cannot be excluded by a positive mass theorem with boundary H ≤ |tr K|.* (A side remark: it is not used in any proof and is not part of the claim.) One would like
```

### 1.26. `solution/parts/04_lower_b.md` (D3: neutral wording)
Before:
```text
The following example contradicts that consequence and the strict inequality E > |P|.
```
After:
```text
The following example appears to contradict that consequence and the strict inequality E > |P|; we have not examined whether other results of that paper are affected.
```

### 1.27. `solution/parts/04_lower_b.md` (D3: neutral wording)
Before:
```text
   *Where that paper's proof fails for the example.*
```
After:
```text
   *Where that paper's proof may fail for the example.*
```

### 1.28. `solution/parts/04_lower_b.md` (F1, D3, D4: #15207 Theorem 4 in Remark 6; Remark 6 does not use arXiv:0910.5042)
Before:
```text
 and the small area comes from the folding.)
```
After:
```text
 and the small area comes from the folding.) Exteriors that obey rule (b) and have arbitrarily small enclosing spheres are also given in the accepted submission #15207 on this problem (T. Chen, Theorem 4: smooth graphs in Minkowski space over the round unit sphere). The statement above is for general data with a > |b|, and its proof does not use arXiv:0910.5042. (Added in the preparation of this submission; the run did not see #15207.)
```

## 2. Container path

The absolute path of the run's working directory in its container was removed from the shipped files of `reviews/`:
the prefix before relative paths is dropped, so that the paths are relative to the run folder, which is this materials
folder. Some of the reviewers' scripts use these paths to import each other or to read files; after the edit they work
when started from this folder. Files and numbers of occurrences:

- `reviews/final_complete_checks/k3_references.py`: 1
- `reviews/local_checks_lemma/aux/debug_l5.py`: 1
- `reviews/local_checks_lemma/l3_topology.py`: 1
- `reviews/local_checks_lemma/l3b_convergence.py`: 1
- `reviews/local_checks_lemma/l3c_graded.py`: 1
- `reviews/local_checks_lemma/l3d_order.py`: 1
- `reviews/local_checks_lemma/l3e_order_boundary_zeros.py`: 1
- `reviews/local_checks_lemma/l5b_adversarial_box.py`: 1
- `reviews/local_checks_lemma/l6_part_d.py`: 1
- `reviews/local_checks_lemma/run_all.sh`: 1
- `reviews/local_checks_lemma/start_time.txt`: 4
- `reviews/lower_b_checks_i/t7_hull_check.py`: 1
- `reviews/lower_b_checks_i/t8_growth_real_hull.py`: 1
- `reviews/lower_b_checks_ii/c6_exteriors_in_class.py`: 2
- `reviews/nosphere_checks_1/k7_neck_near_S.py`: 2
- `reviews/nosphere_checks_2/c7_disc_exact_form.py`: 1
- `reviews/nosphere_checks_2/c8_step4_without_h2.py`: 1
- `reviews/nosphere_checks_2/c9_neck_sphere.py`: 1
- `reviews/review_adversarial_1.md`: 3
- `reviews/review_adversarial_2.md`: 2
- `reviews/review_appendix_modules.md`: 3
- `reviews/review_final_part1.md`: 2
- `reviews/review_fixes_section4.md`: 5
- `reviews/review_localised_contact.md`: 3
- `reviews/review_localised_lemma.md`: 2
- `reviews/review_lower_a_1.md`: 6
- `reviews/review_lower_b_i.md`: 4
- `reviews/review_lower_b_ii.md`: 7
- `reviews/review_nosphere_part1.md`: 2
- `reviews/review_nosphere_part2.md`: 2
- `reviews/review_upper_bound_1.md`: 1

## 3. Header notes and new files

- The 28 reports in `reviews/` (the 26 review reports `reviews/review_*.md` and the two reports
  `reviews/open_case_*/report.md`) have a header note above the run's text (separated by a line): AI reviews by
  fresh-context subagents of the same model during the run, not independent, not human.
- `README.md`: a header written for the submission above the run's README (which has the edits of section 1).
- New: `SUMMARY.md`, `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `reviews/README.md`, `solution/checks/run_all.sh`
  (runs the 14 scripts in the order of the run's README) and `solution/checks/requirements.txt` (the package versions of
  the run's container), `trace/`.

## 4. Not included

- The run's work log `log.md`, its plan `plan.md` and its status file `status.json`; `scratch/` (working files, earlier
  versions and the search outputs named in `solution/novelty.md`); `scripts/` (the run's fetch and search helpers); and
  `sources/` (downloaded papers and Physics Commons issues, third-party files).
- In `reviews/`, the reviewers' downloads of arXiv:2601.07140 (its LaTeX source, twice, with the archive and its
  listing) and one arXiv API answer, all third-party files: `reviews/final_checks_2/arxiv_2601.07140/abs.xml`, `reviews/final_checks_2/arxiv_2601.07140/src.bin`, `reviews/final_checks_2/arxiv_2601.07140/src/00README.json`, `reviews/final_checks_2/arxiv_2601.07140/src/GlobalC1beta_final_27_08_26.tex`, `reviews/local_checks_lemma/arxiv/2601.07140/src.bin`, `reviews/local_checks_lemma/arxiv/2601.07140/x/00README.json`, `reviews/local_checks_lemma/arxiv/2601.07140/x/GlobalC1beta_final_27_08_26.tex`, `reviews/local_checks_lemma/arxiv/q1.xml`.
- The runner prompt of the run (see `trace/README.md`).
