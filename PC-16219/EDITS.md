# Changes to the run's files

These materials are made from a copy of the run's files taken after the end of the run (frozen on 2027-01-01 at 07:42 UTC; the run ended at 07:33 UTC). Every file from the run is unchanged except for the edits below (made by us, the submitter, with a script; each marker occurs exactly once in the run's file), the record `solution/lean/CHECKS.txt`, which is replaced by the record of our rebuild, and the three PDF files, which are typeset again from the edited Markdown files with the run's `solution/code/make_pdf.py`. Where the removed text is an AI-only label, wording about the instructions or the environment of the run, or a reference to a work known here only from other works, it is described instead of quoted.

## Edits

### 1. `README.md`: AI-only label
Why: a sentence that labels the work as checked only by AI agents is removed (rule for full solutions); how the work was produced is stated once, in our header.

Before: (not quoted) three sentences that label the work as written and checked only by AI agents of one model.

After:

````
What supports the proof:
````

### 2. `README.md`: same model
Why: the run's reviewers are subagents of the same model as the author, not independent.

Before:

````
- **Complete readings** by agents with fresh context, who saw only the written files,
````

After:

````
- **Complete readings** by agents with fresh context (subagents of the same model as the author, not independent), who saw only the written files,
````

### 3. `README.md`: first person
Why: the author's account of its own work written in the third person.

Before: (not quoted) a first-person phrase of the author about who read the second proofs of the supplements.

After:

````
but most of it has been read only by the author, and only quickly.
````

### 4. `README.md`: supplements
Why: the supplements are additional material; a statement that rests on them is marked.

Before:

````
So in Luk–Oh's dichotomy theorem blow-up at infinity never occurs.
````

After:

````
So, by the two supplements, in Luk–Oh's dichotomy theorem blow-up at infinity never occurs.
````

### 5. `README.md`: credit
Why: credit for earlier work (fix 1 of our review).

Before:

````
There are also smooth, asymptotically flat Cauchy data on R³ with compactly supported scalar field that develop into a naked singularity.
````

After:

````
There are also smooth, asymptotically flat Cauchy data on R³ with compactly supported scalar field that develop into a naked singularity. Such data were found before only with computer assistance and near Choptuik's solution (#8444; Neko2333OWO, https://doi.org/10.5281/zenodo.24226610; Tunguz, https://doi.org/10.83249/cmmy-xs58, for one family of Cauchy data). Here they arise for every profile Φ and at the threshold of every family with uniform decay, by an argument without computer assistance.
````

### 6. `README.md`: same model
Why: the run's reviewers are subagents of the same model as the author, not independent.

Before:

````
Agents with fresh context compared the theorems with the text
````

After:

````
Agents with fresh context (subagents of the same model as the author) compared the theorems with the text
````

### 7. `README.md`: same model
Why: the run's reviewers are subagents of the same model as the author, not independent.

Before: (not quoted) a pointer to part 5 of `reviews/README.md`, worded as if the reviews were independent.

After:

````
`reviews/README.md`, part 5, lists what each reviewer could see).
````

### 8. `README.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before:

````
`reviews/review17_final_cold_reading.md`, section 2.16, lists seven attempts
````

After:

````
Review 17 (`reviews/review17_final_cold_reading.md` of the run; the report is not part of these materials, the referee's session is in `trace/subagents/`), section 2.16, lists seven attempts
````

### 9. `README.md`: Lean record
Why: the Lean build was repeated for the submission from official sources; its record replaces the run's record.

Before:

````
| `solution/lean/CHECKS.txt` | outputs of the build, of nanoda and of leanchecker |
````

After:

````
| `solution/lean/CHECKS.txt` | record of the submitter's rebuild from official sources: build, axioms, nanoda and leanchecker (it replaces the run's record) |
````

### 10. `README.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before: (not quoted) the ten rows of the files table for the scripts of the run that are not part of these materials (the checks of the two supplements and the numerical evolutions).

