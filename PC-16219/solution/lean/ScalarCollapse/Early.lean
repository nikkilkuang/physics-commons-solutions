import ScalarCollapse.Exterior
import ScalarCollapse.Bounds

/-!
# The early region `{1 ≤ u ≤ U}`
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace Sol

/-- Bounds on `{1 ≤ u ≤ U}` that are used in 6.2 and 6.3. -/
structure Early (S : Sol) (U C : ℝ) : Prop where
  hC : 1 ≤ C
  nu_le : ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → -S.nu u v ≤ C
  lam_ge : ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → 1 ≤ C * S.lam u v
  r_ge : ∀ u v, 1 ≤ u → u ≤ U → U + 1 ≤ v → 1 ≤ C * S.r u v
  th_le : ∀ u v, 1 ≤ u → u ≤ U → U + 1 ≤ v → |S.th u v| ≤ C * S.r u v ^ (-(1 / 2 : ℝ))
  ze_le : ∀ u v, 1 ≤ u → u ≤ U → u < v → |S.ze u v| ≤ C
  q_le : ∀ u v, 1 ≤ u → u ≤ U → U + 1 ≤ v → S.q u v ≤ C * S.r u v ^ (-(2 : ℝ))
  dl_le : ∀ u v, 1 ≤ u → u ≤ U → u < v → |S.dl u v| ≤ C * (1 + S.r u v) ^ (-(3 : ℝ))
  db_le : ∀ u v, 1 ≤ u → u ≤ U → u < v → |S.db u v| ≤ C
  al_le : ∀ u v, 1 ≤ u → u ≤ U → u < v → |S.al u v| ≤ C
  /-- the integrands are bounded near the centre -/
  near : ∀ u v, 1 ≤ u → u ≤ U → u < v → v ≤ U + 1 →
    |S.ze u v| ≤ C * S.r u v ∧ |S.th u v| ≤ C * S.r u v ∧ S.q u v ≤ C

end Sol

/-! ### Auxiliary lemmas

In each of them the constant is nonnegative, so that at the end the sum of all constants can be
taken. -/

section Aux

variable (S : Sol) {g M : ℝ}

/-- A function that is continuous on `Q` is bounded on `{1 ≤ u ≤ U, u ≤ v ≤ W}`. -/
private lemma early_bdd_compact {F : ℝ → ℝ → ℝ}
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) (U W : ℝ) :
    ∃ C, 0 ≤ C ∧ ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → v ≤ W → |F u v| ≤ C := by
  have hcl : IsClosed Q :=
    (isClosed_le continuous_const continuous_fst).inter (isClosed_le continuous_fst continuous_snd)
  have hK : IsCompact (Icc ((1 : ℝ), (1 : ℝ)) (U, W) ∩ Q) := isCompact_Icc.inter_right hcl
  obtain ⟨C, hC⟩ := hK.exists_bound_of_continuousOn (hF.mono inter_subset_right)
  refine ⟨max C 0, le_max_right _ _, fun u v h1 h2 h3 h4 => ?_⟩
  have h5 := hC (u, v) ⟨⟨⟨h1, h1.trans h3⟩, ⟨h2, h4⟩⟩, ⟨h1, h3⟩⟩
  rw [Real.norm_eq_abs] at h5
  exact h5.trans (le_max_left _ _)

/-- The part `{r ≤ ρ}` of the early region lies in `{v ≤ V U ρ}`. -/
private lemma early_v_le (hR : S.RInf) {u v U ρ : ℝ} (hρ : 0 ≤ ρ) (hu : 1 ≤ u) (huU : u ≤ U)
    (huv : u ≤ v) (h : S.r u v ≤ ρ) : v ≤ S.V U ρ :=
  ((S.le_V_iff hR hu huv hρ).2 h).trans (S.V_mono_u hR hu huU hρ)

/-- A function that is continuous on `Q` is bounded on `{1 ≤ u ≤ U, u ≤ v, r ≤ ρ}`. -/
private lemma early_bdd_r (hR : S.RInf) {F : ℝ → ℝ → ℝ}
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) {ρ : ℝ} (hρ : 0 ≤ ρ) (U : ℝ) :
    ∃ C, 0 ≤ C ∧ ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → S.r u v ≤ ρ → |F u v| ≤ C := by
  obtain ⟨C, hC0, hC⟩ := early_bdd_compact hF U (S.V U ρ)
  exact ⟨C, hC0, fun u v h1 h2 h3 h4 => hC u v h1 h2 h3 (early_v_le S hR hρ h1 h2 h3 h4)⟩

