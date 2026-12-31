## 8. Explicit error control: a direct proof with rates

Section 3 shows that the errors vanish as δ → 0, without a rate, and then passes to a limit by compactness. Here (3.12) is tested with a solution of the *adjoint* linear equation instead, and no limit is taken. All errors become explicit powers of δ. The result is

- a growth lower bound for separated curves with explicit error control (Proposition 8.1),
- a rate in part (a), an explicit condition on the scales in part (b), and an explicit datum (Corollary 8.2),
- a second proof of the Theorem. It uses Section 1, hypothesis (H0) of Section 2, Steps 1–4 of Section 3 (up to Lemma 3.6), the algebra of Step 6 and the constructions of Section 4. From Step 5 it uses only the notation K₀, K₁, K_ik, a, λ_i^∞, the value of λ₂^∞ computed in the proof of (3.13b), and the elementary bound (3.14).
 It uses none of the limits (3.13), no compactness, and not the inductive Claim in 4.2.

Throughout, 0 < α ≤ 1/6, θ₁θ₂ > 0, and φ ∈ C_c^∞(−1,1) is real with φ ≢ 0, |φ| ≤ 1. The symbols K₀, K₁, K_ik, a and λ_i^∞ are those of Step 5 (λ₁^∞ = 0, λ₂^∞ = (θ₁+θ₂)a), the symbols p, q, 𝒜, m₀, N, n₀, s, k_* those of Step 6, and σ₁ = −1, σ₂ = +1 are the orientation signs of Section 1. The transpose is denoted by ⊤. To avoid confusion with the signs σ₁, σ₂ the growth rates are called ρ₀, ρ₁ below. ⟨X⟩ = (1+X²)^(1/2).

### 8.1. Statement

**Hypotheses (Q).** Let r₀ ∈ (0,1], A₀ ≥ 1, δ, ω ∈ (0,1) with δ^(2/3) ≤ r₀, b ∈ ℝ, and let z⁰ ∈ PSC(ℝ²)² be a pair of H² curves.

- **(Q0)** z⁰ satisfies (H0) with functions f_i⁰ ∈ H²(−r₀,r₀); f₁⁰(0) = 0, ‖(f_i⁰)''‖_{L²(−r₀,r₀)} ≤ A₀, ‖z⁰‖_L∞ ≤ A₀.
- **(Q1)** |(f_i⁰)'(0)| ≤ A₀δ^(1/4), i = 1, 2.
- **(Q2)** |f₂⁰(0) − δ| ≤ A₀δ^(5/4), and f₂⁰ − f₁⁰ ≥ δ/2 on [−δ^(2/3), δ^(2/3)].
- **(Q3)** ‖δ^(1/2)(f_i⁰)''(δX) − b1_{i=2}φ''(X)‖_{L²(|X| ≤ δ^(-1/4))} ≤ ω, i = 1, 2.

> **Proposition 8.1.** There are C_* ≥ 1 and ε_* ∈ (0,1), depending only on α, θ, φ, r₀, A₀, with the following property. Let (Q) hold with δ ≤ ε_* and ω ≤ ε_*, put
>
>  Λ = min(δ^(-α²/10), ω^(-1/4)),
>
> and let Λ^(-1) ≤ |b| ≤ 1. Then there is no H² patch solution z on [0, C_*δ^(2α) log Λ] with initial datum z⁰ and sup_t ‖zᵗ‖_Ḣ² ≤ Λ.

With n = 1/δ: a bump of Ḣ²-size |b|‖φ''‖_{L²}, which may be as small as Λ^(-1)‖φ''‖_{L²}, at frequency ~ n next to a gap ~ 1/n forces the Ḣ² norm above Λ within the time C_*n^(-2α) log Λ, unless the solution ends before. If ω ≤ Cδ^κ for some κ > 0, then Λ ≥ cn^μ with μ = min(α²/10, κ/4). The exponents are explicit but not optimised, and they are very small: α²/10 ≤ 1/360, so even Λ = 10 needs n ≥ 10^360. The result is an asymptotic statement, not a practical estimate.
The constants C_*, ε_* come from finitely many elementary estimates; they could be computed, but we have not done this.

### 8.2. Proof of Proposition 8.1

