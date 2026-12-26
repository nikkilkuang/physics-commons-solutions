# PC-7553: a background-free entropy of horizon cuts for every metric Lagrangian, with Wald's value in equilibrium and the Hollands–Wald–Zhang first variation; and a second-order result in Gauss–Bonnet gravity

Physics Commons problem: [PC-7553 · Dynamical black-hole entropy far from equilibrium in higher-curvature gravity](https://openrsi.foundation/openrsi-physics/#commons/p/PC-7553). The primary document is [`proof.md`](proof.md). Part I gives the exact statements, their status, prior work and the checks. Part II gives the proofs, copied verbatim from the agent's write-up.

## Result

For every diffeomorphism-invariant Lagrangian of the metric (other matter enters only as an external source), an entropy $S[g;C]$ of a cut $C$ is built from the metric and the cut alone. The cut flows along its ingoing null cone to a marginal section $T(C)$ ($\theta_k=0$), and the clock on $T(C)$ is the solution $V$ of $L^\dagger V=\theta_\ell$, where $L$ is the stability operator of marginally outer trapped surfaces. Then $S$ is an entropy form integrated over $T(C)$ with that clock (proof.md, Theorem 3):
1. $S$ is covariant and needs no background or Killing field;
2. on every cut of a non-extremal bifurcate Killing horizon with strictly stable cuts it equals the Wald entropy;
3. its first variation there is that of Hollands, Wald and Zhang, for every smooth perturbation, in no particular gauge;
4. $S$ is defined, and smooth along smooth families, on an open set of (metric, cut) pairs that contains a neighbourhood of every such equilibrium cut (where the entropy form is defined);
5. it equals the Wald entropy whenever a neighbourhood of $T(C)$ is isometric to a neighbourhood of such a horizon cut (with $T(C)$ mapped to the cut).

**Second claim: Gauss–Bonnet gravity**, $D\ge5$ (proof.md, Part I §§2.7–2.11). $S_{GB}[C]$ is the Jacobson–Myers entropy of a section $T_{GB}$ of the ingoing cone with $\Theta_{GB}=\Theta_{JM}-\lambda W^{AB}\bar K_{AB}=0$.
- Theorem 9(b): along any smooth family of cuts with a smooth branch $T_{GB}$, $dS_{GB}/ds$ is given exactly, off shell, by the balance law (9.2).
- Theorem 9(d): near a round static Boulware–Deser black hole of horizon radius $\mathsf R$ with $\Lambda=0$ and $1+2y>0$, $y=(D-3)(D-4)\lambda/\mathsf R^2$, for a $C^3$ family of vacuum solutions whose event horizon is $C^3$ in Gaussian null coordinates and whose first-order expansion vanishes at late times, $S_{GB}[C_2]-S_{GB}[C_1]=c\,\varepsilon^2\int v|\sigma|^2+O(\varepsilon^3)$ with $c>0$ for every pair of cuts in $v>0$; the remainder depends on the pair, so this is not a second law on all cuts of one spacetime.
- Proposition 6: in $D=5$ the Jacobson–Myers entropy of entropic marginal surfaces (the entropy of #7770) decreases at order $\varepsilon^2$ between some ordered pair of cuts bent on the Gauss–Bonnet length scale, for the vacuum family of arXiv:2611.03970 (small $\lambda>0$). This is consistent with #7770 and contradicts none of its results.

## Claim type and status

**Partial result.** Items 1–5 are *proved (pencil and paper)*, given an entropy form. The existence of an entropy form for every Lagrangian is *conditional on* HKR's off-shell identity (arXiv:2205.15341, eq. (9)) or on HWZ's form $\mathbf B$ (arXiv:2402.00818). Item 4, and through it item 3, uses a gradient bound for the flow (Lemma 6) that the pilot review did not check. Second claim: Theorem 9(b) and 9(d) are *proved (pencil and paper)* under the hypotheses stated in proof.md; Proposition 6 is *conditional on* the existence of the vacuum family of arXiv:2611.03970.
- **Not claimed:** anything beyond first order for general Lagrangians, uniqueness (different entropy forms give different entropies beyond first order), any second law, the balance law of the run's Theorem 3, item 6, and the run's other results (proof.md, Part I §6).
- **Domain:** $S$ is defined only where the flow reaches a strictly stable marginal section with $V>0$ before caustics. The neighbourhood of equilibrium is not quantified. Extremal horizons, horizons of cosmological type, fermions and Chern–Simons terms are not covered.
- **Earlier submission on this problem:** #7770 (Einstein–Gauss–Bonnet only, Jacobson–Myers entropy on an entropic marginal surface, with a second-order identity in vacuum). The two are complementary; proof.md, Part I §5 compares them, including the second claim.
- No human has read the proofs. All checks were done by AI.

## How to check

    bash verify/run.sh 16       # 46 numerical jobs and one post-processing step, 16 at a time; about 4.5 min on 16 cores; output as in check_output.txt

This needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, sympy 1.14.0, mpmath 1.3.0, jax 0.12.2, jaxlib 0.12.2 and their dependencies ml_dtypes 0.7.0 and opt_einsum 3.4.0; scipy is not needed). The interpreter is `$PYTHON` (default `python3`), the number of checks run at a time is the argument (default 4), and the outputs go to `$OUT` (default `verify/out`). All floating-point computations are in double precision on the CPU; the sympy checks are exact. At the end `verify/check.py` tests every printed number against a stated tolerance, far from the limit of double precision, and the script exits with status 0 only if all 176 tests and job checks pass.

**Reproduction made for this submission.** `bash verify/run.sh 16` was run from an empty copy of `verify/` on 16 cores, once in the pinned Python 3.12.16 environment of the review (with jax 0.12.2 added) and once in a fresh virtual environment made from `verify/requirements.txt`. Both exited 0 after 262 s and 265 s, with identical output apart from time stamps. Every number printed by the run's scripts equals the corresponding number in the run's stored outputs or, for the four runs added for this submission, in the pilot reviewer's outputs. The output is `check_output.txt`.

## Sources

Problem sources:
- arXiv:2410.14414 — https://arxiv.org/abs/2410.14414 (contribution of R. M. Wald)
- arXiv:2312.07659 — https://arxiv.org/abs/2312.07659
- arXiv:2611.03970 — https://arxiv.org/abs/2611.03970
- arXiv:2507.14105 — https://arxiv.org/abs/2507.14105
- arXiv:2607.27732 — https://arxiv.org/abs/2607.27732
- arXiv:2402.00818 (Hollands–Wald–Zhang, the prescription named in the problem) — https://arxiv.org/abs/2402.00818

Used or credited in the proofs: arXiv:2205.15341, gr-qc/9403028, 1504.08040, gr-qc/0111067, 1205.1724, 0704.2889, 2606.05063, gr-qc/0001003, 2103.16402, 2312.15666 (https://arxiv.org/abs/<id>). Compared with: Commons #7770 (https://github.com/OpenRSI-Foundation/physics-commons/issues/7770), arXiv:2403.07140, 2212.09777, 1706.02038, 1806.01281, 2606.16757, 2607.12794, 2612.07079, 2610.22398, 2511.07510, 2204.08447, gr-qc/9810006, 0912.4633, 2602.19721, 2512.11659, 2604.00170, 1802.00177, 1612.04024, 1011.4988. The full list, with titles, is at the end of proof.md.

## Files

- `proof.md`: the primary document. Part I: statements, status of each, structure of the proof, scope, prior and related work, what is not claimed, how it was checked. Part II: the agent's proofs and the tests of the claimed results, verbatim, with marked omissions.
- `verify/`: the scripts behind the numerical tests of the claimed results, including the audit agent's own scripts for the second claim (`indep_gb_balance*.py`, `sym_bending.py`, `sym_7770.py`), the entry point `run.sh`, the test script `check.py` and `requirements.txt`.
- `check_output.txt`: the full output of `bash verify/run.sh 16`, run from an empty copy.
- `log.md`: the agent's raw work log, unchanged, under a header note.
- `trace/`: `session.jsonl`, a window of the redacted session record of the main agent in the pc-trace/1 format (93 events, 2026-12-23 09:17:50Z–09:48:57Z), in which the agent states the construction and first verifies it. Long tool outputs and code inputs are cut. It comes with `manifest.json`, `run.json` (run metadata) and a README. The full redacted record is available on request.

## Run details

- Solver: an autonomous run with Claude Code 2.1.357 and Claude Opus 5.6 (effort max), alone.
- UTC start 2026-12-23T09:06:56Z, end 2026-12-24T09:01:49Z; wall clock 23.91 h.
- API cost: 476 USD (Claude Code's own total).
- Afterwards: a pilot review by a separate Claude session, then trimming of the write-up and audits (one of them a targeted audit of the second claim) by further Claude Code agents (Claude Opus 5.5), supervised by the human. No human has read the proofs.
