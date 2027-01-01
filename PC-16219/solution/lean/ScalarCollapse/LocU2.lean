import ScalarCollapse.LocU1

/-!
# Derivatives along the ingoing rays, part 2: `θ`, `g`, `h`, `ḡ`

Off the centre the derivatives `∂_u θ`, `∂_u h` are continuous and bounded.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc
namespace RSol

variable {d : Data} {l a : ℝ → ℝ → ℝ} {U V u v : ℝ} (H : RSol d.dψ U V l a)
include H

lemma tt_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => tt l a x v) (tu l a d.ψ u v) u := by
  have h := (H.al_u hu huU huv hv).fun_sub (H.ph_u hu huU huv hv)
  have he : (fun x => tt l a x v) = fun x => al l a d.ψ x v - ph l a d.ψ x v := by
    funext x
    unfold ph
    ring
  rw [he]
  exact h

/-- `l(u,u)` as a function on `QQ U V` -/
private lemma cont_ldiag : CQ (fun u _ => l u u) U V := CQ.diag H.cont_l H.le

lemma co_tu : CO (tu l a d.ψ) U V := by
  have h1 : CO (fun u _ => l u u) U V := H.cont_ldiag.co
  have h2 : CO (hh l a) U V := H.toAdm.cont_hh.co
  have h3 : CO (tt l a) U V := H.toAdm.cont_tt.co
  have h4 : CO (fun u v => BB l a d.ψ u v / rr l u v) U V := H.toAdm.co_div H.cont_BB.co
  exact ((ContinuousOn.mul h1 h2).mul h3).sub h4

lemma oo_tu : OO 0 (tu l a d.ψ) U V := by
  have h1 : OO 0 (fun u _ => l u u) U V := H.cont_ldiag.oo
  have h2 : OO 1 (hh l a) U V := H.toAdm.oo_hh
  have h3 : OO 1 (tt l a) U V := H.toAdm.oo_tt
  have h4 : OO 0 (fun u v => BB l a d.ψ u v / rr l u v) U V := H.toAdm.oo_div H.oo_BB
  have h5 : OO 0 (fun u v => l u u * hh l a u v * tt l a u v) U V :=
    ((h1.mul h2).mul h3).mono (Nat.zero_le _)
  exact h5.sub h4

lemma co_e1 : CO (e1 l a d.ψ) U V := by
  have h1 : CO (tt l a) U V := H.toAdm.cont_tt.co
  have h2 : CO l U V := H.cont_l.co
  have h3 : CO (lu l a) U V := H.toAdm.cont_lu.co
  have h4 : CO (nn l a) U V := H.toAdm.cont_nn.co
  have h5 : CO (fun u v => 2 * tt l a u v * tu l a d.ψ u v * l u v) U V :=
    ((continuousOn_const.mul h1).mul H.co_tu).mul h2
  have h6 : CO (fun u v => tt l a u v ^ 2 * lu l a u v) U V := (ContinuousOn.pow h1 2).mul h3
  have h7 : CO (fun u v => tt l a u v ^ 2 * l u v * nn l a u v) U V :=
    ((ContinuousOn.pow h1 2).mul h2).mul h4
  have h8 : CO (fun u v => 2 * tt l a u v * tu l a d.ψ u v * l u v / rr l u v) U V :=
    H.toAdm.co_div h5
  have h9 : CO (fun u v => tt l a u v ^ 2 * lu l a u v / rr l u v) U V := H.toAdm.co_div h6
  have h10 : CO (fun u v => tt l a u v ^ 2 * l u v * nn l a u v / rr l u v ^ 2) U V :=
    H.toAdm.co_div2 h7
  exact (ContinuousOn.add h8 h9).sub h10

lemma oo_e1 : OO 0 (e1 l a d.ψ) U V := by
  have h1 : OO 1 (tt l a) U V := H.toAdm.oo_tt
  have h2 : OO 0 l U V := H.cont_l.oo
  have h3 : OO 1 (lu l a) U V := H.toAdm.oo_lu
  have h4 : OO 0 (nn l a) U V := H.toAdm.cont_nn.oo
  have h5 : OO (0 + 1) (fun u v => 2 * tt l a u v * tu l a d.ψ u v * l u v) U V :=
    ((h1.const_mul 2).mul H.oo_tu).mul h2
  have h6 : OO (0 + 1) (fun u v => tt l a u v ^ 2 * lu l a u v) U V :=
    ((h1.pow 2).mul h3).mono (by norm_num)
  have h7 : OO (0 + 2) (fun u v => tt l a u v ^ 2 * l u v * nn l a u v) U V :=
    ((h1.pow 2).mul h2).mul h4
  exact ((H.toAdm.oo_div h5).add (H.toAdm.oo_div h6)).sub (H.toAdm.oo_div2 h7)

