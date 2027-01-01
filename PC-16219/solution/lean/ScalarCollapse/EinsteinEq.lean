import ScalarCollapse.EinsteinRic

/-!
# Einstein's equations for `-Ω² du dv + r² (dθ² + sin²θ dχ²)` and the reduced system

`einsteinScalar_iff`: `R_{ab} - ½ R g_{ab} = 2 T_{ab}` and `□φ = 0` at a point off the centre and off the axis of the coordinates
are equivalent to the four equations in the definition of `CauchyDev` and the equation for `∂_u ∂_v log Ω` (the system (SSESF)
of Luk and Oh).
-/

open Set Filter Topology
open ScalarCollapse.CauchyCheck

noncomputable section

namespace ScalarCollapse.Einstein

variable {R O Φ : ℝ × ℝ → ℝ} {U : Set (ℝ × ℝ)}

/-! ### The scalar field -/

/-- the first partial derivatives of `Φ(u, v)`, as functions of the point -/
def gradF (Φ : ℝ × ℝ → ℝ) : Fin 4 → (Fin 4 → ℝ) → ℝ :=
  ![lift (pu Φ) (fun _ => 1), lift (pv Φ) (fun _ => 1), fun _ => 0, fun _ => 0]

lemma pd_scalar (Φ : ℝ × ℝ → ℝ) (b : Fin 4) : pd b (fun y => Φ (y 0, y 1)) = gradF Φ b := by
  have e : (fun y : Fin 4 → ℝ => Φ (y 0, y 1)) = lift Φ (fun _ => 1) := by funext y; simp [lift]
  funext x
  rw [e]
  fin_cases b <;> simp [gradF, lift, pd0_lift, pd1_lift, pd2_lift, pd3_lift]

/-- the second partial derivatives of `Φ(u, v)` -/
def hessM (fuu fuv fvv : ℝ) : Matrix (Fin 4) (Fin 4) ℝ := !![fuu, fuv, 0, 0; fuv, fvv, 0, 0; 0, 0, 0, 0; 0, 0, 0, 0]

lemma pd_pd_scalar (hU : IsOpen U) (hΦ : ContDiffOn ℝ 2 Φ U) {x : Fin 4 → ℝ} (hp : (x 0, x 1) ∈ U) (a b : Fin 4) :
    pd a (pd b (fun y => Φ (y 0, y 1))) x =
      hessM (pu (pu Φ) (x 0, x 1)) (pu (pv Φ) (x 0, x 1)) (pv (pv Φ) (x 0, x 1)) a b := by
  rw [pd_scalar]
  have s := (pu_pv hU hΦ hp).symm
  fin_cases a <;> fin_cases b <;>
    simp [gradF, hessM, pd0_lift, pd1_lift, pd2_lift, pd3_lift, pd_zero, s]

lemma grad_val (Φ : ℝ × ℝ → ℝ) (x : Fin 4 → ℝ) (b : Fin 4) :
    gradF Φ b x = (![pu Φ (x 0, x 1), pv Φ (x 0, x 1), 0, 0] : Fin 4 → ℝ) b := by
  fin_cases b <;> simp [gradF, lift]

