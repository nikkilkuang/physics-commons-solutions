# PC-13306: same-sign exterior contacts make the H² g-SQG patch problem locally ill-posed (full solution)

This folder is a submission to Physics Commons problem
[PC-13306](https://openrsi.foundation/openrsi-physics/#commons/p/PC-13306) (local ill-posedness for exterior contacts of
same-sign modified SQG patches). It contains the output of an autonomous AI run (Claude Opus 5.6 in Claude Code), with the
edits listed in `EDITS.md`. This header was written for the submission; below the line "The run's README" follows the run's
own README, with those edits.

## Result

Yes. Let 0<α≤1/6, θ₁θ₂>0, and let z⁰ be any pair of positive simple closed H² curves with disjoint interiors that touch. (a) Norm inflation: there are separated pairs z⁰ₙ→z⁰ in H² whose solutions from Theorem 1.6 of Jeon–Zlatoš satisfy sup_{t≤1/n}‖zₙᵗ‖_Ḣ²>n; so continuous dependence H²→L^∞_tḢ² fails at every touching pair. (b) Non-existence: arbitrarily H²-close to z⁰ there is a touching pair with no H² patch solution (their Definition 1.5) on any [0,T). Explicit example: two touching unit discs, one with bumps at x_k=2^(−2^(k+3)), for all such α, θ. Mechanism: at a gap δ, zooming by δ in space and δ^(2α) in time, an Ḣ² bound forces the linear two-front equation, which has an exponentially unstable band.

**Claim type: full solution.** The question of PC-13306, posed by Jeon and Zlatoš (arXiv:2509.01687, p. 11), asks whether
admitting a same-sign exterior contact causes local ill-posedness of the evolution as two H² patches, through a failure of
local existence, uniqueness or continuous dependence. The answer is yes, for 0 < α ≤ 1/6 and θ₁θ₂ > 0: local existence
fails for a set of touching data that is H²-dense in the set of touching pairs (part (b)), and continuous dependence from H²
data to L^∞\_tḢ² fails at every touching pair (part (a)). The solution notion is Definition 1.5 of arXiv:2509.01687. The
exact statement is the Theorem in section 0 of `solution/solution.md`.

Not claimed (section 7 of `solution/solution.md`): uniqueness; discontinuity in weaker metrics (the Fréchet metric d_F, or
the L²-type quantity of the stability estimate of arXiv:2509.01687); non-existence for each touching pair, or for smooth or
analytic touching data (the data in (b) have unbounded curvature at the contact); solutions defined with the Hausdorff
metric; numerical values of the constants of section 8.

## What the proofs use

- **Part (b)**, which alone answers the question, uses from arXiv:2509.01687 only the definitions and the elementary
  inequality (1.4); it does not use Theorem 1.6 there. It excludes every H² patch solution of Definition 1.5, including
  solutions whose boundaries might cross for t > 0. Equivalently, every patch solution from the datum (Definition 1.5
  without the Ḣ² bound) has infinite Ḣ² norm on every interval [0, δ]: strong ill-posedness in the sense of Kiselev and Luo (arXiv:2306.04193, Theorems 1.2 and 1.4),
  with Definition 1.5 as the solution notion (a sentence added for the submission in section 0).
- **Part (a)** also uses Theorem 1.6 of arXiv:2509.01687 (existence, uniqueness and the blow-up alternative (1.8) for
  separated data), as stated in the preprint; its proof was not re-checked. Without it, the proof still shows that the
  separated pairs have no H² patch solution on [0, 1/n] with Ḣ² norm ≤ n.
- **No numerical value enters either proof.** Section 6 of `solution/solution.md` lists sanity checks;
  `num/check_exponents.py` re-checks, in exact arithmetic, the 31 comparisons of powers of the gap of section 8, which are
  proved by hand in the text.
- **Two proofs**: by compactness (sections 2–4) and with explicit powers of the gap (section 8). The rates of section 8 are
  very weak (for α = 1/6 and bounded curvature, Λ = δ^(−1/360)); they are stated, not claimed as a result of interest.
- The remark that for θ₁θ₂ < 0 neither failure occurs is read off from the proof in arXiv:2509.01687, not re-proved, and
  not used.

## Credit and prior work

- The question, and the heuristic of an instantaneous growth rate n^(2α) at frequency n and gap n⁻², are from Jeon and
  Zlatoš (arXiv:2509.01687, pp. 10–11).
