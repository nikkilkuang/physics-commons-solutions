# reviews/: the run's referee reports (index added by the submitter)

These are the 15 reports of the run's referees. Each referee was a subagent of the same model as the author (Claude
Opus 5.6), started by the main agent with a fresh context and a written brief. They
are AI reviews written during the run: **not independent and not human.** The main agent worked their findings into
`solution/solution.md`; the later reports check the earlier fixes. The sessions of all 15 referees are in
`trace/subagents/` (folder names start with the report name).

| report | scope (from its title line) |
|---|---|
| `review1.md` | `solution.md`, Sections 1-5 and 7 (the analytic part and the literature, before the numerics existed) |
| `review2.md` | `solution.md`, Sections 1-5 |
| `review3.md` | `solution.md`, Sections 1-5 |
| `review4a_analysis.md` | analysis, claims, citations |
| `review4b_numerics.md` | the numerical part (Sec. 6) |
| `review5a_final.md` | analysis and logic |
| `review5b_final.md` | the numerical part (Sec. 6) |
| `review6a_recheck.md` | logic, analysis, wording, claims |
| `review6b_recheck.md` | numbers, data, reproducibility of Sec. 6 |
| `review7_fixes.md` | are the points of reviews 6a and 6b fixed; new errors; claim |
| `review8_firstlaw.md` | the first-law tests (Sec. 6.2(5)) and the remaining points of review 7 |
| `review9a_additions.md` | additions to Sec. 6.2(5) after review 8 |
| `review9b_analysis.md` | the analytic part (Secs. 0-5) |
| `review9c_final.md` | Prop. 6, Sec. 2, cold ends, Sec. 6.2(5) |
| `review9d_lastedits.md` | the last edits |

`reviewN_scripts/` hold the referees' own scripts and their outputs (the folder `review5b_scripts/work/`, about 15 MB of copies
of the run's data, is not included). They were written for the run's working folder: their paths refer to it, with the
folder itself as the root of these materials; many of them read the run's `scratch/` and `sources/` folders, which are not
included, so most of them do not run as they are. The reports also name other files of the run that are not included
(`log.md`, `plan.md`, `status.json`, `task.md`, frozen copies in `scratch/`); `task.md` is the public problem statement.

Changes made by the submitter (all listed in `EDITS.md`): a header line on each report; absolute paths of the run's
container replaced (working folder -> relative to the root of these materials, home folder -> `~`, temporary folders ->
`<tmp>`); three reports renamed (their names held labels of intermediate steps set in the run's instructions); in four reports
such labels, the word for such a step and one quotation of the instructions replaced by markers; in one report a
sentence on the tool environment replaced by a marker. Nothing else is changed. Labels of the form
"M" with a number in reports 5a to 9c name the reports' own must-fix findings.
