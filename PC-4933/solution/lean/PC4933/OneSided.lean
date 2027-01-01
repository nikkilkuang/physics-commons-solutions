import PC4933.Local
import PC4933.Codes

/-!
# One-sided functionals and division by `w - 1`

`N` is a `ℤT`-module, `CharacterModule N` its group of functionals `N → ℚ/ℤ` with `(r φ)(y) = φ(r y)`.
-/

open Module

noncomputable section

namespace PC4933

variable {T : Type*} [CommGroup T]

/-- the value of a homomorphism `χ : T → ℤ` -/
def dg (χ : Additive T →+ ℤ) (h : T) : ℤ := χ (Additive.ofMul h)

theorem dg_mul (χ : Additive T →+ ℤ) (g h : T) : dg χ (g * h) = dg χ g + dg χ h := map_add χ _ _
theorem dg_inv (χ : Additive T →+ ℤ) (g : T) : dg χ g⁻¹ = - dg χ g := map_neg χ _
theorem dg_one (χ : Additive T →+ ℤ) : dg χ (1 : T) = 0 := map_zero χ
theorem dg_neg (χ : Additive T →+ ℤ) (g : T) : dg (-χ) g = - dg χ g := rfl
theorem dg_pow (χ : Additive T →+ ℤ) (g : T) (k : ℕ) : dg χ (g ^ k) = k * dg χ g := by
  induction k with
  | zero => rw [pow_zero, dg_one]; simp
  | succ k ih => rw [pow_succ, dg_mul, ih]; push_cast; ring
theorem dg_zpow (χ : Additive T →+ ℤ) (g : T) (k : ℤ) : dg χ (g ^ k) = k * dg χ g := by
  cases k with
  | ofNat k => rw [Int.ofNat_eq_natCast, zpow_natCast, dg_pow]
  | negSucc k => rw [zpow_negSucc, dg_inv, dg_pow, Int.negSucc_eq]; push_cast; ring

variable {N P Z : Type*} [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N]
  [AddCommGroup P] [Module (MonoidAlgebra ℤ T) P] [AddCommGroup Z] [Module (MonoidAlgebra ℤ T) Z]

theorem cext {φ ψ : CharacterModule N} (h : ∀ y, φ y = ψ y) : φ = ψ := DFunLike.ext _ _ h

theorem sub_one_smul'' (g : T) (x : N) : (tr g - 1 : MonoidAlgebra ℤ T) • x = tr g • x - x := by rw [sub_smul, one_smul]

variable (N) in
/-- `OS K χ N`: the functionals `φ` on `N` such that for all `y ∈ N` and all `j`, `φ (h y) ≠ 0` holds only for finitely many
`h ∈ K` with `χ h ≤ j`. -/
def OS (K : Subgroup T) (χ : Additive T →+ ℤ) : Submodule (MonoidAlgebra ℤ T) (CharacterModule N) where
  carrier := {φ | ∀ (y : N) (j : ℤ), {h : T | h ∈ K ∧ dg χ h ≤ j ∧ φ (tr h • y) ≠ 0}.Finite}
  zero_mem' := fun y j => by
    refine Set.finite_empty.subset fun h hh => ?_
    exact absurd rfl hh.2.2
  add_mem' := fun {φ ψ} hφ hψ y j => by
    refine ((hφ y j).union (hψ y j)).subset fun h hh => ?_
    by_contra hne
    simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_and, not_not] at hne
    exact hh.2.2 (by
      change φ (tr h • y) + ψ (tr h • y) = 0
      rw [hne.1 hh.1 hh.2.1, hne.2 hh.1 hh.2.1, add_zero])
  smul_mem' := fun r φ hφ y j => by
    refine (hφ (r • y) j).subset fun h hh => ?_
    refine ⟨hh.1, hh.2.1, ?_⟩
    rw [tr_smul_comm]
    exact hh.2.2

theorem mem_OS {K : Subgroup T} {χ : Additive T →+ ℤ} {φ : CharacterModule N} :
    φ ∈ OS N K χ ↔ ∀ (y : N) (j : ℤ), {h : T | h ∈ K ∧ dg χ h ≤ j ∧ φ (tr h • y) ≠ 0}.Finite := Iff.rfl

