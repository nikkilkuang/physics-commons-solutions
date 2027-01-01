import ScalarCollapse.CauchyAux
import ScalarCollapse.CauchyFarEqs
import ScalarCollapse.FarE

/-!
# The equations in the far region of a development of Cauchy data that need not be complete
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

namespace CauchyFarE

variable (S : CauchyDev) {u v : ℝ}

/-! ### The mixed derivative of `α` on the set where `∂_v r > 0` -/

/-- The part of the domain between `Σ` and the centre on which `∂_v r > 0`. -/
def Ul : Set (ℝ × ℝ) := {p | p ∈ CauchyFarEqs.Ui ∧ p ∈ S.D ∩ {p | 0 < S.lam p.1 p.2}}

/-- It is open in the plane: near a point off `Σ` and off the centre all points are in `E`. -/
lemma isOpen_Ul : IsOpen (Ul S) := by
  rw [isOpen_iff_mem_nhds]
  intro p hp
  have h1 : CauchyFarEqs.Ui ∈ 𝓝 p := CauchyFarEqs.isOpen_Ui.mem_nhds hp.1
  have h2 : E ∈ 𝓝 p := mem_of_superset h1 (fun q hq => ⟨le_of_lt hq.1, le_of_lt hq.2⟩)
  have h3 := S.lamPos_open p hp.2
  rw [nhdsWithin_eq_nhds.2 h2] at h3
  filter_upwards [h1, h3] with q hq1 hq2
  exact ⟨hq1, hq2⟩

/-- `CauchyFarEqs.cont_Kal` for a subset of the domain. -/
lemma cont_Kal {A : Set (ℝ × ℝ)} (hA : A ⊆ S.D) (hl : ∀ p ∈ A, S.lam p.1 p.2 ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => CauchyFarEqs.Kal S p.1 p.2) A := by
  have c1 := S.φv_C1.cont.mono hA
  have c2 := S.φv_C1.cont_v.mono hA
  have c3 := S.Om_C1.cont.mono hA
  have c4 := S.Om_C1.cont_v.mono hA
  have c5 := S.lam_C1.cont.mono hA
  have c6 := S.lam_C1.cont_v.mono hA
  have c7 := S.nu_C1.cont.mono hA
  have c8 := S.nu_C1.cont_v.mono hA
  have cB : ContinuousOn (fun p : ℝ × ℝ => S.Om p.1 p.2 / 4 + S.lam p.1 p.2 * S.nu p.1 p.2) A :=
    (c3.div_const 4).add (c5.mul c7)
  exact (((c2.mul cB).add (c1.mul ((c4.div_const 4).add ((c6.mul c7).add (c5.mul c8))))).div
    (c5.pow 2) (fun p hp => pow_ne_zero 2 (hl p hp))).sub
    (((c1.mul cB).mul (continuousOn_const.mul c6)).div
    (c5.pow 3) (fun p hp => pow_ne_zero 3 (hl p hp)))

/-- `∂_r α` is continuous on a subset of the domain on which `∂_v r ≠ 0`. -/
lemma cont_da {A : Set (ℝ × ℝ)} (hA : A ⊆ S.D) (hl : ∀ p ∈ A, S.lam p.1 p.2 ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => S.da p.1 p.2) A := by
  have c1 := S.r_C1.cont.mono hA
  have c2 := S.lam_C1.cont.mono hA
  have c3 := S.φv_C1.cont.mono hA
  have c4 := S.φv_C1.cont_v.mono hA
  have c5 := S.lam_C1.cont_v.mono hA
  exact (((continuousOn_const.mul c3).add ((c1.mul c4).div c2 hl)).sub
    (((c1.mul c3).mul c5).div (c2.pow 2) (fun p hp => pow_ne_zero 2 (hl p hp)))).div c2 hl

/-- `∂_u ∂_v α = ∂_v ∂_u α` on the part of the domain between `Σ` and the centre on which
`∂_v r > 0`. -/
lemma al_v_u (h : (u, v) ∈ Ul S) :
    HasDerivAt (fun x => S.al_v x v) (CauchyFarEqs.Kal S u v) u := by
  have hD : Ul S ⊆ S.D := fun p hp => hp.2.1
  have hl : ∀ p ∈ Ul S, S.lam p.1 p.2 ≠ 0 := fun p hp => (ne_of_gt hp.2.2)
  refine LukOh.mixed_deriv (F := S.al)
    (G := fun u v => S.φv u v * (S.Om u v / 4 + S.lam u v * S.nu u v) / S.lam u v ^ 2)
    (H := S.al_v) (K := CauchyFarEqs.Kal S) (isOpen_Ul S) ?_ ?_ ?_ (cont_Kal S hD hl) h
  · intro x y hp
    exact (S.hasDerivAt_al_u (hD hp) hp.1.1 hp.1.2 (hl _ hp)).congr_deriv
      (S.al_u_eq (hD hp) (hl _ hp))
  · intro x y hp
    exact S.hasDerivAt_al_v (hD hp) hp.1.1 hp.1.2 (hl _ hp)
  · intro x y hp
    exact CauchyFarEqs.hasDerivAt_Kal S (hD hp) hp.1.1 hp.1.2 (hl _ hp)

