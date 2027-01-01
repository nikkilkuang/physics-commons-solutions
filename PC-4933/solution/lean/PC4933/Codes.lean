import PC4933.Defs
import Mathlib.LinearAlgebra.Finsupp.Defs
import Mathlib.LinearAlgebra.Quotient.Basic

/-!
# Definitions, part 2: translation-invariant Pauli stabilizer codes and their point-like sectors

`T ≅ ℤ³` is the translation group, `P₀` the finite abelian group of Pauli operators of one unit cell modulo phases, with the commutation
form `ω₀ : P₀ × P₀ → ℚ/ℤ` (`p q = e^{2πi ω₀(p,q)} q p`).  Finitely supported Pauli operators modulo phases are the elements of `Lat T P₀`.
The small lemmas next to the definitions show how translations act.
-/

open Module

noncomputable section

set_option linter.unusedSectionVars false

namespace PC4933

variable {T : Type*} [CommGroup T]

/-! ### Finitely supported functions on the lattice -/

/-- `Lat T V`: finitely supported functions `T → V` with the translation action `(g x)(h) = x(g⁻¹ h)` (see `Lat.tr_smul_apply`) -/
def Lat (T V : Type*) [AddCommGroup V] := T →₀ V

variable {V : Type*} [AddCommGroup V]

instance : AddCommGroup (Lat T V) := inferInstanceAs (AddCommGroup (T →₀ V))
instance : FunLike (Lat T V) T V := inferInstanceAs (FunLike (T →₀ V) T V)

variable (T V) in
/-- translation of finitely supported functions -/
def shift : T →* Module.End ℤ (T →₀ V) where
  toFun g := Finsupp.lmapDomain V ℤ (g * ·)
  map_one' := by
    refine LinearMap.ext fun x => ?_
    change Finsupp.mapDomain (1 * ·) x = x
    simp only [one_mul]; exact Finsupp.mapDomain_id
  map_mul' g h := by
    refine LinearMap.ext fun x => ?_
    change Finsupp.mapDomain (g * h * ·) x = Finsupp.mapDomain (g * ·) (Finsupp.mapDomain (h * ·) x)
    rw [← Finsupp.mapDomain_comp]; congr 1; funext a; exact mul_assoc _ _ _

instance : Module (MonoidAlgebra ℤ T) (Lat T V) := Module.compHom (T →₀ V) (MonoidAlgebra.lift ℤ (Module.End ℤ (T →₀ V)) T (shift T V)).toRingHom

namespace Lat

theorem tr_smul_def (g : T) (x : Lat T V) : tr g • x = (Finsupp.mapDomain (g * ·) (x : T →₀ V) : T →₀ V) := by
  change (MonoidAlgebra.lift ℤ (Module.End ℤ (T →₀ V)) T (shift T V)) (MonoidAlgebra.of ℤ T g) x = _
  rw [MonoidAlgebra.lift_of]; rfl

@[simp] theorem tr_smul_apply (g : T) (x : Lat T V) (h : T) : (tr g • x) h = x (g⁻¹ * h) := by
  rw [tr_smul_def]
  conv_lhs => rw [← mul_inv_cancel_left g h]
  exact Finsupp.mapDomain_apply_of_injective (mul_right_injective g) _ _

@[ext] theorem ext {x y : Lat T V} (h : ∀ a, x a = y a) : x = y := Finsupp.ext h

@[simp] theorem add_apply (x y : Lat T V) (h : T) : (x + y) h = x h + y h := rfl
@[simp] theorem zero_apply (h : T) : (0 : Lat T V) h = 0 := rfl

theorem finite_support (x : Lat T V) : {h : T | x h ≠ 0}.Finite := Finsupp.hasFiniteSupport (x : T →₀ V)

end Lat

/-! ### Functionals -/

/-- the automorphism `g ↦ g⁻¹` of the group ring -/
def conj (T : Type*) [CommGroup T] : MonoidAlgebra ℤ T →+* MonoidAlgebra ℤ T :=
  MonoidAlgebra.mapDomainRingHom ℤ (invMonoidHom : T →* T)

theorem conj_tr (g : T) : conj T (tr g) = tr g⁻¹ := by
  change MonoidAlgebra.mapDomainRingHom ℤ (invMonoidHom : T →* T) (MonoidAlgebra.single g 1) = _
  rw [MonoidAlgebra.mapDomainRingHom_apply, MonoidAlgebra.mapDomain_single]; rfl

/-- `Dual N`: functionals `N → ℚ/ℤ` with the contragredient action `(g φ)(y) = φ(g⁻¹ y)` of translations -/
def Dual (N : Type*) [AddCommGroup N] := N →+ QZ

