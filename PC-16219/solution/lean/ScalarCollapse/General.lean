import ScalarCollapse.Complete
import ScalarCollapse.CheckDefs

/-!
# Completeness implies hypothesis (i), without assumptions on trapped spheres

`Development` (`Complete.lean`) assumes `∂_v r > 0` and `2m/r < 1` on the whole domain. Here a
development is given in the original variables `(φ, r, Ω²)` of the system (Luk–Oh, (SSESF)), without
any assumption on the signs of `∂_v r`, `∂_u r` and `1 - 2m/r`; trapped spheres are allowed.
Completeness of the ingoing radial null geodesics that do not end on the centre implies `D = Q` and
all these signs, and then the main theorem applies: `DevOm.complete_scatters`. The conclusions are in
the literal form of `CheckDefs.lean`. (From review 46.)
-/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse
open Check

/-- A `C¹` solution `(φ, r, Ω²)` of the field equations on a domain `D ⊆ Q` (relatively open, containing
the initial cone, and containing the past in `Q` of each of its points), with a regular centre. `Om2` is
`Ω²`; the other fields are names of derivatives as in `Development`. Nothing is assumed about the signs of
`∂_v r`, `∂_u r` and `1 - 2m/r`: trapped spheres are allowed. -/
structure DevOm where
  D : Set (ℝ × ℝ)
  D_sub : D ⊆ Q
  D_init : ∀ v, 1 ≤ v → (1, v) ∈ D
  D_past : ∀ u v u' v', (u, v) ∈ D → 1 ≤ u' → u' ≤ u → u' ≤ v' → v' ≤ v → (u', v') ∈ D
  D_open : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D
  φ : ℝ → ℝ → ℝ
  r : ℝ → ℝ → ℝ
  Om2 : ℝ → ℝ → ℝ
  lam : ℝ → ℝ → ℝ
  nu : ℝ → ℝ → ℝ
  P : ℝ → ℝ → ℝ
  W : ℝ → ℝ → ℝ
  lam_u : ℝ → ℝ → ℝ
  lam_v : ℝ → ℝ → ℝ
  nu_u : ℝ → ℝ → ℝ
  nu_v : ℝ → ℝ → ℝ
  P_u : ℝ → ℝ → ℝ
  P_v : ℝ → ℝ → ℝ
  W_u : ℝ → ℝ → ℝ
  W_v : ℝ → ℝ → ℝ
  φ_u : ℝ → ℝ → ℝ
  φ_v : ℝ → ℝ → ℝ
  Om2_u : ℝ → ℝ → ℝ
  Om2_v : ℝ → ℝ → ℝ
  r_C1 : C1On D r nu lam
  lam_C1 : C1On D lam lam_u lam_v
  nu_C1 : C1On D nu nu_u nu_v
  rφ_C1 : C1On D (fun u v => r u v * φ u v) W P
  P_C1 : C1On D P P_u P_v
  W_C1 : C1On D W W_u W_v
  hφ_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => φ x v) (φ_u u v) u
  hφ_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => φ u y) (φ_v u v) v
  Om2_cont : ContinuousOn (fun p : ℝ × ℝ => Om2 p.1 p.2) D
  Om2_pos : ∀ u v, (u, v) ∈ D → 0 < Om2 u v
  hOm_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => Om2 x v) (Om2_u u v) u
  hOm_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => Om2 u y) (Om2_v u v) v
  r_centre : ∀ u, (u, u) ∈ D → r u u = 0
  r_pos : ∀ u v, (u, v) ∈ D → u < v → 0 < r u v
  /-- `r ∂_u∂_v r = - ∂_u r ∂_v r - Ω²/4` -/
  e1_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → r u v * lam_u u v = -nu u v * lam u v - 1 / 4 * Om2 u v
  e1_v : ∀ u v, (u, v) ∈ D → u < v → r u v * nu_v u v = -nu u v * lam u v - 1 / 4 * Om2 u v
  /-- the wave equation in the form `∂_u∂_v(rφ) = (∂_u∂_v r) φ` (l. 491) -/
  e3 : ∀ u v, (u, v) ∈ D → 1 < u → u < v → P_u u v = lam_u u v * φ u v
  /-- `2 Ω⁻¹ ∂_u r ∂_u Ω = ∂_u² r + r (∂_u φ)²`, with `2 Ω⁻¹ ∂_u Ω = ∂_u(Ω²)/Ω²` -/
  e4 : ∀ u v, (u, v) ∈ D → 1 < u → u < v → nu u v * (Om2_u u v / Om2 u v) = nu_u u v + r u v * φ_u u v ^ 2
  /-- `2 Ω⁻¹ ∂_v r ∂_v Ω = ∂_v² r + r (∂_v φ)²` -/
  e5 : ∀ u v, (u, v) ∈ D → u < v → lam u v * (Om2_v u v / Om2 u v) = lam_v u v + r u v * φ_v u v ^ 2

