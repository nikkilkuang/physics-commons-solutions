import PC4933.Embedding

/-!
# The main theorem for Pauli codes with `L = L^⊥`
-/

open Module

noncomputable section

namespace PC4933

namespace PauliCode

variable {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] (c : PauliCode T P₀)

/-- `ker (P → L^*) = L^⊥ = L` -/
theorem ker_creat : LinearMap.ker c.creat = c.L := by
  ext p
  rw [c.lagrangian p, LinearMap.mem_ker]
  constructor
  · intro h l hl
    have h1 : (c.creat p : Dual c.L) ⟨l, hl⟩ = 0 := by rw [h]; rfl
    exact h1
  · intro h
    exact Subtype.ext (Dual.ext fun l => h l l.2)

/-- **`S ≅ S^⋆` for Pauli codes**, with naturality: let `E` be an endomorphism of the lattice module of Pauli operators and `E'` one of the module of syndromes with
`creat ∘ E = E' ∘ creat`.  If the syndrome `ζ` does not change under `E`, then the functional of its sector does not change under `E'`. -/
theorem exists_selfDual [Finite P₀] (P : PTheory T c.Sectors) (hP : P.PlanonModular) :
    ∃ t : T, (∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1) ∧
      ∃ Φ : c.Sectors ≃+ localDual c.Sectors t, (∀ (g : T) (x y : c.Sectors), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) ∧
        ∀ (E : Lat T P₀ →ₗ[MonoidAlgebra ℤ T] Lat T P₀) (E' : LocDual T c.L →ₗ[MonoidAlgebra ℤ T] LocDual T c.L), (∀ p, c.creat (E p) = E' (c.creat p)) →
          ∀ ζ : LocDual T c.L, (∀ l l' : c.L, (l' : Lat T P₀) = E l → (ζ : Dual c.L) l = (ζ : Dual c.L) l') →
          ∀ ζ', (Φ ((LinearMap.range c.creat).mkQ ζ)).1 ((LinearMap.range c.creat).mkQ (E' ζ')) = (Φ ((LinearMap.range c.creat).mkQ ζ)).1 ((LinearMap.range c.creat).mkQ ζ') := by
  have := P.fg_T
  have := P.fg
  have hR : IsNoetherianRing (MonoidAlgebra ℤ T) := Algebra.FiniteType.isNoetherianRing ℤ _
  -- `P` is finitely generated, hence so is `L`
  have hfin : Module.Finite (MonoidAlgebra ℤ T) (Lat T P₀) := by
    let f : P₀ → Lat T P₀ := fun x => (Finsupp.single 1 x : T →₀ P₀)
    refine ⟨⟨Set.Finite.toFinset (Set.finite_range f), ?_⟩⟩
    rw [Set.Finite.coe_toFinset, eq_top_iff]
    intro x hx
    clear hx
    induction x using Finsupp.induction_linear with
    | zero => exact Submodule.zero_mem _
    | add f g hf hg => exact Submodule.add_mem _ hf hg
    | single h x =>
      have h1 : tr h • f x = (Finsupp.single h x : T →₀ P₀) := by
        rw [Lat.tr_smul_def]
        exact Finsupp.mapDomain_single.trans (by rw [mul_one])
      have h2 : tr h • f x ∈ Submodule.span (MonoidAlgebra ℤ T) (Set.range f) := Submodule.smul_mem _ _ (Submodule.subset_span ⟨x, rfl⟩)
      rw [h1] at h2; exact h2
  have hL : Module.Finite (MonoidAlgebra ℤ T) c.L := inferInstance
  obtain ⟨n, m, i, d, hi, hex, hdi⟩ := exists_presentation (T := T) (N := c.L)
  -- the identification of functionals on `ker (P → L^*)` with functionals on `L`
  let e : c.L →ₗ[MonoidAlgebra ℤ T] LinearMap.ker c.creat := Submodule.inclusion (le_of_eq c.ker_creat.symm)
  have he : Function.Surjective e := by
    intro l
    exact ⟨⟨l.1, le_of_eq c.ker_creat l.2⟩, rfl⟩
  let a₀ : Loc T (LinearMap.ker c.creat) →+ LocDual T c.L := AddMonoidHom.mk'
    (fun ξ => ⟨toDual (AddMonoidHom.comp ((ξ : CharacterModule (LinearMap.ker c.creat)) : LinearMap.ker c.creat →+ QZ) e.toAddMonoidHom),
      fun l => ξ.2 (e l)⟩) (fun ξ ξ' => rfl)
  have ha₀ : ∀ ξ l, (a₀ ξ : Dual c.L) l = (ξ : CharacterModule (LinearMap.ker c.creat)) (e l) := fun ξ l => rfl
  -- every local functional `ζ` on `L` as a functional on `ker (P → L^*)`
  have hsurj : ∀ ζ : LocDual T c.L, ∃ ξ, a₀ ξ = ζ := by
    intro ζ
    obtain ⟨ξ, hξ⟩ := exists_lift e.toAddMonoidHom ((ζ : Dual c.L) : c.L →+ QZ) (fun l hl => by
      have : l = 0 := Subtype.ext (congrArg (fun z : LinearMap.ker c.creat => (z : Lat T P₀)) hl)
      rw [this]; exact map_zero (ζ : Dual c.L))
    refine ⟨⟨ξ, ?_⟩, Subtype.ext (Dual.ext hξ)⟩
    intro l
    obtain ⟨l, rfl⟩ := he l
    refine (ζ.2 l).subset fun g hg => ?_
    change (ζ : Dual c.L) (tr g • l) ≠ 0
    have h1 : ξ (e (tr g • l)) = (ζ : Dual c.L) (tr g • l) := hξ (tr g • l)
    rw [← h1, map_smul]; exact hg
  let a : Loc T (LinearMap.ker c.creat) →+ c.Sectors := (LinearMap.range c.creat).mkQ.toAddMonoidHom.comp a₀
  have ha : Function.Surjective a := by
    intro x
    obtain ⟨ζ, rfl⟩ := Submodule.mkQ_surjective _ x
    obtain ⟨ξ, hξ⟩ := hsurj ζ
    exact ⟨ξ, congrArg (LinearMap.range c.creat).mkQ hξ⟩
  have hak : ∀ ξ, a ξ = 0 → ∃ η ∈ Loc T (Lat T P₀), ∀ l : LinearMap.ker c.creat, η l = (ξ : CharacterModule (LinearMap.ker c.creat)) l := by
    intro ξ hξ
    have h1 : a₀ ξ ∈ LinearMap.range c.creat := (Submodule.Quotient.mk_eq_zero _).mp hξ
    obtain ⟨p, hp⟩ := h1
    refine ⟨(AddMonoidHom.mk' (fun q => comm c.ω₀ q p) (fun _ _ => comm_add_left _ _ _ _) : Lat T P₀ →+ QZ), fun q => comm_local c.ω₀ q p, fun l => ?_⟩
    obtain ⟨l, rfl⟩ := he l
    rw [← ha₀, ← hp]; rfl
  have haT : ∀ (g : T) ξ, a (tr g • ξ) = tr g⁻¹ • a ξ := by
    intro g ξ
    change (LinearMap.range c.creat).mkQ (a₀ (tr g • ξ)) = tr g⁻¹ • (LinearMap.range c.creat).mkQ (a₀ ξ)
    rw [← map_smul]
    congr 1
    refine Subtype.ext (Dual.ext fun l => ?_)
    change ((tr g • ξ : Loc T (LinearMap.ker c.creat)) : CharacterModule _) (e l) = (tr g⁻¹ • (a₀ ξ : Dual c.L)) l
    rw [Dual.tr_smul_apply, inv_inv, ha₀, map_smul]; rfl
  obtain ⟨t, ht, Φ, hΦ, hnat⟩ := P.exists_selfDual_of_presentation hP (Coarsening.refl T c.Sectors) c.creat i hi d hex hdi (LinearMap.range c.creat).mkQ
    (Submodule.mkQ_surjective _) (fun z => by rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]) a ha hak haT
  refine ⟨t, ht, Φ, hΦ, fun E E' hE ζ hζ ζ' => ?_⟩
  obtain ⟨ξ, rfl⟩ := hsurj ζ
  refine hnat E E' hE ξ (fun l l' hl => ?_) ζ'
  obtain ⟨l, rfl⟩ := he l
  obtain ⟨l', rfl⟩ := he l'
  exact hζ l l' hl