After:

````
| `solution/code/make_pdf.py` | makes the PDF files from the Markdown files |
| `solution/code/requirements.txt` | pinned versions of the Python packages (added by the submitter) |
| `solution/code/output/` | saved output of the nine scripts above (the run's outputs) |
| `reviews/README.md` | record of all reviews: coverage, outcome, changes since the last complete readings (the reports themselves are not part of these materials; the session of each referee is in `trace/subagents/`) |
````

### 11. `README.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before:

````
`code/` is the working directory: the same scripts, the literature searches, helpers, and scripts of earlier routes that the proof does not need. `sources/` holds the papers that were opened (LaTeX source or text), against which quotations and theorem numbers were checked. `scratch/` holds drafts, raw outputs, the files of statements for the blind tests, and the referees' own check scripts. The proof needs none of these folders.
````

After:

````
Not part of these materials: the run's working folders (`code/`, with copies of the scripts, the literature searches and helpers; `sources/`, the papers that were opened, as LaTeX source or text; `scratch/`, with drafts, raw outputs, the files of statements for the blind tests and the referees' own check scripts), its review reports with the versions of the texts and the differences between them, the ten other scripts of `solution/code/` with their outputs (the checks of the supplements and the numerical evolutions), and its `log.md`, `plan.md` and `status.json`. The proof needs none of them.
````

### 12. `README.md`: reproduction
Why: reproduction commands for the files that are part of these materials, with pinned versions.

Before:

````
```
pip install --user sympy mpmath numpy numba
cd solution
for s in check_solution_identities check_constants check_section6 check_direct_decay check_persistence check_curvature check_centre_identities check_cauchy_family check_cauchy_local check_finite_variation check_bv; do
  python3 code/$s.py               # each ends with ALL OK, or returns an error code
done
python3 code/evolve_checks.py 0.0515 2000        # also try 0.01 0.03 0.045 0.05 and N=1000
python3 code/check_lemma3_energy.py 0.05 1000
python3 code/check_slow_tail.py 6000
python3 code/check_antitrapped.py
python3 code/evolve_small_variation.py 0.003 4000 bumps    # also N=2000, and 0.2 2000 bumps, 0.1 2000 steps
python3 code/check_log_tail.py 4000
python3 code/near_critical.py 0.0016 4
python3 code/near_critical.py 0.0008 4
python3 code/threshold_families.py 8 0.002
```
````

After:

````
```
cd solution
python3 -m venv venv && venv/bin/pip install -r code/requirements.txt
for s in check_solution_identities check_constants check_section6 check_direct_decay check_persistence check_curvature check_centre_identities check_cauchy_family check_cauchy_local; do
  venv/bin/python -I code/$s.py    # each ends with ALL OK, or returns an error code
done
```
````

### 13. `README.md`: reproduction
Why: reproduction commands for the files that are part of these materials, with pinned versions.

Before:

````
git clone --depth 1 --branch v4.37.1 https://github.com/leanprover-community/mathlib4
cd lean
LEAN_NUM_THREADS=8 lake build     # compiles what it needs of Mathlib first;
````

After:

````
git clone --depth 1 --branch v4.37.1 https://github.com/leanprover-community/mathlib4
(cd mathlib4 && lake exe cache get)   # compiled files of Mathlib (optional; about 7 minutes)
cd lean
LEAN_NUM_THREADS=8 lake build     # without the cache it compiles what it needs of Mathlib first;
````

### 14. `README.md`: reproduction
Why: reproduction commands for the files that are part of these materials, with pinned versions.

Before:

````
`python3 code/assemble_solution_code.py --run` in the main directory copies the scripts from `code/` to `solution/code/`, runs all 28 jobs, six at a time, and overwrites the saved outputs (one to two minutes on 16 CPUs). Five of the scripts start 4 to 8 worker processes each; for `near_critical.py` and `threshold_families.py` this number is an argument (4 and 8 in the commands above). The PDF files are made in `solution/` with `pip install --user typst markdown-it-py` and `python3 code/make_pdf.py solution.md solution.pdf`. Tested with Python 3.12, sympy 1.14.0, mpmath 1.3.0, numpy 2.2.6, numba 0.61.2, typst 0.15.2 and markdown-it-py 4.4.0.
````

