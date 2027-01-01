import ScalarCollapse.CauchyLimit
import ScalarCollapse.CauchyStrip
import ScalarCollapse.CauchyFarE
import ScalarCollapse.FarEBounds
import ScalarCollapse.FarEDecay

/-!
# Uniform bounds near a limit of complete developments (Lemma 10 of `solution.md`)
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

namespace CauchyNear

/-! ### The past of `(0, V)` in `E` -/

/-- The past of `(0, V)` in `E`. -/
def Pa (V : ℝ) : Set (ℝ × ℝ) := {p | p ∈ E ∧ p.1 ≤ 0 ∧ p.2 ≤ V}

lemma isCompact_Pa (V : ℝ) : IsCompact (Pa V) := by
  have h1 : IsClosed (Pa V) := by
    have e : Pa V = ({p : ℝ × ℝ | 0 ≤ p.1 + p.2} ∩ {p : ℝ × ℝ | p.1 ≤ p.2}) ∩
        ({p : ℝ × ℝ | p.1 ≤ 0} ∩ {p : ℝ × ℝ | p.2 ≤ V}) := rfl
    rw [e]
    exact ((isClosed_le continuous_const (continuous_fst.add continuous_snd)).inter
      (isClosed_le continuous_fst continuous_snd)).inter
      ((isClosed_le continuous_fst continuous_const).inter
        (isClosed_le continuous_snd continuous_const))
  have h2 : Pa V ⊆ Icc (-V) 0 ×ˢ Icc 0 V := by
    rintro ⟨u, v⟩ ⟨⟨h1, h2⟩, h3, h4⟩
    simp only at h1 h2 h3 h4
    exact ⟨⟨by show -V ≤ u; linarith, h3⟩, ⟨by show 0 ≤ v; linarith, h4⟩⟩
  exact (isCompact_Icc.prod isCompact_Icc).of_isClosed_subset h1 h2

/-- A continuous function on the past of `(0, V)` is bounded. -/
lemma bdd_Pa {V : ℝ} {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Pa V)) :
    ∃ A, 0 ≤ A ∧ ∀ u v, (u, v) ∈ E → u ≤ 0 → v ≤ V → |F u v| ≤ A := by
  obtain ⟨A, hA⟩ := (isCompact_Pa V).exists_bound_of_continuousOn hF
  refine ⟨max A 0, le_max_right _ _, fun u v h h1 h2 => ?_⟩
  have h3 := hA (u, v) ⟨h, h1, h2⟩
  rw [Real.norm_eq_abs] at h3
  exact h3.trans (le_max_left _ _)

/-- A positive continuous function on the past of `(0, V)` has a positive lower bound. -/
lemma pos_Pa {V : ℝ} {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Pa V))
    (h0 : ∀ u v, (u, v) ∈ E → u ≤ 0 → v ≤ V → 0 < F u v) :
    ∃ c, 0 < c ∧ ∀ u v, (u, v) ∈ E → u ≤ 0 → v ≤ V → c ≤ F u v := by
  obtain ⟨c, hc, hc'⟩ := (isCompact_Pa V).exists_forall_le' hF (a := 0)
    (fun p hp => h0 p.1 p.2 hp.1 hp.2.1 hp.2.2)
  exact ⟨c, hc, fun u v h h1 h2 => hc' (u, v) ⟨h, h1, h2⟩⟩

lemma Pa_subset {S : CauchyDev} {V : ℝ} (hG : S.Good 0 V) : Pa V ⊆ S.D :=
  fun p hp => (hG p.1 p.2 hp.1 hp.2.1 hp.2.2).1

lemma mem_E_zero {V : ℝ} (hV : 0 ≤ V) : ((0, V) : ℝ × ℝ) ∈ E :=
  ⟨by show 0 ≤ 0 + V; linarith, hV⟩

/-- The points of the past boundary `{v = V, -V ≤ u ≤ 0}`. -/
lemma mem_E_seg {V x : ℝ} (hV : 0 ≤ V) (h1 : -V ≤ x) (h2 : x ≤ 0) : ((x, V) : ℝ × ℝ) ∈ E :=
  ⟨by show 0 ≤ x + V; linarith, by show x ≤ V; linarith⟩

