import ScalarCollapse.CauchyMain
import ScalarCollapse.CauchyExamples

/-!
# Check: flat space and the expanding universe

The main theorem applied to flat space. The conclusion fails for the expanding universe, which is
complete and has a nonconstant scalar field, but is not asymptotically flat.

Written by the referee of `reviews/review47_lean_cauchy_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

/-- Flat space: `h v = 1 + v`, and `T` is flat space in the coordinates of Luk–Oh, `r = (V-U)/2`. -/
theorem minkowski_part : (∃ T h, CauchyDev.minkowski.IsPart T h) ∧
    ∀ T h, CauchyDev.minkowski.IsPart T h → (∀ v, 0 ≤ v → h v = 1 + v) ∧
      (∀ U V, 1 ≤ U → U ≤ V → T.r U V = (V - U) / 2 ∧ T.φ U V = 0 ∧ T.m U V = 0) ∧
      T.Normalised ∧ ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering := by
  obtain ⟨h1, h2, h3⟩ := CauchyDev.minkowski_hyp
  obtain ⟨-, -, hex, hall⟩ := CauchyDev.complete_scatters CauchyDev.minkowski h1 h2
    (ω := 1) (by norm_num) (h3 1)
  refine ⟨hex, fun T h H => ?_⟩
  have hh : ∀ v, 0 ≤ v → h v = 1 + v := fun v hv => by
    rw [H.h_eq v hv]; show 1 + 2 * ((v - 0) / 2) = 1 + v; ring
  refine ⟨hh, fun U V hU hUV => ?_, (hall T h H).1, (hall T h H).2.2.1, (hall T h H).2.2.2.1⟩
  have a1 : 0 ≤ U - 1 := by linarith
  have a2 : U - 1 ≤ V - 1 := by linarith
  have eU : h (U - 1) = U := by rw [hh _ a1]; ring
  have eV : h (V - 1) = V := by rw [hh _ (a1.trans a2)]; ring
  have b1 := H.r_eq (U - 1) (V - 1) a1 a2
  have b2 := H.φ_eq (U - 1) (V - 1) a1 a2
  have b3 := H.m_eq (U - 1) (V - 1) a1 a2
  rw [eU, eV] at b1 b2 b3
  refine ⟨?_, ?_, ?_⟩
  · rw [b1]; show (V - 1 - (U - 1)) / 2 = (V - U) / 2; ring
  · rw [b2]; rfl
  · rw [b3]; show (V - 1 - (U - 1)) / 2 / 2 * (1 + 4 * (1 / 2) * (-1 / 2) / 1) = 0; norm_num

lemma cosm_mass {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ E) :
    CauchyDev.cosmology.m u v = ((v - u) / 2) ^ 3 / (8 * √(1 + (u + v) / 2) ^ 3) := by
  have hx := (CauchyExamples.rt_pos h).ne'
  have e := CauchyExamples.eta_eq h
  show (v - u) / 2 * √(1 + (u + v) / 2) / 2 * (1 + 4 *
    (√(1 + (u + v) / 2) / 2 + (v - u) / 2 / (4 * √(1 + (u + v) / 2))) *
    (-(√(1 + (u + v) / 2) / 2) + (v - u) / 2 / (4 * √(1 + (u + v) / 2))) / (1 + (u + v) / 2)) = _
  generalize √(1 + (u + v) / 2) = x at hx e ⊢
  rw [e]
  generalize (v - u) / 2 = w
  field_simp
  ring

/-- The expanding universe is a complete development (`OutgoingComplete`, `IngoingComplete`), it has
a part `(T, h)`, and no part of it scatters. So `AsympFlat` cannot be dropped in the main theorem, and
the conclusion is not true for a trivial reason. -/
theorem cosmology_not_scattering :
    CauchyDev.cosmology.OutgoingComplete ∧ CauchyDev.cosmology.IngoingComplete ∧
    (∃ T h, CauchyDev.cosmology.IsPart T h) ∧
    ∀ T h, CauchyDev.cosmology.IsPart T h → ¬ T.GloballyBVScattering := by
  obtain ⟨h1, h2, -, -⟩ := CauchyDev.cosmology_facts
  refine ⟨h1, h2, ?_, ?_⟩
  · refine CauchyDev.exists_part CauchyDev.cosmology rfl (fun u v h => ?_) ?_
    · have hx := CauchyExamples.rt_pos h
      have hw : 0 ≤ (v - u) / 2 := by have : u ≤ v := h.2; linarith
      show 0 < √(1 + (u + v) / 2) / 2 + (v - u) / 2 / (4 * √(1 + (u + v) / 2))
      positivity
    · refine tendsto_atTop_mono' atTop ?_ (tendsto_id.atTop_div_const (show (0 : ℝ) < 2 by norm_num))
      filter_upwards [eventually_ge_atTop (0 : ℝ)] with v hv
      show v / 2 ≤ (v - 0) / 2 * √(1 + (0 + v) / 2)
      have : 1 ≤ √(1 + (0 + v) / 2) := by rw [Real.one_le_sqrt]; linarith
      nlinarith
  · rintro T h H ⟨hm, -, -⟩
    obtain ⟨U, hU⟩ := hm 1 one_pos
    obtain ⟨a, ha, hae⟩ : max U 1 ∈ h '' Ici 0 := by rw [H.surj]; exact le_max_right U 1
    have ha0 : (0 : ℝ) ≤ a := ha
    obtain ⟨N, hN⟩ : ∃ N, N = 32 * (1 + a) := ⟨_, rfl⟩
    have hN0 : 0 < N := by rw [hN]; linarith
    have hab : a < a + 2 * N := by linarith
    have hlt : h a < h (a + 2 * N) := H.mono ha (show (0 : ℝ) ≤ a + 2 * N by linarith) hab
    have h3 := (hU (h a) (h (a + 2 * N)) (by rw [hae]; exact le_max_left U 1) hlt).2
    have hE : ((a, a + 2 * N) : ℝ × ℝ) ∈ E :=
      ⟨by show 0 ≤ a + (a + 2 * N); linarith, by show a ≤ a + 2 * N; linarith⟩
    rw [H.m_eq a (a + 2 * N) ha0 hab.le, cosm_mass hE] at h3
    have hx := CauchyExamples.rt_pos hE
    have e := CauchyExamples.eta_eq hE
    generalize √(1 + (a + (a + 2 * N)) / 2) = x at hx e h3
    have e' : (a + 2 * N - a) / 2 = N := by ring
    rw [e', div_le_iff₀ (by positivity)] at h3
    have h4 : 4 * x ≤ N := by
      by_contra hc
      push_neg at hc
      nlinarith
    have h5 : (4 * x) ^ 3 ≤ N ^ 3 := pow_le_pow_left₀ (by positivity) h4 3
    have h6 : 0 < x ^ 3 := by positivity
    nlinarith

end ScalarCollapse.CauchyCheck
