import ScalarCollapse.DomBasic

/-!
# Section 6.4: the curvature is unbounded at the end point of the centre
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace DomCurv

/-- The right-hand side of the equation for `∂_u ∂_r α` (the field `da_u` of `DSol`). -/
def rate (S : DSol) (u v : ℝ) : ℝ :=
  -S.nu u v * (2 * S.q u v * S.da u v +
    S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2))

variable (S : DSol) {u v : ℝ}

lemma da_u' (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.da x v) (rate S u v) u := S.da_u u v h hu huv

/-- Step 1: `μ ≤ C1 r²` for `1 ≤ u < us`, `u < v < us + ε`, if `2m/r³ ≤ C` near `(us, us)`. -/
lemma mu_bound {us ε C : ℝ} (hus : 1 < us) (hε : 0 < ε)
    (hD : S.D = {p | 1 ≤ p.1 ∧ p.1 < us ∧ p.1 ≤ p.2})
    (hC : ∀ u v, (u, v) ∈ S.D → us - ε < u → u < v → v < us + ε →
      2 * S.m u v / S.r u v ^ 3 ≤ C) :
    ∃ C1, 0 ≤ C1 ∧ ∀ u v, 1 ≤ u → u < us → u < v → v < us + ε →
      S.mu u v ≤ C1 * S.r u v ^ 2 := by
  have hu' : (max 1 (us - ε / 2), us + ε) ∈ S.D := by
    rw [hD]
    exact ⟨le_max_left _ _, max_lt hus (by linarith), max_le (by linarith) (by linarith)⟩
  obtain ⟨A, hA0, hA⟩ := DSol.bdd_past S.cont_da hu'
  have hC0 := le_max_right C 0
  have hCC := le_max_left C 0
  have hA4 : 0 ≤ A ^ 2 / 4 := by positivity
  refine ⟨max C 0 + A ^ 2 / 4, by linarith, fun u v h1 h2 h3 h4 => ?_⟩
  have h : (u, v) ∈ S.D := by
    rw [hD]
    exact ⟨h1, h2, h3.le⟩
  have hr := S.r_pos h h3
  rcases lt_or_ge (us - ε) u with h5 | h5
  · -- near the end point: the assumption
    have h6 := hC u v h h5 h3 h4
    have h7 : S.mu u v = 2 * S.m u v / S.r u v ^ 3 * S.r u v ^ 2 := by
      unfold DSol.mu
      field_simp
    rw [h7]
    exact mul_le_mul_of_nonneg_right (by linarith) (by positivity)
  · -- otherwise `(u,v)` is in the past of a point of the domain
    have h6 : u ≤ max 1 (us - ε / 2) := le_max_of_le_right (by linarith)
    have h7 := S.mu_le_of_da h h3 (X := A)
      (fun y hy1 hy2 => hA u y h1 h6 hy1.le (hy2.trans h4.le))
    have h8 : (A / 2 * S.r u v) ^ 2 = A ^ 2 / 4 * S.r u v ^ 2 := by ring
    rw [h8] at h7
    exact h7.trans (mul_le_mul_of_nonneg_right (by linarith) (by positivity))

/-- `q ≤ (C1/g) r`, if `f ≥ g` and `μ ≤ C1 r²`. -/
lemma q_le {g C1 : ℝ} (hg : 0 < g) (h : (u, v) ∈ S.D) (huv : u < v) (hf : g ≤ S.f u v)
    (hmu : S.mu u v ≤ C1 * S.r u v ^ 2) : S.q u v ≤ C1 / g * S.r u v := by
  have hr := S.r_pos h huv
  have hf0 := S.f_pos' h huv
  have h1 : 0 ≤ C1 * S.r u v ^ 2 := (S.mu_nonneg h).trans hmu
  rw [S.q_eq, div_le_iff₀ (mul_pos hf0 hr)]
  calc S.mu u v ≤ C1 * S.r u v ^ 2 := hmu
    _ ≤ C1 * S.r u v ^ 2 * (S.f u v / g) := le_mul_of_one_le_right h1 ((one_le_div hg).2 hf)
    _ = C1 / g * S.r u v * (S.f u v * S.r u v) := by ring

