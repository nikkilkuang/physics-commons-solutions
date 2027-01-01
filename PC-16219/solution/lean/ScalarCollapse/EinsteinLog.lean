import ScalarCollapse.EinsteinEq

/-!
# The equation for `∂_u ∂_v log Ω` follows from the other ones

This equation is not among the equations in the definition of `CauchyDev`. For `C²` functions on an open set where `r > 0` and
`Ω² > 0` it follows from them (`log_eq_of_reduced`), and so the four equations imply Einstein's equations at the points off
the axis of the coordinates (`einsteinScalar_of_reduced`).

Proof: `∂_v ∂_u² r` is computed once from the equation for `∂_u (Ω⁻² ∂_u r)` and once from the wave equation for `r`. The
difference is `∂_u r` times the equation in question. Where `∂_u r = 0`, the wave equation gives `∂_v ∂_u r ≠ 0`, so
`∂_u r ≠ 0` at the neighbouring points of the line `u = const`, and the equation follows by continuity.
-/

open Set Filter Topology
open ScalarCollapse.CauchyCheck

noncomputable section

namespace ScalarCollapse.Einstein

variable {R O Φ : ℝ × ℝ → ℝ} {U : Set (ℝ × ℝ)}

/-! ### The equation for `log Ω` follows from the others -/

