# Machine-checked proofs (Lean 4 with mathlib)

Theorem 5, Theorem A, Corollaries A1 and A2 (for codes with `L = L^⊥`; that this is equivalent to a unique frustration-free ground state is statement 8) and Propositions 13 and 15 of `../solution.md` are proved here, with all definitions, down to the axioms of Lean. In all of them
`(T, S, η, ⟨·,·⟩_a)` is a planon-modular p-theory in the sense of [W] = arXiv:2412.14320v2 (Definitions A.1, A.6, A.12), and the conclusion of the statements 1 to 5 is:
the set `𝒜` of orientations and the groups `C = Q/π(S)` and `W₁ = S/Σ_a S_a` are finite, and `C ≅ Hom(W₁, ℚ/ℤ) ≅ W₁` as abelian groups.

1. **Theorem 5** (`PTheory.constraint_group_dual`), together with Lemma 2(2) (finiteness) and the remark `C ≅ W₁` after its proof. Hypothesis: `S ≅ S^⋆` as `T`-modules,
   where `S^⋆` is the module of functionals `S → ℚ/ℤ` that are local along a translation `t` which lies in none of the planes `a ∈ 𝒜`.
2. **Corollary A1** (`PauliCode.constraint_group_dual`). Hypothesis: `S` is the module of point-like sectors of a translation-invariant Pauli
   stabilizer code with `L = L^⊥`. The Pauli group of the unit cell may be any finite abelian group with a nondegenerate commutation form (qudits
   of any, also different, dimensions; CSS or not). The theorem holds for every planon-modular p-theory on this `S`. The braiding of planons
   satisfies the axioms of a p-theory (`PauliCode.braidingTheory`), and its forms are given by formula (6.1) of `solution.md` (`PauliCode.braidingTheory_pair`), so the corollary holds for the code
   itself (`PauliCode.constraint_group_dual_braiding`): the hypotheses are then `L = L^⊥`, no nonzero fully mobile sector, and that the planon braiding detects every nonzero sector.
   Instead of `L = L^⊥` one can assume that the code has exactly one frustration-free ground state (`PauliCode.constraint_group_dual_of_groundState`; statement 8).
3. **Theorem A** (`NondegBFC.constraint_group_dual`). Hypothesis: for a subgroup `T' ⊂ T` of finite index, `S ≅ H_{-1}(F)` as a `ℤ[T']`-module, where
   `(F, λ)` is a nondegenerate braided fusion complex in the sense of [B] = arXiv:2610.40596v2, Definition 2.23. The braiding may have coefficients in
   `ℝ/ℤ` (as in that definition) or in `ℚ/ℤ` (the convention of [B] after its Section 2; `NondegBFC.constraint_group_dual_rational`).
4. **Proposition 13**, parts 1, 2, 3 (`PTheory.constraint_group_dual_of_compactification`, `PTheory.constraint_group_dual_of_abelian`, `PTheory.constraint_group_dual_of_bounded`). Hypothesis of parts 1 and 2: the translation `w` lies in none of the planes and acts trivially on the finite group `D = Q/π(Σ_a S_a)`, `n ∣ m`, and making `w^m` periodic turns the p-theory into a
   two-dimensional system with nondegenerate braiding (`PTheory.Compactification`, formulas (8.6), (8.7)) in which every anyon, abelian or not, is the product of a `w`-periodic one and one that comes from `S` (part 1), or into a system of abelian anyons, also with nondegenerate braiding (`PTheory.AbelianCompactification`, (8.8)), in which every anyon
   differs from its translate by `w` only by one that comes from `S` (part 2). Hypothesis of part 3: `t` lies in none of the planes, and there is a `K` such that every `r ≥ 1` has a multiple `N` with a system of abelian anyons with nondegenerate braiding as in (8.8) along `t^N` in which the anyons modulo those from `S` form a group of at most `K` elements. This is a statement on p-theories. That a gapped Hamiltonian gives such compactifications is in general a physical assumption. For planon-modular Pauli codes with `L = L^⊥` it is proved in `solution.md`, Section 8, not in Lean.
