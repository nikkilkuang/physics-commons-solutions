import PC4933.Theorem5
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.DirectSum.Module

/-!
Referee R11, file B.

The definitions of [W] (Def. A.1, A.6, A.12, Eq. (2), p. 13-15) and Theorem 5 of `solution.md`, written once more from the TEXT of the paper,
without using any definition of `Defs.lean`:
* `T ≅ ℤ³` as a bare existence statement, `η : T → ℝ³` an INJECTIVE homomorphism such that EVERY generating triple goes to a basis,
* `n` the SMALLEST positive integer with `n S = 0`,
* unit normal vectors `n̂_a`,
* the forms as functions of pairs `(p, x)`, additive in each variable,
* `Q = ⊕_a S / K_a` as a direct sum, `π = Σ_a i_a ∘ π_a`,
* `S^⋆` along one PRIMITIVE transverse `t`; the existence of such a `t` is part of the conclusion.

`theorem5_literal` derives this version from `PC4933.PTheory.constraint_group_dual`.
-/

open Module

noncomputable section

namespace R11

/-- the translate `g x` -/
abbrev mv {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (g : T) (x : S) : S :=
  (MonoidAlgebra.single g 1 : MonoidAlgebra ℤ T) • x

/-- the set `A` of translations is a subgroup isomorphic to `ℤ^k` -/
def IsZk {T : Type*} [CommGroup T] (k : ℕ) (A : Set T) : Prop :=
  ∃ H : Subgroup T, (H : Set T) = A ∧ Nonempty (H ≃* Multiplicative (Fin k → ℤ))

/-- [W, Def. A.1] -/
structure WFusion (T S : Type*) [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] where
  T_iso : Nonempty (T ≃* Multiplicative (Fin 3 → ℤ))
  fg : Module.Finite (MonoidAlgebra ℤ T) S
  finite_order : ∀ x : S, IsOfFinAddOrder x
  no_fully_mobile : ∀ x : S, IsZk 3 {g : T | mv g x = x} → x = 0
  η : T → (Fin 3 → ℝ)
  η_mul : ∀ g h, η (g * h) = η g + η h
  η_inj : Function.Injective η
  η_basis : ∀ t : Fin 3 → T, Subgroup.closure (Set.range t) = ⊤ →
    LinearIndependent ℝ (fun i => η (t i)) ∧ Submodule.span ℝ (Set.range fun i => η (t i)) = ⊤

namespace WFusion
variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (W : WFusion T S)

/-- `p` is a planon, [W, p. 10] -/
def Planon (_ : WFusion T S) (p : S) : Prop := IsZk 2 {g : T | mv g p = p}
/-- `a(x) = span η(T_x)`, [W, p. 10] -/
def a (x : S) : Submodule ℝ (Fin 3 → ℝ) := Submodule.span ℝ (W.η '' {g : T | mv g x = x})
/-- the set of orientations of planons, [W, p. 11] -/
def A : Set (Submodule ℝ (Fin 3 → ℝ)) := {V | ∃ p : S, W.Planon p ∧ W.a p = V}
/-- [W, Def. A.6] -/
def Sa (V : Submodule ℝ (Fin 3 → ℝ)) : Submodule (MonoidAlgebra ℤ T) S := Submodule.span _ {p | W.Planon p ∧ W.a p = V}
/-- `S^(1) = Σ_a S_a`, as a subgroup of `S`: finite sums of elements of the `S_a` -/
def S1 : AddSubgroup S := AddSubgroup.closure {x | ∃ V ∈ W.A, x ∈ W.Sa V}

end WFusion

/-- [W, Def. A.12]; `br V p x` is only used for `p ∈ S_V` -/
structure WPTheory (T S : Type*) [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] extends WFusion T S where
  n : ℕ
  n_min : IsLeast {m : ℕ | 0 < m ∧ ∀ x : S, m • x = 0} n
  nhat : toWFusion.A → (Fin 3 → ℝ)
  nhat_unit : ∀ V, ∑ i, nhat V i ^ 2 = 1
  nhat_normal : ∀ V, ∀ v ∈ V.1, ∑ i, nhat V i * v i = 0
  br : toWFusion.A → S → S → ZMod n
  br_add_left : ∀ V, ∀ p ∈ toWFusion.Sa V.1, ∀ q ∈ toWFusion.Sa V.1, ∀ x, br V (p + q) x = br V p x + br V q x
  br_add_right : ∀ V, ∀ p ∈ toWFusion.Sa V.1, ∀ x y, br V p (x + y) = br V p x + br V p y
  br_symm : ∀ V, ∀ p ∈ toWFusion.Sa V.1, ∀ q ∈ toWFusion.Sa V.1, br V p q = br V q p
  br_inv : ∀ V, ∀ g : T, ∀ p ∈ toWFusion.Sa V.1, ∀ x, br V p x = br V (mv g p) (mv g x)
  br_local : ∀ V, ∀ p ∈ toWFusion.Sa V.1, ∀ x, ∀ g : T, (∀ i : ℤ, mv (g ^ i) p = p → i = 0) →
    ∃ m : ℕ, ∀ i : ℤ, (m : ℤ) ≤ |i| → br V (mv (g ^ i) p) x = 0

namespace WPTheory
variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (W : WPTheory T S)

/-- p-modular, [W, p. 13] -/
def Modular : Prop := ∀ x : S, x ≠ 0 → ∃ V : W.A, ∃ p ∈ W.Sa V.1, W.br V p x ≠ 0

theorem br_zero (V : W.A) {p : S} (hp : p ∈ W.Sa V.1) : W.br V p 0 = 0 := by
  have := W.br_add_right V p hp 0 0
  rw [add_zero] at this
  exact left_eq_add.mp this

theorem br_neg (V : W.A) {p : S} (hp : p ∈ W.Sa V.1) (x : S) : W.br V p (-x) = - W.br V p x := by
  have := W.br_add_right V p hp x (-x)
  rw [add_neg_cancel, W.br_zero V hp] at this
  exact (neg_eq_of_add_eq_zero_right this.symm).symm

/-- [W, Eq. (2)] -/
def Ka (V : W.A) : AddSubgroup S where
  carrier := {x | ∀ p ∈ W.Sa V.1, W.br V p x = 0}
  zero_mem' := fun p hp => W.br_zero V hp
  add_mem' := fun {x y} hx hy p hp => by rw [W.br_add_right V p hp, hx p hp, hy p hp, add_zero]
  neg_mem' := fun {x} hx p hp => by rw [W.br_neg V hp, hx p hp, neg_zero]

/-- [W, p. 13/14]: two sectors have the same `a`-plane charge iff no `a`-planon distinguishes them -/
theorem same_charge (V : W.A) (x y : S) : (x : S ⧸ W.Ka V) = y ↔ ∀ p ∈ W.Sa V.1, W.br V p x = W.br V p y := by
  rw [QuotientAddGroup.eq]
  constructor
  · intro h p hp
    have := h p hp
    rw [W.br_add_right V p hp, W.br_neg V hp, neg_add_eq_zero] at this
    exact this
  · intro h p hp
    rw [W.br_add_right V p hp, W.br_neg V hp, h p hp, neg_add_cancel]

open Classical in
/-- `Q = ⊕_a Q_a`, [W, p. 14] -/
abbrev Q : Type _ := DirectSum W.A (fun V => S ⧸ W.Ka V)

open Classical in
/-- `π = Σ_a i_a ∘ π_a`, [W, p. 14] -/
def pi [Fintype W.A] : S →+ W.Q := ∑ V : W.A, (DirectSum.of (fun V : W.A => S ⧸ W.Ka V) V).comp (QuotientAddGroup.mk' (W.Ka V))

/-- `C = Q / π(S)`, [W, p. 15] -/
abbrev C [Fintype W.A] : Type _ := W.Q ⧸ W.pi.range

/-- `W₁ = S / S^(1)`, [W, Eq. (10)] -/
abbrev W1 : Type _ := S ⧸ W.S1

end WPTheory

/-- `φ` is local along `t`: `φ(t^k y) = 0` for all but finitely many `k`, for every `y` (solution.md, Section 3) -/
def Loc {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (t : T) (φ : S →+ ℚ ⧸ AddSubgroup.zmultiples (1 : ℚ)) : Prop :=
  ∀ y : S, {k : ℤ | ¬ φ (mv (t ^ k) y) = 0}.Finite

/-- `t` is primitive: it is not a proper power -/
def Primitive {T : Type*} [CommGroup T] (t : T) : Prop := ∀ (u : T) (m : ℤ), u ^ m = t → m = 1 ∨ m = -1

/-! ## Derivation from the theorem of the authors -/

section Derivation

open PC4933

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]

theorem isZk_stab (k : ℕ) (x : S) :
    IsZk k {g : T | mv g x = x} ↔ Nonempty ((stab x : Subgroup T) ≃* Multiplicative (Fin k → ℤ)) := by
  constructor
  · rintro ⟨H, hH, h⟩
    have : H = stab x := SetLike.coe_injective hH
    exact this ▸ h
  · intro h; exact ⟨stab x, rfl, h⟩

def WFusion.toF (W : WFusion T S) : FusionTheory T S where
  basis := Basis.ofEquivFun ((MulEquiv.toAdditive W.T_iso.some : Additive T ≃+ (Fin 3 → ℤ)).toIntLinearEquiv)
  fg := W.fg
  finite_order x := by
    obtain ⟨m, hm, h⟩ := isOfFinAddOrder_iff_nsmul_eq_zero.mp (W.finite_order x)
    exact ⟨m, hm, h⟩
  no_fully_mobile x h := W.no_fully_mobile x ((isZk_stab 3 x).mpr h)
  η := AddMonoidHom.mk' (fun g => W.η g.toMul) (fun g h => W.η_mul _ _)
  η_basis := by
    set b := Basis.ofEquivFun ((MulEquiv.toAdditive W.T_iso.some : Additive T ≃+ (Fin 3 → ℤ)).toIntLinearEquiv) with hb
    refine (W.η_basis (fun i => (b i).toMul) ?_).1
    rw [eq_top_iff]
    intro g _
    have h1 := b.sum_repr (Additive.ofMul g)
    have h2 : g = ∏ i, (b i).toMul ^ (b.repr (Additive.ofMul g) i) := by
      conv_lhs => rw [← toMul_ofMul g, ← h1, toMul_sum]
      exact Finset.prod_congr rfl fun i _ => toMul_zsmul _ _
    rw [h2]
    exact Subgroup.prod_mem _ fun i _ => Subgroup.zpow_mem _ (Subgroup.subset_closure (Set.mem_range_self (f := fun i => (b i).toMul) i)) _

theorem toF_planon (W : WFusion T S) (p : S) : W.toF.IsPlanon p ↔ W.Planon p := (isZk_stab 2 p).symm

theorem toF_orientation (W : WFusion T S) (x : S) : W.toF.orientation x = W.a x := by
  unfold FusionTheory.orientation WFusion.a
  congr 1
  ext v
  constructor
  · rintro ⟨g, hg, rfl⟩; exact ⟨g, hg, rfl⟩
  · rintro ⟨g, hg, rfl⟩; exact ⟨g, hg, rfl⟩

theorem toF_mem (W : WFusion T S) (V : Submodule ℝ (Fin 3 → ℝ)) : (∃ p : S, W.toF.IsPlanon p ∧ W.toF.orientation p = V) ↔ V ∈ W.A :=
  exists_congr fun p => and_congr (toF_planon W p) (by rw [toF_orientation])

/-- `𝒜` as a type is the same in both versions -/
def toF_A (W : WFusion T S) : W.toF.Orientation ≃ W.A := Equiv.subtypeEquivRight (toF_mem W)

theorem toF_Sa (W : WFusion T S) (a : W.toF.Orientation) : W.toF.planonModule a = W.Sa a.1 := by
  unfold FusionTheory.planonModule WFusion.Sa
  congr 1
  ext p
  exact and_congr (toF_planon W p) (by rw [toF_orientation])

theorem mem_toF_Sa (W : WFusion T S) (a : W.toF.Orientation) (p : S) : p ∈ W.toF.planonModule a ↔ p ∈ W.Sa (toF_A W a).1 := by
  rw [toF_Sa]; rfl

/-- a p-theory in the literal sense of [W] gives a `PTheory` of the authors with the same `T`, `S`, `η`, `n` and the same forms -/
def WPTheory.toP (W : WPTheory T S) : PTheory T S where
  toFusionTheory := W.toWFusion.toF
  n := W.n
  n_pos := W.n_min.1.1
  n_smul := W.n_min.1.2
  pair a := AddMonoidHom.mk' (fun p => AddMonoidHom.mk' (fun x => W.br (toF_A W.toWFusion a) p.1 x)
      (fun x y => W.br_add_right _ _ ((mem_toF_Sa _ a _).mp p.2) x y))
    (fun p q => by ext x; exact W.br_add_left _ _ ((mem_toF_Sa _ a _).mp p.2) _ ((mem_toF_Sa _ a _).mp q.2) x)
  pair_symm a p q := W.br_symm _ _ ((mem_toF_Sa _ a _).mp p.2) _ ((mem_toF_Sa _ a _).mp q.2)
  pair_inv a g p x := (W.br_inv _ g _ ((mem_toF_Sa _ a _).mp p.2) x).symm
  pair_local a p x g h := W.br_local _ _ ((mem_toF_Sa _ a _).mp p.2) x g (fun i hi => h i (Subtype.ext hi))

/-- `𝒜` as a type is the same in both versions -/
def toP_A (W : WPTheory T S) : W.toP.Orientation ≃ W.A := toF_A W.toWFusion

theorem mem_toP_Sa (W : WPTheory T S) (a : W.toP.Orientation) (p : S) : p ∈ W.toP.planonModule a ↔ p ∈ W.Sa (toP_A W a).1 :=
  mem_toF_Sa W.toWFusion a p

theorem toP_modular (W : WPTheory T S) (h : W.Modular) : W.toP.PlanonModular := by
  intro x hx
  obtain ⟨V, p, hp, hne⟩ := h x hx
  refine ⟨(toP_A W).symm V, ⟨p, (mem_toP_Sa _ _ _).mpr ?_⟩, ?_⟩
  · rw [Equiv.apply_symm_apply]; exact hp
  · change W.br (toP_A W ((toP_A W).symm V)) p x ≠ 0
    rw [Equiv.apply_symm_apply]; exact hne

theorem toP_K (W : WPTheory T S) (a : W.toP.Orientation) : (W.toP.K a).toAddSubgroup = W.Ka (toP_A W a) := by
  ext x
  constructor
  · intro h p hp; exact h ⟨p, (mem_toP_Sa _ _ _).mpr hp⟩
  · intro h p; exact h p.1 ((mem_toP_Sa _ _ _).mp p.2)

theorem toP_S1 (W : WPTheory T S) : (⨆ a, W.toP.planonModule a).toAddSubgroup = W.S1 := by
  apply le_antisymm
  · intro x hx
    have hx' : x ∈ ⨆ a, W.toP.planonModule a := hx
    clear hx
    induction hx' using Submodule.iSup_induction' with
    | mem a x hx =>
      exact AddSubgroup.subset_closure ⟨(toP_A W a).1, (toP_A W a).2, (mem_toP_Sa _ _ _).mp hx⟩
    | zero => exact zero_mem _
    | add x y _ _ h1 h2 => exact add_mem h1 h2
  · refine (AddSubgroup.closure_le _).mpr ?_
    rintro x ⟨V, hV, hx⟩
    have h1 : x ∈ W.toP.planonModule ((toP_A W).symm ⟨V, hV⟩) := by
      refine (mem_toP_Sa _ _ _).mpr ?_
      rw [Equiv.apply_symm_apply]; exact hx
    exact Submodule.mem_iSup_of_mem _ h1

theorem finite_A (W : WPTheory T S) (h : W.Modular) : Finite W.A := by
  have : Finite W.toP.Orientation := W.toP.finite_orientation (toP_modular W h)
  exact Finite.of_equiv _ (toP_A W)

/-- `S / S^(1)` is the same group in both versions -/
def W1_equiv (W : WPTheory T S) : W.toP.W₁ ≃+ W.W1 := QuotientAddGroup.quotientAddEquivOfEq (toP_S1 W)

/-- renaming the index `a` of a product -/
def reindex (W : WPTheory T S) : (∀ a : W.toP.Orientation, S ⧸ W.Ka (toP_A W a)) ≃+ (∀ V : W.A, S ⧸ W.Ka V) :=
  AddEquiv.mk' (Equiv.piCongrLeft (fun V : W.A => S ⧸ W.Ka V) (toP_A W)) (fun f g => by
    funext V
    obtain ⟨a, rfl⟩ := (toP_A W).surjective V
    rw [Pi.add_apply, Equiv.piCongrLeft_apply_apply, Equiv.piCongrLeft_apply_apply, Equiv.piCongrLeft_apply_apply, Pi.add_apply])

