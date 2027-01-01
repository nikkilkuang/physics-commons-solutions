import ScalarCollapse.DecayAux2

/-!
# Tools for `Decay.lean`, part 3: bounds along the ingoing rays

`λ`, `L → ∞`, `α`, `∂_v log λ`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace DecayAux

/-- If `x ≤ 2 y`, then `y^{-a} ≤ 8 x^{-a}` for `0 ≤ a ≤ 3`. -/
lemma rpow_neg_half {x y a : ℝ} (hx : 0 < x) (h : x ≤ 2 * y) (ha : 0 ≤ a) (ha3 : a ≤ 3) :
    y ^ (-a) ≤ 8 * x ^ (-a) := by
  have h1 : y ^ (-a) ≤ (x / 2) ^ (-a) :=
    Real.rpow_le_rpow_of_nonpos (by linarith) (by linarith) (by linarith)
  have h2 : (x / 2) ^ (-a) = 2 ^ a * x ^ (-a) := by
    rw [Real.div_rpow hx.le (by norm_num), Real.rpow_neg (by norm_num : (0:ℝ) ≤ 2) a]
    field_simp
  have h3 : (2 : ℝ) ^ a ≤ 8 := by
    calc (2 : ℝ) ^ a ≤ 2 ^ (3 : ℝ) := Real.rpow_le_rpow_of_exponent_le (by norm_num) ha3
      _ = 8 := by norm_num
  rw [h2] at h1
  exact h1.trans (mul_le_mul_of_nonneg_right h3 (Real.rpow_nonneg hx.le _))

variable {S : Sol} {p us B : ℝ} {L : ℝ → ℝ}

namespace Setup

/-! ### `λ` from below -/

