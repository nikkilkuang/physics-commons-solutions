# Review 4: Theorem 3 (gluing), Corollary 2 (uniform isolation), Proposition 4 (no cluster)

Referee: independent AI referee, 27 December 2026. Read: solution.md Sections 1 and 2, and the four scripts check_uniform.py, check_cone.py, check_cluster.py, check_uniform_num.py. Not read: log, plan, status, other reviews, scratch, Sections 3 and 4.
Own scripts and outputs: /workspace/reviews/work5.

## 1. Overall verdict

| Part | Verdict |
|---|---|
| (A) Theorem 3 | **Correct as stated. No serious gap.** One small gap in Step 2 (finding 1, one-line repair) and some places that are too short. |
| (B) Corollary 2 | **Correct. No gap found.** |
| (C) Proposition 4 | **Correct as stated. No serious gap.** One step needs one more sentence (finding 6). The sentence "In words" says more than the proposition (finding 7). |

I tried to break each statement (Section 4). I found no counterexample, no wrong sign and no constant that is secretly non-uniform.

## 2. Findings

**Finding 1. Fixable gap, small (Step 2, "Homotheties").**
Quote: "Let F be a diffeomorphism between connected SO(3)-invariant open subsets of two models ... It maps Killing fields to Killing fields, so by Claim A (i) it maps slices {t}×S² to slices".
In the application F is a limit of transition maps. Its domain is a slab, but nothing says that its image is SO(3)-invariant. Claim A (i) is proved by degrees, so it needs an invariant set and cannot be applied on the image.
*Repair:* pull back instead of pushing forward. If R'_j are the rotation fields of N', then F^*R'_j is a Killing field on the slab, so by (i) it is a rotation field. The map span{R'_j} → span{R_j} is injective, so it is bijective. Hence F maps each slice into a slice, and the image is compact and open in that slice, so it is the whole slice. In particular the image of F is SO(3)-invariant. The rest of the paragraph is then right.

**Finding 2. Clarification (Step 2, "Charts").**
Quote: "Each slice separates S³, so the chain moves on into the part of S³ that it has not met before."
This is true, but it is the central point and two things are not said.
 (a) *Induction.* Let Σ be the slice through the centre of the new chart ψ_{j+1}. The union of the earlier pieces before Σ is connected and does not meet Σ. The part of ψ_{j+1} beyond Σ is also connected and does not meet Σ. Near Σ the transition map is close to the identity, so the two sets lie on different sides of Σ. Since Σ separates S³, they are disjoint. So the chain cannot close up. It cannot branch, because a slab has two ends and a ball has one.
 (b) *A pole on the wrong side.* If ψ_{j+1} is a bowl chart, its pole could a priori lie on the side of ψ_j. Then the known part of ψ_j, of length about 6.5L, would lie inside a ball of the bowl of radius at most 3.5L (up to constants), which contradicts the volume. The only exception is that ψ_j has the same pole, which is harmless.
Also: on the overlaps g₀ = B(s)²ds² + A(s)²γ with B close to u₀ but not equal to it. So s is the arc length of G₀ only up to a factor close to 1. One should say that t (and s) are redefined there.

**Finding 3. Clarification (statement of Theorem 3 and the comment below it).**
 (a) The hypothesis is not invariant under u → cu with g fixed. All models have μ = m−1, so a solution can be δ-close to a model only if μ is close to m−1. Add "u multiplied by a constant so that μ = m−1", as in Corollary 2.
 (b) "The number and the sizes of the tips are not prescribed." By Claim B the hypothesis forces one chain, so there are always exactly two tips. As λ > 0 is fixed there is exactly one sine-cone. So Theorem 3 says nothing about three or more tips on one body: such a configuration has a point that is not close to a model. Better: "The sizes of the tips are not prescribed; closeness at every point already forces exactly two tips."
 (c) λ > 0 is not a real restriction: on S³ the values of μ at the maximum and at the minimum of u force u to be constant if λ ≤ 0, and S³ has no metric of constant curvature ≤ 0.

