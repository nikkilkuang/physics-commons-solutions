import PC4933.Truncate
import PC4933.Theorem5
import Mathlib.GroupTheory.Index

/-!
# Restriction to a subgroup of finite index (coarsening)

The translations may be restricted to a subgroup `U ⊂ T` of finite index: `S_a`, `K_a`, and with them `C` and `W₁`, do not change
(`solution.md`, Section 1).
-/

open Module

noncomputable section

namespace PC4933

/-- `U` is a subgroup of `T` of finite index (every element of `T` has a positive power in it), embedded by `ι`, and it acts on `S` by the
restriction of the action of `T`. -/
structure Coarsening (T U S : Type*) [CommGroup T] [CommGroup U] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] [Module (MonoidAlgebra ℤ U) S] where
  ι : U →* T
  inj : Function.Injective ι
  pow_mem : ∀ g : T, ∃ m : ℕ, 0 < m ∧ ∃ u : U, ι u = g ^ m
  compat : ∀ (u : U) (x : S), tr u • x = tr (ι u) • x

variable {T U S : Type*} [CommGroup T] [CommGroup U] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] [Module (MonoidAlgebra ℤ U) S]

namespace Coarsening

/-- the trivial case `U = T` -/
def refl (T S : Type*) [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] : Coarsening T T S where
  ι := MonoidHom.id T
  inj := Function.injective_id
  pow_mem g := ⟨1, one_pos, g, (pow_one g).symm⟩
  compat _ _ := rfl

variable (κ : Coarsening T U S)

/-- a submodule over the group ring of `T` as a submodule over the group ring of `U` -/
def res (N : Submodule (MonoidAlgebra ℤ T) S) : Submodule (MonoidAlgebra ℤ U) S where
  carrier := N
  zero_mem' := N.zero_mem
  add_mem' := N.add_mem
  smul_mem' := by
    intro r x hx
    induction r using MonoidAlgebra.induction_on with
    | of g =>
      change tr g • x ∈ N
      rw [κ.compat]; exact N.smul_mem _ hx
    | add r s hr hs => rw [add_smul]; exact N.add_mem hr hs
    | smul z r hr => rw [smul_assoc]; exact N.toAddSubgroup.zsmul_mem hr z

theorem mem_res {N : Submodule (MonoidAlgebra ℤ T) S} {x : S} : x ∈ κ.res N ↔ x ∈ N := Iff.rfl

