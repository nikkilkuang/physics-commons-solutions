import ScalarCollapse.CauchyAux
import ScalarCollapse.CauchyShift

/-!
# The continuation criterion for the part `{u ≥ 0}` of a development of Cauchy data

Outline. Suppose that some point of the past of `(u1, v1)` is not in `A = D ∩ {∂_v r > 0}`, and let
`(x, y)` be a first such point (`exists_first`); `x > 0`, because the region `{u ≤ 0}` is good.
* A bound of `∂_r α` gives a lower bound of `f = -4 ∂_u r ∂_v r / Ω²` on
  `{0 ≤ u < u1, u < v < v1}` (`f_ge_of_da`, `exists_gap`).
* If `x < y`, then `(x, y) ∈ D` by `Maximal.off_centre`. The points `(x - t, y - t)` tend to it, so
  `∂_v r ≥ 0` and `f > 0` there, that is, `∂_v r > 0`.
* If `x = y`, then `(x, x) ∈ D` by `Maximal.centre`, and `∂_u r ∂_v r = -Ω²/4 ≠ 0` on the centre.

In both cases `(x, y) ∈ A`, a contradiction.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyCont

/-- If `|∂_r α| ≤ X` between the centre and `v`, then `f ≥ exp (-X² r²/8)` at `v`: the function
`(r - 2m) exp (X² r²/8) - r` vanishes on the centre and is nondecreasing along the cone. -/
lemma f_ge_of_da (T : DSol) {u v X : ℝ} (h : (u, v) ∈ T.D) (huv : u < v)
    (hX : ∀ y, u < y → y ≤ v → |T.da u y| ≤ X) :
    Real.exp (-(X ^ 2 * T.r u v ^ 2 / 8)) ≤ T.f u v := by
  have hr := T.r_pos h huv
  have cr : ContinuousOn (fun y => T.r u y) (Icc u v) := DSol.contOn_v T.cont_r h
  have cm : ContinuousOn (fun y => T.m u y) (Icc u v) := DSol.contOn_v T.cont_m h
  have cX : ContinuousOn (fun y => Real.exp (X ^ 2 * T.r u y ^ 2 / 8)) (Icc u v) :=
    Real.continuous_exp.comp_continuousOn ((continuousOn_const.mul (cr.pow 2)).div_const 8)
  have h1 := le_of_deriv_nonneg
    (F := fun y => (T.r u y - 2 * T.m u y) * Real.exp (X ^ 2 * T.r u y ^ 2 / 8) - T.r u y)
    (F' := fun y => T.lam u y * (Real.exp (X ^ 2 * T.r u y ^ 2 / 8) - 1 +
      T.f u y * Real.exp (X ^ 2 * T.r u y ^ 2 / 8) *
        (X ^ 2 * T.r u y ^ 2 / 4 - T.th u y ^ 2))) huv.le
    (((cr.sub (continuousOn_const.mul cm)).mul cX).sub cr)
    (fun y hy => by
      have h0 := T.mem_v h hy.1.le hy.2.le
      have hry := (T.r_pos h0 hy.1).ne'
      have d1 := T.r_v u y h0 hy.1
      have d2 := T.m_v u y h0 hy.1
      have d3 : HasDerivAt (fun y => Real.exp (X ^ 2 * T.r u y ^ 2 / 8))
          (Real.exp (X ^ 2 * T.r u y ^ 2 / 8) * (X ^ 2 * T.r u y * T.lam u y / 4)) y := by
        refine (((d1.pow 2).const_mul (X ^ 2)).div_const 8).exp.congr_deriv ?_
        simp only [Pi.pow_apply]
        push_cast
        ring
      have d4 : HasDerivAt (fun y => T.r u y - 2 * T.m u y)
          (T.lam u y * (1 - T.f u y * T.th u y ^ 2)) y := by
        refine (d1.sub (d2.const_mul 2)).congr_deriv ?_
        unfold DSol.f
        ring
      have e : T.r u y - 2 * T.m u y = T.r u y * T.f u y := by
        unfold DSol.f fOf
        field_simp
      refine ((d4.mul d3).sub d1).congr_deriv ?_
      simp only [e]
      ring)
    (fun y hy => by
      have h0 := T.mem_v h hy.1.le hy.2.le
      have hl := T.lam_pos u y h0
      have hf := T.f_pos' h0 hy.1
      have hth := T.th_le_of_da h0 hy.1 (fun z hz1 hz2 => hX z hz1 (hz2.trans hy.2.le))
      have hth2 : T.th u y ^ 2 ≤ X ^ 2 * T.r u y ^ 2 / 4 := by
        have h2 := pow_le_pow_left₀ (abs_nonneg _) hth 2
        rw [sq_abs] at h2
        calc T.th u y ^ 2 ≤ (X / 2 * T.r u y) ^ 2 := h2
          _ = X ^ 2 * T.r u y ^ 2 / 4 := by ring
      have he : 1 ≤ Real.exp (X ^ 2 * T.r u y ^ 2 / 8) := Real.one_le_exp (by positivity)
      have h3 : 0 ≤ T.f u y * Real.exp (X ^ 2 * T.r u y ^ 2 / 8) *
          (X ^ 2 * T.r u y ^ 2 / 4 - T.th u y ^ 2) :=
        mul_nonneg (mul_nonneg hf.le (Real.exp_pos _).le) (by linarith)
      exact mul_nonneg hl.le (by linarith))
  have hd := T.mem_diag h
  simp only [T.r_diag u hd, T.m_diag u hd, mul_zero, sub_zero, zero_mul] at h1
  have h3 : T.r u v - 2 * T.m u v = T.r u v * T.f u v := by
    unfold DSol.f fOf
    field_simp
  rw [h3] at h1
  have h4 : 1 ≤ T.f u v * Real.exp (X ^ 2 * T.r u v ^ 2 / 8) := by
    by_contra h5
    push Not at h5
    have := mul_lt_mul_of_pos_left h5 hr
    linarith
  rw [Real.exp_neg, inv_le_iff_one_le_mul₀ (Real.exp_pos _)]
  exact h4

