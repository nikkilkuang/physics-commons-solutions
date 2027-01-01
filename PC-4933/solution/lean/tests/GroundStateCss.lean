import PC4933.GroundState
import PC4933.Css
import XcubeCss

/-!
# The algebra of local operators and the ground state of a CSS code

A test of `GroundState.lean`: the structures can be realized.  For a biadditive `β : P × P → ℚ/ℤ` the finitely supported functions on `P` with the product `W(p) W(q) = exp(2πi β(p,q)) W(p+q)` form a
`*`-algebra `Tw β` with the basis `W(p)` (`twSystem`).  For a CSS code put `β(p, q) = ω(p_X, q)`; then `ω(p, q) = β(p, q) - β(q, p)`, and the operators `W(l)`, `l ∈ L`, form a group.
So every CSS code with `L = L^⊥`, in particular the X-cube code, has exactly one frustration-free ground state for this choice of the phases (`css_unique_groundState`).
The code without stabilizers has more than one (`no_stabilizers`).
-/

open Module PC4933 ComplexConjugate

noncomputable section

set_option linter.unusedSectionVars false

namespace GS

/-! ### phases -/

theorem ex_add (x y : QZ) : ex (x + y) = ex x * ex y := by
  induction x using QuotientAddGroup.induction_on with
  | H p => induction y using QuotientAddGroup.induction_on with
    | H q =>
      change ex ((p + q : ℚ) : QZ) = ex (p : QZ) * ex (q : QZ)
      rw [ex_coe, ex_coe, ex_coe, Rat.cast_add, mul_add, Complex.exp_add]

theorem conj_ex (x : QZ) : conj (ex x) = ex (-x) := by
  induction x using QuotientAddGroup.induction_on with
  | H q =>
    change conj (ex (q : QZ)) = ex ((-q : ℚ) : QZ)
    rw [ex_coe, ex_coe, ← Complex.exp_conj]; congr 1
    rw [map_mul, map_mul, map_mul, Complex.conj_I, Complex.conj_ofReal, Complex.conj_ofNat, Rat.cast_neg, map_ratCast]; ring

theorem ex_neg_mul (x : QZ) : ex (-x) * ex x = 1 := by rw [← ex_add, neg_add_cancel, ex_zero]

theorem norm_ex (x : QZ) : ‖ex x‖ = 1 := by
  have h : ((‖ex x‖ ^ 2 : ℝ) : ℂ) = 1 := by
    rw [← Complex.normSq_eq_norm_sq, Complex.normSq_eq_conj_mul_self, conj_ex, ex_neg_mul]
  have h1 : ‖ex x‖ ^ 2 = 1 := by exact_mod_cast h
  exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) two_ne_zero).mp h1

/-! ### the twisted group algebra -/

variable {P : Type*} [AddCommGroup P] (β : P →+ P →+ QZ)

/-- finitely supported functions on `P` -/
def Tw (_ : P →+ P →+ QZ) : Type _ := P →₀ ℂ

instance : AddCommGroup (Tw β) := inferInstanceAs (AddCommGroup (P →₀ ℂ))
instance : Module ℂ (Tw β) := inferInstanceAs (Module ℂ (P →₀ ℂ))

/-- the multiple `x` of the basis element `p` -/
def w (p : P) (x : ℂ) : Tw β := (Finsupp.single p x : P →₀ ℂ)

theorem w_add (p : P) (x y : ℂ) : w β p (x + y) = w β p x + w β p y := Finsupp.single_add p x y
theorem smul_w (c : ℂ) (p : P) (x : ℂ) : c • w β p x = w β p (c * x) := Finsupp.smul_single c p x

theorem tw_induction {C : Tw β → Prop} (f : Tw β) (h0 : C 0) (ha : ∀ f g, C f → C g → C (f + g)) (hs : ∀ p x, C (w β p x)) : C f :=
  Finsupp.induction_linear (motive := C) f h0 ha hs

/-- multiplication by `W(p)` from the left -/
def mulP (p : P) : Tw β →ₗ[ℂ] Tw β := (Finsupp.linearCombination ℂ (fun q => w β (p + q) (ex (β p q))) : (P →₀ ℂ) →ₗ[ℂ] Tw β)

theorem mulP_w (p q : P) (y : ℂ) : mulP β p (w β q y) = w β (p + q) (y * ex (β p q)) :=
  (Finsupp.linearCombination_single ℂ y q).trans (smul_w β _ _ _)

