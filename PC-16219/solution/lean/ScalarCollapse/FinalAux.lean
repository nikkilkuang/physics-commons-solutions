import ScalarCollapse.Decay
import ScalarCollapse.Early
import Mathlib.MeasureTheory.Integral.IntegralEqImproper

/-!
# Auxiliary lemmas for `Final.lean`

* `lint_Ioi_le`: upper bound for a lower Lebesgue integral over a half-line, by an explicit
  antiderivative of a majorant;
* `mono_I`, `mono_II`: comparison of monomials `r^a L^b` in the regions `r ≤ L` and `L ≤ r`;
* `lint_cone`: integral over a cone of a function with the typical bounds in the two regions;
* `lint_cone_early`: the same for the bound `(1+r)^(-3/2)`;
* `Lc_hasDerivAt`, `Lc_contOn`, `outer_lt_top`: the integral in `u`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Final

/-! ### The general lemma -/

/-- If `g ≤ Φ'` on `(a, ∞)`, where `Φ' ≥ 0` is the derivative of a function `Φ` that is continuous
on `[a, ∞)`, and `Φ v - Φ a ≤ c`, then the lower Lebesgue integral of `g` over `(a, ∞)` is at most
`c`. No measurability of `g` is needed. -/
lemma lint_Ioi_le {g Φ Φ' : ℝ → ℝ} {a c : ℝ} (hc : ContinuousOn Φ (Ici a))
    (hd : ∀ v, a < v → HasDerivAt Φ (Φ' v) v) (h0 : ∀ v, a < v → 0 ≤ Φ' v)
    (hg : ∀ v, a < v → g v ≤ Φ' v) (hb : ∀ v, a ≤ v → Φ v - Φ a ≤ c) :
    ∫⁻ v in Ioi a, ENNReal.ofReal (g v) ≤ ENNReal.ofReal c := by
  have hmono : ∀ x y, a ≤ x → x ≤ y → Φ x ≤ Φ y := fun x y hx hxy =>
    le_of_deriv_nonneg hxy (hc.mono (fun z hz => hx.trans hz.1))
      (fun z hz => hd z (hx.trans_lt hz.1)) (fun z hz => h0 z (hx.trans_lt hz.1))
  have hΨ : Monotone (fun x => Φ (max a x)) := fun x y hxy =>
    hmono _ _ (le_max_left _ _) (max_le_max_left _ hxy)
  have hle : ∀ x, Φ (max a x) ≤ Φ a + c := fun x => by
    linarith [hb (max a x) (le_max_left _ _)]
  have hbd : BddAbove (range (fun x => Φ (max a x))) := by
    refine ⟨Φ a + c, ?_⟩
    rintro _ ⟨x, rfl⟩
    exact hle x
  have hlim : Tendsto Φ atTop (𝓝 (⨆ x, Φ (max a x))) := by
    refine (tendsto_atTop_ciSup hΨ hbd).congr' ?_
    filter_upwards [eventually_ge_atTop a] with x hx
    rw [max_eq_right hx]
  have hl : (⨆ x, Φ (max a x)) - Φ a ≤ c := by
    have : (⨆ x, Φ (max a x)) ≤ Φ a + c := ciSup_le hle
    linarith
  have hcw : ContinuousWithinAt Φ (Ici a) a := hc a self_mem_Ici
  have hint := integrableOn_Ioi_deriv_of_nonneg hcw hd h0 hlim
  have hval := integral_Ioi_of_hasDerivAt_of_nonneg hcw hd h0 hlim
  calc ∫⁻ v in Ioi a, ENNReal.ofReal (g v)
      ≤ ∫⁻ v in Ioi a, ENNReal.ofReal (Φ' v) :=
        setLIntegral_mono' measurableSet_Ioi (fun v hv => ENNReal.ofReal_le_ofReal (hg v hv))
    _ = ENNReal.ofReal (∫ v in Ioi a, Φ' v) :=
        (ofReal_integral_eq_lintegral_ofReal hint
          ((ae_restrict_iff' measurableSet_Ioi).2 (ae_of_all _ h0))).symm
    _ ≤ ENNReal.ofReal c := by
        rw [hval]
        exact ENNReal.ofReal_le_ofReal hl

/-! ### Monomials in `r` and `L` -/

/-- In the region `r ≤ L` one may trade powers of `r` for powers of `L`. -/
lemma mono_I {r L a b c d : ℝ} (hr : 0 < r) (hL : 1 ≤ L) (hrL : r ≤ L) (h1 : c ≤ a)
    (h2 : a + b ≤ c + d) : r ^ a * L ^ b ≤ r ^ c * L ^ d := by
  have hL0 : 0 < L := by linarith
  have e1 : r ^ a = r ^ c * r ^ (a - c) := by
    rw [← Real.rpow_add hr]; congr 1; ring
  have e2 : r ^ (a - c) ≤ L ^ (a - c) := Real.rpow_le_rpow hr.le hrL (by linarith)
  have e3 : L ^ (a - c) * L ^ b = L ^ (a - c + b) := (Real.rpow_add hL0 _ _).symm
  have e4 : L ^ (a - c + b) ≤ L ^ d := Real.rpow_le_rpow_of_exponent_le hL (by linarith)
  have p1 : 0 ≤ r ^ c := (Real.rpow_pos_of_pos hr _).le
  have p2 : 0 ≤ L ^ b := (Real.rpow_pos_of_pos hL0 _).le
  calc r ^ a * L ^ b = r ^ c * (r ^ (a - c) * L ^ b) := by rw [e1]; ring
    _ ≤ r ^ c * (L ^ (a - c) * L ^ b) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right e2 p2) p1
    _ = r ^ c * L ^ (a - c + b) := by rw [e3]
    _ ≤ r ^ c * L ^ d := mul_le_mul_of_nonneg_left e4 p1

/-- In the region `L ≤ r` one may trade negative powers of `r` for negative powers of `L`. -/
lemma mono_II {r L a b c d : ℝ} (hL : 1 ≤ L) (hLr : L ≤ r) (h1 : a ≤ c)
    (h2 : a + b ≤ c + d) : r ^ a * L ^ b ≤ r ^ c * L ^ d := by
  have hL0 : 0 < L := by linarith
  have hr : 0 < r := by linarith
  have e1 : r ^ a = r ^ c * r ^ (a - c) := by
    rw [← Real.rpow_add hr]; congr 1; ring
  have e2 : r ^ (a - c) ≤ L ^ (a - c) := Real.rpow_le_rpow_of_nonpos hL0 hLr (by linarith)
  have e3 : L ^ (a - c) * L ^ b = L ^ (a - c + b) := (Real.rpow_add hL0 _ _).symm
  have e4 : L ^ (a - c + b) ≤ L ^ d := Real.rpow_le_rpow_of_exponent_le hL (by linarith)
  have p1 : 0 ≤ r ^ c := (Real.rpow_pos_of_pos hr _).le
  have p2 : 0 ≤ L ^ b := (Real.rpow_pos_of_pos hL0 _).le
  calc r ^ a * L ^ b = r ^ c * (r ^ (a - c) * L ^ b) := by rw [e1]; ring
    _ ≤ r ^ c * (L ^ (a - c) * L ^ b) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right e2 p2) p1
    _ = r ^ c * L ^ (a - c + b) := by rw [e3]
    _ ≤ r ^ c * L ^ d := mul_le_mul_of_nonneg_left e4 p1

/-- Product of two monomial bounds, divided by `r`. -/
lemma mon_mul_div {r L x y C1 C2 a b c d : ℝ} (hr : 0 < r) (hL : 0 < L) (hy0 : 0 ≤ y)
    (hC1 : 0 ≤ C1) (hx : x ≤ C1 * (r ^ a * L ^ b)) (hy : y ≤ C2 * (r ^ c * L ^ d)) :
    x * y / r ≤ C1 * C2 * (r ^ (a + c - 1) * L ^ (b + d)) := by
  have p1 : 0 ≤ r ^ a * L ^ b :=
    mul_nonneg (Real.rpow_pos_of_pos hr _).le (Real.rpow_pos_of_pos hL _).le
  have e1 : r ^ (a + c - 1) = r ^ a * r ^ c / r := by
    rw [Real.rpow_sub hr, Real.rpow_add hr, Real.rpow_one]
  have e2 : L ^ (b + d) = L ^ b * L ^ d := Real.rpow_add hL _ _
  have h1 : x * y ≤ (C1 * (r ^ a * L ^ b)) * (C2 * (r ^ c * L ^ d)) :=
    mul_le_mul hx hy hy0 (mul_nonneg hC1 p1)
  calc x * y / r ≤ (C1 * (r ^ a * L ^ b)) * (C2 * (r ^ c * L ^ d)) / r :=
        div_le_div_of_nonneg_right h1 hr.le
    _ = C1 * C2 * (r ^ (a + c - 1) * L ^ (b + d)) := by
        rw [e1, e2]; field_simp

/-- `x^(-s) ≤ 4 y^(-s)` if `y ≤ 2x` and `0 ≤ s ≤ 2`. -/
lemma rpow_neg_le_four {x y s : ℝ} (hx : 0 < x) (hy : 0 < y) (hyx : y ≤ 2 * x) (hs0 : 0 ≤ s)
    (hs : s ≤ 2) : x ^ (-s) ≤ 4 * y ^ (-s) := by
  have h1 : (2 * x) ^ (-s) ≤ y ^ (-s) := Real.rpow_le_rpow_of_nonpos hy hyx (by linarith)
  have h2 : (2 * x) ^ (-s) = 2 ^ (-s) * x ^ (-s) := Real.mul_rpow (by norm_num) hx.le
  have h3 : (2 : ℝ) ^ (-(2 : ℝ)) ≤ 2 ^ (-s) :=
    Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
  have h4 : (2 : ℝ) ^ (-(2 : ℝ)) = 1 / 4 := by
    rw [Real.rpow_neg (by norm_num)]; norm_num
  have h5 : 0 < x ^ (-s) := Real.rpow_pos_of_pos hx _
  have h6 : 1 / 4 * x ^ (-s) ≤ 2 ^ (-s) * x ^ (-s) :=
    mul_le_mul_of_nonneg_right (by rw [← h4]; exact h3) h5.le
  linarith

/-! ### Integrals over cones -/

/-- Integral over a cone of a function with the typical bounds in the regions `{r ≤ L}` and
`{L ≤ r}`. -/
lemma lint_cone (S : Sol) {u L p e K : ℝ} {G : ℝ → ℝ} (hu : 1 ≤ u) (hL : 1 ≤ L) (hp : 1 / 2 < p)
    (hp1 : p ≤ 7 / 8) (hK : 0 ≤ K)
    (h1 : ∀ v, u < v → S.r u v ≤ L →
      G v ≤ K * S.lam u v * (S.r u v ^ (-(1 / 4 : ℝ)) * L ^ (-(3 / 4 + e))))
    (h2 : ∀ v, u < v → L ≤ S.r u v →
      G v ≤ K * S.lam u v * (S.r u v ^ (-(1 + p)) * L ^ (p - e))) :
    ∫⁻ v in Ioi u, ENNReal.ofReal (G v) ≤ ENNReal.ofReal (16 * K * L ^ (-e)) := by
  have hL0 : 0 < L := by linarith
  have hp0 : 0 < p := by linarith
  have hE0 : 0 < L ^ (-e) := Real.rpow_pos_of_pos hL0 _
  have hKE : 0 ≤ K * L ^ (-e) := mul_nonneg hK hE0.le
  have hLp : 0 < L ^ p := Real.rpow_pos_of_pos hL0 _
  have hcr : ContinuousOn (fun v => S.r u v) (Ici u) := contOn_v S.cont_r hu
  have hr0 : ∀ v, u ≤ v → 0 ≤ S.r u v := fun v hv => S.r_nonneg hu hv
  refine lint_Ioi_le
    (Φ := fun v => 4 * (K * L ^ (-e)) *
      (4 / 3 * (S.r u v ^ (3 / 4 : ℝ) * (S.r u v + L) ^ (-(3 / 4 : ℝ))) -
        1 / p * L ^ p * (S.r u v + L) ^ (-p)))
    (Φ' := fun v => 4 * (K * L ^ (-e)) * (S.lam u v *
      (S.r u v ^ (-(1 / 4 : ℝ)) * (L * (S.r u v + L) ^ (-(7 / 4 : ℝ))) +
        L ^ p * (S.r u v + L) ^ (-(1 + p))))) ?_ ?_ ?_ ?_ ?_
  · -- continuity up to the centre
    have c1 : ContinuousOn (fun v => S.r u v ^ (3 / 4 : ℝ)) (Ici u) :=
      hcr.rpow_const (fun v _ => Or.inr (by norm_num))
    have c2 : ∀ s : ℝ, ContinuousOn (fun v => (S.r u v + L) ^ s) (Ici u) := fun s =>
      (hcr.add continuousOn_const).rpow_const
        (fun v hv => Or.inl (by linarith [hr0 v hv] : 0 < S.r u v + L).ne')
    exact continuousOn_const.mul
      ((continuousOn_const.mul (c1.mul (c2 _))).sub (continuousOn_const.mul (c2 _)))
  · -- derivative
    intro v hv
    have hr := S.r_pos hu hv
    have hrL : 0 < S.r u v + L := by linarith
    have d0 := S.r_v u v hu hv
    have d1 : HasDerivAt (fun y => S.r u y ^ (3 / 4 : ℝ)) _ v := d0.rpow_const (Or.inl hr.ne')
    have d2 : ∀ s : ℝ, HasDerivAt (fun y => (S.r u y + L) ^ s) _ v := fun s =>
      (d0.add_const L).rpow_const (p := s) (Or.inl hrL.ne')
    refine ((((d1.mul (d2 (-(3 / 4 : ℝ)))).const_mul (4 / 3)).sub
      ((d2 (-p)).const_mul (1 / p * L ^ p))).const_mul (4 * (K * L ^ (-e)))).congr_deriv ?_
    have e1 : S.r u v ^ (3 / 4 : ℝ) = S.r u v ^ (-(1 / 4 : ℝ)) * S.r u v := by
      rw [← Real.rpow_add_one hr.ne']; norm_num
    have e2 : S.r u v ^ (3 / 4 - 1 : ℝ) = S.r u v ^ (-(1 / 4 : ℝ)) := by norm_num
    have e3 : (S.r u v + L) ^ (-(3 / 4 : ℝ)) =
        (S.r u v + L) ^ (-(7 / 4 : ℝ)) * (S.r u v + L) := by
      rw [← Real.rpow_add_one hrL.ne']; norm_num
    have e4 : (S.r u v + L) ^ (-(3 / 4 : ℝ) - 1) = (S.r u v + L) ^ (-(7 / 4 : ℝ)) := by norm_num
    have e5 : (S.r u v + L) ^ (-p - 1) = (S.r u v + L) ^ (-(1 + p)) := by
      congr 1; ring
    rw [e2, e4, e5, e3, e1]
    field_simp
    ring
  · -- sign
    intro v hv
    have hr := S.r_pos hu hv
    have hrL : 0 < S.r u v + L := by linarith
    have hl := S.lam_pos u v hu hv.le
    have q1 := Real.rpow_pos_of_pos hr (-(1 / 4 : ℝ))
    have q2 := Real.rpow_pos_of_pos hrL (-(7 / 4 : ℝ))
    have q3 := Real.rpow_pos_of_pos hrL (-(1 + p))
    positivity
  · -- the two regions
    intro v hv
    have hr := S.r_pos hu hv
    have hrL : 0 < S.r u v + L := by linarith
    have hl := S.lam_pos u v hu hv.le
    have q1 := Real.rpow_pos_of_pos hr (-(1 / 4 : ℝ))
    have q2 := Real.rpow_pos_of_pos hrL (-(7 / 4 : ℝ))
    have q3 := Real.rpow_pos_of_pos hrL (-(1 + p))
    have hKl : 0 ≤ K * L ^ (-e) * S.lam u v := mul_nonneg hKE hl.le
    rcases le_total (S.r u v) L with hc | hc
    · refine (h1 v hv hc).trans ?_
      have e1 : L ^ (-(3 / 4 + e)) = L ^ (-e) * (L * L ^ (-(7 / 4 : ℝ))) := by
        rw [mul_comm L, ← Real.rpow_add_one hL0.ne', ← Real.rpow_add hL0]
        congr 1; ring
      have e2 : L ^ (-(7 / 4 : ℝ)) ≤ 4 * (S.r u v + L) ^ (-(7 / 4 : ℝ)) :=
        rpow_neg_le_four hL0 hrL (by linarith) (by norm_num) (by norm_num)
      have e3 : S.r u v ^ (-(1 / 4 : ℝ)) * (L * L ^ (-(7 / 4 : ℝ))) ≤
          S.r u v ^ (-(1 / 4 : ℝ)) * (L * (4 * (S.r u v + L) ^ (-(7 / 4 : ℝ)))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left e2 hL0.le) q1.le
      have e4 : 0 ≤ L ^ p * (S.r u v + L) ^ (-(1 + p)) := mul_nonneg hLp.le q3.le
      calc K * S.lam u v * (S.r u v ^ (-(1 / 4 : ℝ)) * L ^ (-(3 / 4 + e)))
          = K * L ^ (-e) * S.lam u v *
              (S.r u v ^ (-(1 / 4 : ℝ)) * (L * L ^ (-(7 / 4 : ℝ)))) := by rw [e1]; ring
        _ ≤ K * L ^ (-e) * S.lam u v *
              (S.r u v ^ (-(1 / 4 : ℝ)) * (L * (4 * (S.r u v + L) ^ (-(7 / 4 : ℝ)))) +
                4 * (L ^ p * (S.r u v + L) ^ (-(1 + p)))) :=
            mul_le_mul_of_nonneg_left (by linarith) hKl
        _ = _ := by ring
    · refine (h2 v hv hc).trans ?_
      have e1 : L ^ (p - e) = L ^ (-e) * L ^ p := by
        rw [← Real.rpow_add hL0]; congr 1; ring
      have e2 : S.r u v ^ (-(1 + p)) ≤ 4 * (S.r u v + L) ^ (-(1 + p)) :=
        rpow_neg_le_four hr hrL (by linarith) (by linarith) (by linarith)
      have e3 : L ^ p * S.r u v ^ (-(1 + p)) ≤ L ^ p * (4 * (S.r u v + L) ^ (-(1 + p))) :=
        mul_le_mul_of_nonneg_left e2 hLp.le
      have e4 : 0 ≤ S.r u v ^ (-(1 / 4 : ℝ)) * (L * (S.r u v + L) ^ (-(7 / 4 : ℝ))) :=
        mul_nonneg q1.le (mul_nonneg hL0.le q2.le)
      calc K * S.lam u v * (S.r u v ^ (-(1 + p)) * L ^ (p - e))
          = K * L ^ (-e) * S.lam u v * (L ^ p * S.r u v ^ (-(1 + p))) := by rw [e1]; ring
        _ ≤ K * L ^ (-e) * S.lam u v *
              (4 * (S.r u v ^ (-(1 / 4 : ℝ)) * (L * (S.r u v + L) ^ (-(7 / 4 : ℝ)))) +
                L ^ p * (4 * (S.r u v + L) ^ (-(1 + p)))) :=
            mul_le_mul_of_nonneg_left (by linarith) hKl
        _ = _ := by ring
  · -- total variation of the antiderivative
    intro v hv
    have hr := hr0 v hv
    have hrL : 0 < S.r u v + L := by linarith
    have q3 := Real.rpow_pos_of_pos hrL (-p)
    have e1 : S.r u v ^ (3 / 4 : ℝ) * (S.r u v + L) ^ (-(3 / 4 : ℝ)) ≤ 1 := by
      have i1 : S.r u v ^ (3 / 4 : ℝ) ≤ (S.r u v + L) ^ (3 / 4 : ℝ) :=
        Real.rpow_le_rpow hr (by linarith) (by norm_num)
      have i2 : (S.r u v + L) ^ (3 / 4 : ℝ) * (S.r u v + L) ^ (-(3 / 4 : ℝ)) = 1 := by
        rw [← Real.rpow_add hrL]; norm_num
      calc _ ≤ (S.r u v + L) ^ (3 / 4 : ℝ) * (S.r u v + L) ^ (-(3 / 4 : ℝ)) :=
            mul_le_mul_of_nonneg_right i1 (Real.rpow_pos_of_pos hrL _).le
        _ = 1 := i2
    have e2 : 0 ≤ 1 / p * L ^ p * (S.r u v + L) ^ (-p) := by positivity
    have e3 : (S.r u u + L) = L := by rw [S.r_diag u hu]; ring
    have e4 : S.r u u ^ (3 / 4 : ℝ) = 0 := by
      rw [S.r_diag u hu]; exact Real.zero_rpow (by norm_num)
    have e5 : L ^ p * L ^ (-p) = 1 := by
      rw [← Real.rpow_add hL0]; norm_num
    have e6 : 1 / p ≤ 2 := by
      rw [div_le_iff₀ hp0]; linarith
    have e7 : 1 / p * L ^ p * L ^ (-p) = 1 / p := by rw [mul_assoc, e5, mul_one]
    simp only [e3, e4, e7]
    have e8 : 4 * (K * L ^ (-e)) * (4 / 3 * (S.r u v ^ (3 / 4 : ℝ) *
        (S.r u v + L) ^ (-(3 / 4 : ℝ))) - 1 / p * L ^ p * (S.r u v + L) ^ (-p)) -
        4 * (K * L ^ (-e)) * (4 / 3 * (0 * L ^ (-(3 / 4 : ℝ))) - 1 / p) =
        K * L ^ (-e) * (4 * (4 / 3 * (S.r u v ^ (3 / 4 : ℝ) *
        (S.r u v + L) ^ (-(3 / 4 : ℝ))) - 1 / p * L ^ p * (S.r u v + L) ^ (-p) + 1 / p)) := by
      ring
    rw [e8]
    calc _ ≤ K * L ^ (-e) * 16 := mul_le_mul_of_nonneg_left (by linarith) hKE
      _ = 16 * K * L ^ (-e) := by ring

/-- Integral over a cone of a function that is bounded by `λ (1+r)^(-3/2)`. -/
lemma lint_cone_early (S : Sol) {u K : ℝ} {G : ℝ → ℝ} (hu : 1 ≤ u) (hK : 0 ≤ K)
    (h : ∀ v, u < v → G v ≤ K * S.lam u v * (1 + S.r u v) ^ (-(3 / 2 : ℝ))) :
    ∫⁻ v in Ioi u, ENNReal.ofReal (G v) ≤ ENNReal.ofReal (2 * K) := by
  have hcr : ContinuousOn (fun v => S.r u v) (Ici u) := contOn_v S.cont_r hu
  refine lint_Ioi_le (Φ := fun v => -(2 * K) * (1 + S.r u v) ^ (-(1 / 2 : ℝ)))
    (Φ' := fun v => K * S.lam u v * (1 + S.r u v) ^ (-(3 / 2 : ℝ))) ?_ ?_ ?_ h ?_
  · exact continuousOn_const.mul ((continuousOn_const.add hcr).rpow_const
      (fun v hv => Or.inl (by linarith [S.r_nonneg hu hv] : 0 < 1 + S.r u v).ne'))
  · intro v hv
    have hr : 0 < 1 + S.r u v := by linarith [S.r_pos hu hv]
    refine ((((S.r_v u v hu hv).const_add 1).rpow_const (p := -(1 / 2 : ℝ))
      (Or.inl hr.ne')).const_mul (-(2 * K))).congr_deriv ?_
    have e1 : (1 + S.r u v) ^ (-(1 / 2 : ℝ) - 1) = (1 + S.r u v) ^ (-(3 / 2 : ℝ)) := by norm_num
    rw [e1]; ring
  · intro v hv
    have hr : 0 < 1 + S.r u v := by linarith [S.r_pos hu hv]
    have hl := S.lam_pos u v hu hv.le
    have := Real.rpow_pos_of_pos hr (-(3 / 2 : ℝ))
    positivity
  · intro v hv
    have hr : 0 < 1 + S.r u v := by linarith [S.r_nonneg hu hv]
    have h1 := Real.rpow_pos_of_pos hr (-(1 / 2 : ℝ))
    have h2 : (1 + S.r u u) ^ (-(1 / 2 : ℝ)) = 1 := by
      rw [S.r_diag u hu, add_zero, Real.one_rpow]
    have h3 : 0 ≤ K * (1 + S.r u v) ^ (-(1 / 2 : ℝ)) := mul_nonneg hK h1.le
    simp only [h2]
    linarith

/-! ### The integral in `u` -/

lemma Lc_self (S : Sol) (us : ℝ) : S.Lc us us = 1 := by
  unfold Sol.Lc Sol.Dc
  rw [intervalIntegral.integral_same, add_zero]

/-- `L(u)` agrees for `u ≥ us` with the primitive of a function that is continuous on `ℝ`. -/
lemma Lc_eq (S : Sol) {us u : ℝ} (hu : us ≤ u) :
    S.Lc us u = 1 + ∫ x in us..u, -S.nu (max us x) (max us x) := by
  unfold Sol.Lc Sol.Dc
  congr 1
  refine intervalIntegral.integral_congr (fun x hx => ?_)
  rw [uIcc_of_le hu] at hx
  simp only [max_eq_right hx.1]

lemma cont_nu_max (S : Sol) {us : ℝ} (hus : 1 ≤ us) :
    Continuous (fun x => -S.nu (max us x) (max us x)) := by
  have h1 : Continuous (fun x : ℝ => ((max us x, max us x) : ℝ × ℝ)) :=
    (continuous_const.max continuous_id).prodMk (continuous_const.max continuous_id)
  have h2 : ∀ x : ℝ, ((max us x, max us x) : ℝ × ℝ) ∈ Q := fun x =>
    ⟨hus.trans (le_max_left _ _), le_rfl⟩
  exact (S.cont_nu.comp_continuous h1 h2).neg

lemma prim_hasDerivAt (S : Sol) {us : ℝ} (hus : 1 ≤ us) (u : ℝ) :
    HasDerivAt (fun u => 1 + ∫ x in us..u, -S.nu (max us x) (max us x))
      (-S.nu (max us u) (max us u)) u := by
  have hc := cont_nu_max S hus
  exact (intervalIntegral.integral_hasDerivAt_right (hc.intervalIntegrable _ _)
    (hc.stronglyMeasurableAtFilter _ _) hc.continuousAt).const_add 1

lemma Lc_hasDerivAt (S : Sol) {us u : ℝ} (hus : 1 ≤ us) (hu : us < u) :
    HasDerivAt (S.Lc us) (-S.nu u u) u := by
  have h := prim_hasDerivAt S hus u
  rw [max_eq_right hu.le] at h
  refine h.congr_of_eventuallyEq ?_
  filter_upwards [Ioi_mem_nhds hu] with x hx
  exact Lc_eq S (le_of_lt hx)

lemma Lc_contOn (S : Sol) {us : ℝ} (hus : 1 ≤ us) : ContinuousOn (S.Lc us) (Ici us) := by
  have h : Continuous (fun u => 1 + ∫ x in us..u, -S.nu (max us x) (max us x)) :=
    continuous_iff_continuousAt.2 (fun u => (prim_hasDerivAt S hus u).continuousAt)
  exact h.continuousOn.congr (fun u hu => Lc_eq S hu)

/-- The integral in `u`: bounded for `u ≤ us`, and `≤ K n(u) L(u)^(-7/4)` for `u > us`. -/
lemma outer_lt_top (S : Sol) {us K1 K2 : ℝ} {F : ℝ → ENNReal} (hus : 1 ≤ us)
    (hL : ∀ u, us ≤ u → 1 ≤ S.Lc us u) (hK2 : 0 ≤ K2)
    (h1 : ∀ u, 1 ≤ u → u ≤ us → F u ≤ ENNReal.ofReal K1)
    (h2 : ∀ u, us < u →
      F u ≤ ENNReal.ofReal (K2 * (-S.nu u u) * S.Lc us u ^ (-(7 / 4 : ℝ)))) :
    ∫⁻ u in Ioi (1 : ℝ), F u < ⊤ := by
  have e1 : ∫⁻ u in Ioc 1 us, F u ≤ ENNReal.ofReal K1 * volume (Ioc 1 us) := by
    rw [← setLIntegral_const]
    exact setLIntegral_mono' measurableSet_Ioc (fun u hu => h1 u hu.1.le hu.2)
  have e2 : ∫⁻ u in Ioi us, F u ≤ ENNReal.ofReal (4 / 3 * K2) := by
    refine (setLIntegral_mono' measurableSet_Ioi (fun u hu => h2 u hu)).trans ?_
    refine lint_Ioi_le (Φ := fun u => -(4 / 3 * K2) * S.Lc us u ^ (-(3 / 4 : ℝ)))
      (Φ' := fun u => K2 * (-S.nu u u) * S.Lc us u ^ (-(7 / 4 : ℝ))) ?_ ?_ ?_
      (fun _ _ => le_rfl) ?_
    · exact continuousOn_const.mul ((Lc_contOn S hus).rpow_const
        (fun u hu => Or.inl (by have := hL u hu; positivity)))
    · intro u hu
      have hL0 : 0 < S.Lc us u := by linarith [hL u hu.le]
      refine (((Lc_hasDerivAt S hus hu).rpow_const (p := -(3 / 4 : ℝ))
        (Or.inl hL0.ne')).const_mul (-(4 / 3 * K2))).congr_deriv ?_
      have e3 : S.Lc us u ^ (-(3 / 4 : ℝ) - 1) = S.Lc us u ^ (-(7 / 4 : ℝ)) := by norm_num
      rw [e3]; ring
    · intro u hu
      have hL0 : 0 < S.Lc us u := by linarith [hL u hu.le]
      have h3 : 0 < -S.nu u u := by linarith [S.nu_neg u u (hus.trans hu.le) le_rfl]
      have := Real.rpow_pos_of_pos hL0 (-(7 / 4 : ℝ))
      positivity
    · intro u hu
      have hL0 : 0 < S.Lc us u := by linarith [hL u hu]
      have h3 := Real.rpow_pos_of_pos hL0 (-(3 / 4 : ℝ))
      have h4 : 0 ≤ 4 / 3 * K2 * S.Lc us u ^ (-(3 / 4 : ℝ)) := by positivity
      simp only [Lc_self, Real.one_rpow]
      linarith
  rw [← Ioc_union_Ioi_eq_Ioi hus]
  refine (lintegral_union_le _ _ _).trans_lt (ENNReal.add_lt_top.2 ⟨?_, ?_⟩)
  · exact e1.trans_lt (ENNReal.mul_lt_top ENNReal.ofReal_lt_top measure_Ioc_lt_top)
  · exact e2.trans_lt ENNReal.ofReal_lt_top

end Final
end ScalarCollapse
