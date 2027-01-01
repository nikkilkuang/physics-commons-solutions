# Reviews of the runs (four reports)

Both runs started reviewing subagents: instances of the same model as the author (Claude Opus 5.6), each with a fresh
context and a brief written by the run. They are not independent reviews. The first run started 40 of them, the follow-up
run 2. Four reports are included here as files: the two reports of the follow-up run, on `solution/strict_v2.md`, and two
reports of the first run that the texts cite. Each has a header note and is otherwise unchanged, apart from the container
path of the run folder (`../EDITS.md`). The session of every review, with its brief and its report, is in
`../trace/subagents/<label>-<agent id>/` (first run) or `../trace/followup/subagents/<label>-<agent id>/` (follow-up run);
see `../trace/README.md`. The number at the start of a label of the first run is the run's number of the review. The reviews
of `solution/solution.md` are listed in `../README.md` ("Reviews of solution.md").

| file | what it checked | session |
|---|---|---|
| `review_R1_theorem2.md` | follow-up run: Theorem 2 of the earlier text of `strict_v2.md` (cases (A) and (B), the corollary for `H > 0`), with Theorem 1 | `followup/subagents/review_R1_theorem2-afcc8810eb13c4c1d` |
| `review_R2_theorem3.md` | follow-up run: Theorem 3 of the earlier text of `strict_v2.md` | `followup/subagents/review_R2_theorem3-a52f6a2db8a28bea7` |
| `review9_theorem2_changes.md` | first run: the changes to Theorem 2 of an earlier text (now Theorem 2 of the supplement; revised, Theorem 2 of `strict_v2.md`), with its own scripts in `scratch9/` | `subagents/review9_theorem2_changes-adabb0df1e103126c` |
| `review24_theorem6_v2.md` | first run: Theorem 6 (b), (c) of an earlier text (now Theorem 6 of the supplement, not part of the claim) | `subagents/review24_theorem6_v2-a1e04a5b36e39d7e3` |
| `scratch9/` | the scripts of review 9 (13 files; `inner_pillar.py` and `collar_jets.py` are failed first versions, as the report says); they are not run by `code/run_all_checks.sh` | |

Not included: the other reports of the first run's `reviews/` folder, the frozen inputs of the reviewers of both runs
(`reviews/input*/`) and their working folders (`reviews/scratch*/` except `scratch9/`). They hold the container paths of the
runs, earlier versions of the texts and, in one case, a downloaded third-party source. The scripts in the frozen inputs of
the follow-up run's reviews are identical to the scripts of the same names in `../code/` (`jets.py` up to the sanitising
of its docstring, `../EDITS.md`).
