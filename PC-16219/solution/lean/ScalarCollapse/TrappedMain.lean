import ScalarCollapse.NakedBondi

/-!
# The final theorems for characteristic data

`critical_data_naked_singularity`: Theorem B of `solution.md` for families of `C¹` data on a light cone;
nothing is assumed about the initial value problem, and trapped spheres are allowed in all
developments. `smooth_profile_naked_singularity`: the first part of Corollary C. "Complete" means that
the ingoing radial null geodesics are complete (`DevOm.IngoingComplete`); for data as in these theorems
this is equivalent to future causal geodesic completeness (on paper: `solution.md`, "Completeness implies
(i)", Theorem A (a), Lemma 8).

What follows from `DevOm.NakedSingularity` (finite proper time of the centre, complete outgoing cones, the
last cone) is in `TrappedNaked.lean`. At the end: the hypotheses can be satisfied (`hypotheses_consistent`).

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.deprecated false
noncomputable section

namespace ScalarCollapse

/-- The data `ψ` have a complete development: there is a development of these data, with trapped spheres
allowed, in which every ingoing radial null geodesic that does not end on the centre is complete. -/
def HasCompleteDevelopment (ψ : ℝ → ℝ) : Prop := ∃ M : DevOm, DevOm.HasData M ψ ∧ M.IngoingComplete

namespace Trapped

lemma hasCompleteDevelopment_iff {S : Development} {ψ : ℝ → ℝ} (H : S.IsMaximalOf ψ) :
    HasCompleteDevelopment ψ ↔ S.IngoingComplete := by
  refine ⟨fun ⟨M, h, hc⟩ => complete_of_true h H hc, fun h => ⟨toDevOm S, hasData_toDevOm H.normalised H.data,
    fun v hv hn => absurd ?_ hn⟩⟩
  change (v, v) ∈ S.D
  rw [(S.ingoingComplete_iff).1 h]; exact ⟨hv, le_rfl⟩

/-- **Theorem B for families of characteristic data.** Let `d t`, `t ∈ [0,1]`, be `C¹` data on the initial
cone that depend continuously on `t` in `C¹` on compact sets and have a uniform fall-off of an order
`ω > 1/2`. If the data for `t = 0` have a complete development and those for `t = 1` have none, then the
critical data, for the least upper bound `ts` of all parameters with a complete development, have no
complete development; they have a maximal development, and it is a naked singularity. Trapped spheres are
allowed in all developments. -/
theorem _root_.ScalarCollapse.critical_data_naked_singularity (d : ℝ → Data) (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ContC1At d t0)
    {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I)
    (h0 : HasCompleteDevelopment (d 0).ψ) (h1 : ¬ HasCompleteDevelopment (d 1).ψ) :
    ∃ ts, IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ HasCompleteDevelopment (d t).ψ} ts ∧ ¬ HasCompleteDevelopment (d ts).ψ ∧
      (∃ M : DevOm, DevOm.IsMaximalOf M (d ts).ψ) ∧ ∀ M : DevOm, DevOm.IsMaximalOf M (d ts).ψ → ∃ us, DevOm.NakedSingularity M us := by
  choose S hS using fun t => exists_maximal_development (d t)
  have hset : {t | t ∈ Icc (0 : ℝ) 1 ∧ HasCompleteDevelopment (d t).ψ} =
      {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).IngoingComplete} := by
    ext t; exact and_congr_right (fun _ => hasCompleteDevelopment_iff (hS t))
  obtain ⟨us, h⟩ := critical_naked_singularity_of_data d S (fun t _ => hS t)
    (fun t0 ht0 V ε hε => (hc t0 ht0 V ε hε).mono (fun t ht v hv => (ht v hv).2)) hω hA
    ((hasCompleteDevelopment_iff (hS 0)).1 h0) (fun h => h1 ((hasCompleteDevelopment_iff (hS 1)).2 h))
  have m0 : (0 : ℝ) ∈ {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).IngoingComplete} :=
    ⟨⟨le_rfl, zero_le_one⟩, (hasCompleteDevelopment_iff (hS 0)).1 h0⟩
  refine ⟨_, by rw [hset]; exact isLUB_csSup ⟨0, m0⟩ ⟨1, fun t ht => ht.1.2⟩,
    fun hcon => not_complete' h ((hasCompleteDevelopment_iff (hS _)).1 hcon),
    ⟨toDevOm (S _), ⟨(hS _).normalised, (hS _).data⟩, fun M' h' => naked_contains h' (hS _) h⟩,
    fun M hM => ⟨us, (naked_true hM (hS _) h).2⟩⟩

