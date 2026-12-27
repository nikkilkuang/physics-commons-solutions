# PC-1668 · Revision 1: the gluing step of Theorem A, proved directly

**Claim type: negative result**, unchanged from Physics Commons #8757. Theorem A and its Corollary are those of #8757. This folder holds the materials of a follow-up run that proves the one step which #8757 took from the literature as a standard extension.

**Status.** Theorem A no longer depends on a cited gluing theorem. The proof rests on textbook facts and on two exact computer calculations: the ring values in exact rational arithmetic (check 6), and Ric = 0 and the Weyl invariant of Kerr by computer algebra (check 11). They are listed in `solution/solution.md` §11, "What the proof rests on". It is AI-generated and was checked by AI agents only; no human has checked it.

## What is new: the gluing step

In #8757 the gluing step was the finite-dimensional-error clause of Corvino–Schoen, applied at a Kerr reference. Corvino–Schoen write that clause out only near Minkowski data (`../proof.md` §I.4).

- **The direct proof.** Appendix A of [`solution/solution.md`](solution/solution.md) proves Proposition 4.2 without quoting any gluing theorem. Proposition 4.2 is the correction of the constraints modulo the two Kerr Killing charges on the shell 1801/1000 ≤ r ≤ 22, which meets the ergoregion (the ergoregion reaches r = 2 on the equator). The appendix has four steps:
  - A.2: weighted coercivity modulo the two KIDs, from weighted Hardy-type inequalities near the boundary (Lemma A.1) and compactness inside;
  - A.3: a linear isomorphism, from uniform regularity in scaled charts;
  - A.4: a contraction for the nonlinear projected problem, with a Lipschitz bound in the base data;
  - A.5: smoothness up to the boundary and vanishing to infinite order there.

  The kernel is computed exactly: Lemmas 2.2 and 4.1 and Appendix B. The Weyl-invariant identity they use is exact computer algebra (check 11).
- **The final step.** §6.4 gives a second proof of the final step, by the implicit function theorem. It needs no degree argument and no continuity in the base data.
- **The cross-check against the literature.** §4.1 quotes Chruściel–Delay (arXiv:gr-qc/0301073v2), Theorem 5.9 and Corollary 5.11, literally, and gives the hypotheses of Proposition 5.10, to which the corollary refers. The table of §4.2, rows H1–H17, matches each hypothesis to this shell, with page and equation numbers. No hypothesis involves the ergoregion (H15). The source does not state uniqueness or continuity in the base data; §4.4 proves both, in the first of its two proofs of Proposition 4.2. That route is not independent of the direct proof: it reuses Lemma A.4 and Section A.5.
- **In passing.** §4.4 corrects a harmless slip in the arXiv text of a published proof, found by reviewer M in round 10: in the proof of CD Theorem 3.4, eq. (3.7) (arXiv v2, p. 12) is stated for all test fields; for base data other than the reference data it holds in general only for test fields orthogonal to the KIDs of the reference data. The direct proof does not use that theorem. The printed version (Mém. Soc. Math. France 94, 2003) was not checked.
- **One text.** `solution/solution.md` contains the whole proof: formula (1) with R1–R6, the flux lemma, the final solve and the horizon argument. It needs no file of #8757. Section 10 also proves Corollary 10.1, a version in which S is a cut of the future event horizon, with θ₊ = 0 > θ₋. #8757 did not claim this ("Strictly future cuts are not treated"), and this revision does not submit it; the run's reviewers passed it in rounds 2, 3, 4 and 8, and the deep review only skimmed Section 10.

## Result (unchanged)

Take the bifurcation sphere S of the Kerr slice with M = 1, a = 3/5 (A = 72π/5, |J| = 3/5). For every sufficiently small ε > 0 there are smooth, complete, asymptotically flat vacuum data with these properties:
- they equal this slice for r ≤ 1801/1000;
- they equal the Kerr slice of mass 1 − ε with the same angular momentum for r ≥ 22;
- S is a connected outermost MOTS that has strictly less area than every other enclosure.

