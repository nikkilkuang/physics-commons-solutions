import ScalarCollapse.Complete

/-! Written in review 46 (`reviews/review46_lean_statement.md`). , part 1: the open (k = -1) FRW universe with a massless scalar field in null coordinates
`1 < x`, `1 < y` (`x = e^(η-χ)`, `y = e^(η+χ)`), with `S = √(x²y²-1)`:
`r = (y-x) S/(xy)`, `φ = (√3/2) log((xy-1)/(xy+1))`, `m = (y-x)³/(2S³)`. All derivatives and equations. -/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse.Check.FRW

def O : Set (ℝ × ℝ) := {p | 1 < p.1 ∧ 1 < p.2}

def S (x y : ℝ) : ℝ := √(x ^ 2 * y ^ 2 - 1)
def c : ℝ := √3 / 2
def ell (x y : ℝ) : ℝ := Real.log (x * y - 1) - Real.log (x * y + 1)
def r0 (x y : ℝ) : ℝ := (y - x) * S x y / (x * y)
def la (x y : ℝ) : ℝ := (x * y ^ 3 - 1) / (y ^ 2 * S x y)
def n0 (x y : ℝ) : ℝ := -(x ^ 3 * y - 1) / (x ^ 2 * S x y)
def m0 (x y : ℝ) : ℝ := (y - x) ^ 3 / (2 * S x y ^ 3)
def ph (x y : ℝ) : ℝ := c * ell x y
def ph_x (x y : ℝ) : ℝ := c * (2 * y / S x y ^ 2)
def ph_y (x y : ℝ) : ℝ := c * (2 * x / S x y ^ 2)
/-- `∂_x λ = ∂_y ν` -/
def la_x (x y : ℝ) : ℝ := (x - y) / S x y ^ 3
def la_y (x y : ℝ) : ℝ := (3 * x ^ 2 * y ^ 2 - x * y ^ 3 - 2) / (y ^ 3 * S x y ^ 3)
def n0_x (x y : ℝ) : ℝ := -(3 * x ^ 2 * y ^ 2 - x ^ 3 * y - 2) / (x ^ 3 * S x y ^ 3)
def P0 (x y : ℝ) : ℝ := la x y * ph x y + c * (2 * (y - x) / (y * S x y))
def W0 (x y : ℝ) : ℝ := n0 x y * ph x y + c * (2 * (y - x) / (x * S x y))
def P0_x (x y : ℝ) : ℝ := la_x x y * ph x y
def P0_y (x y : ℝ) : ℝ := la_y x y * ph x y + c * (4 * x / (y ^ 2 * S x y))
def W0_x (x y : ℝ) : ℝ := n0_x x y * ph x y - c * (4 * y / (x ^ 2 * S x y))

variable {x y : ℝ}

lemma c_pos : 0 < c := by unfold c; positivity
lemma c_sq : c ^ 2 = 3 / 4 := by
  unfold c; rw [div_pow, Real.sq_sqrt (by norm_num)]; norm_num

lemma one_lt_xy (hx : 1 < x) (hy : 1 < y) : 1 < x * y := by nlinarith
lemma rad_pos (hx : 1 < x) (hy : 1 < y) : 0 < x ^ 2 * y ^ 2 - 1 := by
  have := one_lt_xy hx hy
  have h : x ^ 2 * y ^ 2 = (x * y) ^ 2 := by ring
  rw [h]; nlinarith
lemma S_pos (hx : 1 < x) (hy : 1 < y) : 0 < S x y := Real.sqrt_pos.2 (rad_pos hx hy)
lemma S_sq (hx : 1 < x) (hy : 1 < y) : S x y ^ 2 = x ^ 2 * y ^ 2 - 1 := Real.sq_sqrt (rad_pos hx hy).le

lemma S_dx (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun x => S x y) (x * y ^ 2 / S x y) x := by
  have h := ((((hasDerivAt_id x).pow 2).mul_const (y ^ 2)).sub_const 1).sqrt (rad_pos hx hy).ne'
  refine h.congr_deriv ?_
  change _ / (2 * S x y) = _
  have := (S_pos hx hy).ne'
  simp only [id]
  field_simp
  norm_num
