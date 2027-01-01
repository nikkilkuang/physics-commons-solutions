import GsBasics
import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.ToLin
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

/-!
R22, test 2: the algebra of all matrices on finitely many qudits is a `PauliSystem`; the theorem gives the known answers for explicit codes, with explicit vector states.

`G` is the finite abelian group of the configurations (`ℤ_2` for a qubit, `ℤ_2 × ℤ_2` for two qubits, ...), `Matrix G G ℂ` are all operators on the Hilbert space with the basis `|g⟩`, and
`W(x, χ) |h⟩ = exp(2πi χ(h)) |h + x⟩` (`X`- and `Z`-type operators).
-/

open PC4933 ComplexConjugate Module Matrix

noncomputable section

set_option linter.unusedSectionVars false

namespace R22

/-! ### `indep` follows from the other axioms if `ω` is nondegenerate -/

theorem indep_of_nondeg {P : Type*} [AddCommGroup P] {ω : P → P → QZ} {A : Type*} [Ring A] [Algebra ℂ A] (W : P → A) (h0 : ∀ p, W p ≠ 0) (hreg : ∀ r a, a * W r = 0 → a = 0)
    (comm : ∀ p q, W p * W q = ex (ω p q) • (W q * W p)) (nondeg : ∀ p q, (∀ r, ω r p = ω r q) → p = q) : LinearIndependent ℂ W := by
  classical
  rw [linearIndependent_iff']
  intro s
  induction s using Finset.induction_on with
  | empty => intro _ _ i hi; exact absurd hi (Finset.notMem_empty i)
  | insert p₀ s hp₀ ih =>
    intro c hc
    have h1 : ∀ p ∈ s, c p = 0 := by
      intro p hp
      have hne : p ≠ p₀ := fun h => hp₀ (h ▸ hp)
      obtain ⟨r, hr⟩ : ∃ r, ω r p ≠ ω r p₀ := by
        by_contra hno; push Not at hno; exact hne (nondeg _ _ hno)
      -- `W_r a - ex(ω(r, p₀)) a W_r` for `a = Σ c_p W_p = 0`
      have h2 : ∑ q ∈ s, (c q * (ex (ω r q) - ex (ω r p₀))) • W q = 0 := by
        refine hreg r _ ?_
        have h3 : W r * (∑ q ∈ insert p₀ s, c q • W q) - (ex (ω r p₀) • ∑ q ∈ insert p₀ s, c q • W q) * W r = 0 := by rw [hc, mul_zero, smul_zero, zero_mul, sub_zero]
        rw [Finset.mul_sum, Finset.smul_sum, Finset.sum_mul, ← Finset.sum_sub_distrib, Finset.sum_insert hp₀] at h3
        have h4 : ∀ q, W r * c q • W q - (ex (ω r p₀) • c q • W q) * W r = ((c q * (ex (ω r q) - ex (ω r p₀))) • W q) * W r := fun q => by
          rw [mul_smul_comm, comm r q, smul_smul, smul_smul, smul_mul_assoc, smul_mul_assoc, ← sub_smul]; congr 1; ring
        rw [h4, sub_self, mul_zero, zero_smul, zero_mul, zero_add, Finset.sum_congr rfl fun q _ => h4 q, ← Finset.sum_mul] at h3
        exact h3
      have h5 := ih _ h2 p hp
      exact (mul_eq_zero.mp h5).resolve_right (sub_ne_zero.mpr fun h => hr (ex_inj h))
    intro p hp
    rcases Finset.mem_insert.mp hp with rfl | hp'
    · rw [Finset.sum_insert hp₀, Finset.sum_eq_zero fun q hq => by rw [h1 q hq, zero_smul], add_zero] at hc
      exact (smul_eq_zero.mp hc).resolve_right (h0 _)
    · exact h1 p hp'

/-! ### the matrices -/

variable {G : Type*} [AddCommGroup G] [Fintype G] [DecidableEq G]

/-- the operator `|h⟩ ↦ exp(2πi χ(h)) |h + x⟩` -/
def M (p : G × (G →+ QZ)) : Matrix G G ℂ := Matrix.of fun g h => if g = h + p.1 then ex (p.2 h) else 0

theorem M_apply (p : G × (G →+ QZ)) (g h : G) : M p g h = if g = h + p.1 then ex (p.2 h) else 0 := rfl

theorem conj_ex (x : QZ) : conj (ex x) = ex (-x) := by
  induction x using QuotientAddGroup.induction_on with
  | H q =>
    change conj (ex (q : QZ)) = ex ((-q : ℚ) : QZ)
    rw [ex_coe, ex_coe, ← Complex.exp_conj]; congr 1
    rw [map_mul, map_mul, map_mul, Complex.conj_I, Complex.conj_ofReal, Complex.conj_ofNat, Rat.cast_neg, map_ratCast]; ring

theorem norm_ex (x : QZ) : ‖ex x‖ = 1 := by
  have h : ((‖ex x‖ ^ 2 : ℝ) : ℂ) = 1 := by
    rw [← Complex.normSq_eq_norm_sq, Complex.normSq_eq_conj_mul_self, conj_ex, ← ex_add, neg_add_cancel, ex_zero]
  have h1 : ‖ex x‖ ^ 2 = 1 := by exact_mod_cast h
  exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) two_ne_zero).mp h1