/-- a frame for `T` restricts to a frame for `U` -/
theorem exists_frame (fr : Frame T) : ∃ fr' : Frame U, (∃ m : ℕ, 0 < m ∧ κ.ι fr'.t = fr.t ^ m) ∧
    (∀ u, dg fr'.χu u = dg fr.χu (κ.ι u)) ∧ ∀ u, dg fr'.χv u = dg fr.χv (κ.ι u) := by
  classical
  have hex := κ.pow_mem fr.t
  obtain ⟨hm, u₀, hu₀⟩ := Nat.find_spec hex
  have hmin : ∀ r : ℕ, r < Nat.find hex → (∃ u : U, κ.ι u = fr.t ^ r) → r = 0 := fun r hr h => by
    by_contra h0
    exact Nat.find_min hex hr ⟨Nat.pos_of_ne_zero h0, h⟩
  set m := Nat.find hex with hmdef
  let pb : (Additive T →+ ℤ) → (Additive U →+ ℤ) := fun χ => χ.comp κ.ι.toAdditive
  have hpb : ∀ χ u, dg (pb χ) u = dg χ (κ.ι u) := fun χ u => rfl
  have hm' : (0 : ℤ) < m := by exact_mod_cast hm
  refine ⟨⟨u₀, pb fr.χt, pb fr.χu, pb fr.χv, ?_, ?_, ?_, ?_⟩, ⟨m, hm, hu₀⟩, hpb _, hpb _⟩
  · rw [hpb, hu₀, dg_pow]; exact mul_pos hm' fr.ht
  · rw [hpb, hu₀, dg_pow, fr.hu, mul_zero]
  · rw [hpb, hu₀, dg_pow, fr.hv, mul_zero]
  · intro u h1 h2
    obtain ⟨k, hk⟩ := Subgroup.mem_zpowers_iff.mp (fr.ker (κ.ι u) h1 h2)
    -- divide `k` by `m`
    obtain ⟨r, hr⟩ := Int.eq_ofNat_of_zero_le (Int.emod_nonneg k hm'.ne')
    have hlt : r < m := by
      have := Int.emod_lt_of_pos k hm'
      rw [hr] at this; exact_mod_cast this
    have hdiv : k = m * (k / m) + r := by rw [← hr]; exact (Int.mul_ediv_add_emod k m).symm
    have h3 : κ.ι (u * (u₀ ^ (k / m))⁻¹) = fr.t ^ r := by
      rw [map_mul, map_inv, map_zpow, hu₀, ← hk, ← zpow_natCast fr.t m, ← zpow_mul, ← zpow_neg, ← zpow_add, ← zpow_natCast fr.t r]
      congr 1
      omega
    have h4 := hmin r hlt ⟨_, h3⟩
    rw [h4, pow_zero] at h3
    have h5 : u * (u₀ ^ (k / m))⁻¹ = 1 := κ.inj (h3.trans (map_one κ.ι).symm)
    exact Subgroup.mem_zpowers_iff.mpr ⟨k / m, (mul_inv_eq_one.mp h5).symm⟩

include κ in
theorem fg_U [Group.FG T] : Group.FG U := by
  have : Module.Finite ℤ (Additive T) := Module.Finite.iff_addGroup_fg.mpr inferInstance
  let f : Additive U →ₗ[ℤ] Additive T := κ.ι.toAdditive.toIntLinearMap
  have h : Module.Finite ℤ (Additive U) := Module.Finite.of_injective f κ.inj
  have h1 : AddGroup.FG (Additive U) := Module.Finite.iff_addGroup_fg.mp h
  exact GroupFG.iff_add_fg.mpr h1

theorem isLocal_iff {G : Type*} [AddCommGroup G] {φ : S →+ G} {u : U} : IsLocal u φ ↔ IsLocal (κ.ι u) φ := by
  refine forall_congr' fun y => ?_
  have h : ∀ k : ℤ, tr (u ^ k) • y = tr ((κ.ι u) ^ k) • y := fun k => by rw [κ.compat, map_zpow]
  simp only [h]

end Coarsening

/-- quotients of the same group by the same subgroup -/
def quotCongr {R R' M M' : Type*} [Ring R] [Ring R'] [AddCommGroup M] [Module R M] [AddCommGroup M'] [Module R' M'] (N : Submodule R M)
    (N' : Submodule R' M') (e : M' ≃+ M) (h : ∀ x, x ∈ N' ↔ e x ∈ N) : (M' ⧸ N') ≃+ (M ⧸ N) :=
  QuotientAddGroup.congr N'.toAddSubgroup N.toAddSubgroup e (by
    ext y
    constructor
    · rintro ⟨x, hx, rfl⟩
      exact (h x).mp hx
    · intro hy
      exact ⟨e.symm y, (h _).mpr (by rw [e.apply_symm_apply]; exact hy), e.apply_symm_apply y⟩)

theorem quotCongr_mk {R R' M M' : Type*} [Ring R] [Ring R'] [AddCommGroup M] [Module R M] [AddCommGroup M'] [Module R' M'] (N : Submodule R M)
    (N' : Submodule R' M') (e : M' ≃+ M) (h : ∀ x, x ∈ N' ↔ e x ∈ N) (x : M') : quotCongr N N' e h (N'.mkQ x) = N.mkQ (e x) := rfl

namespace CoreData

variable {A : Type*} (D : CoreData T S A) (κ : Coarsening T U S)

