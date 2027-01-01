import PC4933.Pauli

/-!
# The planon braiding of a Pauli code is a p-theory

Formula (6.1) of `solution.md`: a planon with syndrome `ξ` that is fixed (as a sector) by the translations `h₁, h₂` of its plane is moved by string operators
`u₁`, `u₂`; `l = (1 - h₂) u₁ - (1 - h₁) u₂` is the small closed loop, a stabilizer.  The sum of the violations of the translates `h l`, `h ∈ T_a`, in another
excitation `ζ` is the phase of a large loop of the planon around `ζ`.
-/

open Module

noncomputable section

namespace PC4933

variable {T : Type*} [CommGroup T]

/-! ### Sums over the translates in a subgroup -/

section hsum

variable {M : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M] (H : Subgroup T)

/-- `∑_{h ∈ H} φ(h y)` -/
def hsum (φ : LocDual T M) (y : M) : QZ := ∑ᶠ h : H, (φ : Dual M) (tr (h : T) • y)

theorem hsum_finite (φ : LocDual T M) (y : M) : (Function.support fun h : H => (φ : Dual M) (tr (h : T) • y)).Finite :=
  (φ.2 y).preimage Subtype.val_injective.injOn

theorem hsum_add (φ : LocDual T M) (x y : M) : hsum H φ (x + y) = hsum H φ x + hsum H φ y := by
  unfold hsum
  rw [← finsum_add_distrib (hsum_finite H φ x) (hsum_finite H φ y)]
  exact finsum_congr fun h => by rw [smul_add, map_add]

theorem hsum_neg (φ : LocDual T M) (x : M) : hsum H φ (-x) = - hsum H φ x := by
  have h := hsum_add H φ x (-x)
  have h0 : hsum H φ 0 = 0 := by
    unfold hsum
    exact finsum_eq_zero_of_forall_eq_zero fun h => by rw [smul_zero, map_zero]
  rw [add_neg_cancel, h0] at h
  exact (neg_eq_of_add_eq_zero_right h.symm).symm

theorem hsum_sub (φ : LocDual T M) (x y : M) : hsum H φ (x - y) = hsum H φ x - hsum H φ y := by
  rw [sub_eq_add_neg, hsum_add, hsum_neg, ← sub_eq_add_neg]

theorem hsum_add_left (φ ψ : LocDual T M) (y : M) : hsum H (φ + ψ) y = hsum H φ y + hsum H ψ y := by
  unfold hsum
  rw [← finsum_add_distrib (hsum_finite H φ y) (hsum_finite H ψ y)]
  rfl

variable {H}

theorem hsum_tr (φ : LocDual T M) {g : T} (hg : g ∈ H) (y : M) : hsum H φ (tr g • y) = hsum H φ y := by
  unfold hsum
  rw [← finsum_comp_equiv (Equiv.mulRight (⟨g, hg⟩ : H)) (f := fun h : H => (φ : Dual M) (tr (h : T) • y))]
  exact finsum_congr fun h => by rw [← tr_mul_smul]; rfl

/-- the sum over the translates of a boundary is zero -/
theorem hsum_loop (φ : LocDual T M) {g₁ g₂ : T} (h1 : g₁ ∈ H) (h2 : g₂ ∈ H) (x₁ x₂ : M) :
    hsum H φ ((x₁ - tr g₂ • x₁) - (x₂ - tr g₁ • x₂)) = 0 := by
  rw [hsum_sub, hsum_sub, hsum_sub, hsum_tr φ h2, hsum_tr φ h1, sub_self, sub_self, sub_self]

/-- the action of a translation on both arguments -/
theorem hsum_tr_tr (φ : LocDual T M) (g : T) (y : M) : hsum H (tr g • φ) (tr g • y) = hsum H φ y := by
  unfold hsum
  refine finsum_congr fun h => ?_
  change (tr g • (φ : Dual M)) (tr (h : T) • tr g • y) = _
  rw [Dual.tr_smul_apply, ← tr_mul_smul, ← tr_mul_smul, show g⁻¹ * (h : T) * g = h by rw [mul_comm g⁻¹, inv_mul_cancel_right]]

