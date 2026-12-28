# PC-8730 · Integration contour and saddle weights for the Hawking-radiation replica path integral, in JT gravity with end-of-the-world branes

**Claim type: partial result** of PC-8730. Everything here is for one solvable model: Jackiw–Teitelboim (JT) gravity with end-of-the-world (EOW) branes as the partners of the Hawking quanta (the PSSY model), with **one** emission at **sharp total energy** whose emission time is **recorded in the radiation**, at **leading order in e^{−S0}**, with the limit T → ∞ taken after k, e^{S0} → ∞. The run's formal extension to Einstein gravity in D = 4 is **not** part of the claim.

## Result

- **The contour** (Definition 1). Every topology enters once, with coefficient +1. The dilaton is integrated first, along the imaginary axis. The metrics, lengths, matter fields and emission times are real. The coefficient +1 is an **input**: Theorem 3 shows that the only other choice of bounded integer coefficients consistent with a density matrix is "no replica wormholes", and a locality assumption selects +1.
- **A finite-dimensional form** (2.5). At fixed emission times each connected component is the limit, as the division of its boundary is refined, of integrals over the real lengths of a triangulated disk. For every division into pieces with all corner terms of positive real part the integral is known exactly: it is (2.1) with e^{−bs²/2} replaced by a product of one Bessel-function factor per piece.
- **Weights at fixed emission times** (Theorem 1, heavy branes μ = M → ∞ with C = Mb fixed). Exactly one critical point has weight 1. The critical points where the branes wind extra times around the horizon, which would dominate, have weight 0.
- **Weights with the emission times integrated** (Theorem 2(c), brane mass μ ≥ 1, long, smoothly switched emission window). In the **reduced integral over the energies and the emission times**, each non-crossing topology contributes through exactly one saddle, with weight +1. The saddle is real for the Hawking and the fully connected topologies; for unequal block sizes the relative emission times are imaginary, (4.2).
- **With all lengths as variables** the weights are proved only under extra conditions: an odd number of boundary pieces of equal modulus, for every sufficiently fine division (Theorem 1(f)); and with the times integrated (Theorem 2(e)), in addition positive boundary lengths at the saddle, and weight 0 only for critical points not lower than the saddle by more than δM.

`proof.md` §I.2 gives each statement with its status (definition; proved; proved given a cited formula; derived at the level of rigour of JT gravity; argued from stated assumptions; numerical evidence).

## Scope and conditions

- The model is a toy model. "Evaporation" here is a single emission; several emissions with energy loss, the Page curve and the D = 4 analogue are in the run's write-up but are not claimed and not included (`proof.md` §I.3).
- The dilaton part of the contour is the standard JT contour of Saad–Shenker–Stanford; the real-time pieces, the emission-time register and the weights are the content here.
- The headline weight +1 (Theorem 2(c)) follows from positivity and log-concavity of a one-dimensional integrand once the time integrals have set all energies equal. The technically new parts are (2.5), Theorem 1(f) and Theorem 2(e), and they hold only under the conditions above.
- In JT gravity the conformal factor is fixed by the dilaton constraint, so it never appears as a wrong-sign Gaussian, by construction. The conformal-factor problem of four-dimensional gravity is not addressed.
- **Only AI agents have checked these proofs; no human has read them.** The checks are the run's own subagents (the same model as the run), a deep review and an audit by Claude Opus 5.5 (`proof.md` §I.5).

## Proof map for a referee

`proof.md` has two parts. Part I (our framing) gives the statements, their status, what is not claimed, related work and how this was checked. Part II copies the run's write-up verbatim on the critical path, with the run's own numbering; omitted ranges are marked, and six references to omitted material are tagged " [not included]". "l." is a line of `proof.md`.

1. **Contour and reduction**: Definition 1 (l. 195), Lemma 1 and (2.1) (l. 209), and (2.5) with its proof ("All lengths as variables", l. 233). (2.5) uses the one-triangle formula of Yang (arXiv:1809.08647) and the brane integral of PSSY (arXiv:1911.11977).
2. **Theorem 1** (l. 269), proof of (a)–(d) from l. 285; (e) and (f) in Appendix C (l. 453): Lemma 6, then C.4 (l. 538) with Lemma 7 (l. 580), Lemma 8 (l. 604) and the flow argument (1)–(4) (l. 619).
3. **Theorem 2** (l. 326): proof of (c) from l. 353, of (e) from l. 361; the order of limits (l. 381).
4. **Theorem 3** (l. 401) and the locality argument (l. 439).

**Where to start.** Theorem 2(c) is short and carries the headline. The places that our deep review could not verify in every estimate, and that an expert should check first, are Lemma 7(i) (the end of the curve at u = iy) and the branch A → ∞ of Lemma 8, both in the proof of Theorem 1(f); then the cycle and the restriction to critical points not lower than the saddle by more than δM in Theorem 2(e).

