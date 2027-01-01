# Edits against the runs' files

This folder contains files of two autonomous runs (see `README.md`): of the first run as they were at 05:10:59 UTC on
2027-01-01, and of the follow-up run as they were at 09:33:11 UTC on 2027-01-01 (the files `solution/strict_v2.md`,
`solution/comparison_16152.md`, `solution/novelty_check.md`, `code/check_hook_example.py`, `code/fix_strict_v2.py`,
`reviews/review_R1_theorem2.md` and `reviews/review_R2_theorem3.md`; `solution/strict_v2.md` is the follow-up run's
`drafts/strict_v2.md`). They have the changes listed here; section 7 lists what is not included. Every other file of the
runs in this folder is byte-identical to the run's file (`SHA256SUMS.txt`).

## 1. Text edits

Each edit replaces one passage that occurs exactly once in the run's file. "Fix" and "D" numbers refer to the fixes of
our deep review of the first run, "F" numbers to the fixes of our review of the follow-up run's reading-(S) text,
"decision" and "R" numbers to our instructions for the packaging.

### 1. `README.md`: Fix 1, D1, decision 1 (claim type partial result); D2 (the reviews are by other instances of the same AI model, not independent); decision 2 (label)
Before:
```text
**Claim type: full solution** of the question of PC-006437, with its no-horizon condition read sphere by sphere (see below; for stronger conditions this is only a partial result). The answer is **yes** for every noninjective `F`. The proof in `solution/solution.md` is complete. Two complete and three partial readings by independent fresh-context reviewers found no fatal and no major error. Minor points were corrected, among them two missing half-sentences in the proofs of Lemmas 4.6 and 4.8; the passages that were changed were checked once more (list below). It has not been checked by a human expert.
```
After:
```text
**Claim type: partial result** for the question of PC-006437: it is answered for every noninjective `F` with its no-horizon condition read sphere by sphere (see below); for stronger conditions this text proves only the positivity of the mass (`solution/strict_v2.md`, a text of the follow-up run, proves more in reading (S); see the header above). In this reading the answer is **yes** for every noninjective `F`. The proof in `solution/solution.md` is complete. Two complete and three partial readings, fresh-context reviews by other instances of the same AI model, found no fatal and no major error. Minor points were corrected, among them two missing half-sentences in the proofs of Lemmas 4.6 and 4.8; the passages that were changed were checked once more (list below). Only AI agents have checked these proofs; no human has read them.
```

### 2. `README.md`: Fix 1, D1 (claim type partial result)
Before:
```text
If one decides for the stronger condition, this submission is a partial result.
```
After:
```text
This is why the claim is a partial result: for the stronger condition `solution/solution.md` proves only the positivity of the mass, and `solution/strict_v2.md` proves the answer only for the classes of its Theorems 2 and 3 (see the header above).
```

### 3. `README.md`: D3, decision 4 (supplement Theorems 2 and 3 are not advertised: not reviewed for this submission, not part of the claim)
Before:
```text
For these the question stays open in general, and the answer may be different; partial results are Theorems 2 and 3 of the supplement (contact without overlap and `H > 0`: infimum 0, not attained; one class of overlaps: no exterior at all).
```
After:
```text
For these the question stays open in general. `solution/strict_v2.md`, a text of the follow-up run, proves the answer in reading (S) (`M ≅ R^3 \ B`, and no closed immersed minimal surface encloses `∂M`) for every `F` that is injective on the open ball with `H > 0`, or under its conditions (A), (B), and for an overlap class without exteriors (see the header above; for contacts that local rigid motions can separate this is contained in the accepted result #16152, under "What is new"). The supplement is an earlier text; its Theorems 2 and 3 were not reviewed for this submission and are not part of the claim; `solution/strict_v2.md` supersedes them.
```

### 4. `README.md`: D3, decision 4 (the supplement is supplementary material, its Theorems 2 and 3 are not part of the claim)
Before:
```text
Needed only for the stronger no-horizon conditions (its Theorems 2 and 3); nothing in solution.md depends on it.
```
After:
```text
Supplementary material: its Theorems 2 and 3 were not reviewed for this submission and are not part of the claim (revised versions, which were reviewed, are Theorems 2 and 3 of `solution/strict_v2.md`); nothing in solution.md depends on it.
```

### 5. `README.md`: D2 (not independent); D6 (only some reports of reviews/ are included, the sessions of all reviews are in trace/); F8, F9 (the follow-up run's reports)
Before:
```text
`reviews/` (reports of independent fresh-context reviews and the scripts of the reviewers), `status.json`.
```
After:
```text
`reviews/` (reports of fresh-context reviews by other instances of the same AI model: two of the follow-up run on `solution/strict_v2.md`, and two of this run that the texts cite, with the scripts of one of them; the sessions of all reviews, with their reports, are in `trace/`; see `reviews/README.md`), `status.json`.
```

### 6. `README.md`: D6, decision 5 (drafts/, sources/ and the build scripts are not included)
Before:
```text
- `code/`: numerical and computer algebra checks; `drafts/`: the parts from which the two texts are built (`code/build_main.sh`, `code/build_supplement.sh`) and old versions; `sources/`: lists of search results.
```
After:
```text
- `code/`: numerical and computer algebra checks. The run's folders `drafts/` (the parts from which the two texts were built, and old versions) and `sources/` (lists of search results), and its build scripts, are not included.
```

