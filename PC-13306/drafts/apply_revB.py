"""Apply the repairs asked for in reviews/review_B_construction.md to the draft (after apply_revA.py and apply_remark.py). Every replaced block must occur exactly once."""
import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
def block(start,end,new):
    """replace the text from 'start' up to (not including) 'end'"""
    global s
    assert s.count(start)==1,(s.count(start),start[:80]); i=s.index(start); j=s.index(end,i); s=s[:i]+new+s[j:]
# ---- Section 0 (objections 1, 4, 5, 7, 11, 12)
block("Two patches, strengths θ₁, θ₂ ≠ 0,","**Remark (the same-sign contact",
"""Two patches, strengths θ₁, θ₂ ≠ 0, boundaries z = (z₁, z₂) ∈ PSC(ℝ²)², Ω_i = Ω(z_i). ‖z‖_Ḣ² = max_i ‖z_i‖_Ḣ² is the L²-norm of the curvature. "H² patch solution" is meant exactly as in
Definition 1.5, with the Fréchet metric d_F. A *touching pair* is a pair z⁰ = (z₁⁰, z₂⁰) of positive simple closed H² curves with Ω₁ ∩ Ω₂ = ∅ and im z₁⁰ ∩ im z₂⁰ ≠ ∅. The *H²-distance* of two closed curves γ, γ′ is
inf_{s∈𝕋} ‖γ̃ − γ̃′(·+s)‖_{H²(𝕋;ℝ²)} with constant-speed parametrisations γ̃, γ̃′; for pairs of curves take the maximum. "z⁰ₙ → z⁰ in H²" refers to this distance.

> **Theorem.** Let 0 < α ≤ 1/6 and θ₁θ₂ > 0, and let z⁰ be **any** touching pair.
>
> **(a) Norm inflation.** There are pairs z⁰ₙ of positive simple closed H² curves with disjoint interiors and Δ(z⁰ₙ,₁, z⁰ₙ,₂) > 0, such that z⁰ₙ → z⁰ in H² and the unique H² patch solutions
> zₙ : [0, Tₙ) → PSC(ℝ²)² given by Theorem 1.6 satisfy
>  sup { ‖zₙᵗ‖_Ḣ² : 0 ≤ t < Tₙ, t ≤ 1/n } > n  for every n.
> So the data-to-solution map H² → L^∞_tḢ² is not locally bounded at z⁰, however short the time interval.
>
> **(b) Non-existence.** For every ε > 0 there is a touching pair z̄⁰ with H²-distance less than ε from z⁰ for which there is **no** H² patch solution on [0, T) with initial datum z̄⁰, for any T > 0.

So admitting a same-sign exterior contact does cause local ill-posedness in H²:

- *Local existence* fails for a set of touching pairs that is dense in the set of all touching pairs with respect to the H²-distance. This is (b), and it alone answers the question.
- *Continuous dependence* in the H² topology fails at every touching pair z⁰. Either z⁰ has no H² patch solution, or it has one, z, on some [0,T). In the second case ‖zᵗ‖_Ḣ² is bounded on [0,T′] for every T′ < T by Definition 1.5,
 whereas sup{‖zₙᵗ‖_Ḣ² : t < Tₙ, t ≤ T′} → ∞ by (a). So zₙ does not converge to z in L^∞((0,T′);Ḣ²) for any T′ > 0, although z⁰ₙ → z⁰ in H². Nothing is claimed about weaker metrics such as d_F (Section 7).

Part (b) does not use Theorem 1.6. It excludes *all* solutions in the sense of Definition 1.5, including those whose boundaries might cross for t > 0 (Remark 1 after Definition 1.5).

""")
rep("in H² to a touching pair, and the Ḣ² norms of the solutions stay bounded on a common time interval. (Read off from [JZ], not re-proved here, and not used below.)",
"in H² to a touching pair, and the Ḣ² norms of the solutions stay bounded on a common time interval. In particular the curves z̄⁰ of (b) do have a unique H² patch solution if one of the two strengths changes sign. (Read off from [JZ], not re-proved here, and not used below.)")
rep("**Idea.** Near a contact there are places where the two boundaries are separated by a gap δ → 0 and are flat at scale δ. A gap","**Idea.** We perturb a contact so that near it the two boundaries are separated by a small gap δ. Being H², they are flat at scale δ. A gap")
# ---- compactness: escaping mass (remark of review A)
rep("(3.15) ‖W_i(τ)‖_{L²(ℝ)} ≤ 2M for all τ ∈ [0,τ₁]; W₁(0) = 0, W₂(0) = bφ'' (by (H3)).",
"(3.15) ‖W_i(τ)‖_{L²(ℝ)} ≤ 2M for all τ ∈ [0,τ₁]; W₁(0) = 0, W₂(0) = bφ'' (by (H3)).\n\n((H3) is local, so part of the L²-mass of W_i^j(0) may escape to |X| = ∞, for instance the other bumps in Section 4.2. This does no harm, because k_ik^j → k_ik strongly in L² on the whole line.)")
# ---- [HSZ] comparison (objection 9)
rep("""(This is the two-front linearisation of Hunter–Shu–Zhang [HSZ, Section 4] with jumps Θ₊ = θ₂, Θ₋ = −θ₁, up to normalisation
and a Galilean shift.)""",
"""(This is the two-front linearisation of Hunter–Shu–Zhang
[HSZ, Section 4]: their exponent is 2−2α, their half-distance is h = ½, their jumps are Θ₊ = θ₂, Θ₋ = −θ₁ up to a common factor, and θ is replaced by −θ, since they use (−Δ)^{α/2}u = +∇^⊥θ. The two matrices then differ by a multiple of the identity, i.e. a common drift.)""")
# ---- Section 4.1 (objection 3)
rep("- *H²-closeness.* The parametrisation Ψ_δ∘z̃₂","- *Simple closed curve.* ‖DΨ_δ − Id‖_∞ ≤ C(δ + bδ^(1/2)) → 0, so for small δ, Ψ_δ is an orientation-preserving C^∞ diffeomorphism of ℝ², and z₂^δ is a positive simple closed H² curve.\n- *H²-closeness.* The parametrisation Ψ_δ∘z̃₂")
rep("(H0), (H1) are clear. (H2):","(H0): points of Γ outside Q_{r₀} move by O(δ) and points of Γ in Q_{r₀} move vertically, so no other part of z₂^δ enters Q_{r₀/2}; and |f_i^{0,j}| ≤ r₀/32+2δ_j ≤ r₀/4. (H1) is clear. (H2):")
# ---- Section 4.2 (objection 10)
rep("*Bumps.* Fix φ ∈ C_c^∞(−1,1), φ ≢ 0, |φ| ≤ 1, and b_k = 2^(−k)ε₂, ε₂ ∈ (0,1/4]. For a sequence","*Bumps.* Fix φ ∈ C_c^∞(−1,1), φ ≢ 0, |φ| ≤ 1, and b_k = 2^(−k)ε₂, ε₂ ∈ (0,1/4]. The parameters ε₁ ≤ 1/2 and ε₂ are fixed now, small depending on z⁰, φ and ε only; how small is said below. The points x_k are chosen afterwards. For a sequence")
rep("and the lower-order norms are controlled by this. Hence for ε₁, ε₂ small","and the lower-order norms are controlled by this. So ‖Σβ_k‖_{H²} ≤ C(φ)ε₂ for *all* admissible sequences. Hence for ε₁, ε₂ small, uniformly over admissible sequences,")
rep("There is ξ_n > 0 such that for every x_n ∈ (0,ξ_n)","There is ξ_n > 0, depending on n, x₁,…,x_{n−1} and the fixed z⁰, ε₁, ε₂, φ, α, θ, such that for every x_n ∈ (0,ξ_n)")
rep("and r₀/2 for r₀. (H0): as above. (H1):","and r₀/2 for r₀. (H0): the curves are changed only on the arc in Q_{2r₀}, where they are graphs, and |f_i| ≤ r₀/32 + ε₁r₀²/4 + max_kδ_k ≤ r₀/4 on [−r₀/2,r₀/2], as δ_k ≤ (r₀/32)^(3/2) by (4.2). (H1):")
# ---- Section 5 (objection 2)
block("## 5. Relation to the heuristic of [JZ, pp. 10–11] (not used in the proof)","---\n\n## 6.",
"""## 5. Relation to the heuristic of [JZ, pp. 10–11] (not used in the proof)

The heuristic uses f₁ = cos(nx)/n², f₂ = (3+sin(nx))/n²: frequency n, mean gap 3/n², so the wavenumber in units of the gap is ξ = 3/n → 0. The statements on the linearised flow ∂_τŴ = −iξ𝒜Ŵ below are elementary
(`num/symbolic_checks2.py`, `num/heuristic_regime.py`); the statement on the instantaneous growth of the nonlinear problem is a numerical observation.

- *Instantaneous growth.* For quarter-period offset, n^(-2α) d/dt‖f_i''‖²_{L²} tends to a positive constant times the strength of the *other* patch, as claimed in [JZ] (computed for n ≤ 4096, `num/heuristic_growth.py`).
- *θ₁ ≠ θ₂: this growth is transient in the linearised flow.* As ξ → 0, q/p → 1 and a/p → 0, so 𝒜/p tends to ( θ₁ −θ₂ ; θ₁ −θ₂ ), whose eigenvalues 0 and θ₁−θ₂ are real and distinct. So there is n₀(θ₁,θ₂,α) such that the linearised flow is bounded
 uniformly in t and in n ≥ n₀: the norm grows at the rate n^(2α) only for a time ~ n^(-2α), and by a bounded factor. The factor tends to (√(2(θ₁²+θ₂²))+|θ₁+θ₂|)/|θ₁−θ₂| as n → ∞, for example 6.16 for θ = (1,2). This factor and n₀ blow up as θ₂/θ₁ → 1. So for θ₁ ≠ θ₂ the regime
 of the heuristic gives no unbounded linear growth.
- *θ₁ = θ₂: the growth is algebraic.* The limit matrix is nilpotent, and the norm of the linearised flow is ~ 2|θ₁|p(1) t n^(2α). This is unbounded in n at each fixed t > 0, so for equal strengths the regime of the heuristic is itself a source of linear ill-posedness.
- *Quadratic quantities.* For each ξ the linearised flow conserves θ₁|Ŵ₁|² − θ₂|Ŵ₂|². For θ₁θ₂ < 0 this form is definite; it is the linear counterpart of the functional Q in (1.10), and there s² < 0 for all ξ ≠ 0 (as q > 0), so the strip is neutrally stable, in agreement with Theorem 1.6. For θ₁θ₂ > 0
 it is the indefinite combination named in the heuristic. That no other *linear combination of the two squares* has bounded growth does not by itself imply growth of the norm: for θ₁, θ₂ > 0 the form θ₁|Ŵ₁|² + θ₂|Ŵ₂|² − 4θ₁θ₂q((θ₁+θ₂)(p−a))^(-1) Re(Ŵ₁ conj Ŵ₂) is
 also conserved, and it is positive definite where s² < 0.
- *The instability used in this paper* sits at wavelength ~ gap, i.e. at frequency δ^(-1) instead of δ^(-1/2), where s² > 0. It is exponential and present for all θ₁θ₂ > 0. So the conclusion expected by the authors is correct for all θ₁θ₂ > 0.

""")
# ---- Section 7 (objections 1, 7, 8)
block("*Not addressed*:","## References",
"""*Not addressed*:

- *Weaker metrics.* (a) concerns the norm L^∞_tḢ². We do not show that the data-to-solution map is discontinuous in d_F, or in the L²-type quantity D in which [JZ] state their stability estimate (Proposition 6.4, (6.10)). The bumps have height bδ^(3/2), so they are small in these metrics.
- *Every touching datum.* (b) gives non-existence for a dense set of touching pairs, not for each touching pair. We do not know whether a same-sign touching pair with an H² patch solution exists; for such pairs, if any, uniqueness is not discussed.
- *Other solution concepts.* (b) is about Definition 1.5. It does not exclude solutions of (1.7) with the Hausdorff metric in place of d_F (a larger class; [JZ] prove equivalence only in the setting of Theorem 1.6), patch solutions whose Ḣ² norm is infinite or unbounded as t ↓ 0, or weaker solutions.
- *Smoother data.* The datum in (b) is H², but its curvature is unbounded near the contact point. The thresholds in (b) are not explicit.
- Interior touches of patches with opposite signs.

""")
open(p,'w').write(s); print('review B repairs applied')
