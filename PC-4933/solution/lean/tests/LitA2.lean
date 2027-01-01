import PC4933.Css

/-!
Referee R21.  **Corollary A2 of `solution.md` written down once more from the text** (Sections 0, 1, 6), without `CSS`, `SX`, `SZ`, `unviolated`, `Coker`, `QuotSum`, `CPart`, `W₁Part` of `Css.lean` in any definition or
statement that occurs in `CSSCode.corollary_A2`, and derived from `PauliCode.css_constraint_group_dual`.

* `GX`, `GZ`: the Pauli operators of `X` type and of `Z` type of one unit cell, finite abelian groups with a commutation phase `b : GX × GZ → ℚ/ℤ` that is nondegenerate on both sides;
  `P_X = ⊕_T GX`, `P_Z = ⊕_T GZ` (finitely supported operators); operators of the same type commute;
* `L = L_X ⊕ L_Z`, `L_X ⊂ P_X`, `L_Z ⊂ P_Z`, and `L = L^⊥`, which means `L_X = L_Z^⊥` and `L_Z = L_X^⊥` (`CSSCode`);
* `S_X = L_X^* / im(P_Z)`, `S_Z = L_Z^* / im(P_X)`, `S = S_X ⊕ S_Z`, where `N^*` is the package's `LocDual T N`;
* for a p-theory on `S`: `K_a^X = {x ∈ S_X | (x, 0) ∈ K_a}`, `S_a^X = {x ∈ S_X | (x, 0) ∈ S_a}`, `C_X = (⊕_a S_X / K_a^X) / S_X`, `W₁^X = S_X / Σ_a S_a^X`, and the same with `Z`.

On the way: `D.css.SX ≅ L_X^*/im(P_Z)` and `D.css.SZ ≅ L_Z^*/im(P_X)` for the code `D.code` that belongs to these data (`CSSCode.eX`, `CSSCode.eZ`).
-/

open Module PC4933

noncomputable section

namespace R21

section codes

universe u v w

variable {T : Type u} [CommGroup T] {GX : Type v} {GZ : Type w} [AddCommGroup GX] [AddCommGroup GZ]

/-! ## The definitions -/

/-- the commutation phase of an operator `p` of `X` type with an operator `q` of `Z` type: the sum of the phases of all unit cells -/
def phase (b : GX →+ GZ →+ QZ) (p : Lat T GX) (q : Lat T GZ) : QZ := ∑ᶠ g : T, b (p g) (q g)

variable (T GX GZ) in
/-- a translation-invariant CSS code with `L = L^⊥`, given by its stabilizers of `X` type and of `Z` type -/
structure CSSCode where
  b : GX →+ GZ →+ QZ
  ndX : ∀ x, (∀ z, b x z = 0) → x = 0
  ndZ : ∀ z, (∀ x, b x z = 0) → z = 0
  LX : Submodule (MonoidAlgebra ℤ T) (Lat T GX)
  LZ : Submodule (MonoidAlgebra ℤ T) (Lat T GZ)
  /-- `L_X = L_Z^⊥` -/
  orthX : ∀ p, p ∈ LX ↔ ∀ q ∈ LZ, phase b p q = 0
  /-- `L_Z = L_X^⊥` -/
  orthZ : ∀ q, q ∈ LZ ↔ ∀ p ∈ LX, phase b p q = 0

/-- the commutation form on `GX ⊕ GZ`; operators of the same type commute -/
def form (b : GX →+ GZ →+ QZ) : GX × GZ →+ GX × GZ →+ QZ :=
  AddMonoidHom.mk' (fun u => AddMonoidHom.mk' (fun v => b u.1 v.2 - b v.1 u.2) (fun v v' => by
      change b u.1 (v.2 + v'.2) - b (v.1 + v'.1) u.2 = _
      rw [map_add, map_add, AddMonoidHom.add_apply]; abel))
    (fun u u' => AddMonoidHom.ext fun v => by
      change b (u.1 + u'.1) v.2 - b v.1 (u.2 + u'.2) = (b u.1 v.2 - b v.1 u.2) + (b u'.1 v.2 - b v.1 u'.2)
      rw [map_add, map_add, AddMonoidHom.add_apply]; abel)

theorem form_apply (b : GX →+ GZ →+ QZ) (u v : GX × GZ) : form b u v = b u.1 v.2 - b v.1 u.2 := rfl

/-- an operator of `X` type as a Pauli operator -/
def inX : Lat T GX →ₗ[MonoidAlgebra ℤ T] Lat T (GX × GZ) := PauliCode.vmap (AddMonoidHom.inl GX GZ)
/-- an operator of `Z` type as a Pauli operator -/
def inZ : Lat T GZ →ₗ[MonoidAlgebra ℤ T] Lat T (GX × GZ) := PauliCode.vmap (AddMonoidHom.inr GX GZ)
/-- the `X` part -/
def toX : Lat T (GX × GZ) →ₗ[MonoidAlgebra ℤ T] Lat T GX := PauliCode.vmap (AddMonoidHom.fst GX GZ)
/-- the `Z` part -/
def toZ : Lat T (GX × GZ) →ₗ[MonoidAlgebra ℤ T] Lat T GZ := PauliCode.vmap (AddMonoidHom.snd GX GZ)

theorem inX_apply (p : Lat T GX) (g : T) : (inX p : Lat T (GX × GZ)) g = (p g, 0) := rfl
theorem inZ_apply (q : Lat T GZ) (g : T) : (inZ q : Lat T (GX × GZ)) g = (0, q g) := rfl
theorem toX_apply (p : Lat T (GX × GZ)) (g : T) : toX p g = (p g).1 := rfl
theorem toZ_apply (p : Lat T (GX × GZ)) (g : T) : toZ p g = (p g).2 := rfl

theorem toX_inX (p : Lat T GX) : toX (inX p : Lat T (GX × GZ)) = p := Lat.ext fun _ => rfl
theorem toZ_inX (p : Lat T GX) : toZ (inX p : Lat T (GX × GZ)) = 0 := Lat.ext fun _ => rfl
theorem toX_inZ (q : Lat T GZ) : toX (inZ q : Lat T (GX × GZ)) = 0 := Lat.ext fun _ => rfl
theorem toZ_inZ (q : Lat T GZ) : toZ (inZ q : Lat T (GX × GZ)) = q := Lat.ext fun _ => rfl
theorem in_add_in (p : Lat T (GX × GZ)) : inX (toX p) + inZ (toZ p) = p := Lat.ext fun g => by
  rw [Lat.add_apply, inX_apply, inZ_apply, toX_apply, toZ_apply, Prod.mk_add_mk, add_zero, zero_add]

theorem phase_eq_comm (b : GX →+ GZ →+ QZ) (p : Lat T GX) (q : Lat T GZ) : phase b p q = comm (form b) (inX p) (inZ q) := by
  unfold phase PC4933.comm
  refine finsum_congr fun g => ?_
  rw [form_apply, inX_apply, inZ_apply]
  change _ = b (p g) (q g) - b 0 0
  rw [map_zero, sub_zero]

theorem phase_zero_left (b : GX →+ GZ →+ QZ) (q : Lat T GZ) : phase b (0 : Lat T GX) q = 0 :=
  finsum_eq_zero_of_forall_eq_zero fun g => by rw [Lat.zero_apply, map_zero, AddMonoidHom.zero_apply]
theorem phase_zero_right (b : GX →+ GZ →+ QZ) (p : Lat T GX) : phase b p (0 : Lat T GZ) = 0 :=
  finsum_eq_zero_of_forall_eq_zero fun g => by rw [Lat.zero_apply, map_zero]

