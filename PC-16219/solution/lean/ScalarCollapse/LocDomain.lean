import ScalarCollapse.LocExist
import ScalarCollapse.LocStab

/-!
# The domain of the maximal solution of the system for `(l, a)`

`Dom dψ` is the set of all `(u, v)` for which a solution on the past `QQ u v` exists. It is
relatively open; the continuation criterion and continuous dependence on the data hold.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

variable {dψ : ℝ → ℝ} {u v : ℝ}

/-! ### Auxiliary lemmas -/

/-- The chosen solution agrees with every solution. -/
private lemma dom_D_eq {U V : ℝ} {l a : ℝ → ℝ → ℝ} (H : RSol dψ U V l a) (h : (u, v) ∈ QQ U V) :
    lD dψ u v = l u v ∧ aD dψ u v = a u v := by
  have hex : ∃ l a, RSol dψ u v l a := ⟨l, a, H.mono h⟩
  have hc : RSol dψ u v hex.choose hex.choose_spec.choose := hex.choose_spec.choose_spec
  have hmem : (u, v) ∈ QQ u v := ⟨h.1, le_rfl, h.2.2.1, le_rfl⟩
  have hu := hc.unique H hmem h
  unfold lD aD
  rw [dite_eq_left hex, dite_eq_left hex]
  exact hu

/-- A continuous function on `QQ U V` is continuous along the cones. -/
private lemma dom_cont_cone {F : ℝ → ℝ → ℝ} {U V : ℝ} (hF : CQ F U V) (h : (u, v) ∈ QQ U V) :
    ContinuousOn (F u) (Icc u v) := by
  have h1 : ContinuousOn (fun y : ℝ => ((u, y) : ℝ × ℝ)) (Icc u v) := by fun_prop
  have h2 : MapsTo (fun y : ℝ => ((u, y) : ℝ × ℝ)) (Icc u v) (QQ U V) :=
    fun y hy => ⟨h.1, h.2.1, hy.1, hy.2.trans h.2.2.2⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) hF h1 h2

/-- A continuous function on `QQ U V` is continuous along the ingoing rays. -/
private lemma dom_cont_ray {F : ℝ → ℝ → ℝ} {U V : ℝ} (hF : CQ F U V) (h : (u, v) ∈ QQ U V) :
    ContinuousOn (fun x => F x v) (Icc 1 u) := by
  have h1 : ContinuousOn (fun x : ℝ => ((x, v) : ℝ × ℝ)) (Icc 1 u) := by fun_prop
  have h2 : MapsTo (fun x : ℝ => ((x, v) : ℝ × ℝ)) (Icc 1 u) (QQ U V) :=
    fun x hx => ⟨hx.1, hx.2.trans h.2.1, hx.2.trans h.2.2.1, h.2.2.2⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) hF h1 h2

/-- The pasts of the points near `(u, v)` are in a given neighbourhood of the past of `(u, v)`. -/
private lemma dom_QQ_thick {O : Set (ℝ × ℝ)} (hO : IsOpen O) (h1 : 1 ≤ u) (h2 : u ≤ v)
    (hs : QQ u v ⊆ O) : ∃ ε, 0 < ε ∧ ∀ x y, x < u + ε → y < v + ε → QQ x y ⊆ O := by
  obtain ⟨ε, hε, hsub⟩ := (isCompact_QQ u v).exists_thickening_subset_open hO hs
  refine ⟨ε, hε, fun x y hx hy p hp => hsub ?_⟩
  obtain ⟨p1, p2⟩ := p
  obtain ⟨a1, a2, a3, a4⟩ := hp
  dsimp only at a1 a2 a3 a4
  have key : ∀ s t b : ℝ, s ≤ t → t < b + ε → |s - min s b| < ε := by
    intro s t b hst ht
    rw [abs_lt]
    rcases le_total s b with h | h
    · rw [min_eq_left h]
      constructor <;> linarith
    · rw [min_eq_right h]
      constructor <;> linarith
  rw [Metric.mem_thickening_iff]
  refine ⟨(min p1 u, min p2 v),
    ⟨le_min a1 h1, min_le_right _ _, min_le_min a3 h2, min_le_right _ _⟩, ?_⟩
  rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq]
  exact ⟨key p1 x u a2 hx, key p2 y v a4 hy⟩

