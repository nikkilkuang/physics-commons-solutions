import Lit13
import PC4933.Lines

/-!
# Proposition 15 in the literal form of `solution.md`

`Y` is a subgroup of `A ^ ℤ` with (8.10), `σ` an isomorphism of `S` with `Y_fin` that commutes with `t`, and `B` a bilinear form on `Y^N`.  The conclusion is `W₁ = W₁^⊥`, written as in `Lit13.part1`, and
`C ≅ Hom(W₁, ℚ/ℤ)`.
-/

open Module PC4933
noncomputable section
namespace Lit15

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] {P : PTheory T S} {A : Type*} [AddCommGroup A]

/-- `(t y)_k = y_{k-1}` -/
def sh (y : ℤ → A) : ℤ → A := fun k => y (k - 1)

/-- `Y^N = {y ∈ Y : t^N y = y}` -/
def per (Y : AddSubgroup (ℤ → A)) (N : ℕ) : AddSubgroup (ℤ → A) where
  carrier := {y | y ∈ Y ∧ sh^[N] y = y}
  zero_mem' := ⟨Y.zero_mem, Function.iterate_fixed rfl N⟩
  add_mem' := fun {y z} hy hz => ⟨Y.add_mem hy.1 hz.1, by
    have h : ∀ n, sh^[n] (y + z) = sh^[n] y + sh^[n] z := fun n => by
      induction n with
      | zero => rfl
      | succ n ih => rw [Function.iterate_succ_apply', ih, Function.iterate_succ_apply', Function.iterate_succ_apply']; rfl
    rw [h, hy.2, hz.2]⟩
  neg_mem' := fun {y} hy => ⟨Y.neg_mem hy.1, by
    have h : ∀ n, sh^[n] (-y) = - sh^[n] y := fun n => by
      induction n with
      | zero => rfl
      | succ n ih => rw [Function.iterate_succ_apply', ih, Function.iterate_succ_apply']; rfl
    rw [h, hy.2]⟩

omit [AddCommGroup A] in
theorem sh_iterate (y : ℤ → A) (n : ℕ) (k : ℤ) : sh^[n] y k = y (k - n) := by
  induction n generalizing k with
  | zero => rw [Nat.cast_zero, sub_zero]; rfl
  | succ n ih => rw [Function.iterate_succ_apply']; exact (ih (k - 1)).trans (congrArg y (by push_cast; ring))

theorem mem_per {Y : AddSubgroup (ℤ → A)} {N : ℕ} {y : ℤ → A} : y ∈ per Y N ↔ y ∈ Y ∧ ∀ k, y (k - N) = y k :=
  ⟨fun h => ⟨h.1, fun k => (sh_iterate y N k).symm.trans (congrFun h.2 k)⟩, fun h => ⟨h.1, funext fun k => by rw [sh_iterate, h.2]⟩⟩

theorem literal [Finite A] (hP : P.PlanonModular) [Fintype P.Orientation] (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1)
    -- a group of lines
    (Y : AddSubgroup (ℤ → A)) (hY : ∀ y, y ∈ Y ↔ sh y ∈ Y) (ℓ : ℕ) (_hℓ : 1 ≤ ℓ)
    (h810 : ∀ y : ℤ → A, y ∈ Y ↔ ∀ j : ℤ, ∃ y' ∈ Y, ∀ k : ℤ, j ≤ k → k < j + ℓ → y k = y' k)
    -- an isomorphism of `S` with `Y_fin` that commutes with `t`
    (σ : S → ℤ → A) (σ_add : ∀ x y, σ (x + y) = σ x + σ y) (σ_t : ∀ x, σ (tr t • x) = sh (σ x)) (σ_bij : Set.BijOn σ Set.univ {y | y ∈ Y ∧ {k | y k ≠ 0}.Finite}) :
    ∃ r : ℕ, 1 ≤ r ∧ ∀ N : ℕ, 1 ≤ N → P.n * r ∣ N →
      -- a nondegenerate symmetric form on `Y^N`, invariant under `t`
      ∀ B : per Y N →+ per Y N →+ QZ, (∀ a b, B a b = B b a) → Function.Injective B →
      (∀ a b a' b' : per Y N, a'.1 = sh a.1 → b'.1 = sh b.1 → B a' b' = B a b) →
      -- the value for the lines of a planon `p` and a sector `x`
      (∀ (a : P.Orientation) (p : P.planonModule a) (x : S) (u v : per Y N), (∀ k, u.1 k = ∑ᶠ j : ℤ, σ p (k - N * j)) → (∀ k, v.1 k = ∑ᶠ j : ℤ, σ x (k - N * j)) →
        B u v = frac P.n (∑ᶠ k : ℤ, P.pair a (tr (t ^ (N * k)) • p) x)) →
      -- `W₁ = W₁^⊥`: every `q` has an array of planons `p_a` with `π_a(p_a) = (t^N - 1) q_a`, and it has phase zero with all `x ∈ S` if and only if `q ∈ π(S)`
      (∀ q : P.Q, ∃ p : ∀ a, P.planonModule a, ∀ a, (P.K a).mkQ (p a : S) = tr (t ^ N) • q a - q a) ∧
      (∀ (q : P.Q) (p : ∀ a, P.planonModule a), (∀ a, (P.K a).mkQ (p a : S) = tr (t ^ N) • q a - q a) →
        ((∀ x : S, ∑ a, ∑ᶠ k : ℤ, P.pair a (tr ((t ^ N) ^ k) • p a) x = 0) ↔ q ∈ LinearMap.range P.π)) ∧
      Nonempty (P.C ≃+ (P.W₁ →+ QZ)) := by
  classical
  have hshift : ∀ (y : ℤ → A) (j : ℤ), y ∈ Y → (fun k => y (k - j)) ∈ Y := by
    intro y j
    have h1 : ∀ (j : ℤ), (fun k => y (k - j)) ∈ Y ↔ y ∈ Y := by
      intro j
      induction j using Int.induction_on with
      | zero => simp only [sub_zero]
      | succ i ih => rw [← ih, hY fun k => y (k - i)]; exact iff_of_eq (congrArg (· ∈ Y) (funext fun k => congrArg y (by ring)))
      | pred i ih => rw [← ih, hY fun k => y (k - (-(i : ℤ) - 1))]; exact iff_of_eq (congrArg (· ∈ Y) (funext fun k => congrArg y (by ring)))
    exact (h1 j).mpr
  let Λ : Lines S t A :=
    { lines := Y
      shift_mem := fun y hy j => hshift y j hy
      ℓ := ℓ
      mem_of_pieces := fun y h => (h810 y).mpr h
      emb := AddMonoidHom.mk' σ σ_add
      emb_injective := Set.injOn_univ.mp σ_bij.injOn
      emb_tr := fun x k => congrFun (σ_t x) k
      mem_range := fun y => ⟨by rintro ⟨x, rfl⟩; exact σ_bij.mapsTo (Set.mem_univ x), fun h => by
        obtain ⟨x, -, hx⟩ := σ_bij.surjOn h
        exact ⟨x, hx⟩⟩ }
  have hT := P.fg_T
  have hS := P.fg
  let D := P.coreData hP
  have hfD : Finite (Lit13.DD P) := D.finite_D P.n_pos P.n_smul
  obtain ⟨j, hj, hjD⟩ := CoreData.exists_pow_trivial t (Lit13.DD P)
  have hr0 : 0 < j * (Nat.card A ^ ℓ).factorial := Nat.mul_pos hj (Nat.factorial_pos _)
  refine ⟨j * (Nat.card A ^ ℓ).factorial, hr0, ?_⟩
  rintro N hN ⟨k, hk⟩ B symm inj inv pair
  have hper : ∀ y, y ∈ per Y N ↔ y ∈ Λ.per N := fun y => mem_per
  let i : Λ.per N ≃+ per Y N :=
    { toFun := fun y => ⟨y.1, (hper _).mpr y.2⟩
      invFun := fun y => ⟨y.1, (hper _).mp y.2⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl
      map_add' := fun _ _ => rfl }
  let β : Λ.Braiding P hN :=
    { B := AddMonoidHom.mk' (fun a => (B (i a)).comp i.toAddMonoidHom) (fun a b => AddMonoidHom.ext fun c => by
        change B (i (a + b)) (i c) = B (i a) (i c) + B (i b) (i c)
        rw [map_add, map_add, AddMonoidHom.add_apply])
      symm := fun a b => symm _ _
      nondeg := fun a h => i.injective (((injective_iff_map_eq_zero B).mp inj _ (AddMonoidHom.ext fun b => h (i.symm b))).trans (map_zero i).symm)
      shift_B := fun a b => inv _ _ _ _ rfl rfl
      ι_B := fun a p x => (pair a p x _ _ (fun _ => rfl) (fun _ => rfl)).trans (congrArg _ (finsum_congr fun k => by rw [zpow_mul, zpow_natCast])) }
  have hk0 : 0 < P.n * k := by
    rcases Nat.eq_zero_or_pos (P.n * k) with h1 | h1
    · rw [mul_right_comm, h1, zero_mul] at hk; omega
    · exact h1
  have hm : j * (Nat.card A ^ ℓ).factorial * (P.n * k) = N := by rw [hk]; ring
  let κ := β.toCompactification.pow (j * (Nat.card A ^ ℓ).factorial) (P.n * k) hm
  obtain ⟨h0, hK⟩ := Λ.index_le hN
  have hw : ∀ a : P.Orientation, P.η (Additive.ofMul (t ^ (j * (Nat.card A ^ ℓ).factorial))) ∉ a.1 := fun a => D.tv_pow a t (ht a) _ hr0
  have hDw : ∀ z : Lit13.DD P, tr (t ^ (j * (Nat.card A ^ ℓ).factorial)) • z = z := by
    have h1 : ∀ i : ℕ, ∀ z : Lit13.DD P, tr (t ^ (j * i)) • z = z := by
      intro i z
      induction i with
      | zero => rw [mul_zero, pow_zero, tr_one_smul]
      | succ i ih => rw [mul_add, mul_one, pow_add, tr_mul_smul, hjD, ih]
    exact h1 _
  have h1 := Lit13.part1 κ.toCompactification hP hw hDw hk0 (Dvd.intro k rfl) fun M => by
    obtain ⟨z, hz⟩ := κ.exists_periodic hP (fun a => D.tv_pow a _ (hw a) _ hk0) (β.toCompactification.exists_sub_eq h0 hK (Dvd.intro_left j rfl) M)
    exact ⟨M - κ.ι z, z, hz, sub_add_cancel M (κ.ι z)⟩
  have h2 : (t ^ (j * (Nat.card A ^ ℓ).factorial)) ^ (P.n * k) = t ^ N := by rw [← pow_mul, hm]
  rwa [h2] at h1

end Lit15

#print axioms Lit15.literal
