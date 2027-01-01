import ScalarCollapse.Basic

/-!
# Solutions in the sense of Luk–Oh (arXiv:1402.2984) and the statement of the theorem

`(φ, r, m)` solves the spherically symmetric Einstein–scalar field system on
`Q = {(u,v) : 1 ≤ u ≤ v}`, in the formulation with the Hawking mass. The coordinates are those of
Luk–Oh: the centre is `{u = v}`, and `∂_v r = 1/2` on the initial cone `{u = 1}`.
That the solution exists on all of `Q` is hypothesis (i), a part of condition (1) of their
Definition 2.4: every ingoing radial null geodesic ends on the centre. (Condition (1) also asks
that the outgoing radial null geodesics are complete. This is not assumed here.)
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

/-- `F` is `C¹` on `Q` up to the boundary, with the partial derivatives `Fu`, `Fv`:
all three functions are continuous on `Q`, and `Fu`, `Fv` are the partial derivatives off the
centre (`∂_v` also on the initial cone `u = 1`). -/
structure C1 (F Fu Fv : ℝ → ℝ → ℝ) : Prop where
  cont : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q
  cont_u : ContinuousOn (fun p : ℝ × ℝ => Fu p.1 p.2) Q
  cont_v : ContinuousOn (fun p : ℝ × ℝ => Fv p.1 p.2) Q
  deriv_u : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => F x v) (Fu u v) u
  deriv_v : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => F u y) (Fv u v) v

/-- A `C¹` solution `(φ, r, m)` of the spherically symmetric Einstein–scalar field system on all
of `Q` (Luk–Oh, Definition 2.2, on the domain of Definition 2.4 (1)). The other fields are names for
derivatives: `lam = ∂_v r`, `nu = ∂_u r`, `P = ∂_v(rφ)`, `W = ∂_u(rφ)`, and `X_u`, `X_v` are the
partial derivatives of `X`. -/
structure C1Solution where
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
  -- regularity
  r_C1 : C1 r nu lam
  lam_C1 : C1 lam lam_u lam_v
  nu_C1 : C1 nu nu_u nu_v
  rφ_C1 : C1 (fun u v => r u v * φ u v) W P
  P_C1 : C1 P P_u P_v
  W_C1 : C1 W W_u W_v
  m_cont : ContinuousOn (fun p : ℝ × ℝ => m p.1 p.2) Q
  hφ_u : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => φ x v) (φ_u u v) u
  hφ_v : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => φ u y) (φ_v u v) v
  -- boundary conditions on the centre
  r_centre : ∀ u, 1 ≤ u → r u u = 0
  m_centre : ∀ u, 1 ≤ u → m u u = 0
  -- signs (no trapped spheres)
  lam_pos : ∀ u v, 1 ≤ u → u ≤ v → 0 < lam u v
  nu_neg : ∀ u v, 1 ≤ u → u ≤ v → nu u v < 0
  mu_lt : ∀ u v, 1 ≤ u → u < v → 2 * m u v / r u v < 1
  -- the equations, with `μ = 2m/r`
  /-- `∂_u λ = μ λ ν / ((1-μ) r)` -/
  eq_lam : ∀ u v, 1 < u → u < v → lam_u u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v
  /-- `∂_v ν = μ λ ν / ((1-μ) r)` -/
  eq_nu : ∀ u v, 1 ≤ u → u < v → nu_v u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v
  /-- `2 ν ∂_u m = (1-μ) r² (∂_u φ)²` -/
  eq_m_u : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => m x v)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * φ_u u v ^ 2 / (2 * nu u v)) u
  /-- `2 λ ∂_v m = (1-μ) r² (∂_v φ)²` -/
  eq_m_v : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => m u y)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * φ_v u v ^ 2 / (2 * lam u v)) v
  /-- `∂_u ∂_v (rφ) = μ λ ν φ / ((1-μ) r)` -/
  eq_φ : ∀ u v, 1 < u → u < v → P_u u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v * φ u v

namespace C1Solution

variable (S : C1Solution)

/-- The normalisation `∂_v r = 1/2` on the initial cone. -/
def Normalised : Prop := ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2

/-- Asymptotic flatness of order `ω` in `C¹` (Luk–Oh, Definition 2.9; they ask for `ω > 1`). -/
def AsympFlat (ω : ℝ) : Prop := ∃ I : ℝ, ∀ v, 1 ≤ v →
  (1 + S.r 1 v) ^ ω * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ (ω + 1) * |S.P_v 1 v| ≤ I

/-- Blow-up at infinity (Luk–Oh, Definition 3.12): at least one of the following holds.
(1) `sup 1/λ_Γ = ∞`;
(2) `∫∫ |∂_v λ ∂_u φ - ∂_u λ ∂_v φ| dv du = ∞`;
(3) `∫∫ |∂_u φ ∂_v(ν⁻¹ ∂_u(rφ)) - ∂_v φ ∂_u(ν⁻¹ ∂_u(rφ))| dv du = ∞`. -/
def BlowsUpAtInfinity : Prop :=
  (¬ ∃ Λ : ℝ, ∀ u, 1 ≤ u → (S.lam u u)⁻¹ ≤ Λ) ∨
  (∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u,
    ENNReal.ofReal |S.lam_v u v * S.φ_u u v - S.lam_u u v * S.φ_v u v| = ⊤) ∨
  (∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u,
    ENNReal.ofReal |S.φ_u u v * deriv (fun y => (S.nu u y)⁻¹ * S.W u y) v -
      S.φ_v u v * deriv (fun x => (S.nu x v)⁻¹ * S.W x v) u| = ⊤)

/-- Global scattering in BV: (2) and (3) of Luk–Oh, Definition 2.4, with `R = ∞`.
The mass at infinity on `C_u` tends to `0`, and
`∫ |∂_v²(rφ)| dv → 0`, `∫ |∂_v log λ| dv → 0` as `u → ∞`. -/
def GloballyBVScattering : Prop :=
  (∀ ε > 0, ∃ U : ℝ, ∀ u v, U ≤ u → u < v → 1 ≤ u ∧ S.m u v ≤ ε) ∧
  Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |S.P_v u v|) atTop (𝓝 0) ∧
  Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |S.lam_v u v / S.lam u v|) atTop (𝓝 0)

end C1Solution

/-!
## Construction of the internal form

`th = ∂_v(rφ)/λ - φ` and `ze = ∂_u(rφ)/ν - φ` off the centre and `0` on it,
`da = λ⁻¹ ∂_v(λ⁻¹ ∂_v(rφ))`, `db = ν⁻¹ ∂_u(ν⁻¹ ∂_u(rφ))`, `dl = ∂_v log λ`.

* A solution is only `C¹`, so the equations for `∂_u da`, `∂_u dl`, `∂_v db` and
  `∂_v ∂_u(rφ)` come from a lemma about mixed derivatives (`mixed_deriv`).
* Formulas for `v`-derivatives that are first proved for `u > 1` extend to the initial cone
  `u = 1` by continuity (`eq_ext`, `deriv_v_ext`).
* The values at the centre come from Cauchy's mean value theorem along the cones (`centre_v`) and
  along the ingoing rays (`centre_u`).
-/

namespace LukOh

/-! ### General lemmas -/

