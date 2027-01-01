import GsPhases
import GroundStateCss
import Mathlib.GroupTheory.FiniteAbelian.Basic

/-!
R22, test 5: **every** translation-invariant Pauli code with `L = L^⊥` and a finite group `P₀` (CSS or not) comes from a unique frustration-free ground state in the sense of `GroundState.lean`.
(The test `tests/GroundStateCss.lean` of the package shows this for CSS codes.)  So the hypotheses of `PauliCode.constraint_group_dual` and of `PauliCode.constraint_group_dual_of_groundState`
describe the same codes.
-/

open PC4933 ComplexConjugate Module

noncomputable section

set_option linter.unusedSectionVars false

namespace R22

/-- an alternating form on a finite abelian group is `β(x, y) - β(y, x)` for a biadditive `β` -/
theorem exists_beta {X : Type*} [AddCommGroup X] [Finite X] (ω₀ : X →+ X →+ QZ) (alt : ∀ x, ω₀ x x = 0) : ∃ β : X →+ X →+ QZ, ∀ x y, ω₀ x y = β x y - β y x := by
  classical
  obtain ⟨ι, hι, p, -, e, ⟨f₀⟩⟩ := AddCommGroup.equiv_directSum_zmod_of_finite X
  let f : X ≃+ ∀ i : ι, ZMod (p i ^ e i) := f₀.trans (DirectSum.addEquivProd _)
  let o : ι ≃ Fin (Fintype.card ι) := Fintype.equivFin ι
  -- the projections to the cyclic factors
  let pr : ι → X →+ X := fun i => (f.symm.toAddMonoidHom.comp (AddMonoidHom.single (fun i => ZMod (p i ^ e i)) i)).comp ((Pi.evalAddMonoidHom _ i).comp f.toAddMonoidHom)
  have hpr : ∀ i x, pr i x = f.symm (Pi.single i (f x i)) := fun i x => rfl
  have hsum : ∀ x, ∑ i, pr i x = x := fun x => by
    simp only [hpr]
    rw [← map_sum, Finset.univ_sum_single (f x), f.symm_apply_apply]
  have hcyc : ∀ i x, ∃ k : ℤ, pr i x = k • f.symm (Pi.single i 1) := fun i x => by
    obtain ⟨k, hk⟩ := ZMod.intCast_surjective (f x i)
    refine ⟨k, ?_⟩
    rw [hpr, ← hk, ← map_zsmul, ← Pi.single_smul, zsmul_one]
  have hdiag : ∀ i x y, ω₀ (pr i x) (pr i y) = 0 := fun i x y => by
    obtain ⟨k, hk⟩ := hcyc i x
    obtain ⟨m, hm⟩ := hcyc i y
    rw [hk, hm, map_zsmul, map_zsmul, AddMonoidHom.smul_apply, alt, smul_zero, smul_zero]
  have hanti : ∀ x y, ω₀ x y = - ω₀ y x := fun x y => by
    have h := alt (x + y)
    have h' : ω₀ (x + y) (x + y) = ω₀ x x + ω₀ y x + (ω₀ x y + ω₀ y y) := by
      rw [map_add (ω₀ (x + y)), map_add ω₀]; rfl
    rw [h', alt, alt, zero_add, add_zero] at h
    exact eq_neg_of_add_eq_zero_right h
  let b : ι → ι → X →+ X →+ QZ := fun i j => if o i < o j then ((ω₀.comp (pr i)).flip.comp (pr j)).flip else 0
  have hb : ∀ i j x y, b i j x y = if o i < o j then ω₀ (pr i x) (pr j y) else 0 := fun i j x y => by
    change (if o i < o j then _ else (0 : X →+ X →+ QZ)) x y = _
    split_ifs <;> rfl
  refine ⟨∑ i, ∑ j, b i j, fun x y => ?_⟩
  have hβ : ∀ x y, (∑ i, ∑ j, b i j) x y = ∑ i, ∑ j, if o i < o j then ω₀ (pr i x) (pr j y) else 0 := fun x y => by
    simp only [AddMonoidHom.finsetSum_apply, hb]
  have h1 : ω₀ x y = ∑ i, ∑ j, ω₀ (pr i x) (pr j y) := by
    have h2 : ω₀ x = ∑ i, ω₀ (pr i x) := by rw [← map_sum, hsum]
    have h3 : ∀ φ : X →+ QZ, φ y = ∑ j, φ (pr j y) := fun φ => by rw [← map_sum, hsum]
    rw [h2, AddMonoidHom.finsetSum_apply]
    exact Finset.sum_congr rfl fun i _ => h3 _
  rw [hβ, hβ, h1, Finset.sum_comm (f := fun i j => if o i < o j then ω₀ (pr i y) (pr j x) else 0), ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rcases lt_trichotomy (o i) (o j) with h | h | h
  · rw [ite_eq_left h, ite_eq_right h.asymm, sub_zero]
  · rw [o.injective h, hdiag, hdiag, ite_self, sub_zero]
  · rw [ite_eq_right h.asymm, ite_eq_left h, zero_sub, hanti]

variable {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀]

/-- the form `Σ_h β₀(p(h), q(h))` on the lattice, biadditive -/
def lift (β₀ : P₀ →+ P₀ →+ QZ) : Lat T P₀ →+ Lat T P₀ →+ QZ :=
  AddMonoidHom.mk' (fun p => AddMonoidHom.mk' (fun q => PC4933.comm β₀ p q) (fun _ _ => comm_add_right _ _ _ _)) (fun _ _ => AddMonoidHom.ext fun _ => comm_add_left _ _ _ _)

theorem comm_lift (ω₀ β₀ : P₀ →+ P₀ →+ QZ) (h : ∀ x y, ω₀ x y = β₀ x y - β₀ y x) (p q : Lat T P₀) : PC4933.comm ω₀ p q = lift β₀ p q - lift β₀ q p := by
  change _ = PC4933.comm β₀ p q - PC4933.comm β₀ q p
  have h1 := comm_finite β₀ p q
  have h2 := comm_finite β₀ q p
  unfold PC4933.comm
  rw [← finsum_sub_distrib h1 h2]
  exact finsum_congr fun g => h _ _

/-- the algebra of local operators of a lattice of qudits: for every alternating form `ω₀` on the finite group `P₀` -/
theorem exists_system [Finite P₀] (ω₀ : P₀ →+ P₀ →+ QZ) (alt : ∀ x, ω₀ x x = 0) :
    ∃ β : Lat T P₀ →+ Lat T P₀ →+ QZ, Nonempty (PauliSystem (PC4933.comm (T := T) ω₀) (GS.Tw β)) := by
  obtain ⟨β₀, h⟩ := exists_beta ω₀ alt
  have e : (PC4933.comm (T := T) ω₀) = fun p q => lift β₀ p q - lift β₀ q p := funext fun p => funext fun q => comm_lift ω₀ β₀ h p q
  refine ⟨lift β₀, ?_⟩
  rw [e]
  exact ⟨GS.twSystem _⟩

/-- **Every Pauli code with `L = L^⊥`, CSS or not, has an algebra of local operators, a consistent choice of phases, and then exactly one frustration-free ground state; and it is the code that
`PauliCode.ofUniqueGroundState` makes of these data.** -/
theorem every_code [Finite P₀] (c : PauliCode T P₀) :
    ∃ (β : Lat T P₀ →+ Lat T P₀ →+ QZ) (𝒲 : PauliSystem (PC4933.comm (T := T) c.ω₀) (GS.Tw β)) (σ : 𝒲.Stabilizers c.L.toAddSubgroup) (h : ∃! φ : GS.Tw β →ₗ[ℂ] ℂ, σ.IsGroundState φ),
      PauliCode.ofUniqueGroundState c.ω₀ c.alt c.nondeg c.L 𝒲 σ h = c := by
  obtain ⟨β, ⟨𝒲⟩⟩ := exists_system (T := T) c.ω₀ c.alt
  obtain ⟨σ⟩ := exists_phases (𝒲 := 𝒲) (L := c.L.toAddSubgroup) (fun l hl m hm => (c.lagrangian m).mp hm l hl)
  exact ⟨β, 𝒲, σ, (PauliSystem.unique_groundState_iff σ).mpr c.lagrangian, rfl⟩

/-- for **every** choice of the algebra and of the phases the ground state of a code with `L = L^⊥` is unique -/
theorem every_choice (c : PauliCode T P₀) {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] (𝒲 : PauliSystem (PC4933.comm (T := T) c.ω₀) A)
    (σ : 𝒲.Stabilizers c.L.toAddSubgroup) : ∃! φ : A →ₗ[ℂ] ℂ, σ.IsGroundState φ :=
  (PauliSystem.unique_groundState_iff σ).mpr c.lagrangian

end R22

#print axioms R22.exists_beta
#print axioms R22.exists_system
#print axioms R22.every_code
#print axioms R22.every_choice
