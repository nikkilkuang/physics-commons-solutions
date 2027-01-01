import PC4933.Truncate

/-!
# The duality map `S → S^⋆`

`j : P → Z` is a map of `ℤT`-modules, `L = ker j`, `S = Z / j(P)`.  A local functional `ξ` on `L` and a functional `φ` on `Z` are related if there
are one-sided extensions `X, X'` of `ξ` to `P` (in the two directions of `χv`) and one-sided extensions `C, C'` of `X - X'` to `Z` (in the two
directions of `χu`) with `φ = C - C'`.  This relation is the graph of a map from (local functionals on `L`) / (local functionals on `P`)
to the functionals on `S` that are local along `t`, and if `P` is a lattice module and `Z` is the kernel of a map of lattice modules, every
functional on `S` that is local along `t` occurs.
-/

open Module

noncomputable section

namespace PC4933

variable {T : Type*} [CommGroup T]

variable (T) (N : Type*) [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N] in
/-- functionals that are local in all directions: `φ (h y) ≠ 0` for only finitely many `h ∈ T` -/
def Loc : Submodule (MonoidAlgebra ℤ T) (CharacterModule N) where
  carrier := {φ | ∀ y : N, {h : T | φ (tr h • y) ≠ 0}.Finite}
  zero_mem' := fun y => Set.finite_empty.subset fun h hh => absurd rfl hh
  add_mem' := fun {φ ψ} hφ hψ y => by
    refine ((hφ y).union (hψ y)).subset fun h hh => ?_
    by_contra hne
    simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at hne
    exact hh (by
      change φ (tr h • y) + ψ (tr h • y) = 0
      rw [hne.1, hne.2, add_zero])
  smul_mem' := fun r φ hφ y => by
    refine (hφ (r • y)).subset fun h hh => ?_
    change φ (tr h • r • y) ≠ 0
    rw [tr_smul_comm]; exact hh

section

variable {N P Z : Type*} [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N]
  [AddCommGroup P] [Module (MonoidAlgebra ℤ T) P] [AddCommGroup Z] [Module (MonoidAlgebra ℤ T) Z]

theorem Loc_le_OS (K : Subgroup T) (χ : Additive T →+ ℤ) : Loc T N ≤ OS N K χ := fun _ hφ y _ =>
  (hφ y).subset fun _ hh => hh.2.2

/-- one-sided along `χv` in all directions implies local along `ker χv` -/
theorem OS_top_le (fr : Frame T) (χ : Additive T →+ ℤ) : OS N ⊤ fr.χv ≤ OS N fr.Kv χ := fun _ hφ y _ =>
  (hφ y 0).subset fun h hh => ⟨Subgroup.mem_top h, le_of_eq hh.1, hh.2.2⟩

theorem OS_top_neg_le (fr : Frame T) (χ : Additive T →+ ℤ) : OS N ⊤ (-fr.χv) ≤ OS N fr.Kv χ := fun _ hφ y _ =>
  (hφ y 0).subset fun h hh => ⟨Subgroup.mem_top h, le_of_eq (by rw [dg_neg, show dg fr.χv h = 0 from hh.1, neg_zero]), hh.2.2⟩