lemma S_dy (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun y => S x y) (x ^ 2 * y / S x y) y := by
  have h := ((((hasDerivAt_id y).pow 2).const_mul (x ^ 2)).sub_const 1).sqrt (rad_pos hx hy).ne'
  refine h.congr_deriv ?_
  change _ / (2 * S x y) = _
  have := (S_pos hx hy).ne'
  simp only [id]
  field_simp
  norm_num

lemma ell_dx (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun x => ell x y) (2 * y / S x y ^ 2) x := by
  have h1 := one_lt_xy hx hy
  have a1 : x * y - 1 ≠ 0 := by linarith
  have a2 : x * y + 1 ≠ 0 := by linarith
  have h := ((((hasDerivAt_id x).mul_const y).sub_const 1).log a1).sub ((((hasDerivAt_id x).mul_const y).add_const 1).log a2)
  refine h.congr_deriv ?_
  rw [S_sq hx hy, show x ^ 2 * y ^ 2 - 1 = (x * y - 1) * (x * y + 1) by ring]
  simp only [id, one_mul]
  rw [div_sub_div _ _ a1 a2, div_eq_div_iff (mul_ne_zero a1 a2) (mul_ne_zero a1 a2)]
  ring
lemma ell_dy (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun y => ell x y) (2 * x / S x y ^ 2) y := by
  have h1 := one_lt_xy hx hy
  have a1 : x * y - 1 ≠ 0 := by linarith
  have a2 : x * y + 1 ≠ 0 := by linarith
  have h := ((((hasDerivAt_id y).const_mul x).sub_const 1).log a1).sub ((((hasDerivAt_id y).const_mul x).add_const 1).log a2)
  refine h.congr_deriv ?_
  rw [S_sq hx hy, show x ^ 2 * y ^ 2 - 1 = (x * y - 1) * (x * y + 1) by ring]
  simp only [id]
  field_simp
  ring

lemma ph_dx (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun x => ph x y) (ph_x x y) x := (ell_dx hx hy).const_mul c
lemma ph_dy (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun y => ph x y) (ph_y x y) y := (ell_dy hx hy).const_mul c

/-- the derivative of `x`-polynomials etc.: everything reduces to `S² = x²y²-1` -/
lemma r0_dx (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun x => r0 x y) (n0 x y) x := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  refine ((((hasDerivAt_id x).const_sub y).mul (S_dx hx hy)).div ((hasDerivAt_id x).mul_const y) (by simp [hx0, hy0])).congr_deriv ?_
  unfold n0
  simp only [id, Pi.mul_apply]
  generalize S x y = s at hS h2 ⊢
  field_simp
  grind
lemma r0_dy (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun y => r0 x y) (la x y) y := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  refine ((((hasDerivAt_id y).sub_const x).mul (S_dy hx hy)).div ((hasDerivAt_id y).const_mul x) (by simp [hx0, hy0])).congr_deriv ?_
  unfold la
  simp only [id, Pi.mul_apply]
  generalize S x y = s at hS h2 ⊢
  field_simp
  grind

lemma la_dx (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun x => la x y) (la_x x y) x := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  refine ((((hasDerivAt_id x).mul_const (y ^ 3)).sub_const 1).div ((S_dx hx hy).const_mul (y ^ 2)) (by simp [hS, hy0])).congr_deriv ?_
  unfold la_x
  simp only [id]
  generalize S x y = s at hS h2 ⊢
  field_simp
  grind
lemma la_dy (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun y => la x y) (la_y x y) y := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  refine (((((hasDerivAt_id y).pow 3).const_mul x).sub_const 1).div (((hasDerivAt_id y).pow 2).mul (S_dy hx hy)) (by simp [hS, hy0])).congr_deriv ?_
  unfold la_y
  simp only [id, Pi.mul_apply, Pi.pow_apply]
  generalize S x y = s at hS h2 ⊢
  push_cast
  field_simp
  linear_combination (x * y ^ 3 + 2) * h2
lemma n0_dy (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun y => n0 x y) (la_x x y) y := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  refine ((((hasDerivAt_id y).const_mul (x ^ 3)).sub_const 1).neg.div ((S_dy hx hy).const_mul (x ^ 2)) (by simp [hS, hx0])).congr_deriv ?_
  unfold la_x
  simp only [id, Pi.neg_apply]
  generalize S x y = s at hS h2 ⊢
  field_simp
  grind
