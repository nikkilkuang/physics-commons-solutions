import ScalarCollapse.CauchyMain

/-!
# Check: a smooth development is a `CauchyDev`

Smooth functions that solve the equations give a term of `CauchyDev` (`ofSmooth`). At the end: the case
that the scalar field tends to a constant at infinity.

`R, Φ : ℝ × ℝ → ℝ` are `C²` and `O` is `C¹` on an open set `U ⊆ ℝ²` that contains the domain `D`
(for a smooth spherically symmetric spacetime such an extension over `Σ` and over the centre exists:
use the totally geodesic surface that is fixed by the rotations about one axis). The equations are
assumed on `D` only, with Mathlib's `deriv` for the partial derivatives. No other hypothesis.

Written by the referee of `reviews/review47_lean_cauchy_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

/-- `∂_u F`, `∂_v F` -/
def pu (F : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ := deriv (fun x => F (x, p.2)) p.1
def pv (F : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ := deriv (fun y => F (p.1, y)) p.2

variable {U D : Set (ℝ × ℝ)} {F : ℝ × ℝ → ℝ}

lemma hasDeriv_u (hU : IsOpen U) (hF : ContDiffOn ℝ 1 F U) {p : ℝ × ℝ} (hp : p ∈ U) :
    HasDerivAt (fun x => F (x, p.2)) (fderiv ℝ F p (1, 0)) p.1 := by
  have h1 : DifferentiableAt ℝ F p := (hF.contDiffAt (hU.mem_nhds hp)).differentiableAt (by norm_num)
  have h2 : HasDerivAt (fun x : ℝ => ((x, p.2) : ℝ × ℝ)) (1, 0) p.1 :=
    (hasDerivAt_id p.1).prodMk (hasDerivAt_const p.1 p.2)
  exact HasFDerivAt.comp_hasDerivAt (f := fun x : ℝ => ((x, p.2) : ℝ × ℝ)) p.1 h1.hasFDerivAt h2

lemma hasDeriv_v (hU : IsOpen U) (hF : ContDiffOn ℝ 1 F U) {p : ℝ × ℝ} (hp : p ∈ U) :
    HasDerivAt (fun y => F (p.1, y)) (fderiv ℝ F p (0, 1)) p.2 := by
  have h1 : DifferentiableAt ℝ F p := (hF.contDiffAt (hU.mem_nhds hp)).differentiableAt (by norm_num)
  have h2 : HasDerivAt (fun y : ℝ => ((p.1, y) : ℝ × ℝ)) (0, 1) p.2 :=
    (hasDerivAt_const p.2 p.1).prodMk (hasDerivAt_id p.2)
  exact HasFDerivAt.comp_hasDerivAt (f := fun y : ℝ => ((p.1, y) : ℝ × ℝ)) p.2 h1.hasFDerivAt h2

lemma pu_eq (hU : IsOpen U) (hF : ContDiffOn ℝ 1 F U) {p : ℝ × ℝ} (hp : p ∈ U) :
    pu F p = fderiv ℝ F p (1, 0) := (hasDeriv_u hU hF hp).deriv
lemma pv_eq (hU : IsOpen U) (hF : ContDiffOn ℝ 1 F U) {p : ℝ × ℝ} (hp : p ∈ U) :
    pv F p = fderiv ℝ F p (0, 1) := (hasDeriv_v hU hF hp).deriv

lemma smooth_pu (hU : IsOpen U) {n : ℕ} (hF : ContDiffOn ℝ (n + 1) F U) : ContDiffOn ℝ n (pu F) U := by
  have h1 : ContDiffOn ℝ 1 F U := hF.of_le (by exact_mod_cast Nat.succ_le_succ (Nat.zero_le n))
  have h2 : ContDiffOn ℝ n (fun p => fderiv ℝ F p (1, 0)) U :=
    (hF.fderiv_of_isOpen hU le_rfl).clm_apply contDiffOn_const
  exact h2.congr (fun p hp => pu_eq hU h1 hp)
lemma smooth_pv (hU : IsOpen U) {n : ℕ} (hF : ContDiffOn ℝ (n + 1) F U) : ContDiffOn ℝ n (pv F) U := by
  have h1 : ContDiffOn ℝ 1 F U := hF.of_le (by exact_mod_cast Nat.succ_le_succ (Nat.zero_le n))
  have h2 : ContDiffOn ℝ n (fun p => fderiv ℝ F p (0, 1)) U :=
    (hF.fderiv_of_isOpen hU le_rfl).clm_apply contDiffOn_const
  exact h2.congr (fun p hp => pv_eq hU h1 hp)

/-- `C¹` on a neighbourhood gives `C1E`. -/
lemma c1e_of (hU : IsOpen U) (hDU : D ⊆ U) (hF : ContDiffOn ℝ 1 F U) :
    C1E D (fun u v => F (u, v)) (fun u v => pu F (u, v)) (fun u v => pv F (u, v)) where
  cont := hF.continuousOn.mono hDU
  cont_u := (smooth_pu (n := 0) hU (by simpa using hF)).continuousOn.mono hDU
  cont_v := (smooth_pv (n := 0) hU (by simpa using hF)).continuousOn.mono hDU
  deriv_u := fun u v h _ _ => by
    have := hasDeriv_u hU hF (hDU h)
    rwa [← pu_eq hU hF (hDU h)] at this
  deriv_v := fun u v h _ _ => by
    have := hasDeriv_v hU hF (hDU h)
    rwa [← pv_eq hU hF (hDU h)] at this

lemma c1e_congr' {F Fu Fv Gu Gv : ℝ → ℝ → ℝ} (h : C1E D F Fu Fv)
    (h1 : ∀ u v, (u, v) ∈ D → Gu u v = Fu u v) (h2 : ∀ u v, (u, v) ∈ D → Gv u v = Fv u v) :
    C1E D F Gu Gv where
  cont := h.cont
  cont_u := h.cont_u.congr (fun p hp => h1 p.1 p.2 hp)
  cont_v := h.cont_v.congr (fun p hp => h2 p.1 p.2 hp)
  deriv_u := fun u v hp h3 h4 => by rw [h1 u v hp]; exact h.deriv_u u v hp h3 h4
  deriv_v := fun u v hp h3 h4 => by rw [h2 u v hp]; exact h.deriv_v u v hp h3 h4

/-- mixed partial derivatives commute -/
lemma pu_pv (hU : IsOpen U) (hF : ContDiffOn ℝ 2 F U) {p : ℝ × ℝ} (hp : p ∈ U) :
    pu (pv F) p = pv (pu F) p := by
  have h1 : ContDiffOn ℝ 1 F U := hF.of_le (by norm_num)
  have hu : ContDiffOn ℝ 1 (pu F) U := by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hF)
  have hv : ContDiffOn ℝ 1 (pv F) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hF)
  have key := LukOh.mixed_deriv (F := fun u v => F (u, v)) (G := fun u v => pu F (u, v))
    (H := fun u v => pv F (u, v)) (K := fun u v => pv (pu F) (u, v)) hU
    (fun u v h => by have := hasDeriv_u hU h1 h; rwa [← pu_eq hU h1 h] at this)
    (fun u v h => by have := hasDeriv_v hU h1 h; rwa [← pv_eq hU h1 h] at this)
    (fun u v h => by have := hasDeriv_v hU hu h; rwa [← pv_eq hU hu h] at this)
    ((smooth_pv (n := 0) hU (by simpa using hu)).continuousOn) (u := p.1) (v := p.2) hp
  exact key.deriv

/-- **A smooth development is a term of `CauchyDev`.** -/
theorem ofSmooth (hU : IsOpen U) (hDU : D ⊆ U)
    -- the shape of the domain
    (hDE : D ⊆ E) (hinit : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (hpast : ∀ u v u' v', (u, v) ∈ D → (u', v') ∈ E → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (hopen : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D)
    -- the functions
    {R Φ O : ℝ × ℝ → ℝ} (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 1 O U)
    (hOpos : ∀ p ∈ D, 0 < O p) (hOinit : ∀ s, 0 ≤ s → O (-s, s) = 1)
    (hRc : ∀ u, (u, u) ∈ D → R (u, u) = 0) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    -- the equations, on `D`
    (e_uv : ∀ p ∈ D, R p * pu (pv R) p + pv R p * pu R p = -O p / 4)
    (e_uu : ∀ p ∈ D, pu (pu R) p * O p - pu R p * pu O p = -(R p * pu Φ p ^ 2 * O p))
    (e_vv : ∀ p ∈ D, pv (pv R) p * O p - pv R p * pv O p = -(R p * pv Φ p ^ 2 * O p))
    (e_Φ : ∀ p ∈ D, R p * pu (pv Φ) p + pv R p * pu Φ p + pu R p * pv Φ p = 0) :
    ∃ S : CauchyDev, S.D = D ∧ (∀ u v, S.r u v = R (u, v)) ∧ (∀ u v, S.φ u v = Φ (u, v)) ∧
      (∀ u v, S.Om u v = O (u, v)) := by
  have hR1 : ContDiffOn ℝ 1 R U := hR.of_le (by norm_num)
  have hΦ1 : ContDiffOn ℝ 1 Φ U := hΦ.of_le (by norm_num)
  have hRu : ContDiffOn ℝ 1 (pu R) U := by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hR)
  have hRv : ContDiffOn ℝ 1 (pv R) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hR)
  have hΦu : ContDiffOn ℝ 1 (pu Φ) U := by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hΦ)
  have hΦv : ContDiffOn ℝ 1 (pv Φ) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hΦ)
  exact ⟨{ D := D, D_sub := hDE, D_init := hinit, D_past := hpast, D_open := hopen
           r := fun u v => R (u, v), φ := fun u v => Φ (u, v), Om := fun u v => O (u, v)
           lam := fun u v => pv R (u, v), nu := fun u v => pu R (u, v)
           ruv := fun u v => pu (pv R) (u, v), lamv := fun u v => pv (pv R) (u, v)
           nuu := fun u v => pu (pu R) (u, v)
           φu := fun u v => pu Φ (u, v), φv := fun u v => pv Φ (u, v)
           φuu := fun u v => pu (pu Φ) (u, v), φuv := fun u v => pu (pv Φ) (u, v)
           φvv := fun u v => pv (pv Φ) (u, v)
           Omu := fun u v => pu O (u, v), Omv := fun u v => pv O (u, v)
           r_C1 := c1e_of hU hDU hR1
           lam_C1 := c1e_of hU hDU hRv
           nu_C1 := c1e_congr' (c1e_of hU hDU hRu) (fun _ _ _ => rfl) (fun u v h => pu_pv hU hR (hDU h))
           φ_C1 := c1e_of hU hDU hΦ1
           φu_C1 := c1e_congr' (c1e_of hU hDU hΦu) (fun _ _ _ => rfl) (fun u v h => pu_pv hU hΦ (hDU h))
           φv_C1 := c1e_of hU hDU hΦv
           Om_C1 := c1e_of hU hDU hO
           Om_pos := fun u v h => hOpos (u, v) h
           Om_init := hOinit, r_centre := hRc
           r_pos := fun u v h huv => hRpos (u, v) h huv
           eq_uv := fun u v h => e_uv (u, v) h, eq_uu := fun u v h => e_uu (u, v) h
           eq_vv := fun u v h => e_vv (u, v) h, eq_φ := fun u v h => e_Φ (u, v) h },
    rfl, fun _ _ => rfl, fun _ _ => rfl, fun _ _ => rfl⟩

/-! ### The constant at infinity: `φ ↦ φ - c` -/

/-- Subtracting a constant from the scalar field. -/
def shift (S : CauchyDev) (c : ℝ) : CauchyDev :=
  { S with
    φ := fun u v => S.φ u v - c
    φ_C1 :=
      { cont := S.φ_C1.cont.sub continuousOn_const
        cont_u := S.φ_C1.cont_u
        cont_v := S.φ_C1.cont_v
        deriv_u := fun u v h h0 huv => (S.φ_C1.deriv_u u v h h0 huv).sub_const c
        deriv_v := fun u v h h0 huv => (S.φ_C1.deriv_v u v h h0 huv).sub_const c } }

/-- The theorem for data whose scalar field tends to `c` at infinity. -/
theorem complete_scatters_const (S : CauchyDev) (hout : S.OutgoingComplete) (hin : S.IngoingComplete)
    (c : ℝ) {ω : ℝ} (hω : 1 / 2 < ω) (hA : (shift S c).AsympFlat ω) :
    ∀ (T : C1Solution) (h : ℝ → ℝ), (shift S c).IsPart T h →
      ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering := by
  obtain ⟨-, -, -, h⟩ := CauchyDev.complete_scatters (shift S c) hout hin hω hA
  exact fun T g hT => ⟨(h T g hT).2.2.1, (h T g hT).2.2.2.1⟩

end ScalarCollapse.CauchyCheck
