import ScalarCollapse.CorollaryC
import ScalarCollapse.General

/-!
# What the data determine

Two developments of the same data agree on the intersection of their domains, in all fields that
occur in the equations; the maximal development is unique; the maximal development of the zero data
is flat space on all of `Q`.

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace Trapped

/-- the points of a relatively open set off the centre and off the initial cone are dense in it -/
lemma dense_int {D : Set (ℝ × ℝ)} (hs : D ⊆ Q) (ho : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D) :
    D ⊆ closure (D ∩ {p | 1 < p.1 ∧ p.1 < p.2}) := by
  intro p hp
  have h1 : Tendsto (fun t : ℝ => ((p.1 + t, p.2 + 2 * t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝 p) := by
    have hc : Continuous (fun t : ℝ => ((p.1 + t, p.2 + 2 * t) : ℝ × ℝ)) := by fun_prop
    have h := hc.tendsto 0
    simp only [add_zero, mul_zero] at h
    exact h.mono_left nhdsWithin_le_nhds
  have hQ : ∀ᶠ t in 𝓝[>] (0:ℝ), ((p.1 + t, p.2 + 2 * t) : ℝ × ℝ) ∈ Q ∧
      (1 < p.1 + t ∧ p.1 + t < p.2 + 2 * t) := by
    filter_upwards [self_mem_nhdsWithin] with t ht
    have ht' : (0:ℝ) < t := ht
    obtain ⟨a, b⟩ := hs hp
    exact ⟨⟨by change 1 ≤ p.1 + t; linarith, by change p.1 + t ≤ p.2 + 2 * t; linarith⟩,
      by linarith, by linarith⟩
  have h2 : Tendsto (fun t : ℝ => ((p.1 + t, p.2 + 2 * t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝[Q] p) :=
    tendsto_nhdsWithin_iff.2 ⟨h1, hQ.mono (fun _ h => h.1)⟩
  have h3 := (h2.eventually (ho p hp)).and hQ
  rw [mem_closure_iff_frequently]
  exact h1.frequently ((h3.mono (fun t ht => (⟨ht.1, ht.2.2⟩ :
    ((p.1 + t, p.2 + 2 * t) : ℝ × ℝ) ∈ D ∩ {p | 1 < p.1 ∧ p.1 < p.2}))).frequently)

/-- if two functions agree off the centre, then all partial derivatives in the sense of `C1On` agree,
also on the centre and on the initial cone -/
lemma c1_unique {D D' : Set (ℝ × ℝ)} (hs : D ⊆ Q) (ho : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D)
    (ho' : ∀ p ∈ D', ∀ᶠ q in 𝓝[Q] p, q ∈ D') {F Fu Fv G Gu Gv : ℝ → ℝ → ℝ}
    (h1 : C1On D F Fu Fv) (h2 : C1On D' G Gu Gv)
    (h : ∀ u v, (u, v) ∈ D → (u, v) ∈ D' → u < v → F u v = G u v) :
    ∀ u v, (u, v) ∈ D → (u, v) ∈ D' → F u v = G u v ∧ Fu u v = Gu u v ∧ Fv u v = Gv u v := by
  have hoE : ∀ p ∈ D ∩ D', ∀ᶠ q in 𝓝[Q] p, q ∈ D ∩ D' := fun p hp => (ho p hp.1).and (ho' p hp.2)
  have hdense := dense_int (D := D ∩ D') (inter_subset_left.trans hs) hoE
  have hopen : ∀ p ∈ (D ∩ D') ∩ {p | 1 < p.1 ∧ p.1 < p.2},
      ∀ᶠ q in 𝓝 p, q ∈ (D ∩ D') ∩ {p | 1 < p.1 ∧ p.1 < p.2} := by
    intro p hp
    have hop : IsOpen {p : ℝ × ℝ | 1 < p.1 ∧ p.1 < p.2} :=
      (isOpen_lt continuous_const continuous_fst).and (isOpen_lt continuous_fst continuous_snd)
    have hQn : Q ∈ 𝓝 p := mem_of_superset (hop.mem_nhds hp.2) (fun q hq => ⟨hq.1.le, hq.2.le⟩)
    have h3 := hoE p hp.1
    rw [nhdsWithin_eq_nhds.2 hQn] at h3
    exact h3.and (hop.mem_nhds hp.2)
  have hF : ∀ p ∈ (D ∩ D') ∩ {p | 1 < p.1 ∧ p.1 < p.2}, F p.1 p.2 = G p.1 p.2 :=
    fun p hp => h p.1 p.2 hp.1.1 hp.1.2 hp.2.2
  have hu : ∀ p ∈ (D ∩ D') ∩ {p | 1 < p.1 ∧ p.1 < p.2}, Fu p.1 p.2 = Gu p.1 p.2 := by
    intro p hp
    refine (h1.deriv_u p.1 p.2 hp.1.1 hp.2.1 hp.2.2).unique
      ((h2.deriv_u p.1 p.2 hp.1.2 hp.2.1 hp.2.2).congr_of_eventuallyEq ?_)
    have hc : Tendsto (fun x : ℝ => ((x, p.2) : ℝ × ℝ)) (𝓝 p.1) (𝓝 p) :=
      (Continuous.tendsto (by fun_prop : Continuous (fun x : ℝ => ((x, p.2) : ℝ × ℝ))) p.1)
    exact (hc.eventually (hopen p hp)).mono (fun x hx => hF _ hx)
  have hv : ∀ p ∈ (D ∩ D') ∩ {p | 1 < p.1 ∧ p.1 < p.2}, Fv p.1 p.2 = Gv p.1 p.2 := by
    intro p hp
    refine (h1.deriv_v p.1 p.2 hp.1.1 hp.2.2).unique
      ((h2.deriv_v p.1 p.2 hp.1.2 hp.2.2).congr_of_eventuallyEq ?_)
    have hc : Tendsto (fun x : ℝ => ((p.1, x) : ℝ × ℝ)) (𝓝 p.2) (𝓝 p) :=
      (Continuous.tendsto (by fun_prop : Continuous (fun x : ℝ => ((p.1, x) : ℝ × ℝ))) p.2)
    exact (hc.eventually (hopen p hp)).mono (fun x hx => hF _ hx)
  have key : ∀ {A B : ℝ → ℝ → ℝ}, ContinuousOn (fun p : ℝ × ℝ => A p.1 p.2) D →
      ContinuousOn (fun p : ℝ × ℝ => B p.1 p.2) D' →
      (∀ p ∈ (D ∩ D') ∩ {p | 1 < p.1 ∧ p.1 < p.2}, A p.1 p.2 = B p.1 p.2) →
      ∀ u v, (u, v) ∈ D → (u, v) ∈ D' → A u v = B u v := by
    intro A B hA hB hAB u v a b
    have h4 : EqOn (fun p : ℝ × ℝ => A p.1 p.2) (fun p : ℝ × ℝ => B p.1 p.2) (D ∩ D') :=
      EqOn.of_subset_closure (s := (D ∩ D') ∩ {p | 1 < p.1 ∧ p.1 < p.2}) (fun p hp => hAB p hp)
        (hA.mono inter_subset_left) (hB.mono inter_subset_right) inter_subset_left hdense
    exact h4 ⟨a, b⟩
  exact fun u v a b => ⟨key h1.cont h2.cont hF u v a b, key h1.cont_u h2.cont_u hu u v a b,
    key h1.cont_v h2.cont_v hv u v a b⟩

/-- **Two developments of the same data agree in every field on the intersection of the domains**,
except for `φ` on the centre and `φ_u` for `u = 1` or on the centre, `φ_v` on the centre. -/
theorem all_fields (d : Data) {S S' : Development} (hn : S.Normalised)
    (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) (hn' : S'.Normalised)
    (hP' : ∀ v, 1 ≤ v → S'.P 1 v = d.ψ v) {u v : ℝ} (h : (u, v) ∈ S.D) (h' : (u, v) ∈ S'.D) :
    S.r u v = S'.r u v ∧ S.m u v = S'.m u v ∧ S.lam u v = S'.lam u v ∧ S.nu u v = S'.nu u v ∧
    S.P u v = S'.P u v ∧ S.W u v = S'.W u v ∧ S.lam_u u v = S'.lam_u u v ∧
    S.lam_v u v = S'.lam_v u v ∧ S.nu_u u v = S'.nu_u u v ∧ S.nu_v u v = S'.nu_v u v ∧
    S.P_u u v = S'.P_u u v ∧ S.P_v u v = S'.P_v u v ∧ S.W_u u v = S'.W_u u v ∧
    S.W_v u v = S'.W_v u v ∧ (u < v → S.φ u v = S'.φ u v) := by
  have H : ∀ {u v : ℝ}, (u, v) ∈ S.D → (u, v) ∈ S'.D → S.r u v = S'.r u v ∧ S.m u v = S'.m u v ∧
    (u < v → S.φ u v = S'.φ u v) := fun a b => unique_development d hn hP hn' hP' a b
  have a1 := c1_unique S.D_sub S.D_open S'.D_open S.r_C1 S'.r_C1 (fun u v a b _ => (H a b).1)
  have a2 := c1_unique S.D_sub S.D_open S'.D_open S.rφ_C1 S'.rφ_C1
    (fun u v a b c => by rw [(H a b).1, (H a b).2.2 c])
  have a3 := c1_unique S.D_sub S.D_open S'.D_open S.lam_C1 S'.lam_C1 (fun u v a b _ => (a1 u v a b).2.2)
  have a4 := c1_unique S.D_sub S.D_open S'.D_open S.nu_C1 S'.nu_C1 (fun u v a b _ => (a1 u v a b).2.1)
  have a5 := c1_unique S.D_sub S.D_open S'.D_open S.P_C1 S'.P_C1 (fun u v a b _ => (a2 u v a b).2.2)
  have a6 := c1_unique S.D_sub S.D_open S'.D_open S.W_C1 S'.W_C1 (fun u v a b _ => (a2 u v a b).2.1)
  exact ⟨(H h h').1, (H h h').2.1, (a3 u v h h').1, (a4 u v h h').1, (a5 u v h h').1, (a6 u v h h').1,
    (a3 u v h h').2.1, (a3 u v h h').2.2, (a4 u v h h').2.1, (a4 u v h h').2.2, (a5 u v h h').2.1,
    (a5 u v h h').2.2, (a6 u v h h').2.1, (a6 u v h h').2.2, (H h h').2.2⟩

/-- the zero data -/
def zeroData : Data where
  ψ := fun _ => 0
  dψ := fun _ => 0
  cont := continuousOn_const
  dcont := continuousOn_const
  deriv := fun v _ => hasDerivAt_const v 0

/-- flat space as a `Development` -/
def flat : Development where
  D := Q
  D_sub := subset_rfl
  D_init := fun v hv => ⟨le_rfl, hv⟩
  D_past := fun u v u' v' _ h1 _ h3 _ => ⟨h1, h3⟩
  D_open := fun p _ => self_mem_nhdsWithin
  φ := fun _ _ => 0
  r := fun u v => (v - u) / 2
  m := fun _ _ => 0
  lam := fun _ _ => 1 / 2
  nu := fun _ _ => -(1 / 2)
  P := fun _ _ => 0
  W := fun _ _ => 0
  lam_u := fun _ _ => 0
  lam_v := fun _ _ => 0
  nu_u := fun _ _ => 0
  nu_v := fun _ _ => 0
  P_u := fun _ _ => 0
  P_v := fun _ _ => 0
  W_u := fun _ _ => 0
  W_v := fun _ _ => 0
  φ_u := fun _ _ => 0
  φ_v := fun _ _ => 0
  r_C1 := ⟨by fun_prop, continuousOn_const, continuousOn_const,
    fun u v _ _ _ => (((hasDerivAt_id u).const_sub v).div_const 2).congr_deriv (by norm_num),
    fun u v _ _ => (((hasDerivAt_id v).sub_const u).div_const 2).congr_deriv (by norm_num)⟩
  lam_C1 := ⟨continuousOn_const, continuousOn_const, continuousOn_const,
    fun u _ _ _ _ => hasDerivAt_const u _, fun _ v _ _ => hasDerivAt_const v _⟩
  nu_C1 := ⟨continuousOn_const, continuousOn_const, continuousOn_const,
    fun u _ _ _ _ => hasDerivAt_const u _, fun _ v _ _ => hasDerivAt_const v _⟩
  rφ_C1 := by
    simp only [mul_zero]
    exact ⟨continuousOn_const, continuousOn_const, continuousOn_const,
      fun u _ _ _ _ => hasDerivAt_const u _, fun _ v _ _ => hasDerivAt_const v _⟩
  P_C1 := ⟨continuousOn_const, continuousOn_const, continuousOn_const,
    fun u _ _ _ _ => hasDerivAt_const u _, fun _ v _ _ => hasDerivAt_const v _⟩
  W_C1 := ⟨continuousOn_const, continuousOn_const, continuousOn_const,
    fun u _ _ _ _ => hasDerivAt_const u _, fun _ v _ _ => hasDerivAt_const v _⟩
  m_cont := continuousOn_const
  hφ_u := fun u _ _ _ _ => hasDerivAt_const u _
  hφ_v := fun _ v _ _ => hasDerivAt_const v _
  r_centre := fun u _ => by simp
  m_centre := fun _ _ => rfl
  lam_pos := fun _ _ _ => by norm_num
  nu_neg := fun _ _ _ => by norm_num
  mu_lt := fun _ _ _ _ => by simp
  eq_lam := fun _ _ _ _ _ => by simp
  eq_nu := fun _ _ _ _ => by simp
  eq_m_u := fun u _ _ _ _ => (hasDerivAt_const u _).congr_deriv (by simp)
  eq_m_v := fun _ v _ _ => (hasDerivAt_const v _).congr_deriv (by simp)
  eq_φ := fun _ _ _ _ _ => by simp

/-- **the maximal development of the zero data is flat space on all of `Q`** -/
theorem zero_is_flat (S : Development) (H : S.IsMaximalOf (fun _ => 0)) :
    S.D = Q ∧ S.IngoingComplete ∧ ∀ u v, 1 ≤ u → u ≤ v →
      S.r u v = (v - u) / 2 ∧ S.m u v = 0 ∧ S.lam u v = 1 / 2 ∧ S.nu u v = -(1 / 2) ∧
      (u < v → S.φ u v = 0) := by
  have h1 : flat.Normalised := fun _ _ => rfl
  have h2 : ∀ v, 1 ≤ v → flat.P 1 v = zeroData.ψ v := fun _ _ => rfl
  have h3 : S.D = Q := Subset.antisymm S.D_sub (H.maximal flat h1 h2)
  refine ⟨h3, (S.ingoingComplete_iff).2 h3, fun u v hu huv => ?_⟩
  have h4 : (u, v) ∈ S.D := by rw [h3]; exact ⟨hu, huv⟩
  obtain ⟨b1, b2, b3, b4, -, -, -, -, -, -, -, -, -, -, b5⟩ :=
    all_fields zeroData H.normalised H.data h1 h2 h4 (show (u, v) ∈ flat.D from ⟨hu, huv⟩)
  exact ⟨b1, b2, b3, b4, b5⟩

/-- the maximal development is unique: two of them have the same domain and agree on it -/
theorem maximal_unique (d : Data) {S S' : Development} (H : S.IsMaximalOf d.ψ) (H' : S'.IsMaximalOf d.ψ) :
    S.D = S'.D ∧ ∀ u v, (u, v) ∈ S.D → S.r u v = S'.r u v ∧ S.m u v = S'.m u v ∧
      S.lam u v = S'.lam u v ∧ S.nu u v = S'.nu u v ∧ (u < v → S.φ u v = S'.φ u v) := by
  have hD : S.D = S'.D := Subset.antisymm (H'.maximal S H.normalised H.data)
    (H.maximal S' H'.normalised H'.data)
  refine ⟨hD, fun u v h => ?_⟩
  obtain ⟨b1, b2, b3, b4, -, -, -, -, -, -, -, -, -, -, b5⟩ :=
    all_fields d H.normalised H.data H'.normalised H'.data h (hD ▸ h)
  exact ⟨b1, b2, b3, b4, b5⟩

end Trapped

end ScalarCollapse
