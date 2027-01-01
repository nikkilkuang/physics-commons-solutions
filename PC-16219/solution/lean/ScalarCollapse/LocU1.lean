import ScalarCollapse.LocV

/-!
# Derivatives along the ingoing rays, part 1: `l`, `a`, `r`, `α`, `φ`, `∂_u (r φ)`
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

/-! ### Auxiliary lemmas -/

namespace LocU1

variable {F G F' : ℝ → ℝ → ℝ} {U V u v : ℝ}

lemma cq_mul (hF : CQ F U V) (hG : CQ G U V) : CQ (fun x y => F x y * G x y) U V :=
  ContinuousOn.mul hF hG

lemma cq_add (hF : CQ F U V) (hG : CQ G U V) : CQ (fun x y => F x y + G x y) U V :=
  ContinuousOn.add hF hG

lemma cq_sub (hF : CQ F U V) (hG : CQ G U V) : CQ (fun x y => F x y - G x y) U V :=
  ContinuousOn.sub hF hG

lemma cq_neg (hF : CQ F U V) : CQ (fun x y => -F x y) U V :=
  ContinuousOn.neg hF

/-- Near an interior point of an ingoing ray all points are in the region. -/
lemma ev_QQ (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    ∀ᶠ x in 𝓝 u, (x, v) ∈ QQ U V ∧ x < v := by
  filter_upwards [Ioo_mem_nhds hu huU, Iio_mem_nhds huv] with x hx hx'
  exact ⟨⟨hx.1.le, hx.2.le, le_of_lt hx', hv⟩, hx'⟩

/-- Fundamental theorem of calculus along a cone, from the centre on. -/
lemma ftc_v (hF : CQ F U V) (hF' : CO F' U V) (hb : OO 0 F' U V) (h : (u, v) ∈ QQ U V)
    (hd : ∀ y, u < y → y < v → HasDerivAt (fun y => F u y) (F' u y) y) :
    ∫ y in u..v, F' u y = F u v - F u u := by
  obtain ⟨hu, huU, huv, hv⟩ := h
  have hc : ContinuousOn (fun y => F u y) (Icc u v) := by
    have h1 : ContinuousOn (fun y : ℝ => (u, y)) (Icc u v) := by fun_prop
    exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) hF h1
      (fun y hy => ⟨hu, huU, hy.1, hy.2.trans hv⟩)
  exact intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le huv hc
    (fun y hy => hd y hy.1 hy.2) (intervalIntegrable_v hF' hb hu huU huv hv)

/-- Fundamental theorem of calculus along an ingoing ray, from the initial cone on. -/
lemma ftc_u (hF : CQ F U V) (hF' : CO F' U V) (hb : OO 0 F' U V) (h : (u, v) ∈ QQ U V)
    (hd : ∀ s, 1 < s → s < u → HasDerivAt (fun s => F s v) (F' s v) s) :
    ∫ s in (1 : ℝ)..u, F' s v = F u v - F 1 v := by
  obtain ⟨hu, huU, huv, hv⟩ := h
  have hc : ContinuousOn (fun s => F s v) (Icc 1 u) := by
    have h1 : ContinuousOn (fun s : ℝ => (s, v)) (Icc 1 u) := by fun_prop
    exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) hF h1
      (fun s hs => ⟨hs.1, hs.2.trans huU, hs.2.trans huv, hv⟩)
  exact intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hu hc
    (fun s hs => hd s hs.1 hs.2) (intervalIntegrable_u hF' hb hu huU huv hv)

/-- On the centre `r ∂_u φ = 0`. -/
lemma BB_zero (l a : ℝ → ℝ → ℝ) (ψ : ℝ → ℝ) (u : ℝ) : BB l a ψ u u = 0 := by
  have h1 : KK l a ψ u u = 0 := intervalIntegral.integral_same
  have h2 : ph l a ψ u u = al l a ψ u u := by
    unfold ph
    rw [tt_diag, sub_zero]
  unfold BB WW
  rw [h1, h2, nn_diag]
  ring

end LocU1

open LocU1

namespace RSol

variable {d : Data} {l a : ℝ → ℝ → ℝ} {U V u v : ℝ} (H : RSol d.dψ U V l a)
include H

/-! ### `l`, `a`, `r` -/

lemma l_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => l x v) (lu l a u v) u := by
  have h := (deriv_left H.toAdm.cont_Fl.co hu huU huv hv).const_add (1 / 2)
  refine HasDerivAt.congr_of_eventuallyEq h ?_
  filter_upwards [ev_QQ hu huU huv hv] with x hx
  exact H.int_l x v hx.1

lemma a_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => a x v) (Fa (l u) (a u) u v) u := by
  have h := (deriv_left H.toAdm.cont_Fa.co hu huU huv hv).const_add (4 * d.dψ v)
  refine HasDerivAt.congr_of_eventuallyEq h ?_
  filter_upwards [ev_QQ hu huU huv hv] with x hx
  exact H.int_a x v hx.1

lemma rr_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => rr l x v) (nn l a u v) u := by
  have h := deriv_int_v H.cont_l H.toAdm.cont_lu.co H.toAdm.cont_lu.oo
    (fun x y h1 h2 h3 h4 => H.l_u h1 h2 h3 h4) hu huU huv hv H.le
  refine HasDerivAt.congr_deriv h ?_
  have e : (∫ y in u..v, lu l a u y) = -(l u u) * ∫ y in u..v, sH (l u) (a u) u y * l u y := by
    rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr fun y _ => ?_
    change -(l u y * l u u * hh l a u y) = -(l u u) * (hh l a u y * l u y)
    ring
  rw [e]
  unfold nn bb sB
  ring

/-! ### `α` -/

lemma cont_al : CQ (al l a d.ψ) U V := by
  have h1 : CQ (fun _ y => d.ψ y) U V := by
    refine ContinuousOn.comp (g := d.ψ) d.cont continuous_snd.continuousOn ?_
    rintro ⟨x, y⟩ ⟨h1, -, h3, -⟩
    exact le_trans h1 h3
  have hG : CQ (fun s y => l s s * hh l a s y * tt l a s y) U V :=
    cq_mul (cq_mul (H.cont_l.diag H.le) H.toAdm.cont_hh) H.toAdm.cont_tt
  have h2 := cont_int_u hG.co hG.oo
  exact cq_add (ContinuousOn.const_mul h1 2) h2

lemma al_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => al l a d.ψ x v) (l u u * hh l a u v * tt l a u v) u := by
  have hG : CQ (fun s y => l s s * hh l a s y * tt l a s y) U V :=
    cq_mul (cq_mul (H.cont_l.diag H.le) H.toAdm.cont_hh) H.toAdm.cont_tt
  exact (deriv_left hG.co hu huU huv hv).const_add (2 * d.ψ v)

lemma al_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => al l a d.ψ u y) (l u v * a u v) v := by
  have hG : CQ (fun s y => l s s * hh l a s y * tt l a s y) U V :=
    cq_mul (cq_mul (H.cont_l.diag H.le) H.toAdm.cont_hh) H.toAdm.cont_tt
  -- the derivative of `l(s,s) h θ` along the cones is the derivative of `l a` along the rays
  have hGv : CQ (fun s y => lu l a s y * a s y + l s y * Fa (l s) (a s) s y) U V :=
    cq_add (cq_mul H.toAdm.cont_lu H.cont_a) (cq_mul H.cont_l H.toAdm.cont_Fa)
  have h1 := deriv_int_u hG.co hGv.co (fun s y s1 s2 s3 s4 => by
    refine (((H.toAdm.hh_v s1 s2 s3 s4).const_mul (l s s)).mul
      (H.toAdm.tt_v s1 s2 s3 s4)).congr_deriv ?_
    have e : Fa (l s) (a s) s y = l s s * (2 * hh l a s y * a s y +
      gg l a s y * tt l a s y ^ 3 / rr l s y ^ 2 - 3 * hh l a s y * tt l a s y / rr l s y) := rfl
    rw [e]
    unfold lu Loc.hv
    ring) hu huU huv hv
  have h2 := ftc_u (F := fun s y => l s y * a s y) (cq_mul H.cont_l H.cont_a) hGv.co hGv.oo
    ⟨hu, huU, huv.le, hv.le⟩ (fun s s1 s2 => (H.l_u s1 (s2.trans_le huU) (s2.trans huv) hv.le).mul
      (H.a_u s1 (s2.trans_le huU) (s2.trans huv) hv.le))
  have h3 : l 1 v = 1 / 2 := by
    rw [H.int_l 1 v ⟨le_rfl, H.one_le, (hu.trans_lt huv).le, hv.le⟩,
      intervalIntegral.integral_same, add_zero]
  have h4 : a 1 v = 4 * d.dψ v := by
    rw [H.int_a 1 v ⟨le_rfl, H.one_le, (hu.trans_lt huv).le, hv.le⟩,
      intervalIntegral.integral_same, add_zero]
  have h5 := ((d.deriv v (hu.trans_lt huv)).const_mul 2).add h1
  refine HasDerivAt.congr_deriv h5 ?_
  rw [h2, h3, h4]
  ring

/-! ### `φ` and `r φ` -/

lemma cont_ph : CQ (ph l a d.ψ) U V := by
  exact cq_sub H.cont_al H.toAdm.cont_tt

lemma ph_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => ph l a d.ψ u y) (l u v * tt l a u v / rr l u v) v := by
  refine ((H.al_v hu huU huv hv).sub (H.toAdm.tt_v hu huU huv hv)).congr_deriv ?_
  ring

lemma rph_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => rr l u y * ph l a d.ψ u y) (l u v * al l a d.ψ u v) v := by
  have hr : rr l u v ≠ 0 := (H.toAdm.rr_pos ⟨hu, huU, huv.le, hv.le⟩ huv).ne'
  refine ((H.toAdm.rr_v hu huU huv hv).mul (H.ph_v hu huU huv hv)).congr_deriv ?_
  have e : ph l a d.ψ u v = al l a d.ψ u v - tt l a u v := rfl
  rw [e]
  field_simp
  ring

lemma rph_eq (h : (u, v) ∈ QQ U V) :
    rr l u v * ph l a d.ψ u v = ∫ y in u..v, l u y * al l a d.ψ u y := by
  have hc : CQ (fun x y => l x y * al l a d.ψ x y) U V := cq_mul H.cont_l H.cont_al
  rw [ftc_v (F := fun x y => rr l x y * ph l a d.ψ x y) (F' := fun x y => l x y * al l a d.ψ x y)
    (cq_mul H.toAdm.cont_rr H.cont_ph) hc.co hc.oo h
    (fun y h1 h2 => H.rph_v h.1 h.2.1 h1 (h2.trans_le h.2.2.2)), rr_diag, zero_mul, sub_zero]

/-- `∂_u ∂_v (r φ)` -/
lemma lal_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => l x v * al l a d.ψ x v) (lu l a u v * ph l a d.ψ u v) u := by
  refine ((H.l_u hu huU huv hv).mul (H.al_u hu huU huv hv)).congr_deriv ?_
  unfold ph lu
  ring

lemma cont_KK : CQ (KK l a d.ψ) U V := by
  have hc : CQ (fun x y => l x y * hh l a x y * ph l a d.ψ x y) U V :=
    cq_mul (cq_mul H.cont_l H.toAdm.cont_hh) H.cont_ph
  exact cont_int_v hc.co hc.oo

lemma cont_WW : CQ (WW l a d.ψ) U V := by
  exact cq_sub (cq_neg (cq_mul (H.cont_l.diag H.le) (H.cont_al.diag H.le)))
    (cq_mul (H.cont_l.diag H.le) H.cont_KK)

lemma rph_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => rr l x v * ph l a d.ψ x v) (WW l a d.ψ u v) u := by
  have hc : CQ (fun x y => lu l a x y * ph l a d.ψ x y) U V := cq_mul H.toAdm.cont_lu H.cont_ph
  have h := deriv_int_v (cq_mul H.cont_l H.cont_al) hc.co hc.oo
    (fun x y h1 h2 h3 h4 => H.lal_u h1 h2 h3 h4) hu huU huv hv H.le
  refine HasDerivAt.congr_deriv (HasDerivAt.congr_of_eventuallyEq h ?_) ?_
  · filter_upwards [ev_QQ hu huU huv hv] with x hx
    exact H.rph_eq hx.1
  have e : (∫ y in u..v, lu l a u y * ph l a d.ψ u y) = -(l u u) * KK l a d.ψ u v := by
    unfold KK
    rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr fun y _ => ?_
    change -(l u y * l u u * hh l a u y) * ph l a d.ψ u y =
      -(l u u) * (l u y * hh l a u y * ph l a d.ψ u y)
    ring
  rw [e]
  unfold WW
  ring

