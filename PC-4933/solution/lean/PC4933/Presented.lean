import PC4933.Relation
import PC4933.Coarsen

/-!
# The main theorem for a module with a two-sided presentation

First: in a planon-modular theory there is a direction `t` transverse to all planes, and the products of factors `w - 1` that are needed.
Then: injectivity of `S → S^⋆` from surjectivity (theorem of Orzech), which gives `S ≅ S^⋆`, the hypothesis of Theorem 5.
-/

open Module

noncomputable section

namespace PC4933

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]

namespace CoreData

/-- a product of factors `w_a - 1`, `w_a ∈ T_a`, one for each plane, annihilates `S` -/
theorem prod_smul_eq_zero {A : Type*} [Fintype A] (D : CoreData T S A) (w : A → T) (hw : ∀ a, w a ∈ D.Ta a) (x : S) :
    (∏ a, (tr (w a) - 1 : MonoidAlgebra ℤ T)) • x = 0 := by
  classical
  refine D.modular _ fun a => ?_
  rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ a), mul_smul, sub_one_smul'']
  exact D.sub_mem_K a _ (hw a) _

end CoreData

namespace PTheory

variable (P : PTheory T S)

/-- the coordinate functions of the basis of `T` -/
def co (k : Fin 3) : Additive T →+ ℤ := (P.basis.coord k).toAddMonoidHom

/-- the basis elements of `T` -/
def e (k : Fin 3) : T := (P.basis k).toMul

theorem dg_co_e (k l : Fin 3) : dg (P.co k) (P.e l) = if l = k then 1 else 0 := by
  change P.basis.coord k (P.basis l) = _
  rw [Basis.coord_apply, Basis.repr_self, Finsupp.single_apply]
  exact if_congr eq_comm rfl rfl

/-- the direction `e₀ e₁^N e₂^(N²)` -/
def dir (N : ℕ) : T := P.e 0 * P.e 1 ^ N * P.e 2 ^ (N ^ 2)

theorem eta_dir (N : ℕ) : P.eta (P.dir N) = P.eta (P.e 0) + (N : ℝ) • P.eta (P.e 1) + ((N : ℝ) ^ 2) • P.eta (P.e 2) := by
  unfold dir
  rw [P.eta_mul, P.eta_mul, P.eta_pow, P.eta_pow]; push_cast; rfl

/-- only finitely many of these directions lie in a given plane -/
theorem finite_dir (a : P.Orientation) : {N : ℕ | P.eta (P.dir N) ∈ a.1}.Finite := by
  by_contra hinf
  have hinf : {N : ℕ | P.eta (P.dir N) ∈ a.1}.Infinite := hinf
  obtain ⟨N₁, h1, _⟩ := hinf.exists_gt 0
  obtain ⟨N₂, h2, h12⟩ := hinf.exists_gt N₁
  obtain ⟨N₃, h3, h23⟩ := hinf.exists_gt N₂
  simp only [Set.mem_ofPred_eq, eta_dir] at h1 h2 h3
  have c12 : ((N₁ : ℝ) - N₂) ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast h12.ne)
  have c13 : ((N₁ : ℝ) - N₃) ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast (h12.trans h23).ne)
  have c23 : ((N₂ : ℝ) - N₃) ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast h23.ne)
  have k12 : P.eta (P.e 1) + ((N₁ : ℝ) + N₂) • P.eta (P.e 2) ∈ a.1 := by
    refine (Submodule.smul_mem_iff _ c12).mp ?_
    have := Submodule.sub_mem _ h1 h2
    convert this using 1
    module
  have k13 : P.eta (P.e 1) + ((N₁ : ℝ) + N₃) • P.eta (P.e 2) ∈ a.1 := by
    refine (Submodule.smul_mem_iff _ c13).mp ?_
    have := Submodule.sub_mem _ h1 h3
    convert this using 1
    module
  have m2 : P.eta (P.e 2) ∈ a.1 := by
    refine (Submodule.smul_mem_iff _ c23).mp ?_
    have := Submodule.sub_mem _ k12 k13
    convert this using 1
    module
  have m1 : P.eta (P.e 1) ∈ a.1 := by
    have := Submodule.sub_mem _ k12 (Submodule.smul_mem _ ((N₁ : ℝ) + N₂) m2)
    rwa [add_sub_cancel_right] at this
  have m0 : P.eta (P.e 0) ∈ a.1 := by
    have := Submodule.sub_mem _ (Submodule.sub_mem _ h1 (Submodule.smul_mem _ ((N₁ : ℝ) ^ 2) m2)) (Submodule.smul_mem _ (N₁ : ℝ) m1)
    rwa [add_sub_cancel_right, add_sub_cancel_right] at this
  have htop : a.1 = ⊤ := by
    rw [eq_top_iff, ← P.η_basis.span_eq_top_of_card_eq_finrank (by simp), Submodule.span_le]
    rintro _ ⟨k, rfl⟩
    fin_cases k
    · exact m0
    · exact m1
    · exact m2
  have h4 := P.finrank_plane a
  rw [htop, finrank_top] at h4
  simp at h4

