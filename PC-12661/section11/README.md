# PC-12661, Section 11: how the repairs A1–A7 carry over to a general orbit surface

This folder answers the request in the maintainer's reply of 2026-12-28 on issue #8642: "A short written version of how A2 to A7 carry over to Section 11 would be a useful next addition to this thread." It is an addition to the materials of PC-12661 in `../` and changes none of them. `../proof.md` (Part I with Appendix A, and Part II), `../README.md` and `../verify/` are those of revision 1. The statement of the result does not change.

The main text is [`carryover.md`](carryover.md). It is written as an Appendix B to Part I of `../proof.md`, in its notation ([A] is Part II; A1–A9 and A.R are Appendix A), but it has not been merged into `proof.md`. A one-page summary is [`short_version.md`](short_version.md). [`map.md`](map.md) lists every place in Sections 11–14 where A1–A7 are used, with the line numbers of `../proof.md`, and says what each use needs.

## Result

**Every step of Sections 11–14 that rests on one of A1–A7 has a written proof on a general orbit surface.** A4(i) and A7 carry over verbatim, the other repairs with changes. This table is the one of the run's README:

| Repair | On a general orbit surface |
|---|---|
| A1, first half (ρ̄ ≤ πR on B_R) | with changes: the global map Υ is replaced by a local statement |
| A1, second half (\|z̄\| < 8R) | **fails as stated** if the compactified orbit surface is not a disc, because z̄ is multivalued (if it is a disc, the bound holds with z̄ = 0 on one of the σ_i). With changes: a bound 4.2R for the conjugate function of the end, carried down the gradient lines of ρ̄. It gives a second proof of Lemma 11.3 |
| A2 (flux at infinity) | with one change |
| A3 (dZ̄ ≠ 0 on ∂B_R) | true if the compactified orbit surface is a disc; **false as stated** in general. The counterexamples (Proposition B.6) use data that satisfy all hypotheses of Theorem 3 and, for every large R (in suitable coordinates of the end), a suitable f as in (2.5) with N = 1, not a solution of the coupled system. For solutions of the coupled system the statement is true if R is large and κR² ≤ 1 (Proposition B.6′, not needed). With changes: the argument proves dw ≠ 0 for local isothermal coordinates w, which is what Section 11 uses |
| A4(i), A7 | verbatim |
| A4(ii), A5 | with changes |
| A6 | with one change |

Section 11 uses neither the bound |z̄| < 8R nor dZ̄ ≠ 0 on ∂B_R in its literal form. In Sections 2–7 (and in [A §9.2(a)]) the compactified orbit surface is a disc, and both statements hold there as printed. No constant that [A §11.6] needs to be uniform changes, and the order of the choices there is the same (B8). A8 was checked for Section 11 in Appendix A; B9 adds one more use of Lemma 6.2, of part (ii), which contains no cut-off function; it also notes that [A §14.2] repeats the sentence that A9 corrects in [A §7.2], and that [A §13.6(b)] refers to [A §7.2]; the rectangles of A9 work in both places.

