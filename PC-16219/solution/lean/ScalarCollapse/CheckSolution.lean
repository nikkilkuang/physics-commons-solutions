import ScalarCollapse.Complete
import ScalarCollapse.CheckDefs

/-!
# Check of the definitions: `C¹` solutions

Luk–Oh, Definition 2.2, on `Q = {1 ≤ u ≤ v}`, transcribed literally (`LukOhC1`). It gives a
`C1Solution` with the same `φ, r, m` (`toProject`). `literal_T1` is the main theorem with literal
hypotheses and conclusions. The converse is in `CheckConverse.lean`. (From review 46.)
-/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse.Check
open ScalarCollapse

/-- compact domain of dependence `D(u0,v0)` (Luk-Oh, l. 511) -/
def DD (u0 v0 : ℝ) : Set (ℝ × ℝ) := {p | p.1 ∈ Icc u0 v0 ∧ p.2 ∈ Icc p.1 v0}

/-- Luk-Oh, Def. 2.2, for `Q = {1 ≤ u ≤ v}`. The boundary conditions on the centre are only asked for as limits along the
outgoing cones, the equations only in the open region `1 < u < v`; no sign of `ν`, `1-μ` is assumed, only `Ω² > 0`. -/
structure LukOhC1 (φ r m lam nu P W : ℝ → ℝ → ℝ) : Prop where
  -- `λ = ∂_v r`, `ν = ∂_u r`, `P = ∂_v(rφ)`, `W = ∂_u(rφ)`
  h_lam : ∀ u v, 1 < u → u < v → HasDerivAt (fun y => r u y) (lam u v) v
  h_nu : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => r x v) (nu u v) u
  h_P : ∀ u v, 1 < u → u < v → HasDerivAt (fun y => r u y * φ u y) (P u v) v
  h_W : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => r x v * φ x v) (W u v) u
  -- `φ, r, m` are continuous off the centre (up to `C_1`)
  r_cont : ContinuousOn (fun p : ℝ × ℝ => r p.1 p.2) Qo
  φ_cont : ContinuousOn (fun p : ℝ × ℝ => φ p.1 p.2) Qo
  m_cont : ContinuousOn (fun p : ℝ × ℝ => m p.1 p.2) Qo
  -- boundary conditions `r = 0`, `m = 0` (and `rφ = 0`) along the centre
  r_ax0 : ∀ a, 1 ≤ a → r a a = 0
  r_ax : ∀ a, 1 ≤ a → Tendsto (fun v => r a v) (𝓝[>] a) (𝓝 0)
  rφ_ax : ∀ a, 1 ≤ a → Tendsto (fun v => r a v * φ a v) (𝓝[>] a) (𝓝 0)
  m_ax0 : ∀ a, 1 ≤ a → m a a = 0
  m_ax : ∀ a, 1 ≤ a → Tendsto (fun v => m a v) (𝓝[>] a) (𝓝 0)
  -- the metric is Lorentzian: `Ω² = -4λν/(1-μ) > 0`
  Om2_pos : ∀ u v, 1 ≤ u → u < v → 0 < -4 * lam u v * nu u v / (1 - 2 * m u v / r u v)
  -- (1): `sup (-ν) < ∞`, `sup λ⁻¹ < ∞`
  bdd1 : ∀ u0 v0, 1 ≤ u0 → u0 ≤ v0 → ∃ K : ℝ, ∀ p ∈ DD u0 v0, -nu p.1 p.2 ≤ K
  bdd2 : ∀ u0 v0, 1 ≤ u0 → u0 ≤ v0 → ∃ Λ : ℝ, 0 < Λ ∧ ∀ p ∈ DD u0 v0, Λ⁻¹ ≤ lam p.1 p.2
  -- (2)
  lam_C1 : ∀ u0 v0, 1 ≤ u0 → u0 < v0 → ContDiffOn ℝ 1 (fun p : ℝ × ℝ => lam p.1 p.2) (DD u0 v0)
  nu_C1 : ∀ u0 v0, 1 ≤ u0 → u0 < v0 → ContDiffOn ℝ 1 (fun p : ℝ × ℝ => nu p.1 p.2) (DD u0 v0)
  -- (3)
  ax3 : ∀ a, 1 ≤ a → Tendsto (fun ε => nu a (a + ε) + lam a (a + ε)) (𝓝[>] 0) (𝓝 0)
  ax3' : ∀ a, 1 < a → Tendsto (fun ε => nu (a - ε) a + lam (a - ε) a) (𝓝[>] 0) (𝓝 0)
  -- (4)
  P_C1 : ∀ u0 v0, 1 ≤ u0 → u0 < v0 → ContDiffOn ℝ 1 (fun p : ℝ × ℝ => P p.1 p.2) (DD u0 v0)
  W_C1 : ∀ u0 v0, 1 ≤ u0 → u0 < v0 → ContDiffOn ℝ 1 (fun p : ℝ × ℝ => W p.1 p.2) (DD u0 v0)
  -- (5)
  ax5 : ∀ a, 1 ≤ a → Tendsto (fun ε => P a (a + ε) + W a (a + ε)) (𝓝[>] 0) (𝓝 0)
  ax5' : ∀ a, 1 < a → Tendsto (fun ε => P (a - ε) a + W (a - ε) a) (𝓝[>] 0) (𝓝 0)
  -- the equations, l. 465-483, in the open region, `μ = 2m/r`
  eq_lam : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => lam x v)
    ((2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v) u
  eq_nu : ∀ u v, 1 < u → u < v → HasDerivAt (fun y => nu u y)
    ((2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v) v
  eq_m_u : ∀ u v, 1 < u → u < v → ∃ m' φ', HasDerivAt (fun x => m x v) m' u ∧ HasDerivAt (fun x => φ x v) φ' u ∧
    2 * nu u v * m' = (1 - 2 * m u v / r u v) * r u v ^ 2 * φ' ^ 2
  eq_m_v : ∀ u v, 1 < u → u < v → ∃ m' φ', HasDerivAt (fun y => m u y) m' v ∧ HasDerivAt (fun y => φ u y) φ' v ∧
    2 * lam u v * m' = (1 - 2 * m u v / r u v) * r u v ^ 2 * φ' ^ 2
  eq_φ : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => P x v)
    ((2 * m u v / r u v) * lam u v * nu u v / ((1 - 2 * m u v / r u v) * r u v) * φ u v) u

/-! ### `C¹` on all `D(u0,v0)` implies `C1` -/

lemma Q_convex : Convex ℝ Q := by
  have h1 : Convex ℝ {p : ℝ × ℝ | 1 ≤ p.1} := convex_halfSpace_ge (LinearMap.fst ℝ ℝ ℝ).isLinear 1
  have h2 : Convex ℝ {p : ℝ × ℝ | p.1 ≤ p.2} := by
    have h := convex_halfSpace_le (f := fun p : ℝ × ℝ => p.1 - p.2)
      ((LinearMap.fst ℝ ℝ ℝ) - (LinearMap.snd ℝ ℝ ℝ)).isLinear 0
    refine (congrArg (Convex ℝ) ?_).mp h
    ext p; simp
  exact h1.inter h2

lemma Om_sub_int : Om ⊆ interior Q := isOpen_Om.subset_interior_iff.2 Om_sub_Q

lemma Q_unique : UniqueDiffOn ℝ Q :=
  uniqueDiffOn_convex Q_convex ⟨(2, 3), Om_sub_int ⟨by norm_num, by norm_num⟩⟩

lemma contDiffOn_Q {F : ℝ → ℝ → ℝ}
    (h : ∀ u0 v0, 1 ≤ u0 → u0 < v0 → ContDiffOn ℝ 1 (fun p : ℝ × ℝ => F p.1 p.2) (DD u0 v0)) :
    ContDiffOn ℝ 1 (fun p : ℝ × ℝ => F p.1 p.2) Q := by
  refine contDiffOn_of_locally_contDiffOn (fun p hp => ?_)
  have h1 : 1 < p.2 + 1 := by linarith [hp.1, hp.2]
  refine ⟨{q | q.2 < p.2 + 1}, isOpen_lt continuous_snd continuous_const, by simp, (h 1 _ le_rfl h1).mono ?_⟩
  rintro q ⟨hq, hq2⟩
  exact ⟨⟨hq.1, (hq.2.trans_lt hq2).le⟩, ⟨hq.2, le_of_lt hq2⟩⟩

lemma C1_of_contDiffOn {F : ℝ → ℝ → ℝ} (h : ContDiffOn ℝ 1 (fun p : ℝ × ℝ => F p.1 p.2) Q) :
    C1 F (fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => F p.1 p.2) Q (u, v) (1, 0))
      (fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => F p.1 p.2) Q (u, v) (0, 1)) := by
  have hc := h.continuousOn_fderivWithin Q_unique le_rfl
  have hd : ∀ p ∈ Q, HasFDerivWithinAt (fun p : ℝ × ℝ => F p.1 p.2)
      (fderivWithin ℝ (fun p : ℝ × ℝ => F p.1 p.2) Q p) Q p := fun p hp =>
    ((h.differentiableOn one_ne_zero) p hp).hasFDerivWithinAt
  refine ⟨h.continuousOn, hc.clm_apply continuousOn_const, hc.clm_apply continuousOn_const, ?_, ?_⟩
  · intro u v hu huv
    have h1 := (hd (u, v) ⟨hu.le, huv.le⟩).comp_hasDerivWithinAt (s := Icc 1 v) (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) u
      ((hasDerivAt_id u).prodMk (hasDerivAt_const u v)).hasDerivWithinAt (fun x hx => ⟨hx.1, hx.2⟩)
    exact h1.hasDerivAt (Icc_mem_nhds hu huv)
  · intro u v hu huv
    have h1 := (hd (u, v) ⟨hu, huv.le⟩).comp_hasDerivWithinAt (s := Ici u) (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) v
      ((hasDerivAt_const v u).prodMk (hasDerivAt_id v)).hasDerivWithinAt (fun y hy => ⟨hu, hy⟩)
    exact h1.hasDerivAt (Ici_mem_nhds huv)

