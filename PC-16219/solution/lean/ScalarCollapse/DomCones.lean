import ScalarCollapse.DomBasic

/-!
# Lemma 2 (1) on a domain: a gap and the continuation criterion give complete cones
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace DomCones

/-- Gronwall's inequality with constant coefficients, without integrals. -/
lemma gronwall {F F' : ℝ → ℝ} {a b A B K : ℝ} (hA : 0 ≤ A) (hB : 0 ≤ B)
    (hc : ContinuousOn F (Icc a b)) (hd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x)
    (h0 : |F a| ≤ K) (h : ∀ x ∈ Ioo a b, |F' x| ≤ A * |F x| + B) :
    ∀ x ∈ Icc a b, |F x| ≤ (K + 1 + B) * Real.exp ((A + 1) * (x - a)) := by
  have hK : 0 ≤ K := (abs_nonneg _).trans h0
  have hdG : ∀ x, HasDerivAt (fun x => (K + 1 + B) * Real.exp ((A + 1) * (x - a)))
      ((K + 1 + B) * (Real.exp ((A + 1) * (x - a)) * ((A + 1) * 1))) x := fun x =>
    ((((hasDerivAt_id x).sub_const a).const_mul (A + 1)).exp).const_mul _
  refine abs_barrier_strict hc (fun x _ => (hdG x).continuousAt.continuousWithinAt) hd
    (fun x _ => hdG x) (fun x _ => by positivity) ?_ ?_
  · simp only [sub_self, mul_zero, Real.exp_zero, mul_one]
    linarith
  · intro x hx he
    have h1 := h x hx
    have h2 : 1 ≤ Real.exp ((A + 1) * (x - a)) :=
      Real.one_le_exp (mul_nonneg (by linarith) (by linarith [hx.1]))
    have h3 : K + 1 + B ≤ (K + 1 + B) * Real.exp ((A + 1) * (x - a)) :=
      le_mul_of_one_le_right (by linarith) h2
    rw [he] at h1
    calc |F' x| ≤ A * ((K + 1 + B) * Real.exp ((A + 1) * (x - a))) + B := h1
      _ < A * ((K + 1 + B) * Real.exp ((A + 1) * (x - a))) +
          (K + 1 + B) * Real.exp ((A + 1) * (x - a)) := by linarith
      _ = (K + 1 + B) * (Real.exp ((A + 1) * (x - a)) * ((A + 1) * 1)) := by ring

variable (S : DSol) {u v U V W g : ℝ}

/-- If the cone `C_U` is not contained in the domain, then it leaves the domain at a point `V > U`,
and `(U, V)` itself is not in the domain. -/
lemma exists_end (hU : (U, U) ∈ S.D) {v0 : ℝ} (hv0 : U ≤ v0) (hn : (U, v0) ∉ S.D) :
    ∃ V, U < V ∧ (U, V) ∉ S.D ∧ ∀ v, U ≤ v → v < V → (U, v) ∈ S.D := by
  obtain ⟨A, hA⟩ : ∃ A : Set ℝ, A = {v | U ≤ v ∧ (U, v) ∈ S.D} := ⟨_, rfl⟩
  have hmem : ∀ y, y ∈ A ↔ U ≤ y ∧ (U, y) ∈ S.D := fun y => by rw [hA]; exact Iff.rfl
  have hUA : U ∈ A := (hmem U).2 ⟨le_rfl, hU⟩
  have hAb : BddAbove A := by
    refine ⟨v0, fun y hy => ?_⟩
    by_contra hlt
    push Not at hlt
    exact hn (S.mem_v ((hmem y).1 hy).2 hv0 hlt.le)
  have hUV : U ≤ sSup A := le_csSup hAb hUA
  have hVn : (U, sSup A) ∉ S.D := by
    intro hV
    -- the map `y ↦ (U, y)` stays in `Q` for `y ≥ U`, so `D_open` gives points with `y > sSup A`
    have h1 : Tendsto (fun y : ℝ => ((U, y) : ℝ × ℝ)) (𝓝[>] (sSup A)) (𝓝[Q] (U, sSup A)) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · exact ((continuous_const.prodMk continuous_id).tendsto (sSup A)).mono_left
          nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with y hy
        exact ⟨S.one_le hU, hUV.trans (le_of_lt hy)⟩
    obtain ⟨y, hy1, hy2⟩ := ((h1.eventually (S.D_open _ hV)).and self_mem_nhdsWithin).exists
    exact absurd (le_csSup hAb ((hmem y).2 ⟨hUV.trans (le_of_lt hy2), hy1⟩)) (not_le.2 hy2)
  refine ⟨sSup A, lt_of_le_of_ne hUV (fun h => hVn (by rw [← h]; exact hU)), hVn,
    fun v hv hvV => ?_⟩
  obtain ⟨y, hy, hvy⟩ := exists_lt_of_lt_csSup ⟨U, hUA⟩ hvV
  exact S.mem_v ((hmem y).1 hy).2 hv hvy.le

/-- Along a cone, `-ν` grows at most by the factor `exp (L (v - W))` if `q λ ≤ L`. -/
lemma neg_nu_le {L : ℝ} (h : (u, v) ∈ S.D) (huW : u < W) (hWv : W ≤ v)
    (hL : ∀ y, W ≤ y → y ≤ v → S.q u y * S.lam u y ≤ L) :
    -S.nu u v ≤ -S.nu u W * Real.exp (L * (v - W)) := by
  have hd : ∀ y, W ≤ y → y ≤ v → HasDerivAt (fun y => L * y - Real.log (-S.nu u y))
      (L * 1 - S.q u y * S.lam u y) y := fun y h1 h2 =>
    ((hasDerivAt_id y).const_mul L).sub
      (S.log_nu_v (S.mem_v h (huW.le.trans h1) h2) (huW.trans_le h1))
  have key := le_of_deriv_nonneg (F := fun y => L * y - Real.log (-S.nu u y))
    (F' := fun y => L * 1 - S.q u y * S.lam u y) hWv
    (fun y hy => (hd y hy.1 hy.2).continuousAt.continuousWithinAt)
    (fun y hy => hd y hy.1.le hy.2.le)
    (fun y hy => by linarith [hL y hy.1.le hy.2.le])
  have h1 : 0 < -S.nu u W := by linarith [S.nu_neg u W (S.mem_v h huW.le hWv)]
  have h2 : 0 < -S.nu u v := by linarith [S.nu_neg u v h]
  refine (Real.log_le_log_iff h2 (mul_pos h1 (Real.exp_pos _))).1 ?_
  rw [Real.log_mul h1.ne' (Real.exp_pos _).ne', Real.log_exp]
  linarith

/-- Along a cone, the change of `φ` is controlled by the length and by the mass. -/
lemma phi_sub_le {L r0 : ℝ} (h : (u, v) ∈ S.D) (huW : u < W) (hWv : W ≤ v) (hg : 0 < g)
    (hr0 : 0 < r0) (hr : r0 ≤ S.r u W) (hf : ∀ y, W ≤ y → y ≤ v → g ≤ S.f u y)
    (hL : ∀ y, W ≤ y → y ≤ v → S.lam u y ≤ L) :
    |S.phi u v - S.phi u W| ≤ (L * (v - W) + 2 / g * (S.m u v - S.m u W)) / (2 * r0) := by
  have hD : ∀ y, W ≤ y → y ≤ v → (u, y) ∈ S.D := fun y h1 h2 => S.mem_v h (huW.le.trans h1) h2
  have dF : ∀ y, W ≤ y → y ≤ v →
      HasDerivAt (fun y => S.phi u y) (S.lam u y * S.th u y / S.r u y) y := fun y h1 h2 =>
    S.phi_v u y (hD y h1 h2) (huW.trans_le h1)
  have dG : ∀ y, W ≤ y → y ≤ v → HasDerivAt (fun y => (L * y + 2 / g * S.m u y) / (2 * r0))
      ((L * 1 + 2 / g * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2)) /
        (2 * r0)) y := fun y h1 h2 =>
    (((hasDerivAt_id y).const_mul L).add
      ((S.m_v u y (hD y h1 h2) (huW.trans_le h1)).const_mul (2 / g))).div_const (2 * r0)
  have key := abs_sub_le_of_deriv_le hWv
    (fun y hy => (dF y hy.1 hy.2).continuousAt.continuousWithinAt)
    (fun y hy => (dG y hy.1 hy.2).continuousAt.continuousWithinAt)
    (fun y hy => dF y hy.1.le hy.2.le) (fun y hy => dG y hy.1.le hy.2.le)
    (fun y hy => by
      have h0 := hD y hy.1.le hy.2.le
      have h1 := S.lam_pos u y h0
      have h2 := hL y hy.1.le hy.2.le
      have h3 := hf y hy.1.le hy.2.le
      have h4 : r0 ≤ S.r u y := hr.trans (S.r_le_v h0 huW.le hy.1.le)
      have h5 : 0 < S.r u y := hr0.trans_le h4
      -- `λ θ² ≤ (2/g) m_v`
      have h6 : S.lam u y * S.th u y ^ 2 ≤
          2 / g * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2) := by
        have e : 2 / g * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2) =
            S.lam u y * S.th u y ^ 2 * (S.f u y / g) := by
          change 2 / g * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2) = _
          field_simp
        rw [e]
        exact le_mul_of_one_le_right (by positivity) ((one_le_div hg).2 h3)
      -- `2 |θ| ≤ 1 + θ²`
      have h7 : 2 * |S.th u y| ≤ 1 + S.th u y ^ 2 := by
        have := sq_nonneg (|S.th u y| - 1)
        rw [sub_sq, sq_abs] at this
        linarith
      have h8 : 2 * (S.lam u y * |S.th u y|) ≤ S.lam u y + S.lam u y * S.th u y ^ 2 := by
        have := mul_le_mul_of_nonneg_left h7 h1.le
        linarith
      rw [abs_div, abs_mul, abs_of_pos h1, abs_of_pos h5]
      calc S.lam u y * |S.th u y| / S.r u y ≤ S.lam u y * |S.th u y| / r0 :=
            div_le_div_of_nonneg_left (by positivity) hr0 h4
        _ = 2 * (S.lam u y * |S.th u y|) / (2 * r0) := by field_simp
        _ ≤ _ := div_le_div_of_nonneg_right (by linarith) (by positivity))
  refine key.trans (le_of_eq ?_)
  ring