/-- the wave operator of the metric on functions of `u, v` -/
lemma box_eq (hU : IsOpen U) (hR : ContDiffOn ℝ 1 R U) (hΦ : ContDiffOn ℝ 2 Φ U) {x : Fin 4 → ℝ}
    (hp : (x 0, x 1) ∈ U) (o0 : O (x 0, x 1) ≠ 0) (r0 : R (x 0, x 1) ≠ 0) (hs : Real.sin (x 2) ≠ 0) :
    box (metric R O) (fun y => Φ (y 0, y 1)) x = -4 / (O (x 0, x 1) * R (x 0, x 1)) *
      (R (x 0, x 1) * pu (pv Φ) (x 0, x 1) + pv R (x 0, x 1) * pu Φ (x 0, x 1) +
        pu R (x 0, x 1) * pv Φ (x 0, x 1)) := by
  unfold box
  simp only [pd_pd_scalar hU hΦ hp, christoffel_eq hU hR hp o0 r0 hs, metric_inv o0 r0 hs]
  simp only [pd_scalar, grad_val]
  generalize pu (pv Φ) (x 0, x 1) = fuv at *
  generalize pu (pu Φ) (x 0, x 1) = fuu at *
  generalize pv (pv Φ) (x 0, x 1) = fvv at *
  generalize pu Φ (x 0, x 1) = fu at *
  generalize pv Φ (x 0, x 1) = fv at *
  generalize pu O (x 0, x 1) = ou at *
  generalize pv O (x 0, x 1) = ov at *
  generalize pu R (x 0, x 1) = ru at *
  generalize pv R (x 0, x 1) = rv at *
  generalize O (x 0, x 1) = o at *
  generalize R (x 0, x 1) = ρ at *
  generalize Real.sin (x 2) = s at *
  generalize Real.cos (x 2) = c at *
  simp [Fin.sum_univ_four, hessM, Gam, ginv]
  field_simp
  ring

/-! ### The equivalence -/

/-- partial derivatives agree for functions that agree on an open set -/
lemma pu_congr (hU : IsOpen U) {F G : ℝ × ℝ → ℝ} (h : ∀ p ∈ U, F p = G p) {p : ℝ × ℝ} (hp : p ∈ U) : pu F p = pu G p := by
  have hc : Continuous fun t : ℝ => ((t, p.2) : ℝ × ℝ) := by fun_prop
  have : (fun t => F (t, p.2)) =ᶠ[𝓝 p.1] fun t => G (t, p.2) := by
    filter_upwards [(hU.preimage hc).mem_nhds (show (p.1, p.2) ∈ U from hp)] with t ht using h _ ht
  exact this.deriv_eq

/-- `∂_u ∂_v log Ω`, with `log Ω = ½ log Ω²` -/
lemma pu_pv_log (hU : IsOpen U) (hO : ContDiffOn ℝ 2 O U) (hO0 : ∀ p ∈ U, O p ≠ 0) {p : ℝ × ℝ} (hp : p ∈ U) :
    pu (pv fun q => Real.log (O q) / 2) p = (pu (pv O) p * O p - pv O p * pu O p) / (2 * O p ^ 2) := by
  have hO1 : ContDiffOn ℝ 1 O U := hO.of_le (by norm_num)
  have hOv : ContDiffOn ℝ 1 (pv O) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hO)
  have h1 : ∀ q ∈ U, pv (fun q => Real.log (O q) / 2) q = (fun q => pv O q / O q) q / 2 := fun q hq =>
    (((hdv hU hO1 hq).log (hO0 q hq)).div_const 2).deriv
  rw [pu_congr hU h1 hp]
  have h2 := (((hdu hU hOv hp).div (hdu hU hO1 hp) (hO0 p hp)).div_const 2).deriv
  refine Eq.trans h2 ?_
  have := hO0 p hp
  field_simp

