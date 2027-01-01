import ScalarCollapse.NullInfinity

/-!
# The definitions of `NullInfinity.lean` agree with the usual ones (characteristic data)

This file was written by the referee of review 52 (an AI agent, like the author of the other files). Only the
comments and the order were changed, and one auxiliary lemma was replaced by `DevOm.hasBlackHole_of_trapped`.

* `DevOm.reachesInfinity_iff_sup`: `ReachesInfinity` is the definition of null infinity in Luk–Oh,
  arXiv:1402.2984, section 2.2: the ideal points `(u, ∞)` with `sup_{C_u} r = ∞`.
* `DevOm.hasBlackHole_indep`, `DevOm.nullInfinityComplete_indep`: for given data the two notions do not depend on
  which development that contains all solutions without trapped spheres is called the maximal one.
* `DevOm.christodoulou_of_complete`, `DevOm.NakedSingularity.not_christodoulou`: `NullInfinityComplete` agrees with
  Christodoulou's condition for complete solutions with normalised, asymptotically flat data and for naked
  singularities.

Christodoulou's condition (as stated by Kommemi, arXiv:1107.0949, Theorem 1.1, part III): transport an ingoing null
vector in parallel along an outgoing cone that ends on `𝓘⁺`; the affine lengths of the ingoing null geodesics that
it generates, restricted to `J⁻(𝓘⁺)`, tend to infinity as the starting point tends to `𝓘⁺`. For the metric
`-Ω² du dv + r² dS²` the vector field `∂_u` is parallel along every outgoing cone `C_{u1}`, and the ingoing radial
null geodesic that starts on `C_{u1}` with the tangent `∂_u` has the affine length `∫ Ω²(x,v)/Ω²(u1,v) dx`. (These two
facts are not proved in Lean. They were checked with computer algebra: `check_section6.py`, item (F).)
-/

open Set Filter Topology MeasureTheory
noncomputable section
namespace ScalarCollapse
namespace DevOm

/-! ### Null infinity; dependence on the development -/

