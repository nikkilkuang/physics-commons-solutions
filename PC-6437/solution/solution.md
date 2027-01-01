# Nonattainment of the exact-data Bartnik mass for nonembedded Euclidean spheres (PC-006437)

**Answer.** Yes, for every noninjective `F`, if the no-horizon condition is read sphere by sphere: an exterior is admissible if no *single* immersed minimal sphere encloses `∂M`, and the topology of `M` is not restricted. Then the infimum is `0` whenever there is an exterior, and no exterior attains it. For stronger no-horizon conditions (several minimal spheres together, or `M ≅ R^3 \ B`) the question is not settled here; see "How the definition is read" in Section 0, and 5.2. For reading (S) (`M ≅ R^3 \ B`, and no closed immersed minimal surface encloses `∂M`) the companion text `strict_v2.md` (in this folder) proves more: the infimum is `0` and not attained for every `F` that is injective on the open ball with `H > 0`, or under its conditions (A), (B) (its Theorem 2), and an overlap class has no exterior at all (its Theorem 3).

## 0. Setting, result, overview

**Data.** `F: B̄ -> R^3` is a smooth immersion of the closed unit ball (smooth up to the boundary), `B` is the open ball, `f = F|_{S^2}`.
The metric `δ_F = F^*δ` is flat; `γ = f^*δ`, `ν` is the outward unit normal along `f`, `H` is the mean curvature of `f` with respect to `ν` (`H = 2` for the unit sphere). `f` is injective if and only if `F` is injective on `B̄`. (If `f` is an embedding, every point off `f(S^2)` has 0 or 1 preimages by degree theory. No point of `f(S^2)` lies in `F(B)`: otherwise the open set `F(B)` would contain points of the unbounded component of `R^3 \ f(S^2)`, which have no preimage.)

**Exteriors.** An *exterior* of `(γ,H)` is a connected smooth 3-manifold `M` with boundary `∂M` identified with `S^2`, with a complete metric `g`, smooth up to `∂M`, such that
- there are a compact `C ⊂ M` and a diffeomorphism `x: M \ C -> R^3 \ (closed ball)` with `g_ij - δ_ij = O_2(|x|^{-τ})` for some `τ > 1/2` (`O_2`: the k-th derivatives are `O(|x|^{-τ-k})`, `k <= 2`);
- `R_g >= 0` and `R_g ∈ L^1(M)`;
- `g` induces on `∂M` exactly the metric `γ` and exactly the mean curvature `H = tr((X,Y) -> g(∇_XN,Y))`, where `N` is the unit normal pointing into `M`. (Sign: `H = 2` for the exterior of the unit ball.)

Nothing is assumed on the topology or the orientability of `M`. A closed immersed surface `S` *encloses* `∂M` if every path from `∂M` to infinity meets `S` (the definition of "surrounds" in [J18]). An exterior is *admissible* if no single immersed minimal sphere (immersion of one `S^2`) encloses `∂M`. `m_B(γ,H)` is the infimum of the ADM mass over the admissible exteriors, if there are any. An exterior is *static vacuum* if there is a function `u > 0`, `u -> 1` at infinity, with `Hess u = u Ric`, `Δu = 0`.

**The question** (PC-006437; it goes back to [A19, Conjecture 4.1]). Let `F` be noninjective; by the equivalence above this means that the immersion `f` of the sphere is noninjective, as in PC-006437. Is it true that either `(γ,H)` has no exterior at all, or no admissible exterior that is static vacuum attains `m_B(γ,H)`?

**Main Theorem.** *Let `F` be a noninjective immersion as above. There is no condition on `H`. Exteriors may have any topology, and "admissible" means that no single immersed minimal sphere encloses `∂M`.*

*(a) Every exterior of `(γ,H)`, static or not, has positive ADM mass.*

*(b) If `(γ,H)` has any exterior, then for every `η > 0` it has an exterior with mass `< η` in which no single immersed minimal sphere encloses `∂M`. So `m_B(γ,H) = 0`.*

*(c) If `H >= 0` everywhere, `(γ,H)` has exteriors.*

*Consequently, with these definitions (see "How the definition is read"), the answer to the question is **yes** for every `F`: either there is no exterior at all, or the infimum `m_B(γ,H)` is `0` and no exterior attains it, whether it is static vacuum or not.*

Exteriors exist if `H >= 0`, by (c); a noninjective `F` with `H > 0` is, for example, a thin round tube about an arc that crosses itself, closed by convex caps. The other alternative occurs, too: `strict_v2.md`, Theorem 3, gives noninjective `F`, with `H < 0` somewhere, for which there is no exterior at all (it is proved there, and it is not used here).

(a) is Theorem 1 (Section 1; essentially known). (b) is Theorem 2 if `H < 0` somewhere (Section 3), and Theorem 3 if `H >= 0` (Section 4). (c) is proved at the end of 4.1.

**How the definition is read.** We read the definition in PC-006437 sphere by sphere: "exteriors without immersed minimal spheres enclosing the boundary" are those in which no single immersed minimal sphere encloses `∂M`. The topology of `M` is free, because PC-006437 does not restrict it. (The plural "spheres" also allows a collective reading, in which no family of minimal spheres may enclose `∂M` together; this is a stronger condition.) [A19, Section 1] has the same wording ("no horizons, i.e. immersed minimal 2-spheres, surrounding `∂M`"). ([A19, Section 3] explains "surrounding" homologically. If one *connected* closed surface is homologous to `∂M`, it also encloses `∂M` in the sense above; so, for single spheres, our admissible exteriors are admissible in that sense, too. If disconnected cycles were allowed, they would not be: in the exteriors below the union of two minimal spheres is homologous to `∂M`.)
The reader should know that the sources probably intend more than this wording says. [J18, Section 5, (iv)] remarks that for the condition "no compact minimal surfaces that surround `∂M`" it does not matter whether the surfaces are spheres. This is true if unions of surfaces count (this is our interpretation of the remark); for single spheres and free topology it is false, as the exteriors below show. The later paper [A23] defines "no horizons" by "no minimal surfaces surrounding `∂M`", without the word sphere. [A19, Section 1] says that "if `H_∂M <= 0` then any extension `(M, g)` has a horizon". This is right if a horizon may have several components (the standard argument, minimising the area, gives a surface that may be disconnected); for single spheres and free topology it is not right, because the construction in Section 3 works for all data that have an exterior and satisfy `H < 0` somewhere. (For the data of a flat ball `H <= 0` everywhere does not occur.) The condition was introduced to rule out that the body is hidden behind a "small neck" ([J18, Section 1]), which is what our exteriors do. Bartnik's original condition, as reported in [AJ19, Section 1] and [J18, Section 5, (i)], excludes every stable minimal 2-sphere, whether it encloses the body or not; it excludes our exteriors, too, because the waists of the necks are stable (`f''(0) > 0` in Lemma 2.3).
This reading matters. The exteriors that prove (b) are diffeomorphic to the connected sum of `R^3 \ B` with a handle, or, if `H < 0` somewhere, of the given exterior with a handle. They contain two disjoint embedded minimal spheres (the waists of two necks). Neither of them encloses `∂M`, but their union does. So:
- The Main Theorem shows that the no-horizon condition in this form is weak: it does not prevent hiding the body behind two small necks, and for this reason `m_B = 0`. The construction does not use that `F` is not injective, and it is not restricted to flat bodies: it gives `m_B = 0` also for some data that come from bodies of positive mass, for example for round spheres in Schwarzschild manifolds (this is sketched in Remark (3) in 4.5). The union of the two waists is the outermost minimal surface of our exteriors (if the necks are small, by Lemma 2.7), and it encloses `∂M`. So the Main Theorem settles the question of PC-006437 with this reading of its definition, not the same question with stronger conventions.
- Only part (a) of the Main Theorem applies to stronger conditions: an infimum `0` is never attained. Part (b) says nothing for the conditions in which `M ≅ R^3 \ B` is required, or in which families of minimal spheres, or unions of closed minimal surfaces, that enclose `∂M` together are excluded, too. Such a condition is used in [AJ19] (`M ≅ R^3 \ B`, no immersed compact minimal surface surrounds `∂M`, with a weaker boundary condition). For these stronger conditions the question is open in general, and the answer may be different: a formal calculation, which is not a proof (the heuristic remark at the end of `strict_v2.md`, 4.2), suggests that it may be negative for small overlaps. What we can prove is stated in 5.2 and proved in `strict_v2.md`.

**Overview of the proof.** (1) If an exterior has mass `0`, then gluing in the flat ball `(B̄,δ_F)` gives a manifold of mass `0` with a corner, hence flat `R^3`, and `F` is injective (Section 1, positive mass theorem with corners).
(2) Suppose that there is a compact "pocket" `P` with `∂P = S^2` and `R >= 0` that induces `(γ,H)` on `∂P`. Join it by two tiny necks to an almost flat `R^3`. This gives an exterior of arbitrarily small mass (Section 2). It remains to choose the pocket and the places of the necks in such a way that no single minimal sphere encloses `∂M`.
(3) If `H(p) < 0` at some point, the pocket is a compactification of the given exterior. The necks are attached very close to points where `H < 0`; there `∂M` is mean convex, seen from `M`, and a barrier shows that no minimal surface passes between `∂M` and the neck (Section 3).
(4) If `H >= 0`, this is not possible. But then we can take `P = B̄` with a metric that is close to `δ_F` in `C^0` (not in `C^1`, because the mean curvature of `∂P` with respect to the normal into `P` has to be `H`, and it is `-H` for `δ_F`), and we construct it such that `P` contains no immersed minimal sphere at all, and such that this remains true after the two necks have been attached, except for the two waists (Section 4; an outline of this part is given there).

*Letters.* Some letters have different meanings in different places; the meaning is always the one introduced last, and it is local: `f` (the boundary immersion; a function of one variable in 2.1 and in Lemma 2.3; the right side of (4.11) in 4.2, 4.3), `X` (the glued manifold in Section 1; the function `(x^1)²+(x^2)²` in Section 3; the set of the places of the bumps in Section 4), `ψ` (the potential on the main sheet in 2.2; the jump function in (4.9)), `T` (an auxiliary function in Lemma 2.7; a subset of a surface in 4.4, 4.5), `w` (a potential in 1.1 and 2.1; the function of a graph in Section 4), `a` (a point in Sections 2 and 3; a normal derivative in 4.2), `e` (the point `(0,0,1)` in 2.2, the point `(0,0,2)` in 4.2, a tangent vector in Lemma 4.8), `η` (the bound for the mass in the theorems; a cutoff function in 1.3). Other letters, such as `L`, `Q`, `Φ`, `θ`, `σ`, are auxiliary and belong only to the proof or the subsection in which they are introduced.

Theorems are numbered 1-3 here. [S] is the supplement (`supplement.md`), an earlier version of this text with partial results by other methods; nothing in Sections 1-4 depends on it. `strict_v2.md` (in this folder) is the companion text for reading (S) (see 5.2); it supersedes Theorems 2 and 3 of [S]. Numerical checks of formulas are listed in the file `README.md` that belongs to this text; no proof depends on them.


## 1. Every exterior has positive mass

**Theorem 1 (rigidity; essentially known).** *If `(M,g)` is an exterior of `(γ,H)`, then `m_ADM(g) >= 0`. If `m_ADM(g) = 0`, then `F` is injective on `B̄` (and `M` is isometric to `R^3 \ F(B)`). Hence for noninjective `F` every exterior has positive mass.*

This is part (a) of the Main Theorem. Here `F` may be injective or not.

**The only cited result** (opened; quoted in substance). [ST02] Y. Shi, L.-F. Tam, arXiv math/0301047, Theorem 3.1. *Setting:* `N` is an orientable complete noncompact 3-manifold
(spin is automatic), `Ω ⊂ N` a bounded domain with smooth boundary, `g` a continuous metric, smooth on `Ω̄` and on `N \ Ω`, Lipschitz near `∂Ω`; the mean curvatures of
`∂Ω` from the two sides agree; there are finitely many ends, on each of which `g_ij - δ_ij = O_2(1/|x|)`; the scalar curvature off `∂Ω` is `>= 0` and in `L^1`. *Conclusion used here:* every end has ADM mass `>= 0`. ([ST02] writes the proof for one end and adds: "the proof for the general case is similar". We need two ends only if `M` is not orientable, see 1.2.)

(If `M ≅ R^3 \ B`, the mass statements in Theorem 1 are contained in D. McFeron, G. Székelyhidi, arXiv 1104.2258, Theorems 1-2; see also P. Miao, arXiv math-ph/0212025, Theorems 1-2. The argument below covers every exterior.)

### 1.1 Glued manifold and the class `𝒞`

Let `(M,g)` be an exterior of `(γ,H)`. Glue `(B̄, F^*δ)` to `(M,g)` along `S^2 = ∂M` by the identity, with the smooth structure given by the normal collars: near `S^2` use coordinates `(p,s)`, `s` = signed distance, `s < 0` in the ball.
This gives a connected complete 3-manifold `X` without boundary and a metric `G`; near `S^2`, `G = ds² + γ_s` with `γ_s` smooth for `s <= 0` and for `s >= 0`, and `γ_0 = γ` from both sides.

Let `𝒞` be the set of continuous metrics `G'` on `X` such that: `G'` is smooth on `B̄` and on `M`; the mean curvatures of `S^2` from the two sides (same normal direction) agree; `G'_ij - δ_ij = O_2(|x|^{-τ'})` in the end for some `τ' > 1/2`;
`R(G') >= 0` off `S^2` and `R(G') ∈ L^1`. The data are matched exactly and `F^*δ` is flat, so `G ∈ 𝒞`. `m` denotes the ADM mass.

**Conformal changes.** Let `G'` satisfy all conditions of `𝒞` except possibly `R >= 0`. Let `q` be smooth with compact support in `X \ S^2`, and consider

  (1.1)  `8Δ_{G'} v = q v`,  `v -> 1` at infinity.

Since `X` has one Euclidean end, `‖w‖_6 <= C_S‖∇w‖_2` for `w ∈ C_c^∞(X)`. If `‖q^-‖_{L^{3/2}}` is small compared with `C_S^{-2}`, then (1.1) has a unique solution with `w = v - 1 ∈ L^6`, `∇w ∈ L^2` (Lax-Milgram for `-8Δw + qw = -q`), and

  (1.2)  `‖∇w‖_2 + ‖w‖_6 <= C‖q‖_{L^{6/5}}`.

- *Regularity.* In the coordinates `(p,s)` the operator is in divergence form with Lipschitz coefficients, so `v ∈ W^{2,p}_loc` for all `p < ∞` and `v ∈ C^1`. The coefficients stay Lipschitz after differentiation in `p`; differentiating the equation
  along `S^2` repeatedly gives the same for all tangential derivatives of `v`. So `v|_{S^2}` is smooth and `v` is smooth up to `S^2` on each side.
- *Decay.* `w ∈ L^6` is harmonic near infinity, so `w -> 0`. For `1/2 < a < 1`, `Δ|x|^{-a} < 0` for large `|x|`; comparison and scaled interior estimates give `w = O_2(|x|^{-a})`.
- *Positivity.* `v^- = max(-v,0)` has compact support; testing (1.1) with it gives `8‖∇v^-‖_2² <= ‖q^-‖_{3/2}‖v^-‖_6²`, so `v^- = 0`, and `v > 0` by the Harnack inequality.
- *Effect.* `R(v⁴G') = v^{-5}(-8Δv + R(G')v) = v^{-4}(R(G') - q)`. The mean curvature of `S^2` becomes `v^{-2}(H + 4∂_ν log v)`, the same from both sides since `v ∈ C^1`. `v⁴G'` is again AF of an order `> 1/2`, and
  since `v ∈ C^1`,

  (1.3)  `16π( m(v⁴G') - m(G') ) = -8 lim_r ∫_{|x|=r} ∂_r v = -8∫_X Δ_{G'}v = -∫_X q v`.

