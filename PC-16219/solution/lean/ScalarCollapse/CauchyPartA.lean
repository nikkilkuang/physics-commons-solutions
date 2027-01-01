import ScalarCollapse.CauchyAux
import ScalarCollapse.CauchyPart
import ScalarCollapse.CauchyPartData
import ScalarCollapse.CriticalAux
import ScalarCollapse.IterateU
import ScalarCollapse.Main

/-!
# Complete members of a family of Cauchy data

What has been proved about complete solutions, for the part `{u ≥ 0}` of a development with
`D = E` and `∂_v r > 0`, in the coordinates of the development (that is, not normalised on the cone
`{u = 0}`), with constants that depend only on bounds of the data induced on this cone.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace CauchyPartA

/-! ### The part `{u ≥ 0}` in the normalised coordinates -/

section coords

variable {S : CauchyDev} {T : C1Solution} {X : Sol} {h : ℝ → ℝ} {u v : ℝ}

/-- The part `{u ≥ 0}` lies in the domain. -/
lemma mem (hD : S.D = E) (hu : 0 ≤ u) (huv : u ≤ v) : ((u, v) : ℝ × ℝ) ∈ S.D := by
  rw [hD]
  exact ⟨add_nonneg hu (hu.trans huv), huv⟩

lemma one_le_h (hT : S.IsPart T h) (hu : 0 ≤ u) : 1 ≤ h u := by
  have h1 : h u ∈ h '' Ici 0 := mem_image_of_mem h hu
  rw [hT.surj] at h1
  exact h1

lemma h_lt (hT : S.IsPart T h) (hu : 0 ≤ u) (huv : u < v) : h u < h v :=
  hT.mono hu (hu.trans huv.le) huv