open Classical in
/-- `Q` as a direct sum and `Q` as a product -/
def Q_equiv (W : WPTheory T S) [Fintype W.A] : W.toP.Q ≃+ W.Q :=
  (AddEquiv.piCongrRight fun a => (QuotientAddGroup.quotientAddEquivOfEq (toP_K W a) : (S ⧸ W.toP.K a) ≃+ (S ⧸ W.Ka (toP_A W a)))).trans
    ((reindex W).trans (DirectSum.addEquivProd _).symm)

open Classical in
theorem Q_equiv_pi (W : WPTheory T S) [Fintype W.A] (x : S) : Q_equiv W (W.toP.π x) = W.pi x := by
  change (DirectSum.addEquivProd (fun V : W.A => S ⧸ W.Ka V)).symm ((reindex W)
      ((AddEquiv.piCongrRight fun a => (QuotientAddGroup.quotientAddEquivOfEq (toP_K W a) :
        (S ⧸ W.toP.K a) ≃+ (S ⧸ W.Ka (toP_A W a)))) (W.toP.π x))) = _
  rw [AddEquiv.symm_apply_eq]
  funext V
  obtain ⟨a, rfl⟩ := (toP_A W).surjective V
  have h1 : (reindex W)
      ((AddEquiv.piCongrRight fun a => (QuotientAddGroup.quotientAddEquivOfEq (toP_K W a) :
        (S ⧸ W.toP.K a) ≃+ (S ⧸ W.Ka (toP_A W a)))) (W.toP.π x)) (toP_A W a) = (x : S ⧸ W.Ka (toP_A W a)) :=
    Equiv.piCongrLeft_apply_apply (fun V : W.A => S ⧸ W.Ka V) (toP_A W) _ a
  rw [h1]
  have h2 : (DirectSum.addEquivProd (fun V : W.A => S ⧸ W.Ka V)) (W.pi x) = ∑ V : W.A, Pi.single V (x : S ⧸ W.Ka V) := by
    unfold WPTheory.pi
    rw [AddMonoidHom.finsetSum_apply, map_sum]
    refine Finset.sum_congr rfl fun V _ => ?_
    funext V'
    change (DirectSum.of (fun V : W.A => S ⧸ W.Ka V) V (x : S ⧸ W.Ka V)) V' = _
    by_cases h : V = V'
    · subst h; rw [DirectSum.of_eq_same, Pi.single_eq_same]
    · rw [DirectSum.of_eq_of_ne _ _ _ (Ne.symm h), Pi.single_eq_of_ne (Ne.symm h)]
  rw [h2, Finset.sum_apply, Finset.sum_eq_single (toP_A W a)]
  · rw [Pi.single_eq_same]
  · intro V _ hV; rw [Pi.single_eq_of_ne (Ne.symm hV)]
  · intro h; exact absurd (Finset.mem_univ _) h

