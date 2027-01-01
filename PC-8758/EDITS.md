# Changes to the run's files

These materials are made from a copy of the run's files taken after the run had ended (2027-01-01 06:24:59 UTC). Every file from the run is unchanged except for the edits below, made by us, the submitter, with a script (each replaced passage occurs exactly once in the run's file). Where the removed text concerns the instructions of the run or its tool environment, it is described instead of quoted.

## Edits

### 1. `README.md`: status line
Why: wording: the published excesses are not reproduced once a slow correction is allowed, and not contradicted either; at d = 4 the value found here is higher than the published one and only the error is larger; both fit forms are named with their provenance.

Before:

````
With a slowly decaying correction to scaling allowed, the fits give alpha(4) = 0.2568 +- 0.0064 and alpha(5) = 0.206 +- 0.019. So alpha(d) <= 1/d is consistent with the data at d = 4 and 5, and the published excesses lose their significance, but they are not excluded either: the data do not decide whether alpha(d) <= 1/d holds.
````

After:

````
The data do not decide whether alpha(d) <= 1/d holds. With a slowly decaying correction to scaling allowed (form (b2), adopted after the data at d = 4 up to L = 96 and at d = 5 had been seen), the fits give alpha(4) = 0.2568 +- 0.0064 and alpha(5) = 0.206 +- 0.019, consistent with 1/d and with the published values; without it (form (a), fixed in advance, which failed its test at d = 3) they give alpha(4) = 0.2458 +- 0.0016 and alpha(5) = 0.2006 +- 0.0040. So the published excesses are not reproduced once a slow correction is allowed, and they are not contradicted either.
````

### 2. `README.md`: Result, second bullet
Why: wording: the published excesses are not reproduced once a slow correction is allowed, and not contradicted either; at d = 4 the value found here is higher than the published one and only the error is larger; both fit forms are named with their provenance.

Before:

````
- **The significance of the published excesses does not survive, but the excesses are neither confirmed nor excluded.**
````

After:

````
- **The published excesses are not reproduced once a slow correction is allowed, and they are not contradicted either: they are neither confirmed nor excluded.**
````

### 3. `README.md`: Result, "Why partial"
Why: the claim is stated against the problem as posed in task.md.

Before: (not quoted) a sentence that restated the aims set in the run's instructions.

After:

````
the problem (task.md) asks whether the excesses survive once corrections to scaling are controlled.
````

### 4. `README.md`: Reviews
Why: the run's reviewers are subagents of the same model, not independent reviewers.

Before:

````
**Reviews.** The claim was set after a fresh-context review of the text (R4) with a second and a third look.
````

After:

````
**Reviews.** All reviews are by separate AI agents of the same model family (subagents of the run, Claude Opus 5.6, each with a fresh context; not independent). The claim was set after a review of the text (R4) with a second and a third look.
````

### 5. `README.md`: Limitations, unread works
Why: works that were not opened are not named; values are credited to the opened source that quotes them.

Before:

````
 Two studies of d = 4 could not be read at all: doi:10.1103/PhysRevE.88.034102 (its growth exponent is quoted from arXiv:1603.08457) and doi:10.1103/PhysRevE.94.062149 (value unknown).
````

After:

````
 The growth exponent behind 0.273(9) at d = 4 is quoted from arXiv:1603.08457.
````

### 6. `README.md`: Limitations, tool environment
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a bullet on two requests of the run and the rules of its tool environment.

After: (removed)

### 7. `README.md`: Reproduction, folder
Why: the absolute path of the run's container is replaced; the programs use paths relative to a folder with the run's layout.

Before:

````
cd /workspace                                   # programs: src/ (copy: solution/code), data: data/red (copy: solution/data/red)
````

After:

````
# in a folder with the run's layout: src/ (= solution/code), data/ (= solution/data) and solution/ side by side;
# solution/code/repro_fits.sh makes one from a copy and runs the fits of the statement
````

### 8. `README.md`: Reproduction, text build
Why: refers to files of the run that are not part of these materials.

Before:

````
python3 src/build_solution.py                   # numbers and tables -> solution.md, appendix.md, README.md, status.json
````

After:

````
python3 src/build_solution.py                   # numbers and tables -> solution.md, appendix.md, README.md, status.json (needs the text sources of solution/, not included)
````

### 9. `README.md`: Reproduction, test folders
Why: refers to files of the run that are not part of these materials.

Before:

````
 The folders `pkgtest/`, `pkgtest2/` and `pkgtest3/` are copies from the test of the reproduction folder; nothing depends on them.
````

After: (removed)

### 10. `README.md`: Sources, unread work
Why: works that were not opened are not named; values are credited to the opened source that quotes them.

Before:

````
quotes beta(4) = 0.158(6) from doi:10.1103/PhysRevE.88.034102, which could not be read |
````

After:

