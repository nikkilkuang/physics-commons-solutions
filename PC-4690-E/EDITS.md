# Edits against the run's files

This folder contains files of the autonomous run in their final state (the run ended on 2027-01-01 at 20:00:59 UTC;
see `README.md`), with the changes listed here; section 6 lists what is not included. Every other file of the run in
this folder is byte-identical to the run's file.

## 1. `solution/solution.md`

This is the copy shipped in #17213 (https://github.com/nikkilkuang/physics-commons-solutions/tree/3f95cd888036d4f28f90dc5e1eadf001ebfd530c/PC-4690,
sha256 167d0d7ce7ae77f402fc10024869d07b7379119abf5ad19c4f6f3bf721a785da). The run did not change its `solution.md` after it was packaged for
#17213 (sha256 54a9c42d8eea9da5a29483d15100ce2a71f7b7f76a36a60ee799173c2b35a5cf), and the two edits listed in #17213's `EDITS.md` (its edits 5
and 6: the "no human" clause of line 3, and "(the folder `prior/`)" in Section 9 replaced by "(not submitted)") turn
the run's file into that copy byte for byte (checked by our build script). So the references of `extension.md` and
`slope_bound.md` to `solution.md` point to the text of #17213.

## 2. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "Fix" numbers refer to our review of the
run's extension, "decision" numbers to our instructions for the packaging; "rule" means our standing packaging rules.

### 1. `README.md`: rule (full solution: no "only AI" wording; same-model referees are not independent)
Before:
```text
They were checked only by AI referees with a fresh context (agents of the same model as the author, who got only the files).
```
After:
```text
They were checked by AI referees with a fresh context (agents of the same model as the author, and so not independent, who got only the files).
```

### 2. `README.md`: Fix 1, decision 3 (README l.5)
Before:
```text
see the section Reviews. No human has checked the texts.
```
After:
```text
see the section Reviews.
```