/-- Mixed derivatives without the assumption `C²`: if `∂_u F = G` and `∂_v F = H` on an open set,
and `∂_v G = K` exists there and is continuous, then `∂_u H` exists and is equal to `K`. -/
lemma mixed_deriv {F G H K : ℝ → ℝ → ℝ} {U : Set (ℝ × ℝ)} (hU : IsOpen U)
    (hG : ∀ u v, (u, v) ∈ U → HasDerivAt (fun x => F x v) (G u v) u)
    (hH : ∀ u v, (u, v) ∈ U → HasDerivAt (fun y => F u y) (H u v) v)
    (hK : ∀ u v, (u, v) ∈ U → HasDerivAt (fun y => G u y) (K u v) v)
    (hKc : ContinuousOn (fun p : ℝ × ℝ => K p.1 p.2) U) {u v : ℝ} (huv : (u, v) ∈ U) :
    HasDerivAt (fun x => H x v) (K u v) u := by
  rw [hasDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  -- a square around `(u,v)` on which `|K - K(u,v)| ≤ ε`
  have h1 : ∀ᶠ p in 𝓝 ((u, v) : ℝ × ℝ), p ∈ U ∧ |K p.1 p.2 - K u v| ≤ ε := by
    refine (hU.eventually_mem huv).and ?_
    have h2 := (hKc.continuousAt (hU.mem_nhds huv)).tendsto
    have h3 := h2.eventually (Metric.closedBall_mem_nhds (K u v) hε)
    filter_upwards [h3] with p hp
    rwa [Real.dist_eq] at hp
  obtain ⟨δ, hδ, hδ2⟩ := Metric.eventually_nhds_iff_ball.1 h1
  have hsq : ∀ x y, x ∈ Metric.ball u δ → y ∈ Metric.ball v δ →
      (x, y) ∈ U ∧ |K x y - K u v| ≤ ε := by
    intro x y hx hy
    exact hδ2 (x, y) (by rw [← ball_prod_same]; exact ⟨hx, hy⟩)
  have hvb : v ∈ Metric.ball v δ := Metric.mem_ball_self hδ
  have hub : u ∈ Metric.ball u δ := Metric.mem_ball_self hδ
  filter_upwards [Metric.ball_mem_nhds u hδ] with x hx
  -- the second difference
  have key : ∀ y ∈ Metric.ball v δ,
      |((F x y - F u y) - K u v * (x - u) * y) - ((F x v - F u v) - K u v * (x - u) * v)|
        ≤ ε * |x - u| * |y - v| := by
    intro y hy
    -- first mean value theorem: in `v`
    have e1 : ∀ z ∈ Metric.ball u δ, |(G z y - G z v) - K u v * (y - v)| ≤ ε * |y - v| := by
      intro z hz
      have := (convex_ball v δ).norm_image_sub_le_of_norm_hasDerivWithin_le
        (f := fun t => G z t - K u v * t) (f' := fun t => K z t - K u v) (C := ε)
        (fun t ht => (((hK z t (hsq z t hz ht).1).sub
          (((hasDerivAt_id t).const_mul (K u v)).congr_deriv (mul_one _))).hasDerivWithinAt))
        (fun t ht => by rw [Real.norm_eq_abs]; exact (hsq z t hz ht).2) hvb hy
      simp only [Real.norm_eq_abs] at this
      calc |(G z y - G z v) - K u v * (y - v)|
          = |G z y - K u v * y - (G z v - K u v * v)| := by congr 1; ring
        _ ≤ ε * |y - v| := this
    -- second mean value theorem: in `u`
    have e2 := (convex_ball u δ).norm_image_sub_le_of_norm_hasDerivWithin_le
      (f := fun t => (F t y - F t v) - K u v * (y - v) * t)
      (f' := fun t => (G t y - G t v) - K u v * (y - v)) (C := ε * |y - v|)
      (fun t ht => ((((hG t y (hsq t y ht hy).1).sub (hG t v (hsq t v ht hvb).1)).sub
        (((hasDerivAt_id t).const_mul (K u v * (y - v))).congr_deriv
          (mul_one _))).hasDerivWithinAt))
      (fun t ht => by rw [Real.norm_eq_abs]; exact e1 t ht) hub hx
    simp only [Real.norm_eq_abs] at e2
    calc |((F x y - F u y) - K u v * (x - u) * y) - ((F x v - F u v) - K u v * (x - u) * v)|
        = |F x y - F x v - K u v * (y - v) * x - (F u y - F u v - K u v * (y - v) * u)| := by
          congr 1; ring
      _ ≤ ε * |y - v| * |x - u| := e2
      _ = ε * |x - u| * |y - v| := by ring
  -- divide by `y - v` and let `y → v`
  have hd : HasDerivAt (fun y => (F x y - F u y) - K u v * (x - u) * y)
      ((H x v - H u v) - K u v * (x - u)) v :=
    ((hH x v (hsq x v hx hvb).1).sub (hH u v huv)).sub
      (((hasDerivAt_id v).const_mul (K u v * (x - u))).congr_deriv (mul_one _))
  have h4 := hd.le_of_lip' (C := ε * |x - u|) (by positivity) (by
    filter_upwards [Metric.ball_mem_nhds v hδ] with y hy
    simp only [Real.norm_eq_abs]
    exact key y hy)
  simp only [Real.norm_eq_abs, smul_eq_mul] at h4 ⊢
  calc |H x v - H u v - (x - u) * K u v| = |H x v - H u v - K u v * (x - u)| := by
        congr 1; ring
    _ ≤ ε * |x - u| := h4

/-- The same with `u` and `v` exchanged: if `∂_v F = H`, `∂_u F = G`, and `∂_u H = K` exists and is
continuous, then `∂_v G = K`. -/
lemma mixed_deriv' {F G H K : ℝ → ℝ → ℝ} {U : Set (ℝ × ℝ)} (hU : IsOpen U)
    (hG : ∀ u v, (u, v) ∈ U → HasDerivAt (fun x => F x v) (G u v) u)
    (hH : ∀ u v, (u, v) ∈ U → HasDerivAt (fun y => F u y) (H u v) v)
    (hK : ∀ u v, (u, v) ∈ U → HasDerivAt (fun x => H x v) (K u v) u)
    (hKc : ContinuousOn (fun p : ℝ × ℝ => K p.1 p.2) U) {u v : ℝ} (huv : (u, v) ∈ U) :
    HasDerivAt (fun y => G u y) (K u v) v := by
  have hs : Continuous (fun p : ℝ × ℝ => (p.2, p.1)) := continuous_snd.prodMk continuous_fst
  exact mixed_deriv (F := fun v u => F u v) (G := fun v u => H u v) (H := fun v u => G u v)
    (K := fun v u => K u v) (U := (fun p : ℝ × ℝ => (p.2, p.1)) ⁻¹' U) (hU.preimage hs)
    (fun a b h => hH b a h) (fun a b h => hG b a h) (fun a b h => hK b a h)
    (hKc.comp (f := fun p : ℝ × ℝ => (p.2, p.1)) hs.continuousOn (fun _ hp => hp)) huv

/-- The open region `{1 < u < v}`. -/
def Qi : Set (ℝ × ℝ) := {p | 1 < p.1 ∧ p.1 < p.2}

lemma isOpen_Qi : IsOpen Qi := by
  have h1 : IsOpen {p : ℝ × ℝ | 1 < p.1} := isOpen_lt continuous_const continuous_fst
  have h2 : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
  exact h1.inter h2

lemma Qi_subset_Qo : Qi ⊆ Qo := fun _ hp => ⟨hp.1.le, hp.2⟩

lemma Qo_subset_closure_Qi : Qo ⊆ closure Qi := by
  rintro ⟨u, v⟩ ⟨h1, h2⟩
  simp only at h1 h2
  have hc : ContinuousWithinAt (fun x : ℝ => ((x, v) : ℝ × ℝ)) (Ioo u v) u :=
    (continuous_id.prodMk continuous_const).continuousWithinAt
  have hcl : u ∈ closure (Ioo u v) := by
    rw [closure_Ioo h2.ne]; exact left_mem_Icc.2 h2.le
  exact hc.mem_closure hcl (fun x hx => ⟨h1.trans_lt hx.1, hx.2⟩)

/-- An equation between continuous functions extends from `u > 1` to the initial cone. -/
lemma eq_ext {F G : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Qo)
    (hG : ContinuousOn (fun p : ℝ × ℝ => G p.1 p.2) Qo)
    (h : ∀ u v, 1 < u → u < v → F u v = G u v) {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) :
    F u v = G u v := by
  have h1 : EqOn (fun p : ℝ × ℝ => F p.1 p.2) (fun p : ℝ × ℝ => G p.1 p.2) Qi :=
    fun p hp => h p.1 p.2 hp.1 hp.2
  exact h1.of_subset_closure hF hG Qi_subset_Qo Qo_subset_closure_Qi
    (show ((u, v) : ℝ × ℝ) ∈ Qo from ⟨hu, huv⟩)

/-- A formula for a `v`-derivative extends from `u > 1` to the initial cone, if both sides are
continuous. -/
lemma deriv_v_ext {F G : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Qo)
    (hG : ContinuousOn (fun p : ℝ × ℝ => G p.1 p.2) Qo)
    (h : ∀ u v, 1 < u → u < v → HasDerivAt (fun y => F u y) (G u v) v) {u v : ℝ} (hu : 1 ≤ u)
    (huv : u < v) : HasDerivAt (fun y => F u y) (G u v) v := by
  rw [hasDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  have hmem : ((u, v) : ℝ × ℝ) ∈ Qo := ⟨hu, huv⟩
  obtain ⟨δ, hδ, hδ2⟩ := Metric.tendsto_nhdsWithin_nhds.1 (hG _ hmem) ε hε
  set η := min δ ((v - u) / 2) with hη
  have hη0 : 0 < η := lt_min hδ (by linarith)
  have hηδ : η ≤ δ := min_le_left _ _
  have hη2 : η ≤ (v - u) / 2 := min_le_right _ _
  -- the estimate for `x > u`
  have key : ∀ y ∈ Metric.ball v η, ∀ x ∈ Ioo u (u + η),
      |F x y - F x v - (y - v) * G u v| ≤ ε * |y - v| := by
    intro y hy x hx
    have hin : ∀ t ∈ Metric.ball v η, x < t := by
      intro t ht
      rw [Metric.mem_ball, Real.dist_eq, abs_lt] at ht
      linarith [hx.2, ht.1]
    have := (convex_ball v η).norm_image_sub_le_of_norm_hasDerivWithin_le
      (f := fun t => F x t - G u v * t) (f' := fun t => G x t - G u v) (C := ε)
      (fun t ht => (((h x t (hu.trans_lt hx.1) (hin t ht)).sub
        (((hasDerivAt_id t).const_mul (G u v)).congr_deriv (mul_one _))).hasDerivWithinAt))
      (fun t ht => by
        have h2 := hδ2 (x := (x, t)) ⟨(hu.trans_lt hx.1).le, hin t ht⟩ (by
          rw [← Metric.mem_ball, ← ball_prod_same]
          refine ⟨?_, Metric.ball_subset_ball hηδ ht⟩
          rw [Metric.mem_ball, Real.dist_eq, abs_of_pos (by linarith [hx.1])]
          linarith [hx.2])
        rw [Real.dist_eq] at h2
        exact h2.le) (Metric.mem_ball_self hη0) hy
    simp only [Real.norm_eq_abs] at this
    calc |F x y - F x v - (y - v) * G u v| = |F x y - G u v * y - (F x v - G u v * v)| := by
          congr 1; ring
      _ ≤ ε * |y - v| := this
  -- let `x → u`
  have hlim : ∀ y, u < y → Tendsto (fun x => F x y) (𝓝[Ioo u (u + η)] u) (𝓝 (F u y)) := by
    intro y hy
    have h2 : ContinuousWithinAt (fun x : ℝ => ((x, y) : ℝ × ℝ)) (Ioo u y) u :=
      (continuous_id.prodMk continuous_const).continuousWithinAt
    have h3 : ContinuousWithinAt (fun x => F x y) (Ioo u y) u :=
      ContinuousWithinAt.comp (g := fun p : ℝ × ℝ => F p.1 p.2)
        (f := fun x : ℝ => ((x, y) : ℝ × ℝ)) (hF (u, y) ⟨hu, hy⟩) h2
        (fun x hx => ⟨(hu.trans_lt hx.1).le, hx.2⟩)
    refine h3.tendsto.mono_left ?_
    rw [nhdsWithin_Ioo_eq_nhdsGT hy, ← nhdsWithin_Ioo_eq_nhdsGT (by linarith : u < u + η)]
  have hne : (𝓝[Ioo u (u + η)] u).NeBot := by
    rw [nhdsWithin_Ioo_eq_nhdsGT (by linarith : u < u + η)]; infer_instance
  filter_upwards [Metric.ball_mem_nhds v hη0] with y hy
  have hy' : u < y := by
    rw [Metric.mem_ball, Real.dist_eq, abs_lt] at hy
    linarith [hy.1]
  simp only [Real.norm_eq_abs, smul_eq_mul]
  refine le_of_tendsto ((((hlim y hy').sub (hlim v huv)).sub_const _).abs) ?_
  filter_upwards [self_mem_nhdsWithin] with x hx
  exact key y hy x hx

/-! ### Limits at the centre -/

lemma centre_neBot {a : ℝ} (ha : 1 ≤ a) : (𝓝[Qo] ((a, a) : ℝ × ℝ)).NeBot := by
  apply mem_closure_iff_nhdsWithin_neBot.1
  have hc : ContinuousWithinAt (fun y : ℝ => ((a, y) : ℝ × ℝ)) (Ioi a) a :=
    (continuous_const.prodMk continuous_id).continuousWithinAt
  have hcl : a ∈ closure (Ioi a) := by rw [closure_Ioi]; exact mem_Ici.2 le_rfl
  exact hc.mem_closure hcl (fun y hy => ⟨ha, hy⟩)

/-- Limit of a quotient at the centre, by Cauchy's mean value theorem along the cones. -/
lemma centre_v {F F' G G' : ℝ → ℝ → ℝ} {L a : ℝ}
    (hF : ∀ u, 1 ≤ u → ContinuousOn (fun y => F u y) (Ici u))
    (hG : ∀ u, 1 ≤ u → ContinuousOn (fun y => G u y) (Ici u))
    (hF0 : ∀ u, 1 ≤ u → F u u = 0) (hG0 : ∀ u, 1 ≤ u → G u u = 0)
    (dF : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => F u y) (F' u v) v)
    (dG : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => G u y) (G' u v) v)
    (hGne : ∀ u v, 1 ≤ u → u < v → G u v ≠ 0) (hG' : ∀ u v, 1 ≤ u → u < v → G' u v ≠ 0)
    (hL : Tendsto (fun p : ℝ × ℝ => F' p.1 p.2 / G' p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 L)) :
    Tendsto (fun p : ℝ × ℝ => F p.1 p.2 / G p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 L) := by
  rw [Metric.tendsto_nhdsWithin_nhds] at hL ⊢
  intro ε hε
  obtain ⟨δ, hδ, hδ2⟩ := hL ε hε
  refine ⟨δ, hδ, ?_⟩
  rintro ⟨u, v⟩ ⟨h1, h2⟩ hd
  simp only at h1 h2
  rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt] at hd
  simp only at hd
  obtain ⟨ξ, hξ, he⟩ := exists_ratio_hasDerivAt_eq_ratio_slope (fun y => F u y) (fun y => F' u y)
    h2 ((hF u h1).mono Icc_subset_Ici_self) (fun y hy => dF u y h1 hy.1)
    (fun y => G u y) (fun y => G' u y) ((hG u h1).mono Icc_subset_Ici_self)
    (fun y hy => dG u y h1 hy.1)
  simp only [hF0 u h1, hG0 u h1, sub_zero] at he
  have h3 : F u v / G u v = F' u ξ / G' u ξ := by
    rw [div_eq_div_iff (hGne u v h1 h2) (hG' u ξ h1 hξ.1)]
    linarith
  have h4 := hδ2 (x := (u, ξ)) ⟨h1, hξ.1⟩ (by
    rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt]
    simp only
    refine ⟨hd.1, ?_, ?_⟩ <;> linarith [hξ.1, hξ.2, hd.1.1, hd.2.2])
  simp only at h4 ⊢
  rw [h3]
  exact h4

/-- Limit of a quotient at the centre, by Cauchy's mean value theorem along the ingoing rays. -/
lemma centre_u {F F' G G' : ℝ → ℝ → ℝ} {L a : ℝ}
    (hF : ∀ v, ContinuousOn (fun x => F x v) (Icc 1 v))
    (hG : ∀ v, ContinuousOn (fun x => G x v) (Icc 1 v))
    (hF0 : ∀ u, 1 ≤ u → F u u = 0) (hG0 : ∀ u, 1 ≤ u → G u u = 0)
    (dF : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => F x v) (F' u v) u)
    (dG : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => G x v) (G' u v) u)
    (hGne : ∀ u v, 1 ≤ u → u < v → G u v ≠ 0) (hG' : ∀ u v, 1 ≤ u → u < v → G' u v ≠ 0)
    (hL : Tendsto (fun p : ℝ × ℝ => F' p.1 p.2 / G' p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 L)) :
    Tendsto (fun p : ℝ × ℝ => F p.1 p.2 / G p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 L) := by
  rw [Metric.tendsto_nhdsWithin_nhds] at hL ⊢
  intro ε hε
  obtain ⟨δ, hδ, hδ2⟩ := hL ε hε
  refine ⟨δ, hδ, ?_⟩
  rintro ⟨u, v⟩ ⟨h1, h2⟩ hd
  simp only at h1 h2
  rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt] at hd
  simp only at hd
  have hsub : Icc u v ⊆ Icc 1 v := Icc_subset_Icc_left h1
  obtain ⟨ξ, hξ, he⟩ := exists_ratio_hasDerivAt_eq_ratio_slope (fun x => F x v) (fun x => F' x v)
    h2 ((hF v).mono hsub) (fun x hx => dF x v (h1.trans_lt hx.1) hx.2)
    (fun x => G x v) (fun x => G' x v) ((hG v).mono hsub)
    (fun x hx => dG x v (h1.trans_lt hx.1) hx.2)
  have h1v : 1 ≤ v := h1.trans h2.le
  simp only [hF0 v h1v, hG0 v h1v, zero_sub] at he
  have h3 : F u v / G u v = F' ξ v / G' ξ v := by
    rw [div_eq_div_iff (hGne u v h1 h2) (hG' ξ v (h1.trans hξ.1.le) hξ.2)]
    linarith
  have h4 := hδ2 (x := (ξ, v)) ⟨h1.trans hξ.1.le, hξ.2⟩ (by
    rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt]
    simp only
    refine ⟨⟨?_, ?_⟩, hd.2⟩ <;> linarith [hξ.1, hξ.2, hd.1.1, hd.2.2])
  simp only at h4 ⊢
  rw [h3]
  exact h4

/-- A continuous function on `Q` without the centre, with limit `0` at the centre, extends. -/
lemma cont_glue {F : ℝ → ℝ → ℝ} (h1 : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Qo)
    (h0 : ∀ a, 1 ≤ a → F a a = 0)
    (h2 : ∀ a, 1 ≤ a → Tendsto (fun p : ℝ × ℝ => F p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 0)) :
    ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q := by
  rintro ⟨u, v⟩ ⟨hu, huv⟩
  simp only at hu huv
  rcases huv.eq_or_lt with h | h
  · subst h
    have hQ : Q ⊆ Qo ∪ {p : ℝ × ℝ | 1 ≤ p.1 ∧ p.1 = p.2} := by
      rintro p ⟨hp1, hp2⟩
      rcases hp2.eq_or_lt with h | h
      · exact Or.inr ⟨hp1, h⟩
      · exact Or.inl ⟨hp1, h⟩
    refine ContinuousWithinAt.mono (ContinuousWithinAt.union ?_ ?_) hQ
    · show Tendsto _ _ _
      simp only [h0 u hu]
      exact h2 u hu
    · show Tendsto _ _ _
      simp only [h0 u hu]
      refine tendsto_const_nhds.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with p hp
      rw [← hp.2]
      exact (h0 p.1 hp.1).symm
  · have h3 : ContinuousWithinAt (fun p : ℝ × ℝ => F p.1 p.2) Qo (u, v) := h1 _ ⟨hu, h⟩
    refine h3.mono_of_mem_nhdsWithin ?_
    have ho : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (ho.mem_nhds h)] with p hp hp'
    exact ⟨hp.1, hp'⟩

/-! ### The fields of the internal form -/

/-- `q = μ/(f r)`: derivative along a line on which `r' = l` and `m' = ½ f l t²`. -/
lemma hasDerivAt_qOf {r m : ℝ → ℝ} {l t x : ℝ} (hr : HasDerivAt r l x)
    (hm : HasDerivAt m (1 / 2 * fOf (r x) (m x) * l * t ^ 2) x) (h0 : r x ≠ 0)
    (hf : fOf (r x) (m x) ≠ 0) :
    HasDerivAt (fun y => qOf (r y) (m y))
      (l * (fOf (r x) (m x) * t ^ 2 - 2 * (2 * m x / r x) + (2 * m x / r x) ^ 2) /
        (fOf (r x) (m x) ^ 2 * r x ^ 2)) x := by
  have hmu := (hm.const_mul 2).div hr h0
  have hfd : HasDerivAt (fun y => fOf (r y) (m y)) _ x := hmu.const_sub 1
  have hd : fOf (r x) (m x) * r x ≠ 0 := mul_ne_zero hf h0
  refine (hmu.div (hfd.mul hr) hd).congr_deriv ?_
  have hm' : m x = (1 - fOf (r x) (m x)) * r x / 2 := by unfold fOf; field_simp; ring
  simp only [Pi.mul_apply, Pi.div_apply]
  generalize fOf (r x) (m x) = F at *
  rw [hm']
  field_simp
  ring

section Fields

variable (S : C1Solution) {u v a : ℝ}

/-- `f = 1 - 2m/r` -/
def f (u v : ℝ) : ℝ := fOf (S.r u v) (S.m u v)
/-- `μ = 2m/r` -/
def mu (u v : ℝ) : ℝ := 2 * S.m u v / S.r u v
/-- `q = μ/(f r)` -/
def q (u v : ℝ) : ℝ := qOf (S.r u v) (S.m u v)
/-- `θ = ∂_v(rφ)/λ - φ`, extended by `0` to the centre -/
def th (u v : ℝ) : ℝ := if u < v then S.P u v / S.lam u v - S.φ u v else 0
/-- `ζ = ∂_u(rφ)/ν - φ`, extended by `0` to the centre -/
def ze (u v : ℝ) : ℝ := if u < v then S.W u v / S.nu u v - S.φ u v else 0
/-- `λ⁻¹ ∂_v(λ⁻¹ ∂_v(rφ))` -/
def da (u v : ℝ) : ℝ := (S.P_v u v * S.lam u v - S.P u v * S.lam_v u v) / S.lam u v ^ 3
/-- `ν⁻¹ ∂_u(ν⁻¹ ∂_u(rφ))` -/
def db (u v : ℝ) : ℝ := (S.W_u u v * S.nu u v - S.W u v * S.nu_u u v) / S.nu u v ^ 3
/-- `∂_v log λ` -/
def dl (u v : ℝ) : ℝ := S.lam_v u v / S.lam u v

lemma th_eq (huv : u < v) : th S u v = S.P u v / S.lam u v - S.φ u v := ite_eq_left huv
lemma ze_eq (huv : u < v) : ze S u v = S.W u v / S.nu u v - S.φ u v := ite_eq_left huv
lemma th_diag (u : ℝ) : th S u u = 0 := ite_eq_right (lt_irrefl u)
lemma ze_diag (u : ℝ) : ze S u u = 0 := ite_eq_right (lt_irrefl u)

lemma r_pos (hu : 1 ≤ u) (huv : u < v) : 0 < S.r u v := by
  have h := lt_of_deriv_pos (F := fun y => S.r u y) (F' := fun y => S.lam u y) huv
    ((contOn_v S.r_C1.cont hu).mono Icc_subset_Ici_self)
    (fun y hy => S.r_C1.deriv_v u y hu hy.1) (fun y hy => S.lam_pos u y hu hy.1.le)
  simp only [S.r_centre u hu] at h
  exact h

lemma f_pos (hu : 1 ≤ u) (huv : u < v) : 0 < f S u v := by
  have h := S.mu_lt u v hu huv
  unfold f fOf
  linarith

lemma f_eq (u v : ℝ) : f S u v = 1 - mu S u v := rfl

/-- `∂_v(rφ) = λφ + r ∂_vφ` -/
lemma P_eq (hu : 1 ≤ u) (huv : u < v) :
    S.P u v = S.lam u v * S.φ u v + S.r u v * S.φ_v u v :=
  (S.rφ_C1.deriv_v u v hu huv).unique ((S.r_C1.deriv_v u v hu huv).mul (S.hφ_v u v hu huv))

/-- `∂_u(rφ) = νφ + r ∂_uφ` -/
lemma W_eq (hu : 1 < u) (huv : u < v) :
    S.W u v = S.nu u v * S.φ u v + S.r u v * S.φ_u u v :=
  (S.rφ_C1.deriv_u u v hu huv).unique ((S.r_C1.deriv_u u v hu huv).mul (S.hφ_u u v hu huv))

lemma φ_v_eq (hu : 1 ≤ u) (huv : u < v) : S.φ_v u v = S.lam u v * th S u v / S.r u v := by
  have h1 := (r_pos S hu huv).ne'
  have h2 := (S.lam_pos u v hu huv.le).ne'
  rw [th_eq S huv, P_eq S hu huv]
  field_simp
  ring

lemma φ_u_eq (hu : 1 < u) (huv : u < v) : S.φ_u u v = S.nu u v * ze S u v / S.r u v := by
  have h1 := (r_pos S hu.le huv).ne'
  have h2 := (S.nu_neg u v hu.le huv.le).ne
  rw [ze_eq S huv, W_eq S hu huv]
  field_simp
  ring

/-! #### Continuity off the centre -/

/-- continuity on `Q` implies continuity on `Qo` -/
lemma cQ {F : ℝ → ℝ → ℝ} (h : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) :
    ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Qo := h.mono Qo_subset_Q

lemma cont_φ : ContinuousOn (fun p : ℝ × ℝ => S.φ p.1 p.2) Qo := by
  refine ((S.rφ_C1.cont.mono Qo_subset_Q).div (cQ S.r_C1.cont)
    (fun p hp => (r_pos S hp.1 hp.2).ne')).congr (fun p hp => ?_)
  have h := (r_pos S hp.1 hp.2).ne'
  simp only [Pi.div_apply]
  field_simp

lemma cont_mu : ContinuousOn (fun p : ℝ × ℝ => mu S p.1 p.2) Qo :=
  (continuousOn_const.mul (cQ S.m_cont)).div (cQ S.r_C1.cont)
    (fun _ hp => (r_pos S hp.1 hp.2).ne')

lemma cont_f : ContinuousOn (fun p : ℝ × ℝ => f S p.1 p.2) Qo :=
  continuousOn_const.sub (cont_mu S)

lemma cont_q : ContinuousOn (fun p : ℝ × ℝ => q S p.1 p.2) Qo :=
  (cont_mu S).div ((cont_f S).mul (cQ S.r_C1.cont))
    (fun _ hp => (mul_pos (f_pos S hp.1 hp.2) (r_pos S hp.1 hp.2)).ne')

lemma cont_th_o : ContinuousOn (fun p : ℝ × ℝ => th S p.1 p.2) Qo :=
  (((cQ S.P_C1.cont).div (cQ S.lam_C1.cont)
    (fun p hp => (S.lam_pos p.1 p.2 hp.1 hp.2.le).ne')).sub (cont_φ S)).congr
    (fun _ hp => th_eq S hp.2)

lemma cont_ze_o : ContinuousOn (fun p : ℝ × ℝ => ze S p.1 p.2) Qo :=
  (((cQ S.W_C1.cont).div (cQ S.nu_C1.cont)
    (fun p hp => (S.nu_neg p.1 p.2 hp.1 hp.2.le).ne)).sub (cont_φ S)).congr
    (fun _ hp => ze_eq S hp.2)

lemma cont_da : ContinuousOn (fun p : ℝ × ℝ => da S p.1 p.2) Q :=
  ((S.P_C1.cont_v.mul S.lam_C1.cont).sub (S.P_C1.cont.mul S.lam_C1.cont_v)).div
    (S.lam_C1.cont.pow 3) (fun p hp => pow_ne_zero 3 (S.lam_pos p.1 p.2 hp.1 hp.2).ne')

lemma cont_db : ContinuousOn (fun p : ℝ × ℝ => db S p.1 p.2) Q :=
  ((S.W_C1.cont_u.mul S.nu_C1.cont).sub (S.W_C1.cont.mul S.nu_C1.cont_u)).div
    (S.nu_C1.cont.pow 3) (fun p hp => pow_ne_zero 3 (S.nu_neg p.1 p.2 hp.1 hp.2).ne)

lemma cont_dl : ContinuousOn (fun p : ℝ × ℝ => dl S p.1 p.2) Q :=
  S.lam_C1.cont_v.div S.lam_C1.cont (fun p hp => (S.lam_pos p.1 p.2 hp.1 hp.2).ne')

/-! #### The wave equation for `∂_u(rφ)` -/

lemma P_u_eq_W_v (hu : 1 < u) (huv : u < v) : S.P_u u v = S.W_v u v :=
  (S.P_C1.deriv_u u v hu huv).unique
    (mixed_deriv (F := fun u v => S.r u v * S.φ u v) (G := S.W) (H := S.P) (K := S.W_v) isOpen_Qi
      (fun u v h => S.rφ_C1.deriv_u u v h.1 h.2) (fun u v h => S.rφ_C1.deriv_v u v h.1.le h.2)
      (fun u v h => S.W_C1.deriv_v u v h.1.le h.2)
      (S.W_C1.cont_v.mono (Qi_subset_Qo.trans Qo_subset_Q)) ⟨hu, huv⟩)

lemma P_u_eq (hu : 1 < u) (huv : u < v) :
    S.P_u u v = q S u v * S.lam u v * S.nu u v * S.φ u v := S.eq_φ u v hu huv

lemma lam_u_eq (hu : 1 < u) (huv : u < v) : S.lam_u u v = q S u v * S.lam u v * S.nu u v :=
  S.eq_lam u v hu huv

lemma nu_v_eq (hu : 1 ≤ u) (huv : u < v) : S.nu_v u v = q S u v * S.lam u v * S.nu u v :=
  S.eq_nu u v hu huv

/-- The wave equation in the form `∂_v ∂_u(rφ) = q λ ν φ`, also on the initial cone. -/
lemma W_v_eq (hu : 1 ≤ u) (huv : u < v) :
    S.W_v u v = q S u v * S.lam u v * S.nu u v * S.φ u v :=
  eq_ext (F := S.W_v) (G := fun u v => q S u v * S.lam u v * S.nu u v * S.φ u v)
    (cQ S.W_C1.cont_v)
    ((((cont_q S).mul (cQ S.lam_C1.cont)).mul (cQ S.nu_C1.cont)).mul (cont_φ S))
    (fun u v hu huv => by rw [← P_u_eq_W_v S hu huv, P_u_eq S hu huv]) hu huv

/-! #### First derivatives -/

lemma m_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.m u y) (1 / 2 * f S u v * S.lam u v * th S u v ^ 2) v := by
  have h1 := (r_pos S hu huv).ne'
  have h2 := (S.lam_pos u v hu huv.le).ne'
  refine (S.eq_m_v u v hu huv).congr_deriv ?_
  rw [φ_v_eq S hu huv]
  change f S u v * _ * _ / _ = _
  field_simp

lemma m_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.m x v) (1 / 2 * f S u v * S.nu u v * ze S u v ^ 2) u := by
  have h1 := (r_pos S hu.le huv).ne'
  have h2 := (S.nu_neg u v hu.le huv.le).ne
  refine (S.eq_m_u u v hu huv).congr_deriv ?_
  rw [φ_u_eq S hu huv]
  change f S u v * _ * _ / _ = _
  field_simp

/-- `∂_v (∂_v(rφ)/λ) = λ da` -/
lemma al_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.P u y / S.lam u y) (S.lam u v * da S u v) v := by
  have h2 := (S.lam_pos u v hu huv.le).ne'
  refine ((S.P_C1.deriv_v u v hu huv).div (S.lam_C1.deriv_v u v hu huv) h2).congr_deriv ?_
  unfold da
  field_simp

/-- `∂_u (∂_v(rφ)/λ) = -ν q θ` -/
lemma al_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.P x v / S.lam x v) (-S.nu u v * q S u v * th S u v) u := by
  have h2 := (S.lam_pos u v hu.le huv.le).ne'
  refine ((S.P_C1.deriv_u u v hu huv).div (S.lam_C1.deriv_u u v hu huv) h2).congr_deriv ?_
  rw [P_u_eq S hu huv, lam_u_eq S hu huv, th_eq S huv]
  field_simp
  ring

/-- `∂_v (∂_u(rφ)/ν) = -λ q ζ` -/
lemma be_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.W u y / S.nu u y) (-S.lam u v * q S u v * ze S u v) v := by
  have h2 := (S.nu_neg u v hu huv.le).ne
  refine ((S.W_C1.deriv_v u v hu huv).div (S.nu_C1.deriv_v u v hu huv) h2).congr_deriv ?_
  rw [W_v_eq S hu huv, nu_v_eq S hu huv, ze_eq S huv]
  field_simp
  ring

/-- `∂_u (∂_u(rφ)/ν) = ν db` -/
lemma be_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.W x v / S.nu x v) (S.nu u v * db S u v) u := by
  have h2 := (S.nu_neg u v hu.le huv.le).ne
  refine ((S.W_C1.deriv_u u v hu huv).div (S.nu_C1.deriv_u u v hu huv) h2).congr_deriv ?_
  unfold db
  field_simp

lemma th_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => th S u y) (S.lam u v * (da S u v - th S u v / S.r u v)) v := by
  have he : (fun y => th S u y) =ᶠ[𝓝 v] fun y => S.P u y / S.lam u y - S.φ u y := by
    filter_upwards [lt_mem_nhds huv] with y hy
    exact th_eq S hy
  refine (((al_v S hu huv).sub (S.hφ_v u v hu huv)).congr_of_eventuallyEq he).congr_deriv ?_
  rw [φ_v_eq S hu huv]
  ring

lemma th_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => th S x v)
      (-S.nu u v * (q S u v * th S u v + ze S u v / S.r u v)) u := by
  have he : (fun x => th S x v) =ᶠ[𝓝 u] fun x => S.P x v / S.lam x v - S.φ x v := by
    filter_upwards [gt_mem_nhds huv] with y hy
    exact th_eq S hy
  refine (((al_u S hu huv).sub (S.hφ_u u v hu huv)).congr_of_eventuallyEq he).congr_deriv ?_
  rw [φ_u_eq S hu huv]
  ring

lemma ze_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => ze S u y)
      (-S.lam u v * (q S u v * ze S u v + th S u v / S.r u v)) v := by
  have he : (fun y => ze S u y) =ᶠ[𝓝 v] fun y => S.W u y / S.nu u y - S.φ u y := by
    filter_upwards [lt_mem_nhds huv] with y hy
    exact ze_eq S hy
  refine (((be_v S hu huv).sub (S.hφ_v u v hu huv)).congr_of_eventuallyEq he).congr_deriv ?_
  rw [φ_v_eq S hu huv]
  ring

lemma ze_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => ze S x v) (S.nu u v * (db S u v - ze S u v / S.r u v)) u := by
  have he : (fun x => ze S x v) =ᶠ[𝓝 u] fun x => S.W x v / S.nu x v - S.φ x v := by
    filter_upwards [gt_mem_nhds huv] with y hy
    exact ze_eq S hy
  refine (((be_u S hu huv).sub (S.hφ_u u v hu huv)).congr_of_eventuallyEq he).congr_deriv ?_
  rw [φ_u_eq S hu huv]
  ring

lemma q_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => q S u y)
      (S.lam u v * (f S u v * th S u v ^ 2 - 2 * mu S u v + mu S u v ^ 2) /
        (f S u v ^ 2 * S.r u v ^ 2)) v :=
  hasDerivAt_qOf (r := fun y => S.r u y) (m := fun y => S.m u y) (S.r_C1.deriv_v u v hu huv)
    (m_v S hu huv) (r_pos S hu huv).ne' (f_pos S hu huv).ne'

lemma q_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => q S x v)
      (S.nu u v * (f S u v * ze S u v ^ 2 - 2 * mu S u v + mu S u v ^ 2) /
        (f S u v ^ 2 * S.r u v ^ 2)) u :=
  hasDerivAt_qOf (r := fun x => S.r x v) (m := fun x => S.m x v) (S.r_C1.deriv_u u v hu huv)
    (m_u S hu huv) (r_pos S hu.le huv).ne' (f_pos S hu.le huv).ne'

lemma q_eq (u v : ℝ) : q S u v = mu S u v / (f S u v * S.r u v) := rfl
lemma mu_eq (u v : ℝ) : mu S u v = 1 - f S u v := by rw [f_eq]; ring

end Fields

/-! #### Second derivatives -/

section Second

variable (S : C1Solution) {u v a : ℝ}

/-- The third factor of the equation for `∂_u ∂_v log λ`. -/
lemma cont_dl_rhs : ContinuousOn (fun p : ℝ × ℝ =>
    S.lam p.1 p.2 * S.nu p.1 p.2 / (S.r p.1 p.2 ^ 2 * f S p.1 p.2) *
      (th S p.1 p.2 ^ 2 - 2 * mu S p.1 p.2)) Qo :=
  (((cQ S.lam_C1.cont).mul (cQ S.nu_C1.cont)).div (((cQ S.r_C1.cont).pow 2).mul (cont_f S))
    (fun _ hp => mul_ne_zero (pow_ne_zero 2 (r_pos S hp.1 hp.2).ne') (f_pos S hp.1 hp.2).ne')).mul
    (((cont_th_o S).pow 2).sub (continuousOn_const.mul (cont_mu S)))

/-- `∂_u ∂_v log λ = ∂_v (q ν)`. -/
lemma dl_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => dl S x v)
      (S.lam u v * S.nu u v / (S.r u v ^ 2 * f S u v) * (th S u v ^ 2 - 2 * mu S u v)) u := by
  refine mixed_deriv (F := fun u v => Real.log (S.lam u v)) (G := fun u v => q S u v * S.nu u v)
    (H := dl S) (K := fun u v => S.lam u v * S.nu u v / (S.r u v ^ 2 * f S u v) *
      (th S u v ^ 2 - 2 * mu S u v)) isOpen_Qi ?_ ?_ ?_ ((cont_dl_rhs S).mono Qi_subset_Qo)
    ⟨hu, huv⟩
  · rintro u v ⟨h1, h2⟩
    have hl := (S.lam_pos u v (le_of_lt h1) (le_of_lt h2)).ne'
    refine ((S.lam_C1.deriv_u u v h1 h2).log hl).congr_deriv ?_
    rw [lam_u_eq S h1 h2]
    field_simp
  · rintro u v ⟨h1, h2⟩
    have hl := (S.lam_pos u v (le_of_lt h1) (le_of_lt h2)).ne'
    exact (S.lam_C1.deriv_v u v (le_of_lt h1) h2).log hl
  · rintro u v ⟨h1, h2⟩
    simp only at h1 h2
    have hr := (r_pos S h1.le h2).ne'
    have hf := (f_pos S h1.le h2).ne'
    refine ((q_v S h1.le h2).mul (S.nu_C1.deriv_v u v h1.le h2)).congr_deriv ?_
    rw [nu_v_eq S h1.le h2, q_eq, mu_eq]
    field_simp
    ring

/-- The source term of the equations for `da` and `db` is continuous off the centre. -/
lemma cont_src {t : ℝ → ℝ → ℝ} (ht : ContinuousOn (fun p : ℝ × ℝ => t p.1 p.2) Qo) :
    ContinuousOn (fun p : ℝ × ℝ => t p.1 p.2 * (t p.1 p.2 ^ 2 - 3 * mu S p.1 p.2) /
      (f S p.1 p.2 * S.r p.1 p.2 ^ 2)) Qo :=
  (ht.mul ((ht.pow 2).sub (continuousOn_const.mul (cont_mu S)))).div
    ((cont_f S).mul ((cQ S.r_C1.cont).pow 2))
    (fun _ hp => mul_ne_zero (f_pos S hp.1 hp.2).ne' (pow_ne_zero 2 (r_pos S hp.1 hp.2).ne'))

/-- `∂_u (λ da) = ∂_v (-ν q θ)`. -/
lemma lamda_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.lam x v * da S x v)
      (-S.nu u v * S.lam u v * (q S u v * da S u v +
        th S u v * (th S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) u := by
  refine mixed_deriv (F := fun u v => S.P u v / S.lam u v)
    (G := fun u v => -S.nu u v * q S u v * th S u v) (H := fun u v => S.lam u v * da S u v)
    (K := fun u v => -S.nu u v * S.lam u v * (q S u v * da S u v +
        th S u v * (th S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) isOpen_Qi
    (fun u v h => al_u S h.1 h.2) (fun u v h => al_v S h.1.le h.2) ?_ ?_ ⟨hu, huv⟩
  · rintro u v ⟨h1, h2⟩
    simp only at h1 h2
    have hr := (r_pos S h1.le h2).ne'
    have hf := (f_pos S h1.le h2).ne'
    refine (((S.nu_C1.deriv_v u v h1.le h2).neg.mul (q_v S h1.le h2)).mul
      (th_v S h1.le h2)).congr_deriv ?_
    simp only [Pi.mul_apply, Pi.neg_apply]
    rw [nu_v_eq S h1.le h2, q_eq, mu_eq]
    field_simp
    ring
  · exact ((((cQ S.nu_C1.cont).neg.mul (cQ S.lam_C1.cont))).mul
      (((cont_q S).mul (cQ (cont_da S))).add (cont_src S (cont_th_o S)))).mono Qi_subset_Qo

lemma da_u (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => da S x v)
      (-S.nu u v * (2 * q S u v * da S u v +
        th S u v * (th S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) u := by
  have hl := (S.lam_pos u v hu.le huv.le).ne'
  have he : (fun x => da S x v) =ᶠ[𝓝 u] fun x => S.lam x v * da S x v / S.lam x v := by
    filter_upwards [gt_mem_nhds huv, lt_mem_nhds hu] with x hx hx1
    have := (S.lam_pos x v hx1.le hx.le).ne'
    field_simp
  refine (((lamda_u S hu huv).div (S.lam_C1.deriv_u u v hu huv) hl).congr_of_eventuallyEq
    he).congr_deriv ?_
  rw [lam_u_eq S hu huv]
  have hr := (r_pos S hu.le huv).ne'
  have hf := (f_pos S hu.le huv).ne'
  field_simp
  ring

/-- `∂_v (ν db) = ∂_u (-λ q ζ)`. -/
lemma nudb_v (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun y => S.nu u y * db S u y)
      (-S.lam u v * S.nu u v * (q S u v * db S u v +
        ze S u v * (ze S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) v := by
  refine mixed_deriv' (F := fun u v => S.W u v / S.nu u v)
    (G := fun u v => S.nu u v * db S u v) (H := fun u v => -S.lam u v * q S u v * ze S u v)
    (K := fun u v => -S.lam u v * S.nu u v * (q S u v * db S u v +
        ze S u v * (ze S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) isOpen_Qi
    (fun u v h => be_u S h.1 h.2) (fun u v h => be_v S h.1.le h.2) ?_ ?_ ⟨hu, huv⟩
  · rintro u v ⟨h1, h2⟩
    simp only at h1 h2
    have hr := (r_pos S h1.le h2).ne'
    have hf := (f_pos S h1.le h2).ne'
    refine (((S.lam_C1.deriv_u u v h1 h2).neg.mul (q_u S h1 h2)).mul
      (ze_u S h1 h2)).congr_deriv ?_
    simp only [Pi.mul_apply, Pi.neg_apply]
    rw [lam_u_eq S h1 h2, q_eq, mu_eq]
    field_simp
    ring
  · exact ((((cQ S.lam_C1.cont).neg.mul (cQ S.nu_C1.cont))).mul
      (((cont_q S).mul (cQ (cont_db S))).add (cont_src S (cont_ze_o S)))).mono Qi_subset_Qo

lemma db_v_int (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun y => db S u y)
      (-S.lam u v * (2 * q S u v * db S u v +
        ze S u v * (ze S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) v := by
  have hl := (S.nu_neg u v hu.le huv.le).ne
  have he : (fun y => db S u y) =ᶠ[𝓝 v] fun y => S.nu u y * db S u y / S.nu u y := by
    filter_upwards [lt_mem_nhds huv] with y hy
    have := (S.nu_neg u y hu.le hy.le).ne
    field_simp
  refine (((nudb_v S hu huv).div (S.nu_C1.deriv_v u v hu.le huv) hl).congr_of_eventuallyEq
    he).congr_deriv ?_
  rw [nu_v_eq S hu.le huv]
  have hr := (r_pos S hu.le huv).ne'
  have hf := (f_pos S hu.le huv).ne'
  field_simp
  ring

/-- The equation for `∂_v db`, also on the initial cone. -/
lemma db_v (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => db S u y)
      (-S.lam u v * (2 * q S u v * db S u v +
        ze S u v * (ze S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) v :=
  deriv_v_ext (F := db S) (G := fun u v => -S.lam u v * (2 * q S u v * db S u v +
        ze S u v * (ze S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) (cQ (cont_db S))
    ((cQ S.lam_C1.cont).neg.mul ((((continuousOn_const.mul (cont_q S))).mul
      (cQ (cont_db S))).add (cont_src S (cont_ze_o S))))
    (fun _ _ h1 h2 => db_v_int S h1 h2) hu huv

end Second

/-! #### Behaviour at the centre -/

section Centre

variable (S : C1Solution) {u v a : ℝ}

/-- A continuous function on `Q` tends to its value on the centre. -/
lemma lim_diag {F : ℝ → ℝ → ℝ} (h : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) (ha : 1 ≤ a) :
    Tendsto (fun p : ℝ × ℝ => F p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 (F a a)) :=
  (h (a, a) ⟨ha, le_rfl⟩).mono_left (nhdsWithin_mono _ Qo_subset_Q)

/-- `φ → ∂_v(rφ)/λ` at the centre. -/
lemma lim_φ_v (ha : 1 ≤ a) : Tendsto (fun p : ℝ × ℝ => S.φ p.1 p.2) (𝓝[Qo] (a, a))
    (𝓝 (S.P a a / S.lam a a)) := by
  have h := centre_v (F := fun u v => S.r u v * S.φ u v) (F' := S.P) (G := S.r) (G' := S.lam)
    (L := S.P a a / S.lam a a) (a := a)
    (fun u hu => contOn_v (F := fun u v => S.r u v * S.φ u v) S.rφ_C1.cont hu)
    (fun u hu => contOn_v S.r_C1.cont hu)
    (fun u hu => by simp only [S.r_centre u hu, zero_mul]) S.r_centre
    S.rφ_C1.deriv_v S.r_C1.deriv_v
    (fun u v hu huv => (r_pos S hu huv).ne') (fun u v hu huv => (S.lam_pos u v hu huv.le).ne')
    ((lim_diag S.P_C1.cont ha).div (lim_diag S.lam_C1.cont ha) (S.lam_pos a a ha le_rfl).ne')
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  have := (r_pos S hp.1 hp.2).ne'
  field_simp

/-- `φ → ∂_u(rφ)/ν` at the centre. -/
lemma lim_φ_u (ha : 1 ≤ a) : Tendsto (fun p : ℝ × ℝ => S.φ p.1 p.2) (𝓝[Qo] (a, a))
    (𝓝 (S.W a a / S.nu a a)) := by
  have h := centre_u (F := fun u v => S.r u v * S.φ u v) (F' := S.W) (G := S.r) (G' := S.nu)
    (L := S.W a a / S.nu a a) (a := a)
    (fun v => contOn_u (F := fun u v => S.r u v * S.φ u v) S.rφ_C1.cont v)
    (fun v => contOn_u S.r_C1.cont v)
    (fun u hu => by simp only [S.r_centre u hu, zero_mul]) S.r_centre
    S.rφ_C1.deriv_u S.r_C1.deriv_u
    (fun u v hu huv => (r_pos S hu huv).ne') (fun u v hu huv => (S.nu_neg u v hu huv.le).ne)
    ((lim_diag S.W_C1.cont ha).div (lim_diag S.nu_C1.cont ha) (S.nu_neg a a ha le_rfl).ne)
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  have := (r_pos S hp.1 hp.2).ne'
  field_simp

/-- `λ = -ν` on the centre. -/
lemma lam_diag (ha : 1 ≤ a) : S.lam a a = - S.nu a a := by
  have hl := (S.lam_pos a a ha le_rfl).ne'
  have hn := (S.nu_neg a a ha le_rfl).ne
  have h1 := centre_v (F := fun u v => v - u) (F' := fun _ _ => 1) (G := S.r) (G' := S.lam)
    (L := 1 / S.lam a a) (a := a)
    (fun u _ => (continuous_id.sub continuous_const).continuousOn)
    (fun u hu => contOn_v S.r_C1.cont hu) (fun u _ => sub_self u) S.r_centre
    (fun u v _ _ => (hasDerivAt_id v).sub_const u) S.r_C1.deriv_v
    (fun u v hu huv => (r_pos S hu huv).ne') (fun u v hu huv => (S.lam_pos u v hu huv.le).ne')
    (tendsto_const_nhds.div (lim_diag S.lam_C1.cont ha) hl)
  have h2 := centre_u (F := fun u v => v - u) (F' := fun _ _ => -1) (G := S.r) (G' := S.nu)
    (L := -1 / S.nu a a) (a := a)
    (fun v => (continuous_const.sub continuous_id).continuousOn)
    (fun v => contOn_u S.r_C1.cont v) (fun u _ => sub_self u) S.r_centre
    (fun u v _ _ => (hasDerivAt_id u).const_sub v) S.r_C1.deriv_u
    (fun u v hu huv => (r_pos S hu huv).ne') (fun u v hu huv => (S.nu_neg u v hu huv.le).ne)
    (tendsto_const_nhds.div (lim_diag S.nu_C1.cont ha) hn)
  have := centre_neBot ha
  have h3 := tendsto_nhds_unique h1 h2
  rw [div_eq_div_iff hl hn] at h3
  linarith

lemma lim_th (ha : 1 ≤ a) :
    Tendsto (fun p : ℝ × ℝ => th S p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 0) := by
  have h := ((lim_diag S.P_C1.cont ha).div (lim_diag S.lam_C1.cont ha)
    (S.lam_pos a a ha le_rfl).ne').sub (lim_φ_v S ha)
  rw [sub_self] at h
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  exact (th_eq S hp.2).symm

lemma lim_ze (ha : 1 ≤ a) :
    Tendsto (fun p : ℝ × ℝ => ze S p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 0) := by
  have h := ((lim_diag S.W_C1.cont ha).div (lim_diag S.nu_C1.cont ha)
    (S.nu_neg a a ha le_rfl).ne).sub (lim_φ_u S ha)
  rw [sub_self] at h
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  exact (ze_eq S hp.2).symm

lemma cont_th : ContinuousOn (fun p : ℝ × ℝ => th S p.1 p.2) Q :=
  cont_glue (cont_th_o S) (fun a _ => th_diag S a) (fun _ ha => lim_th S ha)

lemma cont_ze : ContinuousOn (fun p : ℝ × ℝ => ze S p.1 p.2) Q :=
  cont_glue (cont_ze_o S) (fun a _ => ze_diag S a) (fun _ ha => lim_ze S ha)

lemma m_nonneg (hu : 1 ≤ u) (huv : u < v) : 0 ≤ S.m u v := by
  have h := le_of_deriv_nonneg (F := fun y => S.m u y) huv.le
    ((contOn_v S.m_cont hu).mono Icc_subset_Ici_self) (fun y hy => m_v S hu hy.1)
    (fun y hy => by
      have h1 := f_pos S hu hy.1
      have h2 := S.lam_pos u y hu hy.1.le
      positivity)
  simp only [S.m_centre u hu] at h
  exact h

lemma f_le_one (hu : 1 ≤ u) (huv : u < v) : f S u v ≤ 1 := by
  have h1 := m_nonneg S hu huv
  have h2 := r_pos S hu huv
  have h3 : 0 ≤ mu S u v := by unfold mu; positivity
  rw [f_eq]
  linarith

/-- `μ → 0` at the centre. -/
lemma lim_mu (ha : 1 ≤ a) :
    Tendsto (fun p : ℝ × ℝ => mu S p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 0) := by
  refine centre_v (F := fun u v => 2 * S.m u v)
    (F' := fun u v => 2 * (1 / 2 * f S u v * S.lam u v * th S u v ^ 2)) (G := S.r) (G' := S.lam)
    (fun u hu => continuousOn_const.mul (contOn_v S.m_cont hu))
    (fun u hu => contOn_v S.r_C1.cont hu)
    (fun u hu => by simp only [S.m_centre u hu, mul_zero]) S.r_centre
    (fun u v hu huv => (m_v S hu huv).const_mul 2) S.r_C1.deriv_v
    (fun u v hu huv => (r_pos S hu huv).ne') (fun u v hu huv => (S.lam_pos u v hu huv.le).ne') ?_
  have h := (lim_th S ha).pow 2
  rw [zero_pow two_ne_zero] at h
  have he : ∀ᶠ p in 𝓝[Qo] ((a, a) : ℝ × ℝ),
      2 * (1 / 2 * f S p.1 p.2 * S.lam p.1 p.2 * th S p.1 p.2 ^ 2) / S.lam p.1 p.2
        = f S p.1 p.2 * th S p.1 p.2 ^ 2 := by
    filter_upwards [self_mem_nhdsWithin] with p hp
    have := (S.lam_pos p.1 p.2 hp.1 hp.2.le).ne'
    field_simp
  refine Tendsto.congr' (EventuallyEq.symm he) ?_
  refine squeeze_zero' ?_ ?_ h
  · filter_upwards [self_mem_nhdsWithin] with p hp
    exact mul_nonneg (f_pos S hp.1 hp.2).le (sq_nonneg _)
  · filter_upwards [self_mem_nhdsWithin] with p hp
    exact mul_le_of_le_one_left (sq_nonneg _) (f_le_one S hp.1 hp.2)

/-- `θ/r → ½ da` at the centre. -/
lemma lim_th_r (ha : 1 ≤ a) :
    Tendsto (fun p : ℝ × ℝ => th S p.1 p.2 / S.r p.1 p.2) (𝓝[Qo] (a, a))
      (𝓝 (da S a a / 2)) := by
  have h := centre_v (F := fun u v => S.r u v * th S u v)
    (F' := fun u v => S.lam u v * (S.r u v * da S u v)) (G := fun u v => S.r u v ^ 2)
    (G' := fun u v => 2 * S.r u v * S.lam u v) (L := da S a a / 2) (a := a)
    (fun u hu => (contOn_v S.r_C1.cont hu).mul (contOn_v (cont_th S) hu))
    (fun u hu => (contOn_v S.r_C1.cont hu).pow 2)
    (fun u hu => by simp only [S.r_centre u hu, zero_mul])
    (fun u hu => by simp only [S.r_centre u hu]; norm_num)
    (fun u v hu huv => by
      have hr := (r_pos S hu huv).ne'
      refine ((S.r_C1.deriv_v u v hu huv).mul (th_v S hu huv)).congr_deriv ?_
      field_simp
      ring)
    (fun u v hu huv => ((S.r_C1.deriv_v u v hu huv).pow 2).congr_deriv (by norm_num))
    (fun u v hu huv => pow_ne_zero 2 (r_pos S hu huv).ne')
    (fun u v hu huv => mul_ne_zero (mul_ne_zero two_ne_zero (r_pos S hu huv).ne')
      (S.lam_pos u v hu huv.le).ne')
    (by
      refine ((lim_diag (cont_da S) ha).div_const 2).congr' ?_
      filter_upwards [self_mem_nhdsWithin] with p hp
      have hr := (r_pos S hp.1 hp.2).ne'
      have hl := (S.lam_pos p.1 p.2 hp.1 hp.2.le).ne'
      field_simp)
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  have hr := (r_pos S hp.1 hp.2).ne'
  field_simp

/-- `ζ/r → ½ db` at the centre (along the ingoing rays). -/
lemma lim_ze_r (ha : 1 ≤ a) :
    Tendsto (fun p : ℝ × ℝ => ze S p.1 p.2 / S.r p.1 p.2) (𝓝[Qo] (a, a))
      (𝓝 (db S a a / 2)) := by
  have h := centre_u (F := fun u v => S.r u v * ze S u v)
    (F' := fun u v => S.nu u v * (S.r u v * db S u v)) (G := fun u v => S.r u v ^ 2)
    (G' := fun u v => 2 * S.r u v * S.nu u v) (L := db S a a / 2) (a := a)
    (fun v => (contOn_u S.r_C1.cont v).mul (contOn_u (cont_ze S) v))
    (fun v => (contOn_u S.r_C1.cont v).pow 2)
    (fun u hu => by simp only [S.r_centre u hu, zero_mul])
    (fun u hu => by simp only [S.r_centre u hu]; norm_num)
    (fun u v hu huv => by
      have hr := (r_pos S hu.le huv).ne'
      refine ((S.r_C1.deriv_u u v hu huv).mul (ze_u S hu huv)).congr_deriv ?_
      field_simp
      ring)
    (fun u v hu huv => ((S.r_C1.deriv_u u v hu huv).pow 2).congr_deriv (by norm_num))
    (fun u v hu huv => pow_ne_zero 2 (r_pos S hu huv).ne')
    (fun u v hu huv => mul_ne_zero (mul_ne_zero two_ne_zero (r_pos S hu huv).ne')
      (S.nu_neg u v hu huv.le).ne)
    (by
      refine ((lim_diag (cont_db S) ha).div_const 2).congr' ?_
      filter_upwards [self_mem_nhdsWithin] with p hp
      have hr := (r_pos S hp.1 hp.2).ne'
      have hl := (S.nu_neg p.1 p.2 hp.1 hp.2.le).ne
      field_simp)
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  have hr := (r_pos S hp.1 hp.2).ne'
  field_simp

/-- `q ζ → 0` at the centre. -/
lemma lim_q_ze (ha : 1 ≤ a) :
    Tendsto (fun p : ℝ × ℝ => q S p.1 p.2 * ze S p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 0) := by
  have h1 := lim_mu S ha
  have h2 : Tendsto (fun p : ℝ × ℝ => f S p.1 p.2) (𝓝[Qo] (a, a)) (𝓝 (1 - 0)) :=
    h1.const_sub 1
  have h3 := (h1.div h2 (by norm_num)).mul (lim_ze_r S ha)
  rw [zero_div, zero_mul] at h3
  refine h3.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  have hr := (r_pos S hp.1 hp.2).ne'
  have hf := (f_pos S hp.1 hp.2).ne'
  simp only [Pi.div_apply]
  rw [q_eq]
  field_simp

/-- `ζ/r → -½ da` at the centre (along the cones). -/
lemma lim_ze_r' (ha : 1 ≤ a) :
    Tendsto (fun p : ℝ × ℝ => ze S p.1 p.2 / S.r p.1 p.2) (𝓝[Qo] (a, a))
      (𝓝 (-(0 + da S a a / 2))) := by
  refine centre_v (F := ze S)
    (F' := fun u v => -S.lam u v * (q S u v * ze S u v + th S u v / S.r u v)) (G := S.r)
    (G' := S.lam) (fun u hu => contOn_v (cont_ze S) hu) (fun u hu => contOn_v S.r_C1.cont hu)
    (fun u _ => ze_diag S u) S.r_centre (fun u v hu huv => ze_v S hu huv) S.r_C1.deriv_v
    (fun u v hu huv => (r_pos S hu huv).ne') (fun u v hu huv => (S.lam_pos u v hu huv.le).ne') ?_
  refine ((lim_q_ze S ha).add (lim_th_r S ha)).neg.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  have hl := (S.lam_pos p.1 p.2 hp.1 hp.2.le).ne'
  field_simp

/-- `db = -da` on the centre. -/
lemma db_diag (ha : 1 ≤ a) : db S a a = - da S a a := by
  have := centre_neBot ha
  have h := tendsto_nhds_unique (lim_ze_r S ha) (lim_ze_r' S ha)
  linarith

/-! #### The structure -/

/-- The internal form of a `C¹` solution. -/
def sol : Sol where
  r := S.r
  lam := S.lam
  nu := S.nu
  m := S.m
  phi := S.φ
  th := th S
  ze := ze S
  da := da S
  db := db S
  dl := dl S
  cont_r := S.r_C1.cont
  cont_lam := S.lam_C1.cont
  cont_nu := S.nu_C1.cont
  cont_m := S.m_cont
  cont_phi := cont_φ S
  cont_th := cont_th S
  cont_ze := cont_ze S
  cont_da := cont_da S
  cont_db := cont_db S
  cont_dl := cont_dl S
  r_diag := S.r_centre
  m_diag := S.m_centre
  th_diag := fun u _ => th_diag S u
  ze_diag := fun u _ => ze_diag S u
  lam_diag := fun _ hu => lam_diag S hu
  db_diag := fun _ hu => db_diag S hu
  lam_pos := S.lam_pos
  nu_neg := S.nu_neg
  f_pos := fun _ _ hu huv => f_pos S hu huv
  r_v := S.r_C1.deriv_v
  lam_v := fun u v hu huv => (S.lam_C1.deriv_v u v hu huv).congr_deriv (by
    have := (S.lam_pos u v hu huv.le).ne'
    unfold dl
    field_simp)
  nu_v := fun u v hu huv => (S.nu_C1.deriv_v u v hu huv).congr_deriv (S.eq_nu u v hu huv)
  m_v := fun _ _ hu huv => m_v S hu huv
  phi_v := fun u v hu huv => (S.hφ_v u v hu huv).congr_deriv (φ_v_eq S hu huv)
  th_v := fun _ _ hu huv => th_v S hu huv
  ze_v := fun _ _ hu huv => ze_v S hu huv
  db_v := fun _ _ hu huv => db_v S hu huv
  r_u := S.r_C1.deriv_u
  lam_u := fun u v hu huv => (S.lam_C1.deriv_u u v hu huv).congr_deriv (S.eq_lam u v hu huv)
  m_u := fun _ _ hu huv => m_u S hu huv
  phi_u := fun u v hu huv => (S.hφ_u u v hu huv).congr_deriv (φ_u_eq S hu huv)
  th_u := fun _ _ hu huv => th_u S hu huv
  ze_u := fun _ _ hu huv => ze_u S hu huv
  da_u := fun _ _ hu huv => da_u S hu huv
  dl_u := fun _ _ hu huv => dl_u S hu huv

end Centre

end LukOh

namespace C1Solution

/-- The internal form of a solution. -/
theorem exists_sol (S : C1Solution) : ∃ T : Sol,
    T.r = S.r ∧ T.m = S.m ∧ T.phi = S.φ ∧ T.lam = S.lam ∧ T.nu = S.nu ∧
    (∀ u v, 1 ≤ u → u < v → T.lam u v * T.al u v = S.P u v) ∧
    (∀ u v, 1 ≤ u → u < v → T.lam u v * T.dl u v = S.lam_v u v) ∧
    (∀ u v, 1 ≤ u → u < v → T.lam u v * T.dl u v * T.al u v + T.lam u v ^ 2 * T.da u v
      = S.P_v u v) ∧
    (∀ u v, 1 < u → u < v → T.nu u v * T.ze u v / T.r u v = S.φ_u u v) ∧
    (∀ u v, 1 ≤ u → u < v → T.lam u v * T.th u v / T.r u v = S.φ_v u v) ∧
    (∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => (S.nu u y)⁻¹ * S.W u y)
      (-(T.lam u v * T.q u v * T.ze u v)) v) ∧
    (∀ u v, 1 < u → u < v → HasDerivAt (fun x => (S.nu x v)⁻¹ * S.W x v)
      (T.nu u v * T.db u v) u) := by
  refine ⟨LukOh.sol S, rfl, rfl, rfl, rfl, rfl, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro u v hu huv
    have hl := (S.lam_pos u v hu huv.le).ne'
    change S.lam u v * (S.φ u v + LukOh.th S u v) = S.P u v
    rw [LukOh.th_eq S huv]
    field_simp
    ring
  · intro u v hu huv
    have hl := (S.lam_pos u v hu huv.le).ne'
    change S.lam u v * (S.lam_v u v / S.lam u v) = S.lam_v u v
    field_simp
  · intro u v hu huv
    have hl := (S.lam_pos u v hu huv.le).ne'
    change S.lam u v * (S.lam_v u v / S.lam u v) * (S.φ u v + LukOh.th S u v) + S.lam u v ^ 2 *
      ((S.P_v u v * S.lam u v - S.P u v * S.lam_v u v) / S.lam u v ^ 3) = S.P_v u v
    rw [LukOh.th_eq S huv]
    field_simp
    ring
  · intro u v hu huv
    exact (LukOh.φ_u_eq S hu huv).symm
  · intro u v hu huv
    exact (LukOh.φ_v_eq S hu huv).symm
  · intro u v hu huv
    have h := LukOh.be_v S hu huv
    simp only [div_eq_inv_mul] at h
    refine h.congr_deriv ?_
    change -S.lam u v * LukOh.q S u v * LukOh.ze S u v =
      -(S.lam u v * LukOh.q S u v * LukOh.ze S u v)
    ring
  · intro u v hu huv
    have h := LukOh.be_u S hu huv
    simp only [div_eq_inv_mul] at h
    exact h

end C1Solution
end ScalarCollapse
