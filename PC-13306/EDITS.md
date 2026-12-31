# Edits against the run's files

The run's files are in the run folder of the autonomous run (read-only). This folder contains them, except the files
listed in section 5, with the changes listed here. Every other file of the run is byte-identical to the run's file
(`SHA256SUMS.txt`).

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "Fix" numbers refer to our deep review of
the run, "decision" numbers to our instructions for the packaging.

### 1. `README.md` (work order: the run's referees are subagents of the same model; say so where they are mentioned)
Before:
```text
They were checked by fresh-context reviewers (Sections 1–4 by A, B, C;
```
After:
```text
They were checked by fresh-context reviewers, subagents of the run of the same model and so not independent (Sections 1–4 by A, B, C;
```

### 2. `README.md` (Fix 3, decision 4 (path))
Before: (the container path is shown as <container path of the run folder>)
```text
cd <container path of the run folder>/num
```
After:
```text
cd num
```

### 3. `README.md` (Fix 4, decision 4 (hedge))
Before:
```text
by Theorem 1.6 of 2509.01687 and the a-priori bound in its proof. (Continuity
```
After:
```text
by Theorem 1.6 of 2509.01687 and the a-priori bound in its proof (read off from the proof in 2509.01687, not re-proved). (Continuity
```

### 4. `README.md` (decision 9 (src/ not included))
Before:
```text
| `src/` | downloaded sources and search results |
```
After:
```text
| `src/` | downloaded sources and search results (not included in the submitted materials) |
```

### 5. `README.md` (decision 9 (src/ not included))
Before:
```text
Queries and answers: `log.md`, `src/search/`.
```
After:
```text
Queries and answers: `log.md`, `src/search/` (not included in the submitted materials).
```

### 6. `README.md` (Fix 3, decision 4 (wording about the run's instructions))
Before:
```text
- Two accepted Physics Commons results named in the instructions for this run were read on GitHub
```
After:
```text
- Two accepted Physics Commons results on related problems were read on GitHub
```

### 7. `README.md` (Fix 1, decision 3 (concurrent issue #16639))
Before:
```text
A control query found #11220, so the search works.
```
After:
```text
A control query found #11220, so the search works.
- Added for the submission: none of this builds on another Physics Commons submission. Concurrent: #16639 (another contributor, posted 2026-12-31 at 18:00:59 UTC, in review), found independently. The run never accessed it: its last search of the Commons repository was at 16:38 UTC (above), and it made no request to GitHub after that; the first complete text with (a), (b) and Proposition 2.1 was written at 14:46 UTC and given to referees A and B at 14:48 UTC (`trace/`). #16639 does not refer to this work. According to its issue text and materials, it proves non-existence of local H² patch solutions (Definition 1.5 of 2509.01687) for touching data with a single exterior contact, for a residual set of data in one explicit packet family, by the same linear mechanism (gap d, time d^(2α), a uniform curvature bound forces a linear two-interface evolution with an unstable band). This submission adds non-existence arbitrarily H²-close to every touching pair, Ḣ² norm inflation (failure of continuous dependence H² → L^∞\_t Ḣ²) at every touching pair, and a second, quantitative proof with an explicit example (Section 8 of `solution/solution.md`).
```

### 8. `README.md` (Fix 3, decision 4 (wording about the run's instructions))
Before:
```text
- Not consulted, because they are not on the list of sources allowed in this run: OpenAlex and the Physics Commons website.
```
After:
```text
- OpenAlex (checked for the submission on 2026-12-31) lists the same five citers of 2509.01687.
```

### 9. `solution/solution.md` (Fix 5, decision 4 (Kiselev–Luo notion))
Before:
```text
including those whose boundaries might cross for t > 0 (Remark 1 after Definition 1.5).
```
After:
```text
including those whose boundaries might cross for t > 0 (Remark 1 after Definition 1.5). (Added for the submission: equivalently, every patch solution z of Definition 1.5 with initial datum z̄⁰ on an interval [0, T) has sup_{t∈[0,δ]} ‖zᵗ‖\_Ḣ² = ∞ for every δ ∈ (0, T). This is strong ill-posedness in the sense of Kiselev–Luo [arXiv:2306.04193, Theorems 1.2 and 1.4], with the solution notion of Definition 1.5 in place of theirs.)
```

### 10. `num/strip.py`, `solution/code/strip.py`, `scratch_repro/strip.py`, `scratch_repro/final/strip.py`, `scratch_revC/rerun/strip.py`, `scratch_revE/repro/strip.py`, `scratch_revF/rerun/strip.py` (the seven copies of one script)

In the line that computes the norm of the propagator, a space is added on each side of the first matrix-product
operator: `V`, `@`, `np.diag(` written without spaces look like an e-mail address to our privacy scan. The code is
unchanged; our re-run of `strip.py` gives an output byte-identical to the stored `out_strip.txt` (`check_output.txt`).

## 2. `status.json`

Edited as JSON and written in the run's format (`json.dumps(indent=1)`, ASCII only, no final newline).

