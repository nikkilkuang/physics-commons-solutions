import ScalarCollapse.Cone
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral

/-!
# Integrals over cones as functions of `(u,v)`

If `∂_u F + ∂_v G = H` and `F = G = 0` on the centre, then
`∂_u ∫_u^v F(u,y) dy = -G(u,v) + ∫_u^v H(u,y) dy`. This replaces Stokes' theorem.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

/-- The integral of `F` over the part `[u,v]` of the cone `C_u`. -/
def coneInt (F : ℝ → ℝ → ℝ) (u v : ℝ) : ℝ := ∫ y in u..v, F u y

namespace Potential

/-- Extension of a function on `Q` to the whole plane: `F (min x y) y`, cut off at `1`. -/
def extQ (F : ℝ → ℝ → ℝ) (x y : ℝ) : ℝ := F (max 1 (min x y)) (max 1 y)

lemma extQ_cont {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) :
    Continuous (fun p : ℝ × ℝ => extQ F p.1 p.2) :=
  hF.comp_continuous (f := fun p : ℝ × ℝ => ((max 1 (min p.1 p.2), max 1 p.2) : ℝ × ℝ))
    (by fun_prop) (fun _ => ⟨le_max_left _ _, max_le_max le_rfl (min_le_right _ _)⟩)

lemma extQ_eq {F : ℝ → ℝ → ℝ} {x y : ℝ} (hx : 1 ≤ x) (hxy : x ≤ y) : extQ F x y = F x y := by
  unfold extQ
  rw [min_eq_left hxy, max_eq_right hx, max_eq_right (hx.trans hxy)]

lemma extQ_eq' {F : ℝ → ℝ → ℝ} {x y : ℝ} (hy : 1 ≤ y) (hxy : y ≤ x) : extQ F x y = F y y := by
  unfold extQ
  rw [min_eq_right hxy, max_eq_right hy]

lemma extQ_int {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) (x a b : ℝ) :
    IntervalIntegrable (fun y => extQ F x y) volume a b :=
  ((extQ_cont hF).comp (continuous_const.prodMk continuous_id :
    Continuous fun y : ℝ => ((x, y) : ℝ × ℝ))).intervalIntegrable a b

/-- Functions that are continuous on `Q` are integrable along the cones. -/
lemma cone_int {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) {u a b : ℝ}
    (hu : 1 ≤ u) (ha : u ≤ a) (hb : u ≤ b) : IntervalIntegrable (fun y => F u y) volume a b := by
  have hs : uIcc a b ⊆ Ici u := fun _ hy => (le_min ha hb).trans hy.1
  exact ((contOn_v hF hu).mono hs).intervalIntegrable

/-- The integral over a cone as an integral with fixed limits. -/
lemma coneInt_eq {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q)
    (F0 : ∀ u, 1 ≤ u → F u u = 0) {x v : ℝ} (hx : 1 ≤ x) (hxv : x ≤ v) :
    coneInt F x v = ∫ y in (1:ℝ)..v, extQ F x y := by
  rw [← intervalIntegral.integral_add_adjacent_intervals (extQ_int hF x 1 x) (extQ_int hF x x v)]
  have h1 : ∫ y in (1:ℝ)..x, extQ F x y = 0 := by
    have : ∫ y in (1:ℝ)..x, extQ F x y = ∫ y in (1:ℝ)..x, (0:ℝ) := by
      refine intervalIntegral.integral_congr (fun y hy => ?_)
      rw [uIcc_of_le hx] at hy
      rw [extQ_eq' hy.1 hy.2, F0 y hy.1]
    rw [this, intervalIntegral.integral_zero]
  have h2 : ∫ y in x..v, extQ F x y = ∫ y in x..v, F x y := by
    refine intervalIntegral.integral_congr (fun y hy => ?_)
    rw [uIcc_of_le hxv] at hy
    exact extQ_eq hx hy.1
  rw [h1, h2, zero_add]
  rfl

/-- A continuous function on `Q` is bounded on the triangle `1 ≤ x ≤ y ≤ v`. -/
lemma bdd_triangle {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) (v : ℝ) :
    ∃ C, 0 ≤ C ∧ ∀ x y, 1 ≤ x → x ≤ y → y ≤ v → |F x y| ≤ C := by
  have hK : IsCompact (Icc (1:ℝ) v ×ˢ Icc (1:ℝ) v) := isCompact_Icc.prod isCompact_Icc
  obtain ⟨C, hC⟩ := hK.exists_bound_of_continuousOn (extQ_cont hF).continuousOn
  refine ⟨max C 0, le_max_right _ _, fun x y hx hxy hy => ?_⟩
  have h := hC (x, y) ⟨⟨hx, hxy.trans hy⟩, ⟨hx.trans hxy, hy⟩⟩
  change ‖extQ F x y‖ ≤ C at h
  rw [extQ_eq hx hxy, Real.norm_eq_abs] at h
  exact h.trans (le_max_left _ _)

end Potential

open Potential in
lemma coneInt_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) {u v : ℝ}
    (hu : 1 ≤ u) (huv : u < v) : HasDerivAt (fun y => coneInt F u y) (F u v) v := by
  have hc : ContinuousOn (fun y => F u y) (Ioi u) := (contOn_v hF hu).mono Ioi_subset_Ici_self
  exact intervalIntegral.integral_hasDerivAt_right (cone_int hF hu le_rfl huv.le)
    (hc.stronglyMeasurableAtFilter isOpen_Ioi v huv) (hc.continuousAt (Ioi_mem_nhds huv))

