# PC-27 · Lean proof of the registered statement: two nondegenerate horizons cannot be in strut-free balance in the C^∞ Weyl–Papapetrou class (no axis analyticity assumed)

**Claim type: full solution** of the registered V1 Lean statement `no_smooth_balanced_two_charged_rotating_black_holes`. The task's registered checker accepts the proof: valid, milestone L4.

## Result

We give a Lean proof of the registered statement `no_smooth_balanced_two_charged_rotating_black_holes`, and the task's registered checker accepts it. The statement concerns the C^∞ Weyl–Papapetrou / complex-hyperbolic harmonic-map class of PC-27. That class assumes smooth (ρ², z) factorizations at the axes and horizons, but no axis analyticity. In it, two nondegenerate horizon rods cannot be in strut-free equilibrium. The proof uses only the axioms propext, Quot.sound and Classical.choice.

The same file proves more. If all horizons are nondegenerate and both semi-infinite axes are regular, every finite axis rod has defect b < 0 (in the same smooth class, with real pole exponents; `proof.md` Result 2). So the interaction force (e^{−b} − 1)/4 is positive (attractive), for any charges and spins.

The argument follows Han–Khuri–Weinstein–Xiong (arXiv:2609.11140): their interior inequality (1.5), the maximum-principle strategy of their global bound (1.6), and their axis formula (4.3). Their analytic rigidity step (Lemma 4.2) is replaced by a strict comparison function sourced on a horizon. This is the one new ingredient.

## Scope (read with the result)

- **Built-in regularity.** The class assumes C^∞ (ρ², z) factorizations on the axis interiors (including α = ρ²A) and smooth (ρ², z) horizon expansions. It also assumes uniform half-angle profiles of α at the poles and a global Weyl chart. These are the regularity inputs that HKWX Remark 2.3 defers to forthcoming work. The result removes axis *analyticity*, not this regularity input.
- **γ ∈ ℕ.** In the registered Lean file the pole error exponent γ is a positive integer. HKWX and task.md allow any real γ > 0. The more general Lean theorem in the same file allows real γ > 0, and a smooth nondegenerate horizon gives γ = 1 (`proof.md`, Appendix B).
- **Unused hypotheses.** By the review agent's reading of the proof, it does not use Ω_i ≠ 0, κ_i > 0, the charge conditions, the w quadratures, the horizon expansions of u, v, χ, ψ and w, or the fall-off of U, w, the potentials and ∇α. So the theorem holds for any charges and spins, including vacuum, static and uncharged pairs.
- **Nondegenerate horizons only.** Degenerate horizons and the Majumdar–Papapetrou alternative are not covered.
- **Spacetimes.** The step from an asymptotically flat, stationary, axisymmetric electrovacuum spacetime to this class is written, not formalized. It uses Weinstein's Theorem 1 (a simply connected domain of outer communications of an asymptotically flat, globally hyperbolic spacetime) and the run's boundary estimates at a nondegenerate horizon (`proof.md`, Appendix B).
- **Analyticity in the smooth class.** In this class, axis analyticity may follow from standard analytic elliptic regularity. Then HKWX Theorem 1.1 may already imply the registered statement, conditional on their unrefereed proof. The run found this itself (`proof.md`, Appendix C, not checked). The Lean proof uses neither that route nor HKWX's Lemma 4.2. What this submission contributes is an independent, self-contained, machine-checked proof.
- **Prior Commons work.** Physics Commons #1834 (PC-1677, accepted; reviewed in #1840) already claims the strict sign without analyticity, in a different hypothesis class (scalar growth bounds, including punctures and Majumdar–Papapetrou rigidity), without a formal proof. In vacuum, HKWX arXiv:2608.23325 already has the strict sign without analyticity. At the spacetime level, the accepted Commons submissions #6475 and #6478 (D. Lin) claim a classification of smooth stationary Einstein–Maxwell black holes in which more than one horizon component forces Majumdar–Papapetrou; this would also exclude the PC-27 configurations within its hypotheses, but it does not prove the registered Lean statement, and we have not checked it. See `proof.md` §I.5.

