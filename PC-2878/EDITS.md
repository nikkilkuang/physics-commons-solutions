# Edits against the run's files

This folder contains the files of the autonomous run as they were when the run ended (2027-01-02, 01:44 UTC; see
`README.md`), except those listed in section 6, with the changes listed here. Every other file of the run in this
folder is byte-identical to the run's file (`SHA256SUMS.txt`).

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "F", "B" and "N" numbers refer to the fixes
of our reviews of the run, "R" and "decision" numbers to our instructions for the packaging. The passages that were
replaced are described, not quoted, because no edit changes a formula, a number or a statement of the proof.

### 1. `solution/solution.md`: F1, decision 2 (full-solution label rule), l.3
Before (described, not quoted): the same text followed by one more sentence on the review status.
After:
```text
 but not the author's working session.
```

### 2. `solution/solution.md`: N8 (optional wording), l.25: the sentence has two sections of arXiv:2612.30195 in view
Before (described, not quoted): the same sentence with a less precise pointer to the section.
After:
```text
that section (§4.1) gives a numerical example
```

### 3. `solution/solution.md`: N2, l.301: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
a few smaller corrections are listed in `../archive/second_safeguards/README.txt` (not included).
```

### 4. `solution/solution.md`: N2, l.307: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
(python-flint 0.8.0 with FLINT 3.3.1; `../archive/arb_dev/complete_run_flint_0.8.0.log`, not included)
```

### 5. `solution/solution.md`: N2, l.307: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
(`../archive/cold_read/theorem4_prec100.log`, not included)
```

### 6. `solution/solution.md`: N2, l.310: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
(`../archive/numpy_dev/checks/`, not included)
```

### 7. `solution/solution.md`: N2, l.319: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
scripts and outputs in `../archive/cold_read/`, not included)
```

### 8. `solution/solution.md`: N2, l.326: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
(`../archive/ubcheck/`, not included)
```

### 9. `solution/solution.md`: F4, R4, l.385: Birkhoff 1915 is kept only as credited through arXiv:2506.17867, §5
Before (described, not quoted): the same text with one more sentence saying that the article was not opened.
After:
```text
G. D. Birkhoff, 1915. The theorem
```

### 10. `solution/solution.md`: F4, R3, R4, l.400-404: the paragraph on the supplement replaced by the credit sentence of v2_delta §2 (read for this submission; one clause changed, see _internal/changes.md); the paragraphs on three works that were not opened deleted; the fact taken from the opened paper (Proposition 3.16) kept
Before (described, not quoted): a paragraph on the supplement of arXiv:2612.30195 as not read, and paragraphs on three works that were not opened, with a to-do for the submitter; the last sentence (the action of B is the area of a page, Proposition 3.16) is kept.
After:
```text
**The supplement of arXiv:2612.30195.** The supplement of arXiv:2612.30195 (U. Kandel, doi:10.5281/zenodo.25313071, version 1.0 of 17 December 2026) encloses rigorously, on boxes of parameters, the action $A_r$ of a symmetric retrograde orbit and the phase volume, for its volume tests $F<0$ and $D=\mathrm{Leb}_4-A_rA_d<0$ (Sections S5–S7; near $C_{L_1}$ it reports $A_r^2/\mathrm{Leb}_4$ between about $0.67$ and $0.81$, which agrees with the values of $T_B^2/V$ at the critical energy in `data/volume_check.txt`, see §10); it compares no action with the actions of all other closed orbits, and our bound (T) for the action of $B$ is of another form and proved independently.
In the paper itself we found about the action of $B$ only that it is the area of a page (Proposition 3.16).
```

### 11. `solution/solution.md`: F2, decision 3, l.406: the earlier wording, with the run's new credit that the correction term is from §6.3 of arXiv:2612.30195
Before (described, not quoted): the run's paragraph on the origin of the plan, in another wording.
After:
```text
**Origin of the plan.** The plan to bound the action from below by an angle on $\mathcal L\setminus B$ whose speed along the Reeb field is less than $2\pi/\mathcal A(B)$, with $\arg W_\ast$ as one candidate angle, was suggested in the instructions given to the run (after Kandel's scheme, see the credit table); worked out here are the coefficient of the correction term (the term itself is in §6.3 of arXiv:2612.30195), $\omega$, the cut-off radii and the proofs.
```

