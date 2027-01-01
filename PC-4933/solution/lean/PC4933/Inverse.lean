import PC4933.Lat
import Mathlib.Algebra.Polynomial.Module.AEval
import Mathlib.Algebra.Module.Injective
import Mathlib.RingTheory.Filtration
import Mathlib.RingTheory.Polynomial.Basic

/-!
# One-sided functionals extend

`N ⊂ F` abelian groups with an endomorphism `σ`.  A functional `φ` on `N` with `φ(σ^k y) = 0` for all large `k` (for every `y`)
extends to such a functional on `F`.  Equivalently, the `ℤ[X]`-module of inverse polynomials with coefficients in `ℚ/ℤ` is injective.
The proof uses Baer's criterion and the lemma of Artin and Rees.
-/

open Module Polynomial

noncomputable section

namespace PC4933

/-- the shift `(X h)(k) = h(k+1)` on finitely supported sequences in `ℚ/ℤ` -/
def sh : Module.End ℤ (ℕ →₀ QZ) := Finsupp.lcomapDomain Nat.succ Nat.succ_injective

/-- inverse polynomials with coefficients in `ℚ/ℤ` -/
abbrev Inv := Module.AEval' sh

/-- the coefficients -/
def cf (e : Inv) (k : ℕ) : QZ := ((Module.AEval'.of sh).symm e) k

theorem cf_add (e e' : Inv) (k : ℕ) : cf (e + e') k = cf e k + cf e' k := by unfold cf; rw [map_add]; rfl
theorem cf_zero (k : ℕ) : cf 0 k = 0 := by unfold cf; rw [map_zero]; rfl
theorem cf_X_smul (e : Inv) (k : ℕ) : cf ((X : ℤ[X]) • e) k = cf e (k + 1) := by
  unfold cf
  obtain ⟨h, rfl⟩ := (Module.AEval'.of sh).surjective e
  rw [Module.AEval'.X_smul_of, LinearEquiv.symm_apply_apply, LinearEquiv.symm_apply_apply]; rfl
theorem cf_C_smul (z : ℤ) (e : Inv) (k : ℕ) : cf ((C z : ℤ[X]) • e) k = z • cf e k := by
  unfold cf
  have : (C z : ℤ[X]) • e = z • e := by rw [← algebraMap_eq, algebraMap_smul]
  rw [this, map_zsmul]; rfl
theorem cf_ext {e e' : Inv} (h : ∀ k, cf e k = cf e' k) : e = e' :=
  (Module.AEval'.of sh).symm.injective (Finsupp.ext h)
theorem cf_X_pow_smul (e : Inv) (i k : ℕ) : cf ((X ^ i : ℤ[X]) • e) k = cf e (k + i) := by
  induction i generalizing k with
  | zero => rw [pow_zero, one_smul, add_zero]
  | succ i ih => rw [pow_succ', mul_smul, cf_X_smul, ih]; congr 1; ring
theorem cf_finite (e : Inv) : ∃ K, ∀ k, K ≤ k → cf e k = 0 := by
  obtain ⟨B, hB⟩ := (Finsupp.hasFiniteSupport ((Module.AEval'.of sh).symm e)).bddAbove
  refine ⟨B + 1, fun k hk => ?_⟩
  by_contra hne
  have := hB hne
  omega

/-- inverse polynomials from a function with bounded support -/
theorem exists_cf (a : ℕ → QZ) (K : ℕ) (h : ∀ k, K ≤ k → a k = 0) : ∃ e : Inv, ∀ k, cf e k = a k := by
  have hfin : (Function.support a).Finite := (Set.finite_lt_nat K).subset fun k hk => by
    by_contra hlt
    exact hk (h k (not_lt.mp hlt))
  refine ⟨Module.AEval'.of sh (Finsupp.ofSupportFinite a hfin), fun k => ?_⟩
  unfold cf
  rw [LinearEquiv.symm_apply_apply]; rfl

/-- the submodule of inverse polynomials of degree `< K` -/
def InvLt (K : ℕ) : Submodule ℤ[X] Inv where
  carrier := {e | ∀ k, K ≤ k → cf e k = 0}
  zero_mem' := fun k _ => cf_zero k
  add_mem' := fun {e e'} h h' k hk => by rw [cf_add, h k hk, h' k hk, add_zero]
  smul_mem' := fun p e h => by
    induction p using Polynomial.induction_on' with
    | add p q hp hq => intro k hk; rw [add_smul, cf_add, hp k hk, hq k hk, add_zero]
    | monomial n z =>
      intro k hk
      rw [← C_mul_X_pow_eq_monomial, mul_smul, cf_C_smul, cf_X_pow_smul, h _ (by omega), smul_zero]

theorem fg_le_InvLt (M : Submodule ℤ[X] Inv) (h : M.FG) : ∃ K, M ≤ InvLt K := by
  obtain ⟨s, rfl⟩ := h
  choose K hK using cf_finite
  refine ⟨s.sup K, Submodule.span_le.mpr fun e he k hk => hK e k ?_⟩
  exact (Finset.le_sup (f := K) he).trans hk

/-- The inverse polynomials with coefficients in `ℚ/ℤ` satisfy Baer's criterion. -/
theorem baer_Inv : Module.Baer ℤ[X] Inv := by
  intro I g
  -- `φ₀ y = (g y)(0)`, and `(g y)(k) = φ₀ (X ^ k y)`
  let φ₀ : I →+ QZ := AddMonoidHom.mk' (fun y => cf (g y) 0) (fun x y => by rw [map_add, cf_add])
  have hφ₀ : ∀ (y : I) (k : ℕ), cf (g y) k = φ₀ ((X ^ k : ℤ[X]) • y) := by
    intro y k
    change _ = cf (g _) 0
    rw [map_smul, cf_X_pow_smul, zero_add]
  obtain ⟨K, hK⟩ := fg_le_InvLt (LinearMap.range g) (LinearMap.range_eq_map g ▸ (IsNoetherian.noetherian (⊤ : Submodule ℤ[X] I)).map g)
  obtain ⟨c, hc⟩ := Ideal.exists_pow_inf_eq_pow_smul (Ideal.span {(X : ℤ[X])}) (I : Submodule ℤ[X] ℤ[X])
  -- `φ₀` vanishes on `I ∩ (X ^ (c + K))`
  have hvan : ∀ (y : I) (q : ℤ[X]), (y : ℤ[X]) = X ^ (c + K) * q → φ₀ y = 0 := by
    intro y q hy
    have h1 : (y : ℤ[X]) ∈ (Ideal.span {(X : ℤ[X])}) ^ (c + K) • (⊤ : Submodule ℤ[X] ℤ[X]) ⊓ (I : Submodule ℤ[X] ℤ[X]) := by
      refine ⟨?_, y.2⟩
      rw [hy, Ideal.span_singleton_pow]
      exact Submodule.smul_mem_smul (Ideal.mem_span_singleton_self _) Submodule.mem_top
    rw [hc (c + K) (by omega), show c + K - c = K by omega, Ideal.span_singleton_pow, Submodule.ideal_span_singleton_smul] at h1
    obtain ⟨z, hz, hz'⟩ := (Submodule.mem_smul_pointwise_iff_exists _ _ _).mp h1
    have h2 : y = (X ^ K : ℤ[X]) • (⟨z, hz.2⟩ : I) := Subtype.ext hz'.symm
    rw [h2, ← hφ₀]
    exact hK ⟨_, rfl⟩ K le_rfl
  -- extend to `ℤ[X]`, with value 0 on `(X ^ (c + K))`
  obtain ⟨ψ, hψ⟩ := exists_lift (A := I × ℤ[X]) (B := ℤ[X])
    ((I.subtype.toAddMonoidHom).coprod (AddMonoidHom.mulLeft (X ^ (c + K) : ℤ[X]))) (φ₀.comp (AddMonoidHom.fst I ℤ[X])) (by
      rintro ⟨y, q⟩ h
      have h1 : (y : ℤ[X]) + X ^ (c + K) * q = 0 := h
      exact hvan y (-q) (by rw [mul_neg]; exact eq_neg_of_add_eq_zero_left h1))
  have hψI : ∀ y : I, ψ y = φ₀ y := fun y => by
    have h := hψ (y, 0)
    change ψ ((y : ℤ[X]) + X ^ (c + K) * 0) = φ₀ y at h
    rwa [mul_zero, add_zero] at h
  have hψX : ∀ q : ℤ[X], ψ (X ^ (c + K) * q) = 0 := fun q => by
    have h := hψ (0, q)
    change ψ (((0 : I) : ℤ[X]) + X ^ (c + K) * q) = φ₀ 0 at h
    rwa [ZeroMemClass.coe_zero, zero_add, map_zero] at h
  obtain ⟨e, he⟩ := exists_cf (fun k => ψ (X ^ k)) (c + K) (fun k hk => by
    obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le hk
    rw [pow_add]; exact hψX _)
  -- `(p e)(k) = ψ (X ^ k p)`
  have hpe : ∀ (p : ℤ[X]) (k : ℕ), cf (p • e) k = ψ (X ^ k * p) := by
    intro p
    induction p using Polynomial.induction_on' with
    | add p q hp hq => intro k; rw [add_smul, cf_add, hp, hq, mul_add, map_add]
    | monomial n z =>
      intro k
      rw [← C_mul_X_pow_eq_monomial, mul_smul, cf_C_smul, cf_X_pow_smul, he, ← map_zsmul]
      congr 1
      rw [pow_add, zsmul_eq_mul, ← C_eq_intCast, Int.cast_id]; ring
  refine ⟨LinearMap.toSpanSingleton ℤ[X] Inv e, fun p hp => cf_ext fun k => ?_⟩
  rw [LinearMap.toSpanSingleton_apply, hpe, hφ₀, ← hψI]; rfl

/-- **One-sided functionals extend.** -/
theorem exists_onesided_extension {N F : Type*} [AddCommGroup N] [AddCommGroup F] (σ : N →+ N) (σ' : F →+ F) (i : N →+ F)
    (hi : Function.Injective i) (hc : ∀ y, i (σ y) = σ' (i y)) (φ : N →+ QZ) (hφ : ∀ y, ∃ K, ∀ k, K ≤ k → φ (σ^[k] y) = 0) :
    ∃ ψ : F →+ QZ, (∀ y, ψ (i y) = φ y) ∧ ∀ x, ∃ K, ∀ k, K ≤ k → ψ (σ'^[k] x) = 0 := by
  let s : Module.End ℤ N := σ.toIntLinearMap
  let s' : Module.End ℤ F := σ'.toIntLinearMap
  -- the inclusion as a map of `ℤ[X]`-modules
  let i' : Module.AEval' s →ₗ[ℤ[X]] Module.AEval' s' := LinearMap.ofAEval s ((Module.AEval'.of s').toLinearMap ∘ₗ i.toIntLinearMap)
    (fun y => by
      change Module.AEval'.of s' (i (σ y)) = (X : ℤ[X]) • Module.AEval'.of s' (i y)
      rw [hc, Module.AEval'.X_smul_of]; rfl)
  have hi' : ∀ y, i' (Module.AEval'.of s y) = Module.AEval'.of s' (i y) := fun y => rfl
  have hi'inj : Function.Injective i' := by
    intro a b hab
    obtain ⟨a, rfl⟩ := (Module.AEval'.of s).surjective a
    obtain ⟨b, rfl⟩ := (Module.AEval'.of s).surjective b
    rw [hi', hi'] at hab
    exact congrArg _ (hi ((Module.AEval'.of s').injective hab))
  -- `φ` as a map to the inverse polynomials
  choose e he using fun y => exists_cf (fun k => φ (σ^[k] y)) _ (hφ y).choose_spec
  let f : N →ₗ[ℤ] Inv := (AddMonoidHom.mk' e (fun x y => cf_ext fun k => by
    rw [cf_add, he, he, he, iterate_map_add, map_add])).toIntLinearMap
  let g : Module.AEval' s →ₗ[ℤ[X]] Inv := LinearMap.ofAEval s f (fun y => cf_ext fun k => by
    change cf (e (σ y)) k = cf ((X : ℤ[X]) • e y) k
    rw [cf_X_smul, he, he, Function.iterate_succ_apply])
  have hg : ∀ y, g (Module.AEval'.of s y) = e y := fun y => rfl
  obtain ⟨h, hh⟩ := baer_Inv.extension_property i' hi'inj g
  -- the extension
  let ψ : F →+ QZ := AddMonoidHom.mk' (fun x => cf (h (Module.AEval'.of s' x)) 0) (fun x y => by rw [map_add, map_add, cf_add])
  have hψ : ∀ x k, ψ (σ'^[k] x) = cf (h (Module.AEval'.of s' x)) k := by
    intro x k
    change cf (h (Module.AEval'.of s' (σ'^[k] x))) 0 = _
    have h1 : Module.AEval'.of s' (σ'^[k] x) = (X ^ k : ℤ[X]) • Module.AEval'.of s' x := by
      induction k with
      | zero => rw [pow_zero, one_smul]; rfl
      | succ k ih => rw [Function.iterate_succ_apply', pow_succ', mul_smul, ← ih, Module.AEval'.X_smul_of]; rfl
    rw [h1, map_smul, cf_X_pow_smul, zero_add]
  refine ⟨ψ, fun y => ?_, fun x => ?_⟩
  · change cf (h (Module.AEval'.of s' (i y))) 0 = φ y
    rw [← hi', ← LinearMap.comp_apply, hh, hg, he]; rfl
  · obtain ⟨K, hK⟩ := cf_finite (h (Module.AEval'.of s' x))
    exact ⟨K, fun k hk => by rw [hψ, hK k hk]⟩

end PC4933
