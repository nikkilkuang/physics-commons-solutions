import ScalarCollapse.DevCentre

/-!
# Developments with and without trapped spheres

`Development` assumes `∂_v r > 0`, `∂_u r < 0`, `2m/r < 1`; `DevOm` (`General.lean`) assumes no sign.
Every `Development` is a `DevOm` with the same domain (`toDevOm`), and the part `{∂_v r > 0}` of a
`DevOm` is a `Development` (`regularPart`).

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.deprecated false
noncomputable section

namespace ScalarCollapse

namespace Trapped

/-! ### Every `Development` is a `DevOm` with the same domain -/

lemma alg_u {lam nu nu_u r m φu F : ℝ} (hl : lam ≠ 0) (hn : nu ≠ 0) (hr : r ≠ 0) (hF : F ≠ 0)
    (hm : 2 * m = (1 - F) * r) :
    ((4 * ((1 - F) / (F * r) * lam * nu) * -nu + 4 * lam * -nu_u) * F -
      4 * lam * -nu * -((2 * (F * r ^ 2 * φu ^ 2 / (2 * nu)) * r - 2 * m * nu) / r ^ 2)) / F ^ 2 =
    4 * lam * -nu / F * ((nu_u + r * φu ^ 2) / nu) := by
  rw [hm]; field_simp; ring

lemma alg_v {lam nu lam_v r m φv F : ℝ} (hl : lam ≠ 0) (hn : nu ≠ 0) (hr : r ≠ 0) (hF : F ≠ 0)
    (hm : 2 * m = (1 - F) * r) :
    ((4 * lam_v * -nu + 4 * lam * -((1 - F) / (F * r) * lam * nu)) * F -
      4 * lam * -nu * -((2 * (F * r ^ 2 * φv ^ 2 / (2 * lam)) * r - 2 * m * lam) / r ^ 2)) / F ^ 2 =
    4 * lam * -nu / F * ((lam_v + r * φv ^ 2) / lam) := by
  rw [hm]; field_simp; ring

