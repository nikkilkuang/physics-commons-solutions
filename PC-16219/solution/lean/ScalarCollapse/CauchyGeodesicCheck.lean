import ScalarCollapse.CauchyGeodesicComplete
import ScalarCollapse.CauchyCritCheckFlat
import ScalarCollapse.CauchyFallOffCheck
import ScalarCollapse.CauchyExamples
import ScalarCollapse.CauchyCheckCrunch

/-!
# Tests of the definition of causal geodesic completeness with examples

Written by the referee of review 57 (an AI agent). The definitions are in `CauchyGeodesic.lean`.

*Flat space.* All straight lines with a causal direction are `CausalGeodesic`s, with the right angular momentum (`line`,
`line_centre`). With the other sign of the angular momentum term, or with `∂_u r` in the place of `∂_v r`, the equation fails
(`wrong_sign`, `wrong_side`). Flat space is `CausallyComplete` (`flat_direct`, without the theorem `causallyComplete_iff`),
and it satisfies all hypotheses of `alternative_b_excluded` (`flat_hyp`).

*Parts of flat space.* The part `{u < us}` is not `CausallyComplete`: the centre has no end point there (`cutCentre_not`), nor
has a straight line with `J2 = 1` (`cutCentre_line`, `cutCentre_line_no_end`).

*Solutions with `Ω²` not constant.* In the expanding universe `cosmology` the comoving observers, among them the centre, with
their proper time as parameter, and the ingoing null geodesics, which run through the centre, are `CausalGeodesic`s
(`cosm_observer`, `cosm_proper`, `cosm_null`). The collapsing universe `crunch` is not `CausallyComplete`, because an ingoing
null geodesic runs through the centre and into the singularity at a finite value of its affine parameter (`crunch_null`,
`crunch_not`).
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyGeodesicCheck

/-! ### Flat space -/

section Flat

open CauchyDev