### 1.2 `m >= 0` on `𝒞`

Let `G' ∈ 𝒞` with order `τ'`. Let `χ_ρ` be a cutoff, `1` for `|x| <= ρ`, `0` for `|x| >= 2ρ`, `|∂^kχ_ρ| <= Cρ^{-k}` for `k <= 2`, and
`G_ρ = χ_ρG' + (1-χ_ρ)δ`, `e_ρ = R(G_ρ) - χ_ρR(G')`. Then `e_ρ` is smooth, supported in `𝒜_ρ = {ρ <= |x| <= 2ρ}`, `|e_ρ| <= Cρ^{-2-τ'}`. So
`‖e_ρ‖_{3/2} <= Cρ^{-τ'}` and `‖e_ρ‖_{6/5} <= Cρ^{1/2-τ'}`; both tend to `0`. The metrics `G_ρ` are uniformly equivalent to `G'`, so `C_S` is uniform. For large `ρ` solve (1.1) with `G_ρ` and `q = e_ρ`; call the solution `v = 1+w`.
`Ĝ = v⁴G_ρ` has scalar curvature `v^{-4}χ_ρR(G') >= 0` with compact support. For `|x| >= 2ρ` it is `v⁴δ` with `v` Euclidean harmonic, so it satisfies `O_2(1/|x|)`. As `G_ρ = δ` near infinity, (1.3) gives `16πm(Ĝ) = -∫e_ρ v dV_{G_ρ}`.
Here `|∫e_ρ w| <= ‖e_ρ‖_{6/5}‖w‖_6 -> 0`. With `h = G_ρ - δ = O_2(ρ^{-τ'})` on `𝒜_ρ`, `R(G_ρ)dV = (∂_i∂_jh_ij - ∂_i∂_ih_jj + O(ρ^{-2-2τ'}))dx`; `h` and `∂h` vanish on `|x| = 2ρ`, so
`∫_{𝒜_ρ}R(G_ρ) = -∫_{|x|=ρ}(∂_jh_ij - ∂_ih_jj)x^i/|x| + O(ρ^{1-2τ'}) -> -16πm(G')`, and `∫_{𝒜_ρ}χ_ρR(G') -> 0`. Therefore

  (1.4)  `m(v⁴G_ρ) -> m(G')` as `ρ -> ∞`.

*`X` orientable.* `Ĝ` satisfies the hypotheses of [ST02, Theorem 3.1] with `Ω = B`. So `m(Ĝ) >= 0`, and `m(G') >= 0` by (1.4).
*`X` not orientable.* Pass to the orientation double cover `X̂ -> X`. It is connected; `B̄` and the end `R^3 \ ball` are simply connected and lift to two disjoint copies each. Let `Ω` be the region of `X̂` between the two copies of `S^2` and two large coordinate spheres in the two
ends: a bounded domain, since `X̂` minus balls and ends is connected. The lifted metric is smooth on `Ω̄` and on `X̂ \ Ω`, the mean curvatures of all components of `∂Ω` agree from both sides, and both ends have mass `m(Ĝ)`. So again `m(Ĝ) >= 0` and `m(G') >= 0`.

In particular `m_ADM(g) = m(G) >= 0`: the first claim of Theorem 1.

### 1.3 `m(G) = 0` implies that `G` is flat off `S^2`

Let `m(G) = 0`.
*`R = 0`.* If `R(G) ≢ 0`, choose `ζ ∈ C_c^∞(X \ S^2)`, `0 <= ζ <= 1`, `ζR(G) ≢ 0`, and solve (1.1) with `G' = G`, `q = ζR(G) >= 0`. Then `v⁴G ∈ 𝒞`, because its scalar curvature is `v^{-4}(1-ζ)R(G) >= 0`, and `16πm(v⁴G) = -∫ζR(G)v < 0` by (1.3). This contradicts 1.2.
*`Ric = 0`.* Let `0 <= η ∈ C_c^∞(X \ S^2)` and `G_s = G - sηRic(G)`, `s > 0` small. Since `DR_G(h) = -Δ tr h + div div h - <h,Ric>`, `R(G_s)` is supported in `supp η`, is `O(s)`, and `∫R(G_s) dV_{G_s} = s∫η|Ric|² + O(s²)`. Solve (1.1) with `G' = G_s`, `q = R(G_s)`. By (1.2), `‖w_s‖_6 = O(s)`.
The metric `v_s⁴G_s` lies in `𝒞` (scalar flat), and `16πm(v_s⁴G_s) = -∫R(G_s)v_s = -s∫η|Ric|² + O(s²)`. By 1.2, `∫η|Ric|² = 0`. As `η` is arbitrary, `Ric(G) = 0` on both sides, up to `S^2`; in dimension 3, `G` is flat there.

### 1.4 Smoothness across `S^2`, and conclusion

Let `A_-`, `A_+` be the second fundamental forms of `S^2` from the ball side and from the `M` side. Both sides are flat up to `S^2`, so Codazzi gives `div_γA_± = dH`, and `tr_γA_± = H`. So `A_+ - A_-` is trace-free and divergence-free on `S^2`: it is the real part of a holomorphic quadratic differential, hence zero.
In a flat metric the parallel surfaces satisfy `γ_s(X,Y) = γ((1+sS)X,(1+sS)Y)`, `γ(SX,Y) = A(X,Y)`. This formula therefore holds with the same `S` for `s <= 0` and for `s >= 0`, and `G` is smooth across `S^2`.

So `(X,G)` is a complete smooth flat 3-manifold, `X = R^3/Γ` with `Γ` acting freely by isometries. If `Γ` has at least `k` elements, every point of a metric ball `B_r(x_0) ⊂ X` has at least `k` different preimages in the ball of radius `r + d_k` about a fixed lift of `x_0`, `d_k` independent of `r`. So
`k·vol(B_r(x_0)) <= (4π/3)(r+d_k)³`. The end is AF, so `vol(B_r(x_0)) ~ (4π/3)r³`. Hence `k = 1` and there is an isometry `Φ: (X,G) -> (R^3,δ)`.

`Φ|_{B̄}` and `F` are local isometries from the connected flat manifold `(B̄,F^*δ)` to `R^3`. Near each point of `B`, `Φ∘F^{-1}` (local inverse) is a local isometry between open sets of `R^3`, i.e. the restriction of an element of the full isometry group `Iso(R^3)` (reflections allowed). This element is locally constant, so
`Φ = S_0∘F` on `B̄` for one `S_0 ∈ Iso(R^3)`. As `Φ` is injective, `F` is injective on `B̄`, and `S_0^{-1}∘Φ` maps `M` isometrically onto `R^3 \ F(B)`. ∎

**Remarks.** (i) No sign of `H`, no horizon condition and no staticity is used.
(ii) Theorem 1 is not claimed as new. For the topology `R^3 \ B` it is the argument in Section 4 of [AJ19] (M. Anderson, J. Jauregui, arXiv 1611.08755; see the proof of their Theorem 1.2 and their Remark 4.4, which says for every nonembedded immersion of `B̄`:
"Hence, either m_B(Ω) > 0 or Conjecture II fails at Ω (or both)."). The only change is that uniqueness of local isometries of the ball replaces the nonexistence of Bonnet pairs of spheres.

## 2. Hiding a compact pocket behind two small necks

For a plane `Π ⊂ T_qM` and a function `φ`, `tr_ΠHess φ` is the trace of `Hess φ` on `Π`. On an immersed minimal surface `S`, `Δ_Sφ = tr_{TS}Hess φ`. This also holds at points where `S` touches `∂M`, if `φ` is smooth up to `∂M`. We write `S` also for the image of an immersed surface.

A *pocket* for `(γ,H)` is a compact connected Riemannian 3-manifold `(P,g_P)`, smooth up to `∂P = S^2`, with `R >= 0`, that induces `γ` and `H` on `∂P`, with respect to the normal into `P`.

### 2.1 Closing an exterior to a pocket

**Lemma 2.1.** *Let `(M_1,g_1)` be an exterior of `(γ,H)`. There is a pocket `(P,g_P)` for `(γ,H)` with `R > 0` in a neighbourhood of `∂P`.*

*Proof.* Let `x` be the coordinates in the end, `|x| > r_0`, and `g_1 - δ = O_2(|x|^{-τ})`; we may assume `0 < τ < 1`. For `ϱ >= 2r_0` let `ĝ = g_1` on the part of `M_1` inside `|x| = ϱ`, and `ĝ = δ + χ(|x|/ϱ)(g_1-δ)` for `|x| >= ϱ`, with a smooth `χ`, `0 <= χ <= 1`, `χ = 1` on `(-∞,1]`, `χ = 0` on `[2,∞)`.
Then `ĝ - δ = O_2(|x|^{-τ})` uniformly in `ϱ`; `ĝ = δ` for `|x| >= 2ϱ`; `R(ĝ) >= 0` outside `A_ϱ = {ϱ < |x| < 2ϱ}`, and `R(ĝ) >= -C_1 ϱ^{-2-τ}` on `A_ϱ`. In this proof all constants are independent of `ϱ`.

*The potential.* Let `w` be the `ĝ`-harmonic function with `w = 1` on `∂M_1` and `w -> 0` at infinity. By the maximum principles `0 < w < 1` in the interior and `dw ≠ 0` on `∂M_1`. We claim, for all large `ϱ`,

    c/|x| <= w <= 1/(c|x|)  for |x| >= r_1,        |dw|_ĝ >= c_2 ϱ^{-2}  on A_ϱ.                    (2.1)

Let `σ = τ/2` and `b_± = |x|^{-1} ∓ |x|^{-1-σ}`. Since `Δ_δ |x|^{-1-σ} = σ(1+σ)|x|^{-3-σ}` and `(Δ_ĝ-Δ_δ)b_± = O(|x|^{-3-τ})`, there is `r_1` such that for `|x| >= r_1`: `b_+` is superharmonic, `b_-` is subharmonic (for `ĝ`), and `b_+ >= 1/(2|x|)`.
As `w <= 1`, comparison on `|x| >= r_1` gives `w <= 2r_1 b_+ <= 2r_1/|x|`. Let `ϱ >= 2r_1` and let `w'` be the `g_1`-harmonic function on the part inside `|x| = 2r_1` with the values `1` on `∂M_1` and `0` on `|x| = 2r_1`. Then `w >= w'`, so `w >= c_1 > 0` on `|x| = r_1`, and comparison with a multiple of `b_-` gives the lower bound.
If the second claim were false, there would be `ϱ_j -> ∞` and points `y_j` with `1 <= |y_j| <= 2` such that the functions `W_j(y) = ϱ_j w(ϱ_j y)` satisfy `|dW_j(y_j)| -> 0`. They are harmonic for metrics that converge to `δ` in `C^2_loc(R^3 \ 0)`, and `c <= |y|W_j <= 1/c`. A subsequence converges in `C^1_loc(R^3 \ 0)` to a harmonic function `W` with `c <= |y|W <= 1/c`.
So `W = a/|y|` with `a >= c`, and `|dW| >= c/4` for `1 <= |y| <= 2`, a contradiction.

*The conformal factor.* By (2.1), `w` takes values in `I_ϱ = [c/(2ϱ), 1/(cϱ)]` on `A_ϱ`. Let `C_3 = C_1/(8cc_2²)`. Since `C_3ϱ^{1-τ}|I_ϱ| -> 0`, for large `ϱ` there is a smooth nonincreasing function `k: [0,1] -> [0,1]` with `k = 1` near `0`, `k' <= -C_3ϱ^{1-τ}` on `I_ϱ`, `k(1) = 0`, `k'(1) < 0`. Let `κ_0 = 1/∫_0^1 k` and `f(t) = κ_0∫_0^t k`.
So `f` is concave, `0 < f(t) <= κ_0t` for `0 < t <= 1`, `f(t) = κ_0t` near `0`, `f(1) = 1`, `f'(1) = 0`, `f''(1) < 0`. Put `v = f(w)` and `g_P = v^4ĝ`. Then

    v^5 R(g_P) = -8Δ_ĝ v + R(ĝ)v = -8f''(w)|dw|² + R(ĝ)f(w).

This is `>= 0` outside `A_ϱ`. On `A_ϱ` it is at least `8κ_0C_3ϱ^{1-τ}c_2²ϱ^{-4} - C_1ϱ^{-2-τ}κ_0/(cϱ) = 0`. On `∂M_1` it is at least `-8f''(1)|dw|² > 0`, hence it is positive in a neighbourhood of `∂M_1`.
On `∂M_1` we have `v = 1` and `dv = f'(1)dw = 0`; so the induced metric is `γ`, and the mean curvature is `v^{-2}(H + 4v^{-1}∂_Nv) = H`.

*The point at infinity.* For `|x| >= 2ϱ`, `ĝ = δ`. Let `y = x/|x|²`, so `δ = |y|^{-4}|dy|²`. The Kelvin transform `h(y) = w/|y|` is harmonic for `0 < |y| < 1/(2ϱ)`, and `c <= h <= 1/c` by (2.1). So it extends to a positive harmonic function near `y = 0`. Near `y = 0` we have `v = κ_0w = κ_0|y|h(y)`, thus `g_P = κ_0^4h(y)^4|dy|²`.
Hence `g_P` extends to a smooth metric on the compact manifold `P = M_1 ∪ {∞}`, and `R(g_P) >= 0` also at `∞`. ∎

### 2.2 Unit-spherical points, necks, the main sheet

**Lemma 2.2.** *Let `a` be an interior point of a Riemannian 3-manifold `(N,g)` with `R_g(a) > 0`. For every sufficiently small `r > 0` there is a metric `g'` that equals `g` outside the geodesic ball `B(a,r)`, has `R > 0` in `B(a,r)`, and is isometric to a ball of the unit sphere `S^3` near `a`.*

