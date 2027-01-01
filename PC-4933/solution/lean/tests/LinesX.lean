import CompX
import PC4933.Lines

/-!
# The hypotheses of Proposition 15 can be satisfied

The line-like excitations of the `ℤ_n` X-cube model along `tt = (1,1,1)` are all sequences with values in `ℤ_n ^ 6` (`linesX`): the point-like sectors are the sequences with finitely many nonzero
entries.  For every `N ≥ 1` the lines with period `N` have a nondegenerate braiding (`braidingX`).  So Proposition 15 gives `C ≅ Hom(W₁, ℚ/ℤ)` once more (`xcube_by_lines`).
-/

open Module PC4933 R11.Ex CompX

noncomputable section

namespace LinesX

section General

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] {P : PTheory T S} {t : T} {A : Type*} [AddCommGroup A] (Λ : Lines S t A)

/-- If all lines with period `N` come from point-like sectors, a compactification with this property gives the lines a nondegenerate braiding. -/
theorem braiding_of_compactification {N : ℕ} (hN : 0 < N) (hι : Function.Surjective (Λ.ι hN)) {A' : Type*} [AddCommGroup A'] (κ : P.AbelianCompactification t N A')
    (hκ : Function.Surjective κ.ι) : Nonempty (Λ.Braiding P hN) := by
  have hker : (Λ.ι hN).ker = κ.ι.ker := by
    ext x
    rw [AddMonoidHom.mem_ker, AddMonoidHom.mem_ker, Λ.ι_eq_zero_iff, κ.ι_ker]
  let e : Λ.per N ≃+ A' := (QuotientAddGroup.quotientKerEquivOfSurjective _ hι).symm.trans
    ((QuotientAddGroup.quotientAddEquivOfEq hker).trans (QuotientAddGroup.quotientKerEquivOfSurjective _ hκ))
  have he : ∀ x, e (Λ.ι hN x) = κ.ι x := by
    intro x
    have h1 : (QuotientAddGroup.quotientKerEquivOfSurjective _ hι).symm (Λ.ι hN x) = QuotientAddGroup.mk x := by
      rw [AddEquiv.symm_apply_eq]; rfl
    change (QuotientAddGroup.quotientKerEquivOfSurjective _ hκ) (QuotientAddGroup.quotientAddEquivOfEq hker ((QuotientAddGroup.quotientKerEquivOfSurjective _ hι).symm (Λ.ι hN x))) = _
    rw [h1]; rfl
  have hs : ∀ x, e (LineGroup.shift N (Λ.ι hN x)) = κ.τ (κ.ι x) := by
    intro x
    have h1 : LineGroup.shift N (Λ.ι hN x) = Λ.ι hN (tr t • x) := Subtype.ext (funext fun k => by
      rw [LineGroup.shift_apply, Lines.ι_apply, Lines.ι_apply]
      exact finsum_congr fun j => ((Λ.emb_tr _ _).trans (congrArg (Λ.emb x) (by ring))).symm)
    rw [h1, he, κ.ι_tr]
  refine ⟨⟨AddMonoidHom.mk' (fun a => (κ.B (e a)).comp e.toAddMonoidHom) (fun a b => AddMonoidHom.ext fun c => by
    change κ.B (e (a + b)) (e c) = κ.B (e a) (e c) + κ.B (e b) (e c)
    rw [map_add, map_add, AddMonoidHom.add_apply]), fun a b => κ.symm _ _, fun a h => ?_, fun a b => ?_, fun a p x => ?_⟩⟩
  · refine e.injective ((κ.nondeg _ fun b => ?_).trans (map_zero e).symm)
    obtain ⟨c, rfl⟩ := e.surjective b
    exact h c
  · obtain ⟨x, rfl⟩ := hι a
    obtain ⟨y, rfl⟩ := hι b
    change κ.B (e _) (e _) = κ.B (e _) (e _)
    rw [hs, hs, he, he, κ.τ_B]
  · change κ.B (e _) (e _) = _
    rw [he, he, κ.ι_B]

