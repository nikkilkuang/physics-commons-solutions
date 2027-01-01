import ScalarCollapse.DomBasic
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv

/-!
# Lemma 7 on a domain: one cone with small `Z` gives a solution on all of `Q`

If `D ≠ Q`, there is a first point `(up, V)` outside `D` on some ray `v = V`, with `up > us`. A
barrier argument gives `Z ≤ 1/50` and then `Z ≤ B r^{3/4}` on the part `u ≥ us`, `v ≤ V` of `D`,
where `B` depends only on the data on the cone `C_{us}`. With these bounds the equation for
`∂_r α` along the ingoing rays shows that `∂_r α` is bounded near `(up, V)`, and `Maximal` gives a
contradiction. Both uses of the barrier are instances of `Z ≤ c r^s`, with `s = 0` and `s = 3/4`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace DomSmall

variable (S : DSol)

/-! ### The first point of a ray outside the domain -/

/-- If `(us,V)` is in the domain and `(V,V)` is not, then the ray `v = V` has a first point
`(up,V)` outside the domain. -/
lemma exists_first {us V : ℝ} (hus : 1 ≤ us) (h1 : (us, V) ∈ S.D) (h2 : (V, V) ∉ S.D) :
    ∃ up, us < up ∧ up ≤ V ∧ (up, V) ∉ S.D ∧ ∀ u, 1 ≤ u → u < up → (u, V) ∈ S.D := by
  set A : Set ℝ := {u | (u, V) ∈ S.D} with hA
  have hAne : A.Nonempty := ⟨us, h1⟩
  have hAb : BddAbove A := ⟨V, fun u hu => S.le_of_mem hu⟩
  set up := sSup A with hup
  have h3 : us ≤ up := le_csSup hAb h1
  have h4 : up ≤ V := csSup_le hAne (fun u hu => S.le_of_mem hu)
  have h5 : ∀ u, 1 ≤ u → u < up → (u, V) ∈ S.D := by
    intro u hu huu
    obtain ⟨x, hx, hux⟩ := exists_lt_of_lt_csSup hAne huu
    exact S.mem_u hx hu hux.le
  have h6 : (up, V) ∉ S.D := by
    intro h
    have hlt : up < V := lt_of_le_of_ne h4 (fun he => h2 (by rw [he] at h; exact h))
    have h7 : Tendsto (fun x : ℝ => ((x, V) : ℝ × ℝ)) (𝓝[>] up) (𝓝[Q] (up, V)) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · exact ((continuous_id.prodMk continuous_const).tendsto up).mono_left nhdsWithin_le_nhds
      · filter_upwards [Ioo_mem_nhdsGT hlt] with x hx
        exact ⟨(hus.trans h3).trans hx.1.le, hx.2.le⟩
    have h8 := h7.eventually (S.D_open _ h)
    obtain ⟨x, hx1, hx2⟩ := (h8.and self_mem_nhdsWithin).exists
    exact absurd (le_csSup hAb hx1) (not_le.2 hx2)
  exact ⟨up, lt_of_le_of_ne h3 (fun he => h6 (he ▸ h1)), h4, h6, h5⟩

/-! ### Estimates along one cone -/

section cone

variable {c s u v : ℝ}

/-- `c r^s` grows along the cones. -/
lemma pow_mono_v {y : ℝ} (h : (u, v) ∈ S.D) (hc : 0 ≤ c) (hs : 0 ≤ s) (hy : u ≤ y) (hyv : y ≤ v) :
    c * S.r u y ^ s ≤ c * S.r u v ^ s :=
  mul_le_mul_of_nonneg_left
    (Real.rpow_le_rpow (S.r_nonneg (S.mem_v h hy hyv)) (S.r_le_v h hy hyv) hs) hc

/-- If `Z ≤ c r^s` between the centre and `v`, then `|θ| ≤ c r^s` at `v`. -/
lemma th_le_pow (h : (u, v) ∈ S.D) (huv : u < v) (hc : 0 ≤ c) (hs : 0 ≤ s)
    (hZ : ∀ y, u < y → y ≤ v → S.Z u y ≤ c * S.r u y ^ s) : |S.th u v| ≤ c * S.r u v ^ s :=
  S.th_le_of_Z h huv (fun y hy hyv => (hZ y hy hyv).trans (pow_mono_v S h hc hs hy.le hyv))

/-- If `Z ≤ c r^s` between the centre and `v`, then `μ ≤ (c r^s)²` at `v`. -/
lemma mu_le_pow (h : (u, v) ∈ S.D) (huv : u < v) (hc : 0 ≤ c) (hs : 0 ≤ s)
    (hZ : ∀ y, u < y → y ≤ v → S.Z u y ≤ c * S.r u y ^ s) :
    S.mu u v ≤ (c * S.r u v ^ s) ^ 2 :=
  S.mu_le_of_th h huv (fun _ hy hyv =>
    (th_le_pow S (S.mem_v h hy.le hyv) hy hc hs (fun z hz hzy => hZ z hz (hzy.trans hyv))).trans
      (pow_mono_v S h hc hs hy.le hyv))

