import ScalarCollapse.LocMain

/-!
# Naked singularities from every profile: the hypotheses of the theorem can be satisfied

Corollary C of `solution.md` for characteristic data. For every profile `ψ ≢ 0` with fall-off of
an order `ω > 1/2` there is an amplitude `c > 0` such that the maximal development of the data
`c ψ` is a naked singularity (`exists_naked_singularity`). The proof applies
`critical_naked_singularity_of_data` to the family `t ↦ t a ψ`, `t ∈ [0,1]`: for `t = 0` it is flat
space, and for large `a` the data `a ψ` violate the gap bound of complete solutions on the initial
cone. So the hypotheses of that theorem are not contradictory.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

/-- The data `c ψ`. -/
def Data.scale (d : Data) (c : ℝ) : Data where
  ψ := fun v => c * d.ψ v
  dψ := fun v => c * d.dψ v
  cont := continuousOn_const.mul d.cont
  dcont := continuousOn_const.mul d.dcont
  deriv := fun v hv => (d.deriv v hv).const_mul c

namespace CorC

open Loc

/-- on the initial cone `l = 1/2`, `a = 4 ψ'` -/
lemma init (d : Data) {v : ℝ} (hv : 1 ≤ v) : lD d.dψ 1 v = 1 / 2 ∧ aD d.dψ 1 v = 4 * d.dψ v := by
  have h := Dom_init d.dcont hv
  have hm : (1, v) ∈ QQ 1 v := ⟨le_rfl, le_rfl, hv, le_rfl⟩
  have h1 := (rsol_D h).int_l 1 v hm
  have h2 := (rsol_D h).int_a 1 v hm
  rw [intervalIntegral.integral_same, add_zero] at h1 h2
  exact ⟨h1, h2⟩