/-- `∂_v ∂_u (r φ)` -/
lemma WW_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => WW l a d.ψ u y) (lu l a u v * ph l a d.ψ u v) v := by
  have hc : CQ (fun x y => l x y * hh l a x y * ph l a d.ψ x y) U V :=
    cq_mul (cq_mul H.cont_l H.toAdm.cont_hh) H.cont_ph
  have h := ((deriv_right hc.co hc.oo hu huU huv hv).const_mul (l u u)).const_sub
    (-(l u u * al l a d.ψ u u))
  refine HasDerivAt.congr_deriv h ?_
  unfold lu
  ring

lemma ph_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => ph l a d.ψ x v) (BB l a d.ψ u v / rr l u v) u := by
  have hr : rr l u v ≠ 0 := (H.toAdm.rr_pos ⟨hu.le, huU.le, huv.le, hv⟩ huv).ne'
  have h := (H.rph_u hu huU huv hv).fun_div (H.rr_u hu huU huv hv) hr
  refine HasDerivAt.congr_deriv (HasDerivAt.congr_of_eventuallyEq h ?_) ?_
  · filter_upwards [ev_QQ hu huU huv hv] with x hx
    have hx' : rr l x v ≠ 0 := (H.toAdm.rr_pos hx.1 hx.2).ne'
    field_simp
  · unfold BB
    field_simp

