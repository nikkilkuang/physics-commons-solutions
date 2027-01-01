import ScalarCollapse.DomCones
import ScalarCollapse.DomExterior
import ScalarCollapse.DomSmall
import ScalarCollapse.Main

/-!
# Families of solutions on domains: the set of complete parameters is open (Proposition 9 (b))
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-- What is used about a family of solutions `T t`, `t ∈ J`, for a set `J` of parameters (`[0,1]`,
or a part of it): the two facts about the initial value problem (`cont`, `dep`), bounds of the data
that do not depend on `t` (`mass`, `data`), `r → ∞` on the initial cone (`r1`), and what has been
proved for the complete members (`gap`: Lemma 1; `cone`: Lemma 5; `tiny`: the decay for
`u → ∞`). -/
structure Fam (J : Set ℝ) (T : ℝ → DSol) (M p R1 v0 : ℝ) : Prop where
  hM : 1 ≤ M
  hp : 1 / 2 < p
  hp1 : p ≤ 7 / 8
  cont : ∀ t ∈ J, (T t).Maximal
  dep : ∀ t0 ∈ J, ∀ u0 v0, (u0, v0) ∈ (T t0).D → ∀ ε > 0,
    ∀ᶠ t in 𝓝[J] t0, (u0, v0) ∈ (T t).D ∧
      ∀ u v, 1 ≤ u → u ≤ u0 → u ≤ v → v ≤ v0 →
        |(T t).r u v - (T t0).r u v| ≤ ε ∧ |(T t).m u v - (T t0).m u v| ≤ ε ∧
          |(T t).da u v - (T t0).da u v| ≤ ε
  mass : ∀ t ∈ J, (T t).MassBdd M
  r1 : ∀ t ∈ J, Tendsto (fun v => (T t).r 1 v) atTop atTop
  data : ∀ t ∈ J, ∀ v, 1 ≤ v → R1 ≤ (T t).r 1 v → (T t).Z 1 v ≤ (T t).r 1 v ^ (-p)
  gap : ∀ t ∈ J, (T t).D = Q → ∀ u v, 1 ≤ u → u < v → gStar ≤ (T t).f u v
  cone : ∀ t ∈ J, (T t).D = Q → ∃ us, 1 ≤ us ∧ us < v0 ∧ 20 * M ≤ (T t).r us v0 ∧
    ∀ v, us < v → (T t).Z us v ≤ 1 / 50
  tiny : ∀ t ∈ J, (T t).D = Q → ∃ u1, 1 ≤ u1 ∧
    Tendsto (fun v => (T t).r u1 v) atTop atTop ∧ ∀ v, u1 < v → (T t).Z u1 v ≤ 1 / 100

namespace DomFam

/-- `f ≥ g` in the form `2m ≤ (1-g) r`. -/
lemma f_ge_iff (S : DSol) {u v g : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) :
    g ≤ S.f u v ↔ 2 * S.m u v ≤ (1 - g) * S.r u v := by
  have hr := S.r_pos h huv
  rw [S.f_eq]
  unfold DSol.mu
  rw [le_sub_comm, div_le_iff₀ hr]

variable {J : Set ℝ} {T : ℝ → DSol} {M p R1 v0 : ℝ}

/-- `Z` depends continuously on the parameter, uniformly on the past of a point. -/
lemma Z_close (H : Fam J T M p R1 v0) {t0 : ℝ} (ht0 : t0 ∈ J) {u2 V : ℝ}
    (h : (u2, V) ∈ (T t0).D) {δ : ℝ} (hδ : 0 < δ) :
    ∀ᶠ t in 𝓝[J] t0, (u2, V) ∈ (T t).D ∧
      ∀ u v, 1 ≤ u → u ≤ u2 → u ≤ v → v ≤ V → |(T t).Z u v - (T t0).Z u v| ≤ δ := by
  obtain ⟨A, hA0, hA⟩ := DSol.bdd_past (T t0).cont_da h
  obtain ⟨R, hR0, hR⟩ := DSol.bdd_past (T t0).cont_r h
  obtain ⟨ε, hε, hε1, hε2⟩ : ∃ ε > 0, ε ≤ 1 ∧ ε * (A + 1 + R) ≤ δ := by
    have h1 : 0 < A + 1 + R := by linarith
    refine ⟨min 1 (δ / (A + 1 + R)), lt_min one_pos (by positivity), min_le_left _ _, ?_⟩
    calc min 1 (δ / (A + 1 + R)) * (A + 1 + R) ≤ δ / (A + 1 + R) * (A + 1 + R) :=
          mul_le_mul_of_nonneg_right (min_le_right _ _) h1.le
      _ = δ := by field_simp
  filter_upwards [H.dep t0 ht0 u2 V h ε hε] with t ht
  obtain ⟨hD, hc⟩ := ht
  refine ⟨hD, fun u v h1 h2 h3 h4 => ?_⟩
  obtain ⟨c1, -, c3⟩ := hc u v h1 h2 h3 h4
  have m1 : (u, v) ∈ (T t).D := (T t).D_past u2 V u v hD h1 h2 h3 h4
  have m0 : (u, v) ∈ (T t0).D := (T t0).D_past u2 V u v h h1 h2 h3 h4
  have e1 := (T t).Z_eq m1
  have e0 := (T t0).Z_eq m0
  have a1 : |(T t).da u v| ≤ A + 1 := by
    have := abs_sub_abs_le_abs_sub ((T t).da u v) ((T t0).da u v)
    have := hA u v h1 h2 h3 h4
    linarith
  have a0 := hR u v h1 h2 h3 h4
  rw [← e1, ← e0]
  refine (abs_abs_sub_abs_le_abs_sub _ _).trans ?_
  have e2 : (T t).r u v * (T t).da u v - (T t0).r u v * (T t0).da u v =
      ((T t).r u v - (T t0).r u v) * (T t).da u v +
        (T t0).r u v * ((T t).da u v - (T t0).da u v) := by ring
  rw [e2]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul]
  have b1 : |(T t).r u v - (T t0).r u v| * |(T t).da u v| ≤ ε * (A + 1) :=
    mul_le_mul c1 a1 (abs_nonneg _) hε.le
  have b2 : |(T t0).r u v| * |(T t).da u v - (T t0).da u v| ≤ R * ε :=
    mul_le_mul a0 c3 (abs_nonneg _) hR0
  nlinarith