/-- the constraint group is the same in both versions -/
def C_equiv (W : WPTheory T S) [Fintype W.A] : W.toP.C ≃+ W.C :=
  QuotientAddGroup.congr (LinearMap.range W.toP.π).toAddSubgroup W.pi.range (Q_equiv W) (by
    ext q
    constructor
    · rintro ⟨_, ⟨x, rfl⟩, rfl⟩; exact ⟨x, (Q_equiv_pi W x).symm⟩
    · rintro ⟨x, rfl⟩; exact ⟨W.toP.π x, ⟨x, rfl⟩, Q_equiv_pi W x⟩)

/-- "A generic direction" (solution.md, Section 2): there is a primitive translation transverse to every orientation -/
theorem exists_generic (W : WPTheory T S) (h : W.Modular) : ∃ t : T, Primitive t ∧ ∀ V ∈ W.A, W.η t ∉ V := by
  classical
  have hA := finite_A W h
  let b := W.toWFusion.toF.basis
  let u : Fin 3 → T := fun i => (b i).toMul
  let s : ℤ → T := fun N => u 0 * u 1 ^ N * u 2 ^ (N ^ 2)
  have hη : ∀ N : ℤ, W.η (s N) = W.η (u 0) + (N : ℝ) • W.η (u 1) + ((N : ℝ) ^ 2) • W.η (u 2) := by
    intro N
    have hz : ∀ (g : T) (k : ℤ), W.η (g ^ k) = (k : ℝ) • W.η g := W.toWFusion.toF.eta_zpow
    change W.η (u 0 * u 1 ^ N * u 2 ^ (N ^ 2)) = _
    rw [W.η_mul, W.η_mul, hz, hz]; push_cast; rfl
  have hbad : ∀ V ∈ W.A, {N : ℤ | W.η (s N) ∈ V}.Finite := by
    intro V hV
    have h2 : finrank ℝ V = 2 := W.toWFusion.toF.finrank_plane ((toP_A W).symm ⟨V, hV⟩)
    have hlt : V < ⊤ := by
      rw [lt_top_iff_ne_top]; rintro rfl
      rw [finrank_top, finrank_fin_fun] at h2; omega
    obtain ⟨ℓ, hℓ, hV'⟩ := Submodule.exists_le_ker_of_lt_top V hlt
    let P : Polynomial ℝ := Polynomial.C (ℓ (W.η (u 0))) + Polynomial.C (ℓ (W.η (u 1))) * Polynomial.X +
      Polynomial.C (ℓ (W.η (u 2))) * Polynomial.X ^ 2
    have hP : P ≠ 0 := by
      intro hP0
      apply hℓ
      have hc : ∀ i, ℓ (W.η (u i)) = 0 := by
        have c0 := congrArg (Polynomial.eval 0) hP0
        have c1 := congrArg (Polynomial.eval 1) hP0
        have c2 := congrArg (Polynomial.eval (-1)) hP0
        simp only [P, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X, Polynomial.eval_pow,
          Polynomial.eval_zero] at c0 c1 c2
        intro i; fin_cases i
        · change ℓ (W.η (u 0)) = 0; linarith
        · change ℓ (W.η (u 1)) = 0; linarith
        · change ℓ (W.η (u 2)) = 0; linarith
      let B : Basis (Fin 3) ℝ (Fin 3 → ℝ) := basisOfLinearIndependentOfCardEqFinrank W.toWFusion.toF.η_basis (by simp)
      refine B.ext fun i => ?_
      rw [LinearMap.zero_apply, show B i = W.η (u i) from by
        rw [coe_basisOfLinearIndependentOfCardEqFinrank]; rfl]
      exact hc i
    have hfin : {x : ℝ | P.IsRoot x}.Finite := Polynomial.finite_setOfPred_isRoot hP
    refine (hfin.preimage (f := fun N : ℤ => (N : ℝ)) (Int.cast_injective.injOn)).subset ?_
    intro N hN
    have h3 : ℓ (W.η (s N)) = 0 := hV' hN
    rw [hη, map_add, map_add, map_smul, map_smul] at h3
    change P.eval (N : ℝ) = 0
    simp only [P, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X, Polynomial.eval_pow]
    simp only [smul_eq_mul] at h3
    linarith
  have hall : (⋃ V : W.A, {N : ℤ | W.η (s N) ∈ V.1}).Finite := Set.finite_iUnion fun V => hbad V.1 V.2
  obtain ⟨N, hN⟩ := hall.infinite_compl.nonempty
  refine ⟨s N, ?_, fun V hV hmem => hN (Set.mem_iUnion.mpr ⟨⟨V, hV⟩, hmem⟩)⟩
  -- the coordinate of `s N` along the first basis vector is 1
  intro v m hvm
  have h1 : b.repr (Additive.ofMul (s N)) 0 = 1 := by
    change b.repr (b 0 + N • b 1 + (N ^ 2) • b 2) 0 = 1
    rw [map_add, map_add, map_zsmul, map_zsmul, b.repr_self, b.repr_self, b.repr_self]
    simp
  have h2 : b.repr (Additive.ofMul (s N)) 0 = m * b.repr (Additive.ofMul v) 0 := by
    rw [← hvm, ofMul_zpow, map_zsmul]; rfl
  rw [h1] at h2
  exact Int.isUnit_iff.mp (IsUnit.of_mul_eq_one _ h2.symm)

