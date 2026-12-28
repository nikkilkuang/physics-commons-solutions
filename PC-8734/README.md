# PC-8734 · Role of random couplings in replica-wormhole calculations of Hawking entropy

**Claim type: partial result.** For one specified black-hole microstate in a fixed-coupling theory, the actual Rényi entropies of the radiation agree with the replica-wormhole value. The agreement holds at leading order in β/L, in every 2D CFT with a conformal boundary condition, for a hole that drains into an equal-c bath and is opened once, soon after its preparation. It is derived at the level of theoretical physics from standard CFT rules. The proofs were checked only by AI agents, and no human has read them.

## Result

Take any unitary 2D CFT with a conformal boundary condition a. Holographic ones are included, such as the D1–D5 CFT, so the bulk can have three dimensions and propagating matter (for the D1–D5 CFT a suitable condition, with one ground state on the strip, is inferred from supergravity; `proof.md` §2.1). Prepare the one-sided BTZ microstate e^{−βH/4}|a⟩⟩ on a circle of length L. Wait a time t_w, then join the circle transparently, once, to a vacuum bath of the same CFT.

Assume the standard CFT rules (R1)–(R3). No averaging is assumed, and no conformal-block dominance. Then all Rényi entropies S_n(R), n = 1, 2, 3, …, equal the replica-saddle value ½(1+1/n)·min{S_rad, S_BH} before and after the Page time. The error is O(c(1+t_w/β)), plus a known logarithm. This is leading order in β/L, not at fixed L/β as G_N → 0.

Because the result is universal, self-averaging over couplings is automatic. Fine-tuned pure states with the same mean stress tensor, apart from four pulses, depart from this value at leading order.

The exact statement is Theorem 2 in `proof.md` §I.1, with its hypotheses and its error terms. The companions there are Theorem 1, the bound (2.5a), Proposition 1 and Theorem 3.

## Scope and conditions

- **Every 2D CFT.** The derivation holds in every unitary 2D CFT with a conformal boundary condition, free ones included. So agreement with the replica value is a consequence of universal two-dimensional kinematics, not evidence about holographic dynamics.
- **The limit.** At fixed L/β the error is a fixed fraction of S_0 ~ 1/G_N. The only statements at fixed L/β are the one-sided bound (2.5a) and the exact formula of Theorem 3 for a hole that is never isolated.
- **The rules.** (R1)–(R3) are assumptions. The last sentence of (R3) says that replacing one event by a slit changes S_m only by O(c(1+1/m)). It is tested numerically, not proved, and it is used only for n ≥ 2.
- **Uniformity in c.** The O(c) constants are uniform in c only if log g_a = O(c) and the strip has few light states. The run shows this for special boundary conditions of symmetric orbifolds, not at classical-gravity points.
- **The setting.** The hole is one specified state. It is opened once and soon (t_w ≪ L), and it drains at the speed of light into a bath with the same central charge. Old holes, collapse states, many openings and slow evaporation are not covered.
- **n ≥ 2.** For n ≥ 2 the comparison value is that of the mixed hole (§5.3 of Part II). The bulk saddles for the pure state are not constructed.
- **Prior work.** The pre-Page-time content is the Calabrese–Cardy quench growth (cond-mat/0503393), and the set-up "boundary-state microstate draining into a bath" is proposed in arXiv:1910.12836. QNEC bounds on entanglement after quenches are known (arXiv:1909.00919, 2109.09914). The new part is the error-controlled derivation: Lemma 1, the two-sided bound for all moments, Theorem 1 with (2.5a), and the departing states of Proposition 1 (`proof.md` §I.5).

## Proof map for a human referee

`proof.md` has two parts.
- Part I is our framing: the statements with status labels, the proof map, what is not claimed, related work, the numerical tests and how it was checked.
- Part II consists of verbatim excerpts of the run's write-up, with the run's numbering and one listed editorial edit.

Numbers below are those of Part II; "l." is a line of `proof.md`.

1. **Rules** (R1)–(R3), §2.1 (l. 244).
2. **Theorem 1** (l. 282): (a) via the quantum energy inequality; (c) the map (2.7) that removes the bath, and Appendix D.5 (l. 616) for n = 1.
3. **Lemma 1** (cut and fold, l. 367) and its proof (l. 375): reflection positivity of the strip, ρ_I ≤ C·π.
4. **Proof of Theorem 2** (l. 380): Steps 1–6, with Step 1 at l. 381 (causality), Step 2 at l. 393 (entropies on a disc), Step 4 at l. 415 (n = 1, monotonicity of relative entropy) and Steps 5 and 6 at l. 418 and l. 429 (n ≥ 2).
5. **Uniformity in c**: Remark (vi), l. 471.