namespace DevOm
variable (S : DevOm)

/-- every ingoing radial null geodesic that does not end on the centre has infinite affine length `∫ Ω² du` -/
def IngoingComplete : Prop :=
  ∀ v, 1 ≤ v → (v, v) ∉ S.D → ∀ C : ℝ, ∃ u, (u, v) ∈ S.D ∧ C < ∫ x in (1 : ℝ)..u, S.Om2 x v

variable {S}

lemma ray {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u v : ℝ} (h : (u, v) ∈ S.D) :
    ContinuousOn (fun x => F x v) (Icc 1 u) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop)
    (fun _ hx => S.D_past u v _ v h hx.1 hx.2 (hx.2.trans (S.D_sub h).2) le_rfl)
lemma cone {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u v : ℝ} (h : (u, v) ∈ S.D) :
    ContinuousOn (fun y => F u y) (Icc u v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop)
    (fun _ hy => S.D_past u v u _ h (S.D_sub h).1 le_rfl hy.1 hy.2)

/-- `ν < 0` off the centre: `∂_v(rν) = -Ω²/4` (Luk-Oh, Lemma 4.1) -/
lemma nu_neg_off {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) : S.nu u v < 0 := by
  have hu : 1 ≤ u := (S.D_sub h).1
  have hm : ∀ y ∈ Icc u v, (u, y) ∈ S.D := fun y hy => S.D_past u v u y h hu le_rfl hy.1 hy.2
  obtain ⟨y, hy, he⟩ := exists_hasDerivAt_eq_slope (fun y => S.r u y * S.nu u y)
    (fun y => S.lam u y * S.nu u y + S.r u y * S.nu_v u y) huv
    ((cone S.r_C1.cont h).mul (cone S.nu_C1.cont h))
    (fun y hy => (S.r_C1.deriv_v u y (hm y ⟨hy.1.le, hy.2.le⟩) hy.1).mul
      (S.nu_C1.deriv_v u y (hm y ⟨hy.1.le, hy.2.le⟩) hy.1))
  have hyD := hm y ⟨hy.1.le, hy.2.le⟩
  rw [S.e1_v u y hyD hy.1, S.r_centre u (hm u ⟨le_rfl, huv.le⟩), zero_mul, sub_zero,
    eq_div_iff (sub_pos.2 huv).ne'] at he
  have h1 := S.Om2_pos u y hyD
  have h2 := S.r_pos u v h huv
  have h3 : S.r u v * S.nu u v < 0 := by
    rw [← he]; exact mul_neg_of_neg_of_pos (by linarith) (sub_pos.2 huv)
  by_contra hcon
  have := mul_nonneg h2.le (not_lt.1 hcon)
  linarith

/-- on the centre `λν = -Ω²/4` -/
lemma centre_prod {u : ℝ} (h : (u, u) ∈ S.D) : S.lam u u * S.nu u u = -(1 / 4) * S.Om2 u u := by
  have hu : 1 ≤ u := (S.D_sub h).1
  -- a small piece of the cone is in `D`
  have hev : ∀ᶠ y in 𝓝[>] u, (u, y) ∈ S.D := by
    have h1 : Tendsto (fun y : ℝ => ((u, y) : ℝ × ℝ)) (𝓝[>] u) (𝓝[Q] (u, u)) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · exact (Continuous.tendsto (by fun_prop : Continuous (fun y : ℝ => ((u, y) : ℝ × ℝ))) u).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with y hy using ⟨hu, le_of_lt hy⟩
    exact h1.eventually (S.D_open _ h)
  have lim : ∀ {F : ℝ → ℝ → ℝ}, ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D →
      Tendsto (fun y => F u y) (𝓝[>] u) (𝓝 (F u u)) := by
    intro F hF
    have h1 : Tendsto (fun y : ℝ => ((u, y) : ℝ × ℝ)) (𝓝[>] u) (𝓝[S.D] (u, u)) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, hev⟩
      exact (Continuous.tendsto (by fun_prop : Continuous (fun y : ℝ => ((u, y) : ℝ × ℝ))) u).mono_left nhdsWithin_le_nhds
    exact (hF _ h).tendsto.comp h1
  have a1 := ((lim S.r_C1.cont).mul (lim S.nu_C1.cont_v))
  have a2 := (((lim S.nu_C1.cont).neg.mul (lim S.lam_C1.cont)).sub ((lim S.Om2_cont).const_mul (1 / 4)))
  have a3 := tendsto_nhds_unique (a1.congr' (by
    filter_upwards [hev, self_mem_nhdsWithin] with y hy hy2 using S.e1_v u y hy hy2)) a2
  rw [S.r_centre u h, zero_mul] at a3
  linarith

