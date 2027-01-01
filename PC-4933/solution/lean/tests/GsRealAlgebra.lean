import GsEveryCode
import GsMatrices

/-!
R22, test 8: the operators of finite support on an **infinite** lattice of qudits satisfy the axioms of `PauliSystem`.

`D` is the finite abelian group of the states of the qudit(s) of one unit cell (`ℤ_d` for one qudit), `T` the set of the unit cells (a group, finite or infinite).  A configuration is a function
`k : T → D` of finite support (all cells but finitely many are in the state `0`), and `Conf T D →₀ ℂ` is the space of the finite superpositions of the states `|k⟩`, with the usual scalar product `ip`.  For
`p : T → D × Hom(D, ℚ/ℤ)` of finite support the operator `R p` is the product over the cells `t` of the shift by `(p t).1` and the phase `exp(2πi (p t).2(·))`:
`R p |k⟩ = exp(2πi Σ_t (p t).2(k t)) |k + (p ·).1⟩`.  The theorem `lattice_of_qudits`: the algebra `Tw β` of the tests of the package is the `*`-algebra spanned by these operators.
-/

open PC4933 ComplexConjugate Module

noncomputable section

set_option linter.unusedSectionVars false

namespace R22

variable (T D : Type*) [CommGroup T] [AddCommGroup D]

/-- the Pauli group of a unit cell -/
abbrev Cell := D × (D →+ QZ)
/-- the configurations of finite support -/
abbrev Conf := T →₀ D

/-- `β₀((a, χ), (b, ψ)) = χ(b)` -/
def b0 : Cell D →+ Cell D →+ QZ := AddMonoidHom.mk' (fun p => p.2.comp (AddMonoidHom.fst _ _)) (fun _ _ => rfl)

/-- the commutation form `ω₀((a, χ), (b, ψ)) = χ(b) - ψ(a)` of a unit cell -/
def om0 : Cell D →+ Cell D →+ QZ := b0 D - (b0 D).flip

theorem om0_apply (p q : Cell D) : om0 D p q = b0 D p q - b0 D q p := rfl

/-- a configuration as an `X`-type operator -/
def embX : Conf T D →+ Lat T (Cell D) := Finsupp.mapRange.addMonoidHom (AddMonoidHom.inl D (D →+ QZ))
/-- the `X` part of an operator -/
def xpart : Lat T (Cell D) →+ Conf T D := Finsupp.mapRange.addMonoidHom (AddMonoidHom.fst D (D →+ QZ))

variable {T D}

theorem embX_apply (k : Conf T D) (t : T) : embX T D k t = (k t, 0) := rfl
theorem xpart_apply (p : Lat T (Cell D)) (t : T) : xpart T D p t = (p t).1 := rfl

/-- the phase `Σ_t (p t).2 (k t)` -/
def phase (p : Lat T (Cell D)) (k : Conf T D) : QZ := lift (b0 D) p (embX T D k)

theorem phase_eq (p : Lat T (Cell D)) (k : Conf T D) : phase p k = ∑ᶠ t, (p t).2 (k t) := by
  change PC4933.comm (b0 D) p (embX T D k) = _
  unfold PC4933.comm
  exact finsum_congr fun t => by rw [embX_apply]; rfl

theorem phase_xpart (p q : Lat T (Cell D)) : phase p (xpart T D q) = lift (b0 D) p q := by
  change PC4933.comm (b0 D) p (embX T D (xpart T D q)) = PC4933.comm (b0 D) p q
  unfold PC4933.comm
  exact finsum_congr fun t => by rw [embX_apply, xpart_apply]; rfl

theorem phase_add_left (p q : Lat T (Cell D)) (k : Conf T D) : phase (p + q) k = phase p k + phase q k := by
  unfold phase; rw [map_add, AddMonoidHom.add_apply]
theorem phase_add_right (p : Lat T (Cell D)) (k l : Conf T D) : phase p (k + l) = phase p k + phase p l := by
  unfold phase; rw [map_add, map_add]