/-- the product, as a bilinear map -/
def mulL : Tw β →ₗ[ℂ] (Tw β →ₗ[ℂ] Tw β) := (Finsupp.linearCombination ℂ (mulP β) : (P →₀ ℂ) →ₗ[ℂ] (Tw β →ₗ[ℂ] Tw β))

theorem mulL_w (p q : P) (x y : ℂ) : mulL β (w β p x) (w β q y) = w β (p + q) (x * y * ex (β p q)) := by
  have h1 : mulL β (w β p x) = x • mulP β p := Finsupp.linearCombination_single ℂ x p
  rw [h1, LinearMap.smul_apply, mulP_w, smul_w, mul_assoc]

instance : Mul (Tw β) := ⟨fun f g => mulL β f g⟩
instance : One (Tw β) := ⟨w β 0 1⟩

theorem w_mul (p q : P) (x y : ℂ) : w β p x * w β q y = w β (p + q) (x * y * ex (β p q)) := mulL_w β p q x y
theorem one_def : (1 : Tw β) = w β 0 1 := rfl

theorem tw_add_mul (f g h : Tw β) : (f + g) * h = f * h + g * h := DFunLike.congr_fun (map_add (mulL β) f g) h
theorem tw_mul_add (f g h : Tw β) : f * (g + h) = f * g + f * h := map_add (mulL β f) g h
theorem tw_zero_mul (f : Tw β) : 0 * f = 0 := DFunLike.congr_fun (map_zero (mulL β)) f
theorem tw_mul_zero (f : Tw β) : f * 0 = 0 := map_zero (mulL β f)