/-- a `Development` in the variables `(φ, r, Ω²)`, with `Ω² = -4λν/(1-μ)` -/
def toDevOm (S : Development) : DevOm where
  D := S.D
  D_sub := S.D_sub
  D_init := S.D_init
  D_past := S.D_past
  D_open := S.D_open
  φ := S.φ
  r := S.r
  Om2 := S.Omega2
  lam := S.lam
  nu := S.nu
  P := S.P
  W := S.W
  lam_u := S.lam_u
  lam_v := S.lam_v
  nu_u := S.nu_u
  nu_v := S.nu_v
  P_u := S.P_u
  P_v := S.P_v
  W_u := S.W_u
  W_v := S.W_v
  φ_u := S.φ_u
  φ_v := S.φ_v
  Om2_u := fun u v => S.Omega2 u v * ((S.nu_u u v + S.r u v * S.φ_u u v ^ 2) / S.nu u v)
  Om2_v := fun u v => S.Omega2 u v * ((S.lam_v u v + S.r u v * S.φ_v u v ^ 2) / S.lam u v)
  r_C1 := S.r_C1
  lam_C1 := S.lam_C1
  nu_C1 := S.nu_C1
  rφ_C1 := S.rφ_C1
  P_C1 := S.P_C1
  W_C1 := S.W_C1
  hφ_u := S.hφ_u
  hφ_v := S.hφ_v
  Om2_cont := Om_cont S
  Om2_pos := fun _ _ h => Om_pos S h
  hOm_u := fun u v h hu huv => by
    have hr := (Development.r_pos h huv).ne'
    have hf := (f_pos S h).ne'
    have hl := (S.lam_pos u v h).ne'
    have hn := (S.nu_neg u v h).ne
    have h1 := S.lam_C1.deriv_u u v h hu huv
    have h2 := S.nu_C1.deriv_u u v h hu huv
    have h3 := S.eq_m_u u v h hu huv
    have h4 := S.r_C1.deriv_u u v h hu huv
    refine (((h1.const_mul 4).mul h2.neg).div (((h3.const_mul 2).div h4 hr).const_sub 1) hf).congr_deriv ?_
    rw [S.eq_lam u v h hu huv]
    unfold Development.Omega2
    have hm : 2 * S.m u v = (1 - (1 - 2 * S.m u v / S.r u v)) * S.r u v := by field_simp; ring
    have hF : 2 * S.m u v / S.r u v = 1 - (1 - 2 * S.m u v / S.r u v) := by ring
    generalize hG : 1 - 2 * S.m u v / S.r u v = F at hf hm hF ⊢
    rw [hF]
    exact alg_u hl hn hr hf hm
  hOm_v := fun u v h huv => by
    have hr := (Development.r_pos h huv).ne'
    have hf := (f_pos S h).ne'
    have hl := (S.lam_pos u v h).ne'
    have hn := (S.nu_neg u v h).ne
    have h1 := S.lam_C1.deriv_v u v h huv
    have h2 := S.nu_C1.deriv_v u v h huv
    have h3 := S.eq_m_v u v h huv
    have h4 := S.r_C1.deriv_v u v h huv
    refine (((h1.const_mul 4).mul h2.neg).div (((h3.const_mul 2).div h4 hr).const_sub 1) hf).congr_deriv ?_
    rw [S.eq_nu u v h huv]
    unfold Development.Omega2
    have hm : 2 * S.m u v = (1 - (1 - 2 * S.m u v / S.r u v)) * S.r u v := by field_simp; ring
    have hF : 2 * S.m u v / S.r u v = 1 - (1 - 2 * S.m u v / S.r u v) := by ring
    generalize hG : 1 - 2 * S.m u v / S.r u v = F at hf hm hF ⊢
    rw [hF]
    exact alg_v hl hn hr hf hm
  r_centre := S.r_centre
  r_pos := fun _ _ h huv => Development.r_pos h huv
  e1_u := fun u v h hu huv => by
    have hr := (Development.r_pos h huv).ne'
    have hf := (f_pos S h).ne'
    rw [S.eq_lam u v h hu huv]
    unfold Development.Omega2
    have hF : 2 * S.m u v / S.r u v = 1 - (1 - 2 * S.m u v / S.r u v) := by ring
    generalize hG : 1 - 2 * S.m u v / S.r u v = F at hf hF ⊢
    rw [hF]
    field_simp
    ring
  e1_v := fun u v h huv => by
    have hr := (Development.r_pos h huv).ne'
    have hf := (f_pos S h).ne'
    rw [S.eq_nu u v h huv]
    unfold Development.Omega2
    have hF : 2 * S.m u v / S.r u v = 1 - (1 - 2 * S.m u v / S.r u v) := by ring
    generalize hG : 1 - 2 * S.m u v / S.r u v = F at hf hF ⊢
    rw [hF]
    field_simp
    ring
  e3 := fun u v h hu huv => by rw [S.eq_φ u v h hu huv, S.eq_lam u v h hu huv]
  e4 := fun u v h hu huv => by
    have h1 := (Om_pos S h).ne'
    have hn := (S.nu_neg u v h).ne
    field_simp
  e5 := fun u v h huv => by
    have h1 := (Om_pos S h).ne'
    have hl := (S.lam_pos u v h).ne'
    field_simp

/-! ### The part `{∂_v r > 0}` of a `DevOm` is a `Development` -/

