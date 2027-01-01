import ScalarCollapse.Complete
import ScalarCollapse.CheckDefs

/-!
# Completeness of the outgoing null geodesics

The second half of condition (1) of Luk–Oh, Definition 2.4, is neither a hypothesis nor a conclusion
of the main theorems. It follows from their hypotheses. (From review 46.)
-/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse.Check
open ScalarCollapse

/-- `Ω² = -4λν/(1-μ)` of a `C1Solution` -/
def Om2S (S : C1Solution) (u v : ℝ) : ℝ := 4 * S.lam u v * (-S.nu u v) / (1 - 2 * S.m u v / S.r u v)

theorem outgoing_complete (S : C1Solution) (hn : S.Normalised) {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    (∀ u, 1 ≤ u → Tendsto (fun v => S.r u v) atTop atTop) ∧
    ∀ u, 1 ≤ u → ∀ C : ℝ, ∃ V, u + 1 < V ∧ C < ∫ y in (u + 1)..V, Om2S S u y := by
  obtain ⟨T, hr, hm, -, hl, hnu, hP, -, hPv, -, -, -, -⟩ := S.exists_sol
  obtain ⟨M, p, -, -, hM, hr1, -, -⟩ := data_pack S hn hω hA T hr hl hP hPv
  have hRt : Tendsto (fun v => T.r 1 v) atTop atTop := by
    have h1 : Tendsto (fun v : ℝ => (v - 1) / 2) atTop atTop :=
      (tendsto_atTop_add_const_right atTop (-1 : ℝ) tendsto_id).atTop_div_const (by norm_num)
    refine h1.congr' ?_
    filter_upwards [eventually_ge_atTop (1 : ℝ)] with v hv using (hr1 v hv).symm
  have hR : T.RInf := T.rInf_of_gap gStar_pos (gap T) hM hRt
  refine ⟨fun u hu => by rw [← hr]; exact hR u hu, fun u hu C => ?_⟩
  have hu1 : u < u + 1 := by linarith
  have hg := T.ga_pos hu hu1
  obtain ⟨V, hV1, hV2⟩ := (((hR u hu).eventually (eventually_gt_atTop (C / (4 * T.ga u (u + 1)) + T.r u (u + 1)))).and
    (eventually_gt_atTop (u + 1))).exists
  refine ⟨V, hV2, ?_⟩
  have hO : ∀ y, u < y → Om2S S u y = 4 * T.lam u y * T.ga u y := fun y hy => by
    unfold Om2S Sol.ga Sol.f fOf; rw [hr, hm, hl, hnu]; ring
  have cl : ContinuousOn (fun y => T.lam u y) (Icc (u + 1) V) :=
    (contOn_v T.cont_lam hu).mono (fun y hy => mem_Ici.2 (hu1.le.trans hy.1))
  have cg : ContinuousOn (fun y => T.ga u y) (Icc (u + 1) V) := fun y hy =>
    (T.ga_v hu (hu1.trans_le hy.1)).continuousAt.continuousWithinAt
  have e1 : ∫ y in (u + 1)..V, 4 * T.ga u (u + 1) * T.lam u y = 4 * T.ga u (u + 1) * (T.r u V - T.r u (u + 1)) := by
    rw [intervalIntegral.integral_const_mul]
    congr 1
    refine intervalIntegral.integral_eq_sub_of_hasDerivAt (fun y hy => ?_) (cl.intervalIntegrable_of_Icc hV2.le)
    rw [uIcc_of_le hV2.le] at hy
    exact T.r_v u y hu (hu1.trans_le hy.1)
  have e2 : ∫ y in (u + 1)..V, 4 * T.ga u (u + 1) * T.lam u y ≤ ∫ y in (u + 1)..V, Om2S S u y := by
    have hc : ContinuousOn (fun y => Om2S S u y) (Icc (u + 1) V) :=
      ((continuousOn_const.mul cl).mul cg).congr (fun y hy => hO y (hu1.trans_le hy.1))
    refine intervalIntegral.integral_mono_on hV2.le ((continuousOn_const.mul cl).intervalIntegrable_of_Icc hV2.le)
      (hc.intervalIntegrable_of_Icc hV2.le) (fun y hy => ?_)
    rw [hO y (hu1.trans_le hy.1)]
    have h1 := T.ga_mono_v hu hu1 hy.1
    have h2 := T.lam_pos u y hu (hu1.le.trans hy.1)
    nlinarith [mul_le_mul_of_nonneg_left h1 h2.le]
  rw [e1] at e2
  refine lt_of_lt_of_le ?_ e2
  have h3 : C / (4 * T.ga u (u + 1)) < T.r u V - T.r u (u + 1) := by linarith
  rwa [div_lt_iff₀' (by positivity)] at h3

/-- So the full Def. 2.4 (all radial null geodesics complete, or ending on the centre; (2); (3) with `R = ∞`) holds under the
hypotheses of `complete_development_scatters`. -/
theorem full_def_2_4 (S : Development) (hc : S.IngoingComplete) (hn : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + S.r 1 v) ^ ω * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ (ω + 1) * |S.P_v 1 v| ≤ I) :
    S.D = Q ∧ (∀ u, 1 ≤ u → ∀ C : ℝ, ∃ V, u + 1 < V ∧ C < ∫ y in (u + 1)..V, S.Omega2 u y) ∧ BVScatLit S.φ S.r S.m := by
  obtain ⟨hD, -, h2, -⟩ := complete_development_scatters S hc hn hω hA
  exact ⟨hD, (outgoing_complete (S.toC1Solution hD) hn hω hA).2, (bvScat_iff (S.toC1Solution hD)).1 h2⟩

end ScalarCollapse.Check
