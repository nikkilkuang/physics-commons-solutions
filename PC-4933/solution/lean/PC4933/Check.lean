import PC4933.Braiding
import PC4933.BFC
import PC4933.Compact
import PC4933.Lines
import PC4933.Css
import PC4933.GroundState

/-!
# What has been proved

The statements of the main theorems once more, and the axioms on which the proofs depend (the three standard axioms of Lean; `sorryAx` would
appear here if a proof had a gap).  All definitions that occur in the statements are in `Defs.lean`, `Codes.lean` and `Complexes.lean`, except those for the
planon braiding of a code: `sector`, `IsLoop`, `pgen`, `fusionTheory`, `braidingTheory`, `theory` in `Braiding.lean`, the group `Ta` in `Theorem5.lean`,
`frac : ℤ_n → ℚ/ℤ` in `Local.lean`, the structures `Compactification` and `AbelianCompactification` in `Compact.lean`, `LineGroup`, `Lines`, `Lines.Braiding` in `Lines.lean`, for CSS codes `Coker`, `QuotSum`, `CPart`,
`W₁Part` with the natural maps `Coker.map`, `QuotSum.map`, `CPart.incl`, `W₁Part.incl`, and `CSS`, `unviolated`, `SX`, `SZ` in `Css.lean`, and for the ground state `ex`, `IsState`, `PauliSystem`, `Stabilizers`, `IsGroundState`, `ofUniqueGroundState` in `GroundState.lean`.
-/

open PC4933

/-- **Theorem 5** of `solution.md`: `S ≅ S^⋆` implies `C ≅ Hom(W₁, ℚ/ℤ) ≅ W₁`. -/
example {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]
    -- a planon-modular p-theory `(T, S, η, ⟨·,·⟩_a)`, [W, Definitions A.1, A.6, A.12]
    (P : PTheory T S) (hP : P.PlanonModular)
    -- a translation `t` that lies in none of the planes `a ∈ 𝒜`
    (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1)
    -- an isomorphism `S ≅ S^⋆` of `T`-modules, `T` acting on functionals by `(g φ)(y) = φ(g⁻¹ y)`
    (Φ : S ≃+ localDual S t) (hΦ : ∀ (g : T) (x y : S), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  P.constraint_group_dual hP t ht Φ hΦ

/-- **`S ≅ S^⋆` for Pauli codes with `L = L^⊥`**: the hypothesis of Theorem 5 holds for every planon-modular p-theory on the point-like sectors.  (In `solution.md`
this follows from Proposition 9 and Lemma 7.) -/
example {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] [Finite P₀] (c : PauliCode T P₀) (P : PTheory T c.Sectors) (hP : P.PlanonModular) :
    ∃ t : T, (∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1) ∧
      ∃ Φ : c.Sectors ≃+ localDual c.Sectors t, ∀ (g : T) (x y : c.Sectors), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y) :=
  c.selfDual P hP

/-- **Corollary A1** of `solution.md`: Pauli codes with `L = L^⊥`. -/
example {T P₀ : Type*} [CommGroup T]
    -- the Pauli operators of a unit cell, a finite abelian group
    [AddCommGroup P₀] [Finite P₀]
    -- a translation-invariant Pauli code with `L = L^⊥`
    (c : PauliCode T P₀)
    -- a planon-modular p-theory whose module `S` consists of the point-like sectors of the code
    (P : PTheory T c.Sectors) (hP : P.PlanonModular) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  c.constraint_group_dual P hP

