import ScalarCollapse.CauchyCheckSlices

/-!
# Check: the two completeness conditions are independent

`IngoingComplete` does not imply `OutgoingComplete`, and conversely, not even for flat space with a
slice as in `CauchyCheckSlices.lean`, or for a part of it.

Written by the referee of `reviews/review47_lean_cauchy_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

/-- (1) `IngoingComplete` can hold vacuously in an incomplete development, but then `OutgoingComplete`
fails: the slice of flat space that is asymptotically null to the past (`F' = - tanh s`). Its future
domain of dependence is all of `E`, every ingoing ray reaches the centre, and the outgoing rays leave
the domain of dependence after a finite affine length. -/
theorem ingoing_not_outgoing :
    ∃ S : CauchyDev, S.D = E ∧ S.IngoingComplete ∧ ¬ S.OutgoingComplete ∧ ∀ w, ¬ S.AsympFlat w := by
  have h1 : ∀ x : ℝ, HasDerivAt (fun s : ℝ => -s) ((fun _ => (-1 : ℝ)) x) x := fun x => hasDerivAt_neg x
  have h2 : Continuous fun _ : ℝ => (-1 : ℝ) := continuous_const
  have h3 : ∀ x : ℝ, (fun s : ℝ => -s) (-x) = -(fun s : ℝ => -s) x := fun x => rfl
  refine ⟨flatSlice (fun s => -s) (fun _ => -1) h1 h2 h3, rfl, ?_, ?_, ?_⟩
  · intro v hv h
    exact absurd (show ((v, v) : ℝ × ℝ) ∈ E from ⟨by show 0 ≤ v + v; linarith, le_rfl⟩) h
  · intro h
    obtain ⟨v, hv, -, hC⟩ := h 0 0 (show ((0, 0) : ℝ × ℝ) ∈ E from ⟨by norm_num, le_rfl⟩) 1
    change 1 < ∫ y in (0 : ℝ)..v, Real.exp (-0) * Real.exp (-y) at hC
    have e : ∫ y in (0 : ℝ)..v, Real.exp (-0) * Real.exp (-y) = 1 - Real.exp (-v) := by
      have hd : ∀ y ∈ uIcc 0 v, HasDerivAt (fun y => -Real.exp (-y)) (Real.exp (-0) * Real.exp (-y)) y :=
        fun y _ => by
          refine ((hasDerivAt_neg y).exp).neg.congr_deriv ?_
          simp
      rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (Continuous.intervalIntegrable (by fun_prop) _ _)]
      simp; ring
    rw [e] at hC
    linarith [Real.exp_pos (-v)]
  · intro w h
    obtain ⟨G, s0, hG⟩ := (flatSlice_asympFlat_iff _ _ h1 h2 h3 w).1 h
    have := hG (max s0 (|G| + 1)) (le_max_left _ _)
    have h4 : |G| + 1 ≤ max s0 (|G| + 1) := le_max_right _ _
    have h5 : 0 ≤ max s0 (|G| + 1) := (by positivity : 0 ≤ |G| + 1).trans h4
    rw [abs_neg, abs_of_nonneg h5] at this
    linarith [le_abs_self G]

