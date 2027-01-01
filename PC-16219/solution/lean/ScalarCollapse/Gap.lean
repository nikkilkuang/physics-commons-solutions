import ScalarCollapse.Basic

/-!
# Lemma 1: the gap bound (An–Chen–He, neutral case)
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-- `g_* = ½ e^{-4/d} (1 - d/2) log (1/(1 - d/2))` with `d = 0.18`. -/
def gStar : ℝ := 1 / 2 * Real.exp (-(4 / (9 / 50))) * (1 - 9 / 50 / 2) * Real.log (1 / (1 - 9 / 50 / 2))

lemma gStar_pos : 0 < gStar := by
  have h1 : 0 < Real.log (1 / (1 - 9 / 50 / 2)) := Real.log_pos (by norm_num)
  have h2 : 0 < Real.exp (-(4 / (9 / 50))) := Real.exp_pos _
  have h3 : (0 : ℝ) < 1 - 9 / 50 / 2 := by norm_num
  unfold gStar
  exact mul_pos (mul_pos (mul_pos (by norm_num) h2) h3) h1

/-! ### Auxiliary lemmas (not visible outside this file) -/

/-- `(1 - d/2) log (1/(1 - d/2)) ≤ d/2`. -/
private lemma gStar_le : gStar ≤ 9 / 200 * Real.exp (-(200 / 9)) := by
  have h1 : Real.log (1 / (1 - 9 / 50 / 2)) ≤ 1 / (1 - 9 / 50 / 2) - 1 :=
    Real.log_le_sub_one_of_pos (by norm_num)
  have h2 : (1 : ℝ) / (1 - 9 / 50 / 2) - 1 = 9 / 91 := by norm_num
  have h3 : (-(4 / (9 / 50)) : ℝ) = -(200 / 9) := by norm_num
  have h4 : 0 < Real.exp (-(200 / 9)) := Real.exp_pos _
  rw [h2] at h1
  unfold gStar
  rw [h3]
  calc 1 / 2 * Real.exp (-(200 / 9)) * (1 - 9 / 50 / 2) * Real.log (1 / (1 - 9 / 50 / 2))
      ≤ 1 / 2 * Real.exp (-(200 / 9)) * (1 - 9 / 50 / 2) * (9 / 91) :=
        mul_le_mul_of_nonneg_left h1 (mul_nonneg (by positivity) (by norm_num))
    _ = 9 / 200 * Real.exp (-(200 / 9)) := by ring

section

variable (S : Sol) {u v1 v2 : ℝ}

