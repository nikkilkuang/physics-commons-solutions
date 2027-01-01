import ScalarCollapse.CauchyAux
import ScalarCollapse.CauchyPart
import ScalarCollapse.DomOfDev

/-!
# The part `{u ≥ 0}` of a development of Cauchy data as a solution on a domain `D ⊆ Q`

The coordinates are only shifted by `1`; they are not normalised on the cone `{u = 0}`. The domain
consists of the points with all of their past in `D ∩ {∂_v r > 0}`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyShift

variable (S : CauchyDev)

/-- The domain in the shifted coordinates. -/
def Dg : Set (ℝ × ℝ) := {p | 1 ≤ p.1 ∧ p.1 ≤ p.2 ∧ S.Good (p.1 - 1) (p.2 - 1)}

variable {S} {u v : ℝ}

/-! ### Points of the domain -/

lemma mem_E (hu : 1 ≤ u) (huv : u ≤ v) : ((u - 1, v - 1) : ℝ × ℝ) ∈ E :=
  ⟨by show 0 ≤ u - 1 + (v - 1); linarith, by show u - 1 ≤ v - 1; linarith⟩

lemma mem_D (h : (u, v) ∈ Dg S) : (u - 1, v - 1) ∈ S.D :=
  (h.2.2 (u - 1) (v - 1) (mem_E h.1 h.2.1) le_rfl le_rfl).1

lemma lam_pos (h : (u, v) ∈ Dg S) : 0 < S.lam (u - 1) (v - 1) :=
  (h.2.2 (u - 1) (v - 1) (mem_E h.1 h.2.1) le_rfl le_rfl).2

lemma nu_neg (h : (u, v) ∈ Dg S) : S.nu (u - 1) (v - 1) < 0 :=
  S.nu_neg_lam (mem_D h) (sub_nonneg.2 h.1) (lam_pos h)

/-- `Good` is monotone. -/
lemma good_mono {u0 v0 u1 v1 : ℝ} (h : S.Good u0 v0) (hu : u1 ≤ u0) (hv : v1 ≤ v0) :
    S.Good u1 v1 :=
  fun u v hE h1 h2 => h u v hE (h1.trans hu) (h2.trans hv)

/-- The domain is relatively open in `Q`. -/
lemma Dg_open : ∀ p ∈ Dg S, ∀ᶠ q in 𝓝[Q] p, q ∈ Dg S := by
  rintro ⟨u, v⟩ ⟨hu, huv, hg⟩
  have hu' : (1 : ℝ) ≤ u := hu
  have huv' : u ≤ v := huv
  obtain ⟨δ, hδ, hG⟩ := CauchyDev.Good.exists_later (S := S) (u0 := u - 1) (v0 := v - 1)
    (by linarith) (by linarith) hg
  have h1 : ∀ᶠ q : ℝ × ℝ in 𝓝 (u, v), q.1 < u + δ :=
    (continuous_fst.tendsto (u, v)).eventually (gt_mem_nhds (by show u < u + δ; linarith))
  have h2 : ∀ᶠ q : ℝ × ℝ in 𝓝 (u, v), q.2 < v + δ :=
    (continuous_snd.tendsto (u, v)).eventually (gt_mem_nhds (by show v < v + δ; linarith))
  filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds h1,
    mem_nhdsWithin_of_mem_nhds h2] with q hq hq1 hq2
  have hq1' : q.1 < u + δ := hq1
  have hq2' : q.2 < v + δ := hq2
  exact ⟨hq.1, hq.2, good_mono hG (by linarith) (by linarith)⟩

/-! ### The chain rule for the shift -/

lemma cont_shift {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) :
    ContinuousOn (fun p : ℝ × ℝ => F (p.1 - 1) (p.2 - 1)) (Dg S) :=
  hF.comp (f := fun p : ℝ × ℝ => ((p.1 - 1, p.2 - 1) : ℝ × ℝ))
    ((continuous_fst.sub continuous_const).prodMk
      (continuous_snd.sub continuous_const)).continuousOn (fun _ hp => mem_D hp)

lemma c1_shift {F Fu Fv : ℝ → ℝ → ℝ} (hF : C1E S.D F Fu Fv) :
    C1On (Dg S) (fun u v => F (u - 1) (v - 1)) (fun u v => Fu (u - 1) (v - 1))
      (fun u v => Fv (u - 1) (v - 1)) where
  cont := cont_shift hF.cont
  cont_u := cont_shift hF.cont_u
  cont_v := cont_shift hF.cont_v
  deriv_u := fun u v h hu huv =>
    (hF.deriv_u (u - 1) (v - 1) (mem_D h) (by linarith) (by linarith)).comp_sub_const u 1
  deriv_v := fun u v h huv => by
    have hu : (1 : ℝ) ≤ u := h.1
    exact (hF.deriv_v (u - 1) (v - 1) (mem_D h) (by linarith) (by linarith)).comp_sub_const v 1

