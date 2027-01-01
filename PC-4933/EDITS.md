# Changes to the run's files

These materials are made from a frozen copy of the run's files (2027-01-01 05:41:51 UTC). Every file from the run is unchanged except for the edits below (made by us, the submitter, with `build_pkg.py`; each marker occurs exactly once in the run's file). Where the removed text restates the instructions of the run or its tool environment, it is described instead of quoted.

## Edits

### 1. `solution/solution.md`: comparison (#17788)
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
**Parallel work.** Physics Commons #17750 (Q. Qian), opened for the same problem on 1 January 2027, contains the algebraic core of this text, Theorem 5 and in substance also (4.4), with a different proof. The two works are independent; #17750 was public first. Section 11 says what is in both and what is only here.
````

After:

````
**Parallel work.** Physics Commons #17750 (Q. Qian) and #17788 (Y. Sultan Abylkairov), both opened for the same problem on 1 January 2027 and both accepted, were found independently of this text. #17750 contains its algebraic core, Theorem 5 and in substance also (4.4), with a different proof; #17788 proves Corollary A1 (Pauli codes) with an explicit pairing. Both were public first. Section 11 says what is in them and what is only here.
````

### 2. `solution/solution.md`: #15689, one neutral sentence
Why: the passages on Physics Commons #15689 were an unreviewed reading; now one neutral sentence, or removed.

Before: (not quoted) the paragraph gave an unreviewed reading of #15689 and said that it was not reviewed.

After:

````
* Physics Commons #15689 (Q. Qian, 31 December 2026; review #17186 by X. Huang) treats a version of the excitation-detector principle for general gapped Hamiltonians; it is not used here, and whether it gives (B) of Section 8 has not been checked.
````

### 3. `solution/solution.md`: dates; files not in the materials; process wording
Why: date taken from the session record in trace/; files that are not part of these materials; wording.

Before:

````
Theorem 5 and Theorem A were written down here on 31 December 2026 at 09:22 UTC, and R4 reviewed the complete proof by 12:02 UTC (`log.md`, `reviews/`). We found #17750 on 1 January 2027 at 04:08 UTC and took nothing from its proof. #17750 was public first.
````

After:

````
Theorem 5 and Theorem A were written down here on 31 December 2026 at 09:16:53 UTC (the session record `trace/`, seq 208), and R4 reviewed the complete proof by 12:02 UTC. #17750 was first read in this work on 1 January 2027 at 04:08 UTC; nothing was taken from its proof. #17750 was public first.
````

### 4. `solution/solution.md`: comparison (#17788)
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
* Found independently here and in #17750, where they were public first: Theorem 5 and, up to the remark just made, (4.4).
````

After:

````
* Physics Commons #17788 (Y. Sultan Abylkairov; opened for the same problem on 1 January 2027, 05:02 UTC; claim there: partial result; accepted) proves by periodic planon stacks that $\mathrm{Hom}(C,\mathbb Q/\mathbb Z)\cong W_1$ for every translation-invariant planon-modular Pauli stabilizer code with a unique ground state on the infinite lattice and any finite qudit dimensions, with an explicit pairing. This is Corollary A1. (There the planon braiding of a code is defined as the value of a large planon loop on an excitation, not matched formally with the form (6.1) used here; this matters little, because $K_a$, and with it $C$ and $W_1$, depends only on the module $S$, Lemma 1.) It also derives the relation for general Hamiltonians from a form of the excitation-detector principle [EDP], through a condition on periodic planon stacks that is, in substance, property (B) of Section 8 together with its converse, and it gives for every $n$ an abstract p-theory with $C\cong\mathbb Z_n^2$, $W_1\cong\mathbb Z_n$. The works are independent (Corollary A1 was written here on 31 December 2026, 09:16 UTC), but #17788 was public first. Not in #17788: Theorem A (braided fusion complexes appear there only in a remark on [B, Thm. 8.17]), the CSS sectors (Corollary A2), (4.4), the form $\delta$ of Theorem B, Propositions 13 and 15, and machine-checked proofs. (Added in the preparation of this submission; #17788 appeared after the last search of this text.)
* Found independently here and in #17750 or #17788, where they were public first: Theorem 5 and, up to the remark just made, (4.4) (#17750); Corollary A1 (#17788; for Pauli codes with free $L$ also #17750), an explicit pairing (here (4.3)), and an abstract p-theory for which the conclusion fails (here Section 9) (#17788).
````

