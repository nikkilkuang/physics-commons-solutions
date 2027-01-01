import ScalarCollapse.LocDefs

/-!
# Integrals that depend on parameters, on the region `QQ U V`

General lemmas about functions on `QQ U V` that are continuous off the centre `{u = v}` and of
order `(v-u)^k` there: integrals along the cones and along the ingoing rays, their continuity and
their derivatives, and derivatives along the centre.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

variable {F G Fu Gv A B : ℝ → ℝ → ℝ} {U V : ℝ} {j k : ℕ}

lemma isCompact_QQ (U V : ℝ) : IsCompact (QQ U V) := by
  have hK : IsCompact (Icc (1 : ℝ) U ×ˢ Icc (1 : ℝ) V) := isCompact_Icc.prod isCompact_Icc
  refine hK.of_isClosed_subset ?_ ?_
  · have h1 : IsClosed {p : ℝ × ℝ | 1 ≤ p.1} := isClosed_le continuous_const continuous_fst
    have h2 : IsClosed {p : ℝ × ℝ | p.1 ≤ U} := isClosed_le continuous_fst continuous_const
    have h3 : IsClosed {p : ℝ × ℝ | p.1 ≤ p.2} := isClosed_le continuous_fst continuous_snd
    have h4 : IsClosed {p : ℝ × ℝ | p.2 ≤ V} := isClosed_le continuous_snd continuous_const
    exact h1.inter (h2.inter (h3.inter h4))
  · rintro ⟨u, v⟩ ⟨h1, h2, h3, h4⟩
    exact ⟨⟨h1, h2⟩, ⟨h1.trans h3, h4⟩⟩

/-! ### Calculus for `CQ`, `CO`, `OO` -/

lemma CQ.co (h : CQ F U V) : CO F U V :=
  ContinuousOn.mono h inter_subset_left

/-- A continuous function on the compact set `QQ U V` is bounded. -/
lemma CQ.oo (h : CQ F U V) : OO 0 F U V := by
  obtain ⟨C, hC⟩ := (isCompact_QQ U V).exists_bound_of_continuousOn h
  refine ⟨C, fun u v h1 h2 h3 h4 => ?_⟩
  have h5 : ‖F u v‖ ≤ C := hC (u, v) ⟨h1, h2, h3.le, h4⟩
  rw [pow_zero, mul_one]
  exact h5

lemma CQ.congr (h : CQ F U V) (he : ∀ u v, (u, v) ∈ QQ U V → G u v = F u v) : CQ G U V :=
  ContinuousOn.congr h (fun p hp => he p.1 p.2 hp)

lemma CO.congr (h : CO F U V)
    (he : ∀ u v, 1 ≤ u → u ≤ U → u < v → v ≤ V → G u v = F u v) : CO G U V :=
  ContinuousOn.congr h (fun p hp => he p.1 p.2 hp.1.1 hp.1.2.1 hp.2 hp.1.2.2.2)

lemma OO.congr (h : OO k F U V)
    (he : ∀ u v, 1 ≤ u → u ≤ U → u < v → v ≤ V → G u v = F u v) : OO k G U V := by
  obtain ⟨C, hC⟩ := h
  refine ⟨C, fun u v h1 h2 h3 h4 => ?_⟩
  rw [he u v h1 h2 h3 h4]
  exact hC u v h1 h2 h3 h4

/-- The values on the centre, as a function on `QQ U V`. -/
lemma CQ.diag (h : CQ F U V) (hUV : U ≤ V) : CQ (fun u _ => F u u) U V := by
  have h2 : ContinuousOn (fun p : ℝ × ℝ => ((p.1, p.1) : ℝ × ℝ)) (QQ U V) :=
    (continuous_fst.prodMk continuous_fst).continuousOn
  have h3 : MapsTo (fun p : ℝ × ℝ => ((p.1, p.1) : ℝ × ℝ)) (QQ U V) (QQ U V) :=
    fun p hp => ⟨hp.1, hp.2.1, le_rfl, hp.2.1.trans hUV⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) h h2 h3

lemma OO.mono (h : OO j F U V) (hjk : k ≤ j) : OO k F U V := by
  obtain ⟨C, hC⟩ := h
  refine ⟨|C| * |V - 1| ^ (j - k), fun u v h1 h2 h3 h4 => ?_⟩
  have h5 : 0 ≤ v - u := by linarith
  have h6 : (v - u) ^ (j - k) ≤ |V - 1| ^ (j - k) :=
    pow_le_pow_left₀ h5 (le_trans (by linarith) (le_abs_self _)) _
  calc |F u v| ≤ C * (v - u) ^ j := hC u v h1 h2 h3 h4
    _ ≤ |C| * (v - u) ^ j := mul_le_mul_of_nonneg_right (le_abs_self _) (pow_nonneg h5 _)
    _ = |C| * ((v - u) ^ (j - k) * (v - u) ^ k) := by rw [← pow_add, Nat.sub_add_cancel hjk]
    _ ≤ |C| * (|V - 1| ^ (j - k) * (v - u) ^ k) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right h6 (pow_nonneg h5 _)) (abs_nonneg _)
    _ = |C| * |V - 1| ^ (j - k) * (v - u) ^ k := by ring

lemma OO.neg (h : OO k F U V) : OO k (fun u v => -F u v) U V := by
  obtain ⟨C, hC⟩ := h
  refine ⟨C, fun u v h1 h2 h3 h4 => ?_⟩
  rw [abs_neg]
  exact hC u v h1 h2 h3 h4