/-- Along an ingoing ray, `α` is bounded if `-ν`, `q` and `φ` are. -/
lemma al_le {N K P A : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) (hN : 0 ≤ N) (hK : 0 ≤ K) (hP : 0 ≤ P)
    (hnu : ∀ x, 1 ≤ x → x ≤ u → -S.nu x v ≤ N) (hq : ∀ x, 1 ≤ x → x ≤ u → S.q x v ≤ K)
    (hphi : ∀ x, 1 ≤ x → x ≤ u → |S.phi x v| ≤ P) (h1 : |S.al 1 v| ≤ A) :
    |S.al u v| ≤ (A + 1 + N * K * P) * Real.exp ((N * K + 1) * (u - 1)) := by
  have hc : ContinuousOn (fun x => S.al x v) (Icc 1 u) :=
    (DSol.contOn_u' S.cont_phi h huv).add (DSol.contOn_u S.cont_th h)
  refine gronwall (F := fun x => S.al x v) (F' := fun x => -S.nu x v * S.q x v * S.th x v)
    (mul_nonneg hN hK) (mul_nonneg (mul_nonneg hN hK) hP) hc
    (fun x hx => S.al_u (S.mem_u h hx.1.le hx.2.le) hx.1 (hx.2.trans huv)) h1 (fun x hx => ?_)
    u (right_mem_Icc.2 (S.one_le h))
  have h0 := S.mem_u h hx.1.le hx.2.le
  have e1 := hnu x hx.1.le hx.2.le
  have e2 := hq x hx.1.le hx.2.le
  have e3 := hphi x hx.1.le hx.2.le
  have e4 : 0 < -S.nu x v := by linarith [S.nu_neg x v h0]
  have e5 := S.q_nonneg h0 (hx.2.trans huv)
  -- `θ = α - φ`
  have e6 : |S.th x v| ≤ |S.al x v| + P := by
    have e : S.th x v = S.al x v + -S.phi x v := by unfold DSol.al; ring
    rw [e]
    refine (abs_add_le _ _).trans ?_
    rw [abs_neg]
    linarith
  rw [abs_mul, abs_mul, abs_of_pos e4, abs_of_nonneg e5]
  calc -S.nu x v * S.q x v * |S.th x v| ≤ N * K * (|S.al x v| + P) :=
        mul_le_mul (mul_le_mul e1 e2 e5 hN) e6 (abs_nonneg _) (mul_nonneg hN hK)
    _ = N * K * |S.al x v| + N * K * P := by ring

/-- Along an ingoing ray, `∂_r α` is bounded if `-ν`, `q` and `θ` are, and `r`, `f` are bounded
from below. -/
lemma da_le {N K T r0 A : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) (hg : 0 < g) (hr0 : 0 < r0)
    (hN : 0 ≤ N) (hK : 0 ≤ K) (hT : 0 ≤ T) (hr : ∀ x, 1 ≤ x → x ≤ u → r0 ≤ S.r x v)
    (hf : ∀ x, 1 ≤ x → x ≤ u → g ≤ S.f x v) (hnu : ∀ x, 1 ≤ x → x ≤ u → -S.nu x v ≤ N)
    (hq : ∀ x, 1 ≤ x → x ≤ u → S.q x v ≤ K) (hth : ∀ x, 1 ≤ x → x ≤ u → |S.th x v| ≤ T)
    (h1 : |S.da 1 v| ≤ A) :
    |S.da u v| ≤ (A + 1 + N * (T * (T ^ 2 + 3) / (g * r0 ^ 2))) *
      Real.exp ((N * (2 * K) + 1) * (u - 1)) := by
  have hB : 0 ≤ T * (T ^ 2 + 3) / (g * r0 ^ 2) := by positivity
  refine gronwall (F := fun x => S.da x v)
    (F' := fun x => -S.nu x v * (2 * qOf (S.r x v) (S.m x v) * S.da x v +
      S.th x v * (S.th x v ^ 2 - 3 * (2 * S.m x v / S.r x v)) /
        (fOf (S.r x v) (S.m x v) * S.r x v ^ 2)))
    (by positivity) (mul_nonneg hN hB) (DSol.contOn_u S.cont_da h)
    (fun x hx => S.da_u x v (S.mem_u h hx.1.le hx.2.le) hx.1 (hx.2.trans huv)) h1 (fun x hx => ?_)
    u (right_mem_Icc.2 (S.one_le h))
  have h0 := S.mem_u h hx.1.le hx.2.le
  have hxv : x < v := hx.2.trans huv
  have e1 := hnu x hx.1.le hx.2.le
  have e2 := hq x hx.1.le hx.2.le
  have e3 := hth x hx.1.le hx.2.le
  have e4 : 0 < -S.nu x v := by linarith [S.nu_neg x v h0]
  have e5 := S.q_nonneg h0 hxv
  have e6 := hf x hx.1.le hx.2.le
  have e7 := hr x hx.1.le hx.2.le
  have e8 := S.mu_nonneg h0
  have e9 := S.mu_lt_one h0 hxv
  change |-S.nu x v * (2 * S.q x v * S.da x v +
    S.th x v * (S.th x v ^ 2 - 3 * S.mu x v) / (S.f x v * S.r x v ^ 2))| ≤ _
  -- the source
  have h2 : S.th x v ^ 2 ≤ T ^ 2 := by
    have := pow_le_pow_left₀ (abs_nonneg _) e3 2
    rwa [sq_abs] at this
  have h3 : |S.th x v ^ 2 - 3 * S.mu x v| ≤ T ^ 2 + 3 := by
    have := sq_nonneg (S.th x v)
    have := sq_nonneg T
    rw [abs_le]
    constructor <;> linarith
  have h4 : g * r0 ^ 2 ≤ S.f x v * S.r x v ^ 2 :=
    mul_le_mul e6 (pow_le_pow_left₀ hr0.le e7 2) (by positivity) (hg.le.trans e6)
  have h5 : 0 < g * r0 ^ 2 := by positivity
  have h6 : |S.th x v * (S.th x v ^ 2 - 3 * S.mu x v) / (S.f x v * S.r x v ^ 2)| ≤
      T * (T ^ 2 + 3) / (g * r0 ^ 2) := by
    rw [abs_div, abs_mul, abs_of_pos (h5.trans_le h4)]
    exact div_le_div₀ (by positivity) (mul_le_mul e3 h3 (abs_nonneg _) hT) h5 h4
  -- the linear term
  have h7 : |2 * S.q x v * S.da x v| ≤ 2 * K * |S.da x v| := by
    rw [abs_mul, abs_of_nonneg (by linarith : 0 ≤ 2 * S.q x v)]
    exact mul_le_mul_of_nonneg_right (by linarith) (abs_nonneg _)
  rw [abs_mul, abs_of_pos e4]
  calc -S.nu x v * |2 * S.q x v * S.da x v +
        S.th x v * (S.th x v ^ 2 - 3 * S.mu x v) / (S.f x v * S.r x v ^ 2)|
      ≤ N * (2 * K * |S.da x v| + T * (T ^ 2 + 3) / (g * r0 ^ 2)) :=
        mul_le_mul e1 ((abs_add_le _ _).trans (add_le_add h7 h6)) (abs_nonneg _) hN
    _ = N * (2 * K) * |S.da x v| + N * (T * (T ^ 2 + 3) / (g * r0 ^ 2)) := by ring

/-- If the cone `C_U` is contained in the domain up to `v < V`, then `∂_r α` is bounded on
`{1 ≤ u ≤ U, u ≤ v < V}`. -/
lemma da_bdd (hg : 0 < g) (hG : S.GapTo g U) (hU : 1 ≤ U) (hUV : U < V)
    (hD : ∀ y, U ≤ y → y < V → (U, y) ∈ S.D) :
    ∃ C, ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → v < V → |S.da u v| ≤ C := by
  obtain ⟨W, hUW, hWV⟩ := exists_between hUV
  have hV1 : 1 ≤ V := hU.trans hUV.le
  have hW1 : 1 ≤ W := hU.trans hUW.le
  have hDW : (U, W) ∈ S.D := hD W hUW.le hWV
  have h1V : (1, V) ∈ S.D := S.D_init V hV1
  -- bounds on the past of `(U, W)`
  obtain ⟨Ca, hCa0, hCa⟩ := DSol.bdd_past S.cont_da hDW
  obtain ⟨Cn, hCn0, hCn⟩ := DSol.bdd_past S.cont_nu hDW
  obtain ⟨Cp, hCp⟩ := isCompact_Icc.exists_bound_of_continuousOn
    (DSol.contOn_u' S.cont_phi hDW hUW)
  have hCp0 : 0 ≤ Cp := (norm_nonneg _).trans (hCp 1 (left_mem_Icc.2 hU))
  -- bounds on the initial cone
  obtain ⟨L, hL0, hL⟩ := DSol.bdd_past S.cont_lam h1V
  obtain ⟨T1, hT10, hT1⟩ := DSol.bdd_past S.cont_th h1V
  obtain ⟨A1, hA10, hA1⟩ := DSol.bdd_past S.cont_da h1V
  obtain ⟨M, hMdef⟩ : ∃ M, M = S.m 1 V := ⟨_, rfl⟩
  have hM0 : 0 ≤ M := by rw [hMdef]; exact S.m_nonneg h1V
  obtain ⟨r0, hr0def⟩ : ∃ r0, r0 = S.r U W := ⟨_, rfl⟩
  have hr0 : 0 < r0 := by rw [hr0def]; exact S.r_pos hDW hUW
  -- the region `{1 ≤ x ≤ U, W ≤ y < V}`
  have hmem : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → (x, y) ∈ S.D := fun x y h1 h2 h3 h4 =>
    S.mem_u (hD y (hUW.le.trans h3) h4) h1 h2
  have hr : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → r0 ≤ S.r x y := fun x y h1 h2 h3 h4 => by
    have h5 := hD y (hUW.le.trans h3) h4
    rw [hr0def]
    exact (S.r_le_v h5 hUW.le h3).trans (S.r_le_u h5 h1 h2)
  have hf : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → g ≤ S.f x y := fun x y h1 h2 h3 h4 =>
    hG x y (hmem x y h1 h2 h3 h4) h2 ((h2.trans_lt hUW).trans_le h3)
  have hlam : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → S.lam x y ≤ L := fun x y h1 h2 h3 h4 =>
    (S.lam_anti_u (hmem x y h1 h2 h3 h4) le_rfl h1).trans
      ((le_abs_self _).trans (hL 1 y le_rfl le_rfl (hW1.trans h3) h4.le))
  have hm : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → S.m x y ≤ M := fun x y h1 h2 h3 h4 => by
    rw [hMdef]
    exact (S.m_anti_u (hmem x y h1 h2 h3 h4) le_rfl h1).trans
      (S.m_mono_v h1V (hW1.trans h3) h4.le)
  -- the bound of `q`
  obtain ⟨K, hK⟩ : ∃ K, K = 2 * M / (g * r0 ^ 2) := ⟨_, rfl⟩
  have hK0 : 0 ≤ K := by rw [hK]; positivity
  have hq : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → S.q x y ≤ K := fun x y h1 h2 h3 h4 => by
    have h5 := hmem x y h1 h2 h3 h4
    have h6 := hf x y h1 h2 h3 h4
    rw [S.q_eq' h5 ((h2.trans_lt hUW).trans_le h3), hK]
    exact div_le_div₀ (by linarith) (by linarith [hm x y h1 h2 h3 h4]) (by positivity)
      (mul_le_mul h6 (pow_le_pow_left₀ hr0.le (hr x y h1 h2 h3 h4) 2) (by positivity)
        (hg.le.trans h6))
  -- the bound of `-ν`
  obtain ⟨N, hN⟩ : ∃ N, N = Cn * Real.exp (K * L * (V - W)) := ⟨_, rfl⟩
  have hN0 : 0 ≤ N := by rw [hN]; positivity
  have hnu : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → -S.nu x y ≤ N := fun x y h1 h2 h3 h4 => by
    have hxW : x < W := h2.trans_lt hUW
    have h5 := neg_nu_le S (hmem x y h1 h2 h3 h4) hxW h3 (L := K * L) (fun z hz1 hz2 =>
      mul_le_mul (hq x z h1 h2 hz1 (hz2.trans_lt h4)) (hlam x z h1 h2 hz1 (hz2.trans_lt h4))
        (S.lam_pos x z (hmem x z h1 h2 hz1 (hz2.trans_lt h4))).le hK0)
    have h6 : -S.nu x W ≤ Cn := (neg_le_abs _).trans (hCn x W h1 h2 hxW.le le_rfl)
    have h7 : K * L * (y - W) ≤ K * L * (V - W) :=
      mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg hK0 hL0)
    rw [hN]
    exact h5.trans (mul_le_mul h6 (Real.exp_le_exp.2 h7) (Real.exp_pos _).le hCn0)
  -- the bound of `φ`
  obtain ⟨P, hP⟩ : ∃ P, P = Cp + (L * (V - W) + 2 / g * M) / (2 * r0) := ⟨_, rfl⟩
  have hP0 : 0 ≤ P := by
    have h1 : 0 ≤ V - W := by linarith
    rw [hP]
    positivity
  have hphi : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → |S.phi x y| ≤ P := fun x y h1 h2 h3 h4 => by
    have hxW : x < W := h2.trans_lt hUW
    have h5 := phi_sub_le S (hmem x y h1 h2 h3 h4) hxW h3 hg hr0 (hr x W h1 h2 le_rfl hWV)
      (fun z hz1 hz2 => hf x z h1 h2 hz1 (hz2.trans_lt h4))
      (fun z hz1 hz2 => hlam x z h1 h2 hz1 (hz2.trans_lt h4))
    have h6 : |S.phi x W| ≤ Cp := hCp x ⟨h1, h2⟩
    have h7 : L * (y - W) ≤ L * (V - W) := mul_le_mul_of_nonneg_left (by linarith) hL0
    have hm1 := hm x y h1 h2 h3 h4
    have hm2 := S.m_nonneg (hmem x W h1 h2 le_rfl hWV)
    have h8 : 2 / g * (S.m x y - S.m x W) ≤ 2 / g * M :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    have h9 : (L * (y - W) + 2 / g * (S.m x y - S.m x W)) / (2 * r0) ≤
        (L * (V - W) + 2 / g * M) / (2 * r0) :=
      div_le_div_of_nonneg_right (by linarith) (by positivity)
    have h10 := abs_sub_abs_le_abs_sub (S.phi x y) (S.phi x W)
    rw [hP]
    linarith
  -- the bound of `α`
  obtain ⟨B, hB⟩ : ∃ B, B = (P + T1 + 1 + N * K * P) * Real.exp ((N * K + 1) * (U - 1)) := ⟨_, rfl⟩
  have hB0 : 0 ≤ B := by rw [hB]; positivity
  have hal : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → |S.al x y| ≤ B := fun x y h1 h2 h3 h4 => by
    have h5 : |S.al 1 y| ≤ P + T1 := (abs_add_le _ _).trans
      (add_le_add (hphi 1 y le_rfl hU h3 h4) (hT1 1 y le_rfl le_rfl (hW1.trans h3) h4.le))
    have h6 := al_le S (hmem x y h1 h2 h3 h4) ((h2.trans_lt hUW).trans_le h3) hN0 hK0 hP0
      (fun z hz1 hz2 => hnu z y hz1 (hz2.trans h2) h3 h4)
      (fun z hz1 hz2 => hq z y hz1 (hz2.trans h2) h3 h4)
      (fun z hz1 hz2 => hphi z y hz1 (hz2.trans h2) h3 h4) h5
    have h7 : (N * K + 1) * (x - 1) ≤ (N * K + 1) * (U - 1) :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    rw [hB]
    exact h6.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 h7) (by positivity))
  -- the bound of `θ = α - φ`
  have hth : ∀ x y, 1 ≤ x → x ≤ U → W ≤ y → y < V → |S.th x y| ≤ B + P := fun x y h1 h2 h3 h4 => by
    have e : S.th x y = S.al x y + -S.phi x y := by unfold DSol.al; ring
    rw [e]
    refine (abs_add_le _ _).trans ?_
    rw [abs_neg]
    exact add_le_add (hal x y h1 h2 h3 h4) (hphi x y h1 h2 h3 h4)
  -- the bound of `∂_r α`
  refine ⟨max Ca ((A1 + 1 + N * ((B + P) * ((B + P) ^ 2 + 3) / (g * r0 ^ 2))) *
    Real.exp ((N * (2 * K) + 1) * (U - 1))), fun x y h1 h2 hxy h4 => ?_⟩
  rcases le_total y W with h3 | h3
  · exact (hCa x y h1 h2 hxy h3).trans (le_max_left _ _)
  · have h6 := da_le S (hmem x y h1 h2 h3 h4) ((h2.trans_lt hUW).trans_le h3) hg hr0 hN0 hK0
      (add_nonneg hB0 hP0) (fun z hz1 hz2 => hr z y hz1 (hz2.trans h2) h3 h4)
      (fun z hz1 hz2 => hf z y hz1 (hz2.trans h2) h3 h4)
      (fun z hz1 hz2 => hnu z y hz1 (hz2.trans h2) h3 h4)
      (fun z hz1 hz2 => hq z y hz1 (hz2.trans h2) h3 h4)
      (fun z hz1 hz2 => hth z y hz1 (hz2.trans h2) h3 h4)
      (hA1 1 y le_rfl le_rfl (hW1.trans h3) h4.le)
    have h7 : (N * (2 * K) + 1) * (x - 1) ≤ (N * (2 * K) + 1) * (U - 1) :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    exact (h6.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 h7) (by positivity))).trans
      (le_max_right _ _)

