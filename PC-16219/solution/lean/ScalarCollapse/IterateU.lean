import ScalarCollapse.Iterate

/-!
# Lemma 5 with a bound that does not depend on the solution

For all complete solutions with the same bounds for the data there is one ray `v = v0` such that
the cone on which `Z` is small has its vertex before `v0`, and `r(u, v0) ≥ 20 M` up to this cone.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace IterateU

/-- Halving the scale: `4 X √(ℓ/2) ≤ 3 X √ℓ`. -/
lemma sqrt_half {X ℓ : ℝ} (hX : 0 ≤ X) (hℓ : 0 ≤ ℓ) : 4 * X * √(ℓ / 2) ≤ 3 * X * √ℓ := by
  have h1 : √(ℓ / 2) ≤ 3 / 4 * √ℓ := by
    apply Real.sqrt_le_iff.2
    refine ⟨by positivity, ?_⟩
    rw [mul_pow, Real.sq_sqrt hℓ]
    nlinarith
  have h2 := mul_le_mul_of_nonneg_left h1 (by positivity : 0 ≤ 4 * X)
  linarith

/-- The first scale `ℓ0` and the ray `v0`. They depend only on `M`, `p`, `R1` and `b`. -/
lemma constants {M p R1 b : ℝ} (hM : 1 ≤ M) (hp : 0 < p) (hb : 0 < b) :
    ∃ ℓ0 v0 : ℝ, 0 < ℓ0 ∧ M ≤ ℓ0 ∧ 1 < v0 ∧
      (∀ x, b ^ 4 * ℓ0 ≤ x → R1 ≤ x ∧ x ^ (-p) ≤ 10 ^ 4 / b ^ 6) ∧
      √(20 * M) + 4 * (√(2 * b ^ 4) + b ^ 7) * √ℓ0 ≤ √((v0 - 1) / 2) := by
  have hδ : (0 : ℝ) < 10 ^ 4 / b ^ 6 := by positivity
  obtain ⟨R', hR'⟩ := eventually_atTop.1
    ((tendsto_rpow_neg_atTop hp).eventually (gt_mem_nhds hδ))
  obtain ⟨ℓ0, hMℓ, hRℓ⟩ : ∃ ℓ0, M ≤ ℓ0 ∧ max R1 R' / b ^ 4 ≤ ℓ0 :=
    ⟨max M (max R1 R' / b ^ 4), le_max_left _ _, le_max_right _ _⟩
  rw [div_le_iff₀' (by positivity)] at hRℓ
  obtain ⟨W, hW⟩ : ∃ W, W = √(20 * M) + 4 * (√(2 * b ^ 4) + b ^ 7) * √ℓ0 := ⟨_, rfl⟩
  have hWpos : 0 < W := by
    have h1 : 0 < √(20 * M) := Real.sqrt_pos.2 (by linarith)
    have h2 : 0 ≤ 4 * (√(2 * b ^ 4) + b ^ 7) * √ℓ0 := by positivity
    linarith
  have hW2 : 0 < W ^ 2 := by positivity
  refine ⟨ℓ0, 1 + 2 * W ^ 2, by linarith, hMℓ, by linarith, fun x hx => ?_, ?_⟩
  · have h1 : max R1 R' ≤ x := hRℓ.trans hx
    exact ⟨(le_max_left _ _).trans h1, (hR' x ((le_max_right _ _).trans h1)).le⟩
  · have h1 : (1 + 2 * W ^ 2 - 1) / 2 = W ^ 2 := by ring
    rw [h1, Real.sqrt_sq hWpos.le, ← hW]

/-- A function that is continuous on `Q`, along a sequence of cones that increases to `us`. -/
lemma tendsto_ray {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q)
    {U : ℕ → ℝ} {us v : ℝ} (hlim : Tendsto U atTop (𝓝 us)) (h1 : ∀ k, 1 ≤ U k)
    (hle : ∀ k, U k ≤ us) (hv : us ≤ v) :
    Tendsto (fun k => F (U k) v) atTop (𝓝 (F us v)) := by
  have h2 : ContinuousWithinAt (fun x => F x v) (Icc 1 v) us :=
    contOn_u hF v us ⟨(h1 0).trans (hle 0), hv⟩
  have h3 : Tendsto U atTop (𝓝[Icc 1 v] us) :=
    tendsto_nhdsWithin_iff.2 ⟨hlim, Eventually.of_forall fun k => ⟨h1 k, (hle k).trans hv⟩⟩
  exact h2.tendsto.comp h3

end IterateU

/-- Lemma 5, uniform in the solution. -/
theorem good_cone_uniform {g M p R1 : ℝ} (hg0 : 0 < g) (hg1 : g < 1) (hM : 1 ≤ M) (hp : 0 < p) :
    ∃ v0 : ℝ, 1 < v0 ∧ ∀ S : Sol, S.Gap g → S.MassBdd M → S.RInf →
      (∀ v, 1 ≤ v → S.r 1 v = (v - 1) / 2) →
      (∀ v, 1 ≤ v → R1 ≤ S.r 1 v → S.Z 1 v ≤ S.r 1 v ^ (-p)) →
      ∃ us, 1 ≤ us ∧ us < v0 ∧ 20 * M ≤ S.r us v0 ∧ ∀ v, us < v → S.Z us v ≤ 1 / 50 := by
  -- the constants, chosen before the solution
  obtain ⟨b, hb, hbs, H⟩ := halving g hg0 hg1
  have hb0 : 0 < b := by linarith
  obtain ⟨ℓ0, v0, hℓpos, hMℓ, hv1, hR0, hv0⟩ := IterateU.constants (R1 := R1) hM hp hb0
  set X : ℝ := √(2 * b ^ 4) + b ^ 7 with hX
  have hb7 : 0 < b ^ 7 := by positivity
  have hX7 : b ^ 7 ≤ X := by
    have := Real.sqrt_nonneg (2 * b ^ 4)
    linarith
  have hXpos : 0 < X := by linarith
  refine ⟨v0, hv1, fun S hG hMb hR hr1 hdata => ?_⟩
  have hs20 : 0 ≤ √(20 * M) := Real.sqrt_nonneg _
  have hstart : S.Hyp b ℓ0 1 :=
    ⟨fun v hv _ => (hMb 1 v le_rfl hv).trans hMℓ,
      fun v hv hrv => (hdata v hv.le (hR0 _ hrv).1).trans (hR0 _ hrv).2⟩
  have hvr : √(20 * M) + 4 * X * √ℓ0 ≤ √(S.r 1 v0) := by
    rw [hr1 v0 hv1.le]
    exact hv0
  -- the sequence of times
  let P : ℕ → ℝ → Prop := fun k u =>
    1 ≤ u ∧ u < v0 ∧ S.Hyp b (ℓ0 / 2 ^ k) u ∧
      √(20 * M) + 4 * X * √(ℓ0 / 2 ^ k) ≤ √(S.r u v0)
  have hstep : ∀ k u, P k u → ∃ u', u < u' ∧ P (k + 1) u' := by
    rintro k u ⟨h1, h2, h3, h4⟩
    have hℓk : 0 < ℓ0 / 2 ^ k := by positivity
    have hs : 0 < √(ℓ0 / 2 ^ k) := Real.sqrt_pos.2 hℓk
    have hXs : 0 < X * √(ℓ0 / 2 ^ k) := mul_pos hXpos hs
    obtain ⟨u', hu', h5, h6⟩ := Iterate.step S hℓk hg0 hb hG hMb hR H h1 h3
    obtain ⟨h7, h8⟩ := h6 v0 h2.le (by linarith)
    have h9 : ℓ0 / 2 ^ k / 2 = ℓ0 / 2 ^ (k + 1) := by rw [pow_succ, div_div]
    refine ⟨u', hu', h1.trans (le_of_lt hu'), h7, h9 ▸ h5, ?_⟩
    have h10 := IterateU.sqrt_half hXpos.le hℓk.le
    rw [h9] at h10
    have h11 : b ^ 7 * √(ℓ0 / 2 ^ k) ≤ X * √(ℓ0 / 2 ^ k) :=
      mul_le_mul_of_nonneg_right hX7 hs.le
    linarith
  choose! F hF using hstep
  let U : ℕ → ℝ := fun k => Nat.rec 1 (fun k u => F k u) k
  have hUs : ∀ k, U (k + 1) = F k (U k) := fun k => rfl
  have hP : ∀ k, P k (U k) := by
    intro k
    induction k with
    | zero =>
      refine ⟨le_rfl, hv1, ?_, ?_⟩
      · rw [pow_zero, div_one]; exact hstart
      · rw [pow_zero, div_one]; exact hvr
    | succ k ih => rw [hUs]; exact (hF k (U k) ih).2
  have hmono : Monotone U := monotone_nat_of_le_succ fun k => by
    rw [hUs]; exact (hF k (U k) (hP k)).1.le
  have hbdd : BddAbove (range U) := ⟨v0, by rintro _ ⟨k, rfl⟩; exact (hP k).2.1.le⟩
  have hlim : Tendsto U atTop (𝓝 (⨆ k, U k)) := tendsto_atTop_ciSup hmono hbdd
  set us : ℝ := ⨆ k, U k with hus
  have hUle : ∀ k, U k ≤ us := fun k => le_ciSup hbdd k
  have hU1 : ∀ k, 1 ≤ U k := fun k => (hP k).1
  have h1us : 1 ≤ us := (hU1 0).trans (hUle 0)
  -- the ray `v = v0` is not reached
  have husv : us ≤ v0 := ciSup_le fun k => (hP k).2.1.le
  have h20 : ∀ k, 20 * M ≤ S.r (U k) v0 := fun k => by
    have h1 : 0 ≤ 4 * X * √(ℓ0 / 2 ^ k) := by positivity
    have h2 : √(20 * M) ≤ √(S.r (U k) v0) := by linarith [(hP k).2.2.2]
    exact (Real.sqrt_le_sqrt_iff (S.r_nonneg (hU1 k) (hP k).2.1.le)).1 h2
  have hr20 : 20 * M ≤ S.r us v0 :=
    ge_of_tendsto' (IterateU.tendsto_ray S.cont_r hlim hU1 hUle husv) h20
  refine ⟨us, h1us, S.lt_of_r_pos husv h1us (by linarith), hr20, fun v' hv' => ?_⟩
  -- `Z` is small on the limit cone
  have hrpos := S.r_pos h1us hv'
  have hzero : Tendsto (fun k : ℕ => b ^ 4 * (ℓ0 / 2 ^ k)) atTop (𝓝 0) := by
    have h1 : Tendsto (fun k : ℕ => (1 / 2 : ℝ) ^ k) atTop (𝓝 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
    have h2 := h1.const_mul (b ^ 4 * ℓ0)
    rw [mul_zero] at h2
    refine h2.congr fun k => ?_
    rw [one_div, inv_pow]
    ring
  have hev : ∀ᶠ k in atTop, S.Z (U k) v' ≤ 1 / 50 := by
    filter_upwards [hzero.eventually (gt_mem_nhds hrpos)] with k hk
    have h1 : S.r us v' ≤ S.r (U k) v' := S.r_le_u (hU1 k) (hUle k) hv'.le
    exact ((hP k).2.2.1.2 v' ((hUle k).trans_lt hv') (hk.le.trans h1)).trans hbs
  exact le_of_tendsto
    (IterateU.tendsto_ray (F := S.Z) (Iterate.cont_Z S) hlim hU1 hUle hv'.le) hev

end ScalarCollapse
