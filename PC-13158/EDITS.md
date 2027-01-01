# Changes to the run's files

These materials are made from a copy of the run's files taken after the end of the run (2027-01-01 06:47 UTC). Every file from the run is unchanged except for the edits below (made by us, the submitter, with `build_pkg.py`; each marker occurs exactly once in the run's file). Where the removed text restates the instructions of the run or names a path of its container, it is described instead of quoted. `solution/solution.md`, `solution/tables.md` and `solution/history.md` are written by `solution/code/build_solution.py`; each edit of these files is also made in its source, so that `python3 build_solution.py` writes the shipped files again (checked in `check_output.txt`).

## Edits

### 1. `README.md`: same model
Why: the run's reviewers are AI agents of the same model as the author, not independent.

Before:

````
Last checks by fresh readers:
````

After:

````
Last checks by fresh-context AI reviews (separate agents of the same model as the author, Claude Opus 5.6; not independent human review):
````

### 2. `README.md`: claim order and range
Why: the answer states first the results that need the least input, and separates the points near the end point, where the test cannot show criticality.

Before:

````
**Answer.** Tested were 20 fugacities: 19 from ξ = 0.001, next to close packing, to ξ = 3.4, next to the end point, and ξ = 3.5, slightly beyond it. In the most precise analysis (level 3 of the table below) relation (B) holds at all of them within 0.7 of the quoted errors, the other three within 0.7.
````

After:

````
**Answer.** Tested were 20 fugacities: 16 from ξ = 0.001, next to close packing, to ξ = 2.6, where the data are evidence for (A)–(D); ξ = 3.0, 3.2 and 3.4, where they show no contradiction but cannot show that the points are critical (“Region near the end point” below); and ξ = 3.5, slightly beyond the end point that the fits give. With only the correction exponents as input (level 1 of the table below), x_t/4x_p agrees with 1 within its errors of 0.09–1.3 % for 0.1 ≤ ξ ≤ 1.8, without assuming equal dimensions of a level and its partner; without any fit, the ratio of the raw level–partner means extrapolates to 1 within 2·10⁻³ for 0.6 ≤ ξ ≤ 2.6 (“Without any fit” below). In the most precise analysis (level 3), which is conditional on the Ashkin–Teller form of the corrections, relation (B) holds at all 20 fugacities within 0.7 of the quoted errors, the other three within 0.7.
````

### 3. `README.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) two sentences that state the claim in terms of the targets of the run's instructions.

After:

````
**What is proved.** The identification along the whole segment is not established (see “Which part is open”). Proved
````

### 4. `README.md`: wording
Why: a phrase that repeats the wording of the run's instructions, rephrased.

Before: (not quoted) one sentence that repeats the wording of the run's instructions about the method.

After:

````
It uses neither the published corner-transfer-matrix results nor Monte Carlo.
````

### 5. `README.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) the same pointer in terms of the target of the run's instructions.

After:

````
(What stands in the way of a complete answer is stated in Section 10 of `solution/solution.md`, “Obstruction to a complete answer”.)
````

### 6. `README.md`: end point of the posing paper
Why: the end point estimated in the paper that posed the problem, added for comparison.

Before:

````
lie beyond the end point given in arXiv:2401.14830 (ξ ≈ 2.92), and the present data do not decide between the two locations.
````

After:

````
lie beyond the end point given in arXiv:2401.14830 (ξ ≈ 2.92). The estimate T* = 0.29(2) of the paper that posed the problem (arXiv:cond-mat/0607747) lies, by its own table of T(ξ) (T(4.0) = 0.2970), near ξ = 4, and the end point found here (T* = 0.3137(5)) lies just above its error range (0.27–0.31); the present data do not decide between these locations.
````

### 7. `README.md`: side result
Why: a side result of the run that is not part of the claim is marked as such.

Before:

````
the KT temperature from a level crossing without any fit, T = 0.6599, is the end of the line extrapolated from ξ > 0 (0.6599),
````

After:

````
the KT temperature from a level crossing without any fit, T = 0.6599, is the end of the line extrapolated from ξ > 0 (0.6599; note added in the preparation of this submission: this value of T_KT is not part of the claim; it disagrees with published values and was not examined for this submission),
````

### 8. `README.md`: same model
Why: the run's reviewers are AI agents of the same model as the author, not independent.

Before:

````
`solution/reviews/`: reports of the independent reviewers and responses.
````

After:

