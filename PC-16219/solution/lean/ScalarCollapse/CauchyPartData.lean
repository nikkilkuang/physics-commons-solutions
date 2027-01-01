import ScalarCollapse.CauchyBasic

/-!
# The future of the outgoing cone from the centre of `Σ`: the data in normalised coordinates
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyPartData

variable {S : CauchyDev} {T : C1Solution} {h : ℝ → ℝ}

/-- The cone `{u = 0}` lies in the domain. -/
lemma mem_zero (hD : S.D = E) {v : ℝ} (hv : 0 ≤ v) : ((0, v) : ℝ × ℝ) ∈ S.D := by
  rw [hD]
  exact ⟨by show (0 : ℝ) ≤ 0 + v; linarith, hv⟩

/-- The centre of `Σ` has the label `1`. -/
lemma h_zero (hD : S.D = E) (hT : S.IsPart T h) : h 0 = 1 := by
  rw [hT.h_eq 0 le_rfl, S.r_centre 0 (mem_zero hD le_rfl)]
  ring

lemma one_lt_h (hD : S.D = E) (hT : S.IsPart T h) {v : ℝ} (hv : 0 < v) : 1 < h v := by
  rw [hT.h_eq v hv.le]
  linarith [S.r_pos 0 v (mem_zero hD hv.le) hv]

/-- `h' = 2 ∂_v r` on the cone `{u = 0}`. -/
lemma hasDerivAt_h (hD : S.D = E) (hT : S.IsPart T h) {v : ℝ} (hv : 0 < v) :
    HasDerivAt h (2 * S.lam 0 v) v := by
  have h1 : HasDerivAt (fun y => 1 + 2 * S.r 0 y) (2 * S.lam 0 v) v :=
    ((S.r_C1.deriv_v 0 v (mem_zero hD hv.le) (by linarith) hv).const_mul 2).const_add 1
  refine h1.congr_of_eventuallyEq ?_
  filter_upwards [Ioi_mem_nhds hv] with y hy
  exact hT.h_eq y (le_of_lt hy)