/-- the same data for the subgroup `U` -/
def restrict : CoreData U S A where
  Sa a := κ.res (D.Sa a)
  K a := κ.res (D.K a)
  Ta a := (D.Ta a).comap κ.ι
  tv a u := D.tv a (κ.ι u)
  mem_Sa a x := by
    constructor
    · intro hx u hu
      rw [κ.compat]; exact (D.mem_Sa a x).mp hx _ hu
    · intro hx
      refine (D.mem_Sa_iff a x).mpr fun b hb => ?_
      obtain ⟨g, hg, htv⟩ := D.exists_tv b a hb
      obtain ⟨m, hm, u, hu⟩ := κ.pow_mem g
      have h1 := hx u (Subgroup.mem_comap.mpr (by rw [hu]; exact (D.Ta a).pow_mem hg m))
      rw [κ.compat, hu] at h1
      exact D.mem_K_of_tv b _ (D.tv_pow b g htv m hm) x (by rw [h1, sub_self]; exact Submodule.zero_mem _)
  sub_mem_K a u hu x := by
    rw [κ.compat]; exact D.sub_mem_K a _ hu x
  mem_K_of_tv a u hu x h := by
    rw [κ.compat] at h; exact D.mem_K_of_tv a _ hu x h
  exists_tv a b hab := by
    obtain ⟨g, hg, htv⟩ := D.exists_tv a b hab
    obtain ⟨m, hm, u, hu⟩ := κ.pow_mem g
    exact ⟨u, Subgroup.mem_comap.mpr (by rw [hu]; exact (D.Ta b).pow_mem hg m), by rw [hu]; exact D.tv_pow a g htv m hm⟩
  tv_inv a u h := by rw [map_inv]; exact D.tv_inv a _ h
  tv_pow a u h m hm := by rw [map_pow]; exact D.tv_pow a _ h m hm
  exists_pow a u h v := by
    obtain ⟨m, hm, k, g, hg, e⟩ := D.exists_pow a _ h (κ.ι v)
    refine ⟨m, hm, k, v ^ m * (u ^ k)⁻¹, Subgroup.mem_comap.mpr ?_, by rw [inv_mul_cancel_right]⟩
    rw [map_mul, map_inv, map_pow, map_zpow, e, mul_inv_cancel_right]; exact hg
  pow_notMem a u h m hm h1 := D.pow_notMem a _ h m hm (by rw [← map_pow]; exact h1)
  modular x h := D.modular x h

theorem mem_iSup_restrict (x : S) : x ∈ ⨆ a, (D.restrict κ).Sa a ↔ x ∈ ⨆ a, D.Sa a := by
  constructor
  · intro h
    induction h using Submodule.iSup_induction' with
    | mem a x hx => exact Submodule.mem_iSup_of_mem a hx
    | zero => exact Submodule.zero_mem _
    | add x y _ _ hx hy => exact Submodule.add_mem _ hx hy
  · intro h
    induction h using Submodule.iSup_induction' with
    | mem a x hx => exact Submodule.mem_iSup_of_mem (p := (D.restrict κ).Sa) a hx
    | zero => exact Submodule.zero_mem _
    | add x y _ _ hx hy => exact Submodule.add_mem _ hx hy

variable [Fintype A] [DecidableEq A]

/-- `W₁` does not change -/
def restrictW : (D.restrict κ).W ≃+ D.W := quotCongr _ _ (AddEquiv.refl S) (D.mem_iSup_restrict κ)

/-- `Q` does not change -/
def restrictQ : (D.restrict κ).Q ≃+ D.Q := AddEquiv.piCongrRight fun a => quotCongr (D.K a) ((D.restrict κ).K a) (AddEquiv.refl S) fun _ => Iff.rfl

omit [Fintype A] [DecidableEq A] in
theorem restrictQ_pi (x : S) : D.restrictQ κ ((D.restrict κ).pi x) = D.pi x := rfl

/-- `C` does not change -/
def restrictC : (D.restrict κ).C ≃+ D.C := quotCongr _ _ (D.restrictQ κ) (fun q => by
  constructor
  · rintro ⟨x, rfl⟩
    exact ⟨x, (D.restrictQ_pi κ x).symm⟩
  · rintro ⟨x, hx⟩
    exact ⟨x, (D.restrictQ κ).injective ((D.restrictQ_pi κ x).trans hx)⟩)

/-- Theorem 5 with an isomorphism `S ≅ S^⋆` that commutes only with the translations in `U` -/
theorem core_of_restrict [Group.FG U] [Module.Finite (MonoidAlgebra ℤ U) S] {n : ℕ} (hn : 0 < n) (hS : ∀ x : S, n • x = 0) {t : U}
    (B : Duality (D.restrict κ) QZ t) : Finite D.C ∧ Finite D.W ∧ Nonempty (D.C ≃+ (D.W →+ QZ)) ∧ Nonempty (D.C ≃+ D.W) := by
  obtain ⟨h1, h2, ⟨e3⟩, ⟨e4⟩⟩ := (D.restrict κ).core hn hS B
  refine ⟨Finite.of_equiv _ (D.restrictC κ).toEquiv, Finite.of_equiv _ (D.restrictW κ).toEquiv, ⟨?_⟩, ⟨?_⟩⟩
  · exact (D.restrictC κ).symm.trans (e3.trans (D.restrictW κ).addMonoidHomCongrLeft)
  · exact (D.restrictC κ).symm.trans (e4.trans (D.restrictW κ))

end CoreData

end PC4933
