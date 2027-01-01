# Reviews of the run

These are the reports of the 19 referee subagents that the run started: instances of the same model as the author
(Claude Opus 5.6), each with a fresh context and a brief written by the run. They are not independent reviews. Each
read the texts as they were at the time of its session (below); what each report covers and what it found is in the
table "Reviews" of the run's README (`../README.md`, below our header). The brief and the whole session of each
referee are in `../trace/subagents/<folder>/`. The first two reports are those of #17213 (the main result,
`solution/solution.md`); the other 17 concern the extension (`extension.md`, `slope_bound.md`).

In the table, "what was checked" is copied from the run's README; every report also names at its top the files it
read, most of them with their sha256, and the time of the review. Times are UTC on 2027-01-01 unless a date is given.

| report | what was checked (run's README) | session (UTC) | trace folder |
|---|---|---|---|
| `review1_analysis.md` | main result: everything except the computer part | 2026-12-31 21:15:48 to 2026-12-31 21:45:24 | `review1_analysis-af506a9253b63df50` |
| `review1_computer.md` | main result: Section 4 and its programs; all 348 cells verified again with an own program | 2026-12-31 21:16:05 to 2026-12-31 21:45:34 | `review1_computer-a47e7078c35a8f0f7` |
| `review2_structure.md` | extension: Sections 1, 2, 6 to 8 | 00:53:46 to 01:18:47 | `review2_structure-aeede375ff2e69d1b` |
| `review2_tail.md` | extension: Sections 4, 5 and their program | 00:53:34 to 01:28:45 | `review2_tail-aceedce9b49cabf0a` |
| `review2_curve.md` | extension: Section 3 and its program; 440 of the 479 strips calculated again, 14 verified with an own program | 01:19:01 to 03:14:47 | `review2_curve-a923b6cd4430ce1f6` |
| `review3_final.md` | extension: the rewritten text, with Propositions 3.3, 5.1 and Lemmas 4.1 to 4.5 taken as given; the changed places in Sections 4 and 5 | 01:41:13 to 02:24:46 | `review3_final-ab61e3333beb4a1ac` |
| `review3_citations.md` | extension: all statements about other papers | 01:41:22 to 02:15:00 | `review3_citations-adaec5d15618af05f` |
| `review4_changes.md` | extension: everything that was changed after these reports | 02:28:04 to 02:56:21 | `review4_changes-a92b5edb85c86460f` |
| `review5_literature.md` | extension: the passages on μ ≤ π/2, changed last | 03:57:02 to 04:19:58 | `review5_literature-a210457468b8c757d` |
| `review5_second_program.md` | extension: a second certificate program for Proposition 3.3, written separately by the referee of `review2_curve.md` | 03:57:15 to 05:10:00 | `review5_second_program-a972fb8aa1738115d` |
| `review6_slope_moderate.md` | supplement: Section S2 and its program | 05:33:28 to 06:32:17 | `review6_slope_moderate-ab4817b92c99bf02c` |
| `review6_slope_large.md` | supplement: Section S3 and its program | 05:33:12 to 06:02:23 | `review6_slope_large-ae223af9ce12138b2` |
| `review7_cells.md` | supplement: Sections S4, S5 and their program | 07:24:52 to 09:21:57 | `review7_cells-a92ffbf873c69ede4` |
| `review7_tail.md` | supplement: Sections S4.1, S6 and their program | 07:24:37 to 08:17:19 | `review7_tail-aa7709b4db574350f` |
| `review8_supplement.md` | supplement: the final version as a whole, with these corrections | 09:45:48 to 10:59:06 | `review8_supplement-a322bbca9532fcd9e` |
| `review9_last_check.md` | what was changed after these reports, in all texts; the corrections and the output of the second certificate program; this file, `status.json`, `plan.md`; the commands of the section Reproduction in a clean copy | 12:04:44 to 13:05:40 | `review9_last_check-ae1e1c86ba3ffaa3a` |
| `review10_second_slope.md` | supplement: the driver with which the second program verifies Proposition S.1 (P' > 4 for c ≤ 4/5 and α ≤ a₁(c); the estimates for larger α are in Section S3) once more | 13:43:25 to 15:49:59 | `review10_second_slope-a3b23f092a6994985` |
| `review11_additions.md` | what was added after `review9_last_check.md`, and the output in `ext_B_slope/` | 19:11:33 to 19:19:43 | `review11_additions-a2d226fbbfceadfb1` |
| `review12_without_arb.md` | main result: the three programs in `main_without_arb/` that verify its computer-assisted inputs without Arb: the curve and the numbers of Section 5 with programs of the first two referees, the junction (Proposition 4.6) with a new program of the author | 19:44:30 to 19:55:06 | `review12_without_arb-a95390128f0f8de9d` |

Folders:

- `review1_computer_code/`: programs and outputs of the referee of `review1_computer.md`, as in #17213.
- `review1_analysis_code/`: programs and outputs of the referee of `review1_analysis.md` (its checks of single steps
  and its re-run of the two programs of `solution.md`; `copy/run_curve.txt`, `copy/run_tail.txt`). Its copies of
  `solution/code/` and `solution/data/` are not included (byte-identical to the files there).
- `ext_B_all/`: the second certificate program for Proposition 3.3 of `extension.md`, written by the referee of
  `review2_curve.md` and corrected as asked in `review5_second_program.md`, with its output for all 479 strips.
  `stopped_run/` is its first start, stopped after 28 strips (see `stopped_run/NOTE.md`); nothing from it is used.
- `ext_B_slope/`: the driver, written by the run, with which that program verifies Proposition S.1 of
  `slope_bound.md` for 0.06 ≤ c ≤ 4/5, with its output (see `README.txt` there). `first_start/` is the stopped first
  start of the driver: copies of its first version `own_slope.py` and of the output `slope_second.*` of that start,
  byte-identical to the files of the same names in `ext_B_slope/`. `README.txt` also names `../ext_X/cover.py`.
- `ext_X/cover.py`: the coverage test of the referee of `review10_second_slope.md` (exact test, with the regions of
  (S1) copied from the text, that the lines of `ext_B_slope/second_slope.jsonl` cover the region); only this file of
  that referee's working folder is included.
- `main_without_arb/`: the computer-assisted inputs of `solution.md` verified once more without Arb (see
  `README.txt` there and `review12_without_arb.md`).

Not included: the working folders of the referees and the folders with the material given to them (`../EDITS.md`,
section 6). The reports and programs are the run's files, apart from the edits listed in `../EDITS.md`.