set_option maxHeartbeats 400000 in
/-- **The equation for `∂_u ∂_v log Ω` follows from the other ones**: from the wave equations for `r` and for the scalar
field and from the equation for `∂_u (Ω⁻² ∂_u r)`. -/
theorem log_eq_of_reduced (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hO0 : ∀ p ∈ U, 0 < O p) (hR0 : ∀ p ∈ U, 0 < R p)
    (e1 : ∀ p ∈ U, R p * pu (pv R) p + pv R p * pu R p = -O p / 4)
    (e2 : ∀ p ∈ U, pu (pu R) p * O p - pu R p * pu O p = -(R p * pu Φ p ^ 2 * O p))
    (e4 : ∀ p ∈ U, R p * pu (pv Φ) p + pv R p * pu Φ p + pu R p * pv Φ p = 0) {p : ℝ × ℝ} (hp : p ∈ U) :
    R p * pu (pv fun q => Real.log (O q) / 2) p + pu (pv R) p + R p * pu Φ p * pv Φ p = 0 := by
  have c1 : ∀ {F : ℝ × ℝ → ℝ}, ContDiffOn ℝ 2 F U → ContDiffOn ℝ 1 (pu F) U ∧ ContDiffOn ℝ 1 (pv F) U := fun hF =>
    ⟨by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hF),
      by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hF)⟩
  have c0 : ∀ {F : ℝ × ℝ → ℝ}, ContDiffOn ℝ 1 F U → ContinuousOn (pu F) U ∧ ContinuousOn (pv F) U := fun hF =>
    ⟨(smooth_pu (n := 0) hU (by simpa using hF)).continuousOn, (smooth_pv (n := 0) hU (by simpa using hF)).continuousOn⟩
  have hR1 : ContDiffOn ℝ 1 R U := hR.of_le (by norm_num)
  have hO1 : ContDiffOn ℝ 1 O U := hO.of_le (by norm_num)
  have hO0' : ∀ p ∈ U, O p ≠ 0 := fun p h => (hO0 p h).ne'
  have hR0' : ∀ p ∈ U, R p ≠ 0 := fun p h => (hR0 p h).ne'
  have kR := hR.continuousOn
  have kO := hO.continuousOn
  have kRu := (c1 hR).1.continuousOn
  have kRv := (c1 hR).2.continuousOn
  have kΦu := (c1 hΦ).1.continuousOn
  have kΦv := (c1 hΦ).2.continuousOn
  have kOu := (c1 hO).1.continuousOn
  have kOv := (c1 hO).2.continuousOn
  have kRuv := (c0 (c1 hR).2).1
  have kOuv := (c0 (c1 hO).2).1
  have kOvu := (c0 (c1 hO).1).2
  have kRvu := (c0 (c1 hR).1).2
  have kΦvu := (c0 (c1 hΦ).1).2
  -- where `∂_u r ≠ 0`
  have key : ∀ q ∈ U, pu R q *
      (R q * ((pu (pv O) q * O q - pv O q * pu O q) / (2 * O q ^ 2)) + pu (pv R) q + R q * pu Φ q * pv Φ q) = 0 := by
    intro q hq
    -- the `v`-derivative of `∂_u² r`
    obtain ⟨K, hKdef⟩ : ∃ K : ℝ × ℝ → ℝ, K = fun q => ((pv (pu R) q * pu O q + pu R q * pv (pu O) q -
        ((pv R q * pu Φ q ^ 2 + R q * (2 * pu Φ q * pv (pu Φ) q)) * O q + R q * pu Φ q ^ 2 * pv O q)) * O q -
        (pu R q * pu O q - R q * pu Φ q ^ 2 * O q) * pv O q) / O q ^ 2 := ⟨_, rfl⟩
    have hK : ∀ u v, (u, v) ∈ U → HasDerivAt (fun y => pu (pu R) (u, y)) (K (u, v)) v := by
      intro u v huv
      have h1 := (((hdv hU (c1 hR).1 huv).mul (hdv hU (c1 hO).1 huv)).sub
        (((hdv hU hR1 huv).mul ((hdv hU (c1 hΦ).1 huv).pow 2)).mul (hdv hU hO1 huv))).div (hdv hU hO1 huv) (hO0' _ huv)
      have hc : Continuous fun t : ℝ => ((u, t) : ℝ × ℝ) := by fun_prop
      refine (h1.congr_of_eventuallyEq ?_).congr_deriv ?_
      · filter_upwards [(hU.preimage hc).mem_nhds huv] with y hy
        have := e2 (u, y) hy
        have h0 := hO0' (u, y) hy
        simp only [Pi.sub_apply, Pi.mul_apply, Pi.pow_apply, Pi.div_apply]
        field_simp
        linarith
      · simp only [hKdef, Pi.sub_apply, Pi.mul_apply, Pi.pow_apply]
        norm_num
    have hKc : ContinuousOn K U := by
      rw [hKdef]
      exact ((((kRvu.mul kOu).add (kRu.mul kOvu)).sub ((((kRv.mul (kΦu.pow 2)).add
        (kR.mul ((continuousOn_const.mul kΦu).mul kΦvu))).mul kO).add ((kR.mul (kΦu.pow 2)).mul kOv))).mul kO |>.sub
        (((kRu.mul kOu).sub ((kR.mul (kΦu.pow 2)).mul kO)).mul kOv)).div (kO.pow 2) (fun p h => pow_ne_zero 2 (hO0' p h))
    have h2 := LukOh.mixed_deriv (F := fun u v => pu R (u, v)) (G := fun u v => pu (pu R) (u, v))
      (H := fun u v => pv (pu R) (u, v)) (K := fun u v => K (u, v)) hU 
      (fun u v h => hdu (F := pu R) (p := (u, v)) hU (c1 hR).1 h) (fun u v h => hdv (F := pu R) (p := (u, v)) hU (c1 hR).1 h)
      hK hKc (u := q.1) (v := q.2) hq
    -- the same derivative from the wave equation for `r`
    have h3 := ((((hdu hU hO1 hq).neg.div_const 4).sub ((hdu hU (c1 hR).2 hq).mul (hdu hU (c1 hR).1 hq))).div
      (hdu hU hR1 hq) (hR0' _ hq))
    have hc : Continuous fun t : ℝ => ((t, q.2) : ℝ × ℝ) := by fun_prop
    have h4 := h3.congr_of_eventuallyEq (f₁ := fun x => pv (pu R) (x, q.2)) (by
      filter_upwards [(hU.preimage hc).mem_nhds (show (q.1, q.2) ∈ U from hq)] with x hx
      have := e1 (x, q.2) hx
      have h0 := hR0' (x, q.2) hx
      rw [← pu_pv hU hR hx]
      simp only [Pi.sub_apply, Pi.mul_apply, Pi.neg_apply, Pi.div_apply]
      field_simp
      linarith)
    have h5 := h2.unique h4
    have e1q := e1 q hq
    have e2q := e2 q hq
    have e4q := e4 q hq
    have o0 := hO0' q hq
    have r0 := hR0' q hq
    simp only [hKdef, ← pu_pv hU hR hq, ← pu_pv hU hO hq, ← pu_pv hU hΦ hq, Prod.mk.eta, Pi.sub_apply, Pi.mul_apply,
      Pi.neg_apply] at h5
    clear h2 h3 h4 hK hKc hKdef hc
    generalize pu (pv O) q = ouv at *
    generalize pu (pv R) q = ruv at *
    generalize pu (pu R) q = ruu at *
    generalize pu (pv Φ) q = fuv at *
    generalize pu Φ q = fu at *
    generalize pv Φ q = fv at *
    generalize pu O q = ou at *
    generalize pv O q = ov at *
    generalize pu R q = ru at *
    generalize pv R q = rv at *
    generalize O q = o at *
    generalize R q = ρ at *
    rw [div_eq_div_iff (pow_ne_zero 2 o0) (pow_ne_zero 2 r0)] at h5
    have hT : ρ * (ru * (ρ * (ouv * o - ov * ou) + 2 * o ^ 2 * ruv + 2 * o ^ 2 * ρ * fu * fv)) = 0 := by
      linear_combination h5 + (o ^ 2 * ru - ρ * o * ou) * e1q - ρ * o * rv * e2q + 2 * ρ ^ 2 * o ^ 2 * fu * e4q
    have e : ru * (ρ * ((ouv * o - ov * ou) / (2 * o ^ 2)) + ruv + ρ * fu * fv) =
        ρ * (ru * (ρ * (ouv * o - ov * ou) + 2 * o ^ 2 * ruv + 2 * o ^ 2 * ρ * fu * fv)) / (2 * o ^ 2 * ρ) := by
      field_simp
    rw [e, hT, zero_div]
  rw [pu_pv_log hU hO hO0' hp]
  by_cases h0 : pu R p = 0
  · -- here `∂_v ∂_u r ≠ 0`, so `∂_u r ≠ 0` at the neighbouring points of the line `u = const`
    have h1 : pv (pu R) p ≠ 0 := by
      rw [← pu_pv hU hR hp]
      intro h
      have := e1 p hp
      rw [h, h0] at this
      have := hO0 p hp
      linarith
    have h2 := (hdv hU (c1 hR).1 hp).eventually_ne (c := 0) h1
    have hc : Tendsto (fun t : ℝ => ((p.1, t) : ℝ × ℝ)) (𝓝[≠] p.2) (𝓝 p) :=
      ((by fun_prop : Continuous fun t : ℝ => ((p.1, t) : ℝ × ℝ)).tendsto p.2).mono_left nhdsWithin_le_nhds
    have hX : ContinuousOn (fun q => R q * ((pu (pv O) q * O q - pv O q * pu O q) / (2 * O q ^ 2)) + pu (pv R) q +
        R q * pu Φ q * pv Φ q) U :=
      ((kR.mul (((kOuv.mul kO).sub (kOv.mul kOu)).div (continuousOn_const.mul (kO.pow 2))
        (fun q h => mul_ne_zero two_ne_zero (pow_ne_zero 2 (hO0' q h))))).add kRuv).add ((kR.mul kΦu).mul kΦv)
    have h3 := ((hX.continuousAt (hU.mem_nhds hp)).tendsto).comp hc
    refine tendsto_nhds_unique_of_eventuallyEq h3 tendsto_const_nhds ?_
    filter_upwards [h2, hc.eventually (hU.mem_nhds hp)] with t ht htU
    exact (mul_eq_zero.mp (key _ htU)).resolve_left ht
  · exact (mul_eq_zero.mp (key p hp)).resolve_left h0

/-- **Einstein's equations from the four equations in the definition of `CauchyDev`**, for `C²` functions on an open set
where `r > 0` and `Ω² > 0`, off the axis of the coordinates. -/
theorem einsteinScalar_of_reduced (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U)
    (hO : ContDiffOn ℝ 2 O U) (hO0 : ∀ p ∈ U, 0 < O p) (hR0 : ∀ p ∈ U, 0 < R p)
    (e1 : ∀ p ∈ U, R p * pu (pv R) p + pv R p * pu R p = -O p / 4)
    (e2 : ∀ p ∈ U, pu (pu R) p * O p - pu R p * pu O p = -(R p * pu Φ p ^ 2 * O p))
    (e3 : ∀ p ∈ U, pv (pv R) p * O p - pv R p * pv O p = -(R p * pv Φ p ^ 2 * O p))
    (e4 : ∀ p ∈ U, R p * pu (pv Φ) p + pv R p * pu Φ p + pu R p * pv Φ p = 0) {u v θ χ : ℝ} (hp : (u, v) ∈ U)
    (hs : Real.sin θ ≠ 0) : EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ] :=
  (einsteinScalar_iff hU hR hΦ hO hO0 hR0 hp hs).mpr
    ⟨e1 _ hp, e2 _ hp, e3 _ hp, e4 _ hp, log_eq_of_reduced hU hR hΦ hO hO0 hR0 e1 e2 e4 hp⟩

end ScalarCollapse.Einstein
