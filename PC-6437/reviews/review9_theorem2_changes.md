> **Header note (added for the submission).** Report of review 9 of the first run: a fresh-context review by another
> instance of the same AI model (Claude Opus 5.6), not an independent review. It checked the changes to Theorem 2 of an
> earlier text, which is now Theorem 2 of the supplement and, revised, Theorem 2 of `../solution/strict_v2.md`. It is
> included because the supplement and `strict_v2.md` (remark at the end of 2.16) cite it. Unchanged below the line
> except that the container path of the run folder is removed (`../EDITS.md`). Its scripts are in `scratch9/`; the
> frozen input `reviews/input8/` that it names is not included. Its session is
> `../trace/subagents/review9_theorem2_changes-adabb0df1e103126c/`.

---

**Verdict: correct.** (Section 2 proves Theorem 2 with the weakened hypothesis (A), given Theorem 1. I found no gap; all issues below are presentation.)

# Review 9: Theorem 2, changes since review 7

Reviewed file: `reviews/input8/solution_with_theorem4.md` (snapshot, line numbers refer to it), Section 2 and the statements about Theorem 2 in Section 0. Work done 2026-12-30, 20:36-21:10 UTC.
Not reviewed: Theorem 1 (taken as proved), Sections 3 and 4, novelty. Review 7 was read only after I had my own opinion; it agrees with mine, and all its points are resolved in the new text.

## 0. Short answers

- **(a)** The sign of `H` is really used in two ways only: `H(p)+H(q) > 0` at every contact (Lemma 2.1(iv), local structure in 2.11), and `H > 0` at points over the closure of a cavity (Lemma 2.8(iv)). The weakened (A) gives exactly this. It suffices everywhere.
- **(b)** All corrected passages are correct and complete.
- **(c)** The example is correct. "Small `s`" is needed: on my grid `H > 0` on both sheets for `s <= 0.005`, and it fails at `s = 0.006`.
- **(d)** Yes: cases (A) and (B), the examples and the conclusion about the target are proved, given Theorem 1.
- **(e)** Nothing in Section 2 is claimed without proof. The one expectation (a pillar inside the cavity) is marked as unchecked; my computation supports it.
- **Bonus (optional, Section 3):** `H >= 0` on the walls of the cavities is enough, which removes one of the two open alternatives in Case I. And there is an example (one piece of it checked only numerically) with `H > 0` on *all* of `S^2` that seals a cavity and violates (B).

## 1. Issues

No fatal, major or minor issue. All of the following are **presentation**.

1. **Line 37, Theorem 2(A), the parenthesis** "(on the walls of the cavities and at the contacts on their rims)". "Rim" is not defined, and the formal condition also contains contacts in the closure of a cavity that seal nothing (for example two walls of the same cavity that touch at a point). *Fix:* "(on the walls of the cavities and at all contacts in their closures)".

2. **Lines 395-396, Lemma 2.8(iv): the index `a` has two meanings.** `y` is a boundary point of "some `W_a`", and then "if `y ∈ Γ_a`, `a ≠ j`". Read with the same `a`, the case `y ∈ Γ_b` with `π(b) = a` is missing. The argument is right for every edge other than `Γ_j`. *Fix:* "if `y ∈ Γ_b` with `b ≠ j`".

3. **Lines 473, 494, 530: other components of `W_t`.** The text shows that `W_1,…,W_m` are components of `W_t`, and 2.16 then treats "the unbounded component" and "`W_j`". It never says that there are no others. This is harmless: `ĝ_t = δ` and `ρ' = 0` on the rest of `Ŵ_t` by definition, so `R(g¹) >= 0` holds there too, and Lemma 2.13(a) uses only the part of `W_t` next to `S_1`, which is joined to infinity by the set `𝒜`.
   *Fix:* in line 530 write "In the rest of `W_t`". Or, better, simplify 2.14: in case (A) one may take `F_t = ψ_t∘F`, where `Y = φν` with `supp φ ⊂ int 𝒱^+`, and `ψ_t` is the diffeomorphism `f(x)+rν(x) -> f(x)+(r+tφ(x)χ(r))ν(x)` near `f(supp φ)` (`χ` a cutoff in `r`, `χ = 1` near `0`), extended by the identity. A neighbourhood of `f(supp φ)` meets no other part of `f(S^2)`, so `F_t|_{S^2} = f_t`.
   Then Lemma 2.4, `D_t = ψ_t(D)`, `W_t = ψ_t(R^3 \ K)`, "the cavities are components" and "there are no others" are immediate, and the degree argument is not needed.