After:

````
The saved outputs of the nine scripts are in `solution/code/output/`; the submitter's re-run from an empty copy is `check_output.txt` of these materials. The PDF files are made in `solution/` with `pip install typst==0.15.2 markdown-it-py==4.4.0` and `python3 code/make_pdf.py solution.md solution.pdf` (the same for the two supplements). Tested with Python 3.12, sympy 1.14.0, mpmath 1.3.0, numpy 2.2.6, typst 0.15.2 and markdown-it-py 4.4.0.
````

### 15. `README.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before:

````
The first eleven scripts check algebra, exponents and constants of the proof (the last one also computes some examples). `check_lemma3_energy.py`, `check_slow_tail.py`, `check_antitrapped.py` and `check_log_tail.py` also end with a verdict and an error code; the other evolutions print numbers. The evolutions test identities, the barrier, the bounds of Proposition 12, the behaviour that Theorem E predicts, and the picture of the naked singularity in Theorem A (b). The constants in Proposition 4 are far outside any numerical range, so the evolutions are no evidence for it.
````

After:

````
The nine scripts check algebra, exponents and constants of the proof. The run also tested identities, the barrier, the bounds of Proposition 12, the behaviour that Theorem E predicts and the picture of the naked singularity in Theorem A (b) on numerical evolutions; these scripts and their outputs are not part of these materials, and the two results below are numerical, not proved. The constants in Proposition 4 are far outside any numerical range, so the evolutions are no evidence for it.
````

### 16. `README.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before:

````
## Sources (all opened, unless stated otherwise)
````

After:

````
## Sources (all opened; of two of them only the abstract, as marked)
````

### 17. `README.md`: harness wording
Why: wording about the instructions, tools or environment of the run removed or replaced by neutral wording.

Before: (not quoted) the literature date, named by the file of the problem statement in the run.

After:

````
dated 2026-12-20, after the literature date of the problem page, 2026-12-18)
````

### 18. `README.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before: (not quoted) the Sources entry for Choquet-Bruhat and Geroch (1969), of which only the abstract had been read; the work is now named only as the source of Kommemi's Proposition 2.1.

After: (removed)

### 19. `README.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before:

````
https://arxiv.org/abs/2412.09540 (**abstract only**: exterior regions;
````

After:

````
https://arxiv.org/abs/2412.09540 (abstract: exterior regions;
````

### 20. `README.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before:

````
https://arxiv.org/abs/1203.3766 (**abstract only**: computer-assisted existence
````

After:

````
https://arxiv.org/abs/1203.3766 (abstract: computer-assisted existence
````

### 21. `README.md`: credit
Why: credit for earlier work (fix 1 of our review).

Before: (not quoted) the Sources entry for two papers of Christodoulou (1993, 1994), known here only as cited in opened works; replaced by the entries for the three related works.

After:

````
- Neko2333OWO, *The exterior of the Choptuik spacetime and a characteristic completion*, Zenodo, https://doi.org/10.5281/zenodo.24226610 (Theorem B: with computer assistance, a naked singularity from one smooth characteristic datum near Choptuik's solution; credited in section 10 of the solution)
- Tunguz, *A spherical threshold for scalar collapse and the final Bondi mass. A computer-assisted proof in four stages*, alphaXiv, https://doi.org/10.83249/cmmy-xs58 (Theorem 1.1 and Proposition 6.4: with computer assistance, one asymptotically flat family of Cauchy data whose critical member has unbounded central curvature; Theorem S5.1.1: a one-cone dispersion criterion of the same kind as Lemma 7; credited in section 10 of the solution)
- Physics Commons #8444 (PC-981), https://github.com/OpenRSI-Foundation/physics-commons/issues/8444 (Theorem 6(c) and Corollary 8: with computer assistance, naked singularities on the threshold hypersurface near Choptuik's solution; an earlier submission of ours, not used here)
````

