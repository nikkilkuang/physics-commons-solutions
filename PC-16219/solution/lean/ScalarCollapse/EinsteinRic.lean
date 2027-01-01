import ScalarCollapse.EinsteinCalc

/-!
# The Ricci tensor of `-Ω² du dv + r² (dθ² + sin²θ dχ²)`

`ricci_eq`: all 16 components, from the definition in `Einstein.lean`, off the centre and off the axis of the coordinates.
-/

open Set Filter Topology
open ScalarCollapse.CauchyCheck

noncomputable section

namespace ScalarCollapse.Einstein

variable {R O Φ : ℝ × ℝ → ℝ} {U : Set (ℝ × ℝ)}

/-! ### The Ricci tensor -/

/-- the Christoffel symbols as functions of the point -/
def GamF (R O : ℝ × ℝ → ℝ) (a : Fin 4) : Matrix (Fin 4) (Fin 4) ((Fin 4 → ℝ) → ℝ) :=
  (![!![lift (fun q => pu O q / O q) (fun _ => 1), fun _ => 0, fun _ => 0, fun _ => 0;
        fun _ => 0, fun _ => 0, fun _ => 0, fun _ => 0;
        fun _ => 0, fun _ => 0, lift (fun q => 2 * R q * pv R q / O q) (fun _ => 1), fun _ => 0;
        fun _ => 0, fun _ => 0, fun _ => 0, lift (fun q => 2 * R q * pv R q / O q) (fun t => Real.sin t ^ 2)],
     !![fun _ => 0, fun _ => 0, fun _ => 0, fun _ => 0;
        fun _ => 0, lift (fun q => pv O q / O q) (fun _ => 1), fun _ => 0, fun _ => 0;
        fun _ => 0, fun _ => 0, lift (fun q => 2 * R q * pu R q / O q) (fun _ => 1), fun _ => 0;
        fun _ => 0, fun _ => 0, fun _ => 0, lift (fun q => 2 * R q * pu R q / O q) (fun t => Real.sin t ^ 2)],
     !![fun _ => 0, fun _ => 0, lift (fun q => pu R q / R q) (fun _ => 1), fun _ => 0;
        fun _ => 0, fun _ => 0, lift (fun q => pv R q / R q) (fun _ => 1), fun _ => 0;
        lift (fun q => pu R q / R q) (fun _ => 1), lift (fun q => pv R q / R q) (fun _ => 1), fun _ => 0, fun _ => 0;
        fun _ => 0, fun _ => 0, fun _ => 0, lift (fun _ => 1) (fun t => -(Real.sin t * Real.cos t))],
     !![fun _ => 0, fun _ => 0, fun _ => 0, lift (fun q => pu R q / R q) (fun _ => 1);
        fun _ => 0, fun _ => 0, fun _ => 0, lift (fun q => pv R q / R q) (fun _ => 1);
        fun _ => 0, fun _ => 0, fun _ => 0, lift (fun _ => 1) (fun t => Real.cos t / Real.sin t);
        lift (fun q => pu R q / R q) (fun _ => 1), lift (fun q => pv R q / R q) (fun _ => 1),
          lift (fun _ => 1) (fun t => Real.cos t / Real.sin t), fun _ => 0]] :
    Fin 4 → Matrix (Fin 4) (Fin 4) ((Fin 4 → ℝ) → ℝ)) a

lemma gam_comp (y : Fin 4 → ℝ) (a b k : Fin 4) :
    Gam (O (y 0, y 1)) (pu O (y 0, y 1)) (pv O (y 0, y 1)) (R (y 0, y 1)) (pu R (y 0, y 1)) (pv R (y 0, y 1))
      (Real.sin (y 2)) (Real.cos (y 2)) a b k = GamF R O a b k y := by
  fin_cases a <;> fin_cases b <;> fin_cases k <;> simp [Gam, GamF, lift]

/-- the points off the centre and off the axis of the coordinates -/
def dom (U : Set (ℝ × ℝ)) : Set (Fin 4 → ℝ) := {y | (y 0, y 1) ∈ U ∧ Real.sin (y 2) ≠ 0}

lemma isOpen_dom (hU : IsOpen U) : IsOpen (dom U) := by
  have h1 : Continuous fun y : Fin 4 → ℝ => (y 0, y 1) := by fun_prop
  have h2 : Continuous fun y : Fin 4 → ℝ => Real.sin (y 2) := by fun_prop
  exact (hU.preimage h1).inter (isOpen_ne.preimage h2)

