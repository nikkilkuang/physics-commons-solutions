# PC-13306: same-sign exterior contacts of modified SQG patches are locally ill-posed

**Claim type: full solution** of the first alternative of the target (local ill-posedness). The proof was checked by fresh-context reviewers; their reports are in `reviews/`. Current state of the claim: `status.json`.

## Result

Framework: H² patch solutions of arXiv:2509.01687 (Jeon-Zlatoš), Definition 1.5. Let 0 < α ≤ 1/6, two patches, θ₁θ₂ > 0. A *touching pair* is a pair of positive
simple closed H² curves with disjoint interiors and touching images. For **every** touching pair z⁰:

- **(a) Norm inflation.** There are pairs z⁰ₙ of curves at positive distance, with disjoint interiors, such that z⁰ₙ → z⁰ in H² and the unique solutions zₙ given by Theorem 1.6 of 2509.01687 satisfy
  sup{‖zₙᵗ‖_Ḣ² : t ≤ 1/n, t < Tₙ} > n. So the data-to-solution map H² → L^∞_t Ḣ² is not locally bounded at z⁰, however short the time interval.
- **(b) Non-existence.** Arbitrarily H²-close to z⁰ there is a touching pair with no H² patch solution on [0,T) for any T > 0.

So the answer to the question in `task.md` is **yes**. What fails, and in which topology:

- *Local existence*, for a set of touching data that is H²-dense in the set of touching pairs. This alone answers the question.
- *Continuous dependence in the H² topology*, at every touching datum: H²(𝕋;ℝ²) for the initial contours, L^∞_t Ḣ² (curvature in L²) for the solution. Continuity in weaker metrics, such as the Fréchet metric, is not addressed.
- *Uniqueness* is not addressed.

The same-sign contact is the cause: for θ₁θ₂ < 0 neither failure occurs, by Theorem 1.6 of 2509.01687 and the a-priori bound in its proof.

Exact statement and full proof: `solution/solution.md`.

## Open part addressed

The first alternative of the target: the authors of 2509.01687 write (p. 11) that θ^λθ^λ' > 0 "should cause ill-posedness if the patches have an external touch"; this is proved here.

## Method

Zoom at a place where the gap is δ, by δ in space and δ^(2α) in time. An a-priori Ḣ² bound makes the rescaled curves converge to a flat strip, and the rescaled curvatures converge to a
bounded solution of the linear two-front equation. For θ₁θ₂ > 0 that equation has exponentially growing modes at wavelength ~ gap; a bump placed in the datum excites them; contradiction.
Part (b) superposes such bumps at a sequence of scales chosen inductively.

The heuristic of 2509.01687 (frequency n, gap n^(-2)) gives a correct instantaneous growth rate n^(2α). In the linearised dynamics this growth is transient for θ₁ ≠ θ₂ and algebraic in time for θ₁ = θ₂. The
instability used here is at frequency 1/gap. It is exponential and present for all θ₁θ₂ > 0.

## Files

