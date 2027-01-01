# Edits against the run's files

The run's files are in the run folder of the autonomous run (read-only). This folder contains a part of them (section 5),
with the changes listed here. Every other file of the run that is included is byte-identical to the run's file
(`SHA256SUMS.txt`).

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "Fix" numbers refer to our deep review of
the run, "decision" numbers to our instructions for the packaging; "human check" is our check of three works that the
run had seen only as abstracts, opened after the run. No edit changes a formula in code font of sections 5.2-5.5 or a
table or list of sections 1, 2, 3 and 6 of `solution/solution.md`, which `verify.py` and `second_proof.py` read; both
pass on the edited text (`check_output.txt`).

### 1.1. `README.md` (work order "The run's reviews": the reviews are subagents of the same model, not independent)
Before:
```text
Two follow-up reviews with fresh context found no gap
```
After:
```text
Two follow-up reviews with fresh context (subagents of the run, of the same model, so not independent) found no gap
```

### 1.2. `README.md` (Fix 1, decision 3 (outcome of the human check: three works opened and compared after the run))
Before:
```text
and some recent works could not be compared (see Limitations).
```
After:
```text
and three recent works that the run knew only from their abstracts were compared only after the run (see Limitations).
```

### 1.3. `README.md` (Fix 5, decision 4 ("not implied by the published inequalities compared" for F and C))
Before:
```text
New are this conclusion, two explicit five-variable inequalities that prove it with finite certificates, and the complete certified table.
```
After:
```text
New are this conclusion, two explicit five-variable inequalities that prove it with finite certificates and are not implied by the published inequalities compared (section 7 of `solution/solution.md`), and the complete certified table.
```

### 1.4. `README.md` (Fix 5, decision 4 (the six types: the published Matúš inequality E1 and [4cI]))
Before:
```text
they are excluded by a published conditional inequality, so this is not claimed as new.
```
After:
```text
they violate the published Matúš inequality E1 (s = 2, as quoted in arXiv:1104.3602) and the conditional inequality [4cI] of arXiv:2012.04092, so this is not claimed as new.
```

### 1.5. `README.md` (Fix 5, decision 4 (no unqualified "new" for F and C))
Before:
```text
(F and C are claimed as new; J is a routine
```
After:
```text
(F and C are not implied by the published inequalities compared in section 7 of `solution/solution.md`; J is a routine
```

### 1.6. `README.md` (work order "The run's reviews" (same model, not independent))
Before:
```text
`reviews/`: fresh-context reviews.
```
After:
```text
`reviews/`: fresh-context reviews by subagents of the run (same model, not independent).
```

### 1.7. `README.md` (Fixes 1-3, decisions 2 and 3 (label rule; outcome of the human check; unopened works and #1285 removed))
Before:
```text
The reviews were written by AI agents with a fresh context; no human has checked this work yet. Three preprints on hexagonmath.org were not opened (the site was not allowed) and must be compared by a human before priority is claimed: 2612.07371, 2612.08293 and 2612.02554 (Berta, Fanizza and Fraser on the quantum entropy cone). Some recent works on Zenodo are known to me only from their abstracts (list in `solution/solution.md`, section 7). Issue #1285 (PC-5402) returned HTTP 404 and could not be read.
```
After:
```text
The reviews were written by AI agents with a fresh context, subagents of the run of the same model, so they are not independent. Three recent works that the run knew only from their abstracts were opened after the run and compared; none of them changes the result (`solution/solution.md`, section 7, "Also compared").
```

### 1.8. `solution/solution.md` (Fix 5, decision 4 (no unqualified "new" for F and C; section 1))
Before:
```text
It is proved twice: by two new inequalities (5.3, 5.4), and by a short argument from published results (5.5).
```
After:
```text
It is proved twice: by two inequalities (5.3, 5.4) that are not implied by the published inequalities compared in section 7, and by a short argument from published results (5.5).
```

### 1.9. `solution/solution.md` (Fix 5, decision 4 (no unqualified "new" for F; section 5.3, text outside code font))
Before:
```text
What is new is the unconditional inequality F with explicit constants.
```
After:
```text
What is added here is the unconditional inequality F with explicit constants, which is not implied by the published inequalities compared in section 7.
```

### 1.10. `solution/solution.md` (Fix 5, decision 4 (the six types: the published Matúš inequality E1 and [4cI]; section 7))
Before:
```text
They violate the conditional Ingleton inequality called [4cI] in arXiv:2012.04092 for suitable groups of variables (`search/rule_i2.py`).
```
After:
```text
They violate the published Matúš inequality E1 (the case s=2 of the first list that arXiv:1104.3602 quotes from Matúš; see 5.1 and the table of section 6), and also the conditional Ingleton inequality called [4cI] in arXiv:2012.04092 for suitable groups of variables (`search/rule_i2.py`).
```