4. **Line 371**: "this is where `H > 0` is used" is no longer accurate. *Fix:* "this is where the second condition in (A) is used".

5. **Lines 367, 540-542: the example does not have `H > 0` on all of `S^2`.** On the outer faces of thin layers `H < 0` somewhere: to first order the outer face of a layer of thickness `τ` has `H = -(Δ_S+|A_S|²)(s w_S+τ)`, and a positive function with `(Δ_S+|A_S|²)u < 0` does not exist on this disc, because it is unstable (it contains `r <= 1` in its interior).
   The older text said that sealed cavities with `H > 0` everywhere were not known to exist. That sentence is gone, and a reader may now think that the remark settles it for the headline case `H > 0`. *Fix:* say it in one sentence, or use the stronger example in Section 3.2.

6. **Line 540**: the orientation of `N_S` is not given, but line 543 uses that its third component is `+1/3` on the contact curve. *Fix:* `N_S = (2u, 2v, r²-1)/(1+r²)`. Also useful: "for example `s = 0.002`", and one half sentence on where `r < √3` enters the embeddedness (the factors `1-(r²/3)(2cos 2φ-1)` and `1+(r²/3)(2cos 2φ+1)` are `>= 1-r²/3 > 0`).

7. **Old labels.** Line 154 "Assume (a) `F` injective on `B`": delete "(a)". Line 182 "so (b) holds with `k = 0`": should be "(B)".

8. **Line 948 (Section 5.1)** still describes case (A) as "any contact set that occurs with `H > 0`". This is true, but weaker than the new (A). *Fix:* state the new condition.

9. **Line 372, order of choices**: the sets `S_i'` are missing (they depend on `U_0` and enter `C_1'`). Line 516 has them. *Fix:* add them.

## 2. The five questions

### (a) Every place where a sign of `H` is used

| # | Place | What is used | Weakened (A) suffices? |
|---|---|---|---|
| 1 | Lemma 2.1(iv): `Z` lies in finitely many arcs, `area(Z) = 0`; needed in Lemma 2.11 for the small support of `η` | `H(p)+H(q) > 0` at every contact | yes, first condition |
| 2 | Lemma 2.1(v), choice of `𝒱^+`, `∫β_0H = 1` in Lemmas 2.2, 2.11 | `H > 0` near the farthest point `p_*` | no hypothesis needed: `H(p_*) >= 2/R_*` |
| 3 | 2.11, local structure at a contact: `Δϖ(0) = H(p)+H(q) > 0` | the same as 1, at **all** contacts, also far from every cavity | yes, first condition |
| 4 | Lemma 2.8(i), (ii), (iii): finiteness, closed contact curves, tree | only through 3 (and tangency of the sheets) | yes |
| 5 | Lemma 2.8(iv): `Δ(l_e∘f)(p) = -H(p)<ν(p),e> = H(p) > 0` | `H(p) > 0` at **one** point `p` with `f(p)` in the closure of `𝒲_j`, off `Γ_j`, `ν(p) = -e` | yes, second condition. `𝒲_j` is a union of cavities, so `f(p)` lies in the closure of a cavity. This is the only place where the sign at a single point matters |
| 6 | Lemma 2.9: `λ_j > 0` | 5, and `ρ_j >= 0`, `λ_a > 0` | yes |
| 7 | Lemma 2.10 | none | - |
| 8 | Lemma 2.11, (2.9) | none; only the sizes of `A`, `∇H`, `T`, `P` are bounded, and `-Δα-μ = 2M_0η >= 0` | - |
| 9 | Lemma 2.12, gluing and degree argument in 2.14 | none | - |
| 10 | Lemmas 2.6, 2.13: barriers, Hopf lemma, maximum principle | none: the charts have uniformly Lipschitz coefficients, no convexity of `∂M_t` is used; first order terms are `O(t)` or bounded whatever their sign | - |
| 11 | 2.16: `H(g¹) < H` | sign of `N(Φ)`, not of `H` | - |
| 12 | 2.7: `H(g²) < H` | from 11 | - |
| 13 | 2.8, final raising of `H` | `ψ > 0` from 12; the term `ψ_κωΔϱ` (mean curvature of the level sets) is absorbed by `1/κ` for either sign | - |
| 14 | 2.9, no minimal surface | comparison with spheres about `x_0`; no sign of `H` | - |