5. **Proposition 15** (`PTheory.constraint_group_dual_of_lines`) with **Lemma 14** (`LineGroup.sumTranslates_eq_zero_iff`, `LineGroup.exists_sumTranslates_eq`; the bound `|A|^ℓ` is `Lines.index_le`). Hypothesis: the line-like excitations along a translation `t` that lies in none of the planes form a group of
   sequences with values in a finite abelian group `A`, in which membership is decided by pieces of a fixed length, formula (8.10) (`LineGroup`); the sequences with finitely many nonzero entries are the point-like sectors (`Lines`); and for one multiple `N` of `n r`, with an `r` that
   depends only on the p-theory and the group of lines, the sequences with period `N` have a nondegenerate braiding (`Lines.Braiding`). For the p-theory of a general gapped Hamiltonian these are again physical assumptions. For planon-modular Pauli codes with `L = L^⊥` they are proved in `solution.md`, Remark (1) after Proposition 15, not in Lean.
6. **Corollary A2** (`PauliCode.css_constraint_group_dual`). Hypothesis: as in statement 2, and the code is a CSS code (`PauliCode.CSS`): the Pauli group of the unit cell is the direct sum of two subgroups `P_X`, `P_Z` on which the commutation form vanishes, and `L = L_X ⊕ L_Z`.
   Conclusion: `S = S_X ⊕ S_Z` (`PauliCode.CSS.isCompl`), `C` and `W₁` are the direct sums of their `X` and `Z` parts by the natural maps (`PTheory.split_parts`), and `C_X ≅ Hom(W₁^Z, ℚ/ℤ)`, `C_Z ≅ Hom(W₁^X, ℚ/ℤ)`.
7. **Formula (4.3)** (`PTheory.constraint_group_dual_formula`), the explicit form of an isomorphism `C ≅ Hom(W₁, ℚ/ℤ)` under the hypotheses of Theorem 5, together with the existence of the planons `p_a` and of the power `t^j` that occur in it (`PTheory.exists_pow_trivial_W₁`). This isomorphism commutes with translations.
8. **The ground state** (`PauliSystem.unique_groundState_iff`; Section 6 of `solution.md`). Let `L` be a group of Pauli operators modulo phases with a consistent choice of phases (the stabilizers). There is exactly one frustration-free ground state, i.e. one state on the algebra of
   local operators with the value 1 on all stabilizers, if and only if `L = L^⊥`. The algebra of local operators is described by its Pauli operators (`PauliSystem`): unitary operators `W(p)`, one for each Pauli operator modulo phases, that are a basis of the algebra, multiply as the group does up to phases, and commute up to `exp(2πi ω(p, q))`.

The step from the hypotheses of 2 and 3 to that of Theorem 5, the isomorphism `S ≅ S^⋆` for planon-modular `S`, is stated separately (`PauliCode.selfDual`, `NondegBFC.selfDual`).
In statement 3 the translation `t` lies in `T'`, and the isomorphism commutes with the translations in `T'`.
`PC4933/Check.lean` states all these theorems once more, and prints the axioms that are used.

## What has to be read to trust the result
Lean checks the proofs. Only the definitions and the statements in `Check.lean` have to be compared with the sources:

