import ScalarCollapse.FarBasic

/-!
# The gap bound in the far region (Lemma 1 with a general `d`)

The proof is the one of `Gap.lean`, with a general `d ≤ 9/50` instead of `9/50`. In the auxiliary
lemmas `k` stands for `4/d`; only `k * d = 4` is used. The derivatives along the cones need
`-v < u`, so the lemmas on the cone `C_u` assume `-v₁ < u`; they are applied for `u > u₀ ≥ -v₁`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-! ### Auxiliary lemmas -/

namespace FarGap

variable {a : ℝ} (T : Far a) {u v1 v2 : ℝ}

/-- Step (a): `γ₁ (r₂ - r₁) ≤ r₂ (-ν₂)`. -/
lemma ga_mul_le (hv : a ≤ v1) (hu : -v1 < u) (h1 : u < v1) (h12 : v1 ≤ v2) :
    T.ga u v1 * (T.r u v2 - T.r u v1) ≤ T.r u v2 * (-T.nu u v2) := by
  have hd : ∀ y, v1 ≤ y → HasDerivAt (fun y => T.r u y * (-T.nu u y) - T.ga u v1 * T.r u y)
      (T.lam u y * T.ga u y - T.ga u v1 * T.lam u y) y := fun y hy =>
    (T.rnu_v (hv.trans hy) (by linarith) (h1.trans_le hy)).sub
      ((T.r_v u y (hv.trans hy) (by linarith) (h1.trans_le hy)).const_mul _)
  have key := le_of_deriv_nonneg (F := fun y => T.r u y * (-T.nu u y) - T.ga u v1 * T.r u y)
    (F' := fun y => T.lam u y * T.ga u y - T.ga u v1 * T.lam u y) h12
    (fun y hy => (hd y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => hd y hy.1.le)
    (fun y hy => by
      have e1 := T.ga_mono_v hv hu.le h1 hy.1.le
      have e2 := T.lam_pos u y (hv.trans hy.1.le) (by linarith [hy.1]) (h1.trans hy.1).le
      have e3 : 0 ≤ T.lam u y * (T.ga u y - T.ga u v1) := mul_nonneg e2.le (by linarith)
      linarith)
  have e3 := T.r_pos hv hu.le h1
  have e4 := T.nu_neg u v1 hv hu.le h1.le
  have e5 : 0 ≤ T.r u v1 * (-T.nu u v1) := mul_nonneg e3.le (by linarith)
  linarith

/-- Step (b): Cauchy–Schwarz for `W = ν ζ` on `[v₁, v₂]`. -/
lemma cs_W (hv : a ≤ v1) (hu : -v1 < u) (h1 : u < v1) (h12 : v1 ≤ v2) :
    (T.nu u v2 * T.ze u v2 - T.nu u v1 * T.ze u v1) ^ 2 ≤
      (T.ga u v2 - T.ga u v1) *
        (-T.nu u v2 * Real.log (T.r u v2) - -T.nu u v2 * Real.log (T.r u v1)) := by
  have dI : ∀ y, v1 ≤ y → HasDerivAt (fun y => T.nu u y * T.ze u y)
      (-(T.nu u y / T.r u y) * T.lam u y * T.th u y) y := fun y hy =>
    T.nuze_v (hv.trans hy) (by linarith) (h1.trans_le hy)
  have dJ : ∀ y, v1 ≤ y → HasDerivAt (fun y => T.ga u y)
      (T.ga u y * (T.lam u y * T.th u y ^ 2 / T.r u y)) y := fun y hy =>
    T.ga_v (hv.trans hy) (by linarith) (h1.trans_le hy)
  have dK : ∀ y, v1 ≤ y → HasDerivAt (fun y => -T.nu u v2 * Real.log (T.r u y))
      (-T.nu u v2 * (T.lam u y / T.r u y)) y := fun y hy =>
    (T.log_r_v (hv.trans hy) (by linarith) (h1.trans_le hy)).const_mul _
  have hn2 : 0 < -T.nu u v2 := by
    linarith [T.nu_neg u v2 (hv.trans h12) (by linarith) (h1.le.trans h12)]
  refine cs_deriv (I := fun y => T.nu u y * T.ze u y) (J := fun y => T.ga u y)
    (K := fun y => -T.nu u v2 * Real.log (T.r u y)) h12
    (fun y hy => (dI y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => (dJ y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => (dK y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => dI y hy.1.le) (fun y hy => dJ y hy.1.le) (fun y hy => dK y hy.1.le)
    (fun y hy => ?_) (fun y hy => ?_) (fun y hy => ?_)
  · have h0 : -y ≤ u := by linarith [hy.1]
    have e1 := T.ga_pos (hv.trans hy.1.le) h0 (h1.trans hy.1)
    have e2 := T.lam_pos u y (hv.trans hy.1.le) h0 (h1.trans hy.1).le
    have e3 := T.r_pos (hv.trans hy.1.le) h0 (h1.trans hy.1)
    positivity
  · have h0 : -y ≤ u := by linarith [hy.1]
    have e2 := T.lam_pos u y (hv.trans hy.1.le) h0 (h1.trans hy.1).le
    have e3 := T.r_pos (hv.trans hy.1.le) h0 (h1.trans hy.1)
    positivity
  · have huy : u < y := h1.trans hy.1
    have hvy : a ≤ y := hv.trans hy.1.le
    have h0 : -y ≤ u := by linarith [hy.1]
    have a1 : -T.nu u y ≤ T.ga u y := T.neg_nu_le_ga hvy h0 huy
    have a2 : -T.nu u y ≤ -T.nu u v2 := by linarith [T.nu_anti_v hvy h0 huy.le hy.2.le]
    have a3 : 0 < -T.nu u y := by linarith [T.nu_neg u y hvy h0 huy.le]
    have a4 : T.nu u y ^ 2 ≤ T.ga u y * (-T.nu u v2) := by
      calc T.nu u y ^ 2 = -T.nu u y * -T.nu u y := by ring
        _ ≤ T.ga u y * (-T.nu u v2) := mul_le_mul a1 a2 a3.le (a3.le.trans a1)
    calc (-(T.nu u y / T.r u y) * T.lam u y * T.th u y) ^ 2
        = T.nu u y ^ 2 * (T.lam u y * T.th u y / T.r u y) ^ 2 := by ring
      _ ≤ T.ga u y * (-T.nu u v2) * (T.lam u y * T.th u y / T.r u y) ^ 2 :=
          mul_le_mul_of_nonneg_right a4 (sq_nonneg _)
      _ = T.ga u y * (T.lam u y * T.th u y ^ 2 / T.r u y) *
            (-T.nu u v2 * (T.lam u y / T.r u y)) := by ring

/-- `(ν ζ)² = γ · f (-ν) ζ²`. -/
lemma W_sq (hv : a ≤ v1) (hu : -v1 ≤ u) (h1 : u < v1) :
    (T.nu u v1 * T.ze u v1) ^ 2 =
      T.ga u v1 * (T.f u v1 * (-T.nu u v1) * T.ze u v1 ^ 2) := by
  have h := T.neg_nu_eq hv hu h1
  calc (T.nu u v1 * T.ze u v1) ^ 2 = -T.nu u v1 * (-T.nu u v1) * T.ze u v1 ^ 2 := by ring
    _ = T.f u v1 * T.ga u v1 * (-T.nu u v1) * T.ze u v1 ^ 2 := by rw [← h]
    _ = _ := by ring

/-- Step (c): the flux through `v = v₂` is controlled by the flux through `v = v₁`. -/
lemma flux_le {d k : ℝ} (hk : 0 < k) (hkd : k * d = 4) (hv : a ≤ v1) (hu : -v1 < u)
    (h1 : u < v1) (h12 : v1 ≤ v2) {R : ℝ} (hR : 0 < R)
    (h2 : T.r u v2 ≤ R) (h3 : d / 2 * R ≤ T.r u v2 - T.r u v1)
    (h4 : T.r u v2 - T.r u v1 ≤ 1 / 4 * T.r u v1) :
    T.f u v2 * (-T.nu u v2) * T.ze u v2 ^ 2 ≤
      k * T.f u v2 * (T.f u v1 * (-T.nu u v1) * T.ze u v1 ^ 2) +
        1 / 2 * (-T.nu u v2) := by
  have hv2 : a ≤ v2 := hv.trans h12
  have hu' : -v2 ≤ u := by linarith
  have hu2 : u < v2 := h1.trans_le h12
  have r1 := T.r_pos hv hu.le h1
  have r2 := T.r_pos hv2 hu' hu2
  have g1 := T.ga_pos hv hu.le h1
  have g2 := T.ga_pos hv2 hu' hu2
  have n1 : 0 < -T.nu u v1 := by linarith [T.nu_neg u v1 hv hu.le h1.le]
  have n2 : 0 < -T.nu u v2 := by linarith [T.nu_neg u v2 hv2 hu' hu2.le]
  have f1 := T.f_pos' hv hu.le h1
  -- the logarithm
  have hL : Real.log (T.r u v2) - Real.log (T.r u v1) ≤ 1 / 4 := by
    rw [← Real.log_div r2.ne' r1.ne']
    have e1 := Real.log_le_sub_one_of_pos (div_pos r2 r1)
    have e2 : T.r u v2 / T.r u v1 ≤ 5 / 4 := by
      rw [div_le_iff₀ r1]
      linarith
    linarith
  -- (a)
  have ha : T.ga u v1 ≤ k / 2 * (-T.nu u v2) := by
    have e1 := ga_mul_le T hv hu h1 h12
    have e2 : T.ga u v1 * (d / 2 * R) ≤ T.ga u v1 * (T.r u v2 - T.r u v1) :=
      mul_le_mul_of_nonneg_left h3 g1.le
    have e3 : T.r u v2 * (-T.nu u v2) ≤ R * (-T.nu u v2) := mul_le_mul_of_nonneg_right h2 n2.le
    have e4 : R * (d / 2 * T.ga u v1) ≤ R * (-T.nu u v2) := by linarith
    have e5 := le_of_mul_le_mul_left e4 hR
    calc T.ga u v1 = k * d / 4 * T.ga u v1 := by rw [hkd]; ring
      _ = k / 2 * (d / 2 * T.ga u v1) := by ring
      _ ≤ k / 2 * (-T.nu u v2) := mul_le_mul_of_nonneg_left e5 (by positivity)
  -- (b)
  have hb : (T.nu u v2 * T.ze u v2 - T.nu u v1 * T.ze u v1) ^ 2 ≤
      T.ga u v2 * (1 / 4 * (-T.nu u v2)) := by
    refine (cs_W T hv hu h1 h12).trans ?_
    have e1 : -T.nu u v2 * Real.log (T.r u v2) - -T.nu u v2 * Real.log (T.r u v1) ≤
        1 / 4 * (-T.nu u v2) := by
      have := mul_le_mul_of_nonneg_left hL n2.le
      linarith
    have e2 : 0 ≤ T.ga u v2 - T.ga u v1 := by linarith [T.ga_mono_v hv hu.le h1 h12]
    calc (T.ga u v2 - T.ga u v1) *
          (-T.nu u v2 * Real.log (T.r u v2) - -T.nu u v2 * Real.log (T.r u v1))
        ≤ (T.ga u v2 - T.ga u v1) * (1 / 4 * (-T.nu u v2)) := mul_le_mul_of_nonneg_left e1 e2
      _ ≤ T.ga u v2 * (1 / 4 * (-T.nu u v2)) :=
          mul_le_mul_of_nonneg_right (by linarith) (by linarith)
  -- (c)
  have w1 := W_sq T hv hu.le h1
  have w2 := W_sq T hv2 hu' hu2
  have hG1 : 0 ≤ T.f u v1 * (-T.nu u v1) * T.ze u v1 ^ 2 := by positivity
  have c1 : (T.nu u v2 * T.ze u v2) ^ 2 ≤ 2 * (T.nu u v1 * T.ze u v1) ^ 2 +
      2 * (T.nu u v2 * T.ze u v2 - T.nu u v1 * T.ze u v1) ^ 2 := by
    linarith [sq_nonneg (T.nu u v2 * T.ze u v2 - 2 * (T.nu u v1 * T.ze u v1))]
  have c2 : T.ga u v1 * (T.f u v1 * (-T.nu u v1) * T.ze u v1 ^ 2) ≤
      k / 2 * (T.f u v2 * T.ga u v2) * (T.f u v1 * (-T.nu u v1) * T.ze u v1 ^ 2) := by
    rw [← T.neg_nu_eq hv2 hu' hu2]
    exact mul_le_mul_of_nonneg_right ha hG1
  have c3 : T.ga u v2 * (T.f u v2 * (-T.nu u v2) * T.ze u v2 ^ 2) ≤
      T.ga u v2 * (k * T.f u v2 * (T.f u v1 * (-T.nu u v1) * T.ze u v1 ^ 2) +
        1 / 2 * (-T.nu u v2)) := by
    rw [← w2]
    rw [w1] at c1
    linarith
  exact le_of_mul_le_mul_left c3 g2

/-- The derivative of `(r₂ - 2 m₂) exp (c (m₁ - m0)) - e r₂/2` along an ingoing ray. -/
lemma deriv_F (c m0 e : ℝ) (hv : a ≤ v1) (hv2 : a ≤ v2) (hu : -v1 < u) (hu' : -v2 < u)
    (h1 : u < v1) (h2 : u < v2) :
    HasDerivAt (fun x => (T.r x v2 - 2 * T.m x v2) * Real.exp (c * (T.m x v1 - m0)) -
        1 / 2 * e * T.r x v2)
      ((T.nu u v2 - 2 * (1 / 2 * T.f u v2 * T.nu u v2 * T.ze u v2 ^ 2)) *
          Real.exp (c * (T.m u v1 - m0)) +
        (T.r u v2 - 2 * T.m u v2) * (Real.exp (c * (T.m u v1 - m0)) *
          (c * (1 / 2 * T.f u v1 * T.nu u v1 * T.ze u v1 ^ 2))) -
        1 / 2 * e * T.nu u v2) u :=
  (((T.r_u u v2 hv2 hu' h2).sub ((T.m_u u v2 hv2 hu' h2).const_mul 2)).mul
    ((((T.m_u u v1 hv hu h1).sub_const m0).const_mul c).exp)).sub
      ((T.r_u u v2 hv2 hu' h2).const_mul _)

/-- Step (d), algebra: the sign of the derivative of `deriv_F`. -/
lemma sign_F {f2 r2 n2 G1 G2 X e c k : ℝ} (hf2 : 0 < f2) (hn2 : 0 < n2) (hG1 : 0 ≤ G1)
    (heX : e ≤ X) (hX : 0 < X) (hc : 2 * k ≤ c * r2)
    (hG2 : G2 ≤ k * f2 * G1 + 1 / 2 * n2) :
    (-n2 + G2) * X - f2 * r2 * (X * (c * (1 / 2 * G1))) + 1 / 2 * e * n2 ≤ 0 := by
  have h1 : (-n2 + G2) * X ≤ (k * f2 * G1 - 1 / 2 * n2) * X :=
    mul_le_mul_of_nonneg_right (by linarith) hX.le
  have h2 : 0 ≤ 1 / 2 * (f2 * G1 * X) * (c * r2 - 2 * k) :=
    mul_nonneg (by positivity) (by linarith)
  have h3 : 0 ≤ 1 / 2 * n2 * (X - e) := mul_nonneg (by positivity) (by linarith)
  linarith

end FarGap

/-! ### The theorem -/

/-- Lemma 1 for the far region: if the cone `C_u` contains a point `(u, v₁)`, `v₁ ≥ a`, with
`r(u,v₁) = (1-d) r(u,v₂)`, then `f(u,v₂) ≥ (d/4) e^{-4/d}`. -/
theorem far_gap {d : ℝ} (hd : 0 < d) (hd1 : d ≤ 9 / 50) {a : ℝ} (T : Far a) {u v1 v2 : ℝ}
    (hv1 : a ≤ v1) (h12 : v1 ≤ v2) (hu : -v1 ≤ u) (huv : u < v1)
    (hr : T.r u v1 = (1 - d) * T.r u v2) : d / 4 * Real.exp (-(4 / d)) ≤ T.f u v2 := by
  have hv2 : a ≤ v2 := hv1.trans h12
  have hu2 : -v2 ≤ u := by linarith
  have huv2 : u < v2 := huv.trans_le h12
  obtain ⟨R, hR⟩ : ∃ R, T.r u v2 = R := ⟨_, rfl⟩
  have hRpos : 0 < R := hR ▸ T.r_pos hv2 hu2 huv2
  rw [hR] at hr
  have hdR : d * R ≤ 9 / 50 * R := mul_le_mul_of_nonneg_right hd1 hRpos.le
  have hdR0 : 0 < d * R := mul_pos hd hRpos
  obtain ⟨k, hk⟩ : ∃ k, k = 4 / d := ⟨_, rfl⟩
  have hkd : k * d = 4 := by rw [hk]; exact div_mul_cancel₀ _ hd.ne'
  have hkpos : 0 < k := by rw [hk]; positivity
  -- `r₂ - r₁` is nonincreasing in `u`
  have hc1 : ContinuousOn (fun x => T.r x v1) (Icc u v1) :=
    (Far.contOn_u T.cont_r hv1).mono (fun x hx => ⟨hu.trans hx.1, hx.2⟩)
  have hc2 : ContinuousOn (fun x => T.r x v2) (Icc u v1) :=
    (Far.contOn_u T.cont_r hv2).mono (fun x hx => ⟨hu2.trans hx.1, hx.2.trans h12⟩)
  have hdiff : ∀ x ∈ Icc u v1, T.r x v2 - T.r x v1 ≤ d * R := by
    intro x hx
    have hsub : Icc u x ⊆ Icc u v1 := Icc_subset_Icc_right hx.2
    have h := le_of_deriv_nonpos (F := fun x => T.r x v2 - T.r x v1)
      (F' := fun x => T.nu x v2 - T.nu x v1) hx.1 ((hc2.mono hsub).sub (hc1.mono hsub))
      (fun y hy => (T.r_u y v2 hv2 (hu2.trans_lt hy.1) (hy.2.trans_le (hx.2.trans h12))).sub
        (T.r_u y v1 hv1 (hu.trans_lt hy.1) (hy.2.trans_le hx.2)))
      (fun y hy => by
        linarith [T.nu_anti_v hv1 (hu.trans hy.1.le) (hy.2.le.trans hx.2) h12])
    linarith
  -- the point `u₁` with `r(u₁, v₂) = (1 - d/2) R`
  obtain ⟨u1, hu1, hru1⟩ : (1 - d / 2) * R ∈ (fun x => T.r x v2) '' Icc u v1 := by
    refine intermediate_value_Icc' huv.le hc2 ⟨?_, ?_⟩
    · have h := hdiff v1 (right_mem_Icc.2 huv.le)
      rw [T.r_diag v1 hv1] at h
      change T.r v1 v2 ≤ _
      linarith
    · change _ ≤ T.r u v2
      linarith
  replace hru1 : T.r u1 v2 = (1 - d / 2) * R := hru1
  have hu1v1 : u1 < v1 := by
    refine lt_of_le_of_ne hu1.2 (fun h => ?_)
    have h' := hdiff v1 (right_mem_Icc.2 huv.le)
    rw [T.r_diag v1 hv1, ← h, hru1] at h'
    linarith
  have hu1v2 : u1 < v2 := hu1v1.trans_le h12
  -- the bound for the mass at `(u₀, v₁)`
  have hm1 : T.m u v1 < (1 - d) / 2 * R := by
    have := T.two_m_lt_r hv1 hu huv
    rw [hr] at this
    linarith
  -- the monotone quantity
  have hd2 : 0 < 1 - d / 2 := by linarith
  have hR2 : 0 < (1 - d / 2) * R := mul_pos hd2 hRpos
  obtain ⟨c, hc⟩ : ∃ c, c = 2 * k / ((1 - d / 2) * R) := ⟨_, rfl⟩
  have hcpos : 0 < c := by rw [hc]; exact div_pos (mul_pos two_pos hkpos) hR2
  have hcR : c * ((1 - d / 2) * R) = 2 * k := by rw [hc]; exact div_mul_cancel₀ _ hR2.ne'
  obtain ⟨e, he⟩ : ∃ e, e = Real.exp (-k) := ⟨_, rfl⟩
  have hsub1 : Icc u u1 ⊆ Icc u v1 := Icc_subset_Icc_right hu1.2
  have hcm1 : ContinuousOn (fun x => T.m x v1) (Icc u u1) :=
    (Far.contOn_u T.cont_m hv1).mono (fun x hx => ⟨hu.trans hx.1, hx.2.trans hu1.2⟩)
  have hcm2 : ContinuousOn (fun x => T.m x v2) (Icc u u1) :=
    (Far.contOn_u T.cont_m hv2).mono (fun x hx => ⟨hu2.trans hx.1, hx.2.trans hu1v2.le⟩)
  have hcF : ContinuousOn (fun x => (T.r x v2 - 2 * T.m x v2) *
      Real.exp (c * (T.m x v1 - T.m u v1)) - 1 / 2 * e * T.r x v2) (Icc u u1) :=
    (((hc2.mono hsub1).sub (continuousOn_const.mul hcm2)).mul
      (Real.continuous_exp.comp_continuousOn
        (continuousOn_const.mul (hcm1.sub continuousOn_const)))).sub
      (continuousOn_const.mul (hc2.mono hsub1))
  have key := le_of_deriv_nonpos hu1.1 hcF
    (fun x hx => FarGap.deriv_F T c (T.m u v1) e hv1 hv2 (hu.trans_lt hx.1) (hu2.trans_lt hx.1)
      (hx.2.trans hu1v1) (hx.2.trans hu1v2))
    (fun x hx => by
      have hx1 : -v1 < x := hu.trans_lt hx.1
      have hx2 : -v2 < x := hu2.trans_lt hx.1
      have hxv1 : x < v1 := hx.2.trans hu1v1
      have hxv2 : x < v2 := hx.2.trans hu1v2
      have q1 : (1 - d / 2) * R ≤ T.r x v2 := by
        rw [← hru1]; exact T.r_le_u hv2 hx2.le hx.2.le hu1v2.le
      have q2 : T.r x v2 ≤ R := by
        rw [← hR]; exact T.r_le_u hv2 hu2 hx.1.le hxv2.le
      have q3 : T.r x v1 ≤ (1 - d) * R := by
        rw [← hr]; exact T.r_le_u hv1 hu hx.1.le hxv1.le
      have q4 := hdiff x ⟨hx.1.le, hxv1.le⟩
      have hG2 := FarGap.flux_le T hkpos hkd hv1 hx1 hxv1 h12 hRpos q2 (by linarith) (by linarith)
      have f1 := T.f_pos' hv1 hx1.le hxv1
      have f2 := T.f_pos' hv2 hx2.le hxv2
      have n1 : 0 < -T.nu x v1 := by linarith [T.nu_neg x v1 hv1 hx1.le hxv1.le]
      have n2 : 0 < -T.nu x v2 := by linarith [T.nu_neg x v2 hv2 hx2.le hxv2.le]
      have hG1 : 0 ≤ T.f x v1 * (-T.nu x v1) * T.ze x v1 ^ 2 := by positivity
      have hX : e ≤ Real.exp (c * (T.m x v1 - T.m u v1)) := by
        rw [he]
        refine Real.exp_le_exp.2 ?_
        have m0 := T.m_nonneg hv1 hx1.le hxv1.le
        have m1 : c * (T.m u v1 - T.m x v1) ≤ c * (1 / 2 * ((1 - d / 2) * R)) :=
          mul_le_mul_of_nonneg_left (by linarith) hcpos.le
        linarith
      have hcr : 2 * k ≤ c * T.r x v2 := by
        rw [← hcR]; exact mul_le_mul_of_nonneg_left q1 hcpos.le
      have hA : T.r x v2 - 2 * T.m x v2 = T.f x v2 * T.r x v2 := by
        have := (T.r_pos hv2 hx2.le hxv2).ne'
        unfold Far.f fOf
        field_simp
      have h := FarGap.sign_F f2 n2 hG1 hX (Real.exp_pos _) hcr hG2
      rw [hA]
      linarith)
  -- conclusion
  have hA1 : 0 ≤ T.r u1 v2 - 2 * T.m u1 v2 := by
    linarith [T.two_m_lt_r hv2 (hu2.trans hu1.1) hu1v2]
  have hA2 : 0 ≤ (T.r u1 v2 - 2 * T.m u1 v2) * Real.exp (c * (T.m u1 v1 - T.m u v1)) :=
    mul_nonneg hA1 (Real.exp_pos _).le
  have hA0 : T.r u v2 - 2 * T.m u v2 = T.f u v2 * R := by
    unfold Far.f fOf
    rw [hR]
    field_simp
  simp only [sub_self, mul_zero, Real.exp_zero, mul_one] at key
  rw [hA0, hru1, hR] at key
  rw [hru1] at hA2
  have h1 : R * (d / 4 * e) ≤ R * T.f u v2 := by linarith
  have h2 := le_of_mul_le_mul_left h1 hRpos
  rwa [he, hk] at h2

end ScalarCollapse
