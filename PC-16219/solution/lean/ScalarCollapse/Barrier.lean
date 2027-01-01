import ScalarCollapse.Cone
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv

/-!
# Lemma 7: small `Z` on one cone gives small, decaying `Z` on all later cones
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace Sol

/-- `D(u) = ∫_{us}^u (-ν) dx` along the centre. -/
def Dc (S : Sol) (us u : ℝ) : ℝ := ∫ x in us..u, -S.nu x x

/-- The barrier `r^{3/4} (r + L)^{-3/4-p}` with `L = 1 + D(u)`. -/
def bar (S : Sol) (p us u v : ℝ) : ℝ :=
  S.r u v ^ (3 / 4 : ℝ) * (S.r u v + (1 + S.Dc us u)) ^ (-(3 / 4 + p))

/-- The conclusion of Lemma 7. -/
structure Small (S : Sol) (p us B : ℝ) : Prop where
  hus : 1 ≤ us
  hp : 1 / 2 < p
  hp1 : p ≤ 7 / 8
  hB : 0 < B
  f_ge : ∀ u v, us ≤ u → u < v → 99 / 100 ≤ S.f u v
  Z_small : ∀ u v, us ≤ u → u < v → S.Z u v ≤ 1 / 50
  Z_le : ∀ u v, us ≤ u → u < v → S.Z u v ≤ B * S.bar p us u v
  th_le : ∀ u v, us ≤ u → u < v → |S.th u v| ≤ B * S.bar p us u v

end Sol

namespace Barrier

variable (S : Sol)

/-! ### Compact sets and the function `D` -/

/-- The triangles `{a ≤ u ≤ b, u ≤ v ≤ Vs}` are compact. -/
lemma isCompact_T (a b Vs : ℝ) :
    IsCompact {q : ℝ × ℝ | a ≤ q.1 ∧ q.1 ≤ b ∧ q.1 ≤ q.2 ∧ q.2 ≤ Vs} := by
  have h1 : IsCompact ((Icc a b ×ˢ Icc a Vs) ∩ {q : ℝ × ℝ | q.1 ≤ q.2}) :=
    (isCompact_Icc.prod isCompact_Icc).inter_right (isClosed_le continuous_fst continuous_snd)
  convert h1 using 1
  ext q
  simp only [mem_ofPred_eq, mem_inter_iff, mem_prod, mem_Icc]
  constructor
  · rintro ⟨a1, a2, a3, a4⟩
    exact ⟨⟨⟨a1, a2⟩, ⟨a1.trans a3, a4⟩⟩, a3⟩
  · rintro ⟨⟨⟨a1, a2⟩, ⟨a3, a4⟩⟩, a5⟩
    exact ⟨a1, a2, a5, a4⟩

/-- The sets `{a ≤ u ≤ b, u ≤ v ≤ Vs, r ≥ ε}` are compact. -/
lemma isCompact_K {a : ℝ} (ha : 1 ≤ a) (b Vs ε : ℝ) :
    IsCompact {q : ℝ × ℝ | a ≤ q.1 ∧ q.1 ≤ b ∧ q.1 ≤ q.2 ∧ q.2 ≤ Vs ∧ ε ≤ S.r q.1 q.2} := by
  have h1 := isCompact_T a b Vs
  have h2 : ContinuousOn (fun q : ℝ × ℝ => S.r q.1 q.2)
      {q : ℝ × ℝ | a ≤ q.1 ∧ q.1 ≤ b ∧ q.1 ≤ q.2 ∧ q.2 ≤ Vs} :=
    S.cont_r.mono (fun q hq => ⟨ha.trans hq.1, hq.2.2.1⟩)
  have h3 := h2.preimage_isClosed_of_isClosed h1.isClosed (isClosed_Ici (a := ε))
  have h4 := h1.of_isClosed_subset h3 inter_subset_left
  convert h4 using 1
  ext q
  simp only [mem_ofPred_eq, mem_inter_iff, mem_preimage, mem_Ici]
  tauto

/-- `∂_r α` is bounded on compact triangles. -/
lemma da_bdd {a : ℝ} (ha : 1 ≤ a) (b Vs : ℝ) :
    ∃ C, 0 ≤ C ∧ ∀ u v, a ≤ u → u ≤ b → u ≤ v → v ≤ Vs → |S.da u v| ≤ C := by
  obtain ⟨C, hC⟩ := (isCompact_T a b Vs).exists_bound_of_continuousOn
    (f := fun q : ℝ × ℝ => S.da q.1 q.2)
    (S.cont_da.mono (fun q hq => ⟨ha.trans hq.1, hq.2.2.1⟩))
  refine ⟨max C 0, le_max_right _ _, fun u v h1 h2 h3 h4 => ?_⟩
  exact (hC (u, v) ⟨h1, h2, h3, h4⟩).trans (le_max_left _ _)

lemma contOn_diag : ContinuousOn (fun x => S.nu x x) (Ici 1) :=
  S.cont_nu.comp (f := fun x : ℝ => ((x, x) : ℝ × ℝ))
    (continuous_id.prodMk continuous_id).continuousOn (fun _ hx => ⟨hx, le_rfl⟩)

lemma Dc_self (us : ℝ) : S.Dc us us = 0 := intervalIntegral.integral_same

lemma Dc_deriv {us u : ℝ} (hus : 1 ≤ us) (hu : us < u) :
    HasDerivAt (fun x => S.Dc us x) (-S.nu u u) u := by
  have hc : ContinuousOn (fun x => -S.nu x x) (Ici 1) := (contOn_diag S).neg
  have hc' : ContinuousOn (fun x => -S.nu x x) (Ioi 1) := hc.mono Ioi_subset_Ici_self
  have hu1 : 1 < u := hus.trans_lt hu
  have h1 : IntervalIntegrable (fun x => -S.nu x x) MeasureTheory.volume us u := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le hu.le]
    exact hc.mono (fun x hx => hus.trans hx.1)
  exact intervalIntegral.integral_hasDerivAt_right h1
    (hc'.stronglyMeasurableAtFilter isOpen_Ioi u hu1) (hc.continuousAt (Ici_mem_nhds hu1))

lemma contOn_Dc {us : ℝ} (hus : 1 ≤ us) : ContinuousOn (fun x => S.Dc us x) (Ici us) := by
  intro u hu
  have hu' : us ≤ u := hu
  have h1 : IntervalIntegrable (fun x => -S.nu x x) MeasureTheory.volume us (u + 1) := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le (by linarith)]
    exact (contOn_diag S).neg.mono (fun x hx => hus.trans hx.1)
  have h2 := intervalIntegral.continuousOn_primitive_interval' h1 left_mem_uIcc
  rw [uIcc_of_le (by linarith)] at h2
  have h3 : ContinuousWithinAt (fun x => S.Dc us x) (Icc us (u + 1)) u :=
    h2 u ⟨hu', by linarith⟩
  refine h3.mono_of_mem_nhdsWithin ?_
  rw [← Ici_inter_Iic]
  exact inter_mem self_mem_nhdsWithin (mem_nhdsWithin_of_mem_nhds (Iic_mem_nhds (by linarith)))

