import PC4933.Inverse

/-!
# Local functionals: extension, and the two truncations
-/

open Module

noncomputable section

namespace PC4933

variable {T : Type*} [CommGroup T] {V V' : Type*} [AddCommGroup V] [AddCommGroup V']
variable {N Z : Type*} [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N] [AddCommGroup Z] [Module (MonoidAlgebra ℤ T) Z]

/-- `φ (t ^ k y) = 0` for all large `k` -/
def Ev (t : T) (φ : N →+ QZ) : Prop := ∀ y, ∃ K : ℕ, ∀ k : ℕ, K ≤ k → φ (tr (t ^ k) • y) = 0

theorem isLocal_iff_Ev (t : T) (φ : N →+ QZ) : IsLocal t φ ↔ Ev t φ ∧ Ev t⁻¹ φ := by
  constructor
  · intro h
    refine ⟨fun y => ?_, fun y => ?_⟩
    · obtain ⟨B, hB⟩ := (h y).bddAbove
      refine ⟨(B + 1).toNat, fun k hk => ?_⟩
      by_contra hne
      have h1 : (k : ℤ) ≤ B := hB (show φ (tr (t ^ (k : ℤ)) • y) ≠ 0 by rwa [zpow_natCast])
      omega
    · obtain ⟨B, hB⟩ := (h y).bddBelow
      refine ⟨(-B + 1).toNat, fun k hk => ?_⟩
      by_contra hne
      have h1 : B ≤ -(k : ℤ) := hB (show φ (tr (t ^ (-(k : ℤ))) • y) ≠ 0 by rwa [zpow_neg, zpow_natCast, ← inv_pow])
      omega
  · rintro ⟨h1, h2⟩ y
    obtain ⟨K₁, hK₁⟩ := h1 y
    obtain ⟨K₂, hK₂⟩ := h2 y
    refine (Set.finite_Icc (-(K₂ : ℤ)) K₁).subset fun k hk => ?_
    by_contra hout
    rw [Set.mem_Icc, not_and_or, not_le, not_le] at hout
    apply hk
    rcases hout with h | h
    · obtain ⟨m, hm⟩ := Int.eq_ofNat_of_zero_le (show 0 ≤ -k by omega)
      rw [show k = -(m : ℤ) by omega, zpow_neg, zpow_natCast, ← inv_pow]
      exact hK₂ m (by omega)
    · obtain ⟨m, hm⟩ := Int.eq_ofNat_of_zero_le (show 0 ≤ k by omega)
      rw [hm, zpow_natCast]
      exact hK₁ m (by omega)

