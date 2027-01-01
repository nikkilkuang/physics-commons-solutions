import ScalarCollapse.Main

/-!
# Completeness implies hypothesis (i)

`Development` is a `C¹` solution on a domain `D ⊆ Q` that contains the initial cone and, with a
point, all points of `Q` in its past. The signs `∂_v r > 0`, `∂_u r < 0` and `2m/r < 1` are assumed
on all of `D`: there are no trapped or marginally trapped spheres in `D`. (`General.lean` contains
a version without these assumptions.) With the metric `-Ω² du dv + r² dS²`,
`Ω² = -4 λ ν / (1-μ)`, the function `∫ Ω² du` is an affine parameter on the ingoing radial null
geodesics `{v = const}`. If every such geodesic that does not end on the centre has infinite affine
length to the future, then `D = Q`: the solution exists on all of `Q`. This is the part of hypothesis
(i) (Luk–Oh, Definition 2.4 (1)) that the theorems need. The other part, completeness of the outgoing
radial null geodesics, is not assumed (that `r → ∞` on every cone is derived in `Main.lean`).
That future causal geodesic completeness of the spacetime implies this condition on the ingoing
radial null geodesics (`IngoingComplete`) is not proved in Lean; it is an argument on paper, see
the paragraph "Completeness implies (i)" of `solution.md`. The result is a part of one direction of
Remark 2.6 of Luk–Oh. The fields `D_open` and `D_init` are not used in the proofs of this file.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

/-- `C1` on a domain `D`. -/
structure C1On (D : Set (ℝ × ℝ)) (F Fu Fv : ℝ → ℝ → ℝ) : Prop where
  cont : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) D
  cont_u : ContinuousOn (fun p : ℝ × ℝ => Fu p.1 p.2) D
  cont_v : ContinuousOn (fun p : ℝ × ℝ => Fv p.1 p.2) D
  deriv_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => F x v) (Fu u v) u
  deriv_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => F u y) (Fv u v) v

/-- A `C¹` solution on a domain `D ⊆ Q` (relatively open, containing the initial cone, and
containing the past in `Q` of each of its points). For `D = Q` this is `C1Solution`. -/
structure Development where
  D : Set (ℝ × ℝ)
  D_sub : D ⊆ Q
  D_init : ∀ v, 1 ≤ v → (1, v) ∈ D
  D_past : ∀ u v u' v', (u, v) ∈ D → 1 ≤ u' → u' ≤ u → u' ≤ v' → v' ≤ v → (u', v') ∈ D
  D_open : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D
  φ : ℝ → ℝ → ℝ
  r : ℝ → ℝ → ℝ
  m : ℝ → ℝ → ℝ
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
  r_C1 : C1On D r nu lam
  lam_C1 : C1On D lam lam_u lam_v
  nu_C1 : C1On D nu nu_u nu_v
  rφ_C1 : C1On D (fun u v => r u v * φ u v) W P
  P_C1 : C1On D P P_u P_v
  W_C1 : C1On D W W_u W_v
  m_cont : ContinuousOn (fun p : ℝ × ℝ => m p.1 p.2) D
  hφ_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => φ x v) (φ_u u v) u
  hφ_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => φ u y) (φ_v u v) v
  r_centre : ∀ u, (u, u) ∈ D → r u u = 0
  m_centre : ∀ u, (u, u) ∈ D → m u u = 0
  lam_pos : ∀ u v, (u, v) ∈ D → 0 < lam u v
  nu_neg : ∀ u v, (u, v) ∈ D → nu u v < 0
  mu_lt : ∀ u v, (u, v) ∈ D → u < v → 2 * m u v / r u v < 1
  eq_lam : ∀ u v, (u, v) ∈ D → 1 < u → u < v → lam_u u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v
  eq_nu : ∀ u v, (u, v) ∈ D → u < v → nu_v u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v
  eq_m_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => m x v)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * φ_u u v ^ 2 / (2 * nu u v)) u
  eq_m_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => m u y)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * φ_v u v ^ 2 / (2 * lam u v)) v
  eq_φ : ∀ u v, (u, v) ∈ D → 1 < u → u < v → P_u u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v * φ u v

namespace Development

variable (S : Development)

/-- `Ω² = -4 λ ν / (1-μ)`; the metric is `-Ω² du dv + r² dS²`. -/
def Omega2 (u v : ℝ) : ℝ := 4 * S.lam u v * (-S.nu u v) / (1 - 2 * S.m u v / S.r u v)

