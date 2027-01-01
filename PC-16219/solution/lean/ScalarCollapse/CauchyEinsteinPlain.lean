import ScalarCollapse.CauchyEinstein
import ScalarCollapse.CauchyPlain
import ScalarCollapse.CauchyGeodesicComplete

/-!
# The main theorem for Cauchy data, from Einstein's equations

* `CauchyDev.alternative_b_excluded_of_einstein`: the theorem `CauchyDev.alternative_b_excluded` for functions that satisfy
  Einstein's equations.
* `plain_statement_einstein`: the theorem `plain_statement` of `CauchyPlain.lean`, with Einstein's equations for the
  four-dimensional metric in the place of the four reduced equations, and with `Ω²` of class `C²` in the place of `C¹`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

open ScalarCollapse.Einstein

variable {U D : Set (ℝ × ℝ)}

/-- **The problem as posed, first part, from Einstein's equations.** Let `D` be a domain as in `CauchyDev` (between `Σ` and the
centre, with `Σ`, with all causal pasts, relatively open), and let `R`, `Φ`, `O` be `C²` on an open set that contains `D`, with
`O > 0` on `D`, `O = 1` on `Σ`, `R = 0` on the centre and `R > 0` elsewhere on `D`. Suppose that the metric
`-O du dv + R² (dθ² + sin²θ dχ²)` and the scalar field `Φ` satisfy Einstein's equations at the points of `D` off `Σ`, off the
centre and off the axis of the coordinates. Then `R`, `Φ`, `O` and their first partial derivatives are the functions of a term
`S` of `CauchyDev`. If `S` is future causally geodesically complete and asymptotically flat of an order `ω > 1/2` (`FallOff`),
then the development is the whole region between `Σ` and the centre, without trapped spheres, and its part `{u ≥ 0}`, in the
coordinates of Luk–Oh, does not blow up at infinity, scatters globally in BV and satisfies `1 - 2m/r ≥ gStar`. (Completeness and
fall-off do not depend on the choice of `S`: `EinsteinCheck.no_choice` in `EinsteinCheckSame.lean`.) -/
theorem _root_.ScalarCollapse.CauchyDev.alternative_b_excluded_of_einstein {R Φ O : ℝ × ℝ → ℝ} (hU : IsOpen U) (hDU : D ⊆ U)
    -- the shape of the domain
    (hDE : D ⊆ E) (hinit : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (hpast : ∀ u v u' v', (u, v) ∈ D → (u', v') ∈ E → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (hopen : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D)
    -- the functions
    (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hOpos : ∀ p ∈ D, 0 < O p) (hOinit : ∀ s, 0 ≤ s → O (-s, s) = 1)
    (hRc : ∀ u, (u, u) ∈ D → R (u, u) = 0) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    -- Einstein's equations
    (hE : ∀ u v θ χ : ℝ, (u, v) ∈ D → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ]) :
    ∃ S : CauchyDev,
      -- `S` is the development with the functions `R`, `Φ`, `O` on the domain `D`
      (S.D = D ∧ (∀ u v, S.r u v = R (u, v)) ∧ (∀ u v, S.φ u v = Φ (u, v)) ∧ (∀ u v, S.Om u v = O (u, v)) ∧
        ∀ p ∈ D, (S.nu p.1 p.2 = pu R p ∧ S.lam p.1 p.2 = pv R p) ∧ (S.φu p.1 p.2 = pu Φ p ∧ S.φv p.1 p.2 = pv Φ p) ∧
          (S.Omu p.1 p.2 = pu O p ∧ S.Omv p.1 p.2 = pv O p)) ∧
      -- alternative (b) is excluded
      (S.CausallyComplete → ∀ ω K s0 : ℝ, 1 / 2 < ω → S.FallOff ω K s0 →
        (∀ p ∈ E, p ∈ D ∧ 0 < pv R p) ∧ (∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h) ∧
        ∀ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h → ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering ∧
          ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * T.m u v / T.r u v) := by
  obtain ⟨S, h0, h1, h2, h3, h4⟩ :=
    CauchyDev.of_einstein hU hDU hDE hinit hpast hopen hR hΦ hO hOpos hOinit hRc hRpos hE
  refine ⟨S, ⟨h0, h1, h2, h3, h4⟩, fun hc ω K s0 hω hA => ?_⟩
  obtain ⟨g1, g2, g3⟩ := S.alternative_b_excluded hc hω hA
  refine ⟨fun p hp => ?_, g2, g3⟩
  have hp' : p ∈ D := h0 ▸ (g1 p.1 p.2 hp).1
  exact ⟨hp', (h4 p hp').1.2 ▸ (g1 p.1 p.2 hp).2⟩