### 12. `solution/solution.md`: R3: the supplement, opened for this submission, added to the list of references
Before (described, not quoted): the same reference, without the new entry after it.
After:
```text
stability and dynamical convexity in the planar restricted three-body problem*, arXiv:2612.30195 (version 2).
- U. Kandel, *Supplement: a second proof of the existence of infinitely many periodic orbits*, supplement of arXiv:2612.30195, doi:10.5281/zenodo.25313071 (version 1.0 of 17 December 2026).
```

### 13. `solution/solution.md`: F4, R4, l.425-428: the list of works named but not opened deleted (the theorem of 1915 stays credited through arXiv:2506.17867, §5; the other entries are removed above)
Before (described, not quoted): a list of works that are named in the text but were not opened, with a note on the supplement.
After: (nothing: the passage is removed)

### 14. `README.md`: F1, N3, decision 2, l.4-5: the statement on the review status, the to-do list for the submitter and the pointer to submission_notes.md (not included) replaced by a neutral statement
Before (described, not quoted): the same first sentence, followed by a statement on the review status and a to-do list for the submitter (reading the proof, works that were not opened, the literature search, a file of notes for the submission).
After:
```text
The text, the programs and the reviews are the work of AI agents; all reviews are by agents of the same language model as the author, each with a fresh context, so they are not independent reviews.
```

### 15. `README.md`: F2, decision 3, l.23 (neutral wording of the origin of the plan)
Before (described, not quoted): the same sentence in the run's wording on the instructions with which the agent was started.
After:
```text
was suggested in the instructions given to the run (after Kandel's scheme); the coefficient of the correction term, omega,
```

### 16. `README.md`: N2, l.44: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
(not an independent check; scripts in `archive/cold_read/`, not included)
```

### 17. `README.md`: N2, N4, R5, l.51: archive/ and novelty.md are not included
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
converted for reading with `archive/staging/make_doc.py` (not included), which needs
```

### 18. `README.md`: N2, N4, R5, l.51: archive/ and novelty.md are not included
Before (described, not quoted): the same passage without the words that mark the folder as not included, and with a pointer to `solution/novelty.md`.
After:
```text
not on GitHub itself: `archive/github_display/`, not included).
```

### 19. `README.md`: N2, l.58: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
the numbers of boxes are the same as before; `archive/second_safeguards/`, not included).
```

### 20. `README.md`: N2, N3, R5, l.59: archive/, the top-level independent/ and sources/ are not included; the package test is shipped as evidence/package_test.txt
Before (described, not quoted): the run's list of the other folders (`archive/`, the top-level `independent/`, `sources/`) as parts of the folder.
After:
```text
- `solution/data/`: logs of the full runs, the tables and SHA-256 sums; `reviews/`: review reports; `log.md`, `plan.md`, `status.json`. Not included in this submission: the run's folders `archive/` (earlier versions, first runs, the last test of the whole package and the scripts of the author's last reading), `independent/` at the top level (the original working folder of the second proof with its complete logs) and `sources/` (downloaded sources and search results). The output of the last test of the whole package is `evidence/package_test.txt`.
```

### 21. `README.md`: N2, l.60: submission instructions of the run removed; what is not included stated
Before (described, not quoted): the run's note on which files the proof needs, with instructions for a submission of `solution/` alone and a list of working folders.
After:
```text
- The proof needs only files inside `solution/`. Line 4 and the list of checks (§10) of `solution.md`, one remark on margins in §8 and a few comments and reports in `code/` and `independent/` also refer to this README, `status.json`, `reviews/`, `archive/` and `sources/` (the last two are not included). The working folders `reviews/scratch_*` of the reviewers are not included.
```

### 22. `README.md`: N2, l.64: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
(2 January 2027, output in `archive/python_versions/`, not included)
```

