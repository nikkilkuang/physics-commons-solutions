import ScalarCollapse.FarE
import ScalarCollapse.Calc

/-!
# Bounds between `Σ` and the outgoing cone from its centre, uniform in the solution

The counterpart of `far_bounds` (`FarBounds.lean`) for `FarE a`. Here `f ≥ 9/10` and `r ≥ 20 K³` are
assumed on the whole region `{v ≥ a, -v ≤ u ≤ 0}`, so the estimates of `FarStep1.lean` hold on all
cones: on those that start on `Σ` (`u ≤ -a`), and on those that start on the past boundary
`{v = a}` (`-a ≤ u ≤ 0`), where `-ν ≤ N`. All constants depend only on `a`, `K`, `N`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace FarEBounds

variable {a : ℝ}

lemma K_le_cube {K : ℝ} (hK : 1 ≤ K) : K ≤ K ^ 3 := by
  have h1 : 1 ≤ K ^ 2 := one_le_pow₀ hK
  have h2 : K ^ 3 = K * K ^ 2 := by ring
  rw [h2]
  exact le_mul_of_one_le_right (by linarith) h1

/-! ### Continuity along lines -/

lemma contOn_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Fe a)) {u v : ℝ}
    (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : ContinuousOn (fun y => F u y) (Ici v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun y hy => by
      have hy' : v ≤ y := hy
      exact ⟨hv.trans hy', by show -y ≤ u; linarith, hu0⟩)

lemma contOn_u {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Fe a)) {v : ℝ}
    (hv : a ≤ v) : ContinuousOn (fun x => F x v) (Icc (-v) 0) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn (fun _ hx => ⟨hv, hx.1, hx.2⟩)

variable (T : FarE a) {ω K N u v u' v' : ℝ}

/-- `s ↦ r(-s,s)` is continuous on `[a,∞)`. -/
lemma cont_rS : ContinuousOn (fun s => T.r (-s) s) (Ici a) := by
  have ha := T.ha
  refine T.cont_r.comp (f := fun s : ℝ => ((-s, s) : ℝ × ℝ))
    (continuous_neg.prodMk continuous_id).continuousOn (fun s hs => ?_)
  have hs' : a ≤ s := hs
  exact ⟨hs', le_rfl, by show -s ≤ 0; linarith⟩

/-! ### Signs and monotonicity -/

lemma r_le_u (hv : a ≤ v) (hu : -v ≤ u) (huu : u ≤ u') (hu0 : u' ≤ 0) : T.r u' v ≤ T.r u v :=
  le_of_deriv_nonpos (F := fun x => T.r x v) huu
    ((contOn_u T.cont_r hv).mono (fun _ hx => ⟨hu.trans hx.1, hx.2.trans hu0⟩))
    (fun x hx => T.r_u x v hv (hu.trans_lt hx.1) (hx.2.le.trans hu0))
    (fun x hx => (T.nu_neg x v hv (hu.trans hx.1.le) (hx.2.le.trans hu0)).le)

lemma f_pos (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : 0 < T.f u v := by
  have h1 : 9 / 10 ≤ T.f u v := T.f_ge u v hv hu hu0
  linarith

lemma m_anti_u (hv : a ≤ v) (hu : -v ≤ u) (huu : u ≤ u') (hu0 : u' ≤ 0) : T.m u' v ≤ T.m u v :=
  le_of_deriv_nonpos (F := fun x => T.m x v) huu
    ((contOn_u T.cont_m hv).mono (fun x hx => ⟨hu.trans hx.1, hx.2.trans hu0⟩))
    (fun x hx => T.m_u x v hv (hu.trans_lt hx.1) (hx.2.le.trans hu0))
    (fun x hx => by
      have h1 : 0 < fOf (T.r x v) (T.m x v) :=
        f_pos T hv (hu.trans hx.1.le) (hx.2.le.trans hu0)
      have h2 := T.nu_neg x v hv (hu.trans hx.1.le) (hx.2.le.trans hu0)
      exact mul_nonpos_of_nonpos_of_nonneg
        (mul_nonpos_of_nonneg_of_nonpos (by positivity) h2.le) (sq_nonneg _))

lemma q_nonneg (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : 0 ≤ T.q u v := by
  have h1 := T.m_nonneg u v hv hu hu0
  have h2 := T.r_pos u v hv hu hu0
  have h3 := f_pos T hv hu hu0
  change 0 ≤ (2 * T.m u v / T.r u v) / (T.f u v * T.r u v)
  positivity

/-- `q r² = 2m/f` -/
lemma q_mul_sq (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    T.q u v * T.r u v ^ 2 = 2 * T.m u v / T.f u v := by
  have h2 := (T.r_pos u v hv hu hu0).ne'
  have h3 := (f_pos T hv hu hu0).ne'
  change (2 * T.m u v / T.r u v) / (T.f u v * T.r u v) * T.r u v ^ 2 = _
  field_simp

lemma lam_anti_u (hv : a ≤ v) (hu : -v ≤ u) (huu : u ≤ u') (hu0 : u' ≤ 0) :
    T.lam u' v ≤ T.lam u v :=
  le_of_deriv_nonpos (F := fun x => T.lam x v) huu
    ((contOn_u T.cont_lam hv).mono (fun x hx => ⟨hu.trans hx.1, hx.2.trans hu0⟩))
    (fun x hx => T.lam_u x v hv (hu.trans_lt hx.1) (hx.2.le.trans hu0))
    (fun x hx => by
      have h1 := q_nonneg T hv (hu.trans hx.1.le) (hx.2.le.trans hu0)
      have h2 := T.lam_pos x v hv (hu.trans hx.1.le) (hx.2.le.trans hu0)
      have h3 := T.nu_neg x v hv (hu.trans hx.1.le) (hx.2.le.trans hu0)
      exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg h1 h2.le) h3.le)

lemma log_lam_u (hv : a ≤ v) (hu : -v < u) (hu0 : u ≤ 0) :
    HasDerivAt (fun x => Real.log (T.lam x v)) (T.q u v * T.nu u v) u := by
  have h := (T.lam_pos u v hv hu.le hu0).ne'
  refine ((T.lam_u u v hv hu hu0).log h).congr_deriv ?_
  change T.q u v * T.lam u v * T.nu u v / T.lam u v = _
  field_simp

/-! ### Bounds from `Σ` along the ingoing rays -/

/-- `m ≤ K`, because `m` is nonincreasing along the ingoing rays. -/
lemma m_le (h : T.OnSigma ω K) (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : T.m u v ≤ K :=
  (m_anti_u T hv le_rfl hu hu0).trans (h.m_le v hv)

/-- `λ ≤ K`, because `λ` is nonincreasing along the ingoing rays. -/
lemma lam_le (h : T.OnSigma ω K) (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) : T.lam u v ≤ K :=
  (lam_anti_u T hv le_rfl hu hu0).trans (h.lam_le v hv)

/-- `q r² ≤ 20K/9`, from `m ≤ K` and `f ≥ 9/10`. -/
lemma q_le (h : T.OnSigma ω K) (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    T.q u v * T.r u v ^ 2 ≤ 20 * K / 9 := by
  have hK := h.hK
  have h1 := m_le T h hv hu hu0
  have h2 : 9 / 10 ≤ T.f u v := T.f_ge u v hv hu hu0
  rw [q_mul_sq T hv hu hu0, div_le_iff₀ (f_pos T hv hu hu0)]
  have h3 : 20 * K / 9 * (9 / 10) ≤ 20 * K / 9 * T.f u v :=
    mul_le_mul_of_nonneg_left h2 (by linarith)
  linarith

/-- `r ≥ 20 K³ ≥ 1` -/
lemma one_le_r (hK : 1 ≤ K) (hs : T.Start K N) (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0) :
    1 ≤ T.r u v := by
  have h1 := hs.r_ge u v hv hu hu0
  have h2 := K_le_cube hK
  linarith

/-- Growth of `r` along `Σ`: the derivative `λ - ν` is at least `2/K`. -/
lemma rS_growth (h : T.OnSigma ω K) (hv : a ≤ v) :
    T.r (-a) a + 2 / K * (v - a) ≤ T.r (-v) v := by
  have hc : ContinuousOn (fun t => T.r (-t) t) (Icc a v) :=
    (cont_rS T).mono (fun t ht => ht.1)
  have hd := le_of_deriv_nonneg (F := fun t => T.r (-t) t - 2 / K * t)
    (F' := fun t => (T.lam (-t) t - T.nu (-t) t) - 2 / K * 1) hv
    (hc.sub (continuousOn_const.mul continuousOn_id))
    (fun t ht => (h.r_deriv t ht.1).sub ((hasDerivAt_id t).const_mul (2 / K)))
    (fun t ht => by
      have h1 := h.lam_ge t ht.1.le
      have h2 := h.nu_ge t ht.1.le
      have h3 : 2 / K = 1 / K + 1 / K := by ring
      rw [h3]
      linarith)
  have hd' : T.r (-a) a - 2 / K * a ≤ T.r (-v) v - 2 / K * v := hd
  linarith

/-- Along `Σ` the radius grows at most linearly: `λ - ν ≤ 2K`. -/
lemma rS_le (h : T.OnSigma ω K) (hv : a ≤ v) :
    T.r (-v) v ≤ T.r (-a) a + 2 * K * (v - a) := by
  have hc : ContinuousOn (fun t => T.r (-t) t) (Icc a v) :=
    (cont_rS T).mono (fun t ht => ht.1)
  have hd := le_of_deriv_nonpos (F := fun t => T.r (-t) t - 2 * K * t)
    (F' := fun t => (T.lam (-t) t - T.nu (-t) t) - 2 * K * 1) hv
    (hc.sub (continuousOn_const.mul continuousOn_id))
    (fun t ht => (h.r_deriv t ht.1).sub ((hasDerivAt_id t).const_mul (2 * K)))
    (fun t ht => by
      have h1 := h.lam_le t ht.1.le
      have h2 := h.nu_le t ht.1.le
      linarith)
  have hd' : T.r (-v) v - 2 * K * v ≤ T.r (-a) a - 2 * K * a := hd
  linarith

/-- `r ≤ (N + 2K) v`, because `r` is nonincreasing along the ingoing rays. -/
lemma r_le (h : T.OnSigma ω K) (hs : T.Start K N) (hN : 1 ≤ N) (hv : a ≤ v) (hu : -v ≤ u)
    (hu0 : u ≤ 0) : T.r u v ≤ (N + 2 * K) * v := by
  have ha := T.ha
  have hK := h.hK
  have h1 : T.r u v ≤ T.r (-v) v := r_le_u T hv le_rfl hu hu0
  have h2 := rS_le T h hv
  have h3 := hs.rS_le
  have h4 : 0 ≤ N * (v - 1) := mul_nonneg (by linarith) (by linarith)
  have h5 : 0 ≤ K * a := mul_nonneg (by linarith) (by linarith)
  linarith

/-! ### `ν` along the outgoing cones -/

/-- `-ν (1 + c/r)`, `c = 40K/9`, is nonincreasing along the cones, because `q r² ≤ 20K/9` and
`c/r ≤ 1`. -/
lemma nu_mono (h : T.OnSigma ω K) (hs : T.Start K N) {v0 : ℝ} (hv0 : a ≤ v0) (hu : -v0 ≤ u)
    (hu0 : u ≤ 0) (hvv : v0 ≤ v) :
    -T.nu u v ≤ -T.nu u v0 * (1 + 40 * K / 9 * (T.r u v0)⁻¹) := by
  have hK := h.hK
  have hK0 : 0 < K := by linarith
  have hK3 := K_le_cube hK
  -- the points of the cone
  have hy1 : ∀ y, v0 ≤ y → a ≤ y := fun y hy => hv0.trans hy
  have hy2 : ∀ y, v0 ≤ y → -y ≤ u := fun y hy => by linarith
  have hrpos : ∀ y, v0 ≤ y → 0 < T.r u y := fun y hy => T.r_pos u y (hy1 y hy) (hy2 y hy) hu0
  have hcr : ∀ y, v0 ≤ y → 40 * K / 9 * (T.r u y)⁻¹ ≤ 1 := fun y hy => by
    rw [← div_eq_mul_inv, div_le_one (hrpos y hy)]
    linarith [hs.r_ge u y (hy1 y hy) (hy2 y hy) hu0]
  have hc : ContinuousOn (fun y => -T.nu u y * (1 + 40 * K / 9 * (T.r u y)⁻¹)) (Icc v0 v) := by
    have h1 : ContinuousOn (fun y => T.nu u y) (Icc v0 v) :=
      (contOn_v T.cont_nu hv0 hu hu0).mono (fun _ hy => hy.1)
    have h2 : ContinuousOn (fun y => T.r u y) (Icc v0 v) :=
      (contOn_v T.cont_r hv0 hu hu0).mono (fun _ hy => hy.1)
    exact h1.neg.mul (continuousOn_const.add (continuousOn_const.mul
      (h2.inv₀ (fun y hy => (hrpos y hy.1).ne'))))
  have key := le_of_deriv_nonpos
    (F := fun y => -T.nu u y * (1 + 40 * K / 9 * (T.r u y)⁻¹))
    (F' := fun y => -(T.q u y * T.lam u y * T.nu u y) * (1 + 40 * K / 9 * (T.r u y)⁻¹) +
      -T.nu u y * (40 * K / 9 * (-T.lam u y / T.r u y ^ 2))) hvv hc
    (fun y hy => by
      have h1 := hy1 y hy.1.le
      have h2 : -y < u := by linarith [hy.1]
      exact ((T.nu_v u y h1 h2 hu0).neg).mul
        ((((T.r_v u y h1 h2 hu0).inv (hrpos y hy.1.le).ne').const_mul (40 * K / 9)).const_add 1))
    (fun y hy => by
      have h1 := hy1 y hy.1.le
      have h2 := hy2 y hy.1.le
      have hrp := hrpos y hy.1.le
      have hn : 0 < -T.nu u y := by linarith [T.nu_neg u y h1 h2 hu0]
      have hl := T.lam_pos u y h1 h2 hu0
      have hq0 := q_nonneg T h1 h2 hu0
      have hq := q_le T h h1 h2 hu0
      have hc1 := hcr y hy.1.le
      have e : -(T.q u y * T.lam u y * T.nu u y) * (1 + 40 * K / 9 * (T.r u y)⁻¹) +
          -T.nu u y * (40 * K / 9 * (-T.lam u y / T.r u y ^ 2)) =
          -T.nu u y * T.lam u y / T.r u y ^ 2 *
            (T.q u y * T.r u y ^ 2 * (1 + 40 * K / 9 * (T.r u y)⁻¹) - 40 * K / 9) := by
        field_simp
        ring
      rw [e]
      refine mul_nonpos_of_nonneg_of_nonpos (by positivity) ?_
      have h3 : 0 ≤ T.q u y * T.r u y ^ 2 := by positivity
      have h4 : T.q u y * T.r u y ^ 2 * (1 + 40 * K / 9 * (T.r u y)⁻¹) ≤
          T.q u y * T.r u y ^ 2 * 2 := mul_le_mul_of_nonneg_left (by linarith) h3
      linarith)
  have key' : -T.nu u v * (1 + 40 * K / 9 * (T.r u v)⁻¹) ≤
      -T.nu u v0 * (1 + 40 * K / 9 * (T.r u v0)⁻¹) := key
  refine le_trans ?_ key'
  have h1 : 0 < -T.nu u v := by linarith [T.nu_neg u v (hy1 v hvv) (hy2 v hvv) hu0]
  have h2 := hrpos v hvv
  have h3 : 0 ≤ 40 * K / 9 * (T.r u v)⁻¹ := by positivity
  exact le_mul_of_one_le_right h1.le (by linarith)

/-- On a cone that starts on `Σ`, `-ν` grows by at most `2/(9K)`. -/
lemma nu_growth (h : T.OnSigma ω K) (hs : T.Start K N) (hu : u ≤ -a) (huv : -u ≤ v) :
    -T.nu u v ≤ -T.nu u (-u) + 2 / (9 * K) := by
  have ha := T.ha
  have hK := h.hK
  have hK0 : 0 < K := by linarith
  have hu1 : a ≤ -u := by linarith
  have hu2 : -(-u) ≤ u := by linarith
  have hu0 : u ≤ 0 := by linarith
  have h1 := nu_mono T h hs hu1 hu2 hu0 huv
  have h2 : -T.nu u (-u) ≤ K := by
    have := h.nu_le (-u) hu1
    rwa [neg_neg] at this
  have h3 := T.r_pos u (-u) hu1 hu2 hu0
  have h4 : (T.r u (-u))⁻¹ ≤ (20 * K ^ 3)⁻¹ :=
    inv_anti₀ (by positivity) (hs.r_ge u (-u) hu1 hu2 hu0)
  have h5 : 0 ≤ (T.r u (-u))⁻¹ := (inv_pos.2 h3).le
  have h6 : -T.nu u (-u) * (40 * K / 9 * (T.r u (-u))⁻¹) ≤ 2 / (9 * K) := by
    calc -T.nu u (-u) * (40 * K / 9 * (T.r u (-u))⁻¹)
        ≤ K * (40 * K / 9 * (20 * K ^ 3)⁻¹) := by gcongr
      _ = 2 / (9 * K) := by
        field_simp
        ring
  linarith

/-- On a cone that starts on the past boundary `{v = a}`, `-ν` at most doubles. -/
lemma nu_le_near (h : T.OnSigma ω K) (hs : T.Start K N) (hv : a ≤ v) (hu : -a ≤ u)
    (hu0 : u ≤ 0) : -T.nu u v ≤ 2 * N := by
  have h1 := nu_mono T h hs le_rfl hu hu0 hv
  have h2 := hs.nu_le u hu hu0
  have h3 : 40 * K / 9 * (T.r u a)⁻¹ ≤ 1 := by
    rw [← div_eq_mul_inv, div_le_one (T.r_pos u a le_rfl hu hu0)]
    linarith [hs.r_ge u a le_rfl hu hu0, K_le_cube h.hK, h.hK]
  have h4 : 0 < -T.nu u a := by linarith [T.nu_neg u a le_rfl hu hu0]
  have h5 : -T.nu u a * (1 + 40 * K / 9 * (T.r u a)⁻¹) ≤ -T.nu u a * 2 :=
    mul_le_mul_of_nonneg_left (by linarith) h4.le
  linarith

/-- `-ν` is bounded on the whole region. -/
lemma nu_le (h : T.OnSigma ω K) (hs : T.Start K N) (hN : 1 ≤ N) (hv : a ≤ v) (hu : -v ≤ u)
    (hu0 : u ≤ 0) : -T.nu u v ≤ K + 1 + 2 * N := by
  have hK := h.hK
  rcases le_total u (-a) with hc | hc
  · have h1 := nu_growth T h hs hc (by linarith : -u ≤ v)
    have h2 := h.nu_le (-u) (by linarith)
    rw [neg_neg] at h2
    have h3 : 2 / (9 * K) ≤ 1 := by
      rw [div_le_one (by linarith)]
      linarith
    linarith
  · have h1 := nu_le_near T h hs hv hc hu0
    linarith

/-! ### The lower bound for `r` -/

/-- Growth of `r` along the ingoing rays, measured from `Σ`. -/
lemma r_growth (h : T.OnSigma ω K) (hs : T.Start K N) (hu : -v ≤ u) (hus : u ≤ -a) :
    T.r u (-u) + (u + v) / (2 * K) ≤ T.r u v := by
  have ha := T.ha
  have hK := h.hK
  have hK0 : 0 < K := by linarith
  have hv : a ≤ v := by linarith
  have hc : ContinuousOn (fun x => T.r x v - T.r x (-x) - 1 / (2 * K) * x) (Icc (-v) u) := by
    have h1 : ContinuousOn (fun x => T.r x v) (Icc (-v) u) :=
      (contOn_u T.cont_r hv).mono (fun x hx => ⟨hx.1, by linarith [hx.2]⟩)
    have h2 : ContinuousOn (fun x => T.r x (-x)) (Icc (-v) u) :=
      T.cont_r.comp (f := fun x : ℝ => ((x, -x) : ℝ × ℝ))
        (continuous_id.prodMk continuous_neg).continuousOn (fun x hx =>
          ⟨by show a ≤ -x; linarith [hx.2], by show -(-x) ≤ x; linarith,
            by show x ≤ 0; linarith [hx.2]⟩)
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
      have hx1 : a ≤ -x := by linarith [hx.2]
      have h1 := nu_growth T h hs (by linarith : x ≤ -a) (by linarith [hx.1] : -x ≤ v)
      have h2 := h.lam_ge (-x) hx1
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

/-- The radius on the cones that start on `Σ`: `r ≥ (v - a)/(2K)`, and `r ≥ 1`. -/
lemma r_ge_far (h : T.OnSigma ω K) (hs : T.Start K N) (hu : -v ≤ u) (hus : u ≤ -a) :
    v ≤ (2 * K + a) * T.r u v := by
  have ha := T.ha
  have hK := h.hK
  have hK0 : 0 < K := by linarith
  have h1 := r_growth T h hs hu hus
  have h2 := rS_growth T h (by linarith : a ≤ -u)
  rw [neg_neg] at h2
  have h3 : 0 < T.r (-a) a := T.r_pos (-a) a le_rfl le_rfl (by linarith)
  have h4 : (-u - a) / (2 * K) ≤ 2 / K * (-u - a) := by
    have h5 : 0 ≤ (-u - a) / (2 * K) := div_nonneg (by linarith) (by linarith)
    have h6 : 2 / K * (-u - a) = 4 * ((-u - a) / (2 * K)) := by
      field_simp
      ring
    linarith
  have h5 : (v - a) / (2 * K) ≤ T.r u v := by
    have h6 : (v - a) / (2 * K) = (-u - a) / (2 * K) + (u + v) / (2 * K) := by ring
    linarith
  rw [div_le_iff₀ (by linarith)] at h5
  have h6 : 1 ≤ T.r u v := one_le_r T hK hs (by linarith) hu (by linarith)
  have h7 : a ≤ a * T.r u v := le_mul_of_one_le_right (by linarith) h6
  linarith

/-- The radius on the cones that start on `{v = a}`: along the ingoing ray from `u = -a` it
decreases by at most `2 N a`, and `r ≥ 1`. -/
lemma r_ge_near (h : T.OnSigma ω K) (hs : T.Start K N) (hN : 1 ≤ N) (hv : a ≤ v) (hu : -a ≤ u)
    (hu0 : u ≤ 0) : v ≤ (2 * K + a) * (1 + 2 * N * a) * T.r u v := by
  have ha := T.ha
  have hK := h.hK
  have hc : ContinuousOn (fun x => T.r x v) (Icc (-a) u) :=
    (contOn_u T.cont_r hv).mono (fun x hx => ⟨by linarith [hx.1], hx.2.trans hu0⟩)
  have h1 := le_of_deriv_nonneg (F := fun x => T.r x v + 2 * N * x)
    (F' := fun x => T.nu x v + 2 * N * 1) hu
    (hc.add (continuousOn_const.mul continuousOn_id))
    (fun x hx => (T.r_u x v hv (by linarith [hx.1]) (hx.2.le.trans hu0)).add
      ((hasDerivAt_id x).const_mul (2 * N)))
    (fun x hx => by linarith [nu_le_near T h hs hv hx.1.le (hx.2.le.trans hu0)])
  have h1' : T.r (-a) v + 2 * N * -a ≤ T.r u v + 2 * N * u := h1
  have h2 : 0 ≤ N * (-u) := mul_nonneg (by linarith) (by linarith)
  have h3 : T.r (-a) v ≤ T.r u v + 2 * N * a := by linarith
  have h4 := r_ge_far T h hs (by linarith : -v ≤ -a) le_rfl
  have h5 : 0 ≤ 2 * N * a := mul_nonneg (by linarith) (by linarith)
  have h6 : 2 * N * a ≤ 2 * N * a * T.r u v :=
    le_mul_of_one_le_right h5 (one_le_r T hK hs hv (by linarith) hu0)
  calc v ≤ (2 * K + a) * T.r (-a) v := h4
    _ ≤ (2 * K + a) * ((1 + 2 * N * a) * T.r u v) :=
        mul_le_mul_of_nonneg_left (by linarith) (by linarith)
    _ = (2 * K + a) * (1 + 2 * N * a) * T.r u v := by ring

/-- `v ≤ C_r r` on the whole region. -/
lemma r_ge (h : T.OnSigma ω K) (hs : T.Start K N) (hN : 1 ≤ N) (hv : a ≤ v) (hu : -v ≤ u)
    (hu0 : u ≤ 0) : v ≤ (2 * K + a) * (1 + 2 * N * a) * T.r u v := by
  have ha := T.ha
  have hK := h.hK
  rcases le_total u (-a) with hc | hc
  · have h1 := r_ge_far T h hs hu hc
    have h2 : 0 ≤ (2 * K + a) * T.r u v :=
      mul_nonneg (by linarith) (T.r_pos u v hv hu hu0).le
    have h3 : 0 ≤ 2 * N * a := mul_nonneg (by linarith) (by linarith)
    have h4 : 0 ≤ 2 * N * a * ((2 * K + a) * T.r u v) := mul_nonneg h3 h2
    linarith
  · exact r_ge_near T h hs hN hv hc hu0

/-! ### The lower bound for `λ` -/

/-- `q (-ν) ≤ (20K/9) C_r² C_ν / v²`. -/
lemma q_nu_le (h : T.OnSigma ω K) {Cr Cn : ℝ} (hv : a ≤ v) (hu : -v ≤ u) (hu0 : u ≤ 0)
    (hr : v ≤ Cr * T.r u v) (hn : -T.nu u v ≤ Cn) :
    T.q u v * (-T.nu u v) ≤ 20 * K / 9 * Cr ^ 2 * Cn / v ^ 2 := by
  have hv0 : 0 < v := by linarith [T.ha]
  have hK0 : 0 ≤ K := by linarith [h.hK]
  have h1 : v ^ 2 ≤ Cr ^ 2 * T.r u v ^ 2 := by
    rw [← mul_pow]
    exact pow_le_pow_left₀ hv0.le hr 2
  have h2 : T.q u v * v ^ 2 ≤ 20 * K / 9 * Cr ^ 2 := by
    calc T.q u v * v ^ 2 ≤ T.q u v * (Cr ^ 2 * T.r u v ^ 2) :=
          mul_le_mul_of_nonneg_left h1 (q_nonneg T hv hu hu0)
      _ = T.q u v * T.r u v ^ 2 * Cr ^ 2 := by ring
      _ ≤ 20 * K / 9 * Cr ^ 2 :=
          mul_le_mul_of_nonneg_right (q_le T h hv hu hu0) (sq_nonneg _)
  have h3 : 0 ≤ -T.nu u v := by linarith [T.nu_neg u v hv hu hu0]
  have h4 : 0 ≤ 20 * K / 9 * Cr ^ 2 := by positivity
  rw [le_div_iff₀ (pow_pos hv0 2)]
  calc T.q u v * (-T.nu u v) * v ^ 2 = T.q u v * v ^ 2 * (-T.nu u v) := by ring
    _ ≤ 20 * K / 9 * Cr ^ 2 * Cn := mul_le_mul h2 hn h3 h4

/-- Integration of `∂_u log λ = q ν` along a ray of length at most `v`. -/
lemma log_lam_ge {A : ℝ} (hv : a ≤ v) (hA : 0 ≤ A)
    (hq : ∀ x, -v ≤ x → x ≤ 0 → T.q x v * (-T.nu x v) ≤ A / v ^ 2)
    (hu : -v ≤ u) (hu0 : u ≤ 0) :
    Real.log (T.lam (-v) v) - A ≤ Real.log (T.lam u v) := by
  have hv1 : 1 ≤ v := T.ha.trans hv
  have hc : ContinuousOn (fun x => Real.log (T.lam x v)) (Icc (-v) u) := by
    have h1 : ContinuousOn (fun x => T.lam x v) (Icc (-v) u) :=
      (contOn_u T.cont_lam hv).mono (fun x hx => ⟨hx.1, hx.2.trans hu0⟩)
    exact h1.log (fun x hx => (T.lam_pos x v hv hx.1 (hx.2.trans hu0)).ne')
  obtain ⟨B, hB⟩ : ∃ B : ℝ, B = A / v ^ 2 := ⟨_, rfl⟩
  have hB0 : 0 ≤ B := by rw [hB]; positivity
  have hBv : B * v ≤ A := by
    have e1 : B * v = A / v := by rw [hB]; field_simp
    rw [e1]
    exact div_le_self hA hv1
  rw [← hB] at hq
  have h1 := le_of_deriv_nonneg (F := fun x => Real.log (T.lam x v) + B * x)
    (F' := fun x => T.q x v * T.nu x v + B * 1) hu
    (hc.add (continuousOn_const.mul continuousOn_id))
    (fun x hx => (log_lam_u T hv hx.1 (hx.2.le.trans hu0)).add
      ((hasDerivAt_id x).const_mul B))
    (fun x hx => by linarith [hq x hx.1.le (hx.2.le.trans hu0)])
  have h1' : Real.log (T.lam (-v) v) + B * -v ≤ Real.log (T.lam u v) + B * u := h1
  have h2 : 0 ≤ B * (-u) := mul_nonneg hB0 (by linarith)
  linarith

/-- The lower bound for `λ`: on `Σ` we have `λ ≥ 1/K`, and `log λ` changes by at most
`(20K/9) C_r² C_ν` on the ray. -/
lemma lam_ge_of (h : T.OnSigma ω K) {Cr Cn : ℝ} (hv : a ≤ v) (hCn : 0 ≤ Cn)
    (hr : ∀ x, -v ≤ x → x ≤ 0 → v ≤ Cr * T.r x v)
    (hn : ∀ x, -v ≤ x → x ≤ 0 → -T.nu x v ≤ Cn)
    (hu : -v ≤ u) (hu0 : u ≤ 0) :
    1 ≤ K * Real.exp (20 * K / 9 * Cr ^ 2 * Cn) * T.lam u v := by
  have hK0 : 0 < K := by linarith [h.hK]
  have hA0 : 0 ≤ 20 * K / 9 * Cr ^ 2 * Cn := by positivity
  have h1 := log_lam_ge T hv hA0
    (fun x hx hx0 => q_nu_le T h hv hx hx0 (hr x hx hx0) (hn x hx hx0)) hu hu0
  have h2 : -Real.log K ≤ Real.log (T.lam (-v) v) := by
    rw [← Real.log_inv, ← one_div]
    exact Real.log_le_log (one_div_pos.2 hK0) (h.lam_ge v hv)
  have hlp : 0 < T.lam u v := T.lam_pos u v hv hu hu0
  obtain ⟨A, hA⟩ : ∃ A : ℝ, A = 20 * K / 9 * Cr ^ 2 * Cn := ⟨_, rfl⟩
  rw [← hA] at h1 ⊢
  have h3 : 0 < K * Real.exp A := mul_pos hK0 (Real.exp_pos A)
  have h4 : 0 ≤ Real.log (K * Real.exp A * T.lam u v) := by
    rw [Real.log_mul h3.ne' hlp.ne', Real.log_mul hK0.ne' (Real.exp_pos A).ne', Real.log_exp]
    linarith
  exact (Real.log_nonneg_iff (mul_pos h3 hlp)).1 h4

end FarEBounds

theorem farE_bounds {a ω K N : ℝ} (ha : 1 ≤ a) (hK : 1 ≤ K) (hN : 1 ≤ N) :
    ∃ C, 1 ≤ C ∧ ∀ T : FarE a, T.OnSigma ω K → T.Start K N → T.Bounds C := by
  have ha0 : 0 ≤ a := by linarith
  have hK0 : 0 ≤ K := by linarith
  have hN0 : 0 ≤ N := by linarith
  -- the constants, chosen before the solution
  obtain ⟨Cn, hCn⟩ : ∃ Cn : ℝ, Cn = K + 1 + 2 * N := ⟨_, rfl⟩
  obtain ⟨Cr, hCr⟩ : ∃ Cr : ℝ, Cr = (2 * K + a) * (1 + 2 * N * a) := ⟨_, rfl⟩
  obtain ⟨CR, hCR⟩ : ∃ CR : ℝ, CR = N + 2 * K := ⟨_, rfl⟩
  obtain ⟨Cl, hCl⟩ : ∃ Cl : ℝ, Cl = K * Real.exp (20 * K / 9 * Cr ^ 2 * Cn) := ⟨_, rfl⟩
  have pCn : 0 ≤ Cn := by linarith
  have pCr : 0 ≤ Cr := by rw [hCr]; positivity
  have pCR : 0 ≤ CR := by linarith
  have pCl : 0 ≤ Cl := by rw [hCl]; positivity
  have hC : 1 ≤ Cn + Cr + CR + Cl + K := by linarith
  refine ⟨Cn + Cr + CR + Cl + K, hC, fun T h hs => ?_⟩
  -- the bounds with single constants
  have bn : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → -T.nu u v ≤ Cn := fun u v hv hu hu0 => by
    rw [hCn]
    exact FarEBounds.nu_le T h hs hN hv hu hu0
  have br : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → v ≤ Cr * T.r u v := fun u v hv hu hu0 => by
    rw [hCr]
    exact FarEBounds.r_ge T h hs hN hv hu hu0
  have bR : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → T.r u v ≤ CR * v := fun u v hv hu hu0 => by
    rw [hCR]
    exact FarEBounds.r_le T h hs hN hv hu hu0
  have bl : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → 1 ≤ Cl * T.lam u v := fun u v hv hu hu0 => by
    rw [hCl]
    exact FarEBounds.lam_ge_of T h hv pCn (fun x hx hx0 => br x v hv hx hx0)
      (fun x hx hx0 => bn x v hv hx hx0) hu hu0
  -- one constant for everything
  exact
    { hC := hC
      r_ge := fun u v hv hu hu0 => (br u v hv hu hu0).trans
        (mul_le_mul_of_nonneg_right (by linarith) (T.r_pos u v hv hu hu0).le)
      r_le := fun u v hv hu hu0 => (bR u v hv hu hu0).trans
        (mul_le_mul_of_nonneg_right (by linarith) (by linarith))
      lam_ge := fun u v hv hu hu0 => (bl u v hv hu hu0).trans
        (mul_le_mul_of_nonneg_right (by linarith) (T.lam_pos u v hv hu hu0).le)
      lam_le := fun u v hv hu hu0 => by
        have h1 := FarEBounds.lam_le T h hv hu hu0
        linarith
      nu_le := fun u v hv hu hu0 => by
        have h1 := bn u v hv hu hu0
        linarith
      m_le := fun u v hv hu hu0 => by
        have h1 := FarEBounds.m_le T h hv hu hu0
        linarith }

end ScalarCollapse
