# PC-3935: Schwarzschild–de Sitter uniqueness with Λ > 0 in three special cases

Physics Commons problem: [PC-3935 · Unconditional Israel-type static black hole uniqueness theorem with positive cosmological constant](https://openrsi.foundation/openrsi-physics/#commons/p/PC-3935). The primary document is [`proof.md`](proof.md). Part I gives the exact statements, their status, prior work and the checks. Part II gives the proofs, copied verbatim from the agent's write-up.

## Result

Let (M,g,u) be a static triple as in PC-3935: Λ > 0, exactly two horizons, both 2-spheres, with surface gravities κ_b > √Λ·max u > κ_c > 0. Then it is a subextremal Schwarzschild–de Sitter triple in each of three cases:
1. **The isometry group of (M,g) is infinite** (Theorem 9). Equivalently, g has a Killing or conformal Killing field ≢ 0 on some non-empty open set, or an open piece of one horizon is a surface of revolution (Proposition 14.2, Corollary 9.1). For M ≅ S²×[0,1] with the standard rotation this is **Tian's theorem** (arXiv:2612.29932). New is that M may have any topology: if such a triple has π₁(M) ≠ 1, every horizon has κ_i > √Λ max u, so it does not occur in PC-3935.
2. **MAX(u) contains a 2-sphere** (Theorem 3 (b)). Nothing is assumed about virtual masses. This is a short consequence of the gradient estimate and mean-curvature bounds of Borghini–Mazzieri and Borghini–Chruściel–Mazzieri, plus Gauss–Bonnet on the interface.
3. **In one component of M∖MAX(u), ∇²u has at least two negative eigenvalues at every critical point of u** (Theorem 3 (a), an Israel-type condition), for example if u has no saddle point there.

The general case stays open.

## Claim type and status

**Partial result.** Pencil-and-paper proofs written by an AI system (Claude Opus 5.6) and **checked only by AI**: the agent itself, same-model reviews, a pilot review and the preparation of this package. No human has read the proofs. The computer checks in `verify/` test formulas, identities and inequalities used in the proofs; they are not parts of the proofs. The run's other results (Theorems 1, 4–8, 10–15 and more) are not part of this submission (proof.md, I.6).

## How to check

    bash verify/run.sh          # about 1 minute; output as in check_output.txt

This needs Python 3 with the packages of `verify/requirements.txt` (reference: Python 3.12.16 with numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0; also tested with Python 3.10.12 and 3.11.15). The interpreter is `$PYTHON` (default `python3`). The scripts import their sibling modules, so do not run them with `python -I` or `-P`. It runs `check_kasner.py`, `check_identities.py 9`, `check_regions.py` and parts A, B, C, D, H of `check_axisymmetric.py` (proof.md, I.7), and ends with `ALL CHECKS PASS` and exit code 0.

**Reproduction made for this submission.** `bash verify/run.sh` was run from an empty copy of `verify/` in the pinned environment (exit 0, 60 s), in fresh virtual environments made from `verify/requirements.txt` with Python 3.12.16 and with Python 3.10.12 (exit 0, about 1 minute each), and with Python 3.11.15, numpy 2.4.6 and scipy 1.17.1 (exit 0). The outputs are identical apart from the start time, the version line and the timings. The output of the first run is `check_output.txt`.

## Sources

Problem sources:
- arXiv:1909.05941 (Borghini, Chruściel, Mazzieri) — https://arxiv.org/abs/1909.05941
- arXiv:2509.05789 (Fang) — https://arxiv.org/abs/2509.05789
- arXiv:2309.04238 (Katona, Lucietti) — https://arxiv.org/abs/2309.04238

Used in the proofs or compared with the results (all opened by the agent; proof.md, I.5 and References):
- arXiv:2612.29932 (Tian) — https://arxiv.org/abs/2612.29932
- arXiv:1710.10990, 1711.07024 (Borghini, Mazzieri) — https://arxiv.org/abs/1710.10990, https://arxiv.org/abs/1711.07024
- arXiv:2610.10425 (Li, Sun) — https://arxiv.org/abs/2610.10425 · arXiv:2610.18219 (Broder, Lafuente) — https://arxiv.org/abs/2610.18219 · arXiv:2610.08052 (Ozuch) — https://arxiv.org/abs/2610.08052
- arXiv:2607.21538 (Catino, Dameno) — https://arxiv.org/abs/2607.21538 · arXiv:1908.01881 (LeBrun) — https://arxiv.org/abs/1908.01881 · arXiv:1903.11818 (Wu) — https://arxiv.org/abs/1903.11818
- arXiv:1503.03803 (Ambrozio) — https://arxiv.org/abs/1503.03803 · arXiv:2612.29207 (Freitas, Rodrigues) — https://arxiv.org/abs/2612.29207
- arXiv:1009.0936 (LeFloch, Rozoy 2010) — https://arxiv.org/abs/1009.0936 · arXiv:2610.34555 (LeFloch, Rozoy) — https://arxiv.org/abs/2610.34555
- gr-qc/0701104, arXiv:1307.1683 (Rácz) — https://arxiv.org/abs/gr-qc/0701104, https://arxiv.org/abs/1307.1683
- arXiv:2612.13691 (McCormick) — https://arxiv.org/abs/2612.13691 · arXiv:2303.07361 (Dias, Gibbons, Santos, Way) — https://arxiv.org/abs/2303.07361
- gr-qc/9712029 (Maeda, Koike, Narita, Ishibashi) — https://arxiv.org/abs/gr-qc/9712029 (no overlap with the claimed results; proof.md, I.5)
- arXiv:2112.11220 (Freitas, Evangelista, Viana) — https://arxiv.org/abs/2112.11220 (introduction)

Opened during the preparation of this submission: A. Derdziński, *Self-dual Kähler manifolds and Einstein manifolds of dimension four*, Compositio Math. 49 (1983) 405–433 — https://www.numdam.org/item/CM_1983__49_3_405_0/ (formulas (34), (35) on p. 414 and Proposition 5 on p. 420, used in 7.2 and 7.3; the run quoted them through Catino–Dameno and LeBrun; proof.md, I.4). D. DeTurck, J. L. Kazdan, *Some regularity theorems in Riemannian geometry*, Ann. Sci. École Norm. Sup. (4) 14 (1981) 249–260 — https://www.numdam.org/item/ASENS_1981_4_14_3_249_0/ (Theorem 5.2 on p. 258, real-analyticity of Einstein metrics in harmonic coordinates, used in 1.1; the run named it in its list of standard facts; proof.md, I.4).

## Files

- `proof.md`: the primary document. Part I: setting, exact statements with status and proof pointers, what remains open, inputs, prior and related work with an overlap table, what is not claimed, how it was checked. Part II: the sections of the run's write-up that the claimed results depend on, verbatim, with marked omissions.
- `verify/`: the run's scripts behind the claimed results (unchanged, apart from spaces around `@` in one line of `check_axisymmetric.py`; same syntax tree), the entry point `run.sh`, and `requirements.txt`. `lens_data.json` holds the run's 15 numerical lens-space solutions, used as test cases.
- `check_output.txt`: the full output of `bash verify/run.sh`, run from an empty copy.
- `log.md`: the agent's raw work log, unchanged, under a header note. It also records results that are not part of this submission.
- `trace/`: `session.jsonl`, a window of the redacted session record of the main agent in the pc-trace/1 format (75 events, 2026-12-23 19:10:53Z–19:50:13Z), in which the agent obtains the non-simply-connected case of Theorem 9 and first checks it (exact identities, and a numerical test on 15 lens-space solutions). Long tool outputs and code inputs are cut. It comes with `manifest.json`, `run.json` (run metadata) and a README. The full redacted record is available on request.

## Run details

- Solver: an autonomous run with Claude Code 2.1.357 and Claude Opus 5.6 (effort max), alone.
- UTC start 2026-12-23T09:02:56Z, end 2026-12-24T08:55:18Z; wall clock 23.87 h.
- API cost: 516 USD (Claude Code's own total).
- Afterwards: a pilot review by a separate Claude session, then trimming of the write-up and an audit by further Claude Code agents (Claude Opus 5.5), supervised by the human. No human has read the proofs.
