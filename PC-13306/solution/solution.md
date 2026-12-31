# Same-sign exterior contacts make the H² patch problem for modified SQG locally ill-posed

Problem: PC-13306. Equation, theorem and definition numbers "(1.x)", "Theorem 1.6", "Definition 1.5" refer to
J. Jeon, A. Zlatoš, *Well-Posedness and Finite Time Singularity for Touching g-SQG Patches on the Plane*, arXiv:2509.01687 [JZ].

---

## 0. Result

Two patches, strengths θ₁, θ₂ ≠ 0, boundaries z = (z₁, z₂) ∈ PSC(ℝ²)², Ω_i = Ω(z_i). ‖z‖\_Ḣ² = max_i ‖z_i‖\_Ḣ² is the L²-norm of the curvature. "H² patch solution" is meant exactly as in
Definition 1.5, with the Fréchet metric d_F. A *touching pair* is a pair z⁰ = (z₁⁰, z₂⁰) of positive simple closed H² curves with Ω₁ ∩ Ω₂ = ∅ and im z₁⁰ ∩ im z₂⁰ ≠ ∅. The *H²-distance* of two closed curves γ, γ′ is
inf_{s∈𝕋} ‖γ̃ − γ̃′(·+s)‖\_{H²(𝕋;ℝ²)} with constant-speed parametrisations γ̃, γ̃′; for pairs of curves take the maximum. "z⁰ₙ → z⁰ in H²" refers to this distance.

> **Theorem.** Let 0 < α ≤ 1/6 and θ₁θ₂ > 0, and let z⁰ be **any** touching pair.
>
> **(a) Norm inflation.** There are pairs z⁰ₙ of positive simple closed H² curves with disjoint interiors and Δ(z⁰ₙ,₁, z⁰ₙ,₂) > 0, such that z⁰ₙ → z⁰ in H² and the unique H² patch solutions
> zₙ : [0, Tₙ) → PSC(ℝ²)² given by Theorem 1.6 satisfy
>  sup { ‖zₙᵗ‖\_Ḣ² : 0 ≤ t < Tₙ, t ≤ 1/n } > n  for every n.
> So the data-to-solution map H² → L^∞\_tḢ², which Theorem 1.6 defines on separated pairs, is not locally bounded at z⁰, however short the time interval.
>
> **(b) Non-existence.** For every ε > 0 there is a touching pair z̄⁰ with H²-distance less than ε from z⁰ for which there is **no** H² patch solution on [0, T) with initial datum z̄⁰, for any T > 0.

So admitting a same-sign exterior contact does cause local ill-posedness in H²:

- *Local existence* fails for a set of touching pairs that is dense in the set of all touching pairs with respect to the H²-distance. This is (b), and it alone answers the question.
- *Continuous dependence* in the H² topology fails at every touching pair z⁰. Either z⁰ has no H² patch solution, or it has one, z, on some [0,T). In the second case ‖zᵗ‖\_Ḣ² is bounded on [0,T′] for every T′ < T by Definition 1.5,
 whereas sup{‖zₙᵗ‖\_Ḣ² : t < Tₙ, t ≤ T′} → ∞ by (a). So zₙ does not converge to z in L^∞((0,T′);Ḣ²) for any T′ > 0, although z⁰ₙ → z⁰ in H². Nothing is claimed about weaker metrics such as d_F (Section 7).

Part (b) does not use Theorem 1.6. It excludes *all* solutions in the sense of Definition 1.5, including those whose boundaries might cross for t > 0 (Remark 1 after Definition 1.5). (Added for the submission: equivalently, every patch solution z of Definition 1.5 with initial datum z̄⁰ on an interval [0, T) has sup_{t∈[0,δ]} ‖zᵗ‖\_Ḣ² = ∞ for every δ ∈ (0, T). This is strong ill-posedness in the sense of Kiselev–Luo [arXiv:2306.04193, Theorems 1.2 and 1.4], with the solution notion of Definition 1.5 in place of theirs.)

**Remark (the same-sign contact is what causes the failure).** For the data covered by Theorem 1.6, which include exterior contacts with θ₁θ₂ < 0, neither (a) nor (b) can occur. Existence is Theorem 1.6. For
the norm, the proof of Proposition 5.2 in [JZ] (with Lemma 5.1 and Proposition 4.7 there) gives sup_{[0,T₀]} L(zᵗ) ≤ M₀ with T₀ > 0 and M₀ depending only on α, |θ|, L(z⁰) and an upper bound for the areas. Here
L ≥ 2‖z‖²_Ḣ² is the functional (1.11) of [JZ]; it contains the distance between two patches in exterior position only if θ₁θ₂ > 0. So for θ₁θ₂ < 0, L is bounded along every sequence of pairs with disjoint interiors that converges
in H² to a touching pair (the other two terms in (1.11) stay bounded because the limit curves are simple), and the Ḣ² norms of the solutions stay bounded on a common time interval. In particular the curves z̄⁰ of (b) do have a unique H² patch solution if one of the two strengths changes sign. (Read off from [JZ], not re-proved here, and not used below.)

**Quantitative form.** Sections 2–4 prove the Theorem by a compactness argument, without rates. Section 8 gives a second, direct proof with explicit powers of the gap δ. It also gives a rate in (a) and an explicit example for (b): two touching unit discs, one of them with an explicit sequence of small bumps; the same example works for all α ∈ (0,1/6] and all θ₁θ₂ > 0 (Corollary 8.2(c)).

**How to read.** Each of the two proofs is complete. First proof: Sections 1–4. Second proof: Section 1; hypothesis (H0) of Section 2; Steps 1–4 of Section 3; from Step 5 only the notation, the estimate (3.14) and the value of λ₂^∞; the algebra of Step 6; the constructions of Section 4; Section 8. Sections 5 and 6 are not used in either proof.

**Idea.** We perturb a contact so that near it the two boundaries are separated by a small gap δ. Being H², they are flat at scale δ. A gap of width δ between
two half-planes of strengths of the *same* sign has a Rayleigh-type instability at wavelength ~ δ with growth rate ~ δ^(-2α). A solution with
‖z‖\_Ḣ² ≤ M is, after zooming by δ in space and δ^(2α) in time, a perturbation of the flat strip of relative size M δ^(1/2). In the limit δ → 0 its
rescaled curvature solves the *linear* strip equation, stays bounded by 2M, and carries the unstable mode of the initial bump. For large rescaled
time this is a contradiction.

---

## 1. Conventions

K(x) = κ₀|x|^(-2α), κ₀ = c_α/(2α). For z ∈ PSC(ℝ²)², u(z; ·) is given by (1.5). If the z_i are C¹, Green's theorem gives for all x ∈ ℝ²