/-! ### The structure -/

variable (S)

/-- The part `{u ≥ 0}`, shifted by `1`. -/
def dev (h0 : ∀ v, 0 ≤ v → S.Good 0 v) : Development where
  D := Dg S
  D_sub := fun _ hp => ⟨hp.1, hp.2.1⟩
  D_init := fun v hv => ⟨le_rfl, hv, by
    show S.Good (1 - 1) (v - 1)
    rw [sub_self]
    exact h0 (v - 1) (by linarith)⟩
  D_past := fun u v u' v' h h1 h2 h3 h4 => ⟨h1, h3, good_mono h.2.2
    (by show u' - 1 ≤ u - 1; linarith) (by show v' - 1 ≤ v - 1; linarith)⟩
  D_open := Dg_open
  φ := fun u v => S.φ (u - 1) (v - 1)
  r := fun u v => S.r (u - 1) (v - 1)
  m := fun u v => S.m (u - 1) (v - 1)
  lam := fun u v => S.lam (u - 1) (v - 1)
  nu := fun u v => S.nu (u - 1) (v - 1)
  P := fun u v => S.lam (u - 1) (v - 1) * S.φ (u - 1) (v - 1) +
    S.r (u - 1) (v - 1) * S.φv (u - 1) (v - 1)
  W := fun u v => S.nu (u - 1) (v - 1) * S.φ (u - 1) (v - 1) +
    S.r (u - 1) (v - 1) * S.φu (u - 1) (v - 1)
  lam_u := fun u v => S.ruv (u - 1) (v - 1)
  lam_v := fun u v => S.lamv (u - 1) (v - 1)
  nu_u := fun u v => S.nuu (u - 1) (v - 1)
  nu_v := fun u v => S.ruv (u - 1) (v - 1)
  P_u := fun u v => S.ruv (u - 1) (v - 1) * S.φ (u - 1) (v - 1)
  P_v := fun u v => S.lamv (u - 1) (v - 1) * S.φ (u - 1) (v - 1) +
    2 * S.lam (u - 1) (v - 1) * S.φv (u - 1) (v - 1) + S.r (u - 1) (v - 1) * S.φvv (u - 1) (v - 1)
  W_u := fun u v => S.nuu (u - 1) (v - 1) * S.φ (u - 1) (v - 1) +
    2 * S.nu (u - 1) (v - 1) * S.φu (u - 1) (v - 1) + S.r (u - 1) (v - 1) * S.φuu (u - 1) (v - 1)
  W_v := fun u v => S.ruv (u - 1) (v - 1) * S.φ (u - 1) (v - 1)
  φ_u := fun u v => S.φu (u - 1) (v - 1)
  φ_v := fun u v => S.φv (u - 1) (v - 1)
  r_C1 := c1_shift S.r_C1
  lam_C1 := c1_shift S.lam_C1
  nu_C1 := c1_shift S.nu_C1
  rφ_C1 := c1_shift (CauchyPart.c1e_mul S.r_C1 S.φ_C1)
  P_C1 := c1_shift (CauchyPart.psi_C1E S)
  W_C1 := c1_shift (CauchyPart.chi_C1E S)
  m_cont := cont_shift S.m_C1E.cont
  hφ_u := (c1_shift S.φ_C1).deriv_u
  hφ_v := (c1_shift S.φ_C1).deriv_v
  r_centre := fun u h => S.r_centre (u - 1) (mem_D h)
  m_centre := fun u h => by
    unfold CauchyDev.m
    rw [S.r_centre (u - 1) (mem_D h)]
    ring
  lam_pos := fun _ _ h => lam_pos h
  nu_neg := fun _ _ h => nu_neg h
  mu_lt := fun _ _ h huv =>
    CauchyPart.mu_lt S (mem_D h) (sub_lt_sub_right huv 1) (lam_pos h) (nu_neg h)
  eq_lam := fun _ _ h _ huv =>
    CauchyPart.ruv_eq S (mem_D h) (sub_lt_sub_right huv 1) (lam_pos h) (nu_neg h)
  eq_nu := fun _ _ h huv =>
    CauchyPart.ruv_eq S (mem_D h) (sub_lt_sub_right huv 1) (lam_pos h) (nu_neg h)
  eq_m_u := fun u v h hu huv => by
    have hn := (nu_neg h).ne
    have hO := (S.Om_pos _ _ (mem_D h)).ne'
    refine ((c1_shift S.m_C1E).deriv_u u v h hu huv).congr_deriv ?_
    rw [S.f_eq (S.r_pos _ _ (mem_D h) (sub_lt_sub_right huv 1)).ne']
    field_simp
    ring
  eq_m_v := fun u v h huv => by
    have hl := (lam_pos h).ne'
    have hO := (S.Om_pos _ _ (mem_D h)).ne'
    refine ((c1_shift S.m_C1E).deriv_v u v h huv).congr_deriv ?_
    rw [S.f_eq (S.r_pos _ _ (mem_D h) (sub_lt_sub_right huv 1)).ne']
    field_simp
    ring
  eq_φ := fun u v h _ huv => by
    rw [CauchyPart.ruv_eq S (mem_D h) (sub_lt_sub_right huv 1) (lam_pos h) (nu_neg h)]

/-- `∂_r α` is the same in both forms. -/
lemma dev_a (h0 : ∀ v, 0 ≤ v → S.Good 0 v) (h : (u, v) ∈ Dg S) :
    (dev S h0).a u v = S.da (u - 1) (v - 1) := by
  have hl := (lam_pos h).ne'
  show ((S.lamv (u - 1) (v - 1) * S.φ (u - 1) (v - 1) +
      2 * S.lam (u - 1) (v - 1) * S.φv (u - 1) (v - 1) +
      S.r (u - 1) (v - 1) * S.φvv (u - 1) (v - 1)) * S.lam (u - 1) (v - 1) -
    (S.lam (u - 1) (v - 1) * S.φ (u - 1) (v - 1) + S.r (u - 1) (v - 1) * S.φv (u - 1) (v - 1)) *
      S.lamv (u - 1) (v - 1)) / S.lam (u - 1) (v - 1) ^ 3 = S.da (u - 1) (v - 1)
  unfold CauchyDev.da CauchyDev.al_v
  field_simp
  ring

end CauchyShift

namespace CauchyDev

/-- The part `{u ≥ 0}` as a `Development`, shifted by `1`. -/
theorem exists_dev (S : CauchyDev) (h0 : ∀ v, 0 ≤ v → S.Good 0 v) :
    ∃ T : Development, T.D = {p | 1 ≤ p.1 ∧ p.1 ≤ p.2 ∧ S.Good (p.1 - 1) (p.2 - 1)} ∧
      (∀ u v, T.r u v = S.r (u - 1) (v - 1)) ∧ (∀ u v, T.m u v = S.m (u - 1) (v - 1)) ∧
      (∀ u v, T.lam u v = S.lam (u - 1) (v - 1)) ∧ (∀ u v, T.nu u v = S.nu (u - 1) (v - 1)) ∧
      ∀ u v, (u, v) ∈ T.D → T.a u v = S.da (u - 1) (v - 1) :=
  ⟨CauchyShift.dev S h0, rfl, fun _ _ => rfl, fun _ _ => rfl, fun _ _ => rfl, fun _ _ => rfl,
    fun _ _ h => CauchyShift.dev_a S h0 h⟩

/-- The same in the internal form. -/
theorem exists_dsol (S : CauchyDev) (h0 : ∀ v, 0 ≤ v → S.Good 0 v) :
    ∃ T : DSol, T.D = {p | 1 ≤ p.1 ∧ p.1 ≤ p.2 ∧ S.Good (p.1 - 1) (p.2 - 1)} ∧
      (∀ u v, T.r u v = S.r (u - 1) (v - 1)) ∧ (∀ u v, T.m u v = S.m (u - 1) (v - 1)) ∧
      (∀ u v, T.lam u v = S.lam (u - 1) (v - 1)) ∧ (∀ u v, T.nu u v = S.nu (u - 1) (v - 1)) ∧
      ∀ u v, (u, v) ∈ T.D → T.da u v = S.da (u - 1) (v - 1) := by
  obtain ⟨T, hD, hr, hm, hl, hn, ha⟩ := S.exists_dev h0
  obtain ⟨T', hD', hr', hl', hn', hm', ha'⟩ := T.exists_dsol
  refine ⟨T', hD'.trans hD, ?_, ?_, ?_, ?_, ?_⟩
  · rw [hr']; exact hr
  · rw [hm']; exact hm
  · rw [hl']; exact hl
  · rw [hn']; exact hn
  · rw [hD', ha']; exact ha

end CauchyDev

end ScalarCollapse
