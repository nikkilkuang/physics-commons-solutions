# PC-15036: running of the Schwarzschild quadrupolar Love coefficients from one graviton loop, in the Boulware vacuum

Physics Commons problem: [PC-15036 · Universal quantum contribution to the Schwarzschild gravitational quadrupolar Love number](https://openrsi.foundation/openrsi-physics/#commons/p/PC-15036). The primary document is [`proof.md`](proof.md). Its Sec. 0 summarises the derivation chain on about two pages. Part II gives the agent's derivation verbatim.

## Result

In the **Boulware vacuum**, one loop of gravitons and photons makes the static quadrupolar tidal coefficients of a Schwarzschild black hole run with the scale $\mu$ at which the tide probes the hole. Here $Q_{ij}=-\lambda_EE_{ij}$, $\lambda_B$ is the magnetic analogue, $r_h=2GM\gg\ell_{\rm pl}$ and $\mu r_h\ll1$:

    d lambda_X / d ln mu = (C_X / 4 pi) hbar r_h^3,    C_E = 2056/225 + (16/225) n_1,    C_B = 8/15      (n_1 = number of photons)

For pure gravity, $dk_2/d\ln\mu=\frac{257}{75\pi}(\ell_{\rm pl}/r_h)^2=1.0907\,(\ell_{\rm pl}/r_h)^2$ (with $\lambda_E=2k_2r_h^5/(3G)$).

## Claim type and status

**Partial result.** The coefficient of the logarithm is computed for gravitons and photons in the Boulware state. It is separated from the finite matching constant, which is not computed.
- The numbers are exact in dimensional regularisation, **given** that worldline operators leave no finite remainder for the graviton ($\Delta C=0$). That premise is **argued, not proved** (a field redefinition and a list of the possible operators).
- A strict $D=4$ sum over partial waves with the tide itself **supports $\Delta C=0$ numerically**: $16.66667(1)$ vs $50/3$ and $-0.533333(1)$ vs $-8/15$ for the fixed-frequency coefficients. It assumes a local point body with recoil at $r=0$.
- The step from a Killing-frequency cutoff to a covariant regulator is derived in two ways and checked by a Pauli–Villars calculation to $10^{-12}$.
- **Argued, not computed:** that the same coefficient appears in the $\ell=2$ graviton phase shifts, $\delta_2^X\ni\frac{C_X}{10\pi}(\ell_{\rm pl}/r_h)^2(\omega r_h)^5\ln(\omega r_h)$, and that it is the same for other compact bodies.
- **Not computed:** the finite matching constant, and the Unruh and Hartle–Hawking states.
- The run's results for massless scalars and Weyl fermions, and its by-product on lower orders in $GM\omega$, are **not** part of this submission (proof.md, Sec. 10).

## How to check

    bash verify/run.sh          # quick mode: no FORM, about 4 min on 4 cores; output as in check_output.txt

This needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0; symengine 0.16.0 is pinned as part of the reference environment but not imported) and a C compiler (`cc`, or the PyPI package `ziglang`). The interpreter is `$PYTHON` (default `python3`). Scratch files go to `$LOVEWORK` (default: `lovework` in the system temporary directory). The scripts import their sibling modules, so do not run them with `python -I` or `-P`. Quick mode reads the stored loop and partial-wave data in `verify/data/`. It prints the table of formula (7), the closed-form limits of the near zone, the outer region and its sum rule, the Pauli–Villars step for graviton and photon, the operator identity at $d=3$, the de Sitter test, the strict-$D=4$ totals and the derived numbers of proof.md.