theorem M_mul (p q : G × (G →+ QZ)) : M p * M q = ex (p.2 q.1) • M (p + q) := by
  ext g h
  rw [Matrix.mul_apply, Finset.sum_eq_single (h + q.1)]
  · rw [M_apply, M_apply, ite_eq_left rfl, Matrix.smul_apply, M_apply, smul_eq_mul, Prod.fst_add, Prod.snd_add, AddMonoidHom.add_apply, map_add, ex_add, ex_add,
      show h + q.1 + p.1 = h + (p.1 + q.1) by abel]
    split_ifs
    · ring
    · rw [zero_mul, mul_zero]
  · intro k _ hk; rw [M_apply (p := q), ite_eq_right hk, mul_zero]
  · intro h'; exact absurd (Finset.mem_univ _) h'

theorem star_M_mul (p : G × (G →+ QZ)) : star (M p) * M p = 1 := by
  ext g h
  rw [Matrix.mul_apply, Finset.sum_eq_single (h + p.1)]
  · rw [Matrix.star_apply, M_apply, M_apply, ite_eq_left rfl, Matrix.one_apply]
    by_cases hgh : g = h
    · subst hgh; rw [ite_eq_left rfl, ite_eq_left rfl]
      change conj _ * _ = _
      rw [conj_ex, ← ex_add, neg_add_cancel, ex_zero]
    · rw [ite_eq_right (fun h' => hgh (add_right_cancel h').symm), ite_eq_right hgh, star_zero, zero_mul]
  · intro k _ hk; rw [M_apply (p := p) (h := h), ite_eq_right hk, mul_zero]
  · intro h'; exact absurd (Finset.mem_univ _) h'

omit [Fintype G] [DecidableEq G] in
/-- the commutation form `ω((x, χ), (y, ψ)) = χ(y) - ψ(x)` -/
def om (p q : G × (G →+ QZ)) : QZ := p.2 q.1 - q.2 p.1

omit [Fintype G] [DecidableEq G] in
theorem om_nondeg (p q : G × (G →+ QZ)) (h : ∀ r, om r p = om r q) : p = q := by
  have hx : ∀ χ : G →+ QZ, χ p.1 = χ q.1 := fun χ => by have := h (0, χ); simpa [om] using this
  have hχ : ∀ x : G, p.2 x = q.2 x := fun x => by have := h (x, 0); simpa [om] using this
  refine Prod.ext ?_ (AddMonoidHom.ext hχ)
  by_contra hne
  obtain ⟨χ, hχ⟩ := CharacterModule.exists_character_apply_ne_zero_of_ne_zero (sub_ne_zero.mpr hne)
  exact hχ (by rw [map_sub, sub_eq_zero]; exact hx χ)

