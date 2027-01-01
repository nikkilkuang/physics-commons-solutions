# Review of data and code (fresh-context referee)

Reviewed versions (md5): `solution.md` cd43350d, `verify.py` 3dd4c145, `reproduce.sh` 9d224ee3, `README.md` 8a5d45b1, `classification.json` f2fc6fd5, `classification.csv` a49c86f2, `inequalities.json` 1f363a46, `handproofs.json` 1f4dad28, `violations.json` 208d90c3, `rays_dd.txt` c7647850, `rays_normaliz.txt` 0c765b7e. My scripts and logs: `work/review_data/`.

## Verdict

**No error found** in the classification, the certificates, the ray list or the milestone statement. With my own code I reproduced every count in `solution.md` and `README.md` that concerns the data. The result 139 / 1,181 / 0 holds.

Three things should be corrected before submission. None of them affects the result.

* `verify.py` prints "ALL CHECKS PASSED" even if orbits are undecided (problem 1).
* The sentence that `verify.py` checks "every displayed step" is not literally true (problem 2).
* The sentence "820 without contraction and 335 with |K|=1" is misleading (problem 3).

The completeness of the ray list can be stated more strongly than in `solution.md`: closure under adjacency proves it computationally (section B).

## What I checked with my own code

Steps 1–3 were finished before I opened `verify.py`, `reproduce.sh` or `search/`.

### A. Certificates, all 1,320 orbits

* **Rays.** All representatives satisfy the 85 elemental inequalities, and the tight ones have exact rational rank 30. All vectors are primitive and are the lexicographic maximum of their orbit. The orbits are disjoint, have the stated sizes and total 117,983. The union equals each of the two ray files plus the 5 modular rays. All 85 inequalities are facets; the tight cone has dimension 26.
* **Entropic, 139 orbits / 6,383 rays.** All 31 ranks over the stated prime field equal h(S). I also computed the Shannon entropies of the actual distributions (at most 729 states); they equal h to 2·10⁻¹⁵. Split: GF(2) 124 / 6,206, GF(3) 13 / 175, GF(5) 2 / 2.
* **Not almost entropic, 1,181 orbits / 111,600 rays.** All first certificates and all 17 second certificates are violated with exactly the stored value, using inequalities I typed from `solution.md`. All S_i are nonempty and disjoint from K. Split: ZY 1,155 / 109,870, E1 15 / 890, E2 2 / 120, J 5 / 420, F 3 / 240, C 1 / 60.
* **Six inequalities.** The coefficients agree with the text, and every certificate is an exact identity. I decided the legitimacy of each `iso` and `ind` entry from Lemma 3 alone: *iso* needs S ⊆ D∪A₀…A_k and S' the image under a permutation of the copies; *ind* needs D ⊆ S, with P₀ among the variables that exist before that step. All entries are legitimate, including those of the second, nested step of C.
* **50 statements of `handproofs.json`** (61 certificates): proved with my own parser and checker, and equal to the labelled steps of `solution.md`, which I typed separately. Macros, sets and copy steps also agree with the text.
* **All 184 relations displayed in 5.2–5.4** (chains split, j=1 and j=2 counted separately), including those not in `handproofs.json`: proved from scratch by my own LP with exact integer check.
* **Semantic tests.** On explicit copy distributions all equalities used in both files hold to 2·10⁻¹⁵ (1,854 evaluations). 250 numerical minimisations per inequality found no negative value; the control (Ingleton) reached −0.089.
* **CSV and tables.** `classification.csv` agrees with `classification.json` in all 1,320 rows (it does not contain the vectors V). The 26-row table, the type lists, the PC-5395 table with its permutations, and both worked examples are correct.
* **Other counts.** 672 classes under duality, and dual types have equal status. 18 matroidal orbits / 154 rays, equal to a direct enumeration of connected matroids. All 1,319 type numbers agree with the downloaded catalogue file. My own self-adhesivity LP gives 1,165 excluded types and the same 16 left over. Rule (I:2) gives the stated 11 types, 5 of them with M=∅.

### B. Completeness of the ray list

* **Adjacency decomposition (strong).** For one representative of each of the 1,319 tight orbits I computed all neighbours, i.e. the extreme rays of the local cone given by the tight inequalities, with my own double-description code. Result: 383,289 neighbours, none outside the list. The graph of a polytope is connected and the list is invariant under permutations, so a list closed under adjacency is complete.
* **Cross-checks of that computation.** (i) The neighbours found inside the list by the exact criterion "common tight rank = 24" are the same sets for all 1,319 orbits. (ii) Normaliz gives the same local cones for all 1,319 orbits.
* **Smaller cones.** The rays with a trivial label are exactly those predicted from Γ₁–Γ₄ (150 rays; Γ₄ has 41).
* **Random linear objectives (weak).** 1,475,303 LPs over the full 31-dimensional cone with two normalisations: every optimum is in the list, but only 121 orbits were hit. Two other LP samplers (509,890 random face chains, 599,589 edge steps) also found nothing new but stayed on few orbits. These tests alone would say little.

**Strength of the evidence:** I regard completeness as established computationally. What remains is trust in the local double-description step, which two programs and the rank criterion confirm.

### C. Milestone statement

Exhaustive search over all groupings and contractions (1,201,471 instances per orbit for four variables, 32,596,531 for five):