| file | content |
|---|---|
| `PC4933/Defs.lean` | fusion theory, stabilizers, planons, orientations, `S_a`, `W₁`, p-theory, planon-modular, `K_a`, `Q`, `π`, `C`, `S^⋆` |
| `PC4933/Codes.lean` | Pauli codes with `L = L^⊥`, syndromes, the module of point-like sectors |
| `PC4933/Complexes.lean` | the dual complex, tame complexes, nondegenerate braided fusion complexes |
| `PC4933/Braiding.lean`, only `hsum`, `sector`, `IsLoop`, `pgen`, `braidingTheory`, `fusionTheory`, `theory` | small closed loops of a planon, the sum (6.1), the basis of `T_a`, the p-theory of a code |
| `PC4933/Theorem5.lean`, only `FusionTheory.Ta` | the group `T_a` of the translations that fix `S_a` |
| `PC4933/Local.lean`, only `frac` | the embedding `ℤ_n → ℚ/ℤ`, `k ↦ k/n` |
| `PC4933/Compact.lean`, only `Compactification` and `AbelianCompactification` | compactification of a p-theory, (8.6), (8.7), and the case of abelian anyons, (8.8) |
| `PC4933/Lines.lean`, only `LineGroup`, `fin`, `per`, `sumTranslates`, `shift`, `Lines`, `Lines.ι`, `Lines.Braiding` | groups of lines, (8.10), `Y_fin`, `Y^N`, `ι_N`, translation by `t`, the point-like sectors as lines, the form on `Y^N` |
| `PC4933/Css.lean`, only `Coker`, `QuotSum`, `CPart`, `W₁Part`, `Coker.map`, `QuotSum.map`, `CPart.incl`, `W₁Part.incl`, `CSS`, `unviolated`, `SX`, `SZ` | the groups `C` and `W₁` of a submodule of `S` and their natural maps to `C` and `W₁`, CSS codes, the sectors `S_X` and `S_Z` |
| `PC4933/GroundState.lean`, only `ex`, `IsState`, `PauliSystem`, `Stabilizers`, `IsGroundState`, `ofUniqueGroundState` | the phase `exp(2πi x)`, states, the algebra of local operators, stabilizers with phases, frustration-free ground states, the code that belongs to a unique ground state |

This list is complete: it was computed from the compiled files. (`PauliCode.selfDual` itself also uses the abbreviations `SelfDual` and `Coarsening`; `Check.lean` states it without them.)

Differences from the definitions in the sources. All are harmless: every theory of the sources is covered, and `C` and `W₁` are the same groups.
- `n` is any positive integer with `n S = 0`, not necessarily the smallest one.
- `η` is required to map one basis of `T` to a basis of `ℝ³`. For all other bases, and for the injectivity of `η`, this follows.
- `Q` is the product of the `S / K_a`. This is the direct sum, because `𝒜` is finite, which is part of the conclusion.
- The unit normal vectors of [W, Definition A.12], which only fix the signs of the forms, are left out. In Corollary A1 the sign is fixed by the choice of a basis of `T_a`.
- The Pauli group of the unit cell is any finite abelian group with a nondegenerate alternating form; in [B] it is `ℤ_n^{2k}`.
- The braiding `λ` of a BFC is in [B] also antisymmetric, and constant-alternating in degree 0. This is not required here; the theorem holds without it.
- In Theorem A the p-theory is any planon-modular p-theory on the module `S`; no relation between its pairings and `λ` is assumed.
- In Corollary A2 `S_X` is defined as the set of the sectors that have a syndrome which violates no stabilizer of `Z` type. This is the group `L_X^*/im(P_Z)` of `solution.md` (`tests/LitA2conv.lean`); `S_Z` in the same way. `tests/LitA2.lean` derives the corollary in the literal form of `solution.md` from the package.
- `PauliSystem` has fields that follow from the others (`mul_star_self`; `indep` if `ω` is nondegenerate, as for every code). The phases of the stabilizers need not be invariant under translations. "Ground state" means frustration-free ground state, as for Pauli codes in [B, p. 29].
- In Proposition 13 the group of anyons of part 2 is not required to be finite, and `W₁ = W₁^⊥` is not stated, only its consequence `C ≅ Hom(W₁, ℚ/ℤ)`. `tests/Lit13.lean` and `tests/Lit86.lean` derive the literal form of the three parts from the package, with `W₁ = W₁^⊥` for part 1. The same holds for Proposition 15, with `tests/Lit15.lean`. The signs of the forms are those for normal vectors on the side of `w` (or `t`), as in `solution.md`.

