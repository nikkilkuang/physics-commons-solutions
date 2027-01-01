import ScalarCollapse.Defs
import ScalarCollapse.Calc

/-!
# Basic facts about a solution

Signs, monotonicity, and derivatives of the derived quantities along cones (`_v`) and along
ingoing rays (`_u`). Everything is stated off the centre, for `1 ≤ u < v` (cones) or
`1 < u < v` (rays).
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-! ### Continuity along lines -/

lemma contOn_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) {u : ℝ}
    (hu : 1 ≤ u) : ContinuousOn (fun y => F u y) (Ici u) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hy => ⟨hu, hy⟩)

lemma contOn_u {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) (v : ℝ) :
    ContinuousOn (fun x => F x v) (Icc 1 v) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn (fun _ hx => ⟨hx.1, hx.2⟩)

lemma contOn_v' {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Qo) {u : ℝ}
    (hu : 1 ≤ u) : ContinuousOn (fun y => F u y) (Ioi u) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hy => ⟨hu, hy⟩)

lemma contOn_u' {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Qo) (v : ℝ) :
    ContinuousOn (fun x => F x v) (Ico 1 v) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn (fun _ hx => ⟨hx.1, hx.2⟩)

lemma Qo_subset_Q : Qo ⊆ Q := fun _ hp => ⟨hp.1, hp.2.le⟩

namespace Sol

variable (S : Sol) {u v u' v' : ℝ}

/-! ### Signs and monotonicity -/