## How to check it

- **The Lean proof.** Run `bash verify/run.sh` in the task's Lean environment. That is Lean v4.35.0 with the prebuilt Mathlib and PhysLean under `/opt/lean-env`, pinned by `verify/lean/lakefile.toml` and `verify/lean/lake-manifest.json`. The run takes about 2 minutes on 8 cores, needs no network, and writes the output in `check_output.txt`.
  - It copies the task's unchanged project (`verify/lean/`) and `verify/Solution.lean` to a temporary directory.
  - It runs `lake comparator` with the theorem name and the permitted axioms of task.md (`verify/comparator.json`).
  - It then prints the axioms of the registered theorem and of the two force theorems it is derived from (`verify/ReportAxioms.lean`, the run's file).
- **The registered checker.** With the task package of the physics-commons-tasks dataset, run `python3 -I tests/verifier/check.py /absolute/path/to/verify`. It reads `verify/Solution.lean`.
- **The proof.** Read `proof.md`.
  - Part I gives the exact statements, the formal scope, what is machine-checked and what is not, the proof steps with their credit, prior work and how this was checked.
  - Part II is the run's write-up, verbatim, restricted to the argument formalized in Lean (Appendix A). It adds two written supplements: the boundary estimates for the spacetime reading (Appendix B) and the analyticity route (Appendix C). A script assembled it, and every excerpt is tagged with its source lines.
- **The run.** `log.md` is the run's work log, unchanged, with a header note. `trace/` holds the whole redacted Codex event stream (every item, with long outputs and commands shortened) of the run (pc-trace/1, 19,802 events, gzipped). It contains neither the task prompt nor the 70 automated prompts of the harness's Stop hook (see `trace/README.md`).

## Sources

- Han, Khuri, Weinstein, Xiong, *Electrovacuum black hole uniqueness*, arXiv:2609.11140. https://arxiv.org/abs/2609.11140
- Han, Khuri, Weinstein, Xiong, *Kerr black hole uniqueness*, arXiv:2608.23325. https://arxiv.org/abs/2608.23325
- Weinstein, arXiv:gr-qc/9412036, Theorem 1. https://arxiv.org/abs/gr-qc/9412036
- Hennig, arXiv:1906.04847 and arXiv:2604.12134 (the problem's sources). https://arxiv.org/abs/1906.04847, https://arxiv.org/abs/2604.12134
- Cited in the appendices: Chruściel–Costa, arXiv:0806.0016; Costa, arXiv:0912.0834; Tod, arXiv:0704.2508. https://arxiv.org/abs/0806.0016, https://arxiv.org/abs/0912.0834, https://arxiv.org/abs/0704.2508
- Physics Commons #1834 and #1840, #8051, and #6474, #6475, #6477, #6478. https://github.com/OpenRSI-Foundation/physics-commons/issues/1834, https://github.com/OpenRSI-Foundation/physics-commons/issues/1840, https://github.com/OpenRSI-Foundation/physics-commons/issues/8051, https://github.com/OpenRSI-Foundation/physics-commons/issues/6474, https://github.com/OpenRSI-Foundation/physics-commons/issues/6475, https://github.com/OpenRSI-Foundation/physics-commons/issues/6477, https://github.com/OpenRSI-Foundation/physics-commons/issues/6478

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container, with no human input during the run. Each time the agent tried to stop early, the harness's Stop hook refused and sent an automated prompt asking for an adversarial review and a new approach. This happened 70 times; see `trace/README.md`.
- Time: 2026-12-24T09:10:49Z to 2026-12-25T09:06:53Z (23.93 h wall clock). The registered theorem was first accepted about 16 minutes into the run.
- Cost: about $801 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review with independent re-checks;
  - trimming of the write-up into this package;
  - an audit.
