import ScalarCollapse.FarBasic

/-!
# The region far out, `{u ≤ -s₁}` (Lemma 10, Step 1)

With `s₁ = a + 10 K⁴` the radius on `Σ ∩ {v ≥ s₁}` is at least `20 K³`. So `f ≥ 9/10` on the cones
`C_u`, `u ≤ -s₁`, and `-ν` grows by at most `2/(9K)` along them. (Instead of `log (-ν)` the proof
uses the monotone function `-ν (1 + c/r)`, `c = 40K/9`; the constants are the same.) Comparison of
`r(u,v)` with the radius on `Σ` along the ingoing ray then gives `r ≥ (v - s₁)/(2K)`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace FarStep1

variable {a : ℝ} (T : Far a) {ω K : ℝ}

/-- `s ↦ r(-s,s)` is continuous on `[a,∞)`. -/
lemma cont_rS : ContinuousOn (fun s => T.r (-s) s) (Ici a) := by
  have ha := T.ha
  refine T.cont_r.comp (f := fun s : ℝ => ((-s, s) : ℝ × ℝ))
    (continuous_neg.prodMk continuous_id).continuousOn (fun s hs => ?_)
  have hs' : a ≤ s := hs
  exact ⟨hs', le_rfl, by show -s ≤ s; linarith⟩