lemma pd_christoffel (hU : IsOpen U) (hR : ContDiffOn ℝ 1 R U) (hO0 : ∀ p ∈ U, O p ≠ 0) (hR0 : ∀ p ∈ U, R p ≠ 0)
    {x : Fin 4 → ℝ} (hx : x ∈ dom U) (i a b k : Fin 4) :
    pd i (christoffel (metric R O) a b k) x = pd i (GamF R O a b k) x := by
  refine pd_congr (isOpen_dom hU) hx (fun y hy => ?_) i
  rw [christoffel_eq hU hR hy.1 (hO0 _ hy.1) (hR0 _ hy.1) hy.2, gam_comp]

lemma pu_div (hU : IsOpen U) {F G : ℝ × ℝ → ℝ} (hF : ContDiffOn ℝ 1 F U) (hG : ContDiffOn ℝ 1 G U) {p : ℝ × ℝ}
    (hp : p ∈ U) (h0 : G p ≠ 0) : pu (fun q => F q / G q) p = (pu F p * G p - F p * pu G p) / G p ^ 2 :=
  ((hdu hU hF hp).div (hdu hU hG hp) h0).deriv

lemma pv_div (hU : IsOpen U) {F G : ℝ × ℝ → ℝ} (hF : ContDiffOn ℝ 1 F U) (hG : ContDiffOn ℝ 1 G U) {p : ℝ × ℝ}
    (hp : p ∈ U) (h0 : G p ≠ 0) : pv (fun q => F q / G q) p = (pv F p * G p - F p * pv G p) / G p ^ 2 :=
  ((hdv hU hF hp).div (hdv hU hG hp) h0).deriv

lemma pu_mul_div (hU : IsOpen U) {F G H : ℝ × ℝ → ℝ} (hF : ContDiffOn ℝ 1 F U) (hG : ContDiffOn ℝ 1 G U)
    (hH : ContDiffOn ℝ 1 H U) {p : ℝ × ℝ} (hp : p ∈ U) (h0 : H p ≠ 0) :
    pu (fun q => 2 * F q * G q / H q) p =
      ((2 * pu F p * G p + 2 * F p * pu G p) * H p - 2 * F p * G p * pu H p) / H p ^ 2 :=
  ((((hdu hU hF hp).const_mul 2).mul (hdu hU hG hp)).div (hdu hU hH hp) h0).deriv

lemma pv_mul_div (hU : IsOpen U) {F G H : ℝ × ℝ → ℝ} (hF : ContDiffOn ℝ 1 F U) (hG : ContDiffOn ℝ 1 G U)
    (hH : ContDiffOn ℝ 1 H U) {p : ℝ × ℝ} (hp : p ∈ U) (h0 : H p ≠ 0) :
    pv (fun q => 2 * F q * G q / H q) p =
      ((2 * pv F p * G p + 2 * F p * pv G p) * H p - 2 * F p * G p * pv H p) / H p ^ 2 :=
  ((((hdv hU hF hp).const_mul 2).mul (hdv hU hG hp)).div (hdv hU hH hp) h0).deriv

lemma pu_const (k : ℝ) (p : ℝ × ℝ) : pu (fun _ => k) p = 0 := by simp [pu]

lemma pv_const (k : ℝ) (p : ℝ × ℝ) : pv (fun _ => k) p = 0 := by simp [pv]

lemma deriv_sc (t : ℝ) : deriv (fun t => -(Real.sin t * Real.cos t)) t = Real.sin t ^ 2 - Real.cos t ^ 2 := by
  refine HasDerivAt.deriv ((((Real.hasDerivAt_sin t).mul (Real.hasDerivAt_cos t)).neg).congr_deriv ?_)
  ring

lemma deriv_cot {t : ℝ} (h : Real.sin t ≠ 0) :
    deriv (fun t => Real.cos t / Real.sin t) t = -(Real.sin t ^ 2 + Real.cos t ^ 2) / Real.sin t ^ 2 := by
  refine HasDerivAt.deriv (((Real.hasDerivAt_cos t).div (Real.hasDerivAt_sin t) h).congr_deriv ?_)
  ring

