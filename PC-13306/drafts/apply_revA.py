"""Apply the repairs asked for in reviews/review_A_key_proposition.md to a draft copy. Every replaced string must occur exactly once."""
import sys
p=sys.argv[1]; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:70]); s=s.replace(old,new)
# 1: degenerate value in (3.17)
rep("(3.17) b²c_φcosh²(σ₀τ₁) = 5M² (or τ₁ = 1 if b²c_φ > 5M²).","(3.17) b²c_φcosh²(σ₀τ₁) = 5M² if b²c_φ < 5M², and τ₁ = 1 if b²c_φ ≥ 5M².")
# 2: remark after Prop. 2.1, plus relation to n^(2 alpha)
rep("""τ₁ is explicit, see (3.17); it is of size σ₀^(-1) log(CM/|b|). So for separated data with gap δ and a bump of Ḣ²-size ~|b| at scale δ, the Ḣ² norm must exceed
M before time O(δ^(2α) log(M/|b|)).""",
"""τ₁ is explicit, see (3.17): τ₁ ≤ max{1, σ₀^(-1) log(2√5 M/(|b|√c_φ))}, where σ₀ depends on α, θ and c_φ on α, θ, φ. How large j has to be is *not* explicit. It comes from a compactness argument and depends on
M, b, φ, α, θ, on U, ℓ_* below, and on the rates in (H1)–(H3).

*Relation to the rate n^(2α).* With n = 1/δ_j, Proposition 2.1 is a growth lower bound of order n^(2α) for curves with gap ~ 1/n: a bump of Ḣ²-size |b|‖φ''‖_{L²} at frequency ~ n forces the Ḣ² norm above M within time τ₁n^(-2α), for all large j. It is a
bound over a time interval of length ~ n^(-2α), not for the derivative at t = 0. This is what is needed, because an instantaneous rate n^(2α) can be transient (Section 5).""")
# 9a
rep("Fix M ≥ 1 and τ₁ as in (3.17) below.","Fix M and τ₁ as in (3.17) below; without loss of generality M ≥ 1, since the claim for a larger M is stronger.")
# 7: range of alpha
rep('"Uniformly" means uniformly in t ∈ [0,T_j] (or τ ∈ [0,τ₁]).','"Uniformly" means uniformly in t ∈ [0,T_j] (or τ ∈ [0,τ₁]). Of the condition α ≤ 1/6 only α < 1/4 is used in this section, in the last integral of (3.13c).')
# 5: Lemma 3.1 constants
rep("*Proof.* Let i = 2; i = 1 is the same with the direction of travel reversed. Put ε₀ = 1/32 and f⁰ = f₂^{0,j}. By (H1) choose r₁ ∈ (0,r₀] with |(f⁰)'| ≤ ε₀ on [−r₁,r₁] and\n|f⁰(0)| ≤ ε₀r₁ for large j; then |f⁰| ≤ r₁/16 there.",
"*Proof.* Put ε₀ = 1/32. By (H1) choose r₁ ∈ (0,r₀] such that for i = 1, 2 and large j, |(f_i^{0,j})'| ≤ ε₀ on [−r₁,r₁] and |f_i^{0,j}(0)| ≤ ε₀r₁; then |f_i^{0,j}| ≤ r₁/16 there. This r₁, and hence r = r₁/2, depends only on f₁⁰, f₂⁰ and r₀, not on j, M or τ₁\n(j₀ depends on all of them). Let i = 2 and f⁰ = f₂^{0,j}; i = 1 is the same with the direction of travel reversed.")
# 9b: Lemma 3.2
rep("*Proof.* Fix (x,t). By (1.7), (x, f_i(x,t+h)) ∈ im z_i^{t+h}","*Proof.* Fix (x,t) (for t = 0 and t = T_j the derivative in t is one-sided). By (1.7), (x, f_i(x,t+h)) ∈ im z_i^{t+h}")
rep("∂_xf_i is continuous in (x,t). With (F4), v_i is continuous. ∎","∂_xf_i is continuous in (x,t). With (F4), v_i is continuous. (The o(h) need not be uniform in t: only the derivative at each t and the continuity of v_i are used.) ∎")
# 4: Lemma 3.3
rep("moving end points give B_ik. In general approximate f_i in H²(−r,r) by smooth functions. For i = k,",
"moving end points give B_ik. This computation is an identity for any two smooth graphs; it does not use that they bound patches, and u^{ext} is a fixed smooth field in it. In general approximate f_i in H²(−r,r), hence in C^{1,1/2}, by smooth functions f_i^{(m)}, with the same u^{ext}. For m large\n|(f_i^{(m)})'| ≤ 1/3, the ½-Hölder constants of (f_i^{(m)})' are bounded, and f₂^{(m)}−f₁^{(m)} is bounded below by half of the given constant. We write f_i for f_i^{(m)}. For i = k,")
rep("""|f''(x')|+|f''(x)|, and both sides converge in L¹_loc. For i ≠ k, |d_ik(x,x')| ≥ |f₂(x)−f₁(x)| − |x−x'|/4, so |x−x'|²+d_ik² is bounded below and there is no singularity. ∎""",
"""|f''(x')|+|f''(x)|. For i ≠ k, |d_ik(x,x')| ≥ |f₂(x)−f₁(x)| − |x−x'|/3, so |x−x'|²+d_ik² is bounded below and there is no singularity. By dominated convergence and Young's inequality (convolution of |·|^(-2α) ∈ L¹_loc with f'' ∈ L²), v_i^{(m)} → v_i and the right sides of (3.6) converge in L¹_loc as m → ∞. So (3.6) holds for the limit in the weak sense. ∎""")
# 3: Lemma 3.5 quantifiers
rep("tend to 0 uniformly, by (H1). So for any ε, for j large, |G'| ≤ ε|G|^(1−2α), and as long as G > 0",
"tend to 0 by (H1), uniformly over all such curves x(·) and all t_* ≤ T_j. So by Lemma 3.4, for any ε there is a j_ε', the same for all these curves, such that for j ≥ j_ε': |G'| ≤ ε|G|^(1−2α), and as long as G > 0")
rep("By (H2), G(0) ≥ δ_j/2. With ε small (depending on α, τ₁), (3.9) shows that G stays positive on [0,t_*].","By (H2), G(0) ≥ δ_j/2. Fix ε small, depending only on α and τ₁. Then (3.9) shows that G stays positive on [0,t_*], for every such x(·) and t_*, once j ≥ j_ε'.")
rep("*Positivity near c.* We claim (f₂−f₁)(x_*,t_*) > 0 if t_* ≤ T_j and |x_*−c(t_*)| ≤ ½δ_j^(2/3), for j large. Solve x' = u₁(x,f₁(x,t),t) backwards from x(t_*) = x_*. By (F1), y = |x−c| satisfies |y'| ≤ Cy^(1−2α), so",
"*Positivity near c.* We claim that for j large (f₂−f₁)(x_*,t_*) > 0 for all t_* ≤ T_j and |x_*−c(t_*)| ≤ ½δ_j^(2/3). Solve x' = u₁(x,f₁(x,t),t) backwards from x(t_*) = x_*. The solution stays in |x| ≤ |c(t_*)|+½δ_j^(2/3)+UT_j < r, so it exists on [0,t_*].\nBy (F1), y = |x−c| satisfies |y'| ≤ Cy^(1−2α) where y > 0. Integrating y^(2α) from 0 to t_*, or to the first zero of y if there is one, gives")
# 6: constants in (3.13c)
rep("≤ |F_i'(X)−F_i'(0)|(|p_ik(X,X')|+|p_ik(0,X')|) ≤ Cδ^(1/2)(δ^(1/3)+δ^(1/2)|X'|^(1/2)),","≤ |F_i'(X)−F_i'(0)|(|p_ik(X,X')|+|p_ik(0,X')|) ≤ C(M,R₀)δ^(1/2)(δ^(1/3)+δ^(1/2)|X'|^(1/2)),")
rep("|Q^{far}(X)−Q^{far}(0)| ≤ Cδ^(-1/2)∫_{2R₀<|X'|<2r/δ}{","|Q^{far}(X)−Q^{far}(0)| ≤ C(M,R₀)δ^(-1/2)∫_{2R₀<|X'|<2r/δ}{")
rep("}dX' ≤ C(δ^(1/6) + δ^(1/2) + δ^(1/3) + δ^(2α)).","}dX' ≤ C(M,R₀,r)(δ^(1/6) + δ^(1/2) + δ^(1/3) + δ^(2α)).")
rep("δ^(1/2)∫^{2r/δ}|X'|^(-1/2−2α)dX' ≤ Cδ^(2α), as α < 1/4. ∎","δ^(1/2)∫^{2r/δ}|X'|^(-1/2−2α)dX' ≤ C(r)δ^(2α), as α < 1/4. ∎")
# 8: Fourier transforms as distributions
rep("(𝖪 the modified Bessel function), and 0 < 𝒢 ≤ 1,","(𝖪 the modified Bessel function). K₀ and K₁ are not integrable; p and q are their transforms as tempered distributions, which are locally integrable functions without a point mass at ξ = 0, so K_ik∗ψ' has transform iξK̂_ikψ̂. Moreover 0 < 𝒢 ≤ 1,")
open(p,'w').write(s); print('all replacements applied')
