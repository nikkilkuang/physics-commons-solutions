import ScalarCollapse.NullInfinity
import ScalarCollapse.CauchyCritCheckFlat
import ScalarCollapse.CauchyCritCheckFrw

/-!
# Checks of the definitions `ReachesInfinity`, `HasBlackHole`, `NullInfinityComplete`

Each of these properties holds in one case and fails in another one. (A Cauchy development in which null
infinity is not complete is in `NullInfinityCauchy.lean`.)
* Minkowski space: every cone reaches infinity, no black hole region, null infinity is complete.
* The collapsing Robertson–Walker solution `frwC 1` (not asymptotically flat): it contains a marginally
  trapped sphere, so it has a black hole region in the sense of the definition.
* A naked singularity from Corollary C: no black hole region, and null infinity is incomplete.
* The family of Robertson–Walker solutions `fam` satisfies all hypotheses of
  `CauchyDev.interpolating_family_naked_singularity` except asymptotic flatness, and its critical solution is
  Minkowski space. So these hypotheses do not contradict each other, and asymptotic flatness is needed.
* A part of Minkowski space that is not a maximal development has a black hole region in the sense of the
  definition. So `HasBlackHole` has its usual meaning only for maximal developments (found by the referee of
  review 52).
-/

open Set Filter Topology MeasureTheory
set_option maxHeartbeats 1000000
noncomputable section
namespace ScalarCollapse.NullInfinityCheck

/-- Minkowski space -/
theorem flat_null_infinity : (∀ u, CauchyCritCheckFlat.flat.ReachesInfinity u) ∧
    ¬ CauchyCritCheckFlat.flat.HasBlackHole ∧ CauchyCritCheckFlat.flat.NullInfinityComplete :=
  CauchyCritCheckFlat.flat.complete_null_infinity CauchyCritCheckFlat.flat_complete (ω := 1) (by norm_num)
    ⟨2, 1, by norm_num, le_rfl, CauchyCritCheckFlat.flat_af _ _ _ _ _ 1⟩

/-- The collapsing Robertson–Walker solution contains a black hole region in the sense of the definition: the
sphere `(u, v) = (1/4, 5/4)` is marginally trapped. -/
theorem frw_black_hole : (CauchyCritCheckFrw.frwC 1 zero_le_one).HasBlackHole := by
  refine (CauchyDev.hasBlackHole_of_trapped (CauchyCritCheckFrw.frwC 1 zero_le_one) (u0 := 1 / 4) (v0 := 5 / 4) ⟨⟨?_, ?_⟩, ?_⟩ ?_).1
  · show (0 : ℝ) ≤ 1 / 4 + 5 / 4; norm_num
  · show (1 / 4 : ℝ) ≤ 5 / 4; norm_num
  · show 0 < CauchyCritCheckFrw.A 1 (1 / 4) (5 / 4); norm_num [CauchyCritCheckFrw.A]
  · show CauchyCritCheckFrw.fl 1 (1 / 4) (5 / 4) ≤ 0
    norm_num [CauchyCritCheckFrw.fl, CauchyCritCheckFrw.A, CauchyCritCheckFrw.xx]

/-- A solution that is not complete, has no black hole region, and has an incomplete null infinity; it is the
maximal development of the data `∂_v(rφ) = c/(1+v²)` with a suitable `c > 0`. -/
theorem naked_example : ∃ c : ℝ, 0 < c ∧ ∃ M : DevOm, DevOm.IsMaximalOf M (fun v => c * (1 + v ^ 2)⁻¹) ∧
    ¬ M.IngoingComplete ∧ ¬ M.HasBlackHole ∧ ¬ M.NullInfinityComplete := by
  obtain ⟨c, hc, S, hS, us, hN⟩ := naked_singularity_sample
  have hd : (fun v : ℝ => c * (1 + v ^ 2)⁻¹) = (sampleData.scale c).ψ := rfl
  refine ⟨c, hc, ?_⟩
  rw [hd] at hS ⊢
  have hM : DevOm.IsMaximalOf (Trapped.toDevOm S) (sampleData.scale c).ψ :=
    ⟨⟨hS.normalised, hS.data⟩, fun M' h' => Trapped.naked_contains h' hS hN⟩
  have h := (Trapped.naked_true (d := sampleData.scale c) hM hS hN).2
  exact ⟨_, hM, h.not_complete, h.no_black_hole, h.null_infinity_incomplete⟩

/-- All hypotheses of `CauchyDev.interpolating_family_naked_singularity` except asymptotic flatness hold for
a family of Robertson–Walker solutions, whose critical solution (for `t = 1/2`) is complete. -/
theorem frw_family : (∀ t, (CauchyCritCheckFrw.fam t).Maximal) ∧ (∀ t0, CauchyDev.ContDepAt CauchyCritCheckFrw.fam t0) ∧
    (CauchyCritCheckFrw.fam 0).Complete ∧ (CauchyCritCheckFrw.fam 1).HasBlackHole ∧
    sSup {t ∈ Icc (0 : ℝ) 1 | (CauchyCritCheckFrw.fam t).Complete} = 1 / 2 ∧ (CauchyCritCheckFrw.fam (1 / 2)).Complete := by
  obtain ⟨h1, h2, h3, -, h5, h6, -⟩ := CauchyCritCheckFrw.fam_facts
  refine ⟨h1, h2, h3, ?_, h5, h6⟩
  refine (CauchyDev.hasBlackHole_of_trapped (CauchyCritCheckFrw.fam 1) (u0 := 1 / 2) (v0 := 5 / 2) ⟨⟨?_, ?_⟩, ?_⟩ ?_).1
  · show (0 : ℝ) ≤ 1 / 2 + 5 / 2; norm_num
  · show (1 / 2 : ℝ) ≤ 5 / 2; norm_num
  · show 0 < CauchyCritCheckFrw.A (max 0 (1 - 1 / 2)) (1 / 2) (5 / 2); norm_num [CauchyCritCheckFrw.A]
  · show CauchyCritCheckFrw.fl (max 0 (1 - 1 / 2)) (1 / 2) (5 / 2) ≤ 0
    norm_num [CauchyCritCheckFrw.fl, CauchyCritCheckFrw.A, CauchyCritCheckFrw.xx]

open CauchyCritCheckFlat in
/-- Minkowski space without the causal future of the point `(1, 2)` is asymptotically flat, has `∂_v r = 1/2`
everywhere, and satisfies `HasBlackHole`. -/
theorem cut_flat_black_hole : (cutOff 1 2 (by norm_num)).AsympFlat 1 ∧
    (∀ u v, (cutOff 1 2 (by norm_num)).lam u v = 1 / 2) ∧ (cutOff 1 2 (by norm_num)).HasBlackHole := by
  refine ⟨⟨2, 1, by norm_num, le_rfl, flat_af _ _ _ _ _ 1⟩, fun _ _ => rfl, 1, 1, ⟨⟨?_, le_rfl⟩, Or.inr ?_⟩, ?_⟩
  · show (0 : ℝ) ≤ 1 + 1; norm_num
  · show (1 : ℝ) < 2; norm_num
  · rintro u hu ⟨h1, -⟩
    have h2 := (h1 (max u 2) ⟨by show 0 ≤ u + max u 2; linarith [le_max_right u 2], le_max_left _ _⟩).2
    rcases h2 with h2 | h2
    · exact absurd h2 (not_lt.2 hu)
    · exact absurd h2 (not_lt.2 (le_max_right u 2))

end ScalarCollapse.NullInfinityCheck