C denotes constants ≥ 1 that depend only on α, θ, φ, r₀, A₀. "For δ small" means: for δ, ω ≤ ε_*, with ε_* depending on the same quantities. Put M = Λ. So M ≤ δ^(-α²/10) and M ≤ ω^(-1/4), and M ≥ ε_*^(-α²/10) is as large as we like. We use freely that M^k(log(1/δ))^kδ^η ≤ 1 for δ small if η > kα²/10.

#### Step A. The dual function

As s² > 0 at k_* and ξs(ξ) is continuous there, we can fix η > 0, depending only on α and θ, such that s² > 0 on B = [k_*−η, k_*+η] ⊂ (0,∞) and

 ρ₁ ≤ (5/4)ρ₀, where ρ₀ = min_B ξs(ξ) > 0, ρ₁ = max_B ξs(ξ).

Fix χ_B ∈ C_c^∞(k_*−η, k_*+η), 0 ≤ χ_B ≤ 1, χ_B ≢ 0, and put c₁ = (1/π)∫ξ²|φ̂|²χ_B dξ, c₂ = ((1/π)∫|φ̂|²χ_B² dξ)^(1/2). Both are positive, since φ̂ is real-analytic and φ̂ ≢ 0. Define τ₁ > 0 by

(8.1) |b| c₁ cosh(ρ₀τ₁) = 4c₂M

(possible, since |b| ≤ 1 and M is large). Then e^{ρ₀τ₁} ≤ 8c₂M/(c₁|b|) ≤ CM², hence τ₁ ≤ C log M and e^{ρ₁τ₁} ≤ (CM²)^(5/4) ≤ CM^(5/2). Put

 T = δ^(2α)τ₁ ≤ C_*δ^(2α) log Λ ≤ Cδ^(2α) log(1/δ);

this fixes C_*. It suffices to show that there is no H² patch solution on [0,T] with datum z⁰ and ‖zᵗ‖_Ḣ² ≤ M. **Suppose that z is one.**

Let Ψ₂ be the real function given by Ψ̂₂(−ξ) = −χ_B(ξ) conj(φ̂(ξ)) e^{iξm₀(ξ)τ₁} for ξ > 0 and Ψ̂₂(ξ) = conj(Ψ̂₂(−ξ)), let Ψ = (0,Ψ₂), and for τ ∈ [0,τ₁] let ψ(·,τ) = (ψ₁,ψ₂) be given by

 ψ̂(ξ,τ) = exp(iξ𝒜(ξ)^⊤(τ₁−τ)) Ψ̂(ξ).

ψ is real and smooth, ψ̂(·,τ) is supported in ±supp χ_B, and ψ(τ₁) = Ψ. Since 𝒜_ik = −σ_kθ_kK̂_ik + λ_i^∞1_{i=k} (p, q and 𝒜 are even in ξ), ∂_τψ̂ = −iξ𝒜^⊤ψ̂ means

(8.2) ∂_τψ_k = σ_kθ_k Σ_i K_ik∗ψ_i' − λ_k^∞ψ_k'.

We need two facts:

(8.3) 𝒩(τ) := Σ_i (‖⟨X⟩³ψ_i‖_{L²} + ‖⟨X⟩³ψ_i'‖_{L²}) + Σ_{i,k} ‖⟨X⟩³(K_ik∗ψ_i')‖_{L²} ≤ C(1+τ₁)³e^{ρ₁(τ₁−τ)}, and ‖Ψ₂‖_{L²} = c₂;

(8.4) ∫φ''ψ₂(·,0) dX = (1/π)∫ξ²|φ̂|²χ_B cosh(ξsτ₁) dξ ≥ c₁ cosh(ρ₀τ₁).

