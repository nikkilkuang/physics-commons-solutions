# PC-12668 · Static charged AdS₅ throats with two or more rotations are IR-unstable at every charge; when the round throat is unstable, a weak-coupling two-circle throat is selected only if J < 0

**Claim type: partial result.** The proofs are AI-generated and have not been refereed. No human has read them.

**This does not determine the endpoint.** It rules out a class of candidate endpoints (Theorem A) and gives a
sign-conditional selection rule inside the two-circle class (Theorem B). Still open: throats with at most one continuous
rotation, the zero-temperature endpoint of a generic tide, and dynamical stability.

## Result

**Stability, as used here.** A static, linear perturbation at fixed charge, with arbitrary angular dependence, behaves as
ρ^γ toward the horizon ρ → 0, with γ(γ+1) = λ an eigenvalue of the run's static mass pencil (derivations §6 of `proof.md`).
The throat is *IR-unstable* if some λ < 0, i.e. Re γ < 0 for the upper root. This is the sense of Horowitz–Kolanowski–Santos
(HKS). Below λ = −1/4, the Breitenlohner–Freedman (BF) bound of unit AdS₂, the growth oscillates. Nothing is claimed about
dynamical stability.

**Theorem A (symmetry no-go; no sign hypothesis).**
- *Setting.* 5D Einstein–Maxwell–AdS (any Q/L² > 0), or the same with α(F²)², α ≥ 0 and max αf² ≤ 10⁻⁴.
- *Statement.* Take a smooth static near-horizon geometry, AdS₂ warped over a compact S³ section, with nonzero charge. If it
  is invariant under two or more independent rotations, or has a locally conformally flat S³ metric, then it is IR-unstable.
  - Nonround throats with SO(3) orbits have at least five SO(3)-breaking growing modes.
  - Toric throats have a torus-invariant one.
  - The round throat has a growing quadrupole.
- *Consequence.* A static-stable throat keeps at most one continuous rotation.
- *Relation to HKS.* This makes HKS's numerical finding (their SO(3) throat is unstable to SO(3)-breaking perturbations at
  all charges they computed) and their expectation rigorous, for every symmetric throat. It includes toric throats.

**Theorem B (two-circle selection rule; sign-conditional).** Work at leading order in s = r²/L² and the four-derivative
couplings zc_i of Chen–de Rham–Tolley (CdRT), inside the two-circle reflection class near the Kunduri–Lucietti family.
- *Selection.* When the round quadrupole grows (δ = s + 4zc₀ > 0), a finite nonround shape is selected if and only if
  **J = c₀ + 7c₃ − 3c₆ < 0**.
- *The hypothesis.* All coefficients of J are positive, so J < 0 needs a negative c_i. For c₀ ≥ 0 it needs a negative
  Gauss–Bonnet or (F²)²-type coefficient, against the signs expected from positivity bounds (CdRT; Cheung–Remmen).
- *Example.* On the ray α/r₀² = −10ε/171 of the single-(F²)² theory (CdRT's c < 0) the shape is k = 2. As ε → 0 the
  throat tends to an exact Kunduri–Lucietti geometry whose time warp has max/min ratio 16. That limit is IR-unstable:
  - an exact trial gives λ ≤ −1.2195995… < −1/4;
  - rational upper bounds give at least 74 modes below the BF bound (weights m = 2,…,38, two phases each) and at least 76
    growing modes.

## Scope

- **Not claimed:**
  - the run's headline (§244, a secondary thermal distortion) and §§222–246;
  - the existential "either sign" thresholds of §§148, 153–155;
  - the cooling of boundary tides to the limit (§138);
  - the exact counts "exactly 74/76";
  - the explicit negative-coupling cases;
  - the run's other results.

  See `proof.md` §I.0 and §I.5.
- **Corrections.** `proof.md` §I.4 corrects one sentence of the run (der. §28, on the sign of c₀) and qualifies others. The run's
  statements are kept verbatim in Part II.

## How to check it

- **The proof.** Read `proof.md`.
  - Part I gives the statements, the proof map with the status of each step, the sign discussion, related work, how this was
    checked and the list of points for expert checking. The first item on that list is the static mass pencil and its lifts.
  - Part II is the run's write-up, verbatim, restricted to the critical path. It was built by a script from the run's files
    (not included); every excerpt is tagged with its source lines.
- **The programs.** Run `bash verify/run.sh`. It needs Python 3.12 with `verify/requirements.txt` and takes about 2 minutes on one
  core.
  - It runs, unchanged, 24 of the run's programs from `verify/solution/`, together with the 13 modules they import.
  - It runs the three re-checks of a separate review agent from `verify/review/`.
  - It runs one check of Part I's algebra, added during preparation (`verify/prep/`).
  - `verify/check.py` then tests the printed values against the stated numbers and exits 1 if any test fails. The full output is
    `check_output.txt`.
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/` holds the redacted Codex event stream of
  the whole run (every completed item; long outputs cut), in pc-trace/1 format, with 12,077 events, gzipped. It does not contain
  the task prompt, the harness's continuation prompt after an API failure, the 6 automated Stop-hook prompts, the 54 summaries
  that Codex fed back to the agent at context compactions, Codex's 2 environment-context messages, or the other inputs that
  Codex adds by itself (its built-in system instructions, 3 developer messages at the start, 1,649 status notes on background
  command sessions and the notice of the aborted turn). Its README points by seq to the key events.

## Sources

- Posing paper: C. Y.-R. Chen, C. de Rham, A. J. Tolley, *Deformations of Extremal Black Holes and the UV*, Phys. Rev. D 111,
  024056 (2025), arXiv:2408.05549. https://arxiv.org/abs/2408.05549
- Progress source: G. T. Horowitz, M. Kolanowski, J. E. Santos, *A deformed IR*, JHEP 02 (2023) 152. https://arxiv.org/abs/2211.01385
- Used in the proof: Kunduri–Lucietti (arXiv:0907.0410), Gui–Moradifam (arXiv:1605.06481), Tod (arXiv:0704.2508).
- Sign discussion: Cheung–Remmen (arXiv:1608.02942) and Physics Commons #5890. See also #3829. Details in `proof.md` §§I.6, I.9.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no
  human input during the run.
- Time: 2026-12-24T21:20:28Z to 2026-12-25T21:18:07Z (23.96 h wall clock). After an API failure at about 09:11Z on
  2026-12-25, the harness resumed the same session.
- Cost: about $703 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review with independent re-checks;
  - trimming of the write-up into this package;
  - an audit.
