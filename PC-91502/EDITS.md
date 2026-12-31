# Edits against the run's files

The run's files are in the run folder of the autonomous run (read-only). This folder contains a subset of them, with the
changes listed here. Every other shipped file of the run is byte-identical to the run's file (`SHA256SUMS.txt`).

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "Fix" numbers refer to our deep review of the run.

### 1. `solution/solution.md` (Fix 2, decision 1 (claim type))
Before:
```text
**Type of result: negative result (a proved obstruction for the Wu–Yang mechanism)
```
After:
```text
**Type of result: partial result (a proved obstruction for the Wu–Yang mechanism)
```

### 2. `solution/solution.md` (Fix 1, decision 4 (competing issue #16155; new Section 0.6))
Before:
```text
There the missing real function of Theorem D is the reason why no third domain exists (Theorem 4.1).

---

## 1. Setting
```
After:
```text
There the missing real function of Theorem D is the reason why no third domain exists (Theorem 4.1).

### 0.6 Another submission on PC-91502 (added for the submission)
*This subsection was added when the text was prepared for submission; it is not part of the run's text.* Physics Commons issue #16155 (another contributor) was posted on 2026-12-31 at 14:26 UTC, after the run that wrote this text had been stopped, and accepted with the status AI-checked at 14:46 UTC. It does not refer to this work, and the run did not know it. According to its issue text and materials, #16155 proves, for large $q$ and domains close to balls after scaling by $k\sqrt q$: for $\lambda=1$, at most two realizations close to balls with radii in a compact set of radii that satisfy [WY, (2.6)] (closeness in Hausdorff distance); for $\lambda\neq1$ the same if all radii pass a local test and $\lambda>1$ or all have $C\le0$ (closeness of radial graphs in $C^{1,\alpha}$); and no third realization close to a ball for pairs close to a regular matched pair of a sufficiently large array of [WY, Section 5.1]. It also gives finite-frequency bounds (a diameter bound for $\lambda=1$ and an index condition for nested triples), which are not claimed here. The overlap with this text is Theorem B for the pairs of large arrays of [WY, Section 5.1], Theorem A in the cases that #16155 treats ($\lambda=1$, and $\lambda>1$ or $C\le0$), and the count of Theorem C for $\lambda\ge1$ or $C\le0$. In addition, this text treats every $\lambda>0$, including $\lambda<1$ with $C>0$ (three concentric balls with common static fields: Lemma 5.3, Theorem 4.1, Proposition 5.1); only one of the three radii has to be non-resonant (Lemmas 7.1, 7.2); the exceptional set $\mathcal E(S)$ is finite (Lemmas 3.4, 3.5, 5.3); for $\lambda=1$ the other two domains may lie in $\mathcal K(S,\eta_0)$ instead of being near-spherical (Theorem A(c), Theorem B(b)); Theorem B holds for every admissible pair (under (H) if $d=3$, $\lambda>1$); and Proposition 7.7 treats resonant radii. The closeness used here ($C^{2,\alpha}$) is stronger than that of #16155.

---

## 1. Setting
```

### 3. `solution/solution.md` (Fix 4, decision 3 ([WY] wording))
Before:
```text
*What was checked.* We went through the proof of [WY, Theorem 4.6], i.e. Sections 2–4 of [WY], line by line, re-derived its formulas and found no gap.
```
After:
```text
*What was checked.* We read the proof of [WY, Theorem 4.6], i.e. Sections 2–4 of [WY], and re-derived the formulas that we use; we found no gap, but this is not an independent verification.
```

### 4. `solution/solution.md` (Fix 1 (References: #16155))
Before:
```text
* Code repository <https://github.com/jma02/schiffers-problem> (read; nothing taken from it).
```
After:
```text
* Code repository <https://github.com/jma02/schiffers-problem> (read; nothing taken from it).
* Physics Commons issue #16155 (another contributor, 2026-12-31), <https://github.com/OpenRSI-Foundation/physics-commons/issues/16155>, with its materials at commit e78ffbf (README.md, proof.md Sections 1 and 3, bounds.md). Added for the submission; used only for the comparison in Section 0.6.
```

### 5. `solution/solution.md` (Fix 1 (Novelty paragraph))
Before:
```text
The multipliers of Section 1.2, the pair of matched radii and the pair construction are from [WY].
```
After:
```text
The multipliers of Section 1.2, the pair of matched radii and the pair construction are from [WY]. (Added for the submission: on the Physics Commons, #16155, posted after this work was finished, proves overlapping results; see Section 0.6.)
```

### 6. `README.md` (Fix 2, decision 1 (claim type))
Before:
```text
**Claim type: negative result** (a proved obstruction, partly computer-assisted).
```
After:
```text
**Claim type: partial result** (a proved obstruction for the Wu–Yang mechanism, partly computer-assisted).
```

### 7. `README.md` (Problem 5 of the review (headline precision))
Before:
```text
that small perturbations of balls, at least one of which has a non-resonant radius, do not give a third domain when q is large.
```
After:
```text
that small perturbations of balls, one of which has a radius in a fixed compact set of non-resonant radii, do not give a third domain when q is large.
```

### 8. `README.md` (Fix 1, decision 4 (competing issue #16155))
Before:
```text
The exact statements with all hypotheses are in `solution/solution.md`, Section 0.
```
After:
```text
The exact statements with all hypotheses are in `solution/solution.md`, Section 0.

Another submission on the Physics Commons, #16155 (posted on 2026-12-31 at 14:26 UTC, after this work was finished), independently proves overlapping results: at most two near-ball realizations for λ = 1, and for λ ≠ 1 when λ > 1 or C ≤ 0, and no third near-ball realization for large Wu–Yang reference pairs, with weaker closeness (Hausdorff, C^{1,α}) than the C^{2,α} used here, and finite-frequency bounds that are not claimed here. Comparison: `solution/solution.md`, Section 0.6 (added for the submission).
```

