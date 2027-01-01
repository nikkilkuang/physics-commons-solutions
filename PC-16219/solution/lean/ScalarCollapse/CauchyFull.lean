import ScalarCollapse.CauchyBasic

/-!
# Completeness of the radial null geodesics ((F3) of `solution.md`, section 8)

A complete development covers all of `E`, and it has no trapped or marginally trapped spheres.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

namespace CauchyFull

variable {S : CauchyDev} {u v : ℝ}

/-- `∂_v r ≥ 0` off the centre. If `∂_v r < 0` at `(u, v)`, then by Raychaudhuri's equation
`∂_v r ≤ -c Ω²` on the rest of the outgoing ray, with a constant `c > 0`; as `r > 0`, the ray has
finite affine length. -/
lemma lam_nonneg (hout : S.OutgoingComplete) (h : (u, v) ∈ S.D) (huv : u < v) :
    0 ≤ S.lam u v := by
  by_contra hneg
  push Not at hneg
  have h0 : 0 ≤ u + v := (S.D_sub h).1
  have hO : 0 < S.Om u v := S.Om_pos u v h
  obtain ⟨c, hc⟩ : ∃ c, c = -S.lam u v / S.Om u v := ⟨_, rfl⟩
  have hc0 : 0 < c := by rw [hc]; exact div_pos (by linarith) hO
  obtain ⟨w, hvw, hw, hlt⟩ := hout u v h (S.r u v / c)
  have hmem : ∀ y ∈ Icc v w, (u, y) ∈ S.D := fun y hy => S.mem_v hw h0 huv.le hy
  have cr : ContinuousOn (fun y => S.r u y) (Icc v w) := S.cont_line_v S.r_C1.cont hw h0 huv.le
  have cl : ContinuousOn (fun y => S.lam u y) (Icc v w) :=
    S.cont_line_v S.lam_C1.cont hw h0 huv.le
  have cO : ContinuousOn (fun y => S.Om u y) (Icc v w) := S.cont_line_v S.Om_C1.cont hw h0 huv.le
  -- `λ ≤ -c Ω²` on the ray
  have hle : ∀ y ∈ Icc v w, S.lam u y ≤ -c * S.Om u y := by
    intro y hy
    have hsub : ∀ x ∈ Icc v y, (u, x) ∈ S.D := fun x hx => hmem x ⟨hx.1, hx.2.trans hy.2⟩
    have h1 := le_of_deriv_nonpos (F := fun x => S.lam u x / S.Om u x)
      (F' := fun x => -(S.r u x * S.φv u x ^ 2 / S.Om u x)) hy.1
      ((cl.mono (Icc_subset_Icc_right hy.2)).div (cO.mono (Icc_subset_Icc_right hy.2))
        (fun x hx => (S.Om_pos u x (hsub x hx)).ne'))
      (fun x hx => S.lamOm_v (hsub x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1]) (huv.trans hx.1))
      (fun x hx => by
        have e1 := S.r_pos u x (hsub x ⟨hx.1.le, hx.2.le⟩) (huv.trans hx.1)
        have e2 := S.Om_pos u x (hsub x ⟨hx.1.le, hx.2.le⟩)
        have : 0 ≤ S.r u x * S.φv u x ^ 2 / S.Om u x := by positivity
        linarith)
    have h2 : S.lam u v / S.Om u v = -c := by rw [hc]; ring
    have h3 : S.lam u y / S.Om u y ≤ -c := h2 ▸ h1
    exact (div_le_iff₀ (S.Om_pos u y (hmem y hy))).1 h3
  -- integrate
  have hint : ∫ y in v..w, S.lam u y = S.r u w - S.r u v :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hvw cr
      (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1])
        (huv.trans hy.1))
      (cl.intervalIntegrable_of_Icc hvw)
  have hmono : ∫ y in v..w, S.lam u y ≤ ∫ y in v..w, -c * S.Om u y :=
    intervalIntegral.integral_mono_on hvw (cl.intervalIntegrable_of_Icc hvw)
      ((continuousOn_const.mul cO).intervalIntegrable_of_Icc hvw) hle
  rw [intervalIntegral.integral_const_mul, hint] at hmono
  have hrw : 0 < S.r u w := S.r_pos u w hw (huv.trans_le hvw)
  have h3 : S.r u v < c * ∫ y in v..w, S.Om u y := (div_lt_iff₀' hc0).1 hlt
  linarith

/-- `∂_v r > 0` off the centre: `r ∂_v r` is strictly decreasing in `u`, so a zero of `∂_v r` would
be followed by negative values. -/
lemma lam_pos_off (hout : S.OutgoingComplete) (h : (u, v) ∈ S.D) (huv : u < v) :
    0 < S.lam u v := by
  refine lt_of_le_of_ne (lam_nonneg hout h huv) (fun h1 => ?_)
  have h0 : 0 ≤ u + v := (S.D_sub h).1
  -- a point `(x, v)` of the domain with `u < x < v`
  obtain ⟨x, hux, hxv, hx⟩ : ∃ x, u < x ∧ x < v ∧ (x, v) ∈ S.D := by
    have h2 : Tendsto (fun x : ℝ => ((x, v) : ℝ × ℝ)) (𝓝[Ioo u v] u) (𝓝[E] (u, v)) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · exact ((continuous_id.prodMk continuous_const).tendsto u).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with x hx
        exact ⟨by show 0 ≤ x + v; linarith [hx.1], hx.2.le⟩
    have h3 : (𝓝[Ioo u v] u).NeBot := left_nhdsWithin_Ioo_neBot huv
    obtain ⟨x, hx1, hx2⟩ := ((h2.eventually (S.D_open _ h)).and self_mem_nhdsWithin).exists
    exact ⟨x, hx2.1, hx2.2, hx1⟩
  have hmem : ∀ y ∈ Icc u x, (y, v) ∈ S.D := fun y hy => S.mem_u hx h0 hy
  have h3 := lt_of_deriv_pos (F := fun y => -(S.r y v * S.lam y v))
    (F' := fun y => -(-S.Om y v / 4)) hux
    ((S.cont_line_u S.r_C1.cont hx h0).mul (S.cont_line_u S.lam_C1.cont hx h0)).neg
    (fun y hy => (S.rlam_u (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1])
      (hy.2.trans hxv)).neg)
    (fun y hy => by
      have := S.Om_pos y v (hmem y ⟨hy.1.le, hy.2.le⟩)
      linarith)
  have h4 := mul_nonneg (S.r_pos x v hx hxv).le (lam_nonneg hout hx hxv)
  simp only [← h1, mul_zero, neg_zero] at h3
  linarith

/-- `∂_v r > 0` on the whole domain. On the centre it is a limit of positive values, and it does
not vanish because `∂_u r ∂_v r = -Ω²/4` there. -/
lemma lam_pos (hout : S.OutgoingComplete) (h : (u, v) ∈ S.D) : 0 < S.lam u v := by
  have huv : u ≤ v := (S.D_sub h).2
  rcases huv.eq_or_lt with h1 | h1
  · subst h1
    have h0 : 0 ≤ u + u := (S.D_sub h).1
    have hne : S.lam u u ≠ 0 := by
      intro h2
      have h3 := S.lam_mul_nu_centre h
      have h4 := S.Om_pos u u h
      rw [h2, zero_mul] at h3
      linarith
    have h2 : Tendsto (fun y : ℝ => ((u, y) : ℝ × ℝ)) (𝓝[>] u) (𝓝[E] (u, u)) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · exact ((continuous_const.prodMk continuous_id).tendsto u).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with y hy
        have hy' : u < y := hy
        exact ⟨by show 0 ≤ u + y; linarith, hy'.le⟩
    have h3 : ∀ᶠ y in 𝓝[>] u, (u, y) ∈ S.D := h2.eventually (S.D_open _ h)
    have h4 : Tendsto (fun y : ℝ => ((u, y) : ℝ × ℝ)) (𝓝[>] u) (𝓝[S.D] (u, u)) :=
      tendsto_nhdsWithin_iff.2 ⟨h2.mono_right nhdsWithin_le_nhds, h3⟩
    have h5 : Tendsto (fun y => S.lam u y) (𝓝[>] u) (𝓝 (S.lam u u)) :=
      Tendsto.comp (g := fun p : ℝ × ℝ => S.lam p.1 p.2) (S.lam_C1.cont (u, u) h) h4
    refine lt_of_le_of_ne (ge_of_tendsto h5 ?_) hne.symm
    filter_upwards [h3, self_mem_nhdsWithin] with y hy hy'
    exact (lam_pos_off hout hy hy').le
  · exact lam_pos_off hout h h1

/-- The centre belongs to the domain: an ingoing ray that does not reach the centre has affine
length at most `4 r ∂_v r (-v, v)`. -/
lemma centre_mem (hout : S.OutgoingComplete) (hin : S.IngoingComplete) (hv : 0 ≤ v) :
    (v, v) ∈ S.D := by
  by_contra hvD
  obtain ⟨u, hu, hlt⟩ := hin v hv hvD (4 * (S.r (-v) v * S.lam (-v) v))
  have h1 : -v ≤ u := by
    have : 0 ≤ u + v := (S.D_sub hu).1
    linarith
  have huv : u < v := by
    have h2 : u ≤ v := (S.D_sub hu).2
    refine lt_of_le_of_ne h2 (fun h3 => ?_)
    rw [h3] at hu
    exact hvD hu
  have h0 : (0 : ℝ) ≤ -v + v := by linarith
  have hint : ∫ x in (-v)..u, -S.Om x v / 4 =
      S.r u v * S.lam u v - S.r (-v) v * S.lam (-v) v :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le (f := fun x => S.r x v * S.lam x v) h1
      ((S.cont_line_u S.r_C1.cont hu h0).mul (S.cont_line_u S.lam_C1.cont hu h0))
      (fun x hx => S.rlam_u (S.mem_u hu h0 ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1])
        (hx.2.trans huv))
      (((S.cont_line_u S.Om_C1.cont hu h0).neg.div_const 4).intervalIntegrable_of_Icc h1)
  have h2 : ∫ x in (-v)..u, -S.Om x v / 4 = -(∫ x in (-v)..u, S.Om x v) / 4 := by
    rw [intervalIntegral.integral_div, intervalIntegral.integral_neg]
  have h3 := mul_nonneg (S.r_pos u v hu huv).le (lam_nonneg hout hu huv)
  rw [h2] at hint
  linarith

end CauchyFull

/-- (F3) -/
theorem full (S : CauchyDev) (hout : S.OutgoingComplete) (hin : S.IngoingComplete) :
    S.D = E ∧ ∀ u v, (u, v) ∈ E → 0 < S.lam u v := by
  have hE : S.D = E := by
    refine Subset.antisymm S.D_sub ?_
    rintro ⟨u, v⟩ h
    have h1 : 0 ≤ u + v := h.1
    have h2 : u ≤ v := h.2
    exact S.D_past v v u v (CauchyFull.centre_mem hout hin (by linarith)) h h2 le_rfl
  refine ⟨hE, fun u v h => CauchyFull.lam_pos hout ?_⟩
  rw [hE]
  exact h

end CauchyDev

end ScalarCollapse
