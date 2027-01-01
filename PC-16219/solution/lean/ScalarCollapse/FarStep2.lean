import ScalarCollapse.FarGap

/-!
# The region `{-s₁ ≤ u ≤ 0}` (Lemma 10, Step 2)

Compactness gives constants on the two rays `v = s₁` and `v = s₁ + 1`. The gap bound `far_gap`
then bounds `f` from below on `{v ≥ s₁ + 1, -s₁ ≤ u ≤ 0}`, and the growth of `γ` along the cones is
controlled by the mass.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace FarStep2

/-- A positive continuous function on a compact interval has a positive lower bound. -/
lemma exists_pos_le {F : ℝ → ℝ} {x y : ℝ} (hxy : x ≤ y) (hc : ContinuousOn F (Icc x y))
    (hp : ∀ z ∈ Icc x y, 0 < F z) : ∃ c : ℝ, 0 < c ∧ ∀ z ∈ Icc x y, c ≤ F z := by
  obtain ⟨z, hz, hmin⟩ := isCompact_Icc.exists_isMinOn (nonempty_Icc.2 hxy) hc
  exact ⟨F z, hp z hz, fun w hw => hmin hw⟩

/-- The mass is bounded by its value on `Σ`. -/
lemma m_le {a : ℝ} (T : Far a) {ω K : ℝ} (h : T.OnSigma ω K) {u v : ℝ} (hv : a ≤ v)
    (hu : -v ≤ u) (huv : u ≤ v) : T.m u v ≤ K :=
  (T.m_anti_u hv le_rfl hu huv).trans (h.m_le v hv)