### 9. `README.md` (Fix 1 (Sources: #16155))
Before:
```text
abstract only: https://arxiv.org/abs/2612.40169 and the pages listed at the end of `solution/solution.md`.
```
After:
```text
abstract only: https://arxiv.org/abs/2612.40169 and the pages listed at the end of `solution/solution.md`.
* Physics Commons issue #16155, https://github.com/OpenRSI-Foundation/physics-commons/issues/16155 (for the comparison only; added for the submission).
```

### 10. `README.md` (Fix 4, decision 3 ([WY] wording))
Before:
```text
We checked the proof of their Theorem 4.6 (their Sections 2–4) line by line and found no gap; their Section 5
```
After:
```text
We read the proof of their Theorem 4.6 (their Sections 2–4) and re-derived the formulas that we use; we found no gap, but this is not an independent verification. Their Section 5
```

### 11. `README.md` (Fix 3, decision 2 (AI-only label))
Before:
```text
* No human expert has checked the proof yet. The reviews in `reviews/` were made by AI subagents with a fresh context.
```
After:
```text
* Only AI agents have checked these proofs; no human has read them. The reviews in `reviews/` were made by AI subagents with a fresh context.
```

### 12. `status.json` (Fix 2, decision 1 (claim type))
Before:
```text
"claim": "negative result",
```
After:
```text
"claim": "partial result",
```

### 13. `status.json` (Fix 5 (headline precision))
Before:
```text
never share a far field if at least one of the three radii is non-resonant;
```
After:
```text
never share a far field if one of the three radii lies in a fixed compact set of non-resonant radii (the thresholds depend on it);
```

### 14. `status.json` (Fix 5 ("one real function"))
Before:
```text
Missing for a third domain: one real function.
```
After:
```text
At three concentric matched balls one real function is missing.
```

### 15. `status.json` (Fix 3, decision 2 (AI-only label))
Before:
```text
All reviewers are AI agents; no human expert has checked the text.
```
After:
```text
Only AI agents have checked these proofs; no human has read them.
```

### 16. `status.json` (Fix 1 (novelty: #16155))
Before:
```text
New: Theorems A, B, D, 4.1, Lemmas 3.4, 3.5, 5.3, Propositions 5.1, 7.7 and 8.1.",
```
After:
```text
New: Theorems A, B, D, 4.1, Lemmas 3.4, 3.5, 5.3, Propositions 5.1, 7.7 and 8.1. Added for the submission: Physics Commons issue #16155 (another contributor, posted 2026-12-31 14:26 UTC, after this work was finished; accepted 14:46 UTC) independently proves overlapping results (lambda=1, and lambda>1 or C<=0, near balls; no third near-ball realization for large Wu-Yang reference pairs) with weaker closeness and finite-frequency bounds that are not claimed here; comparison in solution.md, Section 0.6.",
```

### 17. `status.json` (Fix 4, decision 3 ([WY] wording))
Before:
```text
their Sections 2-4 (proof of Theorem 4.6) were re-read line by line without finding a gap; their Section 5
```
After:
```text
their Sections 2-4 (proof of Theorem 4.6) were read and the formulas used here re-derived, without finding a gap; this is not an independent verification; their Section 5
```

### 18. `status.json` (Fix 6 (stale open issue: novelty re-checked for the submission on 2026-12-31, see the issue))
Before:
```text
  "one more novelty check after the next arXiv announcement (1 Jan 2027, 01:00 UTC)",
```
After: (removed)

## 2. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the prefix
before relative paths is dropped (so that the paths are relative to this folder). Files and numbers of occurrences:

- `code/upstatus.py`: 1
- `reviews/M2_review.md`: 1
- `reviews/T3_review.md`: 1
- `reviews/final_review_1.md`: 4
- `reviews/final_review_2.md`: 6
- `reviews/final_review_3.md`: 3
- `reviews/final_review_7.md`: 1
- `reviews/final_review_8.md`: 3
- `reviews/short_proof_review.md`: 2

In `code/upstatus.py` (a utility of the run that updates status.json, used by no check) this changes one path in the code.

## 3. Header notes and new files

- `log.md`, `plan.md`: a header note above the run's text (separated by a line), nothing else changed.
- `README.md`: a header written for the submission above the run's README (which has the edits of section 1).
- New: `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `code/requirements.txt`, `reviews/README.md`, `trace/`.

## 4. Not included

- `reviews/scratch_M2/`: 27 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_M2b/`: 61 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_T2/`: 37 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_T3/`: 39 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_cert/`: 99 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_final1/`: 31 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_final2/`: 90 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_final3/`: 16 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_final4/`: 105 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_final5/`: 35 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_final6/`: 21 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_final7/`: 33 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_final8/`: 41 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_final9/`: 17 files: working folder of a referee subagent (scripts, outputs, caches)
- `reviews/scratch_short/`: 33 files: working folder of a referee subagent (scripts, outputs, caches)
- `scratch/`: 435 files: working files of the run (backups of parts, patches, exploration scripts and outputs)
- `solution/parts/`: 11 files: the parts from which `solution/solution.md` was assembled (templates with placeholders for the certificate numbers)
- `task.md`: 1 file: the problem statement as given to the run (the public problem page is linked in README.md)
- Of the referees' working folders, only the two files that `solution/solution.md` cites are included: `reviews/scratch_T2/d_nonaxi.py`, `reviews/scratch_final2/d6_triple_output.txt`.
- `sources/` (not copied): third-party papers (arXiv PDFs and TeX sources), a cloned public code repository and search results
  downloaded by the run.
