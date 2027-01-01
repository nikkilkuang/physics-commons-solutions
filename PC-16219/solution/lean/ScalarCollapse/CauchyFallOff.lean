import ScalarCollapse.CauchyExamples
import ScalarCollapse.NullInfinity

/-!
# The usual fall-off conditions, and the two main theorems on Cauchy data with these conditions

`CauchyDev.FallOff` is asymptotic flatness of order `ω` in the usual form, as a condition on the Cauchy data only.
`CauchyDev.FallOff.asympFlatWith`: it implies condition (C) of `solution.md`, section 8 (`AsympFlatWith`), for every `ω > 0`,
with constants that depend only on the given ones. So the two main theorems on Cauchy data hold with this condition:

* `CauchyDev.no_blow_up_at_infinity`: a complete solution does not blow up at infinity;
* `CauchyDev.critical_solution_naked_singularity`: the critical solution of a family that leads from a complete solution to
  a black hole is a naked singularity. Assumed are one fall-off bound for the whole family, and two facts about the initial
  value problem that are proved on paper only (`Maximal`, `ContDepAt`).

"Complete" means here that the radial null geodesics are complete (`CauchyDev.Complete`). `CauchyGeodesicComplete.lean` contains
the same two theorems with future causal geodesic completeness, as the problem is posed.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

/-- **Asymptotic flatness of order `ω` in the usual form**, with the constants `K` and `s0`. The point `(-s, s)` of `Σ` is the
sphere with proper distance `s` from the centre, and `n = ∂_u + ∂_v` is the future unit normal of `Σ`. For `s ≥ s0`:

* `r/s - 1`, `dr/ds - 1`, `n(r)` and `φ` are bounded by `K s^{-ω}`;
* `d²r/ds²`, `d n(r)/ds`, `dφ/ds` and `n(φ)` are bounded by `K s^{-ω-1}`;
* `d²φ/ds²` and `d n(φ)/ds` are bounded by `K s^{-ω-2}`.

In other words: the metric `ds² + r² dS²` of `Σ` differs from the flat metric `ds² + s² dS²` by `O(s^{-ω})`, and `φ = O(s^{-ω})`;
the second fundamental form, whose angular part is `r n(r) dS²`, and `n(φ)` are `O(s^{-ω-1})`; and each derivative along `Σ` gains a
factor `1/s`. (Nothing is asked of the radial part of the second fundamental form; by the momentum constraint it is
`O(s^{-ω-1})`, too. If the mass `M` is positive, then `r/s - 1` is about `-M log s / s`, so the condition can hold only for
`ω < 1`; for a smaller `ω` it is weaker.) -/
def FallOff (S : CauchyDev) (ω K s0 : ℝ) : Prop := ∀ s, s0 ≤ s →
  |S.r (-s) s / s - 1| ≤ K * s ^ (-ω) ∧
  |deriv (fun t => S.r (-t) t) s - 1| ≤ K * s ^ (-ω) ∧
  |S.nu (-s) s + S.lam (-s) s| ≤ K * s ^ (-ω) ∧
  |S.φ (-s) s| ≤ K * s ^ (-ω) ∧
  |deriv (deriv fun t => S.r (-t) t) s| ≤ K * s ^ (-ω - 1) ∧
  |deriv (fun t => S.nu (-t) t + S.lam (-t) t) s| ≤ K * s ^ (-ω - 1) ∧
  |deriv (fun t => S.φ (-t) t) s| ≤ K * s ^ (-ω - 1) ∧
  |S.φu (-s) s + S.φv (-s) s| ≤ K * s ^ (-ω - 1) ∧
  |deriv (deriv fun t => S.φ (-t) t) s| ≤ K * s ^ (-ω - 2) ∧
  |deriv (fun t => S.φu (-t) t + S.φv (-t) t) s| ≤ K * s ^ (-ω - 2)

namespace FallOffAux

lemma weight0 {s x K ω : ℝ} (hs : 0 < s) (h : |x| ≤ K * s ^ (-ω)) : s ^ ω * |x| ≤ K := by
  have hp := Real.rpow_pos_of_pos hs ω
  have h1 := mul_le_mul_of_nonneg_left h hp.le
  have e : s ^ ω * (K * s ^ (-ω)) = K := by
    rw [Real.rpow_neg hs.le]; field_simp
  rwa [e] at h1

