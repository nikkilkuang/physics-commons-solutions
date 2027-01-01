import ScalarCollapse.DecayAux1

/-!
# Tools for `Decay.lean`, part 2: bounds along the cones

`θ`, `∂_r α`, `m`, `q`, `ν`, `ζ`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace DecayAux

variable {S : Sol} {p us B : ℝ} {L : ℝ → ℝ}

namespace Setup

/-! ### `θ` and `∂_r α` -/

lemma th1 (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    |S.th u v| ≤ B * S.r u v ^ (3 / 4 : ℝ) * L u ^ (-(3 / 4 + p)) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have hL := H.L_pos hu
  have hp := H.hp
  have h1 : (S.r u v + L u) ^ (-(3 / 4 + p)) ≤ L u ^ (-(3 / 4 + p)) :=
    Real.rpow_le_rpow_of_nonpos hL (by linarith) (by linarith)
  have h2 : 0 ≤ S.r u v ^ (3 / 4 : ℝ) := Real.rpow_nonneg hr.le _
  calc |S.th u v| ≤ B * (S.r u v ^ (3 / 4 : ℝ) * (S.r u v + L u) ^ (-(3 / 4 + p))) :=
        H.th_le u v hu huv
    _ ≤ B * (S.r u v ^ (3 / 4 : ℝ) * L u ^ (-(3 / 4 + p))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h1 h2) H.hB.le
    _ = _ := by ring

lemma bar_le_II (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    S.r u v ^ (3 / 4 : ℝ) * (S.r u v + L u) ^ (-(3 / 4 + p)) ≤ S.r u v ^ (-p) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have hL := H.L_pos hu
  have hp := H.hp
  have h1 : (S.r u v + L u) ^ (-(3 / 4 + p)) ≤ S.r u v ^ (-(3 / 4 + p)) :=
    Real.rpow_le_rpow_of_nonpos hr (by linarith) (by linarith)
  have h2 : 0 ≤ S.r u v ^ (3 / 4 : ℝ) := Real.rpow_nonneg hr.le _
  calc _ ≤ S.r u v ^ (3 / 4 : ℝ) * S.r u v ^ (-(3 / 4 + p)) := mul_le_mul_of_nonneg_left h1 h2
    _ = _ := rpow_mul_eq hr (by ring)

lemma th2 (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    |S.th u v| ≤ B * S.r u v ^ (-p) :=
  (H.th_le u v hu huv).trans (mul_le_mul_of_nonneg_left (H.bar_le_II hu huv) H.hB.le)

lemma da1 (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    |S.da u v| ≤ B * S.r u v ^ (-(1 / 4 : ℝ)) * L u ^ (-(3 / 4 + p)) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have hL := H.L_pos hu
  have hp := H.hp
  have h1 : (S.r u v + L u) ^ (-(3 / 4 + p)) ≤ L u ^ (-(3 / 4 + p)) :=
    Real.rpow_le_rpow_of_nonpos hL (by linarith) (by linarith)
  have h2 : 0 ≤ S.r u v ^ (3 / 4 : ℝ) := Real.rpow_nonneg hr.le _
  have h3 : S.r u v ^ (3 / 4 : ℝ) = S.r u v * S.r u v ^ (-(1 / 4 : ℝ)) := by
    rw [← Real.rpow_one_add' hr.le (by norm_num)]; norm_num
  refine le_of_mul_le_mul_left ?_ hr
  calc S.r u v * |S.da u v|
      ≤ B * (S.r u v ^ (3 / 4 : ℝ) * (S.r u v + L u) ^ (-(3 / 4 + p))) := H.Z_le u v hu huv
    _ ≤ B * (S.r u v ^ (3 / 4 : ℝ) * L u ^ (-(3 / 4 + p))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h1 h2) H.hB.le
    _ = _ := by rw [h3]; ring

lemma da2 (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    |S.da u v| ≤ B * S.r u v ^ (-(1 + p)) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have hp := H.hp
  have h3 : S.r u v ^ (-p) = S.r u v * S.r u v ^ (-(1 + p)) := by
    rw [← Real.rpow_one_add' hr.le (by linarith)]; congr 1; ring
  refine le_of_mul_le_mul_left ?_ hr
  calc S.r u v * |S.da u v|
      ≤ B * (S.r u v ^ (3 / 4 : ℝ) * (S.r u v + L u) ^ (-(3 / 4 + p))) := H.Z_le u v hu huv
    _ ≤ B * S.r u v ^ (-p) := mul_le_mul_of_nonneg_left (H.bar_le_II hu huv) H.hB.le
    _ = _ := by rw [h3]; ring

lemma th1_sq (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    S.th u v ^ 2 ≤ B ^ 2 * S.r u v ^ (3 / 2 : ℝ) * L u ^ (-(3 / 2 + 2 * p)) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have hL := H.L_pos hu
  have h1 := pow_le_pow_left₀ (abs_nonneg _) (H.th1 hu huv) 2
  rw [sq_abs, mul_pow, mul_pow, rpow_sq hr.le, rpow_sq hL.le] at h1
  convert h1 using 3
  · congr 1; norm_num
  · ring

lemma th2_sq (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    S.th u v ^ 2 ≤ B ^ 2 * S.r u v ^ (-(2 * p)) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have h1 := pow_le_pow_left₀ (abs_nonneg _) (H.th2 hu huv) 2
  rw [sq_abs, mul_pow, rpow_sq hr.le] at h1
  convert h1 using 3
  ring

/-! ### The mass -/

lemma m1 (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    S.m u v ≤ B ^ 2 * S.r u v ^ (5 / 2 : ℝ) * L u ^ (-(3 / 2 + 2 * p)) := by
  have hu1 := H.one_le_u hu
  have hr := S.r_pos hu1 huv
  have hL := H.L_pos hu
  set A := L u ^ (-(3 / 2 + 2 * p)) with hA
  have hA0 : 0 ≤ A := Real.rpow_nonneg hL.le _
  have h1 := cone_I (S := S) (F := fun y => S.m u y)
    (F' := fun y => 1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2)
    (k := B ^ 2 * A) (a := 5 / 2) (b := 3 / 2) hu1 huv.le (by norm_num) (by norm_num)
    ((contOn_v S.cont_m hu1).mono (fun _ hy => hy.1)) (fun y hy => S.m_v u y hu1 hy.1)
    (fun y hy => by
      have hl := S.lam_pos u y hu1 hy.1.le
      have hf0 : 0 < fOf (S.r u y) (S.m u y) := S.f_pos u y hu1 hy.1
      have hf1 : fOf (S.r u y) (S.m u y) ≤ 1 := S.f_le_one hu1 hy.1
      have ht := H.th1_sq hu hy.1
      have ht0 := sq_nonneg (S.th u y)
      rw [abs_of_nonneg (by positivity)]
      have e1 : 1 / 2 * fOf (S.r u y) (S.m u y) * S.th u y ^ 2 ≤ S.th u y ^ 2 := by nlinarith
      calc 1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2
          = S.lam u y * (1 / 2 * fOf (S.r u y) (S.m u y) * S.th u y ^ 2) := by ring
        _ ≤ S.lam u y * (B ^ 2 * A * S.r u y ^ (3 / 2 : ℝ)) :=
            mul_le_mul_of_nonneg_left (e1.trans (ht.trans_eq (by ring))) hl.le)
  simp only [S.m_diag u hu1, sub_zero] at h1
  have h2 := (le_abs_self _).trans h1
  have h3 : 0 ≤ B ^ 2 * A * S.r u v ^ (5 / 2 : ℝ) := by positivity
  calc S.m u v ≤ B ^ 2 * A / (5 / 2) * S.r u v ^ (5 / 2 : ℝ) := h2
    _ = (B ^ 2 * A * S.r u v ^ (5 / 2 : ℝ)) / (5 / 2) := by ring
    _ ≤ B ^ 2 * A * S.r u v ^ (5 / 2 : ℝ) := by linarith
    _ = _ := by ring

lemma m2 (H : Setup S p us B L) : ∃ C, 0 ≤ C ∧ ∀ u v, us ≤ u → u < v →
    S.m u v ≤ C * L u ^ (1 - 2 * p) := by
  have hp := H.hp
  have hB := H.hB
  have hp2 : 0 < 2 * p - 1 := by linarith
  refine ⟨B ^ 2 / (5 / 2) + B ^ 2 / (2 * p - 1), by positivity, fun u v hu huv => ?_⟩
  have hu1 := H.one_le_u hu
  have hL := H.L_pos hu
  set A := L u ^ (-(3 / 2 + 2 * p)) with hA
  have hA0 : 0 ≤ A := Real.rpow_nonneg hL.le _
  have aux : ∀ y, u < y → |1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2| ≤
      S.lam u y * S.th u y ^ 2 := by
    intro y hy
    have hl := S.lam_pos u y hu1 hy.le
    have hf0 : 0 < fOf (S.r u y) (S.m u y) := S.f_pos u y hu1 hy
    have hf1 : fOf (S.r u y) (S.m u y) ≤ 1 := S.f_le_one hu1 hy
    have ht0 := sq_nonneg (S.th u y)
    rw [abs_of_nonneg (by positivity)]
    have e1 : 1 / 2 * fOf (S.r u y) (S.m u y) * S.th u y ^ 2 ≤ S.th u y ^ 2 := by nlinarith
    calc 1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2
        = S.lam u y * (1 / 2 * fOf (S.r u y) (S.m u y) * S.th u y ^ 2) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left e1 hl.le
  have h1 := cone_int (S := S) H.hR (F := fun y => S.m u y)
    (F' := fun y => 1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2)
    (ℓ := L u) (k1 := B ^ 2 * A) (a1 := 5 / 2) (b1 := 3 / 2) (k2 := B ^ 2) (a2 := 2 * p - 1)
    (b2 := -(2 * p)) hu1 huv.le hL (by norm_num) (by norm_num) (by positivity) hp2 (by ring)
    (by positivity) (contOn_v S.cont_m hu1) (fun y hy => S.m_v u y hu1 hy)
    (fun y hy _ => (aux y hy).trans (mul_le_mul_of_nonneg_left
      ((H.th1_sq hu hy).trans_eq (by ring)) (S.lam_pos u y hu1 hy.le).le))
    (fun y hy _ => (aux y hy).trans (mul_le_mul_of_nonneg_left
      (H.th2_sq hu hy) (S.lam_pos u y hu1 hy.le).le))
  simp only [S.m_diag u hu1, sub_zero] at h1
  have h2 := (le_abs_self _).trans h1
  have h3 : A * L u ^ (5 / 2 : ℝ) = L u ^ (1 - 2 * p) := rpow_mul_eq hL (by ring)
  have h4 : L u ^ (-(2 * p - 1)) = L u ^ (1 - 2 * p) := by congr 1; ring
  calc S.m u v ≤ _ := h2
    _ = B ^ 2 / (5 / 2) * (A * L u ^ (5 / 2 : ℝ)) + B ^ 2 / (2 * p - 1) * L u ^ (1 - 2 * p) := by
        rw [h4]; ring
    _ = _ := by rw [h3]; ring

/-! ### `q` -/

lemma q_mul (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    S.q u v ≤ 3 * S.m u v / S.r u v ^ 2 := by
  have hu1 := H.one_le_u hu
  have hr := S.r_pos hu1 huv
  have hf := H.f_ge u v hu huv
  have hf0 : 0 < S.f u v := by linarith
  have hm := S.m_nonneg hu1 huv.le
  rw [S.q_eq]
  unfold Sol.mu
  rw [div_div, div_le_div_iff₀ (by positivity) (by positivity)]
  have h1 : 0 ≤ S.m u v * S.r u v ^ 2 := by positivity
  nlinarith [mul_le_mul_of_nonneg_left hf h1]

lemma q1 (H : Setup S p us B L) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    S.q u v ≤ 3 * B ^ 2 * S.r u v ^ (1 / 2 : ℝ) * L u ^ (-(3 / 2 + 2 * p)) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have h1 := H.q_mul hu huv
  have h2 := H.m1 hu huv
  have h3 : S.r u v ^ (5 / 2 : ℝ) = S.r u v ^ (1 / 2 : ℝ) * S.r u v ^ 2 := by
    rw [← Real.rpow_two]; exact (rpow_mul_eq hr (by norm_num)).symm
  refine h1.trans ?_
  rw [div_le_iff₀ (by positivity)]
  rw [h3] at h2
  nlinarith [h2]

lemma q2 (H : Setup S p us B L) : ∃ C, 0 ≤ C ∧ ∀ u v, us ≤ u → u < v →
    S.q u v ≤ C * S.r u v ^ (-(2 : ℝ)) * L u ^ (1 - 2 * p) := by
  obtain ⟨C, hC, h⟩ := H.m2
  refine ⟨3 * C, by positivity, fun u v hu huv => ?_⟩
  have hr := S.r_pos (H.one_le_u hu) huv
  have h1 := H.q_mul hu huv
  have h2 := h u v hu huv
  have h3 : S.r u v ^ (-(2 : ℝ)) * S.r u v ^ 2 = 1 := by
    rw [← Real.rpow_two, rpow_mul_eq hr (c := 0) (by norm_num), Real.rpow_zero]
  refine h1.trans ?_
  rw [div_le_iff₀ (by positivity)]
  calc 3 * S.m u v ≤ 3 * (C * L u ^ (1 - 2 * p)) := by linarith
    _ = 3 * C * L u ^ (1 - 2 * p) * (S.r u v ^ (-(2 : ℝ)) * S.r u v ^ 2) := by rw [h3]; ring
    _ = _ := by ring

lemma q3 (H : Setup S p us B L) : ∃ C, 0 ≤ C ∧ ∀ u v, us ≤ u → u < v →
    S.q u v ≤ C * L u ^ (-(1 + 2 * p)) := by
  obtain ⟨C, hC, h⟩ := H.q2
  have hB := H.hB
  refine ⟨3 * B ^ 2 + C, by positivity, fun u v hu huv => ?_⟩
  have hr := S.r_pos (H.one_le_u hu) huv
  have hL := H.L_pos hu
  have hA : 0 ≤ L u ^ (-(1 + 2 * p)) := Real.rpow_nonneg hL.le _
  rcases le_total (S.r u v) (L u) with hc | hc
  · have h1 := H.q1 hu huv
    have h2 : S.r u v ^ (1 / 2 : ℝ) * L u ^ (-(3 / 2 + 2 * p)) ≤ L u ^ (-(1 + 2 * p)) :=
      mul_rpow_le_I hr.le hL hc (by norm_num) (by ring)
    have h3 : 0 ≤ 3 * B ^ 2 := by positivity
    calc S.q u v ≤ 3 * B ^ 2 * (S.r u v ^ (1 / 2 : ℝ) * L u ^ (-(3 / 2 + 2 * p))) := by
          linarith
      _ ≤ 3 * B ^ 2 * L u ^ (-(1 + 2 * p)) := mul_le_mul_of_nonneg_left h2 h3
      _ ≤ _ := by nlinarith [mul_nonneg hC hA]
  · have h1 := h u v hu huv
    have h2 : S.r u v ^ (-(2 : ℝ)) * L u ^ (1 - 2 * p) ≤ L u ^ (-(1 + 2 * p)) :=
      mul_rpow_le_II hL hc (by norm_num) (by ring)
    have h3 : 0 ≤ 3 * B ^ 2 := by positivity
    calc S.q u v ≤ C * (S.r u v ^ (-(2 : ℝ)) * L u ^ (1 - 2 * p)) := by linarith
      _ ≤ C * L u ^ (-(1 + 2 * p)) := mul_le_mul_of_nonneg_left h2 hC
      _ ≤ _ := by nlinarith [mul_nonneg h3 hA]

/-! ### `ν` -/

lemma nu_le (H : Setup S p us B L) : ∃ C, 1 ≤ C ∧ ∀ u v, us ≤ u → u ≤ v →
    -S.nu u v ≤ C * (-S.nu u u) := by
  obtain ⟨C, hC, h⟩ := H.q2
  have hB := H.hB
  have hp := H.hp
  have hK : 0 ≤ 3 * B ^ 2 / (3 / 2) + C / 1 := by positivity
  refine ⟨Real.exp (3 * B ^ 2 / (3 / 2) + C / 1), Real.one_le_exp hK, fun u v hu huv => ?_⟩
  have hu1 := H.one_le_u hu
  have hL := H.L_pos hu
  set A := L u ^ (-(3 / 2 + 2 * p)) with hA
  have hA0 : 0 ≤ A := Real.rpow_nonneg hL.le _
  set A' := L u ^ (1 - 2 * p) with hA'
  have hA0' : 0 ≤ A' := Real.rpow_nonneg hL.le _
  have hpos : ∀ y, u ≤ y → 0 < -S.nu u y := fun y hy => by linarith [S.nu_neg u y hu1 hy]
  have hc : ContinuousOn (fun y => Real.log (-S.nu u y)) (Ici u) :=
    ((contOn_v S.cont_nu hu1).neg).log (fun y hy => (hpos y hy).ne')
  have hd : ∀ y, u < y → HasDerivAt (fun y => Real.log (-S.nu u y)) (S.q u y * S.lam u y) y := by
    intro y hy
    have h0 := (hpos y hy.le).ne'
    refine (((S.nu_v u y hu1 hy).neg).log h0).congr_deriv ?_
    have h0' : S.nu u y ≠ 0 := by intro h; apply h0; rw [h]; ring
    change -(S.q u y * S.lam u y * S.nu u y) / -S.nu u y = _
    field_simp
  have h1 := cone_int (S := S) H.hR (F := fun y => Real.log (-S.nu u y))
    (F' := fun y => S.q u y * S.lam u y)
    (ℓ := L u) (k1 := 3 * B ^ 2 * A) (a1 := 3 / 2) (b1 := 1 / 2) (k2 := C * A') (a2 := 1)
    (b2 := -(2 : ℝ)) hu1 huv hL (by norm_num) (by norm_num) (by positivity) one_pos (by norm_num)
    (by positivity) hc hd
    (fun y hy _ => by
      have hl := S.lam_pos u y hu1 hy.le
      have hq := S.q_nonneg hu1 hy
      rw [abs_of_nonneg (by positivity), mul_comm]
      exact mul_le_mul_of_nonneg_left ((H.q1 hu hy).trans_eq (by ring)) hl.le)
    (fun y hy _ => by
      have hl := S.lam_pos u y hu1 hy.le
      have hq := S.q_nonneg hu1 hy
      rw [abs_of_nonneg (by positivity), mul_comm]
      exact mul_le_mul_of_nonneg_left ((h u y hu hy).trans_eq (by ring)) hl.le)
  have e1 : A * L u ^ (3 / 2 : ℝ) ≤ 1 := by
    rw [rpow_mul_eq hL (c := -(2 * p)) (by ring)]
    exact Real.rpow_le_one_of_one_le_of_nonpos (H.L_ge hu) (by linarith)
  have e2 : A' * L u ^ (-(1 : ℝ)) ≤ 1 := by
    rw [rpow_mul_eq hL (c := -(2 * p)) (by ring)]
    exact Real.rpow_le_one_of_one_le_of_nonpos (H.L_ge hu) (by linarith)
  have e3 : Real.log (-S.nu u v) - Real.log (-S.nu u u) ≤ 3 * B ^ 2 / (3 / 2) + C / 1 := by
    refine ((le_abs_self _).trans h1).trans ?_
    have e4 : 0 ≤ 3 * B ^ 2 / (3 / 2) := by positivity
    have e5 : 0 ≤ C / 1 := by positivity
    calc 3 * B ^ 2 * A / (3 / 2) * L u ^ (3 / 2 : ℝ) + C * A' / 1 * L u ^ (-(1 : ℝ))
        = 3 * B ^ 2 / (3 / 2) * (A * L u ^ (3 / 2 : ℝ)) + C / 1 * (A' * L u ^ (-(1 : ℝ))) := by
          ring
      _ ≤ 3 * B ^ 2 / (3 / 2) * 1 + C / 1 * 1 :=
          add_le_add (mul_le_mul_of_nonneg_left e1 e4) (mul_le_mul_of_nonneg_left e2 e5)
      _ = _ := by ring
  have h5 := hpos v huv
  have h6 := hpos u le_rfl
  calc -S.nu u v = Real.exp (Real.log (-S.nu u v)) := (Real.exp_log h5).symm
    _ ≤ Real.exp (3 * B ^ 2 / (3 / 2) + C / 1 + Real.log (-S.nu u u)) :=
        Real.exp_le_exp.2 (by linarith)
    _ = _ := by rw [Real.exp_add, Real.exp_log h6]

/-! ### `ζ` -/

/-- From a bound of `ν ζ` to a bound of `ζ`. -/
lemma ze_of_nuze (H : Setup S p us B L) {u v X : ℝ} (hu : us ≤ u) (huv : u ≤ v)
    (h : |S.nu u v * S.ze u v| ≤ (-S.nu u u) * X) : |S.ze u v| ≤ X := by
  have hn := H.n_pos hu
  have h1 := S.nu_anti_v (H.one_le_u hu) le_rfl huv
  rw [abs_mul, abs_of_neg (S.nu_neg u v (H.one_le_u hu) huv)] at h
  refine le_of_mul_le_mul_left ?_ hn
  refine le_trans ?_ h
  exact mul_le_mul_of_nonneg_right (by linarith) (abs_nonneg _)

lemma ze (H : Setup S p us B L) : ∃ C, 0 ≤ C ∧
    (∀ u v, us ≤ u → u < v →
      |S.ze u v| ≤ C * S.r u v ^ (3 / 4 : ℝ) * L u ^ (-(3 / 4 + p))) ∧
    (∀ u v, us ≤ u → u < v → |S.ze u v| ≤ C * L u ^ (-p)) := by
  obtain ⟨N, hN, h⟩ := H.nu_le
  have hB := H.hB
  have hp := H.hp
  have hp0 : 0 < p := by linarith
  have hN0 : 0 < N := by linarith
  -- the derivative of `ν ζ`
  have key : ∀ u y Y, us ≤ u → u < y → |S.th u y| ≤ Y →
      |-(S.nu u y / S.r u y) * S.lam u y * S.th u y| ≤
        S.lam u y * (N * (-S.nu u u) * (Y / S.r u y)) := by
    intro u y Y hu hy hY
    have hu1 := H.one_le_u hu
    have hl := S.lam_pos u y hu1 hy.le
    have hr := S.r_pos hu1 hy
    have hn := S.nu_neg u y hu1 hy.le
    have hn2 := h u y hu hy.le
    have hY0 := (abs_nonneg _).trans hY
    have e1 : |-(S.nu u y / S.r u y) * S.lam u y * S.th u y| =
        S.lam u y * ((-S.nu u y) * (|S.th u y| / S.r u y)) := by
      rw [abs_mul, abs_mul, abs_neg, abs_div, abs_of_neg hn, abs_of_pos hr, abs_of_pos hl]
      ring
    rw [e1]
    refine mul_le_mul_of_nonneg_left ?_ hl.le
    refine mul_le_mul hn2 (div_le_div_of_nonneg_right hY hr.le) (by positivity) ?_
    exact mul_nonneg hN0.le (H.n_pos hu).le
  have hcont : ∀ u, 1 ≤ u → ContinuousOn (fun y => S.nu u y * S.ze u y) (Ici u) := fun u hu =>
    (contOn_v S.cont_nu hu).mul (contOn_v S.cont_ze hu)
  have hI : ∀ u y, us ≤ u → u < y →
      |-(S.nu u y / S.r u y) * S.lam u y * S.th u y| ≤
        S.lam u y * (N * (-S.nu u u) * B * L u ^ (-(3 / 4 + p)) * S.r u y ^ (-(1 / 4) : ℝ)) := by
    intro u y hu hy
    have hr := S.r_pos (H.one_le_u hu) hy
    refine (key u y _ hu hy (H.th1 hu hy)).trans_eq ?_
    have : S.r u y ^ (-(1 / 4) : ℝ) = S.r u y ^ (3 / 4 : ℝ) / S.r u y := by
      rw [← Real.rpow_sub_one hr.ne']; norm_num
    rw [this]; ring
  have hII : ∀ u y, us ≤ u → u < y →
      |-(S.nu u y / S.r u y) * S.lam u y * S.th u y| ≤
        S.lam u y * (N * (-S.nu u u) * B * S.r u y ^ (-p - 1)) := by
    intro u y hu hy
    have hr := S.r_pos (H.one_le_u hu) hy
    refine (key u y _ hu hy (H.th2 hu hy)).trans_eq ?_
    rw [Real.rpow_sub_one hr.ne']; ring
  refine ⟨N * B / (3 / 4) + N * B / p, by positivity, fun u v hu huv => ?_, fun u v hu huv => ?_⟩
  · have hu1 := H.one_le_u hu
    have hr := S.r_pos hu1 huv
    have hL := H.L_pos hu
    have hn := H.n_pos hu
    set A := L u ^ (-(3 / 4 + p)) with hA
    have hA0 : 0 ≤ A := Real.rpow_nonneg hL.le _
    have h1 := cone_I (S := S) (F := fun y => S.nu u y * S.ze u y)
      (F' := fun y => -(S.nu u y / S.r u y) * S.lam u y * S.th u y)
      (k := N * (-S.nu u u) * B * A) (a := 3 / 4) (b := -(1 / 4)) hu1 huv.le (by norm_num)
      (by norm_num) ((hcont u hu1).mono (fun _ hy => hy.1)) (fun y hy => S.nuze_v hu1 hy.1)
      (fun y hy => hI u y hu hy.1)
    simp only [S.ze_diag u hu1, mul_zero, sub_zero] at h1
    refine H.ze_of_nuze hu huv.le (h1.trans ?_)
    have h2 : 0 ≤ S.r u v ^ (3 / 4 : ℝ) := Real.rpow_nonneg hr.le _
    have h3 : 0 ≤ (-S.nu u u) * (N * B / p * S.r u v ^ (3 / 4 : ℝ) * A) := by positivity
    calc N * (-S.nu u u) * B * A / (3 / 4) * S.r u v ^ (3 / 4 : ℝ)
        = (-S.nu u u) * (N * B / (3 / 4) * S.r u v ^ (3 / 4 : ℝ) * A) := by ring
      _ ≤ (-S.nu u u) * (N * B / (3 / 4) * S.r u v ^ (3 / 4 : ℝ) * A) +
          (-S.nu u u) * (N * B / p * S.r u v ^ (3 / 4 : ℝ) * A) := by linarith
      _ = _ := by ring
  · have hu1 := H.one_le_u hu
    have hL := H.L_pos hu
    have hn := H.n_pos hu
    set A := L u ^ (-(3 / 4 + p)) with hA
    have hA0 : 0 ≤ A := Real.rpow_nonneg hL.le _
    have h1 := cone_int (S := S) H.hR (F := fun y => S.nu u y * S.ze u y)
      (F' := fun y => -(S.nu u y / S.r u y) * S.lam u y * S.th u y) (ℓ := L u)
      (k1 := N * (-S.nu u u) * B * A) (a1 := 3 / 4) (b1 := -(1 / 4))
      (k2 := N * (-S.nu u u) * B) (a2 := p) (b2 := -p - 1)
      hu1 huv.le hL (by norm_num) (by norm_num) (by positivity) hp0 rfl (by positivity)
      (hcont u hu1) (fun y hy => S.nuze_v hu1 hy)
      (fun y hy _ => hI u y hu hy) (fun y hy _ => hII u y hu hy)
    simp only [S.ze_diag u hu1, mul_zero, sub_zero] at h1
    refine H.ze_of_nuze hu huv.le (h1.trans_eq ?_)
    have h2 : A * L u ^ (3 / 4 : ℝ) = L u ^ (-p) := rpow_mul_eq hL (by ring)
    calc N * (-S.nu u u) * B * A / (3 / 4) * L u ^ (3 / 4 : ℝ) +
          N * (-S.nu u u) * B / p * L u ^ (-p)
        = (-S.nu u u) * (N * B / (3 / 4) * (A * L u ^ (3 / 4 : ℝ)) + N * B / p * L u ^ (-p)) := by
          ring
      _ = _ := by rw [h2]; ring

end Setup
end DecayAux
end ScalarCollapse
