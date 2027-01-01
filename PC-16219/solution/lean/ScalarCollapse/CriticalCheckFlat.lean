import ScalarCollapse.CriticalMain

/-!
# Check: flat space, and why maximality is needed (characteristic data)

Flat space is a maximal development; flat space without `{u ≥ us}` is not, and it is not a
`NakedSingularity`, because its curvature is bounded. `jump_family`: a family that jumps from flat
space to a part of it satisfies all hypotheses of `critical_naked_singularity` except `Maximal`, and
the conclusion is false.

Written by the referee of `reviews/review48_lean_critical_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.unusedVariables false
set_option linter.deprecated false
noncomputable section

namespace ScalarCollapse.CriticalCheckFlat

/-- Flat space on a domain `D`. -/
def flatOn (D : Set (ℝ × ℝ)) (h1 : D ⊆ Q) (h2 : ∀ v, 1 ≤ v → ((1 : ℝ), v) ∈ D)
    (h3 : ∀ u v u' v', (u, v) ∈ D → 1 ≤ u' → u' ≤ u → u' ≤ v' → v' ≤ v → (u', v') ∈ D)
    (h4 : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D) : Development where
  D := D
  D_sub := h1
  D_init := h2
  D_past := h3
  D_open := h4
  φ := fun _ _ => 0
  r := fun u v => (v - u) / 2
  m := fun _ _ => 0
  lam := fun _ _ => 1 / 2
  nu := fun _ _ => -(1 / 2)
  P := fun _ _ => 0
  W := fun _ _ => 0
  lam_u := fun _ _ => 0
  lam_v := fun _ _ => 0
  nu_u := fun _ _ => 0
  nu_v := fun _ _ => 0
  P_u := fun _ _ => 0
  P_v := fun _ _ => 0
  W_u := fun _ _ => 0
  W_v := fun _ _ => 0
  φ_u := fun _ _ => 0
  φ_v := fun _ _ => 0
  r_C1 := by
    refine ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => ?_, fun u v _ _ => ?_⟩
    · exact (((hasDerivAt_id u).const_sub v).div_const 2).congr_deriv (by norm_num)
    · exact (((hasDerivAt_id v).sub_const u).div_const 2).congr_deriv (by norm_num)
  lam_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ => hasDerivAt_const _ _⟩
  nu_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ => hasDerivAt_const _ _⟩
  rφ_C1 := by
    refine ⟨by simpa using continuousOn_const, by fun_prop, by fun_prop, fun u v _ _ _ => ?_, fun u v _ _ => ?_⟩
    · simpa using hasDerivAt_const u (0 : ℝ)
    · simpa using hasDerivAt_const v (0 : ℝ)
  P_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ => hasDerivAt_const _ _⟩
  W_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ => hasDerivAt_const _ _⟩
  m_cont := by fun_prop
  hφ_u := fun u v _ _ _ => hasDerivAt_const _ _
  hφ_v := fun u v _ _ => hasDerivAt_const _ _
  r_centre := fun u _ => by simp
  m_centre := fun u _ => rfl
  lam_pos := fun u v _ => by norm_num
  nu_neg := fun u v _ => by norm_num
  mu_lt := fun u v _ _ => by simp
  eq_lam := fun u v _ _ _ => by simp
  eq_nu := fun u v _ _ => by simp
  eq_m_u := fun u v _ _ _ => by simpa using hasDerivAt_const u (0 : ℝ)
  eq_m_v := fun u v _ _ => by simpa using hasDerivAt_const v (0 : ℝ)
  eq_φ := fun u v _ _ _ => by simp

/-- Minkowski space. -/
def flat : Development := flatOn Q Subset.rfl (fun v hv => ⟨le_rfl, hv⟩)
  (fun _ _ u' v' _ h1 _ h3 _ => ⟨h1, h3⟩) (fun _ _ => eventually_mem_nhdsWithin)

/-- The part `{u < us}` of Minkowski space. -/
def flatTrunc (us : ℝ) (hus : 1 < us) : Development :=
  flatOn {p | 1 ≤ p.1 ∧ p.1 < us ∧ p.1 ≤ p.2} (fun p hp => ⟨hp.1, hp.2.2⟩)
    (fun v hv => ⟨le_rfl, hus, hv⟩)
    (fun u v u' v' h h1 h2 h3 _ => ⟨h1, lt_of_le_of_lt h2 h.2.1, h3⟩)
    (fun p hp => by
      have h1 : ∀ᶠ q : ℝ × ℝ in 𝓝[Q] p, q.1 < us :=
        nhdsWithin_le_nhds ((continuous_fst.tendsto p).eventually (gt_mem_nhds hp.2.1))
      filter_upwards [h1, self_mem_nhdsWithin] with q hq hQ
      exact ⟨hQ.1, hq, hQ.2⟩)

/-! ### flat space satisfies all conditions -/

example : flat.IngoingComplete := flat.ingoingComplete_iff.2 rfl

lemma flat_maximal : flat.Maximal := fun _ _ h1 h2 _ _ => ⟨h1.le, h2⟩

lemma flat_normalised : flat.Normalised := fun _ _ => rfl

lemma flat_af (ω : ℝ) : flat.AsympFlatWith ω 0 := fun v _ => by
  constructor <;> simp [flat, flatOn]

/-- The constant family depends continuously on the parameter (any `Development`). -/
lemma contDep_const (S : Development) (t0 : ℝ) : ContDepAt (fun _ => S) t0 := by
  intro u0 v0 h ε hε
  refine Eventually.of_forall (fun t => ⟨h, fun u v _ _ _ _ => ?_⟩)
  simp [hε.le]

/-! ### the truncated flat space -/

variable {us : ℝ} (hus : 1 < us)

lemma trunc_not_complete : ¬ (flatTrunc us hus).IngoingComplete := by
  rw [(flatTrunc us hus).ingoingComplete_iff]
  intro h
  have h1 : (us, us) ∈ Q := ⟨hus.le, le_rfl⟩
  rw [← h] at h1
  exact lt_irrefl _ h1.2.1

/-- It is not maximal: the property `Maximal` sees that something is missing. -/
lemma trunc_not_maximal : ¬ (flatTrunc us hus).Maximal := by
  intro h
  have h1 := h us us hus le_rfl (fun u v a b c d => ⟨a, b, c⟩)
    ⟨0, fun u v _ _ _ _ => by simp [Development.a, flatTrunc, flatOn]⟩
  exact lt_irrefl _ h1.2.1

/-- All fields of `NakedSingularity` except the curvature hold for the truncated flat space. -/
lemma trunc_fields : (∀ u v, (u, v) ∈ (flatTrunc us hus).D → u < v →
      gStar ≤ 1 - 2 * (flatTrunc us hus).m u v / (flatTrunc us hus).r u v) ∧
    (∀ u, 1 ≤ u → u < us → Tendsto (fun v => (flatTrunc us hus).r u v) atTop atTop) ∧
    (∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v →
      ∫ x in (1 : ℝ)..u, (flatTrunc us hus).gamma x v ≤ T) := by
  refine ⟨fun u v _ _ => ?_, fun u _ _ => ?_, ⟨us / 2, fun u v h1 h2 _ => ?_⟩⟩
  · have := gStar_lt_one
    simp [flatTrunc, flatOn]
    linarith
  · show Tendsto (fun v : ℝ => (v - u) / 2) atTop atTop
    exact (tendsto_atTop_add_const_right atTop (-u) tendsto_id).atTop_div_const (by norm_num)
  · have h3 : ∀ x, (flatTrunc us hus).gamma x v = 1 / 2 := fun x => by
      simp [Development.gamma, flatTrunc, flatOn]
    simp only [h3, intervalIntegral.integral_const, smul_eq_mul]
    linarith

/-- But it is not a `NakedSingularity`, because its curvature is bounded. -/
lemma trunc_not_naked (us' : ℝ) : ¬ (flatTrunc us hus).NakedSingularity us' := by
  intro h
  obtain ⟨u, v, _, _, _, _, h5⟩ := h.curvature 0 1 one_pos
  simp [flatTrunc, flatOn] at h5

/-! ### the jump family: `Maximal` cannot be dropped -/

/-- Minkowski space for `t < 1/2`, its part `{u < 2}` for `t ≥ 1/2`. -/
def jump (t : ℝ) : Development := if t < 1 / 2 then flat else flatTrunc 2 one_lt_two

lemma jump_fields (t : ℝ) : (jump t).r = flat.r ∧ (jump t).m = flat.m ∧ (jump t).a = flat.a ∧
    (jump t).P = flat.P ∧ (jump t).P_v = flat.P_v ∧ (jump t).lam = flat.lam := by
  unfold jump
  split_ifs
  · exact ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩
  · exact ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

lemma jump_contDep (t0 : ℝ) : ContDepAt jump t0 := by
  intro u0 v0 h ε hε
  have h2 : ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, (u0, v0) ∈ (jump t).D := by
    by_cases ht : t0 < 1 / 2
    · filter_upwards [nhdsWithin_le_nhds (gt_mem_nhds ht)] with t ht'
      have h1 : jump t = flat := if_pos ht'
      have h3 : jump t0 = flat := if_pos ht
      rw [h1, ← h3]
      exact h
    · refine Eventually.of_forall (fun t => ?_)
      have h3 : jump t0 = flatTrunc 2 one_lt_two := if_neg ht
      rw [h3] at h
      by_cases ht' : t < 1 / 2
      · have h1 : jump t = flat := if_pos ht'
        rw [h1]
        exact ⟨h.1, h.2.2⟩
      · have h1 : jump t = flatTrunc 2 one_lt_two := if_neg ht'
        rw [h1]
        exact h
  filter_upwards [h2] with t ht
  refine ⟨ht, fun u v _ _ _ _ => ?_⟩
  obtain ⟨a1, a2, a3, -⟩ := jump_fields t
  obtain ⟨b1, b2, b3, -⟩ := jump_fields t0
  rw [a1, a2, a3, b1, b2, b3]
  simp [hε.le]

/-- All hypotheses of `critical_naked_singularity` except `Maximal` hold for the jump family, but
no member of the family is a naked singularity. So the hypothesis `Maximal` is necessary and the
other ones (with `h0` and `h1`) do not contradict each other. -/
theorem jump_family :
    (∀ t ∈ Icc (0 : ℝ) 1, ContDepAt jump t) ∧ (∀ t ∈ Icc (0 : ℝ) 1, (jump t).Normalised) ∧
    (∀ t ∈ Icc (0 : ℝ) 1, (jump t).AsympFlatWith 1 0) ∧ (jump 0).IngoingComplete ∧
    ¬ (jump 1).IngoingComplete ∧ ∀ t us, ¬ (jump t).NakedSingularity us := by
  refine ⟨fun t _ => jump_contDep t, fun t _ v _ => ?_, fun t _ v hv => ?_, ?_, ?_, ?_⟩
  · rw [(jump_fields t).2.2.2.2.2]; rfl
  · obtain ⟨a1, -, -, a4, a5, -⟩ := jump_fields t
    rw [a1, a4, a5]
    exact flat_af 1 v hv
  · have h : jump 0 = flat := if_pos (by norm_num)
    rw [h]
    exact flat.ingoingComplete_iff.2 rfl
  · have h : jump 1 = flatTrunc 2 one_lt_two := if_neg (by norm_num)
    rw [h]
    exact trunc_not_complete one_lt_two
  · intro t us h
    obtain ⟨u, v, _, _, _, _, h5⟩ := h.curvature 0 1 one_pos
    rw [(jump_fields t).2.1] at h5
    simp [flat, flatOn] at h5

end ScalarCollapse.CriticalCheckFlat