**Tests of the definitions** (directory `tests/`, with its own README). The hypotheses can be satisfied, and with nonzero groups: the `ℤ_n` X-cube code, given by its stabilizers, satisfies those of statement 2,
and its complex those of statement 3, with `C ≅ W₁ ≅ ℤ_n³`. It is also a CSS code in the sense of statement 6, with `C_X ≅ W₁^Z ≅ ℤ_n²` and `C_Z ≅ W₁^X ≅ ℤ_n` (`tests/XcubeCss.lean`). For every Pauli code with `L = L^⊥` and a finite Pauli group of the unit cell the algebra of statement 8 exists, and there is exactly one ground state (`tests/GsEveryCode.lean`; for CSS codes, in particular the X-cube code, with explicit phases in `tests/GroundStateCss.lean`). The hypotheses are needed: the X-cube lineon sector alone (`n = 2`) is a planon-modular p-theory with `|C| = 2` and `|W₁| = 4`, so by statement 3 it is not
`H_{-1}` of any nondegenerate BFC. The hypotheses of statement 4 hold for the X-cube p-theory (all `n`, all lengths; `tests/SymmExt.lean`: for every p-theory for which the map `Φ` of Theorem B(3) of `solution.md` is bijective), and for the lineon sector alone (`n = 2`) the condition `n ∣ m` cannot be dropped.
Those of statement 5 hold for the X-cube p-theory as well (all `n`, every `N`; `tests/LinesX.lean`): its lines along `(1,1,1)` are all sequences with values in `ℤ_n⁶`. For the lineon sector alone (`n = 2`) there is a group of lines as well, but no nondegenerate braiding for a suitable `N`, and the conclusion is false (`tests/LinesNeg.lean`).

## The proofs

| file | content |
|---|---|
| `Local` | local functionals (Lemma 3(a), (b)), a cancellation property that replaces formula (2.2) and (★) of Lemma 4, finiteness, duality of finite abelian groups |
| `Core` | Lemma 1(3), (4), Lemma 2(2) (by an induction that does not need Lemma 2(1)), Lemma 4 for the functionals `Φ(x)` of Theorem 5, the two injections of Theorem 5, and formula (4.3), for the algebraic data of a p-theory |
| `Lattice` | the real span of a subgroup of `T ≅ ℤ³` has the dimension of its rank ([W, Corollary A.4]) |
| `Theorem5` | [W, Propositions A.7, A.8], [W, Corollary A.11] for planon-modular theories, Lemma 1(1), (2), Theorem 5, formula (4.3) and its compatibility with translations |
| `OneSided` | one-sided functionals, division by `w - 1`, extension of functionals along maps whose cokernel is killed by a product of such factors |
| `Lat`, `Inverse`, `Truncate` | functionals on lattice modules, cut off to a half space; local functionals extend (inverse polynomials over `ℚ/ℤ` form an injective `ℤ[X]`-module) |
| `Relation` | the duality map `S → S^⋆`; it is natural, which is used for CSS codes |
| `Coarsen` | restriction to a subgroup of finite index does not change `S_a`, `K_a`, `C`, `W₁` |
| `Presented` | a translation `t` transverse to all planes; `S ≅ S^⋆` for a module with a two-sided presentation by lattice modules; Theorem 5 for a subgroup of finite index |
| `Embedding`, `Pauli` | `S ≅ S^⋆` and Corollary A1 for every planon-modular p-theory on the sectors |
| `Braiding` | the planon braiding (6.1) of a Pauli code satisfies the axioms of a p-theory; Corollary A1 for the code itself |
| `Complex`, `BFC` | `S ≅ S^⋆` for complexes, and Theorem A |
| `Compact` | Proposition 13, by the proof of `solution.md`; the isomorphism then comes from two injections and counting instead of Theorem B |
| `Lines` | Lemma 14 and Proposition 15, by the proofs of `solution.md` |
| `Css` | the decomposition of `S`, `C` and `W₁` for a CSS code, and Corollary A2 |
| `GroundState` | statement 8: uniqueness for `L = L^⊥` as in Section 6 of `solution.md`; the functional that is 1 on the stabilizers and 0 on all other Pauli operators is a state; if a Pauli operator `p` outside `L` commutes with all stabilizers, the superposition `φ(b^* a b)/2`, `b = 1 + p`, of this state `φ` and its image under `p` is a second ground state (for a suitable phase of `p`) |

