import PC4933.Check
open PC4933
noncomputable section
namespace R13
variable {T : Type*} [CommGroup T] {P₀ : Type*} [AddCommGroup P₀] [Finite P₀] (c : PauliCode T P₀) (F : FusionTheory T c.Sectors)

/-- formula (6.1) determines the form: every form with this property is the one of `braidingTheory` -/
theorem pair_unique (e : ∀ a : F.Orientation, F.Ta a ≃* Multiplicative (Fin 2 → ℤ)) (a : F.Orientation)
    (γ : F.planonModule a →+ c.Sectors →+ ZMod (AddMonoid.exponent P₀))
    (hγ : ∀ (p : F.planonModule a) (ξ : LocDual T c.L) (u₁ u₂ : Lat T P₀) (l : c.L),
      c.IsLoop (PauliCode.pgen (e a) 0) (PauliCode.pgen (e a) 1) ξ u₁ u₂ l → c.sector ξ = p →
        ∀ ζ : LocDual T c.L, frac (AddMonoid.exponent P₀) (γ p (c.sector ζ)) = ∑ᶠ h : F.Ta a, (ζ : Dual c.L) (tr (h : T) • l)) :
    γ = (c.braidingTheory F e).pair a := by
  refine AddMonoidHom.ext fun p => AddMonoidHom.ext fun x => ?_
  have hfix : ∀ k : Fin 2, tr (PauliCode.pgen (e a) k : T) • (p : c.Sectors) = p := fun k => F.mem_Ta.mp (PauliCode.pgen (e a) k).2 p p.2
  obtain ⟨ξ, u₁, u₂, l, h, hp⟩ := c.exists_loop (hfix 0) (hfix 1)
  obtain ⟨ζ, rfl⟩ := Submodule.mkQ_surjective _ x
  refine frac_injective _ ?_
  exact (hγ p ξ u₁ u₂ l h hp ζ).trans (c.braidingTheory_pair F e a p h hp ζ).symm

/-- the other fields -/
example (e : ∀ a : F.Orientation, F.Ta a ≃* Multiplicative (Fin 2 → ℤ)) : (c.braidingTheory F e).toFusionTheory = F ∧ (c.braidingTheory F e).n = AddMonoid.exponent P₀ := ⟨rfl, rfl⟩
#print axioms pair_unique
end R13