/-- **Corollary C, first part, of `solution.md`.** For every smooth function `Φ` with compact support in
`(1,∞)`, not identically zero, there is an amplitude `c > 0` such that the maximal development of the data
`∂_v (r φ) = c Φ` is a naked singularity; both for the maximal development without trapped spheres and for
the one with trapped spheres allowed, and both exist. -/
theorem _root_.ScalarCollapse.smooth_profile_naked_singularity (Φ : ℝ → ℝ) (hs : ContDiff ℝ ((⊤ : ℕ∞) : WithTop ℕ∞) Φ) (hc : HasCompactSupport Φ)
    (hsupp : tsupport Φ ⊆ Ioi 1) (hne : Φ ≠ 0) :
    ∃ c : ℝ, 0 < c ∧
      (∃ S : Development, S.IsMaximalOf (fun v => c * Φ v)) ∧
      (∀ S : Development, S.IsMaximalOf (fun v => c * Φ v) → ∃ us, S.NakedSingularity us) ∧
      (∃ M : DevOm, DevOm.IsMaximalOf M (fun v => c * Φ v)) ∧
      (∀ M : DevOm, DevOm.IsMaximalOf M (fun v => c * Φ v) → ∃ us, DevOm.NakedSingularity M us) := by
  have hd : Continuous (deriv Φ) := hs.continuous_deriv (by simp)
  have hdiff : Differentiable ℝ Φ := hs.differentiable (by simp)
  let d : Data := ⟨Φ, deriv Φ, hs.continuous.continuousOn, hd.continuousOn,
    fun v _ => (hdiff v).hasDerivAt⟩
  obtain ⟨C1, hC1⟩ := HasCompactSupport.exists_bound_of_continuous
    (f := fun v : ℝ => (1 + (v - 1) / 2) * Φ v) hc.mul_left (by have := hs.continuous; fun_prop)
  obtain ⟨C2, hC2⟩ := HasCompactSupport.exists_bound_of_continuous
    (f := fun v : ℝ => (1 + (v - 1) / 2) ^ 2 * deriv Φ v) hc.deriv.mul_left (by fun_prop)
  have hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ (1 : ℝ) * |d.ψ v| ≤ max C1 C2 ∧
      (1 + (v - 1) / 2) ^ ((1 : ℝ) + 1) * |d.dψ v| ≤ max C1 C2 := by
    intro v hv
    have hp : 0 < 1 + (v - 1) / 2 := by linarith
    have h1 := hC1 v
    have h2 := hC2 v
    rw [Real.norm_eq_abs, abs_mul, abs_of_pos hp] at h1
    rw [Real.norm_eq_abs, abs_mul, abs_of_pos (by positivity)] at h2
    have e : ((1 : ℝ) + 1) = ((2 : ℕ) : ℝ) := by norm_num
    rw [Real.rpow_one, e, Real.rpow_natCast]
    exact ⟨h1.trans (le_max_left _ _), h2.trans (le_max_right _ _)⟩
  have hne' : ∃ v, 1 ≤ v ∧ d.ψ v ≠ 0 := by
    obtain ⟨v, hv⟩ := Function.ne_iff.1 hne
    exact ⟨v, le_of_lt (hsupp (subset_tsupport Φ hv)), hv⟩
  obtain ⟨c, hc0, h⟩ := exists_naked_singularity d (ω := 1) (by norm_num) hA hne'
  obtain ⟨S, hS⟩ := exists_maximal_development (d.scale c)
  obtain ⟨us, hN⟩ := h S hS
  exact ⟨c, hc0, ⟨S, hS⟩, h, ⟨toDevOm S, ⟨hS.normalised, hS.data⟩, fun M' h' => naked_contains h' hS hN⟩,
    fun M hM => ⟨us, (naked_true (d := d.scale c) hM hS hN).2⟩⟩