lemma OO.add (h : OO k F U V) (h' : OO k G U V) : OO k (fun u v => F u v + G u v) U V := by
  obtain ⟨C, hC⟩ := h
  obtain ⟨C', hC'⟩ := h'
  refine ⟨C + C', fun u v h1 h2 h3 h4 => ?_⟩
  have e1 := hC u v h1 h2 h3 h4
  have e2 := hC' u v h1 h2 h3 h4
  have e3 := abs_add_le (F u v) (G u v)
  rw [add_mul]
  linarith

lemma OO.sub (h : OO k F U V) (h' : OO k G U V) : OO k (fun u v => F u v - G u v) U V :=
  (h.add h'.neg).congr (fun _ _ _ _ _ _ => sub_eq_add_neg _ _)

lemma OO.const_mul (c : ℝ) (h : OO k F U V) : OO k (fun u v => c * F u v) U V := by
  obtain ⟨C, hC⟩ := h
  refine ⟨|c| * C, fun u v h1 h2 h3 h4 => ?_⟩
  rw [abs_mul, mul_assoc]
  exact mul_le_mul_of_nonneg_left (hC u v h1 h2 h3 h4) (abs_nonneg _)

lemma OO.mul (h : OO j F U V) (h' : OO k G U V) : OO (j + k) (fun u v => F u v * G u v) U V := by
  obtain ⟨C, hC⟩ := h
  obtain ⟨C', hC'⟩ := h'
  refine ⟨C * C', fun u v h1 h2 h3 h4 => ?_⟩
  have e1 := hC u v h1 h2 h3 h4
  have e2 := hC' u v h1 h2 h3 h4
  calc |F u v * G u v| = |F u v| * |G u v| := abs_mul _ _
    _ ≤ (C * (v - u) ^ j) * (C' * (v - u) ^ k) :=
      mul_le_mul e1 e2 (abs_nonneg _) ((abs_nonneg _).trans e1)
    _ = C * C' * (v - u) ^ (j + k) := by rw [pow_add]; ring

lemma OO.pow (h : OO k F U V) (n : ℕ) : OO (k * n) (fun u v => F u v ^ n) U V := by
  obtain ⟨C, hC⟩ := h
  refine ⟨C ^ n, fun u v h1 h2 h3 h4 => ?_⟩
  rw [abs_pow, pow_mul, ← mul_pow]
  exact pow_le_pow_left₀ (abs_nonneg _) (hC u v h1 h2 h3 h4) n

/-- An integral along the cones is of one order better. -/
lemma OO.int (h : OO k F U V) : OO (k + 1) (fun u v => ∫ y in u..v, F u y) U V := by
  obtain ⟨C, hC⟩ := h
  refine ⟨|C|, fun u v h1 h2 h3 h4 => ?_⟩
  have h5 : 0 ≤ v - u := by linarith
  have e : ∀ y ∈ uIoc u v, ‖F u y‖ ≤ |C| * (v - u) ^ k := by
    intro y hy
    rw [uIoc_of_le h3.le] at hy
    have h6 := hC u y h1 h2 hy.1 (hy.2.trans h4)
    have h7 : 0 ≤ y - u := by linarith [hy.1]
    have h8 : (y - u) ^ k ≤ (v - u) ^ k := pow_le_pow_left₀ h7 (by linarith [hy.2]) k
    calc ‖F u y‖ ≤ C * (y - u) ^ k := h6
      _ ≤ |C| * (y - u) ^ k := mul_le_mul_of_nonneg_right (le_abs_self _) (pow_nonneg h7 _)
      _ ≤ |C| * (v - u) ^ k := mul_le_mul_of_nonneg_left h8 (abs_nonneg _)
  have h9 := intervalIntegral.norm_integral_le_of_norm_le_const e
  rw [Real.norm_eq_abs, abs_of_nonneg h5] at h9
  calc |∫ y in u..v, F u y| ≤ |C| * (v - u) ^ k * (v - u) := h9
    _ = |C| * (v - u) ^ (k + 1) := by rw [pow_succ]; ring

/-- A function that is continuous off the centre, `O(v-u)`, and zero on the centre is continuous. -/
lemma glue (hF : CO F U V) (h1 : OO 1 F U V) (h0 : ∀ u, 1 ≤ u → u ≤ U → F u u = 0) :
    CQ F U V := by
  obtain ⟨C, hC⟩ := h1
  have hb : ∀ p ∈ QQ U V, |F p.1 p.2| ≤ |C| * (p.2 - p.1) := by
    rintro ⟨u, v⟩ ⟨h1, h2, h3, h4⟩
    show |F u v| ≤ |C| * (v - u)
    have h3' : u ≤ v := h3
    rcases h3'.eq_or_lt with h' | h'
    · rw [← h', h0 u h1 h2, sub_self, mul_zero, abs_zero]
    · have h5 := hC u v h1 h2 h' h4
      rw [pow_one] at h5
      exact h5.trans (mul_le_mul_of_nonneg_right (le_abs_self _) (by linarith))
  rintro ⟨u, v⟩ h
  have h3 : u ≤ v := h.2.2.1
  rcases h3.eq_or_lt with h' | h'
  · subst h'
    show Tendsto (fun p : ℝ × ℝ => F p.1 p.2) (𝓝[QQ U V] (u, u)) (𝓝 (F u u))
    rw [h0 u h.1 h.2.1]
    refine squeeze_zero_norm' (a := fun p : ℝ × ℝ => |C| * (p.2 - p.1)) ?_ ?_
    · filter_upwards [self_mem_nhdsWithin] with p hp
      exact hb p hp
    · have h5 : Tendsto (fun p : ℝ × ℝ => |C| * (p.2 - p.1)) (𝓝 (u, u)) (𝓝 (|C| * (u - u))) :=
        (continuous_const.mul (continuous_snd.sub continuous_fst)).tendsto (u, u)
      rw [sub_self, mul_zero] at h5
      exact h5.mono_left nhdsWithin_le_nhds
  · have h5 : ContinuousWithinAt (fun p : ℝ × ℝ => F p.1 p.2) (QQ U V ∩ {p | p.1 < p.2}) (u, v) :=
      hF _ ⟨h, h'⟩
    refine h5.mono_of_mem_nhdsWithin ?_
    have ho : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (ho.mem_nhds h')] with p hp hp'
    exact ⟨hp, hp'⟩

/-- From the regions `QQ u v` to a domain. -/
lemma contOn_of_CQ {D : Set (ℝ × ℝ)} (hD : D ⊆ Q) (hopen : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D)
    (h : ∀ u v, (u, v) ∈ D → CQ F u v) : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) D := by
  rintro ⟨u, v⟩ hp
  have hQ := hD hp
  have h1 : 1 ≤ u := hQ.1
  have h2 : u ≤ v := hQ.2
  -- the points `(u + ε, v + ε)` tend to `(u, v)` in `Q`
  have ht : Tendsto (fun ε : ℝ => ((u + ε, v + ε) : ℝ × ℝ)) (𝓝[>] 0) (𝓝[Q] (u, v)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
    · have h3 : Tendsto (fun ε : ℝ => ((u + ε, v + ε) : ℝ × ℝ)) (𝓝 0) (𝓝 (u + 0, v + 0)) :=
        ((continuous_const.add continuous_id).prodMk
          (continuous_const.add continuous_id)).tendsto 0
      rw [add_zero, add_zero] at h3
      exact h3.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with ε hε
      have hε' : (0 : ℝ) < ε := hε
      refine ⟨?_, ?_⟩
      · show 1 ≤ u + ε
        linarith
      · show u + ε ≤ v + ε
        linarith
  obtain ⟨ε, hε, hε'⟩ := ((ht.eventually (hopen _ hp)).and self_mem_nhdsWithin).exists
  have hε0 : (0 : ℝ) < ε := hε'
  have hm : ((u, v) : ℝ × ℝ) ∈ QQ (u + ε) (v + ε) := by
    refine ⟨h1, ?_, h2, ?_⟩
    · show u ≤ u + ε
      linarith
    · show v ≤ v + ε
      linarith
  have h3 : ContinuousWithinAt (fun p : ℝ × ℝ => F p.1 p.2) (QQ (u + ε) (v + ε)) (u, v) :=
    h _ _ hε (u, v) hm
  refine h3.mono_of_mem_nhdsWithin ?_
  have ho1 : IsOpen {p : ℝ × ℝ | p.1 < u + ε} := isOpen_lt continuous_fst continuous_const
  have ho2 : IsOpen {p : ℝ × ℝ | p.2 < v + ε} := isOpen_lt continuous_snd continuous_const
  have hm1 : ((u, v) : ℝ × ℝ) ∈ {p : ℝ × ℝ | p.1 < u + ε} := by
    show u < u + ε
    linarith
  have hm2 : ((u, v) : ℝ × ℝ) ∈ {p : ℝ × ℝ | p.2 < v + ε} := by
    show v < v + ε
    linarith
  filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (ho1.mem_nhds hm1),
    mem_nhdsWithin_of_mem_nhds (ho2.mem_nhds hm2)] with p hp hp1 hp2
  have hpQ := hD hp
  exact ⟨hpQ.1, le_of_lt hp1, hpQ.2, le_of_lt hp2⟩

/-! ### Integrals along the cones and along the ingoing rays -/

/-- Restriction to a cone, off the centre. -/
private lemma slice_v (hF : CO F U V) {u : ℝ} (hu : 1 ≤ u) (huU : u ≤ U) :
    ContinuousOn (fun y => F u y) (Ioc u V) := by
  have h2 : ContinuousOn (fun y : ℝ => ((u, y) : ℝ × ℝ)) (Ioc u V) :=
    (continuous_const.prodMk continuous_id).continuousOn
  have h3 : MapsTo (fun y : ℝ => ((u, y) : ℝ × ℝ)) (Ioc u V) (QQ U V ∩ {p | p.1 < p.2}) :=
    fun y hy => ⟨⟨hu, huU, hy.1.le, hy.2⟩, hy.1⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) hF h2 h3

/-- Restriction to an ingoing ray, off the centre. -/
private lemma slice_u (hG : CO G U V) {v : ℝ} (hv : v ≤ V) :
    ContinuousOn (fun s => G s v) {s | 1 ≤ s ∧ s ≤ U ∧ s < v} := by
  have h2 : ContinuousOn (fun s : ℝ => ((s, v) : ℝ × ℝ)) {s | 1 ≤ s ∧ s ≤ U ∧ s < v} :=
    (continuous_id.prodMk continuous_const).continuousOn
  have h3 : MapsTo (fun s : ℝ => ((s, v) : ℝ × ℝ)) {s | 1 ≤ s ∧ s ≤ U ∧ s < v}
      (QQ U V ∩ {p | p.1 < p.2}) :=
    fun s hs => ⟨⟨hs.1, hs.2.1, hs.2.2.le, hv⟩, hs.2.2⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => G p.1 p.2) hG h2 h3

/-- Restriction to a cone, with the centre. -/
private lemma sliceQ_v (hF : CQ F U V) {u : ℝ} (hu : 1 ≤ u) (huU : u ≤ U) :
    ContinuousOn (fun y => F u y) (Icc u V) := by
  have h2 : ContinuousOn (fun y : ℝ => ((u, y) : ℝ × ℝ)) (Icc u V) :=
    (continuous_const.prodMk continuous_id).continuousOn
  have h3 : MapsTo (fun y : ℝ => ((u, y) : ℝ × ℝ)) (Icc u V) (QQ U V) :=
    fun y hy => ⟨hu, huU, hy.1, hy.2⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) hF h2 h3

/-- Restriction to an ingoing ray, with the centre. -/
private lemma sliceQ_u (hG : CQ G U V) {v : ℝ} (hv : v ≤ V) :
    ContinuousOn (fun s => G s v) {s | 1 ≤ s ∧ s ≤ U ∧ s ≤ v} := by
  have h2 : ContinuousOn (fun s : ℝ => ((s, v) : ℝ × ℝ)) {s | 1 ≤ s ∧ s ≤ U ∧ s ≤ v} :=
    (continuous_id.prodMk continuous_const).continuousOn
  have h3 : MapsTo (fun s : ℝ => ((s, v) : ℝ × ℝ)) {s | 1 ≤ s ∧ s ≤ U ∧ s ≤ v} (QQ U V) :=
    fun s hs => ⟨hs.1, hs.2.1, hs.2.2, hv⟩
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => G p.1 p.2) hG h2 h3

lemma intervalIntegrable_v (hF : CO F U V) (hb : OO 0 F U V) {u v : ℝ} (hu : 1 ≤ u) (huU : u ≤ U)
    (huv : u ≤ v) (hv : v ≤ V) : IntervalIntegrable (fun y => F u y) volume u v := by
  obtain ⟨C, hC⟩ := hb
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le huv]
  refine IntegrableOn.of_bound measure_Ioc_lt_top
    (((slice_v hF hu huU).mono (Ioc_subset_Ioc_right hv)).aestronglyMeasurable
      measurableSet_Ioc) C ?_
  filter_upwards [ae_restrict_mem measurableSet_Ioc] with y hy
  have h1 := hC u y hu huU hy.1 (hy.2.trans hv)
  rw [pow_zero, mul_one] at h1
  exact h1

lemma intervalIntegrable_u (hG : CO G U V) (hb : OO 0 G U V) {u v : ℝ} (hu : 1 ≤ u) (huU : u ≤ U)
    (huv : u ≤ v) (hv : v ≤ V) : IntervalIntegrable (fun s => G s v) volume 1 u := by
  obtain ⟨C, hC⟩ := hb
  rw [intervalIntegrable_iff_integrableOn_Ioo_of_le hu]
  have h1 : ContinuousOn (fun s => G s v) (Ioo 1 u) :=
    (slice_u hG hv).mono (fun s hs => ⟨hs.1.le, hs.2.le.trans huU, hs.2.trans_le huv⟩)
  refine IntegrableOn.of_bound measure_Ioo_lt_top (h1.aestronglyMeasurable measurableSet_Ioo) C ?_
  filter_upwards [ae_restrict_mem measurableSet_Ioo] with s hs
  have h2 := hC s v hs.1.le (hs.2.le.trans huU) (hs.2.trans_le huv) hv
  rw [pow_zero, mul_one] at h2
  exact h2

/-- Continuity of an integral with respect to parameters in the integrand and in the limits. -/
private lemma cont_int_aux {S : Set (ℝ × ℝ)} {p₀ : ℝ × ℝ} (hp₀ : p₀ ∈ S) {a b : ℝ × ℝ → ℝ}
    {H : ℝ × ℝ → ℝ → ℝ} {m M C : ℝ}
    (ha : ContinuousWithinAt a S p₀) (hb : ContinuousWithinAt b S p₀)
    (hab : ∀ p ∈ S, m ≤ a p ∧ a p ≤ b p ∧ b p ≤ M)
    (hint : ∀ p ∈ S, IntervalIntegrable (H p) volume (a p) (b p))
    (hbd : ∀ p ∈ S, ∀ y ∈ Ioo (a p) (b p), |H p y| ≤ C)
    (hcont : ∀ y ∈ Ioo (a p₀) (b p₀), ContinuousWithinAt (fun p => H p y) S p₀) :
    ContinuousWithinAt (fun p => ∫ y in (a p)..(b p), H p y) S p₀ := by
  -- the integral as an integral over the real line
  have e : ∀ p ∈ S, ∫ y in (a p)..(b p), H p y = ∫ y, indicator (Ioo (a p) (b p)) (H p) y := by
    intro p hp
    rw [intervalIntegral.integral_of_le (hab p hp).2.1, integral_Ioc_eq_integral_Ioo,
      integral_indicator measurableSet_Ioo]
  refine ContinuousWithinAt.congr (f := fun p => ∫ y, indicator (Ioo (a p) (b p)) (H p) y)
    ?_ e (e p₀ hp₀)
  refine continuousWithinAt_of_dominated (bound := indicator (Icc m M) (fun _ => |C|)) ?_ ?_ ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with p hp
    rw [aestronglyMeasurable_indicator_iff measurableSet_Ioo]
    have h1 := (hint p hp).1.aestronglyMeasurable
    exact h1.mono_measure (Measure.restrict_mono Ioo_subset_Ioc_self le_rfl)
  · filter_upwards [self_mem_nhdsWithin] with p hp
    refine Eventually.of_forall (fun y => ?_)
    by_cases hy : y ∈ Ioo (a p) (b p)
    · have hy' : y ∈ Icc m M := ⟨(hab p hp).1.trans hy.1.le, hy.2.le.trans (hab p hp).2.2⟩
      rw [indicator_of_mem hy, indicator_of_mem hy']
      exact (hbd p hp y hy).trans (le_abs_self C)
    · rw [indicator_of_notMem hy, norm_zero]
      exact indicator_nonneg (fun _ _ => abs_nonneg C) y
  · rw [integrable_indicator_iff measurableSet_Icc]
    exact integrableOn_const
  · filter_upwards [Measure.ae_ne volume (a p₀), Measure.ae_ne volume (b p₀)] with y hya hyb
    rcases lt_or_gt_of_ne hya with h1 | h1
    · -- `y < a p₀`
      have h2 : ∀ᶠ p in 𝓝[S] p₀, y < a p := ha.eventually (lt_mem_nhds h1)
      have h3 : y ∉ Ioo (a p₀) (b p₀) := fun h => absurd h.1 (not_lt.2 h1.le)
      have h4 : (fun p => indicator (Ioo (a p) (b p)) (H p) y) =ᶠ[𝓝[S] p₀] fun _ => 0 := by
        filter_upwards [h2] with p hp
        exact indicator_of_notMem
          (fun h : y ∈ Ioo (a p) (b p) => absurd h.1 (not_lt.2 hp.le)) _
      exact continuousWithinAt_const.congr_of_eventuallyEq h4 (indicator_of_notMem h3 _)
    · rcases lt_or_gt_of_ne hyb with h2 | h2
      · -- `a p₀ < y < b p₀`
        have h3 : ∀ᶠ p in 𝓝[S] p₀, a p < y := ha.eventually (gt_mem_nhds h1)
        have h4 : ∀ᶠ p in 𝓝[S] p₀, y < b p := hb.eventually (lt_mem_nhds h2)
        have h5 : (fun p => indicator (Ioo (a p) (b p)) (H p) y) =ᶠ[𝓝[S] p₀] fun p => H p y := by
          filter_upwards [h3, h4] with p hp1 hp2
          exact indicator_of_mem (show y ∈ Ioo (a p) (b p) from ⟨hp1, hp2⟩) _
        exact (hcont y ⟨h1, h2⟩).congr_of_eventuallyEq h5
          (indicator_of_mem (show y ∈ Ioo (a p₀) (b p₀) from ⟨h1, h2⟩) _)
      · -- `b p₀ < y`
        have h3 : ∀ᶠ p in 𝓝[S] p₀, b p < y := hb.eventually (gt_mem_nhds h2)
        have h4 : y ∉ Ioo (a p₀) (b p₀) := fun h => absurd h.2 (not_lt.2 h2.le)
        have h5 : (fun p => indicator (Ioo (a p) (b p)) (H p) y) =ᶠ[𝓝[S] p₀] fun _ => 0 := by
          filter_upwards [h3] with p hp
          exact indicator_of_notMem
            (fun h : y ∈ Ioo (a p) (b p) => absurd h.2 (not_lt.2 hp.le)) _
        exact continuousWithinAt_const.congr_of_eventuallyEq h5 (indicator_of_notMem h4 _)

/-- (P1) -/
theorem cont_int_v (hF : CO F U V) (hb : OO 0 F U V) :
    CQ (fun u v => ∫ y in u..v, F u y) U V := by
  obtain ⟨C, hC⟩ := hb
  have hb : OO 0 F U V := ⟨C, hC⟩
  intro p₀ hp₀
  refine cont_int_aux (a := fun p => p.1) (b := fun p => p.2) (H := fun p y => F p.1 y)
    (m := 1) (M := V) (C := C) hp₀ continuous_fst.continuousWithinAt
    continuous_snd.continuousWithinAt (fun p hp => ⟨hp.1, hp.2.2.1, hp.2.2.2⟩)
    (fun p hp => intervalIntegrable_v hF hb hp.1 hp.2.1 hp.2.2.1 hp.2.2.2) ?_ ?_
  · intro p hp y hy
    have h1 := hC p.1 y hp.1 hp.2.1 hy.1 (hy.2.le.trans hp.2.2.2)
    rw [pow_zero, mul_one] at h1
    exact h1
  · intro y hy
    have h1 : ContinuousWithinAt (fun p : ℝ × ℝ => F p.1 p.2) (QQ U V ∩ {p | p.1 < p.2})
        (p₀.1, y) := hF _ ⟨⟨hp₀.1, hp₀.2.1, hy.1.le, hy.2.le.trans hp₀.2.2.2⟩, hy.1⟩
    have ho1 : IsOpen {p : ℝ × ℝ | p.1 < y} := isOpen_lt continuous_fst continuous_const
    have ho2 : IsOpen {p : ℝ × ℝ | y < p.2} := isOpen_lt continuous_const continuous_snd
    have h2 : ContinuousWithinAt (fun p : ℝ × ℝ => ((p.1, y) : ℝ × ℝ))
        (QQ U V ∩ ({p | p.1 < y} ∩ {p | y < p.2})) p₀ :=
      (continuous_fst.prodMk continuous_const).continuousWithinAt
    have h3 : MapsTo (fun p : ℝ × ℝ => ((p.1, y) : ℝ × ℝ))
        (QQ U V ∩ ({p | p.1 < y} ∩ {p | y < p.2})) (QQ U V ∩ {p | p.1 < p.2}) :=
      fun p hp => ⟨⟨hp.1.1, hp.1.2.1, le_of_lt hp.2.1, (le_of_lt hp.2.2).trans hp.1.2.2.2⟩, hp.2.1⟩
    have h4 : ContinuousWithinAt (fun p : ℝ × ℝ => F p.1 y)
        (QQ U V ∩ ({p | p.1 < y} ∩ {p | y < p.2})) p₀ :=
      ContinuousWithinAt.comp (g := fun p : ℝ × ℝ => F p.1 p.2)
        (f := fun p : ℝ × ℝ => ((p.1, y) : ℝ × ℝ)) h1 h2 h3
    refine h4.mono_of_mem_nhdsWithin ?_
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (ho1.mem_nhds hy.1),
      mem_nhdsWithin_of_mem_nhds (ho2.mem_nhds hy.2)] with p hp hp1 hp2
    exact ⟨hp, hp1, hp2⟩

/-- (P2) -/
theorem cont_int_u (hG : CO G U V) (hb : OO 0 G U V) :
    CQ (fun u v => ∫ s in (1 : ℝ)..u, G s v) U V := by
  obtain ⟨C, hC⟩ := hb
  have hb : OO 0 G U V := ⟨C, hC⟩
  intro p₀ hp₀
  refine cont_int_aux (a := fun _ => 1) (b := fun p => p.1) (H := fun p s => G s p.2)
    (m := 1) (M := U) (C := C) hp₀ continuousWithinAt_const
    continuous_fst.continuousWithinAt (fun p hp => ⟨le_rfl, hp.1, hp.2.1⟩)
    (fun p hp => intervalIntegrable_u hG hb hp.1 hp.2.1 hp.2.2.1 hp.2.2.2) ?_ ?_
  · intro p hp s hs
    have h1 := hC s p.2 hs.1.le (hs.2.le.trans hp.2.1) (hs.2.trans_le hp.2.2.1) hp.2.2.2
    rw [pow_zero, mul_one] at h1
    exact h1
  · intro s hs
    have hs1 : (1 : ℝ) < s := hs.1
    have h1 : ContinuousWithinAt (fun p : ℝ × ℝ => G p.1 p.2) (QQ U V ∩ {p | p.1 < p.2})
        (s, p₀.2) := hG _ ⟨⟨hs1.le, hs.2.le.trans hp₀.2.1, hs.2.le.trans hp₀.2.2.1, hp₀.2.2.2⟩,
          hs.2.trans_le hp₀.2.2.1⟩
    have ho1 : IsOpen {p : ℝ × ℝ | s < p.1} := isOpen_lt continuous_const continuous_fst
    have h2 : ContinuousWithinAt (fun p : ℝ × ℝ => ((s, p.2) : ℝ × ℝ))
        (QQ U V ∩ {p | s < p.1}) p₀ :=
      (continuous_const.prodMk continuous_snd).continuousWithinAt
    have h3 : MapsTo (fun p : ℝ × ℝ => ((s, p.2) : ℝ × ℝ))
        (QQ U V ∩ {p | s < p.1}) (QQ U V ∩ {p | p.1 < p.2}) :=
      fun p hp => ⟨⟨hs1.le, (le_of_lt hp.2).trans hp.1.2.1, (le_of_lt hp.2).trans hp.1.2.2.1,
        hp.1.2.2.2⟩, lt_of_lt_of_le hp.2 hp.1.2.2.1⟩
    have h4 : ContinuousWithinAt (fun p : ℝ × ℝ => G s p.2) (QQ U V ∩ {p | s < p.1}) p₀ :=
      ContinuousWithinAt.comp (g := fun p : ℝ × ℝ => G p.1 p.2)
        (f := fun p : ℝ × ℝ => ((s, p.2) : ℝ × ℝ)) h1 h2 h3
    refine h4.mono_of_mem_nhdsWithin ?_
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (ho1.mem_nhds hs.2)] with p hp hp1
    exact ⟨hp, hp1⟩