/-- **Alternative (b) is excluded for Cauchy data, in plain terms and with Einstein's equations.** The same as `plain_statement`,
with two changes. `Ω²` is assumed to be `C²`, not only `C¹`, because the Ricci tensor contains its second derivatives. And the
hypothesis on the equations is that the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` and the scalar field satisfy Einstein's
equations (the Ricci tensor minus half the scalar curvature times the metric is `2 T_{ab}`, and `□φ = 0`) at the points of `D`
off `Σ`, off the centre and off the axis of the coordinates (`EinsteinScalar`, defined in `Einstein.lean` from Mathlib's `deriv`
and the matrix of the metric). `R` is the function `r`. -/
theorem plain_statement_einstein {R Φ O : ℝ × ℝ → ℝ} (hU : IsOpen U) (hDU : D ⊆ U)
    (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    -- the domain: between `Σ` and the centre, contains `Σ`, contains causal pasts, relatively open
    (hDE : ∀ p ∈ D, 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2) (hinit : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (hpast : ∀ u v u' v', (u, v) ∈ D → 0 ≤ u' + v' → u' ≤ v' → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (hopen : ∃ V : Set (ℝ × ℝ), IsOpen V ∧ D = V ∩ {p | 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2})
    -- `Ω² > 0`, `Ω = 1` on `Σ`, regular centre
    (hOpos : ∀ p ∈ D, 0 < O p) (hOinit : ∀ s, 0 ≤ s → O (-s, s) = 1)
    (hRc : ∀ u, (u, u) ∈ D → R (u, u) = 0) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    -- Einstein's equations
    (hE : ∀ u v θ χ : ℝ, (u, v) ∈ D → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ])
    -- the radial null geodesics have infinite affine length
    (hout : ∀ u v0, (u, v0) ∈ D → ∀ C : ℝ, ∃ v, v0 ≤ v ∧ (u, v) ∈ D ∧ C < ∫ y in v0..v, O (u, y))
    (hin : ∀ v, 0 ≤ v → (v, v) ∉ D → ∀ C : ℝ, ∃ u, (u, v) ∈ D ∧ C < ∫ x in (-v)..u, O (x, v))
    -- condition (C)
    (hC : ∃ w : ℝ, 1 / 2 < w ∧ ∃ K s0 : ℝ, 0 < K ∧ 0 < s0 ∧ ∀ s, s0 ≤ s →
      pv R (-s, s) ∈ Icc (1 / K) K ∧ -pu R (-s, s) ∈ Icc (1 / K) K ∧ |Φ (-s, s)| ≤ K * s ^ (-w) ∧
      |Φ (-s, s) + R (-s, s) * pv Φ (-s, s) / pv R (-s, s)| ≤ K * s ^ (-w) ∧
      |Φ (-s, s) + R (-s, s) * pu Φ (-s, s) / pu R (-s, s)| ≤ K * s ^ (-w) ∧
      ∃ a' : ℝ, HasDerivAt (fun t => Φ (-t, t) + R (-t, t) * pv Φ (-t, t) / pv R (-t, t)) a' s ∧
        |a'| ≤ K * s ^ (-1 - w)) :
    (∀ p : ℝ × ℝ, 0 ≤ p.1 + p.2 → p.1 ≤ p.2 → p ∈ D ∧ 0 < pv R p) ∧
    ∃ (T : C1Solution) (h : ℝ → ℝ), (∀ v, 0 ≤ v → h v = 1 + 2 * R (0, v)) ∧ StrictMonoOn h (Ici 0) ∧
      h '' Ici 0 = Ici 1 ∧
      (∀ u v, 0 ≤ u → u ≤ v → T.r (h u) (h v) = R (u, v) ∧ T.φ (h u) (h v) = Φ (u, v)) ∧
      T.Normalised ∧ ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering := by
  have hopen' : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D := fun p hp => by
    obtain ⟨V, hV, e⟩ := hopen
    have hpV : p ∈ V := by rw [e] at hp; exact hp.1
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (hV.mem_nhds hpV)] with q h1 h2
    rw [e]; exact ⟨h2, h1⟩
  obtain ⟨e1, e2, e3, e4⟩ := equations_of_einstein hU hDU (fun p hp => hDE p hp) hopen' hR hΦ hO hOpos hRpos hE
  exact plain_statement hU hDU hR hΦ (hO.of_le (by norm_num)) hDE hinit hpast hopen hOpos hOinit hRc hRpos e1 e2 e3 e4
    hout hin hC

end ScalarCollapse.CauchyCheck
