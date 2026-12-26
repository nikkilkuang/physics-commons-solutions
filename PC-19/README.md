# PC-19 · Static vacuum near-horizon geometries with λ > 0: the closed locally conformally flat ones classified in every dimension (computer-assisted), and non-LCF horizons on S^n, RP^n (n ≥ 4) and odd-dimensional lens spaces (argued)

**Claim type: partial result, computer-assisted.** The proofs are AI-generated and have not been refereed. No human has read them.

**This does not answer the registered question.** Nothing is claimed about a non-LCF horizon on S^3, the registered V1 Lean statement, or about a classification of non-LCF horizons.

## Result

Setting: (M^n, g) closed and connected, n ≥ 3, u > 0 and λ > 0 with u(Ric − λg) = 2 Hess u, i.e. the task's equation with m = 2 and X = −2∇log u.

**Theorem A (computer-assisted proof).** Suppose g is locally conformally flat (LCF).
- If n ≥ 8, u is constant and (M, g) is a round spherical space form.
- If 3 ≤ n ≤ 7 and u is nonconstant, then up to scale and isometry M = S^n with one member of a single sequence of rotationally symmetric, reflection-symmetric solutions (one for each half-turn of an explicit shooting phase, with pole ratios tending to e^{−π/σ}, σ = ½√(n(8−n))), or M = RP^n with its antipodal quotient.

The existence of these sequences is due to Böhm (1998). The new part is that the list is complete for 3 ≤ n ≤ 7 and empty for n ≥ 8. The proof reduces the problem to an ODE by He–Petersen–Wylie, Theorem 1.5, and uses analytic small-pole and large-n estimates. **Uniqueness for 3 ≤ n ≤ 7 and nonexistence for n ≥ 8 rest on interval certificates written by the solving agent.** This includes n = 8, which is covered by an interval certificate (831 cells), not only by an estimate. Every n ≥ 26 is covered by one parameter box. *Status: computer-assisted proof (custom binary64 interval arithmetic and Arb), AI-written and unrefereed.*

**Theorem B (argued: an unrefereed analytic matching and degree argument; numerical support).** For every n ≥ 4 there are infinitely many pairwise inequivalent solutions with nonconstant u and non-LCF g on S^n and on RP^n, and for odd n ≥ 5 on every linear lens space. They are the late members (small pole radius) of three-factor cohomogeneity-one sequences, (J1) of `proof.md`; no explicit member is given. For S^5 and S^7 such horizons already follow from Siffert's Einstein metrics (arXiv:2610.00066). *Status: AI-written, unrefereed analytic proof; numerically supported only (floating-point shooting); no certificate.*

**Arithmetic.** The certificates use binary64 intervals in round-to-nearest, with every operation widened outward by 2^-50|x| + 2^-1000. This is not directed rounding and not an external validated library. Pole series and hypergeometric tails use Arb (python-flint 0.9.0). The n ≥ 26 box clears its threshold 1/1024 by only about 1.2% (default mode; about 7.1% in the refined mode). The argument needs only max(z, ω) > 0; 1/1024 is a safety offset.

**Not claimed** (see `proof.md` §I.5): S^3 non-LCF existence; the general non-LCF classification; all three-dimensional obstruction, recognition and observation results; curvature-operator certificates; spectral results; the seven-dimensional space-form corollary; the Einstein metrics on S^n × S² implied by Theorem B; the run's material citing Wikipedia. The run's Lean file is not included; it does not touch the registered statement.

## How to check it

- **The proof.** Read `proof.md`.
  - Part I gives the exact statements with their status, a proof map, the arithmetic and the margins of every certificate, the points for expert checking, related work and how this was checked.
  - Part II is the run's write-up, verbatim, restricted to the critical path (lines 45–241, 1162–1166, 1234–1238, 1789–1796, 5462–5474, 5718–6069 and 8481–8888 of the run's `solution.md`). It was built by a script from the run's file and checked against it line by line; every excerpt is tagged with its source lines.
- **The programs.** Run `bash verify/run.sh > check_output.txt`. It needs Python 3.12 with `verify/requirements.txt` and a C++17 compiler, and takes about 25 minutes with 8 worker processes on x86-64 Linux.
  - It runs the run's certificates, unchanged, from `verify/solution/`, each in its default and its `--refined` mode, and seven smaller checks of the run.
  - It runs the re-checks of a separate review agent from `verify/review/`: the (H14) constants in Arb, and an independent shooting for Theorem B on S^4, S^8 and S^10.
  - `verify/summary.py` then prints the margin of every decisive inequality in both modes and compares the printed values with those stated in `proof.md`. It exits 1 if any comparison fails.
- **The run.** The run's work log is `log.md`, unchanged, with a header note. `trace/` holds the redacted Codex event stream of the whole run (every completed item; long outputs cut; pc-trace/1, 20,551 events, gzipped). It does not contain the agent's reasoning, the task prompt, the 10 automated Stop-hook prompts, the summaries of the session's 59 automatic context compactions, from which the agent continued each time, other inputs that Codex adds by itself, or the code of the agent's tool calls (Codex's code mode). Its README points by seq to the key events.

## Sources

- Problem source: E. Bahuaud, S. Gunasekaran, H. K. Kunduri, E. Woolgar, *Static near horizon geometries and rigidity of quasi-Einstein manifolds*, Theorem 1.2. https://arxiv.org/abs/2208.02962
- The reduction: C. He, P. Petersen, W. Wylie, *On the classification of warped product Einstein metrics*, Theorem 1.5 and Example 4. https://arxiv.org/abs/1010.5488
- The LCF sequences: C. Böhm, *Inhomogeneous Einstein metrics on low-dimensional spheres and other low-dimensional spaces*, Invent. Math. 134 (1998) 145–176. https://doi.org/10.1007/s002220050261
- Non-LCF horizons on S^5 and S^7: A. Siffert, *Detecting Einstein metrics on products of spheres*. https://arxiv.org/abs/2610.00066
- Context: Q. S. Wang, *Doubly warped product Einstein metrics on spheres* (https://arxiv.org/abs/2606.05519); J. Nienhaus, M. Wink, *Einstein metrics on the ten-sphere* (https://arxiv.org/abs/2303.04832); H. Chi (https://arxiv.org/abs/2505.06631); Cochran–Valiyakath–Wylie (https://arxiv.org/abs/2612.41231); Araujo–Valiyakath (https://arxiv.org/abs/2612.35795); Physics Commons #1821, #3829 and #6329. See `proof.md` §I.7.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: 2026-12-24T09:09:49Z to 2026-12-25T09:07:37Z (23.96 h wall clock).
- Cost: about $765 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review;
  - trimming of the write-up into this package;
  - an audit.
