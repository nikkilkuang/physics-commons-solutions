import ScalarCollapse.CauchyEinsteinConv
import ScalarCollapse.CauchyGeodesicFacts

/-!
# The geodesics of the four-dimensional metric and `CauchyDev.CausalGeodesic`

Off the centre the curves in the definition `CauchyDev.CausalGeodesic` (a path in the `(u, v)`-plane and the square of the angular
momentum) are, up to rotations, the future directed causal geodesics of the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)`:

* `CauchyDev.causalGeodesic_of_geodesic`: every future directed causal geodesic of the metric (off the centre and off the axis of
  the coordinates) gives a `CausalGeodesic`, and its angular momentum is constant;
* `CauchyDev.geodesic_of_causalGeodesic`: every `CausalGeodesic` that does not meet the centre comes from such a geodesic, in the
  plane `θ = π/2`.

The next argument is on paper, not in Lean. The axis of the coordinates is no restriction: off the centre the point on the sphere
stays where it is or moves along a great circle, and a rotation takes this circle to `θ = π/2`. The coordinates do not cover the
centre; geodesics that meet it are not treated in this file, except for their parts off the centre.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

open ScalarCollapse.Einstein

variable {S : CauchyDev} {b a : ℝ}

/-- the chain rule along a curve -/
lemma deriv_along {U : Set (ℝ × ℝ)} (hU : IsOpen U) {F : ℝ × ℝ → ℝ} (hF : ContDiffOn ℝ 1 F U) {c d : ℝ → ℝ}
    {c' d' s : ℝ} (hc : HasDerivAt c c' s) (hd : HasDerivAt d d' s) (h : (c s, d s) ∈ U) :
    HasDerivAt (fun t => F (c t, d t)) (pu F (c s, d s) * c' + pv F (c s, d s) * d') s := by
  have h1 : DifferentiableAt ℝ F (c s, d s) := (hF.contDiffAt (hU.mem_nhds h)).differentiableAt (by norm_num)
  have h2 : HasDerivAt (fun t => F (c t, d t)) (fderiv ℝ F (c s, d s) (c', d')) s :=
    HasFDerivAt.comp_hasDerivAt (f := fun t => ((c t, d t) : ℝ × ℝ)) s h1.hasFDerivAt (hc.prodMk hd)
  refine h2.congr_deriv ?_
  rw [pu_eq hU hF h, pv_eq hU hF h]
  have : ((c', d') : ℝ × ℝ) = c' • ((1, 0) : ℝ × ℝ) + d' • ((0, 1) : ℝ × ℝ) := by simp
  rw [this, map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul]; ring

/-- the Christoffel symbols of a development -/
lemma christoffel_dev (S : CauchyDev) {x : Fin 4 → ℝ} (hx : (x 0, x 1) ∈ S.innerD) (hs : Real.sin (x 2) ≠ 0)
    (i j k : Fin 4) : christoffel S.metric4 i j k x =
      Gam (S.Om (x 0) (x 1)) (S.Omu (x 0) (x 1)) (S.Omv (x 0) (x 1)) (S.r (x 0) (x 1)) (S.nu (x 0) (x 1))
        (S.lam (x 0) (x 1)) (Real.sin (x 2)) (Real.cos (x 2)) i j k := by
  have h := christoffel_eq (isOpen_inner S) (C1E.contDiffOn_one S.r_C1) (O := fun p => S.Om p.1 p.2) hx
    (S.Om_pos _ _ hx.1).ne' (S.r_pos _ _ hx.1 hx.2.2).ne' hs (a := i) (b := j) (k := k)
  rw [C1E.pu_eq S.Om_C1 hx.1 hx.2.1 hx.2.2, C1E.pv_eq S.Om_C1 hx.1 hx.2.1 hx.2.2,
    C1E.pu_eq S.r_C1 hx.1 hx.2.1 hx.2.2, C1E.pv_eq S.r_C1 hx.1 hx.2.1 hx.2.2] at h
  exact h

/-- the geodesic equation for the metric of a development, written out -/
lemma geodesic_rhs (S : CauchyDev) {x w : Fin 4 → ℝ} (hx : (x 0, x 1) ∈ S.innerD) (hs : Real.sin (x 2) ≠ 0) (i : Fin 4) :
    -∑ j, ∑ k, christoffel S.metric4 i j k x * w j * w k =
      (![-(S.Omu (x 0) (x 1) * w 0 ^ 2 + 2 * S.r (x 0) (x 1) * S.lam (x 0) (x 1) *
            (w 2 ^ 2 + Real.sin (x 2) ^ 2 * w 3 ^ 2)) / S.Om (x 0) (x 1),
        -(S.Omv (x 0) (x 1) * w 1 ^ 2 + 2 * S.r (x 0) (x 1) * S.nu (x 0) (x 1) *
            (w 2 ^ 2 + Real.sin (x 2) ^ 2 * w 3 ^ 2)) / S.Om (x 0) (x 1),
        -2 * (S.nu (x 0) (x 1) * w 0 + S.lam (x 0) (x 1) * w 1) / S.r (x 0) (x 1) * w 2 +
          Real.sin (x 2) * Real.cos (x 2) * w 3 ^ 2,
        -2 * (S.nu (x 0) (x 1) * w 0 + S.lam (x 0) (x 1) * w 1) / S.r (x 0) (x 1) * w 3 -
          2 * (Real.cos (x 2) / Real.sin (x 2)) * w 2 * w 3] : Fin 4 → ℝ) i := by
  simp only [christoffel_dev S hx hs]
  have o0 := (S.Om_pos _ _ hx.1).ne'
  have r0 := (S.r_pos _ _ hx.1 hx.2.2).ne'
  generalize S.Om (x 0) (x 1) = o at *
  generalize S.Omu (x 0) (x 1) = ou at *
  generalize S.Omv (x 0) (x 1) = ov at *
  generalize S.r (x 0) (x 1) = ρ at *
  generalize S.nu (x 0) (x 1) = ru at *
  generalize S.lam (x 0) (x 1) = rv at *
  generalize Real.sin (x 2) = s at *
  generalize Real.cos (x 2) = c at *
  fin_cases i <;> simp [Fin.sum_univ_four, Gam] <;> field_simp <;> ring

lemma glue_left (F G : ℝ → ℝ → ℝ) {p q : ℝ} (h : p ≤ q) : glue F G p q = F p q := by simp [glue, h]

/-- the norm of a tangent vector -/
lemma norm_met (S : CauchyDev) (x w : Fin 4 → ℝ) : ∑ i, ∑ j, S.metric4 x i j * w i * w j =
    -(S.Om (x 0) (x 1) * (w 0 * w 1)) + S.r (x 0) (x 1) ^ 2 * (w 2 ^ 2 + Real.sin (x 2) ^ 2 * w 3 ^ 2) := by
  simp [Fin.sum_univ_four, CauchyDev.metric4, metric]; ring

/-- **Geodesics of the four-dimensional metric are `CausalGeodesic`s**: a future directed causal geodesic of the metric
`-Ω² du dv + r² (dθ² + sin²θ dχ²)` that runs in the domain, off the centre and off the axis of the coordinates. `J2` is the
square of its angular momentum. -/
theorem _root_.ScalarCollapse.CauchyDev.causalGeodesic_of_geodesic (S : CauchyDev) {b a : ℝ} (hba : b < a) {x x' : ℝ → Fin 4 → ℝ}
    (hx : Geodesic S.metric4 b a x x')
    (hD : ∀ s ∈ Ioo b a, (x s 0, x s 1) ∈ S.D ∧ x s 0 < x s 1 ∧ Real.sin (x s 2) ≠ 0)
    (hcau : ∀ s ∈ Ioo b a, ∑ i, ∑ j, S.metric4 (x s) i j * x' s i * x' s j ≤ 0)
    (hfut : ∀ s ∈ Ioo b a, 0 ≤ x' s 0 ∧ 0 ≤ x' s 1 ∧ 0 < x' s 0 + x' s 1) :
    ∃ J2 : ℝ, S.CausalGeodesic b a (fun s => x s 0) (fun s => x s 1) (fun s => x' s 0) (fun s => x' s 1) J2 ∧
      ∀ s ∈ Ioo b a, J2 = S.r (x s 0) (x s 1) ^ 4 * (x' s 2 ^ 2 + Real.sin (x s 2) ^ 2 * x' s 3 ^ 2) := by
  -- it runs off `Σ`
  have hsum : ∀ s ∈ Ioo b a, 0 < x s 0 + x s 1 := by
    intro s hs
    have hs' : (b + s) / 2 ∈ Ioo b a := ⟨by linarith [hs.1], by linarith [hs.1, hs.2]⟩
    have hlt : (b + s) / 2 < s := by linarith [hs.1]
    have hm : ∀ t ∈ Icc ((b + s) / 2) s, t ∈ Ioo b a := fun t ht => ⟨hs'.1.trans_le ht.1, ht.2.trans_lt hs.2⟩
    have h1 := lt_of_deriv_pos (F := fun t => x t 0 + x t 1) (F' := fun t => x' t 0 + x' t 1) hlt
      (fun t ht => ((hx t (hm t ht) 0).1.add (hx t (hm t ht) 1).1).continuousAt.continuousWithinAt)
      (fun t ht => (hx t (hm t ⟨ht.1.le, ht.2.le⟩) 0).1.add (hx t (hm t ⟨ht.1.le, ht.2.le⟩) 1).1)
      (fun t ht => (hfut t (hm t ⟨ht.1.le, ht.2.le⟩)).2.2)
    have h2 := (S.D_sub (hD _ hs').1).1
    simp only at h1 h2; linarith
  have hin : ∀ s ∈ Ioo b a, (x s 0, x s 1) ∈ S.innerD := fun s hs => ⟨(hD s hs).1, hsum s hs, (hD s hs).2.1⟩
  have hr : ∀ s ∈ Ioo b a, 0 < S.r (x s 0) (x s 1) := fun s hs => S.r_pos _ _ (hD s hs).1 (hD s hs).2.1
  -- the angular momentum is conserved
  obtain ⟨j, hj⟩ : ∃ j : ℝ → ℝ, j = fun s => S.r (x s 0) (x s 1) ^ 4 *
      (x' s 2 ^ 2 + Real.sin (x s 2) ^ 2 * x' s 3 ^ 2) := ⟨_, rfl⟩
  have hj' : ∀ s ∈ Ioo b a, HasDerivAt j 0 s := by
    intro s hs
    have h2 := (hx s hs 2).2
    have h3 := (hx s hs 3).2
    rw [geodesic_rhs S (hin s hs) (hD s hs).2.2] at h2 h3
    have h4 := deriv_along (isOpen_inner S) (C1E.contDiffOn_one S.r_C1) (hx s hs 0).1 (hx s hs 1).1 (hin s hs)
    rw [C1E.pu_eq S.r_C1 (hin s hs).1 (hin s hs).2.1 (hin s hs).2.2,
      C1E.pv_eq S.r_C1 (hin s hs).1 (hin s hs).2.1 (hin s hs).2.2] at h4
    rw [hj]
    refine ((h4.pow 4).mul ((h2.pow 2).add ((((hx s hs 2).1.sin).pow 2).mul (h3.pow 2)))).congr_deriv ?_
    have r0 := (hr s hs).ne'
    have s0 := (hD s hs).2.2
    simp only [Pi.pow_apply, Pi.add_apply, Pi.mul_apply, Matrix.cons_val]
    field_simp
    ring
  obtain ⟨s0, hs0⟩ : (Ioo b a).Nonempty := nonempty_Ioo.mpr hba
  have hconst : ∀ s ∈ Ioo b a, j s0 = j s := fun s hs => isOpen_Ioo.is_const_of_deriv_eq_zero isPreconnected_Ioo
    (fun t ht => (hj' t ht).differentiableAt.differentiableWithinAt) (fun t ht => (hj' t ht).deriv) hs0 hs
  have hJ : ∀ s ∈ Ioo b a, j s0 = S.r (x s 0) (x s 1) ^ 4 * (x' s 2 ^ 2 + Real.sin (x s 2) ^ 2 * x' s 3 ^ 2) :=
    fun s hs => (hconst s hs).trans (by rw [hj])
  refine ⟨j s0, ⟨?_, fun s hs => ?_, fun s hs => (hx s hs 0).1, fun s hs => (hx s hs 1).1, hfut, fun s hs => ?_,
    fun s hs => ?_, fun s hs => ?_⟩, hJ⟩
  · rw [hJ s0 hs0]; positivity
  · have h := (hD s hs).2.1.le
    rw [min_eq_left h, max_eq_right h]; exact (hD s hs).1
  · have h := (hD s hs).2.1.le
    have h1 := hcau s hs
    rw [norm_met] at h1
    rw [hJ s hs, glue_left _ _ h, glue_left _ _ h]
    nlinarith [hr s hs, mul_le_mul_of_nonneg_left h1 (sq_nonneg (S.r (x s 0) (x s 1)))]
  · have h := (hD s hs).2.1.le
    have h1 := (hx s hs 0).2
    rw [geodesic_rhs S (hin s hs) (hD s hs).2.2] at h1
    refine h1.congr_deriv ?_
    rw [hJ s hs, glue_left _ _ h, glue_left _ _ h, glue_left _ _ h, glue_left _ _ h]
    have r0 := (hr s hs).ne'
    have o0 := (S.Om_pos _ _ (hD s hs).1).ne'
    simp only [Matrix.cons_val_zero]
    field_simp
  · have h := (hD s hs).2.1.le
    have h1 := (hx s hs 1).2
    rw [geodesic_rhs S (hin s hs) (hD s hs).2.2] at h1
    refine h1.congr_deriv ?_
    rw [hJ s hs, glue_left _ _ h, glue_left _ _ h, glue_left _ _ h, glue_left _ _ h]
    have r0 := (hr s hs).ne'
    have o0 := (S.Om_pos _ _ (hD s hs).1).ne'
    simp only [Matrix.cons_val_one, Matrix.cons_val_zero]
    field_simp

/-- The first half of `geodesic_of_causalGeodesic`: curves on the side `p < q` of the centre. -/
lemma geodesic_of_side (S : CauchyDev) {b a : ℝ} (hba : b < a) {p q p' q' : ℝ → ℝ} {J2 : ℝ}
    (g : S.CausalGeodesic b a p q p' q' J2) (hpq : ∀ s ∈ Ioo b a, p s < q s) :
    ∃ x x' : ℝ → Fin 4 → ℝ, Geodesic S.metric4 b a x x' ∧
      (∀ s, x s 0 = p s ∧ x s 1 = q s ∧ x s 2 = Real.pi / 2) ∧
      (∀ s, x' s 0 = p' s ∧ x' s 1 = q' s ∧ x' s 2 = 0 ∧ x' s 3 = √J2 / S.r (p s) (q s) ^ 2) ∧
      ∀ s ∈ Ioo b a, ∑ i, ∑ j, S.metric4 (x s) i j * x' s i * x' s j ≤ 0 := by
  have hD : ∀ s ∈ Ioo b a, (p s, q s) ∈ S.D := fun s hs => by
    have h := g.mem s hs
    rwa [min_eq_left (hpq s hs).le, max_eq_right (hpq s hs).le] at h
  have hin : ∀ s ∈ Ioo b a, (p s, q s) ∈ S.innerD := fun s hs => ⟨hD s hs, CauchyDev.GeoEnergy.sum_pos g hs, hpq s hs⟩
  have hr : ∀ s ∈ Ioo b a, 0 < S.r (p s) (q s) := fun s hs => S.r_pos _ _ (hD s hs) (hpq s hs)
  have hr' : ∀ s ∈ Ioo b a, HasDerivAt (fun t => S.r (p t) (q t)) (S.nu (p s) (q s) * p' s + S.lam (p s) (q s) * q' s) s := by
    intro s hs
    have h4 := deriv_along (isOpen_inner S) (C1E.contDiffOn_one S.r_C1) (g.deriv_p s hs) (g.deriv_q s hs) (hin s hs)
    rwa [C1E.pu_eq S.r_C1 (hin s hs).1 (hin s hs).2.1 (hin s hs).2.2,
      C1E.pv_eq S.r_C1 (hin s hs).1 (hin s hs).2.1 (hin s hs).2.2] at h4
  -- the angle
  obtain ⟨s0, hs0⟩ : (Ioo b a).Nonempty := nonempty_Ioo.mpr hba
  have hw : ∀ s ∈ Ioo b a, HasDerivAt (fun t => √J2 / S.r (p t) (q t) ^ 2)
      (-2 * (S.nu (p s) (q s) * p' s + S.lam (p s) (q s) * q' s) / S.r (p s) (q s) * (√J2 / S.r (p s) (q s) ^ 2)) s := by
    intro s hs
    have r0 := (hr s hs).ne'
    refine ((hasDerivAt_const s (√J2)).div ((hr' s hs).pow 2) (pow_ne_zero 2 r0)).congr_deriv ?_
    simp only [Pi.pow_apply]
    field_simp
    ring
  have hwc : ContinuousOn (fun t => √J2 / S.r (p t) (q t) ^ 2) (Ioo b a) := fun s hs =>
    (hw s hs).continuousAt.continuousWithinAt
  have hang : ∀ s ∈ Ioo b a, HasDerivAt (fun t => ∫ y in s0..t, √J2 / S.r (p y) (q y) ^ 2) (√J2 / S.r (p s) (q s) ^ 2) s := by
    intro s hs
    refine intervalIntegral.integral_hasDerivAt_right (ContinuousOn.intervalIntegrable (hwc.mono ?_))
      (hwc.stronglyMeasurableAtFilter isOpen_Ioo s hs) (hw s hs).continuousAt
    exact (ordConnected_Ioo.uIcc_subset hs0 hs)
  refine ⟨fun s => ![p s, q s, Real.pi / 2, ∫ y in s0..s, √J2 / S.r (p y) (q y) ^ 2],
    fun s => ![p' s, q' s, 0, √J2 / S.r (p s) (q s) ^ 2], fun s hs i => ?_, fun s => by simp, fun s => by simp, fun s hs => ?_⟩
  · have r0 := (hr s hs).ne'
    have o0 := (S.Om_pos _ _ (hD s hs)).ne'
    have hJ : √J2 ^ 2 = J2 := Real.sq_sqrt g.J2_nonneg
    have h := (hpq s hs).le
    have e0 := g.geod_p s hs
    have e1 := g.geod_q s hs
    rw [glue_left _ _ h, glue_left _ _ h, glue_left _ _ h, glue_left _ _ h] at e0 e1
    rw [geodesic_rhs S (by simpa using hin s hs) (by simp)]
    fin_cases i
    · refine ⟨by simpa using g.deriv_p s hs, ?_⟩
      change HasDerivAt p' _ s
      refine e0.congr_deriv ?_
      simp only [Fin.zero_eta, Matrix.cons_val, Real.sin_pi_div_two]
      rw [div_pow, hJ]
      field_simp
      ring
    · refine ⟨by simpa using g.deriv_q s hs, ?_⟩
      change HasDerivAt q' _ s
      refine e1.congr_deriv ?_
      simp only [Fin.mk_one, Matrix.cons_val, Real.sin_pi_div_two]
      rw [div_pow, hJ]
      field_simp
      ring
    · refine ⟨by simpa using hasDerivAt_const s (Real.pi / 2), ?_⟩
      simpa using hasDerivAt_const s (0 : ℝ)
    · refine ⟨by simpa using hang s hs, ?_⟩
      simpa using hw s hs
  · rw [norm_met]
    have h := (hpq s hs).le
    have h1 := g.causal s hs
    rw [glue_left _ _ h, glue_left _ _ h] at h1
    have r0 := hr s hs
    have hJ : √J2 ^ 2 = J2 := Real.sq_sqrt g.J2_nonneg
    simp only [Matrix.cons_val, Real.sin_pi_div_two]
    rw [div_pow, hJ]
    have h2 : S.r (p s) (q s) ^ 2 * (0 ^ 2 + 1 ^ 2 * (J2 / (S.r (p s) (q s) ^ 2) ^ 2)) = J2 / S.r (p s) (q s) ^ 2 := by
      field_simp; ring
    rw [h2]
    have h3 : J2 / S.r (p s) (q s) ^ 2 ≤ S.Om (p s) (q s) * (p' s * q' s) := by
      rw [div_le_iff₀ (by positivity)]; linarith
    linarith

/-- a `CausalGeodesic` on the opposite side of the centre, seen from the other side -/
lemma swap_sides {p q p' q' : ℝ → ℝ} {J2 : ℝ} (g : S.CausalGeodesic b a p q p' q' J2) (hqp : ∀ s ∈ Ioo b a, q s < p s) :
    S.CausalGeodesic b a q p q' p' J2 := by
  have e : ∀ (F G : ℝ → ℝ → ℝ) (s), s ∈ Ioo b a → glue F G (p s) (q s) = glue G F (q s) (p s) := fun F G s hs => by
    simp [glue, (hqp s hs).le, not_le.mpr (hqp s hs)]
  refine ⟨g.J2_nonneg, fun s hs => ?_, g.deriv_q, g.deriv_p, fun s hs => ?_, fun s hs => ?_, fun s hs => ?_, fun s hs => ?_⟩
  · rw [min_comm, max_comm]; exact g.mem s hs
  · obtain ⟨h1, h2, h3⟩ := g.future s hs
    exact ⟨h2, h1, by linarith⟩
  · have h := g.causal s hs
    rw [e _ _ s hs, e _ _ s hs] at h
    rwa [mul_comm (q' s) (p' s)]
  · have h := g.geod_q s hs
    rwa [e _ _ s hs, e _ _ s hs, e _ _ s hs, e _ _ s hs] at h
  · have h := g.geod_p s hs
    rwa [e _ _ s hs, e _ _ s hs, e _ _ s hs, e _ _ s hs] at h

/-- a curve that does not meet the centre stays on one side -/
lemma one_side {p q p' q' : ℝ → ℝ} {J2 : ℝ} (g : S.CausalGeodesic b a p q p' q' J2) (hne : ∀ s ∈ Ioo b a, p s ≠ q s) :
    (∀ s ∈ Ioo b a, p s < q s) ∨ ∀ s ∈ Ioo b a, q s < p s := by
  by_contra h
  push Not at h
  obtain ⟨⟨s, hs, h1⟩, t, ht, h2⟩ := h
  have hc : ContinuousOn (fun s => p s - q s) (Ioo b a) := fun s hs =>
    ((g.deriv_p s hs).sub (g.deriv_q s hs)).continuousAt.continuousWithinAt
  obtain ⟨c, hc1, hc2⟩ := isPreconnected_Ioo.intermediate_value ht hs hc
    (show (0 : ℝ) ∈ Icc (p t - q t) (p s - q s) from ⟨by linarith, by linarith⟩)
  exact hne c hc1 (sub_eq_zero.mp hc2)

/-- **`CausalGeodesic`s are geodesics of the four-dimensional metric**: a `CausalGeodesic` that does not meet the centre is the
`(u, v)`-path of a future directed causal geodesic of the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` in the plane `θ = π/2`, with
the same affine parameter and with the angular velocity `√J2 / r²`. (Here `(u, v)` is `(p, q)` or `(q, p)`, as in the definition
of `glue`. The hypothesis `hne` always holds if `J2 > 0`: `CauchyGeodesicFacts.J2_zero_of_centre`.) -/
theorem _root_.ScalarCollapse.CauchyDev.geodesic_of_causalGeodesic (S : CauchyDev) {b a : ℝ} (hba : b < a) {p q p' q' : ℝ → ℝ} {J2 : ℝ}
    (g : S.CausalGeodesic b a p q p' q' J2) (hne : ∀ s ∈ Ioo b a, p s ≠ q s) :
    ∃ x x' : ℝ → Fin 4 → ℝ, Geodesic S.metric4 b a x x' ∧ ∀ s ∈ Ioo b a,
      (x s 0 = min (p s) (q s) ∧ x s 1 = max (p s) (q s) ∧ x s 2 = Real.pi / 2) ∧
      (x' s 2 = 0 ∧ x' s 3 = √J2 / S.r (x s 0) (x s 1) ^ 2) ∧
      (∑ i, ∑ j, S.metric4 (x s) i j * x' s i * x' s j ≤ 0 ∧ 0 ≤ x' s 0 ∧ 0 ≤ x' s 1 ∧ 0 < x' s 0 + x' s 1) := by
  rcases one_side g hne with h | h
  · obtain ⟨x, x', h1, h2, h3, h4⟩ := geodesic_of_side S hba g h
    refine ⟨x, x', h1, fun s hs => ?_⟩
    obtain ⟨a0, a1, a2⟩ := h2 s
    obtain ⟨b0, b1, b2, b3⟩ := h3 s
    have hf := g.future s hs
    refine ⟨⟨?_, ?_, a2⟩, ⟨b2, ?_⟩, h4 s hs, ?_⟩
    · rw [a0, min_eq_left (h s hs).le]
    · rw [a1, max_eq_right (h s hs).le]
    · rw [b3, a0, a1]
    · rw [b0, b1]; exact hf
  · have g' := swap_sides g h
    obtain ⟨x, x', h1, h2, h3, h4⟩ := geodesic_of_side S hba g' h
    refine ⟨x, x', h1, fun s hs => ?_⟩
    obtain ⟨a0, a1, a2⟩ := h2 s
    obtain ⟨b0, b1, b2, b3⟩ := h3 s
    have hf := g'.future s hs
    refine ⟨⟨?_, ?_, a2⟩, ⟨b2, ?_⟩, h4 s hs, ?_⟩
    · rw [a0, min_eq_right (h s hs).le]
    · rw [a1, max_eq_left (h s hs).le]
    · rw [b3, a0, a1]
    · rw [b0, b1]; exact hf

end ScalarCollapse.CauchyCheck