/-- `γ` is continuous along an ingoing ray, away from the centre. -/
lemma contOn_ga_u {a : ℝ} (T : Far a) {v x y : ℝ} (hv : a ≤ v) (hx : -v ≤ x) (hy : y < v) :
    ContinuousOn (fun u => T.ga u v) (Icc x y) := by
  have hsub : Icc x y ⊆ Icc (-v) v := Icc_subset_Icc hx hy.le
  have h1 : ContinuousOn (fun u => T.nu u v) (Icc x y) := (Far.contOn_u T.cont_nu hv).mono hsub
  have h2 : ContinuousOn (fun u => T.r u v) (Icc x y) := (Far.contOn_u T.cont_r hv).mono hsub
  have h3 : ContinuousOn (fun u => T.m u v) (Icc x y) := (Far.contOn_u T.cont_m hv).mono hsub
  refine h1.neg.div (continuousOn_const.sub ((continuousOn_const.mul h3).div h2
    (fun u hu => ?_))) (fun u hu => ?_)
  · exact (T.r_pos hv (hx.trans hu.1) (hu.2.trans_lt hy)).ne'
  · exact (T.f_pos' hv (hx.trans hu.1) (hu.2.trans_lt hy)).ne'

/-- `γ` is continuous along a cone, away from the centre. -/
lemma contOn_ga_v {a : ℝ} (T : Far a) {u v v' : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v) :
    ContinuousOn (fun y => T.ga u y) (Icc v v') := by
  have h1 : ContinuousOn (fun y => T.nu u y) (Icc v v') :=
    (Far.contOn_v T.cont_nu hv hu huv.le).mono (fun _ hy => hy.1)
  have h2 : ContinuousOn (fun y => T.r u y) (Icc v v') :=
    (Far.contOn_v T.cont_r hv hu huv.le).mono (fun _ hy => hy.1)
  have h3 : ContinuousOn (fun y => T.m u y) (Icc v v') :=
    (Far.contOn_v T.cont_m hv hu huv.le).mono (fun _ hy => hy.1)
  refine h1.neg.div (continuousOn_const.sub ((continuousOn_const.mul h3).div h2
    (fun y hy => ?_))) (fun y hy => ?_)
  · exact (T.r_pos (hv.trans hy.1) (by linarith [hy.1]) (huv.trans_le hy.1)).ne'
  · exact (T.f_pos' (hv.trans hy.1) (by linarith [hy.1]) (huv.trans_le hy.1)).ne'

/-- The lower bound of `f`: `f ≥ 9/10` where `r ≥ 20 K`, and the gap bound elsewhere. -/
lemma f_ge {a : ℝ} (T : Far a) {ω K : ℝ} (h : T.OnSigma ω K) {s1 c' d : ℝ} (hs : a ≤ s1)
    (hd : 0 < d) (hd1 : d ≤ 9 / 50) (hd2 : d * (20 * K) ≤ c') {u v : ℝ} (hv : s1 + 1 ≤ v)
    (hu : -s1 ≤ u) (hu0 : u ≤ 0) (hc' : c' ≤ T.r u (s1 + 1) - T.r u s1) :
    min (9 / 10) (d / 4 * Real.exp (-(4 / d))) ≤ T.f u v := by
  have ha := T.ha
  have hav : a ≤ v := by linarith
  have huv' : -v ≤ u := by linarith
  have huv : u < v := by linarith
  have hr := T.r_pos hav huv' huv
  have hm := m_le T h hav huv' huv.le
  rcases le_or_gt (20 * K) (T.r u v) with h20 | h20
  · -- `r ≥ 20 K`: here `2m/r ≤ 1/10`
    refine (min_le_left _ _).trans ?_
    have h1 : 2 * T.m u v / T.r u v ≤ 1 / 10 := by
      rw [div_le_iff₀ hr]
      linarith
    have h2 : T.f u v = 1 - 2 * T.m u v / T.r u v := rfl
    linarith
  · -- `r < 20 K`: the point `(u, v₁)` with `r(u,v₁) = (1-d) r(u,v)` has `v₁ ≥ s₁`
    refine (min_le_right _ _).trans ?_
    have h1 : d * T.r u v ≤ c' := (mul_le_mul_of_nonneg_left h20.le hd.le).trans hd2
    have h2 : T.r u (s1 + 1) ≤ T.r u v := T.r_le_v (by linarith) (by linarith) (by linarith) hv
    have h0 : (1 - d) * T.r u v = T.r u v - d * T.r u v := by ring
    have h3 : T.r u s1 ≤ (1 - d) * T.r u v := by linarith
    have h4 : (1 - d) * T.r u v ≤ T.r u v := by linarith [mul_pos hd hr]
    have hc : ContinuousOn (fun y => T.r u y) (Icc s1 v) :=
      (Far.contOn_v T.cont_r hs hu (by linarith)).mono (fun _ hy => hy.1)
    obtain ⟨v1, hv1, hr1⟩ := intermediate_value_Icc (by linarith) hc ⟨h3, h4⟩
    exact far_gap hd hd1 T (hs.trans hv1.1) hv1.2 (by linarith [hv1.1]) (by linarith [hv1.1]) hr1

/-- The growth of `γ` along a cone on which `f ≥ g` and `r ≥ c`. -/
lemma ga_le {a : ℝ} (T : Far a) {ω K : ℝ} (h : T.OnSigma ω K) {g c b u v : ℝ} (hg : 0 < g)
    (hc : 0 < c) (hb : a ≤ b) (hbv : b ≤ v) (hu : -b ≤ u) (hub : u < b)
    (hf : ∀ y, b ≤ y → g ≤ T.f u y) (hr : ∀ y, b ≤ y → c ≤ T.r u y) :
    T.ga u v ≤ T.ga u b * Real.exp (2 / (g * c) * K) := by
  have hgb := T.ga_pos hb hu hub
  have hgv := T.ga_pos (hb.trans hbv) (by linarith) (hub.trans_le hbv)
  set A : ℝ := 2 / (g * c) with hA
  have hA0 : 0 < A := by positivity
  -- `log γ - A m` is nonincreasing along the cone
  have hmono := le_of_deriv_nonpos (F := fun y => Real.log (T.ga u y) - A * T.m u y)
    (F' := fun y => T.lam u y * T.th u y ^ 2 / T.r u y -
      A * (1 / 2 * T.f u y * T.lam u y * T.th u y ^ 2)) hbv
    (((contOn_ga_v T hb hu hub).log (fun y hy =>
      (T.ga_pos (hb.trans hy.1) (by linarith [hy.1]) (hub.trans_le hy.1)).ne')).sub
      (continuousOn_const.mul ((Far.contOn_v T.cont_m hb hu hub.le).mono (fun _ hy => hy.1))))
    (fun y hy => (T.log_ga_v (hb.trans hy.1.le) (by linarith [hy.1]) (hub.trans hy.1)).sub
      ((T.m_v u y (hb.trans hy.1.le) (by linarith [hy.1]) (hub.trans hy.1)).const_mul A))
    (fun y hy => by
      have hl := T.lam_pos u y (hb.trans hy.1.le) (by linarith [hy.1]) (hub.trans hy.1).le
      have hP : 0 ≤ T.lam u y * T.th u y ^ 2 := by positivity
      have h1 : T.lam u y * T.th u y ^ 2 / T.r u y ≤ T.lam u y * T.th u y ^ 2 / c :=
        div_le_div_of_nonneg_left hP hc (hr y hy.1.le)
      have h2 : 1 / c ≤ A * (1 / 2 * T.f u y) := by
        have e : A * (1 / 2 * T.f u y) = T.f u y / g * (1 / c) := by
          rw [hA]; field_simp
        have h3 : 1 ≤ T.f u y / g := (one_le_div hg).2 (hf y hy.1.le)
        rw [e]
        exact le_mul_of_one_le_left (by positivity) h3
      have h4 := mul_le_mul_of_nonneg_right h2 hP
      have e1 : 1 / c * (T.lam u y * T.th u y ^ 2) = T.lam u y * T.th u y ^ 2 / c := by ring
      have e2 : A * (1 / 2 * T.f u y) * (T.lam u y * T.th u y ^ 2) =
          A * (1 / 2 * T.f u y * T.lam u y * T.th u y ^ 2) := by ring
      linarith)
  have hmv := m_le T h (hb.trans hbv) (by linarith : -v ≤ u) (hub.le.trans hbv)
  have hmb := T.m_nonneg hb hu hub.le
  have h5 : A * T.m u v ≤ A * K := mul_le_mul_of_nonneg_left hmv hA0.le
  have h6 : 0 ≤ A * T.m u b := mul_nonneg hA0.le hmb
  have h7 : Real.log (T.ga u v) ≤ Real.log (T.ga u b) + A * K := by linarith
  calc T.ga u v = Real.exp (Real.log (T.ga u v)) := (Real.exp_log hgv).symm
    _ ≤ Real.exp (Real.log (T.ga u b) + A * K) := Real.exp_le_exp.2 h7
    _ = T.ga u b * Real.exp (A * K) := by rw [Real.exp_add, Real.exp_log hgb]

end FarStep2

theorem far_step2 {a : ℝ} (T : Far a) {ω K : ℝ} (h : T.OnSigma ω K) {s1 : ℝ} (hs : a ≤ s1) :
    ∃ C : ℝ, 1 ≤ C ∧ ∀ u v, s1 + 1 ≤ v → -s1 ≤ u → u ≤ 0 →
      1 ≤ C * T.f u v ∧ -T.nu u v ≤ C ∧ 1 ≤ C * T.r u v := by
  have ha := T.ha
  have hK := h.hK
  have hs0 : -s1 ≤ 0 := by linarith
  have hb : a ≤ s1 + 1 := by linarith
  -- the constants on the rays `v = s₁` and `v = s₁ + 1`
  have hcb : ContinuousOn (fun x => T.r x (s1 + 1)) (Icc (-s1) 0) :=
    (Far.contOn_u T.cont_r hb).mono (Icc_subset_Icc (by linarith) (by linarith))
  have hcs : ContinuousOn (fun x => T.r x s1) (Icc (-s1) 0) :=
    (Far.contOn_u T.cont_r hs).mono (Icc_subset_Icc le_rfl (by linarith))
  obtain ⟨c0, hc0, hr0⟩ := FarStep2.exists_pos_le hs0 hcb
    (fun x hx => T.r_pos hb (by linarith [hx.1]) (by linarith [hx.2]))
  obtain ⟨c', hc', hr'⟩ := FarStep2.exists_pos_le hs0 (hcb.sub hcs)
    (fun x hx => sub_pos.2 (T.r_lt_v hs hx.1 (by linarith [hx.2]) (by linarith)))
  obtain ⟨x0, hx0, hmax⟩ := isCompact_Icc.exists_isMaxOn (nonempty_Icc.2 hs0)
    (FarStep2.contOn_ga_u T hb (by linarith : -(s1 + 1) ≤ -s1) (by linarith : (0 : ℝ) < s1 + 1))
  have hC0 : 0 < T.ga x0 (s1 + 1) :=
    T.ga_pos hb (by linarith [hx0.1]) (by linarith [hx0.2])
  -- the gap parameter
  set d : ℝ := min (9 / 50) (c' / (20 * K)) with hd
  have h20 : 0 < 20 * K := by linarith
  have hd0 : 0 < d := lt_min (by norm_num) (div_pos hc' h20)
  have hd1 : d ≤ 9 / 50 := min_le_left _ _
  have hd2 : d * (20 * K) ≤ c' := (le_div_iff₀ h20).1 (min_le_right _ _)
  set g : ℝ := min (9 / 10) (d / 4 * Real.exp (-(4 / d))) with hg
  have hg0 : 0 < g := lt_min (by norm_num) (mul_pos (by linarith) (Real.exp_pos _))
  -- the bounds
  have hf : ∀ u v, s1 + 1 ≤ v → -s1 ≤ u → u ≤ 0 → g ≤ T.f u v := fun u v hv hu hu0 =>
    FarStep2.f_ge T h hs hd0 hd1 hd2 hv hu hu0 (hr' u ⟨hu, hu0⟩)
  have hr : ∀ u v, s1 + 1 ≤ v → -s1 ≤ u → u ≤ 0 → c0 ≤ T.r u v := fun u v hv hu hu0 =>
    (hr0 u ⟨hu, hu0⟩).trans (T.r_le_v hb (by linarith) (by linarith) hv)
  have hga : ∀ u v, s1 + 1 ≤ v → -s1 ≤ u → u ≤ 0 →
      -T.nu u v ≤ T.ga x0 (s1 + 1) * Real.exp (2 / (g * c0) * K) := by
    intro u v hv hu hu0
    have h1 := T.neg_nu_le_ga (u := u) (v := v) (by linarith) (by linarith) (by linarith)
    have h2 := FarStep2.ga_le T h hg0 hc0 hb hv (u := u) (by linarith) (by linarith)
      (fun y hy => hf u y hy hu hu0) (fun y hy => hr u y hy hu hu0)
    have h3 : T.ga u (s1 + 1) ≤ T.ga x0 (s1 + 1) := hmax ⟨hu, hu0⟩
    exact h1.trans (h2.trans (mul_le_mul_of_nonneg_right h3 (Real.exp_pos _).le))
  -- the constant
  set E : ℝ := T.ga x0 (s1 + 1) * Real.exp (2 / (g * c0) * K) with hE
  have hE0 : 0 < E := mul_pos hC0 (Real.exp_pos _)
  have hgi : 0 < 1 / g := by positivity
  have hci : 0 < 1 / c0 := by positivity
  refine ⟨1 + 1 / g + 1 / c0 + E, by linarith, fun u v hv hu hu0 => ⟨?_, ?_, ?_⟩⟩
  · have h1 := hf u v hv hu hu0
    calc (1 : ℝ) = 1 / g * g := by field_simp
      _ ≤ (1 + 1 / g + 1 / c0 + E) * T.f u v :=
          mul_le_mul (by linarith) h1 hg0.le (by linarith)
  · linarith [hga u v hv hu hu0]
  · have h1 := hr u v hv hu hu0
    calc (1 : ℝ) = 1 / c0 * c0 := by field_simp
      _ ≤ (1 + 1 / g + 1 / c0 + E) * T.r u v :=
          mul_le_mul (by linarith) h1 hc0.le (by linarith)

end ScalarCollapse
