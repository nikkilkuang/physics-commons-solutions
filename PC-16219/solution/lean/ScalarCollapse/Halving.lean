import ScalarCollapse.Step1
import ScalarCollapse.Step2
import ScalarCollapse.Step3

/-!
# Proposition 4: halving the scale (for `ℓ = 1`)
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

theorem halving (g : ℝ) (hg0 : 0 < g) (hg1 : g < 1) :
    ∃ b : ℝ, 10 ≤ b ∧ 10 ^ 4 / b ^ 6 ≤ 1 / 50 ∧ ∀ S : Sol, S.Gap g → S.RInf → ∀ u0 : ℝ, 1 ≤ u0 →
      S.Hyp b 1 u0 → (∀ T, ∃ u > u0, T < S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0) →
      ∃ u1 > u0, S.Hyp b (1 / 2) u1 ∧
        ∀ v, u0 ≤ v → √(2 * b ^ 4) + b ^ 7 ≤ √(S.r u0 v) →
          u1 < v ∧ √(S.r u0 v) - b ^ 7 ≤ √(S.r u1 v) := by
  obtain ⟨b1, hb1, H1⟩ := step1
  obtain ⟨b2, hb2, H2⟩ := step2
  obtain ⟨b3, hb3, H3⟩ := step3 g hg0 hg1
  set b := max b1 (max b2 b3) with hb
  have h1 : b1 ≤ b := le_max_left _ _
  have h2 : b2 ≤ b := (le_max_left _ _).trans (le_max_right _ _)
  have h3 : b3 ≤ b := (le_max_right _ _).trans (le_max_right _ _)
  have h10 : 10 ≤ b := hb1.trans h1
  have hb0 : 0 < b := by linarith
  have hb4 : 0 < b ^ 4 := by positivity
  have hb9 : 0 < b ^ 9 := by positivity
  have hbig : 10 ^ 4 / b ^ 6 ≤ 1 / 50 := by
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    have : (10 : ℝ) ^ 6 ≤ b ^ 6 := pow_le_pow_left₀ (by norm_num) h10 6
    linarith
  refine ⟨b, h10, hbig, fun S hG hR u0 hu0 hH htau => ?_⟩
  have hRpos : 0 < 2 * b ^ 4 := by positivity
  obtain ⟨u', hu', hT⟩ := htau (b ^ 9)
  obtain ⟨um, hum, humT⟩ := S.exists_tau_eq hR hRpos hu0 (le_of_lt hu')
    (T := S.tau (2 * b ^ 4) u0 + b ^ 9) (by linarith) (by linarith)
  have hS1 := H1 b h1 S hR u0 um hu0 hum.1 hH (by linarith)
  have hS2 := H2 b h2 S hR _ u0 um hu0 hum.1 hS1
  obtain ⟨u1, hu1, ht1, hG1⟩ := H3 b h3 S hG hR _ u0 um hu0 hum.1 hS1 hS2 (by linarith)
  have hu01 : u0 < u1 := by
    rcases hu1.1.eq_or_lt with h | h
    · rw [← h, sub_self] at ht1
      linarith
    · exact h
  have hu1' : 1 ≤ u1 := hu0.trans hu1.1
  refine ⟨u1, hu01, ⟨?_, ?_⟩, ?_⟩
  · intro v hv hrv
    have hm1 : S.m u1 (S.V u1 (2 * b ^ 4)) ≤ 1 / 2 := (Sol.m_le_Gled hR hRpos _ hu1').trans hG1
    have hvV : v ≤ S.V u1 (2 * b ^ 4) := (S.le_V_iff hR hu1' hv hRpos.le).2 (by linarith)
    exact (S.m_mono_v hu1' hv hvV).trans hm1
  · intro v hv hrv
    exact hS2.Z_half u1 hu1 ht1 v hv (by linarith)
  · intro v hv hrv
    exact hS1.ray v hv hrv u1 hu1

end ScalarCollapse