For the statements 2, 3 and 6 the isomorphism `S ≅ S^⋆` is not taken from Propositions 9, 10 and Lemma 7 of `solution.md` (which use Ext groups). It is proved from
the definitions, for planon-modular `S`, in an elementary way. So this is an independent check of what is used from these propositions, not of the propositions themselves. In outline:

* *Setting.* `S = Z/j(P)`, where `P = T →₀ V₀` is a lattice module and `Z` is the kernel of a map between lattice modules. For a Pauli code `P` consists of the
  finitely supported Pauli operators and `Z = L^*` of the syndromes; for a BFC `P = F_0` and `Z = ker(F_{-1} → F_{-2})`. The other input is that `S` is also the group of local
  functionals on `ker j` modulo the restrictions of local functionals on `P` (`ker j = L` for a code; for a BFC this is `S ≅ H_{-1}(D(F))`, the nondegeneracy).
* *Annihilators.* Let `t` be transverse to all planes, and `χu, χv : T → ℤ` with `ker χu ∩ ker χv = ⟨t⟩`. Products `f`, `g` of factors `w_a - 1` with
  `w_a ∈ T_a`, one for each plane, annihilate `S`; the `w_a` can be chosen with `χv(w_a) = 0`, `χu(w_a) ≠ 0` for `f`, and `χv(w_a) ≠ 0` for `g`.
* *One-sided functionals.* Call `φ` one-sided along `χ` if for all `y` and `j` only finitely many `h` with `χ(h) ≤ j` have `φ(h y) ≠ 0`. If `χ(w) ≠ 0`, then `φ = (w - 1) φ'` has exactly one
  solution `φ'` that is one-sided in the same way. Hence a one-sided functional that vanishes on the kernel of a map extends uniquely to a one-sided functional along the map, if the cokernel of the map is
  killed by a product of such factors: `g` with `χ = ±χv`, or `f` with `χ = ±χu` (then only `h ∈ ker χv` are considered).
* *The map.* A local functional `ξ` on `ker j` has one-sided extensions `X`, `X'` to `P` in the two directions of `χv`. Their difference vanishes on `ker j`, and it has one-sided
  extensions `C`, `C'` from `j(P)` to `Z` in the two directions of `χu`. The difference `φ = C - C'` vanishes on `j(P)` and is local along `t`: an element of `S^⋆`. It depends only
  on the class of `ξ`.
* *Surjectivity.* An element `φ` of `S^⋆`, as a functional on `Z`, extends to a functional on a lattice module that is local along `t`. Cutting this into two halves along `χu` gives
  `C`, `C'`; the restriction of `C` to `P`, cut into two halves along `χv`, gives `X`, `X'`; their common restriction to `ker j` is `ξ`.
* *Injectivity.* `S → S^⋆` is a surjective map between finitely generated modules, and planon-modularity gives an injective map `S → S^⋆`
  (the transpose). By a theorem of Orzech, the surjective map is then injective.

For statement 6 let `E` be the projection of the Pauli operators to their `X` part. An operator of `X` type commutes with the stabilizers of `X` type, so on the syndromes `E` corresponds to the projection `E'` onto those
that violate only stabilizers of `Z` type. An element of `S_X` has a syndrome `ξ` with `ξ ∘ E = ξ` on `L`. As the map `S → S^⋆` is natural, its functional `φ` satisfies `φ ∘ E' = φ`, so `φ` vanishes on `S_X`. In the same way the functional of an element of `S_Z`
vanishes on `S_Z`. By formula (4.3) the character of `W₁` that belongs to an element of `C_X` then vanishes on `W₁^X`, and that of an element of `C_Z` on `W₁^Z`. So the isomorphism of Theorem 5 is the direct sum of the two isomorphisms of Corollary A2. (In `solution.md`
the isomorphism `S ≅ S^⋆` comes from Proposition 9, which also respects the decomposition.)

