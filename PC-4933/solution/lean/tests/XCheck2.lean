
import XcubeBFC2
open Module PC4933 XC R11.Ex CategoryTheory

set_option linter.unusedSectionVars false
set_option linter.unusedSimpArgs false

noncomputable section
namespace R13
variable (n : ℕ) [NeZero n]

theorem dmod_ext_cell {f g : DMod QZ T3 (Lat T3 (Cell n))} (h : ∀ j, f (ins n j (XC.δ n)) = g (ins n j (XC.δ n))) : f = g := by
  have h1 : ∀ j a, f (ins n j a) = g (ins n j a) := fun j a => by
    obtain ⟨r, rfl⟩ := exists_smul_δ n a
    rw [map_smul (ins n j), LinearMap.map_smulₛₗ, LinearMap.map_smulₛₗ, h]
  refine LinearMap.ext fun q => ?_
  rw [← op_cmp n q]; unfold op
  rw [map_sum, map_sum]
  exact Finset.sum_congr rfl fun μ _ => by rw [map_add, map_add, h1, h1]

/-- the braiding in degree 0 of the X-cube complex is the commutation form of the code: the coefficient of `h` in `λ₀(p)(q)` is the commutation phase of `h q` and `p` -/
theorem lam₀_is_comm (p q : Lat T3 (Cell n)) (h : T3) : (lam₀ n coeffQZ p q) h = comm (code n).ω₀ (tr h • q) p := by
  have key : lam₀ n coeffQZ p = toD (com n p) := by
    refine dmod_ext_cell n fun ⟨μ, s⟩ => ?_
    have e2 : (toD (com n p) : DMod QZ T3 (Lat T3 (Cell n))) (ins n (μ, s) (XC.δ n)) = gf (com n p) (ins n (μ, s) (XC.δ n)) := rfl
    rw [e2, lam₀_apply, Finset.sum_eq_single μ]
    · fin_cases s
      · change cl n coeffQZ (cmp n (μ, 1) p) (cmp n (μ, 0) (ins n (μ, 0) (XC.δ n))) - cl n coeffQZ (cmp n (μ, 0) p) (cmp n (μ, 1) (ins n (μ, 0) (XC.δ n))) = gf (com n p) (ins n (μ, 0) (XC.δ n))
        rw [cmp_ins_same, cmp_ins_ne n (by simp), map_zero, sub_zero, cl_δ, gf_ins_X]; rfl
      · change cl n coeffQZ (cmp n (μ, 1) p) (cmp n (μ, 0) (ins n (μ, 1) (XC.δ n))) - cl n coeffQZ (cmp n (μ, 0) p) (cmp n (μ, 1) (ins n (μ, 1) (XC.δ n))) = gf (com n p) (ins n (μ, 1) (XC.δ n))
        rw [cmp_ins_same, cmp_ins_ne n (by simp), map_zero, zero_sub, cl_δ, gf_ins_Z]; rfl
    · intro κ _ hκ
      rw [cmp_ins_ne n (by simp [hκ]), cmp_ins_ne n (by simp [hκ]), map_zero, map_zero, sub_zero]
    · intro h; exact absurd (Finset.mem_univ _) h
  rw [key]; rfl

/-- the three generators -/
theorem hinv (g : T3) (x : Lat T3 (Cell n)) : tr g⁻¹ • tr g • x = x := by rw [← tr_mul_smul, inv_mul_cancel, tr_one_smul]
theorem zero_vec : (![0, 0, 0] : Fin 3 → Lat T3 (ZMod n)) = 0 := by funext i; fin_cases i <;> rfl
theorem d₁_1 : d₁ n (XC.δ n, 0, 0) = cube n := by
  rw [d₁_apply]; unfold XC.gen cube
  simp only [add_zero, neg_zero, smul_zero, zero_vec]
theorem d₁_2 : d₁ n (0, XC.δ n, 0) = -(vertex n 2) := by
  rw [d₁_apply]; unfold XC.gen vertex leg op
  simp only [show (2 : Fin 3) + 1 = 0 from rfl, show (2 : Fin 3) + 2 = 1 from rfl, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, smul_zero, map_zero, zero_add, add_zero, D_smul, smul_neg, smul_sub, map_sub, map_neg, map_smul, hinv]
  abel
theorem d₁_3 : d₁ n (0, 0, XC.δ n) = vertex n 1 := by
  rw [d₁_apply]; unfold XC.gen vertex leg op
  simp only [show (1 : Fin 3) + 1 = 2 from rfl, show (1 : Fin 3) + 2 = 0 from rfl, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, smul_zero, map_zero, zero_add, add_zero, D_smul, smul_neg, smul_sub, map_sub, map_neg, map_smul, hinv]
  abel

/-- the differential `d₀` is the syndrome map, i.e. `d₀ = d₁^* Ω`: the three components are the commutation phases with the translates of the three generators -/
theorem d₀_is_syndrome (q : Lat T3 (Cell n)) (h : T3) :
    frac n ((d₀ n q).1 h) = comm (code n).ω₀ (tr h • d₁ n (XC.δ n, 0, 0)) q ∧
    frac n ((d₀ n q).2.1 h) = comm (code n).ω₀ (tr h • d₁ n (0, XC.δ n, 0)) q ∧
    frac n ((d₀ n q).2.2 h) = comm (code n).ω₀ (tr h • d₁ n (0, 0, XC.δ n)) q := by
  rw [d₁_1, d₁_2, d₁_3, d₀_apply]
  refine ⟨?_, ?_, ?_⟩
  · exact (DFunLike.congr_fun (gf_cube n q) h).symm
  · have h1 := DFunLike.congr_fun (gf_vertex n q 2) h
    have h2 : comm (code n).ω₀ (tr h • -(vertex n 2)) q = -(comm (code n).ω₀ (tr h • vertex n 2) q) := by
      rw [smul_neg]
      exact eq_neg_of_add_eq_zero_left (by rw [← comm_add_left, neg_add_cancel]; unfold PC4933.comm; simp)
    rw [h2]
    change frac n (-(Mcr n 2 q h)) = _
    rw [map_neg]; exact congrArg Neg.neg h1.symm
  · exact (DFunLike.congr_fun (gf_vertex n q 1) h).symm

#print axioms lam₀_is_comm
#print axioms d₀_is_syndrome
end R13