/-- the commutation phase of two Pauli operators -/
theorem comm_form (b : GX →+ GZ →+ QZ) (p q : Lat T (GX × GZ)) : comm (form b) p q = phase b (toX p) (toZ q) - phase b (toX q) (toZ p) := by
  have h1 : ∀ p p' : Lat T GX, comm (form b) (inX p) (inX p') = 0 := fun p p' => by
    unfold PC4933.comm
    exact finsum_eq_zero_of_forall_eq_zero fun g => by
      rw [form_apply, inX_apply, inX_apply]
      change b (p g) 0 - b (p' g) 0 = 0
      rw [map_zero, map_zero, sub_zero]
  have h2 : ∀ q q' : Lat T GZ, comm (form b) (inZ q) (inZ q') = 0 := fun q q' => by
    unfold PC4933.comm
    exact finsum_eq_zero_of_forall_eq_zero fun g => by
      rw [form_apply, inZ_apply, inZ_apply]
      change b 0 (q' g) - b 0 (q g) = 0
      rw [map_zero, AddMonoidHom.zero_apply, AddMonoidHom.zero_apply, sub_zero]
  have h3 : ∀ (q : Lat T GZ) (p : Lat T GX), comm (form b) (inZ q) (inX p) = - phase b p q := fun q p => by
    unfold PC4933.comm phase
    rw [← finsum_neg_distrib]
    refine finsum_congr fun g => ?_
    rw [form_apply, inX_apply, inZ_apply]
    change b 0 0 - b (p g) (q g) = _
    rw [map_zero, zero_sub]
  conv_lhs => rw [← in_add_in p, ← in_add_in q]
  rw [comm_add_left, comm_add_right, comm_add_right, h1, h2, h3, ← phase_eq_comm, zero_add, add_zero, sub_eq_add_neg]

/-- pull back of local functionals -/
def res {N N' : Type*} [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N] [AddCommGroup N'] [Module (MonoidAlgebra ℤ T) N'] (f : N →ₗ[MonoidAlgebra ℤ T] N') :
    LocDual T N' →ₗ[MonoidAlgebra ℤ T] LocDual T N :=
  linOfTr (AddMonoidHom.mk' (fun ζ => ⟨toDual (AddMonoidHom.comp ((ζ : Dual N') : N' →+ QZ) f.toAddMonoidHom), fun l => (ζ.2 (f l)).subset fun g hg => by
      change (ζ : Dual N') (tr g • f l) ≠ 0
      rw [← map_smul]; exact hg⟩) (fun _ _ => rfl)) (fun g ζ => Subtype.ext (Dual.ext fun l => by
    change (tr g • (ζ : Dual N')) (f l) = (tr g • toDual (AddMonoidHom.comp ((ζ : Dual N') : N' →+ QZ) f.toAddMonoidHom)) l
    rw [Dual.tr_smul_apply, Dual.tr_smul_apply]
    exact congrArg (ζ : Dual N') (map_smul f _ l).symm))

theorem res_apply {N N' : Type*} [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N] [AddCommGroup N'] [Module (MonoidAlgebra ℤ T) N'] (f : N →ₗ[MonoidAlgebra ℤ T] N')
    (ζ : LocDual T N') (l : N) : (res f ζ : Dual N) l = (ζ : Dual N') (f l) := rfl

/-- `(⊕_a N / K_a) / N`, where `N` is embedded by `x ↦ (x mod K_a)_a` (the index set will be finite) -/
abbrev CokerDiag {R A N : Type*} [Ring R] [AddCommGroup N] [Module R N] (K : A → Submodule R N) := (∀ a, N ⧸ K a) ⧸ LinearMap.range (LinearMap.pi fun a => (K a).mkQ)
/-- `N / Σ_a N_a` -/
abbrev ModSum {R A N : Type*} [Ring R] [AddCommGroup N] [Module R N] (L : A → Submodule R N) := N ⧸ ⨆ a, L a

namespace CSSCode

variable (D : CSSCode T GX GZ)

theorem phase_X (p : Lat T GX) (q : Lat T GZ) : phase D.b p q = comm (form D.b) (inX p) (inZ q) := phase_eq_comm D.b p q

/-- the violations of the stabilizers of `X` type by an operator `q` of `Z` type -/
def violX : Lat T GZ →ₗ[MonoidAlgebra ℤ T] LocDual T D.LX :=
  linOfTr (AddMonoidHom.mk' (fun q => ⟨toDual (AddMonoidHom.mk' (fun l : D.LX => phase D.b (l : Lat T GX) q) (fun l l' => by
      rw [phase_X, phase_X, phase_X, Submodule.coe_add, map_add, comm_add_left])), fun l => by
      refine (comm_local (form D.b) (inX (l : Lat T GX)) (inZ q)).subset fun g hg => ?_
      change comm (form D.b) (tr g • inX (l : Lat T GX)) (inZ q) ≠ 0
      rw [← map_smul, ← phase_X]; exact hg⟩)
    (fun q q' => Subtype.ext (Dual.ext fun l => by
      change phase D.b (l : Lat T GX) (q + q') = phase D.b (l : Lat T GX) q + phase D.b (l : Lat T GX) q'
      rw [phase_X, phase_X, phase_X, map_add, comm_add_right])))
    (fun g q => Subtype.ext (Dual.ext fun l => by
      refine Eq.trans ?_ (Dual.tr_smul_apply g _ l).symm
      change phase D.b (l : Lat T GX) (tr g • q) = phase D.b (tr g⁻¹ • (l : Lat T GX)) q
      rw [phase_X, phase_X, map_smul, map_smul, comm_tr_left, inv_inv]))

theorem violX_apply (q : Lat T GZ) (l : D.LX) : (D.violX q : Dual D.LX) l = phase D.b (l : Lat T GX) q := rfl

/-- the violations of the stabilizers of `Z` type by an operator `p` of `X` type -/
def violZ : Lat T GX →ₗ[MonoidAlgebra ℤ T] LocDual T D.LZ :=
  linOfTr (AddMonoidHom.mk' (fun p => ⟨toDual (AddMonoidHom.mk' (fun l : D.LZ => phase D.b p (l : Lat T GZ)) (fun l l' => by
      rw [phase_X, phase_X, phase_X, Submodule.coe_add, map_add, comm_add_right])), fun l => by
      refine ((comm_local (form D.b) (inX p) (inZ (l : Lat T GZ))).preimage (f := fun g : T => g⁻¹) inv_injective.injOn).subset fun g hg => ?_
      change comm (form D.b) (tr g⁻¹ • inX p) (inZ (l : Lat T GZ)) ≠ 0
      rw [comm_tr_left, inv_inv, ← map_smul, ← phase_X]; exact hg⟩)
    (fun p p' => Subtype.ext (Dual.ext fun l => by
      change phase D.b (p + p') (l : Lat T GZ) = phase D.b p (l : Lat T GZ) + phase D.b p' (l : Lat T GZ)
      rw [phase_X, phase_X, phase_X, map_add, comm_add_left])))
    (fun g p => Subtype.ext (Dual.ext fun l => by
      refine Eq.trans ?_ (Dual.tr_smul_apply g _ l).symm
      change phase D.b (tr g • p) (l : Lat T GZ) = phase D.b p (tr g⁻¹ • (l : Lat T GZ))
      rw [phase_X, phase_X, map_smul, map_smul, comm_tr_left]))

