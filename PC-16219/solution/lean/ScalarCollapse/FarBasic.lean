import ScalarCollapse.Far
import ScalarCollapse.Calc

/-!
# Basic facts about the far region

The counterpart of `Basic.lean` for `Far a`: signs, monotonicity, and derivatives of the derived
quantities. Hypotheses: `hv : a ≤ v`, `hu : -v ≤ u` (or `-v < u` for derivatives), `huv : u < v`.
The mass is nonnegative because it vanishes on the centre and is nonincreasing in `u`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace Far

variable {a : ℝ}

/-! ### Continuity along lines -/

lemma mem_Fa_v {u v y : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) (hy : v ≤ y) :
    ((u, y) : ℝ × ℝ) ∈ Fa a :=
  ⟨hv.trans hy, by show -y ≤ u; linarith, huv.trans hy⟩

lemma mem_Fo_v {u v y : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) (hy : v ≤ y) :
    ((u, y) : ℝ × ℝ) ∈ Fo a :=
  ⟨hv.trans hy, by show -y ≤ u; linarith, huv.trans_le hy⟩

lemma contOn_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Fa a)) {u v : ℝ}
    (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) : ContinuousOn (fun y => F u y) (Ici v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hy => mem_Fa_v hv hu huv hy)

lemma contOn_u {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Fa a)) {v : ℝ}
    (hv : a ≤ v) : ContinuousOn (fun x => F x v) (Icc (-v) v) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn (fun _ hx => ⟨hv, hx.1, hx.2⟩)