/-- Fundamental theorem of calculus along a cone. -/
theorem deriv_right (hF : CO F U V) (hb : OO 0 F U V) {u v : ℝ} (hu : 1 ≤ u) (huU : u ≤ U)
    (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => ∫ t in u..y, F u t) (F u v) v := by
  have h1 : ContinuousOn (fun y => F u y) (Ioo u V) :=
    (slice_v hF hu huU).mono Ioo_subset_Ioc_self
  have hm : v ∈ Ioo u V := ⟨huv, hv⟩
  exact intervalIntegral.integral_hasDerivAt_right
    (intervalIntegrable_v hF hb hu huU huv.le hv.le)
    (h1.stronglyMeasurableAtFilter isOpen_Ioo v hm)
    (h1.continuousAt (isOpen_Ioo.mem_nhds hm))

/-- Fundamental theorem of calculus along an ingoing ray. -/
theorem deriv_left (hG : CO G U V) {u v : ℝ} (hu : 1 < u) (huU : u < U) (huv : u < v)
    (hv : v ≤ V) : HasDerivAt (fun x => ∫ s in (1 : ℝ)..x, G s v) (G u v) u := by
  have h1 : ContinuousOn (fun s => G s v) (Ioo 1 (min U v)) :=
    (slice_u hG hv).mono (fun s hs => ⟨hs.1.le, (hs.2.trans_le (min_le_left _ _)).le,
      hs.2.trans_le (min_le_right _ _)⟩)
  have hm : u ∈ Ioo 1 (min U v) := ⟨hu, lt_min huU huv⟩
  have h2 : ContinuousOn (fun s => G s v) (Icc 1 u) :=
    (slice_u hG hv).mono (fun s hs => ⟨hs.1, hs.2.trans huU.le, hs.2.trans_lt huv⟩)
  exact intervalIntegral.integral_hasDerivAt_right (h2.intervalIntegrable_of_Icc hu.le)
    (h1.stronglyMeasurableAtFilter isOpen_Ioo u hm)
    (h1.continuousAt (isOpen_Ioo.mem_nhds hm))