lemma nu_neg {u v : ℝ} (h : (u, v) ∈ S.D) : S.nu u v < 0 := by
  rcases (S.D_sub h).2.eq_or_lt with h' | h'
  · have h'' : u = v := h'
    subst h''
    have hu : 1 ≤ u := (S.D_sub h).1
    have h1 := centre_prod h
    have h2 := S.Om2_pos u u h
    have h3 : S.nu u u ≠ 0 := by intro h0; rw [h0, mul_zero] at h1; linarith
    -- `ν(u,u) ≤ 0` by continuity
    have hev : ∀ᶠ y in 𝓝[>] u, (u, y) ∈ S.D := by
      have h1 : Tendsto (fun y : ℝ => ((u, y) : ℝ × ℝ)) (𝓝[>] u) (𝓝[Q] (u, u)) := by
        refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
        · exact (Continuous.tendsto (by fun_prop : Continuous (fun y : ℝ => ((u, y) : ℝ × ℝ))) u).mono_left
            nhdsWithin_le_nhds
        · filter_upwards [self_mem_nhdsWithin] with y hy using ⟨hu, le_of_lt hy⟩
      exact h1.eventually (S.D_open _ h)
    have hl : Tendsto (fun y => S.nu u y) (𝓝[>] u) (𝓝 (S.nu u u)) := by
      have h1 : Tendsto (fun y : ℝ => ((u, y) : ℝ × ℝ)) (𝓝[>] u) (𝓝[S.D] (u, u)) := by
        refine tendsto_nhdsWithin_iff.2 ⟨?_, hev⟩
        exact (Continuous.tendsto (by fun_prop : Continuous (fun y : ℝ => ((u, y) : ℝ × ℝ))) u).mono_left
          nhdsWithin_le_nhds
      exact (S.nu_C1.cont _ h).tendsto.comp h1
    have h4 : S.nu u u ≤ 0 := le_of_tendsto hl (by
      filter_upwards [hev, self_mem_nhdsWithin] with y hy hy2 using (nu_neg_off hy hy2).le)
    exact lt_of_le_of_ne h4 h3
  · exact nu_neg_off h h'