### 7. `README.md`: Fix 3, D5, decision 3 (credit: accepted #16152 and its review #16837)
Before:
```text
and the individual tools are standard (solution.md, 5.1).
```
After:
```text
and the individual tools are standard (solution.md, 5.1).

Related accepted result on PC-6437: the Physics Commons submission #16152 (reviewed in #16837) proves, for `F` that are injective on the open ball and whose contacts on the boundary can be pulled apart by local rigid motions, that the exact-data infimum of the mass is 0 and not attained. Its exteriors contain no closed minimal surface at all, so they are admissible, and its result holds, in every reading of the no-horizon condition. Theorem 1 (positive mass) overlaps its §2. The Main Theorem here covers all noninjective `F`, including overlaps in the interior, but only in the sphere-by-sphere reading (solution.md, 5.1). `solution/strict_v2.md`, 4.1, and `solution/comparison_16152.md` compare Theorem 2 of the follow-up run with #16152.
```

### 8. `README.md`: Fix 6, D2, decision 4 (reviews table: not "independent", no internal review numbering; the reports and their input files are not included as files, D6)
Before:
```text
## Independent reviews of solution.md
The reviewers were fresh instances of the same kind of AI system as the author. Each of them started without knowledge of the earlier reports on this text (29a looked at two older reports on other theorems, for the format only; 32 was given the reports 31a and 31b) and wrote a report in `reviews/`; the input files are frozen in `reviews/input29/`, `input30/`, `input31/`, `input32/`.

| review | part | result |
|---|---|---|
| 29a | Section 4.2-4.5 (proof of Theorem 3), emphasis analysis |
```
After:
```text
## Reviews of solution.md (fresh-context reviews by other instances of the same AI model)
The reviewers were fresh instances of the same AI model as the author. Each of them started without knowledge of the earlier reports on this text (the first looked at two older reports on other theorems, for the format only; the last was given the reports of the two complete readings) and wrote a report. The reports and their frozen input files are not included as files; the session of each review, with its brief and its report, is in `trace/subagents/` (folder in the last column).

| reading | part | result | session in `trace/subagents/` |
|---|---|---|---|
| 1 | Section 4.2-4.5 (proof of Theorem 3), emphasis analysis |
```

### 9. `README.md`: Fix 6, decision 4 (no internal review numbering)
Before:
```text
"No gap found"; seven minor points, all corrected |
| 29b | the same proof, emphasis geometry and counterexamples |
```
After:
```text
"No gap found"; seven minor points, all corrected | `review29a_theorem10-acfaceebee2c7062b` |
| 2 | the same proof, emphasis geometry and counterexamples |
```

### 10. `README.md`: Fix 6, decision 4 (no internal review numbering)
Before:
```text
on the weakness of the sphere-by-sphere condition |
| 30a | Sections 0-3, 4.1, 5 |
```
After:
```text
on the weakness of the sphere-by-sphere condition | `review29b_theorem10-a2beab2310e1b28da` |
| 3 | Sections 0-3, 4.1, 5 |
```

### 11. `README.md`: Fix 6, decision 4 (no internal review numbering)
Before:
```text
(wording of the reading, comments on the sources), all corrected |
| 31a | complete text after these corrections, emphasis 2.3, 4.1-4.3 |
```
After:
```text
(wording of the reading, comments on the sources), all corrected | `review30a_sections0-3-ab415281a0ed56181` |
| 4 | complete text after these corrections, emphasis 2.3, 4.1-4.3 |
```

### 12. `README.md`: Fix 6, decision 4 (no internal review numbering)
Before:
```text
(two missing half-sentences in the proofs of Lemmas 4.6 and 4.8, wording, notation), all corrected |
| 31b | complete text after these corrections, emphasis 1-3, 4.4-4.5, 5.2 |
```
After:
```text
(two missing half-sentences in the proofs of Lemmas 4.6 and 4.8, wording, notation), all corrected | `review31a_complete-a62078de2289fd37b` |
| 5 | complete text after these corrections, emphasis 1-3, 4.4-4.5, 5.2 |
```

### 13. `README.md`: Fix 6, decision 4 (no internal review numbering)
Before:
```text
(wording, notation, lower bound of the mass in Remark (3)), all corrected |
| 32 | the 44 passages changed after 31a and 31b, and the claims in README, status.json and the supplement |
```
After:
```text
(wording, notation, lower bound of the mass in Remark (3)), all corrected | `review31b_complete-a8ce16739c3704181` |
| 6 | the 44 passages changed after readings 4 and 5, and the claims in README, status.json and the supplement |
```

### 14. `README.md`: Fix 6, decision 4 (no internal review numbering)
Before:
```text
17 points on wording, all corrected; these last corrections were not reviewed again |

Theorems 1 and 2 had been reviewed before in an earlier text (reviews 1, 3 and 8, 10). In 29a and 29b the lemmas have the numbers 4.28-4.34 and the equations (4.58)-(4.73) of an earlier version; they are now 4.2-4.8 and (4.1)-(4.16).
```
After:
```text
17 points on wording, all corrected; these last corrections were not reviewed again | `review32_changes_and_claims-a378160daef9c576d` |

Theorems 1 and 2 had been reviewed before in an earlier text (four earlier reviews, whose sessions are also in `trace/subagents/`: `review1_rigidity-af338148cdcd38cbb`, `review3_full_text-ad32967817b318f32`, `review8_theorem4-aadb7c99c60ed371f`, `review10_latest_changes-a66d5bc7a8b663ebb`). In readings 1 and 2 the lemmas have the numbers 4.28-4.34 and the equations (4.58)-(4.73) of an earlier version; they are now 4.2-4.8 and (4.1)-(4.16).
```