/-- A lower bound of `l` at the vertex of `QQ U V` from a bound of `a` on `QQ U V`. -/
private lemma dom_l_lower {U V C W : ℝ} {l a : ℝ → ℝ → ℝ} (H : RSol dψ U V l a)
    (ha : ∀ x y, (x, y) ∈ QQ U V → |a x y| ≤ C) (hW : V - 1 ≤ W) :
    1 / 2 * Real.exp (-(Real.exp (C ^ 2 * W ^ 2) * C ^ 2 * W * W)) ≤ l U V := by
  have hU : 1 ≤ U := H.one_le
  have hUV : U ≤ V := H.le
  have hW0 : 0 ≤ W := by linarith
  set c' : ℝ := Real.exp (C ^ 2 * W ^ 2) * C ^ 2 * W with hc'
  have hc0 : 0 ≤ c' := by positivity
  have hm : ∀ x ∈ Icc 1 U, (x, V) ∈ QQ U V := fun x hx => ⟨hx.1, hx.2, hx.2.trans hUV, le_rfl⟩
  -- the bound of `h` on the ray
  have hh1 : ∀ x ∈ Icc 1 U, hh l a x V ≤ c' := by
    intro x hx
    have hmy : ∀ y ∈ Icc x V, (x, y) ∈ QQ U V := fun y hy => ⟨hx.1, hx.2, hy.1, hy.2⟩
    have h1 := H.toAdm.hh_le (hm x hx)
      (fun y hy => (H.le_half (hmy y hy)).trans (by norm_num)) (fun y hy => ha x y (hmy y hy))
    have h2 : 0 ≤ V - x := by linarith [hx.2]
    have h3 : V - x ≤ W := by linarith [hx.1]
    refine h1.trans ?_
    have h4 : Real.exp (C ^ 2 * (V - x) ^ 2) ≤ Real.exp (C ^ 2 * W ^ 2) := by
      apply Real.exp_le_exp.2
      exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h2 h3 2) (sq_nonneg C)
    rw [hc']
    exact mul_le_mul (mul_le_mul_of_nonneg_right h4 (sq_nonneg C)) h3 h2 (by positivity)
  -- the function `l(x, V) exp (c' (x - 1))` increases
  have hcl : ContinuousOn (fun x => l x V) (Icc 1 U) := dom_cont_ray H.cont_l (hm U ⟨hU, le_rfl⟩)
  have hder : ∀ x ∈ Ioo 1 U, HasDerivAt (fun x => l x V) (Fl (l x) (a x) x V) x := by
    intro x hx
    have h1 := deriv_left (H.toAdm.cont_Fl.co) hx.1 hx.2 (hx.2.trans_le hUV) le_rfl
    have h2 := h1.const_add (1 / 2 : ℝ)
    refine h2.congr_of_eventuallyEq ?_
    filter_upwards [Ioo_mem_nhds hx.1 hx.2] with s hs
    exact H.int_l s V (hm s ⟨hs.1.le, hs.2.le⟩)
  have hE : ∀ x : ℝ, HasDerivAt (fun x : ℝ => Real.exp (c' * (x - 1)))
      (Real.exp (c' * (x - 1)) * c') x := by
    intro x
    have h1 : HasDerivAt (fun x : ℝ => c' * (x - 1)) c' x := by
      simpa using ((hasDerivAt_id x).sub_const 1).const_mul c'
    exact h1.exp
  have hmono := le_of_deriv_nonneg (F := fun x => l x V * Real.exp (c' * (x - 1)))
    (F' := fun x => Fl (l x) (a x) x V * Real.exp (c' * (x - 1)) +
      l x V * (Real.exp (c' * (x - 1)) * c')) hU
    (hcl.mul (by fun_prop)) (fun x hx => (hder x hx).mul (hE x)) (by
      intro x hx
      have hx' : x ∈ Icc 1 U := ⟨hx.1.le, hx.2.le⟩
      have p1 : 0 < l x V := H.pos x V (hm x hx')
      have hxx : (x, x) ∈ QQ U V := ⟨hx.1.le, hx.2.le, le_rfl, hx.2.le.trans hUV⟩
      have p2 : 0 < l x x := H.pos x x hxx
      have p3 : l x x ≤ 1 := (H.le_half hxx).trans (by norm_num)
      have p4 : 0 ≤ hh l a x V := H.toAdm.hh_nonneg (hm x hx')
      have p5 : hh l a x V ≤ c' := hh1 x hx'
      have p6 : l x x * hh l a x V ≤ c' :=
        (mul_le_of_le_one_left p4 p3).trans p5
      have e1 : Fl (l x) (a x) x V = -(l x V * (l x x * hh l a x V)) := by
        unfold Fl hh
        ring
      have e2 : Fl (l x) (a x) x V * Real.exp (c' * (x - 1)) +
          l x V * (Real.exp (c' * (x - 1)) * c') =
          l x V * Real.exp (c' * (x - 1)) * (c' - l x x * hh l a x V) := by
        rw [e1]
        ring
      rw [e2]
      exact mul_nonneg (mul_nonneg p1.le (Real.exp_pos _).le) (by linarith))
  have h1 : l 1 V = 1 / 2 := by
    have := H.int_l 1 V (hm 1 ⟨le_rfl, hU⟩)
    simpa using this
  rw [h1, sub_self, mul_zero, Real.exp_zero, mul_one] at hmono
  -- conclusion
  have h2 : Real.exp (c' * (U - 1)) ≤ Real.exp (c' * W) :=
    Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left (by linarith) hc0)
  have h3 : 0 < l U V := H.pos U V (hm U ⟨hU, le_rfl⟩)
  have h4 : 1 / 2 ≤ l U V * Real.exp (c' * W) :=
    hmono.trans (mul_le_mul_of_nonneg_left h2 h3.le)
  rw [Real.exp_neg, ← div_eq_mul_inv, div_le_iff₀ (Real.exp_pos _)]
  exact h4

/-- The restriction of a bounded solution to a cone. -/
private lemma dom_slice {N U V : ℝ} {l a : ℝ → ℝ → ℝ} (H : RSol dψ U V l a)
    (hb : ∀ x y, (x, y) ∈ QQ U V → 1 / N ≤ l x y ∧ |a x y| ≤ N) (h : (u, v) ∈ QQ U V) :
    Slice N u v (l u) (a u) := by
  have hm : ∀ y ∈ Icc u v, (u, y) ∈ QQ U V :=
    fun y hy => ⟨h.1, h.2.1, hy.1, hy.2.trans h.2.2.2⟩
  exact ⟨dom_cont_cone H.cont_l h, dom_cont_cone H.cont_a h, fun y hy => (hb u y (hm y hy)).1,
    fun y hy => (H.le_half (hm y hy)).trans (by norm_num), fun y hy => (hb u y (hm y hy)).2⟩

/-! ### The domain -/

lemma Dom_sub : Dom dψ ⊆ Q := fun _ hp => hp.1

/-- `(lD, aD)` is a solution on the past of every point of the domain. -/
theorem rsol_D (h : (u, v) ∈ Dom dψ) : RSol dψ u v (lD dψ) (aD dψ) := by
  obtain ⟨_, l, a, H⟩ := h
  exact RSol.congr H (fun x y hxy => dom_D_eq H hxy)

lemma Dom_of_rsol {l a : ℝ → ℝ → ℝ} (H : RSol dψ u v l a) : (u, v) ∈ Dom dψ :=
  ⟨⟨H.one_le, H.le⟩, l, a, H⟩

lemma D_eq_of_rsol {U V : ℝ} {l a : ℝ → ℝ → ℝ} (H : RSol dψ U V l a) (h : (u, v) ∈ QQ U V) :
    lD dψ u v = l u v ∧ aD dψ u v = a u v :=
  dom_D_eq H h

lemma Dom_init (hd : ContinuousOn dψ (Ici 1)) (hv : 1 ≤ v) : (1, v) ∈ Dom dψ := by
  have hc : CQ (fun _ y => 4 * dψ y) 1 v := by
    have h1 : ContinuousOn (fun p : ℝ × ℝ => dψ p.2) (QQ 1 v) :=
      ContinuousOn.comp (g := dψ) (f := fun p : ℝ × ℝ => p.2) hd continuous_snd.continuousOn
        (fun p hp => hp.1.trans hp.2.2.1)
    exact continuousOn_const.mul h1
  refine Dom_of_rsol (l := fun _ _ => 1 / 2) (a := fun _ y => 4 * dψ y)
    { one_le := le_rfl
      le := hv
      cont_l := continuousOn_const
      cont_a := hc
      pos := fun _ _ _ => by norm_num
      int_l := ?_
      int_a := ?_ }
  · intro x y hxy
    have hx : x = 1 := le_antisymm hxy.2.1 hxy.1
    subst hx
    simp
  · intro x y hxy
    have hx : x = 1 := le_antisymm hxy.2.1 hxy.1
    subst hx
    simp

lemma Dom_past {u' v' : ℝ} (h : (u, v) ∈ Dom dψ) (h1 : 1 ≤ u') (h2 : u' ≤ u) (h3 : u' ≤ v')
    (h4 : v' ≤ v) : (u', v') ∈ Dom dψ :=
  Dom_of_rsol ((rsol_D h).mono ⟨h1, h2, h3, h4⟩)

theorem Dom_open (hd : ContinuousOn dψ (Ici 1)) : ∀ p ∈ Dom dψ, ∀ᶠ q in 𝓝[Q] p, q ∈ Dom dψ := by
  rintro ⟨u, v⟩ hp
  have h1 : 1 ≤ u := hp.1.1
  have h2 : u ≤ v := hp.1.2
  have H := rsol_D hp
  obtain ⟨N, hN, hb'⟩ := H.exists_bound
  have hb := hb' N le_rfl
  have hV : 1 ≤ v + 1 := by linarith
  obtain ⟨l', a', T⟩ := exists_TSol hN hV (hd.mono Icc_subset_Ici_self)
  have hmem : (u, v) ∈ QQ (v + 1) (v + 1) := ⟨h1, by linarith, h2, by linarith⟩
  have T1 := T.mono hmem
  have T2 := H.toTSol hN (fun x y hxy => ⟨(hb x y hxy).1.le, (hb x y hxy).2.le⟩)
  -- the strict bounds hold on the past of `(u, v)`
  have hs : ∀ x y, (x, y) ∈ QQ u v → 1 / N < l' x y ∧ |a' x y| < N := by
    intro x y hxy
    obtain ⟨e1, e2⟩ := T1.unique hN h1 h2 T2 hxy
    rw [e1, e2]
    exact hb x y hxy
  -- the closed sets where the bounds are violated
  have c1 : IsClosed (QQ (v + 1) (v + 1) ∩ (fun p : ℝ × ℝ => l' p.1 p.2) ⁻¹' Iic (1 / N)) :=
    ContinuousOn.preimage_isClosed_of_isClosed T.cont_l (isCompact_QQ _ _).isClosed isClosed_Iic
  have hca : ContinuousOn (fun p : ℝ × ℝ => |a' p.1 p.2|) (QQ (v + 1) (v + 1)) :=
    ContinuousOn.abs T.cont_a
  have c2 : IsClosed (QQ (v + 1) (v + 1) ∩ (fun p : ℝ × ℝ => |a' p.1 p.2|) ⁻¹' Ici N) :=
    hca.preimage_isClosed_of_isClosed (isCompact_QQ _ _).isClosed isClosed_Ici
  obtain ⟨ε, hε, hO⟩ := dom_QQ_thick (c1.union c2).isOpen_compl h1 h2 (by
    rintro ⟨x, y⟩ hxy (h | h)
    · exact absurd h.2 (not_le.2 (hs x y hxy).1)
    · exact absurd h.2 (not_le.2 (hs x y hxy).2))
  have hmin : 0 < min ε 1 := lt_min hε one_pos
  have e1 : ∀ᶠ q : ℝ × ℝ in 𝓝[Q] (u, v), q.1 < u + min ε 1 :=
    nhdsWithin_le_nhds ((isOpen_lt continuous_fst continuous_const).mem_nhds
      (show u < u + min ε 1 by linarith))
  have e2 : ∀ᶠ q : ℝ × ℝ in 𝓝[Q] (u, v), q.2 < v + min ε 1 :=
    nhdsWithin_le_nhds ((isOpen_lt continuous_snd continuous_const).mem_nhds
      (show v < v + min ε 1 by linarith))
  filter_upwards [e1, e2, self_mem_nhdsWithin] with q hx hy hq
  obtain ⟨x, y⟩ := q
  have q1 : 1 ≤ x := hq.1
  have q2 : x ≤ y := hq.2
  dsimp only at hx hy
  have m1 := min_le_left ε 1
  have m2 := min_le_right ε 1
  have hxy : (x, y) ∈ QQ (v + 1) (v + 1) := ⟨q1, by linarith, q2, by linarith⟩
  refine Dom_of_rsol ((T.mono hxy).toRSol hN q1 q2 (fun s t hst => ?_))
  have hst1 := hO x y (by linarith) (by linarith) hst
  have hst2 : (s, t) ∈ QQ (v + 1) (v + 1) :=
    ⟨hst.1, hst.2.1.trans hxy.2.1, hst.2.2.1, hst.2.2.2.trans hxy.2.2.2⟩
  constructor
  · by_contra hlt
    push Not at hlt
    exact hst1 (Or.inl ⟨hst2, hlt.le⟩)
  · by_contra hlt
    push Not at hlt
    exact hst1 (Or.inr ⟨hst2, hlt.le⟩)

lemma Dom_bigger (hd : ContinuousOn dψ (Ici 1)) (h : (u, v) ∈ Dom dψ) :
    ∃ U V, u < U ∧ v < V ∧ (U, V) ∈ Dom dψ := by
  have h1 : 1 ≤ u := h.1.1
  have h2 : u ≤ v := h.1.2
  have ho := Dom_open hd _ h
  have ht : Tendsto (fun t : ℝ => ((u + t, v + t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝[Q] (u, v)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
    · have hc : Continuous (fun t : ℝ => ((u + t, v + t) : ℝ × ℝ)) := by fun_prop
      have h3 := hc.tendsto 0
      simp only [add_zero] at h3
      exact h3.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with t ht
      have ht' : (0 : ℝ) < t := ht
      exact ⟨show 1 ≤ u + t by linarith, show u + t ≤ v + t by linarith⟩
  obtain ⟨t, ht1, ht2⟩ := ((ht.eventually ho).and self_mem_nhdsWithin).exists
  have ht' : (0 : ℝ) < t := ht2
  exact ⟨u + t, v + t, by linarith, by linarith, ht1⟩

/-- The continuation criterion. -/
theorem Dom_max (hd : ContinuousOn dψ (Ici 1)) {u1 v1 : ℝ} (h1 : 1 < u1) (h2 : u1 ≤ v1)
    (h3 : ∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → (u, v) ∈ Dom dψ)
    (h4 : ∃ C, ∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → |aD dψ u v| ≤ C) :
    (u1, v1) ∈ Dom dψ := by
  obtain ⟨C, hC⟩ := h4
  have hv1 : 1 ≤ v1 := by linarith
  -- a lower bound of `l`
  obtain ⟨c, hc, hl⟩ : ∃ c, 0 < c ∧
      ∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → c ≤ lD dψ u v := by
    refine ⟨1 / 2 * Real.exp (-(Real.exp (C ^ 2 * (v1 - 1) ^ 2) * C ^ 2 * (v1 - 1) * (v1 - 1))),
      by positivity, fun u v a1 a2 a3 a4 => ?_⟩
    exact dom_l_lower (rsol_D (h3 u v a1 a2 a3 a4))
      (fun x y hxy => hC x y hxy.1 (lt_of_le_of_lt hxy.2.1 a2) hxy.2.2.1
        (lt_of_le_of_lt hxy.2.2.2 a4)) (by linarith)
  -- the level of the truncation
  obtain ⟨N, hN, hNc, hNC⟩ : ∃ N : ℝ, 1 ≤ N ∧ 1 / N ≤ c ∧ C ≤ N := by
    refine ⟨max 1 (max (1 / c) C), le_max_left _ _, ?_,
      (le_max_right _ _).trans (le_max_right _ _)⟩
    have h5 : 1 / c ≤ max 1 (max (1 / c) C) := (le_max_left _ _).trans (le_max_right _ _)
    rw [div_le_iff₀ hc] at h5
    rw [div_le_iff₀ (lt_of_lt_of_le one_pos (le_max_left _ _))]
    linarith
  obtain ⟨l', a', T⟩ := exists_TSol hN hv1 (hd.mono Icc_subset_Ici_self)
  -- the bounds hold in the open part
  have he : ∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → 1 / N ≤ l' u v ∧ |a' u v| ≤ N := by
    intro u v a1 a2 a3 a4
    have H := rsol_D (h3 u v a1 a2 a3 a4)
    have T2 := H.toTSol hN (fun x y hxy =>
      ⟨hNc.trans (hl x y hxy.1 (lt_of_le_of_lt hxy.2.1 a2) hxy.2.2.1
        (lt_of_le_of_lt hxy.2.2.2 a4)),
      (hC x y hxy.1 (lt_of_le_of_lt hxy.2.1 a2) hxy.2.2.1
        (lt_of_le_of_lt hxy.2.2.2 a4)).trans hNC⟩)
    have hm : (u, v) ∈ QQ v1 v1 := ⟨a1, a2.le.trans h2, a3, a4.le⟩
    obtain ⟨e1, e2⟩ := (T.mono hm).unique hN a1 a3 T2 ⟨a1, le_rfl, a3, le_rfl⟩
    rw [e1, e2]
    exact ⟨hNc.trans (hl u v a1 a2 a3 a4), (hC u v a1 a2 a3 a4).trans hNC⟩
  -- the closed sets where the bounds hold
  have c1 : IsClosed (QQ v1 v1 ∩ (fun p : ℝ × ℝ => l' p.1 p.2) ⁻¹' Ici (1 / N)) :=
    ContinuousOn.preimage_isClosed_of_isClosed T.cont_l (isCompact_QQ _ _).isClosed isClosed_Ici
  have hca : ContinuousOn (fun p : ℝ × ℝ => |a' p.1 p.2|) (QQ v1 v1) :=
    ContinuousOn.abs T.cont_a
  have c2 : IsClosed (QQ v1 v1 ∩ (fun p : ℝ × ℝ => |a' p.1 p.2|) ⁻¹' Iic N) :=
    hca.preimage_isClosed_of_isClosed (isCompact_QQ _ _).isClosed isClosed_Iic
  have hm1 : (u1, v1) ∈ QQ v1 v1 := ⟨h1.le, h2, h2, le_rfl⟩
  refine Dom_of_rsol ((T.mono hm1).toRSol hN h1.le h2 (fun x y hxy => ?_))
  obtain ⟨x1, x2, x3, x4⟩ := hxy
  dsimp only at x1 x2 x3 x4
  -- approximation of `(x, y)` from the open part
  have ht : Tendsto (fun t : ℝ => ((1 + t * (x - 1), 1 + t * (y - 1)) : ℝ × ℝ)) (𝓝[<] 1)
      (𝓝 (x, y)) := by
    have hcont : Continuous (fun t : ℝ => ((1 + t * (x - 1), 1 + t * (y - 1)) : ℝ × ℝ)) := by
      fun_prop
    have h5 := hcont.tendsto 1
    have h6 : ((1 + 1 * (x - 1), 1 + 1 * (y - 1)) : ℝ × ℝ) = (x, y) := by
      ext <;> simp
    rw [h6] at h5
    exact h5.mono_left nhdsWithin_le_nhds
  have hev : ∀ᶠ t : ℝ in 𝓝[<] 1, 0 < t ∧ t < 1 :=
    Ioo_mem_nhdsLT one_pos
  have hin : ∀ t : ℝ, 0 < t ∧ t < 1 → 1 ≤ 1 + t * (x - 1) ∧ 1 + t * (x - 1) < u1 ∧
      1 + t * (x - 1) ≤ 1 + t * (y - 1) ∧ 1 + t * (y - 1) < v1 := by
    rintro t ⟨t0, t1⟩
    have b1 : 0 ≤ t * (x - 1) := mul_nonneg t0.le (by linarith)
    have b2 : t * (x - 1) ≤ t * (u1 - 1) := mul_le_mul_of_nonneg_left (by linarith) t0.le
    have b3 : t * (u1 - 1) < 1 * (u1 - 1) := mul_lt_mul_of_pos_right t1 (by linarith)
    have b4 : t * (x - 1) ≤ t * (y - 1) := mul_le_mul_of_nonneg_left (by linarith) t0.le
    have b5 : t * (y - 1) ≤ t * (v1 - 1) := mul_le_mul_of_nonneg_left (by linarith) t0.le
    have b6 : t * (v1 - 1) < 1 * (v1 - 1) := mul_lt_mul_of_pos_right t1 (by linarith)
    refine ⟨by linarith, by linarith, by linarith, by linarith⟩
  have m1 := c1.mem_of_tendsto ht (hev.mono (fun t htt => by
    obtain ⟨b1, b2, b3, b4⟩ := hin t htt
    exact ⟨⟨b1, b2.le.trans h2, b3, b4.le⟩, (he _ _ b1 b2 b3 b4).1⟩))
  have m2 := c2.mem_of_tendsto ht (hev.mono (fun t htt => by
    obtain ⟨b1, b2, b3, b4⟩ := hin t htt
    exact ⟨⟨b1, b2.le.trans h2, b3, b4.le⟩, (he _ _ b1 b2 b3 b4).2⟩))
  exact ⟨m1.2, m2.2⟩

/-- Continuous dependence. -/
theorem Dom_contDep {dψ : ℝ → ℝ → ℝ} {t0 : ℝ} (ht0 : t0 ∈ Icc (0 : ℝ) 1)
    (hd : ∀ t ∈ Icc (0 : ℝ) 1, ContinuousOn (dψ t) (Ici 1))
    (hc : ∀ V ε : ℝ, 0 < ε → ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
      ∀ v ∈ Icc 1 V, |dψ t v - dψ t0 v| ≤ ε)
    {u0 v0 : ℝ} (h0 : (u0, v0) ∈ Dom (dψ t0)) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, (u0, v0) ∈ Dom (dψ t) ∧ ∀ u v, (u, v) ∈ QQ u0 v0 →
      |rr (lD (dψ t)) u v - rr (lD (dψ t0)) u v| ≤ ε ∧
      |mm (lD (dψ t)) (aD (dψ t)) u v - mm (lD (dψ t0)) (aD (dψ t0)) u v| ≤ ε ∧
      |aD (dψ t) u v - aD (dψ t0) u v| ≤ ε := by
  have _ := ht0 -- this hypothesis is not needed
  have a1 : 1 ≤ u0 := h0.1.1
  have a2 : u0 ≤ v0 := h0.1.2
  have hv0 : 1 ≤ v0 := a1.trans a2
  have H0 := rsol_D h0
  obtain ⟨N0, hN0, hb'⟩ := H0.exists_bound
  have hb := hb' N0 le_rfl
  have hN0p : 0 < N0 := by linarith
  -- the level of the truncation, with a margin
  obtain ⟨N, hN, hNp, hN1, hN2⟩ : ∃ N : ℝ, 1 ≤ N ∧ 0 < 1 / N ∧ 1 / N0 = 1 / N + 1 / N ∧
      N0 + 1 / N ≤ N := by
    refine ⟨2 * N0, by linarith, by positivity, by field_simp; ring, ?_⟩
    have h5 : 1 / (2 * N0) ≤ 1 := by
      rw [div_le_one (by linarith)]
      linarith
    linarith
  have hb0 : ∀ x y, (x, y) ∈ QQ u0 v0 → 1 / N ≤ lD (dψ t0) x y ∧ |aD (dψ t0) x y| ≤ N := by
    intro x y hxy
    obtain ⟨b1, b2⟩ := hb x y hxy
    constructor <;> linarith
  have T0 := H0.toTSol hN hb0
  obtain ⟨K, hK, hstab⟩ := stab hN v0
  obtain ⟨K', hK', hlip⟩ := lip_slice hN v0
  -- the size of the perturbation
  obtain ⟨η, hη0, hη1, hη2, hη3⟩ : ∃ η : ℝ, 0 < η ∧ η ≤ 1 / N ∧ η ≤ ε ∧ K' * η ≤ ε := by
    have hp : 0 < ε / (K' + 1) := by positivity
    refine ⟨min (1 / N) (min ε (ε / (K' + 1))), lt_min hNp (lt_min hε hp), min_le_left _ _,
      (min_le_right _ _).trans (min_le_left _ _), ?_⟩
    have h5 : min (1 / N) (min ε (ε / (K' + 1))) ≤ ε / (K' + 1) :=
      (min_le_right _ _).trans (min_le_right _ _)
    calc K' * min (1 / N) (min ε (ε / (K' + 1))) ≤ (K' + 1) * (ε / (K' + 1)) :=
          mul_le_mul (by linarith) h5 (lt_min hNp (lt_min hε hp)).le (by linarith)
      _ = ε := by field_simp
  have hK1 : 0 < K + 1 := by linarith
  have hδ : 0 < η / (4 * (K + 1)) := by positivity
  filter_upwards [hc v0 _ hδ, self_mem_nhdsWithin] with t ht htI
  obtain ⟨l', a', T⟩ := exists_TSol hN hv0 ((hd t htI).mono Icc_subset_Ici_self)
  have T1 := T.mono (show (u0, v0) ∈ QQ v0 v0 from ⟨a1, a2, a2, le_rfl⟩)
  have hs : ∀ x y, (x, y) ∈ QQ u0 v0 →
      |l' x y - lD (dψ t0) x y| ≤ η ∧ |a' x y - aD (dψ t0) x y| ≤ η := by
    intro x y hxy
    have h5 := hstab u0 (η / (K + 1)) _ _ _ _ _ _ a1 a2 T1 T0 (fun z hz => by
      have h6 := ht z hz
      rw [← mul_sub, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 4)]
      have h7 : 4 * (η / (4 * (K + 1))) = η / (K + 1) := by field_simp
      linarith) x y hxy
    have h6 : K * (η / (K + 1)) ≤ η := by
      rw [← mul_div_assoc, div_le_iff₀ hK1]
      linarith
    exact ⟨h5.1.trans h6, h5.2.trans h6⟩
  have hb1 : ∀ x y, (x, y) ∈ QQ u0 v0 → 1 / N ≤ l' x y ∧ |a' x y| ≤ N := by
    intro x y hxy
    obtain ⟨b1, b2⟩ := hb x y hxy
    obtain ⟨s1, s2⟩ := hs x y hxy
    constructor
    · have h5 := (abs_le.1 s1).1
      linarith
    · have h5 := abs_sub_abs_le_abs_sub (a' x y) (aD (dψ t0) x y)
      linarith
  have H := T1.toRSol hN a1 a2 hb1
  have hD := Dom_of_rsol H
  have HD := rsol_D hD
  refine ⟨hD, fun x y hxy => ?_⟩
  have hs' : ∀ z w, (z, w) ∈ QQ u0 v0 →
      |lD (dψ t) z w - lD (dψ t0) z w| ≤ η ∧ |aD (dψ t) z w - aD (dψ t0) z w| ≤ η := by
    intro z w hzw
    obtain ⟨e1, e2⟩ := D_eq_of_rsol H hzw
    rw [e1, e2]
    exact hs z w hzw
  have hb2 : ∀ z w, (z, w) ∈ QQ u0 v0 → 1 / N ≤ lD (dψ t) z w ∧ |aD (dψ t) z w| ≤ N := by
    intro z w hzw
    obtain ⟨e1, e2⟩ := D_eq_of_rsol H hzw
    rw [e1, e2]
    exact hb1 z w hzw
  have y1 : 1 ≤ x := hxy.1
  have y3 : x ≤ y := hxy.2.2.1
  have y4 : y ≤ v0 := hxy.2.2.2
  obtain ⟨_, _, r1, r2, _, _⟩ := hlip x y η _ _ _ _ y3 (by linarith) (dom_slice HD hb2 hxy)
    (dom_slice H0 hb0 hxy)
    (fun w hw => hs' x w ⟨hxy.1, hxy.2.1, hw.1, hw.2.trans hxy.2.2.2⟩)
  exact ⟨r1.trans hη3, r2.trans hη3, (hs' x y hxy).2.trans hη2⟩

end Loc
end ScalarCollapse