instance finiteP : Finite (G × (G →+ QZ)) := by
  have : Finite (G →+ QZ) := (dual_equiv G).some.toEquiv.finite_iff.mpr inferInstance
  infer_instance

theorem card_P : Nat.card (G × (G →+ QZ)) = Fintype.card G * Fintype.card G := by
  rw [Nat.card_prod, Nat.card_congr (dual_equiv G).some.toEquiv, Nat.card_eq_fintype_card]

/-- **All matrices on the Hilbert space of finitely many qudits form a `PauliSystem`**, with the usual `X` and `Z` operators and the usual adjoint. -/
def matSystem (G : Type*) [AddCommGroup G] [Fintype G] [DecidableEq G] : PauliSystem (om (G := G)) (Matrix G G ℂ) where
  W := M
  star_mul_self := star_M_mul
  mul_star_self := mul_star_self_of M star_M_mul (fun p q => ⟨_, norm_ex _, M_mul p q⟩)
  mul p q := ⟨_, norm_ex _, M_mul p q⟩
  comm p q := by rw [M_mul, M_mul, smul_smul, ← ex_add, om, sub_add_cancel, add_comm]
  indep := indep_of_nondeg M (fun p h => by
      have h1 := star_M_mul p; rw [h, mul_zero] at h1; exact zero_ne_one h1) (fun r a h => by
      have h1 : a * (M r * star (M r)) = 0 := by rw [← mul_assoc, h, zero_mul]
      rwa [mul_star_self_of M star_M_mul (fun p q => ⟨_, norm_ex _, M_mul p q⟩), mul_one] at h1)
    (fun p q => by rw [M_mul, M_mul, smul_smul, ← ex_add, om, sub_add_cancel, add_comm]) om_nondeg
  span := by
    have := Fintype.ofFinite (G × (G →+ QZ))
    have hc : Fintype.card (G × (G →+ QZ)) = finrank ℂ (Matrix G G ℂ) := by
      rw [Module.finrank_matrix, finrank_self, mul_one, ← card_P, Nat.card_eq_fintype_card]
    have hi : LinearIndependent ℂ (M (G := G)) := indep_of_nondeg M (fun p h => by
      have h1 := star_M_mul p; rw [h, mul_zero] at h1; exact zero_ne_one h1) (fun r a h => by
      have h1 : a * (M r * star (M r)) = 0 := by rw [← mul_assoc, h, zero_mul]
      rwa [mul_star_self_of M star_M_mul (fun p q => ⟨_, norm_ex _, M_mul p q⟩), mul_one] at h1)
      (fun p q => by rw [M_mul, M_mul, smul_smul, ← ex_add, om, sub_add_cancel, add_comm]) om_nondeg
    exact (hi.span_eq_top_of_card_eq_finrank' hc).ge

/-! ### explicit states -/

/-- the vector state `a ↦ ⟨g|a|g⟩` of the configuration `g` -/
def vec (g : G) : Matrix G G ℂ →ₗ[ℂ] ℂ where
  toFun a := a g g
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem vec_apply (g : G) (a : Matrix G G ℂ) : vec g a = a g g := rfl

theorem isState_vec (g : G) : IsState (vec g) where
  one := by rw [vec_apply, Matrix.one_apply_eq]
  nonneg a := by
    have h : vec g (star a * a) = ((∑ k, Complex.normSq (a k g) : ℝ) : ℂ) := by
      rw [vec_apply, Matrix.mul_apply, Complex.ofReal_sum]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Complex.normSq_eq_conj_mul_self]; rfl
    rw [h, Complex.ofReal_re, Complex.ofReal_im]
    exact ⟨Finset.sum_nonneg fun k _ => Complex.normSq_nonneg _, rfl⟩