/-- Growth of `r` along `Σ`: the derivative is at least `2/K`. -/
lemma rS_growth (h : T.OnSigma ω K) {s s' : ℝ} (hs : a ≤ s) (hss : s ≤ s') :
    T.r (-s) s + 2 / K * (s' - s) ≤ T.r (-s') s' := by
  have hc : ContinuousOn (fun t => T.r (-t) t) (Icc s s') :=
    (cont_rS T).mono (fun t ht => hs.trans ht.1)
  have hd := le_of_deriv_nonneg (F := fun t => T.r (-t) t - 2 / K * t)
    (F' := fun t => (T.lam (-t) t - T.nu (-t) t) - 2 / K * 1) hss
    (hc.sub (continuousOn_const.mul continuousOn_id))
    (fun t ht => (h.r_deriv t (hs.trans_lt ht.1)).sub ((hasDerivAt_id t).const_mul (2 / K)))
    (fun t ht => by
      have h1 := h.lam_ge t (hs.trans ht.1.le)
      have h2 := h.nu_ge t (hs.trans ht.1.le)
      have h3 : 2 / K = 1 / K + 1 / K := by ring
      rw [h3]
      linarith)
  have hd' : T.r (-s) s - 2 / K * s ≤ T.r (-s') s' - 2 / K * s' := hd
  linarith

/-- The mass is at most `K`. -/
lemma m_le (h : T.OnSigma ω K) {u v : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) :
    T.m u v ≤ K :=
  (T.m_anti_u hv le_rfl hu huv).trans (h.m_le v hv)

lemma K_le_cube (hK : 1 ≤ K) : K ≤ K ^ 3 := by
  have h1 : 1 ≤ K ^ 2 := one_le_pow₀ hK
  have h2 : K ^ 3 = K * K ^ 2 := by ring
  rw [h2]
  exact le_mul_of_one_le_right (by linarith) h1

/-- `f ≥ 9/10` where `r ≥ 20 K³`. -/
lemma f_ge (h : T.OnSigma ω K) {u v : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v)
    (hr : 20 * K ^ 3 ≤ T.r u v) : 9 / 10 ≤ T.f u v := by
  have h1 := m_le T h hv hu huv.le
  have h2 := T.r_pos hv hu huv
  have h3 := K_le_cube h.hK
  have h4 : 2 * T.m u v / T.r u v ≤ 1 / 10 := by
    rw [div_le_iff₀ h2]
    linarith
  unfold Far.f fOf
  linarith

/-- `q r² ≤ 20K/9` where `r ≥ 20 K³`. -/
lemma q_le (h : T.OnSigma ω K) {u v : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v)
    (hr : 20 * K ^ 3 ≤ T.r u v) : T.q u v * T.r u v ^ 2 ≤ 20 * K / 9 := by
  have h1 := m_le T h hv hu huv.le
  have h2 := T.r_pos hv hu huv
  have h3 := f_ge T h hv hu huv hr
  have h4 := T.f_pos' hv hu huv
  have hK := h.hK
  have h5 : T.q u v * T.r u v ^ 2 = 2 * T.m u v / T.f u v := by
    rw [T.q_eq' hv hu huv]
    field_simp
  rw [h5, div_le_iff₀ h4]
  have h6 : 20 * K / 9 * (9 / 10) ≤ 20 * K / 9 * T.f u v :=
    mul_le_mul_of_nonneg_left h3 (by positivity)
  linarith

/-- On a cone that starts on `Σ` with `r ≥ 20 K³`, `-ν` grows by at most `2/(9K)`. -/
lemma nu_growth (h : T.OnSigma ω K) {u v : ℝ} (hu : a ≤ -u) (huv : -u ≤ v)
    (hr : 20 * K ^ 3 ≤ T.r u (-u)) : -T.nu u v ≤ -T.nu u (-u) + 2 / (9 * K) := by
  have ha := T.ha
  have hK := h.hK
  have hK0 : 0 < K := by linarith
  have hu0 : u < -u := by linarith
  have hu1 : -(-u) ≤ u := by linarith
  -- the radius on the cone
  have hry : ∀ y, -u ≤ y → 20 * K ^ 3 ≤ T.r u y := fun y hy =>
    hr.trans (T.r_le_v hu hu1 hu0.le hy)
  have hrpos : ∀ y, -u ≤ y → 0 < T.r u y := fun y hy =>
    T.r_pos (hu.trans hy) (by linarith) (by linarith)
  have hnu : ∀ y, -u ≤ y → 0 < -T.nu u y := fun y hy => by
    have := T.nu_neg u y (hu.trans hy) (by linarith) (by linarith)
    linarith
  have hcr : ∀ y, -u ≤ y → 40 * K / 9 * (T.r u y)⁻¹ ≤ 1 := fun y hy => by
    rw [← div_eq_mul_inv, div_le_one (hrpos y hy)]
    linarith [hry y hy, K_le_cube hK]
  -- `-ν (1 + c/r)` is nonincreasing
  have hc : ContinuousOn (fun y => -T.nu u y * (1 + 40 * K / 9 * (T.r u y)⁻¹)) (Icc (-u) v) := by
    have h1 : ContinuousOn (fun y => T.nu u y) (Icc (-u) v) :=
      (Far.contOn_v T.cont_nu hu hu1 hu0.le).mono (fun _ hy => hy.1)
    have h2 : ContinuousOn (fun y => T.r u y) (Icc (-u) v) :=
      (Far.contOn_v T.cont_r hu hu1 hu0.le).mono (fun _ hy => hy.1)
    exact h1.neg.mul (continuousOn_const.add (continuousOn_const.mul
      (h2.inv₀ (fun y hy => (hrpos y hy.1).ne'))))
  have key := le_of_deriv_nonpos
    (F := fun y => -T.nu u y * (1 + 40 * K / 9 * (T.r u y)⁻¹))
    (F' := fun y => -(T.q u y * T.lam u y * T.nu u y) * (1 + 40 * K / 9 * (T.r u y)⁻¹) +
      -T.nu u y * (40 * K / 9 * (-T.lam u y / T.r u y ^ 2))) huv hc
    (fun y hy => by
      have hy1 : a ≤ y := hu.trans hy.1.le
      have hy2 : -y < u := by linarith [hy.1]
      have hy3 : u < y := hu0.trans hy.1
      exact ((T.nu_v u y hy1 hy2 hy3).neg).mul
        ((((T.r_v u y hy1 hy2 hy3).inv (hrpos y hy.1.le).ne').const_mul (40 * K / 9)).const_add 1))
    (fun y hy => by
      have hy1 : a ≤ y := hu.trans hy.1.le
      have hy2 : -y ≤ u := by linarith [hy.1]
      have hy3 : u < y := hu0.trans hy.1
      have hrp := hrpos y hy.1.le
      have hN := hnu y hy.1.le
      have hl := T.lam_pos u y hy1 hy2 hy3.le
      have hq0 := T.q_nonneg hy1 hy2 hy3
      have hq := q_le T h hy1 hy2 hy3 (hry y hy.1.le)
      have hc1 := hcr y hy.1.le
      have e : -(T.q u y * T.lam u y * T.nu u y) * (1 + 40 * K / 9 * (T.r u y)⁻¹) +
          -T.nu u y * (40 * K / 9 * (-T.lam u y / T.r u y ^ 2)) =
          -T.nu u y * T.lam u y / T.r u y ^ 2 *
            (T.q u y * T.r u y ^ 2 * (1 + 40 * K / 9 * (T.r u y)⁻¹) - 40 * K / 9) := by
        field_simp
        ring
      rw [e]
      refine mul_nonpos_of_nonneg_of_nonpos (by positivity) ?_
      have h1 : 0 ≤ T.q u y * T.r u y ^ 2 := by positivity
      have h2 : T.q u y * T.r u y ^ 2 * (1 + 40 * K / 9 * (T.r u y)⁻¹) ≤
          T.q u y * T.r u y ^ 2 * 2 := mul_le_mul_of_nonneg_left (by linarith) h1
      linarith)
  have key' : -T.nu u v * (1 + 40 * K / 9 * (T.r u v)⁻¹) ≤
      -T.nu u (-u) * (1 + 40 * K / 9 * (T.r u (-u))⁻¹) := key
  -- evaluation at the end points
  have e1 : -T.nu u v ≤ -T.nu u v * (1 + 40 * K / 9 * (T.r u v)⁻¹) := by
    have h1 := hnu v huv
    have h2 := hrpos v huv
    exact le_mul_of_one_le_right h1.le (by
      have : 0 ≤ 40 * K / 9 * (T.r u v)⁻¹ := by positivity
      linarith)
  have e2 : -T.nu u (-u) * (40 * K / 9 * (T.r u (-u))⁻¹) ≤ 2 / (9 * K) := by
    have h1 : -T.nu u (-u) ≤ K := by
      have := h.nu_le (-u) hu
      rwa [neg_neg] at this
    have h2 : (T.r u (-u))⁻¹ ≤ (20 * K ^ 3)⁻¹ := inv_anti₀ (by positivity) hr
    have h3 : 0 ≤ (T.r u (-u))⁻¹ := (inv_pos.2 (hrpos (-u) le_rfl)).le
    calc -T.nu u (-u) * (40 * K / 9 * (T.r u (-u))⁻¹)
        ≤ K * (40 * K / 9 * (20 * K ^ 3)⁻¹) := by gcongr
      _ = 2 / (9 * K) := by
        field_simp
        ring
  linarith

/-- Growth of `r` along the ingoing rays, measured from `Σ`. -/
lemma r_growth (h : T.OnSigma ω K) {s1 u v : ℝ} (hs1 : a ≤ s1)
    (hr : ∀ s, s1 ≤ s → 20 * K ^ 3 ≤ T.r (-s) s) (hu : -v ≤ u) (hus : u ≤ -s1) :
    T.r u (-u) + (u + v) / (2 * K) ≤ T.r u v := by
  have ha := T.ha
  have hK := h.hK
  have hK0 : 0 < K := by linarith
  have hv : a ≤ v := by linarith
  have hc : ContinuousOn (fun x => T.r x v - T.r x (-x) - 1 / (2 * K) * x) (Icc (-v) u) := by
    have h1 : ContinuousOn (fun x => T.r x v) (Icc (-v) u) :=
      (Far.contOn_u T.cont_r hv).mono (fun x hx => ⟨hx.1, by linarith [hx.2]⟩)
    have h2 : ContinuousOn (fun x => T.r x (-x)) (Icc (-v) u) :=
      T.cont_r.comp (f := fun x : ℝ => ((x, -x) : ℝ × ℝ))
        (continuous_id.prodMk continuous_neg).continuousOn (fun x hx =>
          ⟨by show a ≤ -x; linarith [hx.2], by show -(-x) ≤ x; linarith,
            by show x ≤ -x; linarith [hx.2]⟩)
    exact (h1.sub h2).sub (continuousOn_const.mul continuousOn_id)
  have key := le_of_deriv_nonneg
    (F := fun x => T.r x v - T.r x (-x) - 1 / (2 * K) * x)
    (F' := fun x => T.nu x v - (T.lam x (-x) - T.nu x (-x)) * (-1) - 1 / (2 * K) * 1) hu hc
    (fun x hx => by
      have hx1 : a < -x := by linarith [hx.2]
      have h1 := T.r_u x v hv hx.1 (by linarith)
      have h2 : HasDerivAt (fun x => T.r x (-x)) ((T.lam x (-x) - T.nu x (-x)) * (-1)) x := by
        have h3 := (h.r_deriv (-x) hx1).comp x (hasDerivAt_neg x)
        rw [neg_neg] at h3
        have h4 : (fun t => T.r (-t) t) ∘ (fun x : ℝ => -x) = fun x => T.r x (-x) := by
          funext t
          simp
        rw [← h4]
        exact h3
      exact (h1.sub h2).sub ((hasDerivAt_id x).const_mul (1 / (2 * K))))
    (fun x hx => by
      have hx1 : s1 ≤ -x := by linarith [hx.2]
      have h1 := nu_growth T h (u := x) (v := v) (hs1.trans hx1) (by linarith [hx.1])
        (by have := hr (-x) hx1; rwa [neg_neg] at this)
      have h2 := h.lam_ge (-x) (hs1.trans hx1)
      rw [neg_neg] at h2
      have h3 : 1 / K - 2 / (9 * K) - 1 / (2 * K) = 5 / (18 * K) := by
        field_simp
        ring
      have h4 : 0 < 5 / (18 * K) := by positivity
      linarith)
  have key' : T.r (-v) v - T.r (-v) (- -v) - 1 / (2 * K) * -v ≤
      T.r u v - T.r u (-u) - 1 / (2 * K) * u := key
  rw [neg_neg] at key'
  have e : (u + v) / (2 * K) = 1 / (2 * K) * u + 1 / (2 * K) * v := by ring
  rw [e]
  linarith

end FarStep1

theorem far_step1 {a : ℝ} (T : Far a) {ω K : ℝ} (h : T.OnSigma ω K) :
    ∃ s1 C : ℝ, a ≤ s1 ∧ 1 ≤ C ∧ ∀ u v, s1 ≤ v → -v ≤ u → u ≤ -s1 →
      v ≤ C * T.r u v ∧ -T.nu u v ≤ C ∧ 9 / 10 ≤ T.f u v := by
  have ha := T.ha
  have hK := h.hK
  have hK0 : 0 < K := by linarith
  have hK4 : 0 < K ^ 4 := by positivity
  have hK3 := FarStep1.K_le_cube hK
  have hs1 : a ≤ a + 10 * K ^ 4 := by linarith
  -- the radius on `Σ`
  have hrS : ∀ s, a + 10 * K ^ 4 ≤ s →
      20 * K ^ 3 + 2 / K * (s - (a + 10 * K ^ 4)) ≤ T.r (-s) s := by
    intro s hs
    have h1 := FarStep1.rS_growth T h le_rfl (hs1.trans hs)
    have h2 := T.r_nonneg le_rfl le_rfl (by linarith : -a ≤ a)
    have h3 : 2 / K * (s - a) = 20 * K ^ 3 + 2 / K * (s - (a + 10 * K ^ 4)) := by
      field_simp
      ring
    linarith
  have hrS' : ∀ s, a + 10 * K ^ 4 ≤ s → 20 * K ^ 3 ≤ T.r (-s) s := by
    intro s hs
    have h1 := hrS s hs
    have h2 : 0 ≤ 2 / K * (s - (a + 10 * K ^ 4)) := mul_nonneg (by positivity) (by linarith)
    linarith
  refine ⟨a + 10 * K ^ 4, a + 10 * K ^ 4 + 2 * K, hs1, by linarith, fun u v hv hu hus => ?_⟩
  have hu1 : a + 10 * K ^ 4 ≤ -u := by linarith
  have hu2 : a ≤ -u := hs1.trans hu1
  have huv : u < v := by linarith
  have hr0 : 20 * K ^ 3 ≤ T.r u (-u) := by
    have := hrS' (-u) hu1
    rwa [neg_neg] at this
  have hr1 : 20 * K ^ 3 ≤ T.r u v :=
    hr0.trans (T.r_le_v hu2 (by linarith) (by linarith) (by linarith))
  refine ⟨?_, ?_, FarStep1.f_ge T h (hs1.trans hv) hu huv hr1⟩
  · -- the radius
    have h1 := FarStep1.r_growth T h hs1 hrS' hu hus
    have h2 := hrS (-u) hu1
    rw [neg_neg] at h2
    have h3 : (-u - (a + 10 * K ^ 4)) / (2 * K) ≤ 2 / K * (-u - (a + 10 * K ^ 4)) := by
      have h4 : 0 ≤ (-u - (a + 10 * K ^ 4)) / (2 * K) := div_nonneg (by linarith) (by linarith)
      have h5 : 2 / K * (-u - (a + 10 * K ^ 4)) = 4 * ((-u - (a + 10 * K ^ 4)) / (2 * K)) := by
        field_simp
        ring
      linarith
    have h4 : (v - (a + 10 * K ^ 4)) / (2 * K) ≤ T.r u v := by
      have h5 : (v - (a + 10 * K ^ 4)) / (2 * K) =
          (-u - (a + 10 * K ^ 4)) / (2 * K) + (u + v) / (2 * K) := by ring
      linarith
    rw [div_le_iff₀ (by linarith)] at h4
    have h6 : 1 ≤ T.r u v := by linarith
    have h7 : a + 10 * K ^ 4 ≤ (a + 10 * K ^ 4) * T.r u v :=
      le_mul_of_one_le_right (by linarith) h6
    linarith
  · -- `ν`
    have h1 := FarStep1.nu_growth T h hu2 (by linarith : -u ≤ v) hr0
    have h2 := h.nu_le (-u) hu2
    rw [neg_neg] at h2
    have h3 : 2 / (9 * K) ≤ 1 := by
      rw [div_le_one (by linarith)]
      linarith
    linarith

end ScalarCollapse