**Finding 4. Clarification (comment below Theorem 3).**
Quote: "at least one non-LCF piece is needed."
The theorem gives "at least one piece that is not one of the three models". To get "non-LCF" one more argument is needed. It is short, for pieces that are complete or have only conical points of the model type: an LCF piece has the form dt²+a²g_L, u = u(t). For λ = 0 with a conical point it is a trajectory of (2.6) in the plane {Λ = 0} that comes out of P; P attracts in this plane, so it is the constant trajectory, the cone. For λ = 0 without conical points it is the bowl, or it (or a double cover) has two ends and contains a line; then the splitting theorem for the weighted measure makes u constant along t, so μ = 0, a contradiction. For λ > 0 with a conical point it lies on the unstable manifold of P, so it is the sine-cone. For λ > 0 without conical points the piece is already closed and nothing is glued.

**Finding 5. Clarification (Step 3).**
Quote: "So both estimates hold with an additional sup|X|, sup|(k,w)| on the right, uniformly."
For (2.11) the system (𝓛, ∇𝔅) is overdetermined: its symbol is injective, not invertible. The interior estimate is still true and uniform (Douglis–Nirenberg, or the parametrix (P*P)^{-1}P* with frozen coefficients). Please name this.

**Finding 6. Clarification (2.9, "Equality").**
Quote: "This pair is invariant under r ↦ e^{−τ}r and asymptotic to the cone at p_1, so Σ = S² with g_Σ = γ/(m+1), w = β."
"Asymptotic" is only C⁰ closeness here, so one sentence is missing. *Repair:* rescale the given diffeomorphism near p_1 by e^{τ}. The rescaled maps from the cone to (dr²+r²g_Σ, r w) are bi-Lipschitz with constants tending to 1, so a subsequence converges to a distance-preserving map that sends apex to apex. It is a smooth isometry (Myers–Steenrod), and it gives an isometry of the links. u/u_cone → 1 gives w = β.

**Finding 7. Clarification (Proposition 4, "In words").**
Quote: "the tip of a cone cannot be replaced by a group of two or more much smaller tips."
The proposition is about one exact limit space. For a sequence of smooth solutions it applies only if, at the scale of the distances in the group, the solutions converge away from the tips to a space N as in the proposition. This convergence is an extra assumption. Suggested wording: "There is no λ = 0 piece with two or more conical points that is conical at infinity. So a gluing construction cannot replace the tip of a cone by a group of tips that are much smaller than their distances."
The assumption that the tips look like *the* cone is not restrictive. I checked (with the Kazdan–Warner identity on L) that a cone dt²+t²g_L, u = t w with a smooth closed link L and w > 0 solves (E_m) with λ = 0 only if w is constant and L has curvature m+1. So L is the round sphere or RP², and RP² does not embed in S³.

## 3. Verdict per step

### (A) Theorem 3
* **Claim A (i): right.** I rechecked every degree with (2.2). The bracket is m/(m+1) on the cone and on the sine-cone. On the bowl it tends to this value and is analytic, so it cannot vanish on an interval.
* **Claim A (ii): right.** The weight u^{-3} turns dvol_g into dvol_G, so the boundary terms are bounded, not growing. This gives finite energy. The limits at the ends are Killing fields of type 𝒫₁ on the cone, so they are 0, and then the boundary terms vanish.
* **Claim A (iii): right.**
  * Axial, ℓ ≥ 2: the (t,S) equation is algebraic (rederived).
  * Polar, ℓ ≥ 2: the bounds for ξ₀, ξ₁, χ follow from the C^{2,α} bound. The boundary term on the bowl is O(R^{m+1+2σ₋}) and m+1+2σ₋ < −(m+1), so it tends to 0. For λ = 0, Q_ℓ ≥ 0 for every m > 1. On the sine-cone r < 0 for every m > 1. So m ≤ 3 is not needed.
  * Degree 1: ξ₀ = V/b' is used only near the ends, where b' → ±β. The zero of b' on the sine-cone does no harm. The pole of the bowl is covered by the paragraph "Poles".