/-- the relation between functionals `ξ` on `L = ker j` and `φ` on `Z` -/
def Rel (fr : Frame T) (j : P →ₗ[MonoidAlgebra ℤ T] Z) :
    Submodule (MonoidAlgebra ℤ T) (CharacterModule (LinearMap.ker j) × CharacterModule Z) where
  carrier := {q | ∃ X ∈ OS P ⊤ fr.χv, ∃ X' ∈ OS P ⊤ (-fr.χv), (∀ l : LinearMap.ker j, X l = q.1 l) ∧ (∀ l : LinearMap.ker j, X' l = q.1 l) ∧
    ∃ C ∈ OS Z fr.Kv fr.χu, ∃ C' ∈ OS Z fr.Kv (-fr.χu), (∀ p, C (j p) = X p - X' p) ∧ (∀ p, C' (j p) = X p - X' p) ∧ q.2 = C - C'}
  zero_mem' := ⟨0, Submodule.zero_mem _, 0, Submodule.zero_mem _, fun _ => rfl, fun _ => rfl, 0, Submodule.zero_mem _, 0, Submodule.zero_mem _,
    fun _ => (sub_zero _).symm, fun _ => (sub_zero _).symm, (sub_zero _).symm⟩
  add_mem' := by
    rintro ⟨ξ₁, φ₁⟩ ⟨ξ₂, φ₂⟩ ⟨X₁, hX₁, Y₁, hY₁, h1, h2, C₁, hC₁, D₁, hD₁, h3, h4, h5⟩ ⟨X₂, hX₂, Y₂, hY₂, k1, k2, C₂, hC₂, D₂, hD₂, k3, k4, k5⟩
    refine ⟨X₁ + X₂, Submodule.add_mem _ hX₁ hX₂, Y₁ + Y₂, Submodule.add_mem _ hY₁ hY₂, fun l => ?_, fun l => ?_,
      C₁ + C₂, Submodule.add_mem _ hC₁ hC₂, D₁ + D₂, Submodule.add_mem _ hD₁ hD₂, fun p => ?_, fun p => ?_, ?_⟩
    · exact congrArg₂ (· + ·) (h1 l) (k1 l)
    · exact congrArg₂ (· + ·) (h2 l) (k2 l)
    · change C₁ (j p) + C₂ (j p) = (X₁ p + X₂ p) - (Y₁ p + Y₂ p)
      rw [h3, k3]; abel
    · change D₁ (j p) + D₂ (j p) = (X₁ p + X₂ p) - (Y₁ p + Y₂ p)
      rw [h4, k4]; abel
    · change φ₁ + φ₂ = _
      rw [show φ₁ = C₁ - D₁ from h5, show φ₂ = C₂ - D₂ from k5]; abel
  smul_mem' := by
    rintro r ⟨ξ, φ⟩ ⟨X, hX, Y, hY, h1, h2, C, hC, D, hD, h3, h4, h5⟩
    refine ⟨r • X, Submodule.smul_mem _ _ hX, r • Y, Submodule.smul_mem _ _ hY, fun l => ?_, fun l => ?_,
      r • C, Submodule.smul_mem _ _ hC, r • D, Submodule.smul_mem _ _ hD, fun p => ?_, fun p => ?_, ?_⟩
    · exact h1 (r • l)
    · exact h2 (r • l)
    · change C (r • j p) = X (r • p) - Y (r • p)
      rw [← map_smul, h3]
    · change D (r • j p) = X (r • p) - Y (r • p)
      rw [← map_smul, h4]
    · change r • φ = _
      rw [show φ = C - D from h5, smul_sub]

variable (fr : Frame T) (j : P →ₗ[MonoidAlgebra ℤ T] Z)