theorem vec_ne {g h : G} (hgh : g ≠ h) : vec g ≠ vec h := fun he => by
  have h1 := LinearMap.congr_fun he (Matrix.single g g 1)
  rw [vec_apply, vec_apply, Matrix.single_apply_same, Matrix.single_apply_of_ne _ _ _ _ _ (fun h' => hgh h'.1)] at h1
  exact one_ne_zero h1

/-! ### the code of the `Z`-type operators that commute with the operator `X_v` -/

/-- the stabilizers: all `Z`-type operators `χ` with `χ(v) = 0`.  For `v = 0` these are all `Z`-type operators; for `N` qubits and `v = (1, ..., 1)` it is the repetition code, generated by `Z_i Z_j` -/
def Lv (v : G) : AddSubgroup (G × (G →+ QZ)) where
  carrier := {p | p.1 = 0 ∧ p.2 v = 0}
  zero_mem' := ⟨rfl, rfl⟩
  add_mem' := fun {a b} ha hb => ⟨by rw [Prod.fst_add, ha.1, hb.1, add_zero], by rw [Prod.snd_add, AddMonoidHom.add_apply, ha.2, hb.2, add_zero]⟩
  neg_mem' := fun {a} ha => ⟨by rw [Prod.fst_neg, ha.1, neg_zero], by rw [Prod.snd_neg, AddMonoidHom.neg_apply, ha.2, neg_zero]⟩

theorem mem_Lv {v : G} {p : G × (G →+ QZ)} : p ∈ Lv v ↔ p.1 = 0 ∧ p.2 v = 0 := Iff.rfl

/-- the phases `exp(-2πi χ(g))`: the stabilizers that have the value `1` in the configuration `g` -/
def σv (v g : G) : (matSystem G).Stabilizers (Lv v) where
  s l := ex (-((l : G × (G →+ QZ)).2 g))
  norm _ := norm_ex _
  mul l m := by
    change _ • M (l : G × (G →+ QZ)) * _ • M (m : G × (G →+ QZ)) = _ • M _
    rw [smul_mul_assoc, mul_smul_comm, M_mul, (mem_Lv.mp m.2).1, map_zero, ex_zero, one_smul, smul_smul, ← ex_add]
    congr 2
    change _ = -((l : G × (G →+ QZ)).2 g + (m : G × (G →+ QZ)).2 g)
    rw [neg_add]

/-- the configurations `g` and `g + v` are ground states -/
theorem ground_vec (v g : G) : (σv v g).IsGroundState (vec g) where
  state := isState_vec g
  one l := by
    change vec g (ex (-((l : G × (G →+ QZ)).2 g)) • M (l : G × (G →+ QZ))) = 1
    rw [map_smul, vec_apply, M_apply, (mem_Lv.mp l.2).1, add_zero, ite_eq_left rfl, smul_eq_mul, ← ex_add, neg_add_cancel, ex_zero]

theorem ground_vec' (v g : G) : (σv v g).IsGroundState (vec (g + v)) where
  state := isState_vec _
  one l := by
    change vec (g + v) (ex (-((l : G × (G →+ QZ)).2 g)) • M (l : G × (G →+ QZ))) = 1
    rw [map_smul, vec_apply, M_apply, (mem_Lv.mp l.2).1, add_zero, ite_eq_left rfl, smul_eq_mul, ← ex_add, map_add, (mem_Lv.mp l.2).2, add_zero, neg_add_cancel, ex_zero]

/-- **two explicit ground states**, if `v ≠ 0`; proved without the theorem of the package -/
theorem two_ground_states (v g : G) (hv : v ≠ 0) : ¬ ∃! φ : Matrix G G ℂ →ₗ[ℂ] ℂ, (σv v g).IsGroundState φ := fun h =>
  vec_ne (fun h' => hv (by rw [left_eq_add] at h'; exact h')) (h.unique (ground_vec v g) (ground_vec' v g))