````
`solution/reviews/`: reports of fresh-context AI reviews by separate agents of the same model (Claude Opus 5.6; not independent human review), and the author's responses (index: `solution/reviews/README.md`).
````

### 9. `README.md`: files not included
Why: refers to files of the run that are not part of these materials (and names a path of its container).

Before: (not quoted) two lines on the run's log, plan and status file and on its other working directories (with the absolute path of the container working folder).

After:

````
- Not part of these materials: the run's log, plan and status file, its top-level `reviews/` folder (the task files given to the referees and the copies they reviewed) and its other working directories; `solution/` does not need them. The referees' sessions are in `trace/subagents/`.
````

### 10. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author, not independent.

Before:

````
(written by a fresh-context subagent that was given only the definitions, not the code or the values)
````

After:

````
(written by a fresh-context AI agent of the same model, Claude Opus 5.6, that was given only the definitions, not the code or the values)
````

### 11. `solution/code/texts.json`: same model (source of solution.md)
Why: the run's reviewers are AI agents of the same model as the author, not independent.

Before:

````
(written by a fresh-context subagent that was given only the definitions, not the code or the values)
````

After:

````
(written by a fresh-context AI agent of the same model, Claude Opus 5.6, that was given only the definitions, not the code or the values)
````

### 12. `solution/solution.md`: side result
Why: a side result of the run that is not part of the claim is marked as such.

Before:

````
*Direct calculation at ξ = 0.* The same matrices
````

After:

````
*Direct calculation at ξ = 0.* (Note added in the preparation of this submission: the value of T_KT found in this paragraph is not part of the claim; it disagrees with published values and was not examined for this submission.) The same matrices
````

### 13. `solution/code/build_solution.py`: side result (source of solution.md)
Why: a side result of the run that is not part of the claim is marked as such.

Before:

````
*Direct calculation at ξ = 0.* The same matrices
````

After:

````
*Direct calculation at ξ = 0.* (Note added in the preparation of this submission: the value of T_KT found in this paragraph is not part of the claim; it disagrees with published values and was not examined for this submission.) The same matrices
````

### 14. `solution/solution.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) a reference to a review by a label taken from the run's instructions.

After:

````
were added after the fourth review (`reviews/review_M2_3b.md`), at 18:57 UTC
````

### 15. `solution/code/solution.tmpl.md`: harness wording (source of solution.md)
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) a reference to a review by a label taken from the run's instructions.

After:

````
were added after the fourth review (`reviews/review_M2_3b.md`), at 18:57 UTC
````

### 16. `solution/solution.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) the heading and first sentence, in terms of the target of the run's instructions.

After:

````
**Obstruction to a complete answer.** A complete answer needs the identification along the whole segment.
````

### 17. `solution/code/solution.tmpl.md`: harness wording (source of solution.md)
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) the heading and first sentence, in terms of the target of the run's instructions.

After:

````
**Obstruction to a complete answer.** A complete answer needs the identification along the whole segment.
````

### 18. `solution/history.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) a reference to a review by a label taken from the run's instructions.

After:

````
15. *After the fourth review* (`reviews/review_M2_3b.md`)
````

### 19. `solution/code/history.tmpl.md`: harness wording (source of history.md)
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) a reference to a review by a label taken from the run's instructions.

After:

````
15. *After the fourth review* (`reviews/review_M2_3b.md`)
````

### 20. `solution/history.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
Until then I had believed that the vacuum family contains no such field with spin 0 or 4 (I had counted only products of Z₂-even chiral fields).
````

After:

````
Until then the author had assumed that the vacuum family contains no such field with spin 0 or 4 (only products of Z₂-even chiral fields had been counted).
````

### 21. `solution/code/history.tmpl.md`: first person (source of history.md)
Why: the author's account of its own work written in the third person.

Before:

````
Until then I had believed that the vacuum family contains no such field with spin 0 or 4 (I had counted only products of Z₂-even chiral fields).
````

After:

````
Until then the author had assumed that the vacuum family contains no such field with spin 0 or 4 (only products of Z₂-even chiral fields had been counted).
````

### 22. `solution/history.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
The error was found when I looked for the cause of an outlier
````

After:

````
The error was found when the author looked for the cause of an outlier
````

### 23. `solution/code/history.tmpl.md`: first person (source of history.md)
Why: the author's account of its own work written in the third person.

Before:

````
The error was found when I looked for the cause of an outlier
````

After:

````
The error was found when the author looked for the cause of an outlier
````