The weakening concerns only contacts outside the closures of the cavities, that is, contacts at which both sides belong to `W_0`. A two-sided contact always touches a cavity, so there both values of `H` are still positive. At a contact with `W_0` on both sides one of the two values may be `<= 0`. Such points enter only through rows 1 and 3, and through the bound `R_0-(2/α)μ >= 1/2` near `Z`, which holds because `M_0` is large, whatever the sign of `H`.

### (b) The corrected passages

- **Boundary point in Lemma 2.8(iv).** Correct. The closure of `𝒲_j` is the finite union of the closures of its `W_a`; no point of an open set is a maximum of `l_e`; `∂W_a ⊂ ∂K ⊂ f(S^2)`. (Index: issue 2.)
- **Degree argument (it is in 2.14).** Correct and complete: `f_s = f` off `𝒱^+`, `f(𝒱^+)` has positive distance from the closed cavities, so `f_s(S^2)` does not meet `W_j` for `0 <= s <= t`; the degree is 0; all local degrees of an immersion of a connected set have the same sign, so there is no preimage. As `∂W_j ⊂ f_t(S^2)`, `W_j` is open and closed in `R^3 \ F_t(B̄)`.
- **`U_0 ∩ 𝒱^+ = ∅`.** Correct: `U_0` is disjoint from `supp η_2`, and `η_2 = 1` near `𝒱^+`. It is needed twice: for `𝒱_2 ⊂ S_2`, and because the limit `R_0-(2/α)μ` in Lemma 2.12 is proved only off `𝒱^+`.
- **Dependence of `C_0, t_0`.** Correct. `C_0` contains `-Δα` on `S_out` and `P'`, hence `λ_j` and `ℓ`. `C_0'` does not, because `-Δα-μ = 2M_0η >= 0` off `S_out` and `P, ∇P` are bounded through `‖α-1‖_{W^{1,4}}` only.
- **"Unbounded component of `W_t`".** Correct now, since `W_t` is open and the slits do not connect the components. (Wording: issue 3.)
- **`W_j^*` for the second pair.** Correct. The points `f(x)+ϱν(x)`, `x ∈ S_2'' ∩ Σ_j`, `0 <= ϱ <= ρ_1`, form a compact subset of `W_j ∪ f(Σ_j ∩ int S_1'')`, so such a `W_j^*` exists; on `ρ^* <= ϱ <= ρ_1` the function `φ_0^*` has a positive minimum. `C_1'` comes from the first pair only and is not affected.
- **`Λ_0`.** Correct, no circle: `(M_0, U_0, C_0') -> S_i', ρ'_j, c_1', C_1' -> Λ_0 -> λ_j -> ℓ -> (𝔥_j, P', C_0, C_1, C_7, t_0, t_1) -> c_4`. No old letter `K` for this constant is left. The inequalities of 2.16 were recomputed: `w -> 8ΔΦ + R(ḡ_t)w` is linear in `w` and nonnegative at `w = ½` and `w = 1`.
- **List of properties of `g¹`.** Complete. I went through 2.7-2.9 line by line. The remaining inputs are geometric and unchanged: `M_t ≅ R^3 \ B`, the flat collar over `𝒱_1`, and `|f-x_0| < R_*` off `p_*`.

### (c) The example

Own scripts, exact arithmetic where stated.
- *Exact:* conformal metric `(1+r²)²`, `N_S = (2u,2v,r²-1)/(1+r²)`, `H_S = 0`, `|A_S|² = 8/(1+r²)^4`. With `P(c) = (1-c²)w''-2cw'+2w = -18c⁴+(100/3)c³-(16/9)c²-20c+74/9` one has `Δ_Sw_S+|A_S|²w_S = ½|A_S|²P(c)`.
  `P` has no root in `[-2/5,1]` (its real roots are about `-0.783` and `1.360`), and its minimum there is about `0.412`. So the expression is positive on the disc; its minimum is about `0.432`, at the rim.
