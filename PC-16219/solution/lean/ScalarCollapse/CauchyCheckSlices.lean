import ScalarCollapse.CauchyMain

/-!
# Check: slices of flat space

`Σ : t = F(x)` with `F` even and `F' = tanh g`, `g` odd and `C¹` (every smooth spherically symmetric
spacelike slice of flat space is of this form). With `W' = e^g`, `W 0 = 0`:
`t + x = W v`, `t - x = W u` up to a constant, `r = (W v - W u)/2`, `Ω² = W'(u) W'(v)`.
The mean curvature of the slice is not restricted.

Written by the referee of `reviews/review47_lean_cauchy_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

def W (g : ℝ → ℝ) (x : ℝ) : ℝ := ∫ t in (0 : ℝ)..x, Real.exp (g t)

lemma W_deriv {g : ℝ → ℝ} (hg : Continuous g) (x : ℝ) : HasDerivAt (W g) (Real.exp (g x)) x :=
  intervalIntegral.integral_hasDerivAt_right ((Real.continuous_exp.comp hg).intervalIntegrable _ _)
    ((Real.continuous_exp.comp hg).stronglyMeasurableAtFilter _ _) (Real.continuous_exp.comp hg).continuousAt

lemma W_cont {g : ℝ → ℝ} (hg : Continuous g) : Continuous (W g) :=
  continuous_iff_continuousAt.2 fun x => (W_deriv hg x).continuousAt

lemma W_mono {g : ℝ → ℝ} (hg : Continuous g) : StrictMono (W g) :=
  strictMono_of_deriv_pos fun x => by rw [(W_deriv hg x).deriv]; exact Real.exp_pos _

variable (g g' : ℝ → ℝ) (hg : ∀ x, HasDerivAt g (g' x) x) (hg' : Continuous g') (hodd : ∀ x, g (-x) = -g x)

include hg hg' hodd in
lemma cont_g : Continuous g := by
  have _ := hg'; have _ := hodd
  exact continuous_iff_continuousAt.2 fun x => (hg x).continuousAt

/-- Flat space with the slice `t = F(x)`, `F' = tanh g`. -/
def flatSlice : CauchyDev :=
  have hc : Continuous g := cont_g g g' hg hg' hodd
  have he : ∀ x, HasDerivAt (fun x => Real.exp (g x)) (g' x * Real.exp (g x)) x := fun x =>
    ((hg x).exp).congr_deriv (mul_comm _ _)
  have c1 : Continuous fun p : ℝ × ℝ => g p.1 := hc.comp continuous_fst
  have c2 : Continuous fun p : ℝ × ℝ => g p.2 := hc.comp continuous_snd
  have c1' : Continuous fun p : ℝ × ℝ => g' p.1 := hg'.comp continuous_fst
  have c2' : Continuous fun p : ℝ × ℝ => g' p.2 := hg'.comp continuous_snd
  have cz : Continuous fun _ : ℝ × ℝ => (0 : ℝ) := continuous_const
  { D := E
    D_sub := le_rfl
    D_init := fun s hs => ⟨by show 0 ≤ -s + s; linarith, by show -s ≤ s; linarith⟩
    D_past := fun _ _ _ _ _ h _ _ => h
    D_open := fun _ _ => self_mem_nhdsWithin
    r := fun u v => (W g v - W g u) / 2
    φ := fun _ _ => 0
    Om := fun u v => Real.exp (g u) * Real.exp (g v)
    lam := fun _ v => Real.exp (g v) / 2
    nu := fun u _ => -(Real.exp (g u) / 2)
    ruv := fun _ _ => 0
    lamv := fun _ v => g' v * Real.exp (g v) / 2
    nuu := fun u _ => -(g' u * Real.exp (g u) / 2)
    φu := fun _ _ => 0, φv := fun _ _ => 0, φuu := fun _ _ => 0, φuv := fun _ _ => 0, φvv := fun _ _ => 0
    Omu := fun u v => g' u * Real.exp (g u) * Real.exp (g v)
    Omv := fun u v => Real.exp (g u) * (g' v * Real.exp (g v))
    r_C1 :=
      { cont := ((((W_cont hc).comp continuous_snd).sub ((W_cont hc).comp continuous_fst)).div_const 2).continuousOn
        cont_u := ((Real.continuous_exp.comp c1).div_const 2).neg.continuousOn
        cont_v := ((Real.continuous_exp.comp c2).div_const 2).continuousOn
        deriv_u := fun u v _ _ _ => (((W_deriv hc u).const_sub (W g v)).div_const 2).congr_deriv (by ring)
        deriv_v := fun u v _ _ _ => ((W_deriv hc v).sub_const (W g u)).div_const 2 }
    lam_C1 :=
      { cont := ((Real.continuous_exp.comp c2).div_const 2).continuousOn
        cont_u := cz.continuousOn
        cont_v := ((c2'.mul (Real.continuous_exp.comp c2)).div_const 2).continuousOn
        deriv_u := fun u v _ _ _ => hasDerivAt_const u _
        deriv_v := fun u v _ _ _ => (he v).div_const 2 }
    nu_C1 :=
      { cont := ((Real.continuous_exp.comp c1).div_const 2).neg.continuousOn
        cont_u := ((c1'.mul (Real.continuous_exp.comp c1)).div_const 2).neg.continuousOn
        cont_v := cz.continuousOn
        deriv_u := fun u v _ _ _ => ((he u).div_const 2).neg
        deriv_v := fun u v _ _ _ => hasDerivAt_const v _ }
    φ_C1 := ⟨cz.continuousOn, cz.continuousOn, cz.continuousOn, fun u _ _ _ _ => hasDerivAt_const u _, fun _ v _ _ _ => hasDerivAt_const v _⟩
    φu_C1 := ⟨cz.continuousOn, cz.continuousOn, cz.continuousOn, fun u _ _ _ _ => hasDerivAt_const u _, fun _ v _ _ _ => hasDerivAt_const v _⟩
    φv_C1 := ⟨cz.continuousOn, cz.continuousOn, cz.continuousOn, fun u _ _ _ _ => hasDerivAt_const u _, fun _ v _ _ _ => hasDerivAt_const v _⟩
    Om_C1 :=
      { cont := ((Real.continuous_exp.comp c1).mul (Real.continuous_exp.comp c2)).continuousOn
        cont_u := ((c1'.mul (Real.continuous_exp.comp c1)).mul (Real.continuous_exp.comp c2)).continuousOn
        cont_v := ((Real.continuous_exp.comp c1).mul (c2'.mul (Real.continuous_exp.comp c2))).continuousOn
        deriv_u := fun u v _ _ _ => (he u).mul_const _
        deriv_v := fun u v _ _ _ => (he v).const_mul _ }
    Om_pos := fun u v _ => mul_pos (Real.exp_pos _) (Real.exp_pos _)
    Om_init := fun s _ => by show Real.exp (g (-s)) * Real.exp (g s) = 1; rw [← Real.exp_add, hodd, neg_add_cancel, Real.exp_zero]
    r_centre := fun u _ => by show (W g u - W g u) / 2 = 0; ring
    r_pos := fun u v _ huv => by have := W_mono hc huv; show 0 < (W g v - W g u) / 2; linarith
    eq_uv := fun u v _ => by ring
    eq_uu := fun u v _ => by ring
    eq_vv := fun u v _ => by ring
    eq_φ := fun u v _ => by ring }

/-- For slices of flat space `AsympFlat ω` says exactly: the slice is uniformly spacelike near
infinity (`|F'| ≤ tanh G < 1` for `s ≥ s₀`). No condition on the mean curvature, or on `F''`. -/
theorem flatSlice_asympFlat_iff (ω : ℝ) :
    (flatSlice g g' hg hg' hodd).AsympFlat ω ↔ ∃ G s0 : ℝ, ∀ s, s0 ≤ s → |g s| ≤ G := by
  have hal : ∀ u v, (flatSlice g g' hg hg' hodd).al u v = 0 := fun u v => by simp [CauchyDev.al, flatSlice]
  have hbe : ∀ u v, (flatSlice g g' hg hg' hodd).be u v = 0 := fun u v => by simp [CauchyDev.be, flatSlice]
  have hφ : ∀ u v, (flatSlice g g' hg hg' hodd).φ u v = 0 := fun _ _ => rfl
  have hl : ∀ u v, (flatSlice g g' hg hg' hodd).lam u v = Real.exp (g v) / 2 := fun _ _ => rfl
  have hn : ∀ u v, (flatSlice g g' hg hg' hodd).nu u v = -(Real.exp (g u) / 2) := fun _ _ => rfl
  unfold CauchyDev.AsympFlat
  simp only [hal, hbe, hφ, hl, hn, deriv_const, abs_zero, mul_zero, neg_neg, hodd]
  constructor
  · rintro ⟨K, s0, hK, -, h⟩
    refine ⟨Real.log (2 * K), s0, fun s hs => ?_⟩
    obtain ⟨-, h2, -, h4, -⟩ := h s hs
    have hK2 : 0 < 2 * K := by linarith
    have a1 : g s ≤ Real.log (2 * K) := (Real.le_log_iff_exp_le hK2).2 (by linarith)
    have a2 : -g s ≤ Real.log (2 * K) := (Real.le_log_iff_exp_le hK2).2 (by linarith)
    exact abs_le.2 ⟨by linarith, a1⟩
  · rintro ⟨G, s0, h⟩
    have hG : 1 ≤ Real.exp |G| := Real.one_le_exp (abs_nonneg _)
    refine ⟨2 * Real.exp |G|, max s0 1, by linarith, le_max_right _ _, fun s hs => ?_⟩
    have h1 := (h s ((le_max_left _ _).trans hs)).trans (le_abs_self G)
    obtain ⟨b1, b2⟩ := abs_le.1 h1
    have c1 : Real.exp (g s) ≤ Real.exp |G| := Real.exp_le_exp.2 b2
    have c2 : Real.exp (-g s) ≤ Real.exp |G| := Real.exp_le_exp.2 (by linarith)
    have c3 : (Real.exp |G|)⁻¹ ≤ Real.exp (g s) := by rw [← Real.exp_neg]; exact Real.exp_le_exp.2 b1
    have c4 : (Real.exp |G|)⁻¹ ≤ Real.exp (-g s) := by rw [← Real.exp_neg]; exact Real.exp_le_exp.2 (by linarith)
    have e : 1 / (2 * Real.exp |G|) = (Real.exp |G|)⁻¹ / 2 := by field_simp
    rw [e]
    have hp : 0 ≤ 2 * Real.exp |G| := by positivity
    refine ⟨by linarith, by linarith, by linarith, by linarith, hp, hp, hp, hp⟩

/-- Uniformly spacelike slices are complete developments, and the theorem applies. -/
theorem flatSlice_scatters {G : ℝ} (hG : ∀ s, |g s| ≤ G) :
    (flatSlice g g' hg hg' hodd).OutgoingComplete ∧ (flatSlice g g' hg hg' hodd).IngoingComplete ∧
    ∃ T h, (flatSlice g g' hg hg' hodd).IsPart T h ∧ ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering := by
  have hc : Continuous g := cont_g g g' hg hg' hodd
  have h1 : (flatSlice g g' hg hg' hodd).OutgoingComplete := by
    intro u v0 h C
    have hE : ((u, v0) : ℝ × ℝ) ∈ E := h
    have hG0 : 0 ≤ G := (abs_nonneg _).trans (hG 0)
    have hlow : ∀ x, Real.exp (-G) ≤ Real.exp (g x) := fun x => Real.exp_le_exp.2 (abs_le.1 (hG x)).1
    obtain ⟨L, hL⟩ : ∃ L, L = (|C| + 1) / (Real.exp (-G) * Real.exp (-G)) := ⟨_, rfl⟩
    have hpos : 0 < Real.exp (-G) * Real.exp (-G) := by positivity
    have hL0 : 0 < L := by rw [hL]; positivity
    refine ⟨v0 + L, by linarith, ⟨by have : 0 ≤ u + v0 := hE.1; show 0 ≤ u + (v0 + L); linarith,
      by have : u ≤ v0 := hE.2; show u ≤ v0 + L; linarith⟩, ?_⟩
    have h2 : ∫ _ in v0..(v0 + L), Real.exp (-G) * Real.exp (-G) ≤
        ∫ y in v0..(v0 + L), Real.exp (g u) * Real.exp (g y) :=
      intervalIntegral.integral_mono_on (by linarith) intervalIntegrable_const
        ((continuous_const.mul (Real.continuous_exp.comp hc)).intervalIntegrable _ _)
        (fun y _ => mul_le_mul (hlow u) (hlow y) (Real.exp_pos _).le (Real.exp_pos _).le)
    rw [intervalIntegral.integral_const, smul_eq_mul, hL, add_sub_cancel_left, div_mul_cancel₀ _ hpos.ne'] at h2
    rw [← hL] at h2
    have := le_abs_self C
    show C < ∫ y in v0..(v0 + L), Real.exp (g u) * Real.exp (g y)
    linarith
  have h2 : (flatSlice g g' hg hg' hodd).IngoingComplete := by
    intro v hv h
    exact absurd (show ((v, v) : ℝ × ℝ) ∈ E from ⟨by show 0 ≤ v + v; linarith, le_rfl⟩) h
  obtain ⟨-, -, ⟨T, h, hT⟩, hall⟩ := CauchyDev.complete_scatters (flatSlice g g' hg hg' hodd) h1 h2 (ω := 1)
    (by norm_num) ((flatSlice_asympFlat_iff g g' hg hg' hodd 1).2 ⟨G, 0, fun s _ => hG s⟩)
  exact ⟨h1, h2, T, h, hT, (hall T h hT).2.2.1, (hall T h hT).2.2.2.1⟩

end ScalarCollapse.CauchyCheck
