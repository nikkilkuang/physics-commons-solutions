import ScalarCollapse.FarStep1
import ScalarCollapse.FarStep2
import ScalarCollapse.FarBounds

/-!
# Growth of `r` on the outgoing cone from the centre of `Σ`, with a uniform constant

`far_step1`, `far_step2` and the bound for `r` in `far_bounds`, with constants that are chosen
before the solution. On the compact part `{v ≤ s₁ + 1}`, `s₁ = a + 10 K⁴`, bounds are assumed.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace FarUniform

/-- The bound for `r` in `far_step1`, with its explicit constants `s₁ = a + 10 K⁴` and
`C₁ = s₁ + 2 K`. -/
lemma r_ge_out {a : ℝ} (T : Far a) {ω K : ℝ} (h : T.OnSigma ω K) {u v : ℝ} (hu : -v ≤ u)
    (hus : u ≤ -(a + 10 * K ^ 4)) : v ≤ (a + 10 * K ^ 4 + 2 * K) * T.r u v := by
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
  have hu1 : a + 10 * K ^ 4 ≤ -u := by linarith
  -- the growth along the ingoing ray
  have h1 := FarStep1.r_growth T h hs1 hrS' hu hus
  have h2 := hrS (-u) hu1
  rw [neg_neg] at h2
  have h3 : (-u - (a + 10 * K ^ 4)) / (2 * K) ≤ 2 / K * (-u - (a + 10 * K ^ 4)) := by
    have h4 : 0 ≤ (-u - (a + 10 * K ^ 4)) / (2 * K) := div_nonneg (by linarith) (by linarith)
    have h5 : 2 / K * (-u - (a + 10 * K ^ 4)) = 4 * ((-u - (a + 10 * K ^ 4)) / (2 * K)) := by
      field_simp
      ring
    linarith
  have h4 : 20 * K ^ 3 + (v - (a + 10 * K ^ 4)) / (2 * K) ≤ T.r u v := by
    have h5 : (v - (a + 10 * K ^ 4)) / (2 * K) =
        (-u - (a + 10 * K ^ 4)) / (2 * K) + (u + v) / (2 * K) := by ring
    linarith
  have h5 : 0 ≤ (v - (a + 10 * K ^ 4)) / (2 * K) := div_nonneg (by linarith) (by linarith)
  have h6 : 1 ≤ T.r u v := by linarith
  have h7 : a + 10 * K ^ 4 ≤ (a + 10 * K ^ 4) * T.r u v :=
    le_mul_of_one_le_right (by linarith) h6
  have h8 : (v - (a + 10 * K ^ 4)) / (2 * K) ≤ T.r u v := by
    have : 0 ≤ 20 * K ^ 3 := by positivity
    linarith
  rw [div_le_iff₀ (by linarith)] at h8
  linarith