- `verified` (Fix 6 (optional), decision 2: shortened, 1,522 -> 870 characters; only facts of the old text). Before:
```text
Both proofs were read by fresh-context reviewers. First proof (solution/solution.md, Sections 1-4): A (Sections 1-3), B (Sections 0, 4, 5, 7), C (the whole text of that time) and F. Second proof (Section 8, explicit powers of the gap): D, E and F. Review F read the complete text in its final state (version of 18:27Z), including everything added after review E: no gap, no must-fix item, four minor objections. Reports in reviews/. All objections of all reviews are repaired. Since review F three lines of solution.md have changed, and no step of a proof: a pointer to the reason for one inequality in (B4) of Section 8, one rounded number in Section 6, and what the reviewers computed, Section 6 (compare drafts/solution_v7_given_to_F.md). All 33 outputs in num/ were reproduced by reviewer F from a separate copy of the scripts, every number identical (scratch_revF/rerun/, scratch_revF/o_compare_all.txt). Algebra by sympy; linear strip matrix against nonlinear contour dynamics (error <= 5.3e-9) and against the two-front instability thresholds printed in arXiv:1904.13380 (Euler and SQG limits); nonlinear two-patch runs approach the linear prediction as the gap goes to 0 (alpha=1/6: within 4.3% at gap 1e-5; alpha=0.1: trend only); reviewer F's own nonlinear code for two periodic fronts over a flat strip agrees with the linear prediction to within 0.02% at the final time for gaps 1e-6 and 1e-7 (rerun: scratch_repro/revF/). Not re-checked: the proof of Theorem 1.6 of 2509.01687, which is used in part (a) only.
```
- `novelty` (Fix 1, decision 3: #16639 and the OpenAlex check added; rewritten, 723 -> 989 characters). Before:
```text
2509.01687 only gives a heuristic for same-sign exterior contacts. No prior result found (four arXiv search rounds up to 2026-12-31 16:33Z, the last one a listing of all 146 SQG, quasi-geostrophic and vortex-patch papers since August 2025, Semantic Scholar citers, full text of the closest papers and of all five known citers, searched again at 18:24Z with a method that cannot skip files; no entry for PC-13306 or citing 2509.01687 in the Physics Commons repository at 16:38Z; accepted entries #11220 and #661 read, neither implies the target). The linear two-front instability was known (arXiv:1904.13380, Section 4); the nonlinear ill-posedness of the H2 patch problem at contacts is, as far as these searches show, new.
```
- `open_issues`: the item "Submission is left to the human reviewer; nothing was published" is removed (Fix 3, decision 4).

## 3. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the
prefix before relative paths is dropped, so that the paths are relative to this folder. Files and numbers of
occurrences:

- `drafts/README_before_markdown_escapes.md`: 1
- `drafts/README_before_search_update.md`: 1
- `drafts/README_candidate.md`: 1
- `drafts/README_v7_before_revF.md`: 1
- `drafts/apply_postC_readme.py`: 1
- `drafts/apply_revC_final.py`: 2
- `drafts/apply_revD.py`: 2
- `drafts/apply_revE.py`: 2
- `drafts/apply_revF.py`: 1
- `drafts/apply_section8.py`: 2
- `drafts/apply_section8_readme.py`: 5
- `drafts/compare_rendered.py`: 1
- `drafts/fix_markdown.py`: 1
- `num/search_fulltext.py`: 1
- `reviews/review_A_key_proposition.md`: 2
- `reviews/review_B_construction.md`: 2
- `reviews/review_D_error_control.md`: 2
- `reviews/review_E_integration.md`: 2
- `scratch_repro/rerun_long.py`: 1
- `scratch_repro/rerun_pairing.py`: 1
- `scratch_repro/revE/e4_rotation2.py`: 1
- `scratch_repro/revE/e5_strain.py`: 1
- `scratch_revA/end_to_end.py`: 2
- `scratch_revA/nonlinear_own.py`: 1
- `scratch_revC/c5b_chunk.py`: 1
- `scratch_revC/c6_k313a.py`: 1
- `scratch_revC/c7_large_alpha.py`: 1
- `scratch_revC/queued/r.md`: 1
- `scratch_revC/queued/rd.py`: 1
- `scratch_revC/update_report.py`: 1
- `scratch_revC/update_report2.py`: 1
- `scratch_revD/controls.py`: 1
- `scratch_revD/rerun_defect.py`: 1
- `scratch_revD/slope_rate.py`: 1
- `scratch_revE/e2_numbers.py`: 1
- `scratch_revE/e4_rotation2.py`: 1
- `scratch_revE/e5_strain.py`: 1
- `scratch_revE/e6_noise.py`: 1
- `scratch_revE/sim/README.md`: 1
- `scratch_revE/sim/sim_readme.py`: 5
- `scratch_revE/sim/sim_sol.py`: 2
- `scratch_revF/compare_all.py`: 2
- `scratch_revF/render.py`: 3
- `scratch_revF/rerun/long.sh`: 1
- `scratch_revF/rerun/long2.sh`: 1
- `scratch_revF/rerun/search_fulltext.py`: 1
- `scratch_revF/tex_find.py`: 1
- `scratch_revF/undiff.py`: 2
- `solution/code/search_fulltext.py`: 1

In program files this changes a path in the code (for example the glob over the downloaded papers in
`num/search_fulltext.py` and `solution/code/search_fulltext.py`, which is used by no check and whose inputs, the
downloads in `src/`, are not included). The same change in `num/` and `solution/code/` keeps the two folders equal.

## 4. Header notes and new files

- `log.md`, `plan.md`: a header note above the run's text (separated by a line), nothing else changed.
- `README.md`: a header written for the submission above the run's README (which has the edits of section 1).
- New: `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `solution/code/requirements.txt`, `reviews/README.md`, `trace/`.

## 5. Not included

- `src/` (not copied): the downloads of the run, that is third-party papers (arXiv PDFs, their extracted text and one
  TeX source), search results, and copies of two Physics Commons issue texts. The queries are in `log.md` and in
  `num/arxiv_search*.py`.
- `scratch_revC/out_c5_flat.txt`, `scratch_revC/ck_4_res06.npz`, `scratch_revC/ck_5_res06.npz`: files of referee C that it deleted during the run (16:00 and 16:27
  UTC; the copy of the run folder that we received still had them). No final file of the run refers to them.
- The runner prompt of the run (see `trace/README.md`).