theorem violZ_apply (p : Lat T GX) (l : D.LZ) : (D.violZ p : Dual D.LZ) l = phase D.b p (l : Lat T GZ) := rfl

/-- `S_X = L_X^* / im(P_Z)` -/
abbrev SX := LocDual T D.LX ⧸ LinearMap.range D.violX
/-- `S_Z = L_Z^* / im(P_X)` -/
abbrev SZ := LocDual T D.LZ ⧸ LinearMap.range D.violZ
/-- `S = S_X ⊕ S_Z` -/
abbrev S := D.SX × D.SZ

variable (P : PTheory T D.S)

/-- `K_a^X` -/
def KX (a : P.Orientation) : Submodule (MonoidAlgebra ℤ T) D.SX := (P.K a).comap (LinearMap.inl _ D.SX D.SZ)
/-- `K_a^Z` -/
def KZ (a : P.Orientation) : Submodule (MonoidAlgebra ℤ T) D.SZ := (P.K a).comap (LinearMap.inr _ D.SX D.SZ)
/-- `S_a^X` -/
def SaX (a : P.Orientation) : Submodule (MonoidAlgebra ℤ T) D.SX := (P.planonModule a).comap (LinearMap.inl _ D.SX D.SZ)
/-- `S_a^Z` -/
def SaZ (a : P.Orientation) : Submodule (MonoidAlgebra ℤ T) D.SZ := (P.planonModule a).comap (LinearMap.inr _ D.SX D.SZ)

theorem mem_KX (a : P.Orientation) (x : D.SX) : x ∈ D.KX P a ↔ ((x, 0) : D.S) ∈ P.K a := Iff.rfl
theorem mem_KZ (a : P.Orientation) (z : D.SZ) : z ∈ D.KZ P a ↔ ((0, z) : D.S) ∈ P.K a := Iff.rfl
theorem mem_SaX (a : P.Orientation) (x : D.SX) : x ∈ D.SaX P a ↔ ((x, 0) : D.S) ∈ P.planonModule a := Iff.rfl
theorem mem_SaZ (a : P.Orientation) (z : D.SZ) : z ∈ D.SaZ P a ↔ ((0, z) : D.S) ∈ P.planonModule a := Iff.rfl

/-- `C_X = (⊕_a S_X / K_a^X) / S_X` -/
abbrev CX := CokerDiag (D.KX P)
/-- `C_Z = (⊕_a S_Z / K_a^Z) / S_Z` -/
abbrev CZ := CokerDiag (D.KZ P)
/-- `W₁^X = S_X / Σ_a S_a^X` -/
abbrev WX := ModSum (D.SaX P)
/-- `W₁^Z = S_Z / Σ_a S_a^Z` -/
abbrev WZ := ModSum (D.SaZ P)

/-! ## The code as a `PauliCode` with a `CSS` structure -/

/-- the stabilizer group `L = L_X ⊕ L_Z` -/
def L : Submodule (MonoidAlgebra ℤ T) (Lat T (GX × GZ)) := D.LX.comap toX ⊓ D.LZ.comap toZ

theorem mem_L (p : Lat T (GX × GZ)) : p ∈ D.L ↔ toX p ∈ D.LX ∧ toZ p ∈ D.LZ := Iff.rfl

theorem inX_mem {p : Lat T GX} (h : p ∈ D.LX) : (inX p : Lat T (GX × GZ)) ∈ D.L := (D.mem_L _).mpr ⟨by rw [toX_inX]; exact h, by rw [toZ_inX]; exact Submodule.zero_mem _⟩
theorem inZ_mem {q : Lat T GZ} (h : q ∈ D.LZ) : (inZ q : Lat T (GX × GZ)) ∈ D.L := (D.mem_L _).mpr ⟨by rw [toX_inZ]; exact Submodule.zero_mem _, by rw [toZ_inZ]; exact h⟩

/-- the code in the sense of the package -/
def code : PauliCode T (GX × GZ) where
  ω₀ := form D.b
  alt u := by rw [form_apply, sub_self]
  nondeg u h := by
    refine Prod.ext (D.ndX _ fun z => ?_) (D.ndZ _ fun x => ?_)
    · have h1 := h (0, z)
      rw [form_apply] at h1
      change D.b u.1 z - D.b 0 u.2 = 0 at h1
      rwa [map_zero, AddMonoidHom.zero_apply, sub_zero] at h1
    · have h1 := h (x, 0)
      rw [form_apply] at h1
      change D.b u.1 0 - D.b x u.2 = 0 at h1
      rwa [map_zero, zero_sub, neg_eq_zero] at h1
  L := D.L
  lagrangian p := by
    constructor
    · intro hp l hl
      rw [comm_form, (D.orthZ _).mp hp.2 _ hl.1, (D.orthX _).mp hp.1 _ hl.2, sub_zero]
    · intro h
      refine (D.mem_L p).mpr ⟨(D.orthX _).mpr fun q hq => ?_, (D.orthZ _).mpr fun q hq => ?_⟩
      · have h1 := h _ (D.inZ_mem hq)
        rw [comm_form, toX_inZ, toZ_inZ, phase_zero_left, zero_sub, neg_eq_zero] at h1
        exact h1
      · have h1 := h _ (D.inX_mem hq)
        rw [comm_form, toX_inX, toZ_inX, phase_zero_right, sub_zero] at h1
        exact h1

/-- its `CSS` structure: `X` type means that the second component is zero -/
def css : D.code.CSS where
  PX := (AddMonoidHom.snd GX GZ).ker
  PZ := (AddMonoidHom.fst GX GZ).ker
  compl := by
    constructor
    · rw [AddSubgroup.disjoint_def]
      intro u h1 h2
      exact Prod.ext h2 h1
    · rw [codisjoint_iff, eq_top_iff]
      intro u _
      exact AddSubgroup.mem_sup.mpr ⟨(u.1, 0), rfl, (0, u.2), rfl, by rw [Prod.mk_add_mk, add_zero, zero_add]⟩
  commX := fun u hu v hv => by
    change D.b u.1 v.2 - D.b v.1 u.2 = 0
    rw [show u.2 = 0 from hu, show v.2 = 0 from hv, map_zero, map_zero, sub_zero]
  commZ := fun u hu v hv => by
    change D.b u.1 v.2 - D.b v.1 u.2 = 0
    rw [show u.1 = 0 from hu, show v.1 = 0 from hv, map_zero, AddMonoidHom.zero_apply, AddMonoidHom.zero_apply, sub_zero]
  split := fun l hl => ⟨inX (toX l), D.inX_mem hl.1, inZ (toZ l), D.inZ_mem hl.2, fun _ => rfl, fun _ => rfl, (in_add_in l).symm⟩

/-! ## `S = L^*/im(P)` is `S_X ⊕ S_Z` -/

def jX : D.LX →ₗ[MonoidAlgebra ℤ T] D.code.L := LinearMap.codRestrict D.code.L (inX ∘ₗ D.LX.subtype) fun l => D.inX_mem l.2
def jZ : D.LZ →ₗ[MonoidAlgebra ℤ T] D.code.L := LinearMap.codRestrict D.code.L (inZ ∘ₗ D.LZ.subtype) fun l => D.inZ_mem l.2
def qX : D.code.L →ₗ[MonoidAlgebra ℤ T] D.LX := LinearMap.codRestrict D.LX (toX ∘ₗ D.code.L.subtype) fun l => l.2.1
def qZ : D.code.L →ₗ[MonoidAlgebra ℤ T] D.LZ := LinearMap.codRestrict D.LZ (toZ ∘ₗ D.code.L.subtype) fun l => l.2.2