### 22. `README.md`: AI-only label
Why: a sentence that labels the work as checked only by AI agents is removed (rule for full solutions); how the work was produced is stated once, in our header.

Before: (not quoted) a sentence that labels the Lean definitions as checked by AI agents only.

After:

````
That these definitions describe the problem correctly was checked by fresh-context reviews by agents that had not written the part they checked (subagents of the same model as the author; `reviews/README.md`, part 5).
````

### 23. `README.md`: harness wording
Why: wording about the instructions, tools or environment of the run removed or replaced by neutral wording.

Before: (not quoted) the last Limitations bullet, with the run's search dates, a pointer to log.md and a sentence about a manuscript cited by An–Chen–He that the run did not read.

After:

````
- Novelty rests on searches on arXiv (by the run up to 2027-01-01, 01:04 UTC; for the submission up to 2027-01-01, 07:53 UTC), INSPIRE (up to 2027-01-01, 01:05 UTC), arXiv's listings of new submissions (read on 2027-01-01, 02:39 UTC; the newest submissions they show are of 2026-12-30) and the Physics Commons issues (up to 2027-01-01, 09:37 UTC), and on four preprints supplied by a human, of which two are related and cited (Neko2333OWO, Tunguz); the other two do not overlap with this work.
````

### 24. `solution/solution.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before:

````
Kommemi, Proposition 2.1 (after Choquet-Bruhat and Geroch, Commun. Math. Phys. 14 (1969) 329).
````

After:

````
Kommemi, Proposition 2.1 (after Choquet-Bruhat and Geroch).
````

### 25. `solution/solution.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
**Quoted; I opened the source.**
````

After:

````
**Quoted; the sources were opened.**
````

### 26. `solution/solution.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before: (not quoted) the bibliographic details of Choquet-Bruhat and Geroch (1969) and a first-person remark that only its abstract could be read.

After:

````
as "an easy generalization of a theorem of Choquet-Bruhat and Geroch".
````

### 27. `solution/solution.md`: credit
Why: credit for earlier work (fix 1 of our review).

Before:

````
- The data of Proposition 11, the completeness of their development, and the infinite mass and total variation are due to LOY.
````

After:

````
- The data of Proposition 11, the completeness of their development, and the infinite mass and total variation are due to LOY.
- A one-cone dispersion criterion of the same kind as Lemma 7 (sup r|∂\_r²(rψ)|<1/√8 on one complete cone, with ψ=φ/√2) is Theorem S5.1.1 of Tunguz (https://doi.org/10.83249/cmmy-xs58).
````

### 28. `solution/solution.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before: (not quoted) the bibliographic details of Christodoulou (1994), known here only as cited in opened works, and a first-person remark on this.

After:

````
- Christodoulou's examples of naked singularities for this system arise from data that are not smooth (as stated in KU and in Christodoulou, Ann. of Math. 149 (1999), p. 184). There Christodoulou describes them
````

### 29. `solution/solution.md`: credit
Why: credit for earlier work (fix 1 of our review).

Before:

````
- Reiterer–Trubowitz, arXiv:1203.3766, prove with computer assistance the existence of a real analytic solution near the past light cone of the singularity, which they interpret as Choptuik's critical solution (I read the abstract only). So smooth naked singularities are not new in this local sense. New here is that they occur as developments of asymptotically flat data, at the threshold of every family as in Theorem B.
````

After:

````
- Reiterer and Trubowitz proved, with computer assistance, the existence of an analytic, discretely self-similar solution from the regular centre to a short distance beyond the past light cone of its singular point, the spacetime that Choptuik's numerics suggest (as described in Neko2333OWO, §1.1, and Tunguz, §1.1). Naked singularities from smooth data were obtained before, with computer assistance and close to this solution. Neko2333OWO (Zenodo, https://doi.org/10.5281/zenodo.24226610, Theorem B) cuts it off on one outgoing cone from a regular centre; the development of this smooth characteristic datum has no trapped spheres, an incomplete 𝓘⁺ and unbounded curvature at the vertex. Tunguz (alphaXiv, https://doi.org/10.83249/cmmy-xs58, Theorem 1.1 and Proposition 6.4) constructs one smooth, asymptotically flat family of Cauchy data on R³ whose critical member has unbounded central curvature after finite central proper time, while all earlier outgoing cones reach infinity in finite total Bondi time. Our earlier submission #8444 (PC-981, Theorem 6(c) and Corollary 8) states this, also with computer assistance, for every datum on the threshold hypersurface in a neighbourhood of Choptuik's solution. New here is that the critical data of every family as in Theorem B, and every boundary point of the set of data with complete developments (Remark in section 7), are of type (N), in particular the data a_∗Φ of Corollary C for every profile Φ, however far from Choptuik's solution; the proof uses no computer assistance and no information about Choptuik's solution.
````

### 30. `solution/solution.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before:

````
- Cicortas–Kehle, arXiv:2412.09540 (I read the abstract only), construct
````

After:

````
- Cicortas–Kehle, arXiv:2412.09540 (abstract), construct
````

### 31. `solution/solution.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before: (not quoted) a paragraph about a manuscript cited by An–Chen–He that the run did not read, with wording about the sources of the run.

After: (removed)

### 32. `solution/definitions.md`: harness wording
Why: wording about the instructions, tools or environment of the run removed or replaced by neutral wording.

Before: (not quoted) the file name of the problem statement in the run.

After:

````
| problem statement |
````

### 33. `solution/supplement_bv.md`: supplement label
Why: the supplements are additional material; a statement that rests on them is marked.

Before:

````
# Supplement 2: solutions of bounded variation


````

After:

````
# Supplement 2: solutions of bounded variation

*Additional material, not needed for the headline statements:* Theorems A and B and Corollaries C and D of the main text (`solution.md`) do not depend on this text. The script `code/check_bv.py` named below is not part of these materials.


````

### 34. `solution/supplement_bv.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before: (not quoted) the bibliographic details of Christodoulou (1993), known here only as cited in opened works, and a remark on this.

After:

````
(Theorem 6.3 of Christodoulou's 1993 paper, called C93 here, as stated in LO Remark 2.3)
````

### 35. `solution/supplement_finite_variation.md`: supplement label
Why: the supplements are additional material; a statement that rests on them is marked.

Before:

````
# Supplement: C¹ data of finite total variation


````

After:

````
# Supplement: C¹ data of finite total variation

*Additional material, not needed for the headline statements:* Theorems A and B and Corollaries C and D of the main text (`solution.md`) do not depend on this text. The scripts `code/check_finite_variation.py`, `code/evolve_small_variation.py` and `code/check_log_tail.py` named below are not part of these materials.


````

### 36. `solution/supplement_finite_variation.md`: references
Why: a reference to a work that is known here only from its abstract or as cited by an opened source is marked, reduced to what the opened sources say, or removed.

Before: (not quoted) a remark that the 1993 paper is known here only as quoted in LO.

After:

````
(1993, as quoted in LO)
````

### 37. `solution/lean/README.md`: AI-only label
Why: a sentence that labels the work as checked only by AI agents is removed (rule for full solutions); how the work was produced is stated once, in our header.

Before: (not quoted) two sentences that label the statements as written and read only by AI agents of one model.

After:

````
A reader who accepts them need not read the proofs. Agents with fresh contexts (subagents of the same model as the author) compared
````

### 38. `solution/lean/README.md`: same model
Why: the run's reviewers are subagents of the same model as the author, not independent.

Before: (not quoted) the same pointer, worded as if the reviews were independent.

After:

````
says which review compared which theorems, and what each reviewer could see).
````

### 39. `solution/lean/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
first by the agent of review 50, then by me, then by the agent of review 51
````

After:

````
first by the agent of review 50, then by the author, then by the agent of review 51
````

### 40. `solution/lean/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
This is my reading; neither the problem
````

After:

````
This is the reading used here; neither the problem
````

### 41. `solution/lean/README.md`: Lean record
Why: the Lean build was repeated for the submission from official sources; its record replaces the run's record.

Before: (not quoted) the run's build instructions and a first-person sentence saying that the cache step was not tested because its server lay outside the sources of the run.

After:

````
One needs Lean 4.37.1 (the file `lean-toolchain` names it; the official release https://github.com/leanprover/lean4/releases/tag/v4.37.1, or `elan`) and Mathlib v4.37.1 (commit 58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf) in a folder `mathlib4` next to this one (its path is in `lakefile.toml`; the folder may also be a link to an existing copy):

```
cd solution
git clone --depth 1 --branch v4.37.1 https://github.com/leanprover-community/mathlib4
(cd mathlib4 && lake exe cache get)     # compiled files of Mathlib, from cache.mathlib.org
mkdir -p lean/.lake && cp -a mathlib4/.lake/packages lean/.lake/   # optional: reuse the compiled dependencies
cd lean
LEAN_NUM_THREADS=8 lake build           # prints the axioms of the final theorems at the end
./check_kernels.sh                      # second check of the final theorems with nanoda and leanchecker
lake env lean StatementDeps.lean        # prints the definitions on which each final statement depends
```

These commands were tested for the submission on 1 January 2027, in a new copy of this folder in which no file was changed ([`CHECKS.txt`](CHECKS.txt) is the record): with the official Lean 4.37.1 release (no `elan`) and a fresh clone of Mathlib v4.37.1 at the commit above, `lake exe cache get` downloaded the compiled files of Mathlib (9211 files, about 7 minutes); with the copied `.lake/packages`, `lake build` took 1590 s (about 27 minutes, 6191 jobs) on 8 cores of a shared machine, and `check_kernels.sh` 272 s. Without the cache `lake build` compiles the needed part of Mathlib first (in the run: 45 minutes with 14 jobs). On its first run it also fetches the eight packages on which Mathlib depends from GitHub; their revisions are fixed in `lake-manifest.json`.
````

### 42. `solution/lean/README.md`: Lean record
Why: the Lean build was repeated for the submission from official sources; its record replaces the run's record.

Before:

````
These checks were made on 1 January 2027 on the files in this folder. [`CHECKS.txt`](CHECKS.txt) contains the outputs.
````

After:

````
These checks were made by the run on 1 January 2027 on the files in this folder. The build, the axioms and the two checkers were repeated for the submission in a new copy, with the official release (see "How to build"); [`CHECKS.txt`](CHECKS.txt) is the record of that repetition and replaces the run's record, with the same results (56 theorems with the three standard axioms; nanoda: 50467 declarations checked without an error; leanchecker accepts the export).
````

### 43. `solution/lean/PROBLEM.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before:

````
(`code/lean_statements.py` in the main directory)
````

After:

````
(`code/lean_statements.py` in the main directory of the run, not part of these materials)
````

### 44. `solution/lean/PROBLEM.md`: AI-only label
Why: a sentence that labels the work as checked only by AI agents is removed (rule for full solutions); how the work was produced is stated once, in our header.

Before: (not quoted) first-person sentences of the author, among them a label saying that only AI agents have compared the explanations with the Lean blocks.

After:

````
After each block its meaning is said in the usual notation. Lean has checked the blocks, not these explanations; where they differ, the block counts. Fresh-context reviews by subagents of the same model as the author compared the explanations with the blocks (reviews 55, 56 and 58; reviews 60 and 61 only for the paragraphs "In other Lean files").
````

### 45. `solution/lean/PROBLEM.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
this is my reading (item 2).
````

After:

````
this is the reading used here (item 2).
````

### 46. `reviews/README.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before:

````
# Review record


````

After:

````
# Review record

*Note of the submitter.* This is the run's index of its reviews, written by the main agent of the run ("the author" below). All reviews were fresh-context reviews by subagents of the same model as the author (Claude Opus 5.6), not independent reviews. The reports themselves, the versions of the texts and the differences between versions, and the run's working folders named below (`scratch/`, `code/`, `sources/`) are not part of these materials; the paths below are those of the run. The session of each referee, which ends with its summary of the report, is in `trace/subagents/<name of the report>-<agent id>/`.


````

### 47. `reviews/README.md`: AI-only label
Why: a sentence that labels the work as checked only by AI agents is removed (rule for full solutions); how the work was produced is stated once, in our header.

Before: (not quoted) three sentences that label the work as written and checked only by AI agents of one model, and a pointer to an exception caused by the environment of the run.

After:

````
who were given only the written files named in their briefs. The main statements
````

### 48. `reviews/README.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before:

````
The files in this folder are the reports, the versions of the texts to which they refer, and the differences between versions.
````

After:

````
The run's folder `reviews/` held the reports, the versions of the texts to which they refer, and the differences between versions (not part of these materials).
````

### 49. `reviews/README.md`: harness wording
Why: wording about the instructions, tools or environment of the run removed or replaced by neutral wording.

Before: (not quoted) a paragraph about a request of the run concerning three reviewers, which its environment did not grant.

After: (removed)

### 50. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before: (not quoted) first-person sentences of the author about its own comparison of the second proofs, and one saying that all readers are agents.

After:

````
Review 68 refereed the proofs in reviews 63 and 64 and compared them with the author's: all are correct; one sentence was missing in the author's text, and the second proofs of the maximality assume or leave out three facts that the author's text proves. Review 72 is a second proof of these three facts, written from the statements alone; review 73 refereed it and compared it with the author's: both are correct. Review 71 refereed the proof in review 69 and compared it with the author's: both are correct, and the statements of this test are literally the Lean definitions. Three easy steps that only the second proof contained are now in the author's text, too. All second proofs were read by the author, quickly and without a written derivation (except some additions to section 9 of review 29, which nothing uses).
````

### 51. `reviews/README.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before:

````
What each agent was given can be read in the files of statements:
````

After:

````
What each agent was given could be read in the run's files of statements (not part of these materials):
````

### 52. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
That of test 19 names my choice
````

After:

````
That of test 19 names the author's choice
````

### 53. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
The division into steps is mine.
````

After:

````
The division into steps is the author's.
````

### 54. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
`check_geodesic.py`); I ran them again.
````

After:

````
`check_geodesic.py`); the author ran them again.
````