/-- the hypotheses of `critical_naked_singularity_of_data` can be satisfied: an explicit family (`t a ψ`) -/
theorem hypotheses_consistent : ∃ (d : ℝ → Data) (S : ℝ → Development) (ω I : ℝ),
    (∀ t ∈ Icc (0 : ℝ) 1, (S t).IsMaximalOf (d t).ψ) ∧ (∀ t0 ∈ Icc (0 : ℝ) 1, ContC1At d t0) ∧ 1 / 2 < ω ∧
    (∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I) ∧
    (S 0).IngoingComplete ∧ ¬ (S 1).IngoingComplete := by
  have hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ (1 : ℝ) * |sampleData.ψ v| ≤ 1 ∧
      (1 + (v - 1) / 2) ^ ((1 : ℝ) + 1) * |sampleData.dψ v| ≤ 1 := by
    intro v hv
    have h0 : 0 < 1 + v ^ 2 := by positivity
    change (1 + (v - 1) / 2) ^ (1 : ℝ) * |(1 + v ^ 2)⁻¹| ≤ 1 ∧
      (1 + (v - 1) / 2) ^ ((1 : ℝ) + 1) * |-(2 * v) / (1 + v ^ 2) ^ 2| ≤ 1
    have h2 : ((1 : ℝ) + 1) = ((2 : ℕ) : ℝ) := by norm_num
    rw [Real.rpow_one, h2, Real.rpow_natCast, abs_of_pos (inv_pos.2 h0), abs_div, abs_neg,
      abs_of_pos (by linarith : (0 : ℝ) < 2 * v), abs_of_pos (by positivity : 0 < (1 + v ^ 2) ^ 2)]
    constructor
    · rw [← div_eq_mul_inv, div_le_one h0]; nlinarith
    · rw [← mul_div_assoc, div_le_one (by positivity)]
      have h3 : (1 + (v - 1) / 2) ^ 2 ≤ v ^ 2 := by nlinarith
      have h4 : 2 * v ≤ 1 + v ^ 2 := by nlinarith [sq_nonneg (v - 1)]
      calc (1 + (v - 1) / 2) ^ 2 * (2 * v) ≤ v ^ 2 * (1 + v ^ 2) := by gcongr
        _ ≤ (1 + v ^ 2) ^ 2 := by nlinarith
  have hne : ∃ v, 1 ≤ v ∧ sampleData.ψ v ≠ 0 :=
    ⟨1, le_rfl, by change ((1 : ℝ) + 1 ^ 2)⁻¹ ≠ 0; norm_num⟩
  obtain ⟨a, ha, hna⟩ := CorC.not_complete sampleData (by norm_num : (1 : ℝ) / 2 < 1) hA hne
  have hA' : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v →
      (1 + (v - 1) / 2) ^ (1 : ℝ) * |(sampleData.scale (t * a)).ψ v| ≤ a ∧
      (1 + (v - 1) / 2) ^ ((1 : ℝ) + 1) * |(sampleData.scale (t * a)).dψ v| ≤ a := by
    intro t ht v hv
    obtain ⟨h1, h2⟩ := CorC.scale_bound sampleData (c := t * a) hA v hv
    have h3 : |t * a| * 1 ≤ a := by
      rw [mul_one, abs_of_nonneg (mul_nonneg ht.1 ha.le)]
      exact mul_le_of_le_one_left ha.le ht.2
    exact ⟨h1.trans h3, h2.trans h3⟩
  refine ⟨fun t => sampleData.scale (t * a), fun t => Loc.dev (sampleData.scale (t * a)), 1, a,
    fun t _ => CorC.dev_isMaximalOf _, fun t0 ht0 => ?_, by norm_num, hA', ?_, ?_⟩
  · exact (hc_iff _ (by norm_num : (0 : ℝ) < 1) (fun t ht v hv => (hA' t ht v hv).1) ht0).1
      (fun V ε hε => CorC.family_cont sampleData a t0 V ε hε)
  · rw [CorC.complete_iff (CorC.dev_isMaximalOf (sampleData.scale (0 * a))), zero_mul]
    exact CorC.dom_zero sampleData
  · change ¬ (Loc.dev (sampleData.scale (1 * a))).IngoingComplete
    rw [one_mul]; exact hna

/-- the sample on the cone as a function of `r = (v-1)/2`: `ψ = c/(1+(2r+1)²)`; the fall-off is even of order `2` -/
theorem sample_order_two : ∀ v : ℝ, 1 ≤ v → (1 + (v - 1) / 2) ^ (2 : ℝ) * |sampleData.ψ v| ≤ 1 ∧
      (1 + (v - 1) / 2) ^ ((2 : ℝ) + 1) * |sampleData.dψ v| ≤ 1 := by
  intro v hv
  have h0 : 0 < 1 + v ^ 2 := by positivity
  change (1 + (v - 1) / 2) ^ (2 : ℝ) * |(1 + v ^ 2)⁻¹| ≤ 1 ∧
    (1 + (v - 1) / 2) ^ ((2 : ℝ) + 1) * |-(2 * v) / (1 + v ^ 2) ^ 2| ≤ 1
  have h2 : ((2 : ℝ) + 1) = ((3 : ℕ) : ℝ) := by norm_num
  have h2' : (2 : ℝ) = ((2 : ℕ) : ℝ) := by norm_num
  rw [h2, Real.rpow_natCast, show (1 + (v - 1) / 2) ^ (2 : ℝ) = (1 + (v - 1) / 2) ^ (2 : ℕ) by
    rw [h2', Real.rpow_natCast], abs_of_pos (inv_pos.2 h0), abs_div, abs_neg,
    abs_of_pos (by linarith : (0 : ℝ) < 2 * v), abs_of_pos (by positivity : 0 < (1 + v ^ 2) ^ 2)]
  constructor
  · rw [← div_eq_mul_inv, div_le_one h0]; nlinarith
  · rw [← mul_div_assoc, div_le_one (by positivity)]
    have h3 : (1 + (v - 1) / 2) = (v + 1) / 2 := by ring
    rw [h3]
    have h4 : ((v + 1) / 2) ^ 2 ≤ (1 + v ^ 2) / 2 := by nlinarith [sq_nonneg (v - 1)]
    have h5 : (v + 1) / 2 * (2 * v) ≤ 2 * (1 + v ^ 2) := by nlinarith [sq_nonneg (v - 1)]
    calc ((v + 1) / 2) ^ 3 * (2 * v) = ((v + 1) / 2) ^ 2 * ((v + 1) / 2 * (2 * v)) := by ring
      _ ≤ (1 + v ^ 2) / 2 * (2 * (1 + v ^ 2)) := by gcongr
      _ = (1 + v ^ 2) ^ 2 := by ring

end Trapped

end ScalarCollapse
