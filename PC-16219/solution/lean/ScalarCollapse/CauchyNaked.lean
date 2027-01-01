import ScalarCollapse.CauchyCritMain

/-!
# What a naked singularity in the sense of `CauchyDev.NakedSingularity` is

A `NakedSingularity` is not complete, and no larger development contains it: near a regular point of
the centre `2m/r³` is bounded, so `(us, us)` cannot be added. The centre ends after finite proper
time, the last cone `u = us` reaches infinity, and the outgoing cones are complete. Also: a
development with a trapped or marginally trapped sphere is not complete (its outgoing null geodesic
through this sphere is incomplete), a complete maximal development covers all of `E` ((F3) of
`solution.md`, section 8, with completeness of the radial null geodesics only), and the supremum in
the theorem about critical solutions is positive and not attained.

Written by the referee of `reviews/review48_lean_critical_statement.md`; the part on the proper time `∫ Ω du` of the
centre by the referee of `reviews/review51_last_changes_lean.md`; the last part (names in dot notation) was added.
-/

open Set Filter Topology MeasureTheory

set_option linter.unusedVariables false
set_option maxHeartbeats 1000000
noncomputable section

namespace ScalarCollapse.CauchyDev
namespace NakedAux

variable (S : CauchyDev)

lemma coneMem {u v0 v : ℝ} (h0 : (u, v0) ∈ E) (h : (u, v) ∈ S.D) :
    ∀ y ∈ Icc v0 v, (u, y) ∈ S.D := fun y hy => by
  have h1 : 0 ≤ u + v0 := h0.1
  have h2 : u ≤ v0 := h0.2
  exact S.D_past u v u y h ⟨by show 0 ≤ u + y; linarith [hy.1], h2.trans hy.1⟩ le_rfl hy.2

lemma coneCont {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u v0 v : ℝ}
    (h0 : (u, v0) ∈ E) (h : (u, v) ∈ S.D) : ContinuousOn (fun y => F u y) (Icc v0 v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun y hy => coneMem S h0 h y hy)

lemma rayMem {u0 u v : ℝ} (h0 : (u0, v) ∈ E) (h : (u, v) ∈ S.D) :
    ∀ x ∈ Icc u0 u, (x, v) ∈ S.D := fun x hx => by
  have h1 : 0 ≤ u0 + v := h0.1
  have h2 : u ≤ v := (S.D_sub h).2
  exact S.D_past u v x v h ⟨by show 0 ≤ x + v; linarith [hx.1], hx.2.trans h2⟩ hx.2 le_rfl

lemma rayCont {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u0 u v : ℝ}
    (h0 : (u0, v) ∈ E) (h : (u, v) ∈ S.D) : ContinuousOn (fun x => F x v) (Icc u0 u) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn (fun x hx => rayMem S h0 h x hx)