end CauchyFarE

/-- The equation for `∂_u ∂_r α` at a point of the domain with `∂_v r > 0`, `∂_u r < 0`. -/
theorem da_u_local (S : CauchyDev) {u v : ℝ} (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v)
    (hl : 0 < S.lam u v) (hn : S.nu u v < 0) :
    HasDerivAt (fun x => S.da x v)
      (-S.nu u v * (2 * qOf (S.r u v) (S.m u v) * S.da u v +
        S.th u v * (S.th u v ^ 2 - 3 * (2 * S.m u v / S.r u v)) /
          (fOf (S.r u v) (S.m u v) * S.r u v ^ 2))) u := by
  have hr := (S.r_pos u v h huv).ne'
  have hl' := hl.ne'
  have hf := (CauchyFarEqs.f_pos S h huv hl hn).ne'
  have hR := CauchyFarEqs.ruv_eq S h hr hf
  rw [CauchyFarEqs.qOf_eq] at hR
  have hOv : S.Omv u v = (S.lamv u v + S.r u v * S.φv u v ^ 2) * S.Om u v / S.lam u v := by
    rw [eq_div_iff hl']
    linarith [S.eq_vv u v h]
  refine ((CauchyFarE.al_v_u S ⟨⟨h0, huv⟩, h, hl⟩).div (S.lam_C1.deriv_u u v h h0 huv)
    hl').congr_deriv ?_
  rw [CauchyFarEqs.qOf_eq, CauchyFarEqs.mu_eq]
  exact CauchyFarEqs.alg_da hr hl' hf (CauchyFarEqs.Om_eq S h hr hf) hOv hR

theorem exists_farE (S : CauchyDev) {V : ℝ} (hV : 1 ≤ V) (hG : ∀ v, 0 ≤ v → S.Good 0 v)
    (h : ∀ u v, V ≤ v → -v ≤ u → u ≤ 0 →
      S.nu u v < 0 ∧ 0 ≤ S.m u v ∧ 9 / 10 ≤ 1 - 2 * S.m u v / S.r u v) :
    ∃ T : FarE V, T.r = S.r ∧ T.lam = S.lam ∧ T.nu = S.nu ∧ T.m = S.m ∧ T.phi = S.φ ∧
      T.th = S.th ∧ T.ze = S.ze ∧ T.da = S.da := by
  -- the points of the region, and the signs there
  have huv : ∀ u v, V ≤ v → u ≤ 0 → u < v := fun u v h0 h2 => by linarith
  have hs : ∀ u v : ℝ, -v < u → 0 < u + v := fun u v h1 => by linarith
  have hgood : ∀ u v, V ≤ v → -v ≤ u → u ≤ 0 → (u, v) ∈ S.D ∧ 0 < S.lam u v :=
    fun u v h0 h1 h2 => hG v (by linarith) u v
      ⟨by show 0 ≤ u + v; linarith, (huv u v h0 h2).le⟩ h2 le_rfl
  have hFD : ∀ u v, V ≤ v → -v ≤ u → u ≤ 0 → (u, v) ∈ S.D := fun u v h0 h1 h2 =>
    (hgood u v h0 h1 h2).1
  have hlam : ∀ u v, V ≤ v → -v ≤ u → u ≤ 0 → 0 < S.lam u v := fun u v h0 h1 h2 =>
    (hgood u v h0 h1 h2).2
  have hnu : ∀ u v, V ≤ v → -v ≤ u → u ≤ 0 → S.nu u v < 0 := fun u v h0 h1 h2 =>
    (h u v h0 h1 h2).1
  have hsub : Fe V ⊆ S.D := fun p hp => hFD p.1 p.2 hp.1 hp.2.1 hp.2.2
  have hlne : ∀ p ∈ Fe V, S.lam p.1 p.2 ≠ 0 := fun p hp =>
    (hlam p.1 p.2 hp.1 hp.2.1 hp.2.2).ne'
  have hnne : ∀ p ∈ Fe V, S.nu p.1 p.2 ≠ 0 := fun p hp =>
    (hnu p.1 p.2 hp.1 hp.2.1 hp.2.2).ne
  exact ⟨{
    ha := hV
    r := S.r
    lam := S.lam
    nu := S.nu
    m := S.m
    phi := S.φ
    th := S.th
    ze := S.ze
    da := S.da
    cont_r := S.r_C1.cont.mono hsub
    cont_lam := S.lam_C1.cont.mono hsub
    cont_nu := S.nu_C1.cont.mono hsub
    cont_m := S.m_C1E.cont.mono hsub
    cont_phi := S.φ_C1.cont.mono hsub
    cont_th := ((S.r_C1.cont.mul S.φv_C1.cont).mono hsub).div (S.lam_C1.cont.mono hsub) hlne
    cont_ze := ((S.r_C1.cont.mul S.φu_C1.cont).mono hsub).div (S.nu_C1.cont.mono hsub) hnne
    cont_da := CauchyFarE.cont_da S hsub hlne
    r_pos := fun u v h0 h1 h2 => S.r_pos u v (hFD u v h0 h1 h2) (huv u v h0 h2)
    m_nonneg := fun u v h0 h1 h2 => (h u v h0 h1 h2).2.1
    lam_pos := hlam
    nu_neg := hnu
    f_ge := fun u v h0 h1 h2 => (h u v h0 h1 h2).2.2
    r_v := fun u v h0 h1 h2 => S.r_C1.deriv_v u v (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2)
    nu_v := fun u v h0 h1 h2 => CauchyFarEqs.nu_v S (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2) (hlam u v h0 h1.le h2) (hnu u v h0 h1.le h2)
    m_v := fun u v h0 h1 h2 => CauchyFarEqs.m_v S (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2) (hlam u v h0 h1.le h2)
    phi_v := fun u v h0 h1 h2 => CauchyFarEqs.phi_v S (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2) (hlam u v h0 h1.le h2)
    ze_v := fun u v h0 h1 h2 => CauchyFarEqs.ze_v S (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2) (hlam u v h0 h1.le h2) (hnu u v h0 h1.le h2)
    r_u := fun u v h0 h1 h2 => S.r_C1.deriv_u u v (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2)
    lam_u := fun u v h0 h1 h2 => CauchyFarEqs.lam_u S (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2) (hlam u v h0 h1.le h2) (hnu u v h0 h1.le h2)
    m_u := fun u v h0 h1 h2 => CauchyFarEqs.m_u S (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2) (hnu u v h0 h1.le h2)
    phi_u := fun u v h0 h1 h2 => CauchyFarEqs.phi_u S (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2) (hnu u v h0 h1.le h2)
    th_u := fun u v h0 h1 h2 => CauchyFarEqs.th_u S (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2) (hlam u v h0 h1.le h2) (hnu u v h0 h1.le h2)
    da_u := fun u v h0 h1 h2 => S.da_u_local (hFD u v h0 h1.le h2) (hs u v h1)
      (huv u v h0 h2) (hlam u v h0 h1.le h2) (hnu u v h0 h1.le h2) },
    rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- The bounds on `Σ` for such a `T`. -/
theorem onSigma_of (S : CauchyDev) {V : ℝ} {T : FarE V} (e1 : T.r = S.r) (e2 : T.lam = S.lam)
    (e3 : T.nu = S.nu) (e4 : T.m = S.m) (e5 : T.phi = S.φ) (e6 : T.th = S.th) (e7 : T.ze = S.ze)
    (e8 : T.da = S.da) {ω K s0 : ℝ} (hK : 1 ≤ K) (hs0 : 1 ≤ s0) (hS : S.SigmaB ω K s0)
    (hV : s0 ≤ V) : T.OnSigma ω K := by
  have hal : ∀ s, T.al (-s) s = S.al (-s) s := fun s => by
    unfold FarE.al al
    rw [e5, e6]
    rfl
  have hbe : ∀ s, T.be (-s) s = S.be (-s) s := fun s => by
    unfold FarE.be be
    rw [e5, e7]
    rfl
  exact {
    hK := hK
    lam_ge := fun s hs => by rw [e2]; exact hS.lam_ge s (hV.trans hs)
    lam_le := fun s hs => by rw [e2]; exact hS.lam_le s (hV.trans hs)
    nu_ge := fun s hs => by rw [e3]; exact hS.nu_ge s (hV.trans hs)
    nu_le := fun s hs => by rw [e3]; exact hS.nu_le s (hV.trans hs)
    r_deriv := fun s hs => by
      have hs' : 0 < s := by linarith
      rw [e1, e2, e3]
      exact C1E.along' S.D_open S.r_C1 hs' (S.D_init s hs'.le)
    m_le := fun s hs => by rw [e4]; exact hS.m_le s (hV.trans hs)
    phi_le := fun s hs => by rw [e5]; exact hS.phi_le s (hV.trans hs)
    al_le := fun s hs => by rw [hal]; exact hS.al_le s (hV.trans hs)
    be_le := fun s hs => by rw [hbe]; exact hS.be_le s (hV.trans hs)
    da_le := fun s hs => by rw [e8]; exact hS.da_le s (hV.trans hs) }

end CauchyDev

end ScalarCollapse
