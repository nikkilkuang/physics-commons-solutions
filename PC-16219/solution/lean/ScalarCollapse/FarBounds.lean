import ScalarCollapse.FarStep1
import ScalarCollapse.FarStep2

/-!
# Bounds between `Σ` and the outgoing cone from its centre (Lemma 10, Steps 1-3)
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace FarBounds

variable {a : ℝ} (T : Far a) {ω K : ℝ}

/-- Along `Σ` the radius grows at most linearly: `rS' = λ - ν ≤ 2K`. -/
lemma rS_le (h : T.OnSigma ω K) {v : ℝ} (hv : a ≤ v) :
    T.r (-v) v ≤ T.r (-a) a + 2 * K * (v - a) := by
  have hc : ContinuousOn (fun s => T.r (-s) s) (Icc a v) :=
    T.cont_r.comp (f := fun s : ℝ => ((-s, s) : ℝ × ℝ))
      (continuous_neg.prodMk continuous_id).continuousOn
      (fun s hs => ⟨hs.1, le_rfl, by show -s ≤ s; linarith [T.ha, hs.1]⟩)
  have h1 := le_of_deriv_nonpos (F := fun s => T.r (-s) s - 2 * K * s)
    (F' := fun s => T.lam (-s) s - T.nu (-s) s - 2 * K) hv
    (hc.sub (continuousOn_const.mul continuousOn_id))
    (fun s hs => ((h.r_deriv s hs.1).sub ((hasDerivAt_id s).const_mul (2 * K))).congr_deriv
      (by ring))
    (fun s hs => by
      have h2 := h.lam_le s hs.1.le
      have h3 := h.nu_le s hs.1.le
      linarith)
  linarith

/-- `r ≤ (rS(a) + 2K) v`, because `r` is nonincreasing along the ingoing rays. -/
lemma r_le_lin (h : T.OnSigma ω K) {u v : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) :
    T.r u v ≤ (T.r (-a) a + 2 * K) * v := by
  have ha := T.ha
  have hK := h.hK
  have h1 : T.r u v ≤ T.r (-v) v := T.r_le_u hv le_rfl hu huv
  have h2 := rS_le T h hv
  have h3 : 0 ≤ T.r (-a) a := T.r_nonneg le_rfl le_rfl (by linarith)
  have h4 : 0 ≤ T.r (-a) a * (v - 1) := mul_nonneg h3 (by linarith)
  have h5 : 0 ≤ 2 * K * a := by positivity
  linarith

/-- `m ≤ K`, because `m` is nonincreasing along the ingoing rays. -/
lemma m_le_K (h : T.OnSigma ω K) {u v : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) :
    T.m u v ≤ K :=
  (T.m_anti_u hv le_rfl hu huv).trans (h.m_le v hv)

/-- `λ ≤ K`, because `λ` is nonincreasing along the ingoing rays. -/
lemma lam_le_K (h : T.OnSigma ω K) {u v : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u ≤ v) :
    T.lam u v ≤ K :=
  (T.lam_anti_u hv le_rfl hu huv).trans (h.lam_le v hv)

/-- The radius for `-s₁ ≤ u ≤ 0`: integrate `-ν ≤ C₂` from `u = -s₁`, where `v ≤ C₁ r`, and
absorb the constant with `1 ≤ C₂ r`. -/
lemma r_ge_near {s1 C1 C2 u v : ℝ} (hs1 : a ≤ s1) (hC1 : 1 ≤ C1) (hC2 : 1 ≤ C2) (hv : s1 ≤ v)
    (hr1 : v ≤ C1 * T.r (-s1) v) (hnu : ∀ x, -s1 ≤ x → x ≤ 0 → -T.nu x v ≤ C2)
    (hu : -s1 ≤ u) (hu0 : u ≤ 0) (hr2 : 1 ≤ C2 * T.r u v) :
    v ≤ (C1 + C1 * C2 ^ 2 * s1) * T.r u v := by
  have ha := T.ha
  have hav : a ≤ v := hs1.trans hv
  have hc : ContinuousOn (fun x => T.r x v) (Icc (-s1) u) :=
    (Far.contOn_u T.cont_r hav).mono (fun x hx => ⟨by linarith [hx.1], by linarith [hx.2]⟩)
  have h1 := le_of_deriv_nonneg (F := fun x => T.r x v + C2 * x)
    (F' := fun x => T.nu x v + C2) hu
    (hc.add (continuousOn_const.mul continuousOn_id))
    (fun x hx => ((T.r_u x v hav (by linarith [hx.1]) (by linarith [hx.2])).add
      ((hasDerivAt_id x).const_mul C2)).congr_deriv (by ring))
    (fun x hx => by linarith [hnu x hx.1.le (hx.2.le.trans hu0)])
  -- `r(-s₁,v) ≤ r(u,v) + C₂ s₁`
  have h2 : 0 ≤ C2 * (-u) := mul_nonneg (by linarith) (by linarith)
  have h3 : T.r (-s1) v ≤ T.r u v + C2 * s1 := by linarith
  have h4 : C1 * T.r (-s1) v ≤ C1 * (T.r u v + C2 * s1) :=
    mul_le_mul_of_nonneg_left h3 (by linarith)
  have h5 : C1 * C2 * s1 * 1 ≤ C1 * C2 * s1 * (C2 * T.r u v) := by
    refine mul_le_mul_of_nonneg_left hr2 ?_
    have : 0 ≤ s1 := by linarith
    positivity
  calc v ≤ C1 * (T.r u v + C2 * s1) := hr1.trans h4
    _ = C1 * T.r u v + C1 * C2 * s1 * 1 := by ring
    _ ≤ C1 * T.r u v + C1 * C2 * s1 * (C2 * T.r u v) := by linarith
    _ = (C1 + C1 * C2 ^ 2 * s1) * T.r u v := by ring

/-- `q v² ≤ 2 K C_f C_r²`. -/
lemma q_mul_sq_le (h : T.OnSigma ω K) {u v Cf Cr : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v)
    (hCf : 0 ≤ Cf) (hf : 1 ≤ Cf * T.f u v) (hr : v ≤ Cr * T.r u v) :
    T.q u v * v ^ 2 ≤ 2 * K * Cf * Cr ^ 2 := by
  have ha := T.ha
  have hrp := T.r_pos hv hu huv
  have hfp := T.f_pos' hv hu huv
  have hq := T.q_nonneg hv hu huv
  have h1 : v ^ 2 ≤ Cr ^ 2 * T.r u v ^ 2 := by
    rw [← mul_pow]
    exact pow_le_pow_left₀ (by linarith) hr 2
  have h2 : Cr ^ 2 * T.r u v ^ 2 * 1 ≤ Cr ^ 2 * T.r u v ^ 2 * (Cf * T.f u v) :=
    mul_le_mul_of_nonneg_left hf (by positivity)
  have h3 : T.q u v * (T.f u v * T.r u v ^ 2) = 2 * T.m u v := by
    rw [T.q_eq' hv hu huv]
    field_simp
  have h4 : 2 * T.m u v ≤ 2 * K := by linarith [m_le_K T h hv hu huv.le]
  calc T.q u v * v ^ 2 ≤ T.q u v * (Cr ^ 2 * T.r u v ^ 2 * (Cf * T.f u v)) :=
        mul_le_mul_of_nonneg_left (by linarith) hq
    _ = Cf * Cr ^ 2 * (T.q u v * (T.f u v * T.r u v ^ 2)) := by ring
    _ = Cf * Cr ^ 2 * (2 * T.m u v) := by rw [h3]
    _ ≤ Cf * Cr ^ 2 * (2 * K) := mul_le_mul_of_nonneg_left h4 (by positivity)
    _ = 2 * K * Cf * Cr ^ 2 := by ring

/-- `q (-ν) ≤ 2 K C_f C_r² C_ν / v²`. -/
lemma q_nu_le (h : T.OnSigma ω K) {u v Cf Cr Cn : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (huv : u < v)
    (hCf : 0 ≤ Cf) (hf : 1 ≤ Cf * T.f u v) (hr : v ≤ Cr * T.r u v) (hn : -T.nu u v ≤ Cn) :
    T.q u v * (-T.nu u v) ≤ 2 * K * Cf * Cr ^ 2 * Cn / v ^ 2 := by
  have hv0 : 0 < v := by linarith [T.ha]
  have hK0 : 0 ≤ K := by linarith [h.hK]
  have e1 := q_mul_sq_le T h hv hu huv hCf hf hr
  have e2 : 0 ≤ -T.nu u v := by linarith [T.nu_neg u v hv hu huv.le]
  have e3 : 0 ≤ 2 * K * Cf * Cr ^ 2 := by positivity
  rw [le_div_iff₀ (pow_pos hv0 2)]
  calc T.q u v * (-T.nu u v) * v ^ 2 = T.q u v * v ^ 2 * (-T.nu u v) := by ring
    _ ≤ 2 * K * Cf * Cr ^ 2 * Cn := mul_le_mul e1 hn e2 e3

/-- Integration of `∂_u log λ = q ν` along a ray of length at most `v`. -/
lemma log_lam_ge {u v A : ℝ} (hv : a ≤ v) (hA : 0 ≤ A)
    (hq : ∀ x, -v ≤ x → x ≤ 0 → T.q x v * (-T.nu x v) ≤ A / v ^ 2)
    (hu : -v ≤ u) (hu0 : u ≤ 0) :
    Real.log (T.lam (-v) v) - A ≤ Real.log (T.lam u v) := by
  have hv1 : 1 ≤ v := T.ha.trans hv
  have hc : ContinuousOn (fun x => Real.log (T.lam x v)) (Icc (-v) u) := by
    have h1 : ContinuousOn (fun x => T.lam x v) (Icc (-v) u) :=
      (Far.contOn_u T.cont_lam hv).mono (fun x hx => ⟨hx.1, by linarith [hx.2]⟩)
    exact h1.log (fun x hx => (T.lam_pos x v hv hx.1 (by linarith [hx.2])).ne')
  obtain ⟨B, hB⟩ : ∃ B : ℝ, B = A / v ^ 2 := ⟨_, rfl⟩
  have hB0 : 0 ≤ B := by rw [hB]; positivity
  have hBv : B * v ≤ A := by
    have e1 : B * v = A / v := by rw [hB]; field_simp
    rw [e1]
    exact div_le_self hA hv1
  rw [← hB] at hq
  have h1 := le_of_deriv_nonneg (F := fun x => Real.log (T.lam x v) + B * x)
    (F' := fun x => T.q x v * T.nu x v + B) hu
    (hc.add (continuousOn_const.mul continuousOn_id))
    (fun x hx => ((T.log_lam_u hv hx.1 (by linarith [hx.2])).add
      ((hasDerivAt_id x).const_mul B)).congr_deriv (by ring))
    (fun x hx => by linarith [hq x hx.1.le (hx.2.le.trans hu0)])
  have h2 : 0 ≤ B * (-u) := mul_nonneg hB0 (by linarith)
  linarith

/-- The lower bound for `λ`: on `Σ` we have `λ ≥ 1/K`, and `log λ` changes by at most
`2 K C_f C_r² C_ν` on the ray. -/
lemma lam_ge_of (h : T.OnSigma ω K) {u v Cf Cr Cn : ℝ} (hv : a ≤ v)
    (hCf : 0 ≤ Cf) (hCn : 0 ≤ Cn)
    (hf : ∀ x, -v ≤ x → x ≤ 0 → 1 ≤ Cf * T.f x v)
    (hr : ∀ x, -v ≤ x → x ≤ 0 → v ≤ Cr * T.r x v)
    (hn : ∀ x, -v ≤ x → x ≤ 0 → -T.nu x v ≤ Cn)
    (hu : -v ≤ u) (hu0 : u ≤ 0) :
    1 ≤ K * Real.exp (2 * K * Cf * Cr ^ 2 * Cn) * T.lam u v := by
  have hv0 : 0 < v := by linarith [T.ha]
  have hK0 : 0 < K := by linarith [h.hK]
  have hA0 : 0 ≤ 2 * K * Cf * Cr ^ 2 * Cn := by positivity
  have h1 := log_lam_ge T hv hA0 (fun x hx hx0 => q_nu_le T h hv hx (by linarith) hCf (hf x hx hx0)
    (hr x hx hx0) (hn x hx hx0)) hu hu0
  have h2 : -Real.log K ≤ Real.log (T.lam (-v) v) := by
    rw [← Real.log_inv, ← one_div]
    exact Real.log_le_log (one_div_pos.2 hK0) (h.lam_ge v hv)
  have hlp : 0 < T.lam u v := T.lam_pos u v hv hu (by linarith)
  obtain ⟨A, hA⟩ : ∃ A : ℝ, A = 2 * K * Cf * Cr ^ 2 * Cn := ⟨_, rfl⟩
  rw [← hA] at h1 ⊢
  have h3 : 0 < K * Real.exp A := mul_pos hK0 (Real.exp_pos A)
  have h4 : 0 ≤ Real.log (K * Real.exp A * T.lam u v) := by
    rw [Real.log_mul h3.ne' hlp.ne', Real.log_mul hK0.ne' (Real.exp_pos A).ne', Real.log_exp]
    linarith
  exact (Real.log_nonneg_iff (mul_pos h3 hlp)).1 h4

end FarBounds

open FarBounds in
theorem far_bounds {a : ℝ} (T : Far a) {ω K : ℝ} (h : T.OnSigma ω K) :
    ∃ b C : ℝ, T.Bounds b C := by
  obtain ⟨s1, C1, hs1, hC1, H1⟩ := far_step1 T h
  obtain ⟨C2, hC2, H2⟩ := far_step2 T h hs1
  have ha := T.ha
  have hK := h.hK
  have hs0 : 0 < s1 := by linarith
  have hrS : 0 ≤ T.r (-a) a := T.r_nonneg le_rfl le_rfl (by linarith)
  -- the single constants
  obtain ⟨Cf, hCf⟩ : ∃ Cf : ℝ, Cf = 2 * C2 := ⟨_, rfl⟩
  obtain ⟨Cn, hCn⟩ : ∃ Cn : ℝ, Cn = C1 + C2 := ⟨_, rfl⟩
  obtain ⟨Cr, hCr⟩ : ∃ Cr : ℝ, Cr = C1 + C1 * C2 ^ 2 * s1 := ⟨_, rfl⟩
  obtain ⟨CR, hCR⟩ : ∃ CR : ℝ, CR = T.r (-a) a + 2 * K := ⟨_, rfl⟩
  obtain ⟨Cl, hCl⟩ : ∃ Cl : ℝ, Cl = K * Real.exp (2 * K * Cf * Cr ^ 2 * Cn) := ⟨_, rfl⟩
  have pCf : 0 ≤ Cf := by linarith
  have pCn : 0 ≤ Cn := by linarith
  have pE : 0 ≤ C1 * C2 ^ 2 * s1 := by positivity
  have pCr : 0 ≤ Cr := by linarith
  have pCR : 0 ≤ CR := by linarith
  have pCl : 0 ≤ Cl := by rw [hCl]; positivity
  -- the bounds with single constants
  have bf : ∀ u v, s1 + 1 ≤ v → -v ≤ u → u ≤ 0 → 1 ≤ Cf * T.f u v := by
    intro u v hv hu hu0
    rcases le_total u (-s1) with hc | hc
    · have h1 := (H1 u v (by linarith) hu hc).2.2
      have h2 : 1 * T.f u v ≤ C2 * T.f u v := mul_le_mul_of_nonneg_right hC2 (by linarith)
      rw [hCf]
      linarith
    · have h1 := (H2 u v hv hc hu0).1
      rw [hCf]
      linarith
  have bn : ∀ u v, s1 + 1 ≤ v → -v ≤ u → u ≤ 0 → -T.nu u v ≤ Cn := by
    intro u v hv hu hu0
    rcases le_total u (-s1) with hc | hc
    · have h1 := (H1 u v (by linarith) hu hc).2.1
      linarith
    · have h1 := (H2 u v hv hc hu0).2.1
      linarith
  have br : ∀ u v, s1 + 1 ≤ v → -v ≤ u → u ≤ 0 → v ≤ Cr * T.r u v := by
    intro u v hv hu hu0
    rcases le_total u (-s1) with hc | hc
    · have h1 := (H1 u v (by linarith) hu hc).1
      have h2 : 0 ≤ T.r u v := T.r_nonneg (by linarith) hu (by linarith)
      have h3 : C1 * T.r u v ≤ Cr * T.r u v := mul_le_mul_of_nonneg_right (by linarith) h2
      linarith
    · rw [hCr]
      exact r_ge_near T hs1 hC1 hC2 (by linarith)
        (H1 (-s1) v (by linarith) (by linarith) le_rfl).1
        (fun x hx hx0 => (H2 x v hv hx hx0).2.1) hc hu0 (H2 u v hv hc hu0).2.2
  have bl : ∀ u v, s1 + 1 ≤ v → -v ≤ u → u ≤ 0 → 1 ≤ Cl * T.lam u v := by
    intro u v hv hu hu0
    rw [hCl]
    exact lam_ge_of T h (by linarith) pCf pCn (fun x hx hx0 => bf x v hv hx hx0)
      (fun x hx hx0 => br x v hv hx hx0) (fun x hx hx0 => bn x v hv hx hx0) hu hu0
  -- one constant for everything
  refine ⟨s1 + 1, Cf + Cn + Cr + CR + Cl + K, ?_⟩
  exact
    { hab := by linarith
      hC := by linarith
      r_ge := fun u v hv hu hu0 => (br u v hv hu hu0).trans
        (mul_le_mul_of_nonneg_right (by linarith) (T.r_nonneg (by linarith) hu (by linarith)))
      r_le := fun u v hv hu hu0 => by
        have h1 := r_le_lin T h (u := u) (v := v) (by linarith) hu (by linarith)
        rw [← hCR] at h1
        exact h1.trans (mul_le_mul_of_nonneg_right (by linarith) (by linarith))
      lam_ge := fun u v hv hu hu0 => (bl u v hv hu hu0).trans
        (mul_le_mul_of_nonneg_right (by linarith)
          (T.lam_pos u v (by linarith) hu (by linarith)).le)
      lam_le := fun u v hv hu hu0 => by
        have h1 := lam_le_K T h (u := u) (v := v) (by linarith) hu (by linarith)
        linarith
      nu_le := fun u v hv hu hu0 => by
        have h1 := bn u v hv hu hu0
        linarith
      f_ge := fun u v hv hu hu0 => (bf u v hv hu hu0).trans
        (mul_le_mul_of_nonneg_right (by linarith)
          (T.f_pos' (by linarith) hu (by linarith)).le)
      f_le := fun u v hv hu hu0 => T.f_le_one (by linarith) hu (by linarith)
      m_nonneg := fun u v hv hu hu0 => T.m_nonneg (by linarith) hu (by linarith)
      m_le := fun u v hv hu hu0 => by
        have h1 := m_le_K T h (u := u) (v := v) (by linarith) hu (by linarith)
        linarith }

end ScalarCollapse