/-- `θ` on the initial cone is linear in the data. -/
lemma tt_scale (d : Data) (c : ℝ) {v : ℝ} (hv : 1 ≤ v) :
    tt (lD (d.scale c).dψ) (aD (d.scale c).dψ) 1 v = c * tt (lD d.dψ) (aD d.dψ) 1 v := by
  have h1 : ∀ y ∈ Icc 1 v, lD (d.scale c).dψ 1 y = lD d.dψ 1 y := fun y hy => by
    rw [(init (d.scale c) hy.1).1, (init d hy.1).1]
  have h2 : ∀ y ∈ Icc 1 v, aD (d.scale c).dψ 1 y = c * aD d.dψ 1 y := fun y hy => by
    rw [(init (d.scale c) hy.1).2, (init d hy.1).2]
    change 4 * (c * d.dψ y) = c * (4 * d.dψ y)
    ring
  have h3 : ∀ y ∈ Icc 1 v, sR (lD (d.scale c).dψ 1) 1 y = sR (lD d.dψ 1) 1 y := fun y hy =>
    (LocMain.s_congr (a := fun _ => 0) (a' := fun _ => 0) h1 (fun _ _ => rfl) y hy).1
  unfold tt sT
  rw [h3 v ⟨hv, le_rfl⟩, ← mul_div_assoc, ← intervalIntegral.integral_const_mul]
  congr 1
  refine intervalIntegral.integral_congr (fun y hy => ?_)
  rw [uIcc_of_le hv] at hy
  change sR (lD (d.scale c).dψ 1) 1 y * aD (d.scale c).dψ 1 y * lD (d.scale c).dψ 1 y =
    c * (sR (lD d.dψ 1) 1 y * aD d.dψ 1 y * lD d.dψ 1 y)
  rw [h1 y hy, h2 y hy, h3 y hy]
  ring

/-- for the zero data the domain is all of `Q` (the solution is flat space: `DataUnique.lean`) -/
lemma dom_zero (d : Data) : Dom (d.scale 0).dψ = Q := by
  refine Subset.antisymm Dom_sub (fun p hp => ?_)
  obtain ⟨u, v⟩ := p
  have h1 : CQ (fun _ _ => (1 / 2 : ℝ)) u v :=
    (continuousOn_const : ContinuousOn (fun _ : ℝ × ℝ => (1 / 2 : ℝ)) (QQ u v))
  have h2 : CQ (fun _ _ => (0 : ℝ)) u v :=
    (continuousOn_const : ContinuousOn (fun _ : ℝ × ℝ => (0 : ℝ)) (QQ u v))
  refine ⟨hp, fun _ _ => 1 / 2, fun _ _ => 0, ⟨⟨hp.1, hp.2, h1, h2, fun _ _ _ => by norm_num⟩,
    fun x y _ => ?_, fun x y _ => ?_⟩⟩
  · simp [Fl, sH, sT]
  · simp [Fa, sH, sT, Data.scale]

/-- If `ψ ≢ 0`, then `θ ≢ 0` on the initial cone. -/
lemma tt_ne_zero (d : Data) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I) (hne : ∃ v, 1 ≤ v ∧ d.ψ v ≠ 0) :
    ∃ v, 1 < v ∧ tt (lD d.dψ) (aD d.dψ) 1 v ≠ 0 := by
  by_contra hcon
  push Not at hcon
  -- `φ = 2ψ` is constant on the cone
  have hph : ∀ v, 1 ≤ v → ph (lD d.dψ) (aD d.dψ) d.ψ 1 v = 2 * d.ψ v -
      tt (lD d.dψ) (aD d.dψ) 1 v := fun v _ => by
    unfold ph al
    rw [intervalIntegral.integral_same, add_zero]
  have hder : ∀ v, 1 < v → HasDerivAt d.ψ 0 v := fun v hv => by
    have H := rsol_D (Dom_init d.dcont (by linarith : (1 : ℝ) ≤ v + 1))
    have h1 := H.ph_v (d := d) le_rfl le_rfl hv (by linarith)
    rw [hcon v hv, mul_zero, zero_div] at h1
    have h2 := (h1.const_mul (1 / 2)).congr_of_eventuallyEq (f₁ := d.ψ) (by
      filter_upwards [lt_mem_nhds hv] with y hy
      rw [hph y hy.le, hcon y hy]
      ring)
    rwa [mul_zero] at h2
  have hconst : ∀ v w, 1 ≤ v → v ≤ w → d.ψ v = d.ψ w := fun v w hv hvw => by
    have hc : ContinuousOn d.ψ (Icc v w) := d.cont.mono (fun y hy => hv.trans hy.1)
    exact le_antisymm
      (le_of_deriv_nonneg hvw hc (fun y hy => hder y (hv.trans_lt hy.1)) (fun _ _ => le_rfl))
      (le_of_deriv_nonpos hvw hc (fun y hy => hder y (hv.trans_lt hy.1)) (fun _ _ => le_rfl))
  obtain ⟨v, hv, hv0⟩ := hne
  -- `r^ω |ψ|` is bounded, so the constant is zero
  have hpos : 0 < |d.ψ v| := abs_pos.2 hv0
  have ht : Tendsto (fun w : ℝ => (1 + (w - 1) / 2) ^ ω) atTop atTop := by
    refine (tendsto_rpow_atTop (by linarith : 0 < ω)).comp ?_
    refine tendsto_atTop_mono (fun w => ?_) (tendsto_id.atTop_div_const (by norm_num : (0:ℝ) < 2))
    simp only [id]
    linarith
  obtain ⟨w, hw1, hw2⟩ := ((ht.eventually_gt_atTop (I / |d.ψ v|)).and
    (eventually_ge_atTop v)).exists
  have h3 := hA w (hv.trans hw2)
  rw [← hconst v w hv hw2] at h3
  rw [div_lt_iff₀ hpos] at hw1
  linarith

lemma mem_cone {y V : ℝ} (h1 : 1 ≤ y) (h2 : y ≤ V) : (1, y) ∈ QQ 1 (V + 1) :=
  ⟨le_rfl, le_rfl, h1, by linarith⟩

lemma cont_cone {F : ℝ → ℝ → ℝ} {V : ℝ} (hF : CQ F 1 (V + 1)) :
    ContinuousOn (fun y => F 1 y) (Icc 1 V) :=
  ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) (f := fun y : ℝ => ((1, y) : ℝ × ℝ)) hF
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hy => mem_cone hy.1 hy.2)