- *Contact curve:* `w_S = 0` only for `c = -1/3`, that is `r² = 2`, with `w'' = 134/9 > 0` there (derivatives in `c`, and `dc/dr ≠ 0`): a double zero.
- *Embedded disc:* all four identities hold exactly, and the two factors that carry the signs of `x` and `y` are `>= 1-r²/3 >= 2/9`.
- *Two sheets:* the normal tube of the disc is injective up to a radius of about `0.37` (sampled), and `max s w_S = 16s/3`. So for `s <= 0.005` the sheets are embedded and meet only along `r = √2`.
- *Positivity of `H`* for the normals into the gap (exact formula, evaluated on a grid): `min H/s = 0.43` for `s = 0.002`, `0.008` for `s = 0.005`, `-0.14` for `s = 0.006` (at `r ≈ 0.47`).
- *Sealed:* `{S+τN_S : r < √2, |τ| < s w_S}` is open, connected and bounded, and its boundary lies on the two sheets. So it is a component of `R^3 \ K`. `K` is a ball (two thick discs and a 1-handle), so `F` exists.
- *(B) for this `F`:* correct, with `Z_1, Z_2` the two closed discs `r <= √2`, `V_1 = e_3`, `V_2 = 0`.
- *Lemmas 2.8(iv) and 2.9 on this example:* the walls lie in `conv Γ` (4000 directions), and positive weights exist for all sources tried in the cavity (linear programming), with a small lower bound near the contact curve, as expected.

### (d) Is Theorem 2 as stated proved?

Yes, given Theorem 1.
- **(A):** 2.11-2.16. If `R^3 \ K` is connected, (B) with `k = 0` applies, as the text says.
- **(B):** 2.2-2.10. I reread it completely, including the discs `𝒩`, Lemma 2.4 with (2.0), and cavities whose walls lie in `Z_+` (the collar is flat over them, so no repair is needed there).
- **Examples:** (1) follows from 2.1. (2): `<V_i-V_j,ν(p)> = -2`. (3): `<V,ν> < 0` on the face, because it lies in an open hemisphere. (4): the complement of `Z_1 ∪ Z_2` is an annulus.
- **"So the target holds for every `F` as in Theorem 2 … whatever the contact set is":** follows, for both notions of admissibility.
- **"What is not covered", Case I:** consistent with the new (A).

### (e) Claims without proof

None in Section 2. The last sentence of the remark (pillar inside the cavity) is marked as an expectation; see 3.2. I did not assess the novelty claims in Section 5.

## 3. Optional improvements (not needed for correctness)

### 3.1 `H >= 0` on the walls of the cavities is enough

Theorem 2(A) holds under the weaker condition