## What is not formalized
- That every finite abelian group with a nondegenerate alternating form is the Pauli group `D × Hom(D, ℚ/ℤ)` of one or several qudits with its usual commutation form. This is well known. For such qudits the tests prove what statement 8 itself leaves to the reader: on a lattice the Pauli operators of finite support span an algebra as described by `PauliSystem` (`tests/GsRealAlgebra.lean`; on finitely many qudits this is the algebra of all matrices, `tests/GsMatrices.lean`), `PauliSystem` determines this algebra (`tests/GsUniqueAlgebra.lean`), and the states with the value 1 on all stabilizers are those that minimize every term of the Hamiltonian (`tests/GsBasics.lean`, `tests/GsProjectors.lean`).
- Propositions 9 and 10 as they are stated (they do not need planon-modularity) with the Lemmas 6 to 8 on Ext groups that are used with them, Lemma 2(1), Lemma 3(c), formula (2.2) and the statement (★). The Lean proof does not need them.
- Formula (4.4), the isomorphism `S^⋆/Σ_a (S^⋆)_a ≅ Hom(C, ℚ/ℤ)` for theories without self-duality (Section 4); Section 8 (except Lemma 14 and Propositions 13 and 15; so not Theorem B and Proposition 12) and Section 9 of `solution.md` (except for the test with the lineon sector at `n = 2`).
- The example after the proof of Theorem 5 in which `C` and `W₁` are not isomorphic as modules over the translations, and formula (4.3) written out for the X-cube model (both in Section 4).
- That replacing `T_a` by a subgroup of finite index does not change the forms (6.1), and that every change of the basis of `T_a` changes them at most by a sign (Section 6; `tests/Basis.lean` treats the three elementary changes of the basis).
- Some remarks that no proof uses: that a deformation of the lattice changes nothing (Section 1), `𝒯_a = 𝒯_{Q_a}` (Section 2), that `S^⋆` does not depend on `t` up to isomorphism (Section 3), and the remarks after Proposition 10.
- That the complex of every Pauli code with `L = L^⊥` is a nondegenerate BFC, so that Corollary A1 is also a case of Theorem A.
- Which gapped Hamiltonians are described by a nondegenerate BFC. This is open: it is Question 1.2 of [B], and the answer expected there is "gapped abelian phases". Conjecture 1.1 of [B] says
  that a braided fusion theory describes a gapped phase if and only if it is nondegenerate.

## How to check it
`./check.sh OUT` compiles the files into the directory `OUT` (one to two minutes), compares the axioms, and ends with `OK: 22 theorems, standard axioms only`. The axioms are `propext`, `Classical.choice` and
`Quot.sound`, the three standard axioms of Lean. The exit status is 0 only if every file compiles without error or warning, no word of a list of suspicious words occurs, and the 22 theorems use the three standard axioms only. This finds mistakes; it is no protection against a file that is made to deceive. `kernel.sh` (below) is stronger.
`tests/check.sh OUT` does the same for the tests (about a minute, 98 theorems).

It needs Lean 4.37.1 and a built copy of mathlib at the tag `v4.37.1` (commit 58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf), whose directory is given by the variable `MATHLIB`.
With a network connection the usual way is

    git clone --depth 1 --branch v4.37.1 https://github.com/leanprover-community/mathlib4 && cd mathlib4 && lake exe cache get
    MATHLIB=$PWD /path/to/solution/lean/check.sh

(not tried in this run). Here the binary cache was not used: Lean came from
https://github.com/leanprover/lean4/releases/tag/v4.37.1 (linux archive, sha256
dd354d8f12414de3ca9c53290c70c38f4272bd6d6c9b659da24fd3438873bea1), mathlib and its eight dependencies were cloned from GitHub at the
revisions of `lake-manifest.json`, and the needed part of mathlib was built from source.

`./kernel.sh OUT` makes two further checks of the compiled files with programs of the same Lean archive (one minute): `leanchecker` runs all proofs of the package once more through Lean's kernel, and `nanoda`,
an independent checker, checks the 22 theorems with everything they use. It prints the axioms that occur (the three above) and `Checked 41881 declarations with no errors`.

