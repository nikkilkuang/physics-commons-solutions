# PC-4671 · No supersymmetric AdS₅ black lens with the three-rod L(q,1) rod structure of Lucietti–Ntokos–Ovchinnikov, for every q ≥ 2 and every rod length, without assuming a separable base

**Claim type: partial result.** The task asks whether any admissible rod configuration admits a lens or multi-horizon exterior. This submission settles one of its two named examples, negatively. The proofs are AI-generated and have not been refereed. No human has read them.

## Result

The setting is 5D minimal gauged supergravity. Take Lucietti–Ntokos–Ovchinnikov's three-rod toric diagram x₁, x₂ ≥ 0, x₁ + q x₂ ≥ a (arXiv:2208.00896, Eq. (80)). It has an L(q,1) horizon at (0, a/q), a regular nut at (a, 0) and a round, source-free global AdS₅ end.

**Theorem.** For no q ≥ 2 and a > 0 does this diagram admit a regular, causal, supersymmetric exterior with V timelike. Separability of the base is not assumed. The hypotheses are listed in `proof.md` §I.1, (H1)–(H6). In the main version, the remainder of the symplectic potential is real-analytic at the horizon corner.

*Status:* a computer-assisted proof whose computer steps are all exact. The global steps are the run's own analytic arguments, written out in full.

**Extension (argued, not independently verified).** The same holds for a C^∞ remainder, which is LNO's and the task's hypothesis. This version uses, in addition, a new corner unique-continuation argument ((23)–(29) of `proof.md`).

**How the proof goes.**
1. The corner expansion of the eighth-order PDE forces equal near-horizon parameters k ≥ k_o, where 0.287854226376 < k_o < 0.287854226377. Hence b = 1/k − 1 < 5/2.
2. Stokes identities on the horizon and the finite rod fix the charges.
3. The energy inequality ℓE ≥ |J_i| then requires b(b+6) ≥ 8q²/3. Since b(b+6) < 85/4 < 24, this excludes q ≥ 3.
4. For q = 2, a new scaled Witten-spinor inequality, (91) of `proof.md`, requires (b − 4)(4b² + 25b + 46) ≥ 0. This also contradicts b < 5/2.

Both energy inequalities are the run's own arguments (boundary causality or Witten spinors for ℓE ≥ |J_i|, scaled Witten spinors for (91)); the spinor arguments use a slice with a cylindrical degenerate-horizon end. Published theorems (Chruściel–Maerten–Tod, Rallabhandi) do not apply to this slice as stated (`proof.md` §I.2).

## Scope

- **Not claimed:**
  - the two-sphere diagram x₁ + x₂ ≥ a, which remains open, including the run's bounds for it;
  - all other rod diagrams;
  - the run's side results (Hawking-mass drop, Dirac index, IIB-uplift Chern number and others);
  - the run's floating-point stress tests, which are numerical evidence only.

  See `proof.md` §I.5.
- **Overlap.** The generic-parameter part of the corner analysis is contained in the accepted Physics Commons submissions #6431 and #7104. New here are:
  - the closure of the remaining resonant set for this diagram;
  - the lens charge identities;
  - the scaled spinor inequality (91).

  See `proof.md` §I.8.

## How to check it

- **The proof.** Read `proof.md`.
  - Part I gives the theorem with its hypotheses, a table with the status of each step, the energy inputs used for each q, limits, related work, and how this was checked. Its §I.0 names the points for expert checking.
  - Part II is the run's write-up, verbatim, restricted to the critical path. It was rebuilt by a script from the run's files, and every excerpt is tagged with its source lines.
- **The programs.** Run `bash verify/run.sh`. It needs Python 3.12 with `verify/requirements.txt` and takes about 2 minutes on one core.
  - It runs the run's programs behind the theorem from `verify/solution/`, unchanged, and two thin wrappers that call only the needed functions of two of them.
  - It runs the independent re-checks of a separate review agent from `verify/review/`.
  - `verify/check.py` then makes 122 tests on the printed outputs and exits 1 if any fails. Its output is `check_output.txt`.
- **The run.** `log.md` is the run's work log, unchanged, with a header note. `trace/` holds the redacted Codex event stream of the whole run (every completed item; long outputs cut), in pc-trace/1 (16,362 events, gzipped). It does not contain the task prompt, the 22 automated Stop-hook prompts, the 65 context-compaction summaries, the 2 environment-context messages or the other inputs that Codex adds by itself (system instructions, 3 developer messages at the start, 1,754 command-session status notes). Its README points by seq to the key events.

## Sources

- Problem source: J. Lucietti, P. Ntokos, S. G. Ovchinnikov, *On the uniqueness of supersymmetric AdS5 black holes with toric symmetry*, Sec. 2.5.2, Eqs. (79)–(81). https://arxiv.org/abs/2208.00896
- Separable classification: Lucietti–Ntokos–Ovchinnikov. https://arxiv.org/abs/2311.06124
- Energy inequalities, ingredients and comparison:
  - Rallabhandi. https://arxiv.org/abs/2508.19108
  - Chruściel–Maerten–Tod. https://arxiv.org/abs/gr-qc/0606064
  - Page–Surya–Woolgar. https://arxiv.org/abs/hep-th/0204198
  - Gao–Wald. https://arxiv.org/abs/gr-qc/0007021
- Related work:
  - Ovchinnikov (arXiv:2612.21238);
  - Cassani–Turetta, *The black hole at the end of the cone: localizing the anomaly polynomial on toric geometries* (arXiv:2606.16986);
  - Armas (arXiv:2612.22142);
  - Physics Commons #6431, #7104 and #7092.

  See `proof.md` §I.8.

## Run details

- Solver: GPT-6.2 Astra, reasoning effort max, in Codex CLI 0.177.3 (`codex exec --json`), alone in a container. There was no human input during the run.
- Time: 2026-12-24T09:06:03Z to 2026-12-25T09:05:12Z (23.99 h wall clock).
- Cost: about $805 of API usage. This is estimated from the run's token counts at list prices; Codex reports no dollar total.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review with independent re-checks;
  - trimming of the write-up into this package;
  - an audit.