/-- Near a complete parameter there is a gap on `{u ≤ u1}`. -/
lemma gap_near (H : Fam J T M p R1 v0) {t0 : ℝ} (ht0 : t0 ∈ J) (hQ : (T t0).D = Q)
    {u1 V ρ : ℝ} (hu1 : 1 ≤ u1) (hV : u1 < V) (hρ : 16 * M ≤ ρ) (hrV : 2 * ρ ≤ (T t0).r u1 V) :
    ∀ᶠ t in 𝓝[J] t0, (u1, V) ∈ (T t).D ∧ ρ ≤ (T t).r u1 V ∧
      (T t).GapTo (gStar / 2) u1 := by
  have hM := H.hM
  have hg0 := gStar_pos
  have hmem : (u1, V) ∈ (T t0).D := by rw [hQ]; exact ⟨hu1, hV.le⟩
  obtain ⟨A, hA0, hA⟩ := DSol.bdd_past (T t0).cont_da hmem
  have hX : 0 < A + 1 := by linarith
  obtain ⟨ε, hε, hε1, hε2⟩ : ∃ ε > 0, ε ≤ 1 ∧ ε ≤ gStar / (6 * (A + 1)) :=
    ⟨min 1 (gStar / (6 * (A + 1))), lt_min one_pos (by positivity), min_le_left _ _,
      min_le_right _ _⟩
  filter_upwards [H.dep t0 ht0 u1 V hmem ε hε, self_mem_nhdsWithin] with t ht htJ
  obtain ⟨hD, hc⟩ := ht
  have hrt : ρ ≤ (T t).r u1 V := by
    have := (abs_le.1 (hc u1 V hu1 le_rfl hV.le le_rfl).1).1
    linarith
  refine ⟨hD, hrt, fun u v huvD hu huv => ?_⟩
  have hu' : 1 ≤ u := (T t).one_le huvD
  rcases le_total v V with hv | hv
  · -- on the past of `(u1, V)`
    have hda : ∀ y, u < y → y ≤ v → |(T t).da u y| ≤ A + 1 := by
      intro y hy1 hy2
      have h1 := (hc u y hu' hu hy1.le (hy2.trans hv)).2.2
      have h2 := hA u y hu' hu hy1.le (hy2.trans hv)
      have := abs_sub_abs_le_abs_sub ((T t).da u y) ((T t0).da u y)
      linarith
    have hr := (T t).r_pos huvD huv
    rcases le_total ((T t).r u v) (1 / (A + 1)) with hs | hs
    · -- near the centre
      have h1 := (T t).mu_le_of_da huvD huv hda
      have h2 : (A + 1) / 2 * (T t).r u v ≤ 1 / 2 := by
        have : (A + 1) * (T t).r u v ≤ 1 := by
          have := mul_le_mul_of_nonneg_left hs hX.le
          rwa [mul_one_div_cancel hX.ne'] at this
        linarith
      have h3 : ((A + 1) / 2 * (T t).r u v) ^ 2 ≤ (1 / 2) ^ 2 :=
        pow_le_pow_left₀ (by positivity) h2 2
      have h4 := gStar_lt_one
      rw [(T t).f_eq]
      norm_num at h3
      linarith
    · -- away from the centre
      obtain ⟨c1, c2, -⟩ := hc u v hu' hu huv.le hv
      have h0D : (u, v) ∈ (T t0).D := by rw [hQ]; exact ⟨hu', huv.le⟩
      have h1 := (f_ge_iff (T t0) h0D huv).1 (H.gap t0 ht0 hQ u v hu' huv)
      rw [f_ge_iff (T t) huvD huv]
      have h2 := (abs_le.1 c1).1
      have h3 := (abs_le.1 c2).2
      have h4 := gStar_lt_one
      have h5 : (1 - gStar) * (T t0).r u v ≤ (1 - gStar) * ((T t).r u v + ε) :=
        mul_le_mul_of_nonneg_left (by linarith) (by linarith)
      have h6 : 3 * ε ≤ gStar / 2 * (T t).r u v := by
        have h7 : gStar / 2 * (1 / (A + 1)) ≤ gStar / 2 * (T t).r u v :=
          mul_le_mul_of_nonneg_left hs (by positivity)
        have h8 : 3 * (gStar / (6 * (A + 1))) = gStar / 2 * (1 / (A + 1)) := by
          field_simp
          norm_num
        linarith
      have h9 : 0 ≤ gStar * ε := by positivity
      nlinarith
  · -- the exterior
    have h1 : ρ ≤ (T t).r u v := by
      have h2 : (T t).r u V ≤ (T t).r u v := (T t).r_le_v huvD (hu.trans hV.le) hv
      have h3 : (T t).r u1 V ≤ (T t).r u V := (T t).r_le_u hD hu' hu
      linarith
    have h2 := H.mass t htJ u v huvD
    have h4 := gStar_lt_one
    rw [f_ge_iff (T t) huvD huv]
    nlinarith

end DomFam

open DomFam

/-- Proposition 9 (b): the set of parameters with a complete solution is open. -/
theorem Fam.isOpen {J : Set ℝ} {T : ℝ → DSol} {M p R1 v0 : ℝ} (H : Fam J T M p R1 v0) {t0 : ℝ}
    (ht0 : t0 ∈ J) (hQ : (T t0).D = Q) :
    ∀ᶠ t in 𝓝[J] t0, (T t).D = Q := by
  have hM := H.hM
  have hg0 := gStar_pos
  have hp0 : 0 < p := by linarith [H.hp]
  obtain ⟨Rb, hRb1, hRb8, hext⟩ := DSol.exterior_uniform (M := M) (R1 := R1) (by linarith) H.hp H.hp1
  obtain ⟨u1, hu1, hrt, hZ1⟩ := H.tiny t0 ht0 hQ
  -- the radius `ρ`
  obtain ⟨ρ, hρ1, hρ2⟩ : ∃ ρ, 2 * Rb ≤ ρ ∧ ∀ x, ρ ≤ x → x ^ (-p) ≤ 1 / 50 := by
    have h2 : ∀ᶠ x : ℝ in atTop, x ^ (-p) < 1 / 50 :=
      (tendsto_rpow_neg_atTop hp0).eventually (gt_mem_nhds (by norm_num))
    obtain ⟨R2, h2⟩ := eventually_atTop.1 h2
    exact ⟨max (2 * Rb) R2, le_max_left _ _, fun x hx => (h2 x ((le_max_right _ _).trans hx)).le⟩
  obtain ⟨V, hrV, hV⟩ := ((hrt.eventually_ge_atTop (2 * ρ)).and (eventually_gt_atTop u1)).exists
  have hmem : (u1, V) ∈ (T t0).D := by rw [hQ]; exact ⟨hu1, hV.le⟩
  filter_upwards [gap_near H ht0 hQ hu1 hV (by linarith) hrV,
    Z_close H ht0 hmem (by norm_num : (0 : ℝ) < 1 / 100), self_mem_nhdsWithin] with t ht1 ht2 htJ
  obtain ⟨hD, hrt, hG⟩ := ht1
  have hcones : (T t).ConesTo u1 :=
    (T t).cones_of_gap (H.cont t htJ) (half_pos hg0) hG ((T t).mem_diag hD)
  have hZext := hext (T t) u1 V (H.mass t htJ) hcones hu1 hV.le (hρ1.trans hrt) (H.data t htJ)
  refine (T t).eq_Q_of_small (H.cont t htJ) hu1 hcones (fun v hv => ?_)
  rcases le_total v V with h | h
  · have h1 := (abs_le.1 (ht2.2 u1 v hu1 le_rfl hv.le h)).2
    have h2 := hZ1 v hv
    linarith
  · have h1 : ρ ≤ (T t).r u1 v :=
      hrt.trans ((T t).r_le_v (hcones u1 v hu1 le_rfl hv.le) hV.le h)
    exact (hZext u1 v hu1 le_rfl hv (by linarith)).trans (hρ2 _ h1)

end ScalarCollapse
