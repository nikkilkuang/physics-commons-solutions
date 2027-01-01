import ScalarCollapse.CauchyGeodesic
import ScalarCollapse.CauchyPart
import ScalarCollapse.CauchyNaked
import Mathlib.Analysis.Calculus.FDeriv.Extend

/-!
# Calculus on a plane through the centre

The functions `∂_v r` and `-∂_u r` fit together to a `C¹` function on a plane through the centre
(see `glue`), because on the centre `∂_v r = -∂_u r`, `∂_u∂_v r = 0` and `∂_v² r = -∂_u² r`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace Glue

variable {F Fu Fv G Gu Gv : ℝ → ℝ → ℝ}

/-- the linear map `(x, y) ↦ a x + b y` -/
def Lin (a b : ℝ) : ℝ × ℝ →L[ℝ] ℝ :=
  a • ContinuousLinearMap.fst ℝ ℝ ℝ + b • ContinuousLinearMap.snd ℝ ℝ ℝ

lemma Lin_apply (a b : ℝ) (q : ℝ × ℝ) : Lin a b q = a * q.1 + b * q.2 := by simp [Lin]

/-- the interior of `E` -/
def Ei : Set (ℝ × ℝ) := {p | 0 < p.1 + p.2 ∧ p.1 < p.2}

lemma isOpen_pos : IsOpen {p : ℝ × ℝ | 0 < p.1 + p.2} :=
  isOpen_lt continuous_const (by fun_prop : Continuous fun p : ℝ × ℝ => p.1 + p.2)

lemma isOpen_Ei : IsOpen Ei := isOpen_pos.inter (isOpen_lt continuous_fst continuous_snd)

lemma Ei_sub_E : Ei ⊆ E := fun _ hp => ⟨hp.1.le, hp.2.le⟩

