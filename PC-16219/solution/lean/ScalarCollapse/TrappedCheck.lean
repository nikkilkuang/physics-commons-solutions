import ScalarCollapse.TrappedMain

/-!
# Check: the cases of a complete and of a trapped development

If the maximal `Development` `S` is complete, it is the maximal development with trapped spheres allowed.
If the latter contains a trapped or marginally trapped sphere, then `S` is a proper part of it, neither
is complete, and `S` is not a naked singularity. Every normalised development is a restriction of a
maximal one.

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace Trapped

/-- the restriction of `∂_v(rφ)` to the initial cone is always a `Data`: `Data` is no additional restriction -/
def inducedData (S : Development) : Data where
  ψ := fun v => S.P 1 v
  dψ := fun v => S.P_v 1 v
  cont := S.P_C1.cont.comp (f := fun y : ℝ => ((1, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => S.D_init y hy)
  dcont := S.P_C1.cont_v.comp (f := fun y : ℝ => ((1, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => S.D_init y hy)
  deriv := fun v hv => S.P_C1.deriv_v 1 v (S.D_init v hv.le) hv

/-- every normalised development is a restriction of one maximal development -/
theorem extends_to_maximal (S : Development) (hn : S.Normalised) :
    ∃ S' : Development, S'.IsMaximalOf (inducedData S).ψ ∧ S.D ⊆ S'.D ∧
      ∀ u v, (u, v) ∈ S.D → S.r u v = S'.r u v ∧ S.m u v = S'.m u v ∧ (u < v → S.φ u v = S'.φ u v) := by
  obtain ⟨S', h⟩ := exists_maximal_development (inducedData S)
  have h1 := h.maximal S hn (fun _ _ => rfl)
  exact ⟨S', h, h1, fun u v huv => unique_development (inducedData S) hn (fun _ _ => rfl) h.normalised h.data huv (h1 huv)⟩

variable {M : DevOm} {S : Development} {d : Data}

/-- if `S` is complete, then the maximal development with trapped spheres allowed is `S` -/
theorem complete_true (h : DevOm.IsMaximalOf M d.ψ) (H : S.IsMaximalOf d.ψ) (hc : S.IngoingComplete) :
    M.D = S.D ∧ M.D = Q ∧ ∀ u v, (u, v) ∈ M.D → 0 < M.lam u v ∧ M.r u v = S.r u v ∧ M.mass u v = S.m u v := by
  have h1 : S.D = Q := (S.ingoingComplete_iff).1 hc
  have h2 : S.D ⊆ M.D := h.maximal (toDevOm S) (hasData_toDevOm H.normalised H.data)
  have h3 : M.D = S.D := Subset.antisymm (by rw [h1]; exact M.D_sub) h2
  refine ⟨h3, h3.trans h1, fun u v huv => ?_⟩
  obtain ⟨a, b, c, -⟩ := agree h.toHasData H (h3 ▸ huv) huv
  exact ⟨a, b, c⟩

/-- if the maximal development with trapped spheres allowed contains a trapped or marginally trapped sphere, then `S` is a proper part of it,
and neither of them is complete and `S` is not a naked singularity -/
theorem trapped_case (h : DevOm.IsMaximalOf M d.ψ) (H : S.IsMaximalOf d.ψ) {u v : ℝ} (hp : (u, v) ∈ M.D)
    (hl : M.lam u v ≤ 0) : (u, v) ∉ S.D ∧ ¬ S.IngoingComplete ∧ ¬ M.IngoingComplete ∧
      ∀ us, ¬ S.NakedSingularity us := by
  have h1 : (u, v) ∉ S.D := fun hS => absurd (agree h.toHasData H hS hp).1 (not_lt.2 hl)
  have h2 : ¬ S.IngoingComplete := fun hc => by
    obtain ⟨a, -⟩ := complete_true h H hc
    exact h1 (a ▸ hp)
  exact ⟨h1, h2, fun hc => h2 ((complete_iff_true h H).1 hc), fun us hN => h1 (naked_contains h.toHasData H hN hp)⟩

end Trapped

end ScalarCollapse
