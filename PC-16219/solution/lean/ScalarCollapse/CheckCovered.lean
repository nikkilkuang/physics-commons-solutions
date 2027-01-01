import ScalarCollapse.General

/-!
# Which developments are of the form `Development`?

A development in the variables `(φ, r, Ω²)` (structure `DevOm` of `General.lean`: `Ω² > 0`, `r > 0`
off the centre, no other sign is assumed) is a `Development` with the same `D, φ, r` and with the
Hawking mass if `∂_v r > 0` off the centre. (From review 46.)
-/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse.DevOm
open ScalarCollapse

variable {S : DevOm}

lemma lam_pos_all (hl : ∀ u v, (u, v) ∈ S.D → u < v → 0 < S.lam u v) {u v : ℝ} (h : (u, v) ∈ S.D) : 0 < S.lam u v := by
  rcases (S.D_sub h).2.eq_or_lt with h' | h'
  · have h'' : u = v := h'
    subst h''
    have h1 := centre_prod h; have h2 := S.Om2_pos u u h; have h3 := nu_neg h
    by_contra hcon
    have := mul_nonneg_of_nonpos_of_nonpos (not_lt.1 hcon) h3.le
    linarith
  · exact hl u v h h'

lemma heqD (hl : ∀ u v, (u, v) ∈ S.D → u < v → 0 < S.lam u v) {u v : ℝ} (h0 : (u, v) ∈ S.D) (huv : u < v) :
    (2 * S.mass u v / S.r u v) / ((1 - 2 * S.mass u v / S.r u v) * S.r u v) * S.lam u v * S.nu u v =
      (-S.nu u v * S.lam u v - 1 / 4 * S.Om2 u v) / S.r u v := by
  have h1 := (S.r_pos u v h0 huv).ne'; have h2 := (S.Om2_pos u v h0).ne'
  have h3 := (hl u v h0 huv).ne'; have h4 := (nu_neg h0).ne
  have h5 : 2 * S.mass u v / S.r u v = 1 - -4 * S.lam u v * S.nu u v / S.Om2 u v := by
    have := f_eq h0 huv; linarith
  rw [f_eq h0 huv, h5]
  field_simp
  ring