theorem jX_coe (l : D.LX) : (D.jX l : Lat T (GX × GZ)) = inX (l : Lat T GX) := rfl
theorem jZ_coe (l : D.LZ) : (D.jZ l : Lat T (GX × GZ)) = inZ (l : Lat T GZ) := rfl
theorem qX_jX (l : D.LX) : D.qX (D.jX l) = l := Subtype.ext (toX_inX _)
theorem qZ_jX (l : D.LX) : D.qZ (D.jX l) = 0 := Subtype.ext (toZ_inX _)
theorem qX_jZ (l : D.LZ) : D.qX (D.jZ l) = 0 := Subtype.ext (toX_inZ _)
theorem qZ_jZ (l : D.LZ) : D.qZ (D.jZ l) = l := Subtype.ext (toZ_inZ _)
theorem j_add_j (l : D.code.L) : D.jX (D.qX l) + D.jZ (D.qZ l) = l := Subtype.ext (in_add_in _)

/-- restriction of a syndrome to the stabilizers of `X` type and to those of `Z` type -/
def φ : LocDual T D.code.L →ₗ[MonoidAlgebra ℤ T] D.S :=
  ((LinearMap.range D.violX).mkQ ∘ₗ res D.jX).prod ((LinearMap.range D.violZ).mkQ ∘ₗ res D.jZ)

theorem φ_apply (ζ : LocDual T D.code.L) : D.φ ζ = ((LinearMap.range D.violX).mkQ (res D.jX ζ), (LinearMap.range D.violZ).mkQ (res D.jZ ζ)) := rfl

theorem φ_surjective : Function.Surjective D.φ := by
  rintro ⟨x, z⟩
  obtain ⟨α, rfl⟩ := Submodule.mkQ_surjective _ x
  obtain ⟨β, rfl⟩ := Submodule.mkQ_surjective _ z
  refine ⟨res D.qX α + res D.qZ β, ?_⟩
  rw [φ_apply]
  have h1 : res D.jX (res D.qX α + res D.qZ β) = α := Subtype.ext (Dual.ext fun l => by
    change (α : Dual D.LX) (D.qX (D.jX l)) + (β : Dual D.LZ) (D.qZ (D.jX l)) = _
    rw [qX_jX, qZ_jX, map_zero, add_zero])
  have h2 : res D.jZ (res D.qX α + res D.qZ β) = β := Subtype.ext (Dual.ext fun l => by
    change (α : Dual D.LX) (D.qX (D.jZ l)) + (β : Dual D.LZ) (D.qZ (D.jZ l)) = _
    rw [qX_jZ, qZ_jZ, map_zero, zero_add])
  rw [h1, h2]

theorem res_creat_X (p : Lat T (GX × GZ)) : res D.jX (D.code.creat p) = D.violX (toZ p) := Subtype.ext (Dual.ext fun l => by
  rw [res_apply, PauliCode.creat_apply, violX_apply]
  change comm (form D.b) (inX (l : Lat T GX)) p = _
  rw [comm_form, toX_inX, toZ_inX, phase_zero_right, sub_zero])

theorem res_creat_Z (p : Lat T (GX × GZ)) : res D.jZ (D.code.creat p) = D.violZ (-(toX p)) := Subtype.ext (Dual.ext fun l => by
  rw [map_neg, res_apply, PauliCode.creat_apply]
  change comm (form D.b) (inZ (l : Lat T GZ)) p = -(phase D.b (toX p) (l : Lat T GZ))
  rw [comm_form, toX_inZ, toZ_inZ, phase_zero_left, zero_sub])

theorem ker_φ : LinearMap.range D.code.creat = LinearMap.ker D.φ := by
  ext ζ
  rw [LinearMap.mem_ker, φ_apply, Prod.mk_eq_zero, Submodule.mkQ_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero, Submodule.Quotient.mk_eq_zero]
  constructor
  · rintro ⟨p, rfl⟩
    exact ⟨⟨_, (D.res_creat_X p).symm⟩, ⟨_, (D.res_creat_Z p).symm⟩⟩
  · rintro ⟨⟨q, hq⟩, ⟨p, hp⟩⟩
    refine ⟨inX (-p) + inZ q, ?_⟩
    have h1 : toZ (inX (-p) + inZ q : Lat T (GX × GZ)) = q := by rw [map_add, toZ_inX, toZ_inZ, zero_add]
    have h2 : -(toX (inX (-p) + inZ q : Lat T (GX × GZ))) = p := by rw [map_add, toX_inX, toX_inZ, add_zero, neg_neg]
    have h3 := D.res_creat_X (inX (-p) + inZ q)
    have h4 := D.res_creat_Z (inX (-p) + inZ q)
    rw [h1, hq] at h3
    rw [h2, hp] at h4
    refine Subtype.ext (Dual.ext fun l => ?_)
    have h5 := DFunLike.congr_fun (congrArg Subtype.val h3) (D.qX l)
    have h6 := DFunLike.congr_fun (congrArg Subtype.val h4) (D.qZ l)
    rw [res_apply, res_apply] at h5 h6
    calc (D.code.creat (inX (-p) + inZ q) : Dual D.code.L) l = (D.code.creat (inX (-p) + inZ q) : Dual D.code.L) (D.jX (D.qX l) + D.jZ (D.qZ l)) := by rw [j_add_j]
      _ = (D.code.creat (inX (-p) + inZ q) : Dual D.code.L) (D.jX (D.qX l)) + (D.code.creat (inX (-p) + inZ q) : Dual D.code.L) (D.jZ (D.qZ l)) := map_add (D.code.creat (inX (-p) + inZ q) : Dual D.code.L) _ _
      _ = (ζ : Dual D.code.L) (D.jX (D.qX l)) + (ζ : Dual D.code.L) (D.jZ (D.qZ l)) := by rw [h5, h6]
      _ = (ζ : Dual D.code.L) l := by rw [← map_add, j_add_j]

/-- **`S = L^*/im(P) ≅ S_X ⊕ S_Z`**; the components of the class of a syndrome are the classes of its restrictions to `L_X` and to `L_Z` -/
def e : D.code.Sectors ≃ₗ[MonoidAlgebra ℤ T] D.S := (Submodule.quotEquivOfEq _ _ D.ker_φ).trans (D.φ.quotKerEquivOfSurjective D.φ_surjective)

theorem e_mkQ (ζ : LocDual T D.code.L) : D.e ((LinearMap.range D.code.creat).mkQ ζ) = D.φ ζ := rfl

theorem e_SX {x : D.code.Sectors} (hx : x ∈ D.css.SX) : (D.e x).2 = 0 := by
  obtain ⟨ζ, hζ, rfl⟩ := hx
  rw [e_mkQ, φ_apply]
  have h : res D.jZ ζ = 0 := Subtype.ext (Dual.ext fun l => hζ (D.jZ l) fun _ => rfl)
  change (LinearMap.range D.violZ).mkQ (res D.jZ ζ) = 0
  rw [h, map_zero]

theorem e_SZ {x : D.code.Sectors} (hx : x ∈ D.css.SZ) : (D.e x).1 = 0 := by
  obtain ⟨ζ, hζ, rfl⟩ := hx
  rw [e_mkQ, φ_apply]
  have h : res D.jX ζ = 0 := Subtype.ext (Dual.ext fun l => hζ (D.jX l) fun _ => rfl)
  change (LinearMap.range D.violX).mkQ (res D.jX ζ) = 0
  rw [h, map_zero]

