import ScalarCollapse.TrappedCheck

/-!
# A naked singularity is a maximal development

The curvature clause in `Development.NakedSingularity` excludes every `C¹` extension. So a `Development`
with `NakedSingularity us` is the maximal development of its own data.

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.deprecated false
noncomputable section

namespace ScalarCollapse

namespace Trapped

/-- in a `Development` the curvature `2m/r³` is bounded near every regular point of the centre -/
lemma curv_bounded (S : Development) {u0 : ℝ} (h0 : (u0, u0) ∈ S.D) :
    ∃ C δ : ℝ, 0 < δ ∧ ∀ u v, (u, v) ∈ S.D → u < v → dist ((u, v) : ℝ × ℝ) (u0, u0) < δ →
      2 * S.m u v / S.r u v ^ 3 ≤ C := by
  -- `∂_v (P/λ)` and `λ` are continuous at `(u0,u0)`
  have hq : ContinuousOn (fun p : ℝ × ℝ => (S.P_v p.1 p.2 * S.lam p.1 p.2 - S.P p.1 p.2 * S.lam_v p.1 p.2) /
      S.lam p.1 p.2 ^ 2) S.D :=
    ((S.P_C1.cont_v.mul S.lam_C1.cont).sub (S.P_C1.cont.mul S.lam_C1.cont_v)).div (S.lam_C1.cont.pow 2)
      (fun p hp => pow_ne_zero 2 (S.lam_pos p.1 p.2 hp).ne')
  obtain ⟨δ1, hδ1, h1⟩ := Metric.continuousWithinAt_iff.1 (hq _ h0) 1 one_pos
  have hl0 := S.lam_pos u0 u0 h0
  obtain ⟨δ2, hδ2, h2⟩ := Metric.continuousWithinAt_iff.1 (S.lam_C1.cont _ h0) (S.lam u0 u0 / 2) (by linarith)
  obtain ⟨A, hA⟩ : ∃ A, A = |(S.P_v u0 u0 * S.lam u0 u0 - S.P u0 u0 * S.lam_v u0 u0) / S.lam u0 u0 ^ 2| + 1 := ⟨_, rfl⟩
  have hA0 : 0 < A := by rw [hA]; positivity
  refine ⟨(A / (S.lam u0 u0 / 2)) ^ 2, min δ1 δ2, lt_min hδ1 hδ2, fun u v h huv hd => ?_⟩
  have hball : ∀ y ∈ Icc u v, dist ((u, y) : ℝ × ℝ) (u0, u0) < min δ1 δ2 := fun y hy =>
    close (p := (u0, u0)) rfl hd hy.1 hy.2
  have hder : ∀ y ∈ Icc u v, |(S.P_v u y * S.lam u y - S.P u y * S.lam_v u y) / S.lam u y ^ 2| ≤ A := by
    intro y hy
    have h3 := h1 (x := (u, y)) (mem_v S h hy) ((hball y hy).trans_le (min_le_left _ _))
    change dist ((S.P_v u y * S.lam u y - S.P u y * S.lam_v u y) / S.lam u y ^ 2)
      ((S.P_v u0 u0 * S.lam u0 u0 - S.P u0 u0 * S.lam_v u0 u0) / S.lam u0 u0 ^ 2) < 1 at h3
    rw [Real.dist_eq] at h3
    have h4 := abs_sub_abs_le_abs_sub ((S.P_v u y * S.lam u y - S.P u y * S.lam_v u y) / S.lam u y ^ 2)
      ((S.P_v u0 u0 * S.lam u0 u0 - S.P u0 u0 * S.lam_v u0 u0) / S.lam u0 u0 ^ 2)
    rw [hA]; linarith
  have hlam : ∀ y ∈ Icc u v, S.lam u0 u0 / 2 ≤ S.lam u y := by
    intro y hy
    have h3 := h2 (x := (u, y)) (mem_v S h hy) ((hball y hy).trans_le (min_le_right _ _))
    change dist (S.lam u y) (S.lam u0 u0) < S.lam u0 u0 / 2 at h3
    rw [Real.dist_eq, abs_lt] at h3
    linarith [h3.1]
  -- `|∂_v(rφ)/∂_v r - φ| ≤ A (y-u)`
  have hth : ∀ y ∈ Ioc u v, |S.P u y / S.lam u y - S.φ u y| ≤ A * (y - u) := by
    intro y hy
    have hyD := mem_v S h ⟨hy.1.le, hy.2⟩
    obtain ⟨x, hx, e⟩ := phi_mvt S hyD hy.1
    have hc : ContinuousOn (fun y => S.P u y / S.lam u y) (Icc x y) :=
      (ray_v S (F := fun u v => S.P u v / S.lam u v) (alpha_cont S) hyD).mono (Icc_subset_Icc_left hx.1.le)
    have hmem : ∀ z ∈ Ioo x y, z ∈ Icc u v := fun z hz =>
      ⟨hx.1.le.trans hz.1.le, hz.2.le.trans hy.2⟩
    obtain ⟨z, hz, e2⟩ := exists_hasDerivAt_eq_slope (fun y => S.P u y / S.lam u y) _ hx.2 hc
      (fun z hz => (S.P_C1.deriv_v u z (mem_v S h (hmem z hz)) (hx.1.trans hz.1)).div
        (S.lam_C1.deriv_v u z (mem_v S h (hmem z hz)) (hx.1.trans hz.1)) (S.lam_pos u z (mem_v S h (hmem z hz))).ne')
    rw [eq_div_iff (sub_pos.2 hx.2).ne'] at e2
    rw [e, ← e2, abs_mul, abs_of_pos (sub_pos.2 hx.2)]
    exact mul_le_mul (hder z (hmem z hz)) (by linarith [hx.1]) (sub_pos.2 hx.2).le hA0.le
  -- `r ≥ λ_min (v-u)`
  have hr : S.lam u0 u0 / 2 * (v - u) ≤ S.r u v := by
    obtain ⟨y, hy, e⟩ := exists_hasDerivAt_eq_slope (fun y => S.r u y) (fun y => S.lam u y) huv
      (ray_v S S.r_C1.cont h) (fun y hy => S.r_C1.deriv_v u y (mem_v S h ⟨hy.1.le, hy.2.le⟩) hy.1)
    rw [S.r_centre u (mem_v S h ⟨le_rfl, huv.le⟩), sub_zero, eq_div_iff (sub_pos.2 huv).ne'] at e
    rw [← e]
    exact mul_le_mul_of_nonneg_right (hlam y ⟨hy.1.le, hy.2.le⟩) (sub_pos.2 huv).le
  have hrpos := Development.r_pos h huv
  obtain ⟨y, hy, e⟩ := mu_mvt S h huv
  have h3 : (S.P u y / S.lam u y - S.φ u y) ^ 2 ≤ (A * (v - u)) ^ 2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) ((hth y ⟨hy.1, hy.2.le⟩).trans
      (mul_le_mul_of_nonneg_left (by linarith [hy.2]) hA0.le)) 2
  have h4 : 2 * S.m u v / S.r u v ^ 3 = 2 * S.m u v / S.r u v / S.r u v ^ 2 := by
    rw [div_div]; congr 1; ring
  rw [h4, div_le_iff₀ (by positivity)]
  have h5 : (A * (v - u)) ^ 2 ≤ (A / (S.lam u0 u0 / 2)) ^ 2 * S.r u v ^ 2 := by
    rw [← mul_pow]
    refine pow_le_pow_left₀ (mul_nonneg hA0.le (sub_pos.2 huv).le) ?_ 2
    have h6 := mul_le_mul_of_nonneg_left hr (div_pos hA0 (half_pos hl0)).le
    have h7 : A / (S.lam u0 u0 / 2) * (S.lam u0 u0 / 2 * (v - u)) = A * (v - u) := by
      have := (half_pos hl0).ne'
      field_simp
    linarith
  exact (e.trans h3).trans h5

/-- **a `Development` with `NakedSingularity us` is maximal** -/
theorem naked_is_maximal (S : Development) (hn : S.Normalised) {us : ℝ} (hN : S.NakedSingularity us) :
    S.IsMaximalOf (fun v => S.P 1 v) := by
  refine ⟨hn, fun _ _ => rfl, fun S' hn' hP' p hp => ?_⟩
  have hq := S'.D_sub hp
  rw [hN.domain]
  refine ⟨hq.1, ?_, hq.2⟩
  by_contra hcon
  have hcon : us ≤ p.1 := not_lt.1 hcon
  have h1 : (us, us) ∈ S'.D := S'.D_past p.1 p.2 us us hp hN.one_lt.le hcon le_rfl (hcon.trans hq.2)
  obtain ⟨C, δ, hδ, hC⟩ := curv_bounded S' h1
  obtain ⟨δ3, hδ3, h3⟩ := Metric.mem_nhdsWithin_iff.1 (S'.D_open _ h1)
  obtain ⟨u, v, c1, c2, c3, c4, c5⟩ := hN.curvature C (min δ δ3) (lt_min hδ hδ3)
  have hus : u < us := by rw [hN.domain] at c1; exact c1.2.1
  have hd : dist ((u, v) : ℝ × ℝ) (us, us) < min δ δ3 := by
    rw [Prod.dist_eq, max_lt_iff]
    simp only [Real.dist_eq, abs_lt]
    refine ⟨⟨by linarith, by linarith [lt_min hδ hδ3]⟩, ⟨by linarith, by linarith⟩⟩
  have h4 : (u, v) ∈ S'.D := h3 ⟨by rw [Metric.mem_ball]; exact hd.trans_le (min_le_right _ _), S.D_sub c1⟩
  obtain ⟨a1, a2, -⟩ := unique_development (inducedData S) hn (fun _ _ => rfl) hn' hP' c1 h4
  have h5 := hC u v h4 c3 (hd.trans_le (min_le_left _ _))
  rw [← a1, ← a2] at h5
  linarith

end Trapped

end ScalarCollapse
