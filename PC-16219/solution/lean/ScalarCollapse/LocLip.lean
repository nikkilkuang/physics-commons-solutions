import ScalarCollapse.LocBasic

/-!
# Lipschitz bounds of the functionals on one cone

The functionals `Fl`, `Fa`, `r`, `m` are Lipschitz functions of `(l, a)` in the sup norm on
`[u, v]`, with one constant for all functions with `1/N ≤ l ≤ 1`, `|a| ≤ N` and all intervals of
length at most `W`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

/-- Continuous functions on `[u, v]` with `1/N ≤ l ≤ 1`, `|a| ≤ N`. -/
structure Slice (N u v : ℝ) (l a : ℝ → ℝ) : Prop where
  cont_l : ContinuousOn l (Icc u v)
  cont_a : ContinuousOn a (Icc u v)
  lower : ∀ y ∈ Icc u v, 1 / N ≤ l y
  upper : ∀ y ∈ Icc u v, l y ≤ 1
  abs_a : ∀ y ∈ Icc u v, |a y| ≤ N

/-! ### Functionals of order `k` at the vertex of the cone -/

namespace LocLip

/-- The interval `[u, v]` has length at most `W`, and `l`, `a` are as in `Slice`. -/
structure Dat (N W u v : ℝ) (l a : ℝ → ℝ) : Prop where
  le : u ≤ v
  len : v - u ≤ W
  sl : Slice N u v l a

/-- Two pairs as in `Dat`, at distance at most `δ` in the sup norm on `[u, v]`. -/
structure Dat2 (N W u v δ : ℝ) (l a l' a' : ℝ → ℝ) : Prop where
  fst : Dat N W u v l a
  snd : Dat N W u v l' a'
  dl : ∀ y ∈ Icc u v, |l y - l' y| ≤ δ
  da : ∀ y ∈ Icc u v, |a y - a' y| ≤ δ

/-- The functional `Φ l a u v` of the restrictions of `l`, `a` to `[u, v]` is continuous in `v`,
`O((v-u)^k)`, and Lipschitz in `(l, a)` with the weight `(v-u)^k`; the constants depend only on
`N` and `W`. -/
structure Cls (N W : ℝ) (k : ℕ) (Φ : (ℝ → ℝ) → (ℝ → ℝ) → ℝ → ℝ → ℝ) : Prop where
  cont : ∀ {u v : ℝ} {l a : ℝ → ℝ}, Dat N W u v l a → ContinuousOn (Φ l a u) (Icc u v)
  bd : ∃ C, 0 ≤ C ∧ ∀ {u v : ℝ} {l a : ℝ → ℝ}, Dat N W u v l a → |Φ l a u v| ≤ C * (v - u) ^ k
  lip : ∃ C, 0 ≤ C ∧ ∀ {u v δ : ℝ} {l a l' a' : ℝ → ℝ}, Dat2 N W u v δ l a l' a' →
    |Φ l a u v - Φ l' a' u v| ≤ C * δ * (v - u) ^ k

variable {N W u v δ : ℝ} {l a l' a' : ℝ → ℝ} {Φ Ψ : (ℝ → ℝ) → (ℝ → ℝ) → ℝ → ℝ → ℝ} {j k : ℕ}

lemma Dat.mono (H : Dat N W u v l a) {y : ℝ} (hy : y ∈ Icc u v) : Dat N W u y l a where
  le := hy.1
  len := by linarith [hy.2, H.len]
  sl :=
    { cont_l := H.sl.cont_l.mono (Icc_subset_Icc_right hy.2)
      cont_a := H.sl.cont_a.mono (Icc_subset_Icc_right hy.2)
      lower := fun z hz => H.sl.lower z (Icc_subset_Icc_right hy.2 hz)
      upper := fun z hz => H.sl.upper z (Icc_subset_Icc_right hy.2 hz)
      abs_a := fun z hz => H.sl.abs_a z (Icc_subset_Icc_right hy.2 hz) }

lemma Dat2.mono (H : Dat2 N W u v δ l a l' a') {y : ℝ} (hy : y ∈ Icc u v) :
    Dat2 N W u y δ l a l' a' where
  fst := H.fst.mono hy
  snd := H.snd.mono hy
  dl := fun z hz => H.dl z (Icc_subset_Icc_right hy.2 hz)
  da := fun z hz => H.da z (Icc_subset_Icc_right hy.2 hz)

lemma Dat2.nonneg (H : Dat2 N W u v δ l a l' a') : 0 ≤ δ :=
  (abs_nonneg _).trans (H.dl u (left_mem_Icc.2 H.fst.le))

