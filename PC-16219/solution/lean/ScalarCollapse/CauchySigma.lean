import ScalarCollapse.CauchyBasic

/-!
# Bounds on `Σ` (Lemma 10, Step 0)

The mass is bounded on `Σ`, because `dm/ds = O(s^{-2ω})` with `2ω > 1`; and `∂_v α` differs from
the derivative of `α` along `Σ` by `∂_u α = O(s^{-1-ω})`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchySigma

/-- `r > 0` on `Σ` for `s > 0` -/
lemma r_pos (S : CauchyDev) {s : ℝ} (hs : 0 < s) : 0 < S.r (-s) s :=
  S.r_pos _ _ (S.D_init s hs.le) (by linarith)

/-- `r ∂_v φ = λ (α - φ)` -/
lemma rφv_eq (S : CauchyDev) {u v : ℝ} (hl : S.lam u v ≠ 0) :
    S.r u v * S.φv u v = S.lam u v * (S.al u v - S.φ u v) := by
  unfold CauchyDev.al
  field_simp
  ring

/-- `r ∂_u φ = ν (β - φ)` -/
lemma rφu_eq (S : CauchyDev) {u v : ℝ} (hn : S.nu u v ≠ 0) :
    S.r u v * S.φu u v = S.nu u v * (S.be u v - S.φ u v) := by
  unfold CauchyDev.be
  field_simp
  ring

