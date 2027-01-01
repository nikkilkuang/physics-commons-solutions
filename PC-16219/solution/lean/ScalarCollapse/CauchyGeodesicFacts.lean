import ScalarCollapse.CauchyGeodesicComplete

/-!
# Causal geodesics: general facts

Written by the referee of review 57 (an AI agent), as a test of the definitions in `CauchyGeodesic.lean`.

* `ruv_centre'`, `Omu_eq_Omv'`: on the centre of every development `∂_u∂_v r = 0` and `∂_u Ω² = ∂_v Ω²`. So the two geodesic
  equations do not depend on the side that `glue` picks for `p = q`. `Om_plane`: the functions in them are the partial
  derivatives of the coefficient `glue S.Om S.Om` of the metric of the plane, also on the centre.
* `J2_zero_of_centre`, `one_side`: a geodesic that meets the centre has angular momentum zero, and one with angular momentum
  stays on one side.
* `norm_const`: the norm `-Ω² p' q' + J²/r²` of the tangent vector is conserved, also where the curve runs through the
  centre. This ties the signs, factors and powers in `geod_p`, `geod_q` to `causal`.
* `swap`, `reparam`: exchanging the two sides, and affine changes of the parameter, give causal geodesics again.
* `end_velocity`: at an end point of `(p, q)` the limits of `p'` and `q'` exist and are not both zero, if `J2 = 0` or the end
  point is not on the centre. `no_end_on_centre`: for `J2 > 0` the end point is not on the centre. `end_data` puts these
  together for causally complete developments. So the geodesic has a limit in the tangent bundle, and from there the
  geodesic equation can be solved (Peano's theorem; this last step is not in Lean).
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyGeodesicFacts

/-! ### The centre of every development -/

section Centre

open CauchyDev

variable {S : CauchyDev} {F Fu Fv : ℝ → ℝ → ℝ} {c : ℝ}

/-- near a point of the centre the outgoing ray is in the domain -/
lemma ray_mem (hc : 0 < c) (h : (c, c) ∈ S.D) : ∃ δ > 0, ∀ x y, c ≤ x → x ≤ y → y < c + δ → (x, y) ∈ S.D := by
  obtain ⟨δ, hδ, h3⟩ := Metric.mem_nhdsWithin_iff.1 (S.D_open _ h)
  refine ⟨δ, hδ, fun x y hx hxy hy => h3 ⟨?_, by show 0 ≤ x + y; linarith, hxy⟩⟩
  rw [Metric.mem_ball, Prod.dist_eq]
  refine max_lt ?_ ?_
  · show dist x c < δ
    rw [Real.dist_eq, abs_lt]; constructor <;> linarith
  · show dist y c < δ
    rw [Real.dist_eq, abs_lt]; constructor <;> linarith

/-- the derivative from the right along the outgoing ray that starts on the centre -/
lemma cone_deriv (hF : C1E S.D F Fu Fv) (hc : 0 < c) (h : (c, c) ∈ S.D) :
    HasDerivWithinAt (fun y => F c y) (Fv c c) (Ioi c) c := by
  obtain ⟨δ, hδ, hm⟩ := ray_mem hc h
  have hI : Ioo c (c + δ) ∈ 𝓝[>] c := Ioo_mem_nhdsGT (by linarith)
  have hd : ∀ y ∈ Ioo c (c + δ), HasDerivAt (fun y => F c y) (Fv c y) y := fun y hy =>
    hF.deriv_v c y (hm c y le_rfl hy.1.le hy.2) (by linarith [hy.1]) hy.1
  have ht : Tendsto (fun y : ℝ => ((c, y) : ℝ × ℝ)) (𝓝[>] c) (𝓝[S.D] (c, c)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
    · exact ((continuous_const.prodMk continuous_id).tendsto c).mono_left nhdsWithin_le_nhds
    · filter_upwards [hI] with y hy using hm c y le_rfl hy.1.le hy.2
  refine (hasDerivWithinAt_Ici_of_tendsto_deriv (s := Ioo c (c + δ))
    (fun y hy => (hd y hy).differentiableAt.differentiableWithinAt) ?_ hI ?_).mono Ioi_subset_Ici_self
  · exact ((hF.cont _ h).tendsto.comp ht).mono_left (nhdsWithin_mono c Ioo_subset_Ioi_self)
  · refine ((hF.cont_v _ h).tendsto.comp ht).congr' ?_
    filter_upwards [hI] with y hy using (hd y hy).deriv.symm

/-- a function that vanishes on the centre -/
lemma diag_sum (hF : C1E S.D F Fu Fv) (hc : 0 < c) (h : (c, c) ∈ S.D)
    (h0 : ∀ x, 0 < x → (x, x) ∈ S.D → F x x = 0) : Fu c c + Fv c c = 0 := by
  have key : ∀ ε > 0, |Fu c c + Fv c c| ≤ ε := by
    intro ε hε
    obtain ⟨δ1, hδ1, h1⟩ := Metric.continuousWithinAt_iff.1 (hF.cont_u _ h) (ε / 2) (by linarith)
    obtain ⟨δ2, hδ2, h2⟩ := Metric.continuousWithinAt_iff.1 (hF.cont_v _ h) (ε / 2) (by linarith)
    obtain ⟨δ3, hδ3, hm⟩ := ray_mem hc h
    obtain ⟨t, ht, ht1, ht2, ht3⟩ : ∃ t > 0, t < δ1 ∧ t < δ2 ∧ t < δ3 :=
      ⟨min δ1 (min δ2 δ3) / 2, by positivity,
        by linarith [min_le_left δ1 (min δ2 δ3), (by positivity : 0 < min δ1 (min δ2 δ3))],
        by linarith [min_le_right δ1 (min δ2 δ3), min_le_left δ2 δ3, (by positivity : 0 < min δ1 (min δ2 δ3))],
        by linarith [min_le_right δ1 (min δ2 δ3), min_le_right δ2 δ3, (by positivity : 0 < min δ1 (min δ2 δ3))]⟩
    have hdist : ∀ {x y d : ℝ}, x ∈ Icc c (c + t) → y ∈ Icc c (c + t) → t < d →
        dist ((x, y) : ℝ × ℝ) (c, c) < d := by
      intro x y d hx hy hd
      rw [Prod.dist_eq]
      refine max_lt ?_ ?_
      · show dist x c < d
        rw [Real.dist_eq, abs_lt]; constructor <;> linarith [hx.1, hx.2]
      · show dist y c < d
        rw [Real.dist_eq, abs_lt]; constructor <;> linarith [hy.1, hy.2]
    have mv : ∀ y ∈ Icc c (c + t), (c, y) ∈ S.D := fun y hy => hm c y le_rfl hy.1 (by linarith [hy.2])
    have mu : ∀ x ∈ Icc c (c + t), (x, c + t) ∈ S.D := fun x hx => hm x (c + t) hx.1 hx.2 (by linarith)
    obtain ⟨y, hy, ey⟩ := exists_hasDerivAt_eq_slope (fun y => F c y) (fun y => Fv c y) (by linarith : c < c + t)
      (hF.cont.comp (f := fun y : ℝ => ((c, y) : ℝ × ℝ)) (continuous_const.prodMk continuous_id).continuousOn mv)
      (fun y hy => hF.deriv_v c y (mv y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1]) hy.1)
    obtain ⟨x, hx, ex⟩ := exists_hasDerivAt_eq_slope (fun x => F x (c + t)) (fun x => Fu x (c + t))
      (by linarith : c < c + t)
      (hF.cont.comp (f := fun x : ℝ => ((x, c + t) : ℝ × ℝ)) (continuous_id.prodMk continuous_const).continuousOn mu)
      (fun x hx => hF.deriv_u x (c + t) (mu x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1]) hx.2)
    have e1 : F c c = 0 := h0 c hc h
    have e2 : F (c + t) (c + t) = 0 := h0 _ (by linarith) (mu _ ⟨by linarith, le_rfl⟩)
    have e3 : Fu x (c + t) + Fv c y = 0 := by
      rw [ex, ey, e1, e2]
      ring
    have i1 := h1 (mu x ⟨hx.1.le, hx.2.le⟩) (hdist ⟨hx.1.le, hx.2.le⟩ ⟨by linarith, le_rfl⟩ ht1)
    have i2 := h2 (mv y ⟨hy.1.le, hy.2.le⟩) (hdist ⟨le_rfl, by linarith⟩ ⟨hy.1.le, hy.2.le⟩ ht2)
    rw [Real.dist_eq] at i1 i2
    obtain ⟨j1, j2⟩ := abs_lt.1 i1
    obtain ⟨j3, j4⟩ := abs_lt.1 i2
    rw [abs_le]
    constructor <;> linarith
  by_contra hne
  have h1 := key (|Fu c c + Fv c c| / 2) (by positivity)
  have h2 := abs_pos.2 hne
  linarith