/-- `|y| ≤ A + 1` if `|x| ≤ A` and `|y - x| ≤ 1`. -/
lemma near_abs {x y A : ℝ} (hx : |x| ≤ A) (hy : |y - x| ≤ 1) : |y| ≤ A + 1 := by
  have h1 := abs_le.1 hx
  have h2 := abs_le.1 hy
  exact abs_le.2 ⟨by linarith, by linarith⟩

/-! ### Openness in the parameter -/

variable (S : ℝ → CauchyDev) {t0 : ℝ}

/-- If the past of `(0, V)` is good for `t0`, then for all parameters near `t0`; and
`r(0, V)` changes by at most `1`. -/
lemma good_near (hdep : ContDepAt S t0) {V ρ : ℝ} (hV : 0 ≤ V) (hG : (S t0).Good 0 V)
    (hr : ρ + 1 ≤ (S t0).r 0 V) :
    ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, (S t).Good 0 V ∧ ρ ≤ (S t).r 0 V := by
  have h0D : (0, V) ∈ (S t0).D := (hG 0 V (mem_E_zero hV) le_rfl le_rfl).1
  obtain ⟨c, hc, hcl⟩ := pos_Pa ((S t0).lam_C1.cont.mono (Pa_subset hG))
    (fun u v h h1 h2 => (hG u v h h1 h2).2)
  filter_upwards [hdep.before 0 V le_rfl h0D (min (c / 2) 1) (lt_min (by linarith) one_pos)]
    with t ht
  obtain ⟨hD, hb⟩ := ht
  refine ⟨fun u v h h1 h2 => ⟨(S t).D_past 0 V u v hD h h1 h2, ?_⟩, ?_⟩
  · have h3 := (abs_le.1 ((hb u v h h1 h2).2.1.trans (min_le_left _ _))).1
    have h4 := hcl u v h h1 h2
    linarith
  · have h3 := (abs_le.1 ((hb 0 V (mem_E_zero hV) le_rfl le_rfl).1.trans (min_le_right _ _))).1
    linarith

/-- Bounds on the past boundary `{v = V, -V ≤ u ≤ 0}` of the far region that hold for all
parameters near `t0`. -/
lemma start_near (hdep : ContDepAt S t0) {V : ℝ} (hV : 0 ≤ V) (hG : (S t0).Good 0 V)
    (hn : (S t0).nu (-V) V < 0) :
    ∃ N, 1 ≤ N ∧ ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, ∀ x, -V ≤ x → x ≤ 0 →
      -(S t).nu x V ≤ N ∧ |(S t).be x V| ≤ N := by
  have h0D : (0, V) ∈ (S t0).D := (hG 0 V (mem_E_zero hV) le_rfl le_rfl).1
  have hsub := Pa_subset hG
  have h0V : (0 : ℝ) ≤ -V + V := by linarith
  obtain ⟨A1, hA1, b1⟩ := bdd_Pa ((S t0).nu_C1.cont.mono hsub)
  obtain ⟨A2, hA2, b2⟩ := bdd_Pa ((S t0).φ_C1.cont.mono hsub)
  obtain ⟨A3, hA3, b3⟩ := bdd_Pa ((S t0).r_C1.cont.mono hsub)
  obtain ⟨A4, hA4, b4⟩ := bdd_Pa ((S t0).φu_C1.cont.mono hsub)
  -- `ν < 0` on the whole ray from `Σ`, so `-ν` has a positive lower bound on the segment
  obtain ⟨c, hc, hcn⟩ : ∃ c, 0 < c ∧ ∀ x ∈ Icc (-V) 0, c ≤ -(S t0).nu x V := by
    have hc1 : ContinuousOn (fun x => -(S t0).nu x V) (Icc (-V) 0) :=
      ((S t0).cont_line_u (S t0).nu_C1.cont h0D h0V).neg
    exact isCompact_Icc.exists_forall_le' hc1 (a := 0)
      (fun x hx => neg_pos.2 ((S t0).nu_neg_of_init ((S t0).mem_u h0D h0V hx) hn))
  have hQ : 0 ≤ (A3 + 1) * (A4 + 1) / (c / 2) := by positivity
  refine ⟨1 + A1 + (A2 + 1) + (A3 + 1) * (A4 + 1) / (c / 2), by linarith, ?_⟩
  filter_upwards [hdep.before 0 V le_rfl h0D (min (c / 2) 1) (lt_min (by linarith) one_pos)]
    with t ht x hx1 hx2
  have hE := mem_E_seg hV hx1 hx2
  obtain ⟨d1, _, d3, _, d5, d6, _⟩ := ht.2 x V hE hx2 le_rfl
  have hle : min (c / 2) 1 ≤ 1 := min_le_right _ _
  -- the values for `t0`
  have a1 := b1 x V hE hx2 le_rfl
  have a2 := b2 x V hE hx2 le_rfl
  have a3 := b3 x V hE hx2 le_rfl
  have a4 := b4 x V hE hx2 le_rfl
  -- the values for `t`
  have g1 : |(S t).nu x V| ≤ A1 + 1 := near_abs a1 (d3.trans hle)
  have g2 : |(S t).φ x V| ≤ A2 + 1 := near_abs a2 (d5.trans hle)
  have g3 : |(S t).r x V| ≤ A3 + 1 := near_abs a3 (d1.trans hle)
  have g4 : |(S t).φu x V| ≤ A4 + 1 := near_abs a4 (d6.trans hle)
  have g5 : c / 2 ≤ |(S t).nu x V| := by
    have h1 := hcn x ⟨hx1, hx2⟩
    have h2 := (abs_le.1 (d3.trans (min_le_left _ _))).2
    have h3 := neg_le_abs ((S t).nu x V)
    linarith
  constructor
  · have := neg_le_abs ((S t).nu x V)
    linarith
  · have h1 : |(S t).r x V * (S t).φu x V / (S t).nu x V| ≤ (A3 + 1) * (A4 + 1) / (c / 2) := by
      rw [abs_div, abs_mul]
      exact div_le_div₀ (by positivity) (mul_le_mul g3 g4 (abs_nonneg _) (by linarith))
        (by linarith) g5
    have h2 : |(S t).be x V| ≤ |(S t).φ x V| + |(S t).r x V * (S t).φu x V / (S t).nu x V| :=
      abs_add_le _ _
    linarith

