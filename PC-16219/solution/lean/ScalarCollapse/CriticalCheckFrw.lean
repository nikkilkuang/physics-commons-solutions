import ScalarCollapse.CriticalMain

/-!
# Check: a family of collapsing universes (characteristic data)

`frw e`, `e ≥ 0`: the collapsing flat Robertson–Walker solution with a massless scalar field,
`g = A (-dη² + dx² + x² dS²)`, `A = 1 - e (η - 1)`, `φ = (√3/2) log A`, on the part where
`∂_v r > 0`, in null coordinates that are relabelled (function `K e`) so that the whole initial cone
up to the apparent horizon has labels `1 ≤ v < ∞`. For `e = 0` this is Minkowski space.
`fam_facts`: this family of maximal developments satisfies the hypotheses `Maximal`, `ContDepAt`,
`S 0` complete, `S 1` not complete, and its critical solution is Minkowski space. So these
hypotheses do not contradict each other, and the conditions on the data cannot be dropped: the members
of the family with `e > 0` are not normalised (`frw_not_normalised`).

Written by the referee of `reviews/review48_lean_critical_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.unusedVariables false
set_option maxHeartbeats 2000000
noncomputable section

namespace ScalarCollapse.CriticalCheckFrw

def X (e t : ℝ) : ℝ := (1 + 3 / 4 * e * (t - 1))⁻¹
def K (e t : ℝ) : ℝ := (t - 1) * X e t
def A (e u v : ℝ) : ℝ := 1 - e / 2 * (K e u + K e v)
def xx (e u v : ℝ) : ℝ := (K e v - K e u) / 2
def B (e u v : ℝ) : ℝ := 2 * A e u v - e * xx e u v
def B2 (e u v : ℝ) : ℝ := 2 * A e u v + e * xx e u v
def s (e u v : ℝ) : ℝ := (√(A e u v))⁻¹
def ph (e u v : ℝ) : ℝ := √3 / 2 * Real.log (A e u v)

variable {e u v t : ℝ}

/-! ### one-variable functions -/

lemma den_pos (he : 0 ≤ e) (ht : 1 ≤ t) : 0 < 1 + 3 / 4 * e * (t - 1) := by
  have : 0 ≤ e * (t - 1) := mul_nonneg he (by linarith)
  linarith

lemma X_pos (he : 0 ≤ e) (ht : 1 ≤ t) : 0 < X e t := inv_pos.2 (den_pos he ht)

lemma X_mul (he : 0 ≤ e) (ht : 1 ≤ t) : X e t * (1 + 3 / 4 * e * (t - 1)) = 1 :=
  inv_mul_cancel₀ (den_pos he ht).ne'

lemma X_deriv (he : 0 ≤ e) (ht : 1 ≤ t) : HasDerivAt (X e) (-(3 / 4 * e) * X e t ^ 2) t := by
  have h1 : HasDerivAt (fun t => 1 + 3 / 4 * e * (t - 1)) (3 / 4 * e) t := by
    simpa using (((hasDerivAt_id t).sub_const 1).const_mul (3 / 4 * e)).const_add 1
  refine (h1.fun_inv (den_pos he ht).ne').congr_deriv ?_
  unfold X
  rw [inv_pow, div_eq_mul_inv]

lemma K_deriv (he : 0 ≤ e) (ht : 1 ≤ t) : HasDerivAt (K e) (X e t ^ 2) t := by
  have h1 : HasDerivAt (fun t : ℝ => t - 1) 1 t := (hasDerivAt_id t).sub_const 1
  refine (h1.fun_mul (X_deriv he ht)).congr_deriv ?_
  linear_combination -(X e t) * X_mul he ht

lemma K_sub (he : 0 ≤ e) (hu : 1 ≤ u) (hv : 1 ≤ v) :
    K e v - K e u = (v - u) * X e u * X e v := by
  have h1 := X_mul he hu
  have h2 := X_mul he hv
  unfold K
  linear_combination (-(v - 1) * X e v) * h1 + ((u - 1) * X e u) * h2

lemma K_mono (he : 0 ≤ e) (hu : 1 ≤ u) (huv : u ≤ v) : K e u ≤ K e v := by
  have h := K_sub he hu (hu.trans huv)
  have h1 := X_pos he hu
  have h2 := X_pos he (hu.trans huv)
  have : 0 ≤ (v - u) * X e u * X e v := by
    have : 0 ≤ v - u := by linarith
    positivity
  linarith

lemma K_one : K e 1 = 0 := by simp [K]

lemma K_lt (he : 0 ≤ e) (ht : 1 ≤ t) : 1 - 3 / 4 * e * K e t = X e t := by
  have h1 := X_mul he ht
  unfold K
  linear_combination -h1

/-! ### derivatives of the basic functions of two variables -/

lemma xx_pos (he : 0 ≤ e) (hu : 1 ≤ u) (huv : u < v) : 0 < xx e u v := by
  have h := K_sub he hu (hu.trans huv.le)
  have h1 := X_pos he hu
  have h2 := X_pos he (hu.trans huv.le)
  unfold xx
  rw [h]
  have : 0 < v - u := by linarith
  positivity

lemma xx_nonneg (he : 0 ≤ e) (hu : 1 ≤ u) (huv : u ≤ v) : 0 ≤ xx e u v := by
  have := K_mono he hu huv
  unfold xx
  linarith

lemma A_pos (he : 0 ≤ e) (hu : 1 ≤ u) (huv : u ≤ v) (hB : 0 < B e u v) : 0 < A e u v := by
  have h1 := mul_nonneg he (xx_nonneg he hu huv)
  unfold B at hB
  linarith

lemma A_le_one (he : 0 ≤ e) (hu : 1 ≤ u) (huv : u ≤ v) : A e u v ≤ 1 := by
  have h1 : 0 ≤ K e u := by have := K_mono he le_rfl hu; rwa [K_one] at this
  have h2 := K_mono he hu huv
  have h3 : 0 ≤ e * (K e u + K e v) := mul_nonneg he (by linarith)
  unfold A
  linarith

lemma s_pos (hA : 0 < A e u v) : 0 < s e u v := inv_pos.2 (Real.sqrt_pos.2 hA)

lemma As (hA : 0 < A e u v) : A e u v * s e u v ^ 2 = 1 := by
  unfold s
  rw [inv_pow, Real.sq_sqrt hA.le]
  exact mul_inv_cancel₀ hA.ne'

lemma A_v (he : 0 ≤ e) (hv : 1 ≤ v) : HasDerivAt (fun y => A e u y) (-(e / 2) * X e v ^ 2) v := by
  refine ((((K_deriv he hv).const_add (K e u)).const_mul (e / 2)).const_sub 1).congr_deriv ?_
  ring

lemma A_u (he : 0 ≤ e) (hu : 1 ≤ u) : HasDerivAt (fun x => A e x v) (-(e / 2) * X e u ^ 2) u := by
  refine ((((K_deriv he hu).add_const (K e v)).const_mul (e / 2)).const_sub 1).congr_deriv ?_
  ring

lemma xx_v (he : 0 ≤ e) (hv : 1 ≤ v) : HasDerivAt (fun y => xx e u y) (X e v ^ 2 / 2) v :=
  ((K_deriv he hv).sub_const (K e u)).div_const 2

lemma xx_u (he : 0 ≤ e) (hu : 1 ≤ u) : HasDerivAt (fun x => xx e x v) (-(X e u ^ 2 / 2)) u := by
  refine (((K_deriv he hu).const_sub (K e v)).div_const 2).congr_deriv ?_
  ring

lemma B_v (he : 0 ≤ e) (hv : 1 ≤ v) : HasDerivAt (fun y => B e u y) (-(3 / 2 * e) * X e v ^ 2) v := by
  refine (((A_v he hv).const_mul 2).fun_sub ((xx_v he hv).const_mul e)).congr_deriv ?_
  ring

lemma B_u (he : 0 ≤ e) (hu : 1 ≤ u) : HasDerivAt (fun x => B e x v) (-(e / 2) * X e u ^ 2) u := by
  refine (((A_u he hu).const_mul 2).fun_sub ((xx_u he hu).const_mul e)).congr_deriv ?_
  ring

lemma B2_v (he : 0 ≤ e) (hv : 1 ≤ v) : HasDerivAt (fun y => B2 e u y) (-(e / 2) * X e v ^ 2) v := by
  refine (((A_v he hv).const_mul 2).fun_add ((xx_v he hv).const_mul e)).congr_deriv ?_
  ring

lemma B2_u (he : 0 ≤ e) (hu : 1 ≤ u) :
    HasDerivAt (fun x => B2 e x v) (-(3 / 2 * e) * X e u ^ 2) u := by
  refine (((A_u he hu).const_mul 2).fun_add ((xx_u he hu).const_mul e)).congr_deriv ?_
  ring

lemma s_aux {f : ℝ → ℝ} {f' z : ℝ} (hf : HasDerivAt f f' z) (h0 : 0 < f z) :
    HasDerivAt (fun y => (√(f y))⁻¹) (-(f' / 2) * (√(f z))⁻¹ ^ 3) z := by
  have h1 := Real.sqrt_pos.2 h0
  refine ((hf.sqrt h0.ne').fun_inv h1.ne').congr_deriv ?_
  field_simp

lemma s_v (he : 0 ≤ e) (hv : 1 ≤ v) (hA : 0 < A e u v) :
    HasDerivAt (fun y => s e u y) (e / 4 * X e v ^ 2 * s e u v ^ 3) v := by
  refine (s_aux (A_v he hv) hA).congr_deriv ?_
  unfold s
  ring

lemma s_u (he : 0 ≤ e) (hu : 1 ≤ u) (hA : 0 < A e u v) :
    HasDerivAt (fun x => s e x v) (e / 4 * X e u ^ 2 * s e u v ^ 3) u := by
  refine (s_aux (A_u he hu) hA).congr_deriv ?_
  unfold s
  ring

lemma inv_A (hA : 0 < A e u v) : (A e u v)⁻¹ = s e u v ^ 2 := by
  have := As hA
  field_simp
  linarith

lemma ph_v (he : 0 ≤ e) (hv : 1 ≤ v) (hA : 0 < A e u v) :
    HasDerivAt (fun y => ph e u y) (-(√3 * e / 4) * X e v ^ 2 * s e u v ^ 2) v := by
  refine (((A_v he hv).log hA.ne').const_mul (√3 / 2)).congr_deriv ?_
  rw [div_eq_mul_inv (-(e / 2) * X e v ^ 2), inv_A hA]
  ring

lemma ph_u (he : 0 ≤ e) (hu : 1 ≤ u) (hA : 0 < A e u v) :
    HasDerivAt (fun x => ph e x v) (-(√3 * e / 4) * X e u ^ 2 * s e u v ^ 2) u := by
  refine (((A_u he hu).log hA.ne').const_mul (√3 / 2)).congr_deriv ?_
  rw [div_eq_mul_inv (-(e / 2) * X e u ^ 2), inv_A hA]
  ring

lemma X2_deriv (he : 0 ≤ e) (ht : 1 ≤ t) :
    HasDerivAt (fun t => X e t ^ 2) (-(3 / 2 * e) * X e t ^ 3) t := by
  refine ((X_deriv he ht).fun_pow 2).congr_deriv ?_
  push_cast
  ring

/-! ### joint continuity in `(e, u, v)` -/

lemma X_cont (he : 0 ≤ e) (ht : 1 ≤ t) :
    ContinuousAt (fun z : ℝ × ℝ => X z.1 z.2) (e, t) := by
  have h : ContinuousAt (fun z : ℝ × ℝ => 1 + 3 / 4 * z.1 * (z.2 - 1)) (e, t) := by fun_prop
  exact h.inv₀ (den_pos he ht).ne'

/-- The functions of the family as functions of `z = (e, (u, v))`. -/
structure ContAll (z0 : ℝ × ℝ × ℝ) : Prop where
  X1 : ContinuousAt (fun z : ℝ × ℝ × ℝ => X z.1 z.2.1) z0
  X2 : ContinuousAt (fun z : ℝ × ℝ × ℝ => X z.1 z.2.2) z0
  A : ContinuousAt (fun z : ℝ × ℝ × ℝ => A z.1 z.2.1 z.2.2) z0
  x : ContinuousAt (fun z : ℝ × ℝ × ℝ => xx z.1 z.2.1 z.2.2) z0
  B : ContinuousAt (fun z : ℝ × ℝ × ℝ => B z.1 z.2.1 z.2.2) z0
  B2 : ContinuousAt (fun z : ℝ × ℝ × ℝ => B2 z.1 z.2.1 z.2.2) z0

lemma contAll (he : 0 ≤ e) (hu : 1 ≤ u) (hv : 1 ≤ v) : ContAll (e, u, v) := by
  have h1 : ContinuousAt (fun z : ℝ × ℝ × ℝ => X z.1 z.2.1) (e, u, v) :=
    ContinuousAt.comp (f := fun z : ℝ × ℝ × ℝ => ((z.1, z.2.1) : ℝ × ℝ)) (x := (e, u, v))
      (X_cont he hu) (by fun_prop)
  have h2 : ContinuousAt (fun z : ℝ × ℝ × ℝ => X z.1 z.2.2) (e, u, v) :=
    ContinuousAt.comp (f := fun z : ℝ × ℝ × ℝ => ((z.1, z.2.2) : ℝ × ℝ)) (x := (e, u, v))
      (X_cont he hv) (by fun_prop)
  have h3 : ContinuousAt (fun z : ℝ × ℝ × ℝ => K z.1 z.2.1) (e, u, v) := by
    unfold K; exact (by fun_prop : ContinuousAt (fun z : ℝ × ℝ × ℝ => z.2.1 - 1) _).mul h1
  have h4 : ContinuousAt (fun z : ℝ × ℝ × ℝ => K z.1 z.2.2) (e, u, v) := by
    unfold K; exact (by fun_prop : ContinuousAt (fun z : ℝ × ℝ × ℝ => z.2.2 - 1) _).mul h2
  have h0 : ContinuousAt (fun z : ℝ × ℝ × ℝ => z.1) (e, u, v) := by fun_prop
  have h5 : ContinuousAt (fun z : ℝ × ℝ × ℝ => A z.1 z.2.1 z.2.2) (e, u, v) := by
    unfold A; exact continuousAt_const.sub ((h0.div_const 2).mul (h3.add h4))
  have h6 : ContinuousAt (fun z : ℝ × ℝ × ℝ => xx z.1 z.2.1 z.2.2) (e, u, v) := by
    unfold xx; exact (h4.sub h3).div_const 2
  exact ⟨h1, h2, h5, h6, (continuousAt_const.mul h5).sub (h0.mul h6),
    (continuousAt_const.mul h5).add (h0.mul h6)⟩

lemma s_cont (hc : ContAll (e, u, v)) (hA : 0 < A e u v) :
    ContinuousAt (fun z : ℝ × ℝ × ℝ => s z.1 z.2.1 z.2.2) (e, u, v) :=
  (Real.continuous_sqrt.continuousAt.comp hc.A).inv₀ (Real.sqrt_pos.2 hA).ne'

lemma ph_cont (hc : ContAll (e, u, v)) (hA : 0 < A e u v) :
    ContinuousAt (fun z : ℝ × ℝ × ℝ => ph z.1 z.2.1 z.2.2) (e, u, v) :=
  continuousAt_const.mul (hc.A.log hA.ne')

/-! ### the fields -/

def fr (e u v : ℝ) : ℝ := A e u v * s e u v * xx e u v
def fm (e u v : ℝ) : ℝ := e ^ 2 * xx e u v ^ 3 * s e u v ^ 3 / 8
def fl (e u v : ℝ) : ℝ := X e v ^ 2 * B e u v * s e u v / 4
def fn (e u v : ℝ) : ℝ := -(X e u ^ 2 * B2 e u v * s e u v / 4)
def fP (e u v : ℝ) : ℝ := X e v ^ 2 * (B e u v * ph e u v - √3 * e * xx e u v) * s e u v / 4
def fW (e u v : ℝ) : ℝ := -(X e u ^ 2 * (B2 e u v * ph e u v + √3 * e * xx e u v) * s e u v / 4)
def fluv (e u v : ℝ) : ℝ := -(e ^ 2 * xx e u v * s e u v ^ 3 * X e u ^ 2 * X e v ^ 2 / 16)
def flv (e u v : ℝ) : ℝ := -(3 / 8 * e) * X e v ^ 3 * B e u v * s e u v -
  3 / 8 * e * X e v ^ 4 * s e u v + e / 16 * X e v ^ 4 * B e u v * s e u v ^ 3
def fnu (e u v : ℝ) : ℝ := 3 / 8 * e * X e u ^ 3 * B2 e u v * s e u v +
  3 / 8 * e * X e u ^ 4 * s e u v - e / 16 * X e u ^ 4 * B2 e u v * s e u v ^ 3
def fPv (e u v : ℝ) : ℝ :=
  -(3 / 8 * e) * X e v ^ 3 * (B e u v * ph e u v - √3 * e * xx e u v) * s e u v +
  X e v ^ 4 * (-(3 / 2 * e) * ph e u v - √3 * e / 4 * s e u v ^ 2 * B e u v - √3 * e / 2) *
    s e u v / 4 +
  e / 16 * X e v ^ 4 * (B e u v * ph e u v - √3 * e * xx e u v) * s e u v ^ 3
def fWu (e u v : ℝ) : ℝ :=
  -(-(3 / 8 * e) * X e u ^ 3 * (B2 e u v * ph e u v + √3 * e * xx e u v) * s e u v +
  X e u ^ 4 * (-(3 / 2 * e) * ph e u v - √3 * e / 4 * s e u v ^ 2 * B2 e u v - √3 * e / 2) *
    s e u v / 4 +
  e / 16 * X e u ^ 4 * (B2 e u v * ph e u v + √3 * e * xx e u v) * s e u v ^ 3)

/-- `∂_r α` of the family. -/
def fa (e u v : ℝ) : ℝ := (fPv e u v * fl e u v - fP e u v * flv e u v) / fl e u v ^ 3

lemma sqrt3 : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)

/-- `∂_r α = -√3 e s/B - 4 √3 e A s (A + e x)/B³`. -/
lemma fa_eq (he : 0 ≤ e) (hu : 1 ≤ u) (huv : u ≤ v) (hB : 0 < B e u v) :
    fa e u v = -(√3 * e * s e u v / B e u v +
      4 * √3 * e * A e u v * s e u v * (A e u v + e * xx e u v) / B e u v ^ 3) := by
  have hA := A_pos he hu huv hB
  have hs := (s_pos hA).ne'
  have hX := (X_pos he (hu.trans huv)).ne'
  have hAs := As hA
  have hBn := hB.ne'
  have hfl : fl e u v ≠ 0 := by
    unfold fl
    have := X_pos he (hu.trans huv)
    have := s_pos hA
    positivity
  have hBd : B e u v = 2 * A e u v - e * xx e u v := rfl
  unfold fa
  rw [div_eq_iff (pow_ne_zero 3 hfl)]
  have hR : -(√3 * e * s e u v / B e u v +
      4 * √3 * e * A e u v * s e u v * (A e u v + e * xx e u v) / B e u v ^ 3) * fl e u v ^ 3 =
      -(√3 * e * X e v ^ 6 * s e u v ^ 4 * (B e u v ^ 2 +
        4 * A e u v * (A e u v + e * xx e u v)) / 64) := by
    unfold fl
    field_simp
    ring
  rw [hR]
  unfold fPv fP flv fl
  rw [hBd]
  linear_combination (√3 * s e u v ^ 2 * e * X e v ^ 6 * (A e u v + e * xx e u v) / 16) * hAs

/-! ### the solution -/

/-- The domain: the part of the solution where `∂_v r > 0`. -/
def dom (e : ℝ) : Set (ℝ × ℝ) := {p | p ∈ Q ∧ 0 < B e p.1 p.2}

lemma B_mono (he : 0 ≤ e) {u' v' : ℝ} (hu' : 1 ≤ u') (hu : u' ≤ u) (hv' : u' ≤ v') (hv : v' ≤ v)
    : B e u v ≤ B e u' v' := by
  have h1 := K_mono he hu' hu
  have h2 := K_mono he (hu'.trans hv') hv
  have h3 : 0 ≤ e * (3 * (K e v - K e v') + (K e u - K e u')) := mul_nonneg he (by linarith)
  unfold B A xx
  linarith

/-- Everything that is needed at a point of the domain. -/
lemma dom_pt (he : 0 ≤ e) (h : (u, v) ∈ dom e) : 1 ≤ u ∧ u ≤ v ∧ 1 ≤ v ∧ 0 < B e u v ∧
    0 < A e u v ∧ 0 < s e u v ∧ 0 < X e u ∧ 0 < X e v ∧ 0 < B2 e u v ∧
    A e u v * s e u v ^ 2 = 1 := by
  have h1 : 1 ≤ u := h.1.1
  have h2 : u ≤ v := h.1.2
  have h3 : 0 < B e u v := h.2
  have h4 := A_pos he h1 h2 h3
  have h5 := mul_nonneg he (xx_nonneg he h1 h2)
  exact ⟨h1, h2, h1.trans h2, h3, h4, s_pos h4, X_pos he h1, X_pos he (h1.trans h2),
    by unfold B2; linarith, As h4⟩

/-- Continuity on the domain from joint continuity in `(e,u,v)`. -/
lemma cont_dom (he : 0 ≤ e) {F : ℝ → ℝ → ℝ → ℝ}
    (hF : ∀ u v, (u, v) ∈ dom e → ContinuousAt (fun z : ℝ × ℝ × ℝ => F z.1 z.2.1 z.2.2) (e, u, v)) :
    ContinuousOn (fun p : ℝ × ℝ => F e p.1 p.2) (dom e) := by
  intro p hp
  have h1 := hF p.1 p.2 hp
  have h2 : ContinuousAt (fun p : ℝ × ℝ => ((e, p.1, p.2) : ℝ × ℝ × ℝ)) p := by fun_prop
  exact (ContinuousAt.comp (f := fun p : ℝ × ℝ => ((e, p.1, p.2) : ℝ × ℝ × ℝ)) h1 h2).continuousWithinAt

/-- All functions of the family are jointly continuous at the points of the domain. -/
structure ContF (z0 : ℝ × ℝ × ℝ) : Prop where
  B : ContinuousAt (fun z : ℝ × ℝ × ℝ => B z.1 z.2.1 z.2.2) z0
  fr : ContinuousAt (fun z : ℝ × ℝ × ℝ => fr z.1 z.2.1 z.2.2) z0
  fm : ContinuousAt (fun z : ℝ × ℝ × ℝ => fm z.1 z.2.1 z.2.2) z0
  fl : ContinuousAt (fun z : ℝ × ℝ × ℝ => fl z.1 z.2.1 z.2.2) z0
  fn : ContinuousAt (fun z : ℝ × ℝ × ℝ => fn z.1 z.2.1 z.2.2) z0
  fP : ContinuousAt (fun z : ℝ × ℝ × ℝ => fP z.1 z.2.1 z.2.2) z0
  fW : ContinuousAt (fun z : ℝ × ℝ × ℝ => fW z.1 z.2.1 z.2.2) z0
  fluv : ContinuousAt (fun z : ℝ × ℝ × ℝ => fluv z.1 z.2.1 z.2.2) z0
  flv : ContinuousAt (fun z : ℝ × ℝ × ℝ => flv z.1 z.2.1 z.2.2) z0
  fnu : ContinuousAt (fun z : ℝ × ℝ × ℝ => fnu z.1 z.2.1 z.2.2) z0
  fPv : ContinuousAt (fun z : ℝ × ℝ × ℝ => fPv z.1 z.2.1 z.2.2) z0
  fWu : ContinuousAt (fun z : ℝ × ℝ × ℝ => fWu z.1 z.2.1 z.2.2) z0
  ph : ContinuousAt (fun z : ℝ × ℝ × ℝ => ph z.1 z.2.1 z.2.2) z0

lemma contF (he : 0 ≤ e) (h : (u, v) ∈ dom e) : ContF (e, u, v) := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  have hc := contAll he h1 h3
  have cs := s_cont hc h5
  have cp := ph_cont hc h5
  obtain ⟨c1, c2, c3, c4, c5, c6⟩ := hc
  have c0 : ContinuousAt (fun z : ℝ × ℝ × ℝ => z.1) (e, u, v) := by fun_prop
  refine ⟨c5, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, cp⟩
  · unfold fr; fun_prop
  · unfold fm; fun_prop
  · unfold fl; fun_prop
  · unfold fn; fun_prop
  · unfold fP; fun_prop
  · unfold fW; fun_prop
  · unfold fluv; fun_prop
  · unfold flv; fun_prop
  · unfold fnu; fun_prop
  · unfold fPv; fun_prop
  · unfold fWu; fun_prop

/-! ### derivatives of the fields -/

lemma fr_v (he : 0 ≤ e) (h : (u, v) ∈ dom e) : HasDerivAt (fun y => fr e u y) (fl e u v) v := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine (((A_v he h3).fun_mul (s_v he h3 h5)).fun_mul (xx_v he h3)).congr_deriv ?_
  unfold fl B
  linear_combination (X e v ^ 2 * (e / 4) * s e u v * xx e u v) * h10

lemma fr_u (he : 0 ≤ e) (h : (u, v) ∈ dom e) : HasDerivAt (fun x => fr e x v) (fn e u v) u := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine (((A_u he h1).fun_mul (s_u he h1 h5)).fun_mul (xx_u he h1)).congr_deriv ?_
  unfold fn B2
  linear_combination (X e u ^ 2 * (e / 4) * s e u v * xx e u v) * h10

lemma fl_u (he : 0 ≤ e) (h : (u, v) ∈ dom e) : HasDerivAt (fun x => fl e x v) (fluv e u v) u := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((((B_u he h1).const_mul (X e v ^ 2)).fun_mul (s_u he h1 h5)).div_const 4).congr_deriv ?_
  unfold fluv B
  linear_combination (X e v ^ 2 * X e u ^ 2 * (e / 8) * s e u v) * h10

lemma fl_v (he : 0 ≤ e) (h : (u, v) ∈ dom e) : HasDerivAt (fun y => fl e u y) (flv e u v) v := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((((X2_deriv he h3).fun_mul (B_v he h3)).fun_mul (s_v he h3 h5)).div_const
    4).congr_deriv ?_
  unfold flv
  ring

lemma fn_u (he : 0 ≤ e) (h : (u, v) ∈ dom e) : HasDerivAt (fun x => fn e x v) (fnu e u v) u := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((((X2_deriv he h1).fun_mul (B2_u he h1)).fun_mul (s_u he h1 h5)).div_const
    4).fun_neg.congr_deriv ?_
  unfold fnu
  ring

lemma fn_v (he : 0 ≤ e) (h : (u, v) ∈ dom e) : HasDerivAt (fun y => fn e u y) (fluv e u v) v := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((((B2_v he h3).const_mul (X e u ^ 2)).fun_mul (s_v he h3 h5)).div_const
    4).fun_neg.congr_deriv ?_
  unfold fluv B2
  linear_combination (-(X e v ^ 2 * X e u ^ 2 * (e / 8) * s e u v)) * h10

lemma rph_v (he : 0 ≤ e) (h : (u, v) ∈ dom e) :
    HasDerivAt (fun y => fr e u y * ph e u y) (fP e u v) v := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((fr_v he h).fun_mul (ph_v he h3 h5)).congr_deriv ?_
  unfold fP fl fr
  linear_combination (-(√3 * e / 4 * X e v ^ 2 * s e u v * xx e u v)) * h10

lemma rph_u (he : 0 ≤ e) (h : (u, v) ∈ dom e) :
    HasDerivAt (fun x => fr e x v * ph e x v) (fW e u v) u := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((fr_u he h).fun_mul (ph_u he h1 h5)).congr_deriv ?_
  unfold fW fn fr
  linear_combination (-(√3 * e / 4 * X e u ^ 2 * s e u v * xx e u v)) * h10

lemma fP_u (he : 0 ≤ e) (h : (u, v) ∈ dom e) :
    HasDerivAt (fun x => fP e x v) (fluv e u v * ph e u v) u := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((((((B_u he h1).fun_mul (ph_u he h1 h5)).fun_sub ((xx_u he h1).const_mul
    (√3 * e))).const_mul (X e v ^ 2)).fun_mul (s_u he h1 h5)).div_const 4).congr_deriv ?_
  unfold fluv B
  linear_combination (X e v ^ 2 * X e u ^ 2 / 4 * s e u v * (e / 2 * ph e u v - √3 * e / 2)) * h10

lemma fP_v (he : 0 ≤ e) (h : (u, v) ∈ dom e) : HasDerivAt (fun y => fP e u y) (fPv e u v) v := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((((X2_deriv he h3).fun_mul (((B_v he h3).fun_mul (ph_v he h3 h5)).fun_sub
    ((xx_v he h3).const_mul (√3 * e)))).fun_mul (s_v he h3 h5)).div_const 4).congr_deriv ?_
  unfold fPv
  ring

lemma fW_u (he : 0 ≤ e) (h : (u, v) ∈ dom e) : HasDerivAt (fun x => fW e x v) (fWu e u v) u := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((((X2_deriv he h1).fun_mul (((B2_u he h1).fun_mul (ph_u he h1 h5)).fun_add
    ((xx_u he h1).const_mul (√3 * e)))).fun_mul (s_u he h1 h5)).div_const 4).fun_neg.congr_deriv ?_
  unfold fWu
  ring

lemma fW_v (he : 0 ≤ e) (h : (u, v) ∈ dom e) :
    HasDerivAt (fun y => fW e u y) (fluv e u v * ph e u v) v := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  refine ((((((B2_v he h3).fun_mul (ph_v he h3 h5)).fun_add ((xx_v he h3).const_mul
    (√3 * e))).const_mul (X e u ^ 2)).fun_mul (s_v he h3 h5)).div_const 4).fun_neg.congr_deriv ?_
  unfold fluv B2
  linear_combination (-(X e v ^ 2 * X e u ^ 2 / 4 * s e u v * (e / 2 * ph e u v - √3 * e / 2))) *
    h10

/-- `2m/r` and `1 - 2m/r` off the centre. -/
lemma mu_eqs (he : 0 ≤ e) (h : (u, v) ∈ dom e) (huv : u < v) : 0 < xx e u v ∧ fr e u v ≠ 0 ∧
    2 * fm e u v / fr e u v = e ^ 2 * xx e u v ^ 2 * s e u v ^ 4 / 4 ∧
    1 - 2 * fm e u v / fr e u v = B e u v * B2 e u v * s e u v ^ 4 / 4 := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  have hx := xx_pos he h1 huv
  have hr : 0 < fr e u v := by unfold fr; positivity
  have e1 : 2 * fm e u v / fr e u v = e ^ 2 * xx e u v ^ 2 * s e u v ^ 4 / 4 := by
    rw [div_eq_iff hr.ne']
    unfold fm fr
    linear_combination (-(e ^ 2 * xx e u v ^ 3 * s e u v ^ 3 / 4)) * h10
  refine ⟨hx, hr.ne', e1, ?_⟩
  rw [e1]
  unfold B B2
  linear_combination (-(A e u v * s e u v ^ 2 + 1)) * h10

lemma eq_l (he : 0 ≤ e) (h : (u, v) ∈ dom e) (huv : u < v) : fluv e u v =
    (2 * fm e u v / fr e u v) / ((1 - 2 * fm e u v / fr e u v) * fr e u v) * fl e u v *
      fn e u v := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  obtain ⟨hx, hr, m1, m2⟩ := mu_eqs he h huv
  rw [m2, m1]
  have e1 : e ^ 2 * xx e u v ^ 2 * s e u v ^ 4 / 4 / (B e u v * B2 e u v * s e u v ^ 4 / 4 *
      fr e u v) * fl e u v * fn e u v =
      -(e ^ 2 * xx e u v * s e u v * X e u ^ 2 * X e v ^ 2 / (16 * A e u v)) := by
    unfold fr fl fn
    field_simp
    ring
  rw [e1, div_eq_mul_inv, mul_inv, inv_A h5]
  unfold fluv
  ring

lemma fm_u (he : 0 ≤ e) (h : (u, v) ∈ dom e) (huv : u < v) : HasDerivAt (fun x => fm e x v)
    ((1 - 2 * fm e u v / fr e u v) * fr e u v ^ 2 * (-(√3 * e / 4) * X e u ^ 2 * s e u v ^ 2) ^ 2 /
      (2 * fn e u v)) u := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  obtain ⟨hx, hr, m1, m2⟩ := mu_eqs he h huv
  refine ((((xx_u he h1).fun_pow 3).const_mul (e ^ 2)).fun_mul
    ((s_u he h1 h5).fun_pow 3)).div_const 8 |>.congr_deriv ?_
  have e1 : B e u v * B2 e u v * s e u v ^ 4 / 4 * fr e u v ^ 2 *
      (-(√3 * e / 4) * X e u ^ 2 * s e u v ^ 2) ^ 2 / (2 * fn e u v) =
      -(√3 ^ 2 * e ^ 2 / 32 * B e u v * A e u v ^ 2 * xx e u v ^ 2 * s e u v ^ 9 * X e u ^ 2) := by
    unfold fr fn
    field_simp
    ring
  rw [m2, e1, sqrt3]
  unfold B
  push_cast
  linear_combination (3 * e ^ 2 / 16 * xx e u v ^ 2 * s e u v ^ 3 * X e u ^ 2 *
    (A e u v ^ 2 * s e u v ^ 4 + A e u v * s e u v ^ 2 + 1) - 3 * e ^ 3 / 32 * xx e u v ^ 3 *
    s e u v ^ 5 * X e u ^ 2 * (A e u v * s e u v ^ 2 + 1)) * h10

lemma fm_v (he : 0 ≤ e) (h : (u, v) ∈ dom e) (huv : u < v) : HasDerivAt (fun y => fm e u y)
    ((1 - 2 * fm e u v / fr e u v) * fr e u v ^ 2 * (-(√3 * e / 4) * X e v ^ 2 * s e u v ^ 2) ^ 2 /
      (2 * fl e u v)) v := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  obtain ⟨hx, hr, m1, m2⟩ := mu_eqs he h huv
  refine ((((xx_v he h3).fun_pow 3).const_mul (e ^ 2)).fun_mul
    ((s_v he h3 h5).fun_pow 3)).div_const 8 |>.congr_deriv ?_
  have e1 : B e u v * B2 e u v * s e u v ^ 4 / 4 * fr e u v ^ 2 *
      (-(√3 * e / 4) * X e v ^ 2 * s e u v ^ 2) ^ 2 / (2 * fl e u v) =
      √3 ^ 2 * e ^ 2 / 32 * B2 e u v * A e u v ^ 2 * xx e u v ^ 2 * s e u v ^ 9 * X e v ^ 2 := by
    unfold fr fl
    field_simp
    ring
  rw [m2, e1, sqrt3]
  unfold B2
  push_cast
  linear_combination (-(3 * e ^ 2 / 16 * xx e u v ^ 2 * s e u v ^ 3 * X e v ^ 2 *
    (A e u v ^ 2 * s e u v ^ 4 + A e u v * s e u v ^ 2 + 1)) - 3 * e ^ 3 / 32 * xx e u v ^ 3 *
    s e u v ^ 5 * X e v ^ 2 * (A e u v * s e u v ^ 2 + 1)) * h10

/-- The solution as a `Development`. -/
def frw (e : ℝ) (he : 0 ≤ e) : Development where
  D := dom e
  D_sub := fun p hp => hp.1
  D_init := fun v hv => ⟨⟨le_rfl, hv⟩, by
    have h1 := K_lt he hv
    have h2 := X_pos he hv
    show 0 < B e 1 v
    unfold B A xx
    rw [K_one]
    linarith⟩
  D_past := fun u v u' v' h h1 h2 h3 h4 => ⟨⟨h1, h3⟩, lt_of_lt_of_le h.2 (B_mono he h1 h2 h3 h4)⟩
  D_open := fun p hp => by
    have h1 := (contF he (u := p.1) (v := p.2) hp).B
    have h2 : ContinuousAt (fun p : ℝ × ℝ => ((e, p.1, p.2) : ℝ × ℝ × ℝ)) p := by fun_prop
    have h3 : ContinuousAt (fun p : ℝ × ℝ => B e p.1 p.2) p :=
      ContinuousAt.comp (f := fun p : ℝ × ℝ => ((e, p.1, p.2) : ℝ × ℝ × ℝ)) h1 h2
    filter_upwards [self_mem_nhdsWithin, nhdsWithin_le_nhds (h3.eventually (lt_mem_nhds hp.2))]
      with q hq hq2
    exact ⟨hq, hq2⟩
  φ := ph e
  r := fr e
  m := fm e
  lam := fl e
  nu := fn e
  P := fP e
  W := fW e
  lam_u := fluv e
  lam_v := flv e
  nu_u := fnu e
  nu_v := fluv e
  P_u := fun u v => fluv e u v * ph e u v
  P_v := fPv e
  W_u := fWu e
  W_v := fun u v => fluv e u v * ph e u v
  φ_u := fun u v => -(√3 * e / 4) * X e u ^ 2 * s e u v ^ 2
  φ_v := fun u v => -(√3 * e / 4) * X e v ^ 2 * s e u v ^ 2
  r_C1 := ⟨cont_dom he fun u v h => (contF he h).fr, cont_dom he fun u v h => (contF he h).fn,
    cont_dom he fun u v h => (contF he h).fl, fun u v h _ _ => fr_u he h, fun u v h _ => fr_v he h⟩
  lam_C1 := ⟨cont_dom he fun u v h => (contF he h).fl, cont_dom he fun u v h => (contF he h).fluv,
    cont_dom he fun u v h => (contF he h).flv, fun u v h _ _ => fl_u he h, fun u v h _ => fl_v he h⟩
  nu_C1 := ⟨cont_dom he fun u v h => (contF he h).fn, cont_dom he fun u v h => (contF he h).fnu,
    cont_dom he fun u v h => (contF he h).fluv, fun u v h _ _ => fn_u he h,
    fun u v h _ => fn_v he h⟩
  rφ_C1 := ⟨cont_dom he (F := fun e u v => fr e u v * ph e u v)
      fun u v h => (contF he h).fr.mul (contF he h).ph,
    cont_dom he fun u v h => (contF he h).fW, cont_dom he fun u v h => (contF he h).fP,
    fun u v h _ _ => rph_u he h, fun u v h _ => rph_v he h⟩
  P_C1 := ⟨cont_dom he fun u v h => (contF he h).fP,
    cont_dom he (F := fun e u v => fluv e u v * ph e u v)
      fun u v h => (contF he h).fluv.mul (contF he h).ph,
    cont_dom he fun u v h => (contF he h).fPv, fun u v h _ _ => fP_u he h, fun u v h _ => fP_v he h⟩
  W_C1 := ⟨cont_dom he fun u v h => (contF he h).fW, cont_dom he fun u v h => (contF he h).fWu,
    cont_dom he (F := fun e u v => fluv e u v * ph e u v)
      fun u v h => (contF he h).fluv.mul (contF he h).ph,
    fun u v h _ _ => fW_u he h, fun u v h _ => fW_v he h⟩
  m_cont := cont_dom he fun u v h => (contF he h).fm
  hφ_u := fun u v h _ _ => ph_u he h.1.1 (dom_pt he h).2.2.2.2.1
  hφ_v := fun u v h _ => ph_v he (dom_pt he h).2.2.1 (dom_pt he h).2.2.2.2.1
  r_centre := fun u _ => by simp [fr, xx]
  m_centre := fun u _ => by simp [fm, xx]
  lam_pos := fun u v h => by
    obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
    unfold fl; positivity
  nu_neg := fun u v h => by
    obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
    unfold fn; rw [neg_lt_zero]; positivity
  mu_lt := fun u v h huv => by
    obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
    obtain ⟨hx, hr, m1, m2⟩ := mu_eqs he h huv
    have : 0 < B e u v * B2 e u v * s e u v ^ 4 / 4 := by positivity
    linarith
  eq_lam := fun u v h _ huv => eq_l he h huv
  eq_nu := fun u v h huv => eq_l he h huv
  eq_m_u := fun u v h _ huv => fm_u he h huv
  eq_m_v := fun u v h huv => fm_v he h huv
  eq_φ := fun u v h _ huv => by rw [← eq_l he h huv]

/-! ### the properties -/

lemma frw_a (he : 0 ≤ e) (u v : ℝ) : (frw e he).a u v = fa e u v := rfl

/-- `|∂_r α| ≥ √3 e/B`. -/
lemma fa_large (he : 0 ≤ e) (h : (u, v) ∈ dom e) : √3 * e / B e u v ≤ |fa e u v| := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩ := dom_pt he h
  have hx := xx_nonneg he h1 h2
  rw [fa_eq he h1 h2 h4, abs_neg]
  have hs1 : 1 ≤ s e u v := by
    by_contra hn
    have a1 := A_le_one he h1 h2
    have a2 : s e u v ^ 2 < 1 := by nlinarith [not_le.1 hn]
    have a3 : A e u v * s e u v ^ 2 < 1 := by nlinarith
    linarith
  have e1 : 0 ≤ 4 * √3 * e * A e u v * s e u v * (A e u v + e * xx e u v) / B e u v ^ 3 := by
    positivity
  have e2 : √3 * e / B e u v ≤ √3 * e * s e u v / B e u v := by
    refine div_le_div_of_nonneg_right ?_ h4.le
    exact le_mul_of_one_le_right (by positivity) hs1
  exact (by linarith : _ ≤ _).trans (le_abs_self _)

lemma B_cont (he : 0 ≤ e) (hu : 1 ≤ u) (hv : 1 ≤ v) :
    ContinuousAt (fun p : ℝ × ℝ => B e p.1 p.2) (u, v) :=
  ContinuousAt.comp (f := fun p : ℝ × ℝ => ((e, p.1, p.2) : ℝ × ℝ × ℝ)) (x := (u, v))
    (contAll he hu hv).B (by fun_prop)

/-- The solution on the part `∂_v r > 0` is maximal in the sense of `Development.Maximal`: at the
apparent horizon and at the end of the centre `∂_r α` is unbounded. -/
theorem frw_maximal (he : 0 ≤ e) : (frw e he).Maximal := by
  rintro u1 v1 h1 h2 h3 ⟨C, h4⟩
  refine ⟨⟨h1.le, h2⟩, ?_⟩
  by_contra hn
  have hn : B e u1 v1 ≤ 0 := not_lt.1 hn
  -- approach the point along the diagonal direction
  have hlim : Tendsto (fun δ : ℝ => B e (u1 - δ) (v1 - δ)) (𝓝[>] 0) (𝓝 (B e u1 v1)) := by
    have a1 := B_cont he h1.le (h1.le.trans h2)
    have a2 : Tendsto (fun δ : ℝ => ((u1 - δ, v1 - δ) : ℝ × ℝ)) (𝓝 0) (𝓝 (u1, v1)) := by
      have : ContinuousAt (fun δ : ℝ => ((u1 - δ, v1 - δ) : ℝ × ℝ)) 0 := by fun_prop
      simpa [ContinuousAt] using this
    exact (a1.tendsto.comp a2).mono_left nhdsWithin_le_nhds
  have hmem : ∀ᶠ δ in 𝓝[>] (0 : ℝ), (u1 - δ, v1 - δ) ∈ dom e ∧ |fa e (u1 - δ) (v1 - δ)| ≤ C := by
    filter_upwards [Ioo_mem_nhdsGT (sub_pos.2 h1)] with δ hδ
    have b1 : 1 ≤ u1 - δ := by linarith [hδ.2]
    have b2 : u1 - δ < u1 := by linarith [hδ.1]
    have b3 : u1 - δ ≤ v1 - δ := by linarith
    have b4 : v1 - δ < v1 := by linarith [hδ.1]
    exact ⟨h3 _ _ b1 b2 b3 b4, h4 _ _ b1 b2 b3 b4⟩
  rcases he.eq_or_lt with h0 | h0
  · -- Minkowski space
    rw [← h0] at hn
    norm_num [B, A] at hn
  · have hC : ∀ᶠ δ in 𝓝[>] (0 : ℝ), √3 * e ≤ C * B e (u1 - δ) (v1 - δ) := by
      filter_upwards [hmem] with δ hδ
      have b1 := (fa_large he hδ.1).trans hδ.2
      have b2 : 0 < B e (u1 - δ) (v1 - δ) := hδ.1.2
      rwa [div_le_iff₀ b2] at b1
    have hC0 : 0 ≤ C := by
      obtain ⟨δ, hδ⟩ := hmem.exists
      exact (abs_nonneg _).trans hδ.2
    have b3 := ge_of_tendsto (hlim.const_mul C) hC
    have b4 : 0 < √3 * e := by positivity
    have b5 : C * B e u1 v1 ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hC0 hn
    linarith

/-- It is complete only for `e = 0`. -/
theorem frw_complete_iff (he : 0 ≤ e) : (frw e he).IngoingComplete ↔ e = 0 := by
  rw [(frw e he).ingoingComplete_iff]
  constructor
  · intro hD
    by_contra hne
    have h0 : 0 < e := lt_of_le_of_ne he (Ne.symm hne)
    have h1 : ((1 + 4 / e, 1 + 4 / e) : ℝ × ℝ) ∈ Q :=
      ⟨by show 1 ≤ 1 + 4 / e; have : 0 < 4 / e := by positivity
          linarith, le_rfl⟩
    rw [← hD] at h1
    have h2 : 0 < B e (1 + 4 / e) (1 + 4 / e) := h1.2
    have h3 : B e (1 + 4 / e) (1 + 4 / e) = 0 := by
      unfold B A xx K X
      field_simp
      ring
    linarith
  · intro h
    subst h
    refine Subset.antisymm (fun p hp => hp.1) (fun p hp => ⟨hp, ?_⟩)
    norm_num [B, A]

/-- The family: Minkowski space for `t ≤ 1/2`, a collapsing solution for `t > 1/2`. -/
def fam (t : ℝ) : Development := frw (max 0 (t - 1 / 2)) (le_max_left _ _)

/-- Continuous dependence on the parameter at every `t0` (even in both directions in `ℝ`). -/
theorem fam_contDep (t0 : ℝ) : ContDepAt fam t0 := by
  intro u0 v0 h δ hδ
  have he0 : 0 ≤ max 0 (t0 - 1 / 2) := le_max_left _ _
  obtain ⟨e0, he0'⟩ : ∃ e0, e0 = max 0 (t0 - 1 / 2) := ⟨_, rfl⟩
  have hdom : ∀ u v, 1 ≤ u → u ≤ u0 → u ≤ v → v ≤ v0 → (u, v) ∈ dom e0 := fun u v a b c d => by
    rw [he0']; exact (fam t0).D_past u0 v0 u v h a b c d
  rw [← he0'] at he0
  refine nhdsWithin_le_nhds ?_
  have hpar : ContinuousAt (fun t : ℝ => max 0 (t - 1 / 2)) t0 := by fun_prop
  -- continuity of a function of the family in `(t, (u, v))`
  have key : ∀ F : ℝ → ℝ → ℝ → ℝ, (∀ u v, (u, v) ∈ dom e0 →
      ContinuousAt (fun z : ℝ × ℝ × ℝ => F z.1 z.2.1 z.2.2) (e0, u, v)) →
      ∀ᶠ t in 𝓝 t0, ∀ p ∈ {p : ℝ × ℝ | 1 ≤ p.1 ∧ p.1 ≤ u0 ∧ p.1 ≤ p.2 ∧ p.2 ≤ v0},
        |F (max 0 (t - 1 / 2)) p.1 p.2 - F e0 p.1 p.2| ≤ δ := by
    intro F hF
    have hK : IsCompact {p : ℝ × ℝ | 1 ≤ p.1 ∧ p.1 ≤ u0 ∧ p.1 ≤ p.2 ∧ p.2 ≤ v0} := by
      refine (isCompact_Icc.prod isCompact_Icc : IsCompact (Icc 1 u0 ×ˢ Icc 1 v0)).of_isClosed_subset
        ?_ (fun p hp => ⟨⟨hp.1, hp.2.1⟩, ⟨hp.1.trans hp.2.2.1, hp.2.2.2⟩⟩)
      exact (isClosed_le continuous_const continuous_fst).inter
        ((isClosed_le continuous_fst continuous_const).inter
        ((isClosed_le continuous_fst continuous_snd).inter
        (isClosed_le continuous_snd continuous_const)))
    refine hK.eventually_forall_of_forall_eventually (P := fun t p =>
      |F (max 0 (t - 1 / 2)) p.1 p.2 - F e0 p.1 p.2| ≤ δ) (fun p hp => ?_)
    have h1 := hF p.1 p.2 (hdom p.1 p.2 hp.1 hp.2.1 hp.2.2.1 hp.2.2.2)
    have h2 : ContinuousAt (fun z : ℝ × ℝ × ℝ => ((max 0 (z.1 - 1 / 2), z.2.1, z.2.2) : ℝ × ℝ × ℝ))
        (t0, p) := by fun_prop
    have h3 : ContinuousAt (fun z : ℝ × ℝ × ℝ => F (max 0 (z.1 - 1 / 2)) z.2.1 z.2.2) (t0, p) := by
      refine ContinuousAt.comp (f := fun z : ℝ × ℝ × ℝ =>
        ((max 0 (z.1 - 1 / 2), z.2.1, z.2.2) : ℝ × ℝ × ℝ)) (x := (t0, p))
        (g := fun z : ℝ × ℝ × ℝ => F z.1 z.2.1 z.2.2) ?_ h2
      show ContinuousAt _ (max 0 (t0 - 1 / 2), p.1, p.2)
      rw [← he0']
      exact h1
    have h4 : ContinuousAt (fun z : ℝ × ℝ × ℝ => F e0 z.2.1 z.2.2) (t0, p) :=
      ContinuousAt.comp (f := fun z : ℝ × ℝ × ℝ => ((e0, z.2.1, z.2.2) : ℝ × ℝ × ℝ)) (x := (t0, p))
        (g := fun z : ℝ × ℝ × ℝ => F z.1 z.2.1 z.2.2) h1 (by fun_prop)
    have h5 := (h3.sub h4).abs
    have h6 : ∀ᶠ z in 𝓝 (t0, p), |F (max 0 (z.1 - 1 / 2)) z.2.1 z.2.2 - F e0 z.2.1 z.2.2| < δ := by
      refine h5.eventually (gt_mem_nhds ?_)
      show |F (max 0 (t0 - 1 / 2)) p.1 p.2 - F e0 p.1 p.2| < δ
      rw [← he0', sub_self, abs_zero]
      exact hδ
    exact h6.mono (fun z hz => hz.le)
  have hu0 : 1 ≤ u0 ∧ u0 ≤ v0 := h.1
  -- the point `(u0,v0)` stays in the domain
  have hB : ∀ᶠ t in 𝓝 t0, (u0, v0) ∈ (fam t).D := by
    have h1 := (contF he0 (hdom u0 v0 hu0.1 le_rfl hu0.2 le_rfl)).B
    have h2 : ContinuousAt (fun t : ℝ => B (max 0 (t - 1 / 2)) u0 v0) t0 := by
      refine ContinuousAt.comp (f := fun t : ℝ => ((max 0 (t - 1 / 2), u0, v0) : ℝ × ℝ × ℝ))
        (x := t0) (g := fun z : ℝ × ℝ × ℝ => B z.1 z.2.1 z.2.2) ?_ (by fun_prop)
      show ContinuousAt _ (max 0 (t0 - 1 / 2), u0, v0)
      rw [← he0']
      exact h1
    filter_upwards [h2.eventually (lt_mem_nhds h.2)] with t ht
    exact ⟨h.1, ht⟩
  filter_upwards [hB, key fr (fun u v huv => (contF he0 huv).fr),
    key fm (fun u v huv => (contF he0 huv).fm),
    key fa (fun u v huv => by
      have hc := contF he0 huv
      have hl : fl e0 u v ≠ 0 := ((frw e0 he0).lam_pos u v huv).ne'
      exact ((hc.fPv.mul hc.fl).sub (hc.fP.mul hc.flv)).div (hc.fl.pow 3) (pow_ne_zero 3 hl))]
    with t a1 a2 a3 a4
  refine ⟨a1, fun u v b1 b2 b3 b4 => ?_⟩
  have c2 := a2 (u, v) ⟨b1, b2, b3, b4⟩
  have c3 := a3 (u, v) ⟨b1, b2, b3, b4⟩
  have c4 := a4 (u, v) ⟨b1, b2, b3, b4⟩
  rw [he0'] at c2 c3 c4
  exact ⟨c2, c3, c4⟩

/-- **The hypotheses `Maximal`, `ContDepAt`, `h0`, `h1` do not contradict each other**, and the
theorem is false without the uniform asymptotic flatness (and normalisation): all these hypotheses
hold for `fam`, the critical parameter is `1/2`, and the critical solution is Minkowski space. -/
theorem fam_facts : (∀ t, (fam t).Maximal) ∧ (∀ t0, ContDepAt fam t0) ∧
    (fam 0).IngoingComplete ∧ ¬ (fam 1).IngoingComplete ∧
    sSup {t ∈ Icc (0 : ℝ) 1 | (fam t).IngoingComplete} = 1 / 2 ∧
    (fam (1 / 2)).IngoingComplete ∧ ∀ us, ¬ (fam (1 / 2)).NakedSingularity us := by
  have hiff : ∀ t, (fam t).IngoingComplete ↔ t ≤ 1 / 2 := fun t => by
    unfold fam
    rw [frw_complete_iff]
    constructor
    · intro h
      have := le_max_right 0 (t - 1 / 2)
      rw [h] at this
      linarith
    · intro h
      exact max_eq_left (by linarith)
  refine ⟨fun t => frw_maximal _, fam_contDep, (hiff 0).2 (by norm_num), ?_, ?_,
    (hiff _).2 le_rfl, ?_⟩
  · rw [hiff]; norm_num
  · refine IsGreatest.csSup_eq ⟨⟨⟨by norm_num, by norm_num⟩, (hiff _).2 le_rfl⟩, ?_⟩
    rintro t ⟨_, ht⟩
    exact (hiff t).1 ht
  · intro us h
    obtain ⟨u, v, _, _, _, _, h5⟩ := h.curvature 0 1 one_pos
    have h6 : (fam (1 / 2)).m u v = 0 := by
      show fm (max 0 (1 / 2 - 1 / 2)) u v = 0
      norm_num [fm]
    rw [h6] at h5
    simp at h5

/-- The members with `e > 0` are not `Normalised`: their initial cone up to the apparent horizon has
a finite radius. So `fam` violates `Normalised` for all `t > 1/2`. -/
theorem frw_not_normalised {e : ℝ} (he : 0 < e) : ¬ (frw e he.le).Normalised := by
  intro h
  have h0 : 0 < 4 / (3 * e) := by positivity
  have h1 : fl e 1 (1 + 4 / (3 * e)) = 1 / 2 := h (1 + 4 / (3 * e)) (by linarith)
  have h2 : X e (1 + 4 / (3 * e)) = 1 / 2 := by
    unfold X
    have : 1 + 3 / 4 * e * (1 + 4 / (3 * e) - 1) = 2 := by field_simp; ring
    rw [this]; norm_num
  have h3 : K e (1 + 4 / (3 * e)) = 2 / (3 * e) := by
    unfold K; rw [h2]; field_simp; ring
  have h4 : A e 1 (1 + 4 / (3 * e)) = 2 / 3 := by
    unfold A; rw [h3, K_one]; field_simp; ring
  have h5 : B e 1 (1 + 4 / (3 * e)) = 1 := by
    unfold B xx; rw [h4, h3, K_one]; field_simp; ring
  have hs := As (e := e) (u := 1) (v := 1 + 4 / (3 * e)) (by rw [h4]; norm_num)
  unfold fl at h1
  rw [h2, h5] at h1
  have h6 : s e 1 (1 + 4 / (3 * e)) = 8 := by linarith
  rw [h4, h6] at hs
  norm_num at hs

end ScalarCollapse.CriticalCheckFrw