### 23. `README.md`: N2, l.66: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
(how they were built with GCC: `archive/ubcheck/gcc.sh`, not included)
```

### 24. `README.md`: N2, l.110: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
(tested separately, `archive/ubcheck/gcc_run.txt`, not included)
```

### 25. `README.md`: N2, l.110: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
output in `archive/numpy_dev/final/`, not included)
```

### 26. `README.md`: N2, R5, l.110: the package test is shipped as evidence/package_test.txt
Before (described, not quoted): the same passage without the words on what is not included and on `evidence/package_test.txt`.
After:
```text
(script and output: `archive/package_test/`, not included; its output is `evidence/package_test.txt`; two earlier tests
```

### 27. `README.md`: N2, l.110: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
The results given above are not affected (`archive/new_seeds/`, not included).
```

### 28. `README.md`: N3, R5, l.113: sources/ is not included
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
All of the following were opened (copies in `sources/`, not included); statement numbers refer to these versions.
```

### 29. `README.md`: F4, R4, l.126: the list of works named but not opened removed (the theorem of 1915 stays credited through arXiv:2506.17867, §5)
Before (described, not quoted): a list of works that are named in the text but were not opened (the article of 1915 and four others).
After: (nothing: the passage is removed)

### 30. `README.md`: N2, l.131: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
`archive/arb_dev/complete_run_flint_0.8.0.log`, not included)
```

### 31. `README.md`: N2, l.131: archive/ is not included (R5)
Before (described, not quoted): the same passage without the words that mark the folder as not included.
After:
```text
Three more complete runs of the first proof gave the same two logs byte for byte (`archive/ubcheck/`, not included):
```

### 32. `README.md`: F1, decision 2, l.136 (full-solution label rule; the sentence on the model name goes with it)
Before (described, not quoted): a limitation sentence on the review status, and a sentence on the model name of two readings.
After:
```text
- The reviews are by fresh-context agents (`reviews/`). These, and the agent that wrote the second proof, are the same language model as the author and may share its blind spots.
```

### 33. `README.md`: F2, F4, N4, N7, R3, R4, l.137-143: novelty.md is not included; the search of the run is kept and ours is named; the to-do list for the submitter, the works that were not opened and the note on the supplement are removed (the supplement was read for this submission; the credit is in the header above and in solution.md §11)
Before (described, not quoted): the run's limitation bullets on its literature search, with a pointer to `solution/novelty.md`, a to-do list for the submitter (works that were not opened, the literature search) and a note that the supplement was not read, with the reason.
After:
```text
- The literature search of the run covers arXiv up to the announcement of 2027-01-01 (papers submitted until 2026-12-31) and the Physics Commons issues of 2027-01-01, 23:08 UTC (again 2027-01-02, 00:14 UTC: no new entry), and older papers by eight more queries; it was repeated for this submission (see "How this was checked" in the header above).
```

### 34. `reviews/2026-12-31_independent_verification.md`: F5 (container path of the run folder)
Before (described, not quoted): the same passage with the container path of the run folder.
After:
```text
one `ls` of the run folder and of `solution`
```

### 35. `log.md`: F5 (container path of the run folder)
Before (described, not quoted): the same passage with the container path of the run folder.
After:
```text
the transcripts of this run are outside the run folder, in the folder
```

### 36. `log.md`: F5 (container path of the run folder; "next/" is a folder in the run folder)
Before (described, not quoted): the same passage with the container path of the run folder.
After:
```text
staging copy next/ in the run folder (
```

### 37. `log.md`: coordinator decision 2 (2027-01-02): reworded a pointer to the run's instructions
Before (described, not quoted): a sentence that pointed to the run's instructions.
After:
```text
arg W_* was named in the run's instructions as a candidate for the angle
```

### 38. `log.md`: coordinator decision 2 (2027-01-02): reworded a pointer to the run's instructions
Before (described, not quoted): a sentence that pointed to the run's instructions.
After:
```text
whether the accepted result for PC-1147 (Commons issue #2712) had been looked at.
```

### 39. `reviews/2026-12-31_corrections_check.md`: coordinator decision 2 (2027-01-02): reworded a pointer to the run's instructions
Before (described, not quoted): a sentence that pointed to the run's instructions.
After:
```text
The run's instructions contain the plan, and they also name 
```

### 40. `reviews/2026-12-31_corrections_check.md`: coordinator decision 2 (2027-01-02): reworded a pointer to the run's instructions
Before (described, not quoted): a sentence that pointed to the run's instructions.
After:
```text
arg W_* was also named in the run's instructions as a candidate for the angle
```

### 41. `reviews/2026-12-31_corrections_check.md`: coordinator decision 2 (2027-01-02): reworded a pointer to the run's instructions
Before (described, not quoted): a sentence that pointed to the run's instructions.
After:
```text
An accepted Commons result on disk-like global surfaces of section (PC-1147, issue #2712) is related
```

### 42. `reviews/2026-12-31_additions_check.md`: coordinator decision 2 (2027-01-02): reworded a pointer to the run's instructions
Before (described, not quoted): a sentence that pointed to the run's instructions.
After:
```text
PC-1147 is not named in `task.md`. In the files only `log.md` (08:30 UTC) and `reviews/2026-12-31_corrections_check.md` l. 113 name it.
```

## 2. `status.json`

Edited as JSON and written in the run's format (`json.dumps(indent=1)`, ASCII only, no final newline).

- `verified` (F1, decision 2 (full-solution label rule); the sentence on the model name goes with it, as in README.md): a sentence on the model name of two readings
  is removed.
- `verified` (F1, decision 2 (full-solution label rule)): a sentence on the review status
  is removed.
- `verified` (N2, R5: archive/ is not included): the same passage without the words that mark the folder as not included
  is replaced by
```text
(archive/python_versions, not included)
```
- `verified` (N2, R5: the package test is shipped as evidence/package_test.txt): the same passage without the words on what is not included and on evidence/package_test.txt
  is replaced by
```text
(21 of 21 commands; archive/package_test, not included; its output is evidence/package_test.txt)
```
- `verified` (N2, R5: archive/ is not included): the same passage without the words that mark the folder as not included
  is replaced by
```text
(archive/numpy_dev/final, not included)
```
- `verified` (N2, R5: archive/ is not included): the same passage without the words that mark the folder as not included
  is replaced by
```text
60 digits; archive/identities_again, not included)
```
- `verified` (N2, R5: archive/ is not included): the same passage without the words that mark the folder as not included
  is replaced by
```text
(archive/new_seeds, not included)
```
- `novelty` (N4, N7: novelty.md is not included; our search for the submission is named): the same pointer without the words on what is not included and on our search
  is replaced by
```text
Record: solution/novelty.md (not included). Repeated for the submission on 2027-01-02 (README.md).
```
- `novelty` (coordinator decision 5 (2027-01-02): the theorem of 1915 credited through arXiv:2506.17867, as elsewhere): the same sentence without the credit
  is replaced by
```text
That the retrograde orbit exists for all parameters is Birkhoff's theorem of 1915 (credited through arXiv:2506.17867, section 5).
```
- `open_issues`: of the six items, one is updated and five are removed (items described, not quoted):
  - item 1, F2, F4, R3: a note for the submitter that the supplement of arXiv:2612.30195 was not read, with the reason (it is now read for this submission; credit in solution.md section 11); removed
  - item 2, F1, decision 2: a statement on the review status (full-solution label rule); removed
  - item 3, N7: the note on the literature search, with a to-do for the submitter, updated to our search for the submission; now: "the literature search covers arXiv up to the announcement of 2027-01-01 and the Commons issues of 2027-01-02, 00:14 UTC; repeated for the submission on 2027-01-02 (README.md)"
  - item 4, F4, R4: a to-do for the submitter on works that were not opened (references rule); removed
  - item 5, F4, R4: a note on works that are named in solution.md but were not opened (references rule); removed
  - item 6, N3, N7: a pointer to the run's notes for the submission (submission_notes.md, not included); removed

## 3. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the
prefix before relative paths is dropped, so that the paths are relative to the run folder (the places where the
path stands alone are edits 34 to 36 of section 1, with "the run folder"). Files and numbers of occurrences:

- `evidence/package_test.txt`: 6
- `log.md`: 3
- `reviews/2026-12-31_additions2_check.md`: 1
- `reviews/2026-12-31_additions_check.md`: 1
- `reviews/2026-12-31_code_audit.md`: 4
- `reviews/2026-12-31_final_review.md`: 4
- `reviews/2026-12-31_independent_verification.md`: 3
- `reviews/2027-01-01_credits4_check.md`: 1
- `reviews/2027-01-01_numpy_changes_check.md`: 1
- `reviews/2027-01-01_numpy_program_audit.md`: 1
- `reviews/2027-01-01_referee_final_text.md`: 3
- `reviews/2027-01-01_second_audit_changes_check.md`: 1
- `reviews/2027-01-01_second_proof_audit.md`: 4
- `reviews/2027-01-02_arb_program_audit.md`: 1

## 4. PDF, HTML and `solution/data/SHA256SUMS`

`solution/solution.pdf` and `solution/solution.html` were made again from the edited `solution/solution.md` with the
run's final script `archive/staging/make_doc.py` (not included; pandoc 3.9 from pypandoc-binary 1.17, typst 0.15.2),
with the creation time of the run's PDF (2027-01-02, 01:24:55 UTC). From the unedited text this gives the run's HTML
byte for byte, and a PDF that differs from the run's only in two of its 2,687 objects, the embedded subsets of the
monospace font DejaVu Sans Mono, which typst takes from the system, and in the instance identifier of its metadata.
In `solution/data/SHA256SUMS` the lines of the changed files `solution.md`, `solution.html` and `solution.pdf` were
renewed and the line of `novelty.md` (not included, section 6) was removed; the other
101 lines are unchanged, and `sha256sum -c data/SHA256SUMS` in `solution/` passes.

## 5. Header notes and new files

- `log.md`, `plan.md` and the 24 reports in `reviews/`: a header note above the run's text (separated by a line);
  otherwise only the changes of sections 1 and 3.
- `README.md`: a header written for the submission above the run's README (which has the edits of section 1).
- `evidence/package_test.txt`: the run's `archive/package_test/package_test.txt` (the output of its test of all
  reproduction commands of the README on 2027-01-02, 00:16-01:03 UTC), with the container path removed (section 3).
- New: `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `solution/code/requirements.txt`, `reviews/README.md`, `trace/`.

## 6. Not included

- `archive/`: earlier versions of the text and the programs, first runs, the run's tests of the package (only the output
  of the last one is included, as `evidence/package_test.txt`), the scripts of the extra builds named in the text
  (`archive/ubcheck/`: GCC 14.3.0, checks for undefined behaviour and indices, no optimisation) with their outputs, the
  scripts of the author's last reading (`archive/cold_read/`), the development folders of the third and fourth proofs,
  and the script that makes the PDF and HTML (`archive/staging/make_doc.py`).
- `independent/` (top level): the working folder of the second proof with its complete logs; its programs and results
  are in `solution/independent/`.
- `sources/`: the downloaded papers and search results (third-party files).
- `solution/novelty.md`: the run's record of its literature searches (working notes; the results are summarised in
  `README.md` and `solution/solution.md` §11).
- `submission_notes.md`: the run's notes for the submission.
- `reviews/scratch_*/`: the working folders of the 24 reviewers, with their own programs and logs.
- Other working folders of the run (`next/`, `next_rev/` and the like).
- The runner prompt of the run (see `trace/README.md`).
- Comments in the programs and some reports name files in these folders; those files are not included either.
