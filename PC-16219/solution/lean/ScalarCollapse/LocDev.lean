import ScalarCollapse.LocU3
import ScalarCollapse.LocMass
import ScalarCollapse.LocDomain

/-!
# The maximal development of `C¹` data on the initial cone
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

private lemma big {d : Data} {u v : ℝ} (h : (u, v) ∈ Dom d.dψ) :
    ∃ U V, u < U ∧ v < V ∧ RSol d.dψ U V (lD d.dψ) (aD d.dψ) := by
  obtain ⟨U, V, h1, h2, h3⟩ := Dom_bigger d.dcont h
  exact ⟨U, V, h1, h2, rsol_D h3⟩

private lemma mem_self {d : Data} {u v : ℝ} (h : (u, v) ∈ Dom d.dψ) : (u, v) ∈ QQ u v :=
  ⟨(Dom_sub h).1, le_rfl, (Dom_sub h).2, le_rfl⟩

private lemma mkC1 {d : Data} {F Fu Fv : ℝ → ℝ → ℝ}
    (h1 : ∀ U V, RSol d.dψ U V (lD d.dψ) (aD d.dψ) → CQ F U V)
    (h2 : ∀ U V, RSol d.dψ U V (lD d.dψ) (aD d.dψ) → CQ Fu U V)
    (h3 : ∀ U V, RSol d.dψ U V (lD d.dψ) (aD d.dψ) → CQ Fv U V)
    (h4 : ∀ U V u v, RSol d.dψ U V (lD d.dψ) (aD d.dψ) → 1 < u → u < U → u < v → v ≤ V →
      HasDerivAt (fun x => F x v) (Fu u v) u)
    (h5 : ∀ U V u v, RSol d.dψ U V (lD d.dψ) (aD d.dψ) → 1 ≤ u → u ≤ U → u < v → v < V →
      HasDerivAt (fun y => F u y) (Fv u v) v) : C1On (Dom d.dψ) F Fu Fv where
  cont := contOn_of_CQ Dom_sub (Dom_open d.dcont) (fun u v h => h1 u v (rsol_D h))
  cont_u := contOn_of_CQ Dom_sub (Dom_open d.dcont) (fun u v h => h2 u v (rsol_D h))
  cont_v := contOn_of_CQ Dom_sub (Dom_open d.dcont) (fun u v h => h3 u v (rsol_D h))
  deriv_u := fun u v h hu huv => by
    obtain ⟨U, V, a1, a2, H⟩ := big h
    exact h4 U V u v H hu a1 huv a2.le
  deriv_v := fun u v h huv => by
    obtain ⟨U, V, a1, a2, H⟩ := big h
    exact h5 U V u v H (Dom_sub h).1 a1.le huv a2

private lemma cq_mul {F G : ℝ → ℝ → ℝ} {U V : ℝ} (hF : CQ F U V) (hG : CQ G U V) :
    CQ (fun u v => F u v * G u v) U V := ContinuousOn.mul hF hG

private lemma cq_add {F G : ℝ → ℝ → ℝ} {U V : ℝ} (hF : CQ F U V) (hG : CQ G U V) :
    CQ (fun u v => F u v + G u v) U V := ContinuousOn.add hF hG

/-- `∂_u λ = μ/((1-μ) r) λ ν` -/
private lemma q_mul {d : Data} {u v : ℝ} (h : (u, v) ∈ Dom d.dψ) (huv : u < v) :
    lu (lD d.dψ) (aD d.dψ) u v = (2 * mm (lD d.dψ) (aD d.dψ) u v / rr (lD d.dψ) u v) /
      ((1 - 2 * mm (lD d.dψ) (aD d.dψ) u v / rr (lD d.dψ) u v) * rr (lD d.dψ) u v) *
      lD d.dψ u v * nn (lD d.dψ) (aD d.dψ) u v := by
  have H := (rsol_D h).toAdm
  have h2 : bb (lD d.dψ) (aD d.dψ) u v ≠ 0 := (one_pos.trans_le (H.bb_ge_one (mem_self h))).ne'
  rw [H.q_eq (mem_self h) huv]
  unfold lu nn
  field_simp

