import ScalarCollapse.Complete

/-!
# Check of the definitions: blow-up at infinity and scattering

Luk–Oh, Definition 3.12 and Definition 2.4 (2), (3) (with `R = ∞`), written with `φ`, `r`, `m` only
(derivatives are `deriv`, integrals are Lebesgue integrals in the plane, the values on the centre
and at infinity are limits), and the proof that they are equivalent to the definitions of the
project for every `C1Solution` (`blowsUp_iff`, `bvScat_iff`). This file and the other `Check` files
were written by the referee of `reviews/review46_lean_statement.md`, independently of the project.
-/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse.Check
open ScalarCollapse

def Dv (F : ℝ → ℝ → ℝ) (u v : ℝ) : ℝ := deriv (fun y => F u y) v
def Du (F : ℝ → ℝ → ℝ) (u v : ℝ) : ℝ := deriv (fun x => F x v) u

/-- the open region `1 < u < v` (it differs from `Q` by a null set) -/
def Om : Set (ℝ × ℝ) := {p | 1 < p.1 ∧ p.1 < p.2}

/-- integrand of (2) in Def. 3.12 -/
def G2 (φ r : ℝ → ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  Dv (Dv r) p.1 p.2 * Du φ p.1 p.2 - Du (Dv r) p.1 p.2 * Dv φ p.1 p.2
/-- `ν⁻¹ ∂_u (rφ)` -/
def be (φ r : ℝ → ℝ → ℝ) (u v : ℝ) : ℝ := (Du r u v)⁻¹ * Du (fun u v => r u v * φ u v) u v
/-- integrand of (3) in Def. 3.12 -/
def G3 (φ r : ℝ → ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  Du φ p.1 p.2 * Dv (be φ r) p.1 p.2 - Dv φ p.1 p.2 * Du (be φ r) p.1 p.2

/-- Luk-Oh, Def. 3.12, literally. -/
def BlowUpLit (φ r : ℝ → ℝ → ℝ) : Prop :=
  (∃ lamG : ℝ → ℝ, (∀ u, 1 ≤ u → Tendsto (fun v => Dv r u v) (𝓝[>] u) (𝓝 (lamG u))) ∧
    ¬ BddAbove ((fun u => (lamG u)⁻¹) '' Ici 1)) ∨
  (∫⁻ p in Om, ENNReal.ofReal |G2 φ r p| = ⊤) ∨ (∫⁻ p in Om, ENNReal.ofReal |G3 φ r p| = ⊤)

/-- Luk-Oh, Def. 2.4, (2) and (3) with `R = ∞`, literally. -/
def BVScatLit (φ r m : ℝ → ℝ → ℝ) : Prop :=
  (∃ M : ℝ → ℝ, (∀ᶠ u in atTop, Tendsto (fun v => m u v) atTop (𝓝 (M u))) ∧ Tendsto M atTop (𝓝 0)) ∧
  Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |Dv (Dv (fun u v => r u v * φ u v)) u v|) atTop (𝓝 0) ∧
  Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |Dv (fun u v => Real.log (Dv r u v)) u v|) atTop (𝓝 0)

lemma isOpen_Om : IsOpen Om := by
  have h1 : IsOpen {p : ℝ × ℝ | 1 < p.1} := isOpen_lt continuous_const continuous_fst
  have h2 : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
  exact h1.inter h2

lemma Om_sub_Q : Om ⊆ Q := fun _ hp => ⟨hp.1.le, hp.2.le⟩

variable (S : C1Solution)

lemma r_pos {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) : 0 < S.r u v := by
  have hc : ContinuousOn (fun y => S.r u y) (Icc u v) :=
    S.r_C1.cont.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => ⟨hu, hy.1⟩)
  have h := strictMonoOn_of_deriv_pos (convex_Icc u v) hc (fun y hy => by
    rw [interior_Icc] at hy
    rw [(S.r_C1.deriv_v u y hu hy.1).deriv]; exact S.lam_pos u y hu hy.1.le)
  have := h (left_mem_Icc.2 huv.le) (right_mem_Icc.2 huv.le) huv
  simpa [S.r_centre u hu] using this

