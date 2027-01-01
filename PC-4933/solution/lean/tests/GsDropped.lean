import GsMatrices
import Mathlib.Algebra.Star.Prod
import Mathlib.Algebra.Star.StarAlgHom

/-!
R22, test 3: the axioms `span` and `indep` of `PauliSystem`, and the phases in `Stabilizers.mul`, cannot be dropped.
-/

open PC4933 ComplexConjugate Module Matrix

noncomputable section

set_option linter.unusedSectionVars false

namespace R22

/-- without `span`: two copies of one qubit, `W(p) = (M(p), M(p))`.  All other axioms hold, the stabilizers `{1, Z}` satisfy `L = L^⊥`, but there are two states with the value `1` on them. -/
theorem span_needed : ∃ W : ZMod 2 × (ZMod 2 →+ QZ) → Matrix (ZMod 2) (ZMod 2) ℂ × Matrix (ZMod 2) (ZMod 2) ℂ,
    (∀ p, star (W p) * W p = 1) ∧ (∀ p, W p * star (W p) = 1) ∧ (∀ p q, ∃ z : ℂ, ‖z‖ = 1 ∧ W p * W q = z • W (p + q)) ∧ (∀ p q, W p * W q = ex (om p q) • (W q * W p)) ∧
    LinearIndependent ℂ W ∧ (∀ p, p ∈ Lv (0 : ZMod 2) ↔ ∀ l ∈ Lv (0 : ZMod 2), om l p = 0) ∧
    (∀ l ∈ Lv (0 : ZMod 2), ∀ m ∈ Lv (0 : ZMod 2), W l * W m = W (l + m)) ∧
    ∃ φ φ' : Matrix (ZMod 2) (ZMod 2) ℂ × Matrix (ZMod 2) (ZMod 2) ℂ →ₗ[ℂ] ℂ, IsState φ ∧ IsState φ' ∧ (∀ l ∈ Lv (0 : ZMod 2), φ (W l) = 1) ∧ (∀ l ∈ Lv (0 : ZMod 2), φ' (W l) = 1) ∧ φ ≠ φ' := by
  have h1 : ∀ l ∈ Lv (0 : ZMod 2), vec 0 (M l) = 1 := fun l hl => by
    rw [vec_apply, M_apply, (mem_Lv.mp hl).1, add_zero, ite_eq_left rfl, map_zero, ex_zero]
  refine ⟨fun p => (M p, M p), fun p => Prod.ext (star_M_mul p) (star_M_mul p), fun p => Prod.ext ((matSystem _).mul_star_self p) ((matSystem _).mul_star_self p),
    fun p q => ⟨_, norm_ex _, Prod.ext (M_mul p q) (M_mul p q)⟩, fun p q => Prod.ext ((matSystem _).comm p q) ((matSystem _).comm p q), ?_, lagrangian, ?_,
    (vec 0).comp (LinearMap.fst ℂ _ _), (vec 0).comp (LinearMap.snd ℂ _ _), ?_, ?_, h1, h1, ?_⟩
  · exact LinearIndependent.of_comp (LinearMap.fst ℂ _ _) (matSystem (ZMod 2)).indep
  · intro l hl m hm
    have h : M l * M m = M (l + m) := by rw [M_mul, (mem_Lv.mp hm).1, map_zero, ex_zero, one_smul]
    exact Prod.ext h h
  · exact ⟨(isState_vec 0).one, fun a => (isState_vec 0).nonneg a.1⟩
  · exact ⟨(isState_vec 0).one, fun a => (isState_vec 0).nonneg a.2⟩
  · intro h
    have h2 := LinearMap.congr_fun h (1, 0)
    have h3 : vec (0 : ZMod 2) 1 = vec 0 0 := h2
    rw [(isState_vec 0).one, map_zero] at h3
    exact one_ne_zero h3

/-- without `indep`: `P = ZMod 2` with `ω = 0` and `A = ℂ`, `W = 1`.  All other axioms hold, there are no stabilizers and there is exactly one state, but `L = ⊥ ≠ L^⊥ = P`.
(If `ω` is nondegenerate, as for a `PauliCode`, and `A ≠ 0`, `indep` follows from the other axioms: `indep_of_nondeg`.) -/
theorem indep_needed : ∃ W : ZMod 2 → ℂ,
    (∀ p, star (W p) * W p = 1) ∧ (∀ p, W p * star (W p) = 1) ∧ (∀ p q, ∃ z : ℂ, ‖z‖ = 1 ∧ W p * W q = z • W (p + q)) ∧ (∀ p q, W p * W q = ex ((fun _ _ => 0 : ZMod 2 → ZMod 2 → QZ) p q) • (W q * W p)) ∧
    ⊤ ≤ Submodule.span ℂ (Set.range W) ∧ (∃! φ : ℂ →ₗ[ℂ] ℂ, IsState φ ∧ ∀ l ∈ (⊥ : AddSubgroup (ZMod 2)), φ (W l) = 1) ∧
    ¬ ∀ p, p ∈ (⊥ : AddSubgroup (ZMod 2)) ↔ ∀ l ∈ (⊥ : AddSubgroup (ZMod 2)), (fun _ _ => 0 : ZMod 2 → ZMod 2 → QZ) l p = 0 := by
  refine ⟨fun _ => 1, fun _ => by rw [star_one, one_mul], fun _ => by rw [star_one, one_mul], fun _ _ => ⟨1, norm_one, by rw [one_smul, one_mul]⟩, fun _ _ => by rw [ex_zero, one_smul], ?_, ?_, ?_⟩
  · intro z _
    rw [← mul_one z, ← smul_eq_mul]
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨0, rfl⟩)
  · refine ⟨LinearMap.id, ⟨⟨rfl, fun a => ?_⟩, fun _ _ => rfl⟩, fun φ hφ => LinearMap.ext_ring hφ.1.one⟩
    have h : (LinearMap.id : ℂ →ₗ[ℂ] ℂ) (star a * a) = ((Complex.normSq a : ℝ) : ℂ) := (Complex.normSq_eq_conj_mul_self).symm
    rw [h, Complex.ofReal_re, Complex.ofReal_im]
    exact ⟨Complex.normSq_nonneg a, rfl⟩
  · intro h
    exact one_ne_zero (AddSubgroup.mem_bot.mp ((h 1).mpr fun _ _ => rfl))

end R22

#print axioms R22.span_needed
#print axioms R22.indep_needed
