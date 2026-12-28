# PC-19 · n = 3: obstructions to a non-LCF static near-horizon geometry with λ > 0 on S³, and a compactness theorem for deep tips (no new solution)

**Claim type: partial result.** The proofs are AI-generated and were checked only by AI agents. No human has read them.

**This does not answer the registered question.** A non-LCF solution on S³ is neither constructed nor excluded, and no candidate was found numerically. The registered Lean statement is not addressed. What is proved are obstructions to particular ways of constructing one, and a compactness theorem. Corollary 3 is conditional.

## Result

Setting: S³ with a metric g, u > 0 and λ > 0 such that u(Ric − λg) = m Hess u, for real m > 1. m = 2 is the static near-horizon equation, with X = −2∇log u. LCF means locally conformally flat. The LCF solutions on S³ are the rotationally symmetric ones (He–Petersen–Wylie, Theorem 1.5); at m = 2 they are the round sphere and Böhm's sequence (#8960, Theorem A, computer-assisted). The exact statements are in `proof.md`, Part I, I.1.
1. **The LCF solutions are uniformly isolated** (Theorem 1, Corollaries 1 and 2; 1 < m ≤ 3; no symmetry). Every solution close to an LCF solution is LCF, also when m and λ vary, so no non-LCF solution branches off or is reached by continuation in m ∈ (1,3]. In a C^{2,α} distance taken at the scale of u, the size ε(m,α) of the neighbourhood does not depend on λ or on the solution.
2. **LCF pieces glue only to LCF solutions** (Theorem 3; every real m > 1). A solution that is close, at every point and at the scale of u, to a cone, a sine-cone or a bowl is LCF.
3. **Circle action with a fixed point** (Theorem 2, Proposition 8; m = 2). A non-LCF solution has a critical circle of u off the axis, a strict local extremum if sup κ > −1. With λ = 4 and μ = 1 its volume is at least a universal v₀ > 0.
4. **Deep tips** (Theorem 7, Corollary 3; m = 2, λ = 4, μ = 1). Take non-LCF solutions with volume ≥ v > 0 and min u → 0. A subsequence converges to a compact space that is a smooth solution away from finitely many conical points. Its regular part is non-LCF, or there is a complete non-LCF solution with λ = 0 and one conical end. With circle actions the first case holds, and the limit has a critical circle off the axis; this uses an equivariant asymptotic chart that is only sketched (§3.8, Step 7). **Corollary 3 is conditional:** *if* no such limit with a circle action exists, then min u is bounded below on the non-LCF solutions with a circle action and volume ≥ v. By Proposition 8, the volume condition can be dropped for circle actions with a fixed point.
5. **λ = 0 pieces with circle symmetry are bowls** (Theorem 5; m = 2). A complete solution with λ = 0, a nontrivial circle action and finitely many ends, all equivariantly C²-asymptotic to the cone, is the bowl.

Remarks, not headline results: Proposition 4 (a λ = 0 piece with conical points and conical ends is the cone; routine), Proposition 6 (a singular circle is not a limit of smooth solutions; it also follows from Cheeger–Naber), Lemma 4 (|du|² + λu²/4 ≤ 1 and |Rm| ≤ C₀/u², the tool for Theorem 7).

**Conditions.** Circle symmetry is assumed in Theorem 2, Theorem 5, Proposition 8 and the circle case of Theorem 7 (hence Corollary 3); Theorem 2 and Proposition 8 need a fixed point. Theorem 5 is only for λ = 0. Theorem 1 and Corollaries 1–2 need 1 < m ≤ 3. The constants ε, δ, C₀, v₀ are not explicit; by measurements reported in §2.8, Theorem 3 applies only to extremely small tips. Theorem 7 relies on theorems of Cheeger–Naber and Cheeger–Jiang–Naber.

**Not excluded** (`proof.md`, Part I, top): solutions far from LCF pieces; gluing with a further non-LCF piece (λ > 0 with conical points, or λ = 0 without circle symmetry); closed circle-symmetric solutions with λ > 0.

## Proof map

Lines refer to `proof.md`. Parts II and III are the run's write-up; Part I, I.2 (line 112) gives the dependencies.

