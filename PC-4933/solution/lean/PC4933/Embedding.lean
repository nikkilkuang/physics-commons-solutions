import PC4933.Presented

/-!
# The local functionals on a finitely generated module are the kernel of a map between lattice modules
-/

open Module

noncomputable section

namespace PC4933

variable {T : Type*} [CommGroup T] {N : Type*} [AddCommGroup N] [Module (MonoidAlgebra ℤ T) N]

section Eval

variable {I : Type*} [Fintype I]

/-- the functional on `R^I`, `R = ℤT`, defined by `x ∈ Lat T (I → ℚ/ℤ)`: it maps `g e_k` to `x(g)(k)` -/
def ev (x : Lat T (I → QZ)) : (I → MonoidAlgebra ℤ T) →+ QZ where
  toFun r := ∑ k, (conj T (r k) • x) 1 k
  map_zero' := Finset.sum_eq_zero fun k _ => by rw [Pi.zero_apply, map_zero, zero_smul]; rfl
  map_add' r s := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun k _ => by rw [Pi.add_apply, map_add, add_smul]; rfl

theorem ev_apply (x : Lat T (I → QZ)) (r : I → MonoidAlgebra ℤ T) : ev x r = ∑ k, (conj T (r k) • x) 1 k := rfl

/-- the values of `ev x` on the translates of `r` -/
theorem ev_smul (x : Lat T (I → QZ)) (g : T) (r : I → MonoidAlgebra ℤ T) : ev x (tr g • r) = ∑ k, (conj T (r k) • x) g k := by
  rw [ev_apply]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Pi.smul_apply, smul_eq_mul, map_mul, conj_tr, mul_smul, Lat.tr_smul_apply, inv_inv, mul_one]

theorem ev_local (x : Lat T (I → QZ)) (r : I → MonoidAlgebra ℤ T) : {g : T | ev x (tr g • r) ≠ 0}.Finite := by
  refine (Set.finite_iUnion fun k : I => (conj T (r k) • x).finite_support).subset fun g hg => ?_
  by_contra hne
  apply hg
  rw [ev_smul]
  refine Finset.sum_eq_zero fun k _ => ?_
  have : (conj T (r k) • x) g = 0 := by
    by_contra h
    exact hne (Set.mem_iUnion.mpr ⟨k, h⟩)
  rw [this]; rfl

end Eval

/-- the syndrome map: a local functional on `N`, evaluated on the translates of generators of `N` -/
def syn {n : ℕ} (l : Fin n → N) : LocDual T N →ₗ[MonoidAlgebra ℤ T] Lat T (Fin n → QZ) :=
  linOfTr (AddMonoidHom.mk' (fun ξ => (Finsupp.ofSupportFinite (fun g k => (ξ : Dual N) (tr g • l k)) (by
      refine (Set.finite_iUnion fun k : Fin n => ξ.2 (l k)).subset fun g hg => ?_
      by_contra hne
      apply hg
      funext k
      by_contra h
      exact hne (Set.mem_iUnion.mpr ⟨k, h⟩)) : T →₀ (Fin n → QZ))) (fun ξ ξ' => Finsupp.ext fun g => rfl))
    (fun g ξ => Lat.ext fun h => by
      rw [Lat.tr_smul_apply]
      funext k
      change (tr g • (ξ : Dual N)) (tr h • l k) = (ξ : Dual N) (tr (g⁻¹ * h) • l k)
      rw [Dual.tr_smul_apply, tr_mul_smul])

theorem syn_apply {n : ℕ} (l : Fin n → N) (ξ : LocDual T N) (g : T) (k : Fin n) : syn l ξ g k = (ξ : Dual N) (tr g • l k) := rfl

/-- `ev (syn ξ) = ξ ∘ (r ↦ ∑ r_k l_k)` -/
theorem ev_syn {n : ℕ} (l : Fin n → N) (ξ : LocDual T N) (r : Fin n → MonoidAlgebra ℤ T) : ev (syn l ξ) r = (ξ : Dual N) (∑ k, r k • l k) := by
  rw [ev_apply, map_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  induction r k using MonoidAlgebra.induction_on with
  | of g =>
    change (conj T (tr g) • syn l ξ) 1 k = (ξ : Dual N) (tr g • l k)
    rw [conj_tr, Lat.tr_smul_apply, inv_inv, mul_one, syn_apply]
  | add r s hr hs => rw [map_add, add_smul, add_smul, map_add, ← hr, ← hs]; rfl
  | smul z r hr =>
    have h1 : conj T (z • r) = z • conj T r := map_zsmul (conj T) z r
    rw [h1, smul_assoc, smul_assoc, map_zsmul, ← hr]; rfl

theorem syn_injective {n : ℕ} (l : Fin n → N) (hl : Submodule.span (MonoidAlgebra ℤ T) (Set.range l) = ⊤) : Function.Injective (syn (T := T) l) := by
  refine (injective_iff_map_eq_zero _).mpr fun ξ hξ => Subtype.ext (Dual.ext fun y => ?_)
  obtain ⟨r, rfl⟩ := (Submodule.mem_span_range_iff_exists_fun _).mp (hl ▸ Submodule.mem_top : y ∈ Submodule.span (MonoidAlgebra ℤ T) (Set.range l))
  rw [← ev_syn, hξ]
  change ev 0 r = 0
  rw [ev_apply]
  exact Finset.sum_eq_zero fun k _ => by rw [smul_zero]; rfl

/-- the relations among the generators, as a map of lattice modules -/
def rel {n m : ℕ} (c : Fin m → Fin n → MonoidAlgebra ℤ T) : Lat T (Fin n → QZ) →ₗ[MonoidAlgebra ℤ T] Lat T (Fin m → QZ) :=
  linOfTr (AddMonoidHom.mk' (fun x => (Finsupp.ofSupportFinite (fun g i => ev x (tr g • c i)) (by
      refine (Set.finite_iUnion fun i : Fin m => ev_local x (c i)).subset fun g hg => ?_
      by_contra hne
      apply hg
      funext i
      by_contra h
      exact hne (Set.mem_iUnion.mpr ⟨i, h⟩)) : T →₀ (Fin m → QZ))) (fun x y => Finsupp.ext fun g => by
        funext i
        change ev (x + y) (tr g • c i) = ev x (tr g • c i) + ev y (tr g • c i)
        rw [ev_smul, ev_smul, ev_smul, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun k _ => by rw [smul_add]; rfl))
    (fun g x => Lat.ext fun h => by
      rw [Lat.tr_smul_apply]
      funext i
      change ev (tr g • x) (tr h • c i) = ev x (tr (g⁻¹ * h) • c i)
      rw [ev_smul, ev_smul]
      exact Finset.sum_congr rfl fun k _ => by rw [← tr_smul_comm, Lat.tr_smul_apply])