/-- **Corollary A1**, stated for the code alone.  `T ≅ ℤ³` with basis `b` is embedded in `ℝ³` by `η`; there are no nonzero fully mobile sectors; `e a` is a basis of the
group `T_a` of translations of the plane `a`.  `c.theory b η hη hmob e` is the p-theory whose forms are the braiding of planons, formula (6.1) of `solution.md`. -/
example {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] [Finite P₀] (c : PauliCode T P₀)
    (b : Module.Basis (Fin 3) ℤ (Additive T)) (η : Additive T →+ (Fin 3 → ℝ)) (hη : LinearIndependent ℝ (η ∘ b))
    (hmob : ∀ x : c.Sectors, Nonempty ((stab x : Subgroup T) ≃* Multiplicative (Fin 3 → ℤ)) → x = 0)
    (e : ∀ a : (c.fusionTheory b η hη hmob).Orientation, (c.fusionTheory b η hη hmob).Ta a ≃* Multiplicative (Fin 2 → ℤ))
    -- the braiding of planons detects every nonzero sector
    (hP : (c.theory b η hη hmob e).PlanonModular) :
    Finite (c.theory b η hη hmob e).Orientation ∧ Finite (c.theory b η hη hmob e).C ∧ Finite (c.theory b η hη hmob e).W₁ ∧
      Nonempty ((c.theory b η hη hmob e).C ≃+ ((c.theory b η hη hmob e).W₁ →+ QZ)) ∧ Nonempty ((c.theory b η hη hmob e).C ≃+ (c.theory b η hη hmob e).W₁) :=
  c.constraint_group_dual_braiding b η hη hmob e hP

/-- Formula (6.1), the braiding of a planon `p` with the sector of the syndrome `ζ`: `u₁`, `u₂` move the syndrome `ξ` of `p` by the basis `h₁`, `h₂` of `T_a`
(`c.IsLoop`: they create `(1 - h₁) ξ` and `(1 - h₂) ξ`, and `l = (1 - h₂) u₁ - (1 - h₁) u₂` is a stabilizer, the small closed loop). -/
example {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] [Finite P₀] (c : PauliCode T P₀) (F : FusionTheory T c.Sectors)
    (e : ∀ a : F.Orientation, F.Ta a ≃* Multiplicative (Fin 2 → ℤ)) (a : F.Orientation) (p : F.planonModule a)
    (ξ : LocDual T c.L) (u₁ u₂ : Lat T P₀) (l : c.L) (h : c.IsLoop (PauliCode.pgen (e a) 0) (PauliCode.pgen (e a) 1) ξ u₁ u₂ l) (hp : c.sector ξ = p)
    (ζ : LocDual T c.L) :
    frac (AddMonoid.exponent P₀) ((c.braidingTheory F e).pair a p (c.sector ζ)) = ∑ᶠ h : F.Ta a, (ζ : Dual c.L) (tr (h : T) • l) :=
  c.braidingTheory_pair F e a p h hp ζ

/-- every planon has such a loop, so formula (6.1) determines the form -/
example {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] (c : PauliCode T P₀) (h₁ h₂ : T) (p : c.Sectors) (h1 : tr h₁ • p = p) (h2 : tr h₂ • p = p) :
    ∃ ξ u₁ u₂ l, c.IsLoop h₁ h₂ ξ u₁ u₂ l ∧ c.sector ξ = p :=
  c.exists_loop h1 h2