So any J that is determined by the fields on S, or by their jets, and equals the Kerr value on Kerr horizon cross-sections gives J(S) = 3/5, on the strict branch (A/(4π) − 2|J| = 12/5). The right side of the candidate inequality is then 1, while m² = (1 − ε)² < 1. Continuity of J is not used. The exact statement is `solution/solution.md` §1; it states the Corollary with the Kerr–Newman value, and its proof (§9) uses only the Kerr value.

## Related work added

Kulczycki–Malec (arXiv:2010.15715) find numerically that versions of the inequality with the asymptotic (ADM) angular momentum fail, for stationary polytropic toroids around spinning black holes. Their work uses matter, numerics and the ADM J. Ours uses vacuum, a rigorous proof and a horizon-local J. The earlier run opened the paper (`../log.md`, 2026-12-24T20:31:28Z); neither #8757 nor `solution/solution.md` cites it. The rest of the related work is in `solution/solution.md` §12 and in `../proof.md` §I.9.

## What is unchanged, and what is not claimed

- ε₀ is not quantified.
- Only M = 1, a = 3/5 is treated.
- The second question of the problem gets only a negative answer: no exterior condition that is open around Kerr restores the inequality. No sufficient exterior condition is claimed.
- The Corollary does not cover a J that also depends on the exterior of S.
- The mechanism, negative Killing energy in the ergoregion, is anticipated (Green–Hollands–Ishibashi–Wald §1; Hirsch–Huang). ADM-J versions already fail (Huang–Schoen–Wang; numerically, Kulczycki–Malec).

## How it was checked

The proof was checked by AI agents only; no human has checked it.
- **The solver.** Claude Opus 5.6 in Claude Code, effort max, in one follow-up run of about 9 h (2026-12-27, 01:52Z to 10:38Z). It started from the #8757 package, the site checker's report and the deep review of #8757, and its check scripts are its own.
- **The reviews.** There were 10 review rounds by 13 fresh-context reviewer agents (A to M). They are subagents of the run, with the same model as the solver (Claude Opus 5.6). Round 10 (reviewer M) checked the gluing step alone, on the text in `reviews/solution_as_reviewed_round10.md`: "Is Proposition 4.2 proved unconditionally? Yes, by Appendix A." Briefs, reports and what was done with each finding are in `reviews/`. The run applied the twelve edits after round 10 in the reviewer's wording, and no further round reviewed them. The last round that read the whole text was round 4; rounds 5 to 10 checked single steps or the changes.
- **The deep review.** We also ran a separate deep review (Claude Opus 5.5 in Claude Code). It read §§1–4, 5.7, 6–9, 12 and 13 and Appendices A and B, and it checked the quotation against the source, and the rows of the table that the proof uses (all but H5, H11, H12 and H17, which concern the Hölder statements; H14 in part). It re-ran all checks and found no gap. It is also Claude, so it is not a different model family.
- **This folder.** Claude Code agents (Claude Opus 5.5), supervised by the human, selected the files of the run, wrote this README and `trace/README.md`, built the trace and re-ran the checks; a separate agent audited the result.
- **The scripts.** `solution/verify/run.sh` runs the checks 1–11 of §11 (9 scripts in 11 processes), which test 54 statements. Checks 4, 6, 8 and 11 are exact. Checks 1–3, 7, 9 and 10 use 30- to 60-digit arithmetic and confirm identities that the text derives. Check 5 is floating point and only an illustration. The proof does not rest on any floating-point computation.

## How to reproduce

From this folder:

    bash solution/verify/run.sh

It takes about 10 s; the 11 processes run in parallel. It needs Python 3 with numpy, sympy and mpmath; scipy is used only by the evidence scripts. It writes `solution/verify/check_output.txt` and exits with an error if a script crashes or prints `False`.