/-- An inequality between continuous functions at the points `(x - t, y - t)`, `0 < t ≤ x`, holds
at `(x, y)`, too. -/
lemma le_of_diag (S : CauchyDev) {F G : ℝ → ℝ → ℝ}
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D)
    (hG : ContinuousOn (fun p : ℝ × ℝ => G p.1 p.2) S.D) {x y : ℝ} (hp : (x, y) ∈ S.D)
    (hx : 0 < x) (h : ∀ t, 0 < t → t ≤ x → F (x - t) (y - t) ≤ G (x - t) (y - t)) :
    F x y ≤ G x y := by
  have hxy : x ≤ y := (S.D_sub hp).2
  have hc : Continuous (fun t : ℝ => ((x - t, y - t) : ℝ × ℝ)) :=
    (continuous_const.sub continuous_id).prodMk (continuous_const.sub continuous_id)
  have hm : MapsTo (fun t : ℝ => ((x - t, y - t) : ℝ × ℝ)) (Icc 0 x) S.D := fun t ht =>
    S.D_past x y _ _ hp ⟨by show 0 ≤ x - t + (y - t); linarith [ht.2],
      by show x - t ≤ y - t; linarith⟩ (by linarith [ht.1]) (by linarith [ht.1])
  have cF : ContinuousOn (fun t => F (x - t) (y - t)) (Icc 0 x) :=
    ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2)
      (f := fun t : ℝ => ((x - t, y - t) : ℝ × ℝ)) hF hc.continuousOn hm
  have cG : ContinuousOn (fun t => G (x - t) (y - t)) (Icc 0 x) :=
    ContinuousOn.comp (g := fun p : ℝ × ℝ => G p.1 p.2)
      (f := fun t : ℝ => ((x - t, y - t) : ℝ × ℝ)) hG hc.continuousOn hm
  have h0 : (0 : ℝ) ∈ closure (Ioc 0 x) := by
    rw [closure_Ioc hx.ne]
    exact left_mem_Icc.2 hx.le
  have h1 := ContinuousWithinAt.closure_le h0
    ((cF 0 (left_mem_Icc.2 hx.le)).mono Ioc_subset_Icc_self)
    ((cG 0 (left_mem_Icc.2 hx.le)).mono Ioc_subset_Icc_self) (fun t ht => h t ht.1 ht.2)
  simpa only [sub_zero] using h1