/-- The chain rule along the cone `C_u`, `u ≥ 0`: if `F ∘ h = G` for `y > u`, then
`F'(h v) · 2 ∂_v r(0,v) = G'(v)`. -/
lemma deriv_eq (hD : S.D = E) (hT : S.IsPart T h) {F G : ℝ → ℝ} {F' G' : ℝ} (hu : 0 ≤ u)
    (huv : u < v) (hF : HasDerivAt F F' (h v)) (hG : HasDerivAt G G' v)
    (he : ∀ y, u < y → F (h y) = G y) : F' * (2 * S.lam 0 v) = G' := by
  have h1 : HasDerivAt (fun y => F (h y)) (F' * (2 * S.lam 0 v)) v :=
    HasDerivAt.comp v hF (CauchyPartData.hasDerivAt_h hD hT (hu.trans_lt huv))
  have h2 : HasDerivAt (fun y => F (h y)) G' v := by
    refine hG.congr_of_eventuallyEq ?_
    filter_upwards [Ioi_mem_nhds huv] with y hy
    exact he y hy
  exact h1.unique h2

/-- `∂_v r` in the two coordinate systems. -/
lemma lam_eq (hD : S.D = E) (hT : S.IsPart T h) (hu : 0 ≤ u) (huv : u < v) :
    T.lam (h u) (h v) * (2 * S.lam 0 v) = S.lam u v :=
  deriv_eq hD hT hu huv (T.r_C1.deriv_v (h u) (h v) (one_le_h hT hu) (h_lt hT hu huv))
    (S.r_C1.deriv_v u v (mem hD hu huv.le) (by linarith) huv) (fun y hy => hT.r_eq u y hu hy.le)

/-- `∂_v (rφ)` in the two coordinate systems. -/
lemma P_eq (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) (hT : S.IsPart T h)
    (hu : 0 ≤ u) (huv : u < v) :
    T.P (h u) (h v) * (2 * S.lam 0 v) = S.lam u v * S.al u v := by
  have hm := mem hD hu huv.le
  have h0 : 0 < u + v := by linarith
  have h1 := deriv_eq hD hT hu huv
    (T.rφ_C1.deriv_v (h u) (h v) (one_le_h hT hu) (h_lt hT hu huv))
    ((S.r_C1.deriv_v u v hm h0 huv).mul (S.φ_C1.deriv_v u v hm h0 huv))
    (fun y hy => by simp only [Pi.mul_apply, hT.r_eq u y hu hy.le, hT.φ_eq u y hu hy.le])
  have h2 : S.lam u v ≠ 0 := (hl u v (hD ▸ hm)).ne'
  rw [h1]
  unfold CauchyDev.al
  field_simp

/-- `α` in the two coordinate systems. -/
lemma al_eq (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) (hT : S.IsPart T h)
    (hXl : X.lam = T.lam) (hXP : ∀ u v, 1 ≤ u → u < v → X.lam u v * X.al u v = T.P u v)
    (hu : 0 ≤ u) (huv : u < v) : X.al (h u) (h v) = S.al u v := by
  have h1 := lam_eq hD hT hu huv
  have h2 := P_eq hD hl hT hu huv
  have h3 := hXP (h u) (h v) (one_le_h hT hu) (h_lt hT hu huv)
  have h4 : S.lam u v ≠ 0 := (hl u v (hD ▸ mem hD hu huv.le)).ne'
  rw [hXl] at h3
  have h5 : S.lam u v * X.al (h u) (h v) = S.lam u v * S.al u v := by
    rw [← h2, ← h3]
    linear_combination (-X.al (h u) (h v)) * h1
  exact mul_left_cancel₀ h4 h5

/-- `∂_r α` in the two coordinate systems. -/
lemma da_eq (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) (hT : S.IsPart T h)
    (hXl : X.lam = T.lam) (hXP : ∀ u v, 1 ≤ u → u < v → X.lam u v * X.al u v = T.P u v)
    (hu : 0 ≤ u) (huv : u < v) : X.da (h u) (h v) = S.da u v := by
  have hm := mem hD hu huv.le
  have h1 := lam_eq hD hT hu huv
  have h2 : S.lam u v ≠ 0 := (hl u v (hD ▸ hm)).ne'
  have h3 := deriv_eq hD hT hu huv (X.al_v (one_le_h hT hu) (h_lt hT hu huv))
    (S.hasDerivAt_al_v hm (by linarith) huv h2) (fun y hy => al_eq hD hl hT hXl hXP hu hy)
  rw [hXl] at h3
  unfold CauchyDev.da
  rw [eq_div_iff h2, ← h3, ← h1]
  ring

/-- `X` is the part `{u ≥ 0}` of `S` in the internal form and in the coordinates `h u`, `h v`. -/
structure Rel (S : CauchyDev) (X : Sol) (h : ℝ → ℝ) : Prop where
  zero : h 0 = 1
  h_eq : ∀ v, 0 ≤ v → h v = 1 + 2 * S.r 0 v
  mono : StrictMonoOn h (Ici 0)
  one_le : ∀ v, 0 ≤ v → 1 ≤ h v
  surj : ∀ x, 1 ≤ x → ∃ v, 0 ≤ v ∧ h v = x
  lam_one : ∀ x, 1 ≤ x → X.lam 1 x = 1 / 2
  r_eq : ∀ u v, 0 ≤ u → u ≤ v → X.r (h u) (h v) = S.r u v
  m_eq : ∀ u v, 0 ≤ u → u ≤ v → X.m (h u) (h v) = S.m u v
  al_eq : ∀ u v, 0 ≤ u → u < v → X.al (h u) (h v) = S.al u v
  da_eq : ∀ u v, 0 ≤ u → u < v → X.da (h u) (h v) = S.da u v

lemma exists_rel (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    (hr : Tendsto (fun v => S.r 0 v) atTop atTop) : ∃ (X : Sol) (h : ℝ → ℝ), Rel S X h := by
  obtain ⟨T, h, hT⟩ := S.exists_part hD hl hr
  obtain ⟨X, hXr, hXm, -, hXl, -, hXP, -⟩ := T.exists_sol
  refine ⟨X, h, ?_⟩
  exact {
    zero := CauchyPartData.h_zero hD hT
    h_eq := hT.h_eq
    mono := hT.mono
    one_le := fun v hv => one_le_h hT hv
    surj := fun x hx => by
      have h1 : x ∈ h '' Ici 0 := by rw [hT.surj]; exact hx
      obtain ⟨v, hv, hvx⟩ := h1
      exact ⟨v, hv, hvx⟩
    lam_one := fun x hx => by rw [hXl]; exact (hT.data hD hl).1 x hx
    r_eq := fun u v hu huv => by rw [hXr]; exact hT.r_eq u v hu huv
    m_eq := fun u v hu huv => by rw [hXm]; exact hT.m_eq u v hu huv
    al_eq := fun u v hu huv => al_eq hD hl hT hXl hXP hu huv
    da_eq := fun u v hu huv => da_eq hD hl hT hXl hXP hu huv }

namespace Rel

variable {M p R1 x : ℝ}

lemma lt (H : Rel S X h) (hu : 0 ≤ u) (huv : u < v) : h u < h v :=
  H.mono hu (hu.trans huv.le) huv

lemma Z_eq (H : Rel S X h) (hu : 0 ≤ u) (huv : u < v) :
    X.Z (h u) (h v) = S.r u v * |S.da u v| := by
  unfold Sol.Z
  rw [H.r_eq u v hu huv.le, H.da_eq u v hu huv]

/-- A label `x > 1` belongs to a point off the centre. -/
lemma exists_pos (H : Rel S X h) (hx : 1 < x) : ∃ v, 0 < v ∧ h v = x := by
  obtain ⟨v, hv, hvx⟩ := H.surj x hx.le
  rcases hv.eq_or_lt with h1 | h1
  · rw [← h1, H.zero] at hvx
    exact absurd hvx hx.ne
  · exact ⟨v, h1, hvx⟩

lemma r_one (H : Rel S X h) (hx : 1 ≤ x) : X.r 1 x = (x - 1) / 2 := by
  obtain ⟨v, hv, rfl⟩ := H.surj x hx
  have h1 := H.r_eq 0 v le_rfl hv
  rw [H.zero] at h1
  rw [h1, H.h_eq v hv]
  ring

lemma massBdd (H : Rel S X h) (hM : ∀ v, 0 ≤ v → S.m 0 v ≤ M) : X.MassBdd M := by
  intro u v hu huv
  obtain ⟨w, hw, rfl⟩ := H.surj v (hu.trans huv)
  have h1 := H.m_eq 0 w le_rfl hw
  rw [H.zero] at h1
  exact (X.m_anti_u le_rfl hu huv).trans (by rw [h1]; exact hM w hw)

/-- The bound of `Z` on the initial cone; at the centre it is trivial. -/
lemma data (H : Rel S X h)
    (hdata : ∀ v, 0 < v → R1 ≤ S.r 0 v → S.r 0 v * |S.da 0 v| ≤ S.r 0 v ^ (-p)) (hx : 1 ≤ x)
    (hRx : R1 ≤ X.r 1 x) : X.Z 1 x ≤ X.r 1 x ^ (-p) := by
  rcases hx.eq_or_lt with h1 | h1
  · subst h1
    have h2 : X.r 1 1 = 0 := X.r_diag 1 le_rfl
    unfold Sol.Z
    rw [h2, zero_mul]
    exact Real.rpow_nonneg le_rfl _
  · obtain ⟨v, hv, rfl⟩ := H.exists_pos h1
    have h3 := H.Z_eq le_rfl hv
    have h4 := H.r_eq 0 v le_rfl hv.le
    rw [H.zero] at h3 h4
    rw [h4] at hRx
    rw [h3, h4]
    exact hdata v hv hRx

lemma tendsto_h (H : Rel S X h) (hr : Tendsto (fun v => S.r 0 v) atTop atTop) :
    Tendsto h atTop atTop := by
  have h1 : Tendsto (fun v => 1 + 2 * S.r 0 v) atTop atTop :=
    tendsto_atTop_add_const_left atTop 1 (hr.const_mul_atTop (by norm_num))
  refine h1.congr' ?_
  filter_upwards [eventually_ge_atTop (0 : ℝ)] with v hv
  exact (H.h_eq v hv).symm

end Rel

end coords

/-! ### Affine length of the outgoing null geodesics -/

section affine

variable {S : CauchyDev} {u v w : ℝ}

/-- `r` is larger before the cone `{u = 0}` than on it, if `∂_u r < 0` at the point of `Σ` on the
ingoing ray. -/
lemma r_zero_le (hD : S.D = E) (hu : u ≤ 0) (huv : 0 ≤ u + v) (hn : S.nu (-v) v < 0) :
    S.r 0 v ≤ S.r u v := by
  have hm : ((0, v) : ℝ × ℝ) ∈ S.D := mem hD le_rfl (by linarith)
  have hmem : ∀ x ∈ Ioo u 0, ((x, v) : ℝ × ℝ) ∈ S.D := fun x hx =>
    S.mem_u hm huv ⟨hx.1.le, hx.2.le⟩
  exact le_of_deriv_nonpos (F := fun x => S.r x v) (F' := fun x => S.nu x v) hu
    (S.cont_line_u S.r_C1.cont hm huv)
    (fun x hx => S.r_C1.deriv_u x v (hmem x hx) (by linarith [hx.1]) (by linarith [hx.1, hx.2]))
    (fun x hx => (S.nu_neg_of_init (hmem x hx) hn).le)

/-- `r → ∞` on all cones. -/
lemma tendsto_r (hD : S.D = E) (hn : ∃ a, ∀ s, a ≤ s → S.nu (-s) s < 0)
    (hr : ∀ u, 0 ≤ u → Tendsto (fun v => S.r u v) atTop atTop) (u : ℝ) :
    Tendsto (fun v => S.r u v) atTop atTop := by
  rcases le_total 0 u with hu | hu
  · exact hr u hu
  · obtain ⟨a, ha⟩ := hn
    refine tendsto_atTop_mono' atTop ?_ (hr 0 le_rfl)
    filter_upwards [eventually_ge_atTop a, eventually_ge_atTop (-u)] with v h1 h2
    exact r_zero_le hD hu (by linarith) (ha v h1)

/-- By Raychaudhuri's equation `∂_v r ≤ k Ω²` on the cone after the point `(u, v)`, where `k` is the
value of `Ω⁻² ∂_v r` there. So the increase of `r` is at most `k` times the affine length. -/
lemma r_sub_le (hw : (u, w) ∈ S.D) (h0 : 0 ≤ u + v) (huv : u ≤ v) (hvw : v ≤ w) :
    S.r u w - S.r u v ≤ S.lam u v / S.Om u v * ∫ y in v..w, S.Om u y := by
  have hmem : ∀ y ∈ Icc v w, (u, y) ∈ S.D := fun y hy => S.mem_v hw h0 huv hy
  have cr : ContinuousOn (fun y => S.r u y) (Icc v w) := S.cont_line_v S.r_C1.cont hw h0 huv
  have cl : ContinuousOn (fun y => S.lam u y) (Icc v w) := S.cont_line_v S.lam_C1.cont hw h0 huv
  have cO : ContinuousOn (fun y => S.Om u y) (Icc v w) := S.cont_line_v S.Om_C1.cont hw h0 huv
  have hle : ∀ y ∈ Icc v w, S.lam u y ≤ S.lam u v / S.Om u v * S.Om u y := by
    intro y hy
    have hsub : ∀ x ∈ Icc v y, (u, x) ∈ S.D := fun x hx => hmem x ⟨hx.1, hx.2.trans hy.2⟩
    have h1 := le_of_deriv_nonpos (F := fun x => S.lam u x / S.Om u x)
      (F' := fun x => -(S.r u x * S.φv u x ^ 2 / S.Om u x)) hy.1
      ((cl.mono (Icc_subset_Icc_right hy.2)).div (cO.mono (Icc_subset_Icc_right hy.2))
        (fun x hx => (S.Om_pos u x (hsub x hx)).ne'))
      (fun x hx => S.lamOm_v (hsub x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1])
        (huv.trans_lt hx.1))
      (fun x hx => by
        have e1 := S.r_pos u x (hsub x ⟨hx.1.le, hx.2.le⟩) (huv.trans_lt hx.1)
        have e2 := S.Om_pos u x (hsub x ⟨hx.1.le, hx.2.le⟩)
        have : 0 ≤ S.r u x * S.φv u x ^ 2 / S.Om u x := by positivity
        linarith)
    exact (div_le_iff₀ (S.Om_pos u y (hmem y hy))).1 h1
  have hint : ∫ y in v..w, S.lam u y = S.r u w - S.r u v :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hvw cr
      (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1])
        (huv.trans_lt hy.1))
      (cl.intervalIntegrable_of_Icc hvw)
  have hmono : ∫ y in v..w, S.lam u y ≤ ∫ y in v..w, S.lam u v / S.Om u v * S.Om u y :=
    intervalIntegral.integral_mono_on hvw (cl.intervalIntegrable_of_Icc hvw)
      ((continuousOn_const.mul cO).intervalIntegrable_of_Icc hvw) hle
  rwa [intervalIntegral.integral_const_mul, hint] at hmono

end affine

end CauchyPartA

namespace CauchyDev

/-- `ρ0` is chosen before the solution. The sphere `(us, vs)` lies on the ingoing ray through the
sphere of radius `ρ0` on the cone `{u = 0}`. -/
theorem complete_facts {M p R1 : ℝ} (hM : 1 ≤ M) (hp : 1 / 2 < p) (hp1 : p ≤ 7 / 8) :
    ∃ ρ0 : ℝ, 0 < ρ0 ∧ ∀ S : CauchyDev, S.D = E → (∀ u v, (u, v) ∈ E → 0 < S.lam u v) →
      Tendsto (fun v => S.r 0 v) atTop atTop → (∀ v, 0 ≤ v → S.m 0 v ≤ M) →
      (∀ v, 0 < v → R1 ≤ S.r 0 v → S.r 0 v * |S.da 0 v| ≤ S.r 0 v ^ (-p)) →
      (∃ C0, ∀ v, 0 < v → |S.al 0 v| ≤ C0) →
      (∀ u v, 0 ≤ u → u < v → gStar ≤ 1 - 2 * S.m u v / S.r u v) ∧
      (∃ us vs, 0 ≤ us ∧ us < vs ∧ S.r 0 vs = ρ0 ∧ 20 * M ≤ S.r us vs ∧
        ∀ v, us < v → S.r us v * |S.da us v| ≤ 1 / 50) ∧
      (∃ u1, 0 ≤ u1 ∧ ∀ v, u1 < v → S.r u1 v * |S.da u1 v| ≤ 1 / 100) ∧
      ∀ u, 0 ≤ u → Tendsto (fun v => S.r u v) atTop atTop := by
  -- the ray `v = v0` in the normalised coordinates, chosen before the solution
  obtain ⟨v0, hv1, hv0⟩ := good_cone_uniform (R1 := R1) gStar_pos gStar_lt_one hM
    (by linarith : 0 < p)
  refine ⟨(v0 - 1) / 2, by linarith, fun S hD hl hr hMS hdata hal => ?_⟩
  obtain ⟨X, h, H⟩ := CauchyPartA.exists_rel S hD hl hr
  have hG : X.Gap gStar := gap X
  have hMX : X.MassBdd M := H.massBdd hMS
  have hr1 : ∀ x, 1 ≤ x → X.r 1 x = (x - 1) / 2 := fun x hx => H.r_one hx
  have hR : X.RInf := X.rInf_of_gap gStar_pos hG hMX (tendsto_r_one hr1)
  have hdX : ∀ x, 1 ≤ x → R1 ≤ X.r 1 x → X.Z 1 x ≤ X.r 1 x ^ (-p) := fun x hx => H.data hdata hx
  refine ⟨fun u v hu huv => ?_, ?_, ?_, fun u hu => ?_⟩
  · have h1 := hG (h u) (h v) (H.one_le u hu) (H.lt hu huv)
    unfold Sol.f fOf at h1
    rwa [H.r_eq u v hu huv.le, H.m_eq u v hu huv.le] at h1
  · obtain ⟨x, hx1, hx2, hx3, hx4⟩ := hv0 X hG hMX hR hr1 hdX
    obtain ⟨us, hus, hux⟩ := H.surj x hx1
    obtain ⟨vs, hvs, hvx⟩ := H.surj v0 hv1.le
    rw [← hux, ← hvx] at hx2 hx3
    rw [← hux] at hx4
    have hlt : us < vs := (H.mono.lt_iff_lt hus hvs).1 hx2
    refine ⟨us, vs, hus, hlt, ?_, ?_, fun v hv => ?_⟩
    · rw [← hvx, H.h_eq vs hvs]
      ring
    · rw [← H.r_eq us vs hus hlt.le]
      exact hx3
    · rw [← H.Z_eq hus hv]
      exact hx4 (h v) (H.lt hus hv)
  · obtain ⟨C0, hC0⟩ := hal
    obtain ⟨x, hx1, hx2⟩ := X.exists_tiny hp hp1 hMX hr1 H.lam_one ⟨R1, hdX⟩
      ⟨C0, fun x hx => by
        obtain ⟨v, hv, rfl⟩ := H.exists_pos hx
        have h1 := H.al_eq 0 v le_rfl hv
        rw [H.zero] at h1
        rw [h1]
        exact hC0 v hv⟩ (by norm_num : (0 : ℝ) < 1 / 100)
    obtain ⟨u1, hu1, rfl⟩ := H.surj x hx1
    refine ⟨u1, hu1, fun v hv => ?_⟩
    rw [← H.Z_eq hu1 hv]
    exact hx2 (h v) (H.lt hu1 hv)
  · refine ((hR (h u) (H.one_le u hu)).comp (H.tendsto_h hr)).congr' ?_
    filter_upwards [eventually_ge_atTop u] with v hv
    exact H.r_eq u v hu hv

/-- A development with `D = E`, `∂_v r > 0`, `∂_u r < 0` far out on `Σ`, and `r → ∞` on the cones
`{u = const ≥ 0}` is complete. -/
theorem complete_of_full (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    (hn : ∃ a, ∀ s, a ≤ s → S.nu (-s) s < 0)
    (hr : ∀ u, 0 ≤ u → Tendsto (fun v => S.r u v) atTop atTop) : S.Complete := by
  refine ⟨fun u v0 h C => ?_, fun v hv hvD => absurd (CauchyPartA.mem hD hv le_rfl) hvD⟩
  have h0 : 0 ≤ u + v0 := (S.D_sub h).1
  have huv : u ≤ v0 := (S.D_sub h).2
  have hk : 0 < S.lam u v0 / S.Om u v0 := div_pos (hl u v0 (S.D_sub h)) (S.Om_pos u v0 h)
  obtain ⟨w, hw1, hw2⟩ := (((CauchyPartA.tendsto_r hD hn hr u).eventually_gt_atTop
    (S.lam u v0 / S.Om u v0 * C + S.r u v0)).and (eventually_ge_atTop v0)).exists
  have hw : ((u, w) : ℝ × ℝ) ∈ S.D := by
    rw [hD]
    exact ⟨by show 0 ≤ u + w; linarith, huv.trans hw2⟩
  refine ⟨w, hw2, hw, ?_⟩
  have h1 := CauchyPartA.r_sub_le hw h0 huv hw2
  exact lt_of_mul_lt_mul_left (by linarith) hk.le

end CauchyDev

end ScalarCollapse
