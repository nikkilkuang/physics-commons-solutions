# PC-8431: no regular five-dimensional vacuum black lens with two axial symmetries and a connected horizon

Physics Commons problem: [PC-8431 · Existence of a regular asymptotically flat five-dimensional vacuum black lens](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8431). The primary document is [`proof.md`](proof.md). Part I states the claimed results with status labels and compares them with prior work. Part II copies the proofs verbatim from the run's write-up.

## Result

Consider five-dimensional, asymptotically flat, stationary vacuum solutions with two commuting axial Killing fields and a connected horizon, non-degenerate or degenerate (extremal), with any number of finite axis rods of any lengths and rod vectors. Let $p=|\det(v_-,v_+)|$ for the two axis rods next to the horizon, and let $2\pi/c_\pm$ be their cone angles. Then $p\,c_-c_+\le1$, with strict inequality if there is any finite axis rod. For $p=0$ a second inequality holds. Hence the only regular rod structures are those of the Myers–Perry black hole and of the known black ring, and this class contains **no regular black lens $L(p,q)$, $p\ge2$**. With conical singularities allowed, a lens ($p\ge2$) needs a cone angle $\ge2\pi\sqrt p$ next to the horizon. The run's supplement adds inequalities between the mass $M$, the horizon radii $R_\pm$, the cone angles and redshift factors, for example $p\,R_-R_+\le 8M/3\pi\le R_-R_+/(c_-c_+)$; that their constants cannot be improved is argued (proof.md, Part I §1, Results 1–7).

## Claim type and status

**Partial result.** PC-8431 also contains the case of a single axial Killing field, which is **open**.
- *Proved* by hand, given standard inputs from the literature (proof.md, Part I §3): the Lucietti–Tomlinson axis solution, which the run re-derives; the orbit-space structure; and, for extremal horizons, the known form of the vacuum near-horizon data.
- *Conditional* on the uniqueness theorems for given rod structure and angular momenta: that equality forces Myers–Perry. The classification "Myers–Perry or Pomeransky–Sen'kov ring" is not claimed.
- *Argued*: that the constants of these inequalities cannot be improved within solutions with conical singularities. This rests in part on a numerical statement of Chen and Teo.
- **Prior work.** For non-degenerate horizons, the nonexistence statement and the list of regular rod structures were claimed earlier, in November 2026, in an unrefereed Lean development by J. Brofos ([GitHub](https://github.com/JamesBrofos/5d-vacuum-black-holes/tree/4c665cd4dcad3f48fccb4186841bcd5d05996775)). Its unbalanced index bound, combined with the corner relation (2.6) of this work, also gives the non-strict inequality $p\,c_-c_+\le1$ with conical singularities, and hence the cone-angle bound, for non-degenerate horizons. Physics Commons #4267 (PC-3473) covers one capped $S^3$ rod structure. Here those parts are an independent proof, and no priority is claimed. New here are: the extremal horizons; the strict inequality with conical singularities; the quantitative forms of the ring inequalities for solutions with conical singularities; the inequalities with mass, radii and redshift factors (Brofos's note has estimates with a similar product structure, not compared); and the short proof by volume comparison (proof.md, Part I §4).
- Not peer reviewed; no human has read the proof. The checks were done by the agent, by same-model subagents within the run, by a separate pilot-review agent and during the preparation of this package (proof.md, Part I §6).

## How to check

    bash verify/run.sh          # about 8 min with 8 cores; output as in check_output.txt

This needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, numba 0.61.2, llvmlite 0.44.0). The interpreter is `$PYTHON` (default `python3`). `JOBS=n` sets the number of programs run at a time (default 4), and `SCALE=0` skips the random scans. The script runs 60 processes and exits 0 only if all of them pass; the negative controls pass when they report the expected failures. It then prints the output of every program.
- The 100-digit programs (`check_main_proof.py`, `check_ring_proof.py`, `verify_highprec.py`, `check_rings.py`) test every identity and inequality of the proofs on numerically constructed solutions, with tolerance $10^{-50}$.
- The other programs test exact metrics, static solutions in closed form, complete metrics reconstructed off the axis, random scans and the hypotheses of the proof.
- None of these programs is part of a proof.

`check_output.txt` comes from a fresh virtual environment, run from an empty copy. The same run in the pinned environment of the review also exited 0. In both runs, all 28 output files were byte-identical to the outputs stored by the autonomous run.

## Files

- `proof.md`: statements, status labels, prior work, checks (Part I); the proofs, verbatim from the run (Part II).
- `verify/`: the programs behind the claimed results; `run.sh` is the entry point. `run_all.py` is the run's own driver, with the jobs for programs outside this package removed.
- `check_output.txt`: full output of `bash verify/run.sh`.
- `log.md`: the agent's raw work log, unchanged, under a short note. Some early time stamps were guessed and later corrected, so a few entries are out of order.
- `trace/`: a window of the redacted session record (pc-trace/1), 2026-12-23 09:11–10:14 UTC. In it the agent finds $p\,c_-c_+\le1$ in numerical data and first verifies its hand proof.

## Sources

All were opened, by the run or during the preparation of this package. The full list with keys is in proof.md (References).
- J. Lucietti, F. Tomlinson, arXiv:2008.12761 and arXiv:2012.00381; P. Figueras, J. Lucietti, arXiv:0906.5565; M. Khuri, G. Weinstein, S. Yamada, arXiv:1711.05229; J. Armas, arXiv:2612.22142.
- S. Hollands, S. Yazadjiev, arXiv:0707.2775 and arXiv:0812.3036; H. K. Kunduri, J. Lucietti, H. S. Reall, arXiv:0705.4214; H. K. Kunduri, J. Lucietti, arXiv:0806.2051.
- A. A. Pomeransky, R. A. Sen'kov, hep-th/0612005; Y. Chen, E. Teo, arXiv:0808.0587; R. Emparan, H. S. Reall, hep-th/0110258; P. Tod, N. Metzner, L. Mason, arXiv:1303.0849.
- Cited in Part II only for results that are not claimed: arXiv:0911.0802, arXiv:1010.0213, arXiv:1205.6112, gr-qc/0605106, arXiv:0809.2659, gr-qc/0203004.
- J. Brofos, `5d-vacuum-black-holes`, commit `4c665cd4dcad` (README, two Lean files and `notes/general-index-theorem.md`); Physics Commons issues #4267, #7873 and #2495, and the problem page of PC-3473.

## Run details

Autonomous run with Claude Code 2.1.357 and Claude Opus 5.6 (effort max), alone, from 2026-12-23T09:00:56Z to 2026-12-24T08:56:48Z (24 h budget), about $409 of API cost (Claude Code's own total). Afterwards further Claude Code agents (Claude Opus 5.5), supervised by the human, trimmed the write-up and prepared this package.