/-- a development without trapped or marginally trapped spheres is a `Development` -/
def toDev (S : DevOm) (hl : ∀ u v, (u, v) ∈ S.D → u < v → 0 < S.lam u v) : Development :=
  { D := S.D, D_sub := S.D_sub, D_init := S.D_init, D_past := S.D_past, D_open := S.D_open
    φ := S.φ, r := S.r, m := S.mass, lam := S.lam, nu := S.nu, P := S.P, W := S.W
    lam_u := S.lam_u, lam_v := S.lam_v, nu_u := S.nu_u, nu_v := S.nu_v
    P_u := S.P_u, P_v := S.P_v, W_u := S.W_u, W_v := S.W_v, φ_u := S.φ_u, φ_v := S.φ_v
    r_C1 := S.r_C1, lam_C1 := S.lam_C1, nu_C1 := S.nu_C1, rφ_C1 := S.rφ_C1, P_C1 := S.P_C1, W_C1 := S.W_C1
    m_cont := (S.r_C1.cont.div_const 2).mul (continuousOn_const.add
        (((continuousOn_const.mul S.lam_C1.cont).mul S.nu_C1.cont).div S.Om2_cont (fun p hp => (S.Om2_pos p.1 p.2 hp).ne')))
    hφ_u := S.hφ_u
    hφ_v := S.hφ_v
    r_centre := S.r_centre
    m_centre := fun u h => by unfold mass; rw [S.r_centre u h]; ring
    lam_pos := fun u v h => lam_pos_all hl h
    nu_neg := fun u v h => nu_neg h
    mu_lt := fun u v h huv => by
      have h1 := f_eq h huv
      have h2 : 0 < -4 * S.lam u v * S.nu u v / S.Om2 u v := by
        have a1 := hl u v h huv; have a2 := nu_neg h
        refine div_pos ?_ (S.Om2_pos u v h)
        nlinarith [mul_pos a1 (neg_pos.2 a2)]
      linarith
    eq_lam := fun u v h hu huv => by
      rw [heqD hl h huv, eq_div_iff (S.r_pos u v h huv).ne', mul_comm]
      exact S.e1_u u v h hu huv
    eq_nu := fun u v h huv => by
      rw [heqD hl h huv, eq_div_iff (S.r_pos u v h huv).ne', mul_comm]
      exact S.e1_v u v h huv
    eq_m_u := fun u v h0 hu huv => by
      have h1 := (S.r_pos u v h0 huv).ne'; have h2 := (S.Om2_pos u v h0).ne'
      have h4 := (nu_neg h0).ne
      have d := ((S.r_C1.deriv_u u v h0 hu huv).div_const 2).mul ((((((S.lam_C1.deriv_u u v h0 hu huv).const_mul 4).mul
        (S.nu_C1.deriv_u u v h0 hu huv)).div (S.hOm_u u v h0 hu huv) h2)).const_add 1)
      refine d.congr_deriv ?_
      rw [f_eq h0 huv]
      have k1 : S.lam_u u v = (-S.nu u v * S.lam u v - 1 / 4 * S.Om2 u v) / S.r u v := by
        rw [eq_div_iff h1, mul_comm]; exact S.e1_u u v h0 hu huv
      have k2 : S.nu_u u v = S.nu u v * (S.Om2_u u v / S.Om2 u v) - S.r u v * S.φ_u u v ^ 2 := by
        have := S.e4 u v h0 hu huv; linarith
      simp only [Pi.mul_apply, Pi.div_apply]
      rw [k1, k2]
      field_simp
      ring
    eq_m_v := fun u v h0 huv => by
      have h1 := (S.r_pos u v h0 huv).ne'; have h2 := (S.Om2_pos u v h0).ne'
      have h4 := (hl u v h0 huv).ne'
      have d := ((S.r_C1.deriv_v u v h0 huv).div_const 2).mul ((((((S.lam_C1.deriv_v u v h0 huv).const_mul 4).mul
        (S.nu_C1.deriv_v u v h0 huv)).div (S.hOm_v u v h0 huv) h2)).const_add 1)
      refine d.congr_deriv ?_
      rw [f_eq h0 huv]
      have k1 : S.nu_v u v = (-S.nu u v * S.lam u v - 1 / 4 * S.Om2 u v) / S.r u v := by
        rw [eq_div_iff h1, mul_comm]; exact S.e1_v u v h0 huv
      have k2 : S.lam_v u v = S.lam u v * (S.Om2_v u v / S.Om2 u v) - S.r u v * S.φ_v u v ^ 2 := by
        have := S.e5 u v h0 huv; linarith
      simp only [Pi.mul_apply, Pi.div_apply]
      rw [k1, k2]
      field_simp
      ring
    eq_φ := fun u v h hu huv => by
      rw [S.e3 u v h hu huv, heqD hl h huv]
      congr 1
      rw [eq_div_iff (S.r_pos u v h huv).ne', mul_comm]
      exact S.e1_u u v h hu huv }

/-- the `Omega2` of the project is the `Ω²` of the metric (off the centre) -/
theorem omega2_eq (S : DevOm) (hl : ∀ u v, (u, v) ∈ S.D → u < v → 0 < S.lam u v) {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) :
    (S.toDev hl).Omega2 u v = S.Om2 u v := by
  show 4 * S.lam u v * (-S.nu u v) / (1 - 2 * S.mass u v / S.r u v) = S.Om2 u v
  have h2 := (S.Om2_pos u v h).ne'; have h3 := (hl u v h huv).ne'; have h4 := (nu_neg h).ne
  rw [f_eq h huv]; field_simp

/-- the two notions of completeness of the ingoing radial null geodesics agree -/
theorem ingoingComplete_iff (S : DevOm) (hl : ∀ u v, (u, v) ∈ S.D → u < v → 0 < S.lam u v) :
    (S.toDev hl).IngoingComplete ↔ S.IngoingComplete := by
  have key : ∀ v, (v, v) ∉ S.D → ∀ u, (u, v) ∈ S.D →
      ∫ x in (1 : ℝ)..u, (S.toDev hl).Omega2 x v = ∫ x in (1 : ℝ)..u, S.Om2 x v := by
    intro v hv u hu
    refine intervalIntegral.integral_congr (fun x hx => ?_)
    rw [uIcc_of_le (S.D_sub hu).1] at hx
    have hxD := S.D_past u v x v hu hx.1 hx.2 (hx.2.trans (S.D_sub hu).2) le_rfl
    exact omega2_eq S hl hxD (lt_of_le_of_ne (S.D_sub hxD).2 (by rintro rfl; exact hv hxD))
  constructor
  · intro h v hv hn C
    obtain ⟨u, hu, hlt⟩ := h v hv hn C
    exact ⟨u, hu, by rw [← key v hn u hu]; exact hlt⟩
  · intro h v hv hn C
    obtain ⟨u, hu, hlt⟩ := h v hv hn C
    exact ⟨u, hu, by rw [key v hn u hu]; exact hlt⟩

end ScalarCollapse.DevOm