/-- `r` decreases along the ingoing rays -/
lemma r_le_ray (M : DevOm) {u u' v : ℝ} (h : (u, v) ∈ M.D) (h1 : 1 ≤ u') (h2 : u' ≤ u) : M.r u v ≤ M.r u' v := by
  have hv : u ≤ v := (M.D_sub h).2
  have hm : ∀ x ∈ Icc u' u, (x, v) ∈ M.D := fun x hx => M.D_past u v x v h (h1.trans hx.1) hx.2 (hx.2.trans hv) le_rfl
  exact le_of_deriv_nonpos (F := fun x => M.r x v) (F' := fun x => M.nu x v) h2
    (M.r_C1.cont.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop) hm)
    (fun x hx => M.r_C1.deriv_u x v (hm x ⟨hx.1.le, hx.2.le⟩) (h1.trans_lt hx.1) (hx.2.trans_le hv))
    (fun x hx => (DevOm.nu_neg (hm x ⟨hx.1.le, hx.2.le⟩)).le)

/-- Null infinity in the sense of Luk–Oh, section 2.2, is the set of the ideal points `(u, ∞)` with
`sup_{C_u} r = ∞`. This is `ReachesInfinity`. No normalisation and no asymptotic flatness is needed. -/
theorem reachesInfinity_iff_sup (M : DevOm) {u : ℝ} :
    M.ReachesInfinity u ↔ ∀ B : ℝ, ∃ v, (u, v) ∈ M.D ∧ B < M.r u v := by
  constructor
  · rintro ⟨h1, h2, h3⟩ B
    obtain ⟨v, hv1, hv2⟩ := ((h3.eventually_gt_atTop B).and (eventually_ge_atTop u)).exists
    exact ⟨v, h2 v hv2, hv1⟩
  · intro h
    obtain ⟨v1, hv1, -⟩ := h 0
    have hu : 1 ≤ u := (M.D_sub hv1).1
    -- the cone contains points with arbitrarily large `v`
    have hbig : ∀ V, ∃ v, V ≤ v ∧ (u, v) ∈ M.D := by
      intro V
      by_contra hcon
      push Not at hcon
      have hc : ContinuousOn (fun y => M.r 1 y) (Icc 1 (max V 1)) :=
        M.r_C1.cont.comp (f := fun y : ℝ => ((1, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => M.D_init y hy.1)
      obtain ⟨C, hC⟩ := (isCompact_Icc.image_of_continuousOn hc).bddAbove
      obtain ⟨v, hv, hB⟩ := h C
      have h1 : v < V := by
        by_contra h2; exact hcon v (not_lt.1 h2) hv
      have h2 : 1 ≤ v := (M.D_sub hv).1.trans (M.D_sub hv).2
      have h3 := r_le_ray M hv le_rfl hu
      have h4 := hC ⟨v, ⟨h2, h1.le.trans (le_max_left _ _)⟩, rfl⟩
      exact absurd hB (not_lt.2 (h3.trans h4))
    have hall : ∀ v, u ≤ v → (u, v) ∈ M.D := fun v hv => by
      obtain ⟨w, hw, hw'⟩ := hbig v
      exact M.D_past u w u v hw' hu le_rfl hv hw
    -- no trapped sphere on the cone
    have hpos : ∀ v, u ≤ v → 0 < M.lam u v := by
      intro v hv
      by_contra hcon
      have hcon : M.lam u v ≤ 0 := not_lt.1 hcon
      have hb : ∀ y, v ≤ y → M.lam u y ≤ 0 := fun y hy => by
        by_contra hc
        exact absurd (Trapped.lam_pos_past M (hall y (hv.trans hy)) (not_le.1 hc) hu le_rfl hv hy) (not_lt.2 hcon)
      have hc : ContinuousOn (fun y => M.r u y) (Icc u v) := DevOm.cone M.r_C1.cont (hall v hv)
      obtain ⟨C, hC⟩ := (isCompact_Icc.image_of_continuousOn hc).bddAbove
      obtain ⟨w, hw, hB⟩ := h C
      rcases le_total w v with h1 | h1
      · exact absurd hB (not_lt.2 (hC ⟨w, ⟨(M.D_sub hw).2, h1⟩, rfl⟩))
      · have h2 : M.r u w ≤ M.r u v :=
          le_of_deriv_nonpos (F := fun y => M.r u y) (F' := fun y => M.lam u y) h1
            (M.r_C1.cont.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => hall y (hv.trans hy.1)))
            (fun y hy => M.r_C1.deriv_v u y (hall y (hv.trans hy.1.le)) (hv.trans_lt hy.1))
            (fun y hy => hb y hy.1.le)
        exact absurd hB (not_lt.2 (h2.trans (hC ⟨v, ⟨hv, le_rfl⟩, rfl⟩)))
    refine ⟨hu, hall, tendsto_atTop.2 (fun B => ?_)⟩
    obtain ⟨w, hw, hB⟩ := h B
    filter_upwards [eventually_ge_atTop w] with y hy
    have hw' : u ≤ w := (M.D_sub hw).2
    refine hB.le.trans ?_
    exact le_of_deriv_nonneg (F := fun y => M.r u y) (F' := fun y => M.lam u y) hy
      (M.r_C1.cont.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => hall y (hw'.trans hy.1)))
      (fun y hy => M.r_C1.deriv_v u y (hall y (hw'.trans hy.1.le)) (hw'.trans_lt hy.1))
      (fun y hy => (hpos y (hw'.trans hy.1.le)).le)

/-- The set of the cones that reach infinity is an interval that starts at the initial cone. -/
theorem reachesInfinity_down (M : DevOm) {u u' : ℝ} (h : M.ReachesInfinity u) (h1 : 1 ≤ u') (h2 : u' ≤ u) :
    M.ReachesInfinity u' := by
  rw [reachesInfinity_iff_sup] at h ⊢
  intro B
  obtain ⟨v, hv, hB⟩ := h B
  have hv' : u ≤ v := (M.D_sub hv).2
  exact ⟨v, M.D_past u v u' v hv h1 h2 (h2.trans hv') le_rfl, hB.trans_le (r_le_ray M hv h1 h2)⟩

/-- So a point lies in the black hole region iff its own outgoing cone does not reach infinity. -/
theorem hasBlackHole_iff (M : DevOm) : M.HasBlackHole ↔ ∃ u0 v0, (u0, v0) ∈ M.D ∧ ¬ M.ReachesInfinity u0 := by
  constructor
  · rintro ⟨u0, v0, h, hB⟩; exact ⟨u0, v0, h, hB u0 le_rfl⟩
  · rintro ⟨u0, v0, h, hB⟩
    exact ⟨u0, v0, h, fun u hu hr => hB (reachesInfinity_down M hr (M.D_sub h).1 hu)⟩

section indep
variable {M M' : DevOm} (d : Data) {S : Development}

/-- the cones that reach infinity, and `γ` on them, are the same for `M` and for the maximal solution without trapped spheres -/
lemma cone_sub (hM : DevOm.HasData M d.ψ) (H : S.IsMaximalOf d.ψ) {u : ℝ} (h : M.ReachesInfinity u) :
    ∀ x v, 1 ≤ x → x ≤ u → x ≤ v → (x, v) ∈ S.D := by
  intro x v h1 h2 h3
  have hx := reachesInfinity_down M h h1 h2
  have hm := hx.2.1 v h3
  refine Trapped.reg_sub hM H hm ?_
  by_contra hcon
  exact (hasBlackHole_of_trapped hm (not_lt.1 hcon)).2 x le_rfl hx

lemma reaches_iff (hM : DevOm.HasData M d.ψ) (hR : M.ContainsRegular d.ψ) (H : S.IsMaximalOf d.ψ) (u : ℝ) :
    M.ReachesInfinity u ↔ (Trapped.toDevOm S).ReachesInfinity u := by
  have hsub : S.D ⊆ M.D := hR S H.normalised H.data
  constructor
  · intro h
    have hc : ∀ v, u ≤ v → (u, v) ∈ S.D := fun v hv => cone_sub d hM H h u v h.1 le_rfl hv
    refine ⟨h.1, hc, h.2.2.congr' ?_⟩
    filter_upwards [eventually_ge_atTop u] with v hv
    exact (Trapped.agree hM H (hc v hv) (h.2.1 v hv)).2.1
  · intro h
    refine ⟨h.1, fun v hv => hsub (h.2.1 v hv), h.2.2.congr' ?_⟩
    filter_upwards [eventually_ge_atTop u] with v hv
    exact (Trapped.agree hM H (h.2.1 v hv) (hsub (h.2.1 v hv))).2.1.symm

/-- Two developments of the same data that contain all solutions without trapped spheres: if one of them has a
black hole region, so has the other one. -/
theorem hasBlackHole_indep (hM : DevOm.HasData M d.ψ) (hR : M.ContainsRegular d.ψ)
    (hM' : DevOm.HasData M' d.ψ) (hR' : M'.ContainsRegular d.ψ) : M.HasBlackHole ↔ M'.HasBlackHole := by
  obtain ⟨S, H⟩ := exists_maximal_development d
  have key : ∀ {N N' : DevOm}, DevOm.HasData N d.ψ → N.ContainsRegular d.ψ → DevOm.HasData N' d.ψ →
      N'.ContainsRegular d.ψ → N.HasBlackHole → N'.HasBlackHole := by
    rintro N N' a b a' b' ⟨u0, v0, h, hB⟩
    have h1 : (u0, u0) ∈ N.D := N.D_past u0 v0 u0 u0 h (N.D_sub h).1 le_rfl le_rfl (N.D_sub h).2
    have h2 : (u0, u0) ∈ S.D := Trapped.reg_sub a H h1 (DevOm.lam_pos_of_centre h1 h1)
    refine ⟨u0, u0, b' S H.normalised H.data h2, fun u hu hr => hB u hu ?_⟩
    rw [reaches_iff d a b H]; rwa [reaches_iff d a' b' H] at hr
  exact ⟨key hM hR hM' hR', key hM' hR' hM hR⟩

/-- Two developments of the same data that contain all solutions without trapped spheres: if null infinity is
complete for one of them, so it is for the other one. -/
theorem nullInfinityComplete_indep (hM : DevOm.HasData M d.ψ) (hR : M.ContainsRegular d.ψ)
    (hM' : DevOm.HasData M' d.ψ) (hR' : M'.ContainsRegular d.ψ) : M.NullInfinityComplete ↔ M'.NullInfinityComplete := by
  obtain ⟨S, H⟩ := exists_maximal_development d
  have key : ∀ {N N' : DevOm}, DevOm.HasData N d.ψ → N.ContainsRegular d.ψ → DevOm.HasData N' d.ψ →
      N'.ContainsRegular d.ψ → N.NullInfinityComplete → N'.NullInfinityComplete := by
    intro N N' a b a' b' hc T
    obtain ⟨u, v0, h1, h2, h3⟩ := hc T
    refine ⟨u, v0, h1, by rw [reaches_iff d a' b' H, ← reaches_iff d a b H]; exact h2, fun v hv => ?_⟩
    refine (h3 v hv).trans_eq (intervalIntegral.integral_congr (fun x hx => ?_))
    rw [uIcc_of_le h2.1] at hx
    have hxv : x < v := hx.2.trans_lt (h1.trans_le hv)
    have hS : (x, v) ∈ S.D := cone_sub d a H h2 x v hx.1 hx.2 hxv.le
    have hN : (x, v) ∈ N.D := b S H.normalised H.data hS
    have hN' : (x, v) ∈ N'.D := b' S H.normalised H.data hS
    obtain ⟨p1, a1, a2, a3, a4, -⟩ := Trapped.agree a H hS hN
    obtain ⟨p2, b1, b2, b3, b4, -⟩ := Trapped.agree a' H hS hN'
    have e1 := DevOm.f_eq hN hxv
    have e2 := DevOm.f_eq hN' hxv
    rw [a1, a2, a3, a4] at e1
    rw [b1, b2, b3, b4] at e2
    have hO := N.Om2_pos x v hN
    have hO' := N'.Om2_pos x v hN'
    have e3 : -4 * S.lam x v * S.nu x v / N.Om2 x v = -4 * S.lam x v * S.nu x v / N'.Om2 x v := e1.symm.trans e2
    have hk : -4 * S.lam x v * S.nu x v ≠ 0 := by
      have := S.lam_pos x v hS; have := S.nu_neg x v hS
      nlinarith [mul_pos (S.lam_pos x v hS) (neg_pos.2 (S.nu_neg x v hS))]
    have e4 : N.Om2 x v = N'.Om2 x v := by
      rw [div_eq_div_iff hO.ne' hO'.ne'] at e3
      exact (mul_left_cancel₀ hk e3).symm
    show N.Om2 x v / (4 * N.lam x v) = N'.Om2 x v / (4 * N'.lam x v)
    rw [e4, a3, b3]
  exact ⟨key hM hR hM' hR', key hM' hR' hM hR⟩

end indep

/-! ### Christodoulou's condition -/

variable {M : DevOm}

/-- The affine length, between the cones `C_{u1}` and `C_u`, of the ingoing radial null geodesic on the ray
`v = const` that starts with the tangent `∂_u` on `C_{u1}`. -/
def affLen (M : DevOm) (u1 u v : ℝ) : ℝ := ∫ x in u1..u, M.Om2 x v / M.Om2 u1 v

/-- Christodoulou's condition for a complete null infinity: for every cone `C_{u1}` that reaches infinity, the
affine length (`affLen`) of the part of the ray `v = const` that begins on `C_{u1}` and lies in the past of null
infinity tends to infinity as `v → ∞`. (If no cone reaches infinity, the condition holds trivially.) -/
def ChristodoulouComplete (M : DevOm) : Prop := ∀ u1, M.ReachesInfinity u1 → ∀ L : ℝ, ∃ v0, ∀ v, v0 ≤ v →
  ∃ u, u1 ≤ u ∧ u < v ∧ (u, v) ∈ M.D ∧ (∃ w, u ≤ w ∧ M.ReachesInfinity w) ∧ L < M.affLen u1 u v

/-- In a naked singularity these affine lengths are bounded. -/
theorem NakedSingularity.affLen_bdd {us : ℝ} (h : DevOm.NakedSingularity M us) {u1 : ℝ} (h1 : 1 ≤ u1) (h2 : u1 < us) :
    ∃ L : ℝ, ∀ u v, u1 ≤ u → u < us → u < v → u1 + 1 ≤ v → M.affLen u1 u v ≤ L := by
  obtain ⟨S, hS⟩ : ∃ S, S = M.toDev (lam_pos_off h) := ⟨_, rfl⟩
  have hN : S.NakedSingularity us := by rw [hS]; exact toDevelopment h
  have hg : ∀ {u v : ℝ}, 1 ≤ u → u < us → u < v → M.Om2 u v = 4 * S.lam u v * S.gamma u v := fun {u v} a b c => by
    have hD := mem_domain h a b c.le
    have e := gamma_eq h hD c
    have hl := (lam_pos_off h u v hD c).ne'
    have e2 : S.lam u v = M.lam u v := by rw [hS]; rfl
    rw [e2, hS, e]; field_simp
  obtain ⟨T, hT⟩ := hN.bondi
  have hmem : ∀ {u v : ℝ}, 1 ≤ u → u < us → u ≤ v → (u, v) ∈ S.D := fun a b c => NakedAux.nakedMem hN a b c
  have hgpos : ∀ {u v : ℝ}, 1 ≤ u → u < us → u < v → 0 < S.gamma u v := fun a b c =>
    (neg_pos.2 (S.nu_neg _ _ (hmem a b c.le))).trans_le (NakedAux.nu_le_gamma S (hmem a b c.le) c)
  have hc0 : 0 < S.gamma u1 (u1 + 1) := hgpos h1 h2 (lt_add_one u1)
  refine ⟨T / S.gamma u1 (u1 + 1), fun u v a b c d => ?_⟩
  have hu : 1 ≤ u := h1.trans a
  have hi1 := NakedAux.gammaInt hN hu b c
  have hsub : Icc u1 u ⊆ Icc 1 u := Icc_subset_Icc_left h1
  have hi2 : IntervalIntegrable (fun x => S.gamma x v) volume u1 u :=
    hi1.mono_set (by rw [uIcc_of_le a, uIcc_of_le hu]; exact hsub)
  have hi3 : IntervalIntegrable (fun x => S.gamma x v) volume 1 u1 :=
    hi1.mono_set (by rw [uIcc_of_le h1, uIcc_of_le hu]; exact Icc_subset_Icc_right a)
  have hsplit := intervalIntegral.integral_add_adjacent_intervals hi3 hi2
  have hnn : 0 ≤ ∫ x in (1 : ℝ)..u1, S.gamma x v := intervalIntegral.integral_nonneg h1 (fun x hx =>
    (hgpos hx.1 (hx.2.trans_lt h2) (hx.2.trans_lt (a.trans_lt c))).le)
  have hTuv := hT u v hu b c
  have hlam : ∀ x ∈ Icc u1 u, S.lam x v ≤ S.lam u1 v := fun x hx => by
    have hx1 : 1 ≤ x := h1.trans hx.1
    have hxs : x < us := hx.2.trans_lt b
    have hxv : x < v := hx.2.trans_lt c
    refine le_of_deriv_nonpos (F := fun y => S.lam y v) (F' := fun y => S.lam_u y v) hx.1
      ((Development.contOn_ray S.lam_C1.cont (hmem hx1 hxs hxv.le)).mono (Icc_subset_Icc_left h1))
      (fun y hy => S.lam_C1.deriv_u y v (hmem (h1.trans hy.1.le) (hy.2.trans hxs) (hy.2.trans hxv).le)
        (h1.trans_lt hy.1) (hy.2.trans hxv)) (fun y hy => ?_)
    have hy1 : 1 ≤ y := h1.trans hy.1.le
    have hyv : y < v := hy.2.trans hxv
    have hD := hmem hy1 (hy.2.trans hxs) hyv.le
    rw [S.eq_lam y v hD (h1.trans_lt hy.1) hyv]
    have k1 := NakedAux.m_nonneg S hD
    have k2 := Development.r_pos hD hyv
    have k3 : 0 < 1 - 2 * S.m y v / S.r y v := by have := S.mu_lt y v hD hyv; linarith
    have k4 := S.lam_pos y v hD
    have k5 := S.nu_neg y v hD
    exact mul_nonpos_of_nonneg_of_nonpos (by positivity) k5.le
  have hu1v : u1 < v := a.trans_lt c
  have hstep : M.affLen u1 u v ≤ ∫ x in u1..u, S.gamma x v / S.gamma u1 (u1 + 1) := by
    refine intervalIntegral.integral_mono_on a ?_ (hi2.div_const _) (fun x hx => ?_)
    · have hcO : ContinuousOn (fun x => M.Om2 x v) (Icc 1 u) := by
        have hD : (u, v) ∈ S.D := hmem hu b c.le
        have e : S.D = M.D := by rw [hS]; rfl
        exact Development.contOn_ray (S := S) (by rw [e]; exact M.Om2_cont) hD
      exact ((hcO.mono hsub).div_const _).intervalIntegrable_of_Icc a
    · have hx1 : 1 ≤ x := h1.trans hx.1
      have hxs : x < us := hx.2.trans_lt b
      have hxv : x < v := hx.2.trans_lt c
      rw [hg hx1 hxs hxv, hg h1 h2 hu1v]
      have g1 := hgpos hx1 hxs hxv
      have g2 := hgpos h1 h2 hu1v
      have l1 := S.lam_pos u1 v (hmem h1 h2 hu1v.le)
      have l2 := S.lam_pos x v (hmem hx1 hxs hxv.le)
      have g3 : S.gamma u1 (u1 + 1) ≤ S.gamma u1 v := NakedAux.gamma_mono S (hmem h1 h2 hu1v.le) (lt_add_one u1) d
      rw [div_le_div_iff₀ (by positivity) hc0]
      have k := mul_le_mul (hlam x hx) g3 hc0.le l1.le
      nlinarith [mul_le_mul_of_nonneg_left k g1.le]
  rw [intervalIntegral.integral_div] at hstep
  exact hstep.trans (div_le_div_of_nonneg_right (by linarith) hc0.le)

/-- For a complete solution with asymptotically flat data these affine lengths tend to infinity. -/
theorem affLen_unbounded (M : DevOm) (hc : M.IngoingComplete) (hn : ∀ v, 1 ≤ v → M.lam 1 v = 1 / 2) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + M.r 1 v) ^ ω * |M.P 1 v| ≤ I ∧ (1 + M.r 1 v) ^ (ω + 1) * |M.P_v 1 v| ≤ I)
    {u1 : ℝ} (h1 : 1 ≤ u1) (L : ℝ) :
    ∃ u v0, u1 < u ∧ u < v0 ∧ M.ReachesInfinity u ∧ ∀ v, v0 ≤ v → L < M.affLen u1 u v := by
  obtain ⟨T, hr, hm, -, hl, hnu, hP, -, hPv, -⟩ := (M.toC1 hc).exists_sol
  obtain ⟨Mb, p, -, -, hM, hr1, -, -⟩ := data_pack (M.toC1 hc) hn hω hA T hr hl hP hPv
  have hR : T.RInf := T.rInf_of_gap gStar_pos (gap T) hM (tendsto_r_one hr1)
  have hOm : ∀ {x v : ℝ}, 1 ≤ x → x < v → M.Om2 x v = 4 * T.lam x v * T.ga x v := fun {x v} hx hxv => by
    have hD : (x, v) ∈ M.D := by rw [D_eq hc]; exact ⟨hx, hxv.le⟩
    have e1 : T.ga x v = -M.nu x v / (1 - 2 * M.mass x v / M.r x v) := by
      have : T.ga x v = -T.nu x v / (1 - 2 * T.m x v / T.r x v) := rfl
      rw [this, hr, hm, hnu]; rfl
    have e2 : T.lam x v = M.lam x v := by rw [hl]; rfl
    have k1 := (M.Om2_pos x v hD).ne'
    have k2 : M.nu x v ≠ 0 := ((M.toC1 hc).nu_neg x v hx hxv.le).ne
    have k3 : M.lam x v ≠ 0 := ((M.toC1 hc).lam_pos x v hx hxv.le).ne'
    rw [e1, e2, f_eq hD hxv]; field_simp
  obtain ⟨C1, hC1⟩ := T.ga_bdd gStar_pos (gap T) hM u1
  have hC1p : 0 < C1 := (T.ga_pos h1 (lt_add_one u1)).trans_le (hC1 u1 (u1 + 1) h1 le_rfl (lt_add_one u1))
  obtain ⟨u, v0, a, b, c⟩ := T.bondi_unbounded gStar_pos (gap T) hM hR (2 * C1 * |L| + C1 * (u1 - 1))
  have hint : ∀ {s t v : ℝ}, 1 ≤ s → s ≤ t → t < v → IntervalIntegrable (fun x => T.ga x v) volume s t :=
    fun {s t v} hs hst htv => ((contOn_u' T.cont_ga v).mono
      (fun x (hx : x ∈ Icc s t) => ⟨hs.trans hx.1, hx.2.trans_lt htv⟩)).intervalIntegrable_of_Icc hst
  have hle1 : ∀ {t v : ℝ}, 1 ≤ t → t ≤ u1 → t < v → ∫ x in (1 : ℝ)..t, T.ga x v ≤ C1 * (u1 - 1) := fun {t v} ht htu htv => by
    have e : ∫ x in (1 : ℝ)..t, T.ga x v ≤ ∫ _x in (1 : ℝ)..t, C1 :=
      intervalIntegral.integral_mono_on ht (hint le_rfl ht htv) (by simp)
        (fun x hx => hC1 x v hx.1 (hx.2.trans htu) (hx.2.trans_lt htv))
    rw [intervalIntegral.integral_const, smul_eq_mul] at e
    nlinarith
  have hu1u : u1 < u := by
    by_contra hcon
    have e1 := c v0 le_rfl
    have e2 := hle1 a.le (not_lt.1 hcon) b
    have e3 : 0 ≤ 2 * C1 * |L| := by positivity
    linarith
  -- `∂_v r` changes by a factor `≥ 1/2` between `C_{u1}` and `C_u`, for large `v`
  obtain ⟨C2, hC2⟩ := T.ga_bdd gStar_pos (gap T) hM u
  have hC2p : 0 < C2 := (T.ga_pos a.le (lt_add_one u)).trans_le (hC2 u (u + 1) a.le le_rfl (lt_add_one u))
  have hMb : 0 ≤ Mb := (T.m_nonneg le_rfl le_rfl).trans (hM 1 1 le_rfl le_rfl)
  obtain ⟨κ, hκ⟩ : ∃ κ, κ = 1 / (2 * (u - u1)) := ⟨_, rfl⟩
  have hdu : 0 < u - u1 := by linarith
  have hκp : 0 < κ := by rw [hκ]; positivity
  have hκ2 : κ * (u - u1) = 1 / 2 := by rw [hκ]; field_simp
  have hgs := gStar_pos
  obtain ⟨v1, hv1⟩ := eventually_atTop.1 ((hR u a.le).eventually_ge_atTop (max 1 (2 * Mb * C2 / (gStar * κ))))
  have hlam : ∀ v, max v0 v1 ≤ v → ∀ x ∈ Icc u1 u, T.lam u1 v / 2 ≤ T.lam x v := by
    intro v hv x hx
    have huv : u < v := b.trans_le ((le_max_left _ _).trans hv)
    have hRv := hv1 v ((le_max_right _ _).trans hv)
    have hR1 : 1 ≤ T.r u v := (le_max_left _ _).trans hRv
    have hR2 : 2 * Mb * C2 / (gStar * κ) ≤ T.r u v := (le_max_right _ _).trans hRv
    have hx1 : 1 ≤ x := h1.trans hx.1
    have hL0 := T.lam_pos u1 v h1 (hu1u.trans huv).le
    have e := le_of_deriv_nonneg (F := fun y => T.lam y v + κ * T.lam u1 v * y)
      (F' := fun y => qOf (T.r y v) (T.m y v) * T.lam y v * T.nu y v + κ * T.lam u1 v * 1) hx.1
      (((contOn_u T.cont_lam v).mono (fun y (hy : y ∈ Icc u1 x) => ⟨h1.trans hy.1, hy.2.trans (hx.2.trans huv.le)⟩)).add
        (continuousOn_const.mul continuousOn_id))
      (fun y hy => (T.lam_u y v (h1.trans_lt hy.1) (hy.2.trans_le (hx.2.trans huv.le))).add
        ((hasDerivAt_id y).const_mul _))
      (fun y hy => by
        have hy1 : 1 ≤ y := h1.trans hy.1.le
        have hyu : y ≤ u := hy.2.le.trans hx.2
        have hyv : y < v := hyu.trans_lt huv
        have q0 := T.q_nonneg hy1 hyv
        have n1 : -T.nu y v ≤ C2 := (T.neg_nu_le_ga hy1 hyv).trans (hC2 y v hy1 hyu hyv)
        have n0 := T.nu_neg y v hy1 hyv.le
        have l0 := T.lam_pos y v hy1 hyv.le
        have l1 := T.lam_anti_u h1 hy.1.le hyv.le
        have r1 : T.r u v ≤ T.r y v := T.r_le_u hy1 hyu huv.le
        have f1 := gap T y v hy1 hyv
        have m1 := hM y v hy1 hyv.le
        have m0 := T.m_nonneg hy1 hyv.le
        have hrp : 0 < T.r y v := by linarith
        have q1 : T.q y v * C2 ≤ κ := by
          have e1 : T.q y v ≤ 2 * Mb / (gStar * T.r u v) := by
            rw [T.q_eq]; unfold Sol.mu
            rw [div_div, div_le_div_iff₀ (by positivity [hgs.trans_le f1]) (by positivity)]
            have k1 : gStar * T.r u v ≤ T.f y v * T.r y v := mul_le_mul f1 r1 (by linarith) (hgs.le.trans f1)
            have k2 : T.f y v * T.r y v ≤ T.r y v * (T.f y v * T.r y v) :=
              le_mul_of_one_le_left (by nlinarith [hgs.trans_le f1]) (hR1.trans r1)
            have k3 : 2 * T.m y v * (gStar * T.r u v) ≤ 2 * Mb * (gStar * T.r u v) :=
              mul_le_mul_of_nonneg_right (by linarith) (by positivity)
            have k4 : 2 * Mb * (gStar * T.r u v) ≤ 2 * Mb * (T.r y v * (T.f y v * T.r y v)) :=
              mul_le_mul_of_nonneg_left (k1.trans k2) (by linarith)
            linarith
          have e2 : 2 * Mb / (gStar * T.r u v) * C2 ≤ κ := by
            have hRp : 0 < T.r u v := by linarith
            rw [div_le_iff₀ (by positivity)] at hR2
            rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
            linarith
          exact (mul_le_mul_of_nonneg_right e1 hC2p.le).trans e2
        have q2 : T.q y v * (-T.nu y v) ≤ κ := (mul_le_mul_of_nonneg_left n1 q0).trans q1
        have q3 : T.q y v * (-T.nu y v) * T.lam y v ≤ κ * T.lam u1 v := mul_le_mul q2 l1 l0.le hκp.le
        show 0 ≤ T.q y v * T.lam y v * T.nu y v + κ * T.lam u1 v * 1
        nlinarith)
    have e' : T.lam u1 v + κ * T.lam u1 v * u1 ≤ T.lam x v + κ * T.lam u1 v * x := e
    have e3 : κ * T.lam u1 v * (x - u1) ≤ κ * T.lam u1 v * (u - u1) :=
      mul_le_mul_of_nonneg_left (by linarith [hx.2]) (by positivity)
    have e4 : κ * T.lam u1 v * (u - u1) = T.lam u1 v / 2 := by
      rw [mul_right_comm, hκ2]; ring
    nlinarith
  refine ⟨u, max v0 v1, hu1u, b.trans_le (le_max_left _ _), ⟨a.le, fun v hv => by rw [D_eq hc]; exact ⟨a.le, hv⟩, ?_⟩,
    fun v hv => ?_⟩
  · have := hR u a.le; rw [hr] at this; exact this
  have huv : u < v := b.trans_le ((le_max_left _ _).trans hv)
  have hB := c v ((le_max_left _ _).trans hv)
  have hsplit := intervalIntegral.integral_add_adjacent_intervals (hint le_rfl h1 (hu1u.trans huv)) (hint h1 hu1u.le huv)
  have hB1 := hle1 h1 le_rfl (hu1u.trans huv)
  have hmain : (∫ x in u1..u, T.ga x v / (2 * C1)) ≤ M.affLen u1 u v := by
    refine intervalIntegral.integral_mono_on hu1u.le ((hint h1 hu1u.le huv).div_const _) ?_ (fun x hx => ?_)
    · have hcO : ContinuousOn (fun x => M.Om2 x v) (Icc u1 u) :=
        M.Om2_cont.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop)
          (fun x hx => by rw [D_eq hc]; exact ⟨h1.trans hx.1, (hx.2.trans_lt huv).le⟩)
      exact (hcO.div_const _).intervalIntegrable_of_Icc hu1u.le
    · have hx1 : 1 ≤ x := h1.trans hx.1
      have hxv : x < v := hx.2.trans_lt huv
      rw [hOm hx1 hxv, hOm h1 (hu1u.trans huv)]
      have g1 := T.ga_pos hx1 hxv
      have g2 := T.ga_pos h1 (hu1u.trans huv)
      have g3 := hC1 u1 v h1 le_rfl (hu1u.trans huv)
      have l1 := T.lam_pos u1 v h1 (hu1u.trans huv).le
      have l2 := hlam v hv x hx
      rw [div_le_div_iff₀ (by positivity) (by positivity)]
      have k := mul_le_mul l2 g3 g2.le (by linarith : (0:ℝ) ≤ T.lam x v)
      nlinarith [mul_le_mul_of_nonneg_left k g1.le]
  rw [intervalIntegral.integral_div] at hmain
  refine (le_abs_self L).trans_lt (lt_of_lt_of_le ?_ hmain)
  rw [lt_div_iff₀ (by positivity)]
  linarith

/-- **Null infinity of a complete solution is complete in the sense of Christodoulou.** Hypotheses as in
`complete_null_infinity`. So `NullInfinityComplete` agrees with Christodoulou's condition for these solutions. -/
theorem christodoulou_of_complete (M : DevOm) (hc : M.IngoingComplete) (hn : ∀ v, 1 ≤ v → M.lam 1 v = 1 / 2) {ω : ℝ}
    (hω : 1 / 2 < ω) (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + M.r 1 v) ^ ω * |M.P 1 v| ≤ I ∧ (1 + M.r 1 v) ^ (ω + 1) * |M.P_v 1 v| ≤ I) :
    M.NullInfinityComplete ∧ M.ChristodoulouComplete := by
  refine ⟨(M.complete_null_infinity hc hn hω hA).2.2, fun u1 h1 L => ?_⟩
  obtain ⟨u, v0, a, b, hI, hL⟩ := M.affLen_unbounded hc hn hω hA h1.1 L
  exact ⟨v0, fun v hv => ⟨u, a.le, b.trans_le hv, hI.2.1 v (b.le.trans hv), ⟨u, le_rfl, hI⟩, hL v hv⟩⟩

/-- **Null infinity of a naked singularity is incomplete in the sense of Christodoulou.** So `NullInfinityComplete`
agrees with that condition for these solutions. The condition fails for every cone `C_{u1}`: the affine lengths of
all ingoing radial null geodesics that start with the tangent `∂_u` on `C_{u1}`, at `v ≥ u1 + 1`, have a common bound. -/
theorem NakedSingularity.not_christodoulou {us : ℝ} (h : DevOm.NakedSingularity M us) :
    ¬ M.NullInfinityComplete ∧ ¬ M.ChristodoulouComplete ∧
      ∀ u1, 1 ≤ u1 → u1 < us → ∃ L : ℝ, ∀ u v, u1 ≤ u → u < v → u1 + 1 ≤ v → (u, v) ∈ M.D → M.affLen u1 u v ≤ L := by
  have key : ∀ u1, 1 ≤ u1 → u1 < us → ∃ L : ℝ, ∀ u v, u1 ≤ u → u < v → u1 + 1 ≤ v → (u, v) ∈ M.D → M.affLen u1 u v ≤ L := by
    intro u1 h1 h2
    obtain ⟨L, hL⟩ := h.affLen_bdd h1 h2
    exact ⟨L, fun u v a b c hD => hL u v a (by rw [h.domain] at hD; exact hD.2.1) b c⟩
  refine ⟨h.null_infinity_incomplete, fun hC => ?_, key⟩
  obtain ⟨L, hL⟩ := key 1 le_rfl h.one_lt
  obtain ⟨v0, hv0⟩ := hC 1 (h.reachesInfinity le_rfl h.one_lt) L
  obtain ⟨u, a, b, hD, -, hlt⟩ := hv0 (max v0 (1 + 1)) (le_max_left _ _)
  exact absurd (hL u _ a b (le_max_right _ _) hD) (not_le.2 hlt)

end DevOm
end ScalarCollapse
