import ScalarCollapse.CauchyCritMain

/-!
# Check: values outside of the domain do not matter (Cauchy data)

The fields of a `CauchyDev` are functions on the whole plane. The properties used in the theorem
about critical solutions do not depend on their values outside of the domain `D`.

Written by the referee of `reviews/review48_lean_critical_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.unusedVariables false
noncomputable section

namespace ScalarCollapse.CauchyCritCheckOutside

/-- The two developments have the same domain and the same functions on it. Nothing is said about
the values outside of the domain. -/
structure Agree (S S' : CauchyDev) : Prop where
  D : S'.D = S.D
  r : ∀ u v, (u, v) ∈ S.D → S'.r u v = S.r u v
  φ : ∀ u v, (u, v) ∈ S.D → S'.φ u v = S.φ u v
  Om : ∀ u v, (u, v) ∈ S.D → S'.Om u v = S.Om u v
  lam : ∀ u v, (u, v) ∈ S.D → S'.lam u v = S.lam u v
  nu : ∀ u v, (u, v) ∈ S.D → S'.nu u v = S.nu u v
  φu : ∀ u v, (u, v) ∈ S.D → S'.φu u v = S.φu u v
  φv : ∀ u v, (u, v) ∈ S.D → S'.φv u v = S.φv u v
  φvv : ∀ u v, (u, v) ∈ S.D → S'.φvv u v = S.φvv u v
  lamv : ∀ u v, (u, v) ∈ S.D → S'.lamv u v = S.lamv u v

variable {S S' : CauchyDev}

lemma Agree.m (h : Agree S S') {u v : ℝ} (huv : (u, v) ∈ S.D) : S'.m u v = S.m u v := by
  unfold CauchyDev.m
  rw [h.r u v huv, h.lam u v huv, h.nu u v huv, h.Om u v huv]

lemma Agree.al (h : Agree S S') {u v : ℝ} (huv : (u, v) ∈ S.D) : S'.al u v = S.al u v := by
  unfold CauchyDev.al
  rw [h.r u v huv, h.lam u v huv, h.φ u v huv, h.φv u v huv]

lemma Agree.be (h : Agree S S') {u v : ℝ} (huv : (u, v) ∈ S.D) : S'.be u v = S.be u v := by
  unfold CauchyDev.be
  rw [h.r u v huv, h.nu u v huv, h.φ u v huv, h.φu u v huv]

lemma Agree.da (h : Agree S S') {u v : ℝ} (huv : (u, v) ∈ S.D) : S'.da u v = S.da u v := by
  unfold CauchyDev.da CauchyDev.al_v
  rw [h.r u v huv, h.lam u v huv, h.φv u v huv, h.φvv u v huv, h.lamv u v huv]

lemma Agree.maximal (h : Agree S S') (hS : S.Maximal) : S'.Maximal := by
  refine ⟨fun u1 v1 h1 h2 h3 => ?_, fun u1 h1 h2 h3 => ?_⟩
  · rw [h.D]
    refine hS.off_centre u1 v1 h1 h2 (fun u v a b c d => ?_)
    have h4 := h3 u v a b c d
    rw [h.D] at h4
    exact ⟨h4.1, by rw [← h.lam u v h4.1]; exact h4.2⟩
  · rw [h.D]
    have h2' : ∀ u v, (u, v) ∈ E → u ≤ u1 → v ≤ u1 → (u, v) ≠ (u1, u1) →
        (u, v) ∈ S.D ∧ 0 < S.lam u v := fun u v a b c d => by
      have h4 := h2 u v a b c d
      rw [h.D] at h4
      exact ⟨h4.1, by rw [← h.lam u v h4.1]; exact h4.2⟩
    obtain ⟨C, hC⟩ := h3
    refine hS.centre u1 h1 h2' ⟨C, fun u v a b c d => ?_⟩
    have h5 := h2' u v ⟨by show 0 ≤ u + v; linarith, b⟩ (b.trans c) c d
    rw [← h.da h5.1]
    exact hC u v a b c d

lemma Agree.asympFlat (h : Agree S S') {ω K s0 : ℝ} (hs0 : 1 ≤ s0) (hS : S.AsympFlatWith ω K s0) :
    S'.AsympFlatWith ω K s0 := by
  intro s hs
  have hs1 : 0 < s := by linarith
  have hm := S.D_init s hs1.le
  have hd : deriv (fun t => S'.al (-t) t) s = deriv (fun t => S.al (-t) t) s := by
    refine Filter.EventuallyEq.deriv_eq ?_
    filter_upwards [lt_mem_nhds hs1] with t ht
    exact h.al (S.D_init t ht.le)
  rw [h.lam _ _ hm, h.nu _ _ hm, h.φ _ _ hm, h.al hm, h.be hm, hd]
  exact hS s hs

lemma Agree.complete (h : Agree S S') (hS : S.Complete) : S'.Complete := by
  refine ⟨fun u v0 h0 C => ?_, fun v hv hn C => ?_⟩
  · rw [h.D] at h0
    obtain ⟨v, h1, h2, h3⟩ := hS.1 u v0 h0 C
    refine ⟨v, h1, by rw [h.D]; exact h2, lt_of_lt_of_le h3 (le_of_eq ?_)⟩
    refine intervalIntegral.integral_congr (fun y hy => ?_)
    rw [uIcc_of_le h1] at hy
    have hE : 0 ≤ u + v0 ∧ u ≤ v0 := S.D_sub h0
    exact (h.Om u y (S.D_past u v u y h2 ⟨by show 0 ≤ u + y; linarith [hE.1, hy.1],
      hE.2.trans hy.1⟩ le_rfl hy.2)).symm
  · rw [h.D] at hn
    obtain ⟨u, h1, h2⟩ := hS.2 v hv hn C
    refine ⟨u, by rw [h.D]; exact h1, lt_of_lt_of_le h2 (le_of_eq ?_)⟩
    have hE : 0 ≤ u + v ∧ u ≤ v := S.D_sub h1
    refine intervalIntegral.integral_congr (fun x hx => ?_)
    rw [uIcc_of_le (by linarith [hE.1])] at hx
    exact (h.Om x v (S.D_past u v x v h1 ⟨by show 0 ≤ x + v; linarith [hx.1],
      hx.2.trans hE.2⟩ hx.2 le_rfl)).symm

lemma Agree.naked (h : Agree S S') {us : ℝ} (hS : S.NakedSingularity us) :
    S'.NakedSingularity us := by
  have hmem : ∀ {u v : ℝ}, (u, v) ∈ E → u < us → (u, v) ∈ S.D := fun h1 h2 => by
    rw [hS.domain]; exact ⟨h1, h2⟩
  refine ⟨hS.pos, by rw [h.D]; exact hS.domain, fun u v huv => ?_, fun u v huv h0 hlt => ?_,
    fun u h1 => ?_, ?_, fun C ε hε => ?_⟩
  · rw [h.D] at huv
    rw [h.lam u v huv]
    exact hS.lam_pos u v huv
  · rw [h.D] at huv
    rw [h.r u v huv, h.m huv]
    exact hS.gap u v huv h0 hlt
  · refine (hS.r_infty u h1).congr' ?_
    filter_upwards [eventually_ge_atTop u, eventually_ge_atTop (-u)] with v hv hv'
    exact (h.r u v (hmem ⟨by show 0 ≤ u + v; linarith, hv⟩ h1)).symm
  · obtain ⟨T, hT⟩ := hS.bondi
    refine ⟨T, fun u v h1 h2 h3 => ?_⟩
    refine le_trans (le_of_eq ?_) (hT u v h1 h2 h3)
    refine intervalIntegral.integral_congr (fun x hx => ?_)
    rw [uIcc_of_le h1] at hx
    have hx' : (x, v) ∈ S.D := hmem ⟨by show 0 ≤ x + v; linarith [hx.1], hx.2.trans h3.le⟩
      (hx.2.trans_lt h2)
    rw [h.nu x v hx', h.m hx', h.r x v hx']
  · obtain ⟨u, v, a1, a2, a3, a4, a5⟩ := hS.curvature C ε hε
    refine ⟨u, v, by rw [h.D]; exact a1, a2, a3, a4, ?_⟩
    rw [h.r u v a1, h.m a1]
    exact a5

/-- The same for continuous dependence of a family. -/
lemma contDep_agree {S S' : ℝ → CauchyDev} (h : ∀ t, Agree (S t) (S' t)) {t0 : ℝ}
    (hS : CauchyDev.ContDepAt S t0) : CauchyDev.ContDepAt S' t0 := by
  refine ⟨fun u0 v0 h0 hD ε hε => ?_, fun u0 v0 h0 hD hl ε hε => ?_⟩
  · rw [(h t0).D] at hD
    filter_upwards [hS.before u0 v0 h0 hD ε hε] with t ht
    refine ⟨by rw [(h t).D]; exact ht.1, fun u v a b c => ?_⟩
    have h1 : (u, v) ∈ (S t).D := (S t).D_past u0 v0 u v ht.1 a b c
    have h2 : (u, v) ∈ (S t0).D := (S t0).D_past u0 v0 u v hD a b c
    rw [(h t).r u v h1, (h t0).r u v h2, (h t).lam u v h1, (h t0).lam u v h2, (h t).nu u v h1,
      (h t0).nu u v h2, (h t).Om u v h1, (h t0).Om u v h2, (h t).φ u v h1, (h t0).φ u v h2,
      (h t).φu u v h1, (h t0).φu u v h2, (h t).φv u v h1, (h t0).φv u v h2]
    exact ht.2 u v a b c
  · rw [(h t0).D] at hD
    have hl' : ∀ u v, (u, v) ∈ E → u ≤ u0 → v ≤ v0 → 0 < (S t0).lam u v := fun u v a b c => by
      rw [← (h t0).lam u v ((S t0).D_past u0 v0 u v hD a b c)]
      exact hl u v a b c
    filter_upwards [hS.after u0 v0 h0 hD hl' ε hε] with t ht
    refine ⟨by rw [(h t).D]; exact ht.1, fun u v a b c => ?_, fun u v a b c d => ?_⟩
    · rw [(h t).lam u v ((S t).D_past u0 v0 u v ht.1 a b c)]
      exact ht.2.1 u v a b c
    · have hE : (u, v) ∈ E := ⟨by show 0 ≤ u + v; linarith, c⟩
      have h1 : (u, v) ∈ (S t).D := (S t).D_past u0 v0 u v ht.1 hE b d
      have h2 : (u, v) ∈ (S t0).D := (S t0).D_past u0 v0 u v hD hE b d
      rw [(h t).r u v h1, (h t0).r u v h2, (h t).m h1, (h t0).m h2, (h t).da h1, (h t0).da h2]
      exact ht.2.2 u v a b c d

end ScalarCollapse.CauchyCritCheckOutside
