import LitA2

/-!
Referee R21.  The converse of `LitA2.lean`: every pair `(c, h : c.CSS)` of the package comes from data as in `LitA2.lean`, with `GX = h.PX`, `GZ = h.PZ`, and `h.SX ≅ L_X^*/im(P_Z)`, `h.SZ ≅ L_Z^*/im(P_X)`
as `ℤT`-modules, where `L_X`, `L_Z` are the stabilizers of `X` type and of `Z` type (`eeX`, `eeZ`, `L_eq_sup`).  So the structure `CSS` is neither more nor less than a CSS code.
-/

open Module PC4933

noncomputable section

namespace R21

section converse

variable {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] {c : PauliCode T P₀} (h : c.CSS)

/-- the inclusion of the operators of `X` type -/
def iX : Lat T h.PX →ₗ[MonoidAlgebra ℤ T] Lat T P₀ := PauliCode.vmap h.PX.subtype
def iZ : Lat T h.PZ →ₗ[MonoidAlgebra ℤ T] Lat T P₀ := PauliCode.vmap h.PZ.subtype
/-- the `X` part -/
def rX : Lat T P₀ →ₗ[MonoidAlgebra ℤ T] Lat T h.PX := PauliCode.vmap (h.e.codRestrict h.PX h.e_mem)
def rZ : Lat T P₀ →ₗ[MonoidAlgebra ℤ T] Lat T h.PZ := PauliCode.vmap ((AddMonoidHom.id P₀ - h.e).codRestrict h.PZ h.sub_e_mem)

theorem iX_apply (p : Lat T h.PX) (g : T) : iX h p g = (p g : P₀) := rfl
theorem iZ_apply (p : Lat T h.PZ) (g : T) : iZ h p g = (p g : P₀) := rfl
theorem rX_coe (p : Lat T P₀) (g : T) : (rX h p g : P₀) = h.e (p g) := rfl
theorem rZ_coe (p : Lat T P₀) (g : T) : (rZ h p g : P₀) = p g - h.e (p g) := rfl

theorem rX_iX (p : Lat T h.PX) : rX h (iX h p) = p := Lat.ext fun g => Subtype.ext (h.e_of_mem_X (p g).2)
theorem rX_iZ (p : Lat T h.PZ) : rX h (iZ h p) = 0 := Lat.ext fun g => Subtype.ext (h.e_of_mem_Z (p g).2)
theorem rZ_iX (p : Lat T h.PX) : rZ h (iX h p) = 0 := Lat.ext fun g => Subtype.ext (by
  rw [rZ_coe, iX_apply, h.e_of_mem_X (p g).2, sub_self]; rfl)
theorem rZ_iZ (p : Lat T h.PZ) : rZ h (iZ h p) = p := Lat.ext fun g => Subtype.ext (by
  rw [rZ_coe, iZ_apply, h.e_of_mem_Z (p g).2, sub_zero])
theorem i_add_i (p : Lat T P₀) : iX h (rX h p) + iZ h (rZ h p) = p := Lat.ext fun g => by
  rw [Lat.add_apply, iX_apply, iZ_apply, rX_coe, rZ_coe, add_sub_cancel]