| Path | Content |
|---|---|
| `solution/solution.md` | statement and proof |
| `solution/code/` | copy of the scripts and outputs of `num/` |
| `notes_M1.md` | definitions and theorem of 2509.01687 quoted with equation numbers; the heuristic step by step |
| `plan.md`, `log.md`, `status.json` | plan with checklist, work log, status |
| `reviews/` | fresh-context review reports (the reviewers' own scripts: `scratch_revA/`, `scratch_revB/`) |
| `drafts/` | the version that was reviewed first (`solution_v0_reviewed.md`) and the scripts that applied the repairs (`apply_*.py`) |
| `num/` | scripts and their outputs (`out_*.txt`) |
| `src/` | downloaded sources and search results |

## Reproduction (Python 3.12, numpy, scipy, sympy, mpmath, numba)

`solution/code/` is a copy of the scripts and outputs in `num/`, placed next to the proof. Wall times were measured on 16 CPUs.

```
cd num
python3 check_sign_kernel.py     # sign of (1.6) against (1.5)                                  -> out_check_sign_kernel.txt
python3 strip.py                 # closed forms, unstable band, authors' regime                 -> out_strip.txt
python3 strip_rhs_check.py       # linear matrix against the nonlinear right-hand side (15 s)   -> out_strip_rhs_check.txt
python3 heuristic_growth.py      # n^(2 alpha) instantaneous growth (4 s)                       -> out_heuristic_growth.txt
python3 symbolic_checks.py       # algebra of the proof                                         -> out_symbolic_checks.txt
python3 symbolic_checks2.py      # conserved quadratic forms (Section 5)                        -> out_symbolic_checks2.txt
python3 heuristic_regime.py      # linearised flow in the regime of the heuristic               -> out_heuristic_regime.txt
python3 check_L_functional.py    # functional (1.11) as the gap closes (Remark, Section 0)      -> out_check_L_functional.txt

# two_patches.py: alpha th1 th2 gap b tau_max threads [node density factor] [time step]
A=0.16666666666666666
python3 two_patches.py $A 1 1 1e-2 0.1 12 2                 # 4 s    table in solution.md, Section 6
python3 two_patches.py $A 1 1 1e-3 0.1 12 3                 # 8 s
python3 two_patches.py $A 1 1 1e-3 0.1 12 3 2 0.1           # 40 s   refinement
python3 two_patches.py $A 1 1 1e-4 0.1 12 8                 # 16 s
python3 two_patches.py $A 1 1 1e-5 0.1 12 10                # 68 s
python3 two_patches.py $A 1 1 1e-5 0.1 6 10 1 0.1           # 88 s   time step halved at the smallest gap
python3 two_patches.py $A 1 2 1e-4 0.1 8 5                  # 16 s   unequal strengths
python3 two_patches.py $A 1 -1 1e-5 0.1 8 10                # 48 s   opposite signs: no growth
python3 two_patches.py 0.1 1 1 1e-5 0.1 8 4 0.5             # 61 s   alpha = 0.1
python3 two_patches.py 0.1 1 1 1e-6 0.1 8 9 0.5             # 155 s
```

## Sources used (all opened)

- arXiv:2509.01687, J. Jeon, A. Zlatoš: framework, Theorem 1.6, heuristic. https://arxiv.org/abs/2509.01687
- arXiv:1904.13380, J. K. Hunter, J. Shu, Q. Zhang: linear stability of two flat fronts (Section 4). https://arxiv.org/abs/1904.13380
- arXiv:2305.02427, arXiv:1508.07613, arXiv:2306.04193, arXiv:2512.16128, arXiv:2611.31923: closest prior results, searched for statements on touching patches and ill-posedness.
- arXiv:2608.17192, arXiv:2610.32857, arXiv:2612.35286: abstracts only.

## Relation to earlier work

- 2509.01687 states the expectation (p. 11) and supports it with a heuristic computation of an instantaneous growth rate. It contains no proof and no ill-posedness statement for same-sign contacts.
- The *linear* instability of two flat fronts is known: 1904.13380, Section 4. New here is the nonlinear statement for H² patches: norm inflation at every touching pair, and non-existence for a dense set of touching data.
- Three rounds of arXiv searches (the last on 2026-12-31, 15:04 UTC), the citers listed by Semantic Scholar and the full text of the closest papers gave no result on same-sign exterior contacts. Queries and answers: `log.md`, `src/search/`.
- Not consulted, because they are not on the list of sources allowed in this run: OpenAlex and the Physics Commons site. The instructions for the run mention two accepted Physics Commons results, #11220 and #661, and say that neither implies the target. They were not read, so this could not be checked.

## Limitations

- (a) uses Theorem 1.6 of the preprint 2509.01687 (existence, uniqueness, blow-up alternative for separated data) as stated there; its proof was not re-checked. (b) does not depend on it.
- (a) concerns the Ḣ² norm. Discontinuity in weaker metrics (d_F, or the L²-type quantity in which 2509.01687 states its stability estimate) is not shown.
- (b) gives non-existence for a dense set of touching pairs, not for each one. Whether some same-sign touching pair has an H² patch solution is not known; uniqueness for such pairs is not discussed.
- (b) is about solutions in the sense of Definition 1.5 (Fréchet metric). Solutions defined with the Hausdorff metric, solutions with unbounded Ḣ² norm and weaker solutions are not excluded.
- (b) is not explicit: the scales come from a compactness argument. The data in (b) are H² but have unbounded curvature at the contact point. Nothing is claimed for smoother data.
- Interior touches of patches with opposite signs are not treated.
- The numerical experiments are sanity checks only.