### 1.11. `solution/solution.md` (Fix 1, decision 3, human check (c): the "Not compared" paragraphs, the unopened works and the sentence on the task description replaced by the outcome of the check)
Before:
```text
*Not compared; to be checked by a human before priority is claimed.* Some works of 2026 are not on arXiv. Of these I know only the abstracts shown by Semantic Scholar:

* M. Berta, M. Fanizza, T. C. Fraser, "The quantum entropy cone beyond strong sub-additivity" (hexagonmath.org 2612.02554). This is the closest one: its linear inequalities for five-party quantum entropies also hold for five classical variables. The abstract does not say what they give for the extreme rays of Γ₅.
* J.-H. Yeo, "Irredundancy and Extremal Staircases in Five-Variable Information Inequalities" (doi 10.5281/zenodo.25575366, hexagonmath.org 2612.07371): which members of the two families of arXiv:2512.23316 are necessary. These families do not exclude the four types (see item 2).
* J.-H. Yeo, "Matúš Inequalities and Book Extensions in Polymatroid Rank Completion" (doi 10.5281/zenodo.25575717) and "Information in Conditional Copies and Approximation of Overlapping Entropy Profiles" (doi 10.5281/zenodo.25575490); "Dfr", "A five-variable threshold for non-Shannon constraints on pairwise entropies" (doi 10.5281/zenodo.25634353); C. Padró, "Tensor product of polymatroids and linear rank inequalities on five and six variables" (doi 10.5281/zenodo.25684825).
* On four variables: J. Chandler, "The almost-entropic cone of four random variables is not semialgebraic" (doi 10.5281/zenodo.25218743); J. Montoya, "The Departure from Linearity" (doi 10.5281/zenodo.25496934); Y.-F. Li, "Ingleton Stability and Induced Matchings of Linear Size: A Converse for Palette Parity Laws" (doi 10.5281/zenodo.25694516).

No abstract mentions the extreme rays of Γ₅. The task description also names the preprint 2612.08293 on hexagonmath.org, on conditional copies. It may be the paper of J.-H. Yeo with "Conditional Copies" in its title, but I could not check this. The rules of this work did not allow me to open hexagonmath.org.
```
After:
```text
*Also compared (opened after the run; this paragraph was added for the submission).* Three works that the run knew only from their abstracts on Semantic Scholar were opened after the run, for this submission. Their linear inequalities were evaluated exactly on the nine types of section 6 (representatives and the registered vectors of PC-5395) for all groupings. None of the three mentions the extreme rays of Γ₅, and none of their inequalities excludes any of the nine types:

* J. Yeo, "Information in conditional copies and approximation of overlapping entropy profiles" (doi 10.5281/zenodo.25575490): bounds the information shared by two conditional copies and uses the MMRV inequality with n=2 to bound how closely almost entropic five-variable profiles can fit two overlapping entropy tables. Its only non-Shannon linear inequality for entropies is the MMRV inequality of 5.1 (and a weaker form of it), obtained there from one conditional copy; it also states the Ingleton inequality, for the linear cone only.
* J. Yeo, "Matúš inequalities and book extensions in polymatroid rank completion" (doi 10.5281/zenodo.25575717): how many book pages are needed in five-label rank-completion problems. Its inequalities (the Ingleton expression, the two Matúš series and Csirmaz's book inequalities) are four-variable inequalities applied to groups of variables, so by section 6 none of them excludes any of the nine types.
* DFR, "A five-variable threshold for non-Shannon constraints on pairwise entropies" (doi 10.5281/zenodo.25634353): the projections of Γ_n and of the closure of Γ_n* to the entropies of single variables and pairs agree exactly for n≤4. Its five-variable inequality is Zhang–Yeung plus Shannon terms.
```

### 1.12. `solution/solution.md` (Fix 3, decision 3 (#1285 does not exist; section 7))
Before:
```text
 #1285 (PC-5402) returned HTTP 404 and could not be read.
```
After: (removed)

### 1.13. `solution/solution.md` (work order "The run's reviews" (same model, not independent; section 8))
Before:
```text
*Independent checks by the reviewers* (AI agents with a fresh context and their own programs; reports in `reviews/`)
```
After:
```text
*Checks by the reviewers* (AI agents with a fresh context and their own programs; subagents of the run of the same model, so not independent; reports in `reviews/`)
```

### 1.14. `solution/solution.md` (Fix 2, decision 2 (full-solution label rule; section 9))
Before:
```text
* The reviews in `reviews/` were written by AI agents. No human has checked this work yet.
```
After:
```text
* The reviews in `reviews/` were written by AI agents with a fresh context, subagents of the run of the same model, so they are not independent.
```

