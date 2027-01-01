import PC4933.Compact
import Lit13

/-!
# (8.6) and (8.7) in the literal form of the text

Written by reviewer R15; copied by the author of the package without R15's parts on two other statements.  `Lit86.Comp` is the definition of a compactification as in `solution.md`: the phases are a
function `e x M`, additive in `x` (no bundled homomorphism), and the sum over the images is a finite sum over `|k| ≤ K` for all large `K`.  `prop13_1`: Proposition 13(1) for this definition, with
`w = t ^ r` and with the conclusion `W₁ = W₁^⊥`.
-/

open Module PC4933 Lit13

noncomputable section

namespace Lit86

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]

/-- (8.6), (8.7) literally -/
structure Comp (P : PTheory T S) (w : T) (m : ℕ) (X : Type*) where
  ne : Nonempty X
  τ : X → X
  act : X → S → X
  e : S → X → QZ
  add : ∀ x y M, e (x + y) M = e x M + e y M
  tr1 : ∀ x M, e (tr w • x) (τ M) = e x M
  tr2 : ∀ x M, e x M = e (tr (w ^ m) • x) M
  fus : ∀ (a : P.Orientation) (p : P.planonModule a) (x : S) (M : X), ∃ K₀ : ℕ, ∀ K : ℕ, K₀ ≤ K →
    e p (act M x) = e p M + frac P.n (∑ k ∈ Finset.Icc (-(K : ℤ)) K, P.pair a (tr (w ^ ((m : ℤ) * k)) • p) x)
  det : ∀ x, (∀ M, e x M = 0) → x ∈ LinearMap.range (dif (w ^ m) : S →ₗ[MonoidAlgebra ℤ T] S)

variable {P : PTheory T S} {w : T} {m : ℕ} {X : Type*}

/-- finite sums over `|k| ≤ K`, `K` large, are the `finsum` of the package -/
theorem sum_eq (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1) (hm : 0 < m) (a : P.Orientation) (p : P.planonModule a) (x : S) (K₀ : ℕ) :
    ∃ K : ℕ, K₀ ≤ K ∧ ∑ k ∈ Finset.Icc (-(K : ℤ)) K, P.pair a (tr (w ^ ((m : ℤ) * k)) • p) x = ∑ᶠ k : ℤ, P.pair a (tr ((w ^ m) ^ k) • p) x := by
  have hW : P.eta (w ^ m) ∉ a.1 := by
    intro h
    rw [P.eta_pow] at h
    exact hw a ((Submodule.smul_mem_iff _ (by exact_mod_cast hm.ne')).mp h)
  have hfin : {k : ℤ | P.pair a (tr ((w ^ m) ^ k) • p) x ≠ 0}.Finite := by
    have h1 := (PTheory.isLocal_pair (P := P) hW p x).preimage (f := fun k : ℤ => -k) (fun a _ b _ hab => neg_injective hab)
    refine h1.subset fun k hk => ?_
    simp only [Set.mem_preimage, Set.mem_ofPred_eq] at hk ⊢
    rwa [PTheory.pair_move, ← zpow_neg] at hk
  obtain ⟨u, hu⟩ := hfin.bddAbove
  obtain ⟨l, hl⟩ := hfin.bddBelow
  refine ⟨max K₀ (max u.natAbs l.natAbs), le_max_left _ _, ?_⟩
  have h2 : ∀ k : ℤ, P.pair a (tr (w ^ ((m : ℤ) * k)) • p) x = P.pair a (tr ((w ^ m) ^ k) • p) x := fun k => by rw [zpow_mul, zpow_natCast]
  rw [Finset.sum_congr rfl fun k _ => h2 k]
  refine (finsum_eq_sum_of_support_subset _ fun k hk => ?_).symm
  have hu' := hu hk
  have hl' := hl hk
  have e1 : u.natAbs ≤ max K₀ (max u.natAbs l.natAbs) := (le_max_left _ _).trans (le_max_right _ _)
  have e2 : l.natAbs ≤ max K₀ (max u.natAbs l.natAbs) := (le_max_right _ _).trans (le_max_right _ _)
  rw [Finset.coe_Icc, Set.mem_Icc]
  constructor <;> omega

def Comp.toC (L : Comp P w m X) (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1) (hm : 0 < m) : P.Compactification w m X where
  fuse := L.act
  τ := L.τ
  e M := AddMonoidHom.mk' (fun x => L.e x M) (fun x y => L.add x y M)
  e_tr M x := L.tr1 x M
  e_per M x := (L.tr2 x M).symm
  e_fuse a p x M := by
    obtain ⟨K₀, h⟩ := L.fus a p x M
    obtain ⟨K, hK, hs⟩ := sum_eq hw hm a p x K₀
    change L.e p (L.act M x) = L.e p M + _
    rw [h K hK, hs]
  detect x h := by
    obtain ⟨y, hy⟩ := L.det x h
    exact ⟨y, hy.symm⟩

/-- Proposition 13(1), literally: `w = t ^ r` acts trivially on `D`, `n ∣ m`, every anyon is `M₀ · z` with `τ M₀ = M₀`; then `q ∈ W₁^⊥ ↔ q ∈ W₁` (δ from (8.2) with `g = w ^ m`), and `C ≅ Hom(W₁, ℚ/ℤ)`. -/
theorem prop13_1 (hP : P.PlanonModular) [Fintype P.Orientation] (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1) (r : ℕ) (hr : 1 ≤ r) (m : ℕ) (hm : 1 ≤ m)
    (hD : ∀ z : DD P, tr (t ^ r) • z = z) (hn : P.n ∣ m) (L : Comp P (t ^ r) m X) (hU : ∀ M : X, ∃ M₀ : X, ∃ z : S, M = L.act M₀ z ∧ L.τ M₀ = M₀) :
    (∀ q : P.Q, ∃ p : ∀ a, P.planonModule a, ∀ a, (P.K a).mkQ (p a : S) = tr ((t ^ r) ^ m) • q a - q a) ∧
    (∀ (q : P.Q) (p : ∀ a, P.planonModule a), (∀ a, (P.K a).mkQ (p a : S) = tr ((t ^ r) ^ m) • q a - q a) →
      ((∀ x : S, ∑ a, ∑ᶠ k : ℤ, P.pair a (tr (((t ^ r) ^ m) ^ k) • p a) x = 0) ↔ q ∈ LinearMap.range P.π)) ∧
    Nonempty (P.C ≃+ (P.W₁ →+ QZ)) := by
  have := L.ne
  have hw : ∀ a : P.Orientation, P.η (Additive.ofMul (t ^ r)) ∉ a.1 := fun a => (P.coreData hP).tv_pow a t (ht a) r hr
  exact part1 (L.toC hw hm) hP hw hD hm hn fun M => by
    obtain ⟨M₀, z, h1, h2⟩ := hU M
    exact ⟨M₀, z, h2, h1.symm⟩

end Lit86

#print axioms Lit86.prop13_1
