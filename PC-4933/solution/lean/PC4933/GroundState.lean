import PC4933.Braiding
import Mathlib.Analysis.SpecialFunctions.Complex.Log

/-!
# A unique frustration-free ground state means `L = L^⊥`

Section 6 of `solution.md`, "The ground state".  The algebra `A` of local operators is described by its Pauli operators (`PauliSystem`); a choice of phases for the stabilizers
(`PauliSystem.Stabilizers`) gives a group of commuting unitary operators; a frustration-free ground state is a state with the value `1` on all of them (`IsGroundState`).
There is exactly one such state if and only if every Pauli operator that commutes with all stabilizers is a stabilizer, up to a phase (`unique_groundState_iff`).
-/

open Module ComplexConjugate

noncomputable section

set_option linter.unusedSectionVars false

namespace PC4933

/-! ### the phase `exp(2πi x)` -/

/-- `x ↦ exp(2πi x)` on `ℚ/ℤ` -/
def ex : QZ → ℂ := Function.Periodic.lift (f := fun q : ℚ => Complex.exp (2 * Real.pi * Complex.I * q)) (c := 1) (fun q => by
  change Complex.exp (2 * Real.pi * Complex.I * ((q + 1 : ℚ) : ℂ)) = _
  rw [Rat.cast_add, Rat.cast_one, mul_add, Complex.exp_add, mul_one, Complex.exp_two_pi_mul_I, mul_one])

theorem ex_coe (q : ℚ) : ex (q : QZ) = Complex.exp (2 * Real.pi * Complex.I * q) := rfl

theorem ex_zero : ex 0 = 1 := (ex_coe 0).trans (by rw [Rat.cast_zero, mul_zero, Complex.exp_zero])

theorem ex_eq_one {x : QZ} (h : ex x = 1) : x = 0 := by
  induction x using QuotientAddGroup.induction_on with
  | H q =>
    obtain ⟨k, hk⟩ := Complex.exp_eq_one_iff.mp ((ex_coe q).symm.trans h)
    have h1 : (q : ℂ) = k := by
      have h2 : (2 * Real.pi * Complex.I : ℂ) ≠ 0 := Complex.two_pi_I_ne_zero
      refine mul_left_cancel₀ h2 (hk.trans (mul_comm _ _))
    have h3 : q = k := by exact_mod_cast h1
    refine (QuotientAddGroup.eq_zero_iff q).mpr ?_
    rw [h3]
    exact AddSubgroup.mem_zmultiples_iff.mpr ⟨k, by simp⟩

/-! ### states -/

section state

variable {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A]

/-- a state: a linear functional with `φ(1) = 1` and `φ(a^* a) ≥ 0` for all `a` -/
structure IsState (φ : A →ₗ[ℂ] ℂ) : Prop where
  one : φ 1 = 1
  nonneg : ∀ a, 0 ≤ (φ (star a * a)).re ∧ (φ (star a * a)).im = 0

namespace IsState

variable {φ : A →ₗ[ℂ] ℂ} (h : IsState φ)

theorem expand (a v : A) (t : ℂ) : φ (star (a + t • v) * (a + t • v)) = φ (star a * a) + (t * φ (star a * v) + conj t * φ (star v * a)) + conj t * t * φ (star v * v) := by
  rw [star_add, star_smul, add_mul, mul_add, mul_add, smul_mul_assoc, smul_mul_assoc, mul_smul_comm, mul_smul_comm]
  simp only [map_add, map_smul, smul_eq_mul]
  change φ (star a * a) + t * φ (star a * v) + (conj t * φ (star v * a) + conj t * (t * φ (star v * v))) = _
  ring

include h

/-- `φ(a^*)` is the complex conjugate of `φ(a)` -/
theorem star (a : A) : φ (star a) = conj (φ a) := by
  have h1 := (h.nonneg (1 + (1 : ℂ) • a)).2
  have h2 := (h.nonneg (1 + Complex.I • a)).2
  have h3 := (h.nonneg a).2
  rw [expand] at h1 h2
  simp only [star_one, one_mul, mul_one, h.one, map_one, Complex.conj_I] at h1 h2
  apply Complex.ext
  · rw [Complex.conj_re]
    simp [h3] at h2
    linarith
  · rw [Complex.conj_im]
    simp [h3] at h1
    linarith