/-! ### `B = r ∂_u φ` -/

lemma cont_BB : CQ (BB l a d.ψ) U V := by
  exact cq_sub H.cont_WW (cq_mul H.toAdm.cont_nn H.cont_ph)

lemma BB_v (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => BB l a d.ψ u y)
      (-(nn l a u v * l u v * tt l a u v / rr l u v)) v := by
  refine ((H.WW_v hu huU huv hv).sub
    ((H.toAdm.nn_v hu huU huv hv).mul (H.ph_v hu huU huv hv))).congr_deriv ?_
  ring

lemma oo_BB : OO 1 (BB l a d.ψ) U V := by
  have hc : CQ (fun x y => nn l a x y * l x y * tt l a x y) U V :=
    cq_mul (cq_mul H.toAdm.cont_nn H.cont_l) H.toAdm.cont_tt
  have h1 : CO (fun x y => nn l a x y * l x y * tt l a x y / rr l x y) U V :=
    H.toAdm.co_div hc.co
  have h2 : OO 0 (fun x y => nn l a x y * l x y * tt l a x y / rr l x y) U V := by
    refine H.toAdm.oo_div (k := 0) ?_
    exact OO.mul (cq_mul H.toAdm.cont_nn H.cont_l).oo H.toAdm.oo_tt
  have h3 : CO (fun x y => -(nn l a x y * l x y * tt l a x y / rr l x y)) U V :=
    ContinuousOn.neg h1
  refine OO.congr (OO.int h2.neg) fun x y x1 x2 x3 x4 => ?_
  rw [ftc_v (F := BB l a d.ψ)
    (F' := fun x y => -(nn l a x y * l x y * tt l a x y / rr l x y))
    H.cont_BB h3 h2.neg ⟨x1, x2, x3.le, x4⟩
    (fun z h1 h2 => H.BB_v x1 x2 h1 (h2.trans_le x4)), BB_zero, sub_zero]

end RSol

@[simp] lemma BB_diag (l a : ℝ → ℝ → ℝ) (ψ : ℝ → ℝ) (u : ℝ) : BB l a ψ u u = 0 := by
  exact BB_zero l a ψ u

end Loc
end ScalarCollapse
