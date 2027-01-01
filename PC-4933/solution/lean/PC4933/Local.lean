import PC4933.Defs
import Mathlib.Algebra.BigOperators.Finprod
import Mathlib.GroupTheory.FiniteAbelian.Basic
import Mathlib.GroupTheory.FiniteAbelian.Duality
import Mathlib.RingTheory.Finiteness.Cardinality
import Mathlib.RingTheory.Noetherian.Basic
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
# Local functionals (Lemma 3), cancellation, finiteness, duality of finite abelian groups
-/

open Module

noncomputable section

namespace PC4933

section LocalFunctionals

variable {T : Type*} [CommGroup T]
variable {M N : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M]
variable [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N]
variable {G : Type*} [AddCommGroup G]

def IsLocal (t : T) (φ : M →+ G) : Prop := ∀ y, {k : ℤ | φ (tr (t ^ k) • y) ≠ 0}.Finite

theorem IsLocal.zpow {t : T} {φ : M →+ G} (h : IsLocal t φ) {j : ℤ} (hj : j ≠ 0) : IsLocal (t ^ j) φ := by
  intro y
  refine ((h y).preimage (f := fun k => j * k) ?_).subset ?_
  · intro a _ b _ hab; exact mul_left_cancel₀ hj hab
  · intro k hk
    simp only [Set.mem_preimage, Set.mem_ofPred_eq, ne_eq] at hk ⊢
    rwa [zpow_mul]

theorem IsLocal.of_pow {t : T} {φ : M →+ G} {m : ℕ} (hm : 0 < m) (h : IsLocal (t ^ m) φ) : IsLocal t φ := by
  intro y
  have hsub : {k : ℤ | φ (tr (t ^ k) • y) ≠ 0} ⊆ ⋃ r ∈ (Finset.range m : Set ℕ),
      (fun q : ℤ => (m : ℤ) * q + r) '' {q : ℤ | φ (tr ((t ^ m) ^ q) • (tr (t ^ r) • y)) ≠ 0} := by
    intro k hk
    have hm' : (0 : ℤ) < m := by exact_mod_cast hm
    have h1 : 0 ≤ k % m := Int.emod_nonneg _ hm'.ne'
    have h2 : k % m < m := Int.emod_lt_of_pos _ hm'
    have h3 : (((k % m).toNat : ℕ) : ℤ) = k % m := Int.toNat_of_nonneg h1
    have h4 : (m : ℤ) * (k / m) + k % m = k := Int.mul_ediv_add_emod k m
    simp only [Set.mem_iUnion]
    refine ⟨(k % m).toNat, ?_, k / m, ?_, ?_⟩
    · simp only [Finset.coe_range, Set.mem_Iio]; omega
    · simp only [Set.mem_ofPred_eq, ne_eq] at hk ⊢
      rw [← tr_mul_smul]
      have : (t ^ m) ^ (k / m) * t ^ (k % m).toNat = t ^ k := by
        rw [← zpow_natCast t m, ← zpow_mul, ← zpow_natCast t (k % m).toNat, ← zpow_add, h3, h4]
      rwa [this]
    · simp only [h3, h4]
  exact (Set.Finite.biUnion (Finset.finite_toSet _) (fun r _ => (h _).image _)).subset hsub

/-- the sum of `φ` over the translates of `y` by the powers of `τ` -/
def trace (τ : T) (φ : M →+ G) (y : M) : G := ∑ᶠ k : ℤ, φ (tr (τ ^ k) • y)

theorem trace_add {τ : T} {φ : M →+ G} (h : IsLocal τ φ) (x y : M) :
    trace τ φ (x + y) = trace τ φ x + trace τ φ y := by
  unfold trace
  rw [← finsum_add_distrib (h x) (h y)]
  exact finsum_congr fun k => by rw [smul_add, map_add]

theorem trace_tr (τ : T) (φ : M →+ G) (y : M) : trace τ φ (tr τ • y) = trace τ φ y := by
  unfold trace
  rw [← finsum_comp_equiv (Equiv.addRight (1 : ℤ)) (f := fun k : ℤ => φ (tr (τ ^ k) • y))]
  exact finsum_congr fun k => by
    rw [← tr_mul_smul, Equiv.coe_addRight, zpow_add_one]