theorem phase_neg_left (p : Lat T (Cell D)) (k : Conf T D) : phase (-p) k = - phase p k := by
  unfold phase; rw [map_neg, AddMonoidHom.neg_apply]

/-- **the operator** `|k⟩ ↦ exp(2πi Σ_t (p t).2(k t)) |k + (p ·).1⟩` -/
def R (p : Lat T (Cell D)) : Module.End ℂ (Conf T D →₀ ℂ) := Finsupp.linearCombination ℂ fun k => Finsupp.single (k + xpart T D p) (ex (phase p k))

theorem R_single (p : Lat T (Cell D)) (k : Conf T D) (z : ℂ) : R p (Finsupp.single k z) = Finsupp.single (k + xpart T D p) (z * ex (phase p k)) := by
  unfold R
  rw [Finsupp.linearCombination_single, Finsupp.smul_single, smul_eq_mul]

theorem R_mul (p q : Lat T (Cell D)) : R p * R q = ex (lift (b0 D) p q) • R (p + q) := by
  refine Finsupp.lhom_ext fun k z => ?_
  change R p (R q (Finsupp.single k z)) = _
  rw [LinearMap.smul_apply, R_single, R_single, R_single, Finsupp.smul_single, smul_eq_mul, phase_add_right, phase_xpart, phase_add_left, map_add, ex_add, ex_add,
    show k + xpart T D q + xpart T D p = k + (xpart T D p + xpart T D q) by abel]
  congr 1; ring

theorem R_zero : R (0 : Lat T (Cell D)) = 1 := by
  refine Finsupp.lhom_ext fun k z => ?_
  rw [R_single, map_zero, add_zero, show phase (0 : Lat T (Cell D)) k = 0 by unfold phase; rw [map_zero]; rfl, ex_zero, mul_one]; rfl

/-- the scalar product, antilinear on the left -/
def ip (v w : Conf T D →₀ ℂ) : ℂ := v.sum fun k a => conj a * w k

