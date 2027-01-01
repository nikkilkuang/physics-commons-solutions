import ScalarCollapse.LukOh
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv

/-!
# What asymptotic flatness of the data gives on the initial cone
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace Data

/-- `r = (v-1)/2` on the initial cone. -/
lemma r_one (T : Sol) (h : ∀ v, 1 ≤ v → T.lam 1 v = 1 / 2) {v : ℝ} (hv : 1 ≤ v) :
    T.r 1 v = (v - 1) / 2 := by
  have h1 := abs_sub_le_of_deriv_le (F := fun y => T.r 1 y - (y - 1) / 2)
    (F' := fun y => T.lam 1 y - 1 / 2) (G := fun _ => 0) (G' := fun _ => 0) hv
    (((contOn_v T.cont_r le_rfl).mono Icc_subset_Ici_self).sub (by fun_prop)) continuousOn_const
    (fun y hy => (T.r_v 1 y le_rfl hy.1).sub (((hasDerivAt_id y).sub_const 1).div_const 2))
    (fun y _ => hasDerivAt_const y 0) (fun y hy => by rw [h y hy.1.le]; simp)
  simp only [T.r_diag 1 le_rfl, sub_self, zero_div, sub_zero] at h1
  have h2 := abs_nonpos_iff.1 h1
  linarith

/-- `∂_v log λ = 0` on the initial cone. -/
lemma dl_one (T : Sol) (h : ∀ v, 1 ≤ v → T.lam 1 v = 1 / 2) {v : ℝ} (hv : 1 < v) :
    T.dl 1 v = 0 := by
  have h1 : HasDerivAt (fun y => T.lam 1 y) 0 v := by
    refine (hasDerivAt_const v (1 / 2 : ℝ)).congr_of_eventuallyEq ?_
    filter_upwards [lt_mem_nhds hv] with y hy
    exact h y hy.le
  have h2 := (T.lam_v 1 v le_rfl hv).unique h1
  rcases mul_eq_zero.1 h2 with h3 | h3
  · exact absurd h3 (T.lam_pos 1 v le_rfl hv.le).ne'
  · exact h3