/-- `∂_u∂_v r = 0` on the centre of every development -/
theorem ruv_centre' (hc : 0 < c) (h : (c, c) ∈ S.D) : S.ruv c c = 0 := by
  have h1 := cone_deriv (CauchyPart.c1e_add (CauchyPart.c1e_mul S.lam_C1 S.nu_C1)
    (Glue.c1e_const_mul (1 / 4) S.Om_C1)) hc h
  have h2 := cone_deriv S.r_C1 hc h
  obtain ⟨δ, hδ, hm⟩ := ray_mem hc h
  have hI : Ioo c (c + δ) ∈ 𝓝[>] c := Ioo_mem_nhdsGT (by linarith)
  have hX : Tendsto (fun y => S.ruv c y) (𝓝[>] c) (𝓝 (S.ruv c c)) := by
    refine (S.lam_C1.cont_u _ h).tendsto.comp (f := fun y : ℝ => ((c, y) : ℝ × ℝ)) (tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩)
    · exact ((continuous_const.prodMk continuous_id).tendsto c).mono_left nhdsWithin_le_nhds
    · filter_upwards [hI] with y hy using hm c y le_rfl hy.1.le hy.2
  have e0 := S.eq_uv c c h
  have e2 := S.eq_vv c c h
  have hr0 := S.r_centre c h
  have h3 : HasDerivWithinAt (fun y => S.lam c y * S.nu c y + 1 / 4 * S.Om c y) (S.lam c c * -S.ruv c c) (Ioi c) c := by
    rw [hasDerivWithinAt_iff_tendsto_slope' (by simp)] at h2 ⊢
    refine (h2.mul hX.neg).congr' ?_
    filter_upwards [hI] with y hy
    have e := S.eq_uv c y (hm c y le_rfl hy.1.le hy.2)
    have hne : y - c ≠ 0 := by linarith [hy.1]
    rw [slope_def_field, slope_def_field, hr0]
    rw [hr0] at e0
    field_simp
    linarith
  have h4 := (uniqueDiffWithinAt_Ioi c).eq_deriv _ h1 h3
  rw [hr0] at e0 e2
  have hO := S.Om_pos c c h
  have hl : S.lam c c ≠ 0 := by
    intro h'
    rw [h'] at e0
    linarith
  have h5 : S.Om c c * (S.lamv c c * S.nu c c + S.Omv c c / 4) = 0 := by
    linear_combination S.nu c c * e2 + S.Omv c c * e0
  have h6 : S.lamv c c * S.nu c c + S.Omv c c / 4 = 0 := by
    rcases mul_eq_zero.1 h5 with h' | h'
    · exact absurd h' hO.ne'
    · exact h'
  have h7 : S.lam c c * S.ruv c c = 0 := by linarith
  rcases mul_eq_zero.1 h7 with h' | h'
  · exact absurd h' hl
  · exact h'

/-- **`∂_u Ω² = ∂_v Ω²` on the centre of every development**: the coefficient `glue S.Om S.Om` of the metric of
the plane has matching first derivatives there. -/
theorem Omu_eq_Omv' (hc : 0 < c) (h : (c, c) ∈ S.D) : S.Omu c c = S.Omv c c := by
  have h1 := diag_sum (CauchyPart.c1e_add S.lam_C1 S.nu_C1) hc h (fun x hx hxD => by
    have := NakedAux.lam_centre S hx hxD
    linarith)
  have h2 := ruv_centre' hc h
  have h3 := NakedAux.lam_centre S hc h
  have e0 := S.eq_uv c c h
  have e1 := S.eq_uu c c h
  have e2 := S.eq_vv c c h
  rw [S.r_centre c h] at e0 e1 e2
  have hl : S.lam c c ≠ 0 := by
    intro h'
    have := S.Om_pos c c h
    rw [h'] at e0
    linarith
  have h4 : S.nu c c = -S.lam c c := by linarith
  have h5 : S.lamv c c = -S.nuu c c := by linarith
  have h6 : S.lam c c * (S.Omu c c - S.Omv c c) = 0 := by
    rw [h4] at e1
    rw [h5] at e2
    linear_combination e1 + e2
  rcases mul_eq_zero.1 h6 with h' | h'
  · exact absurd h' hl
  · linarith

end Centre

/-! ### Causal geodesics -/

section General

open CauchyDev Glue

variable {S : CauchyDev} {b a : ℝ} {p q p' q' : ℝ → ℝ} {J2 : ℝ}

/-- a geodesic that meets the centre has angular momentum zero -/
theorem J2_zero_of_centre (g : S.CausalGeodesic b a p q p' q' J2) {s : ℝ} (hs : s ∈ Ioo b a)
    (h : p s = q s) : J2 = 0 := by
  have h1 := g.causal s hs
  have h2 := g.mem s hs
  rw [h, min_self, max_self] at h2
  have h3 : glue S.r S.r (p s) (q s) = 0 := by
    rw [h]
    have : glue S.r S.r (q s) (q s) = S.r (q s) (q s) := ite_eq_left le_rfl
    rw [this]
    exact S.r_centre _ h2
  rw [h3] at h1
  exact le_antisymm (by simpa using h1) g.J2_nonneg

/-- with `J2 > 0` the curve stays on one side -/
theorem one_side (g : S.CausalGeodesic b a p q p' q' J2) (hJ : 0 < J2) :
    (∀ s ∈ Ioo b a, p s < q s) ∨ (∀ s ∈ Ioo b a, q s < p s) := by
  by_contra hn
  push Not at hn
  obtain ⟨⟨s1, hs1, h1⟩, ⟨s2, hs2, h2⟩⟩ := hn
  have cp : ContinuousOn p (Ioo b a) := fun s hs => (g.deriv_p s hs).continuousAt.continuousWithinAt
  have cq : ContinuousOn q (Ioo b a) := fun s hs => (g.deriv_q s hs).continuousAt.continuousWithinAt
  obtain ⟨c, hc, h3⟩ := isPreconnected_Ioo.intermediate_value₂ hs2 hs1 cp cq h2 h1
  exact hJ.ne' (J2_zero_of_centre g hc h3)

/-- `∂_u Ω² = ∂_v Ω²` on the centre, for a development on all of `E` -/
theorem Omu_eq_Omv (S : CauchyDev) (hD : S.D = E) {c : ℝ} (hc : 0 < c) : S.Omu c c = S.Omv c c :=
  Omu_eq_Omv' hc (by rw [hD]; exact ⟨by show 0 ≤ c + c; linarith, le_rfl⟩)

/-- the functions `glue S.Omu S.Omv` and `glue S.Omv S.Omu` are the partial derivatives of the
coefficient `glue S.Om S.Om` of the metric of the plane, also on the centre -/
theorem Om_plane (S : CauchyDev) (hD : S.D = E) {x y : ℝ} (h0 : 0 < x + y) :
    HasFDerivAt (fun z : ℝ × ℝ => glue S.Om S.Om z.1 z.2)
      (Lin (glue S.Omu S.Omv x y) (glue S.Omv S.Omu x y)) (x, y) := by
  have hO : C1E E S.Om S.Omu S.Omv := hD ▸ S.Om_C1
  exact hasFDerivAt_glue hO hO (fun _ _ => rfl) (fun c hc => Omu_eq_Omv S hD hc)
    (fun c hc => (Omu_eq_Omv S hD hc).symm) h0

theorem Om_along (hD : S.D = E) (g : S.CausalGeodesic b a p q p' q' J2) {s : ℝ} (hs : s ∈ Ioo b a) :
    HasDerivAt (fun t => glue S.Om S.Om (p t) (q t))
      (glue S.Omu S.Omv (p s) (q s) * p' s + glue S.Omv S.Omu (p s) (q s) * q' s) s := by
  have hO : C1E E S.Om S.Omu S.Omv := hD ▸ S.Om_C1
  exact glue_along hO hO (fun _ _ => rfl) (fun c hc => Omu_eq_Omv S hD hc)
    (fun c hc => (Omu_eq_Omv S hD hc).symm) (g.deriv_p s hs) (g.deriv_q s hs) (GeoEnergy.sum_pos g hs)

/-- `∂_p` and `∂_q` of `r` off the centre are `glue S.nu S.lam` and `glue S.lam S.nu` -/
theorem r_along (hD : S.D = E) (g : S.CausalGeodesic b a p q p' q' J2) {s : ℝ} (hs : s ∈ Ioo b a)
    (hne : p s ≠ q s) :
    HasDerivAt (fun t => glue S.r S.r (p t) (q t))
      (glue S.nu S.lam (p s) (q s) * p' s + glue S.lam S.nu (p s) (q s) * q' s) s := by
  have hr : C1E E S.r S.nu S.lam := hD ▸ S.r_C1
  have h0 := GeoEnergy.sum_pos g hs
  have dp := g.deriv_p s hs
  have dq := g.deriv_q s hs
  rcases lt_or_gt_of_ne hne with h | h
  · have h1 := (hasFDerivAt_of_C1E hr (p := (p s, q s)) ⟨h0, h⟩).comp_hasDerivAt s (dp.prodMk dq)
    rw [Lin_apply] at h1
    have e1 : glue S.nu S.lam (p s) (q s) = S.nu (p s) (q s) := ite_eq_left h.le
    have e2 : glue S.lam S.nu (p s) (q s) = S.lam (p s) (q s) := ite_eq_left h.le
    rw [e1, e2]
    refine h1.congr_of_eventuallyEq ?_
    filter_upwards [(dp.continuousAt).eventually_lt dq.continuousAt h] with t ht
    exact ite_eq_left ht.le
  · have h1 := (hasFDerivAt_of_C1E hr (p := (q s, p s)) ⟨by show 0 < q s + p s; linarith, h⟩).comp_hasDerivAt s
      (dq.prodMk dp)
    rw [Lin_apply] at h1
    have e1 : glue S.nu S.lam (p s) (q s) = S.lam (q s) (p s) := ite_eq_right (not_le.2 h)
    have e2 : glue S.lam S.nu (p s) (q s) = S.nu (q s) (p s) := ite_eq_right (not_le.2 h)
    rw [e1, e2, add_comm]
    refine h1.congr_of_eventuallyEq ?_
    filter_upwards [(dq.continuousAt).eventually_lt dp.continuousAt h] with t ht
    exact ite_eq_right (not_le.2 ht)

/-- **the norm of the tangent vector is conserved**, also where the curve runs through the centre -/
theorem norm_const (hD : S.D = E) (g : S.CausalGeodesic b a p q p' q' J2) {s : ℝ} (hs : s ∈ Ioo b a) :
    HasDerivAt (fun t => -(glue S.Om S.Om (p t) (q t)) * (p' t * q' t) +
      J2 / glue S.r S.r (p t) (q t) ^ 2) 0 s := by
  have hOpos : 0 < glue S.Om S.Om (p s) (q s) := by
    have hm := g.mem s hs
    unfold glue
    split_ifs with h
    · rw [min_eq_left h, max_eq_right h] at hm
      exact S.Om_pos _ _ hm
    · have h' := (not_le.1 h).le
      rw [min_eq_right h', max_eq_left h'] at hm
      exact S.Om_pos _ _ hm
  have d1 := (Om_along hD g hs).neg.mul ((g.geod_p s hs).mul (g.geod_q s hs))
  rcases g.J2_nonneg.eq_or_lt with hJ | hJ
  · -- `J2 = 0`
    subst hJ
    have e : (fun t => -(glue S.Om S.Om (p t) (q t)) * (p' t * q' t) +
        0 / glue S.r S.r (p t) (q t) ^ 2) =
        fun t => -(glue S.Om S.Om (p t) (q t)) * (p' t * q' t) := by
      funext t; rw [zero_div, add_zero]
    rw [e]
    refine d1.congr_deriv ?_
    simp only [Pi.mul_apply, Pi.neg_apply]
    field_simp
    ring
  · have hne : p s ≠ q s := fun h => hJ.ne' (J2_zero_of_centre g hs h)
    have hrp : 0 < glue S.r S.r (p s) (q s) := by
      have hm := g.mem s hs
      unfold glue
      split_ifs with h
      · rw [min_eq_left h, max_eq_right h] at hm
        exact S.r_pos _ _ hm (lt_of_le_of_ne h hne)
      · have h' := not_le.1 h
        rw [min_eq_right h'.le, max_eq_left h'.le] at hm
        exact S.r_pos _ _ hm h'
    have d2 := (hasDerivAt_const s J2).div ((r_along hD g hs hne).pow 2) (pow_pos hrp 2).ne'
    refine (d1.add d2).congr_deriv ?_
    simp only [Pi.mul_apply, Pi.neg_apply, Pi.pow_apply]
    field_simp
    ring

/-- exchanging the two sides of the centre gives a causal geodesic again -/
theorem swap (hD : S.D = E) (g : S.CausalGeodesic b a p q p' q' J2) :
    S.CausalGeodesic b a q p q' p' J2 := by
  have hsw : ∀ (F G : ℝ → ℝ → ℝ) (x y : ℝ), (x = y → F x x = G x x) → glue F G y x = glue G F x y := by
    intro F G x y h
    unfold glue
    rcases lt_trichotomy x y with h1 | h1 | h1
    · rw [ite_eq_right (not_le.2 h1), ite_eq_left h1.le]
    · subst h1
      rw [ite_eq_left le_rfl, ite_eq_left le_rfl]
      exact h rfl
    · rw [ite_eq_left h1.le, ite_eq_right (not_le.2 h1)]
  have hO1 : ∀ s ∈ Ioo b a, glue S.Omu S.Omv (q s) (p s) = glue S.Omv S.Omu (p s) (q s) := fun s hs =>
    hsw _ _ _ _ (fun h => Omu_eq_Omv S hD (by have := GeoEnergy.sum_pos g hs; rw [← h] at this; linarith))
  have hO2 : ∀ s ∈ Ioo b a, glue S.Omv S.Omu (q s) (p s) = glue S.Omu S.Omv (p s) (q s) := fun s hs =>
    hsw _ _ _ _ (fun h => (Omu_eq_Omv S hD (by have := GeoEnergy.sum_pos g hs; rw [← h] at this; linarith)).symm)
  have hJ : ∀ s ∈ Ioo b a, ∀ F G : ℝ → ℝ → ℝ, 2 * J2 * glue F G (q s) (p s) = 2 * J2 * glue G F (p s) (q s) := by
    intro s hs F G
    by_cases h : p s = q s
    · rw [J2_zero_of_centre g hs h]; ring
    · rw [hsw F G (p s) (q s) (fun h' => absurd h' h)]
  have hr : ∀ s, glue S.r S.r (q s) (p s) = glue S.r S.r (p s) (q s) := fun s => hsw _ _ _ _ (fun _ => rfl)
  have hOm : ∀ s, glue S.Om S.Om (q s) (p s) = glue S.Om S.Om (p s) (q s) := fun s => hsw _ _ _ _ (fun _ => rfl)
  exact {
    J2_nonneg := g.J2_nonneg
    mem := fun s hs => by rw [min_comm, max_comm]; exact g.mem s hs
    deriv_p := g.deriv_q
    deriv_q := g.deriv_p
    future := fun s hs => by obtain ⟨h1, h2, h3⟩ := g.future s hs; exact ⟨h2, h1, by linarith⟩
    causal := fun s hs => by rw [hr, hOm, mul_comm (q' s)]; exact g.causal s hs
    geod_p := fun s hs => by rw [hO1 s hs, hJ s hs, hr, hOm]; exact g.geod_q s hs
    geod_q := fun s hs => by rw [hO2 s hs, hJ s hs, hr, hOm]; exact g.geod_p s hs }

/-- affine changes of the parameter -/
theorem reparam (g : S.CausalGeodesic b a p q p' q' J2) {k c : ℝ} (hk : 0 < k) :
    S.CausalGeodesic ((b - c) / k) ((a - c) / k) (fun s => p (k * s + c)) (fun s => q (k * s + c))
      (fun s => k * p' (k * s + c)) (fun s => k * q' (k * s + c)) (k ^ 2 * J2) := by
  have hm : ∀ s ∈ Ioo ((b - c) / k) ((a - c) / k), k * s + c ∈ Ioo b a := fun s hs => by
    have h1 := (div_lt_iff₀' hk).1 hs.1
    have h2 := (lt_div_iff₀' hk).1 hs.2
    exact ⟨by linarith, by linarith⟩
  have hl : ∀ s, HasDerivAt (fun s => k * s + c) k s := fun s =>
    (((hasDerivAt_id s).const_mul k).add_const c).congr_deriv (mul_one k)
  exact {
    J2_nonneg := mul_nonneg (sq_nonneg k) g.J2_nonneg
    mem := fun s hs => g.mem _ (hm s hs)
    deriv_p := fun s hs => ((g.deriv_p _ (hm s hs)).comp s (hl s)).congr_deriv (mul_comm _ _)
    deriv_q := fun s hs => ((g.deriv_q _ (hm s hs)).comp s (hl s)).congr_deriv (mul_comm _ _)
    future := fun s hs => by
      obtain ⟨h1, h2, h3⟩ := g.future _ (hm s hs)
      exact ⟨mul_nonneg hk.le h1, mul_nonneg hk.le h2, by rw [← mul_add]; exact mul_pos hk h3⟩
    causal := fun s hs => by
      have := mul_le_mul_of_nonneg_left (g.causal _ (hm s hs)) (sq_nonneg k)
      refine this.trans (le_of_eq (by ring))
    geod_p := fun s hs => (((g.geod_p _ (hm s hs)).comp s (hl s)).const_mul k).congr_deriv (by ring)
    geod_q := fun s hs => (((g.geod_q _ (hm s hs)).comp s (hl s)).const_mul k).congr_deriv (by ring) }

end General

/-! ### The velocity at an end point -/

section Velocity

open CauchyDev

variable {S : CauchyDev} {b a : ℝ} {p q p' q' : ℝ → ℝ} {J2 : ℝ}

/-- a function that is continuous on the domain is bounded along the curve near an end point -/
lemma glue_bdd (g : S.CausalGeodesic b a p q p' q' J2) (hba : b < a) {P Q : ℝ}
    (hP : Tendsto p (𝓝[<] a) (𝓝 P)) (hQ : Tendsto q (𝓝[<] a) (𝓝 Q))
    {F G : ℝ → ℝ → ℝ} (hF : ContinuousWithinAt (fun z : ℝ × ℝ => F z.1 z.2) S.D (min P Q, max P Q))
    (hG : ContinuousWithinAt (fun z : ℝ × ℝ => G z.1 z.2) S.D (min P Q, max P Q)) :
    ∃ C, 0 ≤ C ∧ ∀ᶠ s in 𝓝[<] a, |glue F G (p s) (q s)| ≤ C := by
  have ht : Tendsto (fun s => ((min (p s) (q s), max (p s) (q s)) : ℝ × ℝ)) (𝓝[<] a) (𝓝[S.D] (min P Q, max P Q)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨(hP.min hQ).prodMk_nhds (hP.max hQ), ?_⟩
    filter_upwards [Ioo_mem_nhdsLT hba] with s hs using g.mem s hs
  have h1 := (hF.tendsto.comp ht).abs.eventually (gt_mem_nhds (lt_add_one _))
  have h2 := (hG.tendsto.comp ht).abs.eventually (gt_mem_nhds (lt_add_one _))
  refine ⟨max (|F (min P Q) (max P Q)| + 1) (|G (min P Q) (max P Q)| + 1),
    (by positivity : 0 ≤ |F (min P Q) (max P Q)| + 1).trans (le_max_left _ _), ?_⟩
  filter_upwards [h1, h2] with s h1 h2
  simp only [Function.comp] at h1 h2
  unfold glue
  split_ifs with h
  · rw [min_eq_left h, max_eq_right h] at h1
    exact h1.le.trans (le_max_left _ _)
  · have h' := (not_le.1 h).le
    rw [min_eq_right h', max_eq_left h'] at h2
    exact h2.le.trans (le_max_right _ _)

/-- a nonnegative function with `f' ≤ C (f² + 1)` and bounded integral is bounded -/
lemma riccati_le {f f' F : ℝ → ℝ} {s0 C M : ℝ} (hs0 : s0 < a) (hC : 0 ≤ C)
    (hf : ∀ s ∈ Ioo s0 a, HasDerivAt f (f' s) s) (hF : ∀ s ∈ Ioo s0 a, HasDerivAt F (f s) s)
    (h0 : ∀ s ∈ Ioo s0 a, 0 ≤ f s) (hM : ∀ s ∈ Ioo s0 a, |F s| ≤ M)
    (h : ∀ s ∈ Ioo s0 a, f' s ≤ C * (f s ^ 2 + 1)) :
    ∃ K : ℝ, ∀ s ∈ Ioo ((s0 + a) / 2) a, f s ≤ K := by
  obtain ⟨s1, hs1⟩ : ∃ s1, s1 = (s0 + a) / 2 := ⟨_, rfl⟩
  have h1 : s1 ∈ Ioo s0 a := by rw [hs1]; constructor <;> linarith
  have hd : ∀ s ∈ Ioo s0 a, HasDerivAt (fun s => Real.log (1 + f s) - C * F s - C * s)
      (f' s / (1 + f s) - C * f s - C) s := fun s hs => by
    have hp : (1 : ℝ) + f s ≠ 0 := by linarith [h0 s hs]
    exact ((((hf s hs).const_add 1).log hp).sub ((hF s hs).const_mul C)).sub
      (((hasDerivAt_id s).const_mul C).congr_deriv (mul_one C))
  have hle : ∀ s ∈ Ioo s0 a, f' s / (1 + f s) - C * f s - C ≤ 0 := fun s hs => by
    have hp : 0 < 1 + f s := by linarith [h0 s hs]
    have h2 : f' s / (1 + f s) ≤ C * f s + C := by
      rw [div_le_iff₀ hp]
      have h3 := h s hs
      have h4 := mul_nonneg hC (h0 s hs)
      nlinarith
    linarith
  refine ⟨Real.exp (Real.log (1 + f s1) + 2 * (C * M) + C * (a - s1)), fun s hs => ?_⟩
  rw [← hs1] at hs
  have hs' : s ∈ Ioo s0 a := ⟨h1.1.trans hs.1, hs.2⟩
  have h2 := GeoEnergy.le_lin (a := a) (s0 := s1) (s := s) (C := 0)
    (f := fun s => Real.log (1 + f s) - C * F s - C * s) (f' := fun s => f' s / (1 + f s) - C * f s - C)
    ⟨hs.1.le, hs.2⟩ le_rfl (fun x hx => hd x ⟨h1.1.trans_le hx.1, hx.2⟩) (fun x hx => hle x ⟨h1.1.trans_le hx.1, hx.2⟩)
  have h3 := abs_le.1 (hM s hs')
  have h4 := abs_le.1 (hM s1 h1)
  have h5 := mul_le_mul_of_nonneg_left h3.2 hC
  have h6 := mul_le_mul_of_nonneg_left h4.1 hC
  have h7 := mul_le_mul_of_nonneg_left hs.2.le hC
  have hp : 0 < 1 + f s := by linarith [h0 s hs']
  have h8 : Real.log (1 + f s) ≤ Real.log (1 + f s1) + 2 * (C * M) + C * (a - s1) := by
    nlinarith
  have h9 := (Real.log_le_iff_le_exp hp).1 h8
  linarith

/-- a nonnegative function with `|f'| ≤ C (f² + 1)` and bounded integral has a limit -/
lemma riccati {f f' F : ℝ → ℝ} {s0 C M : ℝ} (hs0 : s0 < a) (hC : 0 ≤ C)
    (hf : ∀ s ∈ Ioo s0 a, HasDerivAt f (f' s) s) (hF : ∀ s ∈ Ioo s0 a, HasDerivAt F (f s) s)
    (h0 : ∀ s ∈ Ioo s0 a, 0 ≤ f s) (hM : ∀ s ∈ Ioo s0 a, |F s| ≤ M)
    (h : ∀ s ∈ Ioo s0 a, |f' s| ≤ C * (f s ^ 2 + 1)) :
    ∃ K l : ℝ, (∀ s ∈ Ioo ((s0 + a) / 2) a, f s ≤ K) ∧ Tendsto f (𝓝[<] a) (𝓝 l) := by
  obtain ⟨s1, hs1⟩ : ∃ s1, s1 = (s0 + a) / 2 := ⟨_, rfl⟩
  have h1 : s1 ∈ Ioo s0 a := by rw [hs1]; constructor <;> linarith
  have hm : ∀ s ∈ Ioo s1 a, ∀ x ∈ Icc s1 s, x ∈ Ioo s0 a := fun s hs x hx =>
    ⟨h1.1.trans_le hx.1, hx.2.trans_lt hs.2⟩
  -- `log (1 + f) - C F - C s` is nonincreasing
  have hd : ∀ s ∈ Ioo s0 a, HasDerivAt (fun s => Real.log (1 + f s) - C * F s - C * s)
      (f' s / (1 + f s) - C * f s - C) s := fun s hs => by
    have hp : (1 : ℝ) + f s ≠ 0 := by linarith [h0 s hs]
    exact ((((hf s hs).const_add 1).log hp).sub ((hF s hs).const_mul C)).sub
      (((hasDerivAt_id s).const_mul C).congr_deriv (mul_one C))
  have hle : ∀ s ∈ Ioo s0 a, f' s / (1 + f s) - C * f s - C ≤ 0 := fun s hs => by
    have hp : 0 < 1 + f s := by linarith [h0 s hs]
    have h2 : f' s / (1 + f s) ≤ C * f s + C := by
      rw [div_le_iff₀ hp]
      have h3 := (le_abs_self _).trans (h s hs)
      have h4 := mul_nonneg hC (h0 s hs)
      nlinarith
    linarith
  obtain ⟨K, hK⟩ : ∃ K, K = Real.exp (Real.log (1 + f s1) + 2 * (C * M) + C * (a - s1)) := ⟨_, rfl⟩
  have hbd : ∀ s ∈ Ioo s1 a, f s ≤ K := fun s hs => by
    have h2 := GeoEnergy.le_lin (a := a) (s0 := s1) (s := s) (C := 0)
      (f := fun s => Real.log (1 + f s) - C * F s - C * s) (f' := fun s => f' s / (1 + f s) - C * f s - C)
      ⟨hs.1.le, hs.2⟩ le_rfl (fun x hx => hd x ⟨h1.1.trans_le hx.1, hx.2⟩) (fun x hx => hle x ⟨h1.1.trans_le hx.1, hx.2⟩)
    have h3 := abs_le.1 (hM s (hm s hs s ⟨hs.1.le, le_rfl⟩))
    have h4 := abs_le.1 (hM s1 h1)
    have h5 := mul_le_mul_of_nonneg_left h3.2 hC
    have h6 := mul_le_mul_of_nonneg_left h4.1 hC
    have h7 := mul_le_mul_of_nonneg_left hs.2.le hC
    have hp : 0 < 1 + f s := by linarith [h0 s (hm s hs s ⟨hs.1.le, le_rfl⟩)]
    have h8 : Real.log (1 + f s) ≤ Real.log (1 + f s1) + 2 * (C * M) + C * (a - s1) := by
      nlinarith
    have h9 := (Real.log_le_iff_le_exp hp).1 h8
    rw [hK]
    linarith
  -- `f + L s` is nondecreasing and bounded
  obtain ⟨L, hL⟩ : ∃ L, L = C * (K ^ 2 + 1) := ⟨_, rfl⟩
  have hL' : ∀ s ∈ Ioo s1 a, |f' s| ≤ L := fun s hs => by
    have hs' := hm s hs s ⟨hs.1.le, le_rfl⟩
    refine (h s hs').trans ?_
    rw [hL]
    have := pow_le_pow_left₀ (h0 s hs') (hbd s hs) 2
    exact mul_le_mul_of_nonneg_left (by linarith) hC
  have hL0 : 0 ≤ L := by rw [hL]; positivity
  have hmono : MonotoneOn (fun s => f s + L * s) (Ioo s1 a) := by
    intro x hx y hy hxy
    refine le_of_deriv_nonneg (F := fun s => f s + L * s) (F' := fun s => f' s + L) hxy
      (fun z hz => ?_) (fun z hz => ?_) (fun z hz => ?_)
    · have hz' : z ∈ Ioo s0 a := ⟨h1.1.trans (hx.1.trans_le hz.1), hz.2.trans_lt hy.2⟩
      exact ((hf z hz').continuousAt.add (by fun_prop)).continuousWithinAt
    · have hz' : z ∈ Ioo s0 a := ⟨h1.1.trans (hx.1.trans hz.1), hz.2.trans hy.2⟩
      exact (hf z hz').add (((hasDerivAt_id z).const_mul L).congr_deriv (mul_one L))
    · have := abs_le.1 (hL' z ⟨hx.1.trans hz.1, hz.2.trans hy.2⟩)
      linarith [this.1]
  have hlim := hmono.tendsto_nhdsWithin_Ioo_left (nonempty_Ioo.2 h1.2)
    ⟨K + L * a, by
      rintro _ ⟨s, hs, rfl⟩
      have := mul_le_mul_of_nonneg_left hs.2.le hL0
      have := hbd s hs
      simp only
      linarith⟩
  obtain ⟨l0, hl0⟩ : ∃ l0, Tendsto (fun s => f s + L * s) (𝓝[<] a) (𝓝 l0) := ⟨_, hlim⟩
  have h2 : Tendsto (fun s => L * s) (𝓝[<] a) (𝓝 (L * a)) :=
    ((continuous_const.mul continuous_id).tendsto a).mono_left nhdsWithin_le_nhds
  have h3 : Tendsto f (𝓝[<] a) (𝓝 (l0 - L * a)) := (hl0.sub h2).congr (fun s => by ring)
  exact ⟨K, l0 - L * a, fun s hs => hbd s (by rw [hs1]; exact hs), h3⟩

/-- **At an end point the velocity has a limit, and the limit is not zero.** -/
theorem end_velocity (g : S.CausalGeodesic b a p q p' q' J2) (hba : b < a) {P Q : ℝ}
    (hD : (min P Q, max P Q) ∈ S.D) (hP : Tendsto p (𝓝[<] a) (𝓝 P)) (hQ : Tendsto q (𝓝[<] a) (𝓝 Q))
    (hJ : J2 = 0 ∨ P ≠ Q) :
    ∃ p1 q1 : ℝ, 0 ≤ p1 ∧ 0 ≤ q1 ∧ 0 < p1 + q1 ∧ Tendsto p' (𝓝[<] a) (𝓝 p1) ∧
      Tendsto q' (𝓝[<] a) (𝓝 q1) := by
  have hOi : ContinuousWithinAt (fun z : ℝ × ℝ => (fun u v => (S.Om u v)⁻¹) z.1 z.2) S.D (min P Q, max P Q) :=
    (S.Om_C1.cont _ hD).inv₀ (S.Om_pos _ _ hD).ne'
  obtain ⟨C1, hC1, h1⟩ := glue_bdd (F := fun u v => (S.Om u v)⁻¹) (G := fun u v => (S.Om u v)⁻¹) g hba hP hQ hOi hOi
  obtain ⟨C2, hC2, h2⟩ := glue_bdd (F := S.Omu) (G := S.Omv) g hba hP hQ (S.Om_C1.cont_u _ hD) (S.Om_C1.cont_v _ hD)
  obtain ⟨C3, hC3, h3⟩ := glue_bdd (F := S.Omv) (G := S.Omu) g hba hP hQ (S.Om_C1.cont_v _ hD) (S.Om_C1.cont_u _ hD)
  have gi : ∀ (F : ℝ → ℝ → ℝ) (x y : ℝ), glue (fun u v => (F u v)⁻¹) (fun u v => (F u v)⁻¹) x y = (glue F F x y)⁻¹ := by
    intro F x y; unfold glue; split_ifs <;> rfl
  -- the angular momentum terms are bounded
  have hT : ∃ C4, 0 ≤ C4 ∧ ∀ᶠ s in 𝓝[<] a,
      |2 * J2 * glue S.lam S.nu (p s) (q s) / glue S.r S.r (p s) (q s) ^ 3| ≤ C4 ∧
      |2 * J2 * glue S.nu S.lam (p s) (q s) / glue S.r S.r (p s) (q s) ^ 3| ≤ C4 := by
    rcases hJ with hJ | hne
    · exact ⟨0, le_rfl, Eventually.of_forall (fun s => by rw [hJ]; simp)⟩
    · have hr := S.r_pos _ _ hD (min_lt_max.2 hne)
      have hri : ContinuousWithinAt (fun z : ℝ × ℝ => (fun u v => (S.r u v)⁻¹) z.1 z.2) S.D (min P Q, max P Q) :=
        (S.r_C1.cont _ hD).inv₀ hr.ne'
      obtain ⟨R, hR, i1⟩ := glue_bdd (F := fun u v => (S.r u v)⁻¹) (G := fun u v => (S.r u v)⁻¹) g hba hP hQ hri hri
      obtain ⟨L1, hL1, i2⟩ := glue_bdd (F := S.lam) (G := S.nu) g hba hP hQ (S.lam_C1.cont _ hD) (S.nu_C1.cont _ hD)
      obtain ⟨L2, hL2, i3⟩ := glue_bdd (F := S.nu) (G := S.lam) g hba hP hQ (S.nu_C1.cont _ hD) (S.lam_C1.cont _ hD)
      have hJ0 := g.J2_nonneg
      refine ⟨2 * J2 * (L1 + L2) * R ^ 3, by positivity, ?_⟩
      filter_upwards [i1, i2, i3] with s i1 i2 i3
      rw [gi] at i1
      have i4 : |(glue S.r S.r (p s) (q s))⁻¹| ^ 3 ≤ R ^ 3 := pow_le_pow_left₀ (abs_nonneg _) i1 3
      have e : ∀ x : ℝ, |2 * J2 * x / glue S.r S.r (p s) (q s) ^ 3| =
          2 * J2 * |x| * |(glue S.r S.r (p s) (q s))⁻¹| ^ 3 := fun x => by
        rw [div_eq_mul_inv, ← inv_pow, abs_mul, abs_mul, abs_pow, abs_of_nonneg (by positivity : 0 ≤ 2 * J2)]
      rw [e, e]
      exact ⟨mul_le_mul (mul_le_mul_of_nonneg_left (by linarith) (by positivity)) i4 (by positivity) (by positivity),
        mul_le_mul (mul_le_mul_of_nonneg_left (by linarith) (by positivity)) i4 (by positivity) (by positivity)⟩
  obtain ⟨C4, hC4, h4⟩ := hT
  have h5 := hP.abs.eventually (gt_mem_nhds (lt_add_one _))
  have h6 := hQ.abs.eventually (gt_mem_nhds (lt_add_one _))
  obtain ⟨C, hC⟩ : ∃ C, C = (C2 + C3 + C4) * C1 := ⟨_, rfl⟩
  have hC0 : 0 ≤ C := by rw [hC]; positivity
  obtain ⟨s0, hs0, hsub⟩ := (mem_nhdsLT_iff_exists_Ioo_subset).1
    ((((((h1.and h2).and h3).and h4).and h5).and h6).and (Ioo_mem_nhdsLT hba))
  have hs0a : s0 < a := hs0
  have est : ∀ {A T O x C' : ℝ}, |O⁻¹| ≤ C1 → |A| ≤ C' → |T| ≤ C4 → 0 ≤ C' → C' ≤ C2 + C3 →
      |-(A * x ^ 2 + T) / O| ≤ C * (x ^ 2 + 1) := by
    intro A T O x C' k1 k2 k3 k4 k5
    rw [div_eq_mul_inv, abs_mul, abs_neg, hC]
    have k6 : |A * x ^ 2 + T| ≤ (C2 + C3 + C4) * (x ^ 2 + 1) := by
      refine (abs_add_le _ _).trans ?_
      rw [abs_mul, abs_of_nonneg (sq_nonneg x)]
      have k7 := mul_le_mul_of_nonneg_right (k2.trans k5) (sq_nonneg x)
      have k8 := mul_nonneg hC4 (sq_nonneg x)
      nlinarith
    calc |A * x ^ 2 + T| * |O⁻¹| ≤ (C2 + C3 + C4) * (x ^ 2 + 1) * C1 :=
          mul_le_mul k6 k1 (abs_nonneg _) (by positivity)
      _ = (C2 + C3 + C4) * C1 * (x ^ 2 + 1) := by ring
  have hpb : ∀ s ∈ Ioo s0 a, |(-(glue S.Omu S.Omv (p s) (q s) * p' s ^ 2 +
      2 * J2 * glue S.lam S.nu (p s) (q s) / glue S.r S.r (p s) (q s) ^ 3) / glue S.Om S.Om (p s) (q s))| ≤
        C * (p' s ^ 2 + 1) := fun s hs => by
    obtain ⟨⟨⟨⟨⟨⟨k1, k2⟩, k3⟩, k4⟩, k5⟩, k6⟩, k7⟩ := hsub hs
    rw [gi] at k1
    exact est k1 k2 k4.1 hC2 (by linarith)
  have hqb : ∀ s ∈ Ioo s0 a, |(-(glue S.Omv S.Omu (p s) (q s) * q' s ^ 2 +
      2 * J2 * glue S.nu S.lam (p s) (q s) / glue S.r S.r (p s) (q s) ^ 3) / glue S.Om S.Om (p s) (q s))| ≤
        C * (q' s ^ 2 + 1) := fun s hs => by
    obtain ⟨⟨⟨⟨⟨⟨k1, k2⟩, k3⟩, k4⟩, k5⟩, k6⟩, k7⟩ := hsub hs
    rw [gi] at k1
    exact est k1 k3 k4.2 hC3 (by linarith)
  have hI : ∀ s ∈ Ioo s0 a, s ∈ Ioo b a := fun s hs => (hsub hs).2
  obtain ⟨K1, p1, hK1, hp1⟩ := riccati hs0a hC0 (fun s hs => g.geod_p s (hI s hs)) (fun s hs => g.deriv_p s (hI s hs))
    (fun s hs => (g.future s (hI s hs)).1) (fun s hs => (hsub hs).1.1.2.le) hpb
  obtain ⟨K2, q1, hK2, hq1⟩ := riccati hs0a hC0 (fun s hs => g.geod_q s (hI s hs)) (fun s hs => g.deriv_q s (hI s hs))
    (fun s hs => (g.future s (hI s hs)).2.1) (fun s hs => (hsub hs).1.2.le) hqb
  have hne' : (𝓝[<] a).NeBot := inferInstance
  have hp0 : 0 ≤ p1 := ge_of_tendsto hp1 (by filter_upwards [Ioo_mem_nhdsLT hba] with s hs using (g.future s hs).1)
  have hq0 : 0 ≤ q1 := ge_of_tendsto hq1 (by filter_upwards [Ioo_mem_nhdsLT hba] with s hs using (g.future s hs).2.1)
  refine ⟨p1, q1, hp0, hq0, ?_, hp1, hq1⟩
  rcases g.J2_nonneg.eq_or_lt with hJ0 | hJ0
  · -- `J2 = 0`: `(p' + q')' ≥ - C5 (p' + q')`
    obtain ⟨s2, hs2⟩ : ∃ s2, s2 = ((s0 + a) / 2 + a) / 2 := ⟨_, rfl⟩
    have hs2a : s2 < a := by rw [hs2]; linarith
    have hs2m : (s0 + a) / 2 < s2 := by rw [hs2]; linarith
    have hI2 : ∀ s ∈ Ico s2 a, s ∈ Ioo ((s0 + a) / 2) a ∧ s ∈ Ioo s0 a := fun s hs =>
      ⟨⟨hs2m.trans_le hs.1, hs.2⟩, ⟨by linarith [hs2m.trans_le hs.1], hs.2⟩⟩
    obtain ⟨D, hDD⟩ : ∃ D, D = (C2 + C3) * C1 * (K1 + K2) := ⟨_, rfl⟩
    have hK10 : 0 ≤ K1 := (g.future s2 (hI s2 (hI2 s2 ⟨le_rfl, hs2a⟩).2)).1.trans (hK1 s2 (hI2 s2 ⟨le_rfl, hs2a⟩).1)
    have hK20 : 0 ≤ K2 := (g.future s2 (hI s2 (hI2 s2 ⟨le_rfl, hs2a⟩).2)).2.1.trans (hK2 s2 (hI2 s2 ⟨le_rfl, hs2a⟩).1)
    have hder : ∀ s ∈ Ico s2 a, HasDerivAt (fun s => (p' s + q' s) * Real.exp (D * s))
        (((-(glue S.Omu S.Omv (p s) (q s) * p' s ^ 2) * (glue S.Om S.Om (p s) (q s))⁻¹) +
          (-(glue S.Omv S.Omu (p s) (q s) * q' s ^ 2) * (glue S.Om S.Om (p s) (q s))⁻¹)) * Real.exp (D * s) +
          (p' s + q' s) * (Real.exp (D * s) * D)) s := fun s hs => by
      have hs' := hI s (hI2 s hs).2
      have d1 := (g.geod_p s hs').add (g.geod_q s hs')
      have d2 : HasDerivAt (fun s => Real.exp (D * s)) (Real.exp (D * s) * D) s :=
        (((hasDerivAt_id s).const_mul D).congr_deriv (mul_one D)).exp
      refine (d1.mul d2).congr_deriv ?_
      rw [← hJ0]
      simp only [Pi.add_apply, mul_zero, zero_mul, add_zero, div_eq_mul_inv]
    have hmon : ∀ s ∈ Ico s2 a, (p' s2 + q' s2) * Real.exp (D * s2) ≤ (p' s + q' s) * Real.exp (D * s) := fun s hs => by
      refine le_of_deriv_nonneg (F := fun s => (p' s + q' s) * Real.exp (D * s)) hs.1
        (fun z hz => (hder z ⟨hz.1, hz.2.trans_lt hs.2⟩).continuousAt.continuousWithinAt)
        (fun z hz => hder z ⟨hz.1.le, hz.2.trans hs.2⟩) (fun z hz => ?_)
      have hz2 := hI2 z ⟨hz.1.le, hz.2.trans hs.2⟩
      obtain ⟨⟨⟨⟨⟨⟨k1, k2⟩, k3⟩, k4⟩, k5⟩, k6⟩, k7⟩ := hsub hz2.2
      rw [gi] at k1
      obtain ⟨f1, f2, -⟩ := g.future z k7
      have m1 := hK1 z hz2.1
      have m2 := hK2 z hz2.1
      have n : ∀ {A x B K : ℝ}, |A| ≤ B → 0 ≤ x → x ≤ K → 0 ≤ B → B ≤ C2 + C3 → 0 ≤ K → K ≤ K1 + K2 →
          -(D * x) ≤ -(A * x ^ 2) * (glue S.Om S.Om (p z) (q z))⁻¹ := by
        intro A x B K a1 a2 a3 a4 a5 a6 a7
        have b1 : |A * x ^ 2 * (glue S.Om S.Om (p z) (q z))⁻¹| ≤ D * x := by
          rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg x), hDD]
          calc |A| * x ^ 2 * |(glue S.Om S.Om (p z) (q z))⁻¹| ≤ (C2 + C3) * ((K1 + K2) * x) * C1 := by
                refine mul_le_mul (mul_le_mul (a1.trans a5) ?_ (sq_nonneg x) (by positivity)) k1 (abs_nonneg _) (by positivity)
                rw [pow_two]
                exact mul_le_mul_of_nonneg_right (a3.trans a7) a2
            _ = (C2 + C3) * C1 * (K1 + K2) * x := by ring
        have b2 := (abs_le.1 b1).2
        linarith
      have n1 := n k2 f1 m1 hC2 (by linarith) hK10 (by linarith)
      have n2 := n k3 f2 m2 hC3 (by linarith) hK20 (by linarith)
      have e3 := Real.exp_pos (D * z)
      have n3 : 0 ≤ (-(glue S.Omu S.Omv (p z) (q z) * p' z ^ 2) * (glue S.Om S.Om (p z) (q z))⁻¹) +
          (-(glue S.Omv S.Omu (p z) (q z) * q' z ^ 2) * (glue S.Om S.Om (p z) (q z))⁻¹) + D * (p' z + q' z) := by linarith
      have := mul_nonneg n3 e3.le
      linarith
    have hlim : Tendsto (fun s => (p' s + q' s) * Real.exp (D * s)) (𝓝[<] a) (𝓝 ((p1 + q1) * Real.exp (D * a))) :=
      (hp1.add hq1).mul (((Real.continuous_exp.comp (continuous_const.mul continuous_id)).tendsto a).mono_left
        nhdsWithin_le_nhds)
    have hge := ge_of_tendsto hlim (by
      filter_upwards [Ioo_mem_nhdsLT hs2a] with s hs using hmon s ⟨hs.1.le, hs.2⟩)
    have hpos := mul_pos (g.future s2 (hI s2 (hI2 s2 ⟨le_rfl, hs2a⟩).2)).2.2 (Real.exp_pos (D * s2))
    by_contra hn
    have := mul_nonpos_of_nonpos_of_nonneg (not_lt.1 hn) (Real.exp_pos (D * a)).le
    linarith
  · -- `J2 > 0`: `J2 ≤ r² Ω² p' q'`
    obtain ⟨R, hR, i1⟩ := glue_bdd (F := S.r) (G := S.r) g hba hP hQ (S.r_C1.cont _ hD) (S.r_C1.cont _ hD)
    obtain ⟨O, hO, i2⟩ := glue_bdd (F := S.Om) (G := S.Om) g hba hP hQ (S.Om_C1.cont _ hD) (S.Om_C1.cont _ hD)
    have hge : J2 ≤ R ^ 2 * O * (p1 * q1) := by
      refine ge_of_tendsto ((hp1.mul hq1).const_mul (R ^ 2 * O)) ?_
      filter_upwards [i1, i2, Ioo_mem_nhdsLT hba] with s i1 i2 hs
      obtain ⟨f1, f2, -⟩ := g.future s hs
      refine (g.causal s hs).trans (mul_le_mul_of_nonneg_right ?_ (mul_nonneg f1 f2))
      refine mul_le_mul ?_ ((le_abs_self _).trans i2) ?_ (sq_nonneg R)
      · rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) i1 2
      · have hm := g.mem s hs
        unfold glue
        split_ifs with h
        · rw [min_eq_left h, max_eq_right h] at hm; exact (S.Om_pos _ _ hm).le
        · have h' := (not_le.1 h).le
          rw [min_eq_right h', max_eq_left h'] at hm; exact (S.Om_pos _ _ hm).le
    rcases hp0.eq_or_lt with h | h
    · rw [← h] at hge
      simp at hge
      linarith
    · linarith

end Velocity

/-! ### End points and the centre -/

section EndPoints

open CauchyDev

variable {S : CauchyDev} {b a c : ℝ} {p q p' q' : ℝ → ℝ} {J2 : ℝ}

/-- `∂_v r > 0` on the centre of every development -/
theorem lam_centre_pos (hc : 0 < c) (h : (c, c) ∈ S.D) : 0 < S.lam c c := by
  have h1 := cone_deriv S.r_C1 hc h
  have h2 : 0 ≤ S.lam c c := by
    rw [hasDerivWithinAt_iff_tendsto_slope' (by simp)] at h1
    obtain ⟨δ, hδ, hm⟩ := ray_mem hc h
    refine ge_of_tendsto h1 ?_
    filter_upwards [Ioo_mem_nhdsGT (by linarith : c < c + δ)] with y hy
    rw [slope_def_field, S.r_centre c h, sub_zero]
    exact div_nonneg (S.r_pos c y (hm c y le_rfl hy.1.le hy.2) hy.1).le (by linarith [hy.1])
  have h3 := S.lam_mul_nu_centre h
  have h4 := S.Om_pos c c h
  refine lt_of_le_of_ne h2 (fun h5 => ?_)
  rw [← h5] at h3
  linarith

private lemma side (hD : S.D = E) (g : S.CausalGeodesic b a p q p' q' J2) (hba : b < a) (hJ : 0 < J2)
    (hs : ∀ s ∈ Ioo b a, p s < q s) (hP : Tendsto p (𝓝[<] a) (𝓝 c)) (hQ : Tendsto q (𝓝[<] a) (𝓝 c)) : False := by
  have hne' : (𝓝[<] a).NeBot := inferInstance
  obtain ⟨s0, hs0⟩ : (Ioo b a).Nonempty := nonempty_Ioo.2 hba
  have hc : 0 < c := by
    have h1 : p s0 ≤ c := ge_of_tendsto hP (by
      filter_upwards [Ioo_mem_nhdsLT hs0.2] with t ht using GeoEnergy.mono_p g hs0 ⟨hs0.1.trans ht.1, ht.2⟩ ht.1.le)
    have h2 : q s0 ≤ c := ge_of_tendsto hQ (by
      filter_upwards [Ioo_mem_nhdsLT hs0.2] with t ht using GeoEnergy.mono_q g hs0 ⟨hs0.1.trans ht.1, ht.2⟩ ht.1.le)
    have := GeoEnergy.sum_pos g hs0
    linarith
  have hE : (c, c) ∈ S.D := by rw [hD]; exact ⟨by show 0 ≤ c + c; linarith, le_rfl⟩
  have hl := lam_centre_pos hc hE
  have hO := S.Om_pos c c hE
  have ht : Tendsto (fun s => ((p s, q s) : ℝ × ℝ)) (𝓝[<] a) (𝓝[S.D] (c, c)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨hP.prodMk_nhds hQ, ?_⟩
    filter_upwards [Ioo_mem_nhdsLT hba] with s h
    have := g.mem s h
    rwa [min_eq_left (hs s h).le, max_eq_right (hs s h).le] at this
  have tl : Tendsto (fun s => S.lam (p s) (q s)) (𝓝[<] a) (𝓝 (S.lam c c)) := (S.lam_C1.cont _ hE).tendsto.comp ht
  have tn : Tendsto (fun s => S.nu (p s) (q s)) (𝓝[<] a) (𝓝 (S.nu c c)) := (S.nu_C1.cont _ hE).tendsto.comp ht
  have tO : Tendsto (fun s => S.Om (p s) (q s)) (𝓝[<] a) (𝓝 (S.Om c c)) := (S.Om_C1.cont _ hE).tendsto.comp ht
  have tU : Tendsto (fun s => S.Omu (p s) (q s)) (𝓝[<] a) (𝓝 (S.Omu c c)) := (S.Om_C1.cont_u _ hE).tendsto.comp ht
  have tr : Tendsto (fun s => S.r (p s) (q s)) (𝓝[<] a) (𝓝 0) := by
    have := (S.r_C1.cont _ hE).tendsto.comp ht
    rw [show S.r (c, c).1 (c, c).2 = 0 from S.r_centre c hE] at this
    exact this
  obtain ⟨l, hl'⟩ : ∃ l, l = S.lam c c / 2 := ⟨_, rfl⟩
  have hl0 : 0 < l := by rw [hl']; linarith
  obtain ⟨o, ho'⟩ : ∃ o, o = S.Om c c / 2 := ⟨_, rfl⟩
  have ho0 : 0 < o := by rw [ho']; linarith
  have e1 : ∀ᶠ s in 𝓝[<] a, l < S.lam (p s) (q s) := tl.eventually (lt_mem_nhds (by rw [hl']; linarith))
  have e2 : ∀ᶠ s in 𝓝[<] a, |S.nu (p s) (q s)| < |S.nu c c| + 1 := tn.abs.eventually (gt_mem_nhds (lt_add_one _))
  have e3 : ∀ᶠ s in 𝓝[<] a, o < S.Om (p s) (q s) := tO.eventually (lt_mem_nhds (by rw [ho']; linarith))
  have e4 : ∀ᶠ s in 𝓝[<] a, S.Om (p s) (q s) < S.Om c c + 1 := tO.eventually (gt_mem_nhds (lt_add_one _))
  have e5 : ∀ᶠ s in 𝓝[<] a, |S.Omu (p s) (q s)| < |S.Omu c c| + 1 := tU.abs.eventually (gt_mem_nhds (lt_add_one _))
  have e6 : ∀ᶠ s in 𝓝[<] a, |p s| < |c| + 1 := hP.abs.eventually (gt_mem_nhds (lt_add_one _))
  obtain ⟨s1, hs1, hsub⟩ := (mem_nhdsLT_iff_exists_Ioo_subset).1
    ((((((e1.and e2).and e3).and e4).and e5).and e6).and (Ioo_mem_nhdsLT hba))
  have hs1a : s1 < a := hs1
  obtain ⟨C, hC⟩ : ∃ C, C = (|S.Omu c c| + 1) / o := ⟨_, rfl⟩
  have hC0 : 0 ≤ C := by rw [hC]; positivity
  have gl : ∀ s ∈ Ioo b a, ∀ F G : ℝ → ℝ → ℝ, glue F G (p s) (q s) = F (p s) (q s) := fun s h F G =>
    ite_eq_left (hs s h).le
  have rp : ∀ s ∈ Ioo b a, 0 < S.r (p s) (q s) := fun s h => by
    have := g.mem s h
    rw [min_eq_left (hs s h).le, max_eq_right (hs s h).le] at this
    exact S.r_pos _ _ this (hs s h)
  -- `p'` is bounded
  obtain ⟨K, hK⟩ := riccati_le (f := p') (F := p) hs1a hC0 (fun s h => g.geod_p s (hsub h).2)
    (fun s h => g.deriv_p s (hsub h).2) (fun s h => (g.future s (hsub h).2).1) (fun s h => (hsub h).1.2.le)
    (fun s h => by
      obtain ⟨⟨⟨⟨⟨⟨k1, k2⟩, k3⟩, k4⟩, k5⟩, k6⟩, k7⟩ := hsub h
      rw [gl s k7, gl s k7, gl s k7, gl s k7, hC]
      have hOp : 0 < S.Om (p s) (q s) := ho0.trans k3
      have h1 : 0 ≤ 2 * J2 * S.lam (p s) (q s) / S.r (p s) (q s) ^ 3 := by
        have := rp s k7
        have := hl0.trans k1
        positivity
      rw [div_le_iff₀ hOp]
      have h2 : -(S.Omu (p s) (q s) * p' s ^ 2) ≤ (|S.Omu c c| + 1) * p' s ^ 2 := by
        have := mul_le_mul_of_nonneg_right ((neg_le_abs _).trans k5.le) (sq_nonneg (p' s))
        linarith
      have h3 : (|S.Omu c c| + 1) * p' s ^ 2 ≤ (|S.Omu c c| + 1) / o * (p' s ^ 2 + 1) * S.Om (p s) (q s) := by
        have h4 : (|S.Omu c c| + 1) / o * (p' s ^ 2 + 1) * o = (|S.Omu c c| + 1) * (p' s ^ 2 + 1) := by
          field_simp
        have h5 : (|S.Omu c c| + 1) / o * (p' s ^ 2 + 1) * o ≤ (|S.Omu c c| + 1) / o * (p' s ^ 2 + 1) * S.Om (p s) (q s) :=
          mul_le_mul_of_nonneg_left k3.le (by positivity)
        have h6 := abs_nonneg (S.Omu c c)
        linarith
      linarith)
  -- `r` cannot increase near the end
  have hfr : ∃ᶠ s in 𝓝[<] a, S.nu (p s) (q s) * p' s + S.lam (p s) (q s) * q' s ≤ 0 := by
    intro hn
    obtain ⟨s2, hs2, hsub2⟩ := (mem_nhdsLT_iff_exists_Ioo_subset).1 (hn.and (Ioo_mem_nhdsLT hba))
    have hs2a : s2 < a := hs2
    have dr : ∀ s ∈ Ioo s2 a, HasDerivAt (fun t => glue S.r S.r (p t) (q t))
        (S.nu (p s) (q s) * p' s + S.lam (p s) (q s) * q' s) s := fun s h => by
      have := r_along hD g (hsub2 h).2 (hs s (hsub2 h).2).ne
      rwa [gl s (hsub2 h).2, gl s (hsub2 h).2] at this
    obtain ⟨s3, hs3⟩ : ∃ s3, s3 = (s2 + a) / 2 := ⟨_, rfl⟩
    have h3 : s3 ∈ Ioo s2 a := by rw [hs3]; constructor <;> linarith
    have h4 : S.r (p s3) (q s3) ≤ 0 := by
      refine ge_of_tendsto tr ?_
      filter_upwards [Ioo_mem_nhdsLT h3.2] with s h
      have hm : ∀ x ∈ Icc s3 s, x ∈ Ioo s2 a := fun x hx => ⟨h3.1.trans_le hx.1, hx.2.trans_lt h.2⟩
      have h5 := le_of_deriv_nonneg (F := fun t => glue S.r S.r (p t) (q t))
        (F' := fun s => S.nu (p s) (q s) * p' s + S.lam (p s) (q s) * q' s) h.1.le
        (fun x hx => (dr x (hm x hx)).continuousAt.continuousWithinAt) (fun x hx => dr x (hm x ⟨hx.1.le, hx.2.le⟩))
        (fun x hx => (not_le.1 (hsub2 (hm x ⟨hx.1.le, hx.2.le⟩)).1).le)
      rwa [gl s3 (hsub2 h3).2, gl s (hsub2 (hm s ⟨h.1.le, le_rfl⟩)).2] at h5
    exact absurd (rp s3 (hsub2 h3).2) (not_lt.2 h4)
  -- at such times `q'` is bounded too, and `r² Ω² p' q'` is small
  obtain ⟨N, hN⟩ : ∃ N, N = (|S.nu c c| + 1) * K / l := ⟨_, rfl⟩
  have e7 : ∀ᶠ s in 𝓝[<] a, S.r (p s) (q s) ^ 2 * ((S.Om c c + 1) * (K * N)) < J2 := by
    have h1 : Tendsto (fun s => S.r (p s) (q s) ^ 2 * ((S.Om c c + 1) * (K * N))) (𝓝[<] a) (𝓝 (0 ^ 2 * ((S.Om c c + 1) * (K * N)))) :=
      (tr.pow 2).mul_const _
    exact h1.eventually (gt_mem_nhds (by simpa using hJ))
  have h8 : Ioo ((s1 + a) / 2) a ∈ 𝓝[<] a := Ioo_mem_nhdsLT (by linarith)
  obtain ⟨s, ⟨hs2, hs3⟩, hs4⟩ := (hfr.and_eventually e7).and_eventually h8 |>.exists
  obtain ⟨⟨⟨⟨⟨⟨k1, k2⟩, k3⟩, k4⟩, k5⟩, k6⟩, k7⟩ := hsub (show s ∈ Ioo s1 a from ⟨by linarith [hs4.1], hs4.2⟩)
  obtain ⟨f1, f2, -⟩ := g.future s k7
  have hpK := hK s hs4
  have hK0 : 0 ≤ K := f1.trans hpK
  have hqN : q' s ≤ N := by
    rw [hN, le_div_iff₀ hl0]
    have i1 : q' s * l ≤ S.lam (p s) (q s) * q' s := by
      have := mul_le_mul_of_nonneg_right k1.le f2
      linarith
    have i2 : -(S.nu (p s) (q s) * p' s) ≤ (|S.nu c c| + 1) * p' s := by
      have := mul_le_mul_of_nonneg_right ((neg_le_abs _).trans k2.le) f1
      linarith
    have i3 := mul_le_mul_of_nonneg_left hpK (by positivity : 0 ≤ |S.nu c c| + 1)
    linarith
  have h9 := g.causal s k7
  rw [gl s k7, gl s k7] at h9
  have h10 : S.r (p s) (q s) ^ 2 * S.Om (p s) (q s) * (p' s * q' s) ≤ S.r (p s) (q s) ^ 2 * ((S.Om c c + 1) * (K * N)) := by
    rw [mul_assoc]
    refine mul_le_mul_of_nonneg_left ?_ (sq_nonneg _)
    exact mul_le_mul k4.le (mul_le_mul hpK hqN f2 hK0) (mul_nonneg f1 f2) (by linarith)
  linarith

/-- **No end point on the centre for `J2 > 0`.** -/
theorem no_end_on_centre (hD : S.D = E) (g : S.CausalGeodesic b a p q p' q' J2) (hba : b < a) (hJ : 0 < J2) :
    ¬ (Tendsto p (𝓝[<] a) (𝓝 c) ∧ Tendsto q (𝓝[<] a) (𝓝 c)) := by
  rintro ⟨hP, hQ⟩
  rcases one_side g hJ with h | h
  · exact side hD g hba hJ h hP hQ
  · exact side hD (swap hD g) hba hJ h hQ hP

/-- In a causally complete development every causal geodesic on a bounded interval has an end point with a nonzero
limit velocity; it lies on the centre only if `J2 = 0`. -/
theorem end_data (hc : S.CausallyComplete) (g : S.CausalGeodesic b a p q p' q' J2) (hba : b < a) :
    ∃ P Q p1 q1 : ℝ, (min P Q, max P Q) ∈ S.D ∧ (J2 = 0 ∨ P ≠ Q) ∧ 0 ≤ p1 ∧ 0 ≤ q1 ∧ 0 < p1 + q1 ∧
      Tendsto p (𝓝[<] a) (𝓝 P) ∧ Tendsto q (𝓝[<] a) (𝓝 Q) ∧ Tendsto p' (𝓝[<] a) (𝓝 p1) ∧
      Tendsto q' (𝓝[<] a) (𝓝 q1) := by
  have hD : S.D = E := (S.full hc.complete.1 hc.complete.2).1
  obtain ⟨P, Q, h1, h2, h3⟩ := hc b a p q p' q' J2 hba g
  have h4 : J2 = 0 ∨ P ≠ Q := by
    rcases g.J2_nonneg.eq_or_lt with h | h
    · exact Or.inl h.symm
    · refine Or.inr (fun h5 => no_end_on_centre (c := P) hD g hba h ⟨h2, by rw [h5]; exact h3⟩)
  obtain ⟨p1, q1, k1, k2, k3, k4, k5⟩ := end_velocity g hba h1 h2 h3 h4
  exact ⟨P, Q, p1, q1, h1, h4, k1, k2, k3, h2, h3, k4, k5⟩

end EndPoints

end CauchyGeodesicFacts

end ScalarCollapse