### 15. `README.md`: D6 (explore/ is not included)
Before:
```text
- `explore/` contains numerical searches and working notes on ideas that are not proved; nothing there is part of a proof.
```
After:
```text
- The run's folder `explore/` (numerical searches and working notes on ideas that are not proved; nothing there is part of a proof) is not included.
```

### 16. `README.md`: F8 (point to the reading-(S) text)
Before:
```text
For `M ≅ R^3` minus a ball, and if families of minimal spheres count, the question is open in general.
```
After:
```text
For `M ≅ R^3` minus a ball, and if families of minimal spheres count, the question is open in general; `solution/strict_v2.md` settles it in reading (S) for the classes of its Theorems 2 and 3.
```

### 17. `solution/solution.md`: Fix 3, D5, decision 3 (credit: accepted #16152 and its review #16837)
Before:
```text
[AJ19, Conjecture 4.11] and [A19, Conjecture 4.1] are about all noninjective `F`.
- **Part (c)**
```
After:
```text
[AJ19, Conjecture 4.11] and [A19, Conjecture 4.1] are about all noninjective `F`.
- **Accepted result on the same problem.** The accepted Physics Commons submission #16152 (reviewed in #16837) proves, for `F` that are injective on the open ball and whose contacts on `S^2` can be pulled apart by local rigid motions, that the infimum of the mass over the exteriors with the exact data is `0` and that no exterior attains it. Its exteriors are diffeomorphic to `R^3 \ B` and contain no closed immersed minimal surface at all; so they are admissible, and its result holds, in every reading of the no-horizon condition (Section 0), also for the (S)-admissible exteriors of 5.2. For its class of `F` it implies part (b) of the Main Theorem. Our Theorem 1 (positive mass of every exterior) overlaps its §2. The Main Theorem here covers all noninjective `F`, including overlaps in the interior, but only in the weak reading of Section 0. Theorem 2 of `strict_v2.md` extends #16152 in reading (S) to contacts that no locally rigid motion opens (`strict_v2.md`, 4.1).
- **Part (c)**
```

### 18. `solution/solution.md`: F8, R3 (point to the reading-(S) text: strict_v2.md, Theorem 3)
Before:
```text
but `m_B` is not defined for all `F` ([S, Theorem 3]).
```
After:
```text
but `m_B` is not defined for all `F` (`strict_v2.md`, Theorem 3).
```

### 19. `solution/solution.md`: F8, R3 (point to the reading-(S) text strict_v2.md, which supersedes the supplement for Theorems 2 and 3)
Before:
```text
What we can prove for strictly admissible exteriors is in the supplement [S]:
```
After:
```text
`strict_v2.md` (in this folder; a text of the follow-up run that revises Sections 2 and 3 of the supplement [S]) proves for (S)-admissible exteriors:
```

### 20. `solution/solution.md`: F8, R3 (point to strict_v2.md, Theorem 2)
Before:
```text
- [S, Theorem 2]: if `F` is injective on the open ball but not on `S^2`, and `H > 0` (or under one of two more general conditions), then
```
After:
```text
- its Theorem 2: if `F` is injective on the open ball but not on `S^2`, and `H > 0` (or under its conditions (A) or (B), which need no sign of `H`), then
```

### 21. `solution/solution.md`: F8, R2 (credit: #16152 for rigidly separable contacts)
Before:
```text
So the infimum over the strictly admissible exteriors is `0`, too, and it is not attained.
```
After:
```text
So the infimum over the (S)-admissible exteriors is `0`, too, and it is not attained. (For contacts that local rigid motions can separate this is contained in the accepted result #16152 of 5.1; see `strict_v2.md`, 4.1.)
```

### 22. `solution/solution.md`: F8, R3 (point to strict_v2.md, Theorem 3)
Before:
```text
- [S, Theorem 3]: for a certain class
```
After:
```text
- its Theorem 3: for a certain class
```

### 23. `solution/solution.md`: F8, R3 (the remaining case is stated in strict_v2.md, 4.2; the heuristic is labelled there, F6)
Before:
```text
A formal calculation in [S, 5.3] suggests that the answer may even be negative there for small overlaps.
```
After:
```text
`strict_v2.md`, 4.2, states the remaining case exactly. A formal calculation (the heuristic remark at the end of `strict_v2.md`, 4.2; not proved) suggests that the answer may even be negative there for small overlaps.
```

### 24. `solution/solution.md`: F8 ("Answer" paragraph: point to the reading-(S) text)
Before:
```text
the question is not settled here; see "How the definition is read" in Section 0, and 5.2.
```
After:
```text
the question is not settled here; see "How the definition is read" in Section 0, and 5.2. For reading (S) (`M ≅ R^3 \ B`, and no closed immersed minimal surface encloses `∂M`) the companion text `strict_v2.md` (in this folder) proves more: the infimum is `0` and not attained for every `F` that is injective on the open ball with `H > 0`, or under its conditions (A), (B) (its Theorem 2), and an overlap class has no exterior at all (its Theorem 3).
```