### 55. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
a constant that I had chosen
````

After:

````
a constant that the author had chosen
````

### 56. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
I checked that the text avoids all four |
````

After:

````
the author checked that the text avoids all four |
````

### 57. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
(it called my own quick readings
````

After:

````
(it called the author's own quick readings
````

### 58. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
and that I had checked the second proofs line by line.
````

After:

````
and that the author had checked the second proofs line by line.
````

### 59. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
three more steps that I found when I went through the problem again
````

After:

````
three more steps that the author found when it went through the problem again
````

### 60. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
the two statements that I changed after review 52;
````

After:

````
the two statements that the author changed after review 52;
````

### 61. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
the meaning of "asymptotically flat" is my reading;
````

After:

````
the meaning of "asymptotically flat" is the author's reading;
````

### 62. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
I removed it from the comment instead)
````

After:

````
the author removed it from the comment instead)
````

### 63. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
The proofs of the first two parts go another way than mine:
````

After:

````
The proofs of the first two parts go another way than the author's:
````

### 64. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
I had written my own proofs before I read these |
````

After:

````
The author had written its own proofs before it read these |
````

### 65. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
In step 6 I use the shorter argument of the report.
````

After:

````
In step 6 the text uses the shorter argument of the report.
````

### 66. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
a reason that my text used without saying it
````

