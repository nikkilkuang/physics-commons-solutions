import ScalarCollapse.CriticalMain
import ScalarCollapse.CauchyCritMain

/-!
# Every boundary point of the set of complete parameters is a naked singularity

The theorems about critical solutions are stated for the supremum of the complete parameters. Their
proofs cover every parameter in `[0,1]` that is a limit of complete and of not complete ones.

Written by the referee of `reviews/review48_lean_critical_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CriticalCheckBoundary

theorem boundary_B1 (S : ℝ → Development)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    (hn : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Normalised) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω I) {t0 : ℝ} (ht0 : t0 ∈ Icc (0 : ℝ) 1)
    (h1 : t0 ∈ closure {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete})
    (h2 : t0 ∈ closure {t ∈ Icc (0 : ℝ) 1 | ¬ (S t).IngoingComplete}) :
    ∃ us, (S t0).NakedSingularity us := by
  rw [mem_closure_iff_frequently] at h1 h2
  refine boundary_naked_singularity S hmax hdep hn hω hA ht0 ?_ ?_
  · rw [frequently_nhdsWithin_iff]
    exact h1.mono (fun t ht => ⟨ht.2, ht.1⟩)
  · rw [frequently_nhdsWithin_iff]
    exact h2.mono (fun t ht => ⟨ht.2, ht.1⟩)

theorem boundary_B2 (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, CauchyDev.ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0) {t0 : ℝ} (ht0 : t0 ∈ Icc (0 : ℝ) 1)
    (h1 : t0 ∈ closure {t ∈ Icc (0 : ℝ) 1 | (S t).Complete})
    (h2 : t0 ∈ closure {t ∈ Icc (0 : ℝ) 1 | ¬ (S t).Complete}) :
    ∃ us, (S t0).NakedSingularity us := by
  rw [mem_closure_iff_frequently] at h1 h2
  refine CauchyDev.boundary_naked_singularity S hmax hdep hω hK hs0 hA ht0 ?_ ?_
  · rw [frequently_nhdsWithin_iff]
    exact h1.mono (fun t ht => ⟨ht.2, ht.1⟩)
  · rw [frequently_nhdsWithin_iff]
    exact h2.mono (fun t ht => ⟨ht.2, ht.1⟩)

end ScalarCollapse.CriticalCheckBoundary