### 24. `solution/history.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
I found both when the γ²g² coefficients of different levels did not have the same residues.
````

After:

````
Both were found when the γ²g² coefficients of different levels did not have the same residues.
````

### 25. `solution/code/history.tmpl.md`: first person (source of history.md)
Why: the author's account of its own work written in the third person.

Before:

````
I found both when the γ²g² coefficients of different levels did not have the same residues.
````

After:

````
Both were found when the γ²g² coefficients of different levels did not have the same residues.
````

### 26. `solution/history.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
While the text was compared with the final numbers I computed the rise of χ² with (A)–(D) imposed for other prior widths
````

After:

````
While the text was compared with the final numbers, the author computed the rise of χ² with (A)–(D) imposed for other prior widths
````

### 27. `solution/code/history.tmpl.md`: first person (source of history.md)
Why: the author's account of its own work written in the third person.

Before:

````
While the text was compared with the final numbers I computed the rise of χ² with (A)–(D) imposed for other prior widths
````

After:

````
While the text was compared with the final numbers, the author computed the rise of χ² with (A)–(D) imposed for other prior widths
````

### 28. `solution/history.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
I had noticed the residue while looking for the origin
````

After:

````
The author had noticed the residue while looking for the origin
````

### 29. `solution/code/history.tmpl.md`: first person (source of history.md)
Why: the author's account of its own work written in the third person.

Before:

````
I had noticed the residue while looking for the origin
````

After:

````
The author had noticed the residue while looking for the origin
````

### 30. `solution/history.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
At the same time I looked for the origin of the rise of χ²
````

After:

````
At the same time the author looked for the origin of the rise of χ²
````

### 31. `solution/code/history.tmpl.md`: first person (source of history.md)
Why: the author's account of its own work written in the third person.

Before:

````
At the same time I looked for the origin of the rise of χ²
````

After:

````
At the same time the author looked for the origin of the rise of χ²
````

### 32. `solution/history.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
At the same time I looked at which additional term the data ask for.
````

After:

````
At the same time the author looked at which additional term the data ask for.
````

### 33. `solution/code/history.tmpl.md`: first person (source of history.md)
Why: the author's account of its own work written in the third person.

Before:

````
At the same time I looked at which additional term the data ask for.
````

After:

````
At the same time the author looked at which additional term the data ask for.
````

### 34. `solution/history.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
was wrong: I had written the finite combination
````

After:

````
was wrong: the author had written the finite combination
````

### 35. `solution/code/history.tmpl.md`: first person (source of history.md)
Why: the author's account of its own work written in the third person.

Before:

````
was wrong: I had written the finite combination
````

After:

````
was wrong: the author had written the finite combination
````

### 36. `solution/history.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
a failure of my own test)
````

After:

````
a failure of the author's own test)
````

### 37. `solution/code/history.tmpl.md`: first person (source of history.md)
Why: the author's account of its own work written in the third person.

Before:

````
a failure of my own test)
````

After:

````
a failure of the author's own test)
````

### 38. `solution/reviews/review_M2_1.md`: container path
Why: paths of the run's container or of its temporary folders replaced.

Before: (not quoted) the path of the referee's temporary scratch folder.

After:

````
Scratch files: a temporary folder (not included).
````

### 39. `solution/reviews/review_M2_1.md`: container path
Why: paths of the run's container or of its temporary folders replaced.

Before: (not quoted) the paths of two job lists in the run's temporary folder.

After:

````
read two job lists in a temporary folder, which are not included (these two scripts are not part of these materials either).
````

### 40. `solution/reviews/review_M2_2.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) the verdict, stated in terms of the run's instructions.

After:

````
- **Verdict: passed after the corrections listed below.**
````

### 41. `solution/reviews/review_M2_2.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) a sentence in terms of the run's instructions.

After:

````
x_t is one of the quantities under review.
````

### 42. `solution/reviews/review_M2_2.md`: container path
Why: paths of the run's container or of its temporary folders replaced.

Before: (not quoted) the path of the compiler cache in the container and a reference to the directories that the referee's brief allowed.

After:

````
wrote two entries to the compiler cache in the home directory, outside its working folder, because
````

### 43. `solution/reviews/review_M2_3.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) the verdict, stated in terms of the run's instructions.

After:

````
**Verdict: passed after the listed corrections.**
````

### 44. `solution/reviews/review_M2_3b.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) the verdict, stated in terms of the run's instructions.

After:

````
**Verdict: passed, claim type
````

### 45. `solution/reviews/response_M2_3.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) a sentence in terms of the run's instructions.

After:

````
The check passed the corrected version and left seven minor points.
````

### 46. `solution/reviews/review_M3.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) the verdict on the claim type, in terms of the run's instructions.

After:

````
is right: a complete answer is not reached, because
````

### 47. `solution/reviews/review_M3.md`: same model
Why: the run's reviewers are AI agents of the same model as the author, not independent.

Before:

````
# Independent review of report M3

````

After:

````
# Review M3

````

### 48. `solution/reviews/review_M3b.md`: harness wording
Why: wording about the instructions of the run (its targets and stages of work) replaced by neutral wording.

Before: (not quoted) the verdict on the claim type, in terms of the run's instructions.

After:

````
is right: a complete answer is not reached, because
````

### 49. `solution/solution.md`: side result
Why: a side result of the run that is not part of the claim is marked as such.

Before:

````
extrapolated from ξ > 0 (0.6599), and the theory
````

After:

````
extrapolated from ξ > 0 (0.6599; note added in the preparation of this submission: this value of T_KT is not part of the claim; it disagrees with published values and was not examined for this submission), and the theory
````

### 50. `solution/code/build_solution.py`: side result (source of solution.md)
Why: a side result of the run that is not part of the claim is marked as such.

Before:

````
extrapolated from ξ > 0 ({kt()['KTTC0']}), and the theory
````

After:

````
extrapolated from ξ > 0 ({kt()['KTTC0']}; note added in the preparation of this submission: this value of T_KT is not part of the claim; it disagrees with published values and was not examined for this submission), and the theory
````

## Paths in the referees' reports

In the files below every absolute path of the run's container working folder is replaced by the path relative to that folder (the folder itself, where it is named alone, by "the run folder"):

- `solution/reviews/coeff_check.md`: 1 place(s)
- `solution/reviews/response_M2_3.md`: 1 place(s)
- `solution/reviews/review_M2_1.md`: 3 place(s)
- `solution/reviews/review_M2_2.md`: 4 place(s)
- `solution/reviews/review_M2_3.md`: 2 place(s)
- `solution/reviews/review_M3.md`: 1 place(s)
- `solution/reviews/review_M3b1.md`: 1 place(s)
- `solution/reviews/review_M3d.md`: 2 place(s)
- `solution/reviews/review_M3e.md`: 1 place(s)
- `solution/reviews/review_M3h.md`: 1 place(s)
- `solution/reviews/scratch_coeff/result.md`: 1 place(s)

## Files left out

Not included from the run's `solution/` (sha256 of the run's file):

