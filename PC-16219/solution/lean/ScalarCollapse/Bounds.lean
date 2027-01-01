import ScalarCollapse.Cone

/-!
# Lemma 2: consequences of the gap and of a mass bound
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace Sol

variable (S : Sol) {u v v' g M : ℝ}

/-- `log γ` grows at most by `2 Δm/(g r)` along a cone. -/
lemma log_ga_le (hg : 0 < g) (hG : S.Gap g) (hu : 1 ≤ u) (huv : u < v) (hvv : v ≤ v') :
    Real.log (S.ga u v') - Real.log (S.ga u v) ≤
      2 / (g * S.r u v) * (S.m u v' - S.m u v) := by
  have hr0 := S.r_pos hu huv
  have dm : ∀ y, v ≤ y → HasDerivAt (fun y => 2 / (g * S.r u v) * S.m u y)
      (2 / (g * S.r u v) * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2)) y := fun y hy =>
    (S.m_v u y hu (huv.trans_le hy)).const_mul _
  have dg : ∀ y, v ≤ y → HasDerivAt (fun y => Real.log (S.ga u y))
      (S.lam u y * S.th u y ^ 2 / S.r u y) y := fun y hy => S.log_ga_v hu (huv.trans_le hy)
  have key := le_of_deriv_nonneg
    (F := fun y => 2 / (g * S.r u v) * S.m u y - Real.log (S.ga u y))
    (F' := fun y => 2 / (g * S.r u v) * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2) -
      S.lam u y * S.th u y ^ 2 / S.r u y) hvv
    (fun y hy => ((dm y hy.1).sub (dg y hy.1)).continuousAt.continuousWithinAt)
    (fun y hy => (dm y hy.1.le).sub (dg y hy.1.le))
    (fun y hy => by
      have huy : u < y := huv.trans hy.1
      have h1 : g ≤ S.f u y := hG u y hu huy
      have h2 := S.lam_pos u y hu huy.le
      have h3 : S.r u v ≤ S.r u y := S.r_le_v hu huv.le hy.1.le
      have h4 : 0 ≤ S.lam u y * S.th u y ^ 2 := by positivity
      have h5 : S.lam u y * S.th u y ^ 2 / S.r u y ≤ S.lam u y * S.th u y ^ 2 / S.r u v :=
        div_le_div_of_nonneg_left h4 hr0 h3
      have h6 : S.lam u y * S.th u y ^ 2 / S.r u v ≤
          S.lam u y * S.th u y ^ 2 / S.r u v * (S.f u y / g) :=
        le_mul_of_one_le_right (div_nonneg h4 hr0.le) ((one_le_div hg).2 h1)
      have h7 : 2 / (g * S.r u v) * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2) =
          S.lam u y * S.th u y ^ 2 / S.r u v * (S.f u y / g) := by
        field_simp
      linarith)
  linarith

/-- Lemma 2 (3), in the form that is used. -/
lemma ga_le_exp (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M) (hu : 1 ≤ u) (huv : u < v)
    (hvv : v ≤ v') : S.ga u v' ≤ S.ga u v * Real.exp (2 * M / (g * S.r u v)) := by
  have hr0 := S.r_pos hu huv
  have h1 := S.log_ga_le hg hG hu huv hvv
  have h2 := hM u v' hu (huv.le.trans hvv)
  have h3 := S.m_nonneg hu huv.le
  have h4 := S.ga_pos hu huv
  have h5 := S.ga_pos hu (huv.trans_le hvv)
  have h6 : 2 / (g * S.r u v) * (S.m u v' - S.m u v) ≤ 2 * M / (g * S.r u v) := by
    have : 2 / (g * S.r u v) * (S.m u v' - S.m u v) ≤ 2 / (g * S.r u v) * M :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    calc _ ≤ 2 / (g * S.r u v) * M := this
      _ = 2 * M / (g * S.r u v) := by ring
  have h7 : Real.log (S.ga u v') ≤ Real.log (S.ga u v * Real.exp (2 * M / (g * S.r u v))) := by
    rw [Real.log_mul h4.ne' (Real.exp_pos _).ne', Real.log_exp]
    linarith
  exact (Real.log_le_log_iff h5 (mul_pos h4 (Real.exp_pos _))).1 h7

/-- The statement of `ga_bdd` below; it is already needed for `rInf_of_gap`. -/
private lemma ga_bdd_aux (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M) (U : ℝ) :
    ∃ C, ∀ u v, 1 ≤ u → u ≤ U → u < v → S.ga u v ≤ C := by
  rcases lt_or_ge U 1 with hU | hU
  · exact ⟨0, fun u v h1 h2 _ => absurd (h1.trans h2) (not_le.2 hU)⟩
  have hM0 : 0 ≤ M := (S.m_nonneg le_rfl le_rfl).trans (hM 1 1 le_rfl le_rfl)
  have hr0 : 0 < S.r U (U + 1) := S.r_pos hU (by linarith)
  -- `γ` is bounded on the segment `v = U + 1`
  have hc : ContinuousOn (fun x => S.ga x (U + 1)) (Icc 1 U) :=
    (contOn_u' S.cont_ga (U + 1)).mono (fun x hx => ⟨hx.1, by linarith [hx.2]⟩)
  obtain ⟨C0, hC0⟩ := isCompact_Icc.bddAbove_image hc
  have hC : ∀ x, 1 ≤ x → x ≤ U → S.ga x (U + 1) ≤ C0 := fun x h1 h2 => hC0 ⟨x, ⟨h1, h2⟩, rfl⟩
  have hCpos : 0 < C0 := (S.ga_pos le_rfl (by linarith)).trans_le (hC 1 le_rfl hU)
  have hE : 1 ≤ Real.exp (2 * M / (g * S.r U (U + 1))) := Real.one_le_exp (by positivity)
  refine ⟨C0 * Real.exp (2 * M / (g * S.r U (U + 1))), fun u v hu huU huv => ?_⟩
  have huU1 : u < U + 1 := by linarith
  have h1 := hC u hu huU
  rcases le_total v (U + 1) with hv | hv
  · calc S.ga u v ≤ S.ga u (U + 1) := S.ga_mono_v hu huv hv
      _ ≤ C0 := h1
      _ ≤ C0 * Real.exp (2 * M / (g * S.r U (U + 1))) := le_mul_of_one_le_right hCpos.le hE
  · have h3 : S.r U (U + 1) ≤ S.r u (U + 1) := S.r_le_u hu huU (by linarith)
    have h4 : 2 * M / (g * S.r u (U + 1)) ≤ 2 * M / (g * S.r U (U + 1)) :=
      div_le_div_of_nonneg_left (by linarith) (mul_pos hg hr0) (mul_le_mul_of_nonneg_left h3 hg.le)
    calc S.ga u v ≤ S.ga u (U + 1) * Real.exp (2 * M / (g * S.r u (U + 1))) :=
          S.ga_le_exp hg hG hM hu huU1 hv
      _ ≤ C0 * Real.exp (2 * M / (g * S.r U (U + 1))) :=
          mul_le_mul h1 (Real.exp_le_exp.2 h4) (Real.exp_pos _).le hCpos.le

/-- Lemma 2 (2): `r → ∞` along every cone. -/
theorem rInf_of_gap (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M)
    (h1 : Tendsto (fun v => S.r 1 v) atTop atTop) : S.RInf := by
  intro u hu
  obtain ⟨C, hC⟩ := S.ga_bdd_aux hg hG hM u
  -- `r(u,v) ≥ r(1,v) - C (u - 1)`
  have key : ∀ v, u < v → S.r 1 v + -(C * (u - 1)) ≤ S.r u v := by
    intro v huv
    have hcr : ContinuousOn (fun x => S.r x v) (Icc 1 u) :=
      (contOn_u S.cont_r v).mono (fun x hx => ⟨hx.1, hx.2.trans huv.le⟩)
    have h := le_of_deriv_nonneg (F := fun x => S.r x v + C * x)
      (F' := fun x => S.nu x v + C * 1) hu
      (hcr.add (continuousOn_const.mul continuousOn_id))
      (fun x hx => (S.r_u x v hx.1 (hx.2.trans huv)).add ((hasDerivAt_id x).const_mul C))
      (fun x hx => by
        have h2 := S.neg_nu_le_ga hx.1.le (hx.2.trans huv)
        have h3 := hC x v hx.1.le hx.2.le (hx.2.trans huv)
        linarith)
    linarith
  refine tendsto_atTop_mono' atTop ?_ (tendsto_atTop_add_const_right atTop (-(C * (u - 1))) h1)
  filter_upwards [eventually_gt_atTop u] with v hv
  exact key v hv

/-- Under (i) the exterior time along `{r = ρ}` is infinite. -/
theorem tau_unbounded (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M) (hR : S.RInf) {ρ : ℝ}
    (hρ : 0 < ρ) {u0 : ℝ} (hu0 : 1 ≤ u0) (T : ℝ) :
    ∃ u > u0, T < S.tau ρ u - S.tau ρ u0 := by
  obtain ⟨K, hK⟩ : ∃ K, K = Real.exp (2 * M / (g * ρ)) := ⟨_, rfl⟩
  have hKpos : 0 < K := by rw [hK]; exact Real.exp_pos _
  have hKT : 0 ≤ K * |T| := mul_nonneg hKpos.le (abs_nonneg T)
  -- a ray `v = const` that starts far out
  obtain ⟨v, hv1, hv2⟩ := ((eventually_gt_atTop u0).and
    ((hR u0 hu0).eventually_gt_atTop (ρ + K * |T|))).exists
  -- it reaches `r = ρ` at some `u₁ ∈ (u₀, v)`
  have hcr : ContinuousOn (fun x => S.r x v) (Icc u0 v) :=
    (contOn_u S.cont_r v).mono (fun x hx => ⟨hu0.trans hx.1, hx.2⟩)
  obtain ⟨u1, hu1, hru1⟩ : ρ ∈ (fun x => S.r x v) '' Icc u0 v :=
    intermediate_value_Icc' hv1.le hcr
      ⟨by rw [S.r_diag v (hu0.trans hv1.le)]; exact hρ.le, by linarith⟩
  replace hru1 : S.r u1 v = ρ := hru1
  have hu01 : u0 < u1 := by
    refine lt_of_le_of_ne hu1.1 (fun h => ?_)
    rw [← h] at hru1
    linarith
  have hu1v : u1 < v := S.lt_of_r_pos hu1.2 (hu0.trans hu1.1) (by rw [hru1]; exact hρ)
  refine ⟨u1, hu01, ?_⟩
  -- `r(x,v) + K τ(x)` is nondecreasing on `[u₀, u₁]`
  have hmono := le_of_deriv_nonneg (F := fun x => S.r x v + K * S.tau ρ x)
    (F' := fun x => S.nu x v + K * S.ga x (S.V x ρ)) hu01.le
    ((hcr.mono (Icc_subset_Icc_right hu1.2)).add
      (continuousOn_const.mul ((S.contOn_tau hR hρ).mono (fun x hx => hu0.trans hx.1))))
    (fun x hx => (S.r_u x v (hu0.trans_lt hx.1) (hx.2.trans hu1v)).add
      ((S.tau_deriv hR hρ (hu0.trans_lt hx.1)).const_mul K))
    (fun x hx => by
      have hx1 : 1 ≤ x := hu0.trans hx.1.le
      have hxv : x < v := hx.2.trans hu1v
      have h1 : ρ ≤ S.r x v := by rw [← hru1]; exact S.r_le_u hx1 hx.2.le hu1.2
      have h2 : S.V x ρ ≤ v := (S.V_le_iff hR hx1 hxv.le hρ.le).2 h1
      have h3 := S.ga_le_exp hg hG hM hx1 (S.lt_V hR hx1 hρ) h2
      rw [S.r_V hR hx1 hρ.le, ← hK] at h3
      have h4 := S.neg_nu_le_ga hx1 hxv
      linarith)
  rw [hru1] at hmono
  have h5 : K * |T| < K * (S.tau ρ u1 - S.tau ρ u0) := by linarith
  exact (le_abs_self T).trans_lt (lt_of_mul_lt_mul_left h5 hKpos.le)

/-- `γ` is bounded on `{1 ≤ u ≤ U}`. -/
theorem ga_bdd (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M) (U : ℝ) :
    ∃ C, ∀ u v, 1 ≤ u → u ≤ U → u < v → S.ga u v ≤ C :=
  S.ga_bdd_aux hg hG hM U

end Sol
end ScalarCollapse