*Proof.* (8.3): multiplication by ⟨X⟩³ costs at most three ξ-derivatives. The Fourier transforms of ψ_i, ψ_i', K_ik∗ψ_i' are ψ̂_i, iξψ̂_i, iξK̂_ikψ̂_i, with factors that are smooth near ±B. On B, with τ' = τ₁−τ ∈ [0,τ₁],
exp(iξ𝒜^⊤τ') = e^{iξm₀τ'}[cosh(ξsτ')Id + i s^(-1)sinh(ξsτ')N^⊤] (as (N^⊤)² = −s²Id), so its j-th ξ-derivative is at most C_j(1+τ₁)^je^{ρ₁τ'}, and the j-th derivative of Ψ̂ is at most C_j(1+τ₁)^j. Leibniz' rule gives (8.3). ‖Ψ₂‖² = (1/2π)∫|Ψ̂₂|² = (1/π)∫|φ̂|²χ_B² = c₂².
(8.4): by Parseval the left side is (1/2π)∫(−ξ²)φ̂(ξ)ψ̂₂(−ξ,0)dξ = (1/π)Re∫_B(−ξ²)φ̂(ξ)ψ̂₂(−ξ,0)dξ. For ξ ∈ B, ψ̂(−ξ,0) = exp(−iξ𝒜^⊤τ₁)Ψ̂(−ξ). As (N^⊤)₂₂ = −n₀, its second component is −χ_B conj(φ̂)[cosh(ξsτ₁) + i(n₀/s)sinh(ξsτ₁)], and n₀/s is real. ∎

#### Step B. The a-priori quantities, with rates

We take δ so small that T ≤ 1 (as (F3) requires), and that UT + 2δ^(1/2) ≤ r/2 and T^(2/3) ≤ r/2 for the number r = r(r₀,A₀) of (B2). Lemmas 3.2 and 3.3 and the formulas (3.4)–(3.6) hold for each single solution as soon as the statement of Lemma 3.1, up to (3.1), holds for it; they contain no limit in j.

**(B1)** The proof of (F3) bounds U by α, θ and ‖z⁰‖_L∞ alone, so U ≤ C. Also ℓ_* ≤ CM², by (1.4).

**(B2)** Lemma 3.1 holds for z on [0,T], for δ small, with r₁ = min(r₀, (64A₀)^(-2)) and r = r₁/2. Its proof uses |(f_i⁰)'| ≤ 1/32 on [−r₁,r₁] (true, since |(f_i⁰)'(x)| ≤ A₀δ^(1/4) + A₀|x|^(1/2)), |f_i⁰(0)| ≤ r₁/32 (true, since |f_i⁰(0)| ≤ 2δ), and only one condition on the
length of the time interval, 2UT ≤ ε₀ℓ₀/4 with ℓ₀ = min(r₁/4, ε₀²/M²). This is TM² ≤ 1/C, which holds for δ small. So r depends on r₀, A₀ only, and constants C(r) are constants C.

**(B3)** S := max_i sup{|∂_xf_i(x,t)| : 0 ≤ t ≤ T, |x| ≤ UT+2δ^(1/2)} ≤ Cδ^(α/2). Indeed, part (iv) of the proof of Lemma 3.1 shows |∂_xf_i(x,t)| ≤ sup_{|y| ≤ |x|+h}|(f_i⁰)'(y)| + 8UT/h + 2Mh^(1/2) for |x| ≤ r/2, 0 < h ≤ r/2. With h = T^(2/3) and |(f_i⁰)'(y)| ≤ A₀δ^(1/4) + A₀|y|^(1/2) this gives
 S ≤ A₀δ^(1/4) + A₀(UT+2δ^(1/2)+T^(2/3))^(1/2) + 8UT^(1/3) + 2MT^(1/3) ≤ C(δ^(1/4) + MT^(1/3)),
and MT^(1/3) ≤ Cδ^(2α/3−α²/10)(log(1/δ))^(1/3) with 2α/3 − α²/10 > α/2; also 1/4 > α/2.

**(B4)** *The gap.* Let dc/dt = u₁(c,f₁(c,t),t), c(0) = 0, so |c| ≤ UT ≤ r/4. Then for all t ∈ [0,T]

(8.5) |δ^(-1)(f₂−f₁)(c(t),t) − 1| ≤ Cδ^(α/3); (f₂−f₁)(x,t) ≥ δ/4 if |x−c(t)| ≤ ½δ^(2/3); |∂_x(f₂−f₁)(c(t),t)| ≤ 8Mδ^(1/3).

*Proof.* Let x(·) be c(·) on [0,T], or a solution of dx/dt = u₁(x,f₁(x,t),t) on [0,t_*], t_* ≤ T, with |x(t_*)−c(t_*)| ≤ ½δ^(2/3). For every t_* ∈ [0,T] and every x_* with |x_*−c(t_*)| ≤ ½δ^(2/3) there is such a solution with x(t_*) = x_*:
solve backwards from x_* (Peano); the solution stays in |x| ≤ 2UT+½δ^(2/3) < r. So it suffices to estimate the gap along these curves.

