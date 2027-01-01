import ScalarCollapse.HalvingDefs
import ScalarCollapse.Window

/-!
# Proposition 4, Step 3, first part

General lemmas, the window found by the pigeonhole principle, and the function `K`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace Step3

/-! ### General lemmas -/

/-- `abs_barrier_strict` in the backward direction. -/
lemma abs_barrier_back {F G F' G' : ℝ → ℝ} {a b : ℝ}
    (hFc : ContinuousOn F (Icc a b)) (hGc : ContinuousOn G (Icc a b))
    (hFd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x) (hGd : ∀ x ∈ Ioo a b, HasDerivAt G (G' x) x)
    (hG : ∀ x ∈ Icc a b, 0 ≤ G x)
    (h0 : |F b| < G b) (h : ∀ x ∈ Ioo a b, |F x| = G x → |F' x| < -G' x) :
    ∀ x ∈ Icc a b, |F x| ≤ G x := by
  have hm : MapsTo (fun s : ℝ => -s) (Icc (-b) (-a)) (Icc a b) :=
    fun s hs => ⟨by linarith [hs.2], by linarith [hs.1]⟩
  have hd : ∀ {f f' : ℝ → ℝ}, (∀ x ∈ Ioo a b, HasDerivAt f (f' x) x) →
      ∀ s ∈ Ioo (-b) (-a), HasDerivAt (fun s => f (-s)) (-f' (-s)) s := by
    intro f f' hf s hs
    have h1 := (hf (-s) ⟨by linarith [hs.2], by linarith [hs.1]⟩).comp s (hasDerivAt_neg' s)
    refine h1.congr_deriv ?_
    ring
  intro x hx
  have h2 := abs_barrier_strict (F := fun s => F (-s)) (G := fun s => G (-s))
    (F' := fun s => -F' (-s)) (G' := fun s => -G' (-s)) (a := -b) (b := -a)
    (hFc.comp continuous_neg.continuousOn hm) (hGc.comp continuous_neg.continuousOn hm)
    (hd hFd) (hd hGd) (fun s hs => hG _ (hm hs)) (by simpa using h0)
    (fun s hs he => by
      rw [abs_neg]
      exact h (-s) ⟨by linarith [hs.2], by linarith [hs.1]⟩ he)
    (-x) ⟨by linarith [hx.2], by linarith [hx.1]⟩
  simpa using h2

/-- A ray that crosses the radius `ρ`. -/
lemma exists_ray (S : Sol) {x u v ρ : ℝ} (hx : 1 ≤ x) (h : x ≤ u) (huv : u ≤ v)
    (ha : S.r u v ≤ ρ) (hb : ρ ≤ S.r x v) : ∃ y ∈ Icc x u, S.r y v = ρ := by
  have hc : ContinuousOn (fun y => S.r y v) (Icc x u) :=
    (contOn_u S.cont_r v).mono (fun y hy => ⟨hx.trans hy.1, hy.2.trans huv⟩)
  obtain ⟨y, hy, hy2⟩ := intermediate_value_Icc' h hc ⟨ha, hb⟩
  exact ⟨y, hy, hy2⟩

/-- Change of `N = r (φ - c)` along a cone. -/
lemma N_cone (S : Sol) (c : ℝ) {H H' : ℝ → ℝ} (hH : ∀ ρ, 0 < ρ → HasDerivAt H (H' ρ) ρ)
    {u v w : ℝ} (hu : 1 ≤ u) (huv : u < v) (hvw : v ≤ w)
    (h : ∀ y ∈ Icc v w, |S.al u y - c| ≤ H' (S.r u y)) :
    |S.r u w * (S.phi u w - c) - S.r u v * (S.phi u v - c)| ≤ H (S.r u w) - H (S.r u v) := by
  have dF : ∀ y, v ≤ y → HasDerivAt (fun y => S.r u y * (S.phi u y - c))
      (S.lam u y * (S.al u y - c)) y := fun y hy => S.rphi_v c hu (huv.trans_le hy)
  have dG : ∀ y, v ≤ y → HasDerivAt (fun y => H (S.r u y)) (H' (S.r u y) * S.lam u y) y :=
    fun y hy => (hH _ (S.r_pos hu (huv.trans_le hy))).comp y (S.r_v u y hu (huv.trans_le hy))
  refine abs_sub_le_of_deriv_le (F := fun y => S.r u y * (S.phi u y - c))
    (F' := fun y => S.lam u y * (S.al u y - c)) (G := fun y => H (S.r u y))
    (G' := fun y => H' (S.r u y) * S.lam u y) hvw
    (fun y hy => (dF y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => (dG y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => dF y hy.1.le) (fun y hy => dG y hy.1.le) (fun y hy => ?_)
  have h1 := S.lam_pos u y hu (huv.trans hy.1).le
  rw [abs_mul, abs_of_pos h1, mul_comm]
  exact mul_le_mul_of_nonneg_right (h y ⟨hy.1.le, hy.2.le⟩) h1.le

/-- `|φ - c| ≤ P/r` from `|r (φ - c)| ≤ P`. -/
lemma abs_le_of_N {r p P : ℝ} (hr : 0 < r) (h : |r * p| ≤ P) : |p| ≤ P * r⁻¹ := by
  rw [abs_mul, abs_of_pos hr] at h
  rw [← div_eq_mul_inv, le_div_iff₀ hr]
  linarith

/-- Derivative of `1/r` along a cone. -/
lemma inv_r_v (S : Sol) {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => (S.r u y)⁻¹) (-(S.lam u v * (S.r u v)⁻¹ ^ 2)) v := by
  refine ((S.r_v u v hu huv).fun_inv (S.r_pos hu huv).ne').congr_deriv ?_
  rw [inv_pow, div_eq_mul_inv, neg_mul]

/-- Derivative of `1/r` along an ingoing ray. -/
lemma inv_r_u (S : Sol) {u v : ℝ} (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => (S.r x v)⁻¹) (-S.nu u v * (S.r u v)⁻¹ ^ 2) u := by
  refine ((S.r_u u v hu huv).fun_inv (S.r_pos hu.le huv).ne').congr_deriv ?_
  rw [inv_pow, div_eq_mul_inv]

/-- `β` along a cone, from outside to inside. -/
lemma be_cone (S : Sol) (c : ℝ) {P u v w : ℝ} (hP : 0 < P) (hu : 1 ≤ u) (huv : u < v)
    (hvw : v ≤ w) (hr : 10 ^ 4 ≤ S.r u v)
    (hq : ∀ y ∈ Icc v w, S.q u y ≤ 81 / 10 / S.r u y ^ 2)
    (hN : ∀ y ∈ Icc v w, |S.r u y * (S.phi u y - c)| ≤ P) :
    |S.be u v - c| ≤ |S.be u w - c| * (1 + 9 / S.r u v) + 5 * P / S.r u v ^ 2 := by
  obtain ⟨B, hB⟩ : ∃ B, B = |S.be u w - c| := ⟨_, rfl⟩
  have hB0 : 0 ≤ B := by rw [hB]; exact abs_nonneg _
  have hrpos : ∀ y, v ≤ y → 0 < S.r u y := fun y hy => S.r_pos hu (huv.trans_le hy)
  have dF : ∀ y, v ≤ y → HasDerivAt (fun y => S.be u y - c)
      (-(S.lam u y * S.q u y * S.ze u y)) y :=
    fun y hy => (S.be_v hu (huv.trans_le hy)).sub_const c
  have dG : ∀ y, v ≤ y → HasDerivAt
      (fun y => B * (1 + 9 * (S.r u y)⁻¹) + 5 * P * (S.r u y)⁻¹ ^ 2)
      (-(S.lam u y * (S.r u y)⁻¹ ^ 2 * (9 * B + 10 * P * (S.r u y)⁻¹))) y := by
    intro y hy
    have h1 := inv_r_v S hu (huv.trans_le hy)
    have h2 := (((h1.const_mul 9).const_add 1).const_mul B).add
      ((h1.fun_pow 2).const_mul (5 * P))
    refine h2.congr_deriv ?_
    push_cast
    ring
  have key := abs_barrier_back (F := fun y => S.be u y - c)
    (F' := fun y => -(S.lam u y * S.q u y * S.ze u y))
    (G := fun y => B * (1 + 9 * (S.r u y)⁻¹) + 5 * P * (S.r u y)⁻¹ ^ 2)
    (G' := fun y => -(S.lam u y * (S.r u y)⁻¹ ^ 2 * (9 * B + 10 * P * (S.r u y)⁻¹)))
    (a := v) (b := w)
    (fun y hy => (dF y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => (dG y hy.1).continuousAt.continuousWithinAt)
    (fun y hy => dF y hy.1.le) (fun y hy => dG y hy.1.le)
    (fun y hy => by have := hrpos y hy.1; positivity)
    (by
      have h1 := inv_pos.2 (hrpos w hvw)
      change |S.be u w - c| < _
      rw [← hB]
      have h2 : 0 ≤ B * (9 * (S.r u w)⁻¹) := by positivity
      have h3 : 0 < 5 * P * (S.r u w)⁻¹ ^ 2 := by positivity
      linarith)
    (fun y hy he => by
      have hy' : y ∈ Icc v w := ⟨hy.1.le, hy.2.le⟩
      have hr0 := hrpos y hy.1.le
      have hl := S.lam_pos u y hu (huv.trans hy.1).le
      have hq0 := S.q_nonneg hu (huv.trans hy.1)
      have hq1 := hq y hy'
      have hph := abs_le_of_N hr0 (hN y hy')
      obtain ⟨i, hi⟩ : ∃ i, i = (S.r u y)⁻¹ := ⟨_, rfl⟩
      have hi0 : 0 < i := by rw [hi]; exact inv_pos.2 hr0
      have hi1 : i ≤ 1 / 10 ^ 4 := by
        rw [hi, ← one_div]
        exact one_div_le_one_div_of_le (by norm_num) (hr.trans (S.r_le_v hu huv.le hy.1.le))
      have hq2 : S.q u y ≤ 81 / 10 * i ^ 2 := by
        rw [hi, inv_pow, ← div_eq_mul_inv]; exact hq1
      rw [← hi] at hph he ⊢
      have hz : |S.ze u y| ≤ B * (1 + 9 * i) + 5 * P * i ^ 2 + P * i := by
        have h1 : S.ze u y = (S.be u y - c) - (S.phi u y - c) := by unfold Sol.be; ring
        rw [h1]
        refine (abs_sub _ _).trans ?_
        rw [he]
        linarith
      rw [neg_neg, abs_neg, abs_mul, abs_mul, abs_of_pos hl, abs_of_nonneg hq0]
      have h2 : S.q u y * |S.ze u y| ≤
          81 / 10 * i ^ 2 * (B * (1 + 9 * i) + 5 * P * i ^ 2 + P * i) :=
        mul_le_mul hq2 hz (abs_nonneg _) (by positivity)
      have h3 : 81 / 10 * (B * (1 + 9 * i) + 5 * P * i ^ 2 + P * i) < 9 * B + 10 * P * i := by
        have e1 : B * i ≤ B * (1 / 10 ^ 4) := mul_le_mul_of_nonneg_left hi1 hB0
        have e2 : P * i * i ≤ P * i * (1 / 10 ^ 4) :=
          mul_le_mul_of_nonneg_left hi1 (by positivity)
        have e3 : 0 < P * i := by positivity
        nlinarith
      have h4 : 0 < S.lam u y * i ^ 2 := by positivity
      calc S.lam u y * S.q u y * |S.ze u y| = S.lam u y * (S.q u y * |S.ze u y|) := by ring
        _ ≤ S.lam u y * (81 / 10 * i ^ 2 * (B * (1 + 9 * i) + 5 * P * i ^ 2 + P * i)) :=
          mul_le_mul_of_nonneg_left h2 hl.le
        _ = S.lam u y * i ^ 2 * (81 / 10 * (B * (1 + 9 * i) + 5 * P * i ^ 2 + P * i)) := by ring
        _ < S.lam u y * i ^ 2 * (9 * B + 10 * P * i) := mul_lt_mul_of_pos_left h3 h4)
    v (left_mem_Icc.2 hvw)
  rw [← hB]
  have h5 : B * (1 + 9 / S.r u v) + 5 * P / S.r u v ^ 2 =
      B * (1 + 9 * (S.r u v)⁻¹) + 5 * P * (S.r u v)⁻¹ ^ 2 := by
    rw [div_eq_mul_inv, div_eq_mul_inv, inv_pow]
  rw [h5]
  exact key

/-- (A1): `α` along an ingoing ray, for general `M` and general starting point. -/
lemma al_ray (S : Sol) (c : ℝ) {M E y u v : ℝ} (hM : 0 < M) (hy : 1 ≤ y) (hyu : y ≤ u)
    (huv : u < v) (hr : 10 ^ 4 ≤ S.r u v) (h0 : |S.al y v - c| ≤ E) (hE : E * S.r y v ≤ M / 5)
    (hq : ∀ x ∈ Icc y u, S.q x v ≤ 81 / 10 / S.r x v ^ 2)
    (hN : ∀ x ∈ Icc y u, |S.r x v * (S.phi x v - c)| ≤ M) :
    |S.al u v - c| ≤ E + 5 * M / S.r u v ^ 2 := by
  have hE0 : 0 ≤ E := (abs_nonneg _).trans h0
  have hrpos : ∀ x ∈ Icc y u, 0 < S.r x v :=
    fun x hx => S.r_pos (hy.trans hx.1) (hx.2.trans_lt huv)
  have hsub : Icc y u ⊆ Ico 1 v := fun x hx => ⟨hy.trans hx.1, hx.2.trans_lt huv⟩
  have hsub' : Icc y u ⊆ Icc 1 v := fun x hx => ⟨hy.trans hx.1, hx.2.trans huv.le⟩
  have cF : ContinuousOn (fun x => S.al x v - c) (Icc y u) :=
    (((contOn_u' S.cont_phi v).mono hsub).add ((contOn_u S.cont_th v).mono hsub')).sub
      continuousOn_const
  have cr : ContinuousOn (fun x => (S.r x v)⁻¹) (Icc y u) :=
    ((contOn_u S.cont_r v).mono hsub').inv₀ (fun x hx => (hrpos x hx).ne')
  have cG : ContinuousOn (fun x => E + 5 * M * (S.r x v)⁻¹ ^ 2) (Icc y u) :=
    continuousOn_const.add (continuousOn_const.mul (cr.pow 2))
  have dF : ∀ x ∈ Ioo y u, HasDerivAt (fun x => S.al x v - c)
      (-S.nu x v * S.q x v * S.th x v) x :=
    fun x hx => (S.al_u (hy.trans_lt hx.1) (hx.2.trans huv)).sub_const c
  have dG : ∀ x ∈ Ioo y u, HasDerivAt (fun x => E + 5 * M * (S.r x v)⁻¹ ^ 2)
      (-S.nu x v * (10 * M * (S.r x v)⁻¹ ^ 3)) x := by
    intro x hx
    have h1 := inv_r_u S (hy.trans_lt hx.1) (hx.2.trans huv)
    refine (((h1.fun_pow 2).const_mul (5 * M)).const_add E).congr_deriv ?_
    push_cast
    ring
  have key := abs_barrier_strict (F := fun x => S.al x v - c)
    (F' := fun x => -S.nu x v * S.q x v * S.th x v)
    (G := fun x => E + 5 * M * (S.r x v)⁻¹ ^ 2)
    (G' := fun x => -S.nu x v * (10 * M * (S.r x v)⁻¹ ^ 3))
    (a := y) (b := u) cF cG dF dG
    (fun x hx => by have := hrpos x hx; positivity)
    (by
      have h1 := inv_pos.2 (hrpos y (left_mem_Icc.2 hyu))
      have h3 : 0 < 5 * M * (S.r y v)⁻¹ ^ 2 := by positivity
      change |S.al y v - c| < _
      linarith)
    (fun x hx he => by
      have hx' : x ∈ Icc y u := ⟨hx.1.le, hx.2.le⟩
      have hx1 : 1 ≤ x := hy.trans hx.1.le
      have hxv : x < v := hx.2.trans huv
      have hr0 := hrpos x hx'
      have hn : 0 < -S.nu x v := by linarith [S.nu_neg x v hx1 hxv.le]
      have hq0 := S.q_nonneg hx1 hxv
      have hq1 := hq x hx'
      have hph := abs_le_of_N hr0 (hN x hx')
      have hr1 : S.r x v ≤ S.r y v := S.r_le_u hy hx.1.le hxv.le
      have hr2 : 10 ^ 4 ≤ S.r x v := hr.trans (S.r_le_u hx1 hx.2.le huv.le)
      obtain ⟨i, hi⟩ : ∃ i, i = (S.r x v)⁻¹ := ⟨_, rfl⟩
      have hi0 : 0 < i := by rw [hi]; exact inv_pos.2 hr0
      have hi1 : i ≤ 1 / 10 ^ 4 := by
        rw [hi, ← one_div]
        exact one_div_le_one_div_of_le (by norm_num) hr2
      have hq2 : S.q x v ≤ 81 / 10 * i ^ 2 := by
        rw [hi, inv_pow, ← div_eq_mul_inv]; exact hq1
      have hE1 : E ≤ M / 5 * i := by
        rw [hi, ← div_eq_mul_inv, le_div_iff₀ hr0]
        exact (mul_le_mul_of_nonneg_left hr1 hE0).trans hE
      rw [← hi] at hph he ⊢
      have hz : |S.th x v| ≤ E + 5 * M * i ^ 2 + M * i := by
        have h1 : S.th x v = (S.al x v - c) - (S.phi x v - c) := by unfold Sol.al; ring
        rw [h1]
        refine (abs_sub _ _).trans ?_
        rw [he]
        linarith
      rw [abs_mul, abs_mul, abs_of_pos hn, abs_of_nonneg hq0]
      have h2 : S.q x v * |S.th x v| ≤ 81 / 10 * i ^ 2 * (E + 5 * M * i ^ 2 + M * i) :=
        mul_le_mul hq2 hz (abs_nonneg _) (by positivity)
      have h3 : 81 / 10 * (E + 5 * M * i ^ 2 + M * i) < 10 * M * i := by
        have e2 : M * i * i ≤ M * i * (1 / 10 ^ 4) :=
          mul_le_mul_of_nonneg_left hi1 (by positivity)
        have e3 : 0 < M * i := by positivity
        nlinarith
      have h4 : 0 < i ^ 2 := by positivity
      calc -S.nu x v * S.q x v * |S.th x v| = -S.nu x v * (S.q x v * |S.th x v|) := by ring
        _ ≤ -S.nu x v * (81 / 10 * i ^ 2 * (E + 5 * M * i ^ 2 + M * i)) :=
          mul_le_mul_of_nonneg_left h2 hn.le
        _ = -S.nu x v * (i ^ 2 * (81 / 10 * (E + 5 * M * i ^ 2 + M * i))) := by ring
        _ < -S.nu x v * (i ^ 2 * (10 * M * i)) :=
          mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_left h3 h4) hn
        _ = -S.nu x v * (10 * M * i ^ 3) := by ring)
    u (right_mem_Icc.2 hyu)
  rw [div_eq_mul_inv, ← inv_pow]
  exact key

/-- Pigeonhole principle for the decrements of a sequence. -/
lemma pigeon {a : ℕ → ℝ} {n : ℕ} (hn : 0 < n) {A : ℝ} (h : a 0 - a n ≤ A) :
    ∃ j < n, a j - a (j + 1) ≤ A / n := by
  have hn' : (0 : ℝ) < n := Nat.cast_pos.2 hn
  obtain ⟨j, hj, hj2⟩ := Finset.exists_le_of_sum_le (s := Finset.range n)
    (f := fun j => a j - a (j + 1)) (g := fun _ => A / n)
    ⟨0, Finset.mem_range.2 hn⟩ (by
      rw [Finset.sum_range_sub', Finset.sum_const, Finset.card_range, nsmul_eq_mul,
        mul_div_cancel₀ _ hn'.ne']
      exact h)
  exact ⟨j, Finset.mem_range.1 hj, hj2⟩

/-! ### The window -/

lemma exists_window {S : Sol} {b c u0 um : ℝ} (hR : S.RInf) (hb : 10 ^ 13 ≤ b) (hu0 : 1 ≤ u0)
    (h0m : u0 ≤ um)
    (hτ : S.tau (2 * b ^ 4) um - S.tau (2 * b ^ 4) u0 = b ^ 9)
    (hG4 : ∀ u ∈ Icc u0 um, S.Gled (2 * b ^ 4) c u ≤ 4)
    (hG0 : ∀ u ∈ Icc u0 um, 5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0 →
      0 ≤ S.Gled (2 * b ^ 4) c u) :
    ∃ u1 u2, u0 ≤ u1 ∧ u1 < u2 ∧ u2 ≤ um ∧
      5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u1 - S.tau (2 * b ^ 4) u0 ∧
      S.tau (2 * b ^ 4) u2 - S.tau (2 * b ^ 4) u1 = 15 * b ^ 4 ∧
      S.Gled (2 * b ^ 4) c u1 - S.Gled (2 * b ^ 4) c u2 ≤ 68 / b ^ 5 := by
  have hb0 : 0 < b := by linarith [show (0 : ℝ) < 10 ^ 13 by norm_num]
  have hb1 : 1 ≤ b := by linarith [show (1 : ℝ) ≤ 10 ^ 13 by norm_num]
  have hR0 : 0 < 2 * b ^ 4 := by positivity
  have h4 : 0 < b ^ 4 := by positivity
  have h5 : b ≤ b ^ 5 := le_self_pow₀ hb1 (by norm_num)
  have h5' : 1000 ≤ b ^ 5 := by linarith [show (1000 : ℝ) ≤ 10 ^ 13 by norm_num]
  obtain ⟨n, hn⟩ : ∃ n : ℕ, n = ⌊b ^ 5 / 16⌋₊ := ⟨_, rfl⟩
  have hn1 : (n : ℝ) ≤ b ^ 5 / 16 := by rw [hn]; exact Nat.floor_le (by positivity)
  have hn2 : b ^ 5 / 16 < n + 1 := by rw [hn]; exact Nat.lt_floor_add_one _
  have hn3 : b ^ 5 / 17 ≤ n := by linarith
  have hn0 : 0 < n := by
    have : (0 : ℝ) < n := by linarith
    exact_mod_cast this
  have hex : ∀ j : ℕ, j ≤ n → ∃ x ∈ Icc u0 um,
      S.tau (2 * b ^ 4) x = S.tau (2 * b ^ 4) u0 + (5 + 15 * j) * b ^ 4 := by
    intro j hj
    have hj1 : (j : ℝ) ≤ n := by exact_mod_cast hj
    have hj0 : (0 : ℝ) ≤ j := Nat.cast_nonneg j
    refine S.exists_tau_eq hR hR0 hu0 h0m ?_ ?_
    · have : 0 ≤ (5 + 15 * (j : ℝ)) * b ^ 4 := by positivity
      linarith
    · have h1 : (5 + 15 * (j : ℝ)) * b ^ 4 ≤ b ^ 5 * b ^ 4 :=
        mul_le_mul_of_nonneg_right (by linarith) h4.le
      have h2 : b ^ 5 * b ^ 4 = b ^ 9 := by ring
      linarith
  choose! x hx hxt using hex
  obtain ⟨j, hj, hj2⟩ := pigeon (a := fun j => S.Gled (2 * b ^ 4) c (x j)) (A := 4) hn0 (by
    have h1 := hG4 (x 0) (hx 0 (Nat.zero_le _))
    have h2 := hG0 (x n) (hx n le_rfl) (by
      rw [hxt n le_rfl]
      have : 0 ≤ 15 * (n : ℝ) * b ^ 4 := by positivity
      linarith)
    linarith)
  have hj1 : j + 1 ≤ n := hj
  have ht1 := hxt j hj.le
  have ht2 := hxt (j + 1) hj1
  push_cast at ht2
  refine ⟨x j, x (j + 1), (hx j hj.le).1, ?_, (hx (j + 1) hj1).2, ?_, ?_, ?_⟩
  · by_contra hle
    push Not at hle
    have := S.tau_le hR hR0 (hu0.trans (hx (j + 1) hj1).1) hle
    rw [ht1, ht2] at this
    linarith
  · rw [ht1]
    have : 0 ≤ 15 * (j : ℝ) * b ^ 4 := by positivity
    linarith
  · rw [ht1, ht2]; ring
  · refine hj2.trans ?_
    have h1 : 4 / (n : ℝ) ≤ 4 / (b ^ 5 / 17) :=
      div_le_div_of_nonneg_left (by norm_num) (by positivity) hn3
    have h2 : 4 / (b ^ 5 / 17) = 68 / b ^ 5 := by field_simp; norm_num
    linarith

/-- Everything that is fixed during the proof of Step 3: the window `[u1,u2]` found by the
pigeonhole principle, and the potential `K`, which controls `∫ (β-c)² γ` at `r = R`. -/
structure Ctx (S : Sol) (b c u0 um u1 u2 : ℝ) (K K' : ℝ → ℝ) : Prop where
  hR : S.RInf
  hb : 10 ^ 13 ≤ b
  hu0 : 1 ≤ u0
  s1 : S.Step1 b c u0 um
  s2 : S.Step2 b c u0 um
  h01 : u0 ≤ u1
  h12 : u1 < u2
  h2m : u2 ≤ um
  t1 : 5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u1 - S.tau (2 * b ^ 4) u0
  t2 : S.tau (2 * b ^ 4) u2 - S.tau (2 * b ^ 4) u1 = 15 * b ^ 4
  Kc : ContinuousOn K (Icc u1 u2)
  Kd : ∀ x ∈ Ioo u1 u2, HasDerivAt K (K' x) x
  Kb : ∀ x ∈ Ioo u1 u2,
    9 / 20 * (S.be x (S.V x (2 * b ^ 4)) - c) ^ 2 * S.ga x (S.V x (2 * b ^ 4)) ≤ K' x
  K1 : K u1 = 0
  K2 : K u2 ≤ 69 / b ^ 5

lemma K_alg {h a d E f ga : ℝ} (ha0 : 0 ≤ a) (ha : a ≤ h) (hd : 0 ≤ d) (hga : 0 ≤ ga)
    (hp1 : 9 / 10 ≤ E * f ^ 2) (hp2 : E * f ^ 2 ≤ 1) :
    9 / 20 * d * ga ≤ 1 / 2 * h * ga - 1 / 2 * E * f ^ 2 * (a - d) * ga := by
  have h1 : E * f ^ 2 * a ≤ 1 * a := mul_le_mul_of_nonneg_right hp2 ha0
  have h2 : 0 ≤ (1 / 2 * (E * f ^ 2) - 9 / 20) * d := mul_nonneg (by linarith) hd
  have h3 : 0 ≤ (1 / 2 * (h - E * f ^ 2 * a) + (1 / 2 * (E * f ^ 2) - 9 / 20) * d) * ga :=
    mul_nonneg (by linarith) hga
  have h4 : 1 / 2 * h * ga - 1 / 2 * E * f ^ 2 * (a - d) * ga - 9 / 20 * d * ga =
    (1 / 2 * (h - E * f ^ 2 * a) + (1 / 2 * (E * f ^ 2) - 9 / 20) * d) * ga := by ring
  linarith

lemma exists_Ctx {S : Sol} {b c u0 um : ℝ} (hR : S.RInf) (hb : 10 ^ 13 ≤ b) (hu0 : 1 ≤ u0)
    (h0m : u0 ≤ um) (s1 : S.Step1 b c u0 um) (s2 : S.Step2 b c u0 um)
    (hτ : S.tau (2 * b ^ 4) um - S.tau (2 * b ^ 4) u0 = b ^ 9)
    (hG0 : ∀ u ∈ Icc u0 um, 5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0 →
      0 ≤ S.Gled (2 * b ^ 4) c u) :
    ∃ u1 u2 K K', Ctx S b c u0 um u1 u2 K K' := by
  obtain ⟨u1, u2, h01, h12, h2m, ht1, ht2, hGG⟩ := exists_window hR hb hu0 h0m hτ s1.G_le hG0
  have hb0 : 0 < b := by linarith [show (0 : ℝ) < 10 ^ 13 by norm_num]
  have hb1 : 1 ≤ b := by linarith [show (1 : ℝ) ≤ 10 ^ 13 by norm_num]
  have hR0 : 0 < 2 * b ^ 4 := by positivity
  have hb4 : b ≤ b ^ 4 := le_self_pow₀ hb1 (by norm_num)
  have hR4 : 10 ^ 4 ≤ 2 * b ^ 4 := by
    linarith [show (10 ^ 4 : ℝ) ≤ 10 ^ 13 by norm_num]
  have hu1 : 1 ≤ u1 := hu0.trans h01
  have hsub : Icc u1 u2 ⊆ Ici 1 := fun x hx => hu1.trans hx.1
  refine ⟨u1, u2,
    fun u => 1 / 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * (S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1) +
      S.Gled (2 * b ^ 4) c u1 - S.Gled (2 * b ^ 4) c u,
    fun u => 1 / 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * S.ga u (S.V u (2 * b ^ 4)) -
      1 / 2 * Real.exp (-(S.phi u (S.V u (2 * b ^ 4)) - c) ^ 2) *
        S.f u (S.V u (2 * b ^ 4)) ^ 2 *
        ((S.al u (S.V u (2 * b ^ 4)) - c) ^ 2 - (S.be u (S.V u (2 * b ^ 4)) - c) ^ 2) *
        S.ga u (S.V u (2 * b ^ 4)), ?_⟩
  refine ⟨hR, hb, hu0, s1, s2, h01, h12, h2m, ht1, ht2, ?_, ?_, ?_, ?_, ?_⟩
  · exact ((continuousOn_const.mul (((S.contOn_tau hR hR0).mono hsub).sub
      continuousOn_const)).add continuousOn_const).sub ((Sol.contOn_Gled hR hR0 c).mono hsub)
  · intro x hx
    have hx1 : 1 < x := hu1.trans_lt hx.1
    exact ((((S.tau_deriv hR hR0 hx1).sub_const _).const_mul _).add_const _).sub
      (Sol.Gled_deriv hR hR0 c hx1)
  · intro x hx
    have hx1 : 1 ≤ x := hu1.trans hx.1.le
    have hxm : x ∈ Icc u0 um := ⟨h01.trans hx.1.le, hx.2.le.trans h2m⟩
    have hv := S.lt_V hR hx1 hR0
    have hrv := S.r_V hR hx1 hR0.le
    have hf := (s2.f_ge x hxm _ hv (by rw [hrv]; exact hR4) hrv.le).1
    have hf1 := S.f_le_one hx1 hv
    have hph := s2.phi_le x hxm _ hv (by rw [hrv]; exact hR4) hrv.le
    have hal := s1.al_le x hxm
    have hga := S.ga_pos hx1 hv
    rw [hrv] at hph
    have hph2 : (S.phi x (S.V x (2 * b ^ 4)) - c) ^ 2 ≤ 1 / 100 := by
      have h1 : (S.phi x (S.V x (2 * b ^ 4)) - c) ^ 2 ≤ (6 / √(2 * b ^ 4)) ^ 2 :=
        sq_le_sq' (abs_le.1 hph).1 (abs_le.1 hph).2
      refine h1.trans ?_
      rw [div_pow, Real.sq_sqrt hR0.le, div_le_div_iff₀ hR0 (by norm_num)]
      linarith [show (10 ^ 4 : ℝ) = 10000 by norm_num]
    have hE1 : Real.exp (-(S.phi x (S.V x (2 * b ^ 4)) - c) ^ 2) ≤ 1 :=
      Real.exp_le_one_iff.2 (by linarith [sq_nonneg (S.phi x (S.V x (2 * b ^ 4)) - c)])
    have hE2 : 99 / 100 ≤ Real.exp (-(S.phi x (S.V x (2 * b ^ 4)) - c) ^ 2) := by
      linarith [Real.add_one_le_exp (-(S.phi x (S.V x (2 * b ^ 4)) - c) ^ 2)]
    have hf0 : 0 ≤ S.f x (S.V x (2 * b ^ 4)) := by linarith
    have hf2 : S.f x (S.V x (2 * b ^ 4)) ^ 2 ≤ 1 := pow_le_one₀ hf0 hf1
    have hf3 : 998 / 1000 ≤ S.f x (S.V x (2 * b ^ 4)) ^ 2 := by nlinarith
    refine K_alg (sq_nonneg _) (sq_le_sq' (abs_le.1 hal).1 (abs_le.1 hal).2) (sq_nonneg _)
      hga.le ?_ ?_
    · nlinarith
    · nlinarith [Real.exp_pos (-(S.phi x (S.V x (2 * b ^ 4)) - c) ^ 2)]
  · simp
  · rw [ht2]
    have h1 : 1 / 2 * (2 * 10 ^ 5 / b ^ 5) ^ 2 * (15 * b ^ 4) = 3 * 10 ^ 11 / b ^ 6 := by
      field_simp; norm_num
    have h2 : 3 * 10 ^ 11 / b ^ 6 ≤ 1 / b ^ 5 := by
      rw [div_le_div_iff₀ (by positivity) (by positivity)]
      have : 3 * 10 ^ 11 ≤ b := by linarith [show (3 * 10 ^ 11 : ℝ) ≤ 10 ^ 13 by norm_num]
      calc 3 * 10 ^ 11 * b ^ 5 ≤ b * b ^ 5 := mul_le_mul_of_nonneg_right this (by positivity)
        _ = 1 * b ^ 6 := by ring
    have h3 : 69 / b ^ 5 = 1 / b ^ 5 + 68 / b ^ 5 := by ring
    linarith

namespace Ctx

variable {S : Sol} {b c u0 um u1 u2 : ℝ} {K K' : ℝ → ℝ} {u v : ℝ}

lemma b0 (w : Ctx S b c u0 um u1 u2 K K') : 0 < b := by
  linarith [w.hb, show (0 : ℝ) < 10 ^ 13 by norm_num]

lemma b1 (w : Ctx S b c u0 um u1 u2 K K') : 1 ≤ b := by
  linarith [w.hb, show (1 : ℝ) ≤ 10 ^ 13 by norm_num]

lemma R0 (w : Ctx S b c u0 um u1 u2 K K') : 0 < 2 * b ^ 4 := by
  have := w.b0
  positivity

lemma b2 (w : Ctx S b c u0 um u1 u2 K K') : 10 ^ 4 ≤ b ^ 2 := by
  have h1 : b ≤ b ^ 2 := le_self_pow₀ w.b1 (by norm_num)
  linarith [w.hb, show (10 ^ 4 : ℝ) ≤ 10 ^ 13 by norm_num]

lemma b2R (w : Ctx S b c u0 um u1 u2 K K') : b ^ 2 ≤ 2 * b ^ 4 := by
  have h1 : b ^ 2 ≤ b ^ 4 := pow_le_pow_right₀ w.b1 (by norm_num)
  have h2 : 0 < b ^ 4 := pow_pos w.b0 4
  linarith

lemma R4 (w : Ctx S b c u0 um u1 u2 K K') : 10 ^ 4 ≤ 2 * b ^ 4 := w.b2.trans w.b2R

lemma mem (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) : u ∈ Icc u0 um :=
  ⟨w.h01.trans hu.1, hu.2.trans w.h2m⟩

lemma one_le_u1 (w : Ctx S b c u0 um u1 u2 K K') : 1 ≤ u1 := w.hu0.trans w.h01

lemma one_le (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) : 1 ≤ u :=
  w.one_le_u1.trans hu.1

lemma tau1 (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) :
    S.tau (2 * b ^ 4) u1 ≤ S.tau (2 * b ^ 4) u := S.tau_le w.hR w.R0 w.one_le_u1 hu.1

lemma tau0 (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) :
    5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0 := by
  linarith [w.tau1 hu, w.t1]

lemma tau2 (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) :
    S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1 ≤ 15 * b ^ 4 := by
  linarith [S.tau_le w.hR w.R0 (w.one_le hu) hu.2, w.t2]

lemma q_le (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) (huv : u < v)
    (hr : 10 ^ 4 ≤ S.r u v) (hr' : S.r u v ≤ 2 * b ^ 4) : S.q u v ≤ 81 / 10 / S.r u v ^ 2 :=
  (w.s2.f_ge u (w.mem hu) v huv hr hr').2

lemma N601 (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) (huv : u < v)
    (hr : 10 ^ 4 ≤ S.r u v) (hr' : S.r u v ≤ 2 * b ^ 4) : |S.r u v * (S.phi u v - c)| ≤ 601 :=
  w.s2.N_le u (w.mem hu) (w.tau0 hu) v huv hr hr'

/-- Points of a cone between two radii. -/
lemma cone_mem (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) (huv : u < v) {ρ y : ℝ}
    (hρ : 0 ≤ ρ) (hy : y ∈ Icc v (S.V u ρ)) :
    u < y ∧ S.r u v ≤ S.r u y ∧ S.r u y ≤ ρ :=
  ⟨huv.trans_le hy.1, S.r_le_v (w.one_le hu) huv.le hy.1,
    (S.le_V_iff w.hR (w.one_le hu) (huv.le.trans hy.1) hρ).1 hy.2⟩

lemma K_mono (w : Ctx S b c u0 um u1 u2 K K') {x y : ℝ} (hx : u1 ≤ x) (hxy : x ≤ y)
    (hy : y ≤ u2) : K x ≤ K y := by
  refine le_of_deriv_nonneg (F' := K') hxy (w.Kc.mono (Icc_subset_Icc hx hy))
    (fun z hz => w.Kd z ⟨hx.trans_lt hz.1, hz.2.trans_le hy⟩) (fun z hz => ?_)
  have hz1 : z ∈ Ioo u1 u2 := ⟨hx.trans_lt hz.1, hz.2.trans_le hy⟩
  have hz2 : 1 ≤ z := w.one_le_u1.trans hz1.1.le
  have h1 := S.ga_pos hz2 (S.lt_V w.hR hz2 w.R0)
  refine le_trans ?_ (w.Kb z hz1)
  positivity

lemma K_nonneg (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) : 0 ≤ K u := by
  have := w.K_mono le_rfl hu.1 hu.2
  rwa [w.K1] at this

lemma K_le (w : Ctx S b c u0 um u1 u2 K K') (hu : u ∈ Icc u1 u2) : K u ≤ 69 / b ^ 5 :=
  (w.K_mono hu.1 hu.2 le_rfl).trans w.K2

end Ctx

end Step3
end ScalarCollapse