lemma contOn_v' {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Fo a)) {u v : ℝ}
    (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : ContinuousOn (fun y => F u y) (Ici v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hy => mem_Fo_v hv hu huv hy)

lemma contOn_u' {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Fo a)) {v : ℝ}
    (hv : a ≤ v) : ContinuousOn (fun x => F x v) (Ico (-v) v) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn (fun _ hx => ⟨hv, hx.1, hx.2⟩)

lemma Fo_subset_Fa : Fo a ⊆ Fa a := fun _ hp => ⟨hp.1, hp.2.1, hp.2.2.le⟩

variable (T : Far a) {u v u' v' : ℝ}

/-! ### Signs and monotonicity -/

lemma r_lt_u (hv : a ≤ v) (hu : -v ≤ u) (huu : u < u') (huv : u' ≤ v) : T.r u' v < T.r u v := by
  have hc : ContinuousOn (fun x => T.r x v) (Icc u u') :=
    (contOn_u T.cont_r hv).mono (fun x hx => ⟨hu.trans hx.1, hx.2.trans huv⟩)
  have := lt_of_deriv_pos (F := fun x => -T.r x v) (F' := fun x => -T.nu x v) huu hc.neg
    (fun x hx => (T.r_u x v hv (hu.trans_lt hx.1) (hx.2.trans_le huv)).neg)
    (fun x hx => by
      have := T.nu_neg x v hv (hu.trans hx.1.le) (hx.2.le.trans huv)
      linarith)
  linarith

lemma r_le_u (hv : a ≤ v) (hu : -v ≤ u) (huu : u ≤ u') (huv : u' ≤ v) : T.r u' v ≤ T.r u v := by
  rcases huu.eq_or_lt with h | h
  · rw [h]
  · exact (T.r_lt_u hv hu h huv).le

lemma r_pos (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : 0 < T.r u v := by
  have := T.r_lt_u hv hu huv le_rfl
  rwa [T.r_diag v hv] at this

lemma r_nonneg (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) : 0 ≤ T.r u v := by
  have := T.r_le_u hv hu huv le_rfl
  rwa [T.r_diag v hv] at this

lemma lt_of_r_pos (hv : a ≤ v) (huv : u ≤ v) (h : 0 < T.r u v) : u < v := by
  rcases huv.eq_or_lt with h' | h'
  · rw [h', T.r_diag v hv] at h; exact absurd h (lt_irrefl _)
  · exact h'

lemma r_lt_v (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) (hvv : v < v') : T.r u v < T.r u v' :=
  lt_of_deriv_pos (F := fun y => T.r u y) (F' := fun y => T.lam u y) hvv
    ((contOn_v T.cont_r hv hu huv).mono (fun _ hy => hy.1))
    (fun y hy => T.r_v u y (hv.trans hy.1.le) (by linarith [hy.1]) (huv.trans_lt hy.1))
    (fun y hy => T.lam_pos u y (hv.trans hy.1.le) (by linarith [hy.1]) (huv.trans hy.1.le))

lemma r_le_v (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) (hvv : v ≤ v') : T.r u v ≤ T.r u v' := by
  rcases hvv.eq_or_lt with h | h
  · rw [h]
  · exact (T.r_lt_v hv hu huv h).le

lemma f_pos' (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : 0 < T.f u v := T.f_pos u v hv hu huv

lemma m_anti_u (hv : a ≤ v) (hu : -v ≤ u) (huu : u ≤ u') (huv : u' ≤ v) : T.m u' v ≤ T.m u v :=
  le_of_deriv_nonpos (F := fun x => T.m x v) huu
    ((contOn_u T.cont_m hv).mono (fun x hx => ⟨hu.trans hx.1, hx.2.trans huv⟩))
    (fun x hx => T.m_u x v hv (hu.trans_lt hx.1) (hx.2.trans_le huv))
    (fun x hx => by
      have h1 := T.f_pos x v hv (hu.trans hx.1.le) (hx.2.trans_le huv)
      have h2 := T.nu_neg x v hv (hu.trans hx.1.le) (hx.2.le.trans huv)
      have h3 : 0 ≤ 1 / 2 * fOf (T.r x v) (T.m x v) * (-T.nu x v) * T.ze x v ^ 2 := by
        have : 0 < -T.nu x v := by linarith
        positivity
      nlinarith [h3])

lemma m_nonneg (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) : 0 ≤ T.m u v := by
  have := T.m_anti_u hv hu huv le_rfl
  rwa [T.m_diag v hv] at this

lemma m_mono_v (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) (hvv : v ≤ v') : T.m u v ≤ T.m u v' :=
  le_of_deriv_nonneg (F := fun y => T.m u y) hvv
    ((contOn_v T.cont_m hv hu huv).mono (fun _ hy => hy.1))
    (fun y hy => T.m_v u y (hv.trans hy.1.le) (by linarith [hy.1]) (huv.trans_lt hy.1))
    (fun y hy => by
      have h1 := T.f_pos u y (hv.trans hy.1.le) (by linarith [hy.1]) (huv.trans_lt hy.1)
      have h2 := T.lam_pos u y (hv.trans hy.1.le) (by linarith [hy.1]) (huv.trans hy.1.le)
      positivity)

lemma f_le_one (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : T.f u v ≤ 1 := by
  have h1 := T.m_nonneg hv hu huv.le
  have h2 := T.r_pos hv hu huv
  have : 0 ≤ 2 * T.m u v / T.r u v := by positivity
  unfold f fOf
  linarith

lemma f_eq (u v : ℝ) : T.f u v = 1 - T.mu u v := rfl

lemma mu_nonneg (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) : 0 ≤ T.mu u v := by
  have h1 := T.m_nonneg hv hu huv
  have h2 := T.r_nonneg hv hu huv
  unfold mu
  positivity

lemma mu_lt_one (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : T.mu u v < 1 := by
  have := T.f_pos' hv hu huv
  rw [f_eq] at this
  linarith

lemma q_eq (u v : ℝ) : T.q u v = T.mu u v / (T.f u v * T.r u v) := rfl

lemma q_nonneg (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : 0 ≤ T.q u v := by
  have h1 := T.mu_nonneg hv hu huv.le
  have h2 := T.r_pos hv hu huv
  have h3 := T.f_pos' hv hu huv
  rw [q_eq]
  positivity

/-- `q = 2m/(f r²)` -/
lemma q_eq' (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) :
    T.q u v = 2 * T.m u v / (T.f u v * T.r u v ^ 2) := by
  have h2 := (T.r_pos hv hu huv).ne'
  have h3 := (T.f_pos' hv hu huv).ne'
  rw [q_eq]
  unfold mu
  field_simp

lemma two_m_lt_r (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : 2 * T.m u v < T.r u v := by
  have h1 := T.mu_lt_one hv hu huv
  have h2 := T.r_pos hv hu huv
  unfold mu at h1
  rwa [div_lt_one h2] at h1

lemma nu_anti_v (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) (hvv : v ≤ v') : T.nu u v' ≤ T.nu u v :=
  le_of_deriv_nonpos (F := fun y => T.nu u y) hvv
    ((contOn_v T.cont_nu hv hu huv).mono (fun _ hy => hy.1))
    (fun y hy => T.nu_v u y (hv.trans hy.1.le) (by linarith [hy.1]) (huv.trans_lt hy.1))
    (fun y hy => by
      have h0 : -y ≤ u := by linarith [hy.1]
      have h1 := T.q_nonneg (hv.trans hy.1.le) h0 (huv.trans_lt hy.1)
      have h2 := T.lam_pos u y (hv.trans hy.1.le) h0 (huv.trans hy.1.le)
      have h3 := T.nu_neg u y (hv.trans hy.1.le) h0 (huv.trans hy.1.le)
      exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg h1 h2.le) h3.le)

lemma lam_anti_u (hv : a ≤ v) (hu : -v ≤ u) (huu : u ≤ u') (huv : u' ≤ v) :
    T.lam u' v ≤ T.lam u v :=
  le_of_deriv_nonpos (F := fun x => T.lam x v) huu
    ((contOn_u T.cont_lam hv).mono (fun x hx => ⟨hu.trans hx.1, hx.2.trans huv⟩))
    (fun x hx => T.lam_u x v hv (hu.trans_lt hx.1) (hx.2.trans_le huv))
    (fun x hx => by
      have h1 := T.q_nonneg hv (hu.trans hx.1.le) (hx.2.trans_le huv)
      have h2 := T.lam_pos x v hv (hu.trans hx.1.le) (hx.2.le.trans huv)
      have h3 := T.nu_neg x v hv (hu.trans hx.1.le) (hx.2.le.trans huv)
      exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg h1 h2.le) h3.le)

lemma ga_pos (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : 0 < T.ga u v :=
  div_pos (by linarith [T.nu_neg u v hv hu huv.le]) (T.f_pos' hv hu huv)

lemma neg_nu_eq (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : -T.nu u v = T.f u v * T.ga u v := by
  have := (T.f_pos' hv hu huv).ne'
  unfold ga
  field_simp

lemma neg_nu_le_ga (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : -T.nu u v ≤ T.ga u v := by
  rw [T.neg_nu_eq hv hu huv]
  have h1 := T.f_le_one hv hu huv
  have h2 := T.ga_pos hv hu huv
  nlinarith

lemma kap_pos (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : 0 < T.kap u v :=
  div_pos (T.lam_pos u v hv hu huv.le) (T.f_pos' hv hu huv)

lemma lam_eq (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : T.lam u v = T.f u v * T.kap u v := by
  have := (T.f_pos' hv hu huv).ne'
  unfold kap
  field_simp

lemma lam_le_kap (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) : T.lam u v ≤ T.kap u v := by
  rw [T.lam_eq hv hu huv]
  have h1 := T.f_le_one hv hu huv
  have h2 := T.kap_pos hv hu huv
  nlinarith

/-! ### Derivatives along the cones -/

lemma be_v (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun y => T.be u y) (-(T.lam u v * T.q u v * T.ze u v)) v := by
  refine ((T.phi_v u v hv hu huv).add (T.ze_v u v hv hu huv)).congr_deriv ?_
  unfold q
  ring

lemma f_v (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun y => T.f u y)
      (T.lam u v / T.r u v * (T.mu u v - T.f u v * T.th u v ^ 2)) v := by
  have hr := (T.r_pos hv hu.le huv).ne'
  refine ((((T.m_v u v hv hu huv).const_mul 2).div (T.r_v u v hv hu huv) hr).const_sub 1).congr_deriv ?_
  unfold mu f
  field_simp
  ring

lemma ga_v (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun y => T.ga u y) (T.ga u v * (T.lam u v * T.th u v ^ 2 / T.r u v)) v := by
  have hr := (T.r_pos hv hu.le huv).ne'
  have hf := (T.f_pos' hv hu.le huv).ne'
  refine ((T.nu_v u v hv hu huv).neg.div (T.f_v hv hu huv) hf).congr_deriv ?_
  change (-(T.q u v * T.lam u v * T.nu u v) * T.f u v - -T.nu u v * _) / T.f u v ^ 2 = _
  rw [q_eq]
  unfold ga
  field_simp
  ring

lemma log_ga_v (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun y => Real.log (T.ga u y)) (T.lam u v * T.th u v ^ 2 / T.r u v) v := by
  have h := (T.ga_pos hv hu.le huv).ne'
  refine ((T.ga_v hv hu huv).log h).congr_deriv ?_
  field_simp

lemma log_r_v (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun y => Real.log (T.r u y)) (T.lam u v / T.r u v) v :=
  (T.r_v u v hv hu huv).log (T.r_pos hv hu.le huv).ne'

/-- `r (-ν)` has the derivative `λ γ`. -/
lemma rnu_v (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun y => T.r u y * (-T.nu u y)) (T.lam u v * T.ga u v) v := by
  have hr := (T.r_pos hv hu.le huv).ne'
  have hf := (T.f_pos' hv hu.le huv).ne'
  refine ((T.r_v u v hv hu huv).mul (T.nu_v u v hv hu huv).neg).congr_deriv ?_
  change T.lam u v * -T.nu u v + T.r u v * -(T.q u v * T.lam u v * T.nu u v) = _
  rw [q_eq]
  unfold ga
  have hmu : T.mu u v = 1 - T.f u v := by rw [f_eq]; ring
  rw [hmu]
  field_simp
  ring

/-- `ν ζ` has the derivative `-(ν/r) λ θ`. -/
lemma nuze_v (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun y => T.nu u y * T.ze u y) (-(T.nu u v / T.r u v) * T.lam u v * T.th u v) v := by
  refine ((T.nu_v u v hv hu huv).mul (T.ze_v u v hv hu huv)).congr_deriv ?_
  ring

/-- `log (-ν)` has the derivative `q λ`. -/
lemma log_nu_v (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun y => Real.log (-T.nu u y)) (T.q u v * T.lam u v) v := by
  have h := (T.nu_neg u v hv hu.le huv.le).ne
  refine ((T.nu_v u v hv hu huv).neg.log (neg_ne_zero.2 h)).congr_deriv ?_
  change -(T.q u v * T.lam u v * T.nu u v) / -T.nu u v = _
  field_simp

lemma ga_mono_v (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) (hvv : v ≤ v') :
    T.ga u v ≤ T.ga u v' := by
  have hc : ContinuousOn (fun y => T.ga u y) (Icc v v') := by
    have h1 : ContinuousOn (fun y => T.nu u y) (Icc v v') :=
      (contOn_v T.cont_nu hv hu huv.le).mono (fun _ hy => hy.1)
    have h2 : ContinuousOn (fun y => T.r u y) (Icc v v') :=
      (contOn_v T.cont_r hv hu huv.le).mono (fun _ hy => hy.1)
    have h3 : ContinuousOn (fun y => T.m u y) (Icc v v') :=
      (contOn_v T.cont_m hv hu huv.le).mono (fun _ hy => hy.1)
    refine h1.neg.div (continuousOn_const.sub ((continuousOn_const.mul h3).div h2
      (fun y hy => ?_))) (fun y hy => ?_)
    · exact (T.r_pos (hv.trans hy.1) (by linarith [hy.1]) (huv.trans_le hy.1)).ne'
    · exact (T.f_pos' (hv.trans hy.1) (by linarith [hy.1]) (huv.trans_le hy.1)).ne'
  refine le_of_deriv_nonneg (F := fun y => T.ga u y) hvv hc
    (fun y hy => T.ga_v (hv.trans hy.1.le) (by linarith [hy.1]) (huv.trans hy.1)) (fun y hy => ?_)
  have h0 : -y ≤ u := by linarith [hy.1]
  have h1 := T.ga_pos (hv.trans hy.1.le) h0 (huv.trans hy.1)
  have h2 := T.lam_pos u y (hv.trans hy.1.le) h0 (huv.trans hy.1).le
  have h3 := T.r_pos (hv.trans hy.1.le) h0 (huv.trans hy.1)
  positivity

/-! ### Derivatives along the ingoing rays -/

lemma al_u (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun x => T.al x v) (-T.nu u v * T.q u v * T.th u v) u := by
  refine ((T.phi_u u v hv hu huv).add (T.th_u u v hv hu huv)).congr_deriv ?_
  unfold q
  ring

lemma f_u (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun x => T.f x v)
      (T.nu u v / T.r u v * (T.mu u v - T.f u v * T.ze u v ^ 2)) u := by
  have hr := (T.r_pos hv hu.le huv).ne'
  refine ((((T.m_u u v hv hu huv).const_mul 2).div (T.r_u u v hv hu huv) hr).const_sub 1).congr_deriv ?_
  unfold mu f
  field_simp
  ring

/-- `r φ` has the `u`-derivative `ν β`. -/
lemma rphi_u (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun x => T.r x v * T.phi x v) (T.nu u v * T.be u v) u := by
  have hr := (T.r_pos hv hu.le huv).ne'
  refine ((T.r_u u v hv hu huv).mul (T.phi_u u v hv hu huv)).congr_deriv ?_
  unfold be
  field_simp

lemma log_lam_u (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun x => Real.log (T.lam x v)) (T.q u v * T.nu u v) u := by
  have h := (T.lam_pos u v hv hu.le huv.le).ne'
  refine ((T.lam_u u v hv hu huv).log h).congr_deriv ?_
  unfold q
  field_simp

/-- Raychaudhuri: `∂_u κ = κ ν ζ² / r`. -/
lemma kap_u (hv : a ≤ v) (hu : -v < u) (huv : u < v) :
    HasDerivAt (fun x => T.kap x v) (T.kap u v * (T.nu u v * T.ze u v ^ 2 / T.r u v)) u := by
  have hr := (T.r_pos hv hu.le huv).ne'
  have hf := (T.f_pos' hv hu.le huv).ne'
  refine ((T.lam_u u v hv hu huv).div (T.f_u hv hu huv) hf).congr_deriv ?_
  change (T.q u v * T.lam u v * T.nu u v * T.f u v - T.lam u v * _) / T.f u v ^ 2 = _
  rw [q_eq]
  unfold kap
  field_simp
  ring

/-- `κ` is nonincreasing along the ingoing rays. -/
lemma kap_anti_u (hv : a ≤ v) (hu : -v ≤ u) (huu : u ≤ u') (huv : u' < v) :
    T.kap u' v ≤ T.kap u v := by
  have hsub : ∀ x ∈ Icc u u', x ∈ Icc (-v) v := fun x hx =>
    ⟨hu.trans hx.1, hx.2.trans huv.le⟩
  have hc : ContinuousOn (fun x => T.kap x v) (Icc u u') := by
    have h1 : ContinuousOn (fun x => T.lam x v) (Icc u u') := (contOn_u T.cont_lam hv).mono hsub
    have h2 : ContinuousOn (fun x => T.r x v) (Icc u u') := (contOn_u T.cont_r hv).mono hsub
    have h3 : ContinuousOn (fun x => T.m x v) (Icc u u') := (contOn_u T.cont_m hv).mono hsub
    refine h1.div (continuousOn_const.sub ((continuousOn_const.mul h3).div h2
      (fun x hx => ?_))) (fun x hx => ?_)
    · exact (T.r_pos hv (hu.trans hx.1) (hx.2.trans_lt huv)).ne'
    · exact (T.f_pos' hv (hu.trans hx.1) (hx.2.trans_lt huv)).ne'
  refine le_of_deriv_nonpos (F := fun x => T.kap x v) huu hc
    (fun x hx => T.kap_u hv (hu.trans_lt hx.1) (hx.2.trans huv)) (fun x hx => ?_)
  have h1 := T.kap_pos hv (hu.trans hx.1.le) (hx.2.trans huv)
  have h2 := T.nu_neg x v hv (hu.trans hx.1.le) (hx.2.trans huv).le
  have h3 := T.r_pos hv (hu.trans hx.1.le) (hx.2.trans huv)
  refine mul_nonpos_of_nonneg_of_nonpos h1.le (div_nonpos_of_nonpos_of_nonneg ?_ h3.le)
  exact mul_nonpos_of_nonpos_of_nonneg h2.le (sq_nonneg _)

end Far

end ScalarCollapse
