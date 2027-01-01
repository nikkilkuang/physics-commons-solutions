import ScalarCollapse.LocStab
import ScalarCollapse.LocV

/-!
# Every development of the data is a solution of the system for `(l, a)`
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

variable {S : Development} {d : Data}

/-! ### Auxiliary lemmas -/

namespace LocUnique

variable {F : ℝ → ℝ → ℝ} {u v : ℝ}

/-- A function with derivative `0` in the open interval has the same value at both ends. -/
private lemma const_of_deriv {F F' : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b)
    (hc : ContinuousOn F (Icc a b)) (hd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x)
    (h0 : ∀ x ∈ Ioo a b, F' x = 0) : F b = F a :=
  le_antisymm (le_of_deriv_nonpos hab hc hd (fun x hx => (h0 x hx).le))
    (le_of_deriv_nonneg hab hc hd (fun x hx => (h0 x hx).ge))

/-- The past of a point of the domain is in the domain. -/
private lemma QQ_sub (h : (u, v) ∈ S.D) : QQ u v ⊆ S.D := fun p hp =>
  S.D_past u v p.1 p.2 h hp.1 hp.2.1 hp.2.2.1 hp.2.2.2

/-- `λ` and `∂_r α` are admissible on the past of a point of the domain. -/
private lemma adm (h : (u, v) ∈ S.D) : Adm u v S.lam S.a where
  one_le := (S.D_sub h).1
  le := (S.D_sub h).2
  cont_l := S.lam_C1.cont.mono (QQ_sub h)
  cont_a := (DomOfDev.cont_a S).mono (QQ_sub h)
  pos := fun x y hxy => S.lam_pos x y (QQ_sub h hxy)

private lemma self_mem (h : (u, v) ∈ S.D) : (u, v) ∈ QQ u v :=
  ⟨(S.D_sub h).1, le_rfl, (S.D_sub h).2, le_rfl⟩

/-- Continuity along the last cone. -/
private lemma cone (hu : 1 ≤ u) (hF : CQ F u v) : ContinuousOn (fun y => F u y) (Icc u v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hy => ⟨hu, le_rfl, hy.1, hy.2⟩)

/-- Continuity along the last ingoing ray. -/
private lemma ray (huv : u ≤ v) (hF : CQ F u v) : ContinuousOn (fun x => F x v) (Icc 1 u) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn
    (fun _ hx => ⟨hx.1, hx.2, hx.2.trans huv, le_rfl⟩)

/-! #### The functionals on a cone -/

/-- `r = ∫ λ` -/
private lemma r_eq (h : (u, v) ∈ S.D) : S.r u v = rr S.lam u v := by
  have h1 : ∫ y in u..v, S.lam u y = S.r u v - S.r u u :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le (DomOfDev.le_of_mem S h)
      (DomOfDev.contOn_v S.r_C1.cont h)
      (fun y hy => S.r_C1.deriv_v u y (DomOfDev.mem_v S h hy.1.le hy.2.le) hy.1)
      ((DomOfDev.contOn_v S.lam_C1.cont h).intervalIntegrable_of_Icc (DomOfDev.le_of_mem S h))
  rw [S.r_centre u (DomOfDev.mem_diag S h), sub_zero] at h1
  exact h1.symm

/-- `r θ = ∫ r a λ` -/
private lemma th_eq (h : (u, v) ∈ S.D) : DomOfDev.th S u v = tt S.lam S.a u v := by
  have hle : u ≤ v := DomOfDev.le_of_mem S h
  rcases hle.eq_or_lt with h' | huv
  · subst h'
    rw [DomOfDev.th_diag, tt_diag]
  have h1 : ∫ y in u..v, S.lam u y * (S.r u y * S.a u y) =
      S.r u v * DomOfDev.th S u v - S.r u u * DomOfDev.th S u u :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le
      (f := fun y => S.r u y * DomOfDev.th S u y) hle
      ((DomOfDev.contOn_v S.r_C1.cont h).mul (DomOfDev.contOn_v (DomOfDev.cont_th S) h))
      (fun y hy => (DomOfDev.dsol S).rth_v (DomOfDev.mem_v S h hy.1.le hy.2.le) hy.1)
      (((DomOfDev.contOn_v S.lam_C1.cont h).mul ((DomOfDev.contOn_v S.r_C1.cont h).mul
        (DomOfDev.contOn_v (DomOfDev.cont_a S) h))).intervalIntegrable_of_Icc hle)
  have h2 : ∫ y in u..v, sR (S.lam u) u y * S.a u y * S.lam u y =
      ∫ y in u..v, S.lam u y * (S.r u y * S.a u y) := by
    refine intervalIntegral.integral_congr (fun y hy => ?_)
    rw [uIcc_of_le hle] at hy
    have h3 : S.r u y = sR (S.lam u) u y := r_eq (DomOfDev.mem_v S h hy.1 hy.2)
    simp only [h3]
    ring
  have hr : S.r u v ≠ 0 := (DomOfDev.r_pos S h huv).ne'
  have h3 : S.r u v = sR (S.lam u) u v := r_eq h
  unfold tt sT
  rw [h2, h1, ← h3, DomOfDev.th_diag, mul_zero, sub_zero, mul_div_cancel_left₀ _ hr]

/-- `(r - 2m) g = r ḡ` -/
private lemma key (h : (u, v) ∈ S.D) :
    (S.r u v - 2 * S.m u v) * gg S.lam S.a u v = S.r u v * bb S.lam S.a u v := by
  have hu : 1 ≤ u := DomOfDev.one_le S h
  have hle : u ≤ v := DomOfDev.le_of_mem S h
  have H := adm h
  have hr := DomOfDev.contOn_v S.r_C1.cont h
  have hm := DomOfDev.contOn_v S.m_cont h
  have hc : ContinuousOn (fun y => (S.r u y - 2 * S.m u y) * gg S.lam S.a u y -
      S.r u y * bb S.lam S.a u y) (Icc u v) :=
    ((hr.sub (continuousOn_const.mul hm)).mul (cone hu H.cont_gg)).sub (hr.mul (cone hu H.cont_bb))
  have h1 := const_of_deriv hle hc
    (F' := fun y => (S.lam u y - 2 * (1 / 2 * DomOfDev.f S u y * S.lam u y *
      DomOfDev.th S u y ^ 2)) * gg S.lam S.a u y + (S.r u y - 2 * S.m u y) *
      (gg S.lam S.a u y * tt S.lam S.a u y ^ 2 * S.lam u y / rr S.lam u y) -
      (S.lam u y * bb S.lam S.a u y + S.r u y * (hh S.lam S.a u y * S.lam u y)))
    (fun y hy => by
      have hD := DomOfDev.mem_v S h hy.1.le hy.2.le
      have d1 := S.r_C1.deriv_v u y hD hy.1
      have d2 := DomOfDev.m_v S hD hy.1
      have d3 := H.gg_v hu le_rfl hy.1 hy.2
      have d4 := H.bb_v hu le_rfl hy.1 hy.2
      exact ((d1.sub (d2.const_mul 2)).mul d3).sub (d1.mul d4))
    (fun y hy => by
      have hD := DomOfDev.mem_v S h hy.1.le hy.2.le
      have e1 := H.rr_hh ⟨hu, le_rfl, hy.1.le, hy.2.le⟩
      have hr0 := (DomOfDev.r_pos S hD hy.1).ne'
      rw [← r_eq hD] at e1 ⊢
      rw [← th_eq hD]
      unfold DomOfDev.f fOf
      have e2 : bb S.lam S.a u y = gg S.lam S.a u y - S.r u y * hh S.lam S.a u y := by
        linarith
      rw [e2]
      field_simp
      ring)
  simp only [S.r_centre u (DomOfDev.mem_diag S h), S.m_centre u (DomOfDev.mem_diag S h)] at h1
  linarith

