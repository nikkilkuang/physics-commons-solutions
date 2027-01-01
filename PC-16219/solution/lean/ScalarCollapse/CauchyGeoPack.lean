import ScalarCollapse.CauchyGeoEnergy
import ScalarCollapse.CauchyMain

/-!
# The bounds for the energy estimate

For a complete development of asymptotically flat Cauchy data the quotient `r (∂_uφ)²/(-∂_u r)`
is bounded for `u` in a bounded set and large `v`, and for large `u` it is bounded by an integrable
function of `u`. The second part follows from the decay of `ζ = r ∂_uφ/∂_u r`, 6.1 (f) of
`solution.md`. Moreover `∂_v r` and, for large `u`, `-∂_u r` are bounded from below.

This file treats the part `{u ≥ 0}` in the normalised coordinates; the rest is in
`CauchyGeodesicComplete.lean`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-! ### In the normalised coordinates -/

/-- The bounds of 6.1 for a solution in the internal form; the hypotheses are those of `Sol.main`. -/
theorem Sol.pack (T : Sol) {M p : ℝ} (hp : 1 / 2 < p) (hp1 : p ≤ 7 / 8) (hM : T.MassBdd M)
    (hr1 : ∀ v, 1 ≤ v → T.r 1 v = (v - 1) / 2)
    (hlam1 : ∀ v, 1 ≤ v → T.lam 1 v = 1 / 2)
    (hdata : ∃ R1, ∀ v, 1 ≤ v → R1 ≤ T.r 1 v → T.Z 1 v ≤ T.r 1 v ^ (-p))
    (hal1 : ∃ C0, ∀ v, 1 < v → |T.al 1 v| ≤ C0) :
    ∃ us C C' : ℝ, 1 ≤ us ∧ T.Decay p us C ∧ T.Early us C' := by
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
  exact ⟨us, C, C', hus, hD, hE⟩

/-- `ζ² ≤ C² r L^{-(1+2p)}` for `u ≥ us` -/
lemma Sol.Decay.ze_sq {T : Sol} {p us C : ℝ} (hD : T.Decay p us C) (hus : 1 ≤ us) {u v : ℝ}
    (hu : us ≤ u) (huv : u < v) :
    T.ze u v ^ 2 ≤ C ^ 2 * (T.r u v * T.Lc us u ^ (-(1 + 2 * p))) := by
  have hr := T.r_pos (hus.trans hu) huv
  have hL1 := hD.L_ge u hu
  have hL : 0 < T.Lc us u := by linarith
  have hC := hD.hC
  have hE : 0 < T.Lc us u ^ (-(1 + 2 * p)) := Real.rpow_pos_of_pos hL _
  rcases le_total (T.r u v) (T.Lc us u) with h | h
  · have h1 := hD.ze1 u v hu huv h
    have h2 : T.ze u v ^ 2 ≤
        (C * T.r u v ^ (3 / 4 : ℝ) * T.Lc us u ^ (-(3 / 4 + p))) ^ 2 := by
      rw [← sq_abs (T.ze u v)]
      exact pow_le_pow_left₀ (abs_nonneg _) h1 2
    have h3 : (T.r u v ^ (3 / 4 : ℝ)) ^ 2 = T.r u v * T.r u v ^ (1 / 2 : ℝ) := by
      rw [DecayAux.rpow_sq hr.le]
      nth_rewrite 2 [← Real.rpow_one (T.r u v)]
      rw [← Real.rpow_add hr]
      norm_num
    have h4 : (T.Lc us u ^ (-(3 / 4 + p))) ^ 2 =
        T.Lc us u ^ (-(1 / 2 : ℝ)) * T.Lc us u ^ (-(1 + 2 * p)) := by
      rw [DecayAux.rpow_sq hL.le, ← Real.rpow_add hL]
      congr 1
      ring
    have h5 : T.r u v ^ (1 / 2 : ℝ) * T.Lc us u ^ (-(1 / 2 : ℝ)) ≤ 1 := by
      have i1 : T.r u v ^ (1 / 2 : ℝ) ≤ T.Lc us u ^ (1 / 2 : ℝ) :=
        Real.rpow_le_rpow hr.le h (by norm_num)
      calc T.r u v ^ (1 / 2 : ℝ) * T.Lc us u ^ (-(1 / 2 : ℝ))
          ≤ T.Lc us u ^ (1 / 2 : ℝ) * T.Lc us u ^ (-(1 / 2 : ℝ)) :=
            mul_le_mul_of_nonneg_right i1 (Real.rpow_nonneg hL.le _)
        _ = 1 := by rw [← Real.rpow_add hL, add_neg_cancel, Real.rpow_zero]
    refine h2.trans ?_
    calc (C * T.r u v ^ (3 / 4 : ℝ) * T.Lc us u ^ (-(3 / 4 + p))) ^ 2
        = C ^ 2 * (T.r u v ^ (3 / 4 : ℝ)) ^ 2 * (T.Lc us u ^ (-(3 / 4 + p))) ^ 2 := by ring
      _ = C ^ 2 * (T.r u v * T.Lc us u ^ (-(1 + 2 * p))) *
          (T.r u v ^ (1 / 2 : ℝ) * T.Lc us u ^ (-(1 / 2 : ℝ))) := by rw [h3, h4]; ring
      _ ≤ C ^ 2 * (T.r u v * T.Lc us u ^ (-(1 + 2 * p))) * 1 :=
          mul_le_mul_of_nonneg_left h5 (by positivity)
      _ = C ^ 2 * (T.r u v * T.Lc us u ^ (-(1 + 2 * p))) := mul_one _
  · have h1 := hD.ze2 u v hu huv
    have h2 : T.ze u v ^ 2 ≤ (C * T.Lc us u ^ (-p)) ^ 2 := by
      rw [← sq_abs (T.ze u v)]
      exact pow_le_pow_left₀ (abs_nonneg _) h1 2
    have h3 : (T.Lc us u ^ (-p)) ^ 2 = T.Lc us u * T.Lc us u ^ (-(1 + 2 * p)) := by
      rw [DecayAux.rpow_sq hL.le]
      nth_rewrite 2 [← Real.rpow_one (T.Lc us u)]
      rw [← Real.rpow_add hL]
      congr 1
      ring
    refine h2.trans ?_
    rw [mul_pow, h3]
    exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right h hE.le) (sq_nonneg C)