**(A')** `H(p)+H(q) > 0` whenever `f(p) = f(q)`, `p ≠ q`; and `H >= 0` on the walls of the cavities.

By continuity then `H >= 0` at all `p` with `f(p)` in the closure of a cavity, because every such `p` is a limit of wall points of that cavity. Only Lemma 2.8(iv) has to be changed:

*Proof of (iv) under (A').* Let `M` be the maximum of `l_e` over the closure of `𝒲_j`, and suppose that it is attained at a point off `Γ_j`. Let `T` be the set of all `p ∈ S^2 \ f^{-1}(Γ_j)` with `f(p)` in the closure of `𝒲_j`, `l_e(f(p)) = M` and `ν(p) = -e`. The argument in the text gives two things: `T` is not empty, and every `p ∈ T` has a connected neighbourhood `N` such that `f(N)` lies in the closure of `𝒲_j` and `<ν,e> < 0` on `N`.
On `N` we have `Δ(l_e∘f) = -H<ν,e> >= 0`, `l_e∘f <= M`, and equality at `p`. By the strong maximum principle `l_e∘f = M` on `N`. So `ν = -e` on `N`, and `N ⊂ T`. Hence `T` is open in `S^2 \ (c_j^+ ∪ c_j^-)`. It is also closed there, so it contains one of the three components of this set. The closure of this component meets `c_j^+` or `c_j^-`. By continuity `l_e = M` at a point of `Γ_j`. ∎

Lemma 2.9 and everything after it stay unchanged (rows 6-14 of the table use nothing else).

*Consequence.* In "What is not covered" (line 70) the alternative "or `H(p) = 0` for some `f(p)` in the closure of a cavity" disappears. Together with Theorem 4 (not reviewed here), Case I then remains open for admissible exteriors in the sense of Section 0 only if `H >= 0` everywhere, `H(p) = H(q) = 0` at some contact, and (B) fails.

### 3.2 A sealed cavity with `H > 0` on all of `S^2`, for which (B) fails

This would replace the remark in 2.16 and answer its last sentence. It shows that (A) is needed for the headline statement about `H > 0`. **Status: floating-point evidence for the pillar; the rest is elementary.**

- *Body.* By the identity in the remark, the disc `S(r² < 7/3)` lies in the solid ellipsoid `E = {x²+y²+(4/3)z² <= 1792/243}`, with its boundary curve on `∂E`. The normals of `S` and `∂E` meet there at angles between 60.2 and 119.8 degrees. So `S` cuts `E` into two balls.
  Remove from `E` the gap `{S+τN_S : |τ| < s w_S}` (with `S` continued to `r < √3`), but leave a thin pillar around the normal line at `r = 0`. Round the convex edges at the rim.
- *`H > 0` everywhere:* on `∂E` (`H >= 0.63`), on the walls for small `s` (`Δ_Sw_S+|A_S|²w_S > 0.21` for `r² <= 2.9`), at the rounded edges (interior angles `< π`), and on the pillar (next point).
- *Pillar.* Take the surface `S(r,φ) ± z N_S(r,φ)` over a profile curve `(r,z)`. The profile solves the ODE that prescribes the rotationally symmetric model of `H` as `(1-β)·s(Δ_Sw_S+|A_S|²w_S) + 8(a/r)²(1+log(r/a))`. It starts in `C^1` contact with the wall at `r = 1.1`; `β` is fixed by shooting so that the curve reaches `z = 0` with a vertical tangent at `r = a`. The exact `H` of the surface, for the normal into the cavity, is then:

  | `s` | `β` | neck radius `a` | `min H/s` on the pillar |
  |---|---|---|---|
  | 0.003 | 0.907 | 1.32e-3 | 0.12 |
  | 0.001 | 0.774 | 4.30e-4 | 0.18 |
  | 0.0001 | 0.611 | 3.74e-5 | 0.28 |

  (6000 × 361 points; the routine for `H` agrees with a 40-digit finite-difference computation to 8 digits.) The surface is `C^{1,1}` at `r = 1.1` with `H > 0` on both sides, so it can be smoothed.
- *Contacts.* The only contact is the curve `r = √2`. It seals a toroidal cavity. `S^2 \ S_out` is a closed annulus with positive area whose two rims are in contact with each other. So it lies in a single `Z_i`, and (b2) fails.

If this is added, call it a numerically checked example, or prove the pillar with the usual logarithmic cut-off for `s -> 0`.

## 4. What I checked, and how

- **By hand:** every step of 2.1-2.16, in particular the tree argument, the convex hull argument, Lemma 2.9, the boundary terms in Lemma 2.10, the independence of `C_0'`, `C_1'` from `λ_j, ℓ`, the compactness argument for (2.10), the covering of `S^2` by the three regions in 2.16, and the ray argument. There is no step that I could not follow.
- **Scripts** in `reviews/scratch9/`:
  - `collar_jets2.py`: Lemma 2.12 off `𝒱^+` (`Y = 0`) for three random local data sets, with the curvature of the 3-metric computed directly from Christoffel symbols (40 digits). End data exact; limit `R_0-(2/α)μ` with error `O(t)` for `t = 1e-2, 1e-4, 1e-6`.
  - `lemma210.py`, `linearised.py`: Lemma 2.10 (`R/t -> μθ''/J`, second fundamental form `A+½tμγ`) and (2.7).
  - `chain_check.py`: the inequality in the cavities, `l(ϱ)` in Lemma 2.13(b), the mass formula.
  - `enneper_exact.py`, `enneper_sheets.py`, `where_min.py`: the example (question c).
  - `hull_weights.py`: Lemmas 2.8(iv) and 2.9 on the example; the ellipsoid of 3.2.
  - `inner_pillar2.py`, `inner_pillar_dense.py`, `check_exactH.py`: the pillar of 3.2. (`inner_pillar.py` and `collar_jets.py` are failed first versions; ignore them.)
- **Author's scripts:** `sealed_cavity_example.py` and `collar_kappa_test.py` run without errors and agree with my results. I ran them in place; this changed only the timestamp of `code/__pycache__`, no file.
- **Not checked numerically:** the slack functions (Lemma 2.13) and the global construction. There my verdict rests on the proof. Review 7 has a two-dimensional model computation.
- **Standard facts used from memory:** Jordan-Brouwer theorem, `H³_c(W) ≅ R`, `L^p` theory for divergence-form equations, Hopf lemma and `W^{2,p}` estimates for strong solutions, Barta's criterion (issue 5), smoothing of convex edges with `H > 0` (3.2).
