import ScalarCollapse.LocLip

/-!
# The truncated system has a solution on every region `QQ V V`

The proof is Banach's fixed point theorem in the complete space `C(QQ V V, ℝ × ℝ)`. For
`f` in this space let `(l, a)(u, v) = e^{κ(u-1)} f(u, v)`, where `κ = 2K` and `K` is the constant
of `lip_trunc` for intervals of length at most `V - 1`. The right side of the integral equation for
`(l, a)`, multiplied by `e^{-κ(u-1)}`, is again in this space (`cont_FlT`, `cont_FaT`,
`cont_int_u`), and this map is a contraction with factor `1/2`, because
`e^{-κ(u-1)} ∫_1^u K e^{κ(s-1)} ds ≤ 1/2`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

namespace LocExist

/-- Banach's fixed point theorem for a contraction with factor `1/2`. -/
private lemma exists_fixed {X : Type*} [MetricSpace X] [CompleteSpace X] (x₀ : X) {T : X → X}
    (hT : ∀ x y, dist (T x) (T y) ≤ 1 / 2 * dist x y) : ∃ x, T x = x := by
  have hs : ∀ n, dist (T^[n] x₀) (T^[n + 1] x₀) ≤ dist x₀ (T x₀) * (1 / 2) ^ n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have h := hT (T^[n] x₀) (T^[n + 1] x₀)
      rw [← Function.iterate_succ_apply' T n, ← Function.iterate_succ_apply' T (n + 1)] at h
      calc dist (T^[n + 1] x₀) (T^[n + 1 + 1] x₀)
          ≤ 1 / 2 * dist (T^[n] x₀) (T^[n + 1] x₀) := h
        _ ≤ 1 / 2 * (dist x₀ (T x₀) * (1 / 2) ^ n) := by gcongr
        _ = dist x₀ (T x₀) * (1 / 2) ^ (n + 1) := by ring
  obtain ⟨x, hx⟩ := cauchySeq_tendsto_of_complete
    (cauchySeq_of_le_geometric (1 / 2) (dist x₀ (T x₀)) (by norm_num) hs)
  have hc : Continuous T :=
    (LipschitzWith.of_dist_le_mul (K := 1 / 2) (f := T) (by simpa using hT)).continuous
  refine ⟨x, tendsto_nhds_unique (f := fun n => T^[n + 1] x₀) (l := atTop) ?_
    (hx.comp (tendsto_add_atTop_nat 1))⟩
  have h := (hc.tendsto x).comp hx
  refine h.congr (fun n => ?_)
  exact (Function.iterate_succ_apply' T n x₀).symm

private lemma compactSpace_QQ (U V : ℝ) : CompactSpace (QQ U V) :=
  isCompact_iff_compactSpace.mp (isCompact_QQ U V)

attribute [local instance] compactSpace_QQ

open Classical in
/-- A continuous function on `QQ V V`, extended by `0`. -/
private def xt {V : ℝ} (f : C(QQ V V, ℝ × ℝ)) (u v : ℝ) : ℝ × ℝ :=
  if h : (u, v) ∈ QQ V V then f ⟨(u, v), h⟩ else 0

private lemma xt_eq {V : ℝ} (f : C(QQ V V, ℝ × ℝ)) {u v : ℝ} (h : (u, v) ∈ QQ V V) :
    xt f u v = f ⟨(u, v), h⟩ := dite_eq_left h

private lemma cont_xt {V : ℝ} (f : C(QQ V V, ℝ × ℝ)) :
    ContinuousOn (fun p : ℝ × ℝ => xt f p.1 p.2) (QQ V V) := by
  rw [continuousOn_iff_continuous_domRestrict]
  have h : (QQ V V).domRestrict (fun p : ℝ × ℝ => xt f p.1 p.2) = f := by
    funext p
    exact xt_eq f p.2
  rw [h]
  exact f.continuous

/-- The first component, with the weight `e^{κ(u-1)}`. -/
private def lY {V : ℝ} (κ : ℝ) (f : C(QQ V V, ℝ × ℝ)) (u v : ℝ) : ℝ :=
  Real.exp (κ * (u - 1)) * (xt f u v).1

/-- The second component, with the weight `e^{κ(u-1)}`. -/
private def aY {V : ℝ} (κ : ℝ) (f : C(QQ V V, ℝ × ℝ)) (u v : ℝ) : ℝ :=
  Real.exp (κ * (u - 1)) * (xt f u v).2

private lemma cont_lY {V : ℝ} (κ : ℝ) (f : C(QQ V V, ℝ × ℝ)) : CQ (lY κ f) V V := by
  have h : ContinuousOn (fun p : ℝ × ℝ => Real.exp (κ * (p.1 - 1))) (QQ V V) :=
    Continuous.continuousOn (by fun_prop)
  exact h.mul (cont_xt f).fst

private lemma cont_aY {V : ℝ} (κ : ℝ) (f : C(QQ V V, ℝ × ℝ)) : CQ (aY κ f) V V := by
  have h : ContinuousOn (fun p : ℝ × ℝ => Real.exp (κ * (p.1 - 1))) (QQ V V) :=
    Continuous.continuousOn (by fun_prop)
  exact h.mul (cont_xt f).snd

private lemma lY_eq {V : ℝ} (κ : ℝ) (f : C(QQ V V, ℝ × ℝ)) {u v : ℝ} (h : (u, v) ∈ QQ V V) :
    lY κ f u v = Real.exp (κ * (u - 1)) * (f ⟨(u, v), h⟩).1 := by
  unfold lY
  rw [xt_eq f h]

private lemma aY_eq {V : ℝ} (κ : ℝ) (f : C(QQ V V, ℝ × ℝ)) {u v : ℝ} (h : (u, v) ∈ QQ V V) :
    aY κ f u v = Real.exp (κ * (u - 1)) * (f ⟨(u, v), h⟩).2 := by
  unfold aY
  rw [xt_eq f h]

private lemma dist_lY {V : ℝ} (κ : ℝ) (f f' : C(QQ V V, ℝ × ℝ)) {u v : ℝ} (h : (u, v) ∈ QQ V V) :
    |lY κ f u v - lY κ f' u v| ≤ Real.exp (κ * (u - 1)) * dist f f' ∧
    |aY κ f u v - aY κ f' u v| ≤ Real.exp (κ * (u - 1)) * dist f f' := by
  have h1 : dist (f ⟨(u, v), h⟩) (f' ⟨(u, v), h⟩) ≤ dist f f' := ContinuousMap.dist_apply_le_dist _
  rw [Prod.dist_eq, max_le_iff, Real.dist_eq, Real.dist_eq] at h1
  rw [lY_eq κ f h, lY_eq κ f' h, aY_eq κ f h, aY_eq κ f' h, ← mul_sub, ← mul_sub, abs_mul,
    abs_mul, abs_of_pos (Real.exp_pos _)]
  exact ⟨mul_le_mul_of_nonneg_left h1.1 (Real.exp_pos _).le,
    mul_le_mul_of_nonneg_left h1.2 (Real.exp_pos _).le⟩

/-- A slice of a continuous function on `QQ U V` is continuous. -/
private lemma slice {F : ℝ → ℝ → ℝ} {U V s v : ℝ} (hF : CQ F U V) (h1 : 1 ≤ s) (h2 : s ≤ U)
    (h3 : v ≤ V) : ContinuousOn (F s) (Icc s v) := by
  have h : MapsTo (fun y : ℝ => ((s, y) : ℝ × ℝ)) (Icc s v) (QQ U V) :=
    fun y hy => ⟨h1, h2, hy.1, hy.2.trans h3⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) hF (by fun_prop) h

/-- The estimate that makes the weighted map a contraction. -/
private lemma weight_bound {κ D u : ℝ} (hu : 1 ≤ u) (hD : 0 ≤ D) {G G' : ℝ → ℝ}
    (hG : IntervalIntegrable G volume 1 u) (hG' : IntervalIntegrable G' volume 1 u)
    (h : ∀ s ∈ Icc 1 u, |G s - G' s| ≤ κ / 2 * (Real.exp (κ * (s - 1)) * D)) :
    Real.exp (-(κ * (u - 1))) * |(∫ s in (1 : ℝ)..u, G s) - ∫ s in (1 : ℝ)..u, G' s| ≤
      1 / 2 * D := by
  have hi : IntervalIntegrable (fun s : ℝ => κ / 2 * (Real.exp (κ * (s - 1)) * D)) volume 1 u :=
    Continuous.intervalIntegrable (by fun_prop) _ _
  have h1 : (∫ s in (1 : ℝ)..u, κ / 2 * (Real.exp (κ * (s - 1)) * D)) =
      (Real.exp (κ * (u - 1)) - 1) * D / 2 := by
    have hd : ∀ s ∈ uIcc 1 u, HasDerivAt (fun s : ℝ => Real.exp (κ * (s - 1)) * D / 2)
        (κ / 2 * (Real.exp (κ * (s - 1)) * D)) s := by
      intro s _
      have h2 : HasDerivAt (fun s : ℝ => κ * (s - 1)) κ s := by
        simpa using ((hasDerivAt_id s).sub_const 1).const_mul κ
      refine ((h2.exp.mul_const D).div_const 2).congr_deriv ?_
      ring
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd hi]
    simp only [sub_self, mul_zero, Real.exp_zero]
    ring
  have h2 : |(∫ s in (1 : ℝ)..u, G s) - ∫ s in (1 : ℝ)..u, G' s| ≤
      (Real.exp (κ * (u - 1)) - 1) * D / 2 := by
    rw [← intervalIntegral.integral_sub hG hG', ← h1, ← Real.norm_eq_abs]
    refine intervalIntegral.norm_integral_le_of_norm_le hu ?_ hi
    exact ae_of_all _ (fun s hs => h s ⟨hs.1.le, hs.2⟩)
  have h3 : Real.exp (-(κ * (u - 1))) * Real.exp (κ * (u - 1)) = 1 := by
    rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
  have h4 : 0 ≤ Real.exp (-(κ * (u - 1))) * D := mul_nonneg (Real.exp_pos _).le hD
  calc Real.exp (-(κ * (u - 1))) * |(∫ s in (1 : ℝ)..u, G s) - ∫ s in (1 : ℝ)..u, G' s|
      ≤ Real.exp (-(κ * (u - 1))) * ((Real.exp (κ * (u - 1)) - 1) * D / 2) :=
        mul_le_mul_of_nonneg_left h2 (Real.exp_pos _).le
    _ = (Real.exp (-(κ * (u - 1))) * Real.exp (κ * (u - 1))) * D / 2 -
        Real.exp (-(κ * (u - 1))) * D / 2 := by ring
    _ = D / 2 - Real.exp (-(κ * (u - 1))) * D / 2 := by rw [h3, one_mul]
    _ ≤ 1 / 2 * D := by linarith

end LocExist

attribute [local instance] LocExist.compactSpace_QQ

open LocExist in
theorem exists_TSol {N V : ℝ} (hN : 1 ≤ N) (hV : 1 ≤ V) {dψ : ℝ → ℝ}
    (hd : ContinuousOn dψ (Icc 1 V)) : ∃ l a : ℝ → ℝ → ℝ, TSol N dψ V V l a := by
  obtain ⟨K, hK, hlip⟩ := lip_trunc hN (V - 1)
  obtain ⟨κ, hκ⟩ : ∃ κ : ℝ, κ / 2 = K := ⟨2 * K, by ring⟩
  -- the right sides are continuous on `QQ V V`
  have c1 : ∀ f : C(QQ V V, ℝ × ℝ), CQ (fun u v => FlT N (lY κ f u) (aY κ f u) u v) V V :=
    fun f => cont_FlT hN hV le_rfl (cont_lY κ f) (cont_aY κ f)
  have c2 : ∀ f : C(QQ V V, ℝ × ℝ), CQ (fun u v => FaT N (lY κ f u) (aY κ f u) u v) V V :=
    fun f => cont_FaT hN hV le_rfl (cont_lY κ f) (cont_aY κ f)
  -- the integral equation, multiplied by the weight `e^{-κ(u-1)}`
  have ex : ∀ f : C(QQ V V, ℝ × ℝ), ∃ g : C(QQ V V, ℝ × ℝ), ∀ (u v : ℝ) (h : (u, v) ∈ QQ V V),
      g ⟨(u, v), h⟩ =
        (Real.exp (-(κ * (u - 1))) *
          (1 / 2 + ∫ s in (1 : ℝ)..u, FlT N (lY κ f s) (aY κ f s) s v),
         Real.exp (-(κ * (u - 1))) *
          (4 * dψ v + ∫ s in (1 : ℝ)..u, FaT N (lY κ f s) (aY κ f s) s v)) := by
    intro f
    have i1 := cont_int_u (c1 f).co (c1 f).oo
    have i2 := cont_int_u (c2 f).co (c2 f).oo
    have hdψ : ContinuousOn (fun p : ℝ × ℝ => dψ p.2) (QQ V V) :=
      hd.comp continuousOn_snd (fun p hp => ⟨hp.1.trans hp.2.2.1, hp.2.2.2⟩)
    have he : ContinuousOn (fun p : ℝ × ℝ => Real.exp (-(κ * (p.1 - 1)))) (QQ V V) :=
      Continuous.continuousOn (by fun_prop)
    have hc : ContinuousOn (fun p : ℝ × ℝ =>
        (Real.exp (-(κ * (p.1 - 1))) *
          (1 / 2 + ∫ s in (1 : ℝ)..p.1, FlT N (lY κ f s) (aY κ f s) s p.2),
         Real.exp (-(κ * (p.1 - 1))) *
          (4 * dψ p.2 + ∫ s in (1 : ℝ)..p.1, FaT N (lY κ f s) (aY κ f s) s p.2))) (QQ V V) :=
      (he.mul (continuousOn_const.add i1)).prodMk
        (he.mul ((continuousOn_const.mul hdψ).add i2))
    exact ⟨⟨_, continuousOn_iff_continuous_domRestrict.mp hc⟩, fun u v h => rfl⟩
  choose T hT using ex
  -- it is a contraction
  have hc : ∀ f f', dist (T f) (T f') ≤ 1 / 2 * dist f f' := by
    intro f f'
    rw [ContinuousMap.dist_le (by positivity)]
    rintro ⟨⟨u, v⟩, h⟩
    have h1 : 1 ≤ u := h.1
    have h2 : u ≤ V := h.2.1
    have h3 : u ≤ v := h.2.2.1
    have h4 : v ≤ V := h.2.2.2
    have hb : ∀ s ∈ Icc 1 u,
        |FlT N (lY κ f s) (aY κ f s) s v - FlT N (lY κ f' s) (aY κ f' s) s v| ≤
          κ / 2 * (Real.exp (κ * (s - 1)) * dist f f') ∧
        |FaT N (lY κ f s) (aY κ f s) s v - FaT N (lY κ f' s) (aY κ f' s) s v| ≤
          κ / 2 * (Real.exp (κ * (s - 1)) * dist f f') := by
      intro s hs
      have hsV : s ≤ V := hs.2.trans h2
      have hsv : s ≤ v := hs.2.trans h3
      have hW : v - s ≤ V - 1 := by linarith [hs.1]
      have hl := hlip s v (Real.exp (κ * (s - 1)) * dist f f') (lY κ f s) (aY κ f s)
        (lY κ f' s) (aY κ f' s) hsv hW
        (slice (cont_lY κ f) hs.1 hsV h4) (slice (cont_aY κ f) hs.1 hsV h4)
        (slice (cont_lY κ f') hs.1 hsV h4) (slice (cont_aY κ f') hs.1 hsV h4)
        (fun y hy => dist_lY κ f f' ⟨hs.1, hsV, hy.1, hy.2.trans h4⟩)
      rw [hκ]
      exact ⟨hl.1, hl.2.1⟩
    rw [hT, hT, Prod.dist_eq, max_le_iff, Real.dist_eq, Real.dist_eq]
    constructor
    · rw [← mul_sub, abs_mul, abs_of_pos (Real.exp_pos _), add_sub_add_left_eq_sub]
      exact weight_bound h1 dist_nonneg (intervalIntegrable_u (c1 f).co (c1 f).oo h1 h2 h3 h4)
        (intervalIntegrable_u (c1 f').co (c1 f').oo h1 h2 h3 h4) (fun s hs => (hb s hs).1)
    · rw [← mul_sub, abs_mul, abs_of_pos (Real.exp_pos _), add_sub_add_left_eq_sub]
      exact weight_bound h1 dist_nonneg (intervalIntegrable_u (c2 f).co (c2 f).oo h1 h2 h3 h4)
        (intervalIntegrable_u (c2 f').co (c2 f').oo h1 h2 h3 h4) (fun s hs => (hb s hs).2)
  obtain ⟨f, hf⟩ := exists_fixed 0 hc
  have hex : ∀ u : ℝ, Real.exp (κ * (u - 1)) * Real.exp (-(κ * (u - 1))) = 1 := by
    intro u
    rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
  refine ⟨lY κ f, aY κ f, cont_lY κ f, cont_aY κ f, fun u v h => ?_, fun u v h => ?_⟩
  · have h1 := hT f u v h
    rw [hf] at h1
    rw [lY_eq κ f h, h1, ← mul_assoc, hex, one_mul]
  · have h1 := hT f u v h
    rw [hf] at h1
    rw [aY_eq κ f h, h1, ← mul_assoc, hex, one_mul]

end Loc
end ScalarCollapse
