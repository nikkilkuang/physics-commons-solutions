import PC4933.Compact

/-!
# Locality along `t` (`solution.md`, Lemma 14 and Proposition 15)

A line-like excitation along `t` is described by the sequence of its local types, one for every height, in a finite abelian group `A`.  `LineGroup` is a group of such sequences that is invariant under
translations and in which membership is decided by pieces of a fixed length `ℓ`.

* `LineGroup.sumTranslates_eq_zero_iff` (Lemma 14(1)): a line `y` that is trivial outside a bounded piece becomes trivial when its translates by all multiples of `N` are added if and only if
  `y = (t ^ N - 1) s` with another such line `s`.
* `LineGroup.exists_sumTranslates_eq` (Lemma 14(2)): a line with period `N` that is trivial at `ℓ` consecutive heights is the sum of all translates, by multiples of `N`, of a line that is trivial
  outside a bounded piece.  So there are at most `|A| ^ ℓ` lines with period `N` up to such sums (`Lines.index_le`).
* `PTheory.constraint_group_dual_of_lines` (Proposition 15): if the point-like sectors are the lines that are trivial outside a bounded piece, and if for one suitable `N` the lines with period `N`
  have a nondegenerate braiding, then `C ≅ Hom(W₁, ℚ/ℤ)`.
-/

open Module

noncomputable section

namespace PC4933

/-- A *group of lines*, `solution.md`, (8.10). -/
structure LineGroup (A : Type*) [AddCommGroup A] where
  /-- the lines; `y k` is the local type of the line `y` at the height `k` -/
  lines : AddSubgroup (ℤ → A)
  /-- translates of lines are lines; `t ^ j` maps `y` to `k ↦ y (k - j)` -/
  shift_mem : ∀ y ∈ lines, ∀ j : ℤ, (fun k => y (k - j)) ∈ lines
  /-- the length of the pieces -/
  ℓ : ℕ
  /-- a sequence is a line if each of its pieces of length `ℓ` is a piece of a line -/
  mem_of_pieces : ∀ y : ℤ → A, (∀ j : ℤ, ∃ y' ∈ lines, ∀ k : ℤ, j ≤ k → k < j + ℓ → y k = y' k) → y ∈ lines

namespace LineGroup

variable {A : Type*} [AddCommGroup A] (Y : LineGroup A)

/-- the lines that are trivial outside a bounded piece -/
def fin : AddSubgroup (ℤ → A) where
  carrier := {y | y ∈ Y.lines ∧ {k | y k ≠ 0}.Finite}
  zero_mem' := ⟨Y.lines.zero_mem, by simp⟩
  add_mem' := fun {y z} hy hz => ⟨Y.lines.add_mem hy.1 hz.1, (hy.2.union hz.2).subset fun k hk => by
    by_contra h
    simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at h
    exact hk (by rw [Pi.add_apply, h.1, h.2, add_zero])⟩
  neg_mem' := fun {y} hy => ⟨Y.lines.neg_mem hy.1, hy.2.subset fun k hk h => hk (by rw [Pi.neg_apply, h, neg_zero])⟩

/-- the lines with period `N` -/
def per (N : ℕ) : AddSubgroup (ℤ → A) where
  carrier := {y | y ∈ Y.lines ∧ ∀ k, y (k - N) = y k}
  zero_mem' := ⟨Y.lines.zero_mem, fun _ => rfl⟩
  add_mem' := fun {y z} hy hz => ⟨Y.lines.add_mem hy.1 hz.1, fun k => by rw [Pi.add_apply, Pi.add_apply, hy.2, hz.2]⟩
  neg_mem' := fun {y} hy => ⟨Y.lines.neg_mem hy.1, fun k => by rw [Pi.neg_apply, Pi.neg_apply, hy.2]⟩

theorem mem_fin {y : ℤ → A} : y ∈ Y.fin ↔ y ∈ Y.lines ∧ {k | y k ≠ 0}.Finite := Iff.rfl

