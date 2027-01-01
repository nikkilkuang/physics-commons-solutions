import ScalarCollapse.Einstein

/-!
# The Christoffel symbols of `-Ω² du dv + r² (dθ² + sin²θ dχ²)`

The inverse metric (`metric_inv`), the first derivatives of the metric (`pd_metric`) and all Christoffel symbols
(`christoffel_eq`), from the definitions in `Einstein.lean`, off the centre and off the axis of the coordinates.
-/

open Set Filter Topology
open ScalarCollapse.CauchyCheck

noncomputable section

namespace ScalarCollapse.Einstein

variable {R O Φ : ℝ × ℝ → ℝ} {U : Set (ℝ × ℝ)}

/-! ### The metric, its inverse and its first derivatives -/

/-- the components of the metric as functions of the point -/
def metF (R O : ℝ × ℝ → ℝ) : Matrix (Fin 4) (Fin 4) ((Fin 4 → ℝ) → ℝ) :=
  !![fun _ => 0, lift (fun q => -O q / 2) (fun _ => 1), fun _ => 0, fun _ => 0;
     lift (fun q => -O q / 2) (fun _ => 1), fun _ => 0, fun _ => 0, fun _ => 0;
     fun _ => 0, fun _ => 0, lift (fun q => R q ^ 2) (fun _ => 1), fun _ => 0;
     fun _ => 0, fun _ => 0, fun _ => 0, lift (fun q => R q ^ 2) (fun t => Real.sin t ^ 2)]

lemma metric_comp (i j : Fin 4) : (fun y => metric R O y i j) = metF R O i j := by
  fin_cases i <;> fin_cases j <;> funext y <;> simp [metric, metF, lift]

/-- the inverse metric, in terms of the values `o = Ω²`, `ρ = r`, `s = sin θ` -/
def ginv (o ρ s : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, -2 / o, 0, 0; -2 / o, 0, 0, 0; 0, 0, 1 / ρ ^ 2, 0; 0, 0, 0, 1 / (ρ ^ 2 * s ^ 2)]

lemma metric_inv {x : Fin 4 → ℝ} (hO : O (x 0, x 1) ≠ 0) (hR : R (x 0, x 1) ≠ 0) (hs : Real.sin (x 2) ≠ 0) :
    (metric R O x)⁻¹ = ginv (O (x 0, x 1)) (R (x 0, x 1)) (Real.sin (x 2)) := by
  apply Matrix.inv_eq_right_inv
  ext i j
  fin_cases i <;> fin_cases j <;> simp [metric, ginv, Matrix.mul_apply, Fin.sum_univ_four] <;> field_simp