(1.1') u(z; x) = Σ_i θ_i ∮ K(x − z_i(s)) ∂\_s z_i(s) ds.

*Sign.* (1.6) in [JZ] has a minus sign here, which is inconsistent with (1.5): ∇^⊥K(x) = −c_α x^⊥/|x|^(2+2α). (Checked numerically,
`num/check_sign_kernel.py`.) In their later paper arXiv:2512.16128, (1.3), the same authors define K with the opposite sign, which is consistent with (1.5). With the minus sign, θ is replaced by −θ. Only θ₁θ₂ > 0 is used below, so the Theorem holds under either convention.

Q_r = [−r, r]². C denotes constants depending only on α, θ₁, θ₂; further dependence is indicated. σ₁ = −1, σ₂ = +1. Points are written (x, y), and
K(X, Y) = κ₀(X²+Y²)^(-α). We use, for X ≠ 0,

(1.2') K(X,Y) ≤ κ₀|X|^(-2α), |∇K(X,Y)| ≤ C(X²+Y²)^(-1/2-α), |D²K(X,Y)| ≤ C(X²+Y²)^(-1-α), |∂\_YK(X,Y)| ≤ C|Y|(X²+Y²)^(-1-α).

**Facts.**

- **(F1)** If |Ω_i| ≤ A then |u(z;·)| ≤ C A^(1/2-α). Always |u(z;x) − u(z;x')| ≤ C|x−x'|^(1−2α), and
 |u(z;x) − u(z';x)| ≤ C Σ_i |Ω(z_i) △ Ω(z_i')|^(1/2−α). (The kernel in (1.5) is bounded by |x|^(-1-2α), its gradient by C|x|^(-2-2α); split at
 |x−y| = 2|x−x'|, and use rearrangement.)
- **(F2)** If γ, γ' ∈ PSC(ℝ²), d_F(γ,γ') < ε, then Ω(γ) △ Ω(γ') lies in the ε-neighbourhood of im γ (a point farther away has the same winding
 number for both, by the linear homotopy). Hence |Ω(γ) △ Ω(γ')| ≤ C(εℓ(γ) + ε²).
- **(F3)** Let z be an H² patch solution on [0,T], T ≤ 1, with ‖zᵗ‖\_Ḣ² ≤ M. There are U, ℓ_\* depending only on α, θ, M and ‖z⁰‖\_L∞ with
 |u(zᵗ;·)| ≤ U, d_F(zᵗ, zˢ) ≤ U|t−s|, ℓ(z_iᵗ) ≤ ℓ_\* on [0,T].
 *Proof.* N(t) = ‖zᵗ‖\_L∞ is continuous. By (1.7) its upper right Dini derivative is at most ‖u(zᵗ)‖\_∞ ≤ C(πN²)^(1/2−α) ≤ C(1+N). So
 N ≤ (1+N(0))e^C, which gives U. By (1.7), t ↦ d_F(zᵗ,zˢ) has upper right Dini derivative ≤ U. Finally ℓ ≤ N²M² by (1.4). ∎
- **(F4)** In the situation of (F3), (x,t) ↦ u(zᵗ;x) is continuous on ℝ² × [0,T] (by F1–F3).

---

## 2. Key proposition

> **Proposition 2.1.** Let 0 < α ≤ 1/6, θ₁θ₂ > 0. Let z^{0,j} ∈ PSC(ℝ²)², j ∈ ℕ, be pairs of H² curves, r₀ ∈ (0,1], x_j → 0, δ_j → 0⁺, with:
>
> - **(H0)** im(z_i^{0,j}) ∩ Q_{r₀} is the graph over [−r₀,r₀] of a function f_i^{0,j} ∈ H²(−r₀,r₀) with |f_i^{0,j}| ≤ r₀/2; Ω₁^{0,j} ∩ Q_{r₀} is the part
> of Q_{r₀} strictly below the graph of f₁^{0,j}, Ω₂^{0,j} ∩ Q_{r₀} the part strictly above the graph of f₂^{0,j}; sup_j ‖z^{0,j}‖\_L∞ < ∞.
> - **(H1)** f_i^{0,j} → f_i⁰ in C¹([−r₀,r₀]) with f_i⁰(0) = (f_i⁰)'(0) = 0.
> - **(H2)** The gap g_j = f₂^{0,j} − f₁^{0,j} satisfies g_j(x_j)/δ_j → 1 and g_j(x) ≥ δ_j/2 for |x − x_j| ≤ δ_j^(2/3).
> - **(H3)** There are b ≠ 0 and 0 ≢ φ ∈ C_c^∞(ℝ), real, with δ_j^(1/2)(f₁^{0,j})''(x_j+δ_jX) → 0 and δ_j^(1/2)(f₂^{0,j})''(x_j+δ_jX) → bφ''(X) in L²_loc(ℝ).
>
> Then for every M < ∞ there is τ₁ = τ₁(M, b, φ, α, θ) < ∞ such that for all sufficiently large j there is no H² patch solution z on
> [0, δ_j^(2α)τ₁] with initial datum z^{0,j} and sup_t ‖zᵗ‖\_Ḣ² ≤ M.

τ₁ is explicit, see (3.17): for M ≥ 1, τ₁ ≤ max{1, σ₀^(-1) log(2√5 M/(|b|√c_φ))}, where σ₀ depends on α, θ and c_φ on α, θ, φ. How large j has to be is *not* explicit. It comes from a compactness argument and depends on
M, b, φ, α, θ, r₀, on the limits f_i⁰ (through the modulus of continuity of (f_i⁰)' at 0), on U, ℓ_\* below, and on the rates in (H1)–(H3). A version with explicit powers of δ is Proposition 8.1.

*Relation to the rate n^(2α).* With n = 1/δ_j, Proposition 2.1 is a growth lower bound of order n^(2α) for curves with gap ~ 1/n: a bump of Ḣ²-size |b|‖φ''‖\_{L²} at frequency ~ n forces the Ḣ² norm above M within time τ₁n^(-2α), unless the solution ends before, for all large j. It is a
bound over a time interval of length ~ n^(-2α), not for the derivative at t = 0. This is what is needed, because an instantaneous rate n^(2α) can be transient (Section 5).

---

## 3. Proof of Proposition 2.1

Fix M and τ₁ as in (3.17) below; without loss of generality M ≥ 1, since the claim for a larger M is stronger. Suppose the claim fails. After passing to a subsequence there is for every j an H² patch solution z = z^{(j)} on
[0,T_j], T_j = δ_j^(2α)τ₁ → 0, with datum z^{0,j} and ‖zᵗ‖\_Ḣ² ≤ M. By (H0) and (F3), U and ℓ_\* can be chosen independent of j. We often drop j.
"Uniformly" means uniformly in t ∈ [0,T_j] (or τ ∈ [0,τ₁]). The condition α ≤ 1/6 is not used in this section beyond α < 1/2 (see the end of the proof of (3.13c)); it is the range in which Theorem 1.6 is available.

### Step 1. The boundaries stay graphs near the origin

**Lemma 3.1.** There are r ∈ (0, r₀/2] and j₀ such that for j ≥ j₀, t ∈ [0,T_j], i = 1,2: im(z_iᵗ) ∩ Q_r is the graph over [−r,r] of a function f_i(·,t), Ω₁ᵗ ∩ Q_r is the
part of Q_r below the graph of f₁(·,t), Ω₂ᵗ ∩ Q_r the part above the graph of f₂(·,t), and

(3.1) |f_i| ≤ r/4, |∂\_xf_i| ≤ 1/4, ‖∂\_x²f_i(·,t)‖\_{L²(−r,r)} ≤ 2M.

Moreover, for every ε > 0 there are ρ > 0 and j_ε with

(3.2) |∂\_xf_i(x,t)| ≤ ε for |x| ≤ ρ, t ∈ [0,T_j], j ≥ j_ε.

*Proof.* Put ε₀ = 1/32. By (H1) choose r₁ ∈ (0,r₀] such that for i = 1, 2 and large j, |(f_i^{0,j})'| ≤ ε₀ on [−r₁,r₁] and |f_i^{0,j}(0)| ≤ ε₀r₁; then |f_i^{0,j}| ≤ r₁/16 there. This r₁, and hence r = r₁/2, depends only on f₁⁰, f₂⁰ and r₀, not on j, M or τ₁
(j₀ depends on all of them). Let i = 2 and f⁰ = f₂^{0,j}; i = 1 is the same with the direction of travel reversed. Let ℓ₀ = min(r₁/4, ε₀²/M²). For large j, 2UT_j ≤ ε₀ℓ₀/4. Let 0 < t ≤ T_j, γ = z₂ᵗ, γ⁰ = z₂^{0,j},
ϱ = 2Ut ≤ ε₀ℓ₀/4 ≤ r₁/512. By (F3), d_F(γ,γ⁰) < ϱ, so there are injective, positively oriented parametrisations γ̃, γ̃⁰ over 𝕋 with |γ̃ − γ̃⁰| ≤ ϱ. Let I = [ξ₋,ξ₊] be the
arc of 𝕋 on which γ̃⁰ runs through the graph of f⁰. As Ω₂ is above the graph and γ⁰ is positive, γ̃⁰₁ increases on I from −r₀ to r₀; and
γ̃⁰(𝕋∖I) ∩ Q_{r₀} = ∅.

(i) If γ̃(ξ) ∈ Q_{3r₁/4}, then γ̃⁰(ξ) ∈ Q_{r₁}, so ξ ∈ I, and |γ̃₂(ξ) − f⁰(γ̃₁(ξ))| ≤ ϱ + ε₀ϱ ≤ 2ϱ.

(ii) Let q = γ(s) ∈ Q_{r₁/2} (arclength), with unit tangent 𝐓. Since |𝐓(s') − 𝐓(s)| ≤ M|s'−s|^(1/2), γ₂(s+ℓ₀) − γ₂(s) = ℓ₀𝐓₂ + R with |R| ≤ Mℓ₀^(3/2). Both points lie in Q_{3r₁/4}, so
by (i) the left side is at most 4ϱ + ε₀ℓ₀. Hence |𝐓₂| ≤ ε₀ + 4ϱ/ℓ₀ + Mℓ₀^(1/2) ≤ 3ε₀ < 1/10, and |𝐓₁| > 0.99. Also |y| ≤ r₁/16 + 2ϱ < r₁/8 at q = (x,y).

(iii) Let r = r₁/2 and J = {ξ : γ̃(ξ) ∈ Q_r} ⊂ I. By (ii), γ̃₁ is strictly monotone near each point of J, with a
direction given by the sign of 𝐓₁, which is constant on connected components of J; and im γ does not meet the top and bottom sides of Q_r. So γ̃ can leave Q_r only through |x| = r, i.e. |γ̃₁| = r at the end points of each component. A component is not a single point, since
γ̃₁ is strictly monotone near it and therefore takes values in (−r,r) on one side. Hence each connected component of J is a non-degenerate interval, mapped by γ̃₁ bijectively onto [−r,r]. If γ̃₁ decreased on a component [ξ_a,ξ_b], then
γ̃⁰₁(ξ_a) ≥ r−ϱ > −r+ϱ ≥ γ̃⁰₁(ξ_b), which contradicts the monotonicity of γ̃⁰₁ on I. If there were two components, the end of the first and the beginning of the second would give the same
contradiction. J is not empty: γ̃₁ takes the value 0 on I, at a point where |γ̃₂| ≤ r₁/16 + ϱ < r. So im γ ∩ Q_r is one graph, traversed left to right, with
|f'| = |𝐓₂/𝐓₁| ≤ 1/8 and |f| ≤ r/4. The interior of a positive C¹ Jordan curve is on its left, i.e. above the graph; each of the two components of Q_r ∖ im γ is
connected and does not meet ∂Ω(γ), so it lies inside or outside Ω(γ). Finally ∫|f''|²(1+f'²)^(-5/2)dx = ∫κ²ds ≤ M² gives (3.1). For t = 0 use (H0).

(iv) By (i), |f(x,t) − f⁰(x)| ≤ 4Ut on [−r,r]. For |x| ≤ r/2 and 0 < h ≤ r/2, |∂\_xf(x,t)| ≤ h^(-1)|f(x+h,t) − f(x,t)| + 2Mh^(1/2)
≤ sup_{|y| ≤ |x|+h}|(f⁰)'(y)| + 8UT_j/h + 2Mh^(1/2). By (H1) and T_j → 0, this is ≤ ε if first h and |x| are small and then j is large. ∎

From now on j is so large that Lemma 3.1 applies.

### Step 2. Evolution of the graphs

**Lemma 3.2.** On (−r,r) × [0,T_j], f_i is C¹ and

(3.3) ∂\_tf_i(x,t) = v_i(x,t) := u₂(x,f_i,t) − ∂\_xf_i(x,t) u₁(x,f_i,t), where u(·,t) = u(zᵗ;·), f_i = f_i(x,t).

*Proof.* By (F3) and (3.1), |f_i(x,t) − f_i(x,s)| ≤ 2U|t−s| locally in (−r,r) for |t−s| small. Fix (x,t) (for t = 0 and t = T_j the derivative in t is one-sided). By (1.7), (x, f_i(x,t+h)) ∈ im z_i^{t+h} is within o(h) of a point q_h + hu(q_h,t) with q_h ∈ im z_iᵗ. Then q_h → (x,f_i(x,t)), so q_h = (x_h, f_i(x_h,t)) for small h, and by continuity of
u: x_h = x − hu₁(x,f_i,t) + o(h), f_i(x,t+h) = f_i(x_h,t) + hu₂(x,f_i,t) + o(h) = f_i(x,t) + h v_i(x,t) + o(h). The Lipschitz bound in t and interpolation with (3.1) show that
∂\_xf_i is continuous in (x,t). With (F4), v_i is continuous. (The o(h) need not be uniform in t: only the derivative at each t and the continuity of v_i are used.) ∎

*Splitting of u.* For (x,y) ∈ Q_{r/2}, by (1.1') (z₂ is traversed left to right in Q_r, z₁ right to left),

(3.4) u(x,y,t) = Σ_k σ_kθ_k ∫\_{−r}^{r} K(x−x', y−f_k(x',t)) (1, ∂\_xf_k(x',t)) dx' + u^{ext}(x,y,t),

where u^{ext} = Σ_kθ_k∫\_{z_kᵗ∖Q_r} K((x,y) − z_k)∂\_sz_k ds is smooth on Q_{r/2} with |D^m u^{ext}| ≤ C(m,r)ℓ_\*. Hence for |x| < r/2, writing d_ik(x,x') = f_i(x) − f_k(x'),

(3.5) v_i(x) = Σ_kσ_kθ_k ∫\_{−r}^{r}K(x−x', d_ik)(f_k'(x') − f_i'(x))dx' + u₂^{ext}(x,f_i(x)) − f_i'(x)u₁^{ext}(x,f_i(x)).

**Lemma 3.3.** Fix t. On any open set of x ∈ (−r/2,r/2) on which f₂ − f₁ is bounded below by a positive constant, v_i has the weak derivative

(3.6) ∂\_xv_i = Σ_kσ_kθ_k { ∫\_{−r}^{r}K(x−x',d_ik)(f_k''(x')−f_i''(x))dx' − ∫\_{−r}^{r}∂\_YK(x−x',d_ik)(f_k'(x')−f_i'(x))²dx' + B_ik(x) } − f_i''(x)u₁^{ext}(x,f_i(x)) + S_i(x),

 B_ik(x) = −[K(x−x',d_ik(x,x'))(f_k'(x')−f_i'(x))]\_{x'=−r}^{x'=r}, S_i = [∂\_xu₂^{ext} + f_i'(∂\_yu₂^{ext} − ∂\_xu₁^{ext}) − (f_i')²∂\_yu₁^{ext}] (x,f_i(x)).

*Proof.* For smooth f_i put x' = x−y in the first term of (3.5), differentiate in x under the integral (the integrand is O(|y|^(1−2α)) and its x-derivative O(|y|^(−2α)) for i = k), and return to x'; the
moving end points give B_ik. This computation is an identity for any two smooth graphs; it does not use that they bound patches, and u^{ext} is a fixed smooth field in it. In general approximate f_i in H²(−r,r), hence in C^{1,1/2}, by smooth functions f_i^{(m)}, with the same u^{ext}. For m large
|(f_i^{(m)})'| ≤ 1/3, the ½-Hölder constants of (f_i^{(m)})' are bounded, and f₂^{(m)}−f₁^{(m)} is bounded below by half of the given constant. We write f_i for f_i^{(m)}. For i = k, |∂\_YK(x−x',d_ii)| ≤ C|x−x'|^(-1-2α) and (f'(x')−f'(x))² ≤ C|x−x'|, so all integrands are dominated by |x−x'|^(-2α) times 1 or
|f''(x')|+|f''(x)|. For i ≠ k, |d_ik(x,x')| ≥ |f₂(x)−f₁(x)| − |x−x'|/3, so |x−x'|²+d_ik² is bounded below and there is no singularity. By dominated convergence and Young's inequality (convolution of |·|^(-2α) ∈ L¹_loc with f'' ∈ L²), v_i^{(m)} → v_i and the right sides of (3.6) converge in L¹_loc as m → ∞. So (3.6) holds for the limit in the weak sense. ∎

### Step 3. The gap

**Lemma 3.4.** For every ε > 0 there are ρ_ε > 0 and j_ε such that for j ≥ j_ε, |x| ≤ ρ_ε, t ∈ [0,T_j], and g = f₂(x,t) − f₁(x,t) with |g| ≤ ρ_ε,

(3.7) |u₂(x,f₂,t) − u₂(x,f₁,t)| + |∂\_xf₂(x,t)| |u₁(x,f₂,t) − u₁(x,f₁,t)| ≤ ε|g|^(1−2α).

*Proof.* The second term is bounded by (F1) and (3.2). For the first use (3.4). By (1.2'), |K(X,Y)−K(X,Y')| ≤ C min(|X|^(-2α), |Y−Y'||X|^(-1−2α)). So for |x| ≤ ρ/2,

|∫\_{−r}^{r}[K(x−x',f₂(x)−f_k(x')) − K(x−x',f₁(x)−f_k(x'))]f_k'(x')dx'| ≤ C|g|^(1−2α) sup_{|x'| ≤ ρ}|f_k'(x')| + C|g|ρ^(−2α),

and |u₂^{ext}(x,f₂)−u₂^{ext}(x,f₁)| ≤ C(r)ℓ_\*|g|. Choose first ρ by (3.2), then |g| small. ∎

*The moving frame.* Let c be a solution of c'(t) = u₁(c, f₁(c,t), t), c(0) = x_j (Peano; the right side is continuous and bounded by U). For large j it exists on [0,T_j] and |c| ≤ |x_j|+UT_j → 0.

**Lemma 3.5.** Uniformly in t ∈ [0,T_j], as j → ∞:

(3.8) δ_j^(-1)(f₂−f₁)(c(t),t) → 1, |∂\_x(f₂−f₁)(c(t),t)| ≤ C(M)δ_j^(1/3) for j large.

*Proof.* Let x(·) solve x' = u₁(x,f₁(x,t),t) on [0,t_\*] ⊂ [0,T_j] and G(t) = (f₂−f₁)(x(t),t). By (3.3), G is C¹ and

 G' = [u₂(x,f₂)−u₂(x,f₁)] − ∂\_xf₂(x,t)[u₁(x,f₂)−u₁(x,f₁)].

If |x(0)−x_j| ≤ δ_j^(2/3), then x(t), G(0) and |G(t)−G(0)| ≤ 4UT_j (as |G'| ≤ 2U+2U/4) tend to 0 by (H1), uniformly over all such curves x(·) and all t_\* ≤ T_j. So by Lemma 3.4, for any ε there is a j_ε', the same for all these curves, such that for j ≥ j_ε': |G'| ≤ ε|G|^(1−2α), and as long as G > 0

(3.9) |G(t)^(2α) − G(0)^(2α)| ≤ 2αεT_j = 2αετ₁δ_j^(2α).

By (H2), G(0) ≥ δ_j/2. Fix ε small, depending only on α and τ₁. Then (3.9) shows that G stays positive on [0,t_\*], for every such x(·) and t_\*, once j ≥ j_ε'. For x(·) = c(·), (H2) and (3.9) with ε → 0 give the first claim of (3.8).

*Positivity near c.* We claim that for j large (f₂−f₁)(x_\*,t_\*) > 0 for all t_\* ≤ T_j and |x_\*−c(t_\*)| ≤ ½δ_j^(2/3). Solve x' = u₁(x,f₁(x,t),t) backwards from x(t_\*) = x_\*. The solution stays in |x| ≤ |c(t_\*)|+½δ_j^(2/3)+UT_j < r, so it exists on [0,t_\*].
By (F1), y = |x−c| satisfies |y'| ≤ Cy^(1−2α) where y > 0. Integrating y^(2α) from 0 to t_\*, or to the first zero of y if there is one, gives
y(0)^(2α) ≤ y(t_\*)^(2α) + CT_j ≤ (½δ_j^(2/3))^(2α) + Cτ₁δ_j^(2α) ≤ (δ_j^(2/3))^(2α) for j large. So the first part applies to x(·).

*Slope.* Let h = ½δ_j^(2/3), g = f₂−f₁ at time t, c = c(t). By (3.1), 0 < g(c±h) ≤ g(c) ± g'(c)h + 4Mh^(3/2). So |g'(c)| ≤ g(c)/h + 4Mh^(1/2) ≤ (4+4M)δ_j^(1/3) for j large. ∎

### Step 4. Rescaled equation

Write δ = δ_j, t = δ^(2α)τ with τ ∈ [0,τ₁], x = c(t)+δX, J = J(τ) = {X : |c(t)+δX| < r} ⊃ (−3r/(4δ), 3r/(4δ)), and

 F_i(X,τ) = δ^(-1)[f_i(c+δX,t) − f₁(c,t)], W_i(X,τ) = δ^(1/2)(∂\_x²f_i)(c+δX,t) = δ^(-1/2)∂\_X²F_i.

Then, with ' = ∂\_X,

(3.10) ‖W_i(·,τ)‖\_{L²(J)} ≤ 2M, |F_i'| ≤ 1/4, |F_i'(X)−F_i'(X')| ≤ 2Mδ^(1/2)|X−X'|^(1/2), F₁(0,τ) = 0;

(3.11) for each R, uniformly in |X| ≤ R and τ: F_i' → 0, F₁ → 0, F₂ → 1, and |F₂'−F₁'| ≤ C(M,R)δ^(1/3) for j large.

(3.11) follows from (3.2), (3.8) and (3.10). Put D_ik(X,X') = F_i(X)−F_k(X').

**Lemma 3.6.** Let ψ ∈ C_c^∞(−R₀,R₀) and I_i(τ) = ∫W_i(X,τ)ψ(X)dX. For j large I_i ∈ C¹([0,τ₁]) and

(3.12) I_i'(τ) = −∫ψ'(X){ Σ_kσ_kθ_k ∫\_J K(X−X',D_ik)W_k(X')dX' − Λ_i(X)W_i(X) − Σ_kσ_kθ_kQ_ik(X) }dX + e_i(τ), |e_i| ≤ C(ψ,r,ℓ_\*,M)δ^(2α),

 Λ_i(X) = Σ_kσ_kθ_k∫\_J[K(X−X',D_ik(X,X')) − K(X',D_1k(0,X'))]dX', Q_ik(X) = δ^(-1/2)∫\_J∂\_YK(X−X',D_ik)(F_k'(X')−F_i'(X))²dX'.

*Proof.* Let ζ(x,t) = ψ((x−c(t))/δ). Then I_i = δ^(-1/2)∫f_i ζ_xx dx, and as ∂\_tζ = −c'ζ_x, Lemma 3.2 gives

 dI_i/dt = δ^(-1/2){∫v_iζ_xx dx − c'∫f_iζ_xxx dx} = −δ^(-1/2)∫ζ_x{∂\_xv_i + c'f_i''}dx.

On supp ζ, f₂−f₁ ≥ δ/2 for j large by (3.11), so (3.6) applies. By (3.4), c' = u₁(c,f₁(c)) = Σ_kσ_kθ_k∫\_{−r}^{r}K(c−x',f₁(c)−f_k(x'))dx' + u₁^{ext}(c,f₁(c)). So the terms with the factor f_i''(x) in ∂\_xv_i + c'f_i'' add up to
−λ_i(x)f_i''(x), where

 λ_i(x) = Σ_kσ_kθ_k∫\_{−r}^{r}[K(x−x',d_ik(x,x'))−K(c−x',d_1k(c,x'))]dx' + u₁^{ext}(x,f_i(x)) − u₁^{ext}(c,f₁(c)).

Now substitute x = c+δX, x' = c+δX', using K(δ·) = δ^(-2α)K, ∂\_YK(δ·) = δ^(-1-2α)∂\_YK, ζ_x = δ^(-1)ψ', f'' = δ^(-1/2)W, f' = F', d/dτ = δ^(2α)d/dt. This gives (3.12) with

 e_i = ∫ψ'W_i δ^(2α−1)[u₁^{ext}(x,f_i(x)) − u₁^{ext}(c,f₁(c))]dX − δ^(2α−1/2)∫ψ'(X)[Σ_kσ_kθ_kB_ik + S_i] (c+δX)dX.

The first bracket is at most C(r)ℓ_\*δ(|X|+|F_i(X)|). In the second integral, ∫ψ' = 0 lets us subtract the value of [...] at x = c; B_ik and S_i are smooth functions of (x, f_i(x), f_i'(x)) for |x| ≤ r/2, with bounds
depending on r, ℓ_\*, and f_i'(x)−f_i'(c) = O(δ^(1/2)) by (3.10). So |e_i| ≤ Cδ^(2α). Continuity of I_i' in τ is clear from the first formula for dI_i/dt. ∎

### Step 5. Passage to the limit

Let K₀ = K(·,0), K₁ = K(·,1), K_11 = K_22 = K₀, K_12 = K_21 = K₁, and a = ∫\_ℝ(K₀−K₁)dX ∈ (0,∞) (the integrand is positive, O(|X|^(-2α)) at 0 and O(|X|^(-2−2α)) at ∞). Fix ψ ∈ C_c^∞(−R₀,R₀). As j → ∞,
uniformly in τ ∈ [0,τ₁]:

(3.13a) k_ik^j(X') := 1_J(X')∫ψ'(X)K(X−X',D_ik(X,X'))dX → k_ik(X') := ∫ψ'(X)K_ik(X−X')dX in L²(ℝ);

(3.13b) sup_{|X| ≤ R₀}|Λ_i(X)−λ_i^∞| → 0, λ₁^∞ = 0, λ₂^∞ = (θ₁+θ₂)a;

(3.13c) ∫ψ'(X)Q_ik(X)dX → 0.

*Proof.* Let R ≥ 2R₀, |X| ≤ R₀.

**Near field, |X'| ≤ R.** By (3.11), |D_ii| ≤ o(1)|X−X'|, so |K(X−X',D_ii)−K₀(X−X')| ≤ o(1)|X−X'|^(-2α); and D_12 → −1, D_21 → 1 uniformly, so K(X−X',D_ik) → K₁(X−X') uniformly for i ≠ k. Hence K(X−X',D_ik) → K_ik(X−X') in
L¹(|X| ≤ R₀; dX) uniformly in |X'| ≤ R, and in L¹(|X'| ≤ R; dX') uniformly in |X| ≤ R₀. The same holds for K(X',D_1k(0,X')) → K_1k(X').

**Far field, |X'| > R.** On the segment from (X−X',D_ik(X,X')) to (−X',D_ik(0,X')), or to (−X',D_1k(0,X')), the first coordinate is at least |X'|/2 in absolute value, and the length is at most C(R₀), as |F_i| ≤ 2 on |X| ≤ R₀. So

(3.14) |K(X−X',D_ik(X,X')) − K(−X',D_mk(0,X'))| ≤ C(R₀)|X'|^(-1−2α), m ∈ {1,i}; |∂\_YK(X−X',D_ik(X,X')) − ∂\_YK(−X',D_ik(0,X'))| ≤ C(R₀)|X'|^(-2−2α).

(a) As ∫ψ' = 0, (3.14) gives |k_ik^j(X')| + |k_ik(X')| ≤ C(ψ)|X'|^(-1−2α) for |X'| > R, so the L²(|X'| > R)-norms are O(R^(-1/2−2α)). Let j → ∞, then R → ∞.

(b) The part |X'| > R of Λ_i is O(R^(-2α)) by (3.14) (K is even). The part |X'| ≤ R tends to Σ_kσ_kθ_k∫\_{|X'| ≤ R}[K_ik(X−X')−K_1k(X')]dX'. As R → ∞ this tends to 0 for i = 1 (a shift changes ∫\_{−R}^{R}K_1k by O(R₀R^(-2α))), and
for i = 2 to −θ₁∫(K₁−K₀) + θ₂∫(K₀−K₁) = (θ₁+θ₂)a.

(c) Let p_ik(X,X') = F_k'(X')−F_i'(X). By (3.10) and (3.11), p_ik² ≤ C(M,R₀)(1_{i≠k}δ^(2/3) + δ|X−X'|). Take R = 2R₀. *Near part.* For i = k, |∂\_YK(X−X',D_ii)| ≤ C|X−X'|^(-1−2α), so this part of Q_ii is O(δ^(1/2)). For i ≠ k, |∂\_YK| ≤ C as
|D_ik| ≥ 1/2, so it is O(δ^(-1/2)δ^(2/3)) = O(δ^(1/6)). *Far part* Q^{far}(X). As ∫ψ' = 0, it suffices to bound Q^{far}(X)−Q^{far}(0). By (3.14) and |p_ik(X,X')²−p_ik(0,X')²| ≤ |F_i'(X)−F_i'(0)|(|p_ik(X,X')|+|p_ik(0,X')|) ≤ C(M,R₀)δ^(1/2)(δ^(1/3)+δ^(1/2)|X'|^(1/2)),

|Q^{far}(X)−Q^{far}(0)| ≤ C(M,R₀)δ^(-1/2)∫\_{2R₀<|X'|<2r/δ}{ |X'|^(-2−2α)(δ^(2/3)+δ|X'|) + |X'|^(-1−2α)δ^(1/2)(δ^(1/3)+δ^(1/2)|X'|^(1/2)) }dX' ≤ C(M,R₀,r)(δ^(1/6) + δ^(1/2) + δ^(1/3) + δ^(2α)).

The last power comes from δ^(1/2)∫^{2r/δ}|X'|^(-1/2−2α)dX' ≤ C(r)δ^(2α), as α < 1/4. (For 1/4 ≤ α < 1/2 the left side is O(δ^(1/2)log(1/δ)), which also tends to 0.) ∎

*Compactness.* Extend W_i by 0 outside J. By (3.12), (3.13) and (3.10), ∫W_i^jψ is bounded and has bounded τ-derivative on [0,τ₁], uniformly in j, for each ψ ∈ C_c^∞(ℝ). By Arzelà–Ascoli, a diagonal argument over a countable L²-dense set of ψ, and (3.10), there are a
subsequence and W_i(τ) ∈ L²(ℝ), weakly continuous in τ, with W_i^j(τ) ⇀ W_i(τ) in L²(ℝ) for every τ ∈ [0,τ₁], and

(3.15) ‖W_i(τ)‖\_{L²(ℝ)} ≤ 2M for all τ ∈ [0,τ₁]; W₁(0) = 0, W₂(0) = bφ'' (by (H3)).

((H3) is local, so part of the L²-mass of W_i^j(0) may escape to |X| = ∞, for instance the other bumps in Section 4.2. This does no harm, because k_ik^j → k_ik strongly in L² on the whole line.)

Integrate (3.12) in τ and pass to the limit (weak times strong convergence, dominated convergence in τ): for ψ ∈ C_c^∞(ℝ)

(3.16) ∫W_i(τ)ψ dX − ∫W_i(0)ψ dX = −∫₀^τ{ Σ_kσ_kθ_k∫W_k(s) (K_ik∗ψ') dX − λ_i^∞∫W_i(s)ψ' dX }ds.

### Step 6. The strip is linearly unstable: contradiction

ĥ(ξ) = ∫h e^{−iξX}dX. For ξ ≠ 0,

 p(ξ) := K̂₀(ξ) = 2κ₀Γ(1−2α) sin(πα)|ξ|^(2α−1), q(ξ) := K̂₁(ξ) = κ₀(2√π/Γ(α))(|ξ|/2)^(α−1/2)𝖪_{1/2−α}(|ξ|) = p(ξ)𝒢(|ξ|), 𝒢(s) = (2^(1−ν)/Γ(ν)) s^ν𝖪_ν(s), ν = 1/2−α,

(𝖪 the modified Bessel function). K₀ and K₁ are not integrable; p and q are their transforms as tempered distributions, which are locally integrable functions without a point mass at ξ = 0, so K_ik∗ψ' has transform iξK̂_ikψ̂. Moreover 0 < 𝒢 ≤ 1, as s^ν𝖪_ν(s) is positive and decreasing with limit 2^(ν−1)Γ(ν) at 0. So |ξ|q ≤ |ξ|p ≤ C|ξ|^(2α), ψ ↦ K_ik∗ψ' is bounded from H¹(ℝ) to L²(ℝ), and (3.16) extends to complex ψ ∈ H¹(ℝ). For
h ∈ C_c^∞((0,∞)) take ψ with ψ̂(−ξ) = h(ξ). Plancherel gives, tested against every such h,

 ∂\_τŴ = −iξ𝒜(ξ)Ŵ, 𝒜 = ( θ₁p −θ₂q ; θ₁q −θ₂p+(θ₁+θ₂)a ).

On a compact set B ⊂ (0,∞) the operator −iξ𝒜(ξ) is bounded on L²(B;ℂ²), so Ŵ(ξ,τ) = exp(−iξ𝒜(ξ)τ)Ŵ(ξ,0) for a.e. ξ > 0. (This is the two-front linearisation of Hunter–Shu–Zhang
[HSZ, Section 4]: their exponent is 2−2α, their half-distance is h = ½, their jumps are Θ₊ = θ₂, Θ₋ = −θ₁ up to a common factor, and θ is replaced by −θ, since they use (−Δ)^{α/2}u = +∇^⊥θ. The two matrices then differ by a multiple of the identity, i.e. a common drift.)

Write 𝒜 = m₀Id + N with m₀ = ½tr𝒜 real and N = ( n₀ −θ₂q ; θ₁q −n₀ ), n₀ = ½(θ₁+θ₂)(p−a). Then N² = −s²Id, s² = θ₁θ₂q² − ¼(θ₁+θ₂)²(p−a)². As p decreases continuously from ∞ to 0 on (0,∞), there is k_\* > 0 with p(k_\*) = a, and there

 s(k_\*)² = θ₁θ₂q(k_\*)² > 0. **This is the only place where θ₁θ₂ > 0 is used.**

By continuity s² > 0 on B = [k_\*−η, k_\*+η] ⊂ (0,∞) for some η > 0. Let s = √(s²) > 0 and σ₀ = min_B ξs(ξ) > 0. On B, exp(−iξτN) = cosh(ξsτ)Id − i(sinh(ξsτ)/s)N, so the second component of exp(−iξ𝒜τ)(0,1)^T has modulus
|cosh(ξsτ) + i(n₀/s)sinh(ξsτ)| ≥ cosh(ξsτ). Since Ŵ(ξ,0) = (0, −bξ²φ̂(ξ))^T,

 ‖W₂(τ)‖²_{L²} ≥ (1/2π)∫\_B|Ŵ₂(ξ,τ)|²dξ ≥ b²c_φcosh²(σ₀τ), c_φ := (1/2π)∫\_Bξ⁴|φ̂(ξ)|²dξ > 0

(φ̂ is real-analytic and not identically zero). Define τ₁ by

(3.17) b²c_φcosh²(σ₀τ₁) = 5M² if b²c_φ < 5M², and τ₁ = 1 if b²c_φ ≥ 5M².

Then ‖W₂(τ₁)‖²_{L²} ≥ 5M² > 4M², which contradicts (3.15). This proves Proposition 2.1. ∎

---

## 4. Proof of the Theorem

**Normal form at a contact.** (1.5) and (1.7) are invariant under translations and rotations of the plane, applied to all curves at once. Let z⁰ be a touching pair and let 0 be a contact point (translate). The tangents at 0 are parallel, since otherwise Ω₁ ∩ Ω₂ ≠ ∅. Rotate so that they are horizontal and Ω₁ is below its boundary near 0; then Ω₂ is above its boundary near 0, since otherwise
(0,−s) ∈ Ω₁ ∩ Ω₂ for small s > 0. As the curves are simple, C¹ and pass through 0 once, there is r₀ ∈ (0,1] such that in Q_{2r₀} they are graphs of f_i⁰ ∈ H²(−2r₀,2r₀), f_i⁰(0) = (f_i⁰)'(0) = 0, |(f_i⁰)'| ≤ 1/16, Ω₁ is below, Ω₂ above, and f₁⁰ ≤ f₂⁰.

**H²-smallness of graph perturbations.** Let z̃₂ be the constant-speed parametrisation of z₂⁰ and h ∈ H²(ℝ) supported in [−r₀,r₀]. Replacing f₂⁰ by f₂⁰+h near 0 gives the parametrisation z̃₂ + h(z̃₂,₁)χe₂ (χ a cut-off to the arc in Q_{2r₀}), and
‖h∘z̃₂,₁‖\_{H²} ≤ C(z⁰)‖h‖\_{H²(ℝ)}, since z̃₂,₁ ∈ H² has non-vanishing derivative on this arc. If parametrisations converge in H²(𝕋) to a constant-speed parametrisation, so do the corresponding constant-speed parametrisations (the reparametrisations
converge to the identity in H²). Small perturbations in H² ⊂ C¹ of a positive simple closed C¹ curve with non-vanishing speed are again positive simple closed curves.

### 4.1. Part (a)

*Separating the patches.* Let ν be the inner unit normal of Ω₂⁰ on Γ = im z₂⁰. There is V ∈ C_c^∞(ℝ²;ℝ²) with V·ν > 0 on Γ and V = e₂ on Q_{r₀}: extend ν continuously to ℝ², mollify to get Ṽ with Ṽ·ν > 1/2 on Γ, and combine Ṽ with e₂ by a cut-off that is
1 on Q_{r₀} and supported in Q_{2r₀} (there e₂·ν > 0 on Γ); then cut off far away.

Fix φ ∈ C_c^∞(−1,1), φ ≢ 0, |φ| ≤ 1, and b ∈ (0,1]. For δ > 0 let z₁^δ = z₁⁰ and let z₂^δ be the image of z₂⁰ under

 Ψ_δ(x) = x + δV(x) + bδ^(3/2)φ(x₁/δ)χ(x)e₂, χ ∈ C_c^∞(Q_{r₀}), χ = 1 on Q_{r₀/2}.

- *Simple closed curve.* ‖DΨ_δ − Id‖\_∞ ≤ C(δ + bδ^(1/2)) → 0, so for small δ, Ψ_δ is an orientation-preserving C^∞ diffeomorphism of ℝ², and z₂^δ is a positive simple closed H² curve.
- *H²-closeness.* The parametrisation Ψ_δ∘z̃₂ differs from z̃₂ in H²(𝕋) by at most C(z⁰)(δ + b‖φ‖\_{H²}), because ∂\_x²(bδ^(3/2)φ(x/δ)) = bδ^(-1/2)φ''(x/δ) has L²-norm b‖φ''‖\_{L²}.
- *No crossing, positive distance.* Ψ_δ(x)−x = δ(V(x)+O(δ^(1/2))) uniformly, and V·ν ≥ c₀ > 0 on Γ. As Γ is C^{1,1/2}, Ψ_δ(Γ) ⊂ Ω₂⁰ for small δ. The interior of a Jordan curve contained in the simply connected domain Ω₂⁰ is contained in Ω₂⁰, so
 closure(Ω(z₂^δ)) ⊂ Ω₂⁰, which is disjoint from closure(Ω₁⁰). Hence Δ(z₁^δ,z₂^δ) > 0 and Ω(z₁^δ) ∩ Ω(z₂^δ) = ∅.
- *Hypotheses of Proposition 2.1* for δ_j → 0, x_j = 0, z^{0,j} = z^{δ_j}, with r₀/2 in place of r₀: there f₁^{0,j} = f₁⁰ and f₂^{0,j} = f₂⁰+δ_j+bδ_j^(3/2)φ(x/δ_j). (H0): points of Γ outside Q_{r₀} move by O(δ) and points of Γ in Q_{r₀} move vertically, so no other part of z₂^δ enters Q_{r₀/2}; and |f_i^{0,j}| ≤ r₀/32+2δ_j ≤ r₀/4. (H1) is clear. (H2): the gap is ≥ δ_j−bδ_j^(3/2) ≥ δ_j/2, and at 0 it is
 δ_j(1+O(δ_j^(1/2))). (H3): ‖δ_j^(1/2)(f_i⁰)''(δ_j·)‖\_{L²(−R,R)} = ‖(f_i⁰)''‖\_{L²(−Rδ_j,Rδ_j)} → 0, and the bump contributes exactly bφ''.

Given n ∈ ℕ, take b = 1/n and M = n. By Proposition 2.1 there is δ_n ≤ 1/n, with δ_n^(2α)τ₁ ≤ 1/n, such that no H² patch solution with datum z⁰ₙ := z^{δ_n} on [0,1/n] has Ḣ²-norm ≤ n on [0,1/n]. As b = 1/n and δ_n ≤ 1/n, the H²-closeness above gives z⁰ₙ → z⁰ in H². By Theorem 1.6 there is a
unique H² patch solution zₙ on [0,Tₙ). If Tₙ > 1/n, then sup_{[0,1/n]}‖zₙᵗ‖\_Ḣ² > n. If Tₙ ≤ 1/n, then sup_{[0,Tₙ)}‖zₙᵗ‖\_Ḣ² = ∞ by (1.8). This proves (a). ∎

### 4.2. Part (b)

*First perturbation.* Let χ₀ ∈ C_c^∞(−r₀,r₀), 0 ≤ χ₀ ≤ 1, χ₀ = 1 on [−r₀/2,r₀/2], and f₂^♯ = f₂⁰ + ε₁x²χ₀, with ε₁ > 0 small. The gap g^♯ = f₂^♯−f₁⁰ satisfies g^♯(0) = (g^♯)'(0) = 0 and g^♯(x) ≥ ε₁x² on [−r₀/2,r₀/2]. Since (g^♯)'' ∈ L²,

(4.1) g^♯(x) = o(|x|^(3/2)) as x → 0.

*Bumps.* Fix φ ∈ C_c^∞(−1,1), φ ≢ 0, |φ| ≤ 1, and b_k = 2^(−k)ε₂, ε₂ ∈ (0,1/4]. The parameters ε₁ ≤ 1/2 and ε₂ are fixed now, small depending on z⁰, φ and ε only; how small is said below. The points x_k are chosen afterwards. For a sequence 0 < x_k ≤ r₀/8 with x_{k+1} ≤ x_k/4 let

 δ_k = g^♯(x_k), β_k(x) = b_kδ_k^(3/2)φ((x−x_k)/δ_k), f₂ = f₂^♯ + Σ_kβ_k, f₁ = f₁⁰.

We call the sequence (or a finite beginning of it) *admissible* if in addition for every k

(4.2) δ_k^(2/3) ≤ x_k/4 and g^♯(x) ≥ (2/3)δ_k for |x−x_k| ≤ δ_k^(2/3).

*All sufficiently small x_k satisfy (4.2).* The first part is (4.1). For the second let m(x) = ‖(g^♯)''‖\_{L²(0,2x)} → 0 and x = x_k, δ = δ_k. For |h| ≤ x, 0 ≤ g^♯(x+h) ≤ δ + (g^♯)'(x)h + m|h|^(3/2). Take |h| = 8δ^(2/3) (≤ x for x small, by (4.1)) with the sign
opposite to that of (g^♯)'(x): |(g^♯)'(x)| ≤ δ^(1/3)(1/8+3m). So for |h| ≤ δ^(2/3), g^♯(x+h) ≥ δ(1−1/8−3m−m) ≥ (2/3)δ for x small.

For an admissible sequence: the supports of the β_k lie in [3x_k/4,5x_k/4] (as δ_k ≤ δ_k^(2/3)), so they are pairwise disjoint and do not contain 0. On supp β_k, |β_k| ≤ b_kδ_k^(3/2) ≤ δ_k/4, so the gap f₂−f₁ is positive for 0 < |x| ≤ r₀/2 and vanishes at 0.
Moreover ‖Σβ_k''‖²_{L²} = Σb_k²‖φ''‖² ≤ ε₂²‖φ''‖²_{L²}, and the lower-order norms are controlled by this. So ‖Σβ_k‖\_{H²} ≤ C(φ)ε₂ for *all* admissible sequences. Hence for ε₁, ε₂ small, uniformly over admissible sequences, the pair z̄ = (z₁⁰, z̄₂), where z̄₂ is z₂⁰ with f₂⁰ replaced by f₂, is a pair of positive simple
closed H² curves, within H²-distance ε of z⁰. As f₂ ≥ f₂⁰ outside the supports of the β_k and f₂ > f₁⁰ on them, the interiors are disjoint, and the curves touch at 0. So z̄ is a touching pair.

*Inductive choice.* **Claim.** Let n ≥ 1 and let (x₁,…,x_{n−1}) be admissible. There is ξ_n > 0, depending on n, x₁,…,x_{n−1} and the fixed z⁰, ε₁, ε₂, φ, α, θ, such that for every x_n ∈ (0,ξ_n) and every admissible continuation x_{n+1}, x_{n+2}, … the pair z̄ has no H² patch solution on [0,1/n] with Ḣ²-norm ≤ n.

*Proof.* Otherwise there are x_n^{(j)} → 0 and admissible continuations (x_k^{(j)})\_{k>n} such that the pairs z^{0,j} have H² patch solutions on [0,1/n] with Ḣ²-norm ≤ n. We check the hypotheses of Proposition 2.1 with x_j := x_n^{(j)}, δ_j := g^♯(x_n^{(j)}) → 0, b := b_n
and r₀/2 for r₀. (H0): the curves are changed only on the arc in Q_{2r₀}, where they are graphs, and |f_i| ≤ r₀/32 + ε₁r₀²/4 + max_kδ_k ≤ r₀/4 on [−r₀/2,r₀/2], as δ_k ≤ (r₀/32)^(3/2) by (4.2). (H1): ‖β_k‖\_{C¹} ≤ C b_kδ_k^(1/2), so f₂^{0,j} → f₂^♯+Σ_{k<n}β_k in C¹; this function and its derivative vanish at 0. (H2): the window |x−x_j| ≤ δ_j^(2/3) lies in [3x_j/4,5x_j/4] and meets no support of β_k, k ≠ n, for j large. So there the
gap is ≥ (2/3)δ_j − b_nδ_j^(3/2) ≥ δ_j/2, and at x_j it is δ_j(1+O(δ_j^(1/2))). (H3): for fixed R and j large, only β_n contributes among the bumps on |x−x_j| ≤ Rδ_j, exactly b_nφ''; and ‖(f₁⁰)''‖, ‖(f₂^♯)''‖ on {|x−x_j| ≤ Rδ_j} ⊂ (0,2x_j) tend to 0. By
Proposition 2.1 with M = n and δ_j^(2α)τ₁ ≤ 1/n for large j, this is a contradiction. ∎

Choose x₁, x₂, … inductively with x_n < ξ_n(x₁,…,x_{n−1}), x_n ≤ x_{n−1}/4, x₁ ≤ r₀/8, and (4.2). The pair z̄⁰ := z̄ obtained from the whole sequence has, for *every* n, no H² patch solution on [0,1/n] with Ḣ²-norm ≤ n. If there were an H² patch solution on [0,T), T > 0, then by Definition 1.5
its Ḣ²-norm would be bounded by some M' on [0,T/2], and any n ≥ max(M', 2/T) gives a contradiction. This proves (b). ∎

*The datum in (b).* If f₁⁰, f₂⁰ are smooth near 0, the datum of (b) is smooth away from the contact point: the upper curve is f₂⁰(x)+ε₁x² plus bumps of height b_kδ_k^(3/2) and width δ_k at points x_k → 0 where the gap is δ_k. The thresholds ξ_n come from a compactness argument and are not explicit. Corollary 8.2(b) replaces them by an explicit condition.

---

## 5. Relation to the heuristic of [JZ, pp. 10–11] (not used in the proof)

The heuristic uses f₁ = cos(nx)/n², f₂ = (3+sin(nx))/n²: frequency n, mean gap 3/n², so the wavenumber in units of the gap is ξ = 3/n → 0. The statements on the linearised flow ∂\_τŴ = −iξ𝒜Ŵ below are elementary
(`num/symbolic_checks2.py`, `num/heuristic_regime.py`); the statement on the instantaneous growth of the nonlinear problem is a numerical observation. The linearisation is about a flat strip, whereas in the family above the gap varies between (3−√2)/n² and (3+√2)/n². So the statements on the linearised flow show what this regime can give at the linear level; they do not describe the nonlinear evolution of that family.

- *Instantaneous growth.* For quarter-period offset, n^(-2α) d/dt‖f_i''‖²_{L²} tends to a positive constant times the strength of the *other* patch, as claimed in [JZ] (computed for n ≤ 4096, `num/heuristic_growth.py`).
- *θ₁ ≠ θ₂: this growth is transient in the linearised flow.* As ξ → 0, q/p → 1 and a/p → 0, so 𝒜/p tends to ( θ₁ −θ₂ ; θ₁ −θ₂ ), whose eigenvalues 0 and θ₁−θ₂ are real and distinct. So there is n₀(θ₁,θ₂,α) such that the linearised flow is bounded
 uniformly in t and in n ≥ n₀: the norm grows at the rate n^(2α) only for a time ~ n^(-2α), and by a bounded factor. The factor tends to (√(2(θ₁²+θ₂²))+|θ₁+θ₂|)/|θ₁−θ₂| as n → ∞, for example 6.16 for θ = (1,2). This factor and n₀ blow up as θ₂/θ₁ → 1. So for θ₁ ≠ θ₂ the regime
 of the heuristic gives no unbounded linear growth.
- *θ₁ = θ₂: the growth is algebraic.* The limit matrix is nilpotent, and the norm of the linearised flow is ~ 2|θ₁|p(1) t n^(2α) as n → ∞ at fixed t > 0. This is unbounded in n at each fixed t > 0, so for equal strengths the regime of the heuristic is itself a source of linear ill-posedness.
- *Quadratic quantities.* For each ξ the linearised flow conserves θ₁|Ŵ₁|² − θ₂|Ŵ₂|². For θ₁θ₂ < 0 this form is definite; it is the linear counterpart of the functional Q in (1.10), and there s² < 0 for all ξ ≠ 0 (as q > 0), so the strip is neutrally stable, in agreement with Theorem 1.6. For θ₁θ₂ > 0
 it is the indefinite combination named in the heuristic. That no other *linear combination of the two squares* has bounded growth does not by itself imply growth of the norm: for θ₁, θ₂ > 0 the form θ₁|Ŵ₁|² + θ₂|Ŵ₂|² − 4θ₁θ₂q((θ₁+θ₂)(p−a))^(-1) Re(Ŵ₁ conj Ŵ₂) is
 also conserved, and it is positive definite where s² < 0.
- *The instability used here* sits at wavelength ~ gap, i.e. at frequency δ^(-1) instead of δ^(-1/2), where s² > 0. It is exponential and present for all θ₁θ₂ > 0. So the conclusion expected by the authors is correct for all θ₁θ₂ > 0.

---

## 6. Numerical checks (sanity checks, not part of the proof)

See README.md for commands. The scripts and their outputs are in `num/`, with a copy next to this file in `solution/code/`. Kernel normalised to κ₀ = 1.

1. `num/check_sign_kernel.py`: (1.5) equals +Σθ∮K dz (8 digits) for an ellipse.
2. `num/strip.py`, `num/strip_rhs_check.py`: closed forms of p−q and a against quadrature (relative error ≤ 1e-10); the matrix −iξ𝒜 against the Jacobian of the nonlinear contour-dynamics right-hand side at the flat strip (error ≤ 5.3e-9, α = 0.05, 0.1, 1/6; θ = (1,1), (1,2), (1,−1)).
3. `num/heuristic_growth.py`: n^(-2α) d/dt∫f_i''²dx for the heuristic family, n = 8,…,4096, tends to 2πp(1)·(strength of the other patch) for the quarter-period offset (n = 4096, θ = (1,1): 2.098, 4.508, 8.443 for α = 0.05, 0.1, 1/6; limits 2.101, 4.521, 8.508), and
 is zero to rounding for the half-period offset.
4. `num/two_patches.py`: full nonlinear contour dynamics of two unit discs at distance δ, the upper one with a bump of Ḣ²-size b = 0.1 at scale δ, each run repeated without the bump. Table: ‖κ₂^{(b)} − κ₂^{(0)}‖\_{L²}/b at rescaled time τ = t/δ^(2α), α = 1/6,
 θ = (1,1). The last column is ‖W₂(τ)‖\_{L²}/b computed from Ŵ(ξ,τ) = exp(−iξ𝒜τ)Ŵ(ξ,0).

| τ | δ=1e-2 | δ=1e-3 | δ=1e-4 | δ=1e-5 | linear strip |
|---|---|---|---|---|---|
| 2 | 0.66 | 1.01 | 1.15 | 1.18 | 1.20 |
| 4 | 0.63 | 1.23 | 1.65 | 1.80 | 1.84 |
| 6 | 0.71 | 1.83 | 2.76 | 3.12 | 3.24 |
| 8 | 0.80 | 2.66 | 4.93 | 5.81 | 6.04 |
| 10 | 0.93 | 3.61 | 8.75 | 11.13 | 11.58 |
| 12 | 1.39 | 4.63 | 14.99 | 21.52 | 22.48 |

 The columns approach the linear prediction as δ → 0, in line with Step 5. (δ = 1e-2, τ = 12 is t = 2.6; there the run without the bump is itself no longer reliable.) Doubling the number of nodes and halving the time step at δ = 1e-3 changes the entries in the fourth digit; so does halving the time step at δ = 1e-5 (tested up to τ = 6). So the remaining distance to the last column is an effect of the finite δ.
 For θ = (1,−1), δ = 1e-5 the response stays bounded: 0.58/0.83, 0.93/0.46, 0.97/0.50, 0.81/0.85 for curves 1/2 at τ = 2, 4, 6, 8 (linear: 0.57/0.82, 0.90/0.43, 0.88/0.47, 0.64/0.77).
 For larger δ the response with θ = (1,−1) does grow later: for δ = 1e-3 it is 3.3/3.1 at τ = 4, for δ = 1e-4 it is 2.7/1.6 at τ = 8 and 14.6/9.3 at τ = 10. There the solution *without* the bump grows as well: its Ḣ²-norm rises from 2.5 to about 7-8 at t ≈ 0.4 in both runs, i.e. at a fixed
 physical time, not at a fixed τ. So this is the O(1)-time dynamics of a pair of opposite patches and not an effect of the gap; in the variable τ it moves to infinity as δ → 0.
 For θ = (1,2), δ = 1e-4, τ = 8 it is 16.3/11.5 (linear: 24.4/17.3): same trend, not yet converged.
 For α = 0.1, θ = (1,1), curve 2 at τ = 8: 1.18, 1.67, 2.03 for δ = 1e-4, 1e-5, 1e-6 (linear: 2.42). Convergence is slower here, because the time unit δ^(0.2) decreases slowly.

5. `num/symbolic_checks.py`, `num/symbolic_checks2.py`: the identity behind (3.6), the formulas for S_i, N², exp(−iξτN) and 𝒢, and the conserved quadratic forms of Section 5, by computer algebra.
6. `num/heuristic_regime.py`: for α = 0.1 the threshold of Section 5, above which the linearised flow is bounded, is n = 9.24, 59.05, 552.8 (so n₀ = 10, 60, 553), and the limiting factor is 6.16, 42.0, 402, for θ = (1,2), (1,1.1), (1,1.01). For θ = (1,1), t = 1, the norm of the linearised flow divided by n^(2α) is 1.4391 at n = 1e10
 (2p(1) = 1.4391), and 2.7082 for α = 1/6 (2p(1) = 2.7082).
7. `num/check_L_functional.py`: for two unit discs with a bump at gap δ = 1e-1,…,1e-6, the functional (1.11) is 25.17 for all δ if the signs are opposite, and equals 1/δ from δ = 1e-2 on if they are the same (Remark in Section 0).

8. `num/duality_defect.py`: test of the dual identity behind Section 8. For two explicit arcs with bumps on both, dP/dτ is computed directly from the undifferentiated velocity of these arcs (not from (3.12); u^{ext} = 0 and no cut-off χ_R). The two velocity terms are of order 1e-2 to 1e-1; the sum should tend to 0.
 *Slope 0 at the centre:* it does so like δ^(2α) in all nine cases α = 0.05, 0.1, 1/6 and θ = (1,1), (1,2), (1,−1): 1.7–5.6e-3 at δ = 1e-3, and at δ = 1e-7 0.5–1.3e-3 (α = 0.05), 2.9–7.0e-4 (α = 0.1), 0.9–2.1e-4 (α = 1/6). The local exponents between δ = 1e-6 and 1e-7 are 0.10, 0.20–0.21, 0.33–0.35. (At δ = 1e-8 the values still decrease, but reviewer E found quadrature errors of up to about 20 % there for α = 0.05, 10 % for α = 0.1 and 5 % for α = 1/6.)
 *Slope 0.3δ^(1/4) at the centre*, as (Q1) admits, α = 1/6: a term of order δ^(1/4) is added (found by reviewer D). The sum is below 1e-4 at δ = 1e-8, but for θ = (1,1), (1,2) it changes sign and shows no clean rate.
 *Controls*, α = 1/6, θ = (1,1) / (1,2): with the wrong sign of λ₂^∞ the sum stays at −0.22 / −0.33, with 𝒜 instead of its transpose at −0.056 / −0.084, and with a fixed slope 0.02 at the centre it is 5.8e-4 / 8.1e-4 at δ = 1e-8 (first-order value of that slope term, computed by D: 6.0e-4 / 8.7e-4). For θ = (1,−1) the first two controls would change nothing, since 𝒜 is symmetric and λ₂^∞ = 0.
9. `num/dual_function.py`: (8.4) to 10 digits; the adjoint equation (8.2) with the convolutions done in physical space (relative error ≤ 3.4e-7); the pairing is constant along the linear flow; ‖Ψ₂‖ = c₂.
10. `num/pairing_nonlinear.py`: the pairing P(τ) of Section 8 along the full nonlinear evolution of the two discs of item 4 (α = 1/6, θ = (1,1), b = 0.1, τ₁ = 8), divided by its value P_lin = b∫φ''ψ₂(·,0)dX for the linear flow. ‖ψ(τ)‖ decreases by a factor 10 from τ = 0 to 8.

| τ | δ=1e-3 | δ=1e-4 | δ=1e-5 | δ=1e-6 |
|---|---|---|---|---|
| 2 | 1.055 | 1.025 | 1.006 | 1.001 |
| 4 | −0.493 | 1.015 | 1.030 | 1.007 |
| 6 | 0.585 | −0.131 | 1.019 | 1.019 |
| 8 | −0.033 | −1.113 | 0.530 | 1.015 |

 So P is nearly constant on a range of τ that grows as δ → 0. The deviations are effects of the motion of the pair in physical time, mainly its rotation and the stretching along the contact, which closes the gap: at δ = 1e-4, τ = 8 (t = 0.37) the tangent at c(t) has turned by 0.86 rad, so the slopes are not small, and the minimal gap is 0.82δ. In coordinates along this tangent, 1 − P/P_lin is 0.061, 0.281, 0.718, 1.138 for δ = 1e-4, then 0.012, 0.053, 0.142, 0.310 for
 1e-5 and 0.003, 0.010, 0.025, 0.054 for 1e-6 (τ = 2, 4, 6, 8). This is consistent with a phase error proportional to t = δ^(2α)τ: the deviation is quadratic in a small phase, which gives a factor 10^(4α) ≈ 4.6 per decade. (In a linear strip model of reviewer E, a plausibility check, the rotation alone gives 18–39 % of these values at δ = 1e-5 and 1e-6; rotation, stretching and the finite-gap error of Λ₂ together give 81–92 %.) Half the node density changes the values at δ = 1e-5 by less than 1e-4. (The run at δ = 1e-6 uses half density.) A code of reviewer D with its own dual function and pairing (the contour-dynamics solver is adapted from `num/two_patches.py`; τ₁ = 6, δ = 1e-6) gives P(τ)/P(0) in [1.000, 1.017] for θ = (1,1) and in [0.999, 1.024] for θ = (1,2); at δ = 1e-5 it gives [0.96, 1.03] for (1,1), but for (1,2) the ratio falls to 0.11 at the final time.

11. `num/check_explicit_datum.py`: admissibility and (Q1)–(Q3) for the datum of Corollary 8.2(c), in multiprecision arithmetic for k ≤ 10. The condition b_kΛ_k ≥ 1 holds from k = 8 on for α = 1/6 and from k = 10 on for α = 1/10 (with ε₂ = 1/4). Control: for x_k = 2^(-180k) and α = 1/6 it never holds (b_kΛ_k stays at 1/4).
12. `num/check_exponents.py`: the 31 comparisons of powers of δ used in Section 8, in exact rational arithmetic for α = i/3600, i = 1,…,600. (Reviewer E checked them exactly on the whole interval (0,1/6].)
13. `num/check_published_band.py`: external check of the closed forms p, q, a in the matrix 𝒜 of Step 6. [HSZ, pp. 24–25] print the band of unstable wavenumbers of two flat fronts with opposite jumps, which is our case θ₁ = θ₂. With h half the gap it is h|ξ| < 0.63923 for the Euler equation (here α → 0), and h|ξ| < 0.71129 with the fastest growth at h|ξ| = 0.51756 for SQG (here α → 1/2). In these limits our closed forms give 0.639232, 0.711285 and 0.517559. (Formula (4.5) of [HSZ] itself has the root 0.711285, so the printed 0.71129 is rounded up.) For α = 1/6 they give h|ξ| < 0.68096. Both limits lie outside the range of the Theorem; they test the formulas only.

The reviewers wrote their own codes: A and C for (3.6), (3.12), (3.13), the matrix 𝒜 and the nonlinear evolution of two fronts, B for the constructions of Section 4 and the statements of Section 5, D for (8.4), for (8.7) as an exact identity at finite δ (agreement to 1e-10), for item 8, and for the dual function and the pairing in item 10 (not for the solver), E for the datum of Corollary 8.2(c) and for dP/dτ at τ = 0 in the geometry of that datum (two touching circles, base point x_k), F for (3.6), the limits of dI_i/dτ and dP/dτ, the functions p, q and the constant a, the datum of Corollary 8.2(c), and the nonlinear evolution of two periodic fronts over a flat strip; see `reviews/`. In that last computation, with α = 1/6, θ = (1,2), δ = 1e-7, b = 0.5, the L² norms of the rescaled curvatures divided by b are 54.844 and 38.790 at τ = 12, against 54.842 and 38.792 for the linear system; for θ = (1,−1), δ = 1e-6 they are at most 1 at all printed times up to τ = 24 (rerun: `scratch_repro/revF/`).

---

## 7. What is proved, and what is not

*Proved*: the Theorem, for all 0 < α ≤ 1/6, all θ₁θ₂ > 0 and all touching pairs. Part (b) is self-contained apart from standard analysis: from [JZ] it uses only the definitions and the elementary inequality (1.4), ℓ(γ) ≤ ‖γ‖²\_L∞‖γ‖²\_Ḣ² (integrate |γ'|² by parts in arclength and use Cauchy–Schwarz). Part (a) also uses Theorem 1.6 of [JZ], for existence, uniqueness and the blow-up alternative (1.8) for the separated data. (Without that theorem, the proof in 4.1 still shows that the separated pairs z⁰ₙ → z⁰ have no H² patch solution on [0,1/n] with Ḣ²-norm ≤ n.) We rely on that theorem as stated in the preprint and did not check its proof; the same holds for the results of [JZ] quoted in the Remark in Section 0. There are two proofs of both parts: by compactness (Sections 2–4) and with explicit powers of δ (Section 8).

*Not addressed*:

- *Weaker metrics.* (a) concerns the norm L^∞\_tḢ². We do not show that the data-to-solution map is discontinuous in d_F, or in the L²-type quantity D in which [JZ] state their stability estimate (Proposition 6.4, (6.10)). The bumps have height bδ^(3/2), so they are small in these metrics.
- *Every touching datum.* (b) gives non-existence for a dense set of touching pairs, not for each touching pair. We do not know whether a same-sign touching pair with an H² patch solution exists; for such pairs, if any, uniqueness is not discussed. (Heuristically, non-existence for *every* pair is not to be expected from this mechanism: where the gap is δ, analytic boundaries have content ~ e^(−c/δ) at frequency 1/δ, and the growth factor over a fixed time T is only ~ e^(CTδ^(−2α)) with 2α < 1.)
- *Other solution concepts.* (b) is about Definition 1.5. It does not exclude solutions of (1.7) with the Hausdorff metric in place of d_F (a larger class; [JZ] prove equivalence only in the setting of Theorem 1.6), patch solutions whose Ḣ² norm is infinite or unbounded as t ↓ 0, or weaker solutions.
- *Smoother data.* The datum in (b) is H², but its curvature is unbounded near the contact point. Nothing is claimed for smoother touching data.
- *Constants and rates.* The constants C_\*, ε_\* of Section 8 are not computed, and its exponents are not optimised: the rate there is explicit but very weak. For α = 1/6 and bounded curvature the bound is Λ = δ^(-1/360), so Λ = 2 needs δ = 2^(-360), and in the explicit example the condition b_kΛ_k ≥ 1 first holds at x₈ = 2^(-2048) (α = 1/6, ε₂ = 1/4). The numerical runs of Section 6 show growth at far larger δ.
- Interior touches of patches with opposite signs.

## 8. Explicit error control: a direct proof with rates

Section 3 shows that the errors vanish as δ → 0, without a rate, and then passes to a limit by compactness. Here (3.12) is tested with a solution of the *adjoint* linear equation instead, and no limit is taken. All errors become explicit powers of δ. The result is

- a growth lower bound for separated curves with explicit error control (Proposition 8.1),
- a rate in part (a), an explicit condition on the scales in part (b), and an explicit datum (Corollary 8.2),
- a second proof of the Theorem. It uses Section 1, hypothesis (H0) of Section 2, Steps 1–4 of Section 3 (up to Lemma 3.6), the algebra of Step 6 and the constructions of Section 4. From Step 5 it uses only the notation K₀, K₁, K_ik, a, λ_i^∞, the value of λ₂^∞ computed in the proof of (3.13b), and the elementary bound (3.14).
 It uses none of the limits (3.13), no compactness, and not the inductive Claim in 4.2.

Throughout, 0 < α ≤ 1/6, θ₁θ₂ > 0, and φ ∈ C_c^∞(−1,1) is real with φ ≢ 0, |φ| ≤ 1. The symbols K₀, K₁, K_ik, a and λ_i^∞ are those of Step 5 (λ₁^∞ = 0, λ₂^∞ = (θ₁+θ₂)a), the symbols p, q, 𝒜, m₀, N, n₀, s, k_\* those of Step 6, and σ₁ = −1, σ₂ = +1 are the orientation signs of Section 1. The transpose is denoted by ⊤. To avoid confusion with the signs σ₁, σ₂ the growth rates are called ρ₀, ρ₁ below. ⟨X⟩ = (1+X²)^(1/2).

### 8.1. Statement

**Hypotheses (Q).** Let r₀ ∈ (0,1], A₀ ≥ 1, δ, ω ∈ (0,1) with δ^(2/3) ≤ r₀, b ∈ ℝ, and let z⁰ ∈ PSC(ℝ²)² be a pair of H² curves.

- **(Q0)** z⁰ satisfies (H0) with functions f_i⁰ ∈ H²(−r₀,r₀); f₁⁰(0) = 0, ‖(f_i⁰)''‖\_{L²(−r₀,r₀)} ≤ A₀, ‖z⁰‖\_L∞ ≤ A₀.
- **(Q1)** |(f_i⁰)'(0)| ≤ A₀δ^(1/4), i = 1, 2.
- **(Q2)** |f₂⁰(0) − δ| ≤ A₀δ^(5/4), and f₂⁰ − f₁⁰ ≥ δ/2 on [−δ^(2/3), δ^(2/3)].
- **(Q3)** ‖δ^(1/2)(f_i⁰)''(δX) − b1_{i=2}φ''(X)‖\_{L²(|X| ≤ δ^(-1/4))} ≤ ω, i = 1, 2.

> **Proposition 8.1.** There are C_\* ≥ 1 and ε_\* ∈ (0,1), depending only on α, θ, φ, r₀, A₀, with the following property. Let (Q) hold with δ ≤ ε_\* and ω ≤ ε_\*, put
>
>  Λ = min(δ^(-α²/10), ω^(-1/4)),
>
> and let Λ^(-1) ≤ |b| ≤ 1. Then there is no H² patch solution z on [0, C_\*δ^(2α) log Λ] with initial datum z⁰ and sup_t ‖zᵗ‖\_Ḣ² ≤ Λ.

With n = 1/δ: a bump of Ḣ²-size |b|‖φ''‖\_{L²}, which may be as small as Λ^(-1)‖φ''‖\_{L²}, at frequency ~ n next to a gap ~ 1/n forces the Ḣ² norm above Λ within the time C_\*n^(-2α) log Λ, unless the solution ends before. If ω ≤ Cδ^κ for some κ > 0, then Λ ≥ cn^μ with μ = min(α²/10, κ/4). The exponents are explicit but not optimised, and they are very small: α²/10 ≤ 1/360, so even Λ = 10 needs n ≥ 10^360. The result is an asymptotic statement, not a practical estimate.
The constants C_\*, ε_\* come from finitely many elementary estimates; they could be computed, but we have not done this.

### 8.2. Proof of Proposition 8.1

C denotes constants ≥ 1 that depend only on α, θ, φ, r₀, A₀. "For δ small" means: for δ, ω ≤ ε_\*, with ε_\* depending on the same quantities. Put M = Λ. So M ≤ δ^(-α²/10) and M ≤ ω^(-1/4), and M ≥ ε_\*^(-α²/10) is as large as we like. We use freely that M^k(log(1/δ))^kδ^η ≤ 1 for δ small if η > kα²/10.

#### Step A. The dual function

As s² > 0 at k_\* and ξs(ξ) is continuous there, we can fix η > 0, depending only on α and θ, such that s² > 0 on B = [k_\*−η, k_\*+η] ⊂ (0,∞) and

 ρ₁ ≤ (5/4)ρ₀, where ρ₀ = min_B ξs(ξ) > 0, ρ₁ = max_B ξs(ξ).

Fix χ_B ∈ C_c^∞(k_\*−η, k_\*+η), 0 ≤ χ_B ≤ 1, χ_B ≢ 0, and put c₁ = (1/π)∫ξ²|φ̂|²χ_B dξ, c₂ = ((1/π)∫|φ̂|²χ_B² dξ)^(1/2). Both are positive, since φ̂ is real-analytic and φ̂ ≢ 0. Define τ₁ > 0 by

(8.1) |b| c₁ cosh(ρ₀τ₁) = 4c₂M

(possible, since |b| ≤ 1 and M is large). Then e^{ρ₀τ₁} ≤ 8c₂M/(c₁|b|) ≤ CM², hence τ₁ ≤ C log M and e^{ρ₁τ₁} ≤ (CM²)^(5/4) ≤ CM^(5/2). Put

 T = δ^(2α)τ₁ ≤ C_\*δ^(2α) log Λ ≤ Cδ^(2α) log(1/δ);

this fixes C_\*. It suffices to show that there is no H² patch solution on [0,T] with datum z⁰ and ‖zᵗ‖\_Ḣ² ≤ M. **Suppose that z is one.**

Let Ψ₂ be the real function given by Ψ̂₂(−ξ) = −χ_B(ξ) conj(φ̂(ξ)) e^{iξm₀(ξ)τ₁} for ξ > 0 and Ψ̂₂(ξ) = conj(Ψ̂₂(−ξ)), let Ψ = (0,Ψ₂), and for τ ∈ [0,τ₁] let ψ(·,τ) = (ψ₁,ψ₂) be given by

 ψ̂(ξ,τ) = exp(iξ𝒜(ξ)^⊤(τ₁−τ)) Ψ̂(ξ).

ψ is real and smooth, ψ̂(·,τ) is supported in ±supp χ_B, and ψ(τ₁) = Ψ. Since 𝒜_ik = −σ_kθ_kK̂_ik + λ_i^∞1_{i=k} (p, q and 𝒜 are even in ξ), ∂\_τψ̂ = −iξ𝒜^⊤ψ̂ means

(8.2) ∂\_τψ_k = σ_kθ_k Σ_i K_ik∗ψ_i' − λ_k^∞ψ_k'.

We need two facts:

(8.3) 𝒩(τ) := Σ_i (‖⟨X⟩³ψ_i‖\_{L²} + ‖⟨X⟩³ψ_i'‖\_{L²}) + Σ_{i,k} ‖⟨X⟩³(K_ik∗ψ_i')‖\_{L²} ≤ C(1+τ₁)³e^{ρ₁(τ₁−τ)}, and ‖Ψ₂‖\_{L²} = c₂;

(8.4) ∫φ''ψ₂(·,0) dX = (1/π)∫ξ²|φ̂|²χ_B cosh(ξsτ₁) dξ ≥ c₁ cosh(ρ₀τ₁).

*Proof.* (8.3): multiplication by ⟨X⟩³ costs at most three ξ-derivatives. The Fourier transforms of ψ_i, ψ_i', K_ik∗ψ_i' are ψ̂_i, iξψ̂_i, iξK̂_ikψ̂_i, with factors that are smooth near ±B. On B, with τ' = τ₁−τ ∈ [0,τ₁],
exp(iξ𝒜^⊤τ') = e^{iξm₀τ'}[cosh(ξsτ')Id + i s^(-1)sinh(ξsτ')N^⊤] (as (N^⊤)² = −s²Id), so its j-th ξ-derivative is at most C_j(1+τ₁)^je^{ρ₁τ'}, and the j-th derivative of Ψ̂ is at most C_j(1+τ₁)^j. Leibniz' rule gives (8.3). ‖Ψ₂‖² = (1/2π)∫|Ψ̂₂|² = (1/π)∫|φ̂|²χ_B² = c₂².
(8.4): by Parseval the left side is (1/2π)∫(−ξ²)φ̂(ξ)ψ̂₂(−ξ,0)dξ = (1/π)Re∫\_B(−ξ²)φ̂(ξ)ψ̂₂(−ξ,0)dξ. For ξ ∈ B, ψ̂(−ξ,0) = exp(−iξ𝒜^⊤τ₁)Ψ̂(−ξ). As (N^⊤)₂₂ = −n₀, its second component is −χ_B conj(φ̂)[cosh(ξsτ₁) + i(n₀/s)sinh(ξsτ₁)], and n₀/s is real. ∎

#### Step B. The a-priori quantities, with rates

We take δ so small that T ≤ 1 (as (F3) requires), and that UT + 2δ^(1/2) ≤ r/2 and T^(2/3) ≤ r/2 for the number r = r(r₀,A₀) of (B2). Lemmas 3.2 and 3.3 and the formulas (3.4)–(3.6) hold for each single solution as soon as the statement of Lemma 3.1, up to (3.1), holds for it; they contain no limit in j.

**(B1)** The proof of (F3) bounds U by α, θ and ‖z⁰‖\_L∞ alone, so U ≤ C. Also ℓ_\* ≤ CM², by (1.4).

**(B2)** Lemma 3.1 holds for z on [0,T], for δ small, with r₁ = min(r₀, (64A₀)^(-2)) and r = r₁/2. Its proof uses |(f_i⁰)'| ≤ 1/32 on [−r₁,r₁] (true, since |(f_i⁰)'(x)| ≤ A₀δ^(1/4) + A₀|x|^(1/2)), |f_i⁰(0)| ≤ r₁/32 (true, since |f_i⁰(0)| ≤ 2δ), and only one condition on the
length of the time interval, 2UT ≤ ε₀ℓ₀/4 with ℓ₀ = min(r₁/4, ε₀²/M²). This is TM² ≤ 1/C, which holds for δ small. So r depends on r₀, A₀ only, and constants C(r) are constants C.

**(B3)** S := max_i sup{|∂\_xf_i(x,t)| : 0 ≤ t ≤ T, |x| ≤ UT+2δ^(1/2)} ≤ Cδ^(α/2). Indeed, part (iv) of the proof of Lemma 3.1 shows |∂\_xf_i(x,t)| ≤ sup_{|y| ≤ |x|+h}|(f_i⁰)'(y)| + 8UT/h + 2Mh^(1/2) for |x| ≤ r/2, 0 < h ≤ r/2. With h = T^(2/3) and |(f_i⁰)'(y)| ≤ A₀δ^(1/4) + A₀|y|^(1/2) this gives
 S ≤ A₀δ^(1/4) + A₀(UT+2δ^(1/2)+T^(2/3))^(1/2) + 8UT^(1/3) + 2MT^(1/3) ≤ C(δ^(1/4) + MT^(1/3)),
and MT^(1/3) ≤ Cδ^(2α/3−α²/10)(log(1/δ))^(1/3) with 2α/3 − α²/10 > α/2; also 1/4 > α/2.

**(B4)** *The gap.* Let dc/dt = u₁(c,f₁(c,t),t), c(0) = 0, so |c| ≤ UT ≤ r/4 (the condition 2UT ≤ ε₀ℓ₀/4 in (B2) gives UT ≤ r₁/1024 = r/512). Then for all t ∈ [0,T]

(8.5) |δ^(-1)(f₂−f₁)(c(t),t) − 1| ≤ Cδ^(α/3); (f₂−f₁)(x,t) ≥ δ/4 if |x−c(t)| ≤ ½δ^(2/3); |∂\_x(f₂−f₁)(c(t),t)| ≤ 8Mδ^(1/3).

*Proof.* Let x(·) be c(·) on [0,T], or a solution of dx/dt = u₁(x,f₁(x,t),t) on [0,t_\*], t_\* ≤ T, with |x(t_\*)−c(t_\*)| ≤ ½δ^(2/3). For every t_\* ∈ [0,T] and every x_\* with |x_\*−c(t_\*)| ≤ ½δ^(2/3) there is such a solution with x(t_\*) = x_\*:
solve backwards from x_\* (Peano); the solution stays in |x| ≤ 2UT+½δ^(2/3) < r. So it suffices to estimate the gap along these curves.

(i) y = |x−c| satisfies |dy/dt| ≤ Cy^(1−2α) where y > 0 (F1). As in Lemma 3.5, y(t)^(2α) ≤ (½δ^(2/3))^(2α) + CT ≤ (δ^(2/3))^(2α) for δ small, because T ≤ Cδ^(2α) log(1/δ) is much smaller than δ^(4α/3). So |x(t)−c(t)| ≤ δ^(2/3) on [0,t_\*], in particular |x(0)| ≤ δ^(2/3).

(ii) Let g⁰ = f₂⁰−f₁⁰, so ‖(g⁰)''‖\_{L²} ≤ 2A₀ and g⁰(0) ≤ 2δ. From 0 ≤ g⁰(±δ^(2/3)) ≤ 2δ ± (g⁰)'(0)δ^(2/3) + 2A₀δ we get |(g⁰)'(0)| ≤ (2+2A₀)δ^(1/3), hence g⁰ ≤ C₀δ on [−δ^(2/3),δ^(2/3)] with C₀ = 4+4A₀. So G(t) := (f₂−f₁)(x(t),t) satisfies δ/2 ≤ G(0) ≤ C₀δ.

(iii) As long as 0 < G ≤ 2C₀δ we have |dG/dt| ≤ εG^(1−2α) with ε ≤ Cδ^(α/2). To see this, use the formula for dG/dt in the proof of Lemma 3.5 and argue as in the proof of Lemma 3.4, with the integral over x' split at |x−x'| = δ^(1/2). For |x−x'| ≤ δ^(1/2) we have |x'| ≤ UT+2δ^(1/2), so |f_k'(x')| ≤ S. This gives
 |dG/dt| ≤ C{S G^(1−2α) + δ^(-α)G + ℓ_\*G}, and G ≤ (2C₀δ)^(2α)G^(1−2α). So ε ≤ C(S + δ^α + M²δ^(2α)) ≤ Cδ^(α/2).

(iv) So |G(t)^(2α) − G(0)^(2α)| ≤ 2αεT ≤ Cδ^(2α)·δ^(α/2)log(1/δ) as long as 0 < G ≤ 2C₀δ. For δ small this keeps G in [δ/4, (3/2)C₀δ], so the condition is never violated and the estimate holds on [0,t_\*]. This is the second claim of (8.5). For x = c we have |G(0)/δ−1| ≤ A₀δ^(1/4) by (Q2), and the first claim follows. The third follows from the second as in Lemma 3.5 (paragraph *Slope*). ∎

**(B5)** *Rescaled quantities.* Let F_i, W_i, J, D_ik, Λ_i(X), Q_ik be as in Step 4 (Λ_i(X) is not to be confused with the number Λ = M). Put R = δ^(-α/16), R₂ = δ^(-α/4). For δ small, 4R ≤ R₂ ≤ δ^(-1/2), 2R ≤ δ^(-1/4) and 2Rδ ≤ ½δ^(2/3). For all τ ∈ [0,τ₁], by (3.10), (B3) and (8.5):

(8.6) ‖W_i‖\_{L²(J)} ≤ 2M; |F_i'| ≤ 1/4 and |F_i'(X)−F_i'(X')| ≤ 2M(δ|X−X'|)^(1/2) on J; |F₂'−F₁'|(X) ≤ 8Mδ^(1/3) + 4M(δ|X|)^(1/2) on J;
 for |X|, |X'| ≤ R₂: |D_ii(X,X')| ≤ Cδ^(α/2)|X−X'|, |D_21(X,X')−1| + |D_12(X,X')+1| ≤ C(δ^(α/2)R₂ + δ^(α/3)) ≤ Cδ^(α/4).

#### Step C. The pairing

Let χ ∈ C_c^∞(−2,2), 0 ≤ χ ≤ 1, χ = 1 on [−1,1], χ_R(X) = χ(X/R), ψ̃_i = χ_Rψ_i, and

 P(τ) = Σ_i ∫W_i(X,τ)ψ̃_i(X,τ)dX (W_i = 0 outside J).

On c(t) + δ supp ψ̃_i the gap is at least δ/4, by (8.5). So the proof of Lemma 3.6 applies. For test functions that depend smoothly on τ it gives the additional term ∫W_i∂\_τψ̃_i. With (8.2), P ∈ C¹([0,τ₁]) and

(8.7) P' = Σ_k∫W_kE_k dX + Σ_{i,k}σ_kθ_k∫ψ̃_i'Q_ik dX + Σ_ie_i,

 E_k = Σ_iσ_kθ_k(χ_R·(K_ik∗ψ_i') − k̃_ik) + (Λ_kψ̃_k' − λ_k^∞χ_Rψ_k'), k̃_ik(X') = 1_J(X')∫ψ̃_i'(X)K(X−X',D_ik(X,X'))dX.

**Claim.**

(8.8) |P'(τ)| ≤ CMδ^(α²/2)𝒩(τ).

*Proof.* Note ‖⟨X⟩²ψ̃_i'‖\_{L²} + ‖⟨X⟩ψ̃_i'‖\_{L¹} ≤ C𝒩, ∫ψ̃_i' = 0, and |X| ≤ 2R ≤ R₂/2 on supp ψ̃_i.

(1) *Kernels.* Write χ_R·(K_ik∗ψ_i') − k̃_ik = [K_ik∗ψ̃_i' − k̃_ik] + K_ik∗((1−χ_R)ψ_i)' − (1−χ_R)(K_ik∗ψ_i').
The last term has L²-norm ≤ R^(-3)𝒩. As |ξK̂_ik(ξ)| ≤ C|ξ|^(2α) ≤ C(1+|ξ|), the second has L²-norm ≤ C‖(1−χ_R)ψ_i‖\_{H¹} ≤ CR^(-3)𝒩. For the bracket let first |X'| ≤ R₂. By (8.6),

(8.9) |K(X−X',D_ii)−K₀(X−X')| ≤ Cδ^α|X−X'|^(-2α), |K(X−X',D_ik)−K₁(X−X')| ≤ Cδ^(α/4)⟨X−X'⟩^(-1−2α) (i ≠ k),

so by Young's inequality its L²(|X'| ≤ R₂)-norm is at most C(δ^αR₂^(1−2α) + δ^(α/4))‖ψ̃_i'‖\_{L²} ≤ Cδ^(α/4)𝒩. For |X'| > R₂ use ∫ψ̃_i' = 0: subtract K(−X',D_ik(0,X')), respectively K_ik(−X'), under the integral. As in (3.14), the differences are at most C|X||X'|^(-1−2α)
(the segment has length ≤ 2|X| and first coordinate ≥ |X'|/2 in absolute value). So |k̃_ik(X')| + |K_ik∗ψ̃_i'(X')| ≤ C|X'|^(-1−2α)𝒩, with L²(|X'| > R₂)-norm ≤ CR₂^(-1/2−2α)𝒩. Together,

 ‖χ_R·(K_ik∗ψ_i') − k̃_ik‖\_{L²(ℝ)} ≤ C(R^(-3) + δ^(α/4) + R₂^(-1/2−2α))𝒩 ≤ Cδ^(α²/2)𝒩.

(2) *The coefficients Λ_k.* For |X| ≤ 2R we show |Λ_i(X)−λ_i^∞| ≤ C⟨X⟩δ^(α²/2). For every X, λ_i^∞ = Σ_kσ_kθ_k∫\_ℝ[K_ik(X−X')−K_1k(X')]dX': the integrals converge absolutely, for i = 1 they vanish (translation), and for i = 2 the value was computed in (3.13b). In Λ_i(X)−λ_i^∞ the part |X'| ≤ R₂ is at most
C(δ^αR₂^(1−2α)+δ^(α/4)) ≤ Cδ^(α/4), by (8.9) at (X,X') and at (0,X') (recall K(X',·) = K(−X',·)). For |X'| > R₂ both integrands are at most C⟨X⟩|X'|^(-1−2α), as in (3.14) (now |F_i(X)| ≤ 2+|X| enters), so this part is at most C⟨X⟩R₂^(-2α) = C⟨X⟩δ^(α²/2). Since Λ_kψ̃_k' − λ_k^∞χ_Rψ_k' = (Λ_k−λ_k^∞)ψ̃_k' + λ_k^∞R^(-1)χ'(X/R)ψ_k,
its L²-norm is at most C(δ^(α²/2) + R^(-3))𝒩 ≤ Cδ^(α²/2)𝒩. With (1) and ‖W_k‖ ≤ 2M, the first sum in (8.7) is at most CMδ^(α²/2)𝒩.

(3) *The quadratic terms.* Let p_ik = F_k'(X')−F_i'(X), |X| ≤ 2R, X' ∈ J. By (8.6), p_ii² ≤ 4M²δ|X−X'| and p_ik² ≤ CM²(δ^(2/3) + δ|X| + δ|X−X'|) for i ≠ k. *Part |X'| ≤ 4R of Q_ik:* for i = k, |∂\_YK(X−X',D_ii)| ≤ C|X−X'|^(-1−2α), so it is at most CM²δ^(1/2)R^(1−2α). For i ≠ k, |D_ik| ≥ 1/2 and
|∂\_YK| ≤ C⟨X−X'⟩^(-1−2α), so it is at most CM²δ^(-1/2)(δ^(2/3)+δR). Both are ≤ CM²δ^(1/6).
*Part |X'| > 4R,* Q^{far}, as in (3.13c). Here |X'| ≥ 2|X|, so p_ik(X,X')² ≤ CM²(δ^(2/3)+δ|X'|), and |p_ik(X,X')²−p_ik(0,X')²| ≤ |F_i'(X)−F_i'(0)|(|p_ik(X,X')|+|p_ik(0,X')|) ≤ CM²(δ|X|)^(1/2)(δ^(1/3)+(δ|X'|)^(1/2)). Moreover |∂\_YK(−X',D_ik(0,X'))| ≤ C|X'|^(-1−2α) and, as in (3.14),
|∂\_YK(X−X',D_ik(X,X'))−∂\_YK(−X',D_ik(0,X'))| ≤ C|X||X'|^(-2−2α). So |Q^{far}(X)−Q^{far}(0)| is at most

 CM²⟨X⟩ δ^(-1/2)∫\_{4R<|X'|<2r/δ}{|X'|^(-2−2α)(δ^(2/3)+δ|X'|) + δ^(1/2)|X'|^(-1−2α)(δ^(1/3)+δ^(1/2)|X'|^(1/2))}dX' ≤ CM²⟨X⟩(δ^(1/6)+δ^(1/2)+δ^(1/3)+δ^(2α)).

As ∫ψ̃_i' = 0, only this difference enters. Since 1/6 ≥ α, the second sum in (8.7) is at most CM²δ^α𝒩.

(4) *The terms e_i.* From the formula for e_i in the proof of Lemma 3.6, with |F_i(X)| ≤ 2+|X|, |F_i'(X)−F_i'(0)| ≤ 2M(δ|X|)^(1/2) and ℓ_\* ≤ CM²: |e_i| ≤ CM³δ^(2α)𝒩.

By M ≤ δ^(-α²/10), M²δ^α ≤ Mδ^(α−α²/10) ≤ Mδ^(α²/2) and M³δ^(2α) ≤ Mδ^(2α−α²/5) ≤ Mδ^(α²/2). ∎

#### Step D. Conclusion

At τ = 0 we have c(0) = 0 and W_i(X,0) = δ^(1/2)(f_i⁰)''(δX). As supp ψ̃_i ⊂ {|X| ≤ 2R} ⊂ {|X| ≤ δ^(-1/4)} and χ_R = 1 on supp φ, (Q3) gives |P(0) − b∫φ''ψ₂(·,0)dX| ≤ Cω𝒩(0). At τ = τ₁, |P(τ₁)| ≤ ‖W₂(τ₁)‖\_{L²}‖Ψ₂‖\_{L²} ≤ 2c₂M. So by (8.1), (8.4), (8.8) and (8.3)

 4c₂M ≤ |b ∫φ''ψ₂(·,0)dX| ≤ |P(τ₁)| + ∫₀^{τ₁}|P'|dτ + Cω𝒩(0) ≤ 2c₂M + C(Mδ^(α²/2) + ω)(1+τ₁)³e^{ρ₁τ₁}.

By Step A, (1+τ₁)³e^{ρ₁τ₁} ≤ C(1+log M)³M^(5/2) ≤ CM³. Hence 2c₂ ≤ C(M³δ^(α²/2) + M²ω) ≤ C(δ^(α²/5) + ω^(1/2)), since M ≤ δ^(-α²/10) and M ≤ ω^(-1/4). This is false for δ, ω ≤ ε_\* if ε_\* is small enough. ∎

### 8.3. Consequences for the Theorem

> **Corollary 8.2.** Let z⁰ be a touching pair in the normal form of Section 4, θ₁θ₂ > 0. C_\* is the constant of Proposition 8.1; by Step A it depends only on α, θ, φ.
>
> **(a)** Let ω(δ) = max_i‖(f_i⁰)''‖\_{L²(−δ^(3/4),δ^(3/4))} and Λ(δ) = min(δ^(-α²/10), ω(δ)^(-1/4)), so Λ(δ) → ∞ as δ → 0. For all small δ > 0 the separated pair z^δ of Section 4.1 with b = 1/Λ(δ) satisfies ‖Ψ_δ∘z̃₂ − z̃₂‖\_{H²(𝕋)} ≤ C(z⁰,φ)/Λ(δ), and its solution z_δ on [0,T_δ) from Theorem 1.6 satisfies
>
>  sup{‖z_δᵗ‖\_Ḣ² : 0 ≤ t < T_δ, t ≤ C_\*δ^(2α) log Λ(δ)} > Λ(δ).
>
> If the curvature of both curves is bounded near the contact point, then Λ(δ) = δ^(-α²/10) for all small δ.
>
> **(b)** In Section 4.2 let ω_k = ‖(f₁⁰)''‖\_{L²(0,2x_k)} + ‖(f₂^♯)''‖\_{L²(0,2x_k)} and Λ_k = min(δ_k^(-α²/10), ω_k^(-1/4)). If (x_k) is admissible and b_kΛ_k ≥ 1 for infinitely many k, then the touching pair z̄ has no H² patch solution on [0,T), for any T > 0.
>
> **(c)** Let z₁⁰, z₂⁰ be the unit circles with centres (0,−1) and (0,1). Let g(x) = 2 − 2(1−x²)^(1/2), x₁ = 2^(-16), x_{k+1} = x_k² (so x_k = 2^(-2^(k+3))), δ_k = g(x_k), and let z̄₂ be z₂⁰ with its lowest arc y = 1−(1−x²)^(1/2) replaced near 0 by
>
>  y = 1 − (1−x²)^(1/2) + ε₂ Σ_{k≥1} 2^(-k) δ_k^(3/2) φ((x−x_k)/δ_k).
>
> For all small ε₂ > 0, (z₁⁰, z̄₂) is a touching pair that has no H² patch solution on [0,T), for any T > 0, any α ∈ (0,1/6] and any θ₁, θ₂ with θ₁θ₂ > 0. How small ε₂ has to be depends only on φ. The H²-distance of (z₁⁰, z̄₂) from the pair of circles tends to 0 as ε₂ → 0.

(If ω(δ) or ω_k vanishes, the minimum is the other entry; in Proposition 8.1 one can then take any small positive ω.)

*Proof.* (a) ω(δ) → 0 because (f_i⁰)'' ∈ L². The bound for Ψ_δ∘z̃₂ − z̃₂ is in Section 4.1, as δ ≤ 1/Λ(δ). We check (Q) for z^δ with r₀/2 in place of r₀ and ω = ω(δ); A₀ depends on z⁰, V and φ, and δ^(2/3) ≤ r₀/2 for small δ. (Q0): (H0) was checked in 4.1; f₁(0) = 0; ‖f_i''‖\_{L²} ≤ ‖(f_i⁰)''‖\_{L²(−r₀,r₀)} + ‖φ''‖\_{L²}; ‖z^δ‖\_L∞ ≤ ‖z⁰‖\_L∞ + C(V). (Q1): f₁'(0) = 0, f₂'(0) = bδ^(1/2)φ'(0). (Q2): f₂(0) = δ + bδ^(3/2)φ(0), and the gap is ≥ δ − bδ^(3/2) ≥ δ/2.
(Q3): the difference is δ^(1/2)(f_i⁰)''(δX), with L²(|X| ≤ δ^(-1/4))-norm ‖(f_i⁰)''‖\_{L²(|x| ≤ δ^(3/4))} ≤ ω(δ). So Proposition 8.1 applies for small δ. If T_δ > C_\*δ^(2α) log Λ(δ), it gives the claim. Otherwise T_δ < ∞ and the supremum is ∞ by (1.8). If the curvature is bounded near 0, then ω(δ) ≤ Cδ^(3/8), so ω(δ)^(-1/4) ≥ cδ^(-3/32) > δ^(-α²/10) for small δ, as α²/10 ≤ 1/360.

(b) Let k be one of these indices, k large. Translate (x_k, f₁⁰(x_k)) to the origin. We check (Q) with r₀/4 in place of r₀, δ = δ_k, b = b_k, ω = ω_k and A₀ independent of k. By (4.2), δ_k^(2/3) ≤ x_k/4 ≤ r₀/32 < r₀/4.
(Q0): the box of half-width r₀/4 about (x_k,f₁⁰(x_k)) lies in Q_{r₀/2}, where the curves are graphs. For |x−x_k| ≤ r₀/4 (so |x| ≤ 3r₀/8) we have |f_i(x)| ≤ |x|/16 + ε₁x² + max_l δ_l ≤ (3/128 + 9/128 + 1/181)r₀ and |f₁⁰(x_k)| ≤ r₀/128, so |f_i(x)−f₁⁰(x_k)| ≤ r₀/8. The bound for ‖f_i''‖\_{L²} is in 4.2.
(Q1): f₁⁰ and f₂^♯ have derivative 0 at 0, so their derivatives at x_k are at most Cx_k^(1/2), and ε₁x_k² ≤ δ_k gives x_k^(1/2) ≤ (δ_k/ε₁)^(1/4); the bump contributes at most b_kδ_k^(1/2)|φ'(0)|. (ε₁ is fixed, so A₀ may depend on it.)
(Q2): the gap at x_k is δ_k + b_kδ_k^(3/2)φ(0), and for |x−x_k| ≤ δ_k^(2/3) it is at least (2/3)δ_k − b_kδ_k^(3/2) ≥ δ_k/2, by (4.2) and b_k ≤ 1/8.
(Q3): {|x−x_k| ≤ δ_k^(3/4)} ⊂ {|x−x_k| ≤ δ_k^(2/3)} ⊂ [3x_k/4,5x_k/4] ⊂ (0,2x_k) meets no other bump, and β_k contributes exactly b_kφ''. So the left side is at most ω_k.
As δ_k, ω_k → 0 and 1/Λ_k ≤ b_k ≤ 1, Proposition 8.1 applies for large k: there is no H² patch solution with datum z̄ on [0, C_\*δ_k^(2α) log Λ_k] with Ḣ² norm ≤ Λ_k. The lengths of these intervals tend to 0 and Λ_k → ∞. A solution on [0,T) would have bounded Ḣ² norm on [0,T/2], which is a contradiction.

(c) Here x² ≤ g(x) ≤ 2x² for |x| ≤ 1. The first perturbation ε₁x²χ₀ in 4.2 served only to have g^♯ ≥ ε₁x². It is not needed now: take f₂^♯ = f₂⁰, and 1 in place of ε₁ in the check of (Q1). The slope of the circles is ≤ 1/16 for |x| ≤ 1/17, so the normal form holds with r₀ = 1/34. The sequence (x_k) is admissible: x_k ≤ 2^(-16) ≤ r₀/8; x_{k+1} = x_k² ≤ x_k/4; δ_k^(2/3) ≤ 2x_k^(4/3) ≤ x_k/4, since x_k ≤ 2^(-9); and since g is increasing on [0,1],
g(x) ≥ (x_k−δ_k^(2/3))² ≥ x_k²(1−2x_k^(1/3))² ≥ (2/3)g(x_k) for |x−x_k| ≤ δ_k^(2/3), because g(x_k) ≤ x_k²(1+x_k²). The curvature is bounded, so ω_k ≤ Cx_k^(1/2), and for large k Λ_k = δ_k^(-α²/10) ≥ ½x_k^(-α²/5) = ½·2^(2^(k+3)α²/5). As b_k = 2^(-k)ε₂, this gives b_kΛ_k ≥ ½ε₂2^(2^(k+3)α²/5 − k) → ∞, for every α > 0. Now apply (b). The datum depends neither on α nor on θ. The remaining statements are in 4.2;
the smallness conditions on ε₂ there involve only the circles and φ. ∎

*Second proof of the Theorem.* Part (a) of the Theorem follows from Corollary 8.2(a), because Λ(δ) → ∞, C_\*δ^(2α) log Λ(δ) → 0 and z^δ → z⁰ in H². For part (b) choose the x_k one after another so small that (4.2), x_{k+1} ≤ x_k/4 and Λ_k ≥ 1/b_k hold. This is possible for every z⁰, since Λ_k depends only on x_k and tends to ∞ as x_k → 0. Then Corollary 8.2(b) applies. No condition involves the later points of the sequence, so no induction over continuations is needed.

*Numerical checks* (not part of the proof) of the dual identity, of the pairing along the nonlinear flow, of the explicit datum and of the exponents: Section 6, items 8–12.

---

## References

- [JZ] J. Jeon, A. Zlatoš, *Well-posedness and finite time singularity for touching g-SQG patches on the plane*, arXiv:2509.01687. Framework, Theorem 1.6, heuristic.
- [HSZ] J. K. Hunter, J. Shu, Q. Zhang, *Two-front solutions of the SQG equation and its generalizations*, arXiv:1904.13380. Section 4: linear stability of two flat fronts.
- J. Jeon, A. Zlatoš, *Well-posedness for low regularity solutions to the g-SQG equation with regular level sets*, arXiv:2512.16128. Cited for the sign of the kernel in (1.3).
- A. Zlatoš, *Local regularity and finite time singularity for the generalized SQG equation on the half-plane*, arXiv:2305.02427; A. Kiselev, L. Ryzhik, Y. Yao, A. Zlatoš, *Finite time singularity formation for the modified SQG patch equation*, arXiv:1508.07613. Half-plane results, where odd symmetry forces opposite signs.
- A. Kiselev, X. Luo, *The α-SQG patch problem is illposed in C^{2,β} and W^{2,p}*, arXiv:2306.04193. Ill-posedness in C^{2,β} (β < 1) and in W^{2,p}, p ≠ 2, for a suitable range of regularity; a different mechanism, not related to contacts.