/-- **Einstein's equations with a massless scalar field for the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` are
equivalent to the reduced system.** `R`, `O`, `Φ` stand for `r`, `Ω²` and the scalar field; off the centre (`r > 0`)
and off the axis of the coordinates (`sin θ ≠ 0`). The first four equations on the right are the equations in the
definition of `CauchyDev`. -/
theorem einsteinScalar_iff (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hO0 : ∀ p ∈ U, 0 < O p) (hR0 : ∀ p ∈ U, 0 < R p) {u v θ χ : ℝ} (hp : (u, v) ∈ U) (hs : Real.sin θ ≠ 0) :
    EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ] ↔
      R (u, v) * pu (pv R) (u, v) + pv R (u, v) * pu R (u, v) = -O (u, v) / 4 ∧
      pu (pu R) (u, v) * O (u, v) - pu R (u, v) * pu O (u, v) = -(R (u, v) * pu Φ (u, v) ^ 2 * O (u, v)) ∧
      pv (pv R) (u, v) * O (u, v) - pv R (u, v) * pv O (u, v) = -(R (u, v) * pv Φ (u, v) ^ 2 * O (u, v)) ∧
      R (u, v) * pu (pv Φ) (u, v) + pv R (u, v) * pu Φ (u, v) + pu R (u, v) * pv Φ (u, v) = 0 ∧
      R (u, v) * pu (pv fun q => Real.log (O q) / 2) (u, v) + pu (pv R) (u, v) +
        R (u, v) * pu Φ (u, v) * pv Φ (u, v) = 0 := by
  have hO0' : ∀ p ∈ U, O p ≠ 0 := fun p h => (hO0 p h).ne'
  have hR0' : ∀ p ∈ U, R p ≠ 0 := fun p h => (hR0 p h).ne'
  have o0 := hO0' _ hp
  have r0 := hR0' _ hp
  have hR1 : ContDiffOn ℝ 1 R U := hR.of_le (by norm_num)
  have hx : (![u, v, θ, χ] : Fin 4 → ℝ) ∈ dom U := ⟨by simpa using hp, by simpa using hs⟩
  rw [pu_pv_log hU hO hO0' hp]
  unfold EinsteinScalar
  rw [box_eq hU hR1 hΦ hx.1 (by simpa using o0) (by simpa using r0) hx.2]
  unfold scalarCurvature stress
  simp only [ricci_eq hU hR hO hO0' hR0' hx, metric_inv (hO0' _ hx.1) (hR0' _ hx.1) hx.2, pd_scalar, grad_val]
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, metric, show (![u, v, θ, χ] : Fin 4 → ℝ) 2 = θ from rfl]
  generalize pu (pv O) (u, v) = ouv at *
  generalize pu (pv R) (u, v) = ruv at *
  generalize pu (pu R) (u, v) = ruu at *
  generalize pv (pv R) (u, v) = rvv at *
  generalize pu (pv Φ) (u, v) = fuv at *
  generalize pu Φ (u, v) = fu at *
  generalize pv Φ (u, v) = fv at *
  generalize pu O (u, v) = ou at *
  generalize pv O (u, v) = ov at *
  generalize pu R (u, v) = ru at *
  generalize pv R (u, v) = rv at *
  generalize O (u, v) = o at *
  generalize R (u, v) = ρ at *
  generalize Real.sin θ = s at *
  simp [Fin.sum_univ_four, Fin.forall_fin_succ, RicM, ginv]
  constructor
  · rintro ⟨⟨⟨h00, h01⟩, ⟨-, h11⟩, h22, -⟩, hb⟩
    have hA : o / (2 * ρ ^ 2) * (1 + 4 * (ρ * ruv + ru * rv) / o) = 0 := by
      rw [← sub_eq_zero] at h01; rw [← h01]; field_simp; ring
    have hB : 2 * ρ ^ 2 / o * ((ou * ov - ouv * o) / o ^ 2 - 2 * ruv / ρ - 2 * fu * fv) = 0 := by
      rw [← sub_eq_zero] at h22; rw [← h22]; field_simp; ring
    replace hA := (mul_eq_zero.mp hA).resolve_left (by positivity)
    replace hB := (mul_eq_zero.mp hB).resolve_left (by positivity)
    replace hb := hb.resolve_left (by simp [o0, r0])
    field_simp at hA hB h00 h11
    refine ⟨by linarith, by linarith, by linarith, hb, ?_⟩
    field_simp
    linarith
  · rintro ⟨e1, e2, e3, e4, e5⟩
    have hA : 1 + 4 * (ρ * ruv + ru * rv) / o = 0 := by field_simp; linarith
    have hB : (ou * ov - ouv * o) / o ^ 2 - 2 * ruv / ρ = 2 * fu * fv := by
      field_simp at e5 ⊢; linarith
    have h00 : -2 / ρ * (ruu - ru * ou / o) = 2 * (fu * fu) := by field_simp; linarith
    have h11 : -2 / ρ * (rvv - rv * ov / o) = 2 * (fv * fv) := by field_simp; linarith
    rw [hA, hB]
    refine ⟨⟨⟨h00, ?_⟩, ⟨?_, h11⟩, ?_, ?_⟩, Or.inr e4⟩ <;> field_simp <;> ring

end ScalarCollapse.Einstein
