# PC-1680-v2 · Asymptotically flat five-dimensional vacuum black holes whose continuous isometry group is exactly ℝ×U(1)

**Claim type: full solution** of PC-1680, in the direction "prove": regular, stationary, asymptotically flat vacuum black holes in D = 5 with continuous isometry group exactly ℝ×U(1) exist. The case N = 4096 is computer-assisted. This submission builds on our accepted partial result #8655, whose materials are in `../PC-1680/` and are unchanged.

## Result

The solutions branch off doubly spinning Pomeransky–Sen'kov black rings with Ω_ψ = 2Ω_φ, close to extremality (t ≈ 0.9457). The branch point is a stationary zero mode with characters e^{±iN(2φ−ψ)}.

Each solution has these properties:
- it is Ricci-flat and asymptotically flat, with positive mass;
- its domain of outer communications is globally hyperbolic;
- it has a bifurcate Killing horizon with S¹×S² sections and surface gravity 1;
- its only Killing fields are the combinations of ∂_t and ∂_φ + 2∂_ψ.

The amplitudes are small and are not quantified. The exact statement is the Main Theorem in `proof.md` §I.1, which repeats Section A of Part II.

**Range of N.** #8655 claimed linear zero modes for every N ≥ 4096, conditionally. This submission proves the nonlinear result for N = 4096 and for every N ≥ N₀, where N₀ is not effective; nothing is claimed for 4096 < N < N₀.

## Proof map for a human referee

`proof.md` has two parts. Part I is our framing: the statement, the status of each step, what is not claimed, related work and how it was checked. Part II is the run's write-up, verbatim except for nine editorial edits listed at its head. Section, theorem and equation numbers below are those of Part II; "l." is a line of `proof.md`.

**Critical path.** The proof of the Main Theorem (Part II, end of Section A, l. 219) reduces everything to hypothesis (H_N) of §3.1 (l. 748), a statement about the linear operators at one fixed N.
1. **Seeds** (Part 0, from l. 337): exact algebra for the facts (S1)–(S4). The null contact (S5)(a), which defines t_*, is proved in §5.8 (l. 1128) by ball arithmetic, in two ways.
2. **Linear theory with only T and Z Killing** (Part 1): the elliptic extension on the filled manifold (Theorem 1.3, l. 451); the Gårding inequality, index 0 and regularity (Proposition 1.5, Theorems 1.6–1.7, l. 487).
3. **(H_N), large N**: Theorem 1.8 (l. 534), Corollary 1.9 and Proposition 3.1 (l. 757).
   **(H_N), N = 4096**: Theorem 5.1 (l. 954). It follows from the inequalities (C1)–(C8), which are proved in ball arithmetic by two independent programs; the analytic inputs are Lemma 5.2 (l. 970) and Proposition 5.3.
4. **Harmonic j = 0** (Part 2, Theorem 2.1, l. 612): a linearized Mazur identity (Lemma 2.4) and the determinant (2.9) on the Chen–Hong–Teo family (Lemma 2.5, l. 716).
5. **Nonlinear step** (Part 3): the augmented equation and the intermediate value theorem in t (§3.3, l. 779), and the removal of the gauge vector (Proposition 3.5, l. 810).
6. **Geometry** (Part 4):
   - asymptotic flatness (Proposition 4.1);
   - analyticity and the horizon (Lemma 4.2, Propositions 4.3, 4.4, l. 848);
   - the count of Killing fields (Theorem 4.7, l. 917): a third Killing field would make the zero mode pure gauge.

**Where to start.** The run suggested Theorem 1.3, which is one page: if it is right, the rest of the Fredholm theory (Proposition 1.5, Theorems 1.6 and 1.7) is standard. Our deep review found no error. It names four places where the argument is short compared with what it carries:
- **(a)** the boundary flux at the horizon in the proof of Lemma 5.2, paragraph "Integration by parts" (l. 977);
- **(b)** the corner circles in Part 2:
  - the bounds on the gauge field V there (Lemma 2.4, Step 1, l. 682);
  - the boundedness of S (Step 4, l. 708);
  - the removal of the corner circles in the weak form ("End of the proof of Theorem 2.1", l. 731);
- **(c)** the horizon regularity of the limit covector ŵ in the proof of Theorem 4.7 (l. 929);
- **(d)** N₀ is not effective (Theorem 1.8). For explicit N only N = 4096 is covered.

`proof.md` §I.2 gives the status of every step: proved, computer-assisted proof, exact algebra, or not used.

## How to check it

    bash verify/run.sh

