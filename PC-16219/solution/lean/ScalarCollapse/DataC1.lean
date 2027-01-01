import ScalarCollapse.CorollaryC

/-!
# `Data` is the set of all `C¹` functions on `[1,∞)`

The derivative at `1` is one-sided.

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace Trapped

/-- every `Data` is C¹ on `[1,∞)` in the sense of Mathlib -/
theorem data_contDiffOn (d : Data) : ContDiffOn ℝ 1 d.ψ (Ici 1) := by
  have huniq : UniqueDiffOn ℝ (Ici (1:ℝ)) := uniqueDiffOn_Ici 1
  have hder : ∀ v ∈ Ici (1:ℝ), HasDerivWithinAt d.ψ (d.dψ v) (Ici 1) v := by
    intro v hv
    rcases (mem_Ici.1 hv).eq_or_lt with h | h
    · subst h
      -- one-sided derivative at 1 from the limit of the derivative
      refine hasDerivWithinAt_Ici_of_tendsto_deriv (s := Ioi 1) ?_ ?_ ?_ ?_
      · intro x hx; exact (d.deriv x hx).differentiableAt.differentiableWithinAt
      · exact (d.cont 1 self_mem_Ici).mono Ioi_subset_Ici_self
      · exact self_mem_nhdsWithin
      · have h1 : Tendsto d.dψ (𝓝[>] 1) (𝓝 (d.dψ 1)) :=
          ((d.dcont 1 self_mem_Ici).mono Ioi_subset_Ici_self).tendsto
        refine h1.congr' ?_
        filter_upwards [self_mem_nhdsWithin] with x hx using (d.deriv x hx).deriv.symm
    · exact (d.deriv v h).hasDerivWithinAt
  rw [show (1 : WithTop ℕ∞) = 0 + 1 from rfl, contDiffOn_succ_iff_derivWithin huniq]
  refine ⟨fun v hv => (hder v hv).differentiableWithinAt, by simp, ?_⟩
  rw [contDiffOn_zero]
  exact d.dcont.congr (fun v hv => (hder v hv).derivWithin (huniq v hv))

/-- conversely every C¹ function on `[1,∞)` is the `ψ` of some `Data` -/
theorem exists_data {ψ : ℝ → ℝ} (h : ContDiffOn ℝ 1 ψ (Ici 1)) : ∃ d : Data, d.ψ = ψ := by
  have huniq : UniqueDiffOn ℝ (Ici (1:ℝ)) := uniqueDiffOn_Ici 1
  refine ⟨⟨ψ, derivWithin ψ (Ici 1), h.continuousOn, h.continuousOn_derivWithin huniq le_rfl,
    fun v hv => ?_⟩, rfl⟩
  have hn : Ici (1:ℝ) ∈ 𝓝 v := Ici_mem_nhds hv
  have h1 := (h.differentiableOn one_ne_zero v hv.le).hasDerivWithinAt
  exact h1.hasDerivAt hn

/-- `dψ` is determined by `ψ` on `[1,∞)`: there is no freedom in the second field -/
theorem dpsi_unique (d d' : Data) (h : ∀ v, 1 ≤ v → d.ψ v = d'.ψ v) : ∀ v, 1 ≤ v → d.dψ v = d'.dψ v := by
  have h1 : EqOn d.dψ d'.dψ (Ioi 1) := fun v hv =>
    (d.deriv v hv).unique ((d'.deriv v hv).congr_of_eventuallyEq (by
      filter_upwards [lt_mem_nhds (show (1:ℝ) < v from hv)] with z hz using h z hz.le))
  have h2 : EqOn d.dψ d'.dψ (closure (Ioi 1)) :=
    EqOn.of_subset_closure h1 (by rw [closure_Ioi]; exact d.dcont) (by rw [closure_Ioi]; exact d'.dcont)
      subset_closure subset_rfl
  intro v hv
  exact h2 (by rw [closure_Ioi]; exact hv)

end Trapped

end ScalarCollapse