lemma Dc_mono {us u u' : ℝ} (hus : 1 ≤ us) (hu : us ≤ u) (huu : u ≤ u') :
    S.Dc us u ≤ S.Dc us u' :=
  le_of_deriv_nonneg (F := fun x => S.Dc us x) (F' := fun x => -S.nu x x) huu
    ((contOn_Dc S hus).mono (fun _ hx => hu.trans hx.1))
    (fun x hx => Dc_deriv S hus (hu.trans_lt hx.1))
    (fun x hx => by
      have := S.nu_neg x x (hus.trans (hu.trans hx.1.le)) le_rfl
      linarith)

lemma Dc_nonneg {us u : ℝ} (hus : 1 ≤ us) (hu : us ≤ u) : 0 ≤ S.Dc us u := by
  have := Dc_mono S hus le_rfl hu
  rwa [Dc_self] at this

/-! ### The barrier `bar` -/

section bar

variable {p us u v : ℝ}

lemma base_ge (hus : 1 ≤ us) (hu : us ≤ u) (huv : u ≤ v) : 1 ≤ S.r u v + (1 + S.Dc us u) := by
  have h1 := S.r_nonneg (hus.trans hu) huv
  have h2 := Dc_nonneg S hus hu
  linarith

lemma bar_pos (hus : 1 ≤ us) (hu : us ≤ u) (huv : u < v) : 0 < S.bar p us u v := by
  have h1 := S.r_pos (hus.trans hu) huv
  have h2 := base_ge S hus hu huv.le
  exact mul_pos (Real.rpow_pos_of_pos h1 _) (Real.rpow_pos_of_pos (by linarith) _)

lemma cont_bar (hus : 1 ≤ us) :
    ContinuousOn (fun q : ℝ × ℝ => S.bar p us q.1 q.2) {q | us ≤ q.1 ∧ q.1 ≤ q.2} := by
  have h1 : ContinuousOn (fun q : ℝ × ℝ => S.r q.1 q.2) {q : ℝ × ℝ | us ≤ q.1 ∧ q.1 ≤ q.2} :=
    S.cont_r.mono (fun q hq => ⟨hus.trans hq.1, hq.2⟩)
  have h2 : ContinuousOn (fun q : ℝ × ℝ => S.Dc us q.1) {q : ℝ × ℝ | us ≤ q.1 ∧ q.1 ≤ q.2} :=
    (contOn_Dc S hus).comp (f := fun q : ℝ × ℝ => q.1) continuous_fst.continuousOn
      (fun q hq => hq.1)
  refine (h1.rpow_const (fun q _ => Or.inr (by norm_num))).mul
    ((h1.add (continuousOn_const.add h2)).rpow_const (fun q hq => Or.inl ?_))
  have := base_ge S hus hq.1 hq.2
  exact (by linarith : (0:ℝ) < S.r q.1 q.2 + (1 + S.Dc us q.1)).ne'

/-- The derivative of `bar` along a cone. -/
lemma bar_v (hus : 1 ≤ us) (hu : us ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.bar p us u y)
      (S.lam u v * S.bar p us u v *
        (3 / 4 / S.r u v - (3 / 4 + p) / (S.r u v + (1 + S.Dc us u)))) v := by
  have h1 := S.r_pos (hus.trans hu) huv
  have h2 : 0 < S.r u v + (1 + S.Dc us u) := by linarith [base_ge S hus hu huv.le]
  have h3 := S.r_v u v (hus.trans hu) huv
  refine ((h3.rpow_const (p := (3 / 4 : ℝ)) (Or.inl h1.ne')).mul
    ((h3.add_const (1 + S.Dc us u)).rpow_const (p := -(3 / 4 + p)) (Or.inl h2.ne'))).congr_deriv ?_
  unfold Sol.bar
  rw [Real.rpow_sub_one h1.ne', Real.rpow_sub_one h2.ne']
  field_simp
  ring

/-- The derivative of `bar` along an ingoing ray. -/
lemma bar_u (hus : 1 ≤ us) (hu : us < u) (huv : u < v) :
    HasDerivAt (fun x => S.bar p us x v)
      (S.bar p us u v * (3 / 4 * (S.nu u v / S.r u v) -
        (3 / 4 + p) * ((S.nu u v - S.nu u u) / (S.r u v + (1 + S.Dc us u))))) u := by
  have h1 := S.r_pos (hus.trans hu.le) huv
  have h2 : 0 < S.r u v + (1 + S.Dc us u) := by linarith [base_ge S hus hu.le huv.le]
  have h3 := S.r_u u v (hus.trans_lt hu) huv
  have h4 := h3.add ((Dc_deriv S hus hu).const_add 1)
  refine ((h3.rpow_const (p := (3 / 4 : ℝ)) (Or.inl h1.ne')).mul
    (h4.rpow_const (p := -(3 / 4 + p)) (Or.inl h2.ne'))).congr_deriv ?_
  unfold Sol.bar
  simp only [Pi.add_apply]
  rw [Real.rpow_sub_one h1.ne', Real.rpow_sub_one h2.ne']
  field_simp
  ring

end bar

/-! ### Estimates along one cone -/

lemma Z_eq {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) : |S.r u v * S.da u v| = S.Z u v := by
  rw [abs_mul, abs_of_nonneg (S.r_nonneg hu huv)]
  rfl

/-- Continuity along a cone up to the centre. -/
lemma contOn_Icc {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q) {u : ℝ}
    (hu : 1 ≤ u) (v : ℝ) : ContinuousOn (fun y => F u y) (Icc u v) :=
  (contOn_v hF hu).mono (fun _ hy => hy.1)

/-- If `Z ≤ δ` between the centre and `v`, then `|θ| ≤ δ` at `v`. -/
lemma th_le_of_Z {δ u v : ℝ} (hu : 1 ≤ u) (huv : u < v)
    (hZ : ∀ y, u < y → y ≤ v → S.Z u y ≤ δ) : |S.th u v| ≤ δ := by
  have hr := S.r_pos hu huv
  have h1 := abs_sub_le_of_deriv_le (F := fun y => S.r u y * S.th u y)
    (F' := fun y => S.lam u y * (S.r u y * S.da u y))
    (G := fun y => δ * S.r u y) (G' := fun y => δ * S.lam u y) huv.le
    ((contOn_Icc S.cont_r hu v).mul (contOn_Icc S.cont_th hu v))
    (continuousOn_const.mul (contOn_Icc S.cont_r hu v))
    (fun y hy => S.rth_v hu hy.1)
    (fun y hy => (S.r_v u y hu hy.1).const_mul δ)
    (fun y hy => by
      have hlam := S.lam_pos u y hu hy.1.le
      rw [abs_mul, abs_of_pos hlam, Z_eq S hu hy.1.le, mul_comm δ]
      exact mul_le_mul_of_nonneg_left (hZ y hy.1 hy.2.le) hlam.le)
  simp only [S.r_diag u hu, zero_mul, mul_zero, sub_zero] at h1
  rw [abs_mul, abs_of_pos hr, mul_comm δ] at h1
  exact le_of_mul_le_mul_left h1 hr

/-- `∂_v (2m) ≤ δ² λ` if `|θ| ≤ δ`. -/
lemma mass_rate {δ u y : ℝ} (hu : 1 ≤ u) (huy : u < y) (hth : |S.th u y| ≤ δ) :
    0 ≤ δ ^ 2 * S.lam u y -
      2 * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2) := by
  have hlam := S.lam_pos u y hu huy.le
  have hf1 := S.f_le_one hu huy
  have h2 : S.th u y ^ 2 ≤ δ ^ 2 := by
    have := pow_le_pow_left₀ (abs_nonneg _) hth 2
    rwa [sq_abs] at this
  have h3 : S.f u y * S.th u y ^ 2 ≤ δ ^ 2 := by
    calc S.f u y * S.th u y ^ 2 ≤ 1 * S.th u y ^ 2 :=
          mul_le_mul_of_nonneg_right hf1 (sq_nonneg _)
      _ ≤ δ ^ 2 := by rwa [one_mul]
  have h4 : δ ^ 2 * S.lam u y -
      2 * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2) =
      S.lam u y * (δ ^ 2 - S.f u y * S.th u y ^ 2) := by
    unfold Sol.f
    ring
  rw [h4]
  exact mul_nonneg hlam.le (by linarith)

/-- If `|θ| ≤ δ` between the centre and `v`, then `μ ≤ δ²` at `v`. -/
lemma mu_le_of_th {δ u v : ℝ} (hu : 1 ≤ u) (huv : u < v)
    (hth : ∀ y, u < y → y ≤ v → |S.th u y| ≤ δ) : S.mu u v ≤ δ ^ 2 := by
  have hr := S.r_pos hu huv
  have c1 : ContinuousOn (fun y => δ ^ 2 * S.r u y) (Icc u v) :=
    continuousOn_const.mul (contOn_Icc S.cont_r hu v)
  have c2 : ContinuousOn (fun y => 2 * S.m u y) (Icc u v) :=
    continuousOn_const.mul (contOn_Icc S.cont_m hu v)
  have d1 : ∀ y ∈ Ioo u v, HasDerivAt (fun y => δ ^ 2 * S.r u y) (δ ^ 2 * S.lam u y) y :=
    fun y hy => (S.r_v u y hu hy.1).const_mul (δ ^ 2)
  have d2 : ∀ y ∈ Ioo u v, HasDerivAt (fun y => 2 * S.m u y)
      (2 * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2)) y :=
    fun y hy => (S.m_v u y hu hy.1).const_mul 2
  have h1 : δ ^ 2 * S.r u u - 2 * S.m u u ≤ δ ^ 2 * S.r u v - 2 * S.m u v :=
    le_of_deriv_nonneg (F := fun y => δ ^ 2 * S.r u y - 2 * S.m u y)
      (F' := fun y => δ ^ 2 * S.lam u y -
        2 * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2)) huv.le
      (c1.sub c2) (fun y hy => (d1 y hy).sub (d2 y hy))
      (fun y hy => mass_rate S hu hy.1 (hth y hy.1 hy.2.le))
  simp only [S.r_diag u hu, S.m_diag u hu, mul_zero, sub_zero] at h1
  unfold Sol.mu
  rw [div_le_iff₀ hr]
  linarith

/-- If `Z ≤ A bar` between the centre and `v`, then `|θ| ≤ 8 A bar` at `v`. -/
lemma th_le_of_bar {p us A u v : ℝ} (hp : 0 ≤ p) (hp1 : p ≤ 7 / 8) (hus : 1 ≤ us) (hu : us ≤ u)
    (huv : u < v) (hA : 0 ≤ A) (hZ : ∀ y, u < y → y ≤ v → S.Z u y ≤ A * S.bar p us u y) :
    |S.th u v| ≤ 8 * A * S.bar p us u v := by
  have hu1 : 1 ≤ u := hus.trans hu
  have hr := S.r_pos hu1 huv
  have hbc : ContinuousOn (fun y => S.bar p us u y) (Icc u v) :=
    (cont_bar S hus (p := p)).comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
      (continuous_const.prodMk continuous_id).continuousOn (fun y hy => ⟨hu, hy.1⟩)
  have h1 := abs_sub_le_of_deriv_le (F := fun y => S.r u y * S.th u y)
    (F' := fun y => S.lam u y * (S.r u y * S.da u y))
    (G := fun y => 8 * A * (S.r u y * S.bar p us u y))
    (G' := fun y => 8 * A * (S.lam u y * S.bar p us u y + S.r u y * (S.lam u y * S.bar p us u y *
        (3 / 4 / S.r u y - (3 / 4 + p) / (S.r u y + (1 + S.Dc us u)))))) huv.le
    ((contOn_Icc S.cont_r hu1 v).mul (contOn_Icc S.cont_th hu1 v))
    (continuousOn_const.mul ((contOn_Icc S.cont_r hu1 v).mul hbc))
    (fun y hy => S.rth_v hu1 hy.1)
    (fun y hy => ((S.r_v u y hu1 hy.1).mul (bar_v S hus hu hy.1)).const_mul _)
    (fun y hy => by
      have hlam := S.lam_pos u y hu1 hy.1.le
      have hb := bar_pos S hus hu hy.1 (p := p)
      have hry := S.r_pos hu1 hy.1
      have hD := Dc_nonneg S hus hu
      have h2 : 0 < S.r u y + (1 + S.Dc us u) := by linarith
      have h3 : S.r u y / (S.r u y + (1 + S.Dc us u)) ≤ 1 := by
        rw [div_le_one h2]
        linarith
      have h4 : 8 * A * (S.lam u y * S.bar p us u y + S.r u y * (S.lam u y * S.bar p us u y *
          (3 / 4 / S.r u y - (3 / 4 + p) / (S.r u y + (1 + S.Dc us u))))) =
          S.lam u y * (A * S.bar p us u y) *
            (8 * (7 / 4 - (3 / 4 + p) * (S.r u y / (S.r u y + (1 + S.Dc us u))))) := by
        field_simp
        ring
      have h5 : 1 ≤ 8 * (7 / 4 - (3 / 4 + p) * (S.r u y / (S.r u y + (1 + S.Dc us u)))) := by
        have := mul_le_mul_of_nonneg_left h3 (by linarith : 0 ≤ 3 / 4 + p)
        linarith
      rw [abs_mul, abs_of_pos hlam, Z_eq S hu1 hy.1.le, h4]
      have h6 := mul_le_mul_of_nonneg_left (hZ y hy.1 hy.2.le) hlam.le
      have h7 : 0 ≤ S.lam u y * (A * S.bar p us u y) := by positivity
      have h8 := mul_le_mul_of_nonneg_left h5 h7
      rw [mul_one] at h8
      exact h6.trans h8)
  simp only [S.r_diag u hu1, zero_mul, mul_zero, sub_zero] at h1
  rw [abs_mul, abs_of_pos hr] at h1
  have h2 : S.r u v * |S.th u v| ≤ S.r u v * (8 * A * S.bar p us u v) := by linarith
  exact le_of_mul_le_mul_left h2 hr

/-! ### The source and one ingoing ray -/

/-- Pointwise bound of the source. -/
lemma src_le {T d u v : ℝ} (hu : 1 ≤ u) (huv : u < v) (hT : |S.th u v| ≤ T) (hd : |S.th u v| ≤ d)
    (hmu : S.mu u v ≤ d ^ 2) (hd1 : d ≤ 1 / 2) : |S.Src u v| ≤ 4 * d ^ 2 * T := by
  have hf := S.f_pos' hu huv
  have hd0 : 0 ≤ d := (abs_nonneg _).trans hd
  have hT0 : 0 ≤ T := (abs_nonneg _).trans hT
  have hmu0 := S.mu_nonneg hu huv.le
  have h1 : S.th u v ^ 2 ≤ d ^ 2 := by
    have := pow_le_pow_left₀ (abs_nonneg _) hd 2
    rwa [sq_abs] at this
  have h2 : |S.th u v ^ 2 - 3 * S.mu u v| ≤ 3 * d ^ 2 := by
    rw [abs_le]
    constructor
    · nlinarith [sq_nonneg (S.th u v)]
    · nlinarith [sq_nonneg d]
  have h3 : d ^ 2 ≤ 1 / 4 := by nlinarith
  have h4 : 3 / 4 ≤ S.f u v := by
    rw [S.f_eq]
    linarith
  unfold Sol.Src
  rw [abs_div, abs_mul, abs_of_pos hf, div_le_iff₀ hf]
  calc |S.th u v| * |S.th u v ^ 2 - 3 * S.mu u v| ≤ T * (3 * d ^ 2) :=
        mul_le_mul hT h2 (abs_nonneg _) hT0
    _ = 4 * d ^ 2 * T * (3 / 4) := by ring
    _ ≤ 4 * d ^ 2 * T * S.f u v := mul_le_mul_of_nonneg_left h4 (by positivity)

/-- Transport of `Z ≤ H` along one ingoing ray. -/
lemma ray {a u v : ℝ} {H H' : ℝ → ℝ} (ha : 1 ≤ a) (hau : a ≤ u) (huv : u < v)
    (hHc : ContinuousOn H (Icc a u)) (hHd : ∀ x ∈ Ioo a u, HasDerivAt H (H' x) x)
    (hH0 : ∀ x ∈ Ioo a u, 0 < H x)
    (hH' : ∀ x ∈ Ioo a u, S.nu x v / S.r x v * (3 / 4 * H x) ≤ H' x)
    (hmu : ∀ x ∈ Ioo a u, S.mu x v ≤ 1 / 625)
    (hsrc : ∀ x ∈ Ioo a u, |S.Src x v| ≤ 1 / 10 * H x)
    (h0 : S.Z a v ≤ H a) : S.Z u v ≤ H u := by
  have hrc : ContinuousOn (fun x => S.r x v) (Icc a u) :=
    (contOn_u S.cont_r v).mono (fun x hx => ⟨ha.trans hx.1, hx.2.trans huv.le⟩)
  have hac : ContinuousOn (fun x => S.da x v) (Icc a u) :=
    (contOn_u S.cont_da v).mono (fun x hx => ⟨ha.trans hx.1, hx.2.trans huv.le⟩)
  -- the damping factor
  have hco : ∀ x ∈ Ioo a u, 99 / 100 ≤ 1 - 2 * S.mu x v / S.f x v := by
    intro x hx
    have h1 := hmu x hx
    have h2 := S.f_eq x v
    have h3 : 0 < S.f x v := by linarith
    have h4 : 2 * S.mu x v / S.f x v ≤ 1 / 100 := by
      rw [div_le_iff₀ h3]
      linarith
    linarith
  have hfac : ∀ x ∈ Ioo a u, 0 ≤ -S.nu x v / S.r x v := by
    intro x hx
    have h1 := S.r_pos (ha.trans hx.1.le) (hx.2.trans huv)
    have h2 := S.nu_neg x v (ha.trans hx.1.le) (hx.2.trans huv).le
    exact div_nonneg (by linarith) h1.le
  have key := abs_barrier (F := fun x => S.r x v * S.da x v) (G := H)
    (F' := fun x => (-S.nu x v / S.r x v) *
        (-(1 - 2 * S.mu x v / S.f x v) * (S.r x v * S.da x v) + S.Src x v))
    (G' := H') (a := a) (b := u) (hrc.mul hac) hHc
    (fun x hx => S.rda_u (ha.trans_lt hx.1) (hx.2.trans huv)) hHd
    (by
      rw [Z_eq S ha (hau.trans huv.le)]
      exact h0)
    (by
      intro x hx hlt
      have h1 := hfac x hx
      have h2 := hco x hx
      have h3 := (abs_le.1 (hsrc x hx)).2
      have h4 := hH0 x hx
      have h5 : -(1 - 2 * S.mu x v / S.f x v) * (S.r x v * S.da x v) + S.Src x v ≤
          -(3 / 4 * H x) := by
        have := mul_le_mul_of_nonneg_right h2 (h4.trans hlt).le
        linarith
      calc _ ≤ (-S.nu x v / S.r x v) * -(3 / 4 * H x) := mul_le_mul_of_nonneg_left h5 h1
        _ = S.nu x v / S.r x v * (3 / 4 * H x) := by ring
        _ ≤ H' x := hH' x hx)
    (by
      intro x hx hlt
      have h1 := hfac x hx
      have h2 := hco x hx
      have h3 := (abs_le.1 (hsrc x hx)).1
      have h4 := hH0 x hx
      have h5 : -(-(1 - 2 * S.mu x v / S.f x v) * (S.r x v * S.da x v) + S.Src x v) ≤
          -(3 / 4 * H x) := by
        have := mul_le_mul_of_nonneg_right h2 (h4.trans hlt).le
        linarith
      calc -((-S.nu x v / S.r x v) *
            (-(1 - 2 * S.mu x v / S.f x v) * (S.r x v * S.da x v) + S.Src x v))
          = (-S.nu x v / S.r x v) *
            -(-(1 - 2 * S.mu x v / S.f x v) * (S.r x v * S.da x v) + S.Src x v) := by ring
        _ ≤ (-S.nu x v / S.r x v) * -(3 / 4 * H x) := mul_le_mul_of_nonneg_left h5 h1
        _ = S.nu x v / S.r x v * (3 / 4 * H x) := by ring
        _ ≤ H' x := hH' x hx)
    u ⟨hau, le_rfl⟩
  rw [← Z_eq S (ha.trans hau) huv.le]
  exact key

/-! ### The bootstrap -/

/-- The bootstrap for `Z ≤ H`: it is enough to improve `Z ≤ 2 H` on the past to `Z ≤ H`, and to
know `Z ≤ H` on the first cone and near the centre. -/
lemma bootstrap_Z {us : ℝ} (hus : 1 ≤ us) {H : ℝ → ℝ → ℝ}
    (hHc : ContinuousOn (fun q : ℝ × ℝ => H q.1 q.2) {q | us ≤ q.1 ∧ q.1 ≤ q.2})
    (hHpos : ∀ u v, us ≤ u → u < v → 0 < H u v)
    (hloc : ∀ b Vs, ∃ ε, 0 < ε ∧ ∀ u v, us ≤ u → u ≤ b → u < v → v ≤ Vs → S.r u v ≤ ε →
      S.Z u v ≤ H u v)
    (h0 : ∀ v, us < v → S.Z us v ≤ H us v)
    (hstep : ∀ u v, us < u → u < v →
      (∀ x y, us ≤ x → x ≤ u → x < y → y ≤ v → S.Z x y ≤ 2 * H x y) → S.Z u v ≤ H u v)
    {u0 v0 : ℝ} (hu0 : us ≤ u0) (huv0 : u0 < v0) : S.Z u0 v0 ≤ H u0 v0 := by
  obtain ⟨ε, hε, hloc⟩ := hloc u0 v0
  rcases le_or_gt (S.r u0 v0) ε with hr0 | hr0
  · exact hloc u0 v0 hu0 le_rfl huv0 le_rfl hr0
  set K : Set (ℝ × ℝ) :=
    {q | us ≤ q.1 ∧ q.1 ≤ u0 ∧ q.1 ≤ q.2 ∧ q.2 ≤ v0 ∧ ε ≤ S.r q.1 q.2} with hK
  have hlt : ∀ u v, us ≤ u → u ≤ v → ε ≤ S.r u v → u < v := fun u v hu huv hr =>
    S.lt_of_r_pos huv (hus.trans hu) (hε.trans_le hr)
  have hF : ContinuousOn (fun q : ℝ × ℝ => S.Z q.1 q.2 / H q.1 q.2) K := by
    have hKQ : K ⊆ Q := fun q hq => ⟨hus.trans hq.1, hq.2.2.1⟩
    have hKH : K ⊆ {q : ℝ × ℝ | us ≤ q.1 ∧ q.1 ≤ q.2} := fun q hq => ⟨hq.1, hq.2.2.1⟩
    have h1 : ContinuousOn (fun q : ℝ × ℝ => S.Z q.1 q.2) K :=
      (S.cont_r.mono hKQ).mul (S.cont_da.mono hKQ).abs
    exact h1.div (hHc.mono hKH)
      (fun q hq => (hHpos q.1 q.2 hq.1 (hlt _ _ hq.1 hq.2.2.1 hq.2.2.2.2)).ne')
  have key := bootstrap_compact (K := K) (isCompact_K S hus u0 v0 ε) (a := us) (b := u0)
    (fun u v h => ⟨h.1, h.2.1⟩)
    (fun u v h x hx hxu => ⟨hx, hxu.trans h.2.1, hxu.trans h.2.2.1, h.2.2.2.1,
      h.2.2.2.2.trans (S.r_le_u (hus.trans hx) hxu h.2.2.1)⟩)
    (F := fun u v => S.Z u v / H u v) hF
    (by
      intro v hv
      have huv := hlt us v hv.1 hv.2.2.1 hv.2.2.2.2
      rw [div_le_one (hHpos us v le_rfl huv)]
      exact h0 v huv)
    (by
      intro u hu huu hyp v hv
      have huv := hlt u v hv.1 hv.2.2.1 hv.2.2.2.2
      rw [div_le_one (hHpos u v hu.le huv)]
      refine hstep u v hu huv (fun x y hx hxu hxy hyv => ?_)
      have hpos := hHpos x y hx hxy
      rcases le_or_gt (S.r x y) ε with hr | hr
      · have := hloc x y hx (hxu.trans huu) hxy (hyv.trans hv.2.2.2.1) hr
        linarith
      · have := hyp x y hxu ⟨hx, hxu.trans huu, hxy.le, hyv.trans hv.2.2.2.1, hr.le⟩
        rwa [div_le_iff₀ hpos] at this)
    u0 v0 ⟨hu0, le_rfl, huv0.le, le_rfl, hr0.le⟩
  rwa [div_le_one (hHpos u0 v0 hu0 huv0)] at key

/-- First use: `Z ≤ 1/50` on all later cones. -/
lemma Z_small {us : ℝ} (hus : 1 ≤ us) (hZ : ∀ v, us < v → S.Z us v ≤ 1 / 50) {u v : ℝ}
    (hu : us ≤ u) (huv : u < v) : S.Z u v ≤ 1 / 50 := by
  refine bootstrap_Z S hus (H := fun _ _ => 1 / 50) continuousOn_const
    (fun _ _ _ _ => by norm_num) ?_ hZ ?_ hu huv
  · intro b Vs
    obtain ⟨C, hC0, hC⟩ := da_bdd S hus b Vs
    refine ⟨1 / (50 * (C + 1)), by positivity, fun u v hu hub huv hvV hr => ?_⟩
    have h1 := hC u v hu hub huv.le hvV
    calc S.r u v * |S.da u v| ≤ 1 / (50 * (C + 1)) * C :=
          mul_le_mul hr h1 (abs_nonneg _) (by positivity)
      _ ≤ 1 / 50 := by
          rw [div_mul_eq_mul_div, div_le_div_iff₀ (by positivity) (by norm_num)]
          linarith
  · intro u v hu huv hyp
    have hth : ∀ x y, us ≤ x → x ≤ u → x < y → y ≤ v → |S.th x y| ≤ 1 / 25 := by
      intro x y hx hxu hxy hyv
      refine th_le_of_Z S (hus.trans hx) hxy (fun z hz hzy => ?_)
      have := hyp x z hx hxu hz (hzy.trans hyv)
      linarith
    have hmu : ∀ x y, us ≤ x → x ≤ u → x < y → y ≤ v → S.mu x y ≤ (1 / 25) ^ 2 := by
      intro x y hx hxu hxy hyv
      exact mu_le_of_th S (hus.trans hx) hxy (fun z hz hzy => hth x z hx hxu hz (hzy.trans hyv))
    refine ray S (H := fun _ => 1 / 50) (H' := fun _ => 0) hus hu.le huv continuousOn_const
      (fun x _ => hasDerivAt_const x _) (fun _ _ => by norm_num) ?_ ?_ ?_ (hZ v (hu.trans huv))
    · intro x hx
      have h1 := S.r_pos (hus.trans hx.1.le) (hx.2.trans huv)
      have h2 := S.nu_neg x v (hus.trans hx.1.le) (hx.2.trans huv).le
      exact mul_nonpos_of_nonpos_of_nonneg (div_nonpos_of_nonpos_of_nonneg h2.le h1.le)
        (by norm_num)
    · intro x hx
      have := hmu x v hx.1.le hx.2.le (hx.2.trans huv) le_rfl
      linarith
    · intro x hx
      have h1 := hth x v hx.1.le hx.2.le (hx.2.trans huv) le_rfl
      have h2 := hmu x v hx.1.le hx.2.le (hx.2.trans huv) le_rfl
      have h3 := src_le S (hus.trans hx.1.le) (hx.2.trans huv) h1 h1 h2 (by norm_num)
      linarith

/-! ### Comparison of `Z` with `bar` near the centre and on the first cone -/

lemma le_rpow_split {r ε : ℝ} (hr : 0 < r) (h : r ≤ ε) :
    r ≤ r ^ (3 / 4 : ℝ) * ε ^ (1 / 4 : ℝ) := by
  have h1 : r ^ (3 / 4 : ℝ) * r ^ (1 / 4 : ℝ) = r := by
    rw [← Real.rpow_add hr]
    norm_num
  calc r = r ^ (3 / 4 : ℝ) * r ^ (1 / 4 : ℝ) := h1.symm
    _ ≤ r ^ (3 / 4 : ℝ) * ε ^ (1 / 4 : ℝ) :=
        mul_le_mul_of_nonneg_left (Real.rpow_le_rpow hr.le h (by norm_num))
          (Real.rpow_nonneg hr.le _)

/-- Lower bound of `bar` in terms of an upper bound `W` of `r + L`. -/
lemma bar_ge {p us u v W : ℝ} (hp : 0 ≤ p) (hus : 1 ≤ us) (hu : us ≤ u) (huv : u < v)
    (hW : S.r u v + (1 + S.Dc us u) ≤ W) :
    S.r u v ^ (3 / 4 : ℝ) * W ^ (-(3 / 4 + p)) ≤ S.bar p us u v := by
  have h1 := S.r_nonneg (hus.trans hu) huv.le
  have h2 := base_ge S hus hu huv.le
  exact mul_le_mul_of_nonneg_left
    (Real.rpow_le_rpow_of_nonpos (by linarith) hW (by linarith)) (Real.rpow_nonneg h1 _)

/-- `Z ≤ C r ≤ C ρ^{1/4} W^{3/4+p} bar` where `|∂_r α| ≤ C`, `r ≤ ρ` and `r + L ≤ W`. -/
lemma Z_le_of_da {p us u v C ρ W : ℝ} (hp : 0 ≤ p) (hus : 1 ≤ us) (hu : us ≤ u) (huv : u < v)
    (hda : |S.da u v| ≤ C) (hr : S.r u v ≤ ρ) (hW0 : 0 < W)
    (hW : S.r u v + (1 + S.Dc us u) ≤ W) :
    S.Z u v ≤ C * ρ ^ (1 / 4 : ℝ) * W ^ (3 / 4 + p) * S.bar p us u v := by
  have hC : 0 ≤ C := (abs_nonneg _).trans hda
  have hr0 := S.r_pos (hus.trans hu) huv
  have hρ : 0 < ρ := hr0.trans_le hr
  have h1 := le_rpow_split hr0 hr
  have h2 := bar_ge S hp hus hu huv hW
  have h3 : W ^ (3 / 4 + p) * W ^ (-(3 / 4 + p)) = 1 := by
    rw [← Real.rpow_add hW0, add_neg_cancel, Real.rpow_zero]
  have h4 : 0 ≤ C * ρ ^ (1 / 4 : ℝ) * W ^ (3 / 4 + p) := by positivity
  calc S.Z u v = S.r u v * |S.da u v| := rfl
    _ ≤ (S.r u v ^ (3 / 4 : ℝ) * ρ ^ (1 / 4 : ℝ)) * C :=
        mul_le_mul h1 hda (abs_nonneg _) (by positivity)
    _ = C * ρ ^ (1 / 4 : ℝ) * (W ^ (3 / 4 + p) * W ^ (-(3 / 4 + p))) *
          S.r u v ^ (3 / 4 : ℝ) := by
        rw [h3]
        ring
    _ = C * ρ ^ (1 / 4 : ℝ) * W ^ (3 / 4 + p) *
          (S.r u v ^ (3 / 4 : ℝ) * W ^ (-(3 / 4 + p))) := by ring
    _ ≤ C * ρ ^ (1 / 4 : ℝ) * W ^ (3 / 4 + p) * S.bar p us u v :=
        mul_le_mul_of_nonneg_left h2 h4

/-- The choice of the constant on the first cone. -/
lemma exists_B0 {p us : ℝ} (hR : S.RInf) (hp : 0 ≤ p) (hus : 1 ≤ us)
    (hdec : ∃ R1, ∀ v, us < v → R1 ≤ S.r us v → S.Z us v ≤ S.r us v ^ (-p)) :
    ∃ B0, 0 < B0 ∧ ∀ v, us < v → S.Z us v ≤ B0 * S.bar p us us v := by
  obtain ⟨R1, hR1⟩ := hdec
  set R := max 1 R1 with hRdef
  have hR0 : 1 ≤ R := le_max_left _ _
  obtain ⟨C, hC0, hC⟩ := da_bdd S hus us (S.V us R)
  refine ⟨2 ^ (3 / 4 + p) + C * R ^ (1 / 4 : ℝ) * (R + 1) ^ (3 / 4 + p), by positivity, ?_⟩
  intro v hv
  have hb := bar_pos S hus le_rfl hv (p := p)
  have hr0 := S.r_pos hus hv
  have hP1 : 0 ≤ (2 : ℝ) ^ (3 / 4 + p) * S.bar p us us v := by positivity
  have hP2 : 0 ≤ C * R ^ (1 / 4 : ℝ) * (R + 1) ^ (3 / 4 + p) * S.bar p us us v := by positivity
  rw [add_mul]
  rcases le_or_gt R (S.r us v) with h | h
  · -- large `r`
    have h1 := hR1 v hv ((le_max_right _ _).trans h)
    have h2 := bar_ge S hp hus le_rfl hv (W := 2 * S.r us v)
      (by rw [Dc_self]; linarith [hR0.trans h])
    have h3 : S.r us v ^ (-p) = 2 ^ (3 / 4 + p) *
        (S.r us v ^ (3 / 4 : ℝ) * (2 * S.r us v) ^ (-(3 / 4 + p))) := by
      rw [Real.mul_rpow (by norm_num) hr0.le]
      have h4 : (2 : ℝ) ^ (3 / 4 + p) * 2 ^ (-(3 / 4 + p)) = 1 := by
        rw [← Real.rpow_add (by norm_num), add_neg_cancel, Real.rpow_zero]
      have h5 : S.r us v ^ (3 / 4 : ℝ) * S.r us v ^ (-(3 / 4 + p)) = S.r us v ^ (-p) := by
        rw [← Real.rpow_add hr0]
        congr 1
        ring
      calc S.r us v ^ (-p) = ((2 : ℝ) ^ (3 / 4 + p) * 2 ^ (-(3 / 4 + p))) *
            (S.r us v ^ (3 / 4 : ℝ) * S.r us v ^ (-(3 / 4 + p))) := by rw [h4, h5, one_mul]
        _ = _ := by ring
    have h6 : S.r us v ^ (-p) ≤ 2 ^ (3 / 4 + p) * S.bar p us us v := by
      rw [h3]
      exact mul_le_mul_of_nonneg_left h2 (by positivity)
    linarith
  · -- bounded `r`
    have hvV : v ≤ S.V us R := (S.le_V_iff hR hus hv.le (by linarith)).2 h.le
    have h1 := Z_le_of_da S hp hus le_rfl hv (hC us v le_rfl le_rfl hv.le hvV) h.le
      (by linarith : 0 < R + 1) (by rw [Dc_self]; linarith)
    linarith

/-! ### Second use of the bootstrap -/

/-- Near the centre, `Z ≤ B₀ bar` follows from the boundedness of `∂_r α`. -/
lemma local_bar {p us B0 : ℝ} (hp : 0 ≤ p) (hus : 1 ≤ us) (hB0 : 0 < B0) (b Vs : ℝ) :
    ∃ ε, 0 < ε ∧ ∀ u v, us ≤ u → u ≤ b → u < v → v ≤ Vs → S.r u v ≤ ε →
      S.Z u v ≤ B0 * S.bar p us u v := by
  obtain ⟨C, hC0, hC⟩ := da_bdd S hus b Vs
  obtain ⟨W, hW0, hW⟩ : ∃ W : ℝ, 0 < W ∧ 2 + S.Dc us b ≤ W :=
    ⟨max 1 (2 + S.Dc us b), lt_of_lt_of_le one_pos (le_max_left _ _), le_max_right _ _⟩
  have hWp : 0 < W ^ (3 / 4 + p) := Real.rpow_pos_of_pos hW0 _
  set η := B0 / ((C + 1) * W ^ (3 / 4 + p)) with hη
  have hη0 : 0 < η := by positivity
  refine ⟨min 1 (η ^ 4), by positivity, fun u v hu hub huv hvV hr => ?_⟩
  have hr1 : S.r u v ≤ 1 := hr.trans (min_le_left _ _)
  have hr2 : S.r u v ≤ η ^ 4 := hr.trans (min_le_right _ _)
  have hD := Dc_mono S hus hu hub
  have h1 := Z_le_of_da S hp hus hu huv (hC u v hu hub huv.le hvV) hr2 hW0 (by linarith)
  have h2 : (η ^ 4) ^ (1 / 4 : ℝ) = η := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hη0.le]
    norm_num
  rw [h2] at h1
  have h3 : C * η * W ^ (3 / 4 + p) ≤ B0 := by
    have h4 : C * η * W ^ (3 / 4 + p) = B0 * (C / (C + 1)) := by
      rw [hη]
      field_simp
    have h5 : C / (C + 1) ≤ 1 := by
      rw [div_le_one (by positivity)]
      linarith
    rw [h4]
    calc B0 * (C / (C + 1)) ≤ B0 * 1 := mul_le_mul_of_nonneg_left h5 hB0.le
      _ = B0 := mul_one _
  exact h1.trans (mul_le_mul_of_nonneg_right h3 (bar_pos S hus hu huv).le)

/-- Along an ingoing ray `B₀ bar` decreases at most at the rate `(3/4) (-ν/r)`. -/
lemma bar_u_ge {p us B0 u v : ℝ} (hp : 0 ≤ p) (hus : 1 ≤ us) (hB0 : 0 < B0) (hu : us ≤ u)
    (huv : u < v) :
    S.nu u v / S.r u v * (3 / 4 * (B0 * S.bar p us u v)) ≤
      B0 * (S.bar p us u v * (3 / 4 * (S.nu u v / S.r u v) -
        (3 / 4 + p) * ((S.nu u v - S.nu u u) / (S.r u v + (1 + S.Dc us u))))) := by
  have h1 := S.nu_anti_v (hus.trans hu) le_rfl huv.le
  have h2 := base_ge S hus hu huv.le
  have h3 := bar_pos S hus hu huv (p := p)
  have h4 : (S.nu u v - S.nu u u) / (S.r u v + (1 + S.Dc us u)) ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)
  have h5 : 3 / 4 * (S.nu u v / S.r u v) ≤ 3 / 4 * (S.nu u v / S.r u v) -
      (3 / 4 + p) * ((S.nu u v - S.nu u u) / (S.r u v + (1 + S.Dc us u))) := by
    have := mul_nonpos_of_nonneg_of_nonpos (by linarith : 0 ≤ 3 / 4 + p) h4
    linarith
  calc S.nu u v / S.r u v * (3 / 4 * (B0 * S.bar p us u v))
      = B0 * (S.bar p us u v * (3 / 4 * (S.nu u v / S.r u v))) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h5 h3.le) hB0.le

/-- Second use: `Z ≤ B₀ bar` on all later cones. -/
lemma Z_le_bar {p us B0 : ℝ} (hp : 0 ≤ p) (hp1 : p ≤ 7 / 8) (hus : 1 ≤ us) (hB0 : 0 < B0)
    (hZ : ∀ v, us < v → S.Z us v ≤ 1 / 50)
    (hB : ∀ v, us < v → S.Z us v ≤ B0 * S.bar p us us v) {u v : ℝ} (hu : us ≤ u) (huv : u < v) :
    S.Z u v ≤ B0 * S.bar p us u v := by
  refine bootstrap_Z S hus (H := fun x y => B0 * S.bar p us x y)
    (continuousOn_const.mul (cont_bar S hus))
    (fun x y hx hxy => mul_pos hB0 (bar_pos S hus hx hxy))
    (fun b Vs => local_bar S hp hus hB0 b Vs) hB ?_ hu huv
  intro u v hu huv hyp
  -- the small quantities, from the first bootstrap
  have hth1 : ∀ x y, us ≤ x → x < y → |S.th x y| ≤ 1 / 50 := fun x y hx hxy =>
    th_le_of_Z S (hus.trans hx) hxy (fun z hz _ => Z_small S hus hZ hx hz)
  have hmu : ∀ x y, us ≤ x → x < y → S.mu x y ≤ (1 / 50) ^ 2 := fun x y hx hxy =>
    mu_le_of_th S (hus.trans hx) hxy (fun z hz _ => hth1 x z hx hz)
  have hth : ∀ x, us ≤ x → x ≤ u → |S.th x v| ≤ 16 * (B0 * S.bar p us x v) := by
    intro x hx hxu
    have := th_le_of_bar S hp hp1 hus hx (hxu.trans_lt huv) (A := 2 * B0) (by linarith)
      (fun y hy hyv => by
        have := hyp x y hx hxu hy hyv
        linarith)
    linarith
  have hbc : ContinuousOn (fun x => B0 * S.bar p us x v) (Icc us u) :=
    continuousOn_const.mul ((cont_bar S hus (p := p)).comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
      (continuous_id.prodMk continuous_const).continuousOn
      (fun x hx => ⟨hx.1, hx.2.trans huv.le⟩))
  refine ray S (H := fun x => B0 * S.bar p us x v)
    (H' := fun x => B0 * (S.bar p us x v * (3 / 4 * (S.nu x v / S.r x v) -
      (3 / 4 + p) * ((S.nu x v - S.nu x x) / (S.r x v + (1 + S.Dc us x))))))
    hus hu.le huv hbc
    (fun x hx => (bar_u S hus hx.1 (hx.2.trans huv)).const_mul B0)
    (fun x hx => mul_pos hB0 (bar_pos S hus hx.1.le (hx.2.trans huv)))
    (fun x hx => bar_u_ge S hp hus hB0 hx.1.le (hx.2.trans huv)) ?_ ?_ (hB v (hu.trans huv))
  · intro x hx
    have := hmu x v hx.1.le (hx.2.trans huv)
    linarith
  · intro x hx
    have hxv := hx.2.trans huv
    have h1 := src_le S (hus.trans hx.1.le) hxv (hth x hx.1.le hx.2.le) (hth1 x v hx.1.le hxv)
      (hmu x v hx.1.le hxv) (by norm_num)
    have h2 := mul_pos hB0 (bar_pos S hus hx.1.le hxv (p := p))
    linarith

end Barrier

theorem small_cone (S : Sol) {p us : ℝ} (hR : S.RInf) (hp : 1 / 2 < p) (hp1 : p ≤ 7 / 8)
    (hus : 1 ≤ us) (hZ : ∀ v, us < v → S.Z us v ≤ 1 / 50)
    (hdec : ∃ R1, ∀ v, us < v → R1 ≤ S.r us v → S.Z us v ≤ S.r us v ^ (-p)) :
    ∃ B, S.Small p us B := by
  have hp0 : 0 ≤ p := by linarith
  obtain ⟨B0, hB0, hB⟩ := Barrier.exists_B0 S hR hp0 hus hdec
  have hZs : ∀ u v, us ≤ u → u < v → S.Z u v ≤ 1 / 50 := fun u v hu huv =>
    Barrier.Z_small S hus hZ hu huv
  have hZb : ∀ u v, us ≤ u → u < v → S.Z u v ≤ B0 * S.bar p us u v := fun u v hu huv =>
    Barrier.Z_le_bar S hp0 hp1 hus hB0 hZ hB hu huv
  refine ⟨8 * B0, hus, hp, hp1, by linarith, ?_, hZs, ?_, ?_⟩
  · intro u v hu huv
    have h1 := Barrier.mu_le_of_th S (hus.trans hu) huv (fun y hy _ =>
      Barrier.th_le_of_Z S (hus.trans hu) hy (fun z hz _ => hZs u z hu hz))
    rw [S.f_eq]
    linarith
  · intro u v hu huv
    have h1 := hZb u v hu huv
    have h2 := mul_pos hB0 (Barrier.bar_pos S hus hu huv (p := p))
    linarith
  · intro u v hu huv
    exact Barrier.th_le_of_bar S hp0 hp1 hus hu huv hB0.le (fun y hy _ => hZb u y hu hy)

end ScalarCollapse