/-- **`S ≅ S^⋆` for Pauli codes.**  Let `c` be a translation-invariant Pauli code with `L = L^⊥` whose point-like sectors form a planon-modular
p-theory `P` (with some planon pairing, for instance the one given by the braiding of planons).  Then the hypothesis of Theorem 5 holds: there are a translation `t`
that lies in none of the planes, and an isomorphism `S ≅ S^⋆` of `T`-modules. -/
theorem selfDual [Finite P₀] (P : PTheory T c.Sectors) (hP : P.PlanonModular) : P.SelfDual (Coarsening.refl T c.Sectors) := by
  obtain ⟨t, ht, Φ, hΦ, _⟩ := c.exists_selfDual P hP
  exact ⟨t, ht, Φ, hΦ⟩

/-- **Main theorem for Pauli codes.**  Let `c` be a translation-invariant Pauli code with `L = L^⊥` whose point-like sectors form a planon-modular
p-theory `P` (with some planon pairing, for instance the one given by the braiding of planons).  Then `C` and `W₁` are finite and
`C ≅ Hom(W₁, ℚ/ℤ) ≅ W₁`. -/
theorem constraint_group_dual [Finite P₀] (P : PTheory T c.Sectors) (hP : P.PlanonModular) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  have := P.fg
  (c.selfDual P hP).constraint_group_dual hP

end PauliCode

end PC4933
