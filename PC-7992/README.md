# PC-7992 · Gauge-invariant master evolution for Myers–Perry: partial result in D=5 (ab≠0, a²≠b²). The five extreme Weyl components obey a closed, non-hyperbolic 5×5 equation of least order five, and an operator of order at most eight recovers the full gauge-invariant curvature from them

**Claim type: partial result, five dimensions only.** The equation is **not hyperbolic**, so it is not the wave-type system that the problem asks for. Nothing is claimed in D≥6. The proofs are AI-written and unrefereed. No human has read them. They were checked only by AI agents.

## Result

On every five-dimensional Myers–Perry exterior with mass μ>0 and spins satisfying ab≠0 and a²≠b² (extremal included), the five real components W of the linearized boost-weight +2 Weyl tensor along either principal null direction are gauge invariant. For every smooth vacuum perturbation they satisfy an explicit closed real 5×5 linear system (448) of total order five, which is **not hyperbolic**: it has nonreal characteristic roots, so it is not a wave-type evolution, and five time traces give only local uniqueness.

- **R1.** (448) holds for every smooth vacuum perturbation h.
  *Status: AI-written, unrefereed, computer-assisted proof, conditional on Lyu–Zhao (arXiv:2612.37609) (S35)–(S39) and Zhao–Lyu (arXiv:2611.21591) (S25)–(S28) (unrefereed preprints, not re-derived). A review agent confirmed (448) on metric jets without Lyu–Zhao, at six sample points only.*
- **R2.** No nonzero linear differential equation of total order ≤4 holds for W: its four-jet is free, of dimension 630. So five is the least possible order.
  *Status: AI-written, unrefereed, computer-assisted proof (exact modular rank certificates). It does not use Lyu–Zhao. The review read the argument and did not re-run it; `verify/run.sh` re-runs the run's programs.*
- **R3.** (448) has nonreal characteristic roots (for example τ = ±0.6371i, ±0.7421i along dy + τ·dt at (a,b,μ,r,y) = (3,1,20,5,2)). It is therefore not hyperbolic. Five Boyer–Lindquist time traces give uniqueness near the slice (Holmgren), and nothing more.
  *Status: argued in the run's proof; the review confirmed the nonreal roots numerically at two points. The global uniqueness argument of the run is not claimed.*
- **R4.** An explicit differential operator of order ≤8 recovers the rank-25 gauge-invariant curvature quotient T from W. It divides by ab.
  *Status: AI-written, unrefereed, computer-assisted proof, conditional on Lyu–Zhao (S35)–(S39) and Zhao–Lyu (S25)–(S28) (unrefereed preprints, not re-derived). The review confirmed it on metric jets at one point (five label sets).*
- **R5.** So W=0 on a coordinate ball if and only if the perturbation there is pure gauge plus a change of mass and spins.
  *Status: AI-written, unrefereed proof (R4 with the run's Theorem 8.4, which does not use Lyu–Zhao), conditional through R4 on Lyu–Zhao (S35)–(S39) and Zhao–Lyu (S25)–(S28) (unrefereed preprints, not re-derived). The review confirmed the kernel on jets at one point.*

W has five components, the number of physical polarizations in D=5, and is obtained from h by an operator of order two. The current statement (after challenge #6271) asks for variables "comparable in number to the D(D−3)/2 physical polarizations" that "obey a decoupled (or lower-order-coupled) wave-type system whose principal part is the background wave operator up to a nonvanishing factor". W meets the first requirement, and (448) is closed in W (it involves no other metric components). But (448) does **not** meet the second: it has order five, its principal part couples the five components, and it is not hyperbolic. The run worked on the stricter wording proposed in that challenge. What remains open: a wave-type system in D=5 and in every D≥6, and the spins with ab=0 or a²=b².

## Scope

- **Not claimed:** everything in D≥6 (including the all-dimension bound Σe_i ≥ 2N); the constructions of §§77 and 80; the rank-10, 20, 21 and 25 wave systems; the order-ten equation of §109; the "requested rank" no-go theorems aimed at the unadopted strict wording; the time-degree bound of Theorem 102; global uniqueness; existence, stability, decay and mode completeness. See `proof.md` §I.0.
- The analogous injectivity statements are known nonlinearly in five dimensions (Bernardi de Freitas–Godazgar–Reall) and for static backgrounds (Dias–Reall). New here, if correct: the closed label-independent equation of least order five, which turns Zhao–Lyu's fixed-label equations ((S23), (S28), (S29)) into a spacetime equation, and the label-free inverse of order ≤8 (`proof.md` §I.5).

## How to check it

- **The proof.** Read `proof.md`.
  - Part I gives the exact statements with their status, the dependence on Lyu–Zhao (§I.2), the relation to the problem and to #6271 (§I.3), a proof map (§I.4), related work (§I.5), the limits and how this was checked.
  - Part II is the run's write-up, verbatim, restricted to what R1–R5 use (§§102–104 and parts of §§1, 5, 8, 9, 10 and 72). It was built by a script from the run's files; every excerpt is tagged with its source lines.
- **The programs.** Run `bash verify/run.sh`, or `PARALLEL=8 bash verify/run.sh` to run up to eight programs at once. It needs Python 3.12 with `verify/requirements.txt`. It takes about 40 minutes on one core, or about 18 minutes with eight.
  - It runs the 13 programs of the run behind R1–R5, unchanged, from `verify/solution/`, and requires their output to be byte-identical to the run's recorded output.
  - It runs the independent metric-jet checks of a separate review agent from `verify/review/` (17 runs).
  - `verify/check.py` then makes 115 tests on the printed values and exits 1 if any fails. The full output is `check_output.txt`.
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/` holds the redacted Codex event stream of the whole run (every completed item; long outputs cut), in pc-trace/1 format: 13,986 events, gzipped. The stream lacks inputs of the agent that Codex records elsewhere, among them the task prompt, the 8 automated Stop-hook prompts, 1 continuation prompt and 50 context-compaction summaries; `trace/README.md` lists them with counts and points by seq to the key events.

## Sources

- The separation used: J.-K. Zhao, H.-D. Lyu, arXiv:2611.21591 (a progress source of the problem), and H.-D. Lyu, J.-K. Zhao, arXiv:2612.37609 (unrefereed, 22 Dec 2026).
- Related work: Bernardi de Freitas–Godazgar–Reall (arXiv:1501.02837), Dias–Reall (arXiv:1301.7068), Durkee–Reall (arXiv:1009.0015), Santos (arXiv:2612.23119 and arXiv:2610.18956), Zhou (arXiv:2612.20461), Khavkine–Matejov (arXiv:2608.30448), and Physics Commons #6271. See `proof.md` §I.5 and §I.8.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: 2026-12-24T21:26:42Z to 2026-12-25T21:25:38Z (23.98 h wall clock). The D=5 core was produced in the last 3.5 hours (log entries from 18:04Z to 21:25Z on 25 Dec).
- Cost: about $669 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review with independent re-checks;
  - trimming of the write-up into this package;
  - an audit.
