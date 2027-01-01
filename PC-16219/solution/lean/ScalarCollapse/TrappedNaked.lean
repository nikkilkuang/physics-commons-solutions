import ScalarCollapse.TrappedMain
import ScalarCollapse.CheckCovered
import ScalarCollapse.Naked
import ScalarCollapse.NakedBondi

/-!
# What a naked singularity in the sense of `DevOm.NakedSingularity` is

`DevOm.NakedSingularity` is the notion in `critical_data_naked_singularity`, where trapped spheres are
allowed in all developments. Such a solution is a `Development`, and a naked singularity in the sense of
`Development.NakedSingularity`; so the consequences in `Naked.lean` hold for it too. Also: the proper
time of the centre is at most `2T` for every bound `T` of the Bondi integrals.

Written by the referee of `reviews/review50_lean_documents.md`.
-/

open Set Filter Topology MeasureTheory
noncomputable section
namespace ScalarCollapse

namespace DevOm.NakedSingularity

variable {M : DevOm} {us : ℝ}

/-- `∂_v r > 0` off the centre -/
lemma lam_pos_off (h : DevOm.NakedSingularity M us) : ∀ u v, (u, v) ∈ M.D → u < v → 0 < M.lam u v :=
  fun u v hD _ => (h.no_trapped u v hD).1

/-- the points of the domain -/
lemma mem_domain (h : DevOm.NakedSingularity M us) {u v : ℝ} (h1 : 1 ≤ u) (h2 : u < us) (h3 : u ≤ v) : (u, v) ∈ M.D := by
  rw [h.domain]; exact ⟨h1, h2, h3⟩

lemma gamma_eq (h : DevOm.NakedSingularity M us) {u v : ℝ} (hD : (u, v) ∈ M.D) (huv : u < v) :
    (M.toDev (lam_pos_off h)).gamma u v = M.Om2 u v / (4 * M.lam u v) := by
  have h1 := DevOm.omega2_eq M (lam_pos_off h) hD huv
  have h2 := (h.no_trapped u v hD).1
  rw [← h1]
  show _ = (M.toDev (lam_pos_off h)).Omega2 u v / (4 * (M.toDev (lam_pos_off h)).lam u v)
  have h3 : (M.toDev (lam_pos_off h)).lam u v ≠ 0 := h2.ne'
  unfold Development.Omega2 Development.gamma
  field_simp

/-- The solution, read as a `Development`, is a naked singularity in the sense of `Development`. -/
theorem toDevelopment (h : DevOm.NakedSingularity M us) : (M.toDev (lam_pos_off h)).NakedSingularity us where
  one_lt := h.one_lt
  domain := h.domain
  gap := h.gap
  r_infty := h.r_infty
  bondi := by
    obtain ⟨T, hT⟩ := h.bondi
    refine ⟨T, fun u v h1 h2 h3 => ?_⟩
    refine (intervalIntegral.integral_congr (fun x hx => ?_)).trans_le (hT u v h1 h2 h3)
    rw [uIcc_of_le h1] at hx
    exact gamma_eq h (mem_domain h hx.1 (hx.2.trans_lt h2) (hx.2.trans h3.le)) (hx.2.trans_lt h3)
  curvature := h.curvature

/-- A naked singularity is not complete. -/
theorem not_complete (h : DevOm.NakedSingularity M us) : ¬ M.IngoingComplete := fun hc =>
  (toDevelopment h).not_complete ((DevOm.ingoingComplete_iff M (lam_pos_off h)).2 hc)

/-- The centre ends after finite proper time, which is `2 ∫ (-∂_u r)(x,x) dx`. -/
theorem centre_time (h : DevOm.NakedSingularity M us) :
    ∃ T : ℝ, ∀ u, 1 ≤ u → u < us → ∫ x in (1 : ℝ)..u, -M.nu x x ≤ T := (toDevelopment h).centre_time

/-- The last cone `u = us` reaches infinity: `r(u,v) ≥ r(1,v) - T` for all `u < us`. -/
theorem last_cone (h : DevOm.NakedSingularity M us) :
    ∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → M.r 1 v - T ≤ M.r u v := (toDevelopment h).last_cone

/-- The outgoing radial null geodesics are complete. -/
theorem cones_complete (h : DevOm.NakedSingularity M us) {u v0 : ℝ} (h1 : 1 ≤ u) (h2 : u < us) (h3 : u < v0) (C : ℝ) :
    ∃ v, v0 ≤ v ∧ C < ∫ y in v0..v, M.Om2 u y := by
  obtain ⟨v, hv, hC⟩ := (toDevelopment h).cones_complete h1 h2 h3 C
  refine ⟨v, hv, hC.trans_eq (intervalIntegral.integral_congr (fun y hy => ?_))⟩
  rw [uIcc_of_le hv] at hy
  exact DevOm.omega2_eq M (lam_pos_off h) (mem_domain h h1 h2 (h3.le.trans hy.1)) (h3.trans_le hy.1)

