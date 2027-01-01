import ScalarCollapse.CauchyFallOff
import ScalarCollapse.CauchyCritCheckFlat

/-!
# Checks of the condition `CauchyDev.FallOff`

Flat space satisfies it with the constant `0`, for every order; the condition for one order implies the condition for every
smaller one; the first main theorem applies to flat space.

Written by the referee of `reviews/review56_fall_off.md`: for `s0 ≤ 0` no solution satisfies the condition
(`fallOff_false_of_nonpos`); the momentum constraint on `Σ`, and the bound for the radial part of the second fundamental form
that follows from it (`momentum`, `radial_part`); how the bounds for `r` follow from those for `h = r²/s² - 1`, the deviation
of the metric of `Σ` from the flat one (`metric_alg`).
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyFallOffCheck

open CauchyCritCheckFlat

/-- Flat space satisfies the usual fall-off of every order, with the constant `0`. -/
theorem flat_fallOff (ω : ℝ) : flat.FallOff ω 0 1 := by
  intro s hs
  have hs0 : s ≠ 0 := by linarith
  have e1 : (fun t : ℝ => flat.r (-t) t) = fun t => t := by
    funext t; simp [flat, flatOn]
  have e2 : (fun t : ℝ => flat.nu (-t) t + flat.lam (-t) t) = fun _ => 0 := by
    funext t; simp [flat, flatOn]
  have e3 : (fun t : ℝ => flat.φ (-t) t) = fun _ => 0 := by
    funext t; simp [flat, flatOn]
  have e4 : (fun t : ℝ => flat.φu (-t) t + flat.φv (-t) t) = fun _ => 0 := by
    funext t; simp [flat, flatOn]
  have e5 : deriv (fun t : ℝ => t) = fun _ => 1 := by
    funext t; exact deriv_id t
  have e6 : deriv (fun _ : ℝ => (0 : ℝ)) = fun _ => 0 := by
    funext t; exact deriv_const t 0
  rw [e1, e2, e3, e4, e5, e6]
  have e7 : flat.r (-s) s / s = 1 := by
    have h : flat.r (-s) s = s := congrFun e1 s
    rw [h, div_self hs0]
  have e8 : flat.nu (-s) s + flat.lam (-s) s = 0 := congrFun e2 s
  have e9 : flat.φ (-s) s = 0 := congrFun e3 s
  have e10 : flat.φu (-s) s + flat.φv (-s) s = 0 := congrFun e4 s
  rw [e7, e8, e9, e10]
  simp

