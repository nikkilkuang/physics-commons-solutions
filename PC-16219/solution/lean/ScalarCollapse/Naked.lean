import ScalarCollapse.CriticalMain

/-!
# What a naked singularity in the sense of `Development.NakedSingularity` is

A `NakedSingularity` is not complete, and no larger development contains it: near a regular point of
the centre `2m/r³` is bounded, so `(us, us)` cannot be added. The centre ends after finite proper
time, the last cone `u = us` reaches infinity, and the outgoing cones are complete. Also: the
supremum in the theorem about critical solutions is positive and not attained, and data with
`1 - 2m/r < g_*` at one point of the initial cone are not complete.

Written by the referee of `reviews/review48_lean_critical_statement.md`; the last part (names in dot notation) was added.
-/

open Set Filter Topology MeasureTheory

set_option linter.unusedVariables false
set_option maxHeartbeats 1000000
noncomputable section

namespace ScalarCollapse
namespace NakedAux

/-- One cone, functions of `y = v`: if `|∂_r α| ≤ A` then `|r (α - φ)| ≤ A r²/2`. -/
lemma g_le {r l P Pv lv q : ℝ → ℝ} {a b A : ℝ} (hab : a ≤ b)
    (cr : ContinuousOn r (Icc a b)) (cl : ContinuousOn l (Icc a b))
    (cP : ContinuousOn P (Icc a b)) (cq : ContinuousOn q (Icc a b))
    (r0 : r a = 0) (q0 : q a = 0) (lp : ∀ y ∈ Icc a b, 0 < l y)
    (rp : ∀ y ∈ Ioo a b, 0 < r y)
    (dr : ∀ y ∈ Ioo a b, HasDerivAt r (l y) y) (dl : ∀ y ∈ Ioo a b, HasDerivAt l (lv y) y)
    (dP : ∀ y ∈ Ioo a b, HasDerivAt P (Pv y) y) (dq : ∀ y ∈ Ioo a b, HasDerivAt q (P y) y)
    (ha : ∀ y ∈ Ioo a b, |(Pv y * l y - P y * lv y) / l y ^ 3| ≤ A) :
    |P b * r b / l b - q b| ≤ A * r b ^ 2 / 2 := by
  have hgc : ContinuousOn (fun y => P y * r y / l y - q y) (Icc a b) :=
    ((cP.mul cr).div cl (fun y hy => (lp y hy).ne')).sub cq
  have hgd : ∀ y ∈ Ioo a b, HasDerivAt (fun y => P y * r y / l y - q y)
      (r y * l y * ((Pv y * l y - P y * lv y) / l y ^ 3)) y := by
    intro y hy
    have hl := (lp y ⟨hy.1.le, hy.2.le⟩).ne'
    refine ((((dP y hy).fun_mul (dr y hy)).fun_div (dl y hy) hl).fun_sub (dq y hy)).congr_deriv ?_
    field_simp
    ring
  have hr2c : ContinuousOn (fun y => A * r y ^ 2 / 2) (Icc a b) :=
    (continuousOn_const.mul (cr.pow 2)).div_const 2
  have hr2d : ∀ y ∈ Ioo a b, HasDerivAt (fun y => A * r y ^ 2 / 2) (A * r y * l y) y := by
    intro y hy
    refine ((((dr y hy).fun_pow 2).const_mul A).div_const 2).congr_deriv ?_
    push_cast
    ring
  have e1 := le_of_deriv_nonpos hab (hgc.sub hr2c)
    (fun y hy => (hgd y hy).fun_sub (hr2d y hy))
    (fun y hy => by
      have h1 := (abs_le.1 (ha y hy)).2
      have h2 := mul_pos (rp y hy) (lp y ⟨hy.1.le, hy.2.le⟩)
      have h3 := mul_le_mul_of_nonneg_left h1 h2.le
      linarith)
  have e2 := le_of_deriv_nonpos hab (hgc.neg.sub hr2c)
    (fun y hy => (hgd y hy).fun_neg.fun_sub (hr2d y hy))
    (fun y hy => by
      have h1 := (abs_le.1 (ha y hy)).1
      have h2 := mul_pos (rp y hy) (lp y ⟨hy.1.le, hy.2.le⟩)
      have h3 := mul_le_mul_of_nonneg_left h1 h2.le
      linarith)
  simp only [r0, q0, Pi.sub_apply, Pi.neg_apply] at e1 e2
  norm_num at e1 e2
  rw [abs_le]
  constructor <;> linarith

/-- One cone: integration of the equation for the mass. -/
lemma m_le_one {r l w m : ℝ → ℝ} {a b A : ℝ} (hab : a ≤ b)
    (cr : ContinuousOn r (Icc a b)) (cm : ContinuousOn m (Icc a b))
    (r0 : r a = 0) (m0 : m a = 0) (lp : ∀ y ∈ Icc a b, 0 < l y) (rp : ∀ y ∈ Ioo a b, 0 < r y)
    (dr : ∀ y ∈ Ioo a b, HasDerivAt r (l y) y)
    (mu : ∀ y ∈ Ioo a b, 2 * m y / r y < 1)
    (dm : ∀ y ∈ Ioo a b, HasDerivAt m ((1 - 2 * m y / r y) * r y ^ 2 * w y ^ 2 / (2 * l y)) y)
    (hw : ∀ y ∈ Ioo a b, |r y * w y| ≤ l y * (A * r y / 2)) :
    m b ≤ A ^ 2 * r b ^ 3 / 24 := by
  have hm : ∀ z ∈ Icc a b, 0 ≤ m z := by
    intro z hz
    have hs : Ioo a z ⊆ Ioo a b := Ioo_subset_Ioo le_rfl hz.2
    have e1 := le_of_deriv_nonpos hz.1 ((cm.mono (Icc_subset_Icc le_rfl hz.2)).neg)
      (fun y hy => (dm y (hs hy)).fun_neg)
      (fun y hy => by
        have h1 := mu y (hs hy)
        have h2 := lp y ⟨(hs hy).1.le, (hs hy).2.le⟩
        have h3 : 0 < 1 - 2 * m y / r y := by linarith
        have h4 : 0 ≤ (1 - 2 * m y / r y) * r y ^ 2 * w y ^ 2 / (2 * l y) := by positivity
        linarith)
    simp only [m0, Pi.neg_apply] at e1
    linarith
  have hd : ∀ y ∈ Ioo a b, HasDerivAt (fun y => m y - A ^ 2 * r y ^ 3 / 24)
      ((1 - 2 * m y / r y) * r y ^ 2 * w y ^ 2 / (2 * l y) - A ^ 2 * r y ^ 2 * l y / 8) y := by
    intro y hy
    refine ((dm y hy).fun_sub ((((dr y hy).fun_pow 3).const_mul (A ^ 2)).div_const 24)).congr_deriv
      ?_
    push_cast
    ring
  have e := le_of_deriv_nonpos hab
    (cm.sub ((continuousOn_const.mul (cr.pow 3)).div_const 24)) hd
    (fun y hy => by
      have h1 := hw y hy
      have h2 := lp y ⟨hy.1.le, hy.2.le⟩
      have h3 := rp y hy
      have h4 := hm y ⟨hy.1.le, hy.2.le⟩
      have h5 := mu y hy
      have h6 : 0 ≤ 2 * m y / r y := by positivity
      have h7 : (r y * w y) ^ 2 ≤ (l y * (A * r y / 2)) ^ 2 := by
        rw [← sq_abs (r y * w y)]
        exact pow_le_pow_left₀ (abs_nonneg _) h1 2
      have h8 : (1 - 2 * m y / r y) * (r y * w y) ^ 2 ≤ (l y * (A * r y / 2)) ^ 2 :=
        (mul_le_of_le_one_left (sq_nonneg _) (by linarith)).trans h7
      have h9 : (1 - 2 * m y / r y) * r y ^ 2 * w y ^ 2 / (2 * l y) ≤
          A ^ 2 * r y ^ 2 * l y / 8 := by
        rw [div_le_iff₀ (by positivity)]
        calc _ = (1 - 2 * m y / r y) * (r y * w y) ^ 2 := by ring
          _ ≤ _ := h8
          _ = _ := by ring
      linarith)
  simp only [m0, Pi.sub_apply, Pi.mul_apply, Pi.pow_apply] at e
  rw [r0] at e
  norm_num at e
  linarith

variable (S : Development)

/-- Pointwise estimate: if `|∂_r α| ≤ A` on the segment of the cone `C_u` from the centre to
`(u,v)`, then `m ≤ A² r³/24` there. -/
lemma m_le {u v A : ℝ} (h : (u, v) ∈ S.D) (huv : u < v)
    (ha : ∀ y, u ≤ y → y ≤ v → |S.a u y| ≤ A) :
    S.m u v ≤ A ^ 2 * S.r u v ^ 3 / 24 := by
  have hu : 1 ≤ u := (S.D_sub h).1
  have hmem : ∀ y ∈ Icc u v, (u, y) ∈ S.D := fun y hy => S.D_past u v u y h hu le_rfl hy.1 hy.2
  have hcs : ∀ {F : ℝ → ℝ → ℝ}, ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D →
      ContinuousOn (fun y => F u y) (Icc u v) := fun hF =>
    hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
      (continuous_const.prodMk continuous_id).continuousOn (fun y hy => hmem y hy)
  have hlam : ∀ y ∈ Icc u v, 0 < S.lam u y := fun y hy => S.lam_pos u y (hmem y hy)
  have hr0 : S.r u u = 0 := S.r_centre u (hmem u ⟨le_rfl, huv.le⟩)
  have hrpos : ∀ y, u < y → y ≤ v → 0 < S.r u y := fun y h1 h2 =>
    Development.r_pos (hmem y ⟨h1.le, h2⟩) h1
  have hq : ContinuousOn (fun y => S.r u y * S.φ u y) (Icc u v) :=
    hcs (F := fun u v => S.r u v * S.φ u v) S.rφ_C1.cont
  refine m_le_one (r := fun y => S.r u y) (l := fun y => S.lam u y) (w := fun y => S.φ_v u y)
    (m := fun y => S.m u y) huv.le (hcs S.r_C1.cont) (hcs S.m_cont) hr0
    (S.m_centre u (hmem u ⟨le_rfl, huv.le⟩)) hlam (fun y hy => hrpos y hy.1 hy.2.le)
    (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) hy.1)
    (fun y hy => S.mu_lt u y (hmem y ⟨hy.1.le, hy.2.le⟩) hy.1)
    (fun y hy => S.eq_m_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) hy.1) (fun z hz => ?_)
  -- `r φ_v = λ (α - φ)`
  have hz' := hmem z ⟨hz.1.le, hz.2.le⟩
  have hsub : Icc u z ⊆ Icc u v := Icc_subset_Icc le_rfl hz.2.le
  have hl := hlam z ⟨hz.1.le, hz.2.le⟩
  have hr := hrpos z hz.1 hz.2.le
  have hg := g_le (r := fun y => S.r u y) (l := fun y => S.lam u y) (P := fun y => S.P u y)
    (Pv := fun y => S.P_v u y) (lv := fun y => S.lam_v u y) (q := fun y => S.r u y * S.φ u y)
    (A := A) hz.1.le ((hcs S.r_C1.cont).mono hsub) ((hcs S.lam_C1.cont).mono hsub)
    ((hcs S.P_C1.cont).mono hsub) (hq.mono hsub) hr0 (by simp [hr0])
    (fun y hy => hlam y (hsub hy)) (fun y hy => hrpos y hy.1 (hy.2.le.trans hz.2.le))
    (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le.trans hz.2.le⟩) hy.1)
    (fun y hy => S.lam_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le.trans hz.2.le⟩) hy.1)
    (fun y hy => S.P_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le.trans hz.2.le⟩) hy.1)
    (fun y hy => S.rφ_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le.trans hz.2.le⟩) hy.1)
    (fun y hy => ha y hy.1.le (hy.2.le.trans hz.2.le))
  have h1 : HasDerivAt (fun y => S.r u y * S.φ u y)
      (S.lam u z * S.φ u z + S.r u z * S.φ_v u z) z :=
    (S.r_C1.deriv_v u z hz' hz.1).fun_mul (S.hφ_v u z hz' hz.1)
  have h2 := (S.rφ_C1.deriv_v u z hz' hz.1).unique h1
  have h3 : S.r u z * S.φ_v u z = S.lam u z / S.r u z *
      (S.P u z * S.r u z / S.lam u z - S.r u z * S.φ u z) := by
    rw [h2]; field_simp; ring
  show |S.r u z * S.φ_v u z| ≤ _
  rw [h3, abs_mul, abs_of_pos (div_pos hl hr)]
  refine (mul_le_mul_of_nonneg_left hg (div_pos hl hr).le).trans (le_of_eq ?_)
  field_simp

/-- Near a point `(w,w)` of the domain (a regular point of the centre) `2m/r³` is bounded. -/
theorem curvature_bdd {w : ℝ} (hw : (w, w) ∈ S.D) : ∃ C ε : ℝ, 0 < ε ∧ ∀ u v, (u, v) ∈ S.D →
    w - ε < u → u < v → v < w + ε → 2 * S.m u v / S.r u v ^ 3 ≤ C := by
  have hac : ContinuousOn (fun p : ℝ × ℝ => S.a p.1 p.2) S.D := by
    unfold Development.a
    exact ((S.P_C1.cont_v.mul S.lam_C1.cont).sub (S.P_C1.cont.mul S.lam_C1.cont_v)).div
      (S.lam_C1.cont.pow 3) (fun p hp => (pow_pos (S.lam_pos p.1 p.2 hp) 3).ne')
  have h1 : ∀ᶠ q in 𝓝[S.D] ((w, w) : ℝ × ℝ), |S.a q.1 q.2| < |S.a w w| + 1 :=
    ((hac (w, w) hw).abs).eventually (gt_mem_nhds (lt_add_one _))
  obtain ⟨ε, hε, h2⟩ := Metric.mem_nhdsWithin_iff.1 h1
  refine ⟨(|S.a w w| + 1) ^ 2 / 12, ε, hε, fun u v huv a b c => ?_⟩
  have hu : 1 ≤ u := (S.D_sub huv).1
  have h3 := m_le S (A := |S.a w w| + 1) huv b (fun y h1 h2' => by
    have h4 : (u, y) ∈ S.D := S.D_past u v u y huv hu le_rfl h1 h2'
    refine le_of_lt (h2 (a := (u, y)) ⟨?_, h4⟩)
    rw [Metric.mem_ball, Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt]
    exact ⟨⟨by show -ε < u - w; linarith, by show u - w < ε; linarith⟩,
      ⟨by show -ε < y - w; linarith, by show y - w < ε; linarith⟩⟩)
  have hr := Development.r_pos huv b
  rw [div_le_iff₀ (by positivity)]
  linarith

/-- The curvature condition says that the end of the centre is singular: `(us, us)` is not a point
of any development that contains `S`. So a naked singularity in the sense of the definition is an
inextendible development; it is not a truncated regular one. -/
theorem naked_inextendible (S S' : Development) {us : ℝ} (h : S.NakedSingularity us)
    (hsub : S.D ⊆ S'.D) (hr : ∀ u v, (u, v) ∈ S.D → S'.r u v = S.r u v)
    (hm : ∀ u v, (u, v) ∈ S.D → S'.m u v = S.m u v) : S'.D = S.D := by
  refine Subset.antisymm (fun p hp => ?_) hsub
  by_contra hn
  have h1 := S'.D_sub hp
  have h2 : us ≤ p.1 := by
    by_contra h3
    exact hn (by rw [h.domain]; exact ⟨h1.1, not_le.1 h3, h1.2⟩)
  have h4 : (us, us) ∈ S'.D := S'.D_past p.1 p.2 us us hp h.one_lt.le h2 le_rfl (h2.trans h1.2)
  obtain ⟨C, ε, hε, h5⟩ := curvature_bdd S' h4
  obtain ⟨u, v, a1, a2, a3, a4, a5⟩ := h.curvature C ε hε
  have h6 := h5 u v (hsub a1) a2 a3 a4
  rw [hr u v a1, hm u v a1] at h6
  linarith

/-- A naked singularity is not complete. -/
theorem naked_not_complete {us : ℝ} (h : S.NakedSingularity us) : ¬ S.IngoingComplete := by
  rw [S.ingoingComplete_iff]
  intro hD
  have h1 : (us, us) ∈ Q := ⟨h.one_lt.le, le_rfl⟩
  rw [← hD, h.domain] at h1
  exact lt_irrefl _ h1.2.1

/-- The end of the centre is determined by the solution. -/
theorem naked_unique {us us' : ℝ} (h : S.NakedSingularity us) (h' : S.NakedSingularity us') :
    us = us' := by
  have key : ∀ {a b : ℝ}, S.NakedSingularity a → S.NakedSingularity b → ¬ a < b := by
    intro a b ha hb hab
    have h1 : (a, a) ∈ S.D := by rw [hb.domain]; exact ⟨ha.one_lt.le, hab, le_rfl⟩
    rw [ha.domain] at h1
    exact lt_irrefl _ h1.2.1
  exact le_antisymm (not_lt.1 (key h' h)) (not_lt.1 (key h h'))

/-- The integrand of the Bondi time is positive, so the bound in `bondi` is not trivial. -/
theorem gamma_pos {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) : 0 < S.gamma u v := by
  have h1 := S.nu_neg u v h
  have h2 := S.mu_lt u v h huv
  exact div_pos (by linarith) (by linarith)

/-- The supremum in the theorem: it is positive, at most one, not attained, and the critical
solution is not complete. (If it is equal to one, then `S 1` is the naked singularity.) -/
theorem sup_facts (S : ℝ → Development) (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    (hn : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Normalised) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω I)
    (h0 : (S 0).IngoingComplete) (h1 : ¬ (S 1).IngoingComplete) :
    ¬ (S (sSup {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete})).IngoingComplete ∧
    0 < sSup {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} ∧
    sSup {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} ≤ 1 ∧
    sSup {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} ∉
      {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} := by
  obtain ⟨us, h⟩ := critical_naked_singularity S hmax hdep hn hω hA h0 h1
  have h2 := naked_not_complete _ h
  have h0A : (0 : ℝ) ∈ {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} :=
    ⟨⟨le_rfl, zero_le_one⟩, h0⟩
  have hb : BddAbove {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} := ⟨1, fun t ht => ht.1.2⟩
  refine ⟨h2, lt_of_le_of_ne (le_csSup hb h0A) (fun h3 => h2 ?_),
    csSup_le ⟨0, h0A⟩ (fun t ht => ht.1.2), fun h3 => h2 h3.2⟩
  rw [← h3]
  exact h0

/-- The set of complete parameters is open in `[0,1]`. -/
theorem complete_open (S : ℝ → Development) (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    (hn : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Normalised) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω I) {t0 : ℝ} (ht0 : t0 ∈ Icc (0 : ℝ) 1)
    (hc : (S t0).IngoingComplete) : ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, (S t).IngoingComplete := by
  by_contra hnot
  have h1 : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, (S s).IngoingComplete := fun h =>
    h.self_of_nhdsWithin ht0 hc
  obtain ⟨us, h⟩ := boundary_naked_singularity S hmax hdep hn hω hA ht0 h1
    (not_eventually.1 hnot)
  exact naked_not_complete _ h hc

/-! ### Consequences of the fields -/


/-- If `1 - 2m/r < g_*` at one point of the initial cone, the solution is not complete. (`m(1,·)` is
determined by the data by an ordinary differential equation.) -/
theorem incomplete_of_data (hn : S.Normalised) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : S.AsympFlatWith ω I) {v : ℝ} (hv : 1 < v) (h : 1 - 2 * S.m 1 v / S.r 1 v < gStar) :
    ¬ S.IngoingComplete := fun hc => by
  obtain ⟨_, _, _, h4⟩ := complete_development_scatters S hc hn hω ⟨I, hA⟩
  exact absurd (h4 1 v le_rfl hv) (not_le.2 h)

/-! ### consequences of the fields -/

lemma cMem {u v : ℝ} (h : (u, v) ∈ S.D) : ∀ y ∈ Icc u v, (u, y) ∈ S.D := fun y hy =>
  S.D_past u v u y h (S.D_sub h).1 le_rfl hy.1 hy.2

lemma cCont {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u v : ℝ}
    (h : (u, v) ∈ S.D) : ContinuousOn (fun y => F u y) (Icc u v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun y hy => cMem S h y hy)

lemma m_nonneg {u v : ℝ} (h : (u, v) ∈ S.D) : 0 ≤ S.m u v := by
  have huv : u ≤ v := (S.D_sub h).2
  have hmem := cMem S h
  have e1 := le_of_deriv_nonpos huv (cCont S S.m_cont h).neg
    (fun y hy => (S.eq_m_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) hy.1).fun_neg)
    (fun y hy => by
      have h1 := S.mu_lt u y (hmem y ⟨hy.1.le, hy.2.le⟩) hy.1
      have h2 := S.lam_pos u y (hmem y ⟨hy.1.le, hy.2.le⟩)
      have h3 : 0 < 1 - 2 * S.m u y / S.r u y := by linarith
      have h4 : 0 ≤ (1 - 2 * S.m u y / S.r u y) * S.r u y ^ 2 * S.φ_v u y ^ 2 /
        (2 * S.lam u y) := by positivity
      linarith)
  simp only [Pi.neg_apply, S.m_centre u (hmem u ⟨le_rfl, huv⟩)] at e1
  linarith

/-- `∂_v γ = γ λ θ²/r ≥ 0`: `γ` is nondecreasing along the outgoing cones. -/
lemma gamma_mono {u v y : ℝ} (h : (u, v) ∈ S.D) (hy1 : u < y) (hy2 : y ≤ v) :
    S.gamma u y ≤ S.gamma u v := by
  have hmem := cMem S h
  have hsub : Icc y v ⊆ Icc u v := Icc_subset_Icc hy1.le le_rfl
  have hrp : ∀ z ∈ Icc y v, 0 < S.r u z := fun z hz =>
    Development.r_pos (hmem z (hsub hz)) (hy1.trans_le hz.1)
  have hfp : ∀ z ∈ Icc y v, 0 < 1 - 2 * S.m u z / S.r u z := fun z hz => by
    have := S.mu_lt u z (hmem z (hsub hz)) (hy1.trans_le hz.1)
    linarith
  have hc : ContinuousOn (fun z => -(-S.nu u z / (1 - 2 * S.m u z / S.r u z))) (Icc y v) :=
    ((((cCont S S.nu_C1.cont h).mono hsub).neg).div (continuousOn_const.sub
      ((continuousOn_const.mul ((cCont S S.m_cont h).mono hsub)).div
        ((cCont S S.r_C1.cont h).mono hsub) (fun z hz => (hrp z hz).ne')))
      (fun z hz => (hfp z hz).ne')).neg
  have e := le_of_deriv_nonpos (F := fun z => -(-S.nu u z / (1 - 2 * S.m u z / S.r u z)))
    (F' := fun z => S.nu u z * S.r u z * S.φ_v u z ^ 2 /
      (S.lam u z * (1 - 2 * S.m u z / S.r u z))) hy2 hc (fun z hz => ?_) (fun z hz => ?_)
  · unfold Development.gamma
    linarith
  · have hz' : z ∈ Icc y v := ⟨hz.1.le, hz.2.le⟩
    have hD := hmem z (hsub hz')
    have hlt : u < z := hy1.trans hz.1
    have hr := (hrp z hz').ne'
    have hf := (hfp z hz').ne'
    have hl := (S.lam_pos u z hD).ne'
    refine (((S.nu_C1.deriv_v u z hD hlt).fun_neg.fun_div
      ((((S.eq_m_v u z hD hlt).const_mul 2).fun_div (S.r_C1.deriv_v u z hD hlt) hr).const_sub 1)
      hf).fun_neg).congr_deriv ?_
    rw [S.eq_nu u z hD hlt]
    generalize hF : 1 - 2 * S.m u z / S.r u z = F at hf ⊢
    have hm : 2 * S.m u z = (1 - F) * S.r u z := by
      rw [← hF]; field_simp; ring
    rw [hm]
    field_simp
    ring
  · have hz' : z ∈ Icc y v := ⟨hz.1.le, hz.2.le⟩
    have hD := hmem z (hsub hz')
    have h1 := S.lam_pos u z hD
    have h2 := S.nu_neg u z hD
    have h3 := hrp z hz'
    have h4 := hfp z hz'
    exact div_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonpos_of_nonneg h2.le h3.le) (sq_nonneg _)) (by positivity)

/-- `γ ≥ -∂_u r` off the centre. -/
lemma nu_le_gamma {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) : -S.nu u v ≤ S.gamma u v := by
  have h1 := S.nu_neg u v h
  have h2 := S.mu_lt u v h huv
  have h3 := m_nonneg S h
  have h4 := Development.r_pos h huv
  have h5 : 0 ≤ 2 * S.m u v / S.r u v := by positivity
  unfold Development.gamma
  rw [le_div_iff₀ (by linarith)]
  nlinarith

/-- On the centre `-∂_u r (u,u) ≤ γ(u,v)` for all `v > u`. -/
lemma centre_le_gamma {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) :
    -S.nu u u ≤ S.gamma u v := by
  have hmem := cMem S h
  have hc : Tendsto (fun y => -S.nu u y) (𝓝[>] u) (𝓝 (-S.nu u u)) := by
    have h1 : ContinuousWithinAt (fun y => -S.nu u y) (Icc u v) u :=
      (cCont S S.nu_C1.cont h).neg u ⟨le_rfl, huv.le⟩
    refine (h1.mono_left ?_ : Tendsto _ _ _)
    exact nhdsWithin_le_of_mem (Icc_mem_nhdsGT_of_mem ⟨le_rfl, huv⟩)
  refine le_of_tendsto hc ?_
  filter_upwards [Ioo_mem_nhdsGT huv] with y hy
  exact (nu_le_gamma S (hmem y ⟨hy.1.le, hy.2.le⟩) hy.1).trans (gamma_mono S h hy.1 hy.2.le)

variable {S}

lemma nakedMem {us : ℝ} (h : S.NakedSingularity us) {u v : ℝ} (h1 : 1 ≤ u) (h2 : u < us)
    (h3 : u ≤ v) : (u, v) ∈ S.D := by rw [h.domain]; exact ⟨h1, h2, h3⟩

lemma gammaInt {us : ℝ} (h : S.NakedSingularity us) {u v : ℝ} (h1 : 1 ≤ u) (h2 : u < us)
    (h3 : u < v) : IntervalIntegrable (fun x => S.gamma x v) volume 1 u := by
  have hD := nakedMem h h1 h2 h3.le
  have hmem : ∀ x ∈ Icc 1 u, (x, v) ∈ S.D := fun x hx =>
    nakedMem h hx.1 (hx.2.trans_lt h2) (hx.2.trans h3.le)
  have hlt : ∀ x ∈ Icc 1 u, x < v := fun x hx => hx.2.trans_lt h3
  have hr : ∀ x ∈ Icc 1 u, S.r x v ≠ 0 := fun x hx =>
    (Development.r_pos (hmem x hx) (hlt x hx)).ne'
  refine ContinuousOn.intervalIntegrable_of_Icc h1 ?_
  exact ((Development.contOn_ray S.nu_C1.cont hD).neg).div (continuousOn_const.sub
    ((continuousOn_const.mul (Development.contOn_ray S.m_cont hD)).div
      (Development.contOn_ray S.r_C1.cont hD) hr))
    (fun x hx => by have := S.mu_lt x v (hmem x hx) (hlt x hx); exact (by linarith : (0:ℝ) < _).ne')

/-- **The centre ends after finite proper time.** On the centre `Ω² = 4 λ (-ν)` and `λ = -ν`, so the
proper time of the centre between `u = 1` and `u` is `2 ∫ (-ν)(x,x) dx`. -/
theorem centre_time {us : ℝ} (h : S.NakedSingularity us) : ∃ T : ℝ, ∀ u, 1 ≤ u → u < us →
    ∫ x in (1 : ℝ)..u, -S.nu x x ≤ T := by
  obtain ⟨T, hT⟩ := h.bondi
  refine ⟨T, fun u h1 h2 => ?_⟩
  refine le_trans ?_ (hT u (u + 1) h1 h2 (lt_add_one u))
  have hc : ContinuousOn (fun x => -S.nu x x) (Icc 1 u) :=
    (S.nu_C1.cont.comp (f := fun x : ℝ => ((x, x) : ℝ × ℝ))
      (continuous_id.prodMk continuous_id).continuousOn
      (fun (x : ℝ) (hx : x ∈ Icc 1 u) => nakedMem h hx.1 (hx.2.trans_lt h2) le_rfl)).neg
  refine intervalIntegral.integral_mono_on h1 (hc.intervalIntegrable_of_Icc h1)
    (gammaInt h h1 h2 (lt_add_one u)) (fun x hx => ?_)
  exact centre_le_gamma S (nakedMem h hx.1 (hx.2.trans_lt h2) (by linarith [hx.2]))
    (by linarith [hx.2])

/-- **The last cone reaches infinity**: `r(u,v) ≥ r(1,v) - T` for all `u < us`. So the limits
`r(us,v)` are positive for large `v` and tend to infinity: signals from every neighbourhood of the
end of the centre reach the far region (the singularity is not hidden). -/
theorem last_cone {us : ℝ} (h : S.NakedSingularity us) : ∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v →
    S.r 1 v - T ≤ S.r u v := by
  obtain ⟨T, hT⟩ := h.bondi
  refine ⟨T, fun u v h1 h2 h3 => ?_⟩
  have hD := nakedMem h h1 h2 h3.le
  have hmem : ∀ x ∈ Icc 1 u, (x, v) ∈ S.D := fun x hx =>
    nakedMem h hx.1 (hx.2.trans_lt h2) (hx.2.trans h3.le)
  have hcn := Development.contOn_ray S.nu_C1.cont hD
  have hint : ∫ x in (1 : ℝ)..u, -S.nu x v = -S.r u v - -S.r 1 v :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le h1
      (Development.contOn_ray S.r_C1.cont hD).neg
      (fun x hx => (S.r_C1.deriv_u x v (hmem x ⟨hx.1.le, hx.2.le⟩) hx.1 (hx.2.trans h3)).neg)
      (hcn.neg.intervalIntegrable_of_Icc h1)
  have hle := intervalIntegral.integral_mono_on h1 (hcn.neg.intervalIntegrable_of_Icc h1)
    (gammaInt h h1 h2 h3) (fun x hx => nu_le_gamma S (hmem x hx) (hx.2.trans_lt h3))
  have h5 := hT u v h1 h2 h3
  have h6 : ∫ x in (1 : ℝ)..u, -S.nu x v ≤ T := hle.trans h5
  rw [hint] at h6
  linarith

/-- **The outgoing cones are complete**: `∫ Ω² dv = ∞` along every `C_u`, `u < us`. -/
theorem cones_complete {us : ℝ} (h : S.NakedSingularity us) {u v0 : ℝ} (h1 : 1 ≤ u) (h2 : u < us)
    (h3 : u < v0) (C : ℝ) : ∃ v, v0 ≤ v ∧ C < ∫ y in v0..v, S.Omega2 u y := by
  have hg : 0 < S.gamma u v0 := by
    have hD := nakedMem h h1 h2 h3.le
    have a1 := S.nu_neg u v0 hD
    have a2 := S.mu_lt u v0 hD h3
    exact div_pos (by linarith) (by linarith)
  have h4 := (h.r_infty u h1 h2).eventually (eventually_gt_atTop
    (S.r u v0 + |C| / (4 * S.gamma u v0)))
  obtain ⟨v, hv, hv0⟩ := (h4.and (eventually_ge_atTop v0)).exists
  refine ⟨v, hv0, ?_⟩
  have hD := nakedMem h h1 h2 (h3.le.trans hv0)
  have hmem := cMem S hD
  have hsub : Icc v0 v ⊆ Icc u v := Icc_subset_Icc h3.le le_rfl
  have hcl := (cCont S S.lam_C1.cont hD).mono hsub
  have hint : ∫ y in v0..v, S.lam u y = S.r u v - S.r u v0 :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hv0
      ((cCont S S.r_C1.cont hD).mono hsub)
      (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨(h3.trans hy.1).le, hy.2.le⟩) (h3.trans hy.1))
      (hcl.intervalIntegrable_of_Icc hv0)
  have hrp : ∀ y ∈ Icc v0 v, S.r u y ≠ 0 := fun y hy =>
    (Development.r_pos (hmem y (hsub hy)) (h3.trans_le hy.1)).ne'
  have hcO : ContinuousOn (fun y => S.Omega2 u y) (Icc v0 v) :=
    ((continuousOn_const.mul hcl).mul ((cCont S S.nu_C1.cont hD).mono hsub).neg).div
      (continuousOn_const.sub ((continuousOn_const.mul ((cCont S S.m_cont hD).mono hsub)).div
        ((cCont S S.r_C1.cont hD).mono hsub) hrp))
      (fun y hy => by
        have := S.mu_lt u y (hmem y (hsub hy)) (h3.trans_le hy.1)
        exact (by linarith : (0:ℝ) < _).ne')
  have hle : ∫ y in v0..v, 4 * S.gamma u v0 * S.lam u y ≤ ∫ y in v0..v, S.Omega2 u y := by
    refine intervalIntegral.integral_mono_on hv0
      ((continuousOn_const.mul hcl).intervalIntegrable_of_Icc hv0)
      (hcO.intervalIntegrable_of_Icc hv0) (fun y hy => ?_)
    have a1 := gamma_mono S (hmem y (hsub hy)) h3 hy.1
    have a2 := S.lam_pos u y (hmem y (hsub hy))
    have a3 : S.Omega2 u y = 4 * S.gamma u y * S.lam u y := by
      unfold Development.Omega2 Development.gamma; ring
    rw [a3]
    nlinarith
  rw [intervalIntegral.integral_const_mul, hint] at hle
  have h5 : |C| / (4 * S.gamma u v0) < S.r u v - S.r u v0 := by linarith
  rw [div_lt_iff₀ (by positivity)] at h5
  have h6 := le_abs_self C
  linarith

/-! ### The consequences in dot notation, and the critical solution -/

end NakedAux

namespace Development.NakedSingularity

variable {S : Development} {us : ℝ}

/-- A naked singularity is not complete. -/
theorem not_complete (h : S.NakedSingularity us) : ¬ S.IngoingComplete :=
  NakedAux.naked_not_complete S h

/-- A naked singularity has no extension: a development that contains `S` has the same domain. -/
theorem inextendible (h : S.NakedSingularity us) (S' : Development) (hsub : S.D ⊆ S'.D)
    (hr : ∀ u v, (u, v) ∈ S.D → S'.r u v = S.r u v)
    (hm : ∀ u v, (u, v) ∈ S.D → S'.m u v = S.m u v) : S'.D = S.D :=
  NakedAux.naked_inextendible S S' h hsub hr hm

/-- The centre ends after finite proper time, which is `2 ∫ (-∂_u r)(x,x) dx`. -/
theorem centre_time (h : S.NakedSingularity us) :
    ∃ T : ℝ, ∀ u, 1 ≤ u → u < us → ∫ x in (1 : ℝ)..u, -S.nu x x ≤ T :=
  NakedAux.centre_time h

/-- The last cone `u = us` reaches infinity: `r(u,v) ≥ r(1,v) - T` for all `u < us`. -/
theorem last_cone (h : S.NakedSingularity us) :
    ∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → S.r 1 v - T ≤ S.r u v :=
  NakedAux.last_cone h

/-- The outgoing radial null geodesics are complete. -/
theorem cones_complete (h : S.NakedSingularity us) {u v0 : ℝ} (h1 : 1 ≤ u) (h2 : u < us)
    (h3 : u < v0) (C : ℝ) : ∃ v, v0 ≤ v ∧ C < ∫ y in v0..v, S.Omega2 u y :=
  NakedAux.cones_complete h h1 h2 h3 C

end Development.NakedSingularity

end ScalarCollapse