/-- A bound for `φ` on the past of `(0, V)` that holds for all parameters near `t0`. -/
lemma phi_near (hdep : ContDepAt S t0) {V : ℝ} (hV : 0 ≤ V) (hG : (S t0).Good 0 V) :
    ∃ Φ, 0 ≤ Φ ∧ ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, ∀ u v, (u, v) ∈ E → u ≤ 0 → v ≤ V →
      |(S t).φ u v| ≤ Φ := by
  have h0D : (0, V) ∈ (S t0).D := (hG 0 V (mem_E_zero hV) le_rfl le_rfl).1
  obtain ⟨A, hA, b⟩ := bdd_Pa ((S t0).φ_C1.cont.mono (Pa_subset hG))
  refine ⟨A + 1, by linarith, ?_⟩
  filter_upwards [hdep.before 0 V le_rfl h0D 1 one_pos] with t ht u v h h1 h2
  exact near_abs (b u v h h1 h2) (ht.2 u v h h1 h2).2.2.2.2.1

/-! ### The mass on the cone `{u = 0}` -/

/-- `m(0, ·)` is nondecreasing on a cone in the domain. -/
lemma m_mono_cone (S : CauchyDev) {v w : ℝ} (hv : 0 ≤ v) (hvw : v ≤ w) (h : (0, w) ∈ S.D) :
    S.m 0 v ≤ S.m 0 w := by
  have hmem : ∀ y ∈ Icc v w, (0, y) ∈ S.D := fun y hy => S.mem_v h (by linarith) hv hy
  refine le_of_deriv_nonneg (F := fun y => S.m 0 y) hvw
    (S.cont_line_v S.m_C1E.cont h (by linarith) hv)
    (fun y hy => S.m_v (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1]) (by linarith [hy.1]))
    (fun y hy => ?_)
  have hy0 : 0 < y := by linarith [hy.1]
  have hD := hmem y ⟨hy.1.le, hy.2.le⟩
  have h1 := S.nu_neg_off hD le_rfl hy0
  have h2 := S.Om_pos 0 y hD
  have h3 : 0 ≤ 2 * S.r 0 y ^ 2 * -S.nu 0 y * S.φv 0 y ^ 2 / S.Om 0 y := by
    have : 0 ≤ -S.nu 0 y := by linarith
    positivity
  have h4 : -(2 * S.r 0 y ^ 2 * S.nu 0 y * S.φv 0 y ^ 2 / S.Om 0 y) =
      2 * S.r 0 y ^ 2 * -S.nu 0 y * S.φv 0 y ^ 2 / S.Om 0 y := by ring
  rw [h4]
  exact h3