It needs Python 3.12 with `verify/requirements.txt` (python-flint 0.9.0, numpy 2.2.6, sympy 1.14.0, mpmath 1.3.0). It took about 6 minutes on 8 cores, and its output is `check_output.txt`. It runs the run's programs, unchanged, in two steps:
1. `verify/run_all.py`: 23 programs, each of which stops with an error if an assertion fails:
   - exact algebra on the seeds, on the Chen–Hong–Teo family and on the sigma model (`verify/verify/`);
   - point checks against the raw metric and the second proof of (S5)(a) (`verify/arb/`);
   - the Arb certificates for N = 4096, `verify/arb/certify_4096.py`, which prints every certified bound.
2. `verify/second_code/run_all.sh`: the second program for (C1)–(C8). It has 37 runs: 9 tests, 11 certificates, 7 negative controls that must fail, 6 runs with other precisions and subdivisions, and 4 floating-point explorations.

Then `run.sh` prints all logs. It exits with status 0 only if every run ends as expected. We ran it from an empty copy of this folder twice: in a pinned Python 3.12.16 environment and in a fresh virtual environment built from `verify/requirements.txt`. Both runs ended as expected, in 374 s and 370 s. Their logs agree with the run's own logs apart from timings, the random sample points of `arb/check_residual_point.py`, and messages about cache files that an empty copy builds first.

`verify/FILES.md` is the run's guide to these programs. Part II, §5.8 and Section E, describe what each one proves.

## Sources

`proof.md` §I.6 lists every source with what was read. The main ones:
- Reall, arXiv:hep-th/0211290, §2.1 (the conjecture);
- Pomeransky–Sen'kov, arXiv:hep-th/0612005 (the metric);
- Chen–Hong–Teo, arXiv:1108.1849, and Hollands–Yazadjiev, arXiv:0707.2775 (Part 2);
- Adam–Kitchen–Wiseman, arXiv:1105.6347, and Witten, arXiv:2111.06514 (Part 1);
- Durkee, arXiv:0812.0235 (Part 6);
- the problem's sources: arXiv:2206.11782, 0912.2352 and 1205.6112.

## Run details

- **The solver.** Claude Opus 5.6 in Claude Code 2.1.358, effort max, worked alone in a container. It ran from 2026-12-27T01:51:36Z to 10:38:04Z, which is 8.8 h of a 72 h budget. It started from the #8655 package, the site checker's report and our review of #8655. The coordinator stopped it when the work was finished, so there is no final answer turn. The API cost was about USD 269, from the final cost record of the Claude Code session.
- **Its reviewers.** The run launched 13 subagents of the same model, each with a fresh context. Eleven reviewed parts of the text or the changes, and one more wrote the second program for (C1)–(C8). Their 12 reports are in `reviews/`, and `reviews/README.md` lists them. The last subagent was started at 10:37:30Z, less than a minute before the run was stopped, and wrote no report.
- **Our deep review.** A separate review by Claude Opus 5.5 in Claude Code found no error (`proof.md` §I.5).
- **This package.** Claude Code agents (Claude Opus 5.5), supervised by the human, prepared it. A separate agent (Claude Opus 5.5, fresh context) then audited it: it re-ran `verify/run.sh` in both environments, checked Part II against the run's file by its own script, read the main Arb programs for rigor and the key steps of Parts 1–5, and checked the citations and the trace. It found no mathematical error (`proof.md` §I.5).
- **The trajectory.** `trace/` is the redacted session record of the main agent of the run. `../PC-1680/trace/` is the trace of the earlier run behind #8655, the first part of the history.

## What is in this folder

| Path | Content |
|---|---|
| `proof.md` | Part I (our framing) and Part II (the run's write-up, verbatim except for nine listed editorial edits) |
| `verify/` | the run's programs, unchanged: `verify/` (exact algebra), `arb/` (ball arithmetic for (S5)(a) and N = 4096), `second_code/` (the second program), `run_all.py`; also `FILES.md` (the run's guide), `run.sh` and `requirements.txt` |
| `check_output.txt` | the output of `bash verify/run.sh`, from an empty copy |
| `log.md` | the run's work log, unchanged, under a short header note |
| `reviews/` | the 12 reports of the run's reviewer subagents, unchanged, with a `README.md` |
| `trace/` | the redacted session record of the run's main agent (pc-trace/1), with `README.md`, `run.json`, `manifest.json` and `trace_filter.py` |

Not included: the run's part files and `make_solution.py` (Part II is their assembly), `plan.md`, `status.json`, `sources/`, `tools/`, `scratch/`, and the caches and output folders of the programs, which `run.sh` rebuilds.