* **(2.9): right.** The set of pointed models is compact, because sine-cones and bowls converge to the cone when the marked point runs to an end.
* **Claim B: right**, with findings 1 and 2. The transition maps converge in C^{3,α}, not only in C^{3,α'}: ∂²F is expressed by the two Christoffel symbols, which converge in C^{1,α}. Closeness is compared with (g_i,u_i) in every chart, so errors do not add up along the chain. (ii) follows from (i), (2.9) and the bounds on all derivatives.
* **Claim C: right, also when the background is not a solution.** Only the limit has to be a solution. The operator uses the true λ_i, and λ_i u₀^i(t_i)² → λ_N. Type 𝒫₁ survives in the limit because the convergence is SO(3)-equivariant. 𝒬 is self-adjoint with trivial kernel on type 𝒫₁, so it is an isomorphism.
* **Step 4, (2.12) and (2.13): right.** Derived by hand and checked numerically with random data (residuals about 1e-29). In 𝔅 only S_tt and S_{t·} carry a t-derivative, and both with coefficient 1.
* **Step 4, rotation part at the poles: right.** An axial tensor of degree 1 has no constant term (Sym² of R³ contains no copy of R³), so |w|/a = O(r²). a ≥ br/C holds near the poles because the background is close to a bowl there.
* **Step 4, fixed point: right.**
  * Self-map: linear terms ≤ Cε with C independent of K, all other terms ≤ CK²ε².
  * Loss of derivatives: none. Only the norm of φ_X^*h⁰ is used, and h⁰ is only in C^{2,α}. A contraction in these norms would need one more derivative of h⁰; Schauder's theorem avoids this.
  * Compactness and continuity in C^{·,α'}: right. At a fixed point (2.13) holds; I checked the algebra.
  * The final map φ_X∘φ_A is a C^{3,α} diffeomorphism, uniformly, since G₀ has bounded geometry.
* **Step 5: complete.** Φ(x) = 0 and 𝒫₁Φ(x₀) = 0 are enough, so Φ(x₀) need not vanish. 𝔅(𝒫₁k) = 0 is exactly what (2.11) needs. The last paragraph is right: C^{3,α} isometries of a smooth metric are smooth, a faithful 3-dimensional representation of SO(3) is the standard one, and polar coordinates at p then give the smooth form (1.2).

### (B) Corollary 2
* **(2.14), (2.15): right** (rederived). **Fact (1): right**, also at a pole and for m < 2, since F' = 0 at a maximum.
* **Fact (2): right.** b_*² is m/(m+1) times (m−1)/(m+2), so max b > b_*.
* **Fact (3): right.** b ≤ 1 is used for a ≤ ρ. A component of {ρ < ρ'} has no interior minimum of ρ, and it cannot contain both poles.
* **First case: right.** T_i ≤ π, b_i ≥ min(c, b_*), a_i ≥ ρ'b_i away from the poles, and the two regular solutions from the poles match in the middle. The limit may have constant u; Theorem 1 covers this. The condition m ≤ 3 enters only through Theorem 1, so it is not needed when the tips are small.
* **Claim D: right.**
  * *Different tip sizes:* the argument starts from one small tip and proves that the other one is small too. The ratio of the sizes is never used.
  * *More oscillations of b:* they cannot occur for small tips. b is monotone in both parts {b < b_*}, and between them the solution follows the sine-cone, where b has one maximum. The spiral for m < 7 is in (p,q) near P, where q = b' stays close to β > 0.
* **From (g₀^i,u₀^i) to (g_i,u_i): right.** d_i controls exactly the norms in the definition of δ-closeness, because ψ^*G₀ is close to G_N.

### (C) Proposition 4
* **Geodesics avoid the tips: right.** N̄ is proper. C⁰ closeness is enough: in the cone, two points at distance t from the apex have distance at most 2t sin(π/(2√(m+1))) < 2t.
* **Laplacian comparison and q → p_1: right.** The Riccati argument needs only that minimal geodesics between points of N lie in N. In Calabi's argument the shifted point lies on such a geodesic. r_q → r uniformly, so the inequality passes to the limit as a distribution.
* **Monotone quotient with several tips and ends: right.** The cut-off error at a tip is O(t^{m+2}). For R → 0 the quotient tends to θ, for R → ∞ to θ times the number of ends. C⁰ closeness gives r/t → 1 in both cases. u ~ βt with the same β at tips and ends is part of the hypothesis.
* **Equality case: right.** Bochner's formula and the Cauchy–Schwarz step were rederived. They give Hess f = g and ⟨∇u,∇f⟩ = u. For Σ see finding 6.
* **N = {0 < r < R(ω)} and R ≡ ∞: right.** Backward flow lines are minimal geodesics from p_1. A finite R(ω) gives a tip, and different ω give different tips. One finite R(ω₀) would give a new boundary point (r₁,ω₀) for every r₁ > R(ω₀), so infinitely many added points.

## 4. Attempts to break the statements (none succeeded)

1. *Exponents on the imaginary axis on the cone* would destroy Claim C. For m = 1.01, 1.5, 2, 3, 7, 12 and ℓ = 1, 2, 3, 5 I computed all exponents of 𝒬 and of (𝓛,𝔅). For type 𝒫₁ the real parts are at least 1.74 in absolute value (as powers of t). Only the rotation part has the exponent 0, twice. This is exactly the part that Step 4 removes by the twist.
2. *Long necks on backgrounds that are not solutions.* I glued bowl, cone, sine-cone, cone, bowl with cut-offs, with tips from 3e-2 to 1e-9 and total length up to 116. The constants do not decay (Section 5).
3. *Tips of different size.* I searched for LCF solutions with b(0) ≠ b(T), b(0) ≥ 1e-6, m = 1.2, 1.5, 2, 3, and found none. So this case may even be empty. The proof covers it anyway.
4. *Chain closing up or branching:* excluded by separation (finding 2).
5. *m close to 1:* β → 0 and the link radius of G tends to infinity, so the constants get worse (for m = 1.2 the smallest is about 0.003). They are positive for each fixed m, which is all that is claimed.
6. *m > 7, m = 12:* nothing changes, since m < 7 is not used in the proofs.
7. *Conical points with other links:* impossible for smooth closed links (finding 7).
8. *Proposition 4 with k = 1, with several ends, or with N a star-shaped part of the cone:* all excluded by the volume quotient and by the counting of added points.

## 5. Independent computation (all in /workspace/reviews/work5)

* **lin_general_l.py**: own linearisation with ℓ(ℓ+1) as a symbol. Confirms (2.2), H₀ = −2mχ, (2.3), (2.4), the coefficient (ℓ−1)(ℓ+2) of Ψ, the axial equation, and the two statements on χ₁ for ℓ = 1. All residuals are 0. So the step "for all ℓ" in Lemma 2 is confirmed directly.
* **twist_check.py**: (2.12), (2.13) and the useful form 𝔅(k) = div_{G₀}k − tr_{G₀}(k) d log u₀, for random data and an arbitrary background; residuals ≤ 6e-29.
* **indicial.py**: the exponents of item 1. For ℓ = 1 the kernel of (𝓛,𝔅) is exactly the gauge kernel. For ℓ ≥ 2 only σ₊ and σ₋ are added.
* **claimC.py, claimC_refine.py, claimC_conv.py**: constants on glued backgrounds that are **not** solutions.
  * Lowest eigenvalue of 𝒬 in polar degree 1: 0.0114, 0.0368, 0.1385 for m = 1.5, 2, 3 on a refined mesh. These are the limits quoted in 2.8, although I used different backgrounds and a different code. The modes sit at the two tips.
  * L² version of (2.11), polar ℓ = 1, 2, 3, m = 2: about 0.107, 1.71, 2.32. The values stay the same when the total length grows from 26 to 62. For m = 1.2, 3, 5, 12 they change by at most 2 percent once both tips are ≤ 1e-3.
  * My first boundary condition at the poles was too crude for ℓ = 1 and gave values that were too large. The numbers here are from the corrected version. The values q_1 printed in out_claimC_all.txt are on a coarser mesh and up to 10 percent too high.
* **lcf_unequal.py**: (2.14), (2.15), the symmetric solutions with b(0) ≥ 1e-6 for m = 1.2, 1.5, 2, 3, and the search of item 3 (crossings of a curve sampled at 500 points).
* **claimD.py**: largest distance from a small-tip solution to the nearest model, over all points, on G₀-balls of radius 4. For m = 2 it is 4.9, 0.52, 0.035, 0.0020 for b(0) = 0.12, 4.7e-3, 1.8e-4, 7.1e-6. So it tends to 0, as Claim D says. It also suggests that the tips must be quite small before Theorem 3 applies.
* **links_and_volume.py**: the links of finding 7; the volume quotient on the bowl is nonincreasing with limit θ for m = 1.2, 2, 7, 12.
* The four scripts of the author run without error, and their output agrees with the text.

## 6. Not checked

* The papers quoted in Section 1 ([HPW]) were not opened.
* Sections 2.1 to 2.5 were read, and the formulas of 2.3 were rederived. I noticed no error, but I did not referee Lemma 1, the slice claim and the implicit function argument again in detail.
* Claim C was not computed for the axial part and for ℓ ≥ 4. The proof covers them. My numbers are L² constants, not Hölder constants; they are a test, not a proof.
* The search for unequal tips at m = 5 and 6.5 did not finish.
* The third review and reviews/work4, which 2.8 quotes, were not opened, as instructed.