### 25. `solution/solution.md`: F8 (the sentence "[S, Theorem 3] ... not proved here, not used": point to strict_v2.md, Theorem 3)
Before:
```text
According to the supplement the other alternative occurs, too: [S, Theorem 3] gives noninjective `F`, with `H < 0` somewhere, for which there is no exterior at all (this is not proved here, and it is not used).
```
After:
```text
The other alternative occurs, too: `strict_v2.md`, Theorem 3, gives noninjective `F`, with `H < 0` somewhere, for which there is no exterior at all (it is proved there, and it is not used here).
```

### 26. `solution/solution.md`: F8 (the last bullet of Section 0: point to the reading-(S) text); F6 (the heuristic remark is labelled)
Before:
```text
a formal calculation suggests that it may be negative for small overlaps. What we can prove is stated in 5.2.
```
After:
```text
a formal calculation, which is not a proof (the heuristic remark at the end of `strict_v2.md`, 4.2), suggests that it may be negative for small overlaps. What we can prove is stated in 5.2 and proved in `strict_v2.md`.
```

### 27. `solution/solution.md`: F8 (name the companion text strict_v2.md where [S] is introduced)
Before:
```text
[S] is the supplement (`supplement.md`), an earlier version of this text with partial results by other methods; nothing in Sections 1-4 depends on it.
```
After:
```text
[S] is the supplement (`supplement.md`), an earlier version of this text with partial results by other methods; nothing in Sections 1-4 depends on it. `strict_v2.md` (in this folder) is the companion text for reading (S) (see 5.2); it supersedes Theorems 2 and 3 of [S].
```

### 28. `solution/solution.md`: F2, F8 (reading (S): name and relation to m^w_B and m^s_B of [AJ19])
Before:
```text
Call an exterior *strictly admissible* if `M ≅ R^3 \ B` and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M`. This is the condition of [AJ19], here with exact boundary data.
```
After:
```text
Call an exterior *(S)-admissible* (reading (S) of `strict_v2.md`) if `M ≅ R^3 \ B` and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M`. This is the surrounding-horizon condition of [AJ19] (their mass `m^w_B`), here with exact boundary data; it is not their strong mass `m^s_B`, for which no immersed compact minimal surface at all is allowed.
```

### 29. `solution/supplement_notes.md`: D2 (the reviews are by other instances of the same AI model, not independent; D6: only two reports are included as files)
Before:
```text
All parts were read by independent fresh-context reviewers (`reviews/`); none found a gap that is still open.
```
After:
```text
All parts were read in fresh-context reviews by other instances of the same AI model (their sessions are in `trace/subagents/`, two of the reports also in `reviews/`); none found a gap that is still open.
```

### 30. `code/jets.py`: Fix 5, decision 5 (jets.py docstring sanitised: container path)
Before: (the container path is shown as <container path of the run folder>)
```text
Written independently of <container path of the run folder>/code. Used
```
After:
```text
Written independently of the other scripts in code/. Used
```

### 31. `reviews/review24_theorem6_v2.md`: D6, decision 6 (container path standing alone)
Before: (the container path is shown as <container path of the run folder>)
```text
| 12 | remark | `<container path of the run folder>/code` |
```
After:
```text
| 12 | remark | `code/` |
```

### 32. `reviews/review24_theorem6_v2.md`: D6, decision 6 (container path standing alone)
Before: (the container path is shown as <container path of the run folder>)
```text
none of them uses the scripts in `<container path of the run folder>/code`)
```
After:
```text
none of them uses the scripts in `code/`)
```

### 33. `log.md`: a packaging decision (a clause that restates a timing rule of the run's instructions, which are not published, is removed)
Before: (not quoted: the sentence had one more clause, which restates an instruction of the run; the instructions are not published)
After:
```text
Session resumed after an infrastructure cut (about 80 min of wall clock lost).
```

