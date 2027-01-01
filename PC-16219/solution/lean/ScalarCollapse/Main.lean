import ScalarCollapse.Data
import ScalarCollapse.Gap
import ScalarCollapse.Iterate
import ScalarCollapse.Final

/-!
# The theorem

A `C¹` solution on all of `Q` (hypothesis (i), see Luk–Oh, Definition 2.4 (1)) with asymptotically
flat data of some order `ω > 1/2` does not blow up at infinity in the sense of Luk–Oh,
Definition 3.12. It scatters globally in BV. This is the main part of Theorem A (a) of
`solution.md`, for characteristic data; it excludes alternative (b) of Kehle–Unger, Remark 1.4,
for such data. In `Complete.lean` hypothesis (i) is replaced by completeness of the ingoing radial
null geodesics.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

lemma gStar_lt_one : gStar < 1 := by
  unfold gStar
  have h1 : Real.exp (-(4 / (9 / 50))) ≤ 1 := Real.exp_le_one_iff.2 (by norm_num)
  have h2 : Real.log (1 / (1 - 9 / 50 / 2)) ≤ 1 / (1 - 9 / 50 / 2) - 1 :=
    Real.log_le_sub_one_of_pos (by norm_num)
  have h3 : (0 : ℝ) ≤ Real.log (1 / (1 - 9 / 50 / 2)) := Real.log_nonneg (by norm_num)
  have h4 : Real.log (1 / (1 - 9 / 50 / 2)) ≤ 1 := h2.trans (by norm_num)
  have h5 := Real.exp_pos (-(4 / (9 / 50) : ℝ))
  have h6 : 1 / 2 * Real.exp (-(4 / (9 / 50))) * (1 - 9 / 50 / 2) ≤ 1 / 2 := by
    nlinarith
  calc 1 / 2 * Real.exp (-(4 / (9 / 50))) * (1 - 9 / 50 / 2) * Real.log (1 / (1 - 9 / 50 / 2))
      ≤ 1 / 2 * 1 := mul_le_mul h6 h4 h3 (by norm_num)
    _ < 1 := by norm_num

/-- The conclusion for the internal form of a solution. -/
theorem Sol.main (T : Sol) {M p : ℝ} (hp : 1 / 2 < p) (hp1 : p ≤ 7 / 8) (hM : T.MassBdd M)
    (hr1 : ∀ v, 1 ≤ v → T.r 1 v = (v - 1) / 2)
    (hlam1 : ∀ v, 1 ≤ v → T.lam 1 v = 1 / 2)
    (hdata : ∃ R1, ∀ v, 1 ≤ v → R1 ≤ T.r 1 v → T.Z 1 v ≤ T.r 1 v ^ (-p))
    (hal1 : ∃ C0, ∀ v, 1 < v → |T.al 1 v| ≤ C0) :
    (∃ Λ, ∀ u, 1 ≤ u → 1 / T.lam u u ≤ Λ) ∧
    (∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u, ENNReal.ofReal |T.I2 u v| < ⊤) ∧
    (∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u, ENNReal.ofReal |T.I3 u v| < ⊤) ∧
    (∀ ε > 0, ∃ U, ∀ u v, U ≤ u → u < v → 1 ≤ u ∧ T.m u v ≤ ε) ∧
    Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |T.dl u v|) atTop (𝓝 0) ∧
    Tendsto (fun u => ∫⁻ v in Ioi u,
      ENNReal.ofReal |T.lam u v * T.dl u v * T.al u v + T.lam u v ^ 2 * T.da u v|)
      atTop (𝓝 0) := by
  have hG : T.Gap gStar := gap T
  have hg0 := gStar_pos
  have hg1 := gStar_lt_one
  have hRt : Tendsto (fun v => T.r 1 v) atTop atTop := by
    have h1 : Tendsto (fun v : ℝ => (v - 1) / 2) atTop atTop :=
      (tendsto_atTop_add_const_right atTop (-1 : ℝ) tendsto_id).atTop_div_const (by norm_num)
    refine h1.congr' ?_
    filter_upwards [eventually_ge_atTop (1 : ℝ)] with v hv
    exact (hr1 v hv).symm
  have hR : T.RInf := T.rInf_of_gap hg0 hG hM hRt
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
  exact ⟨final1 T hus hD hE, final2 T hR hS hD hE hlam, final3 T hR hS hD hE hlam,
    final_mass T hS hD, final_bv1 T hR hS hD, final_bv2 T hR hS hD hlam⟩