/-- The maximal development of the data `d`. -/
def dev (d : Data) : Development where
  D := Dom d.dψ
  D_sub := Dom_sub
  D_init := fun _ hv => Dom_init d.dcont hv
  D_past := fun _ _ _ _ h h1 h2 h3 h4 => Dom_past h h1 h2 h3 h4
  D_open := Dom_open d.dcont
  φ := ph (lD d.dψ) (aD d.dψ) d.ψ
  r := rr (lD d.dψ)
  m := mm (lD d.dψ) (aD d.dψ)
  lam := lD d.dψ
  nu := nn (lD d.dψ) (aD d.dψ)
  P := fun u v => lD d.dψ u v * al (lD d.dψ) (aD d.dψ) d.ψ u v
  W := WW (lD d.dψ) (aD d.dψ) d.ψ
  lam_u := lu (lD d.dψ) (aD d.dψ)
  lam_v := lv (lD d.dψ) (aD d.dψ)
  nu_u := nu (lD d.dψ) (aD d.dψ) d.ψ
  nu_v := lu (lD d.dψ) (aD d.dψ)
  P_u := fun u v => lu (lD d.dψ) (aD d.dψ) u v * ph (lD d.dψ) (aD d.dψ) d.ψ u v
  P_v := fun u v => lv (lD d.dψ) (aD d.dψ) u v * al (lD d.dψ) (aD d.dψ) d.ψ u v +
    lD d.dψ u v * (lD d.dψ u v * aD d.dψ u v)
  W_u := Wu (lD d.dψ) (aD d.dψ) d.ψ
  W_v := fun u v => lu (lD d.dψ) (aD d.dψ) u v * ph (lD d.dψ) (aD d.dψ) d.ψ u v
  φ_u := fun u v => BB (lD d.dψ) (aD d.dψ) d.ψ u v / rr (lD d.dψ) u v
  φ_v := fun u v => lD d.dψ u v * tt (lD d.dψ) (aD d.dψ) u v / rr (lD d.dψ) u v
  r_C1 := mkC1 (fun _ _ H => H.toAdm.cont_rr) (fun _ _ H => H.toAdm.cont_nn) (fun _ _ H => H.cont_l)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.rr_u h1 h2 h3 h4)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.toAdm.rr_v h1 h2 h3 h4)
  lam_C1 := mkC1 (fun _ _ H => H.cont_l) (fun _ _ H => H.toAdm.cont_lu) (fun _ _ H => H.cont_lv)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.l_u h1 h2 h3 h4)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.l_v h1 h2 h3 h4)
  nu_C1 := mkC1 (fun _ _ H => H.toAdm.cont_nn) (fun _ _ H => H.cont_nu) (fun _ _ H => H.toAdm.cont_lu)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.nn_u h1 h2 h3 h4)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.toAdm.nn_v h1 h2 h3 h4)
  rφ_C1 := mkC1 (fun _ _ H => cq_mul H.toAdm.cont_rr H.cont_ph) (fun _ _ H => H.cont_WW)
    (fun _ _ H => cq_mul H.cont_l H.cont_al)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.rph_u h1 h2 h3 h4)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.rph_v h1 h2 h3 h4)
  P_C1 := mkC1 (fun _ _ H => cq_mul H.cont_l H.cont_al) (fun _ _ H => cq_mul H.toAdm.cont_lu H.cont_ph)
    (fun _ _ H => cq_add (cq_mul H.cont_lv H.cont_al)
      (cq_mul H.cont_l (cq_mul H.cont_l H.cont_a)))
    (fun _ _ _ _ H h1 h2 h3 h4 => H.lal_u h1 h2 h3 h4)
    (fun _ _ _ _ H h1 h2 h3 h4 => (H.l_v h1 h2 h3 h4).mul (H.al_v h1 h2 h3 h4))
  W_C1 := mkC1 (fun _ _ H => H.cont_WW) (fun _ _ H => H.cont_Wu)
    (fun _ _ H => cq_mul H.toAdm.cont_lu H.cont_ph)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.WW_u h1 h2 h3 h4)
    (fun _ _ _ _ H h1 h2 h3 h4 => H.WW_v h1 h2 h3 h4)
  m_cont := contOn_of_CQ Dom_sub (Dom_open d.dcont) (fun _ _ h => (rsol_D h).toAdm.cont_mm)
  hφ_u := fun u v h hu huv => by
    obtain ⟨U, V, a1, a2, H⟩ := big h
    exact H.ph_u hu a1 huv a2.le
  hφ_v := fun u v h huv => by
    obtain ⟨U, V, a1, a2, H⟩ := big h
    exact H.ph_v (Dom_sub h).1 a1.le huv a2
  r_centre := fun u _ => rr_diag _ u
  m_centre := fun u _ => mm_diag _ _ u
  lam_pos := fun u v h => (rsol_D h).pos u v (mem_self h)
  nu_neg := fun u v h => (rsol_D h).toAdm.nn_neg (mem_self h)
  mu_lt := fun u v h huv => by
    have H := (rsol_D h).toAdm
    have h1 := H.one_sub (mem_self h) huv
    have h2 : 0 < bb (lD d.dψ) (aD d.dψ) u v := one_pos.trans_le (H.bb_ge_one (mem_self h))
    have h3 : 0 < gg (lD d.dψ) (aD d.dψ) u v := one_pos.trans_le (H.gg_ge_one (mem_self h))
    have h4 := div_pos h2 h3
    linarith
  eq_lam := fun u v h _ huv => q_mul h huv
  eq_nu := fun u v h huv => q_mul h huv
  eq_m_u := fun u v h hu huv => by
    obtain ⟨U, V, a1, a2, H⟩ := big h
    refine (H.mm_u hu a1 huv a2.le).congr_deriv ?_
    have h1 := (rsol_D h).toAdm.rr_pos (mem_self h) huv
    have h2 := (rsol_D h).toAdm.nn_neg (mem_self h)
    rw [H.mu_eq hu a1 huv a2.le, (rsol_D h).toAdm.one_sub (mem_self h) huv, div_pow]
    have h3 := h1.ne'
    have h4 := h2.ne
    field_simp
  eq_m_v := fun u v h huv => by
    obtain ⟨U, V, a1, a2, H⟩ := big h
    refine (H.toAdm.mm_v (Dom_sub h).1 a1.le huv a2).congr_deriv ?_
    have h1 := (rsol_D h).toAdm.rr_pos (mem_self h) huv
    have h2 := (rsol_D h).pos u v (mem_self h)
    rw [(rsol_D h).toAdm.one_sub (mem_self h) huv, div_pow]
    have h3 := h1.ne'
    have h4 := h2.ne'
    field_simp
  eq_φ := fun u v h _ huv => by rw [q_mul h huv]

