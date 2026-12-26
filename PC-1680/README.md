# PC-1680 · Reall's conjecture with a single axial symmetry: an exact zero-energy null orbit on Pomeransky–Sen'kov rings with Ω_polar/Ω_ring = 2, and computer-assisted, conditional stationary linear zero modes that break the biaxial symmetry, for every N ≥ 4096

**Claim type: partial result.** Result A is proved by exact algebra and one short analytic identity (A6). Result B is a computer-assisted proof, conditional on an analytic framework that is argued in condensed form. The proofs are AI-generated and have not been refereed. No human has read them.

**This does not answer Reall's question.** Nothing is claimed about the existence of black holes whose isometry group is exactly ℝ×U(1). The run argues that the zero modes below continue to such black holes. That step is not part of this submission and needs expert review.

## Result

The setting is the balanced Pomeransky–Sen'kov black rings with λ = u(1+t), ν = u²t. Restrict to the curve on which the horizon angular velocities satisfy Ω_polar/Ω_ring = 2. Put k = 2dφ − dψ, P = g⁻¹(k,k) and Z = ∂_φ + 2∂_ψ.

**A (proved: exact algebra and one short analytic identity (A6)).**
- There is a shape t_* with 0.94585054079704846320 < t_* < 0.94585054079704846321 (60 digits in `proof.md`). For t < t_*, P > 0 on the whole free exterior; for t_* < t < 1, P < 0 somewhere.
- At t_*, P has exactly one zero, and it is nondegenerate: a stationary zero-energy null orbit. The number t_* is algebraic of degree 84.
- There the vacuum identity ω₁² + ω₂² = 2a² holds, so γ_* = 4a − (ω₁+ω₂) > 0. The scaled offset σ_* = γ_*/b satisfies 0.552766742686 < σ_* < 0.552766742688.

**B (computer-assisted; conditional on the analytic framework).** For every integer N ≥ 4096, some ring on this curve with 0.54 < N(t_* − t) < 0.57 carries a nonzero solution of the stationary linearized vacuum equations in de Donder gauge. The solution is in the character e^{iN(2φ−ψ)}. It is smooth at the bifurcate horizon and the axes, decays at the flat end, is transverse-traceless and is not pure gauge. It is invariant under T and Z only. At N = 4096 one such ring has 0.94571138 < t < 0.94571871.

The conditions of B:
- *Computer assistance.* The interior, exterior and residual enclosures use the solving agent's own long-double and outward-rounded binary64 interval code, not a verified library.
- *Analytic framework.* The Fredholm realization of the operator on the Wick-filled exterior and the Lorentzian form identity (A1) are argued in condensed form.

Without the solver's custom long-double/binary64 certificates, the run's arguments give only "every sufficiently large N", or N ≥ D¹⁰⁰⁰ with D = 2^(2^(10³⁰)) (that route uses mpmath.iv certificates of its own and was not reviewed).

## Scope

- **Not claimed.** The following are not claimed:
  - the nonlinear continuation and the j = 0 (biaxial) inverse;
  - the gauge removal, the isometry count and the event horizon;
  - all coprime weights (p,q);
  - the 20-digit crossing at N = 32768;
  - the least harmonic, amplitudes and stability;
  - the run's side results.

  See `proof.md` §I.4.
- Results A and B concern exact PS rings and their linear perturbations only.

## How to check it

- **The proof.** Read `proof.md`, starting with its proof map (§I.0).
  - Part I gives the statements, the status of each step, the arithmetic of each certificate, the limits, related work (including Physics Commons #6244) and how this was checked.
  - Part II is the run's write-up, verbatim, restricted to the critical path. It was rebuilt by a script from the run's files (not included); every excerpt is tagged with its source lines.
- **The programs.** Run `bash verify/run.sh`. It needs Python 3.12 with `verify/requirements.txt`, on x86-64, because the interval code asserts a 64-bit long-double significand. It takes about 2.5 minutes on one core.
  - It runs the run's programs behind A and B, unchanged, from `verify/solution/`.
  - It runs the re-checks of a separate review agent from `verify/review/`. These include a recomputation of the key numbers from the raw metric, an mpmath.iv upper bound on t_*, and an exact re-check of the joining inequalities.
  - `verify/check.py` then tests 77 printed values. It exits 1 if any test fails. Its output is `check_output.txt`.
- **One data file was reduced.** `verify/solution/ring_trial_32768.npz` keeps only the two arrays that the included programs read: `frame` (5×5) and `center`. They are bit-identical to the run's. The run's 572 KB file also holds a coefficient array `coef`. Only the class `enclose_ring_trial.Trial` reads it, and no included program creates that class.
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/` holds the complete redacted Codex event stream of the run (pc-trace/1, 21,698 events, gzipped). It does not contain the task prompt or the 29 automated Stop-hook prompts. Its README points by seq to the key events.

## Sources

- Posing paper: H. S. Reall, Phys. Rev. D 68 (2003) 024024, §2.1. https://arxiv.org/abs/hep-th/0211290
- Progress sources of the problem:
  - Katona–Lucietti. https://arxiv.org/abs/2206.11782
  - Emparan–Harmark–Niarchos–Obers, *New Horizons for Black Holes and Branes*, §3.3. https://arxiv.org/abs/0912.2352
- The black ring: Pomeransky–Sen'kov, Eqs. (1)–(7). https://arxiv.org/abs/hep-th/0612005
- Related work: Dias–Horowitz–Santos (arXiv:1105.4167), Dias–Santos–Way (arXiv:1505.04793), Durkee (arXiv:0812.0235), Hollands–Yazadjiev (arXiv:0707.2775), and Physics Commons #6244, #2502, #6329 and #3829. See `proof.md` §I.7.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: 2026-12-24T09:01:32Z to 2026-12-25T08:59:16Z (23.96 h wall clock).
- Cost: about $857 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review;
  - trimming of the write-up into this package;
  - an audit.