theorem mem_SX_iff (x : D.code.Sectors) : x ∈ D.css.SX ↔ (D.e x).2 = 0 := by
  refine ⟨D.e_SX, fun h => ?_⟩
  obtain ⟨y, hy, z, hz, rfl⟩ := Submodule.mem_sup.mp ((codisjoint_iff.mp D.css.isCompl.codisjoint) ▸ Submodule.mem_top : x ∈ D.css.SX ⊔ D.css.SZ)
  have h1 : D.e z = 0 := Prod.ext (D.e_SZ hz) (by
    rw [map_add, Prod.snd_add, D.e_SX hy, zero_add] at h; exact h)
  rw [(map_eq_zero_iff D.e D.e.injective).mp h1, add_zero]; exact hy

theorem mem_SZ_iff (x : D.code.Sectors) : x ∈ D.css.SZ ↔ (D.e x).1 = 0 := by
  refine ⟨D.e_SZ, fun h => ?_⟩
  obtain ⟨y, hy, z, hz, rfl⟩ := Submodule.mem_sup.mp ((codisjoint_iff.mp D.css.isCompl.codisjoint) ▸ Submodule.mem_top : x ∈ D.css.SX ⊔ D.css.SZ)
  have h1 : D.e y = 0 := Prod.ext (by
    rw [map_add, Prod.fst_add, D.e_SZ hz, add_zero] at h; exact h) (D.e_SX hy)
  rw [(map_eq_zero_iff D.e D.e.injective).mp h1, zero_add]; exact hz

/-- **the package's `h.SX` is `L_X^*/im(P_Z)`** -/
def eX : D.css.SX ≃ₗ[MonoidAlgebra ℤ T] D.SX := LinearEquiv.ofBijective (LinearMap.fst _ D.SX D.SZ ∘ₗ D.e.toLinearMap ∘ₗ D.css.SX.subtype) (by
  constructor
  · refine (injective_iff_map_eq_zero _).mpr fun x hx => Subtype.ext ((map_eq_zero_iff D.e D.e.injective).mp (Prod.ext hx (D.e_SX x.2)))
  · intro x
    refine ⟨⟨D.e.symm (x, 0), (D.mem_SX_iff _).mpr (by rw [D.e.apply_symm_apply])⟩, ?_⟩
    change (D.e (D.e.symm (x, 0))).1 = x
    rw [D.e.apply_symm_apply])

/-- **the package's `h.SZ` is `L_Z^*/im(P_X)`** -/
def eZ : D.css.SZ ≃ₗ[MonoidAlgebra ℤ T] D.SZ := LinearEquiv.ofBijective (LinearMap.snd _ D.SX D.SZ ∘ₗ D.e.toLinearMap ∘ₗ D.css.SZ.subtype) (by
  constructor
  · refine (injective_iff_map_eq_zero _).mpr fun x hx => Subtype.ext ((map_eq_zero_iff D.e D.e.injective).mp (Prod.ext (D.e_SZ x.2) hx))
  · intro z
    refine ⟨⟨D.e.symm (0, z), (D.mem_SZ_iff _).mpr (by rw [D.e.apply_symm_apply])⟩, ?_⟩
    change (D.e (D.e.symm (0, z))).2 = z
    rw [D.e.apply_symm_apply])

theorem e_coe_X (x : D.css.SX) : D.e (x : D.code.Sectors) = (D.eX x, 0) := Prod.ext rfl (D.e_SX x.2)
theorem e_coe_Z (z : D.css.SZ) : D.e (z : D.code.Sectors) = (0, D.eZ z) := Prod.ext (D.e_SZ z.2) rfl

end CSSCode

end codes

/-! ## Transport of a p-theory along an isomorphism of modules -/

section transport

variable {T S S' : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] [AddCommGroup S'] [Module (MonoidAlgebra ℤ T) S'] (e : S ≃ₗ[MonoidAlgebra ℤ T] S')

theorem stab_e (x : S) : stab (e x) = stab (T := T) x := by
  ext g; rw [mem_stab, mem_stab, ← map_smul, e.injective.eq_iff]

