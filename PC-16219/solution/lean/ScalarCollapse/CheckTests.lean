import ScalarCollapse.Complete
import ScalarCollapse.Examples
import ScalarCollapse.CheckFrw3

/-!
# Tests of the definitions

* The cosmological example of `Examples.lean` blows up at infinity in the sense of Luk–Oh,
  Definition 3.12, and does not scatter; so these notions are not empty.
* For a `Development`, `IngoingComplete` is equivalent to `D = Q`; it is false for flat space that is
  cut off; it holds for a nontrivial development with asymptotically flat data.
(From review 46.)
-/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse.Check
open ScalarCollapse

/-! ### 1. The conclusions are not automatic -/

lemma c_pos : 0 < Examples.c := by unfold Examples.c; positivity

lemma cosm_integrand {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) :
    Examples.cosmology.lam_v u v * Examples.cosmology.φ_u u v - Examples.cosmology.lam_u u v * Examples.cosmology.φ_v u v
      = Examples.c / (8 * Examples.s u v ^ 3) := by
  have hs := (Examples.s_pos hu huv).ne'
  show Examples.lam'_v (1 / 2) u v * (Examples.c * (1 / (2 * Examples.s u v ^ 2))) -
    Examples.lam'_u (1 / 2) u v * (Examples.c * (1 / (2 * Examples.s u v ^ 2))) = _
  unfold Examples.lam'_v Examples.lam'_u
  field_simp
  ring

lemma lint_inv_top {k : ℝ} (hk : 0 < k) : ∫⁻ u in Ioi (1:ℝ), ENNReal.ofReal (k * u⁻¹) = ⊤ := by
  by_contra h
  have h1 : IntegrableOn (fun u : ℝ => k * u⁻¹) (Ioi 1) := by
    refine ⟨(measurable_inv.const_mul k).aestronglyMeasurable, ?_⟩
    rw [hasFiniteIntegral_iff_ofReal]
    · exact lt_top_iff_ne_top.2 h
    · filter_upwards [ae_restrict_mem measurableSet_Ioi] with u hu
      have : (0:ℝ) < u := one_pos.trans hu
      simp only [Pi.zero_apply]; positivity
  have h2 : IntegrableOn (fun u : ℝ => u⁻¹) (Ioi 1) := by
    refine (h1.const_mul k⁻¹).congr ?_
    filter_upwards with u
    field_simp
  exact not_integrableOn_Ioi_inv h2

/-- condition (2) of Def. 3.12 holds for the cosmological example -/
theorem cosmology_blows_up : Examples.cosmology.BlowsUpAtInfinity := by
  refine Or.inr (Or.inl (eq_top_iff.2 ?_))
  rw [← lint_inv_top (show 0 < Examples.c / 32 by have := c_pos; positivity)]
  refine setLIntegral_mono' measurableSet_Ioi (fun u hu => ?_)
  have hu1 : 1 < u := hu
  have hu0 : 0 < u := one_pos.trans hu1
  have hc := c_pos
  calc ENNReal.ofReal (Examples.c / 32 * u⁻¹)
      = ∫⁻ _ in Ioc u (2 * u), ENNReal.ofReal (Examples.c / (32 * u ^ 2)) := by
        rw [setLIntegral_const, Real.volume_Ioc, ← ENNReal.ofReal_mul (by positivity)]
        congr 1; field_simp; ring
    _ ≤ ∫⁻ v in Ioc u (2 * u), ENNReal.ofReal |Examples.cosmology.lam_v u v * Examples.cosmology.φ_u u v -
          Examples.cosmology.lam_u u v * Examples.cosmology.φ_v u v| := by
        refine setLIntegral_mono' measurableSet_Ioc (fun v hv => ENNReal.ofReal_le_ofReal ?_)
        have hs := Examples.s_pos hu1.le hv.1.le
        rw [cosm_integrand hu1.le hv.1.le, abs_of_pos (by positivity)]
        have h2 := Examples.s_sq hu1.le hv.1.le
        have h3 : Examples.s u v ^ 2 ≤ 2 * u := by rw [h2]; linarith [hv.2]
        have h4 : 1 ≤ Examples.s u v ^ 2 := by rw [h2]; linarith [hv.1]
        have h5 : 1 ≤ Examples.s u v := by nlinarith
        have h6 : Examples.s u v ^ 3 ≤ 4 * u ^ 2 := by
          calc Examples.s u v ^ 3 ≤ Examples.s u v ^ 4 := pow_le_pow_right₀ h5 (by norm_num)
            _ = (Examples.s u v ^ 2) ^ 2 := by ring
            _ ≤ (2 * u) ^ 2 := pow_le_pow_left₀ (by positivity) h3 2
            _ = 4 * u ^ 2 := by ring
        exact div_le_div_of_nonneg_left hc.le (by positivity) (by linarith)
    _ ≤ _ := lintegral_mono_set Ioc_subset_Ioi_self