/-- the case of the Cauchy-Schwarz inequality that is needed: `φ(v^* v) = 0` implies `φ(a^* v) = 0` -/
theorem eq_zero_of_null {v : A} (hv : φ (Star.star v * v) = 0) (a : A) : φ (Star.star a * v) = 0 := by
  have h0 : φ (Star.star v * a) = conj (φ (Star.star a * v)) := by rw [← h.star, star_mul, star_star]
  -- for all `t`: `φ(a^* a) + 2 Re(t φ(a^* v)) ≥ 0`
  have key : ∀ t : ℂ, 0 ≤ (φ (Star.star a * a)).re + 2 * (t * φ (Star.star a * v)).re := fun t => by
    have h1 := (h.nonneg (a + t • v)).1
    rw [expand, hv, mul_zero, add_zero, h0, ← map_mul, Complex.add_re, Complex.add_re, Complex.conj_re] at h1
    linarith
  by_contra hne
  have hpos : 0 < Complex.normSq (φ (Star.star a * v)) := Complex.normSq_pos.mpr hne
  have h2 := key (-(((φ (Star.star a * a)).re + 1) / (2 * Complex.normSq (φ (Star.star a * v))) : ℝ) * conj (φ (Star.star a * v)))
  rw [mul_assoc, ← Complex.normSq_eq_conj_mul_self, ← Complex.ofReal_neg, ← Complex.ofReal_mul, Complex.ofReal_re] at h2
  have h3 : -(((φ (Star.star a * a)).re + 1) / (2 * Complex.normSq (φ (Star.star a * v)))) * Complex.normSq (φ (Star.star a * v)) = -((φ (Star.star a * a)).re + 1) / 2 := by
    field_simp
  rw [h3] at h2
  linarith

/-- an operator `u` with `u^* u = 1` and the value `1` can be left out on the right -/
theorem mul_right {u : A} (hu : Star.star u * u = 1) (h1 : φ u = 1) (a : A) : φ (a * u) = φ a := by
  have hv : φ (Star.star (u - 1) * (u - 1)) = 0 := by
    rw [star_sub, star_one, sub_mul, mul_sub, mul_sub, hu, mul_one, one_mul, one_mul, map_sub, map_sub, map_sub, h.star, h1, h.one, map_one]; ring
  have h2 := h.eq_zero_of_null hv (Star.star a)
  rw [star_star, mul_sub, mul_one, map_sub, sub_eq_zero] at h2
  exact h2

/-- ... and on the left, if `u u^* = 1` -/
theorem mul_left {u : A} (hu : u * Star.star u = 1) (h1 : φ u = 1) (a : A) : φ (u * a) = φ a := by
  have h2 := h.mul_right (u := Star.star u) (by rw [star_star]; exact hu) (by rw [h.star, h1, map_one]) (Star.star a)
  rw [← star_mul, h.star, h.star] at h2
  exact (starRingEnd ℂ).injective h2

end IsState

end state

/-! ### Pauli operators and stabilizers -/

section pauli

variable {P : Type*} [AddCommGroup P]

/-- The algebra `A` of local operators of a system of qudits, described by its Pauli operators.  `P` is the group of the Pauli operators modulo phases; `W p` is a unitary operator that represents `p`,
with some choice of its phase.  Products agree up to phases with the addition in `P`, `p q = exp(2πi ω(p, q)) q p`, and the operators `W p` are a basis of `A`. -/
structure PauliSystem (ω : P → P → QZ) (A : Type*) [Ring A] [StarRing A] [Algebra ℂ A] where
  W : P → A
  star_mul_self : ∀ p, star (W p) * W p = 1
  mul_star_self : ∀ p, W p * star (W p) = 1
  mul : ∀ p q, ∃ z : ℂ, ‖z‖ = 1 ∧ W p * W q = z • W (p + q)
  comm : ∀ p q, W p * W q = ex (ω p q) • (W q * W p)
  indep : LinearIndependent ℂ W
  span : ⊤ ≤ Submodule.span ℂ (Set.range W)