theorem mem_per {N : ℕ} {y : ℤ → A} : y ∈ Y.per N ↔ y ∈ Y.lines ∧ ∀ k, y (k - N) = y k := Iff.rfl

/-- `ι_N(y) = Σ_j t^{Nj} y` -/
def sumTranslates (N : ℕ) (y : ℤ → A) : ℤ → A := fun k => ∑ᶠ j : ℤ, y (k - N * j)

variable {Y}

theorem finite_translates {N : ℕ} (hN : 0 < N) {y : ℤ → A} (hy : {k | y k ≠ 0}.Finite) (k : ℤ) : {j : ℤ | y (k - N * j) ≠ 0}.Finite :=
  hy.preimage (f := fun j : ℤ => k - N * j) (fun a _ b _ hab => by
    have h1 : (N : ℤ) * a = N * b := by simpa using hab
    exact mul_left_cancel₀ (by exact_mod_cast hN.ne') h1)

/-- a sum of lines of which only finitely many are nonzero at each height is a line -/
theorem sum_mem (f : ℤ → ℤ → A) (hf : ∀ j, f j ∈ Y.lines) (hfin : ∀ k, {j | f j k ≠ 0}.Finite) : (fun k => ∑ᶠ j, f j k) ∈ Y.lines := by
  refine Y.mem_of_pieces _ fun j₀ => ?_
  have h1 : (⋃ k ∈ Finset.Ico j₀ (j₀ + Y.ℓ), {j | f j k ≠ 0}).Finite := Set.Finite.biUnion (Finset.finite_toSet _) fun k _ => hfin k
  refine ⟨∑ j ∈ h1.toFinset, f j, Y.lines.sum_mem fun j _ => hf j, fun k hk hk' => ?_⟩
  rw [Finset.sum_apply]
  refine finsum_eq_sum_of_support_subset _ fun j hj => ?_
  rw [Set.Finite.coe_toFinset]
  exact Set.mem_biUnion (Finset.mem_coe.mpr (Finset.mem_Ico.mpr ⟨hk, hk'⟩)) hj

theorem sumTranslates_mem {N : ℕ} (hN : 0 < N) {y : ℤ → A} (hy : y ∈ Y.fin) : sumTranslates N y ∈ Y.per N := by
  refine ⟨sum_mem (fun j k => y (k - N * j)) (fun j => Y.shift_mem y hy.1 _) (finite_translates hN hy.2), fun k => ?_⟩
  unfold sumTranslates
  rw [← finsum_comp_equiv (Equiv.subRight (1 : ℤ))]
  exact finsum_congr fun j => congrArg y (by rw [Equiv.subRight_apply]; ring)

theorem sumTranslates_add {N : ℕ} (hN : 0 < N) {y z : ℤ → A} (hy : {k | y k ≠ 0}.Finite) (hz : {k | z k ≠ 0}.Finite) :
    sumTranslates N (y + z) = sumTranslates N y + sumTranslates N z := by
  funext k
  exact finsum_add_distrib (finite_translates hN hy k) (finite_translates hN hz k)

/-- **Lemma 14(1).** -/
theorem sumTranslates_eq_zero_iff {N : ℕ} (hN : 0 < N) {y : ℤ → A} (hy : y ∈ Y.fin) :
    sumTranslates N y = 0 ↔ ∃ s ∈ Y.fin, ∀ k, y k = s (k - N) - s k := by
  have hN' : (0 : ℤ) < N := by exact_mod_cast hN
  constructor
  · intro h
    obtain ⟨a, ha⟩ := hy.2.bddBelow
    obtain ⟨b, hb⟩ := hy.2.bddAbove
    have ha' : ∀ k < a, y k = 0 := fun k hk => by_contra fun h => absurd (ha h) (not_le.mpr hk)
    have hb' : ∀ k, b < k → y k = 0 := fun k hk => by_contra fun h => absurd (hb h) (not_le.mpr hk)
    -- the half-infinite sum
    let f : ℤ → ℤ → A := fun j k => if 0 ≤ j then y (k - N * j) else 0
    let g : ℤ → ℤ → A := fun j k => if 0 ≤ j then 0 else y (k - N * j)
    have hf : ∀ k, {j | f j k ≠ 0}.Finite := fun k => (finite_translates hN hy.2 k).subset fun j hj h => hj (by
      change (if 0 ≤ j then y (k - N * j) else 0) = 0; rw [h, ite_self])
    have hg : ∀ k, {j | g j k ≠ 0}.Finite := fun k => (finite_translates hN hy.2 k).subset fun j hj h => hj (by
      change (if 0 ≤ j then 0 else y (k - N * j)) = 0; rw [h, ite_self])
    have hfg : ∀ k, (∑ᶠ j, f j k) + ∑ᶠ j, g j k = 0 := by
      intro k
      rw [← finsum_add_distrib (hf k) (hg k)]
      refine Eq.trans (finsum_congr fun j => ?_) (congrFun h k)
      change (if 0 ≤ j then y (k - N * j) else 0) + (if 0 ≤ j then 0 else y (k - N * j)) = y (k - N * j)
      split_ifs
      · exact add_zero _
      · exact zero_add _
    have hlow : ∀ k < a, ∑ᶠ j, f j k = 0 := fun k hk => finsum_eq_zero_of_forall_eq_zero fun j => by
      change (if 0 ≤ j then y (k - N * j) else 0) = 0
      split_ifs with hj
      · exact ha' _ (by nlinarith [mul_nonneg hN'.le hj])
      · rfl
    have hhigh : ∀ k, b < k → ∑ᶠ j, f j k = 0 := fun k hk => by
      rw [eq_neg_of_add_eq_zero_left (hfg k), neg_eq_zero]
      refine finsum_eq_zero_of_forall_eq_zero fun j => ?_
      change (if 0 ≤ j then 0 else y (k - N * j)) = 0
      split_ifs with hj
      · rfl
      · exact hb' _ (by nlinarith [mul_pos hN' (neg_pos.mpr (not_le.mp hj))])
    refine ⟨-(fun k => ∑ᶠ j, f j k), Y.fin.neg_mem ⟨sum_mem f (fun j => ?_) hf, (Set.finite_Icc a b).subset fun k hk => ?_⟩, fun k => ?_⟩
    · by_cases hj : 0 ≤ j
      · have h1 : f j = fun k => y (k - N * j) := funext fun k => ite_eq_left hj
        rw [h1]; exact Y.shift_mem y hy.1 _
      · have h1 : f j = 0 := funext fun k => ite_eq_right hj
        rw [h1]; exact Y.lines.zero_mem
    · by_contra h1
      rw [Set.mem_Icc, not_and_or, not_le, not_le] at h1
      exact hk (h1.elim (hlow k) (hhigh k))
    · -- the two half-infinite sums differ by the term with `j = 0`
      rw [Pi.neg_apply, Pi.neg_apply, neg_sub_neg]
      have h2 : ∑ᶠ j, f j (k - N) = ∑ᶠ j : ℤ, if 1 ≤ j then y (k - N * j) else 0 := by
        rw [← finsum_comp_equiv (Equiv.subRight (1 : ℤ))]
        refine finsum_congr fun j => ?_
        change (if 0 ≤ j - 1 then y (k - N - N * (j - 1)) else 0) = _
        rw [show k - (N : ℤ) - N * (j - 1) = k - N * j by ring]
        exact if_congr (by omega) rfl rfl
      have h3 : {j : ℤ | (if 1 ≤ j then y (k - N * j) else 0) ≠ 0}.Finite := (finite_translates hN hy.2 k).subset fun j hj h => hj (by rw [h, ite_self])
      rw [h2, ← finsum_sub_distrib (hf k) h3, finsum_eq_single _ 0]
      · change y k = (if (0 : ℤ) ≤ 0 then y (k - N * 0) else 0) - (if (1 : ℤ) ≤ 0 then y (k - N * 0) else 0)
        rw [ite_eq_left le_rfl, ite_eq_right (by omega), sub_zero, mul_zero, sub_zero]
      · intro j hj
        change (if 0 ≤ j then y (k - N * j) else 0) - (if 1 ≤ j then y (k - N * j) else 0) = 0
        rw [sub_eq_zero]
        exact if_congr (by omega) rfl rfl
  · rintro ⟨s, hs, hsy⟩
    funext k
    have h1 : sumTranslates N y k = (∑ᶠ j : ℤ, s (k - N * (j + 1))) - ∑ᶠ j : ℤ, s (k - N * j) := by
      rw [← finsum_sub_distrib]
      · exact finsum_congr fun j => by rw [hsy]; congr 2; ring
      · refine ((finite_translates hN hs.2 k).preimage (f := fun j : ℤ => j + 1) (fun a _ b _ hab => by simpa using hab)).subset fun j hj => hj
      · exact finite_translates hN hs.2 k
    have h2 : ∑ᶠ j : ℤ, s (k - N * (j + 1)) = ∑ᶠ j : ℤ, s (k - N * j) := finsum_comp_equiv (Equiv.addRight (1 : ℤ)) (f := fun j : ℤ => s (k - N * j))
    rw [h1, h2, sub_self]
    rfl

