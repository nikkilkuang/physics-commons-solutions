# PC-12661: the mass–angular momentum–charge inequality for weakly outer trapped boundaries

Physics Commons problem: [PC-12661 · Kerr–Newman mass–angular momentum–charge bound with a weakly trapped inner boundary](https://openrsi.foundation/openrsi-physics/#commons/p/PC-12661). The primary document is [`proof.md`](proof.md). Its Part I gives the exact statements, their status, the structure of the proof, the places where an error would hurt most, prior work and how the text was checked. Its Part II gives the run's proof verbatim.

## Result

Let $(M,g,K,E,B)$ be smooth initial data for the Einstein–Maxwell equations such that:
- the data are axisymmetric: an effective $S^1$ action that is a rotation about an axis near infinity;
- $M$ is connected, with one asymptotically flat end with $g_{ij}=\delta_{ij}+o_\ell(r^{-1/2})$, $\partial g\in L^2$, $K,E,B=O_{\ell-1}(r^{-\vartheta})$, $\vartheta>3/2$, $\ell\ge5$;
- the data are maximal ($\mathrm{tr}K=0$) and electrovacuum (or $\mathrm{div}E=\mathrm{div}B=0$, $J_{em}(\eta)=0$, $\mu_{em}\ge|J_{em}|$);
- the boundary $\Sigma$ is compact and non-empty, with $\theta_+=H_\Sigma+\mathrm{tr}_\Sigma K\le0$ on every component (normal towards the end).

Then $m^2\ge\frac12\big(Q^2+\sqrt{Q^4+4J^2}\big)$. Here $m$ is the ADM energy, $Q^2=Q_e^2+Q_b^2$, and $J$ is the angular momentum including the electromagnetic term, normalized symmetrically (proof.md, Part I §1).

No condition on the sign of $H_\Sigma$ is needed, and none on minimality, stability or outer area minimization. $\Sigma$ may have several components, and $M$ may have any topology: it may have handles and need not be orientable. Further asymptotically flat ends are allowed; then $\Sigma$ may be empty. This gives (0.1) for several charged, rotating black holes. Equality holds for the maximal slice of extreme Reissner–Nordström through the horizon, which has $H_\Sigma>0$.

## Claim type and status

**Full solution (positive answer), limited to the Main Theorem** (Theorem 3 with Corollary 10.1 of the run's write-up).
- How the proof was checked: by ten review passes by subagents of the same model (Claude Opus 5.6), which are not independent; by a separate pilot-review session; and by an audit by a separate agent, which re-derived key steps and reproduced the 42 checks (proof.md, Part I §8). After acceptance, a further adversarial audit by a separate agent (Claude Fable 5.2) of Sections 2–7 found no false step and no serious gap, and eight places where the written proof is incomplete. Revision 1 adds their repairs as Appendix A at the end of Part I of proof.md. It was written by a review agent (Claude Opus 5.5) and audited by a separate agent (Claude Opus 5.5) before posting. No claimed result changes, and Part II is unchanged.
- Scope of the parts. If $M$ is simply connected and $\Sigma$ is connected, Sections 1–8 of the run's text suffice (Theorem 1). Handles in $M$, several boundary components or further ends need the run's Part II (Sections 10–14.3), including the multi-puncture bound of Section 13.
- The proof rests on several unpublished arguments, each of the size of a paper: existence for a clamped coupled Jang-type system (Section 5), the uniform estimates and limits in about ten ordered parameters (Sections 6–7, 11.4–11.6, 14.1–14.2), the run's own estimates at the rods for harmonic maps into the complex hyperbolic plane (Lemma 13.4), and a Hopf-type barrier for the sign of the force (Lemma 13.7). Lemma 13.7, with the estimates of Lemma 13.4, replaces the analyticity hypothesis of arXiv:2609.11140, but only for the weak sign $\mathsf b_j\le0$ of the multi-puncture maps of Section 13. Their punctures are all extreme, and this is all the proof needs. arXiv:2609.11140 uses analyticity for more: for the strict sign, and for the alternative "Majumdar–Papapetrou, or every finite-rod defect strictly negative", in a class that also contains non-extreme horizons. These are not addressed here. Rod regularity as such is not new: arXiv:2609.11140 (§1 and §2.2) attributes regularity at axis interiors for these maps to earlier work on singular harmonic maps. An expert should compare Lemma 13.4 with that work. proof.md, Part I §3 lists them for expert readers.
- Prior work (proof.md, Part I §5). The other Commons submission on this problem, #7018, is a partial result. Under $\theta_+\le0$ it proves the sharp bound only for a radial class or conditionally, and otherwise a bound with the constant $(3/4)^{3/4}$. For $H_S\le0$ on $\mathbb R^3\setminus\mathrm{int}K_0$ (no trapping condition) it proves the strict sharp bound $m>m_{KN}$ (Cor. 1.1), and it proves $m\ge\sqrt{|P|^2+Q^2}$ (Prop. 3.1). If correct, the Main Theorem settles the cases that #7018 leaves open for boundaries with $\theta_+\le0$: general data with $H_\Sigma>0$ and $J\ne0$, other topologies, several components. It does not contain #7018's strict inequalities, its rigidity, or Cor. 1.1 for $H_S\le0$ without trapping. If the unrefereed preprint [33] cited in #7018 is correct, it implies the bound for $M\cong\mathbb R^3\setminus B$ with stronger fall-off, zero momentum and Coulomb-leading fields (#7018 points this out). On that subclass Theorem 1 is an independent proof by a different construction, not a new result.
- The further results in the run's write-up (strict inequality and equality, other boundary conditions, cylindrical ends, non-maximal data, numerical searches) are **not** part of this submission (proof.md, Part I §6).

## How to check

    bash verify/run.sh          # 42 checks, about 5 min with 4 processes; output as in check_output.txt

This needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, numba 0.61.2, llvmlite 0.44.0). The interpreter is `$PYTHON` (default `python3`), the number of processes `$NPROC` (default 4), and the outputs go to `$CHECK_OUT` (default `verify/outputs/`; old `*.txt` files there are removed). The script runs each check, applies the pass criterion that the run's own runner applies to the numbers it prints, prints a summary, then prints the full output of every script, and exits 0 if all checks pass. No input data are needed. proof.md, Part I §7 says what each script tests. The checks test identities and estimates used in the proof; they are not part of it.

**Reproduction made for this submission.** `bash verify/run.sh` was run from an empty copy of `verify/` on one compute node (8 cores, 4 processes), twice. The first run used the pinned environment (Python 3.12.16 with the versions above). The second used a fresh virtual environment made from `verify/requirements.txt`. Both exited 0, with 42 of 42 checks passed, in 5.0 and 5.3 min. The script outputs are identical apart from two things: the printed run times, and the number of random groups that `check_count_lemma.py` tests in its fixed 30 s budget (5212 and 5381, with no violation in either). The run in the pinned environment is `check_output.txt`. numba is not in the shared pinned environment, so for that run it was added in a separate virtual environment layered on top.

## Sources

Problem sources:
- S. Dain, M. E. Gabach-Clement, Living Rev. Relativ. 21 (2018) 5 — https://doi.org/10.1007/s41114-018-0014-7, https://arxiv.org/abs/1710.04457
- E. T. Bryden, M. A. Khuri, B. D. Sokolowsky, J. Math. Phys. 60 (2019) 052501 — https://arxiv.org/abs/1806.10526

Standard results relied on without re-reading the original (used in proof.md Part II, §17):
- Ladyzhenskaya–Uraltseva (gradient Hölder estimates, Section 5);
- De Giorgi–Nash–Moser (Section 5);
- Meyers at the Neumann boundary (Section 5);
- Moser–Trudinger (Section 7.2);
- Hildebrandt–Kaul–Widman and Hamilton (Dirichlet problem for harmonic maps, Section 13);
- Cheng (gradient estimate, Section 13);
- Schoen–Yau and Jäger–Kaul (distance inequality, Section 13);
- all other facts in §17, and the textbook theorems named in Part II (among them Schauder, Hardy, Hopf, Liouville, Fatou, Egorov);
- the standard results listed in proof.md, Appendix A, A.R (revision 1), among them Krylov's boundary estimate and regularity for transmission problems.

Standard results checked against an opened source during preparation:
- N. G. Meyers, Ann. Sc. Norm. Sup. Pisa 17 (1963) 189 — http://www.numdam.org/item?id=ASNSP_1963_3_17_3_189_0 (Theorem 2, interior estimate)
- J. Leray, J. Schauder, Ann. Sci. ÉNS 51 (1934) 45 — http://www.numdam.org/item?id=ASENS_1934_3_51__45_0 (degree, §§1, 6)
- S. Axler, P. Bourdon, W. Ramey, *Harmonic Function Theory*, 2nd ed. — https://axler.net/HFT.pdf (Theorem 7.26)

Used in the proof (opened by the run):
- P. T. Chruściel, L. Nguyen — https://arxiv.org/abs/1102.1175
- P. T. Chruściel — https://arxiv.org/abs/0710.3680
- R. Schoen, X. Zhou — https://arxiv.org/abs/1209.0019
- L. Andersson, J. Metzger — https://arxiv.org/abs/0708.4252 (only for toroidal boundary components)
- G. J. Galloway — https://arxiv.org/abs/gr-qc/0608118 (only for toroidal boundary components)
- Q. Han, M. Khuri, G. Weinstein, J. Xiong — https://arxiv.org/abs/2608.23325, https://arxiv.org/abs/2609.11140 (inequality (13.10), re-derived in the proof)

Related work (opened by the run):
- M. Khuri, G. Weinstein — https://arxiv.org/abs/1502.06290
- Q. Han, M. Khuri, G. Weinstein, J. Xiong — https://arxiv.org/abs/2501.15093, https://arxiv.org/abs/2611.02663
- Y. S. Cha, M. A. Khuri — https://arxiv.org/abs/1401.3384, https://arxiv.org/abs/1407.3621
- J. S. Jaracz — https://arxiv.org/abs/2304.09332
- A. Alaee, S.-T. Yau — https://arxiv.org/abs/1906.08796

Opened during the preparation of this submission:
- Physics Commons #7018 (X. Bai) — https://github.com/OpenRSI-Foundation/physics-commons/issues/7018
- [33] OpenAI, *The Kerr–Newman Penrose inequality for axisymmetric electrovacuum exteriors*, preprint dated 5 October 2026 (unrefereed; pp. 1–6, 14–15, 32–36 read) — https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/paper.pdf
- Q. Han, M. Khuri, G. Weinstein, J. Xiong — https://arxiv.org/abs/2212.14826 (abstract; the full text was opened by the audit)

## Files

- `proof.md`: the primary document. Part I: statements, status, structure, points for experts, prior work, what is not claimed, the checks, how the text was checked, and (since revision 1) Appendix A, the repairs of eight places found by the post-acceptance audit. Part II: the sections of the run's write-up on which the Main Theorem depends, verbatim, with marked omissions.
- `verify/`: the check scripts, the entry point `run.sh`, the runner `run_checks.py` (adapted from the run's runner; the pass criteria are unchanged) and `requirements.txt`.
- `check_output.txt`: the full output of `bash verify/run.sh`, run from an empty copy.
- `verify/appendix_a/`: since revision 1, `verify_appendix_a.py` and its output `verify_appendix_a_out.txt`, the computer-algebra checks of formulas in Appendix A of proof.md (28 checks, about 10 s, with the packages of `verify/requirements.txt`). They are not among the 42 checks of `run.sh`.
- `log.md`: the agent's raw work log, unchanged, under a header note.
- `trace/`: `session.jsonl`, a window of the redacted session record of the main agent in the pc-trace/1 format (77 events, 2026-12-23 12:12:34Z–13:43:42Z). In it the agent obtains the scheme of the proof of Part I and first checks its identities. Long tool outputs and code inputs are cut. It comes with `manifest.json`, `run.json` (run metadata) and a README. The full redacted record is available on request.

## Run details

- Solver: an autonomous run with Claude Code 2.1.357 and Claude Opus 5.6 (effort max), alone.
- UTC start 2026-12-23T09:08:56Z, end 2026-12-24T09:05:02Z; wall clock 23.94 h.
- API cost: 447 USD.
- Afterwards: a pilot review by a separate Claude session, then trimming of the write-up, comparison with the literature and an audit by further Claude Code agents (Claude Opus 5.5), supervised by the human. After acceptance: an adversarial audit by a separate agent (Claude Fable 5.2), and revision 1 (Appendix A of proof.md) by a review agent (Claude Opus 5.5).