namespace PauliSystem

variable {ω : P → P → QZ} {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] (𝒲 : PauliSystem ω A)

/-- A consistent choice of phases for the stabilizers `L`: the operators `s(l) W(l)`, `l ∈ L`, are closed under multiplication.  (Then they form a group of commuting unitary operators that
contains no multiple of `1` except `1`.) -/
structure Stabilizers (L : AddSubgroup P) where
  s : L → ℂ
  norm : ∀ l, ‖s l‖ = 1
  mul : ∀ l m : L, (s l • 𝒲.W l) * (s m • 𝒲.W m) = s (l + m) • 𝒲.W ((l : P) + m)

variable {𝒲} {L : AddSubgroup P} (σ : 𝒲.Stabilizers L)

/-- the stabilizer `l` with its phase -/
def Stabilizers.op (l : L) : A := σ.s l • 𝒲.W l

/-- a frustration-free ground state: a state with the value `1` on every stabilizer -/
structure Stabilizers.IsGroundState (φ : A →ₗ[ℂ] ℂ) : Prop where
  state : IsState φ
  one : ∀ l : L, φ (σ.s l • 𝒲.W l) = 1

/-- the Pauli operators as a basis of `A` -/
def basis : Basis P ℂ A := Basis.mk 𝒲.indep 𝒲.span

theorem basis_apply (p : P) : 𝒲.basis p = 𝒲.W p := Basis.mk_apply _ _ p

theorem conj_mul_self {z : ℂ} (h : ‖z‖ = 1) : conj z * z = 1 := by
  rw [← Complex.normSq_eq_conj_mul_self, Complex.normSq_eq_norm_sq, h]; norm_num

theorem star_smul_mul {z : ℂ} (h : ‖z‖ = 1) {u : A} (hu : star u * u = 1) : star (z • u) * (z • u) = 1 := by
  rw [star_smul, smul_mul_assoc, mul_smul_comm, hu, smul_smul]
  change (conj z * z) • (1 : A) = 1
  rw [conj_mul_self h, one_smul]

theorem mul_star_smul {z : ℂ} (h : ‖z‖ = 1) {u : A} (hu : u * star u = 1) : (z • u) * star (z • u) = 1 := by
  rw [star_smul, smul_mul_assoc, mul_smul_comm, hu, smul_smul]
  change (z * conj z) • (1 : A) = 1
  rw [mul_comm, conj_mul_self h, one_smul]

namespace Stabilizers

theorem op_mul (l m : L) : σ.op l * σ.op m = σ.op (l + m) := σ.mul l m

theorem star_op_mul (l : L) : star (σ.op l) * σ.op l = 1 := star_smul_mul (σ.norm l) (𝒲.star_mul_self _)

theorem op_mul_star (l : L) : σ.op l * star (σ.op l) = 1 := mul_star_smul (σ.norm l) (𝒲.mul_star_self _)

theorem op_zero : σ.op 0 = 1 := by
  have h := σ.op_mul 0 0
  rw [add_zero] at h
  calc σ.op 0 = star (σ.op 0) * σ.op 0 * σ.op 0 := by rw [σ.star_op_mul, one_mul]
    _ = star (σ.op 0) * σ.op 0 := by rw [mul_assoc, h]
    _ = 1 := σ.star_op_mul 0

theorem star_op (l : L) : star (σ.op l) = σ.op (-l) := by
  calc star (σ.op l) = star (σ.op l) * (σ.op l * σ.op (-l)) := by rw [σ.op_mul, add_neg_cancel, σ.op_zero, mul_one]
    _ = σ.op (-l) := by rw [← mul_assoc, σ.star_op_mul, one_mul]