### 5. `solution/solution.md`: "New here" rewritten
Why: what is new after #17750 and #17788.

Before:

````
* New here, to our knowledge: Theorem A with its corollaries (the relation $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$ for all planon-modular theories of nondegenerate BFCs and all planon-modular Pauli codes with $L=L^\perp$, at every $n$, and its crosswise form for CSS codes; for Pauli codes with free $L$ the relation is also in #17750, and the item on #17750 says what follows from that work together with [B]), the explicit isomorphism (4.3), the form $\delta$ and the criterion of Theorem B, $W_1=W_1^\perp$ for the planon braiding of Pauli codes (Proposition 12), Proposition 13, the derivation of $W_1=W_1^\perp$, for a suitable period, from two-dimensional modularity and two further assumptions on the compactified system (which point sectors become trivial, and periodicity of the anyons up to point sectors), and Proposition 15, the derivation of $W_1=W_1^\perp$ from (L1) and (L2) for abelian lines. (Lemma 14 is an elementary statement on group shifts, for which we claim no novelty.)
````

After:

````
* New here, to our knowledge: Theorem A for all planon-modular theories of nondegenerate BFCs, at every $n$, stated and proved (it also follows from the theorem of #17750 together with [B, Cor. 7.23], as said above, and #17788 remarks that, by [B, Thm. 8.17], the excitation-detector principle from which it derives the relation for general Hamiltonians is equivalent to nondegeneracy for point-like BFCs; but neither #17750 nor #17788 states it); the crosswise form for CSS codes (Corollary A2); the elementary proof of (4.4) and the exact criterion that it gives; the form $\delta$ and the criterion of Theorem B, and $W_1=W_1^\perp$ for the planon braiding of Pauli codes (Proposition 12), which are another form of the condition of #17788 on periodic planon stacks and of its proof for Pauli codes; Proposition 13, the derivation of $W_1=W_1^\perp$, for a suitable period, from two-dimensional modularity and two further assumptions on the compactified system (which point sectors become trivial, and periodicity of the anyons up to point sectors), and Proposition 15, the derivation of $W_1=W_1^\perp$ from (L1) and (L2) for abelian lines; the example of Section 4 with $S\not\cong S^\star$ and $C\cong W_1$; the machine-checked proofs; and the computations of Section 10 (composite and mixed $n$, non-CSS codes). (Lemma 14 is an elementary statement on group shifts, for which we claim no novelty.)
````

### 6. `solution/solution.md`: reference (#17788)
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
directory `problems/condensed-matter/PC-004933-dual-planon-gluing`

````

After:

````
directory `problems/condensed-matter/PC-004933-dual-planon-gluing`
* Y. Sultan Abylkairov, Physics Commons #17788, 1 January 2027, https://github.com/OpenRSI-Foundation/physics-commons/issues/17788 (for the same problem PC-4933; parallel work, see Section 11), with the files at commit 87eb358 of https://github.com/sultan11th/physics-commons-research, directory `pc-4933`

````

### 7. `README.md`: claim against task.md
Why: the claim is stated against the problem as posed in task.md: partial result.

Before: (not quoted) the claim line and the "Target" item stated the claim relative to the run's instructions and quoted their target.

After:

````
**Claim type: partial result** for the question as posed in `task.md` (PC-4933).
- *Proved.* Theorem A and Corollaries A1 and A2 of `solution/solution.md` (see "Result" below). The proof passed fresh-context reviews by AI agents (subagents of the same model as the author, not independent). Theorem A and Corollaries A1 and A2 are also proved in the proof assistant Lean 4 (`solution/lean/`). No human expert has checked the text or the formal definitions.
````

### 8. `README.md`: comparison (#17788)
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
- *Parallel submission.* On 1 January 2027, 03:27 UTC, Q. Qian opened Physics Commons #17750 for the same problem (claim there: partial result, measured against the question as posed; by that measure this work is a partial result as well). It proves, in a different way, the algebraic core of this solution, Theorem 5: C ≅ Hom(W₁, ℚ/ℤ) for every planon-modular S
  with S ≅ Ext²(S̄, R_n) (R_n = ℤ_n[translations]; in S̄ translations act by their inverses). With Corollary 7.23 of arXiv:2610.40596 this implies Theorem A. The two works are independent: the proof here was written and reviewed on 31 December 2026 (`log.md`, `reviews/`). But #17750 was public first, and every submission of this work has to cite it. Compared with #17750, only here: the proof that the hypothesis holds for all planon-modular Pauli codes with L = L^⊥ (there: for those with a free stabilizer module) and for all planon-modular theories of nondegenerate braided fusion complexes,
  the crosswise form for CSS codes, the explicit isomorphism, the criterion W₁ = W₁^⊥ for other Hamiltonians (Theorem B), the examples in which the conclusion fails, the computations, and the Lean proofs. Details: `solution.md`, Section 11.
````

After:

````
- *Parallel submissions.* On 1 January 2027 two other contributors opened Physics Commons issues for the same problem, both accepted (claim there: partial result). #17750 (Q. Qian, 03:27 UTC) proves, in a different way, the algebraic core of this solution, Theorem 5: C ≅ Hom(W₁, ℚ/ℤ) for every planon-modular S with S ≅ Ext²(S̄, R_n) (R_n = ℤ_n[translations]; in S̄ translations act by their inverses); with Corollary 7.23 of arXiv:2610.40596 this implies Theorem A. #17788 (Y. Sultan Abylkairov, 05:02 UTC) proves Corollary A1, C ≅ Hom(W₁, ℚ/ℤ) for every planon-modular Pauli code with a unique ground state and any qudit dimensions, with an explicit pairing by periodic planon stacks; it derives the relation for general Hamiltonians from a form of the excitation-detector principle, and gives an abstract p-theory for which it fails. The works are independent: Theorem 5, Theorem A and Corollaries A1 and A2 were written here on 31 December 2026, 09:16 UTC (`trace/`, seq 208). Both were public first. Not in either: Theorem A as a stated and proved theorem on braided fusion complexes, the crosswise form for CSS codes (Corollary A2), the elementary proof of (4.4), the form δ of Theorem B with Proposition 12 (another form of the condition of #17788 and of its proof for Pauli codes), Propositions 13 and 15, the computations, and the Lean proofs. Details: `solution.md`, Section 11.
````

### 9. `README.md`: #15689 pointer removed
Why: the passages on Physics Commons #15689 were an unreviewed reading; now one neutral sentence, or removed.

Before:

````
but we know no general proof in the form that is needed here (see "Prior work" on Physics Commons #15689).
````

After:

````
but we know no general proof in the form that is needed here.
````

### 10. `README.md`: same-model reviewers; reports not included
Why: refers to files of the run that are not part of these materials.

Before:

````
- **Proof:** checked by AI reviewers with a fresh context; no gap was found in a proof.
````

After:

````
- **Proof:** checked by AI reviewers with a fresh context (subagents of the same model as the author, not independent); no gap was found in a proof.
````

### 11. `README.md`: reports not included
Why: refers to files of the run that are not part of these materials.

Before:

````
All fixes are merged. Reports: `reviews/`.
````

After:

````
All fixes are merged. (The reports are not part of these materials; the reviewers' sessions, with their reports, are in `trace/subagents/`.)
````

### 12. `README.md`: claim label
Why: the claim is stated against the problem as posed in task.md: partial result.

Before: (not quoted) the bullet compared the reviewers' views of the label relative to the target of the run's instructions.

After:

````
- **Label of the claim:** partial result, measured against the question in `task.md`, as reviewer R6 recommended. The reviewers agree on what is proved and on what stays open.
````

### 13. `README.md`: files not in the materials
Why: refers to files of the run that are not part of these materials.

Before:

````
- `reviews/`: reports of the reviewers. `plan.md` (steps, failed routes, errors found), `log.md`, `status.json`. `sources/`, `tools/`, `lean/`: downloaded sources, scratch files, and the Lean installation with the built library (together about 15 GB); not part of the solution.
````

After:

````
- `status.json`: the run's status file. Not part of these materials: the reports of the reviewers (`reviews/`; their sessions are in `trace/subagents/`), the run's `plan.md` and `log.md`, the downloaded sources, the scratch files and the Lean installation with the built library.
````

### 14. `README.md`: #15689, one neutral sentence
Why: the passages on Physics Commons #15689 were an unreviewed reading; now one neutral sentence, or removed.

Before: (not quoted) the paragraph gave an unreviewed reading of #15689 and said why no review of it was completed.

After:

````
- Physics Commons #15689 (31 December 2026; review #17186) treats a version of this principle for general gapped Hamiltonians; it is not used here, and whether it gives the property needed here has not been checked.
````

### 15. `README.md`: comparison (#17788)
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
  the conditional results for other Hamiltonians (Propositions 13 and 15), computations, and machine-checked proofs.

````

After:

````
  the conditional results for other Hamiltonians (Propositions 13 and 15), computations, and machine-checked proofs.
- Parallel work: Physics Commons #17788 (1 January 2027, same problem; accepted), see the top of this file. It proves Corollary A1 with an explicit pairing; there the planon braiding of a code is defined as the value of a large planon loop on an excitation, not matched formally with the form of arXiv:2412.14320 (this matters little, because K_a depends only on the module S, Lemma 1). Its condition on periodic planon stacks is, in substance, property (B) of Section 8 with its converse. Not in #17788: Theorem A (braided fusion complexes appear there only in a remark on [B, Thm. 8.17]), the crosswise isomorphisms for CSS codes (Corollary A2), (4.4), the form δ of Theorem B, Propositions 13 and 15, the computations at composite and mixed n and for non-CSS codes, and machine-checked proofs.

````

### 16. `README.md`: comparison (#17788)
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
Apart from #17750, which appeared during this work,
````

After:

````
Apart from #17750 and #17788, which appeared during this work,
````

### 17. `README.md`: sources (#17788)
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
issues 886, 1593, 1620, 15689, 17186, 17750, https://github.com/xiaohuang-6/pc-4935-k-planar-xcube and https://github.com/QingyunQian/OpenProblemHunter
````

After:

````
issues 886, 1593, 1620, 15689, 17186, 17750, 17788, https://github.com/xiaohuang-6/pc-4935-k-planar-xcube, https://github.com/QingyunQian/OpenProblemHunter and, for #17788 (added in the preparation of this submission), https://github.com/sultan11th/physics-commons-research (commit 87eb358, `pc-4933/proof.md`)
````

### 18. `README.md`: harness wording
Why: wording about the instructions or the tool environment of the run removed.

Before: (not quoted) the sentence named the kind of system that checked the other statements.

After:

````
All other statements were checked only by the author, an AI agent, and by fresh-context AI reviewers of the same model.
````

### 19. `README.md`: novelty search; files not in the materials
Why: wording about the instructions or the tool environment of the run removed.

Before:

````
- Novelty search: arXiv API, INSPIRE-HEP, Semantic Scholar and Physics Commons, several passes from 2026-12-31 08:40 UTC to 2027-01-01 04:37 UTC (times and queries in `log.md`).
````

After:

````
- Novelty search: arXiv API, INSPIRE-HEP, Semantic Scholar, OpenAlex (two queries at the start of the run: a title search for the word "planon" and the works that cite arXiv:2412.14320) and Physics Commons, several passes from 2026-12-31 08:40 UTC to 2027-01-01 04:37 UTC (times and queries in `trace/`).
````

### 20. `README.md`: comparison (#17788)
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
Physics Commons at 04:37 UTC, nothing further.
````

After:

````
Physics Commons at 04:37 UTC, nothing further; #17788 (opened at 05:02 UTC) appeared after that.
````

### 21. `README.md`: harness wording
Why: wording about the instructions or the tool environment of the run removed.

Before: (not quoted) a bullet on two OpenAlex queries described them relative to the network rules of the run.

After: (removed)

### 22. `solution/lean/README.md`: harness wording
Why: wording about the instructions or the tool environment of the run removed.

Before: (not quoted) the clause gave the network rule of the run as the reason.

After:

````
Here the binary cache was not used: Lean came from
````

### 23. `solution/lean/check.sh`: container path
Why: absolute paths of the run's container replaced by paths relative to the script.

Before: (not quoted) the default of MATHLIB was an absolute path in the run's container (the same folder as the new relative default).

After:

````
MATHLIB=${MATHLIB:-$here/../../lean/mathlib4}
````

### 24. `solution/lean/check.sh`: container path
Why: absolute paths of the run's container replaced by paths relative to the script.

Before: (not quoted) the environment file of the run was given by an absolute path in the run's container (the same file as the new relative path).

After:

````
if [ -f "$here/../../lean/env.sh" ]; then . "$here/../../lean/env.sh"; fi
````

### 25. `solution/lean/kernel.sh`: container path
Why: absolute paths of the run's container replaced by paths relative to the script.

Before: (not quoted) the default of MATHLIB was an absolute path in the run's container (the same folder as the new relative default).

After:

````
MATHLIB=${MATHLIB:-$here/../../lean/mathlib4}
````

### 26. `solution/lean/kernel.sh`: container path
Why: absolute paths of the run's container replaced by paths relative to the script.

Before: (not quoted) the environment file of the run was given by an absolute path in the run's container (the same file as the new relative path).

After:

````
if [ -f "$here/../../lean/env.sh" ]; then . "$here/../../lean/env.sh"; fi
````

### 27. `solution/lean/tests/check.sh`: container path
Why: absolute paths of the run's container replaced by paths relative to the script.

Before: (not quoted) the default of MATHLIB was an absolute path in the run's container (the same folder as the new relative default).

After:

````
MATHLIB=${MATHLIB:-$here/../../../lean/mathlib4}
````

### 28. `solution/lean/tests/check.sh`: container path
Why: absolute paths of the run's container replaced by paths relative to the script.

Before: (not quoted) the environment file of the run was given by an absolute path in the run's container (the same file as the new relative path).

After:

````
if [ -f "$here/../../../lean/env.sh" ]; then . "$here/../../../lean/env.sh"; fi
````

### 29. `status.json`: field `claim`
Why: the claim is stated against the problem as posed in task.md: partial result.

Before:

````
full solution
````

After:

````
partial result
````

### 30. `status.json`: field `headline`
Why: the claim is stated against the problem as posed in task.md, without the wording of the run's instructions.

Before: (not quoted) runner-instruction or harness wording.

After:

````
Partial result for the question of task.md:
````

### 31. `status.json`: field `headline`
Why: a phrase that repeats the wording of the run's instructions, rephrased.

Before: (not quoted) runner-instruction or harness wording.

After:

````
(arXiv:2610.40596); this class contains every planon-modular Pauli code
````

### 32. `status.json`: field `headline`
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
the algebraic core (Theorem 5) was found independently in Physics Commons #17750, which was public first.
````

After:

````
the algebraic core (Theorem 5) was found independently in Physics Commons #17750, and the Pauli-code case (Corollary A1) in #17788; both were public first.
````

### 33. `status.json`: field `verified`
Why: the run's reviewers are subagents of the same model, not independent.

Before:

````
Proof: fresh-context reviews R1
````

After:

````
Proof: fresh-context reviews (subagents of the same model as the author, not independent) R1
````

### 34. `status.json`: field `verified`
Why: the claim is stated against the problem as posed in task.md, without the wording of the run's instructions.

Before: (not quoted) runner-instruction or harness wording.

After:

````
The claim field is 'partial result', measured against task.md, as R6 recommended; the reviewers agree on what is proved.
````

### 35. `status.json`: field `novelty`
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
PARALLEL SUBMISSION: Physics Commons #17750
````

After:

````
PARALLEL SUBMISSIONS: Physics Commons #17788 (Y. Sultan Abylkairov, same problem, opened 2027-01-01 05:02 UTC, accepted; claim there: partial result) proves Corollary A1 (C = Hom(W_1, Q/Z) for every planon-modular Pauli code with a unique ground state, any qudit dimensions) with an explicit pairing by periodic planon stacks, derives the relation for general Hamiltonians from a form of the excitation-detector principle, and gives an abstract p-theory for which it fails; it was found independently (Corollary A1 was written here on 2026-12-31 at 09:16 UTC) and was public first; not in #17788: Theorem A (braided fusion complexes appear there only in a remark on arXiv:2610.40596, Theorem 8.17), the CSS sectors, (4.4), the form delta of Theorem B, Propositions 13 and 15, machine-checked proofs (solution.md, Section 11). Physics Commons #17750
````

### 36. `status.json`: field `novelty`
Why: date taken from the session record in trace/; files that are not part of these materials; wording.

Before:

````
(Theorem 5 and Theorem A were written here on 2026-12-31 at 09:22 UTC and reviewed by 12:02 UTC, log.md and reviews/)
````

After:

````
(Theorem 5 and Theorem A were written here on 2026-12-31 at 09:16 UTC, trace/ seq 208, and reviewed by 12:02 UTC)
````

### 37. `status.json`: field `novelty`
Why: comparison with Physics Commons #17788 (accepted), which appeared after the run's last search.

Before:

````
apart from #17750, no source found
````

After:

````
apart from #17750 and #17788 (which appeared during this work), no source found
````

### 38. `status.json`: field `novelty`
Why: what is new after #17750 and #17788.

Before:

````
New here: the relation for all planon-modular Lagrangian Pauli codes (for those with a free stabilizer module it is also in #17750) and all
````

After:

````
Found independently here and in #17788 (public first there): the relation for all planon-modular Lagrangian Pauli codes (for those with a free stabilizer module also in #17750), an explicit pairing, and an abstract p-theory for which it fails. New here: the relation for all
````

### 39. `status.json`: field `milestones` [0]
Why: wording about the instructions or the tool environment of the run removed.

Before: (not quoted) runner-instruction or harness wording.

After: (removed)

### 40. `status.json`: field `milestones` [1]
Why: wording about the instructions or the tool environment of the run removed.

Before:

````
 Done 2026-12-31 10:54 UTC, before the due time.
````

After:

````
 Done 2026-12-31 10:54 UTC.
````

### 41. `status.json`: field `open_issues` [0]
Why: the passages on Physics Commons #15689 were an unreviewed reading; removed.

Before: (not quoted) runner-instruction or harness wording.

After: (removed)

### 42. `status.json`: field `open_issues` [1]
Why: both parallel submissions are public and accepted.

Before: (not quoted) runner-instruction or harness wording.

After:

````
two parallel submissions for the same problem are public and accepted, Physics Commons #17750 and #17788 (see 'novelty')
````

### 43. `status.json`: field `open_issues` [2] removed
Why: the entry concerned the unreviewed passages on #15689 and the tool environment.

Before: (not quoted) the entry said that the passages on #15689 were not reviewed and why the review started for them gave no result.

After: (removed)

### 44. `status.json`: field `due` of each entry of `milestones` removed
Why: wording about the instructions or the tool environment of the run removed.

Before: (not quoted) the due times of the runner's milestones.

After: (removed)

### 45. `status.json`: field `novelty`
Why: what is new after #17750 and #17788.

Before:

````
the explicit isomorphism; the alternating form on D and the criterion W_1 = W_1^perp of Theorem B for other Hamiltonians and its proof for Pauli codes with their measured braiding (Proposition 12);
````

After:

````
the alternating form on D and the criterion W_1 = W_1^perp of Theorem B for other Hamiltonians and its proof for Pauli codes with their measured braiding (Proposition 12), another form of the condition of #17788 on periodic planon stacks and of its proof for Pauli codes;
````

## Files left out

Raw Macaulay2 outputs of `solution/code/results/delta/` over 100 kB, written again by `./run_all.sh delta`:

| file | bytes | sha256 |
|---|---|---|
| `solution/code/results/delta/flag_A_4_1_16_delta.txt` | 638,974 | 6eb67f7bd901805be48df8eaa033334ce110f0c6858c90c4f551cade7915860c |
| `solution/code/results/delta/flag_A_6_1_33_delta.txt` | 392,801 | a1b72ec7865e12414c57e4c7cf001432a233d8a27a47913d55bda10df8528a3e |
| `solution/code/results/delta/flag_A_9_1_37_delta.txt` | 124,965 | 1c062c590236566acda5b8456b80dbe93d348b8baf4b4453c225a38548cccafb |
| `solution/code/results/delta/onegen_12_6_2_delta.txt` | 739,707 | e691181d597fdcfb0d5358b989a747f73ceea10f0cb7710ea28c70f99fb1d22a |
| `solution/code/results/delta/onegen_16_4_2_delta.txt` | 188,665 | 68cff3da0ce6c038d5bb50c52e50478748d0d968ddf9222328768d41d2135b3c |
| `solution/code/results/delta/onegen_16_4_3_delta.txt` | 351,613 | 269df265732b049c040c1ce53a6fc476ce5ad9ee703b1e86ef72e63c54524323 |
| `solution/code/results/delta/onegen_27_9_2_delta.txt` | 1,191,772 | 2cc54141a7ce248dcbf1c48154c8dcd0c0f3097c1881ed19090b2ae14cc4ff79 |
| `solution/code/results/delta/onegen_4_2_2_delta.txt` | 403,074 | 9dde0e01817b1808a72b0185481d9e55d1435618b331bba97c476527a3be7c71 |
| `solution/code/results/delta/onegen_4_2_3_delta.txt` | 1,294,426 | ff69f1aacb68ecd3e0ffc25463cd1f79b929cd5a5c77ba6f729d86e8898fe3ba |
| `solution/code/results/delta/onegen_8_4_2_delta.txt` | 1,327,297 | 97d20c3488f0d62ab5889ca39417d2269da3c0ecef4c0d25c2777b4c5b392a3e |
| `solution/code/results/delta/onegen_8_4_3_delta.txt` | 1,992,347 | 7a4865c9dfa579c365832094f73ad76393407b94fd1dbd6fbf3d6871f9d8d0f3 |
| `solution/code/results/delta/onegen_9_3_2_delta.txt` | 128,196 | 3247a38a5f9bb4ea626b1c198a4a32ce01a39027a597e1a3fe7e05b95886f53d |
| `solution/code/results/delta/twq_xcube_4_bbb_2_delta.txt` | 572,055 | 461f4b7ebe103d2c60b095577d5eba21e43db06ecd12fd094015b29769e99e41 |

Not included at all: the run's `reviews/`, `log.md`, `plan.md`, `sources/`, `tools/`, `lean/` (toolchain and built library).

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `solution/code/requirements.txt`: pinned versions for the quick part of the reproduction.
- `check_output.txt`: our re-run; `EDITS.md` (this file); `SHA256SUMS.txt`; `trace/`.