private lemma m_eq (h : (u, v) ∈ S.D) : S.m u v = mm S.lam S.a u v := by
  have h1 := key h
  have h2 : 0 < gg S.lam S.a u v := lt_of_lt_of_le one_pos ((adm h).gg_ge_one (self_mem h))
  have h3 : mm S.lam S.a u v =
      rr S.lam u v * (1 - bb S.lam S.a u v / gg S.lam S.a u v) / 2 := rfl
  rw [h3, ← r_eq h]
  field_simp
  linarith

/-- `1 - 2m/r = ḡ/g` -/
private lemma f_eq (h : (u, v) ∈ S.D) (huv : u < v) :
    DomOfDev.f S u v = bb S.lam S.a u v / gg S.lam S.a u v := by
  unfold DomOfDev.f fOf
  rw [r_eq h, m_eq h]
  exact (adm h).one_sub (self_mem h) huv

/-- `μ/((1-μ) r) = h/ḡ` -/
private lemma q_eq (h : (u, v) ∈ S.D) (huv : u < v) :
    DomOfDev.q S u v = hh S.lam S.a u v / bb S.lam S.a u v := by
  unfold DomOfDev.q qOf fOf
  rw [r_eq h, m_eq h]
  exact (adm h).q_eq (self_mem h) huv

