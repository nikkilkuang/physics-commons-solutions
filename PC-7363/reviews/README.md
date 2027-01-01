# The run's reviews (index added by the submitter)

The reports in this folder were written during the run by fresh-context AI agents: separate instances of the same model
as the author (Claude Opus 5.6), each given the written files of a frozen version of the materials. They are not
independent and not human review. Where these reports, `solution/solution.md` or the run's README say that a quantity
was computed with "own code" or "independently", this means a calculation with the reviewer's own code written from the
definitions, not with the author's code. The `response_*.md` files are the author's answers. Every file has a one-line
header added by us; absolute paths of the run's container are made relative (`EDITS.md`); nothing else is changed.

| report | what was reviewed | author's response |
|---|---|---|
| `review_M2.md` (not included) | first version: the explicit weights and the bound B_0 at p = 200, with own code | `response_M2.md` |
| `review_final_T.md` | theory, logic and text of the complete statement; own code for the complexity of the diluted weight h on all grids and for some values of the bounds | `response_final.md` (not included) |
| `review_corrections.md` | the theorem, the comparison logic and the documents after the corrections; re-analysis of the stored data, no new simulations | `response_corrections.md` |
| `review_last_changes.md` | what changed after `review_corrections.md`; no new simulations | `response_last_changes.md` |
| `review_final_text.md` | what changed after that, including the full derivative of the bound (Sec. 4) and the statements on the search (6.2); no new simulations | `response_final_text.md` |
| `review_box_search.md` | the searches over the two parameter boxes (5.3, 6.1), from the stored data | `response_box_search.md` |
| `review_finer_grid.md` | the runs of the other candidates of (F) on the finer grids and the planted runs (6.1), from the stored data | `response_finer_grid.md` |
| `review_last_runs.md` | everything written or changed after `review_finer_grid.md`, from the stored data | `response_last_runs.md` |

Two of the run's 16 files are not included, because besides paths they contain text of the run's instructions or of
its tool environment: `review_M2.md` and `response_final.md`. A ninth subagent, started during the run for a review of
the numerics, did not complete and wrote no report. The complete session of every subagent, including these, is in
`trace/subagents/`.

The reports also name files of the run that are not part of these materials: the frozen copies they reviewed
(`reviews/reviewed_versions/`), their working folders (`reviews/scratch_*`), the run's working copies (`code/`, `runs/`,
`draft/`, `repro_test/`) and its `log.md`, `plan.md` and `status.json`. What the run wrote to these files is in the
session record in `trace/`.
