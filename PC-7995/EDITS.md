# Edits against the run's files

The run's files are in the run folder of the autonomous run (read-only). This folder contains a part of them (section 5),
with the changes listed here. Every other file of the run that is included is byte-identical to the run's file
(`SHA256SUMS.txt`). `reviews/versions/solution_v14_2107Z.md` is the run's final text `solution/solution.md`, unedited.

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "Fix" numbers refer to our deep review of
the run, "decision" numbers to our instructions for the packaging.

### 1. `README.md` (work order: the run's referees are subagents of the same model; say so where they are mentioned)
Before:
```text
The proof was reviewed by separate AI instances with a fresh context (`reviews/`).
```
After:
```text
The proof was reviewed by separate AI instances with a fresh context, subagents of the run of the same model and so not independent (`reviews/`).
```

### 2. `README.md` (decision 2, delta fix 4 (full-solution label rule))
Before:
```text
 **No human has checked the proof so far.**
```
After: (removed)

### 3. `README.md` (Fix 3 (Schwarzschild-time slices; other slices only in Theorem C and Corollary 7.7))
Before:
```text
Then every sufficiently small spherically symmetric perturbation of matter and metric that satisfies the Einstein constraints keeps a bound exterior matter component for all t ≥ 0.
```
After:
```text
Then every sufficiently small spherically symmetric perturbation of matter and metric that satisfies the Einstein constraints, given on a slice t = 0 of Schwarzschild (polar-areal) time as in 2204.10620, keeps a bound exterior matter component for all t ≥ 0 (other slices: Theorem C and Corollary 7.7 below, for smooth data and from a time t₁ on).
```

### 4. `README.md` (decision 1, Fix 2, delta fix 1 (overclaim "all shells of the family"))
Before:
```text
(persistence, explicit constants, all shells of the family)
```
After:
```text
(persistence, explicit constants, all sufficiently small shells (M^δ ≤ η₀/2), any profile with (Φ1), (Φ3))
```

### 5. `README.md` (Fix 4 (Theorem C and Corollary 7.7 as an extension))
Before:
```text
* **Theorem C.** The same holds,
```
After:
```text
* **Theorem C (an extension, not part of the answer; it uses the proof, not the statement, of Theorem 1 of Dafermos–Rendall, gr-qc/0411075, and for Corollary 7.7 an adapted form of their Proposition 2).** The same holds,
```

### 6. `solution/solution.md` (decision 3, Fix 6, delta fix 3 (first person, §9))
Before:
```text
I read the proof of #2442 in its repository (<https://github.com/bochencs/pc2442-einstein-vlasov-small-redshift-stability>) and the issue texts of the others.
```
After:
```text
The proof of #2442 was read in its repository (<https://github.com/bochencs/pc2442-einstein-vlasov-small-redshift-stability>), as were the issue texts of the others.
```

### 7. `solution/solution.md` (decision 3, Fix 6 (first person, §9; this paragraph is not in the line list of the delta review))
Before:
```text
are new here, as far as I know. (The form of Lemma 4.3 given here was proposed by the reviewer of an earlier version of this text, see the note at the end of Section 10. I derived it again and checked it independently, see Section 8.)
```
After:
```text
are new here, as far as the novelty search below shows. (The form of Lemma 4.3 given here was proposed by the reviewer of an earlier version of this text, see the note at the end of Section 10. It was derived again and checked independently, see Section 8.)
```

### 8. `solution/solution.md` (decisions 3 and 4, Fix 6, delta fix 3 (first person and the parenthesis on information given to the run, §9))
Before:
```text
**Novelty search.** On 2026-12-31 (14:35–14:41, 15:23–15:27 and 16:35–16:46 UTC) I checked the citing papers of 2204.10620 and 2609.13394 in INSPIRE and Semantic Scholar and ran arXiv searches on Einstein–Vlasov stability, Vlasov matter around black holes, energy–Casimir methods and collisionless shells; the arXiv searches were repeated at 17:59 UTC, the two broadest ones also at 19:37 UTC. I found no paper that answers the question. (According to information I was given, OpenAlex also lists two Zenodo records among the works that cite 2204.10620. I did not open them, and their content is unverified.)
```
After:
```text
**Novelty search.** On 2026-12-31 (14:35–14:41, 15:23–15:27 and 16:35–16:46 UTC) the citing papers of 2204.10620 and 2609.13394 were checked in INSPIRE and Semantic Scholar, and arXiv searches were run on Einstein–Vlasov stability, Vlasov matter around black holes, energy–Casimir methods and collisionless shells; the arXiv searches were repeated at 17:59 UTC, the two broadest ones also at 19:37 UTC. No paper that answers the question was found.
```

### 9. `solution/solution.md` (decision 3, Fix 6, delta fix 3 (first person, §10))
Before:
```text
I read the statements and the proofs of the parts used, but did not re-derive those papers.
```
After:
```text
The statements and the proofs of the parts used were read, but those papers were not re-derived.
```

### 10. `solution/solution.md` (work order: the run's referees are subagents of the same model; say so where they are mentioned (§10))
Before:
```text
Separate instances of the same system reviewed them; each received only the written files.
```
After:
```text
Separate instances of the same system, with a fresh context, reviewed them; they are not independent reviewers. Each received only the written files.
```