/-- there is a direction transverse to all planes -/
theorem exists_dir (hP : P.PlanonModular) : ∃ N : ℕ, ∀ a : P.Orientation, P.eta (P.dir N) ∉ a.1 := by
  have := P.finite_orientation hP
  have h : (⋃ a : P.Orientation, {N : ℕ | P.eta (P.dir N) ∈ a.1}).Finite := Set.finite_iUnion fun a => P.finite_dir a
  obtain ⟨N, hN⟩ := h.exists_notMem
  exact ⟨N, fun a ha => hN (Set.mem_iUnion.mpr ⟨a, ha⟩)⟩

/-- the coordinates adapted to the direction `dir N` -/
def frame (N : ℕ) : Frame T where
  t := P.dir N
  χt := P.co 0
  χu := P.co 1 - (N : ℤ) • P.co 0
  χv := P.co 2 - ((N : ℤ) ^ 2) • P.co 0
  ht := by
    unfold dir
    rw [dg_mul, dg_mul, dg_pow, dg_pow, dg_co_e, dg_co_e, dg_co_e]; simp
  hu := by
    have h : ∀ g : T, dg (P.co 1 - (N : ℤ) • P.co 0) g = dg (P.co 1) g - N * dg (P.co 0) g := fun g => rfl
    unfold dir
    rw [h]; simp only [dg_mul, dg_pow, dg_co_e]; simp
  hv := by
    have h : ∀ g : T, dg (P.co 2 - ((N : ℤ) ^ 2) • P.co 0) g = dg (P.co 2) g - (N : ℤ) ^ 2 * dg (P.co 0) g := fun g => rfl
    unfold dir
    rw [h]; simp only [dg_mul, dg_pow, dg_co_e]; simp
  ker h h1 h2 := by
    have h1' : dg (P.co 1) h = N * dg (P.co 0) h := sub_eq_zero.mp h1
    have h2' : dg (P.co 2) h = (N : ℤ) ^ 2 * dg (P.co 0) h := sub_eq_zero.mp h2
    refine Subgroup.mem_zpowers_iff.mpr ⟨dg (P.co 0) h, ?_⟩
    have key : ∀ k, dg (P.co k) (P.dir N ^ dg (P.co 0) h) = dg (P.co k) h := by
      intro k
      unfold dir
      rw [dg_zpow]
      simp only [dg_mul, dg_pow, dg_co_e]
      fin_cases k
      · simp
      · change _ = dg (P.co 1) h
        rw [h1']; simp; ring
      · change _ = dg (P.co 2) h
        rw [h2']; simp; ring
    exact P.basis.ext_elem (x := Additive.ofMul (P.dir N ^ dg (P.co 0) h)) (y := Additive.ofMul h) key

theorem frame_u (N : ℕ) : dg (P.frame N).χu (P.e 1) = 1 ∧ dg (P.frame N).χv (P.e 1) = 0 := by
  have h1 : dg (P.frame N).χu (P.e 1) = dg (P.co 1) (P.e 1) - N * dg (P.co 0) (P.e 1) := rfl
  have h2 : dg (P.frame N).χv (P.e 1) = dg (P.co 2) (P.e 1) - (N : ℤ) ^ 2 * dg (P.co 0) (P.e 1) := rfl
  rw [h1, h2]; simp only [dg_co_e]; simp

theorem frame_v (N : ℕ) : dg (P.frame N).χv (P.e 2) = 1 := by
  have h2 : dg (P.frame N).χv (P.e 2) = dg (P.co 2) (P.e 2) - (N : ℤ) ^ 2 * dg (P.co 0) (P.e 2) := rfl
  rw [h2]; simp only [dg_co_e]; simp

/-- in every plane there are the periods that are needed -/
theorem exists_periods (N : ℕ) (hN : ∀ a : P.Orientation, P.eta (P.dir N) ∉ a.1) (a : P.Orientation) :
    (∃ w ∈ P.Ta a, w ∈ (P.frame N).Kv ∧ dg (P.frame N).χu w ≠ 0) ∧ ∃ w ∈ P.Ta a, dg (P.frame N).χv w ≠ 0 := by
  have hu : dg (P.frame N).χu (P.dir N) = 0 := (P.frame N).hu
  have hv : dg (P.frame N).χv (P.dir N) = 0 := (P.frame N).hv
  constructor
  · obtain ⟨m, hm, k, h, hh, e1⟩ := P.exists_pow_eq (hN a) (P.e 1)
    have hu1 := congrArg (dg (P.frame N).χu) e1
    have hv1 := congrArg (dg (P.frame N).χv) e1
    rw [dg_mul, dg_pow, dg_zpow, hu, (P.frame_u N).1] at hu1
    rw [dg_mul, dg_pow, dg_zpow, hv, (P.frame_u N).2] at hv1
    exact ⟨h, hh, by rw [Frame.mem_Kv]; omega, by omega⟩
  · obtain ⟨m, hm, k, h, hh, e1⟩ := P.exists_pow_eq (hN a) (P.e 2)
    have hv1 := congrArg (dg (P.frame N).χv) e1
    rw [dg_mul, dg_pow, dg_zpow, hv, P.frame_v N] at hv1
    exact ⟨h, hh, by omega⟩

/-- in a planon-modular theory every nonzero sector is detected by a functional that is local along a transverse direction -/
theorem exists_local_detector (hP : P.PlanonModular) {t : T} (ht : ∀ a : P.Orientation, P.eta t ∉ a.1) {y : S} (hy : y ≠ 0) :
    ∃ φ : S →+ QZ, IsLocal t φ ∧ φ y ≠ 0 := by
  obtain ⟨a, p, hp⟩ := hP y hy
  obtain ⟨c, hc⟩ := CharacterModule.exists_character_apply_ne_zero_of_ne_zero hp
  refine ⟨AddMonoidHom.comp (c : ZMod P.n →+ QZ) (P.pair a p), fun x => ?_, hc⟩
  have hp0 : p ≠ 0 := by
    rintro rfl
    rw [map_zero] at hp; exact hp rfl
  obtain ⟨m, hm⟩ := P.pair_local a p x t (fun i hi => by
    by_contra hne
    exact hp0 (Subtype.ext (P.eq_zero_of_fix (ht a) p.2 hne (congrArg Subtype.val hi))))
  refine (Set.finite_Icc (-(m : ℤ)) m).subset fun k hk => ?_
  by_contra hout
  apply hk
  have h1 : (m : ℤ) ≤ |-k| := by
    rw [Set.mem_Icc, not_and_or, not_le, not_le] at hout
    rw [abs_neg]
    rcases hout with h | h
    · rw [abs_of_neg (by omega)]; omega
    · rw [abs_of_nonneg (by omega)]; omega
  have h2 := P.pair_inv a (t ^ k) (tr (t ^ (-k)) • p) x
  have h3 : tr (t ^ k) • tr (t ^ (-k)) • p = p := Subtype.ext (by
    change tr (t ^ k) • tr (t ^ (-k)) • (p : S) = p
    rw [← tr_mul_smul, zpow_neg, mul_inv_cancel, tr_one_smul])
  rw [h3, hm (-k) h1] at h2
  change c (P.pair a p (tr (t ^ k) • x)) = 0
  rw [h2]; exact map_zero (c : ZMod P.n →+ QZ)

end PTheory

/-! ### Injectivity from surjectivity -/

/-- functionals that are local along `t`, with the contragredient action -/
def dualLoc (T : Type*) [CommGroup T] (N : Type*) [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N] (t : T) :
    Submodule (MonoidAlgebra ℤ T) (Dual N) where
  carrier := {φ | IsLocal t (φ : N →+ QZ)}
  zero_mem' := fun y => Set.finite_empty.subset fun h hh => absurd rfl hh
  add_mem' := fun {φ ψ} hφ hψ y => by
    refine ((hφ y).union (hψ y)).subset fun h hh => ?_
    by_contra hne
    simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at hne
    exact hh (by
      change φ (tr (t ^ h) • y) + ψ (tr (t ^ h) • y) = 0
      exact (congrArg₂ (· + ·) hne.1 hne.2).trans (add_zero 0))
  smul_mem' := fun r φ hφ y => by
    refine (hφ (conj T r • y)).subset fun h hh => ?_
    change φ (tr (t ^ h) • conj T r • y) ≠ 0
    rw [tr_smul_comm]; exact hh

/-- **Injectivity from surjectivity.**  `S` finitely generated, `β` an invariant pairing on `S`, local along `t`, through which every functional that is
local along `t` is represented.  If these functionals separate the points of `S`, then `β` is nondegenerate. -/
theorem pairing_injective [Module.Finite (MonoidAlgebra ℤ T) S] {t : T} (β : S →+ S →+ QZ)
    (hinv : ∀ (h : T) (x y : S), β (tr h • x) (tr h • y) = β x y) (hloc : ∀ x, IsLocal t (β x))
    (hsurj : ∀ φ : S →+ QZ, IsLocal t φ → ∃ x, ∀ y, β x y = φ y)
    (hsep : ∀ y : S, y ≠ 0 → ∃ φ : S →+ QZ, IsLocal t φ ∧ φ y ≠ 0) (x : S) (hx : ∀ y, β x y = 0) : x = 0 := by
  have hadj : ∀ (g : T) (x y : S), β (tr g • x) y = β x (tr g⁻¹ • y) := fun g x y => by
    rw [← hinv g x (tr g⁻¹ • y), ← tr_mul_smul, mul_inv_cancel, tr_one_smul]
  have hadj' : ∀ (g : T) (x y : S), β x (tr g • y) = β (tr g⁻¹ • x) y := fun g x y => by
    rw [hadj, inv_inv]
  -- the map `x ↦ β(x, ·)`
  let F : S →ₗ[MonoidAlgebra ℤ T] dualLoc T S t := linOfTr
    (AddMonoidHom.mk' (fun x => ⟨β x, hloc x⟩) (fun x y => Subtype.ext (map_add β x y)))
    (fun g x => Subtype.ext (Dual.ext fun y => by
      change β (tr g • x) y = (tr g • toDual (β x)) y
      rw [hadj]; exact (Dual.tr_smul_apply g (toDual (β x)) y).symm))
  -- the map `y ↦ β(·, y)`
  let G : S →ₗ[MonoidAlgebra ℤ T] dualLoc T S t := linOfTr
    (AddMonoidHom.mk' (fun y => ⟨β.flip y, fun x => by
        refine ((hloc x y).preimage (f := fun k : ℤ => -k) (fun a _ b _ h => neg_injective h)).subset fun k hk => ?_
        change β x (tr (t ^ (-k)) • y) ≠ 0
        rw [zpow_neg, ← hadj]; exact hk⟩) (fun x y => Subtype.ext (map_add β.flip x y)))
    (fun g y => Subtype.ext (Dual.ext fun x => by
      change β x (tr g • y) = (tr g • toDual (β.flip y)) x
      rw [hadj']; exact (Dual.tr_smul_apply g (toDual (β.flip y)) x).symm))
  have hF : Function.Surjective F := by
    rintro ⟨φ, hφ⟩
    obtain ⟨x, h⟩ := hsurj φ hφ
    exact ⟨x, Subtype.ext (Dual.ext h)⟩
  have hG : Function.Injective G := by
    refine (injective_iff_map_eq_zero G).mpr fun y hy => ?_
    by_contra hne
    obtain ⟨φ, hφ, h1⟩ := hsep y hne
    obtain ⟨x, h2⟩ := hsurj φ hφ
    apply h1
    rw [← h2]
    exact DFunLike.congr_fun (congrArg Subtype.val hy) x
  have : Module.Finite (MonoidAlgebra ℤ T) (dualLoc T S t) := Module.Finite.of_surjective F hF
  have hinj := OrzechProperty.injective_of_surjective_of_injective G F hG hF
  exact (injective_iff_map_eq_zero F).mp hinj x (Subtype.ext (Dual.ext hx))

/-- `S ≅ S^⋆` with respect to the translations in `U`, a subgroup of finite index of `T`: there are a translation `t` in `U` that lies in none of the planes
`a ∈ 𝒜`, and an isomorphism `Φ : S ≅ S^⋆` that commutes with the translations in `U`.  For `U = T` this is the hypothesis of Theorem 5. -/
def PTheory.SelfDual {U : Type*} [CommGroup U] [Module (MonoidAlgebra ℤ U) S] (P : PTheory T S) (κ : Coarsening T U S) : Prop :=
  ∃ t : U, (∀ a : P.Orientation, P.η (Additive.ofMul (κ.ι t)) ∉ a.1) ∧
    ∃ Φ : S ≃+ localDual S (κ.ι t), ∀ (g : U) (x y : S), (Φ (tr (κ.ι g) • x)).1 y = (Φ x).1 (tr (κ.ι g)⁻¹ • y)

/-- **Theorem 5 for a subgroup of finite index**: it is enough that `S ≅ S^⋆` commutes with the translations in `U`. -/
theorem PTheory.SelfDual.constraint_group_dual {U : Type*} [CommGroup U] [Module (MonoidAlgebra ℤ U) S] [Module.Finite (MonoidAlgebra ℤ U) S]
    {P : PTheory T S} {κ : Coarsening T U S} (h : P.SelfDual κ) (hP : P.PlanonModular) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have : Group.FG U := κ.fg_U
  obtain ⟨t, ht, Φ, hΦ⟩ := h
  let B : CoreData.Duality ((P.coreData hP).restrict κ) QZ t :=
    { β := (localDual S (κ.ι t)).subtype.comp Φ.toAddMonoidHom
      inv := fun g x y => by
        change (Φ (tr g • x)).1 (tr g • y) = (Φ x).1 y
        rw [κ.compat, κ.compat, hΦ, ← tr_mul_smul, inv_mul_cancel, tr_one_smul]
      loc := fun x => κ.isLocal_iff.mpr (Φ x).2
      inj := fun x h => by
        have h1 : Φ x = 0 := Subtype.ext (AddMonoidHom.ext h)
        exact Φ.map_eq_zero_iff.mp h1
      surj := fun φ hφ => ⟨Φ.symm ⟨φ, κ.isLocal_iff.mp hφ⟩, fun y => by
        change (Φ (Φ.symm ⟨φ, κ.isLocal_iff.mp hφ⟩)).1 y = φ y
        rw [Φ.apply_symm_apply]⟩
      tv := ht }
  exact ⟨hfin, (P.coreData hP).core_of_restrict κ P.n_pos P.n_smul B⟩

/-- **`S ≅ S^⋆` for a module with a two-sided presentation.**  `P` is a planon-modular p-theory with translation group `T`, and `U ⊂ T` is a subgroup of finite
index.  `S ≅ Z / j(P₀)` as a module over the group ring of `U`, where `P₀` is a lattice module and `Z` the kernel of a map `d` between lattice modules,
and `S` is also the quotient of the local functionals on `ker j` by those that extend to local functionals on `P₀`.  The last clause says that the isomorphism
is natural: if `j ∘ E = E' ∘ j` and the functional `ξ` does not change under `E`, then `Φ (a ξ)` does not change under `E'`. -/
theorem PTheory.exists_selfDual_of_presentation {U : Type*} [CommGroup U] [Module (MonoidAlgebra ℤ U) S] (P : PTheory T S) (hP : P.PlanonModular)
    (κ : Coarsening T U S) [Module.Finite (MonoidAlgebra ℤ U) S] {V₀ V₁ V₂ Z : Type*} [AddCommGroup V₀] [AddCommGroup V₁]
    [AddCommGroup V₂] [AddCommGroup Z] [Module (MonoidAlgebra ℤ U) Z]
    (j : Lat U V₀ →ₗ[MonoidAlgebra ℤ U] Z) (i : Z →ₗ[MonoidAlgebra ℤ U] Lat U V₁) (hi : Function.Injective i)
    (d : Lat U V₁ →ₗ[MonoidAlgebra ℤ U] Lat U V₂) (hex : ∀ x, d x = 0 → ∃ z, i z = x) (hdi : ∀ z, d (i z) = 0)
    (σ : Z →ₗ[MonoidAlgebra ℤ U] S) (hσ : Function.Surjective σ) (hker : ∀ z, σ z = 0 ↔ z ∈ LinearMap.range j)
    (a : Loc U (LinearMap.ker j) →+ S) (ha : Function.Surjective a)
    (hak : ∀ ξ, a ξ = 0 → ∃ η ∈ Loc U (Lat U V₀), ∀ l : LinearMap.ker j, η l = (ξ : CharacterModule (LinearMap.ker j)) l)
    (haT : ∀ (g : U) ξ, a (tr g • ξ) = tr g⁻¹ • a ξ) :
    ∃ t : U, (∀ a : P.Orientation, P.η (Additive.ofMul (κ.ι t)) ∉ a.1) ∧
      ∃ Φ : S ≃+ localDual S (κ.ι t), (∀ (g : U) (x y : S), (Φ (tr (κ.ι g) • x)).1 y = (Φ x).1 (tr (κ.ι g)⁻¹ • y)) ∧
        ∀ (E : Lat U V₀ →ₗ[MonoidAlgebra ℤ U] Lat U V₀) (E' : Z →ₗ[MonoidAlgebra ℤ U] Z), (∀ p, j (E p) = E' (j p)) →
          ∀ ξ : Loc U (LinearMap.ker j), (∀ l l' : LinearMap.ker j, (l' : Lat U V₀) = E l →
            (ξ : CharacterModule (LinearMap.ker j)) l = (ξ : CharacterModule (LinearMap.ker j)) l') →
          ∀ z, (Φ (a ξ)).1 (σ (E' z)) = (Φ (a ξ)).1 (σ z) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have : Group.FG U := κ.fg_U
  obtain ⟨N, hN⟩ := P.exists_dir hP
  obtain ⟨fr, ⟨m, hm, hfrt⟩, hfru, hfrv⟩ := κ.exists_frame (P.frame N)
  -- the restricted data
  let D := P.coreData hP
  let D' := D.restrict κ
  have htv : ∀ a, D'.tv a fr.t := fun a => by
    change D.tv a (κ.ι fr.t)
    rw [hfrt]; exact D.tv_pow a _ (hN a) m hm
  -- the periods
  choose w hw1 hw2 hw3 using fun a => (P.exists_periods N hN a).1
  choose w' hw'1 hw'2 using fun a => (P.exists_periods N hN a).2
  choose k hk u hu using fun a => κ.pow_mem (w a)
  choose k' hk' u' hu' using fun a => κ.pow_mem (w' a)
  have hu1 : ∀ a, u a ∈ D'.Ta a := fun a => Subgroup.mem_comap.mpr (by rw [hu]; exact (P.Ta a).pow_mem (hw1 a) _)
  have hu2 : ∀ a, u a ∈ fr.Kv := fun a => by
    rw [Frame.mem_Kv, hfrv, hu, dg_pow, (P.frame N).mem_Kv.mp (hw2 a), mul_zero]
  have hu3 : ∀ a, dg fr.χu (u a) ≠ 0 := fun a => by
    rw [hfru, hu, dg_pow]; exact mul_ne_zero (by exact_mod_cast (hk a).ne') (hw3 a)
  have hu'1 : ∀ a, u' a ∈ D'.Ta a := fun a => Subgroup.mem_comap.mpr (by rw [hu']; exact (P.Ta a).pow_mem (hw'1 a) _)
  have hu'2 : ∀ a, dg fr.χv (u' a) ≠ 0 := fun a => by
    rw [hfrv, hu', dg_pow]; exact mul_ne_zero (by exact_mod_cast (hk' a).ne') (hw'2 a)
  have haprod : ∀ (s : Finset P.Orientation) (ξ : Loc U (LinearMap.ker j)),
      a ((∏ b ∈ s, (tr (u' b) - 1 : MonoidAlgebra ℤ U)) • ξ) = (∏ b ∈ s, (tr (u' b)⁻¹ - 1 : MonoidAlgebra ℤ U)) • a ξ := by
    intro s
    induction s using Finset.induction_on with
    | empty => intro ξ; simp
    | insert b s hb ih =>
      intro ξ
      rw [Finset.prod_insert hb, Finset.prod_insert hb, mul_smul, mul_smul, sub_one_smul'', sub_one_smul'', map_sub, haT, ih]
  obtain ⟨β, h1, h2, h3, h4⟩ := exists_pairing fr j i hi d hex hdi σ hσ hker a ha hak haT
    (f := ∏ b, (tr (u b) - 1)) (g := ∏ b, (tr (u' b) - 1))
    (prod_mem_Dv Finset.univ u fun b _ => ⟨hu2 b, hu3 b⟩) (D'.prod_smul_eq_zero u hu1)
    (prod_mem_Dv Finset.univ u' fun b _ => ⟨Subgroup.mem_top _, hu'2 b⟩) (D'.prod_smul_eq_zero u' hu'1)
    (fun ξ => by rw [haprod]; exact D'.prod_smul_eq_zero (fun b => (u' b)⁻¹) (fun b => (D'.Ta b).inv_mem (hu'1 b)) _)
  have hinj : ∀ x, (∀ y, β x y = 0) → x = 0 := pairing_injective β h1 h2 h3 fun y hy => by
    obtain ⟨φ, hφ, hφy⟩ := P.exists_local_detector hP (htv : ∀ a : P.Orientation, P.eta (κ.ι fr.t) ∉ a.1) hy
    exact ⟨φ, κ.isLocal_iff.mpr hφ, hφy⟩
  refine ⟨fr.t, htv, AddEquiv.ofBijective (AddMonoidHom.mk' (fun x => (⟨β x, κ.isLocal_iff.mp (h2 x)⟩ : localDual S (κ.ι fr.t)))
    (fun x y => Subtype.ext (map_add β x y))) ⟨(injective_iff_map_eq_zero _).mpr fun x hx => hinj x fun y => DFunLike.congr_fun (congrArg Subtype.val hx) y, ?_⟩, ?_, h4⟩
  · rintro ⟨φ, hφ⟩
    obtain ⟨x, hx⟩ := h3 φ (κ.isLocal_iff.mpr hφ)
    exact ⟨x, Subtype.ext (AddMonoidHom.ext hx)⟩
  · intro g x y
    change β (tr (κ.ι g) • x) y = β x (tr (κ.ι g)⁻¹ • y)
    rw [← map_inv, ← κ.compat, ← κ.compat, ← h1 g x (tr g⁻¹ • y), ← tr_mul_smul, mul_inv_cancel, tr_one_smul]

/-- the same without the last clause -/
theorem PTheory.selfDual_of_presentation {U : Type*} [CommGroup U] [Module (MonoidAlgebra ℤ U) S] (P : PTheory T S) (hP : P.PlanonModular)
    (κ : Coarsening T U S) [Module.Finite (MonoidAlgebra ℤ U) S] {V₀ V₁ V₂ Z : Type*} [AddCommGroup V₀] [AddCommGroup V₁]
    [AddCommGroup V₂] [AddCommGroup Z] [Module (MonoidAlgebra ℤ U) Z]
    (j : Lat U V₀ →ₗ[MonoidAlgebra ℤ U] Z) (i : Z →ₗ[MonoidAlgebra ℤ U] Lat U V₁) (hi : Function.Injective i)
    (d : Lat U V₁ →ₗ[MonoidAlgebra ℤ U] Lat U V₂) (hex : ∀ x, d x = 0 → ∃ z, i z = x) (hdi : ∀ z, d (i z) = 0)
    (σ : Z →ₗ[MonoidAlgebra ℤ U] S) (hσ : Function.Surjective σ) (hker : ∀ z, σ z = 0 ↔ z ∈ LinearMap.range j)
    (a : Loc U (LinearMap.ker j) →+ S) (ha : Function.Surjective a)
    (hak : ∀ ξ, a ξ = 0 → ∃ η ∈ Loc U (Lat U V₀), ∀ l : LinearMap.ker j, η l = (ξ : CharacterModule (LinearMap.ker j)) l)
    (haT : ∀ (g : U) ξ, a (tr g • ξ) = tr g⁻¹ • a ξ) : P.SelfDual κ := by
  obtain ⟨t, ht, Φ, hΦ, _⟩ := P.exists_selfDual_of_presentation hP κ j i hi d hex hdi σ hσ hker a ha hak haT
  exact ⟨t, ht, Φ, hΦ⟩

end PC4933