/-- The end of the centre is not in the domain, and there is no larger development of the same data (the
second part is only the hypothesis `IsMaximalOf`). -/
theorem inextendible (h : DevOm.NakedSingularity M us) {ψ : ℝ → ℝ} (hM : DevOm.IsMaximalOf M ψ) :
    (us, us) ∉ M.D ∧ ∀ M' : DevOm, DevOm.HasData M' ψ → M.D ⊆ M'.D → M'.D = M.D := by
  refine ⟨fun h' => ?_, fun M' hM' hs => Subset.antisymm (hM.maximal M' hM') hs⟩
  rw [h.domain] at h'
  exact lt_irrefl _ h'.2.1

/-- **What the critical solution looks like**, with trapped spheres allowed in all developments (the
hypotheses are those of `critical_data_naked_singularity`): the critical data have a maximal development
`M`, and it is a naked singularity; `M` is not complete; the centre ends after finite proper time, which is
`2 ∫ (-∂_u r)(x,x) dx`; the last cone `u = us` reaches infinity; all outgoing radial null geodesics are
complete. (That `M` cannot be extended to the end `(us, us)` of the centre is contained in `IsMaximalOf`
and in the domain of `DevOm.NakedSingularity`.) -/
theorem critical_data_consequences (d : ℝ → Data) (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ContC1At d t0) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I)
    (h0 : HasCompleteDevelopment (d 0).ψ) (h1 : ¬ HasCompleteDevelopment (d 1).ψ) :
    ∃ ts ∈ Icc (0 : ℝ) 1, IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ HasCompleteDevelopment (d t).ψ} ts ∧
      ∃ M : DevOm, DevOm.IsMaximalOf M (d ts).ψ ∧ ∃ us, DevOm.NakedSingularity M us ∧ ¬ M.IngoingComplete ∧
        (∃ T : ℝ, ∀ u, 1 ≤ u → u < us → ∫ x in (1 : ℝ)..u, -M.nu x x ≤ T) ∧
        (∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → M.r 1 v - T ≤ M.r u v) ∧
        (∀ u v0, 1 ≤ u → u < us → u < v0 → ∀ C : ℝ, ∃ v, v0 ≤ v ∧ C < ∫ y in v0..v, M.Om2 u y) := by
  obtain ⟨ts, hts, -, ⟨M, hM⟩, hall⟩ := critical_data_naked_singularity d hc hω hA h0 h1
  obtain ⟨us, hus⟩ := hall M hM
  have hmem : ts ∈ Icc (0 : ℝ) 1 := ⟨hts.1 ⟨⟨le_rfl, zero_le_one⟩, h0⟩, hts.2 (fun t ht => ht.1.2)⟩
  exact ⟨ts, hmem, hts, M, hM, us, hus, not_complete hus, centre_time hus, last_cone hus,
    fun u v0 a b c C => cones_complete hus a b c C⟩

end DevOm.NakedSingularity

variable {us : ℝ}

/-- The proper time of the centre after the initial cone, `∫ Ω(x,x) dx`, is at most `2T` for every bound
`T` of the Bondi integrals `∫ γ du`. -/
theorem Development.NakedSingularity.centre_time_const {S : Development} (hN : S.NakedSingularity us) {T : ℝ}
    (hT : ∀ u v, 1 ≤ u → u < us → u < v → ∫ x in (1 : ℝ)..u, S.gamma x v ≤ T) {u : ℝ} (hu : 1 ≤ u) (hus : u < us) :
    ∫ x in (1 : ℝ)..u, Real.sqrt (S.Omega2 x x) ≤ 2 * T := by
  have hD : (u, u + 1) ∈ S.D := Trapped.nmem hN hu hus (by linarith)
  have h1 : ∀ x ∈ Icc 1 u, Real.sqrt (S.Omega2 x x) = 2 * S.gamma x x := fun x hx =>
    Trapped.centre_element S (Trapped.nmem hN hx.1 (hx.2.trans_lt hus) le_rfl)
  have hc : ContinuousOn (fun x => S.gamma x x) (Icc 1 u) :=
    (Trapped.gamma_cont S).comp (f := fun x : ℝ => ((x, x) : ℝ × ℝ)) (by fun_prop)
      (fun x hx => Trapped.nmem hN hx.1 (hx.2.trans_lt hus) le_rfl)
  have h2 : ∫ x in (1 : ℝ)..u, S.gamma x x ≤ ∫ x in (1 : ℝ)..u, S.gamma x (u + 1) := by
    refine intervalIntegral.integral_mono_on hu (hc.intervalIntegrable_of_Icc hu)
      ((Trapped.ray_u S (Trapped.gamma_cont S) hD).intervalIntegrable_of_Icc hu) (fun x hx => ?_)
    have hx2 : x ≤ u + 1 := by linarith [hx.2]
    exact Trapped.gamma_mono S (Trapped.nmem hN hx.1 (hx.2.trans_lt hus) hx2) ⟨le_rfl, hx2⟩
  have h3 : ∫ x in (1 : ℝ)..u, Real.sqrt (S.Omega2 x x) = 2 * ∫ x in (1 : ℝ)..u, S.gamma x x := by
    rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr (fun x hx => ?_)
    rw [uIcc_of_le hu] at hx
    exact h1 x hx
  rw [h3]
  linarith [hT u (u + 1) hu hus (lt_add_one u)]

end ScalarCollapse
