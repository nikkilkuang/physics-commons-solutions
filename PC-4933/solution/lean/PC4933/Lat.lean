import PC4933.OneSided
import Mathlib.LinearAlgebra.Finsupp.Defs

/-!
# The modules `T →₀ V` and truncation of functionals
-/

open Module

noncomputable section

set_option linter.unusedSectionVars false

namespace PC4933

variable {T : Type*} [CommGroup T] {V : Type*} [AddCommGroup V]

namespace Lat

open Classical in
/-- restriction to a subset -/
def res (H : Set T) : Lat T V →+ Lat T V := Finsupp.filterAddHom (· ∈ H)

theorem res_apply_of_mem {H : Set T} (x : Lat T V) {h : T} (hh : h ∈ H) : res H x h = x h := by
  classical
  exact Finsupp.filter_apply_pos _ _ hh

theorem res_apply_of_notMem {H : Set T} (x : Lat T V) {h : T} (hh : h ∉ H) : res H x h = 0 := by
  classical
  exact Finsupp.filter_apply_neg _ _ hh

/-- the half space `c ≤ χ` -/
def half (χ : Additive T →+ ℤ) (c : ℤ) : Set T := {h | c ≤ dg χ h}

theorem res_smul {χ : Additive T →+ ℤ} (c : ℤ) {g : T} (hg : dg χ g = 0) (x : Lat T V) :
    res (half χ c) (tr g • x) = tr g • res (half χ c) x := by
  ext h
  rw [tr_smul_apply]
  have h1 : g⁻¹ * h ∈ half χ c ↔ h ∈ half χ c := by
    change c ≤ dg χ (g⁻¹ * h) ↔ c ≤ dg χ h
    rw [dg_mul, dg_inv, hg]; simp
  by_cases hh : h ∈ half χ c
  · rw [res_apply_of_mem _ hh, res_apply_of_mem _ (h1.mpr hh), tr_smul_apply]
  · rw [res_apply_of_notMem _ hh, res_apply_of_notMem _ (fun h' => hh (h1.mp h'))]

/-- the support of `x` lies in `χ ≤ m` for some `m` -/
theorem exists_bound (χ : Additive T →+ ℤ) (x : Lat T V) : ∃ m : ℤ, ∀ h, x h ≠ 0 → dg χ h ≤ m := by
  obtain ⟨m, hm⟩ := (x.finite_support.image (dg χ)).bddAbove
  exact ⟨m, fun h hh => hm ⟨h, hh, rfl⟩⟩

theorem res_eq_zero {χ : Additive T →+ ℤ} {c m : ℤ} {x : Lat T V} (hm : ∀ h, x h ≠ 0 → dg χ h ≤ m) {g : T} (hg : dg χ g + m < c) :
    res (half χ c) (tr g • x) = 0 := by
  ext h
  rw [zero_apply]
  by_cases hh : h ∈ half χ c
  · rw [res_apply_of_mem _ hh, tr_smul_apply]
    by_contra hne
    have h1 := hm _ hne
    have h2 : c ≤ dg χ h := hh
    rw [dg_mul, dg_inv] at h1
    omega
  · exact res_apply_of_notMem _ hh

/-- the functional `κ`, cut off to the half space `c ≤ χ` -/
def cut (χ : Additive T →+ ℤ) (c : ℤ) (κ : CharacterModule (Lat T V)) : CharacterModule (Lat T V) :=
  AddMonoidHom.comp (κ : Lat T V →+ QZ) (res (half χ c))

theorem cut_apply (χ : Additive T →+ ℤ) (c : ℤ) (κ : CharacterModule (Lat T V)) (x : Lat T V) : cut χ c κ x = κ (res (half χ c) x) := rfl

/-- the two halves -/
theorem cut_add_cut (χ : Additive T →+ ℤ) (κ : CharacterModule (Lat T V)) (x : Lat T V) : cut χ 0 κ x + cut (-χ) 1 κ x = κ x := by
  rw [cut_apply, cut_apply, ← map_add]
  congr 1
  ext h
  rw [add_apply]
  have h1 : h ∈ half (-χ) 1 ↔ h ∉ half χ 0 := by
    change 1 ≤ - dg χ h ↔ ¬ (0 ≤ dg χ h)
    omega
  by_cases hh : h ∈ half χ 0
  · rw [res_apply_of_mem _ hh, res_apply_of_notMem _ (fun h' => h1.mp h' hh), add_zero]
  · rw [res_apply_of_notMem _ hh, res_apply_of_mem _ (h1.mpr hh), zero_add]

/-- **Truncation**: if `κ` is local along `K ∩ ker χ`, then its restriction to a half space `c ≤ χ` is one-sided along `K`. -/
theorem cut_mem_OS {K : Subgroup T} {χ : Additive T →+ ℤ} {κ : CharacterModule (Lat T V)}
    (hκ : ∀ x, {h : T | h ∈ K ∧ dg χ h = 0 ∧ κ (tr h • x) ≠ 0}.Finite) (c : ℤ) : cut χ c κ ∈ OS (Lat T V) K χ := by
  intro x j
  obtain ⟨m, hm⟩ := x.exists_bound χ
  have hsub : {h : T | h ∈ K ∧ dg χ h ≤ j ∧ cut χ c κ (tr h • x) ≠ 0} ⊆
      ⋃ i ∈ Set.Icc (c - m) j, {h : T | h ∈ K ∧ dg χ h = i ∧ cut χ c κ (tr h • x) ≠ 0} := by
    intro h hh
    simp only [Set.mem_iUnion]
    refine ⟨dg χ h, ⟨?_, hh.2.1⟩, hh.1, rfl, hh.2.2⟩
    by_contra hlt
    exact hh.2.2 (by rw [cut_apply, res_eq_zero hm (by omega), map_zero])
  refine (Set.Finite.biUnion (Set.finite_Icc _ _) fun i _ => ?_).subset hsub
  rcases Set.eq_empty_or_nonempty {h : T | h ∈ K ∧ dg χ h = i ∧ cut χ c κ (tr h • x) ≠ 0} with he | ⟨h₀, hh₀⟩
  · rw [he]; exact Set.finite_empty
  refine ((hκ (res (half χ c) (tr h₀ • x))).image (· * h₀)).subset fun h hh => ?_
  have h1 : dg χ (h * h₀⁻¹) = 0 := by rw [dg_mul, dg_inv, hh.2.1, hh₀.2.1]; ring
  refine ⟨h * h₀⁻¹, ⟨K.mul_mem hh.1 (K.inv_mem hh₀.1), h1, ?_⟩, by simp⟩
  rw [← res_smul c h1, ← tr_mul_smul, inv_mul_cancel_right]
  exact hh.2.2

end Lat

end PC4933