/-- Lemma 3(a): telescoping -/
theorem trace_sub_eq_zero {τ : T} {φ : M →+ G} (h : IsLocal τ φ) (y : M) : trace τ φ (tr τ • y - y) = 0 := by
  have h1 := trace_add h (tr τ • y - y) y
  rw [sub_add_cancel, trace_tr] at h1
  exact left_eq_add.mp (by rw [add_comm] at h1; exact h1)

/-- the sum of `φ` over the translates of `y` by `τ ^ k`, `k ≥ 0` -/
def half (τ : T) (φ : M →+ G) (y : M) : G := ∑ᶠ k : ℤ, if 0 ≤ k then φ (tr (τ ^ k) • y) else 0

theorem half_support {τ : T} {φ : M →+ G} (h : IsLocal τ φ) (y : M) :
    Function.HasFiniteSupport (fun k : ℤ => if 0 ≤ k then φ (tr (τ ^ k) • y) else 0) := by
  refine (h y).subset ?_
  intro k hk
  simp only [Function.mem_support, ne_eq, ite_eq_right_iff, Classical.not_imp] at hk
  exact hk.2

theorem half_add {τ : T} {φ : M →+ G} (h : IsLocal τ φ) (x y : M) :
    half τ φ (x + y) = half τ φ x + half τ φ y := by
  unfold half
  rw [← finsum_add_distrib (half_support h x) (half_support h y)]
  exact finsum_congr fun k => by split_ifs <;> simp [smul_add, map_add]

theorem half_tr {τ : T} {φ : M →+ G} (h : IsLocal τ φ) (y : M) : half τ φ (tr τ • y) + φ y = half τ φ y := by
  have h1 : half τ φ (tr τ • y) = ∑ᶠ k : ℤ, if 1 ≤ k then φ (tr (τ ^ k) • y) else 0 := by
    unfold half
    rw [← finsum_comp_equiv (Equiv.addRight (1 : ℤ)) (f := fun k : ℤ => if 1 ≤ k then φ (tr (τ ^ k) • y) else 0)]
    refine finsum_congr fun k => ?_
    rw [← tr_mul_smul, Equiv.coe_addRight, zpow_add_one]
    change (if 0 ≤ k then _ else _) = (if 1 ≤ k + 1 then _ else _)
    exact if_congr (by omega) rfl rfl
  have h2 : φ y = ∑ᶠ k : ℤ, if k = 0 then φ (tr (τ ^ k) • y) else 0 := by
    rw [finsum_eq_single _ (0 : ℤ) (fun k hk => ite_eq_right hk), ite_eq_left rfl, zpow_zero, tr_one_smul]
  have h3 : Function.HasFiniteSupport (fun k : ℤ => if 1 ≤ k then φ (tr (τ ^ k) • y) else 0) := by
    refine (h y).subset ?_
    intro k hk
    simp only [Function.mem_support, ne_eq, ite_eq_right_iff, Classical.not_imp] at hk
    exact hk.2
  have h4 : Function.HasFiniteSupport (fun k : ℤ => if k = 0 then φ (tr (τ ^ k) • y) else 0) := by
    refine (h y).subset ?_
    intro k hk
    simp only [Function.mem_support, ne_eq, ite_eq_right_iff, Classical.not_imp] at hk
    exact hk.2
  rw [h1, h2, ← finsum_add_distrib h3 h4]
  unfold half
  refine finsum_congr fun k => ?_
  rcases lt_trichotomy k 0 with hk | hk | hk
  · rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right (by omega), add_zero]
  · subst hk; simp
  · rw [ite_eq_left (by omega), ite_eq_right (by omega), ite_eq_left (by omega), add_zero]