open Potential in
lemma coneInt_contOn {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) :
    ContinuousOn (fun p : ℝ × ℝ => coneInt F p.1 p.2) Q := by
  have hE := extQ_cont hF
  have hE2 : Continuous (Function.uncurry (fun (p : ℝ × ℝ) (y : ℝ) => extQ F p.1 y)) :=
    hE.comp (by fun_prop : Continuous fun q : (ℝ × ℝ) × ℝ => ((q.1.1, q.2) : ℝ × ℝ))
  have h1 : Continuous (fun p : ℝ × ℝ => ∫ y in (1:ℝ)..p.2, extQ F p.1 y) :=
    intervalIntegral.continuous_parametric_intervalIntegral_of_continuous hE2 continuous_snd
  have h2 : Continuous (fun p : ℝ × ℝ => ∫ y in (1:ℝ)..p.1, extQ F p.1 y) :=
    intervalIntegral.continuous_parametric_intervalIntegral_of_continuous hE2 continuous_fst
  refine (h1.sub h2).continuousOn.congr (fun p hp => ?_)
  change coneInt F p.1 p.2 = (∫ y in (1:ℝ)..p.2, extQ F p.1 y) - ∫ y in (1:ℝ)..p.1, extQ F p.1 y
  rw [intervalIntegral.integral_interval_sub_left (extQ_int hF _ _ _) (extQ_int hF _ _ _)]
  refine intervalIntegral.integral_congr (fun y hy => ?_)
  rw [uIcc_of_le hp.2] at hy
  exact (extQ_eq hp.1 hy.1).symm

namespace Potential