theorem rel_apply {n m : ℕ} (c : Fin m → Fin n → MonoidAlgebra ℤ T) (x : Lat T (Fin n → QZ)) (g : T) (i : Fin m) :
    rel c x g i = ev x (tr g • c i) := rfl

variable [Module.Finite (MonoidAlgebra ℤ T) N] [IsNoetherianRing (MonoidAlgebra ℤ T)]

/-- **The local functionals on a finitely generated module are the kernel of a map between lattice modules.** -/
theorem exists_presentation : ∃ (n m : ℕ) (i : LocDual T N →ₗ[MonoidAlgebra ℤ T] Lat T (Fin n → QZ))
    (d : Lat T (Fin n → QZ) →ₗ[MonoidAlgebra ℤ T] Lat T (Fin m → QZ)), Function.Injective i ∧ (∀ x, d x = 0 → ∃ z, i z = x) ∧ ∀ z, d (i z) = 0 := by
  obtain ⟨n, l, hl⟩ := Module.Finite.exists_fin (R := MonoidAlgebra ℤ T) (M := N)
  -- the relations between the generators
  let p : (Fin n → MonoidAlgebra ℤ T) →ₗ[MonoidAlgebra ℤ T] N := Fintype.linearCombination (MonoidAlgebra ℤ T) l
  have hp : ∀ r, p r = ∑ k, r k • l k := fun r => Fintype.linearCombination_apply _ _ _
  have hpsurj : Function.Surjective p := fun y => by
    obtain ⟨r, hr⟩ := (Submodule.mem_span_range_iff_exists_fun _).mp (hl ▸ Submodule.mem_top : y ∈ Submodule.span (MonoidAlgebra ℤ T) (Set.range l))
    exact ⟨r, (hp r).trans hr⟩
  obtain ⟨m, c, hc⟩ := Submodule.fg_iff_exists_fin_generating_family.mp (IsNoetherian.noetherian (LinearMap.ker p))
  refine ⟨n, m, syn l, rel c, syn_injective l hl, fun x hx => ?_, fun ξ => ?_⟩
  · -- `ev x` vanishes on the relations
    have h1 : ∀ r ∈ LinearMap.ker p, ∀ g : T, ev x (tr g • r) = 0 := by
      intro r hr
      rw [← hc] at hr
      have h2 : ∀ s : MonoidAlgebra ℤ T, ∀ i, ev x (s • c i) = 0 := by
        intro s i
        induction s using MonoidAlgebra.induction_on with
        | of g =>
          have h3 : rel c x g i = 0 := by rw [hx]; rfl
          exact h3
        | add r s hr hs => rw [add_smul, map_add, hr, hs, add_zero]
        | smul z r hr => rw [smul_assoc, map_zsmul, hr, smul_zero]
      obtain ⟨s, rfl⟩ := (Submodule.mem_span_range_iff_exists_fun _).mp hr
      intro g
      rw [Finset.smul_sum, map_sum]
      exact Finset.sum_eq_zero fun i _ => by rw [← mul_smul]; exact h2 _ _
    obtain ⟨ξ, hξ⟩ := exists_lift p.toAddMonoidHom (ev x) (fun r hr => by
      have := h1 r hr 1
      rwa [tr_one_smul] at this)
    have hξ' : ∀ r, ξ (p r) = ev x r := hξ
    refine ⟨⟨ξ, fun y => ?_⟩, Lat.ext fun g => ?_⟩
    · obtain ⟨r, rfl⟩ := hpsurj y
      refine (ev_local x r).subset fun g hg => ?_
      change ev x (tr g • r) ≠ 0
      rw [← hξ', map_smul]; exact hg
    · funext k
      change ξ (tr g • l k) = x g k
      have h2 : l k = p (Pi.single k 1) := by
        rw [hp, Finset.sum_eq_single k]
        · rw [Pi.single_eq_same, one_smul]
        · intro b _ hb; rw [Pi.single_eq_of_ne hb, zero_smul]
        · intro h; exact absurd (Finset.mem_univ k) h
      rw [h2, ← map_smul, hξ', ev_smul, Finset.sum_eq_single k]
      · rw [Pi.single_eq_same, map_one, one_smul]
      · intro b _ hb; rw [Pi.single_eq_of_ne hb, map_zero, zero_smul]; rfl
      · intro h; exact absurd (Finset.mem_univ k) h
  · refine Lat.ext fun g => ?_
    funext i
    rw [rel_apply, ev_syn, ← hp, map_smul]
    have : p (c i) = 0 := by
      have : c i ∈ LinearMap.ker p := hc ▸ Submodule.subset_span ⟨i, rfl⟩
      exact this
    rw [this, smul_zero, map_zero]; rfl

end PC4933
