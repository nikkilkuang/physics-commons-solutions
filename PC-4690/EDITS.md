# Edits against the run's files

This folder contains the files of the autonomous run as they were at 22:18:06 UTC on 2026-12-31 (see `README.md`), except
those listed in section 5, with the changes listed here. Every other file of the run in this folder is byte-identical
to the run's file (`SHA256SUMS.txt`).

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "Fix" numbers refer to our deep review of
the run, "decision" numbers to our instructions for the packaging.

### 1. `README.md`: Fix 2, decision 2 (full-solution label rule)
Before:
```text
repaired; no statement and no step of the proof was changed after the review. No human has checked the text.
```
After:
```text
repaired; no statement and no step of the proof was changed after the review.
```

### 2. `README.md`: Fix 2, decision 2 (full-solution label rule)
Before:
```text
- The proof is computer-assisted (python-flint/Arb, Python). No human has checked it.
```
After:
```text
- The proof is computer-assisted (python-flint/Arb, Python).
```

### 3. `README.md`: work order: the run's referees are subagents of the same model, not independent; say so where they are mentioned
Before:
```text
(AI agents of the same model as the author, who got only the folder
`solution/`)
```
After:
```text
(AI agents of the same model as the author, and so not independent, who got only the folder
`solution/`)
```

### 4. `README.md`: Fix 3, decision 3 (`prior/` is not included)
Before:
```text
| `prior/` | the earlier run (not changed) |
```
After:
```text
| `prior/` | the earlier run (not changed; not included in the submitted materials) |
```

### 5. `solution/solution.md`: Fix 2, decision 2 (full-solution label rule)
Before:
```text
is given in the file `README.md` next to this folder; no human has checked the text.*
```
After:
```text
is given in the file `README.md` next to this folder.*
```

### 6. `solution/solution.md`: Fix 3, decision 3 (the folder `prior/`)
Before:
```text
An earlier version of this work (the folder `prior/`) proves
```
After:
```text
An earlier version of this work (not submitted) proves
```

### 7. `solution/notes/novelty_check.md`: decision 3 (`prior/` is not included; the path would point to a missing file)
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

### 8. `reviews/review1_analysis.md`: decision 10 (no container paths): the bare container path of the run folder
Before: (the container path is shown as <container path of the run folder>)
```text
everything else under <container path of the run folder>.
```
After:
```text
everything else under the run folder.
```

### 9. `reviews/review1_computer.md`: decision 10 (no container paths): the bare container path of the run folder
Before: (the container path is shown as <container path of the run folder>)
```text
Nothing else under <container path of the run folder>.
```
After:
```text
Nothing else under the run folder.
```

### 10. `reviews/review1_computer_code/ind_midrad.py`: privacy scan

In line 137 (the function `colnorms`), a space is added on each side of the matrix-product operator between `wrow`
and `lo.up()`: written without spaces, the three look like an e-mail address to our privacy scan. The program is
unchanged: the Python syntax tree of the file is the same before and after the edit (checked by our build script).

## 2. `status.json`

Edited as JSON and written in the run's format (`json.dumps(indent=1)`, ASCII only, no final newline).

- `verified`: Fix 2, decision 2 (label rule: the last sentence "No human check yet." deleted); work order (same-model referees named as such). Before:
```text
Two fresh-context referees (reviews/review1_analysis.md, reviews/review1_computer.md): verdict yes, no gap; the second one verified all 348 cells with an own program without Arb and Proposition 4.6 with an own proof, and compared 1740 points with an own time integration. Own checks before: every step re-derived by hand, certificate and tail inequalities re-run, 15 planted errors rejected. No human check yet.
```
  After:
```text
Two fresh-context referees, subagents of the same model and so not independent (reviews/review1_analysis.md, reviews/review1_computer.md): verdict yes, no gap; the second one verified all 348 cells with an own program without Arb and Proposition 4.6 with an own proof, and compared 1740 points with an own time integration. Own checks before: every step re-derived by hand, certificate and tail inequalities re-run, 15 planted errors rejected.
```
- `open_issues`: both items removed (Fix 3, decision 3), so that the list is empty. They were:
  - "Stretch target (class of nonlinearities): being planned"
  - "Last novelty check and last review of the final text at the end of the run"
  The first is the optional question on which the run continued after 22:13 UTC (nothing claimed); the second was
  a plan of the run for the end of its 24 hours.

## 3. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the
prefix before relative paths is dropped, so that the paths are relative to the run folder (the two places where the
path stands alone are edits 8 and 9 of section 1). Files and numbers of occurrences:

- `reviews/review1_analysis.md`: 1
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

In the programs of `reviews/review1_computer_code/` this changes paths in the code; they point to the working folder
of the referee (`scratch/review_v1/B/`, not included), as before the change.

## 4. Header notes and new files

- `log.md`, `plan.md`, `reviews/review1_analysis.md`, `reviews/review1_computer.md`: a header note above the run's text
  (separated by a line); otherwise only the changes of sections 1 and 3.
- `README.md`: a header written for the submission above the run's README (which has the edits of section 1).
- New: `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `solution/code/requirements.txt`, `reviews/README.md`, `trace/`.

## 5. Not included

- `prior/`: the output of an earlier run of ours on PC-4690 (not submitted) and a short note from us to the run, which
  were the starting point of the run (see "How this was produced" in `README.md`).
- `scratch/`: the working folder of the run and of its referees (about 33 MB), with the downloaded papers and Physics
  Commons materials (`scratch/sources/`), intermediate versions, the run's re-runs of the earlier programs and its work
  on the optional question.
- The later states of `log.md`, `plan.md` and `status.json`: after 22:18:06 UTC the run changed only their entries on
  the optional question (nothing claimed); the other files were unchanged at 23:11 UTC.
- The runner prompt of the run and the text of our note (see `trace/README.md`).