lemma Dv_r {u v : ℝ} (hu : 1 ≤ u) (h : u < v) : Dv S.r u v = S.lam u v := (S.r_C1.deriv_v u v hu h).deriv
lemma Du_r {u v : ℝ} (hu : 1 < u) (h : u < v) : Du S.r u v = S.nu u v := (S.r_C1.deriv_u u v hu h).deriv
lemma Dv_rφ {u v : ℝ} (hu : 1 ≤ u) (h : u < v) : Dv (fun u v => S.r u v * S.φ u v) u v = S.P u v :=
  (S.rφ_C1.deriv_v u v hu h).deriv
lemma Du_rφ {u v : ℝ} (hu : 1 < u) (h : u < v) : Du (fun u v => S.r u v * S.φ u v) u v = S.W u v :=
  (S.rφ_C1.deriv_u u v hu h).deriv
lemma Dv_φ {u v : ℝ} (hu : 1 ≤ u) (h : u < v) : Dv S.φ u v = S.φ_v u v := (S.hφ_v u v hu h).deriv
lemma Du_φ {u v : ℝ} (hu : 1 < u) (h : u < v) : Du S.φ u v = S.φ_u u v := (S.hφ_u u v hu h).deriv

lemma Dv_congr {F G : ℝ → ℝ → ℝ} {u v : ℝ} (h : u < v) (hFG : ∀ y, u < y → F u y = G u y) : Dv F u v = Dv G u v :=
  Filter.EventuallyEq.deriv_eq (by filter_upwards [lt_mem_nhds h] with y hy using hFG y hy)
lemma Du_congr {F G : ℝ → ℝ → ℝ} {u v : ℝ} (h1 : 1 < u) (h : u < v) (hFG : ∀ x, 1 < x → x < v → F x v = G x v) :
    Du F u v = Du G u v :=
  Filter.EventuallyEq.deriv_eq (by filter_upwards [lt_mem_nhds h1, gt_mem_nhds h] with x hx hx' using hFG x hx hx')

lemma DvDv_r {u v : ℝ} (hu : 1 ≤ u) (h : u < v) : Dv (Dv S.r) u v = S.lam_v u v :=
  (Dv_congr h (fun _ hy => Dv_r S hu hy)).trans (S.lam_C1.deriv_v u v hu h).deriv
lemma DuDv_r {u v : ℝ} (hu : 1 < u) (h : u < v) : Du (Dv S.r) u v = S.lam_u u v :=
  (Du_congr hu h (fun _ hx hx' => Dv_r S hx.le hx')).trans (S.lam_C1.deriv_u u v hu h).deriv
lemma DvDv_rφ {u v : ℝ} (hu : 1 ≤ u) (h : u < v) : Dv (Dv (fun u v => S.r u v * S.φ u v)) u v = S.P_v u v :=
  (Dv_congr h (fun _ hy => Dv_rφ S hu hy)).trans (S.P_C1.deriv_v u v hu h).deriv