lemma cont_E1 : CQ (E1 l a d.ψ) U V := cont_int_v H.co_e1 H.oo_e1

lemma E1_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => E1 l a d.ψ u y) (e1 l a d.ψ u v) v :=
  deriv_right H.co_e1 H.oo_e1 hu huU huv hv

/-- `θ² l / r` is continuous, also on the centre. -/
private lemma cont_F1 : CQ (fun u v => tt l a u v ^ 2 * l u v / rr l u v) U V := by
  have h1 : OO (1 + 1) (fun u v => tt l a u v ^ 2 * l u v) U V :=
    (H.toAdm.oo_tt.pow 2).mul H.cont_l.oo
  have h2 : CO (fun u v => tt l a u v ^ 2 * l u v) U V :=
    (ContinuousOn.pow H.toAdm.cont_tt.co 2).mul H.cont_l.co
  exact glue (H.toAdm.co_div h2) (H.toAdm.oo_div h1) (fun u _ _ => by simp)

private lemma F1_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => tt l a x v ^ 2 * l x v / rr l x v) (e1 l a d.ψ u v) u := by
  have hr : rr l u v ≠ 0 := (H.toAdm.rr_pos ⟨hu.le, huU.le, huv.le, hv⟩ huv).ne'
  have h := (((H.tt_u hu huU huv hv).fun_pow 2).fun_mul (H.l_u hu huU huv hv)).fun_div
    (H.rr_u hu huU huv hv) hr
  refine h.congr_deriv ?_
  unfold e1
  field_simp
  ring

lemma gg_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => gg l a x v) (gg l a u v * E1 l a d.ψ u v) u := by
  have h := deriv_int_v H.cont_F1 H.co_e1 H.oo_e1 (fun x y h1 h2 h3 h4 => H.F1_u h1 h2 h3 h4)
    hu huU huv hv H.le
  have h0 : -(tt l a u u ^ 2 * l u u / rr l u u) + ∫ y in u..v, e1 l a d.ψ u y =
      E1 l a d.ψ u v := by
    unfold E1
    simp
  exact (h.congr_deriv h0).exp

lemma co_e2 : CO (e2 l a d.ψ) U V := by
  have h1 : CO (tt l a) U V := H.toAdm.cont_tt.co
  have h2 : CO l U V := H.cont_l.co
  have h3 : CO (lu l a) U V := H.toAdm.cont_lu.co
  have h4 : CO (gg l a) U V := H.toAdm.cont_gg.co
  have h5 : CO (E1 l a d.ψ) U V := H.cont_E1.co
  exact ((((ContinuousOn.mul h4 h5).mul (ContinuousOn.pow h1 2)).mul h2).add
    ((((continuousOn_const.mul h4).mul h1).mul H.co_tu).mul h2)).add
    ((ContinuousOn.mul h4 (ContinuousOn.pow h1 2)).mul h3)

lemma oo_e2 : OO 1 (e2 l a d.ψ) U V := by
  have h1 : OO 1 (tt l a) U V := H.toAdm.oo_tt
  have h2 : OO 0 l U V := H.cont_l.oo
  have h3 : OO 1 (lu l a) U V := H.toAdm.oo_lu
  have h4 : OO 0 (gg l a) U V := H.toAdm.cont_gg.oo
  have h5 : OO 0 (E1 l a d.ψ) U V := H.cont_E1.oo
  have h6 : OO 1 (fun u v => gg l a u v * E1 l a d.ψ u v * tt l a u v ^ 2 * l u v) U V :=
    (((h4.mul h5).mul (h1.pow 2)).mul h2).mono (by norm_num)
  have h7 : OO 1 (fun u v => 2 * gg l a u v * tt l a u v * tu l a d.ψ u v * l u v) U V :=
    ((((h4.const_mul 2).mul h1).mul H.oo_tu).mul h2).mono (by norm_num)
  have h8 : OO 1 (fun u v => gg l a u v * tt l a u v ^ 2 * lu l a u v) U V :=
    ((h4.mul (h1.pow 2)).mul h3).mono (by norm_num)
  exact (h6.add h7).add h8

/-- `g θ² l` is continuous, also on the centre. -/
private lemma cont_F2 : CQ (fun u v => gg l a u v * tt l a u v ^ 2 * l u v) U V :=
  (ContinuousOn.mul H.toAdm.cont_gg (ContinuousOn.pow H.toAdm.cont_tt 2)).mul H.cont_l

