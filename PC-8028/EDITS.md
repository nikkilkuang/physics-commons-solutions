# Edits made for this submission

The files of this folder are the run's files (GPT-6.2 Astra in the Codex CLI 0.177.3, 2026-12-31) with the edits below
and nothing else, apart from the new files listed further down. The edits were made by the packaging agent (Claude Opus
5.5) following a deep review of the run ("review fix" numbers refer to it) and the instructions of the human
("decision" numbers). `reviews/solution_reviewed.md` is the run's final `solution/solution.md`, unchanged, so
`diff reviews/solution_reviewed.md solution/solution.md` shows the edits of the proof.

The additions to `solution/solution.md` are marked *added for this submission* (or *edited for this submission*) in the
text. They state the scope and the critical path of the proof (which steps the theorem uses and which only show that the
construction is sharp), cite related work, credit the sparse computation that §5 adapts, and add one sentence on the
randomized form of overlap concentration that applies the paragraph's own argument to the averaged overlap. They add no
step to the proof. One heading was changed: the run's "(M2)" label of the near-minimizer estimate (14) became "Remark
(not needed for the theorem; it shows sharpness)".

New files: the header of `README.md` (above its line), `EDITS.md`, `solution/requirements.txt`, `solution/verify.sh`,
`reviews/solution_reviewed.md` (a copy of the run's final proof), `independent_checks/` (written by our reviewer; see its
README), `trace/`, and the header notes of `log.md`, `plan.md`, `reviews/01-grid-and-quartic.md`,
`reviews/02-sparse-transfer.md`, `reviews/03-final.md` and `sources/M1.md`. Not included from the run: `task.md` (the
problem statement on the Physics Commons site), its empty `work/` folder, and in `sources/` everything except `M1.md`
(downloaded papers, extracted texts, TeX sources, saved search and API responses, issue bodies, sibling manuscripts,
publisher pages).

Each `old` text below occurred exactly once in its file. Line breaks inside `old` and `new` are shown as spaces.

