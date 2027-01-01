import ScalarCollapse.DataFamily

/-!
# What a naked singularity in the sense of `Development.NakedSingularity` is, continued

The integrals in the field `bondi` have continuous, positive integrands; the affine lengths of the
ingoing null geodesics, normalised on the initial cone, are bounded, and `∫ γ_∞ du` is finite, where
`γ_∞` is the limit of `γ` at infinity. (See also `Naked.lean` and `NakedMax.lean`.)

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.deprecated false
noncomputable section

namespace ScalarCollapse

namespace Trapped

variable (S : Development)

lemma ray_u {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u v : ℝ}
    (h : (u, v) ∈ S.D) : ContinuousOn (fun x => F x v) (Icc 1 u) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop)
    (fun _ hx => S.D_past u v _ v h hx.1 hx.2 (hx.2.trans (S.D_sub h).2) le_rfl)

lemma mem_u {u v x : ℝ} (h : (u, v) ∈ S.D) (hx : x ∈ Icc 1 u) : (x, v) ∈ S.D :=
  S.D_past u v x v h hx.1 hx.2 (hx.2.trans (S.D_sub h).2) le_rfl

lemma gamma_pos {u v : ℝ} (h : (u, v) ∈ S.D) : 0 < S.gamma u v :=
  div_pos (by linarith [S.nu_neg u v h]) (f_pos S h)

lemma alg_g {lam nu r m φv F : ℝ} (hl : lam ≠ 0) (hr : r ≠ 0) (hF : F ≠ 0)
    (hm : 2 * m = (1 - F) * r) :
    (-((1 - F) / (F * r) * lam * nu) * F -
      -nu * -((2 * (F * r ^ 2 * φv ^ 2 / (2 * lam)) * r - 2 * m * lam) / r ^ 2)) / F ^ 2 =
    -nu / F * (r * φv ^ 2 / lam) := by
  rw [hm]; field_simp; ring

