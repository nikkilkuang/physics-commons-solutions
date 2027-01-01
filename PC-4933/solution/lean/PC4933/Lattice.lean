import PC4933.Defs
import Mathlib.Algebra.Module.ZLattice.Basic
import Mathlib.RingTheory.FiniteType
import Mathlib.LinearAlgebra.FreeModule.Finite.Quotient

/-!
# Subgroups of `T ≅ ℤ³` and their real spans ([W, Proposition A.2 to Corollary A.5])
-/

open Module

noncomputable section

namespace PC4933

section Lattice

variable {T : Type*} [CommGroup T]

/-- a subgroup of `T`, written additively -/
def lat (H : Subgroup T) : Submodule ℤ (Additive T) := AddSubgroup.toIntSubmodule (Subgroup.toAddSubgroup H)

theorem mem_lat {H : Subgroup T} {g : T} : Additive.ofMul g ∈ lat H ↔ g ∈ H := Iff.rfl

def latEquiv (H : Subgroup T) : lat H ≃+ Additive H where
  toFun x := Additive.ofMul ⟨x.1.toMul, x.2⟩
  invFun y := ⟨Additive.ofMul y.toMul.1, y.toMul.2⟩
  left_inv _ := rfl
  right_inv _ := rfl
  map_add' _ _ := rfl

theorem finrank_lat {H : Subgroup T} {k : ℕ} (e : H ≃* Multiplicative (Fin k → ℤ)) : finrank ℤ (lat H) = k := by
  let f : lat H ≃+ (Fin k → ℤ) := (latEquiv H).trans (MulEquiv.toAdditive e)
  rw [f.toIntLinearEquiv.finrank_eq, finrank_fin_fun]

theorem equiv_of_finrank_lat [Module.Free ℤ (Additive T)] [Module.Finite ℤ (Additive T)] {H : Subgroup T} {k : ℕ}
    (h : finrank ℤ (lat H) = k) : Nonempty (H ≃* Multiplicative (Fin k → ℤ)) := by
  let b := finBasisOfFinrankEq ℤ (lat H) h
  let f : Additive H ≃+ (Fin k → ℤ) := (latEquiv H).symm.trans b.equivFun.toAddEquiv
  exact ⟨MulEquiv.toAdditive.symm f⟩

variable (e : Basis (Fin 3) ℤ (Additive T)) (η : Additive T →+ (Fin 3 → ℝ)) (hη : LinearIndependent ℝ (η ∘ e))

include hη in
theorem eta_injective : Function.Injective η := by
  rw [injective_iff_map_eq_zero]
  intro x hx
  have h1 : η x = ∑ i, ((e.repr x i : ℤ) : ℝ) • η (e i) := by
    conv_lhs => rw [← e.sum_repr x, map_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [map_zsmul, Int.cast_smul_eq_zsmul]
  rw [hx] at h1
  have h2 := Fintype.linearIndependent_iff.mp hη (fun i => ((e.repr x i : ℤ) : ℝ)) h1.symm
  refine e.repr.map_eq_zero_iff.mp (Finsupp.ext fun i => ?_)
  exact_mod_cast h2 i

include hη in
/-- The rank of a subgroup of `T` is the dimension of its real span ([W, Corollary A.4]). -/
theorem finrank_span_eta (H : Subgroup T) :
    finrank ℝ (Submodule.span ℝ (η '' (lat H : Set (Additive T)))) = finrank ℤ (lat H) := by
  let b : Basis (Fin 3) ℝ (Fin 3 → ℝ) := basisOfLinearIndependentOfCardEqFinrank hη (by simp)
  have hb : (b : Fin 3 → (Fin 3 → ℝ)) = η ∘ e := coe_basisOfLinearIndependentOfCardEqFinrank hη _
  have hle : Submodule.span ℤ (η '' (lat H : Set (Additive T))) ≤ Submodule.span ℤ (Set.range b) := by
    rw [Submodule.span_le]
    rintro _ ⟨x, -, rfl⟩
    rw [← e.sum_repr x, map_sum]
    refine Submodule.sum_mem _ fun i _ => ?_
    rw [map_zsmul]
    refine Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, ?_⟩)
    rw [hb]; rfl
  have hdisc : DiscreteTopology (Submodule.span ℤ (η '' (lat H : Set (Additive T)))) :=
    have hd : DiscreteTopology (Submodule.span ℤ (Set.range b)) := inferInstance
    DiscreteTopology.of_subset (s := (Submodule.span ℤ (Set.range b) : Set (Fin 3 → ℝ))) hd hle
  have h1 := Real.finrank_eq_int_finrank_of_discrete hdisc
  rw [Set.finrank, Set.finrank] at h1
  rw [h1]
  have h2 : Submodule.span ℤ (η '' (lat H : Set (Additive T))) = Submodule.map η.toIntLinearMap (lat H) := by
    apply le_antisymm
    · rw [Submodule.span_le]
      rintro _ ⟨x, hx, rfl⟩
      exact ⟨x, hx, rfl⟩
    · rintro _ ⟨x, hx, rfl⟩
      exact Submodule.subset_span ⟨x, hx, rfl⟩
  rw [h2]
  exact (LinearEquiv.finrank_eq (Submodule.equivMapOfInjective η.toIntLinearMap (eta_injective e η hη) (lat H))).symm

/-- If two subgroups `H₁ ≤ H₂` have the same rank, then every element of `H₂` has a positive power in `H₁`. -/
theorem exists_pow_mem [Module.Free ℤ (Additive T)] [Module.Finite ℤ (Additive T)] {H₁ H₂ : Subgroup T} (hle : H₁ ≤ H₂)
    (h : finrank ℤ (lat H₁) = finrank ℤ (lat H₂)) {u : T} (hu : u ∈ H₂) : ∃ m : ℕ, 0 < m ∧ u ^ m ∈ H₁ := by
  let N : Submodule ℤ (lat H₂) := Submodule.comap (lat H₂).subtype (lat H₁)
  have hle' : lat H₁ ≤ lat H₂ := hle
  have hN : finrank ℤ N = finrank ℤ (lat H₂) := by
    rw [← h]; exact (Submodule.comapSubtypeEquivOfLe hle').finrank_eq
  have hfin : Finite (lat H₂ ⧸ N) := Submodule.finiteQuotientOfFreeOfRankEq N hN
  let q : lat H₂ ⧸ N := N.mkQ ⟨Additive.ofMul u, hu⟩
  obtain ⟨m, hm, hq⟩ := isOfFinAddOrder_iff_nsmul_eq_zero.mp (isOfFinAddOrder_of_finite q)
  refine ⟨m, hm, ?_⟩
  rw [← map_nsmul, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at hq
  exact hq

end Lattice

end PC4933