/-- **A trapped sphere** (`∂_v r < 0` off the centre) makes an outgoing radial null geodesic
incomplete. -/
theorem trapped_not_complete {u v0 : ℝ} (h : (u, v0) ∈ S.D) (huv : u < v0)
    (hl : S.lam u v0 < 0) : ¬ S.OutgoingComplete := by
  intro hc
  have hE := S.D_sub h
  have hE1 : 0 ≤ u + v0 := hE.1
  have hO := S.Om_pos u v0 h
  obtain ⟨c, hc0⟩ : ∃ c, c = -(S.lam u v0 / S.Om u v0) := ⟨_, rfl⟩
  have hcpos : 0 < c := by rw [hc0, neg_pos]; exact div_neg_of_neg_of_pos hl hO
  obtain ⟨v, hv, hvD, hlt⟩ := hc u v0 h (S.r u v0 / c)
  have hmem := coneMem S hE hvD
  -- Raychaudhuri: `∂_v r/Ω²` is nonincreasing
  have hq : ∀ z ∈ Icc v0 v, S.lam u z / S.Om u z ≤ S.lam u v0 / S.Om u v0 := by
    intro z hz
    have hzD := hmem z hz
    refine le_of_deriv_nonpos (F := fun y => S.lam u y / S.Om u y)
      (F' := fun y => -(S.r u y * S.φv u y ^ 2) / S.Om u y) hz.1
      ((coneCont S S.lam_C1.cont hE hzD).div (coneCont S S.Om_C1.cont hE hzD)
        (fun y hy => (S.Om_pos u y (hmem y ⟨hy.1, hy.2.trans hz.2⟩)).ne')) (fun y hy => ?_)
      (fun y hy => ?_)
    · have hy' := hmem y ⟨hy.1.le, hy.2.le.trans hz.2⟩
      have h1 : 0 < u + y := by linarith [hy.1]
      have h2 : u < y := huv.trans hy.1
      have hO' := (S.Om_pos u y hy').ne'
      refine ((S.lam_C1.deriv_v u y hy' h1 h2).fun_div (S.Om_C1.deriv_v u y hy' h1 h2)
        hO').congr_deriv ?_
      have h3 := S.eq_vv u y hy'
      rw [div_eq_div_iff (pow_ne_zero 2 hO') hO']
      linear_combination (S.Om u y) * h3
    · have hy' := hmem y ⟨hy.1.le, hy.2.le.trans hz.2⟩
      have h1 := S.r_pos u y hy' (huv.trans hy.1)
      have h2 := S.Om_pos u y hy'
      have h3 : 0 ≤ S.r u y * S.φv u y ^ 2 / S.Om u y := by positivity
      rw [neg_div]
      linarith
  have hcl := coneCont S S.lam_C1.cont hE hvD
  have hcO := coneCont S S.Om_C1.cont hE hvD
  have hint : ∫ y in v0..v, S.lam u y = S.r u v - S.r u v0 :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hv (coneCont S S.r_C1.cont hE hvD)
      (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1])
        (huv.trans hy.1)) (hcl.intervalIntegrable_of_Icc hv)
  have hle : ∫ y in v0..v, S.lam u y ≤ ∫ y in v0..v, -c * S.Om u y := by
    refine intervalIntegral.integral_mono_on hv (hcl.intervalIntegrable_of_Icc hv)
      ((continuousOn_const.mul hcO).intervalIntegrable_of_Icc hv) (fun y hy => ?_)
    have h1 := hq y hy
    have h2 := S.Om_pos u y (hmem y hy)
    rw [hc0, neg_neg]
    rwa [div_le_iff₀ h2] at h1
  rw [hint, intervalIntegral.integral_const_mul] at hle
  have h5 := S.r_pos u v hvD (huv.trans_le hv)
  rw [div_lt_iff₀ hcpos] at hlt
  linarith

/-- `∂_u(r ∂_v r) = -Ω²/4 < 0`: next to a marginally trapped sphere there are trapped ones. -/
theorem marginal_not_complete {u v0 : ℝ} (h : (u, v0) ∈ S.D) (huv : u < v0)
    (hl : S.lam u v0 ≤ 0) : ¬ S.OutgoingComplete := by
  have hE1 : 0 ≤ u + v0 := (S.D_sub h).1
  -- a point of the domain with a larger `u`
  have h1 := S.D_open (u, v0) h
  obtain ⟨ε, hε, h2⟩ := Metric.mem_nhdsWithin_iff.1 h1
  obtain ⟨u', hu1, hu2, hu3⟩ : ∃ u', u < u' ∧ u' < u + ε ∧ u' < v0 :=
    ⟨min ((u + v0) / 2) (u + ε / 2), lt_min (by linarith) (by linarith),
      (min_le_right _ _).trans_lt (by linarith), (min_le_left _ _).trans_lt (by linarith)⟩
  have h3 : (u', v0) ∈ S.D := by
    refine h2 ⟨?_, ⟨by show 0 ≤ u' + v0; linarith, hu3.le⟩⟩
    rw [Metric.mem_ball, Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt]
    refine ⟨⟨by show -ε < u' - u; linarith, by show u' - u < ε; linarith⟩, ?_⟩
    show |v0 - v0| < ε
    simpa using hε
  have hmem := rayMem S (S.D_sub h) h3
  have h4 := lt_of_deriv_pos (F := fun x => -(S.r x v0 * S.lam x v0))
    (F' := fun x => S.Om x v0 / 4) hu1
    ((rayCont S S.r_C1.cont (S.D_sub h) h3).mul (rayCont S S.lam_C1.cont (S.D_sub h) h3)).neg
    (fun x hx => by
      have hx' := hmem x ⟨hx.1.le, hx.2.le⟩
      have h5 : 0 < x + v0 := by linarith [hx.1]
      have h6 : x < v0 := hx.2.trans hu3
      refine ((S.r_C1.deriv_u x v0 hx' h5 h6).fun_mul
        (S.lam_C1.deriv_u x v0 hx' h5 h6)).fun_neg.congr_deriv ?_
      have h7 := S.eq_uv x v0 hx'
      linear_combination -h7)
    (fun x hx => by
      have := S.Om_pos x v0 (hmem x ⟨hx.1.le, hx.2.le⟩)
      positivity)
  have h5 := S.r_pos u v0 h huv
  have h6 := S.r_pos u' v0 h3 hu3
  have h7 : S.r u v0 * S.lam u v0 ≤ 0 := mul_nonpos_of_nonneg_of_nonpos h5.le hl
  have h8 : S.r u' v0 * S.lam u' v0 < 0 := by linarith
  exact trapped_not_complete S h3 hu3 (by
    by_contra h9
    exact absurd (mul_nonneg h6.le (not_lt.1 h9)) (not_le.2 h8))

/-- So a complete development contains no trapped or marginally trapped sphere, and a development
with such a sphere is not complete in the sense of the theorem. -/
theorem complete_lam_pos (hc : S.Complete) {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) :
    0 < S.lam u v := by
  by_contra hn
  exact marginal_not_complete S h huv (not_lt.1 hn) hc.1

/-- (F1): `∂_u r < 0` on `{u ≥ 0}` off the centre. -/
theorem nu_neg {u v : ℝ} (h : (u, v) ∈ S.D) (hu : 0 ≤ u) (huv : u < v) : S.nu u v < 0 := by
  have hE : (u, u) ∈ E := ⟨by show 0 ≤ u + u; linarith, le_rfl⟩
  have hmem := coneMem S hE h
  have h4 := lt_of_deriv_pos (F := fun y => -(S.r u y * S.nu u y))
    (F' := fun y => S.Om u y / 4) huv
    ((coneCont S S.r_C1.cont hE h).mul (coneCont S S.nu_C1.cont hE h)).neg
    (fun y hy => by
      have hy' := hmem y ⟨hy.1.le, hy.2.le⟩
      have h5 : 0 < u + y := by linarith [hy.1]
      refine ((S.r_C1.deriv_v u y hy' h5 hy.1).fun_mul
        (S.nu_C1.deriv_v u y hy' h5 hy.1)).fun_neg.congr_deriv ?_
      have h7 := S.eq_uv u y hy'
      linear_combination -h7)
    (fun y hy => by
      have := S.Om_pos u y (hmem y ⟨hy.1.le, hy.2.le⟩)
      positivity)
  have h5 : S.r u u = 0 := S.r_centre u (hmem u ⟨le_rfl, huv.le⟩)
  simp only [h5, zero_mul, neg_zero] at h4
  have h6 := S.r_pos u v h huv
  by_contra h9
  have := mul_nonneg h6.le (not_lt.1 h9)
  linarith

/-- An ingoing ray that crosses `u = 0` and does not reach the centre has finite affine length. -/
theorem ray_finite {v : ℝ} (hv0 : 0 < v) (hn : (v, v) ∉ S.D) (hz : (0, v) ∈ S.D) :
    ¬ S.IngoingComplete := by
  intro hc
  have h0 : (-v, v) ∈ S.D := S.D_init v hv0.le
  have hlt : ∀ {u}, (u, v) ∈ S.D → u < v := fun {u} h => by
    rcases (S.D_sub h).2.eq_or_lt with h' | h'
    · have h'' : u = v := h'
      rw [h''] at h
      exact absurd h hn
    · exact h'
  -- `c = -ν/Ω²` at `u = 0`
  have hE0 : ((0 : ℝ), v) ∈ E := S.D_sub hz
  have hEm : (-v, v) ∈ E := S.D_sub h0
  have hO := S.Om_pos 0 v hz
  have hn0 := nu_neg S hz le_rfl hv0
  obtain ⟨c, hc0⟩ : ∃ c, c = -(S.nu 0 v / S.Om 0 v) := ⟨_, rfl⟩
  have hcpos : 0 < c := by rw [hc0, neg_pos]; exact div_neg_of_neg_of_pos hn0 hO
  obtain ⟨u, huD, hu⟩ := hc v hv0.le hn ((∫ x in (-v)..0, S.Om x v) + S.r 0 v / c)
  have hr0 := S.r_pos 0 v hz hv0
  have hrc : 0 < S.r 0 v / c := by positivity
  rcases le_total u 0 with h1 | h1
  · -- the integral is monotone in the end point
    have h2 : ∫ x in (-v)..u, S.Om x v ≤ ∫ x in (-v)..0, S.Om x v := by
      have hu' : -v ≤ u := by
        have h : 0 ≤ u + v := (S.D_sub huD).1
        linarith
      have hcont := rayCont S S.Om_C1.cont hEm hz
      have hi1 : IntervalIntegrable (fun x => S.Om x v) volume (-v) u :=
        (hcont.mono (Icc_subset_Icc le_rfl h1)).intervalIntegrable_of_Icc hu'
      have hi2 : IntervalIntegrable (fun x => S.Om x v) volume u 0 :=
        (hcont.mono (Icc_subset_Icc hu' le_rfl)).intervalIntegrable_of_Icc h1
      rw [← intervalIntegral.integral_add_adjacent_intervals hi1 hi2]
      have : 0 ≤ ∫ x in u..0, S.Om x v := intervalIntegral.integral_nonneg h1 (fun x hx =>
        (S.Om_pos x v (rayMem S hEm hz x ⟨hu'.trans hx.1, hx.2⟩)).le)
      linarith
    linarith
  · have hmem := rayMem S hE0 huD
    have hq : ∀ z ∈ Icc 0 u, S.nu z v / S.Om z v ≤ S.nu 0 v / S.Om 0 v := by
      intro z hz'
      have hzD := hmem z hz'
      refine le_of_deriv_nonpos (F := fun x => S.nu x v / S.Om x v)
        (F' := fun x => -(S.r x v * S.φu x v ^ 2) / S.Om x v) hz'.1
        ((rayCont S S.nu_C1.cont hE0 hzD).div (rayCont S S.Om_C1.cont hE0 hzD)
          (fun x hx => (S.Om_pos x v (hmem x ⟨hx.1, hx.2.trans hz'.2⟩)).ne')) (fun x hx => ?_)
        (fun x hx => ?_)
      · have hx' := hmem x ⟨hx.1.le, hx.2.le.trans hz'.2⟩
        have h1 : 0 < x + v := by linarith [hx.1]
        have h2 : x < v := hlt hx'
        have hO' := (S.Om_pos x v hx').ne'
        refine ((S.nu_C1.deriv_u x v hx' h1 h2).fun_div (S.Om_C1.deriv_u x v hx' h1 h2)
          hO').congr_deriv ?_
        have h3 := S.eq_uu x v hx'
        rw [div_eq_div_iff (pow_ne_zero 2 hO') hO']
        linear_combination (S.Om x v) * h3
      · have hx' := hmem x ⟨hx.1.le, hx.2.le.trans hz'.2⟩
        have h1 := S.r_pos x v hx' (hlt hx')
        have h2 := S.Om_pos x v hx'
        have h3 : 0 ≤ S.r x v * S.φu x v ^ 2 / S.Om x v := by positivity
        rw [neg_div]
        linarith
    have hcl := rayCont S S.nu_C1.cont hE0 huD
    have hcO := rayCont S S.Om_C1.cont hE0 huD
    have hint : ∫ x in (0 : ℝ)..u, S.nu x v = S.r u v - S.r 0 v :=
      intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le h1 (rayCont S S.r_C1.cont hE0 huD)
        (fun x hx => S.r_C1.deriv_u x v (hmem x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1])
          (hlt (hmem x ⟨hx.1.le, hx.2.le⟩))) (hcl.intervalIntegrable_of_Icc h1)
    have hle : ∫ x in (0 : ℝ)..u, S.nu x v ≤ ∫ x in (0 : ℝ)..u, -c * S.Om x v := by
      refine intervalIntegral.integral_mono_on h1 (hcl.intervalIntegrable_of_Icc h1)
        ((continuousOn_const.mul hcO).intervalIntegrable_of_Icc h1) (fun x hx => ?_)
      have h3 := hq x hx
      have h4 := S.Om_pos x v (hmem x hx)
      rw [hc0, neg_neg]
      rwa [div_le_iff₀ h4] at h3
    rw [hint, intervalIntegral.integral_const_mul] at hle
    have h5 := S.r_pos u v huD (hlt huD)
    have hi1 : IntervalIntegrable (fun x => S.Om x v) volume (-v) 0 :=
      (rayCont S S.Om_C1.cont hEm hz).intervalIntegrable_of_Icc (by linarith)
    have hi2 : IntervalIntegrable (fun x => S.Om x v) volume 0 u :=
      hcO.intervalIntegrable_of_Icc h1
    rw [← intervalIntegral.integral_add_adjacent_intervals hi1 hi2] at hu
    have h6 : S.r 0 v / c < ∫ x in (0 : ℝ)..u, S.Om x v := by linarith
    rw [div_lt_iff₀ hcpos] at h6
    linarith

/-- A naked singularity is not complete. -/
theorem naked_not_complete {us : ℝ} (h : S.NakedSingularity us) : ¬ S.Complete := by
  intro hc
  have h1 := h.pos
  refine ray_finite S h1 ?_ ?_ hc.2
  · rw [h.domain]
    exact fun h2 => lt_irrefl _ h2.2
  · rw [h.domain]
    exact ⟨⟨by show 0 ≤ 0 + us; linarith, h1.le⟩, h1⟩

/-- (F3) of `solution.md` for the notion of completeness in Lean: a complete development that
satisfies the first extension principle covers all of `E`. Only radial null geodesics are used. -/
theorem complete_domain (hc : S.Complete) (hm : S.Maximal) : S.D = E := by
  -- `∂_v r ≥ 0` everywhere
  have hl : ∀ u v, (u, v) ∈ S.D → 0 ≤ S.lam u v := by
    intro u v h
    rcases (S.D_sub h).2.lt_or_eq with h1 | h1
    · exact (complete_lam_pos S hc h h1).le
    · have h1 : u = v := h1
      subst h1
      -- the centre: a limit of points off the centre
      by_contra hn
      have h2 : ∀ᶠ q in 𝓝[S.D] ((u, u) : ℝ × ℝ), S.lam q.1 q.2 < 0 :=
        (S.lam_C1.cont (u, u) h).eventually (gt_mem_nhds (not_le.1 hn))
      obtain ⟨ε, hε, h3⟩ := Metric.mem_nhdsWithin_iff.1 (h2.and self_mem_nhdsWithin)
      obtain ⟨ε', hε', h3'⟩ := Metric.mem_nhdsWithin_iff.1 (S.D_open (u, u) h)
      obtain ⟨δ, hδ, hδ1, hδ2⟩ : ∃ δ, 0 < δ ∧ δ < ε ∧ δ < ε' :=
        ⟨min ε ε' / 2, by positivity, by
          have := min_le_left ε ε'; have := lt_min hε hε'; linarith, by
          have := min_le_right ε ε'; have := lt_min hε hε'; linarith⟩
      have h4 : ∀ e, δ < e → ((u, u + δ) : ℝ × ℝ) ∈ Metric.ball ((u, u) : ℝ × ℝ) e := by
        intro e he
        rw [Metric.mem_ball, Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq]
        refine ⟨by show |u - u| < e; simp; linarith, ?_⟩
        show |u + δ - u| < e
        rw [add_sub_cancel_left, abs_of_pos hδ]
        exact he
      have h0 : 0 ≤ u + u := (S.D_sub h).1
      have h5 : (u, u + δ) ∈ S.D :=
        h3' ⟨h4 ε' hδ2, ⟨by show 0 ≤ u + (u + δ); linarith, by show u ≤ u + δ; linarith⟩⟩
      have h6 : S.lam u (u + δ) < 0 := (h3 ⟨h4 ε hδ1, h5⟩).1
      exact absurd (complete_lam_pos S hc h5 (by linarith)) (not_lt.2 h6.le)
  -- the first point of the centre that is missing
  have hcentre : ∀ v, 0 ≤ v → (v, v) ∈ S.D := by
    by_contra hn
    push Not at hn
    obtain ⟨w, hw, hwn⟩ := hn
    let N : Set ℝ := {v | 0 ≤ v ∧ (v, v) ∉ S.D}
    have hN : N.Nonempty := ⟨w, hw, hwn⟩
    have hNb : BddBelow N := ⟨0, fun v hv => hv.1⟩
    obtain ⟨V, hV⟩ : ∃ V, V = sInf N := ⟨_, rfl⟩
    have hV0 : 0 ≤ V := by rw [hV]; exact le_csInf hN (fun v hv => hv.1)
    have hbelow : ∀ v, 0 ≤ v → v < V → (v, v) ∈ S.D := by
      intro v h1 h2
      by_contra h3
      rw [hV] at h2
      exact absurd (csInf_le hNb (⟨h1, h3⟩ : v ∈ N)) (not_le.2 h2)
    -- `(V,V)` is missing, because the domain is open
    have hVn : (V, V) ∉ S.D := by
      intro h
      obtain ⟨ε, hε, h3⟩ := Metric.mem_nhdsWithin_iff.1 (S.D_open (V, V) h)
      obtain ⟨v, hv, hv2⟩ := exists_lt_of_csInf_lt hN (show sInf N < V + ε by rw [← hV]; linarith)
      have hv3 : V ≤ v := by rw [hV]; exact csInf_le hNb hv
      refine hv.2 (h3 ⟨?_, ⟨by show 0 ≤ v + v; linarith [hv.1], le_rfl⟩⟩)
      rw [Metric.mem_ball, Prod.dist_eq, max_lt_iff, Real.dist_eq]
      have : |v - V| < ε := by rw [abs_lt]; constructor <;> linarith
      exact ⟨this, this⟩
    have hVpos : 0 < V := by
      rcases hV0.eq_or_lt with h | h
      · rw [← h] at hVn
        have := S.D_init 0 le_rfl
        simp only [neg_zero] at this
        exact absurd this hVn
      · exact h
    have hstrip : ∀ u v, (u, v) ∈ E → v < V → (u, v) ∈ S.D := fun u v h1 h2 => by
      have h3 : 0 ≤ u + v := h1.1
      have h4 : u ≤ v := h1.2
      exact S.D_past v v u v (hbelow v (by linarith) h2) h1 h4 le_rfl
    -- the ray `v = V` is in the domain for all `u < V`
    have hray : ∀ u, -V ≤ u → u < V → (u, V) ∈ S.D := by
      by_contra hn
      push Not at hn
      obtain ⟨a, ha1, ha2, ha3⟩ := hn
      let M : Set ℝ := {u | -V ≤ u ∧ u < V ∧ (u, V) ∉ S.D}
      have hM : M.Nonempty := ⟨a, ha1, ha2, ha3⟩
      have hMb : BddBelow M := ⟨-V, fun u hu => hu.1⟩
      obtain ⟨U, hU⟩ : ∃ U, U = sInf M := ⟨_, rfl⟩
      have hU1 : -V ≤ U := by rw [hU]; exact le_csInf hM (fun u hu => hu.1)
      have hU2 : U < V := by rw [hU]; exact (csInf_le hMb ⟨ha1, ha2, ha3⟩).trans_lt ha2
      have hUb : ∀ u, -V ≤ u → u < U → (u, V) ∈ S.D := by
        intro u h1 h2
        by_contra h3
        rw [hU] at h2
        exact absurd (csInf_le hMb (⟨h1, h2.trans (hU ▸ hU2), h3⟩ : u ∈ M)) (not_le.2 h2)
      have hUE : (U, V) ∈ E := ⟨by show 0 ≤ U + V; linarith, hU2.le⟩
      have hUD : (U, V) ∈ S.D := by
        refine hm.off_centre U V hUE hU2 (fun u v h1 h2 h3 h4 => ?_)
        have h5 : (u, v) ∈ S.D := by
          rcases h3.lt_or_eq with h6 | h6
          · exact hstrip u v h1 h6
          · subst h6
            have h7 : 0 ≤ u + v := h1.1
            exact hUb u (by linarith) (lt_of_le_of_ne h2 (fun h8 => h4 (by rw [h8])))
        exact ⟨h5, hl u v h5⟩
      obtain ⟨ε, hε, h3⟩ := Metric.mem_nhdsWithin_iff.1 (S.D_open (U, V) hUD)
      obtain ⟨u, hu, hu2⟩ := exists_lt_of_csInf_lt hM (show sInf M < U + ε by rw [← hU]; linarith)
      have hu3 : U ≤ u := by rw [hU]; exact csInf_le hMb hu
      refine hu.2.2 (h3 ⟨?_, ⟨by show 0 ≤ u + V; linarith [hu.1], hu.2.1.le⟩⟩)
      rw [Metric.mem_ball, Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq]
      refine ⟨by show |u - U| < ε; rw [abs_lt]; constructor <;> linarith, ?_⟩
      show |V - V| < ε
      simpa using hε
    exact ray_finite S hVpos hVn (hray 0 (by linarith) hVpos) hc.2
  refine Subset.antisymm S.D_sub (fun p hp => ?_)
  have h1 : 0 ≤ p.1 + p.2 := hp.1
  have h2 : p.1 ≤ p.2 := hp.2
  exact S.D_past p.2 p.2 p.1 p.2 (hcentre p.2 (by linarith)) hp h2 le_rfl

/-- Near a point `(w,w)` of the domain, `w > 0` (a regular point of the centre), `2m/r³` is
bounded. -/
theorem curvature_bdd {w : ℝ} (hw0 : 0 < w) (hw : (w, w) ∈ S.D) : ∃ C ε : ℝ, 0 < ε ∧
    ∀ u v, (u, v) ∈ S.D → w - ε < u → u < v → v < w + ε → 2 * S.m u v / S.r u v ^ 3 ≤ C := by
  have hOw := S.Om_pos w w hw
  -- `λ(w,w) > 0`
  have hlw : 0 < S.lam w w := by
    have h1 := S.eq_uv w w hw
    rw [S.r_centre w hw, zero_mul, zero_add] at h1
    have hne : S.lam w w ≠ 0 := fun h => by rw [h, zero_mul] at h1; linarith
    refine lt_of_le_of_ne ?_ hne.symm
    by_contra hn
    have h2 : ∀ᶠ q in 𝓝[S.D] ((w, w) : ℝ × ℝ), S.lam q.1 q.2 < 0 :=
      (S.lam_C1.cont (w, w) hw).eventually (gt_mem_nhds (not_le.1 hn))
    obtain ⟨ε, hε, h3⟩ := Metric.mem_nhdsWithin_iff.1 h2
    obtain ⟨ε', hε', h3'⟩ := Metric.mem_nhdsWithin_iff.1 (S.D_open (w, w) hw)
    obtain ⟨δ, hδ, hδ1, hδ2⟩ : ∃ δ, 0 < δ ∧ δ < ε ∧ δ < ε' :=
      ⟨min ε ε' / 2, by positivity, by
        have := min_le_left ε ε'; have := lt_min hε hε'; linarith, by
        have := min_le_right ε ε'; have := lt_min hε hε'; linarith⟩
    have h4 : ∀ e y, w ≤ y → y ≤ w + δ → δ < e →
        ((w, y) : ℝ × ℝ) ∈ Metric.ball ((w, w) : ℝ × ℝ) e := by
      intro e y hy1 hy2 he
      rw [Metric.mem_ball, Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq]
      refine ⟨by show |w - w| < e; simp; linarith, ?_⟩
      show |y - w| < e
      rw [abs_lt]
      constructor <;> linarith
    have h5 : (w, w + δ) ∈ S.D := h3' ⟨h4 ε' _ (by linarith) le_rfl hδ2,
      ⟨by show 0 ≤ w + (w + δ); linarith, by show w ≤ w + δ; linarith⟩⟩
    have hE : (w, w) ∈ E := S.D_sub hw
    have hmem := coneMem S hE h5
    have h6 := le_of_deriv_nonpos (F := fun y => S.r w y) (F' := fun y => S.lam w y)
      (by linarith : w ≤ w + δ) (coneCont S S.r_C1.cont hE h5)
      (fun y hy => S.r_C1.deriv_v w y (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1]) hy.1)
      (fun y hy => (h3 (a := (w, y)) ⟨h4 ε y hy.1.le hy.2.le hδ1, hmem y ⟨hy.1.le, hy.2.le⟩⟩ :
        S.lam w y < 0).le)
    simp only [S.r_centre w hw] at h6
    exact absurd (S.r_pos w (w + δ) h5 (by linarith)) (not_lt.2 h6)
  -- the derivative of `2m` is `r² λ g`
  obtain ⟨g, hg⟩ : ∃ g : ℝ → ℝ → ℝ, g = fun u v =>
    -4 * S.nu u v * S.φv u v ^ 2 / (S.Om u v * S.lam u v) := ⟨_, rfl⟩
  have hgc : ContinuousWithinAt (fun p : ℝ × ℝ => g p.1 p.2) S.D (w, w) := by
    rw [hg]
    exact ((continuousWithinAt_const.mul (S.nu_C1.cont (w, w) hw)).mul
      ((S.φ_C1.cont_v (w, w) hw).pow 2)).div ((S.Om_C1.cont (w, w) hw).mul
      (S.lam_C1.cont (w, w) hw)) (mul_pos hOw hlw).ne'
  have h1 : ∀ᶠ q in 𝓝[S.D] ((w, w) : ℝ × ℝ), |g q.1 q.2| < |g w w| + 1 ∧ 0 < S.lam q.1 q.2 :=
    (hgc.abs.eventually (gt_mem_nhds (lt_add_one _))).and
      ((S.lam_C1.cont (w, w) hw).eventually (lt_mem_nhds hlw))
  obtain ⟨ε, hε, h2⟩ := Metric.mem_nhdsWithin_iff.1 h1
  obtain ⟨A, hA⟩ : ∃ A, A = |g w w| + 1 := ⟨_, rfl⟩
  refine ⟨A / 3, min ε w, lt_min hε hw0, fun u v huv a b c => ?_⟩
  have hm1 := min_le_left ε w
  have hm2 := min_le_right ε w
  have hu : 0 < u := by linarith
  have hE : (u, u) ∈ E := ⟨by show 0 ≤ u + u; linarith, le_rfl⟩
  have hmem := coneMem S hE huv
  have hball : ∀ y ∈ Icc u v, |g u y| < A ∧ 0 < S.lam u y := fun y hy => by
    rw [hA]
    refine h2 (a := (u, y)) ⟨?_, hmem y hy⟩
    rw [Metric.mem_ball, Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt]
    exact ⟨⟨by show -ε < u - w; linarith, by show u - w < ε; linarith⟩,
      ⟨by show -ε < y - w; linarith [hy.1], by show y - w < ε; linarith [hy.2]⟩⟩
  have hr0 : S.r u u = 0 := S.r_centre u (hmem u ⟨le_rfl, b.le⟩)
  have e := le_of_deriv_nonpos
    (F := fun y => 2 * (S.r u y / 2 * (1 + 4 * S.lam u y * S.nu u y / S.Om u y)) -
      A * S.r u y ^ 3 / 3)
    (F' := fun y => S.r u y ^ 2 * S.lam u y * (g u y - A)) b.le
    (((continuousOn_const.mul (((coneCont S S.r_C1.cont hE huv).div_const 2).mul
      (continuousOn_const.add (((continuousOn_const.mul (coneCont S S.lam_C1.cont hE huv)).mul
        (coneCont S S.nu_C1.cont hE huv)).div (coneCont S S.Om_C1.cont hE huv)
        (fun y hy => (S.Om_pos u y (hmem y hy)).ne'))))).sub
      ((continuousOn_const.mul ((coneCont S S.r_C1.cont hE huv).pow 3)).div_const 3)))
    (fun y hy => by
      have hy' := hmem y ⟨hy.1.le, hy.2.le⟩
      have h5 : 0 < u + y := by linarith [hy.1]
      have hO' := (S.Om_pos u y hy').ne'
      have hl' := (hball y ⟨hy.1.le, hy.2.le⟩).2.ne'
      have d1 := S.r_C1.deriv_v u y hy' h5 hy.1
      have d2 := S.lam_C1.deriv_v u y hy' h5 hy.1
      have d3 := S.nu_C1.deriv_v u y hy' h5 hy.1
      have d4 := S.Om_C1.deriv_v u y hy' h5 hy.1
      refine ((((d1.div_const 2).fun_mul ((((d2.const_mul 4).fun_mul d3).fun_div d4
        hO').const_add 1)).const_mul 2).fun_sub (((d1.fun_pow 3).const_mul A).div_const
        3)).congr_deriv ?_
      have h6 := S.eq_uv u y hy'
      have h7 := S.eq_vv u y hy'
      rw [hg]
      push_cast
      field_simp
      linear_combination (4 * S.r u y * S.nu u y) * h7 + (4 * S.lam u y * S.Om u y) * h6)
    (fun y hy => by
      have h5 := hball y ⟨hy.1.le, hy.2.le⟩
      have h6 := (le_abs_self (g u y)).trans h5.1.le
      exact mul_nonpos_of_nonneg_of_nonpos (by have := h5.2; positivity) (by linarith))
  simp only [hr0] at e
  norm_num at e
  have hr := S.r_pos u v huv b
  rw [div_le_iff₀ (by positivity)]
  unfold CauchyDev.m
  linarith

/-- As for characteristic data: the curvature condition excludes every larger development. -/
theorem naked_inextendible (S S' : CauchyDev) {us : ℝ} (h : S.NakedSingularity us)
    (hsub : S.D ⊆ S'.D) (hr : ∀ u v, (u, v) ∈ S.D → S'.r u v = S.r u v)
    (hm : ∀ u v, (u, v) ∈ S.D → S'.m u v = S.m u v) : S'.D = S.D := by
  refine Subset.antisymm (fun p hp => ?_) hsub
  by_contra hn
  have h1 := S'.D_sub hp
  have h2 : us ≤ p.1 := by
    by_contra h3
    exact hn (by rw [h.domain]; exact ⟨h1, not_le.1 h3⟩)
  have hus := h.pos
  have h4 : (us, us) ∈ S'.D := S'.D_past p.1 p.2 us us hp ⟨by show 0 ≤ us + us; linarith, le_rfl⟩
    h2 (h2.trans h1.2)
  obtain ⟨C, ε, hε, h5⟩ := curvature_bdd S' hus h4
  obtain ⟨u, v, a1, a2, a3, a4, a5⟩ := h.curvature C ε hε
  have h6 := h5 u v (hsub a1) a2 a3 a4
  rw [hr u v a1, hm u v a1] at h6
  linarith

/-- The integrand of the Bondi time in `NakedSingularity` is positive. -/
theorem bondi_pos {us : ℝ} (h : S.NakedSingularity us) {u v : ℝ} (hu : 0 ≤ u) (hus : u < us)
    (huv : u < v) : 0 < -S.nu u v / (1 - 2 * S.m u v / S.r u v) := by
  have h1 : (u, v) ∈ S.D := by
    rw [h.domain]; exact ⟨⟨by show 0 ≤ u + v; linarith, huv.le⟩, hus⟩
  exact div_pos (by linarith [nu_neg S h1 hu huv]) (gStar_pos.trans_le (h.gap u v h1 hu huv))

/-- The supremum in the theorem: it is positive, at most one, not attained, and the critical
solution is not complete. -/
theorem sup_facts (S : ℝ → CauchyDev) (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, CauchyDev.ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0)
    (h0 : (S 0).Complete) (h1 : ¬ (S 1).Complete) :
    ¬ (S (sSup {t ∈ Icc (0 : ℝ) 1 | (S t).Complete})).Complete ∧
    0 < sSup {t ∈ Icc (0 : ℝ) 1 | (S t).Complete} ∧
    sSup {t ∈ Icc (0 : ℝ) 1 | (S t).Complete} ≤ 1 ∧
    sSup {t ∈ Icc (0 : ℝ) 1 | (S t).Complete} ∉ {t ∈ Icc (0 : ℝ) 1 | (S t).Complete} := by
  obtain ⟨us, h⟩ := CauchyDev.critical_naked_singularity S hmax hdep hω hK hs0 hA h0 h1
  have h2 := naked_not_complete _ h
  have h0A : (0 : ℝ) ∈ {t ∈ Icc (0 : ℝ) 1 | (S t).Complete} := ⟨⟨le_rfl, zero_le_one⟩, h0⟩
  have hb : BddAbove {t ∈ Icc (0 : ℝ) 1 | (S t).Complete} := ⟨1, fun t ht => ht.1.2⟩
  refine ⟨h2, lt_of_le_of_ne (le_csSup hb h0A) (fun h3 => h2 ?_),
    csSup_le ⟨0, h0A⟩ (fun t ht => ht.1.2), fun h3 => h2 h3.2⟩
  rw [← h3]
  exact h0

/-- The set of complete parameters is open in `[0,1]`. -/
theorem complete_open (S : ℝ → CauchyDev) (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, CauchyDev.ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0) {t0 : ℝ} (ht0 : t0 ∈ Icc (0 : ℝ) 1)
    (hc : (S t0).Complete) : ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, (S t).Complete := by
  by_contra hnot
  have h1 : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, (S s).Complete := fun h =>
    h.self_of_nhdsWithin ht0 hc
  obtain ⟨us, h⟩ := CauchyDev.boundary_naked_singularity S hmax hdep hω hK hs0 hA ht0 h1
    (not_eventually.1 hnot)
  exact naked_not_complete _ h hc

/-! ### Consequences of the fields -/


/-- Raychaudhuri: `∂_v r/Ω²` is nonincreasing in `v`. -/
lemma lamOm_anti {u v0 v : ℝ} (h0 : (u, v0) ∈ S.D) (h : (u, v) ∈ S.D) (hv : v0 ≤ v) :
    S.lam u v / S.Om u v ≤ S.lam u v0 / S.Om u v0 := by
  have hE := S.D_sub h0
  have hE1 : 0 ≤ u + v0 := hE.1
  have hE2 : u ≤ v0 := hE.2
  have hmem := coneMem S hE h
  refine le_of_deriv_nonpos (F := fun y => S.lam u y / S.Om u y)
    (F' := fun y => -(S.r u y * S.φv u y ^ 2) / S.Om u y) hv
    ((coneCont S S.lam_C1.cont hE h).div (coneCont S S.Om_C1.cont hE h)
      (fun y hy => (S.Om_pos u y (hmem y hy)).ne')) (fun y hy => ?_) (fun y hy => ?_)
  · have hy' := hmem y ⟨hy.1.le, hy.2.le⟩
    have h1 : 0 < u + y := by linarith [hy.1]
    have h2 : u < y := hE2.trans_lt hy.1
    have hO' := (S.Om_pos u y hy').ne'
    refine ((S.lam_C1.deriv_v u y hy' h1 h2).fun_div (S.Om_C1.deriv_v u y hy' h1 h2)
      hO').congr_deriv ?_
    have h3 := S.eq_vv u y hy'
    rw [div_eq_div_iff (pow_ne_zero 2 hO') hO']
    linear_combination (S.Om u y) * h3
  · have hy' := hmem y ⟨hy.1.le, hy.2.le⟩
    have h1 := S.r_pos u y hy' (hE2.trans_lt hy.1)
    have h2 := S.Om_pos u y hy'
    have h3 : 0 ≤ S.r u y * S.φv u y ^ 2 / S.Om u y := by positivity
    rw [neg_div]
    linarith

lemma two_m_nonneg {u v : ℝ} (h : (u, v) ∈ S.D) (hu : 0 ≤ u) (huv : u < v) : 0 ≤ S.m u v := by
  have hE : (u, u) ∈ E := ⟨by show 0 ≤ u + u; linarith, le_rfl⟩
  have hmem := coneMem S hE h
  have hr0 : S.r u u = 0 := S.r_centre u (hmem u ⟨le_rfl, huv.le⟩)
  have e := le_of_deriv_nonpos
    (F := fun y => -(S.r u y / 2 * (1 + 4 * S.lam u y * S.nu u y / S.Om u y)))
    (F' := fun y => 2 * S.r u y ^ 2 * S.nu u y * S.φv u y ^ 2 / S.Om u y) huv.le
    (((coneCont S S.r_C1.cont hE h).div_const 2).mul
      (continuousOn_const.add (((continuousOn_const.mul (coneCont S S.lam_C1.cont hE h)).mul
        (coneCont S S.nu_C1.cont hE h)).div (coneCont S S.Om_C1.cont hE h)
        (fun y hy => (S.Om_pos u y (hmem y hy)).ne')))).neg
    (fun y hy => by
      have hy' := hmem y ⟨hy.1.le, hy.2.le⟩
      have h5 : 0 < u + y := by linarith [hy.1]
      have hO' := (S.Om_pos u y hy').ne'
      have d1 := S.r_C1.deriv_v u y hy' h5 hy.1
      have d2 := S.lam_C1.deriv_v u y hy' h5 hy.1
      have d3 := S.nu_C1.deriv_v u y hy' h5 hy.1
      have d4 := S.Om_C1.deriv_v u y hy' h5 hy.1
      refine ((d1.div_const 2).fun_mul ((((d2.const_mul 4).fun_mul d3).fun_div d4
        hO').const_add 1)).fun_neg.congr_deriv ?_
      have h6 := S.eq_uv u y hy'
      have h7 := S.eq_vv u y hy'
      field_simp
      linear_combination (-4 * S.r u y * S.nu u y) * h7 + (-4 * S.lam u y * S.Om u y) * h6)
    (fun y hy => by
      have hy' := hmem y ⟨hy.1.le, hy.2.le⟩
      have h1 := nu_neg S hy' hu hy.1
      have h2 := S.Om_pos u y hy'
      refine div_nonpos_of_nonpos_of_nonneg ?_ h2.le
      exact mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonneg_of_nonpos (by positivity) h1.le)
        (sq_nonneg _))
  simp only [hr0] at e
  norm_num at e
  unfold CauchyDev.m
  linarith

variable {S}

lemma nakedMem {us : ℝ} (h : S.NakedSingularity us) {u v : ℝ} (h1 : 0 ≤ u + v) (h2 : u < us)
    (h3 : u ≤ v) : (u, v) ∈ S.D := by rw [h.domain]; exact ⟨⟨h1, h3⟩, h2⟩

/-- In a naked singularity all outgoing radial null geodesics are complete. So only the ingoing
ones (those with `v ≥ us`) and the centre are incomplete. -/
theorem naked_outgoing_complete {us : ℝ} (h : S.NakedSingularity us) : S.OutgoingComplete := by
  intro u v0 h0 C
  have hE := S.D_sub h0
  have hE1 : 0 ≤ u + v0 := hE.1
  have hE2 : u ≤ v0 := hE.2
  have hus : u < us := by rw [h.domain] at h0; exact h0.2
  have hO := S.Om_pos u v0 h0
  have hl := h.lam_pos u v0 h0
  obtain ⟨c, hc⟩ : ∃ c, c = S.lam u v0 / S.Om u v0 := ⟨_, rfl⟩
  have hcpos : 0 < c := by rw [hc]; positivity
  have h4 := (h.r_infty u hus).eventually (eventually_gt_atTop (S.r u v0 + c * |C|))
  obtain ⟨v, hv, hv0⟩ := (h4.and (eventually_ge_atTop v0)).exists
  have hD : (u, v) ∈ S.D := nakedMem h (by linarith) hus (hE2.trans hv0)
  refine ⟨v, hv0, hD, ?_⟩
  have hmem := coneMem S hE hD
  have hcl := coneCont S S.lam_C1.cont hE hD
  have hcO := coneCont S S.Om_C1.cont hE hD
  have hint : ∫ y in v0..v, S.lam u y = S.r u v - S.r u v0 :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hv0 (coneCont S S.r_C1.cont hE hD)
      (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1])
        (hE2.trans_lt hy.1)) (hcl.intervalIntegrable_of_Icc hv0)
  have hle : ∫ y in v0..v, S.lam u y ≤ ∫ y in v0..v, c * S.Om u y := by
    refine intervalIntegral.integral_mono_on hv0 (hcl.intervalIntegrable_of_Icc hv0)
      ((continuousOn_const.mul hcO).intervalIntegrable_of_Icc hv0) (fun y hy => ?_)
    have h1 := lamOm_anti S h0 (hmem y hy) hy.1
    have h2 := S.Om_pos u y (hmem y hy)
    rw [hc]
    rwa [div_le_iff₀ h2] at h1
  rw [hint, intervalIntegral.integral_const_mul] at hle
  have h5 : c * |C| < c * ∫ y in v0..v, S.Om u y := by linarith
  exact (le_abs_self C).trans_lt (lt_of_mul_lt_mul_left h5 hcpos.le)

lemma rayCont0 {us : ℝ} (h : S.NakedSingularity us) {F : ℝ → ℝ → ℝ}
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u v : ℝ} (h1 : 0 ≤ u) (h2 : u < us)
    (h3 : u ≤ v) : ContinuousOn (fun x => F x v) (Icc 0 u) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn
    (fun (x : ℝ) (hx : x ∈ Icc 0 u) => nakedMem h (by linarith [hx.1, h1.trans h3])
      (hx.2.trans_lt h2) (hx.2.trans h3))

lemma bondiInt {us : ℝ} (h : S.NakedSingularity us) {u v : ℝ} (h1 : 0 ≤ u) (h2 : u < us)
    (h3 : u < v) :
    IntervalIntegrable (fun x => -S.nu x v / (1 - 2 * S.m x v / S.r x v)) volume 0 u := by
  have hmem : ∀ x ∈ Icc 0 u, (x, v) ∈ S.D := fun x hx =>
    nakedMem h (by linarith [hx.1]) (hx.2.trans_lt h2) (hx.2.trans h3.le)
  have hlt : ∀ x ∈ Icc 0 u, x < v := fun x hx => hx.2.trans_lt h3
  refine ContinuousOn.intervalIntegrable_of_Icc h1 ?_
  have hO : ∀ x ∈ Icc 0 u, S.Om x v ≠ 0 := fun x hx => (S.Om_pos x v (hmem x hx)).ne'
  have hm : ContinuousOn (fun x => S.m x v) (Icc 0 u) := by
    unfold CauchyDev.m
    exact ((rayCont0 h S.r_C1.cont h1 h2 h3.le).div_const 2).mul (continuousOn_const.add
      (((continuousOn_const.mul (rayCont0 h S.lam_C1.cont h1 h2 h3.le)).mul
        (rayCont0 h S.nu_C1.cont h1 h2 h3.le)).div (rayCont0 h S.Om_C1.cont h1 h2 h3.le) hO))
  exact ((rayCont0 h S.nu_C1.cont h1 h2 h3.le).neg).div (continuousOn_const.sub
    ((continuousOn_const.mul hm).div (rayCont0 h S.r_C1.cont h1 h2 h3.le)
      (fun x hx => (S.r_pos x v (hmem x hx) (hlt x hx)).ne')))
    (fun x hx => (gStar_pos.trans_le (h.gap x v (hmem x hx) hx.1 (hlt x hx))).ne')

/-- On the centre `-∂_u r (u,u) ≤ γ(u,v)`, `γ = -∂_u r/(1-2m/r) = Ω²/(4 ∂_v r)`. -/
lemma centre_le {us : ℝ} (h : S.NakedSingularity us) {u v : ℝ} (h1 : 0 ≤ u) (h2 : u < us)
    (h3 : u < v) : -S.nu u u ≤ -S.nu u v / (1 - 2 * S.m u v / S.r u v) := by
  have hD : (u, v) ∈ S.D := nakedMem h (by linarith) h2 h3.le
  have hC : (u, u) ∈ S.D := nakedMem h (by linarith) h2 le_rfl
  have a1 := lamOm_anti S hC hD h3.le
  have a2 := h.lam_pos u u hC
  have a3 := h.lam_pos u v hD
  have a4 := S.Om_pos u u hC
  have a5 := S.Om_pos u v hD
  have a6 := S.r_pos u v hD h3
  have a7 := nu_neg S hD h1 h3
  have e1 := S.eq_uv u u hC
  rw [S.r_centre u hC, zero_mul, zero_add] at e1
  have e2 : 1 - 2 * S.m u v / S.r u v = -4 * S.lam u v * S.nu u v / S.Om u v := by
    unfold CauchyDev.m; field_simp; ring
  have e3 : -S.nu u v / (1 - 2 * S.m u v / S.r u v) = S.Om u v / (4 * S.lam u v) := by
    rw [e2]; have := a7.ne; field_simp
  have e4 : -S.nu u u = S.Om u u / (4 * S.lam u u) := by
    rw [eq_div_iff (by positivity)]; linarith
  rw [e3, e4]
  rw [div_le_div_iff₀ a5 a4] at a1
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  linarith

/-- **The centre ends after finite proper time.** On the centre `Ω² = 4 λ (-ν)`, `λ = -ν`, so the
proper time between `O` and `(u,u)` is `2 ∫ (-ν)(x,x) dx`. -/
theorem centre_time {us : ℝ} (h : S.NakedSingularity us) : ∃ T : ℝ, ∀ u, 0 ≤ u → u < us →
    ∫ x in (0 : ℝ)..u, -S.nu x x ≤ T := by
  obtain ⟨T, hT⟩ := h.bondi
  refine ⟨T, fun u h1 h2 => ?_⟩
  refine le_trans ?_ (hT u (u + 1) h1 h2 (lt_add_one u))
  have hc : ContinuousOn (fun x => -S.nu x x) (Icc 0 u) :=
    (S.nu_C1.cont.comp (f := fun x : ℝ => ((x, x) : ℝ × ℝ))
      (continuous_id.prodMk continuous_id).continuousOn
      (fun (x : ℝ) (hx : x ∈ Icc 0 u) => nakedMem h (by linarith [hx.1])
        (hx.2.trans_lt h2) le_rfl)).neg
  refine intervalIntegral.integral_mono_on h1 (hc.intervalIntegrable_of_Icc h1)
    (bondiInt h h1 h2 (lt_add_one u)) (fun x hx => ?_)
  exact centre_le h hx.1 (hx.2.trans_lt h2) (by linarith [hx.2])

/-- **The last cone reaches infinity**: `r(u,v) ≥ r(0,v) - T` for all `0 ≤ u < us`. -/
theorem last_cone {us : ℝ} (h : S.NakedSingularity us) : ∃ T : ℝ, ∀ u v, 0 ≤ u → u < us → u < v →
    S.r 0 v - T ≤ S.r u v := by
  obtain ⟨T, hT⟩ := h.bondi
  refine ⟨T, fun u v h1 h2 h3 => ?_⟩
  have hmem : ∀ x ∈ Icc 0 u, (x, v) ∈ S.D := fun x hx =>
    nakedMem h (by linarith [hx.1]) (hx.2.trans_lt h2) (hx.2.trans h3.le)
  have hcn := rayCont0 h S.nu_C1.cont h1 h2 h3.le
  have hint : ∫ x in (0 : ℝ)..u, -S.nu x v = -S.r u v - -S.r 0 v :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le h1
      (rayCont0 h S.r_C1.cont h1 h2 h3.le).neg
      (fun x hx => (S.r_C1.deriv_u x v (hmem x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1])
        (hx.2.trans h3)).neg)
      (hcn.neg.intervalIntegrable_of_Icc h1)
  have hle := intervalIntegral.integral_mono_on h1 (hcn.neg.intervalIntegrable_of_Icc h1)
    (bondiInt h h1 h2 h3) (fun x hx => by
      have hD := hmem x hx
      have hlt := hx.2.trans_lt h3
      have a1 := h.gap x v hD hx.1 hlt
      have a2 := two_m_nonneg S hD hx.1 hlt
      have a3 := S.r_pos x v hD hlt
      have a4 := nu_neg S hD hx.1 hlt
      have a5 : 0 ≤ 2 * S.m x v / S.r x v := by positivity
      have a6 := gStar_pos
      show -S.nu x v ≤ -S.nu x v / (1 - 2 * S.m x v / S.r x v)
      rw [le_div_iff₀ (by linarith)]
      nlinarith)
  have h5 := hT u v h1 h2 h3
  have h6 : ∫ x in (0 : ℝ)..u, -S.nu x v ≤ T := hle.trans h5
  rw [hint] at h6
  linarith

/-! ### The proper time of the centre, `∫ Ω du`

Written by the referee of `reviews/review51_last_changes_lean.md`. -/

/-- `∂_v r = -∂_u r` on the centre, for `u > 0` -/
theorem lam_centre (S : CauchyDev) {u : ℝ} (hu : 0 < u) (h : (u, u) ∈ S.D) :
    S.lam u u = -S.nu u u := by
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
      rw [Metric.mem_ball]; exact (hdist hvI hvI).trans_lt hδ3',
        ⟨by show 0 ≤ u + δ + (u + δ); linarith, le_rfl⟩⟩
    have m1 : ∀ x ∈ Icc u (u + δ), ((x, u + δ) : ℝ × ℝ) ∈ S.D := fun x hx =>
      S.mem_u (u0 := u) hvv (by linarith) hx
    have m2 : ∀ y ∈ Icc u (u + δ), ((u, y) : ℝ × ℝ) ∈ S.D := fun y hy =>
      S.mem_v (v0 := u) (m1 u ⟨le_rfl, hv.le⟩) (by linarith) le_rfl hy
    obtain ⟨x, hx, e1⟩ := exists_hasDerivAt_eq_slope (fun x => S.r x (u + δ)) (fun x => S.nu x (u + δ)) hv
      (S.cont_line_u (u0 := u) S.r_C1.cont hvv (by linarith))
      (fun x hx => S.r_C1.deriv_u x (u + δ) (m1 x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1]) hx.2)
    obtain ⟨y, hy, e2⟩ := exists_hasDerivAt_eq_slope (fun y => S.r u y) (fun y => S.lam u y) hv
      (S.cont_line_v (v0 := u) S.r_C1.cont (m1 u ⟨le_rfl, hv.le⟩) (by linarith) le_rfl)
      (fun y hy => S.r_C1.deriv_v u y (m2 y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1]) hy.1)
    rw [S.r_centre _ hvv] at e1
    rw [S.r_centre _ h] at e2
    have e3 : S.lam u y = -S.nu x (u + δ) := by rw [e1, e2]; ring
    have h4 := h1 (x := (u, y)) (m2 y ⟨hy.1.le, hy.2.le⟩)
      ((hdist ⟨le_rfl, hv.le⟩ ⟨hy.1.le, hy.2.le⟩).trans_lt hδ1')
    have h5 := h2 (x := (x, u + δ)) (m1 x ⟨hx.1.le, hx.2.le⟩)
      ((hdist ⟨hx.1.le, hx.2.le⟩ hvI).trans_lt hδ2')
    change dist (S.lam u y) (S.lam u u) < ε / 2 at h4
    change dist (S.nu x (u + δ)) (S.nu u u) < ε / 2 at h5
    rw [Real.dist_eq, abs_lt] at h4 h5
    rw [abs_le]
    constructor <;> linarith [h4.1, h4.2, h5.1, h5.2]
  have h6 : |S.lam u u + S.nu u u| = 0 := le_antisymm (le_of_forall_pos_le_add (fun ε hε => by
    rw [zero_add]; exact key ε hε)) (abs_nonneg _)
  linarith [abs_eq_zero.1 h6]

/-- The line element of the centre is `√Ω² = 2 (-∂_u r)`; so the proper time in
`CauchyDev.NakedSingularity.centre_time` is `2 ∫ (-∂_u r)(x,x) dx`, as the docstring says. -/
theorem centre_element (S : CauchyDev) {u : ℝ} (hu : 0 < u) (h : (u, u) ∈ S.D)
    (hl : 0 < S.lam u u) : Real.sqrt (S.Om u u) = 2 * (-S.nu u u) := by
  have h1 := lam_centre S hu h
  have h2 := S.lam_mul_nu_centre h
  have h3 : S.Om u u = (2 * (-S.nu u u)) ^ 2 := by
    rw [h1] at h2; nlinarith
  rw [h3, Real.sqrt_sq (by linarith)]

/-- The centre has finite proper time, `∫ √Ω²(x,x) dx`, at most `2B` for every bound `B` of the Bondi integrals
in `NakedSingularity.bondi` -/
theorem centre_time_const {S : CauchyDev} {us B : ℝ} (h : S.NakedSingularity us)
    (hB : ∀ u v, 0 ≤ u → u < us → u < v →
      ∫ x in (0 : ℝ)..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) ≤ B)
    {u : ℝ} (hu : 0 ≤ u) (hus : u < us) :
    ∫ x in (0 : ℝ)..u, Real.sqrt (S.Om x x) ≤ 2 * B := by
  have hmem : ∀ {x y : ℝ}, 0 ≤ x → x < us → x ≤ y → ((x, y) : ℝ × ℝ) ∈ S.D := fun {x y} a b c => by
    rw [h.domain]; exact ⟨⟨by show 0 ≤ x + y; linarith, c⟩, b⟩
  have e1 : ∫ x in (0 : ℝ)..u, Real.sqrt (S.Om x x) = ∫ x in (0 : ℝ)..u, 2 * (-S.nu x x) := by
    refine intervalIntegral.integral_congr_ae ?_
    refine Eventually.of_forall (fun x hx => ?_)
    rw [uIoc_of_le hu] at hx
    have hD := hmem hx.1.le (hx.2.trans_lt hus) le_rfl
    exact centre_element S hx.1 hD (h.lam_pos x x hD)
  rw [e1, intervalIntegral.integral_const_mul]
  refine mul_le_mul_of_nonneg_left (le_trans ?_ (hB u (u + 1) hu hus (lt_add_one u))) (by norm_num)
  have hc : ContinuousOn (fun x => -S.nu x x) (Icc 0 u) :=
    (S.nu_C1.cont.comp (f := fun x : ℝ => ((x, x) : ℝ × ℝ))
      (continuous_id.prodMk continuous_id).continuousOn
      (fun (x : ℝ) (hx : x ∈ Icc 0 u) => hmem hx.1 (hx.2.trans_lt hus) le_rfl)).neg
  refine intervalIntegral.integral_mono_on hu (hc.intervalIntegrable_of_Icc hu)
    (bondiInt h hu hus (lt_add_one u)) (fun x hx => ?_)
  exact centre_le h hx.1 (hx.2.trans_lt hus) (by linarith [hx.2])

end NakedAux

/-! ### The consequences in dot notation -/

namespace NakedSingularity

variable {S : CauchyDev} {us : ℝ}

/-- A naked singularity is not complete. -/
theorem not_complete (h : S.NakedSingularity us) : ¬ S.Complete := NakedAux.naked_not_complete S h

/-- A naked singularity has no extension: a development that contains `S` has the same domain. -/
theorem inextendible (h : S.NakedSingularity us) (S' : CauchyDev) (hsub : S.D ⊆ S'.D)
    (hr : ∀ u v, (u, v) ∈ S.D → S'.r u v = S.r u v)
    (hm : ∀ u v, (u, v) ∈ S.D → S'.m u v = S.m u v) : S'.D = S.D :=
  NakedAux.naked_inextendible S S' h hsub hr hm

/-- The centre ends after finite proper time, which is `2 ∫ (-∂_u r)(x,x) dx`. -/
theorem centre_time (h : S.NakedSingularity us) :
    ∃ T : ℝ, ∀ u, 0 ≤ u → u < us → ∫ x in (0 : ℝ)..u, -S.nu x x ≤ T := NakedAux.centre_time h

/-- The proper time of the centre after `Σ`, `∫ Ω(x,x) dx`, is at most `2B` for every bound `B` of the Bondi
integrals `∫ γ du`, `γ = -∂_u r/(1 - 2m/r)`. -/
theorem centre_time_const (h : S.NakedSingularity us) {B : ℝ}
    (hB : ∀ u v, 0 ≤ u → u < us → u < v → ∫ x in (0 : ℝ)..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) ≤ B)
    {u : ℝ} (hu : 0 ≤ u) (hus : u < us) : ∫ x in (0 : ℝ)..u, Real.sqrt (S.Om x x) ≤ 2 * B :=
  NakedAux.centre_time_const h hB hu hus

/-- The last cone `u = us` reaches infinity: `r(u,v) ≥ r(0,v) - T` for all `0 ≤ u < us`. -/
theorem last_cone (h : S.NakedSingularity us) :
    ∃ T : ℝ, ∀ u v, 0 ≤ u → u < us → u < v → S.r 0 v - T ≤ S.r u v := NakedAux.last_cone h

/-- The outgoing radial null geodesics are complete. -/
theorem outgoing_complete (h : S.NakedSingularity us) : S.OutgoingComplete :=
  NakedAux.naked_outgoing_complete h

end NakedSingularity

end ScalarCollapse.CauchyDev