* ZY is violated on 1,155 orbits, E1 on 1,170, E2 on 1,161; together **exactly 1,172**. This is also exactly the set of orbits with a negative Ingleton expression.
* The remaining non-linear types are **333, 346, 419, 492, 612, 973, 981, 1000, 1313**; the minimum of all their Ingleton expressions is 0.
* Γ₄ cut by the six Ingleton inequalities has 35 extreme rays, all of them entropic orbits of the list, so the conclusion drawn from this is right.
* J, F and C are violated on 1,162, 1,165 and 1,173 orbits, together on all 1,181. No inequality is violated on a linear orbit. All 2,145 minima in `violations.json` agree with mine.

### D. `verify.py`, `reproduce.sh`

* `python3 verify.py`: passes, 4 s. `--selftest`: passes, 7 s; the numbers quoted in section 8 are right. I limited the worker count to 6 with an external hook; the file was not changed.
* By reading and by tampering with copies I found no way to get a wrong certificate through. `verify.py` imports nothing from the search code.
* `reproduce.sh` ran to the end in a private copy without the shipped data, with only the thread and process counts reduced: 6 min with 6 processes. Nine of ten output files are bit-identical to the shipped ones; `rays_dd.txt` is the same set in another row order. The only outside dependency is the optional catalogue file (problem 8).

## What I did not check

* Novelty and the literature statements, apart from the quoted counts, the form of E1 and E2, and the four-variable Ingleton claim.
* The type numbers against the original BBS website (only against the copy in the GitHub repository).
* Whether smaller fields would suffice (not claimed in the text).
* The unmodified `reproduce.sh` and `extra_checks.sh`, because they start more than 6 processes. I ran the scripts called by `extra_checks.sh` one by one; all succeeded, but I reviewed the ones added during the review only briefly.

## Problems, by severity

1. **`verify.py` does not test the claimed result.** Orbits with status "undecided" are accepted, and the counts are only printed. I set all 1,320 orbits to "undecided": the last line is still "ALL CHECKS PASSED". The same happens with only type 1313 undecided. Fix: assert 139 / 6,383, 1,181 / 111,600, 0 undecided and the nine types, or say "N undecided" in the last line.
2. **Overclaim in section 1** ("every displayed step of the proofs in section 5 [is] checked … by `verify.py`"; same wording in the output and docstring). `verify.py` checks the 50 labelled end results. Of the 184 displayed relations, 60 are pure expansions and 89 others are not in `handproofs.json`, e.g. the intermediate steps of J1, J3–J7, F1, F2, F5, F6, C1–C3, C7, C8, R, and the closing estimates of step 3. All of them are true (section A). Fix: say "every labelled step", or add them.
3. **Misleading sentence in section 6** ("820 of them without contraction (K=∅) and 335 with |K|=1"). All 1,155 orbits violate ZY without contraction. For all six inequalities the coefficients sum to 0, so the instance (S₁,…,S_n | K) has the same value as (S₁∪K,…,S_n∪K | ∅); I confirmed this on all 347 stored certificates with K≠∅. The same applies to "E1 after contraction" for types 373, 421, 590, 940, 1185, 1198, e.g. type 373: E1(23, 12, 24, 25) = −1.
4. **Useful second certificates are not reported.** Types 333, 419, 612 (three of the four new exclusions) and 981 also violate C, with value −2 and all error terms 0: C(1,3,2,5,4), C(1,4,3,2,5), C(1,2,5,4,3), C(1,4,3,2,5). The table leaves these cells blank and the text says only "F settles 333, 419, 612". Consequence worth stating: type 1313 is the only new exclusion that rests on a single inequality.
5. **Completeness is undersold, and the two programs share their input.** Both read the same matrix `enum/cone.txt` (I checked that it is correct). The adjacency argument of section B should replace "rests on the two programs and these agreements".
6. **Type numbers are not verified.** Shifting all BBS numbers cyclically passes `verify.py`. Inside the folder only 333, 419, 612, 874 and 1313 can be checked (`pc5395_map.py`, not called by `verify.py`); for the six hedged types a third-party file is needed. The numbers are correct.
7. **Smaller gaps of `verify.py`.** It does not check `classification.csv`. It does not check which statements `handproofs.json` contains: deleting all intermediate steps of F, or replacing J1 by I(A;U) ≤ I(A;U), passes. It does not check that S_i and K are disjoint, as Lemma 2 requires (harmless, and true for all stored data).
8. **`reproduce.sh`, third argument.** A relative path to `rays_all.json` fails, because the script changes directory first; it stops only after the rays have been computed. Without the argument, as in the README command, the run succeeds but the orbits carry no type numbers. The README does not say so.
9. **Certificate format not documented** in `solution.md` or `README.md`: meaning of the `iso` and `ind` entries, sign convention (left minus right side), bitmask encoding in `violations.json`. A reader has to extract it from the code.
10. **Machine-specific binaries are shipped** (`enum/dd`, `search/simplest`, compiled with `-march=native`). `find_violations.py` run in place uses the shipped binary. Better to remove both.
11. **The split GF(2)/GF(3)/GF(5) = 124/13/2 depends on a capped random search** (one GF(2) success needed 1,311 of at most 1,500 attempts). Section 3 says that minimality is not claimed; the table in section 1 does not.
12. **Small inconsistencies.** The docstring of `verify.py` says "about half a minute on 8 cores", the text 7 s (measured 4 s). The self-test statement "all equalities used" covers only `inequalities.json`, not `handproofs.json` (I tested both).
13. **The folder changed during this review.** `extra_checks.sh`, `enum/adjacency_check.py`, `enum/four_variables.py`, `search/mmrv.py` were added and `search/rule_i2.py` was edited. `extra_checks.sh` calls its checks "quoted in solution.md", but the version I reviewed does not mention three of them. The files listed at the top did not change.