(i) y = |x−c| satisfies |dy/dt| ≤ Cy^(1−2α) where y > 0 (F1). As in Lemma 3.5, y(t)^(2α) ≤ (½δ^(2/3))^(2α) + CT ≤ (δ^(2/3))^(2α) for δ small, because T ≤ Cδ^(2α) log(1/δ) is much smaller than δ^(4α/3). So |x(t)−c(t)| ≤ δ^(2/3) on [0,t_*], in particular |x(0)| ≤ δ^(2/3).

(ii) Let g⁰ = f₂⁰−f₁⁰, so ‖(g⁰)''‖_{L²} ≤ 2A₀ and g⁰(0) ≤ 2δ. From 0 ≤ g⁰(±δ^(2/3)) ≤ 2δ ± (g⁰)'(0)δ^(2/3) + 2A₀δ we get |(g⁰)'(0)| ≤ (2+2A₀)δ^(1/3), hence g⁰ ≤ C₀δ on [−δ^(2/3),δ^(2/3)] with C₀ = 4+4A₀. So G(t) := (f₂−f₁)(x(t),t) satisfies δ/2 ≤ G(0) ≤ C₀δ.

(iii) As long as 0 < G ≤ 2C₀δ we have |dG/dt| ≤ εG^(1−2α) with ε ≤ Cδ^(α/2). To see this, use the formula for dG/dt in the proof of Lemma 3.5 and argue as in the proof of Lemma 3.4, with the integral over x' split at |x−x'| = δ^(1/2). For |x−x'| ≤ δ^(1/2) we have |x'| ≤ UT+2δ^(1/2), so |f_k'(x')| ≤ S. This gives
 |dG/dt| ≤ C{S G^(1−2α) + δ^(-α)G + ℓ_*G}, and G ≤ (2C₀δ)^(2α)G^(1−2α). So ε ≤ C(S + δ^α + M²δ^(2α)) ≤ Cδ^(α/2).

(iv) So |G(t)^(2α) − G(0)^(2α)| ≤ 2αεT ≤ Cδ^(2α)·δ^(α/2)log(1/δ) as long as 0 < G ≤ 2C₀δ. For δ small this keeps G in [δ/4, (3/2)C₀δ], so the condition is never violated and the estimate holds on [0,t_*]. This is the second claim of (8.5). For x = c we have |G(0)/δ−1| ≤ A₀δ^(1/4) by (Q2), and the first claim follows. The third follows from the second as in Lemma 3.5 (paragraph *Slope*). ∎

**(B5)** *Rescaled quantities.* Let F_i, W_i, J, D_ik, Λ_i(X), Q_ik be as in Step 4 (Λ_i(X) is not to be confused with the number Λ = M). Put R = δ^(-α/16), R₂ = δ^(-α/4). For δ small, 4R ≤ R₂ ≤ δ^(-1/2), 2R ≤ δ^(-1/4) and 2Rδ ≤ ½δ^(2/3). For all τ ∈ [0,τ₁], by (3.10), (B3) and (8.5):

