import ScalarCollapse.LocU2

/-!
# `∂_v l`, `∂_u² r` and `∂_u² (r φ)`
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

/-! ### Auxiliary lemmas -/

section Aux
variable {F G : ℝ → ℝ → ℝ} {U V : ℝ}

private lemma cq_neg (h : CQ F U V) : CQ (fun u v => -F u v) U V := ContinuousOn.neg h

private lemma cq_mul (h : CQ F U V) (h' : CQ G U V) : CQ (fun u v => F u v * G u v) U V :=
  ContinuousOn.mul h h'

private lemma cq_add (h : CQ F U V) (h' : CQ G U V) : CQ (fun u v => F u v + G u v) U V :=
  ContinuousOn.add h h'

private lemma cq_sub (h : CQ F U V) (h' : CQ G U V) : CQ (fun u v => F u v - G u v) U V :=
  ContinuousOn.sub h h'

private lemma co_mul (h : CO F U V) (h' : CO G U V) : CO (fun u v => F u v * G u v) U V :=
  ContinuousOn.mul h h'

private lemma co_add (h : CO F U V) (h' : CO G U V) : CO (fun u v => F u v + G u v) U V :=
  ContinuousOn.add h h'

/-- Bounded functions: products. -/
private lemma oo_mul (h : OO 0 F U V) (h' : OO 0 G U V) : OO 0 (fun u v => F u v * G u v) U V :=
  OO.mul h h'

/-- The restriction of a continuous function to an ingoing ray. -/
private lemma cq_ray (h : CQ F U V) {u v : ℝ} (huU : u ≤ U) (huv : u ≤ v) (hv : v ≤ V) :
    ContinuousOn (fun x => F x v) (Icc 1 u) := by
  have h1 : ContinuousOn (fun x : ℝ => ((x, v) : ℝ × ℝ)) (Icc 1 u) := by fun_prop
  have h2 : MapsTo (fun x : ℝ => ((x, v) : ℝ × ℝ)) (Icc 1 u) (QQ U V) :=
    fun x hx => ⟨hx.1, hx.2.trans huU, hx.2.trans huv, hv⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) h h1 h2

/-- A continuous function with derivative zero in the interior has equal values at the ends. -/
private lemma eq_of_deriv_zero {f f' : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b)
    (hc : ContinuousOn f (Icc a b)) (hd : ∀ x ∈ Ioo a b, HasDerivAt f (f' x) x)
    (h : ∀ x ∈ Ioo a b, f' x = 0) : f b = f a :=
  le_antisymm (le_of_deriv_nonpos hab hc hd fun x hx => (h x hx).le)
    (le_of_deriv_nonneg hab hc hd fun x hx => (h x hx).ge)

end Aux

namespace RSol

variable {d : Data} {l a : ℝ → ℝ → ℝ} {U V u v : ℝ} (H : RSol d.dψ U V l a)
include H

/-! ### The formula for `l` -/

/-- `l(u,u)` as a function on `QQ U V`. -/
private lemma cont_l0 : CQ (fun u _ => l u u) U V := H.toAdm.cont_l.diag H.toAdm.le

private lemma cont_l0h : CQ (fun s v => l s s * hh l a s v) U V :=
  cq_mul (cont_l0 H) H.toAdm.cont_hh

private lemma co_l0hv : CO (fun s v => l s s * Loc.hv l a s v) U V :=
  co_mul (cont_l0 H).co H.toAdm.co_hv

private lemma oo_l0hv : OO 0 (fun s v => l s s * Loc.hv l a s v) U V :=
  oo_mul (cont_l0 H).oo H.toAdm.oo_hv

/-- On the initial cone `l = 1/2`. -/
private lemma l_one (hv1 : 1 ≤ v) (hv : v ≤ V) : l 1 v = 1 / 2 := by
  have h := H.int_l 1 v ⟨le_refl _, H.toAdm.one_le, hv1, hv⟩
  rwa [intervalIntegral.integral_same, add_zero] at h

/-- The solution formula for the linear equation `∂_u l = - l(u,u) h l`. -/
private lemma l_formula (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v ≤ V) :
    l u v = 1 / 2 * Real.exp (-∫ s in (1 : ℝ)..u, l s s * hh l a s v) := by
  have hcI := cont_int_u (cont_l0h H).co (cont_l0h H).oo
  have h1 : l u v * Real.exp (∫ s in (1 : ℝ)..u, l s s * hh l a s v) =
      l 1 v * Real.exp (∫ s in (1 : ℝ)..1, l s s * hh l a s v) := by
    refine eq_of_deriv_zero
      (f := fun x => l x v * Real.exp (∫ s in (1 : ℝ)..x, l s s * hh l a s v))
      (f' := fun x => lu l a x v * Real.exp (∫ s in (1 : ℝ)..x, l s s * hh l a s v) +
        l x v * (Real.exp (∫ s in (1 : ℝ)..x, l s s * hh l a s v) * (l x x * hh l a x v)))
      hu ?_ ?_ ?_
    · exact (cq_ray H.toAdm.cont_l huU huv.le hv).mul (cq_ray hcI huU huv.le hv).rexp
    · intro x hx
      have hxU : x < U := hx.2.trans_le huU
      have hxv : x < v := hx.2.trans huv
      exact (l_u H hx.1 hxU hxv hv).mul
        (deriv_left (G := fun s v => l s s * hh l a s v) (cont_l0h H).co hx.1 hxU hxv hv).exp
    · intro x _
      unfold lu
      ring
  rw [intervalIntegral.integral_same, Real.exp_zero, mul_one,
    l_one H (hu.trans huv.le) hv] at h1
  rw [Real.exp_neg, ← h1, mul_assoc, mul_inv_cancel₀ (Real.exp_pos _).ne', mul_one]

/-! ### `∂_v l` -/

lemma cont_lv : CQ (lv l a) U V :=
  cq_neg (cq_mul H.toAdm.cont_l (cont_int_u (co_l0hv H) (oo_l0hv H)))

lemma l_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => l u y) (lv l a u v) v := by
  have h1 : HasDerivAt (fun y => ∫ s in (1 : ℝ)..u, l s s * hh l a s y)
      (∫ s in (1 : ℝ)..u, l s s * Loc.hv l a s v) v :=
    deriv_int_u (G := fun s y => l s s * hh l a s y) (Gv := fun s y => l s s * Loc.hv l a s y)
      (cont_l0h H).co (co_l0hv H)
      (fun s y hs hsU hsy hy => (H.toAdm.hh_v hs hsU hsy hy).const_mul (l s s)) hu huU huv hv
  have h2 : HasDerivAt
      (fun y => 1 / 2 * Real.exp (-∫ s in (1 : ℝ)..u, l s s * hh l a s y))
      (1 / 2 * (Real.exp (-∫ s in (1 : ℝ)..u, l s s * hh l a s v) *
        -(∫ s in (1 : ℝ)..u, l s s * Loc.hv l a s v))) v := (h1.neg.exp).const_mul (1 / 2)
  have h3 : (fun y => l u y) =ᶠ[𝓝 v]
      fun y => 1 / 2 * Real.exp (-∫ s in (1 : ℝ)..u, l s s * hh l a s y) := by
    filter_upwards [Ioo_mem_nhds huv hv] with y hy
    exact l_formula H hu huU hy.1 hy.2.le
  refine (h2.congr_of_eventuallyEq h3).congr_deriv ?_
  have h5 := l_formula H hu huU huv hv.le
  unfold lv
  rw [h5]
  ring

/-! ### Derivatives along the centre -/

/-- the derivative of `l` along the centre -/
lemma l_diag (hu : 1 < u) (huU : u < U) : HasDerivAt (fun x => l x x) (lv l a u u) u := by
  have h := deriv_diag (G := l) (A := lu l a) (B := lv l a) H.toAdm.cont_l H.toAdm.cont_lu
    (cont_lv H) (fun x y hx hxU hxy hy => l_u H hx hxU hxy hy)
    (fun x y hx hxU hxy hy => l_v H hx hxU hxy hy) hu huU H.toAdm.le
  rwa [lu_diag, zero_add] at h

/-- the derivative of `α` along the centre -/
lemma al_diag (hu : 1 < u) (huU : u < U) :
    HasDerivAt (fun x => al l a d.ψ x x) (l u u * a u u) u := by
  have h := deriv_diag (G := al l a d.ψ) (A := fun u v => l u u * hh l a u v * tt l a u v)
    (B := fun u v => l u v * a u v) (cont_al H) (cq_mul (cont_l0h H) H.toAdm.cont_tt)
    (cq_mul H.toAdm.cont_l H.toAdm.cont_a) (fun x y hx hxU hxy hy => al_u H hx hxU hxy hy)
    (fun x y hx hxU hxy hy => al_v H hx hxU hxy hy) hu huU H.toAdm.le
  rwa [tt_diag, mul_zero, zero_add] at h

/-! ### `∂_u² r` -/

lemma nn_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => nn l a x v) (Loc.nu l a d.ψ u v) u := by
  have h : HasDerivAt (fun x => nn l a x v)
      (-(lv l a u u * bb l a u v + l u u * E3 l a d.ψ u v)) u :=
    ((l_diag H hu huU).mul (bb_u H hu huU huv hv)).neg
  refine h.congr_deriv ?_
  unfold Loc.nu
  ring

lemma cont_nu : CQ (Loc.nu l a d.ψ) U V :=
  cq_sub (cq_neg (cq_mul ((cont_lv H).diag H.toAdm.le) H.toAdm.cont_bb))
    (cq_mul (cont_l0 H) (cont_E3 H))

/-! ### `∂_u² (r φ)` -/

private lemma cont_lhph : CQ (fun u v => l u v * hh l a u v * ph l a d.ψ u v) U V :=
  cq_mul (cq_mul H.toAdm.cont_l H.toAdm.cont_hh) (cont_ph H)

private lemma cont_luhph : CQ (fun u v => lu l a u v * hh l a u v * ph l a d.ψ u v) U V :=
  cq_mul (cq_mul H.toAdm.cont_lu H.toAdm.cont_hh) (cont_ph H)

private lemma co_e4 : CO (e4 l a d.ψ) U V :=
  co_add (co_add (cont_luhph H).co
    (co_mul (co_mul H.toAdm.cont_l.co (co_hu H)) (cont_ph H).co))
    (co_mul (cq_mul H.toAdm.cont_l H.toAdm.cont_hh).co (H.toAdm.co_div (cont_BB H).co))

private lemma oo_e4 : OO 0 (e4 l a d.ψ) U V :=
  OO.add (OO.add (cont_luhph H).oo
    (oo_mul (oo_mul H.toAdm.cont_l.oo (oo_hu H)) (cont_ph H).oo))
    (oo_mul (cq_mul H.toAdm.cont_l H.toAdm.cont_hh).oo (H.toAdm.oo_div (k := 0) (oo_BB H)))

lemma KK_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => KK l a d.ψ x v) (Ku l a d.ψ u v) u := by
  have h := deriv_int_v (F := fun u v => l u v * hh l a u v * ph l a d.ψ u v)
    (Fu := e4 l a d.ψ) (cont_lhph H) (co_e4 H) (oo_e4 H)
    (fun x y hx hxU hxy hy => by
      have h1 : HasDerivAt (fun x => l x y * hh l a x y * ph l a d.ψ x y)
          ((lu l a x y * hh l a x y + l x y * Loc.hu l a d.ψ x y) * ph l a d.ψ x y +
            l x y * hh l a x y * (BB l a d.ψ x y / rr l x y)) x :=
        ((l_u H hx hxU hxy hy).mul (hh_u H hx hxU hxy hy)).mul (ph_u H hx hxU hxy hy)
      refine h1.congr_deriv ?_
      unfold e4
      ring) hu huU huv hv H.toAdm.le
  rw [hh_diag, mul_zero, zero_mul, neg_zero, zero_add] at h
  exact h

lemma WW_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => WW l a d.ψ x v) (Wu l a d.ψ u v) u := by
  have h : HasDerivAt (fun x => WW l a d.ψ x v)
      (-(lv l a u u * al l a d.ψ u u + l u u * (l u u * a u u)) -
        (lv l a u u * KK l a d.ψ u v + l u u * Ku l a d.ψ u v)) u :=
    ((l_diag H hu huU).mul (al_diag H hu huU)).neg.sub
      ((l_diag H hu huU).mul (KK_u H hu huU huv hv))
  refine h.congr_deriv ?_
  unfold Wu
  ring

lemma cont_Wu : CQ (Wu l a d.ψ) U V := by
  have h1 : CQ (fun u _ => lv l a u u) U V := (cont_lv H).diag H.toAdm.le
  have h2 : CQ (fun u _ => al l a d.ψ u u) U V := (cont_al H).diag H.toAdm.le
  have h3 : CQ (fun u _ => a u u) U V := H.toAdm.cont_a.diag H.toAdm.le
  have h4 : CQ (Ku l a d.ψ) U V := cont_int_v (co_e4 H) (oo_e4 H)
  exact cq_sub (cq_sub
    (cq_neg (cq_add (cq_mul h1 h2) (cq_mul (cont_l0 H) (cq_mul (cont_l0 H) h3))))
    (cq_mul h1 (cont_KK H))) (cq_mul (cont_l0 H) h4)

end RSol
end Loc
end ScalarCollapse