/-- Pointwise bound of the source of the equation for `r ∂_r α`. -/
lemma src_le {T d : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) (hT : |S.th u v| ≤ T)
    (hd : |S.th u v| ≤ d) (hmu : S.mu u v ≤ d ^ 2) (hd1 : d ≤ 1 / 2) :
    |S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / S.f u v| ≤ 4 * d ^ 2 * T := by
  have hf := S.f_pos' h huv
  have hd0 : 0 ≤ d := (abs_nonneg _).trans hd
  have hT0 : 0 ≤ T := (abs_nonneg _).trans hT
  have hmu0 := S.mu_nonneg h
  have h1 : S.th u v ^ 2 ≤ d ^ 2 := by
    have := pow_le_pow_left₀ (abs_nonneg _) hd 2
    rwa [sq_abs] at this
  have h2 : |S.th u v ^ 2 - 3 * S.mu u v| ≤ 3 * d ^ 2 := by
    rw [abs_le]
    constructor
    · linarith [sq_nonneg (S.th u v)]
    · linarith [sq_nonneg d]
  have h3 : d ^ 2 ≤ 1 / 4 := by nlinarith
  have h4 : 3 / 4 ≤ S.f u v := by
    rw [S.f_eq]
    linarith
  rw [abs_div, abs_mul, abs_of_pos hf, div_le_iff₀ hf]
  calc |S.th u v| * |S.th u v ^ 2 - 3 * S.mu u v| ≤ T * (3 * d ^ 2) :=
        mul_le_mul hT h2 (abs_nonneg _) hT0
    _ = 4 * d ^ 2 * T * (3 / 4) := by ring
    _ ≤ 4 * d ^ 2 * T * S.f u v := mul_le_mul_of_nonneg_left h4 (by positivity)

end cone

/-! ### One ingoing ray -/

