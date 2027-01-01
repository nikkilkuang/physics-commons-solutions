import ScalarCollapse.FarE
import ScalarCollapse.Calc
import ScalarCollapse.FarDecay

/-!
# Decay on the outgoing cone from the centre of `Σ`, uniform in the solution

The counterpart of `FarPhi.lean` and `FarDecay.lean` (Lemma 10, Steps 4 and 5) for `FarE a`. The
estimates are the same; the statements are arranged so that every constant is chosen before the
solution `T`. The field `f_ge` of `FarE`, in the form `1 ≤ 2 f`, replaces the bound `1 ≤ C f`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace FarEDecay

variable {a : ℝ}

/-! ### Continuity along lines -/

lemma contOn_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Fe a)) {u v : ℝ}
    (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : ContinuousOn (fun y => F u y) (Ici v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn
    (fun _ hy => ⟨hv.trans hy, (neg_le_neg hy).trans hu, hu0⟩)

lemma contOn_u {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Fe a)) {v : ℝ}
    (hv : a ≤ v) : ContinuousOn (fun x => F x v) (Icc (-v) 0) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn (fun _ hx => ⟨hv, hx.1, hx.2⟩)

variable (T : FarE a) {u v : ℝ}

/-! ### Signs -/

lemma f_ge' (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : 9 / 10 ≤ T.f u v := T.f_ge u v hv hu hu0

lemma f_pos (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : 0 < T.f u v := by
  linarith [f_ge' T hv hu hu0]

lemma mu_nonneg (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : 0 ≤ T.mu u v := by
  have h1 := T.m_nonneg u v hv hu hu0
  have h2 := T.r_pos u v hv hu hu0
  unfold FarE.mu
  positivity

lemma mu_lt_one (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : T.mu u v < 1 := by
  have h := f_pos T hv hu hu0
  have e : T.f u v = 1 - T.mu u v := rfl
  rw [e] at h
  linarith

lemma q_eq (u v : ℝ) : T.q u v = T.mu u v / (T.f u v * T.r u v) := rfl

lemma q_nonneg (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : 0 ≤ T.q u v := by
  have h1 := mu_nonneg T hv hu hu0
  have h2 := T.r_pos u v hv hu hu0
  have h3 := f_pos T hv hu hu0
  rw [q_eq]
  positivity

/-- `q = 2m/(f r²)` -/
lemma q_eq' (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    T.q u v = 2 * T.m u v / (T.f u v * T.r u v ^ 2) := by
  have h2 := (T.r_pos u v hv hu hu0).ne'
  have h3 := (f_pos T hv hu hu0).ne'
  rw [q_eq]
  unfold FarE.mu
  field_simp

/-! ### Derivatives -/

lemma be_v (hv : a ≤ v) (hu : -v < u) (hu0 : u ≤ 0) :
    HasDerivAt (fun y => T.be u y) (-(T.lam u v * T.q u v * T.ze u v)) v := by
  refine ((T.phi_v u v hv hu hu0).add (T.ze_v u v hv hu hu0)).congr_deriv ?_
  unfold FarE.q
  ring

lemma al_u (hv : a ≤ v) (hu : -v < u) (hu0 : u ≤ 0) :
    HasDerivAt (fun x => T.al x v) (-T.nu u v * T.q u v * T.th u v) u := by
  refine ((T.phi_u u v hv hu hu0).add (T.th_u u v hv hu hu0)).congr_deriv ?_
  unfold FarE.q
  ring

/-- `r φ` has the `u`-derivative `ν β`. -/
lemma rphi_u (hv : a ≤ v) (hu : -v < u) (hu0 : u ≤ 0) :
    HasDerivAt (fun x => T.r x v * T.phi x v) (T.nu u v * T.be u v) u := by
  have hr := (T.r_pos u v hv hu.le hu0).ne'
  refine ((T.r_u u v hv hu hu0).mul (T.phi_u u v hv hu hu0)).congr_deriv ?_
  unfold FarE.be
  field_simp

/-! ### Step 4: the decay of `φ` -/

/-- `0 ≤ λ q ≤ 4 C⁴ / v²` -/
lemma lamq_le {C : ℝ} (hB : T.Bounds C) (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    0 ≤ T.lam u v * T.q u v ∧ T.lam u v * T.q u v ≤ 4 * C ^ 4 * (v ^ 2)⁻¹ := by
  have hv0 : 0 < v := by linarith [T.ha]
  have hr := T.r_pos u v hv hu hu0
  have hf := f_pos T hv hu hu0
  have hl := T.lam_pos u v hv hu hu0
  have hm := T.m_nonneg u v hv hu hu0
  have hC := hB.hC
  refine ⟨mul_nonneg hl.le (q_nonneg T hv hu hu0), ?_⟩
  have h1 : T.lam u v * T.m u v ≤ C * C :=
    mul_le_mul (hB.lam_le u v hv hu hu0) (hB.m_le u v hv hu hu0) hm (by linarith)
  have h2 : v ^ 2 ≤ (C * T.r u v) ^ 2 := pow_le_pow_left₀ hv0.le (hB.r_ge u v hv hu hu0) 2
  have h3 : 1 ≤ 2 * T.f u v := by linarith [f_ge' T hv hu hu0]
  rw [q_eq' T hv hu hu0, ← div_eq_mul_inv, ← mul_div_assoc,
    div_le_div_iff₀ (by positivity) (by positivity)]
  calc T.lam u v * (2 * T.m u v) * v ^ 2 = 2 * (T.lam u v * T.m u v) * v ^ 2 := by ring
    _ ≤ 2 * (C * C) * (C * T.r u v) ^ 2 := by gcongr
    _ = 2 * C ^ 4 * T.r u v ^ 2 * 1 := by ring
    _ ≤ 2 * C ^ 4 * T.r u v ^ 2 * (2 * T.f u v) := by gcongr
    _ = 4 * C ^ 4 * (T.f u v * T.r u v ^ 2) := by ring

/-- The values of `β` at the start of the cones `C_u`, `u ≤ 0`, that is, for `v = max a (-u)`. The
constant is chosen before the solution. -/
lemma be_start {a ω K N : ℝ} (hω : 0 < ω) (hω1 : ω < 1) (ha : 1 ≤ a) (hK : 1 ≤ K) (hN : 1 ≤ N) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ T : FarE a, T.OnSigma ω K → (∀ x, -a ≤ x → x ≤ 0 → |T.be x a| ≤ N) →
      ∀ u, u ≤ 0 → |T.be u (max a (-u))| ≤ B * (1 - u) ^ (-ω) := by
  have haω : 0 < (1 + a) ^ ω := Real.rpow_pos_of_pos (by linarith) _
  refine ⟨2 * K + N * (1 + a) ^ ω, by positivity, fun T h hbe u hu0 => ?_⟩
  have hp : 0 < (1 - u) ^ (-ω) := Real.rpow_pos_of_pos (by linarith) _
  rw [add_mul]
  rcases le_total a (-u) with hau | hau
  · rw [max_eq_right hau]
    have h1 := h.be_le (-u) hau
    rw [neg_neg] at h1
    have h2 : (-u) ^ (-ω) ≤ 2 * (1 - u) ^ (-ω) :=
      FarPhi.rpow_neg_le_two_mul (by linarith) (by linarith) hω hω1
    have h3 : K * (-u) ^ (-ω) ≤ K * (2 * (1 - u) ^ (-ω)) :=
      mul_le_mul_of_nonneg_left h2 (by linarith)
    have h4 : 0 ≤ N * (1 + a) ^ ω * (1 - u) ^ (-ω) := by positivity
    linarith
  · rw [max_eq_left hau]
    have h1 := hbe u (by linarith) hu0
    have h2 : (1 + a) ^ (-ω) ≤ (1 - u) ^ (-ω) :=
      Real.rpow_le_rpow_of_nonpos (by linarith) (by linarith) (by linarith)
    have h3 : (1 + a) ^ ω * (1 + a) ^ (-ω) = 1 := by
      rw [← Real.rpow_add (by linarith), add_neg_cancel, Real.rpow_zero]
    have h4 : N ≤ N * (1 + a) ^ ω * (1 - u) ^ (-ω) := by
      calc N = N * (1 + a) ^ ω * (1 + a) ^ (-ω) := by rw [mul_assoc, h3, mul_one]
        _ ≤ N * (1 + a) ^ ω * (1 - u) ^ (-ω) := by gcongr
    have h5 : 0 ≤ 2 * K * (1 - u) ^ (-ω) := by positivity
    linarith

/-- The bound of `β` from a bound of `φ`. -/
lemma be_bound {ω C : ℝ} (hω : 0 < ω) (hω1 : ω < 1) (hB : T.Bounds C) {B : ℝ}
    (hst : ∀ u, u ≤ 0 → |T.be u (max a (-u))| ≤ B * (1 - u) ^ (-ω)) {V X : ℝ} (hX : 0 ≤ X)
    (hphi : ∀ u v, a ≤ v → v ≤ V → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω))
    (hv : a ≤ v) (hvV : v ≤ V) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    |T.be u v| ≤ B * (1 - u) ^ (-ω) + 4 * (4 * C ^ 4) * X * (1 - u) ^ (-ω - 1) := by
  have ha := T.ha
  have hC := hB.hC
  have hst' := hst u hu0
  set v0 := max a (-u) with hv0
  have hav0 : a ≤ v0 := le_max_left _ _
  have huv0 : -v0 ≤ u := by linarith [le_max_right a (-u)]
  have hv0v : v0 ≤ v := max_le hv (by linarith)
  have hv0pos : 0 < v0 := by linarith
  have hP : 0 < v0 ^ (-ω) := Real.rpow_pos_of_pos hv0pos _
  -- the source term
  have hlq : ∀ y ∈ Ioo v0 v, 0 ≤ T.lam u y * T.q u y ∧
      T.lam u y * T.q u y * |T.phi u y| ≤ 4 * C ^ 4 * X * v0 ^ (-ω) * (y ^ 2)⁻¹ := by
    intro y hy
    have h0 : -y ≤ u := by linarith [hy.1]
    have h1 := lamq_le T hB (hav0.trans hy.1.le) h0 hu0
    have h2 := hphi u y (hav0.trans hy.1.le) (hy.2.le.trans hvV) h0 hu0
    have h3 : y ^ (-ω) ≤ v0 ^ (-ω) :=
      Real.rpow_le_rpow_of_nonpos hv0pos hy.1.le (by linarith)
    refine ⟨h1.1, ?_⟩
    calc T.lam u y * T.q u y * |T.phi u y| ≤ (4 * C ^ 4 * (y ^ 2)⁻¹) * (X * v0 ^ (-ω)) :=
          mul_le_mul h1.2 (h2.trans (mul_le_mul_of_nonneg_left h3 hX)) (abs_nonneg _)
            (by positivity)
      _ = 4 * C ^ 4 * X * v0 ^ (-ω) * (y ^ 2)⁻¹ := by ring
  have hGnn : ∀ y ∈ Ioo v0 v,
      0 ≤ |T.be u v0| + 4 * C ^ 4 * X * v0 ^ (-ω) * (v0⁻¹ - y⁻¹) := by
    intro y hy
    have h1 : 0 ≤ v0⁻¹ - y⁻¹ := sub_nonneg.2 (inv_anti₀ hv0pos hy.1.le)
    positivity
  have hFc : ContinuousOn (fun y => T.be u y) (Icc v0 v) :=
    ((contOn_v T.cont_phi hav0 huv0 hu0).add
      (contOn_v T.cont_ze hav0 huv0 hu0)).mono (fun _ hy => hy.1)
  have hGd : ∀ y ∈ Icc v0 v, HasDerivAt
      (fun y => |T.be u v0| + 4 * C ^ 4 * X * v0 ^ (-ω) * (v0⁻¹ - y⁻¹))
      (4 * C ^ 4 * X * v0 ^ (-ω) * (y ^ 2)⁻¹) y := by
    intro y hy
    have hy0 : y ≠ 0 := (hv0pos.trans_le hy.1).ne'
    refine ((((hasDerivAt_inv hy0).const_sub (v0⁻¹)).const_mul
      (4 * C ^ 4 * X * v0 ^ (-ω))).const_add |T.be u v0|).congr_deriv ?_
    ring
  have key := abs_barrier (F := fun y => T.be u y)
    (G := fun y => |T.be u v0| + 4 * C ^ 4 * X * v0 ^ (-ω) * (v0⁻¹ - y⁻¹))
    (F' := fun y => -(T.lam u y * T.q u y * T.ze u y))
    (G' := fun y => 4 * C ^ 4 * X * v0 ^ (-ω) * (y ^ 2)⁻¹) hFc
    (fun y hy => (hGd y hy).continuousAt.continuousWithinAt)
    (fun y hy => be_v T (hav0.trans hy.1.le) (by linarith [hy.1]) hu0)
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
  have h1 : v0 ^ (-ω) ≤ 2 * (1 - u) ^ (-ω) := FarPhi.rpow_neg_le_two_mul h1u hvu hω hω1
  have h2 : v0⁻¹ - v⁻¹ ≤ 2 * (1 - u)⁻¹ := by
    have e1 : v0⁻¹ ≤ ((1 - u) / 2)⁻¹ := inv_anti₀ (by positivity) (by linarith)
    have e2 : ((1 - u) / 2)⁻¹ = 2 * (1 - u)⁻¹ := by rw [inv_div, div_eq_mul_inv]
    have e3 : 0 ≤ v⁻¹ := inv_nonneg.2 (by linarith)
    linarith
  have h3 : 4 * C ^ 4 * X * v0 ^ (-ω) * (v0⁻¹ - v⁻¹) ≤
      4 * (4 * C ^ 4) * X * (1 - u) ^ (-ω - 1) := by
    have h4 : 0 ≤ v0⁻¹ - v⁻¹ := sub_nonneg.2 (inv_anti₀ hv0pos hv0v)
    rw [Real.rpow_sub_one h1u.ne', div_eq_mul_inv]
    calc 4 * C ^ 4 * X * v0 ^ (-ω) * (v0⁻¹ - v⁻¹)
        ≤ 4 * C ^ 4 * X * (2 * (1 - u) ^ (-ω)) * (2 * (1 - u)⁻¹) := by gcongr
      _ = 4 * (4 * C ^ 4) * X * ((1 - u) ^ (-ω) * (1 - u)⁻¹) := by ring
  exact key.trans (add_le_add hst' h3)

/-- `r φ` along the ingoing rays. -/
lemma rphi_bound {ω C : ℝ} (hω : 0 < ω) (hω1 : ω < 1) (hB : T.Bounds C) {B : ℝ} (hB0 : 0 ≤ B)
    (hst : ∀ u, u ≤ 0 → |T.be u (max a (-u))| ≤ B * (1 - u) ^ (-ω)) {V X : ℝ} (hX : 0 ≤ X)
    (hphi : ∀ u v, a ≤ v → v ≤ V → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω))
    (hv : a ≤ v) (hvV : v ≤ V) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    |T.r u v * T.phi u v - T.r (-v) v * T.phi (-v) v| ≤
      C * (B * (1 + v) ^ (1 - ω) / (1 - ω) + 4 * (4 * C ^ 4) * X / ω) := by
  have hv0 : 0 < v := by linarith [T.ha]
  have hC := hB.hC
  have h1ω : 0 < 1 - ω := by linarith
  have hsub : Icc (-v) u ⊆ Icc (-v) 0 := Icc_subset_Icc_right hu0
  have hFc : ContinuousOn (fun x => T.r x v * T.phi x v) (Icc (-v) u) :=
    ((contOn_u T.cont_r hv).mono hsub).mul ((contOn_u T.cont_phi hv).mono hsub)
  have hGd : ∀ x ∈ Icc (-v) u, HasDerivAt
      (fun x => C * (-(B * (1 - x) ^ (1 - ω) / (1 - ω)) +
        4 * (4 * C ^ 4) * X * (1 - x) ^ (-ω) / ω))
      (C * (B * (1 - x) ^ (-ω) + 4 * (4 * C ^ 4) * X * (1 - x) ^ (-ω - 1))) x := by
    intro x hx
    have hx0 : 0 < 1 - x := by linarith [hx.2]
    have e1 : HasDerivAt (fun x : ℝ => 1 - x) (-1) x := (hasDerivAt_id x).const_sub 1
    have e2 := e1.rpow_const (p := 1 - ω) (Or.inl hx0.ne')
    have e3 := e1.rpow_const (p := -ω) (Or.inl hx0.ne')
    rw [show (1 - ω - 1 : ℝ) = -ω by ring] at e2
    refine ((((e2.const_mul B).div_const (1 - ω)).neg.add
      ((e3.const_mul (4 * (4 * C ^ 4) * X)).div_const ω)).const_mul C).congr_deriv ?_
    field_simp
  have key := abs_sub_le_of_deriv_le (F := fun x => T.r x v * T.phi x v)
    (F' := fun x => T.nu x v * T.be x v)
    (G := fun x => C * (-(B * (1 - x) ^ (1 - ω) / (1 - ω)) +
        4 * (4 * C ^ 4) * X * (1 - x) ^ (-ω) / ω))
    (G' := fun x => C * (B * (1 - x) ^ (-ω) + 4 * (4 * C ^ 4) * X * (1 - x) ^ (-ω - 1)))
    hu hFc (fun x hx => (hGd x hx).continuousAt.continuousWithinAt)
    (fun x hx => rphi_u T hv hx.1 (hx.2.le.trans hu0)) (fun x hx => hGd x ⟨hx.1.le, hx.2.le⟩)
    (fun x hx => by
      have h1 := T.nu_neg x v hv hx.1.le (hx.2.le.trans hu0)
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
  have g3 : 4 * (4 * C ^ 4) * X * (1 - u) ^ (-ω) / ω ≤ 4 * (4 * C ^ 4) * X / ω :=
    div_le_div_of_nonneg_right (mul_le_of_le_one_right (by positivity) g2) hω.le
  have g4 : 0 ≤ 4 * (4 * C ^ 4) * X * (1 + v) ^ (-ω) / ω := by positivity
  simp only [g0]
  rw [← mul_sub]
  exact mul_le_mul_of_nonneg_left (by linarith) (by linarith)

/-- The bound of `φ` from a weaker bound `X`. The constants `C3`, `C4` are chosen before the
solution. -/
lemma phi_bound {a ω K N C : ℝ} (hω : 0 < ω) (hω1 : ω < 1) (ha : 1 ≤ a) (hK : 1 ≤ K)
    (hN : 1 ≤ N) (hC : 1 ≤ C) :
    ∃ C3 C4 : ℝ, 0 ≤ C3 ∧ 0 ≤ C4 ∧ ∀ T : FarE a, T.OnSigma ω K → T.Bounds C →
      (∀ x, -a ≤ x → x ≤ 0 → |T.be x a| ≤ N) → ∀ V X : ℝ, 0 ≤ X →
      (∀ u v, a ≤ v → v ≤ V → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω)) →
      ∀ u v, a ≤ v → v ≤ V → -v ≤ u → u ≤ 0 →
        v ^ ω * |T.phi u v| ≤ C3 + X * (C4 * v ^ (-(1 - ω))) := by
  obtain ⟨B, hB0, hst⟩ := be_start hω hω1 ha hK hN
  have h1ω : 0 < 1 - ω := by linarith
  refine ⟨C ^ 2 * K + C ^ 2 * (2 * B / (1 - ω)), C ^ 2 * (4 * (4 * C ^ 4) / ω), by positivity,
    by positivity, ?_⟩
  intro T h hB hbe V X hX hphi u v hv hvV hu hu0
  have hv0 : 0 < v := by linarith
  have h1 := rphi_bound T hω hω1 hB hB0 (hst T h hbe) hX hphi hv hvV hu hu0
  -- the start on `Σ`
  have h2 : |T.r (-v) v * T.phi (-v) v| ≤ C * v * (K * v ^ (-ω)) := by
    rw [abs_mul, abs_of_pos (T.r_pos (-v) v hv le_rfl (by linarith))]
    exact mul_le_mul (hB.r_le (-v) v hv le_rfl (by linarith)) (h.phi_le v hv) (abs_nonneg _)
      (by positivity)
  have h3 : v * |T.phi u v| ≤ C * |T.r u v * T.phi u v| := by
    rw [abs_mul, abs_of_pos (T.r_pos u v hv hu hu0), ← mul_assoc]
    exact mul_le_mul_of_nonneg_right (hB.r_ge u v hv hu hu0) (abs_nonneg _)
  have h4 : |T.r u v * T.phi u v| ≤ C * v * (K * v ^ (-ω)) +
      C * (B * (1 + v) ^ (1 - ω) / (1 - ω) + 4 * (4 * C ^ 4) * X / ω) := by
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
          C * (B * (1 + v) ^ (1 - ω) / (1 - ω) + 4 * (4 * C ^ 4) * X / ω))) := by gcongr
    _ ≤ v ^ (-(1 - ω)) * (C * (C * v * (K * v ^ (-ω)) +
          C * (B * (2 * v ^ (1 - ω)) / (1 - ω) + 4 * (4 * C ^ 4) * X / ω))) := by gcongr
    _ = C ^ 2 * K * (v ^ (-(1 - ω)) * (v * v ^ (-ω))) +
          C ^ 2 * (2 * B / (1 - ω)) * (v ^ (-(1 - ω)) * v ^ (1 - ω)) +
          X * (C ^ 2 * (4 * (4 * C ^ 4) / ω) * v ^ (-(1 - ω))) := by ring
    _ = C ^ 2 * K + C ^ 2 * (2 * B / (1 - ω)) +
          X * (C ^ 2 * (4 * (4 * C ^ 4) / ω) * v ^ (-(1 - ω))) := by rw [e2, e3]; ring

/-- `v^ω |φ|` attains its maximum on the compact set `{a ≤ v ≤ V, -v ≤ u ≤ 0}`. -/
lemma exists_max {ω V : ℝ} (hV : a ≤ V) :
    ∃ u' v', a ≤ v' ∧ v' ≤ V ∧ -v' ≤ u' ∧ u' ≤ 0 ∧ ∀ u v, a ≤ v → v ≤ V → -v ≤ u → u ≤ 0 →
      v ^ ω * |T.phi u v| ≤ v' ^ ω * |T.phi u' v'| := by
  have ha := T.ha
  have hcomp : IsCompact (FarPhi.Kc a V) :=
    (isCompact_Icc.prod isCompact_Icc).inter_right (isClosed_le continuous_snd.neg continuous_fst)
  have hne : (FarPhi.Kc a V).Nonempty :=
    ⟨(0, a), FarPhi.mem_Kc le_rfl hV (by linarith) le_rfl⟩
  have hpos : ∀ p ∈ FarPhi.Kc a V, 1 ≤ p.2 := fun p hp => ha.trans hp.1.2.1
  have hsub : FarPhi.Kc a V ⊆ Fe a := fun p hp => ⟨hp.1.2.1, hp.2, hp.1.1.2⟩
  have hcont : ContinuousOn (fun p : ℝ × ℝ => p.2 ^ ω * |T.phi p.1 p.2|) (FarPhi.Kc a V) :=
    (continuousOn_snd.rpow_const
      (fun p hp => Or.inl (one_pos.trans_le (hpos p hp)).ne')).mul (T.cont_phi.mono hsub).abs
  obtain ⟨p, hp, hmax⟩ := hcomp.exists_isMaxOn hne hcont
  exact ⟨p.1, p.2, hp.1.2.1, hp.1.2.2, hp.2, hp.1.1.2,
    fun u v hv hvV hu hu0 => hmax (FarPhi.mem_Kc hv hvV hu hu0)⟩

/-- The decay of `φ`. The number `V1` is chosen first; the constant `X` depends in addition on the
bound `Φ` for `|φ|` on the part `{v ≤ V1}`; the solution comes last. -/
lemma phi_decay {a ω K N C : ℝ} (hω : 0 < ω) (hω1 : ω < 1) (ha : 1 ≤ a) (hK : 1 ≤ K)
    (hN : 1 ≤ N) (hC : 1 ≤ C) :
    ∃ V1, a ≤ V1 ∧ ∀ Φ, 0 ≤ Φ → ∃ X, 0 ≤ X ∧ ∀ T : FarE a, T.OnSigma ω K → T.Bounds C →
      (∀ x, -a ≤ x → x ≤ 0 → |T.be x a| ≤ N) →
      (∀ u v, a ≤ v → v ≤ V1 → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ Φ) →
      ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω) := by
  obtain ⟨C3, C4, hC3, hC4, hmain⟩ := phi_bound hω hω1 ha hK hN hC
  have h1ω : 0 < 1 - ω := by linarith
  -- for `v ≥ V1` the term with `X` is absorbed
  obtain ⟨V1, hV1a, hV1⟩ : ∃ V1, a ≤ V1 ∧ ∀ v, V1 ≤ v → C4 * v ^ (-(1 - ω)) ≤ 1 / 2 := by
    have ht := (tendsto_rpow_neg_atTop h1ω).const_mul C4
    rw [mul_zero] at ht
    obtain ⟨V, hV⟩ := eventually_atTop.1 (ht.eventually_le_const (by norm_num : (0 : ℝ) < 1 / 2))
    exact ⟨max a V, le_max_left _ _, fun v hv => hV v ((le_max_right _ _).trans hv)⟩
  have hV1ω : 0 ≤ V1 ^ ω := Real.rpow_nonneg (by linarith) _
  refine ⟨V1, hV1a, fun Φ hΦ => ⟨V1 ^ ω * Φ + 2 * C3, by positivity, ?_⟩⟩
  intro T h hB hbe hcp u v hv hu hu0
  have hpow : ∀ u v Y, a ≤ v → v ^ ω * |T.phi u v| ≤ Y → |T.phi u v| ≤ Y * v ^ (-ω) := by
    intro u v Y hv hY
    have hv0 : 0 < v := by linarith
    have hp : 0 < v ^ ω := Real.rpow_pos_of_pos hv0 _
    rw [Real.rpow_neg hv0.le, ← div_eq_mul_inv, le_div_iff₀ hp, mul_comm]
    exact hY
  -- the maximum on `{a ≤ v' ≤ v}`
  obtain ⟨u2, v2, hv2, hv2', hu2, hu2', hm2⟩ := exists_max T (ω := ω) hv
  have hX : 0 ≤ v2 ^ ω * |T.phi u2 v2| :=
    mul_nonneg (Real.rpow_nonneg (by linarith) _) (abs_nonneg _)
  have hle : v2 ^ ω * |T.phi u2 v2| ≤ V1 ^ ω * Φ + 2 * C3 := by
    rcases le_total v2 V1 with h' | h'
    · -- the compact part
      have h3 : v2 ^ ω * |T.phi u2 v2| ≤ V1 ^ ω * Φ :=
        mul_le_mul (Real.rpow_le_rpow (by linarith) h' hω.le) (hcp u2 v2 hv2 h' hu2 hu2')
          (abs_nonneg _) hV1ω
      linarith
    · have h3 := hmain T h hB hbe v _ hX
        (fun u' v' k1 k2 k3 k4 => hpow u' v' _ k1 (hm2 u' v' k1 k2 k3 k4)) u2 v2 hv2 hv2' hu2 hu2'
      have h4 := mul_le_mul_of_nonneg_left (hV1 v2 h') hX
      have h5 : 0 ≤ V1 ^ ω * Φ := mul_nonneg hV1ω hΦ
      linarith
  exact hpow u v _ hv ((hm2 u v hv le_rfl hu hu0).trans hle)

/-! ### Step 5: `α` and `∂_r α` -/

/-- `1/(f r²) ≤ 2C²/v²` -/
lemma inv_fr2_le {C : ℝ} (hB : T.Bounds C) (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    1 / (T.f u v * T.r u v ^ 2) ≤ 2 * C ^ 2 / v ^ 2 := by
  have hv0 : 0 < v := by linarith [T.ha]
  have hf := f_pos T hv hu hu0
  have hr := T.r_pos u v hv hu hu0
  have h1 : v ^ 2 ≤ (C * T.r u v) ^ 2 := pow_le_pow_left₀ hv0.le (hB.r_ge u v hv hu hu0) 2
  have h2 : 1 ≤ 2 * T.f u v := by linarith [f_ge' T hv hu hu0]
  have h3 : v ^ 2 ≤ (2 * T.f u v) * (C * T.r u v) ^ 2 :=
    h1.trans (le_mul_of_one_le_left (sq_nonneg _) h2)
  rw [div_le_div_iff₀ (mul_pos hf (pow_pos hr 2)) (pow_pos hv0 2)]
  calc 1 * v ^ 2 = v ^ 2 := one_mul _
    _ ≤ (2 * T.f u v) * (C * T.r u v) ^ 2 := h3
    _ = 2 * C ^ 2 * (T.f u v * T.r u v ^ 2) := by ring

/-- `-ν q ≤ 4C⁴/v²` -/
lemma nuq_le {C : ℝ} (hB : T.Bounds C) (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    -T.nu u v * T.q u v ≤ 4 * C ^ 4 / v ^ 2 := by
  have hC : 0 < C := lt_of_lt_of_le one_pos hB.hC
  have hq0 := q_nonneg T hv hu hu0
  have h1 := inv_fr2_le T hB hv hu hu0
  have hm := hB.m_le u v hv hu hu0
  have hq : T.q u v ≤ 2 * C * (2 * C ^ 2 / v ^ 2) := by
    rw [q_eq' T hv hu hu0]
    calc 2 * T.m u v / (T.f u v * T.r u v ^ 2)
        = 2 * T.m u v * (1 / (T.f u v * T.r u v ^ 2)) := by ring
      _ ≤ 2 * C * (2 * C ^ 2 / v ^ 2) :=
          mul_le_mul (by linarith) h1
            (one_div_nonneg.2 (mul_nonneg (f_pos T hv hu hu0).le (sq_nonneg _))) (by linarith)
  calc -T.nu u v * T.q u v ≤ C * (2 * C * (2 * C ^ 2 / v ^ 2)) :=
        mul_le_mul (hB.nu_le u v hv hu hu0) hq hq0 hC.le
    _ = 4 * C ^ 4 / v ^ 2 := by ring

/-- `α` along the ingoing rays. -/
lemma al_ray {ω K : ℝ} (h : T.OnSigma ω K) {C : ℝ} (hB : T.Bounds C) {X : ℝ} (hX : 0 ≤ X)
    (hphi : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω)) (hv : a ≤ v)
    (hu : -v ≤ u) (hu0 : u ≤ 0) :
    |T.al u v| ≤ (K + X + 1) * Real.exp (8 * C ^ 4) * v ^ (-ω) := by
  have hv1 : 1 ≤ v := T.ha.trans hv
  have hv0 : 0 < v := by linarith
  have hK := h.hK
  have hC := hB.hC
  set w : ℝ := v ^ (-ω) with hw
  have hw0 : 0 < w := Real.rpow_pos_of_pos hv0 _
  set A : ℝ := 4 * C ^ 4 / v ^ 2 with hA
  have hA0 : 0 < A := by positivity
  have hc : ContinuousOn (fun x => T.al x v) (Icc (-v) 0) :=
    (contOn_u T.cont_phi hv).add (contOn_u T.cont_th hv)
  have hd : ∀ x ∈ Ioo (-v) 0,
      HasDerivAt (fun x => T.al x v) (-T.nu x v * T.q x v * T.th x v) x :=
    fun x hx => al_u T hv hx.1 hx.2.le
  have h0 : |T.al (-v) v| < (K + X + 1) * w :=
    (h.al_le v hv).trans_lt (mul_lt_mul_of_pos_right (by linarith) hw0)
  have hD : A * (X * w) < A * ((K + X + 1) * w) :=
    mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_right (by linarith) hw0) hA0
  have hder : ∀ x ∈ Ioo (-v) 0,
      |-T.nu x v * T.q x v * T.th x v| ≤ A * |T.al x v| + A * (X * w) := by
    intro x hx
    have e1 := nuq_le T hB hv hx.1.le hx.2.le
    have e2 : 0 ≤ -T.nu x v * T.q x v :=
      mul_nonneg (by linarith [T.nu_neg x v hv hx.1.le hx.2.le]) (q_nonneg T hv hx.1.le hx.2.le)
    have e3 : |T.th x v| ≤ |T.al x v| + X * w := by
      have e4 : T.th x v = T.al x v - T.phi x v := by unfold FarE.al; ring
      have e5 := hphi x v hv hx.1.le hx.2.le
      rw [e4]
      calc |T.al x v - T.phi x v| ≤ |T.al x v| + |T.phi x v| := abs_sub _ _
        _ ≤ |T.al x v| + X * w := by linarith
    rw [abs_mul, abs_of_nonneg e2]
    calc -T.nu x v * T.q x v * |T.th x v| ≤ A * (|T.al x v| + X * w) :=
          mul_le_mul e1 e3 (abs_nonneg _) hA0.le
      _ = A * |T.al x v| + A * (X * w) := by ring
  have h1 := FarDecay.linear_barrier hA0.le hA0.le (by positivity) hc hd h0 hD hder u ⟨hu, hu0⟩
  have h2 : (A + A) * (u + v) ≤ 8 * C ^ 4 := by
    have e1 : (A + A) * (u + v) ≤ (A + A) * v :=
      mul_le_mul_of_nonneg_left (by linarith) (by linarith)
    have e2 : (A + A) * v = 8 * C ^ 4 / v := by
      rw [hA]
      field_simp
      ring
    have e3 : 8 * C ^ 4 / v ≤ 8 * C ^ 4 := div_le_self (by positivity) hv1
    linarith
  calc |T.al u v| ≤ (K + X + 1) * w * Real.exp ((A + A) * (u + v)) := h1
    _ ≤ (K + X + 1) * w * Real.exp (8 * C ^ 4) :=
        mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 h2) (by positivity)
    _ = (K + X + 1) * Real.exp (8 * C ^ 4) * w := by ring

/-- `∂_r α` along the ingoing rays. -/
lemma da_ray {ω K : ℝ} (hω : 0 < ω) (h : T.OnSigma ω K) {C : ℝ} (hB : T.Bounds C) {Y : ℝ}
    (hY : 0 ≤ Y) (hth : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → |T.th u v| ≤ Y * v ^ (-ω))
    (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    |T.da u v| ≤ (K + 2 * C ^ 3 * (Y * (Y ^ 2 + 3)) + 1) * Real.exp (8 * C ^ 4 + 1) *
      v ^ (-(1 + ω)) := by
  have hv1 : 1 ≤ v := T.ha.trans hv
  have hv0 : 0 < v := by linarith
  have hK := h.hK
  have hC := hB.hC
  set w : ℝ := v ^ (-ω) with hw
  have hw0 : 0 < w := Real.rpow_pos_of_pos hv0 _
  have hw1 : w ≤ 1 := Real.rpow_le_one_of_one_le_of_nonpos hv1 (by linarith)
  have hwv : v ^ (-(1 + ω)) = w / v := by
    rw [hw, show -(1 + ω) = -ω - 1 by ring, Real.rpow_sub_one hv0.ne']
  set A : ℝ := 4 * C ^ 4 / v ^ 2 with hA
  have hA0 : 0 < A := by positivity
  set C7 : ℝ := 2 * C ^ 3 * (Y * (Y ^ 2 + 3)) with hC7
  have hC70 : 0 ≤ C7 := by positivity
  have hwv0 : 0 < w / v := div_pos hw0 hv0
  have hc : ContinuousOn (fun x => T.da x v) (Icc (-v) 0) := contOn_u T.cont_da hv
  have hd : ∀ x ∈ Ioo (-v) 0, HasDerivAt (fun x => T.da x v)
      (-T.nu x v * (2 * T.q x v * T.da x v +
        T.th x v * (T.th x v ^ 2 - 3 * T.mu x v) / (T.f x v * T.r x v ^ 2))) x :=
    fun x hx => T.da_u x v hv hx.1 hx.2.le
  have h0 : |T.da (-v) v| < (K + C7 + 1) * (w / v) := by
    have e1 := h.da_le v hv
    rw [hwv] at e1
    exact e1.trans_lt (mul_lt_mul_of_pos_right (by linarith) hwv0)
  have hD : C7 * (w / v ^ 2) < 1 / v * ((K + C7 + 1) * (w / v)) := by
    have e1 : 1 / v * ((K + C7 + 1) * (w / v)) = (K + C7 + 1) * (w / v ^ 2) := by
      field_simp
    rw [e1]
    exact mul_lt_mul_of_pos_right (by linarith) (div_pos hw0 (pow_pos hv0 2))
  have hder : ∀ x ∈ Ioo (-v) 0,
      |-T.nu x v * (2 * T.q x v * T.da x v +
        T.th x v * (T.th x v ^ 2 - 3 * T.mu x v) / (T.f x v * T.r x v ^ 2))| ≤
      2 * A * |T.da x v| + C7 * (w / v ^ 2) := by
    intro x hx
    have hn0 : 0 ≤ -T.nu x v := by linarith [T.nu_neg x v hv hx.1.le hx.2.le]
    have hnC := hB.nu_le x v hv hx.1.le hx.2.le
    have e1 := nuq_le T hB hv hx.1.le hx.2.le
    have e2 : 0 ≤ -T.nu x v * T.q x v := mul_nonneg hn0 (q_nonneg T hv hx.1.le hx.2.le)
    have e3 := inv_fr2_le T hB hv hx.1.le hx.2.le
    have e4 : 0 ≤ 1 / (T.f x v * T.r x v ^ 2) :=
      one_div_nonneg.2 (mul_nonneg (f_pos T hv hx.1.le hx.2.le).le (sq_nonneg _))
    have t1 : |T.th x v| ≤ Y * w := hth x v hv hx.1.le hx.2.le
    have t2 : |T.th x v| ≤ Y := t1.trans (mul_le_of_le_one_right hY hw1)
    have t3 : T.th x v ^ 2 ≤ Y ^ 2 := by
      rw [← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) t2 2
    have t4 : |T.th x v ^ 2 - 3 * T.mu x v| ≤ Y ^ 2 + 3 := by
      have m0 := mu_nonneg T hv hx.1.le hx.2.le
      have m1 := mu_lt_one T hv hx.1.le hx.2.le
      have m2 := sq_nonneg (T.th x v)
      have m3 := sq_nonneg Y
      rw [abs_le]
      constructor <;> linarith
    have t5 : |T.th x v * (T.th x v ^ 2 - 3 * T.mu x v)| ≤ Y * w * (Y ^ 2 + 3) := by
      rw [abs_mul]
      exact mul_le_mul t1 t4 (abs_nonneg _) (mul_nonneg hY hw0.le)
    have s1 : |-T.nu x v * (2 * T.q x v * T.da x v)| ≤ 2 * A * |T.da x v| := by
      have e5 : -T.nu x v * (2 * T.q x v * T.da x v) =
          2 * (-T.nu x v * T.q x v) * T.da x v := by ring
      rw [e5, abs_mul, abs_of_nonneg (by linarith : 0 ≤ 2 * (-T.nu x v * T.q x v))]
      exact mul_le_mul_of_nonneg_right (by linarith) (abs_nonneg _)
    have s2 : |-T.nu x v * (T.th x v * (T.th x v ^ 2 - 3 * T.mu x v) /
        (T.f x v * T.r x v ^ 2))| ≤ C7 * (w / v ^ 2) := by
      rw [abs_mul, abs_of_nonneg hn0, div_eq_mul_one_div, abs_mul, abs_of_nonneg e4]
      calc -T.nu x v * (|T.th x v * (T.th x v ^ 2 - 3 * T.mu x v)| *
            (1 / (T.f x v * T.r x v ^ 2)))
          ≤ C * (Y * w * (Y ^ 2 + 3) * (2 * C ^ 2 / v ^ 2)) :=
            mul_le_mul hnC (mul_le_mul t5 e3 e4 (by positivity))
              (mul_nonneg (abs_nonneg _) e4) (by linarith)
        _ = C7 * (w / v ^ 2) := by rw [hC7]; ring
    rw [mul_add]
    exact (abs_add_le _ _).trans (add_le_add s1 s2)
  have h1 := FarDecay.linear_barrier (by linarith : 0 ≤ 2 * A) (by positivity : 0 ≤ 1 / v)
    (by positivity) hc hd h0 hD hder u ⟨hu, hu0⟩
  have h2 : (2 * A + 1 / v) * (u + v) ≤ 8 * C ^ 4 + 1 := by
    have e0 : 0 ≤ 1 / v := by positivity
    have e1 : (2 * A + 1 / v) * (u + v) ≤ (2 * A + 1 / v) * v :=
      mul_le_mul_of_nonneg_left (by linarith) (by linarith)
    have e2 : (2 * A + 1 / v) * v = 8 * C ^ 4 / v + 1 := by
      rw [hA]
      field_simp
      ring
    have e3 : 8 * C ^ 4 / v ≤ 8 * C ^ 4 := div_le_self (by positivity) hv1
    linarith
  rw [hwv]
  calc |T.da u v| ≤ (K + C7 + 1) * (w / v) * Real.exp ((2 * A + 1 / v) * (u + v)) := h1
    _ ≤ (K + C7 + 1) * (w / v) * Real.exp (8 * C ^ 4 + 1) :=
        mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 h2) (by positivity)
    _ = (K + C7 + 1) * Real.exp (8 * C ^ 4 + 1) * (w / v) := by ring

end FarEDecay

/-- The order of the quantifiers: `V1` is chosen first, then a bound `Φ` for `φ` on the compact
part `{v ≤ V1}`, then the constant `C'`, then the solution. -/
theorem farE_decay {a ω K N C : ℝ} (hω : 0 < ω) (hω1 : ω < 1) (ha : 1 ≤ a) (hK : 1 ≤ K)
    (hN : 1 ≤ N) (hC : 1 ≤ C) :
    ∃ V1, a ≤ V1 ∧ ∀ Φ, 0 ≤ Φ → ∃ C', 1 ≤ C' ∧ ∀ T : FarE a, T.OnSigma ω K → T.Bounds C →
      (∀ x, -a ≤ x → x ≤ 0 → |T.be x a| ≤ N) →
      (∀ u v, a ≤ v → v ≤ V1 → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ Φ) →
      ∀ v, a ≤ v → |T.al 0 v| ≤ C' * v ^ (-ω) ∧ |T.da 0 v| ≤ C' * v ^ (-(1 + ω)) := by
  obtain ⟨V1, hV1, hV⟩ := FarEDecay.phi_decay hω hω1 ha hK hN hC
  refine ⟨V1, hV1, fun Φ hΦ => ?_⟩
  obtain ⟨X, hX, hphi⟩ := hV Φ hΦ
  -- the constants, chosen before the solution
  set C5 : ℝ := (K + X + 1) * Real.exp (8 * C ^ 4) with hC5
  have hC5pos : 0 ≤ C5 := by positivity
  set Y : ℝ := C5 + X with hYdef
  have hY : 0 ≤ Y := by positivity
  set C8 : ℝ := (K + 2 * C ^ 3 * (Y * (Y ^ 2 + 3)) + 1) * Real.exp (8 * C ^ 4 + 1) with hC8
  refine ⟨max 1 (max C5 C8), le_max_left _ _, fun T h hB hbe hcp v hv => ?_⟩
  have hphi' := hphi T h hB hbe hcp
  have hth : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → |T.th u v| ≤ Y * v ^ (-ω) := by
    intro u v hv hu hu0
    have h1 := FarEDecay.al_ray T h hB hX hphi' hv hu hu0
    have h2 := hphi' u v hv hu hu0
    have h3 : T.th u v = T.al u v - T.phi u v := by unfold FarE.al; ring
    rw [h3]
    calc |T.al u v - T.phi u v| ≤ |T.al u v| + |T.phi u v| := abs_sub _ _
      _ ≤ C5 * v ^ (-ω) + X * v ^ (-ω) := add_le_add h1 h2
      _ = Y * v ^ (-ω) := by rw [hYdef]; ring
  have hv0 : 0 < v := by linarith
  have hu : -v ≤ 0 := by linarith
  constructor
  · exact (FarEDecay.al_ray T h hB hX hphi' hv hu le_rfl).trans
      (mul_le_mul_of_nonneg_right ((le_max_left _ _).trans (le_max_right _ _))
        (Real.rpow_nonneg hv0.le _))
  · exact (FarEDecay.da_ray T hω h hB hY hth hv hu le_rfl).trans
      (mul_le_mul_of_nonneg_right ((le_max_right _ _).trans (le_max_right _ _))
        (Real.rpow_nonneg hv0.le _))

end ScalarCollapse