## How to check it

    bash verify/run.sh

It needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0). It runs the 66 checks of the run behind the claimed results (16 of the run's scripts, in `verify/code/`), 6 at a time, prints every output, and compares each with the run's stored output in `verify/expected/`: the text must be identical and each printed number must agree up to round-off in its last printed digits (`verify/compare.py`). It exits with status 0 only if every check exits with 0 and every output agrees. It took about 5 minutes on 6 cores. We ran it from an empty copy in a pinned Python 3.12.16 environment and in a fresh virtual environment built from `verify/requirements.txt`; both exited with 0, and all 66 outputs agreed with the run's, two of them up to one last printed digit (`check1_surfaces`, `check1f_thimble`). The output of the first run is `check_output.txt`.

| Claim (`proof.md` §I.2) | Checks (names in `verify/jobs.txt`) |
|---|---|
| A2: Lemma 1, (2.1) | `check0` |
| A3: (2.5); B5: Theorem 1(f); C3: Theorem 2(e) | `check1f_*` (11 runs of `check1_all_lengths.py`) |
| B1: Theorem 1(a) | `check1a` |
| B2: Theorem 1(b), (c) | `check1b_n2`, `_n3`, `_n4`, `_n6`, `check1c` |
| B3: Theorem 1(d) | `check1d_0` to `check1d_3` |
| B4: Theorem 1(e), Lemma 6 | `check1e_*` (7 runs of `check1_windings.py`, 15 of `check22_borel.py`) |
| "Only disks have saddles that contribute", Section 2 (in Part II, not claimed) | `check1_surfaces` |
| C1, C2: Theorem 2(a)–(c) | `check2_curve_*`, `check2_imag_*`, `check2_window_*` |
| D1, D2: Theorem 3, Corollary 1 | `check3_part1`, `check3_scan_D1` to `_D4`, `check3_scaling` |
| a quick tour of Theorems 1, 2, 3 | `quick` |

The scripts test the statements, not the proofs. Part 4 of the run's quick tour (`quick_check.py`) tests Proposition 9(c), a D = 4 statement that is not claimed here. The run's other checks (on Sections 6–8), its simulation data and its figures are not included.

## Sources

`proof.md` §I.7 lists the sources, and the reference list in Part II says what the run read of each work cited there (for Ross–Wiseman and the works cited only in §I.4, the run's `log.md` does). All were opened by the run; our deep review checked the titles of all arXiv identifiers that the run cites. The main ones:
- the problem's sources: Almheiri–Hartman–Maldacena–Shaghoulian–Tajdini, arXiv:2006.06872; Ross–Wiseman, arXiv:2611.21717;
- the model and its solution at equal times: Penington–Shenker–Stanford–Yang, arXiv:1911.11977;
- used in the proofs: Saad–Shenker–Stanford, arXiv:1903.11115; Yang, arXiv:1809.08647; Harlow–Jafferis, arXiv:1804.01081;
- closest related work: Blommaert–Kruthoff–Yao, arXiv:2302.01360; Held–Liu–Marolf–Wang, arXiv:2409.17428; Behtash, arXiv:2612.11331.

## Run details

| | |
|---|---|
| Solver | Claude Opus 5.6, effort max, in Claude Code 2.1.358, alone in a container, 24 h budget |
| Run window (UTC) | 2026-12-26T20:54:26Z to 2026-12-27T20:46:14Z (23.9 h) |
| API cost | about USD 574 (Claude Code's own total) |
| Resumes | 0 |
| Subagents | 28, of the same model, with a fresh context, as readers of parts of the text; not independent of the run, and their reports are not included (the run's `log.md` summarizes them) |
| Afterwards | a deep review, the packaging and an audit by Claude Code agents (Claude Opus 5.5), supervised by the human |

## What is in this folder

| Path | Content |
|---|---|
| `README.md` | this file |
| `proof.md` | Part I (our framing) and Part II (verbatim excerpts of the run's write-up on the critical path) |
| `verify/` | `run.sh` (entry point), `run_one.sh`, `jobs.txt`, `compare.py` and `requirements.txt` (ours); `code/` (16 of the run's scripts, unchanged); `expected/` (the run's stored outputs of the 66 checks, unchanged) |
| `check_output.txt` | the output of `bash verify/run.sh`, from an empty copy |
| `log.md` | the run's work log, unchanged, under a short header note |
| `trace/` | the redacted session record of the run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json` and `trace_filter.py` |

Not included: the rest of the run's write-up (Sections 0 and 6–12, Appendices A and B, the figures), its other scripts and data, its README and status file, and the downloaded papers.
