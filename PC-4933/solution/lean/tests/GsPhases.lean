import GsBasics
import PC4933.Complexes
import Mathlib.Algebra.Category.Grp.Injective
import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.Analysis.SpecialFunctions.Complex.Arg

/-!
R22, test 4: the proof in Section 6 of `solution.md`, second half, in Lean.

* `exists_extension`: a consistent choice of phases on `L` extends to every larger group `L'` of commuting Pauli operators (the circle group is divisible).
* `exists_phases`: so every group of commuting Pauli operators has a consistent choice of phases.
* `text_proof`: if `p ∈ L^⊥ \ L`, there are two consistent choices on `L' = L + ℤ p` that agree with the given one on `L` and differ at `p`; the two functionals that are continued by `0` to all
  other Pauli operators are two ground states with different values, both nonzero, at `p`.
-/

open PC4933 ComplexConjugate Module

noncomputable section

set_option linter.unusedSectionVars false

namespace R22

/-! ### `x ↦ exp(2πi x)` on `ℝ/ℤ` -/

def exR : RZ → ℂ := Function.Periodic.lift (f := fun q : ℝ => Complex.exp (2 * Real.pi * Complex.I * q)) (c := 1) (fun q => by
  change Complex.exp (2 * Real.pi * Complex.I * ((q + 1 : ℝ) : ℂ)) = _
  rw [Complex.ofReal_add, Complex.ofReal_one, mul_add, Complex.exp_add, mul_one, Complex.exp_two_pi_mul_I, mul_one])

theorem exR_coe (q : ℝ) : exR (q : RZ) = Complex.exp (2 * Real.pi * Complex.I * q) := rfl

theorem exR_add (x y : RZ) : exR (x + y) = exR x * exR y := by
  induction x using QuotientAddGroup.induction_on with
  | H p => induction y using QuotientAddGroup.induction_on with
    | H q =>
      change exR ((p + q : ℝ) : RZ) = exR (p : RZ) * exR (q : RZ)
      rw [exR_coe, exR_coe, exR_coe, Complex.ofReal_add, mul_add, Complex.exp_add]

theorem exR_zero : exR 0 = 1 := (exR_coe 0).trans (by rw [Complex.ofReal_zero, mul_zero, Complex.exp_zero])

theorem exR_neg_mul (x : RZ) : exR (-x) * exR x = 1 := by rw [← exR_add, neg_add_cancel, exR_zero]
theorem exR_mul_neg (x : RZ) : exR x * exR (-x) = 1 := by rw [← exR_add, add_neg_cancel, exR_zero]
theorem exR_ne (x : RZ) : exR x ≠ 0 := left_ne_zero_of_mul_eq_one (exR_mul_neg x)

theorem norm_exR (x : RZ) : ‖exR x‖ = 1 := by
  induction x using QuotientAddGroup.induction_on with
  | H q =>
    rw [exR_coe, show (2 * Real.pi * Complex.I * (q : ℂ) : ℂ) = ((2 * Real.pi * q : ℝ) : ℂ) * Complex.I by push_cast; ring]
    exact Complex.norm_exp_ofReal_mul_I _

theorem exR_eq_one {x : RZ} (h : exR x = 1) : x = 0 := by
  induction x using QuotientAddGroup.induction_on with
  | H q =>
    obtain ⟨k, hk⟩ := Complex.exp_eq_one_iff.mp ((exR_coe q).symm.trans h)
    have h1 : (q : ℂ) = k := mul_left_cancel₀ Complex.two_pi_I_ne_zero (hk.trans (mul_comm _ _))
    have h3 : q = k := by exact_mod_cast h1
    refine (QuotientAddGroup.eq_zero_iff q).mpr ?_
    rw [h3]
    exact AddSubgroup.mem_zmultiples_iff.mpr ⟨k, by simp⟩

theorem exR_surj {z : ℂ} (hz : ‖z‖ = 1) : ∃ x, exR x = z := by
  refine ⟨((Complex.arg z / (2 * Real.pi) : ℝ) : RZ), ?_⟩
  rw [exR_coe]
  have h : (2 * Real.pi * Complex.I * ((Complex.arg z / (2 * Real.pi) : ℝ) : ℂ) : ℂ) = Complex.arg z * Complex.I := by
    push_cast
    have : (Real.pi : ℂ) ≠ 0 := by exact_mod_cast Real.pi_ne_zero
    field_simp
  rw [h]
  have h2 := Complex.norm_mul_exp_arg_mul_I z
  rw [hz, Complex.ofReal_one, one_mul] at h2
  exact h2