/-- Damped equation `F' = -l (k F + s)` with `l, k ≥ 0`: `|F|` grows at most at the rate `l |s|`. -/
private lemma early_damped {F G G' l k s : ℝ → ℝ} {a b : ℝ}
    (hFc : ContinuousOn F (Icc a b)) (hGc : ContinuousOn G (Icc a b))
    (hFd : ∀ y ∈ Ioo a b, HasDerivAt F (-l y * (k y * F y + s y)) y)
    (hGd : ∀ y ∈ Ioo a b, HasDerivAt G (G' y) y)
    (hl : ∀ y ∈ Ioo a b, 0 ≤ l y) (hk : ∀ y ∈ Ioo a b, 0 ≤ k y)
    (hG0 : ∀ y ∈ Ioo a b, 0 ≤ G y) (h0 : |F a| ≤ G a)
    (h : ∀ y ∈ Ioo a b, l y * |s y| ≤ G' y) :
    ∀ y ∈ Icc a b, |F y| ≤ G y := by
  refine abs_barrier hFc hGc hFd hGd h0 ?_ ?_
  · intro y hy hlt
    have h1 : 0 ≤ k y * F y := mul_nonneg (hk y hy) ((hG0 y hy).trans hlt.le)
    have h2 : l y * (-|s y|) ≤ l y * (k y * F y + s y) :=
      mul_le_mul_of_nonneg_left (by linarith [neg_abs_le (s y)]) (hl y hy)
    have h3 := h y hy
    linarith
  · intro y hy hlt
    have h1 : k y * F y ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (hk y hy) (by linarith [hG0 y hy])
    have h2 : l y * (k y * F y + s y) ≤ l y * |s y| :=
      mul_le_mul_of_nonneg_left (by linarith [le_abs_self (s y)]) (hl y hy)
    have h3 := h y hy
    linarith

/-! #### Near the centre -/

/-- Near the centre `θ = O(r)`. -/
private lemma early_near_th {D u v : ℝ} (hu : 1 ≤ u) (huv : u < v)
    (hD : ∀ y, u ≤ y → y ≤ v → |S.da u y| ≤ D) : |S.th u v| ≤ D / 2 * S.r u v := by
  have hr := S.r_pos hu huv
  have c1 : ContinuousOn (fun y => S.r u y) (Icc u v) :=
    (contOn_v S.cont_r hu).mono Icc_subset_Ici_self
  have c2 : ContinuousOn (fun y => S.th u y) (Icc u v) :=
    (contOn_v S.cont_th hu).mono Icc_subset_Ici_self
  have c3 : ContinuousOn (fun y => D / 2 * S.r u y ^ 2) (Icc u v) :=
    continuousOn_const.mul (c1.pow 2)
  have d3 : ∀ y ∈ Ioo u v,
      HasDerivAt (fun y => D / 2 * S.r u y ^ 2) (D * (S.lam u y * S.r u y)) y := fun y hy =>
    (((S.r_v u y hu hy.1).fun_pow 2).const_mul (D / 2)).congr_deriv (by push_cast; ring)
  have h := abs_sub_le_of_deriv_le (F := fun y => S.r u y * S.th u y)
    (F' := fun y => S.lam u y * (S.r u y * S.da u y))
    (G := fun y => D / 2 * S.r u y ^ 2)
    (G' := fun y => D * (S.lam u y * S.r u y)) huv.le
    (c1.mul c2) c3 (fun y hy => S.rth_v hu hy.1) d3
    (fun y hy => by
      have h1 := S.lam_pos u y hu hy.1.le
      have h2 := S.r_pos hu hy.1
      rw [abs_mul, abs_mul, abs_of_pos h1, abs_of_pos h2]
      have h4 := mul_le_mul_of_nonneg_left (hD y hy.1.le hy.2.le) (mul_pos h1 h2).le
      linarith)
  have h5 : |S.r u v * S.th u v| ≤ D / 2 * S.r u v ^ 2 := by simpa [S.r_diag u hu] using h
  rw [abs_mul, abs_of_pos hr] at h5
  have h6 : S.r u v * |S.th u v| ≤ S.r u v * (D / 2 * S.r u v) :=
    h5.trans (le_of_eq (by ring))
  exact le_of_mul_le_mul_left h6 hr

/-- Near the centre `m = O(r³)`. -/
private lemma early_near_m {D u v : ℝ} (hu : 1 ≤ u) (huv : u < v)
    (hth : ∀ y, u < y → y ≤ v → |S.th u y| ≤ D * S.r u y) :
    S.m u v ≤ D ^ 2 / 6 * S.r u v ^ 3 := by
  have c1 : ContinuousOn (fun y => S.r u y) (Icc u v) :=
    (contOn_v S.cont_r hu).mono Icc_subset_Ici_self
  have c2 : ContinuousOn (fun y => S.m u y) (Icc u v) :=
    (contOn_v S.cont_m hu).mono Icc_subset_Ici_self
  have c3 : ContinuousOn (fun y => D ^ 2 / 6 * S.r u y ^ 3 - S.m u y) (Icc u v) :=
    (continuousOn_const.mul (c1.pow 3)).sub c2
  have d3 : ∀ y ∈ Ioo u v, HasDerivAt (fun y => D ^ 2 / 6 * S.r u y ^ 3 - S.m u y)
      (S.lam u y / 2 * (D ^ 2 * S.r u y ^ 2 - S.f u y * S.th u y ^ 2)) y := fun y hy =>
    ((((S.r_v u y hu hy.1).fun_pow 3).const_mul (D ^ 2 / 6)).sub (S.m_v u y hu hy.1)).congr_deriv
      (by unfold Sol.f; push_cast; ring)
  have h := le_of_deriv_nonneg (F := fun y => D ^ 2 / 6 * S.r u y ^ 3 - S.m u y)
    (F' := fun y => S.lam u y / 2 * (D ^ 2 * S.r u y ^ 2 - S.f u y * S.th u y ^ 2)) huv.le
    c3 d3
    (fun y hy => by
      have h1 := S.lam_pos u y hu hy.1.le
      have h2 := S.f_le_one hu hy.1
      have h4 : S.th u y ^ 2 ≤ D ^ 2 * S.r u y ^ 2 := by
        rw [← sq_abs (S.th u y), ← mul_pow]
        exact pow_le_pow_left₀ (abs_nonneg _) (hth y hy.1 hy.2.le) 2
      have h5 : S.f u y * S.th u y ^ 2 ≤ S.th u y ^ 2 := mul_le_of_le_one_left (sq_nonneg _) h2
      exact mul_nonneg (by linarith) (by linarith))
  have h6 : (0 : ℝ) ≤ D ^ 2 / 6 * S.r u v ^ 3 - S.m u v := by
    simpa [S.r_diag u hu, S.m_diag u hu] using h
  linarith

/-- Near the centre `ζ = O(r)`. -/
private lemma early_near_ze {D u v : ℝ} (hu : 1 ≤ u) (huv : u < v) (hD : 0 ≤ D)
    (hth : ∀ y, u < y → y ≤ v → |S.th u y| ≤ D * S.r u y) : |S.ze u v| ≤ D * S.r u v := by
  refine early_damped (F := fun y => S.ze u y) (G := fun y => D * S.r u y)
    (G' := fun y => D * S.lam u y) (l := fun y => S.lam u y) (k := fun y => S.q u y)
    (s := fun y => S.th u y / S.r u y) (a := u) (b := v)
    ((contOn_v S.cont_ze hu).mono Icc_subset_Ici_self)
    ((continuousOn_const.mul (contOn_v S.cont_r hu)).mono Icc_subset_Ici_self)
    (fun y hy => S.ze_v u y hu hy.1)
    (fun y hy => (S.r_v u y hu hy.1).const_mul D)
    (fun y hy => (S.lam_pos u y hu hy.1.le).le)
    (fun y hy => S.q_nonneg hu hy.1)
    (fun y hy => mul_nonneg hD (S.r_pos hu hy.1).le)
    (by simp [S.r_diag u hu, S.ze_diag u hu])
    (fun y hy => ?_) v (right_mem_Icc.2 huv.le)
  have h1 := S.lam_pos u y hu hy.1.le
  have h2 := S.r_pos hu hy.1
  have h3 : |S.th u y / S.r u y| ≤ D := by
    rw [abs_div, abs_of_pos h2, div_le_iff₀ h2]
    exact hth y hy.1 hy.2.le
  have h4 := mul_le_mul_of_nonneg_left h3 h1.le
  linarith

/-! #### Bounds for `q` -/

/-- `q = 2m/(f r²)`. -/
private lemma early_q_eq {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) :
    S.q u v = 2 * S.m u v / (S.f u v * S.r u v ^ 2) := by
  have hr := (S.r_pos hu huv).ne'
  have hf := (S.f_pos' hu huv).ne'
  rw [S.q_eq]
  unfold Sol.mu
  field_simp

private lemma early_q_le {u v B : ℝ} (hg : 0 < g) (hG : S.Gap g) (hu : 1 ≤ u) (huv : u < v)
    (hB : S.m u v ≤ B) : S.q u v ≤ 2 * B / (g * S.r u v ^ 2) := by
  have hr := S.r_pos hu huv
  have hf := hG u v hu huv
  have hm := S.m_nonneg hu huv.le
  rw [early_q_eq S hu huv]
  exact div_le_div₀ (by linarith) (by linarith) (by positivity)
    (mul_le_mul_of_nonneg_right hf (sq_nonneg _))

/-- Field `near`, on `{1 ≤ u ≤ U, u < v ≤ W}`. -/
private lemma early_near (hg : 0 < g) (hG : S.Gap g) (U W : ℝ) :
    ∃ C, 0 ≤ C ∧ ∀ u v, 1 ≤ u → u ≤ U → u < v → v ≤ W →
      |S.ze u v| ≤ C * S.r u v ∧ |S.th u v| ≤ C * S.r u v ∧ S.q u v ≤ C := by
  obtain ⟨D, hD0, hD⟩ := early_bdd_compact S.cont_da U W
  obtain ⟨E, hE0, hE⟩ := early_bdd_compact S.cont_r U W
  have hth : ∀ u v, 1 ≤ u → u ≤ U → u < v → v ≤ W → |S.th u v| ≤ D / 2 * S.r u v :=
    fun u v h1 h2 h3 h4 =>
      early_near_th S h1 h3 (fun y hy1 hy2 => hD u y h1 h2 hy1 (hy2.trans h4))
  have hX : 0 ≤ (D / 2) ^ 2 / 3 / g := by positivity
  refine ⟨D / 2 + (D / 2) ^ 2 / 3 / g * E, by positivity, fun u v h1 h2 h3 h4 => ?_⟩
  have hr := S.r_pos h1 h3
  have hth' : ∀ y, u < y → y ≤ v → |S.th u y| ≤ D / 2 * S.r u y :=
    fun y hy1 hy2 => hth u y h1 h2 hy1 (hy2.trans h4)
  have e1 := early_near_ze S h1 h3 (by positivity) hth'
  have e2 := hth u v h1 h2 h3 h4
  have e3 := early_q_le S hg hG h1 h3 (early_near_m S h1 h3 hth')
  have e4 : S.r u v ≤ E := (le_abs_self _).trans (hE u v h1 h2 h3.le h4)
  have e5 : D / 2 * S.r u v ≤ (D / 2 + (D / 2) ^ 2 / 3 / g * E) * S.r u v :=
    mul_le_mul_of_nonneg_right (by linarith [mul_nonneg hX hE0]) hr.le
  have e6 : 2 * ((D / 2) ^ 2 / 6 * S.r u v ^ 3) / (g * S.r u v ^ 2) =
      (D / 2) ^ 2 / 3 / g * S.r u v := by
    field_simp
    ring
  have e7 := mul_le_mul_of_nonneg_left e4 hX
  refine ⟨e1.trans e5, e2.trans e5, ?_⟩
  rw [e6] at e3
  linarith

/-- `q` is bounded, and `q = O(r⁻²)`. -/
private lemma early_q_bdd (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M) (hR : S.RInf) (U : ℝ) :
    ∃ C, 0 ≤ C ∧ ∀ u v, 1 ≤ u → u ≤ U → u < v →
      S.q u v ≤ C ∧ S.q u v ≤ C * S.r u v ^ (-(2 : ℝ)) := by
  obtain ⟨C, hC0, hC⟩ := early_near S hg hG U (S.V U 1)
  have hM0 : 0 ≤ M := by
    have := hM 1 1 le_rfl le_rfl
    rwa [S.m_diag 1 le_rfl] at this
  have hX : 0 ≤ 2 * M / g := by positivity
  refine ⟨C + 2 * M / g, by positivity, fun u v h1 h2 h3 => ?_⟩
  have hr := S.r_pos h1 h3
  have e1 := early_q_le S hg hG h1 h3 (hM u v h1 h3.le)
  constructor
  · rcases le_total (S.r u v) 1 with h | h
    · have e3 := (hC u v h1 h2 h3 (early_v_le S hR zero_le_one h1 h2 h3.le h)).2.2
      linarith
    · have e3 : 2 * M / (g * S.r u v ^ 2) ≤ 2 * M / g :=
        div_le_div_of_nonneg_left (by positivity) hg
          (le_mul_of_one_le_right hg.le (one_le_pow₀ h))
      linarith
  · have e2 : 2 * M / (g * S.r u v ^ 2) = 2 * M / g * S.r u v ^ (-(2 : ℝ)) := by
      rw [Real.rpow_neg hr.le, Real.rpow_two]
      field_simp
    rw [e2] at e1
    have e3 : 0 ≤ S.r u v ^ (-(2 : ℝ)) := Real.rpow_nonneg hr.le _
    have e4 := mul_nonneg hC0 e3
    linarith

/-! #### Bounds for `ν` and `θ` -/

private lemma early_nu_bdd (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M) (U : ℝ) :
    ∃ C, 0 ≤ C ∧ ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → -S.nu u v ≤ C := by
  obtain ⟨C, hC⟩ := S.ga_bdd hg hG hM U
  refine ⟨max C 0, le_max_right _ _, fun u v hu huU huv => ?_⟩
  have h1 : u < v + 1 := by linarith
  have h2 : S.nu u (v + 1) ≤ S.nu u v := S.nu_anti_v hu huv (by linarith)
  have h3 := S.neg_nu_le_ga hu h1
  have h4 := hC u (v + 1) hu huU h1
  have h5 : -S.nu u v ≤ C := by linarith
  exact h5.trans (le_max_left _ _)

/-- `θ = O(r^{-1/2})` for large `r`, with a nonnegative constant. -/
private lemma early_th_ext {p : ℝ} (hM : S.MassBdd M) (hR : S.RInf) (hp : 1 / 2 < p)
    (hp1 : p ≤ 7 / 8)
    (hdata : ∃ R1, ∀ v, 1 ≤ v → R1 ≤ S.r 1 v → S.Z 1 v ≤ S.r 1 v ^ (-p)) :
    ∃ Rb C : ℝ, 1 ≤ Rb ∧ 0 ≤ C ∧ ∀ u v, 1 ≤ u → u < v → Rb ≤ S.r u v →
      |S.th u v| ≤ C * S.r u v ^ (-(1 / 2 : ℝ)) := by
  obtain ⟨Rb, C, h1, -, h⟩ := exterior_decay S hM hR hp hp1 hdata
  refine ⟨Rb, max C 0, h1, le_max_right _ _, fun u v hu huv hr => ?_⟩
  exact ((h u v hu huv hr).2).trans
    (mul_le_mul_of_nonneg_right (le_max_left _ _) (Real.rpow_nonneg (S.r_pos hu huv).le _))

/-- `θ` is bounded, and `θ = O(r^{-1/2})`, on the whole early region. -/
private lemma early_th_bdd (hR : S.RInf) {Rb C : ℝ} (hRb : 1 ≤ Rb) (hC : 0 ≤ C)
    (hth : ∀ u v, 1 ≤ u → u < v → Rb ≤ S.r u v → |S.th u v| ≤ C * S.r u v ^ (-(1 / 2 : ℝ)))
    (U : ℝ) :
    ∃ C', 0 ≤ C' ∧ ∀ u v, 1 ≤ u → u ≤ U → u < v →
      |S.th u v| ≤ C' ∧ |S.th u v| ≤ C' * S.r u v ^ (-(1 / 2 : ℝ)) := by
  have hRb0 : 0 < Rb := by linarith
  obtain ⟨D, hD0, hD⟩ := early_bdd_r S hR S.cont_th hRb0.le U
  have hX : 0 ≤ D * Rb ^ (1 / 2 : ℝ) := mul_nonneg hD0 (Real.rpow_nonneg hRb0.le _)
  refine ⟨C + D + D * Rb ^ (1 / 2 : ℝ), by positivity, fun u v h1 h2 h3 => ?_⟩
  have hr := S.r_pos h1 h3
  have hrp : 0 ≤ S.r u v ^ (-(1 / 2 : ℝ)) := Real.rpow_nonneg hr.le _
  rcases le_total (S.r u v) Rb with h | h
  · have e1 := hD u v h1 h2 h3.le h
    refine ⟨by linarith, ?_⟩
    have e2 : Rb ^ (-(1 / 2 : ℝ)) ≤ S.r u v ^ (-(1 / 2 : ℝ)) :=
      (Real.rpow_le_rpow_iff_of_neg hRb0 hr (by norm_num)).2 h
    have e3 : D * Rb ^ (1 / 2 : ℝ) * Rb ^ (-(1 / 2 : ℝ)) = D := by
      rw [mul_assoc, ← Real.rpow_add hRb0]
      norm_num
    have e4 := mul_le_mul_of_nonneg_left e2 hX
    have e5 := mul_nonneg (add_nonneg hC hD0) hrp
    rw [e3] at e4
    linarith
  · have e1 := hth u v h1 h3 h
    have e2 : S.r u v ^ (-(1 / 2 : ℝ)) ≤ 1 :=
      Real.rpow_le_one_of_one_le_of_nonpos (hRb.trans h) (by norm_num)
    have e3 := mul_le_mul_of_nonneg_left e2 hC
    have e4 := mul_nonneg (add_nonneg hD0 hX) hrp
    constructor
    · linarith
    · linarith

/-! #### Bounds for `ζ` and `db` along the cones -/

/-- `ζ` is bounded: compactness for `r ≤ Rb`, and damping with `|θ|/r = O(r^{-3/2})` for
`r ≥ Rb`. -/
private lemma early_ze_bdd (hR : S.RInf) {Rb C : ℝ} (hRb : 1 ≤ Rb) (hC : 0 ≤ C)
    (hth : ∀ u v, 1 ≤ u → u < v → Rb ≤ S.r u v → |S.th u v| ≤ C * S.r u v ^ (-(1 / 2 : ℝ)))
    (U : ℝ) :
    ∃ C', 0 ≤ C' ∧ ∀ u v, 1 ≤ u → u ≤ U → u < v → |S.ze u v| ≤ C' := by
  have hRb0 : 0 < Rb := by linarith
  obtain ⟨D, hD0, hD⟩ := early_bdd_r S hR S.cont_ze hRb0.le U
  refine ⟨D + 2 * C, by positivity, fun u v h1 h2 h3 => ?_⟩
  rcases le_total (S.r u v) Rb with h | h
  · exact (hD u v h1 h2 h3.le h).trans (by linarith)
  obtain ⟨a, ha⟩ : ∃ a, a = S.V u Rb := ⟨_, rfl⟩
  have hra : S.r u a = Rb := by rw [ha]; exact S.r_V hR h1 hRb0.le
  have hua : u < a := by rw [ha]; exact S.lt_V hR h1 hRb0
  have hav : a ≤ v := by rw [ha]; exact (S.V_le_iff hR h1 h3.le hRb0.le).2 h
  have hrge : ∀ y ∈ Icc a v, Rb ≤ S.r u y := fun y hy => by
    rw [← hra]; exact S.r_le_v h1 hua.le hy.1
  have hrp : ∀ y ∈ Icc a v, 0 ≤ S.r u y ^ (-(1 / 2 : ℝ)) ∧ S.r u y ^ (-(1 / 2 : ℝ)) ≤ 1 :=
    fun y hy => ⟨Real.rpow_nonneg (hRb0.le.trans (hrge y hy)) _,
      Real.rpow_le_one_of_one_le_of_nonpos (hRb.trans (hrge y hy)) (by norm_num)⟩
  have hGge : ∀ y ∈ Icc a v, D ≤ D + 2 * C - 2 * C * S.r u y ^ (-(1 / 2 : ℝ)) := fun y hy => by
    have := mul_le_mul_of_nonneg_left (hrp y hy).2 hC
    linarith
  have cr : ContinuousOn (fun y => S.r u y) (Icc a v) :=
    (contOn_v S.cont_r h1).mono (fun y hy => hua.le.trans hy.1)
  have cz : ContinuousOn (fun y => S.ze u y) (Icc a v) :=
    (contOn_v S.cont_ze h1).mono (fun y hy => hua.le.trans hy.1)
  have cG : ContinuousOn (fun y => D + 2 * C - 2 * C * S.r u y ^ (-(1 / 2 : ℝ))) (Icc a v) :=
    continuousOn_const.sub (continuousOn_const.mul
      (cr.rpow_const (fun y hy => Or.inl (hRb0.trans_le (hrge y hy)).ne')))
  have dG : ∀ y ∈ Ioo a v, HasDerivAt (fun y => D + 2 * C - 2 * C * S.r u y ^ (-(1 / 2 : ℝ)))
      (C * (S.lam u y * (S.r u y ^ (-(1 / 2 : ℝ)) / S.r u y))) y := fun y hy => by
    have hr0 : S.r u y ≠ 0 := (hRb0.trans_le (hrge y ⟨hy.1.le, hy.2.le⟩)).ne'
    refine ((((S.r_v u y h1 (hua.trans hy.1)).rpow_const (p := -(1 / 2 : ℝ))
      (Or.inl hr0)).const_mul (2 * C)).const_sub (D + 2 * C)).congr_deriv ?_
    rw [Real.rpow_sub_one hr0]
    ring
  have key := early_damped (F := fun y => S.ze u y)
    (l := fun y => S.lam u y) (k := fun y => S.q u y) (s := fun y => S.th u y / S.r u y)
    cz cG (fun y hy => S.ze_v u y h1 (hua.trans hy.1)) dG
    (fun y hy => (S.lam_pos u y h1 (hua.trans hy.1).le).le)
    (fun y hy => S.q_nonneg h1 (hua.trans hy.1))
    (fun y hy => hD0.trans (hGge y ⟨hy.1.le, hy.2.le⟩))
    ((hD u a h1 h2 hua.le hra.le).trans (hGge a (left_mem_Icc.2 hav)))
    (fun y hy => by
      have hy' : y ∈ Icc a v := ⟨hy.1.le, hy.2.le⟩
      have hr0 : 0 < S.r u y := hRb0.trans_le (hrge y hy')
      have hl := S.lam_pos u y h1 (hua.trans hy.1).le
      have e1 : |S.th u y / S.r u y| ≤ C * S.r u y ^ (-(1 / 2 : ℝ)) / S.r u y := by
        rw [abs_div, abs_of_pos hr0]
        exact div_le_div_of_nonneg_right (hth u y h1 (hua.trans hy.1) (hrge y hy')) hr0.le
      have e2 := mul_le_mul_of_nonneg_left e1 hl.le
      refine e2.trans (le_of_eq ?_)
      ring) v (right_mem_Icc.2 hav)
  have e1 := mul_nonneg hC (hrp v (right_mem_Icc.2 hav)).1
  have e2 : |S.ze u v| ≤ D + 2 * C - 2 * C * S.r u v ^ (-(1 / 2 : ℝ)) := key
  linarith

/-- `db` is bounded: compactness for `r ≤ Rb`, and damping with the source `O(r⁻²)` for
`r ≥ Rb`. -/
private lemma early_db_bdd (hg : 0 < g) (hG : S.Gap g) (hR : S.RInf) {U E : ℝ} (hE0 : 0 ≤ E)
    (hE : ∀ u v, 1 ≤ u → u ≤ U → u < v → |S.ze u v| ≤ E) :
    ∃ C', 0 ≤ C' ∧ ∀ u v, 1 ≤ u → u ≤ U → u < v → |S.db u v| ≤ C' := by
  obtain ⟨D, hD0, hD⟩ := early_bdd_r S hR S.cont_db zero_le_one U
  obtain ⟨K, hK⟩ : ∃ K, K = E * (E ^ 2 + 3) / g := ⟨_, rfl⟩
  have hK0 : 0 ≤ K := by rw [hK]; positivity
  refine ⟨D + K, by positivity, fun u v h1 h2 h3 => ?_⟩
  rcases le_total (S.r u v) 1 with h | h
  · exact (hD u v h1 h2 h3.le h).trans (by linarith)
  obtain ⟨a, ha⟩ : ∃ a, a = S.V u 1 := ⟨_, rfl⟩
  have hra : S.r u a = 1 := by rw [ha]; exact S.r_V hR h1 zero_le_one
  have hua : u < a := by rw [ha]; exact S.lt_V hR h1 one_pos
  have hav : a ≤ v := by rw [ha]; exact (S.V_le_iff hR h1 h3.le zero_le_one).2 h
  have hrge : ∀ y ∈ Icc a v, 1 ≤ S.r u y := fun y hy => by
    rw [← hra]; exact S.r_le_v h1 hua.le hy.1
  have hrinv : ∀ y ∈ Icc a v, 0 ≤ (S.r u y)⁻¹ ∧ (S.r u y)⁻¹ ≤ 1 := fun y hy =>
    ⟨inv_nonneg.2 (zero_le_one.trans (hrge y hy)), inv_le_one_of_one_le₀ (hrge y hy)⟩
  have hGge : ∀ y ∈ Icc a v, D ≤ D + K - K * (S.r u y)⁻¹ := fun y hy => by
    have := mul_le_mul_of_nonneg_left (hrinv y hy).2 hK0
    linarith
  have cr : ContinuousOn (fun y => S.r u y) (Icc a v) :=
    (contOn_v S.cont_r h1).mono (fun y hy => hua.le.trans hy.1)
  have cz : ContinuousOn (fun y => S.db u y) (Icc a v) :=
    (contOn_v S.cont_db h1).mono (fun y hy => hua.le.trans hy.1)
  have cG : ContinuousOn (fun y => D + K - K * (S.r u y)⁻¹) (Icc a v) :=
    continuousOn_const.sub (continuousOn_const.mul
      (cr.inv₀ (fun y hy => (one_pos.trans_le (hrge y hy)).ne')))
  have dG : ∀ y ∈ Ioo a v, HasDerivAt (fun y => D + K - K * (S.r u y)⁻¹)
      (S.lam u y * (K / S.r u y ^ 2)) y := fun y hy => by
    have hr0 : S.r u y ≠ 0 := (one_pos.trans_le (hrge y ⟨hy.1.le, hy.2.le⟩)).ne'
    refine ((((S.r_v u y h1 (hua.trans hy.1)).fun_inv hr0).const_mul K).const_sub
      (D + K)).congr_deriv ?_
    ring
  have key := early_damped (F := fun y => S.db u y)
    (l := fun y => S.lam u y) (k := fun y => 2 * S.q u y)
    (s := fun y => S.ze u y * (S.ze u y ^ 2 - 3 * S.mu u y) / (S.f u y * S.r u y ^ 2))
    cz cG (fun y hy => S.db_v u y h1 (hua.trans hy.1)) dG
    (fun y hy => (S.lam_pos u y h1 (hua.trans hy.1).le).le)
    (fun y hy => mul_nonneg zero_le_two (S.q_nonneg h1 (hua.trans hy.1)))
    (fun y hy => hD0.trans (hGge y ⟨hy.1.le, hy.2.le⟩))
    ((hD u a h1 h2 hua.le hra.le).trans (hGge a (left_mem_Icc.2 hav)))
    (fun y hy => by
      have hy' : y ∈ Icc a v := ⟨hy.1.le, hy.2.le⟩
      have huy := hua.trans hy.1
      have hr0 : 0 < S.r u y := one_pos.trans_le (hrge y hy')
      have hl := S.lam_pos u y h1 huy.le
      have hf := hG u y h1 huy
      have hf0 := S.f_pos' h1 huy
      have hz := hE u y h1 h2 huy
      have hm0 := S.mu_nonneg h1 huy.le
      have hm1 := S.mu_lt_one h1 huy
      have hz2 : S.ze u y ^ 2 ≤ E ^ 2 := by
        rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) hz 2
      have e1 : |S.ze u y ^ 2 - 3 * S.mu u y| ≤ E ^ 2 + 3 := by
        rw [abs_le]
        constructor <;> nlinarith [sq_nonneg (S.ze u y), sq_nonneg E]
      have e2 : |S.ze u y * (S.ze u y ^ 2 - 3 * S.mu u y) / (S.f u y * S.r u y ^ 2)| ≤
          K / S.r u y ^ 2 := by
        rw [abs_div, abs_mul, abs_of_pos (mul_pos hf0 (pow_pos hr0 2))]
        have e3 : E * (E ^ 2 + 3) / (g * S.r u y ^ 2) = K / S.r u y ^ 2 := by
          rw [hK, div_div]
        rw [← e3]
        exact div_le_div₀ (by positivity)
          (mul_le_mul hz e1 (abs_nonneg _) hE0) (by positivity)
          (mul_le_mul_of_nonneg_right hf (sq_nonneg _))
      exact mul_le_mul_of_nonneg_left e2 hl.le) v (right_mem_Icc.2 hav)
  have e1 := mul_nonneg hK0 (hrinv v (right_mem_Icc.2 hav)).1
  have e2 : |S.db u v| ≤ D + K - K * (S.r u v)⁻¹ := key
  linarith

/-! #### Bounds along the ingoing rays -/

/-- `dl` vanishes on the first cone, because `λ(1,·)` is constant. -/
private lemma early_dl_one (hlam1 : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {v : ℝ} (hv : 1 < v) :
    S.dl 1 v = 0 := by
  have h1 := S.lam_v 1 v le_rfl hv
  have h2 : (fun y => S.lam 1 y) =ᶠ[𝓝 v] fun _ => (1 / 2 : ℝ) := by
    filter_upwards [Ioi_mem_nhds hv] with y hy
    exact hlam1 y (le_of_lt hy)
  have h3 : HasDerivAt (fun y => S.lam 1 y) 0 v :=
    (hasDerivAt_const v (1 / 2 : ℝ)).congr_of_eventuallyEq h2
  have h4 := h1.unique h3
  rcases mul_eq_zero.1 h4 with h | h
  · exact absurd h (S.lam_pos 1 v le_rfl hv.le).ne'
  · exact h

/-- The right-hand side of the equation for `∂_u dl` is `O(r⁻³)` for large `r`. -/
private lemma early_dl_rate (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M) (hM0 : 0 ≤ M)
    {C N x v : ℝ} (hN0 : 0 ≤ N) (hx : 1 ≤ x) (hxv : x < v) (hl : S.lam x v ≤ 1 / 2)
    (hn : -S.nu x v ≤ N) (ht : |S.th x v| ≤ C * S.r x v ^ (-(1 / 2 : ℝ))) :
    |S.lam x v * S.nu x v / (S.r x v ^ 2 * S.f x v) * (S.th x v ^ 2 - 2 * S.mu x v)| ≤
      1 / 2 * N * (C ^ 2 + 4 * M) / g / S.r x v ^ 3 := by
  have hr0 : 0 < S.r x v := S.r_pos hx hxv
  have hl0 := S.lam_pos x v hx hxv.le
  have hn0 := S.nu_neg x v hx hxv.le
  have hf := hG x v hx hxv
  have hf0 := S.f_pos' hx hxv
  have hmu0 := S.mu_nonneg hx hxv.le
  have hmu1 : S.mu x v ≤ 2 * M / S.r x v :=
    div_le_div_of_nonneg_right (by linarith [hM x v hx hxv.le]) hr0.le
  have ht2 : S.th x v ^ 2 ≤ C ^ 2 / S.r x v := by
    have e1 : S.th x v ^ 2 ≤ (C * S.r x v ^ (-(1 / 2 : ℝ))) ^ 2 := by
      rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) ht 2
    have e2 : (S.r x v ^ (-(1 / 2 : ℝ))) ^ 2 = (S.r x v)⁻¹ := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul hr0.le, ← Real.rpow_neg_one]
      norm_num
    rw [mul_pow, e2] at e1
    exact e1.trans (le_of_eq (div_eq_mul_inv _ _).symm)
  have e3 : |S.th x v ^ 2 - 2 * S.mu x v| ≤ (C ^ 2 + 4 * M) / S.r x v := by
    have e4 : (C ^ 2 + 4 * M) / S.r x v = C ^ 2 / S.r x v + 2 * (2 * M / S.r x v) := by ring
    have e5 : 0 ≤ C ^ 2 / S.r x v := by positivity
    have e6 : 0 ≤ 2 * M / S.r x v := by positivity
    rw [e4, abs_le]
    constructor <;> linarith [sq_nonneg (S.th x v)]
  have e7 : |S.lam x v * S.nu x v / (S.r x v ^ 2 * S.f x v)| ≤
      1 / 2 * N / (S.r x v ^ 2 * g) := by
    rw [abs_div, abs_mul, abs_of_pos hl0, abs_of_neg hn0,
      abs_of_pos (mul_pos (pow_pos hr0 2) hf0)]
    exact div_le_div₀ (by positivity) (mul_le_mul hl hn (by linarith) (by norm_num))
      (by positivity) (mul_le_mul_of_nonneg_left hf (sq_nonneg _))
  have e8 : 1 / 2 * N / (S.r x v ^ 2 * g) * ((C ^ 2 + 4 * M) / S.r x v) =
      1 / 2 * N * (C ^ 2 + 4 * M) / g / S.r x v ^ 3 := by
    field_simp
  rw [abs_mul, ← e8]
  exact mul_le_mul e7 e3 (abs_nonneg _) (by positivity)

/-- For `r(u,v) ≥ Rb`: integrate along the ray from `(1,v)` to `(u,v)`, which stays in
`r ≥ r(u,v)`. -/
private lemma early_dl_ray (hlam1 : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {K u v : ℝ} (hK0 : 0 ≤ K)
    (h1 : 1 ≤ u) (h3 : u < v)
    (hrate : ∀ x, 1 < x → x < u →
      |S.lam x v * S.nu x v / (S.r x v ^ 2 * S.f x v) * (S.th x v ^ 2 - 2 * S.mu x v)| ≤
        K / S.r x v ^ 3) :
    |S.dl u v| ≤ K / S.r u v ^ 3 * (u - 1) := by
  have hr := S.r_pos h1 h3
  have hv : 1 < v := lt_of_le_of_lt h1 h3
  have c1 : ContinuousOn (fun x => S.dl x v) (Icc 1 u) :=
    (contOn_u S.cont_dl v).mono (Icc_subset_Icc_right h3.le)
  have c2 : ContinuousOn (fun x => K / S.r u v ^ 3 * x) (Icc 1 u) :=
    continuousOn_const.mul continuousOn_id
  have d1 : ∀ x ∈ Ioo 1 u, HasDerivAt (fun x => S.dl x v)
      (S.lam x v * S.nu x v / (S.r x v ^ 2 * S.f x v) * (S.th x v ^ 2 - 2 * S.mu x v)) x :=
    fun x hx => S.dl_u x v hx.1 (hx.2.trans h3)
  have d2 : ∀ x ∈ Ioo 1 u, HasDerivAt (fun x => K / S.r u v ^ 3 * x) (K / S.r u v ^ 3) x :=
    fun x _ => ((hasDerivAt_id x).const_mul (K / S.r u v ^ 3)).congr_deriv (mul_one _)
  have key := abs_sub_le_of_deriv_le h1 c1 c2 d1 d2 (fun x hx =>
    (hrate x hx.1 hx.2).trans (div_le_div_of_nonneg_left hK0 (pow_pos hr 3)
      (pow_le_pow_left₀ hr.le (S.r_le_u hx.1.le hx.2.le h3.le) 3)))
  rw [early_dl_one S hlam1 hv, sub_zero] at key
  linarith

/-- `dl = O((1+r)⁻³)`. -/
private lemma early_dl_bdd (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M) (hR : S.RInf)
    (hlam1 : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {Rb C N U : ℝ} (hRb : 1 ≤ Rb)
    (hth : ∀ u v, 1 ≤ u → u < v → Rb ≤ S.r u v → |S.th u v| ≤ C * S.r u v ^ (-(1 / 2 : ℝ)))
    (hU : 1 ≤ U) (hN0 : 0 ≤ N) (hN : ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → -S.nu u v ≤ N) :
    ∃ C', 0 ≤ C' ∧ ∀ u v, 1 ≤ u → u ≤ U → u < v →
      |S.dl u v| ≤ C' * (1 + S.r u v) ^ (-(3 : ℝ)) := by
  have hRb0 : 0 < Rb := by linarith
  have hM0 : 0 ≤ M := by
    have := hM 1 1 le_rfl le_rfl
    rwa [S.m_diag 1 le_rfl] at this
  obtain ⟨D, hD0, hD⟩ := early_bdd_r S hR S.cont_dl hRb0.le U
  obtain ⟨K, hK⟩ : ∃ K, K = 1 / 2 * N * (C ^ 2 + 4 * M) / g := ⟨_, rfl⟩
  have hK0 : 0 ≤ K := by rw [hK]; positivity
  have hU0 : 0 ≤ U - 1 := by linarith
  refine ⟨D * (1 + Rb) ^ 3 + 8 * (K * (U - 1)), by positivity, fun u v h1 h2 h3 => ?_⟩
  have hr := S.r_pos h1 h3
  have hpow : (1 + S.r u v) ^ (-(3 : ℝ)) = ((1 + S.r u v) ^ 3)⁻¹ := by
    rw [Real.rpow_neg (by linarith)]
    congr 1
    exact_mod_cast Real.rpow_natCast (1 + S.r u v) 3
  have hX : 0 < (1 + S.r u v) ^ 3 := by positivity
  rw [hpow, ← div_eq_mul_inv, le_div_iff₀ hX]
  rcases le_total (S.r u v) Rb with h | h
  · have e1 := hD u v h1 h2 h3.le h
    have e2 : (1 + S.r u v) ^ 3 ≤ (1 + Rb) ^ 3 := pow_le_pow_left₀ (by linarith) (by linarith) 3
    have e3 := mul_le_mul e1 e2 hX.le hD0
    have e4 : 0 ≤ 8 * (K * (U - 1)) := by positivity
    linarith
  · have hv : 1 < v := lt_of_le_of_lt h1 h3
    have e1 := early_dl_ray S hlam1 hK0 h1 h3 (fun x hx1 hx2 => by
      have hxv := hx2.trans h3
      have hl1 : S.lam x v ≤ 1 / 2 := by
        rw [← hlam1 v hv.le]; exact S.lam_anti_u le_rfl hx1.le hxv.le
      rw [hK]
      exact early_dl_rate S hg hG hM hM0 hN0 hx1.le hxv hl1 (hN x v hx1.le (hx2.le.trans h2) hxv.le)
        (hth x v hx1.le hxv (h.trans (S.r_le_u hx1.le hx2.le h3.le))))
    have e2 : K / S.r u v ^ 3 * (u - 1) ≤ K / S.r u v ^ 3 * (U - 1) :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    have e3 : (1 + S.r u v) ^ 3 ≤ (2 * S.r u v) ^ 3 :=
      pow_le_pow_left₀ (by linarith) (by linarith) 3
    have e4 := mul_le_mul (e1.trans e2) e3 hX.le (by positivity)
    have e5 : K / S.r u v ^ 3 * (U - 1) * (2 * S.r u v) ^ 3 = 8 * (K * (U - 1)) := by
      field_simp
      ring
    rw [e5] at e4
    have e6 : 0 ≤ D * (1 + Rb) ^ 3 := by positivity
    linarith

/-- `α` is bounded. -/
private lemma early_al_bdd {U N K T C0 : ℝ} (hU : 1 ≤ U) (hK0 : 0 ≤ K) (hT0 : 0 ≤ T)
    (hN0 : 0 ≤ N) (hN : ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → -S.nu u v ≤ N)
    (hK : ∀ u v, 1 ≤ u → u ≤ U → u < v → S.q u v ≤ K)
    (hT : ∀ u v, 1 ≤ u → u ≤ U → u < v → |S.th u v| ≤ T)
    (hal1 : ∀ v, 1 < v → |S.al 1 v| ≤ C0) :
    ∃ C', 0 ≤ C' ∧ ∀ u v, 1 ≤ u → u ≤ U → u < v → |S.al u v| ≤ C' := by
  have hU0 : 0 ≤ U - 1 := by linarith
  have hC0 : 0 ≤ C0 := (abs_nonneg _).trans (hal1 2 one_lt_two)
  refine ⟨C0 + N * K * T * (U - 1), by positivity, fun u v h1 h2 h3 => ?_⟩
  have hv : 1 < v := lt_of_le_of_lt h1 h3
  have c1 : ContinuousOn (fun x => S.phi x v) (Icc 1 u) :=
    (contOn_u' S.cont_phi v).mono (fun x hx => ⟨hx.1, hx.2.trans_lt h3⟩)
  have c2 : ContinuousOn (fun x => S.th x v) (Icc 1 u) :=
    (contOn_u S.cont_th v).mono (Icc_subset_Icc_right h3.le)
  have key := abs_sub_le_of_deriv_le (F := fun x => S.al x v)
    (F' := fun x => -S.nu x v * S.q x v * S.th x v)
    (G := fun x => N * K * T * x) (G' := fun _ => N * K * T) h1 (c1.add c2)
    (continuousOn_const.mul continuousOn_id)
    (fun x hx => S.al_u hx.1 (hx.2.trans h3))
    (fun x _ => ((hasDerivAt_id x).const_mul (N * K * T)).congr_deriv (mul_one _))
    (fun x hx => by
      have hxv := hx.2.trans h3
      have hxU := hx.2.le.trans h2
      have hn0 := S.nu_neg x v hx.1.le hxv.le
      have hq0 := S.q_nonneg hx.1.le hxv
      rw [abs_mul, abs_mul, abs_of_pos (by linarith : 0 < -S.nu x v), abs_of_nonneg hq0]
      exact mul_le_mul (mul_le_mul (hN x v hx.1.le hxU hxv.le) (hK x v hx.1.le hxU hxv) hq0 hN0)
        (hT x v hx.1.le hxU hxv) (abs_nonneg _) (mul_nonneg hN0 hK0))
  have e1 : |S.al u v - S.al 1 v| ≤ N * K * T * u - N * K * T * 1 := key
  have e2 : N * K * T * (u - 1) ≤ N * K * T * (U - 1) :=
    mul_le_mul_of_nonneg_left (by linarith) (by positivity)
  have e3 := hal1 v hv
  have e4 : |S.al u v| ≤ |S.al 1 v| + |S.al u v - S.al 1 v| := by
    have := abs_add_le (S.al 1 v) (S.al u v - S.al 1 v)
    rwa [add_sub_cancel] at this
  linarith

/-- `λ` is bounded from below. -/
private lemma early_lam_lower (hlam1 : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {U N K : ℝ}
    (hK0 : 0 ≤ K) (hN0 : 0 ≤ N)
    (hN : ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → -S.nu u v ≤ N)
    (hK : ∀ u v, 1 ≤ u → u ≤ U → u < v → S.q u v ≤ K) :
    ∃ C', 0 ≤ C' ∧ ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → 1 ≤ C' * S.lam u v := by
  refine ⟨2 * Real.exp (K * N * (U - 1)), by positivity, fun u v h1 h2 h3 => ?_⟩
  have hl := S.lam_pos u v h1 h3
  have c1 : ContinuousOn (fun x => Real.log (S.lam x v)) (Icc 1 u) :=
    ((contOn_u S.cont_lam v).mono (Icc_subset_Icc_right h3)).log
      (fun x hx => (S.lam_pos x v hx.1 (hx.2.trans h3)).ne')
  have key := abs_sub_le_of_deriv_le (F := fun x => Real.log (S.lam x v))
    (F' := fun x => S.q x v * S.nu x v)
    (G := fun x => K * N * x) (G' := fun _ => K * N) h1 c1
    (continuousOn_const.mul continuousOn_id)
    (fun x hx => S.log_lam_u hx.1 (hx.2.trans_le h3))
    (fun x _ => ((hasDerivAt_id x).const_mul (K * N)).congr_deriv (mul_one _))
    (fun x hx => by
      have hxv := hx.2.trans_le h3
      have hxU := hx.2.le.trans h2
      have hn0 := S.nu_neg x v hx.1.le hxv.le
      have hq0 := S.q_nonneg hx.1.le hxv
      rw [abs_mul, abs_of_nonneg hq0, abs_of_neg hn0]
      exact mul_le_mul (hK x v hx.1.le hxU hxv) (hN x v hx.1.le hxU hxv.le) (by linarith) hK0)
  have e1 : |Real.log (S.lam u v) - Real.log (S.lam 1 v)| ≤ K * N * u - K * N * 1 := key
  rw [hlam1 v (h1.trans h3)] at e1
  have e2 : K * N * (u - 1) ≤ K * N * (U - 1) :=
    mul_le_mul_of_nonneg_left (by linarith) (by positivity)
  have e3 := (abs_le.1 e1).1
  have e4 : Real.log (1 / 2) - K * N * (U - 1) ≤ Real.log (S.lam u v) := by linarith
  have e5 := Real.exp_le_exp.2 e4
  rw [Real.exp_log hl, Real.exp_sub, Real.exp_log (by norm_num)] at e5
  have hE := Real.exp_pos (K * N * (U - 1))
  rw [div_le_iff₀ hE] at e5
  linarith

/-- `r` is bounded from below on `{v ≥ U + 1}`. -/
private lemma early_r_lower {U : ℝ} (hU : 1 ≤ U) :
    ∃ C', 0 ≤ C' ∧ ∀ u v, 1 ≤ u → u ≤ U → U + 1 ≤ v → 1 ≤ C' * S.r u v := by
  have h0 : 0 < S.r U (U + 1) := S.r_pos hU (by linarith)
  refine ⟨(S.r U (U + 1))⁻¹, by positivity, fun u v h1 h2 h3 => ?_⟩
  have e1 : S.r U v ≤ S.r u v := S.r_le_u h1 h2 (by linarith)
  have e2 : S.r U (U + 1) ≤ S.r U v := S.r_le_v hU (by linarith) h3
  rw [← div_eq_inv_mul, le_div_iff₀ h0]
  linarith

end Aux

theorem early_pack (S : Sol) {g M p : ℝ} (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M)
    (hR : S.RInf) (hp : 1 / 2 < p) (hp1 : p ≤ 7 / 8)
    (hdata : ∃ R1, ∀ v, 1 ≤ v → R1 ≤ S.r 1 v → S.Z 1 v ≤ S.r 1 v ^ (-p))
    (hlam1 : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) (hal1 : ∃ C0, ∀ v, 1 < v → |S.al 1 v| ≤ C0)
    {U : ℝ} (hU : 1 ≤ U) : ∃ C, S.Early U C := by
  obtain ⟨Rb, C0, hRb, hC0, hthe⟩ := early_th_ext S hM hR hp hp1 hdata
  obtain ⟨T, hT0, hT⟩ := early_th_bdd S hR hRb hC0 hthe U
  obtain ⟨N, hN0, hN⟩ := early_nu_bdd S hg hG hM U
  obtain ⟨K, hK0, hK⟩ := early_q_bdd S hg hG hM hR U
  obtain ⟨E, hE0, hE⟩ := early_ze_bdd S hR hRb hC0 hthe U
  obtain ⟨B, hB0, hB⟩ := early_db_bdd S hg hG hR hE0 hE
  obtain ⟨L, hL0, hL⟩ := early_dl_bdd S hg hG hM hR hlam1 hRb hthe hU hN0 hN
  obtain ⟨CA, hCA⟩ := hal1
  obtain ⟨A, hA0, hA⟩ := early_al_bdd S hU hK0 hT0 hN0 hN (fun u v h1 h2 h3 => (hK u v h1 h2 h3).1)
    (fun u v h1 h2 h3 => (hT u v h1 h2 h3).1) hCA
  obtain ⟨P, hP0, hP⟩ := early_lam_lower S hlam1 hK0 hN0 hN
    (fun u v h1 h2 h3 => (hK u v h1 h2 h3).1)
  obtain ⟨X, hX0, hX⟩ := early_r_lower S hU
  obtain ⟨Y, hY0, hY⟩ := early_near S hg hG U (U + 1)
  -- one constant that is larger than all others
  obtain ⟨C, hC⟩ : ∃ C, C = 1 + (T + N + K + E + B + L + A + P + X + Y) := ⟨_, rfl⟩
  have hv : ∀ {u v : ℝ}, u ≤ U → U + 1 ≤ v → u < v := fun h1 h2 => by linarith
  refine ⟨C, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · linarith
  · exact fun u v h1 h2 h3 => (hN u v h1 h2 h3).trans (by linarith)
  · exact fun u v h1 h2 h3 => (hP u v h1 h2 h3).trans
      (mul_le_mul_of_nonneg_right (by linarith) (S.lam_pos u v h1 h3).le)
  · exact fun u v h1 h2 h3 => (hX u v h1 h2 h3).trans
      (mul_le_mul_of_nonneg_right (by linarith) (S.r_nonneg h1 (hv h2 h3).le))
  · exact fun u v h1 h2 h3 => (hT u v h1 h2 (hv h2 h3)).2.trans
      (mul_le_mul_of_nonneg_right (by linarith)
        (Real.rpow_nonneg (S.r_nonneg h1 (hv h2 h3).le) _))
  · exact fun u v h1 h2 h3 => (hE u v h1 h2 h3).trans (by linarith)
  · exact fun u v h1 h2 h3 => (hK u v h1 h2 (hv h2 h3)).2.trans
      (mul_le_mul_of_nonneg_right (by linarith)
        (Real.rpow_nonneg (S.r_nonneg h1 (hv h2 h3).le) _))
  · exact fun u v h1 h2 h3 => (hL u v h1 h2 h3).trans
      (mul_le_mul_of_nonneg_right (by linarith)
        (Real.rpow_nonneg (by linarith [S.r_nonneg h1 h3.le]) _))
  · exact fun u v h1 h2 h3 => (hB u v h1 h2 h3).trans (by linarith)
  · exact fun u v h1 h2 h3 => (hA u v h1 h2 h3).trans (by linarith)
  · intro u v h1 h2 h3 h4
    obtain ⟨e1, e2, e3⟩ := hY u v h1 h2 h3 h4
    have hYC : Y * S.r u v ≤ C * S.r u v :=
      mul_le_mul_of_nonneg_right (by linarith) (S.r_nonneg h1 h3.le)
    exact ⟨e1.trans hYC, e2.trans hYC, e3.trans (by linarith)⟩

end ScalarCollapse