theorem Ev.extend {t : T} (i : N →ₗ[MonoidAlgebra ℤ T] Z) (hi : Function.Injective i) {φ : N →+ QZ} (h : Ev t φ) :
    ∃ ψ : Z →+ QZ, (∀ y, ψ (i y) = φ y) ∧ Ev t ψ := by
  have hit : ∀ {M : Type _} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M] (y : M) (k : ℕ),
      (DistribSMul.toAddMonoidHom M (tr t : MonoidAlgebra ℤ T))^[k] y = tr (t ^ k) • y := by
    intro M _ _ y k
    induction k with
    | zero => rw [pow_zero, tr_one_smul]; rfl
    | succ k ih => rw [Function.iterate_succ_apply', ih, pow_succ', tr_mul_smul]; rfl
  have hit' : ∀ (y : Z) (k : ℕ), (DistribSMul.toAddMonoidHom Z (tr t : MonoidAlgebra ℤ T))^[k] y = tr (t ^ k) • y := by
    intro y k
    induction k with
    | zero => rw [pow_zero, tr_one_smul]; rfl
    | succ k ih => rw [Function.iterate_succ_apply', ih, pow_succ', tr_mul_smul]; rfl
  obtain ⟨ψ, h1, h2⟩ := exists_onesided_extension (DistribSMul.toAddMonoidHom N (tr t : MonoidAlgebra ℤ T))
    (DistribSMul.toAddMonoidHom Z (tr t : MonoidAlgebra ℤ T)) i.toAddMonoidHom hi (fun y => map_smul i _ _) φ
    (fun y => by
      obtain ⟨K, hK⟩ := h y
      exact ⟨K, fun k hk => by rw [hit]; exact hK k hk⟩)
  refine ⟨ψ, h1, fun x => ?_⟩
  obtain ⟨K, hK⟩ := h2 x
  exact ⟨K, fun k hk => by rw [← hit']; exact hK k hk⟩

theorem Ev.sub {t : T} {φ ψ : N →+ QZ} (h : Ev t φ) (h' : Ev t ψ) : Ev t (φ - ψ) := fun y => by
  obtain ⟨K, hK⟩ := h y
  obtain ⟨K', hK'⟩ := h' y
  exact ⟨max K K', fun k hk => by
    rw [AddMonoidHom.sub_apply, hK k ((le_max_left _ _).trans hk), hK' k ((le_max_right _ _).trans hk), sub_zero]⟩

theorem Ev.add {t : T} {φ ψ : N →+ QZ} (h : Ev t φ) (h' : Ev t ψ) : Ev t (φ + ψ) := fun y => by
  obtain ⟨K, hK⟩ := h y
  obtain ⟨K', hK'⟩ := h' y
  exact ⟨max K K', fun k hk => by
    rw [AddMonoidHom.add_apply, hK k ((le_max_left _ _).trans hk), hK' k ((le_max_right _ _).trans hk), add_zero]⟩

theorem Ev_cut {t : T} {χ : Additive T →+ ℤ} (ht : dg χ t < 0) (c : ℤ) (κ : CharacterModule (Lat T V)) : Ev t (Lat.cut χ c κ : Lat T V →+ QZ) := by
  intro x
  obtain ⟨m, hm⟩ := x.exists_bound χ
  refine ⟨(m - c + 1).toNat, fun k hk => ?_⟩
  change Lat.cut χ c κ _ = 0
  rw [Lat.cut_apply, Lat.res_eq_zero hm, map_zero]
  rw [dg_pow]
  have : (k : ℤ) * dg χ t ≤ (k : ℤ) * (-1) := mul_le_mul_of_nonneg_left (by omega) (Int.natCast_nonneg k)
  omega

/-- **Extension of local functionals**: `Z` is the kernel of a map `∂ : N → Lat T V`.  A functional on `Z` that is local along `t`
extends to a functional on `N` that is local along `t`. -/
theorem exists_local_extension {t : T} {χ : Additive T →+ ℤ} (ht : 0 < dg χ t) (i : Z →ₗ[MonoidAlgebra ℤ T] N) (hi : Function.Injective i)
    (d : N →ₗ[MonoidAlgebra ℤ T] Lat T V) (hex : ∀ x, d x = 0 → ∃ z, i z = x) (hdi : ∀ z, d (i z) = 0) {φ : Z →+ QZ} (hφ : IsLocal t φ) :
    ∃ ψ : N →+ QZ, IsLocal t ψ ∧ ∀ z, ψ (i z) = φ z := by
  obtain ⟨h1, h2⟩ := (isLocal_iff_Ev t φ).mp hφ
  obtain ⟨φ₁, hφ₁, hE₁⟩ := h1.extend i hi
  obtain ⟨φ₂, hφ₂, hE₂⟩ := h2.extend i hi
  -- the difference of the two extensions comes from `Lat T V`; cut it into two halves
  obtain ⟨κ, hκ⟩ := exists_lift d.toAddMonoidHom (φ₁ - φ₂) (fun x hx => by
    obtain ⟨z, rfl⟩ := hex x hx
    rw [AddMonoidHom.sub_apply, hφ₁, hφ₂, sub_self])
  let κ' : CharacterModule (Lat T V) := κ
  let c₁ : N →+ QZ := AddMonoidHom.comp (Lat.cut (-χ) 1 κ' : Lat T V →+ QZ) d.toAddMonoidHom
  let c₂ : N →+ QZ := AddMonoidHom.comp (Lat.cut χ 0 κ' : Lat T V →+ QZ) d.toAddMonoidHom
  have hc₁ : Ev t c₁ := by
    intro y
    obtain ⟨K, hK⟩ := Ev_cut (t := t) (χ := -χ) (by rw [dg_neg]; omega) 1 κ' (d y)
    exact ⟨K, fun k hk => by rw [← hK k hk, ← map_smul]; rfl⟩
  have hc₂ : Ev t⁻¹ c₂ := by
    intro y
    obtain ⟨K, hK⟩ := Ev_cut (t := t⁻¹) (χ := χ) (by rw [dg_inv]; omega) 0 κ' (d y)
    exact ⟨K, fun k hk => by rw [← hK k hk, ← map_smul]; rfl⟩
  have hsum : ∀ x, φ₁ x - φ₂ x = c₂ x + c₁ x := by
    intro x
    have h3 := Lat.cut_add_cut χ κ' (d x)
    have h4 : κ (d x) = φ₁ x - φ₂ x := hκ x
    exact h4.symm.trans h3.symm
  -- `φ₁ - c₁ = φ₂ + c₂` is local
  refine ⟨φ₁ - c₁, (isLocal_iff_Ev t _).mpr ⟨hE₁.sub hc₁, ?_⟩, fun z => ?_⟩
  · have h5 : φ₁ - c₁ = φ₂ + c₂ := by
      ext x
      rw [AddMonoidHom.sub_apply, AddMonoidHom.add_apply, sub_eq_iff_eq_add, add_assoc, ← hsum]; abel
    rw [h5]; exact hE₂.add hc₂
  · rw [AddMonoidHom.sub_apply, hφ₁]
    have : c₁ (i z) = 0 := by
      change Lat.cut (-χ) 1 κ' (d (i z)) = 0
      rw [hdi, map_zero]
    rw [this, sub_zero]

/-- coordinates of the translation group adapted to a direction `t`: `t` and two homomorphisms `χu`, `χv` to `ℤ` with
`ker χu ∩ ker χv = ⟨t⟩` -/
structure Frame (T : Type*) [CommGroup T] where
  t : T
  (χt χu χv : Additive T →+ ℤ)
  ht : 0 < dg χt t
  hu : dg χu t = 0
  hv : dg χv t = 0
  ker : ∀ h, dg χu h = 0 → dg χv h = 0 → h ∈ Subgroup.zpowers t

namespace Frame

variable (fr : Frame T)

/-- the subgroup `ker χv` -/
def Kv : Subgroup T where
  carrier := {h | dg fr.χv h = 0}
  one_mem' := dg_one _
  mul_mem' := fun {a b} ha hb => by
    change dg fr.χv (a * b) = 0
    rw [dg_mul, show dg fr.χv a = 0 from ha, show dg fr.χv b = 0 from hb, add_zero]
  inv_mem' := fun {a} ha => by
    change dg fr.χv a⁻¹ = 0
    rw [dg_inv, show dg fr.χv a = 0 from ha, neg_zero]

theorem mem_Kv {h : T} : h ∈ fr.Kv ↔ dg fr.χv h = 0 := Iff.rfl

/-- a functional that is one-sided along `ker χv` in both directions of `χu` is local along `t` -/
theorem isLocal_of_OS {φ : CharacterModule N} (h : φ ∈ OS N fr.Kv fr.χu) : IsLocal fr.t (φ : N →+ QZ) := by
  intro y
  refine Set.Finite.of_finite_image (f := fun k : ℤ => fr.t ^ k) ((h y 0).subset ?_) ?_
  · rintro _ ⟨k, hk, rfl⟩
    refine ⟨?_, ?_, hk⟩
    · rw [mem_Kv, dg_zpow, fr.hv, mul_zero]
    · rw [dg_zpow, fr.hu, mul_zero]
  · intro a _ b _ hab
    have h1 := congrArg (dg fr.χt) hab
    simp only [dg_zpow] at h1
    exact mul_right_cancel₀ fr.ht.ne' h1

/-- **First truncation.**  `Z` is the kernel of a map between two lattice modules.  Every functional `φ` on `Z` that is local along `t` is the
difference of two functionals that are one-sided along `ker χv`, in opposite directions of `χu`. -/
theorem first_truncation (i : Z →ₗ[MonoidAlgebra ℤ T] Lat T V) (hi : Function.Injective i) (d : Lat T V →ₗ[MonoidAlgebra ℤ T] Lat T V')
    (hex : ∀ x, d x = 0 → ∃ z, i z = x) (hdi : ∀ z, d (i z) = 0) {φ : CharacterModule Z} (hφ : IsLocal fr.t (φ : Z →+ QZ)) :
    ∃ C ∈ OS Z fr.Kv fr.χu, ∃ C' ∈ OS Z fr.Kv (-fr.χu), C - C' = φ := by
  obtain ⟨ψ, h1, h2⟩ := exists_local_extension fr.ht i hi d hex hdi hφ
  let ψ' : CharacterModule (Lat T V) := ψ
  -- `ψ` is local along `ker χv ∩ ker χu = ⟨t⟩`
  have hloc : ∀ x, {h : T | h ∈ fr.Kv ∧ dg fr.χu h = 0 ∧ ψ' (tr h • x) ≠ 0}.Finite := by
    intro x
    refine ((h1 x).image (fun k : ℤ => fr.t ^ k)).subset fun h hh => ?_
    obtain ⟨k, rfl⟩ := Subgroup.mem_zpowers_iff.mp (fr.ker h hh.2.1 hh.1)
    exact ⟨k, hh.2.2, rfl⟩
  have hloc' : ∀ x, {h : T | h ∈ fr.Kv ∧ dg (-fr.χu) h = 0 ∧ ψ' (tr h • x) ≠ 0}.Finite := by
    intro x
    refine (hloc x).subset fun h hh => ⟨hh.1, ?_, hh.2.2⟩
    have := hh.2.1
    rw [dg_neg] at this; omega
  refine ⟨CharacterModule.dual i (Lat.cut fr.χu 0 ψ'), OS_comp i (Lat.cut_mem_OS hloc 0),
    -CharacterModule.dual i (Lat.cut (-fr.χu) 1 ψ'), Submodule.neg_mem _ (OS_comp i (Lat.cut_mem_OS hloc' 1)), ?_⟩
  rw [sub_neg_eq_add]
  refine cext fun z => ?_
  exact (Lat.cut_add_cut fr.χu ψ' (i z)).trans (h2 z)

/-- **Second truncation.**  A functional on `Lat T V` that is local along `ker χv` is the difference of two functionals that are one-sided in
opposite directions of `χv`. -/
theorem second_truncation {ψ : CharacterModule (Lat T V)} (h : ∀ x, {h : T | h ∈ fr.Kv ∧ ψ (tr h • x) ≠ 0}.Finite) :
    ∃ X ∈ OS (Lat T V) ⊤ fr.χv, ∃ X' ∈ OS (Lat T V) ⊤ (-fr.χv), X - X' = ψ := by
  have hloc : ∀ x, {h : T | h ∈ (⊤ : Subgroup T) ∧ dg fr.χv h = 0 ∧ ψ (tr h • x) ≠ 0}.Finite := fun x =>
    (h x).subset fun g hg => ⟨hg.2.1, hg.2.2⟩
  have hloc' : ∀ x, {h : T | h ∈ (⊤ : Subgroup T) ∧ dg (-fr.χv) h = 0 ∧ ψ (tr h • x) ≠ 0}.Finite := fun x =>
    (h x).subset fun g hg => ⟨by have := hg.2.1; rw [dg_neg] at this; rw [mem_Kv]; omega, hg.2.2⟩
  refine ⟨Lat.cut fr.χv 0 ψ, Lat.cut_mem_OS hloc 0, -Lat.cut (-fr.χv) 1 ψ, Submodule.neg_mem _ (Lat.cut_mem_OS hloc' 1), ?_⟩
  rw [sub_neg_eq_add]
  exact cext fun x => Lat.cut_add_cut fr.χv ψ x

end Frame

end PC4933
