import ScalarCollapse.LocU2

/-!
# The equation for `∂_u m`
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

/-! ### Auxiliary lemmas -/

section Aux
variable {F : ℝ → ℝ → ℝ} {U V : ℝ}

/-- The restriction of a continuous function to a cone. -/
private lemma cq_cone (h : CQ F U V) {u v : ℝ} (hu : 1 ≤ u) (huU : u ≤ U) (hv : v ≤ V) :
    ContinuousOn (fun y => F u y) (Icc u v) := by
  have h1 : ContinuousOn (fun y : ℝ => ((u, y) : ℝ × ℝ)) (Icc u v) := by fun_prop
  have h2 : MapsTo (fun y : ℝ => ((u, y) : ℝ × ℝ)) (Icc u v) (QQ U V) :=
    fun y hy => ⟨hu, huU, hy.1, hy.2.trans hv⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) h h1 h2

/-- A continuous function with derivative zero in the interior has equal values at the ends. -/
private lemma eq_of_deriv_zero {f f' : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b)
    (hc : ContinuousOn f (Icc a b)) (hd : ∀ x ∈ Ioo a b, HasDerivAt f (f' x) x)
    (h : ∀ x ∈ Ioo a b, f' x = 0) : f b = f a :=
  le_antisymm (le_of_deriv_nonpos hab hc hd fun x hx => (h x hx).le)
    (le_of_deriv_nonneg hab hc hd fun x hx => (h x hx).ge)

/-- The algebra behind `mu_eq`: with `b = ḡ`, `L = l(u,u)`, `ν = -L b`, `∂_u l = -l L h`,
`B = r ∂_u φ`, `hx = ∂_u h`, the derivative of
`ν (g - ḡ) - r (E3 - ḡ E1) + B² / L` along the cone vanishes. -/
private lemma key_alg {r t g h b l L B E1 E3 hx : ℝ} (hr : r ≠ 0) (hL : L ≠ 0)
    (h1 : r * h = g - b) (h2 : -(L * b) * h + r * hx = g * E1 - E3) :
    (-(l * L * h) * (g - b) + -(L * b) * (g * t ^ 2 * l / r - h * l)) -
      (l * (E3 - b * E1) + r * ((hx * l + h * -(l * L * h)) - (h * l * E1 +
        b * (2 * t * (L * h * t - B / r) * l / r + t ^ 2 * -(l * L * h) / r -
          t ^ 2 * l * -(L * b) / r ^ 2)))) +
      2 * B * -(-(L * b) * l * t / r) / L = 0 := by
  linear_combination (norm := skip) (-l) * h2 +
    (l * L * h + l * E1 + L * b * t ^ 2 * l / r) * h1
  field_simp
  ring

end Aux

namespace RSol

variable {d : Data} {l a : ℝ → ℝ → ℝ} {U V u v : ℝ} (H : RSol d.dψ U V l a)
include H

/-- The derivative of `r h = g - ḡ` with respect to `u`. -/
lemma hu_eq (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    nn l a u v * hh l a u v + rr l u v * Loc.hu l a d.ψ u v =
      gg l a u v * E1 l a d.ψ u v - E3 l a d.ψ u v := by
  have h1 : HasDerivAt (fun x => rr l x v * hh l a x v)
      (nn l a u v * hh l a u v + rr l u v * Loc.hu l a d.ψ u v) u :=
    (rr_u H hu huU huv hv).mul (hh_u H hu huU huv hv)
  have h2 : HasDerivAt (fun x => gg l a x v - bb l a x v)
      (gg l a u v * E1 l a d.ψ u v - E3 l a d.ψ u v) u :=
    (gg_u H hu huU huv hv).sub (bb_u H hu huU huv hv)
  have h3 : (fun x => rr l x v * hh l a x v) =ᶠ[𝓝 u] fun x => gg l a x v - bb l a x v := by
    filter_upwards [Ioo_mem_nhds hu (lt_min huU huv)] with x hx
    exact H.toAdm.rr_hh ⟨hx.1.le, (hx.2.trans_le (min_le_left _ _)).le,
      (hx.2.trans_le (min_le_right _ _)).le, hv⟩
  exact h1.unique (h2.congr_of_eventuallyEq h3)

lemma mm_u (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    HasDerivAt (fun x => mm l a x v) (Loc.mu l a d.ψ u v) u := by
  have hg : gg l a u v ≠ 0 :=
    (lt_of_lt_of_le one_pos (H.toAdm.gg_ge_one ⟨hu.le, huU.le, huv.le, hv⟩)).ne'
  have h : HasDerivAt (fun x => mm l a x v)
      ((nn l a u v * (1 - bb l a u v / gg l a u v) + rr l u v *
        -((E3 l a d.ψ u v * gg l a u v - bb l a u v * (gg l a u v * E1 l a d.ψ u v)) /
          gg l a u v ^ 2)) / 2) u :=
    ((rr_u H hu huU huv hv).mul
      (((bb_u H hu huU huv hv).div (gg_u H hu huU huv hv) hg).const_sub 1)).div_const 2
  refine h.congr_deriv ?_
  unfold Loc.mu
  field_simp
  ring

/-- `ν (g - ḡ) - r (∂_u ḡ - ḡ ∂_u log g) + (r ∂_u φ)² / l(u,u) = 0` -/
private lemma key_zero (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    nn l a u v * (gg l a u v - bb l a u v) -
      rr l u v * (E3 l a d.ψ u v - bb l a u v * E1 l a d.ψ u v) +
      BB l a d.ψ u v ^ 2 / l u u = 0 := by
  have hL : l u u ≠ 0 :=
    (H.toAdm.pos u u ⟨hu.le, huU.le, le_refl _, huv.le.trans hv⟩).ne'
  have c : ∀ {F : ℝ → ℝ → ℝ}, CQ F U V → ContinuousOn (fun y => F u y) (Icc u v) :=
    fun hF => cq_cone hF hu.le huU.le hv
  have h := eq_of_deriv_zero
    (f := fun y => nn l a u y * (gg l a u y - bb l a u y) -
      rr l u y * (E3 l a d.ψ u y - bb l a u y * E1 l a d.ψ u y) + BB l a d.ψ u y ^ 2 / l u u)
    (f' := fun y => (lu l a u y * (gg l a u y - bb l a u y) + nn l a u y *
        (gg l a u y * tt l a u y ^ 2 * l u y / rr l u y - hh l a u y * l u y)) -
      (l u y * (E3 l a d.ψ u y - bb l a u y * E1 l a d.ψ u y) + rr l u y *
        (e3 l a d.ψ u y - (hh l a u y * l u y * E1 l a d.ψ u y +
          bb l a u y * e1 l a d.ψ u y))) +
      2 * BB l a d.ψ u y * -(nn l a u y * l u y * tt l a u y / rr l u y) / l u u)
    huv.le ?_ ?_ ?_
  · refine h.trans ?_
    simp [gg_diag, bb_diag, rr_diag, BB_diag]
  · exact (((c H.toAdm.cont_nn).mul ((c H.toAdm.cont_gg).sub (c H.toAdm.cont_bb))).sub
      ((c H.toAdm.cont_rr).mul ((c (cont_E3 H)).sub
        ((c H.toAdm.cont_bb).mul (c (cont_E1 H)))))).add
      (((c (cont_BB H)).pow 2).div_const _)
  · intro y hy
    have hyV : y < V := hy.2.trans_le hv
    have hB : HasDerivAt (fun y => BB l a d.ψ u y ^ 2)
        (2 * BB l a d.ψ u y * -(nn l a u y * l u y * tt l a u y / rr l u y)) y := by
      have := (BB_v H hu.le huU.le hy.1 hyV).pow 2
      refine this.congr_deriv ?_
      norm_num
    exact (((H.toAdm.nn_v hu.le huU.le hy.1 hyV).mul
      ((H.toAdm.gg_v hu.le huU.le hy.1 hyV).sub (H.toAdm.bb_v hu.le huU.le hy.1 hyV))).sub
      ((H.toAdm.rr_v hu.le huU.le hy.1 hyV).mul ((E3_v H hu.le huU.le hy.1 hyV).sub
        ((H.toAdm.bb_v hu.le huU.le hy.1 hyV).mul (E1_v H hu.le huU.le hy.1 hyV))))).add
      (hB.div_const _)
  · intro y hy
    have hyV : y < V := hy.2.trans_le hv
    have hm : (u, y) ∈ QQ U V := ⟨hu.le, huU.le, hy.1.le, hyV.le⟩
    exact key_alg (H.toAdm.rr_pos hm hy.1).ne' hL (H.toAdm.rr_hh hm)
      (hu_eq H hu huU hy.1 hyV.le)

/-- `∂_u m = (1-μ) (r ∂_u φ)² / (2 ∂_u r)` -/
theorem mu_eq (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) :
    Loc.mu l a d.ψ u v =
      bb l a u v / gg l a u v * BB l a d.ψ u v ^ 2 / (2 * nn l a u v) := by
  have hm : (u, v) ∈ QQ U V := ⟨hu.le, huU.le, huv.le, hv⟩
  have hL : l u u ≠ 0 :=
    (H.toAdm.pos u u ⟨hu.le, huU.le, le_refl _, huv.le.trans hv⟩).ne'
  have hg : gg l a u v ≠ 0 := (lt_of_lt_of_le one_pos (H.toAdm.gg_ge_one hm)).ne'
  have hb : bb l a u v ≠ 0 := (lt_of_lt_of_le one_pos (H.toAdm.bb_ge_one hm)).ne'
  have h := key_zero H hu huU huv hv
  unfold Loc.mu
  unfold nn at h ⊢
  linear_combination (norm := skip) (1 / (2 * gg l a u v)) * h
  field_simp
  ring

end RSol
end Loc
end ScalarCollapse
