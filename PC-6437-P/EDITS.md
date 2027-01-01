# Edits against the run's files

The files `solution/`, `code/check_*.py` and `reviews/review_R*.md` are files of the follow-up run PC-006437-s2 as
they were at 14:27:56 UTC on 2027-01-01 (the three scripts are byte-identical to the run's files). They have the
changes listed here. `SHA256SUMS.txt` gives the hashes of the shipped files.

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "fix" numbers refer to the minor points of
our review of the run's files, "decision" numbers to our instructions for the packaging. Words of ours inside a
proof are marked in the text itself ("added during the preparation of this submission").

### 1. `solution/solution.md`: fix 2 ("settles" only for H > 0 or (A)/(B)), fix 13 (the contact case is #18047's result), fix 5 (the constant is not computed)
Before:
```text
This settles the question of PC-006437 (answer: yes) for all `F` that are injective on the open ball. For `F` that overlap in the interior we prove that the infimum is positive, with an explicit lower bound of the right order;
```
After:
```text
Together with the contact case, which is the result of our earlier submission #18047, this settles the question of PC-006437 (answer: yes) for all `F` that are injective on the open ball and have `H > 0` (more generally, under (A) or (B) of #18047). For `F` that overlap in the interior we prove that the infimum is positive, with a lower bound of the right order whose absolute constant is not computed;
```

### 2. `solution/solution.md`: decision 2, fix 7 (the convention of reading (U) for non-orientable exteriors)
Before:
```text
- **Reading (U)**: `M` has any topology (orientable or not), and no finite union of immersed minimal spheres encloses `∂M`.
```
After:
```text
- **Reading (U)**: `M` has any topology (orientable or not), and no finite union of immersed minimal spheres encloses `∂M`. An immersed minimal sphere is a minimal immersion `S² -> M`; if `M` is not orientable, this includes a minimal immersion that covers a one-sided minimal projective plane twice (Part A, Section 0). The non-orientable case of Theorem P is proved with this convention (Part A, Section 4).
```

### 3. `solution/solution.md`: fix 5 (ε_* is absolute but not computed)
Before:
```text
*with an absolute constant `ε_* > 0`. Hence `m_S(F) >= m_U(F) > 0` for every `F` of Case II.*
```
After:
```text
*with an absolute constant `ε_* > 0`. Hence `m_S(F) >= m_U(F) > 0` for every `F` of Case II.*

`ε_*` is absolute, but it is not computed: it depends on the constants `δ_0`, `c_1` of Lemma 8 of Part B and on the constant of [DS, Proposition "regular subregion"], which are not explicit.
```

### 4. `solution/solution.md`: fix 13, fix 4 (Theorem 2 is #18047's result; contact_case.md is not part of this submission)
Before:
```text
**Theorem 2 (contact; readings (S) and (U)).** *Let `F` be of Case I, and let `H > 0`, or more generally let (A) or (B) of `contact_case.md` hold.
```
After:
```text
**Theorem 2 (contact; readings (S) and (U); the result of #18047).** *Let `F` be of Case I, and let `H > 0`, or more generally let (A) or (B) of #18047 (Theorem 2 of its `solution/strict_v2.md`) hold.
```

### 5. `solution/solution.md`: fix 13 (attribution; reading (U))
Before:
```text
So `m_S(F) = m_U(F) = 0`, and the infimum is not attained by any exterior, static or not.*
```
After:
```text
So `m_S(F) = m_U(F) = 0`, and the infimum is not attained by any exterior, static or not.*

This is Theorem 2 of #18047 (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437), proved there in reading (S); reading (U) follows, because exteriors that satisfy (S) satisfy (U). It is not a result of this submission.
```

### 6. `solution/solution.md`: fix 4 (Theorem 3 is #18047's result)
Before:
```text
**Theorem 3 (an overlap class without exteriors; every reading).** *For the immersions `F_ε` of a thick shell with a thin tunnel and an overlapping finger (`contact_case.md`, Section 3) the data have no exterior at all.* (Here `H < 0` on the wall of the tunnel.)
```
After:
```text
**Theorem 3 (an overlap class without exteriors; every reading; the result of #18047).** *For the immersions `F_ε` of a thick shell with a thin tunnel and an overlapping finger (#18047, `solution/strict_v2.md`, Section 3) the data have no exterior at all.* (Here `H < 0` on the wall of the tunnel.) This is Theorem 3 of #18047.
```

### 7. `solution/solution.md`: fix 13 (attribution)
Before:
```text
*Proof.* Theorem 2 and Theorem P. ∎
```
After:
```text
*Proof.* Theorem 2 (#18047) and Theorem P. ∎
```

### 8. `solution/solution.md`: fix 13 (attribution)
Before:
```text
| `0`, not attained | yes (Theorems 1, 2) |
```
After:
```text
| `0`, not attained | yes (Theorems 1, 2; #18047) |
```

### 9. `solution/solution.md`: fix 4 (attribution)
Before:
```text
| no exterior | yes (Theorem 3) |
```
After:
```text
| no exterior | yes (Theorem 3; #18047) |
```

### 10. `solution/solution.md`: fix 4 (the weak reading is #18047's result; with an exterior)
Before:
```text
(If only single minimal spheres are excluded and the topology of `M` is free, the infimum is `0` for all noninjective `F`; this was shown in the prior run, `prior/solution/solution.md`.)
```
After:
```text
(If only single minimal spheres are excluded and the topology of `M` is free, the infimum is `0` for every noninjective `F` whose data have an exterior; this is the weak-reading result of #18047, `solution/solution.md` in its materials.)
```

### 11. `solution/solution.md`: fix 4, decision 1 (what #18047 proves and what is new here; R1 and R2 are #18047's reviews)
Before:
```text
*Relative to the prior run* (`prior/`): that run treated the weak reading (no *single* immersed minimal sphere encloses `∂M`, free topology). There a body can be hidden behind a handle, and the infimum is `0` for every noninjective `F`. Theorems P and Q and the dichotomy are new. Theorems 2 and 3 were drafted in the prior run, but their reviews had not been finished; they have now been reviewed (`reviews/review_R1_theorem2.md`, `reviews/review_R2_theorem3.md`).
```
After:
```text
*Relative to our accepted issue #18047* (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437): it proves Theorem 1, Theorem 2 (the contact case in reading (S): infimum `0`, not attained, for every `F` injective on the open ball with `H > 0`, and under (A) or (B)) and Theorem 3, and, in the weak reading (no *single* immersed minimal sphere encloses `∂M`, free topology), that the infimum is `0` whenever an exterior exists, because a body can be hidden behind a handle. It leaves interior overlaps with `H > 0` in reading (S) open. New here: Theorems P and Q, and, with Theorem 2 of #18047, the dichotomy. (The reviews of Theorems 2 and 3, R1 and R2, are part of #18047.)
```

### 12. `solution/solution.md`: fix 13 (attribution)
Before:
```text
Theorem 2 covers all contact immersions with `H > 0`, for example a hook around a rod, where no such field exists.
```
After:
```text
Theorem 2 (#18047) covers all contact immersions with `H > 0`, for example a hook around a rod, where no such field exists.
```

### 13. `solution/solution.md`: fix 3 (credit to #16152 for the method of the upper bound of Theorem Q)
Before:
```text
- Theorem Q (two-sided bound) has no counterpart there.
```
After:
```text
- Theorem Q (two-sided bound) has no counterpart there as a statement. But the construction of its upper bound is the method of the proof of #Theorem 1 (#16152, §3 and §§4.1-4.3): a locally rigid separation of the sheets with fixed support; the first-order moments vanish, so that the mass is `O(t²)` (#16152, (8)-(9)); the supported right inverse of the double divergence of [MOT]; and the `|x|²` test for closed minimal surfaces of #16152, §4.3. Here it is applied to `C³`-perturbations that overlap. `F_0` satisfies condition (1) of #16152 with `A = 0` and `c = -A_1n_i` near `p_i` (Part C, Step 1).
```

### 14. `solution/solution.md`: fix 10, decision 3 (#5950 is an AI-produced Commons issue)
Before:
```text
The key lemma (Part B) adapts the method of the accepted issue #5950 (a tiny horizon does not touch the filling; there for round data and warped balls) to flat bodies.
```
After:
```text
The key lemma (Part B) adapts the method of the accepted Physics Commons issue #5950 (an AI-produced result; a tiny horizon does not touch the filling; there for round data and warped balls) to flat bodies.
```

### 15. `solution/solution.md`: fix 4 (contact_case.md is not part of this submission)
Before:
```text
- `theorem1.md`: proof of Theorem 1. `contact_case.md`: Theorems 2 and 3 with proofs.
```
After:
```text
- `theorem1.md`: proof of Theorem 1 (the first run's proof, as in #18047; also #16152, §2). Theorems 2 and 3 with proofs: #18047, `solution/strict_v2.md`.
```

### 16. `solution/solution.md`: fixes 1 and 11 (the run's reviews are not independent; which text each review saw)
Before:
```text
Every proof was read by independent reviewers with a fresh context, who were asked to find the gap: Theorem P by R4 (an earlier form), R5 (Sections 1-2), R6 (statement and Section 3) and R8a (Section 4, exteriors that are not orientable); Lemma NT by R3a, R3b, Lemma NT′ by R5 and R8a; Theorem 2 by R1; Theorem 3 by R2; Theorem Q by R7. None of these reviews found a fatal or major gap in the final form; the minor points were repaired.
```
After:
```text
Every proof was read by reviewing subagents of the run, which were asked to find the gap. They are the same model as the author, each with a fresh context; they are not independent. Theorem P: R4 reviewed an earlier form (a "volume" version of Section 3), R5 Sections 0-2, R6 the statement and Section 3, R8a Section 4 (exteriors that are not orientable). Lemma NT: R3a (Sections 0-5) and R3b (Sections 6-7), on a text before the edits of Section 8 and Lemma NT′; Lemma NT′ (Section 8): R5 and R8a. Theorem Q: R7. (Theorems 2 and 3 were reviewed by R1 and R2 as part of #18047.) None of these reviews found a fatal or major gap; the minor points were repaired. The final texts of Parts A-C (unchanged since 14:02 UTC on 2027-01-01) had no further review by the run.
```

### 17. `solution/solution.md`: fix 4 (attribution)
Before:
```text
2. **Case I when neither (A) nor (B) of `contact_case.md` holds.**
```
After:
```text
2. **Case I when neither (A) nor (B) of #18047 holds.**
```

### 18. `solution/solution.md`: fix 4 (attribution)
Before:
```text
two plates with a sealed cavity, one of them flat (`contact_case.md`, remark at the end of 2.16).
```
After:
```text
two plates with a sealed cavity, one of them flat (#18047, `solution/strict_v2.md`, remark at the end of 2.16).
```

### 19. `solution/solution.md`: fix 14 (the heuristic is not part of the claim)
Before:
```text
*Formal picture for small overlaps (a heuristic; not proved and not used).*
```
After:
```text
*Formal picture for small overlaps (a heuristic; not proved, not used, and not part of the claim).*
```

### 20. `solution/solution.md`: decision 4, fix 6 (NT′ Step 2: precise citation of the maximum principle)
Before:
```text
so the curvature estimates for stable surfaces hold up to `∂Ω`, and a subsequence converges to a `g`-least cycle, which consists of closed embedded minimal surfaces in `Ω`.
```
After:
```text
so the curvature estimates for stable surfaces hold up to `∂Ω`, and a subsequence converges to a `g`-least cycle, which consists of closed embedded minimal surfaces in `Ω`. [Added during the preparation of this submission: the two maximum principles used here are those of B. White [Wh], as applied in #5950, Lemma 4.5. For `g_n` the boundary is strongly 2-convex, and a cycle of least `g_n`-area minimises area to first order, so its support does not meet `∂Ω` [Wh, Theorem 1]; and a stationary integral varifold in a manifold whose boundary is mean convex and connected either does not meet the boundary or contains all of it, with vanishing mean curvature there, and it splits into a part on the boundary and a part disjoint from it [Wh, Theorem 4], applied to each component `S_j` as in #5950, Lemma 4.5.]
```

### 21. `solution/solution.md`: fix 3 (credit to #16152 for the construction of Theorem Q)
Before:
```text
There is no hypothesis on the sign of `H`.

**Corollary (two-sided bound).**
```
After:
```text
There is no hypothesis on the sign of `H`.

*Credit.* [Added during the preparation of this submission.] The construction in C.2 follows the proof of Theorem 1 of the accepted Physics Commons issue #16152 (its §3 and §§4.1-4.3): a locally rigid separation of the sheets with fixed support; the first-order moments vanish, so that the mass is `O(t²)` (its (8)-(9)); the supported right inverse of the double divergence of [MOT]; and the `|x|²` test for closed minimal surfaces (its §4.3). Here it is applied to `C³`-perturbations `F_d` that overlap. `F_0` satisfies condition (1) of #16152 with `A = 0` and `c = -A_1n_i` near `p_i` (Step 1).

**Corollary (two-sided bound).**
```

### 22. `solution/solution.md`: decision 3 (sources of the run are not included; #18047 cited at its pinned materials)
Before:
```text
Opened in this run or in the prior run (arXiv versions; copies of the sources are in `sources/` and `prior/sources/`):
```
After:
```text
Opened in the run or in the first run (arXiv versions; the run's copies of the sources are not part of this submission):
```

### 23. `solution/solution.md`: fix 10, decision 3 (#5950 is AI-produced); fix 4 (Theorems 2 and 3: #18047)
Before:
```text
Its Theorem 2.1 is the model of Part B; its Lemmas 4.3 and 4.5 are quoted in Parts A and B.
- The references of `contact_case.md` are listed there.
```
After:
```text
Its Theorem 2.1 is the model of Part B; its Lemmas 4.3 and 4.5 are quoted in Parts A and B. It is an AI-produced and AI-checked Commons result.
- Physics Commons issue #18047 (accepted; our earlier submission on PC-6437), materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437. Theorems 1, 2 and 3 and the weak reading; the references of Theorems 2 and 3 are listed in its `solution/strict_v2.md`, Section 4.
```

### 24. `solution/solution.md`: fix 9, decision 3 (BKKS opened during the preparation); decision 4 (White)
Before:
```text
Quoted through [DS] or #5950, original not opened: [BKKS] H. Bray, D. Kazaras, M. Khuri, D. Stern, *Harmonic functions and the mass of 3-dimensional asymptotically flat Riemannian manifolds*; D. Stern, *Scalar curvature and harmonic maps to S^1*, arXiv 1908.09754.
```
After:
```text
Opened during the preparation of this submission (not by the run):

- [BKKS] H. Bray, D. Kazaras, M. Khuri, D. Stern, *Harmonic functions and the mass of 3-dimensional asymptotically flat Riemannian manifolds*, arXiv 1911.06754, <https://arxiv.org/abs/1911.06754>. Theorem 1.2 (the mass inequality on the exterior region with Neumann conditions), used through [DS].
- [Wh] B. White, *The maximum principle for minimal varieties of arbitrary codimension*, Comm. Anal. Geom. 18 (2010), arXiv 0906.0189, <https://arxiv.org/abs/0906.0189>. Theorems 1 and 4, cited in Part B, Section 8.

Quoted through [DS] or #5950, original not opened: D. Stern, *Scalar curvature and harmonic maps to S^1*, arXiv 1908.09754.
```

### 25. `solution/comparison_16152.md`: fix 4 (Theorems 2 and 3 are #18047's)
Before:
```text
Theorem numbers with a `#` belong to #16152, the others to `solution.md` and `contact_case.md`.
```
After:
```text
Theorem numbers with a `#` belong to #16152, the others to `solution.md` (Theorems 2 and 3: #18047, `solution/strict_v2.md` in its materials).
```

### 26. `solution/comparison_16152.md`: the name used in #18047 for reading (S)
Before:
```text
Hence the exact data of the hook have strictly admissible exteriors of arbitrarily small mass,
```
After:
```text
Hence the exact data of the hook have (S)-admissible exteriors of arbitrarily small mass,
```

### 27. `solution/comparison_16152.md`: fix 3 (credit to #16152 for the construction of Theorem Q)
Before:
```text
Theorem Q (exteriors of mass `<= Cd²` for overlaps of depth `d`; so the exponent is optimal) has no counterpart in #16152. The exteriors in Theorem Q are obtained by a method close to the one of #Theorem 1 (rigid displacement near the contact points, correction of the scalar curvature by a compactly supported tensor and a conformal factor).
```
After:
```text
Theorem Q (exteriors of mass `<= Cd²` for overlaps of depth `d`; so the exponent is optimal) has no counterpart in #16152 as a statement. Its exteriors are obtained by the method of the proof of #Theorem 1 (#Section 3 and #Sections 4.1-4.3): locally rigid separation of the sheets with fixed support; the first-order moments vanish, so that the mass is `O(t²)` (#(8)-(9)); the supported right inverse of the double divergence of Mao-Oh-Tao; and the `|x|²` test for closed minimal surfaces (#4.3). Theorem Q applies this method to `C³`-perturbations that overlap; `F_0` satisfies condition (1) with `A = 0` and `c = -A_1n_i` near `p_i`. [Added during the preparation of this submission.]
```

### 28. `solution/novelty_check.md`: fix 5 (the constant of the bound is not computed)
Before:
```text
So Theorem P (positivity with an explicit bound, readings (S) and (U)),
```
After:
```text
So Theorem P (positivity with a quantitative bound, whose absolute constant is not computed, readings (S) and (U)),
```

### 29. `solution/novelty_check.md`: fix 5 (the constant of the bound is not computed)
Before:
```text
excludes only minimal surfaces that enclose `∂M`, and gives an explicit bound.
```
After:
```text
excludes only minimal surfaces that enclose `∂M`, and gives a quantitative bound (with an absolute constant that is not computed).
```

### 30. `solution/solution.md`: a reference to the run's `code/README.md`, which is not part of this submission (found in the audit)
Before:
```text
Scripts (in `code/`): see `code/README.md`.
```
After:
```text
Scripts (in `code/`): see `README.md`, "How to reproduce".
```

## 2. Container path

The absolute path of the run's working directory in its container was removed: the prefix before relative paths
is dropped, so that the paths are relative to the run folder. Files and numbers of occurrences:

- `reviews/review_R3a_lemmaNT_sec0-5.md`: 2
- `reviews/review_R3b_lemmaNT_sec6-7.md`: 2
- `reviews/review_R4_theoremP.md`: 1
- `reviews/review_R5_theoremP_E.md`: 2
- `reviews/review_R6_theoremP_sec3.md`: 3
- `reviews/review_R7_theoremQ.md`: 2

## 3. Header notes

Every file of `solution/` and `reviews/` has a header note above the run's text (separated by a line); the
scripts in `code/` have none.

## 4. New files

`README.md`, `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `code/requirements.txt`, `reviews/README.md`, `trace/`.

## 5. Not included

- The run's drafts (`drafts/theoremP.md`, `lemmaNT.md`, `theoremQ.md` are Parts A, B and C of `solution/solution.md`,
  built by the run's `code/build_solution.py`; their earlier versions and backups), `solution/contact_case.md` (the
  run's text of the contact case; Theorems 2 and 3 are the results of #18047 and are cited there), the run's
  `solution/parts/` (the header and the references of `solution.md`) and `solution/code/` (copies of the scripts).
- The run's `log.md`, `plan.md`, `status.json`, `README.md` and `task.md`, `explore/`, the other scripts in `code/`
  (editing, build and search scripts) and the reports R1 and R2 (part of #18047).
- `sources/` (third-party texts and saved search answers) and the reviews' input copies and scratch folders.
- The first run's folder, which the follow-up run had as `prior/`: its files and its trace are in #18047's materials.
