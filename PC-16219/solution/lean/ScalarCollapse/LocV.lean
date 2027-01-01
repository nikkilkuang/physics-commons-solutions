import ScalarCollapse.LocBasic

/-!
# Derivatives of the functionals along a cone, and the identities between them
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc
namespace Adm

variable {l a : ℝ → ℝ → ℝ} {U V u v : ℝ} (H : Adm U V l a)
include H

lemma rr_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => rr l u y) (l u v) v := by
  exact deriv_right H.cont_l.co H.cont_l.oo hu huU huv hv

/-- `r a l` is continuous. -/
private lemma cq_ral : CQ (fun u v => rr l u v * a u v * l u v) U V :=
  (ContinuousOn.mul H.cont_rr H.cont_a).mul H.cont_l

lemma tt_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => tt l a u y) (l u v * (a u v - tt l a u v / rr l u v)) v := by
  have hr : rr l u v ≠ 0 := (H.rr_pos ⟨hu, huU, huv.le, hv.le⟩ huv).ne'
  have hI := deriv_right H.cq_ral.co H.cq_ral.oo hu huU huv hv
  have hd : HasDerivAt (fun y => tt l a u y)
      ((rr l u v * a u v * l u v * rr l u v - (∫ t in u..v, rr l u t * a u t * l u t) * l u v) /
        rr l u v ^ 2) v := hI.div (H.rr_v hu huU huv hv) hr
  refine hd.congr_deriv ?_
  have ht : tt l a u v = (∫ t in u..v, rr l u t * a u t * l u t) / rr l u v := rfl
  rw [ht]
  field_simp

/-- `θ² l / r` is continuous off the centre. -/
private lemma co_exp : CO (fun u v => tt l a u v ^ 2 * l u v / rr l u v) U V := by
  have h : CO (fun u v => tt l a u v ^ 2 * l u v) U V :=
    ContinuousOn.mul (ContinuousOn.pow H.cont_tt.co 2) H.cont_l.co
  exact H.co_div h

/-- `θ² l / r` is bounded. -/
private lemma oo_exp : OO 0 (fun u v => tt l a u v ^ 2 * l u v / rr l u v) U V := by
  have h : OO (0 + 1) (fun u v => tt l a u v ^ 2 * l u v) U V :=
    ((H.oo_tt.pow 2).mul H.cont_l.oo).mono (by norm_num)
  exact H.oo_div h

lemma gg_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => gg l a u y) (gg l a u v * tt l a u v ^ 2 * l u v / rr l u v) v := by
  have hI := deriv_right H.co_exp H.oo_exp hu huU huv hv
  have hd : HasDerivAt (fun y => gg l a u y)
      (gg l a u v * (tt l a u v ^ 2 * l u v / rr l u v)) v := hI.exp
  exact hd.congr_deriv (by ring)

/-- `g θ² l` is continuous. -/
private lemma cq_gttl : CQ (fun u v => gg l a u v * tt l a u v ^ 2 * l u v) U V :=
  (ContinuousOn.mul H.cont_gg (ContinuousOn.pow H.cont_tt 2)).mul H.cont_l

lemma hh_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => hh l a u y) (Loc.hv l a u v) v := by
  have hr : rr l u v ≠ 0 := (H.rr_pos ⟨hu, huU, huv.le, hv.le⟩ huv).ne'
  have hI := deriv_right H.cq_gttl.co H.cq_gttl.oo hu huU huv hv
  have hr2 : HasDerivAt (fun y => rr l u y ^ 2) (2 * rr l u v * l u v) v :=
    ((H.rr_v hu huU huv hv).pow 2).congr_deriv (by norm_num)
  have hd : HasDerivAt (fun y => hh l a u y)
      ((gg l a u v * tt l a u v ^ 2 * l u v * rr l u v ^ 2 -
        (∫ t in u..v, gg l a u t * tt l a u t ^ 2 * l u t) * (2 * rr l u v * l u v)) /
          (rr l u v ^ 2) ^ 2) v := hI.div hr2 (pow_ne_zero 2 hr)
  refine hd.congr_deriv ?_
  have hh' : hh l a u v =
      (∫ t in u..v, gg l a u t * tt l a u t ^ 2 * l u t) / rr l u v ^ 2 := rfl
  unfold Loc.hv
  rw [hh']
  field_simp

/-- `h l` is continuous. -/
private lemma cq_hl : CQ (fun u v => hh l a u v * l u v) U V :=
  ContinuousOn.mul H.cont_hh H.cont_l

lemma bb_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => bb l a u y) (hh l a u v * l u v) v := by
  exact (deriv_right H.cq_hl.co H.cq_hl.oo hu huU huv hv).const_add 1

lemma nn_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => nn l a u y) (lu l a u v) v := by
  have hd : HasDerivAt (fun y => nn l a u y) (-(l u u * (hh l a u v * l u v))) v :=
    ((H.bb_v hu huU huv hv).const_mul (l u u)).neg
  exact hd.congr_deriv (by unfold lu; ring)

lemma co_hv : CO (Loc.hv l a) U V := by
  have h1 : CO (fun u v => gg l a u v * tt l a u v ^ 2) U V :=
    ContinuousOn.mul H.cont_gg.co (ContinuousOn.pow H.cont_tt.co 2)
  have h2 : CO (fun u v => 2 * hh l a u v) U V :=
    ContinuousOn.mul continuousOn_const H.cont_hh.co
  exact ContinuousOn.mul H.cont_l.co (ContinuousOn.sub (H.co_div2 h1) (H.co_div h2))