/-- the fusion theory on `S` -/
def pullF (F : FusionTheory T S') : FusionTheory T S where
  basis := F.basis
  fg := by have := F.fg; exact Module.Finite.equiv e.symm
  finite_order x := by
    obtain ⟨m, hm, h⟩ := F.finite_order (e x)
    exact ⟨m, hm, e.injective (by rw [map_nsmul, h, map_zero])⟩
  no_fully_mobile x h := e.injective (by rw [map_zero]; exact F.no_fully_mobile (e x) (by rw [stab_e]; exact h))
  η := F.η
  η_basis := F.η_basis

theorem pull_isPlanon (F : FusionTheory T S') (p : S) : (pullF e F).IsPlanon p ↔ F.IsPlanon (e p) := by
  unfold FusionTheory.IsPlanon; rw [stab_e]

theorem pull_orientation (F : FusionTheory T S') (p : S) : (pullF e F).orientation p = F.orientation (e p) := by
  unfold FusionTheory.orientation; rw [stab_e]; rfl

/-- the orientations are the same subspaces of `ℝ³` -/
def pullO (F : FusionTheory T S') : (pullF e F).Orientation ≃ F.Orientation := Equiv.subtypeEquivRight fun a =>
  ⟨fun ⟨p, h1, h2⟩ => ⟨e p, (pull_isPlanon e F p).mp h1, (pull_orientation e F p).symm.trans h2⟩,
   fun ⟨p, h1, h2⟩ => ⟨e.symm p, (pull_isPlanon e F _).mpr (by rw [e.apply_symm_apply]; exact h1), (pull_orientation e F _).trans (by rw [e.apply_symm_apply]; exact h2)⟩⟩

theorem pullO_coe (F : FusionTheory T S') (a : (pullF e F).Orientation) : (pullO e F a).1 = a.1 := rfl

theorem map_planonModule (F : FusionTheory T S') (a : (pullF e F).Orientation) : ((pullF e F).planonModule a).map e.toLinearMap = F.planonModule (pullO e F a) := by
  unfold FusionTheory.planonModule
  rw [Submodule.map_span]
  congr 1
  ext p
  constructor
  · rintro ⟨q, ⟨h1, h2⟩, rfl⟩
    exact ⟨(pull_isPlanon e F q).mp h1, (pull_orientation e F q).symm.trans h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨e.symm p, ⟨(pull_isPlanon e F _).mpr (by rw [e.apply_symm_apply]; exact h1), (pull_orientation e F _).trans (by rw [e.apply_symm_apply]; exact h2)⟩, e.apply_symm_apply p⟩

theorem mem_planonModule (F : FusionTheory T S') (a : (pullF e F).Orientation) (x : S) : x ∈ (pullF e F).planonModule a ↔ e x ∈ F.planonModule (pullO e F a) := by
  rw [← map_planonModule]
  exact ⟨fun h => ⟨x, h, rfl⟩, fun ⟨y, hy, h⟩ => e.injective h ▸ hy⟩

/-- the p-theory on `S` -/
def pullP (P : PTheory T S') : PTheory T S where
  toFusionTheory := pullF e P.toFusionTheory
  n := P.n
  n_pos := P.n_pos
  n_smul x := e.injective (by rw [map_nsmul, P.n_smul, map_zero])
  pair a := AddMonoidHom.mk' (fun p => (P.pair (pullO e _ a) ⟨e (p : S), (mem_planonModule e _ a _).mp p.2⟩).comp e.toLinearMap.toAddMonoidHom) (fun p p' => by
    rw [← AddMonoidHom.add_comp, ← map_add]
    congr 2
    exact Subtype.ext (map_add e _ _))
  pair_symm a p p' := P.pair_symm (pullO e _ a) ⟨e (p : S), (mem_planonModule e _ a _).mp p.2⟩ ⟨e (p' : S), (mem_planonModule e _ a _).mp p'.2⟩
  pair_inv a g p x := by
    refine Eq.trans ?_ (P.pair_inv (pullO e _ a) g ⟨e (p : S), (mem_planonModule e _ a _).mp p.2⟩ (e x))
    have h1 : (⟨e ((tr g • p : (pullF e P.toFusionTheory).planonModule a) : S), (mem_planonModule e _ a _).mp (tr g • p).2⟩ : P.planonModule (pullO e _ a)) =
        tr g • ⟨e (p : S), (mem_planonModule e _ a _).mp p.2⟩ := Subtype.ext (map_smul e _ _)
    change P.pair (pullO e _ a) ⟨e ((tr g • p : (pullF e P.toFusionTheory).planonModule a) : S), _⟩ (e (tr g • x)) = _
    rw [h1, map_smul e]
  pair_local a p x g h := by
    obtain ⟨m, hm⟩ := P.pair_local (pullO e _ a) ⟨e (p : S), (mem_planonModule e _ a _).mp p.2⟩ (e x) g (fun i hi => h i (Subtype.ext (e.injective (by
      have h2 := congrArg Subtype.val hi
      change tr (g ^ i) • e (p : S) = e (p : S) at h2
      change e (tr (g ^ i) • (p : S)) = _
      rw [map_smul]; exact h2))))
    refine ⟨m, fun i hi => Eq.trans ?_ (hm i hi)⟩
    have h1 : (⟨e ((tr (g ^ i) • p : (pullF e P.toFusionTheory).planonModule a) : S), (mem_planonModule e _ a _).mp (tr (g ^ i) • p).2⟩ : P.planonModule (pullO e _ a)) =
        tr (g ^ i) • ⟨e (p : S), (mem_planonModule e _ a _).mp p.2⟩ := Subtype.ext (map_smul e _ _)
    change P.pair (pullO e _ a) ⟨e ((tr (g ^ i) • p : (pullF e P.toFusionTheory).planonModule a) : S), _⟩ (e x) = _
    rw [h1]

theorem pullP_pair (P : PTheory T S') (a : (pullP e P).Orientation) (p : (pullP e P).planonModule a) (x : S) :
    (pullP e P).pair a p x = P.pair (pullO e _ a) ⟨e (p : S), (mem_planonModule e _ a _).mp p.2⟩ (e x) := rfl

theorem mem_K (P : PTheory T S') (a : (pullP e P).Orientation) (x : S) : x ∈ (pullP e P).K a ↔ e x ∈ P.K (pullO e _ a) := by
  constructor
  · intro h p
    have h1 := h ⟨e.symm (p : S'), (mem_planonModule e _ a _).mpr (by rw [e.apply_symm_apply]; exact p.2)⟩
    rw [pullP_pair] at h1
    refine Eq.trans ?_ h1
    congr 2
    exact Subtype.ext (e.apply_symm_apply _).symm
  · intro h p
    exact h _

theorem pull_planonModular (P : PTheory T S') (hP : P.PlanonModular) : (pullP e P).PlanonModular := by
  intro x hx
  obtain ⟨a', p', h⟩ := hP (e x) (fun h => hx (e.injective (by rw [h, map_zero])))
  obtain ⟨a, rfl⟩ := (pullO e P.toFusionTheory).surjective a'
  refine ⟨a, ⟨e.symm (p' : S'), (mem_planonModule e _ a _).mpr (by rw [e.apply_symm_apply]; exact p'.2)⟩, fun h0 => h ?_⟩
  refine Eq.trans ?_ ((pullP_pair e P a _ x).symm.trans h0)
  congr 2
  exact Subtype.ext (e.apply_symm_apply _).symm

end transport

/-! ### `CokerDiag` and `ModSum` depend only on the pair (module, family of submodules), up to isomorphism -/

section congr

variable {R A A' N N' : Type*} [Ring R] [AddCommGroup N] [Module R N] [AddCommGroup N'] [Module R N']

/-- the map of the groups `C` that belongs to `u : N → N'` and a map of the index sets -/
def cokerMap (K : A → Submodule R N) (K' : A' → Submodule R N') (u : N →ₗ[R] N') (o : A' → A) (h : ∀ a' x, x ∈ K (o a') → u x ∈ K' a') : CokerDiag K →ₗ[R] CokerDiag K' :=
  Submodule.mapQ _ _ (LinearMap.pi fun a' => (Submodule.mapQ (K (o a')) (K' a') u (h a')) ∘ₗ LinearMap.proj (o a')) (by rintro _ ⟨x, rfl⟩; exact ⟨u x, rfl⟩)

theorem cokerMap_mk (K : A → Submodule R N) (K' : A' → Submodule R N') (u : N →ₗ[R] N') (o : A' → A) (h : ∀ a' x, x ∈ K (o a') → u x ∈ K' a') (x : A → N) :
    cokerMap K K' u o h (Coker.mk K x) = Coker.mk K' fun a' => u (x (o a')) := rfl

def cokerCongr (K : A → Submodule R N) (K' : A' → Submodule R N') (u : N ≃ₗ[R] N') (o : A ≃ A') (h : ∀ a x, x ∈ K a ↔ u x ∈ K' (o a)) : CokerDiag K ≃ₗ[R] CokerDiag K' :=
  have h1 : ∀ a' x, x ∈ K (o.symm a') → u x ∈ K' a' := fun a' x hx => by have := (h _ x).mp hx; rwa [o.apply_symm_apply] at this
  have h2 : ∀ a x, x ∈ K' (o a) → u.symm x ∈ K a := fun a x hx => (h a _).mpr (by rw [u.apply_symm_apply]; exact hx)
  LinearEquiv.ofLinearMap (cokerMap K K' u.toLinearMap o.symm h1) (cokerMap K' K u.symm.toLinearMap o h2)
    (LinearMap.ext fun c => by
      obtain ⟨x, rfl⟩ := Coker.exists_mk K' c
      change Coker.mk K' (fun a' => u (u.symm (x (o (o.symm a'))))) = Coker.mk K' x
      exact congrArg _ (funext fun a' => by rw [u.apply_symm_apply, o.apply_symm_apply]))
    (LinearMap.ext fun c => by
      obtain ⟨x, rfl⟩ := Coker.exists_mk K c
      change Coker.mk K (fun a => u.symm (u (x (o.symm (o a))))) = Coker.mk K x
      exact congrArg _ (funext fun a => by rw [u.symm_apply_apply, o.symm_apply_apply]))

def sumCongr (L : A → Submodule R N) (L' : A' → Submodule R N') (u : N ≃ₗ[R] N') (o : A ≃ A') (h : ∀ a x, x ∈ L a ↔ u x ∈ L' (o a)) : ModSum L ≃ₗ[R] ModSum L' :=
  Submodule.Quotient.equiv _ _ u (by
    rw [Submodule.map_iSup, ← o.iSup_comp]
    refine iSup_congr fun a => ?_
    ext y
    constructor
    · rintro ⟨x, hx, rfl⟩; exact (h a x).mp hx
    · intro hy; exact ⟨u.symm y, (h a _).mpr (by rw [u.apply_symm_apply]; exact hy), u.apply_symm_apply y⟩)

end congr

/-! ## A p-theory on a direct product -/

/-- `S_a` and `K_a` of a planon-modular p-theory on a direct product are direct products -/
theorem prod_split {T S₁ S₂ : Type*} [CommGroup T] [AddCommGroup S₁] [Module (MonoidAlgebra ℤ T) S₁] [AddCommGroup S₂] [Module (MonoidAlgebra ℤ T) S₂] (P : PTheory T (S₁ × S₂))
    (hP : P.PlanonModular) (a : P.Orientation) :
    P.planonModule a = ((P.planonModule a).comap (LinearMap.inl _ S₁ S₂)).prod ((P.planonModule a).comap (LinearMap.inr _ S₁ S₂)) ∧
    P.K a = ((P.K a).comap (LinearMap.inl _ S₁ S₂)).prod ((P.K a).comap (LinearMap.inr _ S₁ S₂)) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  let D := P.coreData hP
  -- a submodule that is stable under `(x, z) ↦ (x, 0)` is the product of its intersections
  have gen : ∀ N : Submodule (MonoidAlgebra ℤ T) (S₁ × S₂), (∀ u ∈ N, ((u.1, 0) : S₁ × S₂) ∈ N) → N = (N.comap (LinearMap.inl _ S₁ S₂)).prod (N.comap (LinearMap.inr _ S₁ S₂)) := by
    intro N hN
    ext u
    constructor
    · intro hu
      refine ⟨hN u hu, ?_⟩
      have h1 := N.sub_mem hu (hN u hu)
      have h2 : u - (u.1, 0) = (0, u.2) := Prod.ext (sub_self _) (sub_zero _)
      rw [h2] at h1; exact h1
    · rintro ⟨h1, h2⟩
      have h3 := N.add_mem h1 h2
      have h4 : ((u.1, 0) : S₁ × S₂) + (0, u.2) = u := Prod.ext (add_zero _) (zero_add _)
      change ((u.1, 0) : S₁ × S₂) + (0, u.2) ∈ N at h3
      rwa [h4] at h3
  constructor
  · refine gen _ fun u hu => ?_
    have hu' := (D.mem_Sa a u).mp hu
    refine (D.mem_Sa a _).mpr fun g hg => ?_
    have h1 := congrArg Prod.fst (hu' g hg)
    exact Prod.ext h1 (smul_zero _)
  · refine gen _ fun u hu => ?_
    obtain ⟨w⟩ := D.exists_trans
    have hu' := (CoreData.mem_K_iff w a u).mp hu
    refine (CoreData.mem_K_iff w a _).mpr ?_
    have h1 := congrArg Prod.fst hu'
    exact Prod.ext h1 (smul_zero _)

/-- the map `N / Σ_a L_a → N' / Σ_a L'_a` that belongs to `u : N → N'` -/
def sumMap {R A N N' : Type*} [Ring R] [AddCommGroup N] [Module R N] [AddCommGroup N'] [Module R N'] (L : A → Submodule R N) (L' : A → Submodule R N') (u : N →ₗ[R] N')
    (h : ∀ a x, x ∈ L a → u x ∈ L' a) : ModSum L →ₗ[R] ModSum L' :=
  Submodule.mapQ _ _ u (iSup_le fun a => fun x hx => Submodule.mem_iSup_of_mem (p := L') a (h a x hx))

section product

variable {T S₁ S₂ : Type*} [CommGroup T] [AddCommGroup S₁] [Module (MonoidAlgebra ℤ T) S₁] [AddCommGroup S₂] [Module (MonoidAlgebra ℤ T) S₂] (P : PTheory T (S₁ × S₂))

/-- the natural map from the group `C` of the first factor to `C` -/
def inC₁ : CokerDiag (fun a => (P.K a).comap (LinearMap.inl (MonoidAlgebra ℤ T) S₁ S₂)) →ₗ[MonoidAlgebra ℤ T] P.C := cokerMap _ P.K (LinearMap.inl _ S₁ S₂) id fun _ _ h => h
def inC₂ : CokerDiag (fun a => (P.K a).comap (LinearMap.inr (MonoidAlgebra ℤ T) S₁ S₂)) →ₗ[MonoidAlgebra ℤ T] P.C := cokerMap _ P.K (LinearMap.inr _ S₁ S₂) id fun _ _ h => h
def inW₁ : ModSum (fun a => (P.planonModule a).comap (LinearMap.inl (MonoidAlgebra ℤ T) S₁ S₂)) →ₗ[MonoidAlgebra ℤ T] P.W₁ := sumMap _ P.planonModule (LinearMap.inl _ S₁ S₂) fun _ _ h => h
def inW₂ : ModSum (fun a => (P.planonModule a).comap (LinearMap.inr (MonoidAlgebra ℤ T) S₁ S₂)) →ₗ[MonoidAlgebra ℤ T] P.W₁ := sumMap _ P.planonModule (LinearMap.inr _ S₁ S₂) fun _ _ h => h

theorem prod_bijective_C (hP : P.PlanonModular) : Function.Bijective fun u : CokerDiag (fun a => (P.K a).comap (LinearMap.inl (MonoidAlgebra ℤ T) S₁ S₂)) ×
    CokerDiag (fun a => (P.K a).comap (LinearMap.inr (MonoidAlgebra ℤ T) S₁ S₂)) => inC₁ P u.1 + inC₂ P u.2 := by
  let f : (CokerDiag (fun a => (P.K a).comap (LinearMap.inl (MonoidAlgebra ℤ T) S₁ S₂)) × CokerDiag (fun a => (P.K a).comap (LinearMap.inr (MonoidAlgebra ℤ T) S₁ S₂))) →ₗ[MonoidAlgebra ℤ T] P.C :=
    (inC₁ P).coprod (inC₂ P)
  have hf : ∀ (x : P.Orientation → S₁) (z : P.Orientation → S₂), f (Coker.mk _ x, Coker.mk _ z) = Coker.mk P.K fun a => (x a, z a) := fun x z => by
    change Coker.mk P.K (fun a => (x a, (0 : S₂))) + Coker.mk P.K (fun a => ((0 : S₁), z a)) = _
    rw [← Coker.mk_add]
    exact congrArg _ (funext fun a => by rw [Prod.mk_add_mk, add_zero, zero_add])
  change Function.Bijective f
  refine ⟨(injective_iff_map_eq_zero f).mpr ?_, ?_⟩
  · rintro ⟨c, d⟩ h
    obtain ⟨x, rfl⟩ := Coker.exists_mk _ c
    obtain ⟨z, rfl⟩ := Coker.exists_mk _ d
    obtain ⟨s, hs⟩ := (Coker.mk_eq_zero P.K _).mp ((hf x z).symm.trans h)
    have h1 : ∀ a, x a - s.1 ∈ (P.K a).comap (LinearMap.inl (MonoidAlgebra ℤ T) S₁ S₂) ∧ z a - s.2 ∈ (P.K a).comap (LinearMap.inr (MonoidAlgebra ℤ T) S₁ S₂) := fun a => by
      have h2 := hs a
      rw [(prod_split P hP a).2] at h2
      exact h2
    exact Prod.ext ((Coker.mk_eq_zero _ _).mpr ⟨s.1, fun a => (h1 a).1⟩) ((Coker.mk_eq_zero _ _).mpr ⟨s.2, fun a => (h1 a).2⟩)
  · intro c
    obtain ⟨x, rfl⟩ := Coker.exists_mk _ c
    exact ⟨(Coker.mk _ fun a => (x a).1, Coker.mk _ fun a => (x a).2), hf _ _⟩

theorem prod_bijective_W (hP : P.PlanonModular) : Function.Bijective fun u : ModSum (fun a => (P.planonModule a).comap (LinearMap.inl (MonoidAlgebra ℤ T) S₁ S₂)) ×
    ModSum (fun a => (P.planonModule a).comap (LinearMap.inr (MonoidAlgebra ℤ T) S₁ S₂)) => inW₁ P u.1 + inW₂ P u.2 := by
  let f : (ModSum (fun a => (P.planonModule a).comap (LinearMap.inl (MonoidAlgebra ℤ T) S₁ S₂)) × ModSum (fun a => (P.planonModule a).comap (LinearMap.inr (MonoidAlgebra ℤ T) S₁ S₂))) →ₗ[MonoidAlgebra ℤ T] P.W₁ :=
    (inW₁ P).coprod (inW₂ P)
  have hf : ∀ (x : S₁) (z : S₂), f (Submodule.Quotient.mk x, Submodule.Quotient.mk z) = (⨆ a, P.planonModule a).mkQ (x, z) := fun x z => by
    change (⨆ a, P.planonModule a).mkQ (x, 0) + (⨆ a, P.planonModule a).mkQ (0, z) = _
    rw [← map_add, Prod.mk_add_mk, add_zero, zero_add]
  have hle : ∀ u ∈ ⨆ a, P.planonModule a, u.1 ∈ ⨆ a, (P.planonModule a).comap (LinearMap.inl (MonoidAlgebra ℤ T) S₁ S₂) ∧ u.2 ∈ ⨆ a, (P.planonModule a).comap (LinearMap.inr (MonoidAlgebra ℤ T) S₁ S₂) := by
    intro u hu
    induction hu using Submodule.iSup_induction' with
    | mem a x hx =>
      rw [(prod_split P hP a).1] at hx
      exact ⟨Submodule.mem_iSup_of_mem (p := fun a => (P.planonModule a).comap (LinearMap.inl (MonoidAlgebra ℤ T) S₁ S₂)) a hx.1,
        Submodule.mem_iSup_of_mem (p := fun a => (P.planonModule a).comap (LinearMap.inr (MonoidAlgebra ℤ T) S₁ S₂)) a hx.2⟩
    | zero => exact ⟨Submodule.zero_mem _, Submodule.zero_mem _⟩
    | add x y _ _ hx hy => exact ⟨Submodule.add_mem _ hx.1 hy.1, Submodule.add_mem _ hx.2 hy.2⟩
  change Function.Bijective f
  refine ⟨(injective_iff_map_eq_zero f).mpr ?_, ?_⟩
  · rintro ⟨c, d⟩ h
    obtain ⟨x, rfl⟩ := Submodule.Quotient.mk_surjective _ c
    obtain ⟨z, rfl⟩ := Submodule.Quotient.mk_surjective _ d
    rw [hf, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h
    have h1 := hle _ h
    exact Prod.ext ((Submodule.Quotient.mk_eq_zero _).mpr h1.1) ((Submodule.Quotient.mk_eq_zero _).mpr h1.2)
  · intro c
    obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ c
    exact ⟨(Submodule.Quotient.mk x.1, Submodule.Quotient.mk x.2), hf _ _⟩

end product


/-! ## The corollary -/

section final

universe u v w

namespace CSSCode

variable {T : Type u} [CommGroup T] {GX : Type v} {GZ : Type w} [AddCommGroup GX] [AddCommGroup GZ] (D : CSSCode T GX GZ) (P : PTheory T D.S)

/-- `C_X` is the group `CPart` of the package for `h.SX` -/
def congrCX : (pullP D.e P).CPart D.css.SX ≃ₗ[MonoidAlgebra ℤ T] D.CX P :=
  cokerCongr _ (D.KX P) D.eX (pullO D.e _) fun a x => by
    exact (mem_K D.e P a (x : D.code.Sectors)).trans (by rw [e_coe_X]; exact Iff.rfl)
def congrCZ : (pullP D.e P).CPart D.css.SZ ≃ₗ[MonoidAlgebra ℤ T] D.CZ P :=
  cokerCongr _ (D.KZ P) D.eZ (pullO D.e _) fun a x => by
    exact (mem_K D.e P a (x : D.code.Sectors)).trans (by rw [e_coe_Z]; exact Iff.rfl)
def congrWX : (pullP D.e P).W₁Part D.css.SX ≃ₗ[MonoidAlgebra ℤ T] D.WX P :=
  sumCongr _ (D.SaX P) D.eX (pullO D.e _) fun a x => by
    exact (mem_planonModule D.e P.toFusionTheory a (x : D.code.Sectors)).trans (by rw [e_coe_X]; exact Iff.rfl)
def congrWZ : (pullP D.e P).W₁Part D.css.SZ ≃ₗ[MonoidAlgebra ℤ T] D.WZ P :=
  sumCongr _ (D.SaZ P) D.eZ (pullO D.e _) fun a x => by
    exact (mem_planonModule D.e P.toFusionTheory a (x : D.code.Sectors)).trans (by rw [e_coe_Z]; exact Iff.rfl)

theorem isos [Finite GX] [Finite GZ] (hP : P.PlanonModular) : Nonempty (D.CX P ≃+ (D.WZ P →+ QZ)) ∧ Nonempty (D.CZ P ≃+ (D.WX P →+ QZ)) := by
  obtain ⟨⟨h1⟩, ⟨h2⟩⟩ := D.code.css_constraint_group_dual D.css (pullP D.e P) (pull_planonModular D.e P hP)
  exact ⟨⟨((D.congrCX P).symm.toAddEquiv.trans h1).trans (AddEquiv.addMonoidHomCongrLeft (D.congrWZ P).toAddEquiv)⟩,
    ⟨((D.congrCZ P).symm.toAddEquiv.trans h2).trans (AddEquiv.addMonoidHomCongrLeft (D.congrWX P).toAddEquiv)⟩⟩

/-- **Corollary A2**, literally as in Sections 0 and 6 of `solution.md`.  For a translation-invariant CSS code with `L = L^⊥` whose point-like sectors `S = S_X ⊕ S_Z`, `S_X = L_X^*/im(P_Z)`,
`S_Z = L_Z^*/im(P_X)`, form a planon-modular p-theory: `S_a`, `K_a`, `C` and `W₁` are the direct sums of their `X` and `Z` parts (for `C` and `W₁` by the natural maps), and `C_X ≅ Hom(W₁^Z, ℚ/ℤ)`,
`C_Z ≅ Hom(W₁^X, ℚ/ℤ)`. -/
theorem corollary_A2 [Finite GX] [Finite GZ] (hP : P.PlanonModular) :
    (∀ a, P.planonModule a = (D.SaX P a).prod (D.SaZ P a)) ∧ (∀ a, P.K a = (D.KX P a).prod (D.KZ P a)) ∧
    Function.Bijective (fun u : D.CX P × D.CZ P => inC₁ P u.1 + inC₂ P u.2) ∧ Function.Bijective (fun u : D.WX P × D.WZ P => inW₁ P u.1 + inW₂ P u.2) ∧
    Nonempty (D.CX P ≃+ (D.WZ P →+ QZ)) ∧ Nonempty (D.CZ P ≃+ (D.WX P →+ QZ)) :=
  ⟨fun a => (prod_split P hP a).1, fun a => (prod_split P hP a).2, prod_bijective_C P hP, prod_bijective_W P hP, D.isos P hP⟩

end CSSCode

end final

end R21

#print axioms R21.CSSCode.corollary_A2
