import ScalarCollapse.CauchyAux
import ScalarCollapse.CauchySigma

/-!
# Bounds on `Σ` with constants that do not depend on the solution

`CauchySigma.lean` proves these bounds for `S.D = E`, `λ > 0` on `E`, with constants that are chosen
after the solution. Here the domain is arbitrary: `Σ` is contained in it, and it is relatively open
in `E`, so that `C1E.along'` gives the derivatives along `Σ`. For `α` the relatively open set
`D ∩ {λ > 0}` is used.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchySigmaU

open CauchySigma (rφv_eq rφu_eq alg_mass)

/-- The derivative of `r` along `Σ`. -/
lemma r_deriv (S : CauchyDev) {s : ℝ} (hs : 0 < s) :
    HasDerivAt (fun t => S.r (-t) t) (S.lam (-s) s - S.nu (-s) s) s :=
  S.r_C1.along' S.D_open hs (S.D_init s hs.le)

/-- `r` grows on `Σ` at least linearly, if `λ - ν ≥ k`. -/
lemma r_growth_ge (S : CauchyDev) {k s0 : ℝ} (hs0 : 0 < s0)
    (h : ∀ t, s0 ≤ t → k ≤ S.lam (-t) t - S.nu (-t) t) {s : ℝ} (hs : s0 ≤ s) :
    S.r (-s0) s0 + k * (s - s0) ≤ S.r (-s) s := by
  have hd : ∀ t, s0 ≤ t → HasDerivAt (fun t => S.r (-t) t - k * t)
      (S.lam (-t) t - S.nu (-t) t - k * 1) t := fun t ht =>
    (r_deriv S (hs0.trans_le ht)).sub ((hasDerivAt_id t).const_mul k)
  have hmono := le_of_deriv_nonneg (F := fun t => S.r (-t) t - k * t) hs
    (fun t ht => (hd t ht.1).continuousAt.continuousWithinAt) (fun t ht => hd t ht.1.le)
    (fun t ht => by linarith [h t ht.1.le])
  linarith

/-- `r` grows on `Σ` at most linearly, if `λ - ν ≤ k`. -/
lemma r_growth_le (S : CauchyDev) {k s0 : ℝ} (hs0 : 0 < s0)
    (h : ∀ t, s0 ≤ t → S.lam (-t) t - S.nu (-t) t ≤ k) {s : ℝ} (hs : s0 ≤ s) :
    S.r (-s) s ≤ S.r (-s0) s0 + k * (s - s0) := by
  have hd : ∀ t, s0 ≤ t → HasDerivAt (fun t => S.r (-t) t - k * t)
      (S.lam (-t) t - S.nu (-t) t - k * 1) t := fun t ht =>
    (r_deriv S (hs0.trans_le ht)).sub ((hasDerivAt_id t).const_mul k)
  have hmono := le_of_deriv_nonpos (F := fun t => S.r (-t) t - k * t) hs
    (fun t ht => (hd t ht.1).continuousAt.continuousWithinAt) (fun t ht => hd t ht.1.le)
    (fun t ht => by linarith [h t ht.1.le])
  linarith

