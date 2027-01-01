import ScalarCollapse.HalvingDefs

/-!
# Proposition 4, Step 1: the region `r ≥ A`

Structure of the proof (`A = b^4`, `R = 2A`, `δ = 10^4/b^6`, `η = 2·10^5/b^5`, `b ≥ 10^12`):

* `cone_*`: estimates along one cone, `ray_*`: along one ingoing ray, with abstract constants;
* `band`: the mass controls `(r θ)²` in the band `A ≤ r ≤ 2A`;
* `BA`: the bootstrap assumptions at one time (`Z ≤ 2δ` for `r ≥ A`, `v ≤ w`; `m ≤ 8` at `r = R`);
* `BA.theta` (1a), `BA.mu_le` (1b), `BA.src` (1c), `BA.ga_le` (1d): consequences at one time;
* `start`, `boot_Z` (1c), `boot_speed` (1d), `boot_al` (1e), `boot_G` (1f): along the rays;
* `boot_all`: the bootstrap on the compact set `KK`; `far_ray`: rays that start far out.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-! ### Estimates along one cone, with abstract constants -/

section Cone

variable (S : Sol) {u v1 v2 : ℝ}

/-- `X = r θ` along a cone where `Z ≤ d`. -/
private lemma cone_X (hu : 1 ≤ u) (h1 : u < v1) (h12 : v1 ≤ v2) {d : ℝ}
    (hZ : ∀ y ∈ Ioo v1 v2, S.Z u y ≤ d) :
    |S.r u v2 * S.th u v2 - S.r u v1 * S.th u v1| ≤ d * (S.r u v2 - S.r u v1) := by
  have hF : ∀ y ∈ Icc v1 v2, HasDerivAt (fun y => S.r u y * S.th u y)
      (S.lam u y * (S.r u y * S.da u y)) y := fun y hy => S.rth_v hu (h1.trans_le hy.1)
  have hG : ∀ y ∈ Icc v1 v2, HasDerivAt (fun y => d * S.r u y) (d * S.lam u y) y :=
    fun y hy => (S.r_v u y hu (h1.trans_le hy.1)).const_mul d
  have h := abs_sub_le_of_deriv_le h12 (HasDerivAt.continuousOn hF) (HasDerivAt.continuousOn hG)
    (fun y hy => hF y (Ioo_subset_Icc_self hy)) (fun y hy => hG y (Ioo_subset_Icc_self hy))
    (fun y hy => by
      have hl := S.lam_pos u y hu (h1.trans hy.1).le
      have hr := S.r_pos hu (h1.trans hy.1)
      have hz := hZ y hy
      unfold Sol.Z at hz
      rw [abs_mul, abs_mul, abs_of_pos hl, abs_of_pos hr]
      have := mul_le_mul_of_nonneg_left hz hl.le
      linarith)
  calc _ ≤ _ := h
    _ = _ := by ring

/-- `α` along a cone where `Z ≤ d`. -/
private lemma cone_al (hu : 1 ≤ u) (h1 : u < v1) (h12 : v1 ≤ v2) {d : ℝ}
    (hZ : ∀ y ∈ Ioo v1 v2, S.Z u y ≤ d) :
    |S.al u v2 - S.al u v1| ≤ d * (Real.log (S.r u v2) - Real.log (S.r u v1)) := by
  have hF : ∀ y ∈ Icc v1 v2, HasDerivAt (fun y => S.al u y) (S.lam u y * S.da u y) y :=
    fun y hy => S.al_v hu (h1.trans_le hy.1)
  have hG : ∀ y ∈ Icc v1 v2, HasDerivAt (fun y => d * Real.log (S.r u y))
      (d * (S.lam u y / S.r u y)) y :=
    fun y hy => (S.log_r_v hu (h1.trans_le hy.1)).const_mul d
  have h := abs_sub_le_of_deriv_le h12 (HasDerivAt.continuousOn hF) (HasDerivAt.continuousOn hG)
    (fun y hy => hF y (Ioo_subset_Icc_self hy)) (fun y hy => hG y (Ioo_subset_Icc_self hy))
    (fun y hy => by
      have hl := S.lam_pos u y hu (h1.trans hy.1).le
      have hr := S.r_pos hu (h1.trans hy.1)
      have hz := hZ y hy
      unfold Sol.Z at hz
      rw [abs_mul, abs_of_pos hl]
      have h2 : |S.da u y| ≤ d / S.r u y := by
        rw [le_div_iff₀ hr]
        linarith
      calc S.lam u y * |S.da u y| ≤ S.lam u y * (d / S.r u y) :=
            mul_le_mul_of_nonneg_left h2 hl.le
        _ = _ := by ring)
  calc _ ≤ _ := h
    _ = _ := by ring

/-- Lower bound for the growth of the mass. -/
private lemma cone_mass (hu : 1 ≤ u) (h1 : u < v1) (h12 : v1 ≤ v2) {κ : ℝ}
    (hf : ∀ y ∈ Ioo v1 v2, 99 / 100 ≤ S.f u y)
    (hX : ∀ y ∈ Ioo v1 v2, κ ≤ (S.r u y * S.th u y) ^ 2) :
    495 / 1000 * κ * (1 / S.r u v1 - 1 / S.r u v2) ≤ S.m u v2 - S.m u v1 := by
  have hF : ∀ y ∈ Icc v1 v2, HasDerivAt (fun y => S.m u y + 495 / 1000 * κ * (S.r u y)⁻¹)
      (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2 +
        495 / 1000 * κ * (-S.lam u y / S.r u y ^ 2)) y := by
    intro y hy
    have hy' := h1.trans_le hy.1
    exact (S.m_v u y hu hy').add (((S.r_v u y hu hy').inv (S.r_pos hu hy').ne').const_mul _)
  have h := le_of_deriv_nonneg h12 (HasDerivAt.continuousOn hF)
    (fun y hy => hF y (Ioo_subset_Icc_self hy)) (fun y hy => by
      have hy' := h1.trans hy.1
      have hl := S.lam_pos u y hu hy'.le
      have hr := S.r_pos hu hy'
      have h3 := hf y hy
      have h4 := hX y hy
      have h5 : 99 / 100 * κ ≤ S.f u y * (S.r u y * S.th u y) ^ 2 := by
        have h7 := mul_nonneg (sub_nonneg.2 h3) (sq_nonneg (S.r u y * S.th u y))
        linarith
      have h6 : 1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2 +
          495 / 1000 * κ * (-S.lam u y / S.r u y ^ 2) =
          S.lam u y / (2 * S.r u y ^ 2) *
            (S.f u y * (S.r u y * S.th u y) ^ 2 - 99 / 100 * κ) := by
        field_simp
        ring
      rw [h6]
      exact mul_nonneg (by positivity) (by linarith))
  simp only [one_div]
  linarith

