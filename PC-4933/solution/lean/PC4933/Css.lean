import PC4933.Braiding

/-!
# CSS codes (Corollary A2)

The point-like sectors of a CSS code are `S = S_X ⊕ S_Z`, where `S_X` consists of the sectors that violate only stabilizers of `X` type.  `C` and `W₁` split in the same way, and
`C_X ≅ Hom(W₁^Z, ℚ/ℤ)`, `C_Z ≅ Hom(W₁^X, ℚ/ℤ)`.  The proof: the isomorphism `Φ : S ≅ S^⋆` of `Pauli.lean` is natural, so the functional of an element of `S_X` vanishes on `S_X`, and the
one of an element of `S_Z` on `S_Z`.  By formula (4.3) the character of `W₁` that belongs to an element of `C_X` then vanishes on `W₁^X`.
-/

open Module

noncomputable section

namespace PC4933

/-! ### `C` and `W₁` of a module with two families of submodules -/

section general

variable {R A N N' : Type*} [Ring R] [AddCommGroup N] [Module R N] [AddCommGroup N'] [Module R N']

/-- the cokernel of `N → ∏_a N / K_a`.  For `N = S` and the submodules `K_a` of a p-theory this is the constraint group `C`. -/
abbrev Coker (K : A → Submodule R N) := (∀ a, N ⧸ K a) ⧸ LinearMap.range (LinearMap.pi fun a => (K a).mkQ)

/-- the class of `(x_a mod K_a)_a` -/
def Coker.mk (K : A → Submodule R N) (x : A → N) : Coker K := (LinearMap.range (LinearMap.pi fun a => (K a).mkQ)).mkQ fun a => (K a).mkQ (x a)

theorem Coker.exists_mk (K : A → Submodule R N) (c : Coker K) : ∃ x, Coker.mk K x = c := by
  obtain ⟨q, rfl⟩ := Submodule.mkQ_surjective _ c
  choose x hx using fun a => Submodule.mkQ_surjective _ (q a)
  exact ⟨x, congrArg _ (funext hx)⟩

theorem Coker.mk_eq_zero (K : A → Submodule R N) (x : A → N) : Coker.mk K x = 0 ↔ ∃ s, ∀ a, x a - s ∈ K a := by
  unfold Coker.mk
  rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
  refine exists_congr fun s => ?_
  rw [funext_iff]
  refine forall_congr' fun a => ?_
  rw [LinearMap.pi_apply, eq_comm, ← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]

theorem Coker.mk_add (K : A → Submodule R N) (x y : A → N) : Coker.mk K (fun a => x a + y a) = Coker.mk K x + Coker.mk K y := by
  unfold Coker.mk
  rw [← map_add]
  exact congrArg _ (funext fun a => map_add _ _ _)

/-- a homomorphism that maps `K_a` to `K'_a` -/
def Coker.map (K : A → Submodule R N) (K' : A → Submodule R N') (f : N →ₗ[R] N') (h : ∀ a, K a ≤ (K' a).comap f) : Coker K →ₗ[R] Coker K' :=
  Submodule.mapQ _ _ (LinearMap.pi fun a => (Submodule.mapQ (K a) (K' a) f (h a)) ∘ₗ LinearMap.proj a) (by
    rintro _ ⟨x, rfl⟩; exact ⟨f x, rfl⟩)

theorem Coker.map_mk (K : A → Submodule R N) (K' : A → Submodule R N') (f : N →ₗ[R] N') (h : ∀ a, K a ≤ (K' a).comap f) (x : A → N) :
    Coker.map K K' f h (Coker.mk K x) = Coker.mk K' fun a => f (x a) := rfl

/-- the quotient `N / Σ_a N_a`.  For `N = S` and the modules `S_a` of planons of a p-theory this is `W₁`. -/
abbrev QuotSum (L : A → Submodule R N) := N ⧸ ⨆ a, L a

/-- a homomorphism that maps `L_a` to `L'_a` -/
def QuotSum.map (L : A → Submodule R N) (L' : A → Submodule R N') (f : N →ₗ[R] N') (h : ∀ a, L a ≤ (L' a).comap f) : QuotSum L →ₗ[R] QuotSum L' :=
  Submodule.mapQ _ _ f (iSup_le fun a => (h a).trans (Submodule.comap_mono (le_iSup L' a)))

theorem QuotSum.map_mk (L : A → Submodule R N) (L' : A → Submodule R N') (f : N →ₗ[R] N') (h : ∀ a, L a ≤ (L' a).comap f) (x : N) :
    QuotSum.map L L' f h ((⨆ a, L a).mkQ x) = (⨆ a, L' a).mkQ (f x) := rfl

/-! ### A decomposition `N = X ⊕ Z` that is respected by the submodules -/

variable {X Z : Submodule R N} (h : IsCompl X Z)

/-- `N_a ∩ M` as a submodule of `M` -/
abbrev part (K : A → Submodule R N) (M : Submodule R N) : A → Submodule R M := fun a => (K a).comap M.subtype

/-- the projections map `K_a` to itself -/
def Splits (K : A → Submodule R N) (X Z : Submodule R N) : Prop := ∀ (h : IsCompl X Z) (a : A), ∀ x ∈ K a, X.projection Z h x ∈ K a

theorem Splits.symm {K : A → Submodule R N} (hK : Splits K X Z) : Splits K Z X := fun h a x hx => by
  rw [Submodule.projection_eq_self_sub_projection h.symm]
  exact Submodule.sub_mem _ hx (hK h.symm a x hx)

include h in
/-- `Coker` respects the decomposition -/
theorem Coker.split {K : A → Submodule R N} (hK : Splits K X Z) :
    Function.Bijective ((Coker.map (part K X) K X.subtype fun _ => le_rfl).toAddMonoidHom.coprod (Coker.map (part K Z) K Z.subtype fun _ => le_rfl).toAddMonoidHom) := by
  have hf : ∀ c d, ((Coker.map (part K X) K X.subtype fun _ => le_rfl).toAddMonoidHom.coprod (Coker.map (part K Z) K Z.subtype fun _ => le_rfl).toAddMonoidHom) (c, d) =
    Coker.map (part K X) K X.subtype (fun _ => le_rfl) c + Coker.map (part K Z) K Z.subtype (fun _ => le_rfl) d := fun c d => rfl
  refine ⟨(injective_iff_map_eq_zero _).mpr ?_, ?_⟩
  · rintro ⟨c, d⟩ hcd
    obtain ⟨x, rfl⟩ := Coker.exists_mk _ c
    obtain ⟨z, rfl⟩ := Coker.exists_mk _ d
    rw [hf, Coker.map_mk, Coker.map_mk, ← Coker.mk_add, Coker.mk_eq_zero] at hcd
    obtain ⟨s, hs⟩ := hcd
    refine Prod.ext ((Coker.mk_eq_zero _ _).mpr ⟨X.projectionOnto Z h s, fun a => ?_⟩) ((Coker.mk_eq_zero _ _).mpr ⟨Z.projectionOnto X h.symm s, fun a => ?_⟩)
    · have h1 := hK h a _ (hs a)
      rw [map_sub, map_add, Submodule.subtype_apply, Submodule.subtype_apply, Submodule.projection_apply_left, Submodule.projection_apply_right, add_zero] at h1
      exact h1
    · have h1 := hK.symm h.symm a _ (hs a)
      rw [map_sub, map_add, Submodule.subtype_apply, Submodule.subtype_apply, Submodule.projection_apply_left, Submodule.projection_apply_right, zero_add] at h1
      exact h1
  · intro c
    obtain ⟨x, rfl⟩ := Coker.exists_mk _ c
    refine ⟨(Coker.mk _ fun a => X.projectionOnto Z h (x a), Coker.mk _ fun a => Z.projectionOnto X h.symm (x a)), ?_⟩
    rw [hf, Coker.map_mk, Coker.map_mk, ← Coker.mk_add]
    exact congrArg _ (funext fun a => Submodule.projection_add_projection_eq_self h (x a))

/-- the projection to `X` maps `Σ_a L_a` to `Σ_a (L_a ∩ X)` -/
theorem Splits.projectionOnto_mem {L : A → Submodule R N} (hL : Splits L X Z) {x : N} (hx : x ∈ ⨆ a, L a) : X.projectionOnto Z h x ∈ ⨆ a, part L X a := by
  induction hx using Submodule.iSup_induction' with
  | mem a x hx => exact Submodule.mem_iSup_of_mem (p := part L X) a (hL h a x hx)
  | zero => rw [map_zero]; exact Submodule.zero_mem _
  | add x y _ _ hx hy => rw [map_add]; exact Submodule.add_mem _ hx hy

include h in
/-- `QuotSum` respects the decomposition -/
theorem QuotSum.split {L : A → Submodule R N} (hL : Splits L X Z) :
    Function.Bijective ((QuotSum.map (part L X) L X.subtype fun _ => le_rfl).toAddMonoidHom.coprod (QuotSum.map (part L Z) L Z.subtype fun _ => le_rfl).toAddMonoidHom) := by
  have hf : ∀ c d, ((QuotSum.map (part L X) L X.subtype fun _ => le_rfl).toAddMonoidHom.coprod (QuotSum.map (part L Z) L Z.subtype fun _ => le_rfl).toAddMonoidHom) (c, d) =
    QuotSum.map (part L X) L X.subtype (fun _ => le_rfl) c + QuotSum.map (part L Z) L Z.subtype (fun _ => le_rfl) d := fun c d => rfl
  refine ⟨(injective_iff_map_eq_zero _).mpr ?_, ?_⟩
  · rintro ⟨c, d⟩ hcd
    obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ c
    obtain ⟨z, rfl⟩ := Submodule.mkQ_surjective _ d
    rw [hf, QuotSum.map_mk, QuotSum.map_mk, ← map_add, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at hcd
    have h1 := hL.projectionOnto_mem h hcd
    have h2 := hL.symm.projectionOnto_mem h.symm hcd
    rw [map_add, Submodule.subtype_apply, Submodule.subtype_apply, Submodule.projectionOnto_apply_left, Submodule.projectionOnto_apply_right, add_zero] at h1
    rw [map_add, Submodule.subtype_apply, Submodule.subtype_apply, Submodule.projectionOnto_apply_left, Submodule.projectionOnto_apply_right, zero_add] at h2
    exact Prod.ext ((Submodule.Quotient.mk_eq_zero _).mpr h1) ((Submodule.Quotient.mk_eq_zero _).mpr h2)
  · intro w
    obtain ⟨s, rfl⟩ := Submodule.mkQ_surjective _ w
    refine ⟨((⨆ a, part L X a).mkQ (X.projectionOnto Z h s), (⨆ a, part L Z a).mkQ (Z.projectionOnto X h.symm s)), ?_⟩
    rw [hf, QuotSum.map_mk, QuotSum.map_mk, ← map_add]
    exact congrArg _ (Submodule.projection_add_projection_eq_self h s)

end general

/-! ### The dual of `C(X)` is `W₁(Z)` -/

namespace CoreData

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] {A : Type*} (D : CoreData T S A)
variable {X Z : Submodule (MonoidAlgebra ℤ T) S}

theorem splits_Sa : Splits D.Sa X Z := fun h a x hx => by
  rw [D.mem_Sa] at hx ⊢
  intro g hg
  rw [← map_smul, hx g hg]

variable [Fintype A] [DecidableEq A]

theorem splits_K : Splits D.K X Z := fun h a x hx => by
  obtain ⟨u⟩ := D.exists_trans
  rw [mem_K_iff u] at hx ⊢
  rw [← map_smul, hx, map_zero]

/-- **The dual of `C(X)` is `W₁(Z)`** if `S = X ⊕ Z`, the functional of every element of `X` vanishes on `X` and the functional of every element of `Z` vanishes on `Z`. -/
theorem part_dual [Group.FG T] [Module.Finite (MonoidAlgebra ℤ T) S] {n : ℕ} (hn : 0 < n) (hS : ∀ x : S, n • x = 0) {t : T} (B : Duality D QZ t) (h : IsCompl X Z)
    (hX : ∀ x ∈ X, ∀ y ∈ X, B.β x y = 0) (hZ : ∀ x ∈ Z, ∀ y ∈ Z, B.β x y = 0) : Nonempty (Coker (part D.K X) ≃+ (QuotSum (part D.Sa Z) →+ QZ)) := by
  obtain ⟨_, hfW, _, _⟩ := D.core hn hS B
  obtain ⟨j, hj, hj'⟩ := exists_pow_trivial t D.W
  obtain ⟨e₀, he₀⟩ := D.core_formula hn hS B hj hj'
  let e : Coker D.K ≃+ (QuotSum D.Sa →+ QZ) := e₀
  have he : ∀ (x : A → S) (s : S) (p : ∀ a, D.Sa a), ∑ a, (p a : S) = tr (t ^ j) • s - s →
      e (Coker.mk D.K x) ((⨆ a, D.Sa a).mkQ s) = ∑ a, trace (t ^ j) (B.β (x a)) (p a : S) := he₀
  have hex : ∀ s : S, ∃ p : ∀ a, D.Sa a, ∑ a, (p a : S) = tr (t ^ j) • s - s := by
    intro s
    have h1 : tr (t ^ j) • s - s ∈ LinearMap.range D.sum := by
      rw [range_sum, ← Submodule.Quotient.mk_eq_zero, ← Submodule.mkQ_apply, map_sub, map_smul, hj', sub_self]
    obtain ⟨p, hp⟩ := h1
    exact ⟨p, by rw [← hp, sum_apply]⟩
  -- the character of a class with representatives in `M` vanishes on the classes of elements of `M`, for `M = X` and `M = Z`
  have key : ∀ {M N : Submodule (MonoidAlgebra ℤ T) S} (hMN : IsCompl M N), (∀ x ∈ M, ∀ y ∈ M, B.β x y = 0) →
      ∀ (x : A → S), (∀ a, x a ∈ M) → ∀ s ∈ M, e (Coker.mk D.K x) ((⨆ a, D.Sa a).mkQ s) = 0 := by
    intro M N hMN hM x hx s hs
    obtain ⟨p, hp⟩ := hex s
    have h1 := he x s (fun a => ⟨M.projection N hMN (p a), D.splits_Sa hMN a _ (p a).2⟩) (by
      change ∑ a, M.projection N hMN (p a : S) = _
      rw [← map_sum, hp, map_sub, map_smul, Submodule.projection_apply_of_mem_left hMN hs])
    refine h1.trans (Finset.sum_eq_zero fun a _ => ?_)
    unfold trace
    refine finsum_eq_zero_of_forall_eq_zero fun k => ?_
    exact hM _ (hx a) _ (Submodule.smul_mem _ _ (Submodule.projection_apply_mem hMN _))
  let iC : Coker (part D.K X) →+ Coker D.K := (Coker.map (part D.K X) D.K X.subtype fun _ => le_rfl).toAddMonoidHom
  let iW : QuotSum (part D.Sa Z) →+ QuotSum D.Sa := (QuotSum.map (part D.Sa Z) D.Sa Z.subtype fun _ => le_rfl).toAddMonoidHom
  let F : Coker (part D.K X) →+ (QuotSum (part D.Sa Z) →+ QZ) := (AddMonoidHom.compHom' iW).comp (e.toAddMonoidHom.comp iC)
  have hF : ∀ (x : A → X) (z : Z), F (Coker.mk (part D.K X) x) ((⨆ a, part D.Sa Z a).mkQ z) = e (Coker.mk D.K fun a => (x a : S)) ((⨆ a, D.Sa a).mkQ (z : S)) :=
    fun x z => rfl
  refine ⟨AddEquiv.ofBijective F ⟨(injective_iff_map_eq_zero F).mpr fun c hc => ?_, fun χ => ?_⟩⟩
  · obtain ⟨x, rfl⟩ := Coker.exists_mk _ c
    have h1 : e (Coker.mk D.K fun a => (x a : S)) = 0 := by
      ext w
      obtain ⟨s, rfl⟩ := Submodule.mkQ_surjective _ w
      rw [← Submodule.projection_add_projection_eq_self h s, map_add, map_add, key h hX _ (fun a => (x a).2) _ (Submodule.projection_apply_mem h s), zero_add]
      exact (hF x (Z.projectionOnto X h.symm s)).symm.trans (by rw [hc]; rfl)
    rw [e.map_eq_zero_iff] at h1
    have h2 := (Coker.split h D.splits_K).1 (a₁ := (Coker.mk (part D.K X) x, 0)) (a₂ := 0) (by
      rw [map_zero, AddMonoidHom.coprod_apply, map_zero, add_zero]; exact h1)
    exact congrArg Prod.fst h2
  · -- `χ` as a character of `W₁` that vanishes on `W₁(X)`
    let r : QuotSum D.Sa →+ QuotSum (part D.Sa Z) :=
      (QuotSum.map D.Sa (part D.Sa Z) (Z.projectionOnto X h.symm) fun a x hx => D.splits_Sa h.symm a x hx).toAddMonoidHom
    obtain ⟨x, hx⟩ := Coker.exists_mk _ (e.symm (χ.comp r))
    have hx' : ∀ s : S, e (Coker.mk D.K x) ((⨆ a, D.Sa a).mkQ s) = χ ((⨆ a, part D.Sa Z a).mkQ (Z.projectionOnto X h.symm s)) := fun s => by
      rw [hx, e.apply_symm_apply]; rfl
    refine ⟨Coker.mk _ fun a => X.projectionOnto Z h (x a), ?_⟩
    ext w
    obtain ⟨z, rfl⟩ := Submodule.mkQ_surjective _ w
    rw [hF]
    have h1 : Coker.mk D.K x = Coker.mk D.K (fun a => X.projection Z h (x a)) + Coker.mk D.K (fun a => Z.projection X h.symm (x a)) := by
      rw [← Coker.mk_add]
      exact congrArg _ (funext fun a => (Submodule.projection_add_projection_eq_self h (x a)).symm)
    have h2 := hx' (z : S)
    rw [h1, map_add, AddMonoidHom.add_apply, key h.symm hZ _ (fun a => Submodule.projection_apply_mem h.symm _) _ z.2, add_zero, Submodule.projectionOnto_apply_left] at h2
    exact h2

end CoreData

namespace PTheory

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (M : Submodule (MonoidAlgebra ℤ T) S)

/-- the constraint group of a submodule `M` of `S`: `C(M)` is the cokernel of `M → ∏_a M / (M ∩ K_a)` -/
abbrev CPart := Coker fun a : P.Orientation => (P.K a).comap M.subtype

/-- `W₁(M) = M / Σ_a (M ∩ S_a)` -/
abbrev W₁Part := QuotSum fun a : P.Orientation => (P.planonModule a).comap M.subtype

/-- the natural map `C(M) → C`, induced by the inclusion `M ⊂ S` -/
abbrev CPart.incl : P.CPart M →ₗ[MonoidAlgebra ℤ T] P.C := Coker.map _ P.K M.subtype fun _ => le_rfl

/-- the natural map `W₁(M) → W₁`, induced by the inclusion `M ⊂ S` -/
abbrev W₁Part.incl : P.W₁Part M →ₗ[MonoidAlgebra ℤ T] P.W₁ := QuotSum.map _ (fun a => P.planonModule a) M.subtype fun _ => le_rfl

variable {P} {X Z : Submodule (MonoidAlgebra ℤ T) S}

/-- `C` and `W₁` split if `S = X ⊕ Z`: `C = C(X) ⊕ C(Z)` and `W₁ = W₁(X) ⊕ W₁(Z)`, by the maps that are induced by the inclusions of `X` and `Z`. -/
theorem split_parts (hP : P.PlanonModular) (h : IsCompl X Z) :
    Function.Bijective (fun u : P.CPart X × P.CPart Z => CPart.incl P X u.1 + CPart.incl P Z u.2) ∧
      Function.Bijective (fun u : P.W₁Part X × P.W₁Part Z => W₁Part.incl P X u.1 + W₁Part.incl P Z u.2) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  exact ⟨Coker.split h (P.coreData hP).splits_K, QuotSum.split h (P.coreData hP).splits_Sa⟩

/-- **Theorem 5 for a decomposition of `S`.**  In the situation of Theorem 5 let `S = X ⊕ Z`, and suppose that `Φ(x)` vanishes on `X` for `x ∈ X` and on `Z` for `x ∈ Z`.
Then `C(X) ≅ Hom(W₁(Z), ℚ/ℤ)`. -/
theorem constraint_group_dual_part (hP : P.PlanonModular) (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1)
    (Φ : S ≃+ localDual S t) (hΦ : ∀ (g : T) (x y : S), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) (h : IsCompl X Z)
    (hX : ∀ x ∈ X, ∀ y ∈ X, (Φ x).1 y = 0) (hZ : ∀ x ∈ Z, ∀ y ∈ Z, (Φ x).1 y = 0) : Nonempty (P.CPart X ≃+ (P.W₁Part Z →+ QZ)) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have := P.fg
  exact (P.coreData hP).part_dual P.n_pos P.n_smul (P.duality hP t ht Φ hΦ) h hX hZ

end PTheory

/-! ### CSS codes -/

namespace PauliCode

variable {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀]

/-- A CSS structure on a Pauli code with `L = L^⊥`: every Pauli operator of the unit cell is in a unique way the product of one of `X` type and one of `Z` type, operators of the same type
commute, and every stabilizer is the product of a stabilizer of `X` type and one of `Z` type (i.e. `L = L_X ⊕ L_Z`). -/
structure CSS (c : PauliCode T P₀) where
  PX : AddSubgroup P₀
  PZ : AddSubgroup P₀
  compl : IsCompl PX PZ
  commX : ∀ x ∈ PX, ∀ y ∈ PX, c.ω₀ x y = 0
  commZ : ∀ x ∈ PZ, ∀ y ∈ PZ, c.ω₀ x y = 0
  split : ∀ l ∈ c.L, ∃ x ∈ c.L, ∃ z ∈ c.L, (∀ g, x g ∈ PX) ∧ (∀ g, z g ∈ PZ) ∧ l = x + z

/-- the syndromes that violate no stabilizer with values in the subgroup `A` of `P₀` -/
def unviolated (c : PauliCode T P₀) (A : AddSubgroup P₀) : Submodule (MonoidAlgebra ℤ T) (LocDual T c.L) where
  carrier := {ζ | ∀ l : c.L, (∀ g, (l : Lat T P₀) g ∈ A) → (ζ : Dual c.L) l = 0}
  zero_mem' := fun _ _ => rfl
  add_mem' := fun {ζ ζ'} h h' l hl => by
    change (ζ : Dual c.L) l + (ζ' : Dual c.L) l = 0
    rw [h l hl, h' l hl, add_zero]
  smul_mem' := by
    intro r ζ h
    induction r using MonoidAlgebra.induction_on with
    | of g =>
      intro l hl
      change (tr g • (ζ : Dual c.L)) l = 0
      rw [Dual.tr_smul_apply]
      refine h _ fun k => ?_
      change (tr g⁻¹ • (l : Lat T P₀)) k ∈ A
      rw [Lat.tr_smul_apply]; exact hl _
    | add r s hr hs =>
      intro l hl
      rw [add_smul]
      change ((r • ζ : LocDual T c.L) : Dual c.L) l + ((s • ζ : LocDual T c.L) : Dual c.L) l = 0
      rw [hr l hl, hs l hl, add_zero]
    | smul z r hr =>
      intro l hl
      rw [smul_assoc]
      change z • ((r • ζ : LocDual T c.L) : Dual c.L) l = 0
      rw [hr l hl, smul_zero]

namespace CSS

variable {c : PauliCode T P₀} (h : c.CSS)

/-- `S_X`, the sectors that violate only stabilizers of `X` type: they have a syndrome that violates no stabilizer of `Z` type -/
def SX : Submodule (MonoidAlgebra ℤ T) c.Sectors := Submodule.map (LinearMap.range c.creat).mkQ (c.unviolated h.PZ)

/-- `S_Z`, the sectors that violate only stabilizers of `Z` type -/
def SZ : Submodule (MonoidAlgebra ℤ T) c.Sectors := Submodule.map (LinearMap.range c.creat).mkQ (c.unviolated h.PX)

/-- exchange of `X` and `Z` -/
def swap : c.CSS := ⟨h.PZ, h.PX, h.compl.symm, h.commZ, h.commX, fun l hl => by
  obtain ⟨x, hx, z, hz, h1, h2, h3⟩ := h.split l hl
  exact ⟨z, hz, x, hx, h2, h1, by rw [h3, add_comm]⟩⟩

/-- the `X` part of a Pauli operator of the unit cell -/
def e : P₀ →+ P₀ := ((AddSubgroup.toIntSubmodule h.PX).projection (AddSubgroup.toIntSubmodule h.PZ) (AddSubgroup.toIntSubmodule.isCompl h.compl)).toAddMonoidHom

theorem e_mem (x : P₀) : h.e x ∈ h.PX := Submodule.projection_apply_mem (AddSubgroup.toIntSubmodule.isCompl h.compl) x

theorem sub_e_mem (x : P₀) : x - h.e x ∈ h.PZ := Submodule.sub_projection_mem (AddSubgroup.toIntSubmodule.isCompl h.compl) x

theorem e_of_mem_X {x : P₀} (hx : x ∈ h.PX) : h.e x = x := Submodule.projection_apply_of_mem_left (AddSubgroup.toIntSubmodule.isCompl h.compl) hx

theorem e_of_mem_Z {x : P₀} (hx : x ∈ h.PZ) : h.e x = 0 := Submodule.projection_apply_of_mem_right (AddSubgroup.toIntSubmodule.isCompl h.compl) hx

/-- the `X` part of a finitely supported Pauli operator -/
def E : Lat T P₀ →ₗ[MonoidAlgebra ℤ T] Lat T P₀ := vmap h.e

theorem E_apply (p : Lat T P₀) (g : T) : h.E p g = h.e (p g) := rfl

theorem E_mem {l : Lat T P₀} (hl : l ∈ c.L) : h.E l ∈ c.L := by
  obtain ⟨x, hx, z, hz, h1, h2, rfl⟩ := h.split l hl
  have : h.E (x + z) = x := Lat.ext fun g => by
    rw [E_apply, Lat.add_apply, map_add, h.e_of_mem_X (h1 g), h.e_of_mem_Z (h2 g), add_zero]
  rw [this]; exact hx

/-- only the `Z` part of `q` matters for the commutation with the `X` part of `p` -/
theorem comm_E (p q : Lat T P₀) : comm c.ω₀ (h.E p) q = comm c.ω₀ p q - comm c.ω₀ p (h.E q) := by
  have h1 : ∀ x y : P₀, c.ω₀ (h.e x) y = c.ω₀ x (y - h.e y) := fun x y => by
    have h2 : c.ω₀ (h.e x) (h.e y) = 0 := h.commX _ (h.e_mem x) _ (h.e_mem y)
    have h3 : c.ω₀ (x - h.e x) (y - h.e y) = 0 := h.commZ _ (h.sub_e_mem x) _ (h.sub_e_mem y)
    rw [map_sub c.ω₀ x, AddMonoidHom.sub_apply, sub_eq_zero] at h3
    rw [h3, map_sub, h2, sub_zero]
  have h4 : comm c.ω₀ (h.E p) q = comm c.ω₀ p (q - h.E q) := by
    unfold comm
    exact finsum_congr fun g => h1 (p g) (q g)
  have h5 := comm_add_right c.ω₀ p (q - h.E q) (h.E q)
  rw [sub_add_cancel] at h5
  rw [h4, h5, add_sub_cancel_right]

/-- `X` part on the stabilizers -/
def EL : c.L →ₗ[MonoidAlgebra ℤ T] c.L := h.E.restrict fun _ hl => h.E_mem hl

theorem EL_coe (l : c.L) : (h.EL l : Lat T P₀) = h.E l := rfl

/-- a syndrome, evaluated on the `X` parts of the stabilizers -/
def D : LocDual T c.L →ₗ[MonoidAlgebra ℤ T] LocDual T c.L :=
  linOfTr (AddMonoidHom.mk' (fun ζ => ⟨toDual (AddMonoidHom.comp ((ζ : Dual c.L) : c.L →+ QZ) h.EL.toAddMonoidHom), fun l => by
      refine (ζ.2 (h.EL l)).subset fun g hg => ?_
      change (ζ : Dual c.L) (tr g • h.EL l) ≠ 0
      rw [← map_smul]; exact hg⟩) (fun ζ ζ' => rfl)) (fun g ζ => Subtype.ext (Dual.ext fun l => by
    change (tr g • (ζ : Dual c.L)) (h.EL l) = (tr g • toDual (AddMonoidHom.comp ((ζ : Dual c.L) : c.L →+ QZ) h.EL.toAddMonoidHom)) l
    rw [Dual.tr_smul_apply, Dual.tr_smul_apply]
    exact congrArg (ζ : Dual c.L) (map_smul h.EL _ l).symm))

theorem D_apply (ζ : LocDual T c.L) (l : c.L) : (h.D ζ : Dual c.L) l = (ζ : Dual c.L) (h.EL l) := rfl

theorem D_creat (p : Lat T P₀) : h.D (c.creat p) = c.creat (p - h.E p) := by
  refine Subtype.ext (Dual.ext fun l => ?_)
  rw [D_apply, creat_apply, EL_coe, comm_E, map_sub]
  rfl

theorem D_mem (ζ : LocDual T c.L) : h.D ζ ∈ c.unviolated h.PZ := fun l hl => by
  have h1 : h.EL l = 0 := Subtype.ext (Lat.ext fun g => h.e_of_mem_Z (hl g))
  rw [D_apply, h1, map_zero]

theorem sub_D_mem (ζ : LocDual T c.L) : ζ - h.D ζ ∈ c.unviolated h.PX := fun l hl => by
  have h1 : h.EL l = l := Subtype.ext (Lat.ext fun g => h.e_of_mem_X (hl g))
  change (ζ : Dual c.L) l - (h.D ζ : Dual c.L) l = 0
  rw [D_apply, h1, sub_self]

theorem D_of_mem {ζ : LocDual T c.L} (hζ : ζ ∈ c.unviolated h.PZ) : h.D ζ = ζ := by
  refine Subtype.ext (Dual.ext fun l => ?_)
  have h1 : (ζ : Dual c.L) (l - h.EL l) = 0 := hζ _ fun g => h.sub_e_mem _
  rw [D_apply, eq_comm, ← sub_eq_zero, ← map_sub]
  exact h1

theorem D_eq_zero {ζ : LocDual T c.L} (hζ : ζ ∈ c.unviolated h.PX) : h.D ζ = 0 := by
  refine Subtype.ext (Dual.ext fun l => ?_)
  rw [D_apply]
  exact hζ _ fun g => h.e_mem _

/-- `S = S_X ⊕ S_Z` -/
theorem isCompl : IsCompl h.SX h.SZ := by
  constructor
  · rw [Submodule.disjoint_def]
    rintro _ ⟨ζ, hζ, rfl⟩ ⟨ζ', hζ', h1⟩
    have h2 : ζ - ζ' ∈ LinearMap.range c.creat := by
      rw [← Submodule.Quotient.mk_eq_zero, ← Submodule.mkQ_apply, map_sub, h1, sub_self]
    obtain ⟨p, hp⟩ := h2
    have h3 : ζ = c.creat (p - h.E p) := by
      rw [← D_creat, hp, map_sub, h.D_of_mem hζ, h.D_eq_zero hζ', sub_zero]
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero, h3]
    exact ⟨_, rfl⟩
  · rw [codisjoint_iff, eq_top_iff]
    intro x _
    obtain ⟨ζ, rfl⟩ := Submodule.mkQ_surjective _ x
    refine Submodule.mem_sup.mpr ⟨_, ⟨h.D ζ, h.D_mem ζ, rfl⟩, _, ⟨ζ - h.D ζ, h.sub_D_mem ζ, rfl⟩, ?_⟩
    rw [← map_add, add_sub_cancel]

end CSS

/-- the isomorphism `Φ : S ≅ S^⋆` of a CSS code maps `S_X` to functionals that vanish on `S_X`, and `S_Z` to functionals that vanish on `S_Z` -/
theorem css_selfDual [Finite P₀] (c : PauliCode T P₀) (h : c.CSS) (P : PTheory T c.Sectors) (hP : P.PlanonModular) :
    ∃ t : T, (∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1) ∧
      ∃ Φ : c.Sectors ≃+ localDual c.Sectors t, (∀ (g : T) (x y : c.Sectors), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) ∧
        (∀ x ∈ h.SX, ∀ y ∈ h.SX, (Φ x).1 y = 0) ∧ (∀ x ∈ h.SZ, ∀ y ∈ h.SZ, (Φ x).1 y = 0) := by
  obtain ⟨t, ht, Φ, hΦ, hnat⟩ := c.exists_selfDual P hP
  have key : ∀ h : c.CSS, ∀ x ∈ h.SX, ∀ y ∈ h.SX, (Φ x).1 y = 0 := by
    rintro h _ ⟨ζ, hζ, rfl⟩ _ ⟨ζ', hζ', rfl⟩
    have h1 := hnat h.E (LinearMap.id - h.D) (fun p => by
      change c.creat (h.E p) = c.creat p - h.D (c.creat p)
      rw [h.D_creat, ← map_sub, sub_sub_cancel]) ζ (fun l l' hl => by
      have h2 : l' = h.EL l := Subtype.ext hl
      rw [h2, ← h.D_apply, h.D_of_mem hζ]) ζ'
    have h2 : ((LinearMap.id : LocDual T c.L →ₗ[MonoidAlgebra ℤ T] LocDual T c.L) - h.D) ζ' = 0 := by
      change ζ' - h.D ζ' = 0
      rw [h.D_of_mem hζ', sub_self]
    rw [h2, map_zero, map_zero] at h1
    exact h1.symm
  exact ⟨t, ht, Φ, hΦ, key h, key h.swap⟩

/-- **Corollary A2 of `solution.md`.**  Let `c` be a translation-invariant CSS code with `L = L^⊥` whose point-like sectors form a planon-modular p-theory `P`.  Then
`C_X ≅ Hom(W₁^Z, ℚ/ℤ)` and `C_Z ≅ Hom(W₁^X, ℚ/ℤ)`. -/
theorem css_constraint_group_dual [Finite P₀] (c : PauliCode T P₀) (h : c.CSS) (P : PTheory T c.Sectors) (hP : P.PlanonModular) :
    Nonempty (P.CPart h.SX ≃+ (P.W₁Part h.SZ →+ QZ)) ∧ Nonempty (P.CPart h.SZ ≃+ (P.W₁Part h.SX →+ QZ)) := by
  obtain ⟨t, ht, Φ, hΦ, h1, h2⟩ := c.css_selfDual h P hP
  exact ⟨P.constraint_group_dual_part hP t ht Φ hΦ h.isCompl h1 h2, P.constraint_group_dual_part hP t ht Φ hΦ h.isCompl.symm h2 h1⟩

end PauliCode

end PC4933