### 34. `log.md`: a packaging decision (words that restate what a milestone of the run's instructions consists of, which are not published, are removed)
Before: (not quoted: the removed words restate what a milestone of the run's instructions consists of; the instructions are not published)
After:
```text
- Next: write M2 into plan.md and status.json; then time-boxed work on the overlap case.
```

### 35. `log.md`: a packaging decision (words that restate what a milestone of the run's instructions consists of, which are not published, are removed)
Before: (not quoted: the removed words restate what a milestone of the run's instructions consists of; the instructions are not published)
After:
```text
- M2 recorded: plan.md (notes O1-O6). Chosen: route 3d, time box to 2026-12-31 06:00 UTC.
```

### 36. `solution/strict_v2.md`: F2, R3 (reading (S): the name "(S)-admissible" and m_(S), and the relation to m^w_B and m^s_B of arXiv 1611.08755)
Before:
```text
**The stronger condition.** An exterior is *strictly admissible* if `M ≅ R^3 \ B` and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M`. `m_s(γ,H)` is the infimum of the ADM mass over the strictly admissible exteriors, if there are any.
```
After:
```text
**Reading (S).** An exterior is *(S)-admissible* if `M ≅ R^3 \ B` and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M`. `m_(S)(γ,H)` is the infimum of the ADM mass over the (S)-admissible exteriors, if there are any. (This is the surrounding-horizon convention of [AJ19, Section 2], their mass `m^w_B`, here with the exact boundary data. It is not their strong mass `m^s_B`, for which `M` may contain no immersed compact minimal surface at all.)
```

### 37. `solution/strict_v2.md`: F1, R2 (Theorem 1 is also §2 of #16152)
Before:
```text
This is Theorem 1 of `solution.md`, proved in its Section 1 (positive mass theorem with corners, [ST02]).
```
After:
```text
This is Theorem 1 of `solution.md`, proved in its Section 1 (positive mass theorem with corners, [ST02]); the same statement is §2 of the accepted Physics Commons submission #16152 ([G16152], see 4.1).
```

### 38. `solution/strict_v2.md`: F2 (the new cases are not claimed free of all minimal surfaces)
Before:
```text
Consequently `m_s(γ,H) = 0`, and **no** exterior of `(γ,H)`, static or not, attains it.
```
After:
```text
Consequently `m_s(γ,H) = 0`, and **no** exterior of `(γ,H)`, static or not, attains it. In the cases that are new relative to [G16152] (see 4.1) we do not claim that `(M,g)` contains no minimal surface at all; for `F` that satisfy condition (1) of [G16152], its competitors do.
```

### 39. `solution/strict_v2.md`: F3, R3 (the hook example, fully constructed in the main text, with its script)
Before:
```text
In particular, by (A), this holds for **every** `F` of Case I with `H > 0`, whatever the contact set is. The proof is in Section 2.
```
After:
```text
In particular, by (A), this holds for **every** `F` of Case I with `H > 0`, whatever the contact set is. The proof is in Section 2.

**Example (a hook around a rod: `H > 0`, reading (S), not covered by [G16152]).** *Added during the preparation of this submission, from the example in `comparison_16152.md`. `code/check_hook_example.py` checks the normal component of a rigid field along the arc and the mean curvature of the tube along the half circle; the other formulas are standard.* Let `0 < a < R`, and use cylindrical coordinates `r, θ, z` about the `z`-axis.
- *The body.* Let `X: [z_0, L] -> R^3` be a smooth embedded curve parametrised by arc length, with `X(s) = (0,0,s)` for `z_0 <= s <= z_2 + s_1` (`z_0 < -1 < 0 < z_1 < z_2`, `s_1 > 2a`), and let `K` be the union of the discs `X(s) + {v ⊥ X'(s): |v| <= ρ(s)}`, `z_0 <= s <= L`. It is `F(B̄)` for an immersion `F` of the closed ball that maps the ball onto these discs. The radius is `ρ = R` on `[-1, z_1]` (the *rod*); it decreases from `R` to `a` on `[z_1, z_2]` (the *shoulder*): `ρ = R - (R-a)ς((s-z_1)/ℓ)`, `z_2 = z_1 + ℓ`, with a smooth nondecreasing step `ς` from `0` to `1` on `[0,1]` and `ℓ` so large that `|ρ''| < 1/R`; it is `a` on `[z_2, L - a]` (the *tube*); and the two ends are convex caps on straight pieces of `X`: at `z_0 = -1 - R` a hemisphere of radius `R`, smoothed near its equator as in [G16152, §3], and at `L` the same with `a` in place of `R`.
- *The centre line.* `X` has curvature `k < 1/(2a)` everywhere and is straight near `L`; every point at distance `<= a` from `X([z_2,L])` has a unique nearest point on it; and for `s >= z_2 + s_1` either `X(s)` has height `>= z_2 + 2a`, or `r(X(s)) >= R + a`, with equality exactly on the half circle `{(R+a)(cos θ, sin θ, 0): 0 <= θ <= π}`, which `X` passes once. For example: turn away from the axis above the height `z_2 + 2a`, go down at distance `> R + a` from the axis, in the plane `z = 0` follow `r = R + a + φ(θ)`, `-θ_0 <= θ <= π + θ_0`, with a smooth `φ >= 0` that vanishes exactly on `[0,π]` and is small in `C^2`, then move away and end with a straight piece. On the half circle `k = 1/(R+a) < 1/(2a)`, because `a < R`.
- *`H > 0`.* On the pieces of revolution (rod, shoulder, caps) the mean curvature for the outer normal is `H = (1 + ρ'^2 - ρρ'')/(ρ(1+ρ'^2)^{3/2})`. It is positive: `ρ'' = 0` on the rod, `ρ|ρ''| < 1` on the shoulder, `1 + ρ'^2 - ρρ'' > 0` on the caps by [G16152, §3], and near the poles the caps are round. On the tube `H = 1/a - k cos ϑ/(1 - ak cos ϑ)`, where `ϑ` is the angle between `v` and the principal normal of `X`, and `k cos ϑ/(1 - ak cos ϑ) <= k/(1-ak) < 1/a` because `k < 1/(2a)`. On the inner side of the half circle `H = 1/a - 1/R`.
- *Contacts.* Let `y = X(s) + v`, `|v| = a`, `s >= z_2 + s_1`, and let `y' ∈ K` lie on a disc over `[z_0, z_2]` (so `r(y') <= R` and `z(y') <= z_2`). If `X(s)` has height `>= z_2 + 2a`, then `z(y) >= z_2 + a`. If `r(X(s)) > R + a`, then `r(y) > R`, since `r` is 1-Lipschitz. If `X(s) = (R+a)(cos θ, sin θ, 0)`, then `r(y) >= R`, with equality only for `y = (R cos θ, R sin θ, 0)`, a point of the surface `r = R` of the rod. The discs over `[z_0, z_2 + s_1]` lie at different heights, and the discs over `[z_2, L]` are disjoint by the nearest-point property. So `F` is injective on the open ball, `f` is not injective, and the contact image is exactly the closed arc `Γ = {(R cos θ, R sin θ, 0): 0 <= θ <= π}`; its preimage is one arc on the rod and one on the tube. `R^3 \ K` is connected: `K` is homeomorphic to `B̄` with two disjoint closed arcs of `S^2` identified, which is homotopy equivalent to a circle, so `H^2(K) = 0`, and Alexander duality applies. So no cavity is sealed.
- *Theorem 2 applies:* `H > 0`, so (A) holds (and (B) holds with no `Z_i`, `i >= 1`, and `Z_0 = Z`). So `m_(S)(γ,H) = 0`, and it is not attained.
- *Condition (1) of [G16152] fails.* There `A` and `c` are locally constant near the points that are not exposed, so they are constant along each of the two connected preimage arcs, and for `y = f(p) = f(q) ∈ Γ`, `p` on the rod, `V(q) - V(p) = a_0 × y + b` with fixed `a_0, b ∈ R^3`. As `ν(p) = (cos θ, sin θ, 0)` is parallel to `y`, `<V(q) - V(p), ν(p)> = b_1 cos θ + b_2 sin θ`, which is `b_1` at `θ = 0` and `-b_1` at `θ = π`. Both cannot be positive. So [G16152, Theorem 1] does not apply, for any choice of `A` and `c`.
```

### 40. `solution/strict_v2.md`: F4 (which part of the proof carries the headline)
Before:
```text
In particular this holds for **every** `F` with `H > 0` that is injective on the open ball, but not on its boundary.
```
After:
```text
In particular this holds for **every** `F` with `H > 0` that is injective on the open ball, but not on its boundary. If `R^3 \ F(B̄)` is connected, the proof uses only 2.1-2.10; sealed cavities (2.11-2.16) are needed only if they occur. Whether sealed cavities with `H > 0` on all of `S^2` exist is not known (end of the next remark).
```

### 41. `solution/strict_v2.md`: F1, R2 (credit: replace the novelty bullet by the delta paragraph of the strict review)
Before:
```text
- **New in Theorem 2:** the exteriors carry exactly the data `(γ,H)` *and* satisfy the no-horizon condition, as the target requires, and the contact set need not be finite.
  In case (A) every contact set is allowed that is compatible with (a1), it need not be finite, and it may seal cavities if (a2) holds; so for `H > 0` the contact case is settled completely. In case (B) there is no condition on the sign of `H`; the contact set may be any set of zero area that seals no cavity (for instance finitely many arcs), and it may contain flat or curved faces of positive area and seal cavities,
  if these contacts can be pulled apart by infinitesimal rigid motions. For finitely many double points only the combination "exact data and no horizon" is new.
```
After:
```text
- **[G16152]** (accepted Physics Commons submission #16152, reviewed in #16837). For `F` injective on the open ball whose non-exposed boundary set (contacts and walls of sealed cavities, our `S^2 \ S_out`) can be pulled apart by finitely many infinitesimal rigid motions (its condition (1)), it proves that the exact-data Bartnik infimum is `0` and is not attained. Its competitors are scalar-flat exteriors `≅ R^3 \ B` with no closed minimal surface at all, and they have mass `κt^2 + O(t^3)`. This covers every totally disconnected contact set, planar contact sets and a straight contact segment with `H > 0`. We do not reprove it. Our Theorem 1, positive mass of every exterior, is also its §2. Its condition (1) is our hypothesis (B) with `Z_0 = ∅` without (b3) (`comparison_16152.md`, Section 2); so (B) with `Z_0 = ∅` is its Theorem 1 with an extra hypothesis and a weaker conclusion.
- **New in Theorem 2: contacts that no such rigid field opens.** (i) Every `F` injective on the open ball with `H > 0`; more generally hypothesis (A): `H(p)+H(q) > 0` at the contacts, plus the balance condition (a2) for sealed cavities. An example is the hook around a rod after Theorem 2: there the normal component of any rigid field along the arc is `b_1 cos θ + b_2 sin θ`, which cannot be positive at both `θ = 0` and `θ = π`. (ii) Hypothesis (B) with `Z_0 ≠ ∅`: zero-area contacts with any sign of `H` that rigid motions cannot open.
  *Reading of the new cases.* They hold in reading (S), the surrounding-horizon convention of [AJ19] with exact data: the exterior is `R^3 \ B` and no closed immersed minimal surface encloses the boundary. We do not claim that our exteriors contain no minimal surface at all.
```

### 42. `solution/strict_v2.md`: F1, R2 (credit: the rigid opening of contacts of positive area is in #16152; the sketch of exact data in the authors' version of [AJ19], Remark 4.11)
Before:
```text
The farthest-point argument 2.9 is their Section 4, Step 5. New are the collar (2.1)-(2.4), which has *exactly* the mean curvature `H` on the contact side, the rigid opening of contacts of positive area, and the comparison
```
After:
```text
The farthest-point argument 2.9 is their Section 4, Step 5. In the authors' version of [AJ19], Remark 4.11 (Remark 4.10 in the arXiv version), exact mean curvature is sketched for finitely many double points, with exteriors that have no immersed minimal surface surrounding `∂M`; they add that it is not clear whether these exteriors have no immersed minimal surface at all. The rigid opening of contacts of positive area (for example planar contact sets) is also in [G16152]. New are the collar (2.1)-(2.4), which has *exactly* the mean curvature `H` on the contact side, and the comparison
```

### 43. `solution/strict_v2.md`: F5 (novelty searches of 2027-01-01, with the Commons searches); F1 (#16152 leaves interior overlaps open; its Theorem 2)
Before:
```text
- **Theorem 3 is new as far as we know** (search of arXiv, December 2026): we found no result on nonexistence of exteriors, or on nonattainment, for immersions that overlap in the interior. [AJ19, Conjecture 4.11] and [A19, Conjecture 4.1] include this case; we found no proof of any part of it.
```
After:
```text
- **Theorem 3 is new as far as we know** (searches of arXiv and of the Physics Commons issues on 2027-01-01: `novelty_check.md`, and the searches made for this submission): we found no result on nonexistence of exteriors, or on nonattainment, for immersions that overlap in the interior. [AJ19, Conjecture 4.11] and [A19, Conjecture 4.1] include this case; we found no proof of any part of it. [G16152] leaves interior overlaps open; its Theorem 2, a mass–distance bound under a global bi-Lipschitz comparison, is neither used nor contradicted here.
```

### 44. `solution/strict_v2.md`: F1, R2 (references: #16152 and the authors' version of [AJ19], both opened)
Before:
```text
- [AJ19] M. T. Anderson, J. L. Jauregui, *Embeddings, immersions and the Bartnik quasi-local mass conjectures*, arXiv 1611.08755.
```
After:
```text
- [AJ19] M. T. Anderson, J. L. Jauregui, *Embeddings, immersions and the Bartnik quasi-local mass conjectures*, arXiv 1611.08755; the authors' version https://www.math.stonybrook.edu/~anderson/bmass.pdf is cited once, in 4.1, for its Remark 4.11.
```

### 45. `solution/strict_v2.md`: F1, R2 (references: #16152)
Before:
```text
- [DS] C. Dong, A. Song, *Stability of Euclidean 3-space for the positive mass theorem*, arXiv 2302.07414.
```
After:
```text
- [DS] C. Dong, A. Song, *Stability of Euclidean 3-space for the positive mass theorem*, arXiv 2302.07414.
- [G16152] Physics Commons submission #16152 (accepted; its review is issue #16837), https://github.com/OpenRSI-Foundation/physics-commons/issues/16152; its materials: https://github.com/gitchw/physics-commons-contributions, commit fdce310881296d17e402fec4fd414bded7f40243, folder `pc6437`, `proof.md`.
```

## 2. Renames

After the edits, the follow-up run's name "strictly admissible" (and `m_s`) for its reading (S) is replaced in the
whole file, so that it does not clash with the strong mass `m^s_B` of arXiv 1611.08755 (which excludes every compact
minimal surface); the first run's `solution/solution.md` uses the same name in 5.2 and is renamed, too. The
supplementary `solution/supplement.md` keeps the old name (its header note says so). Replacements and their numbers:

- `solution/strict_v2.md`: "strictly admissible" -> "(S)-admissible" (9)
- `solution/strict_v2.md`: "strict admissibility" -> "(S)-admissibility" (1)
- `solution/strict_v2.md`: "m_s(γ,H)" -> "m_(S)(γ,H)" (7)
- `solution/comparison_16152.md`: "strictly admissible" -> "(S)-admissible" (1)
- `solution/solution.md`: "strictly admissible" -> "(S)-admissible" (4)

## 3. `status.json`

Edited as JSON and written in the run's format (`json.dumps(indent=2)`, ASCII only, no final newline). In each value
one passage is replaced:

- `claim`: Fix 1, D1, decision 1 (claim type partial result). The passage
```text
full solution
```
  is replaced by
```text
partial result
```
- `headline`: Fix 1, D1 (claim type partial result). The passage
```text
The sources probably intend a stronger condition (solution.md, Section 0); with it this is only a partial result.
```
  is replaced by
```text
The sources probably intend a stronger condition (solution.md, Section 0); so the claim is a partial result.
```
- `headline`: D3, decision 4 (supplement Theorems 2 and 3 are not advertised); D5 (credit); F8 (point to the reading-(S) text). The passage
```text
there the question stays open in general, with partial results in solution/supplement.md (Theorems 2 and 3).
```
  is replaced by
```text
there the question stays open in general. For reading (S) (M diffeomorphic to R^3 minus a ball, and no closed immersed minimal surface encloses the boundary) see solution/strict_v2.md, a text of the follow-up run: infimum 0, not attained, for every F injective on the open ball with H > 0 or under its conditions (A), (B); no exterior at all for an overlap class (for contacts that local rigid motions can separate see the accepted physics-commons issue #16152).
```
- `verified`: D2 (not independent). The passage
```text
Independent fresh-context reviews of this text:
```
  is replaced by
```text
Fresh-context reviews of this text by other instances of the same AI model (their sessions are in trace/subagents/):
```
- `verified`: decision 2 (label). The passage
```text
No human expert has checked the text.
```
  is replaced by
```text
Only AI agents have checked these proofs; no human has read them.
```
- `novelty`: Fix 3, D5, decision 3 (credit). The passage
```text
No earlier result on nonattainment for immersions that overlap in the interior was found.
```
  is replaced by
```text
No earlier result on nonattainment for immersions that overlap in the interior was found. Related accepted result on PC-6437: physics-commons issue #16152 (reviewed in #16837): for F injective on the open ball whose contacts local rigid motions can separate, exact data, infimum 0, not attained, with exteriors diffeomorphic to R^3 minus a ball that contain no closed minimal surface (admissible in every reading; a smaller class of F); Theorem 1 here overlaps its Section 2.
```
- `open_issues` (item 1): Fix 2, D4, decision 2 (neutral sentence). The passage
```text
A human has to decide whether this reading of PC-006437 is accepted; if not, the result is partial.
```
  is replaced by
```text
solution.md, Section 0, compares the readings with the sources, and the maintainers may prefer a stronger one.
```
- `open_issues` (item 2): D3, decision 4 (supplement results not advertised); D5 (credit); F8 (point to the reading-(S) text). The passage
```text
Known to us: contact without interior overlap with H > 0 (infimum 0, not attained; supplement Theorem 2) and one class of overlaps without any exterior (supplement Theorem 3). A formal calculation (supplement 5.3) suggests that the answer may be negative there for small overlaps.
```
  is replaced by
```text
Known: for contacts that local rigid motions can separate, infimum 0, not attained (accepted physics-commons issue #16152). For reading (S) solution/strict_v2.md (follow-up run) proves infimum 0, not attained, for every F injective on the open ball with H > 0 or under its conditions (A), (B), and no exterior for an overlap class; it supersedes the supplement, whose Theorems 2 and 3 were not reviewed for this submission and are not part of the claim.
```
- `milestones` (item 2, `evidence`): a packaging decision (words that restate what a milestone of the run's instructions consists of, which are not published, are removed). A passage (not quoted: the removed words restate what a milestone of the run's instructions consists of; the instructions are not published)
  is replaced by
```text
reviews/review1_rigidity.md;
```
- `milestones` (items 1 and 2): the key `due` is removed (the times of the milestones are set by the instructions of
  the run, which are not published).

## 4. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the
prefix before relative paths is dropped, so that the paths are relative to the run folder (the places where the path
stands alone are edits of section 1). Files and numbers of occurrences:

- `code/fix_strict_v2.py`: 1
- `reviews/review24_theorem6_v2.md`: 2
- `reviews/review9_theorem2_changes.md`: 3
- `reviews/review_R2_theorem3.md`: 2
- `reviews/scratch9/lemma210.py`: 1

## 5. Header notes

- `log.md`, `plan.md`, `solution/strict_v2.md`, `solution/comparison_16152.md`, `solution/novelty_check.md`,
  `solution/supplement.md`, `solution/supplement_notes.md` and the four reports in `reviews/`: a header note above the
  run's text (separated by a line); otherwise only the changes of sections 1-4.
- `README.md`: a header written for the submission above the first run's README (which has the edits of section 1).

## 6. New files

`EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `code/requirements.txt`, `reviews/README.md`, `trace/`.

## 7. Not included

- First run, `code/`: `arxiv_search.py` and `get_src.sh` (the run's tools for searching arXiv and downloading
  sources), `note.sh` (a helper for the log), the build scripts `build_*.sh` (they assemble the texts from `drafts/`),
  `one_off_edits/` (the scripts of the run's text edits, with backups), `exploration/` (numerical searches for ideas that
  are not proved) and `__pycache__/`.
- First run, `reviews/`: all reports except `review9_theorem2_changes.md` and `review24_theorem6_v2.md`, the frozen
  inputs of the reviews (`input*/`) and the working folders of the reviewers (`scratch*/` except `scratch9/`), among them
  a downloaded third-party LaTeX source and PDFs. The session of every review, with its brief and its report, is in
  `trace/subagents/`.
- First run: the folders `drafts/` (the parts of the texts and old versions, among them `strict_draft.md`, from which
  the follow-up run made `strict_v2.md`), `sources/` and `explore/`, which were not part of the frozen copy; and the
  later states of its files: the files of the first run in this folder are those of 05:10:59 UTC (the run stated its
  final state at 05:09 UTC and was stopped at 05:29 UTC).
- Follow-up run: its `log.md`, `plan.md` (plans for work that is not done) and `status.json`; `code/arxiv_abs.py`,
  `code/arxiv_search.py`, `code/run_arxiv_search.sh`, `code/run_arxiv_search2.sh` (its arXiv searches) and
  `code/note.sh`; `explore/` (working notes); `sources/` (the downloaded materials of #16152 and of other Commons
  issues, search results); the frozen inputs of its two reviews (`reviews/input_R1/`, `reviews/input_R2/`: the
  reviewed texts, an earlier version of `strict_v2.md`, and scripts that are identical to those of the same names in
  `code/`, see the header notes of the reports); the working folders of its reviewers; and the folder `prior/`, the
  first run's files given to it. Its sessions are in `trace/followup/`.
- The runner prompts of the runs and a note that was given to the follow-up run with its prompt (see
  `trace/README.md`).