(8.6) ‖W_i‖_{L²(J)} ≤ 2M; |F_i'| ≤ 1/4 and |F_i'(X)−F_i'(X')| ≤ 2M(δ|X−X'|)^(1/2) on J; |F₂'−F₁'|(X) ≤ 8Mδ^(1/3) + 4M(δ|X|)^(1/2) on J;
 for |X|, |X'| ≤ R₂: |D_ii(X,X')| ≤ Cδ^(α/2)|X−X'|, |D_21(X,X')−1| + |D_12(X,X')+1| ≤ C(δ^(α/2)R₂ + δ^(α/3)) ≤ Cδ^(α/4).

#### Step C. The pairing

Let χ ∈ C_c^∞(−2,2), 0 ≤ χ ≤ 1, χ = 1 on [−1,1], χ_R(X) = χ(X/R), ψ̃_i = χ_Rψ_i, and

 P(τ) = Σ_i ∫W_i(X,τ)ψ̃_i(X,τ)dX (W_i = 0 outside J).

On c(t) + δ supp ψ̃_i the gap is at least δ/4, by (8.5). So the proof of Lemma 3.6 applies. For test functions that depend smoothly on τ it gives the additional term ∫W_i∂_τψ̃_i. With (8.2), P ∈ C¹([0,τ₁]) and

(8.7) P' = Σ_k∫W_kE_k dX + Σ_{i,k}σ_kθ_k∫ψ̃_i'Q_ik dX + Σ_ie_i,

 E_k = Σ_iσ_kθ_k(χ_R·(K_ik∗ψ_i') − k̃_ik) + (Λ_kψ̃_k' − λ_k^∞χ_Rψ_k'), k̃_ik(X') = 1_J(X')∫ψ̃_i'(X)K(X−X',D_ik(X,X'))dX.

**Claim.**

(8.8) |P'(τ)| ≤ CMδ^(α²/2)𝒩(τ).

*Proof.* Note ‖⟨X⟩²ψ̃_i'‖_{L²} + ‖⟨X⟩ψ̃_i'‖_{L¹} ≤ C𝒩, ∫ψ̃_i' = 0, and |X| ≤ 2R ≤ R₂/2 on supp ψ̃_i.

(1) *Kernels.* Write χ_R·(K_ik∗ψ_i') − k̃_ik = [K_ik∗ψ̃_i' − k̃_ik] + K_ik∗((1−χ_R)ψ_i)' − (1−χ_R)(K_ik∗ψ_i').
The last term has L²-norm ≤ R^(-3)𝒩. As |ξK̂_ik(ξ)| ≤ C|ξ|^(2α) ≤ C(1+|ξ|), the second has L²-norm ≤ C‖(1−χ_R)ψ_i‖_{H¹} ≤ CR^(-3)𝒩. For the bracket let first |X'| ≤ R₂. By (8.6),

(8.9) |K(X−X',D_ii)−K₀(X−X')| ≤ Cδ^α|X−X'|^(-2α), |K(X−X',D_ik)−K₁(X−X')| ≤ Cδ^(α/4)⟨X−X'⟩^(-1−2α) (i ≠ k),

so by Young's inequality its L²(|X'| ≤ R₂)-norm is at most C(δ^αR₂^(1−2α) + δ^(α/4))‖ψ̃_i'‖_{L²} ≤ Cδ^(α/4)𝒩. For |X'| > R₂ use ∫ψ̃_i' = 0: subtract K(−X',D_ik(0,X')), respectively K_ik(−X'), under the integral. As in (3.14), the differences are at most C|X||X'|^(-1−2α)
(the segment has length ≤ 2|X| and first coordinate ≥ |X'|/2 in absolute value). So |k̃_ik(X')| + |K_ik∗ψ̃_i'(X')| ≤ C|X'|^(-1−2α)𝒩, with L²(|X'| > R₂)-norm ≤ CR₂^(-1/2−2α)𝒩. Together,

 ‖χ_R·(K_ik∗ψ_i') − k̃_ik‖_{L²(ℝ)} ≤ C(R^(-3) + δ^(α/4) + R₂^(-1/2−2α))𝒩 ≤ Cδ^(α²/2)𝒩.

(2) *The coefficients Λ_k.* For |X| ≤ 2R we show |Λ_i(X)−λ_i^∞| ≤ C⟨X⟩δ^(α²/2). For every X, λ_i^∞ = Σ_kσ_kθ_k∫_ℝ[K_ik(X−X')−K_1k(X')]dX': the integrals converge absolutely, for i = 1 they vanish (translation), and for i = 2 the value was computed in (3.13b). In Λ_i(X)−λ_i^∞ the part |X'| ≤ R₂ is at most
C(δ^αR₂^(1−2α)+δ^(α/4)) ≤ Cδ^(α/4), by (8.9) at (X,X') and at (0,X') (recall K(X',·) = K(−X',·)). For |X'| > R₂ both integrands are at most C⟨X⟩|X'|^(-1−2α), as in (3.14) (now |F_i(X)| ≤ 2+|X| enters), so this part is at most C⟨X⟩R₂^(-2α) = C⟨X⟩δ^(α²/2). Since Λ_kψ̃_k' − λ_k^∞χ_Rψ_k' = (Λ_k−λ_k^∞)ψ̃_k' + λ_k^∞R^(-1)χ'(X/R)ψ_k,
its L²-norm is at most C(δ^(α²/2) + R^(-3))𝒩 ≤ Cδ^(α²/2)𝒩. With (1) and ‖W_k‖ ≤ 2M, the first sum in (8.7) is at most CMδ^(α²/2)𝒩.

(3) *The quadratic terms.* Let p_ik = F_k'(X')−F_i'(X), |X| ≤ 2R, X' ∈ J. By (8.6), p_ii² ≤ 4M²δ|X−X'| and p_ik² ≤ CM²(δ^(2/3) + δ|X| + δ|X−X'|) for i ≠ k. *Part |X'| ≤ 4R of Q_ik:* for i = k, |∂_YK(X−X',D_ii)| ≤ C|X−X'|^(-1−2α), so it is at most CM²δ^(1/2)R^(1−2α). For i ≠ k, |D_ik| ≥ 1/2 and
|∂_YK| ≤ C⟨X−X'⟩^(-1−2α), so it is at most CM²δ^(-1/2)(δ^(2/3)+δR). Both are ≤ CM²δ^(1/6).
*Part |X'| > 4R,* Q^{far}, as in (3.13c). Here |X'| ≥ 2|X|, so p_ik(X,X')² ≤ CM²(δ^(2/3)+δ|X'|), and |p_ik(X,X')²−p_ik(0,X')²| ≤ |F_i'(X)−F_i'(0)|(|p_ik(X,X')|+|p_ik(0,X')|) ≤ CM²(δ|X|)^(1/2)(δ^(1/3)+(δ|X'|)^(1/2)). Moreover |∂_YK(−X',D_ik(0,X'))| ≤ C|X'|^(-1−2α) and, as in (3.14),
|∂_YK(X−X',D_ik(X,X'))−∂_YK(−X',D_ik(0,X'))| ≤ C|X||X'|^(-2−2α). So |Q^{far}(X)−Q^{far}(0)| is at most

 CM²⟨X⟩ δ^(-1/2)∫_{4R<|X'|<2r/δ}{|X'|^(-2−2α)(δ^(2/3)+δ|X'|) + δ^(1/2)|X'|^(-1−2α)(δ^(1/3)+δ^(1/2)|X'|^(1/2))}dX' ≤ CM²⟨X⟩(δ^(1/6)+δ^(1/2)+δ^(1/3)+δ^(2α)).

As ∫ψ̃_i' = 0, only this difference enters. Since 1/6 ≥ α, the second sum in (8.7) is at most CM²δ^α𝒩.

(4) *The terms e_i.* From the formula for e_i in the proof of Lemma 3.6, with |F_i(X)| ≤ 2+|X|, |F_i'(X)−F_i'(0)| ≤ 2M(δ|X|)^(1/2) and ℓ_* ≤ CM²: |e_i| ≤ CM³δ^(2α)𝒩.

By M ≤ δ^(-α²/10), M²δ^α ≤ Mδ^(α−α²/10) ≤ Mδ^(α²/2) and M³δ^(2α) ≤ Mδ^(2α−α²/5) ≤ Mδ^(α²/2). ∎

#### Step D. Conclusion

At τ = 0 we have c(0) = 0 and W_i(X,0) = δ^(1/2)(f_i⁰)''(δX). As supp ψ̃_i ⊂ {|X| ≤ 2R} ⊂ {|X| ≤ δ^(-1/4)} and χ_R = 1 on supp φ, (Q3) gives |P(0) − b∫φ''ψ₂(·,0)dX| ≤ Cω𝒩(0). At τ = τ₁, |P(τ₁)| ≤ ‖W₂(τ₁)‖_{L²}‖Ψ₂‖_{L²} ≤ 2c₂M. So by (8.1), (8.4), (8.8) and (8.3)

 4c₂M ≤ |b ∫φ''ψ₂(·,0)dX| ≤ |P(τ₁)| + ∫₀^{τ₁}|P'|dτ + Cω𝒩(0) ≤ 2c₂M + C(Mδ^(α²/2) + ω)(1+τ₁)³e^{ρ₁τ₁}.

By Step A, (1+τ₁)³e^{ρ₁τ₁} ≤ C(1+log M)³M^(5/2) ≤ CM³. Hence 2c₂ ≤ C(M³δ^(α²/2) + M²ω) ≤ C(δ^(α²/5) + ω^(1/2)), since M ≤ δ^(-α²/10) and M ≤ ω^(-1/4). This is false for δ, ω ≤ ε_* if ε_* is small enough. ∎

### 8.3. Consequences for the Theorem

> **Corollary 8.2.** Let z⁰ be a touching pair in the normal form of Section 4, θ₁θ₂ > 0. C_* is the constant of Proposition 8.1; by Step A it depends only on α, θ, φ.
>
> **(a)** Let ω(δ) = max_i‖(f_i⁰)''‖_{L²(−δ^(3/4),δ^(3/4))} and Λ(δ) = min(δ^(-α²/10), ω(δ)^(-1/4)), so Λ(δ) → ∞ as δ → 0. For all small δ > 0 the separated pair z^δ of Section 4.1 with b = 1/Λ(δ) satisfies ‖Ψ_δ∘z̃₂ − z̃₂‖_{H²(𝕋)} ≤ C(z⁰,φ)/Λ(δ), and its solution z_δ on [0,T_δ) from Theorem 1.6 satisfies
>
>  sup{‖z_δᵗ‖_Ḣ² : 0 ≤ t < T_δ, t ≤ C_*δ^(2α) log Λ(δ)} > Λ(δ).
>
> If the curvature of both curves is bounded near the contact point, then Λ(δ) = δ^(-α²/10) for all small δ.
>
> **(b)** In Section 4.2 let ω_k = ‖(f₁⁰)''‖_{L²(0,2x_k)} + ‖(f₂^♯)''‖_{L²(0,2x_k)} and Λ_k = min(δ_k^(-α²/10), ω_k^(-1/4)). If (x_k) is admissible and b_kΛ_k ≥ 1 for infinitely many k, then the touching pair z̄ has no H² patch solution on [0,T), for any T > 0.
>
> **(c)** Let z₁⁰, z₂⁰ be the unit circles with centres (0,−1) and (0,1). Let g(x) = 2 − 2(1−x²)^(1/2), x₁ = 2^(-16), x_{k+1} = x_k² (so x_k = 2^(-2^(k+3))), δ_k = g(x_k), and let z̄₂ be z₂⁰ with its lowest arc y = 1−(1−x²)^(1/2) replaced near 0 by
>
>  y = 1 − (1−x²)^(1/2) + ε₂ Σ_{k≥1} 2^(-k) δ_k^(3/2) φ((x−x_k)/δ_k).
>
> For all small ε₂ > 0, (z₁⁰, z̄₂) is a touching pair that has no H² patch solution on [0,T), for any T > 0, any α ∈ (0,1/6] and any θ₁, θ₂ with θ₁θ₂ > 0. How small ε₂ has to be depends only on φ. The H²-distance of (z₁⁰, z̄₂) from the pair of circles tends to 0 as ε₂ → 0.

(If ω(δ) or ω_k vanishes, the minimum is the other entry; in Proposition 8.1 one can then take any small positive ω.)

*Proof.* (a) ω(δ) → 0 because (f_i⁰)'' ∈ L². The bound for Ψ_δ∘z̃₂ − z̃₂ is in Section 4.1, as δ ≤ 1/Λ(δ). We check (Q) for z^δ with r₀/2 in place of r₀ and ω = ω(δ); A₀ depends on z⁰, V and φ, and δ^(2/3) ≤ r₀/2 for small δ. (Q0): (H0) was checked in 4.1; f₁(0) = 0; ‖f_i''‖_{L²} ≤ ‖(f_i⁰)''‖_{L²(−r₀,r₀)} + ‖φ''‖_{L²}; ‖z^δ‖_L∞ ≤ ‖z⁰‖_L∞ + C(V). (Q1): f₁'(0) = 0, f₂'(0) = bδ^(1/2)φ'(0). (Q2): f₂(0) = δ + bδ^(3/2)φ(0), and the gap is ≥ δ − bδ^(3/2) ≥ δ/2.
(Q3): the difference is δ^(1/2)(f_i⁰)''(δX), with L²(|X| ≤ δ^(-1/4))-norm ‖(f_i⁰)''‖_{L²(|x| ≤ δ^(3/4))} ≤ ω(δ). So Proposition 8.1 applies for small δ. If T_δ > C_*δ^(2α) log Λ(δ), it gives the claim. Otherwise T_δ < ∞ and the supremum is ∞ by (1.8). If the curvature is bounded near 0, then ω(δ) ≤ Cδ^(3/8), so ω(δ)^(-1/4) ≥ cδ^(-3/32) > δ^(-α²/10) for small δ, as α²/10 ≤ 1/360.

(b) Let k be one of these indices, k large. Translate (x_k, f₁⁰(x_k)) to the origin. We check (Q) with r₀/4 in place of r₀, δ = δ_k, b = b_k, ω = ω_k and A₀ independent of k. By (4.2), δ_k^(2/3) ≤ x_k/4 ≤ r₀/32 < r₀/4.
(Q0): the box of half-width r₀/4 about (x_k,f₁⁰(x_k)) lies in Q_{r₀/2}, where the curves are graphs. For |x−x_k| ≤ r₀/4 (so |x| ≤ 3r₀/8) we have |f_i(x)| ≤ |x|/16 + ε₁x² + max_l δ_l ≤ (3/128 + 9/128 + 1/181)r₀ and |f₁⁰(x_k)| ≤ r₀/128, so |f_i(x)−f₁⁰(x_k)| ≤ r₀/8. The bound for ‖f_i''‖_{L²} is in 4.2.
(Q1): f₁⁰ and f₂^♯ have derivative 0 at 0, so their derivatives at x_k are at most Cx_k^(1/2), and ε₁x_k² ≤ δ_k gives x_k^(1/2) ≤ (δ_k/ε₁)^(1/4); the bump contributes at most b_kδ_k^(1/2)|φ'(0)|. (ε₁ is fixed, so A₀ may depend on it.)
(Q2): the gap at x_k is δ_k + b_kδ_k^(3/2)φ(0), and for |x−x_k| ≤ δ_k^(2/3) it is at least (2/3)δ_k − b_kδ_k^(3/2) ≥ δ_k/2, by (4.2) and b_k ≤ 1/8.
(Q3): {|x−x_k| ≤ δ_k^(3/4)} ⊂ {|x−x_k| ≤ δ_k^(2/3)} ⊂ [3x_k/4,5x_k/4] ⊂ (0,2x_k) meets no other bump, and β_k contributes exactly b_kφ''. So the left side is at most ω_k.
As δ_k, ω_k → 0 and 1/Λ_k ≤ b_k ≤ 1, Proposition 8.1 applies for large k: there is no H² patch solution with datum z̄ on [0, C_*δ_k^(2α) log Λ_k] with Ḣ² norm ≤ Λ_k. The lengths of these intervals tend to 0 and Λ_k → ∞. A solution on [0,T) would have bounded Ḣ² norm on [0,T/2], which is a contradiction.

(c) Here x² ≤ g(x) ≤ 2x² for |x| ≤ 1. The first perturbation ε₁x²χ₀ in 4.2 served only to have g^♯ ≥ ε₁x². It is not needed now: take f₂^♯ = f₂⁰, and 1 in place of ε₁ in the check of (Q1). The slope of the circles is ≤ 1/16 for |x| ≤ 1/17, so the normal form holds with r₀ = 1/34. The sequence (x_k) is admissible: x_k ≤ 2^(-16) ≤ r₀/8; x_{k+1} = x_k² ≤ x_k/4; δ_k^(2/3) ≤ 2x_k^(4/3) ≤ x_k/4, since x_k ≤ 2^(-9); and since g is increasing on [0,1],
g(x) ≥ (x_k−δ_k^(2/3))² ≥ x_k²(1−2x_k^(1/3))² ≥ (2/3)g(x_k) for |x−x_k| ≤ δ_k^(2/3), because g(x_k) ≤ x_k²(1+x_k²). The curvature is bounded, so ω_k ≤ Cx_k^(1/2), and for large k Λ_k = δ_k^(-α²/10) ≥ ½x_k^(-α²/5) = ½·2^(2^(k+3)α²/5). As b_k = 2^(-k)ε₂, this gives b_kΛ_k ≥ ½ε₂2^(2^(k+3)α²/5 − k) → ∞, for every α > 0. Now apply (b). The datum depends neither on α nor on θ. The remaining statements are in 4.2;
the smallness conditions on ε₂ there involve only the circles and φ. ∎

*Second proof of the Theorem.* Part (a) of the Theorem follows from Corollary 8.2(a), because Λ(δ) → ∞, C_*δ^(2α) log Λ(δ) → 0 and z^δ → z⁰ in H². For part (b) choose the x_k one after another so small that (4.2), x_{k+1} ≤ x_k/4 and Λ_k ≥ 1/b_k hold. This is possible for every z⁰, since Λ_k depends only on x_k and tends to ∞ as x_k → 0. Then Corollary 8.2(b) applies. No condition involves the later points of the sequence, so no induction over continuations is needed.

*Numerical checks* (not part of the proof) of the dual identity, of the pairing along the nonlinear flow, of the explicit datum and of the exponents: Section 6, items 8–12.
