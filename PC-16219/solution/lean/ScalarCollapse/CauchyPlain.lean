import ScalarCollapse.CauchySmooth

/-!
# The main theorem for Cauchy data in plain terms

The first part of Corollary D of `solution.md` (complete developments of asymptotically flat Cauchy
data on `ℝ³` scatter and do not blow up at infinity), with the definitions of `Cauchy.lean` unfolded
in the hypotheses.

`R, Φ : ℝ × ℝ → ℝ` are `C²` and `O` is `C¹` on an open set `U ⊆ ℝ²` that contains the domain `D`
(for a smooth spherically symmetric spacetime such an extension over `Σ` and over the centre exists:
use the totally geodesic surface that is fixed by the rotations about one axis). The equations are
assumed on `D` only, with Mathlib's `deriv` for the partial derivatives. No other hypothesis.

Written by the referee of `reviews/review47_lean_cauchy_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

variable {U D : Set (ℝ × ℝ)}

/-- **Alternative (b) is excluded for Cauchy data, in plain terms.** Hypotheses: smooth functions near `D`, the shape of `D`, the
four equations, the boundary values, plain integrals for the affine lengths, and condition (C) with
`|X| ≤ K s^{-w}` and a genuine derivative. No structure of the project appears in the hypotheses
(only `pu` and `pv`, which are Mathlib's `deriv` in the variables `u` and `v`). -/
theorem plain_statement {R Φ O : ℝ × ℝ → ℝ} (hU : IsOpen U) (hDU : D ⊆ U)
    (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 1 O U)
    -- the domain: between `Σ` and the centre, contains `Σ`, contains causal pasts, relatively open
    (hDE : ∀ p ∈ D, 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2) (hinit : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (hpast : ∀ u v u' v', (u, v) ∈ D → 0 ≤ u' + v' → u' ≤ v' → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (hopen : ∃ V : Set (ℝ × ℝ), IsOpen V ∧ D = V ∩ {p | 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2})
    -- `Ω² > 0`, `Ω = 1` on `Σ`, regular centre
    (hOpos : ∀ p ∈ D, 0 < O p) (hOinit : ∀ s, 0 ≤ s → O (-s, s) = 1)
    (hRc : ∀ u, (u, u) ∈ D → R (u, u) = 0) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    -- the field equations on `D`
    (e_uv : ∀ p ∈ D, R p * pu (pv R) p + pv R p * pu R p = -O p / 4)
    (e_uu : ∀ p ∈ D, pu (pu R) p * O p - pu R p * pu O p = -(R p * pu Φ p ^ 2 * O p))
    (e_vv : ∀ p ∈ D, pv (pv R) p * O p - pv R p * pv O p = -(R p * pv Φ p ^ 2 * O p))
    (e_Φ : ∀ p ∈ D, R p * pu (pv Φ) p + pv R p * pu Φ p + pu R p * pv Φ p = 0)
    -- the radial null geodesics have infinite affine length
    (hout : ∀ u v0, (u, v0) ∈ D → ∀ C : ℝ, ∃ v, v0 ≤ v ∧ (u, v) ∈ D ∧ C < ∫ y in v0..v, O (u, y))
    (hin : ∀ v, 0 ≤ v → (v, v) ∉ D → ∀ C : ℝ, ∃ u, (u, v) ∈ D ∧ C < ∫ x in (-v)..u, O (x, v))
    -- condition (C)
    (hC : ∃ w : ℝ, 1 / 2 < w ∧ ∃ K s0 : ℝ, 0 < K ∧ 0 < s0 ∧ ∀ s, s0 ≤ s →
      pv R (-s, s) ∈ Icc (1 / K) K ∧ -pu R (-s, s) ∈ Icc (1 / K) K ∧ |Φ (-s, s)| ≤ K * s ^ (-w) ∧
      |Φ (-s, s) + R (-s, s) * pv Φ (-s, s) / pv R (-s, s)| ≤ K * s ^ (-w) ∧
      |Φ (-s, s) + R (-s, s) * pu Φ (-s, s) / pu R (-s, s)| ≤ K * s ^ (-w) ∧
      ∃ a' : ℝ, HasDerivAt (fun t => Φ (-t, t) + R (-t, t) * pv Φ (-t, t) / pv R (-t, t)) a' s ∧
        |a'| ≤ K * s ^ (-1 - w)) :
    (∀ p : ℝ × ℝ, 0 ≤ p.1 + p.2 → p.1 ≤ p.2 → p ∈ D ∧ 0 < pv R p) ∧
    ∃ (T : C1Solution) (h : ℝ → ℝ), (∀ v, 0 ≤ v → h v = 1 + 2 * R (0, v)) ∧ StrictMonoOn h (Ici 0) ∧
      h '' Ici 0 = Ici 1 ∧
      (∀ u v, 0 ≤ u → u ≤ v → T.r (h u) (h v) = R (u, v) ∧ T.φ (h u) (h v) = Φ (u, v)) ∧
      T.Normalised ∧ ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering := by
  have hR1 : ContDiffOn ℝ 1 R U := hR.of_le (by norm_num)
  have hΦ1 : ContDiffOn ℝ 1 Φ U := hΦ.of_le (by norm_num)
  have hRu : ContDiffOn ℝ 1 (pu R) U := by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hR)
  have hRv : ContDiffOn ℝ 1 (pv R) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hR)
  have hΦu : ContDiffOn ℝ 1 (pu Φ) U := by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hΦ)
  have hΦv : ContDiffOn ℝ 1 (pv Φ) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hΦ)
  obtain ⟨S, hS⟩ : ∃ S : CauchyDev, S =
      { D := D, D_sub := hDE, D_init := hinit
        D_past := fun u v u' v' h h' h1 h2 => hpast u v u' v' h h'.1 h'.2 h1 h2
        D_open := fun p hp => by
          obtain ⟨V, hV, e⟩ := hopen
          have hpV : p ∈ V := by rw [e] at hp; exact hp.1
          filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (hV.mem_nhds hpV)] with q h1 h2
          rw [e]; exact ⟨h2, h1⟩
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
        eq_vv := fun u v h => e_vv (u, v) h, eq_φ := fun u v h => e_Φ (u, v) h } := ⟨_, rfl⟩
  have hSD : S.D = D := by rw [hS]
  have hout' : S.OutgoingComplete := by rw [hS]; exact hout
  have hin' : S.IngoingComplete := by rw [hS]; exact hin
  obtain ⟨w, hw, K, s0, hK, hs0, hb⟩ := hC
  have key : ∀ {s x K : ℝ}, 0 < s → ∀ w : ℝ, x ≤ K * s ^ (-w) → s ^ w * x ≤ K := by
    intro s x K hs w h
    rwa [Real.rpow_neg hs.le, ← div_eq_mul_inv, le_div_iff₀ (Real.rpow_pos_of_pos hs w), mul_comm] at h
  have hA : S.AsympFlat w := by
    have hKm : K ≤ max K 1 := le_max_left _ _
    refine ⟨max K 1, max s0 1, le_max_right _ _, le_max_right _ _, fun s hs => ?_⟩
    have hs2 : s0 ≤ s := (le_max_left _ _).trans hs
    have hs1 : 0 < s := by linarith
    obtain ⟨h1, h2, h3, h4, h5, a', h6, h7⟩ := hb s hs2
    have hinv : 1 / max K 1 ≤ 1 / K := one_div_le_one_div_of_le hK hKm
    rw [hS]
    refine ⟨hinv.trans h1.1, h1.2.trans hKm, hinv.trans h2.1, h2.2.trans hKm,
      (key hs1 w h3).trans hKm, (key hs1 w h4).trans hKm, (key hs1 w h5).trans hKm, ?_⟩
    refine le_trans (mul_le_mul_of_nonneg_left (le_of_eq (congrArg abs (HasDerivAt.deriv h6)))
      (Real.rpow_nonneg hs1.le _)) ((key hs1 (w + 1) ?_).trans hKm)
    rwa [show -(w + 1) = -1 - w by ring]
  obtain ⟨hD, hl, ⟨T, h, hT⟩, hall⟩ := CauchyDev.complete_scatters S hout' hin' hw hA
  obtain ⟨n1, -, n2, n3, -⟩ := hall T h hT
  refine ⟨fun p h1 h2 => ?_, T, h, ?_, hT.mono, hT.surj, ?_, n1, n2, n3⟩
  · have hpE : (p.1, p.2) ∈ E := ⟨h1, h2⟩
    refine ⟨by rw [← hSD, hD]; exact hpE, ?_⟩
    have := hl p.1 p.2 hpE
    rw [hS] at this; exact this
  · intro v hv; have := hT.h_eq v hv; rw [hS] at this; exact this
  · intro u v hu huv
    have a1 := hT.r_eq u v hu huv
    have a2 := hT.φ_eq u v hu huv
    rw [hS] at a1 a2; exact ⟨a1, a2⟩

end ScalarCollapse.CauchyCheck
