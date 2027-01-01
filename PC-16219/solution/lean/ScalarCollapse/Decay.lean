import ScalarCollapse.Barrier
import ScalarCollapse.DecayAux4

/-!
# Section 6.1: pointwise bounds for `u ≥ us`

With `L = L(u) = 1 + D(u)`; region I is `{r ≤ L}`, region II is `{L ≤ r}`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace Sol

/-- `L(u) = 1 + D(u)` -/
def Lc (S : Sol) (us u : ℝ) : ℝ := 1 + S.Dc us u

/-- The pointwise bounds that are used in 6.2 and 6.3. -/
structure Decay (S : Sol) (p us C : ℝ) : Prop where
  hC : 1 ≤ C
  L_ge : ∀ u, us ≤ u → 1 ≤ S.Lc us u
  L_inf : Tendsto (S.Lc us) atTop atTop
  th1 : ∀ u v, us ≤ u → u < v → S.r u v ≤ S.Lc us u →
    |S.th u v| ≤ C * S.r u v ^ (3 / 4 : ℝ) * S.Lc us u ^ (-(3 / 4 + p))
  th2 : ∀ u v, us ≤ u → u < v → S.Lc us u ≤ S.r u v → |S.th u v| ≤ C * S.r u v ^ (-p)
  da1 : ∀ u v, us ≤ u → u < v → S.r u v ≤ S.Lc us u →
    |S.da u v| ≤ C * S.r u v ^ (-(1 / 4 : ℝ)) * S.Lc us u ^ (-(3 / 4 + p))
  da2 : ∀ u v, us ≤ u → u < v → S.Lc us u ≤ S.r u v → |S.da u v| ≤ C * S.r u v ^ (-(1 + p))
  m1 : ∀ u v, us ≤ u → u < v → S.r u v ≤ S.Lc us u →
    S.m u v ≤ C * S.r u v ^ (5 / 2 : ℝ) * S.Lc us u ^ (-(3 / 2 + 2 * p))
  m2 : ∀ u v, us ≤ u → u < v → S.m u v ≤ C * S.Lc us u ^ (1 - 2 * p)
  q1 : ∀ u v, us ≤ u → u < v → S.r u v ≤ S.Lc us u →
    S.q u v ≤ C * S.r u v ^ (1 / 2 : ℝ) * S.Lc us u ^ (-(3 / 2 + 2 * p))
  q2 : ∀ u v, us ≤ u → u < v → S.Lc us u ≤ S.r u v →
    S.q u v ≤ C * S.r u v ^ (-(2 : ℝ)) * S.Lc us u ^ (1 - 2 * p)
  nu_le : ∀ u v, us ≤ u → u ≤ v → -S.nu u v ≤ C * (-S.nu u u)
  ze1 : ∀ u v, us ≤ u → u < v → S.r u v ≤ S.Lc us u →
    |S.ze u v| ≤ C * S.r u v ^ (3 / 4 : ℝ) * S.Lc us u ^ (-(3 / 4 + p))
  ze2 : ∀ u v, us ≤ u → u < v → |S.ze u v| ≤ C * S.Lc us u ^ (-p)
  lam_ge : ∀ u v, us ≤ u → u ≤ v → 1 ≤ C * S.lam u v
  dl_le : ∀ u v, us ≤ u → u < v →
    |S.dl u v| ≤ C * S.Lc us u ^ (1 / 2 : ℝ) * (S.r u v + S.Lc us u) ^ (-(5 / 2 : ℝ))
  db_le : ∀ u v, us ≤ u → u < v → |S.db u v| ≤ C * S.Lc us u ^ (-(3 / 4 + p))
  al_le : ∀ u v, us ≤ u → u < v → |S.al u v| ≤ C

end Sol