- The linear mechanism, the instability of two flat fronts with strengths of the same sign at wavelengths of the order of
  the gap, is known: Hunter, Shu and Zhang (arXiv:1904.13380, section 4). Its Euler limit is the band 0 < h|ξ| ≲ 0.63923 (h half
  the gap), which they print (p. 24) as the standard result for the Euler equation; `num/check_published_band.py` checks the run's
  linear matrix against their printed thresholds. New, compared with these works, is the nonlinear theorem for H² patches; for the concurrent #16639 see below.

## Another submission on PC-13306

#16639 (another contributor) was posted on 2026-12-31 at 18:00:59 UTC and is in review. In the run's trace (`trace/`), the first complete text with parts (a) and (b) of the Theorem and the key Proposition 2.1 is written at 14:46 UTC (seq 88) and given to two referee subagents at 14:48 UTC (seq 99, 101), which report no gap at 15:14 and 15:22 UTC (seq 245, 295); the claim "full solution" is set at 15:23 UTC (seq 303); the run's searches of the Commons repository for PC-13306 and PC-013306 find no entry (16:37 UTC, seq 551 and 554), and its last request to GitHub is a control query at 16:38 UTC (seq 557); the second proof (Section 8) is read by referee subagents D and E (reports at 17:33 and 18:10 UTC, seq 766 and 831) and enters the text at 18:13 UTC (seq 839); the run ends by itself at 19:20:31 UTC. The run never accessed #16639, and #16639 does not refer to this work. According to its issue text and materials, #16639 proves, for 0 < α ≤ 1/6 and two strengths of the same sign, that there are touching H² patches with a single exterior contact that have no local H² patch solution in the sense of Definition 1.5 of arXiv:2509.01687, the non-existence set being residual in one explicit packet family; its mechanism is the same (gap d, time d^(2α), a uniform curvature bound forces a linear two-interface evolution with an unstable band). This submission proves non-existence arbitrarily H²-close to every touching pair (a dense set; residuality is not claimed), Ḣ² norm inflation, i.e. failure of continuous dependence from H² to L^∞_tḢ², at every touching pair, and gives a second, quantitative proof with explicit powers of the gap and one explicit example (two touching unit discs, one with bumps) for all α ∈ (0, 1/6] and θ₁θ₂ > 0.

## Where an expert should look

Lemma 3.5 (gap control); (3.13c) and part (3) of (8.8), the quadratic far-field term (the run's referee F also names it the
weakest step); the quantifiers of the Claim in section 4.2.

## How this was checked

- The run's referees (`reviews/`, see `reviews/README.md`) are six subagents of the run: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. A, B and C read the first proof (sections 1–4), D and E section 8 (the second proof), and F the complete final text. None found a gap in a proof; the run repaired all their objections. F also re-ran all 33 stored outputs of `num/` from a separate copy (identical apart from timing lines, `scratch_revF/o_compare_all.txt`).
- Our deep review (Claude Opus 5.5, fresh context) found no gap on the critical path. It re-derived by hand the local model and the sign of the velocity, the a-priori bounds (Lemma 3.1), the kinematic equation (Lemmas 3.2–3.3), the gap control (Lemmas 3.4–3.5), the rescaled weak equation (Lemma 3.6) and the passage to the limit, the matrix 𝒜 of Step 6 and its unstable band, and both constructions of section 4; it read section 8 step by step and checked its exponents. With its own mpmath code (no code of the run) it confirmed s²(k*) = θ₁θ₂q(k*)² > 0 for θ = (1,1), (1,5), (1,0.01), (−2,−3) and α = 1/6, 0.1, 0.01, s² < 0 on a grid of 0 < ξ < 8 for θ = (1,−1), and the band edge h|ξ| = 0.680955 at α = 1/6 and 0.639232 as α → 0. It did not check the proof of Theorem 1.6 of arXiv:2509.01687.
- We re-ran 18 of the commands of the run's README (14 checks and 4 short simulations) from an empty copy of the scripts in a fresh virtual environment built from `solution/code/requirements.txt` (Python 3.12, the run's package versions): all 18 outputs equal the stored ones apart from timing lines, 11 of them byte for byte (`check_output.txt`).
- A separate audit agent (Claude Opus 5.5, fresh context) checked the package.

## How to reproduce