/-- ... and the criterion of the package gives the same: `X_v` commutes with all stabilizers and is none -/
theorem not_lagrangian (v : G) (hv : v ≠ 0) : ¬ ∀ p, p ∈ Lv v ↔ ∀ l ∈ Lv v, om l p = 0 := fun h => by
  have h1 := (h (v, 0)).mpr fun l hl => by rw [om, (mem_Lv.mp hl).2, AddMonoidHom.zero_apply, sub_zero]
  exact hv (mem_Lv.mp h1).1

/-- for `v = 0`, where the stabilizers are all `Z`-type operators, `L = L^⊥` -/
theorem lagrangian : ∀ p : G × (G →+ QZ), p ∈ Lv 0 ↔ ∀ l ∈ Lv 0, om l p = 0 := by
  intro p
  constructor
  · intro hp l hl; rw [om, (mem_Lv.mp hp).1, (mem_Lv.mp hl).1, map_zero, map_zero, sub_zero]
  · intro h
    refine ⟨?_, map_zero _⟩
    by_contra hne
    obtain ⟨χ, hχ⟩ := CharacterModule.exists_character_apply_ne_zero_of_ne_zero hne
    refine hχ ?_
    have h1 := h (0, χ) ⟨rfl, map_zero _⟩
    rw [om, map_zero, sub_zero] at h1; exact h1

/-- **the unique ground state is the configuration `|g⟩`**, for the signs that belong to `g` -/
theorem unique_vec (g : G) : ∀ φ : Matrix G G ℂ →ₗ[ℂ] ℂ, (σv 0 g).IsGroundState φ ↔ φ = vec g := fun _ =>
  ⟨fun h => ((PauliSystem.unique_groundState_iff (σv 0 g)).mpr lagrangian).unique h (ground_vec 0 g), fun h => h ▸ ground_vec 0 g⟩

/-- the number of ground states is `1` if and only if `v = 0` -/
theorem unique_iff (v g : G) : (∃! φ : Matrix G G ℂ →ₗ[ℂ] ℂ, (σv v g).IsGroundState φ) ↔ v = 0 :=
  ⟨fun h => by by_contra hv; exact two_ground_states v g hv h, fun h => by subst h; exact ⟨vec g, ground_vec 0 g, fun φ hφ => (unique_vec g φ).mp hφ⟩⟩

/-! ### one qubit, two qubits -/

/-- one qubit: `ZMod 2` has the elements `0`, `1`; the stabilizers `{1, Z}` fix the state `|0⟩`, `{1, -Z}` the state `|1⟩`; without stabilizers `|0⟩` and `|1⟩` are both ground states -/
example : ∀ φ : Matrix (ZMod 2) (ZMod 2) ℂ →ₗ[ℂ] ℂ, (σv (0 : ZMod 2) 0).IsGroundState φ ↔ φ = vec 0 := unique_vec 0
example : ∀ φ : Matrix (ZMod 2) (ZMod 2) ℂ →ₗ[ℂ] ℂ, (σv (0 : ZMod 2) 1).IsGroundState φ ↔ φ = vec 1 := unique_vec 1

/-- the character `χ(1) = 1/2` of `ZMod 2` -/
def half2 : ZMod 2 →+ QZ := frac 2

theorem half2_one : half2 1 = ((1 / 2 : ℚ) : QZ) := by
  have h := frac_intCast 2 1
  rw [Int.cast_one, one_smul] at h
  refine h.trans ?_
  norm_num

theorem ex_half : ex ((1 / 2 : ℚ) : QZ) = -1 := by
  rw [ex_coe, show (2 * Real.pi * Complex.I * ((1 / 2 : ℚ) : ℂ) : ℂ) = Real.pi * Complex.I by push_cast; ring, Complex.exp_pi_mul_I]

