import GsBasics

/-!
R22, test 9: `IsGroundState` is the frustration-free ground state of the Hamiltonian `H = Σ_l (1 - e_l)`, where `e_l` is the projector onto the eigenvalue `1` of the stabilizer `l`.
`n > 0` is an exponent of the group of stabilizers.
-/

open PC4933 ComplexConjugate Finset

noncomputable section

namespace R22

variable {P : Type*} [AddCommGroup P] {ω : P → P → QZ} {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] {𝒲 : PauliSystem ω A} {L : AddSubgroup P} (σ : 𝒲.Stabilizers L)

/-- the average of the powers of the stabilizer `l`: the projector onto its eigenvalue `1` -/
def proj (n : ℕ) (l : L) : A := (n : ℂ)⁻¹ • ∑ k ∈ range n, σ.op l ^ k

theorem op_pow (l : L) (k : ℕ) : σ.op l ^ k = σ.op (k • l) := by
  induction k with
  | zero => rw [pow_zero, zero_smul, σ.op_zero]
  | succ k ih => rw [pow_succ, ih, σ.op_mul, succ_nsmul]

variable {n : ℕ} (hn : n ≠ 0) {l : L} (hl : n • l = 0)

include hl in
theorem op_mul_proj : σ.op l * proj σ n l = proj σ n l := by
  have h := mul_geom_sum (σ.op l) n
  rw [op_pow, hl, σ.op_zero, sub_self, sub_mul, one_mul, sub_eq_zero] at h
  unfold proj
  rw [mul_smul_comm, h]

include hl in
theorem pow_mul_proj (k : ℕ) : σ.op l ^ k * proj σ n l = proj σ n l := by
  induction k with
  | zero => rw [pow_zero, one_mul]
  | succ k ih => rw [pow_succ, mul_assoc, op_mul_proj σ hl, ih]

include hl in
theorem star_pow_mul_proj (k : ℕ) : star (σ.op l ^ k) * proj σ n l = proj σ n l := by
  conv_lhs => rw [← pow_mul_proj σ hl k, op_pow, ← mul_assoc, σ.star_op_mul, one_mul]

include hn hl

/-- `e^* e = e`: the operator `e` is an orthogonal projector -/
theorem proj_star_mul : star (proj σ n l) * proj σ n l = proj σ n l := by
  have hn' : (n : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hn
  conv_lhs => lhs; unfold proj
  rw [star_smul, star_sum, smul_mul_assoc, Finset.sum_mul, Finset.sum_congr rfl fun k _ => star_pow_mul_proj σ hl k, Finset.sum_const, card_range, ← Nat.cast_smul_eq_nsmul ℂ, smul_smul]
  have h : star ((n : ℂ)⁻¹) = (n : ℂ)⁻¹ := by change conj ((n : ℂ)⁻¹) = _; rw [map_inv₀, Complex.conj_natCast]
  rw [h, inv_mul_cancel₀ hn', one_smul]

theorem proj_star : star (proj σ n l) = proj σ n l := by
  have h := congrArg star (proj_star_mul σ hn hl)
  rw [star_mul, star_star, proj_star_mul σ hn hl] at h
  exact h.symm

/-- every term `1 - e` of `H` is positive: its energy is `≥ 0` in every state -/
theorem energy_nonneg {φ : A →ₗ[ℂ] ℂ} (h : IsState φ) : 0 ≤ (φ (1 - proj σ n l)).re := by
  have h1 : star (1 - proj σ n l) * (1 - proj σ n l) = 1 - proj σ n l := by
    rw [star_sub, star_one, proj_star σ hn hl, sub_mul, mul_sub, mul_sub, one_mul, one_mul, mul_one]
    have h2 := proj_star_mul σ hn hl
    rw [proj_star σ hn hl] at h2
    rw [h2, sub_self, sub_zero]
  rw [← h1]
  exact (h.nonneg _).1

/-- a state has the energy `0` for the term `1 - e` if and only if it has the value `1` on the stabilizer -/
theorem energy_zero_iff {φ : A →ₗ[ℂ] ℂ} (h : IsState φ) : φ (1 - proj σ n l) = 0 ↔ φ (σ.op l) = 1 := by
  have hn' : (n : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hn
  constructor
  · intro h0
    have h1 : star (1 - proj σ n l) * (1 - proj σ n l) = 1 - proj σ n l := by
      rw [star_sub, star_one, proj_star σ hn hl, sub_mul, mul_sub, mul_sub, one_mul, one_mul, mul_one]
      have h2 := proj_star_mul σ hn hl
      rw [proj_star σ hn hl] at h2
      rw [h2, sub_self, sub_zero]
    have h3 := h.eq_zero_of_null (v := 1 - proj σ n l) (by rw [h1, h0]) (star (σ.op l))
    rw [star_star, mul_sub, mul_one, op_mul_proj σ hl, map_sub, sub_eq_zero] at h3
    rw [map_sub, h.one, sub_eq_zero] at h0
    rw [h3, ← h0]
  · intro h1
    have h2 : ∀ k : ℕ, φ (σ.op l ^ k) = 1 := fun k => by
      induction k with
      | zero => rw [pow_zero, h.one]
      | succ k ih => rw [pow_succ', h.mul_left (σ.op_mul_star l) h1, ih]
    unfold proj
    rw [map_sub, h.one, map_smul, map_sum, Finset.sum_congr rfl fun k _ => h2 k, Finset.sum_const, card_range, nsmul_eq_mul, mul_one, smul_eq_mul, inv_mul_cancel₀ hn', sub_self]

omit hl in
/-- **The frustration-free ground states of `H = Σ_l (1 - e_l)`**, the sum over a set of generators of the group of stabilizers: a state is a ground state in the sense of `GroundState.lean` if and only if
every term of `H` has the energy `0` in it, the lowest energy that is possible (`energy_nonneg`). -/
theorem isGroundState_iff_projectors (hL : ∀ l : L, n • l = 0) {φ : A →ₗ[ℂ] ℂ} (h : IsState φ) (S : Set P) (hS : AddSubgroup.closure S = L) :
    σ.IsGroundState φ ↔ ∀ l : L, (l : P) ∈ S → φ (1 - proj σ n l) = 0 :=
  ⟨fun hφ l _ => (energy_zero_iff σ hn (hL l) h).mpr (hφ.one l), fun h1 => ground_of_generators σ h S hS fun l hl => (energy_zero_iff σ hn (hL l) h).mp (h1 l hl)⟩

end R22

#print axioms R22.energy_nonneg
#print axioms R22.isGroundState_iff_projectors