/-- the region without trapped and marginally trapped spheres is a past set -/
lemma lam_pos_past (M : DevOm) {u v u' v' : ℝ} (h : (u, v) ∈ M.D) (hl : 0 < M.lam u v)
    (a : 1 ≤ u') (b : u' ≤ u) (c : u' ≤ v') (d : v' ≤ v) : 0 < M.lam u' v' := by
  have hD : ∀ x ∈ Icc 1 u, (x, v) ∈ M.D := fun x hx =>
    M.D_past u v x v h hx.1 hx.2 (hx.2.trans (M.D_sub h).2) le_rfl
  -- first along the ingoing ray: `∂_u(rλ) = -Ω²/4 < 0`
  have h1 : 0 < M.lam u' v := by
    rcases b.eq_or_lt with e | b'
    · rw [e]; exact hl
    · have huv : u ≤ v := (M.D_sub h).2
      have hsub : Icc u' u ⊆ Icc 1 u := Icc_subset_Icc_left a
      obtain ⟨x, hx, he⟩ := exists_hasDerivAt_eq_slope (fun x => M.r x v * M.lam x v)
        (fun x => M.nu x v * M.lam x v + M.r x v * M.lam_u x v) b'
        (((DevOm.ray M.r_C1.cont h).mul (DevOm.ray M.lam_C1.cont h)).mono hsub)
        (fun x hx => (M.r_C1.deriv_u x v (hD x (hsub ⟨hx.1.le, hx.2.le⟩)) (a.trans_lt hx.1)
            (hx.2.trans_le huv)).mul
          (M.lam_C1.deriv_u x v (hD x (hsub ⟨hx.1.le, hx.2.le⟩)) (a.trans_lt hx.1) (hx.2.trans_le huv)))
      have hxD := hD x (hsub ⟨hx.1.le, hx.2.le⟩)
      rw [M.e1_u x v hxD (a.trans_lt hx.1) (hx.2.trans_le huv), eq_div_iff (sub_pos.2 b').ne'] at he
      have h2 := M.Om2_pos x v hxD
      have h3 : 0 ≤ M.r u v := by
        rcases huv.eq_or_lt with e | e
        · subst e; exact (M.r_centre u h).ge
        · exact (M.r_pos u v h e).le
      have h4 : (M.nu x v * M.lam x v + (-M.nu x v * M.lam x v - 1 / 4 * M.Om2 x v)) * (u - u') < 0 :=
        mul_neg_of_neg_of_pos (by linarith) (sub_pos.2 b')
      have h5 : 0 ≤ M.r u v * M.lam u v := mul_nonneg h3 hl.le
      have h6 : 0 < M.r u' v * M.lam u' v := by linarith
      exact (pos_iff_pos_of_mul_pos h6).1 (M.r_pos u' v (hD u' ⟨a, b⟩) (b'.trans_le huv))
  have hD1 : (u', v) ∈ M.D := hD u' ⟨a, b⟩
  -- then along the outgoing cone: `∂_v(λ/Ω²) ≤ 0`
  rcases d.eq_or_lt with e | d'
  · rw [e]; exact h1
  rcases c.eq_or_lt with e | c'
  · have h2 : (v', v') ∈ M.D := by rw [← e]; exact M.D_past u' v u' u' hD1 a le_rfl le_rfl (c.trans d)
    rw [e]; exact DevOm.lam_pos_of_centre h2 h2
  have hm : ∀ y ∈ Icc v' v, (u', y) ∈ M.D := fun y hy =>
    M.D_past u' v u' y hD1 a le_rfl (c.trans hy.1) hy.2
  have hsub : Icc v' v ⊆ Icc u' v := Icc_subset_Icc_left c
  obtain ⟨y, hy, he⟩ := exists_hasDerivAt_eq_slope (fun y => M.lam u' y / M.Om2 u' y) _ d'
    (((DevOm.cone M.lam_C1.cont hD1).div (DevOm.cone M.Om2_cont hD1)
      (fun y hy => (M.Om2_pos u' y (M.D_past u' v u' y hD1 a le_rfl hy.1 hy.2)).ne')).mono hsub)
    (fun y hy => (M.lam_C1.deriv_v u' y (hm y ⟨hy.1.le, hy.2.le⟩) (c'.trans hy.1)).div
      (M.hOm_v u' y (hm y ⟨hy.1.le, hy.2.le⟩) (c'.trans hy.1))
      (M.Om2_pos u' y (hm y ⟨hy.1.le, hy.2.le⟩)).ne')
  have hyD := hm y ⟨hy.1.le, hy.2.le⟩
  have hO := M.Om2_pos u' y hyD
  have h5 := M.e5 u' y hyD (c'.trans hy.1)
  have h6 : M.lam_v u' y = M.lam u' y * (M.Om2_v u' y / M.Om2 u' y) - M.r u' y * M.φ_v u' y ^ 2 := by
    linarith
  have h7 : (M.lam_v u' y * M.Om2 u' y - M.lam u' y * M.Om2_v u' y) / M.Om2 u' y ^ 2 =
      -(M.r u' y * M.φ_v u' y ^ 2) / M.Om2 u' y := by
    rw [h6]; field_simp; ring
  rw [h7, eq_div_iff (sub_pos.2 d').ne'] at he
  have h8 : -(M.r u' y * M.φ_v u' y ^ 2) / M.Om2 u' y * (v - v') ≤ 0 := by
    refine mul_nonpos_of_nonpos_of_nonneg (div_nonpos_of_nonpos_of_nonneg ?_ hO.le) (sub_pos.2 d').le
    have := M.r_pos u' y hyD (c'.trans hy.1)
    have := mul_nonneg this.le (sq_nonneg (M.φ_v u' y))
    linarith
  have h9 : 0 < M.lam u' v / M.Om2 u' v := div_pos h1 (M.Om2_pos u' v hD1)
  have h10 : 0 < M.lam u' v' / M.Om2 u' v' := by linarith
  have h11 := M.Om2_pos u' v' (hm v' ⟨le_rfl, d⟩)
  exact (div_pos_iff_of_pos_right h11).1 h10

lemma c1_mono {D D' : Set (ℝ × ℝ)} {F Fu Fv : ℝ → ℝ → ℝ} (h : C1On D F Fu Fv) (hs : D' ⊆ D) :
    C1On D' F Fu Fv :=
  ⟨h.cont.mono hs, h.cont_u.mono hs, h.cont_v.mono hs, fun u v a => h.deriv_u u v (hs a),
    fun u v a => h.deriv_v u v (hs a)⟩

/-- `μ/((1-μ)r) λν = (-νλ - Ω²/4)/r` where `λ > 0` -/
lemma heq (M : DevOm) {u v : ℝ} (h0 : (u, v) ∈ M.D) (hl : 0 < M.lam u v) (huv : u < v) :
    (2 * M.mass u v / M.r u v) / ((1 - 2 * M.mass u v / M.r u v) * M.r u v) * M.lam u v * M.nu u v =
      (-M.nu u v * M.lam u v - 1 / 4 * M.Om2 u v) / M.r u v := by
  have h1 := (M.r_pos u v h0 huv).ne'; have h2 := (M.Om2_pos u v h0).ne'
  have h3 := hl.ne'; have h4 := (DevOm.nu_neg h0).ne
  have h5 : 2 * M.mass u v / M.r u v = 1 - -4 * M.lam u v * M.nu u v / M.Om2 u v := by
    have := DevOm.f_eq h0 huv; linarith
  rw [DevOm.f_eq h0 huv, h5]
  field_simp
  ring

/-- the part `{∂_v r > 0}` of `M` is a `Development` (`∂_v r > 0` on the initial cone is assumed) -/
def regularPart (M : DevOm) (hcone : ∀ v, 1 ≤ v → 0 < M.lam 1 v) : Development where
  D := {p | p ∈ M.D ∧ 0 < M.lam p.1 p.2}
  D_sub := fun _ hp => M.D_sub hp.1
  D_init := fun v hv => ⟨M.D_init v hv, hcone v hv⟩
  D_past := fun u v u' v' h a b c d => ⟨M.D_past u v u' v' h.1 a b c d, lam_pos_past M h.1 h.2 a b c d⟩
  D_open := fun p hp => by
    have h1 : ∀ᶠ q in 𝓝[M.D] p, 0 < M.lam q.1 q.2 :=
      (M.lam_C1.cont p hp.1).eventually (lt_mem_nhds hp.2)
    have h2 : 𝓝[Q] p ≤ 𝓝[M.D] p := nhdsWithin_le_iff.2 (M.D_open p hp.1)
    exact (M.D_open p hp.1).and (h2 h1)
  φ := M.φ
  r := M.r
  m := M.mass
  lam := M.lam
  nu := M.nu
  P := M.P
  W := M.W
  lam_u := M.lam_u
  lam_v := M.lam_v
  nu_u := M.nu_u
  nu_v := M.nu_v
  P_u := M.P_u
  P_v := M.P_v
  W_u := M.W_u
  W_v := M.W_v
  φ_u := M.φ_u
  φ_v := M.φ_v
  r_C1 := c1_mono M.r_C1 (fun _ h => h.1)
  lam_C1 := c1_mono M.lam_C1 (fun _ h => h.1)
  nu_C1 := c1_mono M.nu_C1 (fun _ h => h.1)
  rφ_C1 := c1_mono M.rφ_C1 (fun _ h => h.1)
  P_C1 := c1_mono M.P_C1 (fun _ h => h.1)
  W_C1 := c1_mono M.W_C1 (fun _ h => h.1)
  m_cont := by
    refine ContinuousOn.mono (s := M.D) ?_ (fun _ h => h.1)
    exact (M.r_C1.cont.div_const 2).mul (continuousOn_const.add
      (((continuousOn_const.mul M.lam_C1.cont).mul M.nu_C1.cont).div M.Om2_cont
        (fun p hp => (M.Om2_pos p.1 p.2 hp).ne')))
  hφ_u := fun u v h => M.hφ_u u v h.1
  hφ_v := fun u v h => M.hφ_v u v h.1
  r_centre := fun u h => M.r_centre u h.1
  m_centre := fun u h => by unfold DevOm.mass; rw [M.r_centre u h.1]; ring
  lam_pos := fun _ _ h => h.2
  nu_neg := fun _ _ h => DevOm.nu_neg h.1
  mu_lt := fun u v h huv => by
    have h1 := DevOm.f_eq h.1 huv
    have h2 : 0 < -4 * M.lam u v * M.nu u v / M.Om2 u v := by
      refine div_pos ?_ (M.Om2_pos u v h.1)
      have a2 := DevOm.nu_neg h.1
      nlinarith [mul_pos h.2 (neg_pos.2 a2)]
    linarith
  eq_lam := fun u v h hu huv => by
    rw [heq M h.1 h.2 huv, eq_div_iff (M.r_pos u v h.1 huv).ne', mul_comm]
    exact M.e1_u u v h.1 hu huv
  eq_nu := fun u v h huv => by
    rw [heq M h.1 h.2 huv, eq_div_iff (M.r_pos u v h.1 huv).ne', mul_comm]
    exact M.e1_v u v h.1 huv
  eq_m_u := fun u v h hu huv => by
    have h0 := h.1
    have h1 := (M.r_pos u v h0 huv).ne'; have h2 := (M.Om2_pos u v h0).ne'
    have h4 := (DevOm.nu_neg h0).ne
    have d := ((M.r_C1.deriv_u u v h0 hu huv).div_const 2).mul
      ((((((M.lam_C1.deriv_u u v h0 hu huv).const_mul 4).mul
        (M.nu_C1.deriv_u u v h0 hu huv)).div (M.hOm_u u v h0 hu huv) h2)).const_add 1)
    refine d.congr_deriv ?_
    rw [DevOm.f_eq h0 huv]
    have k1 : M.lam_u u v = (-M.nu u v * M.lam u v - 1 / 4 * M.Om2 u v) / M.r u v := by
      rw [eq_div_iff h1, mul_comm]; exact M.e1_u u v h0 hu huv
    have k2 : M.nu_u u v = M.nu u v * (M.Om2_u u v / M.Om2 u v) - M.r u v * M.φ_u u v ^ 2 := by
      have := M.e4 u v h0 hu huv; linarith
    simp only [Pi.mul_apply, Pi.div_apply]
    rw [k1, k2]
    field_simp
    ring
  eq_m_v := fun u v h huv => by
    have h0 := h.1
    have h1 := (M.r_pos u v h0 huv).ne'; have h2 := (M.Om2_pos u v h0).ne'
    have h4 := h.2.ne'
    have d := ((M.r_C1.deriv_v u v h0 huv).div_const 2).mul
      ((((((M.lam_C1.deriv_v u v h0 huv).const_mul 4).mul
        (M.nu_C1.deriv_v u v h0 huv)).div (M.hOm_v u v h0 huv) h2)).const_add 1)
    refine d.congr_deriv ?_
    rw [DevOm.f_eq h0 huv]
    have k1 : M.nu_v u v = (-M.nu u v * M.lam u v - 1 / 4 * M.Om2 u v) / M.r u v := by
      rw [eq_div_iff h1, mul_comm]; exact M.e1_v u v h0 huv
    have k2 : M.lam_v u v = M.lam u v * (M.Om2_v u v / M.Om2 u v) - M.r u v * M.φ_v u v ^ 2 := by
      have := M.e5 u v h0 huv; linarith
    simp only [Pi.mul_apply, Pi.div_apply]
    rw [k1, k2]
    field_simp
    ring
  eq_φ := fun u v h hu huv => by
    rw [M.e3 u v h.1 hu huv, heq M h.1 h.2 huv]
    congr 1
    rw [eq_div_iff (M.r_pos u v h.1 huv).ne', mul_comm]
    exact M.e1_u u v h.1 hu huv

end Trapped

end ScalarCollapse
