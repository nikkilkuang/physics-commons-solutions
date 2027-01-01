import PC4933.Codes
import Mathlib.Algebra.Homology.QuasiIso
import Mathlib.Algebra.Homology.ShortComplex.ModuleCat
import Mathlib.Algebra.Ring.NegOnePow

/-!
# Definitions, part 3: nondegenerate braided fusion complexes

[B] = arXiv:2610.40596v2.  `R = ℤT`; complexes of `R`-modules are chain complexes in mathlib's category of modules, with mathlib's homology
and quasi-isomorphisms.
-/

open Module CategoryTheory

noncomputable section

universe u

namespace PC4933

variable {T : Type u} [CommGroup T]

/-- the group `ℝ/ℤ` -/
abbrev RZ : Type := AddCircle (1 : ℝ)

/-- The dual module `D(M) = Hom_R(M̄, R_E)` ([B, before Definition 2.16]), where `R_E = R ⊗ E` is the module of finitely supported functions
`T → E`; `E = ℝ/ℤ` for real BFCs and `E = ℚ/ℤ` for rational BFCs.  The elements of `D(M)` are the additive maps `f : M → R_E` with `f(r m) = r̄ f(m)`, and
`(r f)(m) = r f(m)`. -/
abbrev DMod (E : Type) [AddCommGroup E] (T : Type u) [CommGroup T] (M : Type u) [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M] := M →ₛₗ[conj T] Lat T E

variable {E : Type} [AddCommGroup E]

/-- the dual `f^* : D(N) → D(M)` of a map `f : M → N`, precomposition with `f` -/
def DMod.map {M N : Type u} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M] [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N]
    (f : M →ₗ[MonoidAlgebra ℤ T] N) : DMod E T N →ₗ[MonoidAlgebra ℤ T] DMod E T M where
  toFun φ := φ.comp f
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

variable (T) in
/-- chain complexes `⋯ → F_{i+1} → F_i → F_{i-1} → ⋯`, `i ∈ ℤ`, of `ℤT`-modules -/
abbrev Cplx := ChainComplex (ModuleCat.{u} (MonoidAlgebra ℤ T)) ℤ

variable (E) in
/-- The dual complex ([B, Definition 2.16]): `D(F)_i = D(F_{-i})` with differential `(-1)^(i-1) d_{-(i-1)}^*`. -/
def dualComplex (F : Cplx T) : Cplx T where
  X i := ModuleCat.of _ (DMod E T (F.X (-i)))
  d i k := (i - 1).negOnePow • ModuleCat.ofHom (DMod.map (F.d (-k) (-i)).hom)
  shape i k h := by
    have h1 : F.d (-k) (-i) = 0 := F.shape _ _ (fun h2 => h (by
      change -i + 1 = -k at h2
      change k + 1 = i
      omega))
    rw [h1]
    have h2 : DMod.map (E := E) (T := T) (0 : F.X (-k) ⟶ F.X (-i)).hom = 0 := by
      refine LinearMap.ext fun φ => LinearMap.ext fun x => ?_
      change φ ((0 : F.X (-k) ⟶ F.X (-i)).hom x) = 0
      rw [ModuleCat.hom_zero, LinearMap.zero_apply, map_zero]
    rw [h2]; exact smul_zero _
  d_comp_d' i k l _ _ := by
    rw [Linear.units_smul_comp, Linear.comp_units_smul, ← ModuleCat.ofHom_comp]
    have h2 : (DMod.map (E := E) (T := T) (F.d (-l) (-k)).hom) ∘ₗ (DMod.map (F.d (-k) (-i)).hom) = 0 := by
      refine LinearMap.ext fun φ => LinearMap.ext fun x => ?_
      change φ ((F.d (-k) (-i)).hom ((F.d (-l) (-k)).hom x)) = 0
      have h3 : (F.d (-k) (-i)).hom ((F.d (-l) (-k)).hom x) = (F.d (-l) (-k) ≫ F.d (-k) (-i)).hom x := rfl
      rw [h3, F.d_comp_d, ModuleCat.hom_zero, LinearMap.zero_apply, map_zero]
    rw [h2]
    have h4 : ModuleCat.ofHom (0 : DMod E T (F.X (-i)) →ₗ[MonoidAlgebra ℤ T] DMod E T (F.X (-l))) = 0 := rfl
    rw [h4, smul_zero, smul_zero]

/-! ### Tame complexes -/

variable (T) in
/-- `R_n = R / n R = ℤ_n[T]`, as an `R`-module -/
abbrev Rn (n : ℕ) := MonoidAlgebra ℤ T ⧸ Ideal.span {(n : MonoidAlgebra ℤ T)}

/-- Tame complexes ([B, Definition 2.9]): either all `F_i` are finitely generated free `R_n`-modules, for one `n ≥ 1`, or `F` is bounded and all `F_i` are
finitely generated free `R`-modules. -/
def Tame (F : Cplx T) : Prop :=
  (∃ n : ℕ, 0 < n ∧ ∀ i, ∃ k : ℕ, Nonempty (F.X i ≃ₗ[MonoidAlgebra ℤ T] (Fin k → Rn T n))) ∨
  ((∃ N : ℤ, ∀ i, N < |i| → Subsingleton (F.X i)) ∧ ∀ i, ∃ k : ℕ, Nonempty (F.X i ≃ₗ[MonoidAlgebra ℤ T] (Fin k → MonoidAlgebra ℤ T)))

/-! ### Nondegenerate braided fusion complexes -/

variable (E T) in
/-- A nondegenerate tame braided fusion complex in three dimensions ([B, Definitions 2.1, 2.9, 2.16, 2.23]), real for `E = ℝ/ℤ`, rational for `E = ℚ/ℤ`
([B, Remark "Rational and real BFCs"]).  In [B] the braiding `λ` is moreover antisymmetric, and constant-alternating in degree zero.  This is not needed below, and is left out: the theorem holds for every
quasi-isomorphism `λ : F → D(F)`. -/
structure NondegBFC where
  /-- the fusion complex, a tame complex of `ℤT`-modules -/
  F : Cplx T
  tame : Tame F
  /-- the homology is concentrated in the degrees `0, -1, -2, -3`, ... -/
  exact_pos : ∀ i, 0 < i → F.ExactAt i
  exact_lt : ∀ i, i < -3 → F.ExactAt i
  /-- ... and its modules are finitely generated over `ℤ[T]`, and all their elements have finite order -/
  homology_fg : ∀ i, Module.Finite (MonoidAlgebra ℤ T) (F.homology i)
  homology_torsion : ∀ i (x : F.homology i), ∃ m : ℕ, 0 < m ∧ m • x = 0
  /-- the braiding -/
  lam : F ⟶ dualComplex E F
  /-- nondegeneracy: `H_0(F) = 0` and `λ` is a quasi-isomorphism -/
  exact_zero : F.ExactAt 0
  quasiIso : QuasiIso lam

end PC4933
