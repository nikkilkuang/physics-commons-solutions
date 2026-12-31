# PC-91517: adaptive joint Gaussian tomography needs n·log log E/12 copies (full solution)

> **Header added for this submission.** This folder holds the output of an autonomous AI run (GPT-6.2 Astra in the
> Codex CLI 0.177.3, 2026-12-31), with the edits listed in `EDITS.md`. The run's own README follows below the line.

**Result.** For every fixed 0 < ε ≤ 1/12, every protocol that applies adaptively chosen joint Gaussian measurements
(general-dyne, homodyne limits included) to fresh batches of adaptively chosen size, with private randomness and any
number of rounds, needs N_ε(n,E) ≥ nB/12 copies, where B = log log E, eventually along every sequence with n → ∞,
B/n² → ∞ and log B = o(n). With the O(n³ + (n + log B)B) upper bound of Bittel, Mele, Eisert and Mele
(arXiv:2508.14979v2, Theorem 3), N_ε = Θ(nB) in this regime. This answers the question of PC-91517, which is the open
question of Chen, Gong, Ye and Zhang (arXiv:2607.12983v1, p. 15), for the problem as posed (possibly mixed inputs).

**Scope.** The hard inputs are mixed (centred Gaussian states with a single squeezed quadrature); whether the factor n is
needed for pure inputs (the setting of Theorem 1.1 of Chen, Gong, Ye and Zhang) is not addressed. The proof needs only
n ≥ 6, ε ≤ 1/12 and one explicit inequality between E, n and the budget (the Scope paragraph of
`solution/solution.md`); the conditions B/n² → ∞ and log B = o(n) serve only to make it hold eventually and to compare
with the upper bound. The constant 1/12 is not optimised, and nothing is claimed about the best constant. Measurements
on transposed copies and non-Gaussian measurements are not covered, as in the problem.

**Claim type:** full solution. The proof (`solution/solution.md`) is self-contained: it does not use the single-mode
theorem of Chen, Gong, Ye and Zhang.

**Idea.** One target mode carries an unknown shear θ and a momentum displacement Xa, where X is a fresh Gaussian row on
each copy, recorded in n − 1 hot spectator modes, and a is an unknown vector shared by all copies. On fewer than
⌊(n−1)/2⌋ recent copies a shift of θ can be absorbed exactly by a change of a, so these copies cannot detect it. A
resolvent bound, (6), limits what an earlier joint Gaussian readout on k copies knows about θ: it is precise only near
k "centres". A translation argument, (12)–(16), then shows that each squaring of the precision costs about n/2 fresh
copies, so nB/12 copies are not enough.

**Where an expert should look first:** §3, (6)–(7) (the resolvent bound for an arbitrary k-copy seed); §5, (12)–(15)
(the likelihood comparison for old data and the translation averaging); §2 (the reduction of every joint Gaussian
measurement, with ancillas and homodyne limits, to experiment (4)).

**How to check.** `./solution/verify.sh`, with Python 3.12 and the pinned packages of `solution/requirements.txt`, runs
the three check scripts in under 15 seconds; its output is `solution/checks.txt`. No step of the proof rests on a
numerical result: the scripts check identities, the convention and the constants, and every inequality on the critical
path is proved in the text.

**How this was checked.**
- The run checked its formulas with the three scripts in `solution/` (exact SymPy algebra, NumPy/SciPy on random
  seeds, a 440-digit mpmath likelihood computation) and wrote two reviews (`reviews/`). Both are self-reviews by the
  authoring model, written within minutes of the proof; they are not independent.
- A deep review by a separate AI agent (Claude Opus 5.5, fresh context) checked by hand every inequality on the
  critical path (§§1–6) and tested the key steps with its own code: an exact symbolic check, on a 3-copy seed built from symplectic generators,
  of the (Z,T) form of the seed and of the pole-trace identity for tr(JᵀD_θ⁻¹J) in §3, random and adversarial tests of (6) (the bound is sharp and was never
  exceeded), a Fisher-matrix test of the §2 reduction on random mixed entangled seeds, tests of (11) and (13), and of
  the constants in (17). It found no error, and it re-ran the three scripts with newer NumPy and SciPy.
- We re-ran `solution/verify.sh` from an empty copy of this folder in a fresh virtual environment built from
  `solution/requirements.txt` (Python 3.12.16): exit code 0, and the output is identical to `solution/checks.txt`.
- A separate audit agent (Claude Opus 5.5, fresh context) checked the package: it re-derived the steps of §§1–6, checked (7) exactly for k ≤ 3 and (6) on random and optimised seeds with its own code, re-ran `solution/verify.sh` from an empty copy in a fresh virtual environment (identical output), rebuilt the trace from its redacted source and compared every edit with the run's text.
- The expository additions to `solution/solution.md` are marked *Added for this submission* and listed in `EDITS.md`.
  They write out definitions, a density, a hybrid bound and a block computation that the run's text states in words;
  they add no step to the proof.

