import PC4933.Check
open PC4933
noncomputable section
namespace R13
variable {T : Type*} [CommGroup T] {P₀ : Type*} [AddCommGroup P₀] (c : PauliCode T P₀)
variable {h₁ h₂ : T} {ξ : LocDual T c.L} {u₁ u₂ : Lat T P₀} {l : c.L}

/-- exchange of `h₁` and `h₂`: the loop changes its sign -/
theorem loop_swap (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l) : c.IsLoop h₂ h₁ ξ u₂ u₁ (-l) where
  string₁ := h.string₂
  string₂ := h.string₁
  loop := by
    rw [show ((-l : c.L) : Lat T P₀) = -(l : Lat T P₀) from rfl, h.loop, neg_sub]

/-- `h₁ → h₁⁻¹`: the loop becomes `-h₁⁻¹ l` -/
theorem loop_inv (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l) : c.IsLoop h₁⁻¹ h₂ ξ (-(tr h₁⁻¹ • u₁)) u₂ (-(tr h₁⁻¹ • l)) where
  string₁ := by
    have e : tr h₁⁻¹ • tr h₁ • ξ = ξ := by
      refine (tr_mul_smul (M := LocDual T c.L) h₁⁻¹ h₁ ξ).symm.trans ?_
      rw [inv_mul_cancel]; exact tr_one_smul (M := LocDual T c.L) ξ
    rw [map_neg, map_smul, h.string₁, smul_sub, e, neg_sub]
  string₂ := h.string₂
  loop := by
    rw [show ((-(tr h₁⁻¹ • l) : c.L) : Lat T P₀) = -(tr h₁⁻¹ • (l : Lat T P₀)) from rfl, h.loop]
    have e1 : tr h₁⁻¹ • tr h₁ • u₂ = u₂ := by rw [← tr_mul_smul, inv_mul_cancel, tr_one_smul]
    have e2 : tr h₁⁻¹ • tr h₂ • u₁ = tr h₂ • tr h₁⁻¹ • u₁ := smul_comm _ _ _
    rw [smul_sub, smul_sub, smul_sub, e1, e2, smul_neg]
    abel

/-- `h₁ → h₁ h₂`: the loop does not change -/
theorem loop_mul (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l) : c.IsLoop (h₁ * h₂) h₂ ξ (u₁ + tr h₁ • u₂) u₂ l where
  string₁ := by
    have e : tr h₁ • tr h₂ • ξ = tr (h₁ * h₂) • ξ := (tr_mul_smul (M := LocDual T c.L) h₁ h₂ ξ).symm
    rw [map_add, map_smul, h.string₁, h.string₂, smul_sub, e]; abel
  string₂ := h.string₂
  loop := by
    have e2 : tr h₂ • tr h₁ • u₂ = tr (h₁ * h₂) • u₂ := by rw [← tr_mul_smul, mul_comm]
    rw [h.loop, smul_add, e2]; abel

/-- **Another basis changes the sum (6.1) by a sign only.**  The three moves generate all changes of basis of `H ≅ ℤ²`. -/
theorem sum_swap (H : Subgroup T) (ζ : LocDual T c.L) (l : c.L) : hsum H ζ (-l) = - hsum H ζ l := hsum_neg H ζ l
theorem sum_inv (H : Subgroup T) (ζ : LocDual T c.L) (l : c.L) (hh : h₁ ∈ H) : hsum H ζ (-(tr h₁⁻¹ • l)) = - hsum H ζ l := by
  rw [hsum_neg, hsum_tr ζ (H.inv_mem hh)]
#print axioms loop_swap
#print axioms loop_inv
#print axioms loop_mul
#print axioms sum_swap
#print axioms sum_inv
end R13