/-- **Lemma 14(2).**  If a line with period `N` is trivial at `ℓ` consecutive heights, it can be cut there. -/
theorem exists_sumTranslates_eq {N : ℕ} (hN : 0 < N) {z : ℤ → A} (hz : z ∈ Y.per N) {k : ℤ} (h : ∀ i, k ≤ i → i < k + Y.ℓ → z i = 0) :
    ∃ s ∈ Y.fin, z = sumTranslates N s := by
  have hN' : (0 : ℤ) < N := by exact_mod_cast hN
  have hzN : ∀ i u : ℤ, z (i - N * u) = z i := by
    intro i u
    induction u using Int.induction_on with
    | zero => rw [mul_zero, sub_zero]
    | succ u ih => rw [← ih, ← hz.2 (i - N * u)]; exact congrArg z (by ring)
    | pred u ih => rw [← ih, ← hz.2 (i - N * (-(u : ℤ) - 1))]; exact congrArg z (by ring)
  let s : ℤ → A := fun i => if k ≤ i ∧ i < k + N then z i else 0
  have hs : s ∈ Y.lines := by
    refine Y.mem_of_pieces _ fun j => ?_
    rcases le_or_gt j k with h1 | h1
    · refine ⟨0, Y.lines.zero_mem, fun i h2 h3 => ?_⟩
      change (if k ≤ i ∧ i < k + N then z i else 0) = 0
      split_ifs with h4
      · exact h i h4.1 (by linarith)
      · rfl
    rcases lt_or_ge j (k + N) with h2 | h2
    · refine ⟨z, hz.1, fun i h3 h4 => ?_⟩
      change (if k ≤ i ∧ i < k + N then z i else 0) = z i
      split_ifs with h5
      · rfl
      · rw [← hz.2]
        exact (h _ (by omega) (by omega)).symm
    · exact ⟨0, Y.lines.zero_mem, fun i h3 h4 => ite_eq_right (by omega)⟩
  refine ⟨s, ⟨hs, (Set.finite_Ico k (k + N)).subset fun i hi => ?_⟩, funext fun i => ?_⟩
  · by_contra h1
    exact hi (ite_eq_right h1)
  · have h1 := Int.emod_add_mul_ediv (i - k) N
    have h2 := Int.emod_nonneg (i - k) hN'.ne'
    have h3 := Int.emod_lt_of_pos (i - k) hN'
    have h4 : sumTranslates N s i = z i := by
      refine (finsum_eq_single _ ((i - k) / N) fun j hj => ite_eq_right ?_).trans ((ite_eq_left ⟨by linarith, by linarith⟩).trans (hzN i _))
      rintro ⟨h5, h6⟩
      refine hj ?_
      rw [eq_comm, Int.ediv_eq_iff_of_pos hN']
      constructor <;> linarith
    exact h4.symm

/-- translation of a line with period `N` -/
def shift (N : ℕ) : Y.per N ≃+ Y.per N where
  toFun y := ⟨fun k => y.1 (k - 1), Y.shift_mem _ y.2.1 1, fun k => (congrArg y.1 (by ring)).trans (y.2.2 (k - 1))⟩
  invFun y := ⟨fun k => y.1 (k - -1), Y.shift_mem _ y.2.1 (-1), fun k => (congrArg y.1 (by ring)).trans (y.2.2 (k - -1))⟩
  left_inv y := Subtype.ext (funext fun k => congrArg y.1 (by ring))
  right_inv y := Subtype.ext (funext fun k => congrArg y.1 (by ring))
  map_add' _ _ := rfl

theorem shift_apply {N : ℕ} (y : Y.per N) (k : ℤ) : (shift N y).1 k = y.1 (k - 1) := rfl

theorem shift_iterate {N : ℕ} (y : Y.per N) (j : ℕ) (k : ℤ) : ((shift N)^[j] y).1 k = y.1 (k - j) := by
  induction j generalizing k with
  | zero => rw [Nat.cast_zero, sub_zero]; rfl
  | succ j ih => rw [Function.iterate_succ_apply', shift_apply, ih]; exact congrArg y.1 (by push_cast; ring)

end LineGroup

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]

variable (S) in
/-- The line-like excitations along `t`, with local types in `A`: a group of lines in which the lines that are trivial outside a bounded piece are the point-like sectors, i.e. the elements of `S`. -/
structure Lines (t : T) (A : Type*) [AddCommGroup A] extends LineGroup A where
  /-- the line given by a point-like sector -/
  emb : S →+ (ℤ → A)
  emb_injective : Function.Injective emb
  emb_tr : ∀ x k, emb (tr t • x) k = emb x (k - 1)
  /-- the point-like sectors are the lines that are trivial outside a bounded piece -/
  mem_range : ∀ y, y ∈ emb.range ↔ y ∈ lines ∧ {k | y k ≠ 0}.Finite

namespace Lines

variable {t : T} {A : Type*} [AddCommGroup A] (Λ : Lines S t A)

theorem emb_mem (x : S) : Λ.emb x ∈ Λ.fin := (Λ.mem_range _).mp ⟨x, rfl⟩

/-- the anyon given by a point-like sector, if the points that differ by `t ^ N` are identified: the line `Σ_j t^{Nj} x` -/
def ι {N : ℕ} (hN : 0 < N) : S →+ Λ.per N :=
  AddMonoidHom.mk' (fun x => ⟨LineGroup.sumTranslates N (Λ.emb x), LineGroup.sumTranslates_mem hN (Λ.emb_mem x)⟩) fun x y =>
    Subtype.ext (by
      change LineGroup.sumTranslates N (Λ.emb (x + y)) = _
      rw [map_add]; exact LineGroup.sumTranslates_add hN (Λ.emb_mem x).2 (Λ.emb_mem y).2)

theorem ι_apply {N : ℕ} (hN : 0 < N) (x : S) (k : ℤ) : (Λ.ι hN x).1 k = ∑ᶠ j : ℤ, Λ.emb x (k - N * j) := rfl

/-- A nondegenerate braiding of the lines with period `N`, i.e. of the anyons of the two-dimensional system that is obtained by identifying the points that differ by `t ^ N`. -/
structure Braiding (P : PTheory T S) {N : ℕ} (hN : 0 < N) where
  B : Λ.per N →+ Λ.per N →+ QZ
  symm : ∀ a b, B a b = B b a
  /-- only the trivial line braids trivially with all lines -/
  nondeg : ∀ a, (∀ b, B a b = 0) → a = 0
  /-- invariance under the translation `t` -/
  shift_B : ∀ a b, B (LineGroup.shift N a) (LineGroup.shift N b) = B a b
  /-- the braiding of a planon with a point-like sector is the sum over the images of the planon -/
  ι_B : ∀ (a : P.Orientation) (p : P.planonModule a) (x : S), B (Λ.ι hN p) (Λ.ι hN x) = frac P.n (∑ᶠ k : ℤ, P.pair a (tr ((t ^ N) ^ k) • p) x)

theorem emb_tr_pow (j : ℕ) (x : S) (k : ℤ) : Λ.emb (tr (t ^ j) • x) k = Λ.emb x (k - j) := by
  induction j generalizing k with
  | zero => rw [pow_zero, tr_one_smul, Nat.cast_zero, sub_zero]
  | succ j ih => rw [pow_succ', tr_mul_smul, Λ.emb_tr, ih]; exact congrArg (Λ.emb x) (by push_cast; ring)

/-- The anyon of `x` is trivial if and only if `x` lies in `(t ^ N - 1) S` (Lemma 14(1)). -/
theorem ι_eq_zero_iff {N : ℕ} (hN : 0 < N) (x : S) : Λ.ι hN x = 0 ↔ ∃ y, x = tr (t ^ N) • y - y := by
  refine (Subtype.ext_iff (a1 := Λ.ι hN x) (a2 := 0)).trans ((LineGroup.sumTranslates_eq_zero_iff hN (Λ.emb_mem x)).trans ⟨?_, ?_⟩)
  · rintro ⟨s, hs, h⟩
    obtain ⟨y, rfl⟩ := (Λ.mem_range s).mpr hs
    refine ⟨y, Λ.emb_injective (funext fun k => ?_)⟩
    rw [h, map_sub, Pi.sub_apply, Λ.emb_tr_pow]
  · rintro ⟨y, rfl⟩
    refine ⟨Λ.emb y, Λ.emb_mem y, fun k => ?_⟩
    rw [map_sub, Pi.sub_apply, Λ.emb_tr_pow]

/-- Up to lines that come from point-like sectors there are at most `|A| ^ ℓ` lines with period `N`. -/
theorem index_le [Finite A] {N : ℕ} (hN : 0 < N) : (Λ.ι hN).range.index ≠ 0 ∧ (Λ.ι hN).range.index ≤ Nat.card A ^ Λ.ℓ := by
  let f : Λ.per N ⧸ (Λ.ι hN).range → (Fin Λ.ℓ → A) := fun z i => z.out.1 (i : ℕ)
  have hf : Function.Injective f := by
    intro z z' h
    obtain ⟨s, hs, h1⟩ := LineGroup.exists_sumTranslates_eq (Y := Λ.toLineGroup) hN (k := 0) (z.out - z'.out).2 (fun i h1 h2 => by
      have h3 := congrFun h ⟨i.toNat, by omega⟩
      change z.out.1 (i.toNat : ℤ) = z'.out.1 (i.toNat : ℤ) at h3
      rw [Int.toNat_of_nonneg h1] at h3
      exact sub_eq_zero.mpr h3)
    obtain ⟨x, rfl⟩ := (Λ.mem_range s).mpr hs
    rw [← QuotientAddGroup.out_eq' z, ← QuotientAddGroup.out_eq' z', QuotientAddGroup.eq_iff_sub_mem]
    exact ⟨x, Subtype.ext h1.symm⟩
  have := Finite.of_injective f hf
  refine ⟨Nat.card_pos.ne', (Nat.card_le_card_of_injective f hf).trans (le_of_eq ?_)⟩
  rw [Nat.card_fun, Nat.card_fin]

/-- The lines with period `N` and a nondegenerate braiding form a compactification along `t ^ N`. -/
def Braiding.toCompactification {P : PTheory T S} {N : ℕ} {hN : 0 < N} (β : Λ.Braiding P hN) : P.AbelianCompactification t N (Λ.per N) where
  B := β.B
  symm := β.symm
  nondeg := β.nondeg
  τ := LineGroup.shift N
  τ_B := β.shift_B
  τ_pow y := Subtype.ext (funext fun k => by rw [LineGroup.shift_iterate]; exact y.2.2 k)
  ι := Λ.ι hN
  ι_tr x := Subtype.ext (funext fun k => by
    rw [LineGroup.shift_apply, ι_apply, ι_apply]
    exact finsum_congr fun j => (Λ.emb_tr _ _).trans (congrArg (Λ.emb x) (by ring)))
  ι_ker := Λ.ι_eq_zero_iff hN
  ι_B := β.ι_B

/-- **Proposition 15.**  Let `t` be a translation that lies in none of the planes.  Suppose that the line-like excitations along `t` form a group of lines with local types in a finite group `A`, in
which the lines that are trivial outside a bounded piece are the point-like sectors.  Then there is an `r ≥ 1` such that `C ≅ Hom(W₁, ℚ/ℤ)` if, for one multiple `N` of `n r`, the lines with period
`N` have a nondegenerate braiding. -/
theorem _root_.PC4933.PTheory.constraint_group_dual_of_lines {P : PTheory T S} (hP : P.PlanonModular) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1) [Finite A] (Λ : Lines S t A) :
    ∃ r : ℕ, 0 < r ∧ ∀ (N : ℕ) (hN : 0 < N), P.n * r ∣ N → Nonempty (Λ.Braiding P hN) →
      Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have := P.fg
  let D := P.coreData hP
  have hfD : Finite (P.Q ⧸ Submodule.map P.π (⨆ a, P.planonModule a)) := D.finite_D P.n_pos P.n_smul
  obtain ⟨j, hj, hjD⟩ := CoreData.exists_pow_trivial t (P.Q ⧸ Submodule.map P.π (⨆ a, P.planonModule a))
  have hr0 : 0 < j * (Nat.card A ^ Λ.ℓ).factorial := Nat.mul_pos hj (Nat.factorial_pos _)
  refine ⟨j * (Nat.card A ^ Λ.ℓ).factorial, hr0, ?_⟩
  rintro N hN ⟨k, hk⟩ ⟨β⟩
  have hk0 : 0 < P.n * k := by
    rcases Nat.eq_zero_or_pos (P.n * k) with h1 | h1
    · rw [mul_right_comm, h1, zero_mul] at hk; omega
    · exact h1
  have hm : j * (Nat.card A ^ Λ.ℓ).factorial * (P.n * k) = N := by rw [hk]; ring
  let κ := β.toCompactification.pow (j * (Nat.card A ^ Λ.ℓ).factorial) (P.n * k) hm
  obtain ⟨h0, hK⟩ := Λ.index_le hN
  refine PTheory.constraint_group_dual_of_abelian hP (fun a => D.tv_pow a t (ht a) _ hr0) (fun q => ?_) hk0 (Dvd.intro k rfl) κ
    (fun M => β.toCompactification.exists_sub_eq h0 hK (Dvd.intro_left j rfl) M)
  -- `t ^ r` acts trivially on `D`
  have h1 : ∀ i : ℕ, ∀ z : P.Q ⧸ Submodule.map P.π (⨆ a, P.planonModule a), tr (t ^ (j * i)) • z = z := by
    intro i z
    induction i with
    | zero => rw [mul_zero, pow_zero, tr_one_smul]
    | succ i ih => rw [mul_add, mul_one, pow_add, tr_mul_smul, hjD, ih]
  have h2 := h1 (Nat.card A ^ Λ.ℓ).factorial (Submodule.mkQ _ q)
  rw [← map_smul, ← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h2
  obtain ⟨p, hp, hpq⟩ := h2
  exact ⟨p, hp, hpq⟩

end Lines

end PC4933