| statement | status | hypotheses | proof |
|---|---|---|---|
| Theorem 1, Corollary 1 | proved; exact algebra | 1 < m ≤ 3, λ > 0, m and λ vary | §2.1–2.5, from line 320 |
| Theorem 3 | proved; long; exact algebra for the models | m > 1, close to a model at every point; δ not explicit | §2.6–2.7, lines 443, 474 |
| Corollary 2 | proved, from Theorems 1 and 3 | 1 < m ≤ 3 | §2.8, line 578 |
| Proposition 4 (remark) | proved | λ = 0 | §2.9, line 605 |
| Theorem 2 | proved; parts 0–1 standard; exact algebra | m = 2, circle action with a fixed point | §3.1–3.5, from line 626 |
| Theorem 5 | proved; key identity (3.10) by exact algebra, checked twice | m = 2, λ = 0, complete, circle action, conical ends | §3.6, line 725 |
| Lemma 4, Proposition 6 (remark) | proved | m = 2, μ = 1 | §3.7, line 797 |
| Theorem 7 | proved, relying on [CN], [CJN]; one step of the circle case sketched | m = 2, λ = 4, μ = 1, volume ≥ v | §3.8, line 820 |
| Corollary 3 | conditional | as Theorem 7, with circle action | line 894 |
| Proposition 8 | proved | m = 2, λ = 4, μ = 1, circle action with a fixed point | §3.9, line 899 |
| R1, R3, R4, R16 | numerical evidence, floating point | auxiliary coupling M; M = 4 is the static equation | Part III, line 949 |

**Where a referee should start** (Part I, I.3, line 135): Claims B and C and the gauge of Theorem 3 (§2.7); Steps 3–7 of Theorem 7, in particular the equivariant asymptotic chart of Step 7, which is only sketched (§3.8); Step 3 of Proposition 8 (§3.9).

## How to check it

- **The proof.** Read `proof.md`. Part I gives the exact statements, the status of each step, the points for expert checking, what is not claimed, related work and how this was checked. Parts II and III are the run's `solution.md`, verbatim except for 15 editorial edits listed at the head of Part II: theorem numbers for the cited results of [CN] and [CJN], one sentence on sources, paths, and cuts in the numerical Section 4.
- **The programs.** Run `bash verify/run.sh > check_output.txt`. It needs Python 3.12 with `verify/requirements.txt` and takes about 8 minutes on x86-64 Linux (4 processes in step 1). It runs, from `verify/code/`, the run's programs, unchanged except for the container paths:
  - the 13 exact computer-algebra checks behind the proofs (`run_checks.sh`; every residual must be exactly 0);
  - a separate check of identity (3.10) of Theorem 5, written by our deep review (`verify/review/indep_3_10.py`);
  - the floating-point tests that Part II quotes, and the commands behind the tables of Part III that are kept (R1, R3, R4, R16), from the stored data in `verify/data/`.

  `bash verify/run.sh full` also recomputes the first row of the R3 table and the R4 table (about 55 minutes more; q = 6 at the finer levels 1 and 2, as in the run). The exit status is 0 only if every command ends as expected. `check_output.txt` is the output of the default run from an empty copy.
- **The run.** `log.md` is the run's work log, unchanged, with a header note. `reviews/` holds the 15 reports of the run's reviewer subagents, with a README. `trace/` holds the redacted session record of the run's main agent (pc-trace/1, 2,113 events, gzipped).

## New relative to #8960

#8960 (ours, accepted) classified the closed LCF solutions in all dimensions (computer-assisted) and argued non-LCF solutions for n ≥ 4. It claimed nothing about a non-LCF solution on S³, nor any three-dimensional obstruction result. Its materials are in `../PC-19/`.
- The proofs here do not use #8960's certificates. LCF implies rotationally symmetric is taken from He–Petersen–Wylie, Theorem 1.5.
- One numerical test, R2 (not included in Part III; it is in `log.md`), starts from #8960's non-LCF solution on S⁴.
- The run's own comparison (Part II, end of §1): #8960's log contains a version of Theorem 1 at m = 2 (m and λ fixed), the form of the metric in Theorem 2, part 0, and the curvature κ. It also states a curvature bound like Lemma 4's, without a proof in the package. It traces the family with one tip per wedge of R3 (maximum 2.0670 there).
- We add: #8960's log also records further unchecked intermediate claims of that run, which #8960 did not claim and for which no proof was published, and which are close to several statements here. They include: every circle action has a fixed circle (this would make the fixed-point hypothesis automatic; not used here); the volume identity (3.19) and a bound against collapse under a curvature bound (compare Proposition 8); a lower volume bound for all closed three-dimensional solutions; a singular-limit argument close to Steps 2–4 and 6 of Theorem 7; the curvature equation (3.3) and the equation of Lemma 3(a); and a uniform positive lower bound for the integrated Cotton–York tensor of closed non-LCF solutions (compare Corollary 2). `proof.md`, Part I, I.5, lists the entries with their time stamps.
- New here as written proofs: Theorems 1 (all real m in (1,3], m and λ varying), 3, 5 and 7, Corollaries 1–3, Propositions 4, 6 and 8, Theorem 2, parts 2–4, and Lemma 4. #8960 claimed none of them; for the related claims in its log, see the item above.