lemma n0_dx (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun x => n0 x y) (n0_x x y) x := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  refine (((((hasDerivAt_id x).pow 3).mul_const y).sub_const 1).neg.div (((hasDerivAt_id x).pow 2).mul (S_dx hx hy)) (by simp [hS, hx0])).congr_deriv ?_
  unfold n0_x
  simp only [id, Pi.mul_apply, Pi.pow_apply, Pi.neg_apply]
  generalize S x y = s at hS h2 ⊢
  push_cast
  field_simp
  linear_combination (-(x ^ 3 * y + 2)) * h2

/-- `∂_v(rφ) = λφ + r φ_v`, `∂_u(rφ) = νφ + r φ_u` -/
lemma rph_dy (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun y => r0 x y * ph x y) (P0 x y) y := by
  have hS := (S_pos hx hy).ne'
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  refine ((r0_dy hx hy).mul (ph_dy hx hy)).congr_deriv ?_
  unfold P0 ph_y r0
  generalize S x y = s at hS ⊢
  field_simp
lemma rph_dx (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun x => r0 x y * ph x y) (W0 x y) x := by
  have hS := (S_pos hx hy).ne'
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  refine ((r0_dx hx hy).mul (ph_dx hx hy)).congr_deriv ?_
  unfold W0 ph_x r0
  generalize S x y = s at hS ⊢
  field_simp

lemma P0_dx (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun x => P0 x y) (P0_x x y) x := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  have h3 := ((((hasDerivAt_id x).const_sub y).const_mul 2).div ((S_dx hx hy).const_mul y) (by simp [hS, hy0])).const_mul c
  refine (((la_dx hx hy).mul (ph_dx hx hy)).add h3).congr_deriv ?_
  unfold P0_x ph_x la
  simp only [id]
  generalize ph x y = f
  generalize la_x x y = l
  generalize S x y = s at hS h2 ⊢
  field_simp
  grind
lemma P0_dy (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun y => P0 x y) (P0_y x y) y := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  have h3 := ((((hasDerivAt_id y).sub_const x).const_mul 2).div ((hasDerivAt_id y).mul (S_dy hx hy)) (by simp [hS, hy0])).const_mul c
  refine (((la_dy hx hy).mul (ph_dy hx hy)).add h3).congr_deriv ?_
  unfold P0_y ph_y la
  simp only [id, Pi.mul_apply]
  generalize ph x y = f
  generalize la_y x y = l
  generalize S x y = s at hS h2 ⊢
  field_simp
  grind
lemma W0_dy (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun y => W0 x y) (P0_x x y) y := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  have h3 := ((((hasDerivAt_id y).sub_const x).const_mul 2).div ((S_dy hx hy).const_mul x) (by simp [hS, hx0])).const_mul c
  refine (((n0_dy hx hy).mul (ph_dy hx hy)).add h3).congr_deriv ?_
  unfold P0_x ph_y n0
  simp only [id]
  generalize ph x y = f
  generalize la_x x y = l
  generalize S x y = s at hS h2 ⊢
  field_simp
  grind
lemma W0_dx (hx : 1 < x) (hy : 1 < y) : HasDerivAt (fun x => W0 x y) (W0_x x y) x := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  have h3 := ((((hasDerivAt_id x).const_sub y).const_mul 2).div ((hasDerivAt_id x).mul (S_dx hx hy)) (by simp [hS, hx0])).const_mul c
  refine (((n0_dx hx hy).mul (ph_dx hx hy)).add h3).congr_deriv ?_
  unfold W0_x ph_x n0
  simp only [id, Pi.mul_apply]
  generalize ph x y = f
  generalize n0_x x y = l
  generalize S x y = s at hS h2 ⊢
  field_simp
  grind

/-! ### signs and the mass -/
lemma num1 (hx : 1 < x) (hy : 1 < y) : 0 < x * y ^ 3 - 1 := by
  have h1 := one_lt_xy hx hy
  have h2 : 1 < y ^ 2 := by nlinarith
  have : x * y ^ 3 = (x * y) * y ^ 2 := by ring
  rw [this]; nlinarith
lemma num2 (hx : 1 < x) (hy : 1 < y) : 0 < x ^ 3 * y - 1 := by
  have h1 := one_lt_xy hx hy
  have h2 : 1 < x ^ 2 := by nlinarith
  have : x ^ 3 * y = (x * y) * x ^ 2 := by ring
  rw [this]; nlinarith
