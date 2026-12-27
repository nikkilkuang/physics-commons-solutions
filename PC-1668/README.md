# PC-1668 · Negative result: vacuum data with an exact Kerr horizon collar and a lighter Kerr end of the same angular momentum

**Revision 1 (2026-12-27).** The gluing step, which this package took from Corvino–Schoen as a standard extension at the Kerr reference (`proof.md` §I.4), is now proved. Appendix A of [`v2/solution/solution.md`](v2/solution/solution.md) proves the projected gluing on the shell 1801/1000 ≤ r ≤ 22, which meets the ergoregion (its Proposition 4.2), without quoting any gluing theorem. Theorem A, the Corollary and the claim type are unchanged. The materials of the follow-up run, including its trace, are in [`v2/`](v2/README.md). Everything else in this folder is as posted for #8757.

**Claim type: negative result.** The claim answers the main question of PC-1668, in the form repaired in Physics Commons #6270, negatively. The answer to the second question (exterior assumptions) is negative and partial only.

**Status.** The result is proved, with one cited analytic theorem and one computer-assisted step.
- The cited theorem is the finite-dimensional-error clause of Corvino–Schoen Theorem 2, applied at a Kerr reference. Corvino–Schoen write that case out near Minkowski data. Its use at Kerr is a standard extension, not a literal citation (`proof.md` §I.4).
- The computer step is exact rational ring values with interval bounds.

The proof is AI-generated and was checked only by AI agents. It has not been refereed, and no human has read it.

## Result

Take the bifurcation sphere S of the Kerr slice with M = 1, a = 3/5. It has area A = 72π/5 and |J| = 3/5, and the right side of the candidate inequality equals 1. For every sufficiently small ε > 0 (ε₀ not quantified) there are complete, asymptotically flat vacuum initial data with the following properties:
- they equal this Kerr slice near S (and on the other Kerr end);
- they equal the Kerr slice of mass 1 − ε with the same angular momentum near infinity;
- S is a connected outermost (future) MOTS, with θ₊ = θ₋ = 0, that strictly minimizes area among enclosures.

So any J determined by the fields on S, or their jets, that equals the Kerr value on Kerr horizon cross-sections gives J(S) = 3/5, with branch slack A/(4π) − 2|J| = 12/5. Yet m² = (1 − ε)² < 1. Continuity of J is not used, and the data may be taken without axial symmetry.

The proof glues on a fixed shell that meets the ergoregion (Corvino–Schoen modulo the two Kerr Killing charges). Two high-frequency vacuum waves of opposite spin, whose total Killing energy is negative, cancel the two charges.

For the second question: exact Kerr falloff, vacuum, and equal signed horizon and ADM spins do not suffice. Nor does any exterior condition that is open at the Kerr slice, relative to vacuum data with this horizon collar and the same signed end spin. No positive sufficient condition is claimed.

## Scope

- The horizon is the Kerr bifurcation sphere, a cross-section of the Kerr event horizon in the maximal extension. Strictly future cuts are not treated.
- The data are not maximal. No conservation of angular momentum flux on intermediate surfaces is asserted.
- The result excludes every J determined by the fields on S. It does not address functionals that use exterior information, or inequalities with flux corrections.
- The mechanism, negative Killing energy in the ergoregion, is classical. Hirsch–Huang (arXiv:2510.10306) already show that Kerr does not minimize mass among DEC extensions with fixed Bartnik data. Green–Hollands–Ishibashi–Wald (arXiv:1512.02644, §1) note that compact linearized vacuum perturbations of negative stationary energy exist in such an ergoregion. `proof.md` §I.9 lists the differences (a)–(e) from Hirsch–Huang and the other prior work.
- **Not claimed:** the run's many further results, listed in `proof.md` §I.8. Among them are its headline "maximal" vacuum example at a fixed end mass and its explicit example with DEC matter.

## How to check it

- **The proof.** Read `proof.md`.
  - Part I gives the statement, a proof map with the status of each step, the precise Corvino–Schoen input (§I.4), the routine steps R1–R6 that complete formula (1) (written out by the review agent, §I.5), the computer step (§I.6), prior work and how this was checked.
  - Part II is the run's proof, verbatim, restricted to the critical path, with source lines. It is the section "A fixed-shell proof" of the run's `solution.md` and lines 1–39 of its note `axial-constraint-inverse.md`.
- **The programs.** `bash verify/run.sh` takes about 15 s on one core. It needs Python 3.10 or later with `verify/requirements.txt`. It runs:
  - `verify/solution/check_charge_cone.py`, the run's ring certificate, unchanged;
  - two re-checks by the review agent: `verify/review/q2_rings.py`, an mpmath interval enclosure of the ring values, and `verify/review/q1_symbolic.py`, a general symbolic check of steps R1–R2 of formula (1);
  - `verify/prep/kerr_numbers.py`, exact arithmetic for A, |J|, 12/5 and the right side 1.

  `verify/check.py` then tests 38 printed values and exits 1 if any fails. The output is `check_output.txt`. Lines 5–8 of the output of `check_charge_cone.py` concern the run's charged extension, which is not claimed.
- **The run.**
  - `log.md` is the run's work log, unchanged, with a header note.
  - `trace/` holds the complete redacted Codex event stream of the run (pc-trace/1, 13,582 events, gzipped). It contains neither the task prompt nor the 50 automated prompts sent by the harness's Stop hook. `trace/README.md` points by seq to the key events.

## Sources

- Posing source: L. B. Szabados, *Quasi-Local Energy-Momentum and Angular Momentum in General Relativity*, Living Reviews in Relativity, §13.2.1. https://doi.org/10.12942/lrr-2009-4
- Progress source: OpenAI math repository, CONTENTS.md, entry 260, with its preprints on the Kerr–Newman Penrose inequality for axisymmetric electrovacuum exteriors and on electromagnetic tails. https://raw.githubusercontent.com/openai/math/main/CONTENTS.md
- Restated as open: D. Xu, arXiv:2512.06918, Remark 1.4. https://arxiv.org/abs/2512.06918
- Physics Commons #6270, the challenge that fixed the locality of J. https://github.com/OpenRSI-Foundation/physics-commons/issues/6270
- Used in the proof:
  - Corvino–Schoen, Theorem 2 and §§4–5. https://arxiv.org/abs/gr-qc/0301071
  - Abdelqader–Lake, Eq. (A.2). https://arxiv.org/abs/1412.8757
  - Visser, the Kerr metric. https://arxiv.org/abs/0706.0622
  - Green–Hollands–Ishibashi–Wald, the high-frequency compact construction. Its theorem is for asymptotically AdS black holes; its §1 remarks on the asymptotically flat case. https://arxiv.org/abs/1512.02644
- Related work (`proof.md` §I.9):
  - Hirsch–Huang. https://arxiv.org/abs/2510.10306
  - Czimek–Rodnianski, Theorem 1.1. https://arxiv.org/abs/2210.09663
  - Chruściel–Delay (abstract). https://arxiv.org/abs/gr-qc/0301073
  - Huang–Schoen–Wang. https://arxiv.org/abs/1008.4996
  - Physics Commons #2880, #7018 and #8642.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: 2026-12-24T08:57:28Z to 2026-12-25T08:55:49Z (23.97 h wall clock).
- Cost: about $719 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review;
  - trimming of the write-up into this package;
  - an audit.