`bash verify/run.sh full` runs every target, in an order that respects their data dependencies, and regenerates the stored data: the near-zone loops, the closed forms in $d$, the de Sitter loops and the partial-wave runs. It also needs FORM 5 (tested with 5.0.2, https://github.com/form-dev/form/releases), as `form` in the `PATH` or via `FORMBIN`, and a few GB of scratch space. It takes about 7 h on 6 cores (the sum of the run times the agent recorded for these targets). The targets can also be run one by one (`bash verify/run.sh <target>`; list in the header of `run.sh`). During the drafting the targets were run separately. In the audit, the guarded `bash verify/run.sh full` ran end to end from a copy without data (4 h 26 min on the compute node, exit 0, all 36 data files regenerated with the same numbers).

Targets of `full`, with the times measured for this submission on a 32-core node, up to six targets at a time (1.7 h in total):

| target | what | time |
|---|---|---|
| `loops` | near-zone loops, all fields, two background gauges, $\epsilon=\pm10^{-6}$ (FORM) | 15 min |
| `sharpen` | the same at $\epsilon=\pm10^{-15}$ (27 digits) | 5 min |
| `closed` | near-zone coefficients as exact functions of $d$ | 58 min |
| `independent` | graviton integrands against explicit-component code | 2 min |
| `checks` | integral reduction, $\hat c_E$, $\alpha$, Ricci flatness of the background | 20 s |
| `operators` | removable worldline operators, I + II = 0 (29 values of $d$, closed forms in $d$; without FORM at $d=3$ and $5$) | 6 min, plus 13 min for the FORM-free calls added after the audit (one core) |
| `tidefree` | graviton loop without a tide vs Regge–Wheeler/Zerilli | 7 s |
| `desitter` | Schwarzschild–de Sitter loops vs physical modes | 10 min |
| `partialwaves_full` | 12 regulated partial-wave runs ($J=0..16$) | 60 min |
| `partialwaves` | partial-wave tests, $J\le5$ on the exact background, totals | 16 min |
| `partialwaves_subst` | modes inserted into the field equations, separate code | 5 min |
| `partialwaves_det` | determinants for $J\le6$ re-evaluated with separate code; boundary-condition test | 11 min |
| `partialwaves_reg2` | second regulator, other ghost operator | 66 min |
| `pv` | Pauli–Villars test, spins $0,\frac12,1,2$ | 2 min |
| `table` | final table | 11 s |

**Reproduction made for this submission.**
- Quick mode was run from an empty copy of `verify/` in the pinned environment (Python 3.12.16) and in a fresh virtual environment made from `verify/requirements.txt`. Both exited 0 after about 4 min on 4 cores, with identical output apart from the timings. The output is `check_output.txt`.
- The targets of full mode were run separately on one 32-core compute node from a copy of `verify/` without its stored data. Only `data/partial_waves/low_E.json` and `low_B.json` were kept (before the guard was added, the totals printed at the end of `partialwaves_full` read them before `partialwaves` rewrote them). Each target was run as `bash run.sh <target>`, in an order that respects the data dependencies. All targets exited 0. The first run of `checks` stopped because a helper module was missing from `verify/`; it was added, and `checks` was rerun from a fresh copy (exit 0).
- The regenerated data agree with the stored ones. Of the 36 files, 24 have the same content: most are byte-identical, and the rest differ only in key order. The 12 partial-wave runs have the same numbers but an added `regulator` field and a different description string. Quick mode on the regenerated data prints the same numbers. It also prints the averages over the second gauge and the totals with the second regulator, because `full` regenerates those data as well.
- In the first round of the audit, `bash verify/run.sh full` was run from a copy without any data. It stopped at `partialwaves_full`, whose closing totals need `low_E.json` and `low_B.json`. `run.sh` now prints those totals only if the files exist; they are printed anyway at the end of `partialwaves`. In the second round, the guarded `bash verify/run.sh full` ran end to end from a copy without any data (4 h 26 min on the compute node, exit 0), and all 36 data files were regenerated with the same numbers as the stored ones.

## Sources

Problem sources:
- arXiv:2609.25875 — https://arxiv.org/abs/2609.25875 (the link in the task is https://borowiecki.dev/pdf/2609.25875)
- arXiv:2604.08679 — https://arxiv.org/abs/2604.08679
- arXiv:2011.03337 — https://arxiv.org/abs/2011.03337 = https://doi.org/10.1103/physrevd.104.046022

Used in the derivation:
- arXiv:1507.06118 — https://arxiv.org/abs/1507.06118
- arXiv:1701.02422 — https://arxiv.org/abs/1701.02422
- hep-th/0306138 — https://arxiv.org/abs/hep-th/0306138
- hep-th/0305147 — https://arxiv.org/abs/hep-th/0305147
- hep-th/0409156 — https://arxiv.org/abs/hep-th/0409156
- arXiv:2510.20694 — https://arxiv.org/abs/2510.20694

Literature context, opened during the preparation of this submission:
- arXiv:2401.08752 — https://arxiv.org/abs/2401.08752 (abstract and TeX source)
- arXiv:1110.3764 — https://arxiv.org/abs/1110.3764
- arXiv:2010.00593 — https://arxiv.org/abs/2010.00593
- arXiv:2102.08917 — https://arxiv.org/abs/2102.08917
- arXiv:2209.14324 — https://arxiv.org/abs/2209.14324
- arXiv:2610.01152 — https://arxiv.org/abs/2610.01152

Abstracts read during the run, cited for context in proof.md, Sec. 9: arXiv:2501.18684, 2601.20962, 2602.00349, 2608.05061, 2610.17259, 2610.03708, 2612.32850, 2611.25059, 2612.04246, 2008.02738, 2104.06013 (https://arxiv.org/abs/<id>).

## Files

- `proof.md`: the primary document. Part I gives the statements, the status of each, the derivation chain, what is not claimed and how it was checked. Part II gives the agent's derivation verbatim, with marked omissions and correction notes.
- `verify/`: the scripts and stored data behind the claimed results, the entry point `run.sh`, and `requirements.txt`.
- `check_output.txt`: the full output of `bash verify/run.sh` (quick mode), run from a clean copy.
- `log.md`: the agent's raw work log, unchanged, under a header note.
- `trace/`: `session.jsonl`, a window of the redacted session record of the main agent in the pc-trace/1 format (121 events, 2026-12-23 11:47:53Z–12:49:18Z), in which the agent obtains $C_E=2056/225$ and $C_B=8/15$ and first verifies them. Long tool outputs and code inputs are cut. It comes with `manifest.json`, `run.json` (run metadata) and a README. The full redacted record is available on request.

## Run details

- Solver: an autonomous run with Claude Code 2.1.357 and Claude Opus 5.6 (effort max), alone.
- UTC start 2026-12-23T09:03:56Z, end 2026-12-24T09:05:32Z; wall clock 24.03 h.
- API cost: 297 USD (Claude Code's own total).
- Afterwards: a pilot review by a separate Claude session, then trimming of the write-up and an audit by further Claude Code agents (Claude Opus 5.5), supervised by the human. No human has read the derivation.
