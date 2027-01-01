import ScalarCollapse.CauchyCritMain

/-!
# Check: flat space, and why both extension principles are needed (Cauchy data)

Flat space satisfies `CauchyDev.Maximal`; two parts of flat space violate one of its two conditions
each. `jump_family`: a family that jumps from flat space to a part of it satisfies all hypotheses of
`CauchyDev.critical_naked_singularity` except `Maximal`, and the conclusion is false.

Written by the referee of `reviews/review48_lean_critical_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.unusedVariables false
set_option linter.deprecated false
noncomputable section

namespace ScalarCollapse.CauchyCritCheckFlat

/-- Flat space on a domain `D ⊆ E`. -/
def flatOn (D : Set (ℝ × ℝ)) (h1 : D ⊆ E) (h2 : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (h3 : ∀ u v u' v', (u, v) ∈ D → (u', v') ∈ E → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (h4 : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D) : CauchyDev where
  D := D
  D_sub := h1
  D_init := h2
  D_past := h3
  D_open := h4
  r := fun u v => (v - u) / 2
  φ := fun _ _ => 0
  Om := fun _ _ => 1
  lam := fun _ _ => 1 / 2
  nu := fun _ _ => -(1 / 2)
  ruv := fun _ _ => 0
  lamv := fun _ _ => 0
  nuu := fun _ _ => 0
  φu := fun _ _ => 0
  φv := fun _ _ => 0
  φuu := fun _ _ => 0
  φuv := fun _ _ => 0
  φvv := fun _ _ => 0
  Omu := fun _ _ => 0
  Omv := fun _ _ => 0
  r_C1 := by
    refine ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => ?_, fun u v _ _ _ => ?_⟩
    · exact (((hasDerivAt_id u).const_sub v).div_const 2).congr_deriv (by norm_num)
    · exact (((hasDerivAt_id v).sub_const u).div_const 2).congr_deriv (by norm_num)
  lam_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ _ => hasDerivAt_const _ _⟩
  nu_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ _ => hasDerivAt_const _ _⟩
  φ_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ _ => hasDerivAt_const _ _⟩
  φu_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ _ => hasDerivAt_const _ _⟩
  φv_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ _ => hasDerivAt_const _ _⟩
  Om_C1 := ⟨by fun_prop, by fun_prop, by fun_prop, fun u v _ _ _ => hasDerivAt_const _ _,
    fun u v _ _ _ => hasDerivAt_const _ _⟩
  Om_pos := fun _ _ _ => one_pos
  Om_init := fun _ _ => rfl
  r_centre := fun u _ => by simp
  r_pos := fun u v _ h => by linarith
  eq_uv := fun u v _ => by norm_num
  eq_uu := fun u v _ => by simp
  eq_vv := fun u v _ => by simp
  eq_φ := fun u v _ => by simp

lemma mem_E {u v : ℝ} : (u, v) ∈ E ↔ 0 ≤ u + v ∧ u ≤ v := Iff.rfl

/-- Minkowski space. -/
def flat : CauchyDev := flatOn E Subset.rfl (fun s hs => ⟨by simp, by simp; linarith⟩)
  (fun _ _ _ _ _ h _ _ => h) (fun _ _ => eventually_mem_nhdsWithin)

/-- The part `{u < us}` of Minkowski space, `us > 0`. -/
def cutCentre (us : ℝ) (hus : 0 < us) : CauchyDev :=
  flatOn {p | p ∈ E ∧ p.1 < us} (fun p hp => hp.1)
    (fun s hs => ⟨⟨by simp, by simp; linarith⟩, by show -s < us; linarith⟩)
    (fun u v u' v' h h1 h2 _ => ⟨h1, lt_of_le_of_lt h2 h.2⟩)
    (fun p hp => by
      have h1 : ∀ᶠ q : ℝ × ℝ in 𝓝[E] p, q.1 < us :=
        nhdsWithin_le_nhds ((continuous_fst.tendsto p).eventually (gt_mem_nhds hp.2))
      filter_upwards [h1, self_mem_nhdsWithin] with q hq hQ
      exact ⟨hQ, hq⟩)

/-- Minkowski space without the causal future of the point `(a, b)`, `a < b`, `0 < a + b`. -/
def cutOff (a b : ℝ) (hab : 0 < a + b) : CauchyDev :=
  flatOn {p | p ∈ E ∧ (p.1 < a ∨ p.2 < b)} (fun p hp => hp.1)
    (fun s hs => ⟨⟨by simp, by simp; linarith⟩, by
      show -s < a ∨ s < b
      by_contra h
      push Not at h
      linarith [h.1, h.2]⟩)
    (fun u v u' v' h h1 h2 h3 => ⟨h1, h.2.imp (fun h => lt_of_le_of_lt h2 h)
      (fun h => lt_of_le_of_lt h3 h)⟩)
    (fun p hp => by
      have h1 : ∀ᶠ q : ℝ × ℝ in 𝓝[E] p, q.1 < a ∨ q.2 < b := by
        rcases hp.2 with h | h
        · filter_upwards [nhdsWithin_le_nhds
            ((continuous_fst.tendsto p).eventually (gt_mem_nhds h))] with q hq
          exact Or.inl hq
        · filter_upwards [nhdsWithin_le_nhds
            ((continuous_snd.tendsto p).eventually (gt_mem_nhds h))] with q hq
          exact Or.inr hq
      filter_upwards [h1, self_mem_nhdsWithin] with q hq hQ
      exact ⟨hQ, hq⟩)

/-! ### flat space satisfies all conditions -/

lemma flat_complete : flat.Complete := by
  refine ⟨fun u v0 h C => ⟨v0 + |C| + 1, ?_, ?_, ?_⟩, fun v hv hn => ?_⟩
  · have := abs_nonneg C
    linarith
  · have h1 : (u, v0) ∈ E := h
    have := abs_nonneg C
    exact ⟨by have := h1.1; show 0 ≤ u + (v0 + |C| + 1); simp only at this; linarith,
      by have := h1.2; show u ≤ v0 + |C| + 1; simp only at this; linarith⟩
  · have h2 : ∀ y, flat.Om u y = 1 := fun y => rfl
    simp only [h2, intervalIntegral.integral_const, smul_eq_mul, mul_one]
    have := le_abs_self C
    linarith
  · exact absurd (show (v, v) ∈ E from ⟨by show 0 ≤ v + v; linarith, le_rfl⟩) hn

lemma flat_maximal : flat.Maximal :=
  ⟨fun u1 v1 h _ _ => h, fun u1 h _ _ => ⟨by show 0 ≤ u1 + u1; linarith, le_rfl⟩⟩

lemma flat_al (D h1 h2 h3 h4) (u v : ℝ) : (flatOn D h1 h2 h3 h4).al u v = 0 := by
  simp [CauchyDev.al, flatOn]

lemma flat_af (D h1 h2 h3 h4) (ω : ℝ) : (flatOn D h1 h2 h3 h4).AsympFlatWith ω 2 1 := by
  intro s hs
  have h5 : (fun t => (flatOn D h1 h2 h3 h4).al (-t) t) = fun _ => 0 := by
    funext t; exact flat_al D h1 h2 h3 h4 _ _
  rw [h5]
  simp [CauchyDev.al, CauchyDev.be, flatOn]
  norm_num

/-- The constant family depends continuously on the parameter (any `CauchyDev`). -/
lemma contDep_const (S : CauchyDev) (t0 : ℝ) : CauchyDev.ContDepAt (fun _ => S) t0 := by
  refine ⟨fun u0 v0 h0 h ε hε => Eventually.of_forall (fun t => ⟨h, fun u v _ _ _ => ?_⟩),
    fun u0 v0 h0 h hl ε hε => Eventually.of_forall (fun t => ⟨h, hl, fun u v _ _ _ _ => ?_⟩)⟩
  · simp [hε.le]
  · simp [hε.le]

/-! ### the two truncations: each one violates exactly one of the two conditions in `Maximal` -/

/-- `off_centre` holds for `{u < us}` (there is no such point). -/
lemma cutCentre_off {us : ℝ} (hus : 0 < us) : ∀ u1 v1, (u1, v1) ∈ E → u1 < v1 →
    (∀ u v, (u, v) ∈ E → u ≤ u1 → v ≤ v1 → (u, v) ≠ (u1, v1) →
      (u, v) ∈ (cutCentre us hus).D ∧ 0 ≤ (cutCentre us hus).lam u v) →
    (u1, v1) ∈ (cutCentre us hus).D := by
  intro u1 v1 h1 h2 h3
  refine ⟨h1, ?_⟩
  by_contra h4
  have h4 : us ≤ u1 := not_lt.1 h4
  have h5 := h3 us us ⟨by show 0 ≤ us + us; linarith, le_rfl⟩ h4 (h4.trans h2.le)
    (fun h => by rw [Prod.mk.injEq] at h; linarith [h.1, h.2])
  exact lt_irrefl _ h5.1.2

lemma cutCentre_not_maximal {us : ℝ} (hus : 0 < us) : ¬ (cutCentre us hus).Maximal := by
  intro h
  have h1 := h.centre us hus (fun u v h1 h2 h3 h4 => ⟨⟨h1, lt_of_le_of_ne h2 (fun h5 => h4 (by
      have h6 : u ≤ v := h1.2
      rw [Prod.mk.injEq]
      exact ⟨h5, le_antisymm h3 (h5 ▸ h6)⟩))⟩, by show (0 : ℝ) < 1 / 2; norm_num⟩)
    ⟨0, fun u v _ _ _ _ => by simp [CauchyDev.da, CauchyDev.al_v, cutCentre, flatOn]⟩
  exact lt_irrefl _ h1.2

/-- `centre` holds for `E \ J⁺(a,b)`, `a < b` (there is no such point). -/
lemma cutOff_centre {a b : ℝ} (hab : 0 < a + b) (hlt : a < b) : ∀ u1, 0 < u1 →
    (∀ u v, (u, v) ∈ E → u ≤ u1 → v ≤ u1 → (u, v) ≠ (u1, u1) →
      (u, v) ∈ (cutOff a b hab).D ∧ 0 < (cutOff a b hab).lam u v) →
    (u1, u1) ∈ (cutOff a b hab).D := by
  intro u1 h1 h2
  refine ⟨⟨by show 0 ≤ u1 + u1; linarith, le_rfl⟩, ?_⟩
  by_contra h
  push Not at h
  have h3 := h2 a b ⟨hab.le, hlt.le⟩ h.1 h.2
    (fun h => by rw [Prod.mk.injEq] at h; linarith [h.1, h.2])
  rcases h3.1.2 with h4 | h4
  · exact lt_irrefl _ h4
  · exact lt_irrefl _ h4

lemma cutOff_not_maximal {a b : ℝ} (hab : 0 < a + b) (hlt : a < b) :
    ¬ (cutOff a b hab).Maximal := by
  intro h
  have h1 := h.off_centre a b ⟨hab.le, hlt.le⟩ hlt (fun u v h1 h2 h3 h4 => ⟨⟨h1, by
      show u < a ∨ v < b
      by_contra h5
      push Not at h5
      exact h4 (by rw [Prod.mk.injEq]; exact ⟨le_antisymm h2 h5.1, le_antisymm h3 h5.2⟩)⟩,
    by show (0 : ℝ) ≤ 1 / 2; norm_num⟩)
  rcases h1.2 with h4 | h4
  · exact lt_irrefl _ h4
  · exact lt_irrefl _ h4

/-- The truncated space is not complete. -/
lemma cutCentre_not_complete {us : ℝ} (hus : 0 < us) : ¬ (cutCentre us hus).Complete := by
  rintro ⟨_, h⟩
  obtain ⟨u, h1, h2⟩ := h us hus.le (fun h => lt_irrefl _ h.2) (us + us)
  have h3 : ∀ y, (cutCentre us hus).Om y us = 1 := fun y => rfl
  simp only [h3, intervalIntegral.integral_const, smul_eq_mul, mul_one] at h2
  have h4 : u < us := h1.2
  linarith

/-! ### the jump family: `Maximal` cannot be dropped -/

/-- Minkowski space for `t < 1/2`, its part `{u < 1}` for `t ≥ 1/2`. -/
def jump (t : ℝ) : CauchyDev := if t < 1 / 2 then flat else cutCentre 1 one_pos

lemma jump_fields (t : ℝ) : (jump t).r = flat.r ∧ (jump t).φ = flat.φ ∧ (jump t).Om = flat.Om ∧
    (jump t).lam = flat.lam ∧ (jump t).nu = flat.nu ∧ (jump t).φu = flat.φu ∧
    (jump t).φv = flat.φv ∧ (jump t).φvv = flat.φvv ∧ (jump t).lamv = flat.lamv := by
  unfold jump
  split_ifs
  · exact ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩
  · exact ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

lemma jump_m (t u v : ℝ) : (jump t).m u v = flat.m u v := by
  obtain ⟨a1, a2, a3, a4, a5, a6, a7, a8, a9⟩ := jump_fields t
  unfold CauchyDev.m
  rw [a1, a3, a4, a5]

lemma jump_da (t u v : ℝ) : (jump t).da u v = flat.da u v := by
  obtain ⟨a1, a2, a3, a4, a5, a6, a7, a8, a9⟩ := jump_fields t
  unfold CauchyDev.da CauchyDev.al_v
  rw [a1, a4, a7, a8, a9]

lemma jump_mem {t0 u0 v0 : ℝ} (h : (u0, v0) ∈ (jump t0).D) :
    ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, (u0, v0) ∈ (jump t).D := by
  by_cases ht : t0 < 1 / 2
  · filter_upwards [nhdsWithin_le_nhds (gt_mem_nhds ht)] with t ht'
    have h1 : jump t = flat := if_pos ht'
    have h3 : jump t0 = flat := if_pos ht
    rw [h1, ← h3]
    exact h
  · refine Eventually.of_forall (fun t => ?_)
    have h3 : jump t0 = cutCentre 1 one_pos := if_neg ht
    rw [h3] at h
    by_cases ht' : t < 1 / 2
    · have h1 : jump t = flat := if_pos ht'
      rw [h1]
      exact h.1
    · have h1 : jump t = cutCentre 1 one_pos := if_neg ht'
      rw [h1]
      exact h

lemma jump_contDep (t0 : ℝ) : CauchyDev.ContDepAt jump t0 := by
  obtain ⟨b1, b2, b3, b4, b5, b6, b7, b8, b9⟩ := jump_fields t0
  refine ⟨fun u0 v0 h0 h ε hε => ?_, fun u0 v0 h0 h hl ε hε => ?_⟩
  · filter_upwards [jump_mem h] with t ht
    obtain ⟨a1, a2, a3, a4, a5, a6, a7, a8, a9⟩ := jump_fields t
    refine ⟨ht, fun u v _ _ _ => ?_⟩
    rw [a1, a2, a3, a4, a5, a6, a7, b1, b2, b3, b4, b5, b6, b7]
    simp [hε.le]
  · filter_upwards [jump_mem h] with t ht
    obtain ⟨a1, a2, a3, a4, a5, a6, a7, a8, a9⟩ := jump_fields t
    refine ⟨ht, fun u v _ _ _ => ?_, fun u v _ _ _ _ => ?_⟩
    · rw [a4]; show (0 : ℝ) < 1 / 2; norm_num
    · rw [jump_m, jump_m, jump_da, jump_da, a1, b1]
      simp [hε.le]

/-- All hypotheses of `CauchyDev.critical_naked_singularity` except `Maximal` hold for the jump
family (and also `Maximal.off_centre`), but no member of the family is a naked singularity. -/
theorem jump_family :
    (∀ t ∈ Icc (0 : ℝ) 1, CauchyDev.ContDepAt jump t) ∧
    (∀ t ∈ Icc (0 : ℝ) 1, (jump t).AsympFlatWith 1 2 1) ∧ (jump 0).Complete ∧
    ¬ (jump 1).Complete ∧ ∀ t us, ¬ (jump t).NakedSingularity us := by
  refine ⟨fun t _ => jump_contDep t, fun t _ => ?_, ?_, ?_, ?_⟩
  · unfold jump
    split_ifs
    · exact flat_af _ _ _ _ _ 1
    · exact flat_af _ _ _ _ _ 1
  · have h : jump 0 = flat := if_pos (by norm_num)
    rw [h]
    exact flat_complete
  · have h : jump 1 = cutCentre 1 one_pos := if_neg (by norm_num)
    rw [h]
    exact cutCentre_not_complete one_pos
  · intro t us h
    obtain ⟨u, v, _, _, _, _, h5⟩ := h.curvature 0 1 one_pos
    rw [jump_m] at h5
    have h6 : flat.m u v = 0 := by
      show (v - u) / 2 / 2 * (1 + 4 * (1 / 2) * -(1 / 2) / 1) = 0
      norm_num
    rw [h6] at h5
    simp at h5

end ScalarCollapse.CauchyCritCheckFlat