**What is proved and what is only computed** (from the run's README):
- Proved, given the standard results in A.R and B.R: all verdicts in the table, including the two failures. The bounds of ρ̄ (first half of A1), of the conjugate function (Lemma B.4) and of dZ̄/dZ − 1 (B2.2) have a second, different proof, (B2.3), with smaller constants.
- Computed only (no part of any proof): the scripts in `checks/`.
- Not known: whether critical points of ρ̄ can lie on ∂B_R for *solutions* of the coupled system when R is not large or κR² > 1. Section 11 allows this case and does not need to know.

## How this was checked

- **Written arguments.** `carryover.md` gives an argument, or a located failure with a replacement, for each of A1–A7 (sections B0–B9), and ends with B.R, the standard results that it uses and that are not in A.R.
- **Fresh-context reviewers.** During the run, 25 reviewer agents in fourteen rounds tried to refute the verdicts. They are subagents of the run, and all of them ran on the author's model, Claude Opus 5.6: the harness of the run sets the model of every subagent to the model of the run (the run's cost record lists no other model), so the setting with which the agent tried to give four of them another model had no effect. They were started without the author's notes, but they can share the author's blind spots, and reviewers A to R knew the claimed verdicts from their instructions. Round 1 found two gaps, both repaired: the first counterexample to A3 did not satisfy the constraint equations (the present Proposition B.6 follows that reviewer's idea), and the cut-off function in (11.13) has to be Lipschitz (Lemma B.7). The later rounds found minor and cosmetic points only, all corrected or answered, and no round refuted a verdict. In round 10, two reviewers first decided from `../proof.md` alone how each repair carries over; their verdicts agree with the write-up for every repair (their instructions contained two hints; see `reviews/round10_response.md`). In round 11, a reviewer listed all uses of A1–A7 from `../proof.md` alone and compared the list with `map.md`; this added three places that need no new argument. `reviews/coverage.md` shows who derived which part again, what nobody checked, and where a human check would be worth most.
- **Computations** (`checks/`; no proof rests on them). They are described in `checks/README.md`. All of them were run again for this folder, except the computation of the lists of random surfaces (see there).
- **What nobody checked** (from `reviews/coverage.md`): the proofs of the standard theorems that are quoted; the accepted proof beyond the places that the repairs touch; and the last two additions of the run, one clause each in B5 and B8 after round 14, which only the author checked.

Only AI agents have checked these proofs; no human has read them.

## Standard results and sources

- Most of the standard results in A.R (Appendix A of `../proof.md`) are quoted there from memory.
- For the results added in B.R the run either gives a short proof, or read the statement, not the proof, in a source; a few elementary facts are only named. The papers whose statements B.R uses are:
  - G. Alessandrini, V. Nesi, *Locally invertible σ-harmonic mappings*, https://arxiv.org/abs/1810.03003 (Section 2: the representation u = h∘χ of weak solutions of div(σ∇u) = 0, which the paper attributes to Bers–Nirenberg and Bojarski; Lemma B.1);
  - V. Gol'dshtein, V. Pchelintsev, A. Ukhlov, *Quasiconformal mappings and Neumann eigenvalues of divergent elliptic operators*, https://arxiv.org/abs/1903.11301 (Theorem 2.2: invariance of the Dirichlet form under quasiconformal maps);
  - Y. Kim, *Piecewise smoothness for linear elliptic systems with piecewise smooth coefficients*, https://arxiv.org/abs/2206.07884 (Theorem 1.8: regularity for transmission problems, which A.R quotes from memory);
  - Y. Wang, *Small perturbation solutions for parabolic equations*, https://arxiv.org/abs/1111.5888 (Theorem 1.1; only for Proposition B.6′, which no verdict needs);
  - and [Ch] of the reference list of `../proof.md` (P. T. Chruściel, https://arxiv.org/abs/0710.3680, Theorem 2.7 and (2.46); B2).
- The other results of B.R are standard theorems whose statements the run read in encyclopedia articles (the English Wikipedia, 2026-12-29), without checking them further. Among them are the measurable Riemann mapping theorem and basic facts on quasiconformal maps, Weyl's lemma, the existence of isothermal coordinates, the open mapping and identity theorems, the argument principle, the Schwarz–Pick lemma, the Schwarz reflection principle, the classification of compact surfaces and the Jordan curve theorem, the Riemann–Roch theorem (for the degree of the divisor of a meromorphic 1-form), the trace and Rellich–Kondrachov theorems, the Riemann mapping theorem with boundary regularity, the Hopf lemma and De Giorgi's theorem, and, for Proposition B.6 only, the area theorem, the Koebe quarter theorem, Montel's theorem and Hurwitz' theorem. B.R names each article and where the result is used.
- Not opened: the works of Li–Vogelius and Li–Nirenberg (the case m = 0 of Kim's theorem), Savin's elliptic small perturbation theorem (only Proposition B.6′), and Bers–Nirenberg and Bojarski.
- Opened by the run but not used: R. Magnanini, S. Nicaise, M. Chauvier, *Critical points of solutions of elliptic equations in divergence form in planar non simply connected domains with smooth or nonsmooth boundary*, https://arxiv.org/abs/2601.07412 (related to the count of critical points (B3.1), which B3 derives from the Riemann–Roch theorem instead), and H. Yu, *Small perturbation solutions for nonlocal elliptic equations*, https://arxiv.org/abs/1609.01375 (found in the search for Savin's theorem).

## If the text were merged into proof.md

This is not done here. From the run's README: if the text is added to `proof.md`, three passages of Appendix A become outdated: the end of the remark in A1 ("In that setting, Steps 1 and 3 need the strong maximum principle … This appendix does not check Section 11 further."), the item on the strong maximum principle in A.R (B1a does not use it), and in A.R, "Scope", the sentence "This appendix does not check how the repairs A1–A7 carry over there". Outside Appendix A, l. 9 of `proof.md` (Part I "adds no mathematics, with one exception: Appendix A") would become false, and l. 11 ("together with the repairs in Appendix A") and l. 114 ("the standard results listed in Appendix A, A.R"; also l. 49 of the package's `README.md`) would be incomplete. The overview line on [A §11] (l. 66) could name Appendix B, as l. 57–61 name Appendix A.

Sentences of Sections 11 and 12 that rest on the repairs and would then need a reference to Appendix B (line numbers of `../proof.md`): l. 1267 (Lemma 11.1(ii); B1a), l. 1269, 1271 and 1283 (the interface; B3), l. 1276 (α = 0 on Γ; B4), l. 1281 (fluxes at infinity, at the axis, at Σ and at ∂B_R; B2–B4), l. 1288 (Proposition 3.1; B4), l. 1290 (Theorem 4.1; B1a, B4–B7), l. 1291 (Lemmas 6.2 and 6.3; B4), l. 1299 (Lemma 11.3; B1b, B3, B4), l. 1311 (the function u in (11.7) is Lipschitz; B4), l. 1316 (Sobolev inequality on {ρ̄ > Λ}; B3, item 3), l. 1328 and 1349 (integration by parts and Stokes' theorem in (11.10), (11.12); B4), l. 1378 (the cut-off function in (11.13) is Lipschitz; B4), and l. 1397–1401, 1429–1435 and 1472 (complex structure at ∂B_R; B3, item 6). The finiteness of 𝓔, which 11.4–11.6 and Section 12 use, rests on B2. Places that use only a conclusion, for example ρ̄ ≤ 4R, are not repeated here; `map.md` lists every place. None of the sentences has to be withdrawn. One is not exact: "All other arguments of Section 5 are local" in l. 1290 (B9, item 3).

## Files

- `carryover.md`: the write-up (Appendix B), unchanged from the run.
- `short_version.md`: its one-page summary; one sentence of its header note changed (it said "Not published").
- `map.md`: the places in Sections 11–14 where A1–A7 are used; the pointer to the line numbering changed from the run's copy of `proof.md` to `../proof.md`, which is the same file.
- `checks/`: the run's scripts with their saved outputs, and `checks/README.md` on how to run them and what they test, with the results of the rerun made for this folder.
- `reviews/`: the 25 reports of the reviewers (`round<k>_<letter>.md`), their scripts and outputs (`round<k>_<letter>_scripts/`), the run's answers to each round (`round<k>_response.md`), and `coverage.md`. The reports refer to earlier versions of the text, and to files of the run's scratch folder, which is not included. Three arguments in the text are due to reviewers: the idea of Proposition B.6 (B), the second proof (B2.3) (J), and Remark (2) in B1a (S).
- `log.md`: the run's work log, unchanged, under a header note.
- `trace/`: the redacted session record of the run's main agent, with the task prompt (`trace/README.md`).

The run's own README is not included as such: its verdict table and its last two paragraphs are quoted above, and its section on the checks is `checks/README.md`. The run's plan, status file and scratch folder are not included.

## Run details

- Solver: an autonomous targeted write-up run with Claude Code 2.1.358 and Claude Opus 5.6 (effort max), alone in a container (16 CPUs), with internet access that its instructions restricted to scholarly and software sources (its network use was audited). Its inputs were the accepted materials with revision 1, the report of the post-acceptance audit, and the maintainer's reply of 2026-12-28; the task prompt is `trace/prompt.txt`.
- UTC start 2026-12-29T00:36:31Z, end 2026-12-29T12:32:37Z; wall clock 11.9 h of a 12 h budget; no resumes.
- API cost: 340 USD (Claude Code's own total, including the 26 subagents).
- Afterwards: this folder was assembled from the run's files by a Claude Code agent (Claude Opus 5.5), supervised by the human. It made the changes listed under Files, wrote this README, `checks/README.md` and the header note of `log.md`, re-ran the scripts and built `trace/`. It did not check the mathematics.