/-- `X` and `Z` of one qubit are the Pauli matrices -/
theorem pauliX : M ((1, 0) : ZMod 2 × (ZMod 2 →+ QZ)) = Matrix.of ![![0, 1], ![1, 0]] := by
  ext i j
  have h : ∀ i j : ZMod 2, M ((1, 0) : ZMod 2 × (ZMod 2 →+ QZ)) i j = if i = j + 1 then 1 else 0 := fun i j => by
    rw [M_apply]; exact ite_congr rfl (fun _ => ex_zero) (fun _ => rfl)
  rw [h]
  fin_cases i <;> fin_cases j
  · exact ite_eq_right (show ¬ (0 : ZMod 2) = 0 + 1 by decide)
  · exact ite_eq_left (show (0 : ZMod 2) = 1 + 1 by decide)
  · exact ite_eq_left (show (1 : ZMod 2) = 0 + 1 by decide)
  · exact ite_eq_right (show ¬ (1 : ZMod 2) = 1 + 1 by decide)

theorem pauliZ : M ((0, half2) : ZMod 2 × (ZMod 2 →+ QZ)) = Matrix.of ![![1, 0], ![0, -1]] := by
  ext i j
  rw [M_apply]
  fin_cases i <;> fin_cases j
  · exact (ite_eq_left (show (0 : ZMod 2) = 0 + 0 by decide)).trans ((congrArg ex (map_zero half2)).trans ex_zero)
  · exact ite_eq_right (show ¬ (0 : ZMod 2) = 1 + 0 by decide)
  · exact ite_eq_right (show ¬ (1 : ZMod 2) = 0 + 0 by decide)
  · exact (ite_eq_left (show (1 : ZMod 2) = 1 + 0 by decide)).trans ((congrArg ex half2_one).trans ex_half)

/-- two qubits, stabilizers `{1, Z ⊗ Z}`: `L ≠ 0`, `L ≠ L^⊥`, and `|00⟩`, `|11⟩` are two ground states -/
theorem two_qubits : Lv ((1, 1) : ZMod 2 × ZMod 2) ≠ ⊥ ∧ (¬ ∀ p, p ∈ Lv ((1, 1) : ZMod 2 × ZMod 2) ↔ ∀ l ∈ Lv ((1, 1) : ZMod 2 × ZMod 2), om l p = 0) ∧
    (σv ((1, 1) : ZMod 2 × ZMod 2) 0).IsGroundState (vec (0, 0)) ∧ (σv ((1, 1) : ZMod 2 × ZMod 2) 0).IsGroundState (vec (1, 1)) ∧ vec ((0, 0) : ZMod 2 × ZMod 2) ≠ vec (1, 1) := by
  refine ⟨fun h => ?_, not_lagrangian _ (by decide), ground_vec _ _, ?_, vec_ne (by decide)⟩
  · have h1 : ((0, AddMonoidHom.coprod half2 half2) : (ZMod 2 × ZMod 2) × (ZMod 2 × ZMod 2 →+ QZ)) ∈ Lv ((1, 1) : ZMod 2 × ZMod 2) := by
      refine ⟨rfl, ?_⟩
      rw [AddMonoidHom.coprod_apply, ← map_add]; exact map_zero half2
    rw [h, AddSubgroup.mem_bot, Prod.ext_iff] at h1
    have h2 := DFunLike.congr_fun h1.2 (1, 0)
    have h3 : half2 1 = 0 := by simpa using h2
    have h4 := congrArg ex h3
    rw [half2_one, ex_half, ex_zero] at h4
    norm_num at h4
  · have h := ground_vec' ((1, 1) : ZMod 2 × ZMod 2) 0
    rwa [zero_add] at h

end R22

#print axioms R22.indep_of_nondeg
#print axioms R22.matSystem
#print axioms R22.unique_vec
#print axioms R22.unique_iff
#print axioms R22.pauliX
#print axioms R22.pauliZ
#print axioms R22.two_qubits
