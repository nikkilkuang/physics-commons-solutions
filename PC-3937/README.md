# PC-3937, partial result: a proposed proof of the ALH Riemannian Penrose inequality with Kottler rigidity for toroidal and higher-genus conformal infinity ($k=0,-1$; smooth $g$; outermost in the sense of (H3))

Physics Commons problem: [PC-3937 · Riemannian Penrose inequality for asymptotically locally hyperbolic 3-manifolds](https://openrsi.foundation/openrsi-physics/#commons/p/PC-3937). The primary document is [`proof.md`](proof.md). Part I states the claimed results and the status of each step. Part II gives the solver's proof verbatim.

## Result

**A proposed proof (status: argued; unrefereed; some analytic estimates only sketched): $k=0,-1$ with rigidity. Imported: the $k=1$ inequality. Conditional: $k=1$ rigidity.**

This package gives a proposed proof (status: argued; unrefereed; some analytic estimates only sketched), written by an AI system, of the ALH Riemannian Penrose inequality
$$m\ \ge\ \tfrac12\,(ka+a^3),\qquad a=(|\Sigma|/w)^{1/2},$$
for **toroidal and higher-genus conformal infinity ($k=0,-1$)**. Equality holds only for the Kottler exterior. The sketched estimates lie on the critical path.

The hypotheses are those of PC-3937, including genus$(\Sigma)=$ genus$(N)$, with two readings made explicit:
- **$g$ is smooth**;
- **"outermost" means that no compact embedded minimal surface in the interior, possibly disconnected, encloses $\Sigma$**. This implies that $\Sigma$ is outer-area-minimizing.

For $k=-1$ the proof also gives $a>1/\sqrt3$, and hence $m>-1/(3\sqrt3)$.

- **Theorem A (product exteriors, $M\cong\Sigma\times[0,\infty)$)** needs only §§1–6 of the proof.
- **Theorem B (arbitrary compact topology)** also needs the finite-cover topological reduction of the Appendix, which is dense and argued.

**Not proved here: the spherical case $k=1$.** Its inequality is Theorem 1.3 of an unrefereed preprint, "The Penrose inequality for maximal asymptotically hyperbolic initial data" (author line "OpenAI", October 5, 2026). The preprint is posted only on GitHub and is not on arXiv. If that theorem holds, the same rigidity argument gives Schwarzschild–AdS uniqueness at equality (proof.md, Statement D).

## Claim type and status

**Partial result.** It addresses the open part named in the problem, "general toroidal and hyperbolic ends beyond the known special classes", including the equality case.

- **Theorems A and B, and the corollary for $k=-1$: argued, with sketched steps on the critical path.** One input is only sketched: the uniform end-approximation estimates of §3 ($W^{2,q}$ and $C^1$ bounds uniform in the cutoff, and the dyadic quadratic-error estimate). Revision 1 writes these estimates out in Appendix A of `proof.md`, at the end of Part I; only AI agents have checked it. The extension of Räde's regularity and contact results to several faces with mixed prescribed phases is argued, not written out. Theorem B also rests on the topological Appendix, which is argued and dense. The equality argument applies the inequality to perturbed metrics, so it also depends on these estimates, and on estimates of the same kind for (15) and (16) in §4, which are only sketched and are not treated in Appendix A. Within it, the mass identity (19) at decay $\alpha>3/2$ and the global extension in §6 are terse.
- A separate review agent (Claude Opus 5.5) re-derived every step of §§1–6 and the Appendix and found no error. It did not audit the imported preprint. **No human has read the proof, and it has not been refereed.**
- **Scripts check identities and examples; the theorem is analytic and unrefereed.** No step is computer-assisted.
- Not claimed: the run's more than 100 supplementary documents and its alternative proofs (proof.md, Section I.6). They were not reviewed and are not in this package.

A referee should start with the topological Appendix (S2), the comparison of §2 (S3) and the first variation at equality in §4 (S6), and then the estimates of §3 (S4), which §3 sketches and Appendix A of `proof.md` (revision 1) writes out. The step names are those of proof.md, Section I.3.

## How to check

    bash verify/run.sh        # one to two minutes, one core; output as in check_output.txt

This needs Python 3.12 (3.10 also works) with `verify/requirements.txt`: numpy 2.2.6, scipy 1.15.3, sympy 1.14.0 and mpmath 1.3.0. The interpreter is `$PYTHON` (default `python3`). The script runs six checks and exits 0 if all pass:
- three of the solver's scripts, unchanged: the identities of §2, the end calculation of §3 and the static identities of §§5–6;
- two scripts written by the separate review agent: an exact SymPy re-check of the algebra of §§2, 3, 5 and 6, and a 60-digit check of the graph mean-curvature expansion (13);
- one script added in revision 1, written by a further review agent: the identities, constants and examples used in Appendix A of `proof.md` (`verify/appendix_a/`).

**Reproduction made for this submission.** `verify/run.sh` was run from empty copies in three environments:
- the pinned environment (Python 3.12.16): 17 s;
- a fresh virtual environment built from `verify/requirements.txt`: 33 s;
- Python 3.10.12 with the same package versions: 33 s.

All three exited 0 and gave identical output apart from the version line and the run time. **Revision 1.** With the sixth script added, `verify/run.sh` was run again from empty copies in the same three environments (57 s, 76 s and 87 s). All three exited 0, with identical output apart from the version line and the run time, and the output of the five earlier scripts is unchanged. The output is `check_output.txt`. Separately, the coordinator's offline rerun of the run's own README command, which runs its 157 scripts (`solution/verify.py`, not included), exited 0 in 628 s.

## Contents

- `proof.md`: Part I (statements, status, critical path, what is not claimed, prior work, how it was checked, and Appendix A, added in revision 1) and Part II (the solver's Statement, Sections 1–6 and the Appendix, verbatim), with references.
- `verify/`: `run.sh`, `requirements.txt` and the six scripts (the sixth, added in revision 1, in `verify/appendix_a/`).
- `check_output.txt`: the output of `verify/run.sh`.
- `log.md`: the solver's work log, unchanged, under a short note.
- `trace/`: the complete redacted solver record in pc-trace/1 format (14,945 events, 2.4 MB gzipped), with its own README and pointers to the key events.

**Left out.** Most of the run is not in this package, because none of it lies on the critical path of the claim:
- the run's 115 side documents in `solution/`: alternative proofs, adversarial examples and supplementary results;
- its other scripts (157 in all, run by `solution/verify.py`) and its verification transcript;
- its 56 KB README and its `sources/` cache;
- the last section of `solution.md` ("Sources, checks and scope") and four paragraphs that only point to side documents. These are marked in Part II.

## Sources

- Problem sources:
  - Ge–Wang–Wu–Xia, arXiv:1309.6248, https://arxiv.org/abs/1309.6248 (Conjecture 1);
  - OpenAI, October 5, 2026, https://raw.githubusercontent.com/openai/math/main/preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/paper.pdf (Theorem 1.3, Proposition 6.1 and Lemma 2.2; unrefereed);
  - Harvie–Wang, arXiv:2509.18026, https://arxiv.org/abs/2509.18026;
  - Gravel, arXiv:2611.31474, https://arxiv.org/abs/2611.31474.
- Used in the proof:
  - Räde, arXiv:2104.10120 (Lemma 4.2, Proposition 4.6, Lemma 4.7);
  - Chruściel–Herzlich, arXiv:math/0110035;
  - Nunes, arXiv:1103.4805;
  - Fogagnolo–Pinamonti, arXiv:2105.04672;
  - Borghini–Fogagnolo–Pinamonti, arXiv:2307.04253.
- Prior results and method precedents:
  - Lee–Neves, arXiv:1310.3002;
  - de Lima–Girão, arXiv:1304.7887;
  - Bray (thesis), arXiv:0902.3241;
  - Ambrozio, arXiv:1402.4317;
  - Chodosh, arXiv:1403.6108;
  - Ji–Shi–Zhu, arXiv:1512.02732;
  - Alaee–Hung–Khuri, arXiv:2201.04327;
  - Chruściel–Galloway–Nguyen–Paetz, arXiv:1801.03442 (Class. Quantum Grav. 35 (2018) 115015);
  - Brendle–Hung, arXiv:2406.04283;
  - Cruz, arXiv:2606.25132.
- Physics Commons: challenge #2090 (upheld), which added the genus hypothesis. There are no earlier solution submissions on PC-3937.

Full references, with what each is used for, are in proof.md (Section I.7 and the References).

## Run details

- **Solver:** GPT-6.2 Astra, reasoning effort max, in the Codex CLI 0.177.3 (`codex exec --json`). It ran alone in a container, with no human input during the run. After each context compaction, and when the stop hook asked it to keep working, the harness sent a fixed continuation prompt.
- **Time:** 2026-12-24T08:56:28Z to 2026-12-25T08:52:52Z UTC, 23.94 h wall clock.
- **Cost:** about 727 USD, estimated from the token counts at list prices; Codex reports no dollar total. Tokens: 656.9 M input, of which 627.6 M were cached, and 6.04 M output, of which 3.80 M were reasoning.
- **Afterwards:** the write-up was trimmed into this package, and the package was audited, by Claude Code agents (Claude Opus 5.5), supervised by the human. A separate Claude Opus 5.5 agent wrote the deep review whose two check scripts are in `verify/`. In revision 1, after the AI verification report on the issue, a further Claude Opus 5.5 agent wrote Appendix A of `proof.md` and its check script.