/-- the first derivatives of the metric in terms of the values of `Ω²`, `r`, `sin θ`, `cos θ` and of their derivatives -/
def Dm (ou ov ρ ru rv s c : ℝ) (i : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  (![!![0, -ou / 2, 0, 0; -ou / 2, 0, 0, 0; 0, 0, 2 * ρ * ru, 0; 0, 0, 0, 2 * ρ * ru * s ^ 2],
     !![0, -ov / 2, 0, 0; -ov / 2, 0, 0, 0; 0, 0, 2 * ρ * rv, 0; 0, 0, 0, 2 * ρ * rv * s ^ 2],
     !![0, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, ρ ^ 2 * (2 * s * c)],
     !![0, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, 0]] : Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) i

lemma hdu (hU : IsOpen U) {F : ℝ × ℝ → ℝ} (hF : ContDiffOn ℝ 1 F U) {p : ℝ × ℝ} (hp : p ∈ U) :
    HasDerivAt (fun x => F (x, p.2)) (pu F p) p.1 := by
  rw [pu_eq hU hF hp]; exact hasDeriv_u hU hF hp

lemma hdv (hU : IsOpen U) {F : ℝ × ℝ → ℝ} (hF : ContDiffOn ℝ 1 F U) {p : ℝ × ℝ} (hp : p ∈ U) :
    HasDerivAt (fun y => F (p.1, y)) (pv F p) p.2 := by
  rw [pv_eq hU hF hp]; exact hasDeriv_v hU hF hp

lemma pu_half (O : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : pu (fun q => -O q / 2) p = -pu O p / 2 := by
  simp only [pu]; rw [deriv_div_const, deriv.fun_neg]

lemma pv_half (O : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : pv (fun q => -O q / 2) p = -pv O p / 2 := by
  simp only [pv]; rw [deriv_div_const, deriv.fun_neg]

lemma pu_sq (hU : IsOpen U) (hR : ContDiffOn ℝ 1 R U) {p : ℝ × ℝ} (hp : p ∈ U) :
    pu (fun q => R q ^ 2) p = 2 * R p * pu R p := by
  refine HasDerivAt.deriv (((hdu hU hR hp).pow 2).congr_deriv ?_)
  simp

lemma pv_sq (hU : IsOpen U) (hR : ContDiffOn ℝ 1 R U) {p : ℝ × ℝ} (hp : p ∈ U) :
    pv (fun q => R q ^ 2) p = 2 * R p * pv R p := by
  refine HasDerivAt.deriv (((hdv hU hR hp).pow 2).congr_deriv ?_)
  simp

lemma deriv_sin_sq (t : ℝ) : deriv (fun t => Real.sin t ^ 2) t = 2 * Real.sin t * Real.cos t := by
  refine HasDerivAt.deriv (((Real.hasDerivAt_sin t).pow 2).congr_deriv ?_)
  simp

lemma pd_metric (hU : IsOpen U) (hR : ContDiffOn ℝ 1 R U) {x : Fin 4 → ℝ} (hx : (x 0, x 1) ∈ U) (i j k : Fin 4) :
    pd i (fun y => metric R O y j k) x = Dm (pu O (x 0, x 1)) (pv O (x 0, x 1)) (R (x 0, x 1)) (pu R (x 0, x 1))
      (pv R (x 0, x 1)) (Real.sin (x 2)) (Real.cos (x 2)) i j k := by
  rw [metric_comp]
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    simp [metF, Dm, pd_zero, pd0_lift, pd1_lift, pd2_lift, pd3_lift, pu_half, pv_half, pu_sq hU hR hx,
      pv_sq hU hR hx]

/-! ### The Christoffel symbols -/

/-- the Christoffel symbols in terms of the values of `Ω²`, `r`, `sin θ`, `cos θ` and of their derivatives -/
def Gam (o ou ov ρ ru rv s c : ℝ) (a : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  (![!![ou / o, 0, 0, 0; 0, 0, 0, 0; 0, 0, 2 * ρ * rv / o, 0; 0, 0, 0, 2 * ρ * rv / o * s ^ 2],
     !![0, 0, 0, 0; 0, ov / o, 0, 0; 0, 0, 2 * ρ * ru / o, 0; 0, 0, 0, 2 * ρ * ru / o * s ^ 2],
     !![0, 0, ru / ρ, 0; 0, 0, rv / ρ, 0; ru / ρ, rv / ρ, 0, 0; 0, 0, 0, -(s * c)],
     !![0, 0, 0, ru / ρ; 0, 0, 0, rv / ρ; 0, 0, 0, c / s; ru / ρ, rv / ρ, c / s, 0]] :
    Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) a

lemma gam_alg {o ou ov ρ ru rv s c : ℝ} (ho : o ≠ 0) (hρ : ρ ≠ 0) (hs : s ≠ 0) (a b k : Fin 4) :
    1 / 2 * ∑ d, ginv o ρ s a d * (Dm ou ov ρ ru rv s c b d k + Dm ou ov ρ ru rv s c k d b -
      Dm ou ov ρ ru rv s c d b k) = Gam o ou ov ρ ru rv s c a b k := by
  fin_cases a <;> fin_cases b <;> fin_cases k <;>
    simp [Fin.sum_univ_four, ginv, Dm, Gam] <;> field_simp

lemma christoffel_eq (hU : IsOpen U) (hR : ContDiffOn ℝ 1 R U) {x : Fin 4 → ℝ} (hx : (x 0, x 1) ∈ U)
    (hO0 : O (x 0, x 1) ≠ 0) (hR0 : R (x 0, x 1) ≠ 0) (hs : Real.sin (x 2) ≠ 0) (a b k : Fin 4) :
    christoffel (metric R O) a b k x = Gam (O (x 0, x 1)) (pu O (x 0, x 1)) (pv O (x 0, x 1)) (R (x 0, x 1))
      (pu R (x 0, x 1)) (pv R (x 0, x 1)) (Real.sin (x 2)) (Real.cos (x 2)) a b k := by
  unfold christoffel
  simp only [pd_metric hU hR hx, metric_inv hO0 hR0 hs]
  exact gam_alg hO0 hR0 hs a b k

end ScalarCollapse.Einstein
