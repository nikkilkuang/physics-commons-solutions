# Changes to the run's files

These materials are made from a copy of the run's files taken after the end of the run (frozen at 2027-01-01T10:17:25Z; the run ended at 2027-01-01T09:58:57Z). Every file from the run is unchanged except for the edits below (made by us, the submitter, with a script; each marker occurs exactly once in the run's file) and one file that is moved: `solution/electric/data.npz` is the run's `solution/electric/proof/data.npz`, unchanged. Where the removed text is a label of the review state, wording about the instructions or the environment of the run, or about files that are not part of these materials, it is described instead of quoted.

## Edits

### 1. `README.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
The part with U(1)² symmetry (dyonic branch included) is complete; without that assumption the classification is
````

After:

````
The part with U(1)² symmetry (dyonic branch included) is complete; it is the classification of Physics Commons #16545, re-proved here without arXiv:1104.2260 and used as input. Without that assumption the classification is
````

### 2. `README.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before:

````
 The review state of each theorem is in `status.json` and below.
````

After: (removed)

### 3. `README.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
or they belong to one explicit three-parameter family on S³ and its lens space quotients; the family contains dyonic members with non-constant warp factor, which contradicts a lemma in the literature.
````

After:

````
or they belong to one explicit three-parameter family on S³ (the family of #16545) and its lens space quotients; the family contains dyonic members with non-constant warp factor; as shown in #16545, Lemma 1 of 0907.0410 fails at ξ = 1; our §9 locates the error.
````

### 4. `README.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
1. **U(1)² symmetry: complete classification, dyonic branch included (Theorem 1).**
````

After:

````
1. **U(1)² symmetry: the U(1)² classification (#16545; re-proved here without 1104.2260, used as input), dyonic branch included (Theorem 1).**
````

### 5. `README.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
**E² < Γ₊Γ₋ is a dyonic family with a non-constant warp factor, to our knowledge new** (and not supersymmetric, Section 9).
````

After:

````
**E² < Γ₊Γ₋ is a dyonic family with a non-constant warp factor** (the family of #16545; not supersymmetric, Section 9).
````

### 6. `README.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
This contradicts Lemma 1 of arXiv:0907.0410 (Proposition `prop:staticdyonic` of arXiv:1306.2517); the error in its proof is identified.
````

After:

````
As shown in #16545, Lemma 1 of 0907.0410 (Proposition `prop:staticdyonic` of arXiv:1306.2517) fails at ξ = 1; our §9 locates the error.
````

### 7. `README.md`: attribution
Why: the part of Theorem 7(b) that is known is attributed (our review).

Before:

````
Without any symmetry H is a spherical space form if e ≠ 0 and the magnetic field is nowhere stronger than the electric field; this includes all purely electric horizons (Theorem 7(b); the method, and part of the statement, are known: arXiv:1708.03627, 1804.01220).
````

After:

````
Without any symmetry H is a spherical space form if e ≠ 0 and the magnetic field is nowhere stronger than the electric field (Theorem 7(b); the method, and part of the statement, are known: arXiv:1708.03627, 1804.01220). For purely electric horizons this is known (arXiv:1804.01220, 1708.03627; Remark after Theorem 7 in `solution/solution.md`).
````

### 8. `README.md`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before: (not quoted) a paragraph about files in `solution/electric/` that are not part of these materials, and about their review.

After: (removed)

### 9. `README.md`: harness wording
Why: wording about the instructions of the run removed or replaced by neutral wording.

Before: (not quoted) a quotation of the question and a sentence that relates the result to the aims set by the instructions of the run; replaced by the part of the problem that is addressed.

After:

````
Addresses: horizons without an assumed U(1)² action (the U(1)² dyonic branch is #16545).
The case without U(1)² symmetry is settled only
````

### 10. `README.md`: AI-only label
Why: the statement of the review state is reduced to one sentence, given once.

Before: (not quoted) the table of the run's reviews (the referees' letters, the parts reviewed and the outcomes; the referees were subagents of the same model as the author), which also names files that are not part of these materials.

After: (not quoted) a heading "Review state" and one sentence under it, the label of the work as checked only by AI agents (in `README.md`).

### 11. `README.md`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before: (not quoted) the description of `solution/electric/`, which also lists files that are not part of these materials.

After:

````
`solution/electric/` — the purely electric horizon without Killing field, numerical (Section 14): `data.npz` (the approximate solution), `data_generation/` (how it was computed), `verify_electric_5d.py`.
````

### 12. `README.md`: files not included
Why: refers to files of the run that are not part of these materials.

Before:

````
* `plan.md` (routes, obstruction notes), `log.md` (chronological, with failures), `reviews/`, `status.json`.
````

After:

````
* `trace/` — the session record of the run (`trace/README.md`); the run's `plan.md`, `log.md`, `status.json` and review reports are not included.
````

### 13. `README.md`: harness path
Why: a path of the container of the run is replaced.

Before: (not quoted) the working directory of the run in the container.

After:

````
cd solution

````

### 14. `README.md`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before: (not quoted) the command of a check of files that are not part of these materials.

After: (removed)

### 15. `README.md`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before:

````
(cd electric && python3 verify_electric_5d.py proof/data.npz)
````

After:

````
(cd electric && python3 verify_electric_5d.py data.npz)
````

### 16. `README.md`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before: (not quoted) the command of programs that are not part of these materials.

After: (removed)

### 17. `README.md`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before:

````
`nosym/proof/run_all.sh` and `electric/proof/run_all.sh` write only into the directory that you give (new or empty).
````

After:

````
`nosym/proof/run_all.sh` writes only into the directory that you give (new or empty).
````

### 18. `README.md`: reproduction
Why: reproduction notes for the files that are part of these materials (our review).

Before:

````
also need jax (0.12.2 was used).

````

After:

````
also need jax (0.12.2 was used). Pinned versions: `solution/requirements.txt`. Run each program from its own folder with plain `python3`, as above (several programs import modules of their folder). One command and the expected last line for each certificate, with run times and memory: `REPRODUCE.md`.

````

### 19. `README.md`: references
Why: a standard fact is marked [S] instead of citing an encyclopedia article.

Before: (not quoted) an encyclopedia article given as the source of a standard fact of 3-manifold topology (now marked [S] in `solution/solution.md`).

After: (removed)

### 20. `README.md`: computer-assisted parts
Why: what is computer-assisted, and how, is stated where the theorems are stated (our review).

Before:

````
Theorem 8 depends also on IEEE double precision arithmetic in numpy/BLAS and numba (a priori rounding bounds, Section 15.10).
````

After:

````
Theorems 5 and 8 depend also on IEEE double precision arithmetic in numpy/BLAS (and numba for Theorem 8) with a priori bounds for the rounding errors (Sections 11.7(e) and 15.10); two inequalities of Theorem 8 hold with small margins (Theorem 8 in Section 0 of `solution/solution.md`).
````

### 21. `README.md`: scope
Why: a limit or the scope of a statement is stated (our review).

Before:

````
The number δ in Theorem 10 is not explicit.
````

After:

````
The number δ in Theorem 10 and the exceptional set 𝒫_exc of Theorem 6(b) are not explicit.
````

### 22. `README.md`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before: (not quoted) a line about files in `solution/electric/` that are not part of these materials.

After: (removed)

### 23. `README.md`: AI-only label
Why: the statement of the review state is reduced to one sentence, given once.

Before: (not quoted) a sentence that says that no human referee has seen the work and that the reviews are by AI agents (stated once, under "Review state").

After:

````
* The novelty search of the run covers
````

### 24. `solution/solution.md`: AI-only label
Why: the statement of the review state is reduced to one sentence, given once.

Before: (not quoted) a paragraph on the run's reviews of the text (by AI agents, with the letters and times of the last reviews; reports in a folder that is not included).

After: (removed)

### 25. `solution/solution.md`: computer-assisted parts
Why: what is computer-assisted, and how, is stated where the theorems are stated (our review).

Before:

````
"Computer-assisted" means that the proof contains inequalities verified by a program in interval (ball) arithmetic.
````

After:

````
"Computer-assisted" means that the proof contains inequalities verified by a program in interval (ball) arithmetic; for Theorems 5 and 8 the programs also use IEEE double precision with a priori bounds for the rounding errors (Sections 11.7(e) and 15.10).
````

### 26. `solution/solution.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
**Theorem 1 (U(1)² classification, dyonic branch included) [P].**
````

After:

````
**Theorem 1 (the U(1)² classification (#16545; re-proved here without 1104.2260, used as input), dyonic branch included) [P].**
````

### 27. `solution/solution.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
This is a three-parameter family (one parameter is the overall scale), to our knowledge new (Section 9).
````

After:

````
This is a three-parameter family (one parameter is the overall scale), the family of #16545 (Section 9).
````

### 28. `solution/solution.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
In particular Lemma 1 of 0907.0410 (repeated as Proposition "staticdyonic" in the review arXiv:1306.2517), which says that a static horizon with
non-zero electric and magnetic fields has a constant warp factor, is false at ξ = 1; the error in its proof is identified in Section 9.
````

After:

````
As shown in #16545, Lemma 1 of 0907.0410 fails at ξ = 1; our §9 locates the error. (The Lemma, repeated as Proposition "staticdyonic" in the review arXiv:1306.2517, says that a static horizon with
non-zero electric and magnetic fields has a constant warp factor.)
````

### 29. `solution/solution.md`: computer-assisted parts
Why: what is computer-assisted, and how, is stated where the theorems are stated (our review).

Before:

````
(As for Theorem 3, the analytic part of the proof reduces the statement to finitely many inequalities, which are verified by programs in ball arithmetic.)
````

After:

````
(As for Theorem 3, the analytic part of the proof reduces the statement to finitely many inequalities, which are verified by programs in ball arithmetic and, for large matrix products, in double precision with a priori bounds for the rounding errors, Section 11.7(e).)
Theorems 4 and 5 have `e = 0`, so the Chern–Simons term plays no role (`𝓕∧𝓕 = F̂∧F̂ = 0`): they hold in 5D Einstein–Maxwell theory for any ξ.
````

### 30. `solution/solution.md`: attribution
Why: the part of Theorem 7(b) that is known is attributed (our review).

Before:

````
* (b) (No symmetry assumed.) If the magnetic field is nowhere stronger than the electric field, i.e. `|b| ≤ |Δ|` on `H` where `F̂ = (√3/2)⋆b`, then `H` is diffeomorphic to a spherical space form. This includes all purely electric horizons (`F̂ = 0`). (Partly known: with the results of Khuri–Woolgar–Wylie the hypothesis leaves only spherical space forms, S¹×S² and RP³#RP³, and for electric horizons it follows from known results that π₁(H) is finite; see Section 9.)

Section 13.
````

After:

````
* (b) (No symmetry assumed.) If the magnetic field is nowhere stronger than the electric field, i.e. `|b| ≤ |Δ|` on `H` where `F̂ = (√3/2)⋆b`, then `H` is diffeomorphic to a spherical space form. (Partly known: with the results of Khuri–Woolgar–Wylie the hypothesis leaves only spherical space forms, S¹×S² and RP³#RP³; see Section 9.)

*Remark (purely electric horizons).* The hypothesis of (b) holds if `F̂ = 0`. For purely electric horizons the conclusion of (b) is known: by Khuri–Woolgar–Wylie, arXiv:1804.01220, whose energy condition (that of Khuri–Woolgar, arXiv:1708.03627) holds for purely electric fields, only spherical space forms, S¹×S² and RP³#RP³ remain, and π₁(H) is finite by the Myers-type theorem quoted in 1708.03627 (Section 9).

Section 13.
````

### 31. `solution/solution.md`: computer-assisted parts
Why: what is computer-assisted, and how, is stated where the theorems are stated (our review).

Before:

````
(The analytic part of the proof is in Section 15; it reduces the statement to finitely many inequalities, which are verified by programs with rigorous error bounds.)
````

After:

````
(The analytic part of the proof is in Section 15; it reduces the statement to finitely many inequalities, which are verified by programs with rigorous error bounds: ball arithmetic (FLINT/Arb), and IEEE double precision with a priori bounds for the rounding errors (Section 15.10). Two of these inequalities hold with small margins, as evaluated from the printed numbers of Section 15.9: (15.16), `9.731·10⁻⁴ ≤ 9.735·10⁻⁴`, and the condition on `x_B` in Lemma 15.9 for `𝒳_+`, `3.04547·10⁻³ ≤ 3.04568·10⁻³` (`1/x₀` and `1/x_B` are rounded down to 4 digits from the limits of these conditions, so these margins are small by construction); the second inequality of (15.22) holds with the factor 1.08, `2.127·10⁻⁹ ≤ 2.292·10⁻⁹`. A complete run of the programs (`nosym/proof/run_all.sh`) takes about 1.5 h with 8 threads and needs about 30 GB of memory: 86 min in a rerun during the preparation of this submission, 1 h 42 min for the stored run, both on machines with other jobs.)
````

### 32. `solution/solution.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
The family of Section 4 is an explicit counterexample to the statement at ξ = 1.
````

After:

````
As shown in #16545, the Lemma fails at ξ = 1: the family of Section 4, which is that of #16545, contradicts it; #16545 gives the same diagnosis of the proof.
````

### 33. `solution/solution.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
This is false at ξ = 1.
````

After:

````
This is false at ξ = 1 (#16545).
````

### 34. `solution/solution.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
are the warped products of Section 4.
````

After:

````
are the warped products of Section 4 (#16545; Theorem 1).
````

### 35. `solution/solution.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
it does not extend to `λ = 1`, by Theorem 1.
````

After:

````
it does not extend to `λ = 1`, by #16545 (Theorem 1 here).
````

### 36. `solution/solution.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
 and of no paper that contains this family; this is the meaning of the words "to our knowledge new" in Theorem 1.
````

After:

````
. The family itself, with the classification of Theorem 1, is that of the Physics Commons submission #16545.
````

### 37. `solution/solution.md`: credit
Why: credit for earlier work: the U(1)² classification, the family D and the refutation of Lemma 1 of 0907.0410 are those of Physics Commons #16545 (fix 1 of our review).

Before:

````
(for rotating horizons see 2606.26263 above).
````

After:

````
(for rotating horizons see 2606.26263 above). The static dyonic family `D` at ξ = 1 and the classification of Theorem 1 are in the Physics Commons submission #16545.
````

### 38. `solution/solution.md`: references
Why: a standard fact is marked [S] instead of citing an encyclopedia article.

Before: (not quoted) a sentence saying that the standard fact (marked [S]) was read, with the list of all cases, in an encyclopedia article and that the original literature was not opened.

After:

````
(If `B` has
````

### 39. `solution/solution.md`: same model
Why: the run's referees are subagents of the same model as the author; their letters are removed.

Before:

````
written independently in the review of this paragraph
````

After:

````
written independently by a referee of the run (a subagent of the same model)
````

### 40. `solution/solution.md`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before: (not quoted) a paragraph (Section 14) about files in `solution/electric/` that are not part of these materials, and about their review.

After: (removed)

### 41. `solution/run_short_checks.sh`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before:

````
 check20_electric_certificate electric/check_run verify_one_u1_5d
````

After:

````
 check20_electric_certificate verify_one_u1_5d
````

### 42. `solution/search/zero_modes_eig.py`: same model
Why: the run's referees are subagents of the same model as the author; their letters are removed.

Before: (not quoted) the letters of the review of the run in which the program was written.

After:

````
Written by a referee of the run, a subagent of the same model (formulas
````

### 43. `solution/literature/kappa0_5d.py`: files not included
Why: refers to files of the run that are not part of these materials.

Before: (not quoted) the scratch folder of a referee of the run.

After:

````
Own check (independent of the check of a referee of the run) of
````

### 44. `solution/magnetic/independent/e4_global.py`: same model
Why: the run's referees are subagents of the same model as the author; their letters are removed.

Before: (not quoted) a label of the check with the letter of the review of the run.

After:

````
"""Check by a referee of the run (a subagent of the same model): global numerics
````

### 45. `solution/magnetic/independent/e5_identity_global.py`: same model
Why: the run's referees are subagents of the same model as the author; their letters are removed.

Before: (not quoted) labels of the checks with the letter of the review of the run.

After:

````
"""Check by a referee of the run: evaluate (8.11), the maximum-principle quantities and the index count on the global k=2,3 solutions of e4_global.py
````

### 46. `solution/electric/verify_electric_5d.py`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before: (not quoted) the head comment, which names files that are not part of these materials.

After:

````
Independent check of the approximate solution data.npz (numerical evidence [N], Section 14 of solution.md) against
````

### 47. `solution/electric/verify_electric_5d.py`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before:

````
no reduced equation and no program of the proof is used.
````

After:

````
no reduced equation and no program of the solver is used.
````

### 48. `solution/electric/data_generation/make_data.sh`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before: (not quoted) the head comment, which names files that are not part of these materials.

After:

````
# How the approximate solution electric/data.npz (numerical evidence [N], Section 14 of solution.md) was computed.
````

### 49. `solution/electric/data_generation/make_data.sh`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before:

````
# 8. the file of the proof: Y, z and the weight s (degree 16)
````

After:

````
# 8. the data file: Y, z and the weight s (degree 16)
````

### 50. `solution/electric/data_generation/make_data.sh`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before:

````
python3 "$H/compare.py" data.npz "$H/../proof/data.npz"
````

After:

````
python3 "$H/compare.py" data.npz "$H/../data.npz"
````

### 51. `solution/electric/data_generation/mkdata.py`: files of electric/ not included
Why: the folder `solution/electric/proof/` and three files next to it are not part of these materials (no statement of `solution/solution.md` rests on them); the data file of the numerical solution of Section 14 is kept as numerical evidence [N].

Before:

````
"""data file of the proof: polynomials Y, z
````

After:

````
"""data file (data.npz): polynomials Y, z
````

### 52. `solution/nosym/proof/out/linear_bounds.log`: harness path
Why: a path of the container of the run is replaced.

Before: (not quoted) the working directory of the run in the container, replaced by `<run root>`.

After:

````
<run root>/
````

### 53. `solution/search/u2d/log/test.log`: harness path
Why: a path of the container of the run is replaced.

Before: (not quoted) the working directory of the run in the container, replaced by `<run root>`.

After:

````
<run root>/
````

### 54. `solution/search/u2d/searches/s3_3.9_seed1.log`: harness path
Why: a path of the container of the run is replaced.

Before: (not quoted) the working directory of the run in the container, replaced by `<run root>`.

After:

````
<run root>/
````

### 55. `solution/search/u2d/searches/s4_4.02_seed54.log`: harness path
Why: a path of the container of the run is replaced.

Before: (not quoted) the working directory of the run in the container, replaced by `<run root>`.

After:

````
<run root>/
````

### 56. `solution/search/u2d/searches/s3_4.02_seed53.log`: harness path
Why: a path of the container of the run is replaced.

Before: (not quoted) the working directory of the run in the container, replaced by `<run root>`.

After:

````
<run root>/
````

### 57. `solution/search/u2d/searches/s3_6.1_seed1.log`: harness path
Why: a path of the container of the run is replaced.

Before: (not quoted) the working directory of the run in the container, replaced by `<run root>`.

After:

````
<run root>/
````

### 58. `solution/search/u2d/searches/s2_4.02_seed42.log`: harness path
Why: a path of the container of the run is replaced.

Before: (not quoted) the working directory of the run in the container, replaced by `<run root>`.

After:

````
<run root>/
````

## Files left out

Not included from the run: its working folders (`scripts/`, `staging/`, `sources/` and the scratch folders of its referees), the review reports (`reviews/`), `log.md`, `plan.md`, `status.json` and the run's copy of the problem statement (it is the problem page). From `solution/`:
- `one_u1/data/part2_n2.npy` (69.7 MB): an intermediate output of `one_u1/run_all.sh` for n = 2, written again by `./run_all.sh 8 2`; it is needed only for `check15_one_u1_program.py 2` (the files for n = 3..16 are included);
- 265 of the stored states in `search/u2d/st/` (19.0 MB; numerical, [N]): `search/u2d/run_all.sh` computes them again; the states `turn_*.npz` that `check_u2d.py` reads are included;
- `search/cand_r3.pkl`, `search/candpq_plus.pkl`, `search/candpq_r3.pkl`: Python pickle files, intermediate outputs of `search/run_search.py` and `search/run_pq.py` (read by `search/continue_undecided.py`, whose output `continue_undecided.txt` is included);
- in `electric/`: the folder `proof/` (59 files: programs, data and outputs) and 3 files next to it, and in `check_outputs/` the recorded output of their check; no statement of `solution/solution.md` rests on them. The numerical solution of Section 14 (`electric/data.npz`, moved from `proof/`), the programs that computed it and its check in the 5D equations are included.

What the run wrote to these files is in the session record in `trace/` (long tool inputs and outputs there are shortened).

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `REPRODUCE.md`: one command and the expected last line for each certificate, with run times and memory.
- `solution/requirements.txt`: pinned versions of the Python packages.
- `check_output.txt`: our re-run from an empty copy of these materials; `EDITS.md` (this file); `SHA256SUMS.txt`; `trace/`.