### 1.15. `solution/solution.md` (human check (c), decision "mark the three in Sources as opened by us after the run")
Before:
```text
(folder pc-5401, commit 0a8463de, proof.md).
```
After:
```text
(folder pc-5401, commit 0a8463de, proof.md). Opened after the run, for this submission (not by the run): the three works under "Also compared" in section 7 (doi 10.5281/zenodo.25575490, 10.5281/zenodo.25575717, 10.5281/zenodo.25634353).
```

## 2. `status.json`

Edited as JSON and written in the run's format (`json.dumps(indent=1)`, no final newline, ASCII only).

- `verified` (Fix 2, decision 2 (label rule: last sentence removed) and the work order (same-model reviews, not independent)). Before:
```text
"verify.py (standard library, exact integers) checks every certificate, every relation displayed in the proofs of J, F and C, the ray lists, the counts and the printed tables; its self test rejects tampered inputs. The list of rays is complete by closure under adjacency (383,289 neighbours, local cones computed by two programs). A full rebuild from scratch gives byte-identical data files. Seven fresh-context reviews by AI agents: three of the first version, two of the corrected version, two of the later changes. None found an error in theorem, proofs or data. The first literature review did find a false statement about the literature and a too strong novelty claim; both were corrected before the claim was made. The two follow-up reviews say that the claim 'full solution' is justified (reviews/review_followup_text.md, reviews/review_followup_code.md), and the two checks of the later changes confirm it (reviews/review_final_changes.md, reviews/review_last_corrections.md). The five small points of the last report (layout check of the printed tables, one control of a comparison program, description of the reviews) were corrected afterwards (reviews/response_to_followup.md) and not reviewed again; no inequality, certificate, vector or status changed after the two follow-up reviews. No human has checked the work yet."
```
- `novelty` (Fix 5, decision 4 (F and C "not implied by the published inequalities compared"; the six types by E1 and [4cI])). Before:
```text
"New, as far as I found: types 333, 419, 612 and 1313 are not almost entropic (the PC-5395 repository calls this open), the inequalities F and C that prove it with finite certificates, and the complete certified table. The step is short: it also follows in a few lines from Corollary G of arXiv:2512.02767 and the known arguments for entropy vectors (issue #504, PC-5395 repository). Known before: the entropic half, 1,165 exclusions and type 874 (with five more types from arXiv:2402.14053); six further types follow from the published inequality [4cI] and are not claimed."
```
- `open_issues` (Fixes 1 and 3, decision 3: entry 1 (unopened hexagonmath.org and Zenodo works) replaced by the outcome of the human check, which is in solution.md section 7; entry 2 (#1285, which does not exist) removed; nothing remains open). Before:
```text
["hexagonmath.org preprints 2612.02554 (Berta, Fanizza, Fraser: quantum entropy cone), 2612.07371 and 2612.08293 were not opened (site not allowed), and some Zenodo works are known only from their abstracts (solution/solution.md, section 7); a human must compare them before priority is claimed", "issue #1285 (PC-5402) returns HTTP 404 and could not be read"]
```

## 3. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the
prefix before relative paths is dropped, so that the paths are relative to the run folder, and the path itself, where
it stands alone, is written `<run folder>`. Files and numbers of occurrences (prefix dropped, path replaced):

- `reviews/review_data.md`: 1, 0
- `reviews/review_followup_code.md`: 1, 0
- `reviews/review_followup_text.md`: 2, 0
- `reviews/review_literature.md`: 1, 0
- `reviews/review_proofs.md`: 5, 0

No other shipped file contained the path (the two stale scripts that did are not included, section 5).

## 4. Header notes and new files

- `log.md`, `plan.md`: a header note above the run's text (separated by a line), nothing else changed.
- `README.md`: a header written for the submission above the run's README (which has the edits of section 1).
- New: `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `reviews/README.md` (index of the reports and header note),
  `solution/requirements.txt` (the versions the run used), `trace/`.

## 5. Not included

- `sources/`: the downloads of the run (third-party papers as arXiv source files and abstract pages, search results,
  copies of Physics Commons issue texts and clones of two GitHub repositories). The parts read are listed at the end of
  `solution/solution.md`.
- `work/`: working files of the run and of its referees (drafts, scratch programs, rebuilds, downloads), 274 MB.
- The catalogue file `rays_all.json` of Boege, Bolt and Studený (third-party; `reproduce.sh` says where to get it).
- From `solution/`, files that no command uses (deep review, Fix 6): `search/make_inequalities.py` and `search/classify.py`
  (earlier versions that refer to the run's working folder), `linear/findrep2.py`, `linear/findrepp.py`, `linear/gf2_a.json`,
  `linear/gfp_a.json` (an earlier search for representations and its output), the compiled programs `enum/dd` and
  `search/simplest` (`reproduce.sh` and `extra_checks.sh` compile them from `enum/dd.c` and `search/simplest.c`), and the
  `__pycache__/` folders.
- The runner prompt of the run (see `trace/README.md`).