/-- Restriction of a development to a smaller domain. -/
def restrict (S : CauchyDev) (D' : Set (ℝ × ℝ)) (hsub : D' ⊆ S.D) (hi : ∀ s, 0 ≤ s → (-s, s) ∈ D')
    (hp : ∀ u v u' v', (u, v) ∈ D' → (u', v') ∈ E → u' ≤ u → v' ≤ v → (u', v') ∈ D')
    (ho : ∀ p ∈ D', ∀ᶠ q in 𝓝[E] p, q ∈ D') : CauchyDev :=
  have hr : ∀ {F Fu Fv : ℝ → ℝ → ℝ}, C1E S.D F Fu Fv → C1E D' F Fu Fv := fun h =>
    ⟨h.cont.mono hsub, h.cont_u.mono hsub, h.cont_v.mono hsub, fun u v hm => h.deriv_u u v (hsub hm),
      fun u v hm => h.deriv_v u v (hsub hm)⟩
  { S with
    D := D', D_sub := hsub.trans S.D_sub, D_init := hi, D_past := hp, D_open := ho
    r_C1 := hr S.r_C1, lam_C1 := hr S.lam_C1, nu_C1 := hr S.nu_C1, φ_C1 := hr S.φ_C1, φu_C1 := hr S.φu_C1
    φv_C1 := hr S.φv_C1, Om_C1 := hr S.Om_C1
    Om_pos := fun u v h => S.Om_pos u v (hsub h), r_centre := fun u h => S.r_centre u (hsub h)
    r_pos := fun u v h => S.r_pos u v (hsub h), eq_uv := fun u v h => S.eq_uv u v (hsub h)
    eq_uu := fun u v h => S.eq_uu u v (hsub h), eq_vv := fun u v h => S.eq_vv u v (hsub h)
    eq_φ := fun u v h => S.eq_φ u v (hsub h) }

/-- (2) `OutgoingComplete` can hold in an incomplete development, but then `IngoingComplete` fails:
flat space cut off at the outgoing cone `u = 1` (the shape of the maximal development when there is a
first singularity on the centre that is not hidden behind an event horizon). It is asymptotically
flat, so `IngoingComplete` cannot be dropped from the main theorem (the conclusion `D = E` fails). -/
theorem outgoing_not_ingoing :
    ∃ S : CauchyDev, S.OutgoingComplete ∧ ¬ S.IngoingComplete ∧ (∀ w, S.AsympFlat w) ∧ S.D ≠ E := by
  have h1 : ∀ x : ℝ, HasDerivAt (fun _ : ℝ => (0 : ℝ)) ((fun _ => (0 : ℝ)) x) x := fun x => hasDerivAt_const x 0
  have h2 : Continuous fun _ : ℝ => (0 : ℝ) := continuous_const
  have h3 : ∀ x : ℝ, (fun _ : ℝ => (0 : ℝ)) (-x) = -(fun _ : ℝ => (0 : ℝ)) x := fun x => by simp
  have ho : IsOpen {q : ℝ × ℝ | q.1 < 1} := isOpen_lt continuous_fst continuous_const
  refine ⟨restrict (flatSlice _ _ h1 h2 h3) {p | p ∈ E ∧ p.1 < 1} (fun p hp => hp.1)
    (fun s hs => ⟨⟨by show 0 ≤ -s + s; linarith, by show -s ≤ s; linarith⟩, by show -s < 1; linarith⟩)
    (fun u v u' v' h h' h4 _ => ⟨h', by have : u < 1 := h.2; show u' < 1; linarith⟩)
    (fun p hp => by
      filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (ho.mem_nhds hp.2)] with q h4 h5
      exact ⟨h4, h5⟩), ?_, ?_, ?_, ?_⟩
  · intro u v0 h C
    have hE : 0 ≤ u + v0 ∧ u ≤ v0 := h.1
    have hC := le_abs_self C
    have hC0 := abs_nonneg C
    refine ⟨v0 + (|C| + 1), by linarith, ⟨⟨by show 0 ≤ u + (v0 + (|C| + 1)); linarith [hE.1],
      by show u ≤ v0 + (|C| + 1); linarith [hE.2]⟩, h.2⟩, ?_⟩
    show C < ∫ _ in v0..(v0 + (|C| + 1)), Real.exp 0 * Real.exp 0
    rw [intervalIntegral.integral_const, smul_eq_mul, Real.exp_zero]
    linarith
  · intro h
    obtain ⟨u, hu, hC⟩ := h 1 zero_le_one (fun hm => by
      have : (1 : ℝ) < 1 := hm.2
      exact lt_irrefl _ this) 2
    have hu1 : u < 1 := hu.2
    change 2 < ∫ _ in (-1 : ℝ)..u, Real.exp 0 * Real.exp 0 at hC
    rw [intervalIntegral.integral_const, smul_eq_mul, Real.exp_zero] at hC
    linarith
  · intro w
    exact (flatSlice_asympFlat_iff _ _ h1 h2 h3 w).2 ⟨0, 0, fun s _ => by simp⟩
  · intro h
    have h5 : ((2, 2) : ℝ × ℝ) ∈ E := ⟨by norm_num, le_rfl⟩
    rw [← h] at h5
    have : (2 : ℝ) < 1 := h5.2
    norm_num at this

end ScalarCollapse.CauchyCheck