### 3. `README.md`: a packaging decision (words close to the wording of the run's instructions, which are not published, are replaced)
Before: (not quoted: the replaced words were close to the wording of the run's instructions; the instructions are not published)
After:
```text
which #148 and #11278 do not treat (the accepted result
```

### 4. `README.md`: rule (same-model work is never called independent)
Before:
```text
| extension: a second, independent certificate program for Proposition 3.3, written by the referee of `review2_curve.md` |
```
After:
```text
| extension: a second certificate program for Proposition 3.3, written separately by the referee of `review2_curve.md` |
```

### 5. `README.md`: decision 6 (`plan.md`, `log.md` and `status.json` are not included)
Before:
```text
| `plan.md`, `log.md`, `status.json` | plan with the state of every step, work log, status |
```
After: (the row is deleted)

### 6. `README.md`: Fix 4, decision 3 (the `prior/` row)
Before:
```text
| `prior/` | the earlier run (not changed) |
```
After: (the row is deleted)

### 7. `README.md`: Fix 1, decision 3 (README l.164)
Before:
```text
double-precision matrix products with error bounds). No human has checked them.
```
After:
```text
double-precision matrix products with error bounds).
```

### 8. `solution/extension.md`: Fix 1, decision 3 (line-3 header)
Before:
```text
is given in the file `README.md` next to this folder; no human has checked the text.*
```
After:
```text
is given in the file `README.md` next to this folder.*
```

### 9. `solution/extension.md`: a packaging decision (a heading close to the wording of the run's instructions, which are not published, is replaced)
Before: (not quoted: the replaced words were close to the wording of the run's instructions; the instructions are not published)
After:
```text
### 1.3 What transfers from Wright's equation, and what is new
```

### 10. `solution/extension.md`: decision 4 (`solution.md` here is the copy shipped in #17213)
Before:
```text
#17213 is the text `solution.md` of this folder, up to two small edits listed there; it was submitted
```
After:
```text
#17213 is the text `solution.md` of this folder; it was submitted
```

### 11. `solution/extension.md`: decision 4 (`solution.md` here is the copy shipped in #17213)
Before:
```text
that is, the text of Physics Commons #17213 up to two small edits listed there; it is cited for comparison only.
```
After:
```text
that is, the text of Physics Commons #17213; it is cited for comparison only.
```

### 12. `solution/slope_bound.md`: Fix 1, decision 3 (line-3 header)
Before:
```text
is given in the file `README.md` next to this folder; no human has checked the text.*
```
After:
```text
is given in the file `README.md` next to this folder.*
```

### 13. `solution/slope_bound.md`: Fix 6, decision 3 (S1: the nearest double, review Problem 6)
Before:
```text
The last block of $c$ ends at the double-precision number next to $0.8$, which is greater than $\frac45$.
```
After:
```text
The last block of $c$ ends at the double-precision number nearest to $0.8$, which is greater than $\frac45$.
```

### 14. `solution/slope_bound.md`: Fix 6, decision 3 (S8: single-block re-runs, review Problem 5)
Before:
```text
and the last column of the table in Section S2 is rounded down from them.
```
After:
```text
and the last column of the table in Section S2 is rounded down from them. [Added during the preparation of this submission: a re-run of a single block of Section S2 or S5 is a check of that block, not a replacement of the stored run; the floating-point centres depend on the version of numpy and its BLAS library and on the number of threads, so a re-run may end a block at a slightly different $\alpha$, with other margins, and that the stored blocks cover the regions is a property of the stored lists in `data_slope/`, checked with exact fractions by `code_slope/tests/sample_slope.py` and `code_slope/tests/sample_near.py`.]
```

### 15. `solution/notes/novelty_extension.md`: Fix 3, decision 3 (novelty_extension.md l.11)
Before:
```text
submission of `solution.md` by the coordinator of this run.
```
After:
```text
submission of `solution.md` as #17213.
```

### 16. `solution/notes/novelty_extension.md`: a packaging decision (a clause that restates a rule of the run's instructions, which are not published, is removed)
Before: (not quoted: the removed clause restated a rule of the run's instructions; the instructions are not published)
After:
```text
The full texts of the two Zenodo preprints were not opened.
```

### 17. `solution/notes/novelty_check.md`: as edit 7 of #17213 (`prior/` is not included; the path would point to a missing file)
Before:
```text
is in
`prior/solution/notes/novelty_check.md`; it is not repeated here.
```
After:
```text
is in
the notes of that run (not submitted; not included in these materials); it is not repeated here.
```

### 18. `reviews/review5_literature.md`: a packaging decision (words close to the wording of the run's instructions, which are not published, are replaced, as in the README, whose sentence this correction proposes)
Before: (not quoted: the replaced words were close to the wording of the run's instructions; the instructions are not published)
After:
```text
*Correction:* "…, which #148 and #11278 do not treat (the accepted result #570
```

### 19. `reviews/review1_analysis.md`: as edit 8 of #17213 (no container paths): the bare container path of the run folder
Before: (the container path is shown as <container path of the run folder>)
```text
everything else under <container path of the run folder>.
```
After:
```text
everything else under the run folder.
```

### 20. `reviews/review1_computer.md`: as edit 9 of #17213 (no container paths): the bare container path of the run folder
Before: (the container path is shown as <container path of the run folder>)
```text
Nothing else under <container path of the run folder>.
```
After:
```text
Nothing else under the run folder.
```

### 21. `reviews/review1_computer_code/ind_midrad.py`: privacy scan

In the function `colnorms`, a space is added on each side of the matrix-product operator between `wrow` and
`lo.up()`: written without spaces, the three look like an e-mail address to our privacy scan. The program is
unchanged: its Python syntax tree is the same before and after the edit (checked by our build script). This is
the same edit as in #17213, so the folder `reviews/review1_computer_code/` is byte-identical to the one there.

## 3. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the
prefix before relative paths is dropped, so that the paths are relative to the run folder (the two places where
the path stands alone are edits of section 2). Files and numbers of occurrences:

- `reviews/review12_without_arb.md`: 1
- `reviews/review1_analysis.md`: 1
- `reviews/review1_analysis_code/check_46.py`: 1
- `reviews/review1_analysis_code/fetch.sh`: 1
- `reviews/review1_computer.md`: 1
- `reviews/review1_computer_code/containment.py`: 2
- `reviews/review1_computer_code/ind_junction.py`: 2
- `reviews/review1_computer_code/internals.py`: 4
- `reviews/review1_computer_code/misc_checks.py`: 3
- `reviews/review1_computer_code/mutants.py`: 3
- `reviews/review1_computer_code/other_cutoff.py`: 1
- `reviews/review1_computer_code/sample_bounds.py`: 3
- `reviews/review1_computer_code/selftests.py`: 1
- `reviews/review1_computer_code/table.py`: 3
- `reviews/review2_curve.md`: 1
- `reviews/review2_structure.md`: 1
- `reviews/review2_tail.md`: 1
- `reviews/review3_citations.md`: 2
- `reviews/review3_final.md`: 2
- `reviews/review4_changes.md`: 2
- `reviews/review6_slope_large.md`: 5
- `reviews/review6_slope_moderate.md`: 7
- `reviews/review7_tail.md`: 1
- `reviews/review8_supplement.md`: 3
- `reviews/review9_last_check.md`: 8

In the programs this changes only paths in string constants; they point to the working folders of the
referees, which are not included (section 6), as before the change.

## 4. Check sums of the run

`solution/data_extension/SHA256SUMS` and `solution/data_slope/SHA256SUMS` are the run's files with one line changed
in each: the line of the text that we edited (section 2) now gives the sha256 of the text in this folder, so that
`sha256sum -c` passes in `solution/`. The run's values were the sha256 of its versions of these texts:

- `solution/data_extension/SHA256SUMS`, line of `extension.md`: run a61379a0e7571799c049f5ad94cce51dd6474baf738aba4934f8ed640f95875c, now cfa3534eff89672fdf8a746a990996668141da4adb0dffe49a1a441f860169d6
- `solution/data_slope/SHA256SUMS`, line of `slope_bound.md`: run d1de4912e0c5f400052bf6ac9d8ed23b81a01686c3936b7a3f1cfcc69ed43f2e, now 1e0e03282de9dbb29c1ad96df5c6d2b5bd26ab0d9c835827d13dbe40fcfaf503

All other lines are the run's and match the files of this folder. (The reports in `reviews/` that name hashes
of the texts refer to the versions they read.)

## 5. New files

- `README.md`: a header written for this submission above the run's README (which has the edits of section 2).
- `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `solution/requirements.txt`, `reviews/README.md`, `trace/`;
  `solution/code/requirements.txt` is the file of #17213.

## 6. Not included

- `log.md`, `plan.md`, `status.json`: the run's work log, plan and status file; `task.md`: the problem statement of
  PC-4690 as given to the run (problem, research context, what to submit, the rules of the Commons).
- `prior/`: the output of an earlier run of ours on PC-4690 (not submitted) and a short note from us to the run,
  which were the starting point of the run (see `README.md`, "How this was produced").
- `scratch/`: the working folder of the run, with the downloaded papers and Physics Commons materials
  (`scratch/sources/`), intermediate versions and the referees' scratch work.
- In `reviews/`: the working folders of the referees (`ext_4/`, `ext_A/`, `ext_B/`, `ext_C/`, `ext_D/`, `ext_H/`,
  `ext_S_large/`, `ext_S_moderate/`, `ext_T_cells/`, `ext_T_tail/`, `ext_V/`, `ext_W/`, `ext_X/` except its
  `cover.py`, `ext_cite/`), with
  their own programs, outputs, copies of the texts and downloaded papers, and the folders with the material given to
  them (`ext_material*/`, `material7/`, `material8/`, `material9/`, `material11/`: copies of the run's files); the reports say which of these
  they used; the referees' sessions are in `trace/subagents/`. Also `reviews/review1_analysis_code/copy/code/` and
  `copy/data/`, byte-identical copies of files in `solution/code/` and `solution/data/`.
- Cell dumps (`*.pkl`) and caches; the runner prompt of the run and the text of our note (see `trace/README.md`).
