> **Header note (added for the submission).** The follow-up run's copy of Section 1 of the first run's `solution/solution.md` (its text is in the materials of #18047), as in #18133, with one edit (`EDITS.md`): the reference to the first run's folder. Theorem 1 is a result of #18047 and is also proved in #16152, §2.

---

# Theorem 1: every exterior of a noninjective immersion has positive mass

This is Section 1 of the solution of our first run on PC-6437 (#18047, `solution/solution.md` in its materials), reviewed there, copied without changes of the argument. Notation: `F: B̄ -> R^3` smooth immersion of the closed unit ball, `(γ,H)` its data on `S^2 = ∂B`; an exterior `(M,g)` is connected, AF of an order `τ > 1/2` with one end, `R >= 0`, `R ∈ L^1`, with exactly the data `(γ,H)`; no condition on horizons, topology or orientability.

**Theorem 1 (rigidity; essentially known).** *If `(M,g)` is an exterior of `(γ,H)`, then `m_ADM(g) >= 0`. If `m_ADM(g) = 0`, then `F` is injective on `B̄` (and `M` is isometric to `R^3 \ F(B)`). Hence for noninjective `F` every exterior has positive mass.*

Here `F` may be injective or not.

**The only cited result** (opened; quoted in substance). [ST02] Y. Shi, L.-F. Tam, arXiv math/0301047, Theorem 3.1. *Setting:* `N` is an orientable complete noncompact 3-manifold
(spin is automatic), `Ω ⊂ N` a bounded domain with smooth boundary, `g` a continuous metric, smooth on `Ω̄` and on `N \ Ω`, Lipschitz near `∂Ω`; the mean curvatures of
`∂Ω` from the two sides agree; there are finitely many ends, on each of which `g_ij - δ_ij = O_2(1/|x|)`; the scalar curvature off `∂Ω` is `>= 0` and in `L^1`. *Conclusion used here:* every end has ADM mass `>= 0`. ([ST02] writes the proof for one end and adds: "the proof for the general case is similar". We need two ends only if `M` is not orientable, see 1.2.)

(If `M ≅ R^3 \ B`, the mass statements in Theorem 1 are contained in D. McFeron, G. Székelyhidi, arXiv 1104.2258, Theorems 1-2; see also P. Miao, arXiv math-ph/0212025, Theorems 1-2. The argument below covers every exterior.)

## 1.1 Glued manifold and the class `𝒞`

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

## 1.2 `m >= 0` on `𝒞`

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

## 1.3 `m(G) = 0` implies that `G` is flat off `S^2`

Let `m(G) = 0`.
*`R = 0`.* If `R(G) ≢ 0`, choose `ζ ∈ C_c^∞(X \ S^2)`, `0 <= ζ <= 1`, `ζR(G) ≢ 0`, and solve (1.1) with `G' = G`, `q = ζR(G) >= 0`. Then `v⁴G ∈ 𝒞`, because its scalar curvature is `v^{-4}(1-ζ)R(G) >= 0`, and `16πm(v⁴G) = -∫ζR(G)v < 0` by (1.3). This contradicts 1.2.
*`Ric = 0`.* Let `0 <= η ∈ C_c^∞(X \ S^2)` and `G_s = G - sηRic(G)`, `s > 0` small. Since `DR_G(h) = -Δ tr h + div div h - <h,Ric>`, `R(G_s)` is supported in `supp η`, is `O(s)`, and `∫R(G_s) dV_{G_s} = s∫η|Ric|² + O(s²)`. Solve (1.1) with `G' = G_s`, `q = R(G_s)`. By (1.2), `‖w_s‖_6 = O(s)`.
The metric `v_s⁴G_s` lies in `𝒞` (scalar flat), and `16πm(v_s⁴G_s) = -∫R(G_s)v_s = -s∫η|Ric|² + O(s²)`. By 1.2, `∫η|Ric|² = 0`. As `η` is arbitrary, `Ric(G) = 0` on both sides, up to `S^2`; in dimension 3, `G` is flat there.

## 1.4 Smoothness across `S^2`, and conclusion

Let `A_-`, `A_+` be the second fundamental forms of `S^2` from the ball side and from the `M` side. Both sides are flat up to `S^2`, so Codazzi gives `div_γA_± = dH`, and `tr_γA_± = H`. So `A_+ - A_-` is trace-free and divergence-free on `S^2`: it is the real part of a holomorphic quadratic differential, hence zero.
In a flat metric the parallel surfaces satisfy `γ_s(X,Y) = γ((1+sS)X,(1+sS)Y)`, `γ(SX,Y) = A(X,Y)`. This formula therefore holds with the same `S` for `s <= 0` and for `s >= 0`, and `G` is smooth across `S^2`.

So `(X,G)` is a complete smooth flat 3-manifold, `X = R^3/Γ` with `Γ` acting freely by isometries. If `Γ` has at least `k` elements, every point of a metric ball `B_r(x_0) ⊂ X` has at least `k` different preimages in the ball of radius `r + d_k` about a fixed lift of `x_0`, `d_k` independent of `r`. So
`k·vol(B_r(x_0)) <= (4π/3)(r+d_k)³`. The end is AF, so `vol(B_r(x_0)) ~ (4π/3)r³`. Hence `k = 1` and there is an isometry `Φ: (X,G) -> (R^3,δ)`.

`Φ|_{B̄}` and `F` are local isometries from the connected flat manifold `(B̄,F^*δ)` to `R^3`. Near each point of `B`, `Φ∘F^{-1}` (local inverse) is a local isometry between open sets of `R^3`, i.e. the restriction of an element of the full isometry group `Iso(R^3)` (reflections allowed). This element is locally constant, so
`Φ = S_0∘F` on `B̄` for one `S_0 ∈ Iso(R^3)`. As `Φ` is injective, `F` is injective on `B̄`, and `S_0^{-1}∘Φ` maps `M` isometrically onto `R^3 \ F(B)`. ∎

**Remarks.** (i) No sign of `H`, no horizon condition and no staticity is used.
(ii) Theorem 1 is not claimed as new. For the topology `R^3 \ B` it is the argument in Section 4 of [AJ19] (M. Anderson, J. Jauregui, arXiv 1611.08755; see the proof of their Theorem 1.2 and their Remark 4.4, which says for every nonembedded immersion of `B̄`:
"Hence, either m_B(Ω) > 0 or Conjecture II fails at Ω (or both)."). The only change is that uniqueness of local isometries of the ball replaces the nonexistence of Bonnet pairs of spheres.