/-- (P3) -/
theorem deriv_int_u (hG : CO G U V) (hGv : CO Gv U V)
    (hd : ∀ s y, 1 ≤ s → s ≤ U → s < y → y < V → HasDerivAt (fun y => G s y) (Gv s y) y)
    {u v : ℝ} (hu : 1 ≤ u) (huU : u ≤ U) (huv : u < v) (hv : v < V) :
    HasDerivAt (fun y => ∫ s in (1 : ℝ)..u, G s y) (∫ s in (1 : ℝ)..u, Gv s v) v := by
  -- a compact neighbourhood of `[1,u] × {v}`, away from the centre
  obtain ⟨v₁, hv₁, hv₁'⟩ := exists_between huv
  obtain ⟨v₂, hv₂, hv₂'⟩ := exists_between hv
  have hK : IsCompact (Icc (1 : ℝ) u ×ˢ Icc v₁ v₂) := isCompact_Icc.prod isCompact_Icc
  have hKs : Icc (1 : ℝ) u ×ˢ Icc v₁ v₂ ⊆ QQ U V ∩ {p | p.1 < p.2} := by
    rintro ⟨s, y⟩ ⟨⟨h1, h2⟩, ⟨h3, h4⟩⟩
    have h5 : s < y := lt_of_le_of_lt h2 (lt_of_lt_of_le hv₁ h3)
    exact ⟨⟨h1, le_trans h2 huU, h5.le, le_trans h4 hv₂'.le⟩, h5⟩
  obtain ⟨M, hM⟩ := hK.exists_bound_of_continuousOn (ContinuousOn.mono hGv hKs)
  have hc : ∀ (H : ℝ → ℝ → ℝ), CO H U V → ∀ y ∈ Icc v₁ v₂,
      ContinuousOn (fun s => H s y) (Icc 1 u) := fun H hH y hy =>
    (slice_u hH (hy.2.trans hv₂'.le)).mono
      (fun s hs => ⟨hs.1, hs.2.trans huU, hs.2.trans_lt (hv₁.trans_le hy.1)⟩)
  have hm : ∀ (H : ℝ → ℝ → ℝ), CO H U V → ∀ y ∈ Icc v₁ v₂,
      AEStronglyMeasurable (fun s => H s y) (volume.restrict (uIoc 1 u)) := by
    intro H hH y hy
    rw [uIoc_of_le hu]
    exact ((hc H hH y hy).mono Ioc_subset_Icc_self).aestronglyMeasurable measurableSet_Ioc
  have hn : Icc v₁ v₂ ∈ 𝓝 v := Icc_mem_nhds hv₁' hv₂
  have hvm : v ∈ Icc v₁ v₂ := ⟨hv₁'.le, hv₂.le⟩
  refine (intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := fun y s => G s y) (F' := fun y s => Gv s y) (bound := fun _ => M) hn ?_ ?_ ?_ ?_ ?_ ?_).2
  · filter_upwards [hn] with y hy
    exact hm G hG y hy
  · exact (hc G hG v hvm).intervalIntegrable_of_Icc hu
  · exact hm Gv hGv v hvm
  · refine Eventually.of_forall (fun s hs y hy => ?_)
    rw [uIoc_of_le hu] at hs
    exact hM (s, y) ⟨⟨hs.1.le, hs.2⟩, hy⟩
  · exact intervalIntegrable_const
  · refine Eventually.of_forall (fun s hs y hy => ?_)
    rw [uIoc_of_le hu] at hs
    exact hd s y hs.1.le (hs.2.trans huU) (hs.2.trans_lt (hv₁.trans_le hy.1))
      (hy.2.trans_lt hv₂')

/-- The mean value theorem for the increment along the centre. -/
private lemma diag_mvt (hG : CQ G U V)
    (hu : ∀ x y, 1 < x → x < U → x < y → y ≤ V → HasDerivAt (fun x => G x y) (A x y) x)
    (hv : ∀ x y, 1 ≤ x → x ≤ U → x < y → y < V → HasDerivAt (fun y => G x y) (B x y) y)
    {a b : ℝ} (h1 : 1 < a) (hab : a < b) (h2 : b < U) (hUV : U ≤ V) :
    ∃ ξ ∈ Ioo a b, ∃ η ∈ Ioo a b, G b b - G a a = (b - a) * (A ξ b + B a η) := by
  have c1 : ContinuousOn (fun x => G x b) (Icc a b) :=
    (sliceQ_u hG (h2.le.trans hUV)).mono
      (fun x hx => ⟨h1.le.trans hx.1, hx.2.trans h2.le, hx.2⟩)
  have c2 : ContinuousOn (fun y => G a y) (Icc a b) :=
    (sliceQ_v hG h1.le (hab.trans h2).le).mono (Icc_subset_Icc_right (h2.le.trans hUV))
  obtain ⟨ξ, hξ, e1⟩ := exists_hasDerivAt_eq_slope (fun x => G x b) (fun x => A x b) hab c1
    (fun x hx => hu x b (h1.trans hx.1) (hx.2.trans h2) hx.2 (h2.le.trans hUV))
  obtain ⟨η, hη, e2⟩ := exists_hasDerivAt_eq_slope (fun y => G a y) (fun y => B a y) hab c2
    (fun y hy => hv a y h1.le (hab.trans h2).le hy.1 (hy.2.trans (h2.trans_le hUV)))
  refine ⟨ξ, hξ, η, hη, ?_⟩
  have h3 : b - a ≠ 0 := sub_ne_zero.2 hab.ne'
  have e1' : A ξ b * (b - a) = G b b - G a b := (eq_div_iff h3).1 e1
  have e2' : B a η * (b - a) = G a b - G a a := (eq_div_iff h3).1 e2
  linear_combination -e1' - e2'

/-- (P5) The derivative along the centre. -/
theorem deriv_diag (hG : CQ G U V) (hA : CQ A U V) (hB : CQ B U V)
    (hu : ∀ x y, 1 < x → x < U → x < y → y ≤ V → HasDerivAt (fun x => G x y) (A x y) x)
    (hv : ∀ x y, 1 ≤ x → x ≤ U → x < y → y < V → HasDerivAt (fun y => G x y) (B x y) y)
    {u : ℝ} (h1 : 1 < u) (h2 : u < U) (hUV : U ≤ V) :
    HasDerivAt (fun x => G x x) (A u u + B u u) u := by
  rw [hasDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  have hm : ((u, u) : ℝ × ℝ) ∈ QQ U V := ⟨h1.le, h2.le, le_rfl, h2.le.trans hUV⟩
  obtain ⟨δ₁, hδ₁, hA'⟩ := Metric.continuousWithinAt_iff.1 (hA (u, u) hm) (ε / 2) (half_pos hε)
  obtain ⟨δ₂, hδ₂, hB'⟩ := Metric.continuousWithinAt_iff.1 (hB (u, u) hm) (ε / 2) (half_pos hε)
  -- `A`, `B` near the point `(u,u)`
  have near : ∀ x y, 1 ≤ x → x ≤ y → y < U → |x - u| < min δ₁ δ₂ → |y - u| < min δ₁ δ₂ →
      |A x y - A u u| ≤ ε / 2 ∧ |B x y - B u u| ≤ ε / 2 := by
    intro x y hx hxy hy hxu hyu
    have hq : ((x, y) : ℝ × ℝ) ∈ QQ U V := ⟨hx, hxy.trans hy.le, hxy, hy.le.trans hUV⟩
    have hd : dist ((x, y) : ℝ × ℝ) (u, u) < min δ₁ δ₂ := by
      rw [Prod.dist_eq]
      exact max_lt hxu hyu
    exact ⟨(hA' hq (hd.trans_le (min_le_left _ _))).le,
      (hB' hq (hd.trans_le (min_le_right _ _))).le⟩
  have hδ : 0 < min δ₁ δ₂ := lt_min hδ₁ hδ₂
  have hn1 : Ioo 1 U ∈ 𝓝 u := Ioo_mem_nhds h1 h2
  have hn2 : Metric.ball u (min δ₁ δ₂) ∈ 𝓝 u := Metric.ball_mem_nhds u hδ
  filter_upwards [hn1, hn2] with x hx1 hx2
  rw [Metric.mem_ball, Real.dist_eq] at hx2
  rw [smul_eq_mul, Real.norm_eq_abs, Real.norm_eq_abs]
  rcases lt_trichotomy x u with hxu | hxu | hxu
  · -- `x < u`
    obtain ⟨ξ, hξ, η, hη, e⟩ := diag_mvt hG hu hv hx1.1 hxu h2 hUV
    have h3 : |x - u| = u - x := by rw [abs_sub_comm, abs_of_pos (sub_pos.2 hxu)]
    have h4 : |ξ - u| < min δ₁ δ₂ := by
      rw [abs_sub_comm, abs_of_pos (sub_pos.2 hξ.2)]
      linarith [hξ.1]
    have h5 : |η - u| < min δ₁ δ₂ := by
      rw [abs_sub_comm, abs_of_pos (sub_pos.2 hη.2)]
      linarith [hη.1]
    have h6 : |u - u| < min δ₁ δ₂ := by rw [sub_self, abs_zero]; exact hδ
    have n1 := (near ξ u (hx1.1.trans hξ.1).le hξ.2.le h2 h4 h6).1
    have n2 := (near x η hx1.1.le hη.1.le (hη.2.trans h2) hx2 h5).2
    have e2 : G x x - G u u - (x - u) * (A u u + B u u) =
        (x - u) * ((A ξ u - A u u) + (B x η - B u u)) := by linear_combination -e
    rw [e2, abs_mul, mul_comm]
    refine mul_le_mul_of_nonneg_right ?_ (abs_nonneg _)
    linarith [abs_add_le (A ξ u - A u u) (B x η - B u u)]
  · rw [hxu]
    simp
  · -- `u < x`
    obtain ⟨ξ, hξ, η, hη, e⟩ := diag_mvt hG hu hv h1 hxu hx1.2 hUV
    have h3 : |x - u| = x - u := abs_of_pos (sub_pos.2 hxu)
    have h4 : |ξ - u| < min δ₁ δ₂ := by
      rw [abs_of_pos (sub_pos.2 hξ.1)]
      linarith [hξ.2]
    have h5 : |η - u| < min δ₁ δ₂ := by
      rw [abs_of_pos (sub_pos.2 hη.1)]
      linarith [hη.2]
    have h6 : |u - u| < min δ₁ δ₂ := by rw [sub_self, abs_zero]; exact hδ
    have n1 := (near ξ x (h1.trans hξ.1).le hξ.2.le hx1.2 h4 hx2).1
    have n2 := (near u η h1.le hη.1.le (hη.2.trans hx1.2) h6 h5).2
    have e2 : G x x - G u u - (x - u) * (A u u + B u u) =
        (x - u) * ((A ξ x - A u u) + (B u η - B u u)) := by linear_combination e
    rw [e2, abs_mul, mul_comm]
    refine mul_le_mul_of_nonneg_right ?_ (abs_nonneg _)
    linarith [abs_add_le (A ξ x - A u u) (B u η - B u u)]

/-- A function with derivative zero is constant. -/
private lemma eq_of_deriv_zero {f : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b) (hc : ContinuousOn f (Icc a b))
    (hd : ∀ x ∈ Ioo a b, HasDerivAt f 0 x) : f b = f a :=
  le_antisymm (le_of_deriv_nonpos (F' := fun _ => 0) hab hc hd (fun _ _ => le_rfl))
    (le_of_deriv_nonneg (F' := fun _ => 0) hab hc hd (fun _ _ => le_rfl))

/-- (P4) The derivative of an integral along the cones with respect to `u`. -/
theorem deriv_int_v (hF : CQ F U V) (hFu : CO Fu U V) (hb : OO 0 Fu U V)
    (hd : ∀ x y, 1 < x → x < U → x < y → y ≤ V → HasDerivAt (fun x => F x y) (Fu x y) x)
    {u v : ℝ} (hu : 1 < u) (huU : u < U) (huv : u < v) (hv : v ≤ V) (hUV : U ≤ V) :
    HasDerivAt (fun x => ∫ y in x..v, F x y) (-F u u + ∫ y in u..v, Fu u y) u := by
  -- the candidate for the derivative, `J`, and the function `H` with `∂_u H = j`
  obtain ⟨j, hj⟩ : ∃ j : ℝ → ℝ → ℝ, j = fun x y => -F x x + ∫ t in x..y, Fu x t := ⟨_, rfl⟩
  obtain ⟨J, hJ⟩ : ∃ J : ℝ → ℝ → ℝ, J = fun x y => ∫ t in x..y, F x t := ⟨_, rfl⟩
  obtain ⟨H, hH⟩ : ∃ H : ℝ → ℝ → ℝ, H = fun x y => J 1 y + ∫ s in (1 : ℝ)..x, j s y := ⟨_, rfl⟩
  have hjc : CQ j U V := by
    have h1 : CQ (fun x _ => F x x) U V := hF.diag hUV
    have h2 : CQ (fun x y => ∫ t in x..y, Fu x t) U V := cont_int_v hFu hb
    rw [hj]
    exact (ContinuousOn.neg h1).add h2
  have hJc : CQ J U V := by
    rw [hJ]
    exact cont_int_v hF.co hF.oo
  have hJ1 : CQ (fun _ y => J 1 y) U V := by
    have h2 : ContinuousOn (fun p : ℝ × ℝ => (((1 : ℝ), p.2) : ℝ × ℝ)) (QQ U V) :=
      (continuous_const.prodMk continuous_snd).continuousOn
    have h3 : MapsTo (fun p : ℝ × ℝ => (((1 : ℝ), p.2) : ℝ × ℝ)) (QQ U V) (QQ U V) :=
      fun p hp => ⟨le_rfl, hp.1.trans hp.2.1, hp.1.trans hp.2.2.1, hp.2.2.2⟩
    exact ContinuousOn.comp (g := fun p : ℝ × ℝ => J p.1 p.2) hJc h2 h3
  have hHc : CQ H U V := by
    have h2 : CQ (fun x y => ∫ s in (1 : ℝ)..x, j s y) U V := cont_int_u hjc.co hjc.oo
    rw [hH]
    exact ContinuousOn.add hJ1 h2
  -- the derivative of `H` along the cones
  have hHv : ∀ x y, 1 ≤ x → x ≤ U → x < y → y < V → HasDerivAt (fun y => H x y) (F x y) y := by
    intro x y h1 h2 h3 h4
    have d1 : HasDerivAt (fun y => J 1 y) (F 1 y) y := by
      rw [hJ]
      exact deriv_right hF.co hF.oo le_rfl (h1.trans h2) (h1.trans_lt h3) h4
    have d2 : HasDerivAt (fun y => ∫ s in (1 : ℝ)..x, j s y) (∫ s in (1 : ℝ)..x, Fu s y) y := by
      refine deriv_int_u hjc.co hFu ?_ h1 h2 h3 h4
      intro s z hs1 hs2 hs3 hs4
      rw [hj]
      exact (deriv_right hFu hb hs1 hs2 hs3 hs4).const_add (-F s s)
    have d3 : ∫ s in (1 : ℝ)..x, Fu s y = F x y - F 1 y := by
      refine intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le (f := fun s => F s y) h1 ?_ ?_ ?_
      · exact (sliceQ_u hF h4.le).mono (fun s hs => ⟨hs.1, hs.2.trans h2, hs.2.trans h3.le⟩)
      · intro s hs
        exact hd s y hs.1 (hs.2.trans_le h2) (hs.2.trans h3) h4.le
      · exact intervalIntegrable_u hFu hb h1 h2 h3.le h4.le
    rw [hH]
    refine (d1.add d2).congr_deriv ?_
    rw [d3]
    ring
  -- `H - J` is constant along the cones
  have hHJ : ∀ x y, 1 ≤ x → x ≤ U → x ≤ y → y ≤ V → H x y - J x y = H x x := by
    intro x y h1 h2 h3 h4
    have h5 : J x x = 0 := by
      rw [hJ]
      exact intervalIntegral.integral_same
    have h6 := eq_of_deriv_zero (f := fun y => H x y - J x y) h3
      (((sliceQ_v hHc h1 h2).mono (Icc_subset_Icc_right h4)).sub
        ((sliceQ_v hJc h1 h2).mono (Icc_subset_Icc_right h4)))
      (fun z hz => by
        have d1 := hHv x z h1 h2 hz.1 (hz.2.trans_le h4)
        have d2 : HasDerivAt (fun y => J x y) (F x z) z := by
          rw [hJ]
          exact deriv_right hF.co hF.oo h1 h2 hz.1 (hz.2.trans_le h4)
        exact (d1.sub d2).congr_deriv (sub_self _))
    have h7 : H x y - J x y = H x x - J x x := h6
    rw [h7, h5, sub_zero]
  -- the derivative of `H` along the ingoing rays
  have hHu : ∀ x y, 1 < x → x < U → x < y → y ≤ V → HasDerivAt (fun x => H x y) (j x y) x := by
    intro x y h1 h2 h3 h4
    rw [hH]
    exact (deriv_left hjc.co h1 h2 h3 h4).const_add (J 1 y)
  -- `H` vanishes on the centre
  have h0 : ∀ x, 1 ≤ x → x < U → H x x = 0 := by
    intro x h1 h2
    have h3 : H 1 1 = 0 := by
      rw [hH, hJ]
      show (∫ t in (1 : ℝ)..1, F 1 t) + ∫ s in (1 : ℝ)..1, j s 1 = 0
      rw [intervalIntegral.integral_same, intervalIntegral.integral_same, add_zero]
    have h4 : ContinuousOn (fun z => H z z) (Icc 1 x) := by
      have c2 : ContinuousOn (fun z : ℝ => ((z, z) : ℝ × ℝ)) (Icc 1 x) :=
        (continuous_id.prodMk continuous_id).continuousOn
      have c3 : MapsTo (fun z : ℝ => ((z, z) : ℝ × ℝ)) (Icc 1 x) (QQ U V) :=
        fun z hz => ⟨hz.1, hz.2.trans h2.le, le_rfl, (hz.2.trans h2.le).trans hUV⟩
      exact ContinuousOn.comp (g := fun p : ℝ × ℝ => H p.1 p.2) hHc c2 c3
    have h5 := eq_of_deriv_zero (f := fun z => H z z) h1 h4 (fun z hz => by
      refine (deriv_diag hHc hjc hF hHu hHv hz.1 (hz.2.trans h2) hUV).congr_deriv ?_
      rw [hj]
      show -F z z + (∫ t in z..z, Fu z t) + F z z = 0
      rw [intervalIntegral.integral_same]
      ring)
    have h6 : H x x = H 1 1 := h5
    rw [h6, h3]
  -- conclusion
  have h1 := hHu u v hu huU huv hv
  have h2 : (fun x => ∫ y in x..v, F x y) =ᶠ[𝓝 u] fun x => H x v := by
    filter_upwards [Ioo_mem_nhds hu (lt_min huU huv)] with x hx
    have hx1 : x < U := hx.2.trans_le (min_le_left _ _)
    have hx2 : x < v := hx.2.trans_le (min_le_right _ _)
    have h3 := hHJ x v hx.1.le hx1.le hx2.le hv
    rw [h0 x hx.1.le hx1] at h3
    have h4 : J x v = ∫ y in x..v, F x y := by rw [hJ]
    rw [← h4]
    linarith
  have h3 : j u v = -F u u + ∫ y in u..v, Fu u y := by rw [hj]
  rw [← h3]
  exact h1.congr_of_eventuallyEq h2

end Loc
end ScalarCollapse