lemma lam_ge (H : Setup S p us B L) (hlam0 : ∃ c > 0, ∀ v, us ≤ v → c ≤ S.lam us v) :
    ∃ C, 1 ≤ C ∧ ∀ u v, us ≤ u → u ≤ v → 1 ≤ C * S.lam u v := by
  obtain ⟨c, hc, hlam0⟩ := hlam0
  obtain ⟨N, hN, hnu⟩ := H.nu_le
  obtain ⟨K, hK, hq⟩ := H.q3
  have hp := H.hp
  have hE := Real.exp_pos (K * N / (2 * p))
  refine ⟨Real.exp (K * N / (2 * p)) / c + 1, by
    have : 0 < Real.exp (K * N / (2 * p)) / c := by positivity
    linarith, fun u v hu huv => ?_⟩
  have hpos : ∀ x, us ≤ x → x ≤ v → 0 < S.lam x v := fun x hx hxv =>
    S.lam_pos x v (H.one_le_u hx) hxv
  have hc1 : ContinuousOn (fun x => S.lam x v) (Icc us u) := (contOn_u S.cont_lam v).mono
    (fun x hx => ⟨H.one_le_u hx.1, hx.2.trans huv⟩)
  have h1 := H.ray_int (F := fun x => Real.log (S.lam x v)) (F' := fun x => S.q x v * S.nu x v)
    (c := K * N) (a := 2 * p) hu (by linarith) (by positivity)
    (hc1.log (fun x hx => (hpos x hx.1 (hx.2.trans huv)).ne'))
    (fun x hx => S.log_lam_u (H.hus.trans_lt hx.1) (hx.2.trans_le huv))
    (fun x hx => by
      have hxv := hx.2.trans_le huv
      have hq0 := S.q_nonneg (H.one_le_u hx.1.le) hxv
      have hn := S.nu_neg x v (H.one_le_u hx.1.le) hxv.le
      have e1 := hq x v hx.1.le hxv
      have e2 := hnu x v hx.1.le hxv.le
      rw [abs_mul, abs_of_nonneg hq0, abs_of_neg hn]
      calc S.q x v * -S.nu x v ≤ (K * L x ^ (-(1 + 2 * p))) * (N * -S.nu x x) :=
            mul_le_mul e1 e2 (by linarith) (hq0.trans e1)
        _ = _ := by ring)
  have h2 := hpos u hu huv
  have h3 := hpos us le_rfl (hu.trans huv)
  have h4 : Real.log (S.lam us v) ≤ K * N / (2 * p) + Real.log (S.lam u v) := by
    linarith [neg_abs_le (Real.log (S.lam u v) - Real.log (S.lam us v))]
  have h5 : S.lam us v ≤ Real.exp (K * N / (2 * p)) * S.lam u v := by
    calc S.lam us v = Real.exp (Real.log (S.lam us v)) := (Real.exp_log h3).symm
      _ ≤ Real.exp (K * N / (2 * p) + Real.log (S.lam u v)) := Real.exp_le_exp.2 h4
      _ = _ := by rw [Real.exp_add, Real.exp_log h2]
  have h6 := (hlam0 v (hu.trans huv)).trans h5
  have h7 : 1 ≤ Real.exp (K * N / (2 * p)) / c * S.lam u v := by
    rw [div_mul_eq_mul_div, le_div_iff₀ hc]; linarith
  linarith

/-! ### `L → ∞` -/

lemma L_inf (H : Setup S p us B L) (hlam0 : ∃ c > 0, ∀ v, us ≤ v → c ≤ S.lam us v) :
    Tendsto L atTop atTop := by
  obtain ⟨C, hC, h⟩ := H.lam_ge hlam0
  have hC0 : 0 < C := by linarith
  have h1 : ∀ u, us ≤ u → C⁻¹ * (u - us) ≤ L u := by
    intro u hu
    have hLc : ContinuousOn L (Icc us u) := H.L_cont.mono (fun _ hx => hx.1)
    have h2 := le_of_deriv_nonneg (F := fun x => C * L x - x) (F' := fun x => C * (-S.nu x x) - 1)
      hu ((continuousOn_const.mul hLc).sub continuousOn_id)
      (fun x hx => ((H.L_deriv x hx.1).const_mul C).sub (hasDerivAt_id x))
      (fun x hx => by
        have h3 := h x x hx.1.le le_rfl
        rw [S.lam_diag x (H.one_le_u hx.1.le)] at h3
        linarith)
    simp only [H.L_us] at h2
    rw [inv_mul_le_iff₀ hC0]
    linarith
  have h2 : Tendsto (fun u => C⁻¹ * (u - us)) atTop atTop :=
    (tendsto_atTop_add_const_right atTop (-us) tendsto_id).const_mul_atTop (inv_pos.2 hC0)
  exact tendsto_atTop_mono' atTop ((eventually_ge_atTop us).mono h1) h2

/-! ### `α` -/

lemma th_le_B (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) : |S.th u v| ≤ B := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have hL := H.L_pos hu
  have hp := H.hp
  rcases le_total (S.r u v) (L u) with hc | hc
  · have h1 : S.r u v ^ (3 / 4 : ℝ) * L u ^ (-(3 / 4 + p)) ≤ L u ^ (-p) :=
      mul_rpow_le_I hr.le hL hc (by norm_num) (by ring)
    have h2 : L u ^ (-p) ≤ 1 := Real.rpow_le_one_of_one_le_of_nonpos (H.L_ge hu) (by linarith)
    calc |S.th u v| ≤ B * (S.r u v ^ (3 / 4 : ℝ) * L u ^ (-(3 / 4 + p))) := by
          linarith [H.th1 hu huv]
      _ ≤ B * 1 := mul_le_mul_of_nonneg_left (h1.trans h2) H.hB.le
      _ = B := mul_one B
  · have h2 : S.r u v ^ (-p) ≤ 1 :=
      Real.rpow_le_one_of_one_le_of_nonpos ((H.L_ge hu).trans hc) (by linarith)
    calc |S.th u v| ≤ B * S.r u v ^ (-p) := H.th2 hu huv
      _ ≤ B * 1 := mul_le_mul_of_nonneg_left h2 H.hB.le
      _ = B := mul_one B

lemma al_le (H : Setup S p us B L) (hal : ∃ C0, ∀ v, us < v → |S.al us v| ≤ C0) :
    ∃ C, 0 ≤ C ∧ ∀ u v, us ≤ u → u < v → |S.al u v| ≤ C := by
  obtain ⟨C0, hal⟩ := hal
  obtain ⟨N, hN, hnu⟩ := H.nu_le
  obtain ⟨K, hK, hq⟩ := H.q3
  have hp := H.hp
  have hB := H.hB
  refine ⟨|C0| + K * N * B / (2 * p), by positivity, fun u v hu huv => ?_⟩
  have hc1 : ContinuousOn (fun x => S.phi x v) (Icc us u) := (contOn_u' S.cont_phi v).mono
    (fun x hx => ⟨H.one_le_u hx.1, hx.2.trans_lt huv⟩)
  have hc2 : ContinuousOn (fun x => S.th x v) (Icc us u) := (contOn_u S.cont_th v).mono
    (fun x hx => ⟨H.one_le_u hx.1, hx.2.trans huv.le⟩)
  have h1 := H.ray_int (F := fun x => S.al x v) (F' := fun x => -S.nu x v * S.q x v * S.th x v)
    (c := K * N * B) (a := 2 * p) hu (by linarith) (by positivity) (hc1.add hc2)
    (fun x hx => S.al_u (H.hus.trans_lt hx.1) (hx.2.trans huv))
    (fun x hx => by
      have hxv := hx.2.trans huv
      have hq0 := S.q_nonneg (H.one_le_u hx.1.le) hxv
      have hn := S.nu_neg x v (H.one_le_u hx.1.le) hxv.le
      have e1 := hq x v hx.1.le hxv
      have e2 := hnu x v hx.1.le hxv.le
      have e3 := H.th_le_B hx.1.le hxv
      have e4 : S.q x v * -S.nu x v ≤ (K * L x ^ (-(1 + 2 * p))) * (N * -S.nu x x) :=
        mul_le_mul e1 e2 (by linarith) (hq0.trans e1)
      have e5 : 0 ≤ S.q x v * -S.nu x v := mul_nonneg hq0 (by linarith)
      rw [abs_mul, abs_mul, abs_neg, abs_of_nonneg hq0, abs_of_neg hn]
      calc -S.nu x v * S.q x v * |S.th x v| = (S.q x v * -S.nu x v) * |S.th x v| := by ring
        _ ≤ ((K * L x ^ (-(1 + 2 * p))) * (N * -S.nu x x)) * B :=
            mul_le_mul e4 e3 (abs_nonneg _) (e5.trans e4)
        _ = _ := by ring)
  have h2 := (hal v (hu.trans_lt huv)).trans (le_abs_self C0)
  calc |S.al u v| = |(S.al u v - S.al us v) + S.al us v| := by ring_nf
    _ ≤ |S.al u v - S.al us v| + |S.al us v| := abs_add_le _ _
    _ ≤ _ := by linarith

/-! ### `μ` -/

lemma mu1 (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    S.mu u v ≤ 2 * B ^ 2 * S.r u v ^ (3 / 2 : ℝ) * L u ^ (-(3 / 2 + 2 * p)) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have h2 := H.m1 hu huv
  have h3 : S.r u v ^ (5 / 2 : ℝ) = S.r u v ^ (3 / 2 : ℝ) * S.r u v := by
    rw [← Real.rpow_add_one hr.ne']; norm_num
  unfold Sol.mu
  rw [div_le_iff₀ hr]
  rw [h3] at h2
  linarith

lemma mu2 (H : Setup S p us B L) : ∃ C, 0 ≤ C ∧ ∀ u v, us ≤ u → u < v →
    S.mu u v ≤ C * S.r u v ^ (-(1 : ℝ)) * L u ^ (1 - 2 * p) := by
  obtain ⟨C, hC, h⟩ := H.m2
  refine ⟨2 * C, by positivity, fun u v hu huv => ?_⟩
  have hr := S.r_pos (H.one_le_u hu) huv
  have h2 := h u v hu huv
  unfold Sol.mu
  rw [div_le_iff₀ hr, Real.rpow_neg_one]
  calc 2 * S.m u v ≤ 2 * (C * L u ^ (1 - 2 * p)) := by linarith
    _ = _ := by field_simp

/-! ### `∂_v log λ` -/

/-- The source of the equation for `∂_v log λ`. -/
lemma dl_src (H : Setup S p us B L) : ∃ C, 0 ≤ C ∧ ∀ u v, us ≤ u → u < v →
    (S.th u v ^ 2 + 2 * S.mu u v) / S.r u v ^ 2 ≤
      C * (S.r u v + L u) ^ (-(5 / 2 : ℝ)) * S.r u v ^ (-(1 / 2 : ℝ)) := by
  obtain ⟨C, hC, h⟩ := H.mu2
  have hp := H.hp
  have hB := H.hB
  refine ⟨40 * B ^ 2 + 8 * (B ^ 2 + 2 * C), by positivity, fun u v hu huv => ?_⟩
  have hr := S.r_pos (H.one_le_u hu) huv
  have hL := H.L_pos hu
  have hL1 := H.L_ge hu
  set X := (S.r u v + L u) ^ (-(5 / 2 : ℝ)) with hX
  set R := S.r u v ^ (-(1 / 2 : ℝ)) with hR
  have hX0 : 0 ≤ X := Real.rpow_nonneg (by linarith) _
  have hR0 : 0 ≤ R := Real.rpow_nonneg hr.le _
  have hXR := mul_nonneg hX0 hR0
  rcases le_total (S.r u v) (L u) with hc | hc
  · have e1 := H.th1_sq hu huv
    have e2 := H.mu1 hu huv
    have e3 : S.r u v ^ (3 / 2 : ℝ) = R * S.r u v ^ 2 := by
      rw [← Real.rpow_two]; exact (rpow_mul_eq hr (by norm_num)).symm
    have e4 : L u ^ (-(3 / 2 + 2 * p)) ≤ L u ^ (-(5 / 2 : ℝ)) :=
      Real.rpow_le_rpow_of_exponent_le hL1 (by linarith)
    have e5 : L u ^ (-(5 / 2 : ℝ)) ≤ 8 * X :=
      rpow_neg_half (by linarith) (by linarith) (by norm_num) (by norm_num)
    have e6 : S.th u v ^ 2 + 2 * S.mu u v ≤
        5 * B ^ 2 * (S.r u v ^ (3 / 2 : ℝ) * L u ^ (-(3 / 2 + 2 * p))) := by linarith
    have e7 : S.r u v ^ (3 / 2 : ℝ) * L u ^ (-(3 / 2 + 2 * p)) ≤ (R * S.r u v ^ 2) * (8 * X) := by
      rw [e3]; exact mul_le_mul_of_nonneg_left (e4.trans e5) (by positivity)
    rw [div_le_iff₀ (by positivity)]
    have e8 : 0 ≤ (8 * (B ^ 2 + 2 * C)) * X * R * S.r u v ^ 2 := by positivity
    calc S.th u v ^ 2 + 2 * S.mu u v ≤ 5 * B ^ 2 * ((R * S.r u v ^ 2) * (8 * X)) :=
          e6.trans (mul_le_mul_of_nonneg_left e7 (by positivity))
      _ = 40 * B ^ 2 * X * R * S.r u v ^ 2 := by ring
      _ ≤ 40 * B ^ 2 * X * R * S.r u v ^ 2 + (8 * (B ^ 2 + 2 * C)) * X * R * S.r u v ^ 2 := by
          linarith
      _ = _ := by ring
  · have hr1 : 1 ≤ S.r u v := hL1.trans hc
    have e1 := H.th2_sq hu huv
    have e2 := h u v hu huv
    have e3 : S.r u v ^ (-(2 * p)) ≤ S.r u v ^ (-(1 : ℝ)) :=
      Real.rpow_le_rpow_of_exponent_le hr1 (by linarith)
    have e4 : L u ^ (1 - 2 * p) ≤ 1 := Real.rpow_le_one_of_one_le_of_nonpos hL1 (by linarith)
    have e5 : S.r u v ^ (-(5 / 2 : ℝ)) ≤ 8 * X :=
      rpow_neg_half (by linarith) (by linarith) (by norm_num) (by norm_num)
    have e6a : S.r u v ^ (-(5 / 2 : ℝ)) * R = S.r u v ^ (-(3 : ℝ)) :=
      rpow_mul_eq hr (by norm_num)
    have e6b : S.r u v ^ (-(3 : ℝ)) * S.r u v ^ (2 : ℝ) = S.r u v ^ (-(1 : ℝ)) :=
      rpow_mul_eq hr (by norm_num)
    have e6 : S.r u v ^ (-(1 : ℝ)) = S.r u v ^ (-(5 / 2 : ℝ)) * R * S.r u v ^ 2 := by
      rw [← Real.rpow_two, e6a, e6b]
    have e7 : 0 ≤ S.r u v ^ (-(1 : ℝ)) := Real.rpow_nonneg hr.le _
    have e8 : S.mu u v ≤ C * S.r u v ^ (-(1 : ℝ)) := by
      refine e2.trans ?_
      calc C * S.r u v ^ (-(1 : ℝ)) * L u ^ (1 - 2 * p) ≤ C * S.r u v ^ (-(1 : ℝ)) * 1 :=
            mul_le_mul_of_nonneg_left e4 (by positivity)
        _ = _ := by ring
    have e9 : S.th u v ^ 2 ≤ B ^ 2 * S.r u v ^ (-(1 : ℝ)) :=
      e1.trans (mul_le_mul_of_nonneg_left e3 (by positivity))
    have e10 : S.r u v ^ (-(1 : ℝ)) ≤ 8 * X * R * S.r u v ^ 2 := by
      rw [e6]
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right e5 hR0) (by positivity)
    rw [div_le_iff₀ (by positivity)]
    have e11 : 0 ≤ 40 * B ^ 2 * X * R * S.r u v ^ 2 := by positivity
    have e12 : 0 ≤ B ^ 2 + 2 * C := by positivity
    calc S.th u v ^ 2 + 2 * S.mu u v ≤ (B ^ 2 + 2 * C) * S.r u v ^ (-(1 : ℝ)) := by linarith
      _ ≤ (B ^ 2 + 2 * C) * (8 * X * R * S.r u v ^ 2) := mul_le_mul_of_nonneg_left e10 e12
      _ ≤ (B ^ 2 + 2 * C) * (8 * X * R * S.r u v ^ 2) + 40 * B ^ 2 * X * R * S.r u v ^ 2 := by
          linarith
      _ = _ := by ring

/-- Along an ingoing ray `r` decreases at most by a multiple of `L - 1`. -/
lemma r_diff (H : Setup S p us B L) {N : ℝ}
    (hnu : ∀ u v, us ≤ u → u ≤ v → -S.nu u v ≤ N * (-S.nu u u)) {u v : ℝ} (hu : us ≤ u)
    (huv : u ≤ v) : S.r us v + N ≤ S.r u v + N * L u := by
  have hrc : ContinuousOn (fun x => S.r x v) (Icc us u) := (contOn_u S.cont_r v).mono
    (fun x hx => ⟨H.one_le_u hx.1, hx.2.trans huv⟩)
  have hLc : ContinuousOn L (Icc us u) := H.L_cont.mono (fun _ hx => hx.1)
  have h2 := le_of_deriv_nonneg (F := fun x => S.r x v + N * L x)
    (F' := fun x => S.nu x v + N * (-S.nu x x)) hu (hrc.add (continuousOn_const.mul hLc))
    (fun x hx => (S.r_u x v (H.hus.trans_lt hx.1) (hx.2.trans_le huv)).add
      ((H.L_deriv x hx.1).const_mul N))
    (fun x hx => by linarith [hnu x v hx.1.le (hx.2.le.trans huv)])
  simpa only [H.L_us, mul_one] using h2

lemma dl_le (H : Setup S p us B L) (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2)
    (hdl : ∃ C0, ∀ v, us < v → |S.dl us v| ≤ C0 * (1 + S.r us v) ^ (-(5 / 2 : ℝ))) :
    ∃ C, 0 ≤ C ∧ ∀ u v, us ≤ u → u < v →
      |S.dl u v| ≤ C * L u ^ (1 / 2 : ℝ) * (S.r u v + L u) ^ (-(5 / 2 : ℝ)) := by
  obtain ⟨C0, hdl⟩ := hdl
  obtain ⟨N, hN, hnu⟩ := H.nu_le
  obtain ⟨K, hK, hsrc⟩ := H.dl_src
  have hN0 : 0 ≤ N := by linarith
  refine ⟨|C0| + 2 * K * N ^ (1 / 2 : ℝ), by positivity, fun u v hu huv => ?_⟩
  have hu1 := H.one_le_u hu
  have hr := S.r_pos hu1 huv
  have hL := H.L_pos hu
  have hL1 := H.L_ge hu
  set X := (S.r u v + L u) ^ (-(5 / 2 : ℝ)) with hX
  have hX0 : 0 ≤ X := Real.rpow_nonneg (by linarith) _
  -- `r + L` is larger at earlier times
  have hXx : ∀ x, us ≤ x → x ≤ u → (S.r x v + L x) ^ (-(5 / 2 : ℝ)) ≤ X := fun x hx hxu =>
    Real.rpow_le_rpow_of_nonpos (by linarith) (H.rL_anti hx hxu huv.le) (by norm_num)
  -- comparison along the ray
  have hrpos : ∀ x, us ≤ x → x ≤ u → 0 < S.r x v := fun x hx hxu =>
    S.r_pos (H.one_le_u hx) (hxu.trans_lt huv)
  have hrc : ContinuousOn (fun x => S.r x v) (Icc us u) := (contOn_u S.cont_r v).mono
    (fun x hx => ⟨H.one_le_u hx.1, hx.2.trans huv.le⟩)
  have hFc : ContinuousOn (fun x => S.dl x v) (Icc us u) := (contOn_u S.cont_dl v).mono
    (fun x hx => ⟨H.one_le_u hx.1, hx.2.trans huv.le⟩)
  have hGc : ContinuousOn (fun x => -(2 * K * X) * S.r x v ^ (1 / 2 : ℝ)) (Icc us u) :=
    continuousOn_const.mul (hrc.rpow_const (fun x hx => Or.inr (by norm_num)))
  have hGd : ∀ x ∈ Ioo us u, HasDerivAt (fun x => -(2 * K * X) * S.r x v ^ (1 / 2 : ℝ))
      (K * X * (-S.nu x v) * S.r x v ^ (-(1 / 2 : ℝ))) x := by
    intro x hx
    refine (((S.r_u x v (H.hus.trans_lt hx.1) (hx.2.trans huv)).rpow_const
      (Or.inl (hrpos x hx.1.le hx.2.le).ne')).const_mul (-(2 * K * X))).congr_deriv ?_
    have : (1 / 2 : ℝ) - 1 = -(1 / 2) := by norm_num
    rw [this]; ring
  have h1 := abs_sub_le_of_deriv_le hu hFc hGc
    (fun x hx => S.dl_u x v (H.hus.trans_lt hx.1) (hx.2.trans huv)) hGd
    (fun x hx => by
      have hx1 := H.one_le_u hx.1.le
      have hxv := hx.2.trans huv
      have hrx := hrpos x hx.1.le hx.2.le
      have hl := S.lam_pos x v hx1 hxv.le
      have hl2 := hlam x v hx1 hxv.le
      have hn := S.nu_neg x v hx1 hxv.le
      have hf := H.f_ge x v hx.1.le hxv
      have hf0 : 0 < S.f x v := by linarith
      have hm := S.mu_nonneg hx1 hxv.le
      have hR0 : 0 ≤ S.r x v ^ (-(1 / 2 : ℝ)) := Real.rpow_nonneg hrx.le _
      have e1 := (hsrc x v hx.1.le hxv).trans
        (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hXx x hx.1.le hx.2.le) hK) hR0)
      have e2 : |S.th x v ^ 2 - 2 * S.mu x v| ≤ S.th x v ^ 2 + 2 * S.mu x v := by
        rw [abs_le]; constructor <;> nlinarith [sq_nonneg (S.th x v)]
      have e3 : S.lam x v / S.f x v ≤ 1 := by
        rw [div_le_one hf0]; linarith
      have e4 : 0 ≤ (S.th x v ^ 2 + 2 * S.mu x v) / S.r x v ^ 2 := by positivity
      have e5 : 0 < -S.nu x v := by linarith
      change |S.lam x v * S.nu x v / (S.r x v ^ 2 * S.f x v) *
        (S.th x v ^ 2 - 2 * S.mu x v)| ≤ _
      have e6 : |S.lam x v * S.nu x v / (S.r x v ^ 2 * S.f x v)| =
          S.lam x v / S.f x v * (-S.nu x v) / S.r x v ^ 2 := by
        rw [abs_div, abs_mul, abs_of_pos hl, abs_of_neg hn, abs_of_pos (by positivity)]
        field_simp
      rw [abs_mul, e6]
      calc S.lam x v / S.f x v * (-S.nu x v) / S.r x v ^ 2 * |S.th x v ^ 2 - 2 * S.mu x v|
          ≤ S.lam x v / S.f x v * (-S.nu x v) / S.r x v ^ 2 *
            (S.th x v ^ 2 + 2 * S.mu x v) := mul_le_mul_of_nonneg_left e2 (by positivity)
        _ = S.lam x v / S.f x v *
            ((-S.nu x v) * ((S.th x v ^ 2 + 2 * S.mu x v) / S.r x v ^ 2)) := by ring
        _ ≤ 1 * ((-S.nu x v) * ((S.th x v ^ 2 + 2 * S.mu x v) / S.r x v ^ 2)) :=
            mul_le_mul_of_nonneg_right e3 (by positivity)
        _ ≤ 1 * ((-S.nu x v) * (K * X * S.r x v ^ (-(1 / 2 : ℝ)))) := by
            have := mul_le_mul_of_nonneg_left e1 e5.le
            linarith
        _ = _ := by ring)
  -- `√r(us,v) ≤ √r(u,v) + √(N L)`
  have h2 : S.r us v ≤ S.r u v + N * L u := by linarith [H.r_diff hnu hu huv.le]
  have hrs := (hrpos us le_rfl hu).le
  have h3 : S.r us v ^ (1 / 2 : ℝ) ≤ S.r u v ^ (1 / 2 : ℝ) + N ^ (1 / 2 : ℝ) * L u ^ (1 / 2 : ℝ) := by
    rw [← Real.mul_rpow hN0 hL.le]
    exact (Real.rpow_le_rpow hrs h2 (by norm_num)).trans
      (Real.rpow_add_le_add_rpow hr.le (by positivity) (by norm_num) (by norm_num))
  have h4 : |S.dl us v| ≤ |C0| * X := by
    have e1 := hXx us le_rfl hu
    rw [H.L_us, add_comm] at e1
    refine (hdl v (hu.trans_lt huv)).trans ?_
    have e2 : 0 ≤ (1 + S.r us v) ^ (-(5 / 2 : ℝ)) := Real.rpow_nonneg (by linarith) _
    exact mul_le_mul (le_abs_self _) e1 e2 (abs_nonneg _)
  have h5 : 1 ≤ L u ^ (1 / 2 : ℝ) := Real.one_le_rpow hL1 (by norm_num)
  have h6 : |C0| * X ≤ |C0| * X * L u ^ (1 / 2 : ℝ) :=
    le_mul_of_one_le_right (by positivity) h5
  have h7 : 0 ≤ 2 * K * X := by positivity
  have h8 := mul_le_mul_of_nonneg_left h3 h7
  calc |S.dl u v| = |(S.dl u v - S.dl us v) + S.dl us v| := by ring_nf
    _ ≤ |S.dl u v - S.dl us v| + |S.dl us v| := abs_add_le _ _
    _ ≤ (-(2 * K * X) * S.r u v ^ (1 / 2 : ℝ) - -(2 * K * X) * S.r us v ^ (1 / 2 : ℝ)) +
        |C0| * X * L u ^ (1 / 2 : ℝ) := add_le_add h1 (h4.trans h6)
    _ ≤ 2 * K * X * (N ^ (1 / 2 : ℝ) * L u ^ (1 / 2 : ℝ)) + |C0| * X * L u ^ (1 / 2 : ℝ) := by
        linarith
    _ = _ := by ring

end Setup
end DecayAux
end ScalarCollapse
