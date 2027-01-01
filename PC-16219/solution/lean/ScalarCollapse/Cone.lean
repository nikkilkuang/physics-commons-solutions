import ScalarCollapse.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-!
# The curve `{r = ρ}` and the exterior time

`S.V u ρ` is the label `v` of the point of area radius `ρ` on the cone `C_u`.
`S.tau ρ u = ∫_1^u γ(x, V x ρ) dx` is the proper time (up to a factor) along `{r = ρ}`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace Sol

variable (S : Sol) {u v u' ρ ρ' : ℝ}

/-- A point `v ≥ u` with `r u v = ρ` is the value of `V`. -/
private lemma V_eq_aux (hu : 1 ≤ u) (huv : u ≤ v) (h : S.r u v = ρ) : S.V u ρ = v := by
  unfold V
  apply le_antisymm
  · exact csInf_le ⟨u, fun y hy => hy.1⟩ ⟨huv, h.ge⟩
  · refine le_csInf ⟨v, huv, h.ge⟩ (fun y hy => ?_)
    by_contra hlt
    push Not at hlt
    have h1 := S.r_lt_v hu hy.1 hlt
    linarith [hy.2]

/-- Intermediate value theorem on the cone `C_u`. -/
private lemma exists_r_eq (hR : S.RInf) (hu : 1 ≤ u) (hρ : 0 ≤ ρ) :
    ∃ v, u ≤ v ∧ S.r u v = ρ := by
  have h1 := intermediate_value_Ici (contOn_v S.cont_r hu) (hR u hu)
  have h2 : ρ ∈ Ici (S.r u u) := by
    rw [S.r_diag u hu]
    exact hρ
  obtain ⟨v, hv, hv2⟩ := h1 h2
  exact ⟨v, hv, hv2⟩

lemma r_V (hR : S.RInf) (hu : 1 ≤ u) (hρ : 0 ≤ ρ) : S.r u (S.V u ρ) = ρ := by
  obtain ⟨v, hv, h⟩ := S.exists_r_eq hR hu hρ
  rw [S.V_eq_aux hu hv h]
  exact h

lemma le_V (hR : S.RInf) (hu : 1 ≤ u) (hρ : 0 ≤ ρ) : u ≤ S.V u ρ := by
  obtain ⟨v, hv, h⟩ := S.exists_r_eq hR hu hρ
  rw [S.V_eq_aux hu hv h]
  exact hv

lemma lt_V (hR : S.RInf) (hu : 1 ≤ u) (hρ : 0 < ρ) : u < S.V u ρ := by
  refine S.lt_of_r_pos (S.le_V hR hu hρ.le) hu ?_
  rw [S.r_V hR hu hρ.le]
  exact hρ

lemma V_eq (hR : S.RInf) (hu : 1 ≤ u) (huv : u ≤ v) (h : S.r u v = ρ) : S.V u ρ = v := by
  have hρ : 0 ≤ ρ := h ▸ S.r_nonneg hu huv
  have h1 := S.r_V hR hu hρ
  have h2 := S.le_V hR hu hρ
  rcases lt_trichotomy (S.V u ρ) v with h3 | h3 | h3
  · have := S.r_lt_v hu h2 h3
    linarith
  · exact h3
  · have := S.r_lt_v hu huv h3
    linarith

lemma le_V_iff (hR : S.RInf) (hu : 1 ≤ u) (huv : u ≤ v) (hρ : 0 ≤ ρ) :
    v ≤ S.V u ρ ↔ S.r u v ≤ ρ := by
  have h1 := S.r_V hR hu hρ
  have h2 := S.le_V hR hu hρ
  constructor
  · intro h
    have := S.r_le_v hu huv h
    linarith
  · intro h
    by_contra hlt
    push Not at hlt
    have := S.r_lt_v hu h2 hlt
    linarith

lemma V_le_iff (hR : S.RInf) (hu : 1 ≤ u) (huv : u ≤ v) (hρ : 0 ≤ ρ) :
    S.V u ρ ≤ v ↔ ρ ≤ S.r u v := by
  have h1 := S.r_V hR hu hρ
  have h2 := S.le_V hR hu hρ
  constructor
  · intro h
    have := S.r_le_v hu h2 h
    linarith
  · intro h
    by_contra hlt
    push Not at hlt
    have := S.r_lt_v hu huv hlt
    linarith

