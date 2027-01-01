import ScalarCollapse.FarBasic

/-!
# Decay of the scalar field between `Σ` and the outgoing cone from its centre (Lemma 10, Step 4)
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace FarPhi

variable {a : ℝ} (T : Far a) {ω K b C : ℝ}

/-- If the base is at most halved, then a power with the exponent `-ω`, `0 < ω < 1`, grows at most
by the factor `2`. -/
lemma rpow_neg_le_two_mul {x y : ℝ} (hx : 0 < x) (hxy : x ≤ 2 * y) (hω : 0 < ω) (hω1 : ω < 1) :
    y ^ (-ω) ≤ 2 * x ^ (-ω) := by
  have h1 : y ^ (-ω) ≤ (x / 2) ^ (-ω) :=
    Real.rpow_le_rpow_of_nonpos (by positivity) (by linarith) (by linarith)
  have h2 : (x / 2) ^ (-ω) = 2 ^ ω * x ^ (-ω) := by
    rw [Real.div_rpow hx.le (by norm_num), Real.rpow_neg (by norm_num : (0 : ℝ) ≤ 2),
      div_inv_eq_mul, mul_comm]
  have h3 : (2 : ℝ) ^ ω ≤ 2 := by
    calc (2 : ℝ) ^ ω ≤ 2 ^ (1 : ℝ) := Real.rpow_le_rpow_of_exponent_le (by norm_num) hω1.le
      _ = 2 := Real.rpow_one 2
  rw [h2] at h1
  exact h1.trans (mul_le_mul_of_nonneg_right h3 (Real.rpow_nonneg hx.le _))