/-- `γ` is nondecreasing along the outgoing cones, from the centre on -/
theorem gamma_mono {u v y : ℝ} (h : (u, v) ∈ S.D) (hy : y ∈ Icc u v) : S.gamma u y ≤ S.gamma u v := by
  have hc : ContinuousOn (fun y => S.gamma u y) (Icc u v) := ray_v S (gamma_cont S) h
  have hm : MonotoneOn (fun y => S.gamma u y) (Icc u v) := by
    refine monotoneOn_of_hasDerivWithinAt_nonneg (convex_Icc u v)
      (f' := fun y => -S.nu u y / (1 - 2 * S.m u y / S.r u y) * (S.r u y * S.φ_v u y ^ 2 / S.lam u y)) hc ?_ ?_
    · intro x hx
      rw [interior_Icc] at hx
      have hxD := mem_v S h ⟨hx.1.le, hx.2.le⟩
      have hr := (Development.r_pos hxD hx.1).ne'
      have hf := (f_pos S hxD).ne'
      have hl := (S.lam_pos u x hxD).ne'
      have h2 := S.nu_C1.deriv_v u x hxD hx.1
      have h3 := S.eq_m_v u x hxD hx.1
      have h4 := S.r_C1.deriv_v u x hxD hx.1
      refine ((h2.neg.div (((h3.const_mul 2).div h4 hr).const_sub 1) hf).congr_deriv ?_).hasDerivWithinAt
      rw [S.eq_nu u x hxD hx.1]
      have hm : 2 * S.m u x = (1 - (1 - 2 * S.m u x / S.r u x)) * S.r u x := by field_simp; ring
      have hF : 2 * S.m u x / S.r u x = 1 - (1 - 2 * S.m u x / S.r u x) := by ring
      generalize hG : 1 - 2 * S.m u x / S.r u x = F at hf hm hF ⊢
      rw [hF]
      exact alg_g hl hr hf hm
    · intro x hx
      rw [interior_Icc] at hx
      have hxD := mem_v S h ⟨hx.1.le, hx.2.le⟩
      have hr := Development.r_pos hxD hx.1
      have hl := S.lam_pos u x hxD
      exact mul_nonneg (gamma_pos S hxD).le (by positivity)
  exact hm hy ⟨(S.D_sub h).2, le_rfl⟩ hy.2

/-- `λ` is nonincreasing along the ingoing rays -/
theorem lam_anti {u v : ℝ} (h : (u, v) ∈ S.D) : S.lam u v ≤ S.lam 1 v := by
  have hu : 1 ≤ u := (S.D_sub h).1
  have hm : AntitoneOn (fun x => S.lam x v) (Icc 1 u) := by
    refine antitoneOn_of_hasDerivWithinAt_nonpos (convex_Icc 1 u) (f' := fun x => S.lam_u x v)
      (ray_u S S.lam_C1.cont h) ?_ ?_
    · intro x hx
      rw [interior_Icc] at hx
      exact (S.lam_C1.deriv_u x v (mem_u S h ⟨hx.1.le, hx.2.le⟩) hx.1
        (hx.2.trans_le (S.D_sub h).2)).hasDerivWithinAt
    · intro x hx
      rw [interior_Icc] at hx
      have hxD := mem_u S h ⟨hx.1.le, hx.2.le⟩
      have hxv : x < v := hx.2.trans_le (S.D_sub h).2
      rw [S.eq_lam x v hxD hx.1 hxv]
      have h1 := Development.r_pos hxD hxv
      have h2 := f_pos S hxD
      have h3 := m_nonneg S hxD
      have h4 := S.lam_pos x v hxD
      have h5 := S.nu_neg x v hxD
      exact mul_nonpos_of_nonneg_of_nonpos (by positivity) h5.le
  exact hm ⟨le_rfl, hu⟩ ⟨hu, le_rfl⟩ hu

/-- `∂_v r = -∂_u r` on the centre -/
theorem lam_centre {u : ℝ} (h : (u, u) ∈ S.D) : S.lam u u = -S.nu u u := by
  have hu : 1 ≤ u := (S.D_sub h).1
  have key : ∀ ε > 0, |S.lam u u + S.nu u u| ≤ ε := by
    intro ε hε
    obtain ⟨δ1, hδ1, h1⟩ := Metric.continuousWithinAt_iff.1 (S.lam_C1.cont _ h) (ε / 2) (by linarith)
    obtain ⟨δ2, hδ2, h2⟩ := Metric.continuousWithinAt_iff.1 (S.nu_C1.cont _ h) (ε / 2) (by linarith)
    obtain ⟨δ3, hδ3, h3⟩ := Metric.mem_nhdsWithin_iff.1 (S.D_open _ h)
    obtain ⟨δ, hδ, hδ1', hδ2', hδ3'⟩ : ∃ δ > 0, δ < δ1 ∧ δ < δ2 ∧ δ < δ3 :=
      ⟨min δ1 (min δ2 δ3) / 2, by positivity,
        by linarith [min_le_left δ1 (min δ2 δ3), (by positivity : 0 < min δ1 (min δ2 δ3))],
        by linarith [min_le_right δ1 (min δ2 δ3), min_le_left δ2 δ3, (by positivity : 0 < min δ1 (min δ2 δ3))],
        by linarith [min_le_right δ1 (min δ2 δ3), min_le_right δ2 δ3, (by positivity : 0 < min δ1 (min δ2 δ3))]⟩
    have hdist : ∀ {x y : ℝ}, x ∈ Icc u (u + δ) → y ∈ Icc u (u + δ) → dist ((x, y) : ℝ × ℝ) (u, u) ≤ δ := by
      intro x y hx hy
      rw [Prod.dist_eq]
      refine max_le ?_ ?_
      · rw [Real.dist_eq, abs_of_nonneg (by linarith [hx.1])]; linarith [hx.2]
      · rw [Real.dist_eq, abs_of_nonneg (by linarith [hy.1])]; linarith [hy.2]
    have hv : u < u + δ := by linarith
    have hvI : u + δ ∈ Icc u (u + δ) := ⟨hv.le, le_rfl⟩
    have hvv : ((u + δ, u + δ) : ℝ × ℝ) ∈ S.D := h3 ⟨by
      rw [Metric.mem_ball]; exact (hdist hvI hvI).trans_lt hδ3', ⟨by change 1 ≤ u + δ; linarith, le_rfl⟩⟩
    have huv : ((u, u + δ) : ℝ × ℝ) ∈ S.D := mem_u S hvv ⟨hu, hv.le⟩
    obtain ⟨x, hx, e1⟩ := exists_hasDerivAt_eq_slope (fun x => S.r x (u + δ)) (fun x => S.nu x (u + δ)) hv
      ((ray_u S S.r_C1.cont hvv).mono (Icc_subset_Icc_left hu))
      (fun x hx => S.r_C1.deriv_u x (u + δ) (mem_u S hvv ⟨hu.trans hx.1.le, hx.2.le⟩) (hu.trans_lt hx.1) hx.2)
    obtain ⟨y, hy, e2⟩ := exists_hasDerivAt_eq_slope (fun y => S.r u y) (fun y => S.lam u y) hv
      (ray_v S S.r_C1.cont huv) (fun y hy => S.r_C1.deriv_v u y (mem_v S huv ⟨hy.1.le, hy.2.le⟩) hy.1)
    rw [S.r_centre _ hvv] at e1
    rw [S.r_centre _ h] at e2
    have e3 : S.lam u y = -S.nu x (u + δ) := by rw [e1, e2]; ring
    have h4 := h1 (x := (u, y)) (mem_v S huv ⟨hy.1.le, hy.2.le⟩)
      ((hdist ⟨le_rfl, hv.le⟩ ⟨hy.1.le, hy.2.le⟩).trans_lt hδ1')
    have h5 := h2 (x := (x, u + δ)) (mem_u S hvv ⟨hu.trans hx.1.le, hx.2.le⟩)
      ((hdist ⟨hx.1.le, hx.2.le⟩ hvI).trans_lt hδ2')
    change dist (S.lam u y) (S.lam u u) < ε / 2 at h4
    change dist (S.nu x (u + δ)) (S.nu u u) < ε / 2 at h5
    rw [Real.dist_eq, abs_lt] at h4 h5
    rw [abs_le]
    constructor <;> linarith [h4.1, h4.2, h5.1, h5.2]
  have h6 : |S.lam u u + S.nu u u| = 0 := le_antisymm (le_of_forall_pos_le_add (fun ε hε => by
    rw [zero_add]; exact key ε hε)) (abs_nonneg _)
  linarith [abs_eq_zero.1 h6]

/-- the line element of the centre: `√Ω² = 2γ` -/
theorem centre_element {u : ℝ} (h : (u, u) ∈ S.D) : Real.sqrt (S.Omega2 u u) = 2 * S.gamma u u := by
  have h1 := lam_centre S h
  have h2 := gamma_pos S h
  have h3 : S.Omega2 u u = (2 * S.gamma u u) ^ 2 := by
    unfold Development.Omega2 Development.gamma
    rw [h1, S.m_centre u h, S.r_centre u h]; ring
  rw [h3, Real.sqrt_sq (by linarith)]

section
variable {S} {us : ℝ} (hN : S.NakedSingularity us)
include hN

lemma nmem {u v : ℝ} (a : 1 ≤ u) (b : u < us) (c : u ≤ v) : (u, v) ∈ S.D := by
  rw [hN.domain]; exact ⟨a, b, c⟩

/-- the integrand of `bondi` is continuous and positive: the integrals have no junk value -/
theorem bondi_no_junk {u v : ℝ} (hu : 1 ≤ u) (hus : u < us) (huv : u < v) :
    IntervalIntegrable (fun x => S.gamma x v) volume 1 u ∧ ∀ x ∈ Icc 1 u, 0 < S.gamma x v :=
  ⟨(ray_u S (gamma_cont S) (nmem hN hu hus huv.le)).intervalIntegrable_of_Icc hu,
    fun _ hx => gamma_pos S (mem_u S (nmem hN hu hus huv.le) hx)⟩

/-- **the centre has finite proper time to the future of the initial cone**, at most `2T` -/
theorem centre_time : ∃ T : ℝ, ∀ u, 1 ≤ u → u < us → ∫ x in (1 : ℝ)..u, Real.sqrt (S.Omega2 x x) ≤ 2 * T := by
  obtain ⟨T, hT⟩ := hN.bondi
  refine ⟨T, fun u hu hus => ?_⟩
  have hD : (u, u + 1) ∈ S.D := nmem hN hu hus (by linarith)
  have hdiag : ContinuousOn (fun x => S.gamma x x) (Icc 1 u) :=
    (gamma_cont S).comp (f := fun x : ℝ => ((x, x) : ℝ × ℝ)) (by fun_prop)
      (fun x hx => nmem hN hx.1 (hx.2.trans_lt hus) le_rfl)
  have h1 : ∫ x in (1 : ℝ)..u, Real.sqrt (S.Omega2 x x) = ∫ x in (1 : ℝ)..u, 2 * S.gamma x x := by
    refine intervalIntegral.integral_congr (fun x hx => ?_)
    rw [uIcc_of_le hu] at hx
    exact centre_element S (nmem hN hx.1 (hx.2.trans_lt hus) le_rfl)
  rw [h1, intervalIntegral.integral_const_mul]
  refine mul_le_mul_of_nonneg_left (le_trans ?_ (hT u (u + 1) hu hus (by linarith))) (by norm_num)
  refine intervalIntegral.integral_mono_on hu (hdiag.intervalIntegrable_of_Icc hu)
    ((ray_u S (gamma_cont S) hD).intervalIntegrable_of_Icc hu) (fun x hx => ?_)
  exact gamma_mono S (mem_u S hD hx) ⟨le_rfl, by linarith [hx.2]⟩

/-- **the affine lengths of the ingoing null geodesics, normalised on the initial cone, are bounded by
`2T`**, uniformly in `v` (the claim in the docstring of `NakedSingularity`) -/
theorem affine_bounded (hn : S.Normalised) : ∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v →
    ∫ x in (1 : ℝ)..u, S.Omega2 x v / S.Omega2 1 v ≤ 2 * T := by
  obtain ⟨T, hT⟩ := hN.bondi
  refine ⟨T, fun u v hu hus huv => ?_⟩
  have hD : (u, v) ∈ S.D := nmem hN hu hus huv.le
  have hv : 1 ≤ v := hu.trans huv.le
  have h11 : ((1 : ℝ), (1 : ℝ)) ∈ S.D := S.D_init 1 le_rfl
  have h1v : ((1 : ℝ), v) ∈ S.D := S.D_init v hv
  have hg1 : 1 / 2 ≤ S.gamma 1 v := by
    have e1 : S.gamma 1 1 = 1 / 2 := by
      unfold Development.gamma
      rw [← lam_centre S h11, hn 1 le_rfl, S.m_centre 1 h11]; simp
    rw [← e1]; exact gamma_mono S h1v ⟨le_rfl, hv⟩
  have hO : ∀ {x : ℝ}, S.Omega2 x v = 4 * S.lam x v * S.gamma x v := fun {x} => by
    unfold Development.Omega2 Development.gamma; ring
  have hO1 := Om_pos S h1v
  refine le_trans (intervalIntegral.integral_mono_on hu
    (((ray_u S (Om_cont S) hD).div_const _).intervalIntegrable_of_Icc hu)
    ((continuousOn_const.mul (ray_u S (gamma_cont S) hD)).intervalIntegrable_of_Icc hu)
    (g := fun x => 2 * S.gamma x v) (fun x hx => ?_)) ?_
  · have hxD := mem_u S hD hx
    rw [div_le_iff₀ hO1, hO, hO]
    have a1 := lam_anti S hxD
    have a2 := gamma_pos S hxD
    have a3 := S.lam_pos 1 v h1v
    have a4 : S.lam x v * S.gamma x v ≤ S.lam 1 v * S.gamma x v := mul_le_mul_of_nonneg_right a1 a2.le
    have a5 : S.lam 1 v * S.gamma x v * 1 ≤ S.lam 1 v * S.gamma x v * (2 * S.gamma 1 v) :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    linarith
  · rw [intervalIntegral.integral_const_mul]
    exact mul_le_mul_of_nonneg_left (hT u v hu hus huv) (by norm_num)

/-- every outgoing cone is future complete: `∫ Ω² dv = ∞` -/
theorem cone_complete {u : ℝ} (hu : 1 ≤ u) (hus : u < us) :
    Tendsto (fun V => ∫ y in u..V, S.Omega2 u y) atTop atTop := by
  have h0 : (u, u) ∈ S.D := nmem hN hu hus le_rfl
  have hg := gamma_pos S h0
  have h1 : Tendsto (fun V => 4 * S.gamma u u * S.r u V) atTop atTop :=
    (hN.r_infty u hu hus).const_mul_atTop (by linarith)
  refine tendsto_atTop_mono' atTop ?_ h1
  filter_upwards [eventually_ge_atTop u] with V hV
  have hD : (u, V) ∈ S.D := nmem hN hu hus hV
  have h2 : ∫ y in u..V, S.lam u y = S.r u V := by
    have := intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hV (ray_v S S.r_C1.cont hD)
      (fun y hy => S.r_C1.deriv_v u y (mem_v S hD ⟨hy.1.le, hy.2.le⟩) hy.1)
      ((ray_v S S.lam_C1.cont hD).intervalIntegrable_of_Icc hV)
    rw [this, S.r_centre u h0, sub_zero]
  rw [← h2, ← intervalIntegral.integral_const_mul]
  refine intervalIntegral.integral_mono_on hV
    ((continuousOn_const.mul (ray_v S S.lam_C1.cont hD)).intervalIntegrable_of_Icc hV)
    ((ray_v S (Om_cont S) hD).intervalIntegrable_of_Icc hV) (fun y hy => ?_)
  have hyD := mem_v S hD hy
  have e : S.Omega2 u y = 4 * S.lam u y * S.gamma u y := by
    unfold Development.Omega2 Development.gamma; ring
  rw [e]
  have a1 := gamma_mono S hyD ⟨le_rfl, hy.1⟩
  have a2 := S.lam_pos u y hyD
  nlinarith [mul_le_mul_of_nonneg_left a1 a2.le]

/-- **the last cone `u = us` reaches infinity** (item of (N) in `solution.md` that is not listed in
`NakedSingularity`): `r(u,v) ≥ (v-1)/2 - T` for all `u < us` -/
theorem last_cone (hn : S.Normalised) : ∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → (v - 1) / 2 - T ≤ S.r u v := by
  obtain ⟨T, hT⟩ := hN.bondi
  refine ⟨T, fun u v hu hus huv => ?_⟩
  have hD : (u, v) ∈ S.D := nmem hN hu hus huv.le
  have h1 : ∫ x in (1 : ℝ)..u, S.nu x v = S.r u v - S.r 1 v :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hu (ray_u S S.r_C1.cont hD)
      (fun x hx => S.r_C1.deriv_u x v (mem_u S hD ⟨hx.1.le, hx.2.le⟩) hx.1 (hx.2.trans huv))
      ((ray_u S S.nu_C1.cont hD).intervalIntegrable_of_Icc hu)
  have h2 : ∫ x in (1 : ℝ)..u, -S.nu x v ≤ ∫ x in (1 : ℝ)..u, S.gamma x v := by
    refine intervalIntegral.integral_mono_on hu ((ray_u S S.nu_C1.cont hD).neg.intervalIntegrable_of_Icc hu)
      ((ray_u S (gamma_cont S) hD).intervalIntegrable_of_Icc hu) (fun x hx => ?_)
    have hxD := mem_u S hD hx
    have a1 := f_pos S hxD
    have a2 := m_nonneg S hxD
    have a3 := Development.r_pos hxD (hx.2.trans_lt huv)
    have a4 := S.nu_neg x v hxD
    have a5 : 0 ≤ 2 * S.m x v / S.r x v := by positivity
    unfold Development.gamma
    rw [le_div_iff₀ a1]
    nlinarith
  rw [intervalIntegral.integral_neg, h1, LocMain.r_one hn (hu.trans huv.le)] at h2
  linarith [hT u v hu hus huv]

/-- **the Bondi time is finite**: for `γ_∞(x) = sup_v γ(x,v) = lim_{v→∞} γ(x,v)` and all `u < us`,
`∫_1^u γ_∞ dx ≤ T` -/
theorem bondi_infinity : ∃ T : ℝ, ∀ u, 1 ≤ u → u < us →
    ∫⁻ x in Icc 1 u, ⨆ n : ℕ, ENNReal.ofReal (S.gamma x (us + n)) ≤ ENNReal.ofReal T := by
  obtain ⟨T, hT⟩ := hN.bondi
  refine ⟨T, fun u hu hus => ?_⟩
  have hv : ∀ n : ℕ, u < us + n := fun n => hus.trans_le (by linarith [(Nat.cast_nonneg n : (0:ℝ) ≤ n)])
  have hD : ∀ n : ℕ, (u, us + n) ∈ S.D := fun n => nmem hN hu hus (hv n).le
  have hcont : ∀ n : ℕ, ContinuousOn (fun x => S.gamma x (us + n)) (Icc 1 u) := fun n =>
    ray_u S (gamma_cont S) (hD n)
  rw [lintegral_iSup' (fun n => ((hcont n).aemeasurable measurableSet_Icc).ennreal_ofReal) (by
    filter_upwards [ae_restrict_mem measurableSet_Icc] with x hx
    intro n k hnk
    refine ENNReal.ofReal_le_ofReal (gamma_mono S (mem_u S (hD k) hx) ⟨?_, ?_⟩)
    · exact (hx.2.trans (hv n).le)
    · have : (n : ℝ) ≤ k := Nat.cast_le.2 hnk
      linarith)]
  refine iSup_le (fun n => ?_)
  rw [← ofReal_integral_eq_lintegral_ofReal ((hcont n).integrableOn_Icc) (by
    filter_upwards [ae_restrict_mem measurableSet_Icc] with x hx
    exact (gamma_pos S (mem_u S (hD n) hx)).le)]
  refine ENNReal.ofReal_le_ofReal ?_
  rw [integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le hu]
  exact hT u (us + n) hu hus (hv n)

/-- a naked singularity is not complete, and `us` is determined by `S` -/
theorem not_complete' : ¬ S.IngoingComplete := by
  intro hcon
  have h2 : ((us, us) : ℝ × ℝ) ∈ Q := ⟨hN.one_lt.le, le_rfl⟩
  rw [← (Development.ingoingComplete_iff _).1 hcon, hN.domain] at h2
  exact lt_irrefl _ h2.2.1

theorem us_unique {us' : ℝ} (hN' : S.NakedSingularity us') : us = us' := by
  have key : ∀ {a b : ℝ}, S.NakedSingularity a → S.NakedSingularity b → ¬ a < b := by
    intro a b ha hb hab
    have h1 : ((a, a) : ℝ × ℝ) ∈ S.D := nmem hb ha.one_lt.le hab le_rfl
    rw [ha.domain] at h1
    exact lt_irrefl _ h1.2.1
  exact le_antisymm (not_lt.1 (key hN' hN)) (not_lt.1 (key hN hN'))
end

end Trapped

end ScalarCollapse