/-- `1 - 2m/r = 4 λ (-ν)` on `Σ`, as `Ω = 1` there -/
lemma f_sigma (S : CauchyDev) {s : ℝ} (hs : 0 < s) :
    1 - 2 * S.m (-s) s / S.r (-s) s = 4 * S.lam (-s) s * (-S.nu (-s) s) := by
  rw [S.f_eq (r_pos S hs).ne', S.Om_init s hs.le]
  ring

/-- `|x| ≤ K s^{-ω}` from `s^ω |x| ≤ K` -/
lemma decay_of_mul {s ω K x : ℝ} (hs : 0 < s) (h : s ^ ω * |x| ≤ K) : |x| ≤ K * s ^ (-ω) := by
  have h1 : 0 < s ^ ω := Real.rpow_pos_of_pos hs ω
  rw [Real.rpow_neg hs.le, ← div_eq_mul_inv, le_div_iff₀ h1]
  linarith

/-- The derivative of the mass along `Σ`. -/
lemma mass_deriv (S : CauchyDev) (hD : S.D = E) {s : ℝ} (hs : 0 < s)
    (hl : S.lam (-s) s ≠ 0) (hn : S.nu (-s) s ≠ 0) :
    HasDerivAt (fun t => S.m (-t) t)
      (2 * S.lam (-s) s * (-S.nu (-s) s) * (S.lam (-s) s * (S.al (-s) s - S.φ (-s) s) ^ 2 +
        (-S.nu (-s) s) * (S.be (-s) s - S.φ (-s) s) ^ 2)) s := by
  have hm := S.m_C1E
  rw [hD] at hm
  refine (hm.along hs).congr_deriv ?_
  simp only [S.Om_init s hs.le, div_one]
  have h1 := rφv_eq S hl
  have h2 := rφu_eq S hn
  have e : -(2 * S.r (-s) s ^ 2 * S.nu (-s) s * S.φv (-s) s ^ 2) -
      -(2 * S.r (-s) s ^ 2 * S.lam (-s) s * S.φu (-s) s ^ 2) =
      -(2 * S.nu (-s) s * (S.r (-s) s * S.φv (-s) s) ^ 2) +
      2 * S.lam (-s) s * (S.r (-s) s * S.φu (-s) s) ^ 2 := by ring
  rw [e, h1, h2]
  ring

/-- The algebra for the bound on `dm/ds`. -/
lemma alg_mass {K l n θ ζ T : ℝ} (hK : 0 ≤ K) (hl0 : 0 ≤ l) (hl : l ≤ K) (hn0 : 0 ≤ n)
    (hn : n ≤ K) (hθ : |θ| ≤ 2 * K * T) (hζ : |ζ| ≤ 2 * K * T) :
    2 * l * n * (l * θ ^ 2 + n * ζ ^ 2) ≤ 16 * K ^ 5 * T ^ 2 := by
  have h1 : θ ^ 2 ≤ (2 * K * T) ^ 2 := sq_le_sq' (abs_le.1 hθ).1 (abs_le.1 hθ).2
  have h2 : ζ ^ 2 ≤ (2 * K * T) ^ 2 := sq_le_sq' (abs_le.1 hζ).1 (abs_le.1 hζ).2
  have h3 : l * n ≤ K * K := mul_le_mul hl hn hn0 hK
  have h4 : l * θ ^ 2 ≤ K * (2 * K * T) ^ 2 := mul_le_mul hl h1 (sq_nonneg _) hK
  have h5 : n * ζ ^ 2 ≤ K * (2 * K * T) ^ 2 := mul_le_mul hn h2 (sq_nonneg _) hK
  have h6 : 0 ≤ l * θ ^ 2 + n * ζ ^ 2 :=
    add_nonneg (mul_nonneg hl0 (sq_nonneg _)) (mul_nonneg hn0 (sq_nonneg _))
  have h7 : (l * n) * (l * θ ^ 2 + n * ζ ^ 2) ≤
      (K * K) * (K * (2 * K * T) ^ 2 + K * (2 * K * T) ^ 2) :=
    mul_le_mul h3 (add_le_add h4 h5) h6 (mul_nonneg hK hK)
  calc 2 * l * n * (l * θ ^ 2 + n * ζ ^ 2) = 2 * ((l * n) * (l * θ ^ 2 + n * ζ ^ 2)) := by ring
    _ ≤ 2 * ((K * K) * (K * (2 * K * T) ^ 2 + K * (2 * K * T) ^ 2)) := by linarith
    _ = 16 * K ^ 5 * T ^ 2 := by ring

/-- The mass is bounded on `Σ`. -/
lemma mass_bound (S : CauchyDev) (hD : S.D = E) {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K)
    (hs0 : 1 ≤ s0)
    (h1 : ∀ s, s0 ≤ s → 1 / K ≤ S.lam (-s) s) (h2 : ∀ s, s0 ≤ s → S.lam (-s) s ≤ K)
    (h3 : ∀ s, s0 ≤ s → 1 / K ≤ -S.nu (-s) s) (h4 : ∀ s, s0 ≤ s → -S.nu (-s) s ≤ K)
    (h5 : ∀ s, s0 ≤ s → |S.φ (-s) s| ≤ K * s ^ (-ω))
    (h6 : ∀ s, s0 ≤ s → |S.al (-s) s| ≤ K * s ^ (-ω))
    (h7 : ∀ s, s0 ≤ s → |S.be (-s) s| ≤ K * s ^ (-ω)) :
    ∀ s, s0 ≤ s → S.m (-s) s ≤ |S.m (-s0) s0| + 16 * K ^ 5 / (2 * ω - 1) := by
  intro s hs
  have hK0 : 0 < K := by linarith
  have hKi : 0 < 1 / K := by positivity
  have hω' : 0 < 2 * ω - 1 := by linarith
  obtain ⟨c, hc⟩ : ∃ c, c = 16 * K ^ 5 / (2 * ω - 1) := ⟨_, rfl⟩
  have hc0 : 0 ≤ c := by rw [hc]; positivity
  have hcω : c * (2 * ω - 1) = 16 * K ^ 5 := by rw [hc]; field_simp
  -- the derivative of `m(-t,t) + c t^{1-2ω}`
  have hd : ∀ t, s0 ≤ t → HasDerivAt (fun t => S.m (-t) t + c * t ^ (1 - 2 * ω))
      (2 * S.lam (-t) t * (-S.nu (-t) t) * (S.lam (-t) t * (S.al (-t) t - S.φ (-t) t) ^ 2 +
        (-S.nu (-t) t) * (S.be (-t) t - S.φ (-t) t) ^ 2) +
        c * ((1 - 2 * ω) * t ^ (1 - 2 * ω - 1))) t := by
    intro t ht
    have ht0 : 0 < t := by linarith
    have hl := h1 t ht
    have hn := h3 t ht
    exact (mass_deriv S hD ht0 (by linarith : 0 < S.lam (-t) t).ne'
      (by linarith : S.nu (-t) t < 0).ne).add
      ((Real.hasDerivAt_rpow_const (Or.inl ht0.ne')).const_mul c)
  have hmono := le_of_deriv_nonpos (F := fun t => S.m (-t) t + c * t ^ (1 - 2 * ω)) hs
    (fun t ht => (hd t ht.1).continuousAt.continuousWithinAt) (fun t ht => hd t ht.1.le)
    (fun t ht => by
      have ht1 : s0 ≤ t := ht.1.le
      have ht0 : 0 < t := by linarith
      have hφ := h5 t ht1
      have hθ : |S.al (-t) t - S.φ (-t) t| ≤ 2 * K * t ^ (-ω) := by
        have := abs_sub (S.al (-t) t) (S.φ (-t) t)
        linarith [h6 t ht1]
      have hζ : |S.be (-t) t - S.φ (-t) t| ≤ 2 * K * t ^ (-ω) := by
        have := abs_sub (S.be (-t) t) (S.φ (-t) t)
        linarith [h7 t ht1]
      have hb := alg_mass hK0.le (hKi.le.trans (h1 t ht1)) (h2 t ht1) (hKi.le.trans (h3 t ht1))
        (h4 t ht1) hθ hζ
      have e1 : (t ^ (-ω)) ^ 2 = t ^ (1 - 2 * ω - 1) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul ht0.le]
        congr 1
        push_cast
        ring
      have e2 : c * ((1 - 2 * ω) * t ^ (1 - 2 * ω - 1)) = -(16 * K ^ 5 * t ^ (1 - 2 * ω - 1)) := by
        rw [← hcω]
        ring
      rw [e1] at hb
      rw [e2]
      linarith)
  have e3 : 0 ≤ c * s ^ (1 - 2 * ω) := mul_nonneg hc0 (Real.rpow_nonneg (by linarith) _)
  have e4 : c * s0 ^ (1 - 2 * ω) ≤ c * 1 :=
    mul_le_mul_of_nonneg_left (Real.rpow_le_one_of_one_le_of_nonpos hs0 (by linarith)) hc0
  have e5 := le_abs_self (S.m (-s0) s0)
  rw [← hc]
  linarith

/-- `r ≥ c s` on `Σ`. -/
lemma r_lower (S : CauchyDev) (hD : S.D = E) {K s0 : ℝ} (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (h1 : ∀ s, s0 ≤ s → 1 / K ≤ S.lam (-s) s) (h3 : ∀ s, s0 ≤ s → 1 / K ≤ -S.nu (-s) s) :
    ∃ c, 0 < c ∧ ∀ s, s0 ≤ s → c * s ≤ S.r (-s) s := by
  have hK0 : 0 < K := by linarith
  have hs00 : 0 < s0 := by linarith
  have hr0 := r_pos S hs00
  obtain ⟨c, hc⟩ : ∃ c, c = min (S.r (-s0) s0 / s0) (1 / K) := ⟨_, rfl⟩
  have hc0 : 0 < c := by
    rw [hc]
    exact lt_min (div_pos hr0 hs00) (by positivity)
  have hc1 : c * s0 ≤ S.r (-s0) s0 := by
    have : c ≤ S.r (-s0) s0 / s0 := by rw [hc]; exact min_le_left _ _
    rwa [le_div_iff₀ hs00] at this
  have hc2 : c ≤ 1 / K := by rw [hc]; exact min_le_right _ _
  have hKi : 0 < 1 / K := by positivity
  refine ⟨c, hc0, fun s hs => ?_⟩
  have hr := S.r_C1
  rw [hD] at hr
  have hd : ∀ t, s0 ≤ t → HasDerivAt (fun t => S.r (-t) t - c * t)
      (S.lam (-t) t - S.nu (-t) t - c * 1) t := fun t ht =>
    (hr.along (by linarith)).sub ((hasDerivAt_id t).const_mul c)
  have hmono := le_of_deriv_nonneg (F := fun t => S.r (-t) t - c * t) hs
    (fun t ht => (hd t ht.1).continuousAt.continuousWithinAt) (fun t ht => hd t ht.1.le)
    (fun t ht => by linarith [h1 t ht.1.le, h3 t ht.1.le])
  linarith

/-- The bound for `∂_v α / λ` on `Σ`. -/
lemma al_v_bound (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {ω K c s : ℝ} (hK : 1 ≤ K) (hs : 1 ≤ s) (hc : 0 < c) (hr : c * s ≤ S.r (-s) s)
    (h1 : 1 / K ≤ S.lam (-s) s) (h2 : S.lam (-s) s ≤ K)
    (h3 : 1 / K ≤ -S.nu (-s) s) (h4 : -S.nu (-s) s ≤ K)
    (h5 : |S.φ (-s) s| ≤ K * s ^ (-ω)) (h6 : |S.al (-s) s| ≤ K * s ^ (-ω))
    (h8 : |deriv (fun t => S.al (-t) t) s| ≤ K * s ^ (-(ω + 1))) :
    |S.al_v (-s) s / S.lam (-s) s| ≤
      K * (K + 2 * K * (1 + K ^ 2) * K / c) * s ^ (-(1 + ω)) := by
  have hK0 : 0 < K := by linarith
  have hKi : 0 < 1 / K := by positivity
  have hs0 : 0 < s := by linarith
  have hr0 := r_pos S hs0
  have hl0 : 0 < S.lam (-s) s := by linarith
  have hn0 : 0 < -S.nu (-s) s := by linarith
  have hmem := S.D_init s hs0.le
  have hli : 1 / S.lam (-s) s ≤ K := by
    rw [div_le_iff₀ hl0]
    rw [div_le_iff₀ hK0] at h1
    linarith
  -- `∂_u α = θ (1/4 + λν)/(λ r)`
  have ha := S.al_u_eq hmem hl0.ne'
  rw [S.Om_init s hs0.le] at ha
  have hφv : S.φv (-s) s = S.lam (-s) s * (S.al (-s) s - S.φ (-s) s) / S.r (-s) s := by
    rw [← rφv_eq S hl0.ne']
    field_simp
  have ha' : S.al_u (-s) s = (S.al (-s) s - S.φ (-s) s) *
      (1 / 4 + S.lam (-s) s * S.nu (-s) s) * (1 / S.lam (-s) s) * (1 / S.r (-s) s) := by
    rw [ha, hφv]
    field_simp
  have hθ : |S.al (-s) s - S.φ (-s) s| ≤ 2 * K * s ^ (-ω) := by
    have := abs_sub (S.al (-s) s) (S.φ (-s) s)
    linarith
  have hln : |1 / 4 + S.lam (-s) s * S.nu (-s) s| ≤ 1 + K ^ 2 := by
    have e1 : S.lam (-s) s * (-S.nu (-s) s) ≤ K * K := mul_le_mul h2 h4 hn0.le hK0.le
    have e2 : 0 ≤ S.lam (-s) s * (-S.nu (-s) s) := mul_nonneg hl0.le hn0.le
    rw [abs_le]
    constructor <;> nlinarith
  have hri : 1 / S.r (-s) s ≤ 1 / (c * s) := one_div_le_one_div_of_le (by positivity) hr
  have hT : 0 < s ^ (-ω) := Real.rpow_pos_of_pos hs0 _
  have hau : |S.al_u (-s) s| ≤ 2 * K * (1 + K ^ 2) * K / c * s ^ (-(1 + ω)) := by
    rw [ha', abs_mul, abs_mul, abs_mul, abs_of_pos (one_div_pos.2 hl0),
      abs_of_pos (one_div_pos.2 hr0)]
    have e1 : |S.al (-s) s - S.φ (-s) s| * |1 / 4 + S.lam (-s) s * S.nu (-s) s| ≤
        (2 * K * s ^ (-ω)) * (1 + K ^ 2) :=
      mul_le_mul hθ hln (abs_nonneg _) (by positivity)
    have e2 := mul_le_mul e1 hli (one_div_pos.2 hl0).le (by positivity)
    have e3 := mul_le_mul e2 hri (one_div_pos.2 hr0).le (by positivity)
    refine e3.trans (le_of_eq ?_)
    have e4 : s ^ (-(1 + ω)) = s ^ (-ω) / s := by
      rw [show -(1 + ω) = -ω - 1 by ring, Real.rpow_sub_one hs0.ne']
    rw [e4]
    field_simp
  -- the derivative along `Σ`
  have hal := S.al_C1E (fun u v h => hl u v (by rwa [hD] at h))
  rw [hD] at hal
  have hder := (hal.along hs0).deriv
  have hav : S.al_v (-s) s = deriv (fun t => S.al (-t) t) s + S.al_u (-s) s := by
    rw [hder]
    ring
  have hav' : |S.al_v (-s) s| ≤ (K + 2 * K * (1 + K ^ 2) * K / c) * s ^ (-(1 + ω)) := by
    rw [hav]
    refine (abs_add_le _ _).trans ?_
    rw [show -(ω + 1) = -(1 + ω) by ring] at h8
    rw [add_mul]
    exact add_le_add h8 hau
  rw [div_eq_mul_one_div, abs_mul, abs_of_pos (one_div_pos.2 hl0)]
  calc |S.al_v (-s) s| * (1 / S.lam (-s) s)
      ≤ ((K + 2 * K * (1 + K ^ 2) * K / c) * s ^ (-(1 + ω))) * K :=
        mul_le_mul hav' hli (one_div_pos.2 hl0).le ((abs_nonneg _).trans hav')
    _ = K * (K + 2 * K * (1 + K ^ 2) * K / c) * s ^ (-(1 + ω)) := by ring

end CauchySigma

namespace CauchyDev

theorem sigma_bounds (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    ∃ a K : ℝ, 1 ≤ a ∧ 1 ≤ K ∧ ∀ s, a ≤ s →
      1 / K ≤ S.lam (-s) s ∧ S.lam (-s) s ≤ K ∧ 1 / K ≤ -S.nu (-s) s ∧ -S.nu (-s) s ≤ K ∧
      S.m (-s) s ≤ K ∧ S.lam (-s) s ≤ K * (1 - 2 * S.m (-s) s / S.r (-s) s) ∧
      |S.φ (-s) s| ≤ K * s ^ (-ω) ∧ |S.al (-s) s| ≤ K * s ^ (-ω) ∧
      |S.be (-s) s| ≤ K * s ^ (-ω) ∧ |S.al_v (-s) s / S.lam (-s) s| ≤ K * s ^ (-(1 + ω)) := by
  obtain ⟨K0, s0, hK0, hs0, h⟩ := hA
  have hpos : ∀ s, s0 ≤ s → 0 < s := fun s hs => by linarith
  have h1 : ∀ s, s0 ≤ s → 1 / K0 ≤ S.lam (-s) s := fun s hs => (h s hs).1
  have h2 : ∀ s, s0 ≤ s → S.lam (-s) s ≤ K0 := fun s hs => (h s hs).2.1
  have h3 : ∀ s, s0 ≤ s → 1 / K0 ≤ -S.nu (-s) s := fun s hs => (h s hs).2.2.1
  have h4 : ∀ s, s0 ≤ s → -S.nu (-s) s ≤ K0 := fun s hs => (h s hs).2.2.2.1
  have h5 : ∀ s, s0 ≤ s → |S.φ (-s) s| ≤ K0 * s ^ (-ω) := fun s hs =>
    CauchySigma.decay_of_mul (hpos s hs) (h s hs).2.2.2.2.1
  have h6 : ∀ s, s0 ≤ s → |S.al (-s) s| ≤ K0 * s ^ (-ω) := fun s hs =>
    CauchySigma.decay_of_mul (hpos s hs) (h s hs).2.2.2.2.2.1
  have h7 : ∀ s, s0 ≤ s → |S.be (-s) s| ≤ K0 * s ^ (-ω) := fun s hs =>
    CauchySigma.decay_of_mul (hpos s hs) (h s hs).2.2.2.2.2.2.1
  have h8 : ∀ s, s0 ≤ s → |deriv (fun t => S.al (-t) t) s| ≤ K0 * s ^ (-(ω + 1)) := fun s hs =>
    CauchySigma.decay_of_mul (hpos s hs) (h s hs).2.2.2.2.2.2.2
  have hm := CauchySigma.mass_bound S hD hω hK0 hs0 h1 h2 h3 h4 h5 h6 h7
  obtain ⟨c, hc, hr⟩ := CauchySigma.r_lower S hD hK0 hs0 h1 h3
  have hK00 : 0 < K0 := by linarith
  obtain ⟨A, hA⟩ : ∃ A, A = |S.m (-s0) s0| + 16 * K0 ^ 5 / (2 * ω - 1) := ⟨_, rfl⟩
  obtain ⟨B, hB⟩ : ∃ B, B = K0 * (K0 + 2 * K0 * (1 + K0 ^ 2) * K0 / c) := ⟨_, rfl⟩
  have hA0 : 0 ≤ A := by
    have : 0 < 2 * ω - 1 := by linarith
    rw [hA]
    positivity
  have hB0 : 0 ≤ B := by rw [hB]; positivity
  have hK : K0 ≤ K0 + A + B := by linarith
  have hKpos : 0 < K0 + A + B := by linarith
  have hKinv : 1 / (K0 + A + B) ≤ 1 / K0 := one_div_le_one_div_of_le hK00 hK
  refine ⟨s0, K0 + A + B, hs0, by linarith, fun s hs => ?_⟩
  have hs' := hpos s hs
  have hT : 0 ≤ s ^ (-ω) := Real.rpow_nonneg hs'.le _
  have hT' : 0 ≤ s ^ (-(1 + ω)) := Real.rpow_nonneg hs'.le _
  have hKT : K0 * s ^ (-ω) ≤ (K0 + A + B) * s ^ (-ω) := mul_le_mul_of_nonneg_right hK hT
  have hl0 : 0 < S.lam (-s) s := lt_of_lt_of_le (by positivity) (h1 s hs)
  refine ⟨hKinv.trans (h1 s hs), (h2 s hs).trans hK, hKinv.trans (h3 s hs), (h4 s hs).trans hK,
    ?_, ?_, (h5 s hs).trans hKT, (h6 s hs).trans hKT, (h7 s hs).trans hKT, ?_⟩
  · have := hm s hs
    rw [← hA] at this
    linarith
  · rw [CauchySigma.f_sigma S hs']
    have e1 : 1 ≤ (K0 + A + B) * (-S.nu (-s) s) := by
      have := mul_le_mul hK (h3 s hs) (by positivity) hKpos.le
      rwa [mul_one_div_cancel hK00.ne'] at this
    have e2 : S.lam (-s) s * 1 ≤ S.lam (-s) s * ((K0 + A + B) * (-S.nu (-s) s)) :=
      mul_le_mul_of_nonneg_left e1 hl0.le
    have e3 : (K0 + A + B) * (4 * S.lam (-s) s * (-S.nu (-s) s)) =
        4 * (S.lam (-s) s * ((K0 + A + B) * (-S.nu (-s) s))) := by ring
    rw [e3]
    linarith
  · have := CauchySigma.al_v_bound S hD hl hK0 (by linarith) hc (hr s hs) (h1 s hs) (h2 s hs)
      (h3 s hs) (h4 s hs) (h5 s hs) (h6 s hs) (h8 s hs)
    rw [← hB] at this
    exact this.trans (mul_le_mul_of_nonneg_right (by linarith) hT')

end CauchyDev

end ScalarCollapse