Python 3.12 with the pinned versions in `solution/code/requirements.txt` (`pip install -r solution/code/requirements.txt`).
The commands, with wall times on 16 CPUs, are in the section "Reproduction" of the run's README below; run them in `num/` or
in `solution/code/` (the two folders hold the same scripts and outputs). `check_output.txt` is the output of our re-run from an empty copy
of the scripts in a fresh virtual environment: all 18 outputs (14 checks and 4 short simulations of the README's list) are identical to the stored ones apart from timing lines; 11 of them byte for byte, the other 7 differ only in the stored run-time lines (`real`/`user`/`sys` or "wall time"). The longer simulations were not re-run.

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with six fresh-context referee subagents of the same model |
| setting | autonomous, no human input during the run; container with internet access (scholarly sources and PyPI), 24 h budget |
| UTC | 2026-12-31T14:18:13Z to 19:20:31Z (5.0 h); the run ended by itself, without a resume |
| API cost | 93.29 USD, Claude Code's own cumulative total (`total_cost_usd`) in the only result record of the run |
| trace | `trace/`: the redacted session records of the main agent and of its six subagents (pc-trace/1; see `trace/README.md`) |

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | 29,776 | in SHA256SUMS.txt |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 11,114 | 9c6361b72c9fbcd73775ede13fb33281d958d2e245473d0844f624cda149799f |
| `check_output.txt` | output of our re-run of the quick checks | 1 | 3,030 | 38c5ffd84dd81ddc8767ff6d3ce0ed1a224f4cb2dcab5be4d15d26be51eae66b |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 56,593 | – |
| `status.json` | the run's status file (edited) | 1 | 3,812 | da8da5d3dba555121604c03b63db0d455272c3e7345ea40029476def91f2bd09 |
| `task.md` | the problem statement as given to the run (from the public problem page) | 1 | 2,599 | c5bec7f1a8542f113cb120b014cf058435ec2bd043c0e89e84a0050525cd9084 |
| `log.md` | the run's work log, with a header note | 1 | 45,338 | 12da5bfa1c682e72a584c6a968982bab0be3df471aa85311deb0db33de6e0710 |
| `plan.md` | the run's plan with checklist and routes, with a header note | 1 | 9,007 | d3ee930a7edad7721ba70ab985cc90ce4230a7c3556b2c977a95ddb21fe460d0 |
| `notes_M1.md` | definitions and theorem of arXiv:2509.01687 with equation numbers; the heuristic (unchanged) | 1 | 4,072 | 0471a80bd4fed70ac956804c1d9f5ee6cc1694559c8dd258d81dce2251a13ca1 |
| `solution/solution.md` | the main text: statement and two proofs (one sentence added, see EDITS.md) | 1 | 77,377 | 81828097c021376672b03d5ff2e3bd818ffabb879ce80eddda98d1c824087c90 |
| `solution/code/` | copy of the scripts and outputs of num/ (two small edits, see EDITS.md), requirements.txt (new) | 59 | 114,453 | see SHA256SUMS.txt |
| `num/` | the run's scripts and their outputs `out_*.txt` (two small edits, see EDITS.md) | 58 | 114,367 | see SHA256SUMS.txt |
| `reviews/` | reports A-F of the run's referee subagents; README.md (new) | 7 | 91,075 | see SHA256SUMS.txt |
| `drafts/` | the versions that the referees read and the scripts that applied the repairs (paths changed, see EDITS.md) | 41 | 834,509 | see SHA256SUMS.txt |
| `scratch_repro/` | the run's re-runs of its scripts from a clean copy | 111 | 208,083 | see SHA256SUMS.txt |
| `scratch_revA/` | working files of referee A | 12 | 33,524 | see SHA256SUMS.txt |
| `scratch_revB/` | working files of referee B | 26 | 73,415 | see SHA256SUMS.txt |
| `scratch_revC/` | working files of referee C | 66 | 161,613 | see SHA256SUMS.txt |
| `scratch_revD/` | working files of referee D | 12 | 36,350 | see SHA256SUMS.txt |
| `scratch_revE/` | working files of referee E | 35 | 251,340 | see SHA256SUMS.txt |
| `scratch_revF/` | working files of referee F (with its re-run of all outputs) | 113 | 171,262 | see SHA256SUMS.txt |
| `trace/` | redacted session records of the main agent and of the six subagents, pc-trace/1 | 21 | 597,409 | see SHA256SUMS.txt |

Also: `trace/session.jsonl.gz` 82db156c01f903906eb4fdc91cab7bf2ceb89c9fa63df5767c451a45f6c34d17.
In all 571 files, 2.9 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# The run's README

# PC-13306: same-sign exterior contacts of modified SQG patches are locally ill-posed

**Claim type: full solution.** The question of `task.md` (does the same-sign exterior contact cause local ill-posedness?) is answered with yes, by two proofs. They were checked by fresh-context reviewers, subagents of the run of the same model and so not independent (Sections 1–4 by A, B, C; Section 8 by D and E; the complete final text by F); the reports are in `reviews/`. Current state of the claim: `status.json`.

## Result

Framework: H² patch solutions of arXiv:2509.01687 (Jeon-Zlatoš), Definition 1.5. Let 0 < α ≤ 1/6, two patches, θ₁θ₂ > 0. A *touching pair* is a pair of positive
simple closed H² curves with disjoint interiors and touching images. For **every** touching pair z⁰:

- **(a) Norm inflation.** There are pairs z⁰ₙ of curves at positive distance, with disjoint interiors, such that z⁰ₙ → z⁰ in H² and the unique solutions zₙ given by Theorem 1.6 of 2509.01687 satisfy
  sup{‖zₙᵗ‖\_Ḣ² : t ≤ 1/n, t < Tₙ} > n. So the data-to-solution map H² → L^∞\_t Ḣ² is not locally bounded at z⁰, however short the time interval.
- **(b) Non-existence.** Arbitrarily H²-close to z⁰ there is a touching pair with no H² patch solution on [0,T) for any T > 0.

**Explicit form.** A second, direct proof gives explicit powers of the gap (`solution.md`, Section 8): a rate in (a), and an explicit example for (b), namely two touching unit discs, one of them with small bumps at x_k = 2^(−2^(k+3)). The same example works for all α ∈ (0,1/6] and all θ₁θ₂ > 0 (Corollary 8.2). The rate is very weak, see Limitations.

So the answer to the question in `task.md` is **yes**. What fails, and in which topology:

- *Local existence*, for a set of touching data that is H²-dense in the set of touching pairs. This alone answers the question.
- *Continuous dependence in the H² topology*, at every touching datum: H²(𝕋;ℝ²) for the initial contours, L^∞\_t Ḣ² (curvature in L²) for the solution. Continuity in weaker metrics, such as the Fréchet metric, is not addressed.
- *Uniqueness* is not addressed.

The same-sign contact is the cause: for θ₁θ₂ < 0 neither (a) nor (b) occurs, by Theorem 1.6 of 2509.01687 and the a-priori bound in its proof (read off from the proof in 2509.01687, not re-proved). (Continuity of the solution map in the H² topology is not claimed for that case.)

Exact statement and full proof: `solution/solution.md`.

## Open part addressed

The question of `task.md`, posed in 2509.01687: the authors write (p. 11) that θ^λθ^λ' > 0 "should cause ill-posedness if the patches have an external touch"; this is proved here.

## Method

Zoom at a place where the gap is δ, by δ in space and δ^(2α) in time. An a-priori Ḣ² bound makes the rescaled curves converge to a flat strip, and the rescaled curvatures converge to a
bounded solution of the linear two-front equation. For θ₁θ₂ > 0 that equation has exponentially growing modes at wavelength ~ gap; a bump placed in the datum excites them; contradiction.
Part (b) superposes such bumps at a sequence of scales chosen inductively.

The second proof (Section 8) does not pass to a limit. It pairs the rescaled curvatures with a solution of the adjoint linear equation, run backwards in time. This pairing changes only by explicit powers of the gap, although under
an a-priori bound it would have to drop to about half its size or less.

The heuristic of 2509.01687 (frequency n, gap n^(-2)) gives a correct instantaneous growth rate n^(2α). In the linearised dynamics this growth is transient for θ₁ ≠ θ₂ and algebraic in time for θ₁ = θ₂. The
instability used here is at frequency 1/gap. It is exponential and present for all θ₁θ₂ > 0.

## Files

| Path | Content |
|---|---|
| `solution/solution.md` | statement and two proofs (Sections 2–4; Section 8 with explicit powers of the gap) |
| `solution/code/` | copy of the scripts and outputs of `num/` |
| `notes_M1.md` | definitions and theorem of 2509.01687 quoted with equation numbers; the heuristic step by step |
| `plan.md`, `log.md`, `status.json` | plan with checklist, work log, status |
| `reviews/` | fresh-context review reports (the reviewers' own scripts: `scratch_revA/`, `scratch_revB/`, `scratch_revC/`, `scratch_revD/`, `scratch_revE/`, `scratch_revF/`) |
| `drafts/` | the versions that were reviewed (`solution_v0_reviewed.md` by A and B, `solution_v1_reviewed_by_C.md` by C, `section8_v0_reviewed_by_D.md` by D, `solution_v3_reviewed_by_E.md` by E, `solution_v7_given_to_F.md` by F) and the scripts that applied the repairs (`apply_*.py`); `fix_markdown.py`, `check_markdown.py`, `compare_rendered.py`: escapes for Markdown and the check that rendering loses no symbol |
| `num/` | scripts and their outputs (`out_*.txt`) |
| `scratch_repro/` | reruns of all these scripts from a clean copy, with the comparison scripts `rerun_long.py`, `rerun_pairing.py`; three scripts changed later, their current reruns are in `scratch_repro/final/` |
| `src/` | downloaded sources and search results (not included in the submitted materials) |

## Reproduction (Python 3.12, numpy, scipy, sympy, mpmath, numba)

`solution/code/` is a copy of the scripts and outputs in `num/`, placed next to the proof. Wall times were measured on 16 CPUs.

```
cd num
python3 check_sign_kernel.py     # sign of (1.6) against (1.5)                                  -> out_check_sign_kernel.txt
python3 strip.py                 # closed forms, unstable band, authors' regime                 -> out_strip.txt
python3 check_published_band.py  # linear matrix against the unstable bands printed in 1904.13380 (4 s) -> out_check_published_band.txt
python3 strip_rhs_check.py       # linear matrix against the nonlinear right-hand side (15 s)   -> out_strip_rhs_check.txt
python3 heuristic_growth.py      # n^(2 alpha) instantaneous growth (4 s)                       -> out_heuristic_growth.txt
python3 symbolic_checks.py       # algebra of the proof                                         -> out_symbolic_checks.txt
python3 symbolic_checks2.py      # conserved quadratic forms (Section 5)                        -> out_symbolic_checks2.txt
python3 heuristic_regime.py      # linearised flow in the regime of the heuristic               -> out_heuristic_regime.txt
python3 check_L_functional.py    # functional (1.11) as the gap closes (Remark, Section 0)      -> out_check_L_functional.txt

# Section 8
python3 duality_defect.py        # defect of the dual identity as the gap closes, with controls (30 s)   -> out_duality_defect.txt
python3 dual_function.py         # dual function: (8.2), (8.4), conservation (96 s)                      -> out_dual_function.txt
python3 check_explicit_datum.py  # admissibility and (Q1)-(Q3) for the explicit datum, multiprecision (19 s) -> out_check_explicit_datum.txt
python3 lambda_finite_gap.py     # finite-gap error of the drift coefficient                             -> out_lambda_finite_gap.txt
python3 check_exponents.py       # the 31 comparisons of powers of the gap, exact rational arithmetic (1 s) -> out_check_exponents.txt
# pairing along the nonlinear flow: alpha th1 th2 gap b tau_1 threads [node density factor] [time step] [nobase]
python3 pairing_nonlinear.py 0.16666666666666666 1 1 1e-4 0.1 8 5                 # 28 s   (also gap 1e-3)  -> out_pairing_a.txt
python3 pairing_nonlinear.py 0.16666666666666666 1 1 1e-5 0.1 8 8 1 0.2 nobase    # 61 s                    -> out_pairing_b.txt
python3 pairing_nonlinear.py 0.16666666666666666 1 1 1e-5 0.1 8 8 0.5 0.2 nobase  # 16 s   half the nodes  -> out_pairing_d.txt
python3 pairing_nonlinear.py 0.16666666666666666 1 1 1e-6 0.1 8 10 0.5 0.2 nobase # 85 s                -> out_pairing_c.txt

# two_patches.py: alpha th1 th2 gap b tau_max threads [node density factor] [time step]
A=0.16666666666666666
python3 two_patches.py $A 1 1 1e-2 0.1 12 2                 # 4 s    table in solution.md, Section 6
python3 two_patches.py $A 1 1 1e-3 0.1 12 3                 # 8 s
python3 two_patches.py $A 1 1 1e-3 0.1 12 3 2 0.1           # 40 s   refinement
python3 two_patches.py $A 1 1 1e-4 0.1 12 8                 # 16 s
python3 two_patches.py $A 1 1 1e-5 0.1 12 10                # 68 s
python3 two_patches.py $A 1 1 1e-5 0.1 6 10 1 0.1           # 88 s   time step halved at the smallest gap
python3 two_patches.py $A 1 2 1e-4 0.1 8 5                  # 16 s   unequal strengths
python3 two_patches.py $A 1 -1 1e-5 0.1 8 10                # 48 s   opposite signs: bounded up to tau = 8
python3 two_patches.py $A 1 -1 1e-4 0.1 12 5                # 23 s   opposite signs: later growth of the base flow (see solution.md, Section 6)
python3 two_patches.py $A 1 -1 1e-3 0.1 4 2                 # 5 s    the same at gap 1e-3
python3 two_patches.py $A 1 -1 1e-3 0.1 4 3 2 0.1           # 19 s   refinement of this run (not quoted in the text)
python3 two_patches.py 0.1 1 1 1e-4 0.1 12 5                # 23 s   alpha = 0.1
python3 two_patches.py 0.1 1 1 1e-4 0.1 8 2 0.5             # 10 s   half the nodes (not quoted in the text)
python3 two_patches.py 0.1 1 1 1e-5 0.1 8 4 0.5             # 61 s
python3 two_patches.py 0.1 1 1 1e-6 0.1 8 9 0.5             # 155 s
```

## Sources used (all opened)

- J. Jeon, A. Zlatoš, *Well-posedness and finite time singularity for touching g-SQG patches on the plane*, arXiv:2509.01687: framework, Theorem 1.6, heuristic. https://arxiv.org/abs/2509.01687
- J. K. Hunter, J. Shu, Q. Zhang, *Two-front solutions of the SQG equation and its generalizations*, arXiv:1904.13380: linear stability of two flat fronts (Section 4); its printed instability thresholds serve as an external check of the linear matrix. https://arxiv.org/abs/1904.13380

Closest prior results, searched for statements on touching patches and ill-posedness:

- A. Zlatoš, *Local regularity and finite time singularity for the generalized SQG equation on the half-plane*, arXiv:2305.02427. https://arxiv.org/abs/2305.02427
- A. Kiselev, L. Ryzhik, Y. Yao, A. Zlatoš, *Finite time singularity formation for the modified SQG patch equation*, arXiv:1508.07613. https://arxiv.org/abs/1508.07613
- A. Kiselev, X. Luo, *The α-SQG patch problem is illposed in C^{2,β} and W^{2,p}*, arXiv:2306.04193. https://arxiv.org/abs/2306.04193
- J. Jeon, A. Zlatoš, *Well-posedness for low regularity solutions to the g-SQG equation with regular level sets*, arXiv:2512.16128. https://arxiv.org/abs/2512.16128
- S. Chen, Y. Sun, *On SQG patches with H² regularity*, arXiv:2611.31923. https://arxiv.org/abs/2611.31923 (It summarises 2509.01687 as "allowing patches to touch at a point" (p. 4) without the sign condition of Theorem 1.6 there. It has no statement of its own on contacts.)

Other papers that cite 2509.01687. Full text searched for contacts, equal signs, instability and ill-posedness, and the passages that cite 2509.01687 read: they cite it for well-posedness and singularity formation. 2612.35286 (pp. 2-3) adds that its framework allows exterior contact, and names two patches of opposite sign as an example.

- D. Córdoba, Ó. Domínguez, J. Lucas-Manchón, L. Martínez-Zoroa, *Blow-up at finite time for the generalized SQG equations in the Sobolev well-posedness regime*, arXiv:2608.17192. https://arxiv.org/abs/2608.17192
- J. Gómez-Serrano, M. Pasquariello, *Self-similar solutions for the gSQG patch equations*, arXiv:2610.32857. https://arxiv.org/abs/2610.32857
- C. Bai, L. Xue, Z. Xue, *Sharp existence threshold and geometry of graph-type Sadovskii patches for the generalized SQG equation*, arXiv:2612.35286. https://arxiv.org/abs/2612.35286

Other:

- Physics Commons entries #11220 and #661 (entry text only): https://github.com/OpenRSI-Foundation/physics-commons/issues/11220, https://github.com/OpenRSI-Foundation/physics-commons/issues/661

## Relation to earlier work

- 2509.01687 states the expectation (p. 11) and supports it with a heuristic computation of an instantaneous growth rate. It contains no proof and no ill-posedness theorem for same-sign contacts.
- The *linear* instability of two flat fronts is known: 1904.13380, Section 4. New here is the nonlinear statement for H² patches: norm inflation at every touching pair, and non-existence for a dense set of touching data.
- 2509.01687 announces one further paper by the same authors, its reference [21] ("in preparation"). According to p. 3 it is about continuous solutions with regular level sets, not about ill-posedness; 2512.16128 fits this description.
- Four rounds of arXiv searches (the last on 2026-12-31, 16:33 UTC), the citers listed by Semantic Scholar and the full text of the closest papers, including all five known citers of 2509.01687, gave no result on same-sign exterior contacts. The fourth round listed all 146 arXiv papers since August 2025 whose abstract mentions SQG, "quasi-geostrophic", or vortex-patch terms; all titles were read, and the abstracts of the borderline ones. Queries and answers: `log.md`, `src/search/` (not included in the submitted materials).
- Two accepted Physics Commons results on related problems were read on GitHub (the text of the entries; the linked manuscripts were not opened). #11220: contours that are disjoint initially do not collide as long as they stay uniformly analytic. #661: velocity bound and a conditional right-angle law at the contact of a corotating (stationary) Euler vortex pair. Neither is about touching initial data or about the H² problem, so neither implies the result here.
- A search of the same repository (2026-12-31, 16:38 UTC) found no entry for PC-13306 / PC-013306 and none that cites 2509.01687. A control query found #11220, so the search works.
- Added for the submission: none of this builds on another Physics Commons submission. Concurrent: #16639 (another contributor, posted 2026-12-31 at 18:00:59 UTC, in review), found independently. The run never accessed it: its last search of the Commons repository was at 16:38 UTC (above), and it made no request to GitHub after that; the first complete text with (a), (b) and Proposition 2.1 was written at 14:46 UTC and given to referees A and B at 14:48 UTC (`trace/`). #16639 does not refer to this work. According to its issue text and materials, it proves non-existence of local H² patch solutions (Definition 1.5 of 2509.01687) for touching data with a single exterior contact, for a residual set of data in one explicit packet family, by the same linear mechanism (gap d, time d^(2α), a uniform curvature bound forces a linear two-interface evolution with an unstable band). This submission adds non-existence arbitrarily H²-close to every touching pair, Ḣ² norm inflation (failure of continuous dependence H² → L^∞\_t Ḣ²) at every touching pair, and a second, quantitative proof with an explicit example (Section 8 of `solution/solution.md`).
- OpenAlex (checked for the submission on 2026-12-31) lists the same five citers of 2509.01687.

## Limitations

- (a) uses Theorem 1.6 of the preprint 2509.01687 (existence, uniqueness, blow-up alternative for separated data) as stated there; its proof was not re-checked. Without it, the proof of (a) still shows that the pairs z⁰ₙ → z⁰ have no H² patch solution on [0,1/n] with Ḣ² norm ≤ n. (b) does not depend on Theorem 1.6.
- (a) concerns the Ḣ² norm. Discontinuity in weaker metrics (d_F, or the L²-type quantity in which 2509.01687 states its stability estimate) is not shown.
- (b) gives non-existence for a dense set of touching pairs, not for each one. Whether some same-sign touching pair has an H² patch solution is not known; uniqueness for such pairs is not discussed.
- (b) is about solutions in the sense of Definition 1.5 (Fréchet metric). Solutions defined with the Hausdorff metric, solutions with unbounded Ḣ² norm and weaker solutions are not excluded.
- The exponents in Section 8 are explicit but not optimised, and its constants C_\*, ε_\* are not computed. The explicit rate is very weak: for α = 1/6 and bounded curvature the Ḣ² norm is shown to exceed Λ = δ^(−1/360), so Λ = 2 needs δ = 2^(−360). The scales in the explicit example are extremely small: for α = 1/6 (and ε₂ = 1/4) the condition of Corollary 8.2(b) first holds at x₈ = 2^(−2048). The data in (b) are H² but have unbounded curvature at the contact point. Nothing is claimed for smoother data.
- Interior touches of patches with opposite signs are not treated.
- The numerical experiments are sanity checks only.
