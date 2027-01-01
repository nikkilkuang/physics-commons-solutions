import PC4933.GroundState

/-!
R22, test 1: what the definitions of `GroundState.lean` imply, for every `PauliSystem`.
-/

open PC4933 ComplexConjugate Module

noncomputable section

set_option linter.unusedSectionVars false

namespace R22

/-! ### phases -/

theorem ex_add (x y : QZ) : ex (x + y) = ex x * ex y := by
  induction x using QuotientAddGroup.induction_on with
  | H p => induction y using QuotientAddGroup.induction_on with
    | H q =>
      change ex ((p + q : ℚ) : QZ) = ex (p : QZ) * ex (q : QZ)
      rw [ex_coe, ex_coe, ex_coe, Rat.cast_add, mul_add, Complex.exp_add]

theorem ex_inj {x y : QZ} (h : ex x = ex y) : x = y := by
  have h1 : ex (x + -y) = 1 := by rw [ex_add, h, ← ex_add, add_neg_cancel, ex_zero]
  have h2 := ex_eq_one h1
  rwa [← sub_eq_add_neg, sub_eq_zero] at h2

theorem ne_zero_of_norm {z : ℂ} (h : ‖z‖ = 1) : z ≠ 0 := fun h0 => by rw [h0, norm_zero] at h; exact zero_ne_one h

/-- a phase is determined by its real part if this is `1` -/
theorem eq_one_of_re {z : ℂ} (hz : ‖z‖ ≤ 1) (h : 1 ≤ z.re) : z = 1 := by
  have h1 : z.re = 1 := le_antisymm ((Complex.re_le_norm z).trans hz) h
  have h2 : Complex.normSq z ≤ 1 := by rw [Complex.normSq_eq_norm_sq]; nlinarith [norm_nonneg z]
  rw [Complex.normSq_apply, h1] at h2
  have h3 : z.im = 0 := by nlinarith [mul_self_nonneg z.im]
  exact Complex.ext h1 h3

section general

variable {P : Type*} [AddCommGroup P] {ω : P → P → QZ} {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] (𝒲 : PauliSystem ω A)

/-! ### a `PauliSystem` forces `ω` to be an alternating form -/

theorem W_ne_zero (p : P) : 𝒲.W p ≠ 0 := 𝒲.indep.ne_zero p

theorem mulW_ne_zero (p q : P) : 𝒲.W p * 𝒲.W q ≠ 0 := by
  obtain ⟨z, hz, h⟩ := 𝒲.mul p q
  rw [h]; exact smul_ne_zero (ne_zero_of_norm hz) (W_ne_zero 𝒲 _)

include 𝒲 in
theorem omega_self (p : P) : ω p p = 0 := by
  have h := 𝒲.comm p p
  have h1 : ((1 : ℂ) - ex (ω p p)) • (𝒲.W p * 𝒲.W p) = 0 := by rw [sub_smul, one_smul, ← h, sub_self]
  rcases smul_eq_zero.mp h1 with h2 | h2
  · exact ex_eq_one (sub_eq_zero.mp h2).symm
  · exact absurd h2 (mulW_ne_zero 𝒲 p p)

include 𝒲 in
theorem omega_symm (p q : P) : ω p q = - ω q p := by
  have h1 : (1 : ℂ) • (𝒲.W p * 𝒲.W q) = (ex (ω p q) * ex (ω q p)) • (𝒲.W p * 𝒲.W q) := by
    conv_lhs => rw [one_smul, 𝒲.comm p q, 𝒲.comm q p, smul_smul]
  have h2 := smul_left_injective ℂ (mulW_ne_zero 𝒲 p q) h1
  rw [← ex_add] at h2
  exact eq_neg_of_add_eq_zero_left (ex_eq_one h2.symm)

include 𝒲 in
theorem omega_add (p q r : P) : ω p (q + r) = ω p q + ω p r := by
  obtain ⟨z, hz, h⟩ := 𝒲.mul q r
  have hz0 := ne_zero_of_norm hz
  have h3 : 𝒲.W p * (𝒲.W q * 𝒲.W r) = ex (ω p q + ω p r) • (𝒲.W q * 𝒲.W r * 𝒲.W p) := by
    rw [← mul_assoc, 𝒲.comm p q, smul_mul_assoc, mul_assoc, 𝒲.comm p r, mul_smul_comm, smul_smul, ex_add, mul_assoc]
  have h4 : 𝒲.W p * (𝒲.W q * 𝒲.W r) = ex (ω p (q + r)) • (𝒲.W q * 𝒲.W r * 𝒲.W p) := by
    rw [h, mul_smul_comm, 𝒲.comm, smul_mul_assoc, smul_comm]
  have h5 : 𝒲.W q * 𝒲.W r * 𝒲.W p ≠ 0 := by
    rw [h, smul_mul_assoc]; exact smul_ne_zero hz0 (mulW_ne_zero 𝒲 _ _)
  exact ex_inj (smul_left_injective ℂ h5 (h4.symm.trans h3))