### 11. `solution/solution.md` (decision 2, Fix 6, delta fix 4 (full-solution label rule, §10))
Before:
```text
 No human has checked the proofs so far.
```
After: (removed)

## 2. `status.json`

Edited as JSON and written in the run's format (`json.dumps(indent=1)` and a final newline, ASCII only).

- `verified` (decision 2 (label rule: last sentence removed) and the work order (same-model referees, not independent)): the opening words "Reviews by separate AI instances with a fresh context" are followed by ", subagents of the run of the same model and so not independent", and the last sentence is removed. Before:
```text
Reviews by separate AI instances with a fresh context (reports and list in reviews/): the last complete review read version 12 from the first line to the last, beginning with attempts to refute Theorem A and Corollary 1.2, and found no error and no gap; every numbered statement is proved as written, given the cited results (review10_complete.md). The changes from version 12 to version 13 were checked and found correct (review11_changes.md; its seven small corrections have been made), and so were the additions to Section 8 that came after that check (review12_additions.md: range of the radial periods, test of (4.7) along trajectories, bound for the loss of local energy to first order in eta, test of the resolution, second code also for the energy-Casimir distance and for the run beam). Version 14, the final text, differs from version 13 in three places of Section 8, by the corrections that this last review asks for; no theorem and no proof is affected. Earlier reviews: Theorem A (review1_theoremA.md), Theorem B (review1_theoremB.md), Sections 1-6 after the rewrite (review3_core.md), the whole document against task.md (review3_final.md), Theorem C (review2_theoremC.md), the enlarged class of data (review5_dataclass.md), the other initial slices (review6_slices.md, review7_final.md, review8_sec76.md), all edits (review4_changes.md, review9_edits.md). The first round found a serious gap in the first version of Theorem C; that section was replaced. Own checks: Sections 3 to 7 derived again by hand, line by line, after the last complete review (no error found); the basic equations from the metric (13 symbolic checks) and 53 symbolic identities; a mutation test of these two scripts (1568 changed numbers and signs, 24 not noticed, all harmless); the exchange identity (4.6) with random matter to 5e-17; the energy identity (6.4) to 2e-11; the coercivity bound (6.7) at 2e6 random points with r > a_L and no foreign matter; the worst-case coercivity ratio for two profiles; states with the same conserved quantities as the shell and all matter inside r < 5M/2 (the energy budget alone does not suffice); the worst case of the transit lemma to first order in eta (loss at most 1.78 eta/M for every distribution of the matter, largest loss found 1.77 eta/M; proved bound for finite eta 12 eta/M); 6 transit experiments (two of them inside the range of Lemma 4.4); 8 runs of the full nonlinear system to t=3000M (one of them inside the range of Corollary 1.2; four of them repeated with a second code, whose integrator was written by a referee: fractions of bound and lost particles and mass in J agree to 0.006, energy-Casimir distance to 0.7 percent). The numbers of Section 8, except the residuals of the exact identities (4.6) and (6.4) and the test of the resolution, were also recomputed with separate programs (log.md, 2026-12-31 20:01Z and 20:02Z); this led to two corrections of data that no proof uses (outer edge of the grid of the particle code, range of the radial periods). No human has checked the proof.
```

## 3. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the
prefix before relative paths is dropped, so that the paths are relative to the run folder, and the path itself, where
it stands alone, is written `<run folder>`. Files and numbers of occurrences (prefix dropped, path replaced):

- `log.md`: 0, 1
- `reviews/review10_complete.md`: 3, 0
- `reviews/review11_changes.md`: 8, 1
- `reviews/review12_additions.md`: 4, 0
- `reviews/review1_sections2_7_citations.md`: 5, 0
- `reviews/review1_theoremA.md`: 4, 0
- `reviews/review1_theoremB.md`: 2, 0
- `reviews/review2_theoremC.md`: 4, 0
- `reviews/review3_core.md`: 2, 0
- `reviews/review3_final.md`: 11, 0
- `reviews/review4_changes.md`: 1, 0
- `reviews/review7_final.md`: 2, 0
- `reviews/review8_sec76.md`: 1, 0
- `reviews/review9_edits.md`: 3, 0

No script and no file in `reviews/versions/` contained the path.

## 4. Header notes and new files

- `log.md`, `plan.md`, `reviews/README.md`: a header note above the run's text (separated by a line), nothing else changed.
- `README.md`: a header written for the submission above the run's README (which has the edits of section 1).
- New: `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `solution/code/requirements.txt` (the versions the run used), `trace/`.

## 5. Not included

- `sources/`: the downloads of the run (third-party papers as arXiv source files and abstract pages, search results, copies of
  Physics Commons issue texts and of one repository file). The searches are described in `log.md` and in section 9 of
  `solution/solution.md`.
- `scratch/`: working files of the run (drafts, install and consistency scripts, backups of earlier versions) and of its
  referees (their scripts and outputs), 130 MB. Reports and the versions they read are in `reviews/`.
- `solution/code/__pycache__/` (numba and Python caches).
- `solution/data/exchange_both_1e-3.txt`, `solution/data/exchange_in_3e-4.txt`: outputs of an older version of `check_exchange.py` (15:13 and 15:14
  UTC), in another format; no command of the README produces them and no text refers to them.
- The runner prompt of the run (see `trace/README.md`).