/-- `0 ≤ λ q ≤ 2 C⁵ / v²` -/
lemma lamq_le (hB : T.Bounds b C) {u v : ℝ} (hv : b ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    0 ≤ T.lam u v * T.q u v ∧ T.lam u v * T.q u v ≤ 2 * C ^ 5 * (v ^ 2)⁻¹ := by
  have hb1 : 1 ≤ b := T.ha.trans hB.hab
  have hva : a ≤ v := hB.hab.trans hv
  have hv0 : 0 < v := by linarith
  have huv : u < v := by linarith
  have hr := T.r_pos hva hu huv
  have hf := T.f_pos' hva hu huv
  have hl := T.lam_pos u v hva hu huv.le
  have hm := hB.m_nonneg u v hv hu hu0
  have hC := hB.hC
  refine ⟨mul_nonneg hl.le (T.q_nonneg hva hu huv), ?_⟩
  have h1 : T.lam u v * T.m u v ≤ C * C :=
    mul_le_mul (hB.lam_le u v hv hu hu0) (hB.m_le u v hv hu hu0) hm (by linarith)
  have h2 : v ^ 2 ≤ (C * T.r u v) ^ 2 := pow_le_pow_left₀ hv0.le (hB.r_ge u v hv hu hu0) 2
  have h3 := hB.f_ge u v hv hu hu0
  rw [T.q_eq' hva hu huv, ← div_eq_mul_inv, ← mul_div_assoc,
    div_le_div_iff₀ (by positivity) (by positivity)]
  calc T.lam u v * (2 * T.m u v) * v ^ 2 = 2 * (T.lam u v * T.m u v) * v ^ 2 := by ring
    _ ≤ 2 * (C * C) * (C * T.r u v) ^ 2 := by gcongr
    _ = 2 * C ^ 4 * T.r u v ^ 2 * 1 := by ring
    _ ≤ 2 * C ^ 4 * T.r u v ^ 2 * (C * T.f u v) := by gcongr
    _ = 2 * C ^ 5 * (T.f u v * T.r u v ^ 2) := by ring

/-- The values of `β` at the start of the cones `C_u`, `u ≤ 0`, that is, for `v = max b (-u)`. -/
lemma be_start (hω : 0 < ω) (hω1 : ω < 1) (h : T.OnSigma ω K) (hB : T.Bounds b C) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ u, u ≤ 0 → |T.be u (max b (-u))| ≤ B * (1 - u) ^ (-ω) := by
  have hb1 : 1 ≤ b := T.ha.trans hB.hab
  have hc : ContinuousOn (fun x => T.be x b) (Icc (-b) 0) := by
    have hsub : Icc (-b) 0 ⊆ Ico (-b) b := fun x hx => ⟨hx.1, by linarith [hx.2]⟩
    exact ((Far.contOn_u' T.cont_phi hB.hab).mono hsub).add
      ((Far.contOn_u' T.cont_ze hB.hab).mono hsub)
  obtain ⟨Cb, hCb⟩ := isCompact_Icc.exists_bound_of_continuousOn hc
  have hCb0 : 0 ≤ Cb := (norm_nonneg _).trans (hCb 0 ⟨by linarith, le_rfl⟩)
  have hK := h.hK
  have hbω : 0 < (1 + b) ^ ω := Real.rpow_pos_of_pos (by linarith) _
  refine ⟨2 * K + Cb * (1 + b) ^ ω, by positivity, fun u hu0 => ?_⟩
  have hp : 0 < (1 - u) ^ (-ω) := Real.rpow_pos_of_pos (by linarith) _
  rw [add_mul]
  rcases le_total b (-u) with hbu | hbu
  · rw [max_eq_right hbu]
    have h1 := h.be_le (-u) (hB.hab.trans hbu)
    rw [neg_neg] at h1
    have h2 : (-u) ^ (-ω) ≤ 2 * (1 - u) ^ (-ω) :=
      rpow_neg_le_two_mul (by linarith) (by linarith) hω hω1
    have h3 : K * (-u) ^ (-ω) ≤ K * (2 * (1 - u) ^ (-ω)) :=
      mul_le_mul_of_nonneg_left h2 (by linarith)
    have h4 : 0 ≤ Cb * (1 + b) ^ ω * (1 - u) ^ (-ω) := by positivity
    linarith
  · rw [max_eq_left hbu]
    have h1 := hCb u ⟨by linarith, hu0⟩
    rw [Real.norm_eq_abs] at h1
    have h2 : (1 + b) ^ (-ω) ≤ (1 - u) ^ (-ω) :=
      Real.rpow_le_rpow_of_nonpos (by linarith) (by linarith) (by linarith)
    have h3 : (1 + b) ^ ω * (1 + b) ^ (-ω) = 1 := by
      rw [← Real.rpow_add (by linarith), add_neg_cancel, Real.rpow_zero]
    have h4 : Cb ≤ Cb * (1 + b) ^ ω * (1 - u) ^ (-ω) := by
      calc Cb = Cb * (1 + b) ^ ω * (1 + b) ^ (-ω) := by rw [mul_assoc, h3, mul_one]
        _ ≤ Cb * (1 + b) ^ ω * (1 - u) ^ (-ω) := by gcongr
    have h5 : 0 ≤ 2 * K * (1 - u) ^ (-ω) := by positivity
    linarith

/-- Step 2: the bound of `β` from a bound of `φ`. -/
lemma be_bound (hω : 0 < ω) (hω1 : ω < 1) (hB : T.Bounds b C) {B : ℝ}
    (hst : ∀ u, u ≤ 0 → |T.be u (max b (-u))| ≤ B * (1 - u) ^ (-ω)) {V X : ℝ} (hX : 0 ≤ X)
    (hphi : ∀ u v, b ≤ v → v ≤ V → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω))
    {u v : ℝ} (hv : b ≤ v) (hvV : v ≤ V) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    |T.be u v| ≤ B * (1 - u) ^ (-ω) + 4 * (2 * C ^ 5) * X * (1 - u) ^ (-ω - 1) := by
  have hb1 : 1 ≤ b := T.ha.trans hB.hab
  have hC := hB.hC
  have hst' := hst u hu0
  set v0 := max b (-u) with hv0
  have hbv0 : b ≤ v0 := le_max_left _ _
  have huv0 : -v0 ≤ u := by linarith [le_max_right b (-u)]
  have hv0v : v0 ≤ v := max_le hv (by linarith)
  have hv0pos : 0 < v0 := by linarith
  have hP : 0 < v0 ^ (-ω) := Real.rpow_pos_of_pos hv0pos _
  have hav0 : a ≤ v0 := hB.hab.trans hbv0
  have huv0' : u < v0 := by linarith
  -- the source term
  have hlq : ∀ y ∈ Ioo v0 v, 0 ≤ T.lam u y * T.q u y ∧
      T.lam u y * T.q u y * |T.phi u y| ≤ 2 * C ^ 5 * X * v0 ^ (-ω) * (y ^ 2)⁻¹ := by
    intro y hy
    have h0 : -y ≤ u := by linarith [hy.1]
    have h1 := lamq_le T hB (hbv0.trans hy.1.le) h0 hu0
    have h2 := hphi u y (hbv0.trans hy.1.le) (hy.2.le.trans hvV) h0 hu0
    have h3 : y ^ (-ω) ≤ v0 ^ (-ω) :=
      Real.rpow_le_rpow_of_nonpos hv0pos hy.1.le (by linarith)
    refine ⟨h1.1, ?_⟩
    calc T.lam u y * T.q u y * |T.phi u y| ≤ (2 * C ^ 5 * (y ^ 2)⁻¹) * (X * v0 ^ (-ω)) :=
          mul_le_mul h1.2 (h2.trans (mul_le_mul_of_nonneg_left h3 hX)) (abs_nonneg _)
            (by positivity)
      _ = 2 * C ^ 5 * X * v0 ^ (-ω) * (y ^ 2)⁻¹ := by ring
  have hGnn : ∀ y ∈ Ioo v0 v,
      0 ≤ |T.be u v0| + 2 * C ^ 5 * X * v0 ^ (-ω) * (v0⁻¹ - y⁻¹) := by
    intro y hy
    have h1 : 0 ≤ v0⁻¹ - y⁻¹ := sub_nonneg.2 (inv_anti₀ hv0pos hy.1.le)
    positivity
  have hFc : ContinuousOn (fun y => T.be u y) (Icc v0 v) :=
    ((Far.contOn_v' T.cont_phi hav0 huv0 huv0').add
      (Far.contOn_v' T.cont_ze hav0 huv0 huv0')).mono (fun _ hy => hy.1)
  have hGd : ∀ y ∈ Icc v0 v, HasDerivAt
      (fun y => |T.be u v0| + 2 * C ^ 5 * X * v0 ^ (-ω) * (v0⁻¹ - y⁻¹))
      (2 * C ^ 5 * X * v0 ^ (-ω) * (y ^ 2)⁻¹) y := by
    intro y hy
    have hy0 : y ≠ 0 := (hv0pos.trans_le hy.1).ne'
    refine ((((hasDerivAt_inv hy0).const_sub (v0⁻¹)).const_mul
      (2 * C ^ 5 * X * v0 ^ (-ω))).const_add |T.be u v0|).congr_deriv ?_
    ring
  have key := abs_barrier (F := fun y => T.be u y)
    (G := fun y => |T.be u v0| + 2 * C ^ 5 * X * v0 ^ (-ω) * (v0⁻¹ - y⁻¹))
    (F' := fun y => -(T.lam u y * T.q u y * T.ze u y))
    (G' := fun y => 2 * C ^ 5 * X * v0 ^ (-ω) * (y ^ 2)⁻¹) hFc
    (fun y hy => (hGd y hy).continuousAt.continuousWithinAt)
    (fun y hy => T.be_v (hav0.trans hy.1.le) (by linarith [hy.1]) (huv0'.trans hy.1))
    (fun y hy => hGd y ⟨hy.1.le, hy.2.le⟩) (by simp)
    (fun y hy hlt => by
      have hbe : T.be u y = T.phi u y + T.ze u y := rfl
      obtain ⟨h1, h2⟩ := hlq y hy
      have h3 : 0 ≤ T.lam u y * T.q u y * T.be u y := mul_nonneg h1 ((hGnn y hy).trans hlt.le)
      have h4 : T.lam u y * T.q u y * T.phi u y ≤ T.lam u y * T.q u y * |T.phi u y| :=
        mul_le_mul_of_nonneg_left (le_abs_self _) h1
      rw [hbe] at h3
      linarith)
    (fun y hy hlt => by
      have hbe : T.be u y = T.phi u y + T.ze u y := rfl
      obtain ⟨h1, h2⟩ := hlq y hy
      have h3 : 0 ≤ T.lam u y * T.q u y * -T.be u y := mul_nonneg h1 ((hGnn y hy).trans hlt.le)
      have h4 : T.lam u y * T.q u y * -T.phi u y ≤ T.lam u y * T.q u y * |T.phi u y| :=
        mul_le_mul_of_nonneg_left (neg_le_abs _) h1
      rw [hbe] at h3
      linarith)
    v ⟨hv0v, le_rfl⟩
  -- the comparison of `v0` with `1 - u`
  have h1u : 0 < 1 - u := by linarith
  have hvu : 1 - u ≤ 2 * v0 := by linarith
  have h1 : v0 ^ (-ω) ≤ 2 * (1 - u) ^ (-ω) := rpow_neg_le_two_mul h1u hvu hω hω1
  have h2 : v0⁻¹ - v⁻¹ ≤ 2 * (1 - u)⁻¹ := by
    have e1 : v0⁻¹ ≤ ((1 - u) / 2)⁻¹ := inv_anti₀ (by positivity) (by linarith)
    have e2 : ((1 - u) / 2)⁻¹ = 2 * (1 - u)⁻¹ := by rw [inv_div, div_eq_mul_inv]
    have e3 : 0 ≤ v⁻¹ := inv_nonneg.2 (by linarith)
    linarith
  have h3 : 2 * C ^ 5 * X * v0 ^ (-ω) * (v0⁻¹ - v⁻¹) ≤
      4 * (2 * C ^ 5) * X * (1 - u) ^ (-ω - 1) := by
    have h4 : 0 ≤ v0⁻¹ - v⁻¹ := sub_nonneg.2 (inv_anti₀ hv0pos hv0v)
    rw [Real.rpow_sub_one h1u.ne', div_eq_mul_inv]
    calc 2 * C ^ 5 * X * v0 ^ (-ω) * (v0⁻¹ - v⁻¹)
        ≤ 2 * C ^ 5 * X * (2 * (1 - u) ^ (-ω)) * (2 * (1 - u)⁻¹) := by gcongr
      _ = 4 * (2 * C ^ 5) * X * ((1 - u) ^ (-ω) * (1 - u)⁻¹) := by ring
  exact key.trans (add_le_add hst' h3)

/-- Step 3, first part: `r φ` along the ingoing rays. -/
lemma rphi_bound (hω : 0 < ω) (hω1 : ω < 1) (hB : T.Bounds b C) {B : ℝ} (hB0 : 0 ≤ B)
    (hst : ∀ u, u ≤ 0 → |T.be u (max b (-u))| ≤ B * (1 - u) ^ (-ω)) {V X : ℝ} (hX : 0 ≤ X)
    (hphi : ∀ u v, b ≤ v → v ≤ V → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω))
    {u v : ℝ} (hv : b ≤ v) (hvV : v ≤ V) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    |T.r u v * T.phi u v - T.r (-v) v * T.phi (-v) v| ≤
      C * (B * (1 + v) ^ (1 - ω) / (1 - ω) + 4 * (2 * C ^ 5) * X / ω) := by
  have hb1 : 1 ≤ b := T.ha.trans hB.hab
  have hva : a ≤ v := hB.hab.trans hv
  have hv0 : 0 < v := by linarith
  have huv : u < v := by linarith
  have hC := hB.hC
  have h1ω : 0 < 1 - ω := by linarith
  have hsub : Icc (-v) u ⊆ Ico (-v) v := fun x hx => ⟨hx.1, hx.2.trans_lt huv⟩
  have hFc : ContinuousOn (fun x => T.r x v * T.phi x v) (Icc (-v) u) :=
    ((Far.contOn_u T.cont_r hva).mono (hsub.trans Ico_subset_Icc_self)).mul
      ((Far.contOn_u' T.cont_phi hva).mono hsub)
  have hGd : ∀ x ∈ Icc (-v) u, HasDerivAt
      (fun x => C * (-(B * (1 - x) ^ (1 - ω) / (1 - ω)) +
        4 * (2 * C ^ 5) * X * (1 - x) ^ (-ω) / ω))
      (C * (B * (1 - x) ^ (-ω) + 4 * (2 * C ^ 5) * X * (1 - x) ^ (-ω - 1))) x := by
    intro x hx
    have hx0 : 0 < 1 - x := by linarith [hx.2]
    have e1 : HasDerivAt (fun x : ℝ => 1 - x) (-1) x := (hasDerivAt_id x).const_sub 1
    have e2 := e1.rpow_const (p := 1 - ω) (Or.inl hx0.ne')
    have e3 := e1.rpow_const (p := -ω) (Or.inl hx0.ne')
    rw [show (1 - ω - 1 : ℝ) = -ω by ring] at e2
    refine ((((e2.const_mul B).div_const (1 - ω)).neg.add
      ((e3.const_mul (4 * (2 * C ^ 5) * X)).div_const ω)).const_mul C).congr_deriv ?_
    field_simp
  have key := abs_sub_le_of_deriv_le (F := fun x => T.r x v * T.phi x v)
    (F' := fun x => T.nu x v * T.be x v)
    (G := fun x => C * (-(B * (1 - x) ^ (1 - ω) / (1 - ω)) +
        4 * (2 * C ^ 5) * X * (1 - x) ^ (-ω) / ω))
    (G' := fun x => C * (B * (1 - x) ^ (-ω) + 4 * (2 * C ^ 5) * X * (1 - x) ^ (-ω - 1)))
    hu hFc (fun x hx => (hGd x hx).continuousAt.continuousWithinAt)
    (fun x hx => T.rphi_u hva hx.1 (hx.2.trans huv)) (fun x hx => hGd x ⟨hx.1.le, hx.2.le⟩)
    (fun x hx => by
      have h1 := T.nu_neg x v hva hx.1.le (hx.2.trans huv).le
      have h2 := hB.nu_le x v hv hx.1.le (hx.2.le.trans hu0)
      have h3 := be_bound T hω hω1 hB hst hX hphi hv hvV hx.1.le (hx.2.le.trans hu0)
      rw [abs_mul, abs_of_neg h1]
      exact mul_le_mul h2 h3 (abs_nonneg _) (by linarith))
  refine key.trans ?_
  have g0 : (1 : ℝ) - -v = 1 + v := by ring
  have g1 : 0 ≤ B * (1 - u) ^ (1 - ω) / (1 - ω) :=
    div_nonneg (mul_nonneg hB0 (Real.rpow_nonneg (by linarith) _)) h1ω.le
  have g2 : (1 - u) ^ (-ω) ≤ 1 :=
    Real.rpow_le_one_of_one_le_of_nonpos (by linarith) (by linarith)
  have g3 : 4 * (2 * C ^ 5) * X * (1 - u) ^ (-ω) / ω ≤ 4 * (2 * C ^ 5) * X / ω :=
    div_le_div_of_nonneg_right (mul_le_of_le_one_right (by positivity) g2) hω.le
  have g4 : 0 ≤ 4 * (2 * C ^ 5) * X * (1 + v) ^ (-ω) / ω := by positivity
  simp only [g0]
  rw [← mul_sub]
  exact mul_le_mul_of_nonneg_left (by linarith) (by linarith)

/-- Step 3: the bound of `φ`, with constants that depend neither on `V` nor on `X`. -/
lemma phi_bound (hω : 0 < ω) (hω1 : ω < 1) (h : T.OnSigma ω K) (hB : T.Bounds b C) :
    ∃ C3 C4 : ℝ, 0 ≤ C3 ∧ 0 ≤ C4 ∧ ∀ V X : ℝ, 0 ≤ X →
      (∀ u v, b ≤ v → v ≤ V → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω)) →
      ∀ u v, b ≤ v → v ≤ V → -v ≤ u → u ≤ 0 →
        v ^ ω * |T.phi u v| ≤ C3 + X * (C4 * v ^ (-(1 - ω))) := by
  obtain ⟨B, hB0, hst⟩ := be_start T hω hω1 h hB
  have hC := hB.hC
  have hK := h.hK
  have h1ω : 0 < 1 - ω := by linarith
  refine ⟨C ^ 2 * K + C ^ 2 * (2 * B / (1 - ω)), C ^ 2 * (4 * (2 * C ^ 5) / ω), by positivity,
    by positivity, ?_⟩
  intro V X hX hphi u v hv hvV hu hu0
  have hb1 : 1 ≤ b := T.ha.trans hB.hab
  have hva : a ≤ v := hB.hab.trans hv
  have hv0 : 0 < v := by linarith
  have h1 := rphi_bound T hω hω1 hB hB0 hst hX hphi hv hvV hu hu0
  -- the start on `Σ`
  have h2 : |T.r (-v) v * T.phi (-v) v| ≤ C * v * (K * v ^ (-ω)) := by
    rw [abs_mul, abs_of_nonneg (T.r_nonneg hva le_rfl (by linarith))]
    exact mul_le_mul (hB.r_le (-v) v hv le_rfl (by linarith)) (h.phi_le v hva) (abs_nonneg _)
      (by positivity)
  have h3 : v * |T.phi u v| ≤ C * |T.r u v * T.phi u v| := by
    rw [abs_mul, abs_of_nonneg (T.r_nonneg hva hu (by linarith)), ← mul_assoc]
    exact mul_le_mul_of_nonneg_right (hB.r_ge u v hv hu hu0) (abs_nonneg _)
  have h4 : |T.r u v * T.phi u v| ≤ C * v * (K * v ^ (-ω)) +
      C * (B * (1 + v) ^ (1 - ω) / (1 - ω) + 4 * (2 * C ^ 5) * X / ω) := by
    have := abs_sub_abs_le_abs_sub (T.r u v * T.phi u v) (T.r (-v) v * T.phi (-v) v)
    linarith
  -- the powers of `v`
  have e1 : v ^ ω = v * v ^ (-(1 - ω)) := by
    have := Real.rpow_add hv0 1 (-(1 - ω))
    rw [Real.rpow_one] at this
    rw [← this]
    congr 1
    ring
  have e2 : v * v ^ (-ω) = v ^ (1 - ω) := by
    have := Real.rpow_add hv0 1 (-ω)
    rw [Real.rpow_one] at this
    rw [← this]
    congr 1
  have e3 : v ^ (-(1 - ω)) * v ^ (1 - ω) = 1 := by
    rw [← Real.rpow_add hv0, neg_add_cancel, Real.rpow_zero]
  have e4 : (1 + v) ^ (1 - ω) ≤ 2 * v ^ (1 - ω) := by
    calc (1 + v) ^ (1 - ω) ≤ (2 * v) ^ (1 - ω) :=
          Real.rpow_le_rpow (by linarith) (by linarith) h1ω.le
      _ = 2 ^ (1 - ω) * v ^ (1 - ω) := Real.mul_rpow (by norm_num) hv0.le
      _ ≤ 2 ^ (1 : ℝ) * v ^ (1 - ω) :=
          mul_le_mul_of_nonneg_right
            (Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith))
            (Real.rpow_nonneg hv0.le _)
      _ = 2 * v ^ (1 - ω) := by rw [Real.rpow_one]
  have hP : 0 ≤ v ^ (-(1 - ω)) := Real.rpow_nonneg hv0.le _
  calc v ^ ω * |T.phi u v| = v ^ (-(1 - ω)) * (v * |T.phi u v|) := by rw [e1]; ring
    _ ≤ v ^ (-(1 - ω)) * (C * |T.r u v * T.phi u v|) := mul_le_mul_of_nonneg_left h3 hP
    _ ≤ v ^ (-(1 - ω)) * (C * (C * v * (K * v ^ (-ω)) +
          C * (B * (1 + v) ^ (1 - ω) / (1 - ω) + 4 * (2 * C ^ 5) * X / ω))) := by gcongr
    _ ≤ v ^ (-(1 - ω)) * (C * (C * v * (K * v ^ (-ω)) +
          C * (B * (2 * v ^ (1 - ω)) / (1 - ω) + 4 * (2 * C ^ 5) * X / ω))) := by gcongr
    _ = C ^ 2 * K * (v ^ (-(1 - ω)) * (v * v ^ (-ω))) +
          C ^ 2 * (2 * B / (1 - ω)) * (v ^ (-(1 - ω)) * v ^ (1 - ω)) +
          X * (C ^ 2 * (4 * (2 * C ^ 5) / ω) * v ^ (-(1 - ω))) := by ring
    _ = C ^ 2 * K + C ^ 2 * (2 * B / (1 - ω)) +
          X * (C ^ 2 * (4 * (2 * C ^ 5) / ω) * v ^ (-(1 - ω))) := by rw [e2, e3]; ring

/-- The compact set `{b ≤ v ≤ V, -v ≤ u ≤ 0}`. -/
def Kc (b V : ℝ) : Set (ℝ × ℝ) := (Icc (-V) 0 ×ˢ Icc b V) ∩ {p | -p.2 ≤ p.1}

lemma mem_Kc {V u v : ℝ} (hv : b ≤ v) (hvV : v ≤ V) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    ((u, v) : ℝ × ℝ) ∈ Kc b V :=
  ⟨⟨⟨by show -V ≤ u; linarith, hu0⟩, ⟨hv, hvV⟩⟩, hu⟩

/-- `v^ω |φ|` attains its maximum on `Kc b V`. -/
lemma exists_max (hB : T.Bounds b C) {V : ℝ} (hV : b ≤ V) :
    ∃ u' v', b ≤ v' ∧ v' ≤ V ∧ -v' ≤ u' ∧ u' ≤ 0 ∧ ∀ u v, b ≤ v → v ≤ V → -v ≤ u → u ≤ 0 →
      v ^ ω * |T.phi u v| ≤ v' ^ ω * |T.phi u' v'| := by
  have hb1 : 1 ≤ b := T.ha.trans hB.hab
  have hcomp : IsCompact (Kc b V) :=
    (isCompact_Icc.prod isCompact_Icc).inter_right (isClosed_le continuous_snd.neg continuous_fst)
  have hne : (Kc b V).Nonempty := ⟨(0, b), mem_Kc le_rfl hV (by linarith) le_rfl⟩
  have hpos : ∀ p ∈ Kc b V, 1 ≤ p.2 := fun p hp => hb1.trans hp.1.2.1
  have hsub : Kc b V ⊆ Fo a := fun p hp =>
    ⟨hB.hab.trans hp.1.2.1, hp.2, hp.1.1.2.trans_lt (one_pos.trans_le (hpos p hp))⟩
  have hcont : ContinuousOn (fun p : ℝ × ℝ => p.2 ^ ω * |T.phi p.1 p.2|) (Kc b V) :=
    (continuousOn_snd.rpow_const
      (fun p hp => Or.inl (one_pos.trans_le (hpos p hp)).ne')).mul (T.cont_phi.mono hsub).abs
  obtain ⟨p, hp, hmax⟩ := hcomp.exists_isMaxOn hne hcont
  exact ⟨p.1, p.2, hp.1.2.1, hp.1.2.2, hp.2, hp.1.1.2,
    fun u v hv hvV hu hu0 => hmax (mem_Kc hv hvV hu hu0)⟩

end FarPhi

theorem far_phi {a : ℝ} (T : Far a) {ω K : ℝ} (hω : 0 < ω) (hω1 : ω < 1)
    (h : T.OnSigma ω K) {b C : ℝ} (hB : T.Bounds b C) :
    ∃ X : ℝ, 0 ≤ X ∧ ∀ u v, b ≤ v → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω) := by
  obtain ⟨C3, C4, hC3, hC4, hmain⟩ := FarPhi.phi_bound T hω hω1 h hB
  have hb1 : 1 ≤ b := T.ha.trans hB.hab
  have h1ω : 0 < 1 - ω := by linarith
  -- for `v ≥ V1` the term with `X` is absorbed
  obtain ⟨V1, hV1b, hV1⟩ : ∃ V1, b ≤ V1 ∧ ∀ v, V1 ≤ v → C4 * v ^ (-(1 - ω)) ≤ 1 / 2 := by
    have ht := (tendsto_rpow_neg_atTop h1ω).const_mul C4
    rw [mul_zero] at ht
    obtain ⟨V, hV⟩ := eventually_atTop.1 (ht.eventually_le_const (by norm_num : (0 : ℝ) < 1 / 2))
    exact ⟨max b V, le_max_left _ _, fun v hv => hV v ((le_max_right _ _).trans hv)⟩
  have hnn : ∀ u v, b ≤ v → 0 ≤ v ^ ω * |T.phi u v| := fun u v hv =>
    mul_nonneg (Real.rpow_nonneg (by linarith) _) (abs_nonneg _)
  have hpow : ∀ u v Y, b ≤ v → v ^ ω * |T.phi u v| ≤ Y → |T.phi u v| ≤ Y * v ^ (-ω) := by
    intro u v Y hv hY
    have hv0 : 0 < v := by linarith
    have hp : 0 < v ^ ω := Real.rpow_pos_of_pos hv0 _
    rw [Real.rpow_neg hv0.le, ← div_eq_mul_inv, le_div_iff₀ hp, mul_comm]
    exact hY
  -- the bound on the compact part
  obtain ⟨u1, v1, hv1, -, -, -, hm1⟩ := FarPhi.exists_max T (ω := ω) hB hV1b
  have hX1 := hnn u1 v1 hv1
  refine ⟨v1 ^ ω * |T.phi u1 v1| + 2 * C3, by linarith, fun u v hv hu hu0 => ?_⟩
  -- the maximum on `{b ≤ v' ≤ v}`
  obtain ⟨u2, v2, hv2, hv2', hu2, hu2', hm2⟩ := FarPhi.exists_max T (ω := ω) hB hv
  have hX := hnn u2 v2 hv2
  have hle : v2 ^ ω * |T.phi u2 v2| ≤ v1 ^ ω * |T.phi u1 v1| + 2 * C3 := by
    rcases le_total v2 V1 with h' | h'
    · linarith [hm1 u2 v2 hv2 h' hu2 hu2']
    · have h3 := hmain v _ hX
        (fun u' v' k1 k2 k3 k4 => hpow u' v' _ k1 (hm2 u' v' k1 k2 k3 k4)) u2 v2 hv2 hv2' hu2 hu2'
      have h4 := mul_le_mul_of_nonneg_left (hV1 v2 h') hX
      linarith
  exact hpow u v _ hv ((hm2 u v hv le_rfl hu hu0).trans hle)

end ScalarCollapse