include 𝒲 in
/-- so the set `L^⊥` of the theorem is the same if the arguments of `ω` are exchanged, as in [B, Def. 3.1] -/
theorem perp_symm (L : AddSubgroup P) (p : P) : (∀ l ∈ L, ω l p = 0) ↔ ∀ l ∈ L, ω p l = 0 :=
  forall₂_congr fun l _ => by rw [omega_symm 𝒲 l p, neg_eq_zero]

/-- `W 0` is a multiple of `1` -/
theorem W_zero : ∃ z : ℂ, ‖z‖ = 1 ∧ 𝒲.W 0 = z • (1 : A) := by
  obtain ⟨z, hz, h⟩ := 𝒲.mul 0 0
  refine ⟨z, hz, ?_⟩
  rw [add_zero] at h
  calc 𝒲.W 0 = star (𝒲.W 0) * (𝒲.W 0 * 𝒲.W 0) := by rw [← mul_assoc, 𝒲.star_mul_self, one_mul]
    _ = z • (1 : A) := by rw [h, mul_smul_comm, 𝒲.star_mul_self]

/-- the field `mul_star_self` of `PauliSystem` follows from the others (it is superfluous, and harmless) -/
theorem mul_star_self_of (W : P → A) (h1 : ∀ p, star (W p) * W p = 1) (h2 : ∀ p q, ∃ z : ℂ, ‖z‖ = 1 ∧ W p * W q = z • W (p + q)) (p : P) : W p * star (W p) = 1 := by
  obtain ⟨z, hz, h⟩ := h2 0 0
  obtain ⟨z', hz', h'⟩ := h2 p (-p)
  rw [add_zero] at h
  have h0 : W 0 = z • (1 : A) := by
    calc W 0 = star (W 0) * (W 0 * W 0) := by rw [← mul_assoc, h1, one_mul]
      _ = z • (1 : A) := by rw [h, mul_smul_comm, h1]
  rw [add_neg_cancel, h0, smul_smul] at h'
  have hne : z' * z ≠ 0 := mul_ne_zero (ne_zero_of_norm hz') (ne_zero_of_norm hz)
  -- `W (-p)` is a right inverse up to a number, `star (W p)` a left inverse
  have h3 : W (-p) = (z' * z) • star (W p) := by
    calc W (-p) = star (W p) * (W p * W (-p)) := by rw [← mul_assoc, h1, one_mul]
      _ = _ := by rw [h', mul_smul_comm, mul_one]
  rw [h3, mul_smul_comm] at h'
  exact smul_right_injective A hne h'

/-! ### stabilizers: no multiple of `1` except `1` -/

variable {𝒲} {L : AddSubgroup P} (σ : 𝒲.Stabilizers L)

/-- if a stabilizer is a multiple `c` of `1`, then it is `1`; in particular `-1` is no stabilizer -/
theorem scalar_stabilizer (l : L) (c : ℂ) (h : σ.op l = c • (1 : A)) : l = 0 ∧ c = 1 := by
  obtain ⟨z, hz, h0⟩ := W_zero 𝒲
  have hz0 := ne_zero_of_norm hz
  have hl : (l : P) = 0 := by
    by_contra hne
    have h1 : σ.s l • 𝒲.W l = (c * z⁻¹) • 𝒲.W 0 := by
      change σ.op l = _
      rw [h, h0, smul_smul, mul_assoc, inv_mul_cancel₀ hz0, mul_one]
    have h2 := congrArg (𝒲.basis.coord (l : P)) h1
    rw [map_smul, map_smul, ← 𝒲.basis_apply, ← 𝒲.basis_apply, Basis.coord_apply, Basis.coord_apply, Basis.repr_self, Basis.repr_self, Finsupp.single_eq_same,
      Finsupp.single_eq_of_ne hne, smul_zero, smul_eq_mul, mul_one] at h2
    exact ne_zero_of_norm (σ.norm l) h2
  have hl' : l = 0 := Subtype.ext hl
  refine ⟨hl', ?_⟩
  rw [hl', σ.op_zero] at h
  have h1 : (1 : ℂ) • (1 : A) = c • (1 : A) := by rw [one_smul]; exact h
  have hA : (1 : A) ≠ 0 := fun h2 => W_ne_zero 𝒲 0 (by rw [h0, h2, smul_zero])
  exact (smul_left_injective ℂ hA h1).symm

/-- the operator `-1` is no stabilizer -/
theorem neg_one_not_stabilizer (l : L) : σ.op l ≠ -1 := fun h => by
  have h1 := (scalar_stabilizer σ l (-1) (by rw [neg_one_smul]; exact h)).2
  norm_num at h1

/-! ### "consistent choice of phases" = "frustration-free" -/

/-- Let `s` be any choice of phases on a subgroup `L`, not assumed to be consistent.  If there is a state with the value `1` on all `s(l) W(l)`, then `s` is consistent, so the field
`Stabilizers.mul` is no restriction: it is necessary for a frustration-free ground state. -/
theorem consistent_of_state (s : L → ℂ) (hs : ∀ l, ‖s l‖ = 1) {φ : A →ₗ[ℂ] ℂ} (hφ : IsState φ) (h : ∀ l : L, φ (s l • 𝒲.W l) = 1) (l m : L) :
    (s l • 𝒲.W l) * (s m • 𝒲.W m) = s (l + m) • 𝒲.W ((l : P) + m) := by
  obtain ⟨z, hz, h1⟩ := 𝒲.mul l m
  have h2 := hφ.mul_left (u := s l • 𝒲.W l) (PauliSystem.mul_star_smul (hs l) (𝒲.mul_star_self _)) (h l) (s m • 𝒲.W m)
  rw [h m] at h2
  have h3 : (s l • 𝒲.W l) * (s m • 𝒲.W m) = (s l * s m * z) • 𝒲.W ((l : P) + m) := by
    rw [smul_mul_assoc, mul_smul_comm, h1, smul_smul, smul_smul, mul_assoc]
  have h4 : φ (s (l + m) • 𝒲.W ((l : P) + m)) = 1 := h (l + m)
  rw [h3, map_smul, smul_eq_mul] at h2
  rw [map_smul, smul_eq_mul] at h4
  have h5 : φ (𝒲.W ((l : P) + m)) ≠ 0 := fun h0 => by rw [h0, mul_zero] at h4; exact zero_ne_one h4
  rw [h3, mul_right_cancel₀ h5 (h2.trans h4.symm)]

/-- conversely every consistent choice has a ground state; so: consistent iff there is a state with the value `1` on all of them -/
theorem consistent_iff (s : L → ℂ) (hs : ∀ l, ‖s l‖ = 1) :
    (∀ l m : L, (s l • 𝒲.W l) * (s m • 𝒲.W m) = s (l + m) • 𝒲.W ((l : P) + m)) ↔ ∃ φ : A →ₗ[ℂ] ℂ, IsState φ ∧ ∀ l : L, φ (s l • 𝒲.W l) = 1 :=
  ⟨fun h => let τ : 𝒲.Stabilizers L := ⟨s, hs, h⟩; ⟨τ.φ₀, τ.isGroundState_φ₀.state, τ.isGroundState_φ₀.one⟩, fun ⟨_, hφ, h⟩ => consistent_of_state s hs hφ h⟩

/-! ### the Hamiltonian `H = - Σ_l (l + l^*)` over a set of generators, as in [B, p. 30] -/

/-- for a state `φ` and a unitary `u`: `|φ(u)| ≤ 1` -/
theorem norm_le_one {φ : A →ₗ[ℂ] ℂ} (h : IsState φ) {u : A} (hu : star u * u = 1) : ‖φ u‖ ≤ 1 := by
  -- positivity of `φ((1 - c̄ u)^* (1 - c̄ u))` with `c = φ(u)`
  have h1 := (h.nonneg (1 + (-(conj (φ u))) • u)).1
  rw [IsState.expand, star_one, one_mul, one_mul, mul_one, h.one, h.star, hu, h.one] at h1
  have h2 : (1 : ℂ) + (-(conj (φ u)) * φ u + conj (-(conj (φ u))) * conj (φ u)) + conj (-(conj (φ u))) * -(conj (φ u)) * 1 = ((1 - Complex.normSq (φ u) : ℝ) : ℂ) := by
    rw [map_neg, Complex.conj_conj, Complex.ofReal_sub, Complex.ofReal_one, Complex.normSq_eq_conj_mul_self]; ring
  rw [h2, Complex.ofReal_re, Complex.normSq_eq_norm_sq] at h1
  nlinarith [norm_nonneg (φ u)]

/-- a state with the value `1` on a set of generators has the value `1` on all stabilizers -/
theorem ground_of_generators {φ : A →ₗ[ℂ] ℂ} (h : IsState φ) (S : Set P) (hS : AddSubgroup.closure S = L) (h1 : ∀ l : L, (l : P) ∈ S → φ (σ.op l) = 1) : σ.IsGroundState φ := by
  refine ⟨h, fun l => ?_⟩
  change φ (σ.op l) = 1
  have key : ∀ p (hp : p ∈ AddSubgroup.closure S), φ (σ.op ⟨p, hS ▸ hp⟩) = 1 := by
    intro p hp
    induction hp using AddSubgroup.closure_induction with
    | mem p hp => exact h1 ⟨p, _⟩ hp
    | zero => exact (congrArg φ σ.op_zero).trans h.one
    | add p q hp hq h2 h3 =>
      have h4 : σ.op ⟨p + q, hS ▸ add_mem hp hq⟩ = σ.op ⟨p, hS ▸ hp⟩ * σ.op ⟨q, hS ▸ hq⟩ := (σ.op_mul ⟨p, hS ▸ hp⟩ ⟨q, hS ▸ hq⟩).symm
      rw [h4, h.mul_left (σ.op_mul_star _) h2, h3]
    | neg p hp h2 =>
      have h4 : σ.op ⟨-p, hS ▸ neg_mem hp⟩ = star (σ.op ⟨p, hS ▸ hp⟩) := (σ.star_op ⟨p, hS ▸ hp⟩).symm
      rw [h4, h.star, h2, map_one]
  exact key l (by rw [hS]; exact l.2)

/-- **`IsGroundState` is the frustration-free ground state of the Hamiltonian `H = - Σ (l + l^*)`**, the sum over a set of generators (for instance all translates of finitely many
stabilizers): these are the states that minimize every term of `H` among all states. -/
theorem isGroundState_iff_minimizes {φ : A →ₗ[ℂ] ℂ} (h : IsState φ) (S : Set P) (hS : AddSubgroup.closure S = L) :
    σ.IsGroundState φ ↔ ∀ l : L, (l : P) ∈ S → ∀ ψ : A →ₗ[ℂ] ℂ, IsState ψ → (φ (-(σ.op l + star (σ.op l)))).re ≤ (ψ (-(σ.op l + star (σ.op l)))).re := by
  have hre : ∀ {ψ : A →ₗ[ℂ] ℂ}, IsState ψ → ∀ l, (ψ (-(σ.op l + star (σ.op l)))).re = -(2 * (ψ (σ.op l)).re) := fun {ψ} hψ l => by
    rw [map_neg, map_add, hψ.star, Complex.neg_re, Complex.add_re, Complex.conj_re]; ring
  constructor
  · intro hφ l _ ψ hψ
    rw [hre h, hre hψ, show φ (σ.op l) = 1 from hφ.one l, Complex.one_re]
    have := (Complex.re_le_norm (ψ (σ.op l))).trans (norm_le_one hψ (σ.star_op_mul l))
    linarith
  · intro hmin
    refine ground_of_generators σ h S hS fun l hl => ?_
    have h1 := hmin l hl σ.φ₀ σ.isGroundState_φ₀.state
    rw [hre h, hre σ.isGroundState_φ₀.state, σ.φ₀_op, Complex.one_re] at h1
    exact eq_one_of_re (norm_le_one h (σ.star_op_mul l)) (by linarith)

/-! ### the choice of the phases, and of the algebra, does not matter -/

theorem unique_indep {A' : Type*} [Ring A'] [StarRing A'] [Algebra ℂ A'] [StarModule ℂ A'] {𝒲' : PauliSystem ω A'} (σ' : 𝒲'.Stabilizers L) :
    (∃! φ : A →ₗ[ℂ] ℂ, σ.IsGroundState φ) ↔ ∃! φ : A' →ₗ[ℂ] ℂ, σ'.IsGroundState φ :=
  (PauliSystem.unique_groundState_iff σ).trans (PauliSystem.unique_groundState_iff σ').symm

/-- the formal condition is literally `L = L^⊥`, with `L^⊥` as a set -/
theorem iff_eq_perp : (∃! φ : A →ₗ[ℂ] ℂ, σ.IsGroundState φ) ↔ (L : Set P) = {p | ∀ l ∈ L, ω p l = 0} := by
  rw [PauliSystem.unique_groundState_iff σ, Set.ext_iff]
  exact forall_congr' fun p => by rw [perp_symm 𝒲 L p]; rfl

end general

end R22

#print axioms R22.omega_add
#print axioms R22.mul_star_self_of
#print axioms R22.scalar_stabilizer
#print axioms R22.consistent_iff
#print axioms R22.isGroundState_iff_minimizes
#print axioms R22.unique_indep
#print axioms R22.iff_eq_perp
