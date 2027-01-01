import PC4933.Compact

/-!
# Proposition 13 in the literal form of the text

Written by reviewer R14 for the first version of the proposition (abelian anyons), adapted to the general version by the author of the package.  What is closer to the text than in `PC4933/Compact.lean`:
* the conclusion is `W₁ = W₁^⊥`, where `δ` is given by (8.2) with `g = w ^ m`, together with `C ≅ Hom(W₁, ℚ/ℤ)`;
* `w` acts trivially on the quotient `D = Q / π(Σ S_a)`;
* for abelian anyons (`Lit`): the anyons form a finite group; `ker ι = (w ^ m - 1) S` as an equality of subgroups; nondegenerate means that `A → Hom(A, ℚ/ℤ)` is injective; the braiding with the
  images is a finite sum over `|k| ≤ K` for all large `K`; `τ` acts trivially on the quotient `A / ι(S)`; in part 3 the bound is `|A| ≤ K |S / (t ^ N - 1) S|`.
`all_arrays`: under the hypotheses of part 1, but without a condition on `D`, every `w`-periodic array of planons, neutral or not, that no point-like sector detects is trivial.
-/

open Module PC4933

noncomputable section

namespace Lit13

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] {P : PTheory T S} {w : T} {m : ℕ}

/-- `D = Q / π(Σ S_a)` -/
abbrev DD (P : PTheory T S) := P.Q ⧸ Submodule.map P.π (⨆ a, P.planonModule a)

