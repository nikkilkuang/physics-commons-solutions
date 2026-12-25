# PC-5848: the $t_*^{-3}$ coefficients in Hintz's Theorem 13.5 vanish for every datum

**Result.** [H] is P. Hintz, *Nonlinear stability of subextremal Kerr black holes*, arXiv:2606.28253v2.
- Assuming the conclusion of [H, Theorem 13.5], whose proof is only sketched in [H], the $t_*^{-3}$ coefficients $\mathsf S_2,\mathsf V_2$ of that theorem vanish for every datum in its class (Theorem A). So the leading tensor is never nonzero, and the generic nonvanishing that [H, Remark 13.6] leaves open fails.
- The fully proved [H, Theorem 13.1], with the description of its solution and Millet's Proposition 7.1, gives the same vanishing for the $t_*^{-3}$ coefficients of the corresponding coefficient functions (Proposition 9.6).
- For data whose leading deviation from the Kerr data is $r^{-z_0}(\log r)^J$ with real $1<z_0<4$, the curvature and the metric *modulo coordinate changes* approach Kerr exactly like $t_*^{-(2+z_0)}(\log t_*)^J$, for an open and dense set of data (Theorem R, a summary of theorems proved in `proof.md`).
- The exact decay rate of $h$ itself in the gauge of [H, Theorem 13.5] is **not** determined.

**Claim type:** negative result.

**Status.** Everything was checked only by AI. No human expert has read the proofs.
- Theorem A: proved (pencil and paper), conditional on the conclusion of [H, Theorem 13.5]. This cannot be avoided, because $\mathsf S_2,\mathsf V_2$ are defined by that theorem. A separate AI reviewer traced its proof (§§3–4 of `proof.md`) step by step and found no error.
- Proposition 9.6: proved; it also uses Theorem B(a) and Lemma 9.2 (§§5–7 and 9.1), which have been read only by AI agents.
- Theorem R: proved in §§5–12.7; the proof is long and has been read only by AI agents.
- Scope of the problem: part 1 is answered negatively, for all data; part 3 (the sharp rate) is answered for the curvature and the metric modulo gauge, for $1<z_0<4$; part 2 (genericity) is moot for $\mathsf S_2,\mathsf V_2$ and holds for the rate as an open and dense set. No exact rate is claimed for $z_0\ge4$, for complex leading exponents, or for data that coincide with Kerr data near infinity.

## Files

- [`proof.md`](proof.md): the primary document. Statements and their status, then every proof the claimed results depend on, copied verbatim (with their numbering) from the write-up of the autonomous run, with omissions marked. It ends with what is not claimed, how this was checked, and references.
- [`verify/`](verify/): the scripts behind the computer-assisted steps and the numbers in `proof.md`, with the entry point `verify/run.sh`.
- [`check_output.txt`](check_output.txt): the output of `verify/run.sh`, run from a clean copy in a fresh virtual environment.
- [`log.md`](log.md): the agent's raw work log, with a note on its time stamps.
- [`trace/`](trace/): an excerpt of the agent's session record, the window in which it finds and first verifies Theorem A, with run metadata.

## How to check

```
pip install -r verify/requirements.txt                        # Python 3.12.16
sh verify/run.sh > out.txt; diff out.txt check_output.txt     # 38 runs, about 6 minutes on one core
```

`run.sh` exits with a nonzero code if a check fails. Its output contains no run times, so it can be compared with `check_output.txt` directly.

## Sources (all opened)

- P. Hintz, <https://arxiv.org/abs/2606.28253> (v2): the problem, Theorems 13.1 and 13.5, Remarks 13.4, 13.6, 11.60, §§6–8.
- P. Millet, <https://arxiv.org/abs/2302.06946>: static Teukolsky operator on Kerr (Proposition 7.1).
- M. Campanelli, C. O. Lousto, <https://arxiv.org/abs/gr-qc/9811019>.
- D. Gajic, L. Kehrberger, <https://arxiv.org/abs/2202.04093>; Y. Angelopoulos, S. Aretakis, D. Gajic, <https://arxiv.org/abs/1612.01566>; J. Luk, S.-J. Oh, <https://arxiv.org/abs/2404.02220>: the linear mechanism (prior art).
- P. Hintz, <https://arxiv.org/abs/2004.01664>; Y. Angelopoulos, S. Aretakis, D. Gajic, <https://arxiv.org/abs/2102.11884>: scalar late-time tails on Kerr, for comparison.
- S. Ma, L. Zhang, <https://arxiv.org/abs/2104.13809>, <https://arxiv.org/abs/2111.04489>: linear gravitational tails, for comparison.
- The papers on nonlinear tails and the Commons issues compared in `proof.md` ("Relation to known results") are listed in its references.

## Run details

| | |
|---|---|
| Model | Claude Opus 5.6, effort max (its subagents used the same model) |
| Harness | Claude Code 2.1.357 |
| Mode | autonomous, alone |
| UTC start / end | 2026-12-23T09:07:56Z / 2026-12-24T09:03:23Z |
| Wall clock | 23.9 h |
| API cost | 556 USD (Claude Code's own total) |
| Afterwards | the write-up was cut to this package, and the package was audited, by further Claude Code agents (Claude Opus 5.5), supervised by the human |

The full redacted session record (Claude Code export, main agent and subagents) is kept and available on request; `trace/` contains an excerpt.