variable {σ} in
/-- in a ground state a Pauli operator that does not commute with all stabilizers has the value `0` -/
theorem IsGroundState.eq_zero {φ : A →ₗ[ℂ] ℂ} (h : σ.IsGroundState φ) {p : P} {l : L} (hl : ω l p ≠ 0) : φ (𝒲.W p) = 0 := by
  have h1 := h.state.mul_left (σ.op_mul_star l) (h.one l) (𝒲.W p)
  have h2 := h.state.mul_right (σ.star_op_mul l) (h.one l) (𝒲.W p)
  have h3 : σ.op l * 𝒲.W p = ex (ω l p) • (𝒲.W p * σ.op l) := by
    unfold op
    rw [smul_mul_assoc, 𝒲.comm, mul_smul_comm, smul_comm]
  rw [h3, map_smul, h2, smul_eq_mul] at h1
  by_contra hne
  exact hl (ex_eq_one (mul_right_cancel₀ hne (h1.trans (one_mul _).symm)))

/-- there is at most one ground state if every Pauli operator that commutes with all stabilizers is a stabilizer -/
theorem ground_state_unique (hL : ∀ p, (∀ l ∈ L, ω l p = 0) → p ∈ L) {φ φ' : A →ₗ[ℂ] ℂ} (h : σ.IsGroundState φ) (h' : σ.IsGroundState φ') : φ = φ' := by
  refine 𝒲.basis.ext fun p => ?_
  rw [basis_apply]
  by_cases hp : p ∈ L
  · have h1 := (h.one ⟨p, hp⟩).trans (h'.one ⟨p, hp⟩).symm
    rw [map_smul, map_smul] at h1
    have hs : σ.s ⟨p, hp⟩ ≠ 0 := fun h0 => by have := σ.norm ⟨p, hp⟩; rw [h0, norm_zero] at this; exact zero_ne_one this
    exact mul_left_cancel₀ hs h1
  · have h1 : ∃ l : L, ω l p ≠ 0 := by
      by_contra hno; push Not at hno; exact hp (hL p fun l hl => hno ⟨l, hl⟩)
    obtain ⟨l, hl⟩ := h1
    rw [h.eq_zero hl, h'.eq_zero hl]

/-! ### existence: the state that vanishes on all Pauli operators outside `L` -/

open Classical in
/-- the functional with the value `1` on the stabilizers and `0` on all Pauli operators that are not multiples of stabilizers -/
def φ₀ : A →ₗ[ℂ] ℂ := 𝒲.basis.constr ℂ fun p => if h : p ∈ L then conj (σ.s ⟨p, h⟩) else 0

theorem φ₀_of_notMem {p : P} (hp : p ∉ L) : σ.φ₀ (𝒲.W p) = 0 := by
  unfold φ₀
  rw [← basis_apply, Basis.constr_basis, dite_eq_right hp]

theorem φ₀_op (l : L) : σ.φ₀ (σ.op l) = 1 := by
  unfold φ₀ op
  rw [map_smul, ← basis_apply, Basis.constr_basis, dite_eq_left l.2]
  exact (mul_comm _ _).trans (conj_mul_self (σ.norm l))

theorem exists_phase (p q : P) : ∃ z : ℂ, ‖z‖ = 1 ∧ star (𝒲.W p) * 𝒲.W q = z • 𝒲.W (q - p) := by
  obtain ⟨z, hz, h⟩ := 𝒲.mul p (q - p)
  rw [add_sub_cancel] at h
  have hz0 : z ≠ 0 := fun h0 => by rw [h0, norm_zero] at hz; exact zero_ne_one hz
  refine ⟨z⁻¹, by rw [norm_inv, hz, inv_one], ?_⟩
  rw [eq_inv_smul_iff₀ hz0, ← mul_smul_comm, ← h, ← mul_assoc, 𝒲.star_mul_self, one_mul]

/-- a Pauli operator is a fixed representative of its class modulo `L`, times a stabilizer, times a phase -/
theorem exists_rep (p : P) : ∃ (ζ : ℂ) (l : L), ‖ζ‖ = 1 ∧ 𝒲.W p = ζ • (𝒲.W (QuotientAddGroup.mk p : P ⧸ L).out * σ.op l) := by
  obtain ⟨l, hl⟩ := QuotientAddGroup.mk_out_eq_add L p
  obtain ⟨z, hz, h⟩ := 𝒲.mul (QuotientAddGroup.mk p : P ⧸ L).out (-l : L)
  have e : (QuotientAddGroup.mk p : P ⧸ L).out + ((-l : L) : P) = p := by rw [hl, AddSubgroup.coe_neg, add_neg_cancel_right]
  rw [e] at h
  have h1 : 𝒲.W (QuotientAddGroup.mk p : P ⧸ L).out * σ.op (-l) = (σ.s (-l) * z) • 𝒲.W p := by
    unfold op; rw [mul_smul_comm, h, smul_smul]
  have hn : ‖σ.s (-l) * z‖ = 1 := by rw [norm_mul, σ.norm, hz, one_mul]
  have h0 : σ.s (-l) * z ≠ 0 := fun h0 => by rw [h0, norm_zero] at hn; exact zero_ne_one hn
  exact ⟨(σ.s (-l) * z)⁻¹, -l, by rw [norm_inv, hn, inv_one], by rw [h1, inv_smul_smul₀ h0]⟩

open Classical in
/-- a positive kernel: blocks of rank one -/
theorem sum_nonneg {ι κ : Type*} (F : Finset ι) (r : ι → κ) (u : ι → ℂ) :
    ∃ x : ℝ, 0 ≤ x ∧ ∑ p ∈ F, ∑ q ∈ F, (if r p = r q then conj (u p) * u q else 0) = x := by
  refine ⟨∑ ρ ∈ F.image r, Complex.normSq (∑ q ∈ F with r q = ρ, u q), Finset.sum_nonneg fun _ _ => Complex.normSq_nonneg _, ?_⟩
  rw [Complex.ofReal_sum, ← Finset.sum_fiberwise_of_maps_to (g := r) (t := F.image r) (fun p hp => Finset.mem_image_of_mem r hp)]
  refine Finset.sum_congr rfl fun ρ _ => ?_
  rw [Complex.normSq_eq_conj_mul_self, map_sum, Finset.sum_mul]
  refine Finset.sum_congr rfl fun p hp => ?_
  rw [Finset.mul_sum, Finset.sum_filter]
  refine Finset.sum_congr rfl fun q _ => ?_
  rw [(Finset.mem_filter.mp hp).2]
  by_cases h : r q = ρ
  · rw [ite_eq_left h, ite_eq_left h.symm]
  · rw [ite_eq_right h, ite_eq_right (fun h' => h h'.symm)]

/-- the functional `φ₀` is a ground state -/
theorem isGroundState_φ₀ : σ.IsGroundState σ.φ₀ := by
  classical
  refine ⟨⟨by rw [← σ.op_zero]; exact σ.φ₀_op 0, fun a => ?_⟩, σ.φ₀_op⟩
  choose ζ l hζ hW using σ.exists_rep
  let r : P → P ⧸ L := fun p => QuotientAddGroup.mk p
  -- the kernel `φ₀(W(p)^* W(q))`
  have hK : ∀ p q, σ.φ₀ (star (𝒲.W p) * 𝒲.W q) = if r p = r q then conj (ζ p) * ζ q else 0 := by
    intro p q
    by_cases h : r p = r q
    · rw [ite_eq_left h]
      have h1 : 𝒲.W q = ζ q • (𝒲.W (QuotientAddGroup.mk p : P ⧸ L).out * σ.op (l q)) := by
        rw [show (QuotientAddGroup.mk p : P ⧸ L) = QuotientAddGroup.mk q from h]; exact hW q
      have h2 : star (𝒲.W p) * 𝒲.W q = (conj (ζ p) * ζ q) • σ.op (-(l p) + l q) := by
        rw [h1]
        conv_lhs => rw [hW p]
        rw [star_smul, star_mul, smul_mul_assoc, mul_smul_comm, mul_assoc, ← mul_assoc (star (𝒲.W _)), 𝒲.star_mul_self, one_mul, σ.star_op, σ.op_mul, smul_smul]
        rfl
      rw [h2, map_smul, σ.φ₀_op, smul_eq_mul, mul_one]
    · rw [ite_eq_right h]
      obtain ⟨z, -, hz⟩ := exists_phase (𝒲 := 𝒲) p q
      rw [hz, map_smul, σ.φ₀_of_notMem, smul_zero]
      intro hmem
      refine h (QuotientAddGroup.eq.mpr ?_)
      rw [neg_add_eq_sub]; exact hmem
  have ha : a = ∑ p ∈ (𝒲.basis.repr a).support, 𝒲.basis.repr a p • 𝒲.W p := by
    conv_lhs => rw [← 𝒲.basis.linearCombination_repr a, Finsupp.linearCombination_apply, Finsupp.sum]
    exact Finset.sum_congr rfl fun p _ => by rw [basis_apply]
  obtain ⟨x, hx, h⟩ := sum_nonneg (𝒲.basis.repr a).support r (fun p => 𝒲.basis.repr a p * ζ p)
  have h1 : σ.φ₀ (star a * a) = x := by
    rw [← h]
    conv_lhs => rw [ha]
    rw [star_sum, Finset.sum_mul, map_sum]
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [Finset.mul_sum, map_sum]
    refine Finset.sum_congr rfl fun q _ => ?_
    rw [star_smul, smul_mul_assoc, mul_smul_comm, map_smul, map_smul, hK]
    change conj (𝒲.basis.repr a p) * (𝒲.basis.repr a q * _) = _
    by_cases h : r p = r q
    · rw [ite_eq_left h, ite_eq_left h, map_mul]; ring
    · rw [ite_eq_right h, ite_eq_right h, mul_zero, mul_zero]
  rw [h1]
  exact ⟨by rw [Complex.ofReal_re]; exact hx, Complex.ofReal_im x⟩

/-! ### a second ground state if `L^⊥ ≠ L` -/

variable {σ} in
/-- Let `p` commute with all stabilizers, and let `φ` be a ground state with `φ(W(p)) = 0`.  Then there is a ground state with `φ'(W(p)) ≠ 0`, the "superposition" of `φ` and `p φ`. -/
theorem IsGroundState.exists_second {φ : A →ₗ[ℂ] ℂ} (h : σ.IsGroundState φ) {p : P} (hp : ∀ l ∈ L, ω l p = 0) (h0 : φ (𝒲.W p) = 0) :
    ∃ φ' : A →ₗ[ℂ] ℂ, σ.IsGroundState φ' ∧ φ' (𝒲.W p) ≠ 0 := by
  -- a phase `z` with `φ((z W(p))^2) ≠ -1`
  obtain ⟨z, hz, hz2⟩ : ∃ z : ℂ, ‖z‖ = 1 ∧ 1 + z * z * φ (𝒲.W p * 𝒲.W p) ≠ 0 := by
    by_cases h1 : φ (𝒲.W p * 𝒲.W p) = -1
    · exact ⟨Complex.I, Complex.norm_I, by rw [h1, Complex.I_mul_I]; norm_num⟩
    · exact ⟨1, norm_one, fun h2 => h1 (by linear_combination h2)⟩
  have hz0 : z ≠ 0 := fun h0 => by rw [h0, norm_zero] at hz; exact zero_ne_one hz
  let u : A := z • 𝒲.W p
  have hu : star u * u = 1 := star_smul_mul hz (𝒲.star_mul_self p)
  have hu' : u * star u = 1 := mul_star_smul hz (𝒲.mul_star_self p)
  have hφu : φ u = 0 := by change φ (z • 𝒲.W p) = 0; rw [map_smul, h0, smul_zero]
  have hφu' : φ (star u) = 0 := by rw [h.state.star, hφu, map_zero]
  -- `u` commutes with the stabilizers
  have hc : ∀ l : L, σ.op l * u = u * σ.op l := fun l => by
    change (σ.s l • 𝒲.W l) * (z • 𝒲.W p) = (z • 𝒲.W p) * (σ.s l • 𝒲.W l)
    rw [smul_mul_assoc, mul_smul_comm, 𝒲.comm, hp l l.2, ex_zero, one_smul, smul_mul_assoc, mul_smul_comm, smul_comm]
  have hc' : ∀ l : L, star u * σ.op l = σ.op l * star u := fun l => by
    calc star u * σ.op l = star u * (σ.op l * (u * star u)) := by rw [hu', mul_one]
      _ = star u * (u * σ.op l * star u) := by rw [← mul_assoc (σ.op l), hc]
      _ = σ.op l * star u := by rw [mul_assoc u, ← mul_assoc, hu, one_mul]
  let b : A := 1 + u
  have hb : star b = 1 + star u := by change star (1 + u) = _; rw [star_add, star_one]
  have hbb : star b * b = 2 + (u + star u) := by
    rw [hb]; change (1 + star u) * (1 + u) = _
    rw [add_mul, mul_add, mul_add, hu, one_mul, one_mul, mul_one, ← one_add_one_eq_two]; abel
  have hφb : φ (star b * b) = 2 := by
    rw [hbb, map_add, map_add, hφu, hφu', add_zero, add_zero, ← one_add_one_eq_two, map_add, h.state.one]; norm_num
  let φ' : A →ₗ[ℂ] ℂ := (1 / 2 : ℂ) • φ.comp ((LinearMap.mulRight ℂ b).comp (LinearMap.mulLeft ℂ (star b)))
  have hφ' : ∀ a, φ' a = 1 / 2 * φ (star b * a * b) := fun a => rfl
  refine ⟨φ', ⟨⟨?_, fun a => ?_⟩, fun l => ?_⟩, ?_⟩
  · rw [hφ', mul_one, hφb]; norm_num
  · have h1 : star b * (star a * a) * b = star (a * b) * (a * b) := by rw [star_mul]; simp only [mul_assoc]
    obtain ⟨h2, h3⟩ := h.state.nonneg (a * b)
    rw [hφ', h1]
    have h4 : (1 / 2 * φ (star (a * b) * (a * b)) : ℂ) = ((1 / 2 * (φ (star (a * b) * (a * b))).re : ℝ) : ℂ) := by
      rw [Complex.ofReal_mul]; congr 1
      · norm_num
      · exact Complex.ext rfl (by rw [h3, Complex.ofReal_im])
    rw [h4, Complex.ofReal_re, Complex.ofReal_im]
    exact ⟨by positivity, rfl⟩
  · change φ' (σ.op l) = 1
    have h1 : star b * σ.op l * b = σ.op l * (star b * b) := by
      rw [hb, add_mul, one_mul, hc', ← mul_one_add, mul_assoc]
    rw [hφ', h1, h.state.mul_left (σ.op_mul_star l) (h.one l), hφb]; norm_num
  · intro h1
    have h2 : φ' u = 0 := by change φ' (z • 𝒲.W p) = 0; rw [map_smul, h1, smul_zero]
    have h3 : star b * u * b = u + u * u + (1 + u) := by
      rw [hb]; change (1 + star u) * u * (1 + u) = _
      rw [add_mul, one_mul, hu, mul_add, mul_one, add_mul, one_mul]; abel
    have h4 : φ (u * u) = z * z * φ (𝒲.W p * 𝒲.W p) := by
      change φ ((z • 𝒲.W p) * (z • 𝒲.W p)) = _
      rw [smul_mul_assoc, mul_smul_comm, smul_smul, map_smul, smul_eq_mul]
    rw [hφ', h3, map_add, map_add, map_add, hφu, h.state.one, h4, zero_add, add_zero] at h2
    refine hz2 ?_
    have h5 : (1 / 2 : ℂ) ≠ 0 := by norm_num
    rw [add_comm]; exact (mul_eq_zero.mp h2).resolve_left h5

end Stabilizers

/-- **There is exactly one frustration-free ground state if and only if `L = L^⊥`**: a Pauli operator commutes with all stabilizers if and only if it is a stabilizer, up to a phase. -/
theorem unique_groundState_iff (σ : 𝒲.Stabilizers L) : (∃! φ : A →ₗ[ℂ] ℂ, σ.IsGroundState φ) ↔ ∀ p, p ∈ L ↔ ∀ l ∈ L, ω l p = 0 := by
  constructor
  · rintro ⟨φ, hφ, huniq⟩ p
    constructor
    · intro hp l hl
      -- stabilizers commute
      have h1 : σ.op ⟨l, hl⟩ * σ.op ⟨p, hp⟩ = σ.op ⟨p, hp⟩ * σ.op ⟨l, hl⟩ := by rw [σ.op_mul, σ.op_mul, add_comm]
      have h2 : σ.op ⟨l, hl⟩ * σ.op ⟨p, hp⟩ = ex (ω l p) • (σ.op ⟨p, hp⟩ * σ.op ⟨l, hl⟩) := by
        change (σ.s _ • 𝒲.W l) * (σ.s _ • 𝒲.W p) = ex (ω l p) • ((σ.s _ • 𝒲.W p) * (σ.s _ • 𝒲.W l))
        rw [smul_mul_assoc, mul_smul_comm, 𝒲.comm, smul_mul_assoc, mul_smul_comm, smul_comm (ex _), smul_comm (ex _), smul_comm (σ.s ⟨l, hl⟩)]
      rw [h1] at h2
      have h3 := congrArg φ h2
      rw [map_smul, σ.op_mul, show φ (σ.op _) = 1 from hφ.one _, smul_eq_mul, mul_one] at h3
      exact ex_eq_one h3.symm
    · intro hp
      by_contra hno
      obtain ⟨φ', h1, h2⟩ := σ.isGroundState_φ₀.exists_second hp (σ.φ₀_of_notMem hno)
      rw [huniq φ' h1, ← huniq _ σ.isGroundState_φ₀] at h2
      exact h2 (σ.φ₀_of_notMem hno)
  · intro hL
    exact ⟨σ.φ₀, σ.isGroundState_φ₀, fun φ hφ => σ.ground_state_unique (fun p hp => (hL p).mpr hp) hφ σ.isGroundState_φ₀⟩

end PauliSystem

end pauli

/-! ### translation-invariant codes -/

section code

variable {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] (ω₀ : P₀ →+ P₀ →+ QZ) (alt : ∀ x, ω₀ x x = 0) (nondeg : ∀ x, (∀ y, ω₀ x y = 0) → x = 0)
  (L : Submodule (MonoidAlgebra ℤ T) (Lat T P₀)) {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] (𝒲 : PauliSystem (comm (T := T) ω₀) A)
  (σ : 𝒲.Stabilizers L.toAddSubgroup) (h : ∃! φ : A →ₗ[ℂ] ℂ, σ.IsGroundState φ)

/-- **A translation-invariant Pauli stabilizer code with a unique frustration-free ground state**, as a `PauliCode` -/
def PauliCode.ofUniqueGroundState : PauliCode T P₀ where
  ω₀ := ω₀
  alt := alt
  nondeg := nondeg
  L := L
  lagrangian := (PauliSystem.unique_groundState_iff σ).mp h

/-- **Corollary A1** for a code with a unique frustration-free ground state -/
theorem PauliCode.constraint_group_dual_of_groundState [Finite P₀] (P : PTheory T (PauliCode.ofUniqueGroundState ω₀ alt nondeg L 𝒲 σ h).Sectors) (hP : P.PlanonModular) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  PauliCode.constraint_group_dual _ P hP

end code

end PC4933
