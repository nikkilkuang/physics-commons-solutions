# PC-13704: continuing the DHL AdS black-hole lapse integral to $\Lambda>0$ on $S^1\times S^2$, along one path and as the difference of the two paths (minisuperspace)

Physics Commons problem: [PC-13704 · AdS continuation of black-hole contributions to the no-boundary state](https://openrsi.foundation/openrsi-physics/#commons/p/PC-13704). The primary document is [`proof.md`](proof.md). Part I gives the result, the exact statements with their status, prior work (including Commons submission #6428) and how they were checked. Part II gives the agent's proofs verbatim.

## Result

We use the minisuperspace lapse-integral model of Di Tucci, Heller and Lehners (arXiv:2007.04872), with $S^1\times S^2$ boundary: circle $R_1$, sphere $R_2$, $b=R_1/R_2$. We continue their AdS cycle from $\Lambda<0$ to $\Lambda=3/L^2>0$ at fixed $R_1,R_2$.
- **One path.** Along $l\to iL$ (the other path gives the time reverse) the result is complex. For $R_2>2L/\sqrt3$ and $b\ge2\pi/\sqrt3$ it contains the positive-mass saddle $N_+$ with coefficient 1. It contains the negative-mass saddle $N_-$ and its time reverse with ½ each, and the real fifth saddle with coefficient ±1. At finite $R_2$, $N_-$ is the heavier of the two; this is shown to leading order and numerically.
  - #6428 proved this at one point with interval arithmetic. Here it is proved on the whole region, by an analytic argument with one exact computer-assisted step. At #6428's point the saddles agree with its certified values.
- **The difference of the two paths.** The two continuations, to $\Lambda\pm i0$, differ by exactly the closed-contour no-boundary integral $\Psi_{NB}$ of Fanaras–Vilenkin (arXiv:2112.00919): the closed contour around $n=0$ that they select near $R_2=1/\sqrt\Lambda$, continued to all $R_2$. For $R_2>2L/\sqrt3$ their infinite contour is not equivalent to it. The difference formula is an exact monodromy identity; for $S^3$ it reduces to the Airy connection formula.
  - It needs the same measure on both sides. With DHL's measure $\mu=1$ it holds only for $R_2>2L/\sqrt3$.
  - For every $R_2$ it holds only after changing the AdS measure: to that of Fanaras–Vilenkin, or to a Gaussian measure inferred from lattices.
  - For $R_2>2L/\sqrt3$ the difference contains only $N_+$ and its time reverse, each with coefficient 1, and never $N_-$. With the measures above, it contains exactly one black hole at every size, and its time reverse if the black hole is complex.
- **A prescription.** Taking the difference is a prescription. It is motivated, not derived.

## Claim type and status

**Partial result**, in minisuperspace, for the integrals defined in `proof.md` §1.
- **Proved:** Theorem 1(a)–(c) (one asymptotic step in (c)), Theorem 3(d)–(f), Theorem 3(g) for $b>b_1$, Proposition 5, and the lapse form of Theorem 4(c).
- **Computer-assisted proof:** Theorem 3(c). One step is an exact Sturm count in rational arithmetic. Its base case at large $R_2$ uses error estimates of the run's Theorem 2, which are stated with unspecified constants and which no reviewer of the run checked. The same base case gives the coefficients in Theorem 3(e) for $R_2>2L/\sqrt3$, 3(f) and 4(c), so these rest on the same estimates.
- **Derived to leading order, and numerical evidence:** that $N_-$ is heavier at finite $R_2$ for $b\ge2\pi/\sqrt3$, and the expansion (3) of the threshold $b_*$.
- **Not derived:** that the full theory selects the difference rather than the sum.
- **No novelty claimed** for the canonical-cycle row, which #6428 already has.
- **Not part of this submission:** the run's Theorems 1(d), 3(b), 4(a), (b), (d), 4A, 4B and 6–8, results 10–14, all remarks and the conjecture (`proof.md` §4).

## How to check

    bash verify/run.sh            # 127 jobs, 4 at a time: about 8 min on 4 cores
    bash verify/run.sh -j 16      # the same on 16 cores: 2 to 4 min, depending on the load

It needs Python 3 with the packages of `verify/requirements.txt`: numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0 and python-flint 0.9.0. symengine 0.16.0 is pinned as part of the reference environment but not imported.
- The interpreter is `$PYTHON` (default `python3`). Results go to `verify/results/`.
- The scripts import their sibling modules, so do not run them with `python -I` or `-P`.
- `verify/check_results.py` turns the outputs into pass/fail tests. The run ends with `RUN.SH: ALL PASS` and exit code 0.
- For a first look, `python3 verify/quick_check.py 4 5` (about 10 s) recomputes the identity and the coefficient table at one point.
- `verify/compare_6428.py` compares the saddles with the certified values of #6428. It also prints the two weights at $|u|=3$, $b=5$ quoted in Part II §4 of `proof.md`.

**Reproduction made for this submission.** `verify/` was copied into empty directories and `run.sh` was run four times. All four runs gave 127 of 127 jobs exiting 0, "RESULT: ALL PASS" and exit code 0, with identical output apart from the timings.

| environment | parallel jobs | wall clock |
|---|---|---|
| pinned (Python 3.12.16) | 16 | 126 s |
| fresh venv from `verify/requirements.txt` (Python 3.12.16) | 16 | 218 s |
| pinned (Python 3.12.16), default | 4 | 486 s |
| Python 3.10.12 with the same package versions, without symengine | 16 | 136 s |

`check_output.txt` is the output of the first run.

## Sources

Problem sources:
- arXiv:2105.12075 (Lehners) = Phys. Rev. D 104, 063527, https://doi.org/10.1103/physrevd.104.063527 (posed)
- arXiv:2503.14639 (Turiaci–Wu), https://arxiv.org/abs/2503.14639
- arXiv:2605.03015, https://arxiv.org/abs/2605.03015

Used in the claimed results:
- arXiv:2007.04872 (Di Tucci–Heller–Lehners), https://arxiv.org/abs/2007.04872
- arXiv:2112.00919 (Fanaras–Vilenkin), https://arxiv.org/abs/2112.00919
- NIST DLMF §9.2, §9.5, https://dlmf.nist.gov/9.2, https://dlmf.nist.gov/9.5

Prior and related work, opened during the preparation of this submission:
- Physics Commons #6428 (X. Bai; accepted as AI-checked): issue thread and pinned `README.md`, `proof.md`, `check_output.txt`
- Halliwell–Louko, Phys. Rev. D 42, 3997 (1990), https://doi.org/10.1103/PhysRevD.42.3997 (abstract only)
- Bousso–Hawking, Pair Creation of Black Holes During Inflation, Phys. Rev. D 54, 6312 (1996), gr-qc/9606052, https://arxiv.org/abs/gr-qc/9606052

Cited in the copied proofs: arXiv:1904.01911, 2203.07421, 2408.02652, 2509.08883, 2607.21704 (https://arxiv.org/abs/<id>).

## Files

- `proof.md`: the primary document. Part I has the statements, status labels, what is not claimed, prior work with an overlap table, and checks. Part II has the proofs, copied verbatim from the run's write-up, with marked omissions.
- `verify/`: the scripts behind the claimed results, the entry point `run.sh`, the test script `check_results.py`, and `requirements.txt`.
- `check_output.txt`: the full output of `bash verify/run.sh -j 16`, run from an empty copy.
- `log.md`: the agent's raw work log, unchanged, under a header note.
- `trace/`: `session.jsonl`, a window of the redacted session record of the main agent in the pc-trace/1 format (109 events, 2026-12-23 23:28:20Z to 2026-12-24 00:13:37Z). In this window the agent accepts the identity of Theorem 1(b), which its own review subagent had found, and first verifies it. It comes with `manifest.json`, `run.json` and a README. The full redacted record is available on request.

## Run details

- Solver: an autonomous run with Claude Code 2.1.357 and Claude Opus 5.6 (effort max), alone.
- UTC start 2026-12-23T09:05:56Z, end 2026-12-24T09:01:26Z; wall clock 23.93 h.
- The run stopped at about 8.5 h (17:34:20 UTC) on an API error. It was resumed in the same session at 17:44:21 UTC, 10 min after the stop (the first event after the resume in the session record).
- API cost: 404 USD (Claude Code's own total).
- Afterwards: a pilot review by a separate Claude session, then restriction of the write-up and an audit by further Claude Code agents (Claude Opus 5.5), supervised by the human. No human has read the proofs.