/-- `far_step2` (the bounds for `-ν` and `r`) with constants that depend only on `K` and on the
bounds `c₀`, `c'`, `G` on the rays `v = s₁` and `v = s₁ + 1`. -/
lemma near {K c0 c' G : ℝ} (hK : 1 ≤ K) (hc0 : 0 < c0) (hc' : 0 < c') :
    ∃ C, 1 ≤ C ∧ ∀ (a : ℝ) (T : Far a) (ω s1 : ℝ), T.OnSigma ω K → a ≤ s1 →
      (∀ x, -s1 ≤ x → x ≤ 0 → c0 ≤ T.r x (s1 + 1) ∧ c' ≤ T.r x (s1 + 1) - T.r x s1 ∧
        T.ga x (s1 + 1) ≤ G) →
      ∀ u v, s1 + 1 ≤ v → -s1 ≤ u → u ≤ 0 → -T.nu u v ≤ C ∧ 1 ≤ C * T.r u v := by
  -- the gap parameter
  obtain ⟨d, hd⟩ : ∃ d : ℝ, d = min (9 / 50) (c' / (20 * K)) := ⟨_, rfl⟩
  have h20 : 0 < 20 * K := by linarith
  have hd0 : 0 < d := by rw [hd]; exact lt_min (by norm_num) (div_pos hc' h20)
  have hd1 : d ≤ 9 / 50 := by rw [hd]; exact min_le_left _ _
  have hd2 : d * (20 * K) ≤ c' := (le_div_iff₀ h20).1 (by rw [hd]; exact min_le_right _ _)
  obtain ⟨g, hg⟩ : ∃ g : ℝ, g = min (9 / 10) (d / 4 * Real.exp (-(4 / d))) := ⟨_, rfl⟩
  have hg0 : 0 < g := by
    rw [hg]; exact lt_min (by norm_num) (mul_pos (by linarith) (Real.exp_pos _))
  -- the constant
  obtain ⟨X, hX⟩ : ∃ X : ℝ, X = max G 1 * Real.exp (2 / (g * c0) * K) := ⟨_, rfl⟩
  have hX0 : 0 ≤ X := by
    rw [hX]
    exact mul_nonneg (zero_le_one.trans (le_max_right _ _)) (Real.exp_pos _).le
  have hci : 0 < 1 / c0 := by positivity
  refine ⟨1 + 1 / c0 + X, by linarith, fun a T ω s1 h hs hb u v hv hu hu0 => ?_⟩
  have ha := T.ha
  have hb1 : a ≤ s1 + 1 := by linarith
  have hf : ∀ y, s1 + 1 ≤ y → g ≤ T.f u y := fun y hy => by
    rw [hg]
    exact FarStep2.f_ge T h hs hd0 hd1 hd2 hy hu hu0 (hb u hu hu0).2.1
  have hr : ∀ y, s1 + 1 ≤ y → c0 ≤ T.r u y := fun y hy =>
    (hb u hu hu0).1.trans (T.r_le_v hb1 (by linarith) (by linarith) hy)
  constructor
  · have h1 := T.neg_nu_le_ga (u := u) (v := v) (by linarith) (by linarith) (by linarith)
    have h2 := FarStep2.ga_le T h hg0 hc0 hb1 hv (u := u) (by linarith) (by linarith) hf hr
    have h3 : T.ga u (s1 + 1) ≤ max G 1 := (hb u hu hu0).2.2.trans (le_max_left _ _)
    have h4 : T.ga u (s1 + 1) * Real.exp (2 / (g * c0) * K) ≤ X := by
      rw [hX]
      exact mul_le_mul_of_nonneg_right h3 (Real.exp_pos _).le
    linarith
  · have h1 := hr v hv
    calc (1 : ℝ) = 1 / c0 * c0 := by field_simp
      _ ≤ (1 + 1 / c0 + X) * T.r u v := mul_le_mul (by linarith) h1 hc0.le (by linarith)

end FarUniform

theorem far_r_uniform {a K c0 c' G : ℝ} (ha : 1 ≤ a) (hK : 1 ≤ K) (hc0 : 0 < c0) (hc' : 0 < c') :
    ∃ C, 1 ≤ C ∧ ∀ (T : Far a) (ω : ℝ), T.OnSigma ω K →
      (∀ x, -(a + 10 * K ^ 4) ≤ x → x ≤ 0 → c0 ≤ T.r x (a + 10 * K ^ 4 + 1) ∧
        c' ≤ T.r x (a + 10 * K ^ 4 + 1) - T.r x (a + 10 * K ^ 4) ∧
        T.ga x (a + 10 * K ^ 4 + 1) ≤ G) →
      ∀ v, a + 10 * K ^ 4 + 1 ≤ v → v ≤ C * T.r 0 v := by
  obtain ⟨C2, hC2, H2⟩ := FarUniform.near (G := G) hK hc0 hc'
  have hK4 : 0 < K ^ 4 := by positivity
  have hs1 : a ≤ a + 10 * K ^ 4 := by linarith
  have hC1 : 1 ≤ a + 10 * K ^ 4 + 2 * K := by linarith
  have hs0 : 0 ≤ a + 10 * K ^ 4 := by linarith
  refine ⟨(a + 10 * K ^ 4 + 2 * K) + (a + 10 * K ^ 4 + 2 * K) * C2 ^ 2 * (a + 10 * K ^ 4), ?_,
    fun T ω h hb v hv => ?_⟩
  · have : 0 ≤ (a + 10 * K ^ 4 + 2 * K) * C2 ^ 2 * (a + 10 * K ^ 4) :=
      mul_nonneg (mul_nonneg (by linarith) (sq_nonneg _)) hs0
    linarith
  · have H := H2 a T ω (a + 10 * K ^ 4) h hs1 hb
    exact FarBounds.r_ge_near T hs1 hC1 hC2 (by linarith)
      (FarUniform.r_ge_out T h (by linarith) le_rfl) (fun x hx hx0 => (H x v hv hx hx0).1)
      (by linarith) le_rfl (H 0 v hv (by linarith) le_rfl).2

end ScalarCollapse