/-- Continuous partial derivatives on the interior of `E` give the total derivative. -/
lemma hasFDerivAt_of_C1E (h : C1E E F Fu Fv) {p : ℝ × ℝ} (hp : p ∈ Ei) :
    HasFDerivAt (fun p : ℝ × ℝ => F p.1 p.2) (Lin (Fu p.1 p.2) (Fv p.1 p.2)) p := by
  obtain ⟨u, v⟩ := p
  rw [hasFDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  have hO : Ei ∈ 𝓝 ((u, v) : ℝ × ℝ) := isOpen_Ei.mem_nhds hp
  have hQ : E ∈ 𝓝 ((u, v) : ℝ × ℝ) := mem_of_superset hO Ei_sub_E
  have c1 := (h.cont_u.continuousAt hQ).eventually (Metric.closedBall_mem_nhds _ (half_pos hε))
  have c2 := (h.cont_v.continuousAt hQ).eventually (Metric.closedBall_mem_nhds _ (half_pos hε))
  obtain ⟨δ, hδ, hball⟩ := Metric.eventually_nhds_iff_ball.1 ((c1.and c2).and hO)
  have hsq : ∀ x y, x ∈ Metric.ball u δ → y ∈ Metric.ball v δ →
      |Fu x y - Fu u v| ≤ ε / 2 ∧ |Fv x y - Fv u v| ≤ ε / 2 ∧ (x, y) ∈ Ei := by
    intro x y hx hy
    have := hball (x, y) (by rw [← ball_prod_same]; exact ⟨hx, hy⟩)
    exact ⟨this.1.1, this.1.2, this.2⟩
  have hub : u ∈ Metric.ball u δ := Metric.mem_ball_self hδ
  have hvb : v ∈ Metric.ball v δ := Metric.mem_ball_self hδ
  filter_upwards [Metric.ball_mem_nhds ((u, v) : ℝ × ℝ) hδ] with q hq
  obtain ⟨x, y⟩ := q
  rw [← ball_prod_same] at hq
  have hx : x ∈ Metric.ball u δ := hq.1
  have hy : y ∈ Metric.ball v δ := hq.2
  have e1 := (convex_ball u δ).norm_image_sub_le_of_norm_hasDerivWithin_le
    (f := fun t => F t y - Fu u v * t) (f' := fun t => Fu t y - Fu u v) (C := ε / 2)
    (fun t ht => ((h.deriv_u t y (Ei_sub_E (hsq t y ht hy).2.2) (hsq t y ht hy).2.2.1
      (hsq t y ht hy).2.2.2).sub
      (((hasDerivAt_id t).const_mul (Fu u v)).congr_deriv (mul_one _))).hasDerivWithinAt)
    (fun t ht => (hsq t y ht hy).1) hub hx
  have e2 := (convex_ball v δ).norm_image_sub_le_of_norm_hasDerivWithin_le
    (f := fun t => F u t - Fv u v * t) (f' := fun t => Fv u t - Fv u v) (C := ε / 2)
    (fun t ht => ((h.deriv_v u t (Ei_sub_E (hsq u t hub ht).2.2) (hsq u t hub ht).2.2.1
      (hsq u t hub ht).2.2.2).sub
      (((hasDerivAt_id t).const_mul (Fv u v)).congr_deriv (mul_one _))).hasDerivWithinAt)
    (fun t ht => (hsq u t hub ht).2.1) hvb hy
  rw [Lin_apply]
  simp only [Real.norm_eq_abs, Prod.fst_sub, Prod.snd_sub] at e1 e2 ⊢
  have n1 : |x - u| ≤ ‖((x, y) : ℝ × ℝ) - (u, v)‖ := norm_fst_le (((x, y) : ℝ × ℝ) - (u, v))
  have n2 : |y - v| ≤ ‖((x, y) : ℝ × ℝ) - (u, v)‖ := norm_snd_le (((x, y) : ℝ × ℝ) - (u, v))
  calc |F x y - F u v - (Fu u v * (x - u) + Fv u v * (y - v))|
      = |(F x y - Fu u v * x - (F u y - Fu u v * u)) +
          (F u y - Fv u v * y - (F u v - Fv u v * v))| := by congr 1; ring
    _ ≤ ε / 2 * |x - u| + ε / 2 * |y - v| := (abs_add_le _ _).trans (add_le_add e1 e2)
    _ ≤ ε * ‖((x, y) : ℝ × ℝ) - (u, v)‖ := by nlinarith

lemma Ei_convex : Convex ℝ Ei := by
  have h1 : Convex ℝ {p : ℝ × ℝ | 0 < p.1 + p.2} :=
    convex_halfSpace_gt ((LinearMap.fst ℝ ℝ ℝ) + (LinearMap.snd ℝ ℝ ℝ)).isLinear 0
  have h2 : Convex ℝ {p : ℝ × ℝ | p.1 < p.2} := by
    have h := convex_halfSpace_lt (f := fun p : ℝ × ℝ => p.1 - p.2)
      ((LinearMap.fst ℝ ℝ ℝ) - (LinearMap.snd ℝ ℝ ℝ)).isLinear 0
    refine (congrArg (Convex ℝ) ?_).mp h
    ext p; simp
  exact h1.inter h2

lemma isClosed_E : IsClosed E :=
  (isClosed_le continuous_const (by fun_prop : Continuous fun p : ℝ × ℝ => p.1 + p.2)).inter
    (isClosed_le continuous_fst continuous_snd)

lemma closure_Ei : closure Ei = E := by
  refine Subset.antisymm (closure_minimal Ei_sub_E isClosed_E) (fun p hp => ?_)
  have hc : ContinuousWithinAt (fun t : ℝ => ((p.1, p.2 + t) : ℝ × ℝ)) (Ioi 0) 0 :=
    (Continuous.continuousAt (by fun_prop)).continuousWithinAt
  have hcl : (0 : ℝ) ∈ closure (Ioi (0 : ℝ)) := by rw [closure_Ioi]; exact mem_Ici.2 le_rfl
  have := hc.mem_closure hcl (fun t ht => (show (p.1, p.2 + t) ∈ Ei from
    ⟨by have := hp.1; have := mem_Ioi.1 ht; simp only; linarith,
     by have := hp.2; have := mem_Ioi.1 ht; simp only; linarith⟩))
  simpa using this

/-- A function that is `C¹` on `E` up to the boundary has a total derivative within `E`. -/
lemma hasFDerivWithinAt_of_C1E (h : C1E E F Fu Fv) {p : ℝ × ℝ} (hp : p ∈ E) :
    HasFDerivWithinAt (fun p : ℝ × ℝ => F p.1 p.2) (Lin (Fu p.1 p.2) (Fv p.1 p.2)) E p := by
  have hL : ContinuousOn (fun p : ℝ × ℝ => Lin (Fu p.1 p.2) (Fv p.1 p.2)) E :=
    (h.cont_u.smul continuousOn_const).add (h.cont_v.smul continuousOn_const)
  have := hasFDerivWithinAt_closure_of_tendsto_fderiv (f := fun p : ℝ × ℝ => F p.1 p.2) (s := Ei)
    (x := p) (f' := Lin (Fu p.1 p.2) (Fv p.1 p.2))
    (fun q hq => (hasFDerivAt_of_C1E h hq).differentiableAt.differentiableWithinAt) Ei_convex
    isOpen_Ei (fun q hq => by rw [closure_Ei] at hq; exact (h.cont q hq).mono Ei_sub_E)
    (((hL p hp).mono Ei_sub_E).tendsto.congr' (by
      filter_upwards [self_mem_nhdsWithin] with q hq using (hasFDerivAt_of_C1E h hq).fderiv.symm))
  rwa [closure_Ei] at this

/-- `(x, y) ↦ (y, x)` -/
def sw : ℝ × ℝ →L[ℝ] ℝ × ℝ :=
  (ContinuousLinearMap.snd ℝ ℝ ℝ).prod (ContinuousLinearMap.fst ℝ ℝ ℝ)

lemma Lin_sw (a b : ℝ) : (Lin a b).comp sw = Lin b a := by
  ext <;> simp [Lin, sw]

/-- Two `C¹` functions whose values and derivatives match on the centre give a function on a plane
through the centre that is differentiable, also on the centre. -/
theorem hasFDerivAt_glue (hF : C1E E F Fu Fv) (hG : C1E E G Gu Gv)
    (h1 : ∀ c, 0 < c → F c c = G c c) (h2 : ∀ c, 0 < c → Fu c c = Gv c c)
    (h3 : ∀ c, 0 < c → Fv c c = Gu c c) {p q : ℝ} (h0 : 0 < p + q) :
    HasFDerivAt (fun x : ℝ × ℝ => glue F G x.1 x.2) (Lin (glue Fu Gv p q) (glue Fv Gu p q))
      (p, q) := by
  have hsw : HasFDerivAt (fun x : ℝ × ℝ => ((x.2, x.1) : ℝ × ℝ)) sw (p, q) :=
    hasFDerivAt_snd.prodMk hasFDerivAt_fst
  rcases lt_trichotomy p q with h | h | h
  · have e1 : (fun x : ℝ × ℝ => glue F G x.1 x.2) =ᶠ[𝓝 (p, q)] fun x => F x.1 x.2 := by
      filter_upwards [(isOpen_lt continuous_fst continuous_snd).mem_nhds
        (show ((p, q) : ℝ × ℝ) ∈ {x : ℝ × ℝ | x.1 < x.2} from h)] with x hx
      exact ite_eq_left (le_of_lt hx)
    have e2 : glue Fu Gv p q = Fu p q := ite_eq_left h.le
    have e3 : glue Fv Gu p q = Fv p q := ite_eq_left h.le
    rw [e2, e3]
    exact (hasFDerivAt_of_C1E hF ⟨h0, h⟩).congr_of_eventuallyEq e1
  · subst h
    have hp : 0 < p := by linarith
    have e2 : glue Fu Gv p p = Fu p p := ite_eq_left le_rfl
    have e3 : glue Fv Gu p p = Fv p p := ite_eq_left le_rfl
    rw [e2, e3]
    have hE : ((p, p) : ℝ × ℝ) ∈ E := ⟨h0.le, le_rfl⟩
    have hpos : {x : ℝ × ℝ | 0 < x.1 + x.2} ∈ 𝓝 ((p, p) : ℝ × ℝ) :=
      isOpen_pos.mem_nhds h0
    have d1 : HasFDerivWithinAt (fun x : ℝ × ℝ => glue F G x.1 x.2) (Lin (Fu p p) (Fv p p))
        {x | x.1 ≤ x.2} (p, p) := by
      have := (hasFDerivWithinAt_of_C1E hF hE).mono_of_mem_nhdsWithin
        (s := {x : ℝ × ℝ | x.1 ≤ x.2}) (by
          filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds hpos] with x hx hx'
          exact ⟨le_of_lt hx', hx⟩)
      exact this.congr (fun x hx => ite_eq_left hx) (ite_eq_left le_rfl)
    have d2 : HasFDerivWithinAt (fun x : ℝ × ℝ => glue F G x.1 x.2) (Lin (Fu p p) (Fv p p))
        {x | x.2 ≤ x.1} (p, p) := by
      have h4 : HasFDerivWithinAt ((fun x : ℝ × ℝ => G x.1 x.2) ∘
          fun x : ℝ × ℝ => ((x.2, x.1) : ℝ × ℝ)) ((Lin (Gu p p) (Gv p p)).comp sw)
          {x : ℝ × ℝ | x.2 ≤ x.1 ∧ 0 < x.1 + x.2} (p, p) :=
        HasFDerivWithinAt.comp (t := E) (p, p) (hasFDerivWithinAt_of_C1E hG hE)
          hsw.hasFDerivWithinAt
          (fun x hx => ⟨by show 0 ≤ x.2 + x.1; linarith [hx.2], hx.1⟩)
      rw [Lin_sw, ← h2 p hp, ← h3 p hp] at h4
      have h5 : ∀ x ∈ {x : ℝ × ℝ | x.2 ≤ x.1 ∧ 0 < x.1 + x.2},
          glue F G x.1 x.2 = ((fun x : ℝ × ℝ => G x.1 x.2) ∘
            fun x : ℝ × ℝ => ((x.2, x.1) : ℝ × ℝ)) x := by
        rintro ⟨x, y⟩ ⟨k1, k2⟩
        simp only at k1 k2
        show glue F G x y = G y x
        unfold glue
        split_ifs with k3
        · have k4 : x = y := le_antisymm k3 k1
          subst k4
          exact h1 x (by linarith)
        · rfl
      refine (h4.congr h5 (h5 _ ⟨le_rfl, h0⟩)).mono_of_mem_nhdsWithin ?_
      filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds hpos] with x hx hx'
      exact ⟨hx, hx'⟩
    have d3 := d1.union d2
    have hu : {x : ℝ × ℝ | x.1 ≤ x.2} ∪ {x : ℝ × ℝ | x.2 ≤ x.1} = univ := by
      ext x
      simpa using le_total x.1 x.2
    rw [hu, hasFDerivWithinAt_univ] at d3
    exact d3
  · have e1 : (fun x : ℝ × ℝ => glue F G x.1 x.2) =ᶠ[𝓝 (p, q)] ((fun x : ℝ × ℝ => G x.1 x.2) ∘
        fun x : ℝ × ℝ => ((x.2, x.1) : ℝ × ℝ)) := by
      filter_upwards [(isOpen_lt continuous_snd continuous_fst).mem_nhds
        (show ((p, q) : ℝ × ℝ) ∈ {x : ℝ × ℝ | x.2 < x.1} from h)] with x hx
      exact ite_eq_right (not_le.2 hx)
    have e2 : glue Fu Gv p q = Gv q p := ite_eq_right (not_le.2 h)
    have e3 : glue Fv Gu p q = Gu q p := ite_eq_right (not_le.2 h)
    have h4 : HasFDerivAt ((fun x : ℝ × ℝ => G x.1 x.2) ∘
        fun x : ℝ × ℝ => ((x.2, x.1) : ℝ × ℝ)) ((Lin (Gu q p) (Gv q p)).comp sw) (p, q) :=
      HasFDerivAt.comp (p, q) (hasFDerivAt_of_C1E hG (p := (q, p))
        ⟨by show 0 < q + p; linarith, h⟩) hsw
    rw [Lin_sw] at h4
    rw [e2, e3]
    exact h4.congr_of_eventuallyEq e1

/-- The chain rule along a curve in a plane through the centre. -/
theorem glue_along (hF : C1E E F Fu Fv) (hG : C1E E G Gu Gv)
    (h1 : ∀ c, 0 < c → F c c = G c c) (h2 : ∀ c, 0 < c → Fu c c = Gv c c)
    (h3 : ∀ c, 0 < c → Fv c c = Gu c c) {p q : ℝ → ℝ} {p' q' s : ℝ} (hp : HasDerivAt p p' s)
    (hq : HasDerivAt q q' s) (h0 : 0 < p s + q s) :
    HasDerivAt (fun t => glue F G (p t) (q t))
      (glue Fu Gv (p s) (q s) * p' + glue Fv Gu (p s) (q s) * q') s := by
  have h := (hasFDerivAt_glue hF hG h1 h2 h3 h0).comp_hasDerivAt s (hp.prodMk hq)
  rw [Lin_apply] at h
  exact h

/-! ### The centre -/

/-- If `F = 0` on the centre, then `∂_u F + ∂_v F = 0` there. -/
lemma centre_sum (h : C1E E F Fu Fv) (h0 : ∀ c, 0 < c → F c c = 0) {c : ℝ} (hc : 0 < c) :
    Fu c c + Fv c c = 0 := by
  have hE : ((c, c) : ℝ × ℝ) ∈ E := ⟨by show 0 ≤ c + c; linarith, le_rfl⟩
  have h1 : HasDerivWithinAt ((fun p : ℝ × ℝ => F p.1 p.2) ∘ fun t : ℝ => ((t, t) : ℝ × ℝ))
      (Lin (Fu c c) (Fv c c) (1, 1)) (Ioi 0) c :=
    HasFDerivWithinAt.comp_hasDerivWithinAt (t := E) c (hasFDerivWithinAt_of_C1E h hE)
      ((hasDerivAt_id c).prodMk (hasDerivAt_id c)).hasDerivWithinAt
      (fun t ht => ⟨by have := mem_Ioi.1 ht; show 0 ≤ t + t; linarith, le_rfl⟩)
  have h2 := h1.hasDerivAt (Ioi_mem_nhds hc)
  have h3 : HasDerivAt ((fun p : ℝ × ℝ => F p.1 p.2) ∘ fun t : ℝ => ((t, t) : ℝ × ℝ)) 0 c := by
    refine (hasDerivAt_const c (0 : ℝ)).congr_of_eventuallyEq ?_
    filter_upwards [Ioi_mem_nhds hc] with t ht
    exact h0 t ht
  have h4 := h2.unique h3
  rw [Lin_apply] at h4
  simpa using h4

/-- The derivative from the right along the outgoing cone that starts at a point of the centre. -/
lemma hasDerivWithinAt_cone (h : C1E E F Fu Fv) {c : ℝ} (hc : 0 < c) :
    HasDerivWithinAt (fun y => F c y) (Fv c c) (Ioi c) c := by
  have hE : ((c, c) : ℝ × ℝ) ∈ E := ⟨by show 0 ≤ c + c; linarith, le_rfl⟩
  have h1 : HasDerivWithinAt ((fun p : ℝ × ℝ => F p.1 p.2) ∘ fun t : ℝ => ((c, t) : ℝ × ℝ))
      (Lin (Fu c c) (Fv c c) (0, 1)) (Ioi c) c :=
    HasFDerivWithinAt.comp_hasDerivWithinAt (t := E) c (hasFDerivWithinAt_of_C1E h hE)
      ((hasDerivAt_const c c).prodMk (hasDerivAt_id c)).hasDerivWithinAt
      (fun t ht => ⟨by have := mem_Ioi.1 ht; show 0 ≤ c + t; linarith, le_of_lt ht⟩)
  rw [Lin_apply] at h1
  exact h1.congr_deriv (by simp)

/-- If `F = R X` with `R = 0` on the centre and `X` continuous, then `∂_v F = ∂_v R · X` there. -/
lemma centre_mul {R Ru Rv X : ℝ → ℝ → ℝ} (hF : C1E E F Fu Fv) (hR : C1E E R Ru Rv)
    (hX : ContinuousOn (fun p : ℝ × ℝ => X p.1 p.2) E)
    (h : ∀ u v, (u, v) ∈ E → F u v = R u v * X u v) {c : ℝ} (hc : 0 < c) (hR0 : R c c = 0) :
    Fv c c = Rv c c * X c c := by
  have hE : ∀ y, c ≤ y → ((c, y) : ℝ × ℝ) ∈ E := fun y hy => ⟨by show 0 ≤ c + y; linarith, hy⟩
  have d2 := hasDerivWithinAt_cone hR hc
  have hX' : Tendsto (fun y => X c y) (𝓝[>] c) (𝓝 (X c c)) := by
    have h1 : ContinuousWithinAt (fun y => X c y) (Ioi c) c :=
      ContinuousWithinAt.comp (g := fun p : ℝ × ℝ => X p.1 p.2)
        (f := fun y : ℝ => ((c, y) : ℝ × ℝ)) (hX (c, c) (hE c le_rfl))
        (continuous_const.prodMk continuous_id).continuousWithinAt (fun y hy => hE y (le_of_lt hy))
    exact h1
  have d3 : HasDerivWithinAt (fun y => R c y * X c y) (Rv c c * X c c) (Ioi c) c := by
    rw [hasDerivWithinAt_iff_tendsto_slope' (by simp)] at d2 ⊢
    refine (d2.mul hX').congr (fun y => ?_)
    rw [slope_def_field, slope_def_field, hR0]
    ring
  exact (uniqueDiffWithinAt_Ioi c).eq_deriv _ (hasDerivWithinAt_cone hF hc)
    (d3.congr (fun y hy => h c y (hE y (le_of_lt hy))) (h c c (hE c le_rfl)))

lemma c1e_const_mul {D : Set (ℝ × ℝ)} (k : ℝ) (hF : C1E D F Fu Fv) :
    C1E D (fun u v => k * F u v) (fun u v => k * Fu u v) (fun u v => k * Fv u v) where
  cont := continuousOn_const.mul hF.cont
  cont_u := continuousOn_const.mul hF.cont_u
  cont_v := continuousOn_const.mul hF.cont_v
  deriv_u := fun u v h h0 huv => (hF.deriv_u u v h h0 huv).const_mul k
  deriv_v := fun u v h h0 huv => (hF.deriv_v u v h h0 huv).const_mul k

end Glue

namespace CauchyDev

open Glue

variable (S : CauchyDev)

/-- `∂_u∂_v r = 0` on the centre -/
theorem ruv_centre (hD : S.D = E) {c : ℝ} (hc : 0 < c) : S.ruv c c = 0 := by
  have hE : ((c, c) : ℝ × ℝ) ∈ S.D := by rw [hD]; exact ⟨by show 0 ≤ c + c; linarith, le_rfl⟩
  have h1 : C1E E _ _ _ := hD ▸ CauchyPart.c1e_add (CauchyPart.c1e_mul S.lam_C1 S.nu_C1)
    (c1e_const_mul (1 / 4) S.Om_C1)
  have h2 : C1E E S.r S.nu S.lam := hD ▸ S.r_C1
  have h3 := centre_mul (X := fun u v => -S.ruv u v) h1 h2 (hD ▸ S.lam_C1.cont_u.neg)
    (fun u v h => by
      have := S.eq_uv u v (by rw [hD]; exact h)
      linarith) hc (S.r_centre c hE)
  have e1 := S.eq_uv c c hE
  have e2 := S.eq_vv c c hE
  rw [S.r_centre c hE] at e1 e2
  have hO := S.Om_pos c c hE
  have hl : S.lam c c ≠ 0 := by
    intro h
    rw [h] at e1
    linarith
  have h4 : S.Om c c * (S.lamv c c * S.nu c c + S.Omv c c / 4) = 0 := by
    linear_combination S.nu c c * e2 + S.Omv c c * e1
  have h5 : S.lamv c c * S.nu c c + S.Omv c c / 4 = 0 := by
    rcases mul_eq_zero.1 h4 with h | h
    · exact absurd h hO.ne'
    · exact h
  have h6 : S.lam c c * S.ruv c c = 0 := by linarith
  rcases mul_eq_zero.1 h6 with h | h
  · exact absurd h hl
  · exact h

/-- `∂_v² r = -∂_u² r` on the centre -/
theorem lamv_centre (hD : S.D = E) {c : ℝ} (hc : 0 < c) : S.lamv c c = -S.nuu c c := by
  have h1 : C1E E _ _ _ := hD ▸ CauchyPart.c1e_add S.lam_C1 S.nu_C1
  have h2 := centre_sum h1 (fun c hc => by
    have := NakedAux.lam_centre S hc (by rw [hD]; exact ⟨by show 0 ≤ c + c; linarith, le_rfl⟩)
    linarith) hc
  have h3 := S.ruv_centre hD hc
  linarith

end CauchyDev

end ScalarCollapse
