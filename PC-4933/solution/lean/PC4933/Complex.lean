import PC4933.Embedding

/-!
# `S ≅ S^⋆` for complexes, in terms of modules

`U` is a subgroup of finite index of the translation group `T` (`U = T` is allowed), and
`X₂ → X₁ → X₀ → Y₁ → Y₂` are maps of `ℤU`-modules, exact at `X₁` and `X₀`, and `X₀`, `Y₁`, `Y₂` are lattice modules (degrees `2, 1, 0, -1, -2`).
`S` is the homology at `Y₁`, and it is also the homology of the dual complex: local functionals on `X₁` that vanish on the image of `X₂`, modulo
those that come from `X₀`.
-/

open Module

noncomputable section

namespace PC4933

variable {T U : Type*} [CommGroup T] [CommGroup U]

/-- **`S ≅ S^⋆` for complexes, in terms of modules.** -/
theorem PTheory.selfDual_of_complex {S : Type*} [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    [Module (MonoidAlgebra ℤ U) S] (κ : Coarsening T U S) [Module.Finite (MonoidAlgebra ℤ U) S]
    {X₂ X₁ X₀ Y₁ Y₂ V₀ V₁ V₂ : Type*} [AddCommGroup X₂] [Module (MonoidAlgebra ℤ U) X₂] [AddCommGroup X₁] [Module (MonoidAlgebra ℤ U) X₁]
    [AddCommGroup X₀] [Module (MonoidAlgebra ℤ U) X₀] [AddCommGroup Y₁] [Module (MonoidAlgebra ℤ U) Y₁] [AddCommGroup Y₂] [Module (MonoidAlgebra ℤ U) Y₂]
    [AddCommGroup V₀] [AddCommGroup V₁] [AddCommGroup V₂]
    (d₂ : X₂ →ₗ[MonoidAlgebra ℤ U] X₁) (d₁ : X₁ →ₗ[MonoidAlgebra ℤ U] X₀) (d₀ : X₀ →ₗ[MonoidAlgebra ℤ U] Y₁) (dm : Y₁ →ₗ[MonoidAlgebra ℤ U] Y₂)
    (h21 : ∀ x, d₁ (d₂ x) = 0) (h10 : ∀ x, d₀ (d₁ x) = 0) (h0 : ∀ x, dm (d₀ x) = 0)
    (ex1 : ∀ x, d₁ x = 0 → ∃ y, d₂ y = x) (ex0 : ∀ x, d₀ x = 0 → ∃ y, d₁ y = x)
    (e₀ : X₀ ≃ₗ[MonoidAlgebra ℤ U] Lat U V₀) (e₁ : Y₁ ≃ₗ[MonoidAlgebra ℤ U] Lat U V₁) (e₂ : Y₂ ≃ₗ[MonoidAlgebra ℤ U] Lat U V₂)
    -- `S` is the homology at `Y₁`
    (σ : LinearMap.ker dm →ₗ[MonoidAlgebra ℤ U] S) (hσ : Function.Surjective σ) (hker : ∀ z, σ z = 0 ↔ ∃ x, d₀ x = z)
    -- `S` is the homology of the dual complex at the dual of `X₁`
    (Kd : AddSubgroup (LocDual U X₁)) (hKd : ∀ ζ, ζ ∈ Kd ↔ ∀ y, (ζ : Dual X₁) (d₂ y) = 0)
    (τ : Kd →+ S) (hτ : Function.Surjective τ) (hτker : ∀ ζ, τ ζ = 0 → ∃ η : LocDual U X₀, ∀ x, (ζ.1 : Dual X₁) x = (η : Dual X₀) (d₁ x))
    (hτT : ∀ (g : U) (ζ ζ' : Kd), ζ'.1 = tr g • ζ.1 → τ ζ' = tr g • τ ζ) : P.SelfDual κ := by
  let j : Lat U V₀ →ₗ[MonoidAlgebra ℤ U] LinearMap.ker dm := (d₀ ∘ₗ e₀.symm.toLinearMap).codRestrict _ fun x => h0 _
  have hj : ∀ x, (j x : Y₁) = d₀ (e₀.symm x) := fun x => rfl
  let i : LinearMap.ker dm →ₗ[MonoidAlgebra ℤ U] Lat U V₁ := e₁.toLinearMap ∘ₗ (LinearMap.ker dm).subtype
  let d : Lat U V₁ →ₗ[MonoidAlgebra ℤ U] Lat U V₂ := e₂.toLinearMap ∘ₗ dm ∘ₗ e₁.symm.toLinearMap
  -- the map `X₁ → ker j`
  let q : X₁ →ₗ[MonoidAlgebra ℤ U] LinearMap.ker j := (e₀.toLinearMap ∘ₗ d₁).codRestrict _ fun x => by
    refine LinearMap.mem_ker.mpr (Subtype.ext ?_)
    rw [hj]
    change d₀ (e₀.symm (e₀ (d₁ x))) = 0
    rw [e₀.symm_apply_apply, h10]
  have hq : ∀ x, (q x : Lat U V₀) = e₀ (d₁ x) := fun x => rfl
  have hqsurj : Function.Surjective q := by
    intro l
    have h1 : d₀ (e₀.symm l) = 0 := by rw [← hj, show j l = 0 from l.2]; rfl
    obtain ⟨x, hx⟩ := ex0 _ h1
    exact ⟨x, Subtype.ext (by rw [hq, hx, e₀.apply_symm_apply])⟩
  have hq0 : ∀ x, q x = 0 → d₁ x = 0 := fun x hx => by
    have h1 : e₀ (d₁ x) = 0 := by rw [← hq, hx]; rfl
    exact (map_eq_zero_iff e₀ e₀.injective).mp h1
  have hqd : ∀ y, q (d₂ y) = 0 := fun y => Subtype.ext (by rw [hq, h21, map_zero]; rfl)
  -- pull back functionals along `q`
  have hloc : ∀ ξ : Loc U (LinearMap.ker j), toDual (AddMonoidHom.comp ((ξ : CharacterModule (LinearMap.ker j)) : LinearMap.ker j →+ QZ) q.toAddMonoidHom)
      ∈ LocDual U X₁ := by
    intro ξ x
    refine (ξ.2 (q x)).subset fun g hg => ?_
    change (ξ : CharacterModule (LinearMap.ker j)) (tr g • q x) ≠ 0
    rw [← map_smul]; exact hg
  have hmem : ∀ ξ : Loc U (LinearMap.ker j), (⟨_, hloc ξ⟩ : LocDual U X₁) ∈ Kd := by
    intro ξ
    refine (hKd _).mpr fun y => ?_
    change (ξ : CharacterModule (LinearMap.ker j)) (q (d₂ y)) = 0
    rw [hqd]; exact map_zero (ξ : CharacterModule (LinearMap.ker j))
  let a₀ : Loc U (LinearMap.ker j) →+ Kd := AddMonoidHom.mk' (fun ξ => ⟨⟨_, hloc ξ⟩, hmem ξ⟩) (fun ξ ξ' => rfl)
  have ha₀ : ∀ ξ x, ((a₀ ξ).1 : Dual X₁) x = (ξ : CharacterModule (LinearMap.ker j)) (q x) := fun ξ x => rfl
  refine P.selfDual_of_presentation hP κ j i ?_ d ?_ ?_ σ hσ ?_ (τ.comp a₀) ?_ ?_ ?_
  · intro z z' h
    exact Subtype.ext (e₁.injective h)
  · intro x hx
    have h1 : dm (e₁.symm x) = 0 := (map_eq_zero_iff e₂ e₂.injective).mp hx
    exact ⟨⟨e₁.symm x, h1⟩, e₁.apply_symm_apply x⟩
  · intro z
    change e₂ (dm (e₁.symm (e₁ z))) = 0
    rw [e₁.symm_apply_apply, show dm z = 0 from z.2, map_zero]
  · intro z
    rw [hker]
    constructor
    · rintro ⟨x, hx⟩
      exact ⟨e₀ x, Subtype.ext (by rw [hj, e₀.symm_apply_apply, hx])⟩
    · rintro ⟨x, rfl⟩
      exact ⟨e₀.symm x, (hj x).symm⟩
  · intro s
    obtain ⟨ζ, rfl⟩ := hτ s
    obtain ⟨ξ, hξ⟩ := exists_lift q.toAddMonoidHom ((ζ.1 : Dual X₁) : X₁ →+ QZ) (fun x hx => by
      obtain ⟨y, rfl⟩ := ex1 x (hq0 x hx)
      exact (hKd ζ.1).mp ζ.2 y)
    have hξ' : ∀ x, ξ (q x) = (ζ.1 : Dual X₁) x := hξ
    have hl : (ξ : CharacterModule (LinearMap.ker j)) ∈ Loc U (LinearMap.ker j) := by
      intro l
      obtain ⟨x, rfl⟩ := hqsurj l
      refine (ζ.1.2 x).subset fun g hg => ?_
      change (ζ.1 : Dual X₁) (tr g • x) ≠ 0
      rw [← hξ', map_smul]; exact hg
    refine ⟨⟨ξ, hl⟩, congrArg τ (Subtype.ext (Subtype.ext (Dual.ext fun x => hξ' x)))⟩
  · intro ξ hξ
    obtain ⟨η, hη⟩ := hτker (a₀ ξ) hξ
    let η' : CharacterModule (Lat U V₀) := AddMonoidHom.comp ((η : Dual X₀) : X₀ →+ QZ) e₀.symm.toLinearMap.toAddMonoidHom
    have hη' : ∀ x, η' x = (η : Dual X₀) (e₀.symm x) := fun x => rfl
    refine ⟨η', fun x => ?_, fun l => ?_⟩
    · refine (η.2 (e₀.symm x)).subset fun g hg => ?_
      change (η : Dual X₀) (tr g • e₀.symm x) ≠ 0
      rw [← map_smul]; exact hg
    · obtain ⟨x, rfl⟩ := hqsurj l
      rw [← ha₀, hη, hη', hq, e₀.symm_apply_apply]
  · intro g ξ
    refine hτT g⁻¹ (a₀ ξ) (a₀ (tr g • ξ)) (Subtype.ext (Dual.ext fun x => ?_))
    change _ = (tr g⁻¹ • ((a₀ ξ).1 : Dual X₁)) x
    rw [Dual.tr_smul_apply, inv_inv, ha₀, ha₀, map_smul]; rfl

end PC4933
