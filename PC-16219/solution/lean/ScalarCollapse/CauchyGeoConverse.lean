import ScalarCollapse.CauchyGeodesic
import ScalarCollapse.CauchyBasic

/-!
# Future causal geodesic completeness implies completeness of the radial null geodesics

The radial null geodesics `{u = const}` and `{v = const}`, parametrised by the affine parameter
`∫ Ω²`, are causal geodesics in the sense of `CauchyDev.CausalGeodesic`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace GeoConverse

/-- The inverse function of a function with positive derivative on an open interval `I`: it is
defined on the image, which is an interval `(0, a)`. -/
lemma exists_inverse {G w w1 : ℝ → ℝ} {x0 C : ℝ} {I : Set ℝ} (hI : IsOpen I) (hIo : I.OrdConnected)
    (hIne : I.Nonempty) (hx0 : ∀ x ∈ I, x0 < x ∧ Icc x0 x ⊆ insert x0 I)
    (hG0 : G x0 = 0) (hGc : ∀ x ∈ I, ContinuousOn G (Icc x0 x))
    (hG : ∀ x ∈ I, HasDerivAt G (w x) x) (hw : ∀ x ∈ I, 0 < w x)
    (hw1 : ∀ x ∈ I, HasDerivAt w (w1 x) x) (hC : ∀ x ∈ I, G x ≤ C) :
    ∃ (a : ℝ) (q q' : ℝ → ℝ), 0 < a ∧ (∀ s ∈ Ioo 0 a, q s ∈ I ∧ HasDerivAt q (q' s) s ∧ 0 < q' s ∧
      HasDerivAt q' (-(w1 (q s) * q' s ^ 2) / w (q s)) s) ∧
      ∀ x ∈ I, ∀ᶠ s in 𝓝[<] a, x ≤ q s := by
  have hmono : StrictMonoOn G I := by
    refine strictMonoOn_of_deriv_pos hIo.convex
      (fun x hx => (hG x hx).continuousAt.continuousWithinAt) (fun x hx => ?_)
    rw [hI.interior_eq] at hx
    rw [(hG x hx).deriv]
    exact hw x hx
  have hpos : ∀ x ∈ I, 0 < G x := fun x hx => by
    rw [← hG0]
    refine lt_of_deriv_pos (F' := w) (hx0 x hx).1 (hGc x hx) (fun y hy => hG y ?_)
      (fun y hy => hw y ?_)
    all_goals
      rcases (hx0 x hx).2 ⟨hy.1.le, hy.2.le⟩ with h | h
      · exact absurd h hy.1.ne'
      · exact h
  have hbdd : BddAbove (G '' I) := ⟨C, by rintro _ ⟨x, hx, rfl⟩; exact hC x hx⟩
  obtain ⟨a, ha⟩ : ∃ a, a = sSup (G '' I) := ⟨_, rfl⟩
  have hle : ∀ x ∈ I, G x ≤ a := fun x hx => ha ▸ le_csSup hbdd (mem_image_of_mem G hx)
  -- there is no largest value
  have hlt : ∀ x ∈ I, G x < a := fun x hx => by
    obtain ⟨y, hy, hxy⟩ : ∃ y ∈ I, x < y := by
      obtain ⟨e, he, hb⟩ := Metric.isOpen_iff.1 hI x hx
      exact ⟨x + e / 2, hb (by
        rw [Metric.mem_ball, Real.dist_eq, show x + e / 2 - x = e / 2 by ring,
          abs_of_pos (by linarith)]
        linarith), by linarith⟩
    exact (hmono hx hy hxy).trans_le (hle y hy)
  have ha0 : 0 < a := by
    obtain ⟨x, hx⟩ := hIne
    exact (hpos x hx).trans (hlt x hx)
  -- all values in `(0, a)` occur
  have hex : ∀ s ∈ Ioo 0 a, ∃ x ∈ I, G x = s := by
    intro s hs
    obtain ⟨_, ⟨x, hx, rfl⟩, hsx⟩ := exists_lt_of_lt_csSup (hIne.image G) (ha ▸ hs.2 : s < sSup (G '' I))
    obtain ⟨y, hy, hys⟩ := intermediate_value_Icc (hx0 x hx).1.le (hGc x hx)
      (show s ∈ Icc (G x0) (G x) from ⟨by rw [hG0]; exact hs.1.le, hsx.le⟩)
    rcases (hx0 x hx).2 hy with h | h
    · rw [h, hG0] at hys
      exact absurd hys hs.1.ne
    · exact ⟨y, h, hys⟩
  obtain ⟨q, hq⟩ : ∃ q : ℝ → ℝ, q = Function.invFunOn G I := ⟨_, rfl⟩
  have hqI : ∀ s ∈ Ioo 0 a, q s ∈ I := fun s hs => by
    rw [hq]; exact Function.invFunOn_mem (hex s hs)
  have hGq : ∀ s ∈ Ioo 0 a, G (q s) = s := fun s hs => by
    rw [hq]; exact Function.invFunOn_eq (hex s hs)
  have hqG : ∀ x ∈ I, q (G x) = x := fun x hx => by
    rw [hq]; exact hmono.injOn.leftInvOn_invFunOn hx
  have hqmono : StrictMonoOn q (Ioo 0 a) := by
    intro s hs t ht hst
    by_contra hn
    push Not at hn
    have := hmono.monotoneOn (hqI t ht) (hqI s hs) hn
    rw [hGq s hs, hGq t ht] at this
    linarith
  have hqim : q '' (Ioo 0 a) = I := by
    apply Subset.antisymm
    · rintro _ ⟨s, hs, rfl⟩
      exact hqI s hs
    · intro x hx
      exact ⟨G x, ⟨hpos x hx, hlt x hx⟩, hqG x hx⟩
  have hqd : ∀ s ∈ Ioo 0 a, HasDerivAt q (w (q s))⁻¹ s := fun s hs => by
    refine HasDerivAt.of_local_left_inverse
      (hqmono.continuousAt_of_image_mem_nhds (isOpen_Ioo.mem_nhds hs) ?_)
      (hG (q s) (hqI s hs)) (hw _ (hqI s hs)).ne' ?_
    · rw [hqim]
      exact hI.mem_nhds (hqI s hs)
    · filter_upwards [isOpen_Ioo.mem_nhds hs] with y hy
      exact hGq y hy
  refine ⟨a, q, fun s => (w (q s))⁻¹, ha0, fun s hs => ⟨hqI s hs, hqd s hs,
    inv_pos.2 (hw _ (hqI s hs)), ?_⟩, fun x hx => ?_⟩
  · have hwp := hw _ (hqI s hs)
    have h1 : HasDerivAt (fun t => w (q t)) (w1 (q s) * (w (q s))⁻¹) s :=
      HasDerivAt.comp s (hw1 (q s) (hqI s hs)) (hqd s hs)
    refine (h1.inv hwp.ne').congr_deriv ?_
    field_simp
  · filter_upwards [Ioo_mem_nhdsLT (hlt x hx)] with s hs
    have hs' : s ∈ Ioo 0 a := ⟨(hpos x hx).trans hs.1, hs.2⟩
    have := hqmono ⟨hpos x hx, hlt x hx⟩ hs' hs.1
    rw [hqG x hx] at this
    exact this.le

end GeoConverse

namespace CauchyDev

open GeoConverse

variable {S : CauchyDev}

/-- Points of `D` near a point of `D`, in the two null directions. -/
lemma exists_gt_v {u v : ℝ} (h : (u, v) ∈ S.D) : ∃ y, v < y ∧ (u, y) ∈ S.D := by
  have hE := S.D_sub h
  have h0 : 0 ≤ u + v := hE.1
  have h1 : u ≤ v := hE.2
  have h2 : Tendsto (fun y : ℝ => ((u, y) : ℝ × ℝ)) (𝓝[>] v) (𝓝[E] (u, v)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
    · exact ((continuous_const.prodMk continuous_id).tendsto v).mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with y hy
      have hy' : v < y := hy
      exact ⟨by show 0 ≤ u + y; linarith, by show u ≤ y; linarith⟩
  obtain ⟨y, hy1, hy2⟩ := ((h2.eventually (S.D_open _ h)).and self_mem_nhdsWithin).exists
  exact ⟨y, hy2, hy1⟩

lemma exists_gt_u {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) : ∃ x, u < x ∧ (x, v) ∈ S.D := by
  have hE := S.D_sub h
  have h0 : 0 ≤ u + v := hE.1
  have h2 : Tendsto (fun x : ℝ => ((x, v) : ℝ × ℝ)) (𝓝[>] u) (𝓝[E] (u, v)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
    · exact ((continuous_id.prodMk continuous_const).tendsto u).mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds huv)] with x hx hx'
      have hy : u < x := hx
      exact ⟨by show 0 ≤ x + v; linarith, le_of_lt hx'⟩
  obtain ⟨x, hx1, hx2⟩ := ((h2.eventually (S.D_open _ h)).and self_mem_nhdsWithin).exists
  exact ⟨x, hx2, hx1⟩

/-- The set of the later points on an outgoing ray is open. -/
lemma isOpen_ray_v {u v0 : ℝ} (h0 : 0 ≤ u + v0) (h1 : u ≤ v0) :
    IsOpen {y | v0 < y ∧ (u, y) ∈ S.D} := by
  rw [isOpen_iff_mem_nhds]
  rintro y ⟨hy, hyD⟩
  have h2 : Tendsto (fun y : ℝ => ((u, y) : ℝ × ℝ)) (𝓝 y) (𝓝[E] (u, y)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨(continuous_const.prodMk continuous_id).tendsto y, ?_⟩
    filter_upwards [Ioi_mem_nhds hy] with z hz
    have hz' : v0 < z := hz
    exact ⟨by show 0 ≤ u + z; linarith, by show u ≤ z; linarith⟩
  filter_upwards [h2.eventually (S.D_open _ hyD), Ioi_mem_nhds hy] with z hz hz'
  exact ⟨hz', hz⟩

/-- The set of the later points on an ingoing ray that does not reach the centre is open. -/
lemma isOpen_ray_u {v : ℝ} (hv : (v, v) ∉ S.D) : IsOpen {x | -v < x ∧ (x, v) ∈ S.D} := by
  rw [isOpen_iff_mem_nhds]
  rintro x ⟨hx, hxD⟩
  have hxv : x < v := lt_of_le_of_ne (S.D_sub hxD).2 (fun h => hv (by rw [← h] at hxD ⊢; exact hxD))
  have h2 : Tendsto (fun x : ℝ => ((x, v) : ℝ × ℝ)) (𝓝 x) (𝓝[E] (x, v)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨(continuous_id.prodMk continuous_const).tendsto x, ?_⟩
    filter_upwards [Ioi_mem_nhds hx, Iio_mem_nhds hxv] with z hz hz'
    have hz1 : -v < z := hz
    exact ⟨by show 0 ≤ z + v; linarith, le_of_lt hz'⟩
  filter_upwards [h2.eventually (S.D_open _ hxD), Ioi_mem_nhds hx] with z hz hz'
  exact ⟨hz', hz⟩

/-- In particular the outgoing radial null geodesics are complete. -/
theorem CausallyComplete.outgoing (hc : S.CausallyComplete) : S.OutgoingComplete := by
  intro u v0 h C
  by_contra hne
  push Not at hne
  have h0 : 0 ≤ u + v0 := (S.D_sub h).1
  have h1 : u ≤ v0 := (S.D_sub h).2
  obtain ⟨I, hI⟩ : ∃ I, I = {y | v0 < y ∧ (u, y) ∈ S.D} := ⟨_, rfl⟩
  have hIm : ∀ y, y ∈ I ↔ v0 < y ∧ (u, y) ∈ S.D := fun y => by rw [hI]; rfl
  have hIc : ∀ x ∈ I, ∀ y ∈ Icc v0 x, (u, y) ∈ S.D := fun x hx y hy =>
    S.mem_v ((hIm x).1 hx).2 h0 h1 hy
  have hcO : ∀ x ∈ I, ContinuousOn (fun y => S.Om u y) (Icc v0 x) := fun x hx =>
    S.cont_line_v S.Om_C1.cont ((hIm x).1 hx).2 h0 h1
  have hIopen : IsOpen I := by rw [hI]; exact isOpen_ray_v h0 h1
  have hcat : ∀ x ∈ I, ContinuousAt (fun y => S.Om u y) x := fun x hx =>
    (S.Om_C1.deriv_v u x ((hIm x).1 hx).2 (by linarith [((hIm x).1 hx).1])
      (h1.trans_lt ((hIm x).1 hx).1)).continuousAt
  obtain ⟨a, q, q', ha, hq, hqI⟩ := exists_inverse (G := fun x => ∫ y in v0..x, S.Om u y)
    (w := fun y => S.Om u y) (w1 := fun y => S.Omv u y) (x0 := v0) (C := C) hIopen
    ⟨fun x hx y hy z hz => (hIm z).2 ⟨((hIm x).1 hx).1.trans_le hz.1,
      hIc y hy z ⟨((hIm x).1 hx).1.le.trans hz.1, hz.2⟩⟩⟩
    (by
      obtain ⟨y, hy1, hy2⟩ := exists_gt_v h
      exact ⟨y, (hIm y).2 ⟨hy1, hy2⟩⟩)
    (fun x hx => ⟨((hIm x).1 hx).1, fun y hy => by
      rcases hy.1.eq_or_lt with h' | h'
      · exact Or.inl h'.symm
      · exact Or.inr ((hIm y).2 ⟨h', hIc x hx y hy⟩)⟩)
    intervalIntegral.integral_same
    (fun x hx => by
      have h3 : IntegrableOn (fun y => S.Om u y) (uIcc v0 x) volume := by
        rw [uIcc_of_le ((hIm x).1 hx).1.le]
        exact (hcO x hx).integrableOn_Icc
      have h4 := intervalIntegral.continuousOn_primitive_interval h3
      rwa [uIcc_of_le ((hIm x).1 hx).1.le] at h4)
    (fun x hx => intervalIntegral.integral_hasDerivAt_right
      ((hcO x hx).intervalIntegrable_of_Icc ((hIm x).1 hx).1.le)
      (ContinuousOn.stronglyMeasurableAtFilter hIopen
        (fun y hy => (hcat y hy).continuousWithinAt) x hx) (hcat x hx))
    (fun x hx => S.Om_pos u x ((hIm x).1 hx).2)
    (fun x hx => S.Om_C1.deriv_v u x ((hIm x).1 hx).2 (by linarith [((hIm x).1 hx).1])
      (h1.trans_lt ((hIm x).1 hx).1))
    (fun x hx => hne x ((hIm x).1 hx).1.le ((hIm x).1 hx).2)
  have huq : ∀ s ∈ Ioo 0 a, u ≤ q s := fun s hs =>
    h1.trans ((hIm _).1 (hq s hs).1).1.le
  obtain ⟨P, Q, hPQ, hP, hQ⟩ := hc 0 a (fun _ => u) q (fun _ => 0) q' 0 ha
    { J2_nonneg := le_rfl
      mem := fun s hs => by
        rw [min_eq_left (huq s hs), max_eq_right (huq s hs)]
        exact ((hIm _).1 (hq s hs).1).2
      deriv_p := fun s _ => hasDerivAt_const s u
      deriv_q := fun s hs => (hq s hs).2.1
      future := fun s hs => ⟨le_rfl, (hq s hs).2.2.1.le, by linarith [(hq s hs).2.2.1]⟩
      causal := fun s _ => by rw [zero_mul, mul_zero]
      geod_p := fun s _ => (hasDerivAt_const s (0 : ℝ)).congr_deriv (by simp)
      geod_q := fun s hs => (hq s hs).2.2.2.congr_deriv (by
        simp only [glue, huq s hs, ite_true]
        simp) }
  have hPu : P = u := tendsto_nhds_unique hP tendsto_const_nhds
  subst hPu
  have hIQ : ∀ x ∈ I, x ≤ Q := fun x hx => ge_of_tendsto hQ (hqI x hx)
  obtain ⟨y0, hy0⟩ : ∃ y, y ∈ I := by
    obtain ⟨y, hy1, hy2⟩ := exists_gt_v h
    exact ⟨y, (hIm y).2 ⟨hy1, hy2⟩⟩
  have hv0Q : v0 < Q := ((hIm y0).1 hy0).1.trans_le (hIQ y0 hy0)
  rw [min_eq_left (h1.trans hv0Q.le), max_eq_right (h1.trans hv0Q.le)] at hPQ
  obtain ⟨y, hy1, hy2⟩ := exists_gt_v hPQ
  have := hIQ y ((hIm y).2 ⟨hv0Q.trans hy1, hy2⟩)
  linarith

/-- The ingoing radial null geodesics either reach the centre or are complete. -/
theorem CausallyComplete.ingoing (hc : S.CausallyComplete) : S.IngoingComplete := by
  intro v hv0 hvD C
  by_contra hne
  push Not at hne
  have h : (-v, v) ∈ S.D := S.D_init v hv0
  have h0 : (0 : ℝ) ≤ -v + v := by linarith
  have hvpos : 0 < v := lt_of_le_of_ne hv0 (fun h' => hvD (by
    rw [← h'] at h ⊢
    rwa [neg_zero] at h))
  obtain ⟨I, hI⟩ : ∃ I, I = {x | -v < x ∧ (x, v) ∈ S.D} := ⟨_, rfl⟩
  have hIm : ∀ x, x ∈ I ↔ -v < x ∧ (x, v) ∈ S.D := fun x => by rw [hI]; rfl
  have hlt : ∀ x, (x, v) ∈ S.D → x < v := fun x hx =>
    lt_of_le_of_ne (S.D_sub hx).2 (fun h' => hvD (by rw [← h'] at hx ⊢; exact hx))
  have hIc : ∀ x ∈ I, ∀ y ∈ Icc (-v) x, (y, v) ∈ S.D := fun x hx y hy =>
    S.mem_u ((hIm x).1 hx).2 h0 hy
  have hcO : ∀ x ∈ I, ContinuousOn (fun y => S.Om y v) (Icc (-v) x) := fun x hx =>
    S.cont_line_u S.Om_C1.cont ((hIm x).1 hx).2 h0
  have hIopen : IsOpen I := by rw [hI]; exact isOpen_ray_u hvD
  have hd : ∀ x ∈ I, HasDerivAt (fun y => S.Om y v) (S.Omu x v) x := fun x hx =>
    S.Om_C1.deriv_u x v ((hIm x).1 hx).2 (by linarith [((hIm x).1 hx).1])
      (hlt x ((hIm x).1 hx).2)
  have hIne : ∃ x, x ∈ I := by
    obtain ⟨x, hx1, hx2⟩ := exists_gt_u h (by linarith)
    exact ⟨x, (hIm x).2 ⟨hx1, hx2⟩⟩
  obtain ⟨a, q, q', ha, hq, hqI⟩ := exists_inverse (G := fun x => ∫ y in (-v)..x, S.Om y v)
    (w := fun y => S.Om y v) (w1 := fun y => S.Omu y v) (x0 := -v) (C := C) hIopen
    ⟨fun x hx y hy z hz => (hIm z).2 ⟨((hIm x).1 hx).1.trans_le hz.1,
      hIc y hy z ⟨((hIm x).1 hx).1.le.trans hz.1, hz.2⟩⟩⟩
    hIne
    (fun x hx => ⟨((hIm x).1 hx).1, fun y hy => by
      rcases hy.1.eq_or_lt with h' | h'
      · exact Or.inl h'.symm
      · exact Or.inr ((hIm y).2 ⟨h', hIc x hx y hy⟩)⟩)
    intervalIntegral.integral_same
    (fun x hx => by
      have h3 : IntegrableOn (fun y => S.Om y v) (uIcc (-v) x) volume := by
        rw [uIcc_of_le ((hIm x).1 hx).1.le]
        exact (hcO x hx).integrableOn_Icc
      have h4 := intervalIntegral.continuousOn_primitive_interval h3
      rwa [uIcc_of_le ((hIm x).1 hx).1.le] at h4)
    (fun x hx => intervalIntegral.integral_hasDerivAt_right
      ((hcO x hx).intervalIntegrable_of_Icc ((hIm x).1 hx).1.le)
      (ContinuousOn.stronglyMeasurableAtFilter hIopen
        (fun y hy => (hd y hy).continuousAt.continuousWithinAt) x hx) (hd x hx).continuousAt)
    (fun x hx => S.Om_pos x v ((hIm x).1 hx).2) hd
    (fun x hx => hne x ((hIm x).1 hx).2)
  have huq : ∀ s ∈ Ioo 0 a, q s ≤ v := fun s hs => (hlt _ ((hIm _).1 (hq s hs).1).2).le
  obtain ⟨P, Q, hPQ, hP, hQ⟩ := hc 0 a q (fun _ => v) q' (fun _ => 0) 0 ha
    { J2_nonneg := le_rfl
      mem := fun s hs => by
        rw [min_eq_left (huq s hs), max_eq_right (huq s hs)]
        exact ((hIm _).1 (hq s hs).1).2
      deriv_p := fun s hs => (hq s hs).2.1
      deriv_q := fun s _ => hasDerivAt_const s v
      future := fun s hs => ⟨(hq s hs).2.2.1.le, le_rfl, by linarith [(hq s hs).2.2.1]⟩
      causal := fun s _ => by rw [mul_zero, mul_zero]
      geod_p := fun s hs => (hq s hs).2.2.2.congr_deriv (by
        simp only [glue, huq s hs, ite_true]
        simp)
      geod_q := fun s _ => (hasDerivAt_const s (0 : ℝ)).congr_deriv (by simp) }
  have hQv : Q = v := tendsto_nhds_unique hQ tendsto_const_nhds
  subst hQv
  have hne' : (𝓝[<] a).NeBot := inferInstance
  have hPv : P ≤ Q := le_of_tendsto hP (by
    filter_upwards [Ioo_mem_nhdsLT ha] with s hs using huq s hs)
  rw [min_eq_left hPv, max_eq_right hPv] at hPQ
  have hIQ : ∀ x ∈ I, x ≤ P := fun x hx => ge_of_tendsto hP (hqI x hx)
  obtain ⟨x0, hx0⟩ := hIne
  obtain ⟨y, hy1, hy2⟩ := exists_gt_u hPQ (hlt P hPQ)
  have := hIQ y ((hIm y).2 ⟨(((hIm x0).1 hx0).1.trans_le (hIQ x0 hx0)).trans hy1, hy2⟩)
  linarith

/-- In a future causally geodesically complete development the radial null geodesics are
complete. -/
theorem CausallyComplete.complete (hc : S.CausallyComplete) : S.Complete :=
  ⟨hc.outgoing, hc.ingoing⟩

end CauchyDev

end ScalarCollapse