/-- The chain rule along the cone: if `F ∘ h = G` for `v > 0`, then `F'(h v) · 2 ∂_v r = G'(v)`. -/
lemma deriv_eq (hD : S.D = E) (hT : S.IsPart T h) {F G : ℝ → ℝ} {F' G' v : ℝ} (hv : 0 < v)
    (hF : HasDerivAt F F' (h v)) (hG : HasDerivAt G G' v) (he : ∀ y, 0 < y → F (h y) = G y) :
    F' * (2 * S.lam 0 v) = G' := by
  have h1 : HasDerivAt (fun y => F (h y)) (F' * (2 * S.lam 0 v)) v :=
    HasDerivAt.comp v hF (hasDerivAt_h hD hT hv)
  have h2 : HasDerivAt (fun y => F (h y)) G' v := by
    refine hG.congr_of_eventuallyEq ?_
    filter_upwards [Ioi_mem_nhds hv] with y hy
    exact he y hy
  exact h1.unique h2

/-- Every `x > 1` is the label of a point `v > 0`. -/
lemma exists_label (hD : S.D = E) (hT : S.IsPart T h) {x : ℝ} (hx : 1 < x) :
    ∃ v, 0 < v ∧ h v = x := by
  have h1 : x ∈ h '' Ici 0 := by rw [hT.surj]; exact hx.le
  obtain ⟨v, hv, hvx⟩ := h1
  have hv0 : (0 : ℝ) ≤ v := hv
  rcases hv0.eq_or_lt with h2 | h2
  · rw [← h2, h_zero hD hT] at hvx
    exact absurd hvx hx.ne
  · exact ⟨v, h2, hvx⟩

lemma r_eq (hD : S.D = E) (hT : S.IsPart T h) {v : ℝ} (hv : 0 < v) :
    T.r 1 (h v) = S.r 0 v := by
  rw [← h_zero hD hT]
  exact hT.r_eq 0 v le_rfl hv.le

lemma φ_eq (hD : S.D = E) (hT : S.IsPart T h) {v : ℝ} (hv : 0 < v) :
    T.φ 1 (h v) = S.φ 0 v := by
  rw [← h_zero hD hT]
  exact hT.φ_eq 0 v le_rfl hv.le

/-- `∂_v r = 1/2` on the initial cone off the centre. -/
lemma lam_eq (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) (hT : S.IsPart T h) {x : ℝ}
    (hx : 1 < x) : T.lam 1 x = 1 / 2 := by
  obtain ⟨v, hv, rfl⟩ := exists_label hD hT hx
  have hm := mem_zero hD hv.le
  have h1 := deriv_eq hD hT hv (T.r_C1.deriv_v 1 (h v) le_rfl hx)
    (S.r_C1.deriv_v 0 v hm (by linarith) hv) (fun y hy => r_eq hD hT hy)
  have h2 : 0 < S.lam 0 v := hl 0 v (hD ▸ hm)
  have h3 : (T.lam 1 (h v) - 1 / 2) * S.lam 0 v = 0 := by linarith
  rcases mul_eq_zero.1 h3 with h4 | h4
  · linarith
  · exact absurd h4 h2.ne'

/-- `∂_v r = 1/2` on the initial cone, also at the centre (by continuity). -/
lemma normalised (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) (hT : S.IsPart T h) :
    T.Normalised := by
  intro x hx
  rcases hx.eq_or_lt with h1 | h1
  · subst h1
    have hQ : ((1, 1) : ℝ × ℝ) ∈ Q := ⟨le_rfl, le_rfl⟩
    have h2 : ContinuousWithinAt (fun y : ℝ => ((1, y) : ℝ × ℝ)) (Ioi 1) 1 :=
      (continuous_const.prodMk continuous_id).continuousWithinAt
    have h3 : ContinuousWithinAt (fun y => T.lam 1 y) (Ioi 1) 1 :=
      ContinuousWithinAt.comp (g := fun p : ℝ × ℝ => T.lam p.1 p.2)
        (f := fun y : ℝ => ((1, y) : ℝ × ℝ)) (T.lam_C1.cont (1, 1) hQ) h2
        (fun y hy => ⟨le_rfl, le_of_lt hy⟩)
    have h4 : Tendsto (fun y => T.lam 1 y) (𝓝[>] 1) (𝓝 (1 / 2)) := by
      refine tendsto_const_nhds.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with y hy
      exact (lam_eq hD hl hT hy).symm
    exact tendsto_nhds_unique h3.tendsto h4
  · exact lam_eq hD hl hT h1

/-- `∂_v(rφ) = α/2` on the initial cone. -/
lemma P_eq (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) (hT : S.IsPart T h) {v : ℝ}
    (hv : 0 < v) : T.P 1 (h v) = S.al 0 v / 2 := by
  have hm := mem_zero hD hv.le
  have h0 : (0 : ℝ) < 0 + v := by linarith
  have h1 := deriv_eq hD hT hv (T.rφ_C1.deriv_v 1 (h v) le_rfl (one_lt_h hD hT hv))
    ((S.r_C1.deriv_v 0 v hm h0 hv).mul (S.φ_C1.deriv_v 0 v hm h0 hv))
    (fun y hy => by simp only [Pi.mul_apply, r_eq hD hT hy, φ_eq hD hT hy])
  have h2 : S.lam 0 v ≠ 0 := (hl 0 v (hD ▸ hm)).ne'
  have h3 : S.al 0 v * S.lam 0 v = S.lam 0 v * S.φ 0 v + S.r 0 v * S.φv 0 v := by
    unfold CauchyDev.al
    field_simp
  have h4 : (T.P 1 (h v) - S.al 0 v / 2) * S.lam 0 v = 0 := by linarith
  rcases mul_eq_zero.1 h4 with h5 | h5
  · linarith
  · exact absurd h5 h2

/-- `∂_v²(rφ) = ∂_v α/(4 ∂_v r)` on the initial cone. -/
lemma P_v_eq (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) (hT : S.IsPart T h) {v : ℝ}
    (hv : 0 < v) : T.P_v 1 (h v) = S.al_v 0 v / (4 * S.lam 0 v) := by
  have hm := mem_zero hD hv.le
  have h0 : (0 : ℝ) < 0 + v := by linarith
  have h2 : 0 < S.lam 0 v := hl 0 v (hD ▸ hm)
  have h1 := deriv_eq hD hT hv (T.P_C1.deriv_v 1 (h v) le_rfl (one_lt_h hD hT hv))
    ((S.hasDerivAt_al_v hm h0 hv h2.ne').div_const 2) (fun y hy => P_eq hD hl hT hy)
  rw [eq_div_iff (by positivity)]
  linarith

end CauchyPartData

namespace CauchyDev

/-- For every such solution `∂_v r = 1/2` on the initial cone, and the data `∂_v(rφ)`, `∂_v²(rφ)`
there are given by `α` and `∂_v α` on the cone `{u = 0}` of the development. -/
theorem IsPart.data {S : CauchyDev} (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {T : C1Solution} {h : ℝ → ℝ} (hT : S.IsPart T h) :
    T.Normalised ∧ (∀ v, 0 < v → T.P 1 (h v) = S.al 0 v / 2) ∧
      ∀ v, 0 < v → T.P_v 1 (h v) = S.al_v 0 v / (4 * S.lam 0 v) :=
  ⟨CauchyPartData.normalised hD hl hT, fun _ hv => CauchyPartData.P_eq hD hl hT hv,
    fun _ hv => CauchyPartData.P_v_eq hD hl hT hv⟩

end CauchyDev

end ScalarCollapse