private lemma bb_pos (h : (u, v) ∈ S.D) : 0 < bb S.lam S.a u v :=
  lt_of_lt_of_le one_pos ((adm h).bb_ge_one (self_mem h))

private lemma gg_pos (h : (u, v) ∈ S.D) : 0 < gg S.lam S.a u v :=
  lt_of_lt_of_le one_pos ((adm h).gg_ge_one (self_mem h))

/-- `ν = -λ(u,u) ḡ` -/
private lemma nu_eq (h : (u, v) ∈ S.D) : S.nu u v = nn S.lam S.a u v := by
  have hu : 1 ≤ u := DomOfDev.one_le S h
  have hle : u ≤ v := DomOfDev.le_of_mem S h
  have H := adm h
  have hmem : ∀ y ∈ Icc u v, (u, y) ∈ S.D := fun y hy => DomOfDev.mem_v S h hy.1 hy.2
  have hc : ContinuousOn (fun y => S.nu u y / bb S.lam S.a u y) (Icc u v) :=
    (DomOfDev.contOn_v S.nu_C1.cont h).div (cone hu H.cont_bb)
      (fun y hy => (bb_pos (hmem y hy)).ne')
  have h1 := const_of_deriv hle hc
    (F' := fun y => (S.nu_v u y * bb S.lam S.a u y - S.nu u y * (hh S.lam S.a u y * S.lam u y)) /
      bb S.lam S.a u y ^ 2)
    (fun y hy => (S.nu_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) hy.1).div
      (H.bb_v hu le_rfl hy.1 hy.2) (bb_pos (hmem y ⟨hy.1.le, hy.2.le⟩)).ne')
    (fun y hy => by
      have hD := hmem y ⟨hy.1.le, hy.2.le⟩
      have hb := (bb_pos hD).ne'
      rw [DomOfDev.nu_v_eq S hD hy.1, q_eq hD hy.1]
      field_simp
      ring)
  have h2 := DomOfDev.lam_diag S (DomOfDev.mem_diag S h)
  have hb := (bb_pos h).ne'
  simp only [bb_diag, div_one] at h1
  rw [div_eq_iff hb] at h1
  rw [h1]
  unfold nn
  rw [h2]
  ring

/-! #### The equations -/

/-- The equation for `λ`. -/
private lemma lam_u_eq (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    S.lam_u u v = Fl (S.lam u) (S.a u) u v := by
  have hb := (bb_pos h).ne'
  have h1 : Fl (S.lam u) (S.a u) u v = -(S.lam u v * S.lam u u * hh S.lam S.a u v) := rfl
  rw [h1, DomOfDev.lam_u_eq S h hu huv, q_eq h huv, nu_eq h]
  unfold nn
  field_simp

/-- The equation for `∂_r α`. -/
private lemma a_u (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.a x v) (Fa (S.lam u) (S.a u) u v) u := by
  have hb := (bb_pos h).ne'
  have hg := (gg_pos h).ne'
  have hr := (DomOfDev.r_pos S h huv).ne'
  have h1 : Fa (S.lam u) (S.a u) u v = S.lam u u * (2 * hh S.lam S.a u v * S.a u v +
      gg S.lam S.a u v * tt S.lam S.a u v ^ 3 / rr S.lam u v ^ 2 -
      3 * hh S.lam S.a u v * tt S.lam S.a u v / rr S.lam u v) := rfl
  have h2 := (adm h).rr_hh (self_mem h)
  refine (DomOfDev.a_u S h hu huv).congr_deriv ?_
  rw [h1, q_eq h huv, DomOfDev.mu_eq, f_eq h huv, nu_eq h, th_eq h]
  rw [← r_eq h] at h2 ⊢
  unfold nn
  have h3 : hh S.lam S.a u v = (gg S.lam S.a u v - bb S.lam S.a u v) / S.r u v := by
    rw [← h2]
    field_simp
  rw [h3]
  field_simp
  ring

/-- `∂_u (∂_v(rφ)/λ) = λ(u,u) h θ` -/
private lemma al_u (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.P x v / S.lam x v)
      (S.lam u u * hh S.lam S.a u v * tt S.lam S.a u v) u := by
  have hb := (bb_pos h).ne'
  refine (DomOfDev.al_u S h hu huv).congr_deriv ?_
  rw [q_eq h huv, nu_eq h, th_eq h]
  unfold nn
  field_simp

/-! #### The data -/

/-- `∂_r α = 4 ψ'` on the initial cone, also at the centre. -/
private lemma a_one (hn : S.Normalised) (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) (hv : 1 ≤ v) :
    S.a 1 v = 4 * d.dψ v := by
  have h1 : ∀ y, 1 < y → S.a 1 y = 4 * d.dψ y := by
    intro y hy
    have h2 : HasDerivAt (fun z => S.P 1 z) (d.dψ y) y := by
      refine (d.deriv y hy).congr_of_eventuallyEq ?_
      filter_upwards [lt_mem_nhds hy] with z hz
      exact hP z hz.le
    rw [CriticalMain.a_one S hn hy,
      (S.P_C1.deriv_v 1 y (S.D_init y hy.le) hy).unique h2]
  rcases hv.eq_or_lt with h | h
  · subst h
    have h3 : ContinuousWithinAt (fun y => S.a 1 y) (Icc 1 2) 1 :=
      DomOfDev.contOn_v (DomOfDev.cont_a S) (S.D_init 2 one_le_two) 1 ⟨le_rfl, one_le_two⟩
    have h4 : ContinuousWithinAt (fun y => 4 * d.dψ y) (Ici 1) 1 :=
      continuousWithinAt_const.mul (d.dcont 1 self_mem_Ici)
    have h5 : Tendsto (fun y => S.a 1 y) (𝓝[Ioo 1 2] 1) (𝓝 (S.a 1 1)) :=
      h3.mono_left (nhdsWithin_mono _ Ioo_subset_Icc_self)
    have h6 : Tendsto (fun y => 4 * d.dψ y) (𝓝[Ioo 1 2] 1) (𝓝 (4 * d.dψ 1)) :=
      h4.mono_left (nhdsWithin_mono _ (fun y hy => hy.1.le))
    have hne : (𝓝[Ioo (1 : ℝ) 2] 1).NeBot := by
      rw [nhdsWithin_Ioo_eq_nhdsGT one_lt_two]; infer_instance
    refine tendsto_nhds_unique (h5.congr' ?_) h6
    filter_upwards [self_mem_nhdsWithin] with y hy
    exact h1 y hy.1
  · exact h1 v h

/-- `∂_v(rφ)/λ` is the functional `α`. -/
private lemma al_eq (hn : S.Normalised) (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v)
    (h : (u, v) ∈ S.D) : S.P u v / S.lam u v = al S.lam S.a d.ψ u v := by
  have hu : 1 ≤ u := DomOfDev.one_le S h
  have hle : u ≤ v := DomOfDev.le_of_mem S h
  have H := adm h
  have hmem : ∀ x ∈ Icc 1 u, (x, v) ∈ S.D := fun x hx => DomOfDev.mem_u S h hx.1 hx.2
  have h1 : ∫ s in (1 : ℝ)..u, S.lam s s * hh S.lam S.a s v * tt S.lam S.a s v =
      S.P u v / S.lam u v - S.P 1 v / S.lam 1 v :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le
      (f := fun s => S.P s v / S.lam s v) hu
      ((DomOfDev.contOn_u S.P_C1.cont h).div (DomOfDev.contOn_u S.lam_C1.cont h)
        (fun x hx => (S.lam_pos x v (hmem x hx)).ne'))
      (fun x hx => al_u (hmem x ⟨hx.1.le, hx.2.le⟩) hx.1 (hx.2.trans_le hle))
      ((((ray hle (H.cont_l.diag hle)).mul (ray hle H.cont_hh)).mul
        (ray hle H.cont_tt)).intervalIntegrable_of_Icc hu)
  unfold al
  rw [h1, hP v (hu.trans hle), hn v (hu.trans hle)]
  ring

end LocUnique

open LocUnique

/-- A development with the normalisation `∂_v r = 1/2` on the initial cone and with the data `ψ`
gives a solution of the system on the past of each of its points. -/
theorem rsol_of_dev (hn : S.Normalised) (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) {u v : ℝ}
    (h : (u, v) ∈ S.D) : RSol d.dψ u v S.lam S.a := by
  refine ⟨adm h, fun x y hxy => ?_, fun x y hxy => ?_⟩
  · have hD : (x, y) ∈ S.D := QQ_sub h hxy
    have hx : 1 ≤ x := DomOfDev.one_le S hD
    have hle : x ≤ y := DomOfDev.le_of_mem S hD
    have h1 : ∫ s in (1 : ℝ)..x, Fl (S.lam s) (S.a s) s y = S.lam x y - S.lam 1 y :=
      intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le (f := fun s => S.lam s y) hx
        (DomOfDev.contOn_u S.lam_C1.cont hD)
        (fun s hs => by
          have hs' := DomOfDev.mem_u S hD hs.1.le hs.2.le
          have hsy := hs.2.trans_le hle
          exact (S.lam_C1.deriv_u s y hs' hs.1 hsy).congr_deriv (lam_u_eq hs' hs.1 hsy))
        ((ray hle (adm hD).cont_Fl).intervalIntegrable_of_Icc hx)
    rw [h1, hn y (hx.trans hle)]
    ring
  · have hD : (x, y) ∈ S.D := QQ_sub h hxy
    have hx : 1 ≤ x := DomOfDev.one_le S hD
    have hle : x ≤ y := DomOfDev.le_of_mem S hD
    have h1 : ∫ s in (1 : ℝ)..x, Fa (S.lam s) (S.a s) s y = S.a x y - S.a 1 y :=
      intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le (f := fun s => S.a s y) hx
        (DomOfDev.contOn_u (DomOfDev.cont_a S) hD)
        (fun s hs => a_u (DomOfDev.mem_u S hD hs.1.le hs.2.le) hs.1 (hs.2.trans_le hle))
        ((ray hle (adm hD).cont_Fa).intervalIntegrable_of_Icc hx)
    rw [h1, a_one hn hP (hx.trans hle)]
    ring

/-- `r` and `m` are the functionals of `(λ, ∂_r α)`. -/
theorem dev_rm {u v : ℝ} (h : (u, v) ∈ S.D) :
    S.r u v = rr S.lam u v ∧ S.m u v = mm S.lam S.a u v ∧ S.nu u v = nn S.lam S.a u v :=
  ⟨r_eq h, m_eq h, nu_eq h⟩

/-- `φ` is determined off the centre. -/
theorem dev_phi (hn : S.Normalised) (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) {u v : ℝ}
    (h : (u, v) ∈ S.D) (huv : u < v) : S.φ u v = ph S.lam S.a d.ψ u v := by
  have h1 := DomOfDev.th_eq S huv
  unfold ph
  rw [← al_eq hn hP h, ← th_eq h, h1]
  ring

end Loc
end ScalarCollapse