end CauchyNear

/-- For all parameters near `t0`, whether the development is complete or not, the region between `Σ`
and the cone `{u = 0}` is good, and the data induced on this cone satisfy uniform bounds. -/
theorem near_uniform (S : ℝ → CauchyDev) {t0 : ℝ}
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal) (ht0 : t0 ∈ Icc (0 : ℝ) 1)
    (hdep : ContDepAt S t0) {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hω1 : ω < 1) (hK : 1 ≤ K)
    (hs0 : 1 ≤ s0) (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0)
    (hf : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, (S s).Complete) :
    ∃ V M C : ℝ, 1 ≤ V ∧ 1 ≤ M ∧ 1 ≤ C ∧ ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
      (∀ v, 0 ≤ v → (S t).Good 0 v) ∧ (∀ v, 0 ≤ v → (S t).m 0 v ≤ M) ∧
      ∀ v, V ≤ v → v ≤ C * (S t).r 0 v ∧ (S t).r 0 v ≤ C * v ∧
        |(S t).al 0 v| ≤ C * v ^ (-ω) ∧ |(S t).da 0 v| ≤ C * v ^ (-(1 + ω)) := by
  -- (1) what is known about `S t0`, and the constant of the bounds on `Σ`
  obtain ⟨K', hK', hσ⟩ := sigma_uniform S hdep hω hK hs0 hA
  have hσ0 : (S t0).SigmaB ω K' s0 := hσ.self_of_nhdsWithin ht0
  have hG0 := limit_good S (hmax t0 ht0) hdep hω hK hs0 hA hf
  obtain ⟨b, C1, hC1, hr1⟩ := limit_r S (hmax t0 ht0) hdep hω hK hs0 hA hf
  -- the choice of `V`
  obtain ⟨V, hVs, hVb, hVr⟩ : ∃ V, s0 + 10 * K' ^ 4 ≤ V ∧ b ≤ V ∧
      C1 * (20 * K' ^ 3 + 1) ≤ V :=
    ⟨max (s0 + 10 * K' ^ 4) (max b (C1 * (20 * K' ^ 3 + 1))), le_max_left _ _,
      (le_max_left _ _).trans (le_max_right _ _), (le_max_right _ _).trans (le_max_right _ _)⟩
  have hsV : s0 ≤ V := by
    have : 0 ≤ 10 * K' ^ 4 := by positivity
    linarith
  have hV1 : 1 ≤ V := hs0.trans hsV
  have hV0 : 0 ≤ V := by linarith
  have hrV : 20 * K' ^ 3 + 1 ≤ (S t0).r 0 V :=
    le_of_mul_le_mul_left (hVr.trans (hr1 V hVb)) (by linarith)
  have hnV : (S t0).nu (-V) V < 0 := by
    have h1 := hσ0.nu_ge V hsV
    have h2 : 0 < 1 / K' := by positivity
    linarith
  -- (2), (4) constants for the past of `(0, V)`
  have hgood := CauchyNear.good_near S hdep hV0 (hG0 V hV0) hrV
  obtain ⟨N0, hN0, hstart⟩ := CauchyNear.start_near S hdep hV0 (hG0 V hV0) hnV
  obtain ⟨N, hN1, hN2, hN3⟩ : ∃ N, 1 ≤ N ∧ N0 ≤ N ∧ K' * V ≤ N :=
    ⟨max N0 (K' * V), hN0.trans (le_max_left _ _), le_max_left _ _, le_max_right _ _⟩
  -- (5) the constants of the far region: first `C0`, then `V1`, then `Φ`, then `C'`
  obtain ⟨C0, hC0, hbounds⟩ := farE_bounds (ω := ω) hV1 hK' hN1
  obtain ⟨V1, hVV1, hdecay⟩ := farE_decay (ω := ω) (by linarith) hω1 hV1 hK' hN1 hC0
  have hV10 : 0 ≤ V1 := hV0.trans hVV1
  obtain ⟨Φ, hΦ, hphi⟩ := CauchyNear.phi_near S hdep hV10 (hG0 V1 hV10)
  obtain ⟨C', hC', hdec⟩ := hdecay Φ hΦ
  refine ⟨V, K', max C0 C', hV1, hK', hC0.trans (le_max_left _ _), ?_⟩
  filter_upwards [hσ, hgood, hstart, hphi, self_mem_nhdsWithin] with t hσt hgt hst hpt ht
  -- (3) the region between `Σ` and the cone is good, and the equations hold for `v ≥ V`
  obtain ⟨hGt, hbd⟩ := strip (S t) (hmax t ht) hK' hs0 hσt hVs hgt.1 hgt.2
  obtain ⟨T, e1, e2, e3, e4, e5, e6, e7, e8⟩ := exists_farE (S t) hV1 hGt
    (fun u v h1 h2 h3 => by
      obtain ⟨g1, _, g3, _, g5⟩ := hbd u v h1 h2 h3
      exact ⟨g1, g3, g5⟩)
  have hOS : T.OnSigma ω K' := onSigma_of (S t) e1 e2 e3 e4 e5 e6 e7 e8 hK' hs0 hσt hsV
  have hbe : ∀ u v, T.be u v = (S t).be u v := fun u v => by
    unfold FarE.be be
    rw [e5, e7]
    rfl
  have hal : ∀ u v, T.al u v = (S t).al u v := fun u v => by
    unfold FarE.al al
    rw [e5, e6]
    rfl
  have hStart : T.Start K' N := {
    r_ge := fun u v h1 h2 h3 => by
      rw [e1]
      exact (hbd u v h1 h2 h3).2.1
    rS_le := by
      rw [e1]
      exact (hσt.r_le V hsV).trans hN3
    nu_le := fun x h1 h2 => by
      rw [e3]
      exact (hst x h1 h2).1.trans hN2
    be_le := fun x h1 h2 => by
      rw [hbe]
      exact (hst x h1 h2).2.trans hN2 }
  have hB : T.Bounds C0 := hbounds T hOS hStart
  have hD := hdec T hOS hB hStart.be_le (fun u v h1 h2 h3 h4 => by
    rw [e5]
    exact hpt u v (CauchyNear.mem_E_seg (hV0.trans h1) h3 h4) h4 h2)
  refine ⟨hGt, fun v hv => ?_, fun v hv => ?_⟩
  · -- (6) the mass
    have h1 : -max v V ≤ (0 : ℝ) := by linarith [hv.trans (le_max_left v V)]
    exact (CauchyNear.m_mono_cone (S t) hv (le_max_left v V)
      (hGt _ (hv.trans (le_max_left v V)) 0 _ (CauchyNear.mem_E_zero (hv.trans (le_max_left v V)))
        le_rfl le_rfl).1).trans (hbd 0 (max v V) (le_max_right v V) h1 le_rfl).2.2.2.1
  · -- the bounds on the cone for `v ≥ V`
    have hv0 : 0 ≤ v := hV0.trans hv
    have h1 : -v ≤ (0 : ℝ) := by linarith
    have h2 := hB.r_ge 0 v hv h1 le_rfl
    have h3 := hB.r_le 0 v hv h1 le_rfl
    have hr0 := (T.r_pos 0 v hv h1 le_rfl).le
    obtain ⟨h4, h5⟩ := hD v hv
    rw [hal] at h4
    rw [e8] at h5
    rw [e1] at h2 h3 hr0
    refine ⟨h2.trans ?_, h3.trans ?_, h4.trans ?_, h5.trans ?_⟩
    · exact mul_le_mul_of_nonneg_right (le_max_left _ _) hr0
    · exact mul_le_mul_of_nonneg_right (le_max_left _ _) hv0
    · exact mul_le_mul_of_nonneg_right (le_max_right _ _) (Real.rpow_nonneg hv0 _)
    · exact mul_le_mul_of_nonneg_right (le_max_right _ _) (Real.rpow_nonneg hv0 _)

end CauchyDev

end ScalarCollapse