/-- the commutation phase of an operator of `X` type and one of `Z` type in the unit cell -/
def bb : h.PX →+ h.PZ →+ QZ := (AddMonoidHom.compHom' h.PZ.subtype).comp (c.ω₀.comp h.PX.subtype)

theorem bb_apply (x : h.PX) (z : h.PZ) : bb h x z = c.ω₀ x z := rfl

theorem phase_bb (p : Lat T h.PX) (q : Lat T h.PZ) : phase (bb h) p q = comm c.ω₀ (iX h p) (iZ h q) := by unfold phase PC4933.comm; rfl

theorem comm_XX (p q : Lat T h.PX) : comm c.ω₀ (iX h p) (iX h q) = 0 := by unfold PC4933.comm; exact finsum_eq_zero_of_forall_eq_zero fun g => h.commX _ (p g).2 _ (q g).2
theorem comm_ZZ (p q : Lat T h.PZ) : comm c.ω₀ (iZ h p) (iZ h q) = 0 := by unfold PC4933.comm; exact finsum_eq_zero_of_forall_eq_zero fun g => h.commZ _ (p g).2 _ (q g).2

theorem i_mem {l : Lat T P₀} (hl : l ∈ c.L) : iX h (rX h l) ∈ c.L ∧ iZ h (rZ h l) ∈ c.L := by
  have h1 : iX h (rX h l) = h.E l := Lat.ext fun _ => rfl
  have h2 := i_add_i h l
  have h3 : iX h (rX h l) ∈ c.L := by rw [h1]; exact h.E_mem hl
  refine ⟨h3, ?_⟩
  have h4 : iZ h (rZ h l) = l - iX h (rX h l) := eq_sub_of_add_eq' h2
  rw [h4]; exact c.L.sub_mem hl h3

/-- the data of a CSS code in the sense of `LitA2.lean` -/
def toData : CSSCode T h.PX h.PZ where
  b := bb h
  ndX x hx := Subtype.ext (c.nondeg _ fun y => by
    have h1 : c.ω₀ (x : P₀) (h.e y) = 0 := h.commX _ x.2 _ (h.e_mem y)
    have h2 : c.ω₀ (x : P₀) (y - h.e y) = 0 := hx ⟨_, h.sub_e_mem y⟩
    rw [map_sub, h1, sub_zero] at h2; exact h2)
  ndZ z hz := Subtype.ext (c.nondeg _ fun y => by
    have h1 : c.ω₀ (z : P₀) (y - h.e y) = 0 := h.commZ _ z.2 _ (h.sub_e_mem y)
    have h2 : c.ω₀ (h.e y) (z : P₀) = 0 := hz ⟨_, h.e_mem y⟩
    have h3 : c.ω₀ (z : P₀) (h.e y) = 0 := by
      have h4 := c.alt ((z : P₀) + h.e y)
      rw [map_add, map_add, AddMonoidHom.add_apply, AddMonoidHom.add_apply, c.alt, c.alt, h2, add_zero, zero_add] at h4
      simpa using h4
    rw [map_sub, h3, sub_zero] at h1; exact h1)
  LX := c.L.comap (iX h)
  LZ := c.L.comap (iZ h)
  orthX p := by
    constructor
    · intro hp q hq
      exact (phase_bb h p q).trans ((c.lagrangian _).mp hq _ hp)
    · intro hp
      refine (c.lagrangian _).mpr fun l hl => ?_
      rw [← i_add_i h l, comm_add_left, comm_XX, zero_add, c.comm_neg_symm, ← phase_bb, hp _ (i_mem h hl).2, neg_zero]
  orthZ q := by
    constructor
    · intro hq p hp
      exact (phase_bb h p q).trans ((c.lagrangian _).mp hq _ hp)
    · intro hq
      refine (c.lagrangian _).mpr fun l hl => ?_
      rw [← i_add_i h l, comm_add_left, comm_ZZ, add_zero, ← phase_bb, hq _ (i_mem h hl).1]

theorem mem_toData_LX (p : Lat T h.PX) : p ∈ (toData h).LX ↔ iX h p ∈ c.L := Iff.rfl
theorem mem_toData_LZ (p : Lat T h.PZ) : p ∈ (toData h).LZ ↔ iZ h p ∈ c.L := Iff.rfl

def jjX : (toData h).LX →ₗ[MonoidAlgebra ℤ T] c.L := LinearMap.codRestrict c.L (iX h ∘ₗ (toData h).LX.subtype) fun l => l.2
def jjZ : (toData h).LZ →ₗ[MonoidAlgebra ℤ T] c.L := LinearMap.codRestrict c.L (iZ h ∘ₗ (toData h).LZ.subtype) fun l => l.2
def qqX : c.L →ₗ[MonoidAlgebra ℤ T] (toData h).LX := LinearMap.codRestrict _ (rX h ∘ₗ c.L.subtype) fun l => (i_mem h l.2).1
def qqZ : c.L →ₗ[MonoidAlgebra ℤ T] (toData h).LZ := LinearMap.codRestrict _ (rZ h ∘ₗ c.L.subtype) fun l => (i_mem h l.2).2

theorem qqX_jjX (l : (toData h).LX) : qqX h (jjX h l) = l := Subtype.ext (rX_iX h _)
theorem qqZ_jjX (l : (toData h).LX) : qqZ h (jjX h l) = 0 := Subtype.ext (rZ_iX h _)
theorem qqX_jjZ (l : (toData h).LZ) : qqX h (jjZ h l) = 0 := Subtype.ext (rX_iZ h _)
theorem qqZ_jjZ (l : (toData h).LZ) : qqZ h (jjZ h l) = l := Subtype.ext (rZ_iZ h _)
theorem jj_add_jj (l : c.L) : jjX h (qqX h l) + jjZ h (qqZ h l) = l := Subtype.ext (i_add_i h _)

/-- restriction of a syndrome to the stabilizers of `X` type and to those of `Z` type -/
def ψ : LocDual T c.L →ₗ[MonoidAlgebra ℤ T] (toData h).S :=
  ((LinearMap.range (toData h).violX).mkQ ∘ₗ res (jjX h)).prod ((LinearMap.range (toData h).violZ).mkQ ∘ₗ res (jjZ h))

theorem ψ_apply (ζ : LocDual T c.L) : ψ h ζ = ((LinearMap.range (toData h).violX).mkQ (res (jjX h) ζ), (LinearMap.range (toData h).violZ).mkQ (res (jjZ h) ζ)) := rfl

theorem ψ_surjective : Function.Surjective (ψ h) := by
  rintro ⟨x, z⟩
  obtain ⟨α, rfl⟩ := Submodule.mkQ_surjective _ x
  obtain ⟨β, rfl⟩ := Submodule.mkQ_surjective _ z
  refine ⟨res (qqX h) α + res (qqZ h) β, ?_⟩
  rw [ψ_apply]
  have h1 : res (jjX h) (res (qqX h) α + res (qqZ h) β) = α := Subtype.ext (Dual.ext fun l => by
    change (α : Dual (toData h).LX) (qqX h (jjX h l)) + (β : Dual (toData h).LZ) (qqZ h (jjX h l)) = _
    rw [qqX_jjX, qqZ_jjX, map_zero, add_zero])
  have h2 : res (jjZ h) (res (qqX h) α + res (qqZ h) β) = β := Subtype.ext (Dual.ext fun l => by
    change (α : Dual (toData h).LX) (qqX h (jjZ h l)) + (β : Dual (toData h).LZ) (qqZ h (jjZ h l)) = _
    rw [qqX_jjZ, qqZ_jjZ, map_zero, zero_add])
  rw [h1, h2]

theorem res_creat_XX (p : Lat T P₀) : res (jjX h) (c.creat p) = (toData h).violX (rZ h p) := Subtype.ext (Dual.ext fun l => by
  refine Eq.trans ?_ (phase_bb h _ _).symm
  change comm c.ω₀ (iX h (l : Lat T h.PX)) p = comm c.ω₀ (iX h (l : Lat T h.PX)) (iZ h (rZ h p))
  conv_lhs => rw [← i_add_i h p, comm_add_right, comm_XX, zero_add])

theorem res_creat_ZZ (p : Lat T P₀) : res (jjZ h) (c.creat p) = (toData h).violZ (-(rX h p)) := Subtype.ext (Dual.ext fun l => by
  rw [map_neg]
  refine Eq.trans ?_ (congrArg Neg.neg (phase_bb h _ _)).symm
  change comm c.ω₀ (iZ h (l : Lat T h.PZ)) p = - comm c.ω₀ (iX h (rX h p)) (iZ h (l : Lat T h.PZ))
  conv_lhs => rw [← i_add_i h p, comm_add_right, comm_ZZ, add_zero, c.comm_neg_symm])

theorem ker_ψ : LinearMap.range c.creat = LinearMap.ker (ψ h) := by
  ext ζ
  rw [LinearMap.mem_ker, ψ_apply, Prod.mk_eq_zero, Submodule.mkQ_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero, Submodule.Quotient.mk_eq_zero]
  constructor
  · rintro ⟨p, rfl⟩
    exact ⟨⟨_, (res_creat_XX h p).symm⟩, ⟨_, (res_creat_ZZ h p).symm⟩⟩
  · rintro ⟨⟨q, hq⟩, ⟨p, hp⟩⟩
    refine ⟨iX h (-p) + iZ h q, ?_⟩
    have h1 : rZ h (iX h (-p) + iZ h q) = q := by rw [map_add, rZ_iX, rZ_iZ, zero_add]
    have h2 : -(rX h (iX h (-p) + iZ h q)) = p := by rw [map_add, rX_iX, rX_iZ, add_zero, neg_neg]
    have h3 := res_creat_XX h (iX h (-p) + iZ h q)
    have h4 := res_creat_ZZ h (iX h (-p) + iZ h q)
    rw [h1, hq] at h3
    rw [h2, hp] at h4
    refine Subtype.ext (Dual.ext fun l => ?_)
    have h5 := DFunLike.congr_fun (congrArg Subtype.val h3) (qqX h l)
    have h6 := DFunLike.congr_fun (congrArg Subtype.val h4) (qqZ h l)
    rw [res_apply, res_apply] at h5 h6
    calc (c.creat (iX h (-p) + iZ h q) : Dual c.L) l = (c.creat (iX h (-p) + iZ h q) : Dual c.L) (jjX h (qqX h l) + jjZ h (qqZ h l)) := by rw [jj_add_jj]
      _ = (c.creat (iX h (-p) + iZ h q) : Dual c.L) (jjX h (qqX h l)) + (c.creat (iX h (-p) + iZ h q) : Dual c.L) (jjZ h (qqZ h l)) := map_add (c.creat (iX h (-p) + iZ h q) : Dual c.L) _ _
      _ = (ζ : Dual c.L) (jjX h (qqX h l)) + (ζ : Dual c.L) (jjZ h (qqZ h l)) := by rw [h5, h6]
      _ = (ζ : Dual c.L) l := by rw [← map_add, jj_add_jj]

/-- `S = L^*/im(P) ≅ S_X ⊕ S_Z` -/
def ee : c.Sectors ≃ₗ[MonoidAlgebra ℤ T] (toData h).S := (Submodule.quotEquivOfEq _ _ (ker_ψ h)).trans ((ψ h).quotKerEquivOfSurjective (ψ_surjective h))

theorem ee_mkQ (ζ : LocDual T c.L) : ee h ((LinearMap.range c.creat).mkQ ζ) = ψ h ζ := rfl

theorem ee_SX {x : c.Sectors} (hx : x ∈ h.SX) : (ee h x).2 = 0 := by
  obtain ⟨ζ, hζ, rfl⟩ := hx
  have h0 : res (jjZ h) ζ = 0 := Subtype.ext (Dual.ext fun l => hζ (jjZ h l) fun g => ((l : Lat T h.PZ) g).2)
  change (LinearMap.range (toData h).violZ).mkQ (res (jjZ h) ζ) = 0
  rw [h0, map_zero]

theorem ee_SZ {x : c.Sectors} (hx : x ∈ h.SZ) : (ee h x).1 = 0 := by
  obtain ⟨ζ, hζ, rfl⟩ := hx
  have h0 : res (jjX h) ζ = 0 := Subtype.ext (Dual.ext fun l => hζ (jjX h l) fun g => ((l : Lat T h.PX) g).2)
  change (LinearMap.range (toData h).violX).mkQ (res (jjX h) ζ) = 0
  rw [h0, map_zero]

theorem mem_SX_iff' (x : c.Sectors) : x ∈ h.SX ↔ (ee h x).2 = 0 := by
  refine ⟨ee_SX h, fun h' => ?_⟩
  obtain ⟨y, hy, z, hz, rfl⟩ := Submodule.mem_sup.mp ((codisjoint_iff.mp h.isCompl.codisjoint) ▸ Submodule.mem_top : x ∈ h.SX ⊔ h.SZ)
  have h1 : ee h z = 0 := Prod.ext (ee_SZ h hz) (by
    rw [map_add, Prod.snd_add, ee_SX h hy, zero_add] at h'; exact h')
  rw [(map_eq_zero_iff (ee h) (ee h).injective).mp h1, add_zero]; exact hy

theorem mem_SZ_iff' (x : c.Sectors) : x ∈ h.SZ ↔ (ee h x).1 = 0 := by
  refine ⟨ee_SZ h, fun h' => ?_⟩
  obtain ⟨y, hy, z, hz, rfl⟩ := Submodule.mem_sup.mp ((codisjoint_iff.mp h.isCompl.codisjoint) ▸ Submodule.mem_top : x ∈ h.SX ⊔ h.SZ)
  have h1 : ee h y = 0 := Prod.ext (by
    rw [map_add, Prod.fst_add, ee_SZ h hz, add_zero] at h'; exact h') (ee_SX h hy)
  rw [(map_eq_zero_iff (ee h) (ee h).injective).mp h1, zero_add]; exact hz

/-- **for every CSS structure of the package, `h.SX` is `L_X^*/im(P_Z)`** -/
def eeX : h.SX ≃ₗ[MonoidAlgebra ℤ T] (toData h).SX := LinearEquiv.ofBijective (LinearMap.fst _ (toData h).SX (toData h).SZ ∘ₗ (ee h).toLinearMap ∘ₗ h.SX.subtype) (by
  constructor
  · refine (injective_iff_map_eq_zero _).mpr fun x hx => Subtype.ext ((map_eq_zero_iff (ee h) (ee h).injective).mp (Prod.ext hx (ee_SX h x.2)))
  · intro x
    refine ⟨⟨(ee h).symm (x, 0), (mem_SX_iff' h _).mpr (by rw [(ee h).apply_symm_apply])⟩, ?_⟩
    change (ee h ((ee h).symm (x, 0))).1 = x
    rw [(ee h).apply_symm_apply])

/-- **for every CSS structure of the package, `h.SZ` is `L_Z^*/im(P_X)`** -/
def eeZ : h.SZ ≃ₗ[MonoidAlgebra ℤ T] (toData h).SZ := LinearEquiv.ofBijective (LinearMap.snd _ (toData h).SX (toData h).SZ ∘ₗ (ee h).toLinearMap ∘ₗ h.SZ.subtype) (by
  constructor
  · refine (injective_iff_map_eq_zero _).mpr fun x hx => Subtype.ext ((map_eq_zero_iff (ee h) (ee h).injective).mp (Prod.ext (ee_SZ h x.2) hx))
  · intro z
    refine ⟨⟨(ee h).symm (0, z), (mem_SZ_iff' h _).mpr (by rw [(ee h).apply_symm_apply])⟩, ?_⟩
    change (ee h ((ee h).symm (0, z))).2 = z
    rw [(ee h).apply_symm_apply])

/-- on classes of syndromes `eeX` is the restriction to the stabilizers of `X` type -/
theorem eeX_mk (ζ : LocDual T c.L) (hζ : ζ ∈ c.unviolated h.PZ) :
    eeX h ⟨(LinearMap.range c.creat).mkQ ζ, ⟨ζ, hζ, rfl⟩⟩ = (LinearMap.range (toData h).violX).mkQ (res (jjX h) ζ) := rfl

/-- `L_X` of the package's code: the stabilizers with values in `PX` -/
theorem L_eq_sup : c.L = (toData h).LX.map (iX h) ⊔ (toData h).LZ.map (iZ h) := by
  refine le_antisymm (fun l hl => ?_) (sup_le ?_ ?_)
  · rw [← i_add_i h l]
    exact Submodule.add_mem_sup ⟨_, (i_mem h hl).1, rfl⟩ ⟨_, (i_mem h hl).2, rfl⟩
  · rintro _ ⟨p, hp, rfl⟩; exact hp
  · rintro _ ⟨p, hp, rfl⟩; exact hp

end converse

end R21

#print axioms R21.eeX
#print axioms R21.eeZ
#print axioms R21.L_eq_sup