lemma Dv_log {u v : ℝ} (hu : 1 ≤ u) (h : u < v) :
    Dv (fun u v => Real.log (Dv S.r u v)) u v = S.lam_v u v / S.lam u v :=
  (Dv_congr (G := fun u v => Real.log (S.lam u v)) h (fun y hy => by rw [Dv_r S hu hy])).trans
    ((S.lam_C1.deriv_v u v hu h).log (S.lam_pos u v hu h.le).ne').deriv
lemma be_eq {u v : ℝ} (hu : 1 < u) (h : u < v) : be S.φ S.r u v = (S.nu u v)⁻¹ * S.W u v := by
  unfold be; rw [Du_r S hu h, Du_rφ S hu h]

/-- the integrands of the project are the literal ones on `1 < u < v` -/
lemma G2_eq {u v : ℝ} (hu : 1 < u) (h : u < v) :
    G2 S.φ S.r (u, v) = S.lam_v u v * S.φ_u u v - S.lam_u u v * S.φ_v u v := by
  simp only [G2]; rw [DvDv_r S hu.le h, DuDv_r S hu h, Du_φ S hu h, Dv_φ S hu.le h]
lemma G3_eq {u v : ℝ} (hu : 1 < u) (h : u < v) :
    G3 S.φ S.r (u, v) = S.φ_u u v * deriv (fun y => (S.nu u y)⁻¹ * S.W u y) v -
      S.φ_v u v * deriv (fun x => (S.nu x v)⁻¹ * S.W x v) u := by
  simp only [G3]; rw [Du_φ S hu h, Dv_φ S hu.le h]
  rw [show Dv (be S.φ S.r) u v = deriv (fun y => (S.nu u y)⁻¹ * S.W u y) v from
      Dv_congr (G := fun u v => (S.nu u v)⁻¹ * S.W u v) h (fun y hy => be_eq S hu hy),
    show Du (be S.φ S.r) u v = deriv (fun x => (S.nu x v)⁻¹ * S.W x v) u from
      Du_congr (G := fun u v => (S.nu u v)⁻¹ * S.W u v) hu h (fun x hx hx' => be_eq S hx hx')]

/-! continuity (so: measurability) of the integrands -/
lemma φ_cont : ContinuousOn (fun p : ℝ × ℝ => S.φ p.1 p.2) Om := by
  have h : ContinuousOn (fun p : ℝ × ℝ => (S.r p.1 p.2 * S.φ p.1 p.2) / S.r p.1 p.2) Om :=
    (S.rφ_C1.cont.mono Om_sub_Q).div (S.r_C1.cont.mono Om_sub_Q) (fun p hp => (r_pos S hp.1.le hp.2).ne')
  exact h.congr (fun p hp => (mul_div_cancel_left₀ _ (r_pos S hp.1.le hp.2).ne').symm)
lemma φ_u_eq {u v : ℝ} (hu : 1 < u) (h : u < v) : S.φ_u u v = (S.W u v - S.nu u v * S.φ u v) / S.r u v := by
  have h1 := ((S.r_C1.deriv_u u v hu h).mul (S.hφ_u u v hu h)).unique (S.rφ_C1.deriv_u u v hu h)
  rw [eq_div_iff (r_pos S hu.le h).ne', ← h1]; ring
lemma φ_v_eq {u v : ℝ} (hu : 1 ≤ u) (h : u < v) : S.φ_v u v = (S.P u v - S.lam u v * S.φ u v) / S.r u v := by
  have h1 := ((S.r_C1.deriv_v u v hu h).mul (S.hφ_v u v hu h)).unique (S.rφ_C1.deriv_v u v hu h)
  rw [eq_div_iff (r_pos S hu h).ne', ← h1]; ring
lemma φ_u_cont : ContinuousOn (fun p : ℝ × ℝ => S.φ_u p.1 p.2) Om := by
  refine ContinuousOn.congr (((S.rφ_C1.cont_u.mono Om_sub_Q).sub ((S.r_C1.cont_u.mono Om_sub_Q).mul (φ_cont S))).div
    (S.r_C1.cont.mono Om_sub_Q) (fun p hp => (r_pos S hp.1.le hp.2).ne')) (fun p hp => φ_u_eq S hp.1 hp.2)
lemma φ_v_cont : ContinuousOn (fun p : ℝ × ℝ => S.φ_v p.1 p.2) Om := by
  refine ContinuousOn.congr (((S.rφ_C1.cont_v.mono Om_sub_Q).sub ((S.r_C1.cont_v.mono Om_sub_Q).mul (φ_cont S))).div
    (S.r_C1.cont.mono Om_sub_Q) (fun p hp => (r_pos S hp.1.le hp.2).ne')) (fun p hp => φ_v_eq S hp.1.le hp.2)

lemma G2_cont : ContinuousOn (G2 S.φ S.r) Om :=
  (((S.lam_C1.cont_v.mono Om_sub_Q).mul (φ_u_cont S)).sub ((S.lam_C1.cont_u.mono Om_sub_Q).mul (φ_v_cont S))).congr
    (fun p hp => G2_eq S hp.1 hp.2)

lemma dbe_v {u v : ℝ} (hu : 1 < u) (h : u < v) : deriv (fun y => (S.nu u y)⁻¹ * S.W u y) v =
    -S.nu_v u v / S.nu u v ^ 2 * S.W u v + (S.nu u v)⁻¹ * S.W_v u v :=
  (((S.nu_C1.deriv_v u v hu.le h).fun_inv (S.nu_neg u v hu.le h.le).ne).mul (S.W_C1.deriv_v u v hu.le h)).deriv
lemma dbe_u {u v : ℝ} (hu : 1 < u) (h : u < v) : deriv (fun x => (S.nu x v)⁻¹ * S.W x v) u =
    -S.nu_u u v / S.nu u v ^ 2 * S.W u v + (S.nu u v)⁻¹ * S.W_u u v :=
  (((S.nu_C1.deriv_u u v hu h).fun_inv (S.nu_neg u v hu.le h.le).ne).mul (S.W_C1.deriv_u u v hu h)).deriv

lemma G3_cont : ContinuousOn (G3 S.φ S.r) Om := by
  have hn : ∀ p ∈ Om, S.nu p.1 p.2 ≠ 0 := fun p hp => (S.nu_neg p.1 p.2 hp.1.le hp.2.le).ne
  have hn2 : ∀ p ∈ Om, S.nu p.1 p.2 ^ 2 ≠ 0 := fun p hp => pow_ne_zero 2 (hn p hp)
  have cn := S.nu_C1.cont.mono Om_sub_Q
  have cW := S.W_C1.cont.mono Om_sub_Q
  have c1 := (((S.nu_C1.cont_v.mono Om_sub_Q).neg.div (cn.pow 2) hn2).mul cW).add
    ((cn.inv₀ hn).mul (S.W_C1.cont_v.mono Om_sub_Q))
  have c2 := (((S.nu_C1.cont_u.mono Om_sub_Q).neg.div (cn.pow 2) hn2).mul cW).add
    ((cn.inv₀ hn).mul (S.W_C1.cont_u.mono Om_sub_Q))
  refine (((φ_u_cont S).mul c1).sub ((φ_v_cont S).mul c2)).congr (fun p hp => ?_)
  rw [show p = (p.1, p.2) from rfl, G3_eq S hp.1 hp.2, dbe_v S hp.1 hp.2, dbe_u S hp.1 hp.2]
  rfl

/-- plane integral over `1<u<v` = iterated integral in the order `dv du`, for a function continuous there -/
lemma plane_eq_iterated {G : ℝ × ℝ → ℝ} (hG : ContinuousOn G Om) :
    ∫⁻ p in Om, ENNReal.ofReal |G p| = ∫⁻ u in Ioi (1:ℝ), ∫⁻ v in Ioi u, ENNReal.ofReal |G (u, v)| := by
  have hm : AEMeasurable (fun p => ENNReal.ofReal |G p|) (volume.restrict Om) :=
    ((hG.abs).aemeasurable isOpen_Om.measurableSet).ennreal_ofReal
  rw [← lintegral_indicator isOpen_Om.measurableSet, Measure.volume_eq_prod, lintegral_prod]
  · rw [← lintegral_indicator measurableSet_Ioi]
    refine lintegral_congr (fun u => ?_)
    by_cases hu : u ∈ Ioi (1:ℝ)
    · rw [indicator_of_mem hu, ← lintegral_indicator measurableSet_Ioi]
      refine lintegral_congr (fun v => ?_)
      by_cases hv : v ∈ Ioi u
      · rw [indicator_of_mem hv, indicator_of_mem (show (u, v) ∈ Om from ⟨hu, hv⟩)]
      · rw [indicator_of_notMem hv, indicator_of_notMem (fun h : (u, v) ∈ Om => hv h.2)]
    · rw [indicator_of_notMem hu]
      refine (lintegral_congr (fun v => ?_)).trans lintegral_zero
      exact indicator_of_notMem (fun h : (u, v) ∈ Om => hu h.1) _
  · rw [← Measure.volume_eq_prod]
    exact (aemeasurable_indicator_iff isOpen_Om.measurableSet).2 hm

lemma lam_limit {u : ℝ} (hu : 1 ≤ u) : Tendsto (fun v => Dv S.r u v) (𝓝[>] u) (𝓝 (S.lam u u)) := by
  have h1 : ContinuousWithinAt (fun v => S.lam u v) (Ici u) u :=
    (S.lam_C1.cont (u, u) ⟨hu, le_rfl⟩).comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
      (by fun_prop) (fun y hy => ⟨hu, hy⟩)
  refine (h1.tendsto.mono_left (nhdsWithin_mono _ Ioi_subset_Ici_self)).congr' ?_
  filter_upwards [self_mem_nhdsWithin] with v hv using (Dv_r S hu hv).symm

/-- (d): the definition of the project is Luk-Oh's Def. 3.12. -/
theorem blowsUp_iff : S.BlowsUpAtInfinity ↔ BlowUpLit S.φ S.r := by
  unfold C1Solution.BlowsUpAtInfinity BlowUpLit
  refine or_congr ?_ (or_congr ?_ ?_)
  · have key : (∃ Λ : ℝ, ∀ u, 1 ≤ u → (S.lam u u)⁻¹ ≤ Λ) ↔ BddAbove ((fun u => (S.lam u u)⁻¹) '' Ici 1) :=
      ⟨fun ⟨Λ, h⟩ => ⟨Λ, by rintro _ ⟨u, hu, rfl⟩; exact h u hu⟩, fun ⟨Λ, h⟩ => ⟨Λ, fun u hu => h ⟨u, hu, rfl⟩⟩⟩
    rw [key]
    constructor
    · intro h; exact ⟨fun u => S.lam u u, fun u hu => lam_limit S hu, h⟩
    · rintro ⟨L, hL, h⟩ hb
      apply h
      have : EqOn (fun u => (L u)⁻¹) (fun u => (S.lam u u)⁻¹) (Ici 1) := fun u hu => by
        simp only [tendsto_nhds_unique (hL u hu) (lam_limit S hu)]
      rwa [this.image_eq]
  · rw [plane_eq_iterated (G2_cont S)]
    rw [show (∫⁻ u in Ioi (1:ℝ), ∫⁻ v in Ioi u, ENNReal.ofReal |G2 S.φ S.r (u, v)|) = _ from
      setLIntegral_congr_fun measurableSet_Ioi (fun u hu => setLIntegral_congr_fun measurableSet_Ioi
        (fun v hv => by rw [G2_eq S hu hv]))]
  · rw [plane_eq_iterated (G3_cont S)]
    rw [show (∫⁻ u in Ioi (1:ℝ), ∫⁻ v in Ioi u, ENNReal.ofReal |G3 S.φ S.r (u, v)|) = _ from
      setLIntegral_congr_fun measurableSet_Ioi (fun u hu => setLIntegral_congr_fun measurableSet_Ioi
        (fun v hv => by rw [G3_eq S hu hv]))]

/-! the mass -/
lemma m_mono {u : ℝ} (hu : 1 ≤ u) : MonotoneOn (fun v => S.m u v) (Ici u) := by
  have hc : ContinuousOn (fun y => S.m u y) (Ici u) :=
    S.m_cont.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => ⟨hu, hy⟩)
  refine monotoneOn_of_deriv_nonneg (convex_Ici u) hc ?_ ?_
  · intro y hy; rw [interior_Ici] at hy
    exact (S.eq_m_v u y hu hy).differentiableAt.differentiableWithinAt
  · intro y hy; rw [interior_Ici] at hy
    rw [(S.eq_m_v u y hu hy).deriv]
    have h1 := S.mu_lt u y hu hy
    have h2 := S.lam_pos u y hu (le_of_lt hy)
    have h3 : 0 ≤ 1 - 2 * S.m u y / S.r u y := by linarith
    positivity

lemma m_nonneg {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) : 0 ≤ S.m u v := by
  have := m_mono S hu (mem_Ici.2 le_rfl) (mem_Ici.2 huv) huv
  simpa [S.m_centre u hu] using this

/-- (e): the definition of the project is Luk-Oh's Def. 2.4 (2), (3) with `R = ∞`. -/
theorem bvScat_iff : S.GloballyBVScattering ↔ BVScatLit S.φ S.r S.m := by
  unfold C1Solution.GloballyBVScattering BVScatLit
  refine and_congr ?_ (and_congr ?_ ?_)
  · constructor
    · intro h
      obtain ⟨U1, h1⟩ := h 1 one_pos
      have hU1 : 1 ≤ U1 := (h1 U1 (U1 + 1) le_rfl (by linarith)).1
      -- the Bondi mass
      have hlim : ∀ u, U1 ≤ u → ∃ Mu, Tendsto (fun v => S.m u v) atTop (𝓝 Mu) ∧ ∀ v, u ≤ v → S.m u v ≤ Mu := by
        intro u hu
        have hu1 : 1 ≤ u := hU1.trans hu
        have hmono : Monotone (fun v => S.m u (max u v)) := fun a b hab =>
          m_mono S hu1 (mem_Ici.2 (le_max_left _ _)) (mem_Ici.2 (le_max_left _ _)) (max_le_max le_rfl hab)
        have hb : BddAbove (range (fun v => S.m u (max u v))) := by
          refine ⟨1, ?_⟩; rintro _ ⟨v, rfl⟩
          rcases (le_max_left u v).eq_or_lt with he | hl
          · simp only [← he, S.m_centre u hu1]; exact zero_le_one
          · exact (h1 u _ hu hl).2
        refine ⟨_, (tendsto_atTop_ciSup hmono hb).congr' ?_, fun v hv => ?_⟩
        · filter_upwards [eventually_ge_atTop u] with v hv
          rw [max_eq_right hv]
        · have := le_ciSup hb v
          simpa [max_eq_right hv] using this
      choose! M hM hM' using hlim
      refine ⟨M, ?_, ?_⟩
      · filter_upwards [eventually_ge_atTop U1] with u hu using hM u hu
      · rw [Metric.tendsto_atTop]
        intro ε hε
        obtain ⟨U2, h2⟩ := h (ε / 2) (half_pos hε)
        refine ⟨max U1 U2, fun u hu => ?_⟩
        have hu1 : U1 ≤ u := (le_max_left _ _).trans hu
        have hu2 : U2 ≤ u := (le_max_right _ _).trans hu
        have a1 : M u ≤ ε / 2 := le_of_tendsto (hM u hu1) (by
          filter_upwards [eventually_gt_atTop u] with v hv using (h2 u v hu2 hv).2)
        have a2 : 0 ≤ M u := (m_nonneg S (hU1.trans hu1) le_rfl).trans (hM' u hu1 u le_rfl)
        rw [Real.dist_eq, sub_zero, abs_of_nonneg a2]; linarith
    · rintro ⟨M, hM, h0⟩ ε hε
      have h1 := h0.eventually (gt_mem_nhds hε)
      obtain ⟨U, hU⟩ := eventually_atTop.1 ((hM.and h1).and (eventually_ge_atTop (1:ℝ)))
      refine ⟨U, fun u v hu huv => ?_⟩
      obtain ⟨⟨a1, a2⟩, a3⟩ := hU u hu
      refine ⟨a3, le_trans ?_ a2.le⟩
      refine ge_of_tendsto a1 ?_
      filter_upwards [eventually_ge_atTop v] with w hw
      exact m_mono S a3 (mem_Ici.2 huv.le) (mem_Ici.2 (huv.le.trans hw)) hw
  · refine tendsto_congr' ?_
    filter_upwards [eventually_ge_atTop (1:ℝ)] with u hu
    exact setLIntegral_congr_fun measurableSet_Ioi (fun v hv => by rw [DvDv_rφ S hu hv])
  · refine tendsto_congr' ?_
    filter_upwards [eventually_ge_atTop (1:ℝ)] with u hu
    exact setLIntegral_congr_fun measurableSet_Ioi (fun v hv => by rw [Dv_log S hu hv])

end ScalarCollapse.Check