lemma V_mono (hR : S.RInf) (hu : 1 ≤ u) (hρ : 0 ≤ ρ) (h : ρ ≤ ρ') : S.V u ρ ≤ S.V u ρ' := by
  have hρ' : 0 ≤ ρ' := hρ.trans h
  rw [S.V_le_iff hR hu (S.le_V hR hu hρ') hρ, S.r_V hR hu hρ']
  exact h

lemma V_mono_u (hR : S.RInf) (hu : 1 ≤ u) (h : u ≤ u') (hρ : 0 ≤ ρ) :
    S.V u ρ ≤ S.V u' ρ := by
  have hu' : 1 ≤ u' := hu.trans h
  have h1 := S.le_V hR hu' hρ
  rw [S.V_le_iff hR hu (h.trans h1) hρ]
  have h2 := S.r_le_u hu h h1
  rwa [S.r_V hR hu' hρ] at h2

/-- Continuity of `x ↦ r x w` at a point `x₀ < w`, within `[1,∞)`. -/
private lemma contWithin_r_u {x₀ w : ℝ} (h1 : 1 ≤ x₀) (h2 : x₀ < w) :
    ContinuousWithinAt (fun x => S.r x w) (Ici 1) x₀ :=
  ((contOn_u S.cont_r w) x₀ ⟨h1, h2.le⟩).mono_of_mem_nhdsWithin
    (inter_mem_nhdsWithin (Ici 1) (Iic_mem_nhds h2))

lemma contOn_V (hR : S.RInf) (hρ : 0 < ρ) : ContinuousOn (fun x => S.V x ρ) (Ici 1) := by
  intro x₀ hx₀
  have hx1 : (1:ℝ) ≤ x₀ := hx₀
  have h0 := S.lt_V hR hx1 hρ
  have hmem : ∀ᶠ x in 𝓝[Ici 1] x₀, x ∈ Ici (1:ℝ) := self_mem_nhdsWithin
  refine tendsto_order.2 ⟨fun a ha => ?_, fun b hb => ?_⟩
  · -- lower bound
    obtain ⟨a', ha1, ha2⟩ := exists_between (max_lt ha h0)
    have ha3 : a < a' := (le_max_left _ _).trans_lt ha1
    have ha4 : x₀ < a' := (le_max_right _ _).trans_lt ha1
    have hr : S.r x₀ a' < ρ := by
      have := S.r_lt_v hx1 ha4.le ha2
      rwa [S.r_V hR hx1 hρ.le] at this
    have e1 : ∀ᶠ x in 𝓝[Ici 1] x₀, S.r x a' < ρ :=
      (S.contWithin_r_u hx1 ha4).eventually (gt_mem_nhds hr)
    have e2 : ∀ᶠ x in 𝓝[Ici 1] x₀, x < a' :=
      eventually_nhdsWithin_of_eventually_nhds (gt_mem_nhds ha4)
    filter_upwards [e1, e2, hmem] with x h1 h2 h3
    by_contra hn
    push Not at hn
    have h4 := (S.V_le_iff hR h3 h2.le hρ.le).1 (hn.trans ha3.le)
    linarith
  · -- upper bound
    have hb4 : x₀ < b := h0.trans hb
    have hr : ρ < S.r x₀ b := by
      have := S.r_lt_v hx1 h0.le hb
      rwa [S.r_V hR hx1 hρ.le] at this
    have e1 : ∀ᶠ x in 𝓝[Ici 1] x₀, ρ < S.r x b :=
      (S.contWithin_r_u hx1 hb4).eventually (lt_mem_nhds hr)
    have e2 : ∀ᶠ x in 𝓝[Ici 1] x₀, x < b :=
      eventually_nhdsWithin_of_eventually_nhds (gt_mem_nhds hb4)
    filter_upwards [e1, e2, hmem] with x h1 h2 h3
    by_contra hn
    push Not at hn
    have h4 := (S.le_V_iff hR h3 h2.le hρ.le).1 hn
    linarith

/-- Mean value theorem with an intermediate point between `a` and `b`, in any order. -/
private lemma mvt_uIcc {g g' : ℝ → ℝ} {c a b : ℝ} (hg : ∀ y, c < y → HasDerivAt g (g' y) y)
    (ha : c < a) (hb : c < b) : ∃ ξ ∈ uIcc a b, g b - g a = g' ξ * (b - a) := by
  rcases lt_trichotomy a b with h | h | h
  · obtain ⟨ξ, hξ, h1⟩ := exists_hasDerivAt_eq_slope g g' h
      (fun y hy => (hg y (ha.trans_le hy.1)).continuousAt.continuousWithinAt)
      (fun y hy => hg y (ha.trans hy.1))
    refine ⟨ξ, Icc_subset_uIcc ⟨hξ.1.le, hξ.2.le⟩, ?_⟩
    have h2 : b - a ≠ 0 := (sub_pos.2 h).ne'
    rw [h1, div_mul_cancel₀ _ h2]
  · subst h
    exact ⟨a, left_mem_uIcc, by simp⟩
  · obtain ⟨ξ, hξ, h1⟩ := exists_hasDerivAt_eq_slope g g' h
      (fun y hy => (hg y (hb.trans_le hy.1)).continuousAt.continuousWithinAt)
      (fun y hy => hg y (hb.trans hy.1))
    refine ⟨ξ, Icc_subset_uIcc' ⟨hξ.1.le, hξ.2.le⟩, ?_⟩
    have h2 : a - b ≠ 0 := (sub_pos.2 h).ne'
    have h3 : g' ξ * (a - b) = g a - g b := by rw [h1, div_mul_cancel₀ _ h2]
    linarith

/-- The increment of `F x ·` between `w u` and `w x` is `G x * (w x - w u)`, where `G` tends to the
derivative `Fv u (w u)`. -/
private lemma exists_increment {w : ℝ → ℝ} (hw : ContinuousOn w (Ici 1))
    (hlt : ∀ x, 1 ≤ x → x < w x) (hu : 1 < u) {F Fv : ℝ → ℝ → ℝ}
    (hFv : ∀ x y, 1 ≤ x → x < y → HasDerivAt (fun y => F x y) (Fv x y) y)
    (hFvc : ContinuousOn (fun p : ℝ × ℝ => Fv p.1 p.2) Qo) :
    ∃ G : ℝ → ℝ, Tendsto G (𝓝 u) (𝓝 (Fv u (w u))) ∧
      ∀ᶠ x in 𝓝 u, F x (w x) - F x (w u) = G x * (w x - w u) := by
  have h0 : ∀ x, ∃ ξ, 1 ≤ x → x < w u →
      ξ ∈ uIcc (w u) (w x) ∧ F x (w x) - F x (w u) = Fv x ξ * (w x - w u) := by
    intro x
    by_cases hx : 1 ≤ x ∧ x < w u
    · obtain ⟨ξ, h1, h2⟩ := mvt_uIcc (g := fun y => F x y) (g' := fun y => Fv x y)
        (fun y hy => hFv x y hx.1 hy) hx.2 (hlt x hx.1)
      exact ⟨ξ, fun _ _ => ⟨h1, h2⟩⟩
    · exact ⟨0, fun h1 h2 => absurd ⟨h1, h2⟩ hx⟩
  choose ξ hξ using h0
  have e1 : ∀ᶠ x in 𝓝 u, 1 ≤ x := (lt_mem_nhds hu).mono (fun x hx => le_of_lt hx)
  have e2 : ∀ᶠ x in 𝓝 u, x < w u := gt_mem_nhds (hlt u hu.le)
  have hwu : Tendsto w (𝓝 u) (𝓝 (w u)) := hw.continuousAt (Ici_mem_nhds hu)
  have hξlim : Tendsto ξ (𝓝 u) (𝓝 (w u)) := by
    rw [tendsto_iff_dist_tendsto_zero] at hwu ⊢
    refine squeeze_zero' (Eventually.of_forall (fun x => dist_nonneg)) ?_ hwu
    filter_upwards [e1, e2] with x h1 h2
    have h3 := abs_sub_left_of_mem_uIcc (hξ x h1 h2).1
    rwa [Real.dist_eq, Real.dist_eq]
  refine ⟨fun x => Fv x (ξ x), ?_, ?_⟩
  · have h1 : Tendsto (fun x => ((x, ξ x) : ℝ × ℝ)) (𝓝 u) (𝓝[Qo] (u, w u)) := by
      refine tendsto_nhdsWithin_iff.2 ⟨tendsto_id.prodMk_nhds hξlim, ?_⟩
      filter_upwards [e1, e2] with x h1 h2
      have h3 := (hξ x h1 h2).1
      exact ⟨h1, (lt_min h2 (hlt x h1)).trans_le h3.1⟩
    have h2 : ContinuousWithinAt (fun p : ℝ × ℝ => Fv p.1 p.2) Qo (u, w u) :=
      hFvc (u, w u) ⟨hu.le, hlt u hu.le⟩
    exact Tendsto.comp (g := fun p : ℝ × ℝ => Fv p.1 p.2) h2 h1
  · filter_upwards [e1, e2] with x h1 h2
    exact (hξ x h1 h2).2

lemma V_deriv (hR : S.RInf) (hρ : 0 < ρ) (hu : 1 < u) :
    HasDerivAt (fun x => S.V x ρ) (-S.nu u (S.V u ρ) / S.lam u (S.V u ρ)) u := by
  have h0 := S.lt_V hR hu.le hρ
  obtain ⟨G, hG, hG2⟩ := exists_increment (w := fun x => S.V x ρ) (S.contOn_V hR hρ)
    (fun x hx => S.lt_V hR hx hρ) hu (F := S.r) (Fv := S.lam) S.r_v
    (S.cont_lam.mono Qo_subset_Q)
  have hlam : S.lam u (S.V u ρ) ≠ 0 := (S.lam_pos u _ hu.le h0.le).ne'
  have hs := (S.r_u u (S.V u ρ) hu h0).tendsto_slope
  rw [hasDerivAt_iff_tendsto_slope]
  have hlim : Tendsto (fun x => -slope (fun x => S.r x (S.V u ρ)) u x / G x) (𝓝[≠] u)
      (𝓝 (-S.nu u (S.V u ρ) / S.lam u (S.V u ρ))) :=
    hs.neg.div (hG.mono_left nhdsWithin_le_nhds) hlam
  refine hlim.congr' ?_
  have e1 : ∀ᶠ x in 𝓝 u, 1 ≤ x := (lt_mem_nhds hu).mono (fun x hx => le_of_lt hx)
  have e3 : ∀ᶠ x in 𝓝 u, G x ≠ 0 := hG.eventually_ne hlam
  filter_upwards [nhdsWithin_le_nhds hG2, nhdsWithin_le_nhds e1, nhdsWithin_le_nhds e3,
    self_mem_nhdsWithin] with x h1 h2 h3 h4
  have h5 : x - u ≠ 0 := sub_ne_zero.2 h4
  rw [S.r_V hR h2 hρ.le] at h1
  have h6 := S.r_V hR hu.le hρ.le
  rw [slope_def_field, slope_def_field, h6]
  rw [div_eq_div_iff h3 h5]
  field_simp
  linarith

/-- Continuity of a function along the curve `{r = ρ}`. -/
lemma contOn_comp_V (hR : S.RInf) (hρ : 0 < ρ) {F : ℝ → ℝ → ℝ}
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Qo) :
    ContinuousOn (fun x => F x (S.V x ρ)) (Ici 1) := by
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2)
    (f := fun x : ℝ => ((x, S.V x ρ) : ℝ × ℝ)) hF
    (continuousOn_id.prodMk (S.contOn_V hR hρ)) (fun x hx => ⟨hx, S.lt_V hR hx hρ⟩)

/-- Derivative of a function along the curve `{r = ρ}`. -/
lemma comp_V_deriv (hR : S.RInf) (hρ : 0 < ρ) (hu : 1 < u) {F Fv : ℝ → ℝ → ℝ} {Fu0 : ℝ}
    (hFu : HasDerivAt (fun x => F x (S.V u ρ)) Fu0 u)
    (hFv : ∀ x y, 1 ≤ x → x < y → HasDerivAt (fun y => F x y) (Fv x y) y)
    (hFvc : ContinuousOn (fun p : ℝ × ℝ => Fv p.1 p.2) Qo) :
    HasDerivAt (fun x => F x (S.V x ρ))
      (Fu0 + Fv u (S.V u ρ) * (-S.nu u (S.V u ρ) / S.lam u (S.V u ρ))) u := by
  obtain ⟨G, hG, hG2⟩ := exists_increment (w := fun x => S.V x ρ) (S.contOn_V hR hρ)
    (fun x hx => S.lt_V hR hx hρ) hu hFv hFvc
  have hs := hFu.tendsto_slope
  have hV := (S.V_deriv hR hρ hu).tendsto_slope
  rw [hasDerivAt_iff_tendsto_slope]
  have hlim := hs.add ((hG.mono_left nhdsWithin_le_nhds).mul hV)
  refine hlim.congr' ?_
  filter_upwards [nhdsWithin_le_nhds hG2] with x h1
  rw [slope_def_field, slope_def_field, slope_def_field]
  rw [← mul_div_assoc, ← h1, ← add_div]
  congr 1
  ring

/-- `f` is continuous off the centre. -/
private lemma cont_f : ContinuousOn (fun p : ℝ × ℝ => S.f p.1 p.2) Qo := by
  have h1 : ContinuousOn (fun p : ℝ × ℝ => 2 * S.m p.1 p.2 / S.r p.1 p.2) Qo :=
    (continuousOn_const.mul (S.cont_m.mono Qo_subset_Q)).div (S.cont_r.mono Qo_subset_Q)
      (fun p hp => (S.r_pos hp.1 hp.2).ne')
  exact continuousOn_const.sub h1

lemma m_V_deriv (hR : S.RInf) (hρ : 0 < ρ) (hu : 1 < u) :
    HasDerivAt (fun x => S.m x (S.V x ρ))
      (1 / 2 * S.f u (S.V u ρ) * (-S.nu u (S.V u ρ)) *
        (S.th u (S.V u ρ) ^ 2 - S.ze u (S.V u ρ) ^ 2)) u := by
  have h0 := S.lt_V hR hu.le hρ
  have hlam : S.lam u (S.V u ρ) ≠ 0 := (S.lam_pos u _ hu.le h0.le).ne'
  have hc : ContinuousOn (fun p : ℝ × ℝ =>
      1 / 2 * S.f p.1 p.2 * S.lam p.1 p.2 * S.th p.1 p.2 ^ 2) Qo :=
    ((continuousOn_const.mul S.cont_f).mul (S.cont_lam.mono Qo_subset_Q)).mul
      ((S.cont_th.mono Qo_subset_Q).pow 2)
  refine (S.comp_V_deriv hR hρ hu (F := S.m)
    (Fv := fun x y => 1 / 2 * S.f x y * S.lam x y * S.th x y ^ 2)
    (S.m_u u (S.V u ρ) hu h0) S.m_v hc).congr_deriv ?_
  change 1 / 2 * S.f u (S.V u ρ) * S.nu u (S.V u ρ) * S.ze u (S.V u ρ) ^ 2 + _ = _
  field_simp
  ring

lemma phi_V_deriv (hR : S.RInf) (hρ : 0 < ρ) (hu : 1 < u) :
    HasDerivAt (fun x => S.phi x (S.V x ρ))
      (-S.nu u (S.V u ρ) / ρ * (S.th u (S.V u ρ) - S.ze u (S.V u ρ))) u := by
  have h0 := S.lt_V hR hu.le hρ
  have hlam : S.lam u (S.V u ρ) ≠ 0 := (S.lam_pos u _ hu.le h0.le).ne'
  have hc : ContinuousOn (fun p : ℝ × ℝ =>
      S.lam p.1 p.2 * S.th p.1 p.2 / S.r p.1 p.2) Qo :=
    ((S.cont_lam.mono Qo_subset_Q).mul (S.cont_th.mono Qo_subset_Q)).div
      (S.cont_r.mono Qo_subset_Q) (fun p hp => (S.r_pos hp.1 hp.2).ne')
  refine (S.comp_V_deriv hR hρ hu (F := S.phi)
    (Fv := fun x y => S.lam x y * S.th x y / S.r x y)
    (S.phi_u u (S.V u ρ) hu h0) S.phi_v hc).congr_deriv ?_
  have hρ' : ρ ≠ 0 := hρ.ne'
  rw [S.r_V hR hu.le hρ.le]
  field_simp
  ring

/-- `γ` is continuous off the centre. -/
lemma cont_ga : ContinuousOn (fun p : ℝ × ℝ => S.ga p.1 p.2) Qo := by
  exact ((S.cont_nu.mono Qo_subset_Q).neg).div S.cont_f
    (fun p hp => (S.f_pos' hp.1 hp.2).ne')

/-- The integrand of `tau` is interval integrable. -/
private lemma tau_intervalIntegrable (hR : S.RInf) (hρ : 0 < ρ) (hu : 1 ≤ u) :
    IntervalIntegrable (fun x => S.ga x (S.V x ρ)) MeasureTheory.volume 1 u := by
  have h1 : ContinuousOn (fun x => S.ga x (S.V x ρ)) (Icc 1 u) :=
    (S.contOn_comp_V hR hρ S.cont_ga).mono (fun x hx => hx.1)
  exact h1.intervalIntegrable_of_Icc hu

lemma contOn_tau (hR : S.RInf) (hρ : 0 < ρ) : ContinuousOn (S.tau ρ) (Ici 1) := by
  intro x hx
  have hx1 : (1:ℝ) ≤ x := hx
  have hx2 : (1:ℝ) ≤ x + 1 := by linarith
  have h1 := intervalIntegral.continuousOn_primitive_interval'
    (S.tau_intervalIntegrable hR hρ hx2) (a := 1) left_mem_uIcc
  rw [uIcc_of_le hx2] at h1
  exact (h1 x ⟨hx1, by linarith⟩).mono_of_mem_nhdsWithin
    (inter_mem_nhdsWithin (Ici 1) (Iic_mem_nhds (by linarith)))

lemma tau_deriv (hR : S.RInf) (hρ : 0 < ρ) (hu : 1 < u) :
    HasDerivAt (S.tau ρ) (S.ga u (S.V u ρ)) u := by
  have hc := S.contOn_comp_V hR hρ S.cont_ga
  exact intervalIntegral.integral_hasDerivAt_right (S.tau_intervalIntegrable hR hρ hu.le)
    ((hc.mono Ioi_subset_Ici_self).stronglyMeasurableAtFilter isOpen_Ioi u hu)
    (hc.continuousAt (Ici_mem_nhds hu))

lemma tau_lt (hR : S.RInf) (hρ : 0 < ρ) (hu : 1 ≤ u) (h : u < u') :
    S.tau ρ u < S.tau ρ u' := by
  exact lt_of_deriv_pos (F := S.tau ρ) (F' := fun x => S.ga x (S.V x ρ)) h
    ((S.contOn_tau hR hρ).mono (fun x hx => hu.trans hx.1))
    (fun x hx => S.tau_deriv hR hρ (hu.trans_lt hx.1))
    (fun x hx => S.ga_pos (hu.trans hx.1.le) (S.lt_V hR (hu.trans hx.1.le) hρ))

lemma tau_le (hR : S.RInf) (hρ : 0 < ρ) (hu : 1 ≤ u) (h : u ≤ u') :
    S.tau ρ u ≤ S.tau ρ u' := by
  rcases h.eq_or_lt with h' | h'
  · rw [h']
  · exact (S.tau_lt hR hρ hu h').le

/-- Intermediate values of the exterior time. -/
lemma exists_tau_eq (hR : S.RInf) (hρ : 0 < ρ) (hu : 1 ≤ u) (h : u ≤ u') {T : ℝ}
    (h1 : S.tau ρ u ≤ T) (h2 : T ≤ S.tau ρ u') : ∃ x ∈ Icc u u', S.tau ρ x = T := by
  exact intermediate_value_Icc h
    ((S.contOn_tau hR hρ).mono (fun x hx => hu.trans hx.1)) ⟨h1, h2⟩

end Sol
end ScalarCollapse