*Proof.* Use normal coordinates of `g` at `a`, and let `g_S` be the metric of the unit sphere in its normal coordinates, written in the same coordinates `x`. Then `q = g_S - g` satisfies `|∂^kq| <= C|x|^{2-k}`, `k <= 2`. For `0 < r_0 < r` and `L = log(r/r_0)` there is a cutoff `χ` with `χ = 0` near `|x| = r`, `χ = 1` for `|x| <= r_0`, `|∂^kχ| <= C L^{-1}|x|^{-k}`, `k = 1,2` (a function of `log|x|/L`).
Let `g' = g + χq`. Then `∂²g' = (1-χ)∂²g + χ∂²g_S + O(L^{-1})`, and `∂g' = O(|x|)`, `g' = δ + O(|x|²)`. The scalar curvature is `Σ(∂_i∂_jg_ij - ∂_i∂_ig_jj)` up to terms `O(|g-δ||∂²g| + |∂g|²)`. Therefore

    R(g') = (1-χ)R(g) + 6χ + O(L^{-1} + r²) >= min(R_g(a)/2, 6) - C(L^{-1} + r²)

for small `r`. For a given small `r` take `r_0` so small that `L` is large. ∎

**Lemma 2.3 (neck).** *Let `0 < r' < 1/2`. There are `s_1 > 0` and a metric `ds² + f(s)²g_{S^2}` on `S^2 × [-s_1,s_1]`, `f` even, with `R >= 2`, which near each of the two boundary spheres is isometric to a neighbourhood of the boundary of the ball of radius `r'` in the unit sphere `S^3`, with the boundary sphere corresponding to the sphere of radius `r'`.*

*Proof.* Let `ρ_1 = ½ sin r' < 1/4`, `m_0 = ρ_1³/10`. As `∫_{ρ_1/2}^{ρ_1} ρ²dρ = 7ρ_1³/24 > m_0`, there is a smooth function `m` on `(0,∞)` with `m = m_0` on `(0,ρ_1/2]`, `m = 0` on `[ρ_1,∞)` and `-ρ² <= m'(ρ) <= 0`. Let `V(ρ) = 1 - ρ² - 2m(ρ)/ρ`.
On `[ρ_1/2, 2ρ_1]`, `V >= 1 - 4ρ_1² - 0.4ρ_1² > 0`. On `(0,ρ_1/2]`, `V = 1-ρ²-2m_0/ρ` increases for `ρ³ < m_0`, that is, for `ρ < 10^{-1/3}ρ_1`, `10^{-1/3} = 0.464…`, and for `0.46ρ_1 <= ρ <= ρ_1/2` it is at least `1 - 0.25ρ_1² - 0.44ρ_1² > 0`. So `V` has exactly one zero `ρ_*` in `(0,2ρ_1]`, `V > 0` on `(ρ_*,2ρ_1]` and `V'(ρ_*) > 0`.
Let `f` be the solution of `f'' = ½V'(f)`, `f(0) = ρ_*`, `f'(0) = 0`. Then `f` is even, `f'² = V(f)`, and `f` increases for `s > 0` until it reaches `sin r' = 2ρ_1`, at `s = s_1`. For `f >= ρ_1` we have `f'² = 1-f²`, so there the metric is the one of the unit sphere. Finally

    R = -4f''/f + 2(1-f'²)/f² = (2/f²) d/dρ[ρ(1-V(ρ))]|_{ρ=f} = 6 + 4m'(f)/f² >= 2. ∎

The sphere `s = 0` is totally geodesic. If two (different) balls of radius `r'` in Riemannian manifolds are isometric to the ball of radius `r'` in the unit sphere, and their closures are disjoint and slightly larger balls are still unit-spherical, one can remove them and insert the neck. We call this *joining the centres by a neck*. (The isometries that are used for the identification can be composed with a reflection. So we can and do choose them in such a way that the new manifold is orientable, if the given ones are.)

**The main sheet.** Let `e = (0,0,1)`, let `θ >= 0` be a smooth radial function on `R^3` with support in `|x| <= 1/8`, `θ(0) > 0`, and let `ψ > 0` be the solution of `-Δψ = θ(x-e) + θ(x+e)` with `ψ -> 0` at infinity. For `|x| > 2`, `ψ = q_0(1/|x-e| + 1/|x+e|)`, `q_0 = (1/4π)∫θ`. For `λ > 0` let `Q_λ = (R^3, g_λ)`, `g_λ = (1+λψ)^4δ`. This is an asymptotically flat metric with

    R(g_λ) = 8λ(1+λψ)^{-5}(θ(x-e)+θ(x+e)) >= 0,   R(g_λ) > 0 at ±e,   m_ADM(g_λ) = 4λq_0.

**Lemma 2.4.** *Let `φ_c = x_1² + x_2² - ½x_3²`. There is `λ_0 > 0` such that for `0 < λ <= λ_0`, `tr_Π Hess φ_c > 0` for the metric `g_λ` and every plane `Π`, at every point of `R^3`.*

*Proof.* Let `g_λ = e^{2ω}δ`, `ω = 2log(1+λψ)`. Let `n` be the Euclidean unit normal of `Π`. The formula `Hess_{g_λ}φ = ∂²φ - dω⊗dφ - dφ⊗dω + <∇ω,∇φ>δ` gives `e^{2ω}tr_Π Hess_{g_λ}φ_c = tr_Π ∂²φ_c + 2∂_nω∂_nφ_c`, where the traces on the right are Euclidean. Here `tr_Π∂²φ_c = 3 - (2n_1²+2n_2²-n_3²) = 1 + 3n_3² >= 1`,
and `|∂_nω∂_nφ_c| <= 2λ|∇ψ|·2|x| <= Cλ`, because `|x||∇ψ|` is bounded. ∎

Let `e_1 = e`, `e_2 = -e`. We take `λ_0` so small that also

  (2.2)  `tr_ΠHess_{g_λ}|x|² >= 1`   for `0 < λ <= λ_0` and all planes `Π`, at every point of `R^3`;

this is possible, because the same formula gives `(1+λψ)^4tr_ΠHess_{g_λ}|x|² >= 4-Cλ`.

### 2.3 The glued manifold

Let `(P,g_P)` be a pocket for `(γ,H)`, and let `a_1 ≠ a_2` be interior points of `P` with `R(g_P) > 0` at `a_1`, `a_2`. Let `0 < λ <= λ_0`. Let `s_i = d(·,a_i)` be the distance in `(P,g_P)` and `s_i^Q` the `g_λ`-distance to `e_i` in `R^3`. For small `r > 0` change `g_P` in the balls `{s_i < r}` and `g_λ` in the balls `{s_i^Q < r}` by Lemma 2.2 (with a radius `<= r`), so that these four points become unit-spherical points, and join `a_i` with `e_i` by a neck (Lemma 2.3), `i = 1,2`, with a common, sufficiently small `r'`. The result is a connected complete manifold `M_r`, smooth up to `∂M_r = ∂P = S^2`. It consists of

    P_r = P \ ∪_i{s_i < r},   Q'_r = R^3 \ ∪_i{s_i^Q <= r},

with the metrics `g_P` and `g_λ`, and of two closed tubes `Y_1`, `Y_2`, where `Y_i` connects `{s_i = r}` with `{s_i^Q = r}`. The central sphere (`s = 0`) of the neck in `Y_i` is called the *waist* `Z_i`; it is totally geodesic. It divides `Y_i` into two halves: `Y_i^P`, the half next to `P_r`, together with `Z_i`; and `Y_i^Q = Y_i \ Y_i^P`. Each half has a *radial variable* that increases from `Z_i` to the other boundary sphere: first `s` (or `-s`) in the neck, then the distance from `a_i`, or `e_i`.

Scheme of `M_r`, with the dimension reduced:

           almost flat R^3 (metric g_λ), to infinity
      ───────────────╮     ╭───────────────╮     ╭───────────────
                     │     │               │     │
                      ) Z_1 (               ) Z_2 (         waists of the two necks
                     │     │               │     │
             ╭───────╯     ╰───────────────╯     ╰───────╮
             │        a_1                     a_2        │
             │              compact pocket P             │
             ╰═══════════════════ ∂M ════════════════════╯
                    S^2 with the exact data (γ,H)

**Lemma 2.5.** *For small `r`, `M_r` is an exterior of `(γ,H)` with mass `4λq_0`. `M_r` is not separated by one of the waists: for `i = 1,2` there is a path from `∂M_r` to infinity that does not meet `Z_i`.*

*Proof.* The metric has `R >= 0` by Lemmas 2.2, 2.3; `R` has compact support in `Q'_r`, so it is integrable. The only end is that of `Q_λ`. The path goes through the other neck. ∎

**Lemma 2.6 (area growth).** *Let `a` be an interior point of a Riemannian 3-manifold and `s = d(·,a)`. Let `r_3` be so small that `s²` is smooth on the compact ball `{s <= 2r_3}` and `Hess(s²) >= (2-C_5s²)g` there, `C_5r_3² <= 1`. Let `0 < r < r_3`, let `S` be a closed immersed minimal surface in a Riemannian manifold that contains `{r < s < 2r_3}`, with its metric, as an open subset (`S` may leave this set through both of its ends), and let `𝖠(ϱ)` be the area of `S ∩ {r < s < ϱ}`. Then*

  (2.3)  `𝖠(ϱ) <= 3(ϱ/ϱ')²𝖠(ϱ')`  for `r < ϱ <= ϱ' <= r_3`,   and   `∫_{S∩{r<s<ϱ}} s^{-1}dA <= 6ϱr_3^{-2}𝖠(r_3)`  for `r < ϱ <= r_3`.

*Proof.* `Δ_S(s²) = tr_{TS}Hess(s²) >= 4-2C_5s²`. Integrate over `S ∩ {r' < s < ϱ}` for regular values `r' < ϱ` and let `r' -> r`. The boundary term at `s = r'` is `<= 0`, and we get `(4-2C_5ϱ²)𝖠(ϱ) <= 2ϱ∫_{S∩{s=ϱ}}|∇_Ss| <= 2ϱ𝖠'(ϱ)` for almost all `ϱ`, by the coarea formula and `|∇_Ss| <= 1`. So `(log 𝖠)' >= 2/ϱ - C_5ϱ`.
As `𝖠` is nondecreasing, integration gives `𝖠(ϱ) <= e^{C_5ϱ'²/2}(ϱ/ϱ')²𝖠(ϱ')`, the first claim. The second integral is `ϱ^{-1}𝖠(ϱ) + ∫_r^ϱ t^{-2}𝖠(t)dt <= 6ϱr_3^{-2}𝖠(r_3)`. ∎

**Lemma 2.7 (closed minimal surfaces do not reach the main sheet).** *Let the pocket, the points `a_i` and `λ` be fixed. For all sufficiently small `r > 0`, whatever choices are made in 2.3 for this `r`, no closed immersed minimal surface `S` in `M_r` meets `Q'_r ∪ Y_1^Q ∪ Y_2^Q`. If a connected closed immersed minimal surface `S` in `M_r` is contained in `Y_i^P`, then `S ⊂ Z_i`, and the immersion is a diffeomorphism from `S` to `Z_i`.*

*Proof.* (1) *`S` does not meet `Q'_r`.* Let `r_3` be so small that the balls `{s_i^Q <= 2r_3}` are disjoint, lie in `|x| < 2`, and Lemma 2.6 holds for `e_1`, `e_2`. Let `r_2 = r_3/4`, and let `𝖠_i(ϱ)` be the area of `S ∩ {r < s_i^Q < ϱ}`; so `𝖠_i(r_2) <= (3/16)𝖠_i(r_3) <= ½𝖠_i(r_3)`. Let `r < r_2`, `L = log(r_2/r)`, and let `ζ = log(s_i^Q/r)/L` for `r <= s_i^Q <= r_2`, `ζ = 1` on the rest of `Q'_r`, `ζ = 0` on `M_r \ Q'_r`. The function `T = |x|²` satisfies `Δ_ST >= 1` on `S ∩ Q'_r` by (2.2). As `S` is closed and `ζ` is Lipschitz,

    ∫_Sζ <= ∫_SζΔ_ST = -∫_S<∇ζ,∇T> <= C∫_S|∇ζ| <= (C/L)Σ_i∫_{S∩{r<s_i^Q<r_2}}(s_i^Q)^{-1} <= (C'/(Lr_3))Σ_i𝖠_i(r_3) <= (2C'/(Lr_3))Σ_i(𝖠_i(r_3)-𝖠_i(r_2)) <= (2C'/(Lr_3))∫_Sζ,

with constants `C`, `C'` that do not depend on `S` and `r`; the constant `C'` comes from the second inequality in (2.3). If `L > 2C'/r_3`, then `∫_Sζ = 0`. As `ζ > 0` on `Q'_r`, `S` does not meet `Q'_r`.

(2) *The halves of the tubes.* Near every point of `Y_i^P \ Z_i` and of `Y_i^Q` there is an increasing function `T` of the radial variable with `tr_ΠHess T > 0` for all planes `Π`. In the neck, with the metric `ds²+f(s)²g_{S^2}` of Lemma 2.3, take `T = ∫f ds`; `Hess T = f'g`, and `f' > 0` for `s > 0`. In the modified ball take `T = |ξ|²` in the normal coordinates `ξ` at `a_i` or `e_i`; the metric of Lemma 2.2 is `δ+O(|ξ|²)` with first derivatives `O(|ξ|)`, so `Hess|ξ|² = 2δ+O(r²)`. So `Δ_ST > 0` on `S` near such points, and the radial variable cannot have a local maximum on `S` there.
If `S` met `Y_i^Q`, the radial variable would have a maximum on `S ∩ (Y_i^Q ∪ Z_i)` at a point of `Y_i^Q`; since `S` does not meet `Q'_r`, this would be a local maximum on `S`, a contradiction. If `S ⊂ Y_i^P`, the radial variable has a maximum on `S`, which can only be attained on `Z_i`; so `S ⊂ Z_i`. Then the immersion `S -> Z_i` is a covering of a 2-sphere by a closed connected surface, hence a diffeomorphism. ∎

## 3. Data with `H < 0` somewhere

**Theorem 2.** *Let `F` be noninjective, let `H(p) < 0` for at least one `p ∈ S^2`, and suppose that `(γ,H)` has an exterior. Then for every `η > 0` it has an exterior `(M,g)` with `m_ADM(g) < η` in which no connected closed immersed minimal surface, of any genus, encloses `∂M`.
In particular no immersed minimal sphere encloses `∂M`; so `m_B(γ,H) = 0`, and no exterior of `(γ,H)` attains it.*

*Idea.* The pocket is the given exterior, closed at infinity (Lemma 2.1). A connected minimal surface that encloses `∂M` would have to pass between `∂M` and one of the two necks, or to surround both necks on the other side. If the neck is attached very close to a point `p_i` with `H(p_i) < 0`, the first is impossible by the maximum principle: near `p_i` the boundary `∂M` is mean convex as seen from `M`. The second is impossible in almost flat space.

### 3.1 The barrier at a point with `H < 0`

Let `(P,g_P)` be as in Lemma 2.1 and `p ∈ ∂P` with `H(p) < 0`. Extend `g_P` to a smooth metric on a slightly larger open manifold `P^+ ⊃ P`. Let `(x^1,x^2,z)` be coordinates near `p` such that `(x^1,x^2)` are coordinates on `∂P` centred at `p`, `z` is the signed distance to `∂P`, positive in `P`, and `x^1,x^2` are constant along the geodesics normal to `∂P`. Let `X = (x^1)²+(x^2)²`.

**Lemma 3.1.** *There are a compact neighbourhood `Ū = {X <= ρ_0², 0 <= z <= z_0}` of `p` in `P`, constants `L, a_0, h_1 > 0` and `C_4`, such that:*

*(i) `φ̃ = 1 - e^{-Lz} + a_0X` satisfies `tr_Π Hess φ̃ <= -h_1` for all planes `Π` at points of `Ū`; `φ̃(p) = 0`, and `φ̃ > 0` on `Ū \ {p}`;*

*(ii) for `a ∈ Ū`, the function `s = d(·,a)` (distance in `P^+`; on small balls about an interior point `a` it is the distance in `P`) is smooth and `< 1` on `Ū \ {a}`, and `tr_Π Hess log s >= -C_4` there for all planes `Π`.*

*Proof.* (i) At `∂P`, `Δz = H`. So on a small `Ū` we have `Δz <= -h_0 < 0`; let `|Hess z| <= L` there, `L >= 1`. Let `n` be a unit normal of `Π`, and let `n^T` be its component orthogonal to `∇z`. Since `Hess z(∇z,·) = 0`, `tr_Π Hess z = Δz - Hess z(n^T,n^T) <= -h_0 + L|n^T|²`; and `|n^T|² = 1-<n,∇z>²` is the square of the length of the projection `(∇z)^Π`. Therefore

    tr_Π Hess(1-e^{-Lz}) = Le^{-Lz}( tr_Π Hess z - L|(∇z)^Π|² ) <= -Lh_0e^{-Lz} <= -Lh_0e^{-Lz_0} =: -2h_1.

Choose `a_0 > 0` with `a_0|tr_Π Hess X| <= h_1`. (ii) Let `Ū` be so small that it has diameter `< 1` and that `s²` is smooth on it for each `a ∈ Ū`, with `Hess(s²) >= (2-Cs²)g`. Then

    tr_Π Hess log s = tr_Π Hess(s²)/(2s²) - 2|(∇s)^Π|²/s² >= (4-2Cs²)/(2s²) - 2/s² = -C. ∎

Fix such a `Ū` and let `φ_0 > 0` be the minimum of `φ̃` on `{q ∈ Ū: X = ρ_0² or z = z_0}`. Let `a` be the point `X = 0`, `z = t`, where `t ∈ (0,z_0)` is so small that `1-e^{-Lt} <= φ_0/8`, and let `σ` be the segment `{X = 0, 0 <= z <= t}` from `p` to `a`.
For small `r > 0` let `r_+ = √r`. Balls `B(a,·)` are geodesic balls.

**Lemma 3.2.** *Let `r` be small enough, depending on `Ū`, `t` and the constants above. Let `M` be a Riemannian 3-manifold with boundary that contains `Ū \ B(a,r)` with the metric `g_P`, such that `{q ∈ Ū: X < ρ_0², z < z_0} \ B̄(a,r)` is open in `M`. Then no closed immersed minimal surface `S` in `M` meets the sphere `∂B(a,r_+)` or the part of `σ` outside `B(a,r_+)`.*

*Proof.* Let `r` be so small that `r_+ < t/2`, that `B̄(a,r_+)` lies in the interior of `Ū` and `φ̃ <= φ_0/4` on it, and that `β = φ_0/log(1/r)` satisfies `βC_4 <= h_1/2`. On `Ū \ {a}` let `φ̂ = φ̃ + β log(1/s)`. Then:
- `tr_Π Hess φ̂ <= -h_1/2 < 0` for all planes;
- `φ̂ >= φ̃ >= φ_0` where `X = ρ_0²` or `z = z_0`, since `s < 1`; and `φ̂ >= β log(1/r) = φ_0` where `s = r`;
- where `s >= r_+` and `φ̃ <= φ_0/4`, `φ̂ <= φ_0/4 + β log(1/r_+) = ¾φ_0`. This holds on `∂B(a,r_+)` and on the part of `σ` outside `B(a,r_+)`.

Let `ι: S -> M` be the immersion, and suppose that `S` meets the set in the statement. Then the minimum of `φ̂∘ι` on the compact set `ι^{-1}(Ū \ B(a,r))` is less than `φ_0`. By the second item it is attained at a point `q` with `X < ρ_0²`, `z < z_0` and `s > r` at `ι(q)`. So a neighbourhood of `q` in `S` is mapped into `Ū \ B̄(a,r)`, and `φ̂∘ι` has a local minimum at `q`.
Hence `Δ_S(φ̂∘ι)(q) >= 0`. But `Δ_S(φ̂∘ι) = tr_{TS}Hess φ̂ < 0`. (The point `ι(q)` may lie on `∂P`; this makes no difference, since `φ̂` is smooth up to `∂P`.) ∎

*Remark.* `H(p) < 0` is used only in Lemma 3.1(i), and it cannot be avoided in this argument: if `H(p) >= 0`, no function `φ` with `tr_Π Hess φ < 0` for all planes `Π` has a local minimum at `p`. Indeed, at a local minimum `p ∈ ∂P` one has `∇φ = (∂_Nφ)N` with `∂_Nφ >= 0`, and `tr_{T∂P}Hess φ = Δ_{∂P}φ + H∂_Nφ >= 0`.

### 3.2 Proof of Theorem 2

Let `(M_1,g_1)` be an exterior, and `(P,g_P)` the pocket of Lemma 2.1. As `H < 0` on an open set, we can choose two points `p_1 ≠ p_2` in `∂P` with `H(p_i) < 0` and `R(g_P) > 0` near `p_i`. For each of them take `Ū_i`, `t_i`, `a_i`, `σ_i` as in 3.1, with `Ū_1 ∩ Ū_2 = ∅` and `R(g_P) > 0` on `Ū_i`. Let `0 < λ <= λ_0` with `4λq_0 < η`.
Let `r` be so small that Lemma 3.2 applies at `a_1` and `a_2`, that the `g_λ`-balls of radius `r` about `±e` are contained in `|x ∓ e| < 1/10`, and that Lemma 2.5 holds. Let `M = M_r` be the exterior of 2.3 for `a_1`, `a_2`, `λ`; its mass is `4λq_0 < η`.

Let `S` be a connected closed immersed minimal surface in `M`. We show that there is a path from `∂M` to infinity that does not meet `S`. Let `Σ_i = ∂B(a_i,r_+)`. The complement of `Σ_1 ∪ Σ_2` in `M` has two components: `P' = P \ (B̄(a_1,r_+) ∪ B̄(a_2,r_+))`, and the rest `Y`.
`Y` consists of `Q'_r` and of two tubes `Y'_1 ⊃ Y_1`, `Y'_2 ⊃ Y_2`, where `Y'_i` connects `Σ_i` with `{s_i^Q = r}`. By Lemma 3.2, `S` does not meet `Σ_1`, `Σ_2` and the part of `σ_i` outside `B(a_i,r_+)`. So `S ⊂ P'` or `S ⊂ Y`.

*Case `S ⊂ P'`.* Go from `p_1` along `σ_1` to `Σ_1`, and then inside `Y` to infinity. This path does not meet `S`.

*Case `S ⊂ Y`.* On `Q'_r` the metric is `g_λ`. If `S` meets the closure of `Q'_r`, let `q` be a maximum point of `φ_c` on the compact set of the points of `S` over it. By Lemma 2.4, `Δ_Sφ_c > 0`, so `q` cannot lie over the interior; it lies over `{s_i^Q = r}` for some `i`, where `φ_c < 0.1² - ½·0.9² < 0`. Hence `φ_c < 0` on this part of `S`.
Since `φ_c >= 0` on `{x_3 = 0}`, in every case `S ⊂ Y \ {x_3 = 0}`. This set has two components, `Y_+ ⊃ Y'_1` and `Y_- ⊃ Y'_2` (`e_1 = e`, `e_2 = -e`). As `S` is connected, it lies in one of them. If `S ⊂ Y_+`, go from `p_2` along `σ_2` to `Σ_2`, through `Y'_2` to `{s_2^Q = r}`, and to infinity inside `{x_3 < 0}`. This path does not meet `S`. If `S ⊂ Y_-`, use `p_1`, `σ_1`, `Y'_1` and `{x_3 > 0}` in the same way.

So `S` does not enclose `∂M`, and `(M,g)` is admissible. As `η` was arbitrary, `m_B(γ,H) <= 0`. By Theorem 1 every exterior of `(γ,H)` has positive mass, because `F` is not injective. So `m_B(γ,H) = 0`, and no exterior attains it. ∎

## 4. Data with `H >= 0`

**Theorem 3.** *Let `F` be noninjective and `H >= 0`. For every `η > 0` the data `(γ,H)` have an exterior `(M,g)` with `m_ADM(g) < η` that contains exactly two immersed minimal spheres (up to parametrisation), the waists of two necks. They are embedded and disjoint, and neither of them encloses `∂M`. So no immersed minimal sphere encloses `∂M`; `m_B(γ,H) = 0`, and no exterior of `(γ,H)` attains it.*

*Idea.* As in Section 3 the body is hidden in a compact pocket `P`, which is joined to an almost flat `R^3` by two tiny necks. We construct the pocket such that it contains no immersed minimal sphere at all. Its metric is `v^4g'`, where `g'` is almost flat and `∂P` is strictly mean convex as the boundary of `P` for `g'` (`H' < 0`). The change of the mean curvature from `H'` to `H` takes place in a layer of thickness `δ` along `∂P`. In the metric `g'` the minimal surfaces of `v^4g'` are surfaces whose mean curvature vector `4(∇log v)^⊥` is bounded by a constant that does not depend on `δ`.
For a *sphere* the theorem of Gauss-Bonnet then bounds `∫|A|²` by a multiple of the area. On the other hand a closed minimal surface has a definite fraction of its area in the layer, because there is no closed minimal surface in almost flat space. It follows that somewhere in the layer the surface has a sheet of a definite size with small `∫|A|²`, so a graph `z = w(x) >= 0` over a disc of definite size in `∂P` that comes very close to `∂P`. Outside the layer, and away from the bumps that are described next, `w` is strictly superharmonic, so a sheet that leaves the layer cannot come back to it; and a sheet that stays in the layer is excluded by many small "bumps" of `v` along `∂P`: over a bump the mean curvature of the surfaces `{z = const}` is positive also above the layer, `w` would be subharmonic there and would become negative.

### 4.1 The base metric

**Lemma 4.1.** *Let `H >= 0` on `S^2`. For every `ε > 0` there is a smooth metric `g'` on `B̄` with `‖g'-δ_F‖_{C²} <= ε` that induces `γ` on `S^2`, has `R(g') > 0` on `B̄`, and whose mean curvature `H'` on `S^2`, with respect to the normal into `B̄`, satisfies `H' < 0`, `H' < H` and `|H'+H| <= ε`.*

*Proof.* For `δ_F` the mean curvature of `S^2` with respect to the normal into `B̄` is `-H`.

(1) *A function `μ`.* Let `p_*` be a maximum point of `|f|` on `S^2`. As `|F|²` is subharmonic for `δ_F`, `|F| <= |f(p_*)|` on `B̄`; so `ν(p_*) = f(p_*)/|f(p_*)|` and `H(p_*) >= 2/|f(p_*)| > 0`. Let `O' ⊂ S^2` be a closed disc about `p_*` with `H >= h_0 > 0` on `O'`. On the interior of `O'` the functions `1, f_1, f_2, f_3` are linearly independent, because otherwise `f(O')` would lie in a plane.
Fix `0 <= ρ' ∈ C_c^∞(B)`, `ρ' ≢ 0`. By the linear independence there is `μ_+ ∈ C_c^∞(int O')` (of any sign) with

    ∫_{S^2} μ_+ (u∘f) dA = ∫_{S^2} (u∘f) dA + 10 ∫_B ρ' (u∘F) dx   for the four functions u = 1, y_1, y_2, y_3.

Let `μ = μ_+ - 1`. So `∫_{S^2}μ(u∘f)dA = 10∫_Bρ'(u∘F)dx` for all affine functions `u` on `R^3`. (`dA` and `dx` are the area and volume elements of `γ` and `δ_F`.)

(2) *A metric `g''` with mean curvature `-H+tμ`.* We claim: there is a smooth symmetric 2-tensor `𝔥` on `B̄` such that for small `t > 0` the metric `g'' = δ_F+t𝔥` induces `γ`, has the mean curvature `-H+tμ` on `S^2` (normal into `B̄`), and `|R(g'')-20tρ'| <= C_7t²` with a constant `C_7 >= 1`.

We use the functions `F_i` as local coordinates; so `δ_F` has the components `δ_ij`, and the fields `∂_i` are parallel and defined on all of `B̄`. For a symmetric 2-tensor `k` let `𝔥 = k-½(tr k)δ_F`. The linearisation of the scalar curvature at a flat metric is `∂_i∂_j𝔥_ij-Δtr 𝔥 = ∂_i∂_jk_ij`. So `R(δ_F+t𝔥) = t∂_i∂_jk_ij+O(t²)`.
Near `S^2` let `s` be the `δ_F`-distance from `S^2` and `(x,s)`, `x ∈ S^2`, `0 <= s <= s_0`, the normal coordinates; so `δ_F = ds²+γ_s` and `dx = J ds dA`, `J(x,0) = 1`. Let `θ ∈ C^∞([0,∞))`, `θ(s) = -2s` for `s <= s_0/3`, `θ = 0` for `s >= 2s_0/3`, and `k¹ = μ(x)θ(s)J^{-1}ds⊗ds`. For `φ ∈ C^∞(B̄)`, integration by parts along the normals, which are geodesics, gives

    ∫_B k¹_ij∂_i∂_jφ dx = ∫_{S^2}μ∫_0^{s_0}θ ∂_s²φ ds dA = ∫_{S^2}μ( -2φ(x,0)+∫_0^{s_0}θ''φ ds )dA.

So `∂_i∂_jk¹_ij = μθ''J^{-1} =: ρ¹` in `B`, and `ρ¹ ∈ C_c^∞(B)`, because `θ'' = 0` near `s = 0`. With `φ = u∘F`, `u` affine, the left side is `0`, and we get `∫_Bρ¹(u∘F)dx = 2∫_{S^2}μ(u∘f)dA = 20∫_Bρ'(u∘F)dx`. So `ρ² = 20ρ'-ρ¹ ∈ C_c^∞(B)` satisfies `∫_Bρ²(u∘F)dx = 0` for all affine `u`.
Now use twice that a function in `C_c^∞(B)` with integral `0` is the divergence of a vector field in `C_c^∞(B)`: first `ρ² = ∂_iv_i`; as `∫v_i = -∫F_iρ² = 0`, then `v_i = ∂_jz_ij`. Let `k² = ½(z+z^T)`, `k = k¹+k²`, `𝔥 = k-½(tr k)δ_F`. Then `∂_i∂_jk_ij = 20ρ'`, which gives the statement on `R(g'')`. Near `S^2`, `k = -2sμJ^{-1}ds⊗ds`, so `g'' = (1-tsμ/J)ds²+(1+tsμ/J)γ_s`. At `s = 0` the induced metric is `γ`, and the second fundamental form with respect to `∂_s` is `½∂_s((1+tsμ/J)γ_s) = ½∂_sγ_s+½tμγ`; so the mean curvature is `-H+tμ`.

(3) *The metric `g'`.* Let `-Δφ' = ρ'` and `-ΔQ = 1` for the metric `g''`, with zero boundary values. As `t -> 0` these functions converge in `C²(B̄)` to the solutions for `δ_F`; so by the Hopf lemma `Q <= C_8φ'` with `C_8` independent of `t`. Put

    g' = (1-Φ)^4g'',   Φ = tφ'-C_7t²Q.

For small `t`, `0 <= Φ <= 1/2`. Since `Φ = 0` on `S^2`, `g'` induces `γ`; and the derivative of `Φ` in the direction of the inner normal is `>= 0`, so the mean curvature `H'` of `g'` satisfies `H' <= -H+tμ`. Outside `O'` this is `-H-t`, which is `< 0` and `< H`; on `O'` it is `<= -h_0+Ct < 0 < H` for small `t`. And

    (1-Φ)^5R(g') = 8ΔΦ+(1-Φ)R(g'') >= -8tρ'+8C_7t²+10tρ'-C_7t² > 0.

As `t -> 0`, `g' -> δ_F` in `C²` and `H' -> -H` uniformly. ∎

*Proof of part (c) of the Main Theorem.* This part needs only Lemma 4.1 and Section 2. Let `H >= 0` and let `g'` be a metric as in Lemma 4.1. As `H' < H`, the mean curvature can be raised to `H` by a conformal factor that is steep only in a thin layer at the boundary. Let `z` be the `g'`-distance from `∂B̄ = S^2`; near `S^2` it is smooth and `Δ_{g'}z < 0`, because `Δ_{g'}z = H'` on `S^2`. Let `χ(z)` be a cutoff function with support in this neighbourhood, `χ = 1` near `z = 0`; let `ϑ ∈ C^∞([0,∞))`, `ϑ(0) = 1`, `ϑ' <= 0`, `ϑ = 0` on `[1,∞)`, `Θ(s) = ∫_0^sϑ`; let `ψ_0 = (H-H')/4 > 0` on `S^2`, extended by `ψ_0(x,z) = ψ_0(x)` along the normals, and

    v_0 = 1+δψ_0(x)χ(z)Θ(z/δ),   δ > 0 small.

On `S^2` we have `v_0 = 1` and `∂_zv_0 = ψ_0`; so `v_0^4g'` induces `γ` and the mean curvature `H'+4ψ_0 = H`. For `z <= δ`, `Δ_{g'}v_0 = ψ_0ϑ'(z/δ)/δ+ψ_0ϑ(z/δ)Δ_{g'}z+O(δ) <= Cδ`, and for `z >= δ` `v_0-1` is `O(δ)` in `C²`. So the scalar curvature of `v_0^4g'` is `v_0^{-5}(-8Δ_{g'}v_0+R(g')v_0) >= v_0^{-5}(min R(g')-Cδ) > 0` for small `δ`, and `(B̄,v_0^4g')` is a pocket for `(γ,H)` with `R > 0`. By Lemma 2.5 there is an exterior. ∎
(With one neck instead of two one gets an exterior with `M ≅ R^3 \ B`, the exact data `(γ,H)` and arbitrarily small mass. It is not admissible, because the waist of the neck encloses `∂M`. For exteriors without a no-horizon condition compare [A19, (1.4)].)

### 4.2 The pocket: a thin layer and bumps

*Conventions.* `P = B̄`, and `g'` is a metric on `P` as in Lemma 4.1, with a number `ε` that is fixed below; `H'` is its mean curvature on `∂P = S^2`, `z` is the `g'`-distance from `∂P`, `∇`, `|·|`, `<·,·>`, `Hess` refer to `g'`. We extend `g'` to a smooth metric on a 3-sphere `𝕏 ⊃ P`, and `z` near `∂P` to the signed distance. All surfaces are oriented, and an immersed surface `S` in `P` carries the metric induced by `g'`, if nothing else is said; `d_S` is its inner distance, `B^S_ϱ(p)` its inner balls, `A` its second fundamental form (with values in the normal bundle), `H⃗ = tr A` its mean curvature vector, `K` its Gauss curvature. So

  (4.1)  `Δ_Sφ = tr_{TS}Hess φ + <H⃗,∇φ>`   for functions `φ` on `P`,   and   `K = sec(TS) + ½(|H⃗|²-|A|²)`.

If `v > 0` and `g = v^4g'`, then `S` is minimal for `g` if and only if

  (4.2)  `H⃗ = 4(∇log v)^⊥`.

(For `g = e^{2φ}g'` the mean curvature vectors are related by `H⃗_g = e^{-2φ}(H⃗-2(∇φ)^⊥)`; here `φ = 2log v`.) `C` denotes constants that depend only on `F`, on the metric `g'` and, later, on the positions of the mouths and the number `r_3`. They do *not* depend on the set `X`, on `β`, `δ`, `r` (see below) and on the surface `S`. A positive number is "of type `1/C`" if it can be chosen depending only on the same data. `C_F` and `C_F'` denote constants that depend only on `F`.

*Order of the choices.* `F` → `C_F`, `c_1` → `ε` → `g'` → `z_1`, `a_1`, `a_2`, `r_3` → `z_2` → `r_*` → `C_F'`, `K_F`, `C_0`, `c_2`, `τ_0`, `ε_0`, `ϱ_2`, `ϱ_3`, `C_1` → `ϱ` (size of the sheets) → `X` (places of the bumps) → `β` (size of the bumps) → `δ` (thickness of the layer) → `r` (size of the necks). Each quantity depends only on those before it. The number `λ` of the main sheet depends only on `η`; it can be chosen at the beginning.

*The base metric.* Let `C_F = 3max_{S^2}|f|` and `c_1 = 1/(8C_F)`. For the flat metric `δ_F = F^*δ` we have `|∇|F|²| = 2|F| <= 2max|f|` and `tr_ΠHess|F|² = 4`. So we can fix the number `ε` in Lemma 4.1 such that, besides `R(g') > 0`, `H' < 0` and `H' < H`,

  (4.3)  `tr_ΠHess|F|² >= 1` for all planes `Π`,   `|∇|F|²| <= C_F` on `P`,   `|H'+H| <= c_1/100` on `∂P`.

Let `z` be smooth for `z < 2z_1`, and let `(x,z)`, `x ∈ ∂P`, be the corresponding coordinates; `Δz = H'_z` is the mean curvature of `{z = const}`, and we take `z_1` so small that `H'_z < 0` for `z < 2z_1`.

*The places of the mouths.* Fix two points `a_1 ≠ a_2` in the interior of `P`, and a number `r_3 ∈ (0,1)` so small that the balls `{d_{g'}(·,a_i) <= 4r_3}` are disjoint and lie in the interior of `P`, and that for every metric `g` that is sufficiently close to `g'` in `C²` on these balls the functions `s_i = d_g(·,a_i)` satisfy: `{s_i <= 2r_3} ⊂ {d_{g'}(·,a_i) <= 3r_3}`, `s_i²` is smooth there, `Hess_g(s_i²) >= (2-C_5s_i²)g` with a fixed `C_5`, `C_5r_3² <= 1`, and `|Hess s_i| <= C` on `{r_3/2 <= s_i <= 2r_3}`. (The bounds for the second derivatives follow from the comparison theorem for the Hessian of the distance, because the curvature of `g` is bounded, and `Hess_g-Hess` is controlled by the first derivatives of `g-g'`.) So Lemma 2.6 holds for all these `g`. We also take `r_3` so small that `g'` is close to the Euclidean metric in normal coordinates at `a_i` on these balls (used in Lemma 4.8).
Let `z_2 < z_1/2` be so small that `z > 3z_2` on `{d_{g'}(·,a_i) <= 4r_3}`.

*The bump.* Let `𝒩` be a smooth radial function on `R^3` with `-Δ𝒩 >= 0` and `𝒩(y) = 2/|y|` for `|y| >= 1` (the potential of a radial charge density in the unit ball), and `e = (0,0,2)`. For `y_3 >= 0` let `U(y) = 𝒩(y-e)-𝒩(y+e)`. Then `U = 0` for `y_3 = 0`, `-ΔU >= 0`, `U >= 0` (as `𝒩` decreases with `|y|`), and

  (4.4)  `∂_3U(x,0) = b(|x|)`, `b(s) = (1+s²/4)^{-3/2}`;   `U <= C(1+|y|)^{-2}`, `|∂U| <= C(1+|y|)^{-3}`, `|∂²U| <= C(1+|y|)^{-4}`;

  (4.5)  `(3/2)b(s) - 1 < -0.05` for `s >= 6/5`,   `∫_{|x|<6/5}((3/2)b(|x|)-1)dx = 12π(1-1.36^{-1/2})-1.44π > 0.8`.

For `p ∈ ∂P` let `x` be normal coordinates of `γ` at `p`, and `y = (x,z)`. In these coordinates `g'_{ab} = δ_{ab}+O(|y|)`, uniformly in `p`, for `|y| <= 3r_*`, with a fixed `r_* < z_2/3`.

**Lemma 4.2 (bumps).** *Let `X = {p_1,…,p_m} ⊂ ∂P` be a finite set with `H(p_i) >= c_1/4`; let `y^{(i)}` be the coordinates `y` at `p_i`, `P_i(ϱ) = {|y^{(i)}| < ϱ}`, and `D_i = {x ∈ ∂P: d_γ(x,p_i) < 6β/5}`. For every sufficiently small `β > 0` there is `u = u_β ∈ C^∞(P)` with `u = 0` on `∂P` and with the following properties, where `a = ∂_zu|_{∂P}` and `H_1 = H'+4a`. Constants `C_X` may depend on `X`, but not on `β`.*

*(a) `-Δu >= 0`, `u >= 0`, `a >= 0`. As `β -> 0`, `u_β -> 0` in `C^1` on compact subsets of `P \ X`, and in `C³` on `{d_{g'}(·,a_i) <= 4r_3}`.*

*(b) `|∇u| <= C_F'` on `P`, and `|∇u| <= c_1/8` outside of `∪_iP_i(K_Fβ)`; `C_F'` and `K_F >= 1` depend only on `F`.*

*(c) `H_1 < H` on `∂P`, `H_1 < 0` on `∂P \ ∪_iD_i`, and `∫_{D_i}H_1dA_γ >= ½|H'(p_i)|β²`.*

*(d) `|∂_zu(x,z)-a(x)| <= C_X(z/β+β^{3/4})` for `x ∈ D_i`, `0 <= z <= β`.*

*Proof.* Let `κ_i = (3/8)|H'(p_i)|`, let `χ_i`, `χ̃_i` be cutoff functions of `|y^{(i)}|`, `χ_i = 1` for `|y^{(i)}| <= r_*`, `χ_i = 0` for `|y^{(i)}| >= 2r_*`, `χ̃_i = 1` for `|y^{(i)}| <= 2r_*`, `χ̃_i = 0` for `|y^{(i)}| >= 3r_*`, and

    u⁰ = Σ_i κ_iχ_i β U(y^{(i)}/β),   E = Σ_i χ̃_i(1+|y^{(i)}|²/β²)^{-3/2}.

In the coordinates `y = y^{(i)}` we have `|Δ_{g'}φ-Δ_δφ| <= C(|y||∂²φ|+|∂φ|)`. By (4.4) this is `<= C(1+|y|/β)^{-3}` for `φ = βU(y/β)`; the terms with derivatives of `χ_i` are `<= Cβ³`, and they occur only for `r_* <= |y| <= 2r_*`. So `-Δ_{g'}u⁰ >= -C_{11}E` with a constant `C_{11}` as in the conventions. Let `Φ` be the solution of `-Δ_{g'}Φ = C_{11}E` with `Φ = 0` on `∂P`, and `u = u⁰+Φ`.
Then `-Δu >= 0`, hence `u >= 0` and `a >= 0`. We have `‖E‖_{L^4(P)} <= Cmβ^{3/4}`. So by `L^4`-theory and the embedding `W^{2,4} ⊂ C^1` in dimension 3,

  (4.6)  `|Φ|+|∇Φ| <= Cmβ^{3/4}`   on `P`.

For `z >= z_2` `u⁰ = 0` and `E = 0`; so `u = Φ` is harmonic there, and (4.6) and interior estimates give the last statement of (a). If `d_X` is a small number, depending on `X`, then for every point of `P` at most one of the numbers `|y^{(i)}|` is less than `d_X`, and the other terms of `u⁰` contribute at most `C_Xβ³` to `∇u⁰`, by (4.4). With (4.6) this proves (a), and also

  (4.7)  `|∇u| <= C_F''(1+|y^{(i)}|/β)^{-3}+C_Xβ^{3/4}`   where `|y^{(i)}| < d_X`,   `|∇u| <= C_Xβ^{3/4}`   where `|y^{(i)}| >= d_X` for all `i`,

with a constant `C_F''` that depends only on `F`, since `κ_i <= max|H'| <= max H+c_1/100`, `|∂U|` is bounded by an absolute constant, and `g'` is close to `δ` in the coordinates `y`. This gives (b).

(c) By (4.4) and (4.6), where `|x| = d_γ(x,p_i) < d_X`,

  (4.8)  `4a(x) = (3/2)|H'(p_i)|b(|x|/β)+O(C_Xβ^{3/4})`,

and `4a <= C_Xβ^{3/4}` at the other points. Choose `K'`, depending on `g'`, with `(3/2)max|H'|b(K') <= ½min(min|H'|, min(H-H'))`. If `β` is small and `d_γ(x,p_i) >= K'β` for all `i`, then `4a(x) < |H'(x)|` and `4a(x) < H(x)-H'(x)`, so `H_1 < 0` and `H_1 < H`. If `|x| = d_γ(x,p_i) < K'β`, then

    H_1(x) = |H'(p_i)|((3/2)b(|x|/β)-1) + O(C_Xβ^{3/4}),   H(x) = H(p_i)+O(β).

As `b <= 1` and `|H'(p_i)| <= H(p_i)+c_1/100 <= (26/25)H(p_i)`, we get `H_1(x) <= 0.52H(p_i)+O(C_Xβ^{3/4}) < H(x)`; for `|x| >= 6β/5` (4.5) gives `H_1(x) < 0`; and the integral over `D_i` is `|H'(p_i)|β²·(number in (4.5))+O(C_Xβ^{2+3/4})`.

(d) On `D_i × [0,β]` the term `i` of `u⁰` contributes `κ_i(∂_3U(x/β,z/β)-∂_3U(x/β,0)) = O(z/β)` to the difference, the other terms `O(C_Xβ³)`, and `Φ` at most `2sup|∇Φ|`. ∎

*The layer.* Let `ϑ` and `Θ` be as in the proof of part (c) above: `ϑ ∈ C^∞([0,∞))`, `ϑ(0) = 1`, `ϑ' <= 0`, `ϑ = 0` on `[1,∞)`, `Θ(s) = ∫_0^sϑ`; let `χ(z)` be a cutoff function, `χ = 1` for `z <= z_2/2`, `χ = 0` for `z >= z_2`. For `X`, `β`, `u`, `H_1` as in Lemma 4.2 let `ψ = (H-H_1)/4 > 0` on `∂P`, and for small `δ > 0`

  (4.9)  `g = g_{β,δ} = v^4g'`,   `v = 1+u+δψ(x)χ(z)Θ(z/δ)`.

Constants `C_β` may depend on `X` and `β`, but not on `δ`. We have `v >= 1`, and

  (4.10)  `∇v = ∇u + ψ(x)ϑ(z/δ)∇z + O(C_βδ)`   on `P`

(the second term is `0` for `z >= δ`).

**Lemma 4.3.** *Let `X` and `β` be as in Lemma 4.2. For all sufficiently small `δ > 0` (depending on `β` and `X`):*

*(a) `g` induces `γ` and `H` on `∂P`, and `R(g) > 0` on `P`.*

*(b) `4|∇v| <= C_0` on `P` with a constant `C_0 >= 1` that depends only on `F`. So `|H⃗| <= C_0` for every surface `S` that is minimal for `g`.*

*(c) Let `𝓛 = {q ∈ P: |∇v(q)| >= c_1}`. Every `q = (x,z) ∈ 𝓛` satisfies `z <= 2K_Fβ`, and: `q ∈ P_i(K_Fβ)` for some `i`, or `z <= δ` and `H(x) >= c_1/2`.*

*(d) If `β -> 0` and then `δ -> 0`, `g` converges to `g'` in `C²` on `{d_{g'}(·,a_i) <= 4r_3}`. So Lemma 2.6 holds at `a_1`, `a_2` for `g`, with `r_3` and `C_5` as above, if `β` and `δ` are small.*

*Proof.* (a) On `∂P`, `v = 1` and `∂_zv = a+ψ`; so `g` induces `γ` and the mean curvature `H'+4(a+ψ) = H`. For `0 <= z <= δ`, `Δ_{g'}(δψΘ(z/δ)) = ψϑ'(z/δ)/δ+H'_zψϑ(z/δ)+O(C_βδ) <= C_βδ`, since `ϑ' <= 0 <= ϑ` and `H'_z < 0`; for `z >= δ` the function `δψχΘ(z/δ) = δΘ(1)ψχ` is `O(C_βδ)` in `C²`. With Lemma 4.2(a), `-Δ_{g'}v >= -C_βδ`. So `v^5R(g) = -8Δ_{g'}v+R(g')v >= min_PR(g')-8C_βδ > 0` for small `δ`.
(b) As `a >= 0`, `ψ <= (H-H')/4`; so `|∇v| <= C_F'+max(H-H')/4+C_βδ`. The last statement follows from (4.2) and `v >= 1`.
(c) Let `q ∈ 𝓛`, `q ∉ ∪_iP_i(K_Fβ)`. By (4.10) and Lemma 4.2(b), `c_1 <= c_1/8+ψ(x)ϑ(z/δ)+C_βδ`. If `C_βδ <= c_1/8`, then `ϑ(z/δ) > 0`, so `z < δ`, and `ψ(x) >= ¾c_1`. So `H-H' >= 4ψ >= 3c_1` at `x`, and by (4.3) `2H >= 3c_1-c_1/100`. (d) follows from Lemma 4.2(a), since the third term in `v` is `0` for `z >= z_2`. ∎

*The equation for graphs.* Near `∂P` let `g' = dz²+g'_z`, where the `g'_z` are metrics on `∂P`, `g'_0 = γ`. In local coordinates `x^1, x^2` of `∂P` let `J(x,z) = (det g'_z)^{1/2}`. So `∂_zJ/J = H'_z`, which is `H'` for `z = 0`. Let `w >= 0` be a function on an open set of `∂P` with small values, `∇w` its gradient and `|∇w|` its length with respect to `g'_w` (i.e. `g'_z` at `z = w(x)`), and `W = (1+|∇w|²)^{1/2}`. The surface `{z = w(x)}` has the `g`-area `∫v^4WJdx`, taken at `z = w(x)`. So it is minimal for `g` if and only if

  (4.11)  `∂_i( J g'^{ik}_w ∂_kw/W ) = J f`,   `f = 𝖡(x,w,∇w) + 4(∂_zv-<∇v,∇w>)/(vW)`,

where `J`, `v` and the derivatives of `v` are taken at `(x,w(x))`, and `𝖡` is the function `J^{-1}∂_z[(1+g'^{ik}_zϖ_iϖ_k)^{1/2}J]` at `z = w(x)`, with the covector `ϖ_i = ∂_iw(x)`. (We write `𝖡(x,w,ϖ)` for a general covector `ϖ`, and `𝖡(x,w,∇w)` if `ϖ = dw`; the same for `f⁰` in (4.13).) `𝖡` is smooth and depends only on `g'`, and `𝖡(x,0,0) = H'(x)`.
(The Euler-Lagrange equation is `∂_i(v^4Jg'^{ik}∂_kw/W) = ∂_z(v^4(1+|ϖ|²)^{1/2}J)`. Expand the derivatives of `v^4` on both sides and divide by `v^4`; the terms with `∂_zv|∇w|²` cancel.) If one carries out the derivative on the left, (4.11) becomes

  (4.12)  `a^{ik}∂_i∂_kw = f - b_1`,   `a^{ik} = (g'^{ik}_w - W^{-2}∂^iw∂^kw)/W`,   `|b_1| <= C|∇w|`   (if `|∇w| <= 1` and `0 <= w <= z_2`).

By (4.10) and since `v = 1+O(w)`, `|f| <= C` with a constant `C` as in the conventions, i.e. independent of `X`, `β`, `δ`, as long as `|∇w| <= 1`. We shall compare `f` with

  (4.13)  `f⁰(x,w,ϖ) = 𝖡(x,w,ϖ) + 4(∂_zu-<∇u,ϖ>)/((1+u)(1+|ϖ|²)^{1/2})` at `z = w`,   so that   `|f⁰(x,w,ϖ)-H'(x)-4∂_zu(x,w)| <= C(w+|ϖ|)`.

### 4.3 No minimal sheet lies along `∂P`

*An elliptic estimate.* By the Calderón-Zygmund inequality and a perturbation argument there is an absolute constant `ε_1 > 0` such that for measurable functions `a^{ik}` with `|a^{ik}-δ^{ik}| <= ε_1`

  (4.14)  `‖∂²φ‖_{L^4(R²)} <= C‖a^{ik}∂_i∂_kφ‖_{L^4(R²)}`   for all `φ ∈ W^{2,4}(R²)` with compact support,   `C` absolute.

In what follows `𝔻_ϱ(x_0)` is the geodesic disc of radius `ϱ` about `x_0` in `(∂P,γ)`; on it we use normal coordinates `x` of `γ` at `x_0`, or at another point of the disc. Fix an absolute constant `τ_0 ∈ (0,1/100)`, small enough for what follows and for step (2) in the proof of Lemma 4.6, and a number `ϱ_2 > 0` of type `1/C` such that in these coordinates `|a^{ik}-δ^{ik}| <= ε_1` in (4.12), if `|∇w| <= 6τ_0` and `0 <= w <= ϱ_2` on a disc of radius `<= ϱ_2`, and such that `2ϱ_2 < z_2`.
Let `w` be a solution of (4.11) on `𝔻_ϱ(x_0)`, `ϱ <= ϱ_2`, with these bounds. Then `a^{ik}∂_i∂_kw` is bounded by a constant `C`; if we multiply `w` by a cutoff function and use (4.14), we get bounds for `w` in `W^{2,4}(𝔻_{ϱ'}(x_0))`, `ϱ' < ϱ`, which depend only on `C`, `ϱ`, `ϱ'`, and hence in `C^{1,1/2}`.

*The strong maximum principle* is used in the following form: let `w >= 0` be a function in `W^{2,4}_loc ∩ C^1` on a connected open subset of such a disc, with `a^{ik}∂_i∂_kw <= C'(w+|∇w|)` almost everywhere, with a constant `C'`. Then `w = 0` everywhere or `w > 0` everywhere. (Write `|∇w| = <∇w/|∇w|,∇w>`, so `w` is a supersolution of a linear operator with bounded measurable coefficients and zeroth order term `-C'w`. For functions in `W^{2,p}_loc`, `p > 2`, this is a textbook result, see 5.3.)

**Lemma 4.4.** *Let `X` be as in Lemma 4.2 and `0 < ϱ_1 <= ϱ_2`. For all sufficiently small `β > 0` and, depending on `β`, all sufficiently small `δ > 0` the following holds. There are no `x_0 ∈ ∂P` and `w ∈ C^∞(𝔻_{ϱ_1}(x_0))` such that `X ∩ 𝔻_{ϱ_1/2}(x_0) ≠ ∅`, `w >= 0`, `|∇w| <= 6τ_0`, `w(x_0) <= 2K_Fβ`, and the surface `{z = w(x)}` is minimal for `g_{β,δ}`.*

*Proof.* (The bound `w <= ϱ_2` that is needed for the estimates above follows from `w(x_0) <= 2K_Fβ` and `|∇w| <= 6τ_0`, if `β` is small.) Suppose that the lemma is false. Then there are `β_k -> 0`, and for every `k` a sequence `δ_{k,j} -> 0` (`j -> ∞`) with functions `w_{k,j}` on discs about points `x_{k,j}` as in the lemma.

(1) *The limit `δ -> 0`.* Fix `k`, write `β = β_k`, and let `j -> ∞`. For a subsequence `x_{k,j} -> x_k`, a fixed point `p_i ∈ X` lies in all discs `𝔻_{ϱ_1/2}(x_{k,j})`, and by the estimates above `w_{k,j}` converges in `C^1` on compact subsets of `𝔻_{ϱ_1}(x_k)` and weakly in `W^{2,4}_loc` to a function `w = w_k >= 0` with `|∇w| <= 6τ_0`, `w(x_k) <= 2K_Fβ`. The functions `f = f_{k,j}` in (4.11) are bounded by `C`; for a subsequence they converge weakly-* in `L^∞` to a function `f = f_k`, `|f_k| <= C`, and (4.11), (4.12) hold for `w` and `f_k`. Moreover:

  (4.15)  `f_k >= f⁰(x,w,∇w)` almost everywhere,   `f_k = f⁰(x,w,∇w)` almost everywhere on `{w > 0}`,   `f_k = 0` almost everywhere on `{w = 0}`.

Indeed, by (4.10), `f_{k,j} = f⁰(x,w_{k,j},∇w_{k,j})+4ψϑ(w_{k,j}/δ_{k,j})/(vW)+O(C_βδ_{k,j})`. The second term is `>= 0`, and it is `0` where `w_{k,j} >= δ_{k,j}`, hence on every compact subset of `{w > 0}` for large `j`. On `{w = 0}` we have `∇w = 0`, as `w >= 0`, and therefore `∂²w = 0` almost everywhere on `{w = 0}`; so (4.12) gives `f_k = 0` there.

*Two cases.* If `β` is small, the closed discs `D̄_i`, `1 <= i <= m`, are disjoint, and the sum of their diameters is less than `ϱ_1/8`. So there is `σ_k ∈ (¾ϱ_1,(7/8)ϱ_1)` such that the circle `∂𝔻_{σ_k}(x_k)` meets none of them. Let `𝒰_k = 𝔻_{σ_k}(x_k) \ ∪_iD̄_i`. This is a disc without finitely many disjoint closed discs in its interior, so it is connected. On `𝒰_k ∩ {w > 0}`, by (4.15), (4.13) and `H_1 < 0` on `𝒰_k`,

    f_k = f⁰(x,w,∇w) <= H_1(x)+4|∂_zu(x,w)-a(x)|+C(w+|∇w|) <= C_β(w+|∇w|),

since `∂_zu` is smooth up to `∂P` for fixed `β`; on `𝒰_k ∩ {w = 0}`, `f_k = 0`. By (4.12) and the strong maximum principle `w_k = 0` on `𝒰_k`, or `w_k > 0` on `𝒰_k`.

(2) *The first case is impossible, if `k` is large.* Suppose that `w = w_k = 0` on `𝒰_k`. Let `p_i ∈ X` be the point chosen in (1); so `D̄_i ⊂ 𝔻_{σ_k}(x_k)` if `β` is small. Use normal coordinates `x` at `p_i`, and let `φ(ξ) = β^{-2}w(βξ)` for `|ξ| < 6/5`, `φ = 0` for `|ξ| >= 6/5`. As `w ∈ W^{2,4}` vanishes outside `D_i`, `φ ∈ W^{2,4}(R²)`, and `a^{ik}∂_i∂_kφ = f_k-b_1` is bounded by `C`. By (4.14), `|φ|+|∂φ| <= C`. Hence `w <= Cβ²` and `|∇w| <= Cβ` on `D_i`. By (4.15), (4.13) and Lemma 4.2(d)

    f_k >= f⁰(x,w,∇w) >= H_1(x)-C_X(w/β+β^{3/4})-C(w+|∇w|) >= H_1(x)-C_Xβ^{3/4}   almost everywhere on `D_i`.

The vector field on the left side of (4.11) vanishes on `∂D_i`, since `∇w = 0` there. So `∫_{D_i}J(x,w)f_kdx = 0`. As `J(x,w) = J(x,0)+O(β²)` on `D_i` and `J(x,0)dx = dA_γ`, Lemma 4.2(c) gives

    0 >= ∫_{D_i}H_1dA_γ-C_Xβ^{2+3/4} >= ½|H'(p_i)|β²-C_Xβ^{2+3/4},

which is false for small `β`.

(3) *The second case.* So `w_k > 0` on `𝒰_k` for all large `k`. Let `k -> ∞`. The bounds for `w_k` and `f_k` do not depend on `k`; so for a subsequence `x_k -> x_∞`, `w_k -> w_∞` in `C^1` and weakly in `W^{2,4}` on compact subsets of `𝔻_∞ = 𝔻_{¾ϱ_1}(x_∞)`, and `f_k -> f_∞` weakly-*; (4.12) holds for `w_∞`, `f_∞`; and `w_∞ >= 0`, `w_∞(x_∞) = 0`, because `w_k(x_k) <= 2K_Fβ_k`.
Let `Q` be a compact subset of `𝔻_∞ \ X`. For large `k`, `Q ⊂ 𝒰_k`; so `f_k = f⁰(x,w_k,∇w_k) <= H'(x)+4|∂_zu_{β_k}(x,w_k)|+C(w_k+|∇w_k|)` on `Q`, and `∂_zu_{β_k} -> 0` uniformly for `x ∈ Q` by Lemma 4.2(a). As `X` is finite, this gives

    f_∞ <= H'+C(w_∞+|∇w_∞|)   almost everywhere on `𝔻_∞`.

Since `H' < 0`, the strong maximum principle applies, and `w_∞ = 0` on `𝔻_∞`. Then (4.12) gives `f_∞ = 0`, in contradiction to `f_∞ <= H' < 0`. ∎

### 4.4 Points with small curvature in a large set, and sheets through them

**Lemma 4.5.** *Let `S` be a closed connected Riemannian surface with Gauss curvature `K >= -Λ-α`, with a constant `Λ >= 0` and a continuous function `α >= 0`. Let `s > 0`, `Λs² <= 1`.*

*(a) For every nonempty finite set `Y ⊂ S` with `m` points, the area of `𝒯_s(Y) = {d_S(·,Y) < s}` is at most `2πms²+s²∫_{𝒯_s(Y)}α`.*

*(b) Let `T ⊂ S` be measurable and `ε > 0`. The set `𝔅` of all `p ∈ T` with `∫_{B^S_{s/2}(p)}α >= ε` has area at most `(2π/ε+1)s²∫_{𝒯_s(T)}α`, where `𝒯_s(T) = {d_S(·,T) < s}`.*

*Proof.* (a) For `y ∈ Y` and a unit vector `θ ∈ T_yS` let `c(y,θ)` be the largest number such that `d_S(exp_y(lθ),Y) = l` for all `l <= c(y,θ)`. Up to a set of measure zero `𝒯_s(Y)` is covered exactly once by the points `exp_y(lθ)`, `0 < l < s_θ := min(s,c(y,θ))`. Let `j(l)` be the density of the area in these polar coordinates: `j'' = -Kj`, `j(0) = 0`, `j'(0) = 1`, and `j > 0` for `0 < l < c(y,θ)`. So
`j(l) = l-∫_0^l(l-l')K j dl' <= l+∫_0^l(l-l')(Λ+α)j dl'`, and `∫_0^{s_θ}j <= s²/2+(s²/2)∫_0^{s_θ}(Λ+α)j dl`. Integration over `θ` and summation over `y` give

    |𝒯_s(Y)| <= πms²+(s²/2)(Λ|𝒯_s(Y)|+∫_{𝒯_s(Y)}α).

As `Λs² <= 1`, (a) follows.
(b) Let `I = ∫_{𝒯_s(T)}α`. Choose points `y_1, …, y_m ∈ 𝔅` with pairwise disjoint balls `B^S_{s/2}(y_i)` and with `m` as large as possible; `εm <= I`, so there is a largest `m`. If `m = 0`, `𝔅 = ∅`. Otherwise every `p ∈ 𝔅` has distance `< s` from one of the `y_i`, because `m` is maximal. So `𝔅 ⊂ 𝒯_s({y_i})`, and by (a) `|𝔅| <= 2πms²+s²I <= (2π/ε+1)s²I`. ∎

**Lemma 4.6 (sheets).** *For `C_0` and `τ_0` as above there are an absolute constant `ε_0 > 0` and a number `ϱ_3 > 0` (of type `1/C`) such that the following holds for `0 < ϱ <= ϱ_3`. Let `M̂` be a Riemannian manifold with boundary `∂P` that contains `{z < 3z_2}`, with the metric `g'`, as an open subset. Let `S` be a closed connected oriented surface, immersed in `M̂`, let `p ∈ S`, and suppose that*

    z(p) <= τ_0ϱ/20,   |H⃗| <= C_0 on B^S_ϱ(p),   ∫_{B^S_ϱ(p)}|A|² <= ε_0.

*Let `x_0 ∈ ∂P` be the foot point of `p`. Then there is a function `w ∈ C^∞(𝔻_{ϱ/20}(x_0))` with `w >= 0`, `|∇w| <= 6τ_0`, `w(x_0) = z(p)`, whose graph `{z = w(x)}` is the image of an open subset of `S`.*

*Proof.* (1) *Coordinates.* Let `y` be normal coordinates of `(𝕏,g')` at `p` (i.e. at its image), divided by `ϱ`, with `T_pS = {y_3 = 0}`. In these coordinates the metric `g_ϱ = ϱ^{-2}g'` satisfies `g_ϱ = δ+O(ϱ²)` in `C²` for `|y| <= 2`. With respect to `g_ϱ`, `S` has a mean curvature vector of length `<= C_0ϱ`, `∫|A|²` is unchanged, and the ball in the hypothesis has radius `1`. From now on lengths, inner distances `d̄`, inner balls `B̄_l(q)` and the unit normal `n` of `S` refer to the *Euclidean* metric `|dy|²`. If `ϱ` is small, `B̄_{3/4}(p)` is contained in the ball in the hypothesis, and this ball lies over `{z < 3z_2}`.
For `q ∈ B̄_{3/4}(p)` and `l > 0` we say that `S` is an `l`-graph at `q`, if an open neighbourhood `𝒢` of `q` in `S` is mapped by the orthogonal projection onto the (affine) tangent plane at `q` diffeomorphically onto the disc of radius `l` about `q`, and the function of which `𝒢` is the graph has a gradient of length `<= τ_0`.

(2) *Local estimate.* There is an absolute constant `C_{12}` such that, for small `ϱ`: if `S` is an `l`-graph at `q`, `l <= 1`, and `𝒢 ⊂ B̄_{3/4}(p)`, then `|n-n(q)| <= ω := C_{12}(ε_0^{1/2}+ϱ^{1/2})` on `B̄_{l/2}(q)`.
Let `h` be the function of which `𝒢` is the graph, scaled by `1/l`: `h̃(ξ) = h(lξ)/l`, `|ξ| < 1`. The mean curvature of a graph in the metric `g_ϱ` gives `a^{ik}∂_i∂_kh̃ = f̃`, with `|a^{ik}-δ^{ik}| <= C(τ_0²+ϱ²)` (`C` absolute, if `ϱ` is small) and `|f̃| <= Cϱ <= ϱ^{1/2}` for small `ϱ`. And `∫|∂²h̃|² <= C∫_𝒢(|A|²+Cϱ⁴) <= C(ε_0+ϱ)`, since the two second fundamental forms with respect to `g_ϱ` and to `|dy|²` differ by `O(ϱ²)(1+|A|)`.
Let `ℓ` be the affine function for which `h̃-ℓ` and its gradient have mean value `0` on the unit disc. By the inequalities of Poincaré and Sobolev, `‖h̃-ℓ‖_{W^{1,4}} <= C(ε_0+ϱ)^{1/2}` on the unit disc. Let `ζ` be a cutoff function with compact support in the unit disc, `ζ = 1` for `|ξ| <= 1/2`, and use (4.14) for `φ = ζ(h̃-ℓ)`; here `|a^{ik}-δ^{ik}| <= ε_1`, because `τ_0` was chosen small enough and `ϱ` is small. We get `‖∂²φ‖_{L^4} <= C(ε_0^{1/2}+ϱ^{1/2})`, hence `|∂h̃-∂h̃(0)| <= C(ε_0^{1/2}+ϱ^{1/2})` for `|ξ| <= 1/2`. This is the claim, because `B̄_{l/2}(q)` lies over the disc of radius `l/2`.
(A path in `S` of length `< l/2` from `q` has a projection of length `< l/2`; so it cannot leave `𝒢`.)

(3) *Choice of `ε_0`.* Let `ε_0` and then `ϱ_3` be so small that `40ω <= τ_0/4`. For `q ∈ B̄_{3/4}(p)` let `d(q) = ¾-d̄(p,q)`, and let `𝓇(q)` be the supremum of all `l <= d(q)/2` such that `S` is an `l`-graph at `q`. An `l`-graph at `q` with `l <= d(q)/2` lies in `B̄_{3/4}(p)`, since `(1+τ_0²)^{1/2}l < d(q)`. We claim

    𝓇(q) >= d(q)/10   for all `q ∈ B̄_{3/4}(p)`.

Suppose not. Since `S` is compact and smooth, there is a number `l_0 > 0`, depending on `S`, such that `S` is an `l_0`-graph at every point of `B̄_{3/4}(p)`. So `𝓇 >= min(l_0,d/2)`, hence `μ = inf 𝓇/d` is positive, and `μ < 1/10`. Choose `q` with `𝓇(q) < min(2μ,1/10)d(q)`, and let `l = 𝓇(q)`. On `B̄_{4l}(q)` we have `d >= d(q)/2` (as `4l < d(q)/2`), so `𝓇 >= μd(q)/2 > l/4`. By (2), with `l/4` in place of `l`, `|n-n(q')| <= ω` on `B̄_{l/8}(q')` for every `q' ∈ B̄_{4l}(q)`. A path of length `< 4l` can be divided into at most `40` pieces of length `< l/8`; so `|n-n(q)| <= 40ω <= τ_0/4` on `B̄_{4l}(q)`.
Let `π` be the orthogonal projection onto the tangent plane at `q`. On `B̄_{4l}(q)` it is a local diffeomorphism with `|dπ(ξ)| >= (1-τ_0²/16)^{1/2}|ξ| >= 0.99|ξ|` for tangent vectors `ξ` of `S`. So every segment of length `< 3l` in the tangent plane that starts at `q` can be lifted to a path in `S` with starting point `q`; the lift has length `< 3.1l` and stays in `B̄_{4l}(q)`. The end points of the lifts define a smooth map from the disc of radius `3l` to `B̄_{4l}(q)` that is inverse to `π`, and its image is an open neighbourhood of `q`.
It is a graph, and the gradient of the function has length `<= (<n,n(q)>^{-2}-1)^{1/2} <= τ_0`, because `<n,n(q)> = 1-½|n-n(q)|² >= 1-τ_0²/32`. So `S` is a `3l`-graph at `q`. As `3l < d(q)/2`, this contradicts `l = 𝓇(q)`.

(4) *The sheet over `∂P`.* By (3), `𝓇(p) >= 3/40 > 1/16`. So in normal coordinates `y' = ϱy` of `g'` at `p` a neighbourhood `𝒢` of `p` in `S` is the graph `y'_3 = h(y'_1,y'_2)`, `|(y'_1,y'_2)| < ϱ/16`, `|∂h| <= τ_0`. Let `ξ = dz(p)`, a unit vector, and let `ξ^T` be its component in `T_pS`; `|ξ^T| = sin ϕ`, where `ϕ` is the angle between `T_pS` and the tangent plane of `{z = const}` at `p` (we orient `S` such that `ϕ <= π/2`).
At the point of `𝒢` over `-(ϱ/17)ξ^T/|ξ^T|` we have `0 <= z <= z(p)-(ϱ/17)sin ϕ+τ_0ϱ/17+Cϱ²`, since `S` lies in `M̂`. So `sin ϕ <= 2τ_0+Cϱ <= 3τ_0` for small `ϱ`. Hence the angle between the tangent planes of `𝒢` and of the surfaces `{z = const}` is at most `5τ_0` on all of `𝒢`, if `ϱ` is small. So the projection `(x,z) -> x` of `𝒢` to `∂P` is a local diffeomorphism that shortens lengths at most by a factor `> 0.9`. As in (3) we can lift the geodesics of length `< ϱ/20` in `∂P` that start at `x_0` to paths in `𝒢` that start at `p`; they have length `< ϱ/17`, and `𝒢` contains all points of `S` whose inner distance from `p` is less than `ϱ/17`. So `𝒢` contains a graph `z = w(x)` over `𝔻_{ϱ/20}(x_0)`, `|∇w| <= 6τ_0`, `w(x_0) = z(p)`, and `w >= 0`, since `S` lies in `M̂`. ∎

### 4.5 The exterior, and the end of the proof

*The manifold `M`.* Let `X`, `β`, `δ` be as in Lemma 4.3, `g = g_{β,δ}`. By Lemma 4.3(a) `(P,g)` is a pocket for `(γ,H)`, with `R(g) > 0`. Choose `λ ∈ (0,λ_0]` with `4λq_0 < η`. For small `r` let `M = M_{β,δ,r}` be the manifold `M_r` of 2.3 for this pocket, the points `a_1`, `a_2` and `λ`. So `M` is an exterior of `(γ,H)` with mass `< η`, and by Lemma 2.7, for small `r`, every connected closed immersed minimal surface in `M` that is not contained in a waist `Z_i` lies in `P_r ∪ Y_1^P ∪ Y_2^P` and is not contained in `Y_1^P` or `Y_2^P`.

In the next two lemmas `S` is a connected closed immersed minimal surface in `M`; on the part of `S` in `P_r` we use the metric induced by `g'`, and `|E|` denotes the area of a subset `E` of this part. Let `𝖠_S = |S ∩ P_r|`. "Small `β`, `δ`, `r`" means: `β` small, `δ` small depending on `β`, and `r` small depending on `β`, `δ`; the bounds for `β`, `δ`, `r` may depend on `X` and on `λ`, but the constants `C` do not.

**Lemma 4.7.** *Let `c_2 = 1/(4C_FC_0)`. For small `β`, `δ`, `r`: if `S` is not contained in a waist, then `𝖠_S > 0` and `|S ∩ 𝓛| >= c_2𝖠_S`, with `𝓛` as in Lemma 4.3(c).*

*Proof.* Since `S` is connected and lies in `P_r ∪ Y_1^P ∪ Y_2^P`, but not in `Y_1^P` or `Y_2^P`, it contains a point of `P_r` with `s_1, s_2 > r`; so `𝖠_S > 0`.

Let `r_2 = r_3/4`. By Lemma 4.3(d) we may assume that `1 <= v^4 <= 1.1` and `|∇s_i| <= 2` on `{s_i <= 2r_3}`. So by (2.3), `|S ∩ {r < s_i < r_2}| <= ¼|S ∩ {r < s_i < r_3}|` and `∫_{S∩{r<s_i<r_2}}s_i^{-1} <= (2/r_3)|S ∩ {r < s_i < r_3}|`. The part of `S` in `{s_i = r}` has area `0`: at almost every point of a set on which the function `s_i²` on `S` is constant its second derivatives vanish, but `Δ_S(s_i²) > 0` (for `g`, proof of Lemma 2.6). So the part of `S` in `P_r` outside of the balls `{s_i < r_2}` has area `>= ¾𝖠_S`.
Let `L = log(r_2/r)`, and let `ζ = log(s_i/r)/L` for `r <= s_i <= r_2`, `ζ = 1` on the rest of `P_r`, `ζ = 0` on `M \ P_r`. Then `∫_Sζ >= ¾𝖠_S`. By (4.1), (4.3) `Δ_S|F|² >= 1-C_F|H⃗|`, and by (4.2) `C_F|H⃗| <= 4C_F|∇v| <= ½` outside of `𝓛`, `<= C_FC_0` on `𝓛`. Therefore

    ½∫_Sζ - C_FC_0|S ∩ 𝓛| <= ∫_SζΔ_S|F|² = -∫_S<∇_Sζ,∇_S|F|²> <= (2C_F/L)Σ_i∫_{S∩{r<s_i<r_2}}s_i^{-1} <= (4C_F/(Lr_3))𝖠_S.

If `r` is so small that `4C_F/(Lr_3) <= 1/8`, we get `C_FC_0|S ∩ 𝓛| >= (3/8-1/8)𝖠_S`. ∎

**Lemma 4.8 (energy of spheres).** *There is a constant `C_1` (of type `C`) such that for small `β`, `δ`, `r` and every immersed minimal sphere `S` in `M`*

    ∫_{S∩P⁰}|A|² <= C_1𝖠_S,   P⁰ = P \ ∪_i{s_i < r_3}.

*Proof.* (This is the argument of Ilmanen's local Gauss-Bonnet estimate [Ilm, Theorem 3], for a Riemannian metric and for the region outside of two small balls.) Let `η_0: R -> [0,1]` be smooth and nondecreasing, `η_0 = 0` on `(-∞,1/2]`, `η_0 = 1` on `[1,∞)`. Let `ζ: S -> [0,1]` be `η_0(s_i/r_3)²` on `S ∩ {r <= s_i < 2r_3}`, `i = 1,2`, `1` on the rest of `S ∩ P_r` and `0` on `S \ P_r`. Let `l ∈ (0,1)` be a regular value of `ζ`. Then `S_l = {ζ > l}` is bounded by finitely many disjoint smooth circles, which form the set `{ζ = l}`. Let `b(l)` be their number.
As `S` is a *sphere*, every component of `S_l` has the Euler characteristic `2` minus the number of its boundary circles; so `χ(S_l) >= -b(l)`, and by Gauss-Bonnet

  (4.16)  `-2∫_{S_l}K <= 4πb(l)+2∫_{∂S_l}|k|`,

where `k` is the geodesic curvature. Let `e` be the unit tangent vector of `∂S_l`. Near `∂S_l`, `s_i` is smooth on `S` with `∇_Ss_i ≠ 0`, and `|k| = |Hess_Ss_i(e,e)|/|∇_Ss_i|`. Since `Hess_Ss_i(e,e) = Hess s_i(e,e)+<A(e,e),∇s_i>`, and since `|Hess s_i| <= C` (see "The places of the mouths"), we have `|k| <= C(1+|A|)/|∇_Ss_i|`.
Each of the circles is a closed curve in the ball `{s_i <= r_3}`. In normal coordinates of `g'` at `a_i` the metric `g'` is close to the Euclidean one on this ball, by the choice of `r_3`. By Fenchel's theorem the Euclidean total curvature of a closed curve is at least `2π`. The curvature vector of the curve for `g'` has length `<= |k|+|A|`. So `2πb(l) <= 2∫_{∂S_l}(|k|+|A|+C)`. Since `|∇_Ss_i| <= 2`, (4.16) and (4.1) give

    ∫_{S_l}|A|² = ∫_{S_l}(|H⃗|²+2sec(TS)-2K) <= C𝖠_S + C∫_{∂S_l}(1+|A|)|∇_Ss_i|^{-1}.

We integrate over `l ∈ (0,1)`. The left side becomes `∫_Sζ|A|²`. By the coarea formula the integral of the last term becomes `C∫_S(1+|A|)|ζ'|`, where `ζ' = 2η_0η_0'/r_3` is the derivative of `ζ` with respect to `s_i`; so `|ζ'| <= Cζ^{1/2}`. Hence

    ∫_Sζ|A|² <= C𝖠_S + C∫_{S∩P_r}ζ^{1/2}(1+|A|) <= C𝖠_S + ½∫_Sζ|A|². ∎

*End of the proof of Theorem 3.* The constants `C_0`, `c_2`, `C_1`, `τ_0`, `ε_0`, `ϱ_2`, `ϱ_3`, `z_2` are fixed. Let `Λ` be the maximum of `|sec|` for `g'` on `P`; so `K >= -Λ-½|A|²` by (4.1). Choose `ϱ > 0` with

    ϱ <= min(ϱ_2, ϱ_3, z_2/2),   4Λϱ² <= 1,   (4π/ε_0+1)·2C_1ϱ² < c_2.

Choose a finite set `X ⊂ {H >= c_1/4} ⊂ ∂P` such that every point of `{H >= c_1/4}` has distance `< ϱ/40` from `X`. Now let `β` be so small that Lemmas 4.2-4.8 hold, Lemma 4.4 with `ϱ_1 = ϱ/20`, and that `2K_Fβ <= τ_0ϱ/20`; then choose `δ`, and then `r`. We show that `M = M_{β,δ,r}` has the properties in Theorem 3.

Let `S` be an immersed minimal sphere in `M` that is not a waist; so `S` is not contained in a waist (Lemma 2.7). Let `T = S ∩ 𝓛`; so `|T| >= c_2𝖠_S > 0` by Lemma 4.7. By Lemma 4.3(c), `z <= 2K_Fβ < ϱ` on `T`. Choose a metric on `M` that equals `g'` on `{z < 3z_2} ⊂ P⁰`, and use the induced metric on `S`; the points of `S` whose inner distance from `T` is less than `2ϱ` lie in `{z <= 3ϱ}`. Apply Lemma 4.5(b) with `s = 2ϱ`, `ε = ε_0/2`, and with a continuous function `α` that equals `½|A|²` on the part of `S` in `{z <= 3ϱ}`, and is large enough on the rest of `S`. So, by Lemma 4.8, the set of all `p ∈ T` with `∫_{B^S_ϱ(p)}|A|² >= ε_0` has area at most

    (4π/ε_0+1)·4ϱ²·½∫_{S∩P⁰}|A|² <= (4π/ε_0+1)·2C_1ϱ²𝖠_S < c_2𝖠_S <= |T|.

So there is `p ∈ T` with `∫_{B^S_ϱ(p)}|A|² < ε_0`. Let `x_0` be its foot point in `∂P`. By Lemma 4.3(b) and Lemma 4.6, `S` contains a graph `z = w(x) >= 0` over `𝔻_{ϱ/20}(x_0)` with `|∇w| <= 6τ_0` and `w(x_0) = z(p) <= 2K_Fβ`; it is minimal for `g`. By Lemma 4.3(c), `p ∈ P_i(K_Fβ)` for some `i`, and then `d_γ(x_0,p_i) < K_Fβ < ϱ/40`; or `H(x_0) >= c_1/2`, and then `X` contains a point at distance `< ϱ/40` from `x_0`. So `X ∩ 𝔻_{ϱ/40}(x_0) ≠ ∅`. This contradicts Lemma 4.4.

So the waists are the only immersed minimal spheres in `M`. Neither of them encloses `∂M`, by Lemma 2.5. Hence `(M,g)` is admissible, and its mass is `< η`. As `η` was arbitrary, `m_B(γ,H) <= 0`, and Theorem 1 gives the remaining statements. ∎

**Remarks.** (1) That `F` is not injective is used only in the last step, through Theorem 1. (For injective `F` the infimum is `0`, too, and it is attained by the flat exterior `R^3 \ F(B)`.) So the no-horizon condition in the form used here (single spheres, free topology of `M`) does not prevent hiding the body, for every `F` with `H >= 0`. This is the same effect as in Theorem 2.
(2) That `S` is a sphere is used only in Lemma 4.8, in the lower bound for the Euler characteristic. For a closed connected oriented surface of genus `<= G` the bound is `χ(S_l) >= -b(l)-2G`, and Lemma 4.8 becomes `∫_{S∩P⁰}|A|² <= C_1(𝖠_S+G)`. As `S` meets `𝓛`, where `s_1, s_2 > r_3`, the monotonicity formula for surfaces with bounded mean curvature gives `𝖠_S >= 1/C`. So for every fixed `G` the same proof, with `ϱ` depending on `G`, gives exteriors in which the waists are the only closed connected oriented immersed minimal surfaces of genus `<= G`. (This is not needed for the question, and it is only sketched here.)
(3) The construction is not special to flat bodies. For example, let `γ` be the metric of the round unit sphere and `H = h` constant, `0 < h < 2`; these are the data of a round sphere in a Schwarzschild manifold of mass `(1-h²/4)/2`. Take for `g'` a metric as in Lemma 4.1 for the unit ball (`H'` is close to `-2`), bumps with `4a ≈ (1+ε')|H'|b`, where `2ε' < h`, discs `D_i` slightly larger than the sets where `H_1 > 0`, and a set `X` that is dense enough in all of `∂P`. Then the same proof gives exteriors of arbitrarily small mass in which no immersed minimal sphere encloses `∂M`. On the other hand no exterior of these data has negative mass: argue as in 1.1 and 1.2 with the ball `(B̄,v_h^4δ)`, `v_h = 1+((2-h)/8)(1-|x|²)`, in the place of `(B̄,δ_F)`; it induces the metric and the mean curvature of the data, and its scalar curvature `6(2-h)v_h^{-5}` is positive. So with the sphere-by-sphere condition `m_B` is `0` for these data, and not the mass of the Schwarzschild manifold, as one would expect from a quasi-local mass. (This is only sketched here, and it is not used.) It is a property of this form of the condition, and the reader should know it when judging the meaning of Theorems 2 and 3.

## 5. Relation to the sources, stronger conditions, references

### 5.1 What was known, what is new

- **[A19]** (arXiv 1903.03822) defines `m_B(γ,H)` with the exact data in Section 1, (1.3), and states the question as Conjecture 4.1. The text after this conjecture says: "the reasoning above suggests that the mass of any body (Ω, g_Ω) arising from 𝓘 should still be defined and be zero" (𝓘 is the set of the noninjective `F`). For the definition of `m_B` used here the Main Theorem confirms the value `0` for all `F` for which there is an exterior, in particular if `H >= 0`; but `m_B` is not defined for all `F` (`strict_v2.md`, Theorem 3). **[AJ19, Theorem 1.2 and Section 4]** (arXiv 1611.08755) proved for immersions that are injective on the open ball and have *finitely many* double points on `S^2` that the infimum of the mass is `0` and not attained. Their exteriors are diffeomorphic to `R^3 \ B` and contain no immersed minimal surface surrounding the boundary, but they satisfy only a *relaxed* boundary condition: equal metrics and `H_∂M <= H` (their (1.3)); [AJ19, Remark 4.10] says that equality of the mean curvatures may be achievable "with some further work". ([A19, Section 4] reports their result as one on `m_B(γ,H)`, without mentioning this difference.) [AJ19, Conjecture 4.11] and [A19, Conjecture 4.1] are about all noninjective `F`.
- **Accepted result on the same problem.** The accepted Physics Commons submission #16152 (reviewed in #16837) proves, for `F` that are injective on the open ball and whose contacts on `S^2` can be pulled apart by local rigid motions, that the infimum of the mass over the exteriors with the exact data is `0` and that no exterior attains it. Its exteriors are diffeomorphic to `R^3 \ B` and contain no closed immersed minimal surface at all; so they are admissible, and its result holds, in every reading of the no-horizon condition (Section 0), also for the (S)-admissible exteriors of 5.2. For its class of `F` it implies part (b) of the Main Theorem. Our Theorem 1 (positive mass of every exterior) overlaps its §2. The Main Theorem here covers all noninjective `F`, including overlaps in the interior, but only in the weak reading of Section 0. Theorem 2 of `strict_v2.md` extends #16152 in reading (S) to contacts that no locally rigid motion opens (`strict_v2.md`, 4.1).
- **Part (c)** of the Main Theorem (with one neck instead of two: an exterior with `M ≅ R^3 \ B`, see the end of 4.1) gives a positive answer to the existence question [A19, (1.4)] for the data of immersed flat balls with `H >= 0`. For `H > 0` and `λ_1(-Δ_γ+K_γ) > 0` such exteriors were known ([AJ19, Corollary 3.3], without a no-horizon condition).
- **Theorem 1** is essentially known (Remark (ii) in Section 1). It is written out because here the topology of `M` is arbitrary and every order `τ > 1/2` is allowed.
- **Theorems 2 and 3 are new as far as we know** (search of arXiv, December 2026 and January 2027), *and they depend on the form of the no-horizon condition* (Section 0). That a body can be hidden behind a horizon, so that "only an arbitrarily small mass may be detectable" at infinity, is well known ("bag of gold", [A19, Section 2]); it is the reason for the no-horizon condition ([J18, Section 1] attributes this observation to Bartnik). Theorems 2 and 3 show that the condition in the form "no immersed minimal 2-sphere surrounds `∂M`" does not prevent this, if each sphere counts by itself and the topology of `M` is free.
  Other versions of the condition exclude more. [J18, Section 5 ("Discussion of condition 𝒩"), item (iv)] notes that for the version "no compact minimal surfaces that surround `∂M`" it does not matter whether the surfaces are taken to be immersed, embedded, stable or topologically spherical, because then there is an outermost minimal surface, which is a union of stable embedded minimal 2-spheres. So there unions of surfaces have to count (this is our interpretation). The exteriors in Theorems 2 and 3 do not satisfy that version.
- **Methods.** Standard ingredients are: conformal compactification of the end and connected sums with positive scalar curvature (Sections 2.1, 2.2, written out here), barrier functions (Section 3.1), a conformal factor with its source in a thin layer at the boundary that changes the mean curvature there (as in [AJ19, Proposition 3.2]), the logarithmic cutoff, the local form of the theorem of Gauss-Bonnet for surfaces of bounded genus (Lemma 4.8; it is due to T. Ilmanen, [Ilm, Theorem 3]), and the fact that a surface with small `∫|A|²` and bounded mean curvature is locally a union of almost flat sheets (Lemma 4.6, with proof; a lemma of L. Simon of this type is quoted in [Ilm, Theorem 10]).
  New, as far as we know, is the combination in Section 4: a pocket in which the change of the mean curvature is concentrated in a thin layer with small bumps, such that the mean curvature vectors of its minimal surfaces with respect to the almost flat metric are bounded independently of the layer; the area estimate for the set of points with much curvature (Lemma 4.5), which gives a sheet of definite size in the layer although the minimal sphere may have arbitrarily large area and many sheets; and the exclusion of such sheets (Lemma 4.4).
- **For which data the constructions work.** That `F` is not injective is used only through Theorem 1. The construction in Section 3 works for all data `(γ,H)` that have an exterior and satisfy `H < 0` somewhere.

### 5.2 Stronger no-horizon conditions

Call an exterior *(S)-admissible* (reading (S) of `strict_v2.md`) if `M ≅ R^3 \ B` and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M`. This is the surrounding-horizon condition of [AJ19] (their mass `m^w_B`), here with exact boundary data; it is not their strong mass `m^s_B`, for which no immersed compact minimal surface at all is allowed. Of the Main Theorem only part (a) applies to it: if the infimum of the mass over the (S)-admissible exteriors is `0`, it is not attained.

*A handle is necessary.* Let `M` be an exterior with first Betti number `b_1(M) = 0`, for example `M ≅ R^3 \ B`. Then it makes no difference whether minimal spheres count one by one or together: if a closed immersed minimal surface, connected or not, encloses `∂M`, then a single embedded minimal sphere encloses `∂M`.
Indeed, in this case there is an outermost minimal surface; it encloses `∂M` and is a union of finitely many disjoint stable embedded minimal spheres ([J18, Section 5, (iv)]; quoted, not checked here. One applies it to the component of the complement of the given surface that contains the end; so the sign of `H` plays no role). Let `N = B ∪ M ∪ {∞}`, a closed manifold with `H_1(N;Q) = 0`. (So `N` and `M` are orientable; otherwise `b_3(N) = 0` and `0 = χ(N) = 1+b_2(N)`.) Let `A_1, A_2 ⊂ N` be disjoint compact sets, `U_i = N \ A_i`. Since `U_1 ∪ U_2 = N`, the sequence of Mayer and Vietoris shows that `H̃_0(U_1 ∩ U_2;Q) -> H̃_0(U_1;Q) ⊕ H̃_0(U_2;Q)` is injective. So if `A_1 ∪ A_2` separates two points, then `A_1` or `A_2` separates them. By induction one of the spheres encloses `∂M`.
So, if one accepts the quoted result, an exterior with `M ≅ R^3 \ B` is admissible in the sense of Section 0 if and only if it is (S)-admissible. Theorems 2 and 3 use two freedoms together: the handle of `M`, and that every minimal sphere is considered by itself.

`strict_v2.md` (in this folder; a text of the follow-up run that revises Sections 2 and 3 of the supplement [S]) proves for (S)-admissible exteriors:
- its Theorem 2: if `F` is injective on the open ball but not on `S^2`, and `H > 0` (or under its conditions (A) or (B), which need no sign of `H`), then `(γ,H)` has (S)-admissible exteriors of arbitrarily small mass. So the infimum over the (S)-admissible exteriors is `0`, too, and it is not attained. (For contacts that local rigid motions can separate this is contained in the accepted result #16152 of 5.1; see `strict_v2.md`, 4.1.)
- its Theorem 3: for a certain class of `F` that overlap in the interior (a thick shell with a thin tunnel, and a finger that grows from the wall of the cavity and overlaps the shell), there is no exterior at all.

For all other `F` that are not injective on the open ball the question is open for (S)-admissible exteriors, and also if `M ≅ R^3 \ B` is not required but unions of minimal spheres count. Then one should not expect that the infimum is `0`, in contrast to the sentence of [A19] quoted in 5.1: [DS, Theorem 1.4] states that the Bartnik capacity of an admissible domain (one that has an extension in the sense of that paper) is positive unless the domain embeds isometrically in `R^3`. In this case one would have to exclude a static vacuum minimiser of positive mass, and we have no method for that. `strict_v2.md`, 4.2, states the remaining case exactly. A formal calculation (the heuristic remark at the end of `strict_v2.md`, 4.2; not proved) suggests that the answer may even be negative there for small overlaps.

### 5.3 References

The arXiv versions were used. The statements of the results that are used were compared with the sources; their proofs were not checked. Standard facts of elliptic theory (`L^p`-estimates, the Calderón-Zygmund inequality, the Hopf lemma, and the strong maximum principle for functions in `W^{2,p}_loc`, `p` larger than the dimension, and operators with bounded measurable coefficients, which rests on the maximum principle of Aleksandrov and Bony), the Gauss-Bonnet theorem, Fenchel's theorem on the total curvature of closed curves and the facts on the cut locus that are used in Lemma 4.5 are used without reference to a source. The same holds for: the degree of maps and the Jordan-Brouwer theorem (Section 0); the Sobolev inequality on asymptotically flat manifolds and the Harnack inequality (Section 1.1); the facts that a holomorphic quadratic differential on `S^2` vanishes and that a complete flat 3-manifold is a quotient `R^3/Γ` (Section 1.4); the removability of isolated singularities of bounded harmonic functions (Lemma 2.1); the comparison theorem for the Hessian of the distance (Lemmas 2.6 and 3.1, Section 4.2); Sard's theorem and the coarea formula (Lemmas 2.6 and 4.8); the fact that a function in `C_c^∞(B)` with integral `0` is the divergence of a vector field in `C_c^∞(B)` (Lemma 4.1); the inequalities of Poincaré and Sobolev on a disc (Lemma 4.6); and the fact that the second derivatives of a function in `W^{2,4}_loc` vanish almost everywhere on a set on which the function is constant (Lemmas 4.4 and 4.7).

- [A19] M. T. Anderson, *Recent progress and problems on the Bartnik quasi-local mass*, arXiv 1903.03822.
- [A23] M. T. Anderson, *The Bartnik quasi-local mass conjectures*, arXiv 2308.01202.
- [AJ19] M. T. Anderson, J. L. Jauregui, *Embeddings, immersions and the Bartnik quasi-local mass conjectures*, arXiv 1611.08755.
- [DS] C. Dong, A. Song, *Stability of Euclidean 3-space for the positive mass theorem*, arXiv 2302.07414.
- [Ilm] T. Ilmanen, *Singularities of mean curvature flow of surfaces*, preliminary version (a preprint from the 1990s), arXiv 2601.21133.
- [J18] J. L. Jauregui, *Smoothing the Bartnik boundary conditions and other results on Bartnik's quasi-local mass*, arXiv 1806.08348.
- [S] the supplement to this text, `supplement.md` (not independent of this text).
- [ST02] Y. Shi, L.-F. Tam, *Positive mass theorem and the boundary behaviors of compact manifolds with nonnegative scalar curvature*, arXiv math/0301047.
- For comparison only: D. McFeron, G. Székelyhidi, *On the positive mass theorem for manifolds with corners*, arXiv 1104.2258; P. Miao, *Positive mass theorem on manifolds admitting corners along a hypersurface*, arXiv math-ph/0212025.