/-- Lemma 3(b): a local functional on `M` whose trace vanishes on `c N` extends to a local functional on `N` -/
theorem exists_extension {τ : T} (i : M →ₗ[MonoidAlgebra ℤ T] N) (c : N →ₗ[MonoidAlgebra ℤ T] M)
    (hci : ∀ m, c (i m) = tr τ • m - m) {φ : M →+ G} (h : IsLocal τ φ) (h0 : ∀ y, trace τ φ (c y) = 0) :
    ∃ ψ : N →+ G, IsLocal τ ψ ∧ ∀ m, ψ (i m) = φ m := by
  let ψ : N →+ G := AddMonoidHom.mk' (fun y => - half τ φ (c y)) (fun x y => by
    show - half τ φ (c (x + y)) = - half τ φ (c x) + - half τ φ (c y)
    rw [map_add, half_add h, neg_add])
  have hψ : ∀ y, ψ y = - half τ φ (c y) := fun y => rfl
  refine ⟨ψ, ?_, ?_⟩
  · intro y
    obtain ⟨K, hK⟩ := ((h (c y)).image (fun k => |k|)).bddAbove
    have hK' : ∀ k : ℤ, K < |k| → φ (tr (τ ^ k) • c y) = 0 := by
      intro k hk
      by_contra hne
      exact absurd (hK ⟨k, hne, rfl⟩) (not_le.mpr hk)
    refine (Set.finite_Icc (-|K|) |K|).subset ?_
    intro k hk
    by_contra hout
    apply hk
    rw [Set.mem_Icc, not_and_or, not_le, not_le] at hout
    rw [hψ, map_smul, neg_eq_zero]
    have hKK := le_abs_self K
    have hK0 := abs_nonneg K
    rcases hout with hlt | hgt
    · rw [← h0 (tr (τ ^ k) • y), map_smul]
      unfold half trace
      refine finsum_congr fun l => ?_
      split_ifs with hl
      · rfl
      · rw [← tr_mul_smul, ← zpow_add, hK']
        rw [abs_of_neg (by omega)]; omega
    · unfold half
      rw [finsum_eq_zero_of_forall_eq_zero]
      intro l
      split_ifs with hl
      · rw [← tr_mul_smul, ← zpow_add, hK']
        rw [abs_of_nonneg (by omega)]; omega
      · rfl
  · intro m
    rw [hψ, hci]
    have h1 := half_tr h m
    have h2 := half_add h (tr τ • m - m) m
    rw [sub_add_cancel] at h2
    rw [h2] at h1
    have h3 : half τ φ (tr τ • m - m) + φ m = 0 := by
      rw [add_right_comm] at h1
      exact add_eq_right.mp h1
    exact (eq_neg_of_add_eq_zero_right h3).symm

theorem trace_comp {τ : T} (i : M →ₗ[MonoidAlgebra ℤ T] N) {φ : M →+ G} {ψ : N →+ G} (h : ∀ m, φ m = ψ (i m)) (m : M) :
    trace τ φ m = trace τ ψ (i m) := by
  unfold trace
  exact finsum_congr fun k => by rw [h, map_smul]

theorem trace_add_left {τ : T} {φ ψ : M →+ G} (h : IsLocal τ φ) (h' : IsLocal τ ψ) (y : M) :
    trace τ (φ + ψ) y = trace τ φ y + trace τ ψ y := by
  unfold trace
  rw [← finsum_add_distrib (h y) (h' y)]
  exact finsum_congr fun k => rfl

/-- If `i` is injective and `τ` acts trivially on `N / i M`, then `τ - 1 : N → N` factors through `i`. -/
theorem exists_connect {τ : T} (i : M →ₗ[MonoidAlgebra ℤ T] N) (hi : Function.Injective i)
    (hτ : ∀ y, tr τ • y - y ∈ LinearMap.range i) :
    ∃ c : N →ₗ[MonoidAlgebra ℤ T] M, (∀ y, i (c y) = tr τ • y - y) ∧ ∀ m, c (i m) = tr τ • m - m := by
  choose c hc using hτ
  refine ⟨{ toFun := c, map_add' := fun x y => hi ?_, map_smul' := fun r x => hi ?_ }, hc, fun m => hi ?_⟩
  · rw [map_add, hc, hc, hc, smul_add]; abel
  · rw [RingHom.id_apply, map_smul, hc, hc, smul_sub, smul_comm]
  · change i (c (i m)) = _
    rw [hc, map_sub, map_smul]

end LocalFunctionals
section Cancel

variable {T : Type*} [CommGroup T]
variable {M : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M]
variable {G : Type*} [AddCommGroup G]

/-- If `φ` is local along `g` and vanishes on the submodule generated by `(g - 1) x`, it vanishes on the submodule generated by `x`. -/
theorem kill_of_local {g : T} {φ : M →+ G} (hg : IsLocal g φ) {x : M}
    (h : ∀ r : MonoidAlgebra ℤ T, φ (r • ((tr g - 1) • x)) = 0) (r : MonoidAlgebra ℤ T) : φ (r • x) = 0 := by
  have hstep : ∀ k : ℤ, φ (tr (g ^ (k + 1)) • (r • x)) = φ (tr (g ^ k) • (r • x)) := by
    intro k
    have h1 := h (tr (g ^ k) * r)
    have h2 : (tr (g ^ k) * r) • ((tr g - 1) • x) = tr (g ^ (k + 1)) • (r • x) - tr (g ^ k) • (r • x) := by
      have h3 : tr (g ^ (k + 1)) = tr (g ^ k) * tr g := by
        rw [zpow_add_one]; exact map_mul (MonoidAlgebra.of ℤ T) _ _
      rw [h3, smul_smul, smul_smul, smul_smul, ← sub_smul]
      congr 1; ring
    rw [h2, map_sub] at h1
    exact sub_eq_zero.mp h1
  have hconst : ∀ k : ℤ, φ (tr (g ^ k) • (r • x)) = φ (r • x) := by
    intro k
    induction k using Int.induction_on with
    | zero => rw [zpow_zero, tr_one_smul]
    | succ i ih => rw [hstep, ih]
    | pred i ih => rw [← ih, ← hstep (-(i : ℤ) - 1), sub_add_cancel]
  obtain ⟨k, hk⟩ := (hg (r • x)).infinite_compl.nonempty
  have hk' : φ (tr (g ^ k) • (r • x)) = 0 := by
    by_contra hne; exact hk hne
  rw [← hconst k, hk']

theorem kill_of_prod {ι : Type*} [DecidableEq ι] (s : Finset ι) (g : ι → T) {φ : M →+ G} (hg : ∀ i ∈ s, IsLocal (g i) φ) {x : M}
    (h : ∀ r : MonoidAlgebra ℤ T, φ (r • ((∏ i ∈ s, (tr (g i) - 1)) • x)) = 0) (r : MonoidAlgebra ℤ T) : φ (r • x) = 0 := by
  induction s using Finset.induction_on generalizing x r with
  | empty => simpa using h r
  | insert i s hi ih =>
    refine ih (fun j hj => hg j (Finset.mem_insert_of_mem hj)) (fun r => ?_) r
    refine kill_of_local (hg i (Finset.mem_insert_self i s)) (fun r => ?_) r
    have := h r
    rwa [Finset.prod_insert hi, mul_smul] at this

end Cancel

section Finiteness

variable {T : Type*} [CommGroup T]

/-- A finitely generated `ℤ[T]`-module of finite exponent on which every translation acts with finite order is finite. -/
theorem finite_of_periodic [Group.FG T] {M : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M]
    [Module.Finite (MonoidAlgebra ℤ T) M] {n : ℕ} (hn : 0 < n) (hM : ∀ x : M, n • x = 0)
    (h : ∀ u : T, ∃ m : ℕ, 0 < m ∧ ∀ x : M, tr (u ^ m) • x = x) : Finite M := by
  classical
  let T₀ : Subgroup T :=
    { carrier := {u | ∀ x : M, tr u • x = x}
      one_mem' := fun x => tr_one_smul x
      mul_mem' := fun {a b} ha hb x => by rw [tr_mul_smul, hb, ha]
      inv_mem' := fun {a} ha x => by
        have := ha (tr a⁻¹ • x)
        rwa [← tr_mul_smul, mul_inv_cancel, tr_one_smul, eq_comm] at this }
  have htor : IsMulTorsion (T ⧸ T₀) := by
    intro q
    obtain ⟨u, rfl⟩ := QuotientGroup.mk_surjective q
    obtain ⟨m, hm, hx⟩ := h u
    exact isOfFinOrder_iff_pow_eq_one.mpr ⟨m, hm, (QuotientGroup.eq_one_iff _).mpr hx⟩
  have : Finite (T ⧸ T₀) := CommGroup.finite_of_fg_isMulTorsion _ htor
  obtain ⟨X, hX⟩ := (Module.Finite.fg_top : (⊤ : Submodule (MonoidAlgebra ℤ T) M).FG)
  let Y : Set M := (fun p : (T ⧸ T₀) × M => tr p.1.out • p.2) '' (Set.univ ×ˢ (X : Set M))
  have hY : Y.Finite := ((Set.finite_univ).prod X.finite_toSet).image _
  have hYX : ∀ u : T, ∀ x ∈ X, tr u • x ∈ Y := by
    intro u x hx
    refine ⟨((u : T ⧸ T₀), x), ⟨Set.mem_univ _, hx⟩, ?_⟩
    have h1 : u⁻¹ * (u : T ⧸ T₀).out ∈ T₀ := QuotientGroup.eq.mp (QuotientGroup.out_eq' _).symm
    have h2 := h1 x
    change tr (u : T ⧸ T₀).out • x = tr u • x
    conv_rhs => rw [← h2, ← tr_mul_smul, mul_inv_cancel_left]
  have hYu : ∀ u : T, ∀ y ∈ Y, tr u • y ∈ Y := by
    rintro u _ ⟨⟨q, x⟩, ⟨-, hx⟩, rfl⟩
    change tr u • tr q.out • x ∈ Y
    rw [← tr_mul_smul]
    exact hYX _ x hx
  let H : AddSubgroup M := AddSubgroup.closure Y
  have hHu : ∀ u : T, ∀ y ∈ H, tr u • y ∈ H := by
    intro u y hy
    induction hy using AddSubgroup.closure_induction with
    | mem y hy => exact AddSubgroup.subset_closure (hYu u y hy)
    | zero => rw [smul_zero]; exact H.zero_mem
    | add x y _ _ hx hy => rw [smul_add]; exact H.add_mem hx hy
    | neg x _ hx => rw [smul_neg]; exact H.neg_mem hx
  let H' : Submodule (MonoidAlgebra ℤ T) M :=
    { H with
      smul_mem' := by
        intro r y hy
        change r • y ∈ H
        induction r using MonoidAlgebra.induction_on with
        | of u => exact hHu u y hy
        | add r s hr hs => rw [add_smul]; exact H.add_mem hr hs
        | smul z r hr => rw [smul_assoc]; exact H.zsmul_mem hr z }
  have hH' : H' = ⊤ := by
    rw [eq_top_iff, ← hX, Submodule.span_le]
    intro x hx
    have := AddSubgroup.subset_closure (hYX 1 x hx)
    rw [tr_one_smul] at this
    exact this
  have hH : AddSubgroup.closure Y = ⊤ := by
    rw [eq_top_iff]
    intro x _
    have : x ∈ H' := hH' ▸ Submodule.mem_top
    exact this
  have : AddGroup.FG M := AddGroup.fg_iff.mpr ⟨Y, hH, hY⟩
  exact AddCommGroup.finite_of_fg_isAddTorsion M fun x => isOfFinAddOrder_iff_nsmul_eq_zero.mpr ⟨n, hn, hM x⟩

/-- A finitely generated `ℤ[T]`-module of finite exponent on which `H` acts trivially and `∏ (g i - 1)` acts as zero is finite,
if `H` and any one of the `g i` generate a subgroup of finite index. -/
theorem finite_of_prod [Group.FG T] {ι : Type*} [DecidableEq ι] (H : Subgroup T) (s : Finset ι) (g : ι → T)
    (hg : ∀ i ∈ s, ∀ u : T, ∃ m : ℕ, 0 < m ∧ ∃ k : ℤ, ∃ h ∈ H, u ^ m = h * g i ^ k)
    {M : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M] [Module.Finite (MonoidAlgebra ℤ T) M]
    {n : ℕ} (hn : 0 < n) (hM : ∀ x : M, n • x = 0) (hH : ∀ h ∈ H, ∀ x : M, tr h • x = x)
    (h0 : ∀ x : M, (∏ i ∈ s, (tr (g i) - 1 : MonoidAlgebra ℤ T)) • x = 0) : Finite M := by
  induction s using Finset.induction_on generalizing M with
  | empty =>
    have : Subsingleton M := ⟨fun x y => by
      have hx := h0 x; have hy := h0 y
      rw [Finset.prod_empty, one_smul] at hx hy; rw [hx, hy]⟩
    infer_instance
  | insert i s hi ih =>
    let f : M →ₗ[MonoidAlgebra ℤ T] M := LinearMap.lsmul _ M (tr (g i) - 1)
    have hf : ∀ x, f x = tr (g i) • x - x := fun x => by
      change (tr (g i) - 1 : MonoidAlgebra ℤ T) • x = _
      rw [sub_smul, one_smul]
    let N := LinearMap.range f
    have hN : Finite N := by
      refine ih (M := N) (fun j hj => hg j (Finset.mem_insert_of_mem hj)) ?_ ?_ ?_
      · rintro ⟨x, hx⟩; exact Subtype.ext (hM x)
      · rintro h hh ⟨x, hx⟩; exact Subtype.ext (hH h hh x)
      · rintro ⟨_, x, rfl⟩
        refine Subtype.ext ?_
        have := h0 x
        rw [Finset.prod_insert hi, mul_comm, mul_smul] at this
        exact this
    have hQ : Finite (M ⧸ N) := by
      refine finite_of_periodic (T := T) hn ?_ ?_
      · intro q
        obtain ⟨x, rfl⟩ := N.mkQ_surjective q
        rw [← map_nsmul, hM, map_zero]
      · intro u
        obtain ⟨m, hm, k, h, hh, he⟩ := hg i (Finset.mem_insert_self i s) u
        refine ⟨m, hm, fun q => ?_⟩
        obtain ⟨x, rfl⟩ := N.mkQ_surjective q
        have h1 : ∀ y : M, N.mkQ (tr (g i) • y) = N.mkQ y := by
          intro y
          rw [← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
          exact ⟨y, hf y⟩
        have h2 : ∀ k : ℤ, ∀ y : M, N.mkQ (tr (g i ^ k) • y) = N.mkQ y := by
          intro k
          induction k using Int.induction_on with
          | zero => intro y; rw [zpow_zero, tr_one_smul]
          | succ j ih => intro y; rw [zpow_add_one, tr_mul_smul, ih, h1]
          | pred j ih => intro y; rw [← h1 (tr (g i ^ (-(j : ℤ) - 1)) • y), ← tr_mul_smul, ← zpow_one_add, add_sub_cancel, ih]
        rw [← map_smul, he, tr_mul_smul, hH h hh, h2]
    have : Finite N.toAddSubgroup := hN
    have : Finite (M ⧸ N.toAddSubgroup) := hQ
    exact Finite.of_addSubgroup_quotient N.toAddSubgroup

end Finiteness

section FiniteDuality

/-- `k ↦ k/m`, `ℤ/m → ℚ/ℤ` -/
def frac (m : ℕ) [NeZero m] : ZMod m →+ QZ :=
  ZMod.lift m ⟨zmultiplesHom QZ (((m : ℚ)⁻¹ : ℚ) : QZ), by
    have hm : (m : ℚ) ≠ 0 := by exact_mod_cast NeZero.ne m
    rw [zmultiplesHom_apply, ← AddCircle.coe_zsmul, AddCircle.coe_eq_zero_iff]
    exact ⟨1, by rw [zsmul_eq_mul, zsmul_eq_mul]; push_cast; field_simp⟩⟩

theorem frac_intCast (m : ℕ) [NeZero m] (k : ℤ) : frac m (k : ZMod m) = k • (((m : ℚ)⁻¹ : ℚ) : QZ) := by
  unfold frac
  rw [ZMod.lift_coe]; rfl

theorem frac_injective (m : ℕ) [NeZero m] : Function.Injective (frac m) := by
  rw [injective_iff_map_eq_zero]
  intro a ha
  obtain ⟨k, rfl⟩ := ZMod.intCast_surjective a
  have hm : (m : ℚ) ≠ 0 := by exact_mod_cast NeZero.ne m
  rw [frac_intCast, ← AddCircle.coe_zsmul, AddCircle.coe_eq_zero_iff] at ha
  obtain ⟨z, hz⟩ := ha
  rw [zsmul_eq_mul, zsmul_eq_mul, mul_one] at hz
  have hz' : (k : ℚ) = m * z := by rw [hz]; field_simp
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd]
  exact ⟨z, by exact_mod_cast hz'⟩

/-- every `m`-torsion element of `ℚ/ℤ` is some `k/m` -/
theorem exists_frac (m : ℕ) [NeZero m] (u : QZ) (hu : m • u = 0) : ∃ a, frac m a = u := by
  have hm : (m : ℚ) ≠ 0 := by exact_mod_cast NeZero.ne m
  obtain ⟨r, rfl⟩ := QuotientAddGroup.mk_surjective u
  have hu' : ((m • r : ℚ) : QZ) = 0 := hu
  rw [AddCircle.coe_eq_zero_iff] at hu'
  obtain ⟨z, hz⟩ := hu'
  rw [zsmul_eq_mul, mul_one, nsmul_eq_mul] at hz
  refine ⟨(z : ZMod m), ?_⟩
  rw [frac_intCast, ← AddCircle.coe_zsmul]
  congr 1
  rw [zsmul_eq_mul, hz]; field_simp

theorem dual_zmod (m : ℕ) [NeZero m] : Nonempty ((ZMod m →+ QZ) ≃+ ZMod m) := by
  let F : ZMod m →+ (ZMod m →+ QZ) := AddMonoidHom.mk' (fun a => (frac m).comp (AddMonoidHom.mulLeft a)) (fun a b => by
    ext c; simp [add_mul])
  have hF : ∀ a b, F a b = frac m (a * b) := fun a b => rfl
  refine ⟨(AddEquiv.ofBijective F ⟨?_, ?_⟩).symm⟩
  · rw [injective_iff_map_eq_zero]
    intro a ha
    have := DFunLike.congr_fun ha 1
    rw [hF, mul_one, AddMonoidHom.zero_apply] at this
    exact (injective_iff_map_eq_zero _).mp (frac_injective m) a this
  · intro χ
    obtain ⟨a, ha⟩ := exists_frac m (χ 1) (by rw [← map_nsmul, nsmul_eq_mul, mul_one, ZMod.natCast_self, map_zero])
    refine ⟨a, ?_⟩
    ext b
    obtain ⟨k, rfl⟩ := ZMod.intCast_surjective b
    rw [hF]
    have h1 : a * (k : ZMod m) = k • a := by rw [zsmul_eq_mul, mul_comm]
    have h2 : (k : ZMod m) = k • (1 : ZMod m) := by rw [zsmul_eq_mul, mul_one]
    rw [h1, map_zsmul, ha, ← map_zsmul, ← h2]

/-- A finite abelian group is isomorphic to its group of characters. -/
theorem dual_equiv (X : Type*) [AddCommGroup X] [Finite X] : Nonempty ((X →+ QZ) ≃+ X) := by
  classical
  obtain ⟨ι, _, m, hm, ⟨e⟩⟩ := AddCommGroup.equiv_directSum_zmod_of_finite' X
  have : ∀ i, NeZero (m i) := fun i => ⟨by have := hm i; omega⟩
  let e' : X ≃+ ∀ i, ZMod (m i) := e.trans (DirectSum.addEquivProd _)
  have E := fun i => (dual_zmod (m i)).some
  exact ⟨(e'.addMonoidHomCongrLeft.trans (Pi.addMonoidHomAddEquiv (fun i => ZMod (m i)) QZ)).trans ((AddEquiv.piCongrRight E).trans e'.symm)⟩

end FiniteDuality

end PC4933