/-- Raychaudhuri: `ν/Ω²` is nonincreasing along the ingoing rays. No sign of `λ` is needed. -/
lemma ray_mono {u v : ℝ} (hv : (v, v) ∉ S.D) (h : (u, v) ∈ S.D) :
    ∀ x ∈ Icc 1 u, S.nu x v / S.Om2 x v ≤ S.nu 1 v / S.Om2 1 v := by
  have hm : ∀ y ∈ Icc 1 u, (y, v) ∈ S.D := fun y hy =>
    S.D_past u v y v h hy.1 hy.2 (hy.2.trans (S.D_sub h).2) le_rfl
  have hlt : ∀ y ∈ Icc 1 u, y < v := fun y hy => lt_of_le_of_ne (S.D_sub (hm y hy)).2 (by
    rintro rfl; exact hv (hm y hy))
  have hanti : AntitoneOn (fun x => S.nu x v / S.Om2 x v) (Icc 1 u) := by
    refine antitoneOn_of_hasDerivWithinAt_nonpos (convex_Icc 1 u)
      (f' := fun x => -(S.r x v * S.φ_u x v ^ 2) / S.Om2 x v)
      ((ray S.nu_C1.cont h).div (ray S.Om2_cont h) (fun x hx => (S.Om2_pos x v (hm x hx)).ne')) ?_ ?_
    · intro x hx
      rw [interior_Icc] at hx
      have hx' : x ∈ Icc 1 u := ⟨hx.1.le, hx.2.le⟩
      have hO := (S.Om2_pos x v (hm x hx')).ne'
      have h1 := (S.nu_C1.deriv_u x v (hm x hx') hx.1 (hlt x hx')).div (S.hOm_u x v (hm x hx') hx.1 (hlt x hx')) hO
      refine (h1.congr_deriv ?_).hasDerivWithinAt
      have h4 := S.e4 x v (hm x hx') hx.1 (hlt x hx')
      have h5 : S.nu_u x v = S.nu x v * (S.Om2_u x v / S.Om2 x v) - S.r x v * S.φ_u x v ^ 2 := by linarith
      rw [h5]; field_simp; ring
    · intro x hx
      rw [interior_Icc] at hx
      have hx' : x ∈ Icc 1 u := ⟨hx.1.le, hx.2.le⟩
      have h1 := S.Om2_pos x v (hm x hx')
      have h2 := S.r_pos x v (hm x hx') (hlt x hx')
      rw [neg_div]; exact neg_nonpos.2 (by positivity)
  intro x hx
  exact hanti ⟨le_rfl, hx.1.trans hx.2⟩ hx hx.1

/-- a ray that does not end on the centre has finite affine length -/
lemma length_le {u v : ℝ} (hv : (v, v) ∉ S.D) (h : (u, v) ∈ S.D) :
    ∫ x in (1 : ℝ)..u, S.Om2 x v ≤ S.Om2 1 v / (-S.nu 1 v) * S.r 1 v := by
  have hu : 1 ≤ u := (S.D_sub h).1
  have hm : ∀ y ∈ Icc 1 u, (y, v) ∈ S.D := fun y hy =>
    S.D_past u v y v h hy.1 hy.2 (hy.2.trans (S.D_sub h).2) le_rfl
  have hlt : ∀ y ∈ Icc 1 u, y < v := fun y hy => lt_of_le_of_ne (S.D_sub (hm y hy)).2 (by
    rintro rfl; exact hv (hm y hy))
  have h1m : (1:ℝ) ∈ Icc 1 u := ⟨le_rfl, hu⟩
  have hO1 := S.Om2_pos 1 v (hm 1 h1m)
  have hn1 := nu_neg (hm 1 h1m)
  set K := S.Om2 1 v / (-S.nu 1 v) with hK
  have hK0 : 0 < K := div_pos hO1 (by linarith)
  have hle : ∀ x ∈ Icc 1 u, S.Om2 x v ≤ K * (-S.nu x v) := by
    intro x hx
    have h1 := ray_mono hv h x hx
    have h2 := S.Om2_pos x v (hm x hx)
    rw [div_le_div_iff₀ h2 hO1] at h1
    rw [hK, div_mul_eq_mul_div, le_div_iff₀ (by linarith)]
    linarith
  have hcn : ContinuousOn (fun x => S.nu x v) (Icc 1 u) := ray S.nu_C1.cont h
  have hcO : ContinuousOn (fun x => S.Om2 x v) (Icc 1 u) := ray S.Om2_cont h
  have hcr : ContinuousOn (fun x => -S.r x v) (Icc 1 u) := (ray S.r_C1.cont h).neg
  have hint : ∫ x in (1 : ℝ)..u, -S.nu x v = -S.r u v - -S.r 1 v :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hu hcr
      (fun x hx => (S.r_C1.deriv_u x v (hm x ⟨hx.1.le, hx.2.le⟩) hx.1 (hlt x ⟨hx.1.le, hx.2.le⟩)).neg)
      (hcn.neg.intervalIntegrable_of_Icc hu)
  have hI : ∫ x in (1 : ℝ)..u, S.Om2 x v ≤ ∫ x in (1 : ℝ)..u, K * (-S.nu x v) :=
    intervalIntegral.integral_mono_on hu (hcO.intervalIntegrable_of_Icc hu)
      ((continuousOn_const.mul hcn.neg).intervalIntegrable_of_Icc hu) hle
  rw [intervalIntegral.integral_const_mul, hint] at hI
  refine hI.trans (mul_le_mul_of_nonneg_left ?_ hK0.le)
  have := S.r_pos u v h (hlt u ⟨hu, le_rfl⟩)
  linarith

theorem D_eq (hc : S.IngoingComplete) : S.D = Q := by
  have hcentre : ∀ v, 1 ≤ v → (v, v) ∈ S.D := by
    intro v hv
    by_contra hn
    obtain ⟨u, hu, hlt⟩ := hc v hv hn (S.Om2 1 v / (-S.nu 1 v) * S.r 1 v)
    exact absurd (length_le hn hu) (not_le.2 hlt)
  refine Subset.antisymm S.D_sub (fun p hp => ?_)
  exact S.D_past p.2 p.2 p.1 p.2 (hcentre p.2 (hp.1.trans hp.2)) hp.1 hp.2 hp.2 le_rfl

/-- if the ray through `(u,v)` ends on the centre, then `λ(u,v) > 0` (Luk-Oh, Lemma 4.2): `∂_u(rλ) = -Ω²/4` -/
lemma lam_pos_of_centre {u v : ℝ} (hv : (v, v) ∈ S.D) (h : (u, v) ∈ S.D) : 0 < S.lam u v := by
  rcases (S.D_sub h).2.eq_or_lt with h' | h'
  · have h'' : u = v := h'
    subst h''
    have h1 := centre_prod h; have h2 := S.Om2_pos u u h; have h3 := nu_neg h
    by_contra hcon
    have := mul_nonneg_of_nonpos_of_nonpos (not_lt.1 hcon) h3.le
    linarith
  · have h' : u < v := h'
    have hu : 1 ≤ u := (S.D_sub h).1
    have hm : ∀ y ∈ Icc 1 v, (y, v) ∈ S.D := fun y hy => S.D_past v v y v hv hy.1 hy.2 hy.2 le_rfl
    have hsub : Icc u v ⊆ Icc 1 v := Icc_subset_Icc_left hu
    obtain ⟨x, hx, he⟩ := exists_hasDerivAt_eq_slope (fun x => S.r x v * S.lam x v)
      (fun x => S.nu x v * S.lam x v + S.r x v * S.lam_u x v) h'
      (((ray S.r_C1.cont hv).mul (ray S.lam_C1.cont hv)).mono hsub)
      (fun x hx => (S.r_C1.deriv_u x v (hm x (hsub ⟨hx.1.le, hx.2.le⟩)) (hu.trans_lt hx.1) hx.2).mul
        (S.lam_C1.deriv_u x v (hm x (hsub ⟨hx.1.le, hx.2.le⟩)) (hu.trans_lt hx.1) hx.2))
    have hxD := hm x (hsub ⟨hx.1.le, hx.2.le⟩)
    rw [S.e1_u x v hxD (hu.trans_lt hx.1) hx.2, S.r_centre v hv, zero_mul, zero_sub,
      eq_div_iff (sub_pos.2 h').ne'] at he
    have h1 := S.Om2_pos x v hxD
    have h2 := S.r_pos u v h h'
    have h3 : 0 < S.r u v * S.lam u v := by
      have : (S.nu x v * S.lam x v + (-S.nu x v * S.lam x v - 1 / 4 * S.Om2 x v)) * (v - u) < 0 :=
        mul_neg_of_neg_of_pos (by linarith) (sub_pos.2 h')
      linarith
    exact (pos_iff_pos_of_mul_pos h3).1 h2

/-- the Hawking mass `m = (r/2)(1 + 4 Ω⁻² ∂_u r ∂_v r)` (l. 451) -/
def mass (S : DevOm) (u v : ℝ) : ℝ := S.r u v / 2 * (1 + 4 * S.lam u v * S.nu u v / S.Om2 u v)

lemma f_eq {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) :
    1 - 2 * S.mass u v / S.r u v = -4 * S.lam u v * S.nu u v / S.Om2 u v := by
  have h1 := (S.r_pos u v h huv).ne'; have h2 := (S.Om2_pos u v h).ne'
  unfold mass; field_simp; ring

/-- A complete development is a `C1Solution`. -/
def toC1 (S : DevOm) (hc : S.IngoingComplete) : C1Solution :=
  have hD := D_eq hc
  have hm : ∀ {u v : ℝ}, 1 ≤ u → u ≤ v → (u, v) ∈ S.D := fun hu huv => by rw [hD]; exact ⟨hu, huv⟩
  have hC : ∀ {F Fu Fv : ℝ → ℝ → ℝ}, C1On S.D F Fu Fv → C1 F Fu Fv := fun h =>
    ⟨hD ▸ h.cont, hD ▸ h.cont_u, hD ▸ h.cont_v, fun u v hu huv => h.deriv_u u v (hm hu.le huv.le) hu huv,
      fun u v hu huv => h.deriv_v u v (hm hu huv.le) huv⟩
  have hl : ∀ {u v : ℝ}, 1 ≤ u → u ≤ v → 0 < S.lam u v := fun hu huv =>
    lam_pos_of_centre (hm (hu.trans huv) le_rfl) (hm hu huv)
  have heq : ∀ {u v : ℝ}, 1 ≤ u → u < v →
      (2 * S.mass u v / S.r u v) / ((1 - 2 * S.mass u v / S.r u v) * S.r u v) * S.lam u v * S.nu u v =
        (-S.nu u v * S.lam u v - 1 / 4 * S.Om2 u v) / S.r u v := fun {u v} hu huv => by
    have h0 := hm hu huv.le
    have h1 := (S.r_pos u v h0 huv).ne'; have h2 := (S.Om2_pos u v h0).ne'
    have h3 := (hl hu huv.le).ne'; have h4 := (nu_neg h0).ne
    have h5 : 2 * S.mass u v / S.r u v = 1 - -4 * S.lam u v * S.nu u v / S.Om2 u v := by
      have := f_eq h0 huv; linarith
    rw [f_eq h0 huv, h5]
    field_simp
    ring
  { φ := S.φ, r := S.r, m := S.mass, lam := S.lam, nu := S.nu, P := S.P, W := S.W
    lam_u := S.lam_u, lam_v := S.lam_v, nu_u := S.nu_u, nu_v := S.nu_v
    P_u := S.P_u, P_v := S.P_v, W_u := S.W_u, W_v := S.W_v, φ_u := S.φ_u, φ_v := S.φ_v
    r_C1 := hC S.r_C1
    lam_C1 := hC S.lam_C1
    nu_C1 := hC S.nu_C1
    rφ_C1 := hC S.rφ_C1
    P_C1 := hC S.P_C1
    W_C1 := hC S.W_C1
    m_cont := by
      rw [← hD]
      exact (S.r_C1.cont.div_const 2).mul (continuousOn_const.add
        (((continuousOn_const.mul S.lam_C1.cont).mul S.nu_C1.cont).div S.Om2_cont (fun p hp => (S.Om2_pos p.1 p.2 hp).ne')))
    hφ_u := fun u v hu huv => S.hφ_u u v (hm hu.le huv.le) hu huv
    hφ_v := fun u v hu huv => S.hφ_v u v (hm hu huv.le) huv
    r_centre := fun u hu => S.r_centre u (hm hu le_rfl)
    m_centre := fun u hu => by unfold mass; rw [S.r_centre u (hm hu le_rfl)]; ring
    lam_pos := fun u v hu huv => hl hu huv
    nu_neg := fun u v hu huv => nu_neg (hm hu huv)
    mu_lt := fun u v hu huv => by
      have h1 := f_eq (hm hu huv.le) huv
      have h2 : 0 < -4 * S.lam u v * S.nu u v / S.Om2 u v := by
        have a1 := hl hu huv.le; have a2 := nu_neg (hm hu huv.le)
        refine div_pos ?_ (S.Om2_pos u v (hm hu huv.le))
        nlinarith [mul_pos a1 (neg_pos.2 a2)]
      linarith
    eq_lam := fun u v hu huv => by
      rw [heq hu.le huv, eq_div_iff (S.r_pos u v (hm hu.le huv.le) huv).ne', mul_comm]
      exact S.e1_u u v (hm hu.le huv.le) hu huv
    eq_nu := fun u v hu huv => by
      rw [heq hu huv, eq_div_iff (S.r_pos u v (hm hu huv.le) huv).ne', mul_comm]
      exact S.e1_v u v (hm hu huv.le) huv
    eq_m_u := fun u v hu huv => by
      have h0 := hm hu.le huv.le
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
    eq_m_v := fun u v hu huv => by
      have h0 := hm hu huv.le
      have h1 := (S.r_pos u v h0 huv).ne'; have h2 := (S.Om2_pos u v h0).ne'
      have h4 := (hl hu huv.le).ne'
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
    eq_φ := fun u v hu huv => by
      rw [S.e3 u v (hm hu.le huv.le) hu huv, heq hu.le huv]
      congr 1
      rw [eq_div_iff (S.r_pos u v (hm hu.le huv.le) huv).ne', mul_comm]
      exact S.e1_u u v (hm hu.le huv.le) hu huv }

/-- Theorem A (a) for every development in the variables `(φ, r, Ω²)` whose ingoing radial null
geodesics are complete, without assumptions on trapped spheres. -/
theorem complete_scatters (S : DevOm) (hc : S.IngoingComplete) (hn : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + S.r 1 v) ^ ω * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ (ω + 1) * |S.P_v 1 v| ≤ I) :
    S.D = Q ∧ (∀ u v, 1 ≤ u → u ≤ v → 0 < S.lam u v ∧ S.nu u v < 0) ∧
      ¬ BlowUpLit S.φ S.r ∧ BVScatLit S.φ S.r S.mass ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ -4 * S.lam u v * S.nu u v / S.Om2 u v := by
  obtain ⟨h1, h2, h3⟩ := no_blow_up_at_infinity (S.toC1 hc) hn hω hA
  refine ⟨D_eq hc, fun u v hu huv => ⟨(S.toC1 hc).lam_pos u v hu huv, (S.toC1 hc).nu_neg u v hu huv⟩,
    fun hb => h1 ((blowsUp_iff (S.toC1 hc)).2 hb), (bvScat_iff (S.toC1 hc)).1 h2, fun u v hu huv => ?_⟩
  have hD : (u, v) ∈ S.D := by rw [D_eq hc]; exact ⟨hu, huv.le⟩
  rw [← f_eq hD huv]
  exact h3 u v hu huv

end DevOm
end ScalarCollapse
