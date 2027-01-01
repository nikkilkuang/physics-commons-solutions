import ScalarCollapse.CauchyBasic

/-!
# The future of the outgoing cone from the centre of `Σ`: existence of normalised coordinates
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyPart

/-! ### Rules for `C1E` and `C1` -/

section rules

variable {D : Set (ℝ × ℝ)} {F Fu Fv G Gu Gv : ℝ → ℝ → ℝ}

lemma c1e_mul (hF : C1E D F Fu Fv) (hG : C1E D G Gu Gv) :
    C1E D (fun u v => F u v * G u v) (fun u v => Fu u v * G u v + F u v * Gu u v)
      (fun u v => Fv u v * G u v + F u v * Gv u v) where
  cont := hF.cont.mul hG.cont
  cont_u := (hF.cont_u.mul hG.cont).add (hF.cont.mul hG.cont_u)
  cont_v := (hF.cont_v.mul hG.cont).add (hF.cont.mul hG.cont_v)
  deriv_u := fun u v h h0 huv => (hF.deriv_u u v h h0 huv).mul (hG.deriv_u u v h h0 huv)
  deriv_v := fun u v h h0 huv => (hF.deriv_v u v h h0 huv).mul (hG.deriv_v u v h h0 huv)

lemma c1e_add (hF : C1E D F Fu Fv) (hG : C1E D G Gu Gv) :
    C1E D (fun u v => F u v + G u v) (fun u v => Fu u v + Gu u v)
      (fun u v => Fv u v + Gv u v) where
  cont := hF.cont.add hG.cont
  cont_u := hF.cont_u.add hG.cont_u
  cont_v := hF.cont_v.add hG.cont_v
  deriv_u := fun u v h h0 huv => (hF.deriv_u u v h h0 huv).add (hG.deriv_u u v h h0 huv)
  deriv_v := fun u v h h0 huv => (hF.deriv_v u v h h0 huv).add (hG.deriv_v u v h h0 huv)

lemma c1e_congr (hF : C1E D F Fu Fv) (h1 : ∀ u v, (u, v) ∈ D → Gu u v = Fu u v)
    (h2 : ∀ u v, (u, v) ∈ D → Gv u v = Fv u v) : C1E D F Gu Gv where
  cont := hF.cont
  cont_u := hF.cont_u.congr (fun p hp => h1 p.1 p.2 hp)
  cont_v := hF.cont_v.congr (fun p hp => h2 p.1 p.2 hp)
  deriv_u := fun u v h h0 huv => (hF.deriv_u u v h h0 huv).congr_deriv (h1 u v h).symm
  deriv_v := fun u v h h0 huv => (hF.deriv_v u v h h0 huv).congr_deriv (h2 u v h).symm

lemma c1_mul (hF : C1 F Fu Fv) (hG : C1 G Gu Gv) :
    C1 (fun u v => F u v * G u v) (fun u v => Fu u v * G u v + F u v * Gu u v)
      (fun u v => Fv u v * G u v + F u v * Gv u v) where
  cont := hF.cont.mul hG.cont
  cont_u := (hF.cont_u.mul hG.cont).add (hF.cont.mul hG.cont_u)
  cont_v := (hF.cont_v.mul hG.cont).add (hF.cont.mul hG.cont_v)
  deriv_u := fun u v hu huv => (hF.deriv_u u v hu huv).mul (hG.deriv_u u v hu huv)
  deriv_v := fun u v hu huv => (hF.deriv_v u v hu huv).mul (hG.deriv_v u v hu huv)

lemma c1_congr (hF : C1 F Fu Fv) (h1 : ∀ u v, Gu u v = Fu u v) (h2 : ∀ u v, Gv u v = Fv u v) :
    C1 F Gu Gv where
  cont := hF.cont
  cont_u := hF.cont_u.congr (fun p _ => h1 p.1 p.2)
  cont_v := hF.cont_v.congr (fun p _ => h2 p.1 p.2)
  deriv_u := fun u v hu huv => (hF.deriv_u u v hu huv).congr_deriv (h1 u v).symm
  deriv_v := fun u v hu huv => (hF.deriv_v u v hu huv).congr_deriv (h2 u v).symm

