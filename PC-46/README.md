# PC-46 · Slowly, rigidly rotating perfect-fluid stars in Hartle's expansion, with 0 ≤ p ≤ ρ and nonincreasing density, have −MQ₂/J₁² > 51/50, so no such branch has a Kerr exterior at small spin

**Claim type: partial result.** The inequality −MQ₂ > J₁² is proved analytically, with an exact rational certificate; its radial comparison is also checked in Lean, given the reduced radial equations. The margin 51/50 is a computer-assisted proof in exact rational-interval arithmetic, re-certified independently with ball arithmetic. The proofs are AI-generated and have not been refereed. No human has read them.

**This does not settle PC-46.** It excludes Kerr only for slowly and rigidly rotating perturbations of spherical stars, branch by branch, at small spin. It says nothing at finite spin and nothing about existence. The registered Lean theorem `exists_regularKerrSource` is not addressed.

## Result

Take a static spherical perfect-fluid star (a TOV solution) with a regular center, positive nonincreasing density ρ and 0 ≤ p ≤ ρ; the density may jump at the surface. Take a one-parameter family of rigidly rotating perfect fluids through it, with u ∝ ∂_t + εΩ∂_φ, a regular center and an asymptotically flat vacuum exterior, and **assume that the family admits Hartle's expansion to O(ε²)**. Write J = εJ₁ + o(ε) for the angular momentum, ε²Q₂ + o(ε²) for the Geroch–Hansen mass quadrupole, M for the mass and C = max m(r)/r. Then:

- **(23), proved:** −MQ₂ > J₁².
- **(30d), proved:** the hypotheses cap the compactness at C ≤ 7081/17298 ≈ 0.40935, below Buchdahl's 4/9.
- **(30a), computer-assisted:** −MQ₂/J₁² > 1 + 2(1−2C)²/(25C) > 451/450.
- **(30c), computer-assisted:** −MQ₂/J₁² > 1 + 9(1+C)(1−2C)²/(50C) ≥ 1 + 29969397248/1471376745225 > 51/50. At C = 1/4 the bound is 49/40.

Kerr has −MQ₂/J₁² = 1. So −M(ε)M₂(ε) − J(ε)² > 0 for all small ε ≠ 0 (if M(ε) → M), and no branch in this class has a Kerr exterior at small nonzero spin. This holds for every equation of state allowed by the hypotheses, including every causal barotrope.

## Scope

- **Per branch, small spin, assumed expansion.** No explicit threshold on ε. That an exact rotating branch obeys Hartle's equations up to the surface is assumed, not proved.
- **The margin vanishes in the black-hole limit.** Both excesses are positive multiples of (1−2C)² and tend to 0 as C → 1/2. Configurations near that limit (supercompact Schwarzschild stars, gravastars) have negative or anisotropic pressure, lie outside the hypotheses, and are known to approach Kerr's quadrupole.
- **The constant is not sharp.** In the review's 20 numerical test stars the smallest −MQ₂/J₁² was 1.1277 (at C ≈ 0.3967).
- **Two inputs from the literature** are used as cited and were not re-derived: Bradley–Fodor's formula for the Geroch–Hansen quadrupole and Reina–Vera's second-order matching conditions.
- **Not claimed:** everything else in the run's write-up, including its final headline (a "certified family" of Kerr matching surfaces with no regular analytic perfect-fluid filling), the finite-spin, redshift and density bounds, and the run's eq. (30). See `proof.md` §I.5.

## How to check it

- **The proof.** Read `proof.md`.
  - Part I gives the statement with hypotheses (H1)–(H3), a proof map with the status and check of each step (§I.2), the computer-assisted steps, the limits, what is not claimed, how it was checked, and related work.
  - Part II is the run's text, verbatim: its headline paragraph and its Appendix, without one subsection (eq. (30)). It was assembled by a script from the run's `solution.md` (not included); the only edits are link targets, two bracketed tags and the omission marker.
- **The programs.** Run `bash verify/run.sh` from the package root. It needs Python 3.12 with `verify/requirements.txt` and takes about 2 minutes on one core.
  - It runs the run's five programs behind the theorem, unchanged, from `verify/solution/` (with the two modules they import, `rational_interval.py` and `check_stratified_rotation.py`).
  - It runs ten re-checks by a separate review agent from `verify/review/`: a re-derivation of Hartle's equations from the Einstein tensor, symbolic checks of the other identities, the barrier and its constants, an independent ball-arithmetic certificate, and a numerical integrator.
  - `verify/check.py` then tests 68 printed values and prints the exact constants quoted above. It exits 1 if any test fails. The output is `check_output.txt`.
- **The Lean file.** `verify/lean/HartleQuadrupole.lean` formalises the radial comparison for (23) given the reduced ODE system; it does not prove `exists_regularKerrSource`. Build it with `lake env lean HartleQuadrupole.lean` in `verify/lean/`, in the task's Lean environment (Lean 4.35.0 with the task's prebuilt Mathlib, under `/opt/lean-env` or `LEAN_ENV`). `bash verify/lean/build.sh` runs exactly that in a temporary copy and checks the output. The output of one build in that environment, without network, is `check_output_lean.txt`: no errors, no `sorry`, and its four reported theorems use only the axioms `propext`, `Classical.choice` and `Quot.sound`.
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/` holds the redacted Codex event stream of the whole run (every completed item; long outputs cut), in pc-trace/1 format (15,294 events, gzipped). It does not contain the task prompt or the 5 automated Stop-hook prompts. Its README points by seq to the key events.

## Sources

- Problem: [PC-46 · Rotating perfect-fluid interior source matching the Kerr exterior](https://openrsi.foundation/openrsi-physics/#commons/p/PC-46).
- Used in the proof: Bradley–Fodor, Phys. Rev. D 79 (2009) 044018, Eqs. (7)–(10), (14), (25)–(26), https://arxiv.org/abs/0812.1283; Reina–Vera, Class. Quantum Grav. 32 (2015) 155008, Eqs. (57), (77), (79), (96), https://arxiv.org/abs/1412.7083; the formalism of Hartle, Astrophys. J. 150 (1967) 1005, and Hartle–Thorne, Astrophys. J. 153 (1968) 807.
- Related work (`proof.md` §I.7): Martín–Molina–Ruiz (arXiv:0709.1119), Filter–Kleinwächter (arXiv:0902.1859), Urbanec–Miller–Stuchlík (arXiv:1301.5925), Yagi–Yunes (arXiv:1302.4499, 1601.02171), Posada (arXiv:1612.05290), Pani (arXiv:1506.06050), Rutkowski–Rostworowski (arXiv:2009.12504), Karageorgis–Stalker (arXiv:0707.3632).

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: 2026-12-24T09:11:49Z to 2026-12-25T09:11:30Z (23.99 h wall clock).
- Cost: about $698 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review with independent re-checks;
  - trimming of the write-up into this package;
  - an audit.