/-- If all sequences are lines, every line with period `N` comes from a point-like sector. -/
theorem ι_surjective (h : Λ.lines = ⊤) {N : ℕ} (hN : 0 < N) : Function.Surjective (Λ.ι hN) := by
  classical
  have hN' : (0 : ℤ) < N := by exact_mod_cast hN
  rintro ⟨y, hy⟩
  let s : ℤ → A := fun k => if 0 ≤ k ∧ k < N then y k else 0
  obtain ⟨x, hx⟩ := (Λ.mem_range s).mpr ⟨h ▸ AddSubgroup.mem_top s, (Set.finite_Ico (0 : ℤ) N).subset fun k hk => by
    by_contra h1
    exact hk (ite_eq_right h1)⟩
  have hy' : ∀ k u : ℤ, y (k - N * u) = y k := by
    intro k u
    induction u using Int.induction_on with
    | zero => rw [mul_zero, sub_zero]
    | succ u ih => rw [← ih, ← hy.2 (k - N * u)]; exact congrArg y (by ring)
    | pred u ih => rw [← ih, ← hy.2 (k - N * (-(u : ℤ) - 1))]; exact congrArg y (by ring)
  refine ⟨x, Subtype.ext (funext fun k => ?_)⟩
  have h1 := Int.emod_add_mul_ediv k N
  have h2 := Int.emod_nonneg k hN'.ne'
  have h3 := Int.emod_lt_of_pos k hN'
  rw [Lines.ι_apply, hx]
  refine (finsum_eq_single _ (k / N) fun j hj => ite_eq_right ?_).trans ((ite_eq_left ⟨by linarith, by linarith⟩).trans (hy' k _))
  rintro ⟨h5, h6⟩
  refine hj ?_
  rw [eq_comm, Int.ediv_eq_iff_of_pos hN']
  constructor <;> linarith

end General

/-! ### the X-cube model -/

variable (n : ℕ)

theorem tail_sub (k : ℤ) (f : L n) : tail n k f - tail n (k + 1) f = f k := by
  induction f using Finsupp.induction_linear with
  | zero => simp
  | add p q hp hq => rw [map_add, map_add, add_apply, ← hp, ← hq]; ring
  | single i b =>
    rw [tail_single, tail_single, Finsupp.single_apply]
    rcases lt_trichotomy k i with h | h | h
    · rw [ite_eq_left (by omega), ite_eq_left (by omega), ite_eq_right (by omega), sub_self]
    · rw [ite_eq_left (by omega), ite_eq_right (by omega), ite_eq_left h, sub_zero]
    · rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right (by omega), sub_self]

theorem eq_zero_of_tail {f : L n} (h : ∀ k, tail n k f = 0) : f = 0 := by
  ext k
  rw [← tail_sub, h, h, sub_self]; rfl

theorem tail_sh' (k : ℤ) (f : L n) : tail n k (sh n 1 f) = tail n (k - 1) f := by
  have h := tail_sh n 1 (k - 1) f
  rwa [sub_add_cancel] at h

/-- the partial sums of `f` have finite support if the sum of all coefficients is `0` -/
theorem tail_finite {f : L n} (h : aug n f = 0) : {k : ℤ | tail n k f ≠ 0}.Finite := by
  obtain ⟨N, hN⟩ := σ_limits n (Finsupp.single 0 1) f
  have h1 : ∀ k : ℤ, σ n (Finsupp.single 0 1) (sh n k f) = tail n (-k) f := by
    intro k
    have h2 := tail_sh n k (-k) f
    rw [neg_add_cancel] at h2
    rw [σ_single, one_mul, h2]
  refine (Set.finite_Icc (-(N : ℤ)) N).subset fun k hk => ?_
  by_contra h2
  rw [Set.mem_Icc, not_and_or, not_le, not_le] at h2
  refine hk ?_
  have h3 := hN (-k)
  rw [h1, neg_neg, h, mul_zero] at h3
  exact h2.elim (fun h4 => h3.1 (by omega)) (fun h4 => h3.2 (by omega))

/-- an element of `L` whose partial sums are `c` -/
def dif (c : L n) : L n := c - sh n (-1) c

theorem aug_dif (c : L n) : aug n (dif n c) = 0 := by unfold dif; rw [map_sub, aug_sh, sub_self]

theorem tail_dif (c : L n) (k : ℤ) : tail n k (dif n c) = c k := by
  have h := tail_sh n (-1) (k + 1) c
  rw [add_neg_cancel_right] at h
  unfold dif
  rw [map_sub, h, tail_sub]

/-- six sequences: three pairs that belong to the fractons and the lineons -/
def seq (x : SX n) (k : ℤ) : JX → ZMod n := fun j =>
  if j = (0, 0) then x.1 (0, 0) k else if j = (1, 0) then tail n k (x.1 (0, 0) - x.1 (1, 0)) else if j = (2, 0) then tail n k (x.1 (1, 0) - x.1 (2, 0))
  else if j = (0, 1) then x.1 (0, 1) k else if j = (1, 1) then x.1 (1, 1) k else tail n k (x.1 (0, 1) + x.1 (1, 1) + x.1 (2, 1))

theorem seq_00 (x : SX n) (k : ℤ) : seq n x k (0, 0) = x.1 (0, 0) k := rfl
theorem seq_10 (x : SX n) (k : ℤ) : seq n x k (1, 0) = tail n k (x.1 (0, 0) - x.1 (1, 0)) := rfl
theorem seq_20 (x : SX n) (k : ℤ) : seq n x k (2, 0) = tail n k (x.1 (1, 0) - x.1 (2, 0)) := rfl
theorem seq_01 (x : SX n) (k : ℤ) : seq n x k (0, 1) = x.1 (0, 1) k := rfl
theorem seq_11 (x : SX n) (k : ℤ) : seq n x k (1, 1) = x.1 (1, 1) k := rfl
theorem seq_21 (x : SX n) (k : ℤ) : seq n x k (2, 1) = tail n k (x.1 (0, 1) + x.1 (1, 1) + x.1 (2, 1)) := rfl

theorem JX_cases {p : JX → Prop} (h00 : p (0, 0)) (h10 : p (1, 0)) (h20 : p (2, 0)) (h01 : p (0, 1)) (h11 : p (1, 1)) (h21 : p (2, 1)) (j : JX) : p j := by
  obtain ⟨μ, s⟩ := j
  fin_cases μ <;> fin_cases s <;> assumption

def embX : SX n →+ (ℤ → JX → ZMod n) := AddMonoidHom.mk' (seq n) fun x y => by
  funext k j
  have h : ∀ i, (x + y).1 i = x.1 i + y.1 i := fun _ => rfl
  refine JX_cases (p := fun j => seq n (x + y) k j = (seq n x + seq n y) k j) ?_ ?_ ?_ ?_ ?_ ?_ j <;>
    simp only [Pi.add_apply, seq_00, seq_10, seq_20, seq_01, seq_11, seq_21, h, add_apply, map_add, map_sub] <;> ring

theorem embX_apply (x : SX n) (k : ℤ) : embX n x k = seq n x k := rfl

theorem embX_injective : Function.Injective (embX n) := by
  refine (injective_iff_map_eq_zero _).mpr fun x hx => ?_
  have h : ∀ k j, seq n x k j = 0 := fun k j => congrFun (congrFun hx k) j
  have h00 : x.1 (0, 0) = 0 := Finsupp.ext fun k => h k (0, 0)
  have h01 : x.1 (0, 1) = 0 := Finsupp.ext fun k => h k (0, 1)
  have h11 : x.1 (1, 1) = 0 := Finsupp.ext fun k => h k (1, 1)
  have h10 := eq_zero_of_tail n fun k => h k (1, 0)
  have h20 := eq_zero_of_tail n fun k => h k (2, 0)
  have h21 := eq_zero_of_tail n fun k => h k (2, 1)
  rw [h00, zero_sub, neg_eq_zero] at h10
  rw [h10, zero_sub, neg_eq_zero] at h20
  rw [h01, h11, zero_add, zero_add] at h21
  exact SV_ext n ιX (VX n) fun j => JX_cases (p := fun j => x.1 j = 0) h00 h10 h20 h01 h11 h21 j

theorem embX_tr (x : SX n) (k : ℤ) : embX n (tr tt • x) k = embX n x (k - 1) := by
  have h : ∀ i, (tr tt • x).1 i = sh n 1 (x.1 i) := fun i => tr_val n ιX (VX n) tt x i
  funext j
  refine JX_cases (p := fun j => seq n (tr tt • x) k j = seq n x (k - 1) j) ?_ ?_ ?_ ?_ ?_ ?_ j <;>
    simp only [seq_00, seq_10, seq_20, seq_01, seq_11, seq_21, h, ← map_sub, ← map_add, tail_sh', sh_apply]

theorem embX_finite (x : SX n) : {k | embX n x k ≠ 0}.Finite := by
  obtain ⟨h1, h2, h3⟩ := x.2
  change aug n (x.1 (0, 0)) = aug n (x.1 (1, 0)) at h1
  change aug n (x.1 (1, 0)) = aug n (x.1 (2, 0)) at h2
  change aug n (x.1 (0, 1)) + aug n (x.1 (1, 1)) + aug n (x.1 (2, 1)) = 0 at h3
  have h : ∀ j, {k | seq n x k j ≠ 0}.Finite := fun j => by
    refine JX_cases (p := fun j => {k | seq n x k j ≠ 0}.Finite) ?_ ?_ ?_ ?_ ?_ ?_ j
    · exact (x.1 (0, 0)).hasFiniteSupport
    · exact tail_finite n (by rw [map_sub, h1, sub_self])
    · exact tail_finite n (by rw [map_sub, h2, sub_self])
    · exact (x.1 (0, 1)).hasFiniteSupport
    · exact (x.1 (1, 1)).hasFiniteSupport
    · exact tail_finite n (by rw [map_add, map_add, h3])
  refine (Set.finite_iUnion h).subset fun k hk => ?_
  by_contra h4
  refine hk (funext fun j => ?_)
  by_contra h5
  exact h4 (Set.mem_iUnion.mpr ⟨j, h5⟩)

theorem embX_surjective {y : ℤ → JX → ZMod n} (hy : {k | y k ≠ 0}.Finite) : ∃ x, embX n x = y := by
  have h : ∀ j, (Function.support fun k => y k j).Finite := fun j => hy.subset fun k hk h => hk (congrFun h j)
  let c : JX → L n := fun j => Finsupp.ofSupportFinite _ (h j)
  have hc : ∀ j k, c j k = y k j := fun _ _ => rfl
  let f : JX → L n := fun j =>
    if j = (0, 0) then c (0, 0) else if j = (1, 0) then c (0, 0) - dif n (c (1, 0)) else if j = (2, 0) then c (0, 0) - dif n (c (1, 0)) - dif n (c (2, 0))
    else if j = (0, 1) then c (0, 1) else if j = (1, 1) then c (1, 1) else dif n (c (2, 1)) - c (0, 1) - c (1, 1)
  have hf : augM n ιX f ∈ VX n := by
    refine ⟨?_, ?_, ?_⟩
    · change aug n (c (0, 0)) = aug n (c (0, 0) - dif n (c (1, 0)))
      rw [map_sub, aug_dif, sub_zero]
    · change aug n (c (0, 0) - dif n (c (1, 0))) = aug n (c (0, 0) - dif n (c (1, 0)) - dif n (c (2, 0)))
      rw [map_sub _ (c (0, 0) - dif n (c (1, 0))), aug_dif, sub_zero]
    · change aug n (c (0, 1)) + aug n (c (1, 1)) + aug n (dif n (c (2, 1)) - c (0, 1) - c (1, 1)) = 0
      rw [map_sub, map_sub, aug_dif]; ring
  refine ⟨⟨f, hf⟩, funext fun k => funext fun j => ?_⟩
  refine JX_cases (p := fun j => seq n ⟨f, hf⟩ k j = y k j) ?_ ?_ ?_ ?_ ?_ ?_ j
  · exact hc (0, 0) k
  · change tail n k (c (0, 0) - (c (0, 0) - dif n (c (1, 0)))) = _
    rw [sub_sub_cancel, tail_dif, hc]
  · change tail n k (c (0, 0) - dif n (c (1, 0)) - (c (0, 0) - dif n (c (1, 0)) - dif n (c (2, 0)))) = _
    rw [sub_sub_cancel, tail_dif, hc]
  · exact hc (0, 1) k
  · exact hc (1, 1) k
  · change tail n k (c (0, 1) + c (1, 1) + (dif n (c (2, 1)) - c (0, 1) - c (1, 1))) = _
    rw [show c (0, 1) + c (1, 1) + (dif n (c (2, 1)) - c (0, 1) - c (1, 1)) = dif n (c (2, 1)) by abel, tail_dif, hc]

/-- The line-like excitations of the X-cube model along `(1,1,1)`: all sequences with values in `ℤ_n ^ 6`. -/
def linesX : Lines (SX n) tt (JX → ZMod n) where
  lines := ⊤
  shift_mem _ _ _ := AddSubgroup.mem_top _
  ℓ := 1
  mem_of_pieces _ _ := AddSubgroup.mem_top _
  emb := embX n
  emb_injective := embX_injective n
  emb_tr := embX_tr n
  mem_range y := ⟨by rintro ⟨x, rfl⟩; exact ⟨AddSubgroup.mem_top _, embX_finite n x⟩, fun h => embX_surjective n h.2⟩

variable [NeZero n]

/-- For every `N ≥ 1` the lines with period `N` have a nondegenerate braiding. -/
theorem braidingX {N : ℕ} (hN : 0 < N) : Nonempty ((linesX n).Braiding (xcube n) hN) := by
  obtain ⟨A, _, κ, hκ⟩ := xcube_compactification n hN
  exact braiding_of_compactification (linesX n) hN (ι_surjective (linesX n) rfl hN) κ hκ

/-- Proposition 15 applies to the `ℤ_n` X-cube model. -/
theorem xcube_by_lines : Nonempty ((xcube n).C ≃+ ((xcube n).W₁ →+ QZ)) := by
  obtain ⟨r, hr, h⟩ := PTheory.constraint_group_dual_of_lines (xcube_modular n) (tt_transverse n ιX (VX n)) (linesX n)
  have hN : 0 < (xcube n).n * r := Nat.mul_pos (xcube n).n_pos hr
  exact (h _ hN dvd_rfl (braidingX n hN)).2.2.2.1

end LinesX

#print axioms LinesX.linesX
#print axioms LinesX.braidingX
#print axioms LinesX.xcube_by_lines