/-- the Ricci tensor of the metric, in terms of the values of `Ω²`, `r`, `sin θ` and of derivatives -/
def RicM (o ou ov ouv ρ ru rv ruu ruv rvv s : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![-2 / ρ * (ruu - ru * ou / o), -(ouv * o - ou * ov) / o ^ 2 - 2 * ruv / ρ, 0, 0;
     -(ouv * o - ou * ov) / o ^ 2 - 2 * ruv / ρ, -2 / ρ * (rvv - rv * ov / o), 0, 0;
     0, 0, 1 + 4 * (ρ * ruv + ru * rv) / o, 0;
     0, 0, 0, (1 + 4 * (ρ * ruv + ru * rv) / o) * s ^ 2]

lemma ricci_eq (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hO : ContDiffOn ℝ 2 O U) (hO0 : ∀ p ∈ U, O p ≠ 0)
    (hR0 : ∀ p ∈ U, R p ≠ 0) {x : Fin 4 → ℝ} (hx : x ∈ dom U) (b k : Fin 4) :
    ricci (metric R O) b k x = RicM (O (x 0, x 1)) (pu O (x 0, x 1)) (pv O (x 0, x 1)) (pu (pv O) (x 0, x 1))
      (R (x 0, x 1)) (pu R (x 0, x 1)) (pv R (x 0, x 1)) (pu (pu R) (x 0, x 1)) (pu (pv R) (x 0, x 1))
      (pv (pv R) (x 0, x 1)) (Real.sin (x 2)) b k := by
  have hR1 : ContDiffOn ℝ 1 R U := hR.of_le (by norm_num)
  have hO1 : ContDiffOn ℝ 1 O U := hO.of_le (by norm_num)
  have hRu : ContDiffOn ℝ 1 (pu R) U := by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hR)
  have hRv : ContDiffOn ℝ 1 (pv R) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hR)
  have hOu : ContDiffOn ℝ 1 (pu O) U := by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hO)
  have hOv : ContDiffOn ℝ 1 (pv O) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hO)
  obtain ⟨hp, hs⟩ := hx
  have o0 := hO0 _ hp
  have r0 := hR0 _ hp
  have sR : pv (pu R) (x 0, x 1) = pu (pv R) (x 0, x 1) := (pu_pv hU hR hp).symm
  have sO : pv (pu O) (x 0, x 1) = pu (pv O) (x 0, x 1) := (pu_pv hU hO hp).symm
  unfold ricci
  simp only [pd_christoffel hU hR1 hO0 hR0 (show x ∈ dom U from ⟨hp, hs⟩), christoffel_eq hU hR1 hp o0 r0 hs]
  have a2 := pv_div hU hOu hO1 hp o0
  have a3 := pu_div hU hOv hO1 hp o0
  have b1 := pu_div hU hRu hR1 hp r0
  have b2 := pv_div hU hRu hR1 hp r0
  have b3 := pu_div hU hRv hR1 hp r0
  have b4 := pv_div hU hRv hR1 hp r0
  have c1 := pu_mul_div hU hR1 hRv hO1 hp o0
  have c2 := pv_mul_div hU hR1 hRu hO1 hp o0
  have d2 := deriv_cot hs
  rw [sO] at a2
  rw [sR] at b2 c2
  fin_cases b <;> fin_cases k <;>
    simp [Fin.sum_univ_four, GamF, Gam, RicM, pd0_lift, pd1_lift, pd2_lift, pd3_lift, pd_zero]
  all_goals simp only [a2, a3, b1, b2, b3, b4, c1, c2, d2, pu_const, pv_const]
  all_goals clear a2 a3 b1 b2 b3 b4 c1 c2 d2 sR sO hRu hRv hOu hOv hR1 hO1
  all_goals
    generalize pu (pv O) (x 0, x 1) = ouv at *
    generalize pu (pv R) (x 0, x 1) = ruv at *
    generalize pu (pu R) (x 0, x 1) = ruu at *
    generalize pv (pv R) (x 0, x 1) = rvv at *
    generalize pu O (x 0, x 1) = ou at *
    generalize pv O (x 0, x 1) = ov at *
    generalize pu R (x 0, x 1) = ru at *
    generalize pv R (x 0, x 1) = rv at *
    generalize O (x 0, x 1) = o at *
    generalize R (x 0, x 1) = ρ at *
    generalize Real.sin (x 2) = s at *
    generalize Real.cos (x 2) = c at *
  · field_simp; ring
  · field_simp; ring
  · field_simp; ring
  · field_simp; ring
  · ring
  · ring
  · field_simp; ring
  · field_simp; ring

end ScalarCollapse.Einstein