/-- Transport of `Z ≤ c r^s`, `0 ≤ s ≤ 3/4`, along one ingoing ray. -/
lemma ray {a u v c s : ℝ} (ha : 1 ≤ a) (hau : a ≤ u) (h : (u, v) ∈ S.D) (huv : u < v)
    (hc : 0 < c) (hs : 0 ≤ s) (hs1 : s ≤ 3 / 4)
    (hmu : ∀ x ∈ Ioo a u, S.mu x v ≤ 1 / 625)
    (hsrc : ∀ x ∈ Ioo a u, |S.th x v * (S.th x v ^ 2 - 3 * S.mu x v) / S.f x v| ≤
      1 / 10 * (c * S.r x v ^ s))
    (h0 : S.Z a v ≤ c * S.r a v ^ s) : S.Z u v ≤ c * S.r u v ^ s := by
  have hD : ∀ x ∈ Icc a u, (x, v) ∈ S.D := fun x hx => S.mem_u h (ha.trans hx.1) hx.2
  have hsub : Icc a u ⊆ Icc 1 u := Icc_subset_Icc_left ha
  have hrc : ContinuousOn (fun x => S.r x v) (Icc a u) := (DSol.contOn_u S.cont_r h).mono hsub
  have hac : ContinuousOn (fun x => S.da x v) (Icc a u) := (DSol.contOn_u S.cont_da h).mono hsub
  have hrpos : ∀ x ∈ Ioo a u, 0 < S.r x v := fun x hx =>
    S.r_pos (hD x ⟨hx.1.le, hx.2.le⟩) (hx.2.trans huv)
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
  have hfac : ∀ x ∈ Ioo a u, 0 ≤ -S.nu x v / S.r x v := fun x hx =>
    div_nonneg (by linarith [S.nu_neg x v (hD x ⟨hx.1.le, hx.2.le⟩)]) (hrpos x hx).le
  have hG0 : ∀ x ∈ Ioo a u, 0 < c * S.r x v ^ s := fun x hx =>
    mul_pos hc (Real.rpow_pos_of_pos (hrpos x hx) _)
  -- the barrier decreases at most at the rate `(3/4) (-ν/r)`
  have hG' : ∀ x ∈ Ioo a u, -S.nu x v / S.r x v * -(3 / 4 * (c * S.r x v ^ s)) ≤
      c * (S.nu x v * s * S.r x v ^ (s - 1)) := by
    intro x hx
    have h1 := (hrpos x hx).ne'
    rw [Real.rpow_sub_one h1]
    have h2 := mul_nonneg (mul_nonneg (hfac x hx) (hG0 x hx).le) (by linarith : 0 ≤ 3 / 4 - s)
    have h3 : c * (S.nu x v * s * (S.r x v ^ s / S.r x v)) -
        -S.nu x v / S.r x v * -(3 / 4 * (c * S.r x v ^ s)) =
        -S.nu x v / S.r x v * (c * S.r x v ^ s) * (3 / 4 - s) := by
      field_simp
      ring
    linarith
  have key := abs_barrier (F := fun x => S.r x v * S.da x v) (G := fun x => c * S.r x v ^ s)
    (F' := fun x => (-S.nu x v / S.r x v) *
        (-(1 - 2 * S.mu x v / S.f x v) * (S.r x v * S.da x v) +
          S.th x v * (S.th x v ^ 2 - 3 * S.mu x v) / S.f x v))
    (G' := fun x => c * (S.nu x v * s * S.r x v ^ (s - 1))) (a := a) (b := u) (hrc.mul hac)
    (continuousOn_const.mul (hrc.rpow_const (fun _ _ => Or.inr hs)))
    (fun x hx => S.rda_u (hD x ⟨hx.1.le, hx.2.le⟩) (ha.trans_lt hx.1) (hx.2.trans huv))
    (fun x hx => ((S.r_u x v (hD x ⟨hx.1.le, hx.2.le⟩) (ha.trans_lt hx.1)
      (hx.2.trans huv)).rpow_const (Or.inl (hrpos x hx).ne')).const_mul c)
    (by
      rw [S.Z_eq (hD a ⟨le_rfl, hau⟩)]
      exact h0)
    (by
      intro x hx hlt
      refine le_trans ?_ (hG' x hx)
      refine mul_le_mul_of_nonneg_left ?_ (hfac x hx)
      have h3 := (abs_le.1 (hsrc x hx)).2
      have h4 := hG0 x hx
      have := mul_le_mul_of_nonneg_right (hco x hx) (h4.trans hlt).le
      linarith)
    (by
      intro x hx hlt
      refine le_trans ?_ (hG' x hx)
      rw [← mul_neg]
      refine mul_le_mul_of_nonneg_left ?_ (hfac x hx)
      have h3 := (abs_le.1 (hsrc x hx)).1
      have h4 := hG0 x hx
      have := mul_le_mul_of_nonneg_right (hco x hx) (h4.trans hlt).le
      linarith)
    u ⟨hau, le_rfl⟩
  rw [← S.Z_eq h]
  exact key

/-! ### The bootstrap -/

/-- The sets `{a ≤ u ≤ b, u ≤ v ≤ V, r ≥ ε}` are compact. -/
lemma isCompact_K {a b V : ℝ} (ha : 1 ≤ a) (h : (b, V) ∈ S.D) (ε : ℝ) :
    IsCompact {q : ℝ × ℝ | a ≤ q.1 ∧ q.1 ≤ b ∧ q.1 ≤ q.2 ∧ q.2 ≤ V ∧ ε ≤ S.r q.1 q.2} := by
  have h1 := DSol.isCompact_tri a b V
  have h2 : ContinuousOn (fun q : ℝ × ℝ => S.r q.1 q.2)
      {q : ℝ × ℝ | a ≤ q.1 ∧ q.1 ≤ b ∧ q.1 ≤ q.2 ∧ q.2 ≤ V} :=
    S.cont_r.mono (fun q hq => S.tri_sub h ⟨ha.trans hq.1, hq.2⟩)
  have h3 := h2.preimage_isClosed_of_isClosed h1.isClosed (isClosed_Ici (a := ε))
  have h4 := h1.of_isClosed_subset h3 inter_subset_left
  convert h4 using 1
  ext q
  simp only [mem_ofPred_eq, mem_inter_iff, mem_preimage, mem_Ici]
  tauto

/-- Near the centre a bound `C` of `∂_r α` gives `Z ≤ c r^s`. -/
lemma exists_eps {C c s : ℝ} (hC : 0 ≤ C) (hc : 0 < c) (hs1 : s ≤ 3 / 4) :
    ∃ ε, 0 < ε ∧ ∀ r, 0 < r → r ≤ ε → r * C ≤ c * r ^ s := by
  have hη : 0 < c / (C + 1) := by positivity
  refine ⟨min 1 ((c / (C + 1)) ^ 4), by positivity, fun r hr hrε => ?_⟩
  have h1 : r ≤ 1 := hrε.trans (min_le_left _ _)
  have h2 : r ≤ (c / (C + 1)) ^ 4 := hrε.trans (min_le_right _ _)
  have h3 : r ^ (1 - s) ≤ c / (C + 1) := by
    calc r ^ (1 - s) ≤ r ^ (1 / 4 : ℝ) := Real.rpow_le_rpow_of_exponent_ge hr h1 (by linarith)
      _ ≤ ((c / (C + 1)) ^ 4) ^ (1 / 4 : ℝ) := Real.rpow_le_rpow hr.le h2 (by norm_num)
      _ = c / (C + 1) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul hη.le]
        norm_num
  have h4 : r ^ s * r ^ (1 - s) = r := by
    rw [← Real.rpow_add hr]
    norm_num
  have h5 : c / (C + 1) * C ≤ c := by
    rw [div_mul_eq_mul_div, div_le_iff₀ (by linarith)]
    linarith
  have h6 : 0 ≤ r ^ s := Real.rpow_nonneg hr.le _
  calc r * C = r ^ s * (r ^ (1 - s) * C) := by rw [← mul_assoc, h4]
    _ ≤ r ^ s * (c / (C + 1) * C) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right h3 hC) h6
    _ ≤ r ^ s * c := mul_le_mul_of_nonneg_left h5 h6
    _ = c * r ^ s := mul_comm _ _

/-- The bootstrap for `Z ≤ c r^s` on the part `u ≥ us` of the past of `(u0,v0)`: it is enough to
improve `Z ≤ 2 c r^s` on the past to `Z ≤ c r^s`, and to know `Z ≤ c r^s` on the first cone. -/
lemma bootstrap_Z {us c s u0 v0 : ℝ} (hus : 1 ≤ us) (hu0 : us ≤ u0) (h : (u0, v0) ∈ S.D)
    (huv0 : u0 < v0) (hc : 0 < c) (hs : 0 ≤ s) (hs1 : s ≤ 3 / 4)
    (h0 : ∀ v, us < v → v ≤ v0 → S.Z us v ≤ c * S.r us v ^ s)
    (hstep : ∀ u v, us < u → u ≤ u0 → u < v → v ≤ v0 →
      (∀ x y, us ≤ x → x ≤ u → x < y → y ≤ v → S.Z x y ≤ 2 * (c * S.r x y ^ s)) →
      S.Z u v ≤ c * S.r u v ^ s) : S.Z u0 v0 ≤ c * S.r u0 v0 ^ s := by
  obtain ⟨C, hC0, hC⟩ := DSol.bdd_past S.cont_da h
  obtain ⟨ε, hε, hloc'⟩ := exists_eps hC0 hc hs1
  have hD : ∀ u v, us ≤ u → u ≤ u0 → u ≤ v → v ≤ v0 → (u, v) ∈ S.D := fun u v h1 h2 h3 h4 =>
    S.D_past u0 v0 u v h (hus.trans h1) h2 h3 h4
  have hpos : ∀ u v, (u, v) ∈ S.D → u < v → 0 < c * S.r u v ^ s := fun u v h1 h2 =>
    mul_pos hc (Real.rpow_pos_of_pos (S.r_pos h1 h2) _)
  have hloc : ∀ u v, us ≤ u → u ≤ u0 → u < v → v ≤ v0 → S.r u v ≤ ε →
      S.Z u v ≤ c * S.r u v ^ s := by
    intro u v h1 h2 h3 h4 h5
    have hr := S.r_pos (hD u v h1 h2 h3.le h4) h3
    exact (mul_le_mul_of_nonneg_left (hC u v (hus.trans h1) h2 h3.le h4) hr.le).trans
      (hloc' _ hr h5)
  rcases le_or_gt (S.r u0 v0) ε with hr0 | hr0
  · exact hloc u0 v0 hu0 le_rfl huv0 le_rfl hr0
  set K : Set (ℝ × ℝ) :=
    {q | us ≤ q.1 ∧ q.1 ≤ u0 ∧ q.1 ≤ q.2 ∧ q.2 ≤ v0 ∧ ε ≤ S.r q.1 q.2} with hK
  have hKD : K ⊆ S.D := fun q hq => hD q.1 q.2 hq.1 hq.2.1 hq.2.2.1 hq.2.2.2.1
  have hlt : ∀ u v, (u, v) ∈ K → u < v := fun u v hq =>
    S.lt_of_r_pos (hKD hq) (hε.trans_le hq.2.2.2.2)
  have hF : ContinuousOn (fun q : ℝ × ℝ => S.Z q.1 q.2 / (c * S.r q.1 q.2 ^ s)) K :=
    (S.cont_Z.mono hKD).div
      (continuousOn_const.mul ((S.cont_r.mono hKD).rpow_const (fun _ _ => Or.inr hs)))
      (fun q hq => (hpos q.1 q.2 (hKD hq) (hlt q.1 q.2 hq)).ne')
  have key := bootstrap_compact (K := K) (isCompact_K S hus h ε) (a := us) (b := u0)
    (fun u v hq => ⟨hq.1, hq.2.1⟩)
    (fun u v hq x hx hxu => ⟨hx, hxu.trans hq.2.1, hxu.trans hq.2.2.1, hq.2.2.2.1,
      hq.2.2.2.2.trans (S.r_le_u (hKD hq) (hus.trans hx) hxu)⟩)
    (F := fun u v => S.Z u v / (c * S.r u v ^ s)) hF
    (by
      intro v hv
      rw [div_le_one (hpos us v (hKD hv) (hlt us v hv))]
      exact h0 v (hlt us v hv) hv.2.2.2.1)
    (by
      intro u hu huu hyp v hv
      rw [div_le_one (hpos u v (hKD hv) (hlt u v hv))]
      refine hstep u v hu huu (hlt u v hv) hv.2.2.2.1 (fun x y hx hxu hxy hyv => ?_)
      have hyv0 : y ≤ v0 := hyv.trans hv.2.2.2.1
      have hp := hpos x y (hD x y hx (hxu.trans huu) hxy.le hyv0) hxy
      rcases le_or_gt (S.r x y) ε with hr | hr
      · have := hloc x y hx (hxu.trans huu) hxy hyv0 hr
        linarith
      · have := hyp x y hxu ⟨hx, hxu.trans huu, hxy.le, hyv0, hr.le⟩
        rwa [div_le_iff₀ hp] at this)
    u0 v0 ⟨hu0, le_rfl, huv0.le, le_rfl, hr0.le⟩
  rwa [div_le_one (hpos u0 v0 h huv0)] at key

/-- First use: `Z ≤ 1/50`. -/
lemma Z_small {us u0 v0 : ℝ} (hus : 1 ≤ us) (hu0 : us ≤ u0) (h : (u0, v0) ∈ S.D) (huv0 : u0 < v0)
    (hZ : ∀ v, us < v → v ≤ v0 → S.Z us v ≤ 1 / 50) : S.Z u0 v0 ≤ 1 / 50 := by
  have hZ' : ∀ v, us < v → v ≤ v0 → S.Z us v ≤ 1 / 50 * S.r us v ^ (0 : ℝ) := by
    intro v h1 h2
    rw [Real.rpow_zero, mul_one]
    exact hZ v h1 h2
  have key := bootstrap_Z S (c := 1 / 50) (s := 0) hus hu0 h huv0 (by norm_num) le_rfl
    (by norm_num) hZ' ?_
  · rwa [Real.rpow_zero, mul_one] at key
  intro u v hu huu huv hv hyp
  have hD : ∀ x y, us ≤ x → x ≤ u → x ≤ y → y ≤ v → (x, y) ∈ S.D := fun x y h1 h2 h3 h4 =>
    S.D_past u0 v0 x y h (hus.trans h1) (h2.trans huu) h3 (h4.trans hv)
  have hth : ∀ x y, us ≤ x → x ≤ u → x < y → y ≤ v → |S.th x y| ≤ 1 / 25 := by
    intro x y hx hxu hxy hyv
    refine S.th_le_of_Z (hD x y hx hxu hxy.le hyv) hxy (fun z hz hzy => ?_)
    have := hyp x z hx hxu hz (hzy.trans hyv)
    rw [Real.rpow_zero] at this
    linarith
  have hmu : ∀ x, us ≤ x → x ≤ u → S.mu x v ≤ (1 / 25) ^ 2 := by
    intro x hx hxu
    exact S.mu_le_of_th (hD x v hx hxu (hxu.trans huv.le) le_rfl) (hxu.trans_lt huv)
      (fun z hz hzy => hth x z hx hxu hz hzy)
  refine ray S hus hu.le (hD u v hu.le le_rfl huv.le le_rfl) huv (by norm_num) le_rfl
    (by norm_num) (fun x hx => ?_) (fun x hx => ?_) (hZ' v (hu.trans huv) hv)
  · have := hmu x hx.1.le hx.2.le
    linarith
  · have hxv := hx.2.trans huv
    have h1 := hth x v hx.1.le hx.2.le hxv le_rfl
    have h2 := src_le S (hD x v hx.1.le hx.2.le hxv.le le_rfl) hxv h1 h1 (hmu x hx.1.le hx.2.le)
      (by norm_num)
    rw [Real.rpow_zero]
    linarith

/-- Second use: `Z ≤ B r^{3/4}`. -/
lemma Z_le_pow {us u0 v0 B : ℝ} (hus : 1 ≤ us) (hu0 : us ≤ u0) (h : (u0, v0) ∈ S.D)
    (huv0 : u0 < v0) (hB : 0 < B) (hZ : ∀ v, us < v → v ≤ v0 → S.Z us v ≤ 1 / 50)
    (hZB : ∀ v, us < v → v ≤ v0 → S.Z us v ≤ B * S.r us v ^ (3 / 4 : ℝ)) :
    S.Z u0 v0 ≤ B * S.r u0 v0 ^ (3 / 4 : ℝ) := by
  refine bootstrap_Z S hus hu0 h huv0 hB (by norm_num) le_rfl hZB ?_
  intro u v hu huu huv hv hyp
  have hD : ∀ x y, us ≤ x → x ≤ u → x ≤ y → y ≤ v → (x, y) ∈ S.D := fun x y h1 h2 h3 h4 =>
    S.D_past u0 v0 x y h (hus.trans h1) (h2.trans huu) h3 (h4.trans hv)
  -- the small quantities, from the first bootstrap
  have hth1 : ∀ x y, us ≤ x → x ≤ u → x < y → y ≤ v → |S.th x y| ≤ 1 / 50 := by
    intro x y hx hxu hxy hyv
    refine S.th_le_of_Z (hD x y hx hxu hxy.le hyv) hxy (fun z hz hzy => ?_)
    exact Z_small S hus hx (hD x z hx hxu hz.le (hzy.trans hyv)) hz
      (fun w h1 h2 => hZ w h1 (h2.trans (hzy.trans (hyv.trans hv))))
  have hmu : ∀ x, us ≤ x → x ≤ u → S.mu x v ≤ (1 / 50) ^ 2 := by
    intro x hx hxu
    exact S.mu_le_of_th (hD x v hx hxu (hxu.trans huv.le) le_rfl) (hxu.trans_lt huv)
      (fun z hz hzy => hth1 x z hx hxu hz hzy)
  refine ray S hus hu.le (hD u v hu.le le_rfl huv.le le_rfl) huv hB (by norm_num) le_rfl
    (fun x hx => ?_) (fun x hx => ?_) (hZB v (hu.trans huv) hv)
  · have := hmu x hx.1.le hx.2.le
    linarith
  · have hxv := hx.2.trans huv
    have hxD := hD x v hx.1.le hx.2.le hxv.le le_rfl
    have h1 : |S.th x v| ≤ 2 * B * S.r x v ^ (3 / 4 : ℝ) :=
      th_le_pow S hxD hxv (by linarith) (by norm_num) (fun y hy hyv => by
        have := hyp x y hx.1.le hx.2.le hy hyv
        linarith)
    have h2 := src_le S hxD hxv h1 (hth1 x v hx.1.le hx.2.le hxv le_rfl) (hmu x hx.1.le hx.2.le)
      (by norm_num)
    have h3 : 0 < B * S.r x v ^ (3 / 4 : ℝ) :=
      mul_pos hB (Real.rpow_pos_of_pos (S.r_pos hxD hxv) _)
    linarith

/-! ### The bound of `∂_r α` -/

/-- `r = w⁴` and `r^{3/4} = w³` for `w = r^{1/4}`. -/
lemma quarter {r : ℝ} (hr : 0 ≤ r) :
    (r ^ (1 / 4 : ℝ)) ^ 4 = r ∧ (r ^ (1 / 4 : ℝ)) ^ 3 = r ^ (3 / 4 : ℝ) := by
  constructor
  · rw [← Real.rpow_natCast, ← Real.rpow_mul hr]
    norm_num
  · rw [← Real.rpow_natCast, ← Real.rpow_mul hr]
    norm_num

/-- The right-hand side of the equation `∂_u (∂_r α) = -ν (…)`. -/
def rate (u v : ℝ) : ℝ :=
  2 * qOf (S.r u v) (S.m u v) * S.da u v +
    S.th u v * (S.th u v ^ 2 - 3 * (2 * S.m u v / S.r u v)) /
      (fOf (S.r u v) (S.m u v) * S.r u v ^ 2)

/-- The rate of `∂_r α` along an ingoing ray, if `|θ| ≤ B r^{3/4}` and `μ ≤ (B r^{3/4})²`. -/
lemma rate_le {B W u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) (hB : 0 ≤ B)
    (hW : S.r u v ^ (1 / 4 : ℝ) ≤ W) (hth : |S.th u v| ≤ B * S.r u v ^ (3 / 4 : ℝ))
    (hmu : S.mu u v ≤ (B * S.r u v ^ (3 / 4 : ℝ)) ^ 2) (hf : 1 / 2 ≤ S.f u v) :
    |rate S u v| ≤ 4 * B ^ 2 * W ^ 2 * |S.da u v| + 6 * B ^ 3 * W := by
  have hr := S.r_pos h huv
  obtain ⟨e4, e3⟩ := quarter hr.le
  set w := S.r u v ^ (1 / 4 : ℝ) with hw
  have hw0 : 0 < w := Real.rpow_pos_of_pos hr _
  have hW0 : 0 ≤ W := hw0.le.trans hW
  rw [← e3] at hth hmu
  have hf0 : 0 < S.f u v := by linarith
  have hmu0 := S.mu_nonneg h
  have hfr : 1 / 2 * w ^ 4 ≤ S.f u v * S.r u v := by
    rw [e4]
    exact mul_le_mul_of_nonneg_right hf hr.le
  have hfr2 : 1 / 2 * (w ^ 4) ^ 2 ≤ S.f u v * S.r u v ^ 2 := by
    rw [e4]
    exact mul_le_mul_of_nonneg_right hf (sq_nonneg _)
  have h1 : S.q u v ≤ 2 * B ^ 2 * W ^ 2 := by
    rw [S.q_eq, div_le_iff₀ (mul_pos hf0 hr)]
    calc S.mu u v ≤ (B * w ^ 3) ^ 2 := hmu
      _ = 2 * B ^ 2 * w ^ 2 * (1 / 2 * w ^ 4) := by ring
      _ ≤ 2 * B ^ 2 * W ^ 2 * (S.f u v * S.r u v) := by gcongr
  have h2 : |S.th u v ^ 2 - 3 * S.mu u v| ≤ 3 * (B * w ^ 3) ^ 2 := by
    have h3 : S.th u v ^ 2 ≤ (B * w ^ 3) ^ 2 := by
      have := pow_le_pow_left₀ (abs_nonneg _) hth 2
      rwa [sq_abs] at this
    rw [abs_le]
    constructor
    · linarith [sq_nonneg (S.th u v)]
    · linarith [sq_nonneg (B * w ^ 3)]
  have h3 : |S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2)| ≤
      6 * B ^ 3 * W := by
    have h4 : 0 < S.f u v * S.r u v ^ 2 := mul_pos hf0 (pow_pos hr 2)
    rw [abs_div, abs_mul, abs_of_pos h4, div_le_iff₀ h4]
    calc |S.th u v| * |S.th u v ^ 2 - 3 * S.mu u v| ≤ B * w ^ 3 * (3 * (B * w ^ 3) ^ 2) :=
          mul_le_mul hth h2 (abs_nonneg _) (by positivity)
      _ = 6 * B ^ 3 * w * (1 / 2 * (w ^ 4) ^ 2) := by ring
      _ ≤ 6 * B ^ 3 * W * (S.f u v * S.r u v ^ 2) := by gcongr
  change |2 * S.q u v * S.da u v +
    S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2)| ≤ _
  refine (abs_add_le _ _).trans (add_le_add ?_ h3)
  rw [abs_mul, abs_mul, abs_two, abs_of_nonneg (S.q_nonneg h huv)]
  have := mul_le_mul_of_nonneg_right h1 (abs_nonneg (S.da u v))
  linarith

/-- Gronwall's inequality for `∂_r α` along an ingoing ray (which may end at the centre). -/
lemma gronwall_ray {us u v A A' A0 : ℝ} (hus : 1 ≤ us) (huu : us ≤ u) (h : (u, v) ∈ S.D)
    (hA : 0 ≤ A) (hA' : 0 ≤ A') (hA0 : |S.da us v| ≤ A0)
    (hrate : ∀ x ∈ Ioo us u, |rate S x v| ≤ A * |S.da x v| + A') :
    |S.da u v| ≤ (A0 + 1 + A') * Real.exp ((A + 1) * (S.r us v - S.r u v)) := by
  have hA00 : 0 ≤ A0 := (abs_nonneg _).trans hA0
  have hD : ∀ x ∈ Icc us u, (x, v) ∈ S.D := fun x hx => S.mem_u h (hus.trans hx.1) hx.2
  have hsub : Icc us u ⊆ Icc 1 u := Icc_subset_Icc_left hus
  have hrc : ContinuousOn (fun x => S.r x v) (Icc us u) := (DSol.contOn_u S.cont_r h).mono hsub
  have hlt : ∀ x ∈ Ioo us u, x < v := fun x hx => hx.2.trans_le (S.le_of_mem h)
  have hG1 : ∀ x ∈ Icc us u,
      A0 + 1 + A' ≤ (A0 + 1 + A') * Real.exp ((A + 1) * (S.r us v - S.r x v)) := by
    intro x hx
    have h1 := S.r_le_u (hD x hx) hus hx.1
    have h2 : 1 ≤ Real.exp ((A + 1) * (S.r us v - S.r x v)) :=
      Real.one_le_exp (mul_nonneg (by linarith) (by linarith))
    have := mul_le_mul_of_nonneg_left h2 (by linarith : 0 ≤ A0 + 1 + A')
    linarith
  refine abs_barrier_strict (F := fun x => S.da x v)
    (G := fun x => (A0 + 1 + A') * Real.exp ((A + 1) * (S.r us v - S.r x v)))
    (F' := fun x => -S.nu x v * rate S x v)
    (G' := fun x => (A0 + 1 + A') *
      (Real.exp ((A + 1) * (S.r us v - S.r x v)) * ((A + 1) * -S.nu x v)))
    ((DSol.contOn_u S.cont_da h).mono hsub)
    (continuousOn_const.mul (Real.continuous_exp.comp_continuousOn
      (continuousOn_const.mul (continuousOn_const.sub hrc))))
    (fun x hx => S.da_u x v (hD x ⟨hx.1.le, hx.2.le⟩) (hus.trans_lt hx.1) (hlt x hx))
    (fun x hx => ((((S.r_u x v (hD x ⟨hx.1.le, hx.2.le⟩) (hus.trans_lt hx.1)
      (hlt x hx)).const_sub _).const_mul _).exp).const_mul _)
    (fun x hx => by linarith [hG1 x hx])
    (by linarith [hG1 us ⟨le_rfl, huu⟩])
    ?_ u ⟨huu, le_rfl⟩
  intro x hx he
  have hnu : 0 < -S.nu x v := by linarith [S.nu_neg x v (hD x ⟨hx.1.le, hx.2.le⟩)]
  have h1 := hrate x hx
  have h2 := hG1 x ⟨hx.1.le, hx.2.le⟩
  rw [he] at h1
  rw [abs_mul, abs_of_pos hnu]
  calc -S.nu x v * |rate S x v| ≤ -S.nu x v *
        (A * ((A0 + 1 + A') * Real.exp ((A + 1) * (S.r us v - S.r x v))) + A') :=
        mul_le_mul_of_nonneg_left h1 hnu.le
    _ < -S.nu x v *
        ((A + 1) * ((A0 + 1 + A') * Real.exp ((A + 1) * (S.r us v - S.r x v)))) :=
        mul_lt_mul_of_pos_left (by linarith) hnu
    _ = _ := by ring

/-- `∂_r α` is bounded on the part `{u ≥ us, v ≤ V}` of the domain, as far as the ray `v = V` is
in the domain. The bound depends only on the data on the cone `C_{us}`. -/
lemma da_bdd {us V : ℝ} (hus : 1 ≤ us) (h : (us, V) ∈ S.D)
    (hZ : ∀ v, us < v → v ≤ V → S.Z us v ≤ 1 / 50) :
    ∃ C, ∀ u v, us ≤ u → (u, V) ∈ S.D → u ≤ v → v ≤ V → |S.da u v| ≤ C := by
  obtain ⟨A0, hA00, hA0⟩ := DSol.bdd_past S.cont_da h
  set W := S.r us V ^ (1 / 4 : ℝ) with hW
  have hW0 : 0 ≤ W := Real.rpow_nonneg (S.r_nonneg h) _
  set B := A0 * W + 1 with hB
  have hB0 : 0 < B := by positivity
  have hrV : ∀ u v, us ≤ u → (u, V) ∈ S.D → u ≤ v → v ≤ V → S.r u v ≤ S.r us V :=
    fun u v hu huV huv hvV => (S.r_le_v huV huv hvV).trans (S.r_le_u huV hus hu)
  have hrW : ∀ u v, us ≤ u → (u, V) ∈ S.D → u ≤ v → v ≤ V → S.r u v ^ (1 / 4 : ℝ) ≤ W :=
    fun u v hu huV huv hvV => Real.rpow_le_rpow (S.r_nonneg (S.mem_v huV huv hvV))
      (hrV u v hu huV huv hvV) (by norm_num)
  -- the barrier on the first cone
  have hZB : ∀ v, us < v → v ≤ V → S.Z us v ≤ B * S.r us v ^ (3 / 4 : ℝ) := by
    intro v hv hvV
    have hr := S.r_nonneg (S.mem_v h hv.le hvV)
    obtain ⟨e4, e3⟩ := quarter hr
    have h1 := hA0 us v hus le_rfl hv.le hvV
    have h2 := hrW us v le_rfl h hv.le hvV
    have h3 : 0 ≤ S.r us v ^ (3 / 4 : ℝ) := Real.rpow_nonneg hr _
    calc S.Z us v = S.r us v ^ (3 / 4 : ℝ) * S.r us v ^ (1 / 4 : ℝ) * |S.da us v| := by
          rw [← e3, ← pow_succ, e4]
          rfl
      _ ≤ S.r us v ^ (3 / 4 : ℝ) * W * A0 := by gcongr
      _ ≤ B * S.r us v ^ (3 / 4 : ℝ) := by
          rw [hB]
          linarith
  refine ⟨(A0 + 1 + 6 * B ^ 3 * W) * Real.exp ((4 * B ^ 2 * W ^ 2 + 1) * S.r us V), ?_⟩
  intro u v hu huV huv hvV
  have hD := S.mem_v huV huv hvV
  have key := gronwall_ray S hus hu hD (A := 4 * B ^ 2 * W ^ 2) (A' := 6 * B ^ 3 * W) (A0 := A0)
    (by positivity) (by positivity) (hA0 us v hus le_rfl (hu.trans huv) hvV) ?_
  · refine key.trans ?_
    have h1 : S.r us v - S.r u v ≤ S.r us V := by
      linarith [S.r_nonneg hD, hrV us v le_rfl h (hu.trans huv) hvV]
    gcongr
  intro x hx
  have hxv : x < v := hx.2.trans_le huv
  have hxV : (x, V) ∈ S.D := S.mem_u huV (hus.trans hx.1.le) hx.2.le
  have hxD : (x, v) ∈ S.D := S.mem_v hxV hxv.le hvV
  have hz1 : ∀ y, x < y → y ≤ v → S.Z x y ≤ 1 / 50 := fun y hy hyv =>
    Z_small S hus hx.1.le (S.mem_v hxD hy.le hyv) hy
      (fun z h1 h2 => hZ z h1 ((h2.trans hyv).trans hvV))
  have hz : ∀ y, x < y → y ≤ v → S.Z x y ≤ B * S.r x y ^ (3 / 4 : ℝ) := fun y hy hyv =>
    Z_le_pow S hus hx.1.le (S.mem_v hxD hy.le hyv) hy hB0
      (fun z h1 h2 => hZ z h1 ((h2.trans hyv).trans hvV))
      (fun z h1 h2 => hZB z h1 ((h2.trans hyv).trans hvV))
  have hmu1 : S.mu x v ≤ (1 / 50) ^ 2 := S.mu_le_of_th hxD hxv (fun y hy hyv =>
    S.th_le_of_Z (S.mem_v hxD hy.le hyv) hy (fun z hz hzy => hz1 z hz (hzy.trans hyv)))
  refine rate_le S hxD hxv hB0.le (hrW x v hx.1.le hxV hxv.le hvV)
    (th_le_pow S hxD hxv hB0.le (by norm_num) hz) (mu_le_pow S hxD hxv hB0.le (by norm_num) hz) ?_
  rw [S.f_eq]
  linarith

end DomSmall

/-- The existence part of Lemma 7. -/
theorem DSol.eq_Q_of_small (S : DSol) (hmax : S.Maximal) {us : ℝ} (hus : 1 ≤ us)
    (hc : S.ConesTo us) (hZ : ∀ v, us < v → S.Z us v ≤ 1 / 50) : S.D = Q := by
  refine Subset.antisymm S.D_sub (fun p hp => ?_)
  obtain ⟨u0, V⟩ := p
  obtain ⟨hu0, huV⟩ : 1 ≤ u0 ∧ u0 ≤ V := hp
  by_contra hn
  have hV : 1 ≤ V := hu0.trans huV
  have hVV : (V, V) ∉ S.D := fun h => hn (S.mem_u h hu0 huV)
  have husV : us < V := by
    by_contra hle
    push Not at hle
    exact hVV (hc V V hV hle le_rfl)
  have hs : (us, V) ∈ S.D := hc us V hus le_rfl husV.le
  obtain ⟨up, h1, h2, h3, h4⟩ := DomSmall.exists_first S hus hs hVV
  obtain ⟨A0, _, hA0⟩ := DSol.bdd_past S.cont_da hs
  obtain ⟨C, hC⟩ := DomSmall.da_bdd S hus hs (fun v hv _ => hZ v hv)
  refine h3 (hmax up V (hus.trans_lt h1) h2
    (fun u v a1 a2 a3 a4 => S.mem_v (h4 u a1 a2) a3 a4.le)
    ⟨max A0 C, fun u v a1 a2 a3 a4 => ?_⟩)
  rcases le_total u us with h | h
  · exact (hA0 u v a1 h a3 a4.le).trans (le_max_left _ _)
  · exact (hC u v h (h4 u a1 a2) a3 a4.le).trans (le_max_right _ _)

end ScalarCollapse