````
quotes beta(4) = 0.158(6) of an RSOS model with an optimized restriction at d = 4 |
````

### 11. `solution/solution.md`: Statement, d = 4 and 5
Why: wording: the published excesses are not reproduced once a slow correction is allowed, and not contradicted either; at d = 4 the value found here is higher than the published one and only the error is larger; both fit forms are named with their provenance.

Before:

````
- *d = 4 and 5:* the significance of the published excesses does not survive, but it stays open whether the excesses are real.
````

After:

````
- *d = 4 and 5:* the data do not decide. The published excesses are not reproduced once a slow correction is allowed, and they are not contradicted either; it stays open whether they are real.
````

### 12. `solution/solution.md`: Statement, d = 4 and 5, second half
Why: wording: the published excesses are not reproduced once a slow correction is allowed, and not contradicted either; at d = 4 the value found here is higher than the published one and only the error is larger; both fit forms are named with their provenance.

Before:

````
At d = 4 the significance is lost because the error grows (0.0064 against the published 0.0008), not because the value falls,
````

After:

````
At d = 4 the excess is not reproduced because the error grows (0.0064 against the published 0.0008), not because the value falls (it lies above the published one),
````

### 13. `solution/solution.md`: Statement, point 2
Why: wording: the published excesses are not reproduced once a slow correction is allowed, and not contradicted either; at d = 4 the value found here is higher than the published one and only the error is larger; both fit forms are named with their provenance.

Before:

````
Their significance, 4.6 standard errors above 1/d at d = 4 and at d = 5, is not reproduced when a slow correction is allowed (point 1).
````

After:

````
Their excess, 4.6 standard errors above 1/d at d = 4 and at d = 5, is not reproduced when a slow correction is allowed (point 1), and it is not contradicted either.
````

### 14. `solution/solution.md`: section 1, unread work
Why: works that were not opened are not named; values are credited to the opened source that quotes them.

Before:

````
from beta = 0.158(6) (doi:10.1103/PhysRevE.88.034102, not read; the value is quoted in arXiv:1603.08457)
````

After:

````
from beta = 0.158(6) (quoted in arXiv:1603.08457)
````

### 15. `solution/solution.md`: section 1, unread work
Why: works that were not opened are not named; values are credited to the opened source that quotes them.

Before:

````
 One more study of d = 4, doi:10.1103/PhysRevE.94.062149 (zero-temperature polymer in 4 + 1 dimensions), could not be read, not even its abstract, and its value is missing here.
````

After: (removed)

### 16. `solution/solution.md`: section 2, wording
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a reference to a suggestion in the run's instructions.

After:

````
So simulations of zero-temperature polymers and the growth simulations used here describe the same objects.
````

### 17. `solution/solution.md`: section 8, reviews
Why: the run's reviewers are subagents of the same model, not independent reviewers.

Before:

````
Five reviews by agents with a fresh context checked code, fits and wording,
````

After:

````
Five reviews by separate AI agents of the same model family (subagents of the run, each with a fresh context; not independent) checked code, fits and wording,
````

### 18. `solution/appendix.md`: section 11.0, unread works
Why: works that were not opened are not named; values are credited to the opened source that quotes them.

Before:

````
 Two studies of d = 4 could not be read, not even as abstracts: doi:10.1103/PhysRevE.88.034102 (restricted solid-on-solid model in 4 + 1 dimensions), whose growth exponent is quoted in arXiv:1603.08457, and doi:10.1103/PhysRevE.94.062149 (zero-temperature polymer in 4 + 1 dimensions), whose value is missing here.
````

After:

````
 The growth exponent of the restricted solid-on-solid model with an optimized restriction in 4 + 1 dimensions is quoted from arXiv:1603.08457.
````

### 19. `solution/appendix.md`: section 11.0, table
Why: works that were not opened are not named; values are credited to the opened source that quotes them.

Before:

````
| doi:10.1103/PhysRevE.88.034102, not read; value quoted in arXiv:1603.08457 |
````

After:

````
| quoted in arXiv:1603.08457 |
````

### 20. `solution/appendix.md`: section 13, unread work
Why: works that were not opened are not named; values are credited to the opened source that quotes them.

Before:

````
is quoted from arXiv:cond-mat/0606132; the original paper by Fisher and Huse was not read.
````

After:

````
is quoted from arXiv:cond-mat/0606132.
````

### 21. `solution/appendix.md`: section 14, container path
Why: the absolute path of the run's container is replaced; the programs use paths relative to a folder with the run's layout.

Before:

````
Raw run files are kept in `/workspace/data`.
````

After:

````
Raw run files (about 90 GB at the end of the run) were kept in the run's folder `data/`; they are not included.
````

### 22. `solution/code/README.md`: paths
Why: the absolute path of the run's container is replaced; the programs use paths relative to a folder with the run's layout.

Before:

````
The programs use absolute paths. Either link the folders

    mkdir -p /workspace && ln -s "$PWD/code" /workspace/src && ln -s "$PWD/data" /workspace/data && ln -s "$PWD" /workspace/solution     # run in the folder that contains solution.md

or replace the text `/workspace` in the copied programs:

    sed -i "s#/workspace#$NEW#g" $NEW/src/*.py $NEW/src/*.sh     # with the folders placed as $NEW/src, $NEW/data, $NEW/solution

Then for example `python3 $NEW/src/protocol.py 5 1,0` prints the table of section 7c in a few seconds (Python 3.12, numpy, scipy).
````

After:

````
The programs use paths relative to the folder in which they are started (for the submission the container path of the run was replaced by `.`). That folder must have the run's layout: `src/` (this folder), `data/` (`../data/`) and `solution/` (the folder that contains solution.md) side by side. `repro_fits.sh` in this folder makes such a folder from a copy and runs the fits of the statement. In such a folder, for example, `python3 src/protocol.py 5 1,0` prints the table of section 7c in a few seconds (Python 3.12, numpy, scipy).
````

### 23. `solution/code/PACKAGE_README.md`: paths
Why: the absolute path of the run's container is replaced; the programs use paths relative to a folder with the run's layout.

Before:

````
The programs use absolute paths. Either link the folders

    mkdir -p /workspace && ln -s "$PWD/code" /workspace/src && ln -s "$PWD/data" /workspace/data && ln -s "$PWD" /workspace/solution     # run in the folder that contains solution.md

or replace the text `/workspace` in the copied programs:

    sed -i "s#/workspace#$NEW#g" $NEW/src/*.py $NEW/src/*.sh     # with the folders placed as $NEW/src, $NEW/data, $NEW/solution

Then for example `python3 $NEW/src/protocol.py 5 1,0` prints the table of section 7c in a few seconds (Python 3.12, numpy, scipy).
````

After:

````
The programs use paths relative to the folder in which they are started (for the submission the container path of the run was replaced by `.`). That folder must have the run's layout: `src/` (this folder), `data/` (`../data/`) and `solution/` (the folder that contains solution.md) side by side. `repro_fits.sh` in this folder makes such a folder from a copy and runs the fits of the statement. In such a folder, for example, `python3 src/protocol.py 5 1,0` prints the table of section 7c in a few seconds (Python 3.12, numpy, scipy).
````

### 24. `solution/code/README.md`: paths
Why: the absolute path of the run's container is replaced; the programs use paths relative to a folder with the run's layout.

Before:

````
Raw run files (time series, about 40 GB, in `/workspace/data`) are not in this folder.
````

After:

````
Raw run files (time series, about 40 GB, in the run's folder `data/`) are not in this folder.
````

### 25. `solution/code/PACKAGE_README.md`: paths
Why: the absolute path of the run's container is replaced; the programs use paths relative to a folder with the run's layout.

Before:

````
Raw run files (time series, about 40 GB, in `/workspace/data`) are not in this folder.
````

After:

````
Raw run files (time series, about 40 GB, in the run's folder `data/`) are not in this folder.
````

### 26. `plan.md`: "Exact target" section
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) the run's restatement of the aims set in its instructions (5 lines).

After:

````
[Removed for the publication: the run's restatement of the aims set in its instructions; the question itself is in task.md.]
````

### 27. `plan.md`: checklist item 13
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a reference to a message of the tool environment of the run.

After:

````
added 05:15 on 1 January, [words removed for the publication: a reference to the run's instructions]]
````

### 28. `log.md`: 07:33 heading
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) two words on a note about the tool environment.

After:

````
temporal blocking, relaxation, fits; [note removed]

````

### 29. `log.md`: 07:33 entry
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a note on one request of the run and the rules of its tool environment.

After:

````
[Removed for the publication: a note on the tool environment of the run.]
````

### 30. `log.md`: 11:08 entry
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) the label and due time of an intermediate step set in the run's instructions.

After:

````
- [milestone label removed] marked as done in status.json [due time removed].
````

### 31. `log.md`: 08:11 heading
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label of the run's instructions.

After:

````
reproduction check ([milestone label removed]), validation
````

### 32. `log.md`: 08:11 entry
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label of the run's instructions.

After:

````
Reproduction of a published result ([milestone label removed]), d=4
````

### 33. `log.md`: 08:35 heading
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label of the run's instructions.

After:

````
UTC - [milestone label removed] complete; cost table;
````

### 34. `log.md`: 08:35 entry
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label and a paraphrase of its definition in the run's instructions.

After:

````
[words removed for the publication: a reference to the run's instructions].
````

### 35. `log.md`: 11:08 heading
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label of the run's instructions.

After:

````
UTC - [milestone label removed] reached: second review
````

### 36. `log.md`: 23:45 entry
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label of the run's instructions.

After:

````
they are the evidence for [milestone label removed].
````

### 37. `plan.md`: checklist item 4
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label of the run's instructions.

After:

````
4. [done] [milestone label removed]: d=4 RSOS
````

### 38. `plan.md`: checklist item 11
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label of the run's instructions.

After:

````
11. [[milestone label removed] done 11:08;
````

### 39. `log.md`: 02:39 entry
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a note on one repeated request and the rules of the tool environment of the run.

After:

````
[Removed for the publication: a note on the tool environment of the run.]
````

### 40. `log.md`: 04:49 correction
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a reference to the run's instructions.

After:

````
the end was an estimate [words removed for the publication: a reference to the run's instructions].
````

### 41. `log.md`: 05:02 entry
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a paraphrase of a message of the tool environment of the run.

After:

````
At 04:55 I had called the run finished. [words removed for the publication: a reference to the run's instructions].
````

### 42. `reviews/review_full_A.md`: verdict
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a sentence that paraphrases the aims set in the run's instructions.

After:

````
[words removed for the publication: a reference to the run's instructions] At d = 6 the largest size is L <= 32 in both cases.
````

### 43. `reviews/review_full_B.md`: point 1
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a sentence that paraphrases the aims set in the run's instructions.

After:

````
1. [words removed for the publication: a reference to the run's instructions] Lattices substantially larger than the published ones are reached only at d = 5
````

### 44. `reviews/review_full_B.md`: claim paragraph
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) two sentences that paraphrase the fallback set in the run's instructions.

After:

````
[words removed for the publication: a reference to the run's instructions]
````

### 45. `reviews/review_full_B.md`: point 10
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label of the run's instructions.

After:

````
Internal vocabulary: [milestone label removed] (sol 68, 341),
````

### 46. `solution/code/repro_d4.py`: docstring
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) a milestone label of the run's instructions.

After:

````
"""Reproduction check: stationary width
````

### 47. `solution/code/pkgtest.sh`: path replacement of the test copy
Why: the absolute path of the run's container is replaced; the programs use paths relative to a folder with the run's layout.

Before:

````
sed -i "s#/workspace#$N#g" $N/src/*.py $N/src/*.sh

````

After:

````
# [line removed for the submission: it replaced the container path of the run in the copies; with the paths now relative,
# it would corrupt them. This script is kept as the run's record of its test of the reproduction folder and does not work
# as written (it also copies text sources that are not included); to reproduce the fits use repro_fits.sh]

````

### 48. `reviews/review_delta2b.md`: d = 6 paragraph
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a reference to the aims set in the run's instructions.

After:

````
The larger lattice, [words removed for the publication: a reference to the run's instructions], does not carry the statement either:
````

### 49. `reviews/review_delta2b.md`: d = 6 paragraph, stability
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a reference to the aims set in the run's instructions.

After:

````
Finally the stability [words removed for the publication: a reference to the run's instructions] is not there:
````

### 50. `log.md`: 02:39 heading
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a remark on the tool environment of the run.

After:

````
— novelty search repeated; [words removed for the publication: a note on the tool environment of the run]

````

### 51. `log.md`: compiler cache
Why: the home folder of the container's user is written as ~.

Before: (not quoted) the absolute path of the compiler cache in the home folder of the container's user.

After:

````
~/.cache/zig
````

### 52. `reviews/review_M2b.md`: compiler cache
Why: the home folder of the container's user is written as ~.

Before: (not quoted) the absolute path of the compiler cache in the home folder of the container's user.

After:

````
~/.cache/zig
````

### 53. `reviews/review_full_B.md`: O1, suggested text
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a reference to the aims set in the run's instructions.

After:

````
The sizes equal the published ones [words removed for the publication: a reference to the run's instructions].
````

### 54. `plan.md`: checklist item 11, last sentence
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a sentence that paraphrases a rule of the run's instructions.

After:

````
] [words removed for the publication: a reference to the run's instructions]
````

### 55. `log.md`: 19:22 entry
Why: wording about the run's instructions or its tool environment.

Before: (not quoted) a reference to the run's instructions.

After:

````
**Slip [words removed for the publication: a reference to the run's instructions]:**
````

### 56. `status.json`: field `headline` (replaced)
Why: wording: the published excesses are not reproduced once a slow correction is allowed, and not contradicted either; at d = 4 the value found here is higher than the published one and only the error is larger; both fit forms are named with their provenance.

Before:

````
Partial result for d=4 and d=5 (d=6: none yet): with a k^2 correction and a slow correction to scaling in the fit, stationary data up to L=192 (d=4) and L=64 (d=5) give alpha(4) = 0.2568 +- 0.0064 and alpha(5) = 0.206 +- 0.019, 1.1 and 0.3 standard errors above 1/d, so alpha<=1/d is consistent and the significance of the published excesses (4.6 of their standard errors) does not survive, but the published values are not excluded either and the data do not decide whether alpha(d) > 1/d.
````

After:

````
Partial result for d=4 and d=5 (d=6: none yet): stationary data up to L=192 (d=4) and L=64 (d=5), fitted with a k^2 correction, do not decide whether alpha(d) <= 1/d. With a slow k^0.5 correction to scaling allowed (form (b2), adopted after the data had been seen) they give alpha(4) = 0.2568 +- 0.0064 and alpha(5) = 0.206 +- 0.019, 1.1 and 0.3 standard errors above 1/d and consistent with the published values; without it (form (a), fixed in advance, which failed its test at d=3) alpha(4) = 0.2458 +- 0.0016 and alpha(5) = 0.2006 +- 0.0040. So the published excesses (4.6 of their standard errors) are not reproduced once a slow correction is allowed, and they are not contradicted either.
````

### 57. `status.json`: field `details`
Why: wording: the published excesses are not reproduced once a slow correction is allowed, and not contradicted either; at d = 4 the value found here is higher than the published one and only the error is larger; both fit forms are named with their provenance.

Before:

````
the significance of the published excesses (4.6 of their standard errors above 1/d) does not survive, but the excesses are neither confirmed nor excluded.
````

After:

````
the published excesses (4.6 of their standard errors above 1/d) are not reproduced once a slow correction is allowed and are not contradicted either: they are neither confirmed nor excluded.
````

### 58. `status.json`: field `verified`
Why: the run's reviewers are subagents of the same model, not independent reviewers.

Before:

````
Five fresh-context reviews up to that of the complete text
````

After:

````
Five reviews by separate AI agents of the same model family (subagents of the run, not independent), up to that of the complete text
````

### 59. `status.json`: field `milestones` removed
Why: a label or due time of an intermediate step set in the run's instructions.

Before: (not quoted) the labels, due times and evidence of the intermediate steps set in the run's instructions.

After: (removed)

## Path of the container

The run worked in a container folder whose absolute path occurred in its programs and files. In 299 files of `solution/code/` and in `solution/tables/spec.txt` and `INDEX.md` it is replaced by `.` (501 places), so that the programs work in any folder with the run's layout (`src/`, `data/`, `solution/` side by side; `solution/code/repro_fits.sh` makes one). A side effect: in a few comments and in programs that wrote or rewrote other files of the run (for example `mk_package.py`), the replaced path now reads `.` as well, and the two scripts that fetched literature (`fetch_lit.sh`, `lit2.sh`) change into a folder `lit/` before they use `./src`; these programs are not needed to reproduce the numbers. In `log.md` and the reviews it is replaced by `<run>` (27 places in 10 files).

<details><summary>Files and number of places</summary>

| file | places |
|---|---|
| `log.md` | 4 |
| `reviews/review_R4.md` | 3 |
| `reviews/review_R4b.md` | 2 |
| `reviews/review_R4c.md` | 2 |
| `reviews/review_S9.md` | 1 |
| `reviews/review_delta.md` | 2 |
| `reviews/review_delta2a.md` | 3 |
| `reviews/review_delta2b.md` | 4 |
| `reviews/review_full_A.md` | 4 |
| `reviews/review_full_B.md` | 2 |
| `solution/code/above.py` | 1 |
| `solution/code/add_val.py` | 1 |
| `solution/code/aeff.py` | 1 |
| `solution/code/aeff_exp.py` | 1 |
| `solution/code/aeff_iso.py` | 1 |
| `solution/code/after_d4.sh` | 1 |
| `solution/code/after_d6.sh` | 1 |
| `solution/code/alias_cmp.py` | 2 |
| `solution/code/alias_test.py` | 2 |
| `solution/code/alias_val.py` | 1 |
| `solution/code/aliascorr.py` | 4 |
| `solution/code/ana.py` | 2 |
| `solution/code/aniso.py` | 2 |
| `solution/code/apply_d6.py` | 4 |
| `solution/code/assemble_d5.py` | 1 |
| `solution/code/blockexp.py` | 2 |
| `solution/code/blocklen.py` | 4 |
| `solution/code/blocktest.py` | 2 |
| `solution/code/bslope.py` | 1 |
| `solution/code/bslopetab.py` | 2 |
| `solution/code/build.sh` | 3 |
| `solution/code/build3.sh` | 2 |
| `solution/code/build_hash.sh` | 2 |
| `solution/code/build_solution.py` | 3 |
| `solution/code/bulk2.py` | 1 |
| `solution/code/bulkfit.py` | 1 |
| `solution/code/burncheck.py` | 2 |
| `solution/code/burntab.sh` | 1 |
| `solution/code/calib.py` | 1 |
| `solution/code/calib2.py` | 1 |
| `solution/code/chain.sh` | 1 |
| `solution/code/chain_d.sh` | 1 |
| `solution/code/chain_d5_extra.sh` | 1 |
| `solution/code/check_plain.py` | 1 |
| `solution/code/check_plain2.py` | 1 |
| `solution/code/chkplain.py` | 4 |
| `solution/code/cmpf.py` | 3 |
| `solution/code/cmpvec.py` | 2 |
| `solution/code/cmpvec_cov.py` | 2 |
| `solution/code/cmpvec_hot.py` | 2 |
| `solution/code/cmpw.py` | 6 |
| `solution/code/combo4.py` | 2 |
| `solution/code/corrmat.py` | 1 |
| `solution/code/covtest.py` | 1 |
| `solution/code/crosscorr.py` | 2 |
| `solution/code/cubamp.py` | 1 |
| `solution/code/derived.py` | 2 |
| `solution/code/dimchange.py` | 3 |
| `solution/code/dimdiff.py` | 1 |
| `solution/code/dimlin.py` | 2 |
| `solution/code/dimreq.py` | 1 |
| `solution/code/discrim.py` | 1 |
| `solution/code/dmer.py` | 1 |
| `solution/code/dp6red.py` | 3 |
| `solution/code/dpprof.py` | 1 |
| `solution/code/dpred.py` | 3 |
| `solution/code/dpstart.py` | 6 |
| `solution/code/dptab.py` | 1 |
| `solution/code/dptest.py` | 4 |
| `solution/code/drift.py` | 1 |
| `solution/code/dyn_tab.py` | 1 |
| `solution/code/dynfit.py` | 1 |
| `solution/code/dynlib.py` | 1 |
| `solution/code/dyntab.py` | 1 |
| `solution/code/dyntab2.py` | 1 |
| `solution/code/emodel.py` | 1 |
| `solution/code/errlike.py` | 1 |
| `solution/code/errlike_tab.py` | 2 |
| `solution/code/errtab.py` | 1 |
| `solution/code/evalone.py` | 1 |
| `solution/code/evraw.py` | 1 |
| `solution/code/evresp.py` | 1 |
| `solution/code/evresp2.py` | 1 |
| `solution/code/evtab.py` | 2 |
| `solution/code/evtrans.py` | 3 |
| `solution/code/fc3.py` | 1 |
| `solution/code/fc3scan.py` | 1 |
| `solution/code/fc6.py` | 1 |
| `solution/code/fc_ext.py` | 1 |
| `solution/code/fc_slow.py` | 1 |
| `solution/code/fc_transfer.py` | 1 |
| `solution/code/fcjoint.py` | 1 |
| `solution/code/fetch_lit.sh` | 2 |
| `solution/code/figure_alpha.py` | 1 |
| `solution/code/figure_bslope.py` | 1 |
| `solution/code/figure_collapse.py` | 4 |
| `solution/code/figure_local.py` | 2 |
| `solution/code/fitfree.py` | 1 |
| `solution/code/fitg.py` | 1 |
| `solution/code/fitk.py` | 1 |
| `solution/code/fitlin.py` | 1 |
| `solution/code/fitpn.py` | 2 |
| `solution/code/fitr.py` | 1 |
| `solution/code/fixa.py` | 1 |
| `solution/code/flex.py` | 1 |
| `solution/code/forecast2.py` | 1 |
| `solution/code/forms.py` | 1 |
| `solution/code/freeze_delta.sh` | 1 |
| `solution/code/freeze_review.sh` | 1 |
| `solution/code/fsbulk.py` | 2 |
| `solution/code/gls.py` | 1 |
| `solution/code/graw.py` | 1 |
| `solution/code/growfit.py` | 1 |
| `solution/code/headline.py` | 2 |
| `solution/code/headline_ev.py` | 2 |
| `solution/code/hier.py` | 1 |
| `solution/code/hotloop.py` | 1 |
| `solution/code/insert_before.py` | 2 |
| `solution/code/insert_front.py` | 2 |
| `solution/code/iso_scan.py` | 1 |
| `solution/code/isoamp.py` | 1 |
| `solution/code/iwcentre.py` | 2 |
| `solution/code/iwfixed.py` | 1 |
| `solution/code/jobq.py` | 1 |
| `solution/code/jointfit.py` | 1 |
| `solution/code/judge_d3.sh` | 1 |
| `solution/code/k2simple.py` | 2 |
| `solution/code/lastblock.py` | 2 |
| `solution/code/lit2.sh` | 8 |
| `solution/code/lmaxdep.py` | 2 |
| `solution/code/locslope.py` | 1 |
| `solution/code/look5.sh` | 1 |
| `solution/code/look_models.sh` | 1 |
| `solution/code/lowerr.py` | 1 |
| `solution/code/manyfit.py` | 2 |
| `solution/code/mk_data_table.py` | 2 |
| `solution/code/mk_package.py` | 3 |
| `solution/code/mk_rsos_d2.py` | 4 |
| `solution/code/mk_rsos_gr.py` | 2 |
| `solution/code/mk_temp.py` | 1 |
| `solution/code/mkdp.py` | 2 |
| `solution/code/mktilt.py` | 2 |
| `solution/code/modesel.py` | 2 |
| `solution/code/modesel2.py` | 2 |
| `solution/code/modratio.py` | 1 |
| `solution/code/morecubic.py` | 1 |
| `solution/code/move_before.py` | 3 |
| `solution/code/multi.py` | 1 |
| `solution/code/n1.sh` | 2 |
| `solution/code/n2qh.py` | 1 |
| `solution/code/n2ratio.py` | 1 |
| `solution/code/n2ratiotab.py` | 2 |
| `solution/code/numcheck.py` | 1 |
| `solution/code/omega_scan.py` | 1 |
| `solution/code/onepw.py` | 2 |
| `solution/code/onepw4.py` | 2 |
| `solution/code/onepwtab.py` | 2 |
| `solution/code/optalloc.py` | 1 |
| `solution/code/patch_dft.py` | 2 |
| `solution/code/patch_dp_offsets.py` | 1 |
| `solution/code/patch_dyn.py` | 4 |
| `solution/code/patch_evdyn.py` | 4 |
| `solution/code/patch_flag.py` | 2 |
| `solution/code/patch_ids.py` | 1 |
| `solution/code/patch_load.py` | 2 |
| `solution/code/patch_mi.py` | 2 |
| `solution/code/patch_mom.py` | 2 |
| `solution/code/patch_naive_p.py` | 2 |
| `solution/code/patch_sm.py` | 4 |
| `solution/code/patch_ss.py` | 1 |
| `solution/code/patch_tb.py` | 1 |
| `solution/code/patch_tile.py` | 2 |
| `solution/code/patch_vdyn.py` | 2 |
| `solution/code/permode.py` | 1 |
| `solution/code/permode_tab.py` | 1 |
| `solution/code/pkgtest.sh` | 11 |
| `solution/code/post_192.sh` | 1 |
| `solution/code/post_48.sh` | 4 |
| `solution/code/post_d6.sh` | 1 |
| `solution/code/powprof.py` | 1 |
| `solution/code/predict.py` | 1 |
| `solution/code/predict_res.py` | 1 |
| `solution/code/predsave.py` | 1 |
| `solution/code/predtest.py` | 2 |
| `solution/code/protocol.py` | 1 |
| `solution/code/pubfit4.py` | 1 |
| `solution/code/pubjoint.py` | 1 |
| `solution/code/pubjson.py` | 1 |
| `solution/code/pubtab.py` | 1 |
| `solution/code/q_ev2.py` | 1 |
| `solution/code/qeta.py` | 2 |
| `solution/code/qhforms.py` | 1 |
| `solution/code/quick.py` | 1 |
| `solution/code/r4.sh` | 1 |
| `solution/code/r4var.sh` | 1 |
| `solution/code/ratbin.py` | 1 |
| `solution/code/ratfit.py` | 1 |
| `solution/code/ratios.py` | 2 |
| `solution/code/ratk.py` | 1 |
| `solution/code/ratk2.py` | 1 |
| `solution/code/ratq.py` | 1 |
| `solution/code/ratq01.py` | 1 |
| `solution/code/red_d2s.py` | 2 |
| `solution/code/red_dyn.py` | 3 |
| `solution/code/reduce.py` | 2 |
| `solution/code/reduce_w.py` | 3 |
| `solution/code/refresh.sh` | 1 |
| `solution/code/relax.py` | 3 |
| `solution/code/relax.sh` | 1 |
| `solution/code/relax_an.py` | 2 |
| `solution/code/repro_d4.py` | 2 |
| `solution/code/residmodes.py` | 1 |
| `solution/code/resp3.py` | 1 |
| `solution/code/respshell.py` | 1 |
| `solution/code/resptab.py` | 1 |
| `solution/code/respwin.py` | 1 |
| `solution/code/rhojoint.py` | 1 |
| `solution/code/rhoscan.py` | 1 |
| `solution/code/rsq_jobs.sh` | 1 |
| `solution/code/rsqmix.py` | 4 |
| `solution/code/rsqtab.py` | 2 |
| `solution/code/rulepower.py` | 2 |
| `solution/code/runscatter.py` | 4 |
| `solution/code/s1s2.py` | 1 |
| `solution/code/s1s2_amp.py` | 1 |
| `solution/code/s1s2_check.py` | 2 |
| `solution/code/s1s2_fixw.py` | 1 |
| `solution/code/scan_flag.py` | 1 |
| `solution/code/scan_table.py` | 2 |
| `solution/code/scanq.py` | 2 |
| `solution/code/scanq_tab.py` | 2 |
| `solution/code/shelltab.py` | 3 |
| `solution/code/sk.py` | 1 |
| `solution/code/skewfc.py` | 1 |
| `solution/code/skewfc2.py` | 1 |
| `solution/code/skewfit.py` | 1 |
| `solution/code/skewjoint.py` | 1 |
| `solution/code/skewopt.py` | 1 |
| `solution/code/skewq.py` | 1 |
| `solution/code/skewraw3.py` | 3 |
| `solution/code/skewresp.py` | 1 |
| `solution/code/skewslow.py` | 1 |
| `solution/code/skewtab.py` | 1 |
| `solution/code/skewtraj.py` | 1 |
| `solution/code/skewuni.py` | 1 |
| `solution/code/skewuni_tab.py` | 3 |
| `solution/code/slowcal.py` | 1 |
| `solution/code/slowdim.py` | 2 |
| `solution/code/slowev.py` | 1 |
| `solution/code/slowjson.py` | 2 |
| `solution/code/slowp.py` | 1 |
| `solution/code/slowq.py` | 1 |
| `solution/code/slowscan.sh` | 1 |
| `solution/code/slowshare.py` | 2 |
| `solution/code/sn_bulk.py` | 1 |
| `solution/code/snapshot_S9.sh` | 1 |
| `solution/code/splitcheck.py` | 2 |
| `solution/code/splitcheck.sh` | 1 |
| `solution/code/splittest.py` | 2 |
| `solution/code/stepR.py` | 4 |
| `solution/code/synth.py` | 1 |
| `solution/code/synth2.py` | 1 |
| `solution/code/synth3.py` | 1 |
| `solution/code/synth_hier.py` | 1 |
| `solution/code/table_index.py` | 1 |
| `solution/code/tables.py` | 1 |
| `solution/code/tallmodes.py` | 2 |
| `solution/code/tchoice.py` | 1 |
| `solution/code/test_tb.sh` | 3 |
| `solution/code/test_tile.sh` | 1 |
| `solution/code/tiedw.py` | 3 |
| `solution/code/tiltP2.py` | 2 |
| `solution/code/tiltP3.py` | 2 |
| `solution/code/tiltP3_reduce.py` | 2 |
| `solution/code/tilt_an.py` | 1 |
| `solution/code/tilt_fit2.py` | 1 |
| `solution/code/tilt_omega.py` | 1 |
| `solution/code/tilt_pow.py` | 1 |
| `solution/code/tilt_run.py` | 1 |
| `solution/code/tilt_run2.py` | 1 |
| `solution/code/tilt_slow.py` | 1 |
| `solution/code/tiltdata.py` | 2 |
| `solution/code/tiltresp.py` | 2 |
| `solution/code/topcheck.py` | 2 |
| `solution/code/tpchk.py` | 1 |
| `solution/code/tpfit.py` | 2 |
| `solution/code/tpratio.py` | 3 |
| `solution/code/tr2var.py` | 1 |
| `solution/code/tr3var.py` | 1 |
| `solution/code/transfer.py` | 1 |
| `solution/code/transfer2.py` | 1 |
| `solution/code/transfer3.py` | 1 |
| `solution/code/upd_L96.py` | 1 |
| `solution/code/val_ss.sh` | 1 |
| `solution/code/valcmp.py` | 3 |
| `solution/code/valtab.py` | 1 |
| `solution/code/vel.py` | 2 |
| `solution/code/vfit.py` | 1 |
| `solution/code/vjoint.py` | 1 |
| `solution/code/vratio.py` | 1 |
| `solution/code/vshift.py` | 6 |
| `solution/code/w2fit.py` | 1 |
| `solution/code/waitstage.sh` | 2 |
| `solution/code/wfree.py` | 1 |
| `solution/code/widthexp.py` | 3 |
| `solution/code/winscan.py` | 1 |
| `solution/code/wtab.py` | 2 |
| `solution/tables/INDEX.md` | 5 |
| `solution/tables/spec.txt` | 5 |

</details>

## Notes added

- `log.md`, `plan.md` and each file in `reviews/` begin with a short note added for the submission (a quoted paragraph that starts with "Note added for the submission").

## Files of the run that are not included

- `solution/`: the text sources from which the run built `solution.md`, `appendix.md`, `README.md` and `status.json` (`template.md`, `README_template.md`, `status_template.json`, `main/`, `part*.md`, `s*.md`, `statement*.md`, `t_*.md`), an earlier draft (`draft_d5.md`) and the run's file list `MANIFEST.txt`. So `solution/code/build_solution.py` cannot rebuild the texts from these materials; the numbers and tables that it fills in are in `solution/tables/`.
- `reviews/brief_*.md`: the briefs that the run gave its referees.
- the run's raw simulation output (time series, about 90 GB at the end of the run, in the run's folder `data/`), its literature copies, work folders of the reviews and test copies of the reproduction folder.

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `solution/code/requirements.txt` (pinned versions) and `solution/code/repro_fits.sh` (reproduction of the fits of the statement from a copy).
- `check_output.txt` (our re-run), `EDITS.md` (this file), `SHA256SUMS.txt`, `trace/`.