/-- its mass at infinity is infinite on every cone -/
theorem cosmology_not_scattering : ¬ Examples.cosmology.GloballyBVScattering := by
  rintro ⟨h, -, -⟩
  obtain ⟨U, hU⟩ := h 1 one_pos
  have hu : 1 ≤ max U 1 := le_max_right _ _
  have hm := (hU (max U 1) (65 * max U 1) (le_max_left _ _) (by linarith)).2
  generalize max U 1 = u at hu hm
  have hs := Examples.s_pos hu (show u ≤ 65 * u by linarith)
  have h2 := Examples.s_sq hu (show u ≤ 65 * u by linarith)
  change (65 * u - u) ^ 3 / (64 * Examples.s u (65 * u) ^ 3) ≤ 1 at hm
  generalize Examples.s u (65 * u) = x at hs h2 hm
  have h2 : x ^ 2 = 33 * u := by rw [h2]; ring
  have h5 : 1 ≤ x := by nlinarith
  rw [div_le_one (by positivity)] at hm
  have h6 : x ^ 3 ≤ (33 * u) ^ 2 := by
    calc x ^ 3 ≤ x ^ 4 := pow_le_pow_right₀ h5 (by norm_num)
      _ = (x ^ 2) ^ 2 := by ring
      _ = _ := by rw [h2]
  have h7 : u ^ 2 ≤ u ^ 3 := pow_le_pow_right₀ hu (by norm_num)
  have h8 : 0 < u ^ 2 := by positivity
  nlinarith

theorem cosmology_not_normalised : ¬ Examples.cosmology.Normalised := by
  intro h
  have h1 := h 7 (by norm_num)
  change 1 / 2 * Examples.s 1 7 + 1 / 8 * (7 - 1) / Examples.s 1 7 = 1 / 2 at h1
  have hs : Examples.s 1 7 = 2 := by
    unfold Examples.s
    rw [show ((1:ℝ) + 7) / 2 = 2 ^ 2 by norm_num]; exact Real.sqrt_sq (by norm_num)
  rw [hs] at h1; norm_num at h1

/-! ### 2. Developments -/

/-- for a `Development`, completeness of the rays that miss the centre is equivalent to hypothesis (i) -/
theorem ingoingComplete_iff (S : Development) : S.IngoingComplete ↔ S.D = Q := by
  refine ⟨S.domain_eq, fun h v hv hn => absurd ?_ hn⟩
  rw [h]; exact ⟨hv, le_rfl⟩

