import ScalarCollapse.HalvingDefs
import ScalarCollapse.Window
import ScalarCollapse.Step3Aux

/-!
# Proposition 4, Step 3: the ledger must drop below `1/2`
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace Step3

namespace Ctx

variable {S : Sol} {b c u0 um u1 u2 : ℝ} {K K' : ℝ → ℝ} {u v : ℝ}

/-! ### `N` at `r = R` -/

/-- The pointwise inequality in `NR_osc`. -/
lemma NR_alg {R n G t z A B H k : ℝ} (hR : 0 < R) (e : t - z = A - B) (hn0 : 0 ≤ n) (hn : n ≤ G)
    (hA : A ^ 2 ≤ H) (hK : 9 / 20 * B ^ 2 * G ≤ k) :
    (R * (n / R * (t - z))) ^ 2 ≤ (2 * H * G + 40 / 9 * k) * G := by
  have e1 : R * (n / R * (t - z)) = n * (A - B) := by
    rw [e]
    field_simp
  rw [e1]
  have h1 : (A - B) ^ 2 ≤ 2 * H + 2 * B ^ 2 := by nlinarith [sq_nonneg (A + B)]
  have h2 : n ^ 2 ≤ G ^ 2 := pow_le_pow_left₀ hn0 hn 2
  have hG : 0 ≤ G := hn0.trans hn
  calc (n * (A - B)) ^ 2 = n ^ 2 * (A - B) ^ 2 := by ring
    _ ≤ G ^ 2 * (2 * H + 2 * B ^ 2) := mul_le_mul h2 h1 (sq_nonneg _) (sq_nonneg _)
    _ = (2 * H * G + 40 / 9 * (9 / 20 * B ^ 2 * G)) * G := by ring
    _ ≤ (2 * H * G + 40 / 9 * k) * G := mul_le_mul_of_nonneg_right (by linarith) hG

/-- The final arithmetic in `NR_osc`. -/
lemma NR_arith {b D k : ℝ} (hb : 10 ^ 13 ≤ b) (hD0 : 0 ≤ D) (hD : D ≤ 15 * b ^ 4) (hk0 : 0 ≤ k)
    (hk : k ≤ 69 / b ^ 5) :
    (2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * D + 40 / 9 * k) * D ≤ 5000 / b := by
  have hb0 : 0 < b := by linarith [show (0 : ℝ) < 10 ^ 13 by norm_num]
  have h1 : 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * D ≤ 1 / b ^ 5 := by
    calc 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * D ≤ 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * (15 * b ^ 4) :=
          mul_le_mul_of_nonneg_left hD (by positivity)
      _ = 12 * 10 ^ 11 / b ^ 6 := by field_simp; norm_num
      _ ≤ 1 / b ^ 5 := by
        rw [div_le_div_iff₀ (by positivity) (by positivity)]
        have : 12 * 10 ^ 11 ≤ b := by
          linarith [show (12 * 10 ^ 11 : ℝ) ≤ 10 ^ 13 by norm_num]
        calc 12 * 10 ^ 11 * b ^ 5 ≤ b * b ^ 5 := mul_le_mul_of_nonneg_right this (by positivity)
          _ = 1 * b ^ 6 := by ring
  have h2 : 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * D + 40 / 9 * k ≤ 308 / b ^ 5 := by
    have e3 : (308 : ℝ) / b ^ 5 = 1 / b ^ 5 + 307 / 69 * (69 / b ^ 5) := by ring
    rw [e3]
    have : 40 / 9 * k ≤ 307 / 69 * (69 / b ^ 5) := by
      calc 40 / 9 * k ≤ 307 / 69 * k := mul_le_mul_of_nonneg_right (by norm_num) hk0
        _ ≤ _ := mul_le_mul_of_nonneg_left hk (by norm_num)
    linarith
  calc (2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * D + 40 / 9 * k) * D ≤ 308 / b ^ 5 * (15 * b ^ 4) :=
        mul_le_mul h2 hD hD0 (by positivity)
    _ = 4620 / b := by field_simp; norm_num
    _ ≤ 5000 / b := div_le_div_of_nonneg_right (by norm_num) hb0.le

/-- Oscillation of `N` at `r = R` on the window. -/
lemma NR_osc (w : Ctx S b c u0 um u1 u2 K K') {u : ℝ} (hu : u ∈ Icc u1 u2) :
    (2 * b ^ 4 * (S.phi u (S.V u (2 * b ^ 4)) - c) -
      2 * b ^ 4 * (S.phi u1 (S.V u1 (2 * b ^ 4)) - c)) ^ 2 ≤ 5000 / b := by
  have hR0 := w.R0
  have hsub : Icc u1 u ⊆ Ici 1 := fun x hx => w.one_le_u1.trans hx.1
  obtain ⟨h, hh⟩ : ∃ h, h = 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 := ⟨_, rfl⟩
  have hh0 : 0 ≤ h := by rw [hh]; positivity
  have c1 : ContinuousOn (fun x => 2 * b ^ 4 * (S.phi x (S.V x (2 * b ^ 4)) - c)) (Icc u1 u) :=
    continuousOn_const.mul
      (((S.contOn_comp_V w.hR hR0 S.cont_phi).mono hsub).sub continuousOn_const)
  have c2 : ContinuousOn (fun x => h * S.tau (2 * b ^ 4) x + 40 / 9 * K x) (Icc u1 u) :=
    (continuousOn_const.mul ((S.contOn_tau w.hR hR0).mono hsub)).add
      (continuousOn_const.mul (w.Kc.mono (Icc_subset_Icc_right hu.2)))
  have d1 : ∀ x ∈ Ioo u1 u,
      HasDerivAt (fun x => 2 * b ^ 4 * (S.phi x (S.V x (2 * b ^ 4)) - c))
        (2 * b ^ 4 * (-S.nu x (S.V x (2 * b ^ 4)) / (2 * b ^ 4) *
          (S.th x (S.V x (2 * b ^ 4)) - S.ze x (S.V x (2 * b ^ 4))))) x :=
    fun x hx => ((S.phi_V_deriv w.hR hR0 (w.one_le_u1.trans_lt hx.1)).sub_const c).const_mul _
  have d2 : ∀ x ∈ Ioo u1 u, HasDerivAt (fun x => h * S.tau (2 * b ^ 4) x + 40 / 9 * K x)
      (h * S.ga x (S.V x (2 * b ^ 4)) + 40 / 9 * K' x) x :=
    fun x hx => ((S.tau_deriv w.hR hR0 (w.one_le_u1.trans_lt hx.1)).const_mul _).add
      ((w.Kd x ⟨hx.1, hx.2.trans_le hu.2⟩).const_mul _)
  have d3 : ∀ x ∈ Ioo u1 u, HasDerivAt (S.tau (2 * b ^ 4)) (S.ga x (S.V x (2 * b ^ 4))) x :=
    fun x hx => S.tau_deriv w.hR hR0 (w.one_le_u1.trans_lt hx.1)
  have g0 : ∀ x ∈ Ioo u1 u, 0 ≤ S.ga x (S.V x (2 * b ^ 4)) := fun x hx =>
    (S.ga_pos (w.one_le_u1.trans hx.1.le) (S.lt_V w.hR (w.one_le_u1.trans hx.1.le) hR0)).le
  have g1 : ∀ x ∈ Ioo u1 u, 0 ≤ h * S.ga x (S.V x (2 * b ^ 4)) + 40 / 9 * K' x := by
    intro x hx
    have h1 := g0 x hx
    have h2 := w.Kb x ⟨hx.1, hx.2.trans_le hu.2⟩
    have h3 : 0 ≤ 9 / 20 * (S.be x (S.V x (2 * b ^ 4)) - c) ^ 2 *
      S.ga x (S.V x (2 * b ^ 4)) := by positivity
    have h4 : 0 ≤ h * S.ga x (S.V x (2 * b ^ 4)) := by positivity
    linarith
  have g2 : ∀ x ∈ Ioo u1 u, (2 * b ^ 4 * (-S.nu x (S.V x (2 * b ^ 4)) / (2 * b ^ 4) *
      (S.th x (S.V x (2 * b ^ 4)) - S.ze x (S.V x (2 * b ^ 4))))) ^ 2 ≤
      (h * S.ga x (S.V x (2 * b ^ 4)) + 40 / 9 * K' x) * S.ga x (S.V x (2 * b ^ 4)) := by
    intro x hx
    have hx1 := w.one_le_u1.trans hx.1.le
    have hx2 : x ∈ Ioo u1 u2 := ⟨hx.1, hx.2.trans_le hu.2⟩
    have hv := S.lt_V w.hR hx1 hR0
    have hal := w.s1.al_le x (w.mem ⟨hx2.1.le, hx2.2.le⟩)
    rw [hh]
    exact NR_alg hR0 (A := S.al x (S.V x (2 * b ^ 4)) - c)
      (B := S.be x (S.V x (2 * b ^ 4)) - c) (by unfold Sol.al Sol.be; ring)
      (by linarith [S.nu_neg x (S.V x (2 * b ^ 4)) hx1 hv.le]) (S.neg_nu_le_ga hx1 hv)
      (sq_le_sq' (abs_le.1 hal).1 (abs_le.1 hal).2) (w.Kb x hx2)
  have key := cs_deriv hu.1 c1 c2 ((S.contOn_tau w.hR hR0).mono hsub) d1 d2 d3 g1 g0 g2
  have h5 := NR_arith w.hb (sub_nonneg.2 (w.tau1 hu)) (w.tau2 hu) (w.K_nonneg hu) (w.K_le hu)
  rw [← hh] at h5
  rw [w.K1] at key
  linarith

/-- The function `H(ρ) = E ρ - 66/√ρ`. -/
lemma H_deriv (E : ℝ) {ρ : ℝ} (hρ : 0 < ρ) :
    HasDerivAt (fun ρ : ℝ => E * ρ - 66 * (√ρ)⁻¹) (E + 33 / (ρ * √ρ)) ρ := by
  have hs : 0 < √ρ := Real.sqrt_pos.2 hρ
  have h1 := (Real.hasDerivAt_sqrt hρ.ne').fun_inv hs.ne'
  refine (((hasDerivAt_id' ρ).const_mul E).sub (h1.const_mul 66)).congr_deriv ?_
  have h2 : √ρ ^ 2 = ρ := Real.sq_sqrt hρ.le
  rw [h2]
  field_simp
  ring

/-- Comparison of the radii `R` and `b²` on one cone: `N`. -/
lemma N2_NR (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) :
    |2 * b ^ 4 * (S.phi u (S.V u (2 * b ^ 4)) - c) -
      b ^ 2 * (S.phi u (S.V u (b ^ 2)) - c)| ≤ 10 ^ 6 / b := by
  have hb0 := w.b0
  have hu1 := w.one_le hu
  have hb2 : 0 < b ^ 2 := by positivity
  have hv := S.lt_V w.hR hu1 hb2
  have hrv := S.r_V w.hR hu1 hb2.le
  have hrw := S.r_V w.hR hu1 w.R0.le
  have h1 := N_cone S c (H := fun ρ => 4 * 10 ^ 5 / b ^ 5 * ρ - 66 * (√ρ)⁻¹)
    (H' := fun ρ => 4 * 10 ^ 5 / b ^ 5 + 33 / (ρ * √ρ)) (fun ρ hρ => H_deriv _ hρ)
    hu1 hv (S.V_mono w.hR hu1 hb2.le w.b2R) (fun y hy => by
      obtain ⟨h2, h3, h4⟩ := w.cone_mem hu hv w.R0.le hy
      rw [hrv] at h3
      have h5 := w.b2.trans h3
      exact w.s2.al_le u (w.mem hu) y h2 h5 h4
        (w.s2.cross u0 ⟨le_rfl, (w.mem hu).1.trans (w.mem hu).2⟩ u (w.mem hu) (w.tau0 hu)
          y h2 h5))
  rw [hrv, hrw] at h1
  refine h1.trans ?_
  have h6 : √(b ^ 2) = b := Real.sqrt_sq hb0.le
  rw [h6]
  have h7 : 0 ≤ (√(2 * b ^ 4))⁻¹ := by positivity
  have h8 : 0 ≤ 4 * 10 ^ 5 / b ^ 5 * b ^ 2 := by positivity
  have h9 : 4 * 10 ^ 5 / b ^ 5 * (2 * b ^ 4) = 8 * 10 ^ 5 / b := by field_simp; norm_num
  have h10 : (10 ^ 6 : ℝ) / b = 8 * 10 ^ 5 / b + 66 * b⁻¹ + 199934 * b⁻¹ := by
    field_simp; norm_num
  have h11 : 0 < b⁻¹ := inv_pos.2 hb0
  rw [h9, h10]
  linarith

/-- Comparison of the radii `R` and `b²` on one cone: `α`. -/
lemma al_b2 (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) :
    b ^ 2 * |S.al u (S.V u (b ^ 2)) - c| ≤ 34 / b := by
  have hb0 := w.b0
  have hu1 := w.one_le hu
  have hb2 : 0 < b ^ 2 := by positivity
  have hv := S.lt_V w.hR hu1 hb2
  have hrv := S.r_V w.hR hu1 hb2.le
  have h5 : 10 ^ 4 ≤ S.r u (S.V u (b ^ 2)) := by rw [hrv]; exact w.b2
  have h1 := w.s2.al_le u (w.mem hu) _ hv h5 (by rw [hrv]; exact w.b2R)
    (w.s2.cross u0 ⟨le_rfl, (w.mem hu).1.trans (w.mem hu).2⟩ u (w.mem hu) (w.tau0 hu) _ hv h5)
  rw [hrv, Real.sqrt_sq hb0.le] at h1
  have h2 := mul_le_mul_of_nonneg_left h1 hb2.le
  refine h2.trans ?_
  have h3 : b ^ 2 * (4 * 10 ^ 5 / b ^ 5 + 33 / (b ^ 2 * b)) = 4 * 10 ^ 5 / b ^ 3 + 33 / b := by
    field_simp
  have h4 : 4 * 10 ^ 5 / b ^ 3 ≤ 1 / b := by
    rw [div_le_div_iff₀ (by positivity) hb0]
    have h6 : b ≤ b ^ 2 := le_self_pow₀ w.b1 (by norm_num)
    have h7 : 4 * 10 ^ 5 ≤ b ^ 2 := by
      linarith [w.hb, show (4 * 10 ^ 5 : ℝ) ≤ 10 ^ 13 by norm_num]
    calc 4 * 10 ^ 5 * b ≤ b ^ 2 * b := mul_le_mul_of_nonneg_right h7 hb0.le
      _ = 1 * b ^ 3 := by ring
  have h8 : (34 : ℝ) / b = 1 / b + 33 / b := by ring
  rw [h3, h8]
  linarith

/-- Comparison of the radii `R` and `b²` on one cone: `β`. -/
lemma be_b2 (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) :
    b ^ 2 * |S.be u (S.V u (b ^ 2)) - c| ≤
      1001 / 1000 * (b ^ 2 * |S.be u (S.V u (2 * b ^ 4)) - c|) + 1 / b := by
  have hb0 := w.b0
  have hu1 := w.one_le hu
  have hb2 : 0 < b ^ 2 := by positivity
  have hv := S.lt_V w.hR hu1 hb2
  have hrv := S.r_V w.hR hu1 hb2.le
  have h5 : 10 ^ 4 ≤ S.r u (S.V u (b ^ 2)) := by rw [hrv]; exact w.b2
  have h1 := be_cone S c (P := 601) (by norm_num) hu1 hv (S.V_mono w.hR hu1 hb2.le w.b2R) h5
    (fun y hy => by
      obtain ⟨h2, h3, h4⟩ := w.cone_mem hu hv w.R0.le hy
      exact w.q_le hu h2 (h5.trans h3) h4)
    (fun y hy => by
      obtain ⟨h2, h3, h4⟩ := w.cone_mem hu hv w.R0.le hy
      exact w.N601 hu h2 (h5.trans h3) h4)
  rw [hrv] at h1
  have h2 := mul_le_mul_of_nonneg_left h1 hb2.le
  refine h2.trans ?_
  obtain ⟨B, hB⟩ : ∃ B, B = |S.be u (S.V u (2 * b ^ 4)) - c| := ⟨_, rfl⟩
  rw [← hB]
  have hB0 : 0 ≤ B := by rw [hB]; exact abs_nonneg _
  have h3 : b ^ 2 * (B * (1 + 9 / b ^ 2) + 5 * 601 / (b ^ 2) ^ 2) =
      b ^ 2 * B + 9 * B + 3005 / b ^ 2 := by field_simp; norm_num
  rw [h3]
  have h4 : 9 * B ≤ 1 / 1000 * (b ^ 2 * B) := by
    have : 9 ≤ 1 / 1000 * b ^ 2 := by linarith [w.b2]
    calc 9 * B ≤ 1 / 1000 * b ^ 2 * B := mul_le_mul_of_nonneg_right this hB0
      _ = _ := by ring
  have h6 : 3005 / b ^ 2 ≤ 1 / b := by
    rw [div_le_div_iff₀ hb2 hb0]
    have : 3005 ≤ b := by linarith [w.hb, show (3005 : ℝ) ≤ 10 ^ 13 by norm_num]
    calc 3005 * b ≤ b * b := mul_le_mul_of_nonneg_right this hb0.le
      _ = 1 * b ^ 2 := by ring
  linarith

/-- Bound for the potential at `r = b²`. -/
lemma Psi_b2 (w : Ctx S b c u0 um u1 u2 K K') {g : ℝ} (hg0 : 0 < g) (hG : S.Gap g)
    (hbg : 1 ≤ g * b) (hu : u ∈ Icc u1 u2) : S.Psi u (S.V u (b ^ 2)) ^ 2 ≤ 3 * b ^ 7 := by
  have hb0 := w.b0
  have hu1 := w.one_le hu
  have hb2 : 0 < b ^ 2 := by positivity
  have hv := S.lt_V w.hR hu1 hb2
  have h1 := S.Psi_sq_le hg0 hG hu1 hv.le
  rw [S.r_V w.hR hu1 hb2.le] at h1
  have hm : S.m u (S.V u (b ^ 2)) ≤ 4 :=
    (S.m_mono_v hu1 hv.le (S.V_mono w.hR hu1 hb2.le w.b2R)).trans (w.s1.m_le u (w.mem hu))
  have hm0 := S.m_nonneg hu1 hv.le
  have h2 : 2 / g ≤ 2 * b := by
    rw [div_le_iff₀ hg0]
    linarith
  have h3 : 2 / g * S.m u (S.V u (b ^ 2)) ≤ 2 * b * 4 := mul_le_mul h2 hm hm0 (by positivity)
  have h4 : 0 < b ^ 7 := by positivity
  calc S.Psi u (S.V u (b ^ 2)) ^ 2
      ≤ 2 / g * S.m u (S.V u (b ^ 2)) * ((b ^ 2) ^ 3 / 3) := h1
    _ ≤ 2 * b * 4 * ((b ^ 2) ^ 3 / 3) := mul_le_mul_of_nonneg_right h3 (by positivity)
    _ = 8 / 3 * b ^ 7 := by ring
    _ ≤ 3 * b ^ 7 := by linarith

/-- The pointwise inequality in `NR_start`. -/
lemma start_alg {b e σ p G A B Br k f t z : ℝ} (hb : 0 < b) (hσ : |σ| = 1) (he0 : 0 < e)
    (hG : 0 < G) (hp1 : 998 / 1000 * G ≤ p) (hp2 : p ≤ G) (htz : t + z = A + B - 2 * f)
    (hA : b ^ 2 * |A| ≤ 34 / b) (hB : b ^ 2 * |B| ≤ 1001 / 1000 * (b ^ 2 * |Br|) + 1 / b)
    (hN : 9 / 10 * e ≤ σ * (b ^ 2 * f)) (hk : 9 / 20 * Br ^ 2 * G ≤ k)
    (hbe : 36 / b ≤ e / 100) :
    σ * (p * b ^ 2 * (t + z)) + 17 / 10 * e * G - 6 / 5 * b ^ 5 * k ≤ 0 := by
  have hb2 : 0 < b ^ 2 := by positivity
  have h1 : b ^ 2 * |Br| ≤ 1 / 2 * (1 / b + b ^ 5 * Br ^ 2) := by
    have h : 0 ≤ 1 / b * (1 - b ^ 3 * |Br|) ^ 2 := by positivity
    have h' : 1 / b * (1 - b ^ 3 * |Br|) ^ 2 = 1 / b + b ^ 5 * Br ^ 2 - 2 * (b ^ 2 * |Br|) := by
      rw [← sq_abs Br]
      field_simp
      ring
    linarith
  have h2 : ∀ x : ℝ, σ * (b ^ 2 * x) ≤ b ^ 2 * |x| := by
    intro x
    calc σ * (b ^ 2 * x) ≤ |σ * (b ^ 2 * x)| := le_abs_self _
      _ = b ^ 2 * |x| := by rw [abs_mul, hσ, one_mul, abs_mul, abs_of_pos hb2]
  have h2A := h2 A
  have h2B := h2 B
  have h4 : 0 ≤ b ^ 5 * Br ^ 2 := by positivity
  have h5 : 0 < 1 / b := by positivity
  have hX : σ * (b ^ 2 * (t + z)) ≤ -(179 / 100 * e) + 51 / 100 * (b ^ 5 * Br ^ 2) := by
    have h6 : σ * (b ^ 2 * (t + z)) =
        σ * (b ^ 2 * A) + σ * (b ^ 2 * B) - 2 * (σ * (b ^ 2 * f)) := by rw [htz]; ring
    rw [h6]
    have e1 : 36 / b = 36 * (1 / b) := by ring
    have e2 : 34 / b = 34 * (1 / b) := by ring
    rw [e1] at hbe
    rw [e2] at hA
    linarith
  have hp0 : 0 < p := by linarith
  have h6 : p * (σ * (b ^ 2 * (t + z))) ≤
      p * (-(179 / 100 * e) + 51 / 100 * (b ^ 5 * Br ^ 2)) := mul_le_mul_of_nonneg_left hX hp0.le
  have h7 : 998 / 1000 * G * (179 / 100 * e) ≤ p * (179 / 100 * e) :=
    mul_le_mul_of_nonneg_right hp1 (by positivity)
  have h8 : p * (51 / 100 * (b ^ 5 * Br ^ 2)) ≤ G * (51 / 100 * (b ^ 5 * Br ^ 2)) :=
    mul_le_mul_of_nonneg_right hp2 (by positivity)
  have h9 : b ^ 5 * (9 / 20 * Br ^ 2 * G) ≤ b ^ 5 * k := mul_le_mul_of_nonneg_left hk (by positivity)
  have h10 : 0 ≤ b ^ 5 * Br ^ 2 * G := by positivity
  have h11 : 0 < e * G := by positivity
  linarith

/-- The potential argument in (3a), integrated over the window. -/
lemma start_int (w : Ctx S b c u0 um u1 u2 K K') {e : ℝ} (he0 : 0 < e) (hbe : 36 / b ≤ e / 100)
    {σ : ℝ} (hσ : |σ| = 1)
    (hN2 : ∀ x ∈ Icc u1 u2, 9 / 10 * e ≤ σ * (b ^ 2 * (S.phi x (S.V x (b ^ 2)) - c))) :
    σ * S.Psi u2 (S.V u2 (b ^ 2)) + 17 / 10 * e * S.tau (2 * b ^ 4) u2 - 6 / 5 * b ^ 5 * K u2 ≤
      σ * S.Psi u1 (S.V u1 (b ^ 2)) + 17 / 10 * e * S.tau (2 * b ^ 4) u1 -
        6 / 5 * b ^ 5 * K u1 := by
  have hb0 := w.b0
  have hR0 := w.R0
  have hb2 : 0 < b ^ 2 := by positivity
  have hsub : Icc u1 u2 ⊆ Ici 1 := fun x hx => w.one_le_u1.trans hx.1
  have c1 : ContinuousOn (fun x => S.Psi x (S.V x (b ^ 2))) (Icc u1 u2) :=
    (S.contOn_comp_V w.hR hb2 (S.cont_Psi.mono Qo_subset_Q)).mono hsub
  have c2 : ContinuousOn (S.tau (2 * b ^ 4)) (Icc u1 u2) := (S.contOn_tau w.hR hR0).mono hsub
  have d1 : ∀ x ∈ Ioo u1 u2, HasDerivAt (fun x => S.Psi x (S.V x (b ^ 2)))
      (-S.nu x (S.V x (b ^ 2)) * b ^ 2 *
        (S.th x (S.V x (b ^ 2)) + S.ze x (S.V x (b ^ 2)))) x :=
    fun x hx => S.Psi_V_deriv w.hR hb2 (w.one_le_u1.trans_lt hx.1)
  have d2 : ∀ x ∈ Ioo u1 u2, HasDerivAt (S.tau (2 * b ^ 4)) (S.ga x (S.V x (2 * b ^ 4))) x :=
    fun x hx => S.tau_deriv w.hR hR0 (w.one_le_u1.trans_lt hx.1)
  have h : ∀ x ∈ Ioo u1 u2, σ * (-S.nu x (S.V x (b ^ 2)) * b ^ 2 *
      (S.th x (S.V x (b ^ 2)) + S.ze x (S.V x (b ^ 2)))) +
      17 / 10 * e * S.ga x (S.V x (2 * b ^ 4)) - 6 / 5 * b ^ 5 * K' x ≤ 0 := by
    intro x hx
    have hx' : x ∈ Icc u1 u2 := ⟨hx.1.le, hx.2.le⟩
    have hx1 := w.one_le hx'
    have hv := S.lt_V w.hR hx1 hb2
    have hrv := S.r_V w.hR hx1 hb2.le
    have hsp := w.s2.speed x (w.mem hx') _ hv (by rw [hrv]; exact w.b2)
      (by rw [hrv]; exact w.b2R)
    exact start_alg (A := S.al x (S.V x (b ^ 2)) - c) (B := S.be x (S.V x (b ^ 2)) - c)
      (Br := S.be x (S.V x (2 * b ^ 4)) - c) (f := S.phi x (S.V x (b ^ 2)) - c) hb0 hσ he0
      (S.ga_pos hx1 (S.lt_V w.hR hx1 hR0)) hsp.1 hsp.2 (by unfold Sol.al Sol.be; ring)
      (w.al_b2 hx') (w.be_b2 hx') (hN2 x hx') (w.Kb x hx) hbe
  generalize 17 / 10 * e = k1 at *
  generalize 6 / 5 * b ^ 5 = k2 at *
  exact le_of_deriv_nonpos (a := u1) (b := u2)
    (F := fun x => σ * S.Psi x (S.V x (b ^ 2)) + k1 * S.tau (2 * b ^ 4) x - k2 * K x)
    (F' := fun x => σ * (-S.nu x (S.V x (b ^ 2)) * b ^ 2 *
      (S.th x (S.V x (b ^ 2)) + S.ze x (S.V x (b ^ 2)))) +
      k1 * S.ga x (S.V x (2 * b ^ 4)) - k2 * K' x)
    w.h12.le
    (((continuousOn_const.mul c1).add (continuousOn_const.mul c2)).sub
      (continuousOn_const.mul w.Kc))
    (fun x hx => (((d1 x hx).const_mul σ).add ((d2 x hx).const_mul k1)).sub
      ((w.Kd x hx).const_mul k2)) h

/-- The final arithmetic in (3a). -/
lemma start_arith {b e σ X1 X2 T1 T2 k : ℝ} (hb : 1 ≤ b) (he0 : 0 < e) (he1 : e ≤ 1)
    (hbe : 10 ^ 13 ≤ e ^ 2 * b) (hσ : |σ| = 1) (hX1 : X1 ^ 2 ≤ 3 * b ^ 7)
    (hX2 : X2 ^ 2 ≤ 3 * b ^ 7) (hk : k ≤ 69 / b ^ 5) (hT : T2 - T1 = 15 * b ^ 4)
    (h : σ * X2 + 17 / 10 * e * T2 - 6 / 5 * b ^ 5 * k ≤
      σ * X1 + 17 / 10 * e * T1 - 6 / 5 * b ^ 5 * 0) : False := by
  have hb0 : 0 < b := by linarith
  have e13 : (10 ^ 13 : ℝ) = 10000000000000 := by norm_num
  rw [e13] at hbe
  have heb : 10000000000000 ≤ e * b := by
    refine hbe.trans (mul_le_mul_of_nonneg_right ?_ hb0.le)
    exact pow_le_of_le_one he0.le he1 (by norm_num)
  have hK3 : b ^ 5 * k ≤ 69 := by
    rw [le_div_iff₀ (by positivity)] at hk
    linarith
  have hb4 : b ≤ b ^ 4 := le_self_pow₀ hb (by norm_num)
  have heb4 : 10000000000000 ≤ e * b ^ 4 := heb.trans (mul_le_mul_of_nonneg_left hb4 he0.le)
  have h1 : 17 / 10 * e * (T2 - T1) = 51 / 2 * (e * b ^ 4) := by rw [hT]; ring
  have h2 : σ * (X2 - X1) ≤ -(25 * (e * b ^ 4)) := by linarith
  have h3 : (25 * (e * b ^ 4)) ^ 2 ≤ (X2 - X1) ^ 2 := by
    have h4 : 25 * (e * b ^ 4) ≤ |X2 - X1| := by
      calc 25 * (e * b ^ 4) ≤ -(σ * (X2 - X1)) := by linarith
        _ ≤ |σ * (X2 - X1)| := neg_le_abs _
        _ = |X2 - X1| := by rw [abs_mul, hσ, one_mul]
    rw [← sq_abs (X2 - X1)]
    exact pow_le_pow_left₀ (by positivity) h4 2
  have h5 : (X2 - X1) ^ 2 ≤ 12 * b ^ 7 := by linarith [sq_nonneg (X2 + X1)]
  have h6 : (25 * (e * b ^ 4)) ^ 2 = 625 * ((e ^ 2 * b) * b ^ 7) := by ring
  have h7 : 0 < b ^ 7 := by positivity
  have h8 : 10000000000000 * b ^ 7 ≤ (e ^ 2 * b) * b ^ 7 :=
    mul_le_mul_of_nonneg_right hbe h7.le
  linarith

/-- (3a), with a sign `σ`. -/
lemma NR_start (w : Ctx S b c u0 um u1 u2 K K') {g e : ℝ} (hg0 : 0 < g) (hG : S.Gap g)
    (he0 : 0 < e) (he1 : e ≤ 1) (hbe : 10 ^ 13 ≤ e ^ 2 * b) (hbg : 1 ≤ g * b)
    {σ : ℝ} (hσ : σ = 1 ∨ σ = -1) :
    σ * (2 * b ^ 4 * (S.phi u1 (S.V u1 (2 * b ^ 4)) - c)) < e := by
  by_contra hcon
  push Not at hcon
  have hb0 := w.b0
  have hσ1 : |σ| = 1 := by rcases hσ with h | h <;> rw [h] <;> simp
  have e13 : (10 ^ 13 : ℝ) = 10000000000000 := by norm_num
  have e6 : (10 ^ 6 : ℝ) = 1000000 := by norm_num
  have heb : 10 ^ 13 ≤ e * b := by
    refine hbe.trans (mul_le_mul_of_nonneg_right ?_ hb0.le)
    exact pow_le_of_le_one he0.le he1 (by norm_num)
  have n1 : 5000 / b ≤ (e / 20) ^ 2 := by
    rw [div_le_iff₀ hb0]
    linarith
  have n2 : 10 ^ 6 / b ≤ e / 20 := by
    rw [div_le_iff₀ hb0]
    linarith
  have n3 : 36 / b ≤ e / 100 := by
    rw [div_le_iff₀ hb0]
    linarith
  -- `N` at `r = b²` stays away from zero
  have hN2 : ∀ x ∈ Icc u1 u2, 9 / 10 * e ≤ σ * (b ^ 2 * (S.phi x (S.V x (b ^ 2)) - c)) := by
    intro x hx
    obtain ⟨h3, h4⟩ := abs_le.1 (abs_le_of_sq_le_sq ((w.NR_osc hx).trans n1) (by positivity))
    obtain ⟨h5, h6⟩ := abs_le.1 ((w.N2_NR hx).trans n2)
    rcases hσ with h | h <;> rw [h] at hcon ⊢ <;> linarith
  have key := w.start_int he0 n3 hσ1 hN2
  rw [w.K1] at key
  exact start_arith w.b1 he0 he1 hbe hσ1 (w.Psi_b2 hg0 hG hbg (left_mem_Icc.2 w.h12.le))
    (w.Psi_b2 hg0 hG hbg (right_mem_Icc.2 w.h12.le)) w.K2 w.t2 key

lemma NR_le (w : Ctx S b c u0 um u1 u2 K K') {g e : ℝ} (hg0 : 0 < g) (hG : S.Gap g)
    (he0 : 0 < e) (he1 : e ≤ 1) (hbe : 10 ^ 13 ≤ e ^ 2 * b) (hbg : 1 ≤ g * b) :
    ∀ u ∈ Icc u1 u2, |2 * b ^ 4 * (S.phi u (S.V u (2 * b ^ 4)) - c)| ≤ 11 / 10 * e := by
  intro u hu
  have n1 : 5000 / b ≤ (e / 20) ^ 2 := by
    rw [div_le_iff₀ w.b0]
    linarith [show (10 ^ 13 : ℝ) = 10000000000000 by norm_num]
  have h1 := abs_le_of_sq_le_sq ((w.NR_osc hu).trans n1) (by positivity)
  have h2 := w.NR_start hg0 hG he0 he1 hbe hbg (Or.inl rfl)
  have h3 := w.NR_start hg0 hG he0 he1 hbe hbg (Or.inr rfl)
  obtain ⟨h4, h5⟩ := abs_le.1 h1
  rw [abs_le]
  constructor <;> linarith

/-! ### `N` at small radii -/

/-- Exterior time that a ray needs between two radii. -/
lemma ray_time (w : Ctx S b c u0 um u1 u2 K K') {y : ℝ} (hy : u1 ≤ y) (hyu : y ≤ u)
    (hu2 : u ≤ u2) (huv : u < v) (hr : 10 ^ 4 ≤ S.r u v) (hr' : S.r y v ≤ 2 * b ^ 4) :
    998 / 1000 * (S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) y) ≤ S.r y v - S.r u v := by
  have hy1 : 1 ≤ y := w.one_le_u1.trans hy
  have c1 : ContinuousOn (fun x => S.r x v) (Icc y u) :=
    (contOn_u S.cont_r v).mono (fun x hx => ⟨hy1.trans hx.1, hx.2.trans huv.le⟩)
  have c2 : ContinuousOn (S.tau (2 * b ^ 4)) (Icc y u) :=
    (S.contOn_tau w.hR w.R0).mono (fun x hx => hy1.trans hx.1)
  have key := le_of_deriv_nonpos (a := y) (b := u)
    (F := fun x => S.r x v + 998 / 1000 * S.tau (2 * b ^ 4) x)
    (F' := fun x => S.nu x v + 998 / 1000 * S.ga x (S.V x (2 * b ^ 4))) hyu
    (c1.add (continuousOn_const.mul c2))
    (fun x hx => (S.r_u x v (hy1.trans_lt hx.1) (hx.2.trans huv)).add
      ((S.tau_deriv w.hR w.R0 (hy1.trans_lt hx.1)).const_mul _))
    (fun x hx => by
      have hx1 : 1 ≤ x := hy1.trans hx.1.le
      have h1 := S.r_le_u hy1 hx.1.le (hx.2.trans huv).le
      have h2 := S.r_le_u hx1 hx.2.le huv.le
      have h3 := w.s2.speed x (w.mem ⟨hy.trans hx.1.le, hx.2.le.trans hu2⟩) v (hx.2.trans huv)
        (hr.trans h2) (h1.trans hr')
      linarith [h3.1])
  linarith

/-- The function `H(ρ) = E ρ - D/ρ`. -/
lemma H2_deriv (E D : ℝ) {ρ : ℝ} (hρ : 0 < ρ) :
    HasDerivAt (fun ρ : ℝ => E * ρ - D * ρ⁻¹) (E + D / ρ ^ 2) ρ := by
  refine (((hasDerivAt_id' ρ).const_mul E).sub
    ((hasDerivAt_inv hρ.ne').const_mul D)).congr_deriv ?_
  rw [div_eq_mul_inv]
  ring

/-- (A1) for rays that start at `r = R`. -/
lemma al_outer (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2)
    (ht : 5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1) (huv : u < v)
    (hr : 10 ^ 4 ≤ S.r u v) (hr' : S.r u v ≤ 2 * b ^ 4) :
    |S.al u v - c| ≤ 4 * 10 ^ 5 / b ^ 5 + 3005 / S.r u v ^ 2 := by
  have hb0 := w.b0
  have hcr := w.s2.cross u1 (w.mem (left_mem_Icc.2 w.h12.le)) u ⟨hu.1, hu.2.trans w.h2m⟩ ht
    v huv hr
  obtain ⟨y, hy, hyr⟩ := exists_ray S w.one_le_u1 hu.1 huv.le hr' hcr
  have hyI : y ∈ Icc u1 u2 := ⟨hy.1, hy.2.trans hu.2⟩
  have hy1 := w.one_le hyI
  have hal := w.s1.al_le y (w.mem hyI)
  rw [S.V_eq w.hR hy1 (hy.2.trans huv.le) hyr] at hal
  have hm : ∀ x ∈ Icc y u, x ∈ Icc u1 u2 ∧ x < v ∧ 10 ^ 4 ≤ S.r x v ∧ S.r x v ≤ 2 * b ^ 4 := by
    intro x hx
    have hxv := hx.2.trans_lt huv
    refine ⟨⟨hy.1.trans hx.1, hx.2.trans hu.2⟩, hxv,
      hr.trans (S.r_le_u (hy1.trans hx.1) hx.2 huv.le), ?_⟩
    rw [← hyr]
    exact S.r_le_u hy1 hx.1 hxv.le
  have h := al_ray S c (M := 601) (E := 4 * 10 ^ 5 / b ^ 5) (by norm_num) hy1 hy.2 huv hr
    (hal.trans (div_le_div_of_nonneg_right (by norm_num) (by positivity)))
    (by
      rw [hyr]
      have h1 : 4 * 10 ^ 5 / b ^ 5 * (2 * b ^ 4) = 8 * 10 ^ 5 / b := by field_simp; norm_num
      rw [h1, div_le_iff₀ hb0]
      linarith [w.hb, show (10 ^ 13 : ℝ) = 10000000000000 by norm_num,
        show (10 ^ 5 : ℝ) = 100000 by norm_num])
    (fun x hx => w.q_le (hm x hx).1 (hm x hx).2.1 (hm x hx).2.2.1 (hm x hx).2.2.2)
    (fun x hx => w.N601 (hm x hx).1 (hm x hx).2.1 (hm x hx).2.2.1 (hm x hx).2.2.2)
  have h2 : (5 : ℝ) * 601 = 3005 := by norm_num
  rwa [h2] at h

/-- Smallness of the errors: consequences of `10^13 ≤ e² b`. -/
lemma small_e (w : Ctx S b c u0 um u1 u2 K K') {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1)
    (hbe : 10 ^ 13 ≤ e ^ 2 * b) : 10 ^ 13 ≤ e * b ∧ 10 ^ 13 ≤ e * b ^ 2 ∧ 10 ^ 13 ≤ e * b ^ 4 := by
  have h1 : 10 ^ 13 ≤ e * b := by
    refine hbe.trans (mul_le_mul_of_nonneg_right ?_ w.b0.le)
    exact pow_le_of_le_one he0.le he1 (by norm_num)
  exact ⟨h1, h1.trans (mul_le_mul_of_nonneg_left (le_self_pow₀ w.b1 (by norm_num)) he0.le),
    h1.trans (mul_le_mul_of_nonneg_left (le_self_pow₀ w.b1 (by norm_num)) he0.le)⟩

/-- (A2) -/
lemma N_outer (w : Ctx S b c u0 um u1 u2 K K') {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1)
    (hbe : 10 ^ 13 ≤ e ^ 2 * b)
    (hNR : ∀ u ∈ Icc u1 u2, |2 * b ^ 4 * (S.phi u (S.V u (2 * b ^ 4)) - c)| ≤ 11 / 10 * e)
    (hu : u ∈ Icc u1 u2)
    (ht : 5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1) (huv : u < v)
    (hr : b ^ 2 ≤ S.r u v) (hr' : S.r u v ≤ 2 * b ^ 4) :
    |S.r u v * (S.phi u v - c)| ≤ 12 / 10 * e := by
  have hb0 := w.b0
  have hu1 := w.one_le hu
  have hb2 : 0 < b ^ 2 := by positivity
  have hr0 : 0 < S.r u v := hb2.trans_le hr
  obtain ⟨n1, n2, -⟩ := w.small_e he0 he1 hbe
  have h1 := N_cone S c (H := fun ρ => 4 * 10 ^ 5 / b ^ 5 * ρ - 3005 * ρ⁻¹)
    (H' := fun ρ => 4 * 10 ^ 5 / b ^ 5 + 3005 / ρ ^ 2) (fun ρ hρ => H2_deriv _ _ hρ)
    hu1 huv ((S.le_V_iff w.hR hu1 huv.le w.R0.le).2 hr') (fun y hy => by
      obtain ⟨h2, h3, h4⟩ := w.cone_mem hu huv w.R0.le hy
      exact w.al_outer hu ht h2 (w.b2.trans (hr.trans h3)) h4)
  rw [S.r_V w.hR hu1 w.R0.le] at h1
  have h2 := hNR u hu
  have h3 : 4 * 10 ^ 5 / b ^ 5 * (2 * b ^ 4) ≤ e / 20 := by
    have h1 : 4 * 10 ^ 5 / b ^ 5 * (2 * b ^ 4) = 8 * 10 ^ 5 / b := by field_simp; norm_num
    rw [h1, div_le_iff₀ hb0]
    linarith [show (10 ^ 13 : ℝ) = 10000000000000 by norm_num,
        show (10 ^ 5 : ℝ) = 100000 by norm_num]
  have h4 : 3005 * (S.r u v)⁻¹ ≤ e / 20 := by
    rw [← div_eq_mul_inv, div_le_iff₀ hr0]
    have := mul_le_mul_of_nonneg_left hr he0.le
    linarith [show (10 ^ 13 : ℝ) = 10000000000000 by norm_num]
  have h5 : 0 ≤ 4 * 10 ^ 5 / b ^ 5 * S.r u v := by positivity
  have h6 : 0 ≤ 3005 * (2 * b ^ 4)⁻¹ := by positivity
  obtain ⟨a1, a2⟩ := abs_le.1 h1
  obtain ⟨a3, a4⟩ := abs_le.1 h2
  rw [abs_le]
  constructor <;> linarith

/-- (A3), the estimate for `α` in one step of the iteration. -/
lemma al_inner (w : Ctx S b c u0 um u1 u2 K K') {M T0 : ℝ} (hM : 0 < M)
    (hMb : 3006 / b ^ 2 ≤ M / 5) (hT0 : 5 * b ^ 4 ≤ T0)
    (H : ∀ x ∈ Icc u1 u2, T0 ≤ S.tau (2 * b ^ 4) x - S.tau (2 * b ^ 4) u1 →
      ∀ v, x < v → 10 ^ 4 ≤ S.r x v → S.r x v ≤ 2 * b ^ 4 → |S.r x v * (S.phi x v - c)| ≤ M)
    (hu : u ∈ Icc u1 u2)
    (ht : T0 + 2 * b ^ 2 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1) (huv : u < v)
    (hr : 10 ^ 4 ≤ S.r u v) (hr' : S.r u v ≤ b ^ 2) :
    |S.al u v - c| ≤ 3006 / b ^ 4 + 5 * M / S.r u v ^ 2 := by
  have hb0 := w.b0
  have hb2 : 0 < b ^ 2 := by positivity
  have hcr := w.s2.cross u1 (w.mem (left_mem_Icc.2 w.h12.le)) u ⟨hu.1, hu.2.trans w.h2m⟩
    (by linarith) v huv hr
  obtain ⟨y, hy, hyr⟩ := exists_ray S w.one_le_u1 hu.1 huv.le hr' (w.b2R.trans hcr)
  have hyI : y ∈ Icc u1 u2 := ⟨hy.1, hy.2.trans hu.2⟩
  have hy1 := w.one_le hyI
  have htime := w.ray_time hy.1 hy.2 hu.2 huv hr (by rw [hyr]; exact w.b2R)
  rw [hyr] at htime
  have hr0 : 0 < S.r u v := by linarith [show (0 : ℝ) < 10 ^ 4 by norm_num]
  have hty : T0 ≤ S.tau (2 * b ^ 4) y - S.tau (2 * b ^ 4) u1 := by linarith
  have hal := w.al_outer hyI (hT0.trans hty) (hy.2.trans_lt huv) (by rw [hyr]; exact w.b2)
    (by rw [hyr]; exact w.b2R)
  rw [hyr] at hal
  have hm : ∀ x ∈ Icc y u, x ∈ Icc u1 u2 ∧ x < v ∧ 10 ^ 4 ≤ S.r x v ∧ S.r x v ≤ 2 * b ^ 4 := by
    intro x hx
    have hxv := hx.2.trans_lt huv
    refine ⟨⟨hy.1.trans hx.1, hx.2.trans hu.2⟩, hxv,
      hr.trans (S.r_le_u (hy1.trans hx.1) hx.2 huv.le), ?_⟩
    refine le_trans ?_ w.b2R
    rw [← hyr]
    exact S.r_le_u hy1 hx.1 hxv.le
  refine al_ray S c (M := M) (E := 3006 / b ^ 4) hM hy1 hy.2 huv hr (hal.trans ?_) ?_
    (fun x hx => w.q_le (hm x hx).1 (hm x hx).2.1 (hm x hx).2.2.1 (hm x hx).2.2.2)
    (fun x hx => H x (hm x hx).1 ?_ v (hm x hx).2.1 (hm x hx).2.2.1 (hm x hx).2.2.2)
  · have h1 : 4 * 10 ^ 5 / b ^ 5 ≤ 1 / b ^ 4 := by
      rw [div_le_div_iff₀ (by positivity) (by positivity)]
      have : 4 * 10 ^ 5 ≤ b := by linarith [w.hb, show (4 * 10 ^ 5 : ℝ) ≤ 10 ^ 13 by norm_num]
      calc 4 * 10 ^ 5 * b ^ 4 ≤ b * b ^ 4 := mul_le_mul_of_nonneg_right this (by positivity)
        _ = 1 * b ^ 5 := by ring
    have h2 : 3005 / (b ^ 2) ^ 2 = 3005 / b ^ 4 := by rw [← pow_mul]
    have h3 : 3006 / b ^ 4 = 1 / b ^ 4 + 3005 / b ^ 4 := by ring
    rw [h2, h3]
    linarith
  · rw [hyr]
    have h1 : 3006 / b ^ 4 * b ^ 2 = 3006 / b ^ 2 := by field_simp
    rw [h1]
    exact hMb
  · have := S.tau_le w.hR w.R0 hy1 hx.1
    linarith

/-- (A3), the estimate for `N` in one step of the iteration. -/
lemma N_inner (w : Ctx S b c u0 um u1 u2 K K') {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1)
    (hbe : 10 ^ 13 ≤ e ^ 2 * b)
    (hNR : ∀ u ∈ Icc u1 u2, |2 * b ^ 4 * (S.phi u (S.V u (2 * b ^ 4)) - c)| ≤ 11 / 10 * e)
    {M T0 : ℝ} (hM : 0 < M) (hMb : 3006 / b ^ 2 ≤ M / 5) (hT0 : 5 * b ^ 4 ≤ T0)
    (H : ∀ x ∈ Icc u1 u2, T0 ≤ S.tau (2 * b ^ 4) x - S.tau (2 * b ^ 4) u1 →
      ∀ v, x < v → 10 ^ 4 ≤ S.r x v → S.r x v ≤ 2 * b ^ 4 → |S.r x v * (S.phi x v - c)| ≤ M)
    (hu : u ∈ Icc u1 u2)
    (ht : T0 + 2 * b ^ 2 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1) (huv : u < v)
    (hr : 10 ^ 4 ≤ S.r u v) (hr' : S.r u v ≤ b ^ 2) :
    |S.r u v * (S.phi u v - c)| ≤ 12 / 10 * e + 3006 / b ^ 2 + 5 * M / 10 ^ 4 := by
  have hb0 := w.b0
  have hu1 := w.one_le hu
  have hb2 : 0 < b ^ 2 := by positivity
  have hr0 : 0 < S.r u v := by linarith [show (0 : ℝ) < 10 ^ 4 by norm_num]
  have h1 := N_cone S c (H := fun ρ => 3006 / b ^ 4 * ρ - 5 * M * ρ⁻¹)
    (H' := fun ρ => 3006 / b ^ 4 + 5 * M / ρ ^ 2) (fun ρ hρ => H2_deriv _ _ hρ)
    hu1 huv ((S.le_V_iff w.hR hu1 huv.le hb2.le).2 hr') (fun y hy => by
      obtain ⟨h2, h3, h4⟩ := w.cone_mem hu huv hb2.le hy
      exact w.al_inner hM hMb hT0 H hu ht h2 (hr.trans h3) h4)
  have h2 := w.N_outer he0 he1 hbe hNR hu (by linarith) (S.lt_V w.hR hu1 hb2)
    (S.r_V w.hR hu1 hb2.le).ge (by rw [S.r_V w.hR hu1 hb2.le]; exact w.b2R)
  rw [S.r_V w.hR hu1 hb2.le] at h1 h2
  have h3 : 3006 / b ^ 4 * b ^ 2 = 3006 / b ^ 2 := by field_simp
  have h4 : 5 * M * (S.r u v)⁻¹ ≤ 5 * M / 10 ^ 4 := by
    rw [← div_eq_mul_inv]
    exact div_le_div_of_nonneg_left (by positivity) (by norm_num) hr
  have h5 : 0 ≤ 3006 / b ^ 4 * S.r u v := by positivity
  have h6 : 0 ≤ 5 * M * (b ^ 2)⁻¹ := by positivity
  obtain ⟨a1, a2⟩ := abs_le.1 h1
  obtain ⟨a3, a4⟩ := abs_le.1 h2
  rw [abs_le]
  constructor <;> linarith

/-- (A3), the iteration. -/
lemma N_iter (w : Ctx S b c u0 um u1 u2 K K') {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1)
    (hbe : 10 ^ 13 ≤ e ^ 2 * b)
    (hNR : ∀ u ∈ Icc u1 u2, |2 * b ^ 4 * (S.phi u (S.V u (2 * b ^ 4)) - c)| ≤ 11 / 10 * e)
    (j : ℕ) :
    ∀ u ∈ Icc u1 u2, 5 * b ^ 4 + 2 * b ^ 2 * j ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1 →
      ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
        |S.r u v * (S.phi u v - c)| ≤ 14 / 10 * e + 601 * (1 / 1000) ^ j := by
  have hb0 := w.b0
  have hb2 : 0 < b ^ 2 := by positivity
  obtain ⟨-, n2, -⟩ := w.small_e he0 he1 hbe
  have n3 : 3006 / b ^ 2 ≤ e / 10 := by
    rw [div_le_iff₀ hb2]
    linarith [show (10 ^ 13 : ℝ) = 10000000000000 by norm_num]
  induction j with
  | zero =>
    intro u hu _ v huv hr hr'
    refine (w.N601 hu huv hr hr').trans ?_
    rw [pow_zero]
    linarith
  | succ j ih =>
    intro u hu ht v huv hr hr'
    have hj : (0 : ℝ) ≤ j := Nat.cast_nonneg j
    have hp : (0 : ℝ) < (1 / 1000) ^ j := by positivity
    have hbj : 0 ≤ 2 * b ^ 2 * (j : ℝ) := by positivity
    push_cast at ht
    have hp1 : (1 / 1000 : ℝ) ^ (j + 1) = 1 / 1000 * (1 / 1000) ^ j := by rw [pow_succ]; ring
    rcases le_total (b ^ 2) (S.r u v) with h | h
    · refine (w.N_outer he0 he1 hbe hNR hu (by linarith) huv h hr').trans ?_
      rw [hp1]
      linarith
    · refine (w.N_inner he0 he1 hbe hNR (M := 14 / 10 * e + 601 * (1 / 1000) ^ j)
        (T0 := 5 * b ^ 4 + 2 * b ^ 2 * j) (by positivity) (by linarith) (by linarith) ih hu
        (by linarith) huv hr h).trans ?_
      rw [hp1]
      linarith [show (10 ^ 4 : ℝ) = 10000 by norm_num]

/-- (3b): the result of the iteration. -/
lemma small (w : Ctx S b c u0 um u1 u2 K K') {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1)
    (hbe : 10 ^ 13 ≤ e ^ 2 * b)
    (hNR : ∀ u ∈ Icc u1 u2, |2 * b ^ 4 * (S.phi u (S.V u (2 * b ^ 4)) - c)| ≤ 11 / 10 * e)
    {J : ℕ} (hJ : 601 * (1 / 1000) ^ J ≤ e / 10) (hJb : 2 * ((J : ℝ) + 1) ≤ b ^ 2)
    (hu : u ∈ Icc u1 u2)
    (ht : 6 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1) :
    ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      |S.r u v * (S.phi u v - c)| ≤ 3 / 2 * e ∧
        |S.th u v| ≤ 3006 / b ^ 4 + 8 / 5 * e / S.r u v := by
  intro v huv hr hr'
  have hb0 := w.b0
  have hb2 : 0 < b ^ 2 := by positivity
  have hr0 : 0 < S.r u v := by linarith [show (0 : ℝ) < 10 ^ 4 by norm_num]
  obtain ⟨n1, n2, -⟩ := w.small_e he0 he1 hbe
  have hJ0 : (0 : ℝ) ≤ J := Nat.cast_nonneg J
  have hT : 5 * b ^ 4 + 2 * b ^ 2 * J + 2 * b ^ 2 ≤ 6 * b ^ 4 := by
    have h1 : 2 * ((J : ℝ) + 1) * b ^ 2 ≤ b ^ 2 * b ^ 2 := mul_le_mul_of_nonneg_right hJb hb2.le
    have h2 : b ^ 2 * b ^ 2 = b ^ 4 := by ring
    linarith
  have hTJ : 0 ≤ 2 * b ^ 2 * (J : ℝ) := by positivity
  have hN : ∀ x ∈ Icc u1 u2, 5 * b ^ 4 + 2 * b ^ 2 * J ≤
      S.tau (2 * b ^ 4) x - S.tau (2 * b ^ 4) u1 →
      ∀ v, x < v → 10 ^ 4 ≤ S.r x v → S.r x v ≤ 2 * b ^ 4 →
        |S.r x v * (S.phi x v - c)| ≤ 3 / 2 * e :=
    fun x hx htx v hxv h1 h2 =>
      (w.N_iter he0 he1 hbe hNR J x hx htx v hxv h1 h2).trans (by linarith)
  have hN1 := hN u hu (by linarith) v huv hr hr'
  refine ⟨hN1, ?_⟩
  have hph := abs_le_of_N hr0 hN1
  rw [← div_eq_mul_inv] at hph
  have hth : |S.th u v| ≤ |S.al u v - c| + |S.phi u v - c| := by
    have h1 : S.th u v = (S.al u v - c) - (S.phi u v - c) := by unfold Sol.al; ring
    rw [h1]
    exact abs_sub _ _
  have e13 : (10 ^ 13 : ℝ) = 10000000000000 := by norm_num
  have e4 : (10 ^ 4 : ℝ) = 10000 := by norm_num
  have e5 : (10 ^ 5 : ℝ) = 100000 := by norm_num
  have h8 : 8 / 5 * e / S.r u v = 3 / 2 * e / S.r u v + 1 / 10 * e / S.r u v := by ring
  rw [h8]
  rcases le_total (b ^ 2) (S.r u v) with h | h
  · have h1 := w.al_outer hu (by linarith) huv hr hr'
    have h2 : 4 * 10 ^ 5 / b ^ 5 ≤ 3006 / b ^ 4 := by
      rw [div_le_div_iff₀ (by positivity) (by positivity)]
      have : 4 * 10 ^ 5 ≤ 3006 * b := by linarith [w.hb]
      calc 4 * 10 ^ 5 * b ^ 4 ≤ 3006 * b * b ^ 4 :=
            mul_le_mul_of_nonneg_right this (by positivity)
        _ = 3006 * b ^ 5 := by ring
    have h3 : 3005 / S.r u v ^ 2 ≤ 1 / 10 * e / S.r u v := by
      rw [div_le_div_iff₀ (by positivity) hr0]
      have h4 := mul_le_mul_of_nonneg_left h he0.le
      have h5 : 3005 ≤ 1 / 10 * e * S.r u v := by linarith
      calc 3005 * S.r u v ≤ 1 / 10 * e * S.r u v * S.r u v :=
            mul_le_mul_of_nonneg_right h5 hr0.le
        _ = 1 / 10 * e * S.r u v ^ 2 := by ring
    linarith
  · have h1 := w.al_inner (M := 3 / 2 * e) (T0 := 5 * b ^ 4 + 2 * b ^ 2 * J) (by positivity)
      (by
        rw [div_le_iff₀ hb2]
        linarith)
      (by linarith) hN hu (by linarith) huv hr h
    have h3 : 5 * (3 / 2 * e) / S.r u v ^ 2 ≤ 1 / 10 * e / S.r u v := by
      rw [div_le_div_iff₀ (by positivity) hr0]
      have h5 : 5 * (3 / 2) ≤ 1 / 10 * S.r u v := by linarith
      have h6 : 0 ≤ e * S.r u v := by positivity
      calc 5 * (3 / 2 * e) * S.r u v = 5 * (3 / 2) * (e * S.r u v) := by ring
        _ ≤ 1 / 10 * S.r u v * (e * S.r u v) := mul_le_mul_of_nonneg_right h5 h6
        _ = 1 / 10 * e * S.r u v ^ 2 := by ring
    linarith

/-! ### The contradiction with `window`

In the following lemmas the radius `ρ = 10^4` is kept as a variable. -/

/-- The pointwise inequality in `mass_diff`. -/
lemma mass_alg {h k f l t i : ℝ} (hf1 : f ≤ 1) (hl : 0 ≤ l) (ht : |t| ≤ h + k * i) :
    1 / 2 * f * l * t ^ 2 ≤ (h ^ 2 + k ^ 2 * i ^ 2) * l := by
  have h1 : t ^ 2 ≤ (h + k * i) ^ 2 := by
    rw [← sq_abs t]
    exact pow_le_pow_left₀ (abs_nonneg _) ht 2
  have h2 : (h + k * i) ^ 2 ≤ 2 * (h ^ 2 + k ^ 2 * i ^ 2) := by linarith [sq_nonneg (h - k * i)]
  have h3 : f * t ^ 2 ≤ 1 * t ^ 2 := mul_le_mul_of_nonneg_right hf1 (sq_nonneg _)
  have h4 : f * t ^ 2 * l ≤ 2 * (h ^ 2 + k ^ 2 * i ^ 2) * l :=
    mul_le_mul_of_nonneg_right (by linarith) hl
  linarith

/-- The mass between two radii, if `|θ| ≤ h + k/r` there. -/
lemma mass_diff (S : Sol) {u v v' h k : ℝ} (hu : 1 ≤ u) (huv : u < v) (hvv : v ≤ v')
    (hs : ∀ y ∈ Icc v v', |S.th u y| ≤ h + k / S.r u y) :
    S.m u v' - S.m u v ≤ h ^ 2 * S.r u v' + k ^ 2 * (S.r u v)⁻¹ := by
  have dF : ∀ y, v ≤ y → HasDerivAt
      (fun y => h ^ 2 * S.r u y - k ^ 2 * (S.r u y)⁻¹ - S.m u y)
      ((h ^ 2 + k ^ 2 * (S.r u y)⁻¹ ^ 2) * S.lam u y -
        1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2) y := by
    intro y hy
    have hy' := huv.trans_le hy
    have dm : HasDerivAt (fun y => S.m u y) (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2) y :=
      S.m_v u y hu hy'
    have d1 := (S.r_v u y hu hy').const_mul (h ^ 2)
    have d2 := (inv_r_v S hu hy').const_mul (k ^ 2)
    refine ((d1.sub d2).sub dm).congr_deriv ?_
    ring
  have hpos : ∀ y ∈ Ioo v v', 0 ≤ (h ^ 2 + k ^ 2 * (S.r u y)⁻¹ ^ 2) * S.lam u y -
      1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2 := by
    intro y hy
    have a1 : u < y := huv.trans hy.1
    have a4 := hs y ⟨hy.1.le, hy.2.le⟩
    rw [div_eq_mul_inv] at a4
    exact sub_nonneg.2 (mass_alg (S.f_le_one hu a1) (S.lam_pos u y hu a1.le).le a4)
  have key := le_of_deriv_nonneg hvv
    (fun y hy => (dF y hy.1).continuousAt.continuousWithinAt) (fun y hy => dF y hy.1.le) hpos
  have h1 : 0 ≤ h ^ 2 * S.r u v := mul_nonneg (sq_nonneg _) (S.r_pos hu huv).le
  have h2 : 0 ≤ k ^ 2 * (S.r u v')⁻¹ :=
    mul_nonneg (sq_nonneg _) (inv_nonneg.2 (S.r_pos hu (huv.trans_le hvv)).le)
  linarith

/-- `(R/2) p² ≤ 1/16` if `|R p| ≤ 3/2`, for `R` large. -/
lemma ledger_arith {a p e : ℝ} (ha : 10000000000000 ≤ a) (he0 : 0 < e) (he1 : e ≤ 1)
    (h : |2 * a * p| ≤ 3 / 2 * e) : 2 * a / 2 * p ^ 2 ≤ 1 / 16 := by
  have hee : e ^ 2 ≤ 1 := pow_le_one₀ he0.le he1
  have h5 : (2 * a * p) ^ 2 ≤ (3 / 2 * e) ^ 2 := sq_le_sq' (abs_le.1 h).1 (abs_le.1 h).2
  have h8 : 0 ≤ a * p ^ 2 := by positivity
  have h9 : 36 * (a * p ^ 2) ≤ 4 * a * (a * p ^ 2) :=
    mul_le_mul_of_nonneg_right (by linarith) h8
  have h7 : 4 * a * (a * p ^ 2) = (2 * a * p) ^ 2 := by ring
  have h6 : (3 / 2 * e) ^ 2 = 9 / 4 * e ^ 2 := by ring
  linarith

lemma mass_ge (w : Ctx S b c u0 um u1 u2 K K') {e ρ : ℝ} (hρ : ρ = 10 ^ 4) (he0 : 0 < e)
    (he1 : e ≤ 1) (hu : u ∈ Icc u1 u2)
    (hs : ∀ v, u < v → ρ ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      |S.r u v * (S.phi u v - c)| ≤ 3 / 2 * e ∧
        |S.th u v| ≤ 3006 / b ^ 4 + 8 / 5 * e / S.r u v)
    (hG : 1 / 2 < S.Gled (2 * b ^ 4) c u) :
    1 / 4 ≤ S.m u (S.V u ρ) := by
  have hb0 := w.b0
  have hu1 := w.one_le hu
  have hρ0 : 0 < ρ := by rw [hρ]; norm_num
  have hρR : ρ ≤ 2 * b ^ 4 := by rw [hρ]; exact w.R4
  have hv := S.lt_V w.hR hu1 hρ0
  have hrv := S.r_V w.hR hu1 hρ0.le
  have hw := S.lt_V w.hR hu1 w.R0
  have hrw := S.r_V w.hR hu1 w.R0.le
  have hvw := S.V_mono w.hR hu1 hρ0.le hρR
  have hb4 : b ≤ b ^ 4 := le_self_pow₀ w.b1 (by norm_num)
  have hbig : 10000000000000 ≤ b ^ 4 := by
    linarith [w.hb, show (10 ^ 13 : ℝ) = 10000000000000 by norm_num]
  have hee : e ^ 2 ≤ 1 := pow_le_one₀ he0.le he1
  -- the ledger and the mass at `r = R`
  have h1 := Sol.Gled_le w.hR w.R0 c hu1
  have h3 := (hs _ hw (by rw [hrw]; exact hρR) hrw.le).1
  rw [hrw] at h3
  have h2 := ledger_arith hbig he0 he1 h3
  -- the mass between `10^4` and `R`
  have key := mass_diff S (h := 3006 / b ^ 4) (k := 8 / 5 * e) hu1 hv hvw (fun y hy => by
    obtain ⟨a1, a2, a3⟩ := w.cone_mem hu hv w.R0.le hy
    rw [hrv] at a2
    exact (hs y a1 a2 a3).2)
  rw [hrv, hrw] at key
  have h5 : (3006 / b ^ 4) ^ 2 * (2 * b ^ 4) ≤ 1 / 32 := by
    have h6 : (3006 / b ^ 4) ^ 2 * (2 * b ^ 4) = 18072072 / b ^ 4 := by field_simp; norm_num
    rw [h6, div_le_iff₀ (by positivity)]
    linarith
  have h6 : (8 / 5 * e) ^ 2 * ρ⁻¹ ≤ 1 / 32 := by
    have h7 : (8 / 5 * e) ^ 2 * ρ⁻¹ = 64 / 250000 * e ^ 2 := by rw [hρ]; ring
    rw [h7]
    linarith
  linarith

/-- The pointwise inequality in `flux_le`. -/
lemma flux_alg {e G n k t z Br : ℝ} (hn0 : 0 ≤ n) (hn : n ≤ G)
    (hk : 9 / 20 * Br ^ 2 * G ≤ k) (ht : |t| ≤ 17 / 10 * (e / 10000))
    (hz : |z| ≤ 1001 / 1000 * |Br| + 16 / 10 * (e / 10000)) :
    n * (t ^ 2 + z ^ 2) ≤ e ^ 2 / 1000000 * G + 5 * k := by
  have hG : 0 ≤ G := hn0.trans hn
  have h1 : t ^ 2 ≤ (17 / 10 * (e / 10000)) ^ 2 := by
    rw [← sq_abs t]
    exact pow_le_pow_left₀ (abs_nonneg _) ht 2
  have h2 : z ^ 2 ≤ (1001 / 1000 * |Br| + 16 / 10 * (e / 10000)) ^ 2 := by
    rw [← sq_abs z]
    exact pow_le_pow_left₀ (abs_nonneg _) hz 2
  have h3 : (1001 / 1000 * |Br| + 16 / 10 * (e / 10000)) ^ 2 ≤
      2 * (1001 / 1000) ^ 2 * Br ^ 2 + 2 * (16 / 10 * (e / 10000)) ^ 2 := by
    rw [← sq_abs Br]
    linarith [sq_nonneg (1001 / 1000 * |Br| - 16 / 10 * (e / 10000))]
  have h4 : 0 ≤ e ^ 2 := sq_nonneg _
  have h5 : 0 ≤ Br ^ 2 := sq_nonneg _
  have h6 : t ^ 2 + z ^ 2 ≤ e ^ 2 / 1000000 + 9 / 4 * Br ^ 2 := by
    have e1 : (17 / 10 * (e / 10000)) ^ 2 = 289 / 10000000000 * e ^ 2 := by ring
    have e2 : 2 * (16 / 10 * (e / 10000)) ^ 2 = 512 / 10000000000 * e ^ 2 := by ring
    have e3 : e ^ 2 / 1000000 = 10000 / 10000000000 * e ^ 2 := by ring
    rw [e3]
    linarith
  calc n * (t ^ 2 + z ^ 2) ≤ G * (e ^ 2 / 1000000 + 9 / 4 * Br ^ 2) :=
        mul_le_mul hn h6 (by positivity) hG
    _ = e ^ 2 / 1000000 * G + 5 * (9 / 20 * Br ^ 2 * G) := by ring
    _ ≤ e ^ 2 / 1000000 * G + 5 * k := by linarith

/-- `θ` and `ζ` at `r = 10^4`. -/
lemma th_ze_small (w : Ctx S b c u0 um u1 u2 K K') {e ρ : ℝ} (hρ : ρ = 10 ^ 4) (he0 : 0 < e)
    (he1 : e ≤ 1) (hbe : 10 ^ 13 ≤ e ^ 2 * b) (hu : u ∈ Icc u1 u2)
    (hs : ∀ v, u < v → ρ ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      |S.r u v * (S.phi u v - c)| ≤ 3 / 2 * e ∧
        |S.th u v| ≤ 3006 / b ^ 4 + 8 / 5 * e / S.r u v) :
    |S.th u (S.V u ρ)| ≤ 17 / 10 * (e / 10000) ∧
      |S.ze u (S.V u ρ)| ≤
        1001 / 1000 * |S.be u (S.V u (2 * b ^ 4)) - c| + 16 / 10 * (e / 10000) := by
  have hb0 := w.b0
  have hu1 := w.one_le hu
  have hρ0 : 0 < ρ := by rw [hρ]; norm_num
  have hρR : ρ ≤ 2 * b ^ 4 := by rw [hρ]; exact w.R4
  have hv := S.lt_V w.hR hu1 hρ0
  have hrv := S.r_V w.hR hu1 hρ0.le
  have hvw := S.V_mono w.hR hu1 hρ0.le hρR
  obtain ⟨-, -, n4⟩ := w.small_e he0 he1 hbe
  obtain ⟨h1, h2⟩ := hs _ hv hrv.ge (by rw [hrv]; exact hρR)
  have hρ' : ρ = 10000 := by rw [hρ]; norm_num
  constructor
  · refine h2.trans ?_
    rw [hrv, hρ']
    have h5 : 3006 / b ^ 4 ≤ 1 / 10 * (e / 10000) := by
      rw [div_le_iff₀ (by positivity)]
      have h6 : 1 / 10 * (e / 10000) * b ^ 4 = 1 / 100000 * (e * b ^ 4) := by ring
      rw [h6]
      linarith [show (10 ^ 13 : ℝ) = 10000000000000 by norm_num]
    linarith
  · have h5 := be_cone S c (P := 3 / 2 * e) (by positivity) hu1 hv hvw (hρ.symm.trans hrv.symm).le
      (fun y hy => by
        obtain ⟨a1, a2, a3⟩ := w.cone_mem hu hv w.R0.le hy
        rw [hrv] at a2
        exact w.q_le hu a1 (hρ.symm.le.trans a2) a3)
      (fun y hy => by
        obtain ⟨a1, a2, a3⟩ := w.cone_mem hu hv w.R0.le hy
        rw [hrv] at a2
        exact (hs y a1 a2 a3).1)
    have h6 := abs_le_of_N (by rw [hrv]; exact hρ0) h1
    have h7 : |S.ze u (S.V u ρ)| ≤
        |S.be u (S.V u ρ) - c| + |S.phi u (S.V u ρ) - c| := by
      have h1 : S.ze u (S.V u ρ) = (S.be u (S.V u ρ) - c) - (S.phi u (S.V u ρ) - c) := by
        unfold Sol.be; ring
      rw [h1]
      exact abs_sub _ _
    rw [hrv] at h5 h6
    have h8 := abs_nonneg (S.be u (S.V u (2 * b ^ 4)) - c)
    have e1 : |S.be u (S.V u (2 * b ^ 4)) - c| * (1 + 9 / ρ) + 5 * (3 / 2 * e) / ρ ^ 2 =
        10009 / 10000 * |S.be u (S.V u (2 * b ^ 4)) - c| + 75 / 100000 * (e / 10000) := by
      rw [hρ']; ring
    have e2 : 3 / 2 * e * ρ⁻¹ = 15 / 10 * (e / 10000) := by rw [hρ']; ring
    rw [e1] at h5
    rw [e2] at h6
    have h9 : 0 < e / 10000 := by positivity
    linarith

/-- The pointwise bound for the flux through `r = 10^4`. -/
lemma flux_pt (w : Ctx S b c u0 um u1 u2 K K') {e ρ : ℝ} (hρ : ρ = 10 ^ 4) (he0 : 0 < e)
    (he1 : e ≤ 1) (hbe : 10 ^ 13 ≤ e ^ 2 * b) (hu : u ∈ Ioo u1 u2)
    (hs : ∀ v, u < v → ρ ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      |S.r u v * (S.phi u v - c)| ≤ 3 / 2 * e ∧
        |S.th u v| ≤ 3006 / b ^ 4 + 8 / 5 * e / S.r u v) :
    -S.nu u (S.V u ρ) * (S.th u (S.V u ρ) ^ 2 + S.ze u (S.V u ρ) ^ 2) ≤
      e ^ 2 / 1000000 * S.ga u (S.V u (2 * b ^ 4)) + 5 * K' u := by
  have hu' : u ∈ Icc u1 u2 := ⟨hu.1.le, hu.2.le⟩
  have hu1 := w.one_le hu'
  have hρ0 : 0 < ρ := by rw [hρ]; norm_num
  have hρR : ρ ≤ 2 * b ^ 4 := by rw [hρ]; exact w.R4
  have hv := S.lt_V w.hR hu1 hρ0
  have hrv := S.r_V w.hR hu1 hρ0.le
  have hsp := w.s2.speed u (w.mem hu') _ hv (hρ.symm.trans hrv.symm).le (by rw [hrv]; exact hρR)
  obtain ⟨h1, h2⟩ := w.th_ze_small hρ he0 he1 hbe hu' hs
  exact flux_alg (by linarith [S.nu_neg u (S.V u ρ) hu1 hv.le]) hsp.2 (w.Kb u hu) h1 h2

lemma flux_le (w : Ctx S b c u0 um u1 u2 K K') {e ρ : ℝ} (hρ : ρ = 10 ^ 4) (he0 : 0 < e)
    (he1 : e ≤ 1) (hbe : 10 ^ 13 ≤ e ^ 2 * b)
    {ua ub : ℝ} (h1a : u1 ≤ ua) (hab : ua ≤ ub) (hb2 : ub ≤ u2)
    (hs : ∀ u ∈ Icc ua ub, ∀ v, u < v → ρ ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      |S.r u v * (S.phi u v - c)| ≤ 3 / 2 * e ∧
        |S.th u v| ≤ 3006 / b ^ 4 + 8 / 5 * e / S.r u v)
    (hT : e ^ 2 * (S.tau (2 * b ^ 4) ub - S.tau (2 * b ^ 4) ua) ≤ 1 / 8) :
    (∫ x in ua..ub, -S.nu x (S.V x ρ) *
      (S.th x (S.V x ρ) ^ 2 + S.ze x (S.V x ρ) ^ 2)) ≤ 1 / 4 := by
  have hρ0 : 0 < ρ := by rw [hρ]; norm_num
  have ha1 : 1 ≤ ua := w.one_le_u1.trans h1a
  have hsub : Icc ua ub ⊆ Ici 1 := fun x hx => ha1.trans hx.1
  have hsub2 : Icc ua ub ⊆ Icc u1 u2 := Icc_subset_Icc h1a hb2
  have c1 : ContinuousOn (fun x => S.nu x (S.V x ρ)) (Icc ua ub) :=
    (S.contOn_comp_V w.hR hρ0 (S.cont_nu.mono Qo_subset_Q)).mono hsub
  have c2 : ContinuousOn (fun x => S.th x (S.V x ρ)) (Icc ua ub) :=
    (S.contOn_comp_V w.hR hρ0 (S.cont_th.mono Qo_subset_Q)).mono hsub
  have c3 : ContinuousOn (fun x => S.ze x (S.V x ρ)) (Icc ua ub) :=
    (S.contOn_comp_V w.hR hρ0 (S.cont_ze.mono Qo_subset_Q)).mono hsub
  have ci : ContinuousOn (fun x => -S.nu x (S.V x ρ) *
      (S.th x (S.V x ρ) ^ 2 + S.ze x (S.V x ρ) ^ 2)) (Icc ua ub) :=
    c1.neg.mul ((c2.pow 2).add (c3.pow 2))
  have ct : ContinuousOn (S.tau (2 * b ^ 4)) (Icc ua ub) := (S.contOn_tau w.hR w.R0).mono hsub
  have ck : ContinuousOn K (Icc ua ub) := w.Kc.mono hsub2
  have hpt : ∀ x ∈ Ioo ua ub, -S.nu x (S.V x ρ) *
      (S.th x (S.V x ρ) ^ 2 + S.ze x (S.V x ρ) ^ 2) ≤
      e ^ 2 / 1000000 * S.ga x (S.V x (2 * b ^ 4)) + 5 * K' x := fun x hx =>
    w.flux_pt hρ he0 he1 hbe ⟨h1a.trans_lt hx.1, hx.2.trans_le hb2⟩ (hs x ⟨hx.1.le, hx.2.le⟩)
  have dt : ∀ x ∈ Ioo ua ub, HasDerivAt
      (fun x => e ^ 2 / 1000000 * S.tau (2 * b ^ 4) x + 5 * K x)
      (e ^ 2 / 1000000 * S.ga x (S.V x (2 * b ^ 4)) + 5 * K' x) x := fun x hx =>
    ((S.tau_deriv w.hR w.R0 (ha1.trans_lt hx.1)).const_mul _).add
      ((w.Kd x ⟨h1a.trans_lt hx.1, hx.2.trans_le hb2⟩).const_mul _)
  have cg : ContinuousOn (fun x => e ^ 2 / 1000000 * S.tau (2 * b ^ 4) x + 5 * K x)
      (Icc ua ub) := (continuousOn_const.mul ct).add (continuousOn_const.mul ck)
  have key := intervalIntegral.integral_le_sub_of_hasDeriv_right_of_le hab cg
    (fun x hx => (dt x hx).hasDerivWithinAt) ci.integrableOn_Icc hpt
  refine key.trans ?_
  have hK1 := w.K_nonneg (hsub2 (left_mem_Icc.2 hab))
  have hK2 := w.K_le (hsub2 (right_mem_Icc.2 hab))
  have hK3 : 69 / b ^ 5 ≤ 1 / 100 := by
    rw [div_le_iff₀ (pow_pos w.b0 5)]
    have hb5 : b ≤ b ^ 5 := le_self_pow₀ w.b1 (by norm_num)
    linarith [w.hb, show (10 ^ 13 : ℝ) = 10000000000000 by norm_num]
  linarith

lemma time_ge (w : Ctx S b c u0 um u1 u2 K K') {ρ : ℝ} (hρ : ρ = 10 ^ 4) {ua ub : ℝ}
    (h1a : u1 ≤ ua) (hab : ua ≤ ub) (hb2 : ub ≤ u2) :
    998 / 1000 * (S.tau (2 * b ^ 4) ub - S.tau (2 * b ^ 4) ua) ≤
      ∫ x in ua..ub, -S.nu x (S.V x ρ) := by
  have hρ0 : 0 < ρ := by rw [hρ]; norm_num
  have hρR : ρ ≤ 2 * b ^ 4 := by rw [hρ]; exact w.R4
  have ha1 : 1 ≤ ua := w.one_le_u1.trans h1a
  have hsub : Icc ua ub ⊆ Ici 1 := fun x hx => ha1.trans hx.1
  have hsub2 : Icc ua ub ⊆ Icc u1 u2 := Icc_subset_Icc h1a hb2
  have ci : ContinuousOn (fun x => -S.nu x (S.V x ρ)) (Icc ua ub) :=
    ((S.contOn_comp_V w.hR hρ0 (S.cont_nu.mono Qo_subset_Q)).mono hsub).neg
  have ct : ContinuousOn (S.tau (2 * b ^ 4)) (Icc ua ub) := (S.contOn_tau w.hR w.R0).mono hsub
  have dt : ∀ x ∈ Ioo ua ub, HasDerivAt (fun x => 998 / 1000 * S.tau (2 * b ^ 4) x)
      (998 / 1000 * S.ga x (S.V x (2 * b ^ 4))) x := fun x hx =>
    (S.tau_deriv w.hR w.R0 (ha1.trans_lt hx.1)).const_mul _
  have cg : ContinuousOn (fun x => 998 / 1000 * S.tau (2 * b ^ 4) x) (Icc ua ub) :=
    continuousOn_const.mul ct
  have key := intervalIntegral.sub_le_integral_of_hasDeriv_right_of_le hab cg
    (fun x hx => (dt x hx).hasDerivWithinAt) ci.integrableOn_Icc
    (fun x hx => by
      have hx1 := ha1.trans hx.1.le
      have hrv := S.r_V w.hR hx1 hρ0.le
      exact (w.s2.speed x (w.mem (hsub2 ⟨hx.1.le, hx.2.le⟩)) _ (S.lt_V w.hR hx1 hρ0)
        (hρ.symm.trans hrv.symm).le (by rw [hrv]; exact hρR)).1)
  linarith

end Ctx

end Step3

open Step3 in
theorem step3 (g : ℝ) (hg0 : 0 < g) (hg1 : g < 1) :
    ∃ b3 : ℝ, 10 ≤ b3 ∧ ∀ b, b3 ≤ b → ∀ S : Sol, S.Gap g → S.RInf → ∀ c u0 um : ℝ, 1 ≤ u0 →
      u0 ≤ um → S.Step1 b c u0 um → S.Step2 b c u0 um →
      S.tau (2 * b ^ 4) um - S.tau (2 * b ^ 4) u0 = b ^ 9 →
      ∃ u1 ∈ Icc u0 um, 5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u1 - S.tau (2 * b ^ 4) u0 ∧
        S.Gled (2 * b ^ 4) c u1 ≤ 1 / 2 := by
  obtain ⟨T1, hT1, hW⟩ := window g hg0 hg1
  -- the small number `e`
  obtain ⟨e, he⟩ : ∃ e : ℝ, e = 1 / (4 * (T1 + 1)) := ⟨_, rfl⟩
  have hT1' : 0 < T1 + 1 := by linarith
  have he0 : 0 < e := by rw [he]; positivity
  have heT : e * (4 * (T1 + 1)) = 1 := by rw [he]; field_simp
  have he1 : e ≤ 1 := by nlinarith
  have heT2 : e ^ 2 * (2 * (T1 + 1)) ≤ 1 / 8 := by nlinarith
  -- the number of steps of the iteration
  obtain ⟨J, hJ⟩ := exists_pow_lt_of_lt_one (show (0 : ℝ) < e / 6010 by positivity)
    (show (1 / 1000 : ℝ) < 1 by norm_num)
  have hJ' : 601 * (1 / 1000 : ℝ) ^ J ≤ e / 10 := by linarith
  refine ⟨10 ^ 13 / e ^ 2 + 1 / g + (T1 + 1) + 2 * ((J : ℝ) + 1) + 10, ?_, ?_⟩
  · have h1 : 0 < 10 ^ 13 / e ^ 2 := by positivity
    have h2 : 0 < 1 / g := by positivity
    have h3 : (0 : ℝ) ≤ J := Nat.cast_nonneg J
    linarith
  intro b hb S hG hR c u0 um hu0 h0m s1 s2 hτ
  have p1 : 0 < 10 ^ 13 / e ^ 2 := by positivity
  have p2 : 0 < 1 / g := by positivity
  have p3 : (0 : ℝ) ≤ J := Nat.cast_nonneg J
  have hb0 : 10 ≤ b := by linarith
  have hbe : 10 ^ 13 ≤ e ^ 2 * b := by
    have : 10 ^ 13 / e ^ 2 ≤ b := by linarith
    rw [div_le_iff₀ (by positivity)] at this
    linarith
  have hbg : 1 ≤ g * b := by
    have : 1 / g ≤ b := by linarith
    rw [div_le_iff₀ hg0] at this
    linarith
  have hbT : T1 + 1 ≤ b := by linarith
  have hbJ : 2 * ((J : ℝ) + 1) ≤ b ^ 2 := by nlinarith
  have hb13 : 10 ^ 13 ≤ b := by
    have : e ^ 2 ≤ 1 := by nlinarith
    nlinarith
  by_contra hcon
  push Not at hcon
  obtain ⟨u1, u2, K, K', w⟩ := exists_Ctx hR hb13 hu0 h0m s1 s2 hτ
    (fun u hu ht => by linarith [hcon u hu ht])
  have hNR := w.NR_le hg0 hG he0 he1 hbe hbg
  have hu1 : 1 ≤ u1 := hu0.trans w.h01
  have hb4 : 0 < b ^ 4 := by positivity
  have hR0 : 0 < 2 * b ^ 4 := by positivity
  have hb4' : b ≤ b ^ 4 := by nlinarith [pow_le_pow_right₀ (show 1 ≤ b by linarith) (show 1 ≤ 4 by norm_num)]
  -- the segment on which `window` is applied
  obtain ⟨ua, hua, hta⟩ := S.exists_tau_eq hR hR0 hu1 w.h12.le
    (T := S.tau (2 * b ^ 4) u1 + 6 * b ^ 4) (by linarith) (by linarith [w.t2])
  obtain ⟨ub, hub, htb⟩ := S.exists_tau_eq hR hR0 (hu1.trans hua.1) hua.2
    (T := S.tau (2 * b ^ 4) ua + 2 * (T1 + 1)) (by linarith) (by linarith [w.t2])
  have hs : ∀ u ∈ Icc ua ub, ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      |S.r u v * (S.phi u v - c)| ≤ 3 / 2 * e ∧
        |S.th u v| ≤ 3006 / b ^ 4 + 8 / 5 * e / S.r u v := by
    intro u hu
    have hu' : u ∈ Icc u1 u2 := ⟨hua.1.trans hu.1, hu.2.trans hub.2⟩
    refine w.small he0 he1 hbe hNR hJ' hbJ hu' ?_
    have := S.tau_le hR hR0 (hu1.trans hua.1) hu.1
    linarith
  have hGa : 1 / 2 < S.Gled (2 * b ^ 4) c ua := by
    refine hcon ua ⟨w.h01.trans hua.1, hua.2.trans w.h2m⟩ ?_
    linarith [w.t1]
  have hm := w.mass_ge rfl he0 he1 hua (hs ua (left_mem_Icc.2 hub.1)) hGa
  have hfl := w.flux_le rfl he0 he1 hbe hua.1 hub.1 hub.2 hs (by rw [htb]; simpa using heT2)
  have hti := w.time_ge rfl hua.1 hub.1 hub.2
  have := hW S hG hR ua ub (hu1.trans hua.1) hub.1 hm hfl
  rw [htb] at hti
  have h9 := hti.trans this
  linarith

end ScalarCollapse