**Where to start.** Lemma 1 and Step 6 carry the n ≥ 2 statement, and Step 1 is where the run's first version had an error (all fields were treated as moving on light rays; repaired). Our deep review re-derived all steps and found no error. For n = 1 the argument needs only Lemma 1, Steps 1, 2 and 4, the case n = 1 of Step 5 (which is Theorem 1(a)), and Theorem 1(c) with Appendix D.5.

## How to check it

    bash verify/run.sh

It needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0). With `JOBS=6` it took under 2 minutes, and its output is `check_output.txt`.
- It runs the run's programs behind the claimed results: free-fermion lattices, exact evolution of interacting XXZ and Potts rings, conformal maps with 40–60 digits, and a 700-digit check of Lemma 1.
- Then `verify/compare.py` compares every number they write with the run's stored results in `verify/expected/`. The tolerance is 1e-6 relative. It is 1e-3 for two sets of numbers: differences of nearly equal entropies, and a variant of a bound that the program computes in a deliberately ill-conditioned way.
- It exits with status 0 only if every program succeeds and every number agrees.

`bash verify/run.sh full` adds the largest rings and the 72-site Potts test of rule (R3), about 50 more minutes with `JOBS=6`.

The programs are the run's, unchanged apart from spaces put around the matrix-product operator `@` on 18 lines of 9 programs (an automatic e-mail filter flags such products; the Python syntax trees are unchanged). `proof.md` §I.6 says what each test shows. None of them is a step of a proof.

## Sources

`proof.md` §I.5 and §I.9 list every source with what was read. The main ones:
- the problem's sources: arXiv:2006.06872, 2111.07863, 2201.03096;
- Calabrese–Cardy, arXiv:cond-mat/0503393, and Cardy–Tonni, arXiv:1608.01283 (the quench and the state);
- Cooper et al., arXiv:1810.10601, and Rozali et al., arXiv:1910.12836 (the BTZ microstate with a brane, and BCFT black holes coupled to baths);
- Saad–Shenker–Stanford–Yao, arXiv:2103.16754 (wormholes without averaging);
- Hartman–Maldacena, arXiv:1303.1080; Fewster–Hollands, arXiv:math-ph/0412028; arXiv:1306.3142 (inputs of the proof).

There is no earlier Physics Commons submission on PC-8734.

## Run details

| | |
|---|---|
| Solver | Claude Opus 5.6 in Claude Code 2.1.358, effort max, alone in a container, 24 h budget |
| UTC window | 2026-12-26T20:54:06Z to 2026-12-27T20:49:25Z (23.9 h) |
| API cost | about USD 458 (Claude Code's own total) |
| Resumes | 1: the session was resumed at 05:59:55Z, after an API call failed at 05:48:52Z (an infrastructure error) |
| Subagents | 22 fresh-context subagents of the same model, used as reviewers; the run calls some of them "independent audits", but they were briefed by the run and are not independent of it |

- **Our deep review.** A separate review by Claude Opus 5.5 in Claude Code re-derived the critical path and reran all of the run's programs. It found no error on the critical path, and it asked for the framing and citation fixes made here (`proof.md` §I.7).
- **This package.** Claude Code agents (Claude Opus 5.5), supervised by the human, prepared it. A separate agent (Claude Opus 5.5, fresh context) audited it: it re-derived the critical path, reran `verify/run.sh full` (41 of 41 files agree) and rebuilt `trace/` byte for byte; its corrections are in this version.
- **Checking.** The proofs were checked only by AI agents: the run's own subagents, the deep review and the audit. No human has read them.

## What is in this folder

| Path | Content |
|---|---|
| `proof.md` | Part I (our framing) and Part II (verbatim excerpts of the run's write-up on the critical path, with one listed editorial edit) |
| `figures/` | the two figures that Part II shows, byte-identical to the run's |
| `verify/` | `run.sh`, `compare.py`, `requirements.txt`; `code/`, the run's programs behind the claimed results; `expected/`, the run's stored results that they are compared with |
| `check_output.txt` | the output of `bash verify/run.sh`, run from an empty copy |
| `log.md` | the run's work log, unchanged, under a short header note |
| `trace/` | the redacted session record of the run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json` and `trace_filter.py` |

Not included:
- the rest of the run's write-up, whose results are not claimed (`proof.md` §I.4);
- the run's part files (Part II excerpts their assembly);
- its other programs and data;
- `README.md`, `status.json`, `sources/` and the scratch folders.