/-- A ray `v = const` that does not end on the centre is `[1, uS) × {v}`, and its end point `(uS, v) ∈ Q` is not in `D`: so it leaves
every compact subset of `D`, that is, the geodesic is inextendible in the spacetime over `D`. -/
theorem ray_shape (S : Development) {v : ℝ} (hv : 1 ≤ v) (hn : (v, v) ∉ S.D) :
    ∃ uS, 1 < uS ∧ (uS, v) ∈ Q ∧ (uS, v) ∉ S.D ∧ ∀ u, (u, v) ∈ S.D ↔ 1 ≤ u ∧ u < uS := by
  set A : Set ℝ := {u | (u, v) ∈ S.D} with hA
  have h1 : (1:ℝ) ∈ A := S.D_init v hv
  have hb : BddAbove A := ⟨v, fun u hu => (S.D_sub hu).2⟩
  have hle : sSup A ≤ v := csSup_le ⟨1, h1⟩ (fun u hu => (S.D_sub hu).2)
  have h1S : 1 ≤ sSup A := le_csSup hb h1
  have hnot : (sSup A, v) ∉ S.D := by
    intro h
    have hlt : sSup A < v := S.lt_of_mem hn h
    have ht : Tendsto (fun x : ℝ => ((x, v) : ℝ × ℝ)) (𝓝[>] (sSup A)) (𝓝[Q] (sSup A, v)) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · exact (Continuous.tendsto (by fun_prop : Continuous (fun x : ℝ => ((x, v) : ℝ × ℝ))) _).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (gt_mem_nhds hlt)] with x hx hx2
        exact ⟨h1S.trans (le_of_lt hx), le_of_lt hx2⟩
    obtain ⟨x, hx, hx2⟩ := ((ht.eventually (S.D_open _ h)).and self_mem_nhdsWithin).exists
    exact absurd (le_csSup hb hx) (not_le.2 hx2)
  refine ⟨sSup A, lt_of_le_of_ne h1S (fun h => hnot (h ▸ h1)), ⟨h1S, hle⟩, hnot, fun u => ⟨fun hu => ⟨(S.D_sub hu).1, ?_⟩, ?_⟩⟩
  · exact lt_of_le_of_ne (le_csSup hb hu) (fun h => hnot (h ▸ hu))
  · rintro ⟨hu1, hu2⟩
    obtain ⟨u', hu', hlt⟩ := exists_lt_of_lt_csSup ⟨1, h1⟩ hu2
    exact S.D_past u' v u v hu' hu1 hlt.le (hlt.le.trans (S.D_sub hu').2) le_rfl

/-- restriction of a solution to a smaller domain -/
def restr (S : C1Solution) (D : Set (ℝ × ℝ)) (h1 : D ⊆ Q) (h2 : ∀ v, 1 ≤ v → (1, v) ∈ D)
    (h3 : ∀ u v u' v', (u, v) ∈ D → 1 ≤ u' → u' ≤ u → u' ≤ v' → v' ≤ v → (u', v') ∈ D)
    (h4 : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D) : Development :=
  have hC : ∀ {F Fu Fv : ℝ → ℝ → ℝ}, C1 F Fu Fv → C1On D F Fu Fv := fun h =>
    ⟨h.cont.mono h1, h.cont_u.mono h1, h.cont_v.mono h1, fun u v _ hu huv => h.deriv_u u v hu huv,
      fun u v hm huv => h.deriv_v u v (h1 hm).1 huv⟩
  { D := D, D_sub := h1, D_init := h2, D_past := h3, D_open := h4
    φ := S.φ, r := S.r, m := S.m, lam := S.lam, nu := S.nu, P := S.P, W := S.W
    lam_u := S.lam_u, lam_v := S.lam_v, nu_u := S.nu_u, nu_v := S.nu_v
    P_u := S.P_u, P_v := S.P_v, W_u := S.W_u, W_v := S.W_v, φ_u := S.φ_u, φ_v := S.φ_v
    r_C1 := hC S.r_C1, lam_C1 := hC S.lam_C1, nu_C1 := hC S.nu_C1
    rφ_C1 := hC S.rφ_C1, P_C1 := hC S.P_C1, W_C1 := hC S.W_C1
    m_cont := S.m_cont.mono h1
    hφ_u := fun u v _ hu huv => S.hφ_u u v hu huv
    hφ_v := fun u v hm huv => S.hφ_v u v (h1 hm).1 huv
    r_centre := fun u hm => S.r_centre u (h1 hm).1
    m_centre := fun u hm => S.m_centre u (h1 hm).1
    lam_pos := fun u v hm => S.lam_pos u v (h1 hm).1 (h1 hm).2
    nu_neg := fun u v hm => S.nu_neg u v (h1 hm).1 (h1 hm).2
    mu_lt := fun u v hm huv => S.mu_lt u v (h1 hm).1 huv
    eq_lam := fun u v _ hu huv => S.eq_lam u v hu huv
    eq_nu := fun u v hm huv => S.eq_nu u v (h1 hm).1 huv
    eq_m_u := fun u v _ hu huv => S.eq_m_u u v hu huv
    eq_m_v := fun u v hm huv => S.eq_m_v u v (h1 hm).1 huv
    eq_φ := fun u v _ hu huv => S.eq_φ u v hu huv }

/-- every `C1Solution` is a `Development` with `D = Q`, and `toC1Solution` gives it back -/
def full (S : C1Solution) : Development := restr S Q subset_rfl (fun _ hv => ⟨le_rfl, hv⟩)
  (fun _ _ _ _ _ h1 _ h3 _ => ⟨h1, h3⟩) (fun _ _ => self_mem_nhdsWithin)
theorem full_complete (S : C1Solution) : (full S).IngoingComplete := (ingoingComplete_iff _).2 rfl
theorem full_back (S : C1Solution) : (full S).toC1Solution rfl = S := rfl

/-- the hypotheses of `complete_development_scatters` hold for a nontrivial solution -/
theorem development_nontrivial : ∃ S : Development, S.IngoingComplete ∧ (∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) ∧
    (∃ I : ℝ, ∀ v, 1 ≤ v → (1 + S.r 1 v) ^ (2:ℝ) * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ ((2:ℝ) + 1) * |S.P_v 1 v| ≤ I) ∧
    ∀ u v, 1 ≤ u → u < v → 0 < S.φ_v u v ∧ 0 < S.m u v :=
  ⟨full FRW.openFRW, full_complete _, FRW.openFRW_normalised, FRW.openFRW_asympFlat, FRW.openFRW_nontrivial⟩

/-- Minkowski space cut off at `u = 2` -/
def cut : Development := restr Examples.minkowski {p | p ∈ Q ∧ p.1 < 2} (fun _ h => h.1)
  (fun _ hv => ⟨⟨le_rfl, hv⟩, by norm_num⟩) (fun _ _ _ _ h h1 h2 h3 _ => ⟨⟨h1, h3⟩, lt_of_le_of_lt h2 h.2⟩)
  (fun p hp => by
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds
      ((isOpen_lt continuous_fst continuous_const).mem_nhds hp.2)] with q h1 h2 using ⟨h1, h2⟩)

/-- there `Ω² = 1`, the ray `v = 2` has affine length `1`, and `IngoingComplete` is false -/
theorem cut_incomplete : ¬ cut.IngoingComplete := by
  intro h
  obtain ⟨u, hu, hlt⟩ := h 2 (by norm_num) (fun h => lt_irrefl _ h.2) 1
  have hO : ∀ x, cut.Omega2 x 2 = 1 := fun x => by
    show 4 * (1 / 2 : ℝ) * (- (-1 / 2)) / (1 - 2 * 0 / ((2 - x) / 2)) = 1
    norm_num
  rw [intervalIntegral.integral_congr (g := fun _ => (1:ℝ)) (fun x _ => hO x), intervalIntegral.integral_const] at hlt
  have : u < 2 := hu.2
  simp only [smul_eq_mul, mul_one] at hlt
  linarith

end ScalarCollapse.Check