/-- restriction along a linear map -/
theorem OS_comp {K : Subgroup T} {χ : Additive T →+ ℤ} (j : P →ₗ[MonoidAlgebra ℤ T] N) {φ : CharacterModule N} (h : φ ∈ OS N K χ) :
    CharacterModule.dual j φ ∈ OS P K χ := by
  intro y k
  refine (h (j y) k).subset fun g hg => ⟨hg.1, hg.2.1, ?_⟩
  rw [← map_smul]; exact hg.2.2

theorem eq_zero_aux {K : Subgroup T} {χ : Additive T →+ ℤ} {w : T} (hw : w ∈ K) (hχ : dg χ w < 0) {φ : CharacterModule N}
    (hφ : φ ∈ OS N K χ) (h : ∀ y, φ (tr w • y) = φ y) : φ = 0 := by
  refine cext fun y => ?_
  by_contra hne
  have h1 : ∀ k : ℕ, φ (tr (w ^ k) • y) = φ y := by
    intro k
    induction k with
    | zero => rw [pow_zero, tr_one_smul]
    | succ k ih => rw [pow_succ', tr_mul_smul, h, ih]
  refine Set.infinite_of_injective_forall_mem (f := fun k : ℕ => w ^ k) ?_ ?_ (hφ y 0)
  · intro a b hab
    have h2 := congrArg (dg χ) hab
    simp only [dg_pow] at h2
    have h3 := mul_right_cancel₀ hχ.ne h2
    exact_mod_cast h3
  · intro k
    refine ⟨K.pow_mem hw k, ?_, ?_⟩
    · rw [dg_pow]; exact mul_nonpos_of_nonneg_of_nonpos (Int.natCast_nonneg k) hχ.le
    · rw [h1]; exact hne

/-- a one-sided functional that is invariant under a translation `w` with `χ w ≠ 0` is zero -/
theorem eq_zero_of_sub_one {K : Subgroup T} {χ : Additive T →+ ℤ} {w : T} (hw : w ∈ K) (hχ : dg χ w ≠ 0) {φ : CharacterModule N}
    (hφ : φ ∈ OS N K χ) (h : (tr w - 1 : MonoidAlgebra ℤ T) • φ = 0) : φ = 0 := by
  have h1 : ∀ y, φ (tr w • y) = φ y := by
    intro y
    have h2 : φ ((tr w - 1 : MonoidAlgebra ℤ T) • y) = 0 := DFunLike.congr_fun h y
    rw [sub_one_smul'', map_sub] at h2
    exact sub_eq_zero.mp h2
  rcases lt_or_gt_of_ne hχ with hlt | hgt
  · exact eq_zero_aux hw hlt hφ h1
  · refine eq_zero_aux (K.inv_mem hw) (by rw [dg_inv]; omega) hφ fun y => ?_
    rw [← h1, ← tr_mul_smul, mul_inv_cancel, tr_one_smul]

theorem finsum_nat_succ {G : Type*} [AddCommGroup G] {a : ℕ → G} (h : (Function.support a).Finite) :
    ∑ᶠ k, a k = (∑ᶠ k, a (k + 1)) + a 0 := by
  obtain ⟨B, hB⟩ := h.bddAbove
  have h1 : ∑ᶠ k, a k = ∑ k ∈ Finset.range (B + 1 + 1), a k := by
    refine finsum_eq_sum_of_support_subset _ fun k hk => ?_
    have := hB hk
    simp only [Finset.coe_range, Set.mem_Iio]; omega
  have h2 : ∑ᶠ k, a (k + 1) = ∑ k ∈ Finset.range (B + 1), a (k + 1) := by
    refine finsum_eq_sum_of_support_subset _ fun k hk => ?_
    have := hB (show k + 1 ∈ Function.support a from hk)
    simp only [Finset.coe_range, Set.mem_Iio]; omega
  rw [h1, h2, Finset.sum_range_succ']

theorem exists_div_aux {K : Subgroup T} {χ : Additive T →+ ℤ} {w : T} (hw : w ∈ K) (hχ : dg χ w < 0) {φ : CharacterModule N}
    (hφ : φ ∈ OS N K χ) : ∃ ψ ∈ OS N K χ, ∀ y, ψ (tr w • y) - ψ y = φ y := by
  have hfin : ∀ y, (Function.support fun k : ℕ => φ (tr (w ^ k) • y)).Finite := by
    intro y
    refine Set.Finite.of_finite_image (f := fun k : ℕ => w ^ k) ((hφ y 0).subset ?_) ?_
    · rintro _ ⟨k, hk, rfl⟩
      refine ⟨K.pow_mem hw k, ?_, hk⟩
      rw [dg_pow]; exact mul_nonpos_of_nonneg_of_nonpos (Int.natCast_nonneg k) hχ.le
    · intro a _ b _ hab
      have h2 := congrArg (dg χ) hab
      simp only [dg_pow] at h2
      exact_mod_cast mul_right_cancel₀ hχ.ne h2
  let ψ : CharacterModule N := AddMonoidHom.mk' (fun y => - ∑ᶠ k : ℕ, φ (tr (w ^ k) • y)) (fun x y => by
    rw [← neg_add, ← finsum_add_distrib (hfin x) (hfin y)]
    congr 1
    exact finsum_congr fun k => by rw [smul_add, map_add])
  have hψ : ∀ y, ψ y = - ∑ᶠ k : ℕ, φ (tr (w ^ k) • y) := fun y => rfl
  refine ⟨ψ, ?_, ?_⟩
  · intro y j
    obtain ⟨m, hm⟩ := ((hφ y j).image (dg χ)).bddBelow
    have hsub : {h : T | h ∈ K ∧ dg χ h ≤ j ∧ ψ (tr h • y) ≠ 0} ⊆
        ⋃ k ∈ (Finset.range (j - m).toNat.succ : Set ℕ), (fun h => (w ^ k)⁻¹ * h) '' {h : T | h ∈ K ∧ dg χ h ≤ j ∧ φ (tr h • y) ≠ 0} := by
      intro h hh
      have h1 : ∃ k : ℕ, φ (tr (w ^ k) • tr h • y) ≠ 0 := by
        by_contra hall
        push Not at hall
        apply hh.2.2
        rw [hψ, finsum_eq_zero_of_forall_eq_zero hall, neg_zero]
      obtain ⟨k, hk⟩ := h1
      rw [← tr_mul_smul] at hk
      have h2 : w ^ k * h ∈ {h : T | h ∈ K ∧ dg χ h ≤ j ∧ φ (tr h • y) ≠ 0} := by
        refine ⟨K.mul_mem (K.pow_mem hw k) hh.1, ?_, hk⟩
        rw [dg_mul, dg_pow]
        have := mul_nonpos_of_nonneg_of_nonpos (Int.natCast_nonneg k) hχ.le
        have := hh.2.1
        omega
      have h3 : m ≤ dg χ (w ^ k * h) := hm ⟨_, h2, rfl⟩
      simp only [Set.mem_iUnion]
      refine ⟨k, ?_, w ^ k * h, h2, by simp⟩
      simp only [Finset.coe_range, Set.mem_Iio]
      rw [dg_mul, dg_pow] at h3
      have h4 : (k : ℤ) ≤ j - m := by
        have h5 := hh.2.1
        have h6 : (k : ℤ) * dg χ w ≤ (k : ℤ) * (-1) := mul_le_mul_of_nonneg_left (by omega) (Int.natCast_nonneg k)
        omega
      omega
    exact (Set.Finite.biUnion (Finset.finite_toSet _) fun k _ => (hφ y j).image _).subset hsub
  · intro y
    rw [hψ, hψ, finsum_nat_succ (hfin y)]
    have : ∑ᶠ k : ℕ, φ (tr (w ^ k) • tr w • y) = ∑ᶠ k : ℕ, φ (tr (w ^ (k + 1)) • y) :=
      finsum_congr fun k => by rw [← tr_mul_smul, ← pow_succ]
    rw [this, pow_zero, tr_one_smul]
    abel

/-- one-sided functionals can be divided by `w - 1` if `χ w ≠ 0` -/
theorem exists_div {K : Subgroup T} {χ : Additive T →+ ℤ} {w : T} (hw : w ∈ K) (hχ : dg χ w ≠ 0) {φ : CharacterModule N}
    (hφ : φ ∈ OS N K χ) : ∃ ψ ∈ OS N K χ, (tr w - 1 : MonoidAlgebra ℤ T) • ψ = φ := by
  rcases lt_or_gt_of_ne hχ with hlt | hgt
  · obtain ⟨ψ, h1, h2⟩ := exists_div_aux hw hlt hφ
    refine ⟨ψ, h1, cext fun y => ?_⟩
    rw [CharacterModule.smul_apply, sub_one_smul'', map_sub]; exact h2 y
  · obtain ⟨ψ, h1, h2⟩ := exists_div_aux (K.inv_mem hw) (by rw [dg_inv]; omega) hφ
    refine ⟨-((tr w⁻¹ : MonoidAlgebra ℤ T) • ψ), Submodule.neg_mem _ (Submodule.smul_mem _ _ h1), cext fun y => ?_⟩
    rw [CharacterModule.smul_apply, sub_one_smul'', map_sub]
    change -(ψ (tr w⁻¹ • tr w • y)) - -(ψ (tr w⁻¹ • y)) = φ y
    rw [← tr_mul_smul, inv_mul_cancel, tr_one_smul, ← h2 y]; abel

/-- the products of elements `w - 1` with `w ∈ K`, `χ w ≠ 0` -/
def Dv (K : Subgroup T) (χ : Additive T →+ ℤ) : Submonoid (MonoidAlgebra ℤ T) :=
  Submonoid.closure {f | ∃ w ∈ K, dg χ w ≠ 0 ∧ f = tr w - 1}

theorem Dv_neg (K : Subgroup T) (χ : Additive T →+ ℤ) : Dv K (-χ) = Dv K χ := by
  unfold Dv; congr 1; ext f
  simp only [dg_neg, ne_eq, neg_eq_zero]

theorem prod_mem_Dv {K : Subgroup T} {χ : Additive T →+ ℤ} {A : Type*} (s : Finset A) (w : A → T) (h : ∀ a ∈ s, w a ∈ K ∧ dg χ (w a) ≠ 0) :
    ∏ a ∈ s, (tr (w a) - 1 : MonoidAlgebra ℤ T) ∈ Dv K χ :=
  Submonoid.prod_mem _ fun a ha => Submonoid.subset_closure ⟨w a, (h a ha).1, (h a ha).2, rfl⟩

theorem eq_zero_of_Dv {K : Subgroup T} {χ : Additive T →+ ℤ} {f : MonoidAlgebra ℤ T} (hf : f ∈ Dv K χ) {φ : CharacterModule N}
    (hφ : φ ∈ OS N K χ) (h : f • φ = 0) : φ = 0 := by
  induction hf using Submonoid.closure_induction generalizing φ with
  | mem f hf => obtain ⟨w, h1, h2, rfl⟩ := hf; exact eq_zero_of_sub_one h1 h2 hφ h
  | one => rwa [one_smul] at h
  | mul f g _ _ ihf ihg => rw [mul_smul] at h; exact ihg hφ (ihf (Submodule.smul_mem _ _ hφ) h)

theorem exists_div_Dv {K : Subgroup T} {χ : Additive T →+ ℤ} {f : MonoidAlgebra ℤ T} (hf : f ∈ Dv K χ) {φ : CharacterModule N}
    (hφ : φ ∈ OS N K χ) : ∃ ψ ∈ OS N K χ, f • ψ = φ := by
  induction hf using Submonoid.closure_induction generalizing φ with
  | mem f hf => obtain ⟨w, h1, h2, rfl⟩ := hf; exact exists_div h1 h2 hφ
  | one => exact ⟨φ, hφ, one_smul _ _⟩
  | mul f g _ _ ihf ihg =>
    obtain ⟨ψ, h1, h2⟩ := ihf hφ
    obtain ⟨ψ', h3, h4⟩ := ihg h1
    exact ⟨ψ', h3, by rw [mul_smul, h4, h2]⟩

/-- a functional on `P` that vanishes on the kernel of `a : P → Z` extends along `a` -/
theorem exists_lift {A B : Type*} [AddCommGroup A] [AddCommGroup B] (a : A →+ B) (φ : A →+ QZ) (h : ∀ x, a x = 0 → φ x = 0) :
    ∃ ψ : B →+ QZ, ∀ x, ψ (a x) = φ x := by
  let a' : (A ⧸ LinearMap.ker a.toIntLinearMap) →ₗ[ℤ] B := (LinearMap.ker a.toIntLinearMap).liftQ a.toIntLinearMap le_rfl
  have ha' : Function.Injective a' := LinearMap.ker_eq_bot.mp (Submodule.ker_liftQ_eq_bot _ _ _ le_rfl)
  let φ' : CharacterModule (A ⧸ LinearMap.ker a.toIntLinearMap) :=
    ((LinearMap.ker a.toIntLinearMap).liftQ φ.toIntLinearMap (fun x hx => h x hx)).toAddMonoidHom
  obtain ⟨ψ, hψ⟩ := CharacterModule.dual_surjective_of_injective a' ha' φ'
  exact ⟨ψ, fun x => DFunLike.congr_fun hψ (Submodule.Quotient.mk x)⟩

/-- **Extension along maps with small cokernel**: existence -/
theorem exists_ext {K : Subgroup T} {χ : Additive T →+ ℤ} (j : P →ₗ[MonoidAlgebra ℤ T] Z) {f : MonoidAlgebra ℤ T} (hf : f ∈ Dv K χ)
    (hfZ : ∀ z : Z, f • z ∈ LinearMap.range j) {ρ : CharacterModule P} (hρ : ρ ∈ OS P K χ) (h0 : ∀ l, j l = 0 → ρ l = 0) :
    ∃ σ ∈ OS Z K χ, ∀ p, σ (j p) = ρ p := by
  obtain ⟨ρ', h1, h2⟩ := exists_div_Dv hf hρ
  -- `ρ'` vanishes on the kernel of `j`
  have h3 : ∀ l, j l = 0 → ρ' l = 0 := by
    have h4 : CharacterModule.dual (LinearMap.ker j).subtype ρ' = 0 := by
      refine eq_zero_of_Dv hf (OS_comp (LinearMap.ker j).subtype h1) ?_
      rw [← map_smul, h2]
      exact cext fun l => h0 _ l.2
    exact fun l hl => DFunLike.congr_fun h4 ⟨l, hl⟩
  obtain ⟨σ', hσ'⟩ := exists_lift j.toAddMonoidHom ρ' h3
  -- `σ z = ρ' p` for `j p = f z`
  let σ'' : CharacterModule Z := σ'
  let σ : CharacterModule Z := f • σ''
  have hσ : ∀ z p, j p = f • z → σ z = ρ' p := fun z p hp => by
    change σ' (f • z) = ρ' p
    rw [← hp]; exact hσ' p
  refine ⟨σ, ?_, ?_⟩
  · intro z k
    obtain ⟨p, hp⟩ := hfZ z
    refine (h1 p k).subset fun h hh => ⟨hh.1, hh.2.1, ?_⟩
    have := hσ (tr h • z) (tr h • p) (by rw [map_smul, hp, tr_smul_comm])
    rw [← this]; exact hh.2.2
  · intro p
    rw [hσ (j p) (f • p) (map_smul _ _ _), ← h2]; rfl

/-- **Extension along maps with small cokernel**: uniqueness -/
theorem ext_unique {K : Subgroup T} {χ : Additive T →+ ℤ} (j : P →ₗ[MonoidAlgebra ℤ T] Z) {f : MonoidAlgebra ℤ T} (hf : f ∈ Dv K χ)
    (hfZ : ∀ z : Z, f • z ∈ LinearMap.range j) {σ : CharacterModule Z} (hσ : σ ∈ OS Z K χ) (h : ∀ p, σ (j p) = 0) : σ = 0 := by
  refine eq_zero_of_Dv hf hσ (cext fun z => ?_)
  obtain ⟨p, hp⟩ := hfZ z
  change σ (f • z) = 0
  rw [← hp, h]

end PC4933
