import ScalarCollapse.Main
import ScalarCollapse.Critical

/-!
# Complete members of a family

Facts about a solution on all of `Q` that are needed for the statement about critical solutions:
a cone on which `Z ≤ 1/100` (`Sol.exists_tiny`), and the internal form of a complete `Development`
(`Development.sol_of_complete`).
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

lemma tendsto_r_one {T : Sol} (hr1 : ∀ v, 1 ≤ v → T.r 1 v = (v - 1) / 2) :
    Tendsto (fun v => T.r 1 v) atTop atTop := by
  have h1 : Tendsto (fun v : ℝ => (v - 1) / 2) atTop atTop :=
    (tendsto_atTop_add_const_right atTop (-1 : ℝ) tendsto_id).atTop_div_const (by norm_num)
  refine h1.congr' ?_
  filter_upwards [eventually_ge_atTop (1 : ℝ)] with v hv
  exact (hr1 v hv).symm

/-- Under a gap and a mass bound, `Z` is small on all cones after some time. -/
theorem Sol.exists_tiny (T : Sol) {M p : ℝ} (hp : 1 / 2 < p) (hp1 : p ≤ 7 / 8) (hM : T.MassBdd M)
    (hr1 : ∀ v, 1 ≤ v → T.r 1 v = (v - 1) / 2)
    (hlam1 : ∀ v, 1 ≤ v → T.lam 1 v = 1 / 2)
    (hdata : ∃ R1, ∀ v, 1 ≤ v → R1 ≤ T.r 1 v → T.Z 1 v ≤ T.r 1 v ^ (-p))
    (hal1 : ∃ C0, ∀ v, 1 < v → |T.al 1 v| ≤ C0) {ε : ℝ} (hε : 0 < ε) :
    ∃ u1, 1 ≤ u1 ∧ ∀ v, u1 < v → T.Z u1 v ≤ ε := by
  have hG : T.Gap gStar := gap T
  have hg0 := gStar_pos
  have hg1 := gStar_lt_one
  have hR : T.RInf := T.rInf_of_gap hg0 hG hM (tendsto_r_one hr1)
  have hdata0 : ∀ ε > 0, ∃ R0, ∀ v, 1 ≤ v → R0 ≤ T.r 1 v → T.Z 1 v ≤ ε := by
    intro ε hε
    obtain ⟨R1, h1⟩ := hdata
    have h2 : ∀ᶠ x : ℝ in atTop, x ^ (-p) < ε :=
      (tendsto_rpow_neg_atTop (by linarith : 0 < p)).eventually (gt_mem_nhds hε)
    obtain ⟨R2, h2⟩ := eventually_atTop.1 h2
    refine ⟨max R1 R2, fun v hv h => ?_⟩
    exact (h1 v hv ((le_max_left _ _).trans h)).trans (h2 _ ((le_max_right _ _).trans h)).le
  obtain ⟨us, hus, hZus⟩ := good_cone hg0 hg1 T hG hM hR hdata0
  obtain ⟨Rb, C6, hRb1, hRb8, hext⟩ := exterior_decay T hM hR hp hp1 hdata
  have hlam : ∀ u v, 1 ≤ u → u ≤ v → T.lam u v ≤ 1 / 2 := by
    intro u v hu huv
    rw [← hlam1 v (hu.trans huv)]
    exact T.lam_anti_u le_rfl hu huv
  obtain ⟨B, hS⟩ := small_cone T hR hp hp1 hus hZus
    ⟨Rb, fun v hv h => (hext us v hus hv h).1⟩
  obtain ⟨C', hE⟩ := early_pack T hg0 hG hM hR hp hp1 hdata hlam1 hal1 hus
  have hC' : 0 < C' := lt_of_lt_of_le one_pos hE.hC
  obtain ⟨C, hD⟩ := decay_pack T hR hS hlam
    ⟨1 / C', by positivity, fun v hv => by
      rw [div_le_iff₀' hC']; exact hE.lam_ge us v hus le_rfl hv⟩
    ⟨C', fun v hv => (hE.dl_le us v hus le_rfl hv).trans (by
      have h1 : 0 ≤ T.r us v := T.r_nonneg hus hv.le
      refine mul_le_mul_of_nonneg_left ?_ hC'.le
      exact Real.rpow_le_rpow_of_exponent_le (by linarith) (by norm_num))⟩
    ⟨C', fun v hv => hE.al_le us v hus le_rfl hv⟩
  -- `Z ≤ B L^{-p}` and `L → ∞`
  have hB := hS.hB
  have hp0 : 0 < p := by linarith
  have h1 : Tendsto (fun u => B * T.Lc us u ^ (-p)) atTop (𝓝 0) := by
    have h2 := ((tendsto_rpow_neg_atTop hp0).comp hD.L_inf).const_mul B
    rwa [mul_zero] at h2
  obtain ⟨u1, hu1, hu1'⟩ := ((h1.eventually (gt_mem_nhds hε)).and (eventually_ge_atTop us)).exists
  refine ⟨u1, hus.trans hu1', fun v hv => ?_⟩
  have hL : 1 ≤ T.Lc us u1 := hD.L_ge u1 hu1'
  have hL0 : 0 < T.Lc us u1 := by linarith
  have hr : 0 < T.r u1 v := T.r_pos (hus.trans hu1') hv
  have h3 : T.bar p us u1 v ≤ T.Lc us u1 ^ (-p) := by
    have h4 : 0 < T.r u1 v + T.Lc us u1 := by linarith
    change T.r u1 v ^ (3 / 4 : ℝ) * (T.r u1 v + T.Lc us u1) ^ (-(3 / 4 + p)) ≤ _
    have h5 : T.r u1 v ^ (3 / 4 : ℝ) ≤ (T.r u1 v + T.Lc us u1) ^ (3 / 4 : ℝ) :=
      Real.rpow_le_rpow hr.le (by linarith) (by norm_num)
    have h6 : 0 ≤ (T.r u1 v + T.Lc us u1) ^ (-(3 / 4 + p)) := Real.rpow_nonneg h4.le _
    calc T.r u1 v ^ (3 / 4 : ℝ) * (T.r u1 v + T.Lc us u1) ^ (-(3 / 4 + p))
        ≤ (T.r u1 v + T.Lc us u1) ^ (3 / 4 : ℝ) * (T.r u1 v + T.Lc us u1) ^ (-(3 / 4 + p)) :=
          mul_le_mul_of_nonneg_right h5 h6
      _ = (T.r u1 v + T.Lc us u1) ^ (-p) := by
          rw [← Real.rpow_add h4]
          congr 1
          ring
      _ ≤ T.Lc us u1 ^ (-p) :=
          Real.rpow_le_rpow_of_nonpos hL0 (by linarith) (by linarith)
  exact ((hS.Z_le u1 v hu1' hv).trans (mul_le_mul_of_nonneg_left h3 hB.le)).trans hu1.le

/-- The internal form of a complete development. -/
theorem Development.sol_of_complete (S : Development) (hD : S.D = Q) : ∃ T : Sol, T.r = S.r ∧
    T.m = S.m ∧ T.lam = S.lam ∧ T.nu = S.nu ∧
    (∀ u v, 1 ≤ u → u < v → T.lam u v * T.al u v = S.P u v) ∧
    ∀ u v, 1 ≤ u → u < v → T.da u v = S.a u v := by
  obtain ⟨T, hr, hm, hphi, hl, hnu, hP, hlv, hPv, -, -, -, -⟩ :=
    (S.toC1Solution hD).exists_sol
  refine ⟨T, hr, hm, hl, hnu, hP, fun u v hu huv => ?_⟩
  have h1 := hP u v hu huv
  have h2 := hlv u v hu huv
  have h3 := hPv u v hu huv
  have h4 : T.lam u v = S.lam u v := congrFun (congrFun hl u) v
  have h5 : S.lam u v ≠ 0 := (S.lam_pos u v (by rw [hD]; exact ⟨hu, huv.le⟩)).ne'
  change T.lam u v * T.al u v = S.P u v at h1
  change T.lam u v * T.dl u v = S.lam_v u v at h2
  change T.lam u v * T.dl u v * T.al u v + T.lam u v ^ 2 * T.da u v = S.P_v u v at h3
  rw [h4] at h1 h2 h3
  unfold Development.a
  rw [← h1, ← h2, ← h3]
  field_simp
  ring

end ScalarCollapse