variable {N N' : Type*} [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N] [AddCommGroup N'] [Module (MonoidAlgebra ℤ T) N']

instance : AddCommGroup (Dual N) := inferInstanceAs (AddCommGroup (N →+ QZ))
instance : FunLike (Dual N) N QZ := inferInstanceAs (FunLike (N →+ QZ) N QZ)
instance : AddMonoidHomClass (Dual N) N QZ := inferInstanceAs (AddMonoidHomClass (N →+ QZ) N QZ)
instance : Module (MonoidAlgebra ℤ T) (Dual N) := Module.compHom (CharacterModule N) (conj T)

/-- a functional as an element of `Dual N` -/
def toDual (φ : N →+ QZ) : Dual N := φ

theorem Dual.tr_smul_apply (g : T) (φ : Dual N) (y : N) : (tr g • φ) y = φ (tr g⁻¹ • y) := by
  have h : (tr g • φ : Dual N) y = φ (conj T (tr g) • y) := rfl
  rw [h, conj_tr]

theorem Dual.ext {φ ψ : Dual N} (h : ∀ y, φ y = ψ y) : φ = ψ := DFunLike.ext _ _ h

theorem tr_smul_comm (g : T) (r : MonoidAlgebra ℤ T) (y : N) : tr g • r • y = r • tr g • y := smul_comm _ _ _

/-- an additive map that commutes with translations is linear over the group ring -/
def linOfTr (f : N →+ N') (h : ∀ (g : T) (x : N), f (tr g • x) = tr g • f x) : N →ₗ[MonoidAlgebra ℤ T] N' where
  toFun := f
  map_add' := map_add f
  map_smul' := fun r x => by
    change f (r • x) = r • f x
    induction r using MonoidAlgebra.induction_on with
    | of g => exact h g x
    | add r s hr hs => rw [add_smul, map_add, hr, hs, add_smul]
    | smul z r hr => rw [smul_assoc, map_zsmul, hr, smul_assoc]

variable (T N) in
/-- functionals `ξ : N → ℚ/ℤ` that are local in all directions (`ξ (g y) ≠ 0` for only finitely many `g ∈ T`, for every `y`), with the
contragredient action `(g ξ)(y) = ξ(g⁻¹ y)` -/
def LocDual : Submodule (MonoidAlgebra ℤ T) (Dual N) where
  carrier := {ξ | ∀ y : N, {g : T | ξ (tr g • y) ≠ 0}.Finite}
  zero_mem' := fun y => Set.finite_empty.subset fun h hh => absurd rfl hh
  add_mem' := fun {φ ψ} hφ hψ y => by
    refine ((hφ y).union (hψ y)).subset fun h hh => ?_
    by_contra hne
    simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at hne
    exact hh (by
      change φ (tr h • y) + ψ (tr h • y) = 0
      exact (congrArg₂ (· + ·) hne.1 hne.2).trans (add_zero 0))
  smul_mem' := fun r φ hφ y => by
    refine (hφ (conj T r • y)).subset fun h hh => ?_
    change φ (tr h • conj T r • y) ≠ 0
    rw [tr_smul_comm]; exact hh

/-! ### Pauli codes -/

variable {P₀ : Type*} [AddCommGroup P₀]

/-- the commutation phase of two finitely supported Pauli operators: the sum of the phases at all sites -/
def comm (ω₀ : P₀ →+ P₀ →+ QZ) (p q : Lat T P₀) : QZ := ∑ᶠ h : T, ω₀ (p h) (q h)

variable (T P₀) in
/-- A translation-invariant Pauli stabilizer code whose stabilizer group `L` (modulo phases) is its own commutant, `L = L^⊥`. -/
structure PauliCode where
  /-- the commutation form of the Pauli operators of one unit cell -/
  ω₀ : P₀ →+ P₀ →+ QZ
  alt : ∀ x, ω₀ x x = 0
  nondeg : ∀ x, (∀ y, ω₀ x y = 0) → x = 0
  /-- the stabilizers; `Submodule` means that `L` is a subgroup that is invariant under translations -/
  L : Submodule (MonoidAlgebra ℤ T) (Lat T P₀)
  /-- `L = L^⊥`: a finitely supported Pauli operator that commutes with all stabilizers is a stabilizer, and stabilizers commute -/
  lagrangian : ∀ p, p ∈ L ↔ ∀ l ∈ L, comm ω₀ l p = 0

section comm

variable (ω₀ : P₀ →+ P₀ →+ QZ)

theorem comm_finite (p q : Lat T P₀) : (Function.support fun h : T => ω₀ (p h) (q h)).Finite :=
  p.finite_support.subset fun h hh hp => hh (by
    change ω₀ (p h) (q h) = 0
    rw [show p h = 0 from hp, map_zero, AddMonoidHom.zero_apply])

theorem comm_add_left (p p' q : Lat T P₀) : comm ω₀ (p + p') q = comm ω₀ p q + comm ω₀ p' q := by
  unfold comm
  rw [← finsum_add_distrib (comm_finite ω₀ p q) (comm_finite ω₀ p' q)]
  exact finsum_congr fun h => by rw [Lat.add_apply, map_add, AddMonoidHom.add_apply]

theorem comm_add_right (p q q' : Lat T P₀) : comm ω₀ p (q + q') = comm ω₀ p q + comm ω₀ p q' := by
  unfold comm
  rw [← finsum_add_distrib (comm_finite ω₀ p q) (comm_finite ω₀ p q')]
  exact finsum_congr fun h => by rw [Lat.add_apply, map_add]

/-- translation invariance -/
theorem comm_tr (g : T) (p q : Lat T P₀) : comm ω₀ (tr g • p) (tr g • q) = comm ω₀ p q := by
  unfold comm
  rw [← finsum_comp_equiv (Equiv.mulLeft g⁻¹) (f := fun h : T => ω₀ (p h) (q h))]
  exact finsum_congr fun h => by rw [Lat.tr_smul_apply, Lat.tr_smul_apply]; rfl

theorem comm_tr_left (g : T) (p q : Lat T P₀) : comm ω₀ (tr g • p) q = comm ω₀ p (tr g⁻¹ • q) := by
  rw [← comm_tr ω₀ g⁻¹, ← tr_mul_smul, inv_mul_cancel, tr_one_smul]

/-- locality: a finitely supported operator commutes with all but finitely many translates of another one -/
theorem comm_local (p q : Lat T P₀) : {g : T | comm ω₀ (tr g • p) q ≠ 0}.Finite := by
  refine ((p.finite_support.prod q.finite_support).image (fun x : T × T => x.2 * x.1⁻¹)).subset fun g hg => ?_
  have h1 : ∃ h, ω₀ ((tr g • p) h) (q h) ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hg (finsum_eq_zero_of_forall_eq_zero hall)
  obtain ⟨h, hh⟩ := h1
  rw [Lat.tr_smul_apply] at hh
  refine ⟨(g⁻¹ * h, h), ⟨?_, ?_⟩, by simp⟩
  · intro h0
    exact hh (by rw [show p (g⁻¹ * h) = 0 from h0, map_zero, AddMonoidHom.zero_apply])
  · intro h0
    exact hh (by rw [show q h = 0 from h0, map_zero])

end comm

attribute [irreducible] comm

namespace PauliCode

variable (c : PauliCode T P₀)

/-- the violation pattern (syndrome) of a finitely supported operator `p`: the functional `l ↦ ω(l, p)` on the stabilizers -/
def synd (p : Lat T P₀) : Dual c.L :=
  toDual (AddMonoidHom.mk' (fun l : c.L => comm c.ω₀ l p) (fun _ _ => comm_add_left _ _ _ _))

theorem synd_apply (p : Lat T P₀) (l : c.L) : c.synd p l = comm c.ω₀ l p := rfl

theorem synd_local (p : Lat T P₀) : c.synd p ∈ LocDual T c.L := fun l =>
  (comm_local c.ω₀ l p).subset fun g hg => by
    have h : c.synd p (tr g • l) = comm c.ω₀ (tr g • (l : Lat T P₀)) p := rfl
    change comm c.ω₀ (tr g • (l : Lat T P₀)) p ≠ 0
    rw [← h]; exact hg

/-- Point-like excitations are described by their syndromes: functionals on the stabilizers, with only finitely many violated translates of every
stabilizer, i.e. by the elements of `L^* = LocDual T L`.  `creat p` is the excitation created by the operator `p`. -/
def creat : Lat T P₀ →ₗ[MonoidAlgebra ℤ T] LocDual T c.L :=
  linOfTr (AddMonoidHom.mk' (fun p => ⟨c.synd p, c.synd_local p⟩) (fun p q => Subtype.ext (Dual.ext fun l => comm_add_right _ _ _ _)))
    (fun g p => Subtype.ext (Dual.ext fun l => by
      change c.synd (tr g • p) l = (tr g • c.synd p) l
      rw [Dual.tr_smul_apply, synd_apply, synd_apply]
      change _ = comm c.ω₀ (tr g⁻¹ • (l : Lat T P₀)) p
      rw [comm_tr_left, inv_inv]))

theorem creat_apply (p : Lat T P₀) (l : c.L) : (c.creat p : Dual c.L) l = comm c.ω₀ l p := rfl

/-- The module of point-like superselection sectors: excitations modulo those created by finitely supported operators, `S = L^* / P`.
The translation group acts on `L^*` by `(g ξ)(l) = ξ(g⁻¹ l)`. -/
abbrev Sectors := LocDual T c.L ⧸ LinearMap.range c.creat

end PauliCode

end PC4933
