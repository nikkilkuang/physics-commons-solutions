import CompX

/-!
# The isomorphism `Φ` of Theorem B(3) is symmetric

Written by reviewer R14.  A homomorphism `Φ : S → S^⋆` with `Φ(x)(p) = ⟨p, x⟩_a` for all planons `p` is automatically symmetric: `Φ(x)(y) = Φ(y)(x)` (`symm_of_ext`).
So if it is bijective, then for every `N ≥ 1` the group `S / (t ^ N - 1) S` is a compactification along `t ^ N` whose anyons all come from point-like sectors (`compactification_of_ext`), and all
hypotheses of Proposition 13(3) hold with `K = 1`.  For planon-modular Pauli codes with `L = L^⊥` such a `Φ` exists by Proposition 12 of `solution.md`, which is not formalized.
-/

open Module PC4933
noncomputable section
namespace SymmExt

universe v
variable {T : Type*} {S : Type v} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] {P : PTheory T S}

theorem exists_pow_planon (hP : P.PlanonModular) (t : T) : ∃ j : ℕ, 0 < j ∧ ∀ x : S, tr (t ^ j) • x - x ∈ ⨆ a, P.planonModule a := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have := P.fg
  let D := P.coreData hP
  have hW : Finite P.W₁ := D.finite_W (D.finite_D P.n_pos P.n_smul)
  obtain ⟨j, hj, h⟩ := CoreData.exists_pow_trivial t P.W₁
  refine ⟨j, hj, fun x => ?_⟩
  have h1 := h (Submodule.mkQ _ x)
  rwa [← map_smul, ← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h1

/-- a local functional that vanishes on all planons is zero -/
theorem local_unique (hP : P.PlanonModular) {t : T} {φ : S →+ QZ} (hφ : IsLocal t φ) (h : ∀ a, ∀ p ∈ P.planonModule a, φ p = 0) : φ = 0 := by
  obtain ⟨j, hj, hj'⟩ := exists_pow_planon hP t
  have h0 : ∀ y ∈ ⨆ a, P.planonModule a, φ y = 0 := by
    intro y hy
    induction hy using Submodule.iSup_induction' with
    | mem a x hx => exact h a x hx
    | zero => exact map_zero _
    | add x y _ _ hx hy => rw [map_add, hx, hy, add_zero]
  have h1 : ∀ (k : ℕ) (x : S), φ (tr (t ^ (j * k)) • x) = φ x := by
    intro k x
    induction k with
    | zero => rw [mul_zero, pow_zero, tr_one_smul]
    | succ k ih =>
      have h2 := h0 _ (hj' (tr (t ^ (j * k)) • x))
      rw [map_sub, ← tr_mul_smul, ← pow_add, sub_eq_zero] at h2
      have e : j * (k + 1) = j + j * k := by ring
      rw [e, h2, ih]
  ext x
  by_contra hne
  have h4 : Set.range (fun k : ℕ => ((j * k : ℕ) : ℤ)) ⊆ {k : ℤ | φ (tr (t ^ k) • x) ≠ 0} := by
    rintro _ ⟨k, rfl⟩
    simp only [Set.mem_ofPred_eq, zpow_natCast]
    rw [h1]; exact hne
  have h5 : (Set.range (fun k : ℕ => ((j * k : ℕ) : ℤ))).Infinite := Set.infinite_range_of_injective (fun a b hab => by
    have h6 : j * a = j * b := by exact_mod_cast hab
    exact Nat.eq_of_mul_eq_mul_left hj h6)
  exact h5 ((hφ x).subset h4)

theorem symm_of_ext (hP : P.PlanonModular) {t : T} (ht : ∀ a : P.Orientation, P.eta t ∉ a.1) (Φ : S →+ S →+ QZ) (loc : ∀ x, IsLocal t (Φ x))
    (inv : ∀ (g : T) (x y : S), Φ (tr g • x) (tr g • y) = Φ x y)
    (ext : ∀ (a : P.Orientation) (p : P.planonModule a) (x : S), Φ x p = frac P.n (P.pair a p x)) (x y : S) : Φ x y = Φ y x := by
  -- for a planon `p`, `Φ p` is the braiding with `p`
  have h1 : ∀ (a : P.Orientation) (p : P.planonModule a) (x : S), Φ p x = frac P.n (P.pair a p x) := by
    intro a p x
    have h2 : Φ (p : S) - (frac P.n).comp (P.pair a p) = 0 := by
      refine local_unique hP (t := t) ?_ ?_
      · intro y
        refine ((loc p y).union (PTheory.isLocal_pair (ht a) p y)).subset fun k hk => ?_
        by_contra h
        simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at h
        refine hk ?_
        rw [AddMonoidHom.sub_apply, h.1, AddMonoidHom.comp_apply, h.2, map_zero, sub_zero]
      · intro b p' hp'
        rw [AddMonoidHom.sub_apply, AddMonoidHom.comp_apply, sub_eq_zero]
        refine (ext b ⟨p', hp'⟩ (p : S)).trans (congrArg _ ?_)
        by_cases hb : b = a
        · subst hb; exact P.pair_symm b ⟨p', hp'⟩ p
        · have e1 : P.pair b ⟨p', hp'⟩ (p : S) = 0 := ((P.coreData hP).mem_Sa_iff a _).mp p.2 b hb ⟨p', hp'⟩
          have e2 : P.pair a p p' = 0 := ((P.coreData hP).mem_Sa_iff b _).mp hp' a (Ne.symm hb) p
          rw [e1, e2]
    have h4 := DFunLike.congr_fun h2 x
    rw [AddMonoidHom.sub_apply, AddMonoidHom.zero_apply, sub_eq_zero] at h4
    exact h4
  have h5 : Φ x - Φ.flip x = 0 := by
    refine local_unique hP (t := t) ?_ ?_
    · intro y
      have h6 : ∀ k : ℤ, Φ.flip x (tr (t ^ k) • y) = Φ y (tr (t ^ (-k)) • x) := by
        intro k
        rw [AddMonoidHom.flip_apply, ← inv (t ^ (-k)), ← tr_mul_smul, ← zpow_add, neg_add_cancel, zpow_zero, tr_one_smul]
      have h7 : {k : ℤ | Φ.flip x (tr (t ^ k) • y) ≠ 0}.Finite := by
        refine ((loc y x).preimage (f := fun k : ℤ => -k) (fun a _ b _ hab => neg_injective hab)).subset fun k hk => ?_
        simp only [Set.mem_preimage, Set.mem_ofPred_eq] at hk ⊢
        rwa [h6] at hk
      refine ((loc x y).union h7).subset fun k hk => ?_
      by_contra h
      simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at h
      exact hk (by rw [AddMonoidHom.sub_apply, h.1, h.2, sub_zero])
    · intro a p hp
      rw [AddMonoidHom.sub_apply, AddMonoidHom.flip_apply, sub_eq_zero]
      exact (ext a ⟨p, hp⟩ x).trans (h1 a ⟨p, hp⟩ x).symm
  have h8 := DFunLike.congr_fun h5 y
  rwa [AddMonoidHom.sub_apply, AddMonoidHom.zero_apply, AddMonoidHom.flip_apply, sub_eq_zero] at h8

/-- bijective `Φ` of Theorem B(3) ⇒ a compactification along `t ^ N` for every `N ≥ 1`, all of whose anyons come from point-like sectors -/
theorem compactification_of_ext (hP : P.PlanonModular) {t : T} (ht : ∀ a : P.Orientation, P.eta t ∉ a.1) (Φ : S →+ S →+ QZ) (loc : ∀ x, IsLocal t (Φ x))
    (inv : ∀ (g : T) (x y : S), Φ (tr g • x) (tr g • y) = Φ x y)
    (ext : ∀ (a : P.Orientation) (p : P.planonModule a) (x : S), Φ x p = frac P.n (P.pair a p x))
    (surj : ∀ φ : S →+ QZ, IsLocal t φ → ∃ x, Φ x = φ) {N : ℕ} (hN : 0 < N) :
    ∃ (A : Type v) (_ : AddCommGroup A) (κ : P.AbelianCompactification t N A), Function.Surjective κ.ι := by
  have hs := symm_of_ext hP ht Φ loc inv ext
  have inj : ∀ x, Φ x = 0 → x = 0 := fun x hx => (P.coreData hP).modular x fun a p => by
    have h := ext a p x
    rw [hx, AddMonoidHom.zero_apply] at h
    exact (injective_iff_map_eq_zero _).mp (frac_injective P.n) _ h.symm
  let κ : P.AbelianCompactification t N (CompX.Per S (t ^ N)) := CompX.ofForm Φ hs inv P t N
    (fun x => by have h := (loc x).zpow (j := N) (by exact_mod_cast hN.ne'); rwa [zpow_natCast] at h)
    (fun φ hφ => surj φ (hφ.of_pow hN)) inj (fun a => (P.coreData hP).tv_pow a t (ht a) N hN)
    (fun a p x => (hs _ _).trans (ext a p x))
  refine ⟨CompX.Per S (t ^ N), inferInstance, κ, ?_⟩
  exact Submodule.mkQ_surjective (LinearMap.range (CompX.dif (t ^ N) : S →ₗ[MonoidAlgebra ℤ T] S))

end SymmExt
#print axioms SymmExt.symm_of_ext
#print axioms SymmExt.compactification_of_ext
