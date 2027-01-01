import ScalarCollapse.FarPhi

/-!
# Decay on the outgoing cone from the centre of `Σ` (Lemma 10, Step 5)
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace FarDecay

/-- Linear barrier: if `|F'| ≤ L |F| + D` on `(-v, 0)`, `|F(-v)| < B` and `D < M B`, then
`|F(x)| ≤ B exp((L+M)(x+v))` on `[-v, 0]`. -/
lemma linear_barrier {F F' : ℝ → ℝ} {v L M B D : ℝ} (hL : 0 ≤ L) (hM : 0 ≤ M)
    (hB : 0 ≤ B) (hc : ContinuousOn F (Icc (-v) 0))
    (hd : ∀ x ∈ Ioo (-v) 0, HasDerivAt F (F' x) x) (h0 : |F (-v)| < B) (hD : D < M * B)
    (h : ∀ x ∈ Ioo (-v) 0, |F' x| ≤ L * |F x| + D) :
    ∀ x ∈ Icc (-v) 0, |F x| ≤ B * Real.exp ((L + M) * (x + v)) := by
  have hGd : ∀ x : ℝ, HasDerivAt (fun y => B * Real.exp ((L + M) * (y + v)))
      ((L + M) * (B * Real.exp ((L + M) * (x + v)))) x := by
    intro x
    refine ((((hasDerivAt_id' x).add_const v).const_mul (L + M)).exp.const_mul B).congr_deriv ?_
    ring
  have hGc : ContinuousOn (fun y => B * Real.exp ((L + M) * (y + v))) (Icc (-v) 0) :=
    fun x _ => (hGd x).continuousAt.continuousWithinAt
  have h0' : |F (-v)| < B * Real.exp ((L + M) * (-v + v)) := by
    rw [neg_add_cancel, mul_zero, Real.exp_zero, mul_one]
    exact h0
  refine abs_barrier_strict hc hGc hd (fun x _ => hGd x)
    (fun x _ => mul_nonneg hB (Real.exp_pos _).le) h0' (fun x hx he => ?_)
  have h1 := h x hx
  rw [he] at h1
  have h2 : 1 ≤ Real.exp ((L + M) * (x + v)) :=
    Real.one_le_exp (mul_nonneg (add_nonneg hL hM) (by linarith [hx.1]))
  have h3 : M * B ≤ M * (B * Real.exp ((L + M) * (x + v))) :=
    mul_le_mul_of_nonneg_left (le_mul_of_one_le_right hB h2) hM
  calc |F' x| ≤ L * (B * Real.exp ((L + M) * (x + v))) + D := h1
    _ < L * (B * Real.exp ((L + M) * (x + v))) + M * (B * Real.exp ((L + M) * (x + v))) := by
        linarith
    _ = (L + M) * (B * Real.exp ((L + M) * (x + v))) := by ring

variable {a : ℝ} (T : Far a)

/-- `1/(f r²) ≤ C³/v²` -/
lemma inv_fr2_le {b C : ℝ} (hB : T.Bounds b C) {u v : ℝ} (hv : b ≤ v) (hu : -v ≤ u)
    (hu0 : u ≤ 0) : 1 / (T.f u v * T.r u v ^ 2) ≤ C ^ 3 / v ^ 2 := by
  have hv0 : 0 < v := by linarith [T.ha, hB.hab]
  have hva : a ≤ v := hB.hab.trans hv
  have huv : u < v := by linarith
  have hC := hB.hC
  have hf := T.f_pos' hva hu huv
  have hr := T.r_pos hva hu huv
  have h1 : v ^ 2 ≤ (C * T.r u v) ^ 2 := pow_le_pow_left₀ hv0.le (hB.r_ge u v hv hu hu0) 2
  have h2 := hB.f_ge u v hv hu hu0
  have h3 : v ^ 2 ≤ (C * T.f u v) * (C * T.r u v) ^ 2 :=
    h1.trans (le_mul_of_one_le_left (sq_nonneg _) h2)
  rw [div_le_div_iff₀ (mul_pos hf (pow_pos hr 2)) (pow_pos hv0 2)]
  calc 1 * v ^ 2 = v ^ 2 := one_mul _
    _ ≤ (C * T.f u v) * (C * T.r u v) ^ 2 := h3
    _ = C ^ 3 * (T.f u v * T.r u v ^ 2) := by ring

/-- `-ν q ≤ 2C⁵/v²` -/
lemma nuq_le {b C : ℝ} (hB : T.Bounds b C) {u v : ℝ} (hv : b ≤ v) (hu : -v ≤ u)
    (hu0 : u ≤ 0) : -T.nu u v * T.q u v ≤ 2 * C ^ 5 / v ^ 2 := by
  have hv0 : 0 < v := by linarith [T.ha, hB.hab]
  have hva : a ≤ v := hB.hab.trans hv
  have huv : u < v := by linarith
  have hC : 0 < C := lt_of_lt_of_le one_pos hB.hC
  have hq0 := T.q_nonneg hva hu huv
  have h1 := inv_fr2_le T hB hv hu hu0
  have hm := hB.m_le u v hv hu hu0
  have hq : T.q u v ≤ 2 * C * (C ^ 3 / v ^ 2) := by
    rw [T.q_eq' hva hu huv]
    calc 2 * T.m u v / (T.f u v * T.r u v ^ 2)
        = 2 * T.m u v * (1 / (T.f u v * T.r u v ^ 2)) := by ring
      _ ≤ 2 * C * (C ^ 3 / v ^ 2) :=
          mul_le_mul (by linarith) h1
            (one_div_nonneg.2 (mul_nonneg (T.f_pos' hva hu huv).le (sq_nonneg _))) (by linarith)
  calc -T.nu u v * T.q u v ≤ C * (2 * C * (C ^ 3 / v ^ 2)) :=
        mul_le_mul (hB.nu_le u v hv hu hu0) hq hq0 hC.le
    _ = 2 * C ^ 5 / v ^ 2 := by ring

/-- `α` along the ingoing rays. -/
lemma al_ray {ω K : ℝ} (h : T.OnSigma ω K) {b C : ℝ} (hB : T.Bounds b C) {X : ℝ} (hX : 0 ≤ X)
    (hphi : ∀ u v, b ≤ v → -v ≤ u → u ≤ 0 → |T.phi u v| ≤ X * v ^ (-ω)) {u v : ℝ} (hv : b ≤ v)
    (hu : -v ≤ u) (hu0 : u ≤ 0) :
    |T.al u v| ≤ (K + X + 1) * Real.exp (4 * C ^ 5) * v ^ (-ω) := by
  have hv1 : 1 ≤ v := (T.ha.trans hB.hab).trans hv
  have hv0 : 0 < v := by linarith
  have hva : a ≤ v := hB.hab.trans hv
  have hK := h.hK
  have hC := hB.hC
  set w : ℝ := v ^ (-ω) with hw
  have hw0 : 0 < w := Real.rpow_pos_of_pos hv0 _
  set A : ℝ := 2 * C ^ 5 / v ^ 2 with hA
  have hA0 : 0 < A := by positivity
  have hsub : Icc (-v) 0 ⊆ Ico (-v) v := fun x hx => ⟨hx.1, hx.2.trans_lt hv0⟩
  have hc : ContinuousOn (fun x => T.al x v) (Icc (-v) 0) := by
    have h1 : ContinuousOn (fun x => T.phi x v) (Icc (-v) 0) :=
      (Far.contOn_u' T.cont_phi hva).mono hsub
    have h2 : ContinuousOn (fun x => T.th x v) (Icc (-v) 0) :=
      (Far.contOn_u' T.cont_th hva).mono hsub
    exact h1.add h2
  have hd : ∀ x ∈ Ioo (-v) 0,
      HasDerivAt (fun x => T.al x v) (-T.nu x v * T.q x v * T.th x v) x :=
    fun x hx => T.al_u hva hx.1 (hx.2.trans hv0)
  have h0 : |T.al (-v) v| < (K + X + 1) * w :=
    (h.al_le v hva).trans_lt (mul_lt_mul_of_pos_right (by linarith) hw0)
  have hD : A * (X * w) < A * ((K + X + 1) * w) :=
    mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_right (by linarith) hw0) hA0
  have hder : ∀ x ∈ Ioo (-v) 0,
      |-T.nu x v * T.q x v * T.th x v| ≤ A * |T.al x v| + A * (X * w) := by
    intro x hx
    have hxv : x < v := hx.2.trans hv0
    have e1 := nuq_le T hB hv hx.1.le hx.2.le
    have e2 : 0 ≤ -T.nu x v * T.q x v :=
      mul_nonneg (by linarith [T.nu_neg x v hva hx.1.le hxv.le]) (T.q_nonneg hva hx.1.le hxv)
    have e3 : |T.th x v| ≤ |T.al x v| + X * w := by
      have e4 : T.th x v = T.al x v - T.phi x v := by unfold Far.al; ring
      have e5 := hphi x v hv hx.1.le hx.2.le
      rw [e4]
      calc |T.al x v - T.phi x v| ≤ |T.al x v| + |T.phi x v| := abs_sub _ _
        _ ≤ |T.al x v| + X * w := by linarith
    rw [abs_mul, abs_of_nonneg e2]
    calc -T.nu x v * T.q x v * |T.th x v| ≤ A * (|T.al x v| + X * w) :=
          mul_le_mul e1 e3 (abs_nonneg _) hA0.le
      _ = A * |T.al x v| + A * (X * w) := by ring
  have h1 := linear_barrier hA0.le hA0.le (by positivity) hc hd h0 hD hder u ⟨hu, hu0⟩
  have h2 : (A + A) * (u + v) ≤ 4 * C ^ 5 := by
    have e1 : (A + A) * (u + v) ≤ (A + A) * v :=
      mul_le_mul_of_nonneg_left (by linarith) (by linarith)
    have e2 : (A + A) * v = 4 * C ^ 5 / v := by
      rw [hA]
      field_simp
      ring
    have e3 : 4 * C ^ 5 / v ≤ 4 * C ^ 5 := div_le_self (by positivity) hv1
    linarith
  calc |T.al u v| ≤ (K + X + 1) * w * Real.exp ((A + A) * (u + v)) := h1
    _ ≤ (K + X + 1) * w * Real.exp (4 * C ^ 5) :=
        mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 h2) (by positivity)
    _ = (K + X + 1) * Real.exp (4 * C ^ 5) * w := by ring

/-- `∂_r α` along the ingoing rays. -/
lemma da_ray {ω K : ℝ} (hω : 0 < ω) (h : T.OnSigma ω K) {b C : ℝ} (hB : T.Bounds b C) {Y : ℝ}
    (hY : 0 ≤ Y) (hth : ∀ u v, b ≤ v → -v ≤ u → u ≤ 0 → |T.th u v| ≤ Y * v ^ (-ω)) {u v : ℝ}
    (hv : b ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    |T.da u v| ≤ (K + C ^ 4 * (Y * (Y ^ 2 + 3)) + 1) * Real.exp (4 * C ^ 5 + 1) *
      v ^ (-(1 + ω)) := by
  have hv1 : 1 ≤ v := (T.ha.trans hB.hab).trans hv
  have hv0 : 0 < v := by linarith
  have hva : a ≤ v := hB.hab.trans hv
  have hK := h.hK
  have hC := hB.hC
  set w : ℝ := v ^ (-ω) with hw
  have hw0 : 0 < w := Real.rpow_pos_of_pos hv0 _
  have hw1 : w ≤ 1 := Real.rpow_le_one_of_one_le_of_nonpos hv1 (by linarith)
  have hwv : v ^ (-(1 + ω)) = w / v := by
    rw [hw, show -(1 + ω) = -ω - 1 by ring, Real.rpow_sub_one hv0.ne']
  set A : ℝ := 2 * C ^ 5 / v ^ 2 with hA
  have hA0 : 0 < A := by positivity
  set C7 : ℝ := C ^ 4 * (Y * (Y ^ 2 + 3)) with hC7
  have hC70 : 0 ≤ C7 := by positivity
  have hwv0 : 0 < w / v := div_pos hw0 hv0
  have hsub : Icc (-v) 0 ⊆ Ico (-v) v := fun x hx => ⟨hx.1, hx.2.trans_lt hv0⟩
  have hc : ContinuousOn (fun x => T.da x v) (Icc (-v) 0) :=
    (Far.contOn_u' T.cont_da hva).mono hsub
  have hd : ∀ x ∈ Ioo (-v) 0, HasDerivAt (fun x => T.da x v)
      (-T.nu x v * (2 * T.q x v * T.da x v +
        T.th x v * (T.th x v ^ 2 - 3 * T.mu x v) / (T.f x v * T.r x v ^ 2))) x :=
    fun x hx => T.da_u x v hva hx.1 (hx.2.trans hv0)
  have h0 : |T.da (-v) v| < (K + C7 + 1) * (w / v) := by
    have e1 := h.da_le v hva
    rw [hwv] at e1
    exact e1.trans_lt (mul_lt_mul_of_pos_right (by linarith) hwv0)
  have hD : C7 * (w / v ^ 2) < 1 / v * ((K + C7 + 1) * (w / v)) := by
    have e1 : 1 / v * ((K + C7 + 1) * (w / v)) = (K + C7 + 1) * (w / v ^ 2) := by
      field_simp
    rw [e1]
    exact mul_lt_mul_of_pos_right (by linarith) (div_pos hw0 (pow_pos hv0 2))
  have hder : ∀ x ∈ Ioo (-v) 0,
      |-T.nu x v * (2 * T.q x v * T.da x v +
        T.th x v * (T.th x v ^ 2 - 3 * T.mu x v) / (T.f x v * T.r x v ^ 2))| ≤
      2 * A * |T.da x v| + C7 * (w / v ^ 2) := by
    intro x hx
    have hxv : x < v := hx.2.trans hv0
    have hn0 : 0 ≤ -T.nu x v := by linarith [T.nu_neg x v hva hx.1.le hxv.le]
    have hnC := hB.nu_le x v hv hx.1.le hx.2.le
    have e1 := nuq_le T hB hv hx.1.le hx.2.le
    have e2 : 0 ≤ -T.nu x v * T.q x v := mul_nonneg hn0 (T.q_nonneg hva hx.1.le hxv)
    have e3 := inv_fr2_le T hB hv hx.1.le hx.2.le
    have e4 : 0 ≤ 1 / (T.f x v * T.r x v ^ 2) :=
      one_div_nonneg.2 (mul_nonneg (T.f_pos' hva hx.1.le hxv).le (sq_nonneg _))
    have t1 : |T.th x v| ≤ Y * w := hth x v hv hx.1.le hx.2.le
    have t2 : |T.th x v| ≤ Y := t1.trans (mul_le_of_le_one_right hY hw1)
    have t3 : T.th x v ^ 2 ≤ Y ^ 2 := by
      rw [← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) t2 2
    have t4 : |T.th x v ^ 2 - 3 * T.mu x v| ≤ Y ^ 2 + 3 := by
      have m0 := T.mu_nonneg hva hx.1.le hxv.le
      have m1 := T.mu_lt_one hva hx.1.le hxv
      have m2 := sq_nonneg (T.th x v)
      have m3 := sq_nonneg Y
      rw [abs_le]
      constructor <;> linarith
    have t5 : |T.th x v * (T.th x v ^ 2 - 3 * T.mu x v)| ≤ Y * w * (Y ^ 2 + 3) := by
      rw [abs_mul]
      exact mul_le_mul t1 t4 (abs_nonneg _) (mul_nonneg hY hw0.le)
    have s1 : |-T.nu x v * (2 * T.q x v * T.da x v)| ≤ 2 * A * |T.da x v| := by
      have e5 : -T.nu x v * (2 * T.q x v * T.da x v) =
          2 * (-T.nu x v * T.q x v) * T.da x v := by ring
      rw [e5, abs_mul, abs_of_nonneg (by linarith : 0 ≤ 2 * (-T.nu x v * T.q x v))]
      exact mul_le_mul_of_nonneg_right (by linarith) (abs_nonneg _)
    have s2 : |-T.nu x v * (T.th x v * (T.th x v ^ 2 - 3 * T.mu x v) /
        (T.f x v * T.r x v ^ 2))| ≤ C7 * (w / v ^ 2) := by
      rw [abs_mul, abs_of_nonneg hn0, div_eq_mul_one_div, abs_mul, abs_of_nonneg e4]
      calc -T.nu x v * (|T.th x v * (T.th x v ^ 2 - 3 * T.mu x v)| *
            (1 / (T.f x v * T.r x v ^ 2)))
          ≤ C * (Y * w * (Y ^ 2 + 3) * (C ^ 3 / v ^ 2)) :=
            mul_le_mul hnC (mul_le_mul t5 e3 e4 (by positivity))
              (mul_nonneg (abs_nonneg _) e4) (by linarith)
        _ = C7 * (w / v ^ 2) := by rw [hC7]; ring
    rw [mul_add]
    exact (abs_add_le _ _).trans (add_le_add s1 s2)
  have h1 := linear_barrier (by linarith : 0 ≤ 2 * A) (by positivity : 0 ≤ 1 / v)
    (by positivity) hc hd h0 hD hder u ⟨hu, hu0⟩
  have h2 : (2 * A + 1 / v) * (u + v) ≤ 4 * C ^ 5 + 1 := by
    have e0 : 0 ≤ 1 / v := by positivity
    have e1 : (2 * A + 1 / v) * (u + v) ≤ (2 * A + 1 / v) * v :=
      mul_le_mul_of_nonneg_left (by linarith) (by linarith)
    have e2 : (2 * A + 1 / v) * v = 4 * C ^ 5 / v + 1 := by
      rw [hA]
      field_simp
      ring
    have e3 : 4 * C ^ 5 / v ≤ 4 * C ^ 5 := div_le_self (by positivity) hv1
    linarith
  rw [hwv]
  calc |T.da u v| ≤ (K + C7 + 1) * (w / v) * Real.exp ((2 * A + 1 / v) * (u + v)) := h1
    _ ≤ (K + C7 + 1) * (w / v) * Real.exp (4 * C ^ 5 + 1) :=
        mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 h2) (by positivity)
    _ = (K + C7 + 1) * Real.exp (4 * C ^ 5 + 1) * (w / v) := by ring

end FarDecay

theorem far_decay {a : ℝ} (T : Far a) {ω K : ℝ} (hω : 0 < ω) (hω1 : ω < 1)
    (h : T.OnSigma ω K) {b C : ℝ} (hB : T.Bounds b C) :
    ∃ C' : ℝ, ∀ v, b ≤ v → |T.al 0 v| ≤ C' * v ^ (-ω) ∧ |T.da 0 v| ≤ C' * v ^ (-(1 + ω)) := by
  obtain ⟨X, hX, hphi⟩ := far_phi T hω hω1 h hB
  have hK := h.hK
  set C5 : ℝ := (K + X + 1) * Real.exp (4 * C ^ 5) with hC5
  have hC5pos : 0 ≤ C5 := by positivity
  set Y : ℝ := C5 + X with hYdef
  have hY : 0 ≤ Y := by positivity
  have hth : ∀ u v, b ≤ v → -v ≤ u → u ≤ 0 → |T.th u v| ≤ Y * v ^ (-ω) := by
    intro u v hv hu hu0
    have h1 := FarDecay.al_ray T h hB hX hphi hv hu hu0
    have h2 := hphi u v hv hu hu0
    have h3 : T.th u v = T.al u v - T.phi u v := by unfold Far.al; ring
    rw [h3]
    calc |T.al u v - T.phi u v| ≤ |T.al u v| + |T.phi u v| := abs_sub _ _
      _ ≤ C5 * v ^ (-ω) + X * v ^ (-ω) := add_le_add h1 h2
      _ = Y * v ^ (-ω) := by rw [hYdef]; ring
  set C8 : ℝ := (K + C ^ 4 * (Y * (Y ^ 2 + 3)) + 1) * Real.exp (4 * C ^ 5 + 1) with hC8
  refine ⟨max C5 C8, fun v hv => ?_⟩
  have hv0 : 0 < v := by linarith [T.ha, hB.hab]
  have hu : -v ≤ 0 := by linarith
  constructor
  · exact (FarDecay.al_ray T h hB hX hphi hv hu le_rfl).trans
      (mul_le_mul_of_nonneg_right (le_max_left _ _) (Real.rpow_nonneg hv0.le _))
  · exact (FarDecay.da_ray T hω h hB hY hth hv hu le_rfl).trans
      (mul_le_mul_of_nonneg_right (le_max_right _ _) (Real.rpow_nonneg hv0.le _))

end ScalarCollapse
