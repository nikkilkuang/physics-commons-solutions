import ScalarCollapse.TrappedMax

/-!
# The hypotheses on a family of data

In `critical_naked_singularity_of_data` only the derivatives `ψ_t'` are assumed to depend continuously
on `t`. Together with the uniform fall-off this is the same as continuity in `C¹` on compact sets
(`ContC1At`).

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.deprecated false
noncomputable section

namespace ScalarCollapse

/-- The family of data `d` is continuous at the parameter `t0` in `C¹` on compact subsets of the cone. -/
def ContC1At (d : ℝ → Data) (t0 : ℝ) : Prop :=
  ∀ V ε : ℝ, 0 < ε → ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
    ∀ v ∈ Icc 1 V, |(d t).ψ v - (d t0).ψ v| ≤ ε ∧ |(d t).dψ v - (d t0).dψ v| ≤ ε

namespace Trapped

/-- the hypothesis `hc` at `t0`: only the derivatives converge -/
def DerConv (d : ℝ → Data) (t0 : ℝ) : Prop :=
  ∀ V ε : ℝ, 0 < ε → ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, ∀ v ∈ Icc 1 V, |(d t).dψ v - (d t0).dψ v| ≤ ε

/-- **under the uniform fall-off `hA` the hypothesis `hc` is equivalent to continuity in `C¹` on
compact sets** (`ω > 0` is enough) -/
theorem hc_iff (d : ℝ → Data) {ω I : ℝ} (hω : 0 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I)
    {t0 : ℝ} (ht0 : t0 ∈ Icc (0 : ℝ) 1) : DerConv d t0 ↔ ContC1At d t0 := by
  refine ⟨fun h V ε hε => ?_, fun h V ε hε => (h V ε hε).mono (fun t ht v hv => (ht v hv).2)⟩
  -- a radius outside of which all data are small
  have ht : Tendsto (fun w : ℝ => (1 + (w - 1) / 2) ^ ω) atTop atTop := by
    refine (tendsto_rpow_atTop hω).comp ?_
    refine tendsto_atTop_mono (fun w => ?_) (tendsto_id.atTop_div_const (by norm_num : (0:ℝ) < 2))
    simp only [id]; linarith
  obtain ⟨W, ⟨hW1, hW2⟩, hW3⟩ := (((ht.eventually_ge_atTop (4 * I / ε)).and
    (eventually_ge_atTop V)).and (eventually_ge_atTop 1)).exists
  have hsmall : ∀ t ∈ Icc (0 : ℝ) 1, |(d t).ψ W| ≤ ε / 4 := by
    intro t htI
    have h1 := hA t htI W hW3
    have h2 : 0 < (1 + (W - 1) / 2) ^ ω := Real.rpow_pos_of_pos (by linarith) _
    have h3 : I ≤ (1 + (W - 1) / 2) ^ ω * (ε / 4) := by
      rw [div_le_iff₀ hε] at hW1; linarith
    exact le_of_mul_le_mul_left (h1.trans h3) h2
  have hε' : 0 < ε / (2 * W) := by positivity
  filter_upwards [h W (ε / (2 * W)) hε', h V ε hε, self_mem_nhdsWithin] with t h1 h2 htI v hv
  refine ⟨?_, h2 v hv⟩
  have hvW : v ≤ W := hv.2.trans hW2
  have hd : |((d t).ψ W - (d t0).ψ W) - ((d t).ψ v - (d t0).ψ v)| ≤ ε / 2 := by
    rcases hvW.eq_or_lt with e | e
    · rw [e, sub_self, abs_zero]; linarith
    · obtain ⟨y, hy, he⟩ := exists_hasDerivAt_eq_slope (fun y => (d t).ψ y - (d t0).ψ y)
        (fun y => (d t).dψ y - (d t0).dψ y) e
        (((d t).cont.sub (d t0).cont).mono (fun y hy => hv.1.trans hy.1))
        (fun y hy => ((d t).deriv y (hv.1.trans_lt hy.1)).sub ((d t0).deriv y (hv.1.trans_lt hy.1)))
      rw [eq_div_iff (sub_pos.2 e).ne'] at he
      rw [← he, abs_mul, abs_of_pos (sub_pos.2 e)]
      have h3 := h1 y ⟨hv.1.trans hy.1.le, hy.2.le⟩
      calc |(d t).dψ y - (d t0).dψ y| * (W - v) ≤ ε / (2 * W) * W :=
            mul_le_mul h3 (by linarith [hv.1]) (sub_pos.2 e).le hε'.le
        _ = ε / 2 := by field_simp
  have h4 := hsmall t htI
  have h5 := hsmall t0 ht0
  rw [abs_le] at h4 h5 hd ⊢
  constructor <;> linarith [h4.1, h4.2, h5.1, h5.2, hd.1, hd.2]

/-- without `hA` the hypothesis `hc` alone is strictly weaker: constants `ψ_t = 0` for `t ≤ 0`, `= 1` for `t > 0` -/
def constData (c : ℝ) : Data where
  ψ := fun _ => c
  dψ := fun _ => 0
  cont := continuousOn_const
  dcont := continuousOn_const
  deriv := fun v _ => hasDerivAt_const v c

theorem hc_weaker : DerConv (fun t => constData (if t ≤ 0 then 0 else 1)) 0 ∧
    ¬ ContC1At (fun t => constData (if t ≤ 0 then 0 else 1)) 0 := by
  constructor
  · intro V ε hε
    refine Eventually.of_forall (fun t v _ => ?_)
    change |(0:ℝ) - 0| ≤ ε
    simp [hε.le]
  · intro h
    have h1 := h 1 (1 / 2) (by norm_num)
    have h2 : (𝓝[Ioc (0:ℝ) 1] 0).NeBot := by
      rw [← mem_closure_iff_nhdsWithin_neBot, closure_Ioc (by norm_num)]; exact ⟨le_rfl, zero_le_one⟩
    have h3 : ∀ᶠ t in 𝓝[Ioc (0:ℝ) 1] 0, False := by
      have h4 := h1.filter_mono (nhdsWithin_mono 0 (Ioc_subset_Icc_self : Ioc (0:ℝ) 1 ⊆ Icc 0 1))
      filter_upwards [h4, self_mem_nhdsWithin] with t ht htI
      have h5 := (ht 1 ⟨le_rfl, le_rfl⟩).1
      change |(if t ≤ 0 then (0:ℝ) else 1) - (if (0:ℝ) ≤ 0 then (0:ℝ) else 1)| ≤ 1 / 2 at h5
      rw [if_neg (not_le.2 htI.1), if_pos le_rfl] at h5
      norm_num at h5
    exact h3.exists.elim (fun _ h => h)

/-- `1 + (v-1)/2 = 1 + r` on the initial cone of every normalised development -/
theorem one_add_r (S : Development) (hn : S.Normalised) {v : ℝ} (hv : 1 ≤ v) :
    1 + (v - 1) / 2 = 1 + S.r 1 v := by rw [LocMain.r_one hn hv]

/-- Theorem B with the hypotheses in the form of the text: continuity in `C¹` on compact sets
and `|ψ_t| ≤ I (1+r)^(-ω)`, `|ψ_t'| ≤ I (1+r)^(-ω-1)`, `r = (v-1)/2` -/
theorem B_informal (d : ℝ → Data) (S : ℝ → Development)
    (hS : ∀ t ∈ Icc (0 : ℝ) 1, (S t).IsMaximalOf (d t).ψ) (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ContC1At d t0)
    {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ r, 0 ≤ r → |(d t).ψ (2 * r + 1)| ≤ I * (1 + r) ^ (-ω) ∧
      |(d t).dψ (2 * r + 1)| ≤ I * (1 + r) ^ (-ω - 1))
    (h0 : (S 0).IngoingComplete) (h1 : ¬ (S 1).IngoingComplete) :
    ∃ ts us, IsLUB {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} ts ∧ ts ∈ Icc (0 : ℝ) 1 ∧
      ¬ (S ts).IngoingComplete ∧ (S ts).NakedSingularity us := by
  have hne : (0 : ℝ) ∈ {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} := ⟨⟨le_rfl, zero_le_one⟩, h0⟩
  have hbd : BddAbove {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} := ⟨1, fun t ht => ht.1.2⟩
  obtain ⟨us, h⟩ := critical_naked_singularity_of_data d S hS
    (fun t0 ht0 V ε hε => (hc t0 ht0 V ε hε).mono (fun t ht v hv => (ht v hv).2)) hω (I := I)
    (fun t ht v hv => by
      obtain ⟨a, b⟩ := hA t ht ((v - 1) / 2) (by linarith)
      have e : 2 * ((v - 1) / 2) + 1 = v := by ring
      rw [e] at a b
      have hp : 0 < 1 + (v - 1) / 2 := by linarith
      have h1 : 0 < (1 + (v - 1) / 2) ^ ω := Real.rpow_pos_of_pos hp _
      have h2 : 0 < (1 + (v - 1) / 2) ^ (ω + 1) := Real.rpow_pos_of_pos hp _
      rw [Real.rpow_neg hp.le, ← div_eq_mul_inv, le_div_iff₀ h1] at a
      rw [show -ω - 1 = -(ω + 1) by ring, Real.rpow_neg hp.le, ← div_eq_mul_inv, le_div_iff₀ h2] at b
      exact ⟨by linarith, by linarith⟩) h0 h1
  refine ⟨_, us, isLUB_csSup ⟨0, hne⟩ hbd, ⟨le_csSup hbd hne, csSup_le ⟨0, hne⟩ (fun t ht => ht.1.2)⟩,
    fun hcon => ?_, h⟩
  have h2 : ((us, us) : ℝ × ℝ) ∈ Q := ⟨h.one_lt.le, le_rfl⟩
  rw [← (Development.ingoingComplete_iff _).1 hcon, h.domain] at h2
  exact lt_irrefl _ h2.2.1

end Trapped

end ScalarCollapse
