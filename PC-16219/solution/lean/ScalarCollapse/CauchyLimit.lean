import ScalarCollapse.CauchyAux
import ScalarCollapse.CauchyMain
import ScalarCollapse.CauchySigmaU
import ScalarCollapse.FarUniform

/-!
# Limits of complete developments of Cauchy data

`limit_good`: the inequality `∂_v r > 0` of the complete developments gives `∂_v r ≥ 0` for the
limit, on the part `{u ≤ 0}` of its domain. A zero is excluded by the monotonicity of `r ∂_v r` in
`u` (for `u < 0`), by the gap bound (for `u = 0 < v`), and by the equation on the centre. A first
point of `{u ≤ 0}` outside the domain would then contradict the maximality.

`limit_r`: the bounds on `Σ` (`sigma_uniform`) and on the compact parts `-b ≤ u ≤ 0` of the rays
`v = b`, `v = b + 1` hold with the same constants for all complete developments near the limit. So
`far_r_uniform` gives `v ≤ C r(0,v)` with one constant `C`, and this passes to the limit.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

namespace CauchyLimit

/-! ### One complete development -/

/-- A complete development of asymptotically flat data covers `E`, has `∂_v r > 0`, and satisfies
the gap bound where `0 ≤ u < v`. -/
lemma facts (S : CauchyDev) (hc : S.Complete) {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    S.D = E ∧ (∀ u v, (u, v) ∈ E → 0 < S.lam u v) ∧
      ∀ u v, 0 ≤ u → u < v → gStar ≤ 1 - 2 * S.m u v / S.r u v := by
  obtain ⟨hD, hl, ⟨T, h, hT⟩, H⟩ := S.complete_scatters hc.1 hc.2 hω hA
  refine ⟨hD, hl, fun u v hu huv => ?_⟩
  have hv : 0 ≤ v := hu.trans huv.le
  have h1 : h u ∈ Ici (1 : ℝ) := by
    rw [← hT.surj]
    exact ⟨u, hu, rfl⟩
  have h2 : h u < h v := hT.mono hu hv huv
  have h3 := (H T h hT).2.2.2.2 (h u) (h v) h1 h2
  rwa [hT.m_eq u v hu huv.le, hT.r_eq u v hu huv.le] at h3

/-- For `v ≥ s0` a complete development gives a `Far`, with the constants of `SigmaB`. -/
lemma exists_far_of (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {ω K s0 : ℝ} (hs0 : 1 ≤ s0) (hK : 1 ≤ K) (hb : S.SigmaB ω K s0) :
    ∃ T : Far s0, (T.r = S.r ∧ T.lam = S.lam ∧ T.nu = S.nu ∧ T.m = S.m ∧ T.phi = S.φ ∧
      T.th = S.th ∧ T.ze = S.ze ∧ T.da = S.da) ∧ T.OnSigma ω K := by
  have hK0 : 0 < 1 / K := by positivity
  obtain ⟨T, e⟩ := S.exists_far_eqs hD hl hs0 (fun s hs => by
    have := hb.nu_ge s hs
    linarith)
  refine ⟨T, e, ?_⟩
  obtain ⟨e1, e2, e3, e4, e5, e6, e7, e8⟩ := e
  have hal : ∀ s, T.al (-s) s = S.al (-s) s := fun s => by
    unfold Far.al al
    rw [e5, e6]
    rfl
  have hbe : ∀ s, T.be (-s) s = S.be (-s) s := fun s => by
    unfold Far.be be
    rw [e5, e7]
    rfl
  exact {
    hK := hK
    lam_ge := fun s hs => by rw [e2]; exact hb.lam_ge s hs
    lam_le := fun s hs => by rw [e2]; exact hb.lam_le s hs
    nu_ge := fun s hs => by rw [e3]; exact hb.nu_ge s hs
    nu_le := fun s hs => by rw [e3]; exact hb.nu_le s hs
    r_deriv := fun s hs => by
      rw [e1, e2, e3]
      have h := S.r_C1
      rw [hD] at h
      exact h.along (by linarith)
    m_le := fun s hs => by rw [e4]; exact hb.m_le s hs
    kappa_le := fun s hs => by
      unfold Far.f fOf
      rw [e1, e2, e4]
      exact hb.kappa_le s hs
    phi_le := fun s hs => by rw [e5]; exact hb.phi_le s hs
    al_le := fun s hs => by rw [hal]; exact hb.al_le s hs
    be_le := fun s hs => by rw [hbe]; exact hb.be_le s hs
    da_le := fun s hs => by rw [e8]; exact hb.da_le s hs }

/-! ### The limit -/

variable {S : ℝ → CauchyDev} {t0 : ℝ}

/-- Pointwise convergence on the part `{u ≤ 0}` of the domain. -/
lemma tendsto_of (hdep : ContDepAt S t0) {u v : ℝ} (hu : u ≤ 0) (h : (u, v) ∈ (S t0).D) :
    Tendsto (fun t => (S t).r u v) (𝓝[Icc (0 : ℝ) 1] t0) (𝓝 ((S t0).r u v)) ∧
    Tendsto (fun t => (S t).lam u v) (𝓝[Icc (0 : ℝ) 1] t0) (𝓝 ((S t0).lam u v)) ∧
    Tendsto (fun t => (S t).nu u v) (𝓝[Icc (0 : ℝ) 1] t0) (𝓝 ((S t0).nu u v)) ∧
    Tendsto (fun t => (S t).Om u v) (𝓝[Icc (0 : ℝ) 1] t0) (𝓝 ((S t0).Om u v)) := by
  have hE := (S t0).D_sub h
  have key : ∀ ε > 0, ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
      |(S t).r u v - (S t0).r u v| < ε ∧ |(S t).lam u v - (S t0).lam u v| < ε ∧
      |(S t).nu u v - (S t0).nu u v| < ε ∧ |(S t).Om u v - (S t0).Om u v| < ε := by
    intro ε hε
    filter_upwards [hdep.before u v hu h (ε / 2) (by linarith)] with t ht
    obtain ⟨h1, h2, h3, h4, -⟩ := ht.2 u v hE le_rfl le_rfl
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩
  refine ⟨?_, ?_, ?_, ?_⟩ <;> rw [Metric.tendsto_nhds] <;> intro ε hε
  · filter_upwards [key ε hε] with t ht
    rw [Real.dist_eq]; exact ht.1
  · filter_upwards [key ε hε] with t ht
    rw [Real.dist_eq]; exact ht.2.1
  · filter_upwards [key ε hε] with t ht
    rw [Real.dist_eq]; exact ht.2.2.1
  · filter_upwards [key ε hε] with t ht
    rw [Real.dist_eq]; exact ht.2.2.2

/-- (1) `∂_v r ≥ 0` on the part `{u ≤ 0}` of the domain of the limit. -/
lemma lam_nonneg (hdep : ContDepAt S t0)
    (hc : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, ∀ u v, (u, v) ∈ E → 0 < (S s).lam u v)
    {u v : ℝ} (hu : u ≤ 0) (h : (u, v) ∈ (S t0).D) : 0 ≤ (S t0).lam u v :=
  ge_of_tendsto_of_frequently (tendsto_of hdep hu h).2.1
    (hc.mono (fun _ hs => (hs u v ((S t0).D_sub h)).le))

/-- (2) for `u < 0`: `r ∂_v r` is strictly decreasing in `u`, so a zero of `∂_v r` would be
followed by negative values. -/
lemma lam_pos_neg (hdep : ContDepAt S t0)
    (hc : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, ∀ u v, (u, v) ∈ E → 0 < (S s).lam u v)
    {u v : ℝ} (hu : u < 0) (h : (u, v) ∈ (S t0).D) : 0 < (S t0).lam u v := by
  refine lt_of_le_of_ne (lam_nonneg hdep hc hu.le h) (fun h1 => ?_)
  have h0 : 0 ≤ u + v := ((S t0).D_sub h).1
  -- a point `(x, v)` of the domain with `u < x < 0`
  obtain ⟨x, hux, hx0, hx⟩ : ∃ x, u < x ∧ x < 0 ∧ (x, v) ∈ (S t0).D := by
    have h2 : Tendsto (fun x : ℝ => ((x, v) : ℝ × ℝ)) (𝓝[Ioo u 0] u) (𝓝[E] (u, v)) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · exact ((continuous_id.prodMk continuous_const).tendsto u).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with x hx
        exact ⟨by show 0 ≤ x + v; linarith [hx.1], by show x ≤ v; linarith [hx.2]⟩
    have h3 : (𝓝[Ioo u 0] u).NeBot := left_nhdsWithin_Ioo_neBot hu
    obtain ⟨x, hx1, hx2⟩ :=
      ((h2.eventually ((S t0).D_open _ h)).and self_mem_nhdsWithin).exists
    exact ⟨x, hx2.1, hx2.2, hx1⟩
  have hxv : x < v := by linarith
  have hmem : ∀ y ∈ Icc u x, (y, v) ∈ (S t0).D := fun y hy => (S t0).mem_u hx h0 hy
  have h3 := lt_of_deriv_pos (F := fun y => -((S t0).r y v * (S t0).lam y v))
    (F' := fun y => -(-(S t0).Om y v / 4)) hux
    (((S t0).cont_line_u (S t0).r_C1.cont hx h0).mul
      ((S t0).cont_line_u (S t0).lam_C1.cont hx h0)).neg
    (fun y hy => ((S t0).rlam_u (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1])
      (hy.2.trans hxv)).neg)
    (fun y hy => by
      have := (S t0).Om_pos y v (hmem y ⟨hy.1.le, hy.2.le⟩)
      linarith)
  have h4 := mul_nonneg ((S t0).r_pos x v hx hxv).le (lam_nonneg hdep hc hx0.le hx)
  simp only [← h1, mul_zero, neg_zero] at h3
  linarith

/-- (2) for `u = 0`: the gap bound for the complete developments passes to the limit. -/
lemma lam_pos_zero (hdep : ContDepAt S t0)
    (hc : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, (S s).D = E ∧ (∀ u v, (u, v) ∈ E → 0 < (S s).lam u v) ∧
      ∀ u v, 0 ≤ u → u < v → gStar ≤ 1 - 2 * (S s).m u v / (S s).r u v)
    {v : ℝ} (h : (0, v) ∈ (S t0).D) : 0 < (S t0).lam 0 v := by
  refine lt_of_le_of_ne (lam_nonneg hdep (hc.mono (fun _ hs => hs.2.1)) le_rfl h) (fun h1 => ?_)
  have hv : 0 ≤ v := ((S t0).D_sub h).2
  have hO := (S t0).Om_pos 0 v h
  rcases hv.eq_or_lt with h2 | h2
  · -- the centre of `Σ`
    subst h2
    have h3 := (S t0).lam_mul_nu_centre h
    rw [← h1, zero_mul] at h3
    linarith
  · obtain ⟨-, t2, t3, t4⟩ := tendsto_of hdep le_rfl h
    have h3 : gStar * (S t0).Om 0 v ≤ -(4 * (S t0).lam 0 v * (S t0).nu 0 v) := by
      have h4 : 0 ≤ -(4 * (S t0).lam 0 v * (S t0).nu 0 v) - gStar * (S t0).Om 0 v := by
        refine ge_of_tendsto_of_frequently
          ((((t2.const_mul 4).mul t3).neg).sub (t4.const_mul gStar)) (hc.mono (fun s hs => ?_))
        have hs1 : (0, v) ∈ (S s).D := by rw [hs.1]; exact (S t0).D_sub h
        have h5 := hs.2.2 0 v le_rfl h2
        rw [(S s).f_eq ((S s).r_pos 0 v hs1 h2).ne', ← neg_div,
          le_div_iff₀ ((S s).Om_pos 0 v hs1)] at h5
        linarith
      linarith
    have h4 := mul_pos gStar_pos hO
    rw [← h1, mul_zero, zero_mul, neg_zero] at h3
    linarith

/-- (3) The part `{u ≤ 0}` of `E` lies in the domain of the limit. -/
lemma mem_dom (hmax : (S t0).Maximal) (hdep : ContDepAt S t0)
    (hc : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, ∀ u v, (u, v) ∈ E → 0 < (S s).lam u v)
    {u v : ℝ} (hu : u ≤ 0) (h : (u, v) ∈ E) : (u, v) ∈ (S t0).D := by
  by_contra hn
  obtain ⟨u1, v1, hE, hu1, -, hnD, hpast⟩ :=
    exists_first (A := (S t0).D) (fun p hp _ => (S t0).D_open p hp) h hn
  have h0 : 0 ≤ u1 + v1 := hE.1
  have huv : u1 ≤ v1 := hE.2
  rcases huv.eq_or_lt with h' | h'
  · -- the centre of `Σ`
    have h2 : u1 = 0 := by linarith
    have h3 : v1 = 0 := by linarith
    have h4 := (S t0).D_init 0 le_rfl
    rw [neg_zero] at h4
    rw [h2, h3] at hnD
    exact hnD h4
  · exact hnD (hmax.off_centre u1 v1 hE h' (fun x y hxy hx hy hne =>
      ⟨hpast x y hxy hx hy hne,
        lam_nonneg hdep hc (hx.trans (hu1.trans hu)) (hpast x y hxy hx hy hne)⟩))

/-- Bounds on the compact parts `-b ≤ u ≤ 0` of the rays `v = b` and `v = b + 1`. -/
lemma rays (S : CauchyDev) {b : ℝ} (hb : 1 ≤ b) (hg : S.Good 0 (b + 1)) :
    ∃ c0 c' l M : ℝ, 0 < c0 ∧ 0 < c' ∧ 0 < l ∧ ∀ x ∈ Icc (-b) 0, c0 ≤ S.r x (b + 1) ∧
      c' ≤ S.r x (b + 1) - S.r x b ∧ l ≤ S.lam x (b + 1) ∧ S.Om x (b + 1) ≤ M := by
  have hs : -b ≤ 0 := by linarith
  have hG : ∀ x ∈ Icc (-b) 0, ∀ y ∈ Icc b (b + 1), (x, y) ∈ S.D ∧ 0 < S.lam x y :=
    fun x hx y hy => hg x y ⟨by show 0 ≤ x + y; linarith [hx.1, hy.1],
      by show x ≤ y; linarith [hx.2, hy.1]⟩ hx.2 hy.2
  have hb0 : b ∈ Icc b (b + 1) := ⟨le_rfl, by linarith⟩
  have hb1 : b + 1 ∈ Icc b (b + 1) := ⟨by linarith, le_rfl⟩
  have h00 : (0 : ℝ) ∈ Icc (-b) 0 := ⟨hs, le_rfl⟩
  have h1 : (0, b + 1) ∈ S.D := (hG 0 h00 _ hb1).1
  have h2 : (0, b) ∈ S.D := (hG 0 h00 _ hb0).1
  have cr1 := S.cont_line_u S.r_C1.cont h1 (by linarith : (0 : ℝ) ≤ -b + (b + 1))
  have cr0 := S.cont_line_u S.r_C1.cont h2 (by linarith : (0 : ℝ) ≤ -b + b)
  have cl := S.cont_line_u S.lam_C1.cont h1 (by linarith : (0 : ℝ) ≤ -b + (b + 1))
  have cO := S.cont_line_u S.Om_C1.cont h1 (by linarith : (0 : ℝ) ≤ -b + (b + 1))
  obtain ⟨c0, hc0, H0⟩ := FarStep2.exists_pos_le hs cr1 (fun x hx =>
    S.r_pos x (b + 1) (hG x hx _ hb1).1 (by linarith [hx.2]))
  obtain ⟨c', hc', H'⟩ := FarStep2.exists_pos_le hs (cr1.sub cr0) (fun x hx => sub_pos.2
    (lt_of_deriv_pos (F := fun y => S.r x y) (F' := fun y => S.lam x y) (by linarith : b < b + 1)
      (S.cont_line_v S.r_C1.cont (hG x hx _ hb1).1 (by linarith [hx.1]) (by linarith [hx.2]))
      (fun y hy => S.r_C1.deriv_v x y (hG x hx y ⟨hy.1.le, hy.2.le⟩).1 (by linarith [hx.1, hy.1])
        (by linarith [hx.2, hy.1]))
      (fun y hy => (hG x hx y ⟨hy.1.le, hy.2.le⟩).2)))
  obtain ⟨l, hl, Hl⟩ := FarStep2.exists_pos_le hs cl (fun x hx => (hG x hx _ hb1).2)
  obtain ⟨M, HM⟩ := (isCompact_Icc.image_of_continuousOn cO).bddAbove
  exact ⟨c0, c', l, M, hc0, hc', hl, fun x hx => ⟨H0 x hx, H' x hx, Hl x hx, HM ⟨x, hx, rfl⟩⟩⟩

/-- `γ = -ν/f = Ω²/(4λ)`, for the `Far` of a complete development. -/
lemma ga_eq (S : CauchyDev) {a : ℝ} (T : Far a) (e1 : T.r = S.r) (e3 : T.nu = S.nu)
    (e4 : T.m = S.m) {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) (hl : 0 < S.lam u v)
    (hn : S.nu u v < 0) : T.ga u v = S.Om u v / (4 * S.lam u v) := by
  have hO := (S.Om_pos u v h).ne'
  have hl' := hl.ne'
  have hn' := hn.ne
  have hf : T.f u v = -(4 * S.lam u v * S.nu u v / S.Om u v) := by
    unfold Far.f fOf
    rw [e1, e4]
    exact S.f_eq (S.r_pos u v h huv).ne'
  unfold Far.ga
  rw [hf, e3]
  field_simp

end CauchyLimit

open CauchyLimit

/-- (F4), (F5) of `solution.md`, section 8: for a limit of complete solutions the region between
`Σ` and the cone `{u = 0}` lies in the domain, and `∂_v r > 0` there. -/
theorem limit_good (S : ℝ → CauchyDev) {t0 : ℝ} (hmax : (S t0).Maximal) (hdep : ContDepAt S t0)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0)
    (hf : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, (S s).Complete) :
    ∀ v, 0 ≤ v → (S t0).Good 0 v := by
  have hc : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, (S s).D = E ∧
      (∀ u v, (u, v) ∈ E → 0 < (S s).lam u v) ∧
      ∀ u v, 0 ≤ u → u < v → gStar ≤ 1 - 2 * (S s).m u v / (S s).r u v :=
    (hf.and_eventually self_mem_nhdsWithin).mono (fun s hs =>
      facts (S s) hs.1 hω ⟨K, s0, hK, hs0, hA s hs.2⟩)
  have hc' : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, ∀ u v, (u, v) ∈ E → 0 < (S s).lam u v :=
    hc.mono (fun _ hs => hs.2.1)
  intro v _ x y h hx _
  have h1 := mem_dom hmax hdep hc' hx h
  refine ⟨h1, ?_⟩
  rcases hx.lt_or_eq with h2 | h2
  · exact lam_pos_neg hdep hc' h2 h1
  · subst h2
    exact lam_pos_zero hdep hc h1