## Sources

Opened by the run or by us; each is cited in `proof.md` for what was read (Part I, I.5).
- Problem source: E. Bahuaud, S. Gunasekaran, H. K. Kunduri, E. Woolgar, Theorem 1.2. https://arxiv.org/abs/2208.02962
- The reduction to rotational symmetry, used in the proofs: C. He, P. Petersen, W. Wylie, Prop. 2.1, 2.8, Theorems 1.5, 7.9, Remark 1.6. https://arxiv.org/abs/1010.5488
- Used in Theorem 7: J. Cheeger, A. Naber, Theorem 1.4, §2.1, §2.2 (Definition 2.9, Theorem 2.11), https://arxiv.org/abs/1406.6534; J. Cheeger, W. Jiang, A. Naber, §4.1 (Theorems 4.1, 4.2), https://arxiv.org/abs/1805.07988
- Böhm's solutions (only named; not used in a proof): He–Petersen–Wylie, Example 4, cites C. Böhm, Invent. Math. 134 (1998) 145–176, https://doi.org/10.1007/s002220050261 (the article was not opened; the DOI was checked)
- Related work: G. Catino, C. Mantegazza, L. Mazzieri, M. Rimoldi, https://arxiv.org/abs/1010.1418; J. Kim, J. Shin, https://arxiv.org/abs/1712.03789; M. Ranieri, E. Ribeiro, https://arxiv.org/abs/1605.05592; H. Baltazar, M. Matos Neto, https://arxiv.org/abs/1709.07280 (abstracts); J. Lucietti, Gen. Rel. Grav. 58 (2026) 79, https://doi.org/10.1007/s10714-026-03584-5
- Related, read by the run (Part III, §5): Gursky–Viaclovsky https://arxiv.org/abs/1105.4648, Kröncke https://arxiv.org/abs/2011.03533, Gibbons–Hartnoll–Pope https://arxiv.org/abs/hep-th/0208031, Ozuch https://arxiv.org/abs/1909.12957 and https://arxiv.org/abs/1909.12960 (abstracts), and the abstracts listed there
- Physics Commons #8960

## Run details

- Solver: Claude Opus 5.6, effort max, in Claude Code 2.1.358, alone in a container, with a 12 h budget. There was no human input during the run.
- Time: 2026-12-27T01:52:36Z to 13:48:38Z (11.9 h wall clock). The run ended normally.
- Cost: about $186 of API usage, Claude Code's own total for the session.
- The run launched 15 fresh-context reviewer subagents of the same model.
- Afterwards, Claude Code agents (Claude Opus 5.5) did the following, supervised by the human:
  - a deep review with independent re-checks;
  - the packaging of the materials;
  - an audit.

## Contents

- `proof.md`: Part I (written for this submission), Parts II and III (the run's write-up).
- `check_output.txt`: the output of `bash verify/run.sh` from an empty copy.
- `verify/`: `run.sh`, `requirements.txt`; `code/` (the run's 13 exact checks, `run_checks.sh`, and the programs needed for the other commands, 46 Python programs in all); `data/` (the stored states and tables that `run.sh` reads); `review/indep_3_10.py` (our deep review's check of (3.10)).
- `log.md`: the run's work log, with a header note.
- `reviews/`: the 15 reports of the run's reviewer subagents, with a README.
- `trace/`: the trace of the run's main agent, with a README, `manifest.json`, `run.json` and the selection script `trace_filter.py`.