/-- `2m < r` on the initial cone -/
lemma mass_upper (e : Data) {V : ℝ} (hV : 1 < V) :
    2 * mm (lD e.dψ) (aD e.dψ) 1 V < (V - 1) / 2 := by
  have H := (rsol_D (Dom_init e.dcont (by linarith : (1 : ℝ) ≤ V + 1))).toAdm
  have hm := mem_cone hV.le (le_refl V)
  have h2 := H.one_sub hm hV
  have h3 := H.rr_pos hm hV
  have h4 : 0 < bb (lD e.dψ) (aD e.dψ) 1 V / gg (lD e.dψ) (aD e.dψ) 1 V :=
    div_pos (one_pos.trans_le (H.bb_ge_one hm)) (one_pos.trans_le (H.gg_ge_one hm))
  have h5 : rr (lD e.dψ) 1 V = (V - 1) / 2 := by
    rw [← LocMain.r_one (S := dev e) (dev_normalised e) hV.le]
    rfl
  rw [← h2, sub_pos, div_lt_one h3, h5] at h4
  exact h4

/-- Integration of a differential inequality -/
lemma integral_le {M M' θ : ℝ → ℝ} {c V : ℝ} (hV : 1 ≤ V) (hM : ContinuousOn M (Icc 1 V))
    (hθ : ContinuousOn θ (Icc 1 V)) (hd : ∀ y ∈ Ioo 1 V, HasDerivAt M (M' y) y)
    (h : ∀ y ∈ Ioo 1 V, c * θ y ^ 2 ≤ M' y) (h1 : M 1 = 0) :
    c * ∫ y in (1 : ℝ)..V, θ y ^ 2 ≤ M V := by
  have hint : IntervalIntegrable (fun y => θ y ^ 2) volume 1 V :=
    (hθ.pow 2).intervalIntegrable_of_Icc hV
  have hJc : ContinuousOn (fun v => ∫ y in (1 : ℝ)..v, θ y ^ 2) (Icc 1 V) := by
    have h := intervalIntegral.continuousOn_primitive_interval' hint
      (by rw [uIcc_of_le hV]; exact ⟨le_rfl, hV⟩)
    rwa [uIcc_of_le hV] at h
  have hJd : ∀ y ∈ Ioo 1 V, HasDerivAt (fun v => ∫ y in (1 : ℝ)..v, θ y ^ 2) (θ y ^ 2) y := by
    intro y hy
    have hn : Icc 1 V ∈ 𝓝 y := Icc_mem_nhds hy.1 hy.2
    refine intervalIntegral.integral_hasDerivAt_right
      (hint.mono_set (by rw [uIcc_of_le hy.1.le, uIcc_of_le hV]; exact Icc_subset_Icc_right hy.2.le))
      ?_ ((hθ.pow 2).continuousAt hn)
    exact ⟨Icc 1 V, hn, (hθ.pow 2).aestronglyMeasurable measurableSet_Icc⟩
  have hmono := le_of_deriv_nonneg (F := fun v => M v - c * ∫ y in (1 : ℝ)..v, θ y ^ 2)
    (F' := fun v => M' v - c * θ v ^ 2) hV (hM.sub (continuousOn_const.mul hJc))
    (fun y hy => (hd y hy).sub ((hJd y hy).const_mul c)) (fun y hy => sub_nonneg.2 (h y hy))
  simp only [h1, intervalIntegral.integral_same, mul_zero, sub_zero] at hmono
  linarith

/-- A lower bound of the mass if `1 - 2m/r ≥ g_*` on the initial cone -/
lemma mass_lower (e : Data) {θ : ℝ → ℝ} {k V : ℝ} (hV : 1 ≤ V)
    (hgap : ∀ y, 1 < y → y < V →
      gStar ≤ bb (lD e.dψ) (aD e.dψ) 1 y / gg (lD e.dψ) (aD e.dψ) 1 y)
    (hθ : ∀ y ∈ Icc 1 V, tt (lD e.dψ) (aD e.dψ) 1 y = k * θ y) (hθc : ContinuousOn θ (Icc 1 V)) :
    gStar * k ^ 2 / 4 * ∫ y in (1 : ℝ)..V, θ y ^ 2 ≤ mm (lD e.dψ) (aD e.dψ) 1 V := by
  have H := (rsol_D (Dom_init e.dcont (by linarith : (1 : ℝ) ≤ V + 1))).toAdm
  refine integral_le (M := fun v => mm (lD e.dψ) (aD e.dψ) 1 v)
    (M' := fun v => bb (lD e.dψ) (aD e.dψ) 1 v / gg (lD e.dψ) (aD e.dψ) 1 v * lD e.dψ 1 v *
      tt (lD e.dψ) (aD e.dψ) 1 v ^ 2 / 2) hV (cont_cone H.cont_mm) hθc
    (fun y hy => H.mm_v le_rfl le_rfl hy.1 (by linarith [hy.2] : y < V + 1)) (fun y hy => ?_)
    (mm_diag _ _ 1)
  have h1 := hgap y hy.1 hy.2
  have h2 := hθ y ⟨hy.1.le, hy.2.le⟩
  have h4 := (init e hy.1.le).1
  generalize bb (lD e.dψ) (aD e.dψ) 1 y / gg (lD e.dψ) (aD e.dψ) 1 y = f at h1 ⊢
  rw [h2, h4]
  have h3 := mul_le_mul_of_nonneg_right h1 (sq_nonneg (k * θ y))
  calc gStar * k ^ 2 / 4 * θ y ^ 2 = gStar * (k * θ y) ^ 2 / 4 := by ring
    _ ≤ f * (k * θ y) ^ 2 / 4 := by linarith
    _ = f * (1 / 2) * (k * θ y) ^ 2 / 2 := by ring

/-- The gap bound on the initial cone for a complete development. -/
lemma gap_of_complete (e : Data) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |e.ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |e.dψ v| ≤ I)
    (hc : (dev e).IngoingComplete) {y : ℝ} (hy : 1 < y) :
    gStar ≤ bb (lD e.dψ) (aD e.dψ) 1 y / gg (lD e.dψ) (aD e.dψ) 1 y := by
  have hD : (dev e).D = Q := (dev e).domain_eq hc
  have hmax : (dev e).IsMaximalOf e.ψ :=
    ⟨dev_normalised e, fun _ hv => dev_data e hv, fun _ hn hP => LocMain.sub_Dom hn hP⟩
  have hgap := (no_blow_up_at_infinity ((dev e).toC1Solution hD) (dev_normalised e) hω
    ⟨I, hmax.asympFlatWith hA⟩).2.2 1 y le_rfl hy
  have H := (rsol_D (Dom_init e.dcont (by linarith : (1 : ℝ) ≤ y + 1))).toAdm
  rw [← H.one_sub (mem_cone hy.le le_rfl) hy]
  exact hgap

lemma scale_bound (d : Data) {ω I c : ℝ} (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v| ≤ I) :
    ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d.scale c).ψ v| ≤ |c| * I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d.scale c).dψ v| ≤ |c| * I := fun v hv => by
  obtain ⟨h1, h2⟩ := hA v hv
  change (1 + (v - 1) / 2) ^ ω * |c * d.ψ v| ≤ |c| * I ∧
    (1 + (v - 1) / 2) ^ (ω + 1) * |c * d.dψ v| ≤ |c| * I
  rw [abs_mul, abs_mul]
  constructor
  · calc _ = |c| * ((1 + (v - 1) / 2) ^ ω * |d.ψ v|) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left h1 (abs_nonneg c)
  · calc _ = |c| * ((1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v|) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left h2 (abs_nonneg c)

/-- For a large amplitude the development is not complete. -/
lemma not_complete (d : Data) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v| ≤ I)
    (hne : ∃ v, 1 ≤ v ∧ d.ψ v ≠ 0) :
    ∃ a0, 0 < a0 ∧ ¬ (dev (d.scale a0)).IngoingComplete := by
  obtain ⟨v1, hv1, hth⟩ := tt_ne_zero d hω (fun v hv => (hA v hv).1) hne
  obtain ⟨V, hV⟩ : ∃ V, V = v1 + 1 := ⟨_, rfl⟩
  have hV1 : 1 < V := by linarith
  have hθc : ContinuousOn (fun y => tt (lD d.dψ) (aD d.dψ) 1 y) (Icc 1 V) :=
    cont_cone (rsol_D (Dom_init d.dcont (by linarith : (1 : ℝ) ≤ V + 1))).toAdm.cont_tt
  have hJ : 0 < ∫ y in (1 : ℝ)..V, tt (lD d.dψ) (aD d.dψ) 1 y ^ 2 :=
    intervalIntegral.integral_pos hV1 (hθc.pow 2) (fun y _ => sq_nonneg _)
      ⟨v1, ⟨hv1.le, by linarith⟩, by positivity⟩
  obtain ⟨J, hJdef⟩ : ∃ J, J = ∫ y in (1 : ℝ)..V, tt (lD d.dψ) (aD d.dψ) 1 y ^ 2 := ⟨_, rfl⟩
  rw [← hJdef] at hJ
  have hg := gStar_pos
  have hX : 0 < (V - 1) / (gStar * J) := div_pos (by linarith) (mul_pos hg hJ)
  obtain ⟨X, hXdef⟩ : ∃ X, X = (V - 1) / (gStar * J) := ⟨_, rfl⟩
  rw [← hXdef] at hX
  refine ⟨X + 1, by linarith, fun hc => ?_⟩
  have h1 := mass_lower (d.scale (X + 1)) hV1.le
    (fun y h1 _ => gap_of_complete (d.scale (X + 1)) hω (scale_bound d hA) hc h1)
    (fun y hy => tt_scale d (X + 1) hy.1) hθc
  have h2 := mass_upper (d.scale (X + 1)) hV1
  rw [← hJdef] at h1
  have h3 : gStar * (X + 1) ^ 2 * J < V - 1 := by linarith
  have h4 : X * (gStar * J) = V - 1 := by
    rw [hXdef]
    field_simp
  have h5 : 0 < gStar * J := mul_pos hg hJ
  nlinarith

/-- Completeness only depends on the data. -/
lemma complete_iff {S : Development} {d : Data} (H : S.IsMaximalOf d.ψ) :
    S.IngoingComplete ↔ Dom d.dψ = Q := by
  rw [S.ingoingComplete_iff, H.domain_eq]

lemma dev_isMaximalOf (d : Data) : (dev d).IsMaximalOf d.ψ :=
  ⟨dev_normalised d, fun _ hv => dev_data d hv, fun _ hn hP => LocMain.sub_Dom hn hP⟩

/-- The family `t ↦ t a ψ` depends continuously on `t`. -/
lemma family_cont (d : Data) (a : ℝ) (t0 V ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
      ∀ v ∈ Icc 1 V, |(d.scale (t * a)).dψ v - (d.scale (t0 * a)).dψ v| ≤ ε := by
  obtain ⟨C, hC⟩ := (isCompact_Icc (a := (1 : ℝ)) (b := V)).exists_bound_of_continuousOn
    (d.dcont.mono (fun y hy => hy.1))
  have h1 : Tendsto (fun t : ℝ => |t - t0| * (|a| * |C|)) (𝓝[Icc (0 : ℝ) 1] t0) (𝓝 0) := by
    have h2 : Continuous (fun t : ℝ => |t - t0| * (|a| * |C|)) := by fun_prop
    have h3 := h2.tendsto t0
    rw [sub_self, abs_zero, zero_mul] at h3
    exact h3.mono_left nhdsWithin_le_nhds
  filter_upwards [h1.eventually_le_const hε] with t ht v hv
  change |t * a * d.dψ v - t0 * a * d.dψ v| ≤ ε
  have h4 : t * a * d.dψ v - t0 * a * d.dψ v = (t - t0) * (a * d.dψ v) := by ring
  rw [h4, abs_mul, abs_mul]
  refine le_trans ?_ ht
  have h5 : |d.dψ v| ≤ |C| := (hC v hv).trans (le_abs_self C)
  gcongr

end CorC

open Loc CorC

/-- **Corollary C for characteristic data.** For every profile `ψ ≢ 0` with fall-off of an order
`ω > 1/2` there is an amplitude `c > 0` such that the maximal development of the data `c ψ` is a
naked singularity. -/
theorem exists_naked_singularity (d : Data) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v| ≤ I)
    (hne : ∃ v, 1 ≤ v ∧ d.ψ v ≠ 0) :
    ∃ c : ℝ, 0 < c ∧ ∀ S : Development, S.IsMaximalOf (fun v => c * d.ψ v) →
      ∃ us, S.NakedSingularity us := by
  obtain ⟨a, ha, hna⟩ := not_complete d hω hA hne
  -- for every family of maximal developments of the data `t a ψ`
  have key : ∀ S : ℝ → Development, (∀ t, (S t).IsMaximalOf (d.scale (t * a)).ψ) →
      ∃ us, (S (sSup {t ∈ Icc (0 : ℝ) 1 | Dom (d.scale (t * a)).dψ = Q})).NakedSingularity us := by
    intro S hS
    have hset : {t ∈ Icc (0 : ℝ) 1 | Dom (d.scale (t * a)).dψ = Q} =
        {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} := by
      ext t
      simp only [mem_ofPred_eq, complete_iff (hS t)]
    rw [hset]
    refine critical_naked_singularity_of_data (fun t => d.scale (t * a)) S (fun t _ => hS t)
      (fun t0 _ V ε hε => family_cont d a t0 V ε hε) (I := a * |I|) hω (fun t ht v hv => ?_) ?_ ?_
    · obtain ⟨h1, h2⟩ := scale_bound d (c := t * a) hA v hv
      have h3 : |t * a| * I ≤ a * |I| := by
        rw [abs_mul, abs_of_pos ha, abs_of_nonneg ht.1]
        calc t * a * I ≤ t * a * |I| :=
              mul_le_mul_of_nonneg_left (le_abs_self I) (mul_nonneg ht.1 ha.le)
          _ ≤ 1 * a * |I| := by
              have := ht.2
              gcongr
          _ = a * |I| := by ring
      exact ⟨h1.trans h3, h2.trans h3⟩
    · rw [complete_iff (hS 0), zero_mul]
      exact dom_zero d
    · rw [complete_iff (hS 1), one_mul, ← complete_iff (dev_isMaximalOf (d.scale a))]
      exact hna
  set ts : ℝ := sSup {t ∈ Icc (0 : ℝ) 1 | Dom (d.scale (t * a)).dψ = Q} with hts
  have h0mem : (0 : ℝ) ∈ {t ∈ Icc (0 : ℝ) 1 | Dom (d.scale (t * a)).dψ = Q} :=
    ⟨⟨le_rfl, zero_le_one⟩, by rw [zero_mul]; exact dom_zero d⟩
  have hts0 : 0 ≤ ts := le_csSup ⟨1, fun t ht => ht.1.2⟩ h0mem
  refine ⟨ts * a, ?_, fun S hS => ?_⟩
  · -- the critical parameter is not `0`, because flat space is complete
    rcases hts0.eq_or_lt with h | h
    · exfalso
      obtain ⟨us, h1⟩ := key (fun t => dev (d.scale (t * a))) (fun t => dev_isMaximalOf _)
      have h2 : (dev (d.scale (ts * a))).D = Q := by
        rw [← h, zero_mul]
        exact dom_zero d
      have h3 : ((us, us) : ℝ × ℝ) ∈ (dev (d.scale (ts * a))).D := by
        rw [h2]
        exact ⟨h1.one_lt.le, le_rfl⟩
      rw [h1.domain] at h3
      exact lt_irrefl _ h3.2.1
    · exact mul_pos h ha
  · -- an arbitrary maximal development of the critical data
    classical
    obtain ⟨us, h1⟩ := key (fun t => if t = ts then S else dev (d.scale (t * a))) (fun t => by
      by_cases h : t = ts
      · simp only [h, ite_true]
        exact hS
      · simp only [h, ite_false]
        exact dev_isMaximalOf _)
    refine ⟨us, ?_⟩
    simpa only [ite_true] using h1

lemma CorC.sample_ne (v : ℝ) : (1 + v ^ 2 : ℝ) ≠ 0 := by positivity

lemma CorC.sample_cont0 : Continuous (fun v : ℝ => 1 + v ^ 2) := by fun_prop

lemma CorC.sample_cont : Continuous (fun v : ℝ => (1 + v ^ 2)⁻¹) :=
  CorC.sample_cont0.inv₀ CorC.sample_ne

lemma CorC.sample_dcont : Continuous (fun v : ℝ => -(2 * v) / (1 + v ^ 2) ^ 2) := by
  have h1 : Continuous (fun v : ℝ => -(2 * v)) := by fun_prop
  exact h1.div (CorC.sample_cont0.pow 2) (fun v => pow_ne_zero 2 (CorC.sample_ne v))

lemma CorC.sample_deriv (v : ℝ) :
    HasDerivAt (fun v : ℝ => (1 + v ^ 2)⁻¹) (-(2 * v) / (1 + v ^ 2) ^ 2) v := by
  have h1 : HasDerivAt (fun v : ℝ => 1 + v ^ 2) (2 * v) v :=
    ((hasDerivAt_pow 2 v).const_add 1).congr_deriv (by norm_num)
  exact h1.fun_inv (CorC.sample_ne v)

/-- An explicit profile: `ψ(v) = 1/(1 + v²)`. -/
def sampleData : Data where
  ψ := fun v => (1 + v ^ 2)⁻¹
  dψ := fun v => -(2 * v) / (1 + v ^ 2) ^ 2
  cont := CorC.sample_cont.continuousOn
  dcont := CorC.sample_dcont.continuousOn
  deriv := fun v _ => CorC.sample_deriv v

/-- There are `C¹` data on the initial cone with fall-off of order `1` whose maximal development is
a naked singularity. The profile is explicit, the amplitude `c` is not. -/
theorem naked_singularity_sample :
    ∃ c : ℝ, 0 < c ∧ ∃ S : Development, S.IsMaximalOf (fun v => c * (1 + v ^ 2)⁻¹) ∧
      ∃ us, S.NakedSingularity us := by
  suffices h : ∃ c : ℝ, 0 < c ∧ ∀ S : Development, S.IsMaximalOf (fun v => c * sampleData.ψ v) →
      ∃ us, S.NakedSingularity us by
    obtain ⟨c, hc, h1⟩ := h
    obtain ⟨S, hS⟩ := exists_maximal_development (sampleData.scale c)
    exact ⟨c, hc, S, hS, h1 S hS⟩
  refine exists_naked_singularity sampleData (ω := 1) (I := 1) (by norm_num) (fun v hv => ?_)
    ⟨1, le_rfl, by change ((1 : ℝ) + 1 ^ 2)⁻¹ ≠ 0; norm_num⟩
  have h0 : 0 < 1 + v ^ 2 := by positivity
  change (1 + (v - 1) / 2) ^ (1 : ℝ) * |(1 + v ^ 2)⁻¹| ≤ 1 ∧
    (1 + (v - 1) / 2) ^ ((1 : ℝ) + 1) * |-(2 * v) / (1 + v ^ 2) ^ 2| ≤ 1
  have h2 : ((1 : ℝ) + 1) = ((2 : ℕ) : ℝ) := by norm_num
  rw [Real.rpow_one, h2, Real.rpow_natCast, abs_of_pos (inv_pos.2 h0), abs_div, abs_neg,
    abs_of_pos (by linarith : (0 : ℝ) < 2 * v), abs_of_pos (by positivity : 0 < (1 + v ^ 2) ^ 2)]
  constructor
  · rw [← div_eq_mul_inv, div_le_one h0]
    nlinarith
  · rw [← mul_div_assoc, div_le_one (by positivity)]
    have h3 : (1 + (v - 1) / 2) ^ 2 ≤ v ^ 2 := by nlinarith
    have h4 : 2 * v ≤ 1 + v ^ 2 := by nlinarith [sq_nonneg (v - 1)]
    calc (1 + (v - 1) / 2) ^ 2 * (2 * v) ≤ v ^ 2 * (1 + v ^ 2) := by gcongr
      _ ≤ (1 + v ^ 2) ^ 2 := by nlinarith

end ScalarCollapse
