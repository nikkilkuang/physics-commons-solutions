import ScalarCollapse.NullInfinityCheck

/-!
# Checks of the definition `CauchyDev.NullInfinityComplete`

This file was written by the referee of review 53 (an AI agent, like the author of the other files); only the
comments and the order were changed.

* `far_cones`: in a maximal development of asymptotically flat Cauchy data the cones `C_u` with `-u` large reach
  infinity. So the condition is not empty there.
* `complete_of_horizon`: if there is a black hole, with the horizon `C_b`, then null infinity is complete, also if
  `b ≤ 0`, that is, if the horizon starts on the initial surface.
* `cut_not_complete`, `slab_facts`: two parts of Minkowski space that are not maximal developments. In the first one
  null infinity is not complete. In the second one no cone reaches infinity, and the condition holds trivially.
-/

open Set Filter Topology MeasureTheory
set_option maxHeartbeats 1000000
noncomputable section
namespace ScalarCollapse.NullInfinityCauchy

/-! ### Cones that reach infinity -/

section
open CauchyDev

lemma far_key (S : CauchyDev) {ω K s0 V : ℝ} (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hS : S.SigmaB ω K s0) (hV : s0 + 10 * K ^ 4 ≤ V) {u v : ℝ} (hp : (u, v) ∈ S.D) (hu : u ≤ -V)
    (hl : ∀ x y, (x, y) ∈ E → x ≤ u → y ≤ v → 0 ≤ S.lam x y) :
    20 * K ^ 3 ≤ S.r u v ∧ S.m u v ≤ K := by
  have hK0 : 0 < K := by linarith
  have hK4 : 0 < K ^ 4 := by positivity
  have huv : 0 ≤ u + v := (S.D_sub hp).1
  have hV0 : 0 < V := by linarith
  have hrS : 20 * K ^ 3 ≤ S.r u (-u) := by
    have h3 := hS.r_ge (-u) (by linarith)
    rw [neg_neg] at h3
    refine le_trans ?_ h3
    have h1 : 10 * K ^ 4 ≤ -u - s0 := by linarith
    have h2 : 2 / K * (10 * K ^ 4) ≤ 2 / K * (-u - s0) := by gcongr
    refine le_trans (le_of_eq ?_) h2
    field_simp
    ring
  constructor
  · have h0 : (0 : ℝ) ≤ u + -u := by linarith
    have hmem : ∀ y ∈ Icc (-u) v, (u, y) ∈ S.D := fun y hy => S.mem_v hp h0 (by linarith) hy
    exact hrS.trans (le_of_deriv_nonneg (F := fun y => S.r u y) (F' := fun y => S.lam u y) (by linarith)
      (S.cont_line_v S.r_C1.cont hp h0 (by linarith))
      (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1]) (by linarith [hy.1]))
      (fun y hy => hl u y (S.D_sub (hmem y ⟨hy.1.le, hy.2.le⟩)) le_rfl hy.2.le))
  · refine le_trans ?_ (hS.m_le v (by linarith))
    have h0 : (0 : ℝ) ≤ -v + v := by linarith
    have hmem : ∀ x ∈ Icc (-v) u, (x, v) ∈ S.D := fun x hx => S.mem_u hp h0 hx
    exact le_of_deriv_nonpos (F := fun x => S.m x v) (by linarith)
      (S.cont_line_u S.m_C1E.cont hp h0)
      (fun x hx => S.m_u (hmem x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1]) (by linarith [hx.2]))
      (fun x hx => by
        have h1 := hl x v (S.D_sub (hmem x ⟨hx.1.le, hx.2.le⟩)) hx.2.le le_rfl
        have h2 := S.Om_pos x v (hmem x ⟨hx.1.le, hx.2.le⟩)
        have : 0 ≤ 2 * S.r x v ^ 2 * S.lam x v * S.φu x v ^ 2 / S.Om x v := by positivity
        linarith)

lemma gap_of {K r m : ℝ} (hK : 1 ≤ K) (hr : 20 * K ^ 3 ≤ r) (hm : m ≤ K) : 9 / 10 ≤ 1 - 2 * m / r := by
  have h1 : K ≤ K ^ 3 := by nlinarith [sq_nonneg (K - 1), mul_self_nonneg K]
  have hr0 : 0 < r := by linarith
  have h2 : 2 * m / r ≤ 1 / 10 := by rw [div_le_iff₀ hr0]; linarith
  linarith