/-- The bounds for the energy estimate in the normalised coordinates. -/
theorem Sol.zeta_pack (T : Sol) {p us C C' : ℝ} (hus : 1 ≤ us) (hp : 1 / 2 < p)
    (hD : T.Decay p us C) (hE : T.Early us C') :
    ∃ (k Φ : ℝ → ℝ) (M K c : ℝ), 0 ≤ K ∧ 0 < c ∧
      (∀ x, us < x → HasDerivAt Φ (k x) x) ∧ (∀ x, us < x → 0 ≤ k x) ∧
      (∀ x, us < x → |Φ x| ≤ M) ∧
      (∀ u v, us < u → u < v → T.ze u v ^ 2 * (-T.nu u v) ≤ k u * T.r u v) ∧
      (∀ u v, 1 ≤ u → u ≤ us → u < v → T.ze u v ^ 2 * (-T.nu u v) ≤ K * T.r u v) ∧
      (∀ u v, 1 ≤ u → u ≤ v → c ≤ T.lam u v) ∧ (∀ u v, 1 ≤ u → u ≤ v → c ≤ -T.nu u v) := by
  have hC := hD.hC
  have hC' := hE.hC
  have hLp : ∀ x, us ≤ x → 0 < T.Lc us x := fun x hx => by linarith [hD.L_ge x hx]
  have hmax : 0 < max C C' := lt_of_lt_of_le (by linarith) (le_max_left _ _)
  have hlam : ∀ u v, 1 ≤ u → u ≤ v → 1 / max C C' ≤ T.lam u v := fun u v hu huv => by
    have hlp := T.lam_pos u v hu huv
    rw [div_le_iff₀ hmax]
    rcases le_total u us with h | h
    · have := hE.lam_ge u v hu h huv
      have h2 := mul_le_mul_of_nonneg_right (le_max_right C C') hlp.le
      linarith
    · have := hD.lam_ge u v h huv
      have h2 := mul_le_mul_of_nonneg_right (le_max_left C C') hlp.le
      linarith
  refine ⟨fun x => C ^ 3 * T.Lc us x ^ (-(1 + 2 * p)) * (-T.nu x x),
    fun x => -(C ^ 3 / (2 * p)) * T.Lc us x ^ (-(2 * p)), C ^ 3, C' ^ 4, 1 / max C C',
    by positivity, by positivity, fun x hx => ?_, fun x hx => ?_, fun x hx => ?_,
    fun u v hu huv => ?_, fun u v hu hus' huv => ?_, hlam, fun u v hu huv => ?_⟩
  · have h1 := ((Final.Lc_hasDerivAt T hus hx).rpow_const (p := -(2 * p))
      (Or.inl (hLp x hx.le).ne')).const_mul (-(C ^ 3 / (2 * p)))
    refine h1.congr_deriv ?_
    rw [show -(2 * p) - 1 = -(1 + 2 * p) by ring]
    field_simp
  · have h1 := T.nu_neg x x (hus.trans hx.le) le_rfl
    have h2 := Real.rpow_nonneg (hLp x hx.le).le (-(1 + 2 * p))
    have h3 : 0 ≤ -T.nu x x := by linarith
    positivity
  · have h1 : T.Lc us x ^ (-(2 * p)) ≤ 1 :=
      Real.rpow_le_one_of_one_le_of_nonpos (hD.L_ge x hx.le) (by linarith)
    have h2 := Real.rpow_nonneg (hLp x hx.le).le (-(2 * p))
    have h3 : 0 ≤ C ^ 3 / (2 * p) := by positivity
    rw [abs_mul, abs_neg, abs_of_nonneg h3, abs_of_nonneg h2]
    have h4 : C ^ 3 / (2 * p) ≤ C ^ 3 := div_le_self (by positivity) (by linarith)
    calc C ^ 3 / (2 * p) * T.Lc us x ^ (-(2 * p)) ≤ C ^ 3 / (2 * p) * 1 :=
          mul_le_mul_of_nonneg_left h1 h3
      _ ≤ C ^ 3 := by rw [mul_one]; exact h4
  · have h1 := hD.ze_sq hus hu.le huv
    have h2 := hD.nu_le u v hu.le huv.le
    have h3 := T.nu_neg u v (hus.trans hu.le) huv.le
    have h4 := Real.rpow_nonneg (hLp u hu.le).le (-(1 + 2 * p))
    have h5 := (T.r_pos (hus.trans hu.le) huv).le
    calc T.ze u v ^ 2 * (-T.nu u v)
        ≤ C ^ 2 * (T.r u v * T.Lc us u ^ (-(1 + 2 * p))) * (C * -T.nu u u) :=
          mul_le_mul h1 h2 (by linarith) (by positivity)
      _ = C ^ 3 * T.Lc us u ^ (-(1 + 2 * p)) * (-T.nu u u) * T.r u v := by ring
  · have hr := T.r_pos hu huv
    have h1 := hE.nu_le u v hu hus' huv.le
    have h2 := T.nu_neg u v hu huv.le
    have h3 := hE.ze_le u v hu hus' huv
    have h4 : T.ze u v ^ 2 ≤ C' ^ 3 * T.r u v := by
      rw [← sq_abs (T.ze u v)]
      rcases le_total (us + 1) v with h | h
      · have h5 := hE.r_ge u v hu hus' h
        calc |T.ze u v| ^ 2 ≤ C' ^ 2 := pow_le_pow_left₀ (abs_nonneg _) h3 2
          _ = C' ^ 2 * 1 := (mul_one _).symm
          _ ≤ C' ^ 2 * (C' * T.r u v) := mul_le_mul_of_nonneg_left h5 (by positivity)
          _ = C' ^ 3 * T.r u v := by ring
      · have h5 := (hE.near u v hu hus' huv h).1
        calc |T.ze u v| ^ 2 = |T.ze u v| * |T.ze u v| := by ring
          _ ≤ C' * (C' * T.r u v) := mul_le_mul h3 h5 (abs_nonneg _) (by linarith)
          _ = C' ^ 2 * T.r u v * 1 := by ring
          _ ≤ C' ^ 2 * T.r u v * C' := mul_le_mul_of_nonneg_left hC' (by positivity)
          _ = C' ^ 3 * T.r u v := by ring
    calc T.ze u v ^ 2 * (-T.nu u v) ≤ C' ^ 3 * T.r u v * C' :=
          mul_le_mul h4 h1 (by linarith) (by positivity)
      _ = C' ^ 4 * T.r u v := by ring
  · have h1 := T.nu_anti_v hu le_rfl huv
    have h2 := hlam u u hu le_rfl
    rw [T.lam_diag u hu] at h2
    linarith

end ScalarCollapse