/-- Fall-off of order `ω` implies fall-off of every smaller order. -/
theorem fallOff_mono (S : CauchyDev) {ω ω' K K' s0 s0' : ℝ} (hω : ω' ≤ ω) (hK : K ≤ K') (hK' : 0 ≤ K')
    (h1 : 1 ≤ s0') (hs : s0 ≤ s0') (h : S.FallOff ω K s0) : S.FallOff ω' K' s0' := by
  intro s hs'
  have h2 : 1 ≤ s := h1.trans hs'
  have key : ∀ {x e e' : ℝ}, e ≤ e' → x ≤ K * s ^ e → x ≤ K' * s ^ e' := fun he hx =>
    hx.trans (mul_le_mul hK (Real.rpow_le_rpow_of_exponent_le h2 he) (Real.rpow_nonneg (by linarith) _) hK')
  obtain ⟨a0, a1, a2, a3, a4, a5, a6, a7, a8, a9⟩ := h s (hs.trans hs')
  exact ⟨key (by linarith) a0, key (by linarith) a1, key (by linarith) a2, key (by linarith) a3,
    key (by linarith) a4, key (by linarith) a5, key (by linarith) a6, key (by linarith) a7,
    key (by linarith) a8, key (by linarith) a9⟩

/-- The first main theorem applied to flat space. -/
example : ∀ (T : C1Solution) (h : ℝ → ℝ), flat.IsPart T h → ¬ T.BlowsUpAtInfinity := fun T h hT =>
  ((flat.no_blow_up_at_infinity flat_complete (ω := 1) (by norm_num) (flat_fallOff 1)).2.2 T h hT).1

/-! ### tests from review 56 -/

/-- For `s0 ≤ 0` the condition `FallOff` cannot hold: at `s = 0` it says `1 ≤ 0`. -/
theorem fallOff_false_of_nonpos (S : CauchyDev) {ω K s0 : ℝ} (hω : 0 < ω) (hs : s0 ≤ 0) : ¬ S.FallOff ω K s0 := by
  intro h
  have h1 := (h 0 hs).1
  rw [div_zero, Real.zero_rpow (by linarith : -ω ≠ 0)] at h1
  norm_num at h1

/-- The momentum constraint on `Σ`, from the equations of `CauchyDev`: `(n r)' = k r' - r φ' n(φ)`, where
`k = ½ n(Ω²)` is the radial part of the second fundamental form (`Ω = 1` on `Σ`). -/
theorem momentum (S : CauchyDev) {s : ℝ} (hs : 0 < s) :
    deriv (fun t => S.nu (-t) t + S.lam (-t) t) s =
      (S.Omu (-s) s + S.Omv (-s) s) / 2 * deriv (fun t => S.r (-t) t) s -
        S.r (-s) s * deriv (fun t => S.φ (-t) t) s * (S.φu (-s) s + S.φv (-s) s) := by
  have hD := S.D_init s hs.le
  have e1 := S.eq_uu _ _ hD
  have e2 := S.eq_vv _ _ hD
  rw [S.Om_init s hs.le] at e1 e2
  have dO := S.along S.Om_C1 hs
  have dO' : HasDerivAt (fun t => S.Om (-t) t) 0 s := by
    refine (hasDerivAt_const s (1 : ℝ)).congr_of_eventuallyEq ?_
    filter_upwards [lt_mem_nhds hs] with t ht
    exact S.Om_init t ht.le
  have h0 : S.Omv (-s) s - S.Omu (-s) s = 0 := dO.unique dO'
  have h1 : S.Omv (-s) s = S.Omu (-s) s := by linarith
  have dN : deriv (fun t => S.nu (-t) t + S.lam (-t) t) s =
      (S.ruv (-s) s - S.nuu (-s) s) + (S.lamv (-s) s - S.ruv (-s) s) :=
    ((S.along S.nu_C1 hs).add (S.along S.lam_C1 hs)).deriv
  rw [dN, (S.along S.r_C1 hs).deriv, (S.along S.φ_C1 hs).deriv, h1]
  rw [h1] at e2
  linear_combination e2 - e1

/-- So `FallOff` bounds the radial part, too: `|k| ≤ 2(K + 2K²) s^{-ω-1}` where `K s^{-ω} ≤ 1/2` and `s ≥ 1`, `ω > 0`. -/
theorem radial_part (S : CauchyDev) {ω K s0 s : ℝ} (hω : 0 < ω) (hK : 0 ≤ K) (h : S.FallOff ω K s0) (hs : s0 ≤ s)
    (h1 : 1 ≤ s) (hsm : K * s ^ (-ω) ≤ 1 / 2) :
    |(S.Omu (-s) s + S.Omv (-s) s) / 2| ≤ 2 * (K + 2 * K ^ 2) * s ^ (-ω - 1) := by
  have hs0 : 0 < s := by linarith
  obtain ⟨a0, a1, -, -, -, a5, a6, a7, -, -⟩ := h s hs
  have hm := momentum S hs0
  obtain ⟨k, hk⟩ : ∃ k, k = (S.Omu (-s) s + S.Omv (-s) s) / 2 := ⟨_, rfl⟩
  rw [← hk] at hm ⊢
  obtain ⟨R', hR'⟩ : ∃ x, x = deriv (fun t => S.r (-t) t) s := ⟨_, rfl⟩
  obtain ⟨f', hf'⟩ : ∃ x, x = deriv (fun t => S.φ (-t) t) s := ⟨_, rfl⟩
  obtain ⟨N', hN'⟩ : ∃ x, x = deriv (fun t => S.nu (-t) t + S.lam (-t) t) s := ⟨_, rfl⟩
  obtain ⟨p, hp⟩ : ∃ x, x = S.φu (-s) s + S.φv (-s) s := ⟨_, rfl⟩
  obtain ⟨r, hr⟩ : ∃ x, x = S.r (-s) s := ⟨_, rfl⟩
  rw [← hR', ← hf', ← hN', ← hp, ← hr] at hm
  rw [← hr] at a0
  rw [← hR'] at a1
  rw [← hN'] at a5
  rw [← hf'] at a6
  rw [← hp] at a7
  obtain ⟨q, hq⟩ : ∃ x, x = s ^ (-ω - 1) := ⟨_, rfl⟩
  have hq0 : 0 < q := by rw [hq]; exact Real.rpow_pos_of_pos hs0 _
  have hsq : s * q = s ^ (-ω) := by
    rw [hq, Real.rpow_sub_one hs0.ne']; field_simp
  rw [← hq] at a5 a6 a7 ⊢
  have b1 := (abs_le.1 (a1.trans hsm)).1
  have b0 := (abs_le.1 (a0.trans hsm)).2
  have hr2 : r ≤ 3 / 2 * s := by
    have : r / s ≤ 3 / 2 := by linarith
    rwa [div_le_iff₀ hs0] at this
  have hr0 : 0 ≤ r := by rw [hr]; exact (S.r_pos _ _ (S.D_init s hs0.le) (by linarith)).le
  have e : k * R' = N' + r * f' * p := by linarith
  have hR0 : 1 / 2 ≤ R' := by linarith
  have h3 : |k| * (1 / 2) ≤ |k * R'| := by
    rw [abs_mul, abs_of_pos (by linarith : 0 < R')]
    exact mul_le_mul_of_nonneg_left hR0 (abs_nonneg _)
  have hKq : 0 ≤ K * q := mul_nonneg hK hq0.le
  have h4 : |r * f' * p| ≤ 3 / 2 * K * (K * q) := by
    rw [abs_mul, abs_mul, abs_of_nonneg hr0]
    have c1 : r * |f'| ≤ 3 / 2 * s * (K * q) := mul_le_mul hr2 a6 (abs_nonneg _) (by linarith)
    have c2 : 3 / 2 * s * (K * q) ≤ 3 / 4 := by
      have : s * (K * q) ≤ 1 / 2 := by rw [show s * (K * q) = K * (s * q) by ring, hsq]; exact hsm
      linarith
    have c3 : K * (s * q) ≤ K := by
      have : s ^ (-ω) ≤ 1 := Real.rpow_le_one_of_one_le_of_nonpos h1 (by linarith)
      rw [hsq]; nlinarith
    have c4 : r * |f'| ≤ 3 / 2 * K := by nlinarith
    have c5 : r * |f'| * |p| ≤ r * |f'| * (K * q) := mul_le_mul_of_nonneg_left a7 (mul_nonneg hr0 (abs_nonneg _))
    have c6 : r * |f'| * (K * q) ≤ 3 / 2 * K * (K * q) := mul_le_mul_of_nonneg_right c4 hKq
    exact c5.trans c6
  have h5 := abs_add_le N' (r * f' * p)
  rw [← e] at h5
  have h6 : 0 ≤ K * (K * q) := mul_nonneg hK hKq
  have h7 : 2 * (K + 2 * K ^ 2) * q = 2 * (K * q) + 4 * (K * (K * q)) := by ring
  rw [h7]
  linarith

/-- one point: `r = s √(1+h)`; from `r² = s² (1 + h)` and its first two derivatives -/
lemma metric_alg {s x r r' r'' h h' h'' : ℝ} (hs : 0 < s) (hx0 : 0 ≤ x) (hx : x ≤ 1 / 4) (hr : 0 < r)
    (e0 : r ^ 2 = s ^ 2 * (1 + h)) (e1 : 2 * r * r' = 2 * s * (1 + h) + s ^ 2 * h')
    (e2 : 2 * r' ^ 2 + 2 * r * r'' = 2 * (1 + h) + 4 * s * h' + s ^ 2 * h'')
    (b0 : |h| ≤ x) (b1 : s * |h'| ≤ x) (b2 : s ^ 2 * |h''| ≤ x) :
    |r / s - 1| ≤ x ∧ |r' - 1| ≤ 3 * x ∧ s * |r''| ≤ 30 * x := by
  obtain ⟨y, hy⟩ : ∃ y, y = r / s := ⟨_, rfl⟩
  have hry : r = s * y := by rw [hy]; field_simp
  have hy0 : 0 < y := by rw [hy]; positivity
  have ey : y ^ 2 = 1 + h := by
    have : s ^ 2 * y ^ 2 = s ^ 2 * (1 + h) := by rw [← e0, hry]; ring
    exact mul_left_cancel₀ (by positivity) this
  obtain ⟨k1, k2⟩ := abs_le.1 b0
  have y1 : y - 1 ≤ x := by nlinarith
  have y2 : -x ≤ y - 1 := by nlinarith
  have c0 : |y - 1| ≤ x := abs_le.2 ⟨y2, y1⟩
  have b1' : |s * h'| ≤ x := by rw [abs_mul, abs_of_pos hs]; exact b1
  have b2' : |s ^ 2 * h''| ≤ x := by rw [abs_mul, abs_of_pos (by positivity : 0 < s ^ 2)]; exact b2
  obtain ⟨m1, m2⟩ := abs_le.1 b1'
  obtain ⟨n1, n2⟩ := abs_le.1 b2'
  -- `2 y r' = 2 (1+h) + s h'`
  have f1 : 2 * y * r' = 2 * y ^ 2 + s * h' := by
    have : s * (2 * y * r') = s * (2 * y ^ 2 + s * h') := by
      rw [ey, show s * (2 * y * r') = 2 * (s * y) * r' by ring, ← hry, e1]; ring
    exact mul_left_cancel₀ hs.ne' this
  have hyl : 3 / 4 ≤ y := by linarith
  have hyu : y ≤ 5 / 4 := by linarith
  have g1 : 2 * y * (r' - y) = s * h' := by linarith [f1, show 2 * y * (r' - y) = 2 * y * r' - 2 * y ^ 2 by ring]
  have g2 : r' - y ≤ x := by
    by_contra hc
    have hc' := not_le.1 hc
    nlinarith
  have g3 : -x ≤ r' - y := by
    by_contra hc
    have hc' := not_le.1 hc
    nlinarith
  have c1 : |r' - 1| ≤ 3 * x := abs_le.2 ⟨by linarith, by linarith⟩
  refine ⟨by rw [← hy]; exact c0, c1, ?_⟩
  obtain ⟨p1, p2⟩ := abs_le.1 c1
  -- `2 y (s r'') = 2 (1+h) + 4 s h' + s² h'' - 2 r'²`
  have f2 : 2 * y * (s * r'') = 2 * (1 + h) + 4 * (s * h') + s ^ 2 * h'' - 2 * r' ^ 2 := by
    have : 2 * r * r'' = 2 * y * (s * r'') := by rw [hry]; ring
    linarith [e2]
  have rs : r' ^ 2 - 1 ≤ 9 * x := by nlinarith
  have rs' : -(6 * x) ≤ r' ^ 2 - 1 := by nlinarith
  have z1 : s * r'' ≤ 30 * x := by
    by_contra hc
    have hc' := not_le.1 hc
    nlinarith
  have z2 : -(30 * x) ≤ s * r'' := by
    by_contra hc
    have hc' := not_le.1 hc
    nlinarith
  have : s * |r''| = |s * r''| := by rw [abs_mul, abs_of_pos hs]
  rw [this]
  exact abs_le.2 ⟨z2, z1⟩

end ScalarCollapse.CauchyFallOffCheck