end DomCones

/-- Lemma 2 (1). If `f ≥ g > 0` on the part `{u ≤ U}` of the domain, `(U, U)` is in the domain and
the continuation criterion holds, then all cones `C_u`, `u ≤ U`, are contained in the domain. -/
theorem DSol.cones_of_gap (S : DSol) (hmax : S.Maximal) {g U : ℝ} (hg : 0 < g)
    (hG : S.GapTo g U) (hU : (U, U) ∈ S.D) : S.ConesTo U := by
  have hU1 : 1 ≤ U := S.one_le hU
  -- it is enough to show that the last cone is contained in the domain
  suffices h : ∀ v, U ≤ v → (U, v) ∈ S.D by
    intro u v hu huU huv
    rcases le_total U v with hv | hv
    · exact S.mem_u (h v hv) hu huU
    · exact S.D_past U U u v hU hu huU huv hv
  intro v hv
  rcases hU1.eq_or_lt with h1 | h1
  · rw [← h1] at hv ⊢
    exact S.D_init v hv
  by_contra hn
  obtain ⟨V, hUV, hVn, hVD⟩ := DomCones.exists_end S hU hv hn
  obtain ⟨C, hC⟩ := DomCones.da_bdd S hg hG hU1 hUV hVD
  refine hVn (hmax U V h1 hUV.le (fun x y hx hxU hxy hyV => ?_)
    ⟨C, fun x y hx hxU hxy hyV => hC x y hx hxU.le hxy hyV⟩)
  rcases le_total U y with hy | hy
  · exact S.mem_u (hVD y hy hyV) hx hxU.le
  · exact S.D_past U U x y hU hx hxU.le hxy hy

end ScalarCollapse