## `solution/solution.md`
1. (decision 1 (scope line), review fix 7; decision 2 / review fix 1 (Demin); review fix 4 (critical path)) Three paragraphs at the end of section 1: the scope of the theorem with its quantitative limits, the critical path of the proof (which steps the theorem uses and which only show sharpness), and the relation to other work, including the one Zenodo record that announces a dense analogue. They restate what sections 2-6 do; no step is added.
   - old: «The grid optimization gives their prescribed second moments, and a direct calculation on the sparse tree gives the energy of these updates.»
   - new: «The grid optimization gives their prescribed second moments, and a direct calculation on the sparse tree gives the energy of these updates.  **Scope (added for this submission).** The theorem does not prove Assumption 1 of the posing paper (attainment of $\mathrm{ALG}_\xi$ when $\xi''(0)\ne0$); it reaches the target without it. The proof takes $K$ grid intervals ($K-1$ field updates) with $K$ of order $\xi''(1)/\epsilon^2$: (12) bounds the cost of delaying the incoming field by one step only by $\sqrt{\|\xi''\|_\infty/K}$, and §6 takes this below $\epsilon/5$ (here $\|\xi''\|_\infty=\xi''(1)$). The density threshold $\alpha_0$ comes from the limit (15) and is not explicit. Predicates with Fourier weight in degree one are not covered; the problem asks only for even predicates. The circuit statement at the end of §6 keeps the hypotheses of the posing paper's Corollary 7 and of the upper bound it uses.  **Critical path (added for this submission).** The theorem uses (1) only for bounded nonnegative step parameters (the pulses $\mu_\eta$ in (5)), then (5), the existence of the grid minimum (end of §2), (7), (8) and (6) in §3, (10)–(13) in §4, (15)–(21) in §5, and the order of choices in §6. The extension of (1) to the whole class $\mathscr L_\xi$ (the last sentences of the paragraph after (1)), the upper half of (9), the remark containing (14) with the paragraph after it, and the sentences of §6 that refer to (14) show that $D_K\to\mathrm{ALG}_\xi$, that is, that the construction is sharp; the theorem does not need them. The terminating offline search in the second paragraph of §6 makes the choice of the updates computable; an existence statement does not need it either.  **Relation to other work (added for this submission).** As far as we found, the theorem above, for the sparse random CSP and every even predicate, and its consequence for the circuits of the posing paper's Corollary 7 (end of §6) are new. A dense analogue without minimizer hypotheses is announced in an unrefereed Zenodo record that appeared one day before the run that wrote this proof: Daniil Demin, *A Sharp Algorithmic and Prediction Threshold for Multispecies Ising Spin Glasses*, 2026-12-30, [doi:10.5281/zenodo.25771198](https://doi.org/10.5281/zenodo.25771198). We read its full text (46 pages, dated 30 December 2026), which the human contributor obtained because the record could not be opened from our network. It treats finite multispecies Gaussian Ising spin glasses (Gaussian couplings, fixed mixtures of interaction orders 2 ≤ p ≤ d) "without assuming existence of variational minimizers"; its threshold is given by "an operational discrete-path variational formula over Brownian-filtration sign martingales" with 0 ≤ A_n − A ≤ C n^{−1/2}, coincides in the single-species case with the relaxed Ising Parisi infimum, and for "Euclidean B-Lipschitz cube maps" it gives a sharp B = o(N) obstruction versus O(1)-Lipschitz attainment. It does not treat sparse random graphs, hypergraphs or Max-CSPs. The run did not see this record. The proof here is self-contained and does not use it. That record's dual over second-moment constraints at finitely many times, with multipliers on vanishing pulses (its §2), and its delayed-gradient attainment without optimizer assumptions (its §4) are close in idea to §§2–4 here; no priority is claimed for them.»
2. (review fix 4) Say after (9) that only its lower half is used for the theorem.
   - old: «Fixing any near-minimizer first in the upper bound shows $D_K\to\mathrm{ALG}_\xi$.»
   - new: «Fixing any near-minimizer first in the upper bound shows $D_K\to\mathrm{ALG}_\xi$. *Added for this submission:* the theorem uses only the lower half of (9), which is (5); the upper half, which needs (1) on the whole class, shows that the grid value is sharp.»
3. (review fix 4 (drop "M2", mark (14) as not needed); decision 3) The label M2 is an internal checkpoint of the run; (14) is a sharpness remark that the theorem does not use (deep review, critical path).
   - old: «**Near-minimizer estimate, including the pure quartic case (M2).**»
   - new: «**Remark (not needed for the theorem; it shows sharpness): near-minimizer estimate, including the pure quartic case.**»
4. (review fix 5 (credit #319 sections 3-4 and CHM Theorem 29)) State that section 5 adapts the computation of the accepted PC-5975 manuscript (#319), say what that computation is and what is extended, and credit the posing paper's state evolution as the pattern, with the reason it is not applied verbatim (taken from the run's plan.md, "Route decisions").
   - old: «The leave-one-clause calculation here is related to the posing paper's sparse message passing and to the finite-grid XOR calculation in §§3–4 of the accepted PC-5975 manuscript.»
   - new: «The leave-one-clause calculation here adapts the finite-grid XOR calculation in §§3–4 of the accepted PC-5975 manuscript (*edited for this submission:* there, the conditional means of the sign of a Brownian endpoint on a fixed grid are run as messages on a Gallager XOR ensemble, and the first-order clause score pairs increments on adjacent grid intervals). The calculation below extends it to bounded smooth readouts of all grid increments, to every even predicate, and to the model with replacement and Poisson degrees. It follows the pattern of the posing paper's Gaussian state evolution (its Theorem 29; Theorem 4.3 of arXiv:2310.01563), which is not applied verbatim because the updates there have the form of a previsible coefficient times the latest field; (18) is proved directly.»
5. (review fix 5 (P6, "in the expectation")) One sentence on the randomized version of overlap concentration, in both wordings of the posing paper (published: after Definition 4; arXiv:2310.01563, after its definition). It applies the paragraph's own argument to the overlap averaged over the random marks.
   - old: «Hence their empirical overlap concentrates around its mean, for each $t\in[0,1]$, including over the algorithm randomness.»
   - new: «Hence their empirical overlap concentrates around its mean, for each $t\in[0,1]$, including over the algorithm randomness. *Added for this submission:* for randomized algorithms the posing paper asks that the w.h.p. statement and the expectation in its overlap condition also vary over the internal randomness (published version, after Definition 4), which is what was just shown; its arXiv version says "both w.h.p. and in the expectation". The averaged form holds as well: averaged over the random marks, the product of the two output spins at a vertex is still a bounded function of the finite-radius neighborhood, so the same two-vertex argument applies.»

## `solution/verification.md`
6. (review fix 6; decision 3) Say plainly that the numerical parts test K = 2 only, what they do not exercise, and where the K >= 3 and end-to-end checks are; point to verify.sh. Replace "the workspace root" (the run's container) by the folder root.
   - old: «All checks run offline from the workspace root with Python, NumPy, SciPy, and SymPy.»
   - new: «All checks run offline from the folder root (the folder that contains `solution/`) with Python, NumPy, SciPy, and SymPy; `sh solution/verify.sh` runs all three and compares their outputs with the archived files named below.  **What these checks do and do not test (added for this submission).** Their numerical parts use only $K=2$: one multiplier in the grid problem (for $\xi(t)=t^4$) and one field step in the two tree programs, whose readout $\operatorname{erf}((s+u)/\sqrt2)$ is an explicit function, not the grid optimizer. They therefore do not exercise the conditions (7) for several multipliers, the step from (7) and (8) to (6) at grid points between active multipliers, the induction (18) over several field steps, or the integration by parts in (21) over several times. Checks with $K$ up to 6 for the grid problem and end-to-end runs of (16)–(17) on random signed XOR instances with $K=3,4$ were written afterwards by our reviewer, a separate AI agent; they are in `../independent_checks/`.»

## `README.md`
7. (review fix 3 / P7; decision 5) The final review is a self-review by the authoring model; say so in the link text.
   - old: «[Final referee report](reviews/03-final.md)»
   - new: «[Final self-review](reviews/03-final.md)»
8. (review fix 4) (14) is a sharpness remark, not needed for the theorem.
   - old: «The quartic near-minimizer estimate is (14), and the sparse transfer is (15)–(21).»
   - new: «The quartic near-minimizer estimate (14) is a sharpness remark that the theorem does not need, and the sparse transfer is (15)–(21).»
9. (review fix 3 (full-solution rule); decision 5) Replace the same-author / pending-review caveat by the neutral fact that the reviews are self-reviews.
   - old: «All reviews were conducted by the same author. Independent human review is pending. [Grid review](reviews/01-grid-and-quartic.md) · [Sparse review](reviews/02-sparse-transfer.md)»
   - new: «The three reviews in `reviews/` are self-reviews by the authoring model, written within minutes of the proof; they are not independent. [Grid self-review](reviews/01-grid-and-quartic.md) · [Sparse self-review](reviews/02-sparse-transfer.md)»
10. (review fix 2; decision 2 (novelty claim removed)) Say what the run's search covered and drop its novelty sentence ("No checked source supplied the unconditional construction"); the later checks and the prior work are in the header above, the only place in this file that discusses them.
   - old: «The December 31, 2026 search covered arXiv records newer than the problem card's literature date, broader topical queries, and the Semantic Scholar citers of both the posing paper and Sellke. No checked source supplied the unconditional construction.»
   - new: «The run's search on December 31, 2026 covered arXiv records newer than the problem card's literature date, broader topical arXiv queries, and the Semantic Scholar citers of both the posing paper and Sellke; it did not query OpenAlex. The later checks made for this submission, and the prior and related work they found, are described under "Prior and related work" in the header above.»
11. (decision 9 (no container paths); reproduction) Run from this folder; point to the pinned requirements and verify.sh.
   - old: «Run from the workspace root. The scripts used Python 3.12.16, NumPy 2.2.6, SciPy 1.15.3, and SymPy 1.14.0.»
   - new: «Run from this folder. The scripts used Python 3.12.16, NumPy 2.2.6, SciPy 1.15.3, and SymPy 1.14.0 (pinned in `solution/requirements.txt`); `sh solution/verify.sh` runs all three and compares their outputs with the archived ones.»
12. (decision 9) The files are now published; the run's sentence described its local state.
   - old: «The run log, plan, and status are local. Nothing was submitted or published.»
   - new: «The run's log, plan and status file are included under header notes.»

## `status.json`
13. (decision 9) Header note for the status file.
   - old: «{   "updated"»
   - new: «{   "note": "Added for this submission: the run's status file, with the edits listed in EDITS.md (the headline carries the conditions of the theorem; reviews 01-03 are labelled as self-reviews by the authoring model; the last sentence of novelty is replaced; the pending-review item is removed). Otherwise it records the state of the run at the time of updated; M1 and M2 are internal checkpoints set by the run's prompt. After the run the checks were reproduced and the package audited; see README.md.",   "updated"»
14. (decision 1; review "Strongest surviving claim") The headline carries the conditions of the theorem (every eps, sufficiently large fixed density).
   - old: «reaching the extended Parisi coefficient without assuming its infimum is attained."»
   - new: «reaching E[f] + (ALG_xi - eps)/sqrt(alpha), for every eps > 0 and every sufficiently large fixed clause density alpha, without assuming that the infimum defining ALG_xi is attained."»
15. (decision 9; review P7) Label the three reviews as self-reviews by the authoring model.
   - old: «The proof in solution/solution.md passed the separate same-author referee reports in reviews/ after corrections.»
   - new: «The proof in solution/solution.md passed the run's three referee reports in reviews/ after corrections; all three are self-reviews by the authoring model, not independent.»
16. (decision 2 / review fix 1 (novelty wording)) Remove the run's novelty claim and state what is new relative to the one record that announces a dense analogue.
   - old: «The checked literature, post-2026-12-13 arXiv search, both citation lists, and three named sibling submissions yielded no previous unconditional result for this target.»
   - new: «As far as we found, the sparse random Max-CSP statement for every even predicate (and the log-depth circuit corollary) is new. A dense analogue without minimizer hypotheses is announced in an unrefereed Zenodo record by Daniil Demin published one day before the run (doi:10.5281/zenodo.25771198; its full text was read after the run; it treats dense Gaussian models only, not sparse random graphs, hypergraphs or Max-CSPs; the run did not see it). The proof is self-contained and does not use it; no priority is claimed for the finite-grid idea.»
17. (review fix 3 (full-solution rule)) Remove the pending-review item.
   - old: «"open_issues": [     "Independent human review of the proposed proof is pending."   ]»
   - new: «"open_issues": []»

## `log.md`
18. (decision 9 (no /workspace paths)) Container path removed.
   - old: «Ran date -u, ls -la /workspace, command -v pdftotext.»
   - new: «Ran date -u, ls -la, command -v pdftotext.»