/-- **`S ≅ S^⋆` for nondegenerate braided fusion complexes**, with respect to the translations in `T'`; the hypotheses are explained in the next statement.
(In `solution.md` this follows from Proposition 10 and Lemma 7.) -/
example {T : Type u} {S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (T' : Subgroup T) [T'.FiniteIndex] (B : NondegBFC T' RZ)
    (e : B.F.homology (-1) ≃+ S) (he : ∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T) • e x) :
    ∃ t : T', (∀ a : P.Orientation, P.η (Additive.ofMul (t : T)) ∉ a.1) ∧
      ∃ Φ : S ≃+ localDual S (t : T), ∀ (g : T') (x y : S), (Φ (tr (g : T) • x)).1 y = (Φ x).1 (tr (g : T)⁻¹ • y) :=
  NondegBFC.selfDual P hP T' B e he

/-- The same for rational BFCs. -/
example {T : Type u} {S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (T' : Subgroup T) [T'.FiniteIndex] (B : NondegBFC T' QZ)
    (e : B.F.homology (-1) ≃+ S) (he : ∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T) • e x) :
    ∃ t : T', (∀ a : P.Orientation, P.η (Additive.ofMul (t : T)) ∉ a.1) ∧
      ∃ Φ : S ≃+ localDual S (t : T), ∀ (g : T') (x y : S), (Φ (tr (g : T) • x)).1 y = (Φ x).1 (tr (g : T)⁻¹ • y) :=
  NondegBFC.selfDual_rational P hP T' B e he

/-- **Theorem A** of `solution.md`: nondegenerate braided fusion complexes. -/
example {T : Type u} {S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]
    -- a planon-modular p-theory
    (P : PTheory T S) (hP : P.PlanonModular)
    -- a subgroup `T' ⊂ T` of finite index and a nondegenerate braided fusion complex `(F, λ)` over `ℤ[T']`, with coefficients `ℝ/ℤ` as in [B, Definition 2.23]
    (T' : Subgroup T) [T'.FiniteIndex] (B : NondegBFC T' RZ)
    -- an isomorphism `H_{-1}(F) ≅ S` of `ℤ[T']`-modules
    (e : B.F.homology (-1) ≃+ S) (he : ∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T) • e x) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  NondegBFC.constraint_group_dual P hP T' B e he

/-- The same for rational BFCs (coefficients `ℚ/ℤ`, the convention of [B] after its Section 2). -/
example {T : Type u} {S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (T' : Subgroup T) [T'.FiniteIndex] (B : NondegBFC T' QZ)
    (e : B.F.homology (-1) ≃+ S) (he : ∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T) • e x) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  NondegBFC.constraint_group_dual_rational P hP T' B e he

/-- **Proposition 13(1)** of `solution.md`: two-dimensional modularity.  This is a statement on p-theories; whether a Hamiltonian gives such a compactification is not part of it. -/
example {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]
    -- a planon-modular p-theory
    (P : PTheory T S) (hP : P.PlanonModular)
    -- a translation `w` that lies in none of the planes and acts trivially on `D = Q / π(Σ_a S_a)`
    (w : T) (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1)
    (hD : ∀ q : P.Q, ∃ p ∈ ⨆ a, P.planonModule a, P.π p = tr w • q - q)
    -- a length `m > 0` divisible by `n`
    (m : ℕ) (hm : 0 < m) (hn : P.n ∣ m)
    -- a two-dimensional system obtained by identifying `w ^ m` with the identity; `X` is the set of the types of its anyons, abelian or not
    (X : Type*) [Nonempty X] (κ : P.Compactification w m X)
    -- every anyon is the product of a `w`-periodic one and one that comes from a point-like sector
    (hU : ∀ M : X, ∃ (M₀ : X) (z : S), κ.τ M₀ = M₀ ∧ κ.fuse M₀ z = M) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  PTheory.constraint_group_dual_of_compactification hP hw hD hm hn κ hU

/-- **Proposition 13(2)** of `solution.md`: all anyons are abelian, `A` is the group that they form, and every anyon differs from its translate by `w` only by a point-like sector. -/
example {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (w : T) (hw : ∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1) (hD : ∀ q : P.Q, ∃ p ∈ ⨆ a, P.planonModule a, P.π p = tr w • q - q)
    (m : ℕ) (hm : 0 < m) (hn : P.n ∣ m) (A : Type*) [AddCommGroup A] (κ : P.AbelianCompactification w m A) (hU : ∀ M : A, ∃ y : S, κ.τ M - M = κ.ι y) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  PTheory.constraint_group_dual_of_abelian hP hw hD hm hn κ hU

/-- **Proposition 13(3)** of `solution.md`: every `r > 0` has a multiple `N` for which there is such a system along `t ^ N`, with abelian anyons, whose anyons modulo those from point-like
sectors form a group of at most `K` elements. -/
example {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1) (K : ℕ)
    (h : ∀ r : ℕ, 0 < r → ∃ N : ℕ, 0 < N ∧ r ∣ N ∧ ∃ (A : Type u) (_ : AddCommGroup A) (κ : P.AbelianCompactification t N A), κ.ι.range.index ≠ 0 ∧ κ.ι.range.index ≤ K) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  PTheory.constraint_group_dual_of_bounded hP t ht K h

/-- **Lemma 14** of `solution.md`.  `Y` is a group of sequences with values in `A`, invariant under translations, in which membership is decided by pieces of length `ℓ`. -/
example {A : Type*} [AddCommGroup A] (Y : LineGroup A) {N : ℕ} (hN : 0 < N) :
    (∀ y ∈ Y.lines, {k | y k ≠ 0}.Finite → ((∀ k, ∑ᶠ j : ℤ, y (k - N * j) = 0) ↔ ∃ s ∈ Y.lines, {k | s k ≠ 0}.Finite ∧ ∀ k, y k = s (k - N) - s k)) ∧
    (∀ z ∈ Y.lines, (∀ k, z (k - N) = z k) → ∀ k : ℤ, (∀ i, k ≤ i → i < k + Y.ℓ → z i = 0) → ∃ s ∈ Y.lines, {k | s k ≠ 0}.Finite ∧ ∀ k, z k = ∑ᶠ j : ℤ, s (k - N * j)) :=
  ⟨fun _ hy hf => ⟨fun h => by
      obtain ⟨s, hs, h1⟩ := (LineGroup.sumTranslates_eq_zero_iff hN ⟨hy, hf⟩).mp (funext h)
      exact ⟨s, hs.1, hs.2, h1⟩, fun ⟨s, hs, hs', h⟩ => congrFun ((LineGroup.sumTranslates_eq_zero_iff hN ⟨hy, hf⟩).mpr ⟨s, ⟨hs, hs'⟩, h⟩)⟩,
    fun _ hz hp _ h => by
      obtain ⟨s, hs, h1⟩ := LineGroup.exists_sumTranslates_eq hN ⟨hz, hp⟩ h
      exact ⟨s, hs.1, hs.2, congrFun h1⟩⟩

/-- **Proposition 15** of `solution.md`: the line-like excitations along `t` are determined by their pieces of a fixed length. -/
example {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    -- a translation `t` that lies in none of the planes
    (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1)
    -- a group `Λ` of lines along `t` with local types in a finite abelian group `A`; the lines that are trivial outside a bounded piece are the elements of `S`
    (A : Type*) [AddCommGroup A] [Finite A] (Λ : Lines S t A) :
    -- there is an `r` such that one multiple `N` of `n r` is enough, for which the lines with period `N` have a nondegenerate braiding
    ∃ r : ℕ, 0 < r ∧ ∀ (N : ℕ) (hN : 0 < N), P.n * r ∣ N → Nonempty (Λ.Braiding P hN) →
      Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  PTheory.constraint_group_dual_of_lines hP ht Λ

/-- **Theorem 5, explicit form** (Section 4 of `solution.md`).  The isomorphism `C ≅ Hom(W₁, ℚ/ℤ)` can be given by formula (4.3), and then it commutes with translations.
The hypotheses are those of Theorem 5. -/
example {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (t : T) (ht : ∀ a : P.Orientation, P.η (Additive.ofMul t) ∉ a.1)
    (Φ : S ≃+ localDual S t) (hΦ : ∀ (g : T) (x y : S), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) :
    -- some power `t ^ j`, `j > 0`, acts trivially on `W₁`
    (∃ j : ℕ, 0 < j ∧ ∀ w : P.W₁, tr (t ^ j) • w = w) ∧
    ∀ j : ℕ, 0 < j → (∀ w : P.W₁, tr (t ^ j) • w = w) →
      -- then `(t ^ j - 1) s` is for every `s` a sum of planons `p_a ∈ S_a`
      (∀ s : S, ∃ p : ∀ a, P.planonModule a, ∑ᶠ a, (p a : S) = tr (t ^ j) • s - s) ∧
      ∃ e : P.C ≃+ (P.W₁ →+ QZ),
        -- the class of `(π_a(x_a))_a` corresponds to the character `s ↦ Σ_a Σ_k β(x_a, t^{jk} p_a)` with `β(x, y) = Φ(x)(y)`, for every choice of the `p_a`
        (∀ (x : P.Orientation → S) (s : S) (p : ∀ a, P.planonModule a), ∑ᶠ a, (p a : S) = tr (t ^ j) • s - s →
          e ((LinearMap.range P.π).mkQ fun a => (P.K a).mkQ (x a)) ((⨆ a, P.planonModule a).mkQ s) = ∑ᶠ a, ∑ᶠ k : ℤ, (Φ (x a)).1 (tr ((t ^ j) ^ k) • (p a : S))) ∧
        -- translations act on characters by `(g χ)(w) = χ(g⁻¹ w)`
        ∀ (g : T) (c : P.C) (w : P.W₁), e (tr g • c) w = e c (tr g⁻¹ • w) :=
  ⟨P.exists_pow_trivial_W₁ hP t ht Φ hΦ, fun _ hj hW => P.constraint_group_dual_formula hP t ht Φ hΦ hj hW⟩

/-- **CSS codes.**  `h : c.CSS` are the data of a CSS code: the Pauli operators of the unit cell are the direct sum of two subgroups `PX`, `PZ` on which the commutation form vanishes, and
`L = L_X ⊕ L_Z`.  `h.SX` consists of the sectors that violate only stabilizers of `X` type, `h.SZ` of those that violate only stabilizers of `Z` type.  `S`, `C` and `W₁` are the direct sums of their
`X` and `Z` parts; `P.CPart M` and `P.W₁Part M` are the groups `C` and `W₁` of a submodule `M` of `S` with the submodules `M ∩ K_a` and `M ∩ S_a`, and `PTheory.CPart.incl P M`, `PTheory.W₁Part.incl P M`
are the maps to `C` and `W₁` that the inclusion of `M` induces. -/
example {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] (c : PauliCode T P₀) (h : c.CSS) (P : PTheory T c.Sectors) (hP : P.PlanonModular) :
    IsCompl h.SX h.SZ ∧
      Function.Bijective (fun u : P.CPart h.SX × P.CPart h.SZ => PTheory.CPart.incl P h.SX u.1 + PTheory.CPart.incl P h.SZ u.2) ∧
      Function.Bijective (fun u : P.W₁Part h.SX × P.W₁Part h.SZ => PTheory.W₁Part.incl P h.SX u.1 + PTheory.W₁Part.incl P h.SZ u.2) :=
  ⟨h.isCompl, PTheory.split_parts hP h.isCompl⟩

/-- **Corollary A2** of `solution.md`: for a CSS code with `L = L^⊥` and a planon-modular p-theory on its point-like sectors, `C_X ≅ Hom(W₁^Z, ℚ/ℤ)` and `C_Z ≅ Hom(W₁^X, ℚ/ℤ)`. -/
example {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] [Finite P₀] (c : PauliCode T P₀) (h : c.CSS) (P : PTheory T c.Sectors) (hP : P.PlanonModular) :
    Nonempty (P.CPart h.SX ≃+ (P.W₁Part h.SZ →+ QZ)) ∧ Nonempty (P.CPart h.SZ ≃+ (P.W₁Part h.SX →+ QZ)) :=
  c.css_constraint_group_dual h P hP

/-- **Corollary A2**, stated for the code alone, with its own planon braiding (6.1); the hypotheses are those of Corollary A1. -/
example {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] [Finite P₀] (c : PauliCode T P₀) (h : c.CSS)
    (b : Module.Basis (Fin 3) ℤ (Additive T)) (η : Additive T →+ (Fin 3 → ℝ)) (hη : LinearIndependent ℝ (η ∘ b))
    (hmob : ∀ x : c.Sectors, Nonempty ((stab x : Subgroup T) ≃* Multiplicative (Fin 3 → ℤ)) → x = 0)
    (e : ∀ a : (c.fusionTheory b η hη hmob).Orientation, (c.fusionTheory b η hη hmob).Ta a ≃* Multiplicative (Fin 2 → ℤ))
    (hP : (c.theory b η hη hmob e).PlanonModular) :
    Nonempty ((c.theory b η hη hmob e).CPart h.SX ≃+ ((c.theory b η hη hmob e).W₁Part h.SZ →+ QZ)) ∧
      Nonempty ((c.theory b η hη hmob e).CPart h.SZ ≃+ ((c.theory b η hη hmob e).W₁Part h.SX →+ QZ)) :=
  c.css_constraint_group_dual h _ hP

/-- **The ground state** (Section 6 of `solution.md`).  `𝒲 : PauliSystem ω A` is the algebra `A` of local operators with its Pauli operators `W p`; `σ : 𝒲.Stabilizers L` is a consistent choice of
phases for the stabilizers; `σ.IsGroundState φ` means that `φ` is a state with the value `1` on all stabilizers.  There is exactly one such state if and only if `L = L^⊥`. -/
example {P : Type*} [AddCommGroup P] {ω : P → P → QZ} {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] (𝒲 : PauliSystem ω A) (L : AddSubgroup P)
    (σ : 𝒲.Stabilizers L) : (∃! φ : A →ₗ[ℂ] ℂ, σ.IsGroundState φ) ↔ ∀ p, p ∈ L ↔ ∀ l ∈ L, ω l p = 0 :=
  PauliSystem.unique_groundState_iff σ

/-- **Corollary A1** with the hypothesis that the code has a unique frustration-free ground state. -/
example {T P₀ : Type*} [CommGroup T] [AddCommGroup P₀] [Finite P₀]
    -- the commutation form of the Pauli operators of a unit cell
    (ω₀ : P₀ →+ P₀ →+ QZ) (alt : ∀ x, ω₀ x x = 0) (nondeg : ∀ x, (∀ y, ω₀ x y = 0) → x = 0)
    -- the stabilizers: a translation-invariant group of Pauli operators of finite support, modulo phases
    (L : Submodule (MonoidAlgebra ℤ T) (Lat T P₀))
    -- the algebra of local operators, and a consistent choice of the phases of the stabilizers
    {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] (𝒲 : PauliSystem (comm (T := T) ω₀) A) (σ : 𝒲.Stabilizers L.toAddSubgroup)
    -- there is exactly one frustration-free ground state
    (h : ∃! φ : A →ₗ[ℂ] ℂ, σ.IsGroundState φ)
    -- a planon-modular p-theory whose module `S` consists of the point-like sectors of the code
    (P : PTheory T (PauliCode.ofUniqueGroundState ω₀ alt nondeg L 𝒲 σ h).Sectors) (hP : P.PlanonModular) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  PauliCode.constraint_group_dual_of_groundState ω₀ alt nondeg L 𝒲 σ h P hP

#print axioms PTheory.constraint_group_dual
#print axioms PauliCode.selfDual
#print axioms PauliCode.constraint_group_dual
#print axioms PauliCode.constraint_group_dual_braiding
#print axioms PauliCode.braidingTheory_pair
#print axioms NondegBFC.selfDual
#print axioms NondegBFC.selfDual_rational
#print axioms NondegBFC.constraint_group_dual
#print axioms NondegBFC.constraint_group_dual_rational
#print axioms PTheory.constraint_group_dual_of_compactification
#print axioms PTheory.constraint_group_dual_of_abelian
#print axioms PTheory.constraint_group_dual_of_bounded
#print axioms LineGroup.sumTranslates_eq_zero_iff
#print axioms LineGroup.exists_sumTranslates_eq
#print axioms PTheory.constraint_group_dual_of_lines
#print axioms PTheory.exists_pow_trivial_W₁
#print axioms PTheory.constraint_group_dual_formula
#print axioms PauliCode.CSS.isCompl
#print axioms PTheory.split_parts
#print axioms PauliCode.css_constraint_group_dual
#print axioms PauliSystem.unique_groundState_iff
#print axioms PauliCode.constraint_group_dual_of_groundState
