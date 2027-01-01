> **Header note (added for the submission).** The follow-up run's comparison of Theorem 2 of `strict_v2.md` with the
> accepted Physics Commons result #16152, unchanged below the line except that "strictly admissible" is renamed
> "(S)-admissible" (`../EDITS.md`, section 2). The hook example of its Section 4 is constructed in full after Theorem 2
> of `strict_v2.md`. Not included: the run's copy `sources/gitchw_pc6437/` of the materials of #16152 (public at the
> pinned commit named below).

---

# Theorem 2 of `drafts/strict_v2.md` compared with accepted issue #16152

Compared texts: issue #16152 (accepted 2026-12-31; review issue #16837) and its materials
`gitchw/physics-commons-contributions`, commit `fdce310881296d17e402fec4fd414bded7f40243`, folder `pc6437`, file `proof.md` (read completely; copy in `sources/gitchw_pc6437/`).
Theorem numbers with a `#` belong to #16152, the others to `strict_v2.md`. Reading used in this file: (S), i.e. `M ≅ R^3 \ B` and no closed immersed minimal surface (any genus, connected or not) encloses `∂M`.

## 1. What #16152 proves

**#Theorem 1.** `F` injective on the open ball; `A: B -> so(3)`, `c: B -> R^3` smooth and locally constant near every boundary point that is not exposed (in particular near all preimages of multiple points); `V(p) = A(p)F(p) + c(p)`; and

    (1)   <V(q) - V(p), ν(p)> > 0    for all p ≠ q with F(p) = F(q).

Then there are scalar-flat AF competitors with the exact data and with mass `κ t^2 + O(t^3)`, `κ > 0`; the filled manifold `B ∪ M` contains no closed immersed minimal surface at all; so the infimum is `0` and is not attained. No sign condition on `H`.
It holds for every `F` of Case I whose contact image is totally disconnected, and for the examples in #Section 3 (planar discs of contact, a circle of contact that traps a cavity, one segment of contact with `H > 0`).

**#Theorem 2.** For every immersion `F` and every exterior for which `B ∪ M` has global AF coordinates with `Λ^{-2}δ <= g <= Λ^2δ`: `d_N(p,q) <= C_b Λ^{11} m^{1/2}` whenever `F(p) = F(q)`. For an overlap in the interior this gives `m >= c_F Λ^{-22}`.

## 2. Dictionary

"Not exposed" in #16152 is `S^2 \ S_out` in our notation: the contact set `Z` and the walls of the cavities. Locally constant functions on a compact set take finitely many values, so a pair `(A,c)` as in #Theorem 1 is the same as a splitting of `S^2 \ S_out` into finitely many disjoint compact sets `Z_1,…,Z_k` with one infinitesimal rigid motion `V_i` for each, and (1) is our condition (b2). Hence

> **#Theorem 1 = our hypothesis (B) with `Z_0 = ∅`, without the connectedness condition (b3).**

## 3. Which cases of Theorem 2 #16152 already covers

1. Hypothesis (B) with `Z_0 = ∅`: completely covered, with a better conclusion (no closed minimal surface anywhere, mass `O(t^2)`) and without (b3). Examples (2), (3), (4) after our Theorem 2 are of this type. **Not new.**
2. Hypothesis (A) or (B) when the contact image is totally disconnected (finitely many points, Cantor sets): covered. **Not new.**
3. Hypothesis (A) or (B) for contact sets with connected pieces for which some locally rigid field with (1) exists (for example one straight segment of contact): covered. **Not new.**

Our conclusion in these cases is weaker than the one of #16152: we only exclude minimal surfaces that enclose `∂M`.

## 4. Which cases of Theorem 2 are new

4. **All `F` of Case I with `H > 0`** (case (A)), whatever the contact set is, as far as no locally rigid field with (1) exists. #16152 does not state this, and its method does not give it: see the example below.
5. More generally (A): `H(p) + H(q) > 0` at the contacts and (a2), when (1) has no solution.
6. (B) with `Z_0 ≠ ∅`, when the contacts in `Z_0` (zero area, no sign condition on `H`) cannot be opened by a locally rigid field.

**Example: a hook around a rod (H > 0, reading (S), condition (1) fails).** Let `0 < a < R`. Take a round rod of radius `R` along the `x_3`-axis with a round cap at the bottom. At the top the rod becomes thinner, as a surface of revolution with `H > 0`, and continues as a round tube of radius `a`. The tube turns away from the axis, comes back, and its centre line follows the half circle
`(R+a)(cos θ, sin θ, 0)`, `0 <= θ <= π`; before and after the half circle the centre line has larger distance than `R + a` from the axis. The tube ends with a round cap.
The curvature of the centre line can be kept below `1/(2a)`: on the half circle it is `1/(R+a) < 1/(2a)`, because `a < R`. So `H > 0` on the whole body (on the inner side of the half circle `H = 1/a - 1/R > 0`; `code/check_hook_example.py`). The body is the image of a ball, injective in the interior, and the contact image is exactly the arc `Γ = {(R cos θ, R sin θ, 0): 0 <= θ <= π}`.

*Condition (1) fails.* The preimage of `Γ` consists of two connected arcs, one on the rod and one on the tube. Near them `A` and `c` are locally constant, so they are constant along each arc. Put `W(y) = V(q) - V(p) = a_0 × y + b` (the same `a_0, b ∈ R^3` for all `θ`). The normal of the rod is `ν(p) = (cos θ, sin θ, 0)`, and with `y = R(cos θ, sin θ, 0)`

    <W(y), ν(p)> = b_1 cos θ + b_2 sin θ .

At `θ = 0` and `θ = π` the values are `b_1` and `-b_1`; both cannot be positive. So #Theorem 1 does not apply. The same holds for every contact that contains such a half circle, for a coil along a helix with at least one full turn (`<W,ν>(θ) + <W,ν>(θ+π) = πh(a_1 sin θ - a_2 cos θ)` is not positive on a closed interval of length `π`), and it is stable under small changes of the rest of the body.

*Theorem 2 applies.* `H > 0`, so (A) holds. Also (B) holds with `k = 0`, `Z_0 = Z`: the contact set has zero area and `R^3 \ F(B̄)` is connected. Hence the exact data of the hook have (S)-admissible exteriors of arbitrarily small mass, and the infimum `0` is not attained.

*Why the two methods differ.* #16152 moves the sheets apart by rigid motions near the contact, which keeps the metric exactly flat there. In Theorem 2 the sheets are moved apart in normal direction by a small amount that is not rigid; the boundary data change, and the change is corrected by a thin collar and a conformal factor. This works for every contact set for which the sum `H(p) + H(q)` is positive, or which has zero area.

## 5. Theorem 3 and Theorem 1

- Theorem 1 (rigidity) is known; #16152 proves it, too (#Section 2).
- Theorem 3 (an overlap class without any exterior, with `H < 0` on a tunnel) is not contained in #16152, which leaves all interior overlaps open ("The universal question remains open here").
- #Theorem 2 gives no bound for the infimum, because `Λ` is not controlled by the boundary data.

## 6. Limits of the comparison

We compare statements. We did not check the gluing argument of #16152 line by line; it has been confirmed in the review issue #16837 and accepted.