**Sources** (all opened by the run and by the review): Chen, Gong, Ye, Zhang, arXiv:2607.12983v1; Bittel, Mele, Eisert,
Mele, arXiv:2508.14979v2; background: arXiv:2603.18136v2, 2612.18669v1, 2607.11847v2, 2611.07271v2; later papers found
in the run's search, not related to the claim: arXiv:2612.27128v1, 2612.33396v1.

**Run details.** GPT-6.2 Astra, Codex CLI 0.177.3 (`codex exec --json`), reasoning effort max, alone (no subagents), in a container with internet access (scholarly sources and PyPI), 24 h
budget. Start 2026-12-31T02:33:36Z, end 2026-12-31T02:49:41Z (16 min; the run stopped by itself). No resumes. API cost
about 5 USD, estimated from the token counts at list prices (Codex reports no dollar total): 4,590,746 input tokens, of
which 4,445,415 cached, and 59,725 output tokens, of which 29,769 reasoning.

**Contents.**
- `solution/`: `solution.md` (the proof, with the edits of `EDITS.md`), `check_symbolic.py`, `check_numeric.py`,
  `check_likelihood.py`, `verify.sh`, `checks.txt` (the run's output of `verify.sh`), `requirements.txt` (added).
- `reviews/`: the run's two self-reviews, and `solution_reviewed.md`, the run's final `solution/solution.md`
  unchanged (the text whose SHA-256 review 02 records), so `diff reviews/solution_reviewed.md solution/solution.md`
  shows the edits.
- `sources/milestone1.md`: the run's literature note (the downloaded papers and search files are not included).
- `log.md`, `plan.md`, `status.json`: the run's work log, plan and status file, under header notes.
- `trace/`: the complete redacted record of the run in the pc-trace/1 format (`trace/README.md`).

---

# PC-091517. The energy cost of adaptive Gaussian tomography

**Claim field** — full solution.

For every fixed $0<\epsilon\le1/12$, the worst-case copy cost satisfies $N_\epsilon(n,E)\ge nB/12$ eventually when $B=\log\log E$, $n\to\infty$, $B/n^2\to\infty$ and $\log B=o(n)$. This matches the known upper bound in this regime, including for joint Gaussian measurements on adaptively sized fresh batches. The hard input has one sheared target mode and $n-1$ spectator modes recording correlated displacements. A change of the displacement coefficients hides a shear shift in a block of recent copies. A joint-seed precision bound controls the likelihood cost of that shift in earlier data. [Derivation](solution/solution.md)

## Reproduction

Run the following from this folder with Python 3.12 and the pinned versions of NumPy, SciPy, SymPy and mpmath in `solution/requirements.txt`. The scripts operate offline.

```sh
./solution/verify.sh
```

The proof is analytic. The checks compare the formulas to independent algebraic, numerical and high-precision evaluations. The reference output is in [checks.txt](solution/checks.txt). [Key-inequality review](reviews/01-key-inequality.md) · [Final full-proof review](reviews/02-full-proof.md) · [Status](status.json)

## Literature

The prior adaptive energy lower bound and the motivating question appear in Chen, Gong, Ye and Zhang. The adaptive upper bound is due to Bittel, Mele, Eisert and Mele. [Single-mode lower bound and open question](https://arxiv.org/abs/2607.12983v1) · [Adaptive upper bound](https://arxiv.org/abs/2508.14979v2)

The background includes the cubic Gaussian-measurement mode bound, the entangled tomography result, single-copy non-adaptive optimality and few-copy temperature bounds. [arXiv:2603.18136](https://arxiv.org/abs/2603.18136) · [arXiv:2607.11847](https://arxiv.org/abs/2607.11847) · [arXiv:2612.18669](https://arxiv.org/abs/2612.18669) · [arXiv:2611.07271](https://arxiv.org/abs/2611.07271)

The arXiv search after December 11 found later papers on Gaussian boson sampling and bosonic tomography with parity readouts, and no resolution of this adaptive copy bound. The queries, scope and source-proof summary are recorded in the [M1 note](sources/milestone1.md). [GBS learning](https://arxiv.org/abs/2612.27128) · [Parity readouts](https://arxiv.org/abs/2612.33396)

## Scope

The proof uses mixed inputs and the general-dyne measurement model of the problem, including homodyne limits. The hard inputs are mixed (centred Gaussian states with a single squeezed quadrature); whether the factor $n$ is needed for pure inputs is not addressed. The written reviews are by the authoring agent. Human expert review remains pending.
