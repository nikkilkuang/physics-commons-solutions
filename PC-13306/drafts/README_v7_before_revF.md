# PC-13306: same-sign exterior contacts of modified SQG patches are locally ill-posed

**Claim type: full solution.** The question of `task.md` (does the same-sign exterior contact cause local ill-posedness?) is answered with yes, by two proofs. They were checked by fresh-context reviewers (Sections 1–4 by A, B, C; Section 8 by D and E); the reports are in `reviews/`. Current state of the claim: `status.json`.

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

The same-sign contact is the cause: for θ₁θ₂ < 0 neither (a) nor (b) occurs, by Theorem 1.6 of 2509.01687 and the a-priori bound in its proof. (Continuity of the solution map in the H² topology is not claimed for that case.)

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
| `reviews/` | fresh-context review reports (the reviewers' own scripts: `scratch_revA/`, `scratch_revB/`, `scratch_revC/`, `scratch_revD/`, `scratch_revE/`) |
| `drafts/` | the versions that were reviewed (`solution_v0_reviewed.md` by A and B, `solution_v1_reviewed_by_C.md` by C, `section8_v0_reviewed_by_D.md` by D, `solution_v3_reviewed_by_E.md` by E) and the scripts that applied the repairs (`apply_*.py`); `fix_markdown.py`, `check_markdown.py`, `compare_rendered.py`: escapes for Markdown and the check that rendering loses no symbol |
| `num/` | scripts and their outputs (`out_*.txt`) |
| `scratch_repro/` | reruns of all these scripts from a clean copy, with the comparison scripts `rerun_long.py`, `rerun_pairing.py` |
| `src/` | downloaded sources and search results |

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
python3 two_patches.py 0.1 1 1 1e-4 0.1 12 5                # 23 s   alpha = 0.1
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
- Four rounds of arXiv searches (the last on 2026-12-31, 16:33 UTC), the citers listed by Semantic Scholar and the full text of the closest papers, including all five known citers of 2509.01687, gave no result on same-sign exterior contacts. The fourth round listed all 146 arXiv papers since August 2025 whose abstract mentions SQG, "quasi-geostrophic", or vortex-patch terms; all titles were read, and the abstracts of the borderline ones. Queries and answers: `log.md`, `src/search/`.
- Two accepted Physics Commons results named in the instructions for this run were read on GitHub (the text of the entries; the linked manuscripts were not opened). #11220: contours that are disjoint initially do not collide as long as they stay uniformly analytic. #661: velocity bound and a conditional right-angle law at the contact of a corotating (stationary) Euler vortex pair. Neither is about touching initial data or about the H² problem, so neither implies the result here.
- A search of the same repository (2026-12-31, 16:38 UTC) found no entry for PC-13306 / PC-013306 and none that cites 2509.01687. A control query found #11220, so the search works.
- Not consulted, because they are not on the list of sources allowed in this run: OpenAlex and the Physics Commons website.

## Limitations

- (a) uses Theorem 1.6 of the preprint 2509.01687 (existence, uniqueness, blow-up alternative for separated data) as stated there; its proof was not re-checked. Without it, the proof of (a) still shows that the pairs z⁰ₙ → z⁰ have no H² patch solution on [0,1/n] with Ḣ² norm ≤ n. (b) does not depend on Theorem 1.6.
- (a) concerns the Ḣ² norm. Discontinuity in weaker metrics (d_F, or the L²-type quantity in which 2509.01687 states its stability estimate) is not shown.
- (b) gives non-existence for a dense set of touching pairs, not for each one. Whether some same-sign touching pair has an H² patch solution is not known; uniqueness for such pairs is not discussed.
- (b) is about solutions in the sense of Definition 1.5 (Fréchet metric). Solutions defined with the Hausdorff metric, solutions with unbounded Ḣ² norm and weaker solutions are not excluded.
- The exponents in Section 8 are explicit but not optimised, and its constants C_\*, ε_\* are not computed. The explicit rate is very weak: for α = 1/6 and bounded curvature the Ḣ² norm is shown to exceed Λ = δ^(−1/360), so Λ = 2 needs δ = 2^(−360). The scales in the explicit example are extremely small: for α = 1/6 (and ε₂ = 1/4) the condition of Corollary 8.2(b) first holds at x₈ = 2^(−2048). The data in (b) are H² but have unbounded curvature at the contact point. Nothing is claimed for smoother data.
- Interior touches of patches with opposite signs are not treated.
- The numerical experiments are sanity checks only.