/-- In a maximal development of data with condition (C) there are cones that reach infinity: all `C_u` with
`u ≤ -s1`. So `NullInfinityComplete` is not an empty condition there. No completeness is assumed, and
trapped and antitrapped spheres in the compact part of `Σ` are allowed. -/
theorem far_cones (S : CauchyDev) (hmax : S.Maximal) {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    ∃ s1, ∀ u, u ≤ -s1 → S.ReachesInfinity u := by
  obtain ⟨K0, s0, hK0, hs0, hA⟩ := hA
  have hs00 : 0 < s0 := by linarith
  have hr0 : 0 < S.r (-s0) s0 := S.r_pos _ _ (S.D_init s0 hs00.le) (by linarith)
  obtain ⟨K, hK, hSig⟩ := sigmaB_of hω hK0 hs0 (abs_nonneg (S.m (-s0) s0)) hr0 hr0.le
  have hS := hSig S hA le_rfl le_rfl le_rfl
  obtain ⟨V, hV⟩ : ∃ V, V = s0 + 10 * K ^ 4 := ⟨_, rfl⟩
  have hKp : 0 < K := by linarith
  have hK4 : 0 < K ^ 4 := by positivity
  have hV' : s0 + 10 * K ^ 4 ≤ V := hV.ge
  have hV0 : 0 < V := by linarith
  -- the region `{u ≤ -V}` lies in the domain, and `∂_v r > 0` there
  have hall : ∀ u v, (u, v) ∈ E → u ≤ -V → (u, v) ∈ S.D ∧ 0 < S.lam u v := by
    intro u v huv hu
    by_contra hnot
    obtain ⟨u1, v1, h1E, hu1, hv1, h1A, h1p⟩ := exists_first
      (A := S.D ∩ {p | 0 < S.lam p.1 p.2}) (fun p hp _ => S.lamPos_open p hp) huv hnot
    have hu10 : u1 ≤ -V := hu1.trans hu
    have e1 : 0 ≤ u1 + v1 := h1E.1
    have hne : 0 < u1 + v1 := by
      rcases e1.eq_or_lt with h | h
      · exfalso
        have h2 : u1 = -v1 := by linarith
        refine h1A ?_
        rw [h2]
        refine ⟨S.D_init v1 (by linarith), ?_⟩
        have h3 := hS.lam_ge v1 (by linarith)
        have h4 : 0 < 1 / K := by positivity
        exact lt_of_lt_of_le h4 h3
      · exact h
    have hD : (u1, v1) ∈ S.D := hmax.off_centre u1 v1 h1E (by linarith)
      (fun x y hxy hx hy hne => ⟨(h1p x y hxy hx hy hne).1, (h1p x y hxy hx hy hne).2.le⟩)
    have hl0 : 0 ≤ S.lam u1 v1 := by
      have hc := S.cont_line_v (v0 := -u1) S.lam_C1.cont hD (by linarith) (by linarith)
      have hc1 := (hc v1 ⟨by linarith, le_rfl⟩).mono_left
        (nhdsWithin_mono v1 (show Ico (-u1) v1 ⊆ Icc (-u1) v1 from Ico_subset_Icc_self))
      have := right_nhdsWithin_Ico_neBot (show -u1 < v1 by linarith)
      refine ge_of_tendsto hc1 ?_
      filter_upwards [self_mem_nhdsWithin] with y hy
      exact (h1p u1 y ⟨by show 0 ≤ u1 + y; linarith [hy.1], by show u1 ≤ y; linarith [hy.1]⟩ le_rfl
        hy.2.le (fun h => hy.2.ne (Prod.ext_iff.1 h).2)).2.le
    have hpast : ∀ x y, (x, y) ∈ E → x ≤ u1 → y ≤ v1 → 0 ≤ S.lam x y := by
      intro x y hxy hx hy
      by_cases h : (x, y) = (u1, v1)
      · obtain ⟨h2, h3⟩ := Prod.mk.inj h
        rw [h2, h3]; exact hl0
      · exact (h1p x y hxy hx hy h).2.le
    obtain ⟨h2, h3⟩ := far_key S hK hs0 hS hV' hD hu10 hpast
    have h4 := gap_of hK h2 h3
    have hr1 : 0 < S.r u1 v1 := lt_of_lt_of_le (by positivity) h2
    have h5 := S.f_eq (u := u1) (v := v1) hr1.ne'
    refine h1A ⟨hD, lt_of_le_of_ne hl0 (fun h => ?_)⟩
    rw [h5, ← h] at h4
    norm_num at h4
  have hb : ∀ u v, (u, v) ∈ E → u ≤ -V → S.nu u v < 0 ∧ 20 * K ^ 3 ≤ S.r u v ∧ S.m u v ≤ K ∧
      9 / 10 ≤ 1 - 2 * S.m u v / S.r u v := fun u v huv hu => by
    obtain ⟨hD, -⟩ := hall u v huv hu
    obtain ⟨h2, h3⟩ := far_key S hK hs0 hS hV' hD hu (fun x y hxy hx _ => (hall x y hxy (hx.trans hu)).2.le)
    refine ⟨S.nu_neg_of_init hD ?_, h2, h3, gap_of hK h2 h3⟩
    have h4 := hS.nu_ge v (by have : 0 ≤ u + v := huv.1; linarith)
    have h5 : 0 < 1 / K := by positivity
    linarith
  refine ⟨V, fun u hu => ⟨fun v hv => (hall u v hv hu).1, ?_⟩⟩
  -- a lower bound for `∂_v r` on `C_u`: `log ∂_v r + (20K/9)/r` is nondecreasing in `u`
  obtain ⟨c, hc⟩ : ∃ c, c = Real.exp (Real.log (1 / K) - 20 * K / 9 / (20 * K ^ 3)) := ⟨_, rfl⟩
  have hc0 : 0 < c := by rw [hc]; exact Real.exp_pos _
  have hlow : ∀ v, -u < v → c ≤ S.lam u v := by
    intro v hv
    have hE : (u, v) ∈ E := ⟨by show 0 ≤ u + v; linarith, by show u ≤ v; linarith⟩
    obtain ⟨hD, hl⟩ := hall u v hE hu
    have h0 : (0 : ℝ) ≤ -v + v := by linarith
    have hEx : ∀ x ∈ Icc (-v) u, (x, v) ∈ E := fun x hx => ⟨by show 0 ≤ x + v; linarith [hx.1], by show x ≤ v; linarith [hx.2]⟩
    have hmem : ∀ x ∈ Icc (-v) u, (x, v) ∈ S.D := fun x hx => (hall x v (hEx x hx) (hx.2.trans hu)).1
    have hpos : ∀ x ∈ Icc (-v) u, 0 < S.lam x v := fun x hx => (hall x v (hEx x hx) (hx.2.trans hu)).2
    have hrp : ∀ x ∈ Icc (-v) u, 0 < S.r x v := fun x hx =>
      lt_of_lt_of_le (by positivity) (hb x v (hEx x hx) (hx.2.trans hu)).2.1
    have key := le_of_deriv_nonneg (F := fun x => Real.log (S.lam x v) + 20 * K / 9 * (S.r x v)⁻¹)
      (F' := fun x => qOf (S.r x v) (S.m x v) * S.lam x v * S.nu x v / S.lam x v + 20 * K / 9 * (-S.nu x v / S.r x v ^ 2))
      (by linarith : -v ≤ u)
      (((S.cont_line_u S.lam_C1.cont hD h0).log (fun x hx => (hpos x hx).ne')).add
        (continuousOn_const.mul ((S.cont_line_u S.r_C1.cont hD h0).inv₀ (fun x hx => (hrp x hx).ne'))))
      (fun x hx => by
        have hx' : x ∈ Icc (-v) u := ⟨hx.1.le, hx.2.le⟩
        have b := hb x v (hEx x hx') (hx.2.le.trans hu)
        exact ((CauchyFarEqs.lam_u S (hmem x hx') (by linarith [hx.1]) (by linarith [hx.2]) (hpos x hx') b.1).log (hpos x hx').ne').add
          (((S.r_C1.deriv_u x v (hmem x hx') (by linarith [hx.1]) (by linarith [hx.2])).inv (hrp x hx').ne').const_mul _))
      (fun x hx => by
        have hx' : x ∈ Icc (-v) u := ⟨hx.1.le, hx.2.le⟩
        obtain ⟨b1, b2, b3, b4⟩ := hb x v (hEx x hx') (hx.2.le.trans hu)
        have l := hpos x hx'
        have rp := hrp x hx'
        have hf : 0 < 1 - 2 * S.m x v / S.r x v := by linarith
        have e1 : qOf (S.r x v) (S.m x v) * S.lam x v * S.nu x v / S.lam x v = qOf (S.r x v) (S.m x v) * S.nu x v := by
          field_simp
        have e2 : qOf (S.r x v) (S.m x v) ≤ 20 * K / 9 / S.r x v ^ 2 := by
          rw [CauchyFarEqs.qOf_eq]
          show (1 - (1 - 2 * S.m x v / S.r x v)) / ((1 - 2 * S.m x v / S.r x v) * S.r x v) ≤ _
          rw [div_le_div_iff₀ (by positivity) (by positivity)]
          have e3 : (1 - (1 - 2 * S.m x v / S.r x v)) * S.r x v ^ 2 = 2 * S.m x v * S.r x v := by field_simp; ring
          rw [e3]
          have e4 : 20 * K / 9 * (9 / 10 * S.r x v) ≤ 20 * K / 9 * ((1 - 2 * S.m x v / S.r x v) * S.r x v) := by gcongr
          nlinarith
        rw [e1]
        have e5 : qOf (S.r x v) (S.m x v) * S.nu x v + 20 * K / 9 * (-S.nu x v / S.r x v ^ 2) =
            -S.nu x v * (20 * K / 9 / S.r x v ^ 2 - qOf (S.r x v) (S.m x v)) := by ring
        rw [e5]
        exact mul_nonneg (by linarith) (by linarith))
    have hu' : u ∈ Icc (-v) u := ⟨by linarith, le_rfl⟩
    have hv' : -v ∈ Icc (-v) u := ⟨le_rfl, by linarith⟩
    have k1 : Real.log (1 / K) ≤ Real.log (S.lam (-v) v) := Real.log_le_log (by positivity) (hS.lam_ge v (by linarith))
    have k2 : 0 ≤ 20 * K / 9 * (S.r (-v) v)⁻¹ := by have := hrp (-v) hv'; positivity
    have k3 : 20 * K / 9 * (S.r u v)⁻¹ ≤ 20 * K / 9 / (20 * K ^ 3) := by
      rw [div_eq_mul_inv (20 * K / 9)]
      have := (hb u v hE hu).2.1
      gcongr
    have key' : Real.log (S.lam (-v) v) + 20 * K / 9 * (S.r (-v) v)⁻¹ ≤ Real.log (S.lam u v) + 20 * K / 9 * (S.r u v)⁻¹ := key
    rw [hc]
    exact (Real.le_log_iff_exp_le hl).1 (by linarith)
  refine tendsto_atTop_mono' atTop (f₁ := fun v => c * (v + u - 1)) ?_ ?_
  · filter_upwards [eventually_ge_atTop (-u + 1)] with v hv
    have hEy : ∀ y ∈ Icc (-u + 1) v, (u, y) ∈ E := fun y hy => ⟨by show 0 ≤ u + y; linarith [hy.1], by show u ≤ y; linarith [hy.1]⟩
    have hmem : ∀ y ∈ Icc (-u + 1) v, (u, y) ∈ S.D := fun y hy => (hall u y (hEy y hy) hu).1
    have k := le_of_deriv_nonneg (F := fun y => S.r u y - c * y) (F' := fun y => S.lam u y - c * 1) hv
      ((S.r_C1.cont.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop) hmem).sub (continuousOn_const.mul continuousOn_id))
      (fun y hy => (S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1]) (by linarith [hy.1])).sub
        ((hasDerivAt_id y).const_mul c))
      (fun y hy => by have := hlow y (by linarith [hy.1]); show 0 ≤ S.lam u y - c * 1; linarith)
    have k' : S.r u (-u + 1) - c * (-u + 1) ≤ S.r u v - c * v := k
    have r1 : 0 < S.r u (-u + 1) := S.r_pos u (-u + 1) (hmem _ ⟨le_rfl, hv⟩) (by linarith)
    show c * (v + u - 1) ≤ S.r u v
    nlinarith
  · have : Tendsto (fun v : ℝ => v + (u - 1)) atTop atTop := tendsto_atTop_add_const_right atTop (u - 1) tendsto_id
    exact (this.const_mul_atTop hc0).congr (fun v => by ring)

end

/-! ### Black holes -/

/-- Null infinity is complete if there is a black hole with the horizon `C_b`, wherever this cone lies (also
`b ≤ 0`): the cones that reach infinity are those with `u < b`; `C_b` lies in the development from `v = w` on, `r ≤ R` along
it; for `v ≥ w`, `u ≤ b` there are no antitrapped spheres and `m ≥ 0`. -/
theorem complete_of_horizon (S : CauchyDev) {b R w : ℝ} (hI : ∀ u, S.ReachesInfinity u ↔ u < b)
    (hb : ∀ v, w ≤ v → b < v → 0 ≤ b + v → (b, v) ∈ S.D) (hR : ∀ v, w ≤ v → b < v → 0 ≤ b + v → S.r b v ≤ R)
    (hnu : ∀ u v, (u, v) ∈ S.D → w ≤ v → u ≤ b → u < v → S.nu u v < 0)
    (hm : ∀ u v, (u, v) ∈ S.D → w ≤ v → u ≤ b → u < v → 0 ≤ S.m u v) : S.NullInfinityComplete := by
  intro u1 h1 B
  have h1b : u1 < b := (hI u1).1 h1
  have hlam : ∀ u v, u < b → (u, v) ∈ S.D → 0 < S.lam u v := fun u v hu hD => by
    by_contra hcon
    exact (S.hasBlackHole_of_trapped hD (not_lt.1 hcon)).2 u le_rfl ((hI u).2 hu)
  obtain ⟨v0, hv1, hv2⟩ := ((h1.2.eventually_gt_atTop (R + |B| + 1)).and
    (eventually_ge_atTop (max w (max (|u1| + 1) (|b| + 1))))).exists
  have g1 : w ≤ v0 := (le_max_left _ _).trans hv2
  have g2 : |u1| + 1 ≤ v0 := ((le_max_left _ _).trans (le_max_right _ _)).trans hv2
  have g3 : |b| + 1 ≤ v0 := ((le_max_right _ _).trans (le_max_right _ _)).trans hv2
  have g4 : b < v0 := by linarith [le_abs_self b]
  have g5 : 0 ≤ b + v0 := by linarith [neg_abs_le b]
  have g6 : 0 < u1 + v0 := by linarith [neg_abs_le u1]
  have hbD := hb v0 g1 g4 g5
  have hray : ∀ x ∈ Icc u1 b, (x, v0) ∈ S.D := fun x hx =>
    S.D_past b v0 x v0 hbD ⟨by show 0 ≤ x + v0; linarith [hx.1], by show x ≤ v0; linarith [hx.2]⟩ hx.2 le_rfl
  have hc : ContinuousOn (fun x => S.r x v0) (Icc u1 b) :=
    S.r_C1.cont.comp (f := fun x : ℝ => ((x, v0) : ℝ × ℝ)) (by fun_prop) hray
  obtain ⟨δ, hδ, hδ'⟩ := Metric.continuousWithinAt_iff.1 (hc b ⟨h1b.le, le_rfl⟩) 1 one_pos
  obtain ⟨u, hu1, hu2, hu3⟩ : ∃ u, u1 < u ∧ u < b ∧ b - δ < u :=
    ⟨max ((u1 + b) / 2) (b - δ / 2), lt_max_of_lt_left (by linarith), max_lt (by linarith) (by linarith),
      lt_max_of_lt_right (by linarith)⟩
  have hru : S.r u v0 < R + 1 := by
    have e := hδ' (x := u) ⟨hu1.le, hu2.le⟩ (by rw [Real.dist_eq, abs_lt]; constructor <;> linarith)
    rw [Real.dist_eq, abs_lt] at e
    linarith [hR v0 g1 g4 g5, e.2]
  refine ⟨u, v0, hu1.le, hu2.trans g4, (hI u).2 hu2, fun v hv => ?_⟩
  have hmem : ∀ x ∈ Icc u1 u, ∀ y, v0 ≤ y → (x, y) ∈ S.D := fun x hx y hy =>
    ((hI x).2 (hx.2.trans_lt hu2)).1 y ⟨by show 0 ≤ x + y; linarith [hx.1], by show x ≤ y; linarith [hx.2]⟩
  have hga : ∀ x ∈ Icc u1 u, ∀ y, v0 ≤ y →
      -S.nu x y / (1 - 2 * S.m x y / S.r x y) = S.Om x y / (4 * S.lam x y) := fun x hx y hy =>
    S.gamma_eq (hmem x hx y hy) (by linarith [hx.2]) (hlam x y (hx.2.trans_lt hu2) (hmem x hx y hy))
      (hnu x y (hmem x hx y hy) (g1.trans hy) (by linarith [hx.2]) (by linarith [hx.2]))
  have hcn : ContinuousOn (fun x => S.nu x v0) (Icc u1 u) :=
    S.nu_C1.cont.comp (f := fun x : ℝ => ((x, v0) : ℝ × ℝ)) (by fun_prop) (fun x hx => hmem x hx v0 le_rfl)
  have hint : ∫ x in u1..u, -S.nu x v0 = -S.r u v0 - -S.r u1 v0 :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hu1.le
      (S.r_C1.cont.comp (f := fun x : ℝ => ((x, v0) : ℝ × ℝ)) (by fun_prop) (fun x hx => hmem x hx v0 le_rfl)).neg
      (fun x hx => (S.r_C1.deriv_u x v0 (hmem x ⟨hx.1.le, hx.2.le⟩ v0 le_rfl) (by linarith [hx.1]) (by linarith [hx.2])).neg)
      (hcn.neg.intervalIntegrable_of_Icc hu1.le)
  have hle : ∫ x in u1..u, -S.nu x v0 ≤ ∫ x in u1..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) := by
    refine intervalIntegral.integral_mono_on hu1.le (hcn.neg.intervalIntegrable_of_Icc hu1.le) ?_ (fun x hx => ?_)
    · refine ContinuousOn.intervalIntegrable_of_Icc hu1.le (ContinuousOn.congr (f := fun x => S.Om x v / (4 * S.lam x v)) ?_
        (fun x hx => hga x hx v hv))
      refine (S.Om_C1.cont.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop) (fun x hx => hmem x hx v hv)).div
        (continuousOn_const.mul (S.lam_C1.cont.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop)
          (fun x hx => hmem x hx v hv))) (fun x hx => ?_)
      have := hlam x v (hx.2.trans_lt hu2) (hmem x hx v hv)
      show 4 * S.lam x v ≠ 0
      positivity
    · have k0 := hmem x hx v0 le_rfl
      have k1 := hmem x hx v hv
      have hxv : x < v0 := by linarith [hx.2]
      have l0 := hlam x v0 (hx.2.trans_lt hu2) k0
      have l1 := hlam x v (hx.2.trans_lt hu2) k1
      have o0 := S.Om_pos x v0 k0
      have o1 := S.Om_pos x v k1
      have n0 := hnu x v0 k0 g1 (by linarith [hx.2]) hxv
      have m0 := hm x v0 k0 g1 (by linarith [hx.2]) hxv
      have r0 := S.r_pos x v0 k0 hxv
      have a1 := CauchyDev.NakedAux.lamOm_anti S k0 k1 hv
      rw [hga x hx v hv]
      have a2 : S.Om x v0 / (4 * S.lam x v0) ≤ S.Om x v / (4 * S.lam x v) := by
        rw [div_le_div_iff₀ o1 o0] at a1
        rw [div_le_div_iff₀ (by positivity) (by positivity)]
        nlinarith
      refine le_trans ?_ a2
      rw [← hga x hx v0 le_rfl]
      have f0 : 1 - 2 * S.m x v0 / S.r x v0 = -4 * S.lam x v0 * S.nu x v0 / S.Om x v0 := (S.f_eq r0.ne').trans (by ring)
      have f1 : 0 < 1 - 2 * S.m x v0 / S.r x v0 := by
        rw [f0]; exact div_pos (by nlinarith) o0
      have f2 : 0 ≤ 2 * S.m x v0 / S.r x v0 := by positivity
      rw [le_div_iff₀ f1]
      nlinarith
  rw [hint] at hle
  linarith [le_abs_self B]

/-! ### Two parts of Minkowski space -/

section
open CauchyCritCheckFlat

/-- A development of Cauchy data in which `NullInfinityComplete` fails: Minkowski space without `J⁺(1,2)`. (It is
not maximal.) -/
theorem cut_not_complete : ¬ (cutOff 1 2 (by norm_num)).NullInfinityComplete := by
  intro h
  have h0 : (cutOff 1 2 (by norm_num)).ReachesInfinity 0 := by
    refine ⟨fun v hv => ⟨hv, Or.inl (by show (0:ℝ) < 1; norm_num)⟩, ?_⟩
    exact CauchyCritCheckFlat.flat_complete.1 |> fun _ => (NullInfinityCheck.flat_null_infinity.1 0).2
  obtain ⟨u, v0, h1, h2, ⟨h3, -⟩, h4⟩ := h 0 h0 1
  have hu : u < 1 := by
    rcases (h3 (max u 2) ⟨by show 0 ≤ u + max u 2; linarith [le_max_right u 2], le_max_left _ _⟩).2 with h5 | h5
    · exact h5
    · exact absurd h5 (not_lt.2 (le_max_right u 2))
  have h5 := h4 v0 le_rfl
  have h6 : ∀ x, -(cutOff 1 2 (by norm_num)).nu x v0 / (1 - 2 * (cutOff 1 2 (by norm_num)).m x v0 / (cutOff 1 2 (by norm_num)).r x v0) = 1 / 2 := by
    intro x
    simp [CauchyDev.m, cutOff, flatOn]
    norm_num
  simp only [h6, intervalIntegral.integral_const, smul_eq_mul] at h5
  linarith

/-- the slab `{u + v < 1}` of Minkowski space -/
def slab : CauchyDev := flatOn {p | p ∈ E ∧ p.1 + p.2 < 1} (fun p hp => hp.1)
    (fun s hs => ⟨⟨by simp, by simp; linarith⟩, by show -s + s < 1; norm_num⟩)
    (fun u v u' v' h h1 h2 h3 => ⟨h1, by have := h.2; show u' + v' < 1; simp only at this; linarith⟩)
    (fun p hp => by
      have h1 : ∀ᶠ q : ℝ × ℝ in 𝓝[E] p, q.1 + q.2 < 1 :=
        nhdsWithin_le_nhds (((continuous_fst.add continuous_snd).tendsto p).eventually (gt_mem_nhds hp.2))
      filter_upwards [h1, self_mem_nhdsWithin] with q hq hQ
      exact ⟨hQ, hq⟩)

lemma slab_none (u : ℝ) : ¬ slab.ReachesInfinity u := by
  rintro ⟨h, -⟩
  have h1 := (h (|u| + 1) ⟨by show 0 ≤ u + (|u| + 1); linarith [neg_abs_le u], by show u ≤ |u| + 1; linarith [le_abs_self u]⟩)
  have h2 := (h (2 * |u| + 1) ⟨by show 0 ≤ u + (2 * |u| + 1); linarith [neg_abs_le u, abs_nonneg u], by show u ≤ 2 * |u| + 1; linarith [le_abs_self u, abs_nonneg u]⟩).2
  have h3 := (h (|u| + 1 - u + |u|) ⟨by show 0 ≤ u + (|u| + 1 - u + |u|); linarith [abs_nonneg u], by show u ≤ |u| + 1 - u + |u|; linarith [le_abs_self u]⟩).2
  simp only at h2 h3
  linarith [neg_abs_le u, abs_nonneg u]

/-- If no cone reaches infinity, `NullInfinityComplete` holds trivially: this development is asymptotically flat, not
complete, and has no null infinity, but it satisfies `NullInfinityComplete`. (It is not maximal.) -/
theorem slab_facts : slab.AsympFlat 1 ∧ slab.HasBlackHole ∧ slab.NullInfinityComplete ∧ ¬ slab.Complete := by
  have hA : slab.AsympFlat 1 := ⟨2, 1, by norm_num, le_rfl, flat_af _ _ _ _ _ 1⟩
  have hB : slab.HasBlackHole := ⟨0, 0, ⟨⟨by show (0:ℝ) ≤ 0 + 0; norm_num, le_rfl⟩, by show (0:ℝ) + 0 < 1; norm_num⟩, fun u _ => slab_none u⟩
  exact ⟨hA, hB, fun u1 h1 => absurd h1 (slab_none u1), slab.black_hole_not_complete (by norm_num) hA hB⟩

end

end ScalarCollapse.NullInfinityCauchy