/-- 6.1 (a)-(j) in the form that is needed. The hypotheses on `u = us` are proved in
`Early.lean`. -/
theorem decay_pack (S : Sol) {p us B : ℝ} (hR : S.RInf) (hS : S.Small p us B)
    (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2)
    (hlam0 : ∃ c > 0, ∀ v, us ≤ v → c ≤ S.lam us v)
    (hdl : ∃ C0, ∀ v, us < v → |S.dl us v| ≤ C0 * (1 + S.r us v) ^ (-(5 / 2 : ℝ)))
    (hal : ∃ C0, ∀ v, us < v → |S.al us v| ≤ C0) :
    ∃ C, S.Decay p us C := by
  have H : DecayAux.Setup S p us B (S.Lc us) := DecayAux.setup_of_small hR hS
  have hB := H.hB
  obtain ⟨Cm, hCm, hm⟩ := H.m2
  obtain ⟨Cq, hCq, hq⟩ := H.q2
  obtain ⟨N, hN, hnu⟩ := H.nu_le
  obtain ⟨Cz, hCz, hz1, hz2⟩ := H.ze
  obtain ⟨Λ, hΛ, hlg⟩ := H.lam_ge hlam0
  obtain ⟨Cd, hCd, hd⟩ := H.dl_le hlam hdl
  obtain ⟨Cb, hCb, hb⟩ := H.db_le hlam hlam0
  obtain ⟨Ca, hCa, ha⟩ := H.al_le hal
  have hB2 : 0 ≤ B ^ 2 := sq_nonneg B
  -- one constant that is larger than all others
  obtain ⟨C, hC⟩ : ∃ C, C = B + 3 * B ^ 2 + Cm + Cq + N + Cz + Λ + Cd + Cb + Ca := ⟨_, rfl⟩
  have mono1 : ∀ {c x : ℝ}, c ≤ C → 0 ≤ x → c * x ≤ C * x := fun h hx =>
    mul_le_mul_of_nonneg_right h hx
  have mono2 : ∀ {c x y : ℝ}, c ≤ C → 0 ≤ x → 0 ≤ y → c * x * y ≤ C * x * y := fun h hx hy =>
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right h hx) hy
  have hr : ∀ {u v : ℝ} (a : ℝ), us ≤ u → u < v → 0 ≤ S.r u v ^ a := fun a hu huv =>
    Real.rpow_nonneg (S.r_nonneg (H.one_le_u hu) huv.le) a
  have hL : ∀ {u : ℝ} (a : ℝ), us ≤ u → 0 ≤ S.Lc us u ^ a := fun a hu =>
    Real.rpow_nonneg (H.L_pos hu).le a
  refine ⟨C, ?_⟩
  exact
    { hC := by linarith
      L_ge := fun u hu => H.L_ge hu
      L_inf := H.L_inf hlam0
      th1 := fun u v hu huv _ =>
        (H.th1 hu huv).trans (mono2 (by linarith) (hr _ hu huv) (hL _ hu))
      th2 := fun u v hu huv _ => (H.th2 hu huv).trans (mono1 (by linarith) (hr _ hu huv))
      da1 := fun u v hu huv _ =>
        (H.da1 hu huv).trans (mono2 (by linarith) (hr _ hu huv) (hL _ hu))
      da2 := fun u v hu huv _ => (H.da2 hu huv).trans (mono1 (by linarith) (hr _ hu huv))
      m1 := fun u v hu huv _ =>
        (H.m1 hu huv).trans (mono2 (by linarith) (hr _ hu huv) (hL _ hu))
      m2 := fun u v hu huv => (hm u v hu huv).trans (mono1 (by linarith) (hL _ hu))
      q1 := fun u v hu huv _ =>
        (H.q1 hu huv).trans (mono2 (by linarith) (hr _ hu huv) (hL _ hu))
      q2 := fun u v hu huv _ =>
        (hq u v hu huv).trans (mono2 (by linarith) (hr _ hu huv) (hL _ hu))
      nu_le := fun u v hu huv => (hnu u v hu huv).trans (mono1 (by linarith) (H.n_pos hu).le)
      ze1 := fun u v hu huv _ =>
        (hz1 u v hu huv).trans (mono2 (by linarith) (hr _ hu huv) (hL _ hu))
      ze2 := fun u v hu huv => (hz2 u v hu huv).trans (mono1 (by linarith) (hL _ hu))
      lam_ge := fun u v hu huv => (hlg u v hu huv).trans
        (mono1 (by linarith) (S.lam_pos u v (H.one_le_u hu) huv).le)
      dl_le := fun u v hu huv => (hd u v hu huv).trans (mono2 (by linarith) (hL _ hu)
        (Real.rpow_nonneg (add_nonneg (S.r_nonneg (H.one_le_u hu) huv.le) (H.L_pos hu).le) _))
      db_le := fun u v hu huv => (hb u v hu huv).trans (mono1 (by linarith) (hL _ hu))
      al_le := fun u v hu huv => (ha u v hu huv).trans (by linarith) }

end ScalarCollapse
