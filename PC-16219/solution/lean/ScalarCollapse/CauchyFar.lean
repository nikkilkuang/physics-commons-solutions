import ScalarCollapse.CauchyFarEqs
import ScalarCollapse.CauchySigma
import ScalarCollapse.FarBounds
import ScalarCollapse.FarDecay

/-!
# From `Σ` to the outgoing cone from its centre (Lemma 10 for one complete development)
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

/-- For `v ≥ a` a complete development gives a `Far`, with the bounds on `Σ`. -/
theorem exists_far (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    ∃ (a K : ℝ) (T : Far a), (T.r = S.r ∧ T.lam = S.lam ∧ T.nu = S.nu ∧ T.m = S.m ∧ T.phi = S.φ ∧
      T.th = S.th ∧ T.ze = S.ze ∧ T.da = S.da) ∧ T.OnSigma ω K := by
  obtain ⟨a, K, ha, hK, hb⟩ := S.sigma_bounds hD hl hω hA
  have hK0 : 0 < 1 / K := by positivity
  obtain ⟨T, e⟩ := S.exists_far_eqs hD hl ha (fun s hs => by
    have := (hb s hs).2.2.1
    linarith)
  refine ⟨a, K, T, e, ?_⟩
  obtain ⟨e1, e2, e3, e4, e5, e6, e7, e8⟩ := e
  have hs0 : ∀ s, a ≤ s → ((-s, s) : ℝ × ℝ) ∈ E := fun s hs =>
    ⟨by show 0 ≤ -s + s; linarith, by show -s ≤ s; linarith⟩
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
    lam_ge := fun s hs => by rw [e2]; exact (hb s hs).1
    lam_le := fun s hs => by rw [e2]; exact (hb s hs).2.1
    nu_ge := fun s hs => by rw [e3]; exact (hb s hs).2.2.1
    nu_le := fun s hs => by rw [e3]; exact (hb s hs).2.2.2.1
    r_deriv := fun s hs => by
      rw [e1, e2, e3]
      have h := S.r_C1
      rw [hD] at h
      exact h.along (by linarith)
    m_le := fun s hs => by rw [e4]; exact (hb s hs).2.2.2.2.1
    kappa_le := fun s hs => by
      unfold Far.f fOf
      rw [e1, e2, e4]
      exact (hb s hs).2.2.2.2.2.1
    phi_le := fun s hs => by rw [e5]; exact (hb s hs).2.2.2.2.2.2.1
    al_le := fun s hs => by rw [hal]; exact (hb s hs).2.2.2.2.2.2.2.1
    be_le := fun s hs => by rw [hbe]; exact (hb s hs).2.2.2.2.2.2.2.2.1
    da_le := fun s hs => by rw [e8]; exact (hb s hs).2.2.2.2.2.2.2.2.2 }

/-- Lemma 10 for one complete development: `r → ∞` on the outgoing cone from the centre of `Σ`,
and the data that the development induces there are asymptotically flat. -/
theorem cone_decay (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {ω : ℝ} (hω : 1 / 2 < ω) (hω1 : ω < 1) (hA : S.AsympFlat ω) :
    ∃ b C : ℝ, 1 ≤ b ∧ 1 ≤ C ∧ ∀ v, b ≤ v → v ≤ C * S.r 0 v ∧ S.r 0 v ≤ C * v ∧
      |S.al 0 v| ≤ C * v ^ (-ω) ∧ |S.al_v 0 v / S.lam 0 v| ≤ C * v ^ (-(1 + ω)) := by
  obtain ⟨a, K, T, ⟨e1, e2, e3, e4, e5, e6, e7, e8⟩, hS⟩ := S.exists_far hD hl hω hA
  obtain ⟨b, C, hB⟩ := far_bounds T hS
  obtain ⟨C', hC'⟩ := far_decay T (by linarith) hω1 hS hB
  have hb1 : 1 ≤ b := T.ha.trans hB.hab
  refine ⟨b, max C C', hb1, hB.hC.trans (le_max_left _ _), fun v hv => ?_⟩
  have hv0 : 0 < v := by linarith
  have h1 : -v ≤ (0 : ℝ) := by linarith
  have h2 := hB.r_ge 0 v hv h1 le_rfl
  have h3 := hB.r_le 0 v hv h1 le_rfl
  have hr0 : 0 ≤ T.r 0 v := T.r_nonneg (hB.hab.trans hv) h1 hv0.le
  obtain ⟨h4, h5⟩ := hC' v hv
  have hal : T.al 0 v = S.al 0 v := by
    unfold Far.al al
    rw [e5, e6]
    rfl
  rw [hal] at h4
  rw [e8] at h5
  rw [e1] at h2 h3 hr0
  refine ⟨h2.trans ?_, h3.trans ?_, h4.trans ?_, h5.trans ?_⟩
  · exact mul_le_mul_of_nonneg_right (le_max_left _ _) hr0
  · exact mul_le_mul_of_nonneg_right (le_max_left _ _) hv0.le
  · exact mul_le_mul_of_nonneg_right (le_max_right _ _) (Real.rpow_nonneg hv0.le _)
  · exact mul_le_mul_of_nonneg_right (le_max_right _ _) (Real.rpow_nonneg hv0.le _)

end CauchyDev

end ScalarCollapse
