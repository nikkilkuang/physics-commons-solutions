# M1 notes: framework, kernel, heuristic, checks

Source: J. Jeon, A. Zlatoš, arXiv:2509.01687 (v1, PDF numbering; TeX source and PDF in src/2509.01687/). Statements copied, notation kept.

## Velocity and kernel (pp. 5-6)
- (1.1)-(1.2): ∂\_tθ + u·∇θ = 0, u = -∇^⊥(-Δ)^(-1+α)θ, (x1,x2)^⊥ = (-x2,x1), ∇^⊥ = (-∂\_{x2},∂\_{x1}).
- (1.5): u(z;x) = c_α Σ_λ θ^λ ∫\_{Ω(z^λ)} (x-y)^⊥/|x-y|^(2+2α) dy, c_α > 0.
- (1.6): u(z;x) = -Σ_λ θ^λ ∫\_{ℓ(z^λ)𝕋} K(x-z^λ(s)) ∂\_s z^λ(s) ds, K(x) = c_α/(2α|x|^(2α)).
- Sign: with counterclockwise curves, (1.5) equals +Σθ∮K ∂\_sz ds. The minus sign in (1.6) (and in (1.13)) is inconsistent with (1.5). Check: num/check_sign_kernel.py.
  Effect: θ → -θ. Irrelevant when only θ1θ2 > 0 is assumed.

## Definition 1.5 (p. 7)
"Given a finite set L and θ ∈ (R∖{0})^L, a patch solution to (1.1)-(1.2) on a time interval I is any z ∈ C(I; PSC(R²)^L) such that
lim_{h→0} d_F(z^{t+h}, X^h_{u(z^t)}[z^t])/h = 0 (1.7) holds for all t ∈ I with u defined in (1.5), where the limit is one-sided at any end-point of I. If for any compact J ⊆ I we have
sup_{t∈J} ‖z^t‖\_{Ḣ²} < ∞, then z is an H² patch solution."
Remark 1 there: "this definition places no a priori requirements on relative positions of pairs of patches (i.e., concerning touches or crossings of their boundaries)."
Here X^h_v[γ] is the curve with parametrisation γ̃ + h v(γ̃), PSC = positive simple closed curves, d_F = Fréchet metric, ‖·‖\_{Ḣ²} = L² norm of the curvature in arclength.

## Theorem 1.6 (p. 7)
"Let α ∈ (0,1/6], and let L be any finite set and θ ∈ (R∖{0})^L. Then for each z⁰ ∈ PSC(R²)^L with ‖z⁰‖\_{Ḣ²} < ∞ and Δ(z^{0,λ}, z^{0,λ'}) > 0 whenever λ' ∉ Σ^λ(z⁰), there is a unique H² patch
solution z ∈ C_loc([0,T_{z⁰}); PSC(R²)^L) to (1.1)-(1.2) with the given initial data z⁰, where T_{z⁰} ∈ (0,∞] and sup_{t∈[0,T_{z⁰})} ‖z^t‖\_{Ḣ²} = ∞ (1.8) holds if T_{z⁰} < ∞." (Then (1.9): areas, Σ^λ and positive distances are preserved.)
Σ^λ(z) = {θ^λθ^λ' > 0 and nested} ∪ {θ^λθ^λ' < 0 and disjoint interiors}. So same-sign patches in exterior position are not in Σ^λ, and need Δ > 0.

## Functional (1.10) and the cancellation
Q(z) = (1/m(θ)) Σ_λ |θ^λ| ‖z^λ‖²_{Ḣ²}. Corollary 4.4: |∂\_tQ| ≤ C_α|θ|W₀L^(3+2α), via Lemma 4.3; the term G₆ is symmetrised, and its kernel gets the factor sgn(θ^λ')T^λ(s) - sgn(θ^λ)T^λ'(s'),
which is small near an exterior touch only for opposite signs (there T^λ ≈ -T^λ').

## Heuristic (pp. 10-11), step by step
I' = {(x, cos(nx)/n²)}, I = {(x, (3+sin(nx))/n²)}.
1. Vertical velocity at (0,1/n²) from the second patch is of order θ^λ n^(-2+2α). Confirmed (num/heuristic_growth.py): d/dt∫f''² → 2πK̂₀(1) θ_other n^(2α).
2. Self-interaction bounded in n. Confirmed (0 to rounding for the pure cosine).
3. "the only linear combinations of squares of these norms that might have an n-independent bound on their growth rates are multiples of θ^λ'‖z^λ'‖² - θ^λ‖z^λ‖²". Correct for linear combinations of the two squares.
   It does not exclude other quadratic quantities (with a cross term ∫κ^λκ^λ'). For θ1 ≠ θ2 and n ≥ n0(θ1,θ2,α) such a bounded quantity exists at the linearised level, and the linear flow is bounded uniformly in n and t
   (num/strip.py, num/heuristic_regime.py, num/symbolic_checks2.py). For θ1 = θ2 the linear flow in this regime grows like t n^(2α), which is unbounded in n at each fixed t > 0.
4. "θ^λθ^λ' > 0 should cause ill-posedness if the patches have an external touch". Not proved there. Proved in solution/solution.md by a different instability (frequency 1/gap).
5. Half-period offset: no growth. Confirmed (0 to rounding).

## Novelty check
See log.md (entry "novelty check") and src/search/. No result on same-sign exterior contacts found up to 2026-12-31. The linear stability analysis of two flat fronts is known: arXiv:1904.13380, Section 4.