/-- Every ingoing radial null geodesic `{v = const}` that does not reach the centre in `D` has
infinite affine length to the future. -/
def IngoingComplete : Prop :=
  ∀ v, 1 ≤ v → (v, v) ∉ S.D → ∀ C : ℝ, ∃ u, (u, v) ∈ S.D ∧ C < ∫ x in (1 : ℝ)..u, S.Omega2 x v

variable {S}

lemma lt_of_mem {u v : ℝ} (hv : (v, v) ∉ S.D) (h : (u, v) ∈ S.D) : u < v := by
  rcases (S.D_sub h).2.eq_or_lt with h' | h'
  · have h'' : u = v := h'
    rw [h''] at h
    exact absurd h hv
  · exact h'

lemma contOn_ray {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u v : ℝ}
    (h : (u, v) ∈ S.D) : ContinuousOn (fun x => F x v) (Icc 1 u) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn
    (fun _ hx => S.D_past u v _ v h hx.1 hx.2 (hx.2.trans (S.D_sub h).2) le_rfl)

/-- `r` is positive off the centre. -/
lemma r_pos {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) : 0 < S.r u v := by
  have hu : 1 ≤ u := (S.D_sub h).1
  have hmem : ∀ y ∈ Icc u v, (u, y) ∈ S.D := fun y hy => S.D_past u v u y h hu le_rfl hy.1 hy.2
  have hc : ContinuousOn (fun y => S.r u y) (Icc u v) :=
    S.r_C1.cont.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
      (continuous_const.prodMk continuous_id).continuousOn (fun y hy => hmem y hy)
  have := lt_of_deriv_pos (F := fun y => S.r u y) (F' := fun y => S.lam u y) huv hc
    (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) hy.1)
    (fun y hy => S.lam_pos u y (hmem y ⟨hy.1.le, hy.2.le⟩))
  rwa [S.r_centre u (hmem u ⟨le_rfl, huv.le⟩)] at this

