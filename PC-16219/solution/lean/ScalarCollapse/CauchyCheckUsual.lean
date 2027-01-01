import ScalarCollapse.CauchyMain
import ScalarCollapse.CauchyExamples

/-!
# Check: the usual fall-off conditions

The usual asymptotically flat Cauchy data satisfy `AsympFlat 1`.

The hypotheses are on the Cauchy data only: `R = r|Σ` as a function of proper distance `s`,
`N = n(r)` (`n = ∂_u + ∂_v` is the unit normal of `Σ`; `N = r K^θ_θ`), `f = φ|Σ`, `p = n(φ)`.
If the metric differs from the flat one by `O(1/|x|)`, `K = O(|x|⁻²)`, `φ = O(1/|x|)`, `n(φ) = O(|x|⁻²)`,
and each derivative gains a factor `1/|x|`, then
`R' - 1, N, f = O(1/s)`, `R'', N', f', p = O(s⁻²)`, `f'', p' = O(s⁻³)`.

Written by the referee of `reviews/review47_lean_cauchy_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

/-- The algebra at one point of `Σ`. -/
lemma usual_alg {s K r l n lv nuu ruv fu fv fuu fuv fvv : ℝ} (hK : 1 ≤ K) (hs8 : 8 ≤ s)
    (l1 : 3 / 8 ≤ l) (l2 : l ≤ 5 / 8) (n1 : 3 / 8 ≤ -n) (n2 : -n ≤ 5 / 8) (hrs : 3 / 8 * s ≤ r)
    (e_uv : r * ruv + l * n = -1 / 4) (e_f : r * fuv + l * fu + n * fv = 0)
    (c4 : s ^ 2 * |lv - ruv - (ruv - nuu)| ≤ K) (c5 : s ^ 2 * |lv - ruv + (ruv - nuu)| ≤ K)
    (c6 : s ^ 2 * |fv - fu| ≤ K) (c7 : s ^ 2 * |fu + fv| ≤ K)
    (c8 : s ^ 3 * |fvv - fuv - (fuv - fuu)| ≤ K) (c9 : s ^ 3 * |fuv - fuu + (fvv - fuv)| ≤ K) :
    s * |lv| ≤ 8 * K ∧ s ^ 2 * |fu| ≤ K ∧ s ^ 2 * |fv| ≤ K ∧ s ^ 3 * |fvv| ≤ 8 * K := by
  have hsp : 0 < s := by linarith
  have hrp : 0 < r := by linarith
  have half : ∀ {w a b : ℝ}, 0 ≤ w → w * |a + b| ≤ K → w * |b - a| ≤ K → w * |a| ≤ K ∧ w * |b| ≤ K := by
    intro w a b hw e1 e2
    have t1 : |a| ≤ (|a + b| + |b - a|) / 2 := by
      have := abs_sub (a + b) (b - a)
      rw [show a + b - (b - a) = 2 * a by ring, abs_mul, abs_two] at this
      linarith
    have t2 : |b| ≤ (|a + b| + |b - a|) / 2 := by
      have := abs_add_le (a + b) (b - a)
      rw [show a + b + (b - a) = 2 * b by ring, abs_mul, abs_two] at this
      linarith
    have u1 := mul_le_mul_of_nonneg_left t1 hw
    have u2 := mul_le_mul_of_nonneg_left t2 hw
    have u3 : w * ((|a + b| + |b - a|) / 2) = (w * |a + b| + w * |b - a|) / 2 := by ring
    rw [u3] at u1 u2
    constructor <;> linarith
  obtain ⟨hpu, hpv⟩ := half (by positivity) c7 c6
  have q1 : 9 / 64 ≤ l * -n := by nlinarith
  have q2 : l * -n ≤ 25 / 64 := by nlinarith
  have hruv : s * |ruv| ≤ 2 := by
    have e1 : r * |ruv| ≤ 25 / 64 := by
      have e0 : r * |ruv| = |r * ruv| := by rw [abs_mul, abs_of_pos hrp]
      rw [e0, abs_le]
      constructor <;> linarith
    have e2 : 3 / 8 * s * |ruv| ≤ r * |ruv| := mul_le_mul_of_nonneg_right hrs (abs_nonneg _)
    linarith
  have hfuv : s ^ 3 * |fuv| ≤ 4 * K := by
    have e1 : r * |fuv| ≤ 5 / 8 * |fu| + 5 / 8 * |fv| := by
      have e0 : r * |fuv| = |l * fu + n * fv| := by
        rw [show l * fu + n * fv = -(r * fuv) by linarith, abs_neg, abs_mul, abs_of_pos hrp]
      rw [e0]
      refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
      · rw [abs_mul]; exact mul_le_mul_of_nonneg_right (by rw [abs_of_nonneg (by linarith)]; exact l2) (abs_nonneg _)
      · rw [abs_mul]; exact mul_le_mul_of_nonneg_right (by rw [abs_of_nonpos (by linarith)]; exact n2) (abs_nonneg _)
    have e3 : 3 / 8 * s * |fuv| ≤ r * |fuv| := mul_le_mul_of_nonneg_right hrs (abs_nonneg _)
    have e4 := mul_le_mul_of_nonneg_left (e3.trans e1) (show 0 ≤ s ^ 2 by positivity)
    have e5 : s ^ 2 * (3 / 8 * s * |fuv|) = 3 / 8 * (s ^ 3 * |fuv|) := by ring
    have e6 : s ^ 2 * (5 / 8 * |fu| + 5 / 8 * |fv|) = 5 / 8 * (s ^ 2 * |fu|) + 5 / 8 * (s ^ 2 * |fv|) := by ring
    rw [e5, e6] at e4
    linarith
  have hl' : s ^ 2 * |lv - ruv| ≤ K :=
    (half (a := ruv - nuu) (b := lv - ruv) (by positivity) (by rwa [add_comm]) c4).2
  have hf' : s ^ 3 * |fvv - fuv| ≤ K :=
    (half (a := fuv - fuu) (b := fvv - fuv) (by positivity) c9 c8).2
  refine ⟨?_, hpu, hpv, ?_⟩
  · have t : |lv| ≤ |lv - ruv| + |ruv| := by
      have := abs_add_le (lv - ruv) ruv
      rwa [sub_add_cancel] at this
    have t1 := mul_le_mul_of_nonneg_left t hsp.le
    rw [mul_add] at t1
    have t2 : s * |lv - ruv| ≤ s ^ 2 * |lv - ruv| :=
      mul_le_mul_of_nonneg_right (by nlinarith) (abs_nonneg _)
    linarith
  · have t : |fvv| ≤ |fvv - fuv| + |fuv| := by
      have := abs_add_le (fvv - fuv) fuv
      rwa [sub_add_cancel] at this
    have t1 := mul_le_mul_of_nonneg_left t (show 0 ≤ s ^ 3 by positivity)
    rw [mul_add] at t1
    linarith

theorem usual_data_asympFlat (S : CauchyDev) {K s0 : ℝ} (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (h : ∀ s, s0 ≤ s →
      s * |deriv (fun t => S.r (-t) t) s - 1| ≤ K ∧ s * |S.lam (-s) s + S.nu (-s) s| ≤ K ∧
      s * |S.φ (-s) s| ≤ K ∧
      s ^ 2 * |deriv (deriv (fun t => S.r (-t) t)) s| ≤ K ∧
      s ^ 2 * |deriv (fun t => S.lam (-t) t + S.nu (-t) t) s| ≤ K ∧
      s ^ 2 * |deriv (fun t => S.φ (-t) t) s| ≤ K ∧ s ^ 2 * |S.φu (-s) s + S.φv (-s) s| ≤ K ∧
      s ^ 3 * |deriv (deriv (fun t => S.φ (-t) t)) s| ≤ K ∧
      s ^ 3 * |deriv (fun t => S.φu (-t) t + S.φv (-t) t) s| ≤ K) :
    S.AsympFlat 1 := by
  -- the data in terms of null derivatives
  have dR : ∀ s, 0 < s → HasDerivAt (fun t => S.r (-t) t) (S.lam (-s) s - S.nu (-s) s) s :=
    fun s hs => S.along S.r_C1 hs
  have df : ∀ s, 0 < s → HasDerivAt (fun t => S.φ (-t) t) (S.φv (-s) s - S.φu (-s) s) s :=
    fun s hs => S.along S.φ_C1 hs
  have dl : ∀ s, 0 < s → HasDerivAt (fun t => S.lam (-t) t) (S.lamv (-s) s - S.ruv (-s) s) s :=
    fun s hs => S.along S.lam_C1 hs
  have dn : ∀ s, 0 < s → HasDerivAt (fun t => S.nu (-t) t) (S.ruv (-s) s - S.nuu (-s) s) s :=
    fun s hs => S.along S.nu_C1 hs
  have dpu : ∀ s, 0 < s → HasDerivAt (fun t => S.φu (-t) t) (S.φuv (-s) s - S.φuu (-s) s) s :=
    fun s hs => S.along S.φu_C1 hs
  have dpv : ∀ s, 0 < s → HasDerivAt (fun t => S.φv (-t) t) (S.φvv (-s) s - S.φuv (-s) s) s :=
    fun s hs => S.along S.φv_C1 hs
  have ddR : ∀ s, 0 < s → deriv (deriv (fun t => S.r (-t) t)) s =
      (S.lamv (-s) s - S.ruv (-s) s) - (S.ruv (-s) s - S.nuu (-s) s) := fun s hs => by
    refine HasDerivAt.deriv (((dl s hs).sub (dn s hs)).congr_of_eventuallyEq ?_)
    filter_upwards [lt_mem_nhds hs] with t ht
    exact (dR t ht).deriv
  have ddf : ∀ s, 0 < s → deriv (deriv (fun t => S.φ (-t) t)) s =
      (S.φvv (-s) s - S.φuv (-s) s) - (S.φuv (-s) s - S.φuu (-s) s) := fun s hs => by
    refine HasDerivAt.deriv (((dpv s hs).sub (dpu s hs)).congr_of_eventuallyEq ?_)
    filter_upwards [lt_mem_nhds hs] with t ht
    exact (df t ht).deriv
  -- `λ`, `-ν ∈ [3/8, 5/8]` far out
  obtain ⟨s1, hs1⟩ : ∃ s1, s1 = max s0 (8 * K) := ⟨_, rfl⟩
  have h10 : s0 ≤ s1 := by rw [hs1]; exact le_max_left _ _
  have h1K : 8 * K ≤ s1 := by rw [hs1]; exact le_max_right _ _
  have hln : ∀ s, s1 ≤ s → (3 / 8 ≤ S.lam (-s) s ∧ S.lam (-s) s ≤ 5 / 8) ∧
      (3 / 8 ≤ -S.nu (-s) s ∧ -S.nu (-s) s ≤ 5 / 8) := by
    intro s hs
    obtain ⟨a1, a2, -⟩ := h s (h10.trans hs)
    have hsp : 0 < s := by linarith
    rw [(dR s hsp).deriv] at a1
    have small : ∀ x, s * |x| ≤ K → |x| ≤ 1 / 8 := fun x hx => by
      by_contra hc
      have hc' : 1 / 8 < |x| := not_le.1 hc
      have : K < s * |x| := by nlinarith
      linarith
    obtain ⟨b1, b2⟩ := abs_le.1 (small _ a1)
    obtain ⟨b3, b4⟩ := abs_le.1 (small _ a2)
    exact ⟨⟨by linarith, by linarith⟩, ⟨by linarith, by linarith⟩⟩
  -- `r ≥ (3/8) s` for `s ≥ 2 s1`
  have hr : ∀ s, 2 * s1 ≤ s → 3 / 8 * s ≤ S.r (-s) s := by
    intro s hs
    have hs1p : 0 < s1 := by linarith
    have hd : ∀ t, s1 ≤ t → HasDerivAt (fun t => S.r (-t) t - 3 / 4 * t)
        (S.lam (-t) t - S.nu (-t) t - 3 / 4) t := fun t ht =>
      ((dR t (by linarith)).sub ((hasDerivAt_id t).const_mul (3 / 4))).congr_deriv (by ring)
    have h1 := le_of_deriv_nonneg (F := fun t => S.r (-t) t - 3 / 4 * t)
      (F' := fun t => S.lam (-t) t - S.nu (-t) t - 3 / 4) (show s1 ≤ s by linarith)
      (fun t ht => (hd t ht.1).continuousAt.continuousWithinAt) (fun t ht => hd t ht.1.le)
      (fun t ht => by linarith [(hln t ht.1.le).1.1, (hln t ht.1.le).2.1])
    have h1' : S.r (-s1) s1 - 3 / 4 * s1 ≤ S.r (-s) s - 3 / 4 * s := h1
    have h2 : 0 < S.r (-s1) s1 := S.r_pos _ _ (S.D_init s1 hs1p.le) (by linarith)
    linarith
  refine S.asympFlat_of_decay (ω := 1) (K := 8 * K) (s0 := 2 * s1) one_pos (by linarith) (by linarith)
    (fun s hs => ?_)
  have hs1s : s1 ≤ s := by linarith
  have hs0s : s0 ≤ s := h10.trans hs1s
  have hsp : 0 < s := by linarith
  have hs8 : 8 ≤ s := by linarith
  obtain ⟨⟨l1, l2⟩, ⟨n1, n2⟩⟩ := hln s hs1s
  have hrs := hr s hs
  have hrp : 0 < S.r (-s) s := by linarith
  have hD := S.D_init s hsp.le
  obtain ⟨-, -, c3, c4, c5, c6, c7, c8, c9⟩ := h s hs0s
  rw [ddR s hsp] at c4
  have e5 : deriv (fun t => S.lam (-t) t + S.nu (-t) t) s =
      (S.lamv (-s) s - S.ruv (-s) s) + (S.ruv (-s) s - S.nuu (-s) s) := ((dl s hsp).add (dn s hsp)).deriv
  rw [e5] at c5
  rw [(df s hsp).deriv] at c6
  rw [ddf s hsp] at c8
  have e9 : deriv (fun t => S.φu (-t) t + S.φv (-t) t) s =
      (S.φuv (-s) s - S.φuu (-s) s) + (S.φvv (-s) s - S.φuv (-s) s) := ((dpu s hsp).add (dpv s hsp)).deriv
  rw [e9] at c9
  have p1 : s ^ (1 : ℝ) = s := Real.rpow_one s
  have p2 : s ^ ((1 : ℝ) + 1) = s ^ 2 := by rw [show (1 : ℝ) + 1 = 2 by norm_num, Real.rpow_two]
  have p3 : s ^ ((2 : ℝ) + 1) = s ^ 3 := by
    rw [show (2 : ℝ) + 1 = ((3 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
  rw [p1, p2, p3]
  have hK8 : 1 / (8 * K) ≤ 3 / 8 := by
    rw [div_le_iff₀ (by linarith)]; linarith
  have e_uv := S.eq_uv (-s) s hD
  rw [S.Om_init s hsp.le] at e_uv
  obtain ⟨g1, g2, g3, g4⟩ := usual_alg hK hs8 l1 l2 n1 n2 hrs e_uv (S.eq_φ (-s) s hD) c4 c5 c6 c7 c8 c9
  exact ⟨⟨hK8.trans l1, by linarith⟩, ⟨hK8.trans n1, by linarith⟩, g1, by linarith, by linarith,
    by linarith, g4⟩

/-- The main theorem for `ω = 1`. By `usual_data_asympFlat` this contains the usual fall-off `1/s`. (For a
scalar field that tends to a constant see `complete_scatters_const` in `CauchySmooth.lean`.) -/
theorem usual_data_scatter (S : CauchyDev) (hout : S.OutgoingComplete) (hin : S.IngoingComplete)
    (hA : S.AsympFlat 1) : ∃ T h, S.IsPart T h ∧ ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering := by
  obtain ⟨-, -, ⟨T, h, hT⟩, hall⟩ := CauchyDev.complete_scatters S hout hin (ω := 1) (by norm_num) hA
  exact ⟨T, h, hT, (hall T h hT).2.2.1, (hall T h hT).2.2.2.1⟩

end ScalarCollapse.CauchyCheck
