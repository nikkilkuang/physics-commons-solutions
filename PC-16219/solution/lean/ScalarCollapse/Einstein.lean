import ScalarCollapse.CauchySmooth

/-!
# Einstein's equations for the metric `-Ω² du dv + r² dS²`

The other files start from the reduced equations for `r`, `Ω²` and `φ`. In the files `Einstein*.lean` and
`CauchyEinstein*.lean` these equations are derived from Einstein's equations with a massless scalar field, `Ric - ½ R g = 2 T`,
`□φ = 0`, for the four-dimensional metric `-Ω² du dv + r² (dθ² + sin² θ dχ²)`. This file contains the definitions: the
Christoffel symbols, the Ricci tensor, the energy-momentum tensor and the wave operator, by their usual formulas in coordinates.
-/

open Set Filter Topology
open ScalarCollapse.CauchyCheck

noncomputable section

namespace ScalarCollapse.Einstein

/-- The partial derivative `∂F/∂x_i` of a function of the coordinates `x = (x 0, x 1, x 2, x 3)`. -/
def pd (i : Fin 4) (F : (Fin 4 → ℝ) → ℝ) (x : Fin 4 → ℝ) : ℝ :=
  deriv (fun t => F (Function.update x i t)) (x i)

/-- The metric `-Ω² du dv + r² (dθ² + sin² θ dχ²)` in the coordinates `x = (u, v, θ, χ)`. Here `R` is `r` and `O` is
`Ω²`, as functions of `(u, v)`. -/
def metric (R O : ℝ × ℝ → ℝ) (x : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, -O (x 0, x 1) / 2, 0, 0;
     -O (x 0, x 1) / 2, 0, 0, 0;
     0, 0, R (x 0, x 1) ^ 2, 0;
     0, 0, 0, R (x 0, x 1) ^ 2 * Real.sin (x 2) ^ 2]

variable (g : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) (ψ : (Fin 4 → ℝ) → ℝ)

/-- The Christoffel symbol `Γ^a_{bc} = ½ g^{ad} (∂_b g_{dc} + ∂_c g_{db} - ∂_d g_{bc})`. -/
def christoffel (a b c : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  1 / 2 * ∑ d, (g x)⁻¹ a d *
    (pd b (fun y => g y d c) x + pd c (fun y => g y d b) x - pd d (fun y => g y b c) x)

/-- The Ricci tensor `R_{bc} = ∂_a Γ^a_{bc} - ∂_c Γ^a_{ba} + Γ^a_{ad} Γ^d_{bc} - Γ^a_{cd} Γ^d_{ba}`. -/
def ricci (b c : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  ∑ a, (pd a (christoffel g a b c) x - pd c (christoffel g a b a) x +
    ∑ d, (christoffel g a a d x * christoffel g d b c x - christoffel g a c d x * christoffel g d b a x))

/-- The scalar curvature `g^{ab} R_{ab}`. -/
def scalarCurvature (x : Fin 4 → ℝ) : ℝ := ∑ a, ∑ b, (g x)⁻¹ a b * ricci g a b x

/-- The energy-momentum tensor of a massless scalar field, `T_{ab} = ∂_a ψ ∂_b ψ - ½ g_{ab} g^{cd} ∂_c ψ ∂_d ψ`. -/
def stress (a b : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  pd a ψ x * pd b ψ x - 1 / 2 * g x a b * ∑ c, ∑ d, (g x)⁻¹ c d * pd c ψ x * pd d ψ x

/-- The wave operator `□ψ = g^{ab} (∂_a ∂_b ψ - Γ^c_{ab} ∂_c ψ)`. -/
def box (x : Fin 4 → ℝ) : ℝ :=
  ∑ a, ∑ b, (g x)⁻¹ a b * (pd a (pd b ψ) x - ∑ c, christoffel g c a b x * pd c ψ x)

/-- Einstein's equations with a massless scalar field at the point `x`: `R_{ab} - ½ R g_{ab} = 2 T_{ab}` and `□ψ = 0`. -/
def EinsteinScalar (x : Fin 4 → ℝ) : Prop :=
  (∀ a b, ricci g a b x - 1 / 2 * scalarCurvature g x * g x a b = 2 * stress g ψ a b x) ∧ box g ψ x = 0

/-- `x` is a geodesic of the metric `g` with the affine parameter `s ∈ (b, a)`, and `x'` is its tangent vector:
`x''^i + Γ^i_{jk} x'^j x'^k = 0`. -/
def Geodesic (b a : ℝ) (x x' : ℝ → Fin 4 → ℝ) : Prop := ∀ s ∈ Ioo b a, ∀ i,
  HasDerivAt (fun t => x t i) (x' s i) s ∧
    HasDerivAt (fun t => x' t i) (-∑ j, ∑ k, christoffel g i j k (x s) * x' s j * x' s k) s

/-! ### Partial derivatives -/

lemma pd_congr {W : Set (Fin 4 → ℝ)} (hW : IsOpen W) {x : Fin 4 → ℝ} (hx : x ∈ W) {F G : (Fin 4 → ℝ) → ℝ}
    (h : ∀ y ∈ W, F y = G y) (i : Fin 4) : pd i F x = pd i G x := by
  have h1 : Continuous fun t : ℝ => Function.update x i t := continuous_const.update i continuous_id
  have h2 : ∀ᶠ t in 𝓝 (x i), Function.update x i t ∈ W := by
    refine h1.continuousAt.eventually (hW.mem_nhds ?_)
    show Function.update x i (x i) ∈ W
    rw [Function.update_eq_self]; exact hx
  exact Filter.EventuallyEq.deriv_eq (h2.mono fun t ht => h _ ht)

/-- a product of a function of `(u, v)` and a function of `θ` -/
def lift (f : ℝ × ℝ → ℝ) (k : ℝ → ℝ) (y : Fin 4 → ℝ) : ℝ := f (y 0, y 1) * k (y 2)

lemma pd0_lift (f : ℝ × ℝ → ℝ) (k : ℝ → ℝ) (x : Fin 4 → ℝ) :
    pd 0 (lift f k) x = pu f (x 0, x 1) * k (x 2) := by
  simp only [pd, lift, pu]
  simp [Function.update_of_ne]

lemma pd1_lift (f : ℝ × ℝ → ℝ) (k : ℝ → ℝ) (x : Fin 4 → ℝ) :
    pd 1 (lift f k) x = pv f (x 0, x 1) * k (x 2) := by
  simp only [pd, lift, pv]
  simp [Function.update_of_ne]

lemma pd2_lift (f : ℝ × ℝ → ℝ) (k : ℝ → ℝ) (x : Fin 4 → ℝ) :
    pd 2 (lift f k) x = f (x 0, x 1) * deriv k (x 2) := by
  simp only [pd, lift]
  simp [Function.update_of_ne]

lemma pd3_lift (f : ℝ × ℝ → ℝ) (k : ℝ → ℝ) (x : Fin 4 → ℝ) : pd 3 (lift f k) x = 0 := by
  simp only [pd, lift]
  simp [Function.update_of_ne]

lemma pd_zero (i : Fin 4) (x : Fin 4 → ℝ) : pd i (fun _ => 0) x = 0 := by simp [pd]

end ScalarCollapse.Einstein