private lemma F2_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => gg l a x v * tt l a x v ^ 2 * l x v) (e2 l a d.ψ u v) u := by
  have h := ((H.gg_u hu huU huv hv).fun_mul ((H.tt_u hu huU huv hv).fun_pow 2)).fun_mul
    (H.l_u hu huU huv hv)
  refine h.congr_deriv ?_
  unfold e2
  ring

lemma hh_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => hh l a x v) (Loc.hu l a d.ψ u v) u := by
  have hr : rr l u v ≠ 0 := (H.toAdm.rr_pos ⟨hu.le, huU.le, huv.le, hv⟩ huv).ne'
  have h := deriv_int_v H.cont_F2 H.co_e2 (H.oo_e2.mono (Nat.zero_le 1))
    (fun x y h1 h2 h3 h4 => H.F2_u h1 h2 h3 h4) hu huU huv hv H.le
  have h0 : -(gg l a u u * tt l a u u ^ 2 * l u u) + ∫ y in u..v, e2 l a d.ψ u y =
      ∫ y in u..v, e2 l a d.ψ u y := by
    simp
  have h' := (h.congr_deriv h0).fun_div ((H.rr_u hu huU huv hv).fun_pow 2) (pow_ne_zero 2 hr)
  refine HasDerivAt.congr_deriv (f := fun x => hh l a x v) h' ?_
  have hd : hh l a u v = (∫ y in u..v, gg l a u y * tt l a u y ^ 2 * l u y) / rr l u v ^ 2 := rfl
  unfold Loc.hu
  rw [hd]
  generalize (∫ y in u..v, gg l a u y * tt l a u y ^ 2 * l u y) = I
  generalize (∫ y in u..v, e2 l a d.ψ u y) = J
  field_simp
  ring

lemma co_hu : CO (Loc.hu l a d.ψ) U V := by
  have h1 : CO (fun u v => ∫ y in u..v, e2 l a d.ψ u y) U V :=
    (cont_int_v H.co_e2 (H.oo_e2.mono (Nat.zero_le 1))).co
  have h2 : CO (fun u v => 2 * hh l a u v * nn l a u v) U V :=
    (continuousOn_const.mul H.toAdm.cont_hh.co).mul H.toAdm.cont_nn.co
  exact ContinuousOn.sub (H.toAdm.co_div2 h1) (H.toAdm.co_div h2)

lemma oo_hu : OO 0 (Loc.hu l a d.ψ) U V := by
  have h1 : OO (0 + 2) (fun u v => ∫ y in u..v, e2 l a d.ψ u y) U V := H.oo_e2.int
  have h2 : OO (0 + 1) (fun u v => 2 * hh l a u v * nn l a u v) U V :=
    (H.toAdm.oo_hh.const_mul 2).mul H.toAdm.cont_nn.oo
  exact (H.toAdm.oo_div2 h1).sub (H.toAdm.oo_div h2)

lemma co_e3 : CO (e3 l a d.ψ) U V := by
  have h1 : CO l U V := H.cont_l.co
  have h2 : CO (hh l a) U V := H.toAdm.cont_hh.co
  have h3 : CO (lu l a) U V := H.toAdm.cont_lu.co
  exact (ContinuousOn.mul H.co_hu h1).add (ContinuousOn.mul h2 h3)

lemma oo_e3 : OO 0 (e3 l a d.ψ) U V := by
  have h1 : OO 0 (fun u v => Loc.hu l a d.ψ u v * l u v) U V := H.oo_hu.mul H.cont_l.oo
  have h2 : OO 0 (fun u v => hh l a u v * lu l a u v) U V :=
    (H.toAdm.oo_hh.mul H.toAdm.oo_lu).mono (Nat.zero_le _)
  exact h1.add h2

lemma cont_E3 : CQ (E3 l a d.ψ) U V := cont_int_v H.co_e3 H.oo_e3

lemma E3_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => E3 l a d.ψ u y) (e3 l a d.ψ u v) v :=
  deriv_right H.co_e3 H.oo_e3 hu huU huv hv

lemma bb_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => bb l a x v) (E3 l a d.ψ u v) u := by
  have hF : CQ (fun u v => hh l a u v * l u v) U V := ContinuousOn.mul H.toAdm.cont_hh H.cont_l
  have h := deriv_int_v hF H.co_e3 H.oo_e3
    (fun x y h1 h2 h3 h4 => (H.hh_u h1 h2 h3 h4).fun_mul (H.l_u h1 h2 h3 h4)) hu huU huv hv H.le
  have h0 : -(hh l a u u * l u u) + ∫ y in u..v, e3 l a d.ψ u y = E3 l a d.ψ u v := by
    unfold E3
    simp
  exact (h.congr_deriv h0).const_add 1

end RSol
end Loc
end ScalarCollapse