lemma Qo_sub_Q : Qo ⊆ Q := fun _ hp => ⟨hp.1, hp.2.le⟩

lemma DD_compact (V : ℝ) : IsCompact (DD 1 V) := by
  refine (isCompact_Icc.prod isCompact_Icc : IsCompact (Icc (1:ℝ) V ×ˢ Icc (1:ℝ) V)).of_isClosed_subset ?_ ?_
  · have h1 : IsClosed {p : ℝ × ℝ | 1 ≤ p.1} := isClosed_le continuous_const continuous_fst
    have h2 : IsClosed {p : ℝ × ℝ | p.1 ≤ V} := isClosed_le continuous_fst continuous_const
    have h3 : IsClosed {p : ℝ × ℝ | p.1 ≤ p.2} := isClosed_le continuous_fst continuous_snd
    have h4 : IsClosed {p : ℝ × ℝ | p.2 ≤ V} := isClosed_le continuous_snd continuous_const
    exact (h1.inter h2).inter (h3.inter h4)
  · rintro p ⟨h1, h2⟩
    exact ⟨h1, h1.1.trans h2.1, h2.2⟩

lemma DD_sub_Q (V : ℝ) : DD 1 V ⊆ Q := fun _ hp => ⟨hp.1.1, hp.2.1⟩