/-- a functional related to `0` is `0` -/
theorem Rel.unique {f g : MonoidAlgebra ℤ T} (hf : f ∈ Dv fr.Kv fr.χu) (hfZ : ∀ z : Z, f • z ∈ LinearMap.range j)
    (hg : g ∈ Dv ⊤ fr.χv) (hgZ : ∀ z : Z, g • z ∈ LinearMap.range j) {φ : CharacterModule Z} (h : (0, φ) ∈ Rel fr j) : φ = 0 := by
  obtain ⟨X, hX, X', hX', h1, h2, C, hC, C', hC', h3, h4, h5⟩ := h
  -- `X` and `X'` vanish on `L`, so they come from functionals on `Z`
  obtain ⟨Λ, hΛ, e1⟩ := exists_ext j hg hgZ hX fun l hl => h1 ⟨l, hl⟩
  obtain ⟨Λ', hΛ', e2⟩ := exists_ext j (Dv_neg (⊤ : Subgroup T) fr.χv ▸ hg) hgZ hX' fun l hl => h2 ⟨l, hl⟩
  have e3 : C - (Λ - Λ') = 0 := by
    refine ext_unique j hf hfZ (Submodule.sub_mem _ hC (Submodule.sub_mem _ (OS_top_le fr _ hΛ) (OS_top_neg_le fr _ hΛ'))) fun p => ?_
    change C (j p) - (Λ (j p) - Λ' (j p)) = 0
    rw [h3, e1, e2, sub_self]
  have e4 : C' - (Λ - Λ') = 0 := by
    refine ext_unique j (Dv_neg fr.Kv fr.χu ▸ hf) hfZ (Submodule.sub_mem _ hC' (Submodule.sub_mem _ (OS_top_le fr _ hΛ) (OS_top_neg_le fr _ hΛ'))) fun p => ?_
    change C' (j p) - (Λ (j p) - Λ' (j p)) = 0
    rw [h4, e1, e2, sub_self]
  change φ = C - C' at h5
  rw [h5, sub_eq_zero.mp e3, sub_eq_zero.mp e4, sub_self]

/-- every local functional `ξ` on `L` for which `g ξ` extends to a local functional on `P` is related to some `φ` -/
theorem Rel.exists {f g : MonoidAlgebra ℤ T} (hf : f ∈ Dv fr.Kv fr.χu) (hfZ : ∀ z : Z, f • z ∈ LinearMap.range j)
    (hg : g ∈ Dv ⊤ fr.χv) {ξ : CharacterModule (LinearMap.ker j)} (hξ : ξ ∈ Loc T (LinearMap.ker j))
    {η : CharacterModule P} (hη : η ∈ Loc T P) (h : ∀ l : LinearMap.ker j, η l = (g • ξ) l) : ∃ φ, (ξ, φ) ∈ Rel fr j := by
  -- one-sided extensions of `ξ`
  have key : ∀ χ : Additive T →+ ℤ, g ∈ Dv ⊤ χ → ∃ X ∈ OS P ⊤ χ, ∀ l : LinearMap.ker j, X l = ξ l := by
    intro χ hgχ
    obtain ⟨X, hX, h1⟩ := exists_div_Dv hgχ (Loc_le_OS ⊤ χ hη)
    refine ⟨X, hX, ?_⟩
    have h2 : CharacterModule.dual (LinearMap.ker j).subtype X - ξ = 0 := by
      refine eq_zero_of_Dv hgχ (Submodule.sub_mem _ (OS_comp _ hX) (Loc_le_OS ⊤ χ hξ)) ?_
      rw [smul_sub, ← map_smul, h1, sub_eq_zero]
      exact cext h
    exact fun l => DFunLike.congr_fun (sub_eq_zero.mp h2) l
  obtain ⟨X, hX, h1⟩ := key fr.χv hg
  obtain ⟨X', hX', h2⟩ := key (-fr.χv) (Dv_neg (⊤ : Subgroup T) fr.χv ▸ hg)
  have h0 : ∀ l, j l = 0 → (X - X') l = 0 := fun l hl => by
    change X l - X' l = 0
    rw [h1 ⟨l, hl⟩, h2 ⟨l, hl⟩, sub_self]
  obtain ⟨C, hC, h3⟩ := exists_ext j hf hfZ (Submodule.sub_mem _ (OS_top_le fr fr.χu hX) (OS_top_neg_le fr fr.χu hX')) h0
  obtain ⟨C', hC', h4⟩ := exists_ext j (Dv_neg fr.Kv fr.χu ▸ hf) hfZ
    (Submodule.sub_mem _ (OS_top_le fr (-fr.χu) hX) (OS_top_neg_le fr (-fr.χu) hX')) h0
  exact ⟨C - C', X, hX, X', hX', h1, h2, C, hC, C', hC', h3, h4, rfl⟩

/-- the restriction to `L` of a local functional on `P` is related to `0` -/
theorem Rel.of_local {η : CharacterModule P} (hη : η ∈ Loc T P) {ξ : CharacterModule (LinearMap.ker j)}
    (h : ∀ l : LinearMap.ker j, η l = ξ l) : (ξ, 0) ∈ Rel fr j :=
  ⟨η, Loc_le_OS _ _ hη, η, Loc_le_OS _ _ hη, h, h, 0, Submodule.zero_mem _, 0, Submodule.zero_mem _,
    fun p => (sub_self (η p)).symm, fun p => (sub_self (η p)).symm, (sub_zero _).symm⟩

/-- **Naturality.**  Let `E`, `E'` be endomorphisms of `P` and `Z` with `j ∘ E = E' ∘ j`.  If `ξ` is related to `φ`, then `ξ ∘ E` is related to `φ ∘ E'`. -/
theorem Rel.map {E : P →ₗ[MonoidAlgebra ℤ T] P} {E' : Z →ₗ[MonoidAlgebra ℤ T] Z} (hE : ∀ p, j (E p) = E' (j p))
    {ξ ξ' : CharacterModule (LinearMap.ker j)} {φ : CharacterModule Z} (h : (ξ, φ) ∈ Rel fr j)
    (hξ : ∀ l l' : LinearMap.ker j, (l' : P) = E l → ξ' l = ξ l') : (ξ', CharacterModule.dual E' φ) ∈ Rel fr j := by
  obtain ⟨X, hX, X', hX', h1, h2, C, hC, C', hC', h3, h4, h5⟩ := h
  have hmem : ∀ l : LinearMap.ker j, E l ∈ LinearMap.ker j := fun l => by
    rw [LinearMap.mem_ker, hE, show j l = 0 from l.2, map_zero]
  have hj : ∀ p, E' (j p) = j (E p) := fun p => (hE p).symm
  refine ⟨CharacterModule.dual E X, OS_comp E hX, CharacterModule.dual E X', OS_comp E hX', fun l => ?_, fun l => ?_,
    CharacterModule.dual E' C, OS_comp E' hC, CharacterModule.dual E' C', OS_comp E' hC', fun p => ?_, fun p => ?_, ?_⟩
  · exact (h1 ⟨E l, hmem l⟩).trans (hξ l ⟨E l, hmem l⟩ rfl).symm
  · exact (h2 ⟨E l, hmem l⟩).trans (hξ l ⟨E l, hmem l⟩ rfl).symm
  · change C (E' (j p)) = X (E p) - X' (E p)
    rw [hj, h3]
  · change C' (E' (j p)) = X (E p) - X' (E p)
    rw [hj, h4]
  · change CharacterModule.dual E' φ = _
    rw [show φ = C - C' from h5, map_sub]

/-- In this situation, if `ξ` does not change under `E`, then `φ` does not change under `E'`. -/
theorem Rel.invariant {f g : MonoidAlgebra ℤ T} (hf : f ∈ Dv fr.Kv fr.χu) (hfZ : ∀ z : Z, f • z ∈ LinearMap.range j)
    (hg : g ∈ Dv ⊤ fr.χv) (hgZ : ∀ z : Z, g • z ∈ LinearMap.range j)
    {E : P →ₗ[MonoidAlgebra ℤ T] P} {E' : Z →ₗ[MonoidAlgebra ℤ T] Z} (hE : ∀ p, j (E p) = E' (j p))
    {ξ : CharacterModule (LinearMap.ker j)} {φ : CharacterModule Z} (h : (ξ, φ) ∈ Rel fr j)
    (hξ : ∀ l l' : LinearMap.ker j, (l' : P) = E l → ξ l = ξ l') (z : Z) : φ (E' z) = φ z := by
  have h1 := Submodule.sub_mem _ (Rel.map fr j hE h hξ) h
  rw [Prod.mk_sub_mk, sub_self] at h1
  exact DFunLike.congr_fun (sub_eq_zero.mp (Rel.unique fr j hf hfZ hg hgZ h1)) z

theorem Rel.vanish {ξ : CharacterModule (LinearMap.ker j)} {φ : CharacterModule Z} (h : (ξ, φ) ∈ Rel fr j) (p : P) : φ (j p) = 0 := by
  obtain ⟨X, _, X', _, _, _, C, _, C', _, h3, h4, h5⟩ := h
  rw [show φ = C - C' from h5]
  change C (j p) - C' (j p) = 0
  rw [h3, h4, sub_self]

theorem Rel.isLocal {ξ : CharacterModule (LinearMap.ker j)} {φ : CharacterModule Z} (h : (ξ, φ) ∈ Rel fr j) : IsLocal fr.t (φ : Z →+ QZ) := by
  obtain ⟨X, _, X', _, _, _, C, hC, C', hC', _, _, h5⟩ := h
  have h1 := fr.isLocal_of_OS hC
  have h2 : IsLocal fr.t (C' : Z →+ QZ) := by
    let fr' : Frame T := { fr with χu := -fr.χu, hu := by rw [dg_neg, fr.hu, neg_zero], ker := fun h h1 h2 => fr.ker h (by rw [dg_neg] at h1; omega) h2 }
    exact fr'.isLocal_of_OS (N := Z) hC'
  intro y
  refine ((h1 y).union (h2 y)).subset fun k hk => ?_
  by_contra hne
  simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at hne
  apply hk
  rw [show φ = C - C' from h5]
  exact sub_eq_zero.mpr (hne.1.trans hne.2.symm)

end

/-- **Surjectivity.**  If `P` is a lattice module and `Z` is the kernel of a map between lattice modules, then every functional on `Z` that is local along `t`
and vanishes on `j(P)` is related to a local functional on `L`. -/
theorem Rel.surjective (fr : Frame T) {V₀ V₁ V₂ Z : Type*} [AddCommGroup V₀] [AddCommGroup V₁] [AddCommGroup V₂] [AddCommGroup Z]
    [Module (MonoidAlgebra ℤ T) Z] (j : Lat T V₀ →ₗ[MonoidAlgebra ℤ T] Z) (i : Z →ₗ[MonoidAlgebra ℤ T] Lat T V₁) (hi : Function.Injective i)
    (d : Lat T V₁ →ₗ[MonoidAlgebra ℤ T] Lat T V₂) (hex : ∀ x, d x = 0 → ∃ z, i z = x) (hdi : ∀ z, d (i z) = 0)
    {φ : CharacterModule Z} (hφ : IsLocal fr.t (φ : Z →+ QZ)) (h0 : ∀ p, φ (j p) = 0) : ∃ ξ ∈ Loc T (LinearMap.ker j), (ξ, φ) ∈ Rel fr j := by
  obtain ⟨C, hC, C', hC', h1⟩ := fr.first_truncation i hi d hex hdi hφ
  have h2 : ∀ p, C (j p) = C' (j p) := fun p => by
    have h3 : C (j p) - C' (j p) = φ (j p) := DFunLike.congr_fun h1 (j p)
    rw [h0] at h3
    exact sub_eq_zero.mp h3
  -- the restriction `ψ` of `C` to `P` is local along `ker χv`
  let ψ : CharacterModule (Lat T V₀) := CharacterModule.dual j C
  have hψ : ∀ x, {h : T | h ∈ fr.Kv ∧ ψ (tr h • x) ≠ 0}.Finite := by
    intro x
    refine ((hC (j x) 0).union (hC' (j x) 0)).subset fun h hh => ?_
    have e1 : ψ (tr h • x) = C (tr h • j x) := by rw [← map_smul]; rfl
    have e2 : ψ (tr h • x) = C' (tr h • j x) := by rw [← map_smul, ← h2]; rfl
    rcases le_total (dg fr.χu h) 0 with hle | hle
    · exact Or.inl ⟨hh.1, hle, e1 ▸ hh.2⟩
    · exact Or.inr ⟨hh.1, by rw [dg_neg]; omega, e2 ▸ hh.2⟩
  obtain ⟨X, hX, X', hX', h3⟩ := fr.second_truncation hψ
  have h4 : ∀ p, C (j p) = X p - X' p := fun p => (DFunLike.congr_fun h3 p).symm
  let ξ : CharacterModule (LinearMap.ker j) := CharacterModule.dual (LinearMap.ker j).subtype X
  have h5 : ∀ l : LinearMap.ker j, X' l = ξ l := fun l => by
    have h6 := h4 l
    rw [show j l = 0 from l.2, map_zero] at h6
    exact (sub_eq_zero.mp h6.symm).symm
  refine ⟨ξ, fun l => ?_, X, hX, X', hX', fun l => rfl, h5, C, hC, C', hC', h4, fun p => (h2 p).symm.trans (h4 p), h1.symm⟩
  refine ((hX l 0).union (hX' l 0)).subset fun h hh => ?_
  rcases le_total (dg fr.χv h) 0 with hle | hle
  · exact Or.inl ⟨Subgroup.mem_top h, hle, hh⟩
  · refine Or.inr ⟨Subgroup.mem_top h, by rw [dg_neg]; omega, ?_⟩
    have h7 := h5 (tr h • l)
    intro h8
    apply hh
    rw [← h7]; exact h8

/-- a homomorphism from its graph -/
theorem exists_hom_of_graph {A B : Type*} [AddCommGroup A] [AddCommGroup B] (D : AddSubgroup (A × B)) (h1 : ∀ a, ∃ b, (a, b) ∈ D)
    (h2 : ∀ b, (0, b) ∈ D → b = 0) : ∃ f : A →+ B, ∀ a b, (a, b) ∈ D ↔ f a = b := by
  choose f hf using h1
  have huniq : ∀ a b b', (a, b) ∈ D → (a, b') ∈ D → b = b' := fun a b b' h h' => by
    have h3 := D.sub_mem h h'
    rw [Prod.mk_sub_mk, sub_self] at h3
    exact sub_eq_zero.mp (h2 _ h3)
  refine ⟨AddMonoidHom.mk' f fun a a' => huniq _ _ _ (hf _) (D.add_mem (hf a) (hf a')), fun a b => ⟨fun h => huniq _ _ _ (hf a) h, fun h => ?_⟩⟩
  rw [← h]; exact hf a

/-- **The duality pairing.**  `P = Lat T V₀ → Z = ker (Lat T V₁ → Lat T V₂)`, `S = Z / j(P)`, `L = ker j`; `a` identifies the local functionals on `L`
modulo those of `P` with `S` (with the inverse translation action).  If products `f`, `g` of factors `w - 1` annihilate `S`, with `w ∈ ker χv`, `χu w ≠ 0`
for `f` and `χv w ≠ 0` for `g`, then there is an invariant pairing on `S` through which every functional that is local along `t` is represented.  It is natural:
if `j ∘ E = E' ∘ j` and the functional `ξ` does not change under `E`, then the functional `β (a ξ)` does not change under `E'`. -/
theorem exists_pairing (fr : Frame T) {V₀ V₁ V₂ Z S : Type*} [AddCommGroup V₀] [AddCommGroup V₁] [AddCommGroup V₂] [AddCommGroup Z]
    [Module (MonoidAlgebra ℤ T) Z] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]
    (j : Lat T V₀ →ₗ[MonoidAlgebra ℤ T] Z) (i : Z →ₗ[MonoidAlgebra ℤ T] Lat T V₁) (hi : Function.Injective i)
    (d : Lat T V₁ →ₗ[MonoidAlgebra ℤ T] Lat T V₂) (hex : ∀ x, d x = 0 → ∃ z, i z = x) (hdi : ∀ z, d (i z) = 0)
    (σ : Z →ₗ[MonoidAlgebra ℤ T] S) (hσ : Function.Surjective σ) (hker : ∀ z, σ z = 0 ↔ z ∈ LinearMap.range j)
    (a : Loc T (LinearMap.ker j) →+ S) (ha : Function.Surjective a)
    (hak : ∀ ξ, a ξ = 0 → ∃ η ∈ Loc T (Lat T V₀), ∀ l : LinearMap.ker j, η l = (ξ : CharacterModule (LinearMap.ker j)) l)
    (haT : ∀ (g : T) ξ, a (tr g • ξ) = tr g⁻¹ • a ξ)
    {f g : MonoidAlgebra ℤ T} (hf : f ∈ Dv fr.Kv fr.χu) (hfS : ∀ x : S, f • x = 0) (hg : g ∈ Dv ⊤ fr.χv) (hgS : ∀ x : S, g • x = 0)
    (hga : ∀ ξ, a (g • ξ) = 0) :
    ∃ β : S →+ S →+ QZ, (∀ (h : T) (x y : S), β (tr h • x) (tr h • y) = β x y) ∧ (∀ x, IsLocal fr.t (β x)) ∧
      (∀ φ : S →+ QZ, IsLocal fr.t φ → ∃ x, ∀ y, β x y = φ y) ∧
      ∀ (E : Lat T V₀ →ₗ[MonoidAlgebra ℤ T] Lat T V₀) (E' : Z →ₗ[MonoidAlgebra ℤ T] Z), (∀ p, j (E p) = E' (j p)) →
        ∀ ξ : Loc T (LinearMap.ker j), (∀ l l' : LinearMap.ker j, (l' : Lat T V₀) = E l →
          (ξ : CharacterModule (LinearMap.ker j)) l = (ξ : CharacterModule (LinearMap.ker j)) l') → ∀ z, β (a ξ) (σ (E' z)) = β (a ξ) (σ z) := by
  have hfZ : ∀ z : Z, f • z ∈ LinearMap.range j := fun z => (hker _).mp (by rw [map_smul, hfS])
  have hgZ : ∀ z : Z, g • z ∈ LinearMap.range j := fun z => (hker _).mp (by rw [map_smul, hgS])
  -- the graph
  let D : AddSubgroup (S × CharacterModule S) :=
    { carrier := {q | ∃ ξ : Loc T (LinearMap.ker j), a ξ = q.1 ∧ ((ξ : CharacterModule (LinearMap.ker j)), CharacterModule.dual σ q.2) ∈ Rel fr j}
      zero_mem' := ⟨0, map_zero a, Submodule.zero_mem _⟩
      add_mem' := by
        rintro ⟨x, φ⟩ ⟨x', φ'⟩ ⟨ξ, h1, h2⟩ ⟨ξ', h1', h2'⟩
        exact ⟨ξ + ξ', by rw [map_add, h1, h1']; rfl, Submodule.add_mem _ h2 h2'⟩
      neg_mem' := by
        rintro ⟨x, φ⟩ ⟨ξ, h1, h2⟩
        exact ⟨-ξ, by rw [map_neg, h1]; rfl, Submodule.neg_mem _ h2⟩ }
  have hD : ∀ x φ, (x, φ) ∈ D ↔ ∃ ξ : Loc T (LinearMap.ker j), a ξ = x ∧ ((ξ : CharacterModule (LinearMap.ker j)), CharacterModule.dual σ φ) ∈ Rel fr j :=
    fun x φ => Iff.rfl
  have hdesc : ∀ φ : CharacterModule Z, (∀ p, φ (j p) = 0) → ∃ φ' : CharacterModule S, CharacterModule.dual σ φ' = φ := by
    intro φ hφ
    obtain ⟨φ', h⟩ := exists_lift σ.toAddMonoidHom φ (fun z hz => by
      obtain ⟨p, rfl⟩ := (hker z).mp hz
      exact hφ p)
    exact ⟨φ', cext h⟩
  have hex' : ∀ ξ : Loc T (LinearMap.ker j), ∃ φ' : CharacterModule S,
      ((ξ : CharacterModule (LinearMap.ker j)), CharacterModule.dual σ φ') ∈ Rel fr j := by
    intro ξ
    obtain ⟨η, h1, h2⟩ := hak (g • ξ) (hga ξ)
    obtain ⟨φ, hφ⟩ := Rel.exists fr j hf hfZ hg ξ.2 h1 h2
    obtain ⟨φ', rfl⟩ := hdesc φ (Rel.vanish fr j hφ)
    exact ⟨φ', hφ⟩
  obtain ⟨β, hβ⟩ := exists_hom_of_graph D (fun x => by
    obtain ⟨ξ, rfl⟩ := ha x
    obtain ⟨φ', hφ⟩ := hex' ξ
    exact ⟨φ', ξ, rfl, hφ⟩) (fun φ h => by
    obtain ⟨ξ, h1, h2⟩ := h
    obtain ⟨η, h3, h4⟩ := hak ξ h1
    have h5 := Submodule.sub_mem _ h2 (Rel.of_local fr j h3 h4)
    rw [Prod.mk_sub_mk, sub_self, sub_zero] at h5
    have h6 := Rel.unique fr j hf hfZ hg hgZ h5
    exact CharacterModule.dual_injective_of_surjective σ hσ (h6.trans (map_zero _).symm))
  have hsmul : ∀ (h : T) x φ, (x, φ) ∈ D → (tr h • x, tr h⁻¹ • φ) ∈ D := by
    rintro h x φ ⟨ξ, h1, h2⟩
    refine ⟨tr h⁻¹ • ξ, ?_, ?_⟩
    · rw [haT, inv_inv, h1]
    · have h3 := Submodule.smul_mem _ (tr h⁻¹) h2
      rw [map_smul]; exact h3
  refine ⟨β, fun h x y => ?_, fun x => ?_, fun φ hφ => ?_, fun E E' hE ξ hξ z => ?_⟩
  · have h1 := (hβ _ _).mp (hsmul h x (β x) ((hβ _ _).mpr rfl))
    have h2 : β (tr h • x) (tr h • y) = β x (tr h⁻¹ • tr h • y) := DFunLike.congr_fun h1 (tr h • y)
    refine h2.trans ?_
    rw [← tr_mul_smul, inv_mul_cancel, tr_one_smul]
    rfl
  · obtain ⟨ξ, _, h2⟩ := (hβ x (β x)).mpr rfl
    have h3 := Rel.isLocal fr j h2
    intro y
    obtain ⟨z, rfl⟩ := hσ y
    refine (h3 z).subset fun k hk => ?_
    change β x (σ (tr (fr.t ^ k) • z)) ≠ 0
    rw [map_smul]; exact hk
  · obtain ⟨ξ, h1, h2⟩ := Rel.surjective fr j i hi d hex hdi (φ := CharacterModule.dual σ (φ : CharacterModule S)) (fun z => by
      refine (hφ (σ z)).subset fun k hk => ?_
      change φ (tr (fr.t ^ k) • σ z) ≠ 0
      rw [← map_smul]; exact hk) (fun p => by
      change φ (σ (j p)) = 0
      rw [(hker _).mpr ⟨p, rfl⟩, map_zero])
    have h3 := (hβ (a ⟨ξ, h1⟩) φ).mp ⟨⟨ξ, h1⟩, rfl, h2⟩
    exact ⟨a ⟨ξ, h1⟩, fun y => DFunLike.congr_fun h3 y⟩
  · obtain ⟨φ', hφ⟩ := hex' ξ
    have h1 : ∀ y, β (a ξ) y = φ' y := DFunLike.congr_fun ((hβ (a ξ) φ').mp ⟨ξ, rfl, hφ⟩)
    exact (h1 _).trans ((Rel.invariant fr j hf hfZ hg hgZ hE hφ hξ z).trans (h1 _).symm)

end PC4933