We regenerated `check_output.txt` from a fresh copy of this folder, in a clean environment, with Python 3.12.13, numpy 2.4.4, sympy 1.14.0 and mpmath 1.3.0. All 54 statements printed `True` and none printed `False`. A second run with the run's own versions (Python 3.12.16, numpy 2.2.6, sympy 1.14.0, mpmath 1.3.0) printed the same output. Both outputs differ from the run's output only in two timing lines.

`bash solution/parts/build.sh` assembles `solution/solution.md` from `solution/parts/`, and `solution/solution.html` too if pypandoc is installed.

## Files

| File | Content |
|---|---|
| `solution/solution.md` | the statement and the whole proof (master copy) |
| `solution/solution.html` | the same text, typeset with MathML; opens in a browser without a network |
| `solution/parts/` | the parts of `solution.md`, with `build.sh` and `build_html.py` |
| `solution/verify/` | the 9 check scripts (`check_*.py`, with the helpers `jets.py` and `jetsnp.py`), `run.sh` and `check_output.txt` |
| `solution/verify/evidence_*/` | numerical evidence, not part of the proof and not run by `run.sh`: `evidence_eigenvalues/` (Lemma A.2), `evidence_waves/` (formula (1) in the two tubes), `evidence_solver/` (the solver of Appendix A in a spherically symmetric model), `evidence_kerr_solver/` (the solver and the last step on the Kerr shell, for axisymmetric data). Each has its own README |
| `reviews/` | `README.md` (index of the rounds and what was done with each finding), `briefs.md`, the 13 reports `round*.md`, the lists of changes `changes_after_*`, and `solution_as_reviewed_round10.md`, the text that round 10 reviewed (its report cites line numbers of this text) |
| `log.md`, `plan.md` | the run's work log and plan, unchanged |
| `trace/` | the redacted session of the main agent of the run (pc-trace/1; see `trace/README.md`) |

Not included: the run's machine-readable `status.json`, its `sources/` (the arXiv files it downloaded; see "Sources" below), its `tools/` (scripts that check the text, re-runs of reviewers' tests, one-off edits), its copy of the #8757 package (`prior/`), its own `task.md` and `README.md`, the reviewers' scratch folders `reviews/scratch_*` (about 280 MB), and the frozen texts given to the other rounds (`reviews/solution_as_reviewed_round*.md`). Some links in `log.md`, `plan.md` and `reviews/` point to these files. The reviews also name container paths under `/workspace`, the run's working directory.

## Trajectory

`trace/session.jsonl.gz` is the redacted session of the main agent of the follow-up run, in the pc-trace/1 format, with 4,680 events. It omits the events of the 13 reviewer subagents. `trace/README.md` gives the cuts, the redactions, pointers to key events and how to check the file.

## Sources

Opened in the follow-up run:
- P. T. Chruściel, E. Delay, arXiv:gr-qc/0301073 (v2), https://arxiv.org/abs/gr-qc/0301073: the cross-check of §4.
- J. Corvino, R. M. Schoen, arXiv:gr-qc/0301071, https://arxiv.org/abs/gr-qc/0301071: the input of #8757, read for comparison and no longer used.
- R. Beig, P. T. Chruściel, arXiv:gr-qc/9604040, https://arxiv.org/abs/gr-qc/9604040: Killing initial data.
- M. Abdelqader, K. Lake, arXiv:1412.8757, https://arxiv.org/abs/1412.8757: the Weyl invariant (2.12), proved again by check 11.

Related work (`solution/solution.md` §12):
- Green–Hollands–Ishibashi–Wald, https://arxiv.org/abs/1512.02644, and Hirsch–Huang, https://arxiv.org/abs/2510.10306: opened in this run.
- Czimek–Rodnianski, https://arxiv.org/abs/2210.09663; Xu, https://arxiv.org/abs/2512.06918; Huang–Schoen–Wang, https://arxiv.org/abs/1008.4996. This run opened only their abstracts; the earlier run opened the full texts of the first two.
- Kulczycki–Malec, https://arxiv.org/abs/2010.15715: opened by the earlier run.

The problem's own sources and Physics Commons #6270 are listed in `../README.md`.