theorem ip_single (k : Conf T D) (a : ℂ) (w : Conf T D →₀ ℂ) : ip (Finsupp.single k a) w = conj a * w k := Finsupp.sum_single_index (by rw [map_zero, zero_mul])
theorem ip_add_left (v v' w : Conf T D →₀ ℂ) : ip (v + v') w = ip v w + ip v' w := Finsupp.sum_add_index' (fun _ => by rw [map_zero, zero_mul]) (fun _ _ _ => by rw [map_add, add_mul])
theorem ip_zero_left (w : Conf T D →₀ ℂ) : ip 0 w = 0 := Finsupp.sum_zero_index
theorem ip_add_right (v w w' : Conf T D →₀ ℂ) : ip v (w + w') = ip v w + ip v w' := by
  unfold ip; rw [← Finsupp.sum_add]; exact Finsupp.sum_congr fun k _ => by
    change conj (v k) * (w k + w' k) = _; rw [mul_add]
theorem ip_zero_right (v : Conf T D →₀ ℂ) : ip v 0 = 0 := Finset.sum_eq_zero fun k _ => by change _ * (0 : ℂ) = 0; rw [mul_zero]
theorem ip_smul_right (z : ℂ) (v w : Conf T D →₀ ℂ) : ip v (z • w) = z * ip v w := by
  unfold ip Finsupp.sum; rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun k _ => by
    change conj (v k) * (z * w k) = z * (conj (v k) * w k); ring
theorem ip_smul_left (z : ℂ) (v w : Conf T D →₀ ℂ) : ip (z • v) w = conj z * ip v w := by
  induction v using Finsupp.induction_linear with
  | zero => rw [smul_zero, ip_zero_left, mul_zero]
  | add v v' h h' => rw [smul_add, ip_add_left, ip_add_left, h, h', mul_add]
  | single k a => rw [Finsupp.smul_single, ip_single, ip_single, smul_eq_mul, map_mul, mul_assoc]

/-- the adjoint of `R p` is `exp(2πi β(p, p)) R(-p)` -/
theorem R_adjoint (p : Lat T (Cell D)) (v w : Conf T D →₀ ℂ) : ip (ex (lift (b0 D) p p) • R (-p) v) w = ip v (R p w) := by
  induction v using Finsupp.induction_linear with
  | zero => rw [map_zero, smul_zero, ip_zero_left, ip_zero_left]
  | add v v' h h' => rw [map_add, smul_add, ip_add_left, ip_add_left, h, h']
  | single k a =>
    induction w using Finsupp.induction_linear with
    | zero => rw [map_zero, ip_zero_right, ip_zero_right]
    | add w w' h h' => rw [map_add, ip_add_right, ip_add_right, h, h']
    | single l b =>
      classical
      rw [R_single, R_single, Finsupp.smul_single, ip_single, ip_single, smul_eq_mul, map_neg, Finsupp.single_apply, Finsupp.single_apply]
      by_cases hk : k + -xpart T D p = l
      · have hl : k = l + xpart T D p := by rw [← hk, neg_add_cancel_right]
        rw [ite_eq_left hk, ite_eq_left hl, map_mul, map_mul, conj_ex, conj_ex, phase_neg_left, neg_neg, hl, phase_add_right, phase_xpart]
        have h1 : ex (-(lift (b0 D) p p)) * ex (phase p l + lift (b0 D) p p) = ex (phase p l) := by rw [← ex_add]; congr 1; abel
        calc ex (-(lift (b0 D) p p)) * (conj a * ex (phase p l + lift (b0 D) p p)) * b = conj a * (ex (-(lift (b0 D) p p)) * ex (phase p l + lift (b0 D) p p)) * b := by ring
          _ = _ := by rw [h1]; ring
      · rw [ite_eq_right hk, ite_eq_right (fun h => hk (by rw [h, add_neg_cancel_right])), mul_zero, mul_zero]

theorem ex_ne (x : QZ) : ex x ≠ 0 := ne_zero_of_norm (norm_ex x)

theorem R_comm (p q : Lat T (Cell D)) : R p * R q = ex (PC4933.comm (T := T) (om0 D) p q) • (R q * R p) := by
  rw [comm_lift (om0 D) (b0 D) (om0_apply D), R_mul, R_mul, smul_smul, ← ex_add, sub_add_cancel, add_comm]

/-- the operators `R p` are linearly independent -/
theorem R_indep : LinearIndependent ℂ (R : Lat T (Cell D) → Module.End ℂ (Conf T D →₀ ℂ)) := by
  have hinv : ∀ r : Lat T (Cell D), R r * (ex (-(lift (b0 D) r (-r))) • R (-r)) = 1 := fun r => by
    rw [mul_smul_comm, R_mul, smul_smul, ← ex_add, neg_add_cancel, ex_zero, one_smul, add_neg_cancel, R_zero]
  have h1 : (1 : Module.End ℂ (Conf T D →₀ ℂ)) ≠ 0 := fun h => by
    have := LinearMap.congr_fun h (Finsupp.single 0 1)
    have h2 : (Finsupp.single (0 : Conf T D) (1 : ℂ)) = 0 := this
    exact one_ne_zero (Finsupp.single_eq_zero.mp h2)
  refine indep_of_nondeg R (fun p h => h1 (by rw [← hinv p, h, zero_mul])) (fun r a h => by rw [← mul_one a, ← hinv r, ← mul_assoc, h, zero_mul]) R_comm (fun p q h => ?_)
  -- the form is nondegenerate: test with the operators in one cell
  refine Lat.ext fun t => om_nondeg _ _ fun v => ?_
  have key : ∀ p : Lat T (Cell D), PC4933.comm (T := T) (om0 D) ((Finsupp.single t v : T →₀ Cell D)) p = om v (p t) := fun p => by
    unfold PC4933.comm
    refine (finsum_eq_single _ t fun s hs => ?_).trans ?_
    · change om0 D ((Finsupp.single t v : T →₀ Cell D) s) (p s) = 0
      rw [Finsupp.single_eq_of_ne hs, map_zero, AddMonoidHom.zero_apply]
    · change om0 D ((Finsupp.single t v : T →₀ Cell D) t) (p t) = _
      rw [Finsupp.single_eq_same]; rfl
  rw [← key, ← key]; exact h _

/-- **The operators of finite support on a lattice of qudits form a `PauliSystem`.**  The abstract `*`-algebra `Tw β` is isomorphic, by `π`, to the algebra spanned by the operators `R p` on the
space of the finite superpositions of configurations; `π` maps `star` to the adjoint, and the basis element `W p` to the operator `R p`. -/
theorem lattice_of_qudits : ∃ (𝒲 : PauliSystem (PC4933.comm (T := T) (om0 D)) (GS.Tw (lift (T := T) (b0 D)))) (π : GS.Tw (lift (T := T) (b0 D)) →ₗ[ℂ] Module.End ℂ (Conf T D →₀ ℂ)),
    Function.Injective π ∧ π 1 = 1 ∧ (∀ a b, π (a * b) = π a * π b) ∧ (∀ a v w, ip (π (star a) v) w = ip v (π a w)) ∧
    (∀ p k, π (𝒲.W p) (Finsupp.single k 1) = ex (∑ᶠ t, (p t).2 (k t)) • Finsupp.single (k + xpart T D p) 1) := by
  let β := lift (T := T) (b0 D)
  have e : (PC4933.comm (T := T) (om0 D)) = fun p q => β p q - β q p := funext fun p => funext fun q => comm_lift (om0 D) (b0 D) (om0_apply D) p q
  let 𝒲 : PauliSystem (PC4933.comm (T := T) (om0 D)) (GS.Tw β) :=
    { W := (GS.twSystem β).W, star_mul_self := (GS.twSystem β).star_mul_self, mul_star_self := (GS.twSystem β).mul_star_self, mul := (GS.twSystem β).mul
      comm := fun p q => by rw [e]; exact (GS.twSystem β).comm p q
      indep := (GS.twSystem β).indep, span := (GS.twSystem β).span }
  let π : GS.Tw β →ₗ[ℂ] Module.End ℂ (Conf T D →₀ ℂ) := (Finsupp.linearCombination ℂ R : (Lat T (Cell D) →₀ ℂ) →ₗ[ℂ] _)
  have hπ : ∀ p x, π (GS.w β p x) = x • R p := fun p x => Finsupp.linearCombination_single ℂ x p
  refine ⟨𝒲, π, R_indep, ?_, ?_, ?_, ?_⟩
  · rw [GS.one_def, hπ, one_smul, R_zero]
  · intro a b
    induction a using GS.tw_induction with
    | h0 => rw [zero_mul, map_zero, zero_mul]
    | ha f f' hf hf' => rw [add_mul, map_add, map_add, add_mul, hf, hf']
    | hs p x =>
      induction b using GS.tw_induction with
      | h0 => rw [mul_zero, map_zero, mul_zero]
      | ha g g' hg hg' => rw [mul_add, map_add, map_add, mul_add, hg, hg']
      | hs q y => rw [GS.w_mul, hπ, hπ, hπ, smul_mul_smul_comm, R_mul, smul_smul]
  · intro a v w
    induction a using GS.tw_induction with
    | h0 => rw [star_zero, map_zero, LinearMap.zero_apply, LinearMap.zero_apply, ip_zero_left, ip_zero_right]
    | ha f f' hf hf' => rw [star_add, map_add, map_add, LinearMap.add_apply, LinearMap.add_apply, ip_add_left, ip_add_right, hf, hf']
    | hs p x =>
      rw [GS.star_w, hπ, hπ, LinearMap.smul_apply, LinearMap.smul_apply, ip_smul_right, ← R_adjoint, mul_smul, ip_smul_left, Complex.conj_conj]
  · intro p k
    change π (GS.w β p 1) _ = _
    rw [hπ, one_smul, R_single, one_mul, phase_eq, Finsupp.smul_single, smul_eq_mul, mul_one]

end R22

#print axioms R22.R_indep
#print axioms R22.lattice_of_qudits