/-- The lower bound `-4 λ ν ≥ c Ω²` on `{0 ≤ u < u1, u < v < v1}`, with `c = exp (-X² R²/8)`, where
`X` is the bound of `∂_r α` and `R = r(0, v1)`. -/
lemma exists_gap (S : CauchyDev) (h0 : ∀ v, 0 ≤ v → S.Good 0 v) {u1 v1 : ℝ} (hv1 : 0 ≤ v1)
    (h : ∀ u v, 0 ≤ u → u < u1 → u ≤ v → v < v1 → S.Good u v)
    (hC : ∃ C, ∀ u v, 0 ≤ u → u < u1 → u ≤ v → v < v1 → |S.da u v| ≤ C) :
    ∃ c : ℝ, 0 < c ∧ ∀ u v, 0 ≤ u → u < u1 → u < v → v < v1 →
      c * S.Om u v ≤ -(4 * S.lam u v * S.nu u v) := by
  obtain ⟨X, hX⟩ := hC
  obtain ⟨T, hD, hr, hm, -, -, ha⟩ := S.exists_dsol h0
  have hR : (1, v1 + 1) ∈ T.D := T.D_init _ (by linarith)
  refine ⟨Real.exp (-(X ^ 2 * S.r 0 v1 ^ 2 / 8)), Real.exp_pos _, fun u v hu huu huv hvv => ?_⟩
  have hg := h u v hu huu huv.le hvv
  have hq : (u, v) ∈ S.D := (hg u v ⟨by show 0 ≤ u + v; linarith, huv.le⟩ le_rfl le_rfl).1
  have hp : (u + 1, v + 1) ∈ T.D := by
    rw [hD]
    refine ⟨by show (1 : ℝ) ≤ u + 1; linarith, by show u + 1 ≤ v + 1; linarith, ?_⟩
    show S.Good (u + 1 - 1) (v + 1 - 1)
    rwa [add_sub_cancel_right, add_sub_cancel_right]
  have hO := S.Om_pos u v hq
  have h1 := f_ge_of_da T (X := X) hp (by linarith) (fun y hy1 hy2 => by
    rw [ha _ _ (T.mem_v hp hy1.le hy2)]
    exact hX _ _ (by linarith) (by linarith) (by linarith) (by linarith))
  -- `r(u, v) ≤ r(0, v) ≤ r(0, v1)`
  have h3 : T.r (u + 1) (v + 1) ≤ S.r 0 v1 := by
    have e1 : T.r (u + 1) (v + 1) ≤ T.r 1 (v + 1) := T.r_le_u hp le_rfl (by linarith)
    have e2 : T.r 1 (v + 1) ≤ T.r 1 (v1 + 1) := T.r_le_v hR (by linarith) (by linarith)
    have e3 : T.r 1 (v1 + 1) = S.r 0 v1 := by rw [hr, sub_self, add_sub_cancel_right]
    linarith
  have h5 : Real.exp (-(X ^ 2 * S.r 0 v1 ^ 2 / 8)) ≤
      Real.exp (-(X ^ 2 * T.r (u + 1) (v + 1) ^ 2 / 8)) := by
    apply Real.exp_le_exp.2
    have := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (T.r_nonneg hp) h3 2) (sq_nonneg X)
    linarith
  have h6 : T.f (u + 1) (v + 1) = -(4 * S.lam u v * S.nu u v / S.Om u v) := by
    rw [← S.f_eq (S.r_pos u v hq huv).ne']
    unfold DSol.f fOf
    rw [hr, hm, add_sub_cancel_right, add_sub_cancel_right]
  have h7 := h5.trans h1
  rw [h6] at h7
  calc Real.exp (-(X ^ 2 * S.r 0 v1 ^ 2 / 8)) * S.Om u v
      ≤ -(4 * S.lam u v * S.nu u v / S.Om u v) * S.Om u v :=
        mul_le_mul_of_nonneg_right h7 hO.le
    _ = -(4 * S.lam u v * S.nu u v) := by field_simp

/-- A bound of `∂_r α` on `{0 ≤ u < x, u ≤ v < v1}`, `x ≤ v1`, holds on the part `{u ≥ 0}` of the
past of `(x, x)` without this point: the points with `v = x = v1` are limits along their cones. -/
lemma da_bdd (S : CauchyDev) (h0 : ∀ v, 0 ≤ v → S.Good 0 v) {x v1 X : ℝ} (hxv : x ≤ v1)
    (hA : ∀ u v, (u, v) ∈ E → u ≤ x → v ≤ x → (u, v) ≠ (x, x) → (u, v) ∈ S.D ∧ 0 < S.lam u v)
    (hX : ∀ u v, 0 ≤ u → u < x → u ≤ v → v < v1 → |S.da u v| ≤ X) :
    ∀ u v, 0 ≤ u → u ≤ v → v ≤ x → (u, v) ≠ (x, x) → |S.da u v| ≤ X := by
  intro u v hu huv hv hne
  have hux : u < x := by
    rcases (huv.trans hv).lt_or_eq with h1 | h1
    · exact h1
    · refine absurd ?_ hne
      rw [Prod.mk.injEq]
      exact ⟨h1, le_antisymm hv (by linarith)⟩
  rcases (hv.trans hxv).lt_or_eq with hvv | hvv
  · exact hX u v hu hux huv hvv
  -- now `u < x = v = v1`; the point `(u, v)` is good, so `∂_r α` is continuous along its cone
  have hlt : u + 1 < v + 1 := by linarith
  obtain ⟨T, hD, -, -, -, -, ha⟩ := S.exists_dsol h0
  have hp : (u + 1, v + 1) ∈ T.D := by
    rw [hD]
    refine ⟨by show (1 : ℝ) ≤ u + 1; linarith, hlt.le, ?_⟩
    show S.Good (u + 1 - 1) (v + 1 - 1)
    intro a b hab ha' hb'
    refine hA a b hab (by linarith) (by linarith) (fun he => ?_)
    have := (Prod.mk.inj he).1
    linarith
  have hc : ContinuousOn (fun y => |T.da (u + 1) y|) (Icc (u + 1) (v + 1)) :=
    (DSol.contOn_v T.cont_da hp).abs
  have h1 : v + 1 ∈ closure (Ico (u + 1) (v + 1)) := by
    rw [closure_Ico hlt.ne]
    exact right_mem_Icc.2 hlt.le
  have h2 := ContinuousWithinAt.closure_le (g := fun _ => X) h1
    ((hc _ (right_mem_Icc.2 hlt.le)).mono Ico_subset_Icc_self) continuousWithinAt_const
    (fun y hy => by
      show |T.da (u + 1) y| ≤ X
      rw [ha _ _ (T.mem_v hp hy.1 hy.2.le)]
      exact hX _ _ (by linarith) (by linarith) (by linarith [hy.1]) (by linarith [hy.2]))
  have h3 := ha _ _ hp
  rw [add_sub_cancel_right, add_sub_cancel_right] at h3
  rw [← h3]
  exact h2

end CauchyCont

namespace CauchyDev

/-- If the region between `Σ` and the cone `{u = 0}` is good, all points with `0 ≤ u < u1`,
`u ≤ v < v1` are good, and `∂_r α` is bounded there, then `(u1, v1)` is good. -/
theorem continuation (S : CauchyDev) (hmax : S.Maximal) (h0 : ∀ v, 0 ≤ v → S.Good 0 v)
    {u1 v1 : ℝ} (hu1 : 0 < u1) (huv : u1 ≤ v1)
    (h : ∀ u v, 0 ≤ u → u < u1 → u ≤ v → v < v1 → S.Good u v)
    (hC : ∃ C, ∀ u v, 0 ≤ u → u < u1 → u ≤ v → v < v1 → |S.da u v| ≤ C) : S.Good u1 v1 := by
  intro a b hab ha hb
  by_contra hn
  -- a first point `(x, y)` outside `A = D ∩ {λ > 0}`
  obtain ⟨x, y, hE, hx, hy, hnA, hA⟩ := exists_first (A := S.D ∩ {p | 0 < S.lam p.1 p.2})
    (fun p hp _ => S.lamPos_open p hp) hab hn
  have hxu : x ≤ u1 := hx.trans ha
  have hyv : y ≤ v1 := hy.trans hb
  have hE1 : 0 ≤ x + y := hE.1
  have hE2 : x ≤ y := hE.2
  have hx0 : 0 < x := by
    by_contra hx0
    push Not at hx0
    exact hnA (h0 y (by linarith) x y hE hx0 le_rfl)
  -- `λ ≥ 0` at `(x, y)` if this is a point of the domain
  have hlim : (x, y) ∈ S.D → 0 ≤ S.lam x y := fun hp =>
    CauchyCont.le_of_diag S (F := fun _ _ => 0) continuousOn_const S.lam_C1.cont hp hx0
      (fun t ht htx => (hA (x - t) (y - t) ⟨by show 0 ≤ x - t + (y - t); linarith,
        by show x - t ≤ y - t; linarith⟩ (by linarith) (by linarith) (fun he => by
          have := (Prod.mk.inj he).1
          linarith)).2.le)
  rcases hE2.lt_or_eq with hlt | heq
  · -- off the centre
    have hp : (x, y) ∈ S.D := hmax.off_centre x y hE hlt (fun u v h1 h2 h3 h4 =>
      ⟨(hA u v h1 h2 h3 h4).1, (hA u v h1 h2 h3 h4).2.le⟩)
    obtain ⟨c, hc, hgap⟩ := CauchyCont.exists_gap S h0 (hu1.le.trans huv) h hC
    have h1 := CauchyCont.le_of_diag S (F := fun u v => c * S.Om u v)
      (G := fun u v => -(4 * S.lam u v * S.nu u v)) (continuousOn_const.mul S.Om_C1.cont)
      ((continuousOn_const.mul S.lam_C1.cont).mul S.nu_C1.cont).neg hp hx0
      (fun t ht htx => hgap (x - t) (y - t) (by linarith) (by linarith) (by linarith)
        (by linarith))
    have h2 := mul_pos hc (S.Om_pos x y hp)
    refine hnA ⟨hp, lt_of_le_of_ne (hlim hp) (fun h3 => ?_)⟩
    change 0 = S.lam x y at h3
    rw [← h3, mul_zero, zero_mul, neg_zero] at h1
    linarith
  · -- on the centre
    subst heq
    obtain ⟨X, hX⟩ := hC
    have hp : (x, x) ∈ S.D := hmax.centre x hx0 (fun u v h1 h2 h3 h4 => hA u v h1 h2 h3 h4)
      ⟨X, CauchyCont.da_bdd S h0 hyv (fun u v h1 h2 h3 h4 => hA u v h1 h2 h3 h4)
        (fun u v h1 h2 h3 h4 => hX u v h1 (h2.trans_le hxu) h3 h4)⟩
    have h1 := S.lam_mul_nu_centre hp
    have h2 := S.Om_pos x x hp
    refine hnA ⟨hp, lt_of_le_of_ne (hlim hp) (fun h3 => ?_)⟩
    change 0 = S.lam x x at h3
    rw [← h3, zero_mul] at h1
    linarith

end CauchyDev

end ScalarCollapse