/-- Step 2: `-ν ≤ λ(u,u) exp (C1 r²/(2g))`, if `f ≥ g` and `μ ≤ C1 r²` on the cone. -/
lemma nu_bound {g C1 : ℝ} (hg : 0 < g) (h : (u, v) ∈ S.D)
    (hf : ∀ y, u < y → y ≤ v → g ≤ S.f u y)
    (hmu : ∀ y, u < y → y ≤ v → S.mu u y ≤ C1 * S.r u y ^ 2) :
    -S.nu u v ≤ S.lam u u * Real.exp (C1 / (2 * g) * S.r u v ^ 2) := by
  have hcr : ContinuousOn (fun y => S.r u y) (Icc u v) := DSol.contOn_v S.cont_r h
  have hcn : ContinuousOn (fun y => S.nu u y) (Icc u v) := DSol.contOn_v S.cont_nu h
  have hc1 : ContinuousOn (fun y => -(C1 / (2 * g) * S.r u y ^ 2)) (Icc u v) :=
    (continuousOn_const.mul (hcr.pow 2)).neg
  have hc2 : ContinuousOn (fun y => Real.exp (-(C1 / (2 * g) * S.r u y ^ 2))) (Icc u v) :=
    hc1.rexp
  -- `(-ν) exp (-(C1/(2g)) r²)` is nonincreasing along the cone
  have h1 := le_of_deriv_nonpos
    (F := fun y => -S.nu u y * Real.exp (-(C1 / (2 * g) * S.r u y ^ 2)))
    (F' := fun y => -S.nu u y * S.lam u y * Real.exp (-(C1 / (2 * g) * S.r u y ^ 2)) *
      (S.q u y - C1 / g * S.r u y))
    (S.le_of_mem h) (hcn.neg.mul hc2)
    (fun y hy => by
      have h0 := S.mem_v h hy.1.le hy.2.le
      have d1 : HasDerivAt (fun y => -S.nu u y) (-(S.q u y * S.lam u y * S.nu u y)) y :=
        (S.nu_v u y h0 hy.1).neg
      have d2 : HasDerivAt (fun y => -(C1 / (2 * g) * S.r u y ^ 2))
          (-(C1 / (2 * g) * (2 * S.r u y * S.lam u y))) y := by
        refine (((S.r_v u y h0 hy.1).pow 2).const_mul (C1 / (2 * g))).neg.congr_deriv ?_
        norm_num
      refine (d1.mul d2.exp).congr_deriv ?_
      field_simp
      ring)
    (fun y hy => by
      have h0 := S.mem_v h hy.1.le hy.2.le
      have h2 := q_le S hg h0 hy.1 (hf y hy.1 hy.2.le) (hmu y hy.1 hy.2.le)
      have h3 : 0 < -S.nu u y := by linarith [S.nu_neg u y h0]
      have h4 := S.lam_pos u y h0
      exact mul_nonpos_of_nonneg_of_nonpos (by positivity) (by linarith))
  have h2 : -S.nu u v * Real.exp (-(C1 / (2 * g) * S.r u v ^ 2)) ≤ S.lam u u := by
    simpa [S.r_diag u (S.mem_diag h), S.lam_diag u (S.mem_diag h)] using h1
  rwa [Real.exp_neg, ← div_eq_mul_inv, div_le_iff₀ (Real.exp_pos _)] at h2

