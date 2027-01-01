# The run's reviews (index added by the submitter)

The reports in this folder were written during the run by fresh-context AI agents: separate instances of the same model
as the author (Claude Opus 5.6), each given a frozen copy of the materials, or for `coeff_check.md` only the
definitions. They are not independent human review. Where these reports, or `solution.md` and `history.md`, say that a
quantity was computed "independently" or "verified independently", this means a calculation with the reviewer's own code
written from the definitions, not with the author's code. The `response_*.md` files are the author's answers to the
reports.

| report | what was reviewed | author's response |
|---|---|---|
| `review_M2_1.md` | first draft: model, transfer matrices, data, perturbative coefficients, fits | `response_M2_1.md` |
| `review_M2_2.md` | second draft (after `response_M2_1.md`) | `response_M2_2.md` |
| `review_M2_3.md` | the version after `response_M2_2.md` | `response_M2_3.md` |
| `review_M2_3b.md` | check of the corrections after `review_M2_3.md` | — |
| `coeff_check.md`, `scratch_coeff/` | third-order coefficients, calculated from the definitions only | (`history.md`, item 16 (g)) |
| `review_M3.md` | complete version, including the partner levels (odd N) | `response_M3.md` |
| `review_M3b1.md` | the parts new after `review_M3.md`: Sections 3, 6.5, 4.3 and 7.1 | `response_M3b1.md` |
| `review_M3b.md` | final check of version 8 | `response_M3b.md` |
| `review_M3c.md` | check of the corrections (version 9) | `response_M3c.md` |
| `review_M3d.md` | exact constants of the flow of V | `response_M3d.md` |
| `review_M3e.md` | check of version 10 | `response_M3e.md` |
| `review_M3f.md` | check of the corrections after `review_M3e.md` | `response_M3f.md` |
| `review_M3g.md` | pole terms of S12_j (version 11) | `response_M3g.md` |
| `review_M3h.md` | final texts of version 11 | `response_M3h.md` |

The file names keep the labels the run used for its stages of work (M2, M3). The reports name some files of the run
that are not part of these materials: the task files given to the reviewers, the frozen copies they reviewed
(`reviews/frozen_*`), their working folders (`reviews/scratch_*`, except `scratch_coeff/`, which is included), a
snapshot of fits (`snap9/`), and the run's `log.md`, `plan.md` and `status.json`. What the run wrote to these files,
and each reviewer's complete session, is in the session record in `trace/` (`trace/subagents/` for the reviewers).
