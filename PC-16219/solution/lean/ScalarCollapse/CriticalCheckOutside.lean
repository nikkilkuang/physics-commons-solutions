import ScalarCollapse.CriticalMain

/-!
# Check: values outside of the domain do not matter (characteristic data)

The fields of a `Development` are functions on the whole plane. The properties used in the theorem
about critical solutions do not depend on their values outside of the domain `D`.

Written by the referee of `reviews/review48_lean_critical_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.unusedVariables false
noncomputable section

namespace ScalarCollapse.CriticalCheckOutside

/-- The two developments have the same domain and the same functions on it. Nothing is said about
the values outside of the domain. -/
structure Agree (S S' : Development) : Prop where
  D : S'.D = S.D
  r : ∀ u v, (u, v) ∈ S.D → S'.r u v = S.r u v
  m : ∀ u v, (u, v) ∈ S.D → S'.m u v = S.m u v
  lam : ∀ u v, (u, v) ∈ S.D → S'.lam u v = S.lam u v
  nu : ∀ u v, (u, v) ∈ S.D → S'.nu u v = S.nu u v
  P : ∀ u v, (u, v) ∈ S.D → S'.P u v = S.P u v
  P_v : ∀ u v, (u, v) ∈ S.D → S'.P_v u v = S.P_v u v
  lam_v : ∀ u v, (u, v) ∈ S.D → S'.lam_v u v = S.lam_v u v

variable {S S' : Development}

lemma Agree.symm (h : Agree S S') : Agree S' S := by
  refine ⟨h.D.symm, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> intro u v huv <;> rw [h.D] at huv
  · exact (h.r u v huv).symm
  · exact (h.m u v huv).symm
  · exact (h.lam u v huv).symm
  · exact (h.nu u v huv).symm
  · exact (h.P u v huv).symm
  · exact (h.P_v u v huv).symm
  · exact (h.lam_v u v huv).symm

lemma Agree.a (h : Agree S S') {u v : ℝ} (huv : (u, v) ∈ S.D) : S'.a u v = S.a u v := by
  unfold Development.a
  rw [h.P u v huv, h.P_v u v huv, h.lam u v huv, h.lam_v u v huv]

lemma Agree.maximal (h : Agree S S') (hS : S.Maximal) : S'.Maximal := by
  intro u1 v1 h1 h2 h3 ⟨C, h4⟩
  rw [h.D] at h3 ⊢
  exact hS u1 v1 h1 h2 h3 ⟨C, fun u v a b c d => by
    rw [← h.a (h3 u v a b c d)]; exact h4 u v a b c d⟩

lemma Agree.normalised (h : Agree S S') (hS : S.Normalised) : S'.Normalised := fun v hv => by
  rw [h.lam 1 v (S.D_init v hv)]; exact hS v hv

lemma Agree.asympFlat (h : Agree S S') {ω I : ℝ} (hS : S.AsympFlatWith ω I) :
    S'.AsympFlatWith ω I := fun v hv => by
  have := S.D_init v hv
  rw [h.r 1 v this, h.P 1 v this, h.P_v 1 v this]
  exact hS v hv

lemma Agree.complete (h : Agree S S') (hS : S.IngoingComplete) : S'.IngoingComplete := by
  rw [Development.ingoingComplete_iff] at hS ⊢
  rw [h.D, hS]

lemma Agree.naked (h : Agree S S') {us : ℝ} (hS : S.NakedSingularity us) :
    S'.NakedSingularity us := by
  have hmem : ∀ {u v : ℝ}, 1 ≤ u → u < us → u ≤ v → (u, v) ∈ S.D := fun h1 h2 h3 => by
    rw [hS.domain]; exact ⟨h1, h2, h3⟩
  refine ⟨hS.one_lt, by rw [h.D]; exact hS.domain, fun u v huv hlt => ?_, fun u h1 h2 => ?_, ?_,
    fun C ε hε => ?_⟩
  · rw [h.D] at huv
    rw [h.r u v huv, h.m u v huv]
    exact hS.gap u v huv hlt
  · refine (hS.r_infty u h1 h2).congr' ?_
    filter_upwards [eventually_ge_atTop u] with v hv
    exact (h.r u v (hmem h1 h2 hv)).symm
  · obtain ⟨T, hT⟩ := hS.bondi
    refine ⟨T, fun u v h1 h2 h3 => ?_⟩
    refine le_trans (le_of_eq ?_) (hT u v h1 h2 h3)
    refine intervalIntegral.integral_congr (fun x hx => ?_)
    rw [uIcc_of_le h1] at hx
    have hx' : (x, v) ∈ S.D := hmem hx.1 (hx.2.trans_lt h2) (hx.2.trans h3.le)
    show S'.gamma x v = S.gamma x v
    unfold Development.gamma
    rw [h.nu x v hx', h.m x v hx', h.r x v hx']
  · obtain ⟨u, v, a1, a2, a3, a4, a5⟩ := hS.curvature C ε hε
    refine ⟨u, v, by rw [h.D]; exact a1, a2, a3, a4, ?_⟩
    rw [h.r u v a1, h.m u v a1]
    exact a5

/-- The same for continuous dependence of a family. -/
lemma contDep_agree {S S' : ℝ → Development} (h : ∀ t, Agree (S t) (S' t)) {t0 : ℝ}
    (hS : ContDepAt S t0) : ContDepAt S' t0 := by
  intro u0 v0 h0 ε hε
  rw [(h t0).D] at h0
  filter_upwards [hS u0 v0 h0 ε hε] with t ht
  refine ⟨by rw [(h t).D]; exact ht.1, fun u v a b c d => ?_⟩
  have h1 : (u, v) ∈ (S t).D := (S t).D_past u0 v0 u v ht.1 a b c d
  have h2 : (u, v) ∈ (S t0).D := (S t0).D_past u0 v0 u v h0 a b c d
  rw [(h t).r u v h1, (h t0).r u v h2, (h t).m u v h1, (h t0).m u v h2, (h t).a h1, (h t0).a h2]
  exact ht.2 u v a b c d

end ScalarCollapse.CriticalCheckOutside