/-- `x ↦ F x y` is Lipschitz on `[1,y]`. -/
lemma lip_aux {F Fu : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q)
    (dF : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => F x v) (Fu u v) u) {C v : ℝ}
    (hC : ∀ x y, 1 ≤ x → x ≤ y → y ≤ v → |Fu x y| ≤ C) {a b y : ℝ} (ha : 1 ≤ a) (hab : a ≤ b)
    (hb : b ≤ y) (hy : y ≤ v) : |F b y - F a y| ≤ C * (b - a) := by
  have h := abs_sub_le_of_deriv_le (F := fun x => F x y) (F' := fun x => Fu x y)
    (G := fun x => C * x) (G' := fun _ => C) hab
    ((contOn_u hF y).mono (Icc_subset_Icc ha hb)) (by fun_prop)
    (fun x hx => dF x y (ha.trans_lt hx.1) (hx.2.trans_le hb))
    (fun x _ => by simpa using (hasDerivAt_id x).const_mul C)
    (fun x hx => hC x y (ha.trans hx.1.le) (hx.2.le.trans hb) hy)
  linarith

/-- The extended function is Lipschitz in the first variable. -/
lemma extQ_lip {F Fu : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q)
    (dF : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => F x v) (Fu u v) u) {C v : ℝ} (hC0 : 0 ≤ C)
    (hC : ∀ x y, 1 ≤ x → x ≤ y → y ≤ v → |Fu x y| ≤ C) {y : ℝ} (hy1 : 1 ≤ y) (hy : y ≤ v) :
    LipschitzOnWith (Real.nnabs C) (fun x => extQ F x y) (Icc 1 v) := by
  have key : ∀ a b, 1 ≤ a → a ≤ b → |extQ F b y - extQ F a y| ≤ C * (b - a) := by
    intro a b ha hab
    have h1 : extQ F b y = F (min b y) y := by
      unfold extQ
      rw [max_eq_right hy1, max_eq_right (le_min (ha.trans hab) hy1)]
    have h2 : extQ F a y = F (min a y) y := by
      unfold extQ
      rw [max_eq_right hy1, max_eq_right (le_min ha hy1)]
    rw [h1, h2]
    have h3 : min a y ≤ min b y := min_le_min_right y hab
    refine (lip_aux hF dF hC (le_min ha hy1) h3 (min_le_right _ _) hy).trans ?_
    refine mul_le_mul_of_nonneg_left ?_ hC0
    have h4 := abs_min_sub_min_le_max b y a y
    rw [sub_self, abs_zero, max_eq_left (abs_nonneg _), abs_of_nonneg (sub_nonneg.2 h3),
      abs_of_nonneg (sub_nonneg.2 hab)] at h4
    exact h4
  refine LipschitzOnWith.of_dist_le_mul (fun a ha b hb => ?_)
  rw [Real.dist_eq, Real.dist_eq, Real.coe_nnabs, abs_of_nonneg hC0]
  rcases le_total a b with h | h
  · rw [abs_sub_comm, abs_sub_comm a b, abs_of_nonneg (sub_nonneg.2 h)]
    exact key a b ha.1 h
  · rw [abs_of_nonneg (sub_nonneg.2 h)]
    exact key b a hb.1 h

/-- Differentiation under the integral sign, for functions that vanish on the centre. -/
lemma coneInt_u_aux {F Fu : ℝ → ℝ → ℝ}
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q)
    (hFu : ContinuousOn (fun p : ℝ × ℝ => Fu p.1 p.2) Q)
    (dF : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => F x v) (Fu u v) u)
    (F0 : ∀ u, 1 ≤ u → F u u = 0) {u v : ℝ} (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => coneInt F x v) (∫ y in u..v, Fu u y) u := by
  obtain ⟨C, hC0, hC⟩ := bdd_triangle hFu v
  have hline : ∀ x : ℝ, Continuous fun y : ℝ => ((x, y) : ℝ × ℝ) := fun x =>
    continuous_const.prodMk continuous_id
  have key := intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_lip (μ := volume)
    (F := fun x y => extQ F x y) (F' := (Ioi u).indicator (fun y => extQ Fu u y)) (x₀ := u)
    (s := Icc 1 v) (bound := fun _ => C) (a := 1) (b := v) (Icc_mem_nhds hu huv)
    (Eventually.of_forall fun x => ((extQ_cont hF).comp (hline x)).aestronglyMeasurable)
    (extQ_int hF u 1 v)
    (((extQ_cont hFu).comp (hline u)).aestronglyMeasurable.indicator measurableSet_Ioi)
    (Eventually.of_forall fun y hy => by
      rw [uIoc_of_le (hu.trans huv).le] at hy
      exact extQ_lip hF dF hC0 hC hy.1.le hy.2)
    intervalIntegrable_const
    (by
      filter_upwards [compl_mem_ae_iff.2 (measure_singleton (μ := volume) u)] with y hy hyI
      rw [uIoc_of_le (hu.trans huv).le] at hyI
      rcases lt_or_gt_of_ne (show y ≠ u from hy) with h | h
      · rw [indicator_of_notMem (show y ∉ Ioi u from not_lt.2 h.le)]
        refine (hasDerivAt_const u (F y y)).congr_of_eventuallyEq ?_
        filter_upwards [Ioi_mem_nhds h] with x hx
        exact extQ_eq' hyI.1.le (le_of_lt hx)
      · rw [indicator_of_mem (show y ∈ Ioi u from h), extQ_eq hu.le h.le]
        refine (dF u y hu h).congr_of_eventuallyEq ?_
        filter_upwards [Ioo_mem_nhds hu h] with x hx
        exact extQ_eq hx.1.le hx.2.le)
  obtain ⟨hI, hD⟩ := key
  have e1 : ∫ y in (1:ℝ)..v, (Ioi u).indicator (fun y => extQ Fu u y) y = ∫ y in u..v, Fu u y := by
    have s1 : uIcc 1 u ⊆ uIcc 1 v := by
      rw [uIcc_of_le hu.le, uIcc_of_le (hu.trans huv).le]
      exact Icc_subset_Icc_right huv.le
    have s2 : uIcc u v ⊆ uIcc 1 v := by
      rw [uIcc_of_le huv.le, uIcc_of_le (hu.trans huv).le]
      exact Icc_subset_Icc_left hu.le
    rw [← intervalIntegral.integral_add_adjacent_intervals (hI.mono_set s1) (hI.mono_set s2)]
    have h1 : ∫ y in (1:ℝ)..u, (Ioi u).indicator (fun y => extQ Fu u y) y = 0 := by
      refine intervalIntegral.integral_zero_ae (Eventually.of_forall fun y hy => ?_)
      rw [uIoc_of_le hu.le] at hy
      exact indicator_of_notMem (show y ∉ Ioi u from not_lt.2 hy.2) _
    have h2 : ∫ y in u..v, (Ioi u).indicator (fun y => extQ Fu u y) y = ∫ y in u..v, Fu u y := by
      refine intervalIntegral.integral_congr_ae (Eventually.of_forall fun y hy => ?_)
      rw [uIoc_of_le huv.le] at hy
      rw [indicator_of_mem (show y ∈ Ioi u from hy.1), extQ_eq hu.le hy.1.le]
    rw [h1, h2, zero_add]
  rw [← e1]
  refine hD.congr_of_eventuallyEq ?_
  filter_upwards [Ioo_mem_nhds hu huv] with x hx
  exact coneInt_eq hF F0 hx.1.le hx.2.le

end Potential

open Potential in
lemma coneInt_u {F Fu G Gv : ℝ → ℝ → ℝ}
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q)
    (hFu : ContinuousOn (fun p : ℝ × ℝ => Fu p.1 p.2) Q)
    (hG : ContinuousOn (fun p : ℝ × ℝ => G p.1 p.2) Q)
    (hGv : ContinuousOn (fun p : ℝ × ℝ => Gv p.1 p.2) Q)
    (dF : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => F x v) (Fu u v) u)
    (dG : ∀ u v, 1 < u → u < v → HasDerivAt (fun y => G u y) (Gv u v) v)
    (F0 : ∀ u, 1 ≤ u → F u u = 0) (G0 : ∀ u, 1 ≤ u → G u u = 0)
    {u v : ℝ} (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => coneInt F x v)
      (-G u v + ∫ y in u..v, (Fu u y + Gv u y)) u := by
  refine (coneInt_u_aux hF hFu dF F0 hu huv).congr_deriv ?_
  have h1 : ∫ y in u..v, Gv u y = G u v - G u u :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le huv.le
      ((contOn_v hG hu.le).mono Icc_subset_Ici_self) (fun y hy => dG u y hu hy.1)
      (cone_int hGv hu.le le_rfl huv.le)
  rw [intervalIntegral.integral_add (cone_int hFu hu.le le_rfl huv.le)
    (cone_int hGv hu.le le_rfl huv.le), h1, G0 u hu.le]
  ring