/-- summation by parts -/
theorem finsum_by_parts (wt : Additive H →+ ℤ) (g : H) {F : H → QZ} (hF : (Function.support F).Finite) :
    ∑ᶠ h, wt (Additive.ofMul h) • (F h - F (h * g)) = wt (Additive.ofMul g) • ∑ᶠ h, F h := by
  have hF' : (Function.support fun h => F (h * g)).Finite := hF.preimage (mul_left_injective g).injOn
  have h1 : (Function.support fun h => wt (Additive.ofMul h) • F h).Finite := hF.subset fun h hh h0 => hh (by
    change wt (Additive.ofMul h) • F h = 0
    rw [show F h = 0 from h0, smul_zero])
  have h2 : (Function.support fun h => wt (Additive.ofMul h) • F (h * g)).Finite := hF'.subset fun h hh h0 => hh (by
    change wt (Additive.ofMul h) • F (h * g) = 0
    rw [show F (h * g) = 0 from h0, smul_zero])
  have h3 : ∑ᶠ h, wt (Additive.ofMul h) • F (h * g) = ∑ᶠ h, wt (Additive.ofMul (h * g⁻¹)) • F h := by
    rw [← finsum_comp_equiv (Equiv.mulRight g) (f := fun h : H => wt (Additive.ofMul (h * g⁻¹)) • F h)]
    exact finsum_congr fun h => by
      change _ = wt (Additive.ofMul (h * g * g⁻¹)) • F (h * g)
      rw [mul_inv_cancel_right]
  have h4 : (Function.support fun h => wt (Additive.ofMul (h * g⁻¹)) • F h).Finite := hF.subset fun h hh h0 => hh (by
    change wt (Additive.ofMul (h * g⁻¹)) • F h = 0
    rw [show F h = 0 from h0, smul_zero])
  simp only [smul_sub]
  rw [finsum_sub_distrib h1 h2, h3, ← finsum_sub_distrib h1 h4, smul_finsum' _ hF]
  refine finsum_congr fun h => ?_
  rw [← sub_smul]
  congr 1
  rw [ofMul_mul, ofMul_inv, map_add, map_neg]; ring

end hsum

namespace PauliCode

variable {P₀ : Type*} [AddCommGroup P₀] (c : PauliCode T P₀)

/-- the functional `q ↦ ω(q, v)` on the finitely supported Pauli operators -/
def cfun (v : Lat T P₀) : LocDual T (Lat T P₀) :=
  ⟨toDual (AddMonoidHom.mk' (fun q => comm c.ω₀ q v) (fun _ _ => comm_add_left _ _ _ _)), fun q => comm_local c.ω₀ q v⟩

theorem cfun_apply (v q : Lat T P₀) : (c.cfun v : Dual (Lat T P₀)) q = comm c.ω₀ q v := rfl

theorem comm_neg_symm (p q : Lat T P₀) : comm c.ω₀ p q = - comm c.ω₀ q p := by
  have h : ∀ x y, c.ω₀ x y = - c.ω₀ y x := fun x y => by
    have h1 := c.alt (x + y)
    rw [map_add, map_add, AddMonoidHom.add_apply, AddMonoidHom.add_apply, c.alt, c.alt, zero_add, add_zero, add_comm] at h1
    exact eq_neg_of_add_eq_zero_left h1
  unfold comm
  rw [← finsum_neg_distrib]
  exact finsum_congr fun g => h _ _

/-- the superselection sector of an excitation -/
abbrev sector : LocDual T c.L →ₗ[MonoidAlgebra ℤ T] c.Sectors := (LinearMap.range c.creat).mkQ

theorem sector_eq_zero {ξ : LocDual T c.L} : c.sector ξ = 0 ↔ ∃ v, c.creat v = ξ := by
  rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]; rfl

/-- `l` is the small closed loop of the excitation `ξ` in the directions `h₁`, `h₂`: the operators `u₁`, `u₂` move `ξ` by `h₁`, `h₂`, i.e. they create
`(1 - h_i) ξ`, and `l = (1 - h₂) u₁ - (1 - h₁) u₂`. -/
structure IsLoop (h₁ h₂ : T) (ξ : LocDual T c.L) (u₁ u₂ : Lat T P₀) (l : c.L) : Prop where
  string₁ : c.creat u₁ = ξ - tr h₁ • ξ
  string₂ : c.creat u₂ = ξ - tr h₂ • ξ
  loop : (l : Lat T P₀) = (u₁ - tr h₂ • u₁) - (u₂ - tr h₁ • u₂)

variable {c} {h₁ h₂ : T}

theorem IsLoop.add {ξ ξ' : LocDual T c.L} {u₁ u₂ u₁' u₂' : Lat T P₀} {l l' : c.L} (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l) (h' : c.IsLoop h₁ h₂ ξ' u₁' u₂' l') :
    c.IsLoop h₁ h₂ (ξ + ξ') (u₁ + u₁') (u₂ + u₂') (l + l') where
  string₁ := by rw [map_add, h.string₁, h'.string₁, smul_add]; abel
  string₂ := by rw [map_add, h.string₂, h'.string₂, smul_add]; abel
  loop := by rw [Submodule.coe_add, h.loop, h'.loop, smul_add, smul_add]; abel

theorem IsLoop.neg {ξ : LocDual T c.L} {u₁ u₂ : Lat T P₀} {l : c.L} (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l) : c.IsLoop h₁ h₂ (-ξ) (-u₁) (-u₂) (-l) where
  string₁ := by rw [map_neg, h.string₁, smul_neg]; abel
  string₂ := by rw [map_neg, h.string₂, smul_neg]; abel
  loop := by rw [Submodule.coe_neg, h.loop, smul_neg, smul_neg]; abel

theorem IsLoop.tr {ξ : LocDual T c.L} {u₁ u₂ : Lat T P₀} {l : c.L} (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l) (g : T) :
    c.IsLoop h₁ h₂ (tr g • ξ) (tr g • u₁) (tr g • u₂) (tr g • l) where
  string₁ := by rw [map_smul, h.string₁, smul_sub, tr_smul_comm g (PC4933.tr h₁) ξ]
  string₂ := by rw [map_smul, h.string₂, smul_sub, tr_smul_comm g (PC4933.tr h₂) ξ]
  loop := by rw [Submodule.coe_smul, h.loop, smul_sub, smul_sub, smul_sub, tr_smul_comm g (PC4933.tr h₂), tr_smul_comm g (PC4933.tr h₁)]

/-- every sector that is fixed by `h₁` and `h₂` has a loop -/
theorem exists_loop {p : c.Sectors} (h1 : PC4933.tr h₁ • p = p) (h2 : PC4933.tr h₂ • p = p) :
    ∃ ξ u₁ u₂ l, c.IsLoop h₁ h₂ ξ u₁ u₂ l ∧ c.sector ξ = p := by
  obtain ⟨ξ, rfl⟩ := Submodule.mkQ_surjective _ p
  have key : ∀ h : T, PC4933.tr h • c.sector ξ = c.sector ξ → ∃ u, c.creat u = ξ - PC4933.tr h • ξ := fun h hh =>
    c.sector_eq_zero.mp (by rw [map_sub, map_smul, hh, sub_self])
  obtain ⟨u₁, e1⟩ := key h₁ h1
  obtain ⟨u₂, e2⟩ := key h₂ h2
  have hl : (u₁ - PC4933.tr h₂ • u₁) - (u₂ - PC4933.tr h₁ • u₂) ∈ c.L := by
    rw [← c.ker_creat, LinearMap.mem_ker, map_sub, map_sub, map_sub, map_smul, map_smul, e1, e2, smul_sub, smul_sub, tr_smul_comm h₂ (PC4933.tr h₁) ξ]
    abel
  exact ⟨ξ, u₁, u₂, ⟨_, hl⟩, ⟨e1, e2, rfl⟩, rfl⟩

variable {H : Subgroup T}

/-- the phase does not depend on the choice of the syndrome and of the strings -/
theorem IsLoop.hsum_eq_zero (hh₁ : h₁ ∈ H) (hh₂ : h₂ ∈ H) {ξ : LocDual T c.L} {u₁ u₂ : Lat T P₀} {l : c.L} (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l)
    (h0 : c.sector ξ = 0) (ζ : LocDual T c.L) : hsum H ζ l = 0 := by
  obtain ⟨v, rfl⟩ := c.sector_eq_zero.mp h0
  have key : ∀ (g : T) (u : Lat T P₀), c.creat u = c.creat v - PC4933.tr g • c.creat v → u - (v - PC4933.tr g • v) ∈ c.L := fun g u hu => by
    rw [← c.ker_creat, LinearMap.mem_ker, map_sub, map_sub, map_smul, hu, sub_self]
  let l₁ : c.L := ⟨_, key h₁ u₁ h.string₁⟩
  let l₂ : c.L := ⟨_, key h₂ u₂ h.string₂⟩
  have hl : l = (l₁ - PC4933.tr h₂ • l₁) - (l₂ - PC4933.tr h₁ • l₂) := Subtype.ext (by
    rw [h.loop]
    change _ = ((u₁ - (v - PC4933.tr h₁ • v)) - PC4933.tr h₂ • (u₁ - (v - PC4933.tr h₁ • v))) -
      ((u₂ - (v - PC4933.tr h₂ • v)) - PC4933.tr h₁ • (u₂ - (v - PC4933.tr h₂ • v)))
    simp only [smul_sub]
    rw [tr_smul_comm h₂ (PC4933.tr h₁) v]
    abel)
  rw [hl]; exact hsum_loop ζ hh₁ hh₂ l₁ l₂

/-- the phase depends only on the sector of the other excitation -/
theorem IsLoop.hsum_creat (hh₁ : h₁ ∈ H) (hh₂ : h₂ ∈ H) {ξ : LocDual T c.L} {u₁ u₂ : Lat T P₀} {l : c.L} (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l)
    (v : Lat T P₀) : hsum H (c.creat v) l = 0 := by
  have h1 : hsum H (c.creat v) l = hsum H (c.cfun v) (l : Lat T P₀) := rfl
  rw [h1, h.loop]; exact hsum_loop _ hh₁ hh₂ u₁ u₂

/-- the identity behind the symmetry of the braiding: the string `u'` that moves the second planon by `h'` crosses the loop of the first one -/
theorem IsLoop.crossing (wt : Additive H →+ ℤ) (hh₁ : h₁ ∈ H) (hh₂ : h₂ ∈ H) {ξ : LocDual T c.L} {u₁ u₂ : Lat T P₀} {l : c.L} (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l)
    {h' : H} {ξ' : LocDual T c.L} {u' : Lat T P₀} (hs : c.creat u' = ξ' - PC4933.tr (h' : T) • ξ') :
    - (wt (Additive.ofMul h') • hsum H ξ' l) =
      wt (Additive.ofMul ⟨h₂, hh₂⟩) • hsum H (c.cfun u') u₁ - wt (Additive.ofMul ⟨h₁, hh₁⟩) • hsum H (c.cfun u') u₂ := by
  let X : H → QZ := fun g => (ξ' : Dual c.L) (PC4933.tr (g : T) • l)
  let E₁ : H → QZ := fun g => comm c.ω₀ (PC4933.tr (g : T) • u₁) u'
  let E₂ : H → QZ := fun g => comm c.ω₀ (PC4933.tr (g : T) • u₂) u'
  have hX : (Function.support X).Finite := hsum_finite H ξ' l
  have hE₁ : (Function.support E₁).Finite := hsum_finite H (c.cfun u') u₁
  have hE₂ : (Function.support E₂).Finite := hsum_finite H (c.cfun u') u₂
  -- `ω(g l, u')` computed in two ways
  have key : ∀ g : H, X g - X (g * h'⁻¹) = (E₁ g - E₁ (g * ⟨h₂, hh₂⟩)) - (E₂ g - E₂ (g * ⟨h₁, hh₁⟩)) := by
    intro g
    have e1 : (c.creat u' : Dual c.L) (PC4933.tr (g : T) • l) = X g - X (g * h'⁻¹) := by
      rw [hs]
      change (ξ' : Dual c.L) (PC4933.tr (g : T) • l) - (PC4933.tr (h' : T) • (ξ' : Dual c.L)) (PC4933.tr (g : T) • l) = _
      rw [Dual.tr_smul_apply, ← tr_mul_smul (h' : T)⁻¹ (g : T) l, mul_comm (h' : T)⁻¹]; rfl
    have e2 : (c.creat u' : Dual c.L) (PC4933.tr (g : T) • l) = (c.cfun u' : Dual (Lat T P₀)) (PC4933.tr (g : T) • (l : Lat T P₀)) := rfl
    have e3 : ∀ (g₁ : T) (hg₁ : g₁ ∈ H) (u : Lat T P₀), PC4933.tr (g : T) • PC4933.tr g₁ • u = PC4933.tr ((g * ⟨g₁, hg₁⟩ : H) : T) • u := fun g₁ hg₁ u => by
      rw [← tr_mul_smul]; rfl
    rw [← e1, e2, h.loop, smul_sub, smul_sub, smul_sub, e3 h₂ hh₂, e3 h₁ hh₁, map_sub, map_sub, map_sub]; rfl
  have h1 := finsum_by_parts wt h'⁻¹ hX
  have h2 := finsum_by_parts wt ⟨h₂, hh₂⟩ hE₁
  have h3 := finsum_by_parts wt ⟨h₁, hh₁⟩ hE₂
  have hfin : ∀ {F : H → QZ} (g' : H), (Function.support F).Finite → (Function.support fun g => wt (Additive.ofMul g) • (F g - F (g * g'))).Finite := by
    intro F g' hF
    refine (hF.union (hF.preimage (f := fun g => g * g') (mul_left_injective g').injOn)).subset fun g hg => ?_
    by_contra hne
    simp only [Set.mem_union, Set.mem_preimage, Function.mem_support, not_or, not_not] at hne
    exact hg (by
      change wt (Additive.ofMul g) • (F g - F (g * g')) = 0
      rw [hne.1, hne.2, sub_zero, smul_zero])
  have h4 : ∑ᶠ g, wt (Additive.ofMul g) • (X g - X (g * h'⁻¹)) =
      ∑ᶠ g, wt (Additive.ofMul g) • (E₁ g - E₁ (g * ⟨h₂, hh₂⟩)) - ∑ᶠ g, wt (Additive.ofMul g) • (E₂ g - E₂ (g * ⟨h₁, hh₁⟩)) := by
    rw [← finsum_sub_distrib (hfin _ hE₁) (hfin _ hE₂)]
    exact finsum_congr fun g => by rw [key, smul_sub]
  rw [h1, h2, h3, ofMul_inv, map_neg, neg_smul] at h4
  exact h4

/-- **Symmetry** of the braiding of two planons in the same plane; `wt₁`, `wt₂` are the coordinates of the plane with respect to `h₁`, `h₂`. -/
theorem IsLoop.symm {wt₁ wt₂ : Additive H →+ ℤ} (hh₁ : h₁ ∈ H) (hh₂ : h₂ ∈ H) (w11 : wt₁ (Additive.ofMul ⟨h₁, hh₁⟩) = 1)
    (w12 : wt₁ (Additive.ofMul ⟨h₂, hh₂⟩) = 0) (w21 : wt₂ (Additive.ofMul ⟨h₁, hh₁⟩) = 0) (w22 : wt₂ (Additive.ofMul ⟨h₂, hh₂⟩) = 1)
    {ξ ξ' : LocDual T c.L} {u₁ u₂ u₁' u₂' : Lat T P₀} {l l' : c.L} (h : c.IsLoop h₁ h₂ ξ u₁ u₂ l) (h' : c.IsLoop h₁ h₂ ξ' u₁' u₂' l') :
    hsum H ξ' l = hsum H ξ l' := by
  have e1 := h.crossing wt₂ hh₁ hh₂ (h' := ⟨h₂, hh₂⟩) h'.string₂
  have e2 := h'.crossing wt₁ hh₁ hh₂ (h' := ⟨h₁, hh₁⟩) h.string₁
  rw [w21, w22, one_smul, one_smul, zero_smul, sub_zero] at e1
  rw [w11, w12, one_smul, one_smul, zero_smul, zero_sub] at e2
  -- `∑ ω(g u₁, u₂') = - ∑ ω(g u₂', u₁)`
  have e3 : hsum H (c.cfun u₂') u₁ = - hsum H (c.cfun u₁) u₂' := by
    unfold hsum
    rw [← finsum_neg_distrib, ← finsum_comp_equiv (Equiv.inv H) (f := fun g : H => -((c.cfun u₁ : Dual (Lat T P₀)) (PC4933.tr (g : T) • u₂')))]
    refine finsum_congr fun g => ?_
    change comm c.ω₀ (PC4933.tr (g : T) • u₁) u₂' = - comm c.ω₀ (PC4933.tr (g : T)⁻¹ • u₂') u₁
    rw [comm_tr_left, ← c.comm_neg_symm]
  rw [e3] at e1
  rw [neg_inj.mp e1, ← neg_inj.mp e2]

/-! ### The braiding as a bilinear form -/

/-- For a group `H` of translations with `h₁, h₂ ∈ H` that fixes all sectors in `N`, formula (6.1) defines a bilinear form on `N × S`. -/
theorem exists_form (N : Submodule (MonoidAlgebra ℤ T) c.Sectors) (hh₁ : h₁ ∈ H) (hh₂ : h₂ ∈ H)
    (hN : ∀ p ∈ N, ∀ g ∈ H, PC4933.tr g • p = p) :
    ∃ β : N →+ c.Sectors →+ QZ, ∀ (p : N) (ξ : LocDual T c.L) (u₁ u₂ : Lat T P₀) (l : c.L), c.IsLoop h₁ h₂ ξ u₁ u₂ l → c.sector ξ = p →
      ∀ ζ : LocDual T c.L, β p (c.sector ζ) = hsum H ζ l := by
  let D : AddSubgroup (N × (c.Sectors →+ QZ)) :=
    { carrier := {q | ∃ ξ u₁ u₂ l, c.IsLoop h₁ h₂ ξ u₁ u₂ l ∧ c.sector ξ = q.1 ∧ ∀ ζ : LocDual T c.L, q.2 (c.sector ζ) = hsum H ζ l}
      zero_mem' := by
        refine ⟨0, 0, 0, 0, ⟨by simp, by simp, by simp⟩, map_zero _, fun ζ => ?_⟩
        unfold hsum
        exact (finsum_eq_zero_of_forall_eq_zero fun h => by rw [smul_zero, map_zero]).symm
      add_mem' := by
        rintro ⟨p, β⟩ ⟨p', β'⟩ ⟨ξ, u₁, u₂, l, h, e1, e2⟩ ⟨ξ', u₁', u₂', l', h', e1', e2'⟩
        refine ⟨_, _, _, _, h.add h', by rw [map_add, e1, e1']; rfl, fun ζ => ?_⟩
        rw [hsum_add, ← e2, ← e2']; rfl
      neg_mem' := by
        rintro ⟨p, β⟩ ⟨ξ, u₁, u₂, l, h, e1, e2⟩
        refine ⟨_, _, _, _, h.neg, by rw [map_neg, e1]; rfl, fun ζ => ?_⟩
        rw [hsum_neg, ← e2]; rfl }
  have hD : ∀ p β, (p, β) ∈ D ↔ ∃ ξ u₁ u₂ l, c.IsLoop h₁ h₂ ξ u₁ u₂ l ∧ c.sector ξ = p ∧ ∀ ζ : LocDual T c.L, β (c.sector ζ) = hsum H ζ l := fun p β => Iff.rfl
  obtain ⟨β, hβ⟩ := exists_hom_of_graph D (fun p => by
    obtain ⟨ξ, u₁, u₂, l, h, e1⟩ := c.exists_loop (hN p p.2 h₁ hh₁) (hN p p.2 h₂ hh₂)
    -- the phase as a function of the sector of the other excitation
    let f : LocDual T c.L →+ QZ := AddMonoidHom.mk' (fun ζ => hsum H ζ l) (fun ζ ζ' => hsum_add_left H ζ ζ' l)
    obtain ⟨b, hb⟩ := exists_lift c.sector.toAddMonoidHom f (fun ζ hζ => by
      obtain ⟨v, rfl⟩ := c.sector_eq_zero.mp hζ
      exact h.hsum_creat hh₁ hh₂ v)
    exact ⟨b, ξ, u₁, u₂, l, h, e1, hb⟩) (fun b h => by
    obtain ⟨ξ, u₁, u₂, l, h, e1, e2⟩ := h
    ext x
    obtain ⟨ζ, rfl⟩ := Submodule.mkQ_surjective _ x
    exact (e2 ζ).trans (h.hsum_eq_zero hh₁ hh₂ e1 ζ))
  refine ⟨β, fun p ξ u₁ u₂ l h e1 ζ => ?_⟩
  -- another loop for the same sector gives the same functional
  let f : LocDual T c.L →+ QZ := AddMonoidHom.mk' (fun ζ => hsum H ζ l) (fun ζ ζ' => hsum_add_left H ζ ζ' l)
  obtain ⟨b, hb⟩ := exists_lift c.sector.toAddMonoidHom f (fun ζ hζ => by
    obtain ⟨v, rfl⟩ := c.sector_eq_zero.mp hζ
    exact h.hsum_creat hh₁ hh₂ v)
  have h3 : β p = b := (hβ p b).mp ⟨ξ, u₁, u₂, l, h, e1, hb⟩
  rw [h3]; exact hb ζ

variable (c) in
/-- `n • ζ = 0` if `n` annihilates the Pauli operators of a unit cell -/
theorem nsmul_locDual {n : ℕ} (hn : ∀ x : P₀, n • x = 0) (ζ : LocDual T c.L) : n • ζ = 0 := by
  refine Subtype.ext (Dual.ext fun l => ?_)
  change n • (ζ : Dual c.L) l = 0
  rw [← map_nsmul]
  have h : n • l = 0 := Subtype.ext (Lat.ext fun g => hn _)
  rw [h, map_zero]

variable (c) in
theorem nsmul_sectors {n : ℕ} (hn : ∀ x : P₀, n • x = 0) (x : c.Sectors) : n • x = 0 := by
  obtain ⟨ζ, rfl⟩ := Submodule.mkQ_surjective _ x
  rw [← map_nsmul, c.nsmul_locDual hn, map_zero]

/-- a bilinear form with values in `ℚ/ℤ` on a group that is annihilated by `n` has values in `ℤ_n` -/
theorem exists_zmod_form {A B : Type*} [AddCommGroup A] [AddCommGroup B] (n : ℕ) [NeZero n] (β : A →+ B →+ QZ) (hB : ∀ b : B, n • b = 0) :
    ∃ γ : A →+ B →+ ZMod n, ∀ a b, frac n (γ a b) = β a b := by
  choose g hg using fun a b => exists_frac n (β a b) (by rw [← map_nsmul, hB, map_zero])
  have hinj := frac_injective n
  refine ⟨AddMonoidHom.mk' (fun a => AddMonoidHom.mk' (g a) fun b b' => hinj (by rw [map_add, hg, hg, hg, map_add])) fun a a' => ?_, fun a b => hg a b⟩
  ext b
  refine hinj ?_
  change frac n (g (a + a') b) = frac n (g a b + g a' b)
  rw [map_add, hg, hg, hg, map_add]; rfl

/-- locality of the braiding: a planon that is moved far away does not braid with `x` -/
theorem form_local {N : Submodule (MonoidAlgebra ℤ T) c.Sectors} (hh₁ : h₁ ∈ H) (hh₂ : h₂ ∈ H)
    (hN : ∀ p ∈ N, ∀ g ∈ H, PC4933.tr g • p = p) {β : N →+ c.Sectors →+ QZ}
    (hβ : ∀ (p : N) (ξ : LocDual T c.L) (u₁ u₂ : Lat T P₀) (l : c.L), c.IsLoop h₁ h₂ ξ u₁ u₂ l → c.sector ξ = p →
      ∀ ζ : LocDual T c.L, β p (c.sector ζ) = hsum H ζ l)
    (p : N) (x : c.Sectors) (g : T) (hg : ∀ i : ℤ, PC4933.tr (g ^ i) • p = p → i = 0) :
    ∃ m : ℕ, ∀ i : ℤ, (m : ℤ) ≤ |i| → β (PC4933.tr (g ^ i) • p) x = 0 := by
  obtain ⟨ξ, u₁, u₂, l, h, e1⟩ := c.exists_loop (hN p p.2 h₁ hh₁) (hN p p.2 h₂ hh₂)
  obtain ⟨ζ, rfl⟩ := Submodule.mkQ_surjective _ x
  -- the `i` for which a translate of `g ^ i l` in `H` is violated
  have hfin : {i : ℤ | ∃ h ∈ H, (ζ : Dual c.L) (PC4933.tr (h * g ^ i) • l) ≠ 0}.Finite := by
    refine ((ζ.2 l).biUnion (t := fun τ => {i : ℤ | τ * (g ^ i)⁻¹ ∈ H}) fun τ _ => Set.Subsingleton.finite ?_).subset ?_
    · intro i hi j hj
      have h1 : g ^ (i - j) ∈ H := by
        have h2 := H.mul_mem (H.inv_mem hi) hj
        have h3 : (τ * (g ^ i)⁻¹)⁻¹ * (τ * (g ^ j)⁻¹) = g ^ (i - j) := by
          rw [zpow_sub, mul_inv_rev, inv_inv, mul_assoc, inv_mul_cancel_left]
        rwa [h3] at h2
      exact sub_eq_zero.mp (hg _ (Subtype.ext (hN p p.2 _ h1)))
    · rintro i ⟨h, hh, hne⟩
      refine Set.mem_biUnion (x := h * g ^ i) hne ?_
      change h * g ^ i * (g ^ i)⁻¹ ∈ H
      rwa [mul_inv_cancel_right]
  obtain ⟨m, hm⟩ := (hfin.image (fun i : ℤ => |i|)).bddAbove
  refine ⟨(m + 1).toNat, fun i hi => ?_⟩
  rw [hβ (PC4933.tr (g ^ i) • p) _ _ _ _ (h.tr (g ^ i)) (by rw [map_smul, e1]; rfl) ζ]
  refine finsum_eq_zero_of_forall_eq_zero fun k => ?_
  by_contra hne
  rw [← tr_mul_smul (k : T) (g ^ i) l] at hne
  have h1 : |i| ≤ m := hm ⟨i, ⟨k, k.2, hne⟩, rfl⟩
  omega

/-! ### The p-theory -/

/-- the generators of a group `H ≅ ℤ²` -/
def pgen (e : H ≃* Multiplicative (Fin 2 → ℤ)) (k : Fin 2) : H := e.symm (Multiplicative.ofAdd (Pi.single k 1))

/-- the coordinates -/
def pwt (e : H ≃* Multiplicative (Fin 2 → ℤ)) (k : Fin 2) : Additive H →+ ℤ :=
  AddMonoidHom.mk' (fun g => Multiplicative.toAdd (e g.toMul) k) (fun g g' => by rw [toMul_add, map_mul]; rfl)

theorem pwt_pgen (e : H ≃* Multiplicative (Fin 2 → ℤ)) (k j : Fin 2) : pwt e k (Additive.ofMul (pgen e j)) = if k = j then 1 else 0 := by
  change Multiplicative.toAdd (e (e.symm (Multiplicative.ofAdd (Pi.single j 1)))) k = _
  rw [e.apply_symm_apply]
  exact Pi.single_apply _ _ _

variable (c) [Finite P₀] (F : FusionTheory T c.Sectors)

instance : NeZero (AddMonoid.exponent P₀) := ⟨AddMonoid.exponent_ne_zero_of_finite⟩

/-- the braiding of the `a`-oriented planons with all sectors; `n` is the exponent of the Pauli group of a unit cell -/
theorem exists_pair (a : F.Orientation) (e : F.Ta a ≃* Multiplicative (Fin 2 → ℤ)) :
    ∃ γ : F.planonModule a →+ c.Sectors →+ ZMod (AddMonoid.exponent P₀), ∀ (p : F.planonModule a) (ξ : LocDual T c.L) (u₁ u₂ : Lat T P₀) (l : c.L),
      c.IsLoop (pgen e 0) (pgen e 1) ξ u₁ u₂ l → c.sector ξ = p → ∀ ζ : LocDual T c.L, frac _ (γ p (c.sector ζ)) = hsum (F.Ta a) ζ l := by
  obtain ⟨β, hβ⟩ := c.exists_form (H := F.Ta a) (F.planonModule a) (pgen e 0).2 (pgen e 1).2 fun p hp g hg => F.mem_Ta.mp hg p hp
  obtain ⟨γ, hγ⟩ := exists_zmod_form (AddMonoid.exponent P₀) β (c.nsmul_sectors AddMonoid.exponent_nsmul_eq_zero)
  exact ⟨γ, fun p ξ u₁ u₂ l h e1 ζ => by rw [hγ, hβ p ξ u₁ u₂ l h e1 ζ]⟩

/-- **The planon braiding of a Pauli code with `L = L^⊥` is a p-theory.**  `F` contains the lattice embedding `η` and the condition that there are no
nonzero fully mobile sectors; `e a` is a basis of the group `T_a` of translations in the plane `a` (the orientation of this basis fixes the sign of the
form).  The form is given by formula (6.1), see `braidingTheory_pair`. -/
def braidingTheory (e : ∀ a : F.Orientation, F.Ta a ≃* Multiplicative (Fin 2 → ℤ)) : PTheory T c.Sectors where
  toFusionTheory := F
  n := AddMonoid.exponent P₀
  n_pos := Nat.pos_of_ne_zero AddMonoid.exponent_ne_zero_of_finite
  n_smul := c.nsmul_sectors AddMonoid.exponent_nsmul_eq_zero
  pair a := (c.exists_pair F a (e a)).choose
  pair_symm a p p' := by
    have hs := (c.exists_pair F a (e a)).choose_spec
    have hfix : ∀ (q : F.planonModule a) (k : Fin 2), tr (pgen (e a) k : T) • (q : c.Sectors) = q := fun q k => F.mem_Ta.mp (pgen (e a) k).2 q q.2
    obtain ⟨ξ, u₁, u₂, l, h, e1⟩ := c.exists_loop (hfix p 0) (hfix p 1)
    obtain ⟨ξ', u₁', u₂', l', h', e1'⟩ := c.exists_loop (hfix p' 0) (hfix p' 1)
    refine frac_injective _ ?_
    rw [← e1, ← e1', hs p' ξ' u₁' u₂' l' h' e1' ξ, hs p ξ u₁ u₂ l h e1 ξ']
    exact h.symm (wt₁ := pwt (e a) 0) (wt₂ := pwt (e a) 1) (pgen (e a) 0).2 (pgen (e a) 1).2 (pwt_pgen (e a) 0 0) (pwt_pgen (e a) 0 1) (pwt_pgen (e a) 1 0)
      (pwt_pgen (e a) 1 1) h'
  pair_inv a g p x := by
    have hs := (c.exists_pair F a (e a)).choose_spec
    have hfix : ∀ (q : F.planonModule a) (k : Fin 2), tr (pgen (e a) k : T) • (q : c.Sectors) = q := fun q k => F.mem_Ta.mp (pgen (e a) k).2 q q.2
    obtain ⟨ξ, u₁, u₂, l, h, e1⟩ := c.exists_loop (hfix p 0) (hfix p 1)
    obtain ⟨ζ, rfl⟩ := Submodule.mkQ_surjective _ x
    refine frac_injective _ ?_
    rw [← map_smul, hs p ξ u₁ u₂ l h e1 ζ, hs (tr g • p) _ _ _ _ (h.tr g) (by rw [map_smul, e1]; rfl) (tr g • ζ), hsum_tr_tr]
  pair_local a p x g hg := by
    have hs := (c.exists_pair F a (e a)).choose_spec
    obtain ⟨m, hm⟩ := c.form_local (H := F.Ta a) (pgen (e a) 0).2 (pgen (e a) 1).2 (fun p hp g hg => F.mem_Ta.mp hg p hp)
      (β := AddMonoidHom.mk' (fun p => (frac (AddMonoid.exponent P₀)).comp ((c.exists_pair F a (e a)).choose p))
        (fun p p' => by rw [map_add, AddMonoidHom.comp_add])) hs p x g hg
    exact ⟨m, fun i hi => (injective_iff_map_eq_zero _).mp (frac_injective _) _ (hm i hi)⟩

/-- **Formula (6.1).**  Let `ξ` be a syndrome of the planon `p`, `u₁`, `u₂` operators that move it by the basis elements `h₁`, `h₂` of `T_a`, and `l` the small closed loop.
The braiding of `p` with the sector of `ζ` is the sum of the violations `ζ(h l)` of the translates of `l`, `h ∈ T_a`. -/
theorem braidingTheory_pair (e : ∀ a : F.Orientation, F.Ta a ≃* Multiplicative (Fin 2 → ℤ)) (a : F.Orientation) (p : F.planonModule a)
    {ξ : LocDual T c.L} {u₁ u₂ : Lat T P₀} {l : c.L} (h : c.IsLoop (pgen (e a) 0) (pgen (e a) 1) ξ u₁ u₂ l) (hp : c.sector ξ = p) (ζ : LocDual T c.L) :
    frac (AddMonoid.exponent P₀) ((c.braidingTheory F e).pair a p (c.sector ζ)) = ∑ᶠ h : F.Ta a, (ζ : Dual c.L) (tr (h : T) • l) :=
  (c.exists_pair F a (e a)).choose_spec p ξ u₁ u₂ l h hp ζ

/-! ### The fusion theory of a code -/

section finite

variable [Group.FG T]

omit [Group.FG T] in
theorem finite_lat {V : Type*} [AddCommGroup V] [Finite V] : Module.Finite (MonoidAlgebra ℤ T) (Lat T V) := by
  let f : V → Lat T V := fun x => (Finsupp.single 1 x : T →₀ V)
  refine ⟨⟨Set.Finite.toFinset (Set.finite_range f), ?_⟩⟩
  rw [Set.Finite.coe_toFinset, eq_top_iff]
  intro x hx
  clear hx
  induction x using Finsupp.induction_linear with
  | zero => exact Submodule.zero_mem _
  | add f g hf hg => exact Submodule.add_mem _ hf hg
  | single h x =>
    have h1 : tr h • f x = (Finsupp.single h x : T →₀ V) := by
      rw [Lat.tr_smul_def]
      exact Finsupp.mapDomain_single.trans (by rw [mul_one])
    have h2 : tr h • f x ∈ Submodule.span (MonoidAlgebra ℤ T) (Set.range f) := Submodule.smul_mem _ _ (Submodule.subset_span ⟨x, rfl⟩)
    rw [h1] at h2; exact h2

/-- a homomorphism, applied to the values -/
def vmap {V V' : Type*} [AddCommGroup V] [AddCommGroup V'] (φ : V →+ V') : Lat T V →ₗ[MonoidAlgebra ℤ T] Lat T V' :=
  linOfTr (Finsupp.mapRange.addMonoidHom φ : (T →₀ V) →+ (T →₀ V')) (fun g x => Lat.ext fun h => by
    rw [Lat.tr_smul_apply]
    change φ ((tr g • x) h) = φ (x (g⁻¹ * h))
    rw [Lat.tr_smul_apply])

/-- the local functionals on a finitely generated module that is annihilated by `n > 0` form a finitely generated module -/
theorem finite_locDual {N : Type*} [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N] [Module.Finite (MonoidAlgebra ℤ T) N] (n : ℕ) [NeZero n]
    (hn : ∀ x : N, n • x = 0) : Module.Finite (MonoidAlgebra ℤ T) (LocDual T N) := by
  have hR : IsNoetherianRing (MonoidAlgebra ℤ T) := Algebra.FiniteType.isNoetherianRing ℤ _
  obtain ⟨k, l, hl⟩ := Module.Finite.exists_fin (R := MonoidAlgebra ℤ T) (M := N)
  let φ : (Fin k → ZMod n) →+ (Fin k → QZ) := (frac n).compLeft (Fin k)
  have hφ : Function.Injective φ := fun v w h => funext fun i => frac_injective n (congrFun h i)
  have : Module.Finite (MonoidAlgebra ℤ T) (Lat T (Fin k → ZMod n)) := finite_lat
  have hmem : ∀ ξ, syn l ξ ∈ LinearMap.range (vmap (T := T) φ) := by
    intro ξ
    choose v hv using fun (g : T) (i : Fin k) => exists_frac n ((ξ : Dual N) (tr g • l i)) (by rw [← map_nsmul, hn, map_zero])
    have hv' : ∀ g, φ (v g) = syn l ξ g := fun g => funext fun i => hv g i
    refine ⟨(Finsupp.ofSupportFinite v ((syn l ξ).finite_support.subset fun g hg h0 => hg ?_) : T →₀ (Fin k → ZMod n)), Lat.ext fun g => hv' g⟩
    exact hφ (by rw [hv', map_zero]; exact h0)
  let f : LocDual T N →ₗ[MonoidAlgebra ℤ T] LinearMap.range (vmap (T := T) φ) := (syn l).codRestrict _ hmem
  refine Module.Finite.of_injective f fun ξ ξ' h => syn_injective l hl (congrArg Subtype.val h)

theorem finite_sectors : Module.Finite (MonoidAlgebra ℤ T) c.Sectors := by
  have hR : IsNoetherianRing (MonoidAlgebra ℤ T) := Algebra.FiniteType.isNoetherianRing ℤ _
  have : Module.Finite (MonoidAlgebra ℤ T) (Lat T P₀) := finite_lat
  have hL : Module.Finite (MonoidAlgebra ℤ T) c.L := inferInstance
  have := finite_locDual (T := T) (N := c.L) (AddMonoid.exponent P₀) fun l => Subtype.ext (Lat.ext fun g => AddMonoid.exponent_nsmul_eq_zero _)
  infer_instance

end finite

/-- The fusion theory of a code on a lattice: `b` is a basis of the translation group, `η : T → ℝ³` the embedding, and there are no nonzero fully mobile sectors. -/
def fusionTheory (b : Basis (Fin 3) ℤ (Additive T)) (η : Additive T →+ (Fin 3 → ℝ)) (hη : LinearIndependent ℝ (η ∘ b))
    (hmob : ∀ x : c.Sectors, Nonempty ((stab x : Subgroup T) ≃* Multiplicative (Fin 3 → ℤ)) → x = 0) : FusionTheory T c.Sectors where
  basis := b
  fg := by
    have h : Module.Finite ℤ (Additive T) := Module.Finite.of_basis b
    have h1 : AddGroup.FG (Additive T) := Module.Finite.iff_addGroup_fg.mp h
    have : Group.FG T := GroupFG.iff_add_fg.mpr h1
    exact c.finite_sectors
  finite_order x := ⟨AddMonoid.exponent P₀, Nat.pos_of_ne_zero AddMonoid.exponent_ne_zero_of_finite, c.nsmul_sectors AddMonoid.exponent_nsmul_eq_zero x⟩
  no_fully_mobile := hmob
  η := η
  η_basis := hη

omit [Finite P₀] in
/-- every plane has a basis `e a`, `T_a ≅ ℤ²` -/
theorem nonempty_basis_Ta (a : F.Orientation) : Nonempty (F.Ta a ≃* Multiplicative (Fin 2 → ℤ)) := by
  have := F.free_T
  have := F.finite_T
  refine equiv_of_finrank_lat ?_
  rw [← F.finrank_spanR, F.spanR_Ta, F.finrank_plane]

/-- **The p-theory of a Pauli code with `L = L^⊥`** on a three-dimensional lattice without nonzero fully mobile sectors: the module of point-like sectors with the
braiding of planons.  `b` is a basis of the translation group, `η : T → ℝ³` the embedding of the lattice, `e a` a basis of `T_a` for every plane `a`. -/
def theory (b : Basis (Fin 3) ℤ (Additive T)) (η : Additive T →+ (Fin 3 → ℝ)) (hη : LinearIndependent ℝ (η ∘ b))
    (hmob : ∀ x : c.Sectors, Nonempty ((stab x : Subgroup T) ≃* Multiplicative (Fin 3 → ℤ)) → x = 0)
    (e : ∀ a : (c.fusionTheory b η hη hmob).Orientation, (c.fusionTheory b η hη hmob).Ta a ≃* Multiplicative (Fin 2 → ℤ)) : PTheory T c.Sectors :=
  c.braidingTheory (c.fusionTheory b η hη hmob) e

/-- **Corollary A1 of `solution.md`, from the code itself.**  Let `c` be a translation-invariant Pauli code with `L = L^⊥` on a three-dimensional lattice, without nonzero
fully mobile sectors, whose planon braiding (6.1) detects every nonzero sector.  Then the set of planon orientations and the groups `C` and `W₁` are finite, and
`C ≅ Hom(W₁, ℚ/ℤ) ≅ W₁`. -/
theorem constraint_group_dual_braiding (b : Basis (Fin 3) ℤ (Additive T)) (η : Additive T →+ (Fin 3 → ℝ)) (hη : LinearIndependent ℝ (η ∘ b))
    (hmob : ∀ x : c.Sectors, Nonempty ((stab x : Subgroup T) ≃* Multiplicative (Fin 3 → ℤ)) → x = 0)
    (e : ∀ a : (c.fusionTheory b η hη hmob).Orientation, (c.fusionTheory b η hη hmob).Ta a ≃* Multiplicative (Fin 2 → ℤ))
    (hP : (c.theory b η hη hmob e).PlanonModular) :
    Finite (c.theory b η hη hmob e).Orientation ∧ Finite (c.theory b η hη hmob e).C ∧ Finite (c.theory b η hη hmob e).W₁ ∧
      Nonempty ((c.theory b η hη hmob e).C ≃+ ((c.theory b η hη hmob e).W₁ →+ QZ)) ∧ Nonempty ((c.theory b η hη hmob e).C ≃+ (c.theory b η hη hmob e).W₁) :=
  c.constraint_group_dual _ hP

end PauliCode

end PC4933
