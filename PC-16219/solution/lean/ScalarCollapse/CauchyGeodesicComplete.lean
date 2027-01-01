import ScalarCollapse.CauchyGeoPack
import ScalarCollapse.CauchyGeoConverse
import ScalarCollapse.CauchyFallOff

/-!
# Future causal geodesic completeness of complete developments (Lemma 8 for Cauchy data)

For asymptotically flat Cauchy data of an order `ω > 1/2` a development is future causally
geodesically complete if and only if its radial null geodesics are complete to the future
(`CauchyDev.causallyComplete_iff`). With it the two theorems of `CauchyFallOff.lean` are stated for
future causally geodesically complete solutions, the notion of the problem:
`CauchyDev.alternative_b_excluded` and `CauchyDev.critical_solution_alternative_a`. (The second one
still assumes `Maximal`, `ContDepAt` and a fall-off bound that is uniform in the family.)
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

/-- A continuous positive function on `[0, ∞)` that is bounded from below for large arguments has a
positive lower bound. -/
private lemma exists_lower {F : ℝ → ℝ} {b c : ℝ} (hb : 0 ≤ b) (hc : 0 < c)
    (hF : ContinuousOn F (Icc 0 b)) (hp : ∀ x ∈ Icc 0 b, 0 < F x) (h : ∀ x, b ≤ x → c ≤ F x) :
    ∃ c' > 0, ∀ x, 0 ≤ x → c' ≤ F x := by
  obtain ⟨y, hy, hmin⟩ := isCompact_Icc.exists_isMinOn (nonempty_Icc.2 hb) hF
  refine ⟨min c (F y), lt_min hc (hp y hy), fun x hx => ?_⟩
  rcases le_total b x with h' | h'
  · exact (min_le_left _ _).trans (h x h')
  · exact (min_le_right _ _).trans (hmin ⟨hx, h'⟩)

/-- The far region: `r (∂_uφ)²/(-∂_u r)` is bounded for `u ≤ 0` and large `v`. -/
private lemma far_strip (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {ω : ℝ} (hω : 1 / 2 < ω) (hω1 : ω < 1) (hA : S.AsympFlat ω) :
    ∃ b C : ℝ, 1 ≤ b ∧ 1 ≤ C ∧ (∀ u v, b ≤ v → (u, v) ∈ E → S.nu u v < 0) ∧
      (∀ u v, b ≤ v → (u, v) ∈ E → u ≤ 0 → 1 ≤ C * S.lam u v) ∧
      ∀ u v, b ≤ v → (u, v) ∈ E → u ≤ 0 → S.r u v * S.φu u v ^ 2 ≤ C * (-S.nu u v) := by
  obtain ⟨a, K, T, ⟨e1, e2, e3, e4, e5, e6, e7, e8⟩, hS⟩ := S.exists_far hD hl hω hA
  obtain ⟨b, C, hB⟩ := far_bounds T hS
  have hω0 : 0 < ω := by linarith
  obtain ⟨X, hX, hphi⟩ := far_phi T hω0 hω1 hS hB
  obtain ⟨B, hB0, hst⟩ := FarPhi.be_start T hω0 hω1 hS hB
  have hb1 : 1 ≤ b := T.ha.trans hB.hab
  have hC := hB.hC
  have hE : ∀ u v : ℝ, (u, v) ∈ E → -v ≤ u := fun u v h => by
    have h' : 0 ≤ u + v := h.1
    linarith
  obtain ⟨Z, hZ⟩ : ∃ Z, Z = B + 4 * (2 * C ^ 5) * X + X := ⟨_, rfl⟩
  have hZ0 : 0 ≤ Z := by rw [hZ]; positivity
  have hze : ∀ u v, b ≤ v → -v ≤ u → u ≤ 0 → |T.ze u v| ≤ Z := by
    intro u v hv hu hu0
    have h1 := FarPhi.be_bound T hω0 hω1 hB hst hX
      (fun u' v' k1 _ k3 k4 => hphi u' v' k1 k3 k4) hv le_rfl hu hu0
    have h2 := hphi u v hv hu hu0
    have h3 : (1 - u) ^ (-ω) ≤ 1 :=
      Real.rpow_le_one_of_one_le_of_nonpos (by linarith) (by linarith)
    have h4 : (1 - u) ^ (-ω - 1) ≤ 1 :=
      Real.rpow_le_one_of_one_le_of_nonpos (by linarith) (by linarith)
    have h5 : v ^ (-ω) ≤ 1 := Real.rpow_le_one_of_one_le_of_nonpos (by linarith) (by linarith)
    have h6 : T.ze u v = T.be u v - T.phi u v := by unfold Far.be; ring
    have h7 : B * (1 - u) ^ (-ω) ≤ B := mul_le_of_le_one_right hB0 h3
    have h8 : 4 * (2 * C ^ 5) * X * (1 - u) ^ (-ω - 1) ≤ 4 * (2 * C ^ 5) * X :=
      mul_le_of_le_one_right (by positivity) h4
    have h9 : X * v ^ (-ω) ≤ X := mul_le_of_le_one_right hX h5
    rw [h6, hZ]
    exact (abs_sub _ _).trans (by linarith)
  have hnu : ∀ u v, b ≤ v → (u, v) ∈ E → S.nu u v < 0 := fun u v hv h => by
    rw [← e3]; exact T.nu_neg u v (hB.hab.trans hv) (hE u v h) h.2
  refine ⟨b, max C (Z ^ 2 * C ^ 2), hb1, hC.trans (le_max_left _ _), hnu,
    fun u v hv h hu0 => ?_, fun u v hv h hu0 => ?_⟩
  · have h1 := hB.lam_ge u v hv (hE u v h) hu0
    rw [e2] at h1
    exact h1.trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (hl u v h).le)
  · have hn := hnu u v hv h
    have hr1 := hB.r_ge u v hv (hE u v h) hu0
    have hn1 := hB.nu_le u v hv (hE u v h) hu0
    have hz := hze u v hv (hE u v h) hu0
    rw [e1] at hr1
    rw [e3] at hn1
    rw [e7] at hz
    have hr : 0 < S.r u v := by
      by_contra hn'
      push Not at hn'
      have := mul_nonpos_of_nonneg_of_nonpos (by linarith : 0 ≤ C) hn'
      linarith
    have h1 : S.r u v * S.φu u v ^ 2 = S.ze u v ^ 2 * (-S.nu u v) ^ 2 / S.r u v := by
      unfold ze
      have := hn.ne
      field_simp
    have h2 : S.ze u v ^ 2 ≤ Z ^ 2 := by
      rw [← sq_abs (S.ze u v)]
      exact pow_le_pow_left₀ (abs_nonneg _) hz 2
    have h3 : (1 : ℝ) ≤ C * S.r u v := by linarith
    have hn0 : 0 ≤ -S.nu u v := by linarith
    have hC0 : (0 : ℝ) ≤ C := by linarith
    have h4 : S.r u v * S.φu u v ^ 2 ≤ Z ^ 2 * C ^ 2 * (-S.nu u v) := by
      rw [h1, div_le_iff₀ hr]
      calc S.ze u v ^ 2 * (-S.nu u v) ^ 2 ≤ Z ^ 2 * (-S.nu u v) ^ 2 :=
            mul_le_mul_of_nonneg_right h2 (sq_nonneg _)
        _ = Z ^ 2 * (-S.nu u v) * (-S.nu u v) := by ring
        _ ≤ Z ^ 2 * (-S.nu u v) * C := mul_le_mul_of_nonneg_left hn1 (by positivity)
        _ = Z ^ 2 * (-S.nu u v) * C * 1 := (mul_one _).symm
        _ ≤ Z ^ 2 * (-S.nu u v) * C * (C * S.r u v) :=
            mul_le_mul_of_nonneg_left h3 (by positivity)
        _ = Z ^ 2 * C ^ 2 * (-S.nu u v) * S.r u v := by ring
    exact h4.trans (mul_le_mul_of_nonneg_right (le_max_right _ _) hn0)

/-- The bounds for the energy estimate hold in every complete development of asymptotically flat
data. -/
theorem exists_geoPack (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    ∃ (U b0 K c M : ℝ) (Φ k : ℝ → ℝ), S.GeoPack U b0 K c M Φ k := by
  have h1 : 1 / 2 < min ω (3 / 4) := lt_min hω (by norm_num)
  have h2 : min ω (3 / 4) < 1 := (min_le_right _ _).trans_lt (by norm_num)
  have hA' := hA.mono (min_le_left ω (3 / 4))
  -- the far region
  obtain ⟨bf, Cf, hbf, hCf, hnu, hlf, hstrip⟩ := far_strip S hD hl h1 h2 hA'
  -- the part `{u ≥ 0}` in the normalised coordinates
  obtain ⟨b1, C1, hb1, hC1, hdec⟩ := S.cone_decay hD hl h1 h2 hA'
  have hr := tendsto_r hC1 (fun v hv => (hdec v hv).1)
  have hE : ∀ v : ℝ, 0 ≤ v → ((0, v) : ℝ × ℝ) ∈ E := fun v hv =>
    ⟨by show 0 ≤ 0 + v; linarith, hv⟩
  have hmem : ∀ v : ℝ, 0 ≤ v → ((0, v) : ℝ × ℝ) ∈ S.D := fun v hv => by rw [hD]; exact hE v hv
  have hline : ∀ F : ℝ → ℝ → ℝ, ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D →
      ContinuousOn (fun v => F 0 v) (Ici 0) := fun F hF =>
    hF.comp (f := fun y : ℝ => ((0, y) : ℝ × ℝ))
      (continuous_const.prodMk continuous_id).continuousOn (fun v hv => hmem v hv)
  obtain ⟨hmono, hsurj, H, J, J1, hc, hH⟩ := CauchyPart.exists_chg (g := fun v => S.r 0 v)
    (g' := fun v => S.lam 0 v) (g'' := fun v => S.lamv 0 v)
    (S.r_centre 0 (hmem 0 le_rfl)) (hline _ S.r_C1.cont) (hline _ S.r_C1.cont_v)
    (hline _ S.lam_C1.cont_v)
    (fun v hv => S.r_C1.deriv_v 0 v (hmem v hv.le) (by linarith) hv)
    (fun v hv => S.lam_C1.deriv_v 0 v (hmem v hv.le) (by linarith) hv)
    (fun v hv => hl 0 v (hE v hv)) hr
  obtain ⟨h, hh⟩ : ∃ h : ℝ → ℝ, h = fun v => 1 + 2 * S.r 0 v := ⟨_, rfl⟩
  have hHh : ∀ v, 0 ≤ v → H (h v) = v := fun v hv => by rw [hh]; exact hH v hv
  obtain ⟨T, hT⟩ : ∃ T, T = CauchyPart.sol S hD hl hc := ⟨_, rfl⟩
  have hPart : S.IsPart T h := by
    rw [hh, hT]
    exact {
      h_eq := fun _ _ => rfl
      mono := hmono
      surj := hsurj
      r_eq := fun u v hu huv => by
        show S.r (H (1 + 2 * S.r 0 u)) (H (1 + 2 * S.r 0 v)) = S.r u v
        rw [hH u hu, hH v (hu.trans huv)]
      φ_eq := fun u v hu huv => by
        show S.φ (H (1 + 2 * S.r 0 u)) (H (1 + 2 * S.r 0 v)) = S.φ u v
        rw [hH u hu, hH v (hu.trans huv)]
      m_eq := fun u v hu huv => by
        show S.m (H (1 + 2 * S.r 0 u)) (H (1 + 2 * S.r 0 v)) = S.m u v
        rw [hH u hu, hH v (hu.trans huv)] }
  have hn := (hPart.data hD hl).1
  have hAT := hPart.asympFlat hD hl (by linarith) hb1 hC1 hdec
  obtain ⟨T', tr, tm, tphi, tl, tnu, tP, tlv, tPv, tφu, tφv, -, -⟩ := T.exists_sol
  obtain ⟨M, p, hp, hp1, hM, hr1, hdata, hal1⟩ := data_pack T hn h1 hAT T' tr tl tP tPv
  obtain ⟨us, C, C', hus, hDec, hEar⟩ := T'.pack hp hp1 hM hr1
    (fun v hv => by rw [tl]; exact hn v hv) hdata hal1
  obtain ⟨k, Φ, M', K, c, hK, hc0, dΦ, hk0, hΦM, hlate, hearly, hlT, hnT⟩ :=
    T'.zeta_pack hus hp hDec hEar
  -- the relations between the two coordinate systems
  have h1' : ∀ v, 0 ≤ v → 1 ≤ h v := fun v hv => by
    have : h v ∈ Ici (1 : ℝ) := by rw [← hsurj, hh]; exact mem_image_of_mem _ hv
    exact this
  have hle : ∀ u v, 0 ≤ u → u ≤ v → h u ≤ h v := fun u v hu huv => by
    rw [hh]; exact hmono.monotoneOn hu (hu.trans huv) huv
  have hlt : ∀ u v, 0 ≤ u → u < v → h u < h v := fun u v hu huv => by
    rw [hh]; exact hmono hu (hu.trans huv.le) huv
  have hl0 : ∀ v, 0 ≤ v → 0 < S.lam 0 v := fun v hv => hl 0 v (hE v hv)
  have dh : ∀ v, 0 < v → HasDerivAt h (2 * S.lam 0 v) v := fun v hv =>
    CauchyPartData.hasDerivAt_h hD hPart hv
  have hJ : ∀ v, 0 < v → J (h v) * (2 * S.lam 0 v) = 1 := fun v hv => by
    have i1 : 1 < h v := CauchyPartData.one_lt_h hD hPart hv
    have i2 : HasDerivAt (fun y => H (h y)) (J (h v) * (2 * S.lam 0 v)) v :=
      HasDerivAt.comp v (hc.deriv (h v) i1) (dh v hv)
    have i3 : HasDerivAt (fun y => H (h y)) 1 v := by
      refine (hasDerivAt_id v).congr_of_eventuallyEq ?_
      filter_upwards [Ioi_mem_nhds hv] with y hy
      exact hHh y (le_of_lt hy)
    exact i2.unique i3
  have eR : ∀ u v, 0 ≤ u → u ≤ v → T'.r (h u) (h v) = S.r u v := fun u v hu huv => by
    rw [tr]; exact hPart.r_eq u v hu huv
  have eL : ∀ u v, 0 ≤ u → u ≤ v → T'.lam (h u) (h v) = S.lam u v * J (h v) := fun u v hu huv => by
    rw [tl, hT]
    show S.lam (H (h u)) (H (h v)) * J (h v) = _
    rw [hHh u hu, hHh v (hu.trans huv)]
  have eN : ∀ u v, 0 ≤ u → u ≤ v → T'.nu (h u) (h v) = S.nu u v * J (h u) := fun u v hu huv => by
    rw [tnu, hT]
    show S.nu (H (h u)) (H (h v)) * J (h u) = _
    rw [hHh u hu, hHh v (hu.trans huv)]
  have eF : ∀ u v, 0 < u → u < v → S.φu u v * S.r u v = S.nu u v * T'.ze (h u) (h v) :=
    fun u v hu huv => by
      have i1 : 1 < h u := CauchyPartData.one_lt_h hD hPart hu
      have i2 := tφu (h u) (h v) i1 (hlt u v hu.le huv)
      have i3 : T.φ_u (h u) (h v) = S.φu u v * J (h u) := by
        rw [hT]
        show S.φu (H (h u)) (H (h v)) * J (h u) = _
        rw [hHh u hu.le, hHh v (hu.le.trans huv.le)]
      have hJp : J (h u) ≠ 0 := (hc.pos (h u) i1.le).ne'
      have hrp : S.r u v ≠ 0 := by
        have hmD : (u, v) ∈ S.D := by
          rw [hD]; exact ⟨by show 0 ≤ u + v; linarith, huv.le⟩
        exact (S.r_pos u v hmD huv).ne'
      rw [i3, eR u v hu.le huv.le, eN u v hu.le huv.le, div_eq_iff hrp] at i2
      have i4 : (S.φu u v * S.r u v - S.nu u v * T'.ze (h u) (h v)) * J (h u) = 0 := by
        linear_combination -i2
      rcases mul_eq_zero.1 i4 with i5 | i5
      · linarith
      · exact absurd i5 hJp
  -- the inequality `r (∂_uφ)² ≤ X h'(u) (-∂_u r)` from `ζ² (-ν) ≤ X r`
  have key : ∀ u v X, 0 < u → u < v → T'.ze (h u) (h v) ^ 2 * (-T'.nu (h u) (h v)) ≤
      X * T'.r (h u) (h v) → S.r u v * S.φu u v ^ 2 ≤ X * (2 * S.lam 0 u) * (-S.nu u v) := by
    intro u v X hu huv hX
    have hmD : (u, v) ∈ S.D := by
      rw [hD]; exact ⟨by show 0 ≤ u + v; linarith, huv.le⟩
    have hrp := S.r_pos u v hmD huv
    have hnn : S.nu u v < 0 := S.nu_neg_of_nonneg (by rw [hD]; exact hl) hmD hu.le
    rw [eR u v hu.le huv.le, eN u v hu.le huv.le] at hX
    have i1 := hJ u hu
    have i2 : 0 < 2 * S.lam 0 u := by linarith [hl0 u hu.le]
    have i3 : T'.ze (h u) (h v) ^ 2 * (-S.nu u v) ≤ X * (2 * S.lam 0 u) * S.r u v := by
      have := mul_le_mul_of_nonneg_right hX i2.le
      calc T'.ze (h u) (h v) ^ 2 * (-S.nu u v)
          = T'.ze (h u) (h v) ^ 2 * (-S.nu u v) * (J (h u) * (2 * S.lam 0 u)) := by
            rw [i1, mul_one]
        _ = T'.ze (h u) (h v) ^ 2 * (-(S.nu u v * J (h u))) * (2 * S.lam 0 u) := by ring
        _ ≤ X * S.r u v * (2 * S.lam 0 u) := this
        _ = X * (2 * S.lam 0 u) * S.r u v := by ring
    have i4 : S.r u v * (S.r u v * S.φu u v ^ 2) ≤
        S.r u v * (X * (2 * S.lam 0 u) * (-S.nu u v)) := by
      calc S.r u v * (S.r u v * S.φu u v ^ 2) = (S.φu u v * S.r u v) ^ 2 := by ring
        _ = T'.ze (h u) (h v) ^ 2 * (-S.nu u v) * (-S.nu u v) := by rw [eF u v hu huv]; ring
        _ ≤ X * (2 * S.lam 0 u) * S.r u v * (-S.nu u v) :=
            mul_le_mul_of_nonneg_right i3 (by linarith)
        _ = S.r u v * (X * (2 * S.lam 0 u) * (-S.nu u v)) := by ring
    exact le_of_mul_le_mul_left i4 hrp
  -- lower and upper bounds of `∂_v r` on the cone `{u = 0}`
  have hcl := hline _ S.lam_C1.cont
  obtain ⟨c0, hc00, hc0'⟩ := exists_lower (F := fun x => S.lam 0 x) (b := bf) (c := 1 / Cf)
    (by linarith) (by positivity) (hcl.mono (fun x hx => hx.1)) (fun x hx => hl0 x hx.1)
    (fun x hx => by
      rw [div_le_iff₀' (by linarith)]
      exact hlf 0 x hx (hE x (by linarith)) le_rfl)
  obtain ⟨U, hU⟩ : ∃ U, U = H us := ⟨_, rfl⟩
  have hU0 : 0 ≤ U := hU ▸ hc.nonneg hus
  have hhU : h U = us := by
    obtain ⟨x, hx, hxu⟩ : us ∈ (fun v => 1 + 2 * S.r 0 v) '' Ici 0 := by rw [hsurj]; exact hus
    have hxu' : h x = us := by rw [hh]; exact hxu
    rw [hU, ← hxu', hHh x hx]
  obtain ⟨L0, hL0⟩ := isCompact_Icc.exists_bound_of_continuousOn
    (hcl.mono (fun (x : ℝ) (hx : x ∈ Icc 0 U) => hx.1))
  have hL0' : ∀ x ∈ Icc 0 U, S.lam 0 x ≤ L0 := fun x hx => (le_abs_self _).trans (hL0 x hx)
  have hL00 : 0 ≤ L0 := (hl0 0 le_rfl).le.trans (hL0' 0 ⟨le_rfl, hU0⟩)
  -- from `T'` to `S`
  have hlS : ∀ u v, 0 ≤ u → u ≤ v → 0 < v → c * (2 * c0) ≤ S.lam u v := by
    intro u v hu huv hv
    have i1 := hlT (h u) (h v) (h1' u hu) (hle u v hu huv)
    rw [eL u v hu huv] at i1
    have i2 := hJ v hv
    have i3 := hc0' v hv.le
    have i4 : S.lam u v = S.lam u v * J (h v) * (2 * S.lam 0 v) := by
      rw [mul_assoc, i2, mul_one]
    rw [i4]
    exact mul_le_mul i1 (by linarith) (by linarith) (hc0.le.trans i1)
  have hnS : ∀ u v, 0 < u → u ≤ v → c * (2 * c0) ≤ -S.nu u v := by
    intro u v hu huv
    have i1 := hnT (h u) (h v) (h1' u hu.le) (hle u v hu.le huv)
    rw [eN u v hu.le huv] at i1
    have i2 := hJ u hu
    have i3 := hc0' u hu.le
    have i4 : -S.nu u v = -(S.nu u v * J (h u)) * (2 * S.lam 0 u) := by
      rw [neg_mul, mul_assoc, i2, mul_one]
    rw [i4]
    exact mul_le_mul i1 (by linarith) (by linarith) (hc0.le.trans i1)
  refine ⟨U, max bf (U + 1), max Cf (K * (2 * L0)), min (1 / Cf) (c * (2 * c0)), M',
    fun x => Φ (h x), fun x => k (h x) * (2 * S.lam 0 x), ?_⟩
  have hbv : ∀ v, max bf (U + 1) ≤ v → bf ≤ v ∧ U + 1 ≤ v := fun v hv =>
    ⟨(le_max_left _ _).trans hv, (le_max_right _ _).trans hv⟩
  have hUh : ∀ x, U < x → us < h x := fun x hx => by rw [← hhU]; exact hlt U x hU0 hx
  exact {
    hb := (lt_add_one U).trans_le (le_max_right _ _)
    hK := (by linarith : (0 : ℝ) ≤ Cf).trans (le_max_left _ _)
    hc := lt_min (by positivity) (by positivity)
    nu_neg := fun u v hv huv => hnu u v (hbv v hv).1 huv
    lam_ge := fun u v hv huv => by
      rcases le_total u 0 with h' | h'
      · refine (min_le_left _ _).trans ?_
        rw [div_le_iff₀' (by linarith)]
        exact hlf u v (hbv v hv).1 huv h'
      · exact (min_le_right _ _).trans
          (hlS u v h' huv.2 (by linarith [(hbv v hv).2]))
    strip := fun u v hv huv huU => by
      have hn0 : 0 ≤ -S.nu u v := by linarith [hnu u v (hbv v hv).1 huv]
      rcases le_or_gt u 0 with h' | h'
      · exact (hstrip u v (hbv v hv).1 huv h').trans
          (mul_le_mul_of_nonneg_right (le_max_left _ _) hn0)
      · have huv' : u < v := by linarith [(hbv v hv).2]
        have i1 := key u v K h' huv' (hearly (h u) (h v) (h1' u h'.le)
          (by rw [← hhU]; exact hle u U h'.le huU) (hlt u v h'.le huv'))
        refine i1.trans ((mul_le_mul_of_nonneg_right ?_ hn0).trans
          (mul_le_mul_of_nonneg_right (le_max_right _ _) hn0))
        exact mul_le_mul_of_nonneg_left (by linarith [hL0' u ⟨h'.le, huU⟩]) hK
    dPhi := fun x hx => HasDerivAt.comp x (dΦ (h x) (hUh x hx)) (dh x (hU0.trans_lt hx))
    k_nonneg := fun x hx => mul_nonneg (hk0 _ (hUh x hx))
      (by linarith [hl0 x (hU0.trans hx.le)])
    Phi_le := fun x hx => hΦM _ (hUh x hx)
    nu_ge := fun u v hv huv hu => (min_le_right _ _).trans (hnS u v (hU0.trans_lt hu) huv.2)
    late := fun u v hv huv hu => by
      have hu0 := hU0.trans_lt hu
      have hn0 : 0 ≤ -S.nu u v := by linarith [hnu u v (hbv v hv).1 huv]
      rcases (show u ≤ v from huv.2).eq_or_lt with h' | h'
      · have i1 : S.r u v = 0 := by
          rw [← h'] at huv ⊢
          exact S.r_centre u (by rw [hD]; exact huv)
        rw [i1, zero_mul]
        exact mul_nonneg (mul_nonneg (hk0 _ (hUh u hu)) (by linarith [hl0 u hu0.le])) hn0
      · exact key u v _ hu0 h' (hlate (h u) (h v) (hUh u hu) (hlt u v hu0.le h')) }

/-- **Lemma 8 for Cauchy data.** In a development of asymptotically flat data of an order `ω > 1/2`
in which the radial null geodesics are complete, every future directed causal geodesic is
complete. -/
theorem Complete.causallyComplete {S : CauchyDev} (hc : S.Complete) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : S.AsympFlat ω) : S.CausallyComplete := by
  obtain ⟨hD, hl⟩ := S.full hc.1 hc.2
  obtain ⟨U, b0, K, c, M, Φ, k, hP⟩ := S.exists_geoPack hD hl hω hA
  exact hP.causallyComplete hD

/-- For asymptotically flat data of an order `ω > 1/2`, future causal geodesic completeness is the same as completeness of the
radial null geodesics. (From left to right no asymptotic flatness is needed: `CausallyComplete.complete`.) -/
theorem causallyComplete_iff {S : CauchyDev} {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hA : S.FallOff ω K s0) :
    S.CausallyComplete ↔ S.Complete := by
  obtain ⟨K', s0', hK', hs0', h⟩ := FallOff.asympFlatWith (ω := ω) (K := K) (s0 := s0) (by linarith)
  exact ⟨fun hc => hc.complete, fun hc => hc.causallyComplete hω ⟨K', s0', hK', hs0', h S hA⟩⟩

/-- **The problem as posed, first part: alternative (b) cannot occur.** Let `S` be a future development of spherically
symmetric Cauchy data on `ℝ³` with a regular centre, asymptotically flat of some order `ω > 1/2` in the usual sense
(`FallOff`), and suppose that `S` is future causally geodesically complete. Then the development is the whole region between
`Σ` and the centre, without trapped spheres. Its part `{u ≥ 0}`, the future of the outgoing cone from the centre of `Σ`, is a
`C¹` solution `T` in the coordinates of Luk–Oh. `T` does not blow up at infinity (Luk–Oh, Definition 3.12), and it scatters
globally in BV (their Definition 2.4 (2), (3) with `R = ∞`). Moreover `1 - 2m/r ≥ gStar > 0` there. -/
theorem alternative_b_excluded (S : CauchyDev) (hc : S.CausallyComplete) {ω K s0 : ℝ} (hω : 1 / 2 < ω)
    (hA : S.FallOff ω K s0) :
    (∀ u v, (u, v) ∈ E → (u, v) ∈ S.D ∧ 0 < S.lam u v) ∧
    (∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h) ∧
    ∀ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h → ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * T.m u v / T.r u v :=
  S.no_blow_up_at_infinity hc.complete hω hA

/-- **Second part of the problem: critical solutions of uniformly asymptotically flat families are naked singularities.** Let
`S t`, `t ∈ [0,1]`, be a family of developments of spherically symmetric Cauchy data on `ℝ³` with a regular centre. The data
are asymptotically flat of an order `ω > 1/2` in the usual sense, with constants that do not depend on `t` (`FallOff`). The
developments have two properties of the maximal developments of a continuous family of data, which are proved on paper only:
two extension principles (`Maximal`) and continuous dependence on compact sets (`ContDepAt`). Suppose that `S 0` is future
causally geodesically complete and that `S 1` contains a black hole region. Let `ts` be the critical parameter, the supremum
of all `t` for which `S t` is future causally geodesically complete. Then `0 < ts < 1`, and the critical solution `S ts` is
not future causally geodesically complete, contains no black hole region, has an incomplete null infinity, and is a naked
singularity in the sense of `CauchyDev.NakedSingularity`. -/
theorem critical_solution_alternative_a (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal) (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).FallOff ω K s0)
    (h0 : (S 0).CausallyComplete) (h1 : (S 1).HasBlackHole) :
    ∃ ts, 0 < ts ∧ ts < 1 ∧ IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).CausallyComplete} ts ∧
      ¬ (S ts).CausallyComplete ∧ ¬ (S ts).HasBlackHole ∧ ¬ (S ts).NullInfinityComplete ∧
      ∃ us, (S ts).NakedSingularity us := by
  obtain ⟨ts, k0, k1, k2, k3, k4⟩ := critical_solution_naked_singularity S hmax hdep hω hA h0.complete h1
  refine ⟨ts, k0, k1, ?_, fun h => k3 h.complete, k4⟩
  have e : {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).CausallyComplete} = {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).Complete} := by
    ext t
    exact ⟨fun h => ⟨h.1, (causallyComplete_iff hω (hA t h.1)).1 h.2⟩,
      fun h => ⟨h.1, (causallyComplete_iff hω (hA t h.1)).2 h.2⟩⟩
  rw [e]
  exact k2

end CauchyDev

end ScalarCollapse