theorem tw_mul_assoc (f g h : Tw β) : f * g * h = f * (g * h) := by
  induction f using tw_induction with
  | h0 => rw [tw_zero_mul, tw_zero_mul, tw_zero_mul]
  | ha f f' hf hf' => rw [tw_add_mul, tw_add_mul, tw_add_mul, hf, hf']
  | hs p x =>
    induction g using tw_induction with
    | h0 => rw [tw_mul_zero, tw_zero_mul, tw_mul_zero]
    | ha g g' hg hg' => rw [tw_mul_add, tw_add_mul, tw_add_mul, tw_mul_add, hg, hg']
    | hs q y =>
      induction h using tw_induction with
      | h0 => rw [tw_mul_zero, tw_mul_zero, tw_mul_zero]
      | ha h h' hh hh' => rw [tw_mul_add, tw_mul_add, tw_mul_add, hh, hh']
      | hs r z =>
        rw [w_mul, w_mul, w_mul, w_mul, add_assoc, map_add, map_add, AddMonoidHom.add_apply, ex_add, ex_add]
        congr 1; ring

theorem tw_one_mul (f : Tw β) : 1 * f = f := by
  induction f using tw_induction with
  | h0 => rw [tw_mul_zero]
  | ha f f' hf hf' => rw [tw_mul_add, hf, hf']
  | hs p x => rw [one_def, w_mul, zero_add, one_mul, map_zero, AddMonoidHom.zero_apply, ex_zero, mul_one]

theorem tw_mul_one (f : Tw β) : f * 1 = f := by
  induction f using tw_induction with
  | h0 => rw [tw_zero_mul]
  | ha f f' hf hf' => rw [tw_add_mul, hf, hf']
  | hs p x => rw [one_def, w_mul, add_zero, mul_one, map_zero, ex_zero, mul_one]

instance : Ring (Tw β) where
  __ := (inferInstance : AddCommGroup (Tw β))
  left_distrib := tw_mul_add β
  right_distrib := tw_add_mul β
  zero_mul := tw_zero_mul β
  mul_zero := tw_mul_zero β
  mul_assoc := tw_mul_assoc β
  one_mul := tw_one_mul β
  mul_one := tw_mul_one β

instance : Algebra ℂ (Tw β) := Algebra.ofModule (fun c f g => DFunLike.congr_fun (map_smul (mulL β) c f) g) (fun c f g => map_smul (mulL β f) c g)

/-- the adjoint: `(x W(p))^* = conj(x) exp(2πi β(p,p)) W(-p)` -/
def starL : Tw β →+ Tw β := (Finsupp.liftAddHom fun p => AddMonoidHom.mk' (fun x => w β (-p) (conj x * ex (β p p))) (fun x y => by rw [map_add, add_mul, w_add]) : (P →₀ ℂ) →+ Tw β)

theorem starL_w (p : P) (x : ℂ) : starL β (w β p x) = w β (-p) (conj x * ex (β p p)) := Finsupp.liftAddHom_apply_single _ p x

theorem star_star' (f : Tw β) : starL β (starL β f) = f := by
  induction f using tw_induction with
  | h0 => rw [map_zero, map_zero]
  | ha f f' hf hf' => rw [map_add, map_add, hf, hf']
  | hs p x =>
    rw [starL_w, starL_w, neg_neg, map_mul, Complex.conj_conj, conj_ex, map_neg, map_neg, AddMonoidHom.neg_apply, neg_neg, mul_assoc, ex_neg_mul, mul_one]

theorem star_mul' (f g : Tw β) : starL β (f * g) = starL β g * starL β f := by
  induction f using tw_induction with
  | h0 => rw [zero_mul, map_zero, mul_zero]
  | ha f f' hf hf' => rw [add_mul, map_add, map_add, mul_add, hf, hf']
  | hs p x =>
    induction g using tw_induction with
    | h0 => rw [mul_zero, map_zero, zero_mul]
    | ha g g' hg hg' => rw [mul_add, map_add, map_add, add_mul, hg, hg']
    | hs q y =>
      rw [w_mul, starL_w, starL_w, starL_w, w_mul, map_mul, map_mul, conj_ex, neg_add_rev]
      congr 1
      have h1 : ex (-(β p q)) * ex (β (p + q) (p + q)) = ex (β q q) * ex (β p p) * ex (β (-q) (-p)) := by
        rw [← ex_add, ← ex_add, ← ex_add]; congr 1
        simp only [map_add, map_neg, AddMonoidHom.add_apply, AddMonoidHom.neg_apply]; abel
      calc conj x * conj y * ex (-(β p q)) * ex (β (p + q) (p + q)) = conj x * conj y * (ex (-(β p q)) * ex (β (p + q) (p + q))) := by ring
        _ = conj y * ex (β q q) * (conj x * ex (β p p)) * ex (β (-q) (-p)) := by rw [h1]; ring

instance : StarRing (Tw β) where
  star := starL β
  star_involutive := star_star' β
  star_mul := star_mul' β
  star_add := map_add (starL β)

theorem star_w (p : P) (x : ℂ) : star (w β p x) = w β (-p) (conj x * ex (β p p)) := starL_w β p x

instance : StarModule ℂ (Tw β) where
  star_smul c f := by
    change starL β (c • f) = conj c • starL β f
    induction f using tw_induction with
    | h0 => rw [smul_zero, map_zero, smul_zero]
    | ha f f' hf hf' => rw [smul_add, map_add, map_add, smul_add, hf, hf']
    | hs p x => rw [smul_w, starL_w, starL_w, smul_w, map_mul, mul_assoc]

/-- the basis elements are a system of Pauli operators with the commutation form `β(p, q) - β(q, p)` -/
def twSystem : PauliSystem (fun p q => β p q - β q p) (Tw β) where
  W p := w β p 1
  star_mul_self p := by
    rw [star_w, w_mul, map_one, one_mul, mul_one, neg_add_cancel, map_neg, AddMonoidHom.neg_apply, mul_comm, ex_neg_mul]; rfl
  mul_star_self p := by
    rw [star_w, w_mul, map_one, one_mul, one_mul, add_neg_cancel, map_neg, mul_comm, ex_neg_mul]; rfl
  mul p q := ⟨ex (β p q), norm_ex _, by rw [w_mul, smul_w, one_mul, one_mul, mul_one]⟩
  comm p q := by
    rw [w_mul, w_mul, smul_w, one_mul, one_mul, one_mul, ← ex_add, sub_add_cancel, add_comm]
  indep := by
    have h := (Finsupp.basisSingleOne (R := ℂ) (ι := P)).linearIndependent
    rw [Finsupp.coe_basisSingleOne] at h
    exact h
  span := by
    intro f _
    induction f using tw_induction with
    | h0 => exact Submodule.zero_mem _
    | ha f f' hf hf' => exact Submodule.add_mem _ (hf trivial) (hf' trivial)
    | hs p x =>
      rw [← mul_one x, ← smul_w]
      exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨p, rfl⟩)

/-! ### CSS codes -/

section css

variable {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] (c : PauliCode T P₀) (h : c.CSS)

/-- `β(p, q) = ω(p_X, q)`, with the `X` part `p_X` of `p` -/
def βc : Lat T P₀ →+ Lat T P₀ →+ QZ :=
  AddMonoidHom.mk' (fun p => AddMonoidHom.mk' (fun q => PC4933.comm c.ω₀ (h.E p) q) (fun q q' => comm_add_right _ _ _ _)) (fun p p' => AddMonoidHom.ext fun q => by
    change PC4933.comm c.ω₀ (h.E (p + p')) q = PC4933.comm c.ω₀ (h.E p) q + PC4933.comm c.ω₀ (h.E p') q
    rw [map_add, comm_add_left])

theorem comm_eq (p q : Lat T P₀) : PC4933.comm c.ω₀ p q = βc c h p q - βc c h q p := by
  change _ = PC4933.comm c.ω₀ (h.E p) q - PC4933.comm c.ω₀ (h.E q) p
  rw [h.comm_E, c.comm_neg_symm (h.E q) p]; abel

/-- an algebra of local operators for the Pauli operators of a CSS code -/
def cssSystem : PauliSystem (PC4933.comm (T := T) c.ω₀) (Tw (βc c h)) where
  W := (twSystem (βc c h)).W
  star_mul_self := (twSystem (βc c h)).star_mul_self
  mul_star_self := (twSystem (βc c h)).mul_star_self
  mul := (twSystem (βc c h)).mul
  comm p q := by rw [comm_eq c h]; exact (twSystem (βc c h)).comm p q
  indep := (twSystem (βc c h)).indep
  span := (twSystem (βc c h)).span

/-- the operators `W(l)`, `l ∈ L`, are closed under multiplication -/
def cssStab : (cssSystem c h).Stabilizers c.L.toAddSubgroup where
  s _ := 1
  norm _ := norm_one
  mul l m := by
    have h1 : βc c h (l : Lat T P₀) (m : Lat T P₀) = 0 := (c.lagrangian m).mp m.2 _ (h.E_mem l.2)
    rw [one_smul, one_smul, one_smul]
    change w _ (l : Lat T P₀) 1 * w _ (m : Lat T P₀) 1 = w _ ((l : Lat T P₀) + m) 1
    rw [w_mul, h1, ex_zero, one_mul, one_mul]

/-- **Every CSS code with `L = L^⊥` has exactly one frustration-free ground state.** -/
theorem css_unique_groundState : ∃! φ : Tw (βc c h) →ₗ[ℂ] ℂ, (cssStab c h).IsGroundState φ :=
  (PauliSystem.unique_groundState_iff (cssStab c h)).mpr c.lagrangian

end css

/-- the X-cube code is the code that `PauliCode.ofUniqueGroundState` makes of its stabilizers and its unique ground state -/
theorem xcube_from_groundState (n : ℕ) [NeZero n] : ∃ h : ∃! φ : Tw (βc (XC.code n) (XC.css n)) →ₗ[ℂ] ℂ, (cssStab (XC.code n) (XC.css n)).IsGroundState φ,
    PauliCode.ofUniqueGroundState (XC.code n).ω₀ (XC.code n).alt (XC.code n).nondeg (XC.code n).L (cssSystem (XC.code n) (XC.css n)) (cssStab (XC.code n) (XC.css n)) h = XC.code n :=
  ⟨css_unique_groundState _ _, rfl⟩

/-- without stabilizers there is more than one state -/
theorem no_stabilizers {P : Type*} [AddCommGroup P] [Nontrivial P] (β : P →+ P →+ QZ) (σ : (twSystem β).Stabilizers ⊥) : ¬ ∃! φ : Tw β →ₗ[ℂ] ℂ, σ.IsGroundState φ := fun h => by
  obtain ⟨p, hp⟩ := exists_ne (0 : P)
  refine hp (AddSubgroup.mem_bot.mp (((PauliSystem.unique_groundState_iff σ).mp h p).mpr fun l hl => ?_))
  rw [AddSubgroup.mem_bot.mp hl, map_zero, map_zero, AddMonoidHom.zero_apply, sub_zero]

end GS

#print axioms GS.css_unique_groundState
#print axioms GS.xcube_from_groundState
#print axioms GS.no_stabilizers
