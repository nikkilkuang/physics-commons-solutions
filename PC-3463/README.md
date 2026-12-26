# PC-3463: charged rotating black holes of 5D pure Einstein–Maxwell theory exist, but have no closed form of two precisely defined kinds

Physics Commons problem: [PC-3463 · Exact charged rotating Myers-Perry black hole in five-dimensional pure Einstein-Maxwell theory](https://openrsi.foundation/openrsi-physics/#commons/p/PC-3463). The primary document is [`proof.md`](proof.md). Part I states the claimed results, their status, what they depend on, and what is not claimed. Part II reproduces the proofs of the autonomous run verbatim.

## Result

For 5D Einstein–Maxwell theory (Λ=0, no Chern–Simons term) we give proofs, not yet refereed, with computer-algebra steps and numerical checks, that:
1. asymptotically flat stationary U(1)²-symmetric black holes with regular non-extremal S³ horizon and independent M, Q, J₁, J₂ exist as a real-analytic family on an open connected region containing all non-extremal Reissner–Nordström–Tangherlini and Myers–Perry black holes;
2. a finite formula built from differentially algebraic functions (elementary, hypergeometric, Heun, Painlevé, …) with finitely many adjustable constants gives the metric, in any coordinates, only on a proper analytic subset of this region;
3. the magnetic moments are not algebraic in M, Q, J₁, J₂, so no coordinates and parameters make all Killing-field scalar products and potentials algebraic.

In addition, for `J₁=±J₂≠0` and `Q≠0` the metric functions of an asymptotically flat solution are not all algebraic in any radial coordinate, for all values of `M, Q, J` (Theorem 13).

## Claim type and status

**Negative result.** The family asked for exists, but it is proved that it cannot be written in closed form within the stated classes. No metric is given beyond low orders of perturbation theory.
- Claimed: Theorem 2 (existence, local uniqueness), Theorem 7 (no differentially algebraic formula for `J₁²≠J₂²`), Theorem 13 (equal spins), and Theorem 17(i) with parts (i)–(iii) of its corollary (magnetic moments). Exact statements and status: proof.md, Part I, §2.
- All four are **proved by hand by the agent, not refereed**. Named steps are computer-assisted (exact computer algebra). Numerics serve only as independent checks.
- Quoted, not proved: the Lockhart–McOwen theory of elliptic operators on weighted spaces (cited only through the exposition in arXiv:0807.3346), Kodama's theorem (hep-th/0403239, for Theorem 2(iv)) and textbook results. Experts should check first the existence proof of App. §7.5 and Lemmas G2, G3 of App. §9.13 (proof.md, Part I, §3).
- Theorem 17 and its corollary were written in the last hour of the 24-hour run.
- All checks so far were made by AI models. During the run, 31 automated reviews by subagents of the same model looked at the proofs; they are not independent, and there was no human referee. After the run, a pilot review and an audit, also by AI agents, looked at them. **No human has read the proofs.**
- Not part of this submission: the run's other theorems (1, 3–6, 8–12, 14–16), the slow-rotation formula (7.11) for the gyromagnetic ratio and its comparison with published numerics, and the run's remark that a factor 1/3 is missing in a formula of arXiv:0706.0591 (proof.md, Note E1: no error in that paper is claimed).

## How to check

    bash verify/run.sh          # about 3 min with 4 parallel jobs; output as in check_output.txt

This needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0). The interpreter is `$PYTHON` (default `python3`); an optional argument sets the number of parallel jobs. The script runs 46 invocations of the run's scripts and writes one file per invocation to `verify/results/`. It prints them all, and then runs `verify/code/check_results.py`, which checks each file against the statements of the text (`46 result files, 0 failed`; exit code 0). The scripts import their sibling modules, so do not run them with `python -I` or `-P`.

What is computed (details in proof.md, Part I, §2):
- 01, 08: the reduced field equations against the full 5D equations;
- 02, 03, 04, 07, 09, 10: the slow-rotation solution, exact and against nonlinear shooting;
- 15, 16: Proposition P;
- 17, 18: independent `J₁, J₂`;
- 25: Myers–Perry;
- 20 (`nearmp`): nonlinear black holes near Myers–Perry with two spins;
- 28, 29, 32: the inputs of Theorem 7;
- 33 A: the field equations (9.40);
- 36: Theorem 13;
- 39 A, 40 A–E: Theorem 17 and its corollary.

**Reproduction made for this submission.** `verify/run.sh` was run from an empty copy in the pinned environment (Python 3.12.16) and in a fresh virtual environment made from `verify/requirements.txt`. Both exited 0 after 157 s on 4 cores, with identical result files apart from the run times they print. The output is `check_output.txt`. The scripts are the run's, unchanged, except for one line of `check_results.py`, in which the minimum number of result files is now set by `run.sh`. The pilot review reran the run's complete suite, a superset of `verify/`, under Python 3.10.12, and it also passed.

## Sources

Problem sources:
- H. K. Kunduri, J. Lucietti, Living Rev. Relativity 16 (2013) 8 — https://arxiv.org/abs/1306.2517 (Sec. 6.3.2)
- A. Colling, J. Liu, JHEP 2026 — https://arxiv.org/abs/2606.26263 (Sec. 1)

Used in the claimed proofs (all opened during the run): hep-th/0403239 (Kodama), arXiv:0807.3346 (Karigiannis, exposition of Lockhart–McOwen), arXiv:0712.4124 (Singer, differential Galois theory), hep-th/0506029 (Chong, Cvetič, Lü, Pope), arXiv:1708.04947 (Chruściel, Delay, Klinger, method), gr-qc/0605106 (Hollands, Ishibashi, Wald, motivation only). All works cited are listed, with links, in proof.md, Part I, §9.

## Files

- `proof.md`: the primary document. Part I gives the statements, the status of each, the dependencies, what is not claimed and how it was checked. Part II gives the agent's proofs verbatim, with marked omissions and two correction notes.
- `verify/`: the scripts behind the claimed results, the entry point `run.sh`, and `requirements.txt`.
- `check_output.txt`: the full output of `bash verify/run.sh`, run from an empty copy.
- `log.md`: the agent's raw work log, unchanged, under a header note.
- `trace/`: `session.jsonl`, a window of the redacted session record of the main agent in the pc-trace/1 format (133 events, 2026-12-23 19:03:00Z–19:59:10Z), in which the agent finds the mechanism behind Theorem 7 and first checks its inputs by computer. Long tool outputs and code inputs are cut. It comes with `manifest.json`, `run.json` (run metadata) and a README. The full redacted record is available on request.

## Run details

- Solver: an autonomous run with Claude Code 2.1.357 and Claude Opus 5.6 (effort max), alone.
- UTC start 2026-12-23T09:01:56Z, end 2026-12-24T08:56:24Z; wall clock 23.91 h.
- API cost: 535 USD (Claude Code's own total).
- Afterwards: a pilot review by a separate Claude session, then trimming of the write-up and an audit by further Claude Code agents (Claude Opus 5.5), supervised by the human. No human has read the proofs.