/-- Step 3 (key estimate): if `|∂_r α| ≤ X` and `f ≥ g` on the cone up to `v`, and `μ ≤ C1 r²`
at `v`, then `|θ|³ ≤ (8 C1/g) X r³` at `v`. -/
lemma th_cube {g C1 X : ℝ} (hg : 0 < g) (hC1 : 0 ≤ C1) (hX : 0 < X) (h : (u, v) ∈ S.D)
    (huv : u < v) (hf : ∀ y, u < y → y ≤ v → g ≤ S.f u y)
    (hmu : S.mu u v ≤ C1 * S.r u v ^ 2) (ha : ∀ y, u < y → y ≤ v → |S.da u y| ≤ X) :
    |S.th u v| ^ 3 ≤ 8 * C1 / g * X * S.r u v ^ 3 := by
  have hr := S.r_pos h huv
  have hcr : ContinuousOn (fun y => S.r u y) (Icc u v) := DSol.contOn_v S.cont_r h
  have hct : ContinuousOn (fun y => S.th u y) (Icc u v) := DSol.contOn_v S.cont_th h
  have hcm : ContinuousOn (fun y => S.m u y) (Icc u v) := DSol.contOn_v S.cont_m h
  have hth := S.th_le_of_da h huv ha
  obtain ⟨t, ht⟩ : ∃ t, t = |S.th u v| := ⟨_, rfl⟩
  rw [← ht] at hth ⊢
  have ht0 : 0 ≤ t := ht ▸ abs_nonneg _
  rcases ht0.eq_or_lt with h0 | ht1
  · rw [← h0]
    have : 0 ≤ 8 * C1 / g * X * S.r u v ^ 3 := by positivity
    simpa using this
  -- the length `d` of the interval where `|θ|` stays above `t/2`
  obtain ⟨d, hd⟩ : ∃ d, d = t / (2 * X) := ⟨_, rfl⟩
  have hd0 : 0 < d := by rw [hd]; positivity
  have hdX : X * d = t / 2 := by rw [hd]; field_simp
  have hd4 : d ≤ S.r u v / 4 := by
    rw [hd, div_le_iff₀ (by positivity)]
    linarith
  -- the point `y` with `r(u,y) = r(u,v) - d`
  obtain ⟨y, hy, hyr⟩ : ∃ y ∈ Icc u v, S.r u y = S.r u v - d := by
    have h1 := intermediate_value_Icc huv.le hcr
    have h2 : S.r u v - d ∈ Icc (S.r u u) (S.r u v) := by
      rw [S.r_diag u (S.mem_diag h)]
      exact ⟨by linarith, by linarith⟩
    exact h1 h2
  have huy : u < y := S.lt_of_r_pos (S.mem_v h hy.1 hy.2) (by rw [hyr]; linarith)
  -- lower bound of `|θ|` on `[y,v]`
  have hlow : ∀ z, y ≤ z → z ≤ v → t / 2 ≤ |S.th u z| := by
    intro z hz1 hz2
    have huz : u ≤ z := hy.1.trans hz1
    have hz := S.mem_v h huz hz2
    have hrz1 : S.r u y ≤ S.r u z := S.r_le_v hz hy.1 hz1
    have hrz2 : S.r u z ≤ S.r u v := S.r_le_v h huz hz2
    have hrz0 : 0 ≤ S.r u z := S.r_nonneg hz
    have h1 := abs_sub_le_of_deriv_le (F := fun w => S.r u w * S.th u w)
      (F' := fun w => S.lam u w * (S.r u w * S.da u w))
      (G := fun w => X * S.r u v * S.r u w) (G' := fun w => X * S.r u v * S.lam u w) hz2
      ((hcr.mul hct).mono (Icc_subset_Icc_left huz))
      ((continuousOn_const.mul hcr).mono (Icc_subset_Icc_left huz))
      (fun w hw => S.rth_v (S.mem_v h (huz.trans hw.1.le) hw.2.le) (huz.trans_lt hw.1))
      (fun w hw => (S.r_v u w (S.mem_v h (huz.trans hw.1.le) hw.2.le)
        (huz.trans_lt hw.1)).const_mul _)
      (fun w hw => by
        have huw := huz.trans_lt hw.1
        have h2 := S.mem_v h huw.le hw.2.le
        have hlam := S.lam_pos u w h2
        have hrw0 := S.r_nonneg h2
        have hrw : S.r u w ≤ S.r u v := S.r_le_v h huw.le hw.2.le
        rw [abs_mul, abs_of_pos hlam, abs_mul, abs_of_nonneg hrw0, mul_comm]
        refine mul_le_mul_of_nonneg_right ?_ hlam.le
        rw [mul_comm X]
        exact mul_le_mul hrw (ha w huw hw.2.le) (abs_nonneg _) hr.le)
    have h2 : X * S.r u v * S.r u v - X * S.r u v * S.r u z ≤ S.r u v * (t / 2) := by
      have h3 : X * S.r u v * S.r u v - X * S.r u v * S.r u z ≤ X * S.r u v * d := by
        rw [← mul_sub]
        exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)
      have h4 : X * S.r u v * d = S.r u v * (t / 2) := by rw [← hdX]; ring
      linarith
    have h3 : S.r u v * t ≤ |S.r u v * S.th u v - S.r u z * S.th u z| +
        S.r u z * |S.th u z| := by
      have h4 := abs_sub_abs_le_abs_sub (S.r u v * S.th u v) (S.r u z * S.th u z)
      rw [abs_mul, abs_of_pos hr, abs_mul, abs_of_nonneg hrz0, ← ht] at h4
      linarith
    have h4 : S.r u z * |S.th u z| ≤ S.r u v * |S.th u z| :=
      mul_le_mul_of_nonneg_right hrz2 (abs_nonneg _)
    have h5 : S.r u v * (t / 2) ≤ S.r u v * |S.th u z| := by linarith
    exact le_of_mul_le_mul_left h5 hr
  -- so the mass of the cone between `y` and `v` is at least `(g/8) t² d`
  have hm1 := le_of_deriv_nonneg (F := fun z => S.m u z - g / 8 * t ^ 2 * S.r u z)
    (F' := fun z => 1 / 2 * fOf (S.r u z) (S.m u z) * S.lam u z * S.th u z ^ 2 -
      g / 8 * t ^ 2 * S.lam u z) hy.2
    ((hcm.sub (continuousOn_const.mul hcr)).mono (Icc_subset_Icc_left hy.1))
    (fun z hz => by
      have huz := huy.trans hz.1
      have h1 := S.mem_v h huz.le hz.2.le
      exact (S.m_v u z h1 huz).sub ((S.r_v u z h1 huz).const_mul _))
    (fun z hz => by
      have huz := huy.trans hz.1
      have h1 := S.mem_v h huz.le hz.2.le
      have hlam := S.lam_pos u z h1
      have h2 : g ≤ fOf (S.r u z) (S.m u z) := hf z huz hz.2.le
      have h3 : (t / 2) ^ 2 ≤ S.th u z ^ 2 := by
        have := pow_le_pow_left₀ (by linarith) (hlow z hz.1.le hz.2.le) 2
        rwa [sq_abs] at this
      have h4 : g * (t / 2) ^ 2 ≤ fOf (S.r u z) (S.m u z) * S.th u z ^ 2 :=
        mul_le_mul h2 h3 (by positivity) (hg.le.trans h2)
      have h5 := mul_le_mul_of_nonneg_left h4 hlam.le
      linarith)
  have hm2 : 0 ≤ S.m u y := S.m_nonneg (S.mem_v h hy.1 hy.2)
  have hm3 : S.m u v ≤ C1 * S.r u v ^ 3 / 2 := by
    have h1 : S.m u v = S.mu u v * S.r u v / 2 := by
      unfold DSol.mu
      field_simp
    have h2 := mul_le_mul_of_nonneg_right hmu hr.le
    rw [h1]
    linarith
  have hm4 : g / 8 * t ^ 2 * d ≤ C1 * S.r u v ^ 3 / 2 := by
    have h1 : g / 8 * t ^ 2 * S.r u v - g / 8 * t ^ 2 * S.r u y = g / 8 * t ^ 2 * d := by
      rw [hyr]
      ring
    linarith
  have hm5 : g * t ^ 3 ≤ 8 * C1 * X * S.r u v ^ 3 := by
    have h1 := mul_le_mul_of_nonneg_left hm4 (by positivity : 0 ≤ 16 * X)
    have h2 : 16 * X * (g / 8 * t ^ 2 * d) = g * t ^ 3 := by
      calc 16 * X * (g / 8 * t ^ 2 * d) = 2 * g * t ^ 2 * (X * d) := by ring
        _ = g * t ^ 3 := by rw [hdX]; ring
    linarith
  calc t ^ 3 = g * t ^ 3 / g := by field_simp
    _ ≤ 8 * C1 * X * S.r u v ^ 3 / g := div_le_div_of_nonneg_right hm5 hg.le
    _ = 8 * C1 / g * X * S.r u v ^ 3 := by ring

/-- Step 4: under the same assumptions `|∂_u ∂_r α| ≤ L X`. -/
lemma rate_le {g C1 X N R : ℝ} (hg : 0 < g) (hC1 : 0 ≤ C1) (hX : 0 < X) (h : (u, v) ∈ S.D)
    (huv : u < v) (hf : ∀ y, u < y → y ≤ v → g ≤ S.f u y)
    (hmu : S.mu u v ≤ C1 * S.r u v ^ 2) (ha : ∀ y, u < y → y ≤ v → |S.da u y| ≤ X)
    (hN : -S.nu u v ≤ N) (hR : S.r u v ≤ R) :
    |rate S u v| ≤ N * ((4 * C1 + 8 * C1 / g) * R / g) * X := by
  have hr := S.r_pos h huv
  have hf0 := S.f_pos' h huv
  have hfg : g ≤ S.f u v := hf v huv le_rfl
  have hnu : 0 < -S.nu u v := by linarith [S.nu_neg u v h]
  have hmu0 := S.mu_nonneg h
  have hq0 := S.q_nonneg h huv
  have hq := q_le S hg h huv hfg hmu
  have hth := S.th_le_of_da h huv ha
  have hth3 := th_cube S hg hC1 hX h huv hf hmu ha
  -- the first term
  have e1 : |2 * S.q u v * S.da u v| ≤ 2 * C1 / g * S.r u v * X := by
    rw [abs_mul, abs_mul, abs_two, abs_of_nonneg hq0]
    have h1 := mul_le_mul hq (ha v huv le_rfl) (abs_nonneg _) (hq0.trans hq)
    calc 2 * S.q u v * |S.da u v| = 2 * (S.q u v * |S.da u v|) := by ring
      _ ≤ 2 * (C1 / g * S.r u v * X) := by linarith
      _ = 2 * C1 / g * S.r u v * X := by ring
  -- the numerator of the second term
  have e2 : |S.th u v * (S.th u v ^ 2 - 3 * S.mu u v)| ≤
      (8 * C1 / g + 2 * C1) * X * S.r u v ^ 3 := by
    have h1 : |S.th u v ^ 2 - 3 * S.mu u v| ≤ |S.th u v| ^ 2 + 3 * S.mu u v := by
      have h0 := sq_nonneg (S.th u v)
      rw [abs_le, sq_abs]
      constructor <;> linarith
    have h2 : S.mu u v * |S.th u v| ≤ C1 * S.r u v ^ 2 * (X / 2 * S.r u v) :=
      mul_le_mul hmu hth (abs_nonneg _) (hmu0.trans hmu)
    have h3 : 0 ≤ C1 * X * S.r u v ^ 3 := by positivity
    rw [abs_mul]
    calc |S.th u v| * |S.th u v ^ 2 - 3 * S.mu u v|
        ≤ |S.th u v| * (|S.th u v| ^ 2 + 3 * S.mu u v) :=
          mul_le_mul_of_nonneg_left h1 (abs_nonneg _)
      _ = |S.th u v| ^ 3 + 3 * (S.mu u v * |S.th u v|) := by ring
      _ ≤ 8 * C1 / g * X * S.r u v ^ 3 + 3 * (C1 * S.r u v ^ 2 * (X / 2 * S.r u v)) := by
          linarith
      _ = 8 * C1 / g * X * S.r u v ^ 3 + 3 / 2 * (C1 * X * S.r u v ^ 3) := by ring
      _ ≤ 8 * C1 / g * X * S.r u v ^ 3 + 2 * (C1 * X * S.r u v ^ 3) := by linarith
      _ = (8 * C1 / g + 2 * C1) * X * S.r u v ^ 3 := by ring
  -- the second term
  have e3 : |S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2)| ≤
      (8 * C1 / g + 2 * C1) * X * S.r u v / g := by
    have h1 : 0 < S.f u v * S.r u v ^ 2 := by positivity
    rw [abs_div, abs_of_pos h1, div_le_div_iff₀ h1 hg]
    calc |S.th u v * (S.th u v ^ 2 - 3 * S.mu u v)| * g
        ≤ (8 * C1 / g + 2 * C1) * X * S.r u v ^ 3 * S.f u v :=
          mul_le_mul e2 hfg hg.le (by positivity)
      _ = (8 * C1 / g + 2 * C1) * X * S.r u v * (S.f u v * S.r u v ^ 2) := by ring
  -- the sum
  have e4 : |2 * S.q u v * S.da u v +
      S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2)| ≤
      (4 * C1 + 8 * C1 / g) * R / g * X := by
    calc _ ≤ 2 * C1 / g * S.r u v * X + (8 * C1 / g + 2 * C1) * X * S.r u v / g :=
          (abs_add_le _ _).trans (add_le_add e1 e3)
      _ = (4 * C1 + 8 * C1 / g) / g * X * S.r u v := by ring
      _ ≤ (4 * C1 + 8 * C1 / g) / g * X * R :=
          mul_le_mul_of_nonneg_left hR (by positivity)
      _ = (4 * C1 + 8 * C1 / g) * R / g * X := by ring
  unfold rate
  rw [abs_mul, abs_of_pos hnu, mul_assoc N]
  exact mul_le_mul hN e4 (abs_nonneg _) (hnu.le.trans hN)