/-- Step (a): `γ₁ (r₂ - r₁) ≤ r₂ (-ν₂)`. -/
private lemma ga_mul_le (hu : 1 ≤ u) (h1 : u < v1) (h12 : v1 ≤ v2) :
    S.ga u v1 * (S.r u v2 - S.r u v1) ≤ S.r u v2 * (-S.nu u v2) := by
  have hd : ∀ y, v1 ≤ y → HasDerivAt (fun y => S.r u y * (-S.nu u y) - S.ga u v1 * S.r u y)
      (S.lam u y * S.ga u y - S.ga u v1 * S.lam u y) y := fun y hy =>
    (S.rnu_v hu (h1.trans_le hy)).sub ((S.r_v u y hu (h1.trans_le hy)).const_mul _)
  have key := le_of_deriv_nonneg (F := fun y => S.r u y * (-S.nu u y) - S.ga u v1 * S.r u y)
    (F' := fun y => S.lam u y * S.ga u y - S.ga u v1 * S.lam u y) h12
    (fun y hy => (hd y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => hd y hy.1.le)
    (fun y hy => by
      have e1 := S.ga_mono_v hu h1 hy.1.le
      have e2 := S.lam_pos u y hu (h1.trans hy.1).le
      have e3 : 0 ≤ S.lam u y * (S.ga u y - S.ga u v1) := mul_nonneg e2.le (by linarith)
      linarith)
  have e3 := S.r_pos hu h1
  have e4 := S.nu_neg u v1 hu h1.le
  have e5 : 0 ≤ S.r u v1 * (-S.nu u v1) := mul_nonneg e3.le (by linarith)
  linarith

/-- Step (b): Cauchy–Schwarz for `W = ν ζ` on `[v₁, v₂]`. -/
private lemma cs_W (hu : 1 ≤ u) (h1 : u < v1) (h12 : v1 ≤ v2) :
    (S.nu u v2 * S.ze u v2 - S.nu u v1 * S.ze u v1) ^ 2 ≤
      (S.ga u v2 - S.ga u v1) *
        (-S.nu u v2 * Real.log (S.r u v2) - -S.nu u v2 * Real.log (S.r u v1)) := by
  have dI : ∀ y, v1 ≤ y → HasDerivAt (fun y => S.nu u y * S.ze u y)
      (-(S.nu u y / S.r u y) * S.lam u y * S.th u y) y := fun y hy =>
    S.nuze_v hu (h1.trans_le hy)
  have dJ : ∀ y, v1 ≤ y → HasDerivAt (fun y => S.ga u y)
      (S.ga u y * (S.lam u y * S.th u y ^ 2 / S.r u y)) y := fun y hy =>
    S.ga_v hu (h1.trans_le hy)
  have dK : ∀ y, v1 ≤ y → HasDerivAt (fun y => -S.nu u v2 * Real.log (S.r u y))
      (-S.nu u v2 * (S.lam u y / S.r u y)) y := fun y hy =>
    (S.log_r_v hu (h1.trans_le hy)).const_mul _
  have hn2 : 0 < -S.nu u v2 := by linarith [S.nu_neg u v2 hu (h1.le.trans h12)]
  refine cs_deriv (I := fun y => S.nu u y * S.ze u y) (J := fun y => S.ga u y)
    (K := fun y => -S.nu u v2 * Real.log (S.r u y)) h12
    (fun y hy => (dI y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => (dJ y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => (dK y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => dI y hy.1.le) (fun y hy => dJ y hy.1.le) (fun y hy => dK y hy.1.le)
    (fun y hy => ?_) (fun y hy => ?_) (fun y hy => ?_)
  · have e1 := S.ga_pos hu (h1.trans hy.1)
    have e2 := S.lam_pos u y hu (h1.trans hy.1).le
    have e3 := S.r_pos hu (h1.trans hy.1)
    positivity
  · have e2 := S.lam_pos u y hu (h1.trans hy.1).le
    have e3 := S.r_pos hu (h1.trans hy.1)
    positivity
  · have huy : u < y := h1.trans hy.1
    have e3 := S.r_pos hu huy
    have a1 : -S.nu u y ≤ S.ga u y := S.neg_nu_le_ga hu huy
    have a2 : -S.nu u y ≤ -S.nu u v2 := by linarith [S.nu_anti_v hu huy.le hy.2.le]
    have a3 : 0 < -S.nu u y := by linarith [S.nu_neg u y hu huy.le]
    have a4 : S.nu u y ^ 2 ≤ S.ga u y * (-S.nu u v2) := by
      calc S.nu u y ^ 2 = -S.nu u y * -S.nu u y := by ring
        _ ≤ S.ga u y * (-S.nu u v2) := mul_le_mul a1 a2 a3.le (a3.le.trans a1)
    calc (-(S.nu u y / S.r u y) * S.lam u y * S.th u y) ^ 2
        = S.nu u y ^ 2 * (S.lam u y * S.th u y / S.r u y) ^ 2 := by ring
      _ ≤ S.ga u y * (-S.nu u v2) * (S.lam u y * S.th u y / S.r u y) ^ 2 :=
          mul_le_mul_of_nonneg_right a4 (sq_nonneg _)
      _ = S.ga u y * (S.lam u y * S.th u y ^ 2 / S.r u y) *
            (-S.nu u v2 * (S.lam u y / S.r u y)) := by ring

/-- `(ν ζ)² = γ · f (-ν) ζ²`. -/
private lemma W_sq (hu : 1 ≤ u) (h1 : u < v1) :
    (S.nu u v1 * S.ze u v1) ^ 2 =
      S.ga u v1 * (S.f u v1 * (-S.nu u v1) * S.ze u v1 ^ 2) := by
  have h := S.neg_nu_eq hu h1
  calc (S.nu u v1 * S.ze u v1) ^ 2 = -S.nu u v1 * (-S.nu u v1) * S.ze u v1 ^ 2 := by ring
    _ = S.f u v1 * S.ga u v1 * (-S.nu u v1) * S.ze u v1 ^ 2 := by rw [← h]
    _ = _ := by ring

/-- Step (c): the flux through `v = v₂` is controlled by the flux through `v = v₁`. -/
private lemma flux_le (hu : 1 ≤ u) (h1 : u < v1) (h12 : v1 ≤ v2) {R : ℝ} (hR : 0 < R)
    (h2 : S.r u v2 ≤ R) (h3 : 9 / 100 * R ≤ S.r u v2 - S.r u v1)
    (h4 : S.r u v2 - S.r u v1 ≤ 1 / 4 * S.r u v1) :
    S.f u v2 * (-S.nu u v2) * S.ze u v2 ^ 2 ≤
      200 / 9 * S.f u v2 * (S.f u v1 * (-S.nu u v1) * S.ze u v1 ^ 2) +
        1 / 2 * (-S.nu u v2) := by
  have hu2 : u < v2 := h1.trans_le h12
  have r1 := S.r_pos hu h1
  have r2 := S.r_pos hu hu2
  have g1 := S.ga_pos hu h1
  have g2 := S.ga_pos hu hu2
  have n1 : 0 < -S.nu u v1 := by linarith [S.nu_neg u v1 hu h1.le]
  have n2 : 0 < -S.nu u v2 := by linarith [S.nu_neg u v2 hu hu2.le]
  have f1 := S.f_pos' hu h1
  have f2 := S.f_pos' hu hu2
  -- the logarithm
  have hL : Real.log (S.r u v2) - Real.log (S.r u v1) ≤ 1 / 4 := by
    rw [← Real.log_div r2.ne' r1.ne']
    have e1 := Real.log_le_sub_one_of_pos (div_pos r2 r1)
    have e2 : S.r u v2 / S.r u v1 ≤ 5 / 4 := by
      rw [div_le_iff₀ r1]
      linarith
    linarith
  -- (a)
  have ha : S.ga u v1 ≤ 100 / 9 * (-S.nu u v2) := by
    have e1 := ga_mul_le S hu h1 h12
    have e2 : S.ga u v1 * (9 / 100 * R) ≤ S.ga u v1 * (S.r u v2 - S.r u v1) :=
      mul_le_mul_of_nonneg_left h3 g1.le
    have e3 : S.r u v2 * (-S.nu u v2) ≤ R * (-S.nu u v2) := mul_le_mul_of_nonneg_right h2 n2.le
    have e4 : R * (9 / 100 * S.ga u v1) ≤ R * (-S.nu u v2) := by linarith
    have e5 := le_of_mul_le_mul_left e4 hR
    linarith
  -- (b)
  have hb : (S.nu u v2 * S.ze u v2 - S.nu u v1 * S.ze u v1) ^ 2 ≤
      S.ga u v2 * (1 / 4 * (-S.nu u v2)) := by
    refine (cs_W S hu h1 h12).trans ?_
    have e1 : -S.nu u v2 * Real.log (S.r u v2) - -S.nu u v2 * Real.log (S.r u v1) ≤
        1 / 4 * (-S.nu u v2) := by
      have := mul_le_mul_of_nonneg_left hL n2.le
      linarith
    have e2 : 0 ≤ S.ga u v2 - S.ga u v1 := by linarith [S.ga_mono_v hu h1 h12]
    calc (S.ga u v2 - S.ga u v1) *
          (-S.nu u v2 * Real.log (S.r u v2) - -S.nu u v2 * Real.log (S.r u v1))
        ≤ (S.ga u v2 - S.ga u v1) * (1 / 4 * (-S.nu u v2)) := mul_le_mul_of_nonneg_left e1 e2
      _ ≤ S.ga u v2 * (1 / 4 * (-S.nu u v2)) :=
          mul_le_mul_of_nonneg_right (by linarith) (by linarith)
  -- (c)
  have w1 := W_sq S hu h1
  have w2 := W_sq S hu hu2
  have hG1 : 0 ≤ S.f u v1 * (-S.nu u v1) * S.ze u v1 ^ 2 := by positivity
  have c1 : (S.nu u v2 * S.ze u v2) ^ 2 ≤ 2 * (S.nu u v1 * S.ze u v1) ^ 2 +
      2 * (S.nu u v2 * S.ze u v2 - S.nu u v1 * S.ze u v1) ^ 2 := by
    linarith [sq_nonneg (S.nu u v2 * S.ze u v2 - 2 * (S.nu u v1 * S.ze u v1))]
  have c2 : S.ga u v1 * (S.f u v1 * (-S.nu u v1) * S.ze u v1 ^ 2) ≤
      100 / 9 * (S.f u v2 * S.ga u v2) * (S.f u v1 * (-S.nu u v1) * S.ze u v1 ^ 2) := by
    rw [← S.neg_nu_eq hu hu2]
    exact mul_le_mul_of_nonneg_right ha hG1
  have c3 : S.ga u v2 * (S.f u v2 * (-S.nu u v2) * S.ze u v2 ^ 2) ≤
      S.ga u v2 * (200 / 9 * S.f u v2 * (S.f u v1 * (-S.nu u v1) * S.ze u v1 ^ 2) +
        1 / 2 * (-S.nu u v2)) := by
    rw [← w2]
    rw [w1] at c1
    linarith
  exact le_of_mul_le_mul_left c3 g2

/-- The derivative of `(r₂ - 2 m₂) exp (c (m₁ - k)) - e r₂/2` along an ingoing ray. -/
private lemma deriv_F (c k e : ℝ) (hu : 1 < u) (h1 : u < v1) (h2 : u < v2) :
    HasDerivAt (fun x => (S.r x v2 - 2 * S.m x v2) * Real.exp (c * (S.m x v1 - k)) -
        1 / 2 * e * S.r x v2)
      ((S.nu u v2 - 2 * (1 / 2 * S.f u v2 * S.nu u v2 * S.ze u v2 ^ 2)) *
          Real.exp (c * (S.m u v1 - k)) +
        (S.r u v2 - 2 * S.m u v2) * (Real.exp (c * (S.m u v1 - k)) *
          (c * (1 / 2 * S.f u v1 * S.nu u v1 * S.ze u v1 ^ 2))) -
        1 / 2 * e * S.nu u v2) u :=
  (((S.r_u u v2 hu h2).sub ((S.m_u u v2 hu h2).const_mul 2)).mul
    ((((S.m_u u v1 hu h1).sub_const k).const_mul c).exp)).sub ((S.r_u u v2 hu h2).const_mul _)

/-- Step (d), algebra: the sign of the derivative of `deriv_F`. -/
private lemma sign_F {f2 r2 n2 G1 G2 X e c : ℝ} (hf2 : 0 < f2) (hn2 : 0 < n2) (hG1 : 0 ≤ G1)
    (heX : e ≤ X) (hX : 0 < X) (hc : 400 / 9 ≤ c * r2)
    (hG2 : G2 ≤ 200 / 9 * f2 * G1 + 1 / 2 * n2) :
    (-n2 + G2) * X - f2 * r2 * (X * (c * (1 / 2 * G1))) + 1 / 2 * e * n2 ≤ 0 := by
  have h1 : (-n2 + G2) * X ≤ (200 / 9 * f2 * G1 - 1 / 2 * n2) * X :=
    mul_le_mul_of_nonneg_right (by linarith) hX.le
  have h2 : 0 ≤ 1 / 2 * (f2 * G1 * X) * (c * r2 - 400 / 9) :=
    mul_nonneg (by positivity) (by linarith)
  have h3 : 0 ≤ 1 / 2 * n2 * (X - e) := mul_nonneg (by positivity) (by linarith)
  linarith

end

/-! ### The theorem -/

/-- Lemma 1: every solution on all of `Q` (hypothesis (i)) satisfies `f ≥ g_*`. -/
theorem gap (S : Sol) : S.Gap gStar := by
  intro u0 v2 hu0 huv2
  obtain ⟨R, hR⟩ : ∃ R, S.r u0 v2 = R := ⟨_, rfl⟩
  have hRpos : 0 < R := hR ▸ S.r_pos hu0 huv2
  -- the point `v₁` with `r(u₀, v₁) = (1 - d) R`
  have hcv : ContinuousOn (fun y => S.r u0 y) (Icc u0 v2) :=
    (contOn_v S.cont_r hu0).mono (fun y hy => hy.1)
  obtain ⟨v1, hv1, hrv1⟩ : 41 / 50 * R ∈ (fun y => S.r u0 y) '' Icc u0 v2 :=
    intermediate_value_Icc huv2.le hcv
      ⟨by rw [S.r_diag u0 hu0]; positivity, by rw [hR]; linarith⟩
  replace hrv1 : S.r u0 v1 = 41 / 50 * R := hrv1
  have hu0v1 : u0 < v1 := S.lt_of_r_pos hv1.1 hu0 (by rw [hrv1]; positivity)
  have hv12 : v1 ≤ v2 := hv1.2
  -- `r₂ - r₁` is nonincreasing in `u`
  have hc1 : ContinuousOn (fun x => S.r x v1) (Icc u0 v1) :=
    (contOn_u S.cont_r v1).mono (fun x hx => ⟨hu0.trans hx.1, hx.2⟩)
  have hc2 : ContinuousOn (fun x => S.r x v2) (Icc u0 v1) :=
    (contOn_u S.cont_r v2).mono (fun x hx => ⟨hu0.trans hx.1, hx.2.trans hv12⟩)
  have hdiff : ∀ x ∈ Icc u0 v1, S.r x v2 - S.r x v1 ≤ 9 / 50 * R := by
    intro x hx
    have hsub : Icc u0 x ⊆ Icc u0 v1 := Icc_subset_Icc_right hx.2
    have h := le_of_deriv_nonpos (F := fun x => S.r x v2 - S.r x v1)
      (F' := fun x => S.nu x v2 - S.nu x v1) hx.1 ((hc2.mono hsub).sub (hc1.mono hsub))
      (fun y hy => (S.r_u y v2 (hu0.trans_lt hy.1) (hy.2.trans_le (hx.2.trans hv12))).sub
        (S.r_u y v1 (hu0.trans_lt hy.1) (hy.2.trans_le hx.2)))
      (fun y hy => by
        linarith [S.nu_anti_v (hu0.trans hy.1.le) (hy.2.le.trans hx.2) hv12])
    linarith
  -- the point `u₁` with `r(u₁, v₂) = (1 - d/2) R`
  have hv1' : 1 ≤ v1 := hu0.trans hu0v1.le
  obtain ⟨u1, hu1, hru1⟩ : 91 / 100 * R ∈ (fun x => S.r x v2) '' Icc u0 v1 := by
    refine intermediate_value_Icc' hu0v1.le hc2 ⟨?_, ?_⟩
    · have h := hdiff v1 (right_mem_Icc.2 hu0v1.le)
      rw [S.r_diag v1 hv1'] at h
      change S.r v1 v2 ≤ _
      linarith
    · change _ ≤ S.r u0 v2
      linarith
  replace hru1 : S.r u1 v2 = 91 / 100 * R := hru1
  have hu1v1 : u1 < v1 := by
    refine lt_of_le_of_ne hu1.2 (fun h => ?_)
    have h' := hdiff v1 (right_mem_Icc.2 hu0v1.le)
    rw [S.r_diag v1 hv1', ← h, hru1] at h'
    linarith
  have hu1v2 : u1 < v2 := hu1v1.trans_le hv12
  -- the bound for the mass at `(u₀, v₁)`
  have hm1 : S.m u0 v1 < 41 / 100 * R := by
    have := S.two_m_lt_r hu0 hu0v1
    rw [hrv1] at this
    linarith
  -- the monotone quantity
  obtain ⟨c, hc⟩ : ∃ c, c = 400 / 9 / (91 / 100 * R) := ⟨_, rfl⟩
  have hcpos : 0 < c := by rw [hc]; positivity
  have hcR : c * (91 / 100 * R) = 400 / 9 := by rw [hc]; field_simp
  obtain ⟨e, he⟩ : ∃ e, e = Real.exp (-(200 / 9)) := ⟨_, rfl⟩
  have hepos : 0 < e := by rw [he]; exact Real.exp_pos _
  have hsub1 : Icc u0 u1 ⊆ Icc u0 v1 := Icc_subset_Icc_right hu1.2
  have hcm1 : ContinuousOn (fun x => S.m x v1) (Icc u0 u1) :=
    (contOn_u S.cont_m v1).mono (fun x hx => ⟨hu0.trans hx.1, hx.2.trans hu1.2⟩)
  have hcm2 : ContinuousOn (fun x => S.m x v2) (Icc u0 u1) :=
    (contOn_u S.cont_m v2).mono (fun x hx => ⟨hu0.trans hx.1, hx.2.trans hu1v2.le⟩)
  have hcF : ContinuousOn (fun x => (S.r x v2 - 2 * S.m x v2) *
      Real.exp (c * (S.m x v1 - S.m u0 v1)) - 1 / 2 * e * S.r x v2) (Icc u0 u1) :=
    (((hc2.mono hsub1).sub (continuousOn_const.mul hcm2)).mul
      (Real.continuous_exp.comp_continuousOn
        (continuousOn_const.mul (hcm1.sub continuousOn_const)))).sub
      (continuousOn_const.mul (hc2.mono hsub1))
  have key := le_of_deriv_nonpos hu1.1 hcF
    (fun x hx => deriv_F S c (S.m u0 v1) e (hu0.trans_lt hx.1) (hx.2.trans hu1v1)
      (hx.2.trans hu1v2))
    (fun x hx => by
      have hx1 : 1 ≤ x := hu0.trans hx.1.le
      have hxv1 : x < v1 := hx.2.trans hu1v1
      have hxv2 : x < v2 := hx.2.trans hu1v2
      have q1 : 91 / 100 * R ≤ S.r x v2 := by
        rw [← hru1]; exact S.r_le_u hx1 hx.2.le hu1v2.le
      have q2 : S.r x v2 ≤ R := by
        rw [← hR]; exact S.r_le_u hu0 hx.1.le hxv2.le
      have q3 : S.r x v1 ≤ 41 / 50 * R := by
        rw [← hrv1]; exact S.r_le_u hu0 hx.1.le hxv1.le
      have q4 := hdiff x ⟨hx.1.le, hxv1.le⟩
      have hG2 := flux_le S hx1 hxv1 hv12 hRpos q2 (by linarith) (by linarith)
      have f1 := S.f_pos' hx1 hxv1
      have f2 := S.f_pos' hx1 hxv2
      have n1 : 0 < -S.nu x v1 := by linarith [S.nu_neg x v1 hx1 hxv1.le]
      have n2 : 0 < -S.nu x v2 := by linarith [S.nu_neg x v2 hx1 hxv2.le]
      have hG1 : 0 ≤ S.f x v1 * (-S.nu x v1) * S.ze x v1 ^ 2 := by positivity
      have hX : e ≤ Real.exp (c * (S.m x v1 - S.m u0 v1)) := by
        rw [he]
        refine Real.exp_le_exp.2 ?_
        have m0 := S.m_nonneg hx1 hxv1.le
        have m1 : c * (S.m u0 v1 - S.m x v1) ≤ c * (91 / 200 * R) :=
          mul_le_mul_of_nonneg_left (by linarith) hcpos.le
        linarith
      have hcr : 400 / 9 ≤ c * S.r x v2 := by
        rw [← hcR]; exact mul_le_mul_of_nonneg_left q1 hcpos.le
      have hA : S.r x v2 - 2 * S.m x v2 = S.f x v2 * S.r x v2 := by
        have := (S.r_pos hx1 hxv2).ne'
        unfold Sol.f fOf
        field_simp
      have h := sign_F f2 n2 hG1 hX (Real.exp_pos _) hcr hG2
      rw [hA]
      linarith)
  -- conclusion
  have hA1 : 0 ≤ S.r u1 v2 - 2 * S.m u1 v2 := by
    linarith [S.two_m_lt_r (hu0.trans hu1.1) hu1v2]
  have hA2 : 0 ≤ (S.r u1 v2 - 2 * S.m u1 v2) * Real.exp (c * (S.m u1 v1 - S.m u0 v1)) :=
    mul_nonneg hA1 (Real.exp_pos _).le
  have hA0 : S.r u0 v2 - 2 * S.m u0 v2 = S.f u0 v2 * R := by
    unfold Sol.f fOf
    rw [hR]
    field_simp
  simp only [sub_self, mul_zero, Real.exp_zero, mul_one] at key
  rw [hA0, hru1, hR] at key
  rw [hru1] at hA2
  have h1 : R * (9 / 200 * e) ≤ R * S.f u0 v2 := by linarith
  have h2 := le_of_mul_le_mul_left h1 hRpos
  rw [he] at h2
  exact gStar_le.trans h2

end ScalarCollapse