lemma r_lt_v (hu : 1 ≤ u) (huv : u ≤ v) (hvv : v < v') : S.r u v < S.r u v' :=
  lt_of_deriv_pos (F := fun y => S.r u y) (F' := fun y => S.lam u y) hvv
    ((contOn_v S.cont_r hu).mono (fun _ hy => huv.trans hy.1))
    (fun y hy => S.r_v u y hu (huv.trans_lt hy.1))
    (fun y hy => S.lam_pos u y hu (huv.trans hy.1.le))

lemma r_le_v (hu : 1 ≤ u) (huv : u ≤ v) (hvv : v ≤ v') : S.r u v ≤ S.r u v' := by
  rcases hvv.eq_or_lt with h | h
  · rw [h]
  · exact (S.r_lt_v hu huv h).le

lemma r_pos (hu : 1 ≤ u) (huv : u < v) : 0 < S.r u v := by
  have := S.r_lt_v hu le_rfl huv
  rwa [S.r_diag u hu] at this

lemma r_nonneg (hu : 1 ≤ u) (huv : u ≤ v) : 0 ≤ S.r u v := by
  have := S.r_le_v hu le_rfl huv
  rwa [S.r_diag u hu] at this

lemma lt_of_r_pos (huv : u ≤ v) (hu : 1 ≤ u) (h : 0 < S.r u v) : u < v := by
  rcases huv.eq_or_lt with h' | h'
  · rw [← h', S.r_diag u hu] at h; exact absurd h (lt_irrefl _)
  · exact h'

lemma f_pos' (hu : 1 ≤ u) (huv : u < v) : 0 < S.f u v := S.f_pos u v hu huv

lemma m_mono_v (hu : 1 ≤ u) (huv : u ≤ v) (hvv : v ≤ v') : S.m u v ≤ S.m u v' :=
  le_of_deriv_nonneg (F := fun y => S.m u y) hvv
    ((contOn_v S.cont_m hu).mono (fun _ hy => huv.trans hy.1))
    (fun y hy => S.m_v u y hu (huv.trans_lt hy.1))
    (fun y hy => by
      have h1 := S.f_pos u y hu (huv.trans_lt hy.1)
      have h2 := S.lam_pos u y hu (huv.trans hy.1.le)
      positivity)

lemma m_nonneg (hu : 1 ≤ u) (huv : u ≤ v) : 0 ≤ S.m u v := by
  have := S.m_mono_v hu le_rfl huv
  rwa [S.m_diag u hu] at this

lemma f_le_one (hu : 1 ≤ u) (huv : u < v) : S.f u v ≤ 1 := by
  have h1 := S.m_nonneg hu huv.le
  have h2 := S.r_pos hu huv
  have : 0 ≤ 2 * S.m u v / S.r u v := by positivity
  unfold f fOf
  linarith

lemma f_eq (u v : ℝ) : S.f u v = 1 - S.mu u v := rfl

lemma mu_nonneg (hu : 1 ≤ u) (huv : u ≤ v) : 0 ≤ S.mu u v := by
  have h1 := S.m_nonneg hu huv
  have h2 := S.r_nonneg hu huv
  unfold mu
  positivity

lemma mu_lt_one (hu : 1 ≤ u) (huv : u < v) : S.mu u v < 1 := by
  have := S.f_pos' hu huv
  rw [f_eq] at this
  linarith

lemma q_eq (u v : ℝ) : S.q u v = S.mu u v / (S.f u v * S.r u v) := rfl

lemma q_nonneg (hu : 1 ≤ u) (huv : u < v) : 0 ≤ S.q u v := by
  have h1 := S.mu_nonneg hu huv.le
  have h2 := S.r_pos hu huv
  have h3 := S.f_pos' hu huv
  rw [q_eq]
  positivity

lemma two_m_lt_r (hu : 1 ≤ u) (huv : u < v) : 2 * S.m u v < S.r u v := by
  have h1 := S.mu_lt_one hu huv
  have h2 := S.r_pos hu huv
  unfold mu at h1
  rwa [div_lt_one h2] at h1

lemma r_lt_u (hu : 1 ≤ u) (huu : u < u') (huv : u' ≤ v) : S.r u' v < S.r u v := by
  have hc : ContinuousOn (fun x => S.r x v) (Icc u u') :=
    (contOn_u S.cont_r v).mono (fun x hx => ⟨hu.trans hx.1, hx.2.trans huv⟩)
  have := lt_of_deriv_pos (F := fun x => -S.r x v) (F' := fun x => -S.nu x v) huu hc.neg
    (fun x hx => (S.r_u x v (hu.trans_lt hx.1) (hx.2.trans_le huv)).neg)
    (fun x hx => by
      have := S.nu_neg x v (hu.trans hx.1.le) (hx.2.le.trans huv)
      linarith)
  linarith

lemma r_le_u (hu : 1 ≤ u) (huu : u ≤ u') (huv : u' ≤ v) : S.r u' v ≤ S.r u v := by
  rcases huu.eq_or_lt with h | h
  · rw [h]
  · exact (S.r_lt_u hu h huv).le

lemma m_anti_u (hu : 1 ≤ u) (huu : u ≤ u') (huv : u' ≤ v) : S.m u' v ≤ S.m u v :=
  le_of_deriv_nonpos (F := fun x => S.m x v) huu
    ((contOn_u S.cont_m v).mono (fun x hx => ⟨hu.trans hx.1, hx.2.trans huv⟩))
    (fun x hx => S.m_u x v (hu.trans_lt hx.1) (hx.2.trans_le huv))
    (fun x hx => by
      have h1 := S.f_pos x v (hu.trans hx.1.le) (hx.2.trans_le huv)
      have h2 := S.nu_neg x v (hu.trans hx.1.le) (hx.2.le.trans huv)
      have h3 : 0 ≤ 1 / 2 * fOf (S.r x v) (S.m x v) * (-S.nu x v) * S.ze x v ^ 2 := by
        have : 0 < -S.nu x v := by linarith
        positivity
      nlinarith [h3])

lemma nu_anti_v (hu : 1 ≤ u) (huv : u ≤ v) (hvv : v ≤ v') : S.nu u v' ≤ S.nu u v :=
  le_of_deriv_nonpos (F := fun y => S.nu u y) hvv
    ((contOn_v S.cont_nu hu).mono (fun _ hy => huv.trans hy.1))
    (fun y hy => S.nu_v u y hu (huv.trans_lt hy.1))
    (fun y hy => by
      have h1 := S.q_nonneg hu (huv.trans_lt hy.1)
      have h2 := S.lam_pos u y hu (huv.trans hy.1.le)
      have h3 := S.nu_neg u y hu (huv.trans hy.1.le)
      exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg h1 h2.le) h3.le)

lemma lam_anti_u (hu : 1 ≤ u) (huu : u ≤ u') (huv : u' ≤ v) : S.lam u' v ≤ S.lam u v :=
  le_of_deriv_nonpos (F := fun x => S.lam x v) huu
    ((contOn_u S.cont_lam v).mono (fun x hx => ⟨hu.trans hx.1, hx.2.trans huv⟩))
    (fun x hx => S.lam_u x v (hu.trans_lt hx.1) (hx.2.trans_le huv))
    (fun x hx => by
      have h1 := S.q_nonneg (hu.trans hx.1.le) (hx.2.trans_le huv)
      have h2 := S.lam_pos x v (hu.trans hx.1.le) (hx.2.le.trans huv)
      have h3 := S.nu_neg x v (hu.trans hx.1.le) (hx.2.le.trans huv)
      exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg h1 h2.le) h3.le)

lemma ga_pos (hu : 1 ≤ u) (huv : u < v) : 0 < S.ga u v :=
  div_pos (by linarith [S.nu_neg u v hu huv.le]) (S.f_pos' hu huv)

lemma neg_nu_eq (hu : 1 ≤ u) (huv : u < v) : -S.nu u v = S.f u v * S.ga u v := by
  have := (S.f_pos' hu huv).ne'
  unfold ga
  field_simp

lemma neg_nu_le_ga (hu : 1 ≤ u) (huv : u < v) : -S.nu u v ≤ S.ga u v := by
  rw [S.neg_nu_eq hu huv]
  have h1 := S.f_le_one hu huv
  have h2 := S.ga_pos hu huv
  nlinarith

lemma Z_nonneg (hu : 1 ≤ u) (huv : u ≤ v) : 0 ≤ S.Z u v :=
  mul_nonneg (S.r_nonneg hu huv) (abs_nonneg _)

/-! ### Derivatives along the cones -/

lemma al_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.al u y) (S.lam u v * S.da u v) v := by
  refine ((S.phi_v u v hu huv).add (S.th_v u v hu huv)).congr_deriv ?_
  ring

lemma be_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.be u y) (-(S.lam u v * S.q u v * S.ze u v)) v := by
  refine ((S.phi_v u v hu huv).add (S.ze_v u v hu huv)).congr_deriv ?_
  unfold q
  ring

lemma f_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.f u y)
      (S.lam u v / S.r u v * (S.mu u v - S.f u v * S.th u v ^ 2)) v := by
  have hr := (S.r_pos hu huv).ne'
  refine ((((S.m_v u v hu huv).const_mul 2).div (S.r_v u v hu huv) hr).const_sub 1).congr_deriv ?_
  unfold mu f
  field_simp
  ring

lemma ga_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.ga u y) (S.ga u v * (S.lam u v * S.th u v ^ 2 / S.r u v)) v := by
  have hr := (S.r_pos hu huv).ne'
  have hf := (S.f_pos' hu huv).ne'
  refine ((S.nu_v u v hu huv).neg.div (S.f_v hu huv) hf).congr_deriv ?_
  change (-(S.q u v * S.lam u v * S.nu u v) * S.f u v - -S.nu u v * _) / S.f u v ^ 2 = _
  rw [q_eq]
  unfold ga
  field_simp
  ring

lemma log_ga_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => Real.log (S.ga u y)) (S.lam u v * S.th u v ^ 2 / S.r u v) v := by
  have h := (S.ga_pos hu huv).ne'
  refine ((S.ga_v hu huv).log h).congr_deriv ?_
  field_simp

lemma log_r_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => Real.log (S.r u y)) (S.lam u v / S.r u v) v :=
  (S.r_v u v hu huv).log (S.r_pos hu huv).ne'

/-- `r θ` has the derivative `λ (r α')`. -/
lemma rth_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.r u y * S.th u y) (S.lam u v * (S.r u v * S.da u v)) v := by
  have hr := (S.r_pos hu huv).ne'
  refine ((S.r_v u v hu huv).mul (S.th_v u v hu huv)).congr_deriv ?_
  field_simp
  ring

/-- `r (φ - c)` has the derivative `λ (α - c)`. -/
lemma rphi_v (c : ℝ) (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.r u y * (S.phi u y - c)) (S.lam u v * (S.al u v - c)) v := by
  have hr := (S.r_pos hu huv).ne'
  refine ((S.r_v u v hu huv).mul ((S.phi_v u v hu huv).sub_const c)).congr_deriv ?_
  unfold al
  field_simp
  ring

/-- `r (-ν)` has the derivative `λ γ`. -/
lemma rnu_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.r u y * (-S.nu u y)) (S.lam u v * S.ga u v) v := by
  have hr := (S.r_pos hu huv).ne'
  have hf := (S.f_pos' hu huv).ne'
  refine ((S.r_v u v hu huv).mul (S.nu_v u v hu huv).neg).congr_deriv ?_
  change S.lam u v * -S.nu u v + S.r u v * -(S.q u v * S.lam u v * S.nu u v) = _
  rw [q_eq]
  unfold ga
  have hmu : S.mu u v = 1 - S.f u v := by rw [f_eq]; ring
  rw [hmu]
  field_simp
  ring

/-- `ν ζ` has the derivative `-(ν/r) λ θ`. -/
lemma nuze_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.nu u y * S.ze u y) (-(S.nu u v / S.r u v) * S.lam u v * S.th u v) v := by
  refine ((S.nu_v u v hu huv).mul (S.ze_v u v hu huv)).congr_deriv ?_
  ring

lemma ga_mono_v (hu : 1 ≤ u) (huv : u < v) (hvv : v ≤ v') : S.ga u v ≤ S.ga u v' := by
  have hc : ContinuousOn (fun y => S.ga u y) (Icc v v') := fun y hy =>
    (S.ga_v hu (huv.trans_le hy.1)).continuousAt.continuousWithinAt
  refine le_of_deriv_nonneg (F := fun y => S.ga u y) hvv hc
    (fun y hy => S.ga_v hu (huv.trans hy.1)) (fun y hy => ?_)
  have h1 := S.ga_pos hu (huv.trans hy.1)
  have h2 := S.lam_pos u y hu (huv.trans hy.1).le
  have h3 := S.r_pos hu (huv.trans hy.1)
  positivity

/-! ### Derivatives along the ingoing rays -/

lemma al_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.al x v) (-S.nu u v * S.q u v * S.th u v) u := by
  refine ((S.phi_u u v hu huv).add (S.th_u u v hu huv)).congr_deriv ?_
  unfold q
  ring

lemma be_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.be x v) (S.nu u v * S.db u v) u := by
  refine ((S.phi_u u v hu huv).add (S.ze_u u v hu huv)).congr_deriv ?_
  ring

lemma f_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.f x v)
      (S.nu u v / S.r u v * (S.mu u v - S.f u v * S.ze u v ^ 2)) u := by
  have hr := (S.r_pos hu.le huv).ne'
  refine ((((S.m_u u v hu huv).const_mul 2).div (S.r_u u v hu huv) hr).const_sub 1).congr_deriv ?_
  unfold mu f
  field_simp
  ring

