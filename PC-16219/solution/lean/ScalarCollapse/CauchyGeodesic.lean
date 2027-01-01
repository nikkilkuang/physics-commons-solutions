import ScalarCollapse.CauchyCrit

/-!
# Future causal geodesic completeness: definitions

Causal geodesics of the spacetime with the metric `-Ω² du dv + r² dS²`, written on the quotient by
the rotations. Along a geodesic `J² = r⁴ |ω'|²` is conserved (`ω` is the point on the unit sphere),
and off the centre the geodesic equation is
* `Ω² u'' = -∂_u(Ω²) u'² - 2 J² ∂_v r/r³`, `Ω² v'' = -∂_v(Ω²) v'² - 2 J² ∂_u r/r³`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-- A function on a plane through the centre. Its points have coordinates `(p, q)`. If `p ≤ q`, this
is the point `(u, v) = (p, q)` on one side of the centre; if `q < p`, it is the point
`(u, v) = (q, p)` on the opposite side. `glue F G` is `F u v` on the first side and `G u v` on the
other side. -/
def glue (F G : ℝ → ℝ → ℝ) (p q : ℝ) : ℝ := if p ≤ q then F p q else G q p

namespace CauchyDev

/-- A future directed causal geodesic with affine parameter `s ∈ (b, a)`, in the coordinates
`(p, q)` of `glue`; `p', q'` are the derivatives of `p, q`, and `J2` is the square of the angular
momentum.

If `J2 = 0`, the geodesic is radial. It stays in the plane through the centre that is fixed by the
rotations about its direction, and there it is a geodesic of the metric `-Ω² dp dq`, also where it
runs through the centre `{p = q}`. If `J2 > 0`, the geodesic does not lie in such a plane. Then
`(p, q)` or `(q, p)` is only its point `(u, v)` in the quotient by the rotations, and the angle
follows from `|ω'| = √J2/r²`. Such a geodesic does not meet the centre (this is contained in
`causal`, because `r = 0` there), so `p < q` at all times, or `q < p` at all times.

The functions in the two equations are, in this order, `∂_p Ω²`, `∂_q r`, `r`, `Ω²` and `∂_q Ω²`,
`∂_p r`, `r`, `Ω²`. On the centre `∂_u Ω² = ∂_v Ω²` (`CauchyGeodesicFacts.lean`), so it does not
matter that `glue` takes the first side for `p = q`. -/
structure CausalGeodesic (S : CauchyDev) (b a : ℝ) (p q p' q' : ℝ → ℝ) (J2 : ℝ) : Prop where
  J2_nonneg : 0 ≤ J2
  mem : ∀ s ∈ Ioo b a, (min (p s) (q s), max (p s) (q s)) ∈ S.D
  deriv_p : ∀ s ∈ Ioo b a, HasDerivAt p (p' s) s
  deriv_q : ∀ s ∈ Ioo b a, HasDerivAt q (q' s) s
  /-- the tangent vector is not zero and points to the future -/
  future : ∀ s ∈ Ioo b a, 0 ≤ p' s ∧ 0 ≤ q' s ∧ 0 < p' s + q' s
  /-- the tangent vector is causal: `-Ω² p' q' + J²/r² ≤ 0` -/
  causal : ∀ s ∈ Ioo b a,
    J2 ≤ glue S.r S.r (p s) (q s) ^ 2 * glue S.Om S.Om (p s) (q s) * (p' s * q' s)
  geod_p : ∀ s ∈ Ioo b a, HasDerivAt p' (-(glue S.Omu S.Omv (p s) (q s) * p' s ^ 2 +
    2 * J2 * glue S.lam S.nu (p s) (q s) / glue S.r S.r (p s) (q s) ^ 3) /
      glue S.Om S.Om (p s) (q s)) s
  geod_q : ∀ s ∈ Ioo b a, HasDerivAt q' (-(glue S.Omv S.Omu (p s) (q s) * q' s ^ 2 +
    2 * J2 * glue S.nu S.lam (p s) (q s) / glue S.r S.r (p s) (q s) ^ 3) /
      glue S.Om S.Om (p s) (q s)) s

/-- Future causal geodesic completeness: every future directed causal geodesic that is defined on a
bounded interval `(b, a)` of its affine parameter has an end point in the spacetime as `s → a`.

A geodesic can be continued beyond `a` if and only if it has such an end point. So this says that the
geodesics that cannot be continued are defined for all large `s`. (That a geodesic with an end point
can be continued is an argument on paper, not in Lean: one solves the geodesic equation, whose
coefficients are continuous, with the end point and the limit of the tangent vector as initial values.
That in a causally complete development this limit exists and is not zero, and that the end point is
not on the centre if `J2 > 0`, is proved in `CauchyGeodesicFacts.lean`, theorem `end_data`.) -/
def CausallyComplete (S : CauchyDev) : Prop :=
  ∀ (b a : ℝ) (p q p' q' : ℝ → ℝ) (J2 : ℝ), b < a → S.CausalGeodesic b a p q p' q' J2 →
    ∃ P Q : ℝ, (min P Q, max P Q) ∈ S.D ∧ Tendsto p (𝓝[<] a) (𝓝 P) ∧ Tendsto q (𝓝[<] a) (𝓝 Q)

end CauchyDev

end ScalarCollapse