/-- straight lines in flat space, with angular momentum -/
theorem line {b a T e A B C J2 : ℝ} (he : 0 < e) (hA : A ≤ e ^ 2) (hJ : J2 = A * C - B ^ 2)
    (hJ0 : 0 ≤ J2) (hpos : ∀ s ∈ Ioo b a, 0 < A * s ^ 2 + 2 * B * s + C) (hT : 0 ≤ T + e * b) :
    minkowski.CausalGeodesic b a (fun s => T + e * s - √(A * s ^ 2 + 2 * B * s + C))
      (fun s => T + e * s + √(A * s ^ 2 + 2 * B * s + C))
      (fun s => e - (A * s + B) / √(A * s ^ 2 + 2 * B * s + C))
      (fun s => e + (A * s + B) / √(A * s ^ 2 + 2 * B * s + C)) J2 := by
  have hR : ∀ s ∈ Ioo b a, 0 < √(A * s ^ 2 + 2 * B * s + C) := fun s hs => Real.sqrt_pos.2 (hpos s hs)
  have hsq : ∀ s ∈ Ioo b a, √(A * s ^ 2 + 2 * B * s + C) ^ 2 = A * s ^ 2 + 2 * B * s + C := fun s hs =>
    Real.sq_sqrt (hpos s hs).le
  have dQ : ∀ s, HasDerivAt (fun s => A * s ^ 2 + 2 * B * s + C) (2 * (A * s + B)) s := fun s =>
    ((((hasDerivAt_pow 2 s).const_mul A).add ((hasDerivAt_id s).const_mul (2 * B))).add_const C).congr_deriv
      (by simp; ring)
  have dR : ∀ s ∈ Ioo b a, HasDerivAt (fun s => √(A * s ^ 2 + 2 * B * s + C))
      ((A * s + B) / √(A * s ^ 2 + 2 * B * s + C)) s := fun s hs => by
    refine ((dQ s).sqrt (hpos s hs).ne').congr_deriv ?_
    have := (hR s hs).ne'
    field_simp
  have dL : ∀ s, HasDerivAt (fun s => T + e * s) e s := fun s =>
    (((hasDerivAt_id s).const_mul e).const_add T).congr_deriv (mul_one e)
  have dN : ∀ s, HasDerivAt (fun s => A * s + B) A s := fun s =>
    (((hasDerivAt_id s).const_mul A).add_const B).congr_deriv (mul_one A)
  have ddR : ∀ s ∈ Ioo b a, HasDerivAt (fun s => (A * s + B) / √(A * s ^ 2 + 2 * B * s + C))
      (J2 / √(A * s ^ 2 + 2 * B * s + C) ^ 3) s := fun s hs => by
    refine ((dN s).div (dR s hs) (hR s hs).ne').congr_deriv ?_
    have h1 := hsq s hs
    have h2 := (hR s hs).ne'
    generalize √(A * s ^ 2 + 2 * B * s + C) = R at h1 h2 ⊢
    rw [hJ]
    field_simp
    linear_combination A * h1
  have hle : ∀ s ∈ Ioo b a, T + e * s - √(A * s ^ 2 + 2 * B * s + C) ≤
      T + e * s + √(A * s ^ 2 + 2 * B * s + C) := fun s hs => by linarith [hR s hs]
  -- `((A s + B)/R)² ≤ A ≤ e²`
  have hv : ∀ s ∈ Ioo b a, ((A * s + B) / √(A * s ^ 2 + 2 * B * s + C)) ^ 2 * √(A * s ^ 2 + 2 * B * s + C) ^ 2 =
      A * √(A * s ^ 2 + 2 * B * s + C) ^ 2 - J2 := fun s hs => by
    have h1 := hsq s hs
    have h2 := (hR s hs).ne'
    generalize √(A * s ^ 2 + 2 * B * s + C) = R at h1 h2 ⊢
    rw [hJ]
    field_simp
    linear_combination (-A) * h1
  have hab : ∀ s ∈ Ioo b a, |(A * s + B) / √(A * s ^ 2 + 2 * B * s + C)| ≤ e := fun s hs => by
    refine abs_le_of_sq_le_sq ?_ he.le
    have h1 := hv s hs
    have h2 : 0 < √(A * s ^ 2 + 2 * B * s + C) ^ 2 := pow_pos (hR s hs) 2
    refine le_trans ?_ hA
    refine le_of_mul_le_mul_right ?_ h2
    linarith
  have hr : ∀ s ∈ Ioo b a, glue minkowski.r minkowski.r (T + e * s - √(A * s ^ 2 + 2 * B * s + C))
      (T + e * s + √(A * s ^ 2 + 2 * B * s + C)) = √(A * s ^ 2 + 2 * B * s + C) := fun s hs => by
    unfold glue
    rw [ite_eq_left (hle s hs)]
    show (_ - _) / 2 = _
    ring
  exact {
    J2_nonneg := hJ0
    mem := fun s hs => by
      rw [min_eq_left (hle s hs), max_eq_right (hle s hs)]
      refine ⟨?_, hle s hs⟩
      show 0 ≤ (T + e * s - √(A * s ^ 2 + 2 * B * s + C)) + (T + e * s + √(A * s ^ 2 + 2 * B * s + C))
      have := mul_le_mul_of_nonneg_left hs.1.le he.le
      linarith
    deriv_p := fun s hs => (dL s).sub (dR s hs)
    deriv_q := fun s hs => (dL s).add (dR s hs)
    future := fun s hs => by
      have h := abs_le.1 (hab s hs)
      exact ⟨by linarith [h.2], by linarith [h.1], by linarith⟩
    causal := fun s hs => by
      rw [hr s hs]
      have h1 : glue minkowski.Om minkowski.Om (T + e * s - √(A * s ^ 2 + 2 * B * s + C))
        (T + e * s + √(A * s ^ 2 + 2 * B * s + C)) = 1 := by unfold glue; split_ifs <;> rfl
      rw [h1]
      have h2 := hv s hs
      have h3 := mul_le_mul_of_nonneg_right hA (sq_nonneg (√(A * s ^ 2 + 2 * B * s + C)))
      nlinarith
    geod_p := fun s hs => by
      refine ((hasDerivAt_const s e).sub (ddR s hs)).congr_deriv ?_
      rw [hr s hs]
      unfold glue
      simp only [hle s hs, ite_true]
      show 0 - _ = -(0 * _ + 2 * J2 * (1 / 2) / _) / 1
      ring
    geod_q := fun s hs => by
      refine ((hasDerivAt_const s e).add (ddR s hs)).congr_deriv ?_
      rw [hr s hs]
      unfold glue
      simp only [hle s hs, ite_true]
      show 0 + _ = -(0 * _ + 2 * J2 * (-1 / 2) / _) / 1
      ring }

/-- a straight line that runs through the centre (at `s = 0`): `x = s w`, `|w| ≤ e` -/
theorem line_centre {b a T e w : ℝ} (he : 0 < e) (hw : |w| ≤ e) (hT : 0 ≤ T + e * b) :
    minkowski.CausalGeodesic b a (fun s => T + (e - w) * s) (fun s => T + (e + w) * s)
      (fun _ => e - w) (fun _ => e + w) 0 := by
  have hw' := abs_le.1 hw
  have hl : ∀ k s : ℝ, HasDerivAt (fun s => T + k * s) k s := fun k s =>
    (((hasDerivAt_id s).const_mul k).const_add T).congr_deriv (mul_one k)
  have h0 : ∀ x y : ℝ, glue minkowski.Omu minkowski.Omv x y = 0 := fun x y => by unfold glue; split_ifs <;> rfl
  have h0' : ∀ x y : ℝ, glue minkowski.Omv minkowski.Omu x y = 0 := fun x y => by unfold glue; split_ifs <;> rfl
  exact {
    J2_nonneg := le_rfl
    mem := fun s hs => by
      refine ⟨?_, min_le_max⟩
      show 0 ≤ min (T + (e - w) * s) (T + (e + w) * s) + max (T + (e - w) * s) (T + (e + w) * s)
      rw [min_add_max]
      have := mul_le_mul_of_nonneg_left hs.1.le he.le
      linarith
    deriv_p := fun s _ => hl _ s
    deriv_q := fun s _ => hl _ s
    future := fun s _ => ⟨by linarith [hw'.2], by linarith [hw'.1], by linarith⟩
    causal := fun s _ => by
      have h1 : glue minkowski.Om minkowski.Om (T + (e - w) * s) (T + (e + w) * s) = 1 := by
        unfold glue; split_ifs <;> rfl
      rw [h1, mul_one]
      exact mul_nonneg (sq_nonneg _) (mul_nonneg (by linarith [hw'.2]) (by linarith [hw'.1]))
    geod_p := fun s _ => (hasDerivAt_const s _).congr_deriv (by rw [h0]; simp)
    geod_q := fun s _ => (hasDerivAt_const s _).congr_deriv (by rw [h0']; simp) }

variable {b a : ℝ} {p q p' q' : ℝ → ℝ} {J2 : ℝ}

lemma mink_r_pos (g : minkowski.CausalGeodesic b a p q p' q' J2) (hJ : 0 < J2) {s : ℝ} (hs : s ∈ Ioo b a) :
    0 < glue minkowski.r minkowski.r (p s) (q s) := by
  have h1 : 0 ≤ glue minkowski.r minkowski.r (p s) (q s) := by
    unfold glue
    split_ifs with h
    · show 0 ≤ (q s - p s) / 2; linarith
    · show 0 ≤ (p s - q s) / 2; linarith [not_le.1 h]
  refine lt_of_le_of_ne h1 (fun h => ?_)
  have h2 := g.causal s hs
  rw [← h] at h2
  simp at h2
  linarith

/-- with the wrong sign of the angular momentum term the equation fails on every geodesic with `J2 > 0` -/
theorem wrong_sign (g : minkowski.CausalGeodesic b a p q p' q' J2) (hJ : 0 < J2) {s : ℝ} (hs : s ∈ Ioo b a) :
    ¬ HasDerivAt p' (-(glue minkowski.Omu minkowski.Omv (p s) (q s) * p' s ^ 2 -
      2 * J2 * glue minkowski.lam minkowski.nu (p s) (q s) / glue minkowski.r minkowski.r (p s) (q s) ^ 3) /
        glue minkowski.Om minkowski.Om (p s) (q s)) s := by
  intro h
  have h1 := h.unique (g.geod_p s hs)
  have hr := mink_r_pos g hJ hs
  have hO : glue minkowski.Om minkowski.Om (p s) (q s) = 1 := by unfold glue; split_ifs <;> rfl
  have hl : glue minkowski.lam minkowski.nu (p s) (q s) ≠ 0 := by
    unfold glue
    split_ifs
    · show (1 : ℝ) / 2 ≠ 0; norm_num
    · show (-1 : ℝ) / 2 ≠ 0; norm_num
  have h2 : 2 * J2 * glue minkowski.lam minkowski.nu (p s) (q s) / glue minkowski.r minkowski.r (p s) (q s) ^ 3 = 0 := by
    rw [hO, div_one, div_one] at h1
    linarith
  have h3 : 2 * J2 * glue minkowski.lam minkowski.nu (p s) (q s) / glue minkowski.r minkowski.r (p s) (q s) ^ 3 ≠ 0 :=
    div_ne_zero (mul_ne_zero (by linarith) hl) (pow_ne_zero 3 hr.ne')
  exact h3 h2

/-- with `∂_u r` in the place of `∂_v r` the equation fails -/
theorem wrong_side (g : minkowski.CausalGeodesic b a p q p' q' J2) (hJ : 0 < J2) {s : ℝ} (hs : s ∈ Ioo b a) :
    ¬ HasDerivAt p' (-(glue minkowski.Omu minkowski.Omv (p s) (q s) * p' s ^ 2 +
      2 * J2 * glue minkowski.nu minkowski.lam (p s) (q s) / glue minkowski.r minkowski.r (p s) (q s) ^ 3) /
        glue minkowski.Om minkowski.Om (p s) (q s)) s := by
  have e : glue minkowski.nu minkowski.lam (p s) (q s) = -glue minkowski.lam minkowski.nu (p s) (q s) := by
    unfold glue
    split_ifs
    · show (-1 : ℝ) / 2 = -(1 / 2); norm_num
    · show (1 : ℝ) / 2 = -(-1 / 2); norm_num
  have h := wrong_sign g hJ hs
  rw [e]
  convert h using 4
  ring

/-- **Flat space is future causally geodesically complete**; direct proof from the two equations: `p' + q'` is
constant. -/
theorem flat_direct : minkowski.CausallyComplete := by
  intro b a p q p' q' J2 hba g
  have hd : ∀ s ∈ Ioo b a, HasDerivAt (fun t => p' t + q' t) 0 s := fun s hs => by
    refine ((g.geod_p s hs).add (g.geod_q s hs)).congr_deriv ?_
    unfold glue
    split_ifs
    · show -(0 * _ + 2 * J2 * (1 / 2) / _) / 1 + -(0 * _ + 2 * J2 * (-1 / 2) / _) / 1 = 0
      ring
    · show -(0 * _ + 2 * J2 * (-1 / 2) / _) / 1 + -(0 * _ + 2 * J2 * (1 / 2) / _) / 1 = 0
      ring
  obtain ⟨s0, hs0⟩ : (Ioo b a).Nonempty := nonempty_Ioo.2 hba
  have hconst : ∀ s ∈ Ioo b a, p' s + q' s = p' s0 + q' s0 := fun s hs => by
    have h := (convex_Ioo b a).norm_image_sub_le_of_norm_hasDerivWithin_le (f := fun t => p' t + q' t)
      (f' := fun _ => 0) (C := 0) (fun t ht => (hd t ht).hasDerivWithinAt) (fun t _ => by simp) hs0 hs
    have h' : ‖(p' s + q' s) - (p' s0 + q' s0)‖ ≤ 0 := by simpa using h
    have := norm_le_zero_iff.1 h'
    linarith
  obtain ⟨K, hK⟩ : ∃ K, K = p' s0 + q' s0 := ⟨_, rfl⟩
  have hK0 : 0 ≤ K := by rw [hK]; exact (g.future s0 hs0).2.2.le
  have bd : ∀ (f f' : ℝ → ℝ), (∀ s ∈ Ioo b a, HasDerivAt f (f' s) s) → (∀ s ∈ Ioo b a, 0 ≤ f' s ∧ f' s ≤ K) →
      ∀ s ∈ Ioo b a, f s ≤ f s0 + K * (a - b) := fun f f' h1 h2 s hs => by
    have h := (convex_Ioo b a).norm_image_sub_le_of_norm_hasDerivWithin_le (f := f) (f' := f') (C := K)
      (fun t ht => (h1 t ht).hasDerivWithinAt)
      (fun t ht => by rw [Real.norm_eq_abs, abs_of_nonneg (h2 t ht).1]; exact (h2 t ht).2) hs0 hs
    rw [Real.norm_eq_abs, Real.norm_eq_abs] at h
    have h3 : |s - s0| ≤ a - b := by rw [abs_le]; constructor <;> linarith [hs.1, hs.2, hs0.1, hs0.2]
    have h4 := mul_le_mul_of_nonneg_left h3 hK0
    linarith [le_abs_self (f s - f s0)]
  refine GeoEnergy.endpoint (R := max (p s0) (q s0) + K * (a - b)) rfl hba g (fun s hs => ⟨?_, ?_⟩)
  · refine (bd p p' g.deriv_p (fun t ht => ⟨(g.future t ht).1, ?_⟩) s hs).trans
      (by linarith [le_max_left (p s0) (q s0)])
    have := hconst t ht
    linarith [(g.future t ht).2.1]
  · refine (bd q q' g.deriv_q (fun t ht => ⟨(g.future t ht).2.1, ?_⟩) s hs).trans
      (by linarith [le_max_right (p s0) (q s0)])
    have := hconst t ht
    linarith [(g.future t ht).1]

/-- the hypotheses of `alternative_b_excluded` hold for flat space -/
theorem flat_hyp : CauchyCritCheckFlat.flat.CausallyComplete ∧
    CauchyCritCheckFlat.flat.FallOff 1 0 1 :=
  ⟨(causallyComplete_iff (ω := 1) (by norm_num) (CauchyFallOffCheck.flat_fallOff 1)).2
    CauchyCritCheckFlat.flat_complete, CauchyFallOffCheck.flat_fallOff 1⟩

end Flat

/-! ### Parts of flat space -/

section Cut

open CauchyDev CauchyCritCheckFlat

/-- the centre of `{u < us}` in flat space -/
theorem cutCentre_centre {us : ℝ} (hus : 0 < us) :
    (cutCentre us hus).CausalGeodesic 0 us (fun s => s) (fun s => s) (fun _ => 1) (fun _ => 1) 0 where
  J2_nonneg := le_rfl
  mem := fun s hs => by
    rw [min_self, max_self]
    exact ⟨⟨by show 0 ≤ s + s; linarith [hs.1], le_rfl⟩, hs.2⟩
  deriv_p := fun s _ => hasDerivAt_id s
  deriv_q := fun s _ => hasDerivAt_id s
  future := fun s _ => ⟨zero_le_one, zero_le_one, by norm_num⟩
  causal := fun s _ => by
    have : glue (cutCentre us hus).r (cutCentre us hus).r s s = 0 := by
      unfold glue
      rw [ite_eq_left le_rfl]
      show (s - s) / 2 = 0
      simp
    rw [this]
    simp
  geod_p := fun s _ => (hasDerivAt_const s (1 : ℝ)).congr_deriv (by
    unfold glue
    simp only [le_refl, ite_true]
    show (0 : ℝ) = -(0 * 1 ^ 2 + 2 * 0 * (1 / 2) / ((s - s) / 2) ^ 3) / 1
    simp)
  geod_q := fun s _ => (hasDerivAt_const s (1 : ℝ)).congr_deriv (by
    unfold glue
    simp only [le_refl, ite_true]
    show (0 : ℝ) = -(0 * 1 ^ 2 + 2 * 0 * (-(1 / 2)) / ((s - s) / 2) ^ 3) / 1
    simp)

theorem cutCentre_not {us : ℝ} (hus : 0 < us) : ¬ (cutCentre us hus).CausallyComplete := by
  intro h
  obtain ⟨P, Q, hPQ, hP, hQ⟩ := h 0 us _ _ _ _ 0 hus (cutCentre_centre hus)
  have h1 : Tendsto (fun s : ℝ => s) (𝓝[<] us) (𝓝 us) := nhdsWithin_le_nhds
  have e1 : P = us := tendsto_nhds_unique hP h1
  have e2 : Q = us := tendsto_nhds_unique hQ h1
  rw [e1, e2, min_self] at hPQ
  exact lt_irrefl _ hPQ.2

/-- A geodesic of flat space that stays in `{u < us}` is a geodesic of `cutCentre us`. -/
theorem restrict {us : ℝ} (hus : 0 < us) {b a : ℝ} {p q p' q' : ℝ → ℝ} {J2 : ℝ}
    (g : minkowski.CausalGeodesic b a p q p' q' J2) (h : ∀ s ∈ Ioo b a, min (p s) (q s) < us) :
    (cutCentre us hus).CausalGeodesic b a p q p' q' J2 := by
  have e : ∀ x y : ℝ, glue (cutCentre us hus).nu (cutCentre us hus).lam x y = glue minkowski.nu minkowski.lam x y := by
    intro x y
    unfold glue
    split_ifs
    · show -(1 / 2 : ℝ) = -1 / 2; norm_num
    · rfl
  have e' : ∀ x y : ℝ, glue (cutCentre us hus).lam (cutCentre us hus).nu x y = glue minkowski.lam minkowski.nu x y := by
    intro x y
    unfold glue
    split_ifs
    · rfl
    · show -(1 / 2 : ℝ) = -1 / 2; norm_num
  exact {
    J2_nonneg := g.J2_nonneg
    mem := fun s hs => ⟨g.mem s hs, h s hs⟩
    deriv_p := g.deriv_p
    deriv_q := g.deriv_q
    future := g.future
    causal := g.causal
    geod_p := fun s hs => by rw [e']; exact g.geod_p s hs
    geod_q := fun s hs => by rw [e]; exact g.geod_q s hs }

/-- The straight line `t = 1 + 2 s`, `x = (1, s, 0)` has `J2 = 1`. It leaves `{u < 1}` at `s = 1/√3`:
`2 s = √(s² + 1)`. So there is a geodesic with angular momentum without an end point. -/
theorem cutCentre_line : (cutCentre 1 one_pos).CausalGeodesic 0 (1 / √3)
    (fun s => 1 + 2 * s - √(1 * s ^ 2 + 2 * 0 * s + 1)) (fun s => 1 + 2 * s + √(1 * s ^ 2 + 2 * 0 * s + 1))
    (fun s => 2 - (1 * s + 0) / √(1 * s ^ 2 + 2 * 0 * s + 1))
    (fun s => 2 + (1 * s + 0) / √(1 * s ^ 2 + 2 * 0 * s + 1)) 1 := by
  refine restrict one_pos (line (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (fun s _ => by nlinarith [sq_nonneg s]) (by norm_num)) (fun s hs => ?_)
  refine (min_le_left _ _).trans_lt ?_
  have h3 : (0 : ℝ) < √3 := by positivity
  have h1 : 3 * s ^ 2 < 1 := by
    have h4 : s * √3 < 1 := (lt_div_iff₀ h3).1 hs.2
    have h5 : 0 ≤ s * √3 := mul_nonneg hs.1.le h3.le
    have h6 : (s * √3) ^ 2 < 1 := by nlinarith
    rw [mul_pow, Real.sq_sqrt (by norm_num)] at h6
    linarith
  have h2 : 2 * s < √(1 * s ^ 2 + 2 * 0 * s + 1) := by
    refine Real.lt_sqrt_of_sq_lt ?_
    nlinarith
  show 1 + 2 * s - √(1 * s ^ 2 + 2 * 0 * s + 1) < 1
  linarith

theorem cutCentre_line_no_end : ¬ ∃ P Q : ℝ, (min P Q, max P Q) ∈ (cutCentre 1 one_pos).D ∧
    Tendsto (fun s : ℝ => 1 + 2 * s - √(1 * s ^ 2 + 2 * 0 * s + 1)) (𝓝[<] (1 / √3)) (𝓝 P) ∧
    Tendsto (fun s : ℝ => 1 + 2 * s + √(1 * s ^ 2 + 2 * 0 * s + 1)) (𝓝[<] (1 / √3)) (𝓝 Q) := by
  rintro ⟨P, Q, hPQ, hP, hQ⟩
  have h3 : (0 : ℝ) < √3 := by positivity
  have hv : √(1 * (1 / √3) ^ 2 + 2 * 0 * (1 / √3) + 1) = 2 * (1 / √3) := by
    rw [show (1 : ℝ) * (1 / √3) ^ 2 + 2 * 0 * (1 / √3) + 1 = (2 * (1 / √3)) ^ 2 by
      rw [mul_pow, div_pow, Real.sq_sqrt (by norm_num)]; norm_num]
    exact Real.sqrt_sq (by positivity)
  have c1 : Continuous (fun s : ℝ => 1 + 2 * s - √(1 * s ^ 2 + 2 * 0 * s + 1)) := by fun_prop
  have c2 : Continuous (fun s : ℝ => 1 + 2 * s + √(1 * s ^ 2 + 2 * 0 * s + 1)) := by fun_prop
  have e1 := tendsto_nhds_unique hP ((c1.tendsto (1 / √3)).mono_left nhdsWithin_le_nhds)
  have e2 := tendsto_nhds_unique hQ ((c2.tendsto (1 / √3)).mono_left nhdsWithin_le_nhds)
  rw [hv] at e1 e2
  have hQ1 : P = 1 := by rw [e1]; ring
  have hQ2 : 1 ≤ Q := by rw [e2]; have : 0 < 1 / √3 := by positivity
                         linarith
  have h4 : min P Q < 1 := hPQ.2
  rw [hQ1, min_eq_left hQ2] at h4
  exact lt_irrefl _ h4

end Cut

/-! ### The expanding universe and the big crunch -/

section Frw

open CauchyDev

/-- derivatives of `(3 s/2)^{2/3}`; the function is written as `y²` with `y = (3 s/2)^{1/3}` -/
lemma cube_root_deriv {s : ℝ} (hs : 0 < s) :
    HasDerivAt (fun s : ℝ => (3 * s / 2) ^ (1 / 3 : ℝ)) (1 / (2 * ((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2)) s := by
  have h0 : 0 < 3 * s / 2 := by positivity
  have h1 : HasDerivAt (fun s : ℝ => 3 * s / 2) (3 / 2) s :=
    (((hasDerivAt_id s).const_mul 3).div_const 2).congr_deriv (by ring)
  refine (h1.rpow_const (p := (1 / 3 : ℝ)) (Or.inl h0.ne')).congr_deriv ?_
  have h2 : (3 * s / 2) ^ (1 / 3 - 1 : ℝ) = 1 / ((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 := by
    rw [← Real.rpow_natCast ((3 * s / 2) ^ (1 / 3 : ℝ)) 2, ← Real.rpow_mul h0.le,
      eq_div_iff (Real.rpow_pos_of_pos h0 _).ne', ← Real.rpow_add h0,
      show (1 / 3 - 1 + 1 / 3 * ((2 : ℕ) : ℝ) : ℝ) = 0 by norm_num, Real.rpow_zero]
  rw [h2]
  have : ((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 ≠ 0 := (pow_pos (Real.rpow_pos_of_pos h0 _) 2).ne'
  field_simp

/-- a comoving observer of the expanding universe, `η = y²`, `y = (3 s/2)^{1/3}`, `s` the proper time -/
theorem cosm_observer {ρ0 a : ℝ} :
    cosmology.CausalGeodesic (2 / 3) a (fun s => ((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 - 1 - ρ0)
      (fun s => ((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 - 1 + ρ0) (fun s => 1 / (3 * s / 2) ^ (1 / 3 : ℝ))
      (fun s => 1 / (3 * s / 2) ^ (1 / 3 : ℝ)) 0 := by
  have hpos : ∀ s ∈ Ioo (2 / 3 : ℝ) a, 0 < (3 * s / 2) ^ (1 / 3 : ℝ) := fun s hs =>
    Real.rpow_pos_of_pos (by linarith [hs.1]) _
  have hge : ∀ s ∈ Ioo (2 / 3 : ℝ) a, 1 ≤ (3 * s / 2) ^ (1 / 3 : ℝ) := fun s hs =>
    Real.one_le_rpow (by linarith [hs.1]) (by norm_num)
  have dy : ∀ s ∈ Ioo (2 / 3 : ℝ) a, HasDerivAt (fun s : ℝ => ((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2)
      (1 / (3 * s / 2) ^ (1 / 3 : ℝ)) s := fun s hs => by
    refine ((cube_root_deriv (by linarith [hs.1])).pow 2).congr_deriv ?_
    have := (hpos s hs).ne'
    field_simp
    norm_num
  have dd : ∀ s ∈ Ioo (2 / 3 : ℝ) a, HasDerivAt (fun s : ℝ => 1 / (3 * s / 2) ^ (1 / 3 : ℝ))
      (-(1 / 2 * (1 / (3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2) / ((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2) s := fun s hs => by
    refine ((hasDerivAt_const s (1 : ℝ)).div (cube_root_deriv (by linarith [hs.1])) (hpos s hs).ne').congr_deriv ?_
    have := (hpos s hs).ne'
    field_simp
    ring
  have hOm : ∀ s, glue cosmology.Om cosmology.Om (((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 - 1 - ρ0)
      (((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 - 1 + ρ0) = ((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 := fun s => by
    unfold glue
    split_ifs
    · show 1 + (_ + _) / 2 = _; ring
    · show 1 + (_ + _) / 2 = _; ring
  have hOu : ∀ x y : ℝ, glue cosmology.Omu cosmology.Omv x y = 1 / 2 := fun x y => by
    unfold glue; split_ifs <;> rfl
  have hOv : ∀ x y : ℝ, glue cosmology.Omv cosmology.Omu x y = 1 / 2 := fun x y => by
    unfold glue; split_ifs <;> rfl
  exact {
    J2_nonneg := le_rfl
    mem := fun s hs => by
      refine ⟨?_, min_le_max⟩
      show 0 ≤ min _ _ + max _ _
      rw [min_add_max]
      nlinarith [hge s hs]
    deriv_p := fun s hs => ((dy s hs).sub_const 1).sub_const ρ0
    deriv_q := fun s hs => ((dy s hs).sub_const 1).add_const ρ0
    future := fun s hs => by
      have := one_div_pos.2 (hpos s hs)
      exact ⟨this.le, this.le, by linarith⟩
    causal := fun s hs => by
      rw [hOm]
      have := (one_div_pos.2 (hpos s hs)).le
      positivity
    geod_p := fun s hs => (dd s hs).congr_deriv (by rw [hOm, hOu]; simp)
    geod_q := fun s hs => (dd s hs).congr_deriv (by rw [hOm, hOv]; simp) }

/-- the parameter in `cosm_observer` is proper time -/
theorem cosm_proper {ρ0 s : ℝ} (hs : 0 < s) :
    glue cosmology.Om cosmology.Om (((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 - 1 - ρ0)
      (((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 - 1 + ρ0) *
        (1 / (3 * s / 2) ^ (1 / 3 : ℝ) * (1 / (3 * s / 2) ^ (1 / 3 : ℝ))) = 1 := by
  have h := (Real.rpow_pos_of_pos (by positivity : 0 < 3 * s / 2) (1 / 3 : ℝ)).ne'
  have hOm : glue cosmology.Om cosmology.Om (((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 - 1 - ρ0)
      (((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 - 1 + ρ0) = ((3 * s / 2) ^ (1 / 3 : ℝ)) ^ 2 := by
    unfold glue
    split_ifs
    · show 1 + (_ + _) / 2 = _; ring
    · show 1 + (_ + _) / 2 = _; ring
  rw [hOm]
  field_simp

/-- the null geodesic `q = c` of the expanding universe; it runs through the centre at `s = (1 + c)²` -/
theorem cosm_null {c a : ℝ} (hc : 0 ≤ c) :
    cosmology.CausalGeodesic 1 a (fun s => 2 * √s - 2 - c) (fun _ => c) (fun s => 1 / √s) (fun _ => 0) 0 := by
  have hpos : ∀ s ∈ Ioo (1 : ℝ) a, 0 < √s := fun s hs => Real.sqrt_pos.2 (by linarith [hs.1])
  have hge : ∀ s ∈ Ioo (1 : ℝ) a, 1 ≤ √s := fun s hs => Real.one_le_sqrt.2 hs.1.le
  have dr : ∀ s ∈ Ioo (1 : ℝ) a, HasDerivAt (fun s => √s) (1 / (2 * √s)) s := fun s hs =>
    Real.hasDerivAt_sqrt (by linarith [hs.1])
  have hOm : ∀ s, glue cosmology.Om cosmology.Om (2 * √s - 2 - c) c = √s := fun s => by
    unfold glue
    split_ifs
    · show 1 + (_ + _) / 2 = _; ring
    · show 1 + (_ + _) / 2 = _; ring
  have hOu : ∀ x y : ℝ, glue cosmology.Omu cosmology.Omv x y = 1 / 2 := fun x y => by
    unfold glue; split_ifs <;> rfl
  have hOv : ∀ x y : ℝ, glue cosmology.Omv cosmology.Omu x y = 1 / 2 := fun x y => by
    unfold glue; split_ifs <;> rfl
  have _ := hc
  exact {
    J2_nonneg := le_rfl
    mem := fun s hs => by
      refine ⟨?_, min_le_max⟩
      show 0 ≤ min _ _ + max _ _
      rw [min_add_max]
      linarith [hge s hs]
    deriv_p := fun s hs => ((((dr s hs).const_mul 2).sub_const 2).sub_const c).congr_deriv (by
      have := (hpos s hs).ne'
      field_simp)
    deriv_q := fun s _ => hasDerivAt_const s c
    future := fun s hs => by
      have := one_div_pos.2 (hpos s hs)
      exact ⟨this.le, le_rfl, by linarith⟩
    causal := fun s _ => by rw [mul_zero, mul_zero]
    geod_p := fun s hs => by
      refine ((hasDerivAt_const s (1 : ℝ)).div (dr s hs) (hpos s hs).ne').congr_deriv ?_
      rw [hOm, hOu]
      have := (hpos s hs).ne'
      simp only [mul_zero, zero_mul, zero_div, add_zero]
      field_simp
      ring
    geod_q := fun s _ => (hasDerivAt_const s (0 : ℝ)).congr_deriv (by rw [hOv]; simp) }

open CauchyCheck in
/-- the null geodesic `q = 1/2` of the big crunch; it runs through the centre at `s = 3/4` -/
theorem crunch_null : crunch.CausalGeodesic 0 1 (fun s => 2 - 2 * √(1 - s) - 1 / 2) (fun _ => 1 / 2)
    (fun s => 1 / √(1 - s)) (fun _ => 0) 0 := by
  have hpos : ∀ s ∈ Ioo (0 : ℝ) 1, 0 < √(1 - s) := fun s hs => Real.sqrt_pos.2 (by linarith [hs.2])
  have hle : ∀ s ∈ Ioo (0 : ℝ) 1, √(1 - s) ≤ 1 := fun s hs =>
    Real.sqrt_le_one.2 (by linarith [hs.1])
  have dr : ∀ s ∈ Ioo (0 : ℝ) 1, HasDerivAt (fun s => √(1 - s)) (-1 / (2 * √(1 - s))) s := fun s hs =>
    ((hasDerivAt_id s).const_sub 1).sqrt (by show (1 : ℝ) - s ≠ 0; linarith [hs.2])
  have hOm : ∀ s, glue crunch.Om crunch.Om (2 - 2 * √(1 - s) - 1 / 2) (1 / 2) = √(1 - s) := fun s => by
    unfold glue
    split_ifs
    · show 1 - (_ + _) / 2 = _; ring
    · show 1 - (_ + _) / 2 = _; ring
  have hOu : ∀ x y : ℝ, glue crunch.Omu crunch.Omv x y = -(1 / 2) := fun x y => by
    unfold glue; split_ifs <;> rfl
  have hOv : ∀ x y : ℝ, glue crunch.Omv crunch.Omu x y = -(1 / 2) := fun x y => by
    unfold glue; split_ifs <;> rfl
  exact {
    J2_nonneg := le_rfl
    mem := fun s hs => by
      refine ⟨⟨?_, min_le_max⟩, ?_⟩
      · show 0 ≤ min _ _ + max _ _
        rw [min_add_max]
        linarith [hle s hs]
      · show min _ _ + max _ _ < 2
        rw [min_add_max]
        linarith [hpos s hs]
    deriv_p := fun s hs => ((((dr s hs).const_mul 2).const_sub 2).sub_const (1 / 2)).congr_deriv (by
      have := (hpos s hs).ne'
      field_simp)
    deriv_q := fun s _ => hasDerivAt_const s _
    future := fun s hs => by
      have := one_div_pos.2 (hpos s hs)
      exact ⟨this.le, le_rfl, by linarith⟩
    causal := fun s _ => by rw [mul_zero, mul_zero]
    geod_p := fun s hs => by
      refine ((hasDerivAt_const s (1 : ℝ)).div (dr s hs) (hpos s hs).ne').congr_deriv ?_
      rw [hOm, hOu]
      have := (hpos s hs).ne'
      simp only [mul_zero, zero_mul, zero_div, add_zero]
      field_simp
      ring
    geod_q := fun s _ => (hasDerivAt_const s (0 : ℝ)).congr_deriv (by rw [hOv]; simp) }

open CauchyCheck in
theorem crunch_not : ¬ crunch.CausallyComplete := by
  intro h
  obtain ⟨P, Q, hPQ, hP, hQ⟩ := h 0 1 _ _ _ _ 0 one_pos crunch_null
  have c1 : Continuous (fun s : ℝ => 2 - 2 * √(1 - s) - 1 / 2) := by fun_prop
  have e1 := tendsto_nhds_unique hP ((c1.tendsto 1).mono_left nhdsWithin_le_nhds)
  have e2 : Q = 1 / 2 := tendsto_nhds_unique hQ tendsto_const_nhds
  rw [sub_self, Real.sqrt_zero] at e1
  have h1 : min P Q + max P Q < 2 := hPQ.2
  rw [min_add_max, e1, e2] at h1
  norm_num at h1

end Frw

end CauchyGeodesicCheck

end ScalarCollapse