/-- Upper bound for the growth of the mass, for `θ² ≤ 2a/r² + 2d`. -/
private lemma cone_mass_up (hu : 1 ≤ u) (h1 : u < v1) (h12 : v1 ≤ v2) {a d : ℝ}
    (hth : ∀ y ∈ Ioo v1 v2, S.th u y ^ 2 ≤ 2 * a / S.r u y ^ 2 + 2 * d) :
    S.m u v2 + a / S.r u v2 - d * S.r u v2 ≤ S.m u v1 + a / S.r u v1 - d * S.r u v1 := by
  have hF : ∀ y ∈ Icc v1 v2, HasDerivAt (fun y => S.m u y + a * (S.r u y)⁻¹ - d * S.r u y)
      (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2 + a * (-S.lam u y / S.r u y ^ 2)
        - d * S.lam u y) y := by
    intro y hy
    have hy' := h1.trans_le hy.1
    exact ((S.m_v u y hu hy').add
      (((S.r_v u y hu hy').inv (S.r_pos hu hy').ne').const_mul _)).sub
      ((S.r_v u y hu hy').const_mul d)
  have h := le_of_deriv_nonpos h12 (HasDerivAt.continuousOn hF)
    (fun y hy => hF y (Ioo_subset_Icc_self hy)) (fun y hy => by
      have hy' := h1.trans hy.1
      have hl := S.lam_pos u y hu hy'.le
      have hr := S.r_pos hu hy'
      have h3 := S.f_le_one hu hy'
      have h4 := hth y hy
      have h5 : S.f u y * S.th u y ^ 2 ≤ S.th u y ^ 2 := by
        have h7 := mul_nonneg (sub_nonneg.2 h3) (sq_nonneg (S.th u y))
        linarith
      have h6 : 1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2 + a * (-S.lam u y / S.r u y ^ 2)
          - d * S.lam u y =
          S.lam u y / 2 * (S.f u y * S.th u y ^ 2 - (2 * a / S.r u y ^ 2 + 2 * d)) := by
        field_simp
        ring
      rw [h6]
      exact mul_nonpos_of_nonneg_of_nonpos (by positivity) (by linarith))
  simp only [div_eq_mul_inv]
  exact h

/-- Growth of `γ` along a cone, for `θ² ≤ 2a/r² + 2d`. -/
private lemma cone_ga (hu : 1 ≤ u) (h1 : u < v1) (h12 : v1 ≤ v2) {a d : ℝ}
    (hth : ∀ y ∈ Ioo v1 v2, S.th u y ^ 2 ≤ 2 * a / S.r u y ^ 2 + 2 * d) :
    Real.log (S.ga u v2) + a / S.r u v2 ^ 2 - 2 * d * Real.log (S.r u v2) ≤
      Real.log (S.ga u v1) + a / S.r u v1 ^ 2 - 2 * d * Real.log (S.r u v1) := by
  have hF : ∀ y ∈ Icc v1 v2, HasDerivAt
      (fun y => Real.log (S.ga u y) + a * (S.r u y ^ 2)⁻¹ - 2 * d * Real.log (S.r u y))
      (S.lam u y * S.th u y ^ 2 / S.r u y - 2 * a * S.lam u y / S.r u y ^ 3
        - 2 * d * (S.lam u y / S.r u y)) y := by
    intro y hy
    have hy' := h1.trans_le hy.1
    have hr := (S.r_pos hu hy').ne'
    refine (((S.log_ga_v hu hy').add
      ((((S.r_v u y hu hy').fun_pow 2).inv (pow_ne_zero 2 hr)).const_mul a)).sub
      ((S.log_r_v hu hy').const_mul (2 * d))).congr_deriv ?_
    field_simp
    ring
  have h := le_of_deriv_nonpos h12 (HasDerivAt.continuousOn hF)
    (fun y hy => hF y (Ioo_subset_Icc_self hy)) (fun y hy => by
      have hy' := h1.trans hy.1
      have hl := S.lam_pos u y hu hy'.le
      have hr := S.r_pos hu hy'
      have h4 := hth y hy
      have h6 : S.lam u y * S.th u y ^ 2 / S.r u y - 2 * a * S.lam u y / S.r u y ^ 3
          - 2 * d * (S.lam u y / S.r u y) =
          S.lam u y / S.r u y * (S.th u y ^ 2 - (2 * a / S.r u y ^ 2 + 2 * d)) := by
        field_simp
        ring
      rw [h6]
      exact mul_nonpos_of_nonneg_of_nonpos (by positivity) (by linarith))
  simp only [div_eq_mul_inv]
  exact h

end Cone

/-! ### Estimates along one ingoing ray, with abstract constants -/

section Ray

variable (S : Sol) {u0 u v : ℝ}

private lemma ray_sub (hu0 : 1 ≤ u0) (huv : u ≤ v) : Icc u0 u ⊆ Icc 1 v :=
  fun _ hx => ⟨hu0.trans hx.1, hx.2.trans huv⟩

/-- `Z ≤ d` is preserved along a ray, if `2μ/f ≤ 1/10` and `|S| ≤ 0.9 d`. -/
private lemma ray_Z (hu0 : 1 ≤ u0) (h0 : u0 ≤ u) (huv : u < v) {d : ℝ} (hd : 0 ≤ d)
    (hmu : ∀ x ∈ Ioo u0 u, 2 * S.mu x v / S.f x v ≤ 1 / 10)
    (hS : ∀ x ∈ Ioo u0 u, |S.Src x v| ≤ 9 / 10 * d)
    (hZ : S.Z u0 v ≤ d) : S.Z u v ≤ d := by
  have hsub := ray_sub (v := v) hu0 huv.le
  have hc : ContinuousOn (fun x => S.r x v * S.da x v) (Icc u0 u) :=
    ((contOn_u S.cont_r v).mul (contOn_u S.cont_da v)).mono hsub
  have hZeq : ∀ x ∈ Icc u0 u, S.Z x v = |S.r x v * S.da x v| := by
    intro x hx
    have hr := S.r_pos (hu0.trans hx.1) (hx.2.trans_lt huv)
    unfold Sol.Z
    rw [abs_mul, abs_of_pos hr]
  have key := abs_barrier (F := fun x => S.r x v * S.da x v) (G := fun _ => d) (G' := fun _ => 0)
    hc continuousOn_const
    (fun x hx => S.rda_u (hu0.trans_lt hx.1) (hx.2.trans huv))
    (fun x _ => hasDerivAt_const x d)
    (by rw [← hZeq u0 (left_mem_Icc.2 h0)]; exact hZ)
    (fun x hx hlt => by
      have h1 := hu0.trans_lt hx.1
      have h2 := hx.2.trans huv
      have hr := S.r_pos h1.le h2
      have hn := S.nu_neg x v h1.le h2.le
      have h3 := hmu x hx
      have h4 := (abs_le.1 (hS x hx)).2
      have h5 : 0 ≤ -S.nu x v / S.r x v := div_nonneg (by linarith) hr.le
      refine mul_nonpos_of_nonneg_of_nonpos h5 ?_
      have h6 : 9 / 10 * (S.r x v * S.da x v) ≤
          (1 - 2 * S.mu x v / S.f x v) * (S.r x v * S.da x v) :=
        mul_le_mul_of_nonneg_right (by linarith) (by linarith)
      have h7 : 9 / 10 * d ≤ 9 / 10 * (S.r x v * S.da x v) := by linarith
      linarith)
    (fun x hx hlt => by
      have h1 := hu0.trans_lt hx.1
      have h2 := hx.2.trans huv
      have hr := S.r_pos h1.le h2
      have hn := S.nu_neg x v h1.le h2.le
      have h3 := hmu x hx
      have h4 := (abs_le.1 (hS x hx)).1
      have h5 : 0 ≤ -S.nu x v / S.r x v := div_nonneg (by linarith) hr.le
      rw [← mul_neg]
      refine mul_nonpos_of_nonneg_of_nonpos h5 ?_
      have h6 : 9 / 10 * (-(S.r x v * S.da x v)) ≤
          (1 - 2 * S.mu x v / S.f x v) * (-(S.r x v * S.da x v)) :=
        mul_le_mul_of_nonneg_right (by linarith) (by linarith)
      have h7 : 9 / 10 * d ≤ 9 / 10 * (-(S.r x v * S.da x v)) := by linarith
      linarith)
  rw [hZeq u (right_mem_Icc.2 h0)]
  exact key u (right_mem_Icc.2 h0)

/-- Derivative of `√r` along a ray, compared with the exterior time. -/
private lemma sqrt_speed (hR : S.RInf) {R : ℝ} (hR0 : 0 < R) (hu : 1 ≤ u) (huv : u < v)
    (hg : S.ga u v ≤ 101 / 100 * √(S.r u v / R) * S.ga u (S.V u R)) :
    -(51 / 100 * S.ga u (S.V u R) / √R) < S.nu u v / (2 * √(S.r u v)) := by
  have hr := S.r_pos hu huv
  have h1 := S.neg_nu_le_ga hu huv
  have h2 := S.ga_pos hu (S.lt_V hR hu hR0)
  have hsr : 0 < √(S.r u v) := Real.sqrt_pos.2 hr
  have hsR : 0 < √R := Real.sqrt_pos.2 hR0
  rw [Real.sqrt_div hr.le] at hg
  have h3 : -S.nu u v / (2 * √(S.r u v)) ≤ 505 / 1000 * S.ga u (S.V u R) / √R := by
    rw [div_le_iff₀ (by positivity)]
    calc -S.nu u v ≤ S.ga u v := h1
      _ ≤ _ := hg
      _ = _ := by field_simp; ring
  have h4 : 505 / 1000 * S.ga u (S.V u R) / √R < 51 / 100 * S.ga u (S.V u R) / √R := by
    rw [div_lt_div_iff_of_pos_right hsR]
    linarith
  rw [neg_div] at h3
  linarith

/-- (1d) for one ray that stays in the region where `γ ≤ 1.01 √(r/R) γ_R`. -/
private lemma ray_speed (hR : S.RInf) {R : ℝ} (hR0 : 0 < R) (hu0 : 1 ≤ u0) (h0 : u0 ≤ u)
    (huv : u < v)
    (hg : ∀ x ∈ Ioo u0 u, S.ga x v ≤ 101 / 100 * √(S.r x v / R) * S.ga x (S.V x R)) :
    √(S.r u0 v) ≤ √(S.r u v) + 51 / 100 * (S.tau R u - S.tau R u0) / √R := by
  have hsub := ray_sub (v := v) hu0 huv.le
  have hc1 : ContinuousOn (fun x => √(S.r x v)) (Icc u0 u) :=
    ((contOn_u S.cont_r v).mono hsub).sqrt
  have hc2 : ContinuousOn (fun x => 51 / 100 * S.tau R x / √R) (Icc u0 u) :=
    ((continuousOn_const.mul (S.contOn_tau hR hR0)).div_const _).mono
      (fun x hx => hu0.trans hx.1)
  have h := le_of_deriv_nonneg (F := fun x => √(S.r x v) + 51 / 100 * S.tau R x / √R)
    (F' := fun x => S.nu x v / (2 * √(S.r x v)) + 51 / 100 * S.ga x (S.V x R) / √R)
    h0 (hc1.add hc2)
    (fun x hx => (S.sqrt_r_u (hu0.trans_lt hx.1) (hx.2.trans huv)).add
      (((S.tau_deriv hR hR0 (hu0.trans_lt hx.1)).const_mul _).div_const _))
    (fun x hx => by
      have := sqrt_speed S hR hR0 (hu0.trans hx.1.le) (hx.2.trans huv) (hg x hx)
      linarith)
  have h2 : 51 / 100 * (S.tau R u - S.tau R u0) / √R =
      51 / 100 * S.tau R u / √R - 51 / 100 * S.tau R u0 / √R := by ring
  rw [h2]
  linarith

/-- (1e) along the ray: the change of `α`, compared with an explicit function of `r`. -/
private lemma ray_al (hu0 : 1 ≤ u0) (h0 : u0 ≤ u) (huv : u < v) {B C D E : ℝ}
    (hC : 0 ≤ C) (hD : 0 ≤ D)
    (hth : ∀ x ∈ Ioo u0 u, |S.th x v| ≤ B / S.r x v + E)
    (hq : ∀ x ∈ Ioo u0 u, S.q x v ≤ C / S.r x v ^ 2 + D / S.r x v) :
    |S.al u v - S.al u0 v| ≤
      B * C / 2 * (1 / S.r u v ^ 2 - 1 / S.r u0 v ^ 2) +
        (C * E + B * D) * (1 / S.r u v - 1 / S.r u0 v) +
        D * E * (Real.log (S.r u0 v) - Real.log (S.r u v)) := by
  have hsub := ray_sub (v := v) hu0 huv.le
  have hr0 : ∀ x ∈ Icc u0 u, S.r x v ≠ 0 := fun x hx =>
    (S.r_pos (hu0.trans hx.1) (hx.2.trans_lt huv)).ne'
  have hcr : ContinuousOn (fun x => S.r x v) (Icc u0 u) := (contOn_u S.cont_r v).mono hsub
  have hsub' : Icc u0 u ⊆ Ico 1 v := fun x hx => ⟨hu0.trans hx.1, hx.2.trans_lt huv⟩
  have hcF : ContinuousOn (fun x => S.al x v) (Icc u0 u) :=
    ((contOn_u' S.cont_phi v).mono hsub').add ((contOn_u S.cont_th v).mono hsub)
  have hcG : ContinuousOn (fun x => B * C / 2 * (S.r x v ^ 2)⁻¹ + (C * E + B * D) * (S.r x v)⁻¹
      - D * E * Real.log (S.r x v)) (Icc u0 u) :=
    ((continuousOn_const.mul ((hcr.pow 2).inv₀ (fun x hx => pow_ne_zero 2 (hr0 x hx)))).add
      (continuousOn_const.mul (hcr.inv₀ hr0))).sub (continuousOn_const.mul (hcr.log hr0))
  have h := abs_sub_le_of_deriv_le h0 hcF hcG
    (fun x hx => S.al_u (hu0.trans_lt hx.1) (hx.2.trans huv))
    (G' := fun x => -S.nu x v * ((C / S.r x v ^ 2 + D / S.r x v) * (B / S.r x v + E)))
    (fun x hx => by
      have h1 := hu0.trans_lt hx.1
      have h2 := hx.2.trans huv
      have hr := (S.r_pos h1.le h2).ne'
      have hd := S.r_u x v h1 h2
      refine ((((hd.fun_pow 2).inv (pow_ne_zero 2 hr)).const_mul (B * C / 2)).add
        ((hd.inv hr).const_mul (C * E + B * D))).sub
        ((hd.log hr).const_mul (D * E)) |>.congr_deriv ?_
      field_simp
      ring)
    (fun x hx => by
      have h1 := hu0.trans_lt hx.1
      have h2 := hx.2.trans huv
      have hr := S.r_pos h1.le h2
      have hn := S.nu_neg x v h1.le h2.le
      have hq0 := S.q_nonneg h1.le h2
      rw [abs_mul, abs_mul, abs_of_nonneg hq0, abs_of_pos (by linarith : 0 < -S.nu x v), mul_assoc]
      refine mul_le_mul_of_nonneg_left ?_ (by linarith)
      exact mul_le_mul (hq x hx) (hth x hx) (abs_nonneg _) (by positivity))
  simp only [one_div]
  calc _ ≤ _ := h
    _ = _ := by ring

/-- The pointwise inequality behind (1f). -/
private lemma ledger_pt {x f a b g e : ℝ} (hx : 0 ≤ x) (hf : 0 < f) (hf1 : f ≤ 1) (hg : 0 < g)
    (ha : |a| ≤ e) :
    1 / 2 * Real.exp (-x) * f ^ 2 * (a ^ 2 - b ^ 2) * g ≤ 1 / 2 * e ^ 2 * g := by
  have ha2 : a ^ 2 ≤ e ^ 2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) ha 2
  have hE0 : 0 < Real.exp (-x) := Real.exp_pos _
  have hE1 : Real.exp (-x) ≤ 1 := Real.exp_le_one_iff.2 (by linarith)
  have hf2 : f ^ 2 ≤ 1 := pow_le_one₀ hf.le hf1
  have hw0 : 0 ≤ Real.exp (-x) * f ^ 2 := by positivity
  have hw1 : Real.exp (-x) * f ^ 2 ≤ 1 := by
    calc Real.exp (-x) * f ^ 2 ≤ 1 * 1 := mul_le_mul hE1 hf2 (by positivity) zero_le_one
      _ = 1 := one_mul 1
  have h3 : Real.exp (-x) * f ^ 2 * (a ^ 2 - b ^ 2) ≤ Real.exp (-x) * f ^ 2 * e ^ 2 :=
    mul_le_mul_of_nonneg_left (by linarith [sq_nonneg b]) hw0
  have h4 : Real.exp (-x) * f ^ 2 * e ^ 2 ≤ 1 * e ^ 2 :=
    mul_le_mul_of_nonneg_right hw1 (sq_nonneg e)
  have h5 := mul_le_mul_of_nonneg_right (h3.trans h4) hg.le
  linarith

/-- (1f): growth of the ledger while `|ᾱ| ≤ e` at `r = R`. -/
private lemma ledger (hR : S.RInf) {R : ℝ} (hR0 : 0 < R) (hu0 : 1 ≤ u0) (h0 : u0 ≤ u) {c e : ℝ}
    (hal : ∀ x ∈ Ioo u0 u, |S.al x (S.V x R) - c| ≤ e) :
    S.Gled R c u ≤ S.Gled R c u0 + 1 / 2 * e ^ 2 * (S.tau R u - S.tau R u0) := by
  have hsub : Icc u0 u ⊆ Ici 1 := fun x hx => hu0.trans hx.1
  have hc1 : ContinuousOn (S.Gled R c) (Icc u0 u) := (Sol.contOn_Gled hR hR0 c).mono hsub
  have hc2 : ContinuousOn (S.tau R) (Icc u0 u) := (S.contOn_tau hR hR0).mono hsub
  have hd1 : ∀ x ∈ Ioo u0 u, HasDerivAt (S.Gled R c)
      (1 / 2 * Real.exp (-(S.phi x (S.V x R) - c) ^ 2) * S.f x (S.V x R) ^ 2 *
        ((S.al x (S.V x R) - c) ^ 2 - (S.be x (S.V x R) - c) ^ 2) * S.ga x (S.V x R)) x :=
    fun x hx => Sol.Gled_deriv hR hR0 c (hu0.trans_lt hx.1)
  have hd2 : ∀ x ∈ Ioo u0 u, HasDerivAt (fun x => 1 / 2 * e ^ 2 * S.tau R x)
      (1 / 2 * e ^ 2 * S.ga x (S.V x R)) x :=
    fun x hx => (S.tau_deriv hR hR0 (hu0.trans_lt hx.1)).const_mul _
  have hc3 : ContinuousOn (fun x => 1 / 2 * e ^ 2 * S.tau R x) (Icc u0 u) :=
    continuousOn_const.mul hc2
  have hpt : ∀ x ∈ Ioo u0 u,
      1 / 2 * Real.exp (-(S.phi x (S.V x R) - c) ^ 2) * S.f x (S.V x R) ^ 2 *
        ((S.al x (S.V x R) - c) ^ 2 - (S.be x (S.V x R) - c) ^ 2) * S.ga x (S.V x R) -
      1 / 2 * e ^ 2 * S.ga x (S.V x R) ≤ 0 := by
    intro x hx
    have h1 := hu0.trans_lt hx.1
    have hlt := S.lt_V hR h1.le hR0
    exact sub_nonpos.2 (ledger_pt (sq_nonneg _) (S.f_pos' h1.le hlt) (S.f_le_one h1.le hlt)
      (S.ga_pos h1.le hlt) (hal x hx))
  have h := le_of_deriv_nonpos h0 (hc1.sub hc3) (fun x hx => (hd1 x hx).sub (hd2 x hx)) hpt
  have h' : S.Gled R c u - 1 / 2 * e ^ 2 * S.tau R u ≤
      S.Gled R c u0 - 1 / 2 * e ^ 2 * S.tau R u0 := h
  linarith

end Ray

/-! ### One cone in the band `A ≤ r ≤ 2A` -/

/-- `X = r θ` in the band `A ≤ r ≤ 2A`, where the mass is at most `M` and `Z ≤ d`. -/
private lemma band (S : Sol) (hR : S.RInf) {u A d M : ℝ} (hu : 1 ≤ u) (hA : 0 < A) (hd : 0 ≤ d)
    (hZ : ∀ y, u < y → A ≤ S.r u y → y ≤ S.V u (2 * A) → S.Z u y ≤ d)
    (hM : S.m u (S.V u (2 * A)) ≤ M) (hMA : 2 * M ≤ 1 / 100 * A)
    {y : ℝ} (hy1 : S.V u A ≤ y) (hy2 : y ≤ S.V u (2 * A)) :
    (S.r u y * S.th u y) ^ 2 ≤ 2 * (2000 / 495 * (M * A)) + 2 * (d * A) ^ 2 := by
  have h2A : 0 < 2 * A := by linarith
  have rA : S.r u (S.V u A) = A := S.r_V hR hu hA.le
  have rR : S.r u (S.V u (2 * A)) = 2 * A := S.r_V hR hu h2A.le
  have hVA : u < S.V u A := S.lt_V hR hu hA
  have hAR : S.V u A ≤ S.V u (2 * A) := S.V_mono hR hu hA.le (by linarith)
  set v1 := S.V u A with hv1
  set v2 := S.V u (2 * A) with hv2
  have hrA : ∀ z, v1 ≤ z → A ≤ S.r u z := fun z hz => by
    rw [← rA]; exact S.r_le_v hu hVA.le hz
  have hrR : ∀ z, v1 ≤ z → z ≤ v2 → S.r u z ≤ 2 * A := fun z hz hz2 => by
    rw [← rR]; exact S.r_le_v hu (hVA.le.trans hz) hz2
  have hZ' : ∀ z, v1 ≤ z → z ≤ v2 → S.Z u z ≤ d := fun z hz hz2 =>
    hZ z (hVA.trans_le hz) (hrA z hz) hz2
  -- the oscillation of `X` in the band
  have hosc : ∀ z ∈ Ioo v1 v2, |S.r u z * S.th u z - S.r u y * S.th u y| ≤ d * A := by
    intro z hz
    have ry1 := hrA y hy1
    have ry2 := hrR y hy1 hy2
    have rz1 := hrA z hz.1.le
    have rz2 := hrR z hz.1.le hz.2.le
    rcases le_total y z with h | h
    · have h1 := cone_X S hu (hVA.trans_le hy1) h (d := d)
        (fun t ht => hZ' t (hy1.trans ht.1.le) (ht.2.le.trans hz.2.le))
      exact h1.trans (mul_le_mul_of_nonneg_left (by linarith) hd)
    · have h1 := cone_X S hu (hVA.trans hz.1) h (d := d)
        (fun t ht => hZ' t (hz.1.le.trans ht.1.le) (ht.2.le.trans hy2))
      rw [abs_sub_comm]
      exact h1.trans (mul_le_mul_of_nonneg_left (by linarith) hd)
  have hf : ∀ z ∈ Ioo v1 v2, 99 / 100 ≤ S.f u z := by
    intro z hz
    have hz1 := hVA.trans hz.1
    have hr := S.r_pos hu hz1
    have h1 : S.m u z ≤ M := (S.m_mono_v hu hz1.le hz.2.le).trans hM
    have h2 := hrA z hz.1.le
    have h3 : S.mu u z ≤ 1 / 100 := by
      unfold Sol.mu
      rw [div_le_iff₀ hr]
      linarith
    rw [S.f_eq]
    linarith
  have hX : ∀ z ∈ Ioo v1 v2,
      1 / 2 * (S.r u y * S.th u y) ^ 2 - (d * A) ^ 2 ≤ (S.r u z * S.th u z) ^ 2 := by
    intro z hz
    have h1 : (S.r u z * S.th u z - S.r u y * S.th u y) ^ 2 ≤ (d * A) ^ 2 :=
      sq_le_sq.2 ((hosc z hz).trans (le_abs_self _))
    linarith [sq_nonneg (2 * (S.r u z * S.th u z) - S.r u y * S.th u y),
      sq_nonneg (S.r u y * S.th u y - 2 * (S.r u z * S.th u z))]
  have h := cone_mass S hu hVA hAR hf hX
  rw [rA, rR] at h
  have hm := S.m_nonneg hu hVA.le
  have h1 : 1 / A - 1 / (2 * A) = 1 / (2 * A) := by
    field_simp
    ring
  rw [h1] at h
  have h2 : 495 / 1000 * (1 / 2 * (S.r u y * S.th u y) ^ 2 - (d * A) ^ 2) * (1 / (2 * A)) ≤ M := by
    linarith
  rw [mul_one_div, div_le_iff₀ h2A] at h2
  linarith

/-! ### The numbers `b` and `δ = 10^4/b^6` -/

private lemma b_facts {b : ℝ} (hb : 10 ^ 12 ≤ b) :
    0 < b ∧ 10 ^ 48 ≤ b ^ 4 ∧ 0 < 10 ^ 4 / b ^ 6 ∧ 10 ^ 4 / b ^ 6 * b ^ 4 ≤ 1 / 10 ^ 20 ∧
      10 ^ 4 / b ^ 6 ≤ 1 / 10 ^ 60 := by
  have hb0 : 0 < b := lt_of_lt_of_le (by norm_num) hb
  have h2 : (10:ℝ) ^ 24 ≤ b ^ 2 := by
    calc (10:ℝ) ^ 24 = (10 ^ 12) ^ 2 := by norm_num
      _ ≤ b ^ 2 := pow_le_pow_left₀ (by norm_num) hb 2
  have h4 : (10:ℝ) ^ 48 ≤ b ^ 4 := by
    calc (10:ℝ) ^ 48 = (10 ^ 12) ^ 4 := by norm_num
      _ ≤ b ^ 4 := pow_le_pow_left₀ (by norm_num) hb 4
  have h6 : (10:ℝ) ^ 72 ≤ b ^ 6 := by
    calc (10:ℝ) ^ 72 = (10 ^ 12) ^ 6 := by norm_num
      _ ≤ b ^ 6 := pow_le_pow_left₀ (by norm_num) hb 6
  have hb6 : 0 < b ^ 6 := by positivity
  refine ⟨hb0, h4, by positivity, ?_, ?_⟩
  · have : 10 ^ 4 / b ^ 6 * b ^ 4 = 10 ^ 4 / b ^ 2 := by
      field_simp
    rw [this, div_le_div_iff₀ (by positivity) (by positivity)]
    linarith
  · rw [div_le_div_iff₀ hb6 (by positivity)]
    linarith

/-! ### One cone under the bootstrap assumptions: (1a)-(1d) -/

/-- The bootstrap assumptions at one time `u`, on the part `v ≤ w` of the cone `C_u`. -/
private structure BA (S : Sol) (b w u : ℝ) : Prop where
  hZ : ∀ v, u < v → v ≤ w → b ^ 4 ≤ S.r u v → S.Z u v ≤ 2 * (10 ^ 4 / b ^ 6)
  hm : S.m u (S.V u (2 * b ^ 4)) ≤ 8
  hw : S.V u (2 * b ^ 4) ≤ w

section Time

variable {S : Sol} {b w u v : ℝ}

/-- (1a) -/
private lemma BA.theta (h : BA S b w u) (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu : 1 ≤ u)
    (huv : u < v) (hvw : v ≤ w) (hr : b ^ 4 ≤ S.r u v) :
    |S.th u v| ≤ 9 * b ^ 2 / S.r u v + 2 * (10 ^ 4 / b ^ 6) := by
  obtain ⟨hb0, hA, hd0, hdA, -⟩ := b_facts hb
  set d : ℝ := 10 ^ 4 / b ^ 6 with hd
  have hA0 : 0 < b ^ 4 := by positivity
  have hr0 : 0 < S.r u v := hA0.trans_le hr
  have hVA : u < S.V u (b ^ 4) := S.lt_V hR hu hA0
  have rA : S.r u (S.V u (b ^ 4)) = b ^ 4 := S.r_V hR hu hA0.le
  have hVv : S.V u (b ^ 4) ≤ v := (S.V_le_iff hR hu huv.le hA0.le).2 hr
  have hAR : S.V u (b ^ 4) ≤ S.V u (2 * b ^ 4) := S.V_mono hR hu hA0.le (by linarith)
  -- the value at `r = A`
  have h1 := band S hR hu hA0 (d := 2 * d) (M := 8) (by linarith)
    (fun y hy1 hy2 hy3 => h.hZ y hy1 (hy3.trans h.hw) hy2) h.hm (by linarith) le_rfl hAR
  have hdA2 : (2 * d * b ^ 4) ^ 2 ≤ 1 := by
    have e1 : 0 ≤ 2 * d * b ^ 4 := by positivity
    exact pow_le_one₀ e1 (by linarith)
  have h2 : (S.r u (S.V u (b ^ 4)) * S.th u (S.V u (b ^ 4))) ^ 2 ≤ (9 * b ^ 2) ^ 2 := by
    have e2 : (9 * b ^ 2) ^ 2 = 81 * b ^ 4 := by ring
    rw [e2]
    linarith
  have h3 : |S.r u (S.V u (b ^ 4)) * S.th u (S.V u (b ^ 4))| ≤ 9 * b ^ 2 :=
    abs_le_of_sq_le_sq h2 (by positivity)
  -- from `r = A` to the point
  have h4 := cone_X S hu hVA hVv (d := 2 * d) (fun y hy =>
    h.hZ y (hVA.trans hy.1) (hy.2.le.trans hvw) (by
      rw [← rA]; exact S.r_le_v hu hVA.le hy.1.le))
  rw [rA] at h4 h3
  have h5 : |S.r u v * S.th u v| ≤ 9 * b ^ 2 + 2 * d * S.r u v := by
    have e3 := abs_sub_abs_le_abs_sub (S.r u v * S.th u v) (b ^ 4 * S.th u (S.V u (b ^ 4)))
    have e4 : 0 ≤ 2 * d * b ^ 4 := by positivity
    linarith
  rw [abs_mul, abs_of_pos hr0] at h5
  have h6 : 9 * b ^ 2 / S.r u v + 2 * d = (9 * b ^ 2 + 2 * d * S.r u v) / S.r u v := by
    field_simp
  rw [h6, le_div_iff₀ hr0]
  linarith

/-- `θ² ≤ 162 b⁴/r² + 8 δ²` -/
private lemma BA.theta_sq (h : BA S b w u) (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu : 1 ≤ u)
    (huv : u < v) (hvw : v ≤ w) (hr : b ^ 4 ≤ S.r u v) :
    S.th u v ^ 2 ≤ 2 * (81 * b ^ 4) / S.r u v ^ 2 + 2 * (4 * (10 ^ 4 / b ^ 6) ^ 2) := by
  have h1 := h.theta hb hR hu huv hvw hr
  set x := 9 * b ^ 2 / S.r u v with hx
  set y := 2 * (10 ^ 4 / b ^ 6) with hy
  have h2 : S.th u v ^ 2 ≤ (x + y) ^ 2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) h1 2
  have h3 : 2 * (81 * b ^ 4) / S.r u v ^ 2 = 2 * x ^ 2 := by
    rw [hx, div_pow]
    ring
  have h4 : 2 * (4 * (10 ^ 4 / b ^ 6) ^ 2) = 2 * y ^ 2 := by
    rw [hy]
    ring
  rw [h3, h4]
  linarith [sq_nonneg (x - y)]

/-- (1b) -/
private lemma BA.mu_le (h : BA S b w u) (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu : 1 ≤ u)
    (huv : u < v) (hvw : v ≤ w) (hr : b ^ 4 ≤ S.r u v) :
    S.mu u v ≤ 98 / S.r u v + 8 * (10 ^ 4 / b ^ 6) ^ 2 := by
  obtain ⟨hb0, hA, hd0, -, -⟩ := b_facts hb
  have hA0 : 0 < b ^ 4 := by positivity
  have h2A : 0 < 2 * b ^ 4 := by positivity
  have hr0 : 0 < S.r u v := hA0.trans_le hr
  have key : S.m u v ≤ 49 + 4 * (10 ^ 4 / b ^ 6) ^ 2 * S.r u v := by
    rcases le_total (S.r u v) (2 * b ^ 4) with h1 | h1
    · have h2 : v ≤ S.V u (2 * b ^ 4) := (S.le_V_iff hR hu huv.le h2A.le).2 h1
      have h3 := (S.m_mono_v hu huv.le h2).trans h.hm
      have h4 : 0 ≤ 4 * (10 ^ 4 / b ^ 6) ^ 2 * S.r u v := by positivity
      linarith
    · have h2 : S.V u (2 * b ^ 4) ≤ v := (S.V_le_iff hR hu huv.le h2A.le).2 h1
      have hlt := S.lt_V hR hu h2A
      have rR := S.r_V hR hu h2A.le
      have h3 := cone_mass_up S hu hlt h2 (a := 81 * b ^ 4) (d := 4 * (10 ^ 4 / b ^ 6) ^ 2)
        (fun y hy => h.theta_sq hb hR hu (hlt.trans hy.1) (hy.2.le.trans hvw) (by
          have := S.r_le_v hu hlt.le hy.1.le
          rw [rR] at this
          linarith))
      rw [rR] at h3
      have h4 : 81 * b ^ 4 / (2 * b ^ 4) = 81 / 2 := by
        field_simp
      rw [h4] at h3
      have h5 : 0 ≤ 81 * b ^ 4 / S.r u v := by positivity
      have h6 : 0 ≤ 4 * (10 ^ 4 / b ^ 6) ^ 2 * (2 * b ^ 4) := by positivity
      have h7 := h.hm
      linarith
  unfold Sol.mu
  have h6 : 98 / S.r u v + 8 * (10 ^ 4 / b ^ 6) ^ 2 =
      (98 + 8 * (10 ^ 4 / b ^ 6) ^ 2 * S.r u v) / S.r u v := by
    field_simp
  rw [h6, div_le_div_iff_of_pos_right hr0]
  linarith

/-- `μ ≤ 1/1000` for `r ≥ A`. -/
private lemma BA.mu_small (h : BA S b w u) (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu : 1 ≤ u)
    (huv : u < v) (hvw : v ≤ w) (hr : b ^ 4 ≤ S.r u v) : S.mu u v ≤ 1 / 1000 := by
  obtain ⟨hb0, hA, hd0, -, hd1⟩ := b_facts hb
  have h1 := h.mu_le hb hR hu huv hvw hr
  have hA0 : 0 < b ^ 4 := by positivity
  have hr0 : 0 < S.r u v := hA0.trans_le hr
  have h2 : 98 / S.r u v ≤ 1 / 10000 := by
    rw [div_le_div_iff₀ hr0 (by norm_num)]
    linarith
  have h3 : (10 ^ 4 / b ^ 6) ^ 2 ≤ 1 / 100000 := by
    calc (10 ^ 4 / b ^ 6) ^ 2 ≤ (1 / 10 ^ 60) ^ 2 := pow_le_pow_left₀ hd0.le hd1 2
      _ ≤ 1 / 100000 := by norm_num
  linarith

/-- (1c), the source term and the factor in (E5). -/
private lemma BA.src (h : BA S b w u) (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu : 1 ≤ u)
    (huv : u < v) (hvw : v ≤ w) (hr : b ^ 4 ≤ S.r u v) :
    2 * S.mu u v / S.f u v ≤ 1 / 10 ∧ |S.Src u v| ≤ 9 / 10 * (10 ^ 4 / b ^ 6) := by
  obtain ⟨hb0, hA, hd0, -, hd1⟩ := b_facts hb
  have h1 := h.theta hb hR hu huv hvw hr
  have h2 := h.mu_le hb hR hu huv hvw hr
  have h3 := h.mu_small hb hR hu huv hvw hr
  have hmu0 := S.mu_nonneg hu huv.le
  have hA0 : 0 < b ^ 4 := by positivity
  have hr0 : 0 < S.r u v := hA0.trans_le hr
  have hf : 999 / 1000 ≤ S.f u v := by rw [S.f_eq]; linarith
  have hf0 : 0 < S.f u v := by linarith
  refine ⟨?_, ?_⟩
  · rw [div_le_iff₀ hf0]
    linarith
  -- everything in terms of `s = 1/b²`
  set s : ℝ := 1 / b ^ 2 with hs
  have hs0 : 0 < s := by positivity
  have hs1 : s ≤ 1 / 10 ^ 20 := by
    rw [hs, div_le_div_iff₀ (by positivity) (by positivity)]
    have : (10:ℝ) ^ 24 ≤ b ^ 2 := by
      calc (10:ℝ) ^ 24 = (10 ^ 12) ^ 2 := by norm_num
        _ ≤ b ^ 2 := pow_le_pow_left₀ (by norm_num) hb 2
    linarith
  have hds : 10 ^ 4 / b ^ 6 = 10 ^ 4 * s ^ 3 := by
    rw [hs]
    field_simp
  have hs2 : s ^ 2 ≤ 1 / 10 ^ 40 := by
    calc s ^ 2 ≤ (1 / 10 ^ 20) ^ 2 := pow_le_pow_left₀ hs0.le hs1 2
      _ = 1 / 10 ^ 40 := by norm_num
  have hrs : 1 / S.r u v ≤ s ^ 2 := by
    have e : s ^ 2 = 1 / b ^ 4 := by
      rw [hs]
      field_simp
    rw [e]
    exact one_div_le_one_div_of_le hA0 hr
  -- `|θ| ≤ 9.1 s`
  have ht : |S.th u v| ≤ 91 / 10 * s := by
    have e1 : 9 * b ^ 2 / S.r u v ≤ 9 * s := by
      have e2 : 9 * b ^ 2 / S.r u v = 9 * b ^ 2 * (1 / S.r u v) := by ring
      have e3 : 9 * s = 9 * b ^ 2 * s ^ 2 := by
        rw [hs]
        field_simp
      rw [e2, e3]
      exact mul_le_mul_of_nonneg_left hrs (by positivity)
    have e4 : 2 * (10 ^ 4 * s ^ 3) ≤ 1 / 10 * s := by
      have : s ^ 3 = s ^ 2 * s := by ring
      rw [this]
      have := mul_le_mul_of_nonneg_right hs2 hs0.le
      linarith
    rw [hds] at h1
    linarith
  -- `μ ≤ 98.3 s²`
  have hm : S.mu u v ≤ 983 / 10 * s ^ 2 := by
    have e1 : 98 / S.r u v = 98 * (1 / S.r u v) := by ring
    have e2 : 8 * (10 ^ 4 * s ^ 3) ^ 2 ≤ 3 / 10 * s ^ 2 := by
      have e3 : 8 * (10 ^ 4 * s ^ 3) ^ 2 = 8 * 10 ^ 8 * (s ^ 2 * s ^ 2) * s ^ 2 := by ring
      have e4 : s ^ 2 * s ^ 2 ≤ 1 / 10 ^ 40 * (1 / 10 ^ 40) :=
        mul_le_mul hs2 hs2 (by positivity) (by positivity)
      rw [e3]
      refine mul_le_mul_of_nonneg_right ?_ (by positivity)
      linarith
    rw [e1, hds] at h2
    linarith
  have ht2 : S.th u v ^ 2 ≤ 83 * s ^ 2 := by
    have : S.th u v ^ 2 ≤ (91 / 10 * s) ^ 2 := by
      rw [← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) ht 2
    linarith [sq_nonneg s]
  have h5 : |S.th u v ^ 2 - 3 * S.mu u v| ≤ 295 * s ^ 2 := by
    rw [abs_le]
    constructor
    · linarith [sq_nonneg (S.th u v), sq_nonneg s]
    · linarith [sq_nonneg s]
  unfold Sol.Src
  rw [abs_div, abs_mul, abs_of_pos hf0, div_le_iff₀ hf0, hds]
  have h6 : |S.th u v| * |S.th u v ^ 2 - 3 * S.mu u v| ≤ 91 / 10 * s * (295 * s ^ 2) :=
    mul_le_mul ht h5 (abs_nonneg _) (by positivity)
  have h7 : 9 / 10 * (10 ^ 4 * s ^ 3) * (999 / 1000) ≤ 9 / 10 * (10 ^ 4 * s ^ 3) * S.f u v :=
    mul_le_mul_of_nonneg_left hf (by positivity)
  have h8 : 0 ≤ s ^ 3 := by positivity
  have h9 : 91 / 10 * s * (295 * s ^ 2) = 91 / 10 * 295 * s ^ 3 := by ring
  linarith

/-- (1d) at one time: growth of `γ` in the region `r ≥ R`. -/
private lemma BA.ga_le (h : BA S b w u) (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu : 1 ≤ u)
    (huv : u < v) (hvw : v ≤ w) (hr : 2 * b ^ 4 ≤ S.r u v) :
    S.ga u v ≤ 101 / 100 * √(S.r u v / (2 * b ^ 4)) * S.ga u (S.V u (2 * b ^ 4)) := by
  obtain ⟨hb0, hA, hd0, -, hd1⟩ := b_facts hb
  have h2A : 0 < 2 * b ^ 4 := by positivity
  have hr0 : 0 < S.r u v := h2A.trans_le hr
  have hlt := S.lt_V hR hu h2A
  have rR := S.r_V hR hu h2A.le
  have hVv : S.V u (2 * b ^ 4) ≤ v := (S.V_le_iff hR hu huv.le h2A.le).2 hr
  have h1 := cone_ga S hu hlt hVv (a := 81 * b ^ 4) (d := 4 * (10 ^ 4 / b ^ 6) ^ 2)
    (fun y hy => h.theta_sq hb hR hu (hlt.trans hy.1) (hy.2.le.trans hvw) (by
      have := S.r_le_v hu hlt.le hy.1.le
      rw [rR] at this
      linarith))
  rw [rR] at h1
  have hgR := S.ga_pos hu hlt
  have hg := S.ga_pos hu huv
  have hq : 0 < S.r u v / (2 * b ^ 4) := by positivity
  have hsq : 0 < √(S.r u v / (2 * b ^ 4)) := Real.sqrt_pos.2 hq
  rw [← Real.log_le_log_iff hg (by positivity), Real.log_mul (by positivity) hgR.ne',
    Real.log_mul (by norm_num) hsq.ne', Real.log_sqrt hq.le, Real.log_div hr0.ne' h2A.ne']
  have h2 : 1 - (101 / 100 : ℝ)⁻¹ ≤ Real.log (101 / 100) :=
    Real.one_sub_inv_le_log_of_pos (by norm_num)
  have h2' : (1:ℝ) / 200 ≤ 1 - (101 / 100 : ℝ)⁻¹ := by norm_num
  have h3 : 81 * b ^ 4 / (2 * b ^ 4) ^ 2 ≤ 1 / 200 := by
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    have e : 1 * (2 * b ^ 4) ^ 2 = 4 * (b ^ 4 * b ^ 4) := by ring
    rw [e]
    have := mul_le_mul_of_nonneg_right hA (by positivity : 0 ≤ b ^ 4)
    linarith
  have h4 : 0 ≤ 81 * b ^ 4 / S.r u v ^ 2 := by positivity
  have h5 : 0 ≤ Real.log (S.r u v) - Real.log (2 * b ^ 4) :=
    sub_nonneg.2 (Real.log_le_log h2A hr)
  have h6 : (10 ^ 4 / b ^ 6) ^ 2 ≤ 1 / 16 := by
    calc (10 ^ 4 / b ^ 6) ^ 2 ≤ (1 / 10 ^ 60) ^ 2 := pow_le_pow_left₀ hd0.le hd1 2
      _ ≤ 1 / 16 := by norm_num
  have h7 := mul_le_mul_of_nonneg_right h6 h5
  linarith

end Time

/-! ### The start, and the steps (1c)-(1f) along the rays -/

section Boot

variable {S : Sol} {b w u0 u v : ℝ}

/-- `b² ≤ √R ≤ 2b²` for `R = 2b⁴`. -/
private lemma sqrt_R_bounds (hb0 : 0 < b) : b ^ 2 ≤ √(2 * b ^ 4) ∧ √(2 * b ^ 4) ≤ 2 * b ^ 2 := by
  have hb4 : 0 < b ^ 4 := by positivity
  constructor
  · apply Real.le_sqrt_of_sq_le
    have : (b ^ 2) ^ 2 = b ^ 4 := by ring
    linarith
  · rw [Real.sqrt_le_left (by positivity)]
    have : (2 * b ^ 2) ^ 2 = 4 * b ^ 4 := by ring
    linarith

/-- The start of the bootstrap: `G(u0) ≤ 3.1`. -/
private lemma start (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0) (hH : S.Hyp b 1 u0) :
    S.Gled (2 * b ^ 4) (S.al u0 (S.V u0 (2 * b ^ 4))) u0 ≤ 31 / 10 := by
  obtain ⟨hb0, hA, hd0, hdA, -⟩ := b_facts hb
  have hA0 : 0 < b ^ 4 := by positivity
  have h2A : 0 < 2 * b ^ 4 := by positivity
  have rR := S.r_V hR hu0 h2A.le
  have hle := S.le_V hR hu0 h2A.le
  have hAR : S.V u0 (b ^ 4) ≤ S.V u0 (2 * b ^ 4) := S.V_mono hR hu0 hA0.le (by linarith)
  have hm : S.m u0 (S.V u0 (2 * b ^ 4)) ≤ 1 := hH.1 _ hle (by rw [rR, mul_one])
  have h1 := band S hR hu0 hA0 (d := 10 ^ 4 / b ^ 6) (M := 1) hd0.le
    (fun y hy1 hy2 _ => hH.2 y hy1 (by rwa [mul_one])) hm (by linarith) hAR le_rfl
  have hdA2 : (10 ^ 4 / b ^ 6 * b ^ 4) ^ 2 ≤ 1 :=
    pow_le_one₀ (by positivity) (hdA.trans (by norm_num))
  have h2 := Sol.Gled_le hR h2A (S.al u0 (S.V u0 (2 * b ^ 4))) hu0
  have h3 : S.phi u0 (S.V u0 (2 * b ^ 4)) - S.al u0 (S.V u0 (2 * b ^ 4)) =
      -S.th u0 (S.V u0 (2 * b ^ 4)) := by
    unfold Sol.al
    ring
  rw [h3] at h2
  rw [rR] at h1
  have h4 : 2 * b ^ 4 / 2 * (-S.th u0 (S.V u0 (2 * b ^ 4))) ^ 2 =
      (2 * b ^ 4 * S.th u0 (S.V u0 (2 * b ^ 4))) ^ 2 / (4 * b ^ 4) := by
    field_simp
    ring
  rw [h4] at h2
  have h5 : (2 * b ^ 4 * S.th u0 (S.V u0 (2 * b ^ 4))) ^ 2 / (4 * b ^ 4) ≤ 21 / 10 := by
    rw [div_le_iff₀ (by positivity)]
    linarith
  linarith

/-- (1c): `Z ≤ δ` along a ray. -/
private lemma boot_Z (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0) (h0 : u0 ≤ u)
    (hBA : ∀ x ∈ Icc u0 u, BA S b w x) (hH : S.Hyp b 1 u0) (huv : u < v) (hvw : v ≤ w)
    (hr : b ^ 4 ≤ S.r u v) : S.Z u v ≤ 10 ^ 4 / b ^ 6 := by
  have hrx : ∀ x ∈ Icc u0 u, b ^ 4 ≤ S.r x v := fun x hx =>
    hr.trans (S.r_le_u (hu0.trans hx.1) hx.2 huv.le)
  have hs : ∀ x ∈ Ioo u0 u, 2 * S.mu x v / S.f x v ≤ 1 / 10 ∧
      |S.Src x v| ≤ 9 / 10 * (10 ^ 4 / b ^ 6) := fun x hx =>
    (hBA x ⟨hx.1.le, hx.2.le⟩).src hb hR (hu0.trans hx.1.le) (hx.2.trans huv) hvw
      (hrx x ⟨hx.1.le, hx.2.le⟩)
  exact ray_Z S hu0 h0 huv (b_facts hb).2.2.1.le (fun x hx => (hs x hx).1)
    (fun x hx => (hs x hx).2)
    (hH.2 v (h0.trans_lt huv) (by rw [mul_one]; exact hrx u0 (left_mem_Icc.2 h0)))

/-- (1d) along a ray that is in `{r ≥ R}` at the time `u`. -/
private lemma boot_speed (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0) (h0 : u0 ≤ u)
    (hBA : ∀ x ∈ Icc u0 u, BA S b w x) (huv : u < v) (hvw : v ≤ w)
    (hr : 2 * b ^ 4 ≤ S.r u v) :
    √(S.r u0 v) ≤ √(S.r u v) +
      51 / 100 * (S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0) / √(2 * b ^ 4) := by
  have hb0 := (b_facts hb).1
  refine ray_speed S hR (by positivity) hu0 h0 huv (fun x hx => ?_)
  exact (hBA x ⟨hx.1.le, hx.2.le⟩).ga_le hb hR (hu0.trans hx.1.le) (hx.2.trans huv) hvw
    (hr.trans (S.r_le_u (hu0.trans hx.1.le) hx.2.le huv.le))

/-- The loss of `√r` in the time `b⁹`. -/
private lemma loss_le (hb0 : 0 < b) {t : ℝ} (ht : t ≤ b ^ 9) :
    51 / 100 * t / √(2 * b ^ 4) ≤ 51 / 100 * b ^ 7 := by
  have h1 := (sqrt_R_bounds hb0).1
  have hb2 : 0 < b ^ 2 := by positivity
  rw [div_le_iff₀ (hb2.trans_le h1)]
  have h2 : 51 / 100 * b ^ 7 * b ^ 2 ≤ 51 / 100 * b ^ 7 * √(2 * b ^ 4) :=
    mul_le_mul_of_nonneg_left h1 (by positivity)
  have h3 : 51 / 100 * b ^ 7 * b ^ 2 = 51 / 100 * b ^ 9 := by ring
  linarith

/-- The arithmetic at the end of (1e). -/
private lemma al_arith (hb : 10 ^ 12 ≤ b) :
    10 ^ 4 / b ^ 6 * (10 * b) +
      (9 * b ^ 2 * 100 / 2 * (1 / (2 * b ^ 4) ^ 2) +
        (100 * (2 * (10 ^ 4 / b ^ 6)) + 9 * b ^ 2 * (9 * (10 ^ 4 / b ^ 6) ^ 2)) *
          (1 / (2 * b ^ 4)) +
        9 * (10 ^ 4 / b ^ 6) ^ 2 * (2 * (10 ^ 4 / b ^ 6)) * (10 * b)) ≤ 2 * 10 ^ 5 / b ^ 5 := by
  have hb0 := (b_facts hb).1
  -- in terms of `t = 1/b`
  obtain ⟨t, ht⟩ : ∃ t : ℝ, t = 1 / b := ⟨_, rfl⟩
  have ht0 : 0 < t := by rw [ht]; positivity
  have ht1 : t ≤ 1 / 10 ^ 12 := by
    rw [ht]
    exact one_div_le_one_div_of_le (by norm_num) hb
  have hbt : b = 1 / t := by rw [ht]; field_simp
  have e1 : 10 ^ 4 / b ^ 6 * (10 * b) +
      (9 * b ^ 2 * 100 / 2 * (1 / (2 * b ^ 4) ^ 2) +
        (100 * (2 * (10 ^ 4 / b ^ 6)) + 9 * b ^ 2 * (9 * (10 ^ 4 / b ^ 6) ^ 2)) *
          (1 / (2 * b ^ 4)) +
        9 * (10 ^ 4 / b ^ 6) ^ 2 * (2 * (10 ^ 4 / b ^ 6)) * (10 * b)) =
      t ^ 5 * (10 ^ 5 + 225 / 2 * t + 10 ^ 6 * t ^ 5 + 81 / 2 * 10 ^ 8 * t ^ 9 +
        180 * 10 ^ 12 * t ^ 12) := by
    rw [hbt]
    field_simp
    ring
  have e2 : 2 * 10 ^ 5 / b ^ 5 = t ^ 5 * (2 * 10 ^ 5) := by
    rw [hbt]
    field_simp
  rw [e1, e2]
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  have hp : ∀ n : ℕ, t ^ (n + 1) ≤ 1 / 10 ^ 12 := fun n => by
    have h1 : t ^ n ≤ 1 := pow_le_one₀ ht0.le (ht1.trans (by norm_num))
    calc t ^ (n + 1) = t ^ n * t := pow_succ t n
      _ ≤ 1 * t := mul_le_mul_of_nonneg_right h1 ht0.le
      _ ≤ 1 / 10 ^ 12 := by linarith
  have h5 := hp 4
  have h9 := hp 8
  have h12 := hp 11
  norm_num at h5 h9 h12 ht1 ⊢
  linarith

/-- (1e): `|α - c| ≤ η` at `r = R`. -/
private lemma boot_al (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0) (h0 : u0 ≤ u)
    (hBA : ∀ x ∈ Icc u0 u, BA S b w x) (hH : S.Hyp b 1 u0)
    (ht : S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0 ≤ b ^ 9) :
    |S.al u (S.V u (2 * b ^ 4)) - S.al u0 (S.V u0 (2 * b ^ 4))| ≤ 2 * 10 ^ 5 / b ^ 5 := by
  obtain ⟨hb0, hA, hd0, -, hd1⟩ := b_facts hb
  have h2A : 0 < 2 * b ^ 4 := by positivity
  have hu : 1 ≤ u := hu0.trans h0
  have huv := S.lt_V hR hu h2A
  have rv := S.r_V hR hu h2A.le
  have hvw := (hBA u (right_mem_Icc.2 h0)).hw
  set v := S.V u (2 * b ^ 4) with hv
  have hrx : ∀ x ∈ Icc u0 u, 2 * b ^ 4 ≤ S.r x v := fun x hx => by
    rw [← rv]
    exact S.r_le_u (hu0.trans hx.1) hx.2 huv.le
  have hr0 : 2 * b ^ 4 ≤ S.r u0 v := hrx u0 (left_mem_Icc.2 h0)
  have hr0' : 0 < S.r u0 v := h2A.trans_le hr0
  have hu0v : u0 < v := h0.trans_lt huv
  -- the starting radius of the ray
  have hlog : Real.log (S.r u0 v) - Real.log (2 * b ^ 4) ≤ 10 * b := by
    have h1 := boot_speed hb hR hu0 h0 hBA huv hvw rv.ge
    have h2 := loss_le hb0 ht
    have h3 := (sqrt_R_bounds hb0).2
    rw [rv] at h1
    have h4 : √(S.r u0 v) ≤ b ^ 7 := by
      have h5 : 2 * b ^ 2 ≤ 1 / 100 * b ^ 7 := by
        have h6 : (200:ℝ) ≤ b ^ 5 := by
          calc (200:ℝ) ≤ (10 ^ 12) ^ 5 := by norm_num
            _ ≤ b ^ 5 := pow_le_pow_left₀ (by norm_num) hb 5
        have h7 := mul_le_mul_of_nonneg_right h6 (by positivity : 0 ≤ b ^ 2)
        have h8 : b ^ 5 * b ^ 2 = b ^ 7 := by ring
        linarith
      have h9 : 0 ≤ b ^ 7 := by positivity
      linarith
    have h5 : S.r u0 v ≤ b ^ 14 := by
      have h6 := (Real.sqrt_le_left (by positivity)).1 h4
      have h7 : (b ^ 7) ^ 2 = b ^ 14 := by ring
      linarith
    have h6 : Real.log (S.r u0 v) ≤ 14 * Real.log b := by
      have := Real.log_le_log hr0' h5
      rwa [Real.log_pow] at this
    have h7 : 4 * Real.log b ≤ Real.log (2 * b ^ 4) := by
      rw [Real.log_mul (by norm_num) (by positivity), Real.log_pow]
      have := Real.log_nonneg (by norm_num : (1:ℝ) ≤ 2)
      push_cast
      linarith
    have h8 : Real.log b ≤ b := (Real.log_le_sub_one_of_pos hb0).trans (by linarith)
    linarith
  -- on the first cone
  have hV0 := S.lt_V hR hu0 h2A
  have rV0 := S.r_V hR hu0 h2A.le
  have hV0v : S.V u0 (2 * b ^ 4) ≤ v := (S.V_le_iff hR hu0 hu0v.le h2A.le).2 hr0
  have hA1 : b ^ 4 ≤ 2 * b ^ 4 := by linarith
  have h1 := cone_al S hu0 hV0 hV0v (d := 10 ^ 4 / b ^ 6) (fun y hy =>
    hH.2 y (hV0.trans hy.1) (by
      have := S.r_le_v hu0 hV0.le hy.1.le
      rw [rV0] at this
      rw [mul_one]
      linarith))
  rw [rV0] at h1
  have h1' := h1.trans (mul_le_mul_of_nonneg_left hlog hd0.le)
  -- along the ray
  have h2 := ray_al S hu0 h0 huv (B := 9 * b ^ 2) (C := 100) (D := 9 * (10 ^ 4 / b ^ 6) ^ 2)
    (E := 2 * (10 ^ 4 / b ^ 6)) (by norm_num) (by positivity)
    (fun x hx => (hBA x ⟨hx.1.le, hx.2.le⟩).theta hb hR (hu0.trans hx.1.le) (hx.2.trans huv) hvw
      (hA1.trans (hrx x ⟨hx.1.le, hx.2.le⟩)))
    (fun x hx => by
      have hBx := hBA x ⟨hx.1.le, hx.2.le⟩
      have hx1 := hu0.trans hx.1.le
      have hx2 := hx.2.trans huv
      have hr' := hA1.trans (hrx x ⟨hx.1.le, hx.2.le⟩)
      have hrp := S.r_pos hx1 hx2
      have hm1 := hBx.mu_le hb hR hx1 hx2 hvw hr'
      have hm2 := hBx.mu_small hb hR hx1 hx2 hvw hr'
      have hf : 98 / 100 ≤ S.f x v := by rw [S.f_eq]; linarith
      have hf0 : 0 < S.f x v := by linarith
      rw [S.q_eq, div_le_iff₀ (by positivity)]
      have e1 : (100 / S.r x v ^ 2 + 9 * (10 ^ 4 / b ^ 6) ^ 2 / S.r x v) * (S.f x v * S.r x v) =
          (100 / S.r x v + 9 * (10 ^ 4 / b ^ 6) ^ 2) * S.f x v := by
        field_simp
      rw [e1]
      have e2 : (100 / S.r x v + 9 * (10 ^ 4 / b ^ 6) ^ 2) * (98 / 100) ≤
          (100 / S.r x v + 9 * (10 ^ 4 / b ^ 6) ^ 2) * S.f x v :=
        mul_le_mul_of_nonneg_left hf (by positivity)
      have e3 : 100 / S.r x v * (98 / 100) = 98 / S.r x v := by ring
      have e4 : 0 ≤ (10 ^ 4 / b ^ 6) ^ 2 := by positivity
      linarith)
  rw [rv] at h2
  have h3 : 9 * b ^ 2 * 100 / 2 * (1 / (2 * b ^ 4) ^ 2 - 1 / S.r u0 v ^ 2) ≤
      9 * b ^ 2 * 100 / 2 * (1 / (2 * b ^ 4) ^ 2) := by
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    have : 0 ≤ 1 / S.r u0 v ^ 2 := by positivity
    linarith
  have h4 : (100 * (2 * (10 ^ 4 / b ^ 6)) + 9 * b ^ 2 * (9 * (10 ^ 4 / b ^ 6) ^ 2)) *
      (1 / (2 * b ^ 4) - 1 / S.r u0 v) ≤
      (100 * (2 * (10 ^ 4 / b ^ 6)) + 9 * b ^ 2 * (9 * (10 ^ 4 / b ^ 6) ^ 2)) *
      (1 / (2 * b ^ 4)) := by
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    have : 0 ≤ 1 / S.r u0 v := by positivity
    linarith
  have h5 : 9 * (10 ^ 4 / b ^ 6) ^ 2 * (2 * (10 ^ 4 / b ^ 6)) *
      (Real.log (S.r u0 v) - Real.log (2 * b ^ 4)) ≤
      9 * (10 ^ 4 / b ^ 6) ^ 2 * (2 * (10 ^ 4 / b ^ 6)) * (10 * b) :=
    mul_le_mul_of_nonneg_left hlog (by positivity)
  have h6 := al_arith hb
  have h7 := abs_sub_le (S.al u v) (S.al u0 v) (S.al u0 (S.V u0 (2 * b ^ 4)))
  linarith

/-- (1f): `G ≤ 4`. -/
private lemma boot_G (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0) (h0 : u0 ≤ u)
    (hBA : ∀ x ∈ Icc u0 u, BA S b w x) (hH : S.Hyp b 1 u0)
    (ht : S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0 ≤ b ^ 9) :
    S.Gled (2 * b ^ 4) (S.al u0 (S.V u0 (2 * b ^ 4))) u ≤ 4 := by
  obtain ⟨hb0, hA, hd0, -, hd1⟩ := b_facts hb
  have h2A : 0 < 2 * b ^ 4 := by positivity
  have h1 := ledger S hR h2A hu0 h0 (c := S.al u0 (S.V u0 (2 * b ^ 4)))
    (e := 2 * 10 ^ 5 / b ^ 5) (fun x hx => boot_al hb hR hu0 hx.1.le
      (fun y hy => hBA y ⟨hy.1, hy.2.trans hx.2.le⟩) hH (by
        have := S.tau_le hR h2A (hu0.trans hx.1.le) hx.2.le
        linarith))
  have h2 := start hb hR hu0 hH
  have h3 : 1 / 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 *
      (S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0) ≤ 1 / 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * b ^ 9 :=
    mul_le_mul_of_nonneg_left ht (by positivity)
  have h4 : 1 / 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * b ^ 9 = 2 * 10 ^ 10 / b := by
    field_simp
  have h5 : 2 * 10 ^ 10 / b ≤ 1 / 10 := by
    rw [div_le_div_iff₀ hb0 (by norm_num)]
    linarith
  linarith

end Boot

/-! ### The bootstrap -/

section Main

variable {S : Sol} {b w u0 um : ℝ}

/-- The compact set on which the bootstrap runs: `r ≥ A`, `u0 ≤ u ≤ um`, `v ≤ w`. -/
private def KK (S : Sol) (b w u0 um : ℝ) : Set (ℝ × ℝ) :=
  {p | p.1 ∈ Icc u0 um ∧ p.1 ≤ p.2 ∧ p.2 ≤ w ∧ b ^ 4 ≤ S.r p.1 p.2}

private lemma KK_compact (hu0 : 1 ≤ u0) : IsCompact (KK S b w u0 um) := by
  let T : Set (ℝ × ℝ) := (Icc u0 um ×ˢ Icc u0 w) ∩ {p | p.1 ≤ p.2}
  have hT : IsCompact T :=
    (isCompact_Icc.prod isCompact_Icc).inter_right (isClosed_le continuous_fst continuous_snd)
  have hTQ : T ⊆ Q := fun p hp => ⟨hu0.trans hp.1.1.1, hp.2⟩
  have hc : ContinuousOn (fun p : ℝ × ℝ => S.r p.1 p.2) T := S.cont_r.mono hTQ
  have hcl := hc.preimage_isClosed_of_isClosed hT.isClosed (isClosed_Ici (a := b ^ 4))
  have heq : KK S b w u0 um = T ∩ (fun p : ℝ × ℝ => S.r p.1 p.2) ⁻¹' Ici (b ^ 4) := by
    ext p
    constructor
    · rintro ⟨h1, h2, h3, h4⟩
      exact ⟨⟨⟨h1, h1.1.trans h2, h3⟩, h2⟩, h4⟩
    · rintro ⟨⟨⟨h1, h2⟩, h3⟩, h4⟩
      exact ⟨h1, h3, h2.2, h4⟩
  rw [heq]
  exact hT.of_isClosed_subset hcl inter_subset_left

/-- The point `(u, V u A)` belongs to the compact set. -/
private lemma KK_mem (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0)
    (hw : S.V um (2 * b ^ 4) ≤ w) {u : ℝ} (hu : u ∈ Icc u0 um) :
    (u, S.V u (b ^ 4)) ∈ KK S b w u0 um := by
  have hb0 := (b_facts hb).1
  have hA0 : 0 < b ^ 4 := by positivity
  have h2A : 0 < 2 * b ^ 4 := by positivity
  have hu1 := hu0.trans hu.1
  refine ⟨hu, S.le_V hR hu1 hA0.le, ?_, (S.r_V hR hu1 hA0.le).ge⟩
  exact ((S.V_mono hR hu1 hA0.le (by linarith)).trans (S.V_mono_u hR hu1 hu.2 h2A.le)).trans hw

/-- The bootstrap assumptions at one time follow from `Z ≤ 2δ` on the compact set and `G ≤ 8`. -/
private lemma BA_of (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0)
    (hw : S.V um (2 * b ^ 4) ≤ w) {c u : ℝ} (hu : u ∈ Icc u0 um)
    (hZ : ∀ v, (u, v) ∈ KK S b w u0 um → S.Z u v ≤ 2 * (10 ^ 4 / b ^ 6))
    (hG : S.Gled (2 * b ^ 4) c u ≤ 8) : BA S b w u := by
  have hb0 := (b_facts hb).1
  have h2A : 0 < 2 * b ^ 4 := by positivity
  have hu1 := hu0.trans hu.1
  exact ⟨fun v h1 h2 h3 => hZ v ⟨hu, h1.le, h2, h3⟩, (Sol.m_le_Gled hR h2A c hu1).trans hG,
    (S.V_mono_u hR hu1 hu.2 h2A.le).trans hw⟩

/-- The result of the bootstrap on the part `v ≤ w`. -/
private lemma boot_all (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0) (hH : S.Hyp b 1 u0)
    (ht : S.tau (2 * b ^ 4) um - S.tau (2 * b ^ 4) u0 ≤ b ^ 9)
    (hw : S.V um (2 * b ^ 4) ≤ w) :
    ∀ u ∈ Icc u0 um, S.Gled (2 * b ^ 4) (S.al u0 (S.V u0 (2 * b ^ 4))) u ≤ 4 ∧
      ∀ v, u < v → v ≤ w → b ^ 4 ≤ S.r u v → S.Z u v ≤ 10 ^ 4 / b ^ 6 := by
  obtain ⟨hb0, -, hd0, -, -⟩ := b_facts hb
  have hA0 : 0 < b ^ 4 := by positivity
  have h2A : 0 < 2 * b ^ 4 := by positivity
  set c := S.al u0 (S.V u0 (2 * b ^ 4)) with hc
  set d : ℝ := 10 ^ 4 / b ^ 6 with hd
  have hlt : ∀ u v, (u, v) ∈ KK S b w u0 um → u < v := fun u v h =>
    S.lt_of_r_pos h.2.1 (hu0.trans h.1.1) (hA0.trans_le h.2.2.2)
  have hcont : ContinuousOn
      (fun p : ℝ × ℝ => max (S.Z p.1 p.2 / d) (S.Gled (2 * b ^ 4) c p.1 / 4))
      (KK S b w u0 um) := by
    have hsub : KK S b w u0 um ⊆ Q := fun p hp => ⟨hu0.trans hp.1.1, hp.2.1⟩
    have h1 : ContinuousOn (fun p : ℝ × ℝ => S.r p.1 p.2 * |S.da p.1 p.2|) (KK S b w u0 um) :=
      (S.cont_r.mul S.cont_da.abs).mono hsub
    have h2 : ContinuousOn (fun p : ℝ × ℝ => S.Gled (2 * b ^ 4) c p.1) (KK S b w u0 um) :=
      (Sol.contOn_Gled hR h2A c).comp continuous_fst.continuousOn
        (fun p hp => hu0.trans hp.1.1)
    exact (h1.div_const d).sup (h2.div_const 4)
  have key := bootstrap_compact (KK_compact (S := S) (b := b) (w := w) (um := um) hu0)
    (a := u0) (b := um) (fun u v h => h.1)
    (fun u v h x hx1 hx2 => ⟨⟨hx1, hx2.trans h.1.2⟩, hx2.trans h.2.1, h.2.2.1,
      h.2.2.2.trans (S.r_le_u (hu0.trans hx1) hx2 h.2.1)⟩)
    (F := fun u v => max (S.Z u v / d) (S.Gled (2 * b ^ 4) c u / 4)) hcont
    (fun v h => by
      have h1 := hH.2 v (hlt u0 v h) (by rw [mul_one]; exact h.2.2.2)
      have h2 := start hb hR hu0 hH
      refine max_le ?_ ?_
      · rw [div_le_one hd0]
        exact h1
      · rw [div_le_one (by norm_num)]
        exact h2.trans (by norm_num))
    (fun u hu1 hu2 hF v h => by
      have hBA : ∀ x ∈ Icc u0 u, BA S b w x := by
        intro x hx
        have hx' : x ∈ Icc u0 um := ⟨hx.1, hx.2.trans hu2⟩
        refine BA_of hb hR hu0 hw (c := c) hx' (fun y hy => ?_) ?_
        · have h1 := (le_max_left _ _).trans (hF x y hx.2 hy)
          rwa [div_le_iff₀ hd0] at h1
        · have h1 := (le_max_right _ _).trans
            (hF x (S.V x (b ^ 4)) hx.2 (KK_mem hb hR hu0 hw hx'))
          rw [div_le_iff₀ (by norm_num)] at h1
          linarith
      have ht' : S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0 ≤ b ^ 9 := by
        have := S.tau_le hR h2A (hu0.trans hu1.le) hu2
        linarith
      refine max_le ?_ ?_
      · rw [div_le_one hd0]
        exact boot_Z hb hR hu0 hu1.le hBA hH (hlt u v h) h.2.2.1 h.2.2.2
      · rw [div_le_one (by norm_num)]
        exact boot_G hb hR hu0 hu1.le hBA hH ht')
  intro u hu
  constructor
  · have h1 := (le_max_right _ _).trans (key u _ (KK_mem hb hR hu0 hw hu))
    rwa [div_le_one (by norm_num)] at h1
  · intro v h1 h2 h3
    have h4 := (le_max_left _ _).trans (key u v ⟨hu, h1.le, h2, h3⟩)
    rwa [div_le_one hd0] at h4

/-- The bootstrap assumptions hold for all times in `[u0, um]`. -/
private lemma BA_all (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0) (hH : S.Hyp b 1 u0)
    (ht : S.tau (2 * b ^ 4) um - S.tau (2 * b ^ 4) u0 ≤ b ^ 9)
    (hw : S.V um (2 * b ^ 4) ≤ w) : ∀ u ∈ Icc u0 um, BA S b w u := by
  intro u hu
  obtain ⟨hb0, -, hd0, -, -⟩ := b_facts hb
  have hA0 : 0 < b ^ 4 := by positivity
  obtain ⟨h1, h2⟩ := boot_all hb hR hu0 hH ht hw u hu
  refine BA_of hb hR hu0 hw hu (fun v hv => ?_) (h1.trans (by norm_num))
  have h3 : u < v := S.lt_of_r_pos hv.2.1 (hu0.trans hu.1) (hA0.trans_le hv.2.2.2)
  have h4 := h2 v h3 hv.2.2.1 hv.2.2.2
  linarith

/-- The statement on rays that start far out. -/
private lemma far_ray (hb : 10 ^ 12 ≤ b) (hR : S.RInf) (hu0 : 1 ≤ u0) (hH : S.Hyp b 1 u0)
    (ht : S.tau (2 * b ^ 4) um - S.tau (2 * b ^ 4) u0 ≤ b ^ 9) {v : ℝ} (hu0v : u0 ≤ v)
    (hv : √(2 * b ^ 4) + b ^ 7 ≤ √(S.r u0 v)) {u : ℝ} (hu : u ∈ Icc u0 um) :
    u < v ∧ √(S.r u0 v) - b ^ 7 ≤ √(S.r u v) := by
  obtain ⟨hb0, -, -, -, -⟩ := b_facts hb
  have h2A : 0 < 2 * b ^ 4 := by positivity
  have hb7 : 0 < b ^ 7 := by positivity
  have hsR : 0 < √(2 * b ^ 4) := Real.sqrt_pos.2 h2A
  have hBA := BA_all hb hR hu0 hH ht (le_max_right v (S.V um (2 * b ^ 4)))
  -- the lower barrier
  let t : ℝ → ℝ := fun x => 51 / 100 * (S.tau (2 * b ^ 4) x - S.tau (2 * b ^ 4) u0) /
    √(2 * b ^ 4)
  have htb : ∀ x ∈ Icc u0 um, t x ≤ 51 / 100 * b ^ 7 := fun x hx => by
    refine loss_le hb0 ?_
    have := S.tau_le hR h2A (hu0.trans hx.1) hx.2
    linarith
  have hs0 : u0 ≤ min u v := le_min hu.1 hu0v
  have hsub : Icc u0 (min u v) ⊆ Icc 1 v := fun x hx =>
    ⟨hu0.trans hx.1, hx.2.trans (min_le_right _ _)⟩
  have hsub2 : Icc u0 (min u v) ⊆ Ici 1 := fun x hx => hu0.trans hx.1
  have hc1 : ContinuousOn (fun x => -√(S.r x v)) (Icc u0 (min u v)) :=
    ((contOn_u S.cont_r v).mono hsub).sqrt.neg
  have hc2 : ContinuousOn (fun x => -(√(S.r u0 v) - b ^ 7 / 10) + t x) (Icc u0 (min u v)) :=
    continuousOn_const.add ((continuousOn_const.mul
      (((S.contOn_tau hR h2A).mono hsub2).sub continuousOn_const)).div_const _)
  have key := barrier_strict (F := fun x => -√(S.r x v))
    (G := fun x => -(√(S.r u0 v) - b ^ 7 / 10) + t x)
    (F' := fun x => -(S.nu x v / (2 * √(S.r x v))))
    (G' := fun x => 51 / 100 * S.ga x (S.V x (2 * b ^ 4)) / √(2 * b ^ 4)) hc1 hc2
    (fun x hx => (S.sqrt_r_u (hu0.trans_lt hx.1) (hx.2.trans_le (min_le_right _ _))).fun_neg)
    (fun x hx => ((((S.tau_deriv hR h2A (hu0.trans_lt hx.1)).sub_const _).const_mul _).div_const
      _).const_add _)
    (by
      have : t u0 = 0 := by simp [t]
      rw [this]
      linarith)
    (fun x hx heq => by
      have hx1 : x ∈ Icc u0 um := ⟨hx.1.le, (hx.2.le.trans (min_le_left _ _)).trans hu.2⟩
      have hxv : x < v := hx.2.trans_le (min_le_right _ _)
      have h1 := htb x hx1
      have h2 : √(2 * b ^ 4) ≤ √(S.r x v) := by linarith
      have h3 : 2 * b ^ 4 ≤ S.r x v :=
        (Real.sqrt_le_sqrt_iff (S.r_nonneg (hu0.trans hx.1.le) hxv.le)).1 h2
      have h4 := sqrt_speed S hR h2A (hu0.trans hx.1.le) hxv
        ((hBA x hx1).ga_le hb hR (hu0.trans hx.1.le) hxv (le_max_left _ _) h3)
      linarith)
  have hend := key (min u v) (right_mem_Icc.2 hs0)
  have h1 := htb (min u v) ⟨hs0, (min_le_left _ _).trans hu.2⟩
  have huv : u < v := by
    by_contra hn
    push Not at hn
    rw [min_eq_right hn, S.r_diag v (hu0.trans hu0v), Real.sqrt_zero] at hend
    rw [min_eq_right hn] at h1
    linarith
  rw [min_eq_left huv.le] at hend h1
  exact ⟨huv, by linarith⟩

end Main

theorem step1 : ∃ b1 : ℝ, 10 ≤ b1 ∧ ∀ b, b1 ≤ b → ∀ S : Sol, S.RInf → ∀ u0 um : ℝ, 1 ≤ u0 →
    u0 ≤ um → S.Hyp b 1 u0 → S.tau (2 * b ^ 4) um - S.tau (2 * b ^ 4) u0 ≤ b ^ 9 →
    S.Step1 b (S.al u0 (S.V u0 (2 * b ^ 4))) u0 um := by
  refine ⟨10 ^ 12, by norm_num, ?_⟩
  intro b hb S hR u0 um hu0 _ hH ht
  have hb0 := (b_facts hb).1
  have h2A : 0 < 2 * b ^ 4 := by positivity
  have hG : ∀ u ∈ Icc u0 um, S.Gled (2 * b ^ 4) (S.al u0 (S.V u0 (2 * b ^ 4))) u ≤ 4 :=
    fun u hu => (boot_all hb hR hu0 hH ht le_rfl u hu).1
  refine ⟨hG, ?_, ?_, ?_, ?_⟩
  · intro u hu
    exact (Sol.m_le_Gled hR h2A _ (hu0.trans hu.1)).trans (hG u hu)
  · intro u hu v huv hr
    exact (boot_all hb hR hu0 hH ht (le_max_right v (S.V um (2 * b ^ 4))) u hu).2 v huv
      (le_max_left _ _) hr
  · intro u hu
    refine boot_al hb hR hu0 hu.1 (fun x hx => BA_all hb hR hu0 hH ht le_rfl x
      ⟨hx.1, hx.2.trans hu.2⟩) hH ?_
    have := S.tau_le hR h2A (hu0.trans hu.1) hu.2
    linarith
  · intro v hv1 hv2 u hu
    exact far_ray hb hR hu0 hH ht hv1 hv2 hu

end ScalarCollapse