/-- A function with value and limit `0` on the centre and locally bounded `∂_v` is continuous on `Q`. -/
lemma cont_of_axis {F G : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Qo)
    (h0 : ∀ a, 1 ≤ a → F a a = 0) (hl : ∀ a, 1 ≤ a → Tendsto (fun v => F a v) (𝓝[>] a) (𝓝 0))
    (hd : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => F u y) (G u v) v)
    (hb : ∀ V, ∃ C : ℝ, ∀ u v, 1 ≤ u → u < v → v ≤ V → |G u v| ≤ C) :
    ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q ∧
      (∀ u, 1 ≤ u → ContinuousOn (fun y => F u y) (Ici u)) := by
  have hcone : ∀ u, 1 ≤ u → ContinuousOn (fun y => F u y) (Ici u) := by
    intro u hu y hy
    rcases (mem_Ici.1 hy).eq_or_lt with h | h
    · subst h
      have h1 : ContinuousWithinAt (fun y => F u y) (Ioi u) u := by
        show Tendsto (fun y => F u y) (𝓝[>] u) (𝓝 (F u u))
        rw [h0 u hu]; exact hl u hu
      exact continuousWithinAt_Ioi_iff_Ici.1 h1
    · exact (hd u y hu h).continuousAt.continuousWithinAt
  refine ⟨LukOh.cont_glue hF h0 (fun a ha => ?_), hcone⟩
  obtain ⟨C, hC⟩ := hb (a + 1)
  have hC0 : 0 ≤ C := (abs_nonneg _).trans (hC a (a + 1) ha (by linarith) le_rfl)
  have hlim : Tendsto (fun p : ℝ × ℝ => C * (p.2 - p.1)) (𝓝[Qo] (a, a)) (𝓝 0) := by
    have : Tendsto (fun p : ℝ × ℝ => C * (p.2 - p.1)) (𝓝 (a, a)) (𝓝 (C * (a - a))) :=
      (Continuous.tendsto (by fun_prop) (a, a))
    rw [sub_self, mul_zero] at this
    exact this.mono_left nhdsWithin_le_nhds
  refine squeeze_zero_norm' ?_ hlim
  have hV : ∀ᶠ p : ℝ × ℝ in 𝓝[Qo] (a, a), p.2 < a + 1 :=
    mem_nhdsWithin_of_mem_nhds ((isOpen_lt continuous_snd continuous_const).mem_nhds (by simp))
  filter_upwards [self_mem_nhdsWithin, hV] with p hp hp2
  obtain ⟨c, hc, he⟩ := exists_hasDerivAt_eq_slope (fun y => F p.1 y) (fun y => G p.1 y) hp.2
    ((hcone p.1 hp.1).mono Icc_subset_Ici_self) (fun y hy => hd p.1 y hp.1 hy.1)
  have hpos : 0 < p.2 - p.1 := sub_pos.2 hp.2
  rw [h0 p.1 hp.1, sub_zero, eq_div_iff hpos.ne'] at he
  rw [Real.norm_eq_abs, ← he, abs_mul, abs_of_pos hpos]
  exact mul_le_mul_of_nonneg_right (hC p.1 c hp.1 hc.1 (hc.2.trans hp2).le) hpos.le

section
variable {φ r m lam nu P W : ℝ → ℝ → ℝ} (h : LukOhC1 φ r m lam nu P W)
include h

lemma lo_lamQ : ContinuousOn (fun p : ℝ × ℝ => lam p.1 p.2) Q := (contDiffOn_Q h.lam_C1).continuousOn
lemma lo_nuQ : ContinuousOn (fun p : ℝ × ℝ => nu p.1 p.2) Q := (contDiffOn_Q h.nu_C1).continuousOn
lemma lo_PQ : ContinuousOn (fun p : ℝ × ℝ => P p.1 p.2) Q := (contDiffOn_Q h.P_C1).continuousOn
lemma lo_WQ : ContinuousOn (fun p : ℝ × ℝ => W p.1 p.2) Q := (contDiffOn_Q h.W_C1).continuousOn

omit h in
lemma bdd_of_cont {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) (V : ℝ) :
    ∃ C : ℝ, ∀ u v, 1 ≤ u → u ≤ v → v ≤ V → |F u v| ≤ C := by
  obtain ⟨C, hC⟩ := (DD_compact V).exists_bound_of_continuousOn (hF.mono (DD_sub_Q V))
  exact ⟨C, fun u v hu huv hv => hC (u, v) ⟨⟨hu, huv.trans hv⟩, ⟨huv, hv⟩⟩⟩

lemma lo_lam_pos {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) : 0 < lam u v := by
  obtain ⟨Λ, h0, h1⟩ := h.bdd2 u v hu huv
  exact (inv_pos.2 h0).trans_le (h1 (u, v) ⟨⟨le_rfl, huv⟩, ⟨huv, le_rfl⟩⟩)

/-- `∂_v r = λ` also on `C_1` -/
lemma lo_rv {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : HasDerivAt (fun y => r u y) (lam u v) v :=
  LukOh.deriv_v_ext h.r_cont ((lo_lamQ h).mono Qo_sub_Q) h.h_lam hu huv
lemma lo_Pv {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : HasDerivAt (fun y => r u y * φ u y) (P u v) v :=
  LukOh.deriv_v_ext (F := fun u v => r u v * φ u v) (h.r_cont.mul h.φ_cont) ((lo_PQ h).mono Qo_sub_Q) h.h_P hu huv

lemma lo_r : ContinuousOn (fun p : ℝ × ℝ => r p.1 p.2) Q ∧ (∀ u, 1 ≤ u → ContinuousOn (fun y => r u y) (Ici u)) :=
  cont_of_axis h.r_cont h.r_ax0 h.r_ax (fun _ _ hu huv => lo_rv h hu huv) (fun V => by
    obtain ⟨C, hC⟩ := bdd_of_cont (lo_lamQ h) V
    exact ⟨C, fun u v hu huv hv => hC u v hu huv.le hv⟩)
lemma lo_rφ : ContinuousOn (fun p : ℝ × ℝ => r p.1 p.2 * φ p.1 p.2) Q ∧
    (∀ u, 1 ≤ u → ContinuousOn (fun y => r u y * φ u y) (Ici u)) :=
  cont_of_axis (F := fun u v => r u v * φ u v) (h.r_cont.mul h.φ_cont)
    (fun a ha => by simp only [h.r_ax0 a ha, zero_mul]) h.rφ_ax (fun _ _ hu huv => lo_Pv h hu huv) (fun V => by
      obtain ⟨C, hC⟩ := bdd_of_cont (lo_PQ h) V
      exact ⟨C, fun u v hu huv hv => hC u v hu huv.le hv⟩)

/-- mean value theorem on a cone: `r(u,v) = λ(u,c)(v-u)`, `rφ(u,v) = P(u,c')(v-u)` -/
lemma lo_mvt_r {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : ∃ c ∈ Ioo u v, r u v = lam u c * (v - u) := by
  obtain ⟨c, hc, he⟩ := exists_hasDerivAt_eq_slope (fun y => r u y) (fun y => lam u y) huv
    (((lo_r h).2 u hu).mono Icc_subset_Ici_self) (fun y hy => lo_rv h hu hy.1)
  rw [h.r_ax0 u hu, sub_zero, eq_div_iff (sub_pos.2 huv).ne'] at he
  exact ⟨c, hc, he.symm⟩
lemma lo_mvt_P {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : ∃ c ∈ Ioo u v, r u v * φ u v = P u c * (v - u) := by
  obtain ⟨c, hc, he⟩ := exists_hasDerivAt_eq_slope (fun y => r u y * φ u y) (fun y => P u y) huv
    (((lo_rφ h).2 u hu).mono Icc_subset_Ici_self) (fun y hy => lo_Pv h hu hy.1)
  rw [h.r_ax0 u hu, zero_mul, sub_zero, eq_div_iff (sub_pos.2 huv).ne'] at he
  exact ⟨c, hc, he.symm⟩

lemma lo_r_pos {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : 0 < r u v := by
  obtain ⟨c, hc, he⟩ := lo_mvt_r h hu huv
  rw [he]; exact mul_pos (lo_lam_pos h hu hc.1.le) (sub_pos.2 huv)

lemma lo_f_ne {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : 1 - 2 * m u v / r u v ≠ 0 := by
  intro h0
  have := h.Om2_pos u v hu huv
  rw [h0, div_zero] at this
  exact lt_irrefl _ this

lemma lo_f_cont : ContinuousOn (fun p : ℝ × ℝ => 1 - 2 * m p.1 p.2 / r p.1 p.2) Qo :=
  continuousOn_const.sub ((continuousOn_const.mul h.m_cont).div h.r_cont (fun _ hp => (lo_r_pos h hp.1 hp.2).ne'))

lemma lo_q_cont : ContinuousOn (fun p : ℝ × ℝ => (2 * m p.1 p.2 / r p.1 p.2) /
    ((1 - 2 * m p.1 p.2 / r p.1 p.2) * r p.1 p.2) * lam p.1 p.2 * nu p.1 p.2) Qo :=
  ((((continuousOn_const.mul h.m_cont).div h.r_cont (fun _ hp => (lo_r_pos h hp.1 hp.2).ne')).div
    ((lo_f_cont h).mul h.r_cont) (fun _ hp => mul_ne_zero (lo_f_ne h hp.1 hp.2) (lo_r_pos h hp.1 hp.2).ne')).mul
    ((lo_lamQ h).mono Qo_sub_Q)).mul ((lo_nuQ h).mono Qo_sub_Q)

/-- the equation for `∂_v ν` also on `C_1` -/
lemma lo_eq_nu {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : HasDerivAt (fun y => nu u y)
    ((2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v) v :=
  LukOh.deriv_v_ext (G := fun u v => (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v)
    ((lo_nuQ h).mono Qo_sub_Q) (lo_q_cont h) h.eq_nu hu huv

/-- `ν < 0` off the centre (Luk-Oh, Lemma 4.1): `∂_v(rν) = λν/(1-μ) = -Ω²/4 < 0`. -/
lemma lo_nu_neg {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : nu u v < 0 := by
  have hcn : ContinuousOn (fun y => nu u y) (Icc u v) :=
    (lo_nuQ h).comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => ⟨hu, hy.1⟩)
  obtain ⟨c, hc, he⟩ := exists_hasDerivAt_eq_slope (fun y => r u y * nu u y)
    (fun y => lam u y * nu u y + r u y *
      ((2 * m u y / r u y) / ((1 - 2 * m u y / r u y) * r u y) * lam u y * nu u y)) huv
    ((((lo_r h).2 u hu).mono Icc_subset_Ici_self).mul hcn) (fun y hy => (lo_rv h hu hy.1).mul (lo_eq_nu h hu hy.1))
  rw [h.r_ax0 u hu, zero_mul, sub_zero, eq_div_iff (sub_pos.2 huv).ne'] at he
  have hO := h.Om2_pos u c hu hc.1
  have hr := (lo_r_pos h hu hc.1).ne'
  have hf := lo_f_ne h hu hc.1
  have e1 : lam u c * nu u c + r u c * ((2 * m u c / r u c) / ((1 - 2 * m u c / r u c) * r u c) * lam u c * nu u c)
      = -(-4 * lam u c * nu u c / (1 - 2 * m u c / r u c)) / 4 := by
    generalize hF : 1 - 2 * m u c / r u c = F at hf ⊢
    have hmu : 2 * m u c / r u c = 1 - F := by rw [← hF]; ring
    rw [hmu]; field_simp; ring
  rw [e1] at he
  have h1 : r u v * nu u v < 0 := by
    rw [← he]; exact mul_neg_of_neg_of_pos (by linarith) (sub_pos.2 huv)
  by_contra hcon
  have := mul_nonneg (lo_r_pos h hu huv).le (not_lt.1 hcon)
  linarith

/-- `ν = -λ` on the centre, from (3) -/
lemma lo_nu_centre {a : ℝ} (ha : 1 ≤ a) : nu a a = -lam a a := by
  have hc : ContinuousWithinAt (fun y : ℝ => nu a y + lam a y) (Ici a) a :=
    (((lo_nuQ h).add (lo_lamQ h)) (a, a) ⟨ha, le_rfl⟩).comp (f := fun y : ℝ => ((a, y) : ℝ × ℝ))
      (by fun_prop) (fun y hy => ⟨ha, hy⟩)
  have h1 : Tendsto (fun ε : ℝ => a + ε) (𝓝[>] 0) (𝓝[≥] a) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
    · have : Tendsto (fun ε : ℝ => a + ε) (𝓝 0) (𝓝 (a + 0)) := (Continuous.tendsto (by fun_prop) 0)
      rw [add_zero] at this; exact this.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with ε hε
      exact mem_Ici.2 (by linarith [mem_Ioi.1 hε])
  have := tendsto_nhds_unique (hc.tendsto.comp h1) (h.ax3 a ha)
  linarith

lemma lo_f_pos {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : 0 < 1 - 2 * m u v / r u v := by
  have h1 := h.Om2_pos u v hu huv
  have h2 := lo_lam_pos h hu huv.le
  have h3 := lo_nu_neg h hu huv
  exact (div_pos_iff_of_pos_left (by nlinarith [mul_pos h2 (neg_pos.2 h3)])).1 h1

/-- the derivatives of `φ` off the centre -/
lemma lo_φ_v {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => φ u y) ((P u v - lam u v * φ u v) / r u v) v := by
  have hr := (lo_r_pos h hu huv).ne'
  have h1 := ((lo_Pv h hu huv).div (lo_rv h hu huv) hr).congr_deriv
    (show _ = (P u v - lam u v * φ u v) / r u v by field_simp)
  refine h1.congr_of_eventuallyEq ?_
  filter_upwards [lt_mem_nhds huv] with y hy
  exact (mul_div_cancel_left₀ _ (lo_r_pos h hu hy).ne').symm
lemma lo_φ_u {u v : ℝ} (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => φ x v) ((W u v - nu u v * φ u v) / r u v) u := by
  have hr := (lo_r_pos h hu.le huv).ne'
  have h1 := ((h.h_W u v hu huv).div (h.h_nu u v hu huv) hr).congr_deriv
    (show _ = (W u v - nu u v * φ u v) / r u v by field_simp)
  refine h1.congr_of_eventuallyEq ?_
  filter_upwards [lt_mem_nhds hu, gt_mem_nhds huv] with x hx hx'
  exact (mul_div_cancel_left₀ _ (lo_r_pos h hx.le hx').ne').symm

lemma lo_φv_cont : ContinuousOn (fun p : ℝ × ℝ => (P p.1 p.2 - lam p.1 p.2 * φ p.1 p.2) / r p.1 p.2) Qo :=
  (((lo_PQ h).mono Qo_sub_Q).sub (((lo_lamQ h).mono Qo_sub_Q).mul h.φ_cont)).div h.r_cont
    (fun _ hp => (lo_r_pos h hp.1 hp.2).ne')

/-- the equation for `∂_v m`, also on `C_1` -/
lemma lo_m_v {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : HasDerivAt (fun y => m u y)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * ((P u v - lam u v * φ u v) / r u v) ^ 2 / (2 * lam u v)) v := by
  refine LukOh.deriv_v_ext (F := m)
    (G := fun u v => (1 - 2 * m u v / r u v) * r u v ^ 2 * ((P u v - lam u v * φ u v) / r u v) ^ 2 / (2 * lam u v))
    h.m_cont ?_ (fun u v hu huv => ?_) hu huv
  · exact (((lo_f_cont h).mul (h.r_cont.pow 2)).mul ((lo_φv_cont h).pow 2)).div
      (continuousOn_const.mul ((lo_lamQ h).mono Qo_sub_Q))
      (fun _ hp => mul_ne_zero two_ne_zero (lo_lam_pos h hp.1 hp.2.le).ne')
  · obtain ⟨m', φ', h1, h2, h3⟩ := h.eq_m_v u v hu huv
    have h4 := h2.unique (lo_φ_v h hu.le huv)
    refine h1.congr_deriv ?_
    rw [eq_div_iff (mul_ne_zero two_ne_zero (lo_lam_pos h hu.le huv.le).ne'), ← h4, ← h3]; ring
lemma lo_m_u {u v : ℝ} (hu : 1 < u) (huv : u < v) : HasDerivAt (fun x => m x v)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * ((W u v - nu u v * φ u v) / r u v) ^ 2 / (2 * nu u v)) u := by
  obtain ⟨m', φ', h1, h2, h3⟩ := h.eq_m_u u v hu huv
  have h4 := h2.unique (lo_φ_u h hu huv)
  refine h1.congr_deriv ?_
  rw [eq_div_iff (mul_ne_zero two_ne_zero (lo_nu_neg h hu.le huv).ne), ← h4, ← h3]; ring

/-- `m ≥ 0`: `m(u,·)` is nondecreasing and tends to `0` at the centre. -/
lemma lo_m_nonneg {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : 0 ≤ m u v := by
  have hc : ContinuousOn (fun y => m u y) (Icc u v) := by
    intro y hy
    rcases hy.1.eq_or_lt with he | hl
    · subst he
      have h1 : ContinuousWithinAt (fun y => m u y) (Ioi u) u := by
        show Tendsto (fun y => m u y) (𝓝[>] u) (𝓝 (m u u))
        rw [h.m_ax0 u hu]; exact h.m_ax u hu
      exact (continuousWithinAt_Ioi_iff_Ici.1 h1).mono Icc_subset_Ici_self
    · exact (lo_m_v h hu hl).continuousAt.continuousWithinAt
  obtain ⟨c, hcI, he⟩ := exists_hasDerivAt_eq_slope (fun y => m u y) _ huv hc (fun y hy => lo_m_v h hu hy.1)
  rw [h.m_ax0 u hu, sub_zero, eq_div_iff (sub_pos.2 huv).ne'] at he
  rw [← he]
  have h1 := lo_f_pos h hu hcI.1
  have h2 := lo_lam_pos h hu hcI.1.le
  have h3 := sub_pos.2 huv
  positivity

/-- `m` is continuous up to the centre: this field of `C1Solution` is a consequence of `m = 0` along the centre in the weak
sense. -/
lemma lo_m : ContinuousOn (fun p : ℝ × ℝ => m p.1 p.2) Q := by
  refine (cont_of_axis h.m_cont h.m_ax0 h.m_ax (fun _ _ hu huv => lo_m_v h hu huv) (fun V => ?_)).1
  rcases lt_or_ge V 1 with hV | hV
  · exact ⟨0, fun u v hu huv hv => absurd (hu.trans (huv.le.trans hv)) (not_le.2 hV)⟩
  obtain ⟨CP, hP⟩ := bdd_of_cont (lo_PQ h) V
  obtain ⟨CL, hL⟩ := bdd_of_cont (lo_lamQ h) V
  obtain ⟨Λ, hΛ, hl⟩ := h.bdd2 1 V le_rfl hV
  have hCP : 0 ≤ CP := (abs_nonneg _).trans (hP 1 1 le_rfl le_rfl hV)
  have hCL : 0 ≤ CL := (abs_nonneg _).trans (hL 1 1 le_rfl le_rfl hV)
  refine ⟨(CP + CL * (CP * Λ)) ^ 2 * Λ, fun u v hu huv hv => ?_⟩
  have hlow : ∀ y, u ≤ y → y ≤ V → Λ⁻¹ ≤ lam u y := fun y hy hyV =>
    hl (u, y) ⟨⟨hu, hy.trans hyV⟩, ⟨hy, hyV⟩⟩
  have hr := lo_r_pos h hu huv
  have hphi : |φ u v| ≤ CP * Λ := by
    obtain ⟨c1, hc1, e1⟩ := lo_mvt_r h hu huv
    obtain ⟨c2, hc2, e2⟩ := lo_mvt_P h hu huv
    have h3 := hlow c1 hc1.1.le (hc1.2.le.trans hv)
    have h4 := hP u c2 hu hc2.1.le (hc2.2.le.trans hv)
    have h5 := sub_pos.2 huv
    have h6 : r u v * |φ u v| ≤ CP * (v - u) := by
      have h10 : r u v * |φ u v| = |r u v * φ u v| := by rw [abs_mul, abs_of_pos hr]
      rw [h10, e2, abs_mul, abs_of_pos h5]
      exact mul_le_mul_of_nonneg_right h4 h5.le
    have h7 : Λ⁻¹ * (v - u) ≤ r u v := by rw [e1]; exact mul_le_mul_of_nonneg_right h3 h5.le
    have h8 : Λ⁻¹ * (v - u) * |φ u v| ≤ CP * (v - u) := (mul_le_mul_of_nonneg_right h7 (abs_nonneg _)).trans h6
    have h9 : Λ⁻¹ * |φ u v| ≤ CP := by
      refine le_of_mul_le_mul_right (a := v - u) ?_ h5
      calc Λ⁻¹ * |φ u v| * (v - u) = Λ⁻¹ * (v - u) * |φ u v| := by ring
        _ ≤ CP * (v - u) := h8
    calc |φ u v| = Λ * (Λ⁻¹ * |φ u v|) := by field_simp
      _ ≤ Λ * CP := mul_le_mul_of_nonneg_left h9 hΛ.le
      _ = CP * Λ := mul_comm _ _
  have hf := lo_f_pos h hu huv
  have hf1 : 1 - 2 * m u v / r u v ≤ 1 := by
    have : 0 ≤ 2 * m u v / r u v := div_nonneg (mul_nonneg two_pos.le (lo_m_nonneg h hu huv)) hr.le
    linarith
  have hlam := lo_lam_pos h hu huv.le
  have e : (1 - 2 * m u v / r u v) * r u v ^ 2 * ((P u v - lam u v * φ u v) / r u v) ^ 2 / (2 * lam u v) =
      (1 - 2 * m u v / r u v) * (P u v - lam u v * φ u v) ^ 2 * (lam u v)⁻¹ / 2 := by
    generalize 1 - 2 * m u v / r u v = F
    field_simp
  rw [e]
  have h1 : |P u v - lam u v * φ u v| ≤ CP + CL * (CP * Λ) := by
    refine (abs_sub _ _).trans (add_le_add (hP u v hu huv.le hv) ?_)
    rw [abs_mul]
    exact mul_le_mul (hL u v hu huv.le hv) hphi (abs_nonneg _) hCL
  have h2 : (P u v - lam u v * φ u v) ^ 2 ≤ (CP + CL * (CP * Λ)) ^ 2 := sq_le_sq' (abs_le.1 h1).1 (abs_le.1 h1).2
  have h3 : (lam u v)⁻¹ ≤ Λ := by
    rw [inv_le_comm₀ hlam hΛ]; exact hlow v huv.le hv
  rw [abs_of_nonneg (by positivity)]
  have h4 : (1 - 2 * m u v / r u v) * (P u v - lam u v * φ u v) ^ 2 * (lam u v)⁻¹ ≤ 1 * (CP + CL * (CP * Λ)) ^ 2 * Λ := by
    gcongr
  have h5 : 0 ≤ (CP + CL * (CP * Λ)) ^ 2 * Λ := by positivity
  linarith

/-- (a): every `C¹` solution on `Q` in the sense of Luk-Oh, Def. 2.2, is a `C1Solution`. -/
def toProject : C1Solution where
  φ := φ
  r := r
  m := m
  lam := lam
  nu := nu
  P := P
  W := W
  lam_u := fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => lam p.1 p.2) Q (u, v) (1, 0)
  lam_v := fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => lam p.1 p.2) Q (u, v) (0, 1)
  nu_u := fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => nu p.1 p.2) Q (u, v) (1, 0)
  nu_v := fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => nu p.1 p.2) Q (u, v) (0, 1)
  P_u := fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => P p.1 p.2) Q (u, v) (1, 0)
  P_v := fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => P p.1 p.2) Q (u, v) (0, 1)
  W_u := fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => W p.1 p.2) Q (u, v) (1, 0)
  W_v := fun u v => fderivWithin ℝ (fun p : ℝ × ℝ => W p.1 p.2) Q (u, v) (0, 1)
  φ_u := fun u v => (W u v - nu u v * φ u v) / r u v
  φ_v := fun u v => (P u v - lam u v * φ u v) / r u v
  r_C1 := ⟨(lo_r h).1, lo_nuQ h, lo_lamQ h, h.h_nu, fun _ _ hu huv => lo_rv h hu huv⟩
  lam_C1 := C1_of_contDiffOn (contDiffOn_Q h.lam_C1)
  nu_C1 := C1_of_contDiffOn (contDiffOn_Q h.nu_C1)
  rφ_C1 := ⟨(lo_rφ h).1, lo_WQ h, lo_PQ h, h.h_W, fun _ _ hu huv => lo_Pv h hu huv⟩
  P_C1 := C1_of_contDiffOn (contDiffOn_Q h.P_C1)
  W_C1 := C1_of_contDiffOn (contDiffOn_Q h.W_C1)
  m_cont := lo_m h
  hφ_u := fun _ _ hu huv => lo_φ_u h hu huv
  hφ_v := fun _ _ hu huv => lo_φ_v h hu huv
  r_centre := h.r_ax0
  m_centre := h.m_ax0
  lam_pos := fun _ _ hu huv => lo_lam_pos h hu huv
  nu_neg := fun u v hu huv => by
    rcases huv.eq_or_lt with he | hl
    · subst he; rw [lo_nu_centre h hu]; exact neg_neg_of_pos (lo_lam_pos h hu le_rfl)
    · exact lo_nu_neg h hu hl
  mu_lt := fun u v hu huv => by have := lo_f_pos h hu huv; linarith
  eq_lam := fun u v hu huv => ((C1_of_contDiffOn (contDiffOn_Q h.lam_C1)).deriv_u u v hu huv).unique (h.eq_lam u v hu huv)
  eq_nu := fun u v hu huv => ((C1_of_contDiffOn (contDiffOn_Q h.nu_C1)).deriv_v u v hu huv).unique (lo_eq_nu h hu huv)
  eq_m_u := fun _ _ hu huv => lo_m_u h hu huv
  eq_m_v := fun _ _ hu huv => lo_m_v h hu huv
  eq_φ := fun u v hu huv => by
    refine ((C1_of_contDiffOn (contDiffOn_Q h.P_C1)).deriv_u u v hu huv).unique
      ((h.eq_φ u v hu huv).congr_deriv ?_)
    ring

/-- (T1) in literal form: hypotheses = Def. 2.2 on `Q`, `v = 2r+1` on `C_1`, Def. 2.9 with `ω > 1/2`; conclusions = negation of
Def. 3.12, Def. 2.4 (2), (3) with `R = ∞`, and the gap. Only `φ, r, m` and their derivatives occur in the conclusions. -/
theorem literal_T1 (hn : ∀ v, 1 ≤ v → v = 2 * r 1 v + 1) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : ∃ I : ℝ, ∀ v, 1 < v → (1 + r 1 v) ^ ω * |Dv (fun u v => r u v * φ u v) 1 v| +
      (1 + r 1 v) ^ (ω + 1) * |Dv (Dv (fun u v => r u v * φ u v)) 1 v| ≤ I) :
    ¬ BlowUpLit φ r ∧ BVScatLit φ r m ∧ ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * m u v / r u v := by
  have hN : (toProject h).Normalised := by
    -- on `v > 1` by differentiation, at `v = 1` by continuity
    have h1 : ∀ v, 1 < v → lam 1 v = 1 / 2 := by
      intro v hv
      have a1 : HasDerivAt (fun y : ℝ => (y - 1) / 2) (1 / 2) v := ((hasDerivAt_id v).sub_const 1).div_const 2
      refine (lo_rv h le_rfl hv).unique (a1.congr_of_eventuallyEq ?_)
      filter_upwards [lt_mem_nhds hv] with y hy
      have := hn y hy.le; linarith
    intro v hv
    rcases hv.eq_or_lt with he | hl
    · subst he
      have hc : ContinuousWithinAt (fun y : ℝ => lam 1 y) (Ioi 1) 1 :=
        ((lo_lamQ h) (1, 1) ⟨le_rfl, le_rfl⟩).comp (f := fun y : ℝ => ((1, y) : ℝ × ℝ))
          (by fun_prop) (fun y hy => ⟨le_rfl, le_of_lt hy⟩)
      have h2 : Tendsto (fun y : ℝ => lam 1 y) (𝓝[>] 1) (𝓝 (1 / 2)) :=
        tendsto_const_nhds.congr' (by filter_upwards [self_mem_nhdsWithin] with y hy using (h1 y hy).symm)
      exact tendsto_nhds_unique hc.tendsto h2
    · exact h1 v hl
  have hAF : (toProject h).AsympFlat ω := by
    obtain ⟨I, hI⟩ := hA
    refine ⟨max I (max |(toProject h).P 1 1| |(toProject h).P_v 1 1|), fun v hv => ?_⟩
    rcases hv.eq_or_lt with he | hl
    · subst he
      have : (toProject h).r 1 1 = 0 := h.r_ax0 1 le_rfl
      rw [this, add_zero, Real.one_rpow, Real.one_rpow, one_mul, one_mul]
      exact ⟨(le_max_left _ _).trans (le_max_right _ _), (le_max_right _ _).trans (le_max_right _ _)⟩
    · have h1 := hI v hl
      have e1 : Dv (fun u v => r u v * φ u v) 1 v = (toProject h).P 1 v := Dv_rφ (toProject h) le_rfl hl
      have e2 : Dv (Dv (fun u v => r u v * φ u v)) 1 v = (toProject h).P_v 1 v := DvDv_rφ (toProject h) le_rfl hl
      rw [e1, e2] at h1
      have hr : 0 ≤ r 1 v := (lo_r_pos h le_rfl hl).le
      have p1 : 0 ≤ (1 + r 1 v) ^ ω * |(toProject h).P 1 v| := by positivity
      have p2 : 0 ≤ (1 + r 1 v) ^ (ω + 1) * |(toProject h).P_v 1 v| := by positivity
      exact ⟨le_max_of_le_left (by linarith : (1 + r 1 v) ^ ω * |(toProject h).P 1 v| ≤ I),
        le_max_of_le_left (by linarith : (1 + r 1 v) ^ (ω + 1) * |(toProject h).P_v 1 v| ≤ I)⟩
  obtain ⟨h1, h2, h3⟩ := no_blow_up_at_infinity (toProject h) hN hω hAF
  exact ⟨fun hb => h1 ((blowsUp_iff (toProject h)).2 hb), (bvScat_iff (toProject h)).1 h2, h3⟩

end

end ScalarCollapse.Check