lemma la_pos (hx : 1 < x) (hy : 1 < y) : 0 < la x y := by
  have := S_pos hx hy; have := num1 hx hy
  unfold la; positivity
lemma n0_neg (hx : 1 < x) (hy : 1 < y) : n0 x y < 0 := by
  have := S_pos hx hy; have := num2 hx hy
  unfold n0; rw [neg_div]; exact neg_neg_of_pos (by positivity)

/-- `1 - 2m/r = (xy³-1)(x³y-1)/S⁴` for `x ≠ y` -/
lemma f_eq (hx : 1 < x) (hy : 1 < y) (hxy : x ≠ y) :
    1 - 2 * m0 x y / r0 x y = (x * y ^ 3 - 1) * (x ^ 3 * y - 1) / S x y ^ 4 := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  have hd : y - x ≠ 0 := sub_ne_zero.2 hxy.symm
  unfold m0 r0
  generalize S x y = s at hS h2 ⊢
  field_simp
  grind

lemma eq1 (hx : 1 < x) (hy : 1 < y) (hxy : x ≠ y) :
    la_x x y = (2 * m0 x y / r0 x y) / ((1 - 2 * m0 x y / r0 x y) * r0 x y) * la x y * n0 x y := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  have hd : y - x ≠ 0 := sub_ne_zero.2 hxy.symm
  have n1 := (num1 hx hy).ne'; have n2 := (num2 hx hy).ne'
  have hmu : 2 * m0 x y / r0 x y = (y - x) ^ 2 * (x * y) / S x y ^ 4 := by unfold m0 r0; field_simp
  rw [f_eq hx hy hxy, hmu]
  unfold la_x la n0 r0
  generalize S x y = s at hS h2 ⊢
  field_simp
  ring

lemma m0_dx (hx : 1 < x) (hy : 1 < y) (hxy : x ≠ y) : HasDerivAt (fun x => m0 x y)
    ((1 - 2 * m0 x y / r0 x y) * r0 x y ^ 2 * ph_x x y ^ 2 / (2 * n0 x y)) x := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  have hd : y - x ≠ 0 := sub_ne_zero.2 hxy.symm
  have n1 := (num1 hx hy).ne'; have n2 := (num2 hx hy).ne'
  have n1' : y ^ 3 * x - 1 ≠ 0 := by rw [mul_comm]; exact n1
  have n2' : y * x ^ 3 - 1 ≠ 0 := by rw [mul_comm]; exact n2
  refine ((((hasDerivAt_id x).const_sub y).pow 3).div (((S_dx hx hy).pow 3).const_mul 2) (by simp [hS])).congr_deriv ?_
  rw [f_eq hx hy hxy]
  unfold ph_x r0 n0
  rw [mul_pow c, c_sq]
  simp only [id, Pi.pow_apply]
  generalize S x y = s at hS h2 ⊢
  push_cast
  field_simp
  grind
lemma m0_dy (hx : 1 < x) (hy : 1 < y) (hxy : x ≠ y) : HasDerivAt (fun y => m0 x y)
    ((1 - 2 * m0 x y / r0 x y) * r0 x y ^ 2 * ph_y x y ^ 2 / (2 * la x y)) y := by
  have hS := (S_pos hx hy).ne'; have h2 := S_sq hx hy
  have hx0 : x ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  have hd : y - x ≠ 0 := sub_ne_zero.2 hxy.symm
  have n1 := (num1 hx hy).ne'; have n2 := (num2 hx hy).ne'
  have n1' : y ^ 3 * x - 1 ≠ 0 := by rw [mul_comm]; exact n1
  have n2' : y * x ^ 3 - 1 ≠ 0 := by rw [mul_comm]; exact n2
  refine ((((hasDerivAt_id y).sub_const x).pow 3).div (((S_dy hx hy).pow 3).const_mul 2) (by simp [hS])).congr_deriv ?_
  rw [f_eq hx hy hxy]
  unfold ph_y r0 la
  rw [mul_pow c, c_sq]
  simp only [id, Pi.pow_apply]
  generalize S x y = s at hS h2 ⊢
  push_cast
  field_simp
  grind

end ScalarCollapse.Check.FRW