/-- **Complete solutions do not blow up at infinity** (characteristic data). A `C¹` solution on all
of `Q`, normalised by `∂_v r = 1/2` on the initial cone, with asymptotically flat data of some order
`ω > 1/2`, does not blow up at infinity (none of the three alternatives of Luk–Oh, Definition 3.12)
and scatters globally in BV (Definition 2.4). Moreover `1 - 2m/r ≥ gStar` everywhere off the centre,
where `gStar > 0` is an explicit universal constant (`gStar_pos` in `Gap.lean`; its value is about
`9.6e-12`). -/
theorem no_blow_up_at_infinity (S : C1Solution) (hn : S.Normalised) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : S.AsympFlat ω) :
    ¬ S.BlowsUpAtInfinity ∧ S.GloballyBVScattering ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * S.m u v / S.r u v := by
  obtain ⟨T, hr, hm, hphi, hl, hnu, hP, hlv, hPv, hφu, hφv, hβv, hβu⟩ := S.exists_sol
  obtain ⟨M, p, hp, hp1, hM, hr1, hdata, hal1⟩ := data_pack S hn hω hA T hr hl hP hPv
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := T.main hp hp1 hM hr1
    (fun v hv => by rw [hl]; exact hn v hv) hdata hal1
  refine ⟨?_, ⟨?_, ?_, ?_⟩, ?_⟩
  · rintro (h | h | h)
    · apply h
      obtain ⟨Λ, hΛ⟩ := h1
      refine ⟨Λ, fun u hu => ?_⟩
      have := hΛ u hu
      rwa [hl, one_div] at this
    · refine h2.ne ?_
      rw [← h]
      refine setLIntegral_congr_fun measurableSet_Ioi (fun u hu => ?_)
      refine setLIntegral_congr_fun measurableSet_Ioi (fun v hv => ?_)
      have hu1 : 1 < u := hu
      have huv : u < v := hv
      have e1 : S.lam_u u v = T.q u v * T.lam u v * T.nu u v := by
        rw [S.eq_lam u v hu1 huv, ← hr, ← hm, ← hl, ← hnu]
        rfl
      simp only [Sol.I2]
      rw [e1, ← hφu u v hu1 huv, ← hφv u v hu1.le huv, ← hlv u v hu1.le huv]
    · refine h3.ne ?_
      rw [← h]
      refine setLIntegral_congr_fun measurableSet_Ioi (fun u hu => ?_)
      refine setLIntegral_congr_fun measurableSet_Ioi (fun v hv => ?_)
      have hu1 : 1 < u := hu
      have huv : u < v := hv
      simp only [Sol.I3]
      rw [(hβv u v hu1.le huv).deriv, (hβu u v hu1 huv).deriv, ← hφu u v hu1 huv,
        ← hφv u v hu1.le huv]
  · intro ε hε
    obtain ⟨U, hU⟩ := h4 ε hε
    exact ⟨U, fun u v hu huv => by rw [← hm]; exact hU u v hu huv⟩
  · refine h6.congr' ?_
    filter_upwards [eventually_ge_atTop (1 : ℝ)] with u hu
    refine setLIntegral_congr_fun measurableSet_Ioi (fun v hv => ?_)
    rw [hPv u v hu hv]
  · refine h5.congr' ?_
    filter_upwards [eventually_ge_atTop (1 : ℝ)] with u hu
    refine setLIntegral_congr_fun measurableSet_Ioi (fun v hv => ?_)
    have huv : u < v := hv
    have h7 : S.lam u v ≠ 0 := (S.lam_pos u v hu huv.le).ne'
    rw [← hlv u v hu hv, hl, mul_div_cancel_left₀ _ h7]
  · intro u v hu huv
    have := gap T u v hu huv
    rw [← hr, ← hm]
    exact this

end ScalarCollapse