## Reviews
All by AI reviewers with a fresh context; no human expert has compared the definitions with the sources.
- `../../reviews/R11_lean.md`: statement 1 is faithful to [W] and to Theorem 5. R11 also wrote the definitions of [W] down again literally and derived Theorem 5 for them.
- `../../reviews/R12_lean_codes_complexes.md`: the statements 2 (for every p-theory on `S`) and 3 are faithful to [B], [W] and `solution.md`.
- `../../reviews/R13_lean_final.md`: the planon braiding of a code (`Braiding.lean`), the separate statements of `S ≅ S^⋆` and the X-cube tests, which were added after these two reviews, are faithful to [W], [B] and `solution.md`. R13 also found two faults of `kernel.sh` and some sentences that
  were not exact. They are corrected. (After this review the scripts, the README files, the header and two of the restatements in `Check.lean` were changed, as R13 had asked, and the four test files of R13 were added. Later `Compact.lean`, the statements on Proposition 13 in `Check.lean` and the tests `CompX`, `Neg4`, `Lit13`, `Lit86`, `SymmExt` were added; see R14 and R15. Then `Lines.lean`, the statements on Lemma 14 and Proposition 15 in `Check.lean` and the tests `Lit15`, `LinesX`, `LinesNeg` were added; see R17. Then `Css.lean`, formula (4.3) in `Core.lean` and `Theorem5.lean`, the naturality of `S → S^⋆` in `Relation.lean`, `Presented.lean` and `Pauli.lean`, their statements in `Check.lean` and the test `XcubeCss` were added; see R21. Last, `GroundState.lean`, its statements in `Check.lean` and the test `GroundStateCss` were added; see R22.)
- `../../reviews/R14_proposition13.md`: a first version of statement 4, for abelian anyons (now the parts 2 and 3), is faithful to `solution.md`. R14 also derived the literal form of the proposition, with `W₁ = W₁^⊥`, and the symmetry of `Φ` (`tests/Lit13.lean`, `tests/SymmExt.lean`).
- `../../reviews/R15_proposition13_general.md`: statement 4 in its present form is faithful to `solution.md`. R15 wrote (8.6) and (8.7) down again literally and derived part 1 for them, with `W₁ = W₁^⊥` (`tests/Lit86.lean`), and repeated all checks of the package. (Of the files that do not concern statement 4 it read only `Defs.lean` and `Check.lean`.)
  After this review one superfluous hypothesis of the test `Lit13.part3` (that the groups `S/(t^N-1)S` are finite) was removed, as R15 had proposed, and R15's literal version was added to the tests. The files of the package itself were not changed.
- `../../reviews/R17_locality_of_lines.md`: statement 5 is faithful to `solution.md`. R17 wrote Proposition 15 down again and derived it from `tests/Lit15.lean`, showed with the lineon sector that the nondegenerate braiding cannot be omitted (`tests/LinesNeg.lean`, added after the review), and repeated all checks of the package. (Of the files
  that do not concern statement 5 it read only `Defs.lean` and parts of `Compact.lean`.)
- `../../reviews/R18_last_changes.md`: compared the descriptions of statements 4 and 5 in this file with the Lean statements; that of statement 4 had left out that `w` acts trivially on `D` (corrected).
- `../../reviews/R19_summaries.md`: the same comparison again; that of statement 4 had also left out the nondegenerate braiding in parts 2 and 3 (corrected).
- `../../reviews/R21_css_lean.md`: the statements 6 and 7 are faithful to `solution.md`. R21 wrote Corollary A2 down again from the text and derived it from the package (`tests/LitA2.lean`, `tests/LitA2conv.lean`, added after the review together with the negative control `tests/NoCss.lean`), compared the 15 older statements by program (unchanged), and repeated all checks of the package. After this review `PTheory.split_parts` was stated with the natural maps, as R21 had proposed; before, it only said that the groups are isomorphic.
- `../../reviews/R22_ground_state_lean.md`: statement 8 is faithful to Section 6 of `solution.md` and to [B, pp. 29, 30]. R22 also wrote ten files of tests (`tests/Gs*.lean`, added after the review): among other things they show that the definition `PauliSystem` is satisfied by the operators on a lattice of qudits, that no condition is missing in it, and that the ground states are the states that minimize every term of the Hamiltonian. (Of the files that do not concern statement 8 R22 read only parts. After the review only one comment in `GroundState.lean` was changed.)