theorem hD_of (h : ∀ z : DD P, tr w • z = z) (q : P.Q) : ∃ p ∈ ⨆ a, P.planonModule a, P.π p = tr w • q - q := by
  have h2 := h (Submodule.mkQ _ q)
  rw [← map_smul, ← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h2
  obtain ⟨p, hp, hpq⟩ := h2
  exact ⟨p, hp, hpq⟩

theorem transverse_pow (hP : P.PlanonModular) (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1) (hm : 0 < m) (a : P.Orientation) : P.eta (w ^ m) ∉ a.1 :=
  (P.coreData hP).tv_pow a w (hw a) m hm

section General

variable {X : Type*} (κ : P.Compactification w m X)

/-- the phase of a sum of planons with `M · x` -/
theorem e_sum [Fintype P.Orientation] (p : ∀ a, P.planonModule a) (x : S) (M : X) :
    κ.e (κ.fuse M x) (∑ a, (p a : S)) = κ.e M (∑ a, (p a : S)) + frac P.n (∑ a, ∑ᶠ k : ℤ, P.pair a (tr ((w ^ m) ^ k) • p a) x) := by
  rw [map_sum, map_sum, map_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun a _ => κ.e_fuse a (p a) x M

/-- the argument for part 1: an array with sum `Σ_j w ^ j c` of one turn that no point-like sector detects -/
theorem trivial_of_undetected [Fintype P.Orientation] (hn : P.n ∣ m) (hU : ∀ M : X, ∃ (M₀ : X) (z : S), κ.τ M₀ = M₀ ∧ κ.fuse M₀ z = M) (p : ∀ a, P.planonModule a) {c : S}
    (hc : ∑ j ∈ Finset.range m, tr (w ^ j) • c = ∑ a, (p a : S)) (h : ∀ x : S, ∑ a, ∑ᶠ k : ℤ, P.pair a (tr ((w ^ m) ^ k) • p a) x = 0) :
    ∃ y, ∑ a, (p a : S) = tr (w ^ m) • y - y := by
  refine κ.detect _ fun M => ?_
  obtain ⟨M₀, z, hM, rfl⟩ := hU M
  rw [e_sum, h, map_zero, add_zero, ← hc]
  exact κ.e_periodic hM hn c

/-- `W₁ = W₁^⊥`: with `g = w ^ m` in (8.2), `δ(q, π(x)) = Σ_a Σ_k ⟨g ^ k p_a, x⟩_a` for the planons `p_a` with `π_a(p_a) = (g - 1) q_a`.  A class `q` is orthogonal to `W₁` iff `q ∈ π(S)`. -/
theorem perp [Nonempty X] (hP : P.PlanonModular) [Fintype P.Orientation] (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1)
    (hD : ∀ q : P.Q, ∃ p ∈ ⨆ a, P.planonModule a, P.π p = tr w • q - q) (hm : 0 < m) (hn : P.n ∣ m)
    (hU : ∀ M : X, ∃ (M₀ : X) (z : S), κ.τ M₀ = M₀ ∧ κ.fuse M₀ z = M)
    (q : P.Q) (p : ∀ a, P.planonModule a) (hp : ∀ a, (P.K a).mkQ (p a : S) = tr (w ^ m) • q a - q a) :
    (∀ x : S, ∑ a, ∑ᶠ k : ℤ, P.pair a (tr ((w ^ m) ^ k) • p a) x = 0) ↔ q ∈ LinearMap.range P.π := by
  classical
  let D := P.coreData hP
  have hW := transverse_pow hP hw hm
  have h1 : P.π (∑ a, (p a : S)) = tr (w ^ m) • q - q := by
    funext b
    change (P.K b).mkQ (∑ a, (p a : S)) = tr (w ^ m) • q b - q b
    rw [map_sum, ← hp b]
    refine Finset.sum_eq_single b (fun a _ hab => ?_) (fun h => absurd (Finset.mem_univ b) h)
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact (D.mem_Sa_iff a _).mp (p a).2 b hab.symm
  obtain ⟨c, -, hc⟩ := hD q
  have h2 : ∑ j ∈ Finset.range m, tr (w ^ j) • c = ∑ a, (p a : S) := by
    refine PTheory.π_injective hP ?_
    rw [h1, map_sum, ← PTheory.sum_tr w m q]
    exact Finset.sum_congr rfl fun j _ => by rw [map_smul, hc]
  constructor
  · intro h
    obtain ⟨y, hy⟩ := trivial_of_undetected κ hn hU p h2 h
    refine ⟨y, (sub_eq_zero.mp (PTheory.eq_zero_of_tr_Q hW ?_)).symm⟩
    rw [smul_sub, sub_sub_sub_comm, ← h1, hy, map_sub, map_smul, sub_self]
  · rintro ⟨s, rfl⟩ x
    have h4 : ∑ a, (p a : S) = tr (w ^ m) • s - s := PTheory.π_injective hP (by rw [h1, map_sub, map_smul])
    have h5 : ∀ M, κ.e M (∑ a, (p a : S)) = 0 := fun M => by rw [h4, map_sub, κ.e_per, sub_self]
    refine (injective_iff_map_eq_zero _).mp (frac_injective P.n) _ ?_
    have h6 := e_sum κ p x (Classical.arbitrary X)
    rwa [h5, h5, zero_add, eq_comm] at h6

/-- the planons `p_a` in `perp` exist for every `q`, because `w` acts trivially on `D` -/
theorem exists_planons (hP : P.PlanonModular) [Fintype P.Orientation] (hD : ∀ q : P.Q, ∃ p ∈ ⨆ a, P.planonModule a, P.π p = tr w • q - q) (m : ℕ) (q : P.Q) :
    ∃ p : ∀ a, P.planonModule a, ∀ a, (P.K a).mkQ (p a : S) = tr (w ^ m) • q a - q a := by
  classical
  let D := P.coreData hP
  obtain ⟨c, hc, hcq⟩ := hD q
  have h1 : ∑ j ∈ Finset.range m, tr (w ^ j) • c ∈ ⨆ a, D.Sa a := Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ hc
  rw [← D.range_sum] at h1
  obtain ⟨p, hp⟩ := h1
  refine ⟨p, fun b => ?_⟩
  have h2 : P.π (∑ a, (p a : S)) = tr (w ^ m) • q - q := by
    rw [← D.sum_apply, hp, map_sum, ← PTheory.sum_tr w m q]
    exact Finset.sum_congr rfl fun j _ => by rw [map_smul, hcq]
  have h3 := congrFun h2 b
  change (P.K b).mkQ (∑ a, (p a : S)) = tr (w ^ m) • q b - q b at h3
  rw [← h3, map_sum]
  symm
  refine Finset.sum_eq_single b (fun a _ hab => ?_) (fun h => absurd (Finset.mem_univ b) h)
  rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
  exact (D.mem_Sa_iff a _).mp (p a).2 b hab.symm

/-- Proposition 13(1), with `W₁ = W₁^⊥`: for every `q ∈ Q` there are planons `p_a` with `π_a(p_a) = (w ^ m - 1) q_a`, and `δ(q, π(x)) = 0` for all `x` iff `q ∈ π(S)`. -/
theorem part1 [Nonempty X] (hP : P.PlanonModular) [Fintype P.Orientation] (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1)
    (hD : ∀ z : DD P, tr w • z = z) (hm : 0 < m) (hn : P.n ∣ m) (hU : ∀ M : X, ∃ (M₀ : X) (z : S), κ.τ M₀ = M₀ ∧ κ.fuse M₀ z = M) :
    (∀ q : P.Q, ∃ p : ∀ a, P.planonModule a, ∀ a, (P.K a).mkQ (p a : S) = tr (w ^ m) • q a - q a) ∧
    (∀ (q : P.Q) (p : ∀ a, P.planonModule a), (∀ a, (P.K a).mkQ (p a : S) = tr (w ^ m) • q a - q a) →
      ((∀ x : S, ∑ a, ∑ᶠ k : ℤ, P.pair a (tr ((w ^ m) ^ k) • p a) x = 0) ↔ q ∈ LinearMap.range P.π)) ∧
    Nonempty (P.C ≃+ (P.W₁ →+ QZ)) :=
  ⟨exists_planons hP (hD_of hD) m, perp κ hP hw (hD_of hD) hm hn hU, (PTheory.constraint_group_dual_of_compactification hP hw (hD_of hD) hm hn κ hU).2.2.2.1⟩

/-- Under the hypotheses of part 1, without the condition that `w` acts trivially on `D`: every `w`-periodic array of planons `w ^ k p_a`, neutral or not, that no point-like sector detects is
trivial, `Σ_a p_a = (w - 1) s`.  (The sum over the array is written as a sum over `k = m k' + j`, `0 ≤ j < m`.) -/
theorem all_arrays (hP : P.PlanonModular) [Fintype P.Orientation] (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1) (hm : 0 < m) (hn : P.n ∣ m)
    (hU : ∀ M : X, ∃ (M₀ : X) (z : S), κ.τ M₀ = M₀ ∧ κ.fuse M₀ z = M) (p : ∀ a, P.planonModule a)
    (h : ∀ x : S, ∑ a, ∑ᶠ k : ℤ, P.pair a (tr ((w ^ m) ^ k) • ∑ j ∈ Finset.range m, tr (w ^ j) • p a) x = 0) : ∃ s, ∑ a, (p a : S) = tr w • s - s := by
  have hW := transverse_pow hP hw hm
  have h0 : ∑ j ∈ Finset.range m, tr (w ^ j) • ∑ a, (p a : S) = ∑ a, ((∑ j ∈ Finset.range m, tr (w ^ j) • p a : P.planonModule a) : S) := by
    simp only [Finset.smul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun a _ => by rw [Submodule.coe_sum]; rfl
  obtain ⟨y, hy⟩ := trivial_of_undetected κ hn hU (fun a => ∑ j ∈ Finset.range m, tr (w ^ j) • p a) h0 h
  rw [← h0] at hy
  refine ⟨y, sub_eq_zero.mp (PTheory.eq_zero_of_tr hP hW ?_)⟩
  -- `(w ^ m - 1) p = (w - 1) Σ_j w ^ j p = (w - 1)(w ^ m - 1) y`
  generalize ∑ a, (p a : S) = c at hy ⊢
  have h5 : tr (w ^ m) • c - c = tr w • (∑ j ∈ Finset.range m, tr (w ^ j) • c) - ∑ j ∈ Finset.range m, tr (w ^ j) • c := by
    rw [← PTheory.sum_tr w m c, Finset.smul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun j _ => by rw [smul_sub, smul_comm]
  have h6 : tr (w ^ m) • c - c = tr (w ^ m) • (tr w • y - y) - (tr w • y - y) := by
    rw [h5, hy, smul_sub, smul_sub, smul_comm (tr w) (tr (w ^ m)) y]; abel
  rw [smul_sub, sub_sub_sub_comm, h6, sub_self]

end General

/-! ### abelian anyons -/

/-- `y ↦ g y - y` -/
def dif (g : T) : S →ₗ[MonoidAlgebra ℤ T] S where
  toFun y := tr g • y - y
  map_add' x y := by rw [smul_add]; abel
  map_smul' r y := by rw [RingHom.id_apply, smul_sub, smul_comm]

/-- (8.8), literally -/
structure Lit (P : PTheory T S) (w : T) (m : ℕ) (A : Type*) [AddCommGroup A] where
  fin : Finite A
  B : A →+ A →+ QZ
  symm : ∀ a b, B a b = B b a
  nondeg : Function.Injective B
  τ : A ≃+ A
  pres : ∀ a b, B (τ a) (τ b) = B a b
  τm : ∀ a, (⇑τ)^[m] a = a
  ι : S →+ A
  ιw : ∀ x, ι (tr w • x) = τ (ι x)
  ker : ι.ker = (LinearMap.range (dif (w ^ m) : S →ₗ[MonoidAlgebra ℤ T] S)).toAddSubgroup
  braid : ∀ (a : P.Orientation) (p : P.planonModule a) (x : S), ∃ K₀ : ℕ, ∀ K : ℕ, K₀ ≤ K →
    B (ι p) (ι x) = frac P.n (∑ k ∈ Finset.Icc (-(K : ℤ)) K, P.pair a (tr (w ^ ((m : ℤ) * k)) • p) x)

variable {A : Type*} [AddCommGroup A]

/-- the literal structure gives the one of the package -/
def Lit.toC (L : Lit P w m A) (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1) (hm : 0 < m) : P.AbelianCompactification w m A where
  B := L.B
  symm := L.symm
  nondeg a h := (injective_iff_map_eq_zero L.B).mp L.nondeg a (AddMonoidHom.ext h)
  τ := L.τ
  τ_B := L.pres
  τ_pow := L.τm
  ι := L.ι
  ι_tr := L.ιw
  ι_ker x := by
    rw [← AddMonoidHom.mem_ker, L.ker]
    exact ⟨fun ⟨y, hy⟩ => ⟨y, hy.symm⟩, fun ⟨y, hy⟩ => ⟨y, hy.symm⟩⟩
  ι_B a p x := by
    have hW : P.eta (w ^ m) ∉ a.1 := by
      intro h
      rw [P.eta_pow] at h
      exact hw a ((Submodule.smul_mem_iff _ (by exact_mod_cast hm.ne')).mp h)
    obtain ⟨K₀, hK₀⟩ := L.braid a p x
    -- the support of the summand is finite
    have hfin : {k : ℤ | P.pair a (tr ((w ^ m) ^ k) • p) x ≠ 0}.Finite := by
      have h1 := (PTheory.isLocal_pair (P := P) hW p x).preimage (f := fun k : ℤ => -k) (fun a _ b _ hab => neg_injective hab)
      refine h1.subset fun k hk => ?_
      simp only [Set.mem_preimage, Set.mem_ofPred_eq] at hk ⊢
      rwa [PTheory.pair_move, ← zpow_neg] at hk
    obtain ⟨u, hu⟩ := hfin.bddAbove
    obtain ⟨l, hl⟩ := hfin.bddBelow
    let K : ℕ := max K₀ (max u.natAbs l.natAbs)
    rw [hK₀ K (le_max_left _ _)]
    congr 1
    have h2 : ∀ k : ℤ, P.pair a (tr (w ^ ((m : ℤ) * k)) • p) x = P.pair a (tr ((w ^ m) ^ k) • p) x := fun k => by rw [zpow_mul, zpow_natCast]
    rw [Finset.sum_congr rfl fun k _ => h2 k]
    refine (finsum_eq_sum_of_support_subset _ fun k hk => ?_).symm
    have hu' := hu hk
    have hl' := hl hk
    have e1 : u.natAbs ≤ K := (le_max_left _ _).trans (le_max_right _ _)
    have e2 : l.natAbs ≤ K := (le_max_right _ _).trans (le_max_right _ _)
    rw [Finset.coe_Icc, Set.mem_Icc]
    constructor <;> omega

/-- Proposition 13(2) with 13(1): `τ` acts trivially on the quotient `A / ι(S)`. -/
theorem part2 (hP : P.PlanonModular) (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1)
    (hD : ∀ z : DD P, tr w • z = z) (hm : 0 < m) (hn : P.n ∣ m) (L : Lit P w m A)
    (hU : ∀ z : A ⧸ L.ι.range, ∀ M : A, QuotientAddGroup.mk M = z → (QuotientAddGroup.mk (L.τ M) : A ⧸ L.ι.range) = z) :
    Nonempty (P.C ≃+ (P.W₁ →+ QZ)) := by
  refine (PTheory.constraint_group_dual_of_abelian hP hw (hD_of hD) hm hn (L.toC hw hm) fun M => ?_).2.2.2.1
  have h := hU _ M rfl
  rw [QuotientAddGroup.eq_iff_sub_mem] at h
  obtain ⟨y, hy⟩ := h
  exact ⟨y, hy.symm⟩

/-- the bound `|A| ≤ K |S/(w^m-1)S|` of the text is the bound of the package -/
theorem index_le (L : Lit P w m A) {K : ℕ}
    (h : Nat.card A ≤ K * Nat.card (S ⧸ LinearMap.range (dif (w ^ m) : S →ₗ[MonoidAlgebra ℤ T] S))) :
    L.ι.range.index ≠ 0 ∧ L.ι.range.index ≤ K := by
  have := L.fin
  have h1 : Nat.card L.ι.range = Nat.card (S ⧸ LinearMap.range (dif (w ^ m) : S →ₗ[MonoidAlgebra ℤ T] S)) := by
    rw [← Nat.card_congr (QuotientAddGroup.quotientKerEquivRange L.ι).toEquiv, L.ker]; rfl
  have h2 : Nat.card L.ι.range * L.ι.range.index = Nat.card A := AddSubgroup.card_mul_index _
  have h3 : 0 < Nat.card L.ι.range := Nat.card_pos
  refine ⟨AddSubgroup.index_ne_zero_of_finite, ?_⟩
  rw [← h2, ← h1, mul_comm K] at h
  exact Nat.le_of_mul_le_mul_left h h3

/-- Proposition 13(3), literally: every `r ≥ 1` has a multiple `N` for which there is a compactification along `t ^ N` with `|A| ≤ K |S/(t^N-1)S|`. -/
theorem part3 (hP : P.PlanonModular) (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1) (K : ℕ)
    (h : ∀ r : ℕ, 1 ≤ r → ∃ N : ℕ, 0 < N ∧ r ∣ N ∧ ∃ (A : Type) (_ : AddCommGroup A) (_ : Lit P t N A),
      Nat.card A ≤ K * Nat.card (S ⧸ LinearMap.range (dif (t ^ N) : S →ₗ[MonoidAlgebra ℤ T] S))) :
    Nonempty (P.C ≃+ (P.W₁ →+ QZ)) :=
  (PTheory.constraint_group_dual_of_bounded.{_, _, 0} hP t ht K fun r hr => by
    obtain ⟨N, hN, hrN, A, i, L, hK⟩ := h r hr
    exact ⟨N, hN, hrN, A, i, L.toC ht hN, index_le L hK⟩).2.2.2.1

end Lit13

#print axioms Lit13.part1
#print axioms Lit13.all_arrays
#print axioms Lit13.part2
#print axioms Lit13.part3