/-- The derivative of the mass along `Σ`. -/
lemma mass_deriv (S : CauchyDev) {s : ℝ} (hs : 0 < s)
    (hl : S.lam (-s) s ≠ 0) (hn : S.nu (-s) s ≠ 0) :
    HasDerivAt (fun t => S.m (-t) t)
      (2 * S.lam (-s) s * (-S.nu (-s) s) * (S.lam (-s) s * (S.al (-s) s - S.φ (-s) s) ^ 2 +
        (-S.nu (-s) s) * (S.be (-s) s - S.φ (-s) s) ^ 2)) s := by
  refine (S.m_C1E.along' S.D_open hs (S.D_init s hs.le)).congr_deriv ?_
  simp only [S.Om_init s hs.le, div_one]
  have h1 := rφv_eq S hl
  have h2 := rφu_eq S hn
  have e : -(2 * S.r (-s) s ^ 2 * S.nu (-s) s * S.φv (-s) s ^ 2) -
      -(2 * S.r (-s) s ^ 2 * S.lam (-s) s * S.φu (-s) s ^ 2) =
      -(2 * S.nu (-s) s * (S.r (-s) s * S.φv (-s) s) ^ 2) +
      2 * S.lam (-s) s * (S.r (-s) s * S.φu (-s) s) ^ 2 := by ring
  rw [e, h1, h2]
  ring

/-- The mass is bounded on `Σ`. -/
lemma mass_bound (S : CauchyDev) {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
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
    exact (mass_deriv S ht0 (by linarith : 0 < S.lam (-t) t).ne'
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

/-- `α` is `C¹` on the part `{λ > 0}` of the domain. -/
lemma al_C1E (S : CauchyDev) : C1E (S.D ∩ {p | 0 < S.lam p.1 p.2}) S.al S.al_u S.al_v := by
  have hL : ∀ p ∈ S.D ∩ {p : ℝ × ℝ | 0 < S.lam p.1 p.2}, S.lam p.1 p.2 ≠ 0 := fun p hp =>
    (show 0 < S.lam p.1 p.2 from hp.2).ne'
  have hL2 : ∀ p ∈ S.D ∩ {p : ℝ × ℝ | 0 < S.lam p.1 p.2}, S.lam p.1 p.2 ^ 2 ≠ 0 := fun p hp =>
    pow_ne_zero 2 (hL p hp)
  have hs : S.D ∩ {p : ℝ × ℝ | 0 < S.lam p.1 p.2} ⊆ S.D := inter_subset_left
  have c1 := S.r_C1.cont.mono hs
  have c2 := S.lam_C1.cont.mono hs
  have c3 := S.nu_C1.cont.mono hs
  have c5 := S.φu_C1.cont.mono hs
  have c6 := S.φv_C1.cont.mono hs
  have c7 := S.φ_C1.cont.mono hs
  have c8 := S.φv_C1.cont_u.mono hs
  have c9 := S.φv_C1.cont_v.mono hs
  have c10 := S.lam_C1.cont_u.mono hs
  have c11 := S.lam_C1.cont_v.mono hs
  refine ⟨?_, ?_, ?_, fun u v h h0 huv => S.hasDerivAt_al_u h.1 h0 huv (hL _ h),
    fun u v h h0 huv => S.hasDerivAt_al_v h.1 h0 huv (hL _ h)⟩
  · exact c7.add ((c1.mul c6).div c2 hL)
  · exact (c5.add (((c3.mul c6).add (c1.mul c8)).div c2 hL)).sub
      (((c1.mul c6).mul c10).div (c2.pow 2) hL2)
  · exact ((continuousOn_const.mul c6).add ((c1.mul c9).div c2 hL)).sub
      (((c1.mul c6).mul c11).div (c2.pow 2) hL2)

/-- The derivative of `α` along `Σ`, where `λ > 0`. -/
lemma al_deriv (S : CauchyDev) {s : ℝ} (hs : 0 < s) (hl : 0 < S.lam (-s) s) :
    HasDerivAt (fun t => S.al (-t) t) (S.al_v (-s) s - S.al_u (-s) s) s :=
  (al_C1E S).along' S.lamPos_open hs ⟨S.D_init s hs.le, hl⟩

/-- The bound for `∂_r α = ∂_v α / λ` on `Σ`. -/
lemma da_bound (S : CauchyDev) {ω K c s : ℝ} (hK : 1 ≤ K) (hs : 1 ≤ s) (hc : 0 < c)
    (hr : c * s ≤ S.r (-s) s)
    (h1 : 1 / K ≤ S.lam (-s) s) (h2 : S.lam (-s) s ≤ K)
    (h3 : 1 / K ≤ -S.nu (-s) s) (h4 : -S.nu (-s) s ≤ K)
    (h5 : |S.φ (-s) s| ≤ K * s ^ (-ω)) (h6 : |S.al (-s) s| ≤ K * s ^ (-ω))
    (h8 : |deriv (fun t => S.al (-t) t) s| ≤ K * s ^ (-(ω + 1))) :
    |S.da (-s) s| ≤ K * (K + 2 * K * (1 + K ^ 2) * K / c) * s ^ (-(1 + ω)) := by
  have hK0 : 0 < K := by linarith
  have hKi : 0 < 1 / K := by positivity
  have hs0 : 0 < s := by linarith
  have hr0 := CauchySigma.r_pos S hs0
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
  have hav : S.al_v (-s) s = deriv (fun t => S.al (-t) t) s + S.al_u (-s) s := by
    rw [(al_deriv S hs0 hl0).deriv]
    ring
  have hav' : |S.al_v (-s) s| ≤ (K + 2 * K * (1 + K ^ 2) * K / c) * s ^ (-(1 + ω)) := by
    rw [hav]
    refine (abs_add_le _ _).trans ?_
    rw [show -(ω + 1) = -(1 + ω) by ring] at h8
    rw [add_mul]
    exact add_le_add h8 hau
  unfold CauchyDev.da
  rw [div_eq_mul_one_div, abs_mul, abs_of_pos (one_div_pos.2 hl0)]
  calc |S.al_v (-s) s| * (1 / S.lam (-s) s)
      ≤ ((K + 2 * K * (1 + K ^ 2) * K / c) * s ^ (-(1 + ω))) * K :=
        mul_le_mul hav' hli (one_div_pos.2 hl0).le ((abs_nonneg _).trans hav')
    _ = K * (K + 2 * K * (1 + K ^ 2) * K / c) * s ^ (-(1 + ω)) := by ring

end CauchySigmaU

namespace CauchyDev

/-- The bounds on `Σ` depend only on the constants of condition (C) and on bounds for the mass and
the radius at the point `s = s0` of `Σ`. The development need not be complete. -/
theorem sigmaB_of {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0) {A c R : ℝ}
    (hA : 0 ≤ A) (hc : 0 < c) (hR : 0 ≤ R) :
    ∃ K', 1 ≤ K' ∧ ∀ S : CauchyDev, S.AsympFlatWith ω K s0 → |S.m (-s0) s0| ≤ A →
      c ≤ S.r (-s0) s0 → S.r (-s0) s0 ≤ R → S.SigmaB ω K' s0 := by
  have hK0 : 0 < K := by linarith
  have hKi : 0 < 1 / K := by positivity
  have hs00 : 0 < s0 := by linarith
  have hω' : 0 < 2 * ω - 1 := by linarith
  -- the constants
  obtain ⟨c', hc'⟩ : ∃ c', c' = min (c / s0) (1 / K) := ⟨_, rfl⟩
  have hc0 : 0 < c' := by rw [hc']; exact lt_min (div_pos hc hs00) hKi
  have hc1 : c' * s0 ≤ c := by
    have : c' ≤ c / s0 := by rw [hc']; exact min_le_left _ _
    rwa [le_div_iff₀ hs00] at this
  have hc2 : c' ≤ 1 / K := by rw [hc']; exact min_le_right _ _
  obtain ⟨M, hM⟩ : ∃ M, M = A + 16 * K ^ 5 / (2 * ω - 1) := ⟨_, rfl⟩
  obtain ⟨B, hB⟩ : ∃ B, B = K * (K + 2 * K * (1 + K ^ 2) * K / c') := ⟨_, rfl⟩
  have hM0 : 0 ≤ M := by rw [hM]; positivity
  have hB0 : 0 ≤ B := by rw [hB]; positivity
  obtain ⟨K', hK'⟩ : ∃ K', K' = K + M + B + R + 2 * K := ⟨_, rfl⟩
  have hKK : K ≤ K' := by linarith
  have hK'0 : 0 < K' := by linarith
  have hKinv : 1 / K' ≤ 1 / K := one_div_le_one_div_of_le hK0 hKK
  refine ⟨K', by linarith, fun S h hmA hrc hrR => ?_⟩
  -- the assumptions, one by one
  have hpos : ∀ s, s0 ≤ s → 0 < s := fun s hs => hs00.trans_le hs
  have h1 : ∀ s, s0 ≤ s → 1 / K ≤ S.lam (-s) s := fun s hs => (h s hs).1
  have h2 : ∀ s, s0 ≤ s → S.lam (-s) s ≤ K := fun s hs => (h s hs).2.1
  have h3 : ∀ s, s0 ≤ s → 1 / K ≤ -S.nu (-s) s := fun s hs => (h s hs).2.2.1
  have h4 : ∀ s, s0 ≤ s → -S.nu (-s) s ≤ K := fun s hs => (h s hs).2.2.2.1
  have h5 : ∀ s, s0 ≤ s → |S.φ (-s) s| ≤ K * s ^ (-ω) := fun s hs =>
    CauchySigma.decay_of_mul (hpos s hs) (h s hs).2.2.2.2.1
  have h6 : ∀ s, s0 ≤ s → |S.al (-s) s| ≤ K * s ^ (-ω) := fun s hs =>
    CauchySigma.decay_of_mul (hpos s hs) (h s hs).2.2.2.2.2.1
  have h7 : ∀ s, s0 ≤ s → |S.be (-s) s| ≤ K * s ^ (-ω) := fun s hs =>
    CauchySigma.decay_of_mul (hpos s hs) (h s hs).2.2.2.2.2.2.1
  have h8 : ∀ s, s0 ≤ s → |deriv (fun t => S.al (-t) t) s| ≤ K * s ^ (-(ω + 1)) := fun s hs =>
    CauchySigma.decay_of_mul (hpos s hs) (h s hs).2.2.2.2.2.2.2
  -- `r` on `Σ`
  have hrge : ∀ s, s0 ≤ s → S.r (-s0) s0 + 2 / K * (s - s0) ≤ S.r (-s) s := fun s hs =>
    CauchySigmaU.r_growth_ge S hs00 (fun t ht => by
      have e : 2 / K = 1 / K + 1 / K := by ring
      linarith [h1 t ht, h3 t ht]) hs
  have hrle : ∀ s, s0 ≤ s → S.r (-s) s ≤ S.r (-s0) s0 + 2 * K * (s - s0) := fun s hs =>
    CauchySigmaU.r_growth_le S hs00 (fun t ht => by linarith [h2 t ht, h4 t ht]) hs
  have hrc' : ∀ s, s0 ≤ s → c' * s ≤ S.r (-s) s := fun s hs => by
    have e1 : c' * (s - s0) ≤ 2 / K * (s - s0) := by
      refine mul_le_mul_of_nonneg_right ?_ (by linarith)
      have e : 2 / K = 1 / K + 1 / K := by ring
      linarith
    have e2 : c' * s = c' * s0 + c' * (s - s0) := by ring
    linarith [hrge s hs]
  have hm := CauchySigmaU.mass_bound S hω hK hs0 h1 h2 h3 h4 h5 h6 h7
  have hKT : ∀ s, s0 ≤ s → K * s ^ (-ω) ≤ K' * s ^ (-ω) := fun s hs =>
    mul_le_mul_of_nonneg_right hKK (Real.rpow_nonneg (hpos s hs).le _)
  constructor
  · exact fun s hs => hKinv.trans (h1 s hs)
  · exact fun s hs => (h2 s hs).trans hKK
  · exact fun s hs => hKinv.trans (h3 s hs)
  · exact fun s hs => (h4 s hs).trans hKK
  · -- `m ≤ K'`
    intro s hs
    have := hm s hs
    linarith
  · -- `λ ≤ K' f`, because `f = 4 λ (-ν)` and `K' (-ν) ≥ 1`
    intro s hs
    have hl0 : 0 < S.lam (-s) s := hKi.trans_le (h1 s hs)
    rw [CauchySigma.f_sigma S (hpos s hs)]
    have e1 : 1 ≤ K' * (-S.nu (-s) s) := by
      have := mul_le_mul hKK (h3 s hs) hKi.le hK'0.le
      rwa [mul_one_div_cancel hK0.ne'] at this
    have e2 : S.lam (-s) s * 1 ≤ S.lam (-s) s * (K' * (-S.nu (-s) s)) :=
      mul_le_mul_of_nonneg_left e1 hl0.le
    have e3 : K' * (4 * S.lam (-s) s * (-S.nu (-s) s)) =
        4 * (S.lam (-s) s * (K' * (-S.nu (-s) s))) := by ring
    rw [e3]
    linarith
  · exact fun s hs => (h5 s hs).trans (hKT s hs)
  · exact fun s hs => (h6 s hs).trans (hKT s hs)
  · exact fun s hs => (h7 s hs).trans (hKT s hs)
  · -- `∂_r α`
    intro s hs
    have := CauchySigmaU.da_bound S hK (hs0.trans hs) hc0 (hrc' s hs) (h1 s hs) (h2 s hs)
      (h3 s hs) (h4 s hs) (h5 s hs) (h6 s hs) (h8 s hs)
    rw [← hB] at this
    exact this.trans (mul_le_mul_of_nonneg_right (by linarith)
      (Real.rpow_nonneg (hpos s hs).le _))
  · -- `r ≥ (2/K') (s - s0)`
    intro s hs
    have e1 : 2 / K' ≤ 2 / K := by
      have e : 2 / K' = 2 * (1 / K') := by ring
      have e' : 2 / K = 2 * (1 / K) := by ring
      linarith
    have e2 : 2 / K' * (s - s0) ≤ 2 / K * (s - s0) := mul_le_mul_of_nonneg_right e1 (by linarith)
    linarith [hrge s hs]
  · -- `r ≤ K' s`
    intro s hs
    have hs1 : 1 ≤ s := hs0.trans hs
    have e1 : R * 1 ≤ R * s := mul_le_mul_of_nonneg_left hs1 hR
    have e2 : 0 ≤ K * s0 := by positivity
    have e3 : (R + 2 * K) * s ≤ K' * s := mul_le_mul_of_nonneg_right (by linarith) (hpos s hs).le
    have e4 : (R + 2 * K) * s = R * s + 2 * K * (s - s0) + 2 * (K * s0) := by ring
    linarith [hrle s hs]

/-- Near a parameter `t0` at which the family is continuous, the bounds on `Σ` hold with one
constant. -/
theorem sigma_uniform (S : ℝ → CauchyDev) {t0 : ℝ} (hdep : ContDepAt S t0) {ω K s0 : ℝ}
    (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0) :
    ∃ K', 1 ≤ K' ∧ ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, (S t).SigmaB ω K' s0 := by
  have hs00 : 0 < s0 := by linarith
  have hmem := (S t0).D_init s0 hs00.le
  -- the values for `S t0` at the point `(-s0, s0)`
  obtain ⟨ρ, hρ⟩ : ∃ ρ, ρ = (S t0).r (-s0) s0 := ⟨_, rfl⟩
  obtain ⟨L, hL⟩ : ∃ L, L = |(S t0).lam (-s0) s0| + 1 := ⟨_, rfl⟩
  obtain ⟨N, hN⟩ : ∃ N, N = |(S t0).nu (-s0) s0| + 1 := ⟨_, rfl⟩
  have hρ0 : 0 < ρ := by rw [hρ]; exact CauchySigma.r_pos (S t0) hs00
  have hL0 : 0 ≤ L := by rw [hL]; positivity
  have hN0 : 0 ≤ N := by rw [hN]; positivity
  obtain ⟨K', hK', h⟩ := sigmaB_of hω hK hs0 (A := (ρ + 1) / 2 * (1 + 4 * (L * N))) (c := ρ / 2)
    (R := ρ + 1) (by positivity) (by linarith) (by linarith)
  refine ⟨K', hK', ?_⟩
  filter_upwards [hdep.before (-s0) s0 (by linarith) hmem (min 1 (ρ / 2))
    (lt_min one_pos (by linarith)), self_mem_nhdsWithin] with t ht htI
  obtain ⟨hr, hl, hn, -⟩ := ht.2 (-s0) s0 ((S t0).D_sub hmem) le_rfl le_rfl
  rw [← hρ] at hr
  have hr1 := abs_le.1 (hr.trans (min_le_left _ _))
  have hr2 := abs_le.1 (hr.trans (min_le_right _ _))
  have hrt : 0 < (S t).r (-s0) s0 := by linarith [hr2.1]
  have hl' : |(S t).lam (-s0) s0| ≤ L := by
    have := abs_sub_abs_le_abs_sub ((S t).lam (-s0) s0) ((S t0).lam (-s0) s0)
    linarith [hl.trans (min_le_left _ _)]
  have hn' : |(S t).nu (-s0) s0| ≤ N := by
    have := abs_sub_abs_le_abs_sub ((S t).nu (-s0) s0) ((S t0).nu (-s0) s0)
    linarith [hn.trans (min_le_left _ _)]
  refine h (S t) (hA t htI) ?_ (by linarith [hr2.1]) (by linarith [hr1.2])
  -- the mass: `m = r/2 (1 + 4 λ ν)` on `Σ`
  have e1 : (S t).m (-s0) s0 =
      (S t).r (-s0) s0 / 2 * (1 + 4 * ((S t).lam (-s0) s0 * (S t).nu (-s0) s0)) := by
    unfold CauchyDev.m
    rw [(S t).Om_init s0 hs00.le, div_one, mul_assoc 4]
  have e2 : |(S t).lam (-s0) s0 * (S t).nu (-s0) s0| ≤ L * N := by
    rw [abs_mul]
    exact mul_le_mul hl' hn' (abs_nonneg _) hL0
  have e3 : |1 + 4 * ((S t).lam (-s0) s0 * (S t).nu (-s0) s0)| ≤ 1 + 4 * (L * N) := by
    have e4 := abs_le.1 e2
    rw [abs_le]
    constructor <;> linarith [e4.1, e4.2]
  rw [e1, abs_mul, abs_of_pos (half_pos hrt)]
  exact mul_le_mul (by linarith [hr1.2]) e3 (abs_nonneg _) (by linarith)

end CauchyDev

end ScalarCollapse