| file | bytes | sha256 | why |
|---|---|---|---|
| `solution/code/ana.py` | 1,946 | 3f0e5e10ca898af143f5b1bd462527a2a182029c395a493cdb7eda07edf4dee9 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/broad.py` | 1,259 | cdcf1424210c0a69de0b5c3d4b21cc632c78504f9f108ace06453824880fe0e1 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/broad2.py` | 2,059 | e6c9604e66bd2e182f39f1908607de6b78e890a24bd026167a3f7b00f037ea80 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/cfit.py` | 7,893 | 82adaeabff11b2680b8fb03c1c4bd9e0b4bce247cd10e4377c59d0e6760b8824 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/cpt_test.py` | 975 | e52dbf3a736d00cc79ccbfe34e54a582ec193e015d06c60f8bab902d4201fca5 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/ext1.py` | 1,664 | d48fa711a7141e0f2dcc9e9f7c5436eeac4a51927972aa9fe2ddc2a8a85f77b6 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/ext2.py` | 1,790 | 0be8082818f787c98fc5071db4a81ab7fa01872da8014bc5b797e5a59f58994e | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/ffit.py` | 10,247 | e41646a5a1eba45b688a240f750e47b2b902eff666d7c6117c74d025df1bf833 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/gfit.py` | 6,092 | 18b7d96b76a7a3a14fd09f259ea4b30d4573002f0babcc24c4af8a0f932def23 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/inject.py` | 1,562 | e60b7d1e83f3dcb953d732b0ce3c6fd2b22bf1d307b41b534b9a4b59840a8101 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/kflow.py` | 1,103 | bd1f693670c0aa79bd979ad396d1ecc2e61bcaa472dc02f0da58d4d109b67109 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/levels.py` | 1,855 | 95e974ad9e9452f18da7598a3a78dc82973badf08ee9191ad0f81038eada943b | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/package.sh` | 741 | db3ded47b4e7e80ddfb1eb2228eab2fa92d376efc4b7082574d3ab5014274efc | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/pflow.py` | 1,003 | 446f15863a64af72d17646dbc365db0171967d303af29e0c0d502d08a694a303 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/predict.py` | 2,959 | 84428581fdab63db957558e5471cbe4f4a2253d01905ab0bb8e1530aecee1c18 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/queue1.sh` | 1,053 | b2e5812589a12087b7fad82007aead716e5303448321ce09e024d6d7a4af34bd | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/record.py` | 3,861 | b1a47444c6313b6c16c442404fb66a02e7e17dec85b7e7285594c38cff54bc5a | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/run_mid.sh` | 331 | db5c1011e4c973b85cfe9913a6a60c94e49ca7eb049b2f1f3c24ade7f8652d48 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/run_small.sh` | 521 | 6e8c9df4e730abdb6704eb5a8a9651b2c1a0b614fd37431c98c1db4b265b5a77 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/signtest.py` | 932 | 3e33c1a74bb43d60d3b81eeb280550493158c5177c13f0257a562dca72262a9e | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/slopes.py` | 2,199 | adc1e2154e1bee45fb3ff5353316b00523f79258429ff36f162b09050a53c9b0 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/timing.py` | 602 | 60c016e35af33b4c72876ba70785dc17aec0edc8375495867e5a05aa9a7b268b | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/code/upstatus.py` | 462 | c5b7cf89a497c8a780f2766398432b68134bc0698a11bc493e5dc3aa423d8390 | legacy script of the first draft with hard-coded container paths; not used by any shipped program and not needed for any number |
| `solution/reviews/task_M3.md` | 4,598 | bdaea356bfd3ea91c4ea43bf745c097597c4c654afaf17727ff4038a6838b6eb | task file given to a referee; it restates the instructions of the run |
| `solution/reviews/task_M3b.md` | 4,393 | 546c47a0dc2c68d175030b7cb012c2695ac7f144bda07f4b06684cd261ff6c52 | task file given to a referee; it restates the instructions of the run |
| `solution/reviews/task_M3b1.md` | 4,662 | 1263ebe274060fe85f3086638a0fe76c1ff66acfbbacf79d2f33dd5a5390ba14 | task file given to a referee; it restates the instructions of the run |
| `solution/reviews/task_M3c.md` | 3,894 | 4d39e47f9ea26062fc5a7b13ab3410377cb0d5b0a12b15784471b3f14ad4ef7e | task file given to a referee; it restates the instructions of the run |
| `solution/reviews/task_M3d.md` | 3,973 | 6fa77863e86ce933584f4a0699526996e278c4a848759c434ab163508dae849d | task file given to a referee; it restates the instructions of the run |
| `solution/reviews/task_M3e.md` | 4,178 | 81154242262a4a38364558fc1d122029ef3a00172ae4f4baee640332fe06c6b5 | task file given to a referee; it restates the instructions of the run |
| `solution/reviews/task_M3f.md` | 3,537 | 0b431b3644c8a7f1a62e1b10da320cd6f9eecede520ce2922eeefb02b7274dd1 | task file given to a referee; it restates the instructions of the run |
| `solution/reviews/task_M3g.md` | 4,016 | 2613cb1071dcfdf6b64277d5a728d3848a10cd4a770760b129bdc9b8839bf6b6 | task file given to a referee; it restates the instructions of the run |
| `solution/reviews/task_M3h.md` | 1,799 | dc46cf112f1292295fef0ee7c8409485602ab5b5893a33a9218df00fbe49a100 | task file given to a referee; it restates the instructions of the run |
| `solution/reviews/task_coeff.md` | 4,318 | 037b02a85c85912f83fc52448fbe05fd9eb33b35ef8db3a667084905a074e428 | task file given to a referee; it restates the instructions of the run |

Not included at all: the run's top-level `reviews/` (the frozen copies given to the referees, their working folders and the task files), `log.md`, `plan.md`, `status.json` and its other working directories. What the run wrote to them is in the session record in `trace/`.

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `solution/code/requirements.txt`: pinned versions of the Python packages used by the re-run.
- `solution/reviews/README.md`: index of the referees' reports.
- `check_output.txt`: our re-run; `EDITS.md` (this file); `SHA256SUMS.txt`; `trace/`.