lemma weight1 {s x K ω : ℝ} (hs : 0 < s) (h : |x| ≤ K * s ^ (-ω - 1)) : s * s ^ ω * |x| ≤ K := by
  have hp := Real.rpow_pos_of_pos hs ω
  have h1 := mul_le_mul_of_nonneg_left h (mul_pos hs hp).le
  have e : s * s ^ ω * (K * s ^ (-ω - 1)) = K := by
    rw [Real.rpow_sub_one hs.ne', Real.rpow_neg hs.le]; field_simp
  rwa [e] at h1

lemma weight2 {s x K ω : ℝ} (hs : 0 < s) (h : |x| ≤ K * s ^ (-ω - 2)) : s ^ 2 * s ^ ω * |x| ≤ K := by
  have hp := Real.rpow_pos_of_pos hs ω
  have h1 := mul_le_mul_of_nonneg_left h (mul_pos (pow_pos hs 2) hp).le
  have e : s ^ 2 * s ^ ω * (K * s ^ (-ω - 2)) = K := by
    rw [Real.rpow_sub hs, Real.rpow_two, Real.rpow_neg hs.le]; field_simp
  rwa [e] at h1

/-- Bounds for `a`, `b` from bounds for `a + b`, `b - a`. -/
lemma half {w a b K : ℝ} (hw : 0 ≤ w) (e1 : w * |a + b| ≤ K) (e2 : w * |b - a| ≤ K) :
    w * |a| ≤ K ∧ w * |b| ≤ K := by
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

lemma small {p x K : ℝ} (hK : 1 ≤ K) (hp : 8 * K ≤ p) (h : p * |x| ≤ K) : |x| ≤ 1 / 8 := by
  have h1 : 8 * K * |x| ≤ K := (mul_le_mul_of_nonneg_right hp (abs_nonneg _)).trans h
  have h2 : K * (8 * |x|) ≤ K * 1 := by linarith
  have h3 := le_of_mul_le_mul_left h2 (by linarith)
  linarith

/-- The algebra at one point of `Σ`; `p = s^ω ≥ 8K`. -/
lemma alg {s p K r l n lv nuu ruv fu fv fuu fuv fvv : ℝ} (hK : 1 ≤ K) (hs : 0 < s) (hp : 8 * K ≤ p)
    (a0 : p * |r / s - 1| ≤ K) (a1 : p * |l - n - 1| ≤ K) (a2 : p * |n + l| ≤ K)
    (e_uv : r * ruv + l * n = -1 / 4) (e_f : r * fuv + l * fu + n * fv = 0)
    (c4 : s * p * |lv - ruv - (ruv - nuu)| ≤ K) (c5 : s * p * |ruv - nuu + (lv - ruv)| ≤ K)
    (c6 : s * p * |fv - fu| ≤ K) (c7 : s * p * |fu + fv| ≤ K)
    (c8 : s ^ 2 * p * |fvv - fuv - (fuv - fuu)| ≤ K)
    (c9 : s ^ 2 * p * |fuv - fuu + (fvv - fuv)| ≤ K) :
    (3 / 8 ≤ l ∧ l ≤ 5 / 8) ∧ (3 / 8 ≤ -n ∧ -n ≤ 5 / 8) ∧ (0 ≤ r ∧ r ≤ 2 * s) ∧
    s * |lv| ≤ 3 * K ∧ s * p * |fu| ≤ K ∧ s * p * |fv| ≤ K ∧ s ^ 2 * p * |fvv| ≤ 3 * K := by
  have hpp : 0 < p := by linarith
  obtain ⟨b1, b2⟩ := abs_le.1 (small hK hp a0)
  obtain ⟨b3, b4⟩ := abs_le.1 (small hK hp a1)
  obtain ⟨b5, b6⟩ := abs_le.1 (small hK hp a2)
  have hr1 : 7 / 8 * s ≤ r := by
    have h1 : 7 / 8 ≤ r / s := by linarith
    rwa [le_div_iff₀ hs] at h1
  have hr2 : r ≤ 9 / 8 * s := by
    have h1 : r / s ≤ 9 / 8 := by linarith
    rwa [div_le_iff₀ hs] at h1
  have hrp : 0 < r := by linarith
  have l1 : 3 / 8 ≤ l := by linarith
  have l2 : l ≤ 5 / 8 := by linarith
  have n1 : 3 / 8 ≤ -n := by linarith
  have n2 : -n ≤ 5 / 8 := by linarith
  obtain ⟨hpu, hpv⟩ := half (by positivity) c7 c6
  have q1 : 9 / 64 ≤ l * -n := by nlinarith
  have q2 : l * -n ≤ 25 / 64 := by nlinarith
  -- `∂_u ∂_v r`
  have hruv : s * |ruv| ≤ 1 := by
    have e1 : r * |ruv| ≤ 25 / 64 := by
      have e0 : r * |ruv| = |r * ruv| := by rw [abs_mul, abs_of_pos hrp]
      rw [e0, abs_le]
      constructor <;> linarith
    have e2 : 7 / 8 * s * |ruv| ≤ r * |ruv| := mul_le_mul_of_nonneg_right hr1 (abs_nonneg _)
    linarith
  -- `∂_v² r`
  have hl' : s * p * |lv - ruv| ≤ K := (half (by positivity) c5 c4).2
  have hl'' : s * |lv - ruv| ≤ 1 := by
    have h1 : 8 * K * (s * |lv - ruv|) ≤ p * (s * |lv - ruv|) :=
      mul_le_mul_of_nonneg_right hp (by positivity)
    have h2 : K * (8 * (s * |lv - ruv|)) ≤ K * 1 := by linarith
    have h3 := le_of_mul_le_mul_left h2 (by linarith)
    have h4 : 0 ≤ s * |lv - ruv| := by positivity
    linarith
  -- `∂_u ∂_v φ`
  have hfuv : s ^ 2 * p * |fuv| ≤ 2 * K := by
    have e1 : r * |fuv| ≤ 5 / 8 * |fu| + 5 / 8 * |fv| := by
      have e0 : r * |fuv| = |l * fu + n * fv| := by
        rw [show l * fu + n * fv = -(r * fuv) by linarith, abs_neg, abs_mul, abs_of_pos hrp]
      rw [e0]
      refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
      · rw [abs_mul, abs_of_nonneg (by linarith : 0 ≤ l)]
        exact mul_le_mul_of_nonneg_right l2 (abs_nonneg _)
      · rw [abs_mul, abs_of_nonpos (by linarith : n ≤ 0)]
        exact mul_le_mul_of_nonneg_right n2 (abs_nonneg _)
    have e3 : 7 / 8 * s * |fuv| ≤ r * |fuv| := mul_le_mul_of_nonneg_right hr1 (abs_nonneg _)
    have e4 := mul_le_mul_of_nonneg_left (e3.trans e1) (show 0 ≤ s * p by positivity)
    have e5 : s * p * (7 / 8 * s * |fuv|) = 7 / 8 * (s ^ 2 * p * |fuv|) := by ring
    have e6 : s * p * (5 / 8 * |fu| + 5 / 8 * |fv|) =
        5 / 8 * (s * p * |fu|) + 5 / 8 * (s * p * |fv|) := by ring
    rw [e5, e6] at e4
    linarith
  -- `∂_v² φ`
  have hf' : s ^ 2 * p * |fvv - fuv| ≤ K := (half (by positivity) c9 c8).2
  refine ⟨⟨l1, l2⟩, ⟨n1, n2⟩, ⟨hrp.le, by linarith⟩, ?_, hpu, hpv, ?_⟩
  · have t : |lv| ≤ |lv - ruv| + |ruv| := by
      have := abs_add_le (lv - ruv) ruv
      rwa [sub_add_cancel] at this
    have t1 := mul_le_mul_of_nonneg_left t hs.le
    rw [mul_add] at t1
    linarith
  · have t : |fvv| ≤ |fvv - fuv| + |fuv| := by
      have := abs_add_le (fvv - fuv) fuv
      rwa [sub_add_cancel] at this
    have t1 := mul_le_mul_of_nonneg_left t (show 0 ≤ s ^ 2 * p by positivity)
    rw [mul_add] at t1
    linarith

/-- The derivative of `α` along `Σ`. -/
lemma al_along (S : CauchyDev) {s : ℝ} (hs : 0 < s) (hl : S.lam (-s) s ≠ 0) :
    HasDerivAt (fun t => S.al (-t) t) (S.al_v (-s) s - S.al_u (-s) s) s := by
  refine ((S.along S.φ_C1 hs).add (((S.along S.r_C1 hs).mul (S.along S.φv_C1 hs)).div
    (S.along S.lam_C1 hs) hl)).congr_deriv ?_
  simp only [Pi.mul_apply]
  unfold al_v al_u
  field_simp
  ring

end FallOffAux

open FallOffAux in
/-- **The usual fall-off implies condition (C)**, for every order `ω > 0`, with constants that depend only on `ω`, `K` and `s0`. -/
theorem FallOff.asympFlatWith {ω K s0 : ℝ} (hω : 0 < ω) :
    ∃ K' s0' : ℝ, 1 ≤ K' ∧ 1 ≤ s0' ∧ ∀ S : CauchyDev, S.FallOff ω K s0 → S.AsympFlatWith ω K' s0' := by
  obtain ⟨K1, hK1⟩ : ∃ K1, K1 = max K 1 := ⟨_, rfl⟩
  have h1K : 1 ≤ K1 := by rw [hK1]; exact le_max_right _ _
  have hKK : K ≤ K1 := by rw [hK1]; exact le_max_left _ _
  obtain ⟨M, hM⟩ : ∃ M, M = 3 * K1 := ⟨_, rfl⟩
  have hM1 : 1 ≤ M := by linarith
  have hM0 : 0 < M := by linarith
  obtain ⟨K', hK'⟩ : ∃ K', K' = 2 * M + 2 * M ^ 2 + 2 * M ^ 4 + 2 * M ^ 5 := ⟨_, rfl⟩
  have hMK : M ≤ K' := by
    have : 0 ≤ M + 2 * M ^ 2 + 2 * M ^ 4 + 2 * M ^ 5 := by positivity
    linarith
  have hMC : M + 2 * M ^ 2 ≤ K' := by
    have : 0 ≤ M + 2 * M ^ 4 + 2 * M ^ 5 := by positivity
    linarith
  refine ⟨K', max (max s0 1) ((8 * K1) ^ ω⁻¹), by linarith,
    (le_max_right s0 1).trans (le_max_left _ _), fun S h s hs => ?_⟩
  have hs0 : s0 ≤ s := ((le_max_left s0 1).trans (le_max_left _ _)).trans hs
  have hs1 : 1 ≤ s := ((le_max_right s0 1).trans (le_max_left _ _)).trans hs
  have hsp : 0 < s := by linarith
  have hsω : 8 * K1 ≤ s ^ ω := by
    have h0 : 0 ≤ (8 * K1) ^ ω⁻¹ := Real.rpow_nonneg (by linarith) _
    have h2 := Real.rpow_le_rpow h0 ((le_max_right _ _).trans hs) hω.le
    rwa [Real.rpow_inv_rpow (by linarith) hω.ne'] at h2
  have hp : 0 ≤ s ^ ω := by linarith
  -- the data in terms of null derivatives
  have dR : ∀ s, 0 < s → HasDerivAt (fun t => S.r (-t) t) (S.lam (-s) s - S.nu (-s) s) s :=
    fun s hs => S.along S.r_C1 hs
  have df : ∀ s, 0 < s → HasDerivAt (fun t => S.φ (-t) t) (S.φv (-s) s - S.φu (-s) s) s :=
    fun s hs => S.along S.φ_C1 hs
  have dl := S.along S.lam_C1 hsp
  have dn := S.along S.nu_C1 hsp
  have dpu := S.along S.φu_C1 hsp
  have dpv := S.along S.φv_C1 hsp
  have ddR : deriv (deriv fun t => S.r (-t) t) s =
      (S.lamv (-s) s - S.ruv (-s) s) - (S.ruv (-s) s - S.nuu (-s) s) := by
    refine HasDerivAt.deriv ((dl.sub dn).congr_of_eventuallyEq ?_)
    filter_upwards [lt_mem_nhds hsp] with t ht
    exact (dR t ht).deriv
  have ddf : deriv (deriv fun t => S.φ (-t) t) s =
      (S.φvv (-s) s - S.φuv (-s) s) - (S.φuv (-s) s - S.φuu (-s) s) := by
    refine HasDerivAt.deriv ((dpv.sub dpu).congr_of_eventuallyEq ?_)
    filter_upwards [lt_mem_nhds hsp] with t ht
    exact (df t ht).deriv
  have dN : deriv (fun t => S.nu (-t) t + S.lam (-t) t) s =
      (S.ruv (-s) s - S.nuu (-s) s) + (S.lamv (-s) s - S.ruv (-s) s) := (dn.add dl).deriv
  have dP : deriv (fun t => S.φu (-t) t + S.φv (-t) t) s =
      (S.φuv (-s) s - S.φuu (-s) s) + (S.φvv (-s) s - S.φuv (-s) s) := (dpu.add dpv).deriv
  obtain ⟨a0, a1, a2, a3, c4, c5, c6, c7, c8, c9⟩ := h s hs0
  rw [(dR s hsp).deriv] at a1
  rw [ddR] at c4
  rw [dN] at c5
  rw [(df s hsp).deriv] at c6
  rw [ddf] at c8
  rw [dP] at c9
  have mono : ∀ {x e : ℝ}, x ≤ K * s ^ e → x ≤ K1 * s ^ e := fun hx =>
    hx.trans (mul_le_mul_of_nonneg_right hKK (Real.rpow_nonneg hsp.le _))
  have hD := S.D_init s hsp.le
  have e_uv := S.eq_uv (-s) s hD
  rw [S.Om_init s hsp.le] at e_uv
  obtain ⟨⟨l1, l2⟩, ⟨n1, n2⟩, ⟨hr0, hr2⟩, g1, g2, g3, g4⟩ := alg h1K hsp hsω
    (weight0 hsp (mono a0)) (weight0 hsp (mono a1)) (weight0 hsp (mono a2)) e_uv (S.eq_φ (-s) s hD)
    (weight1 hsp (mono c4)) (weight1 hsp (mono c5)) (weight1 hsp (mono c6)) (weight1 hsp (mono c7))
    (weight2 hsp (mono c8)) (weight2 hsp (mono c9))
  have hφ : s ^ ω * |S.φ (-s) s| ≤ M := (weight0 hsp (mono a3)).trans (by linarith)
  have hl0 : 0 < S.lam (-s) s := by linarith
  have hMinv : 1 / M ≤ 3 / 8 := by
    rw [div_le_iff₀ hM0]; linarith
  have hinv' : 1 / K' ≤ 1 / M := one_div_le_one_div_of_le hM0 hMK
  have hl3 : |1 / S.lam (-s) s| ≤ M := CauchyExamples.abs_inv_le hM0 (hMinv.trans l1)
  have hn3 : |1 / S.nu (-s) s| ≤ M := by
    have := CauchyExamples.abs_inv_le hM0 (hMinv.trans n1)
    rwa [one_div_neg_eq_neg_one_div, abs_neg] at this
  have hl4 : |S.lam (-s) s| ≤ M := by rw [abs_of_pos hl0]; linarith
  have hn4 : |S.nu (-s) s| ≤ M := by rw [abs_of_neg (by linarith)]; linarith
  have g1' : s * |S.lamv (-s) s| ≤ M := by linarith
  have g2' : s * s ^ ω * |S.φu (-s) s| ≤ M := by linarith
  have g3' : s * s ^ ω * |S.φv (-s) s| ≤ M := by linarith
  have g4' : s ^ 2 * s ^ ω * |S.φvv (-s) s| ≤ M := by linarith
  refine ⟨(hinv'.trans hMinv).trans l1, by linarith, (hinv'.trans hMinv).trans n1, by linarith,
    hφ.trans hMK,
    (CauchyExamples.bound_al hM0 hp hsp.le hr0 hr2 hl3 hφ g3' (by norm_num)).trans hMC,
    (CauchyExamples.bound_al hM0 hp hsp.le hr0 hr2 hn3 hφ g2' (by norm_num)).trans hMC, ?_⟩
  rw [(al_along S hsp hl0.ne').deriv, Real.rpow_add_one hsp.ne' ω, S.al_u_eq hD hl0.ne',
    S.Om_init s hsp.le, hK']
  exact CauchyExamples.bound_deriv hM1 hp hsp.le hr0 hr2 (by norm_num) hl3 hl4 hn4 g1' g3' g4'

/-- **Alternative (b) cannot occur, for solutions whose radial null geodesics are complete.** Let `S` be a future development of
spherically symmetric Cauchy data on `ℝ³` with a regular centre, asymptotically flat of some order `ω > 1/2` in the usual sense
(`FallOff`), in which all radial null geodesics are complete to the future. (This holds if the spacetime is future causally
geodesically complete; see `alternative_b_excluded` in `CauchyGeodesicComplete.lean`.) Then the development is the whole
region between `Σ` and the centre, without trapped spheres. Its part `{u ≥ 0}`, the future of the outgoing cone from the
centre of `Σ`, is a `C¹` solution `T` in the coordinates of Luk–Oh.
`T` does not blow up at infinity (Luk–Oh, Definition 3.12), and it scatters globally in BV (their Definition 2.4 (2), (3) with
`R = ∞`). Moreover `1 - 2m/r ≥ gStar > 0` there. -/
theorem no_blow_up_at_infinity (S : CauchyDev) (hc : S.Complete) {ω K s0 : ℝ} (hω : 1 / 2 < ω)
    (hA : S.FallOff ω K s0) :
    (∀ u v, (u, v) ∈ E → (u, v) ∈ S.D ∧ 0 < S.lam u v) ∧
    (∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h) ∧
    ∀ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h → ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * T.m u v / T.r u v := by
  obtain ⟨K', s0', hK', hs0', h⟩ := FallOff.asympFlatWith (ω := ω) (K := K) (s0 := s0) (by linarith)
  obtain ⟨h1, h2, h3, h4⟩ := S.complete_scatters hc.1 hc.2 hω ⟨K', s0', hK', hs0', h S hA⟩
  refine ⟨fun u v huv => ⟨by rw [h1]; exact huv, h2 u v huv⟩, h3, fun T g hT => ?_⟩
  obtain ⟨-, -, h5, h6, h7⟩ := h4 T g hT
  exact ⟨h5, h6, h7⟩

/-- **Critical solutions are naked singularities; completeness of the radial null geodesics.** Let `S t`, `t ∈ [0,1]`, be a family of
developments of spherically symmetric Cauchy data on `ℝ³` with a regular centre. The data are asymptotically flat of an order
`ω > 1/2` in the usual sense, with constants that do not depend on `t` (`FallOff`). The developments have two properties of
the maximal developments of a continuous family of data, which are proved on paper only: two extension principles (`Maximal`)
and continuous dependence on compact sets (`ContDepAt`). Suppose that `S 0` is complete and that `S 1` contains a black hole
region. Let `ts` be the critical parameter, the supremum of all `t` for which `S t` is complete. Then `0 < ts < 1`, and the
critical solution `S ts` is not complete, contains no black hole region, has an incomplete null infinity, and is a naked
singularity in the sense of `CauchyDev.NakedSingularity`. ("Complete" means `Complete`. The same theorem with future causal
geodesic completeness is `critical_solution_alternative_a` in `CauchyGeodesicComplete.lean`.) -/
theorem critical_solution_naked_singularity (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal) (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).FallOff ω K s0)
    (h0 : (S 0).Complete) (h1 : (S 1).HasBlackHole) :
    ∃ ts, 0 < ts ∧ ts < 1 ∧ IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).Complete} ts ∧
      ¬ (S ts).Complete ∧ ¬ (S ts).HasBlackHole ∧ ¬ (S ts).NullInfinityComplete ∧
      ∃ us, (S ts).NakedSingularity us := by
  obtain ⟨K', s0', hK', hs0', h⟩ := FallOff.asympFlatWith (ω := ω) (K := K) (s0 := s0) (by linarith)
  exact interpolating_family_naked_singularity S hmax hdep hω hK' hs0' (fun t ht => h (S t) (hA t ht)) h0 h1

end CauchyDev

end ScalarCollapse
