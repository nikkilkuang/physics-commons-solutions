import ScalarCollapse.CauchyFull
import ScalarCollapse.CauchyFar
import ScalarCollapse.CauchyPart
import ScalarCollapse.CauchyPartData
import ScalarCollapse.Main

/-!
# Alternative (b) for Cauchy data on `ℝ³`

A future development of asymptotically flat, spherically symmetric Cauchy data on `ℝ³` with a
regular centre, in which all radial null geodesics are complete to the future, does not blow up at
infinity in the sense of Luk–Oh, Definition 3.12; it scatters globally in BV. This is Corollary D of
`solution.md` (for the statements of (S) about null infinity see `NullInfinity.lean`).
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

/-- Asymptotic flatness of order `ω` implies the same for every smaller positive order. -/
lemma AsympFlat.mono {S : CauchyDev} {ω ω' : ℝ} (h : ω' ≤ ω) (hA : S.AsympFlat ω) :
    S.AsympFlat ω' := by
  obtain ⟨K, s0, hK, hs0, hb⟩ := hA
  refine ⟨K, s0, hK, hs0, fun s hs => ?_⟩
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8⟩ := hb s hs
  have hs1 : 1 ≤ s := hs0.trans hs
  have e1 : s ^ ω' ≤ s ^ ω := Real.rpow_le_rpow_of_exponent_le hs1 h
  have e2 : s ^ (ω' + 1) ≤ s ^ (ω + 1) := Real.rpow_le_rpow_of_exponent_le hs1 (by linarith)
  exact ⟨h1, h2, h3, h4, (mul_le_mul_of_nonneg_right e1 (abs_nonneg _)).trans h5,
    (mul_le_mul_of_nonneg_right e1 (abs_nonneg _)).trans h6,
    (mul_le_mul_of_nonneg_right e1 (abs_nonneg _)).trans h7,
    (mul_le_mul_of_nonneg_right e2 (abs_nonneg _)).trans h8⟩

lemma tendsto_r {S : CauchyDev} {b C : ℝ} (hC : 1 ≤ C) (h : ∀ v, b ≤ v → v ≤ C * S.r 0 v) :
    Tendsto (fun v => S.r 0 v) atTop atTop := by
  have h1 : Tendsto (fun v : ℝ => v / C) atTop atTop :=
    tendsto_id.atTop_div_const (by linarith)
  refine tendsto_atTop_mono' atTop ?_ h1
  filter_upwards [eventually_ge_atTop b] with v hv
  rw [div_le_iff₀' (by linarith)]
  exact h v hv

lemma cont_cone {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) (X : ℝ) :
    ContinuousOn (fun x => F 1 x) (Icc 1 X) :=
  hF.comp (f := fun x : ℝ => ((1, x) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hx => ⟨le_rfl, hx.1⟩)

/-- The data that a complete development induces on the outgoing cone from the centre of `Σ` satisfy
the bounds of Luk–Oh, Definition 2.9, with the exponent `ω`. (Luk–Oh require an order greater than
one; in `complete_scatters` the exponent is `min ω (3/4)`.) -/
theorem IsPart.asympFlat {S : CauchyDev} (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {ω : ℝ} (hω : 0 < ω) {b C : ℝ} (hb : 1 ≤ b) (hC : 1 ≤ C)
    (hdec : ∀ v, b ≤ v → v ≤ C * S.r 0 v ∧ S.r 0 v ≤ C * v ∧
      |S.al 0 v| ≤ C * v ^ (-ω) ∧ |S.al_v 0 v / S.lam 0 v| ≤ C * v ^ (-(1 + ω)))
    {T : C1Solution} {h : ℝ → ℝ} (hT : S.IsPart T h) : T.AsympFlat ω := by
  obtain ⟨-, hP, hPv⟩ := hT.data hD hl
  have h00 : ((0, 0) : ℝ × ℝ) ∈ S.D := by
    rw [hD]; exact ⟨by norm_num, le_rfl⟩
  have hh0 : h 0 = 1 := by
    rw [hT.h_eq 0 le_rfl, S.r_centre 0 h00]; norm_num
  have hTr : ∀ v, 0 ≤ v → T.r 1 (h v) = S.r 0 v := fun v hv => by
    rw [← hh0]; exact hT.r_eq 0 v le_rfl hv
  have hb0 : 0 < b := by linarith
  -- the bounded part of the cone
  have cr := cont_cone T.r_C1.cont (h b)
  have cP := cont_cone T.P_C1.cont (h b)
  have cPv := cont_cone T.P_C1.cont_v (h b)
  have hr1 : ∀ x ∈ Icc 1 (h b), 0 < 1 + T.r 1 x := by
    intro x hx
    obtain ⟨v, hv, rfl⟩ : x ∈ h '' Ici 0 := by rw [hT.surj]; exact hx.1
    have hv0 : (0 : ℝ) ≤ v := hv
    rw [hTr v hv0]
    have hm : (0, v) ∈ S.D := by rw [hD]; exact ⟨by show (0 : ℝ) ≤ 0 + v; linarith, hv0⟩
    rcases hv0.eq_or_lt with h' | h'
    · rw [← h', S.r_centre 0 h00]; norm_num
    · have := S.r_pos 0 v hm h'
      linarith
  have c1 : ContinuousOn (fun x => (1 + T.r 1 x) ^ ω * |T.P 1 x|) (Icc 1 (h b)) :=
    ((continuousOn_const.add cr).rpow_const (fun x hx => Or.inl (hr1 x hx).ne')).mul cP.abs
  have c2 : ContinuousOn (fun x => (1 + T.r 1 x) ^ (ω + 1) * |T.P_v 1 x|) (Icc 1 (h b)) :=
    ((continuousOn_const.add cr).rpow_const (fun x hx => Or.inl (hr1 x hx).ne')).mul cPv.abs
  obtain ⟨I1, hI1⟩ := (isCompact_Icc.image_of_continuousOn c1).bddAbove
  obtain ⟨I2, hI2⟩ := (isCompact_Icc.image_of_continuousOn c2).bddAbove
  -- the far part of the cone
  have hfar : ∀ v, b ≤ v → (1 + T.r 1 (h v)) ^ ω * |T.P 1 (h v)| ≤ (2 * C) ^ ω * C ∧
      (1 + T.r 1 (h v)) ^ (ω + 1) * |T.P_v 1 (h v)| ≤ (2 * C) ^ (ω + 1) * C := by
    intro v hv
    have hv1 : 1 ≤ v := hb.trans hv
    have hv0 : 0 < v := by linarith
    obtain ⟨d1, d2, d3, d4⟩ := hdec v hv
    have hm : (0, v) ∈ S.D := by rw [hD]; exact ⟨by show (0 : ℝ) ≤ 0 + v; linarith, hv0.le⟩
    have hrp := S.r_pos 0 v hm hv0
    have hlp : 0 < S.lam 0 v := hl 0 v (hD ▸ hm)
    rw [hTr v hv0.le, hP v hv0, hPv v hv0]
    have e0 : 1 + S.r 0 v ≤ 2 * C * v := by nlinarith
    have e1 : (1 + S.r 0 v) ^ ω ≤ (2 * C) ^ ω * v ^ ω := by
      rw [← Real.mul_rpow (by linarith) hv0.le]
      exact Real.rpow_le_rpow (by linarith) e0 hω.le
    have e2 : (1 + S.r 0 v) ^ (ω + 1) ≤ (2 * C) ^ (ω + 1) * v ^ (ω + 1) := by
      rw [← Real.mul_rpow (by linarith) hv0.le]
      exact Real.rpow_le_rpow (by linarith) e0 (by linarith)
    have e3 : v ^ ω * v ^ (-ω) = 1 := by
      rw [← Real.rpow_add hv0, add_neg_cancel, Real.rpow_zero]
    have e4 : v ^ (ω + 1) * v ^ (-(1 + ω)) = 1 := by
      rw [← Real.rpow_add hv0, show ω + 1 + -(1 + ω) = 0 by ring, Real.rpow_zero]
    have f1 : |S.al 0 v / 2| ≤ C * v ^ (-ω) := by
      rw [abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 2)]
      have := abs_nonneg (S.al 0 v)
      linarith
    have f2 : |S.al_v 0 v / (4 * S.lam 0 v)| ≤ C * v ^ (-(1 + ω)) := by
      have g1 : S.al_v 0 v / (4 * S.lam 0 v) = S.al_v 0 v / S.lam 0 v / 4 := by
        field_simp
      rw [g1, abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 4)]
      have := abs_nonneg (S.al_v 0 v / S.lam 0 v)
      linarith
    constructor
    · calc (1 + S.r 0 v) ^ ω * |S.al 0 v / 2|
          ≤ ((2 * C) ^ ω * v ^ ω) * (C * v ^ (-ω)) := by gcongr
        _ = (2 * C) ^ ω * C * (v ^ ω * v ^ (-ω)) := by ring
        _ = (2 * C) ^ ω * C := by rw [e3, mul_one]
    · calc (1 + S.r 0 v) ^ (ω + 1) * |S.al_v 0 v / (4 * S.lam 0 v)|
          ≤ ((2 * C) ^ (ω + 1) * v ^ (ω + 1)) * (C * v ^ (-(1 + ω))) := by gcongr
        _ = (2 * C) ^ (ω + 1) * C * (v ^ (ω + 1) * v ^ (-(1 + ω))) := by ring
        _ = (2 * C) ^ (ω + 1) * C := by rw [e4, mul_one]
  refine ⟨max (max I1 I2) (max ((2 * C) ^ ω * C) ((2 * C) ^ (ω + 1) * C)), fun x hx => ?_⟩
  obtain ⟨v, hv, rfl⟩ : x ∈ h '' Ici 0 := by rw [hT.surj]; exact hx
  rcases le_total b v with h' | h'
  · obtain ⟨g1, g2⟩ := hfar v h'
    exact ⟨g1.trans ((le_max_left _ _).trans (le_max_right _ _)),
      g2.trans ((le_max_right _ _).trans (le_max_right _ _))⟩
  · have hxb : h v ∈ Icc 1 (h b) :=
      ⟨hx, hT.mono.monotoneOn hv (show b ∈ Ici (0 : ℝ) from hb0.le) h'⟩
    exact ⟨(hI1 ⟨_, hxb, rfl⟩).trans ((le_max_left _ _).trans (le_max_left _ _)),
      (hI2 ⟨_, hxb, rfl⟩).trans ((le_max_right _ _).trans (le_max_left _ _))⟩

/-- **Alternative (b) is excluded for Cauchy data.** Let `S` be a future development of
spherically symmetric Cauchy data on `ℝ³` with a regular centre, asymptotically flat of some order
`ω > 1/2`, in which all radial null geodesics are complete to the future. Then `S` contains the
whole region between `Σ` and the centre `{u = v}`, there are no trapped or marginally trapped
spheres, and the future of the outgoing cone from the centre of `Σ`, written in the normalised
coordinates of Luk–Oh, is a `C¹` solution whose data on this cone satisfy the bounds of asymptotic
flatness of order `min ω (3/4)`; it does not blow up at infinity (Definition 3.12) and scatters
globally in BV (Definition 2.4 (2), (3)).

Only the radial null geodesics have to be complete. Not claimed here: rates of decay, the existence
of developments, and anything about families and critical solutions (for these see
`CauchyCritMain.lean`). `CauchyPlain.lean` contains the same statement with the definitions in the
hypotheses unfolded. -/
theorem complete_scatters (S : CauchyDev) (hout : S.OutgoingComplete) (hin : S.IngoingComplete)
    {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    S.D = E ∧ (∀ u v, (u, v) ∈ E → 0 < S.lam u v) ∧
    (∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h) ∧
    ∀ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h →
      T.Normalised ∧ T.AsympFlat (min ω (3 / 4)) ∧ ¬ T.BlowsUpAtInfinity ∧
        T.GloballyBVScattering ∧ ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * T.m u v / T.r u v := by
  obtain ⟨hD, hl⟩ := S.full hout hin
  have h1 : 1 / 2 < min ω (3 / 4) := lt_min hω (by norm_num)
  have h2 : min ω (3 / 4) < 1 := (min_le_right _ _).trans_lt (by norm_num)
  obtain ⟨b, C, hb, hC, hdec⟩ := S.cone_decay hD hl h1 h2 (hA.mono (min_le_left _ _))
  refine ⟨hD, hl, S.exists_part hD hl (tendsto_r hC (fun v hv => (hdec v hv).1)),
    fun T h hT => ?_⟩
  have hn := (hT.data hD hl).1
  have hAT := hT.asympFlat hD hl (by linarith) hb hC hdec
  obtain ⟨g1, g2, g3⟩ := no_blow_up_at_infinity T hn h1 hAT
  exact ⟨hn, hAT, g1, g2, g3⟩

end CauchyDev

end ScalarCollapse