/-- If `r |∂_r α| ≤ K (1+r)^{-w}` with `1/2 < w < 1` on the initial cone, the mass is bounded. -/
lemma mass_bdd (T : Sol) (hr : ∀ v, 1 ≤ v → T.r 1 v = (v - 1) / 2) {w K : ℝ} (hw : 1 / 2 < w)
    (hw1 : w < 1) (hK : 0 ≤ K)
    (h : ∀ v, 1 < v → |T.r 1 v * T.da 1 v| ≤ K * (1 + T.r 1 v) ^ (-w)) : ∃ M, T.MassBdd M := by
  have hpos : ∀ v, 1 ≤ v → 0 < 1 + T.r 1 v := fun v hv => by
    linarith [T.r_nonneg le_rfl hv]
  -- powers of `1 + r`
  have hpow : ∀ c v : ℝ, 1 < v → HasDerivAt (fun y => (1 + T.r 1 y) ^ c)
      (T.lam 1 v * c * (1 + T.r 1 v) ^ (c - 1)) v := fun c v hv =>
    ((T.r_v 1 v le_rfl hv).const_add 1).rpow_const (Or.inl (hpos v hv.le).ne')
  have hc1 : ContinuousOn (fun y => 1 + T.r 1 y) (Ici 1) :=
    continuousOn_const.add (contOn_v T.cont_r le_rfl)
  have hcpow : ∀ c : ℝ, ContinuousOn (fun y => (1 + T.r 1 y) ^ c) (Ici 1) := fun c =>
    hc1.rpow_const (fun y hy => Or.inl (hpos y hy).ne')
  -- `|r θ| ≤ C1 (1+r)^(1-w)`
  have hw2 : 0 < 1 - w := by linarith
  obtain ⟨C1, hC1, hC1K⟩ : ∃ C1, 0 ≤ C1 ∧ C1 * (1 - w) = K :=
    ⟨K / (1 - w), div_nonneg hK hw2.le, div_mul_cancel₀ K hw2.ne'⟩
  have hX : ∀ v, 1 ≤ v → |T.r 1 v * T.th 1 v| ≤ C1 * (1 + T.r 1 v) ^ (1 - w) := by
    intro v hv
    have h1 := abs_sub_le_of_deriv_le (F := fun y => T.r 1 y * T.th 1 y)
      (F' := fun y => T.lam 1 y * (T.r 1 y * T.da 1 y))
      (G := fun y => C1 * (1 + T.r 1 y) ^ (1 - w))
      (G' := fun y => C1 * (T.lam 1 y * (1 - w) * (1 + T.r 1 y) ^ (1 - w - 1))) hv
      (((contOn_v T.cont_r le_rfl).mul (contOn_v T.cont_th le_rfl)).mono Icc_subset_Ici_self)
      ((continuousOn_const.mul (hcpow _)).mono Icc_subset_Ici_self)
      (fun y hy => T.rth_v le_rfl hy.1) (fun y hy => (hpow _ y hy.1).const_mul C1)
      (fun y hy => by
        have hl := T.lam_pos 1 y le_rfl hy.1.le
        rw [abs_mul, abs_of_pos hl]
        calc T.lam 1 y * |T.r 1 y * T.da 1 y|
            ≤ T.lam 1 y * (K * (1 + T.r 1 y) ^ (-w)) :=
              mul_le_mul_of_nonneg_left (h y hy.1) hl.le
          _ = C1 * (T.lam 1 y * (1 - w) * (1 + T.r 1 y) ^ (1 - w - 1)) := by
              rw [show 1 - w - 1 = -w by ring, ← hC1K]; ring)
    simp only [T.r_diag 1 le_rfl, zero_mul, sub_zero, add_zero, Real.one_rpow, mul_one] at h1
    linarith
  -- the mass on the initial cone
  have hw3 : 0 < 2 * w - 1 := by linarith
  obtain ⟨C2, hC2, hC2K⟩ : ∃ C2, 0 ≤ C2 ∧ C2 * (2 * w - 1) = 2 * C1 ^ 2 :=
    ⟨2 * C1 ^ 2 / (2 * w - 1), div_nonneg (by positivity) hw3.le, div_mul_cancel₀ _ hw3.ne'⟩
  have hm : ∀ v, 1 ≤ v → T.m 1 v ≤ T.m 1 3 + C2 * (1 + T.r 1 3) ^ (1 - 2 * w) := by
    intro v hv
    have h0 : 0 ≤ C2 * (1 + T.r 1 3) ^ (1 - 2 * w) :=
      mul_nonneg hC2 (Real.rpow_nonneg (hpos 3 (by norm_num)).le _)
    rcases le_total v 3 with hv3 | hv3
    · linarith [T.m_mono_v le_rfl hv hv3]
    have hsub : Icc 3 v ⊆ Ici (1 : ℝ) := fun y hy => le_trans (by norm_num) hy.1
    have h1 := le_of_deriv_nonpos (F := fun y => T.m 1 y + C2 * (1 + T.r 1 y) ^ (1 - 2 * w))
      (F' := fun y => 1 / 2 * fOf (T.r 1 y) (T.m 1 y) * T.lam 1 y * T.th 1 y ^ 2 +
        C2 * (T.lam 1 y * (1 - 2 * w) * (1 + T.r 1 y) ^ (1 - 2 * w - 1))) hv3
      (((contOn_v T.cont_m le_rfl).mono hsub).add
        (continuousOn_const.mul ((hcpow _).mono hsub)))
      (fun y hy => by
        have hy1 : 1 < y := lt_trans (by norm_num) hy.1
        exact (T.m_v 1 y le_rfl hy1).add ((hpow _ y hy1).const_mul C2))
      (fun y hy => by
        have hy1 : 1 < y := lt_trans (by norm_num) hy.1
        have hr1 : 1 ≤ T.r 1 y := by rw [hr y hy1.le]; linarith [hy.1]
        have hl := T.lam_pos 1 y le_rfl hy1.le
        have hf0 := T.f_pos' le_rfl hy1
        have hf1 := T.f_le_one le_rfl hy1
        have hp := hpos y hy1.le
        set R := 1 + T.r 1 y with hR
        -- `θ² ≤ 4 C1² (1+r)^(-2w)`
        have e1 : (T.r 1 y * T.th 1 y) ^ 2 ≤ (C1 * R ^ (1 - w)) ^ 2 := by
          rw [← sq_abs]
          exact pow_le_pow_left₀ (abs_nonneg _) (hX y hy1.le) 2
        have e2 : (C1 * R ^ (1 - w)) ^ 2 = C1 ^ 2 * R ^ 2 * R ^ (-(2 * w)) := by
          have : (R ^ (1 - w)) ^ 2 = R ^ 2 * R ^ (-(2 * w)) := by
            rw [← Real.rpow_natCast (R ^ (1 - w)) 2, ← Real.rpow_mul hp.le,
              ← Real.rpow_natCast R 2, ← Real.rpow_add hp]
            congr 1
            push_cast
            ring
          rw [mul_pow, this]
          ring
        have e3 : R ^ 2 ≤ 4 * T.r 1 y ^ 2 := by
          have : R ≤ 2 * T.r 1 y := by rw [hR]; linarith
          calc R ^ 2 ≤ (2 * T.r 1 y) ^ 2 := pow_le_pow_left₀ hp.le this 2
            _ = 4 * T.r 1 y ^ 2 := by ring
        have hRw : 0 ≤ R ^ (-(2 * w)) := Real.rpow_nonneg hp.le _
        have e4 : T.r 1 y ^ 2 * T.th 1 y ^ 2 ≤ T.r 1 y ^ 2 * (4 * C1 ^ 2 * R ^ (-(2 * w))) := by
          calc T.r 1 y ^ 2 * T.th 1 y ^ 2 = (T.r 1 y * T.th 1 y) ^ 2 := by ring
            _ ≤ C1 ^ 2 * R ^ 2 * R ^ (-(2 * w)) := by rw [← e2]; exact e1
            _ ≤ C1 ^ 2 * (4 * T.r 1 y ^ 2) * R ^ (-(2 * w)) := by gcongr
            _ = T.r 1 y ^ 2 * (4 * C1 ^ 2 * R ^ (-(2 * w))) := by ring
        have e5 : T.th 1 y ^ 2 ≤ 4 * C1 ^ 2 * R ^ (-(2 * w)) :=
          le_of_mul_le_mul_left e4 (by positivity)
        have e6 : 1 / 2 * fOf (T.r 1 y) (T.m 1 y) * T.lam 1 y * T.th 1 y ^ 2 ≤
            1 / 2 * 1 * T.lam 1 y * (4 * C1 ^ 2 * R ^ (-(2 * w))) := by
          have : fOf (T.r 1 y) (T.m 1 y) ≤ 1 := hf1
          have : 0 ≤ fOf (T.r 1 y) (T.m 1 y) := hf0.le
          gcongr
        have e7 : C2 * (T.lam 1 y * (1 - 2 * w) * R ^ (1 - 2 * w - 1)) =
            -(1 / 2 * 1 * T.lam 1 y * (4 * C1 ^ 2 * R ^ (-(2 * w)))) := by
          rw [show 1 - 2 * w - 1 = -(2 * w) by ring]
          linear_combination (-(T.lam 1 y * R ^ (-(2 * w)))) * hC2K
        linarith)
    have h2 : 0 ≤ C2 * (1 + T.r 1 v) ^ (1 - 2 * w) :=
      mul_nonneg hC2 (Real.rpow_nonneg (hpos v hv).le _)
    linarith
  exact ⟨_, fun u v hu huv => (T.m_anti_u le_rfl hu huv).trans (hm v (hu.trans huv))⟩

end Data

theorem data_pack (S : C1Solution) (hn : S.Normalised) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : S.AsympFlat ω) (T : Sol) (hr : T.r = S.r) (hl : T.lam = S.lam)
    (hP : ∀ u v, 1 ≤ u → u < v → T.lam u v * T.al u v = S.P u v)
    (hPv : ∀ u v, 1 ≤ u → u < v →
      T.lam u v * T.dl u v * T.al u v + T.lam u v ^ 2 * T.da u v = S.P_v u v) :
    ∃ M p : ℝ, 1 / 2 < p ∧ p ≤ 7 / 8 ∧ T.MassBdd M ∧ (∀ v, 1 ≤ v → T.r 1 v = (v - 1) / 2) ∧
      (∃ R1, ∀ v, 1 ≤ v → R1 ≤ T.r 1 v → T.Z 1 v ≤ T.r 1 v ^ (-p)) ∧
      (∃ C0, ∀ v, 1 < v → |T.al 1 v| ≤ C0) := by
  obtain ⟨I, hI⟩ := hA
  have hω0 : 0 < ω := by linarith
  have hl1 : ∀ v, 1 ≤ v → T.lam 1 v = 1 / 2 := fun v hv => by rw [hl]; exact hn v hv
  have hr1 : ∀ v, 1 ≤ v → T.r 1 v = (v - 1) / 2 := fun v hv => Data.r_one T hl1 hv
  have hr0 : ∀ v, 1 ≤ v → 0 ≤ T.r 1 v := fun v hv => T.r_nonneg le_rfl hv
  have hal : ∀ v, 1 < v → T.al 1 v = 2 * S.P 1 v := by
    intro v hv
    have h := hP 1 v le_rfl hv
    rw [hl1 v hv.le] at h
    linarith
  have hda : ∀ v, 1 < v → T.da 1 v = 4 * S.P_v 1 v := by
    intro v hv
    have h := hPv 1 v le_rfl hv
    rw [hl1 v hv.le, Data.dl_one T hl1 hv] at h
    linarith
  have hI0 : 0 ≤ I := by
    refine le_trans ?_ (hI 1 le_rfl).1
    rw [← hr]
    exact mul_nonneg (Real.rpow_nonneg (by linarith [hr0 1 le_rfl]) _) (abs_nonneg _)
  -- the decay of `r |∂_r α|`
  have hdec : ∀ v, 1 < v → |T.r 1 v * T.da 1 v| ≤ 4 * I * (1 + T.r 1 v) ^ (-ω) := by
    intro v hv
    have h1 := (hI v hv.le).2
    rw [← hr] at h1
    have h0 := hr0 v hv.le
    have hR : 0 < 1 + T.r 1 v := by linarith
    have hRp : 0 < (1 + T.r 1 v) ^ (ω + 1) := Real.rpow_pos_of_pos hR _
    have h2 : |S.P_v 1 v| ≤ I / (1 + T.r 1 v) ^ (ω + 1) := by
      rw [le_div_iff₀ hRp]
      linarith
    have h3 : (1 + T.r 1 v) ^ (-ω) = (1 + T.r 1 v) / (1 + T.r 1 v) ^ (ω + 1) := by
      rw [Real.rpow_neg hR.le, Real.rpow_add_one hR.ne']
      have := (Real.rpow_pos_of_pos hR ω).ne'
      field_simp
    rw [hda v hv, abs_mul, abs_mul, abs_of_nonneg h0, abs_of_pos (by norm_num : (0:ℝ) < 4), h3]
    calc T.r 1 v * (4 * |S.P_v 1 v|)
        ≤ (1 + T.r 1 v) * (4 * (I / (1 + T.r 1 v) ^ (ω + 1))) := by
          gcongr
          linarith
      _ = 4 * I * ((1 + T.r 1 v) / (1 + T.r 1 v) ^ (ω + 1)) := by ring
  -- the mass
  obtain ⟨M, hM⟩ := Data.mass_bdd T hr1 (w := min ω (3 / 4)) (K := 4 * I)
    (lt_min hω (by norm_num)) ((min_le_right _ _).trans_lt (by norm_num)) (by linarith)
    (fun v hv => (hdec v hv).trans (by
      have h0 := hr0 v hv.le
      gcongr
      · linarith
      · exact min_le_left _ _))
  -- the exponent
  have hp1 : 1 / 2 < min (7 / 8) ((2 * ω + 1) / 4) := lt_min (by norm_num) (by linarith)
  have hp2 : min (7 / 8) ((2 * ω + 1) / 4) < ω := (min_le_right _ _).trans_lt (by linarith)
  refine ⟨M, min (7 / 8) ((2 * ω + 1) / 4), hp1, min_le_left _ _, hM, hr1, ?_, 2 * I, ?_⟩
  · set p := min (7 / 8) ((2 * ω + 1) / 4) with hp
    have ht : Tendsto (fun x : ℝ => 4 * I * x ^ (-(ω - p))) atTop (𝓝 (4 * I * 0)) :=
      (tendsto_rpow_neg_atTop (by linarith)).const_mul _
    rw [mul_zero] at ht
    obtain ⟨R1, hR1⟩ := eventually_atTop.1 (ht.eventually (gt_mem_nhds one_pos))
    refine ⟨max R1 1, fun v hv hR => ?_⟩
    have hrR : R1 ≤ T.r 1 v := (le_max_left _ _).trans hR
    have hr1' : 0 < T.r 1 v := lt_of_lt_of_le one_pos ((le_max_right _ _).trans hR)
    have hv1 : 1 < v := T.lt_of_r_pos hv le_rfl hr1'
    have h1 : T.Z 1 v = |T.r 1 v * T.da 1 v| := by
      unfold Sol.Z
      rw [abs_mul, abs_of_pos hr1']
    rw [h1]
    calc |T.r 1 v * T.da 1 v| ≤ 4 * I * (1 + T.r 1 v) ^ (-ω) := hdec v hv1
      _ ≤ 4 * I * T.r 1 v ^ (-ω) := by
          refine mul_le_mul_of_nonneg_left ?_ (by linarith)
          exact Real.rpow_le_rpow_of_nonpos hr1' (by linarith) (by linarith)
      _ = 4 * I * T.r 1 v ^ (-(ω - p)) * T.r 1 v ^ (-p) := by
          have : T.r 1 v ^ (-ω) = T.r 1 v ^ (-(ω - p)) * T.r 1 v ^ (-p) := by
            rw [← Real.rpow_add hr1']
            congr 1
            ring
          rw [this]
          ring
      _ ≤ 1 * T.r 1 v ^ (-p) :=
          mul_le_mul_of_nonneg_right (hR1 _ hrR).le (Real.rpow_nonneg hr1'.le _)
      _ = T.r 1 v ^ (-p) := one_mul _
  · intro v hv
    have h1 := (hI v hv.le).1
    rw [← hr] at h1
    have h0 := hr0 v hv.le
    have h2 : 1 ≤ (1 + T.r 1 v) ^ ω := Real.one_le_rpow (by linarith) hω0.le
    rw [hal v hv, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2)]
    have h3 : |S.P 1 v| ≤ (1 + T.r 1 v) ^ ω * |S.P 1 v| :=
      le_mul_of_one_le_left (abs_nonneg _) h2
    linarith

end ScalarCollapse