namespace Potential

variable (S : Sol) {u v : ℝ}

/-- `2m ≤ ε r` on a cone segment on which `θ² ≤ ε`. -/
lemma two_m_le (hu : 1 ≤ u) (huv : u ≤ v) {ε : ℝ} (h : ∀ y ∈ Ioo u v, S.th u y ^ 2 ≤ ε) :
    2 * S.m u v ≤ ε * S.r u v := by
  have h1 := le_of_deriv_nonneg (F := fun y => ε * S.r u y - 2 * S.m u y)
    (F' := fun y => ε * S.lam u y - 2 * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2))
    huv
    (((continuousOn_const.mul (contOn_v S.cont_r hu)).sub
      (continuousOn_const.mul (contOn_v S.cont_m hu))).mono Icc_subset_Ici_self)
    (fun y hy => ((S.r_v u y hu hy.1).const_mul ε).sub ((S.m_v u y hu hy.1).const_mul 2))
    (fun y hy => by
      have a1 := S.lam_pos u y hu hy.1.le
      have a2 : S.f u y ≤ 1 := S.f_le_one hu hy.1
      have a3 := h y hy
      have a4 : S.f u y * S.th u y ^ 2 ≤ 1 * S.th u y ^ 2 :=
        mul_le_mul_of_nonneg_right a2 (sq_nonneg _)
      have a5 : 0 ≤ S.lam u y * (ε - S.f u y * S.th u y ^ 2) :=
        mul_nonneg a1.le (by linarith)
      change 0 ≤ ε * S.lam u y - 2 * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2)
      linarith)
  have h2 := S.r_diag u hu
  have h3 := S.m_diag u hu
  simp only [h2, h3] at h1
  linarith

/-- `μ` is continuous up to the centre. -/
lemma mu_contOn : ContinuousOn (fun p : ℝ × ℝ => S.mu p.1 p.2) Q := by
  rintro ⟨u, v⟩ ⟨hu, huv⟩
  change 1 ≤ u at hu
  change u ≤ v at huv
  rcases huv.eq_or_lt with h | h
  · subst h
    rw [Metric.continuousWithinAt_iff]
    intro ε hε
    have hth := (S.cont_th.pow 2) (u, u) ⟨hu, le_rfl⟩
    rw [Metric.continuousWithinAt_iff] at hth
    obtain ⟨δ, hδ, h1⟩ := hth (ε / 2) (by linarith)
    refine ⟨δ, hδ, ?_⟩
    rintro ⟨x, y⟩ ⟨hx, hxy⟩ hd
    change 1 ≤ x at hx
    change x ≤ y at hxy
    have h0 : S.mu u u = 0 := by
      unfold Sol.mu
      rw [S.m_diag u hu]
      simp
    change dist (S.mu x y) (S.mu u u) < ε
    rw [h0, Real.dist_eq, sub_zero, abs_of_nonneg (S.mu_nonneg hx hxy)]
    rcases hxy.eq_or_lt with h' | h'
    · rw [← h']
      unfold Sol.mu
      rw [S.m_diag x hx]
      simpa using hε
    · have hr := S.r_pos hx h'
      rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt] at hd
      simp only at hd
      have h2 := two_m_le S hx hxy (ε := ε / 2) (fun t ht => by
        have h3 : dist (S.th x t ^ 2) (S.th u u ^ 2) < ε / 2 := h1 (x := (x, t)) ⟨hx, ht.1.le⟩ (by
          rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt]
          simp only
          exact ⟨hd.1, by linarith [ht.1, hd.1.1], by linarith [ht.2, hd.2.2]⟩)
        rw [S.th_diag u hu, Real.dist_eq] at h3
        have h4 := (abs_lt.1 h3).2
        linarith)
      have h5 : S.mu x y ≤ ε / 2 := by
        unfold Sol.mu
        rwa [div_le_iff₀ hr]
      linarith
  · exact ((continuousOn_const.mul S.cont_m) (u, v) ⟨hu, huv⟩).div (S.cont_r (u, v) ⟨hu, huv⟩)
      (S.r_pos hu h).ne'