section ext

variable {P : Type*} [AddCommGroup P] {ω : P → P → QZ} {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] (𝒲 : PauliSystem ω A)

/-- the Pauli operators over `L'`, with all phases, as a group of units of `A` -/
def PL (L' : AddSubgroup P) : Subgroup Aˣ where
  carrier := {u | ∃ x : RZ, ∃ l ∈ L', (u : A) = exR x • 𝒲.W l}
  one_mem' := by
    obtain ⟨z, hz, h⟩ := W_zero 𝒲
    obtain ⟨x, rfl⟩ := exR_surj hz
    exact ⟨-x, 0, L'.zero_mem, by rw [h, smul_smul, exR_neg_mul, one_smul, Units.val_one]⟩
  mul_mem' := by
    rintro u v ⟨x, l, hl, hu⟩ ⟨y, m, hm, hv⟩
    obtain ⟨z, hz, h⟩ := 𝒲.mul l m
    obtain ⟨w, rfl⟩ := exR_surj hz
    exact ⟨x + y + w, l + m, add_mem hl hm, by rw [Units.val_mul, hu, hv, smul_mul_assoc, mul_smul_comm, h, smul_smul, smul_smul, exR_add, exR_add, mul_assoc]⟩
  inv_mem' := by
    rintro u ⟨x, l, hl, hu⟩
    obtain ⟨z, hz, h⟩ := 𝒲.mul l (-l)
    obtain ⟨w, rfl⟩ := exR_surj hz
    obtain ⟨z', hz', h'⟩ := W_zero 𝒲
    obtain ⟨w', rfl⟩ := exR_surj hz'
    refine ⟨-x - w - w', -l, neg_mem hl, ?_⟩
    have h1 : (u : A) * (exR (-x - w - w') • 𝒲.W (-l)) = 1 := by
      rw [hu, smul_mul_assoc, mul_smul_comm, h, add_neg_cancel, h', smul_smul, smul_smul, smul_smul, ← exR_add, ← exR_add, ← exR_add,
        show x + (-x - w - w') + w + w' = 0 by abel, exR_zero, one_smul]
    exact Units.inv_eq_of_mul_eq_one_right h1

theorem PL_comm {L' : AddSubgroup P} (hL' : ∀ l ∈ L', ∀ m ∈ L', ω l m = 0) (u v : PL 𝒲 L') : u * v = v * u := by
  obtain ⟨u, x, l, hl, hu⟩ := u
  obtain ⟨v, y, m, hm, hv⟩ := v
  refine Subtype.ext (Units.ext ?_)
  change (u : A) * v = v * u
  rw [hu, hv, smul_mul_assoc, mul_smul_comm, 𝒲.comm l m, hL' l hl m hm, ex_zero, one_smul, smul_mul_assoc, mul_smul_comm, smul_comm]

variable {𝒲}

/-- **Extension of the phases** from `L` to a larger group `L'` of commuting Pauli operators -/
theorem exists_extension {L L' : AddSubgroup P} (hLL' : L ≤ L') (hL' : ∀ l ∈ L', ∀ m ∈ L', ω l m = 0) (σ : 𝒲.Stabilizers L) :
    ∃ σ' : 𝒲.Stabilizers L', ∀ l : L, σ'.s ⟨l, hLL' l.2⟩ = σ.s l := by
  let _ : CommGroup (PL 𝒲 L') := { (inferInstance : Group (PL 𝒲 L')) with mul_comm := PL_comm 𝒲 hL' }
  -- the stabilizers as a subgroup `N`
  let N : Subgroup (PL 𝒲 L') :=
    { carrier := {u | ∃ l : L, ((u : Aˣ) : A) = σ.op l}
      one_mem' := ⟨0, by rw [σ.op_zero]; rfl⟩
      mul_mem' := by
        rintro u v ⟨l, hl⟩ ⟨m, hm⟩
        exact ⟨l + m, by rw [← σ.op_mul, ← hl, ← hm]; rfl⟩
      inv_mem' := by
        rintro u ⟨l, hl⟩
        refine ⟨-l, ?_⟩
        have h1 : ((u : Aˣ) : A) * σ.op (-l) = 1 := by rw [hl, σ.op_mul, add_neg_cancel, σ.op_zero]
        exact Units.inv_eq_of_mul_eq_one_right h1 }
  -- the multiples of `1`
  let c : RZ → PL 𝒲 L' := fun x => ⟨⟨exR x • 1, exR (-x) • 1, by rw [smul_mul_smul_comm, exR_mul_neg, one_mul, one_smul], by rw [smul_mul_smul_comm, exR_neg_mul, one_mul, one_smul]⟩, by
    obtain ⟨z, hz, h⟩ := W_zero 𝒲
    obtain ⟨w, rfl⟩ := exR_surj hz
    refine ⟨x - w, 0, L'.zero_mem, ?_⟩
    change exR x • (1 : A) = _
    rw [h, smul_smul, ← exR_add, sub_add_cancel]⟩
  have hc : ∀ x y, c (x + y) = c x * c y := fun x y => Subtype.ext (Units.ext (by
    change exR (x + y) • (1 : A) = (exR x • 1) * (exR y • 1)
    rw [smul_mul_smul_comm, one_mul, exR_add]))
  let i : RZ →+ Additive (PL 𝒲 L' ⧸ N) := AddMonoidHom.mk' (fun x => Additive.ofMul (QuotientGroup.mk (c x))) (fun x y => by
    rw [hc]; rfl)
  have hi : Function.Injective i := (injective_iff_map_eq_zero i).mpr fun x hx => by
    have h1 : c x ∈ N := (QuotientGroup.eq_one_iff (c x)).mp hx
    obtain ⟨l, hl⟩ := h1
    exact exR_eq_one (scalar_stabilizer σ l (exR x) hl.symm).2
  have : IsDivisibleBy RZ ℕ := ⟨fun a {n} hn => by
    induction a using QuotientAddGroup.induction_on with
    | H q =>
      refine ⟨((q / n : ℝ) : RZ), ?_⟩
      change ((n • (q / n) : ℝ) : RZ) = (q : RZ)
      congr 1
      rw [nsmul_eq_mul]; field_simp⟩
  obtain ⟨r, hr⟩ := (Module.Baer.of_isDivisibleBy RZ).extension_property_addMonoidHom i hi (AddMonoidHom.id RZ)
  have hr' : ∀ x, r (i x) = x := fun x => DFunLike.congr_fun hr x
  -- `ρ(u)` for `u ∈ PL`
  let ρ : PL 𝒲 L' → RZ := fun u => r (Additive.ofMul (QuotientGroup.mk u))
  have hρ : ∀ u v, ρ (u * v) = ρ u + ρ v := fun u v => map_add r (Additive.ofMul (QuotientGroup.mk u)) (Additive.ofMul (QuotientGroup.mk v))
  have hρc : ∀ x, ρ (c x) = x := hr'
  have hρN : ∀ u ∈ N, ρ u = 0 := fun u hu => by
    have h1 : (QuotientGroup.mk u : PL 𝒲 L' ⧸ N) = 1 := (QuotientGroup.eq_one_iff u).mpr hu
    change r (Additive.ofMul (QuotientGroup.mk u)) = 0
    rw [h1]; exact map_zero r
  -- `W l` as an element of `PL`
  let w : L' → PL 𝒲 L' := fun l => ⟨⟨𝒲.W l, star (𝒲.W l), 𝒲.mul_star_self _, 𝒲.star_mul_self _⟩, 0, l, l.2, by rw [exR_zero, one_smul]⟩
  have hw : ∀ (x : RZ) (l : L'), (((c x * w l : PL 𝒲 L') : Aˣ) : A) = exR x • 𝒲.W l := fun x l => by
    change (exR x • (1 : A)) * 𝒲.W l = _
    rw [smul_mul_assoc, one_mul]
  refine ⟨⟨fun l => exR (-(ρ (w l))), fun l => norm_exR _, fun l m => ?_⟩, fun l => ?_⟩
  · obtain ⟨z, hz, h⟩ := 𝒲.mul l m
    obtain ⟨y, rfl⟩ := exR_surj hz
    have h1 : w l * w m = c y * w (l + m) := Subtype.ext (Units.ext ((show _ = exR y • 𝒲.W ((l + m : L') : P) from h).trans (hw y (l + m)).symm))
    have h2 := congrArg ρ h1
    rw [hρ, hρ, hρc] at h2
    rw [smul_mul_assoc, mul_smul_comm, h, smul_smul, smul_smul, ← exR_add, ← exR_add]
    congr 2
    have h3 : ρ (w (l + m)) = ρ (w l) + ρ (w m) - y := by rw [h2]; abel
    rw [h3]; abel
  · obtain ⟨y, hy⟩ := exR_surj (σ.norm l)
    have h1 : c y * w ⟨l, hLL' l.2⟩ ∈ N := ⟨l, by rw [hw, hy]; rfl⟩
    have h2 := hρN _ h1
    rw [hρ, hρc] at h2
    change exR (-(ρ (w ⟨l, hLL' l.2⟩))) = σ.s l
    rw [← eq_neg_of_add_eq_zero_left h2, hy]

/-- **Every group of commuting Pauli operators has a consistent choice of phases.** -/
theorem exists_phases {L : AddSubgroup P} (hL : ∀ l ∈ L, ∀ m ∈ L, ω l m = 0) : Nonempty (𝒲.Stabilizers L) := by
  obtain ⟨z, hz, h⟩ := W_zero 𝒲
  have hz0 := ne_zero_of_norm hz
  let σ₀ : 𝒲.Stabilizers (⊥ : AddSubgroup P) := ⟨fun _ => z⁻¹, fun _ => by rw [norm_inv, hz, inv_one], fun l m => by
    rw [AddSubgroup.mem_bot.mp l.2, AddSubgroup.mem_bot.mp m.2, add_zero, h, inv_smul_smul₀ hz0, one_mul]⟩
  obtain ⟨σ, _⟩ := exists_extension bot_le hL σ₀
  exact ⟨σ⟩

/-- a ground state for a larger group is one for a smaller group, if the phases agree -/
theorem ground_of_le {L L' : AddSubgroup P} (hLL' : L ≤ L') {σ : 𝒲.Stabilizers L} {σ' : 𝒲.Stabilizers L'} (hσ : ∀ l : L, σ'.s ⟨l, hLL' l.2⟩ = σ.s l) {φ : A →ₗ[ℂ] ℂ}
    (h : σ'.IsGroundState φ) : σ.IsGroundState φ :=
  ⟨h.state, fun l => by rw [← hσ l]; exact h.one ⟨l, hLL' l.2⟩⟩

/-- **The proof of `solution.md`, second half.**  Let `p ∈ L^⊥ \ L` and `L' = L + ℤ p`.  The phases on `L` have two extensions to `L'` that differ at `p`; continued by `0` to the Pauli operators
outside `L'` they are ground states with different nonzero values at `p`. -/
theorem text_proof {L : AddSubgroup P} (σ : 𝒲.Stabilizers L) (hL : ∀ l ∈ L, ∀ m ∈ L, ω l m = 0) {p : P} (hp : ∀ l ∈ L, ω l p = 0) (hpL : p ∉ L) :
    ∃ σ₁ σ₂ : 𝒲.Stabilizers (L ⊔ AddSubgroup.zmultiples p), σ.IsGroundState σ₁.φ₀ ∧ σ.IsGroundState σ₂.φ₀ ∧ σ₁.φ₀ (𝒲.W p) ≠ 0 ∧ σ₂.φ₀ (𝒲.W p) ≠ 0 ∧ σ₁.φ₀ (𝒲.W p) ≠ σ₂.φ₀ (𝒲.W p) := by
  -- `L + ℤ p` is isotropic
  have hz : ∀ (a : P) (h : ω a p = 0) (k : ℤ), ω a (k • p) = 0 := fun a h k => by
    let f : P →+ QZ := AddMonoidHom.mk' (ω a) (omega_add 𝒲 a)
    change f (k • p) = 0
    rw [map_zsmul, show f p = 0 from h, smul_zero]
  have hL' : ∀ l ∈ L ⊔ AddSubgroup.zmultiples p, ∀ m ∈ L ⊔ AddSubgroup.zmultiples p, ω l m = 0 := by
    intro l hl m hm
    obtain ⟨a, ha, b, hb, rfl⟩ := AddSubgroup.mem_sup.mp hl
    obtain ⟨a', ha', b', hb', rfl⟩ := AddSubgroup.mem_sup.mp hm
    obtain ⟨j, rfl⟩ := AddSubgroup.mem_zmultiples_iff.mp hb
    obtain ⟨k, rfl⟩ := AddSubgroup.mem_zmultiples_iff.mp hb'
    have h1 : ω a (k • p) = 0 := hz a (hp a ha) k
    have h2 : ω (j • p) a' = 0 := by rw [omega_symm 𝒲, hz a' (hp a' ha') j, neg_zero]
    have h3 : ω (j • p) (k • p) = 0 := hz _ (by rw [omega_symm 𝒲, hz p (omega_self 𝒲 p) j, neg_zero]) k
    rw [omega_add 𝒲, omega_symm 𝒲 (a + j • p) a', omega_symm 𝒲 (a + j • p) (k • p), omega_add 𝒲, omega_add 𝒲, omega_symm 𝒲 a' a, omega_symm 𝒲 a' (j • p), omega_symm 𝒲 (k • p) a,
      omega_symm 𝒲 (k • p) (j • p), hL a ha a' ha', h1, h2, h3]
    simp
  have hle : L ≤ L ⊔ AddSubgroup.zmultiples p := le_sup_left
  have hpL' : p ∈ L ⊔ AddSubgroup.zmultiples p := AddSubgroup.mem_sup_right (AddSubgroup.mem_zmultiples p)
  obtain ⟨σ₁, h₁⟩ := exists_extension hle hL' σ
  -- a character `χ` of `P` that vanishes on `L` and not at `p`
  obtain ⟨χ, hχ⟩ := CharacterModule.exists_character_apply_ne_zero_of_ne_zero (a := (QuotientAddGroup.mk p : P ⧸ L)) (fun h => hpL ((QuotientAddGroup.eq_zero_iff p).mp h))
  let ψ : P →+ QZ := AddMonoidHom.comp χ (QuotientAddGroup.mk' L)
  have hψL : ∀ l ∈ L, ψ l = 0 := fun l hl => by
    change χ (QuotientAddGroup.mk l) = 0
    rw [(QuotientAddGroup.eq_zero_iff l).mpr hl, map_zero]
  have hnorm : ∀ x : QZ, ‖ex x‖ = 1 := fun x => by
    induction x using QuotientAddGroup.induction_on with
    | H q =>
      rw [ex_coe, show (2 * Real.pi * Complex.I * (q : ℂ) : ℂ) = ((2 * Real.pi * q : ℝ) : ℂ) * Complex.I by push_cast; ring]
      exact Complex.norm_exp_ofReal_mul_I _
  let σ₂ : 𝒲.Stabilizers (L ⊔ AddSubgroup.zmultiples p) := ⟨fun l => ex (ψ l) * σ₁.s l, fun l => by rw [norm_mul, hnorm, σ₁.norm, one_mul], fun l m => by
    rw [mul_smul, mul_smul, smul_mul_assoc, mul_smul_comm, σ₁.mul, smul_smul, smul_smul, ← ex_add, ← map_add]; rfl⟩
  have h₂ : ∀ l : L, σ₂.s ⟨l, hle l.2⟩ = σ.s l := fun l => by
    change ex (ψ l) * σ₁.s ⟨l, hle l.2⟩ = _
    rw [hψL l l.2, ex_zero, one_mul, h₁]
  have hval : ∀ τ : 𝒲.Stabilizers (L ⊔ AddSubgroup.zmultiples p), τ.s ⟨p, hpL'⟩ * τ.φ₀ (𝒲.W p) = 1 := fun τ => by
    have h := τ.φ₀_op ⟨p, hpL'⟩
    unfold PauliSystem.Stabilizers.op at h
    rwa [map_smul, smul_eq_mul] at h
  refine ⟨σ₁, σ₂, ground_of_le hle h₁ σ₁.isGroundState_φ₀, ground_of_le hle h₂ σ₂.isGroundState_φ₀, right_ne_zero_of_mul_eq_one (hval σ₁), right_ne_zero_of_mul_eq_one (hval σ₂), fun h => ?_⟩
  have h3 := hval σ₂
  rw [← h] at h3
  have h4 : ex (ψ p) * (σ₁.s ⟨p, hpL'⟩ * σ₁.φ₀ (𝒲.W p)) = 1 := by rw [← mul_assoc]; exact h3
  rw [hval σ₁, mul_one] at h4
  exact hχ (ex_eq_one h4)

/-- the theorem of the package, by the proof of `solution.md` -/
theorem iff_by_text {L : AddSubgroup P} (σ : 𝒲.Stabilizers L) (hL : ∀ l ∈ L, ∀ m ∈ L, ω l m = 0) :
    (∃! φ : A →ₗ[ℂ] ℂ, σ.IsGroundState φ) ↔ ∀ p, (∀ l ∈ L, ω l p = 0) → p ∈ L := by
  constructor
  · intro h p hp
    by_contra hpL
    obtain ⟨σ₁, σ₂, h1, h2, -, -, h3⟩ := text_proof σ hL hp hpL
    exact h3 (by rw [h.unique h1 h2])
  · intro h
    exact ⟨σ.φ₀, σ.isGroundState_φ₀, fun φ hφ => σ.ground_state_unique h hφ σ.isGroundState_φ₀⟩

end ext

end R22

#print axioms R22.exists_extension
#print axioms R22.exists_phases
#print axioms R22.text_proof
#print axioms R22.iff_by_text