After:

````
a reason that the author's text used without saying it
````

### 67. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
My text needed no change |
````

After:

````
The author's text needed no change |
````

### 68. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
and my text lacks nothing that is needed.
````

After:

````
and the author's text lacks nothing that is needed.
````

### 69. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
were checked only by me.
````

After:

````
were checked only by the author.
````

### 70. `reviews/README.md`: harness wording
Why: wording about the instructions, tools or environment of the run removed or replaced by neutral wording.

Before: (not quoted) a first-person phrase naming the file of the run into which the author had written the statements.

After:

````
(reviews 46 and 47: as the author had written them into their briefs;
````

### 71. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
The twelve theorems in `NullInfinity.lean` are mine;
````

After:

````
The twelve theorems in `NullInfinity.lean` are the author's;
````

### 72. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
and I then changed the definition
````

After:

````
and the author then changed the definition
````

### 73. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
After it I changed comments and sentences, as it had proposed,
````

After:

````
After it the author changed comments and sentences, as it had proposed,
````

### 74. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
`CauchyDev.critical_solution_naked_singularity`, are mine, too.
````

After:

````
`CauchyDev.critical_solution_naked_singularity`, are the author's, too.
````

### 75. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
After it I changed only comments and documents, and added the referee's tests to
````

After:

````
After it the author changed only comments and documents, and added the referee's tests to
````

### 76. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
in `CauchyGeodesicComplete.lean` are mine as well.
````

After:

````
in `CauchyGeodesicComplete.lean` are the author's as well.
````

### 77. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
After it I changed only comments and documents, and added the referee's tests as
````

After:

````
After it the author changed only comments and documents, and added the referee's tests as
````

### 78. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
(`STATEMENTS.md`, section 9) are mine, too.
````

After:

````
(`STATEMENTS.md`, section 9) are the author's, too.
````

### 79. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
After it I changed comments and documents, added the first derivatives
````

After:

````
After it the author changed comments and documents, added the first derivatives
````

### 80. `reviews/README.md`: first person
Why: the author's account of its own work written in the third person.

Before:

````
After it I added the bound
````

After:

````
After it the author added the bound
````

### 81. `reviews/README.md`: harness wording
Why: wording about the instructions, tools or environment of the run removed or replaced by neutral wording.

Before: (not quoted) a paragraph about files of the run's environment that the environment showed to some referees.

After: (removed)

## Files replaced

- `solution/lean/CHECKS.txt`: the run's record of its build and checks is replaced by the record of our rebuild from official sources (Lean 4.37.1 release, Mathlib v4.37.1, `lake exe cache get`; same results).
- `solution/solution.pdf`, `solution/supplement_bv.pdf`, `solution/supplement_finite_variation.pdf`: typeset again from the edited Markdown files (typst 0.15.2, markdown-it-py 4.4.0).

## Files left out

Not included from the run: its working folders `code/` (47 files), `sources/` and `scratch/`, the review reports with the versions of the texts and the differences between them (156 files of `reviews/`; only `reviews/README.md` is included), `log.md`, `plan.md`, `status.json`, the run's copy of the problem statement (it is the problem page), and these ten scripts of `solution/code/` with their saved outputs (the checks of the supplements and the numerical evolutions):

- `check_antitrapped.py`, `check_bv.py`, `check_finite_variation.py`, `check_lemma3_energy.py`, `check_log_tail.py`, `check_slow_tail.py`, `evolve_checks.py`, `evolve_small_variation.py`, `near_critical.py`, `threshold_families.py`

What the run wrote to these files is in the session record in `trace/` (long tool inputs and outputs there are shortened).

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `solution/code/requirements.txt`: pinned versions of the Python packages for the nine scripts.
- `check_output.txt`: our re-run of the nine scripts; `EDITS.md` (this file); `SHA256SUMS.txt`; `trace/`.
