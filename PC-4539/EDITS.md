# Changes to the run's files

These materials are made from a copy of the run's files taken after the end of the run. Every file from the run is unchanged except for the edits below (made by us, the submitter, with `build_pkg.py`; each replaced text occurs exactly once in the run's file). Where the removed text repeats the wording of the instructions given to the run, names a file of the run's internal reports or names a source that is no longer cited, it is described instead of quoted. Notes that we added are marked "Note added in the preparation of this submission".

## Edits

### 1. `README.md`: wording of the question
Why: the question is put in the words of the public problem statement.

Before: (not quoted) the same sentence, with the answer quoted in the words of the instructions given to the run.

After:

````
the evidence is that the line of transitions continues to all T.
````

### 2. `README.md`: proof status
Why: the proof status states that the kernel constants of Lemma K are evaluated in double precision (not interval arithmetic), with error bounds for L ≥ 257 from sampled maxima, and that two inequalities of the mean-field proof are certified with interval arithmetic.

Before:

````
1. **Proved: a singularity at every temperature.** For every T > 0
````

After:

````
1. **Proved (kernel constants evaluated in double precision; error bounds for L ≥ 257 from sampled maxima): a singularity at every temperature.** For every T > 0
````

### 3. `README.md`: guide dependence
Why: the size of the guide-dependent systematic error of k at the largest sizes is stated.

Before:

````
Scalar model: no decrease of the jump with L is seen.
````

After:

````
Scalar model: no decrease of the jump with L is seen within ~10 % (guide-dependent at L ≥ 32).
````

### 4. `README.md`: wording of the question
Why: the question is put in the words of the public problem statement.

Before: (not quoted) the heading named the question with the word that the instructions given to the run use for it.

After:

````
## Which part of the question

````

### 5. `README.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
(§5.10); independent programs written by reviewers.
````

After:

````
(§5.10); programs written separately by the internal AI reviewers (fresh-context sessions of the same model as the author, not independent).
````

### 6. `README.md`: files not included
Why: names files of the run that are not part of these materials.

Before:

````
* `reviews/`: internal reviews by AI agents with a fresh context. `log.md`: work log. `plan.md`: steps, failed routes, obstructions. `refs/`: opened sources and novelty searches.
````

After:

````
* Not included in these materials: the internal reviews by AI agents of the same model with a fresh context, the work log, the plan and the downloaded sources (see the header above).
````

### 7. `README.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
lists program and data for every table and figure; `log.md` lists the runs.
````

After:

````
lists program and data for every table and figure (the run's work log, which also lists the runs, is not included).
````

### 8. `README.md`: sources
Why: only sources that were opened are named.

Before: (not quoted) the same list, followed by one more source of which only the bibliographic record had been opened.

After:

````
all at https://arxiv.org/abs/<number>.
````

### 9. `README.md`: proof status
Why: the proof status states that the kernel constants of Lemma K are evaluated in double precision (not interval arithmetic), with error bounds for L ≥ 257 from sampled maxima, and that two inequalities of the mean-field proof are certified with interval arithmetic.

Before:

````
evaluated in double precision with explicit error bounds, not interval arithmetic
````

After:

````
evaluated in double precision, with error bounds for L ≥ 257 whose box maxima are sampled, not interval arithmetic
````

### 10. `README.md`: same model; late correction
Why: the run's reviewers are AI agents of the same model as the author, not independent; and the tensorial values at T ≥ 0.5 were corrected in the last hour of the run and not reviewed again after the final wording.

Before:

````
which a comparison with an independent program showed; the values above are the corrected ones (`solution/solution.md` §6.3).
````

After:

````
which a comparison with a program written separately by an internal AI reviewer (same model) showed; the values above are the corrected ones, obtained in the last hour of the run and not reviewed again after the final wording (`solution/solution.md` §6.3).
````

### 11. `solution/solution.md`: wording of the question
Why: the question is put in the words of the public problem statement.

Before: (not quoted) the same question in words that repeat the wording of the instructions given to the run.

After:

````
that ends at a critical point at a finite temperature T_c, as in softened
````

### 12. `solution/solution.md`: wording of the question
Why: the question is put in the words of the public problem statement.

Before: (not quoted) the same sentence, with the answer quoted in the words of the instructions given to the run.

After:

````
The evidence is that the line continues to all T. It consists
````

### 13. `solution/solution.md`: upper values
Why: at T = 0.015 and 0.02 the values of s* are upper values, as §5.1 says.

Before:

````
(`code/summary_table.py`; T ≤ 0.05: s* = r₀/k(0), §5.1;
````

After:

````
(`code/summary_table.py`; T ≤ 0.05: s* = r₀/k(0), §5.1; at T = 0.015 and 0.02 the scalar values of s* are upper values, because k(0) still grows from L = 32 to 64 (§5.1);
````

### 14. `solution/solution.md`: proof status
Why: the proof status states that the kernel constants of Lemma K are evaluated in double precision (not interval arithmetic), with error bounds for L ≥ 257 from sampled maxima, and that two inequalities of the mean-field proof are certified with interval arithmetic.

Before:

````
Tensorial: for every finite N, uniformly in N with a cap. | proved |
````

After:

````
Tensorial: for every finite N, uniformly in N with a cap. | proved (kernel constants evaluated in double precision; error bounds for L ≥ 257 from sampled maxima) |
````

### 15. `solution/solution.md`: proof status
Why: the proof status states that the kernel constants of Lemma K are evaluated in double precision (not interval arithmetic), with error bounds for L ≥ 257 from sampled maxima, and that two inequalities of the mean-field proof are certified with interval arithmetic.

Before:

````
T₀(L) is extremely small and tends to 0 for L → ∞. | proved |
````

After:

````
T₀(L) is extremely small and tends to 0 for L → ∞. | proved (kernel constants as in the first row) |
````

### 16. `solution/solution.md`: proof status
Why: the proof status states that the kernel constants of Lemma K are evaluated in double precision (not interval arithmetic), with error bounds for L ≥ 257 from sampled maxima, and that two inequalities of the mean-field proof are certified with interval arithmetic.

Before:

````
bounded stress; N → ∞ before t → ∞). | proved, computer-assisted |
````

After:

````
bounded stress; N → ∞ before t → ∞). | proved; two inequalities certified with interval arithmetic (python-flint) |
````

### 17. `solution/solution.md`: same model; files not included
Why: the run's reviewers are AI agents of the same model as the author, not independent; and the text names files of the run that are not part of these materials.

Before:

````
"Reviewer 1" to "Reviewer 17" are internal checks: runs of an AI agent with a fresh context that got only the written files and looked for errors, in part with own programs (reports in `reviews/`). No external person has checked this text.
````

After:

````
"Reviewer 1" to "Reviewer 18" (and "Reviewer 15b") are internal checks: runs of an AI agent of the same model as the author, with a fresh context (not independent reviewers), that got only the written files and looked for errors, in part with own programs (reports not included). Only AI agents have checked these proofs; no human has read them.
````

### 18. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
Reviewer 1 confirmed the ranking of (a), (b), (c) with an independent program.
````

After:

````
Reviewer 1 confirmed the ranking of (a), (b), (c) with a separately written program.
````

### 19. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
Details, independent checks and a remark on finite sets of orientations: Appendix A.3.
````

After:

````
Details, further checks and a remark on finite sets of orientations: Appendix A.3.
````

### 20. `solution/solution.md`: guide dependence
Why: the size of the guide-dependent systematic error of k at the largest sizes is stated.

Before:

````
with statistical errors of 0.004–0.016.
````

After:

````
with statistical errors of 0.004–0.016. (Note added in the preparation of this submission: at L = 48 the guide matters more. Neighbouring guide exponents change T k/r₀ by 1–34 % of the quoted value, while log ρ̃, by which the exponent is chosen, changes by at most 0.04 (Appendix E.5, second table); so the slight growth of k with L, i.e. the negative x, is within the systematic error of k and is not evidence for a growing jump.)
````

### 21. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
* *Independent checks.* Two reviewers wrote own programs from the text.
````

After:

````
* *Checks with separately written programs.* Two internal AI reviewers (same model, fresh context; not independent) wrote own programs from the text.
````

### 22. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before: (not quoted) a path of the report of reviewer 3.

After:

````
(internal AI check, not included)
````

### 23. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before: (not quoted) a path of the report of reviewer 6.

After:

````
(L = 8; internal AI check, not included)
````

### 24. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
and checks against brute force and against an independent program are in Appendix E.1.
````

After:

````
and checks against brute force and against a separately written program of an internal AI reviewer are in Appendix E.1.
````

### 25. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
An independent program (reviewer 3, who proposed this formulation)
````

After:

````
A separately written program (internal AI reviewer 3, who proposed this formulation)
````

### 26. `solution/solution.md`: same model; file not included
Why: the run's reviewers are AI agents of the same model as the author, not independent; and the text refers to a file of the run that is not part of these materials.

Before: (not quoted) "with an independent one" and a path of the report of reviewer 10.

After:

````
and the certificate with a separately written one (internal AI check, not included).
````

### 27. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
(`log.md`)
````

After:

````
(the run's work log, not included)
````

### 28. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
**Check by an independent program.** A reviewer who was given only
````

After:

````
**Check by a separately written program.** An internal AI reviewer (a fresh-context session of the same model, not independent) who was given only
````

### 29. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before: (not quoted) a path of the report of reviewer 15b.

After:

````
(internal AI check, not included; comparison:
````

### 30. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
| L | T | log ρ̃(0⁺): this work | independent | T k(s*⁻)/r₀: this work | independent | largest M: this work / independent |
````

After:

````
| L | T | log ρ̃(0⁺): this work | separate program | T k(s*⁻)/r₀: this work | separate program | largest M: this work / separate program |
````

### 31. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
the independent value is larger at four of the five points
````

After:

````
the value of the separately written program is larger at four of the five points
````

### 32. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
We ran the independent program ourselves at L = 12, 16 and 24
````

After:

````
We ran the separately written program ourselves at L = 12, 16 and 24
````

### 33. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
Our own program gives the same as the independent one when
````

After:

````
Our own program gives the same as the separately written one when
````

### 34. `solution/solution.md`: late correction
Why: the tensorial values at T ≥ 0.5 were corrected in the last hour of the run and not reviewed again after the final wording.

Before:

````
* These values replace those of the tables above at T ≥ 0.5; the summary (§0) contains them.
````

After:

````
* These values replace those of the tables above at T ≥ 0.5; the summary (§0) contains them. (Note added in the preparation of this submission: these corrected values were obtained in the last hour of the run; the internal AI reviewer 18 checked the correction, but this section was not reviewed again after its final wording.)
````

### 35. `solution/solution.md`: wording of the question
Why: the question is put in the words of the public problem statement.

Before: (not quoted) the same description of the source in words that repeat the wording of the instructions given to the run.

After:

````
and finite-size scaling around its T = 0 critical point
````

### 36. `solution/solution.md`: sources
Why: only sources that were opened are named.

Before: (not quoted) the same item, which also named a source of which only the bibliographic record had been opened, and said "transitions in atomistic models".

After:

````
* **arXiv:1603.06892 (Turci, Royall, Speck)**: an active/inactive transition in an atomistic model.
````

### 37. `solution/solution.md`: files not included
Why: names files of the run that are not part of these materials.

Before:

````
(2026-12-31, repeated 2027-01-01; `refs/novelty.txt` … `refs/novelty4.txt`; arXiv phrase searches;
````

After:

````
(2026-12-31, repeated 2027-01-01; the run's search notes are not included; arXiv phrase searches;
````

### 38. `solution/solution.md`: proof status
Why: the proof status states that the kernel constants of Lemma K are evaluated in double precision (not interval arithmetic), with error bounds for L ≥ 257 from sampled maxima, and that two inequalities of the mean-field proof are certified with interval arithmetic.

Before:

````
1. *Scalar model, every T > 0.* k_N = 0
````

After:

````
1. *Scalar model, every T > 0* (kernel constants evaluated in double precision; error bounds for L ≥ 257 from sampled maxima). k_N = 0
````

### 39. `solution/solution.md`: wording of the question
Why: the question is put in the words of the public problem statement.

Before: (not quoted) the same sentence, with the answer quoted in the words of the instructions given to the run.

After:

````
No critical point at finite temperature is found; the evidence is that the line continues to all T, with the line
````

### 40. `solution/solution.md`: numerical
Why: the answer is marked as numerical.

Before:

````
running from (T,s) = (0,0) to T = ∞. Statements 1–3 of §0
````

After:

````
running from (T,s) = (0,0) to T = ∞ (numerical, at the sizes studied). Statements 1–3 of §0
````

### 41. `solution/solution.md`: sources
Why: only sources that were opened are named.

Before: (not quoted) the same note, which also named the status of reference 22 and the paths of the run's search notes.

After:

````
For [1]–[13] the full text was opened, for [14]–[21] the abstract. The titles and abstracts read in the novelty search are listed in the run's search notes, which are not included.
````

### 42. `solution/solution.md`: sources
Why: only sources that were opened are named.

Before: (not quoted) reference 22, of which only the bibliographic record had been opened.

After:

````

````

### 43. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
Reviewer 11 recomputed everything with independent code:
````

After:

````
Reviewer 11 recomputed everything with separately written code:
````

### 44. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before: (not quoted) a path of the report of reviewer 11.

After:

````
(internal AI check, not included)
````

### 45. `solution/solution.md`: same model; file not included
Why: the run's reviewers are AI agents of the same model as the author, not independent; and the text refers to a file of the run that is not part of these materials.

Before: (not quoted) "with an independent program" and a path of a program of reviewer 1.

After:

````
with a separately written program (internal AI check, not included).
````

### 46. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
because independent programs and earlier versions of our data agree only to this accuracy
````

After:

````
because separately written programs and earlier versions of our data agree only to this accuracy
````

### 47. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
*Independent program*: reviewer 8 found with an own program
````

After:

````
*Separately written program*: reviewer 8 found with an own program
````

### 48. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before: (not quoted) a path of the report of reviewer 8.

After:

````
(internal AI check, not included)
````

### 49. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
| T | L | (α₁, α₂), M: log ρ̃, T k(s*⁻)/r₀; our program | the same, independent program |
````

After:

````
| T | L | (α₁, α₂), M: log ρ̃, T k(s*⁻)/r₀; our program | the same, separately written program |
````

### 50. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
independent program: `independent/` (`popf.c`
````

After:

````
separately written program (internal AI reviewer 15b): `independent/` (`popf.c`
````

### 51. `solution/code/localised_slope.py`: file not included
Why: refers to a file of the run that is not part of these materials.

Before: (not quoted) "argument of the third reviewer" with a path of its report.

After:

````
(argument of an internal AI reviewer, the third; its report is not included).
````

### 52. `solution/code/validate_s0.py`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
(vector figure digitised with work/dig_tau.py;
````

After:

````
(vector figure digitised with a script of the run's working folder, not included;
````

### 53. `solution/code/make_tables.py`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
against those of an independent program (review 15b, data/independent_tensor.json)
````

After:

````
against those of a separately written program (internal AI reviewer 15b, data/independent_tensor.json)
````

### 54. `solution/code/make_tables.py`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
print('| L | T | log ρ̃(0⁺): this work | independent | T k(s*⁻)/r₀: this work | independent | largest M: this work / independent |')
````

After:

````
print('| L | T | log ρ̃(0⁺): this work | separate program | T k(s*⁻)/r₀: this work | separate program | largest M: this work / separate program |')
````

### 55. `solution/code/make_tables.py`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
runs of the independent program (independent_tensor_large.json)
````

After:

````
runs of the separately written program (independent_tensor_large.json)
````

### 56. `solution/code/make_tables.py`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
; our program | the same, independent program |')
````

After:

````
; our program | the same, separately written program |')
````

### 57. `solution/code/all_tables.sh`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
t "6.3, independent program"      
````

After:

````
t "6.3, separately written program"
````

### 58. `solution/code/build.sh`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
# independent program of review 15b for the tensorial model
````

After:

````
# separately written program of the internal AI reviewer 15b for the tensorial model
````

### 59. `solution/code/independent/analyse.py`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
"""Independent program for the tensorial model at e = 0
````

After:

````
"""Separately written program (internal AI reviewer 15b) for the tensorial model at e = 0
````

### 60. `solution/code/independent/popf.c`: same model
Why: the run's reviewers are AI agents of the same model as the author (fresh context), not independent; their programs are described as written separately, not as independent.

Before:

````
tensorial elastoplastic model (independent check).
````

After:

````
tensorial elastoplastic model (separately written check program of an internal AI reviewer).
````

### 61. `solution/data/independent_tensor.json`: same model; file not included
Why: the run's reviewers are AI agents of the same model as the author, not independent; and the text refers to a file of the run that is not part of these materials.

Before: (not quoted) a path of the report of reviewer 15b and "independent program of a reviewer".

After:

````
"source": "internal AI check (report not included), table 1: separately written program of an internal AI reviewer (same model) who was given only
````

### 62. `solution/solution.md`: wording of the question
Why: the question is put in the words of the public problem statement.

Before: (not quoted) the heading named the mean-field version with words that the instructions given to the run use.

After:

````
### 5.8 A solvable mean-field version

````

## Files left out

Not included from `solution/code/`: the 12 prebuilt shared libraries, which `build.sh` rebuilds from the C sources (sha256 of the run's files):

| file | bytes | sha256 |
|---|---|---|
| `solution/code/libepm.so` | 150,776 | a50495f0df1174708894f3313deeb6828a0308cbdbb397fe8dde21817e8b059c |
| `solution/code/libguide2.so` | 278,704 | 7821c2985d45e6d7c619bf4267e400434e84139af5fe724bfb199a989ad042c5 |
| `solution/code/libguide2_p14.so` | 272,120 | 4c5f72d40497269244fc090f625de771b8ea36dbadf95ddc6fe6c92ef33b280e |
| `solution/code/libguide2_rw.so` | 283,944 | b1f9668e735821bb9a91cdf810a00343560a6af4ef65d7fb2d418fba814ad382 |
| `solution/code/libguide2_two.so` | 295,672 | afb0fe8303e361be2a6892314686926a87521b8d90cee7ec37ab9c1ab8349722 |
| `solution/code/libloc.so` | 174,328 | 50a15df4cbb168fd1b06041461f2c4ba727c091b35e584e32296ac4f805809c6 |
| `solution/code/libloct.so` | 327,488 | 22465311069e8ec6c3376dbd805470020484ed1838eb36abc438a08ad90fc65f |
| `solution/code/libmf.so` | 180,328 | acb28d1103df6c986c941d8a441630d5e65fc1984583cfdb4b003a9a82f0c7e6 |
| `solution/code/libmfloc.so` | 202,992 | 0fcc90e2b7f5e20bb0c729334b288997585669d21d6cf39a408c546bcca33672 |
| `solution/code/libtens.so` | 289,392 | bb1a6d1c1b17cb86f6a7038c1fc83f5734c26c1cc979c793b4fca61665a56efd |
| `solution/code/libtens2.so` | 330,016 | c7fad35ec6ee2088dcf442f7e10a2bad93500e748fb6e8225ff86627fa059372 |
| `solution/code/libtens3.so` | 456,288 | 332e58699f6f0163ea7c1a34a4e6d7c367e68c378f843d165458c883de0576e4 |

Not included at all: the run's working folder (`work/`), its internal review reports (`reviews/`, by fresh-context AI agents of the same model) and their working folders, its downloaded sources (`refs/`), `task.md` (the public problem statement), `status.json`, `log.md` and `plan.md`. What the run wrote to them is in the session records in `trace/`.

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `solution/code/requirements.txt`: pinned versions of the Python packages (the versions the run installed).
- `check_output.txt`: our re-run; `EDITS.md` (this file); `SHA256SUMS.txt`; `trace/`.