/-! ### Closure properties -/

lemma Cls.const (c : ℝ) : Cls N W 0 (fun _ _ _ _ => c) where
  cont := fun _ => continuousOn_const
  bd := ⟨|c|, abs_nonneg c, fun _ => by simp⟩
  lip := ⟨0, le_rfl, fun _ => by simp⟩

lemma Cls.congr (h : Cls N W k Φ) (he : ∀ l a u v, Ψ l a u v = Φ l a u v) : Cls N W k Ψ := by
  have e : Ψ = Φ := by
    funext l a u v
    exact he l a u v
  rw [e]
  exact h

lemma Cls.add (h : Cls N W k Φ) (h' : Cls N W k Ψ) :
    Cls N W k (fun l a u v => Φ l a u v + Ψ l a u v) where
  cont := fun H => (h.cont H).add (h'.cont H)
  bd := by
    obtain ⟨C, hC, hb⟩ := h.bd
    obtain ⟨D, hD, hb'⟩ := h'.bd
    refine ⟨C + D, by positivity, fun {u v l a} H => ?_⟩
    have h1 := hb H
    have h2 := hb' H
    calc |Φ l a u v + Ψ l a u v| ≤ |Φ l a u v| + |Ψ l a u v| := abs_add_le _ _
      _ ≤ C * (v - u) ^ k + D * (v - u) ^ k := add_le_add h1 h2
      _ = (C + D) * (v - u) ^ k := by ring
  lip := by
    obtain ⟨C, hC, hb⟩ := h.lip
    obtain ⟨D, hD, hb'⟩ := h'.lip
    refine ⟨C + D, by positivity, fun {u v δ l a l' a'} H => ?_⟩
    have h1 := hb H
    have h2 := hb' H
    have e : Φ l a u v + Ψ l a u v - (Φ l' a' u v + Ψ l' a' u v) =
        (Φ l a u v - Φ l' a' u v) + (Ψ l a u v - Ψ l' a' u v) := by ring
    rw [e]
    calc |(Φ l a u v - Φ l' a' u v) + (Ψ l a u v - Ψ l' a' u v)|
        ≤ |Φ l a u v - Φ l' a' u v| + |Ψ l a u v - Ψ l' a' u v| := abs_add_le _ _
      _ ≤ C * δ * (v - u) ^ k + D * δ * (v - u) ^ k := add_le_add h1 h2
      _ = (C + D) * δ * (v - u) ^ k := by ring

lemma Cls.mul (h : Cls N W j Φ) (h' : Cls N W k Ψ) :
    Cls N W (j + k) (fun l a u v => Φ l a u v * Ψ l a u v) where
  cont := fun H => (h.cont H).mul (h'.cont H)
  bd := by
    obtain ⟨C, hC, hb⟩ := h.bd
    obtain ⟨D, hD, hb'⟩ := h'.bd
    refine ⟨C * D, by positivity, fun {u v l a} H => ?_⟩
    have hw : 0 ≤ v - u := sub_nonneg.2 H.le
    rw [abs_mul]
    calc |Φ l a u v| * |Ψ l a u v| ≤ (C * (v - u) ^ j) * (D * (v - u) ^ k) :=
          mul_le_mul (hb H) (hb' H) (abs_nonneg _) (by positivity)
      _ = C * D * (v - u) ^ (j + k) := by rw [pow_add]; ring
  lip := by
    obtain ⟨C, hC, hb⟩ := h.bd
    obtain ⟨D, hD, hb'⟩ := h'.bd
    obtain ⟨C₁, hC₁, hl⟩ := h.lip
    obtain ⟨D₁, hD₁, hl'⟩ := h'.lip
    refine ⟨C * D₁ + D * C₁, by positivity, fun {u v δ l a l' a'} H => ?_⟩
    have hw : 0 ≤ v - u := sub_nonneg.2 H.fst.le
    have hδ := H.nonneg
    have h1 := hb H.fst
    have h2 := hl' H
    have h3 := hb' H.snd
    have h4 := hl H
    have e : Φ l a u v * Ψ l a u v - Φ l' a' u v * Ψ l' a' u v =
        Φ l a u v * (Ψ l a u v - Ψ l' a' u v) + Ψ l' a' u v * (Φ l a u v - Φ l' a' u v) := by ring
    rw [e]
    calc |Φ l a u v * (Ψ l a u v - Ψ l' a' u v) + Ψ l' a' u v * (Φ l a u v - Φ l' a' u v)|
        ≤ |Φ l a u v| * |Ψ l a u v - Ψ l' a' u v| +
          |Ψ l' a' u v| * |Φ l a u v - Φ l' a' u v| := by
          rw [← abs_mul, ← abs_mul]; exact abs_add_le _ _
      _ ≤ (C * (v - u) ^ j) * (D₁ * δ * (v - u) ^ k) +
          (D * (v - u) ^ k) * (C₁ * δ * (v - u) ^ j) :=
          add_le_add (mul_le_mul h1 h2 (abs_nonneg _) (by positivity))
            (mul_le_mul h3 h4 (abs_nonneg _) (by positivity))
      _ = (C * D₁ + D * C₁) * δ * (v - u) ^ (j + k) := by rw [pow_add]; ring

lemma Cls.const_mul (c : ℝ) (h : Cls N W k Φ) : Cls N W k (fun l a u v => c * Φ l a u v) := by
  have h1 := (Cls.const (N := N) (W := W) c).mul h
  rw [Nat.zero_add] at h1
  exact h1

/-- The order can be lowered, as the length of the interval is bounded. -/
lemma Cls.lower (h : Cls N W (j + k) Φ) : Cls N W k Φ where
  cont := h.cont
  bd := by
    obtain ⟨C, hC, hb⟩ := h.bd
    refine ⟨C * |W| ^ j, by positivity, fun {u v l a} H => ?_⟩
    have hw : 0 ≤ v - u := sub_nonneg.2 H.le
    have hW : v - u ≤ |W| := H.len.trans (le_abs_self W)
    calc |Φ l a u v| ≤ C * (v - u) ^ (j + k) := hb H
      _ = C * (v - u) ^ j * (v - u) ^ k := by rw [pow_add]; ring
      _ ≤ C * |W| ^ j * (v - u) ^ k := by gcongr
  lip := by
    obtain ⟨C, hC, hb⟩ := h.lip
    refine ⟨C * |W| ^ j, by positivity, fun {u v δ l a l' a'} H => ?_⟩
    have hw : 0 ≤ v - u := sub_nonneg.2 H.fst.le
    have hW : v - u ≤ |W| := H.fst.len.trans (le_abs_self W)
    have hδ := H.nonneg
    calc |Φ l a u v - Φ l' a' u v| ≤ C * δ * (v - u) ^ (j + k) := hb H
      _ = C * (v - u) ^ j * δ * (v - u) ^ k := by rw [pow_add]; ring
      _ ≤ C * |W| ^ j * δ * (v - u) ^ k := by gcongr

/-- An integral is of one order better. -/
lemma Cls.int (h : Cls N W k Φ) : Cls N W (k + 1) (fun l a u v => ∫ y in u..v, Φ l a u y) where
  cont := fun {u v l a} H => by
    have h1 := intervalIntegral.continuousOn_primitive_interval' (μ := volume)
      ((h.cont H).intervalIntegrable_of_Icc H.le) (left_mem_uIcc (a := u) (b := v))
    rwa [uIcc_of_le H.le] at h1
  bd := by
    obtain ⟨C, hC, hb⟩ := h.bd
    refine ⟨C, hC, fun {u v l a} H => ?_⟩
    have hw : 0 ≤ v - u := sub_nonneg.2 H.le
    have h1 : ∀ y ∈ uIoc u v, ‖Φ l a u y‖ ≤ C * (v - u) ^ k := by
      intro y hy
      rw [uIoc_of_le H.le] at hy
      have hy' : y ∈ Icc u v := ⟨hy.1.le, hy.2⟩
      have h2 : 0 ≤ y - u := sub_nonneg.2 hy'.1
      have h3 : y - u ≤ v - u := sub_le_sub_right hy'.2 u
      rw [Real.norm_eq_abs]
      calc |Φ l a u y| ≤ C * (y - u) ^ k := hb (H.mono hy')
        _ ≤ C * (v - u) ^ k := by gcongr
    have h4 := intervalIntegral.norm_integral_le_of_norm_le_const h1
    rw [Real.norm_eq_abs, abs_of_nonneg hw] at h4
    calc |∫ y in u..v, Φ l a u y| ≤ C * (v - u) ^ k * (v - u) := h4
      _ = C * (v - u) ^ (k + 1) := by rw [pow_succ]; ring
  lip := by
    obtain ⟨C, hC, hb⟩ := h.lip
    refine ⟨C, hC, fun {u v δ l a l' a'} H => ?_⟩
    have hle := H.fst.le
    have hw : 0 ≤ v - u := sub_nonneg.2 hle
    have hδ := H.nonneg
    have h1 : ∀ y ∈ uIoc u v, ‖Φ l a u y - Φ l' a' u y‖ ≤ C * δ * (v - u) ^ k := by
      intro y hy
      rw [uIoc_of_le hle] at hy
      have hy' : y ∈ Icc u v := ⟨hy.1.le, hy.2⟩
      have h2 : 0 ≤ y - u := sub_nonneg.2 hy'.1
      have h3 : y - u ≤ v - u := sub_le_sub_right hy'.2 u
      rw [Real.norm_eq_abs]
      calc |Φ l a u y - Φ l' a' u y| ≤ C * δ * (y - u) ^ k := hb (H.mono hy')
        _ ≤ C * δ * (v - u) ^ k := by gcongr
    have h4 := intervalIntegral.norm_integral_le_of_norm_le_const h1
    rw [Real.norm_eq_abs, abs_of_nonneg hw, intervalIntegral.integral_sub
      ((h.cont H.fst).intervalIntegrable_of_Icc hle)
      ((h.cont H.snd).intervalIntegrable_of_Icc hle)] at h4
    calc |(∫ y in u..v, Φ l a u y) - ∫ y in u..v, Φ l' a' u y| ≤ C * δ * (v - u) ^ k * (v - u) := h4
      _ = C * δ * (v - u) ^ (k + 1) := by rw [pow_succ]; ring

/-- The exponential of a bounded functional. -/
lemma Cls.exp (h : Cls N W k Φ) : Cls N W 0 (fun l a u v => Real.exp (Φ l a u v)) := by
  have h0 : Cls N W 0 Φ := Cls.lower (j := k) (by rwa [Nat.add_zero])
  obtain ⟨C, hC, hb⟩ := h0.bd
  obtain ⟨D, hD, hl⟩ := h0.lip
  have hb' : ∀ {u v : ℝ} {l a : ℝ → ℝ}, Dat N W u v l a → Φ l a u v ≤ C := by
    intro u v l a H
    have h1 := hb H
    rw [pow_zero, mul_one] at h1
    exact (le_abs_self _).trans h1
  have key : ∀ x y : ℝ, x ≤ C → Real.exp x - Real.exp y ≤ Real.exp C * |x - y| := by
    intro x y hx
    have h1 : 1 + (y - x) ≤ Real.exp (y - x) := by linarith [Real.add_one_le_exp (y - x)]
    have h2 : Real.exp y = Real.exp x * Real.exp (y - x) := by
      rw [← Real.exp_add]; congr 1; ring
    calc Real.exp x - Real.exp y = Real.exp x * (1 - Real.exp (y - x)) := by rw [h2]; ring
      _ ≤ Real.exp x * |x - y| := by
          refine mul_le_mul_of_nonneg_left ?_ (Real.exp_pos x).le
          linarith [le_abs_self (x - y)]
      _ ≤ Real.exp C * |x - y| :=
          mul_le_mul_of_nonneg_right (Real.exp_le_exp.2 hx) (abs_nonneg _)
  refine ⟨fun H => (h.cont H).rexp, ⟨Real.exp C, (Real.exp_pos C).le, fun {u v l a} H => ?_⟩,
    ⟨Real.exp C * D, by positivity, fun {u v δ l a l' a'} H => ?_⟩⟩
  · rw [pow_zero, mul_one, abs_of_pos (Real.exp_pos _)]
    exact Real.exp_le_exp.2 (hb' H)
  · have h1 := key _ (Φ l' a' u v) (hb' H.fst)
    have h2 := key _ (Φ l a u v) (hb' H.snd)
    have h3 := hl H
    rw [abs_sub_comm] at h2
    have h4 : |Real.exp (Φ l a u v) - Real.exp (Φ l' a' u v)| ≤
        Real.exp C * |Φ l a u v - Φ l' a' u v| := abs_sub_le_iff.2 ⟨h1, h2⟩
    calc |Real.exp (Φ l a u v) - Real.exp (Φ l' a' u v)|
        ≤ Real.exp C * |Φ l a u v - Φ l' a' u v| := h4
      _ ≤ Real.exp C * (D * δ * (v - u) ^ 0) :=
          mul_le_mul_of_nonneg_left h3 (Real.exp_pos C).le
      _ = Real.exp C * D * δ * (v - u) ^ 0 := by ring

/-! ### Division by `r` -/

lemma Dat.pos_l (hN : 1 ≤ N) (H : Dat N W u v l a) {y : ℝ} (hy : y ∈ Icc u v) : 0 < l y :=
  (by positivity : (0 : ℝ) < 1 / N).trans_le (H.sl.lower y hy)

lemma cls_l (hN : 1 ≤ N) : Cls N W 0 (fun l _ _ y => l y) where
  cont := fun H => H.sl.cont_l
  bd := ⟨1, zero_le_one, fun {u v l a} H => by
    have hv := right_mem_Icc.2 H.le
    rw [pow_zero, mul_one, abs_of_pos (H.pos_l hN hv)]
    exact H.sl.upper v hv⟩
  lip := ⟨1, zero_le_one, fun {u v δ l a l' a'} H => by
    rw [pow_zero, mul_one, one_mul]
    exact H.dl v (right_mem_Icc.2 H.fst.le)⟩

lemma cls_l0 (hN : 1 ≤ N) : Cls N W 0 (fun l _ u _ => l u) where
  cont := fun _ => continuousOn_const
  bd := ⟨1, zero_le_one, fun {u v l a} H => by
    have hu := left_mem_Icc.2 H.le
    rw [pow_zero, mul_one, abs_of_pos (H.pos_l hN hu)]
    exact H.sl.upper u hu⟩
  lip := ⟨1, zero_le_one, fun {u v δ l a l' a'} H => by
    rw [pow_zero, mul_one, one_mul]
    exact H.dl u (left_mem_Icc.2 H.fst.le)⟩

lemma cls_a (hN : 1 ≤ N) : Cls N W 0 (fun _ a _ y => a y) where
  cont := fun H => H.sl.cont_a
  bd := ⟨N, zero_le_one.trans hN, fun {u v l a} H => by
    rw [pow_zero, mul_one]
    exact H.sl.abs_a v (right_mem_Icc.2 H.le)⟩
  lip := ⟨1, zero_le_one, fun {u v δ l a l' a'} H => by
    rw [pow_zero, mul_one, one_mul]
    exact H.da v (right_mem_Icc.2 H.fst.le)⟩

/-- `r` -/
lemma cls_R (hN : 1 ≤ N) : Cls N W 1 (fun l _ u v => sR l u v) := (cls_l hN).int

lemma Dat.r_lower (H : Dat N W u v l a) : (v - u) / N ≤ sR l u v := by
  have h1 : ∫ _ in u..v, (1 / N : ℝ) ≤ ∫ y in u..v, l y :=
    intervalIntegral.integral_mono_on H.le intervalIntegrable_const
      (H.sl.cont_l.intervalIntegrable_of_Icc H.le) H.sl.lower
  rw [intervalIntegral.integral_const, smul_eq_mul, mul_one_div] at h1
  exact h1

/-- A quotient by `r` is of one order less. -/
lemma Cls.div_r (hN : 1 ≤ N) (h : Cls N W (k + 2) Φ) :
    Cls N W (k + 1) (fun l a u v => Φ l a u v / sR l u v) := by
  have hN0 : 0 < N := zero_lt_one.trans_le hN
  obtain ⟨C, hC, hb⟩ := h.bd
  obtain ⟨D, hD, hl⟩ := h.lip
  obtain ⟨E, hE, hr⟩ := (cls_R (W := W) hN).lip
  have hb' : ∀ {u v : ℝ} {l a : ℝ → ℝ}, Dat N W u v l a →
      |Φ l a u v / sR l u v| ≤ C * N * (v - u) ^ (k + 1) := by
    intro u v l a H
    have h1 := H.r_lower
    rcases H.le.eq_or_lt with h0 | h0
    · have h2 : sR l u v = 0 := by rw [h0]; exact intervalIntegral.integral_same
      have h3 : 0 ≤ v - u := sub_nonneg.2 H.le
      rw [h2, div_zero, abs_zero]
      positivity
    · have h2 : 0 < v - u := sub_pos.2 h0
      have h3 : 0 < sR l u v := (div_pos h2 hN0).trans_le h1
      rw [abs_div, abs_of_pos h3, div_le_iff₀ h3]
      calc |Φ l a u v| ≤ C * (v - u) ^ (k + 2) := hb H
        _ = C * N * (v - u) ^ (k + 1) * ((v - u) / N) := by field_simp; ring
        _ ≤ C * N * (v - u) ^ (k + 1) * sR l u v :=
            mul_le_mul_of_nonneg_left h1 (by positivity)
  refine ⟨fun {u v l a} H => ?_, ⟨C * N, by positivity, hb'⟩,
    ⟨(D + C * N * E) * N, by positivity, fun {u v δ l a l' a'} H => ?_⟩⟩
  · intro y hy
    rcases hy.1.eq_or_lt with h0 | h0
    · subst h0
      have h1 : Φ l a u u / sR l u u = 0 := by
        have h2 : sR l u u = 0 := intervalIntegral.integral_same
        rw [h2, div_zero]
      have h3 : Tendsto (fun y => C * N * (y - u) ^ (k + 1)) (𝓝[Icc u v] u) (𝓝 0) := by
        have h4 : Continuous (fun y : ℝ => C * N * (y - u) ^ (k + 1)) := by fun_prop
        have h5 := (h4.tendsto u).mono_left (nhdsWithin_le_nhds (s := Icc u v))
        simpa using h5
      change Tendsto (fun y => Φ l a u y / sR l u y) (𝓝[Icc u v] u) (𝓝 (Φ l a u u / sR l u u))
      rw [h1]
      refine squeeze_zero_norm' ?_ h3
      filter_upwards [self_mem_nhdsWithin] with y hy
      rw [Real.norm_eq_abs]
      exact hb' (H.mono hy)
    · have h1 : 0 < sR l u y :=
        (div_pos (sub_pos.2 h0) hN0).trans_le (H.mono hy).r_lower
      exact ContinuousWithinAt.div (h.cont H y hy) ((cls_R (W := W) hN).cont H y hy) h1.ne'
  · have hle := H.fst.le
    have hδ := H.nonneg
    rcases hle.eq_or_lt with h0 | h0
    · have h2 : sR l u v = 0 := by rw [h0]; exact intervalIntegral.integral_same
      have h3 : sR l' u v = 0 := by rw [h0]; exact intervalIntegral.integral_same
      have h4 : 0 ≤ v - u := sub_nonneg.2 hle
      rw [h2, h3, div_zero, div_zero, sub_zero, abs_zero]
      positivity
    · have hw : 0 < v - u := sub_pos.2 h0
      have h1 := H.fst.r_lower
      have h1' := H.snd.r_lower
      have h3 : 0 < sR l u v := (div_pos hw hN0).trans_le h1
      have h3' : 0 < sR l' u v := (div_pos hw hN0).trans_le h1'
      have h4 := hl H
      have h5 := hb' H.snd
      have h6 := hr H
      rw [pow_one] at h6
      have e : Φ l a u v / sR l u v - Φ l' a' u v / sR l' u v =
          ((Φ l a u v - Φ l' a' u v) - Φ l' a' u v / sR l' u v * (sR l u v - sR l' u v)) /
            sR l u v := by
        field_simp
        ring
      rw [e, abs_div, abs_of_pos h3, div_le_iff₀ h3]
      calc |(Φ l a u v - Φ l' a' u v) - Φ l' a' u v / sR l' u v * (sR l u v - sR l' u v)|
          ≤ |Φ l a u v - Φ l' a' u v| + |Φ l' a' u v / sR l' u v| * |sR l u v - sR l' u v| := by
            rw [← abs_mul]; exact abs_sub _ _
        _ ≤ D * δ * (v - u) ^ (k + 2) + C * N * (v - u) ^ (k + 1) * (E * δ * (v - u)) :=
            add_le_add h4 (mul_le_mul h5 h6 (abs_nonneg _) (by positivity))
        _ = (D + C * N * E) * N * δ * (v - u) ^ (k + 1) * ((v - u) / N) := by field_simp; ring
        _ ≤ (D + C * N * E) * N * δ * (v - u) ^ (k + 1) * sR l u v :=
            mul_le_mul_of_nonneg_left h1 (by positivity)

/-! ### The functionals -/

/-- `θ` -/
lemma cls_T (hN : 1 ≤ N) : Cls N W 1 (fun l a u v => sT l a u v) :=
  Cls.div_r (k := 0) hN (((cls_R hN).mul (cls_a hN)).mul (cls_l hN)).int

/-- `θ² l` -/
lemma cls_T2l (hN : 1 ≤ N) : Cls N W 2 (fun l a u v => sT l a u v ^ 2 * l v) :=
  (((cls_T hN).mul (cls_T hN)).mul (cls_l hN)).congr (fun l a u v => by rw [pow_two])

/-- `∫ θ² l / r` -/
lemma cls_X (hN : 1 ≤ N) :
    Cls N W 2 (fun l a u v => ∫ y in u..v, sT l a u y ^ 2 * l y / sR l u y) :=
  (Cls.div_r (k := 0) hN (cls_T2l hN)).int

/-- `g` -/
lemma cls_G (hN : 1 ≤ N) : Cls N W 0 (fun l a u v => sG l a u v) := (cls_X hN).exp

/-- `1/g` -/
lemma cls_Gi (hN : 1 ≤ N) : Cls N W 0 (fun l a u v => (sG l a u v)⁻¹) :=
  ((cls_X hN).const_mul (-1)).exp.congr (fun l a u v => by
    unfold sG
    rw [← Real.exp_neg, neg_one_mul])

/-- `h` -/
lemma cls_H (hN : 1 ≤ N) : Cls N W 1 (fun l a u v => sH l a u v) := by
  have h1 : Cls N W 2 (fun l a u v => sG l a u v * sT l a u v ^ 2 * l v) :=
    (Cls.mul (j := 0) (k := 2) (cls_G hN) (cls_T2l hN)).congr (fun l a u v => by rw [mul_assoc])
  refine (Cls.div_r (k := 0) hN (Cls.div_r (k := 1) hN h1.int)).congr (fun l a u v => ?_)
  unfold sH
  rw [div_div, pow_two]

/-- `ḡ` -/
lemma cls_B (hN : 1 ≤ N) : Cls N W 0 (fun l a u v => sB l a u v) :=
  (Cls.const 1).add (Cls.lower (j := 2) (k := 0) ((cls_H hN).mul (cls_l hN)).int)

/-- the Hawking mass -/
lemma cls_M (hN : 1 ≤ N) : Cls N W 1 (fun l a u v => sM l a u v) := by
  have h1 := (Cls.const (N := N) (W := W) 1).add (((cls_B hN).mul (cls_Gi hN)).const_mul (-1))
  refine (((cls_R hN).mul h1).const_mul (1 / 2)).congr (fun l a u v => ?_)
  unfold sM
  rw [div_eq_mul_inv (sB l a u v)]
  ring

lemma cls_Fl (hN : 1 ≤ N) : Cls N W 1 (fun l a u v => Fl l a u v) := by
  have h1 := Cls.mul (j := 0) (k := 1) ((cls_l hN).mul (cls_l0 (W := W) hN)) (cls_H hN)
  refine (h1.const_mul (-1)).congr (fun l a u v => ?_)
  unfold Fl
  ring

lemma cls_Fa (hN : 1 ≤ N) : Cls N W 1 (fun l a u v => Fa l a u v) := by
  have hT := cls_T (W := W) hN
  have hH := cls_H (W := W) hN
  have h1 : Cls N W 1 (fun l a u v => 2 * (sH l a u v * a v)) :=
    (Cls.mul (j := 1) (k := 0) hH (cls_a hN)).const_mul 2
  have h2 : Cls N W 3 (fun l a u v => sG l a u v * (sT l a u v * (sT l a u v * sT l a u v))) :=
    Cls.mul (j := 0) (k := 3) (cls_G hN) (Cls.mul (j := 1) (k := 2) hT (hT.mul hT))
  have h3 := Cls.div_r (k := 0) hN (Cls.div_r (k := 1) hN h2)
  have h4 : Cls N W 2 (fun l a u v => sH l a u v * sT l a u v) := hH.mul hT
  have h5 := (Cls.div_r (k := 0) hN h4).const_mul (-3)
  refine (Cls.mul (j := 0) (k := 1) (cls_l0 hN) ((h1.add h3).add h5)).congr (fun l a u v => ?_)
  unfold Fa
  rw [div_div]
  ring

end LocLip

open LocLip in
theorem lip_slice {N : ℝ} (hN : 1 ≤ N) (W : ℝ) : ∃ K, 0 ≤ K ∧
    ∀ (u v δ : ℝ) (l a l' a' : ℝ → ℝ), u ≤ v → v - u ≤ W → Slice N u v l a → Slice N u v l' a' →
      (∀ y ∈ Icc u v, |l y - l' y| ≤ δ ∧ |a y - a' y| ≤ δ) →
      |Fl l a u v - Fl l' a' u v| ≤ K * δ ∧ |Fa l a u v - Fa l' a' u v| ≤ K * δ ∧
      |sR l u v - sR l' u v| ≤ K * δ ∧ |sM l a u v - sM l' a' u v| ≤ K * δ ∧
      |Fl l a u v| ≤ K ∧ |Fa l a u v| ≤ K := by
  have cFl : Cls N W 0 (fun l a u v => Fl l a u v) := Cls.lower (j := 1) (cls_Fl hN)
  have cFa : Cls N W 0 (fun l a u v => Fa l a u v) := Cls.lower (j := 1) (cls_Fa hN)
  have cR : Cls N W 0 (fun l _ u v => sR l u v) := Cls.lower (j := 1) (cls_R hN)
  have cM : Cls N W 0 (fun l a u v => sM l a u v) := Cls.lower (j := 1) (cls_M hN)
  obtain ⟨K₁, h₁, H₁⟩ := cFl.lip
  obtain ⟨K₂, h₂, H₂⟩ := cFa.lip
  obtain ⟨K₃, h₃, H₃⟩ := cR.lip
  obtain ⟨K₄, h₄, H₄⟩ := cM.lip
  obtain ⟨K₅, h₅, H₅⟩ := cFl.bd
  obtain ⟨K₆, h₆, H₆⟩ := cFa.bd
  refine ⟨K₁ + K₂ + K₃ + K₄ + K₅ + K₆, by positivity, ?_⟩
  intro u v δ l a l' a' huv hW hs hs' hd
  have D : Dat2 N W u v δ l a l' a' :=
    ⟨⟨huv, hW, hs⟩, ⟨huv, hW, hs'⟩, fun y hy => (hd y hy).1, fun y hy => (hd y hy).2⟩
  have hδ := D.nonneg
  have g₁ := H₁ D
  have g₂ := H₂ D
  have g₃ := H₃ D
  have g₄ := H₄ D
  have g₅ := H₅ D.fst
  have g₆ := H₆ D.fst
  rw [pow_zero, mul_one] at g₁ g₂ g₃ g₄ g₅ g₆
  refine ⟨g₁.trans ?_, g₂.trans ?_, g₃.trans ?_, g₄.trans ?_, g₅.trans ?_, g₆.trans ?_⟩
  · exact mul_le_mul_of_nonneg_right (by linarith) hδ
  · exact mul_le_mul_of_nonneg_right (by linarith) hδ
  · exact mul_le_mul_of_nonneg_right (by linarith) hδ
  · exact mul_le_mul_of_nonneg_right (by linarith) hδ
  · linarith
  · linarith

/-- The same for the truncated right sides, without bounds of `l`, `a`. -/
theorem lip_trunc {N : ℝ} (hN : 1 ≤ N) (W : ℝ) : ∃ K, 0 ≤ K ∧
    ∀ (u v δ : ℝ) (l a l' a' : ℝ → ℝ), u ≤ v → v - u ≤ W →
      ContinuousOn l (Icc u v) → ContinuousOn a (Icc u v) →
      ContinuousOn l' (Icc u v) → ContinuousOn a' (Icc u v) →
      (∀ y ∈ Icc u v, |l y - l' y| ≤ δ ∧ |a y - a' y| ≤ δ) →
      |FlT N l a u v - FlT N l' a' u v| ≤ K * δ ∧ |FaT N l a u v - FaT N l' a' u v| ≤ K * δ ∧
      |FlT N l a u v| ≤ K ∧ |FaT N l a u v| ≤ K := by
  obtain ⟨K, hK, H⟩ := lip_slice hN W
  refine ⟨K, hK, ?_⟩
  intro u v δ l a l' a' huv hW cl ca cl' ca' hd
  have ctl : Continuous (tl N) := by unfold tl; fun_prop
  have cta : Continuous (ta N) := by unfold ta; fun_prop
  have hs : ∀ {f b : ℝ → ℝ}, ContinuousOn f (Icc u v) → ContinuousOn b (Icc u v) →
      Slice N u v (fun y => tl N (f y)) (fun y => ta N (b y)) := fun {f b} hf hb =>
    { cont_l := ctl.comp_continuousOn hf
      cont_a := cta.comp_continuousOn hb
      lower := fun y _ => (tl_pos hN (f y)).1
      upper := fun y _ => (tl_pos hN (f y)).2.2
      abs_a := fun y _ => ta_abs hN (b y) }
  obtain ⟨g₁, g₂, -, -, g₅, g₆⟩ := H u v δ _ _ _ _ huv hW (hs cl ca) (hs cl' ca')
    (fun y hy => ⟨(tl_lip N (l y) (l' y)).trans (hd y hy).1,
      (ta_lip N (a y) (a' y)).trans (hd y hy).2⟩)
  exact ⟨g₁, g₂, g₅, g₆⟩

end Loc
end ScalarCollapse
