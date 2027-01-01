import ScalarCollapse.CauchyAux

/-!
# The region between `Σ` and the outgoing cone from its centre lies in the domain
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

/-- `r` is large and `m` is bounded at a point of `{u ≤ 0, v ≥ V}`, if `∂_v r ≥ 0` on its past. -/
private lemma strip_key (S : CauchyDev) {ω K s0 V : ℝ} (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hS : S.SigmaB ω K s0) (hV : s0 + 10 * K ^ 4 ≤ V) (h0V : (0, V) ∈ S.D)
    (hr : 20 * K ^ 3 ≤ S.r 0 V) {u v : ℝ} (hp : (u, v) ∈ S.D) (hu : u ≤ 0) (hv : V ≤ v)
    (hl : ∀ x y, (x, y) ∈ E → x ≤ u → y ≤ v → 0 ≤ S.lam x y) :
    20 * K ^ 3 ≤ S.r u v ∧ S.m u v ≤ K := by
  have hK0 : 0 < K := by linarith
  have hK4 : 0 < K ^ 4 := by positivity
  have huv : 0 ≤ u + v := (S.D_sub hp).1
  have hV0 : 0 < V := by linarith
  have hnu : ∀ x y, (x, y) ∈ S.D → V ≤ y → S.nu x y < 0 := by
    intro x y hxy hy
    refine S.nu_neg_of_init hxy ?_
    have h1 := hS.nu_ge y (by linarith)
    have h2 : 0 < 1 / K := by positivity
    linarith
  have hrS : ∀ s, V ≤ s → 20 * K ^ 3 ≤ S.r (-s) s := by
    intro s hs
    refine le_trans ?_ (hS.r_ge s (by linarith))
    have h1 : 10 * K ^ 4 ≤ s - s0 := by linarith
    have h2 : 2 / K * (10 * K ^ 4) ≤ 2 / K * (s - s0) := by gcongr
    refine le_trans (le_of_eq ?_) h2
    field_simp
    ring
  -- along the outgoing ray
  have hrv : ∀ y0, V ≤ y0 → y0 ≤ v → 0 ≤ u + y0 → S.r u y0 ≤ S.r u v := by
    intro y0 hy0 hy0v h0
    have hmem : ∀ y ∈ Icc y0 v, (u, y) ∈ S.D := fun y hy =>
      S.mem_v hp h0 (by linarith) hy
    exact le_of_deriv_nonneg (F := fun y => S.r u y) (F' := fun y => S.lam u y) hy0v
      (S.cont_line_v S.r_C1.cont hp h0 (by linarith))
      (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1])
        (by linarith [hy.1]))
      (fun y hy => hl u y (S.D_sub (hmem y ⟨hy.1.le, hy.2.le⟩)) le_rfl hy.2.le)
  constructor
  · rcases le_total (-V) u with h1 | h1
    · have h2 := hrv V le_rfl hv (by linarith)
      have h3 : S.r 0 V ≤ S.r u V := by
        have h0 : 0 ≤ u + V := by linarith
        exact le_of_deriv_nonpos (F := fun x => S.r x V) (F' := fun x => S.nu x V) hu
          (S.cont_line_u S.r_C1.cont h0V h0)
          (fun x hx => S.r_C1.deriv_u x V (S.mem_u h0V h0 ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1])
            (by linarith [hx.2]))
          (fun x hx => (hnu x V (S.mem_u h0V h0 ⟨hx.1.le, hx.2.le⟩) le_rfl).le)
      linarith
    · have h2 := hrv (-u) (by linarith) (by linarith) (by linarith)
      have h3 := hrS (-u) (by linarith)
      rw [neg_neg] at h3
      linarith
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

private lemma gap_of_bounds {K r m : ℝ} (hK : 1 ≤ K) (hr : 20 * K ^ 3 ≤ r) (hm : m ≤ K) :
    9 / 10 ≤ 1 - 2 * m / r := by
  have h1 : K ≤ K ^ 3 := by nlinarith [sq_nonneg (K - 1), mul_self_nonneg K]
  have hr0 : 0 < r := by linarith
  have h2 : 2 * m / r ≤ 1 / 10 := by
    rw [div_le_iff₀ hr0]
    linarith
  linarith