end rules

/-! ### The change of coordinates -/

/-- `H` is continuous and strictly increasing on `[1, ∞)`, `H 1 = 0`, and it has the derivatives
`J = H' > 0` and `J1 = H''`, continuous up to `1`. -/
structure Chg (H J J1 : ℝ → ℝ) : Prop where
  one : H 1 = 0
  mono : StrictMonoOn H (Ici 1)
  cont : ContinuousOn H (Ici 1)
  contJ : ContinuousOn J (Ici 1)
  contJ1 : ContinuousOn J1 (Ici 1)
  pos : ∀ x, 1 ≤ x → 0 < J x
  deriv : ∀ x, 1 < x → HasDerivAt H (J x) x
  derivJ : ∀ x, 1 < x → HasDerivAt J (J1 x) x

/-- For `g` with `g 0 = 0`, `g' > 0`, `g → ∞` the function `h = 1 + 2 g` is a bijection from
`[0, ∞)` onto `[1, ∞)`, and its inverse is a change of coordinates. -/
lemma exists_chg {g g' g'' : ℝ → ℝ} (h0 : g 0 = 0) (hc : ContinuousOn g (Ici 0))
    (hc' : ContinuousOn g' (Ici 0)) (hc'' : ContinuousOn g'' (Ici 0))
    (hd : ∀ v, 0 < v → HasDerivAt g (g' v) v) (hd' : ∀ v, 0 < v → HasDerivAt g' (g'' v) v)
    (hp : ∀ v, 0 ≤ v → 0 < g' v) (ht : Tendsto g atTop atTop) :
    StrictMonoOn (fun v => 1 + 2 * g v) (Ici 0) ∧
      (fun v => 1 + 2 * g v) '' (Ici 0) = Ici 1 ∧
      ∃ H J J1 : ℝ → ℝ, Chg H J J1 ∧ ∀ v, 0 ≤ v → H (1 + 2 * g v) = v := by
  obtain ⟨h, hh⟩ : ∃ h : ℝ → ℝ, h = fun v => 1 + 2 * g v := ⟨_, rfl⟩
  have hh' : ∀ v, h v = 1 + 2 * g v := fun v => by rw [hh]
  have hhc : ContinuousOn h (Ici 0) := by
    rw [hh]
    exact continuousOn_const.add (continuousOn_const.mul hc)
  have hhd : ∀ v, 0 < v → HasDerivAt h (2 * g' v) v := fun v hv => by
    rw [hh]
    exact ((hd v hv).const_mul 2).const_add 1
  have hmono : StrictMonoOn h (Ici 0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0) hhc (fun v hv => ?_)
    rw [interior_Ici] at hv
    rw [(hhd v hv).deriv]
    have := hp v (le_of_lt hv)
    linarith
  have h1 : h 0 = 1 := by rw [hh', h0]; ring
  have hsurj : h '' (Ici 0) = Ici 1 := by
    apply Subset.antisymm
    · rintro _ ⟨v, hv, rfl⟩
      have : h 0 ≤ h v := hmono.monotoneOn (mem_Ici.2 le_rfl) hv hv
      rw [h1] at this
      exact this
    · intro x hx
      have hx1 : (1 : ℝ) ≤ x := hx
      obtain ⟨b, hb, hb0⟩ := ((tendsto_atTop.1 ht x).and (eventually_ge_atTop (0 : ℝ))).exists
      have hb1 : x ≤ h b := by rw [hh']; linarith
      obtain ⟨v, hv, hvx⟩ := intermediate_value_Icc hb0 (hhc.mono (fun y hy => hy.1))
        (show x ∈ Icc (h 0) (h b) from ⟨by rw [h1]; exact hx1, hb1⟩)
      exact ⟨v, hv.1, hvx⟩
  -- the inverse function
  obtain ⟨H, hH⟩ : ∃ H : ℝ → ℝ, H = Function.invFunOn h (Ici 0) := ⟨_, rfl⟩
  have hex : ∀ x, 1 ≤ x → ∃ v ∈ Ici (0 : ℝ), h v = x := fun x hx => by
    have : x ∈ h '' (Ici 0) := by rw [hsurj]; exact hx
    exact this
  have H0 : ∀ x, 1 ≤ x → 0 ≤ H x := fun x hx => by
    rw [hH]
    exact Function.invFunOn_mem (hex x hx)
  have hHx : ∀ x, 1 ≤ x → h (H x) = x := fun x hx => by
    rw [hH]
    exact Function.invFunOn_eq (hex x hx)
  have Hh : ∀ v, 0 ≤ v → H (h v) = v := fun v hv => by
    rw [hH]
    exact hmono.injOn.leftInvOn_invFunOn hv
  have H1 : H 1 = 0 := by rw [← h1]; exact Hh 0 le_rfl
  have Hmono : StrictMonoOn H (Ici 1) := by
    intro x hx y hy hxy
    by_contra hn
    push Not at hn
    have := hmono.monotoneOn (H0 y hy) (H0 x hx) hn
    rw [hHx x hx, hHx y hy] at this
    linarith
  have Hsurj : H '' (Ici 1) = Ici 0 := by
    apply Subset.antisymm
    · rintro _ ⟨x, hx, rfl⟩
      exact H0 x hx
    · intro v hv
      exact ⟨h v, by rw [← hsurj]; exact mem_image_of_mem h hv, Hh v hv⟩
  have Hpos : ∀ x, 1 < x → 0 < H x := fun x hx => by
    rw [← H1]
    exact Hmono (mem_Ici.2 le_rfl) hx.le hx
  have Hcont : ContinuousOn H (Ici 1) := by
    intro x hx
    rcases (mem_Ici.1 hx).eq_or_lt with hx1 | hx1
    · rw [← hx1]
      refine Hmono.continuousWithinAt_right_of_image_mem_nhdsWithin self_mem_nhdsWithin ?_
      rw [Hsurj, H1]
      exact self_mem_nhdsWithin
    · refine (Hmono.continuousAt_of_image_mem_nhds (Ici_mem_nhds hx1) ?_).continuousWithinAt
      rw [Hsurj]
      exact Ici_mem_nhds (Hpos x hx1)
  have Hd : ∀ x, 1 < x → HasDerivAt H (2 * g' (H x))⁻¹ x := fun x hx => by
    refine HasDerivAt.of_local_left_inverse (Hcont.continuousAt (Ici_mem_nhds hx))
      (hhd (H x) (Hpos x hx)) ?_ ?_
    · have := hp (H x) (H0 x hx.le)
      exact (by linarith : 0 < 2 * g' (H x)).ne'
    · filter_upwards [Ici_mem_nhds hx] with y hy
      exact hHx y hy
  have hne : ∀ x, 1 ≤ x → 0 < 2 * g' (H x) := fun x hx => by
    have := hp (H x) (H0 x hx)
    linarith
  have c1 : ContinuousOn (fun x => 2 * g' (H x)) (Ici 1) :=
    continuousOn_const.mul (hc'.comp Hcont (fun x hx => H0 x hx))
  have c2 : ContinuousOn (fun x => 2 * g'' (H x)) (Ici 1) :=
    continuousOn_const.mul (hc''.comp Hcont (fun x hx => H0 x hx))
  have c3 : ContinuousOn (fun x => (2 * g' (H x))⁻¹) (Ici 1) :=
    c1.inv₀ (fun x hx => (hne x hx).ne')
  rw [← hh]
  refine ⟨hmono, hsurj, H, fun x => (2 * g' (H x))⁻¹,
    fun x => -(2 * g'' (H x) * (2 * g' (H x))⁻¹) / (2 * g' (H x)) ^ 2, ?_, fun v hv => ?_⟩
  · exact {
      one := H1
      mono := Hmono
      cont := Hcont
      contJ := c3
      contJ1 := (c2.mul c3).neg.div (c1.pow 2) (fun x hx => pow_ne_zero 2 (hne x hx).ne')
      pos := fun x hx => inv_pos.2 (hne x hx)
      deriv := Hd
      derivJ := fun x hx => by
        have h2 : HasDerivAt (fun y => 2 * g' (H y)) (2 * g'' (H x) * (2 * g' (H x))⁻¹) x := by
          refine ((HasDerivAt.comp x (h₂ := g') (hd' (H x) (Hpos x hx)) (Hd x hx)).const_mul
            2).congr_deriv ?_
          ring
        exact h2.inv (hne x hx.le).ne' }
  · rw [← hh']
    exact Hh v hv

namespace Chg

variable {H J J1 : ℝ → ℝ} {D : Set (ℝ × ℝ)} {F Fu Fv : ℝ → ℝ → ℝ} {x y u v : ℝ}

lemma le (hc : Chg H J J1) (hx : 1 ≤ x) (hxy : x ≤ y) : H x ≤ H y :=
  hc.mono.monotoneOn (mem_Ici.2 hx) (mem_Ici.2 (hx.trans hxy)) hxy

lemma lt (hc : Chg H J J1) (hx : 1 ≤ x) (hxy : x < y) : H x < H y :=
  hc.mono (mem_Ici.2 hx) (mem_Ici.2 (hx.trans hxy.le)) hxy

lemma nonneg (hc : Chg H J J1) (hx : 1 ≤ x) : 0 ≤ H x := by
  have := hc.le le_rfl hx
  rwa [hc.one] at this

lemma mem (hc : Chg H J J1) (hu : 1 ≤ u) (huv : u ≤ v) : ((H u, H v) : ℝ × ℝ) ∈ E :=
  ⟨add_nonneg (hc.nonneg hu) (hc.nonneg (hu.trans huv)), hc.le hu huv⟩

lemma cont_comp (hc : Chg H J J1) (hD : D = E)
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) D) :
    ContinuousOn (fun p : ℝ × ℝ => F (H p.1) (H p.2)) Q := by
  subst hD
  have h1 : ContinuousOn (fun p : ℝ × ℝ => H p.1) Q :=
    hc.cont.comp continuousOn_fst (fun p hp => hp.1)
  have h2 : ContinuousOn (fun p : ℝ × ℝ => H p.2) Q :=
    hc.cont.comp continuousOn_snd (fun p hp => le_trans hp.1 hp.2)
  exact hF.comp (f := fun p : ℝ × ℝ => ((H p.1, H p.2) : ℝ × ℝ)) (h1.prodMk h2)
    (fun p hp => hc.mem hp.1 hp.2)

lemma c1_Ju (hc : Chg H J J1) : C1 (fun u _ => J u) (fun u _ => J1 u) (fun _ _ => 0) where
  cont := hc.contJ.comp continuousOn_fst (fun _ hp => hp.1)
  cont_u := hc.contJ1.comp continuousOn_fst (fun _ hp => hp.1)
  cont_v := continuousOn_const
  deriv_u := fun u _ hu _ => hc.derivJ u hu
  deriv_v := fun u v _ _ => hasDerivAt_const v (J u)

lemma c1_Jv (hc : Chg H J J1) : C1 (fun _ v => J v) (fun _ _ => 0) (fun _ v => J1 v) where
  cont := hc.contJ.comp continuousOn_snd (fun _ hp => le_trans hp.1 hp.2)
  cont_u := continuousOn_const
  cont_v := hc.contJ1.comp continuousOn_snd (fun _ hp => le_trans hp.1 hp.2)
  deriv_u := fun u v _ _ => hasDerivAt_const u (J v)
  deriv_v := fun _ v hu huv => hc.derivJ v (hu.trans_lt huv)

/-- The chain rule. -/
lemma c1_comp (hc : Chg H J J1) (hD : D = E) (hF : C1E D F Fu Fv) :
    C1 (fun u v => F (H u) (H v)) (fun u v => Fu (H u) (H v) * J u)
      (fun u v => Fv (H u) (H v) * J v) where
  cont := hc.cont_comp hD hF.cont
  cont_u := (hc.cont_comp hD hF.cont_u).mul hc.c1_Ju.cont
  cont_v := (hc.cont_comp hD hF.cont_v).mul hc.c1_Jv.cont
  deriv_u := fun u v hu huv => by
    have h1 : H 1 < H u := hc.lt le_rfl hu
    rw [hc.one] at h1
    have h2 := hc.lt hu.le huv
    exact HasDerivAt.comp u (h₂ := fun x => F x (H v))
      (hF.deriv_u (H u) (H v) (by rw [hD]; exact hc.mem hu.le huv.le) (by linarith) h2)
      (hc.deriv u hu)
  deriv_v := fun u v hu huv => by
    have h1 := hc.nonneg hu
    have h2 := hc.lt hu huv
    exact HasDerivAt.comp v (h₂ := fun y => F (H u) y)
      (hF.deriv_v (H u) (H v) (by rw [hD]; exact hc.mem hu huv.le) (by linarith) h2)
      (hc.deriv v (hu.trans_lt huv))

/-- The chain rule for a function that is multiplied with `H'(v)`. -/
lemma c1_comp_Jv (hc : Chg H J J1) (hD : D = E) (hF : C1E D F Fu Fv) :
    C1 (fun u v => F (H u) (H v) * J v) (fun u v => Fu (H u) (H v) * J u * J v)
      (fun u v => Fv (H u) (H v) * J v ^ 2 + F (H u) (H v) * J1 v) :=
  c1_congr (c1_mul (hc.c1_comp hD hF) hc.c1_Jv) (fun u v => by ring) (fun u v => by ring)

/-- The chain rule for a function that is multiplied with `H'(u)`. -/
lemma c1_comp_Ju (hc : Chg H J J1) (hD : D = E) (hF : C1E D F Fu Fv) :
    C1 (fun u v => F (H u) (H v) * J u)
      (fun u v => Fu (H u) (H v) * J u ^ 2 + F (H u) (H v) * J1 u)
      (fun u v => Fv (H u) (H v) * J u * J v) :=
  c1_congr (c1_mul (hc.c1_comp hD hF) hc.c1_Ju) (fun u v => by ring) (fun u v => by ring)

end Chg

/-! ### The equations in the form of Luk–Oh -/

section dev

variable (S : CauchyDev) {u v : ℝ}

/-- `∂_v(rφ)` is `C¹`, and its `u`-derivative is `φ ∂_u∂_v r`. -/
lemma psi_C1E : C1E S.D (fun u v => S.lam u v * S.φ u v + S.r u v * S.φv u v)
    (fun u v => S.ruv u v * S.φ u v)
    (fun u v => S.lamv u v * S.φ u v + 2 * S.lam u v * S.φv u v + S.r u v * S.φvv u v) :=
  c1e_congr (c1e_add (c1e_mul S.lam_C1 S.φ_C1) (c1e_mul S.r_C1 S.φv_C1))
    (fun u v h => by linarith [S.eq_φ u v h]) (fun u v _ => by ring)

/-- `∂_u(rφ)` is `C¹`, and its `v`-derivative is `φ ∂_u∂_v r`. -/
lemma chi_C1E : C1E S.D (fun u v => S.nu u v * S.φ u v + S.r u v * S.φu u v)
    (fun u v => S.nuu u v * S.φ u v + 2 * S.nu u v * S.φu u v + S.r u v * S.φuu u v)
    (fun u v => S.ruv u v * S.φ u v) :=
  c1e_congr (c1e_add (c1e_mul S.nu_C1 S.φ_C1) (c1e_mul S.r_C1 S.φu_C1))
    (fun u v _ => by ring) (fun u v h => by linarith [S.eq_φ u v h])

lemma mu_lt (h : (u, v) ∈ S.D) (huv : u < v) (hl : 0 < S.lam u v) (hn : S.nu u v < 0) :
    2 * S.m u v / S.r u v < 1 := by
  have h1 := S.f_eq (S.r_pos u v h huv).ne'
  have h2 := S.Om_pos u v h
  have h3 : 4 * S.lam u v * S.nu u v / S.Om u v < 0 :=
    div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg (by linarith) hn) h2
  linarith

/-- `∂_u∂_v r = μ ∂_v r ∂_u r / ((1-μ) r)` -/
lemma ruv_eq (h : (u, v) ∈ S.D) (huv : u < v) (hl : 0 < S.lam u v) (hn : S.nu u v < 0) :
    S.ruv u v = (2 * S.m u v / S.r u v) / ((1 - 2 * S.m u v / S.r u v) * S.r u v) *
      S.lam u v * S.nu u v := by
  have hr := (S.r_pos u v h huv).ne'
  have hO := (S.Om_pos u v h).ne'
  have hl' := hl.ne'
  have hn' := hn.ne
  have h1 := S.f_eq hr
  have h2 : 2 * S.m u v / S.r u v = 1 + 4 * S.lam u v * S.nu u v / S.Om u v := by linarith
  have h3 : S.ruv u v = (-S.Om u v / 4 - S.lam u v * S.nu u v) / S.r u v := by
    rw [eq_div_iff hr]
    linarith [S.eq_uv u v h]
  rw [h1, h2, h3]
  field_simp
  ring

end dev

/-- The part `{u ≥ 0}` in the new coordinates. -/
def sol (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    {H J J1 : ℝ → ℝ} (hc : Chg H J J1) : C1Solution where
  φ := fun u v => S.φ (H u) (H v)
  r := fun u v => S.r (H u) (H v)
  m := fun u v => S.m (H u) (H v)
  lam := fun u v => S.lam (H u) (H v) * J v
  nu := fun u v => S.nu (H u) (H v) * J u
  P := fun u v => (S.lam (H u) (H v) * S.φ (H u) (H v) + S.r (H u) (H v) * S.φv (H u) (H v)) * J v
  W := fun u v => (S.nu (H u) (H v) * S.φ (H u) (H v) + S.r (H u) (H v) * S.φu (H u) (H v)) * J u
  lam_u := fun u v => S.ruv (H u) (H v) * J u * J v
  lam_v := fun u v => S.lamv (H u) (H v) * J v ^ 2 + S.lam (H u) (H v) * J1 v
  nu_u := fun u v => S.nuu (H u) (H v) * J u ^ 2 + S.nu (H u) (H v) * J1 u
  nu_v := fun u v => S.ruv (H u) (H v) * J u * J v
  P_u := fun u v => S.ruv (H u) (H v) * S.φ (H u) (H v) * J u * J v
  P_v := fun u v => (S.lamv (H u) (H v) * S.φ (H u) (H v) +
    2 * S.lam (H u) (H v) * S.φv (H u) (H v) + S.r (H u) (H v) * S.φvv (H u) (H v)) * J v ^ 2 +
    (S.lam (H u) (H v) * S.φ (H u) (H v) + S.r (H u) (H v) * S.φv (H u) (H v)) * J1 v
  W_u := fun u v => (S.nuu (H u) (H v) * S.φ (H u) (H v) +
    2 * S.nu (H u) (H v) * S.φu (H u) (H v) + S.r (H u) (H v) * S.φuu (H u) (H v)) * J u ^ 2 +
    (S.nu (H u) (H v) * S.φ (H u) (H v) + S.r (H u) (H v) * S.φu (H u) (H v)) * J1 u
  W_v := fun u v => S.ruv (H u) (H v) * S.φ (H u) (H v) * J u * J v
  φ_u := fun u v => S.φu (H u) (H v) * J u
  φ_v := fun u v => S.φv (H u) (H v) * J v
  r_C1 := hc.c1_comp hD S.r_C1
  lam_C1 := hc.c1_comp_Jv hD S.lam_C1
  nu_C1 := hc.c1_comp_Ju hD S.nu_C1
  rφ_C1 := hc.c1_comp hD (c1e_mul S.r_C1 S.φ_C1)
  P_C1 := hc.c1_comp_Jv hD (psi_C1E S)
  W_C1 := hc.c1_comp_Ju hD (chi_C1E S)
  m_cont := hc.cont_comp hD S.m_C1E.cont
  hφ_u := (hc.c1_comp hD S.φ_C1).deriv_u
  hφ_v := (hc.c1_comp hD S.φ_C1).deriv_v
  r_centre := fun u hu => S.r_centre (H u) (by rw [hD]; exact hc.mem hu le_rfl)
  m_centre := fun u hu => by
    unfold CauchyDev.m
    rw [S.r_centre (H u) (by rw [hD]; exact hc.mem hu le_rfl)]
    ring
  lam_pos := fun u v hu huv => mul_pos (hl _ _ (hc.mem hu huv)) (hc.pos v (hu.trans huv))
  nu_neg := fun u v hu huv => mul_neg_of_neg_of_pos
    (S.nu_neg_of_nonneg (by rw [hD]; exact hl) (by rw [hD]; exact hc.mem hu huv) (hc.nonneg hu))
    (hc.pos u hu)
  mu_lt := fun u v hu huv => mu_lt S (by rw [hD]; exact hc.mem hu huv.le) (hc.lt hu huv)
    (hl _ _ (hc.mem hu huv.le))
    (S.nu_neg_of_nonneg (by rw [hD]; exact hl) (by rw [hD]; exact hc.mem hu huv.le) (hc.nonneg hu))
  eq_lam := fun u v hu huv => by
    rw [ruv_eq S (by rw [hD]; exact hc.mem hu.le huv.le) (hc.lt hu.le huv)
      (hl _ _ (hc.mem hu.le huv.le)) (S.nu_neg_of_nonneg (by rw [hD]; exact hl)
        (by rw [hD]; exact hc.mem hu.le huv.le) (hc.nonneg hu.le))]
    ring
  eq_nu := fun u v hu huv => by
    rw [ruv_eq S (by rw [hD]; exact hc.mem hu huv.le) (hc.lt hu huv)
      (hl _ _ (hc.mem hu huv.le)) (S.nu_neg_of_nonneg (by rw [hD]; exact hl)
        (by rw [hD]; exact hc.mem hu huv.le) (hc.nonneg hu))]
    ring
  eq_m_u := fun u v hu huv => by
    have hm : ((H u, H v) : ℝ × ℝ) ∈ S.D := by rw [hD]; exact hc.mem hu.le huv.le
    have hn := (S.nu_neg_of_nonneg (by rw [hD]; exact hl) hm (hc.nonneg hu.le)).ne
    have hO := (S.Om_pos _ _ hm).ne'
    have hJ := (hc.pos u hu.le).ne'
    refine ((hc.c1_comp hD S.m_C1E).deriv_u u v hu huv).congr_deriv ?_
    rw [S.f_eq (S.r_pos _ _ hm (hc.lt hu.le huv)).ne']
    field_simp
    ring
  eq_m_v := fun u v hu huv => by
    have hm : ((H u, H v) : ℝ × ℝ) ∈ S.D := by rw [hD]; exact hc.mem hu huv.le
    have hn := (hl _ _ (hc.mem hu huv.le)).ne'
    have hO := (S.Om_pos _ _ hm).ne'
    have hJ := (hc.pos v (hu.trans huv.le)).ne'
    refine ((hc.c1_comp hD S.m_C1E).deriv_v u v hu huv).congr_deriv ?_
    rw [S.f_eq (S.r_pos _ _ hm (hc.lt hu huv)).ne']
    field_simp
    ring
  eq_φ := fun u v hu huv => by
    rw [ruv_eq S (by rw [hD]; exact hc.mem hu.le huv.le) (hc.lt hu.le huv)
      (hl _ _ (hc.mem hu.le huv.le)) (S.nu_neg_of_nonneg (by rw [hD]; exact hl)
        (by rw [hD]; exact hc.mem hu.le huv.le) (hc.nonneg hu.le))]
    ring

end CauchyPart

namespace CauchyDev

/-- The part `{u ≥ 0}` of a complete development, in the coordinates `h u`, `h v`,
`h v = 1 + 2 r(0,v)`, is a `C¹` solution in the sense of Luk–Oh. -/
theorem exists_part (S : CauchyDev) (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v)
    (hr : Tendsto (fun v => S.r 0 v) atTop atTop) :
    ∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h := by
  have hE : ∀ v : ℝ, 0 ≤ v → ((0, v) : ℝ × ℝ) ∈ E := fun v hv =>
    ⟨by show 0 ≤ 0 + v; linarith, hv⟩
  have hmem : ∀ v : ℝ, 0 ≤ v → ((0, v) : ℝ × ℝ) ∈ S.D := fun v hv => by rw [hD]; exact hE v hv
  have hline : ∀ F : ℝ → ℝ → ℝ, ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D →
      ContinuousOn (fun v => F 0 v) (Ici 0) := fun F hF =>
    hF.comp (f := fun y : ℝ => ((0, y) : ℝ × ℝ))
      (continuous_const.prodMk continuous_id).continuousOn (fun v hv => hmem v hv)
  obtain ⟨hmono, hsurj, H, J, J1, hc, hH⟩ := CauchyPart.exists_chg (g := fun v => S.r 0 v)
    (g' := fun v => S.lam 0 v) (g'' := fun v => S.lamv 0 v)
    (S.r_centre 0 (hmem 0 le_rfl)) (hline _ S.r_C1.cont) (hline _ S.r_C1.cont_v)
    (hline _ S.lam_C1.cont_v)
    (fun v hv => S.r_C1.deriv_v 0 v (hmem v hv.le) (by linarith) hv)
    (fun v hv => S.lam_C1.deriv_v 0 v (hmem v hv.le) (by linarith) hv)
    (fun v hv => hl 0 v (hE v hv)) hr
  refine ⟨CauchyPart.sol S hD hl hc, fun v => 1 + 2 * S.r 0 v, ?_⟩
  exact {
    h_eq := fun _ _ => rfl
    mono := hmono
    surj := hsurj
    r_eq := fun u v hu huv => by
      show S.r (H (1 + 2 * S.r 0 u)) (H (1 + 2 * S.r 0 v)) = S.r u v
      rw [hH u hu, hH v (hu.trans huv)]
    φ_eq := fun u v hu huv => by
      show S.φ (H (1 + 2 * S.r 0 u)) (H (1 + 2 * S.r 0 v)) = S.φ u v
      rw [hH u hu, hH v (hu.trans huv)]
    m_eq := fun u v hu huv => by
      show S.m (H (1 + 2 * S.r 0 u)) (H (1 + 2 * S.r 0 v)) = S.m u v
      rw [hH u hu, hH v (hu.trans huv)] }

end CauchyDev

end ScalarCollapse