lemma oo_hv : OO 0 (Loc.hv l a) U V := by
  have h1 : OO (0 + 2) (fun u v => gg l a u v * tt l a u v ^ 2) U V :=
    (H.cont_gg.oo.mul (H.oo_tt.pow 2)).mono (by norm_num)
  have h2 : OO (0 + 1) (fun u v => 2 * hh l a u v) U V := H.oo_hh.const_mul 2
  exact H.cont_l.oo.mul ((H.oo_div2 h1).sub (H.oo_div h2))

/-- `r h = g - ḡ` -/
lemma rr_hh (h : (u, v) ∈ QQ U V) : rr l u v * hh l a u v = gg l a u v - bb l a u v := by
  obtain ⟨hu, huU, huv, hv⟩ : 1 ≤ u ∧ u ≤ U ∧ u ≤ v ∧ v ≤ V := h
  have hline : ∀ F : ℝ → ℝ → ℝ, CQ F U V → ContinuousOn (fun y => F u y) (Icc u v) := by
    intro F hF
    exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) (f := fun y : ℝ => (u, y)) hF
      (by fun_prop) (fun y hy => ⟨hu, huU, hy.1, hy.2.trans hv⟩)
  have hc : ContinuousOn
      (fun y => rr l u y * hh l a u y - (gg l a u y - bb l a u y)) (Icc u v) :=
    ((hline _ H.cont_rr).mul (hline _ H.cont_hh)).sub ((hline _ H.cont_gg).sub (hline _ H.cont_bb))
  have hd : ∀ y ∈ Ioo u v,
      HasDerivAt (fun y => rr l u y * hh l a u y - (gg l a u y - bb l a u y)) 0 y := by
    intro y hy
    have hyV : y < V := lt_of_lt_of_le hy.2 hv
    have hr : rr l u y ≠ 0 := (H.rr_pos ⟨hu, huU, hy.1.le, hyV.le⟩ hy.1).ne'
    refine (((H.rr_v hu huU hy.1 hyV).mul (H.hh_v hu huU hy.1 hyV)).sub
      ((H.gg_v hu huU hy.1 hyV).sub (H.bb_v hu huU hy.1 hyV))).congr_deriv ?_
    unfold Loc.hv
    field_simp
    ring
  have h1 := le_of_deriv_nonneg huv hc hd (fun _ _ => le_rfl)
  have h2 := le_of_deriv_nonpos huv hc hd (fun _ _ => le_rfl)
  simp only [rr_diag, hh_diag, gg_diag, bb_diag] at h1 h2
  linarith

/-- `1 - 2m/r = ḡ/g` off the centre -/
lemma one_sub (h : (u, v) ∈ QQ U V) (huv : u < v) :
    1 - 2 * mm l a u v / rr l u v = bb l a u v / gg l a u v := by
  have hr : rr l u v ≠ 0 := (H.rr_pos h huv).ne'
  have hm : mm l a u v = rr l u v * (1 - bb l a u v / gg l a u v) / 2 := rfl
  have h1 : 2 * mm l a u v / rr l u v = 1 - bb l a u v / gg l a u v := by
    rw [hm]
    field_simp
  rw [h1]
  ring

/-- `μ/((1-μ) r) = h/ḡ` off the centre -/
lemma q_eq (h : (u, v) ∈ QQ U V) (huv : u < v) :
    (2 * mm l a u v / rr l u v) / ((1 - 2 * mm l a u v / rr l u v) * rr l u v) =
      hh l a u v / bb l a u v := by
  have hr : rr l u v ≠ 0 := (H.rr_pos h huv).ne'
  have hg : gg l a u v ≠ 0 := (lt_of_lt_of_le one_pos (H.gg_ge_one h)).ne'
  have hb : bb l a u v ≠ 0 := (lt_of_lt_of_le one_pos (H.bb_ge_one h)).ne'
  have h1 := H.one_sub h huv
  have h2 : 2 * mm l a u v / rr l u v = rr l u v * hh l a u v / gg l a u v := by
    rw [H.rr_hh h, sub_div, div_self hg]
    linarith
  rw [h1, h2]
  field_simp

lemma mm_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => mm l a u y)
      (bb l a u v / gg l a u v * l u v * tt l a u v ^ 2 / 2) v := by
  have h : (u, v) ∈ QQ U V := ⟨hu, huU, huv.le, hv.le⟩
  have hr : rr l u v ≠ 0 := (H.rr_pos h huv).ne'
  have hg : gg l a u v ≠ 0 := (lt_of_lt_of_le one_pos (H.gg_ge_one h)).ne'
  have hd : HasDerivAt (fun y => mm l a u y)
      ((l u v * (1 - bb l a u v / gg l a u v) +
        rr l u v * -((hh l a u v * l u v * gg l a u v -
          bb l a u v * (gg l a u v * tt l a u v ^ 2 * l u v / rr l u v)) / gg l a u v ^ 2)) / 2) v :=
    ((H.rr_v hu huU huv hv).mul
      (((H.bb_v hu huU huv hv).div (H.gg_v hu huU huv hv) hg).const_sub 1)).div_const 2
  refine hd.congr_deriv ?_
  have hb : bb l a u v = gg l a u v - rr l u v * hh l a u v := by linarith [H.rr_hh h]
  rw [hb]
  field_simp
  ring

end Adm
end Loc
end ScalarCollapse