/-- Step 5 (maximum argument): if `|∂_u ∂_r α|(u,v) ≤ L X` whenever `|∂_r α| ≤ X` on the cone up
to `(u,v)`, `X ≥ 1`, then `∂_r α` grows at most exponentially in `u`. -/
lemma da_bound {L K b w : ℝ} (hL : 0 ≤ L) (hK : 1 ≤ K)
    (hT : ∀ u v, 1 ≤ u → u ≤ b → u ≤ v → v ≤ w → (u, v) ∈ S.D)
    (hinit : ∀ v, 1 ≤ v → v ≤ w → |S.da 1 v| ≤ K)
    (hrate : ∀ u v X, 1 < u → u ≤ b → u < v → v ≤ w → 1 ≤ X →
      (∀ y, u < y → y ≤ v → |S.da u y| ≤ X) → |rate S u v| ≤ L * X) :
    ∀ u v, 1 ≤ u → u ≤ b → u ≤ v → v ≤ w →
      |S.da u v| ≤ 2 * K * Real.exp (2 * L * (u - 1)) := by
  -- the comparison function
  obtain ⟨G, hG⟩ : ∃ G : ℝ → ℝ, G = fun x => 2 * K * Real.exp (2 * L * (x - 1)) := ⟨_, rfl⟩
  have hG0 : ∀ x, 0 < G x := fun x => by
    rw [hG]
    positivity
  have hG1 : G 1 = 2 * K := by
    rw [hG]
    simp
  have hGc : Continuous G := by
    rw [hG]
    fun_prop
  have hGd : ∀ x, HasDerivAt G (2 * L * G x) x := fun x => by
    rw [hG]
    refine ((((hasDerivAt_id x).sub_const 1).const_mul (2 * L)).exp.const_mul
      (2 * K)).congr_deriv ?_
    simp only [id]
    ring
  have hGK : ∀ x, 1 ≤ x → 2 * K ≤ G x := fun x hx => by
    have h1 : 0 ≤ 2 * L * (x - 1) := mul_nonneg (by linarith) (by linarith)
    have h2 := mul_le_mul_of_nonneg_left (Real.one_le_exp h1) (by linarith : 0 ≤ 2 * K)
    rw [hG]
    linarith
  -- the compact set
  obtain ⟨T, hTdef⟩ : ∃ T : Set (ℝ × ℝ),
      T = {q : ℝ × ℝ | 1 ≤ q.1 ∧ q.1 ≤ b ∧ q.1 ≤ q.2 ∧ q.2 ≤ w} := ⟨_, rfl⟩
  have hTmem : ∀ u v, (u, v) ∈ T ↔ 1 ≤ u ∧ u ≤ b ∧ u ≤ v ∧ v ≤ w := fun u v => by
    rw [hTdef]
    exact Iff.rfl
  have hTc : IsCompact T := hTdef ▸ DSol.isCompact_tri 1 b w
  have hTD : T ⊆ S.D := fun q hq => by
    obtain ⟨h1, h2, h3, h4⟩ := (hTmem q.1 q.2).1 hq
    exact hT q.1 q.2 h1 h2 h3 h4
  have hFc : ContinuousOn (fun p : ℝ × ℝ => |S.da p.1 p.2| / G p.1) T :=
    (S.cont_da.mono hTD).abs.div (hGc.comp continuous_fst).continuousOn
      (fun p _ => (hG0 p.1).ne')
  -- the step: from `|∂_r α| ≤ 2 G` up to `u` to `|∂_r α| ≤ G` at `u`
  have hstep : ∀ u, 1 < u → u ≤ b → (∀ x v, x ≤ u → (x, v) ∈ T → |S.da x v| / G x ≤ 2) →
      ∀ v, (u, v) ∈ T → |S.da u v| / G u ≤ 1 := by
    intro u hu1 hub hF v huv
    obtain ⟨-, -, h3, h4⟩ := (hTmem u v).1 huv
    have h := hTD huv
    have hc1 : ContinuousOn (fun x => S.da x v) (Icc 1 u) := DSol.contOn_u S.cont_da h
    have h5 := abs_sub_le_of_deriv_le (F := fun x => S.da x v) (F' := fun x => rate S x v)
      (G := G) (G' := fun x => 2 * L * G x) hu1.le hc1 hGc.continuousOn
      (fun x hx => da_u' S (S.mem_u h hx.1.le hx.2.le) hx.1 (hx.2.trans_le h3))
      (fun x _ => hGd x)
      (fun x hx => by
        have hxb : x ≤ b := hx.2.le.trans hub
        have h6 := hrate x v (2 * G x) hx.1 hxb (hx.2.trans_le h3) h4
          (by linarith [hGK x hx.1.le])
          (fun y hy1 hy2 => (div_le_iff₀ (hG0 x)).1
            (hF x y hx.2.le ((hTmem x y).2 ⟨hx.1.le, hxb, hy1.le, hy2.trans h4⟩)))
        linarith)
    have h7 := hinit v (hu1.le.trans h3) h4
    have h8 := abs_sub_abs_le_abs_sub (S.da u v) (S.da 1 v)
    rw [hG1] at h5
    rw [div_le_one (hG0 u)]
    linarith
  have key := bootstrap_compact (F := fun u v => |S.da u v| / G u) hTc (a := 1) (b := b)
    (fun u v h => ⟨((hTmem u v).1 h).1, ((hTmem u v).1 h).2.1⟩)
    (fun u v h x hx1 hx2 => by
      obtain ⟨-, h2, h3, h4⟩ := (hTmem u v).1 h
      exact (hTmem x v).2 ⟨hx1, hx2.trans h2, hx2.trans h3, h4⟩)
    hFc
    (fun v h => by
      obtain ⟨-, -, h3, h4⟩ := (hTmem 1 v).1 h
      rw [div_le_one (hG0 1), hG1]
      linarith [hinit v h3 h4])
    hstep
  intro u v h1 h2 h3 h4
  have h5 := (div_le_one (hG0 u)).1 (key u v ((hTmem u v).2 ⟨h1, h2, h3, h4⟩))
  rwa [hG] at h5

end DomCurv

/-- If the solution exists exactly for `u < us` and has a gap, then `2m/r³` is unbounded in every
neighbourhood of `(us, us)`. -/
theorem DSol.curvature_unbounded (S : DSol) (hmax : S.Maximal) {g us : ℝ} (hg : 0 < g)
    (hG : ∀ u v, (u, v) ∈ S.D → u < v → g ≤ S.f u v) (hus : 1 < us)
    (hD : S.D = {p | 1 ≤ p.1 ∧ p.1 < us ∧ p.1 ≤ p.2}) (C : ℝ) {ε : ℝ} (hε : 0 < ε) :
    ∃ u v, (u, v) ∈ S.D ∧ us - ε < u ∧ u < v ∧ v < us + ε ∧ C < 2 * S.m u v / S.r u v ^ 3 := by
  by_contra hcon
  push Not at hcon
  obtain ⟨C1, hC1, hmu⟩ := DomCurv.mu_bound S hus hε hD hcon
  have hmem : ∀ u v, 1 ≤ u → u < us → u ≤ v → (u, v) ∈ S.D := fun u v h1 h2 h3 => by
    rw [hD]
    exact ⟨h1, h2, h3⟩
  -- the constants
  have h1v : (1, us + ε) ∈ S.D := S.D_init _ (by linarith)
  obtain ⟨Λ, hΛ0, hΛ⟩ := DSol.bdd_past S.cont_lam h1v
  obtain ⟨A, hA0, hA⟩ := DSol.bdd_past S.cont_da h1v
  obtain ⟨R, hR⟩ : ∃ R, R = S.r 1 (us + ε) := ⟨_, rfl⟩
  have hR0 : 0 ≤ R := hR ▸ S.r_nonneg h1v
  obtain ⟨N, hN⟩ : ∃ N, N = Λ * Real.exp (C1 / (2 * g) * R ^ 2) := ⟨_, rfl⟩
  have hN0 : 0 ≤ N := hN ▸ mul_nonneg hΛ0 (Real.exp_pos _).le
  obtain ⟨L, hL⟩ : ∃ L, L = N * ((4 * C1 + 8 * C1 / g) * R / g) := ⟨_, rfl⟩
  have hL0 : 0 ≤ L := by
    rw [hL]
    positivity
  have hr_le : ∀ u v, 1 ≤ u → u < us → u ≤ v → v < us + ε → S.r u v ≤ R := by
    intro u v h1 h2 h3 h4
    rw [hR]
    exact (S.r_le_u (hmem u v h1 h2 h3) le_rfl h1).trans (S.r_le_v h1v (h1.trans h3) h4.le)
  have hnu_le : ∀ u v, 1 ≤ u → u < us → u < v → v < us + ε → -S.nu u v ≤ N := by
    intro u v h1 h2 h3 h4
    have h := hmem u v h1 h2 h3.le
    have e1 := DomCurv.nu_bound S hg h
      (fun y hy1 _ => hG u y (hmem u y h1 h2 hy1.le) hy1)
      (fun y hy1 hy2 => hmu u y h1 h2 hy1 (hy2.trans_lt h4))
    have e2 : S.lam u u ≤ Λ :=
      (S.lam_anti_u (S.mem_diag h) le_rfl h1).trans
        ((le_abs_self _).trans (hΛ 1 u le_rfl le_rfl h1 (h3.le.trans h4.le)))
    have e3 : C1 / (2 * g) * S.r u v ^ 2 ≤ C1 / (2 * g) * R ^ 2 :=
      mul_le_mul_of_nonneg_left
        (pow_le_pow_left₀ (S.r_nonneg h) (hr_le u v h1 h2 h3.le h4) 2) (by positivity)
    rw [hN]
    exact e1.trans (mul_le_mul e2 (Real.exp_le_exp.2 e3) (Real.exp_pos _).le hΛ0)
  -- the bound of `∂_r α`
  have hbdd : ∀ u v, 1 ≤ u → u < us → u ≤ v → v < us + ε →
      |S.da u v| ≤ 2 * (A + 1) * Real.exp (2 * L * us) := by
    intro u v h1 h2 h3 h4
    have e1 := DomCurv.da_bound S (L := L) (K := A + 1) (b := u) (w := v) hL0 (by linarith)
      (fun x y hx1 hx2 hxy _ => hmem x y hx1 (hx2.trans_lt h2) hxy)
      (fun y hy1 hy2 => (hA 1 y le_rfl le_rfl hy1 (hy2.trans h4.le)).trans (by linarith))
      (fun x y X hx1 hx2 hxy hyv hX ha => by
        have hx3 := hx2.trans_lt h2
        have hy4 := hyv.trans_lt h4
        have h := hmem x y hx1.le hx3 hxy.le
        rw [hL]
        exact DomCurv.rate_le S hg hC1 (by linarith) h hxy
          (fun z hz1 _ => hG x z (hmem x z hx1.le hx3 hz1.le) hz1)
          (hmu x y hx1.le hx3 hxy hy4) ha (hnu_le x y hx1.le hx3 hxy hy4)
          (hr_le x y hx1.le hx3 hxy.le hy4))
      u v h1 le_rfl h3 le_rfl
    refine e1.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 ?_) (by linarith))
    exact mul_le_mul_of_nonneg_left (by linarith) (by linarith)
  -- the solution extends to `(us, us + ε)`, a contradiction
  have hlast := hmax us (us + ε) hus (by linarith)
    (fun u v h1 h2 h3 _ => hmem u v h1 h2 h3) ⟨_, hbdd⟩
  rw [hD] at hlast
  exact lt_irrefl _ hlast.2.1

end ScalarCollapse