/-- `κ = λ/(1-μ)` is nonincreasing along the ingoing rays (Raychaudhuri's equation). -/
lemma kappa_anti {u v : ℝ} (hv : (v, v) ∉ S.D) (h : (u, v) ∈ S.D) :
    ∀ x ∈ Icc 1 u, S.lam x v / (1 - 2 * S.m x v / S.r x v) ≤
      S.lam 1 v / (1 - 2 * S.m 1 v / S.r 1 v) := by
  intro x hx
  have hxD : (x, v) ∈ S.D := S.D_past u v x v h hx.1 hx.2 (hx.2.trans (S.D_sub h).2) le_rfl
  have hmem : ∀ y ∈ Icc 1 x, (y, v) ∈ S.D := fun y hy =>
    S.D_past x v y v hxD hy.1 hy.2 (hy.2.trans (S.D_sub hxD).2) le_rfl
  have hlt : ∀ y ∈ Icc 1 x, y < v := fun y hy => lt_of_mem hv (hmem y hy)
  have hrne : ∀ y ∈ Icc 1 x, S.r y v ≠ 0 := fun y hy => (r_pos (hmem y hy) (hlt y hy)).ne'
  have hfpos : ∀ y ∈ Icc 1 x, 0 < 1 - 2 * S.m y v / S.r y v := fun y hy => by
    have := S.mu_lt y v (hmem y hy) (hlt y hy)
    linarith
  have hc : ContinuousOn (fun y => S.lam y v / (1 - 2 * S.m y v / S.r y v)) (Icc 1 x) :=
    (contOn_ray S.lam_C1.cont hxD).div
      (continuousOn_const.sub ((continuousOn_const.mul (contOn_ray S.m_cont hxD)).div
        (contOn_ray S.r_C1.cont hxD) hrne)) (fun y hy => (hfpos y hy).ne')
  refine le_of_deriv_nonpos
    (F := fun y => S.lam y v / (1 - 2 * S.m y v / S.r y v))
    (F' := fun y => S.lam y v * S.r y v * S.φ_u y v ^ 2 /
      (S.nu y v * (1 - 2 * S.m y v / S.r y v))) hx.1 hc (fun y hy => ?_) (fun y hy => ?_)
  · have hy' : y ∈ Icc 1 x := ⟨hy.1.le, hy.2.le⟩
    have h1 := S.lam_C1.deriv_u y v (hmem y hy') hy.1 (hlt y hy')
    have h2 := S.eq_m_u y v (hmem y hy') hy.1 (hlt y hy')
    have h3 := S.r_C1.deriv_u y v (hmem y hy') hy.1 (hlt y hy')
    have hr := hrne y hy'
    have hf := (hfpos y hy').ne'
    have hn := (S.nu_neg y v (hmem y hy')).ne
    refine (h1.div (((h2.const_mul 2).div h3 hr).const_sub 1) hf).congr_deriv ?_
    rw [S.eq_lam y v (hmem y hy') hy.1 (hlt y hy')]
    generalize hF : 1 - 2 * S.m y v / S.r y v = F at hf ⊢
    have hm : 2 * S.m y v = (1 - F) * S.r y v := by
      rw [← hF]; field_simp; ring
    rw [hm]
    field_simp
    ring
  · have hy' : y ∈ Icc 1 x := ⟨hy.1.le, hy.2.le⟩
    have h1 := S.lam_pos y v (hmem y hy')
    have h2 := S.nu_neg y v (hmem y hy')
    have h3 := r_pos (hmem y hy') (hlt y hy')
    have h4 := hfpos y hy'
    exact div_nonpos_of_nonneg_of_nonpos (by positivity)
      (mul_nonpos_of_nonpos_of_nonneg h2.le h4.le)

/-- An ingoing radial null geodesic that does not reach the centre has finite affine length. -/
lemma affine_length_le {u v : ℝ} (hv : (v, v) ∉ S.D) (h : (u, v) ∈ S.D) :
    ∫ x in (1 : ℝ)..u, S.Omega2 x v ≤
      4 * (S.lam 1 v / (1 - 2 * S.m 1 v / S.r 1 v)) * S.r 1 v := by
  have hu : 1 ≤ u := (S.D_sub h).1
  have hmem : ∀ y ∈ Icc 1 u, (y, v) ∈ S.D := fun y hy =>
    S.D_past u v y v h hy.1 hy.2 (hy.2.trans (S.D_sub h).2) le_rfl
  have hlt : ∀ y ∈ Icc 1 u, y < v := fun y hy => lt_of_mem hv (hmem y hy)
  have hrne : ∀ y ∈ Icc 1 u, S.r y v ≠ 0 := fun y hy => (r_pos (hmem y hy) (hlt y hy)).ne'
  have hfpos : ∀ y ∈ Icc 1 u, 0 < 1 - 2 * S.m y v / S.r y v := fun y hy => by
    have := S.mu_lt y v (hmem y hy) (hlt y hy)
    linarith
  set K : ℝ := S.lam 1 v / (1 - 2 * S.m 1 v / S.r 1 v) with hK
  have h1mem : (1 : ℝ) ∈ Icc 1 u := ⟨le_rfl, hu⟩
  have hK0 : 0 < K := div_pos (S.lam_pos 1 v (hmem 1 h1mem)) (hfpos 1 h1mem)
  have hcn : ContinuousOn (fun x => S.nu x v) (Icc 1 u) := contOn_ray S.nu_C1.cont h
  have hcO : ContinuousOn (fun x => S.Omega2 x v) (Icc 1 u) :=
    ((continuousOn_const.mul (contOn_ray S.lam_C1.cont h)).mul hcn.neg).div
      (continuousOn_const.sub ((continuousOn_const.mul (contOn_ray S.m_cont h)).div
        (contOn_ray S.r_C1.cont h) hrne)) (fun y hy => (hfpos y hy).ne')
  have hcr : ContinuousOn (fun x => -S.r x v) (Icc 1 u) := (contOn_ray S.r_C1.cont h).neg
  have hint : ∫ x in (1 : ℝ)..u, -S.nu x v = -S.r u v - -S.r 1 v :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hu hcr
      (fun x hx => (S.r_C1.deriv_u x v (hmem x ⟨hx.1.le, hx.2.le⟩) hx.1
        (hlt x ⟨hx.1.le, hx.2.le⟩)).neg)
      (hcn.neg.intervalIntegrable_of_Icc hu)
  have hle : ∫ x in (1 : ℝ)..u, S.Omega2 x v ≤ ∫ x in (1 : ℝ)..u, 4 * K * (-S.nu x v) := by
    refine intervalIntegral.integral_mono_on hu (hcO.intervalIntegrable_of_Icc hu)
      ((continuousOn_const.mul hcn.neg).intervalIntegrable_of_Icc hu) (fun x hx => ?_)
    have h1 := kappa_anti hv h x hx
    have h2 := S.nu_neg x v (hmem x hx)
    have h3 : S.Omega2 x v =
        4 * (S.lam x v / (1 - 2 * S.m x v / S.r x v)) * (-S.nu x v) := by
      unfold Omega2
      ring
    rw [h3]
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left h1 (by norm_num)) (by linarith)
  rw [intervalIntegral.integral_const_mul, hint] at hle
  refine hle.trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  have := r_pos h (hlt u ⟨hu, le_rfl⟩)
  linarith

/-- Completeness of the ingoing radial null geodesics implies that the solution exists on all of
`Q` (hypothesis (i)). -/
theorem domain_eq (hc : S.IngoingComplete) : S.D = Q := by
  have hcentre : ∀ v, 1 ≤ v → (v, v) ∈ S.D := by
    intro v hv
    by_contra hn
    obtain ⟨u, hu, hlt⟩ := hc v hv hn _
    exact absurd (affine_length_le hn hu) (not_le.2 hlt)
  refine Subset.antisymm S.D_sub (fun p hp => ?_)
  exact S.D_past p.2 p.2 p.1 p.2 (hcentre p.2 (hp.1.trans hp.2)) hp.1 hp.2 hp.2 le_rfl

/-- A development on all of `Q` is a `C1Solution`. -/
def toC1Solution (S : Development) (hD : S.D = Q) : C1Solution :=
  have hm : ∀ {u v : ℝ}, 1 ≤ u → u ≤ v → (u, v) ∈ S.D := fun hu huv => by
    rw [hD]; exact ⟨hu, huv⟩
  have hC : ∀ {F Fu Fv : ℝ → ℝ → ℝ}, C1On S.D F Fu Fv → C1 F Fu Fv := fun h =>
    ⟨hD ▸ h.cont, hD ▸ h.cont_u, hD ▸ h.cont_v,
      fun u v hu huv => h.deriv_u u v (hm hu.le huv.le) hu huv,
      fun u v hu huv => h.deriv_v u v (hm hu huv.le) huv⟩
  { φ := S.φ, r := S.r, m := S.m, lam := S.lam, nu := S.nu, P := S.P, W := S.W
    lam_u := S.lam_u, lam_v := S.lam_v, nu_u := S.nu_u, nu_v := S.nu_v
    P_u := S.P_u, P_v := S.P_v, W_u := S.W_u, W_v := S.W_v, φ_u := S.φ_u, φ_v := S.φ_v
    r_C1 := hC S.r_C1
    lam_C1 := hC S.lam_C1
    nu_C1 := hC S.nu_C1
    rφ_C1 := hC S.rφ_C1
    P_C1 := hC S.P_C1
    W_C1 := hC S.W_C1
    m_cont := hD ▸ S.m_cont
    hφ_u := fun u v hu huv => S.hφ_u u v (hm hu.le huv.le) hu huv
    hφ_v := fun u v hu huv => S.hφ_v u v (hm hu huv.le) huv
    r_centre := fun u hu => S.r_centre u (hm hu le_rfl)
    m_centre := fun u hu => S.m_centre u (hm hu le_rfl)
    lam_pos := fun u v hu huv => S.lam_pos u v (hm hu huv)
    nu_neg := fun u v hu huv => S.nu_neg u v (hm hu huv)
    mu_lt := fun u v hu huv => S.mu_lt u v (hm hu huv.le) huv
    eq_lam := fun u v hu huv => S.eq_lam u v (hm hu.le huv.le) hu huv
    eq_nu := fun u v hu huv => S.eq_nu u v (hm hu huv.le) huv
    eq_m_u := fun u v hu huv => S.eq_m_u u v (hm hu.le huv.le) hu huv
    eq_m_v := fun u v hu huv => S.eq_m_v u v (hm hu huv.le) huv
    eq_φ := fun u v hu huv => S.eq_φ u v (hm hu.le huv.le) hu huv }

end Development

/-- Theorem A (a) for a development with `∂_v r > 0` whose ingoing radial null geodesics are
complete: it covers all of `Q`, it does not blow up at infinity, and it scatters globally in BV.
(For a version without the assumption on the sign of `∂_v r` see `DevOm.complete_scatters` in
`General.lean`.) -/
theorem complete_development_scatters (S : Development) (hc : S.IngoingComplete)
    (hn : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + S.r 1 v) ^ ω * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ (ω + 1) * |S.P_v 1 v| ≤ I) :
    ∃ hD : S.D = Q, ¬ (S.toC1Solution hD).BlowsUpAtInfinity ∧
      (S.toC1Solution hD).GloballyBVScattering ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * S.m u v / S.r u v :=
  ⟨S.domain_eq hc, no_blow_up_at_infinity (S.toC1Solution (S.domain_eq hc)) hn hω hA⟩

end ScalarCollapse
