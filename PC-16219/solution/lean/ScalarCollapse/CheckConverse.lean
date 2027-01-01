import ScalarCollapse.Complete
import Mathlib.Analysis.Calculus.FDeriv.Extend
import ScalarCollapse.CheckSolution
import ScalarCollapse.CheckFrw3

/-!
# Check of the definitions: the converse of `toProject`

Every `C1Solution` is a `C¹` solution in the sense of the literal transcription `LukOhC1` of
Luk–Oh, Definition 2.2. So `C1Solution` contains exactly these solutions (`same_class`).
(From review 46.)
-/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse.Check
open ScalarCollapse

/-- the total derivative -/
def Lin (a b : ℝ) : ℝ × ℝ →L[ℝ] ℝ := a • ContinuousLinearMap.fst ℝ ℝ ℝ + b • ContinuousLinearMap.snd ℝ ℝ ℝ

lemma Lin_apply (a b : ℝ) (q : ℝ × ℝ) : Lin a b q = a * q.1 + b * q.2 := by simp [Lin]

/-- continuous partial derivatives on the open region give the total derivative -/
lemma hasFDerivAt_of_C1 {F Fu Fv : ℝ → ℝ → ℝ} (h : C1 F Fu Fv) {p : ℝ × ℝ} (hp : p ∈ Om) :
    HasFDerivAt (fun p : ℝ × ℝ => F p.1 p.2) (Lin (Fu p.1 p.2) (Fv p.1 p.2)) p := by
  obtain ⟨u, v⟩ := p
  rw [hasFDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  have hO : Om ∈ 𝓝 ((u, v) : ℝ × ℝ) := isOpen_Om.mem_nhds hp
  have hQ : Q ∈ 𝓝 ((u, v) : ℝ × ℝ) := mem_of_superset hO Om_sub_Q
  have c1 := (h.cont_u.continuousAt hQ).eventually (Metric.closedBall_mem_nhds _ (half_pos hε))
  have c2 := (h.cont_v.continuousAt hQ).eventually (Metric.closedBall_mem_nhds _ (half_pos hε))
  obtain ⟨δ, hδ, hball⟩ := Metric.eventually_nhds_iff_ball.1 ((c1.and c2).and hO)
  have hsq : ∀ x y, x ∈ Metric.ball u δ → y ∈ Metric.ball v δ →
      |Fu x y - Fu u v| ≤ ε / 2 ∧ |Fv x y - Fv u v| ≤ ε / 2 ∧ (x, y) ∈ Om := by
    intro x y hx hy
    have := hball (x, y) (by rw [← ball_prod_same]; exact ⟨hx, hy⟩)
    exact ⟨this.1.1, this.1.2, this.2⟩
  have hub : u ∈ Metric.ball u δ := Metric.mem_ball_self hδ
  have hvb : v ∈ Metric.ball v δ := Metric.mem_ball_self hδ
  filter_upwards [Metric.ball_mem_nhds ((u, v) : ℝ × ℝ) hδ] with q hq
  obtain ⟨x, y⟩ := q
  rw [← ball_prod_same] at hq
  have hx : x ∈ Metric.ball u δ := hq.1
  have hy : y ∈ Metric.ball v δ := hq.2
  have e1 := (convex_ball u δ).norm_image_sub_le_of_norm_hasDerivWithin_le
    (f := fun t => F t y - Fu u v * t) (f' := fun t => Fu t y - Fu u v) (C := ε / 2)
    (fun t ht => ((h.deriv_u t y (hsq t y ht hy).2.2.1 (hsq t y ht hy).2.2.2).sub
      (((hasDerivAt_id t).const_mul (Fu u v)).congr_deriv (mul_one _))).hasDerivWithinAt)
    (fun t ht => (hsq t y ht hy).1) hub hx
  have e2 := (convex_ball v δ).norm_image_sub_le_of_norm_hasDerivWithin_le
    (f := fun t => F u t - Fv u v * t) (f' := fun t => Fv u t - Fv u v) (C := ε / 2)
    (fun t ht => ((h.deriv_v u t (hsq u t hub ht).2.2.1.le (hsq u t hub ht).2.2.2).sub
      (((hasDerivAt_id t).const_mul (Fv u v)).congr_deriv (mul_one _))).hasDerivWithinAt)
    (fun t ht => (hsq u t hub ht).2.1) hvb hy
  rw [Lin_apply]
  simp only [Real.norm_eq_abs, Prod.fst_sub, Prod.snd_sub] at e1 e2 ⊢
  have n1 : |x - u| ≤ ‖((x, y) : ℝ × ℝ) - (u, v)‖ := norm_fst_le (((x, y) : ℝ × ℝ) - (u, v))
  have n2 : |y - v| ≤ ‖((x, y) : ℝ × ℝ) - (u, v)‖ := norm_snd_le (((x, y) : ℝ × ℝ) - (u, v))
  calc |F x y - F u v - (Fu u v * (x - u) + Fv u v * (y - v))|
      = |(F x y - Fu u v * x - (F u y - Fu u v * u)) + (F u y - Fv u v * y - (F u v - Fv u v * v))| := by congr 1; ring
    _ ≤ ε / 2 * |x - u| + ε / 2 * |y - v| := (abs_add_le _ _).trans (add_le_add e1 e2)
    _ ≤ ε * ‖((x, y) : ℝ × ℝ) - (u, v)‖ := by nlinarith

lemma Om_convex : Convex ℝ Om := by
  have h1 : Convex ℝ {p : ℝ × ℝ | 1 < p.1} := convex_halfSpace_gt (LinearMap.fst ℝ ℝ ℝ).isLinear 1
  have h2 : Convex ℝ {p : ℝ × ℝ | p.1 < p.2} := by
    have h := convex_halfSpace_lt (f := fun p : ℝ × ℝ => p.1 - p.2)
      ((LinearMap.fst ℝ ℝ ℝ) - (LinearMap.snd ℝ ℝ ℝ)).isLinear 0
    refine (congrArg (Convex ℝ) ?_).mp h
    ext p; simp
  exact h1.inter h2

lemma isClosed_Q : IsClosed Q := by
  have h1 : IsClosed {p : ℝ × ℝ | 1 ≤ p.1} := isClosed_le continuous_const continuous_fst
  have h2 : IsClosed {p : ℝ × ℝ | p.1 ≤ p.2} := isClosed_le continuous_fst continuous_snd
  exact h1.inter h2

lemma closure_Om : closure Om = Q := by
  refine Subset.antisymm (closure_minimal Om_sub_Q isClosed_Q) (fun p hp => ?_)
  have hc : ContinuousWithinAt (fun t : ℝ => ((p.1 + t, p.2 + 2 * t) : ℝ × ℝ)) (Ioi 0) 0 :=
    (Continuous.continuousAt (by fun_prop)).continuousWithinAt
  have hcl : (0:ℝ) ∈ closure (Ioi (0:ℝ)) := by rw [closure_Ioi]; exact mem_Ici.2 le_rfl
  have := hc.mem_closure hcl (fun t ht => (show (p.1 + t, p.2 + 2 * t) ∈ Om from
    ⟨by have := hp.1; have := mem_Ioi.1 ht; simp only; linarith,
     by have := hp.2; have := mem_Ioi.1 ht; simp only; linarith⟩))
  simpa using this

/-- `C1` implies `C¹` on the closed region in the sense of `ContDiffOn` -/
lemma contDiffOn_of_C1 {F Fu Fv : ℝ → ℝ → ℝ} (h : C1 F Fu Fv) :
    ContDiffOn ℝ 1 (fun p : ℝ × ℝ => F p.1 p.2) Q := by
  have hL : ContinuousOn (fun p : ℝ × ℝ => Lin (Fu p.1 p.2) (Fv p.1 p.2)) Q :=
    (h.cont_u.smul continuousOn_const).add (h.cont_v.smul continuousOn_const)
  have hd : ∀ p ∈ Q, HasFDerivWithinAt (fun p : ℝ × ℝ => F p.1 p.2) (Lin (Fu p.1 p.2) (Fv p.1 p.2)) Q p := by
    intro p hp
    have := hasFDerivWithinAt_closure_of_tendsto_fderiv (f := fun p : ℝ × ℝ => F p.1 p.2) (s := Om) (x := p)
      (f' := Lin (Fu p.1 p.2) (Fv p.1 p.2))
      (fun q hq => (hasFDerivAt_of_C1 h hq).differentiableAt.differentiableWithinAt) Om_convex isOpen_Om
      (fun q hq => by rw [closure_Om] at hq; exact (h.cont q hq).mono Om_sub_Q)
      (((hL p hp).mono Om_sub_Q).tendsto.congr' (by
        filter_upwards [self_mem_nhdsWithin] with q hq using (hasFDerivAt_of_C1 h hq).fderiv.symm))
    rwa [closure_Om] at this
  have := (contDiffOn_succ_iff_hasFDerivWithinAt_of_uniqueDiffOn (𝕜 := ℝ) (n := 0) Q_unique).2
    ⟨fun h0 => by simp at h0, _, contDiffOn_zero.2 hL, hd⟩
  simpa using this

/-- `F = 0` on the centre implies `∂_u F + ∂_v F = 0` there: the conditions (3) and (5) of Def. 2.2 -/
lemma centre_sum {F Fu Fv : ℝ → ℝ → ℝ} (h : C1 F Fu Fv) (h0 : ∀ a, 1 ≤ a → F a a = 0) {a : ℝ} (ha : 1 ≤ a) :
    Fu a a + Fv a a = 0 := by
  have key : ∀ ε > 0, ∃ c ∈ Ioo a (a + ε), ∃ c' ∈ Ioo a (a + ε), Fv a c = -Fu c' (a + ε) := by
    intro ε hε
    have hlt : a < a + ε := by linarith
    have cv : ContinuousOn (fun y => F a y) (Icc a (a + ε)) :=
      h.cont.comp (f := fun y : ℝ => ((a, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => ⟨ha, hy.1⟩)
    have cu : ContinuousOn (fun x => F x (a + ε)) (Icc a (a + ε)) :=
      h.cont.comp (f := fun x : ℝ => ((x, a + ε) : ℝ × ℝ)) (by fun_prop) (fun x hx => ⟨ha.trans hx.1, hx.2⟩)
    obtain ⟨c, hc, e1⟩ := exists_hasDerivAt_eq_slope (fun y => F a y) (fun y => Fv a y) hlt cv
      (fun y hy => h.deriv_v a y ha hy.1)
    obtain ⟨c', hc', e2⟩ := exists_hasDerivAt_eq_slope (fun x => F x (a + ε)) (fun x => Fu x (a + ε)) hlt cu
      (fun x hx => h.deriv_u x (a + ε) (ha.trans_lt hx.1) hx.2)
    refine ⟨c, hc, c', hc', ?_⟩
    rw [e1, e2, h0 a ha, h0 (a + ε) (ha.trans hlt.le)]; ring
  choose! c hc c' hc' he using key
  have l0 : Tendsto (fun ε : ℝ => a + ε) (𝓝[>] 0) (𝓝 a) := by
    have : Tendsto (fun ε : ℝ => a + ε) (𝓝 0) (𝓝 (a + 0)) := Continuous.tendsto (by fun_prop) 0
    rw [add_zero] at this; exact this.mono_left nhdsWithin_le_nhds
  have l1 : Tendsto c (𝓝[>] 0) (𝓝 a) := tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds l0
    (by filter_upwards [self_mem_nhdsWithin] with ε hε using (hc ε hε).1.le)
    (by filter_upwards [self_mem_nhdsWithin] with ε hε using (hc ε hε).2.le)
  have l2 : Tendsto c' (𝓝[>] 0) (𝓝 a) := tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds l0
    (by filter_upwards [self_mem_nhdsWithin] with ε hε using (hc' ε hε).1.le)
    (by filter_upwards [self_mem_nhdsWithin] with ε hε using (hc' ε hε).2.le)
  have t1 : Tendsto (fun ε => Fv a (c ε)) (𝓝[>] 0) (𝓝 (Fv a a)) :=
    (h.cont_v (a, a) ⟨ha, le_rfl⟩).tendsto.comp (tendsto_nhdsWithin_iff.2 ⟨tendsto_const_nhds.prodMk_nhds l1,
      by filter_upwards [self_mem_nhdsWithin] with ε hε using ⟨ha, (hc ε hε).1.le⟩⟩)
  have t2 : Tendsto (fun ε => Fu (c' ε) (a + ε)) (𝓝[>] 0) (𝓝 (Fu a a)) :=
    (h.cont_u (a, a) ⟨ha, le_rfl⟩).tendsto.comp (tendsto_nhdsWithin_iff.2 ⟨l2.prodMk_nhds l0,
      by filter_upwards [self_mem_nhdsWithin] with ε hε using ⟨ha.trans (hc' ε hε).1.le, (hc' ε hε).2.le⟩⟩)
  have := tendsto_nhds_unique (t1.congr' (by
    filter_upwards [self_mem_nhdsWithin] with ε hε using he ε hε)) t2.neg
  linarith

/-- limits at the centre along `(a, a+ε)` and `(a-ε, a)` for a function continuous on `Q` -/
lemma lim_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) {a : ℝ} (ha : 1 ≤ a) :
    Tendsto (fun ε => F a (a + ε)) (𝓝[>] 0) (𝓝 (F a a)) := by
  have key : Tendsto (fun p : ℝ × ℝ => F p.1 p.2) (𝓝[Q] (a, a)) (𝓝 (F a a)) := hF (a, a) ⟨ha, le_rfl⟩
  refine key.comp (g := fun p : ℝ × ℝ => F p.1 p.2) (f := fun ε : ℝ => ((a, a + ε) : ℝ × ℝ))
    (tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩)
  · have : Tendsto (fun ε : ℝ => ((a, a + ε) : ℝ × ℝ)) (𝓝 0) (𝓝 (a, a + 0)) := Continuous.tendsto (by fun_prop) 0
    rw [add_zero] at this; exact this.mono_left nhdsWithin_le_nhds
  · filter_upwards [self_mem_nhdsWithin] with ε hε using ⟨ha, by have := mem_Ioi.1 hε; simp only; linarith⟩
lemma lim_u {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) {a : ℝ} (ha : 1 < a) :
    Tendsto (fun ε => F (a - ε) a) (𝓝[>] 0) (𝓝 (F a a)) := by
  have key : Tendsto (fun p : ℝ × ℝ => F p.1 p.2) (𝓝[Q] (a, a)) (𝓝 (F a a)) := hF (a, a) ⟨ha.le, le_rfl⟩
  refine key.comp (g := fun p : ℝ × ℝ => F p.1 p.2) (f := fun ε : ℝ => ((a - ε, a) : ℝ × ℝ))
    (tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩)
  · have : Tendsto (fun ε : ℝ => ((a - ε, a) : ℝ × ℝ)) (𝓝 0) (𝓝 (a - 0, a)) := Continuous.tendsto (by fun_prop) 0
    rw [sub_zero] at this; exact this.mono_left nhdsWithin_le_nhds
  · filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (gt_mem_nhds (show 0 < a - 1 by linarith))]
      with ε hε hε2 using ⟨by simp only; linarith, by have := mem_Ioi.1 hε; simp only; linarith⟩
lemma lim_c {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) {a : ℝ} (ha : 1 ≤ a) (h0 : F a a = 0) :
    Tendsto (fun v => F a v) (𝓝[>] a) (𝓝 0) := by
  rw [← h0]
  have key : Tendsto (fun p : ℝ × ℝ => F p.1 p.2) (𝓝[Q] (a, a)) (𝓝 (F a a)) := hF (a, a) ⟨ha, le_rfl⟩
  refine key.comp (g := fun p : ℝ × ℝ => F p.1 p.2) (f := fun y : ℝ => ((a, y) : ℝ × ℝ))
    (tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩)
  · exact (Continuous.tendsto (by fun_prop : Continuous (fun y : ℝ => ((a, y) : ℝ × ℝ))) a).mono_left nhdsWithin_le_nhds
  · filter_upwards [self_mem_nhdsWithin] with v hv using ⟨ha, le_of_lt hv⟩

lemma DD_sub {u0 v0 : ℝ} (hu : 1 ≤ u0) : DD u0 v0 ⊆ DD 1 v0 := fun _ hp => ⟨⟨hu.trans hp.1.1, hp.1.2⟩, hp.2⟩
lemma DD_sub' {u0 v0 : ℝ} (hu : 1 ≤ u0) : DD u0 v0 ⊆ Q := (DD_sub hu).trans (DD_sub_Q v0)

/-- The converse: every `C1Solution` satisfies all conditions of Def. 2.2 (and `Ω² > 0`). -/
theorem toLukOh (S : C1Solution) : LukOhC1 S.φ S.r S.m S.lam S.nu S.P S.W where
  h_lam := fun u v hu huv => S.r_C1.deriv_v u v hu.le huv
  h_nu := S.r_C1.deriv_u
  h_P := fun u v hu huv => S.rφ_C1.deriv_v u v hu.le huv
  h_W := S.rφ_C1.deriv_u
  r_cont := S.r_C1.cont.mono Qo_sub_Q
  φ_cont := by
    have h : ContinuousOn (fun p : ℝ × ℝ => (S.r p.1 p.2 * S.φ p.1 p.2) / S.r p.1 p.2) Qo :=
      (S.rφ_C1.cont.mono Qo_sub_Q).div (S.r_C1.cont.mono Qo_sub_Q) (fun p hp => (r_pos S hp.1 hp.2).ne')
    exact h.congr (fun p hp => (mul_div_cancel_left₀ _ (r_pos S hp.1 hp.2).ne').symm)
  m_cont := S.m_cont.mono Qo_sub_Q
  r_ax0 := S.r_centre
  r_ax := fun a ha => lim_c S.r_C1.cont ha (S.r_centre a ha)
  rφ_ax := fun a ha => lim_c (F := fun u v => S.r u v * S.φ u v) S.rφ_C1.cont ha (by simp only [S.r_centre a ha, zero_mul])
  m_ax0 := S.m_centre
  m_ax := fun a ha => lim_c S.m_cont ha (S.m_centre a ha)
  Om2_pos := fun u v hu huv => by
    have h1 := S.lam_pos u v hu huv.le; have h2 := S.nu_neg u v hu huv.le; have h3 := S.mu_lt u v hu huv
    exact div_pos (by nlinarith [mul_pos h1 (neg_pos.2 h2)]) (by linarith)
  bdd1 := fun u0 v0 hu _ => by
    obtain ⟨K, hK⟩ := (DD_compact v0).exists_bound_of_continuousOn (S.nu_C1.cont.mono (DD_sub_Q v0))
    exact ⟨K, fun p hp => (neg_le_abs _).trans (hK p (DD_sub hu hp))⟩
  bdd2 := fun u0 v0 hu huv => by
    have hne : (DD 1 v0).Nonempty := ⟨(1, v0), ⟨le_rfl, hu.trans huv⟩, ⟨hu.trans huv, le_rfl⟩⟩
    obtain ⟨q, hq, hmin⟩ := (DD_compact v0).exists_isMinOn hne (S.lam_C1.cont.mono (DD_sub_Q v0))
    have hpos := S.lam_pos q.1 q.2 (DD_sub_Q v0 hq).1 (DD_sub_Q v0 hq).2
    exact ⟨(S.lam q.1 q.2)⁻¹, inv_pos.2 hpos, fun p hp => by rw [inv_inv]; exact hmin (DD_sub hu hp)⟩
  lam_C1 := fun _ _ hu _ => (contDiffOn_of_C1 S.lam_C1).mono (DD_sub' hu)
  nu_C1 := fun _ _ hu _ => (contDiffOn_of_C1 S.nu_C1).mono (DD_sub' hu)
  ax3 := fun a ha => by
    have := (lim_v S.nu_C1.cont ha).add (lim_v S.lam_C1.cont ha)
    rwa [centre_sum S.r_C1 S.r_centre ha] at this
  ax3' := fun a ha => by
    have := (lim_u S.nu_C1.cont ha).add (lim_u S.lam_C1.cont ha)
    rwa [centre_sum S.r_C1 S.r_centre ha.le] at this
  P_C1 := fun _ _ hu _ => (contDiffOn_of_C1 S.P_C1).mono (DD_sub' hu)
  W_C1 := fun _ _ hu _ => (contDiffOn_of_C1 S.W_C1).mono (DD_sub' hu)
  ax5 := fun a ha => by
    have := (lim_v S.P_C1.cont ha).add (lim_v S.W_C1.cont ha)
    rwa [add_comm, centre_sum S.rφ_C1 (fun a ha => by simp only [S.r_centre a ha, zero_mul]) ha] at this
  ax5' := fun a ha => by
    have := (lim_u S.P_C1.cont ha).add (lim_u S.W_C1.cont ha)
    rwa [add_comm, centre_sum S.rφ_C1 (fun a ha => by simp only [S.r_centre a ha, zero_mul]) ha.le] at this
  eq_lam := fun u v hu huv => by rw [← S.eq_lam u v hu huv]; exact S.lam_C1.deriv_u u v hu huv
  eq_nu := fun u v hu huv => by rw [← S.eq_nu u v hu.le huv]; exact S.nu_C1.deriv_v u v hu.le huv
  eq_m_u := fun u v hu huv => ⟨_, _, S.eq_m_u u v hu huv, S.hφ_u u v hu huv, by
    have := (S.nu_neg u v hu.le huv.le).ne; field_simp⟩
  eq_m_v := fun u v hu huv => ⟨_, _, S.eq_m_v u v hu.le huv, S.hφ_v u v hu.le huv, by
    have := (S.lam_pos u v hu.le huv.le).ne'; field_simp⟩
  eq_φ := fun u v hu huv => by
    refine (S.P_C1.deriv_u u v hu huv).congr_deriv ?_
    rw [S.eq_φ u v hu huv]; ring

/-- `C1Solution` = Luk-Oh's `C¹` solutions on `Q`: the same triples `(φ, r, m)`. -/
theorem same_class (φ r m : ℝ → ℝ → ℝ) :
    (∃ S : C1Solution, S.φ = φ ∧ S.r = r ∧ S.m = m) ↔ ∃ lam nu P W, LukOhC1 φ r m lam nu P W := by
  constructor
  · rintro ⟨S, rfl, rfl, rfl⟩; exact ⟨_, _, _, _, toLukOh S⟩
  · rintro ⟨lam, nu, P, W, h⟩; exact ⟨toProject h, rfl, rfl, rfl⟩

/-- `LukOhC1` contains a nontrivial solution -/
theorem literal_nonempty : LukOhC1 FRW.openFRW.φ FRW.openFRW.r FRW.openFRW.m FRW.openFRW.lam FRW.openFRW.nu FRW.openFRW.P
    FRW.openFRW.W := toLukOh _

end ScalarCollapse.Check