variable (d : Data)

lemma dev_normalised : (dev d).Normalised := by
  intro v hv
  have h := Dom_init d.dcont hv
  have h1 := (rsol_D h).int_l 1 v (mem_self h)
  rw [intervalIntegral.integral_same, add_zero] at h1
  exact h1

lemma dev_data {v : ℝ} (hv : 1 ≤ v) : (dev d).P 1 v = d.ψ v := by
  have h1 : lD d.dψ 1 v = 1 / 2 := dev_normalised d v hv
  change lD d.dψ 1 v * al (lD d.dψ) (aD d.dψ) d.ψ 1 v = d.ψ v
  unfold al
  rw [intervalIntegral.integral_same, h1]
  ring

lemma dev_a {u v : ℝ} (h : (u, v) ∈ Dom d.dψ) : (dev d).a u v = aD d.dψ u v := by
  have h1 : lD d.dψ u v ≠ 0 := ((rsol_D h).pos u v (mem_self h)).ne'
  change ((lv (lD d.dψ) (aD d.dψ) u v * al (lD d.dψ) (aD d.dψ) d.ψ u v +
    lD d.dψ u v * (lD d.dψ u v * aD d.dψ u v)) * lD d.dψ u v -
    lD d.dψ u v * al (lD d.dψ) (aD d.dψ) d.ψ u v * lv (lD d.dψ) (aD d.dψ) u v) /
      lD d.dψ u v ^ 3 = aD d.dψ u v
  field_simp
  ring

end Loc
end ScalarCollapse