/-- If the past of a sphere `(0, V)` with large radius is good, then the whole region between `Σ`
and the cone `{u = 0}` is good, and there are bounds on its part `{v ≥ V}`. -/
theorem strip (S : CauchyDev) (hmax : S.Maximal) {ω K s0 V : ℝ} (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hS : S.SigmaB ω K s0) (hV : s0 + 10 * K ^ 4 ≤ V) (hG : S.Good 0 V)
    (hr : 20 * K ^ 3 ≤ S.r 0 V) :
    (∀ v, 0 ≤ v → S.Good 0 v) ∧ ∀ u v, V ≤ v → -v ≤ u → u ≤ 0 →
      S.nu u v < 0 ∧ 20 * K ^ 3 ≤ S.r u v ∧ 0 ≤ S.m u v ∧ S.m u v ≤ K ∧
      9 / 10 ≤ 1 - 2 * S.m u v / S.r u v := by
  have hK0 : 0 < K := by linarith
  have hK4 : 0 < K ^ 4 := by positivity
  have hV0 : 0 < V := by linarith
  have h0V : (0, V) ∈ S.D := (hG 0 V ⟨by show 0 ≤ 0 + V; linarith, hV0.le⟩ le_rfl le_rfl).1
  -- all points of `{u ≤ 0}` are good
  have hall : ∀ u v, (u, v) ∈ E → u ≤ 0 → (u, v) ∈ S.D ∧ 0 < S.lam u v := by
    intro u v huv hu
    by_contra hnot
    obtain ⟨u1, v1, h1E, hu1, hv1, h1A, h1p⟩ := exists_first
      (A := S.D ∩ {p | 0 < S.lam p.1 p.2}) (fun p hp _ => S.lamPos_open p hp) huv hnot
    have hu10 : u1 ≤ 0 := hu1.trans hu
    have e1 : 0 ≤ u1 + v1 := h1E.1
    have hV1 : V < v1 := by
      by_contra h
      push Not at h
      exact h1A (hG u1 v1 h1E hu10 h)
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
    -- `∂_v r ≥ 0` at the point, by continuity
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
        rw [h2, h3]
        exact hl0
      · exact (h1p x y hxy hx hy h).2.le
    obtain ⟨h2, h3⟩ := strip_key S hK hs0 hS hV h0V hr hD hu10 hV1.le hpast
    have h4 := gap_of_bounds hK h2 h3
    have hr1 : 0 < S.r u1 v1 := lt_of_lt_of_le (by positivity) h2
    have h5 := S.f_eq (u := u1) (v := v1) hr1.ne'
    refine h1A ⟨hD, lt_of_le_of_ne hl0 (fun h => ?_)⟩
    rw [h5, ← h] at h4
    norm_num at h4
  refine ⟨fun v _ x y hxy hx _ => hall x y hxy hx, fun u v hv hu hu0 => ?_⟩
  have hv0 : 0 < v := by linarith
  have hE : (u, v) ∈ E := ⟨by show 0 ≤ u + v; linarith, by show u ≤ v; linarith⟩
  have hD : (u, v) ∈ S.D := (hall u v hE hu0).1
  obtain ⟨h2, h3⟩ := strip_key S hK hs0 hS hV h0V hr hD hu0 hv
    (fun x y hxy hx _ => (hall x y hxy (hx.trans hu0)).2.le)
  refine ⟨?_, h2, ?_, h3, gap_of_bounds hK h2 h3⟩
  · refine S.nu_neg_of_init hD ?_
    have h4 := hS.nu_ge v (by linarith)
    have h5 : 0 < 1 / K := by positivity
    linarith
  · -- `m(u,v) ≥ m(0,v) ≥ m(0,0) = 0`
    have h0v : (0, v) ∈ S.D := (hall 0 v ⟨by show 0 ≤ 0 + v; linarith, hv0.le⟩ le_rfl).1
    have hmem : ∀ x ∈ Icc u 0, (x, v) ∈ S.D := fun x hx => S.mem_u h0v (by linarith) hx
    have h4 : S.m 0 v ≤ S.m u v := le_of_deriv_nonpos (F := fun x => S.m x v) hu0
      (S.cont_line_u S.m_C1E.cont h0v (by linarith))
      (fun x hx => S.m_u (hmem x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1]) (by linarith [hx.2]))
      (fun x hx => by
        have e1 := (hall x v (S.D_sub (hmem x ⟨hx.1.le, hx.2.le⟩)) hx.2.le).2
        have e2 := S.Om_pos x v (hmem x ⟨hx.1.le, hx.2.le⟩)
        have : 0 ≤ 2 * S.r x v ^ 2 * S.lam x v * S.φu x v ^ 2 / S.Om x v := by positivity
        linarith)
    have hmem2 : ∀ y ∈ Icc 0 v, ((0 : ℝ), y) ∈ S.D := fun y hy => S.mem_v h0v (by linarith) le_rfl hy
    have h5 : S.m 0 0 ≤ S.m 0 v := le_of_deriv_nonneg (F := fun y => S.m 0 y) hv0.le
      (S.cont_line_v S.m_C1E.cont h0v (by linarith) le_rfl)
      (fun y hy => S.m_v (hmem2 y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1]) hy.1)
      (fun y hy => by
        have e1 := S.nu_neg_off (hmem2 y ⟨hy.1.le, hy.2.le⟩) le_rfl hy.1
        have e2 := S.Om_pos 0 y (hmem2 y ⟨hy.1.le, hy.2.le⟩)
        have : 0 ≤ 2 * S.r 0 y ^ 2 * (-S.nu 0 y) * S.φv 0 y ^ 2 / S.Om 0 y := by
          have : 0 < -S.nu 0 y := by linarith
          positivity
        have e3 : -(2 * S.r 0 y ^ 2 * S.nu 0 y * S.φv 0 y ^ 2 / S.Om 0 y) =
          2 * S.r 0 y ^ 2 * (-S.nu 0 y) * S.φv 0 y ^ 2 / S.Om 0 y := by ring
        rw [e3]
        exact this)
    have h6 : S.m 0 0 = 0 := by
      unfold m
      rw [S.r_centre 0 (hmem2 0 ⟨le_rfl, hv0.le⟩)]
      ring
    linarith

end CauchyDev

end ScalarCollapse
