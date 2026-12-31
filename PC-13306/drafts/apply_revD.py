"""Repairs of Section 8 after review D: drafts/section8_v0_reviewed_by_D.md -> drafts/section8_draft.md. Each replacement must match exactly once unless a count is given."""
import re
s=open('drafts/section8_v0_reviewed_by_D.md',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# --- objection 5 (compactness) and 2 (what is used from Step 5)
sub("Section 3 shows that the errors vanish as δ → 0, by compactness and without a rate. Here (3.12) is tested with a solution of the *adjoint* linear equation instead, and nothing is passed to a limit.",
    "Section 3 shows that the errors vanish as δ → 0, without a rate, and then passes to a limit by compactness. Here (3.12) is tested with a solution of the *adjoint* linear equation instead, and no limit is taken.")
sub("- a second proof of the Theorem. It uses Section 1, Steps 1–4 of Section 3 (up to Lemma 3.6), the algebra of Step 6 and the constructions of Section 4, but not (3.13), the compactness argument or the inductive Claim in 4.2.",
    "- a second proof of the Theorem. It uses Section 1, Steps 1–4 of Section 3 (up to Lemma 3.6), the algebra of Step 6 and the constructions of Section 4. From Step 5 it uses only the notation K₀, K₁, K_ik, a, λ_i^∞, the value of λ₂^∞ computed in the proof of (3.13b), and the elementary bound (3.14).\n It uses none of the limits (3.13), no compactness, and not the inductive Claim in 4.2.")
sub("The symbols p, q, a, 𝒜, m₀, N, n₀, s, k_* are those of Step 6, σ₁ = −1 and σ₂ = +1 the orientation signs of Section 1, λ_i^∞ is as in (3.13b): λ₁^∞ = 0, λ₂^∞ = (θ₁+θ₂)a.",
    "The symbols K₀, K₁, K_ik, a and λ_i^∞ are those of Step 5 (λ₁^∞ = 0, λ₂^∞ = (θ₁+θ₂)a), the symbols p, q, 𝒜, m₀, N, n₀, s, k_* those of Step 6, and σ₁ = −1, σ₂ = +1 are the orientation signs of Section 1. The transpose is denoted by ⊤.")
# --- objection 3: hypotheses and smallness conditions
sub("Let r₀ ∈ (0,1], A₀ ≥ 1, δ, ω ∈ (0,1), b ∈ ℝ, and let","Let r₀ ∈ (0,1], A₀ ≥ 1, δ, ω ∈ (0,1) with δ^(2/3) ≤ r₀, b ∈ ℝ, and let")
sub("**(B1)** The proof of (F3) bounds U by","We take δ so small that T ≤ 1 (as (F3) requires), and that UT + 2δ^(1/2) ≤ r/2 and T^(2/3) ≤ r/2 for the number r = r(r₀,A₀) of (B2). Lemmas 3.2 and 3.3 and the formulas (3.4)–(3.6) hold for each single solution as soon as the statement of Lemma 3.1, up to (3.1), holds for it; they contain no limit in j.\n\n**(B1)** The proof of (F3) bounds U by")
sub("**(B4)** *The gap.* Let c' = u₁(c,f₁(c,t),t), c(0) = 0, so |c| ≤ UT ≤ r/4.","**(B4)** *The gap.* Let dc/dt = u₁(c,f₁(c,t),t), c(0) = 0, so |c| ≤ UT ≤ r/4.")
sub("*Proof.* Let x(·) be c(·), or any solution of x' = u₁(x,f₁(x,t),t) on [0,t_*], t_* ≤ T, with |x(t_*)−c(t_*)| ≤ ½δ^(2/3).",
    "*Proof.* Let x(·) be c(·) on [0,T], or a solution of dx/dt = u₁(x,f₁(x,t),t) on [0,t_*], t_* ≤ T, with |x(t_*)−c(t_*)| ≤ ½δ^(2/3). For every t_* ∈ [0,T] and every x_* with |x_*−c(t_*)| ≤ ½δ^(2/3) there is such a solution with x(t_*) = x_*:\nsolve backwards from x_* (Peano); the solution stays in |x| ≤ 2UT+½δ^(2/3) < r. So it suffices to estimate the gap along these curves.")
sub("(i) y = |x−c| satisfies |y'| ≤ Cy^(1−2α) where y > 0 (F1).","(i) y = |x−c| satisfies |dy/dt| ≤ Cy^(1−2α) where y > 0 (F1).")
sub("(iii) As long as 0 < G ≤ 2C₀δ we have |G'| ≤ εG^(1−2α) with ε ≤ Cδ^(α/2). To see this, use the formula for G' in the proof of Lemma 3.5 and argue as in the proof of Lemma 3.4, with the x'-integral split at |x−x'| = δ^(1/2).",
    "(iii) As long as 0 < G ≤ 2C₀δ we have |dG/dt| ≤ εG^(1−2α) with ε ≤ Cδ^(α/2). To see this, use the formula for dG/dt in the proof of Lemma 3.5 and argue as in the proof of Lemma 3.4, with the integral over x' split at |x−x'| = δ^(1/2).")
sub(" |G'| ≤ C{S G^(1−2α) + δ^(-α)G + ℓ_*G},"," |dG/dt| ≤ C{S G^(1−2α) + δ^(-α)G + ℓ_*G},")
# --- objection 4: strength of the statement
sub("If ω is bounded by a power of δ, then Λ is a power of n. The exponents are explicit but not optimised.\n",
    "If ω ≤ Cδ^κ for some κ > 0, then Λ ≥ cn^μ with μ = min(α²/10, κ/4). The exponents are explicit but not optimised, and they are very small: α²/10 ≤ 1/360, so even Λ = 10 needs n ≥ 10^360. The result is an asymptotic statement, not a practical estimate.\n")
# --- objection 8: notation
sub("𝒜(ξ)^T","𝒜(ξ)^⊤"); s=s.replace("𝒜^T","𝒜^⊤").replace("N^T","N^⊤")
sub("+ λ_i^∞δ_ik (p, q and 𝒜 are even in ξ)","+ λ_i^∞1_{i=k} (p, q and 𝒜 are even in ξ)")
# --- objection 6: Corollary 8.2
sub("**Corollary 8.2.** Let z⁰ be a touching pair in the normal form of Section 4, θ₁θ₂ > 0.","**Corollary 8.2.** Let z⁰ be a touching pair in the normal form of Section 4, θ₁θ₂ > 0. C_* is the constant of Proposition 8.1; by Step A it depends only on α, θ, φ.")
sub("(Q0) was checked in 4.1. (Q1): f₁'(0) = 0,","(Q0): (H0) was checked in 4.1; f₁(0) = 0; ‖f_i''‖_{L²} ≤ ‖(f_i⁰)''‖_{L²(−r₀,r₀)} + ‖φ''‖_{L²}; ‖z^δ‖_L∞ ≤ ‖z⁰‖_L∞ + C(V). (Q1): f₁'(0) = 0,")
# --- one datum for all alpha
sub("Let g(x) = 2 − 2(1−x²)^(1/2), L > 5/α², x_k = 2^(-Lk), δ_k = g(x_k), and let z̄₂ be z₂⁰","Let g(x) = 2 − 2(1−x²)^(1/2), x₁ = 2^(-16), x_{k+1} = x_k² (so x_k = 2^(-2^(k+3))), δ_k = g(x_k), and let z̄₂ be z₂⁰")
sub("(z₁⁰, z̄₂) is a touching pair that has no H² patch solution on [0,T), for any T > 0 and any θ₁θ₂ > 0. Its H²-distance","(z₁⁰, z̄₂) is a touching pair that has no H² patch solution on [0,T), for any T > 0, any α ∈ (0,1/6] and any θ₁, θ₂ with θ₁θ₂ > 0. How small ε₂ has to be depends only on φ. The H²-distance")
sub("The H²-distance from the pair of circles tends to 0 as ε₂ → 0.","The H²-distance of (z₁⁰, z̄₂) from the pair of circles tends to 0 as ε₂ → 0.")
sub("L > 180, so x_k ≤ 2^(-180) ≤ r₀/8, and (x_k) is admissible: x_{k+1} ≤ x_k/4; δ_k^(2/3) ≤ 2x_k^(4/3) ≤ x_k/4; and since g is increasing on [0,1],",
    "The sequence (x_k) is admissible: x_k ≤ 2^(-16) ≤ r₀/8; x_{k+1} = x_k² ≤ x_k/4; δ_k^(2/3) ≤ 2x_k^(4/3) ≤ x_k/4, since x_k ≤ 2^(-9); and since g is increasing on [0,1],")
sub("Λ_k = δ_k^(-α²/10) ≥ ½x_k^(-α²/5) = ½·2^(Lα²k/5). As Lα²/5 > 1, b_kΛ_k ≥ ½ε₂2^((Lα²/5−1)k) → ∞. Now apply (b). The datum does not depend on θ. The remaining statements are in 4.2. ∎",
    "Λ_k = δ_k^(-α²/10) ≥ ½x_k^(-α²/5) = ½·2^(2^(k+3)α²/5). As b_k = 2^(-k)ε₂, this gives b_kΛ_k ≥ ½ε₂2^(2^(k+3)α²/5 − k) → ∞, for every α > 0. Now apply (b). The datum depends neither on α nor on θ. The remaining statements are in 4.2;\nthe smallness conditions on ε₂ there involve only the circles and φ. ∎")
# --- objection 1: the numerical remark goes to Section 6, corrected
i=s.index('*Numerical check of the dual identity.*'); s=s[:i]+'*Numerical checks* (not part of the proof) of the dual identity, of the pairing along the nonlinear flow, of the explicit datum and of the exponents: Section 6, items 8–12.\n'
assert 'x_k = 2^(-Lk)' not in s and '^T' not in s
open('drafts/section8_draft.md','w',encoding='utf-8').write(s); print('written',len(s))