/-- For a limit of complete solutions `r → ∞` on the cone `{u = 0}`. -/
theorem limit_r (S : ℝ → CauchyDev) {t0 : ℝ} (hmax : (S t0).Maximal) (hdep : ContDepAt S t0)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0)
    (hf : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, (S s).Complete) :
    ∃ b C : ℝ, 1 ≤ C ∧ ∀ v, b ≤ v → v ≤ C * (S t0).r 0 v := by
  have hgood := limit_good S hmax hdep hω hK hs0 hA hf
  obtain ⟨K', hK', hS⟩ := sigma_uniform S hdep hω hK hs0 hA
  obtain ⟨b, hb⟩ : ∃ b, b = s0 + 10 * K' ^ 4 := ⟨_, rfl⟩
  have hK4 : 0 < K' ^ 4 := by positivity
  have hsb : s0 ≤ b := by linarith
  have hb1 : 1 ≤ b := hs0.trans hsb
  have hE0 : ∀ v, 0 ≤ v → ((0, v) : ℝ × ℝ) ∈ E := fun v hv =>
    ⟨by show (0 : ℝ) ≤ 0 + v; linarith, hv⟩
  have hD0 : ∀ v, 0 ≤ v → (0, v) ∈ (S t0).D := fun v hv =>
    (hgood v hv 0 v (hE0 v hv) le_rfl le_rfl).1
  -- the bounds for the limit on the rays `v = b`, `v = b + 1`
  obtain ⟨c0, c', l, M, hc0, hc', hl, H⟩ := rays (S t0) hb1 (hgood (b + 1) (by linarith))
  -- the constant, chosen before the complete developments
  obtain ⟨C, hC, HC⟩ := far_r_uniform (a := s0) (K := K') (c0 := c0 / 2) (c' := c' / 2)
    (G := (M + 1) / (2 * l)) hs0 hK' (by linarith) (by linarith)
  rw [← hb] at HC
  refine ⟨b + 1, C, hC, ?_⟩
  -- the same bounds for the developments near `t0`
  obtain ⟨ε, hε⟩ : ∃ ε, ε = min (min (c0 / 2) (c' / 4)) (min (l / 2) 1) := ⟨_, rfl⟩
  have hε0 : 0 < ε := by
    rw [hε]
    exact lt_min (lt_min (by linarith) (by linarith)) (lt_min (by linarith) one_pos)
  have k1 : ε ≤ c0 / 2 := by rw [hε]; exact (min_le_left _ _).trans (min_le_left _ _)
  have k2 : ε ≤ c' / 4 := by rw [hε]; exact (min_le_left _ _).trans (min_le_right _ _)
  have k3 : ε ≤ l / 2 := by rw [hε]; exact (min_le_right _ _).trans (min_le_left _ _)
  have k4 : ε ≤ 1 := by rw [hε]; exact (min_le_right _ _).trans (min_le_right _ _)
  have hnear := hdep.before 0 (b + 1) le_rfl (hD0 _ (by linarith)) ε hε0
  -- the bound for the complete developments near `t0`
  have hfr : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, ∀ v, b + 1 ≤ v → v ≤ C * (S s).r 0 v := by
    refine (hf.and_eventually ((eventually_mem_nhdsWithin).and (hS.and hnear))).mono ?_
    rintro s ⟨hs1, hs2, hs3, -, hs4⟩
    obtain ⟨hD, hlam, -⟩ := facts (S s) hs1 hω ⟨K, s0, hK, hs0, hA s hs2⟩
    obtain ⟨T, ⟨e1, e2, e3, e4, -⟩, hT⟩ := exists_far_of (S s) hD hlam hs0 hK' hs3
    have HT := HC T ω hT (fun x hx hx0 => ?_)
    · rw [e1] at HT
      exact HT
    have hxE : ((x, b) : ℝ × ℝ) ∈ E :=
      ⟨by show 0 ≤ x + b; linarith, by show x ≤ b; linarith⟩
    have hxE1 : ((x, b + 1) : ℝ × ℝ) ∈ E :=
      ⟨by show 0 ≤ x + (b + 1); linarith, by show x ≤ b + 1; linarith⟩
    obtain ⟨a1, a2, a3, a4⟩ := H x ⟨hx, hx0⟩
    obtain ⟨b1, -⟩ := hs4 x b hxE hx0 (by linarith)
    obtain ⟨d1, d2, -, d4, -⟩ := hs4 x (b + 1) hxE1 hx0 le_rfl
    have b1' := abs_le.1 b1
    have d1' := abs_le.1 d1
    have d2' := abs_le.1 d2
    have d4' := abs_le.1 d4
    have hlx : 0 < (S s).lam x (b + 1) := hlam _ _ hxE1
    have hDx : (x, b + 1) ∈ (S s).D := by rw [hD]; exact hxE1
    have hnx : (S s).nu x (b + 1) < 0 := by
      rw [← e3]
      exact T.nu_neg x (b + 1) (by linarith) (by linarith) (by linarith)
    have hOx := (S s).Om_pos _ _ hDx
    rw [ga_eq (S s) T e1 e3 e4 hDx (by linarith) hlx hnx, e1]
    refine ⟨by linarith [d1'.1], by linarith [d1'.1, b1'.2], ?_⟩
    exact div_le_div₀ (by linarith [d4'.2]) (by linarith [d4'.2]) (by linarith)
      (by linarith [d2'.1])
  -- the limit
  intro v hv
  exact ge_of_tendsto_of_frequently
    ((tendsto_of hdep le_rfl (hD0 v (by linarith))).1.const_mul C) (hfr.mono (fun _ hs => hs v hv))

end CauchyDev

end ScalarCollapse