lemma mu_diag (hu : 1 ≤ u) : S.mu u u = 0 := by
  unfold Sol.mu
  rw [S.m_diag u hu]
  simp

lemma f_contOn : ContinuousOn (fun p : ℝ × ℝ => S.f p.1 p.2) Q :=
  continuousOn_const.sub (mu_contOn S)

lemma f_pos_Q (hu : 1 ≤ u) (huv : u ≤ v) : 0 < S.f u v := by
  rcases huv.eq_or_lt with h | h
  · rw [← h, S.f_eq, mu_diag S hu]
    norm_num
  · exact S.f_pos' hu h

/-- `r q = μ/f`, also on the centre. -/
lemma rq_eq (hu : 1 ≤ u) (huv : u ≤ v) : S.r u v * S.q u v = S.mu u v / S.f u v := by
  rcases huv.eq_or_lt with h | h
  · rw [← h, mu_diag S hu, S.r_diag u hu]
    simp
  · have h1 := (S.r_pos hu h).ne'
    have h2 := (S.f_pos' hu h).ne'
    rw [S.q_eq]
    field_simp

/-- `r q` is continuous up to the centre. -/
lemma rq_contOn : ContinuousOn (fun p : ℝ × ℝ => S.r p.1 p.2 * S.q p.1 p.2) Q :=
  ((mu_contOn S).div (f_contOn S) (fun _ hp => (f_pos_Q S hp.1 hp.2).ne')).congr
    (fun _ hp => rq_eq S hp.1 hp.2)

end Potential

namespace Sol

variable (S : Sol) {u v : ℝ}

/-- The potential of the closed form (E7): `Ψ(u,v) = ∫_u^v r λ θ dy`. -/
def Psi (u v : ℝ) : ℝ := coneInt (fun x y => S.r x y * S.lam x y * S.th x y) u v

lemma Psi_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.Psi u y) (S.r u v * S.lam u v * S.th u v) v :=
  coneInt_v (F := fun x y => S.r x y * S.lam x y * S.th x y)
    ((S.cont_r.mul S.cont_lam).mul S.cont_th) hu huv

lemma Psi_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.Psi x v) (-(S.r u v * S.nu u v * S.ze u v)) u := by
  have h := coneInt_u (F := fun x y => S.r x y * S.lam x y * S.th x y)
    (Fu := fun x y => S.lam x y * S.nu x y * (S.th x y - S.ze x y))
    (G := fun x y => S.r x y * S.nu x y * S.ze x y)
    (Gv := fun x y => S.lam x y * S.nu x y * (S.ze x y - S.th x y))
    ((S.cont_r.mul S.cont_lam).mul S.cont_th)
    ((S.cont_lam.mul S.cont_nu).mul (S.cont_th.sub S.cont_ze))
    ((S.cont_r.mul S.cont_nu).mul S.cont_ze)
    ((S.cont_lam.mul S.cont_nu).mul (S.cont_ze.sub S.cont_th))
    (fun x y hx hxy => by
      have hr := (S.r_pos hx.le hxy).ne'
      have h1 := (S.r_u x y hx hxy).mul (S.lamth_u hx hxy)
      refine (h1.congr_deriv ?_).congr_of_eventuallyEq (Eventually.of_forall fun z => ?_)
      · field_simp
        ring
      · simp only [Pi.mul_apply]
        ring)
    (fun x y hx hxy => by
      have hr := (S.r_pos hx.le hxy).ne'
      have h1 := (S.r_v x y hx.le hxy).mul (S.nuze_v hx.le hxy)
      refine (h1.congr_deriv ?_).congr_of_eventuallyEq (Eventually.of_forall fun z => ?_)
      · field_simp
        ring
      · simp only [Pi.mul_apply]
        ring)
    (fun x hx => by simp only [S.r_diag x hx, zero_mul])
    (fun x hx => by simp only [S.r_diag x hx, zero_mul]) hu huv
  refine h.congr_deriv ?_
  have h2 : ∀ y, S.lam u y * S.nu u y * (S.th u y - S.ze u y) +
      S.lam u y * S.nu u y * (S.ze u y - S.th u y) = 0 := fun y => by ring
  simp only [h2, intervalIntegral.integral_zero, add_zero]

lemma cont_Psi : ContinuousOn (fun p : ℝ × ℝ => S.Psi p.1 p.2) Q :=
  coneInt_contOn (F := fun x y => S.r x y * S.lam x y * S.th x y)
    ((S.cont_r.mul S.cont_lam).mul S.cont_th)

/-- `Ψ² ≤ (2m/g) r³/3` under the gap. -/
lemma Psi_sq_le {g : ℝ} (hg : 0 < g) (hG : S.Gap g) (hu : 1 ≤ u) (huv : u ≤ v) :
    (S.Psi u v) ^ 2 ≤ (2 / g * S.m u v) * (S.r u v ^ 3 / 3) := by
  have c1 : ContinuousOn (fun y => S.Psi u y) (Ici u) := contOn_v (F := S.Psi) S.cont_Psi hu
  have c2 : ContinuousOn (fun y => 2 / g * S.m u y) (Ici u) :=
    continuousOn_const.mul (contOn_v (F := S.m) S.cont_m hu)
  have c3 : ContinuousOn (fun y => S.r u y ^ 3 / 3) (Ici u) :=
    ((contOn_v (F := S.r) S.cont_r hu).pow 3).div_const 3
  have h := cs_deriv (I := fun y => S.Psi u y) (J := fun y => 2 / g * S.m u y)
    (K := fun y => S.r u y ^ 3 / 3)
    (I' := fun y => S.r u y * S.lam u y * S.th u y)
    (J' := fun y => 2 / g * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2))
    (K' := fun y => S.r u y ^ 2 * S.lam u y) huv
    (c1.mono Icc_subset_Ici_self) (c2.mono Icc_subset_Ici_self) (c3.mono Icc_subset_Ici_self)
    (fun y hy => S.Psi_v hu hy.1)
    (fun y hy => (S.m_v u y hu hy.1).const_mul _)
    (fun y hy => (((S.r_v u y hu hy.1).pow 3).div_const 3).congr_deriv (by push_cast; ring))
    (fun y hy => by
      have h1 := S.f_pos u y hu hy.1
      have h2 := S.lam_pos u y hu hy.1.le
      positivity)
    (fun y hy => by
      have h2 := S.lam_pos u y hu hy.1.le
      positivity)
    (fun y hy => by
      have h1 : g ≤ fOf (S.r u y) (S.m u y) := hG u y hu hy.1
      have h2 := S.lam_pos u y hu hy.1.le
      have h3 : 1 ≤ fOf (S.r u y) (S.m u y) / g := by rwa [le_div_iff₀ hg, one_mul]
      have h4 : 0 ≤ (S.r u y * S.lam u y * S.th u y) ^ 2 := sq_nonneg _
      calc (S.r u y * S.lam u y * S.th u y) ^ 2
          = 1 * (S.r u y * S.lam u y * S.th u y) ^ 2 := (one_mul _).symm
        _ ≤ fOf (S.r u y) (S.m u y) / g * (S.r u y * S.lam u y * S.th u y) ^ 2 :=
            mul_le_mul_of_nonneg_right h3 h4
        _ = _ := by
            field_simp)
  have h1 : S.Psi u u = 0 := intervalIntegral.integral_same
  simp only [h1, S.m_diag u hu, S.r_diag u hu] at h
  simpa using h

/-- Derivative of the potential along `{r = ρ}`. -/
lemma Psi_V_deriv (hR : S.RInf) {ρ : ℝ} (hρ : 0 < ρ) (hu : 1 < u) :
    HasDerivAt (fun x => S.Psi x (S.V x ρ))
      (-S.nu u (S.V u ρ) * ρ * (S.th u (S.V u ρ) + S.ze u (S.V u ρ))) u := by
  have hV := S.lt_V hR hu.le hρ
  have h := S.comp_V_deriv hR hρ hu (F := S.Psi)
    (Fv := fun x y => S.r x y * S.lam x y * S.th x y)
    (S.Psi_u hu hV) (fun x y hx hxy => S.Psi_v hx hxy)
    (((S.cont_r.mul S.cont_lam).mul S.cont_th).mono Qo_subset_Q)
  refine h.congr_deriv ?_
  have hl := (S.lam_pos u _ hu.le hV.le).ne'
  rw [S.r_V hR hu.le hρ.le]
  field_simp
  ring

/-- The weighted energy `∫_u^v r^k λ θ² dy`. -/
def En (k : ℕ) (u v : ℝ) : ℝ := coneInt (fun x y => S.r x y ^ k * S.lam x y * S.th x y ^ 2) u v

lemma cont_En (k : ℕ) : ContinuousOn (fun p : ℝ × ℝ => S.En k p.1 p.2) Q :=
  coneInt_contOn (F := fun x y => S.r x y ^ k * S.lam x y * S.th x y ^ 2)
    (((S.cont_r.pow k).mul S.cont_lam).mul (S.cont_th.pow 2))

end Sol

namespace Potential

variable (S : Sol) {u v : ℝ}

/-- `∂_u (r^k λ θ²)`. -/
lemma dF_En (n : ℕ) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.r x v ^ (n + 1) * S.lam x v * S.th x v ^ 2)
      (S.lam u v * S.nu u v * S.r u v ^ n *
        ((((n + 1 : ℕ) : ℝ) - S.r u v * S.q u v) * S.th u v ^ 2 - 2 * S.th u v * S.ze u v)) u := by
  have hr := (S.r_pos hu.le huv).ne'
  have hq : qOf (S.r u v) (S.m u v) = S.q u v := rfl
  have h1 := ((S.r_u u v hu huv).pow (n + 1)).mul
    ((S.lamth_u hu huv).mul (S.th_u u v hu huv))
  refine (h1.congr_deriv ?_).congr_of_eventuallyEq (Eventually.of_forall fun z => ?_)
  · rw [hq, Nat.add_sub_cancel]
    simp only [Pi.mul_apply, Pi.pow_apply]
    field_simp
    ring
  · simp only [Pi.mul_apply, Pi.pow_apply]
    ring

/-- `∂_v (r^k ν ζ²)`. -/
lemma dG_En (n : ℕ) (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.r u y ^ (n + 1) * S.nu u y * S.ze u y ^ 2)
      (S.lam u v * S.nu u v * S.r u v ^ n *
        ((((n + 1 : ℕ) : ℝ) - S.r u v * S.q u v) * S.ze u v ^ 2 - 2 * S.th u v * S.ze u v)) v := by
  have hr := (S.r_pos hu huv).ne'
  have hq : qOf (S.r u v) (S.m u v) = S.q u v := rfl
  have h1 := ((S.r_v u v hu huv).pow (n + 1)).mul
    ((S.nuze_v hu huv).mul (S.ze_v u v hu huv))
  refine (h1.congr_deriv ?_).congr_of_eventuallyEq (Eventually.of_forall fun z => ?_)
  · rw [hq, Nat.add_sub_cancel]
    simp only [Pi.mul_apply, Pi.pow_apply]
    field_simp
    ring
  · simp only [Pi.mul_apply, Pi.pow_apply]
    ring

/-- The integrand of `∂_u F`. -/
def FuE (n : ℕ) (x y : ℝ) : ℝ := S.lam x y * S.nu x y * S.r x y ^ n *
  ((((n + 1 : ℕ) : ℝ) - S.r x y * S.q x y) * S.th x y ^ 2 - 2 * S.th x y * S.ze x y)

/-- The integrand of `∂_v G`. -/
def GvE (n : ℕ) (x y : ℝ) : ℝ := S.lam x y * S.nu x y * S.r x y ^ n *
  ((((n + 1 : ℕ) : ℝ) - S.r x y * S.q x y) * S.ze x y ^ 2 - 2 * S.th x y * S.ze x y)

lemma cont_FuE (n : ℕ) : ContinuousOn (fun p : ℝ × ℝ => FuE S n p.1 p.2) Q := by
  have h1 : ContinuousOn (fun p : ℝ × ℝ => S.lam p.1 p.2 * S.nu p.1 p.2 * S.r p.1 p.2 ^ n) Q :=
    (S.cont_lam.mul S.cont_nu).mul (S.cont_r.pow n)
  have h2 : ContinuousOn
      (fun p : ℝ × ℝ => (((n + 1 : ℕ) : ℝ) - S.r p.1 p.2 * S.q p.1 p.2)) Q :=
    continuousOn_const.sub (rq_contOn S)
  have h3 : ContinuousOn (fun p : ℝ × ℝ => 2 * S.th p.1 p.2 * S.ze p.1 p.2) Q :=
    (continuousOn_const.mul S.cont_th).mul S.cont_ze
  exact h1.mul ((h2.mul (S.cont_th.pow 2)).sub h3)

lemma cont_GvE (n : ℕ) : ContinuousOn (fun p : ℝ × ℝ => GvE S n p.1 p.2) Q := by
  have h1 : ContinuousOn (fun p : ℝ × ℝ => S.lam p.1 p.2 * S.nu p.1 p.2 * S.r p.1 p.2 ^ n) Q :=
    (S.cont_lam.mul S.cont_nu).mul (S.cont_r.pow n)
  have h2 : ContinuousOn
      (fun p : ℝ × ℝ => (((n + 1 : ℕ) : ℝ) - S.r p.1 p.2 * S.q p.1 p.2)) Q :=
    continuousOn_const.sub (rq_contOn S)
  have h3 : ContinuousOn (fun p : ℝ × ℝ => 2 * S.th p.1 p.2 * S.ze p.1 p.2) Q :=
    (continuousOn_const.mul S.cont_th).mul S.cont_ze
  exact h1.mul ((h2.mul (S.cont_ze.pow 2)).sub h3)

/-- The identity (3.1), integrated over a cone. -/
lemma En_u (n : ℕ) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.En (n + 1) x v)
      (-(S.r u v ^ (n + 1) * S.nu u v * S.ze u v ^ 2) +
        ∫ y in u..v, S.lam u y * S.nu u y * S.r u y ^ n *
          ((((n + 1 : ℕ) : ℝ) - S.r u y * S.q u y) * (S.th u y ^ 2 + S.ze u y ^ 2) -
            4 * S.th u y * S.ze u y)) u := by
  have c1 : ContinuousOn
      (fun p : ℝ × ℝ => S.r p.1 p.2 ^ (n + 1) * S.lam p.1 p.2 * S.th p.1 p.2 ^ 2) Q :=
    ((S.cont_r.pow (n + 1)).mul S.cont_lam).mul (S.cont_th.pow 2)
  have c2 : ContinuousOn
      (fun p : ℝ × ℝ => S.r p.1 p.2 ^ (n + 1) * S.nu p.1 p.2 * S.ze p.1 p.2 ^ 2) Q :=
    ((S.cont_r.pow (n + 1)).mul S.cont_nu).mul (S.cont_ze.pow 2)
  have h := coneInt_u (F := fun x y => S.r x y ^ (n + 1) * S.lam x y * S.th x y ^ 2)
    (Fu := FuE S n) (G := fun x y => S.r x y ^ (n + 1) * S.nu x y * S.ze x y ^ 2) (Gv := GvE S n)
    c1 (cont_FuE S n) c2 (cont_GvE S n)
    (fun x y hx hxy => dF_En S n hx hxy) (fun x y hx hxy => dG_En S n hx.le hxy)
    (fun x hx => by simp [S.r_diag x hx]) (fun x hx => by simp [S.r_diag x hx]) hu huv
  refine h.congr_deriv ?_
  congr 1
  refine intervalIntegral.integral_congr (fun y _ => ?_)
  simp only [FuE, GvE]
  ring

end Potential

namespace Sol

variable (S : Sol) {u v : ℝ}

/-- The identity (3.1), integrated over the cone up to `{r = ρ}`:
derivative of the weighted energy inside `{r ≤ ρ}`. -/
lemma En_V_deriv (hR : S.RInf) {ρ : ℝ} (hρ : 0 < ρ) (hu : 1 < u) {k : ℕ} (hk : 3 ≤ k) :
    HasDerivAt (fun x => S.En k x (S.V x ρ))
      (ρ ^ k * (-S.nu u (S.V u ρ)) * (S.th u (S.V u ρ) ^ 2 + S.ze u (S.V u ρ) ^ 2) +
        ∫ y in u..(S.V u ρ), S.lam u y * S.nu u y * S.r u y ^ (k - 1) *
          ((k - S.r u y * S.q u y) * (S.th u y ^ 2 + S.ze u y ^ 2) -
            4 * S.th u y * S.ze u y)) u := by
  obtain ⟨n, rfl⟩ : ∃ n, k = n + 1 := ⟨k - 1, by omega⟩
  rw [Nat.add_sub_cancel]
  have hV := S.lt_V hR hu.le hρ
  have hc : ContinuousOn
      (fun p : ℝ × ℝ => S.r p.1 p.2 ^ (n + 1) * S.lam p.1 p.2 * S.th p.1 p.2 ^ 2) Q :=
    ((S.cont_r.pow (n + 1)).mul S.cont_lam).mul (S.cont_th.pow 2)
  have h := S.comp_V_deriv hR hρ hu (F := S.En (n + 1))
    (Fv := fun x y => S.r x y ^ (n + 1) * S.lam x y * S.th x y ^ 2)
    (Potential.En_u S n hu hV)
    (fun x y hx hxy => coneInt_v
      (F := fun x y => S.r x y ^ (n + 1) * S.lam x y * S.th x y ^ 2) hc hx hxy)
    (hc.mono Qo_subset_Q)
  refine h.congr_deriv ?_
  have hl := (S.lam_pos u _ hu.le hV.le).ne'
  rw [S.r_V hR hu.le hρ.le]
  generalize (∫ y in u..(S.V u ρ), S.lam u y * S.nu u y * S.r u y ^ n *
          ((((n + 1 : ℕ) : ℝ) - S.r u y * S.q u y) * (S.th u y ^ 2 + S.ze u y ^ 2) -
            4 * S.th u y * S.ze u y)) = I
  field_simp
  ring

end Sol

end ScalarCollapse
