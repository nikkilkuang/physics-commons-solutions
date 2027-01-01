import ScalarCollapse.Cauchy
import ScalarCollapse.Calc

/-!
# Basic facts about developments of Cauchy data

Continuity along lines, the monotone quantities `r ∂_u r`, `r ∂_v r`, `Ω⁻² ∂_u r`, `Ω⁻² ∂_v r`,
the derivatives of `m` and `α`, the sign of `∂_u r`, and derivatives along `Σ`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-- Mean value inequality with a linear comparison function. -/
lemma step_bound {F F' : ℝ → ℝ} {a b c ε : ℝ} (hab : a ≤ b) (hc : ContinuousOn F (Icc a b))
    (hd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x) (h : ∀ x ∈ Ioo a b, |F' x - c| ≤ ε) :
    |F b - F a - c * (b - a)| ≤ ε * (b - a) := by
  have hl : ∀ k : ℝ, ContinuousOn (fun x : ℝ => k * x) (Icc a b) := fun k =>
    (continuous_const.mul continuous_id).continuousOn
  have hdl : ∀ k x : ℝ, HasDerivAt (fun x : ℝ => k * x) k x := fun k x =>
    ((hasDerivAt_id x).const_mul k).congr_deriv (mul_one k)
  have := abs_sub_le_of_deriv_le (F := fun x => F x - c * x) (F' := fun x => F' x - c)
    (G := fun x => ε * x) (G' := fun _ => ε) hab (hc.sub (hl c)) (hl ε)
    (fun x hx => (hd x hx).sub (hdl c x)) (fun x _ => hdl ε x) h
  have e1 : F b - F a - c * (b - a) = F b - c * b - (F a - c * a) := by ring
  have e2 : ε * (b - a) = ε * b - ε * a := by ring
  rw [e1, e2]
  exact this

/-- The derivative along `Σ` of a function that is `C¹` on `E` up to the boundary. -/
lemma C1E.along {F Fu Fv : ℝ → ℝ → ℝ} (hF : C1E E F Fu Fv) {s : ℝ} (hs : 0 < s) :
    HasDerivAt (fun t => F (-t) t) (Fv (-s) s - Fu (-s) s) s := by
  have hsE : ((-s, s) : ℝ × ℝ) ∈ E := ⟨by show 0 ≤ -s + s; linarith, by show -s ≤ s; linarith⟩
  rw [hasDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  -- a neighbourhood on which `Fu`, `Fv` are close to their values at `(-s, s)`
  obtain ⟨δ1, hδ1, h1⟩ := Metric.tendsto_nhdsWithin_nhds.1 (hF.cont_u _ hsE) (ε / 2) (by linarith)
  obtain ⟨δ2, hδ2, h2⟩ := Metric.tendsto_nhdsWithin_nhds.1 (hF.cont_v _ hsE) (ε / 2) (by linarith)
  obtain ⟨δ, hδ⟩ : ∃ δ, δ = min (min δ1 δ2) s := ⟨_, rfl⟩
  have hδ0 : 0 < δ := by rw [hδ]; exact lt_min (lt_min hδ1 hδ2) hs
  have hd1 : δ ≤ δ1 := by rw [hδ]; exact (min_le_left _ _).trans (min_le_left _ _)
  have hd2 : δ ≤ δ2 := by rw [hδ]; exact (min_le_left _ _).trans (min_le_right _ _)
  have hd3 : δ ≤ s := by rw [hδ]; exact min_le_right _ _
  have hdist : ∀ x y, |x - -s| < δ → |y - s| < δ → dist ((x, y) : ℝ × ℝ) (-s, s) < δ := by
    intro x y hx hy
    rw [Prod.dist_eq]
    exact max_lt (by rwa [Real.dist_eq]) (by rwa [Real.dist_eq])
  -- a step in `v` at `u = -p`, and a step in `u` at `v = q`
  have key : ∀ p q, 0 < p → p ≤ q → |p - s| < δ → |q - s| < δ →
      |F (-q) q - F (-p) p - (Fv (-s) s - Fu (-s) s) * (q - p)| ≤ ε * (q - p) := by
    intro p q hp hpq hpδ hqδ
    have hpp := abs_lt.1 hpδ
    have hqq := abs_lt.1 hqδ
    have m1 : ∀ y, p ≤ y → ((-p, y) : ℝ × ℝ) ∈ E := fun y hy =>
      ⟨by show 0 ≤ -p + y; linarith, by show -p ≤ y; linarith⟩
    have m2 : ∀ x, -q ≤ x → x ≤ -p → ((x, q) : ℝ × ℝ) ∈ E := fun x hx hx' =>
      ⟨by show 0 ≤ x + q; linarith, by show x ≤ q; linarith⟩
    have c1 : ContinuousOn (fun y => F (-p) y) (Icc p q) :=
      hF.cont.comp (f := fun y : ℝ => ((-p, y) : ℝ × ℝ))
        (continuous_const.prodMk continuous_id).continuousOn (fun y hy => m1 y hy.1)
    have c2 : ContinuousOn (fun x => F x q) (Icc (-q) (-p)) :=
      hF.cont.comp (f := fun x : ℝ => ((x, q) : ℝ × ℝ))
        (continuous_id.prodMk continuous_const).continuousOn (fun x hx => m2 x hx.1 hx.2)
    have e1 : |F (-p) q - F (-p) p - Fv (-s) s * (q - p)| ≤ ε / 2 * (q - p) := by
      refine step_bound hpq c1 (fun y hy => hF.deriv_v (-p) y (m1 y hy.1.le) (by linarith [hy.1])
        (by linarith [hy.1])) (fun y hy => ?_)
      have h3 := h2 (x := (-p, y)) (m1 y hy.1.le) ((hdist _ _
        (by rw [abs_lt]; constructor <;> linarith)
        (by rw [abs_lt]; constructor <;> linarith [hy.1, hy.2])).trans_le hd2)
      rw [Real.dist_eq] at h3
      exact h3.le
    have e2 : |F (-p) q - F (-q) q - Fu (-s) s * (-p - -q)| ≤ ε / 2 * (-p - -q) := by
      refine step_bound (F := fun x => F x q) (F' := fun x => Fu x q) (by linarith) c2
        (fun x hx => hF.deriv_u x q (m2 x hx.1.le hx.2.le) (by linarith [hx.1])
        (by linarith [hx.2])) (fun x hx => ?_)
      have h3 := h1 (x := (x, q)) (m2 x hx.1.le hx.2.le) ((hdist _ _
        (by rw [abs_lt]; constructor <;> linarith [hx.1, hx.2])
        (by rw [abs_lt]; constructor <;> linarith)).trans_le hd1)
      rw [Real.dist_eq] at h3
      exact h3.le
    have e3 : F (-q) q - F (-p) p - (Fv (-s) s - Fu (-s) s) * (q - p) =
        (F (-p) q - F (-p) p - Fv (-s) s * (q - p)) -
        (F (-p) q - F (-q) q - Fu (-s) s * (-p - -q)) := by ring
    rw [e3]
    refine (abs_sub _ _).trans ?_
    linarith
  filter_upwards [Metric.ball_mem_nhds s hδ0] with t ht
  rw [Metric.mem_ball, Real.dist_eq] at ht
  have ht' := abs_lt.1 ht
  have hss : |s - s| < δ := by rw [sub_self, abs_zero]; exact hδ0
  simp only [Real.norm_eq_abs, smul_eq_mul]
  rcases le_total s t with h | h
  · have := key s t hs h hss ht
    rw [abs_of_nonneg (by linarith : 0 ≤ t - s)]
    have e : F (-t) t - F (-s) s - (t - s) * (Fv (-s) s - Fu (-s) s) =
        F (-t) t - F (-s) s - (Fv (-s) s - Fu (-s) s) * (t - s) := by ring
    rw [e]
    exact this
  · have := key t s (by linarith) h ht hss
    rw [abs_of_nonpos (by linarith : t - s ≤ 0)]
    have e : F (-t) t - F (-s) s - (t - s) * (Fv (-s) s - Fu (-s) s) =
        -(F (-s) s - F (-t) t - (Fv (-s) s - Fu (-s) s) * (s - t)) := by ring
    rw [e, abs_neg]
    have e' : ε * -(t - s) = ε * (s - t) := by ring
    rw [e']
    exact this

namespace CauchyDev

variable (S : CauchyDev) {u v : ℝ}

/-! ### Lines in the domain -/

lemma mem_v {v0 y : ℝ} (h : (u, v) ∈ S.D) (h0 : 0 ≤ u + v0) (huv0 : u ≤ v0) (hy : y ∈ Icc v0 v) :
    (u, y) ∈ S.D :=
  S.D_past u v u y h ⟨by show 0 ≤ u + y; linarith [hy.1], huv0.trans hy.1⟩ le_rfl hy.2

lemma mem_u {u0 x : ℝ} (h : (u, v) ∈ S.D) (h0 : 0 ≤ u0 + v) (hx : x ∈ Icc u0 u) :
    (x, v) ∈ S.D :=
  S.D_past u v x v h ⟨by show 0 ≤ x + v; linarith [hx.1], hx.2.trans (S.D_sub h).2⟩ hx.2 le_rfl

lemma cont_line_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {v0 : ℝ}
    (h : (u, v) ∈ S.D) (h0 : 0 ≤ u + v0) (huv0 : u ≤ v0) :
    ContinuousOn (fun y => F u y) (Icc v0 v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hy => S.mem_v h h0 huv0 hy)

lemma cont_line_u {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u0 : ℝ}
    (h : (u, v) ∈ S.D) (h0 : 0 ≤ u0 + v) : ContinuousOn (fun x => F x v) (Icc u0 u) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn (fun _ hx => S.mem_u h h0 hx)

/-! ### Monotone quantities (no sign is needed) -/

/-- `∂_v (r ∂_u r) = -Ω²/4` -/
lemma rnu_v (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) :
    HasDerivAt (fun y => S.r u y * S.nu u y) (-S.Om u v / 4) v := by
  refine ((S.r_C1.deriv_v u v h h0 huv).mul (S.nu_C1.deriv_v u v h h0 huv)).congr_deriv ?_
  linarith [S.eq_uv u v h]

/-- `∂_u (r ∂_v r) = -Ω²/4` -/
lemma rlam_u (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) :
    HasDerivAt (fun x => S.r x v * S.lam x v) (-S.Om u v / 4) u := by
  refine ((S.r_C1.deriv_u u v h h0 huv).mul (S.lam_C1.deriv_u u v h h0 huv)).congr_deriv ?_
  linarith [S.eq_uv u v h]

/-- Raychaudhuri: `∂_v (Ω⁻² ∂_v r) = - r Ω⁻² (∂_v φ)²` -/
lemma lamOm_v (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) :
    HasDerivAt (fun y => S.lam u y / S.Om u y) (-(S.r u v * S.φv u v ^ 2 / S.Om u v)) v := by
  have hO := (S.Om_pos u v h).ne'
  refine ((S.lam_C1.deriv_v u v h h0 huv).div (S.Om_C1.deriv_v u v h h0 huv) hO).congr_deriv ?_
  rw [S.eq_vv u v h]
  field_simp

/-- Raychaudhuri: `∂_u (Ω⁻² ∂_u r) = - r Ω⁻² (∂_u φ)²` -/
lemma nuOm_u (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) :
    HasDerivAt (fun x => S.nu x v / S.Om x v) (-(S.r u v * S.φu u v ^ 2 / S.Om u v)) u := by
  have hO := (S.Om_pos u v h).ne'
  refine ((S.nu_C1.deriv_u u v h h0 huv).div (S.Om_C1.deriv_u u v h h0 huv) hO).congr_deriv ?_
  rw [S.eq_uu u v h]
  field_simp

/-- On the centre `∂_u r ∂_v r = -Ω²/4`. -/
lemma lam_mul_nu_centre (h : (u, u) ∈ S.D) : S.lam u u * S.nu u u = -S.Om u u / 4 := by
  have := S.eq_uv u u h
  rwa [S.r_centre u h, zero_mul, zero_add] at this

/-- `∂_u r < 0` to the future of the outgoing cone from the centre of `Σ`. -/
lemma nu_neg_of_nonneg (hl : ∀ u v, (u, v) ∈ S.D → 0 < S.lam u v) (h : (u, v) ∈ S.D)
    (hu : 0 ≤ u) : S.nu u v < 0 := by
  have huv : u ≤ v := (S.D_sub h).2
  have hc : (u, u) ∈ S.D := S.mem_v (v0 := u) h (by linarith) le_rfl ⟨le_rfl, huv⟩
  rcases huv.eq_or_lt with h' | h'
  · subst h'
    have h1 := S.lam_mul_nu_centre hc
    have h2 := hl u u hc
    have h3 := S.Om_pos u u hc
    by_contra h4
    push Not at h4
    have := mul_nonneg h2.le h4
    linarith
  · have h1 := lt_of_deriv_pos (F := fun y => -(S.r u y * S.nu u y)) (F' := fun y => -(-S.Om u y / 4))
      h' ((S.cont_line_v S.r_C1.cont h (by linarith) le_rfl).mul
        (S.cont_line_v S.nu_C1.cont h (by linarith) le_rfl)).neg
      (fun y hy => (S.rnu_v (S.mem_v h (by linarith) le_rfl ⟨hy.1.le, hy.2.le⟩)
        (by linarith [hy.1]) hy.1).neg)
      (fun y hy => by
        have := S.Om_pos u y (S.mem_v (v0 := u) h (by linarith) le_rfl ⟨hy.1.le, hy.2.le⟩)
        linarith)
    have h2 := S.r_centre u hc
    have h3 := S.r_pos u v h h'
    simp only [h2, zero_mul, neg_zero] at h1
    by_contra h4
    push Not at h4
    have := mul_nonneg h3.le h4
    linarith

/-- If `∂_u r < 0` at the point of `Σ` on an ingoing ray, then on the whole ray. -/
lemma nu_neg_of_init (h : (u, v) ∈ S.D) (hn : S.nu (-v) v < 0) : S.nu u v < 0 := by
  have hE := S.D_sub h
  have h1 : -v ≤ u := by have : 0 ≤ u + v := hE.1; linarith
  have huv : u ≤ v := hE.2
  have h0 : (0 : ℝ) ≤ -v + v := by linarith
  have hmem : ∀ x ∈ Icc (-v) u, (x, v) ∈ S.D := fun x hx => S.mem_u h h0 hx
  have h2 := le_of_deriv_nonpos (F := fun x => S.nu x v / S.Om x v)
    (F' := fun x => -(S.r x v * S.φu x v ^ 2 / S.Om x v)) h1
    ((S.cont_line_u S.nu_C1.cont h h0).div (S.cont_line_u S.Om_C1.cont h h0)
      (fun x hx => (S.Om_pos x v (hmem x hx)).ne'))
    (fun x hx => S.nuOm_u (hmem x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1]) (hx.2.trans_le huv))
    (fun x hx => by
      have e1 := S.r_pos x v (hmem x ⟨hx.1.le, hx.2.le⟩) (hx.2.trans_le huv)
      have e2 := S.Om_pos x v (hmem x ⟨hx.1.le, hx.2.le⟩)
      have : 0 ≤ S.r x v * S.φu x v ^ 2 / S.Om x v := by positivity
      linarith)
  have h3 := S.Om_pos (-v) v (hmem _ ⟨le_rfl, h1⟩)
  have h4 := S.Om_pos u v h
  have h5 : S.nu (-v) v / S.Om (-v) v < 0 := div_neg_of_neg_of_pos hn h3
  have h6 : S.nu u v / S.Om u v < 0 := lt_of_le_of_lt h2 h5
  by_contra h7
  push Not at h7
  have := div_nonneg h7 h4.le
  linarith

/-! ### The mass and `α` -/

/-- `1 - 2m/r = -4 ∂_u r ∂_v r / Ω²` -/
lemma f_eq (hr : S.r u v ≠ 0) :
    1 - 2 * S.m u v / S.r u v = -(4 * S.lam u v * S.nu u v / S.Om u v) := by
  unfold m
  field_simp
  ring

lemma m_v (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) :
    HasDerivAt (fun y => S.m u y) (-(2 * S.r u v ^ 2 * S.nu u v * S.φv u v ^ 2 / S.Om u v)) v := by
  have hO := (S.Om_pos u v h).ne'
  -- `m = r/2 + 2 (λ/Ω²) (r ν)`
  have h1 := ((S.r_C1.deriv_v u v h h0 huv).div_const 2).add
    (((S.lamOm_v h h0 huv).mul (S.rnu_v h h0 huv)).const_mul 2)
  have h2 : (fun y => S.m u y) =
      fun y => S.r u y / 2 + 2 * (S.lam u y / S.Om u y * (S.r u y * S.nu u y)) := by
    funext y
    unfold m
    ring
  rw [h2]
  refine h1.congr_deriv ?_
  field_simp
  ring

lemma m_u (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) :
    HasDerivAt (fun x => S.m x v) (-(2 * S.r u v ^ 2 * S.lam u v * S.φu u v ^ 2 / S.Om u v)) u := by
  have hO := (S.Om_pos u v h).ne'
  have h1 := ((S.r_C1.deriv_u u v h h0 huv).div_const 2).add
    (((S.nuOm_u h h0 huv).mul (S.rlam_u h h0 huv)).const_mul 2)
  have h2 : (fun x => S.m x v) =
      fun x => S.r x v / 2 + 2 * (S.nu x v / S.Om x v * (S.r x v * S.lam x v)) := by
    funext x
    unfold m
    ring
  rw [h2]
  refine h1.congr_deriv ?_
  field_simp
  ring

lemma hasDerivAt_al_v (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hl : S.lam u v ≠ 0) :
    HasDerivAt (fun y => S.al u y) (S.al_v u v) v := by
  refine ((S.φ_C1.deriv_v u v h h0 huv).add (((S.r_C1.deriv_v u v h h0 huv).mul
    (S.φv_C1.deriv_v u v h h0 huv)).div (S.lam_C1.deriv_v u v h h0 huv) hl)).congr_deriv ?_
  simp only [Pi.mul_apply]
  unfold al_v
  field_simp
  ring

lemma hasDerivAt_al_u (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hl : S.lam u v ≠ 0) :
    HasDerivAt (fun x => S.al x v) (S.al_u u v) u := by
  refine ((S.φ_C1.deriv_u u v h h0 huv).add (((S.r_C1.deriv_u u v h h0 huv).mul
    (S.φv_C1.deriv_u u v h h0 huv)).div (S.lam_C1.deriv_u u v h h0 huv) hl)).congr_deriv ?_
  simp only [Pi.mul_apply]
  unfold al_u
  field_simp
  ring

/-- `∂_u α = - ∂_v φ (r ∂_u∂_v r)/(∂_v r)² = ∂_v φ (Ω²/4 + ∂_u r ∂_v r)/(∂_v r)²` -/
lemma al_u_eq (h : (u, v) ∈ S.D) (hl : S.lam u v ≠ 0) :
    S.al_u u v = S.φv u v * (S.Om u v / 4 + S.lam u v * S.nu u v) / S.lam u v ^ 2 := by
  have h1 : S.r u v * S.φuv u v = -(S.lam u v * S.φu u v) - S.nu u v * S.φv u v := by
    linarith [S.eq_φ u v h]
  have h2 : S.r u v * S.ruv u v = -S.Om u v / 4 - S.lam u v * S.nu u v := by
    linarith [S.eq_uv u v h]
  unfold al_u
  rw [h1, show S.r u v * S.φv u v * S.ruv u v = S.φv u v * (S.r u v * S.ruv u v) by ring, h2]
  field_simp
  ring

lemma m_C1E : C1E S.D S.m (fun u v => -(2 * S.r u v ^ 2 * S.lam u v * S.φu u v ^ 2 / S.Om u v))
    (fun u v => -(2 * S.r u v ^ 2 * S.nu u v * S.φv u v ^ 2 / S.Om u v)) := by
  have hO : ∀ p ∈ S.D, S.Om p.1 p.2 ≠ 0 := fun p hp => (S.Om_pos p.1 p.2 hp).ne'
  have c1 := S.r_C1.cont
  have c2 := S.lam_C1.cont
  have c3 := S.nu_C1.cont
  have c4 := S.Om_C1.cont
  have c5 := S.φu_C1.cont
  have c6 := S.φv_C1.cont
  refine ⟨?_, ?_, ?_, fun u v h h0 huv => S.m_u h h0 huv, fun u v h h0 huv => S.m_v h h0 huv⟩
  · exact (c1.div_const 2).mul (continuousOn_const.add
      (((continuousOn_const.mul c2).mul c3).div c4 hO))
  · exact ((((continuousOn_const.mul (c1.pow 2)).mul c2).mul (c5.pow 2)).div c4 hO).neg
  · exact ((((continuousOn_const.mul (c1.pow 2)).mul c3).mul (c6.pow 2)).div c4 hO).neg

lemma al_C1E (hl : ∀ u v, (u, v) ∈ S.D → 0 < S.lam u v) : C1E S.D S.al S.al_u S.al_v := by
  have hL : ∀ p ∈ S.D, S.lam p.1 p.2 ≠ 0 := fun p hp => (hl p.1 p.2 hp).ne'
  have hL2 : ∀ p ∈ S.D, S.lam p.1 p.2 ^ 2 ≠ 0 := fun p hp => pow_ne_zero 2 (hL p hp)
  have c1 := S.r_C1.cont
  have c2 := S.lam_C1.cont
  have c3 := S.nu_C1.cont
  have c5 := S.φu_C1.cont
  have c6 := S.φv_C1.cont
  have c7 := S.φ_C1.cont
  have c8 := S.φv_C1.cont_u
  have c9 := S.φv_C1.cont_v
  have c10 := S.lam_C1.cont_u
  have c11 := S.lam_C1.cont_v
  refine ⟨?_, ?_, ?_, fun u v h h0 huv => S.hasDerivAt_al_u h h0 huv (hl u v h).ne',
    fun u v h h0 huv => S.hasDerivAt_al_v h h0 huv (hl u v h).ne'⟩
  · exact c7.add ((c1.mul c6).div c2 hL)
  · exact (c5.add (((c3.mul c6).add (c1.mul c8)).div c2 hL)).sub
      (((c1.mul c6).mul c10).div (c2.pow 2) hL2)
  · exact ((continuousOn_const.mul c6).add ((c1.mul c9).div c2 hL)).sub
      (((c1.mul c6).mul c11).div (c2.pow 2) hL2)

end CauchyDev

end ScalarCollapse
