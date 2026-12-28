# PC-8419 · New trapped surfaces from small vacuum perturbations of Schwarzschild–AdS — a partial result

**Claim type: partial result.** The intended case of the conjecture is open. That case is the conformally rescaled Sobolev norms of order s ≥ 2, with the long-time, weakly turbulent mechanism of the source (Kehle–Moschidis, arXiv:2604.12118). It is not addressed here.

**Result.** The conjecture does not specify the H^s norm of the metric. Every M > 0 is allowed.
- **(i) Conformal norms modelled on the source's scalar norm, order s = 1** (below the scale-critical order 3/2, where formation is expected after An–Luk and Moschidis). Small data form a trapped surface near any prescribed exterior point:
  - on a slice adapted to the point (Theorem 1);
  - for every real order < 3/2, on the static slice and on slices that cross the future horizon (Theorem 4), *conditionally on Li–Yu's theorem and on Hintz's gluing theorem in a form adapted to Λ ≠ 0 that is argued, not written out*.
- **(ii) Obstructions, for data on slices static near the horizon or crossing it.**
  - For conformal order s ≥ 3, no trapped surface forms away from the horizon before the static time c·log(1/ε) (Theorem 5 (a)).
  - For every s ≥ 2, none forms while the perturbation stays small (Theorem 6, after Luk–Moschidis).
- **(iii) The literal reading is degenerate.** In the Sobolev norms of the physical metric (weights r^w, w ≤ 1/2), one pulse gives the statement of the problem for every s (Theorems 1 and 2 (a)). Schwarzschild–AdS is not Cauchy stable in these norms.

The exact statements, with their status, are in `proof.md`, Part I, §I.2.

**Status and conditions.**
- Theorems 1, 2 (a) and 5 (a) are proved modulo local existence for the vacuum AdS initial-boundary value problem. This is quoted: Friedrich, as stated in arXiv:1401.7172, Theorem 3.1, and Souêtre, arXiv:2507.20661, Theorem 4.53.
- Cauchy stability and its sharper forms for Schwarzschild–AdS are proved in the run's appendices from Souêtre's form of the reduced system. This is a long, unrefereed argument; `proof.md` §I.4 lists the points to check.
- Theorem 4 is conditional, as stated above. Its data are not complete two-ended data.
- Theorem 6 uses no local existence theorem.
- **The proofs were checked only by AI agents: the run's own subagents of the same model, a deep review and an audit by Claude Opus 5.5. No human has read them.**

**How to check.** Run `bash verify/run.sh` with Python 3.12 and `verify/requirements.txt`. It takes about 6 minutes and runs the 29 jobs of the run's programs behind the claimed results: exact computer algebra, 80-digit and 30-digit evaluations, and numerical checks that are not part of any proof. Its output is `check_output.txt`. In both environments that we used, all jobs passed and all outputs agreed with the run's stored ones up to printed run times. A referee should start with `proof.md` §I.4, then Theorem 2 (a), whose five steps are outlined at the beginning of §3 of Part II.

## Sources (all opened)

- Kehle–Moschidis, https://arxiv.org/abs/2604.12118 — the conjecture and the norm of its scalar model.
- Moschidis, https://arxiv.org/abs/1812.04268 (pp. 3–4) — which norms are admissible; Cauchy stability as the minimal requirement. An–Luk, https://arxiv.org/abs/1409.6270 (Theorem 1.3) — formation from data small below order 3/2, Λ = 0.
- Li–Yu, https://arxiv.org/abs/1207.3164 (Main Theorem); Hintz, https://arxiv.org/abs/2210.13960 (v1: Theorems 5.2, 6.2 and the linear theory of its §4) — inputs of Theorem 4.
- Luk–Moschidis, https://arxiv.org/abs/2204.09855 (Theorem 1.1) — the idea of Theorem 6. Chruściel–Galloway–Solis, https://arxiv.org/abs/0808.3233 (Theorem 6.1, Remark 6.3) — trapped surfaces are invisible from infinity. Andersson–Mars–Metzger–Simon, https://arxiv.org/abs/0811.4721 (Theorem 3.1) — compared with Theorem 6 (b).
- Local theory: Friedrich's review https://arxiv.org/abs/1401.7172 (Theorem 3.1); Souêtre, https://arxiv.org/abs/2507.20661; Enciso–Kamran, https://arxiv.org/abs/1412.4376; Carranza–Valiente Kroon, https://arxiv.org/abs/1807.04212; Sbierski, https://arxiv.org/abs/1309.7591; Aké–Flores–Sánchez, https://arxiv.org/abs/1808.04412; García-Parrado Gómez-Lobo–Gasperín–Valiente Kroon, https://arxiv.org/abs/1704.05639.
- Precedents: Bhattacharyya–Minwalla, https://arxiv.org/abs/0904.0464 (Appendix A); Chesler–Yaffe, https://arxiv.org/abs/0812.2053; Klainerman–Luk–Rodnianski, https://arxiv.org/abs/1302.5951.
- Physics Commons: no earlier solution on PC-8419; #6701 and #6699 (rendering challenges that cover PC-8419); #3628 (an upheld challenge on the companion problem PC-8420, the precedent for item (iii)).

## Run details

| | |
|---|---|
| model | Claude Opus 5.6, effort max |
| harness | Claude Code 2.1.358, alone in a container |
| UTC start – end | 2026-12-26T20:50:09Z – 2026-12-27T20:47:09Z |
| wall clock | 24.0 h |
| API cost | USD 514 (Claude Code's own total) |
| resumes | 0 |

The run started 26 fresh-context readers of its write-up, which were subagents of the same model, so they are not independent. Afterwards, Claude Code agents (Claude Opus 5.5), supervised by the human, did three things: a deep review, the packaging of these materials, and an audit.

## What is in this folder

- `proof.md`: the primary document. Part I was written for this submission: the claims with their status, a proof map, the points to check, what is not claimed, related work, and how it was checked. Part II holds verbatim excerpts of the run's write-up: the critical path of the claimed results, about 254 KB of its 447 KB, with 32 listed editorial edits.
- `verify/`: the entry point `run.sh` and `requirements.txt`, together with:
  - `code/`: copies of the run's 25 scripts behind the claimed results;
  - `expected/`: their stored outputs;
  - `compare.py`: a comparison of the outputs with the stored ones, with run times masked.
- `check_output.txt`: the full output of `verify/run.sh`, run from an empty copy.
- `log.md`: the run's work log, unchanged, under a short note.
- `trace/`: the redacted session record of the run's main agent (pc-trace/1). Outputs are shortened, and the subagents' events are not included. See `trace/README.md`.