/-- **Theorem 5 of solution.md, literally.**  Let `W` be a p-modular p-theory [W, Def. A.12].  Then `𝒜` is finite, there is a primitive
translation transverse to all orientations, and for every such `t`: if there is an isomorphism `Φ` of `T`-modules from `S` onto
`S^⋆ = {φ : S → ℚ/ℤ local along t}`, with `(g φ)(y) = φ(g⁻¹ y)`, then `C ≅ Hom(W₁, ℚ/ℤ)`; moreover `C`, `W₁` are finite and `C ≅ W₁`. -/
theorem theorem5_literal (W : WPTheory T S) (h : W.Modular) :
    ∃ _ : Fintype W.A,
      (∃ t : T, Primitive t ∧ ∀ V ∈ W.A, W.η t ∉ V) ∧
      ∀ t : T, Primitive t → (∀ V ∈ W.A, W.η t ∉ V) →
        ∀ Φ : S → (S →+ ℚ ⧸ AddSubgroup.zmultiples (1 : ℚ)),
          (∀ x y, Φ (x + y) = Φ x + Φ y) → (∀ (g : T) (x y : S), Φ (mv g x) y = Φ x (mv g⁻¹ y)) →
          Function.Injective Φ → Set.range Φ = {φ | Loc t φ} →
            Nonempty (W.C ≃+ (W.W1 →+ ℚ ⧸ AddSubgroup.zmultiples (1 : ℚ))) ∧ Finite W.C ∧ Finite W.W1 ∧ Nonempty (W.C ≃+ W.W1) := by
  have hA := finite_A W h
  refine ⟨Fintype.ofFinite _, exists_generic W h, ?_⟩
  intro t _ ht Φ hadd hequiv hinj hrange
  let _ : Fintype W.A := Fintype.ofFinite _
  have hmem : ∀ x, Φ x ∈ localDual S t := fun x => by
    have : Φ x ∈ {φ | Loc t φ} := hrange ▸ Set.mem_range_self x
    exact this
  let Φ' : S →+ localDual S t := AddMonoidHom.mk' (fun x => ⟨Φ x, hmem x⟩) (fun x y => Subtype.ext (hadd x y))
  have hbij : Function.Bijective Φ' := by
    constructor
    · intro x y hxy; exact hinj (congrArg Subtype.val hxy)
    · rintro ⟨φ, hφ⟩
      have : φ ∈ Set.range Φ := by rw [hrange]; exact hφ
      obtain ⟨x, hx⟩ := this
      exact ⟨x, Subtype.ext hx⟩
  obtain ⟨-, h1, h2, ⟨e1⟩, ⟨e2⟩⟩ := W.toP.constraint_group_dual (toP_modular W h) t
    (fun a => ht _ (toP_A W a).2) (AddEquiv.ofBijective Φ' hbij) (fun g x y => hequiv g x y)
  exact ⟨⟨((C_equiv W).symm.trans e1).trans (W1_equiv W).addMonoidHomCongrLeft⟩, Finite.of_equiv _ (C_equiv W).toEquiv,
    Finite.of_equiv _ (W1_equiv W).toEquiv, ⟨((C_equiv W).symm.trans e2).trans (W1_equiv W)⟩⟩

end Derivation

end R11

#print axioms R11.theorem5_literal