lemma sqrt_r_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => √(S.r x v)) (S.nu u v / (2 * √(S.r u v))) u :=
  (S.r_u u v hu huv).sqrt (S.r_pos hu.le huv).ne'

lemma log_lam_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => Real.log (S.lam x v)) (S.q u v * S.nu u v) u := by
  have h := (S.lam_pos u v hu.le huv.le).ne'
  refine ((S.lam_u u v hu huv).log h).congr_deriv ?_
  unfold q
  field_simp

/-- (E5): `∂_u (r α') = (-ν/r) (-(1 - 2μ/f) r α' + S)`. -/
lemma rda_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.r x v * S.da x v)
      ((-S.nu u v / S.r u v) *
        (-(1 - 2 * S.mu u v / S.f u v) * (S.r u v * S.da u v) + S.Src u v)) u := by
  have hr := (S.r_pos hu.le huv).ne'
  have hf := (S.f_pos' hu.le huv).ne'
  refine ((S.r_u u v hu huv).mul (S.da_u u v hu huv)).congr_deriv ?_
  change S.nu u v * S.da u v + S.r u v * (-S.nu u v * (2 * S.q u v * S.da u v +
    S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2))) = _
  rw [q_eq]
  unfold Src
  field_simp
  ring

/-- `λ θ` has the `u`-derivative `-(λ/r) ν ζ`. -/
lemma lamth_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.lam x v * S.th x v) (-(S.lam u v / S.r u v) * S.nu u v * S.ze u v) u := by
  refine ((S.lam_u u v hu huv).mul (S.th_u u v hu huv)).congr_deriv ?_
  ring

end Sol

end ScalarCollapse
