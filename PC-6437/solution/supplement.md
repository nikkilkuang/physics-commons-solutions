> **Header note (added for the submission).** Supplementary material: earlier text; its Theorems 2 and 3 were not
> reviewed for this submission and are not part of the claim; its Theorem 2 overlaps the accepted #16152. Revised
> versions of its Sections 2 and 3 (its Theorems 2 and 3), which were reviewed for this submission, are Sections 2 and 3
> of `strict_v2.md`; its name "strictly admissible" is "(S)-admissible" there. The claim of this submission is stated in
> `../README.md` and proved in `strict_v2.md` and `solution.md`. The text below the line is unchanged. Of the files it
> cites, `reviews/review9_theorem2_changes.md`, `reviews/review24_theorem6_v2.md` and `reviews/scratch9/` are included
> (with the container path of the run folder removed), and all scripts in `code/`.

---

# Supplement: earlier partial results, and results for stronger no-horizon conditions (PC-006437)

**What this text is.** It is an earlier version of the solution, which contains partial results by other methods. The question of PC-006437, with its no-horizon condition read sphere by sphere, is answered for every `F` in `solution.md`; nothing there depends on this supplement. The numbers of theorems, lemmas, sections and equations below refer to this supplement only.

**What is still needed from it.**
- *Theorem 2* (contact) and *Theorem 3* (a class of overlaps without exteriors) also hold for the stronger no-horizon condition of 1611.08755 (*strictly admissible* exteriors: `M` is `R^3` minus a ball, and no closed immersed minimal surface at all encloses `∂M`). Of the Main Theorem of `solution.md` only part (a), the positivity of the mass, applies to that condition.
- *Theorem 1* and *Theorem 4* here are Theorems 1 and 2 of `solution.md`, with the same proofs.
- *Theorem 5* excludes, for a weaker condition, also enclosing surfaces of higher genus.

**What is superseded.** Theorems 6, 7, 8 and 9 are results on data with `H >= 0` for special classes of `F`, or for weaker no-horizon conditions. For the question itself they are superseded by Theorem 3 of `solution.md`, which covers every noninjective `F` with `H >= 0` and all immersed minimal spheres. (Theorem 9 also depends on published theorems on minimal laminations, one of which we could not check in the form that is needed; Theorem 3 of `solution.md` does not use them.)
Statements in this supplement that something is "open" for *admissible* exteriors describe the state before that theorem was found. The statements on what is open for *strictly admissible* exteriors are still correct.

---


## 0. Setting, conventions, results

**Data.** `F: B̄ -> R^3` is a smooth immersion of the closed unit ball (smooth up to the boundary), `B` is the open ball, `f = F|_{S^2}`.
The metric `F^*δ` is flat; `γ = f^*δ`, `ν` is the outward unit normal along `f`, `A(X,Y) = <dν(X), df(Y)>`, `H = tr_γ A`
(so `A = γ`, `H = 2` for the unit sphere). `f` is injective if and only if `F` is injective on `B̄`. (If `f` is an embedding, every point off `f(S^2)` has 0 or 1 preimages by degree theory. No point of `f(S^2)` lies in `F(B)`: otherwise the open set `F(B)`
would contain points of the unbounded component of `R^3 \ f(S^2)`, which have no preimage.)

**Exteriors.** An *exterior* of `(γ,H)` is a connected smooth 3-manifold `M` with boundary `∂M` identified with `S^2`, with a complete metric `g`, smooth up to `∂M`, such that
- there are a compact `C ⊂ M` and a diffeomorphism `x: M \ C -> R^3 \ (closed ball)` with `g_ij - δ_ij = O_2(|x|^{-τ})` for some `τ > 1/2`
  (`O_2`: the k-th derivatives are `O(|x|^{-τ-k})`, `k <= 2`);
- `R_g >= 0` and `R_g ∈ L^1(M)`;
- `g` induces on `∂M` exactly the metric `γ` and exactly the mean curvature `H = tr( (X,Y) -> g(∇_X N, Y) )`, where `N` is the unit normal pointing into `M`.
  (Sign: `H = 2` for the exterior of the unit ball.)

Nothing is assumed on the topology or the orientability of `M`. A closed immersed surface `S` (not necessarily connected) *encloses* `∂M` if every path from `∂M` to infinity meets `S` (this is the definition of "surrounds" in arXiv 1806.08348). An exterior is
*admissible* if no immersed minimal sphere (immersion of one `S^2`) encloses `∂M`. `m_B(γ,H)` is the infimum of the ADM mass over the admissible exteriors, if there are any.

This is our reading of PC-006437 ("without immersed minimal spheres enclosing the boundary") and of [A19, Section 1] ("no horizons, i.e. immersed minimal 2-spheres, surrounding `∂M`"): the topology of `M` is free, and the condition is imposed on each enclosing sphere separately, not on families of spheres. ([A19, Section 3] explains "surrounding" homologically. If one closed surface is homologous to `∂M`, it also encloses `∂M` in the sense above; so our admissible exteriors are admissible in that sense, too.)
The plural can also be read collectively: no finite family of minimal spheres encloses `∂M` together. This is a stronger condition. The conventions of [AJ19] (arXiv 1611.08755) are also stronger in this respect: there `M ≅ R^3 \ B`, and no immersed compact minimal surface surrounds `∂M` (but their boundary condition is weaker, see 5.1).
To cover all these readings we call an exterior *strictly admissible* if `M ≅ R^3 \ B` and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M`; the corresponding infimum of the mass is taken over the strictly admissible exteriors. (The strictest condition in the literature, no compact minimal surface at all in `M`, is not treated.)
Theorem 2 gives strictly admissible exteriors, and Theorems 1 and 3 are statements about all exteriors. So Theorems 1-3 hold for all these notions, but **Theorems 4, 6, 7 and 8 are proved only for admissible exteriors** (free topology, single spheres; for Theorem 4 single surfaces of any genus), and Theorems 5 and 9 only for the weaker conditions defined next.
In the other direction we call an exterior *weakly admissible* if no **stable** immersed minimal sphere encloses `∂M` (stable: the quadratic form of the second variation of area is `>= 0`, see 4.5). We call it *e-admissible* if no **embedded** minimal sphere encloses `∂M`. In both conditions each sphere is considered alone, as before: several disjoint stable embedded minimal spheres may enclose `∂M` together. Strictly admissible exteriors are admissible, and admissible ones are weakly admissible and e-admissible. Theorem 5 is about weakly admissible exteriors and about similar conditions with bounds for the area or the index, Theorem 9 about e-admissible exteriors.
The word "stable" comes from Bartnik's original notion of a horizon: he took a horizon to be a stable minimal 2-sphere, as reported in [AJ19, Section 1] and in [J18] (arXiv 1806.08348, discussion of the condition `𝒩`, item (i)); we have not seen his paper of 1989 itself. [AJ19, Section 2] mentions the variants "no stable or no embedded surrounding compact minimal surfaces"; there `M ≅ R^3 \ B`, and the surfaces may have any genus and several components. With these conventions it makes no difference whether "immersed", "stable" or "embedded" surrounding surfaces are excluded ([J18, item (iv)]).
But Bartnik's condition was different from ours: the whole manifold, body and exterior together, should contain no horizon at all, and then it does not matter whether "stable" is added ([J18, item (i)]). For single spheres that enclose `∂M`, and with free topology, we see no reason for such an equivalence, and we do not claim it. Whether the infimum of the mass changes if only stable, or only embedded, minimal spheres count, we do not know in general for `H >= 0` (for the bodies of Theorems 2, 6, 7 and 8 it does not: all these infima are 0).

**Target** (Conjecture 4.1 of [A19] = arXiv 1903.03822, in the form of PC-006437). For every noninjective `F` as above: either there is no exterior, or no
admissible exterior that is static vacuum (`Hess u = u Ric`, `Δu = 0`, `u > 0`, `u -> 1`) attains `m_B(γ,H)`. There is no condition on the sign of `H`.

**Contacts and cases.** `Z = {p ∈ S^2 : f(p) = f(q) for some q ≠ p}` (contact set), `K = F(B̄)`.
*Case I (contact):* `F` is injective on the open ball `B`, but `f` is not injective. *Case II (overlap):* `F` is not injective on `B`.

### Theorem 1 (rigidity; essentially known)
If `(M,g)` is an exterior of `(γ,H)`, then `m_ADM(g) >= 0`. If `m_ADM(g) = 0`, then `F` is injective on `B̄` (and `M` is isometric to `R^3 \ F(B)`).
Hence for noninjective `F` every exterior has positive mass, and `m_B(γ,H) >= 0`.

### Theorem 2 (contact case, exact data)
Let `F` be injective on the open ball `B` and `f` not injective. Let `W_0` be the unbounded component of `R^3 \ F(B̄)`, and let `S_out ⊂ S^2 \ Z` be the set of points at which the outer side of `f(S^2)` belongs to `W_0`; so `S^2 \ S_out` consists of `Z` and of the walls
of the cavities (bounded components of `R^3 \ F(B̄)`). Assume (A) or (B):

**(A)** (a1) `H(p)+H(q) > 0` whenever `f(p) = f(q)`, `p ≠ q`; and
(a2) `U = 0` is the only continuous function `U: (R^3 \ F(B̄)) ∪ f(Z) -> [0,∞)` that vanishes on `W_0` and is affine on every cavity (possibly with different affine functions on different cavities).
If (a1) holds, each of the following is sufficient for (a2): there are no cavities; or none of the closed contact curves at which two components of `R^3 \ F(B̄)` meet lies in a plane; or `H >= 0` on the walls of the cavities (remark after Lemma 2.9). So (A) holds if `H > 0` everywhere.

**(B)** `S^2 \ S_out` is a disjoint union of compact sets `Z_0, Z_1, …, Z_k` (`k >= 0`; `Z_0` may be empty) such that
- (b1) `Z_0 ⊂ Z` has zero area, and `p ∈ Z_0`, `f(q) = f(p)` imply `q ∈ Z_0`;
- (b2) the other contacts can be pulled apart by infinitesimal rigid motions: there are vector fields `V_i(y) = a_i × y + b_i` on `R^3`, `1 <= i <= k`, with `<V_i(y) - V_j(y), ν(p)> < 0` whenever `p ∈ Z_i`, `q ∈ Z_j`, `i,j >= 1`, `p ≠ q`, `f(p) = f(q) = y` (the case `i = j` is included: so no point of `Z_i`, `i >= 1`, is in contact with another point of the same `Z_i`);
- (b3) `S^2 \ (Z_1 ∪ … ∪ Z_k)` is connected.

Then for every `η > 0` there is an exterior `(M,g)` of `(γ,H)`, with `M ≅ R^3 \ B`, with `m_ADM(g) < η` and without any closed immersed
minimal surface (of any genus, connected or not) enclosing `∂M`. Consequently `m_B(γ,H) = 0`, and **no** exterior of `(γ,H)`, static or not, attains it.

*Examples for (B)*, without a condition on the sign of `H`. (1) `k = 0`: the contact set has zero area (points, curves, …) and `R^3 \ F(B̄)` is connected. The area is zero if `H(p) + H(q) > 0` whenever `f(p) = f(q)`, `p ≠ q`.
(2) Finitely many pairs of flat faces pressed together, where the union of the faces does not separate `S^2` and `R^3 \ F(B̄)` is connected: `V_i = -ν` on the `i`-th face.
(3) A ball in a socket that covers less than a hemisphere: `V` is a translation out of the socket. (4) A lid on a cup, or two cups with touching rims: the walls of the sealed cavity belong to `Z_1 ∪ Z_2`, and a translation lifts the lid.
(In (3), (4) the translation must satisfy `<V,ν> < 0` strictly on the whole contact face. So a lid with a cylindrical plug is not covered.)
In (2)-(4) further contacts of zero area are allowed, if they have a positive distance from the others, do not seal a cavity and do not lie on the wall of a sealed cavity.

So the target holds for every `F` as in Theorem 2. In particular, by (A), it holds for **every** `F` of Case I with `H > 0`, whatever the contact set is.

### Theorem 3 (an overlap class without exteriors)
Let `F_ε`, `0 < ε < ε_0`, be the immersion of a thick shell around a cavity, with a thin hourglass-shaped tunnel of radius `ε` from the outside to the cavity, and with a finger that grows from the wall of the cavity and overlaps the shell or itself; the precise class is (S1)-(S5) in Section 3.1, and `ε_0 > 0` depends on the shell and the finger.
Then `F_ε` is not injective on the open ball, and its data `(γ_ε,H_ε)` have **no exterior at all**.

So the target holds for these `F_ε` as well (first alternative). Here `H_ε = -1/ε < 0` on the wall of the tunnel; the theorem says nothing about data with `H > 0`.

### Theorem 4 (data with `H < 0` somewhere; single-sphere form of the no-horizon condition)
Let `F` be noninjective (Case I or Case II), and let `H(p) < 0` for at least one point `p`. If `(γ,H)` has any exterior, then for every `η > 0` it has an exterior with mass `< η` in which no *connected* closed immersed minimal surface, of any genus, encloses `∂M`.
Consequently `m_B(γ,H) = 0`, and no exterior of `(γ,H)`, static or not, attains it.

So the target, with admissible exteriors as defined above, holds for **every** noninjective `F` whose mean curvature is negative somewhere (if there is no exterior, the first alternative holds). The exteriors in Theorem 4 are not strictly admissible: `M` has an additional handle, and two disjoint minimal spheres enclose `∂M` together, though neither does so alone. So Theorem 4 also shows that the single-sphere condition is weak for such data: it does not prevent hiding the body behind two horizons.

### Theorem 5 (every noninjective `F`; minimal spheres that are stable, or of bounded area or index)
Let `F` be noninjective (Case I or Case II, no condition on `H`). If `(γ,H)` has any exterior, then for every `η > 0`, `A_0 < ∞` and `k ∈ N` it has an exterior with mass `< η` such that
- every connected closed immersed minimal surface that encloses `∂M`, of any genus, has area `> A_0`;
- no connected closed two-sided *stable* immersed minimal surface, and no immersed minimal sphere of index `<= k`, encloses `∂M` ("two-sided", "stable", "index": see 4.5).

For `H >= 0` everywhere, `(γ,H)` always has exteriors.

So the target holds for **every** noninjective `F` if in the no-horizon condition "immersed minimal sphere" is replaced by one of the following: "stable immersed minimal sphere" (weakly admissible exteriors); "immersed minimal sphere of area `<= A_0`"; "immersed minimal sphere of index `<= k`", where `A_0`, `k` are fixed, but arbitrary. In each of these versions either there is no exterior at all, or the infimum of the mass over the exteriors that satisfy the condition is `0`, and no exterior, static or not, attains it.

How much this says: (1) For `H < 0` somewhere Theorem 4 says more. For `H >= 0` Theorem 5 says nothing about admissible exteriors, since the bounds `A_0, k` have to be fixed before the exterior is constructed: we cannot exclude that each of these exteriors contains an enclosing immersed minimal sphere of still larger area and index.
(2) As in Theorem 4, `M` has additional handles, and several disjoint stable minimal spheres enclose `∂M` together. If `M ≅ R^3 \ B` is required, weakly and strictly admissible exteriors are the same: if some closed minimal surface encloses `∂M`, there is an outermost one, a union of stable embedded minimal spheres ([J18, item (iv)]), and in `R^3 \ B` one of these spheres encloses `∂M` alone. So Theorem 5 says nothing then.
(3) The constructions for Theorems 4 and 5 use about `(γ,H)` only that there is an exterior and that `H < 0`, respectively `H > 0`, at some point; that `F` is not injective is used only for nonattainment, through Theorem 1. So for all such data, also for those of bodies that are not flat, the infimum of the mass is `<= 0`, if `H < 0` somewhere for admissible exteriors, and if `H > 0` somewhere under each of the three conditions of Theorem 5: with free topology and for single surfaces these conditions do not prevent hiding the body behind several small necks.

### Theorem 6 (overlapping bodies, `H > 0` allowed: all immersed minimal spheres count)
Let `F` be noninjective, and suppose that one of the following holds.

(a) *The body lies in a mean convex tube.* That is, `F = Ψ∘ι`, where `ι: B̄ -> O × int I` is a smooth embedding and `Ψ: Ō × I -> R^3` is the normal tube with a convex cross-section `O` about a smooth curve `c` (which may intersect itself), such that `Ψ` is an immersion and the wall `Ψ(∂O × I)` has positive mean curvature with respect to the normal that points out of the tube (precise definition in 4.7). For a round tube of radius `ρ` this means that the curvature of `c` is everywhere less than `1/(2ρ)`.

(b) *`H > 0`, and the body has two disjoint ends.* Here an *end* is a connected (relatively) open subset of `B̄` that lies in a tube, straight or curved, with a convex cross-section and with a wall of positive mean curvature, that is connected with the rest of the body only at the beginning of the tube, and that is of one of the following two types (precise definition in 4.7). An *arm* fills, over a certain length, the cross-sections of the tube almost completely, and it does not become thicker towards its tip; it may taper slowly (how slowly, depends only on the tube and on this length). A *round end* becomes thicker towards its tip, until it touches the wall of the tube along a closed curve; this contact has to be nondegenerate. In both cases the *tip*, i.e. the part behind these cross-sections or behind this curve, may have any shape inside the tube (for an arm: inside the continuation of its last cross-section).

(c) *`H > 0`, and the body has one end, which is thin in comparison with an elliptic cap:* the area of its cross-section is less than `πa_-²`. Here `a_- > 0` is an explicit constant, which depends on the size of a cap of the body, disjoint from this end, on whose surface the second fundamental form is positive definite, and on bounds for the second fundamental form there. (Such caps exist for every `F` and every end, if the end is made slightly shorter.)

Then for every `η > 0` the data `(γ,H)` have an exterior with mass `< η` in which no immersed minimal sphere encloses `∂M`. Consequently `m_B(γ,H) = 0`, and no exterior of `(γ,H)`, static or not, attains it.

In (a) there is no condition on `H`. But `H > 0` is allowed, for example for a round tube about an arc of a circle that is longer than the full circle, with rounded ends (4.7).
In (b) and (c) there is, apart from `H > 0`, no condition on the rest of the body, and in (b) there is no condition on the size of the two ends. Examples of arms are sufficiently thin round arms about arbitrary curves. Examples of round ends are pieces that are isometric to slightly more than a half ball, and more generally suitable pieces of convex bodies with positive Gauss curvature (4.7). So (b) holds for every body with `H > 0` and with two round arms, or with a round arm and a disjoint half ball, or with two disjoint half balls; for example for a bent dumbbell that consists of two overlapping round balls, of equal or of different radii, and of a thin neck about an arbitrary curve.
Round ends are stable under small `C^2`-perturbations. So the set of the immersions `F` with interior overlap that satisfy (b) contains nonempty `C^2`-open sets. Every body with `H > 0` can be given the property (b) by attaching two bars, which may be as short and thin as we like (a remark in 4.7, based on the gluing theorem of arXiv 1607.05604; it is not used in the proofs).
So Theorem 6 gives explicit classes of `F` with interior overlap and `H > 0` for which the target holds with admissible exteriors as defined above, without a bound for area or index.
As in Theorem 4, `M` has additional handles, and two disjoint minimal spheres enclose `∂M` together. Unlike in Theorem 4, connected minimal surfaces of genus `>= 1` that enclose `∂M` are not excluded.

### Theorem 7 (small overlaps, `H > 0` allowed: all immersed minimal spheres count)
Let `F_∘: B̄ -> R^3` be a smooth immersion that is injective on `B`, with boundary values `f_∘`. Suppose that `F_∘` satisfies the hypothesis (A) of Theorem 2 (for example, that its mean curvature is positive everywhere), or that its contact set has zero area and `R^3 \ F_∘(B̄)` is connected.
Then there is `ϵ_∘ > 0` such that for every noninjective `F` with `‖F|_{S^2}-f_∘‖_{C^4(S^2)} < ϵ_∘` and every `η > 0` the data `(γ,H)` of `F` have an exterior with mass `< η` in which no immersed minimal sphere encloses `∂M`. Consequently `m_B(γ,H) = 0`, and no exterior of `(γ,H)`, static or not, attains it.

Here `F` may overlap in the interior. Apart from the smallness of the overlap there is no condition on the shape of the body; how small the overlap has to be depends on `F_∘` (4.12). For example, if a continuous family of immersions with `H > 0` starts with injective ones, then the target holds for all *noninjective* members of the family that are close to the first noninjective one (4.12).
As in Theorem 6, `M` has additional handles, two disjoint minimal spheres enclose `∂M` together, and only spheres are excluded, not surfaces of genus `>= 1`.

### Theorem 8 (one long straight bar, `H > 0`: all immersed minimal spheres count)
A *bar* of radius `ϱ` and length `2Λϱ` is a (relatively) open subset of `B̄` that is isometric to the straight round cylinder `{x²+h² <= ϱ², |y| < Λϱ}`. So the curved surface `{x²+h² = ϱ²}` of the bar is a part of `∂B = S^2`, and the bar is connected with the rest of the body only at its two ends; a cylinder in the interior of the body is not a bar. There is an absolute constant `Λ_*` with the following property. Let `F` be noninjective with `H > 0`, and suppose that one of the following holds.

(a) The body has one end in the sense of Theorem 6 and, disjoint from it, a bar of radius `ϱ` and length `2Λϱ`, where `Λ > 6` and the area of the cross-section of the end is at most `3(Λ-4)ϱ²`.

(b) The body has a bar of radius `ϱ` and length `2Λ_*ϱ`, for some `ϱ > 0`.

Then for every `η > 0` the data `(γ,H)` have an exterior with mass `< η` in which no immersed minimal sphere encloses `∂M`. Consequently `m_B(γ,H) = 0`, and no exterior of `(γ,H)`, static or not, attains it.

Apart from `H > 0` there is no condition on the rest of the body. For example, (a) holds for every body with `H > 0` that has *one* straight round arm which is longer than `12` times its radius, with a tip of any shape in the continuation of the arm; and (b) holds for every body with `H > 0` that consists of two parts of any shape and of a sufficiently long straight round bar between them (`H > 0` is needed everywhere, also where the bar is attached). The value of `Λ_*` that comes out of the proof is larger than `4000`; it is neither computed nor optimised. The reservations made after Theorem 6 (additional handles, single spheres, only genus `0`) apply here, too.

### Theorem 9 (every noninjective `F` with `H >= 0`; only embedded minimal spheres count, but of any area and index)
Let `F` be noninjective with `H >= 0` everywhere. Then for every `η > 0`, `A_0 < ∞` and `k ∈ N` the data `(γ,H)` have an exterior with mass `< η` that has the two properties listed in Theorem 5 and in which no *embedded* minimal sphere, of any area and any index, encloses `∂M`.

Together with Theorems 1 and 4 this gives for **every** noninjective `F`, without a condition on `H`: either `(γ,H)` has no exterior at all, or the infimum of the mass over the e-admissible exteriors is `0`, and no exterior, static or not, attains it. So the target holds for every noninjective `F` if "admissible" is replaced by "e-admissible", i.e. if only embedded minimal spheres count as horizons. This remains true if besides them also all those immersed minimal spheres count that are stable, or have area `<= A_0`, or index `<= k`, with fixed `A_0`, `k`.

How much this says: (1) It does not decide the target with admissible exteriors for `H >= 0`. We cannot exclude that each of these exteriors contains an enclosing immersed minimal sphere that intersects itself, is unstable and has very large area and index. Embedded minimal surfaces of genus `>= 1` that enclose `∂M` are not excluded either (each of them has area `> A_0`).
(2) As in Theorem 5, `M` has additional handles, and several disjoint embedded minimal spheres enclose `∂M` together. If `M ≅ R^3 \ B` is required, e-admissible and strictly admissible exteriors are the same, by the argument in (2) after Theorem 5, and Theorem 9 says nothing.
(3) The proof depends on published theorems about embedded minimal discs and minimal laminations, which are listed in 4.15. For one of them, on the points where the curvature of a sequence of embedded minimal discs blows up ([Wh], after Colding and Minicozzi), our sources state the version for Riemannian metrics that we need, but they do not prove it: they refer to a paper of Colding and Minicozzi that we have not opened, and White, who works in flat `R^3`, only remarks that the proof in the Riemannian case is almost identical.

### What is not covered
*(State before Theorem 3 of `solution.md`. With that theorem nothing is open for admissible exteriors. What is said here about strictly admissible exteriors is unchanged.)*

*With weakly admissible or e-admissible exteriors*, or with a bound for the area or the index of the spheres that count as horizons, nothing remains open (Theorems 4, 5 and 9; single spheres, free topology).

*With admissible exteriors* (our reading of PC-006437: single spheres, free topology, no bound for area or index) the target remains open only for `F` with `H >= 0` everywhere that satisfy none of the conditions (a), (b), (c) of Theorem 6 and are covered neither by Theorem 7 nor by Theorem 8, namely
- in Case II with `H >= 0` everywhere, in particular with `H > 0` everywhere, if the overlap is not small in the sense of Theorem 7 (so we have no result for general bodies with a large overlap that are not contained in a mean convex tube and have neither two ends as in (b), nor a thin end as in (c), nor a long straight bar as in Theorem 8, for example if the body has two arms which taper quickly towards their tips);
- in Case I with `H >= 0` everywhere, if `H(p) = H(q) = 0` at some contact `f(p) = f(q)`, `p ≠ q` (this means that (A) fails, since (a2) follows from `H >= 0`), and (B) fails as well. (For `H > 0` nothing is open in Case I.)

*With strictly admissible exteriors* Theorems 4-9 do not apply. Then the target remains open in Case II outside the class of Theorem 3 (example with `H > 0`: a round tube of radius `a` about a plane arc of curvature `k < 1/(2a)`, bent so far that its two rounded ends overlap), and in Case I if neither (A) nor (B) holds. Examples for the latter: a ball in a socket that covers a closed hemisphere; and a flat plate `{-1 <= z <= 0}` and a curved plate `{(r-r_1)² <= z <= (r-r_1)²+1}`, both in `{r <= r_2}`, `r_2 > r_1`, joined by a pillar in `{r <= r_0}`, `r_0 < r_1`, and smoothed as in the remark at the end of 2.16 (cylindrical coordinates; `U = z` on the cavity shows that (a2) fails, and (B) fails because the wall of the cavity is connected).
Roughly, (A) and (B) both fail only if a contact of positive area, or a contact that seals a cavity or lies on the wall of a sealed cavity, cannot be pulled apart by infinitesimal rigid motions.

For `H > 0`, which the literature usually assumes, the open part is Case II: all of it for strictly admissible exteriors, and all `F` that satisfy none of the conditions of Theorem 6 and are covered neither by Theorem 7 nor by Theorem 8 for admissible ones. In Case II with `H > 0` exteriors always exist (Theorem 5), so the first alternative of the target never holds if exteriors with horizons are counted, as in the target above. See Section 5, also for what was known before.

*References.* The abbreviations [A19], [AJ19], [J18], … are explained in 5.4.

*Notation.* Letters are local to the Sections 1, 2, 3 and 4 (`N, W, P, T, D, S, …` have different meanings there). `C`, `c` are positive constants that may change from line to line.


## 1. Rigidity (proof of Theorem 1)

**The only cited result** (opened; quoted in substance). [ST02] Y. Shi, L.-F. Tam, arXiv math/0301047, Theorem 3.1. *Setting:* `N` is an orientable complete noncompact 3-manifold
(spin is automatic), `Ω ⊂ N` a bounded domain with smooth boundary, `g` a continuous metric, smooth on `Ω̄` and on `N \ Ω`, Lipschitz near `∂Ω`; the mean curvatures of
`∂Ω` from the two sides agree; there are finitely many ends, on each of which `g_ij - δ_ij = O_2(1/|x|)`; the scalar curvature off `∂Ω` is `>= 0` and in `L^1`. *Conclusion used here:* every end has ADM mass `>= 0`.

(If `M ≅ R^3 \ B`, the mass statements in Theorem 1 are contained in D. McFeron, G. Székelyhidi, arXiv 1104.2258, Theorems 1-2; see also P. Miao, arXiv math-ph/0212025, Theorems 1-2. The argument below covers every exterior.)

### 1.1 Glued manifold and the class `𝒞`

Let `(M,g)` be an exterior of `(γ,H)`. Glue `(B̄, F^*δ)` to `(M,g)` along `S^2 = ∂M` by the identity, with the smooth structure given by the normal collars: near `S^2` use coordinates `(p,s)`, `s` = signed distance, `s < 0` in the ball.
This gives a connected complete 3-manifold `X` without boundary and a metric `G`; near `S^2`, `G = ds² + γ_s` with `γ_s` smooth for `s <= 0` and for `s >= 0`, and `γ_0 = γ` from both sides.

Let `𝒞` be the set of continuous metrics `G'` on `X` such that: `G'` is smooth on `B̄` and on `M`; the mean curvatures of `S^2` from the two sides (same normal direction) agree; `G'_ij - δ_ij = O_2(|x|^{-τ'})` in the end for some `τ' > 1/2`;
`R(G') >= 0` off `S^2` and `R(G') ∈ L^1`. The data are matched exactly and `F^*δ` is flat, so `G ∈ 𝒞`. `m` denotes the ADM mass.

**Conformal changes.** Let `G'` satisfy all conditions of `𝒞` except possibly `R >= 0`. Let `q` be smooth with compact support in `X \ S^2`, and consider

  (1.1)  `8Δ_{G'} v = q v`,  `v -> 1` at infinity.

Since `X` has one Euclidean end, `‖w‖_6 <= C_S‖∇w‖_2` for `w ∈ C_c^∞(X)`. If `‖q^-‖_{L^{3/2}}` is small compared with `C_S^{-2}`, then (1.1) has a unique solution with `w = v - 1 ∈ L^6`, `∇w ∈ L^2` (Lax-Milgram for `-8Δw + qw = -q`), and

  (1.2)  `‖∇w‖_2 + ‖w‖_6 <= C‖q‖_{L^{6/5}}`.

- *Regularity.* In the coordinates `(p,s)` the operator is in divergence form with Lipschitz coefficients, so `v ∈ W^{2,p}_loc` for all `p < ∞` and `v ∈ C^1`. The coefficients stay Lipschitz after differentiation in `p`; differentiating the equation
  along `S^2` repeatedly gives the same for all tangential derivatives of `v`. So `v|_{S^2}` is smooth and `v` is smooth up to `S^2` on each side.
- *Decay.* `w ∈ L^6` is harmonic near infinity, so `w -> 0`. For `1/2 < a < 1`, `Δ|x|^{-a} < 0` for large `|x|`; comparison and scaled interior estimates give `w = O_2(|x|^{-a})`.
- *Positivity.* `v^- = max(-v,0)` has compact support; testing (1.1) with it gives `8‖∇v^-‖_2² <= ‖q^-‖_{3/2}‖v^-‖_6²`, so `v^- = 0`, and `v > 0` by the Harnack inequality.
- *Effect.* `R(v⁴G') = v^{-5}(-8Δv + R(G')v) = v^{-4}(R(G') - q)`. The mean curvature of `S^2` becomes `v^{-2}(H + 4∂_ν log v)`, the same from both sides since `v ∈ C^1`. `v⁴G'` is again AF of an order `> 1/2`, and
  since `v ∈ C^1`,

  (1.3)  `16π( m(v⁴G') - m(G') ) = -8 lim_r ∫_{|x|=r} ∂_r v = -8∫_X Δ_{G'}v = -∫_X q v`.

### 1.2 `m >= 0` on `𝒞`

Let `G' ∈ 𝒞` with order `τ'`. Let `χ_ρ` be a cutoff, `1` for `|x| <= ρ`, `0` for `|x| >= 2ρ`, and
`G_ρ = χ_ρG' + (1-χ_ρ)δ`, `e_ρ = R(G_ρ) - χ_ρR(G')`. Then `e_ρ` is smooth, supported in `𝒜_ρ = {ρ <= |x| <= 2ρ}`, `|e_ρ| <= Cρ^{-2-τ'}`. So
`‖e_ρ‖_{3/2} <= Cρ^{-τ'}` and `‖e_ρ‖_{6/5} <= Cρ^{1/2-τ'}`; both tend to `0`. The metrics `G_ρ` are uniformly equivalent to `G'`, so `C_S` is uniform. For large `ρ` solve (1.1) with `G_ρ` and `q = e_ρ`; call the solution `v = 1+w`.
`Ĝ = v⁴G_ρ` has scalar curvature `v^{-4}χ_ρR(G') >= 0` with compact support. For `|x| >= 2ρ` it is `v⁴δ` with `v` Euclidean harmonic, so it satisfies `O_2(1/|x|)`. As `G_ρ = δ` near infinity, (1.3) gives `16πm(Ĝ) = -∫e_ρ v dV_{G_ρ}`.
Here `|∫e_ρ w| <= ‖e_ρ‖_{6/5}‖w‖_6 -> 0`. With `h = G_ρ - δ = O_2(ρ^{-τ'})` on `𝒜_ρ`, `R(G_ρ)dV = (∂_i∂_jh_ij - ∂_i∂_ih_jj + O(ρ^{-2-2τ'}))dx`; `h` and `∂h` vanish on `|x| = 2ρ`, so
`∫_{𝒜_ρ}R(G_ρ) = -∫_{|x|=ρ}(∂_jh_ij - ∂_ih_jj)x^i/|x| + O(ρ^{1-2τ'}) -> -16πm(G')`, and `∫_{𝒜_ρ}χ_ρR(G') -> 0`. Therefore

  (1.4)  `m(v⁴G_ρ) -> m(G')` as `ρ -> ∞`.

*`X` orientable.* `Ĝ` satisfies the hypotheses of [ST02, Theorem 3.1] with `Ω = B`. So `m(Ĝ) >= 0`, and `m(G') >= 0` by (1.4).
*`X` not orientable.* Pass to the orientation double cover `X̂ -> X`. It is connected; `B̄` and the end `R^3 \ ball` are simply connected and lift to two disjoint copies each. Let `Ω` be the region of `X̂` between the two copies of `S^2` and two large coordinate spheres in the two
ends: a bounded domain, since `X̂` minus balls and ends is connected. The lifted metric is smooth on `Ω̄` and on `X̂ \ Ω`, the mean curvatures of all components of `∂Ω` agree from both sides, and both ends have mass `m(Ĝ)`. So again `m(Ĝ) >= 0` and `m(G') >= 0`.

In particular `m_ADM(g) = m(G) >= 0`: the first claim of Theorem 1.

### 1.3 `m(G) = 0` implies that `G` is flat off `S^2`

Let `m(G) = 0`.
*`R = 0`.* If `R(G) ≢ 0`, choose `ζ ∈ C_c^∞(X \ S^2)`, `0 <= ζ <= 1`, `ζR(G) ≢ 0`, and solve (1.1) with `G' = G`, `q = ζR(G) >= 0`. Then `v⁴G ∈ 𝒞`, because its scalar curvature is `v^{-4}(1-ζ)R(G) >= 0`, and `16πm(v⁴G) = -∫ζR(G)v < 0` by (1.3). This contradicts 1.2.
*`Ric = 0`.* Let `0 <= η ∈ C_c^∞(X \ S^2)` and `G_s = G - sηRic(G)`, `s > 0` small. Since `DR_G(h) = -Δ tr h + div div h - <h,Ric>`, `R(G_s)` is supported in `supp η`, is `O(s)`, and `∫R(G_s) dV_{G_s} = s∫η|Ric|² + O(s²)`. Solve (1.1) with `G' = G_s`, `q = R(G_s)`. By (1.2), `‖w_s‖_6 = O(s)`.
The metric `v_s⁴G_s` lies in `𝒞` (scalar flat), and `16πm(v_s⁴G_s) = -∫R(G_s)v_s = -s∫η|Ric|² + O(s²)`. By 1.2, `∫η|Ric|² = 0`. As `η` is arbitrary, `Ric(G) = 0` on both sides, up to `S^2`; in dimension 3, `G` is flat there.

### 1.4 Smoothness across `S^2`, and conclusion

Let `A_-`, `A_+` be the second fundamental forms of `S^2` from the ball side and from the `M` side. Both sides are flat up to `S^2`, so Codazzi gives `div_γA_± = dH`, and `tr_γA_± = H`. So `A_+ - A_-` is trace-free and divergence-free on `S^2`: it is the real part of a holomorphic quadratic differential, hence zero.
In a flat metric the parallel surfaces satisfy `γ_s(X,Y) = γ((1+sS)X,(1+sS)Y)`, `γ(SX,Y) = A(X,Y)`. This formula therefore holds with the same `S` for `s <= 0` and for `s >= 0`, and `G` is smooth across `S^2`.

So `(X,G)` is a complete smooth flat 3-manifold, `X = R^3/Γ` with `Γ` acting freely by isometries. If `Γ` has at least `k` elements, every point of a metric ball `B_r(x_0) ⊂ X` has at least `k` different preimages in the ball of radius `r + d_k` about a fixed lift of `x_0`, `d_k` independent of `r`. So
`k·vol(B_r(x_0)) <= (4π/3)(r+d_k)³`. The end is AF, so `vol(B_r(x_0)) ~ (4π/3)r³`. Hence `k = 1` and there is an isometry `Φ: (X,G) -> (R^3,δ)`.

`Φ|_{B̄}` and `F` are local isometries from the connected flat manifold `(B̄,F^*δ)` to `R^3`. Near each point of `B`, `Φ∘F^{-1}` (local inverse) is a local isometry between open sets of `R^3`, i.e. the restriction of an element of the full isometry group `Iso(R^3)` (reflections allowed). This element is locally constant, so
`Φ = S_0∘F` on `B̄` for one `S_0 ∈ Iso(R^3)`. As `Φ` is injective, `F` is injective on `B̄`, and `S_0^{-1}∘Φ` maps `M` isometrically onto `R^3 \ F(B)`. ∎

**Remarks.** (i) No sign of `H`, no horizon condition and no staticity is used.
(ii) Theorem 1 is not claimed as new. For the topology `R^3 \ B` it is the argument in Section 4 of [AJ19] (M. Anderson, J. Jauregui, arXiv 1611.08755; see the proof of their Theorem 1.2 and their Remark 4.4, which says for every nonembedded immersion of `B̄`:
"Hence, either m_B(Ω) > 0 or Conjecture II fails at Ω (or both)."). The only change is that uniqueness of local isometries of the ball replaces the nonexistence of Bonnet pairs of spheres.
(iii) By Theorem 1 a minimiser for noninjective `F` has positive mass. So the target splits into two questions: is `m_B(γ,H) = 0`? If not, can a static vacuum exterior of positive mass attain it?

## 2. The contact case (Theorem 2)

Assume that `F` is injective on `B` and `f` is not injective. Hypothesis (B) is assumed in 2.2-2.10, where `V_1,…,V_k` are the infinitesimal rigid motions of (b2). Hypothesis (A) is treated in 2.11-2.16, with the same collar and the same conformal method, but with an additional idea for sealed cavities. Write `K = F(B̄)`, `D = F(B)` (open), `Z_+ = Z_1 ∪ … ∪ Z_k`.
`Δ, ∇, div, K_γ` (Gauss curvature) without index refer to `(S^2,γ)`. For a map `Y: S^2 -> R^3` let `div_f Y = tr_γ <df,dY>`; so `div_f(φν) = φH`, and `div_f(V∘f) = 0` for an infinitesimal rigid motion `V`.
Order of choices in 2.2-2.10: discs `𝒱_i`, `𝒩`; `(α,Y,P)`; `U`, `U_i, ρ_1, c_3`; then `ε`, then `t`, then `j`, then `κ`.
`C, c` denote positive constants independent of `ε, t, j, κ`, except in the proof of Lemma 2.5 (`C = C(t)`), in 2.7 (`C = C(ε,t)`) and in 2.8 (`C = C(ε,t,j)`).

*Idea for (B).* A thin collar of thickness `tα` is inserted between `∂M` and a flat exterior whose boundary `f_t` is a small deformation of `f`. The collar is chosen so that the boundary data stay exactly `(γ,H)`; its scalar curvature is then bounded.
Near `Z_1,…,Z_k` the deformation pulls the sheets apart by rigid motions, and the collar is flat. Near `Z_0` the sheets of `f_t` remain in contact, but the collars separate them by about `2tα`, and the curvature of the collar is positive there if `-Δα` is large.
The remaining negative curvature is `O(1)` on a set of thickness `O(t)` that faces the unbounded component `W_0`. It is removed by a conformal factor of size `ε >> t`, which costs mass `O(ε)`.

### 2.1 Geometry of the contact set

**Lemma 2.1.** (i) `f(S^2) ∩ D = ∅`. (ii) If `f(p) = f(q) = y`, `p ≠ q`, then `ν(q) = -ν(p)` and `f^{-1}(y) = {p,q}`. (iii) `𝒞 = {(p,q): p ≠ q, f(p) = f(q)}` and `Z` are compact. If `p ∈ S^2 \ Z`, then near `f(p)` the set `K` is the image of a neighbourhood of `p`, so it lies on one side of the surface;
the other side belongs to one component `c(p)` of `R^3 \ K`, and `c` is locally constant on `S^2 \ Z`. So `S_out = {p ∈ S^2 \ Z: c(p) = W_0}` is open.
(iv) If `H(p)+H(q) > 0` for all `(p,q) ∈ 𝒞`, then `Z` lies in a finite union of `C^1` arcs, so `area(Z) = 0`. (v) There are `p_* ∈ S_out`, `x_0 ∈ R^3` with
`|f(p_*) - x_0| = R_* > |f(p) - x_0|` for all `p ≠ p_*`, and `H(p_*) > 0`.

*Proof.* (i) If `f(p) = F(q)`, `q ∈ B`, then `F` maps a neighbourhood `N_q ⊂ B` of `q` diffeomorphically onto a neighbourhood of `F(q)`. Points `p' ∈ B` near
`p`, outside `N_q`, have `F(p') ∈ F(N_q)`: contradiction to injectivity on `B`. (ii) Near `y` the images of one-sided neighbourhoods of `p` and of `q` in
`B` are disjoint open sets bounded by smooth sheets through `y`. Each contains an open ball touching `y`; two such balls are disjoint only if the sheets
are tangent and the domains lie on opposite sides. Three pairwise disjoint such domains are impossible. (iii) If `(p_i,q_i) ∈ 𝒞`, `p_i -> p`, `q_i -> q`, then `f(p) = f(q)`, and `p ≠ q` because `f` is locally injective. So `𝒞` and its projection `Z` are compact.
If `p ∉ Z`, then `F^{-1}(f(p)) = {p}` by (i), and by compactness points of `K` near `f(p)` have all their preimages near `p`. The rest is clear.
(iv) At a contact write the sheets as graphs `u_1 <= u_2` over the common tangent plane, `D` lying below graph `u_1` (near `p`) and above graph `u_2` (near `q`).
With `H(p) = -div(∇u_1/√(1+|∇u_1|²))` and `H(q) = +div(∇u_2/√(1+|∇u_2|²))`, at every contact point `∇u_1 = ∇u_2` and
`H(p)+H(q) = a^{ij} ∂_ij(u_2-u_1)` with `(a^{ij})` positive definite. So some `∂_ij(u_2-u_1) ≠ 0`. Points of `Z` near `p` have their partners near `q` (by (ii) and (iii)), so they correspond to zeros of `u_2-u_1 >= 0`. These are critical points,
so they lie in `{∂_i(u_2-u_1) = 0}`, which is a `C^1` curve near this point. Use compactness. (v) Let `y_1 = f(p_*)` be a point of `K` farthest from some
`o`. Near `y_1`, `K` lies in a ball with `y_1` on its boundary, so by (ii) `p_* ∉ Z`. Put `x_0 = o + s(o-y_1)`, `s > 0`. The ball about `x_0` through `y_1`
contains the ball about `o` through `y_1`, and the two spheres meet only at `y_1`. The ray from `y_1` in the direction `y_1 - o` leaves `K` at once, so `p_* ∈ S_out`. Comparison with the sphere gives `H(p_*) >= 2/R_*`. ∎

If `R^3 \ K` is connected, then `S_out = S^2 \ Z`; so (B) holds with `k = 0` if also `area(Z) = 0`. This and (iv) prove example (1) of Theorem 2.

Fix closed discs `𝒱_2 ⋐ 𝒱_1 ⋐ 𝒱 ⋐ 𝒱^+ ⊂ S_out` about `p_*` with `H > 0` on `𝒱^+` and `f` injective on a neighbourhood of `𝒱^+`.

### 2.2 The parameters

*Scaling.* The set of the `(p,q) ∈ 𝒞` with `p ∈ Z_+` is compact, and then `q ∈ Z_+` by (b1). So we may multiply `V_1,…,V_k` by a large constant and assume

  (2.0)  `<V_i(f(p)) - V_j(f(p)), ν(p)> <= -4`  for all `(p,q) ∈ 𝒞` with `p ∈ Z_i`, `q ∈ Z_j`, `i,j >= 1`.

*The discs `𝒩`.* Let `O_0,…,O_k` be disjoint open sets with `Z_i ⊂ O_i`, `O_i ∩ 𝒱^+ = ∅`. By (b3) the open set `S^2 \ Z_+` is connected, so it contains a compact connected surface `𝒮` with smooth boundary and `S^2 \ (O_1 ∪ … ∪ O_k) ⊂ int 𝒮`.
The components of `S^2 \ 𝒮` are open discs, because `𝒮` is connected. Let `𝒩` be the union of their closures: finitely many disjoint closed discs `𝒩_1,…,𝒩_l` with smooth boundary, `Z_+ ⊂ int 𝒩`, and each `𝒩_λ` lies in one of `O_1,…,O_k`. (`𝒩 = ∅` if `k = 0`.)

For `α > 0` and a vector field `P` on `S^2` let `T = 2αA + L_Pγ`, and let `R_0` be the function on `S^2 × [0,1]` given by the formula (2.4) below. (It is the limit of the scalar curvature of the collar as `t -> 0` only where `Y = 0`, for example near `Z_0`. Only there it is used.)

**Lemma 2.2.** There are `α ∈ C^∞(S^2)`, a smooth map `Y: S^2 -> R^3`, a smooth vector field `P` on `S^2`, an open set `U_* ⊃ Z_0` and `c_0 > 0` such that
1. `1/2 <= α <= 2`, and `α = 1` near `𝒱^+ ∪ 𝒩`;
2. `Y = ν` near `𝒱`, `Y = ν + V_i∘f` near `𝒩 ∩ O_i` (`1 <= i <= k`), `Y = 0` near `Ū_*`, and `P = 0` on `𝒱 ∪ 𝒩`;
3. `div P = div_f Y - αH` on `S^2`;  4. `R_0 >= 2c_0` on `Ū_* × [0,1]`.

*Proof.* *The function `α`.* If `Z_0 = ∅`, put `α = 1`. Otherwise `Z_0 ≠ S^2`; fix a bump `θ >= 0`, `∫θ = 1`, with support in a closed disc disjoint from `Z_0`, and a cutoff `η_2` equal to `1` near `𝒱^+ ∪ 𝒩` with support disjoint from `Z_0`. Let `M_0 >= 1`.
As `Z_0` is compact with zero area, it has neighbourhoods `U_n` with `area(U_n) -> 0`. Take `η ∈ C^∞(S^2;[0,1])`, `supp η ⊂ U_n`, `η = 1` near `Z_0`, and solve `-Δa = 2M_0(η - (∫η)θ)`, `∫a = 0`.
By `L^4` theory and `W^{2,4} ⊂ C^{1,1/2}`, `‖a‖_{C^{1,1/2}} <= C M_0 area(U_n)^{1/4}`, and this is `<= 1/2` if `n` is large. Put `α = 1 + (1-η_2)a`. Then 1 holds, `‖α‖_{C^1}` is bounded independently of `M_0`, and `-Δα = 2M_0` near `Z_0`.

*The map `Y` and the field `P`.* Let `ζ_1 ∈ C_c^∞(O_1 ∪ … ∪ O_k)`, `ζ_1 = 1` near `𝒩`; `η_1 ∈ C_c^∞(int 𝒱^+)`, `η_1 = 1` near `𝒱`; and let `β_0 >= 0` be a bump with compact support in `int 𝒱^+ \ 𝒱` and `∫β_0 H = 1`. Put `Y = ζ_1(ν + V_i∘f) + (η_1 + cβ_0)ν` (`V_i` on `O_i`), where the constant `c` is chosen such that `r := div_f Y - αH` has integral zero.
Near `𝒩` and on `𝒱` we have `div_f Y = H`, `α = 1`, so `r = 0`. As `‖α‖_{C^1} <= C` with `C` independent of `M_0`, `r` is bounded in `W^{1,4}` independently of `M_0`. Solve `ΔΨ = r`; then `‖∇Ψ‖_{W^{2,4}} <= C`.
On each of the disjoint closed discs `𝔻_0 := 𝒱`, `𝔻_λ := 𝒩_λ` (`1 <= λ <= l`) the field `∇Ψ` is divergence free, so `∇Ψ = J∇χ_λ` there, with `J` the rotation by 90°, `χ_λ` smooth up to the boundary and `∫_{𝔻_λ}χ_λ = 0`.
Let `χ̃_λ ∈ C^∞(S^2)` be extensions with disjoint supports and `‖χ̃_λ‖_{W^{3,4}} <= C‖χ_λ‖_{W^{3,4}(𝔻_λ)} <= C` (Stein's extension operator). Put `P = ∇Ψ - Σ_λ J∇χ̃_λ`. As `div J∇(·) = 0`, 2 and 3 hold, and `|P| + |∇P| <= C` with `C` independent of `M_0`.

*The function `R_0`.* On `Z_0`, `|A|, |T|, |P|, |∇H|` are bounded independently of `M_0`, and `6σ²-6σ+1 >= -1/2`. So `R_0 >= (2/α)·2M_0 - C >= 2M_0 - C` on `Z_0 × [0,1]`. Fix `M_0` such that this is `>= 1`. By continuity 4 holds with `c_0 = 1/4` for a small neighbourhood `U_*` of `Z_0`. ∎

### 2.3 The collar

*The deformation `f_s`.* Let `ρ_i^s = exp(sV_i)` be the one-parameter group of rigid motions generated by `V_i`. There is a smooth family of immersions `f_s: S^2 -> R^3`, `0 <= s <= t_0`, with `f_0 = f`, `∂_s f_s|_{s=0} = Y`, and
`f_s = ρ_i^s∘(f + sν)` near `𝒩 ∩ O_i`, `f_s = f + sν` on `𝒱`, `f_s = f` near `Ū_*`: take `f_s = (1-ζ_2)(f + sY) + ζ_2 ρ_i^s∘(f+sν)` with a cutoff `ζ_2`, `ζ_2 = 1` near `𝒩`, whose support lies in the interior of the part of `O_1 ∪ … ∪ O_k` where `Y = ν + V_i∘f`.
Denote metric, outward normal, second fundamental form and mean curvature of `f_s` by `γ^s, ν_s, A^s, H^s`.

For `0 < t <= t_0` consider on `S^2 × [0,1] ∋ (x,σ)`

  (2.1)  `g^c = t²α² dσ² + γ_σ(dx + tP dσ, dx + tP dσ)`,  `A_σ = (1/(2tα)) (∂_σγ_σ - t L_Pγ_σ)`,  `H_σ = tr_{γ_σ} A_σ`,

where `A_σ` is the second fundamental form of `S^2 × {σ}` for the unit normal `(∂_σ - tP)/(tα)`. The Gauss equation and the variation formula of `H` give

  (2.2)  `R(g^c) = 2K_{γ_σ} - H_σ² - |A_σ|² - (2/(tα)) ( tΔ_{γ_σ}α + ∂_σH_σ - tP(H_σ) )`.

((2.1)-(2.2) were checked with exact rational arithmetic: `code/check_collar_formula.py`. The end conditions of Lemma 2.3 and (2.4) were checked by independent code: `code/collar_local_test.py`, `code/collar_global_test.py`, `code/collar_rigid_test.py`, `code/collar_global_rigid_test.py`; the last two treat deformations that contain a rigid motion, `Y = ν + V_i∘f` near `𝒩`.)

**Lemma 2.3.** There are `C_0 > 0`, a smaller `t_0 > 0`, and metrics `γ_σ = γ_{σ,t}`, smooth in `(x,σ,t) ∈ S^2×[0,1]×[0,t_0]`, such that for `0 < t <= t_0`:
1. at `σ = 0`: induced metric exactly `γ`, mean curvature exactly `H`;  2. at `σ = 1`: induced metric `γ^t` and second fundamental form `A^t`;
3. over `𝒱_1 ∪ 𝒩`, `(x,σ) -> f(x) + σtν(x)` is a local isometry of `g^c` into flat space;  4. `|R(g^c)| <= C_0` everywhere, `R(g^c) >= c_0` over `U_*`, and `R(g^c) = 0` over `𝒱_1 ∪ 𝒩`.

*Proof.* Let `γ̂_σ = γ^{σt} = γ + tσγ̇ + O(t²)` with `γ̇ = 2 sym<df,dY>`, `tr_γ γ̇ = 2 div_f Y`, and `Â_σ = (1/(2tα))(∂_σγ̂_σ - tL_Pγ̂_σ)`, which is smooth down to `t = 0`. By Lemma 2.2(3), at `t = 0`,
`tr Â_σ = (div_f Y - div P)/α = H`  (*). Let `T = 2α(A^t - Â_1)°` (trace-free part for `γ^t`) and

  (2.3)  `γ_σ = γ̂_σ + t(σ²-σ)T + b_σ γ̂_σ`,  `b_σ = b_0'σ(1-σ)² + b_1'σ²(σ-1)`,
  `b_1' = tα tr_{γ^t}(A^t - Â_1)`,  `b_0' = tα(H - tr_γ Â_0) + (t/2) tr_γ T`.

By (*) and `tr T|_{t=0} = 0` we have `b_σ = t²·(smooth)`. At `σ = 1`: `A_1 = Â_1 + T/(2α) + (b_1'/(2tα))γ^t = A^t`. At `σ = 0`: `γ_0 = γ` and
`H_0 = tr_γÂ_0 - tr_γT/(2α) + b_0'/(tα) = H`. This proves 1 and 2. Over `𝒱_1 ∪ 𝒩`, `α = 1`, `P = 0` and `γ̂_σ = (f+σtν)^*δ`, because `ρ_i^{σt}` is an isometry. So `Â_σ` is the second fundamental form of the parallel surface `f + σtν`, `Â_1 = A^t`, `Â_0 = A`, hence `T = 0`, `b = 0`: 3.
At `t = 0`, `H_σ = H + (2σ-1) tr T/(2α) = H` for all `σ`. As `H_σ` is smooth in `t`, `∂_σH_σ = O(t)` and (2.2) is bounded uniformly in `t`.
Over `U_*`: `f_s = f`, `γ̂_σ = γ`, `T = 2αA + L_Pγ` with `tr T = 2αH + 2div P = 0`, `b = 0`. With `p = σ²-σ`, `det(1+tpT) = 1 - t²p²|T|²/2`, so
`H_σ = H - (t/(2α)) p p'|T|² + O(t²)`, and `A_σ -> A + (σ-1)T/α`. As `t -> 0`, (2.2) converges uniformly on `Ū_*×[0,1]` to

  (2.4)  `R_0 = -|A|² - |A + (σ-1)T/α|² + (2/α)( -Δα + P(H) ) + α^{-2}(6σ²-6σ+1)|T|²`   (using `2K_γ - H² = -|A|²`).

By Lemma 2.2(4), `R_0 >= 2c_0` there, so `R(g^c) >= c_0` for small `t`. ∎

From now on `U_*, 𝒩, α, Y, P, f_s, c_0, C_0` are fixed. Let `U = U_* ∪ int 𝒩`, an open neighbourhood of `S^2 \ S_out = Z_0 ∪ Z_+`. So `R(g^c) >= 0` over `U ∪ 𝒱_1`.

### 2.4 Gluing: the manifold `M_t`

Let `F_t(rω) = F(rω) + η_6(r)(f_t(ω) - f(ω))`, `ω ∈ S^2`, with a cutoff `η_6` equal to `1` near `r = 1` and `0` near `r = 0`. So `F_t: B̄ -> R^3` is smooth, `F_t|_{S^2} = f_t`, and `F_t -> F` in `C^∞(B̄)`.

**Lemma 2.4.** For small `t > 0`, `F_t` is an immersion, `F_t` is injective on `B`, and `f_t(p) = f_t(q)`, `p ≠ q`, holds if and only if `(p,q) ∈ 𝒞` and `p ∈ Z_0`.

*Proof.* As `F_t -> F` in `C^1`, there is `δ_1 > 0` such that for small `t` the map `F_t` is an immersion and is injective on subsets of `B̄` of diameter `<= δ_1`. If `F_{t_n}(x_n) = F_{t_n}(y_n)`, `|x_n-y_n| >= δ_1`, `t_n -> 0`, then a subsequence of `(x_n,y_n)` converges to a pair in `𝒞`, by injectivity of `F` on `B` and Lemma 2.1(i).
So it is enough to consider `x, y ∈ B̄` near `p, q` for `(p,q) ∈ 𝒞`; by compactness of `𝒞` finitely many such neighbourhoods suffice.
If `p ∈ Z_0`, then `q ∈ Z_0`, and `F_t(rω) = F(rω)` for `ω` near `p` or `q`. So `F_t(x) = F_t(y)` with `x ≠ y` means `(x,y) ∈ 𝒞`, and `x ∈ Z_0`, because `x` is near `Z_0`, hence not in `Z_+`.
If `p ∈ Z_i`, `q ∈ Z_j`, `i,j >= 1`, take coordinates with origin `f(p)` and `z`-axis along `ν(p) = -ν(q)`. Near the origin `F` maps the points near `p` into `{z <= u_1(x')}` and those near `q` into `{z >= u_2(x')}`, with `u_1 <= u_2` smooth and `∇u_1(0) = ∇u_2(0) = 0`. As `F_t(x) = F(x) + t(Y(p) + o(1))` for `x -> p`, `t -> 0`, the points
`F_t(x)` satisfy `z <= u_1(x') + t(1 + <V_i(f(p)),ν(p)> + o(1))`, and in the same way `z >= u_2(x') + t(-1 + <V_j(f(p)),ν(p)> - o(1))` for the points `F_t(y)`. By (2.0) the second bound exceeds the first by at least `t(4 - 2 - o(1)) > 0`. So `F_t(x) ≠ F_t(y)`. ∎

Let `D_t = F_t(B)`, `W_t = R^3 \ F_t(B̄)` and `Ŵ_t = R^3 \ D_t = W_t ∪ f_t(S^2)`. Lemma 2.1(i),(ii) hold for `F_t` and `D_t`, with the same proof.
(`Ŵ_t` is a closed set. The contacts in `Z_+` are open in `Ŵ_t`: there the sheets of `f_t` have a positive distance.)

**Lemma 2.5.** `M_t = (S^2×[0,1]) ∪ Ŵ_t / ((x,1) ~ f_t(x))` is a smooth manifold with boundary `S^2×{0}`, diffeomorphic to `R^3 \ B`. The metric `ḡ_t` given by
`g^c` on the collar and `δ` on `Ŵ_t` is `C^{1,1}` near `{σ=1} ∪ Ŵ_t` and smooth away from `f_t(S^2 \ 𝒱_1)`.

*Proof.* Let `E(x,r) = f_t(x) + rν_t(x)`, `-r_0 < r <= 0`. There is `r_0 > 0` independent of `t` such that `E` is injective on `{r<0}` with values in `D_t`, because `F_t` is injective on `B` and `F_t -> F` in `C^∞(B̄)`. Fix `t`. Let `E^c(x,r)`, `-r_1 < r <= 0`, be the
normal exponential map of the face `σ = 1` of the collar, where `0 < r_1 <= r_0` is so small (depending on `t`) that `E^c` is a diffeomorphism onto a neighbourhood of this face in `S^2 × (0,1]`. Then `E^*δ = dr² + h_r`, `(E^c)^*g^c = dr² + h^c_r`, and by Lemma 2.3(2) `h^c_r - h_r` vanishes
to first order at `r = 0`. The set `𝒪 = Ŵ_t ∪ E(S^2×(-r_1,0])` is open in `R^3`: a point near `y ∈ f_t(S^2)` lies in `W_t`, on `f_t(S^2)`, or in `D_t` on the inner side of
one of the at most two sheets through `y`. `M_t` is the union of `S^2×[0,1)` and `𝒪`, glued along `E^c(x,r) ~ E(x,r)`, `-r_1 < r < 0`. This is a smooth manifold; removing the collar shows
that it is diffeomorphic to the complement of the smoothly embedded open ball `F_t({|x|<1-s})`, hence to `R^3 \ B`: the embeddings `x -> F_t(λx)`, `0 < λ <= 1-s`, are isotopic, after rescaling they tend to the linear map `DF_t(0)` as `λ -> 0`, and isotopies of embedded balls extend to `R^3`. On `𝒪`, `ḡ_t = δ + k`, with `k = 0` on `Ŵ_t` and
`k = (E^{-1})^*(h^c_r - h_r)`, so `|k| <= Cr²`, `|∂k| <= C|r|`, `|∂²k| <= C`. Near `y` the inner sides of the two sheets are disjoint, `k = k_1 + k_2` with `k_i` supported on the inner
side of sheet `i`, and each `k_i`, extended by zero across its own sheet, is `C^{1,1}`. ∎

*This is the point where the contacts in `Z_0` are opened: two sheets that touch at `y` are both interior surfaces of `M_t`; the boundary `∂M_t` lies at depth about `tα` behind each of them.*

### 2.5 The slack function

Fix open neighbourhoods `U_1 ⋐ U_2 ⋐ U_3 ⋐ U` of `S^2 \ S_out` and put `S_i = S^2 \ U_i`: compact subsets of `S_out`, `S_1 ⊃ S_2 ⊃ S_3`.

**Uniform chart.** There are `ρ_1, Λ_1 > 0` such that for all small `t` there is an embedding `X_t: S_1×[0,ρ_1] -> M_t`, `X_t(x,0) = (x,0) ∈ ∂M_t`, in which `ḡ_t` is Lipschitz with
constant `Λ_1` and has ellipticity constant `Λ_1`. Construction: let `φ_s` be the flow of `-P` and `I(x,s) = ∫_0^s α(φ_{s'}(x)) ds'`. For `0 <= s <= t` let `X_t(x,I(x,s))` be the collar point
`(φ_s(x), s/t)`; for `ϱ >= I(x,t)` let `X_t(x,ϱ) = f_t(φ_t x) + (ϱ - I(x,t)) ν_t(φ_t x)`. With `ϱ` as second coordinate the metric is

 `(dϱ - d_xI(x,s))² + φ_s^*γ_{s/t}` in the collar, and `(dϱ - d_xI(x,t))² + φ_t^*h_{ϱ-I(x,t)}` outside,  `h_r` = metric of the parallel surfaces of `f_t`.

The two expressions agree at `s = t`, and their first derivatives are bounded independently of `t`, since `∂_s γ_{s/t} = t^{-1}(∂_σγ_σ)|_{σ=s/t} = O(1)`. `X_t` is injective for small `ρ_1` and small `t`,
because `S_1` is a compact subset of `S_out`: the points `f(x) + ϱν(x)`, `x` near `S_1`, `0 < ϱ <= 2ρ_1`, lie in `W_0`, and `f(S_1)` has a positive distance from the image of the complement of any neighbourhood of `S_1`. We take `ρ_1` so small that `X_t` is defined with these properties on `S_1×[0,2ρ_1]`. `X_t` is smooth on both sides of the face `s = t` and `C^{1,1}` across it. In this chart `Δ_{ḡ_t}u = g^{ij}∂_iju + b^i∂_iu`
with `|b| <= C(Λ_1)` a.e. Functions that are `C^{1,1}` on `M_t` become `W^{2,∞}` strong solutions in the chart; the maximum principle, the Hopf lemma, barriers and the Harnack inequality are used below for strong solutions with bounded measurable `b`.

Let `χ_t ∈ C^∞(M_t;[0,1])` with `χ_t = 1` on the collar over `S^2 \ (U ∪ 𝒱_1)` and support in `X_t((S_3 \ 𝒱_2)×[0,3t])`. Let `h = h_t`, `G = G_t` solve

  `Δh = 0`, `h = 0` on `∂M_t`, `h -> 1` at infinity;  `-ΔG = χ_t`, `G = 0` on `∂M_t`, `G -> 0` at infinity  (`Δ = Δ_{ḡ_t}`).

Both exist, are `C^{2,a}` (the coefficients `g^{ij}` and `b^i` are Lipschitz for fixed `t`) and are smooth where `ḡ_t` is; `0 < h < 1`, `G > 0` inside.
Let `𝒵 = {|y-x_0| > R_* - 2c_3} ∩ (W_t ∪ collar over 𝒱_2)`, with the flat coordinate `y` of `R^3` (Lemma 2.3(3)). For `c_3` small and `t` small, `𝒵` is the part of `{|y-x_0| > R_*-2c_3}` outside `K`, its
inner boundary is part of `f(𝒱_2) ⊂ ∂M_t`, `ḡ_t = δ` on `𝒵`, and `supp χ_t ∩ 𝒵 = ∅`; this holds because `y_* = f(p_*)` is the only farthest point of `K` from `x_0`.

**Lemma 2.6.** There are `c_1, C_1, t_1 > 0` such that for `t <= t_1`:
(a) `c_1ϱ <= h <= C_1ϱ` on `X_t(S_2×[0,ρ_1])`;  (b) `G <= C_1 t h` on `M_t`;  (c) `|∇h| <= C_1(1+|y-x_0|²)^{-1}` and `|∇G| <= C_1 t (1+|y-x_0|²)^{-1}` on `𝒵' = 𝒵 ∩ {|y-x_0| > R_*-c_3}`;
(d) near infinity `h = 1 - a_h/|y| + O(|y|^{-2})`, `G = a_G/|y| + O(|y|^{-2})` with `0 <= a_h <= C_1`, `0 <= a_G <= C_1t`.

*Proof.* *Uniform bi-Lipschitz model.* Let `2t < r_0`, `r_0` from the proof of Lemma 2.5. The map that is the identity on `Ŵ_t` and `(x,σ) -> f_t(x) - (1-σ)tα(x)ν_t(x)` on the collar is a bi-Lipschitz homeomorphism of `M_t` onto the complement in `R^3` of an open set, with constants independent of `t`.
Hence functions on `M_t` vanishing on `∂M_t`, extended by zero, satisfy the Sobolev inequality `‖u‖_6 <= C‖∇u‖_2` with uniform `C`.
(a) Let `K ⊂ {|y-x_0| <= R_2-1}`. By the maximum principle `h >= 1 - R_2/|y-x_0|` for `|y-x_0| >= R_2`. The set `{f(x)+(ρ_1/2)ν(x): x ∈ S_1}` is a compact subset of the connected open set `W_0`; join it to
`{|y-x_0| = 2R_2}` inside a compact connected `𝒜 ⊂ W_0`. For small `t`, `𝒜 ⊂ W_t` with a uniform distance to `∂W_t` (`F_t -> F`), and there `h` is a positive Euclidean harmonic function. Harnack's inequality gives `h >= c` on `𝒜`, and by further Harnack chains in
the chart, `h >= c` on `X_t(S_{12}×[ρ_1/4,ρ_1])` for a compact set `S_{12}` with `S_2 ⊂ int S_{12}`, `S_{12} ⊂ int S_1`. The Hopf lemma, with constants depending only on `Λ_1, ρ_1, c`, gives the lower bound in (a). The upper bound follows from `0 <= h <= 1`, `h = 0` on `∂M_t` and the standard boundary barrier in the chart.
(b) Let `Q` solve `-ΔQ = 1` on `𝒳 = X_t(S_2×[0,ρ_1])`, `-ΔQ = 0` elsewhere, `Q = 0` on `∂M_t`, `Q -> 0`. Testing with `Q` and the uniform Sobolev inequality bound `‖∇Q‖_2`, and Moser iteration gives `sup Q <= C`. The same barrier gives `Q <= Cϱ` on `𝒳`. By (a), `Q <= C h` on `𝒳`. Outside `𝒳` both functions are harmonic, both vanish on `∂M_t`, and `Q -> 0 < 1`; the maximum principle gives `Q <= Ch` on `M_t`.
Now let `ξ ∈ C^∞(S^2)` with `ξ = 1` on `S_3`, `supp ξ ⊂ int S_2`; `l(ϱ)` with `l(0) = 0`, `l'(ϱ) = 2L(3t-ϱ)_+`; `η_4(ϱ)` a cutoff, `1` for `ϱ <= ρ_1/2` and `0` near `ρ_1`; and
`Θ = ξ(x)l(ϱ)η_4(ϱ)` in the chart, `0` elsewhere. Then `l <= 9Lt²`, `l <= 6Ltϱ`, `|l'| <= 6Lt·1_{ϱ<3t}`, and a.e. `-ΔΘ >= 2Lξ g^{ϱϱ}1_{ϱ<3t} - C(|l'| + l)1_{supp ξ} >= χ_t - C't·1_𝒳` if `L` is fixed large. So
`G <= Θ + C'tQ` by the maximum principle, and `Θ <= 6Ltϱ <= (6L/c_1) t h` on `𝒳` by (a). This proves (b).
(c) On `𝒵`, `h` and `G` are Euclidean harmonic, `0 <= h <= 1`, `0 <= G <= C_1t`, and vanish on the fixed smooth surface piece `f(𝒱_2) ∩ ∂𝒵`. Boundary and interior gradient estimates give (c) for `|y-x_0| <= 2R_2`. For `|y-x_0| >= R_2`,
`0 <= 1-h <= R_2/|y-x_0|` and `0 <= G <= C_1tR_2/|y-x_0|`; gradient estimates on balls of radius `|y-x_0|/4` give the decay, and (d) follows from the expansion of decaying harmonic functions. ∎

### 2.6 The conformal metric

For `0 < ε <= 1/4` let `φ = h - (C_0/(4ε))G`, `w = 1 - εφ`, `g¹ = w⁴ḡ_t`, where `t <= min(t_0, t_1, c_4ε)` with `c_4` so small that `(C_0/(4ε))C_1t <= 1/2`. By Lemma 2.6(b), `h/2 <= φ <= h`, so `1-ε <= w <= 1`.
- *Scalar curvature.* `R(g¹) = w^{-5}(-8Δw + R(ḡ_t)w) = w^{-5}(8εΔφ + R(ḡ_t)w) = w^{-5}(2C_0χ_t + R(ḡ_t)w)` a.e. Where `χ_t < 1` we are over `U ∪ 𝒱_1` in the collar (`R(ḡ_t) >= 0`) or in `W_t` (`R(ḡ_t) = 0`). Where
  `χ_t = 1`, `2C_0 + R(ḡ_t)w >= C_0`. So `R(g¹) >= 0` a.e., with compact support.
- *Boundary data.* `w = 1` on `∂M_t`, so the induced metric is exactly `γ`. The mean curvature is `H + 4N(w) = H - 4εN(φ) <= H - 2εN(h) < H` everywhere, by the Hopf lemma. By Lemma 2.6(a), `N(φ) <= N(h) <= C_1` over `S_2 ⊃ 𝒱_2`, so `H - H(g¹) <= 4C_1ε` there.
- *Mass.* Near infinity `g¹ = w⁴δ`, `w = 1 - ε + εa_φ/|y| + O(|y|^{-2})`, `a_φ = a_h + C_0a_G/(4ε) ∈ [0,C]`. In the coordinates `x = (1-ε)²y` this is AF of order 1 in the sense of Section 0, and `0 <= m_ADM(g¹) = 2(1-ε)εa_φ <= Cε`. (The same rescaling is understood for `g², g³` below.)

### 2.7 Smoothing (ε and t fixed)

`g¹` is `C^{1,1}` near `Σ = f_t(S^2 \ int 𝒱_1) ⊂ 𝒪 ⊂ R^3` and smooth elsewhere. Let `ξ_1 ∈ C_c^∞(𝒪)`, `ξ_1 = 1` near `Σ`, with support disjoint from `∂M_t` and from `𝒵'`, and `g_j = ξ_1(g¹ * J_{1/j}) + (1-ξ_1)g¹` (`J_{1/j}` a standard mollifier in the coordinates
of `R^3`). Then `g_j` is smooth, `g_j -> g¹` in `C^{1,a}`. Write `R(g) = 𝖠(g)∂²g + 𝖡(g,∂g)`. Since `𝖠(g¹)` is Lipschitz, `∂²g¹` bounded and `𝖡(g¹,∂g¹)` continuous, `R(g¹*J_{1/j}) - R(g¹)*J_{1/j} -> 0` uniformly, and `R(g¹)*J_{1/j} >= 0`. Where
`ξ_1 < 1` on `supp ξ_1`, `g¹` is smooth and `g_j -> g¹` in `C²`. So `R(g_j) >= -τ_j` with `τ_j -> 0`, and `R(g_j) >= 0` off `supp ξ_1`. Let `ξ_2 ∈ C_c^∞(int M_t)`, `0 <= ξ_2 <= 1`, `ξ_2 = 1` on `supp ξ_1`, and solve `-8Δ_{g_j}ϑ_j = 2τ_jξ_2`, `ϑ_j = 0` on `∂M_t`, `ϑ_j -> 0`.
Then `0 <= ϑ_j <= Cτ_j`, `‖ϑ_j‖_{C^1} <= C(ε,t)τ_j` with decay `O(|y|^{-1})`, `O(|y|^{-2})` for the gradient. Put `v_j = 1+ϑ_j`, `g² = v_j⁴g_j`. For `j` large: `R(g²) = v_j^{-5}(2τ_jξ_2 + R(g_j)v_j) >= 0`; the boundary metric is `γ`;
`H(g²) = H(g¹) + 4N(ϑ_j) < H`; and `|m(g²) - m(g¹)| <= Cτ_j`. Now `g²` is smooth on `M_t`.

### 2.8 Raising the mean curvature to exactly H (ε, t, j fixed)

Let `ψ = (H - H(g²))/4 > 0`, a smooth function on `∂M_t`. Let `ϱ` be the `g²`-distance to `∂M_t`, smooth on `{ϱ <= ϱ_0}`; extend functions on `∂M_t` constantly along normals. Let `ω(τ) = e·exp(-1/(1-τ))` for `τ < 1`, `ω = 0` for `τ >= 1`: smooth on `[0,∞)`, `ω(0) = 1`, `-ω' >= ω`.
Put `a_κ(ϱ) = ∫_0^ϱ ω(s/κ)ds <= κ`. Let `G^*` solve `-Δ_{g²}G^* = ξ_3`, `G^* = 0` on `∂M_t`, `G^* -> 0`, with `ξ_3 ∈ C_c^∞(M_t;[0,1])`, `ξ_3 = 1` on `{ϱ <= ϱ_0}`. Let `ξ_4(ϱ)` be a cutoff (`1` for `ϱ <= ϱ_0/2`, `0` for `ϱ >= ϱ_0`) and put

  `v = 1 + ψ_κ a_κ(ϱ)ξ_4(ϱ) + C_2κG^*`,  `ψ_κ = ψ - C_2κN(G^*)`,  `C_2 = C_6( ‖ψ‖_{C²} + ‖N(G^*)‖_{C²} )`,

where `C_6 >= 1` depends only on `g²` near `∂M_t` and on `ξ_4`, and is fixed by the next estimate. Let `κ <= min(1/C_2, ϱ_0/2)` be so small that `ψ_κ > 0`; then `‖ψ_κ‖_{C²} <= ‖ψ‖_{C²} + ‖N(G^*)‖_{C²}`.
As `<∇ψ_κ,∇ϱ> = 0`, for `ϱ <= κ`: `-Δ(ψ_κa_κ) = ψ_κ|ω'|/κ - ψ_κωΔϱ - a_κΔψ_κ >= ψ_κω(1/κ - |Δϱ|) - κ|Δψ_κ| >= -κ|Δψ_κ|` for small `κ`. For `ϱ >= κ`, `a_κ` is a constant `<= κ`, and `|Δ(ψ_κa_κξ_4)| <= C_6κ‖ψ_κ‖_{C²}`.
So `-Δ(ψ_κa_κξ_4) >= -C_6κ‖ψ_κ‖_{C²}ξ_3 >= -C_2κξ_3`, and `-Δv >= 0`. Hence
`g³ = v⁴g²` is smooth, `R(g³) = v^{-5}(-8Δv + R(g²)v) >= 0` with compact support, the boundary metric is `γ`, `N(v) = ψ_κ + C_2κN(G^*) = ψ` and the mean curvature is `H(g²) + 4ψ = H` **exactly**. Moreover `m(g³) <= m(g²) + Cκ`, and
`|∇v| <= ψ_κ + Cκ` for `ϱ <= κ`, `|∇v| <= Cκ(1+|y|²)^{-1}` elsewhere.

### 2.9 No enclosing minimal surface

**Lemma 2.7.** There is `ε_0 > 0` such that, for `ε < ε_0`, `t` small depending on `ε`, `j` large depending on `(ε,t)` and `κ` small depending on `(ε,t,j)`, `(M_t,g³)` contains no closed immersed minimal surface enclosing `∂M_t`.

*Proof.* On `𝒵'` we have `ḡ_t = δ` and `ξ_1 = 0`, so `g³ = ŵ⁴δ` with `ŵ = w v_j v`. By Lemma 2.6(c), 2.6-2.8, and since `ψ <= (4C_1ε + Cτ_j)/4` over `𝒱_2` (for small `κ` the points of `𝒵'` with `ϱ <= κ` have their footpoints in `𝒱_2`), we can choose `t, j, κ` in this order so that on `𝒵'`

  (2.5)  `|∇log ŵ|_δ <= C_5 ε (1+|y-x_0|²)^{-1}`,  `C_5` independent of `ε, t, j, κ`.

Let `S` be a closed immersed minimal surface enclosing `∂M_t`. The ray `{y_* + s(y_*-x_0): s >= 0}` starts on `∂M_t` (`y_* = f(p_*)`, and over `𝒱_1` the inner face of the collar is `f`), lies in `𝒵'` and goes to infinity. So `S` meets it, and
`r_S = max{|y-x_0| : y ∈ S ∩ 𝒵'} >= R_*` is attained at some `q ∈ 𝒵'`. The sheet of `S` through `q` lies near `q` inside the ball of radius `r_S` about `x_0`, so it is tangent to the sphere and its Euclidean mean
curvature for `n = (q-x_0)/r_S` is `>= 2/r_S`. (A point of `∂M_t ∩ 𝒵'` with `|y-x_0| >= R_*` can only be `y_*`. If `q = y_*`, the same comparison holds, since `S` is a smooth surface up to `q`, tangent to `∂M_t` there.)
From `0 = H_{g³}(S) = ŵ^{-2}(H_δ(S) + 4∂_n log ŵ)`: `2/r_S <= 4C_5ε/(1+r_S²)`, so `1 <= 2C_5εr_S/(1+r_S²) <= C_5ε`. This is false for `ε < ε_0 = 1/C_5`. ∎

### 2.10 End of the proof in case (B)

For `ε < ε_0`, `(M_t,g³)` is a smooth AF manifold diffeomorphic to `R^3 \ B`, `R >= 0` with compact support, with boundary data exactly `(γ,H)`, no closed immersed minimal surface enclosing the boundary, and `m_ADM <= Cε`. With `ε -> 0`: `m_B(γ,H) <= 0`. By Theorem 1, `m_B(γ,H) >= 0`.
So `m_B(γ,H) = 0`, and, again by Theorem 1, no exterior attains it. Example (1) was treated after Lemma 2.1; examples (2)-(4) are special cases of (B). ∎

### 2.11 Case (A): the structure of the complement

In 2.11-2.16 we prove Theorem 2 under hypothesis (A). By (a1) and Lemma 2.1(iv), `area(Z) = 0`. If `R^3 \ K` is connected, then (B) holds with `k = 0`, `Z_0 = Z`, and nothing is left to prove. But the contacts may seal cavities.
(Case (A) with a sealed cavity does occur; see the remark at the end of 2.16.)

*Idea for (A).* All contacts are treated as `Z_0` was treated in 2.2-2.10: the sheets stay in contact, and the two collars separate them by about `2tα`. Then a cavity is connected with the unbounded component only through slits of width `O(t)`. The function `h` of 2.5 is much too small in the cavity to repair the negative curvature `O(1)` of the collar on the walls of the cavity.
So the repair must come from positive curvature `O(t)` inside the cavity. By the linearised constraint equation this curvature needs a source on the boundary of the cavity that is balanced against all affine functions. The source is placed near the contact curves that seal the cavity: there the mean curvature of `σ = 1` is changed by `tμ`, and the change `-2μ/α` of the scalar curvature of the collar is compensated by `-Δα`,
which moves the deficit through the contact curve to the other side, and finally to `S_out`, where `h` can repair it. Lemmas 2.8, 2.9 show that balanced sources exist; this is where (a2) is used.
Order of choices: `𝒱, 𝒱_1, 𝒱_2, 𝒱^+` and the tubes `𝒯_j^±`; the functions `ρ'_j, λ'_j` of Lemma 2.9; `M_0, C_*, U_0, C_0'` (Section 2.13); the sets `S_i'` and the constant `C_1'` (Section 2.15); `Λ_0 = C_0'C_1' + 1` and the weights `λ_j = 20Λ_0λ'_j`. None of these depends on `ℓ`.
Then `ℓ`, small depending on the `λ_j`, and with it `μ, U_ℓ, α, Y, P, P', f_s, ρ_{j,ℓ}, 𝔥_j, C_7`, the sets `S_i, S_i'', 𝒦` and the constants `C_0, C_1, t_0, t_1`; finally `ε`, then `t`, then the mollification index of 2.7, then `κ`, as before.
*Letters.* In 2.11-2.16 the index `j` numbers the cavities (in 2.7-2.9 it is the mollification index), `Γ_j` are contact curves, `𝔥` is a 2-tensor (`h` is the harmonic function of 2.5), and `K` is always the body `F(B̄)`.

*Local structure at a contact.* Let `y = f(p) = f(q)`, `(p,q) ∈ 𝒞`. Write the sheets as graphs `u_1 <= u_2` over a disc in the common tangent plane, as in the proof of Lemma 2.1(iv), and let `ϖ = u_2 - u_1`. Then `ϖ >= 0`, `ϖ(0) = 0`, `∇ϖ(0) = 0`, `Δϖ(0) = H(p)+H(q) > 0`. Choose orthonormal coordinates `x' = (x_1,x_2)` with `∂_2²ϖ(0) > 0`.
In a small rectangle `Q` about `0` we have `∂_2²ϖ > 0`, and `{∂_2ϖ = 0}` is the graph `𝒢` of a smooth function `x_2 = g(x_1)`. So `ϖ` can vanish only on `𝒢`, and `Q \ 𝒢` has two components `Q^-, Q^+`. Hence `y` has a neighbourhood `O_y` such that `O_y \ K` is the union of the two connected sets `V^±(y) = {x' ∈ Q^±, u_1 < z < u_2}` and of the segments
`{x'} × (u_1,u_2)` over the points of `𝒢` with `ϖ > 0`. If there is such a point, `V^-(y)` and `V^+(y)` are connected with each other in `O_y \ K`. For `y ∈ f(S^2 \ Z)` there is a neighbourhood `O_y` such that `O_y \ K` is connected (Lemma 2.1(iii)).
Call `y ∈ f(Z)` *two-sided* if `V^-(y)` and `V^+(y)` lie in different components of `R^3 \ K`.

**Lemma 2.8.** Assume (a1).
(i) `R^3 \ K` has finitely many components `W_0, W_1, …, W_m`; `W_0` is the unbounded one.
(ii) The set of two-sided points is a finite union of disjoint smooth closed curves; near each of them there are no other points of `f(Z)`. For each such curve `Γ` the set `f^{-1}(Γ)` consists of two disjoint closed curves `c^+, c^-`, and `f` maps each of them diffeomorphically onto `Γ`.
(iii) The graph with the vertices `W_0,…,W_m`, in which each of these curves is an edge between the two components at its sides, is a tree. So there are `m` curves, and we can number them such that `Γ_j` is the first edge on the way from `W_j` to `W_0`. Let `W_{π(j)}` be the other component at `Γ_j`, and let `𝒲_j` be the union of all `W_a` whose way to `W_0` passes through `W_j` (including `W_j`).
(iv) If `H >= 0` on the walls of the cavities, then the closure of `𝒲_j` is contained in the convex hull `conv Γ_j`.

*Proof.* (i) Cover the compact set `f(S^2)` by finitely many `O_y`. Every component has a boundary point, and this point lies in `f(S^2)`. So the component meets one of these `O_y`, and it contains one of the at most two components of `O_y \ K`.
(ii) Let `y` be two-sided. Then `ϖ = 0` on all of `𝒢`. So in `O_y` the set `f(Z)` is the smooth curve over `𝒢`, and all its points are two-sided. Now let two-sided points `y_n` converge to `y`. Then `y ∈ f(Z)`, and for large `n` the two sides of `f(Z)` at `y_n` are contained in `V^-(y)` and `V^+(y)`; so `y` is two-sided. Hence the two-sided points form a compact set that is locally a smooth curve.
Let `Γ` be one of the closed curves, `τ` a continuous unit tangent field and `n(y)` the unit normal of `Γ` in the common tangent plane of the sheets that points from the one component to the other; it is continuous. So `ν̂ = τ × n` is a continuous unit normal of the sheets along `Γ`, and `f^{-1}(Γ)` is the disjoint union of the compact sets `c^± = {p : f(p) ∈ Γ, ν(p) = ±ν̂(f(p))}`. By Lemma 2.1(ii) each is mapped bijectively onto `Γ`.
(iii) *Every edge is a bridge.* Let `Γ, c^±` be as in (ii), and let `E^± ⊂ S^2` be the closed disc that is bounded by `c^±` and does not contain `c^∓`. Then `E^+ ∩ E^- = ∅`. For a small `s > 0` let `E_s^± = {(1-s)p : p ∈ E^±} ∪ {rp : p ∈ c^±, 1-s <= r <= 1}`: two disjoint topological closed discs in `B̄` with `E_s^± ∩ S^2 = c^±`.
As `F` is injective on `B` and `F(B) ∩ f(S^2) = ∅`, the set `Ŝ = F(E_s^+) ∪ F(E_s^-)` is a topologically embedded sphere in `K`, and `Ŝ ∩ f(S^2) = Γ`. By the Jordan-Brouwer theorem `R^3 \ Ŝ` has two components, and `Ŝ` is the boundary of each. Let `y ∈ Γ`. Near `y` let `n̂` and `ẑ` be the coordinates with respect to `n` and `ν̂` along `Γ`. The sheets are tangent to `{ẑ = 0}` along `Γ`, so
`V^±(y) ⊂ {±n̂ > 0, |ẑ| <= C n̂²}` (exchange the names `V^±` if necessary). Near `y` the sphere `Ŝ` consists of the curves `r -> F(rp)`, `p ∈ c^±`, which are transversal to the sheets; so `|n̂| <= C|ẑ|` on `Ŝ`, and `Ŝ` is there a Lipschitz graph over the `ẑ`-axis times `Γ`. So `V^-(y)` and `V^+(y)` do not meet `Ŝ` and lie on different sides of it. Hence the two components at `Γ` lie in different components of `R^3 \ Ŝ`.
If `Γ' ≠ Γ` is another of the curves, `Γ' ∩ Ŝ = ∅`; for `y' ∈ Γ'` the set `V^-(y') ∪ {y'} ∪ V^+(y')` is connected and does not meet `Ŝ`. So the two components at `Γ'` lie in the same component of `R^3 \ Ŝ`. Therefore the end points of the edge `Γ` are not connected in the graph without this edge. So the graph has no cycles.
*The graph is connected.* For `p ∈ S^2` outside the finitely many curves `c^±` let `c̄(p)` be the component of `R^3 \ K` near `f(p)`: `c(p)` if `p ∉ Z`, and the component that contains `V^±(f(p))` if `p ∈ Z`. `c̄` is locally constant, and at the two sides of a curve `c^±` its values are the two end points of an edge. As `S^2` is connected, the values of `c̄` are the vertices of a connected subgraph.
Every component `W'` is a value: if `y ∈ ∂W'`, then `W'` contains `O_y \ K` or one of the sets `V^±(y)`, and the points of the sheets over `Q^±` are images of points `p' ∉ Z` with `c(p') = W'`.
(iv) Let `cl 𝒲_j` be the closure of `𝒲_j`. If `f(p) ∈ cl 𝒲_j`, then `H(p) >= 0`: this is the assumption if `p ∉ Z`, since then `c(p)` is a cavity in `𝒲_j`; and if `p ∈ Z`, then a cavity contains one of the sets `V^±(f(p))`, so `p` is a limit of points `p' ∉ Z` of the walls of this cavity (the points of its sheet over `Q^±`).
Let `e` be a unit vector, `l_e(y) = <y,e>`, and let `m_e` be the maximum of `l_e` over `cl 𝒲_j`. We show that `m_e` is attained on `Γ_j`; this implies (iv). Suppose that `m_e` is attained at a point `y ∉ Γ_j`. A nonconstant linear function has no maximum on the open set `𝒲_j`, so `y` is a boundary point of some `W_a ⊂ 𝒲_j`, and `y ∈ f(S^2)`.
If `y ∈ f(Z)`, both sets `V^±(y)` are contained in `𝒲_j`: this is clear if they belong to the same component; if `y ∈ Γ_b`, `b ≠ j`, it holds because the edge `Γ_b` is not the edge `Γ_j`, by which `𝒲_j` is connected with the rest of the tree. The closure of `V^-(y) ∪ V^+(y)` contains both sheets near `y`. If `y ∉ f(Z)`, then `𝒲_j` contains `O_y \ K`, the outer side of the surface near `y`.
So in both cases every `p ∈ f^{-1}(y)` has a connected neighbourhood `N_p ⊂ S^2` with `f(N_p) ⊂ cl 𝒲_j`, on which `l_e∘f <= m_e`, with equality at `p`. Therefore `ν(p) = ±e`. If `y = f(p) = f(q)`, `(p,q) ∈ 𝒞`, then `ν(p) = -ν(q)`, and the sign is `-` at one of the two points. If `y = f(p)`, `p ∉ Z`, then `ν(p) = -e`, since `𝒲_j` lies on the side of `ν(p)`.
Hence the set `𝒫` of all `p ∈ S^2 \ f^{-1}(Γ_j)` with `f(p) ∈ cl 𝒲_j`, `l_e(f(p)) = m_e` and `ν(p) = -e` is not empty. It is closed in `S^2 \ f^{-1}(Γ_j)`. It is also open: let `p ∈ 𝒫`, and let `N_p` be so small that it does not meet `f^{-1}(Γ_j)` and that `<ν,e> < 0` on `N_p`. From `Δf = -Hν` we get `Δ(l_e∘f) = -H<ν,e> >= 0` on `N_p`. By the strong maximum principle `l_e∘f = m_e` on `N_p`. So `ν = ±e` on `N_p`, hence `ν = -e`, and `N_p ⊂ 𝒫`.
Therefore `𝒫` contains a component of `S^2 \ f^{-1}(Γ_j)`. The closure of this component meets `f^{-1}(Γ_j) = c_j^+ ∪ c_j^-`, where `c_j^±` are the two curves of (ii) for `Γ = Γ_j`. By continuity `l_e = m_e` at a point of `Γ_j`. ∎

**Lemma 2.9 (weights).** Assume (A). There are functions `0 <= ρ_j ∈ C_c^∞(W_j)`, `ρ_j ≢ 0`, and functions `λ_j ∈ C^∞(Γ_j)` (of any sign), `1 <= j <= m`, such that for all `j` and all affine functions `u` on `R^3`

  (2.6)  `∫_{Γ_j} λ_j u ds - Σ_{a: π(a)=j} ∫_{Γ_a} λ_a u ds = ∫_{W_j} ρ_j u dx`.

*Proof.* Let `Aff` be the space of affine functions on `R^3` (dimension 4) and `Aff^*` its dual. The right sides of (2.6), `1 <= j <= m`, for all `ρ_j` as in the lemma form a convex set `𝒬_+ ⊂ (Aff^*)^m`; the left sides for all `λ_j ∈ C^∞(Γ_j)` form a linear subspace `ℒ ⊂ (Aff^*)^m`. We have to show that `𝒬_+ ∩ ℒ ≠ ∅`.
Suppose that `𝒬_+ ∩ ℒ = ∅`. Two disjoint nonempty convex sets in a finite-dimensional space can be separated by a hyperplane, and a linear function that is bounded from above on `ℒ` vanishes on `ℒ`. So there is `(u_1,…,u_m) ∈ Aff^m`, not zero, such that the sum over `j` of (2.6) with `u = u_j` has a left side `= 0` for all `λ_j`, and a right side `Σ_j∫ρ_ju_j dx >= 0` for all `ρ_j`.
Replace all `ρ_a`, `a ≠ j`, by `sρ_a` and let `s -> 0`: `∫ρ_ju_j dx >= 0` for all `ρ_j`; so `u_j >= 0` on `W_j`. With `u_0 := 0` the sum of the left sides is `Σ_a∫_{Γ_a}λ_a(u_a - u_{π(a)})ds`. It vanishes for all `λ_a`; so `u_a = u_{π(a)}` on `Γ_a`.
Let `U = u_j` on `W_j`, `0 <= j <= m`. Then `U >= 0`, `U = 0` on `W_0`, and `U` extends continuously to `f(Z)`: at the points of `Γ_a` because of `u_a = u_{π(a)}`, and at the other points `y ∈ f(Z)` because there `V^±(y)` belong to the same component. By (a2) `U = 0`. So all `u_j` vanish on open sets, and `(u_1,…,u_m) = 0`, a contradiction. ∎

**Remark (on condition (a2)).** Assume (a1). *(a2) holds if for every `j` either `Γ_j` is not contained in a plane, or `W_j` has points on both sides of the plane of `Γ_j`.* Indeed, let `U` be a function as in (a2), `U = u_j` on `W_j`, `u_0 = 0`. If `u_{π(j)} = 0`, then `u_j` vanishes on `Γ_j`; so `u_j = 0`, or `Γ_j` lies in a plane and `u_j` changes its sign there, and then `u_j >= 0` on `W_j` is impossible. So `U = 0` by induction along the tree from the root.
In particular (a2) holds if `H >= 0` on the walls of the cavities: then the nonempty open set `W_j` is contained in `conv Γ_j` by Lemma 2.8(iv), so `Γ_j` does not lie in a plane. Hence (A) holds if `H > 0` everywhere.
Conversely, (a2) is necessary for Lemma 2.9: if `U ≠ 0`, the sum over `j` of (2.6) with `u = u_j` would be `0` on the left and positive on the right, because an affine function `u_j ≠ 0` with `u_j >= 0` on the open set `W_j` is positive there. Negative values of the `λ_j` can be necessary, too: if `m = 2`, `Γ_1 ⊂ {z = 0}`, `W_1 ⊂ {z > 0}`, and `Γ_2` is not planar and seals a cavity `W_2` with `π(2) = 1` that has points with `z < 0`, then (2.6) for `j = 1`, `u = z` gives `-∫_{Γ_2}λ_2z ds > 0`, although `z >= 0` on `Γ_2`.

### 2.12 Case (A): curvature in the cavities

For a symmetric 2-tensor `k` on an open subset of `R^3` let `𝔥 = k - ½(tr k)δ`. The linearisation of the scalar curvature at `δ` is `∂_i∂_j𝔥_ij - Δ tr 𝔥 = ∂_i∂_jk_ij`. So

  (2.7)  `R(δ+t𝔥) = t ∂_i∂_jk_ij + O(t²)`.

Let `Σ_j = {p ∈ S^2 \ Z : c(p) = W_j}` (`1 <= j <= m`): open subsets of `S^2` (the walls of the cavities), `f` is injective on `Σ_j`, and `S^2` is the disjoint union of `Z, S_out, Σ_1, …, Σ_m`. We regard `Σ_j` as a part of the boundary of `W_j`.

**Lemma 2.10.** Let `μ ∈ C_c^∞(Σ_j)`, `ρ ∈ C_c^∞(W_j)` with `∫_{Σ_j} μ u dA = ∫_{W_j} ρ u dx` for all affine `u`. Then there is a symmetric 2-tensor `𝔥_j` on `W_j ∪ Σ_j`, smooth up to `Σ_j`, with compact support in `W_j ∪ Σ_j` (so `𝔥_j = 0` near `f(Z)`), such that for small `t > 0` the metric `δ + t𝔥_j` has the following properties:
the induced metric of `Σ_j` is `γ`, its second fundamental form is `A + ½tμγ`, so its mean curvature is `H + tμ` (with respect to the normal into `W_j`); and `|R(δ+t𝔥_j) - 2tρ| <= C_7t²`, `R(δ+t𝔥_j) = 0` off the support of `𝔥_j`.

*Proof.* Near the support of `μ` use the coordinates `(x,s) -> f(x) + sν(x)`, `0 <= s <= s_0`; in them `δ = ds² + γ_s`, `dx = J ds dA`, `J(x,0) = 1`. Let `θ ∈ C^∞([0,∞))`, `θ(s) = -2s` for `s <= s_0/3`, `θ = 0` for `s >= 2s_0/3`, and `k^1 = μ(x)θ(s)J^{-1} ds⊗ds`. For a test function `φ` on `R^3` integration by parts along the straight normals gives

  `∫_{W_j} k^1_ij ∂_i∂_jφ dx = ∫_{Σ_j} μ ∫_0^{s_0} θ(s) (d²/ds²)φ(f+sν) ds dA = ∫_{Σ_j} μ ( -2φ(f) + ∫_0^{s_0} θ''(s)φ(f+sν) ds ) dA`.

So `∂_i∂_jk^1_ij = μθ''J^{-1} =: ρ^1` in `W_j`. This function belongs to `C_c^∞(W_j)`, because `θ'' = 0` near `s = 0`; and `∫ρ^1u dx = 2∫μu dA = ∫2ρu dx` for affine `u`. Now use twice that a function in `C_c^∞(W_j)` with integral 0 is the divergence of a vector field in `C_c^∞(W_j)` (`W_j` is connected; this is the statement that integration is an isomorphism `H³_c(W_j) ≅ R`):
first `2ρ - ρ^1 = ∂_iv_i`; as `∫v_i = -∫x_i(2ρ-ρ^1) = 0`, then `v_i = ∂_jz_ij`. Let `k^2 = ½(z+z^T)`, `k = k^1+k^2`, `𝔥_j = k - ½(tr k)δ`. Then `∂_i∂_jk_ij = 2ρ`, and (2.7) gives the statement on the curvature. For `s <= s_0/3` near `supp μ`,
`k = -2sμJ^{-1}ds⊗ds + k^2` with `k^2 = 0` near `Σ_j`, so near `Σ_j`: `δ + t𝔥_j = (1 - tsμ/J)ds² + (1 + tsμ/J)γ_s`. At `s = 0` the induced metric is `γ`, the lapse is `1`, and the second fundamental form is `½∂_s((1+tsμ/J)γ_s) = A + ½tμγ`. ∎

(The scalar curvature of the last metric, `O(t²)`, and the general formula `R/t -> μθ''/J` were checked numerically with a script that computes the curvature directly from the metric coefficients: `code/collar_kappa_test.py`, part (B); there `μ` is called `kappa`.)

### 2.13 Case (A): the parameters

Fix `𝒱_2 ⋐ 𝒱_1 ⋐ 𝒱 ⋐ 𝒱^+ ⊂ S_out` as in 2.1. Let `c_j^±` be the two curves of `f^{-1}(Γ_j)`. In disjoint tubular neighbourhoods `𝒯_j^±` of them let `n` be the signed distance on `S^2`, `n < 0` on the side of `Σ_j` and `n > 0` on the side of `Σ_{π(j)}` (`Σ_0 := S_out`). We take the `𝒯_j^±` so small that they contain no other points of `Z` and do not meet `𝒱^+`.
For functions `λ_j ∈ C^∞(Γ_j)`, extended to `𝒯_j^±` constantly along the normals of `c_j^±`, and for small `ℓ > 0` let

  `μ̂ = ½λ_j( ϕ_ℓ(n+2ℓ) - ϕ_ℓ(n-2ℓ) )` on `𝒯_j^±`,  `μ̂ = 0` elsewhere,  where `0 <= ϕ ∈ C_c^∞((-1,1))`, `∫ϕ = 1`, `ϕ_ℓ(n) = ℓ^{-1}ϕ(n/ℓ)`;

let `μ = μ̂` on `Σ_1 ∪ … ∪ Σ_m` and `μ = 0` on `S_out ∪ Z`. So `μ ∈ C^∞(S^2)` has compact support in `Σ_1 ∪ … ∪ Σ_m`. As `ℓ -> 0`,

  (2.8)  `∫_{Σ_j} μu dA -> ∫_{Γ_j}λ_ju ds - Σ_{a:π(a)=j}∫_{Γ_a}λ_au ds`  for affine `u`.

`T, R_0` are defined as in 2.2.

**Lemma 2.11.** There are constants `M_0, C_* >= 1` and an open neighbourhood `U_0` of `Z`, all independent of the `λ_j` and of `ℓ`, such that for all `λ_j` and all sufficiently small `ℓ` (depending on the `λ_j`) there are `α ∈ C^∞(S^2)`, a smooth map `Y: S^2 -> R^3` and a smooth vector field `P` with
1. `1/2 <= α <= 2`, `α = 1` near `𝒱^+`, `|P| + |∇P| <= C_*`;
2. `Y = ν` near `𝒱`, `Y = 0` outside a compact subset of `int 𝒱^+`, `P = 0` on `𝒱`, and `div P = div_f Y - αH` on `S^2`;
3. `-Δα - μ >= 0` on `S^2 \ S_out`;
4. `R_0 - (2/α)μ >= 1/2` on `U_ℓ × [0,1]`, where `U_ℓ = U_0 \ ∪_{π(j)=0}{ℓ <= n <= 3ℓ in 𝒯_j^±}`; this is an open neighbourhood of `Z`, and `U_ℓ \ S_out = U_0 \ S_out`. Moreover `U_0 ∩ 𝒱^+ = ∅`.

*Proof.* Let `η_2` be a cutoff, `1` near `𝒱^+`, with compact support in `S_out \ ∪𝒯_j^±`, and `θ_1 >= 0` a bump in `int 𝒱^+`, `∫θ_1 = 1`. As in Lemma 2.2 (with `Z_0 = Z`) let `-Δa = 2M_0(η - (∫η)θ_1)`, `∫a = 0`, where `η = 1` in a neighbourhood `U_0` of `Z` and the support of `η` has so small area (depending on `M_0`) that `‖a‖_{C^{1,1/2}} <= 1/4`.
Let `-Δa_ℓ = μ̂ - (∫μ̂)θ_1`, `∫a_ℓ = 0`. We have `μ̂ = ½λ_j∂_nΞ`, `Ξ(n) = ∫_{-∞}^n(ϕ_ℓ(n'+2ℓ) - ϕ_ℓ(n'-2ℓ))dn' ∈ [0,1]`, and `Ξ` has support in `{|n| <= 3ℓ}`. So `|∫μ̂φ| <= C sup|λ_j| ‖Ξ‖_{L^4}‖φ‖_{W^{1,4/3}} <= C sup|λ_j| ℓ^{1/4}‖φ‖_{W^{1,4/3}}` for test functions `φ`, and by `L^p` theory
`‖a_ℓ‖_{C^0} <= C‖a_ℓ‖_{W^{1,4}} <= C sup|λ_j| ℓ^{1/4}`. For small `ℓ` this is `<= 1/4`. Put `α = 1 + (1-η_2)(a+a_ℓ)`.
Then `‖α-1‖_{W^{1,4}}` is bounded by a constant independent of `M_0, λ_j, ℓ`. Construct `Y = (η_1+cβ_0)ν` and `P` as in Lemma 2.2 (with `𝒩 = ∅`, so that `𝒱` is the only disc). The proof there gives 2 and `|P|+|∇P| <= C_*` with `C_*` independent of `M_0, λ_j, ℓ`.
Off the support of `η_2`, in particular on `S^2 \ S_out`, we have `-Δα = 2M_0η + μ̂`. As `μ̂ = μ` on `S^2 \ S_out`, 3 holds. On `U_ℓ` also `μ̂ = μ`, because on `S_out` the support of `μ̂` lies in the strips `ℓ <= n <= 3ℓ` of the `𝒯_j^±` with `π(j) = 0`. (Take `U_0` disjoint from `supp η_2`; so `U_0 ∩ 𝒱^+ = ∅`.) So `-Δα - μ = 2M_0` on `U_ℓ`, and by (2.4)
`R_0 - (2/α)μ >= (2/α)·2M_0 - C >= 2M_0 - C`, `C` independent of `M_0, λ_j, ℓ`. Fix `M_0` such that this is `>= 1/2`. ∎

By 3 and (2.4) there is a constant `C_0' > 0`, independent of the `λ_j` and of `ℓ`, such that

  (2.9)  `R_0 - (2/α)μ >= -½C_0'`  on `(S^2 \ S_out) × [0,1]`.

### 2.14 Case (A): collar and gluing

Let `β_0` be the bump used in the definition of `Y` (support in `int 𝒱^+ \ 𝒱`). As in Lemma 2.2 there are a constant `c'` and a smooth vector field `P'` with `div P' = -αμ + c'β_0` and `P' = 0` on `𝒱`. Let `P_σ = P + tσP'`, and let `f_s` be as in 2.3: `f_s = f + sν` on `𝒱`, `f_s = f` outside `𝒱^+`. Consider the collar metric (2.1) with `P_σ` in place of `P`; the formulas for `A_σ, H_σ` and (2.2) hold with `P_σ`, because only the unit normal `(∂_σ - tP_σ)/(tα)` enters.

**Lemma 2.12.** There are `C_0, t_0 > 0`, which depend on the `λ_j` and on `ℓ`, and metrics `γ_σ`, smooth in `(x,σ,t)`, such that for `0 < t <= t_0` (and with the constant `C_0'` of (2.9), which does not depend on them):
1. at `σ = 0`: induced metric exactly `γ`, mean curvature exactly `H`;  2. at `σ = 1`: induced metric `γ^t`, second fundamental form `A^t + ½tμγ`;
3. over `𝒱_1`, `(x,σ) -> f(x) + σtν(x)` is a local isometry of `g^c` into flat space;
4. `|R(g^c)| <= C_0` everywhere, `R(g^c) >= 0` over `U_ℓ ∪ 𝒱_1`, and `R(g^c) >= -C_0'` over `S^2 \ S_out`.

*Proof.* Define `γ_σ` by (2.3) with `Â_σ = (1/(2tα))(∂_σγ̂_σ - tL_{P_σ}γ̂_σ)` and with `A^t + ½tμγ` in place of `A^t`. The proof of Lemma 2.3 gives 1, 2, 3 and the bound in 4 (note that `μ = 0` where `f_t ≠ f`, and `P' = 0`, `μ = 0` over `𝒱_1`).
Outside `𝒱^+` we have `f_s = f`, `Y = 0`, `div P_σ = -α(H + tσμ)`; so `Â_σ = -(1/(2α))L_{P_σ}γ`, `tr Â_σ = H + tσμ`, hence `b_0' = b_1' = 0` and `γ_σ = γ + t(σ²-σ)T_t`, where `T_t = 2αA + L_{P+tP'}γ + tαμγ` is trace-free, `T_t -> T`. So with `p = σ²-σ`
`H_σ = H + tσμ - (t/(2α))pp'|T|² + O(t²)`: compared with the proof of Lemma 2.3 there is the additional term `tσμ`. Therefore `R(g^c) -> R_0 - (2/α)μ` as `t -> 0`, uniformly on `(S^2 \ 𝒱^+)×[0,1]`. Now Lemma 2.11(4) and (2.9) give the rest of 4 for small `t`. ∎

(Checked numerically by `code/collar_kappa_test.py`, part (A), which computes the curvature directly from the coefficients of the 3-metric and does not use (2.2): end conditions up to rounding errors, limit `R_0 - 2μ/α` with an error `O(t)`.)

Let `F_t, D_t, Ŵ_t` be as in 2.4, with the present `f_t`. Lemma 2.4 and its proof hold with `Z_0 = Z`, `Z_+ = ∅`. For small `t` the cavities `W_1,…,W_m` are components of `R^3 \ F_t(B̄)`: `f_t = f` outside `𝒱^+`, and `f(𝒱^+)` has a positive distance from the closures of the cavities, so `∂W_j ⊂ f_t(S^2)`, and the points of `W_j` do not lie on `f_s(S^2)`, `0 <= s <= t`; hence their degree with respect to `F_s`, which is `0` for `s = 0`, does not change. As `F_t` is an immersion of a connected set, all its local degrees have the same sign; so degree `0` means that the points of `W_j` do not lie in `F_t(B̄)`. Let `ĝ_t = δ + t𝔥_j` on `W_j ∪ Σ_j`, where `𝔥_j` is the tensor of Lemma 2.10 for the function `μ|_{Σ_j}` and a function `ρ = ρ_{j,ℓ}` that is fixed below, and `ĝ_t = δ` on the rest of `Ŵ_t`. So `ĝ_t` is smooth on `Ŵ_t`.
The induced metric and the second fundamental form of `f_t(S^2)` in `ĝ_t` are those of the collar at `σ = 1`. Hence Lemma 2.5 holds for the metric `ḡ_t` on `M_t` given by `g^c` on the collar and `ĝ_t` on `Ŵ_t`, with the same proof: extend `ĝ_t` to a smooth metric on a neighbourhood of `Ŵ_t` that is equal to `δ` except near `f(supp μ)` and in the cavities, and define `E` with the normal exponential map of this metric. (Near `f(Z)`, where two sheets meet, nothing changes.)

### 2.15 Case (A): the slack functions

Let `ρ'_j ∈ C_c^∞(W_j)` and `λ'_j ∈ C^∞(Γ_j)` be functions as in Lemma 2.9 (so (2.6) holds with `ρ'_j, λ'_j` in place of `ρ_j, λ_j`), fixed once and for all, and `ρ' = Σ_jρ'_j`. On `M_t` let `h` be as in 2.5, and let `φ', G_0, G_1, Q` be the solutions, zero on `∂M_t` and at infinity, of

  `-Δφ' = ρ'`,  `-ΔG_0 = χ^0`,  `-ΔG_1 = χ^1`,  `-ΔQ = χ^2`  (`Δ = Δ_{ḡ_t}`)

with the following smooth functions `χ^i: M_t -> [0,1]` with compact support:
- `χ^0 = 1` on the collar over `S_out \ (U_ℓ ∪ 𝒱_1)`, with support in `X_t((S_3 \ 𝒱_2)×[0,3t])`, where `S_1 ⊃ S_2 ⊃ S_3` are the compact subsets of `S_out` defined in 2.5 for `U := U_ℓ ∪ Σ_1 ∪ … ∪ Σ_m`, an open neighbourhood of `S^2 \ S_out` that does not meet `𝒱^+` (so `𝒱_2 ⊂ S_2`);
- `χ^1 = 1` on the collar over `(S^2 \ S_out) \ U_0`, with support in `X_t(S_3'×[0,3t])`, where `S_1' ⊃ S_2' ⊃ S_3'` are compact subsets of `Σ_1 ∪ … ∪ Σ_m`, each contained in the interior of the preceding one, and `(S^2 \ S_out) \ U_0 ⊂ int S_3'`. The sets `S_i'` do not depend on `λ_j, ℓ`;
- `χ^2 = 1` on `∪_j supp 𝔥_j`, with support in `X_t(S_2''×[0,ρ_1]) ∪ 𝒦`, where `S_2'' ⊂ int S_1''`, `S_1'' ⊂ Σ_1 ∪ … ∪ Σ_m` and `𝒦 ⊂ W_1 ∪ … ∪ W_m` are compact sets, independent of `t`.

*Charts.* As in 2.5 there is a chart `X_t` over each compact subset of `S_out ∪ Σ_1 ∪ … ∪ Σ_m`, with constants `ρ_1, Λ_1` that may depend on this subset and on `λ_j, ℓ`: `φ_s` is now the flow of the field `-P_{s/t}`, and outside the collar the straight normals are replaced by the geodesics of `ĝ_t` normal to `f_t(S^2)`.
For fixed `λ_j, ℓ` and `t -> 0` the coefficients of `ḡ_t` in the chart over a compact subset of `Σ_1 ∪ … ∪ Σ_m` converge uniformly to those of `dϱ² + γ_ϱ`, the flat metric in normal coordinates of `f`, because `γ_σ = γ + O(t)`, `φ_s = id + O(t)`, `I = O(t)`, `ĝ_t = δ + O(t)`. Their first derivatives are bounded by `Λ_1`, but do not converge.

**Lemma 2.13.** There is a constant `C_1' >= 1` that does not depend on `λ_j, ℓ` and on the functions `ρ_{j,ℓ}`, `𝔥_j` of 2.14, and for given `λ_j, ℓ, ρ_{j,ℓ}, 𝔥_j` there are `t_1 > 0` and `C_1`, such that for `0 < t <= t_1`:
(a) the statements of Lemma 2.6 hold for `h` and `G = G_0`;  (b) `G_1 <= C_1'tφ'` on `M_t`;  (c) `Q <= C_1φ'` and `φ' <= C_1` on `M_t`;
(d) for `u = φ', G_1/t, Q`: `|∇u| <= C_1(1+|y-x_0|²)^{-1}` on `𝒵'`, `N(u) <= C_1` over `𝒱_2`, and `u = a_u/|y| + O(|y|^{-2})` near infinity with `0 <= a_u <= C_1`.

*Proof.* In this proof `C, c` may depend on `λ_j, ℓ, ρ_{j,ℓ}, 𝔥_j`, but not on `t`; "small `t`" means `t <= t_1(λ_j,ℓ)`. (a) The proof of Lemma 2.6 applies, because `ĝ_t = δ` in the unbounded component of `W_t = R^3 \ F_t(B̄)`, and because `ĝ_t -> δ` uniformly, so that the uniform Sobolev inequality is available.
By this inequality and Moser iteration (as in the proof of Lemma 2.6(b)) `φ'` and `Q` are bounded by `C`.

*Lower bounds of `φ'`.* Let `(S_1^*,S_2^*)` be one of the pairs `(S_1',S_2')`, `(S_1'',S_2'')`. For each `j` let `W_j^* ⊂ W_j` be a connected open set with Lipschitz boundary that contains `supp ρ'_j` (for the second pair also `𝒦 ∩ W_j`), whose closure is contained in `W_j ∪ f(Σ_j ∩ int S_1^*)`, and such that `f(Σ_j ∩ S_2^*)` lies in the relative interior of `∂W_j^* ∩ f(Σ_j)`.
Such a set exists, because `W_j ∪ Σ_j` is a connected manifold with boundary `Σ_j`. Let `φ_0^*` be the solution of `-Δφ_0^* = ρ'_j` in `W_j^*` with the flat metric, `φ_0^* = 0` on `∂W_j^*`. By the Hopf lemma there are `c^*, ρ^* > 0`, the same for all `j`, with `φ_0^*(f(x)+ϱν(x)) >= 2c^*ϱ` for `x ∈ S_2^* ∩ Σ_j`, `0 <= ϱ <= ρ^*`.
For the first pair `c^*, ρ^*` do not depend on `λ_j, ℓ`; we write `c_1'` for this `c^*`, and we decrease the `ρ_1` of the chart over `S_1'` such that `ρ_1 <= ρ^*`. For the second pair the constants may depend on `λ_j, ℓ`; `ρ_1` and `𝒦` are given, and we choose `W_j^*` so large that it also contains the points `f(x)+ϱν(x)`, `x ∈ S_2'' ∩ Σ_j`, `0 < ϱ <= ρ_1`. As `φ_0^* > 0` in `W_j^*`, the inequality then holds with `ρ^* = ρ_1` and a smaller `c^* > 0`.
Fix `λ_j, ℓ`. In the chart over `S_1^*` the coefficients are uniformly Lipschitz, and `ρ' = 0` near `ϱ = 0`. So `φ'` is bounded in `C^{1,1/2}` up to `ϱ = 0`, locally over `int S_1^*`, and in `C²` on compact subsets of `W_j`. Hence every sequence `t -> 0` has a subsequence for which `φ'` converges, in `C^1` in the chart (locally over `int S_1^*`) and locally uniformly in `W_j`,
to a function `φ_* >= 0` that is continuous on `W_j ∪ f(Σ_j ∩ int S_1^*)`, vanishes on `f(Σ_j ∩ int S_1^*)` and satisfies `-Δφ_* = ρ'_j` in `W_j` with the flat metric. By the maximum principle `φ_* >= φ_0^*` in `W_j^*`. As `φ' = 0` for `ϱ = 0`, the convergence in `C^1` gives for small `t`

  (2.10)  `φ' >= c^*ϱ` on `X_t(S_2^*×[0,ρ_1])`; for the second pair also `φ' >= c > 0` on `𝒦`.

(c) By the boundary barrier in the chart, `Q <= Cϱ` on `X_t(S_2''×[0,ρ_1])`. So `Q <= Cφ'` on the support of `χ^2` by (2.10). On the rest of `M_t`, `Q` is harmonic and `φ'` is superharmonic, and both vanish on `∂M_t` and at infinity. The maximum principle gives `Q <= Cφ'` on `M_t`.
(b) Let `𝒳' = X_t(S_2'×[0,ρ_1])`, and let `Q'` solve `-ΔQ' = 1_{𝒳'}`, `Q' = 0` on `∂M_t` and at infinity. As in (c), `Q' <= Cφ'` on `M_t`.
Let `ξ_0 ∈ C_c^∞(int S_2';[0,1])`, `ξ_0 = 1` on `S_3'`, `ξ = ξ_0²`, so `|∇ξ| <= C√ξ`; `l(0) = 0`, `l'(ϱ) = 4(3t-ϱ)_+`, so `l <= 18t²` and `l <= 12tϱ`; `η_4(ϱ)` a cutoff, `1` for `ϱ <= ρ_1/2` and `0` near `ρ_1`; and `Θ = ξ(x)l(ϱ)η_4(ϱ)`.
For small `t`, `g^{ϱϱ} >= 1/2` in the chart. So a.e. for `ϱ < 3t`: `-ΔΘ >= 4ξg^{ϱϱ} - C( |∇ξ||l'| + ξ|l'| + l ) >= 2ξ - C(√ξ t + t²) >= ξ - C't²`; and for `ϱ > 3t`: `|ΔΘ| <= C't²1_{𝒳'}`. Hence `-Δ(Θ + C't²Q') >= χ^1`, and by the maximum principle and (2.10)

  `G_1 <= Θ + C't²Q' <= (12/c_1')tφ' + C't²·Cφ' <= C_1'tφ'`, `C_1' := 12/c_1' + 1`, for small `t`.

(d) By (b), (c) these functions are bounded by `C`. They are Euclidean harmonic on `𝒵` and vanish on `f(𝒱_2) ∩ ∂𝒵`; so (d) follows as in the proof of Lemma 2.6(c),(d); the bound of `N(u)` over `𝒱_2` follows from the boundary barrier in the chart over `S_2 ⊃ 𝒱_2`. ∎

### 2.16 Case (A): end of the proof

*Choice of the constants.* First `M_0, U_0, C_0'` (Lemma 2.11, (2.9)), the `S_i'`, the `ρ'_j` and `C_1'` (Lemma 2.13) are fixed. Let `Λ_0 = C_0'C_1' + 1` and `λ_j = 20Λ_0λ'_j`. So (2.6) holds for these `λ_j` with `ρ_j = 20Λ_0ρ'_j`.
*Choice of `ℓ`.* The quadratic form `u -> ∫_{W_j}ρ'_ju²dx` is positive definite on the space of affine functions. So there is exactly one affine function `u_{j,ℓ}` with

  `∫_{Σ_j}μu dA = ∫_{W_j}(20Λ_0 + u_{j,ℓ})ρ'_ju dx`  for all affine `u`,

and by (2.6), (2.8) `u_{j,ℓ} -> 0` as `ℓ -> 0`. Fix `ℓ` so small that Lemma 2.11 applies and `|u_{j,ℓ}| <= 10Λ_0` on `supp ρ'_j`, and put `ρ_{j,ℓ} = (20Λ_0+u_{j,ℓ})ρ'_j >= 10Λ_0ρ'_j`. This is the function `ρ` of Lemma 2.10 that was left open in 2.14. Now `𝔥_j, P', C_0, C_1, C_7` are defined.
Finally let `0 < ε <= 1/4` and `0 < t <= min(t_0,t_1,c_4ε)`, where `c_4` is so small that `C_0C_1t <= ε`, `C_1C_7t <= Λ_0/4` and `C_1Λ_0t <= 1/4` for these `t`.

*The conformal metric.* Let `g¹ = w⁴ḡ_t`, `w = 1 - Φ`,

  `Φ = εh + Λ_0tφ' - ¼C_0G_0 - ¼C_0'G_1 - C_7t²Q`.

By Lemma 2.13, `¼C_0G_0 <= ¼εh`, `¼C_0'G_1 <= ¼Λ_0tφ'`, `C_7t²Q <= ¼Λ_0tφ'`. So `½(εh+Λ_0tφ') <= Φ <= εh+Λ_0tφ' <= ½`, and `½ <= w <= 1`.
- *Scalar curvature.* `R(g¹) = w^{-5}(8ΔΦ + R(ḡ_t)w)`, `8ΔΦ = -8Λ_0tρ' + 2C_0χ^0 + 2C_0'χ^1 + 8C_7t²χ^2`. In the collar `ρ' = 0`. Over `U_ℓ ∪ 𝒱_1` we have `R(ḡ_t) >= 0`; over `S_out \ (U_ℓ ∪ 𝒱_1)`: `χ^0 = 1`, `R(ḡ_t) >= -C_0`; over `(S^2 \ S_out) \ U_ℓ = (S^2 \ S_out) \ U_0`: `χ^1 = 1`, `R(ḡ_t) >= -C_0'` (Lemma 2.12). So `R(g¹) >= 0` in the collar.
  In `W_t = R^3 \ F_t(B̄)` outside the cavities `W_1, …, W_m`, `ρ' = 0` and `R(ḡ_t) = 0`. In `W_j`, by Lemma 2.10, `R(ḡ_t) >= 2tρ_{j,ℓ} - C_7t²χ^2`, so `8ΔΦ + R(ḡ_t)w >= -8Λ_0tρ'_j + tρ_{j,ℓ} + 7C_7t²χ^2 >= 0`. Hence `R(g¹) >= 0` a.e. on `M_t`, with compact support.
- *Boundary data.* `w = 1` on `∂M_t`: the induced metric is `γ`. The mean curvature is `H - 4N(Φ) <= H - 2N(εh + Λ_0tφ') < H` by the Hopf lemma, and over `𝒱_2` it is `>= H - 4εN(h) - 4Λ_0tN(φ') >= H - Cε`.
- *Mass.* Near infinity `w = 1 - ε + a/|y| + O(|y|^{-2})` with `|a| <= C(ε+t) <= Cε`. So `m_ADM(g¹) = 2(1-ε)a <= Cε`.
- *Gradient.* By Lemma 2.13(a),(d), `|∇w| <= C(ε+t)(1+|y-x_0|²)^{-1} <= Cε(1+|y-x_0|²)^{-1}` on `𝒵'`.

The constants `C` depend on `λ_j, ℓ`, but not on `ε, t`. In 2.7-2.9 only the following properties of `g¹` were used: `½ <= w <= 1`; `g¹` is `C^{1,1}` near `f_t(S^2 \ int 𝒱_1)` in the coordinates of `𝒪` and smooth elsewhere (this holds with `ĝ_t` in place of `δ`); `R(g¹) >= 0` a.e., with compact support; the boundary metric is `γ`, the mean curvature is `< H`, and `>= H - Cε` over `𝒱_2`; `g¹ = w⁴δ` on `𝒵'` with `|∇w| <= Cε(1+|y-x_0|²)^{-1}`; and `m_ADM(g¹) <= Cε`. All of them hold now. So 2.7, 2.8 and Lemma 2.7 hold with the same proofs,
and we get metrics `g³` on `M_t` as in 2.10 with `m_ADM(g³) <= Cε`. As in 2.10, Theorem 1 completes the proof in case (A). ∎

**Corollary (the target for this class).** For every `F` as in Theorem 2, admissible exteriors exist, `m_B(γ,H) = 0`, and neither a static vacuum exterior nor any other exterior attains it. In particular this holds for **every** `F` with `H > 0` that is injective on the open ball, but not on its boundary.

**Remark (sealed cavities in case (A)).** (1) *A simple example, in which (B) fails.* In cylindrical coordinates let `w(r) = c(r-r_1)²`, `c > 0`, and let `K` consist of the two plates `{w(r) <= ±z <= w(r)+1, r <= r_2}`, `r_2 > r_1`, and of a pillar in `{r <= r_0}`, `r_0 < r_1`, that connects them, with rounded edges and with outer faces that are smoothed near the axis (where `w(r)+1` has a conical point). Then `K = F(B̄)` for an `F` of Case I. The contacts are the points of the circle `Γ = {r = r_1, z = 0}`, and there `H(p)+H(q) = 2w''(r_1) = 4c > 0`: (a1) holds.
The cavity between the pillar and `Γ` has points with `z > 0` and points with `z < 0`. An affine function that vanishes on `Γ` is a multiple of `z`; so (a2) holds, too, although `Γ` lies in a plane and `H < 0` at the rounded inner edges. But (B) fails: `S^2 \ S_out` is the closed wall of the cavity, including the two curves of `f^{-1}(Γ)`. It is connected, so in (B) it is a single `Z_i` with `i >= 1`, and this contradicts (b2) for `i = j`.
If the lower plate is replaced by `{-1 <= z <= 0, r <= r_2}`, then `U = z` on the cavity shows that (a2) fails, and (B) fails for the same reason as before.
(2) *A sealed cavity with `H > 0` on its walls.* Let `S(u,v) = (u-u³/3+uv², -v+v³/3-vu², u²-v²)`, `r² = u²+v² <= 7/3`: a disc of Enneper's minimal surface with the unit normal `N_S = (2u, 2v, r²-1)/(1+r²)`. It is embedded: `x²+y²+(4/3)z² = r²(1+r²/3)²` determines `r`; then `z = r² cos 2φ` determines `cos 2φ` (`φ` = polar angle); and `x = r cos φ (1-(r²/3)(2cos 2φ-1))`, `y = -r sin φ (1+(r²/3)(2cos 2φ+1))` have the signs of `cos φ` and `-sin φ`, because the factors are `>= 1-r²/3 > 0`.
Let `c = (1-r²)/(1+r²)` and `w_S = (c+1/3)²(6-4c+c²)`. Then `w_S >= 0` vanishes exactly on the circle `r = √2`, to second order, and `Δ_Sw_S+|A_S|²w_S > 0` on the whole disc (exact rational arithmetic: `code/sealed_cavity_example.py`). For small `s > 0` (numerically, `s = 0.002` is small enough: last check of the same script) the two surfaces `S ± s w_SN_S` touch along the curve `r = √2` and enclose a sealed cavity;
their mean curvatures for the normals that point into the gap are `s(Δ_Sw_S+|A_S|²w_S)+O(s²) > 0`. Let `K` consist of thin layers above and below these two surfaces and of a pillar that connects the layers in a part of the region `√2 < r < √(7/3)`, with rounded edges. Then `K = F(B̄)` for an `F` of Case I that satisfies (A) and has one sealed cavity.
(This `F` satisfies (B), too: a translation in the direction of the `z` axis separates the two walls, since the third component of `N_S` is `1/3` on the contact curve. And `H < 0` somewhere on the outer faces of the thin layers.
We do not have a proof that there are sealed cavities with `H > 0` on all of `S^2`. A floating-point computation made in the review of this text (`reviews/review9_theorem2_changes.md`, 3.2, with scripts in `reviews/scratch9/`; both are part of this package) indicates that they exist, also with a pillar inside the cavity, so that (B) fails. This is not used.)

## 3. An overlap class with no exterior at all (Theorem 3)

Apart from the decay estimate in 1.1 ("Decay"), Sections 1 and 2 are not used here. Coordinates in `R^3`: `r = (x_1²+x_2²)^{1/2}`, `z = x_3`; `B_ϱ` is the open ball of radius `ϱ` about `0`.

### 3.1 The class

*Neck profile.* Fix a smooth even convex function `ρ_1: R -> [1,∞)` with `ρ_1(t) = 1` for `|t| <= 9`, `ρ_1(t) = |t|/10` for `|t| >= 11` and `ρ_1ρ_1'' < 1 + ρ_1'^2`
(mollify `max(1,|t|/10)` with an even kernel supported in `[-1,1]` whose supremum is `<= 1`; then `ρ_1 <= 1.2` and `ρ_1'' <= 0.1` on `9 <= |t| <= 11`; see code/neck_geometry.py). For `0 < ε < 1/20` put `ρ_ε(z) = ερ_1(z/ε)`. So `ρ_ε(z) = |z|/10` for `|z| >= 11ε`.

*Pinched shell with a finger.* A compact set `D_0 ⊂ R^3` and a closed 3-ball `J` with a map `F_0: B_0 = D_0 ∪ J -> R^3` such that:

- (S1) `D_0` is the closure of its interior, `∂D_0 \ {0}` is a smooth embedded surface, and `D_0 ∩ B̄_1 = {x ∈ B̄_1 : r >= |z|/10}`.
- (S2) For small `ε`, `D_ε := (D_0 \ B_1) ∪ {x ∈ B̄_1 : r >= ρ_ε(z)}` is diffeomorphic to a closed ball. (Its boundary is smooth.)
- (S3) The component `U_-` of `R^3 \ D_0` that contains the points `(0,0,-t)`, `0 < t < 1` ("cavity"), is bounded and contained in `{z < 0, r < |z|/2}`.
- (S4) `J` is glued to `D_0` along a closed disc in `∂U_- \ B̄_1`, so that `B_0 \ {0}` is a smooth 3-manifold with boundary; `F_0` is the identity on `D_0` and an immersion of `B_0 \ {0}` ("finger").
- (S5) `F_0` is not injective on `int B_0 \ {0}` ("overlap").

For small `ε` let `B_ε = D_ε ∪ J ⊂ B_0` and `F_ε = F_0|_{B_ε}`. Attaching a ball along a boundary disc does not change the diffeomorphism type, so `F_ε` is a smooth immersion of a closed ball. By (S5) it is not injective on the open ball when `ε` is small: we are in Case II.

*Example.* `D_0` = closed ball of radius 15 about `(0,0,-10)`, minus the cavity `U_- = {-10 < z < 0, r < |z|/10} ∪ {|x-(0,0,-10)| < 4}`, minus the crater `{z > 0, r < z/10}`; the edges at the entrance of the cavity ball and at the outer rim of the crater are rounded.
(S3) holds since `4/(10²-4²)^{1/2} < 0.44`. `J` = the part right of the left wall of the capsule of radius `1/2` about the segment from `(-4,0,-10)` to `(4.5,0,-10)`, with a rounded root; `F_0|_J` = inclusion. The finger starts at the left wall, crosses the cavity, and its tip overlaps the shell behind the right wall.
`D_ε` is a ball with a blind hole (tunnel and cavity), hence a ball.

### Theorem 3
Let `(D_0, J, F_0)` satisfy (S1)-(S5). There is `ε_0 > 0` such that for `0 < ε < ε_0` the data `(γ_ε, H_ε)` of `F_ε: B_ε -> R^3` have **no exterior** (of any topology, orientable or not, with or without horizons).

So the target holds for these `F_ε` (first alternative). `ε_0` is not explicit, because the last step argues by contradiction with a sequence `ε_j -> 0`.

*Idea.* Seen from `M`, the wall of the tunnel `{r = ε, |z| <= 9ε}` is mean convex with mean curvature `1/ε`. In a manifold with `R >= 0` this forces a small minimal disc that closes the tunnel, whatever `M` is (3.3). Cut along this disc and keep the side of the cavity. Around it the body can be replaced by
flat `R^3` outside the cavity, at the cost of a boundary sphere of size `ε` (3.4). This gives a complete manifold with `R >= 0` and an end of mass `O(ε)`, which contains the shell together with the finger. By the stability of the positive mass theorem (Dong-Song) shell and finger would embed isometrically in `R^3`; but they overlap (3.5).

**Cited results** (all opened).
- [BMN] S. Brendle, F. Marques, A. Neves, arXiv 1004.3088, Theorem 5: *Let `M` be compact with boundary, `g`, `g̃` smooth metrics with `g = g̃` at each point of `∂M` and `H_g > H_g̃` on `∂M` (outward normal; `H > 0` for a ball). For `ε' > 0` and any neighbourhood `U` of `∂M` there is a smooth
  metric `ĝ` with `R_ĝ >= min(R_g,R_g̃) - ε'`, `ĝ = g` outside `U`, `ĝ = g̃` near `∂M`.*
- [DPM] G. De Philippis, F. Maggi, arXiv 1402.0549, Theorem 1.10 and Lemma 6.1, and arXiv 1407.4834, Theorem 1.5. In dimension 3 they give together: *Let `A ⊂ R^3` be open, `H_0 ⊂ R^3` an open half space with outward normal `n_0`, `Φ(x,·)` a regular elliptic integrand on `A ∩ H_0`,
  `σ` a Lipschitz function on `A ∩ ∂H_0` with `-Φ(x,-n_0) < σ(x) < Φ(x,n_0)`. Let `E ⊂ H_0` minimise `∫_{∂^*E∩H_0}Φ(x,ν_E) + ∫_{∂^*E∩∂H_0}σ` in `A`, up to an error `Λ|E Δ E'|` for competitors `E'`, and let `Σ` be the closure of `∂E ∩ H_0`. Then `Σ ∩ ∂H_0 ∩ A` is the relative boundary of the contact set `∂E ∩ ∂H_0`,
  and near each of its points `Σ` is a `C^{1,1/2}` surface with boundary.* The result is local, and in charts that flatten the boundary it covers the area functional of a Riemannian 3-manifold with smooth boundary. (For `Φ = |ν|` and `|σ| < 1` on the whole boundary see also O. Chodosh, N. Edelen, C. Li, arXiv 2401.08028, Theorem 1.1.)
- [DS] C. Dong, A. Song, arXiv 2302.07414, Theorem 1.3: *Let `(M_i,g_i)` be complete connected orientable AF 3-manifolds (finitely many ends, order `> 1/2`, `R ∈ L^1`) with `R >= 0`, and let the mass of one end `ℰ_i` tend to 0. Then there are open sets `Z_i ⊂ M_i` with smooth compact boundary such that `M_i \ Z_i` contains the end `ℰ_i`,
  `area(∂Z_i) -> 0`, and for all `p_i ∈ M_i \ Z_i` the spaces `(M_i \ Z_i, d̂_i, p_i)` converge to `(R^3,0)` in the pointed (measured) Gromov-Hausdorff sense*; `d̂_i` is the length metric of `M_i \ Z_i`.
- The discs of 3.3 are constructed with the method of Y. Wu, arXiv 2405.03993, Lemmas 3.1 and 3.3, who treats compact manifolds whose *whole* boundary is mean convex. We give the full argument, since here only the wall of the tunnel is mean convex.

**Conventions.** `∂_ν` etc. as in Section 0. For a boundary with unit normal `n` the mean curvature is `div n`. Under `g -> u⁴g`: `R -> u^{-5}(-8Δu + Ru)`, `H -> u^{-2}(H + 4∂_n log u)`. A *class constant* depends only on `(D_0,J,F_0)` and `ρ_1`; `C` denotes class constants.


### 3.2 Every exterior extends to a smooth manifold that contains the body

The method of this subsection (conformal factors that make the jump of the mean curvature strict and the scalar curvature positive near `∂M`, then [BMN]) is that of J. Jauregui, arXiv 1806.08348, Theorem 3, who assumes `H > 0`. We write it out, because here `H` has no sign and the conformal factor on the body has to extend to all of `R^3`.

Let `ψ_0(x) = (1+|x|²)^{-1/2}` on `R^3`; `Δψ_0 = -3(1+|x|²)^{-5/2} < 0`. For `ς > 0` put `u = u_ς = 1 + ςψ_0`.

**Lemma 3.1.** Let `F: B̄ -> R^3` be any smooth immersion whose data have an exterior. For all sufficiently small `ς > 0` there is a connected, orientable, complete smooth Riemannian 3-manifold `(N,g)` without boundary, with one or two ends, AF of order `> 1/2`, `R_g ∈ L^1`,
`R_g >= 0`, which contains an isometric copy of `(B̄, (u_ς∘F)⁴F^*δ)`.

*Proof.* Let `(M,g_M)` be an exterior. If `M` is not orientable, replace it by its orientation double cover. This is connected, and `S^2` and `R^3 \ ball` are simply connected, so it has two boundary spheres, each with the data `(γ,H)`, and two ends. So `M` is orientable.

*A function on `M`.* There are `Λ > 0` and `v_1 ∈ C^∞(M)` with `v_1 = ψ_0∘f` on `∂M`, `Δv_1 <= 0` on `M`, `Δv_1 < 0` near `∂M`, `∂_N v_1 < ∂_ν ψ_0` on `∂M`, and `v_1 + Λ = O_2(|x|^{-a})` in every end for some `a > 1/2`.
Indeed, let `χ_1` be harmonic with `χ_1 = 1` on `∂M`, `χ_1 -> 0` in the ends, and let `ζ` solve `Δζ = -f_1`, `ζ = ψ_0∘f` on `∂M`, `ζ -> 0` in the ends, where `0 <= f_1 ∈ C_c^∞(M)` is positive near `∂M`. Both exist, are smooth up to `∂M` and are `O_2(|x|^{-a})` (1.1, "Decay").
By the Hopf lemma `∂_Nχ_1 <= -c < 0` on `∂M`. So `v_1 = ζ + Λ(χ_1 - 1)` has the properties if `Λ` is large.

Let `ς(1+2Λ+2 sup|v_1|) < 1` and `v = 1 + ςv_1 > 0`. The metric `g_1 = v⁴g_M` has `R >= 0`, `R > 0` near `∂M`, `R ∈ L^1`, and after the coordinate change `x -> (1-ςΛ)²x` it is AF of order `> 1/2`. On `∂M` we have `v = u∘f`. By the choice of `v_1`, the mean curvature with respect to `N` satisfies

  `H_N(g_1) = v^{-2}(H + 4∂_N log v) < u^{-2}(H + 4∂_ν log u)`,

and the right side is the mean curvature of `∂B̄` in `(u∘F)⁴F^*δ`.

*Gluing.* Extend `F` to an immersion `F'` of a slightly larger ball and let `g_2 = (u∘F')⁴F'^*δ`; `R_{g_2} > 0`. In normal coordinates `(t,p) ∈ [0,κ)×S^2`, `t` = distance to `∂M` in `M`, respectively to `∂B̄` outside `B̄`, we have `g_i = dt² + γ_i(t)` with `γ_1(0) = γ_2(0)`. So `g_1` and `g_2` are two metrics on the
collar `[0,κ)×S^2` which agree at `t = 0`; both have `R > 0` if `κ` is small; for the outward normal `-∂_t` of the collar, `H(g_1) = -H_N(g_1) > H(g_2)` at `t = 0`. By [BMN] there is a metric `ĝ` on the collar with `R_ĝ > 0`, `ĝ = g_2` near `t = 0`, `ĝ = g_1` for `t >= κ/2`.
([BMN] is stated for compact manifolds. Apply it on `[0,κ']×S^2`, `κ/2 < κ' < κ`, to `g_1` and a metric `g̃` which is `g_2` near `t = 0` and `(1+c(κ'-t))g_1`, `c > 0` small, near `t = κ'`; there `H_{g_1} > H_g̃` as well. The change happens only near the two boundary components, and we discard the one near `t = κ'`.)
Glue one copy of `(B̄,(u∘F)⁴F^*δ)` to each component of `∂M`. The result is smooth, because both sides are given by `g_2` near the common boundary. ∎


### 3.3 The tunnel is closed by a small minimal disc

*Setup for 3.3 and 3.4.* Let `ε` be small and suppose that the data of `F_ε` have an exterior. Let `N` be as in Lemma 3.1 for `F_ε`, with a parameter `ς` that may be as small as we like, depending on `ε`. `B_ε` is regarded as a subset of `N`; on it `g = u⁴F_ε^*δ`, `1 <= u <= 1+ς`.
Strict inequalities for the flat metric on the compact piece `B_ε` which do not involve `M` hold for `g` too if `ς` is small. We use this without comment and write `o(1)` for quantities that tend to 0 as `ς -> 0` with `ε` fixed.
For points of the body, "in `B_ϱ`" always means: in `D_ε ∩ B_ϱ` (the finger is attached outside `B_1`, but its image may enter `B_1`).

*Slab.* Let `ν` be the outward unit normal of `B_ε` in the flat metric. `∂B_ε \ B_{1/4}` does not depend on `ε`; let `χ` be a smooth function on `∂B_ε`, independent of `ε`, `0 <= χ <= 1`, `χ = 0` in `B_{1/2}`, `χ = 1` outside `B_{3/4}`. For small `ε` the map `(p,t) -> p - tν(p)` is injective for `0 <= t <= 7ε`, `p ∉ B_{1/4}`. Put

  `S = {p - tν(p) : 0 <= t < 6εχ(p)}`,  `B^♭ = B_ε \ S`,  `Y = ∂B^♭ = {p - 6εχ(p)ν(p)}`,  `X = N \ int B^♭`.

So `Y` is a smooth sphere, `Y = ∂B_ε` in `B_{1/2}`, and `X` consists of `N \ int B_ε` and the slab `S` (a layer of the body of thickness `6ε`). `N_Y` is the unit normal of `Y` pointing into `X` and `H_Y = div N_Y`. The circle `{r = ε, z = 0}` divides `Y` into two discs: `Y_-` (it contains the wall of the cavity and the finger) and `Y_+`.
Correspondingly `S = S_- ∪ S_+`, and `t` is the depth function on `S`.

(3.1) *`H_Y < 0` at the points over `B_{3/4}`, and `|H_Y| <= C_1` over the complement of `B_{1/2}`.* Near the axis `∂B_ε` is the surface `r = ρ_ε(z)` with normal towards the axis. Its flat mean curvature is `ρ_ε''/(1+ρ_ε'^2)^{3/2} - 1/(ρ_ε(1+ρ_ε'^2)^{1/2}) < 0`; it is `-1/ε` on the *tunnel wall* `W = {r = ε, |z| <= 9ε}`,
and at most `-9` on the cones `r = |z|/10` in `B_1`. Over `B_{3/4} \ B_{1/2}` and further out, `Y` is `C²`-close to `∂B_ε`, with error `O(ε)`.

*Two functions.* Let `a = 4ε`. Define `b: Y -> [-1,1]` by `b = sin(πz/2a)` on `W ∩ {|z| <= a}` and `b = ±1` on the rest of `Y_±`. So `b ∈ C^{1,1}`. Let `χ_4(s) = 0` for `s <= 4`, `= 1` for `s >= 5`, smooth and monotone, and `h = ±(C_1+1)χ_4(t/ε)` on `S_±`, `h = 0` elsewhere on `X`. Then `h ∈ C^∞(X)`, `|∇h| <= C_2/ε`, and

(3.2) *`h` vanishes at all points of depth `<= 4ε` and off `S`; `H_Y - |h| < 0` on `Y`.* (Outside `B_{3/4}` the depth of `Y` is `6ε`, so `|h| = C_1+1`; over `B_{3/4}` use (3.1).)

*The functional.* Cut off the ends of `N` at large coordinate spheres; they are strictly mean convex towards the compact part `N_c`. Let `X_c = X ∩ N_c`. For Caccioppoli sets `Ω ⊂ X_c` let (with `b = 1` on the large spheres)

(3.3)  `𝓕(Ω) = H²(∂^*Ω ∩ int X_c) + ∫_{∂^*Ω ∩ ∂X_c} b dA + ∫_Ω h dV`.

**Lemma 3.2.** There is a class constant `ε_1 > 0` such that for `ε < ε_1` and small `ς` there is a smooth compact embedded *disc* `D ⊂ X` with: `D ∩ Y = ∂D ⊂ W ∩ {|z| < 4ε}`; `∂D` is homotopic in `W` to the circle `{r = ε, z = 0}`; `D` meets `W` transversally; `D` is minimal.

*Proof.* **Step 1 (existence).** Let `V_b` be a Lipschitz vector field on `X_c` with `|V_b| <= 1` and `<V_b,N> = b` on `∂X_c` (`N` = unit normal into `X_c`). By the divergence theorem `𝓕(Ω) = ∫_{∂^*Ω∩int X_c}(1 + <V_b,ν_Ω>) + ∫_Ω(h - div V_b)`. The first integrand is nonnegative, convex and
positively homogeneous of degree one in `ν_Ω`, so `𝓕` is lower semicontinuous in `L^1` (Reshetnyak). The perimeters are bounded along minimising sequences. Hence a minimiser `Ω` exists.

**Step 2 (barriers).** *There is `z_* < a` such that near every point of `∂X_c`, except those of `W ∩ {|z| <= z_*}`, the set `Ω` is either full (on `Y_-`) or empty (on `Y_+` and the large spheres), up to null sets.*
Let `a/3 <= z_* < a`. For `z_* <= z <= a` let `α(z) = π/2 - πz/2a`, so `cos α = b >= 1/2`, `α(a) = 0`. Let `Y^+ = Y_+ ∩ {not in W, or z >= z_*}` and define `τ` on `Y^+` by `τ(z) = ∫_{z_*}^z u² tan α dz` on `W ∩ {z_* <= z <= a}`, `τ = τ(a)` on the rest. So `τ ∈ C^{1,1}` with first and second derivatives bounded independently of `z_*`, `|∇^Yτ| = tan α` on `W ∩ {z_* <= z <= a}`, and `sup τ -> 0` as `z_* -> a`.
Let `s` denote the distance to `Y` in `X` and `π` the projection to `Y`. On `T = {0 <= s < τ∘π}` consider the unit field `ξ = ∇(s-τ∘π)/|∇(s-τ∘π)|`. On `Y^+` it equals `cos α N_Y - sin α e` with `e = ∇^Yτ/|∇^Yτ|`. So `<ξ,N_Y> = b`. On `Y^+` we have `div ξ = div_Yξ + <∇_{N_Y}ξ,N_Y>` and
`<∇_{N_Y}ξ,N_Y> = ∂_s(1+|∇(τ∘π)|²)^{-1/2} = cos α sin²α A_Y(e,e)`. This is `o(1)`, since `A_Y(e,e) = 0` on the flat cylinder `W`, and it is 0 where `α = 0`. Hence

  `div ξ = cos α H_Y - div_Y(sin α e) + o(1) = -cos α( 1/ε - π/2a ) + o(1)` on `W ∩ {z_* <= z <= a}`,  `div ξ = H_Y` on the rest of `Y^+`.

With (3.2) and `π/2a = π/8ε < 1/ε`: `div ξ - h <= -c < 0` on `Y^+` if `ς` is small, with `c > 0` independent of `z_*`. Along the normals `div ξ - h` changes by at most `C(N)s`, `C(N)` independent of `z_*`, and `s <= sup τ` on `T`. So `div ξ - h < 0` a.e. on `T` if `z_*` is close to `a`. The upper boundary `{s = τ∘π}` of `T` has the outward normal `ξ`.
Apply the divergence theorem to `ξ` on `Ω ∩ T`:

  `𝓕(Ω \ T) - 𝓕(Ω) <= ∫_{Ω∩T}div ξ + ∫_{∂^*Ω∩Y^+}(<ξ,N_Y> - b) - ∫_{Ω∩T}h = ∫_{Ω∩T}(div ξ - h) dV`,

which is negative unless `|Ω ∩ T| = 0`. So `Ω ∩ T` is a null set. The same argument with the normal of the coordinate spheres (divergence `< 0`) works near the large spheres. For `Y_-` pass to the complement of `Ω`: up to a constant `𝓕` is the same functional for `X_c \ Ω`, with `(-b,-h)` in place of `(b,h)`, and `-h >= 0` on `S_-`.

**Step 3 (regularity, first variation).** By Step 2, `Σ = spt(∂Ω ∩ int X_c)` meets `∂X_c` only in `W ∩ {|z| <= z_*}`, where `b` is smooth and `|b| <= b(z_*) < 1`. So the local result [DPM] applies near these points (with `σ = b`). Together with the interior regularity in dimension 3, `Σ` is a compact embedded surface, smooth inside and `C^{1,1/2}` up to `∂Σ = Σ ∩ ∂X_c ⊂ W ∩ {|z| <= z_*}`.
As `h` and `b` are smooth there, `Σ` is smooth up to `∂Σ`, by elliptic regularity for the equation (3.4) with its oblique boundary condition.
At a boundary point let `ν` be the unit normal of `Σ` out of `Ω`, `η` the outward conormal of `∂Σ` in `Σ`, `ν̄` the conormal of `∂Σ` in `W` pointing out of the wet region `∂Ω ∩ W`, and `θ ∈ (0,π)` the angle of `Ω` between `W` and `Σ`. In the normal plane of `∂Σ`: `ν = sin θ ν̄ + cos θ N`, `η = cos θ ν̄ - sin θ N`. The first variation gives

(3.4)  `H_Σ = -h`,  `cos θ = -b`.

**Step 4 (stability).** Let `φ ∈ C^∞(Σ)`. There is a variation of `Ω` by diffeomorphisms of `X_c` with normal speed `φ` on `Σ` and velocity `(φ/sin θ)ν̄` on `∂Σ`. The second variation is (derivation below)

(3.5)  `0 <= δ²𝓕 = ∫_Σ |∇φ|² - (|A|²+Ric(ν,ν))φ² + (∂_νh)φ² + ∫_{∂Σ}[ A_W(ν̄,ν̄)/sin θ - cot θ A(η,η) + ∂_ν̄b/sin²θ ]φ²`,

with `A = <∇ν,·>` on `Σ` and `A_W = <∇N,·>` on `W`. Let `e` be the unit tangent of `∂Σ` and `k_g = <∇_eη,e>` its geodesic curvature (`> 0` for a round disc). As `η = (cos θ ν - N)/sin θ`, `k_g = cot θ A(e,e) - A_W(e,e)/sin θ`. Hence

(3.6)  `A_W(ν̄,ν̄)/sin θ - cot θ A(η,η) = k_g + H_W/sin θ - cot θ H_Σ`.

Near `∂Σ` we have `H_Σ = -h = 0`. On `W ∩ {|z| < a}`: `H_W = -(1+o(1))/ε`, `|∂_ν̄b| <= (π/2a)|cos(πz/2a)| = (π/8ε) sin θ`. So the bracket in (3.5) is at most `k_g - ((1-o(1))/ε - π/8ε)/sin θ <= k_g - 0.6/ε`. The Gauss equation gives `|A|²+Ric(ν,ν) = ½(R_g+|A|²+H_Σ²) - K`. Therefore, for all `φ`,

(3.7)  `∫_Σ |∇φ|² + (K - Π + ∂_νh)φ² + ∫_{∂Σ}(k_g - κ_b)φ² >= 0`,  `Π = ½(R_g+|A|²+H_Σ²) >= 0`,  `κ_b = 0.6/ε`.

*Derivation of (3.5).* For any such variation `Σ_s` with velocity `V`, `d𝓕/ds = ∫_{Σ_s}(H+h)φ + ∫_{∂Σ_s} v̄(cos θ_s + b)`, where `V = v̄ν̄` on the boundary, `φ = <V,ν> = v̄ sin θ`, `<V,η> = v̄ cos θ`, `cos θ_s = <ν,N>`. At `s = 0` both brackets vanish. The derivative of `H+h` is `-Δφ - (|A|²+Ric(ν,ν))φ + (∂_νh)φ`.
The normal changes by `D_sν = -∇φ + A(V^T)`, `V^T = φ cot θ η`, and `N = cos θ ν - sin θ η`. So `d(cos θ_s)/ds = sin θ ∂_ηφ - φ cos θ A(η,η) + φA_W(ν̄,ν̄)`, and `db/ds = (φ/sin θ)∂_ν̄b`. Multiply by `v̄ = φ/sin θ`; the terms `φ∂_ηφ` cancel after integration by parts. ∎(3.5)
(For constant `b` this is the usual second variation formula for capillary surfaces; for variable `b` see Wu, loc. cit. The script code/capillary_second_variation.py compares (3.5), (3.6) with finite differences of `𝓕` in a curved test metric: relative errors below `10^{-10}`.)

**Step 5 (a component with a core curve).** `∂Ω ∩ W` contains `{z < -z_*}` and misses `{z > z_*}`. So some component of `∂Σ` is a simple closed curve that separates the two ends of the annulus `W`, i.e. is homotopic to the core circle. Let `D` be the component of `Σ` that contains it. `D` is compact, connected, orientable, `∂D ≠ ∅`. We use (3.7) with `φ` supported on `D`.

**Step 6 (`D` is thin).** *Every `x ∈ D` has intrinsic distance `< 3ε` from `∂D`, if `ε < ε_1`.* Let `w > 0` be the first eigenfunction of the quadratic form (3.7) on `D`. It is smooth up to `∂D`, and since its eigenvalue `λ` is `>= 0` by (3.7), and `Π >= 0`,

  `Δw = (K - Π + ∂_νh - λ)w <= (K + C_2/ε)w` on `D`,  `∂_ηw = (κ_b - k_g)w` on `∂D`.

Let `x ∈ D \ ∂D` and let `Γ: [0,ℓ] -> D`, parametrised by arclength, minimise `∫_Γ w ds` among curves from `∂D` to `x`. `Γ` is smooth, touches `∂D` only at `Γ(0)` (otherwise a part of it would be shorter), orthogonally: `Γ'(0) = -η`. Let `n` be its unit normal. For a variation with normal speed `ψn`, `ψ(ℓ) = 0`, whose end point slides on `∂D`,
the first variation gives the curvature `<∇_{Γ'}n,Γ'> = -∂_n log w`, and the second variation is

  `0 <= ∫_0^ℓ wψ'^2 + (Δw - w'' - (∂_nw)²/w - Kw)ψ² ds - k_g(Γ(0)) w(0)ψ(0)²`,  `w' = d(w∘Γ)/ds`.

(Used here: `∇²w(n,n) = Δw - w'' + (∂_nw)²/w`, because `∇_{Γ'}Γ' = (∂_n log w)n`.) Insert the bound for `Δw`; integrate `-w''ψ²` by parts; `w'(0) = -∂_ηw = (k_g - κ_b)w(0)`. This gives

  `κ_b w(0)ψ(0)² <= ∫_0^ℓ wψ'^2 + 2w'ψψ' + (C_2/ε)wψ² ds`.

With `ψ = w^{-1/2}χ_5`, `y = w'/w`: `wψ'^2 + 2w'ψψ' = χ_5'^2 + χ_5χ_5'y - ¾χ_5²y² <= (4/3)χ_5'^2`. If `ℓ >= 3ε`, take `χ_5 = (1 - s/3ε)^+`: `0.6/ε = κ_b <= 4/(9ε) + C_2`. This is false for `ε < ε_1 := 1/(7C_2)`. So `ℓ < 3ε`.

**Step 7 (`D` is a minimal disc).** A curve in `X` from `W` to a point where `h ≠ 0` has to enter `S` through the points of depth `0` (the rest of the boundary of `S` is `Y`) and to reach depth `> 4ε`; as `|∇t|_g = u^{-2} <= 1`, its length is `> 4ε`. By Step 6, `h = 0` near `D`. So `D` is minimal, and (3.7) with `φ = 1` on `D` and Gauss-Bonnet give

  `0 <= ∫_D (K - Π) + ∫_{∂D}(k_g - κ_b) <= 2πχ(D) - κ_b|∂D| < 2πχ(D)`.

So `χ(D) = 1`: `D` is a disc and `∂D` is one curve, homotopic to the core circle. `D ∩ Y = ∂D` by Step 2, and `0 < θ < π` on `∂D`. ∎


### 3.4 Cutting along the disc and closing with flat space

*The closing surface.* We work in units of `ε` in the half plane `(r,z)`. Let `χ_6: R -> [0,1]` be smooth, `χ_6 = 0` for `z >= -4.7`, `0 < χ_6 < 1` for `-5.3 < z < -4.7`, `χ_6 = 1` for `z <= -5.3`. Consider the curve that consists of
1. the solution `r(z)` of `r'' = χ_6(z)(1+r'^2)/r`, `r = 1` for `z >= -4.7`, followed from `z = -4.7` down to the point `z = z_1` where `r = 10` (for `z <= -5.3` this is a catenoid);
2. the circular arc which continues it with the same tangent, turns up, and whose centre `(a_1,z_c)` has a distance from the axis equal to its radius `a_1`; followed up to its highest point `(a_1,z_c+a_1)`;
3. the horizontal segment from there to the axis.

We take `χ_6 = e^{-1/x}/(e^{-1/x}+e^{-1/(1-x)})` with `x = (-4.7-z)/0.6` for `0 < x < 1`. Then `z_1 = -8.00`, `a_1 = 11.12`, `z_c = 3.06` (rounded). (These numbers, and the inequalities `β > -0.11`, `<x,n_O> > 0`, `H_O < -0.005`, `r >= 0.9|z|+2.7ε`, slope `<= 1.11` below, are proved with interval arithmetic by `code/closing_curve_enclosure.py`; `code/neck_profile.py` computes them with an ordinary floating-point solver.) Let `O` be the compact body bounded by the surface of revolution of this curve and the disc `{z = -4.7, r <= 1}`, `n_O` the unit normal of the surface pointing out of `O`, and `H_O = div n_O`.
On part 1 the body `O` lies outside the curve, `n_O` points towards the axis, and `H_O = -(1-χ_6)/(r(1+r'^2)^{1/2}) <= 0`. On part 3, `H_O = 0`. On part 2 let `β` be the sine of the angle of the tangent with the horizontal (`-0.11 < β <= 1`) and `p = (0,0,z_c)`. Then `r = a_1(1+β)`, `H_O = 1/a_1 + β/r`,
`|x-p|² = 2a_1²(1+β)`, `<n_O,x-p> = a_1(1+β)`, so

(3.8)  `H_O|x-p|² / (4<n_O,x-p>) = (1+2β)/(2(1+β)) <= 3/4` on the arc.

Moreover (by the same enclosure) `<x,n_O> > 0` on the whole surface, except near the waist `z = -4.7`, where `H_O < -0.005`. Smooth the curve at the two ends of the arc by mollifying its curvature on a sufficiently small scale. This gives a smooth surface `𝒮`; let `𝒮_1 = {H_O > 0} ⊂ 𝒮`. On `𝒮_1` the left side of (3.8) is `<= 0.8`, and the statement on `<x,n_O>` still holds.
All this is fixed once and for all. `𝒮_ε`, `𝒮_{1,ε}`, `O_ε`, `p_ε` are the images under scaling by `ε`.

*The flat piece.* `u = 1+ςψ_0` is defined on all of `R^3`. Let `U_-^ε = (U_- \ B_1) ∪ {x ∈ B_1 : z < 0, r < ρ_ε(z)}` (cavity and lower half of the tunnel), and `V_- = (R^3 \ U_-^ε) ∪ J` with the finger attached as in `B_ε`; `F_V: V_- -> R^3` is the identity on `R^3 \ U_-^ε` and `F_0` on `J`. Put

  `P_1 = V_- \ (S_- ∪ int O_ε)`, with the metric `(u∘F_V)⁴F_V^*δ`.

Its boundary is `Y_-^1 ∪ 𝒮_ε`, where `Y_-^1 = Y_- \ {r = ε, -4.7ε < z <= 0}` is a disc bounded by the waist circle `{r = ε, z = -4.7ε}`. Near `Y_-^1` it is isometric to `B^♭` near `Y_-^1`. (Between the waist and `z_1ε` the tunnel wall `r = ε` lies inside the curve, so `𝒮_ε` lies in `R^3 \ U_-^ε`.) The end of `P_1` is `R^3 \ ball` with the metric `u⁴δ`.

Let `n = -n_O` on `𝒮_ε` (outward normal of `P_1`), let `H_∂` be the mean curvature with respect to `n` in the metric `u⁴δ`, and `q_0 = ¼ max(-H_∂,0)`. Since `∂_nu = ς(1+|x|²)^{-3/2}<x,n_O>`, we have `H_∂ = u^{-2}(-H_O + 4∂_n log u) >= 0` on `𝒮_ε \ 𝒮_{1,ε}` for small `ς`. So `q_0 = 0` there. Also `q_0 <= C/ε`.

(3.9) *Trace inequality.* If `ε` and then `ς` are small, `∫_{𝒮_ε} q_0φ² <= 0.85 ∫_{P_1}|∇φ|²` for all `φ ∈ C^∞(P_1)` with bounded support.

*Proof.* Take the flat metric and `q_0 = ¼H_O^+` first. By (3.8) `𝒮_{1,ε}` is star-shaped with respect to `p_ε`. For `x ∈ 𝒮_{1,ε}` let `R_x` be the ray from `x` in the direction `x - p_ε`. It does not meet `O_ε` again. It stays in `P_1`: at a point with `z < 0` it satisfies `r >= 0.9|z| + 2.7ε` (its slope is at most `1.11`), while `r <= |z|/10 + 1.1ε`
on `U_-^ε ∩ B_{1/2}`, and `r <= |z|/2 + Cε`, `|z| >= 0.4` on `(U_-^ε ∪ S_-) \ B_{1/2}`. In polar coordinates about `p_ε` with radius `ϱ`, `dA = ϱ³/<n_O,x-p_ε> dω`, and `φ(x)² <= ϱ(x)^{-1}∫_{R_x}|∂_ϱφ|²ϱ²dϱ` by Cauchy-Schwarz. So the left side is at most
`sup_{𝒮_{1,ε}}( q_0|x-p_ε|²/<n_O,x-p_ε> )·∫|∇φ|² <= 0.8∫|∇φ|²`. For the metric `u⁴δ` the constant changes by `o(1)`. ∎

**Lemma 3.3.** There are class constants `ε_2 > 0` and `C` such that the following holds for every `ε < ε_2` for which the data of `F_ε` have an exterior. There is a connected orientable complete smooth 3-manifold `(𝒫,ĝ)`, AF with finitely many ends, `R >= 0`, `R ∈ L^1`, one end of which has mass `<= Cε`, and which contains the set
`V_ε = {x ∈ int V_0 : dist(x,∂V_0) > Cε}` with the metric `ω_ε⁴F_V^*δ`. Here `V_0 = (R^3 \ U_-) ∪ J` and `ω_ε > 0`. If this holds for a sequence `ε_j -> 0`, then `ω_{ε_j} -> 1` in `C²` on compact subsets of `int V_0`.

*Proof.* **Step 1 (cutting and gluing).** Take `N` with `ς <= ε` and the disc `D` from Lemma 3.2. The curve `∂D` divides the sphere `Y` into two discs `Y_-' ⊃ Y_-^1` and `Y_+'`.

*Case A: `D` separates `X`.* Let `X_-` be the closed side of `D` with `Y_-' ⊂ ∂X_-`, and glue `P_1` to `X_-` along `Y_-^1`. Call the result `P`. Its boundary is the sphere `∂_0P`, which consists of `D`, the strip of `W` between `∂D` and the waist circle, and `𝒮_ε`.

*Case B: `D` does not separate `X`.* Let `T_B ⊂ B^♭` be a disc with boundary `∂D` which separates `B^♭` into two parts `B_-^♭ ⊃ Y_-'` and `B_+^♭ ⊃ Y_+'`. Then `T = D ∪ T_B` is a two-sided sphere in `N`, and `N \ T` is connected. Let `N_T` be `N` cut along `T`, with boundary spheres `T^-` (seen from the side of `B_-^♭`) and `T^+`.
Take copies `N_T^{(k)}`, `k ∈ Z`, and glue `T^-` of copy `k` to `T^+` of copy `k+1`. This is an infinite cyclic covering `pr: Ñ -> N`. Let `k̃` be the number of the copy.
Let `S_0` be an area-minimising integral current in the homology class of `T` in the compact part `N_c` of `N` bounded by large coordinate spheres. These are barriers, so `spt S_0` is a finite disjoint union of closed embedded smooth minimal surfaces in the interior of `N_c`. We have `S_0 - T = ∂Q`, where `Q` is given by a bounded integer valued function `q_Q` on `N`, equal to 0 near each end. With the right sign of `Q`
the function `k̂ = k̃ + q_Q∘pr` is locally constant off `pr^{-1}(spt S_0)`. Let `|q_Q| <= q_1` and `E = {k̂ >= -q_1-1}`. Then `E` contains the copies with `k >= -1` and is contained in the union of the copies with `k >= -2q_1-1`. Its boundary `S_1` is a compact embedded smooth minimal surface.
Let `X_- = (E ∩ ∪_{k<=0}N_T^{(k)}) \ int B_-^{♭(0)}`, where `B_-^{♭(0)}` is the part `B_-^♭` of copy `0` and its interior is taken relative to `∪_{k<=0}N_T^{(k)}`. Glue `P_1` to `X_-` along `Y_-^1` (copy `0`), and let `P` be the component that contains `P_1`. Now `∂P` consists of `∂_0P` as in case A and of some components of `S_1`.

In both cases `P` is connected, complete, orientable (`P_1` is glued along a disc), smooth across `Y_-^1` and up to its compact boundary, except for the edge `∂D`. It has finitely many ends, all AF of order `> 1/2`; `R >= 0`, `R ∈ L^1`. One end is the end of `P_1`.

**Step 2 (the boundary of `P`).** Let `n` be the outward normal of `P` and `H_∂ = div n`. Then `H_∂ = 0` on `D` and on `S_1`, `H_∂ > 0` on the strip of `W` (there `P` lies on the side of the axis), and `H_∂ >= -4q_0` on `𝒮_ε`. We set `q_0 = 0` off `𝒮_ε`. The interior angle of `P` at the edge `∂D` is `θ` or `π-θ`, hence in `(0,π)`.
*Rounding.* For small `r_0 > 0` remove from `P` the points near `∂D` that are not contained in a ball of radius `r_0` in `P`. This replaces a neighbourhood of the edge by a piece of a tube of radius `r_0` that is tangent to `D` and to `W`; on it `H_∂ >= 1/r_0 - C(P) > 0`. The new boundary is `C^{1,1}`. Now mollify it near the tube piece. (It may leave `P` slightly; `g` extends smoothly across `D` and `W`, because `N` is smooth there.) The mean
curvature of a graph is linear in the second derivatives with coefficients that depend continuously on the first derivatives; so for every `σ > 0` a sufficiently fine mollification has `H_∂ >= -σ` there. We obtain domains `P_2` with smooth boundary, equal to `P` away from `∂D`, and

(3.10)  `H_∂ >= -4q_0 - σ` on `∂P_2`.


**Step 3 (conformal factor).** *There are `σ > 0`, a domain `P_2` with (3.10), and a smooth `w >= 1` on `P_2` with `w -> 1` in all ends such that `w⁴g` has `R >= 0`, `R > 0` near `∂P_2`, and strictly positive mean curvature on `∂P_2` with respect to `n`; the end of `P_1` has mass `<= Cε` in the metric `w⁴g`, and `‖∇w‖_{L²(P_2)} <= Cε^{1/2}`.*

For a suitable class constant `C` the closure of `V_ε` lies in `P_1` and does not meet `∂P` (`O_ε`, `S_-` and the part of `V_0` outside `V_-` lie in the `Cε`-neighbourhood of `∂V_0`, and `0 ∈ ∂V_0`). All changes near `∂P` from now on, including the rounding, are made in a neighbourhood `𝒰` of `∂P` that does not meet `V_ε`.

All domains below are connected and have a Euclidean end. So for `φ ∈ C^∞(P_2)` with bounded support `‖φ‖_{L^6(P_2)} + ‖φ‖_{L²(∂P_2)} <= C(P)‖∇φ‖_{L²}`; the constant depends on `P` and the rounding radius `r_0`, but not on the mollification if this is fine enough. Likewise `area(∂P_2) <= a_0` with `a_0` independent of the mollification. Choose `σ` so small that `2σC(P)² <= 0.05` and `2σa_0 <= ε`,
and then `P_2` with (3.10). Let `q` be a smooth function on `∂P_2` with `q_0+σ <= q <= q_0+2σ`. By (3.9), `∫_{∂P_2} qφ² <= 0.9∫_{P_2}|∇φ|²`. Let `0 <= f ∈ C_c^∞(P_2)` be positive near `∂P_2`, supported in `𝒰`, and so small that `C(P)‖f‖_{L^{6/5}} + ‖f‖_{L^1} <= ε`.
On the completion of these `φ` with respect to `‖∇φ‖_{L²}` the functional

  `I(φ) = ∫_{P_2}|∇φ|² - ∫_{∂P_2}q(1+φ)² - 2∫_{P_2}f(1+φ)`

is strictly convex and coercive. Let `φ` be the minimiser, `w = 1+φ`. Then

(3.11)  `Δw = -f` in `P_2`,  `∂_nw = qw` on `∂P_2`,  `w - 1 = O_2(|x|^{-a})` for every `a < 1` in each end (see 1.1, "Decay").

`w` is smooth up to `∂P_2`. Since `I(|w|-1) <= I(w-1)`, uniqueness gives `w = |w| >= 0`, and `w > 0` by the Harnack inequality and the Hopf lemma (`∂_nw = 0` where `w = 0` on the boundary). If `inf w < 1`, the infimum is attained; not in the interior by the strong maximum principle, and not on `∂P_2`, because there `∂_nw = qw > 0`. So `w >= 1`.

The scalar curvature of `w⁴g` is `w^{-5}(8f + R_gw) >= 0`, positive near `∂P_2` and integrable. The mean curvature of `∂P_2` is `w^{-2}(H_∂ + 4∂_n log w) = w^{-2}(H_∂+4q) >= 3σw^{-2} > 0` by (3.10).

*Energy.* Test (3.11) with `φ`: `∫|∇φ|² = ∫_{∂P_2}qφ² + ∫_{∂P_2}qφ + ∫fφ <= 0.9‖∇φ‖² + (∫_{∂P_2}q)^{1/2}‖∇φ‖ + ε‖∇φ‖`. Now `q_0 <= C/ε` is supported on a surface of area `<= Cε²`, so `∫_{∂P_2}q <= Cε`. Hence `‖∇φ‖_{L²} <= Cε^{1/2}`.

*Mass.* For an end let `Φ_i = -lim_{ϱ->∞}∫_{|x|=ϱ}∂_ϱw`. The limit exists because `w` is harmonic near infinity. `Φ_i >= 0`: let `G` be harmonic in `{|x| > ϱ_0}`, `G = 1` on `{|x| = ϱ_0}`, `G -> 0`; by Green's formula `∫_{|x|=ϱ_0}∂_ϱw = ∫_{|x|=ϱ_0}(w-1)∂_ϱG <= 0` (the terms at infinity are `O(ϱ^{1-2a})`).
Integrating (3.11): `ΣΦ_i = ∫f + ∫_{∂P_2}qw`. So for the end of `P_1`

  `Φ_1 <= ∫f + ∫_{∂P_2}q + (∫_{∂P_2}q)^{1/2}(∫_{∂P_2}qφ²)^{1/2} <= Cε`.

There `w⁴g = (uw)⁴δ`, and `Δ_δ(uw) = wΔ_δu = O(|x|^{-5})` near infinity (conformal invariance of `-8Δ+R`). So `uw = 1 + A/|x| + O_2(|x|^{-2})` with `4πA = 4πς + Φ_1`, and the mass is `2A = 2ς + Φ_1/2π <= Cε`.

**Step 4 (doubling).** Write `w⁴g = dt² + γ(t)` near `∂P_2`, `t` = distance to `∂P_2`, and compare it with `g̃ = dt² + (1-Λt²)γ(0)`. Both metrics agree at `t = 0`. For `g̃` the boundary is totally geodesic, and `R_g̃ = 2K_{γ(0)} + 4Λ > 0` at `t = 0` if `Λ` is large. The mean curvature of `∂P_2` in `w⁴g` is positive.
By [BMN] (applied in a compact collar as in 3.2) there is a metric `g'` on `P_2` with `R_{g'} >= 0`, `g' = g̃` near `∂P_2`, `g' = w⁴g` outside `𝒰`. Since `g̃` is even in `t`, the double `𝒫` of `(P_2,g')` along `∂P_2` is a smooth Riemannian manifold. It is connected, orientable, complete, AF with finitely many ends, `R >= 0`, `R ∈ L^1`.
One of its ends is the end of `P_1` in the first copy, with mass `<= Cε`. By the choice of `𝒰`, `f = 0` on `V_ε` and the metric was not changed there. So `V_ε ⊂ 𝒫` with the metric `ω_ε⁴F_V^*δ`, `ω_ε = (u∘F_V)w`.

*Convergence.* On `V_ε` the function `w` is harmonic for the metric `u⁴F_V^*δ`, which converges smoothly to `F_V^*δ`. `‖∇w‖_{L²(V_ε)} -> 0`, and by the Sobolev inequality in `{|x| > ϱ_0} ⊂ int V_0` also `‖w-1‖_{L^6(|x|>ϱ_0)} -> 0`. `int V_0` is connected. By the Poincaré inequality on connected compact sets and interior estimates `w -> 1` in `C²` on compact subsets. ∎

### 3.5 End of the proof of Theorem 3

Suppose that the theorem is false. Then there are `ε_j -> 0` such that the data of `F_{ε_j}` have an exterior. Let `(𝒫_j,g_j)` be the manifolds of Lemma 3.3. The mass of the end in question is `<= Cε_j`, and `>= 0` by the positive mass theorem; so it tends to 0. By [DS] there are open sets `Z_j ⊂ 𝒫_j` with `area(∂Z_j) -> 0`, such that `D_j = 𝒫_j \ Z_j` contains this end, and `(D_j,d̂_j,p_j) -> (R^3,0)` for all `p_j ∈ D_j`.

By (S5) there are `x_* ≠ y_*` in `int V_0` with `F_V(x_*) = F_V(y_*)`. (`int B_0 \ {0} ⊂ int V_0`.) `int V_0` is connected (`int D_0` is the union of the connected sets `int D_ε`, which increase as `ε` decreases, and every component of `R^3 \ D_0` borders on it) and contains `{|x| > ϱ_0}`. Choose bounded connected open sets `𝒬 ⊂ 𝒬'` with `𝒬̄' ⊂ int V_0`, `∂𝒬'` smooth, and `ϱ > 0`, such that `𝒬` contains `x_*`, `y_*` and a ball in `{|x| > ϱ_0}`; for every `x ∈ 𝒬` the ball `B_{4ϱ}(x)` is contained in `𝒬'` and is an embedded flat ball
(`F_V` maps it isometrically onto a ball of `R^3`); and `y_* ∉ B_{4ϱ}(x_*)`. For large `j` a neighbourhood of `𝒬̄'` and `{|x| > ϱ_0}` lie in `V_{ε_j} ⊂ 𝒫_j`, and `g_j -> F_V^*δ` in `C²` near `𝒬̄'`.

**(a) `vol(Z_j ∩ 𝒬') -> 0`.** `Z_j ∩ {|x| > ϱ_0}` is bounded and has relative perimeter `<= area(∂Z_j) -> 0`. By the isoperimetric inequality in the exterior domain `{|x| > ϱ_0}` its volume tends to 0. By the relative isoperimetric inequality in `𝒬'`, `min(vol(Z_j∩𝒬'), vol(𝒬' \ Z_j)) -> 0`. Since `𝒬' ∩ {|x| > ϱ_0}` has positive volume, the first alternative holds.
(The metrics are uniformly equivalent to the flat one on these sets.)

**(b) Good points.** Let `x_0 ∈ 𝒬`, so `B_ϱ(x_0) ⊂ 𝒬'`. The set of pairs `(x,x') ∈ B_ϱ(x_0)²` whose segment `[x,x']` meets `∂Z_j` has measure `<= C(ϱ) area(∂Z_j) -> 0`. By (a) and Fubini there are sets `𝒢_j ⊂ B_ϱ(x_0) \ Z_j` with `vol(B_ϱ(x_0) \ 𝒢_j) -> 0` such that for `x ∈ 𝒢_j` the segments from `x` to all `x' ∈ B_ϱ(x_0)` outside a set of measure `o(1)` avoid `∂Z_j`,
and hence lie in `D_j`. Given `x,x' ∈ 𝒢_j`, join both to a common point `x''` close to `x'`. We get

  `|d̂_j(x,x') - |x-x'|| -> 0` uniformly for `x,x' ∈ 𝒢_j`.

(The lower bound: `d̂_j >= d_{g_j}`; a path from `x` to `x'` that leaves `B_{4ϱ}(x_0)` has length `>= 5ϱ` for large `j`, a path inside has length `>= (1-o(1))|x-x'|`.)

**(c) The limit map.** Choose `x_0 = x_*, x_1, …, x_m = y_*` in `𝒬` such that `x_{i+1} ∈ B_{ϱ/2}(x_i)`, and let `𝒢_j^i ⊂ B_ϱ(x_i)` be as in (b). Take `p_j ∈ 𝒢_j^0`. All points of `∪_i𝒢_j^i` have `d̂_j`-distance `<= 3(m+1)ϱ` from `p_j` (pass from ball to ball; `𝒢_j^i ∩ 𝒢_j^{i+1} ≠ ∅`). By the pointed Gromov-Hausdorff convergence there are maps `Ψ_j` from the
`d̂_j`-ball of radius `4(m+1)ϱ` about `p_j` to `R^3` with `||Ψ_j(x)-Ψ_j(x')| - d̂_j(x,x')| <= δ_j -> 0` and `Ψ_j(p_j)` bounded. Consider `Ψ_j` on `𝒢_j^i`. By (b), after passing to a subsequence, there are isometric embeddings `Ψ^i: B_ϱ(x_i) -> R^3` with `Ψ_j(x^j) -> Ψ^i(x)` whenever `𝒢_j^i ∋ x^j -> x ∈ B_ϱ(x_i)`. (Take a countable dense set and a diagonal sequence.)
On `B_ϱ(x_i) ∩ B_ϱ(x_{i+1})` the maps `Ψ^i` and `Ψ^{i+1}` agree, since `𝒢_j^i ∩ 𝒢_j^{i+1}` becomes dense there. Each `Ψ^i` is `L_i∘F_V` with `L_i ∈ Iso(R^3)`, and `L_i = L_{i+1}` because they agree on an open set. So there is one `L ∈ Iso(R^3)` with `Ψ^i = L∘F_V` for all `i`.

**(d) Contradiction.** Take `x^j ∈ 𝒢_j^0`, `x^j -> x_*`, and `y^j ∈ 𝒢_j^m`, `y^j -> y_*`. Then `Ψ_j(x^j) -> L(F_V(x_*))` and `Ψ_j(y^j) -> L(F_V(y_*)) = L(F_V(x_*))`, hence `d̂_j(x^j,y^j) -> 0`. But `d̂_j(x^j,y^j) >= d_{g_j}(x^j,y^j) >= 3ϱ` for large `j`, because `B_{4ϱ}(x_*)` is an embedded, almost flat ball in `𝒫_j`, `x^j` is close to its centre, and `y^j` lies outside `B_{4ϱ-o(1)}(x_*)`. This contradiction proves Theorem 3. ∎

## 4. Exteriors with several mouths (Theorems 4-9)

Sections 4.1-4.4 prove Theorem 4 (data with `H < 0` somewhere), 4.5 and 4.6 prove Theorem 5 (every noninjective `F`, enclosing minimal surfaces that are stable or of bounded area or index), 4.7-4.11 prove Theorem 6 (bodies in mean convex tubes, and bodies with `H > 0` and with two ends, or with one thin end; all enclosing minimal spheres), 4.12-4.13 prove Theorem 7 (small overlaps; all enclosing minimal spheres), 4.14 proves Theorem 8 (bodies with `H > 0` and with a long straight bar; all enclosing minimal spheres), and 4.15 proves Theorem 9 (every noninjective `F` with `H >= 0`; all enclosing *embedded* minimal spheres). In 4.8-4.14 and in the "Idea" in 4.7 `f` denotes a function on the pocket. In 4.1-4.4 the letter `f` denotes auxiliary functions (in 4.1 and in Lemma 4.3), not the boundary map `F|_{S^2}`; and "encloses" is meant as in Section 0: `S` encloses `∂M` if every path from `∂M` to infinity meets `S`. For a plane `Π ⊂ T_qM` and a function `φ`, `tr_Π Hess φ` is the trace of `Hess φ` on `Π`.
On an immersed minimal surface `S`, `Δ_S φ = tr_{TS} Hess φ`. This also holds at points where `S` touches `∂M`, if `φ` is smooth up to `∂M`.

**Theorem 4.** *Let `F` be noninjective, let `H(p) < 0` for at least one `p ∈ S^2`, and suppose that `(γ,H)` has an exterior. Then for every `η > 0` it has an exterior `(M,g)` with `m_ADM(g) < η` in which no connected closed immersed minimal surface, of any genus, encloses `∂M`.
In particular no immersed minimal sphere encloses `∂M`, so `m_B(γ,H) = 0` in the sense of Section 0, and no exterior of `(γ,H)` attains it.*

The last statement follows from the first one and from Theorem 1. *What is used here:* the topology of `M` is not fixed, and only *single* minimal spheres that enclose `∂M` are excluded (Section 0 discusses this reading of PC-006437 and [A19]). The manifolds `M` below have two "mouths": if `M_1` is the given exterior, `M` is the connected sum of `M_1` with an `S^2`-bundle over `S^1`
(if `M_1` is orientable, the necks can be inserted such that `M` is orientable, too); and two disjoint embedded minimal spheres, neither of which encloses `∂M` alone, enclose it together.
So Theorem 4 says nothing if `M ≅ R^3 \ B` is required, as in [AJ19], and nothing if families of minimal spheres that enclose `∂M` together are excluded.

*Idea.* Close the given exterior to a compact "pocket" `P` with the same boundary data, and connect `P` by two tiny necks to an almost flat `R^3`. The mass is then small. A connected minimal surface that encloses `∂M` would have to pass between `∂M` and one of the mouths, or to surround both mouths on the other side. If a mouth is placed very close to a point `p_i` with `H(p_i) < 0`, the first is impossible by the maximum principle: near `p_i` the boundary `∂M` is mean convex as seen from `M`. The second is impossible in almost flat space.

### 4.1 Closing an exterior

**Lemma 4.1.** *Let `(M_1,g_1)` be an exterior of `(γ,H)`. There is a compact connected Riemannian 3-manifold `(P,g_P)`, smooth up to `∂P = S^2`, that induces `γ` and `H` on `∂P` (normal into `P`), with `R >= 0` on `P` and `R > 0` in a neighbourhood of `∂P`.*

*Proof.* Let `x` be the coordinates in the end, `|x| > r_0`, and `g_1 - δ = O_2(|x|^{-τ})`; we may assume `0 < τ < 1`. For `ϱ >= 2r_0` let `ĝ = g_1` on the part of `M_1` inside `|x| = ϱ`, and `ĝ = δ + χ(|x|/ϱ)(g_1-δ)` for `|x| >= ϱ`, with a smooth `χ`, `0 <= χ <= 1`, `χ = 1` on `(-∞,1]`, `χ = 0` on `[2,∞)`.
Then `ĝ - δ = O_2(|x|^{-τ})` uniformly in `ϱ`; `ĝ = δ` for `|x| >= 2ϱ`; `R(ĝ) >= 0` outside `A_ϱ = {ϱ < |x| < 2ϱ}`, and `R(ĝ) >= -C_1 ϱ^{-2-τ}` on `A_ϱ`. In this proof all constants are independent of `ϱ`.

*The potential.* Let `w` be the `ĝ`-harmonic function with `w = 1` on `∂M_1` and `w -> 0` at infinity. By the maximum principles `0 < w < 1` in the interior and `dw ≠ 0` on `∂M_1`. We claim, for all large `ϱ`,

    c/|x| <= w <= 1/(c|x|)  for |x| >= r_1,        |dw|_ĝ >= c_2 ϱ^{-2}  on A_ϱ.                    (4.1)

Let `σ = τ/2` and `b_± = |x|^{-1} ∓ |x|^{-1-σ}`. Since `Δ_δ |x|^{-1-σ} = σ(1+σ)|x|^{-3-σ}` and `(Δ_ĝ-Δ_δ)b_± = O(|x|^{-3-τ})`, there is `r_1` such that for `|x| >= r_1`: `b_+` is superharmonic, `b_-` is subharmonic (for `ĝ`), and `b_+ >= 1/(2|x|)`.
As `w <= 1`, comparison on `|x| >= r_1` gives `w <= 2r_1 b_+ <= 2r_1/|x|`. Let `ϱ >= 2r_1` and let `w'` be the `g_1`-harmonic function on the part inside `|x| = 2r_1` with the values `1` on `∂M_1` and `0` on `|x| = 2r_1`. Then `w >= w'`, so `w >= c_1 > 0` on `|x| = r_1`, and comparison with a multiple of `b_-` gives the lower bound.
If the second claim were false, there would be `ϱ_j -> ∞` and points `y_j` with `1 <= |y_j| <= 2` such that the functions `W_j(y) = ϱ_j w(ϱ_j y)` satisfy `|dW_j(y_j)| -> 0`. They are harmonic for metrics that converge to `δ` in `C^2_loc(R^3 \ 0)`, and `c <= |y|W_j <= 1/c`. A subsequence converges in `C^1_loc(R^3 \ 0)` to a harmonic function `W` with `c <= |y|W <= 1/c`.
So `W = a/|y|` with `a >= c`, and `|dW| >= c/4` for `1 <= |y| <= 2`, a contradiction.

*The conformal factor.* By (4.1), `w` takes values in `I_ϱ = [c/(2ϱ), 1/(cϱ)]` on `A_ϱ`. Let `C_3 = C_1/(8cc_2²)`. Since `C_3ϱ^{1-τ}|I_ϱ| -> 0`, for large `ϱ` there is a smooth nonincreasing function `k: [0,1] -> [0,1]` with `k = 1` near `0`, `k' <= -C_3ϱ^{1-τ}` on `I_ϱ`, `k(1) = 0`, `k'(1) < 0`. Let `κ_0 = 1/∫_0^1 k` and `f(t) = κ_0∫_0^t k`.
So `f` is concave, `0 < f(t) <= κ_0t` for `0 < t <= 1`, `f(t) = κ_0t` near `0`, `f(1) = 1`, `f'(1) = 0`, `f''(1) < 0`. Put `v = f(w)` and `g_P = v^4ĝ`. Then

    v^5 R(g_P) = -8Δ_ĝ v + R(ĝ)v = -8f''(w)|dw|² + R(ĝ)f(w).

This is `>= 0` outside `A_ϱ`. On `A_ϱ` it is at least `8κ_0C_3ϱ^{1-τ}c_2²ϱ^{-4} - C_1ϱ^{-2-τ}κ_0/(cϱ) = 0`. On `∂M_1` it is at least `-8f''(1)|dw|² > 0`, hence it is positive in a neighbourhood of `∂M_1`.
On `∂M_1` we have `v = 1` and `dv = f'(1)dw = 0`; so the induced metric is `γ`, and the mean curvature is `v^{-2}(H + 4v^{-1}∂_Nv) = H`.

*The point at infinity.* For `|x| >= 2ϱ`, `ĝ = δ`. Let `y = x/|x|²`, so `δ = |y|^{-4}|dy|²`. The Kelvin transform `h(y) = w/|y|` is harmonic for `0 < |y| < 1/(2ϱ)`, and `c <= h <= 1/c` by (4.1). So it extends to a positive harmonic function near `y = 0`. Near `y = 0` we have `v = κ_0w = κ_0|y|h(y)`, thus `g_P = κ_0^4h(y)^4|dy|²`.
Hence `g_P` extends to a smooth metric on the compact manifold `P = M_1 ∪ {∞}`, and `R(g_P) >= 0` also at `∞`. ∎

### 4.2 Unit-spherical points, necks, the main sheet

**Lemma 4.2.** *Let `a` be an interior point of a Riemannian 3-manifold `(N,g)` with `R_g(a) > 0`. For every sufficiently small `r > 0` there is a metric `g'` that equals `g` outside the geodesic ball `B(a,r)`, has `R > 0` in `B(a,r)`, and is isometric to a ball of the unit sphere `S^3` near `a`.*

*Proof.* Use normal coordinates of `g` at `a`, and let `g_S` be the metric of the unit sphere in its normal coordinates, written in the same coordinates `x`. Then `q = g_S - g` satisfies `|∂^kq| <= C|x|^{2-k}`, `k <= 2`. For `0 < r_0 < r` and `L = log(r/r_0)` there is a cutoff `χ` with `χ = 0` near `|x| = r`, `χ = 1` for `|x| <= r_0`, `|∂^kχ| <= C L^{-1}|x|^{-k}`, `k = 1,2` (a function of `log|x|/L`).
Let `g' = g + χq`. Then `∂²g' = (1-χ)∂²g + χ∂²g_S + O(L^{-1})`, and `∂g' = O(|x|)`, `g' = δ + O(|x|²)`. The scalar curvature is `Σ(∂_i∂_jg_ij - ∂_i∂_ig_jj)` up to terms `O(|g-δ||∂²g| + |∂g|²)`. Therefore

    R(g') = (1-χ)R(g) + 6χ + O(L^{-1} + r²) >= min(R_g(a)/2, 6) - C(L^{-1} + r²)

for small `r`. For a given small `r` take `r_0` so small that `L` is large. ∎

**Lemma 4.3 (neck).** *Let `0 < r' < 1/2`. There are `s_1 > 0` and a metric `ds² + f(s)²g_{S^2}` on `S^2 × [-s_1,s_1]`, `f` even, with `R >= 2`, which near each of the two boundary spheres is isometric to a neighbourhood of the boundary of the ball of radius `r'` in the unit sphere `S^3`, with the boundary sphere corresponding to the sphere of radius `r'`.*

*Proof.* Let `ρ_1 = ½ sin r' < 1/4`, `m_0 = ρ_1³/10`. As `∫_{ρ_1/2}^{ρ_1} ρ²dρ = 7ρ_1³/24 > m_0`, there is a smooth function `m` on `(0,∞)` with `m = m_0` on `(0,ρ_1/2]`, `m = 0` on `[ρ_1,∞)` and `-ρ² <= m'(ρ) <= 0`. Let `V(ρ) = 1 - ρ² - 2m(ρ)/ρ`.
On `[ρ_1/2, 2ρ_1]`, `V >= 1 - 4ρ_1² - 0.4ρ_1² > 0`. On `(0,ρ_1/2]`, `V = 1-ρ²-2m_0/ρ` increases for `ρ³ < m_0`, that is, for `ρ < 10^{-1/3}ρ_1`, `10^{-1/3} = 0.464…`, and for `0.46ρ_1 <= ρ <= ρ_1/2` it is at least `1 - 0.25ρ_1² - 0.44ρ_1² > 0`. So `V` has exactly one zero `ρ_*` in `(0,2ρ_1]`, `V > 0` on `(ρ_*,2ρ_1]` and `V'(ρ_*) > 0`.
Let `f` be the solution of `f'' = ½V'(f)`, `f(0) = ρ_*`, `f'(0) = 0`. Then `f` is even, `f'² = V(f)`, and `f` increases for `s > 0` until it reaches `sin r' = 2ρ_1`, at `s = s_1`. For `f >= ρ_1` we have `f'² = 1-f²`, so there the metric is the one of the unit sphere. Finally

    R = -4f''/f + 2(1-f'²)/f² = (2/f²) d/dρ[ρ(1-V(ρ))]|_{ρ=f} = 6 + 4m'(f)/f² >= 2. ∎

The sphere `s = 0` is totally geodesic. If two (different) balls of radius `r'` in Riemannian manifolds are isometric to the ball of radius `r'` in the unit sphere, and their closures are disjoint and slightly larger balls are still unit-spherical, one can remove them and insert the neck. We call this *joining the centres by a neck*.

**The main sheet.** Let `e = (0,0,1)`, let `θ >= 0` be a smooth radial function on `R^3` with support in `|x| <= 1/8`, `θ(0) > 0`, and let `ψ > 0` be the solution of `-Δψ = θ(x-e) + θ(x+e)` with `ψ -> 0` at infinity. For `|x| > 2`, `ψ = q_0(1/|x-e| + 1/|x+e|)`, `q_0 = (1/4π)∫θ`. For `λ > 0` let `Q_λ = (R^3, g_λ)`, `g_λ = (1+λψ)^4δ`. This is an asymptotically flat metric with

    R(g_λ) = 8λ(1+λψ)^{-5}(θ(x-e)+θ(x+e)) >= 0,   R(g_λ) > 0 at ±e,   m_ADM(g_λ) = 4λq_0.

**Lemma 4.4.** *Let `φ_c = x_1² + x_2² - ½x_3²`. There is `λ_0 > 0` such that for `0 < λ <= λ_0`, `tr_Π Hess φ_c > 0` for the metric `g_λ` and every plane `Π`, at every point of `R^3`.*

*Proof.* Let `g_λ = e^{2ω}δ`, `ω = 2log(1+λψ)`. Let `n` be the Euclidean unit normal of `Π`. The formula `Hess_{g_λ}φ = ∂²φ - dω⊗dφ - dφ⊗dω + <∇ω,∇φ>δ` gives `e^{2ω}tr_Π Hess_{g_λ}φ_c = tr_Π ∂²φ_c + 2∂_nω∂_nφ_c`, where the traces on the right are Euclidean. Here `tr_Π∂²φ_c = 3 - (2n_1²+2n_2²-n_3²) = 1 + 3n_3² >= 1`,
and `|∂_nω∂_nφ_c| <= 2λ|∇ψ|·2|x| <= Cλ`, because `|x||∇ψ|` is bounded. ∎

### 4.3 The barrier at a point with `H < 0`

Let `(P,g_P)` be as in Lemma 4.1 and `p ∈ ∂P` with `H(p) < 0`. Extend `g_P` to a smooth metric on a slightly larger open manifold `P^+ ⊃ P`. Let `(x^1,x^2,z)` be coordinates near `p` such that `(x^1,x^2)` are coordinates on `∂P` centred at `p`, `z` is the signed distance to `∂P`, positive in `P`, and `x^1,x^2` are constant along the geodesics normal to `∂P`. Let `X = (x^1)²+(x^2)²`.

**Lemma 4.5.** *There are a compact neighbourhood `Ū = {X <= ρ_0², 0 <= z <= z_0}` of `p` in `P`, constants `L, a_0, h_1 > 0` and `C_4`, such that:*

*(i) `φ̃ = 1 - e^{-Lz} + a_0X` satisfies `tr_Π Hess φ̃ <= -h_1` for all planes `Π` at points of `Ū`; `φ̃(p) = 0`, and `φ̃ > 0` on `Ū \ {p}`;*

*(ii) for `a ∈ Ū`, the function `s = d(·,a)` (distance in `P^+`) is smooth and `< 1` on `Ū \ {a}`, and `tr_Π Hess log s >= -C_4` there for all planes `Π`.*

*Proof.* (i) At `∂P`, `Δz = H`. So on a small `Ū` we have `Δz <= -h_0 < 0`; let `|Hess z| <= L` there, `L >= 1`. Let `n` be a unit normal of `Π`, and let `n^T` be its component orthogonal to `∇z`. Since `Hess z(∇z,·) = 0`, `tr_Π Hess z = Δz - Hess z(n^T,n^T) <= -h_0 + L|n^T|²`; and `|n^T|² = 1-<n,∇z>²` is the square of the length of the projection `(∇z)^Π`. Therefore

    tr_Π Hess(1-e^{-Lz}) = Le^{-Lz}( tr_Π Hess z - L|(∇z)^Π|² ) <= -Lh_0e^{-Lz} <= -Lh_0e^{-Lz_0} =: -2h_1.

Choose `a_0 > 0` with `a_0|tr_Π Hess X| <= h_1`. (ii) Let `Ū` be so small that it has diameter `< 1` and that `s²` is smooth on it for each `a ∈ Ū`, with `Hess(s²) >= (2-Cs²)g`. Then

    tr_Π Hess log s = tr_Π Hess(s²)/(2s²) - 2|(∇s)^Π|²/s² >= (4-2Cs²)/(2s²) - 2/s² = -C. ∎

Fix such a `Ū` and let `φ_0 > 0` be the minimum of `φ̃` on `{q ∈ Ū: X = ρ_0² or z = z_0}`. Let `a` be the point `X = 0`, `z = t`, where `t ∈ (0,z_0)` is so small that `1-e^{-Lt} <= φ_0/8`, and let `σ` be the segment `{X = 0, 0 <= z <= t}` from `p` to `a`.
For small `r > 0` let `r_+ = √r`. Balls `B(a,·)` are geodesic balls.

**Lemma 4.6.** *Let `r` be small enough, depending on `Ū`, `t` and the constants above. Let `M` be a Riemannian 3-manifold with boundary that contains `Ū \ B(a,r)` with the metric `g_P`, such that `{q ∈ Ū: X < ρ_0², z < z_0} \ B̄(a,r)` is open in `M`. Then no closed immersed minimal surface `S` in `M` meets the sphere `∂B(a,r_+)` or the part of `σ` outside `B(a,r_+)`.*

*Proof.* Let `r` be so small that `r_+ < t/2`, that `B̄(a,r_+)` lies in the interior of `Ū` and `φ̃ <= φ_0/4` on it, and that `β = φ_0/log(1/r)` satisfies `βC_4 <= h_1/2`. On `Ū \ {a}` let `φ̂ = φ̃ + β log(1/s)`. Then:
- `tr_Π Hess φ̂ <= -h_1/2 < 0` for all planes;
- `φ̂ >= φ̃ >= φ_0` where `X = ρ_0²` or `z = z_0`, since `s < 1`; and `φ̂ >= β log(1/r) = φ_0` where `s = r`;
- where `s >= r_+` and `φ̃ <= φ_0/4`, `φ̂ <= φ_0/4 + β log(1/r_+) = ¾φ_0`. This holds on `∂B(a,r_+)` and on the part of `σ` outside `B(a,r_+)`.

Let `ι: S -> M` be the immersion, and suppose that `S` meets the set in the statement. Then the minimum of `φ̂∘ι` on the compact set `ι^{-1}(Ū \ B(a,r))` is less than `φ_0`. By the second item it is attained at a point `q` with `X < ρ_0²`, `z < z_0` and `s > r` at `ι(q)`. So a neighbourhood of `q` in `S` is mapped into `Ū \ B̄(a,r)`, and `φ̂∘ι` has a local minimum at `q`.
Hence `Δ_S(φ̂∘ι)(q) >= 0`. But `Δ_S(φ̂∘ι) = tr_{TS}Hess φ̂ < 0`. (The point `ι(q)` may lie on `∂P`; this makes no difference, since `φ̂` is smooth up to `∂P`.) ∎

*Remark.* `H(p) < 0` is used only in Lemma 4.5(i), and it cannot be avoided in this argument: if `H(p) >= 0`, no function `φ` with `tr_Π Hess φ < 0` for all planes `Π` has a local minimum at `p`. Indeed, at a local minimum `p ∈ ∂P` one has `∇φ = (∂_Nφ)N` with `∂_Nφ >= 0`, and `tr_{T∂P}Hess φ = Δ_{∂P}φ + H∂_Nφ >= 0`.

### 4.4 Proof of Theorem 4

Let `(M_1,g_1)` be an exterior, and `(P,g_P)` as in Lemma 4.1. As `H < 0` on an open set, we can choose two points `p_1 ≠ p_2` in `∂P` with `H(p_i) < 0` and `R(g_P) > 0` near `p_i`. For each of them take `Ū_i`, `t_i`, `a_i`, `σ_i` as in 4.3, with `Ū_1 ∩ Ū_2 = ∅` and `R(g_P) > 0` on `Ū_i`. Let `0 < λ <= λ_0` with `4λq_0 < η`.
Let `r` be so small that Lemma 4.6 applies at `a_1` and `a_2`, and that the `g_λ`-balls `B(±e,r)` are contained in `|x ∓ e| < 1/10`.

Change `g_P` in `B(a_i,r)` and `g_λ` in `B(±e,r)` by Lemma 4.2 (with a radius `<= r`), so that these four points become unit-spherical points, and join `a_1` with `e` and `a_2` with `-e` by necks (Lemma 4.3) with a common, sufficiently small `r'`. The result is a connected smooth complete manifold `(M,g)` with `∂M = ∂P = S^2`, which induces `γ` and `H` on `∂M`, with `R >= 0` and one end, which is the end of `Q_λ`.
So `(M,g)` is an exterior of `(γ,H)` with `m_ADM(g) = 4λq_0 < η`.

Let `S` be a connected closed immersed minimal surface in `M`; we write `S` also for its image. We show that there is a path from `∂M` to infinity that does not meet `S`. Let `Σ_i = ∂B(a_i,r_+)`. The complement of `Σ_1 ∪ Σ_2` in `M` has two components: `P' = P \ (B̄(a_1,r_+) ∪ B̄(a_2,r_+))`, and the rest `Y`.
`Y` consists of `Q' = Q_λ \ (B(e,r) ∪ B(-e,r))` and of two tubes `Y_1`, `Y_2`, where `Y_1` connects `Σ_1` with `∂B(e,r)` and `Y_2` connects `Σ_2` with `∂B(-e,r)`. By Lemma 4.6, `S` does not meet `Σ_1`, `Σ_2` and the part of `σ_i` outside `B(a_i,r_+)`. So `S ⊂ P'` or `S ⊂ Y`.

*Case `S ⊂ P'`.* Go from `p_1` along `σ_1` to `Σ_1`, and then inside `Y` to infinity. This path does not meet `S`.

*Case `S ⊂ Y`.* On `Q'` the metric is `g_λ`. If `S` meets `Q'`, let `q` be a maximum point of `φ_c` on the compact set of the points of `S` over `Q'`. By Lemma 4.4, `Δ_Sφ_c > 0`, so `q` cannot lie over the interior of `Q'`; it lies over `∂B(±e,r)`, where `φ_c < 0.1² - ½·0.9² < 0`. Hence `φ_c < 0` on `S ∩ Q'`.
Since `φ_c >= 0` on `{x_3 = 0}`, in every case `S ⊂ Y \ {x_3 = 0}`. This set has two components, `Y_+ ⊃ Y_1` and `Y_- ⊃ Y_2`. As `S` is connected, it lies in one of them. If `S ⊂ Y_+`, go from `p_2` along `σ_2` to `Σ_2`, through `Y_2` to `∂B(-e,r)`, and to infinity inside `Q' ∩ {x_3 < 0}`. This path does not meet `S`. If `S ⊂ Y_-`, use `p_1`, `σ_1`, `Y_1` and `Q' ∩ {x_3 > 0}` in the same way.

So `S` does not enclose `∂M`, and `(M,g)` is admissible. As `η` was arbitrary, `m_B(γ,H) <= 0`. By Theorem 1 every exterior of `(γ,H)` has positive mass, because `F` is not injective. So `m_B(γ,H) = 0`, and no exterior attains it. ∎

### 4.5 Every noninjective `F`: enclosing minimal surfaces of bounded area (Theorem 5)

In 4.5 and 4.6, `f = F|_{S^2}` again.

Let `S -> M` be an immersed closed minimal surface that is *two-sided*, i.e. has a unit normal field `n` along the immersion; minimal spheres are always two-sided. `S` is *stable* if `∫_S |∇ζ|² - (|A_S|²+Ric(n,n))ζ² dA >= 0` for all `ζ ∈ C^∞(S)`. Its *index* is the number of negative eigenvalues of `-Δ_S - (|A_S|²+Ric(n,n))`, counted with multiplicity; so stable means index `0`. The area of `S`, and of parts of `S`, is always the area of the immersed surface, i.e. counted with multiplicity.

**Theorem 5.** *Let `F` be noninjective; there is no condition on `H`. If `(γ,H)` has any exterior, then for every `η > 0`, `A_0 < ∞` and `k ∈ N` it has an exterior `(M,g)` with `m_ADM(g) < η` such that:*

*(i) every connected closed immersed minimal surface in `M`, of any genus, that encloses `∂M` has area `> A_0`;*

*(ii) no connected closed two-sided stable immersed minimal surface, of any genus, encloses `∂M`;*

*(iii) no immersed minimal sphere of index `<= k` encloses `∂M`.*

*If `H >= 0` everywhere, `(γ,H)` always has exteriors.*

If `H(p) < 0` for some `p`, Theorem 4 says more. The new case is `H >= 0`, but the proof does not use the sign of `H`.

*Idea.* As in 4.4 the body is hidden in a compact pocket. But now there are many tiny mouths, and they lie very close to a piece `O` of `∂M` on which `H > 0`, like a fine net. A connected minimal surface that encloses `∂M` has to pass between `∂M` and every mouth. If its area stays bounded while the net becomes finer and approaches `∂M`, then in the limit it contains `O`. This is impossible, because `O` is not minimal.

**Lemma 4.7 (pocket).** *Suppose that `(γ,H)` has an exterior, or that `H >= 0` on `S^2`. Then there is a compact connected Riemannian 3-manifold `(P,g_P)`, smooth up to `∂P = S^2`, with `R(g_P) > 0` everywhere, that induces `γ` and `H` on `∂P` (normal into `P`).*

*Proof.* (1) *`(γ,H)` has an exterior.* Let `(P,g)` be the manifold of Lemma 4.1: `R >= 0`, and `R >= c > 0` in a neighbourhood `𝒰` of `∂P`. Let `-Δφ_1 = 1` in `P`, `φ_1 = 0` on `∂P`, and let `χ` be a cutoff, `χ = 0` near `∂P`, `χ = 1` outside `𝒰`. For small `ε > 0` let `g_P = v^4g`, `v = 1+εχφ_1`. The boundary data do not change, and `v^5R(g_P) = -8εΔ(χφ_1) + R(g)v` is `>= 8ε` outside `𝒰` and `>= c-Cε > 0` in `𝒰`.

(2) *`H >= 0`.* We take `P = B̄`. For the flat metric `δ_F = F^*δ` the mean curvature of `S^2` with respect to the normal into `B̄` is `-H`. Let `p_*` be a maximum point of `|f|` on `S^2`. As `|F|²` is subharmonic for `δ_F`, `|F| <= |f(p_*)|` on `B̄`; so `ν(p_*) = f(p_*)/|f(p_*)|` and `H(p_*) >= 2/|f(p_*)| > 0`. Let `O' ⊂ S^2` be a closed disc about `p_*` with `H >= h_0 > 0` on `O'`. On the interior of `O'` the functions `1, f_1, f_2, f_3` are linearly independent, because otherwise `f(O')` would lie in a plane.
Fix `0 <= ρ' ∈ C_c^∞(B)`, `ρ' ≢ 0`. By the linear independence there is `μ_+ ∈ C_c^∞(int O')` (of any sign) with

    ∫_{S^2} μ_+ (u∘f) dA = ∫_{S^2} (u∘f) dA + 10 ∫_B ρ' (u∘F) dx   for the four functions u = 1, y_1, y_2, y_3.

Let `μ = μ_+ - 1`; so `∫_{S^2}μ(u∘f)dA = ∫_B10ρ'(u∘F)dx` for all affine `u`. The proof of Lemma 2.10 holds for `(B̄,δ_F)` in place of `W_j ∪ Σ_j`, with the functions `F_i` as coordinates, the parallel fields `F^*∂_i`, and `-H` in place of `H`: there is a smooth symmetric 2-tensor `𝔥` on `B̄` such that for small `t > 0` the metric `g'' = δ_F + t𝔥` induces `γ`,
has the mean curvature `-H + tμ` on `S^2` (normal into `B̄`), and `|R(g'')-20tρ'| <= C_7t²`; let `C_7 >= 1`. Let `-Δφ' = ρ'` and `-ΔQ = 1` for the metric `g''`, with zero boundary values. As `t -> 0` these functions converge in `C²(B̄)` to the solutions for `δ_F`; so by the Hopf lemma `Q <= C_8φ'` with `C_8` independent of `t`. Put

    g' = (1-Φ)^4 g'',   Φ = tφ' - C_7t²Q.

For small `t`, `0 <= Φ <= 1/2`. Since `Φ = 0` on `S^2`, `g'` induces `γ`, and the derivative of `Φ` in the direction of the inner normal is `>= 0`; so the mean curvature `H'` of `g'` satisfies `H' <= -H+tμ`. Outside `O'` this is `-H-t < H`; on `O'` it is `<= -h_0+Ct < 0 < H` for small `t`. So `H' < H` everywhere. And

    (1-Φ)^5R(g') = 8ΔΦ + (1-Φ)R(g'') >= -8tρ' + 8C_7t² + 10tρ' - C_7t² > 0.

Now apply 2.8 to `(B̄,g')` in place of `(M_t,g²)`, with `ψ = (H-H')/4 > 0` and `G^* = 0` on `S^2`. It gives a function `v >= 1` with `v = 1` on `S^2` and `-Δv >= 0`, such that `g_P = v^4g'` induces exactly `γ` and `H`; and `v^5R(g_P) = -8Δv + R(g')v > 0`. ∎

**The main sheet with `N` mouths.** Let `N >= 2`, let `e_1,…,e_N` be distinct points with `|e_i| = 1`, let `θ_i >= 0` be smooth functions with disjoint supports in `|x| <= 2`, `θ_i(e_i) > 0`, and let `-Δψ = Σθ_i`, `ψ -> 0` at infinity. As in 4.2, for small `λ > 0` the metric `g_λ = (1+λψ)^4δ` on `R^3` is asymptotically flat with `R >= 0`, `R(e_i) > 0` and `m_ADM = (λ/2π)Σ∫θ_i`.
The formula in the proof of Lemma 4.4 gives `(1+λψ)^4tr_Π Hess_{g_λ}|x|² >= 4 - Cλ`; so for small `λ`, `tr_Π Hess_{g_λ}|x|² >= 1` for all planes `Π`.

*Area growth near a mouth.* Let `a` be an interior point of a Riemannian 3-manifold and `s = d(·,a)`. Let `r_3` be so small that `s²` is smooth on the compact ball `{s <= 2r_3}` and `Hess(s²) >= (2-C_5s²)g` there, `C_5r_3² <= 1`. Let `0 < r < r_3`, and let `S` be a closed immersed minimal surface in a manifold that contains `{r < s <= 2r_3}`; let `𝖠(ϱ)` be the area of `S ∩ {r < s < ϱ}`. Then

  (4.2)  `𝖠(ϱ) <= 3(ϱ/ϱ')²𝖠(ϱ')`  for `r < ϱ <= ϱ' <= r_3`,   and `∫_{S∩{r<s<ϱ}} s^{-1}dA <= 6ϱr_3^{-2}𝖠(r_3)`  for `r < ϱ <= r_3`.

*Proof.* `Δ_S(s²) = tr_{TS}Hess(s²) >= 4-2C_5s²`. Integrate over `S ∩ {r' < s < ϱ}` for regular values `r' < ϱ` and let `r' -> r`. The boundary term at `s = r'` is `<= 0`, and we get `(4-2C_5ϱ²)𝖠(ϱ) <= 2ϱ∫_{S∩{s=ϱ}}|∇_Ss| <= 2ϱ𝖠'(ϱ)` for almost all `ϱ`, by the coarea formula and `|∇_Ss| <= 1`. So `(log 𝖠)' >= 2/ϱ - C_5ϱ`.
As `𝖠` is nondecreasing, integration gives `𝖠(ϱ) <= e^{C_5ϱ'²/2}(ϱ/ϱ')²𝖠(ϱ')`, the first claim. The second integral is `ϱ^{-1}𝖠(ϱ) + ∫_r^ϱ t^{-2}𝖠(t)dt <= 6ϱr_3^{-2}𝖠(r_3)`. ∎

**Lemma 4.8 (closed minimal surfaces do not pass through small mouths).** *Fix `e_1,…,e_N` and `λ` as above, and let `s_i` be the `g_λ`-distance to `e_i`. For all sufficiently small `r > 0`: if `M` is a Riemannian manifold that contains `Q'_r = R^3 \ ∪_i{s_i <= r}` with the metric `g_λ` as an open subset with boundary `∪_i{s_i = r}`, then no closed immersed minimal surface `S` in `M` meets `Q'_r`.*

*Proof.* Let `r_3` be so small that the balls `{s_i <= 2r_3}` are disjoint, lie in `|x| < 2`, and (4.2) holds for all `e_i`. Let `r_2 = r_3/4`, so `𝖠_i(r_2) <= (3/16)𝖠_i(r_3) <= ½𝖠_i(r_3)`. Let `r < r_2`, `L = log(r_2/r)`, and let `ζ = log(s_i/r)/L` for `r <= s_i <= r_2`, `ζ = 1` on the rest of `Q'_r`, `ζ = 0` on `M \ Q'_r`. The function `T = |x|²` satisfies `Δ_ST >= 1` on `S ∩ Q'_r`. As `S` is closed and `ζ` is Lipschitz,

    ∫_Sζ <= ∫_SζΔ_ST = -∫_S<∇ζ,∇T> <= C∫_S|∇ζ| <= (C/L)Σ_i∫_{S∩{r<s_i<r_2}}s_i^{-1} <= (C/(Lr_3))Σ_i𝖠_i(r_3) <= (2C/(Lr_3))Σ_i(𝖠_i(r_3)-𝖠_i(r_2)) <= (2C/(Lr_3))∫_Sζ.

If `L > 2C/r_3`, then `∫_Sζ = 0`. As `ζ > 0` on `Q'_r`, `S` does not meet `Q'_r`. ∎

### 4.6 Proof of Theorem 5

Let `(P,g_P)` be as in Lemma 4.7; this proves the last statement of the theorem, too (with one neck one gets exteriors of arbitrarily small mass; for `H >= 0`, with the pocket `P = B̄` of Lemma 4.7(2), they are diffeomorphic to `R^3 \ B`). Let `P^+ ⊃ P` be a slightly larger open Riemannian manifold. Let `O ⊂ ∂P` be an open disc on which `H >= h_0 > 0`. It exists, for every `F`: `H(p_*) > 0` for the point `p_*` in the proof of Lemma 4.7(2). Distances and balls `B_ϱ(q)` in `P^+` refer to `g_P`.

**The manifolds `M_n`.** For large `n ∈ N` let `X_n ⊂ O` be a finite set with at least two points such that every point of `O` has distance `< 1/n` from `X_n`. For `x ∈ X_n` let `σ_x` be the geodesic of length `1/n` that starts at `x` orthogonally to `∂P`, and `a_x` its end point; for large `n` these segments are disjoint. Let `s_x = d(·,a_x)`, and let `r_3 = r_3(n) < 1/n` be so small that the balls `{s_x <= 2r_3}`, `x ∈ X_n`, are disjoint, lie in the interior of `P` and do not meet `σ_y` for `y ≠ x`,
and that (4.2) holds for them. Let `r_2 = r_3/4`. Let `N` be the number of points of `X_n`, and choose the main sheet with `N` mouths and `λ` so small that its mass is `< η`. For small `r < r_2` change `g_P` in the balls `{s_x < r}` and `g_λ` in the balls `{s_i < r}` by Lemma 4.2, and join the points `a_x` with the points `e_i` by `N` necks (Lemma 4.3). The result is an exterior `M_n = M_{n,r}` of `(γ,H)` with mass `< η`.
It consists of `P_r = P \ ∪_x{s_x < r}`, of `Q'_r`, and of `N` closed tubes `Y_x` that connect `{s_x = r}` with one of the spheres `{s_i = r}`. The central sphere of the neck divides `Y_x` into two halves; let `Y_x^Q` be the half next to `Q'_r`, without the central sphere.

**Claim 1.** For small `r` no closed immersed minimal surface `S` in `M_{n,r}` meets `Q'_r` or one of the sets `Y_x^Q`.

*Proof.* For `Q'_r` this is Lemma 4.8. On `Y_x^Q` there is a radial variable that increases from the central sphere to `{s_i = r}`. If `S` met `Y_x^Q`, this variable would have a maximum on `S ∩ (Y_x^Q ∪ central sphere)` at a point `q ∈ S ∩ Y_x^Q`, and also near `q` there would be no points of `S` with a larger value, since `S` does not meet `Q'_r`.
But near `q` there is an increasing function `T` of the radial variable with `tr_Π Hess T > 0` for all planes `Π`: in the neck, with the profile function of Lemma 4.3 denoted by `w(s)` here, `T = ∫w ds`, since `Hess T = w'g` and `w' > 0` there; and in the modified ball `T = |ξ|²` in the normal coordinates `ξ` of `g_λ` at `e_i`, since the metric of Lemma 4.2 is `δ + O(|ξ|²)` with first derivatives `O(|ξ|)`, so `Hess|ξ|² = 2δ + O(r²)`. So `Δ_ST(q) > 0`, a contradiction. ∎

**Claim 2.** Let `S` be a connected closed immersed minimal surface in `M_{n,r}`, `r` small, that encloses `∂M`. Then for every `y ∈ O` there is a point `q ∈ S ∩ P_r` with `d(q,y) < 3/n` and `s_x(q) >= 2r_2` for all `x ∈ X_n`.

*Proof.* Let `𝖡_x = Y_x ∪ {r <= s_x < 2r_2}`. By Claim 1, `S` lies in `M_n \ Q'_r`. In this space `𝖡_x` is open, with boundary `{s_x = 2r_2}`. For `x ∈ X_n` let `c_x` be the path from `x` along `σ_x` to `{s_x = r}`, through `Y_x`, and inside `Q'_r` to infinity. `S` meets every `c_x`, hence every set `σ_x ∪ 𝖡_x`. These sets are disjoint, and there are at least two of them; so `S` is contained in none of the `𝖡_x`.
Given `y`, choose `x ∈ X_n` with `d(x,y) < 1/n`, and `z ∈ S ∩ (σ_x ∪ 𝖡_x)`. If `z ∉ 𝖡_x`, then `z ∈ σ_x`, and `q = z` has the properties. If `z ∈ 𝖡_x`, then the connected set `S` meets the boundary `{s_x = 2r_2}` of `𝖡_x`; take `q` there: `d(q,y) <= 2r_2 + 1/n + 1/n`. ∎

**Claim 3.** Given `A_0`, for all sufficiently large `n` one can choose `r = r(n)` such that every connected closed immersed minimal surface in `M_n = M_{n,r(n)}` that encloses `∂M` has area `> A_0`.

*Proof.* Choose `r(n)` so small that Claims 1 and 2 hold and that `L = log(r_2/r)` satisfies `6NA_0/(r_3L) <= r_2/n`. Suppose that the claim is false for this choice. Then for infinitely many `n` there are connected closed immersed minimal surfaces `S_n` in `M_n` that enclose `∂M` and have area `<= A_0`.

*Cutting off the mouths.* By the coarea formula and (4.2), `∫_r^{r_2} ϱ^{-1}length(S_n∩{s_x=ϱ})dϱ <= ∫_{S_n∩{r<s_x<r_2}}s_x^{-1} <= 6r_2r_3^{-2}A_0`. So there is a regular value `ϱ_x ∈ (r,r_2)` with `length(S_n∩{s_x=ϱ_x}) <= 6A_0/(r_3L)`. Let `V_n` be the integral varifold in `P^+` given by the part of the immersed surface `S_n` in `P \ ∪_x{s_x < ϱ_x}`. Its mass is `<= A_0`, and because `S_n` is minimal, its first variation comes only from the boundary curves:

    |δV_n(X)| <= (r_2/n) sup|X|,   and δV_n(X) = 0 if X = 0 on ∪_x{s_x < r_2}.

*The limit.* By Allard's compactness theorem for integral varifolds a subsequence converges to an integral varifold `V` in `P^+`. It is stationary, `supp V ⊂ P`, and its mass is `<= A_0`. Let `Θ(q) = lim_{ϱ->0}‖V‖(B_ϱ(q))/(πϱ²)` be its density. We show that `Θ >= 1` on `O`. Let `y ∈ O`, and let `q_n ∈ S_n` be the point of Claim 2; so `q_n -> y`.
As `s_x(q_n) >= 2r_2`, `V_n` is stationary in `B_{r_2}(q_n)`. The monotonicity formula, with constants `C_6, ϱ_6` that depend only on `g_P`, gives for `r_2 <= ϱ <= ϱ_6`

    e^{C_6ϱ}ϱ^{-2}‖V_n‖(B_ϱ(q_n)) >= π - C_6∫_{r_2}^ϱ t^{-2}(r_2/n)dt >= π - C_6/n.

For `n -> ∞` this gives `‖V‖(B̄_ϱ(y)) >= e^{-C_6ϱ}πϱ²` for all small `ϱ`, so `Θ(y) >= 1`.

*`V` near a point of `O`.* Let `m_0 = inf_OΘ >= 1`, and let `x_0 ∈ O` be a point with `Θ(x_0) < m_0+½`. As `Θ` is upper semicontinuous, `m_0 <= Θ < m_0+½` on a neighbourhood `O_1 ⊂ O` of `x_0`. As `V` is integral, `Θ` is an integer `‖V‖`-almost everywhere; as `Θ >= 1` on `O`, this holds almost everywhere on `O_1` for the surface measure, too; so `Θ = k_0` a.e. on `O_1` with one integer `k_0 >= m_0`. Hence the part of `V` on `O_1` is `k_0|O_1|`, where `|O_1|` is the varifold of the surface `O_1` with multiplicity one, and `V - k_0|O_1| >= 0`.
We claim that `V = k_0|O_1|` near `x_0`. Otherwise there are points `y_l ∈ supp V \ ∂P` with `y_l -> x_0`. Let `d_l > 0` be the distance of `y_l` from `∂P`, and `x_l ∈ O_1` a nearest point; `x_l -> x_0`. By monotonicity there are `ϱ_0 > 0` and `Θ_1 < m_0+½` such that `‖V‖(B_ϱ(x_l)) <= Θ_1πϱ²` for all `ϱ <= ϱ_0` and all large `l`.
Magnify `V` about `x_l` by the factor `1/d_l`. A subsequence converges to an integral stationary varifold `V^∞` in `R^3` with `‖V^∞‖(B_ϱ(0)) <= Θ_1πϱ²` for all `ϱ > 0`. The surfaces `O_1` converge to a plane `Π_0`, and `V' = V^∞ - k_0|Π_0|` is `>= 0`; it is again integral and stationary. `V' ≠ 0`: the ball of radius `d_l/2` about `y_l` does not meet `∂P`, and it has mass `>= cd_l²`, by monotonicity and since `Θ >= 1` on `supp V`.
By monotonicity in `R^3`, `‖V'‖(B_ϱ(ŷ)) >= πϱ²` for a point `ŷ ∈ supp V'` and all `ϱ > 0`. So `liminf_{ϱ->∞}‖V^∞‖(B_ϱ(0))/(πϱ²) >= k_0+1 > m_0+½ > Θ_1`, a contradiction.

So `V = k_0|O_1|` in a ball `B_ϱ(x_0)`. As `V` is stationary, `0 = δV(X) = k_0∫_{O_1}div_{O_1}X = k_0∫_{O_1}H<X,ν_P>` for all vector fields `X` with compact support in this ball (`ν_P` = unit normal of `∂P` into `P`), hence `H = 0` on `O` near `x_0`. This contradicts `H >= h_0 > 0`. ∎

*End of the proof.* Order of the choices: `P`, hence `R_0` (below); then `A_0`, already replaced by the maximum in the last line of this proof; then `n`, `X_n`, `r_3`, `λ`; then `r(n)`, so small that also `R(g) >= R_0` as stated below; then the necks. Claim 3 proves (i). For (ii) and (iii) let `S` be a connected closed immersed minimal surface in `M_n`. By Claim 1 it lies in `P_r`, in the halves of the tubes `Y_x` next to `P_r`, and in the central spheres. There `R(g) >= R_0 := min(⅓min_PR(g_P), 1) > 0`, if `r` is small enough: see the proof of Lemma 4.2, and Lemma 4.3. `R_0` depends only on `P`. By the Gauss equation, `|A_S|²+Ric(n,n) = ½R - K + ½|A_S|²` on a two-sided minimal surface.
If `S` is stable, `ζ = 1` gives `½R_0 area(S) <= ∫_S½R+½|A_S|² <= ∫_SK <= 4π`, so `area(S) <= 8π/R_0`. If `S` is a sphere, then by a theorem of Grigor'yan, Nadirashvili and Sire ([GNS] = arXiv 1406.0317, Theorem 1.1) the index of `S` is at least `c_0∫_S(|A_S|²+Ric(n,n)) >= c_0(½R_0area(S)-4π)` with a universal constant `c_0 > 0`; so index `<= k` implies `area(S) <= (2/R_0)(k/c_0+4π)`.
Hence (ii) and (iii) follow from (i), if `A_0` is replaced by the maximum of `A_0`, `8π/R_0` and `(2/R_0)(k/c_0+4π)`. ∎

**Remark (what Theorem 5 does not give).** For `H >= 0` we cannot exclude that each of the manifolds `M_n` contains an immersed minimal sphere of very large area and index that encloses `∂M`. The proof of Claim 3 is local: if `r(n)` is chosen with `n` in place of `A_0`, it shows that the area of such spheres tends to infinity near every point of `O`. (Heuristically, they would pass between `∂M` and the mouths with more and more sheets, each of them close to `∂M` only at a small part of `O`.)
So Theorem 5 does not settle the target with admissible exteriors for `H >= 0`; for the bodies of Theorems 6, 7 and 8 this is done in 4.7-4.14, with special pockets. If for one suitable pocket `P` there were an a priori bound for the area of the immersed minimal spheres in the manifolds `M_{n,r}`, uniform in `n` and in small `r`, (i) would settle it. For *embedded* minimal spheres such a bound, for the area in `P_r` and for small `r`, is proved in 4.15.
As in Theorem 4, the topology of `M` is free (`N-1` additional handles), and the central spheres of all necks together enclose `∂M`.

### 4.7 Overlapping bodies with `H > 0`: all immersed minimal spheres excluded (Theorem 6)

**Tubes.** Let `O ⊂ R^2` be a bounded convex domain whose boundary is smooth and has curvature `κ_O > 0`, with outer unit normal `n`. Let `c: I -> R^3` be a smooth curve on a compact interval `I`, parametrised by arc length; it may intersect itself. Let `X_1, X_2` be smooth normal fields along `c` such that `(c',X_1,X_2)` is orthonormal and `X_i' = -k_ic'` (a parallel frame of the normal bundle; it exists for every `c`).
Then `c'' = k_1X_1+k_2X_2`; so `|k|`, `k = (k_1,k_2): I -> R^2`, is the curvature of `c`. Let

    Ψ: Ō × I -> R^3,   Ψ(x,t) = c(t)+x_1X_1(t)+x_2X_2(t),      Ψ^*δ = |dx|²+(1-k(t)·x)²dt².                    (4.3)

We call this a *mean convex tube* if

    1-k(t)·x > 0  on Ō × I,      and      κ_O(x)(1-k(t)·x) - k(t)·n(x) > 0  on ∂O × I.                    (4.4)

The first condition says that `Ψ` is an immersion (in general it is not injective), and then the second one says that the wall `Ψ(∂O × I)` has positive mean curvature `κ_O - k·n/(1-k·x)` with respect to the normal that points out of the tube. For a round tube, `O = {|x| < ρ}`, (4.4) is equivalent to `|k| < 1/(2ρ)`.

**Ends.** Let `O`, `κ_O`, `n` be as in the definition of a tube, let `t_+ > 0`, and let `k: [0,t_+] -> R^2` be smooth, such that (4.4) holds on `Ō × [0,t_+]`. A connected open subset `E` of `B̄` is an *end of `B̄` with the cross-section `O`* if it is isometric to `K ∩ {t > 0}` with the metric of (4.3), where `K ⊂ Ō × [0,t_+]` is a compact set with one of the following properties.

(E1) *Arms:* for some `l_a ∈ (0,t_+)` and all `t ∈ (0,l_a]` the section `K_t = {x : (x,t) ∈ K}` is the closed disc that is bounded by the curve `{q-a_K(q,t)n(q)}`, with a smooth function `a_K >= 0` on `∂O × [0,l_a]` which satisfies `∂_ta_K >= 0` and `‖a_K‖_{C²} <= ε_*`; and `K ∩ {t >= l_a} ⊂ K_{l_a} × [l_a,t_+]`. Here `ε_* > 0` is a constant that depends only on `O`, `k` and `l_a`; it is determined in 4.11.

(E2) *Round ends:* `K` touches the wall `∂O × [0,t_+]` exactly along a curve `Γ = {(q,s(q)) : q ∈ ∂O}`, with a smooth function `s: ∂O -> (0,t_+)`; near `Γ` we have `∂K = {(q-a_K(q,t)n(q),t)}` with a smooth function `a_K >= 0`, and `∂_t²a_K > 0` on `Γ`. For some `l ∈ (0,min s)` and all `t ∈ (0,l]` the section `K_t` is a closed disc. Let `Y` be the part of `∂K ∩ {t > 0}` between `{t = 0}` and `Γ`; at all points of `Y \ Γ` the outer unit normal `N_K` of `K` satisfies `<N_K,∂_t> < 0` and is not a multiple of `∂_t`.

(`∂K ∩ {t > 0}` corresponds to `S^2 ∩ E`. This is an open disc, see 4.11; so `Γ` divides it into a disc and the half-open annulus `Y`.)
So near an end the body lies in a mean convex tube, which may be curved. In the first case it is almost a cylinder over a certain length, and does not become thicker towards its tip; it may taper slowly. In the second case it becomes thicker in the direction of `t`, until it touches the wall of the tube along a closed curve. The *tip* of the end, i.e. the part behind `{t <= l_a}` or behind `Γ`, may have any shape inside the tube (in the first case, inside the continuation of the last section `K_{l_a}`).

*Examples.* A *round arm* of radius `ϱ`, i.e. a part of the body which is a tube of radius `ϱ` about an arc with a curvature less than `1/(2ϱ)`, together with a tip that lies in the continuation of this tube, is an end of type (E1) with `a_K = 0`; its cross-section is a disc of radius `ϱ`. The same is true for an arm whose radius decreases slowly in the direction of the tip, from `ϱ` to `ϱ-a_K(t)`.
If an open subset of `B̄` is isometric to slightly more than a half ball of radius `ϱ`, i.e. to `{(x,t) : |x|²+(t-t_s)² <= ϱ², t > 0}` with `0 < t_s < ϱ`, it is a round end with the same cross-section (`k = 0`, `s = t_s`, `a_K = ϱ-(ϱ²-(t-t_s)²)^{1/2}`).
More generally, *convex tips* are round ends: let `K' ⊂ R^2 × R` (with the Euclidean metric) be a compact convex set with smooth boundary of positive Gauss curvature, which contains points with `t < 0` and points with `t > 0`, and suppose that `<N_{K'},∂_t> < 0` at all points of `∂K'` with `t = 0`. If an open subset of `B̄` is isometric to `K' ∩ {t > 0}`, it is a round end with `k = 0`; `O` is the interior of the projection of `K'` to `R^2`, and `Γ` is the silhouette `{<N_{K'},∂_t> = 0}`. To see this, note that `N_{K'}: ∂K' -> S^2` is a diffeomorphism. So the silhouette is a smooth closed curve; it divides `∂K'` into the graphs of a convex function `v_-` and of a concave function `v_+` on `Ō`, which agree exactly on `∂O`. By assumption `v_+ ≠ 0` on `Ō`, and `v_+ > 0` somewhere; so `v_+ > 0`, the silhouette lies in `{t > 0}`, and for `0 < t < min v_+` the section `K_t = {v_- <= t}` is a convex disc. The only point with `N_{K'} = -∂_t` is the minimum of `v_-`, which is negative. The support function of `O` is the restriction of the support function of `K'` to the horizontal unit vectors; so `∂O` is smooth with positive curvature. Finally `∂_t²a_K > 0` on `Γ`, because the second fundamental form of `∂K'` is positive definite and `∂_t` is tangent to `∂K'` there.

**Elliptic caps.** An *elliptic cap* with the constants `R > 0`, `0 < κ <= κ'` is an open subset `V` of `B̄` that is isometric to `{(x,t) : |x| < R, U(x) <= t < κR²/2}` with the Euclidean metric, where `U` is a smooth function on the disc `{|x| < R}` with `U(0) = 0`, `∇U(0) = 0`, `|∇U| < 1`, and `κ|v|² <= D²U(v,v) <= κ'|v|²` for all vectors `v`. Let

    a_- = κ²r_2³/5,      r_2 = R(κ/(2κ'))^{1/2}.

**Theorem 6.** *Let `F` be not injective, and suppose that one of the following conditions holds.*

*(a) `F = Ψ∘ι`, where `Ψ: Ō × I -> R^3` is a mean convex tube and `ι: B̄ -> O × int I` is a smooth embedding.*

*(b) `H > 0`, and `B̄` has two disjoint ends.*

*(c) `H > 0`, and `B̄` has an end `E` whose cross-section has an area `|O| < πa_-²`, where `a_-` is the constant of an elliptic cap `V` of `B̄` with `E ∩ V = ∅`.*

*Then for every `η > 0` the data `(γ,H)` of `F` have an exterior `(M,g)` with `m_ADM(g) < η` in which no immersed minimal sphere, of any area and index, encloses `∂M`.
Consequently `m_B(γ,H) = 0` in the sense of Section 0, and no exterior of `(γ,H)`, static or not, attains it.*

In (a) there is no condition on the mean curvature `H` of `F` itself. In (b) and (c) the assumption `H > 0` is used only outside of the tips of the ends. Apart from `H > 0` there is no condition on the part of the body outside of the ends; it is in general not contained in a tube, and `F` may be very complicated there. In (b) there is no condition on the size of the ends. In (c) the end has to be thin in comparison with the cap.
Elliptic caps exist for every `F`, because at a point of `S^2` where `|F|` is maximal the second fundamental form of `F` is positive definite. They also exist outside of a given end `E`, if we make `E` a little smaller without changing its cross-section, i.e. if we replace `E` by `E ∩ {t > t_1}` with a small `t_1 > 0`. Then `E` is cut off by a disc `D ⊂ B̄`, and we can choose Euclidean coordinates `(y,z) ∈ R^2 × R` such that `F(D) ⊂ {z = 0}`, and such that `z∘F < 0` at the points of `B̄ \ E` near `D`. Let `x_0 = (0,0,T)`. On `D` we have `|F-x_0|² <= T²+C`, but near `D` there are points of `B̄ \ E` with `|F-x_0|² >= T²+2T|z∘F|`. So for large `T` the maximum of `|F-x_0|` on `B̄ \ E` is attained at a point outside of the closure of `E`. This point belongs to `S^2`, and the second fundamental form is positive definite there.

As for Theorem 4, the topology of `M` is free (here `M` has two additional handles), and only single minimal spheres are considered: two disjoint minimal spheres enclose `∂M` together. In one respect the result is weaker than Theorem 4: only *spheres* are excluded, while Theorem 4 excludes connected minimal surfaces of every genus. In case (a), for example, `M` can contain a minimal torus that encloses `∂M`.

*Which `F` are covered.* Case (a): the wall `{|x| = a}` of a round tube has the mean curvature `(1-2a|k|cos θ)/(a(1-a|k|cos θ))`, `θ` = angle between `x` and `k`; it is positive if and only if `a|k| < 1/2`. So the theorem applies to all round tubes with `H > 0`, about curves with or without self-intersections, if their rounded ends stay in a tube with (4.4) about a longer curve; and to every body contained in such a tube.
An explicit example with interior overlap and `H > 0` everywhere: let `c` be an arc of the unit circle, `w(t) = s e^{-1/(20s)}`, where `s` is the distance of `t` from the interval `[0, 2π-0.1]` (`w = 0` on this interval), and `ι(B̄) = {|x|²+w(t)² <= 0.04}`. The axis has the length `6.67… > 2π`, so the two ends overlap. With `x_1 = k·x`, `ℓ = 1-x_1`, `v = ww'/ℓ`,

    H = (|x|²+v²)^{-3/2} [ (1+A)|x|² + 2v²(1-2x_1)/(1-x_1) ],      1+A = (1-2x_1)/(1-x_1) + (w'²+ww'')/ℓ²;

here `|x_1| <= 0.2` and `w'' = e^{-1/(20s)}/(400s³) >= 0`, and where `x = 0` we have `w = 0.2`, `w' > 0`; so `H > 0`. (Numerically `H >= 3.75`.)

Cases (b) and (c): new examples with `H > 0` are bodies with any number, at least two, of round arms about arbitrary curves, which cross each other or the rest of the body, and whose tips are arbitrary; a round ball with one round arm that crosses the ball or itself, if slightly more than a half ball is not touched by the smoothing where the arm is attached (of course the arm may cross this half ball); a bent dumbbell, which consists of two overlapping round balls of any radii and of a thin neck about an arbitrary curve; and large bodies with one very thin end. (A round neck of radius `ϱ < 1` can be joined to a unit ball with `H > 0`, for example by the surface of revolution `|x| = r(t)` with `r'' = θ(1+r'^2)/r`, `0 < θ < 1`, which starts with `r = ϱ`, `r' = 0`. It satisfies `1+r'^2 = (r/ϱ)^{2θ}` and `H = (1-θ)/(r(1+r'^2)^{1/2}) > 0`, and it is tangent to the unit sphere `1+r'^2 = r^{-2}` where `r = ϱ^{θ/(1+θ)} < 1`. At the two junctions `r''` is smoothed; `H > 0` is preserved, since `H` is an affine function of `r''`. So more than a half ball remains unchanged.)
*Round ends are stable under small `C^2`-perturbations.* So if `F` satisfies `H > 0` and has two disjoint round ends, the same is true for every immersion `F'` that is sufficiently close to `F` in `C^2`; and if `F` satisfies (c) with a round end, so does `F'`. To see this, let `E` be a round end of `F`, and `Ψ` the map (4.3), which is defined also in a neighbourhood of `Ō × [0,t_+]`. On the closure of `E ∩ {t > t'}`, `t' > 0` small, we have `F = Ψ∘ι` with the chart `ι`, and `F' = Ψ∘ι'` with an embedding `ι'` which is close to `ι` in `C^2`. Let `K'` be the image of `ι'`. Near `Γ` its boundary is `{(q-b'(q,t)n(q),t)}`, where `b'-a_K` is small in `C^2`. By the implicit function theorem `∂_tb'(q,t) = 0` has near `Γ` a unique solution `t = s'(q)`; so `b'(q,·)` has there the minimum `m(q) := b'(q,s'(q))`. As `m'' = ∂_q²b'-(∂_q∂_tb')²/∂_t²b'` at `t = s'(q)`, and as the corresponding function for `F` is `0`, `m` is small in `C^2`. So the curve `{q-m(q)n(q)}` bounds a convex domain `O'` with positive curvature, for which (4.4) holds, and `K'` touches the wall `∂O' × R` exactly along the curve over `t = s'(q)`, with a nondegenerate contact. The other conditions in (E2) are open: away from `Γ` this is clear, if `t'` is replaced by a slightly larger number, and near `Γ` the sign of `<N_{K'},∂_t>` is the sign of `∂_tb'`. An elliptic cap of `F` contains an elliptic cap of `F'` with constants that are only slightly worse, and `a_-` depends continuously on them.
So Theorem 6 applies, for example, to the bent dumbbells with two overlapping balls, also of the same radius, and to all small perturbations of them.
*Ends can be attached to every body with `H > 0`*: by the local gluing theorem of R. Buzano, R. Haslhofer and O. Hershkovits (arXiv 1607.05604, Section 4, theorem on the gluing map; for surfaces in `R^3` their condition "2-convex" is `H > 0`), a straight round bar with a rounded tip, as short and thin as we like, can be attached at any given point of `∂B` such that `H > 0` is preserved. (The theorem is stated for embedded domains. But the construction changes the domain only in a small ball about the given point and uses only the local graph of its boundary; so it can be applied to the sheet of `F` near this point.) If we attach two such bars, we get two disjoint ends of type (E1), with `a_K = 0`. So every `F_0` with `H > 0` that is not injective on `B` is, after reparametrisations of `B̄`, a `C^0`-limit of immersions `F` which satisfy (b). (This remark is not used below.)

If `F` is not injective on the open ball `B`, then the same holds for all `C^1`-close immersions; so for these `F` the hypothesis (a) is `C^1`-open, because `Ψ` is a local diffeomorphism and `F' = Ψ∘ι'` with an embedding `ι'` close to `ι`.

*Idea.* As in 4.4 the body is hidden in a compact pocket `P_0` with two tiny mouths. In a general pocket we cannot control minimal spheres of large area; this is why Theorem 5 is weaker. Here we use special pockets. Enlarge the body to a flat solid torus `T` with mean convex boundary: in case (a) close the tube, in the cases (b) and (c) connect the two ends, or the end and the cap, by a tube (a handle). The double of `T` has, after smoothing, `R >= 0`; the pocket is this double without the body.
We construct a function `f` on the pocket with values in a circle, which has no local maximum on any minimal surface, except where it is constant. In case (a), `f` is the coordinate `t` along the tube; its level sets, the doubled cross-sections, are totally geodesic spheres. In the cases (b) and (c), `f` is built from three pieces, whose level sets are mean convex in the direction of `∇f`: minus the distance to `∂T`, a linear function, and the height `t` in the handle. In the handle the position of the body does not matter; this is why the tips of the ends are arbitrary. The cross-section of the handle has to change from the one of the first end to the one of the second end. If neither of them fits into the other one, `t` is replaced by a function that is close to `t`, and whose level sets are mean convex because the area of the cross-sections increases slowly in the direction of `t`.
On a *sphere* `f` is single-valued. So `f` is constant on every minimal sphere in `P_0`, and such a sphere does not enclose the body. It remains to exclude minimal spheres that pass through the mouths. The mouths are placed on a level set that is blocked by the body. If the highest point of a minimal sphere were at a mouth, the flux of `t` through the levels below it would be very small, compared with the area above these levels; on blocked levels this is impossible.

### 4.8 Three lemmas on doubles of flat manifolds

**Lemma 4.9.** *Let `T` be a compact connected flat 3-manifold with smooth boundary, whose mean curvature with respect to the outer unit normal `n` is positive. Let `T^+ ⊃ T` be a slightly larger flat manifold. For every sufficiently small `δ > 0` there is a smooth closed hypersurface `N_0` in the flat 4-manifold `T^+ × R`, which consists of `T × {0}`, of `T × {-z_1}` with a number `z_1 > 0`, and of an edge that is diffeomorphic to `∂T × [0,δ]` and lies in the `δ`-neighbourhood of `∂T × [-z_1,0]`, such that the induced metric `g_0` satisfies `R(g_0) >= 0`, and `R(g_0) > 0` in the interior of the edge.*
*Let `ν_0` be the unit normal of `N_0` with `ν_0 = ∂_z` on `T × {0}` (`z` = coordinate of `R`), let `A` be the second fundamental form, `A(v,w) = <D_vν_0,w>`, and let `ξ: N_0 -> T^+` be the projection. Then `A = 0` on the two faces, and for every plane `Π ⊂ T_yN_0`, `y ∈ N_0`, and every smooth function `ζ` on an open subset of `T^+`,*

    tr_Π A >= 0,      Hess(ζ∘ξ)(v,w) = D²ζ(dξ(v),dξ(w)) - ν_0(ζ) A(v,w),                    (4.5)

*where `ν_0(ζ) = 0` on the faces, and on the edge `ν_0(ζ)` is a nonnegative multiple of the derivative of `ζ` in the direction of `n`.*

*Proof.* Let `κ_1, κ_2` be the principal curvatures of `∂T` with respect to `n` (positive for a ball), and `κ_i^* = κ_i/(1+ϱκ_i)`, the principal curvatures of the parallel surface at the distance `ϱ`. By compactness there are `δ_* > 0`, `c_0 > 0` and `C_K >= 1` with `1+ϱκ_i >= 1/2`, `κ_1^*+κ_2^* >= c_0`, `|κ_i^*| <= C_K` for `0 <= ϱ <= δ_*`. Let `C_0 = 2C_K+C_K²/c_0` and `δ <= δ_*`. For `0 < s < δ` let

    y(s) = C_0(s-δ/2) - 1/s + 1/(δ-s),      ϑ(s) = 2 arctan e^{y(s)}.

As `y -> -∞` for `s -> 0` and `y -> ∞` for `s -> δ`, `ϑ` extends to a smooth function on `R` with `ϑ = 0` for `s <= 0` and `ϑ = π` for `s >= δ`. On `(0,δ)`, `sin ϑ = 1/cosh y > 0` and `ϑ' = y' sin ϑ >= C_0 sin ϑ`. Let `ϱ(s) = ∫_0^s cos ϑ`, `z(s) = ∫_0^s sin ϑ`, `z_1 = z(δ)`. As `y(δ-s) = -y(s)`, we have `ϑ(δ-s) = π-ϑ(s)`; so `ϱ(δ) = 0` and `0 <= ϱ <= δ`. The edge is

    {(q+ϱ(s)n(q), -z(s)) : q ∈ ∂T, 0 <= s <= δ}.

Since all derivatives of `ϑ` vanish at `s = 0` and `s = δ`, `N_0` is a smooth closed hypersurface. On the edge `ν_0 = (sin ϑ n, cos ϑ)`; the principal curvatures are `ϑ'`, in the direction `∂_s = (cos ϑ n, -sin ϑ)`, and `κ_1^* sin ϑ`, `κ_2^* sin ϑ`. The Gauss equation in the flat manifold `T^+ × R` gives `R(g_0) = 0` on the faces, and on the edge

    R(g_0) = 2 sin ϑ [ ϑ'(κ_1^*+κ_2^*) + κ_1^*κ_2^* sin ϑ ] >= 2 sin²ϑ (C_0c_0-C_K²) > 0      for `0 < s < δ`.                    (4.6)

As `ϑ' >= C_K sin ϑ`, `ϑ'` is the largest principal curvature. So `tr_ΠA`, which is at least the sum of the two smallest eigenvalues of `A`, is `>= (κ_1^*+κ_2^*) sin ϑ >= 0`.
The formula for the Hessian follows from `∇^{N_0}_vw = D_vw+A(v,w)ν_0`; and `ν_0(ζ) = sin ϑ <∇ζ,n>` on the edge, where `n` is extended by parallel translation along the normals of `∂T`. ∎

We identify `T` with the face `T × {0}`; so `N_0` contains `T` isometrically. The other face is denoted by `T'`; it is also isometric to `T`.

**Lemma 4.10.** *Let `(Σ,h)` be a closed Riemannian surface, `I_0` an interval or a circle `R/LZ`, `ℓ > 0` a smooth function on `Σ × I_0`, and `g = h+ℓ²dt²` (`h` does not depend on `t`). Let `S` be a surface (not necessarily closed) that is minimally immersed in `(Σ × I_0,g)`, and let `τ` be a function on `S` with `dτ = dt|_S`. Then `ℓ|∇τ| <= 1`, and:*

*(a) `div_S(ℓ²∇τ) = ℓ∂_tℓ|∇τ|²`. If `τ` has a local maximum at an interior point of `S`, then `τ` is constant near this point.*

*(b) Let `V` be a vector field on `Σ`, regarded as a horizontal vector field on `Σ × I_0` that does not depend on `t`. Then `div_SV := tr_{TS}∇V` satisfies `|div_SV-div_hV| <= C_Vℓ²|∇τ|²` with `C_V = sup(|∇^hV|+|V||∇^h log ℓ|)`.*

*Proof.* `|dt| = 1/ℓ`. (a) Since `g(∂_t,v) = ℓ²dt(v)`, the tangential part of the field `∂_t` along `S` is `ℓ²∇τ`. As `S` is minimal, its divergence is `tr_{TS}∇∂_t = ½tr_{TS}(ℒ_{∂_t}g) = ½tr_{TS}(∂_t(ℓ²)dt²) = ℓ∂_tℓ|∇τ|²`. So `Δ_Sτ+<b,∇τ> = 0` with the bounded vector field `b = 2∇_Slog ℓ-(∂_tlog ℓ)∇τ`, and the strong maximum principle applies.
(b) Let `X = ℓ^{-1}∂_t`, and let `cos β X+sin β e` be a unit normal of the plane `Π = T_qS`, where `e` is a horizontal unit vector. Then `Π` has the orthonormal basis `e'`, `-sin β X+cos β e`, with a horizontal unit vector `e' ⊥ e`. The leaves `{t = const}` are totally geodesic, since `h` does not depend on `t`; so `<∇_eV,X> = 0`. Further `<∇_XV,X> = V(log ℓ)`, and `<∇_XV,e> = 0`, because `V` does not depend on `t` (all this follows from the Christoffel symbols of `h+ℓ²dt²`). Hence

    tr_Π∇V = div_hV - sin²β ( <∇^h_eV,e> - V(log ℓ) ),

and `sin²β = ℓ²|dt|_Π|² = ℓ²|∇τ|²`. ∎

**Property (P).** Let `f` be a continuous real function on an open set `U` of a Riemannian 3-manifold. We say that `f` *has property (P)* if for every surface `S` that is minimally immersed in `U` the following holds: if `f|_S` has a local maximum at an interior point `q` of `S`, then `f|_S` is constant near `q`. This is a local property of `f`.

**Lemma 4.11.** *(i) If `f_1,…,f_m` have property (P) on `U`, then so has `max(f_1,…,f_m)`. If `f` has property (P) and `G` is strictly increasing and continuous, then `G∘f` has property (P).*

*(ii) If `f` is smooth and `tr_ΠHess f >= 0` for all planes `Π` at all points of `U`, then `f` has property (P). The same holds if `f` is smooth with `df ≠ 0`, and at every `y ∈ U` the inequality holds for the plane `Π = ker df(y)`.*

*Proof.* (i) Let `f = max f_i`, let `f|_S` have a local maximum at `q`, and choose `i` with `f_i = f` at `q`. Near `q` we have `f_i <= f <= f(q) = f_i(q)`; so `f_i` is constant near `q`, and `f(q) = f_i <= f <= f(q)` there. The second claim is clear.
(ii) As `S` is minimal, `Δ_S(f|_S) = tr_{TS}Hess f`. In the first case this is `>= 0`, and the strong maximum principle applies. In the second case let `e = ∇f/|∇f|`, and let `ν` be a unit normal of `S` at a given point with `<ν,e> >= 0`. By assumption `tr Hess f >= Hess f(e,e)`. So `Δ_S(f|_S) = tr Hess f-Hess f(ν,ν) >= Hess f(e,e)-Hess f(ν,ν) >= -2|Hess f||ν-e|`. The angle between `ν` and `e` is at most `π/2`, and its sine is `|∇_Sf|/|∇f|`; hence `|ν-e| <= 2^{1/2}|∇_Sf|/|∇f|`. So locally `Δ_Sf >= -C|∇_Sf|`, i.e. `Δ_Sf+<b,∇_Sf> >= 0` with a bounded vector field `b`, and the strong maximum principle applies again. ∎

### 4.9 The pocket and the function `f`

In each case of Theorem 6 (and in 4.14 for Theorem 8) we shall construct the following objects.

(Z0) A manifold `T` as in Lemma 4.9 and an isometric embedding of `(B̄,F^*δ)` into the interior of `T`. We identify `B̄` with its image in `T ⊂ N_0`, and put `P_0 = N_0 \ B`.

(Z1) A number `ω > 0` and a continuous map `f: P_0 -> R/ωZ` with property (P). (Locally `f` is a real function, up to a constant. As `P_0` has a boundary, we mean: `f` extends to a neighbourhood of `P_0` in `N_0`, with property (P). So minimal surfaces in `P_0` may touch `∂P_0`.)

(Z2) A closed connected surface `(Σ,h)`, an interval `I_0 = [t_0-2ϱ_0,t_0+2ϱ_0]`, a function `ℓ > 0` on `Σ × I_0` with `4ϱ_0 sup|∂_tlog ℓ| <= 1`, and an isometric embedding of `(Σ × I_0, h+ℓ²dt²)` into `N_0`. We regard `Σ × I_0` as a subset of `N_0`. There is a strictly increasing continuous function `G: I_0 -> R` with `G(t_0+2ϱ_0)-G(t_0-2ϱ_0) < ω` such that `f = G(t)` mod `ω` on `(Σ × I_0) \ B`, and such that every point of `P_0` at which the value of `f` lies in `G(I_0)` mod `ω` belongs to `Σ × I_0`.

(Z3) Nonempty open sets `O', 𝒦 ⊂ Σ` with `O' × I_0 ⊂ B`, with `(𝒦 × I_0) ∩ B̄ = ∅`, and with `R(g_0) > 0` on `𝒦 × I_0`.

By (Z3) the level sets `{t = const}`, `t ∈ I_0`, are blocked by the body. By (Z0), `P_0` is a smooth compact manifold with boundary `S^2`. It is connected, because `N_0` and `S^2` are connected. `N_0` is flat near `B̄`, and `P_0` lies there on the outer side of `S^2`; hence `P_0` induces on its boundary the metric `γ` and, for the normal pointing into `P_0`, the mean curvature `H`. And `R >= 0` on `P_0`.

**Case (a).** Let `I_1 ⊂ int I` be a compact interval with `ι(B̄) ⊂ O × I_1`, let `χ_1 ∈ C_c^∞(int I)`, `0 <= χ_1 <= 1`, `χ_1 = 1` on `I_1`, and let `L > |I|`. We regard `I` as a part of the circle `R/LZ` and put `k̃ = χ_1k`, extended by `0`. The conditions (4.4) are affine in `k`, and they hold for `k = 0`; so they hold for `k̃` on the whole circle. Let

    T = Ō × (R/LZ)   with the metric   |dx|²+(1-k̃(t)·x)²dt².

This metric is flat, since locally it is the metric (4.3) of a curve with the curvature `k̃`, and `∂T` has positive mean curvature by (4.4). As `k̃ = k` on `I_1`, `ι` is an isometric embedding of `(B̄,F^*δ)` into the interior of `T`. This is (Z0).
The normal of `∂T` is the normal of `∂O` in the cross-sections. So the hypersurface of Lemma 4.9 is `N_0 = Σ × (R/LZ)`, where `Σ ⊂ R^2 × R` is the boundary of a plate with the face `O` and a smoothed edge, a surface diffeomorphic to `S^2`; and `g_0 = h+ℓ²dt²`, where `h` is the metric of `Σ` and `ℓ = 1-k̃(t)·x > 0`, `x: Σ -> R^2` the projection.
Let `ω = L` and `f = t`. By Lemma 4.10(a), `f` has property (P). Let `(x_0,t_0) ∈ B`, and choose an open neighbourhood `O' ⊂ O` of `x_0` and `ϱ_0 > 0` with `O' × [t_0-2ϱ_0,t_0+2ϱ_0] ⊂ B`, `4ϱ_0 < L` and `4ϱ_0 sup|∂_tlog ℓ| <= 1`. Let `G(t) = t`, and let `𝒦` be the interior of the edge of `Σ`. Then (Z1)-(Z3) hold, by (4.6).

**Cases (b) and (c).** The construction for these cases is longer; it is carried out in Section 4.11.

### 4.10 Proof of Theorem 6

**The manifolds `M_r`.** Let `T`, `N_0`, `P_0`, `f`, `ω`, `Σ`, `I_0`, `ℓ`, `G`, `O'`, `𝒦` be as in (Z0)-(Z3). Let `a_1 ≠ a_2` be two points of `𝒦 × {t_0}`; they do not lie in `B̄`, and `R(g_0) > 0` there. Let `s_i = d(·,a_i)`, and let `r_3 > 0` be so small that the balls `{s_i <= 2r_3}`, `i = 1,2`, are disjoint, lie in the interior of `Σ × I_0` and do not meet `B̄`, that `|t-t_0| <= ϱ_0/4` on them, and that (4.2) holds for them. Let `r_2 = r_3/4`.
Take the main sheet of 4.5 with `N = 2` mouths `e_1, e_2` and with mass `< η`. For small `r < r_2` change `g_0` in `{s_i < r}` and `g_λ` in the `r`-balls about `e_i` by Lemma 4.2, and join `a_i` with `e_i` by necks (Lemma 4.3), `i = 1,2`. As in 4.6, the result `M_r` consists of `P_r = P_0 \ ({s_1 < r} ∪ {s_2 < r})` with the metric `g_0`, of `Q'_r`, and of two closed tubes `Y_1, Y_2`, where `Y_i` connects `{s_i = r}` with the corresponding sphere in the main sheet; `{s_i = r} ⊂ Y_i`.
`M_r` is an exterior of `(γ,H)` with mass `< η`. Let `σ_i ⊂ Y_i` be the central sphere of the neck.

**Claim 4.** *For all sufficiently small `r`, every immersed minimal sphere `S` in `M_r` is one of the central spheres `σ_1, σ_2`, or it lies over `P_r \ ({s_1 = r} ∪ {s_2 = r})` and `f` is constant on it.*

*Claim 4 implies the theorem.* If `S = σ_1`, go from `∂M` inside the connected set `P_r` to `{s_2 = r}`, through `Y_2` and `Q'_r` to infinity; so `S` does not enclose `∂M`. The same holds for `σ_2`. Now let `f = w` on `S`, `w ∈ R/ωZ`. Then `w ≠ G(t_0)` mod `ω`: otherwise `S` would be a closed surface immersed in the connected surface `Σ × {t_0}`, by (Z2); so it would cover this surface, which meets `B` by (Z3). Join a point of `O' × {t_0} ⊂ B` with `a_1` by a path in `Σ × {t_0}`. Take the last point `p'` of this path on `∂M`, and then, after `p'`, the first point on `{s_1 = r} ∪ {s_2 = r}`, say on `{s_i = r}`. Between these two points `f = G(t_0)` mod `ω`; so this part of the path does not meet `S`. From there go through `Y_i` and `Q'_r` to infinity. So `S` does not enclose `∂M`.
Thus `M_r` is admissible. As `η` was arbitrary, `m_B(γ,H) <= 0`, and Theorem 1 gives the rest: every exterior has positive mass, because `F` is not injective. ∎

*Proof of Claim 4.* In the following, `C` denotes constants that depend only on the objects in (Z0)-(Z3), on `a_1`, `a_2` and `r_3`, but not on `r` and `S`. Let `S` be an immersed minimal sphere in `M_r`; we use the same letter for the domain `S^2` of the immersion, and say that a point `q ∈ S` lies *over* a set if its image lies in it. By Claim 1 in 4.6, which concerns only the main sheet and the necks, for small `r` no point of `S` lies over `Q'_r` or over the half of `Y_i` next to `Q'_r` (without `σ_i`).

*Lifts.* Let `χ: R -> [0,1]` be smooth with `χ = 0` on `(-∞,r_3/2]` and `χ = 1` near `[r_3,∞)`. Define a continuous map `Θ: M_r \ Q'_r -> R/ωZ` by `Θ = f` on `P_r` outside the two balls `{s_i < r_3}`, `Θ = G(t_0+χ(s_i)(t-t_0))` for `r <= s_i <= r_3`, and `Θ = G(t_0)` on `Y_i`. As `S` is simply connected, `Θ` lifts along the immersion to a continuous function `Θ̃: S -> R`.
On the part of `S` over `P_r` let `f̃ = Θ̃` outside the balls `{s_i < r_3}`, and `f̃ = Θ̃+G(t)-G(t_0+χ(s_i)(t-t_0))` over them. Then `f̃` is continuous and a lift of `f`.
Let `𝖡_i = Y_i ∪ {r <= s_i < 2r_3}`. On every connected component of the part of `S` over `𝖡_i` there is a number `m ∈ Z`, its *level*, such that `Θ̃ = G(t_0)+mω` over `Y_i` and `f̃ = G(t)+mω` over `𝖡_i ∩ P_r`.

*Case 1: no point of `S` lies over `Y_1 ∪ Y_2`.* Then `f̃` is defined on all of `S`, and it has a maximum. By property (P) the set where the maximum is attained is open, so `f̃` is constant, and `S` is as claimed.

*Case 2: `S` lies over `Y_i` for one `i`.* Then `S` lies over the half of `Y_i` next to `P_r`, including `σ_i`. If `S` had a point that does not lie over `σ_i`, the radial variable of this half, which increases from `σ_i` to `{s_i = r}`, would have a maximum on `S` at such a point. This is impossible, exactly as in the proof of Claim 1 in 4.6. So `S` is immersed in `σ_i`, and `S = σ_i`.

*Case 3: `S` has points over `Y_1 ∪ Y_2`, but lies neither over `Y_1` nor over `Y_2`.* We show that this is impossible for small `r`. Consider the components of the parts of `S` over `𝖡_1` and `𝖡_2` that contain points over `Y_1 ∪ Y_2`. Their levels are bounded, since `Θ̃` is bounded; we add a multiple of `ω` to `Θ̃` and `f̃`, so that the largest of these levels is `0`.

(1) *`f̃ <= G(t_0+ϱ_0/4)` over `P_r`.* Otherwise let `q` be a point where `f̃` attains its maximum over the compact set `P_r`. Over `{s_i = r} ⊂ Y_i` we have `f̃ = G(t)+mω <= G(t_0+ϱ_0/4)`, since `m <= 0` there. So `s_i(q) > r` for `i = 1,2`, and the set of all points over `P_r` with `f̃ = f̃(q)` does not meet the part over `{s_1 = r} ∪ {s_2 = r}`. By property (P) this set is open in `S`; it is also closed. So it is all of `S`, and `S` has no points over `Y_1 ∪ Y_2`, a contradiction.

(2) *The sets `S_u`.* Let `J = [t_0-ϱ_0,t_0-ϱ_0/2]`. By (1), at the points of `S` over `P_r` with `f̃ > G(t_0-2ϱ_0)` the values of `f̃` lie in `G(I_0)`. So by (Z2) these points lie over `(Σ × I_0) \ B`, and there `f̃ = G(τ)`, where `τ` is the function `t` along `S`; Lemma 4.10 applies to `τ`. For `u ∈ J` let `S_u` be the set of points of `S` over `P_r` with `f̃ > G(u)`, i.e. with `τ > u`. So `u < τ <= t_0+ϱ_0/4` on `S_u`. As `S` does not meet `B`, no point of `S_u` lies over `O' × I_0`.
Consider a component of the part of `S` over `𝖡_i` and its level `m`. If `m >= 1`, then `f̃ >= G(t_0-ϱ_0/4)+ω > G(t_0+ϱ_0/4)` at its points over `P_r`; by (1) there are none. (A component always has points over `P_r`: otherwise it would be open and closed in `S`, and `S` would lie over `Y_i`.) If `m <= -1`, then `f̃ <= G(t_0+ϱ_0/4)-ω < G(t_0-2ϱ_0)` on it. If `m = 0`, then `f̃ = G(t)` with `t >= t_0-ϱ_0/4` on it. So for `u ∈ J` the points of `S_u` with `s_i < 2r_3` are exactly the points over `P_r` of the components with level `0`, and the set `{τ = u}` has no point with `s_i < 2r_3`, `i = 1,2`.

(3) *The cutoff.* Let `𝖫_r = log(r_2/r)`. Over `P_r` let `ζ = 𝖫_r^{-1}log(s_i/r)` where `r <= s_i <= r_2`, and `ζ = 1` elsewhere. For `u ∈ J` let `a(u) = ∫_{S_u}ζ dA`.
(4.2) and its proof also hold for the union of any set of connected components of the part of `S` over `{r < s_i < 2r_3}`. Let `𝖠_i(ϱ)` be the area of the part of `S_u` with `r < s_i < ϱ`. So `𝖠_i(r_2) <= (3/16)𝖠_i(r_3)`, and

    ∫_{S_u}|∇ζ| <= 𝖫_r^{-1}Σ_i∫_{S_u∩{r<s_i<r_2}}s_i^{-1} <= 6r_2r_3^{-2}𝖫_r^{-1}Σ_i𝖠_i(r_3) <= 2(r_3𝖫_r)^{-1}Σ_i(𝖠_i(r_3)-𝖠_i(r_2)) <= ε_ra(u),      ε_r := 2/(r_3𝖫_r).

`ε_r` does not depend on `S`, and `ε_r -> 0` for `r -> 0`.

(4) *`a(u) > 0`.* Take a component with level `0` that contains a point over `Y_i`. It is not contained in the part over `Y_i`: otherwise it would be open and closed in `S`, and `S` would lie over `Y_i`. So it contains a point with `r < s_i < 2r_3`; it belongs to `S_u`, and `ζ > 0` there.

(5) *Energy and flux.* Let `u ∈ J` be a regular value of `τ`. The function `ζ(τ-u)_+`, extended by `0` to the points of `S` that do not lie over `P_r`, is Lipschitz. So Lemma 4.10(a) gives

    0 = ∫_S div_S( ζ(τ-u)_+ℓ²∇τ ) = ∫_{S_u} ζℓ²|∇τ|² + ζ(τ-u)ℓ∂_tℓ|∇τ|² + (τ-u)ℓ²<∇ζ,∇τ>.

On `S_u`, `0 < τ-u <= 5ϱ_0/4`, so `(τ-u)|∂_tlog ℓ| <= 1/2` by (Z2); and `ℓ²|∇τ| <= ℓ`. Hence `E(u) := ∫_{S_u}ζℓ²|∇τ|² <= C∫_{S_u}|∇ζ| <= Cε_ra(u)`.
Let `Φ(u) = ∫_{τ=u}ℓ²|∇τ|ds`. The outer conormal of `S_u` at `{τ = u}` is `-∇τ/|∇τ|`, and `ζ = 1` there. So

    Φ(u) = -∫_{S_u}div_S(ζℓ²∇τ) = -∫_{S_u} ζℓ∂_tℓ|∇τ|² + ℓ²<∇ζ,∇τ> <= CE(u)+Cε_ra(u) <= C_*ε_ra(u).                    (4.7)

If `u < u'` are regular values in `J`, then by Lemma 4.10(a) and the coarea formula

    |Φ(u')-Φ(u)| = |∫_{u<τ<u'}ℓ∂_tℓ|∇τ|²| <= sup|∂_tlog ℓ| ∫_u^{u'}Φ(v)dv.

`Φ` is bounded on the regular values by (4.7), since `a <= area(S)`. So Gronwall's inequality gives `Φ(u) <= CΦ(u')` for all regular values `u, u' ∈ J`.

(6) *Area and length.* Let `ψ_0` be a smooth function on `Σ` with `ψ_0 = 1` outside `O'` and `∫_Σψ_0 dA_h = 0`; let `Δ_hχ_0 = ψ_0`, and `V = ∇^hχ_0`. So `div_hV = 1` on `Σ \ O'`, and by (2) this holds at all points of `S_u`. Let `len(u)` be the length of `{τ = u}`. As `S` is minimal, `∫_{S_u}div_S(ζV)` is a boundary integral over `{τ = u}`. With Lemma 4.10(b)

    a(u) <= ∫_{S_u}ζ( div_SV+C_Vℓ²|∇τ|² ) <= C len(u) + ∫_{S_u}|V||∇ζ| + C_VE(u) <= C len(u)+Cε_ra(u).

Hence `a(u) <= C_6 len(u)` for all regular values `u ∈ J`, if `r` is so small that the last term is at most `½a(u)`.

(7) *Conclusion.* `a` is nonincreasing on `J`, and `ζ = 1` on `{τ ∈ J}`. By the coarea formula, `-a'(u) >= ∫_{τ=u}|∇τ|^{-1}ds` for almost all `u ∈ J`. By the Cauchy-Schwarz inequality `len(u)² <= CΦ(u)(-a'(u))`; so with (6)

    a(u)² <= CΦ(u)(-a'(u))   for almost all `u ∈ J`.

Let `u_1 ∈ J` be a regular value with `u_1 > t_0-(5/8)ϱ_0`. If `Φ(u_1) = 0`, then `Φ = 0` at all regular values in `J` by (5), so `a = 0`, against (4). If `Φ(u_1) > 0`, then `(1/a)' >= 1/(CΦ(u_1))` almost everywhere on `[t_0-ϱ_0,u_1]`; `1/a` is nondecreasing, so by integration `1/a(u_1) >= (3ϱ_0/8)/(CΦ(u_1))`. With (4.7),

    a(u_1) <= CΦ(u_1) <= C_7ε_ra(u_1).

If `r` is so small that `C_7ε_r < 1`, then `a(u_1) = 0`, against (4). So Case 3 does not occur for small `r`. ∎

**Remark (what was used).** The proof works for every noninjective `F` for which there are objects as in (Z0)-(Z3). We do not know whether they exist for every `F` with `H > 0`. (Besides the cases of Theorem 6 they are constructed in 4.14 for bodies with a long straight bar.) In the cases (b) and (c) the handle was used at three places: at the end of the part of the body with `t < t_c`, where `f` has its maximum on `∂M` and where the closed level sets of `f` leave the body; near `t = t_0`, where the level sets form a product region and are blocked by the body, so that the mouths can be placed there; and at the beginning of the part with `t > t_c`, where the level sets meet the body again.
For the pockets of Lemma 4.7(2), which exist for every `F` with `H >= 0`, we know no such function, and our argument gives nothing for them.

### 4.11 The pocket for bodies with two ends (cases (b) and (c) of Theorem 6)

In this section `H > 0`. We construct the objects in (Z0)-(Z3), first in case (b). (Here `η` denotes a function of `t`, not the bound for the mass, and `N` a unit normal of the leaves of a tube.) So let `E_1`, `E_2` be disjoint ends of `B̄`.

**The tube of an end.** Let `E` be an end, with `K, O, k, t_+` as in 4.7. We may make `E` a little smaller, i.e. replace it by `E ∩ {t > t'}` with a small `t' > 0`; so we can assume that the chart is defined on a neighbourhood of the closure of `E`. (For an arm `l_a` is replaced by `l_a-t'`, and `k` by `k(·+t')`. All constants below that are said to depend only on `O, k, l_a` can be chosen uniformly for `0 <= t' <= l_a/2`.) By a reflection of `R^2` we can also achieve that the chart `(x,t)` preserves or reverses the orientation, as we like; then `O` and `k` are reflected, too. For `E_1` we choose a chart that preserves the orientation, for `E_2` one that reverses it. Let `l > 0` be a small number: for round ends as in (E2), for arms `l <= l_a/16`; and in both cases `l sup|k| <= 1/2`.
By compactness (4.4) holds also for a smooth extension of `k` to a slightly larger interval `[0,t_++ε']`. We multiply this extension by a cutoff function that is `1` on `[0,t_+]` and `0` for `t >= t_++ε'`. As (4.4) is affine in `k` and holds for `k = 0`, it holds for the new function `k` on `Ō × [0,∞)`. Let `ℓ(x,t) = 1-k(t)·x`; so `ℓ = 1` for large `t`. There are constants `q_0 ∈ (0,1]` and `c_4 > 0` such that

    ℓ >= q_0   on `Ō × [0,∞)`,      κ_O-k·n/ℓ >= 2c_4   on `∂O × [0,∞)`,                    (4.8)

the first one also in a neighbourhood of this set, where we use the flat metric `|dx|²+ℓ²dt²`, too.

*Walls close to a cylinder.* Let `ã(q,t)` be a function on an open subset of `∂O × [0,∞)`; we denote by `q` also the arc length on `∂O`. If `|ã|+|dã|` is small, the wall `{(q-ã(q,t)n(q),t)}` has, with respect to the normal that points away from the axis of the tube, the mean curvature

    κ_O - k·n/ℓ + ∂_q²ã + ℓ^{-2}∂_t²ã + 𝓔,      |𝓔| <= C(|ã|+|dã|)(1+|D²ã|),                    (4.9)

where `ℓ = 1-k(t)·q`, and `C` depends only on `O` and `k`. For it is an affine function of the second derivatives of `ã`, whose coefficients depend smoothly on `q, t, ã, dã`; and where `ã` and `dã` vanish, it is equal to the first four terms.

*The wall of a round end.* Near the contact curve `Γ = {(q,s(q))}` we use the coordinates `(q,a,u)` of the point `(q-a n(q),t)`, where `u = s(q)-t`. There are `u_* ∈ (0, min s - l)`, `a_* > 0` and a smooth function `A(q,u) = a_K(q,s(q)-u)` such that in `{|a| <= a_*, |u| <= u_*}` the set `K` is given by `a >= A(q,u)`; and `A(q,0) = ∂_uA(q,0) = 0`, `∂_u²A > 0`. So `A >= 0`, and `∂_uA` has the sign of `u`.
For `j >= 2` and `0 < u_1 < u_*` let `μ: [0,∞) -> [0,1]` be a smooth function with `μ(u) = 0` for `u <= e^{-j}u_1`, `μ(u) = 1` for `u >= u_1`, `0 <= uμ' <= 2/j` and `u²|μ''| <= C/j` (a function of `j^{-1}log(u/u_1)`). Put `ū = uμ(u)` and

    A_1(q,u) = A(q,ū)   for `u > 0`,      A_1(q,u) = 0   for `u <= 0`.

As `0 <= ū <= u` and `0 <= dū/du <= 2`, we have `0 <= A_1 <= A` and `∂_uA_1 >= 0` for `u >= 0`; and `A_1 = A` for `u >= u_1`. Let `𝒴` be the surface which is obtained from `Y` if we replace the part `{a = A, 0 <= u <= u_1}` by `{a = A_1, 0 <= u <= u_1}` and add `{(q,t) : q ∈ ∂O, t >= s(q)}`. This is a smooth surface. Its outer normal (which is `N_K` on `Y`) has a nonpositive product with `∂_t` and is not a multiple of `∂_t`: on `Y` this is the assumption in (E2), and for the rest it follows from `∂_t(A_1(q,s(q)-t)) = -∂_uA_1 <= 0`. So `t` has no critical points on `𝒴`, and `𝒴` is closed in `Ō × (0,∞)`. As `𝒴 ∩ {t = const}` is the boundary of the disc `K_t` for small `t`, it is for every `t > 0` a closed curve that bounds a closed disc `O_t`. These discs depend smoothly on `t`; and as `𝒴` differs from `Y` only over `t > s(q)-u_1 > l`,

    O_{t'} ⊂ O_t  for `t' <= t`,      O_t = K_t  for `0 < t <= l`,      O_t = Ō  for `t >= max s`.                    (4.9a)

*The tube of the end* is `𝒯 = {(x,t) : t > 0, x ∈ O_t}`. *It contains `K ∩ {t > 0}`.* For near every point of `𝒴` we have `K ⊂ 𝒯`: near the points of `Y` that belong to `𝒴`, `K` and `𝒯` lie on the same side of `Y`; near the others we have `K = {a >= A} ⊂ {a >= A_1}`. So the set of the points of `K ∩ {t > 0}` that do not belong to `𝒯` is open and closed in `K ∩ {t > 0}`. This set is connected, because `E` is connected, and its points with `t <= l` belong to `𝒯`.

*The mean curvature of the wall `𝒴` is positive, if `j` is large and `u_1` is small.* For `u <= 0` it is at least `2c_4`, by (4.8). At the points of `Y` it is `H`, which is bounded from below by a positive constant. For `0 < u < u_1` the wall is given by `ã(q,t) = A_1(q,s(q)-t)`. We have `|ã|+|dã| <= Cu`. As `|∂_uA(q,ū)| <= Cū <= Cu` and `u|d²ū/du²| = |2uμ'+u²μ''| <= C/j`,

    ∂_u²A_1 = ∂_u²A(q,ū)(dū/du)²+∂_uA(q,ū) d²ū/du² >= -C/j,      |∂_u²A_1| <= C.

All other second derivatives of `A_1` are at most `Cu`; so `∂_q²ã+ℓ^{-2}∂_t²ã >= (s'^2+ℓ^{-2})∂_u²A_1-Cu >= -C/j-Cu`. By (4.9) the mean curvature is at least `2c_4-C/j-Cu_1`. We fix `j` such that this is at least `c_4` for all small `u_1`. This also shows that the second fundamental form of `𝒴` is bounded by a constant that does not depend on `u_1`.

*The gate.* For `u >= u_1`, and at the points of `Y` that are not near `Γ`, the wall is a part of `∂B`. For `|u| < u_1` the distance between the wall and the surface `∂B = {a = A}` is at most `Cu_1²`, and the angle between their normals is at most `Cu_1`. For `u < 0` the wall is vertical, i.e. `∂_t` is tangent to it. The set `{-u_1 < u < 0}` will be called the gate.

*The tube of an arm.* Let `E` be of type (E1), with the function `a_K(q,t)`, `0 < t <= l_a`. Let `η: [0,∞) -> [0,l_a)` be a smooth function with `η(t) = t` for `t <= l_a/2`, `0 <= η' <= 1`, `|η''| <= C/l_a`, which has a constant value `η_∞` for `t >= 3l_a/4`; so `η(t) <= t`. Let `𝒯 = {(x,t) : t > 0, x ∈ O_t}`, `O_t = K_{η(t)}`. As `∂_ta_K >= 0`,

    O_t ⊂ O_{t'}  for `t' <= t`,      O_t = K_t  for `0 < t <= l_a/2`,      O_t = K_{η_∞}  for `t >= 3l_a/4`,                    (4.9b)

and `𝒯` contains `K ∩ {t > 0}`: for `t <= l_a` because `K_t ⊂ K_{η(t)}`, and for `t >= l_a` because the sections of `K` are contained in `K_{l_a}`. The wall is given by `ã(q,t) = a_K(q,η(t))`, whose first two derivatives are at most `Cε_*`. So by (4.8) and (4.9) its mean curvature is at least `c_4`, if the constant `ε_*` is small enough, and then also the curvature of `∂K_{η_∞}` is positive. The distance between the wall and `∂B = {a = a_K(q,t)}` is at most `Cε_*` for `0 < t < l_a`, and it is zero for `t <= l_a/2`. (Two further conditions on `ε_*` follow below; all of them depend only on `O`, `k` and `l_a`.)
For an arm we put `s = l_a/4` (a constant), `u = s-t` and `u_* = l_a/8`. So for `|u| <= u_*` the wall is a part of `∂B`.

*The last cross-section.* For every end, `O_t` is a fixed convex disc `Q` for large `t`, whose boundary has positive curvature. We have `Q = Ō` for round ends, and `Q = K_{η_∞} ⊂ Ō` for arms.

**Slow tubes.** In the middle part of the handle the cross-section has to change from the last cross-section of `E_1` to the one of `E_2`. In general neither of these discs fits into the other one, so `t` does not have property (P) there. But a change of the cross-section is possible, if its area increases and if it is slow.

Let `O^θ`, `θ ∈ R`, be compact convex discs in `R^2` which depend smoothly on `θ`, whose boundaries have positive curvature, and which do not depend on `θ` for `θ <= 0` and for `θ >= 1`. Let `v = v(θ,q)`, `q ∈ ∂O^θ`, be the velocity of `∂O^θ` in the direction of its outer normal (the derivative of the support function with respect to `θ`). Suppose that for some `θ_0 ∈ (0,1/4)`

    v >= 0  for `θ <= 2θ_0` and for `θ >= 1-2θ_0`,      d|O^θ|/dθ > 0  for `θ_0 <= θ <= 1-θ_0`.                    (4.10)

For `0 < α < 1` we use the tube `{(x,t) ∈ R^3 : x ∈ O^{αt}}`. Let `N^α ⊂ R^3 × R` be the hypersurface of Lemma 4.9 for its closed `δ_1`-neighbourhood, with an edge profile `ϑ` that does not depend on `α` (the tube is not compact, but outside of `{0 <= αt <= 1}` it is a cylinder; so the lemma applies, with the same constants for all small `α`). As before we write `t` for `t∘ξ`.

**Lemma 4.12.** *If `δ+δ_1` is small enough, depending on the discs `O^θ`, and if then `α` is small enough, there is a smooth function `𝔠: N^α -> R` with property (P) and without critical points, such that `|𝔠-t| <= 1`, and `𝔠 = t` where `αt <= θ_0` and where `αt >= 1-θ_0`. `𝔠` is strictly increasing along the curves on which `t` increases and the other coordinates `p` in (4.10a) are constant.*

*Proof.* Let `Σ_θ ⊂ R^2 × R` be the closed surface that consists of two copies of the closed `δ_1`-neighbourhood of `O^θ` and of an edge with the profile `ϑ`, such that `Σ_θ × R` is the hypersurface of Lemma 4.9 for the cylinder over this disc. Let `A_θ` be the second fundamental form of `Σ_θ`, with the sign as in Lemma 4.9; so `tr A_θ >= 0`. Let

    P_θ = v sin ϑ tr A_θ,      avg P_θ = |Σ_θ|^{-1}∫_{Σ_θ}P_θ,

where `v` is extended to the edge constantly along the normals of `∂O^θ` (on the faces `A_θ = 0`, and we put `P_θ = 0`).
*For small `δ+δ_1` we have `avg P_θ > 0` for `θ_0 <= θ <= 1-θ_0`.* If `θ` changes, the surfaces `Σ_θ` move with the normal velocity `v sin ϑ`. So `∫P_θ = d|Σ_θ|/dθ` by the first variation of area. With `ϱ(s)` as in the proof of Lemma 4.9 and Steiner's formula for the parallel curves of convex curves, `|Σ_θ| = 2|O^θ|+(2δ_1+δ)|∂O^θ|+const`. Hence

    ∫_{Σ_θ}P_θ = 2 d|O^θ|/dθ+(2δ_1+δ) d|∂O^θ|/dθ,

and the claim follows from (4.10) by compactness. From now on `δ` and `δ_1` are fixed.
Let `Y_θ: S^2 -> Σ_θ` be diffeomorphisms that depend smoothly on `θ`, and do not depend on `θ` for `θ <= 0` and for `θ >= 1`. Let `w_θ` be the function on `S^2` with mean value zero (with respect to the metric of `Σ_θ`) and

    Δ_{Σ_θ}w_θ = avg P_θ-P_θ.

It depends smoothly on `θ`; for `θ <= 0` and `θ >= 1` it vanishes, since `v = 0`.
For small `α` the part of `N^α` over the height `t` is close to `Σ_{αt}`, and there is a diffeomorphism

    S^2 × R -> N^α,   (p,t) ↦ a point over the height `t`,   which differs from `(p,t) ↦ (Y_{αt}(p),t)` by `O(α)`.                    (4.10a)

More precisely: if we fix `θ` and put `t = θ/α+t'`, then `N^α` near this height is the hypersurface for the tube `{(x,t') : x ∈ O^{θ+αt'}}`, which depends smoothly on `(θ,α)`, up to `α = 0`; so for `|t'| <= 2` its metric and its second fundamental form, written in the coordinates `(p,t')`, differ from those of `Σ_θ × R` by `O(α)` with all derivatives, uniformly in `θ`.
Let `χ_0: R -> [0,1]` be a smooth function with `χ_0(θ) = 0` for `θ <= θ_0` and for `θ >= 1-θ_0`, and `χ_0(θ) = 1` for `3θ_0/2 <= θ <= 1-3θ_0/2`. For `c ∈ R` and `θ = αc` let

    ψ_c(p,t) = t+αχ_0(θ)w_θ(p),      Λ_c = {ψ_c = c} = {t = c-αχ_0(αc)w_{αc}(p)}.

*For small `α` we have `tr_ΠHess ψ_c >= 0` at the points of `Λ_c`, for `Π = ker dψ_c = TΛ_c`.* On `Λ_c` we have `|t-c| <= Cα`. The metric of the tube is flat, so `D²t = 0`, and by (4.5) `Hess t = -ν_0(t)A`. The outer normal of the tube at the height `t` is `(n,-αv)/(1+α²v²)^{1/2}` with `v = v(αt,·)`. So `-ν_0(t) = α sin ϑ v (1+O(α²))`. The plane `Π` differs from the tangent plane of `Σ_θ` by `O(α)`. Hence

    tr_ΠHess ψ_c = α[ P^Π+χ_0(θ)(avg P_θ-P_θ+O(α)) ],      P^Π := -α^{-1}ν_0(t)tr_ΠA = P_θ+O(α).

If `χ_0(θ) = 1`, this is `α(avg P_θ+O(α)) > 0`. If `χ_0(θ) < 1`, then `θ < 3θ_0/2` or `θ > 1-3θ_0/2`; so `v >= 0` at the height `t`, if `α` is small, and `P^Π >= 0`, because `tr_ΠA >= 0` by Lemma 4.9. So `P^Π >= χ_0(θ)P^Π = χ_0(θ)(P_θ+O(α))`, and `tr_ΠHess ψ_c >= αχ_0(θ)(avg P_θ-Cα)`. This is `0` if `χ_0(θ) = 0`; otherwise `θ_0 < θ < 1-θ_0`, and it is nonnegative for small `α`.
*The function `𝔠`.* For fixed `p` the function `c ↦ c-αχ_0(αc)w_{αc}(p)` has a derivative `1+O(α²) >= 1/2`. So for every point `(p,t)` there is exactly one `c = 𝔠(p,t)` with `(p,t) ∈ Λ_c`; `𝔠` is smooth, `∂_t𝔠 > 0`, `|𝔠-t| <= Cα <= 1`, and `𝔠 = t` where `χ_0(αt) = 0`. Near a point `y ∈ Λ_c` the two functions `𝔠-c` and `ψ_c-c` vanish exactly on `Λ_c`, and their derivatives with respect to `t` are positive; so `𝔠-c = ϖ(ψ_c-c)` with a smooth function `ϖ > 0`. Hence `Hess 𝔠 = ϖ Hess ψ_c` on `T_yΛ_c`, and `tr_ΠHess 𝔠 >= 0` for `Π = ker d𝔠(y)`. By the second case of Lemma 4.11(ii), `𝔠` has property (P). ∎

*A suitable family.* Let `Q_1`, `Q_2` be compact convex discs in `R^2` whose boundaries are smooth with positive curvature, and `|Q_1| < |Q_2|`. *There is a family `O^θ` as above with `O^θ = Q_1` for `θ <= 0` and `O^θ = Q_2` for `θ >= 1`.* Let `x_1`, `x_2` be interior points of `Q_1`, `Q_2`, let `h_1, h_2 > 0` be the support functions of the translated discs `Q_1-x_1`, `Q_2-x_2`, and let `Q^σ`, `0 <= σ <= 1`, be the convex disc with the support function `(1-σ)h_1+σh_2`; its boundary has the radius of curvature `(1-σ)(h_1''+h_1)+σ(h_2''+h_2) > 0`. Let `σ(θ)` be a smooth function with values in `[0,1]`, `σ = 0` for `θ <= 1/3` and `σ = 1` for `θ >= 2/3`, and let `𝖺(θ)` be a smooth function with `𝖺 = |Q_1|` for `θ <= 0`, `𝖺 = |Q_2|` for `θ >= 1`, and `𝖺' > 0` on `(0,1)`. Let `x(θ)` be a smooth curve in `R^2` with `x = x_1` for `θ <= 1/3` and `x = x_2` for `θ >= 2/3`. Then the discs

    O^θ = x(θ)+(𝖺(θ)/|Q^{σ(θ)}|)^{1/2} Q^{σ(θ)}

have the area `𝖺(θ)`. For `θ <= 1/3` and for `θ >= 2/3` they are obtained from `Q_1` or from `Q_2` by a dilation with the centre `x_1` or `x_2` and a nondecreasing factor; so `v >= 0` there, and (4.10) holds with `θ_0 = 1/6`.

**The solid torus `T_0`.** Let `𝒯_1`, `𝒯_2` be the tubes of `E_1`, `E_2`, and `Q_1`, `Q_2` their last cross-sections. By exchanging the ends we achieve that `|Q_1| <= |Q_2|` (`|·|` = area). Objects that belong to `E_i` get the index `i`; the coordinate `t` of `E_i` is denoted by `t_i`; `l` and `q_0` are the same for both ends. If `E_1` is a round end, we fix the parameter `u_1` for `𝒯_1`. For `𝒯_2` it is a small parameter, which will be chosen later (also if `E_2` is an arm). We write `s, q, u, u_*, A` for the objects of `E_2`, and `Γ_2` for the contact curve, or for the curve `{t_2 = s}` on `∂K_2`, if `E_2` is an arm.
For `𝒯_2` we make a small change. Let `0 < ε_1 <= u_1³`, let `χ_1` be a smooth nondecreasing function with `χ_1(u) = 0` for `u <= 0` and `χ_1(u) = 1` for `u >= 1`, and let us subtract `ε_1(1-χ_1(u/u_1))` from the function `ã` that describes the wall. So nothing is changed for `u >= u_1`; for `0 < u < u_1` the tube becomes a little thicker; and for `u <= 0` the wall is moved outwards by `ε_1` along the normals of `∂O`. The first two derivatives of `ã` change by at most `Cu_1`. So the tube still contains `K_2 ∩ {t_2 > 0}`, its wall has positive mean curvature, `t` has no critical points on the wall, the statements about the gate remain true (for an arm the wall need not be vertical for `u < 0`, but its cross-sections do not grow with `t_2`), and now `|Q_1| < |Q_2|`, where `Q_2` denotes the new last cross-section. Hence there is a family `O^θ` as above that connects `Q_1` with `Q_2`.
Let `t_5` and `t_6` be numbers such that `E_1` contains no points with `t_1 >= t_5-1`, `E_2` contains no points with `t_2 >= t_6-1`, and such that for these values of `t_1` and `t_2` the cross-sections of `𝒯_1` and `𝒯_2` are `Q_1` and `Q_2`, and `ℓ_1 = 1`, `ℓ_2 = 1`. For `0 < α < 1` let `L = t_5+1/α+t_6`, and let

    𝖧_0 = {(x,t) : 0 < t < L, x ∈ O_t}   with the metric   |dx|²+ℓ(x,t)²dt²

be the following tube, the *handle*. For `t <= t_5` it is `𝒯_1`, with `t = t_1`. For `t_5 <= t <= L-t_6` we put `O_t = O^{α(t-t_5)}` and `ℓ = 1`. For `t >= L-t_6` it is `𝒯_2`, with `t = L-t_2`. These parts fit together smoothly, and in all of them `(x,t)` is positively oriented, by the choice of the charts of `E_1` and `E_2`.
We remove from `B̄` the points of `E_1` with `t_1 >= l` and the points of `E_2` with `t_2 >= l`. By (4.9a) and (4.9b) the rest coincides with `𝖧_0` where `0 < t < l` and where `L-l < t < L`. We glue the rest and `𝖧_0` along these sets, and obtain a compact oriented flat manifold `T_0` with smooth boundary. As `𝒯_i` contains `K_i ∩ {t_i > 0}`, we have `B̄ ⊂ T_0`. The part `T_m = T_0 \ 𝖧_0` belongs to `B̄`. The mean curvature of `∂T_0` is positive: `∂T_0` consists of parts of `∂B` and of the wall of `𝖧_0`, which is the wall of `𝒯_1` or of `𝒯_2`, or a wall `{x ∈ ∂O^{α(t-t_5)}}`, whose mean curvature differs by `O(α)` from the curvature of `∂O^θ`.
Let `T^+` be a slightly larger flat manifold, which contains the closed `δ_*`-neighbourhood of `T_0`, and for `0 < δ_1 < δ_*/2` let `T ⊂ T^+` be the closed `δ_1`-neighbourhood of `T_0`. So `B̄` lies in the interior of `T`. Let `N_0` be the hypersurface of Lemma 4.9 for `T`, with `δ < δ_*/2`; so `ξ: N_0 -> T^+`. If `u_1, ε_1` are fixed, the number `δ_*` and the bounds for `δ` and for the profile `ϑ` can be chosen independent of `α`, because for small `α` the mean curvature of `∂T` is bounded from below by a positive constant, and its second fundamental form is bounded, both independent of `α` and `δ_1`. This is (Z0).
The coordinates `(x,t)` are also used in the neighbourhood of `𝖧_0` in `T^+`. We say that a subset of `N_0` lies *over* a subset of `T^+` if `ξ` maps it there, and we write `t` for `t∘ξ`, and similarly for other functions.

**The body near its boundary.** We choose functions that do not depend on the parameters `u_1, ε_1, α, δ, δ_1`. This is possible because near `B̄` the manifold `T^+` does not depend on them.
*`S^2 ∩ E_i` is an open disc, and its points with `t_i >= l` form a closed disc.* For `D = B̄ ∩ {t_i = l}` is a properly embedded disc in the ball `B̄`. The set `E_i ∩ {t_i > l}` is open in `B̄`; it is closed in `B̄ \ D`, because `K_i` is compact; and it is connected, because `E_i` is connected and `E_i ∩ {t_i > l}` is connected near `D`. So it is one of the two components of `B̄ \ D`, whose closures are balls. This holds also for all smaller values of `l`, and the claim follows. Let `Δ_1` be the closed disc `{t_1 >= l}` in `S^2 ∩ E_1`, and let `Δ_2` be the closed disc in `S^2 ∩ E_2` that is bounded by the curve `{u = -u_*/2}`. So `𝒜 = S^2 \ (Δ_1 ∪ Δ_2)` is an open annulus. Near its one end, on `{0 < t < l}`, the function `t` has no critical points on `𝒜`; near the other end, on `{-u_*/2 < u < u_*}`, this holds for `u`. Hence there is a smooth function `φ: 𝒜 -> R` without critical points such that

    φ = u  where `-u_*/2 < u < u_*`,      φ = t+c_1  where `0 < t < l`,                    (4.10b)

with a constant `c_1 >= u_*`. We have `φ >= u_*` on the rest of `𝒜`, since a function without critical points has its minimum on the boundary.
In a neighbourhood of a compact part of `𝒜` in `T^+` let `π_B` be the projection to the nearest point of `∂B`, let `ρ_B` be the distance to `∂B`, taken positive in `B` and negative outside, and let

    φ̂ = φ∘π_B+ρ_B.

(If we need these functions only for `u > -u_*/4` and for `t < 15l/16`, there is a `d_1 > 0` such that they are smooth in the `2d_1`-neighbourhood of `𝒜`.) Let `N_B = -∇ρ_B`; on `∂B` this is the outer normal. `∇(φ∘π_B)` is orthogonal to `N_B`, and `|∇(φ∘π_B)| >= 2c_3` with a constant `c_3 > 0`. Let `C_3 >= 1` be a bound for `φ̂` and its first and second derivatives.

*The surface `∂T` near `𝒜`.* The curves `{t = 7l/8}` and `{u = 0}` divide `∂T` into two annuli. One of them is close to `𝒜`; the other one belongs to the wall of the handle. We extend the function `u` from the part `{|u| < u_*}` of `∂T` near `Γ_2` to all of `∂T`: on the rest of the first annulus let `u = u_*`, and on the rest of the second one let `u = -u_*`. (So `u` is continuous, except on the curve `{t = 7l/8}`.) Let `𝒲 ⊂ ∂T` be the union of the first annulus and of the gate `{-u_1 < u <= 0}`.
There are constants `H_0, d_1 > 0` and `C_1, C_5`, which do not depend on `u_1, ε_1, α, δ, δ_1`, such that the following holds if these parameters are small. On `𝒲` the shape operator `S` of `∂T` with respect to the outer normal `n` satisfies `|S| <= C_1` and `tr S >= H_0`; the distance from a point of `𝒲` to `∂B` is at most `C_5(u_1²+δ_1)`; and the points `q-dn(q)`, `q ∈ 𝒲`, `|d| < d_1`, form a neighbourhood of `𝒲` with the normal coordinates `(q,d)`, in which `π_B` and `ρ_B` are smooth. (For `u_1, ε_1, δ_1 -> 0` the surfaces `𝒲` converge in `C^1` to a fixed surface of class `C^{1,1}`, and their second fundamental forms are bounded.) We extend `n` and `u` by `n(q-dn(q)) = n(q)` and `u(q-dn(q)) = u(q)`; if the wall is vertical for `u < 0`, this agrees there with the coordinate `u = s(q)-(L-t)`. Then `|n-N_B| <= C_5u_1` in this neighbourhood, after an enlargement of `C_5`: the vectors are equal where the wall of `T_0` is a part of `∂B`. Hence for small `u_1`

    <∇φ̂,n> <= -1/2,      |∇^Tφ̂| >= c_3,                    (4.10c)

where `∇^T` is the component of the gradient orthogonal to `n`. Let `d_1C_1 <= 1/4` and `d_1 <= q_0l/16`; and if `E_1` is an arm, let also `d_1 <= d_5`, where `d_5` is the constant in the definition of `f_5` below, which depends only on the tube of `E_1` and on `l_a`. (So for a point of this neighbourhood and its foot point the values of `t` differ by at most `d_1/q_0 <= l/16`.)
In a neighbourhood of `∂T` in `N_0` we use the coordinate `b`:

    b = -d  on T',      b = δ-s'  on the edge,      b = δ+d  on T,        d = distance to ∂T,

where `s' ∈ [0,δ]` is the parameter of the edge profile, which is denoted by `s` in Lemma 4.9. So `b` increases from the face `T'` over the edge to `T`. Let `𝒰 ⊂ N_0 \ B` be the set of the points with `b > -d_1` whose foot point `q ∈ ∂T` belongs to `𝒲`, and for which `d < d_1` if they belong to `T`. As the points of `T \ B̄` near `𝒲` lie between `∂B` and `∂T`,

    b <= b_1 := δ+C_5(u_1²+δ_1)      on 𝒰,                    (4.10d)

if `C_5` is large enough. We call `𝒰 ∩ T` the *shell*. For points of the edge or of the shell, and for points of `T'` near the edge, `u` denotes the value of `u` at the foot point. We have at the points of `𝒰`

    φ̂ >= u-C_5(|b|+u_1²+δ_1),   and   φ̂ <= u+C_5(|b|+u_1²+δ_1)  if `u < 0`,                    (4.10e)

with a larger constant `C_5`. For if `q` is the foot point of `y`, the distances from `ξ(y)` and from `q` to the point `π_B(ξ(y))` are at most `C(|b|+u_1²+δ_1)`, and `φ` and the coordinate `u` are Lipschitz; and on `𝒜` we have `φ = u` for `-u_*/2 < u < u_*`, and `φ >= u_*` elsewhere.

**The function `ζ_2`.** We put

    (l_-,l_+) = (0,l)  if `E_1` is a round end,      (l_-,l_+) = (3l_a/4,l_a)  if `E_1` is an arm,                    (4.10f)

where `l_a` belongs to `E_1`. For `t > l_-` the cross-sections of `𝒯_1` do not shrink if `t` increases, by (4.9a) and (4.9b). The exit of the level sets of `f` from the body will take place over `{l_- < t < l_+}`.
Let `W ⊂ T^+` be the union of `{0 < t < l_+}`, of `{L-l < t < L}`, and of the points near `T_m` that do not belong to the handle. `F` extends to an isometric immersion `F^+: W -> R^3`. For near the points of `B̄` it extends by continuation, and on `{0 < t < l_+}` and `{L-l < t < L}` it is given by the maps (4.3) for `E_1` and `E_2`; note that two local isometries of a connected flat manifold into `R^3` differ only by a Euclidean motion. So for `L-l < t < L` we have `F^+(x,t) = c(t)+x_1X_1(t)+x_2X_2(t)`, with a curve `c` and a frame `(c',X_1,X_2)` as in the definition of a tube. We put `N = c'`,

    t_m = L-l/2,      ζ_2 = <F^+-c(t_m),N(t_m)>   on `W`.

This is an affine function of `F^+`, and it vanishes for `t = t_m`. As `∂_tF^+ = ℓN`, `ℓ >= q_0` and `|N(t)-N(t_m)| <= l sup|k| <= 1/2`,

    ζ_2(x,t)/(t-t_m) >= q_0/2      for `L-l < t < L`, `t ≠ t_m`.                    (4.10g)

Let `C_2 >= 1` be a bound for `|ζ_2|` on `W` and for the numbers `|t_2|` on `E_2` and near the gate; it does not depend on the parameters.

**The functions `f_1,…,f_5`.** For `J >= 1` let `Z_J: R -> R` be a smooth function with `Z_J(b) = b` for `b <= -δ`, `0 <= Z_J'' <= J`, and `Z_J'' = J` for `b >= 0`. If `b' > 0` and `(2δ+b')J <= 1`, then

    1 <= Z_J' <= 2  and  `-δ <= Z_J(b) <= δ+2max(b,0)`   for `-δ <= b <= δ+b'`.                    (4.10h)

Let `0 < ε, λ < 1` and `J_ε = C_4/ε²`; the constant `C_4 >= 1` (and `C_4' >= 1` for `f_5`) is chosen below. We define

  `f_1 = Z_{J_ε}(b)+ε(φ̂∘ξ+u_1/2)` on `𝒰`;
  `f_2 = λq_0(𝔠-t_m)/4` at the points of `N_0 \ B` over `{t_5-1 < t < L}` which belong to `T'` and satisfy `t < L-l/4`, or belong to the edge and satisfy `u < 0`, or belong to `T`, but not to the part `{u >= 0}` of the shell;
  `f_3 = 16(t-l_-)/(l_+-l_-)-8` at all points of `N_0 \ B` over `{l_- < t < t_5+1}`;
  `f_4 = λζ_2∘ξ` at the points of `T'` over `W \ {L-l < t <= L-3l/4}`.

Here `𝔠` is the function of Lemma 4.12 for the middle part of the handle (with `t-t_5` in the role of `t`, and `t_5` added), and `𝔠 = t` outside of the middle part.

*If `E_1` is an arm,* we need one more function. Let `O, k, a_K, η, l_a` belong to `E_1`. Near the wall of `𝒯_1` over `{0 < t < l_a}` let

    φ_5(q-a n(q),t) = t-l/2+a-a_K(q,η(t)).

So on the wall of `T_0` we have `φ_5 = t-l/2`. Let `𝒲_5` be the part of `∂T` over `{0 < t < l_a}`. If `ε_*` and `δ_1` are small, the shape operator of `𝒲_5` is bounded and its trace is at least `c_4/2`; and in the part over `{0 < t < l_a}` of a neighbourhood `{|d| < d_5}` of `𝒲_5` with normal coordinates `(q,d)`, `d_5|S| <= 1/4`, `φ_5` and its first two derivatives are bounded, `<∇φ_5,n> <= -1/2`, and `|∇^Tφ_5|` is bounded from below by a positive constant: for `ε_* = 0` we have `𝒲_5 ⊂ ∂O × R` up to the shift by `δ_1`, `n = -∇a`, and `∇^Tφ_5 = ∇t`. All bounds and `d_5` depend only on `O, k, l_a`. Let `𝒰_5 ⊂ N_0 \ B` be defined like `𝒰`, with `𝒲_5, d_5` in place of `𝒲, d_1`, but let only the points over `{0 < t < l_a}` belong to it (`t` is not constant along the normals of a tapering wall). The distance between `∂T` and `∂B` over `{0 < t < l_a}` is at most `C_6(ε_*+δ_1)`; so

    b <= δ+C_6(ε_*+δ_1)   on `𝒰_5`.                    (4.10i)

For a small number `ε_5 > 0` and `J_5 = C_4'/ε_5²` let

  `f_5 = Z_{J_5}(b)+ε_5φ_5∘ξ` on `𝒰_5`.

**Lemma 4.13.** *(i) Let `𝒲'` be an open part of `∂T`, let `d', H', c' > 0` and `C' >= 1`, and suppose that on `𝒲'` we have `|S| <= C'`, `d'|S| <= 1/4` and `tr S >= H'`, and that `(q,d)`, `q ∈ 𝒲'`, `|d| < d'`, are normal coordinates near `𝒲'`. Let `φ'` be a smooth function on an open set of these points of `T^+` with `|Dφ'|, |D²φ'| <= C'`, `<∇φ',n> <= 0` and `|∇^Tφ'| >= c'`. There are constants `ε' > 0` and `C'_4`, which depend only on `H', C', c'`, such that for `0 < ε <= ε'`, `J = C'_4/ε²`, `(2δ+b')J <= 1` and `δ, b' < d'/2` the function `Z_J(b)+εφ'∘ξ` has property (P) at the points of `N_0` with foot point in `𝒲'` and `-d' < b <= δ+b'`, where it is defined.*
*(ii) If `δ+δ_1` is small, depending on the discs `O^θ`, and then `α` is small, the functions `f_2`, `f_3`, `f_4` have property (P).*

*Proof.* (i) Let `f = Z_J(b)+εφ'∘ξ`. In the coordinates `(q,b)` we have `g_0 = db²+γ_b` with metrics `γ_b` on `𝒲'`, and `Hess b = γ_b(S_b·,·)` with

    S_b = S(1-dS)^{-1}  on T',      S_b = -cos ϑ S(1+ϱS)^{-1}  on the edge,      S_b = -S(1-dS)^{-1}  on T.

So `|S_b| <= 2C'`. For `b <= 0` we have `tr S_b = Σκ_i/(1-dκ_i) >= Σκ_i >= H'`, where the `κ_i` are the eigenvalues of `S`. Let `φ'` stand for `φ'∘ξ`, let `P = ε|∇^Tφ'|`, `v = ∇^Tφ'/|∇^Tφ'|`, let `v^⊥` be a unit vector orthogonal to `v` and `∂_b`, and let `X = Z_J'+ε∂_bφ'`. Then `∇f = X∂_b+Pv`, and `Π = ker df` has the orthonormal basis `v^⊥`, `(X²+P²)^{-1/2}(Xv-P∂_b)`. With `Hess f = Z_J' Hess b+Z_J'' db²+ε Hess φ'` and (4.5) we get

    tr_ΠHess f = Z_J'[ tr S_b - P²<S_bv,v>/(X²+P²) ] + Z_J''P²/(X²+P²) + ε Σ_{e}D²φ'(dξ(e),dξ(e)) - ε ν_0(φ')tr_ΠA,                    (4.10j)

where `e` runs through this basis of `Π`. The last term is `0` on the faces. On the edge it is nonnegative, since `ν_0(φ') = sin ϑ <∇φ',n> <= 0` and `tr_ΠA >= 0`. The third term is at least `-2εC'`. We have `εc' <= P <= εC'`; and `1/2 <= X <= 3`, if `εC' <= 1/2`.
For `b <= 0` the first term is at least `H'-16ε²C'^3`, and the second one is nonnegative; so (4.10j) is positive for small `ε`. For `b >= 0` we have `Z_J'' = J`; so the second term is at least `Jε²c'^2/10 = C'_4c'^2/10`, and all others are bounded from below by a constant that depends only on `C'`. So (4.10j) is positive, if `C'_4` is large enough. As `X ≠ 0`, `df ≠ 0`, and Lemma 4.11(ii) applies.

(ii) `f_4`: On `T'` we have `A = 0`, and `D²ζ_2 = 0`; so `Hess f_4 = 0`, and Lemma 4.11(ii) applies.
`f_2` and `f_3`: In the middle part of the handle this is Lemma 4.12 for `f_2`. Elsewhere we show that `t∘ξ` satisfies the second condition in Lemma 4.11(ii). The leaves `{t = const}` of the handle are flat and totally geodesic, since the metric is `|dx|²+ℓ²dt²`; so `D²t(v,v) = 0` for all vectors `v` tangent to a leaf. On the faces `A = 0`. On those parts of the edge where `f_3`, or `f_2 = λq_0(t-t_m)/4`, is defined, we have `<∂_t,n> <= 0`. For on the corresponding parts of the wall of `𝖧_0` the discs `O_t` do not shrink if `t` increases: for `l_- < t <= t_5` by (4.9a) and (4.9b); in the parts `{θ <= θ_0}` and `{θ >= 1-θ_0}` of the middle part, `θ = α(t-t_5)`, by (4.10); and for `t >= L-t_6`, `u < 0`, because the wall is vertical for a round end `E_2`, and because the cross-sections of the tube of an arm do not grow with `t_2 = L-t`. Along a normal of `∂T_0` the sign of `<∂_t,n>` does not change, since the derivative of `<N,n>`, where `N = ∂_t/ℓ` is the unit normal of the leaves, is a multiple of `<N,n>` (`n` is parallel along the normal, and the derivative of `N` in the direction of the leaves is zero). So `ν_0(t) <= 0`. If `Π` is the kernel of `d(t∘ξ)` at a point of the edge, then `dξ(Π)` is tangent to a leaf, and (4.5) gives `tr_ΠHess(t∘ξ) = -ν_0(t)tr_ΠA >= 0`. Finally `d(t∘ξ) ≠ 0`; on the edge this holds because `t` has no critical points on the walls `{x ∈ ∂O_t}`, hence none on the parallel surfaces, if `δ, δ_1` are small. ∎

**The choice of the parameters.** *If `E_1` is an arm,* we first choose `ε_5 <= 1/8` so small that Lemma 4.13(i) applies to `𝒲' = 𝒲_5` and `φ' = φ_5`, with the constant `C_4'` in `J_5`, and that `ε_5(|φ_5|+1) <= min(d_5,1)/8` and `ε_5|∇φ_5| <= 1/4` on `𝒰_5`. This `ε_5` depends only on `O, k, l_a`; and we require from the constant `ε_*` in the definition of an arm that `C_6ε_*J_5 <= 1/4` and `C_6ε_* < d_5/4`. This is the last condition on `ε_*`.
Then we choose `C_4` and `ε` such that Lemma 4.13(i) applies to `𝒲' = 𝒲` and `φ' = φ̂+u_1/2`, and such that `ε(C_3+C_5+1) <= min(d_1/8, 1/4)`, and `ε(C_3+1) <= ε_5l/32` if `E_1` is an arm. Then we choose `u_1 <= u_*/2` so small that everything above holds, that `C_5u_1²J_ε <= 1/4`, and that `C_5u_1 <= ε/128`; then `ε_1`, and the discs `O^θ`. We put

    λ = εu_1/(16C_2).

Next we choose `δ` and `δ_1`, so small that Lemmas 4.9, 4.12 and 4.13 apply (the last two for all small `α`), that `(2δ+C_5δ_1)J_ε <= 1/2`, `C_5(δ+δ_1) <= εu_1/128`, and, if `E_1` is an arm, that `(2δ+C_6δ_1)J_5 <= 1/2` and that (7) below holds. At last we choose `α`, so small that Lemmas 4.12 and 4.13 apply, and that `θ_0q_0/(4α) > C_2`. So (4.10h) can be used for `J = J_ε`, `b' = C_5(u_1²+δ_1)` and for `J = J_5`, `b' = C_6(ε_*+δ_1)`; and for `0 <= b <= b_1` we have `Z_{J_ε}(b) <= δ+2b_1 <= εu_1/16`. Let `l_c = l_+-(l_+-l_-)/4`. We claim:

  (1) *Near the edge the function `f_1` is large, except in the gate:* where `b >= -δ` and `u >= -u_1/8`, we have `f_1 >= εu_1/8`.
  (2) *At the end of the gate `f_1` is small:* where `-u_1 < u <= -3u_1/4`, we have `f_1 <= -εu_1/8`.
  (3) *`f_1` is small at some distance from `∂T'`:* where `-d_1 < b <= -d_1/2`, we have `f_1 <= -d_1/4 < -εu_1/8`.
  (4) `|f_4| <= εu_1/16`, and `|f_2| <= εu_1/16` where `t > L-C_2`. In particular this holds for `f_2` at the points of `𝒰`.
  (5) *The exit:* `f_3 <= -4` for `t` close to `l_-`, and `f_3 >= 4` for `t >= l_c`; `f_1, f_4, f_5 <= 1`, `f_4 >= -1`, and `f_1, f_5 >= -1` where `b >= -δ`.
  (6) *The crossing of `f_2` and `f_4`:* on `T'`, `f_4 < f_2` for `L-3l/4 < t < t_m`, and `f_4 > f_2` for `t_m < t < L-l/4`.
  (7) *The function `f_5`, if `E_1` is an arm:* for `0 < t <= l/4` we have `f_5 < 0` where `b >= -δ`, and `f_5 < -εu_1/16` on `T'`. For `3l/4 <= t < l_+` we have `f_5 >= ε_5l/8 > εu_1/16` where `b >= -δ`; and `f_5 > f_1` at the points of `𝒰 ∩ 𝒰_5` with `3l/4 <= t < l`. Where `-d_5 < b <= -d_5/2`, we have `f_5 <= -d_5/4 < -εu_1/16`.

*Proof.* (1) By (4.10e), `f_1 >= -δ+ε(u-C_5(b_1+u_1²+δ_1)+u_1/2)`, and `u+u_1/2 >= 3u_1/8`. The other terms are at most `εu_1/4` in absolute value, because `C_5b_1`, `C_5u_1²` and `C_5δ_1` are small compared with `u_1`.
(2) By (4.10e), `f_1 <= Z_{J_ε}(b)+ε(-u_1/4+C_5(|b|+u_1²+δ_1))`. For `b >= 0` the terms apart from `-εu_1/4` are at most `εu_1/16+εu_1/16`. For `b = -d <= 0` we use `Z_{J_ε}(b)+εC_5|b| <= δ-d+d/4`.
(3) `Z_{J_ε}(b) <= δ-d_1/2` and `ε(C_3+u_1/2) <= d_1/8`.
(4) `|f_4| <= λC_2`. At the points in question `𝔠 = t`, because `θ_0/α > C_2`; and `|t-t_m| <= C_2`, `q_0 <= 1`.
(5) As `J_ε, J_5 >= 64`, (4.10h) gives `Z_{J_ε}(b), Z_{J_5}(b) <= 1/4`; and the other terms are at most `1/4` in absolute value.
(6) For `t > t_m` we have `f_4 >= λq_0(t-t_m)/2 > f_2` by (4.10g), and for `t < t_m` the converse.
(7) On the wall of `T_0` we have `φ_5 = t-l/2`. For `t < l` the wall of `T_0` belongs to `∂B`; so the points of `𝒰_5` with `t < l` and `b >= -δ` have the distance `O(δ+δ_1)` from it, and there `f_5 = ε_5(t-l/2)+O(δ+δ_1)`. For `l <= t < l_+`, `b >= -δ`, we have `φ_5 >= t-l/2-O(δ+δ_1)` and `Z_{J_5}(b) >= -δ`. On `T'` we have `0 <= φ_5-(t-l/2)+O(δ_1) <= C d` with `ε_5C <= 1/4`, and `Z_{J_5}(-d) <= δ-d`; so `f_5 <= -ε_5l/4-d/2+O(δ+δ_1)` for `t <= l/4`. In the comparison with `f_1` the terms `Z_{J_ε}(b)` and `Z_{J_5}(b)` are equal for `b <= -δ`, and for `b >= -δ` they differ by at most `εu_1/16+2δ`; so `f_5-f_1 >= ε_5l/4-ε(C_3+u_1/2)-εu_1/16-O(δ+δ_1) >= ε_5l/8`. The last claim follows from `Z_{J_5}(b) <= δ-d_5/2` and `ε_5|φ_5| <= d_5/8`. ∎

**The function `f`.** Let `t_c = t_5` and `ω = f_3(t_c)-f_2(t_c) > 0`. For a point `y ∈ P_0 = N_0 \ B` which does not lie over `{t = t_c}` let

    f̃(y) = maximum of those of the functions `f_1,…,f_5` that are defined at `y`,

where `f_2` is omitted for `t < t_c`, and `f_3` for `t > t_c`; and let `f = f̃` mod `ω`. Over `{t = t_c}` let `f = f_3(t_c) = f_2(t_c)` mod `ω`.

*At every point at least one of the functions is defined.* On `T'` this is `f_4` over `W \ {L-l < t <= L-3l/4}`, and `f_3` or `f_2` over the rest. At the points of the edge `f_1` is defined if the foot point belongs to `𝒲`; otherwise `7l/8 <= t`, `u < 0`, and `f_5`, `f_3` or `f_2` is defined. Finally let `y ∈ T \ B`. Over `{l_- < t < t_c}` `f_3` is defined. If `E_1` is an arm, `f_5` is defined over `{0 < t < l_a}`, because `B` contains all points of `T` there whose distance to `∂T` is not small. Over `{t_c < t < L}` `f_2` is defined, or `y` belongs to the part `{u >= 0}` of the shell, where `f_1` is defined. Over the rest of `T^+` the set `T_0` coincides with `B̄`; so `y` has at most the distance `δ_1` from `∂T`, and it belongs to the shell.

*`f` is continuous and has property (P).* Near `t = t_c`, `f` is a strictly increasing continuous function of `t`; so (P) holds there by Lemma 4.11(i). Near all other points `f` is a maximum of functions with property (P). For this we have to check that near each point of the boundary of the domain of one of the functions `f_i` another one is defined and larger.
`f_1`: At `b = -d_1` one of the functions `f_2`, `f_4` is defined, and its absolute value is at most `εu_1/16`; see (3) and (4). At the end `u = -u_1` of the gate `f_2` is larger by (2) and (4). Where the foot point has `t = 7l/8`, the point itself has `3l/4 < t < l`; there `f_3` is larger by (5) if `E_1` is a round end, and `f_5` is defined, because `d_1 <= d_5`, and larger by (7) if `E_1` is an arm.
`f_2`: On `T'` its domain ends at `t = L-l/4`, where `f_4` is larger by (6), and at the points of the edge with `u >= 0`, where `f_1` is larger by (1) and (4). On the edge and on `T` it ends at `u = 0`, where `f_1` is larger by (1) and (4).
`f_3`: Its domain ends at `t = l_-`. There `f_3 <= -4`, while on `T'` the function `f_4 >= -1` is defined, and on the edge and on `T \ B` one of the functions `f_1`, `f_5`, which are `>= -1` there.
`f_4`: At `t = l_+`, `f_3` is larger by (5). At `t = L-3l/4`, `f_2` is larger by (6). Now consider the points of `T'` near the edge at which `f_4` is defined. If the foot point has `t >= 7l/8`, then `f_3` is larger by (5), or `f_5` by (7) and (4). At the others `f_1` is defined and `u > 0`, so `f_1` is larger by (1) and (4); for if `t > L-3l/4`, then `u = s(q)-(L-t) > 0`, because `s > l`.
`f_5`: At the lower end of its domain, where `t = 0` for the point or for its foot point, `t` is at most `l/4`; so it is negative on the edge and on the shell, where `f_1 > 0`, and smaller than `f_4` on `T'`, by (7), (1) and (4). At `t = l_+`, `f_3` is larger by (5). At `b = -d_5`, `f_4` is larger by (7) and (4).
All the functions are defined by the same formulas also slightly inside of `B`; this is what we need in (Z1).

*The blocked levels.* If `E_1` is a round end, let `t_0` be slightly larger than the maximum of `s_1`; if `E_1` is an arm, let `15l_a/16 < t_0 < l_a`. Then `t_0 > l_c`, and near `t = t_0` the wall of `T_0` is vertical, `O_t = Q_1`. *`B` contains points with `t = t_0`.* This is clear for an arm. For a round end `K_1` is near the highest point of `Γ_1` the set `{a >= A(q,u)}`, `u = s_1(q)-t`, with `A = O(u²)`; so its interior contains points with `t` slightly larger than `max s_1`. We choose `ϱ_0 > 0` and a nonempty open set `O' ⊂ Q_1` such that, with `I_0 = [t_0-2ϱ_0,t_0+2ϱ_0]`, we have `I_0 ⊂ (l_c,t_c)`, `O_t = Q_1` for `t` near `I_0`, `4ϱ_0 sup|∂_tlog ℓ| <= 1` over `I_0`, and `O' × I_0 ⊂ B`. Over `I_0` the manifold `T` is the product of the closed `δ_1`-neighbourhood of `Q_1` in `R^2` with `I_0`, with the metric `|dx|²+ℓ²dt²`, and the normal of `∂T` is the normal of this disc. So, as in case (a), `N_0` is there `Σ × I_0` with the metric `h+ℓ²dt²`, where `Σ` is the boundary of the plate over this disc. Let `G = f_3`, and let `𝒦` be the interior of the edge of `Σ`. Then (Z3) holds by (4.6).
For (Z2) we show that all values of `f̃` lie between `f_2(t_c)` and `f_3(t_c)`, and that the values in `G(I_0)` are attained only over `I_0`. Over `{l_c <= t < t_c}` we have `f̃ = f_3 >= 4` by (5), and `f_3` is strictly increasing in `t`. Elsewhere `f̃ <= 4 = f_3(l_c)`: `f_1, f_4, f_5 <= 1`, `f_3 <= 4` for `t <= l_c`, and `f_2 <= λq_0(L-t_m+1)/4 <= 1`. For the lower bound note that `𝔠 > t_c` for `t > t_c`, and `f_2(t_c) = -λq_0(t_m-t_c)/4 < -λC_2 = -εu_1/16`, since `t_m-t_c > 1/α`. So `f_2 > f_2(t_c)` for `t > t_c`; and at the points where `f_2` is not defined or omitted, we have `f̃ >= f_4 >= -εu_1/16` or `f̃ >= f_3 >= 4` on `T'`, and `f̃ > 0` on the edge and on `T`, by (1), (5) and (7). As the length of the interval is `ω`, this proves (Z2). So the proof in Section 4.10 applies in case (b).

**Case (c): one end and an elliptic cap.** Let `E` be an end with the cross-section `O`, and let `V` be an elliptic cap with the constants `R, κ, κ'` and with the function `U`, as in 4.7, such that `E ∩ V = ∅` and `|O| < πa_-²`. Let `E_1 = E`, and let `𝒯_1` be its tube. In place of `𝒯_2` we construct a tube that contains `V`. Let `t_V` be the vertical coordinate in `V = {|x| < R, U(x) <= t_V < κR²/2}`.
We have `κ|x|²/2 <= U <= κ'|x|²/2` and `κ|x| <= |∇U| < 1`; hence `κR <= 1`. Let `a = a_- = κ²r_2³/5` with `r_2 = R(κ/(2κ'))^{1/2}`, and for `a < s <= r_2` let

    z(s) = 2(a(s-a))^{1/2},      z'(s) = (a/(s-a))^{1/2},      β = z'(r_2)/r_2.                    (4.10k)

(This is the profile of the paraboloid of Flamm. The surface of revolution has a vertical tangent at `s = a`, and `z''+(z'/s)(1+z'^2) > 0`.) As `a/(r_2-a) = κ²r_2²/(5-κ²r_2²) <= κ²r_2²/4`, we have `β <= κ/2`. Let

    w(x) = U(x) - ∫_{|x|}^{r_2} (z'(s)-βs) ds   for `a <= |x| <= r_2`,      w = U   for `r_2 <= |x| < R`,                    (4.10l)

and let `T_-` be the set of all `(x,t_V)` with `|x| < R` and `t_V < κR²/2`, for which `|x| <= a` or `t_V >= w(x)`. The function `w` is of class `C^{1,1}` near `|x| = r_2`.
As `z'` is decreasing, `z'(s) >= z'(r_2) >= βs` for `s <= r_2`; so `w <= U`, and `V ⊂ T_-`. For `|x| <= r_2` we have `w <= U <= κ'r_2²/2 = κR²/4`; so for `κR²/4 < t_V < κR²/2` the sections of `T_-` and of `V` at the height `t_V` coincide, and their boundary lies in `{r_2 < |x| < R}`.
For `a < |x| < r_2` we have `w = z(|x|)+y+const` with `y = U-β|x|²/2`, `D²y >= κ/2`, `∇y(0) = 0`; so the radial derivative `y_r` is positive, and `w` increases along rays; for `|x| >= r_2` this holds for `U`. So the section of `T_-` at the height `t_V < κR²/2` is `{|x| <= r(x/|x|,t_V)}` with a function `r` that is nondecreasing in `t_V`, and `r = a` for `t_V <= t_3 := min_{|x|=a} w`.
*The mean curvature of the wall of `T_-` is bounded from below by a positive constant.* It is `1/a` where `|x| = a`, and `H` where `|x| > r_2`. Let `a < |x| < r_2` and `P = ∇w`. The mean curvature of the graph of `w`, with respect to the normal that points downwards, is

    (1+|P|²)^{-3/2} [ (1+|P|²)Δw-D²w(P,P) ] = (1+|P|²)^{-3/2} [ tr M+M(P^⊥,P^⊥) ],      M = D²w,

where `P^⊥` is the vector `P` rotated by a right angle. The part `D²y` of `M` contributes at least `κ` to the bracket. The part `D²z(|x|)` has the eigenvalues `z''` (radial direction) and `z'/s`, `s = |x|`; so it contributes

    z''(1+p_θ²)+(z'/s)(1+p_r²),      p_r = z'+y_r,   p_θ = s^{-1}∂_θU.

Here `p_r >= z' > 0`, `z'' = -½a^{1/2}(s-a)^{-3/2}` and `(z'/s)(1+z'^2) = a^{1/2}(s-a)^{-3/2}`. So the contribution is at least `½a^{1/2}(s-a)^{-3/2}(1-p_θ²)`, which is positive, because `|p_θ| <= |∇U| < 1`. For `s -> a` the mean curvature converges to `(1-p_θ²)/(2a) > 0`. This proves the claim.
Near `|x| = a` the wall is given by the equation `|x| = a+(τ_+)²/(4a)`, `τ = t_V-y(x)-const`, `τ_+ = max(τ,0)`; as `y_r > 0`, it can be solved for `|x|`, and `r` is of class `C^{1,1}`. For `κR²/4 < t_V < κR²/2`, `r` is smooth with `∂_tr > 0`.

*A smoothing. For every `ε_* > 0` there is a smooth function `r̃` with `r <= r̃ <= r+ε_*` and `∂_tr̃ >= 0`, whose wall `{|x| = r̃}` has positive mean curvature, such that `r̃ = r` for `t_V >= 3κR²/8`, and such that `r̃` is a constant `a_+ >= a_-` for `t_V <= t_3-ε_*`.* Let `r_ε` be the convolution of `r` with a smooth symmetric kernel on `S^1 × R` whose support is the `ε`-ball; so `|r_ε-r| <= Cε²`. Let `χ(t_V)` be a smooth function with values in `[0,1]`, which is `0` for `t_V >= 3κR²/8` and `1` for `t_V <= 5κR²/16`. We put

    r̃ = (1-χ)r+χ(r_ε+Cε²).

So `r̃ >= r`. For `5κR²/16 <= t_V <= 3κR²/8`, `r̃` converges to `r` in `C^2` for `ε -> 0`; so the claims hold there for small `ε`. For `t_V <= 5κR²/16` we have `∂_tr̃ = (∂_tr)_ε >= 0`. For given values of `r` and `∇r` the mean curvature of the wall is an affine function of `D²r`, whose coefficients depend continuously on `r` and `∇r`. As `r_ε -> r` and `∇r_ε -> ∇r` uniformly, with a rate `O(ε)`, and as `D²r_ε` is an average of values of `D²r` in an `ε`-ball, the mean curvature for `r̃` is bounded from below by a positive constant, up to an error `O(ε)`. For `t_V <= t_3-ε`, `r̃` is the constant `a+Cε²`.

*The construction of `T_0` and `f`.* Now let `t_2 = κR²/2-t_V`, `E_2 = V`, and let `𝒯_2 = {(x,t_2) : t_2 > 0, x ∈ O_{t_2}}` be the tube with the discs `O_{t_2} = {|x| <= r̃(x/|x|,t_V)}` and the metric `|dx|²+dt_2²`. It contains `V`, it coincides with `V` for `t_2 <= κR²/8`, its cross-sections do not grow if `t_2` increases, and for large `t_2` its cross-section is `Q_2 = {|x| <= a_+}`. By a reflection of `R^2` we achieve that its chart reverses the orientation, as for `E_2` in case (b). Let

    s = κR²/16,      u = s-t_2,      u_* = κR²/32,

and let `l <= κR²/32`. With these data the construction of case (b) can be repeated word by word, with the following simplifications and changes. The wall is not changed near the gate: for `|u| <= u_*` it is a part of `∂B`, there is no `ε_1`, and the distance from `𝒲` to `∂B` is `δ_1`. As `|Q_1| <= |O| < πa_-² <= |Q_2|`, there is a family `O^θ` that connects `Q_1` with `Q_2`. `S^2 ∩ V` is an open disc, `u` has no critical points on it for `|u| < u_*`, and `ζ_2 = t-t_m` for `L-κR²/8 < t < L`. The wall is not vertical for `u < 0`; but the discs `O_t` of the handle do not shrink if `t` increases, for all `t >= L-t_6`, and only this was used for `f_2` in the proof of Lemma 4.13. At last, if `f_4` is defined at a point of `T'` near the edge over `{L-l < t < L}`, then `L-t < 3l/4 < s/2`; so `u > 0` at the foot point.
So in both cases we have the objects in (Z0)-(Z3), and the proof of Theorem 6 is complete. ∎

*Example for (c).* Let `V` be a cap of height `0.2` of a round ball of radius `1`; so `U = 1-(1-|x|²)^{1/2}`, and we can take `R² = 0.4`, `κ = 1`, `κ' = 0.6^{-3/2}`. Then `a_- = 0.00566…`. So if `B̄` contains such a cap of a ball of radius `ϱ`, a disjoint end is thin enough for (c) if the area of its cross-section is less than `π(ϱ/177)²`. (The constant in `a_-` is not optimal.)
*Numerical check.* `code/two_ends_check.py` tests, in floating-point arithmetic and with examples: Lemma 4.12 for a tube whose cross-section changes from an ellipse to a slightly larger ellipse with exchanged axes, by the first variation of the area of triangulated leaves (the mean curvature of the leaves of `𝔠`, divided by `α`, lies between `0.136` and `0.167`, close to the value `avg P_θ = 0.151` of the proof, while for the leaves of `t` it lies between `-18.4` and `17.5`); the mean curvature of the wall `𝒴` and formula (4.9) in a curved tube, for a contact curve of variable height; formula (4.10j); (4.10c), the property (P) of `f_1` and the comparisons (1)-(3) near the gate, with explicit parameters; and, for the tube of a slowly tapering arm, the mean curvature of the wall, the property (P) of `f_5` and the comparisons in (7) that do not involve `f_1`. `code/handle_check.py` tests the wall (4.10l) for a cap with `κ'/κ ≈ 12`, and with smoothing for a cap with `κ'/κ ≈ 1.7`, both with cubic terms, and the numbers in the example. The review of this section (`reviews/review24_theorem6_v2.md`) contains further tests with independent code: the complete function `f` on six rotationally symmetric models with all combinations of ends (the maximum structure and (Z2)), and (4.10j) with 60 digits. All this is not a part of the proof.

### 4.12 Small overlaps (Theorem 7)

**Theorem 7.** *Let `F_∘: B̄ -> R^3` be a smooth immersion that is injective on `B`, and let `f_∘ = F_∘|_{S^2}`. Suppose that one of the following two conditions holds.*

*(i) The contact set `Z = {p : f_∘(p) = f_∘(q) for some q ≠ p}` has zero area, and `R^3 \ F_∘(B̄)` is connected.*

*(ii) `F_∘` satisfies the hypothesis (A) of Theorem 2. (This is so if the mean curvature of `f_∘` is positive everywhere.)*

*Then there is a number `ϵ_∘ > 0` with the following property. Let `F: B̄ -> R^3` be a noninjective smooth immersion with `‖F|_{S^2}-f_∘‖_{C^4(S^2)} < ϵ_∘`. Then for every `η > 0` the data `(γ,H)` of `F` have an exterior `(M,g)` with `m_ADM(g) < η` in which no immersed minimal sphere, of any area and index, encloses `∂M`.
Consequently `m_B(γ,H) = 0` in the sense of Section 0, and no exterior of `(γ,H)`, static or not, attains it.*

Here `F` may overlap in the interior. There is no condition on the shape of the body, and no condition on the position or on the number of the overlaps, except that they are small. How small they have to be depends on `F_∘`, and there is no bound that holds for all `F_∘` with (i); see the remark below.

*Example (the first overlap).* Let `F_s`, `0 <= s <= 1`, be immersions of `B̄` with `H > 0`, which depend continuously on `s` in the `C^∞` topology, such that `F_0` is injective and `F_1` is not. Let `s_*` be the infimum of all `s` for which `F_s` is not injective. Then `F_{s_*}` is not injective, because the injective immersions of the compact set `B̄` form an open set. But it is injective on `B`: if `F_{s_*}(y) = F_{s_*}(y')` with `y ≠ y'` in `B`,
then for all `s` close to `s_*` the images under `F_s` of small disjoint balls about `y` and `y'` would intersect, also for some `s < s_*` (`s_* > 0`, because `F_s` is injective for small `s`); this contradicts the choice of `s_*`. So `F_∘ = F_{s_*}` satisfies (ii), and the statement of Theorem 7 holds for all `F_s` with `s` close to `s_*` that are not injective. In other words: with the no-horizon condition of Theorem 6, the target holds for every overlap of bodies with `H > 0` that has just begun.

*Remark (`ϵ_∘` is not uniform; comparison with Theorem 3).* In the example of 3.1 let the finger be so short that its tip just touches the opposite wall, in one point. For every small `ε` (the radius of the tunnel) this body satisfies (i), because the tunnel is open; let `ϵ_∘(ε)` be a number as in Theorem 7 for it. If the finger is longer by `s > 0`, then it overlaps the wall, and by Theorem 3 there is no exterior at all for `ε < ε_0(s)`.
The distance of the two boundary maps in `C^4(S^2)` is at most `Cs`, where `C` does not depend on `ε`: the finger is far from the tunnel, and near the finger we use parametrisations that do not depend on `ε`. So `ϵ_∘(ε) <= Cs` for `ε < ε_0(s)`, and `ϵ_∘(ε) -> 0` for `ε -> 0`. There is no contradiction: in Theorem 7 the body `F_∘` is fixed first, in Theorem 3 the overlap.

As in Theorems 4 and 6, the topology of `M` is free and only single minimal spheres are considered; and as in Theorem 6 only spheres are excluded.

*Idea.* The body `K_∘ = F_∘(B̄)` has at most contacts with itself. So it can be put into the big tube `{|x| <= R} × (R/LZ)`, and the pocket is the double of this tube without the body; no special shape is needed. The function `t` on this pocket has totally geodesic level sets. The data of `F` differ slightly from those of `F_∘`, and two sheets of `∂K_∘` that touch each other have to be separated.
For this we use the thin collar of Section 2 and a conformal factor `1-εφ`. Then the level sets of `t` are in general no longer minimal, and `t` loses the property (P). The loss is of the order `ε`. It is repaired by adding `εA_1v` to `t`, where `v` satisfies `Δv = 1` on the cross-sections: such a function exists on every level that is blocked by the body, because it may have a pole in the body. (Inside the collar the property (P) is lost by an amount that does not become small with the thickness `θ` of the collar, because the second fundamental forms of the parallel surfaces change there by a tensor of order `1`. But the trace of this tensor is small, and a second correction, of the order `θ²` and with second derivatives of order `1`, is enough; see (4.27) and Lemma 4.19.)
At the levels that do not meet the body there is no such function; and near the highest and the lowest point of the body the correction has to be switched off. This is possible, because near these two points the collar is flat and `φ = 0`: there the pocket is exactly the double of the tube without the body, and `f = t`. The mouths are placed at a level just below the highest point.

In 4.12 we treat condition (i). The changes for (ii) are described in 4.13.

**The abstract form of Section 4.10.** Let `F` be not injective, with the data `(γ,H)`. Let `(P,g)` be a smooth compact connected Riemannian 3-manifold with `R(g) >= 0` and with boundary `∂P = S^2`, which induces on `∂P` the metric `γ` and, for the normal that points into `P`, the mean curvature `H`. Let `(Σ,h)`, `I_0 = [t_0-2ϱ_0,t_0+2ϱ_0]`, `ℓ`, `G` and `ω` be as in (Z2), and let `𝖡 ⊂ Σ × I_0` be relatively open. Suppose that the following holds.

(Z1\*) There is a continuous map `f: P -> R/ωZ` with property (P). (As in (Z1) we mean that `(P,g)` and `f` extend slightly beyond `∂P`, with property (P).)

(Z2\*) Let `P'` be the set of all points of `P` at which the value of `f` lies in `G(int I_0)` mod `ω`. (It is open in `P`; so it is a manifold with boundary `P' ∩ ∂P`.) There is an isometric embedding `ι` of `P'` into `Σ × int I_0` with the metric `h+ℓ²dt²`, smooth up to `∂P`, whose image is `(Σ × int I_0) \ 𝖡`; and `f = G(t∘ι)` mod `ω` on `P'`. (We regard `P'` as a subset of `Σ × int I_0`.)

(Z3\*) There are nonempty open sets `O', 𝒦 ⊂ Σ` with `O' × I_0 ⊂ 𝖡`, with `(𝒦 × I_0) ∩ 𝖡̄ = ∅`, and with `R > 0` on `𝒦 × I_0`.

*Then the conclusion of Theorem 6 holds for `F`.* Indeed, the proof in Section 4.10 uses only these properties, with `P` in place of `P_0` and with `𝖡` in place of `B ∩ (Σ × I_0)` (of `I_0` only the interior is needed): the manifold `T` and the embedding of `B̄` into `T` do not occur in it. (The sets `𝖡_1, 𝖡_2` in this proof have nothing to do with `𝖡`.) Only one step needs a remark. There a path in `Σ × {t_0}` leads from a point of `O' × {t_0}` to `a_1`, and it is used that it has a point on `∂M = ∂P` and that it runs in `P` after the last such point.
This is so: let `p'` be the last point of the path in the closure of `𝖡`. As `𝖡` is relatively open, `p' ∉ 𝖡`; so `p' = ι(y)` with `y ∈ P'` by (Z2\*). If `y` were an interior point of `P`, then the image under `ι` of a neighbourhood of `y` would be a neighbourhood of `p'` in `Σ × I_0`, by the invariance of domain, and it does not meet `𝖡`, a contradiction. So `y ∈ ∂P`, and after `p'` the path lies in `P`.

So it is enough to construct such a pocket `P` for every `F` whose boundary values are close to `f_∘`. In the construction it does not matter whether `F` is injective or not.

**Conventions.** Let `F_∘` be as in (i). We may assume that `f_∘` is not injective: otherwise all `f` that are `C^1`-close to `f_∘` are injective, and then `F` is injective (Section 0). `γ_∘, ν_∘, A_∘, H_∘` are the metric, the outer unit normal, the second fundamental form and the mean curvature of `f_∘`, and `K_∘ = F_∘(B̄)`, `D_∘ = F_∘(B)`. As in Section 2, `𝒞` is the set of all `(p,q)` with `p ≠ q`, `f_∘(p) = f_∘(q)`.
Points of `S^2` are denoted by `p`, points of `R^3` or of the tube by `(x,t)`. The thickness parameter of the collar, called `t` in Section 2, is now called `θ`. `C, c` are positive constants that do not depend on the parameters `ε, θ, j` introduced below; constants that may depend on `θ` are denoted by `C(θ)`.
The order of choices is: the direction `∂_t`; `𝒱'' ⋐ 𝒱' ⋐ 𝒱`; `δ_0`; `R, L`; the collar data `α, Y, P, U_*` of Lemma 2.2; `U_1, U_2, U_2'`; `β, q`; `C_9`; the constants `C_2`, `c_2` of Lemma 4.16; `ρ_1`; `φ_2`; the poles `x_i`, the functions `η_i, χ`, and `a_0`; the constant `A_1`; and then `ε`, small depending on all this; `θ`, small depending on `ε`; `j`, large depending on `ε` and `θ`; then the numbers `ρ_5`, `s_6` and the cutoff functions `κ_1, κ_2, κ_6` of Step 5; at last `ϵ_∘`, which may depend on everything. The vector field `P` of Lemma 2.2, which occurs only in Step 1 and in 4.13, has nothing to do with the pocket `P`.

*The direction `∂_t`.* The function `e -> max_{S^2}<f_∘,e>` is convex on `R^3`; so for almost every unit vector `e` it is differentiable at `e` and at `-e`. By Sard's theorem, for almost every `e` both `e` and `-e` are regular values of `ν_∘: S^2 -> S^2`. We fix such an `e` and choose coordinates `(x,t) ∈ R^2 × R` of `R^3` with `e = ∂_t`. Let `t_-` and `t_+` be the minimum and the maximum of `t` on `K_∘`.
*There is exactly one point `p_+ ∈ S^2` with `t(f_∘(p_+)) = t_+`; it does not belong to `Z`, and `A_∘(p_+)` is positive definite. The same holds for `t_-` and a point `p_-`.* Indeed, at every such point `ν_∘ = ∂_t`, and `A_∘ >= 0` because `K_∘` lies in `{t <= t_+}`; as `∂_t` is a regular value of `ν_∘`, `det A_∘ ≠ 0`. By differentiability all these points have the same image, the gradient of the function above. If there were two of them, they would form a pair in `𝒞`, and their normals would be opposite by Lemma 2.1(ii).

We fix disjoint closed discs `𝒱_+, 𝒱_- ⊂ S^2 \ Z` with `p_± ∈ int 𝒱_±`, so small that `f_∘` is injective near `𝒱 = 𝒱_+ ∪ 𝒱_-`, that `A_∘ > 0` near `𝒱`, and that `f_∘(𝒱_±)` are graphs of functions over round compact discs in `R^2`; so these functions are strictly concave for `𝒱_+` and strictly convex for `𝒱_-`. Let `𝒱'' ⋐ 𝒱' ⋐ 𝒱` be smaller unions of two such discs about `p_+` and `p_-`. As `p_±` are the only extremal points, there is `δ_0 ∈ (0,1)` with

    t_-+4δ_0 < t(f_∘(p)) < t_+-4δ_0      for all p ∈ S^2 \ 𝒱'',                    (4.11)

and with `t < t_+-4δ_0` on `f_∘(𝒱_-)`, `t > t_-+4δ_0` on `f_∘(𝒱_+)`.

*For `t_+-4δ_0 <= c < t_+` the set `K_∘ ∩ {t >= c}` is the cap `{(x,t): c <= t <= u_+(x)}`, where `u_+` is the concave function with the graph `f_∘(𝒱_+)`.* Indeed, by (4.11) and the choice of `δ_0` all points of `f_∘(S^2)` in `{t > c}` lie on this graph. So `{t > c} \ f_∘(S^2)` has two components, the open cap and an unbounded set. As `D_∘ ∩ {t > c}` is open and closed in `{t > c} \ f_∘(S^2)` (Lemma 2.1(i)), bounded and not empty, it is the open cap. The corresponding statement holds for `t_- < c <= t_-+4δ_0`. In particular the horizontal sections of `K_∘` at these heights are compact convex sets.

*The tube.* Choose `R > 1` and `L > t_+-t_-+2` with `K_∘ ⊂ {|x| < R-1} × [t_-,t_+]`, and let `T = {|x| <= R} × (R/LZ)` with the flat product metric. As in case (a) of 4.9 (with `k̃ = 0`) Lemma 4.9 gives the closed manifold `N_0 = Σ × (R/LZ)` with the product metric `g_0 = h+dt²`, where `Σ` is the boundary of a plate with a smoothed edge. Let `𝒦 ⊂ Σ` be the interior of the edge. So `h` has the Gauss curvature `K_h > 0` in `𝒦` and is flat elsewhere, and `R(g_0) = 2K_h`.
We regard `K_∘` and small neighbourhoods of it as subsets of the face `T × {0} ⊂ N_0`.

**Step 1: the collar in the coordinates of its outer face.** We apply 2.2 and 2.3 to `F_∘`, under hypothesis (B) with `k = 0`, `Z_0 = Z`, `𝒩 = ∅`. There is only one difference: the disc that is called `𝒱` in Section 2 is replaced by the union of two closed discs which contain `𝒱_+` and `𝒱_-` in their interiors, and `𝒱^+` by the union of two slightly larger ones, where still `A_∘ > 0`. (These discs need not contain the point `p_*` of Lemma 2.1(v).)
The proof of Lemma 2.2 does not change: there is a bump `β_0` as in this proof, because `H_∘ > 0` near these discs, and the correction of `∇Ψ` is made on each of the discs separately. We obtain `α, Y, P, U_* ⊃ Z`, `c_0, C_0` with `α = 1`, `Y = ν_∘`, `P = 0` near `𝒱` and `Y = 0` near `Ū_*`, the immersions `f_θ = f_∘+θY`, their extensions `F_θ: B̄ -> R^3`, and for `0 < θ <= θ_0` the collar metric

    g^c = θ²α²dσ²+γ_σ(dp+θP dσ, dp+θP dσ)   on S^2 × [0,1] ∋ (p,σ),                    (4.12)

with the properties 1-4 of Lemma 2.3. By Lemma 2.4, `F_θ` is an immersion which is injective on `B`, and `f_θ(p) = f_θ(q)` for `p ≠ q` if and only if `(p,q) ∈ 𝒞`. Let `ν_θ` be the outer unit normal of `f_θ`,

    E_θ(p,r) = f_θ(p)+rν_θ(p),

and let `h_r` be the metric that `E_θ(·,r)` induces on `S^2`. (`h_r` depends on `θ`.) So `E_θ^*δ = dr²+h_r`.

**Lemma 4.14.** *If `θ_0` is small enough, there is a constant `C_1`, and for `0 < θ <= θ_0` there are a smooth function `d_θ > 0` on `S^2`, metrics `h^c_r` on `S^2` which depend smoothly on `r` and are defined at the points `p` with `-d_θ(p) <= r <= 0`, and a diffeomorphism `Π_θ` of the collar `S^2 × [0,1]` onto `{(p,r): p ∈ S^2, -d_θ(p) <= r <= 0}`, such that `g^c = Π_θ^*(dr²+h^c_r)`, `Π_θ(p,1) = (p,0)`, and (with norms taken with respect to `γ_∘`):*

*(a) `θ/3 <= d_θ <= 3θ`, and the first and second derivatives of `d_θ` are bounded by `C_1θ`;*

*(b) `h^c_r = h_r` and `∂_rh^c_r = ∂_rh_r` at `r = 0`; and `h^c_r-γ_∘`, `h_r-γ_∘` and their first and second derivatives with respect to `p` are bounded by `C_1θ`;*

*(c) the tensor `𝖰_r = ½∂_r(h^c_r-h_r)` satisfies `|𝖰_r| <= C_1|r|/θ` and `|tr 𝖰_r| <= C_1θ`; and `|∂_rh^c_r| <= C_1`;*

*(d) near `𝒱` we have `d_θ = θ`, `h^c_r = h_r` and `Π_θ(p,σ) = (p,θ(σ-1))`;*

*(e) the first component of `Π_θ(p,σ)` has at most the distance `C_1θ` from `p`.*

*Proof.* Consider on `S^2 × [0,1]` the equation

    ∂_σs = θP(s)+α(1-θ²|d_ps|²)^{1/2},      s = 0 for σ = 1,                    (4.13)

where `P(s)` is the derivative of `s(·,σ)` in the direction of the vector field `P`, and `|d_ps|` is taken with respect to `γ_σ`. The coefficients depend smoothly on `(p,σ,θ)`, `0 <= θ <= θ_0` (Lemma 2.3), and for `θ = 0` the solution is `s = α(p)(σ-1)` and the characteristics are the lines `p = const`. So for small `θ_0` the method of characteristics gives a solution `s` on `S^2 × [0,1]` that depends smoothly on `(p,σ,θ)`, `0 <= θ <= θ_0`.
The unit normal of the surfaces `{σ = const}` in the metric (4.12) is `n^c = (∂_σ-θP)/(θα)`. So (4.13) means that `r := θs` satisfies `|∇r| = 1`. Hence the integral curves of `∇r = (1-θ²|d_ps|²)^{1/2}n^c+θ∇^{γ_σ}s` are geodesics orthogonal to the face `σ = 1`, and `r` is minus the distance to this face, measured along these curves.
Parametrised by `σ`, they satisfy `dp/dσ = -θP+θ²α(1-θ²|d_ps|²)^{-1/2}∇^{γ_σ}s`. So the end point `p' = p'(p,σ,θ)` on the face of the curve through `(p,σ)` depends smoothly on `(p,σ,θ)`, and `p' = p` for `θ = 0`. Let `Π_θ(p,σ) = (p',θs)`. For small `θ` this is a diffeomorphism onto a set as in the lemma, `d_θ` is `θ` times a function that is smooth in `(p,θ)` and equal to `α` for `θ = 0`, and (a), (e) follow, because `1/2 <= α <= 2`.
In the coordinates `(p',r)` the metric is `dr²+h^c_r`. The metrics `h^c_{θs}` depend smoothly on `(p',s,θ)`, `0 <= θ <= θ_0`; for `θ = 0` they are equal to `γ_∘`, because `γ_σ = γ_∘` for `θ = 0`. So `h^c_r = γ_∘+θ𝗆(p',r/θ,θ)` with a smooth `𝗆`. Since `h_r = γ_∘+O(θ)` for `|r| <= 3θ`, this gives the second part of (b).
The first part of (b) is Lemma 2.3(2), because `½∂_rh^c_r` and `½∂_rh_r` are the second fundamental forms of the surfaces `{r = const}` for the normal `∂_r` in the two metrics.
The tensor `½∂_rh^c_r = ½∂_s𝗆(p',r/θ,θ)` is bounded, and its derivative with respect to `r` is bounded by `C/θ`; for `½∂_rh_r` both are bounded by `C`. As `𝖰_0 = 0`, the first part of (c) follows. Let `A^c_r = ½∂_rh^c_r`, and let `H^c_r` be its trace with respect to `h^c_r`. The Riccati equation and the Gauss equation give

    ∂_rH^c_r = -|A^c_r|²-Ric(∂_r,∂_r) = -½( R(g^c)-2K_{h^c_r}+(H^c_r)²+|A^c_r|² ),                    (4.14)

and the right-hand side is bounded: `|R(g^c)| <= C_0` by Lemma 2.3(4), and `K_{h^c_r}` is bounded by (b). So `H^c_r = H_{f_θ}+O(θ)`. In the same way the trace of `½∂_rh_r` with respect to `h_r` is `H_{f_θ}+O(θ)`. By (b) the traces with respect to `h^c_r`, `h_r` and `γ_∘` differ by `O(θ)`; so `tr 𝖰_r = O(θ)`.
(d) Near `𝒱` we have `α = 1`, `P = 0` and `γ_σ = (f_∘+σθν_∘)^*δ` (proof of Lemma 2.3). So `s = σ-1` and `p' = p`, and `h^c_r` is the metric of the surface `f_∘+(θ+r)ν_∘ = f_θ+rν_θ`. ∎

*The manifold `P_θ` and the metric `ḡ_θ`.* There is `r_0 > 0`, independent of `θ`, such that `E_θ` is injective on `S^2 × (-r_0,0)`, with values in `F_θ(B)` (proof of Lemma 2.5). For `3θ < r_0` let

    𝒮_θ = {E_θ(p,r) : p ∈ S^2, -d_θ(p) <= r < 0},      𝖡_θ = F_θ(B) \ 𝒮_θ,      P_θ = N_0 \ 𝖡_θ.

`𝖡_θ` is an open ball; its closure is a closed ball with smooth boundary in `F_θ(B)`. So `P_θ` is a smooth compact connected manifold with boundary `∂P_θ ≅ S^2`. We call `𝒮_θ` the *shell*, and say that the point `E_θ(p,r)` lies *over* `p`. (A point of `f_∘(Z)` lies over two points `p`; but the points of the shell lie over only one.) Let

    ḡ_θ = g_0+k_θ,      k_θ = (E_θ^{-1})^*(h^c_r-h_r)  on 𝒮_θ,      k_θ = 0  on P_θ \ 𝒮_θ.                    (4.15)

So the shell with the metric `ḡ_θ` is isometric to the collar without its outer face, and `ḡ_θ = g_0` on the rest of `P_θ`. By Lemma 4.14(b), and as in the proof of Lemma 2.5, `k_θ` is of class `C^{1,1}` in the flat coordinates of `T`, and smooth in the shell up to its boundary, with

    |k_θ| <= C(θ)r²,      |∂k_θ| <= C(θ)|r|,      |∂²k_θ| <= C(θ)      on 𝒮_θ.                    (4.16)

(Near a point `f_∘(p) = f_∘(q)`, `(p,q) ∈ 𝒞`, the shell consists of two disjoint parts on the inner sides of the two sheets, and `k_θ` is the sum of two such tensors.) Let `ι_θ: S^2 -> ∂P_θ`, `ι_θ(p) = E_θ(Π_θ(p,0))`. By Lemma 2.3(1), `ι_θ` pulls the metric of `∂P_θ` back to `γ_∘`, and the mean curvature of `∂P_θ` for the normal into `P_θ` to `H_∘`. By Lemma 4.14(d), `ι_θ = f_∘` near `𝒱`.
*We always identify `∂P_θ` with `S^2` by the map `ι_θ`.* (By Lemma 4.14(e) the point `ι_θ(p)` lies over a point that has at most the distance `C_1θ` from `p`, but need not be `p`. Near `𝒱` it is `p`. So the parts of `∂P_θ` over `𝒱, 𝒱', 𝒱''` and over their complements are the same in both senses.)

Let `U_1 ⋐ U_2 ⋐ U_2' ⋐ U_*` be open neighbourhoods of `Z`; `U_*` is disjoint from `𝒱`, because `Y = 0` on `U_*`. By Lemma 2.3(4) and Lemma 4.14(e) we have for small `θ`

    |R(ḡ_θ)| <= C_0 on 𝒮_θ,      R(ḡ_θ) >= c_0 on the shell over U_2',      R(ḡ_θ) = 0 on the shell over 𝒱.                    (4.17)

Outside the shell `R(ḡ_θ) = R(g_0) >= 0`. As `d_θ -> 0` and `f_θ -> f_∘` for `θ -> 0`, (4.11) gives for small `θ`

    t_-+3δ_0 <= t <= t_+-3δ_0      on the shell over S^2 \ 𝒱''.                    (4.18)

For `t_+-3δ_0 < c < t_+` the sets `𝖡_θ` and `D_∘` coincide in `{t > c}`: by (4.18) and since `ι_θ = f_∘` near `𝒱`, their boundaries coincide there, and both are equal to the open cap, by the argument after (4.11).

**Step 2: smoothing.** In this step `θ` is fixed. Let `J_{1/j} >= 0` be a standard mollifier in the flat coordinates of `T`, radially symmetric, with integral `1` and with support in the ball of radius `1/j`. We say that a point `y ∈ P_θ` is `j`-*near* to `p ∈ S^2` if `|y-E_θ(p,r)| <= 1/j` for some `r ∈ [-d_θ(p),0]`. *For large `j`, if `y` is `j`-near to a point of `U_2`, then all points to which `y` is `j`-near belong to `U_2'`.* Otherwise there would be a sequence `j -> ∞` and points
`p ∈ Ū_2`, `p' ∈ S^2 \ U_2'` and `r, r' <= 0` with `E_θ(p,r) = E_θ(p',r')` in the limit. As `p ≠ p'`, we would have `r = r' = 0` and `(p,p') ∈ 𝒞`, so `p' ∈ Z ⊂ U_2`, a contradiction.

**Lemma 4.15.** *For every sufficiently large `j` there is a smooth metric `ḡ_j` on `P_θ` such that*

*(a) `ḡ_j = ḡ_θ` near `∂P_θ`; `ḡ_j = g_0` at all points of `P_θ` that are not `j`-near to any point of `S^2`, and at all points that lie over `𝒱'` or are `j`-near to a point of `𝒱'`;*

*(b) for `j -> ∞`, `ḡ_j -> ḡ_θ` uniformly together with the first derivatives;*

*(c) `R(ḡ_j) >= -C_0-1` at all points that are `j`-near to a point of `S^2`, and `R(ḡ_j) >= 0` at all points that are `j`-near to a point of `U_2`. Near the part of `∂P_θ` over `U_2` we have `R(ḡ_j) >= c_0`.*

*Proof.* Let `4r_1 = min d_θ`, and let `ξ` be the function on `P_θ` with `ξ = 1` outside of the shell and `ξ = ξ(r)` in the shell, where `ξ(r) = 1` for `r >= -r_1`, `ξ(r) = 0` for `r <= -2r_1` and `0 <= ξ <= 1`. Let

    ḡ_j = g_0+(1-ξ)k_θ+ξ k^j,      k^j = k_θ * J_{1/j}.

For large `j`, `k^j` is defined where `ξ > 0`, because `k_θ` is defined on the `1/j`-balls about these points. (This holds also near the part of `∂P_θ` over `𝒱`. If `y` belongs to the shell and `r >= -2r_1`, then the ball does not reach the points with `r = -d_θ <= -4r_1`; so it lies in `P_θ`.) `k^j` is smooth, and it vanishes where `y` is not `j`-near to a point of `S^2`. As `k_θ = 0` over `𝒱`, it also vanishes at the points that are `j`-near to a point of `𝒱'`, if `j` is large. This shows (a) and (b), and `ḡ_j` is smooth, because `k_θ` is smooth where `ξ < 1`.
(c) Write `R(δ+k) = 𝓛k+𝓠(k)` with the linear part `𝓛k = ∂_i∂_jk_ij-Δ(tr k)` and `|𝓠(k)| <= C(|k||∂²k|+|∂k|²)` for `|k| <= 1/2`. First let `y` be a point with `ξ(y) = 1` that is `j`-near to a point of `S^2`, and in the case `y ∈ 𝒮_θ` let `r(y) >= -2/j`. Let `m(y) = ∫_{𝒮_θ}J_{1/j}(y-z)dz ∈ [0,1]`. All points `z ∈ 𝒮_θ` with `|z-y| <= 1/j` have `|r(z)| <= C/j`; so by (4.16)

    |k^j(y)| <= C(θ)j^{-2}m(y),      |∂k^j(y)| <= C(θ)j^{-1}m(y),      |∂²k^j(y)| <= C(θ)m(y),

hence `|𝓠(k^j)(y)| <= C(θ)j^{-2}m(y)`. At the points `z` we have `𝓛k_θ = R(ḡ_θ)-𝓠(k_θ) >= R(ḡ_θ)-C(θ)j^{-2}`. As `k_θ` is of class `C^{1,1}`, `𝓛k^j = (𝓛k_θ)*J_{1/j}`. So

    R(ḡ_j)(y) >= ( inf R(ḡ_θ)-C(θ)j^{-2} ) m(y),                    (4.19)

where the infimum is taken over the points of the shell with distance `<= 1/j` from `y`. By (4.17) this is at least `-C_0-1` for large `j`. If `y` is `j`-near to a point of `U_2`, then these points lie over `U_2'`, so the infimum is at least `c_0`, and `R(ḡ_j)(y) >= 0`.
It remains to consider the points `y ∈ 𝒮_θ` with `r(y) <= -2/j`. There the `1/j`-ball about `y` lies in the shell, or `ξ(y) = 0`; in the shell the third derivatives of `k_θ` are bounded by `C(θ)`. So `ḡ_j` differs from `ḡ_θ` by at most `C(θ)/j` in `C^2`, and (c) follows from (4.17) for large `j`. ∎

**Step 3: the conformal factor.** We look for a function `φ >= 0` on `P_θ` with `φ = 0`, `dφ = 0` on `∂P_θ`, such that `(1-εφ)⁴ḡ_j` has nonnegative scalar curvature. The boundary data are not changed by such a factor.

*The function `q`.* We may assume that `∂U_1` is smooth. Let `β ∈ C^∞(S^2)` be such that `β > 0` on `S^2 \ (Ū_1 ∪ 𝒱'')`, `β = 0` and `dβ ≠ 0` on `∂U_1 ∪ ∂𝒱''`, and `β < 0` in `U_1 ∪ int 𝒱''`. Let `q = e^{-1/β}` where `β > 0`, and `q = 0` elsewhere. So `q ∈ C^∞(S^2)`, `0 <= q <= 1`, and there is `q_0 > 0` with `q >= q_0` on `S^2 \ (U_2 ∪ 𝒱')`.

**Lemma 4.16.** *For every `C_2 >= 1` there is a constant `c_2 ∈ (0,1)`, which depends only on `C_2`, such that the following holds. Let `0 <= τ <= 1`, and let `g` be a smooth metric on an open subset `𝒪` of `{β > 0} × R ∋ (p,ρ)` with*

    |dρ|_g² >= 1/2,   |Δ_gρ| <= C_2,   |Δ_gβ| <= C_2,   |dβ|_g <= C_2,   |dβ|_g >= 1/C_2 where β <= 1/C_2,   |<dβ,dρ>_g| <= τ.

*Let `k` be a smooth function on `[0,ρ_*]` with `k(0) = k'(0) = 0`, and with `k'' > 0` nonincreasing. If*

    k'+k <= c_2k''  on [0,ρ_*],      and      τ²k''(0) <= c_2k''(ρ_*),                    (4.20)

*then `Δ_g(q(p)k(ρ)) >= ¼ q k''` at all points of `𝒪` with `0 <= ρ <= ρ_*`.*

*Proof.* We have `Δ(qk) = qk''|dρ|²+qk'Δρ+2k'<dq,dρ>+kΔq`. With `q = e^{-1/β}`,

    dq = β^{-2}q dβ,      Δq = q( (β^{-4}-2β^{-3})|dβ|²+β^{-2}Δβ ).

So there is `β_1 = β_1(C_2) > 0` with `Δq >= ½C_2^{-2}β^{-4}q` where `β <= β_1`. At such points, by the inequality between the arithmetic and the geometric mean,

    |2k'<dq,dρ>| <= 2k'β^{-2}qτ <= ½C_2^{-2}β^{-4}qk + 2C_2²τ²q(k')²/k,

and `(k')² = 2∫_0^ρk'k'' <= 2k''(0)k`, because `k''` is nonincreasing. Hence `Δ(qk) >= q( ½k''-C_2k'-4C_2²τ²k''(0) )` there. Where `β >= β_1`, we have `|dq|+|Δq| <= Cq` with a constant `C = C(C_2,β_1)`; so `Δ(qk) >= q( ½k''-C_2k'-C(k'+k) )`. As `k''(ρ_*) <= k''`, both expressions are at least `¼qk''`, if `c_2` is small. ∎

*The chart near `∂P_θ`.* The set `S^2 \ U_1` is a compact subset of `S^2 \ Z`, and the outer side of `f_∘(S^2 \ Z)` belongs to `R^3 \ K_∘` (Lemma 2.1(iii)). So there is `ρ_1 ∈ (0,δ_0/4)` such that `(p,r) -> f_∘(p)+rν_∘(p)` is injective for `p ∈ S^2 \ U_1`, `0 <= r <= 3ρ_1`, with values in `N_0 \ K_∘` for `r > 0`. For small `θ` it follows that the map

    X_θ(p,ρ) = E_θ(p,ρ-d_θ(p)),      p ∈ S^2 \ U_1,   0 <= ρ <= 2ρ_1,

is a smooth embedding into `P_θ`, with `ρ = 0` on `∂P_θ`. In the coordinates `(p,r)`, `r = ρ-d_θ(p)`, the metric `ḡ_θ` is `dr²+h'_r` with `h'_r = h^c_r` for `r <= 0` and `h'_r = h_r` for `r >= 0`. So with `|·|` and `Δ` for the metric `ḡ_θ`

    |dρ|² = 1+|dd_θ|²_{h'_r},   Δρ = ½tr_{h'_r}∂_rh'_r+Δ_{h'_r}d_θ,   Δβ = Δ_{h'_r}β,   |dβ|² = |dβ|²_{h'_r},   <dβ,dρ> = <dβ,dd_θ>_{h'_r}.                    (4.21)

By Lemma 4.14 the hypotheses of Lemma 4.16 on the metric hold for `ḡ_θ` with a constant that does not depend on `θ`, and with `τ` equal to this constant times `θ`. (`β` and `ρ` are smooth functions on the smooth manifold `P_θ`; only the second derivatives of the metric jump at `r = 0`.) By Lemma 4.15(b) they hold for `ḡ_j`, `j` large, with twice this constant; we call it `C_2`, so that `τ = C_2θ`, and fix `c_2` by Lemma 4.16. We may assume that `ρ_1` is so small that `2ρ_1+2ρ_1² <= c_2`: if `ρ_1` is decreased, `C_2` and `c_2` need not be changed.

*The function `φ_1`.* Let `C_9 = (C_0+2)/(2q_0)`. For `0 < ε < 1` and `θ` with `5θC_9 <= ρ_1ε` let `k = k_{ε,θ}` be the smooth function on `[0,∞)` with `k(0) = k'(0) = 0` and

    k'' = C_9/ε  on [0,4θ],      k'' = 1  on [5θ,∞),      k'' nonincreasing.

(We assume `ε < C_9`.) So `k' <= 5θC_9/ε+ρ <= 2ρ_1` and `k <= 2ρ_1²` on `[0,ρ_1]`, and (4.20) holds with `ρ_* = ρ_1`, if also `C_2²θ²C_9 <= c_2ε`. Let `κ` be a smooth function with `κ(ρ) = 1` for `ρ <= ρ_1` and `κ(ρ) = 0` for `ρ >= 3ρ_1/2`, and let `φ_1 = q(p)k(ρ)κ(ρ)` in the chart `X_θ`, and `φ_1 = 0` elsewhere. This is a smooth function on `P_θ`, because `q` vanishes with all derivatives on `∂U_1`. By Lemma 4.16

    Δ_{ḡ_j}φ_1 >= ¼qk'' >= 0  where ρ <= ρ_1,      Δ_{ḡ_j}φ_1 >= -C_3  where ρ >= ρ_1,                    (4.22)

and `φ_1 + |dφ_1| <= C_3`, with a constant `C_3` that does not depend on `ε, θ, j`. Let `𝒵_1 ⊂ N_0 \ K_∘` be a compact set which contains the points `f_∘(p)+rν_∘(p)` with `p ∈ S^2 \ (U_1 ∪ int 𝒱'')` and `3ρ_1/4 <= r <= 3ρ_1/2` in its interior, and on which `t_-+2δ_0 <= t <= t_+-2δ_0`; it exists by (4.11), because `ρ_1 < δ_0/4`. We can take it in the face `T × {0}`. For small `θ` the points of `supp φ_1` with `ρ >= ρ_1` lie in `𝒵_1`. There `ḡ_j = g_0`.

**Lemma 4.17.** *Let `Ω = (N_0 \ K_∘) ∩ {t_-+δ_0 < t < t_+-δ_0}`. This set is connected. There are a smooth function `φ_2 >= 0` on `N_0` with compact support in `Ω`, a compact set `𝒴 ⊂ Ω ∩ (𝒦 × (t_-+δ_0,t_+-δ_0))` and a constant `C_{10}` such that*

    Δ_{g_0}φ_2 >= 1 on 𝒵_1,      Δ_{g_0}φ_2 >= 0 on N_0 \ 𝒴,      Δ_{g_0}φ_2 >= -C_{10} on 𝒴.                    (4.23)

*Proof.* *`N_0 \ K_∘` is connected.* Let `𝖢 = {|x| <= R-½} × [t_--½,t_++½]`, a compact convex set, which we regard as a subset of the face `T × {0}`; `K_∘` lies in its interior. The nearest-point projection of `R^3` to `𝖢` maps `R^3 \ K_∘` into `𝖢 \ K_∘`. As `R^3 \ K_∘` is connected, so is `𝖢 \ K_∘`. It contains `∂𝖢`, and `N_0` without the interior of `𝖢` is connected.
*`Ω` is connected.* Let `y, y' ∈ Ω`, and choose `c_+ < t_+-δ_0` and `c_- > t_-+δ_0`, close to these numbers, such that `c_- < t < c_+` at `y` and at `y'`. By the remark after (4.11) the sets `(Σ × {c_±}) \ K_∘` are the sphere `Σ` without a compact convex subset of its flat face `{|x| < R}`; so they are connected. They are connected with each other in `Ω` by the lines `{x} × [c_-,c_+]`, `x ∈ 𝒦`. Join `y` and `y'` by a path in `N_0 \ K_∘`. If it leaves the set `{c_- < t < c_+}`, then the part between the first and the last point
on `{t = c_+} ∪ {t = c_-}` can be replaced by a path in `((Σ × {c_+,c_-}) \ K_∘) ∪ (𝒦 × [c_-,c_+])`. So `y` and `y'` are joined in `Ω`.
*The function `φ_2`.* Let `ς >= 0` be a smooth function with compact support `𝒴 ⊂ 𝒦 × (t_-+δ_0,t_+-δ_0)`, `ς ≢ 0`. As `Ω` is connected, there is a connected open set `Ω'` with smooth boundary and compact closure in `Ω`, which contains `𝒵_1` and `𝒴`. Let `-Δh_1 = ς` and `-Δh_2 = 1` in `Ω'`, with `h_1 = h_2 = 0` on `∂Ω'`. By the maximum principle `h_1 > 0` in `Ω'`; so there is a constant `Λ_3` with `h_3 := Λ_3h_1-h_2 >= 1` on `𝒵_1`.
Let `Q: R -> [0,∞)` be smooth, convex and nondecreasing, with `Q(s) = 0` for `s <= 1/4` and `Q'(s) = 1` for `s >= 1/2`. Put `φ_2 = Q(h_3)` in `Ω'` and `φ_2 = 0` elsewhere. As `h_3 = 0` on `∂Ω'`, this is a smooth function with compact support in `Ω'`, and

    Δφ_2 = Q'(h_3)(1-Λ_3ς)+Q''(h_3)|dh_3|² >= Q'(h_3)-Λ_3ς.

`𝒵_1` lies in the face `T × {0}` and does not meet `𝒴`. This proves (4.23). ∎

*The metric `g_P`.* Let `φ = φ_1+C_3φ_2`, `w = 1-εφ`, `g_P = w⁴ḡ_j`. As `supp φ_2` is a compact subset of `N_0 \ K_∘`, for small `θ` and large `j` no point of `supp φ_2` is `j`-near to a point of `S^2`, and `φ_2` is defined on `P_θ`. There is a constant `C_{11}`, which does not depend on `ε, θ, j`, with

    0 <= φ <= C_{11},   |dφ| <= C_{11},      supp φ ⊂ {t_-+δ_0 < t < t_+-δ_0},      φ = 0 on the shell over 𝒱''.                    (4.24)

The statement on the support follows for `φ_1` from (4.18) and from the choice of `𝒵_1` and `ρ_1`: a point `X_θ(p,ρ)` with `p ∉ 𝒱''`, `ρ <= 3ρ_1/2` has at most the distance `3ρ_1/2+3θ` from a point of the shell over `S^2 \ 𝒱''`. (We say also that such a point lies over `p`.) Let `ε` be so small that `εC_{11} <= 1/2`; so `1/2 <= w <= 1`.

**Lemma 4.18.** *Let `ε` be sufficiently small, `θ` small depending on `ε`, and `j` large depending on `θ`. Then `R(g_P) >= 0` on `P_θ`; and `R(g_P) > 0` at all points of `∂P_θ` over `S^2 \ 𝒱''`. The metric `g_P` induces on `∂P_θ = S^2` the metric `γ_∘` and, for the normal into `P_θ`, the mean curvature `H_∘`. In `{t_+-δ_0 <= t <= L+t_-+δ_0} ∩ P_θ` we have `g_P = g_0`.*

*Proof.* `R(g_P) = w^{-5}(-8Δw+R(ḡ_j)w) = w^{-5}(8εΔφ+R(ḡ_j)w)`, where `Δ = Δ_{ḡ_j}`. We go through the points `y` of `P_θ`.
(1) `y` is `j`-near to a point of `U_2`. Then `R(ḡ_j) >= 0` by Lemma 4.15(c), `φ_2 = 0` near `y`, and `Δφ_1 >= 0`: either `y` belongs to the domain of `X_θ`, and `ρ(y) <= 4θ`, or `φ_1 = 0` near `y`. So `R(g_P) >= 0`. If `y ∈ ∂P_θ` lies over `U_2`, then `R(ḡ_j) >= c_0` and `R(g_P) > 0`.
(2) `y` is `j`-near to a point of `𝒱'`. Then `ḡ_j = g_0`, `φ_2 = 0` and `Δφ_1 >= 0`; so `R(g_P) >= 0`. If `y ∈ ∂P_θ` lies over `𝒱' \ 𝒱''`, then `8εΔφ_1 >= 2εqk'' = 2C_9q > 0`.
(3) `y` is `j`-near to a point of `S^2`, but not to a point of `U_2 ∪ 𝒱'`. For large `j` such a point lies over a point `p ∈ S^2 \ (U_2 ∪ 𝒱')`, and `ρ(y) <= 4θ`. (If `y = E_θ(p,r)` does not lie in the shell, then `0 <= r <= 1/j`; so `y` is `j`-near to `p` itself.) So `8εΔφ >= 2εq_0k'' = 2q_0C_9 = C_0+2`, and `R(ḡ_j)w >= -C_0-1`. Hence `R(g_P) > 0`.
(4) `y` is not `j`-near to a point of `S^2`. Then `ḡ_j = g_0`. If `y ∈ 𝒴`, then `φ_1 = 0`, `R(g_0) >= c` with a constant `c > 0`, because `𝒴 ⊂ 𝒦 × R` is compact, and `8εΔφ >= -8εC_3C_{10}`; so `R(g_P) >= 0`, if `ε` is small. If `y ∉ 𝒴`, then `R(g_0) >= 0` and `Δφ_2 >= 0`. If in addition `ρ(y) <= ρ_1` or `φ_1 = 0` near `y`, then `Δφ_1 >= 0`; otherwise `y ∈ 𝒵_1` and `Δφ >= -C_3+C_3 = 0`.
On `∂P_θ` we have `φ = 0` and `dφ = 0`, because `k(0) = k'(0) = 0`; so the induced metric and the mean curvature are those of `ḡ_j`, and hence those of `ḡ_θ`. The last statement follows from (4.18), (4.24) and Lemma 4.15(a). ∎

**Step 4: the function `f`.** *Poles in the body.* For every `t' ∈ (t_-,t_+)` there is a point `(x',t') ∈ D_∘`, because `D_∘` is connected. So there are finitely many points `x_i ∈ {|x| < R}` and functions `0 <= η_i ∈ C_c^∞(R)` such that the segments `{x_i} × supp η_i` are contained in `D_∘`, and `Σ_iη_i = 1` on `[t_-+δ_0/2,t_+-δ_0/2]`. Let `G_i` be the Green's function of `(Σ,h)` with the pole `x_i` (in the flat face with `z = 0`): `G_i` is smooth on `Σ \ {x_i}` and `Δ_hG_i = 1` there.
Let `χ ∈ C_c^∞((t_-+δ_0/2,t_+-δ_0/2))`, `0 <= χ <= 1`, `χ = 1` on `[t_-+δ_0,t_+-δ_0]`, and

    v(y,t) = χ(t) Σ_i η_i(t)G_i(y),      ζ = t+av,      0 < a < 1.                    (4.25)

`v` is a smooth function on `N_0` without the segments, and `v = 0` where `χ(t) = 0`. The segments have a positive distance from `N_0 \ D_∘`. So there are a neighbourhood `𝒩_0` of `N_0 \ D_∘` in `N_0` and a constant `C_{12}` with `|v|+|∇v|+|∇²v| <= C_{12}` on `𝒩_0`; for small `θ` we have `P_θ ⊂ 𝒩_0`. (`t` and `ζ` have values in `R/LZ`.)

*There is `a_0 > 0` such that for `a <= a_0`, on `𝒩_0`,*

    1/2 <= |dζ| <= 2      and      tr_{ker dζ}Hess_{g_0}ζ >= ½aχ(t).                    (4.26)

Indeed, `Hess_{g_0}t = 0`. Let `n = ∇ζ/|∇ζ| = n^h+n^t∂_t` with a horizontal vector `n^h`, and let `v = χv_0`, `v_0 = Σ_iη_iG_i`. So `n^h = aχ∇^hv_0/|∇ζ|`, and `Δ_hv = χ`, as `Σ_iη_i = 1` on `supp χ`. Since `g_0 = h+dt²` and `(n^t)² = 1-|n^h|²`,

    tr_{ker dζ}Hess ζ = a( Δ_hv+∂_t²v-Hess v(n,n) ) = a( χ + |n^h|²∂_t²v - 2n^t<∇^h∂_tv,n^h> - Hess_hv(n^h,n^h) ) >= aχ(1-Ca).

*The function in the shell.* Let `ξ_5 ∈ C^∞(S^2)`, `0 <= ξ_5 <= 1`, `ξ_5 = 0` on `𝒱'`, `ξ_5 = 1` on `S^2 \ 𝒱`. Let `ψ = ψ_θ ∈ C^∞(R)` with `ψ(r) = 0` for `r >= 0`, `ψ''(r) = 1` for `r <= -θ²`, and `0 <= ψ'' <= 1` everywhere; so `0 <= ψ <= r²` and `|ψ'| <= |r|` for `r <= 0`. Let `C_5 = 12C_1` with the constant `C_1` of Lemma 4.14; so `|𝖰_r| <= C_5/4` for `-d_θ(p) <= r <= 0`. Let

    f = ζ  on P_θ \ 𝒮_θ,      f(E_θ(p,r)) = ζ(E_θ(p,r))+C_5ξ_5(p)ψ(r)  on 𝒮_θ.                    (4.27)

`f: P_θ -> R/LZ` is smooth.

**Lemma 4.19.** *There is a constant `C_{13}`, independent of `ε, θ, j` and of `a <= a_0`, such that on the shell over `S^2 \ 𝒱'`, for small `θ`,*

    |df| >= 1/4      and      tr_{ker df}Hess_{ḡ_θ}f >= ½a-C_{13}θ.

*Proof.* In the coordinates `(p,r)` we compare the metric `ḡ_θ = dr²+h^c_r` with the flat metric `g_0 = dr²+h_r`. For a metric `dr²+h_r` the Christoffel symbols are `Γ^r_{ij} = -½∂_rh_{ij}`, `Γ^k_{ir} = ½h^{kl}∂_rh_{il}`, `Γ^k_{ij} = Γ^k_{ij}(h_r)`, and the others vanish. By Lemma 4.14(b),(c), with `ζ_r = ∂_rζ`, with the tangential gradient `∇^Tζ` (with respect to `h_r`), and with the symmetric product `μ_1 ⊙ μ_2 = μ_1⊗μ_2+μ_2⊗μ_1`,

    Hess_{ḡ_θ}ζ = Hess_{g_0}ζ + ζ_r𝖰_r - dr ⊙ 𝖰_r(∇^Tζ,·) + O(θ).                    (4.28)

All these terms are bounded. Further `ψ = O(θ²)`, `ψ' = O(θ)` in the shell; so `df = dζ+O(θ)` and `Hess_{ḡ_θ}(ξ_5ψ) = ξ_5ψ''dr²+O(θ)`. Hence we may replace `ker df` by `ker dζ`, and the trace with respect to `ḡ_θ` by the trace with respect to `g_0`, with an error `O(θ)`.
Let `e` be a tangential unit vector with `∇^Tζ = be`, `b = |∇^Tζ|`, let `e^⊥` be a tangential unit vector orthogonal to `e`, and `N² = ζ_r²+b² = |∇ζ|²`. Then `e^⊥` and `N^{-1}(b∂_r-ζ_re)` form an orthonormal basis of `ker dζ`, and

    tr_{ker dζ}( ζ_r𝖰_r - dr ⊙ 𝖰_r(∇^Tζ,·) ) = ζ_r𝖰_r(e^⊥,e^⊥)+ζ_r³N^{-2}𝖰_r(e,e)+2ζ_rb²N^{-2}𝖰_r(e,e) = ζ_r tr 𝖰_r+ζ_rb²N^{-2}𝖰_r(e,e).                    (4.29)

The first term on the right is `O(θ)` by Lemma 4.14(c). The trace of `C_5ξ_5ψ''dr²` over `ker dζ` is `C_5ξ_5ψ''b²N^{-2}`. Now `|ζ_r| <= 2` by (4.26). Where `r <= -θ²` and `p ∉ 𝒱`, we have `ξ_5ψ'' = 1` and `C_5 >= |ζ_r𝖰_r(e,e)|`. Where `-θ² <= r <= 0`, `|𝖰_r| <= C_1θ`. Where `p ∈ 𝒱`, `𝖰_r = 0`. So in all cases

    tr_{ker df}Hess_{ḡ_θ}f >= tr_{ker dζ}Hess_{g_0}ζ - C_{13}θ,

and by (4.18) `χ = 1` on the shell over `S^2 \ 𝒱'`. The lemma follows from (4.26). ∎

**Lemma 4.20.** *Let `f` be a smooth function on an open subset of a Riemannian 3-manifold, with `df ≠ 0` and `tr_{ker df}Hess f >= 0` at all points. Then `f` has property (P).*

*Proof.* Let `S` be a minimally immersed surface, let `f|_S` have a local maximum at the interior point `q` of `S`, and let `Λ` be the level surface of `f` through the image of `q`. Then `T_qS = ker df`; so near this point `S` and `Λ` are graphs of functions `u_S`, `u_Λ` over a domain in a common tangent plane (in suitable coordinates, in which `f` increases with the third coordinate). As `f <= f(q)` on `S` near `q`, `u_S <= u_Λ`, with equality at `q`.
The mean curvature of `Λ` with respect to the normal `∇f/|∇f|` is `|∇f|^{-1}tr_{ker df}Hess f >= 0`. For graphs of functions `u` the mean curvature with respect to this side is `-a^{ij}(x,u,Du)∂_{ij}u+b(x,u,Du)` with a positive definite matrix `(a^{ij})`. It is `0` for `u_S` and nonnegative for `u_Λ`. So the difference `u_Λ-u_S >= 0` is a supersolution of a linear elliptic equation with bounded coefficients, and it vanishes at `q`. By the strong maximum principle it vanishes near `q`; so `f` is constant on `S` near `q`. ∎

*The property (P) on `(P_θ,g_P)`.* Let `C_{14}` be a constant, independent of `ε, θ, j` and of `a <= a_0`, such that `|4w^{-1}<dw,df>| <= C_{14}ε` on `P_θ` for the metric `ḡ_j` (see (4.24)). We put

    A_1 = 8C_{14},      a = εA_1,

and take `ε` so small that `a <= a_0`. For the conformal metric `g_P = w⁴ḡ_j` we have, with traces and scalar products with respect to `g_P` on the left and with respect to `ḡ_j` on the right,

    w⁴ tr_{ker df}Hess_{g_P}f = tr_{ker df}Hess_{ḡ_j}f + 4w^{-1}<dw,df>.                    (4.30)

(For `g̃ = e^{2u}g` we have `Hess_{g̃}f = Hess_gf-du ⊙ df+<du,df>g`; here `u = 2 log w`.) Then for small `θ` and large `j`

    df ≠ 0,   tr_{ker df}Hess_{g_P}f >= 0  on P_θ,      with strict inequality at the points of ∂P_θ over S^2 \ 𝒱''.                    (4.31)

Indeed, let `y` be `j`-near to a point of `S^2 \ 𝒱'`. As `ḡ_j -> ḡ_θ` with the first derivatives, and as `f` does not depend on `j`, the first term on the right of (4.30) is at least `½a-C_{13}θ-o(1) >= ¼a` by Lemma 4.19 and, if `y` does not lie on the shell, by (4.26) (where `χ = 1` near `y` by (4.18), for large `j`), if `θ <= a/(8C_{13})` and `j` is large; and `C_{14}ε = a/8`. At all other points `ḡ_j = g_0` and `f = ζ`, by Lemma 4.15(a) and because `ξ_5 = 0` on `𝒱'`. So this term is at least `½aχ` by (4.26);
on `supp φ` we have `χ = 1` by (4.24), and the sum is at least `½a-a/8 > 0`; outside of `supp φ` the second term is `0`. At the points of `∂P_θ` over `𝒱' \ 𝒱''` we have `χ = 1` by (4.18), and the sum is positive.

*The values of `f`.* We have

    f = t  where t_+-δ_0/2 <= t <= L+t_-+δ_0/2,      and      f ∈ (t_-+δ_0/4, t_+-3δ_0/8)  at all other points of P_θ.                    (4.32)

In the first case `v = 0`, and `y` does not lie on the shell over `S^2 \ 𝒱'` by (4.18). In the second case `t_-+δ_0/2 < t < t_+-δ_0/2` and `|f-t| <= aC_{12}+9C_5θ² <= δ_0/16`, if `ε` and then `θ` are small.

**Step 5: from `F_∘` to `F`.** Now `ε, θ, j` are fixed; we write `P = P_θ`. Let `F` be an immersion with `f^* := F|_{S^2}` close to `f_∘` in `C^4(S^2)`, let `ν^*` be the outer unit normal of `f^*`, and `(γ,H)` its data. (`ν^*` is close to `ν_∘` and not to `-ν_∘`: the maximum of `t∘F` on `B̄` is attained on `S^2`, because `F` is an open map on `B`, and at such a point `ν^* = ∂_t`; for `f^* -> f_∘` these points converge to `p_+`, where `ν_∘ = ∂_t`.) We say that a statement holds *for `F` close to `F_∘`*, if it holds for `‖f^*-f_∘‖_{C^4} < ϵ` with some `ϵ > 0` that may depend on all the objects constructed so far.

*Over `𝒱`.* For `p` near `𝒱` we have `X_θ(p,ρ) = f_∘(p)+ρν_∘(p)`, by Lemma 4.14(d). Let `ρ_5 > 0` be so small that `ḡ_j = g_0` at the points `X_θ(p,ρ)` with `p ∈ 𝒱`, `0 <= ρ <= 2ρ_5`, and that `2ρ_5 <= min(ρ_1,θ)`. (The first condition holds for small `ρ_5` by Lemma 4.15(a) and `ḡ_θ = g_0` over `𝒱`. By the second one these points lie in the closure of the shell; so `φ_2 = 0` and `w = 1-εq(p)k(ρ)` there.) Let `κ_1 ∈ C_c^∞(int 𝒱)` with values in `[0,1]` and `κ_1 = 1` near `𝒱'`, and let `κ_2(ρ)` be a smooth function with `κ_2 = 1` for `ρ <= ρ_5` and `κ_2 = 0` for `ρ >= 3ρ_5/2`. For `p ∈ 𝒱`, `0 <= ρ <= 2ρ_5` let

    X^*(p,ρ) = X_θ(p,ρ)+κ_1(p)κ_2(ρ)( f^*(p)+ρν^*(p)-f_∘(p)-ρν_∘(p) ),                    (4.33)

and let `Φ_F: P -> N_0` be the map `X^*∘X_θ^{-1}` on `X_θ(𝒱 × [0,2ρ_5])` and the identity elsewhere. For `F` close to `F_∘` this is a smooth embedding, close to the identity in `C^3`, and `Φ_F(P) ⊂ 𝒩_0`; so `ζ∘Φ_F` is defined, and (4.26) can be used at the points of `Φ_F(P)`. We define on `P`

  `g' = w⁴Φ_F^*g_0`, `f' = ζ∘Φ_F+C_5ξ_5(p)ψ(ρ-θ)`   on `X_θ(𝒱 × [0,2ρ_5])`,      `g' = g_P`, `f' = f`   elsewhere.

These objects are smooth, `g' -> g_P` in `C^2` and `f' -> f` in `C^3` for `f^* -> f_∘` in `C^4`. Near `𝒱'` and for `ρ <= ρ_5` we have `X^* = f^*+ρν^*`, and `w = 1`, `dw = 0` on `∂P`. So near `𝒱'` the metric `g'` induces on `∂P = S^2` exactly the data `(γ,H)`.

*The rest of `∂P`.* Let `(p,s)`, `0 <= s <= s_6`, be the Fermi coordinates of the metric `g_P` near `∂P`, and `κ_6(s)` a cutoff function that is `1` near `s = 0` and `0` for `s >= s_6/2`. Let `γ'` be the metric that `g'` induces on `∂P`, and for a function `λ` on `S^2` let

    g_F = g'+κ_6(s)( (γ-γ')+2sλγ ),                    (4.34)

where `γ, γ', λ` are extended independently of `s`. `g_F` induces the metric `γ` on `∂P`. Its mean curvature is `-|ds|^{-1}γ^{ij}Γ^s_{ij}`, with the Christoffel symbols of `g_F`; this is equal to `2|ds|λ+H'`, where `H'` is the mean curvature for `λ = 0`, and `|ds|` is the norm for `g_F` at `s = 0`, which does not depend on `λ`. So with `λ = (H-H')/(2|ds|)` the mean curvature is `H`.
Near `𝒱'` we have `γ' = γ`, `H' = H` and `λ = 0`. For `f^* -> f_∘` in `C^4(S^2)` we have `γ-γ' -> 0` and `λ -> 0` in `C^2(S^2)`: `γ`, `H`, and the values at `ρ = 0` of `∂_pX^*`, `∂_ρX^*` and `∂_p∂_ρX^*` contain at most two derivatives of `f^*`, and `H'` depends on these values, on `γ` and on first derivatives of `<∂_pX^*,∂_ρX^*>` and `γ-γ'` along `S^2`, which contain at most two derivatives of `f^*`. Hence `g_F -> g_P` in `C^2(P)`.

*`R(g_F) >= 0`, and `f'` has property (P), if `F` is close to `F_∘`.* `g_F` and `f'` differ from `g_P` and `f` only near `∂P`. By Lemma 4.18 and (4.31), `R(g_P)` and `tr_{ker df}Hess_{g_P}f` are positive in a neighbourhood of the part of `∂P` over `S^2 \ int 𝒱'`; so, if `ρ_5` and `s_6` are small enough, `R(g_F)` and `tr_{ker df'}Hess_{g_F}f'` are positive there for `F` close to `F_∘`.
Now consider the points `y = X_θ(p,ρ)`, `p ∈ 𝒱'`, `0 <= ρ <= 2ρ_5`. Here `g_F = w⁴Φ_F^*g_0` with `w = 1-εq(p)k(ρ)`, if `s_6` is small, and `f' = ζ∘Φ_F`. The metric `Φ_F^*g_0` is flat, and in the coordinates `(p,ρ)` it is close to `X_θ^*g_0` in `C^2`; so it satisfies the hypotheses of Lemma 4.16 with the constant `C_2` and `τ = C_2θ`, and `R(g_F) = 8εw^{-5}Δ(qk) >= 0`. By (4.26), and (4.30) with `Φ_F^*g_0` in place of `ḡ_j`,

    w⁴ tr_{ker df'}Hess_{g_F}f' >= ½aχ(t∘Φ_F)+4w^{-1}<dw,df'>.

If `p ∈ 𝒱''`, the last term is `0`. If `p ∈ 𝒱' \ 𝒱''`, then `χ(t∘Φ_F) = 1` by (4.18), and the last term is at least `-2C_{14}ε = -a/4`. So the left-hand side is nonnegative, and `f'` has property (P) by Lemma 4.20. This holds also slightly beyond `∂P`: near the part over `S^2 \ int 𝒱'` because the inequality is strict there; and near the part over `𝒱'` the same formulas can be used for small `ρ < 0`, with `k(ρ) = C_9ρ²/(2ε)`.

**Step 6: the end of the proof under condition (i).** Let `t_* = t_+-δ_0/4`. We fix a nonempty open set `O' ⊂ {|x| < R}` and `ϱ_0 ∈ (0,δ_0/32)` such that the closure of `O' × I_0`, `I_0 = [t_*-2ϱ_0,t_*+2ϱ_0]`, lies in `D_∘`. (Such sets exist, because `t_- < t_* < t_+`. The number `t_*` plays the role of `t_0` in (Z2).) So `I_0 ⊂ (t_+-5δ_0/16,t_+-3δ_0/16)`. Let `ω = L`, `G(t) = t`, `ℓ = 1`, and `𝖡 = (N_0 \ Φ_F(P)) ∩ (Σ × I_0)`. We check (Z1\*)-(Z3\*) for `(P,g_F)` and `f'`, if `F` is close to `F_∘`.
(Z1\*) was shown in Step 5. (Z2\*): let `y ∈ P`. First let `t_+-3δ_0/8 <= t(y) <= L+t_-+3δ_0/8`. For `F` close to `F_∘` we have `v = 0` at `Φ_F(y)`; so `f'(y) = t(Φ_F(y))`, and `g_F = Φ_F^*g_0` near `y`: near `∂P` such a point lies over `𝒱''` by (4.18), where `φ = 0`, `ξ_5 = 0`, and where the correction in (4.34) vanishes; elsewhere `Φ_F` is the identity, and one uses Lemma 4.18. At all other points `f(y) ∈ (t_-+δ_0/4,t_+-3δ_0/8)` by (4.32); as `f'` is close to `f` and `Φ_F` to the identity, `f'(y) ∉ I_0` and `t(Φ_F(y)) ∉ I_0`.
So `ι = Φ_F` maps the set `P'` of all points of `P` with `f' ∈ int I_0` mod `L` isometrically onto `(Σ × int I_0) \ 𝖡`, and `f' = t∘Φ_F` there. `𝖡` is relatively open in `Σ × I_0`, because `Φ_F(P)` is compact.
(Z3\*): at the heights `t ∈ I_0` the set `𝖡_θ = N_0 \ P` coincides with `D_∘` (Step 1). So the closure of `O' × I_0` is a compact subset of `N_0 \ P`; hence `O' × I_0 ⊂ 𝖡` for `F` close to `F_∘`. `𝒦` is the interior of the edge of `Σ`, where `R(g_0) = 2K_h > 0`; the closure of `𝖡` lies in the face `T × {0}` and does not meet `𝒦 × I_0`.
So for `F` close to `F_∘` the pocket `(P,g_F)` has nonnegative scalar curvature, induces exactly the data `(γ,H)`, and satisfies (Z1\*)-(Z3\*). If `F` is not injective, the abstract form of Section 4.10 gives the statement of Theorem 7. ∎

### 4.13 Proof of Theorem 7 under condition (ii)

Let `F_∘` satisfy (A). By (a1) and Lemma 2.1(iv), `area(Z) = 0`. If `R^3 \ K_∘` is connected, then (i) holds. In general the contacts seal cavities, and we use the notations of 2.11-2.16 for `F_∘`; but the cavities `W_i` and their walls `Σ_i ⊂ S^2 \ Z` are now numbered by `i`, `1 <= i <= m` (`j` is the index of the mollification, `Σ` the closed surface with `N_0 = Σ × (R/LZ)`), and `𝔥_i`, `ρ'_i` etc. have the corresponding meaning.
The proof is the same as in 4.12, except that in each cavity a further conformal factor is needed, whose source is the positive scalar curvature that is available there by 2.12-2.16. It is of the order `θ`, so it does not disturb the property (P), which holds with a margin of the order `ε >> θ`. We go through the steps and state the changes.

*Direction and heights.* The points `p_±` and the discs `𝒱''⊂ 𝒱' ⊂ 𝒱` are chosen as in 4.12. They lie in `S_out`, because near an extremal point of `K_∘` the complement of `K_∘` belongs to `W_0`. The closure of a cavity `W_i` lies in `{t_-+4δ_0 < t < t_+-4δ_0}`: the extreme values of `t` on it are attained on `∂W_i ⊂ f_∘(S^2 \ 𝒱)`; see (4.11). In 2.13 we replace the disc `𝒱` by the union of two discs which contain `𝒱_±` in their interiors, as in Step 1 of 4.12, and choose the tubes `𝒯_i^±` accordingly. Nothing changes in the proofs of Lemmas 2.11 and 2.12.
Let `N^{out}` be the component of `N_0 \ K_∘` that contains the edge; so `N_0 \ K_∘` is the disjoint union of `N^{out}` and of the cavities.

*The constants.* There are two levels of constants. The *constants of the first level* do not depend on the weights `λ_i` and on `ℓ`. They are marked by `♭`. First, `ρ'_i ∈ C_c^∞(W_i)` and `λ'_i` are the functions of Lemma 2.9, fixed as in 2.15, and `U_0`, `C_0'` are as in Lemma 2.11 and (2.9). Let `U_1^♭ ⋐ U_2^♭ ⋐ U_0` be open neighbourhoods of `Z`, where `∂U_1^♭` is smooth.
On `Σ_i` let `β_i` be a smooth function with `β_i > 0` on `Σ_i \ Ū_1^♭`, `β_i < 0` in `Σ_i ∩ U_1^♭`, and `β_i = 0`, `dβ_i ≠ 0` on `Σ_i ∩ ∂U_1^♭`; let `q_i = e^{-1/β_i}` where `β_i > 0`, and `q_i = 0` elsewhere on `S^2`. So `q_i ∈ C^∞(S^2)`, and `q_i >= q_0^♭ > 0` on `Σ_i \ U_2^♭`. Let `C_9^♭ = (C_0'+2)/(2q_0^♭)`. There is a number `r_♭ > 0` such that for all `i` the map `(p,r) -> f_∘(p)+rν_∘(p)` is injective on `(Σ_i \ U_1^♭) × [0,r_♭]`, with values in `W_i` for `r > 0`. Let `C_2^♭ >= 1` be such that in these coordinates, for `0 <= r <= r_♭`, the flat metric satisfies the first five conditions of Lemma 4.16, with `r` in place of `ρ`, `β_i` in place of `β`, and with the constant `C_2^♭/2`. Let `c_2^♭` be the constant of this lemma for `C_2^♭`, and

    K^♭ = 20C_9^♭/c_2^♭.

Let `0 < ρ_1^♭ <= min(c_2^♭/4, r_♭/3)`. For `θ > 0` let `k^♭ = k^♭_θ` be the smooth function with `k^♭(0) = k^{♭}{}'(0) = 0`, `k^{♭}{}'' = C_9^♭/θ` on `[0,4θ]`, `k^{♭}{}'' = K^♭` on `[5θ,∞)`, and `k^{♭}{}''` nonincreasing. For small `θ`, on `[0,ρ_1^♭]`,

    k^{♭}{}'+k^♭ <= 2k^{♭}{}' <= 2(5C_9^♭+K^♭ρ_1^♭) <= c_2^♭K^♭ <= c_2^♭k^{♭}{}''.

Let `κ^♭(ρ)` be a cutoff function, `1` for `ρ <= ρ_1^♭` and `0` for `ρ >= 3ρ_1^♭/2`, and let `𝒵_i^♭ ⊂ W_i` be a compact set which contains the points `f_∘(p)+rν_∘(p)`, `p ∈ Σ_i \ U_1^♭`, `3ρ_1^♭/4 <= r <= 3ρ_1^♭/2`, in its interior. Let `C_3^♭ >= 1` be a constant with `|Δ(q_ik^♭κ^♭)| <= C_3^♭/2` for `ρ_1^♭ <= ρ <= 3ρ_1^♭/2`, for the flat metric in the coordinates `(p,ρ) -> f_∘(p)+ρν_∘(p)` and for all small `θ`.
As in the proof of Lemma 4.17, with a connected open set `Ω_i ⋐ W_i` with smooth boundary that contains `supp ρ'_i ∪ 𝒵_i^♭`, and with `ς = ρ'_i`, we obtain a constant `Λ^♭` and functions `0 <= φ_i^♭ ∈ C_c^∞(W_i)` with

    Δφ_i^♭ >= 1_{𝒵_i^♭}-Λ^♭ρ'_i      (flat metric).                    (4.35)

*The constants of the second level.* Let `Λ_0 = C_3^♭Λ^♭+1` (instead of the value of `Λ_0` in 2.16) and `λ_i = 20Λ_0λ'_i`. With these `λ_i` we choose `ℓ` as in 2.16; so `ρ_{i,ℓ} >= 10Λ_0ρ'_i`. Moreover `ℓ` is so small that the support of `μ` lies in `U_1^♭`. Then the functions `α, Y, P, P', μ`, the tensors `𝔥_i` and the constants `C_0, C_7` of 2.12-2.14 are defined. From now on `C, c` may depend on the `λ_i` and `ℓ`, but not on `ε, θ, j`.

*Step 1.* The collar is that of Lemma 2.12, with the thickness `θ`. In particular

    R(g^c) >= 1/4 over U_ℓ,   R(g^c) >= -C_0' over S^2 \ S_out,   |R(g^c)| <= C_0,   R(g^c) = 0 over 𝒱,                    (4.36)

for small `θ`, by Lemma 2.11(4) and the proof of Lemma 2.12. The metric outside of the collar is `ĝ_θ = g_0+θ𝔥`, where `𝔥 = 𝔥_i` on `W_i` and `𝔥 = 0` on `N^{out}`. We extend `𝔥` smoothly to a neighbourhood of `f_∘(supp μ)`, such that it vanishes near the compact set `f_∘(S_out ∪ Z)` (which does not meet `f_∘(supp μ)`) and outside of a small neighbourhood of the closures of the cavities; so `ĝ_θ` is a smooth metric on `N_0`, equal to `g_0` near `f_θ(S^2 \ N_μ)`, where `N_μ` is a small neighbourhood of `supp μ` in `S^2`. (The tensor `𝔥_i` of Lemma 2.10 vanishes near the points of `Σ_i \ supp μ`.)
Let `E_θ(p,r)` be the normal exponential map of the surface `f_θ` in the metric `ĝ_θ`. It differs from the map `E_θ` of 4.12 by `O(θ)` with all derivatives, and for `p ∉ N_μ`, `|r| <= 3θ` it coincides with it. So, with a smaller number `r_0` if necessary, it is again injective on `S^2 × (-r_0,0)` with values in `F_θ(B)` for small `θ`: near the pairs in `𝒞` nothing changes, because `𝔥 = 0` near `f_∘(Z)`, and elsewhere this follows from the closeness in `C^1`. Moreover `E_θ^*ĝ_θ = dr²+h_r`, with metrics `h_r` that satisfy `h_r = γ_∘+O(θ)` for `|r| <= 3θ`. By Lemma 2.12(2) the first and the second fundamental form of the outer face of the collar are those of `f_θ` in the metric `ĝ_θ`.
With these `E_θ` and `h_r`, and with `P_σ = P+θσP'` in place of `P` in (4.12) and (4.13), Lemma 4.14 holds with the same proof (the mean curvature of `f_θ` in `ĝ_θ` is `H_{f_θ}+θμ`). We define `𝒮_θ, 𝖡_θ, P_θ, k_θ` as in 4.12, and `ḡ_θ = ĝ_θ+k_θ`. (4.18) holds, and instead of (4.17) we have (4.36) at the corresponding points of the shell, with slightly smaller sets in place of `U_ℓ`. Outside of the shell `R(ḡ_θ) = R(ĝ_θ)`, which is `R(g_0)` on `N^{out}`, and by Lemma 2.10

    R(ĝ_θ) >= 2θρ_{i,ℓ}-C_7θ²1_{supp 𝔥}      on W_i.                    (4.37)

*Step 2.* Now let `U_1 ⋐ U_2 ⋐ U_2'` be open neighbourhoods of `Z` with `U_1 ⊂ U_1^♭`, `U_2 ⊂ U_2^♭`, such that the closure of `U_2'` is contained in `U_ℓ`. We define `ḡ_j` as in Lemma 4.15, with `ĝ_θ` in place of `g_0`. *Then (a) and (b) of Lemma 4.15 hold with `ĝ_θ` in place of `g_0`, and instead of (c) we have, for large `j`: at all points that are `j`-near to a point `p ∈ S^2`,*

    R(ḡ_j) >= -C_0-1,      R(ḡ_j) >= -C_0'-1  if p ∈ Σ_i,      R(ḡ_j) >= -C_7θ²1_{supp 𝔥}  if p ∈ U_2 or p ∈ Σ_i ∩ U_2^♭,                    (4.38)

*and `R(ḡ_j) >= 1/8` near the part of `∂P_θ` over `U_2 ∪ (Σ_i ∩ U_2^♭)`.* For the proof let `𝓛k` be the linear part of `R(ĝ_θ+k)-R(ĝ_θ)`, and `𝓠(k)` the rest; as `ĝ_θ` need not be flat, now `|𝓠(k)| <= C(θ)(|k||∂²k|+|∂k|²+|k|²)`. By (4.16) this is still at most `C(θ)j^{-2}m(y)` for `k = k_θ*J_{1/j}`. The coefficients of `𝓛` are smooth; so `𝓛(k_θ*J_{1/j})` and `(𝓛k_θ)*J_{1/j}` differ at `y` at most by `C(θ)j^{-1}m(y)`. As `𝓛k_θ = R(ḡ_θ)-R(ĝ_θ)-𝓠(k_θ)` in the shell, we obtain as in (4.19)

    R(ḡ_j)(y) >= (1-m(y))R(ĝ_θ)(y)+( inf R(ḡ_θ)-C(θ)j^{-1} )m(y),

with the infimum over the points of the shell with distance `<= 1/j` from `y`. If `p` is as in the last case of (4.38), this infimum is at least `1/4` for large `j`, by (4.36) and because `U_ℓ \ S_out = U_0 \ S_out ⊃ Σ_i ∩ Ū_2^♭`. So (4.38) follows from (4.37), if `y` does not lie in the shell. If `y` lies in the shell, then about one half of the ball of radius `1/j` about `y`, or more, belongs to the shell; so `m(y) >= 1/4`, because `J_{1/j}` is radially symmetric. Moreover `R(ĝ_θ)(y) >= -C_7θ²-C(θ)j^{-1}`, by (4.37) and continuity over `N_μ`, and because `R(ĝ_θ)(y) = 0` over the other points. So `R(ḡ_j)(y) > 0` for small `θ` and large `j`.
If `p ∈ Σ_i`, the infimum is at least `-C_0'`: this is (4.36) at the points over `Σ_i`; and if `p` is so close to `Z` that some of the points lie over `S_out`, then these points lie over `U_2'`, where `R(ḡ_θ) >= 1/4`. Where `ĝ_θ` is not flat near the face `r = 0`, the point `p` lies near `supp μ`, i.e. in the last case.

*Step 3.* On `S_out` we proceed as in 4.12: let `β` be a smooth function on `S_out` with `β > 0` on `S_out \ (Ū_1 ∪ 𝒱'')`, `β < 0` on `S_out ∩ (U_1 ∪ int 𝒱'')`, and `β = 0`, `dβ ≠ 0` on `S_out ∩ (∂U_1 ∪ ∂𝒱'')`; `q = e^{-1/β}` where `β > 0` and `q = 0` elsewhere on `S^2`; and `C_2, c_2, ρ_1, C_9, k, κ`, `φ_1 = qkκ`, `C_3`, `𝒵_1` as there, with `S_out` in place of `S^2 \ Z` (the outer side of `f_∘(S_out)` belongs to `N^{out}`).
Lemma 4.17 holds for `Ω = N^{out} ∩ {t_-+δ_0 < t < t_+-δ_0}`, with the same proof: `W_0 ∩ 𝖢` is the image of the connected set `W_0` under the nearest-point projection, and at the heights `c_±` there are no cavities. Let `φ^{(0)} = φ_1+C_3φ_2`.
In the cavities let `φ^{(i)} = q_ik^♭κ^♭+C_3^♭φ_i^♭`, where the first term is defined in the chart `X_θ(p,ρ) = E_θ(p,ρ-d_θ(p))` over `Σ_i \ U_1^♭`. Finally we need functions `φ̃^{(i)} >= 0`, supported in the shell over `Σ_i` and in `W_i`, which repair the error in (4.37). Let `q̃_i = e^{-1/β̃_i}` be defined as `q_i`, with a function `β̃_i` whose set of positivity is a neighbourhood of the closure of `Σ_i ∩ N_μ` with compact closure in `Σ_i`; let `k̃(ρ) = ρ²/2`, and let `κ̃(ρ)` be a cutoff function, `1` for `ρ <= ρ̃_1` and `0` for `ρ >= 3ρ̃_1/2`. If `ρ̃_1` is small, the points of `supp 𝔥_i` with `ρ <= ρ̃_1` lie over `N_μ`, where `q̃_i` is bounded from below by a positive constant. Let `𝒵̃_i ⊂ W_i` be a compact set whose interior contains all other points of `supp 𝔥_i`, and all points over `supp q̃_i` with `ρ̃_1 <= ρ <= 3ρ̃_1/2`. Let `φ̃_i ∈ C_c^∞(W_i)` be as in (4.35), with `𝒵̃_i` and a constant `Λ̃` in place of `𝒵_i^♭` and `Λ^♭`.
By Lemma 4.16 (with `k̃` in place of `k`) `Δ(q̃_ik̃) >= ¼q̃_i` for `ρ <= ρ̃_1`, if `ρ̃_1` and then `θ` are small. So with suitable constants `C̃, C̃_3` the functions `φ̃^{(i)} = C̃(q̃_ik̃κ̃+C̃_3φ̃_i)` satisfy for small `θ` and large `j`

    8Δ_{ḡ_j}φ̃^{(i)} >= C_{15}1_{supp 𝔥}-C_{16}ρ'_i,                    (4.39)

where `C_{15}` can be prescribed, and `C_{16}` depends on `C_{15}`. We put

    Φ = εφ^{(0)}+θΣ_iφ^{(i)}+θ²Σ_iφ̃^{(i)},      w = 1-Φ,      g_P = w⁴ḡ_j.

*Lemma 4.18 holds for this metric.* We have `Φ = 0`, `dΦ = 0` on `∂P_θ`, and `½ <= w <= 1` for small `ε` and `θ`. At the points over `S_out` or in `N^{out}` nothing changes, except that `θφ^{(i)}` and `θ²φ̃^{(i)}` vanish there. Near the points over `Z`, and near `f_∘(Z)`, the functions `φ^{(0)}, φ^{(i)}, φ̃^{(i)}` and the tensor `𝔥` vanish; so `R(g_P) = R(ḡ_j) >= 0` there by (4.38), and `R(g_P) >= 1/8` on `∂P_θ`. Now let `y` be a point over `Σ_i` or in `W_i`; there `φ^{(0)} = 0`.
(1) `y` is `j`-near to a point `p ∈ Σ_i`, but not to a point of `Σ_i ∩ U_2^♭`. Then, for large `j`, `y` lies over a point of `Σ_i \ U_2^♭`, where `q_i >= q_0^♭`. As `ρ(y) <= 4θ`, Lemma 4.16 gives `8θΔφ^{(i)} >= 2θq_0^♭k^{♭}{}'' = 2q_0^♭C_9^♭ = C_0'+2`, and `Δφ̃^{(i)} >= 0`; so `8ΔΦ+R(ḡ_j)w >= 1` by (4.38). (The constant in Lemma 4.16 is `C_2^♭`, because for fixed `λ_i, ℓ` and `θ -> 0` the quantities in (4.21) for `ḡ_θ` in the shell and for `ĝ_θ` near the face converge uniformly to those of the flat metric in the coordinates `f_∘(p)+rν_∘(p)`, `|r| <= 3θ`; for `Δρ` this follows from Lemma 4.14(c). The number `τ` is at most `Cθ`, and `τ²k^{♭}{}''(0) <= C²C_9^♭θ` is small.)
(2) `y` is `j`-near to `p ∈ Σ_i ∩ U_2^♭`. Then `Δφ^{(i)} >= 0`, and by (4.38), (4.39) with `C_{15} >= C_7+1` the sum `8ΔΦ+R(ḡ_j)w` is nonnegative (`ρ'_i = 0` near the shell). It is positive near `∂P_θ`.
(3) `y ∈ W_i` is not `j`-near to a point of `S^2`. Then `ḡ_j = ĝ_θ = g_0+O(θ)1_{supp 𝔥}`. Where `ρ(y) <= ρ_1^♭`, `Δ(q_ik^♭κ^♭) >= 0` by Lemma 4.16, for `ĝ_θ`; elsewhere this is at least `-C_3^♭1_{𝒵_i^♭}` for small `θ`. With (4.35) `8θΔφ^{(i)} >= -8θC_3^♭Λ^♭ρ'_i-Cθ²1_{supp 𝔥}`. By (4.37), `R(ḡ_j)w >= θρ_{i,ℓ}-C_7θ²1_{supp 𝔥} >= 10Λ_0θρ'_i-C_7θ²1_{supp 𝔥}`. With (4.39), where `C_{15}` is larger than the sum `C+C_7` of these constants,

    8ΔΦ+R(ḡ_j)w >= ( 10Λ_0-8C_3^♭Λ^♭-C_{16}θ )θρ'_i >= 0      for small `θ`.

*Step 4.* The function `f` is defined by (4.25) and (4.27), with the present coordinates `(p,r)` in the shell. In Lemma 4.19 the flat metric `g_0` is replaced by `ĝ_θ` in the comparison (4.28), and `Hess_{ĝ_θ}ζ = Hess_{g_0}ζ+O(θ)`; so the lemma holds. In the same way `tr_{ker df}Hess_{ĝ_θ}f >= ½a-Cθ` in the cavities, where `χ = 1`. Finally `|dΦ| <= C_{11}ε+Cθ`, where `C_{11}` is the constant of (4.24) for `φ^{(0)}`. So with `a = εA_1`, `A_1 = 8C_{14}` as in 4.12, (4.31) holds for small `θ`; and (4.32) holds without change.

*Steps 5 and 6.* By Lemma 4.18 and (4.31), `R(g_P)` and `tr_{ker df}Hess_{g_P}f` are positive at all points of `∂P_θ` over `S^2 \ 𝒱''`. This is all that was used in Step 5 about the part of `∂P` over `S^2 \ int 𝒱'`; and at the heights of `I_0`, and over `𝒱`, nothing has changed. So the proof is completed as in 4.12. ∎

*Numerical check.* `code/small_overlap_check.py` tests the formulas of 4.12 in floating-point and truncated Taylor arithmetic: (4.28) and (4.29); the equation (4.13), the trace in Lemma 4.14(c) and the trace in Lemma 4.19 for the actual collar metric (2.1)-(2.3), with random local data and `θ = 10^{-2}, 10^{-3}, 10^{-4}` (the errors decrease linearly in `θ`); the identity behind (4.26); Lemma 4.16 on a grid, also for the profile `k^♭` of 4.13; the estimate (4.19) for an explicit metric; and (4.30). `code/small_overlap_mu_check.py` tests the bounds (a), (b), (c), (e) of Lemma 4.14, for the collar of 4.13 with `μ ≠ 0`, compared with `ĝ_θ`. This is not a part of the proof.

### 4.14 One long bar is enough (Theorem 8)

In Theorem 6(b), (c) the closed level sets of `f` leave the body at an end, and they enter it again at another end or at an elliptic cap. In this section we show that both can happen at a straight round bar, if it is long enough. Then nothing has to be assumed about the rest of the body, except `H > 0`.

**Bars.** A *bar of radius `ϱ` and length `2Λϱ`* of `B̄` is an open subset of `B̄` that is isometric to

    {(x,y,h) ∈ R^3 : x²+h² <= ϱ², |y| < Λϱ}

with the Euclidean metric. So it is a straight round cylinder, which is joined to the rest of the body at `|y| = Λϱ`. The coordinates `(x,y,h)` always have this meaning; `h` is called the height.

**Theorem 8.** *There is an absolute constant `Λ_*` such that the following holds. Let `F` be not injective, let `H > 0`, and suppose that one of the following conditions is satisfied.*

*(a) `B̄` has an end `E` with the cross-section `O` (see 4.7), and a bar of radius `ϱ` and length `2Λϱ` that is disjoint from `E`, where `Λ > 6` and `|O| <= 3(Λ-4)ϱ²`.*

*(b) `B̄` has a bar of radius `ϱ` and length `2Λ_*ϱ`, for some `ϱ > 0`.*

*Then for every `η > 0` the data `(γ,H)` of `F` have an exterior `(M,g)` with `m_ADM(g) < η` in which no immersed minimal sphere, of any area and index, encloses `∂M`. Consequently `m_B(γ,H) = 0` in the sense of Section 0, and no exterior of `(γ,H)`, static or not, attains it.*

*Which `F` are covered.* *One straight round arm:* suppose that an open subset of `B̄` is isometric to `K ∩ {y > 0}`, where `K ⊂ {x²+h² <= ϱ²}` is a compact set that contains all points with `x²+h² <= ϱ²` and `0 <= y <= Λ_1ϱ`, `Λ_1 > 12`. So the body has a straight round arm that is longer than `12ϱ`, with a tip of any shape in the continuation of the cylinder. Then (a) holds: let `6 < Λ < Λ_1/2`; the part with `0 < y < 2Λϱ` is a bar, and the part with `y > 2Λϱ` is an end of type (E1) with `a_K = 0`, and `|O| = πϱ² < 6ϱ² < 3(Λ-4)ϱ²`. (In Theorem 6(b) two arms were needed; but they could be short and curved.)
*One long bar between two arbitrary parts of the body:* in (b) no end is needed; for example, `B̄` may consist of two parts of any shape, whose images overlap, and of a long bar between them, with `H > 0` everywhere, also where the bar is attached (for `F` to be an immersion it does not matter whether the image of the bar crosses the images of these parts). The constant `Λ_*` is not computed: our proof gives `Λ_* = Y_1+3610`, where `Y_1` depends on numbers in the proof of Lemma 4.23 of which we only show that they exist. This value is larger than `4000`; we have not tried to find a small one.
By the gluing theorem quoted in 4.7, *one* bar, as short and thin as we like (but longer than `12` times its radius) and attached at one given point of `∂B`, is enough to give a body with `H > 0` the property (a). As in Theorem 6, the topology of `M` is free, `M` has two additional handles, only single minimal spheres are considered, and surfaces of genus `>= 1` that enclose `∂M` are not excluded. We do not discuss small perturbations of bars here.

*Idea.* We use the method of 4.7-4.11: `B̄` is contained in a flat manifold `T` with mean convex boundary, the pocket is the smoothed double `N_0` of `T` without `B`, and we need a function `f` with property (P) on it. *Entrance:* the cross-sections of a bar in the direction of its axis are too small, compared with those of a general end. But a long bar has a large shadow in the direction of `h`. So we attach a tube to the bar from above, whose cross-section is almost the rectangle `{|x| < ϱ, |y| < (Λ-4)ϱ}`: a chimney that stands on the bar. The planes `{h = const}`, moving downwards, enter the mirror image of the body through the chimney. The area of the cross-section is as large as we like, if the bar is long. *Exit:* in case (a) the exit is the given end, as in 4.11. In case (b) we attach to the bar a much larger chimney, which contains a part of the bar in its interior. The level sets of `f` are first the cross-sections `{y = const}` of the bar, which move from both sides towards this chimney; inside they turn, like doors whose hinges are the lines `{y = ±Y, h = 12}`, until they are almost horizontal; the two families meet below the bar, at the bottom of the chimney, and then they leave the bar upwards, as one family of closed surfaces. The turning surfaces are saddles; their curvature in the direction of `x` has the good sign and pays for the curvature in the direction of `y`. The part of the body on the other side of this exit needs no entrance: there `f` can be constant, since a constant function has property (P).
As in 4.11 we have to construct the objects in (Z0)-(Z3) of Section 4.9. The proof in 4.10 is formulated for Theorem 6, but it uses only (Z0)-(Z3); so it proves Theorem 8, too. It does no harm that `f` is constant on an open set: in 4.10 `f` enters only through its continuous lifts, property (P), and (Z2), (Z3); and by (Z2) the constant value does not lie in `G(I_0)`.

**Three tools.** *The regularised maximum.* Let `κ_1 >= 0` be an even smooth function on `R` with support `[-1,1]`, positive on `(-1,1)`, with `∫κ_1 = 1`. For `ε > 0` and `v ∈ R^m` let

    max_ε(v_1,…,v_m) = ∫_{R^m} max_i(v_i+εz_i) κ_1(z_1)⋯κ_1(z_m) dz.

This is a smooth convex function of `v`, nondecreasing in each variable, with `max_ε(v+c(1,…,1)) = max_ε(v)+c` and `max v_i <= max_ε(v) <= max v_i+ε`. Let `p_i = ∂_imax_ε(v)`; so `p_i >= 0` and `Σp_i = 1`. If `v_i < max_jv_j-2ε`, then `max_ε` does not depend on `v_i` near `v`, and `p_i = 0`; we say that `v_i` is *inactive*, otherwise *active*. If only `v_1` and `v_2` are active, then `max_ε(v) = v_2+ε𝗆((v_1-v_2)/ε)` with a smooth convex function `𝗆`, `𝗆'' = κ_1*κ_1 > 0` on `(-2,2)`, and `p_1 = 𝗆'`. For smooth functions `u_1,…,u_m` and `U = max_ε(u_1,…,u_m)` we get

    ∇U = Σp_i∇u_i,      D²U >= Σp_iD²u_i.                    (4.40)

*Mean curvature of level sets.* Let `𝒞(q) = |q|²Id-q⊗q`, a nonnegative quadratic form that depends on `q ∈ R^3`. If `∇U = q ≠ 0`, the mean curvature of `{U = const}` with respect to the normal `q/|q|` is `|q|^{-3}tr(𝒞(q)D²U)`. Note that `tr(𝒞(q)e⊗e) = |q×e|²` for `e ∈ R^3`. By (4.40)

    tr(𝒞(q)D²U) >= Σp_i tr(𝒞(q)D²u_i),      q = Σp_i∇u_i.                    (4.41)

For a wall `{|x| = 1-w(y,h)}`, i.e. `U = |x|+w`, this is `tr(𝒞_2(∇w)D²w)` with `𝒞_2(p) = (1+|p|²)Id-p⊗p >= Id`, `p ∈ R²`. So for a tangent vector `e` of the `(y,h)`-plane

    tr(𝒞_2(p) e⊗e) = |e|²+|p∧e|² ∈ [|e|², (1+|p|²)|e|²],      p∧e = p_1e_2-p_2e_1.                    (4.42)

*A rounded quadrant.* Let `𝖱 ⊂ [0,∞)²` be a closed convex set with smooth boundary that coincides with `[0,∞)²` outside of `[0,1)²`; it is fixed in the whole section. For `v ∈ R² \ 𝖱` let `d(v)` be the distance from `v` to `𝖱` and `v_p` the nearest point of `𝖱`; on `𝖱` we put `d = 0`. Then `d` is smooth on `R² \ 𝖱`, and there

    v = v_p-d(v)(sin φ,cos φ),   ∇d = -(sin φ,cos φ),   0 <= φ <= π/2,   D²d = k_d e⊗e,   e = (cos φ,-sin φ),   0 <= k_d < 1/d.                    (4.43)

For the boundary of `𝖱` is a convex curve with outer normals `-(sin φ,cos φ)`, `0 <= φ <= π/2`, and the parallel curve at the distance `d` of a curve with the curvature `k_0 >= 0` has the curvature `k_0/(1+dk_0)`. If the first coordinate of `v_p` is greater than `1`, then `φ = 0`; this is the case if the first coordinate of `v` is greater than `1`. If the second coordinate of `v_p` is greater than `1`, then `φ = π/2`; and this is the case if the second coordinate of `v` is greater than `1`.

**Lemma 4.21 (a chimney on a bar).** *Let `Y_c >= 4` and `𝖲 = {(x,y,h) : x²+h² <= 1, |y| <= Y_c+2}`. There are numbers `0 < h_0 < 1 < h_3` and a closed set `𝖪 ⊂ {|y| <= Y_c+2}` with the following properties.*

*(i) `𝖲 ⊂ 𝖪`; and `𝖪` coincides with `𝖲` in `{h <= h_0}` and in `{|y| >= Y_c+1}`. For every `h'` the set `𝖪 ∩ {h <= h'}` is compact.*

*(ii) In `{|y| < Y_c+2}` the boundary of `𝖪` is a smooth surface, which has positive mean curvature with respect to the outer normal `n`; and `<n,∂_h> >= 0` at its points with `h >= 0`.*

*(iii) `𝖪 ∩ {h >= h_3} = Q_𝖪 × [h_3,∞)`, where `Q_𝖪 ⊂ R²` is a compact convex disc whose boundary is smooth with positive curvature. It is symmetric with respect to `x ↦ -x`, and `|Q_𝖪| >= 3.8Y_c-8.5`.*

*Proof.* *The functions.* Let `g(s) = 1-(1-s²)^{1/2}` for `0 <= s <= 1` and `g(s) = 0` for `s <= 0`. So the wall of the bar is `{|x| = 1-g(h)}` for `0 <= h <= 1`; and `g' = s(1-s²)^{-1/2}`, `g'' = (1-s²)^{-3/2} >= 1` on `(0,1)`. Let

    s_±(y,h) = 3-d(±y-Y_c,h-3),      𝖣 = {(y,h) : |y| <= Y_c+2, h >= 0, s_+ <= 1, s_- <= 1}.

On `𝖣` the distances are at least `2`, so `s_±` are smooth near `𝖣`, with `|∇s_±| = 1` and `∂_hs_± = cos φ >= 0`, by (4.43). Moreover:
- As `𝖱 ⊂ [0,∞)²`, we have `s_± <= h` for `0 <= h <= 3`, and `s_± <= 3-Y_c±y`. So `s_+ > 0` only if `y > Y_c-3`, and `s_- > 0` only if `y < -(Y_c-3)`; at most one of them is positive.
- If `±y >= Y_c+1` and `0 <= h <= 3`, then `s_± = h`. If `h >= 4` and `±y < Y_c`, then `s_± = 3-Y_c±y`.
- There is a constant `c_𝖱 ∈ (0,1)` such that `s_± <= h-c_𝖱` for `±y <= Y_c`, `0 <= h <= 1`. For `d` is nonincreasing in the first variable, and `d(0,h-3) > 3-h`, because `(0,0) ∉ 𝖱`.

Let `e_0 = 1/40` and `h_3 = 2Y_c+6`. Let `r: R -> R` be a smooth convex function with `r = 0` on `(-∞,0]`, `r'' <= 1`, and `r(v) >= (v-1)²/2` for `v >= 1`; so `r' <= v` and `r <= v²/2` for `v >= 0`. For a small `h_1 ∈ (0,c_𝖱/2)` and a small `k_1 > 0` let `w_1` be a smooth function on `[0,h_3+1]` with

    w_1 = g  on `[0,h_1]`,      w_1 < g  on `(h_1,1]`,      w_1'' >= k_1,      w_1 <= e_0/2;

it exists, since `w_1''` may decrease from `g''` to `k_1` in a short interval after `h_1`. Let

    w_2(y,h) = e_0(1+y²/Y_c²)-(e_0/Y_c²)r(h_3-h).

For `h <= 1`, `|y| <= Y_c+2` we have `r(h_3-h) >= (h_3-2)²/2 = 2(Y_c+2)²`, so `w_2 <= e_0(1-(Y_c+2)²/Y_c²) < 0`. For `h >= h_3-1` we have `w_2 >= e_0(1-1/(2Y_c²)) >= 0.9e_0`. And `w_2 <= e_0(1+(Y_c+2)²/Y_c²) <= 3.25e_0 < 0.09` for all `|y| <= Y_c+2`.
Let `χ_c(y)` be a smooth even function with values in `[0,1]`, `χ_c = 0` for `|y| <= Y_c-1`, `χ_c = 1` for `|y| >= Y_c`. Let `h_0 = h_1/2`, let `e' > 0` be small, and `ε = e'/4`. On `𝖣 ∩ {h >= h_0}` let

    ŵ = max_ε(w_1-e'χ_c, w_2, g(s_+), g(s_-)),   where the first argument is omitted for `h >= h_3`.

Let `χ(h)` be a smooth function with values in `[0,1]` which is `0` for `h` near `h_0` and `1` for `h` near `h_1`, and let

    w = g(h)  for `h <= h_0`,      w = (1-χ(h))g(h)+χ(h)ŵ  for `h_0 <= h <= h_1`,      w = ŵ  for `h >= h_1`,

    𝖪 = {|y| <= Y_c+2, h <= 0, x²+h² <= 1} ∪ {(y,h) ∈ 𝖣, |x| <= 1-w(y,h)}.

*Smoothness.* Let `e'` be small. For `h_3-1 <= h <= h_3` the first argument of `ŵ` is at most `e_0/2`, and `w_2 >= 0.9e_0`; so the first argument is inactive there and can be omitted. For `h_0 <= h <= h_3` the first argument is at least `g(h_0)-e'`; so `g(s_±)` is inactive where `s_±` is nonpositive or close to `0`; for `h >= h_3` this holds because of `w_2 >= 0.9e_0`. Hence `ŵ` is smooth where `s_± < 1`. If one of the numbers `s_±` is at least `1/2`, then `h >= 1/2`, `g(s_±) >= g(1/2) > 0.13`, and all other arguments are at most `0.09`; so only `g(s_±)` is active, and `w = g(s_±)`. So there the wall is the surface `{x²+s_±² = 1}`, which is smooth also at `x = 0`, where `s_± = 1`. For `h` near `0` the wall is `{x²+h² = 1}`.

*Proof of (i).* We show `ŵ <= g(h)` for `h_0 <= h <= 1`, with equality if `|y| >= Y_c+1`; the other claims are clear, because for `|y| >= Y_c+1` we have `𝖣 = {0 <= h <= 1}`. Note that `g(h) >= g(h_0) > 2e'`, that `w_1 <= g(h)` and `w_2 < 0`. Let `|y| >= Y_c`. Then `w_1-e'χ_c`, `w_2` and one of the numbers `g(s_±)`, which is `0`, are at most `g(h)-e' = g(h)-4ε`, and the last argument is at most `g(h)`. So `ŵ <= max_ε(g-4ε,g-4ε,g-4ε,g) = g`. If `|y| >= Y_c+1`, the last argument is `g(h)`, and we have equality. Now let `|y| <= Y_c`. If `h <= c_𝖱`, then `g(s_±) = 0`, only the first argument is active, and `ŵ = w_1-e'χ_c <= g(h)`. If `c_𝖱 <= h <= 1`, then all arguments are at most `max(w_1(h),g(h-c_𝖱))`; this is smaller than `g(h)` by a constant that does not depend on `e'`. So `ŵ <= g(h)`, if `e'` is small.
*Proof of (ii): the mean curvature.* For `h <= h_0` it is `1`. On the surface `{x²+s² = 1}`, `s = s_± >= 1/2`, let `U = (x²+s²)/2` and `q = ∇U = x∂_x+s∇s`, `|q| = 1`. By (4.43) `D²U = ∂_x⊗∂_x+∇s⊗∇s-sk_de⊗e`, where `∂_x, ∇s, e` are orthonormal. So the mean curvature is

    tr(𝒞(q)D²U) = tr D²U-D²U(q,q) = (2-sk_d)-(x²+s²) = 1-sk_d >= 1/2,

because `k_d < 1/d = 1/(3-s) <= 1/2`.
Now consider the points with `h >= h_0` and `s_+, s_- <= 1/2`. Let `p ∈ R²` be any vector with `|p| <= 2/3`. By (4.42) the arguments of `ŵ` that are active there satisfy

    tr(𝒞_2(p)D²(w_1-e'χ_c)) >= w_1''-2e'|χ_c''| >= k_1/2,
    tr(𝒞_2(p)D²w_2) >= (e_0/Y_c²)(2-(1+|p|²)r'') >= e_0/(2Y_c²),
    tr(𝒞_2(p)D²g(s_±)) >= g''(s_±)-(1+|p|²)g'(s_±)k_d >= 1-2·0.58/2.5 > 1/2,

since `D²g(s) = g''∇s⊗∇s-g'k_de⊗e`, `g'(1/2) < 0.58` and `k_d < 1/(3-s) <= 1/2.5`. So `tr(𝒞_2(p)D²ŵ) >= c_3` with a constant `c_3 ∈ (0,1)` that does not depend on `e'`; this follows as (4.41), because `𝒞_2(p) >= 0`. The gradients of the arguments are bounded by `0.6`: `w_1' <= w_1(h_3+1)-w_1(h_3) <= e_0/2` for `h <= h_3` by convexity, `e'|χ_c'|` is small, `|∇w_2| <= (e_0/Y_c²)(2(Y_c+2)+h_3) < 0.05`, and `g'(s_±) < 0.58`. Hence `|∇ŵ| <= 0.6`. For `h >= h_1` we can put `p = ∇ŵ = ∇w`, and the mean curvature of the wall is positive.
Let `h_0 <= h <= h_1`, and `z = g(h)-ŵ`; so `w = g-χz`. By (i), `z >= 0`; and `ŵ >= w_1-e'χ_c >= g-e'`, so `z <= e'`. *We have `|∇z| <= Ce'^{1/2}`, where `C` does not depend on `e'`.* For `∇z` is a convex combination of the gradients of the functions `g(h)-u`, where `u` runs through the active arguments. For `u = w_1-e'χ_c` this is the gradient of `e'χ_c`. `w_2` is inactive. The function `z_± = g(h)-g(s_±)` is nonnegative and of class `C^{1,1}` for `0 < h < 3/4`, `|y| <= Y_c+3`, so `|∇z_±|² <= C max(z_±,z_±²)` for `h_0 <= h <= h_1`; and where `g(s_±)` is active, we have `z_± <= e'+2ε`. This proves the claim. Now

    D²w = (1-χ)g''∂_h⊗∂_h+χD²ŵ-χ''z∂_h⊗∂_h-χ'(∂_h⊗∇z+∇z⊗∂_h),

and with `p = ∇w`, `|p| <= 2/3`, we get `tr(𝒞_2(p)D²w) >= (1-χ)+χc_3-C(e'+e'^{1/2}) > 0` for small `e'`.
*The sign of `<n,∂_h>`.* On the wall `{|x| = 1-w}` this is the sign of `∂_hw`. For `h <= h_0` it is `g'(h) >= 0`. The derivatives of all arguments of `ŵ` with respect to `h` are nonnegative, because `w_1' >= 0`, `r' >= 0`, `∂_hs_± >= 0`; so `∂_hŵ >= 0`. For `h_0 <= h <= h_1` we have `∂_hw = g'(h)-χ'z-χ∂_hz >= g'(h_0)-C(e'+e'^{1/2}) > 0`. On `{x²+s_±² = 1}` the sign is that of `s_±∂_hs_± >= 0`.
*Proof of (iii).* For `h >= h_3` we have `w = max_ε(e_0(1+y²/Y_c²), g(s_+), g(s_-))` with `s_± = 3-Y_c±y`, and `𝖣 = {|y| <= Y_c-2}`; this does not depend on `h`. So `𝖪` is there the product of `Q_𝖪 = {|y| <= Y_c-2, |x| <= 1-w(y)}` with `[h_3,∞)`. `Q_𝖪` is compact, connected and symmetric, its boundary is a smooth closed curve, and by (ii) its curvature is positive. So `Q_𝖪` is a convex disc. For `|y| <= Y_c-3` we have `g(s_±) = 0`, hence `w = e_0(1+y²/Y_c²)`; this part of `Q_𝖪` has an area of at least `4(Y_c-3)(1-4e_0/3) = (58/15)(Y_c-3)`. For `Y_c-3 <= |y| <= Y_c-2` we have `w <= max(g(s),2e_0)+ε <= g(s)+2e_0+ε` with `s = |y|-(Y_c-3) ∈ [0,1]`; this part has an area of at least `4(π/4-2e_0-ε) >= 2.9`. The sum is at least `3.8Y_c-8.5`, since `Y_c >= 4`. ∎

**Proof of Theorem 8 in case (a).** We repeat the construction of 4.11 with `E_1 = E`, and with a chimney in place of the tube `𝒯_2`. Everything in 4.11 that concerns only the end `E_1` is used without change: its tube `𝒯_1`, the last cross-section `Q_1 ⊂ Ō`, the numbers `l, l_±, q_0, t_5`, and the functions `f_3` and `f_5`. (For this reason we do not normalise `ϱ` by a dilation: the recipe for the constant `ε_*` in (E1) is not invariant under dilations.)

*The manifold `T_0`.* As `Λ > 6`, we have `3(Λ-4) < 3.8(Λ-2)-8.5`. So there is a number `Y_c` with `4 <= Y_c < Λ-2` and

    |Q_1| <= |O| < (3.8Y_c-8.5)ϱ² <= ϱ²|Q_𝖪|,

where `𝖪`, `Q_𝖪`, `h_0`, `h_3` belong to `Y_c` as in Lemma 4.21. We attach the set `ϱ𝖪 = {ϱp : p ∈ 𝖪}` to the bar. It has the properties in Lemma 4.21, if all lengths there are multiplied by `ϱ`. Let `a_3 = ϱh_3` and `a_4 = ϱ(h_3+1)`. The coordinates `(x,y,h)` of the bar can be chosen such that they preserve the orientation (replace `x` by `-x`). Let `O^θ` be a family of discs as in 4.11 that connects `Q_1` with `ϱQ_𝖪`. For `0 < α < 1` let `L = t_5+1/α+a_4`. The handle `𝖧_0 = {0 < t < L}` is `𝒯_1` for `t <= t_5`; it is `{x ∈ O^{α(t-t_5)}}` with `ℓ = 1` for `t_5 <= t <= t_5+1/α`; and for `t >= t_5+1/α` it is the set `ϱ𝖪 ∩ {0 < h <= a_4}`, where the point `(x,y,h)` of `ϱ𝖪` corresponds to the point `((-x,y),t)` with `t = L-h`. This map preserves the orientation, and `Q_𝖪` is symmetric; so the parts fit together.
Remove from `B̄` the points of `E_1` with `t_1 >= l` and the points of the bar with `|y| <= (Y_c+3/2)ϱ`. The handle `𝖧_0` and the set `ϱ𝖪 ∩ {h <= 0}` fit together along `{h = 0}`; we glue the union of them to the rest along `{0 < t_1 < l}` and `{(Y_c+3/2)ϱ < |y| < (Y_c+2)ϱ}`, where it coincides with `B̄` (of `ϱ𝖪` we use only the points with `|y| < (Y_c+2)ϱ`). The result is a compact oriented flat manifold `T_0` with smooth boundary, and `B̄ ⊂ T_0`, because `𝒯_1` contains `K_1 ∩ {t_1 > 0}` and `ϱ𝖪` contains the part `ϱ𝖲` of the bar. For small `α` the mean curvature of `∂T_0` is positive, by Lemma 4.21(ii) and as in 4.11. Let `T^+`, `T`, `N_0`, `ξ` be as in 4.11, with parameters `δ, δ_1`. This is (Z0). We regard `h = L-t` also as a function near `ϱ𝖪` in `T^+`; there `n` is constant along the normals of `∂T_0`.

*The gate.* The part `𝖲_+ = {x²+h² = ϱ², h > 0, |y| < (Y_c+2)ϱ}` of `∂B` is an open disc, with the coordinates `y` and the angle in the `(x,h)`-plane. By Lemma 4.21(i) `∂T_0` contains the subset `𝖲_0 = 𝖲_+ ∩ ({h < h_0ϱ} ∪ {|y| > (Y_c+1)ϱ})`, a neighbourhood of the boundary of this disc. Let `Γ_- ⊂ 𝖲_0` be a smooth closed curve that bounds a disc `D_- ⊂ 𝖲_+` which contains `𝖲_+ \ 𝖲_0`. Let `u` be a smooth function on a neighbourhood of `Γ_-` in `𝖲_0`, without critical points, with `u = 0` on `Γ_-` and `u < 0` in `D_-`, and let `u_* > 0` be such that `{|u| <= u_*}` is a compact annulus in `𝖲_0`. The open annulus `𝒜` is now the complement in `S^2` of the disc `Δ_1 = {t_1 >= l}` and of the closed disc `Δ_- ⊂ D_-` that is bounded by the curve `{u = -u_*/2}`. Let `φ: 𝒜 -> R` be a smooth function without critical points and with (4.10b), where `t` stands for `t_1`. Near `𝖲_0` the surface `∂T` consists of the points `q+δ_1n(q)`, `q ∈ 𝖲_0`; there we put `u(q+δ_1n(q)) = u(q)`, if `|u(q)| < u_*`, and from there `u` is extended to `∂T` as in 4.11. With these objects the function `φ̂`, the set `𝒲 ⊂ ∂T` with the gate `{-u_1 < u <= 0}`, the coordinate `b`, the set `𝒰` and the shell are defined as in 4.11 (with `Γ_-` in place of `Γ_2`). Over `𝒲` the wall of `T_0` is a part of `∂B`; so there is no `ε_1`, and (4.10c)-(4.10e) hold with `δ_1` in place of `u_1²+δ_1`, as in case (c) of Theorem 6.

*The functions `f_4` and `f_2`.* Let `T_m = T_0 \ 𝖧_0`, and let `W ⊂ T^+` be the union of `{0 < t < l_+}`, of the points near `T_m` that do not belong to the handle, and of the *lower part of the chimney*, `{L-a_4 < t < L}`. As in 4.11, `F` extends to an isometric immersion `F^+: W -> R^3`; on the lower part of the chimney it is the Euclidean motion that agrees with `F` on the bar. So there is an affine function `ζ_2` of `F^+` with `ζ_2 = -h` on the bar and on the lower part of the chimney. Let `C_2 >= a_4` be a bound for `|ζ_2|` on `W`, and `λ = εu_1/(16C_2)`. Let

  `f_4 = λζ_2∘ξ` at the points of `N_0 \ B` over `W` which belong to `T'`; and also at those points over the lower part of the chimney which belong to the edge and satisfy `u < 0`, or which belong to `T`, but not to the part `{u >= 0}` of the shell;
  `f_2 = λ(𝔠-L)` at all points of `N_0 \ B` over `{t_5-1 < t < L-a_3}`.

As before, `𝔠` is the function of Lemma 4.12 (with `t-t_5` in the role of `t`, and `t_5` added) over the part of the handle that belongs to the family `O^θ`, and `𝔠 = t` elsewhere. So `f_2 = f_4 = -λh` over `{L-a_4 < t < L-a_3}`. The functions `f_1`, `f_3`, `f_5` are defined as in 4.11.
*They have property (P).* For `f_1, f_2, f_3, f_5` this is Lemma 4.13. For `f_4` note that `D²ζ_2 = 0`. On the faces `A = 0`, so `Hess f_4 = 0`. At the points of the edge over the chimney with `u < 0` we have `h > 0`, hence `<∇ζ_2,n> = -<∂_h,n> <= 0` by Lemma 4.21(ii), so `ν_0(ζ_2) <= 0`, and by (4.5)

    tr_ΠHess f_4 = -λν_0(ζ_2)tr_ΠA >= 0      for every plane `Π`.                    (4.44)

So the first case of Lemma 4.11(ii) applies; critical points of `f_4` do no harm here.

*The parameters.* The set `𝖪`, the discs `O^θ`, and `Γ_-`, `u`, `u_*`, `φ`, `C_2` depend only on `F`, `E` and `Y_c`; they are fixed first. (`ε` is now the parameter of `f_1`, not the number `e'/4` in the proof of Lemma 4.21, and `φ` is the function on `𝒜`, not the angle in (4.43).) The parameters are chosen as in 4.11: first `ε_5` (if `E` is an arm), then `C_4` and `ε`, then `u_1 <= u_*/2`, `δ` and `δ_1`; at last `α`, such that Lemmas 4.12 and 4.13 apply and `1/α > C_2`. There is no `ε_1`, and the condition on `C_5u_1²J_ε` is not needed. Then the claims (1)-(3), (5), (7) of 4.11 hold, with the same proofs, and instead of (4) and (6) we have

  (4') `|f_4| <= λC_2 = εu_1/16`, wherever `f_4` is defined.

*The function `f`.* Let `t_c = t_5`, `ω = f_3(t_c)-f_2(t_c)`, and define `f̃` and `f` as in 4.11, i.e. as the maximum of those of the functions `f_1,…,f_5` that are defined, where `f_2` is omitted for `t < t_c` and `f_3` for `t > t_c`.
*At every point of `N_0 \ B` at least one function is defined.* On `T'` this is clear. At a point of the edge `f_1` is defined if the foot point belongs to `𝒲`; otherwise the foot point belongs to the wall of the handle, with `t >= 7l/8` and `u < 0`, and one of the functions `f_5, f_3, f_2, f_4` is defined. Let `y ∈ T \ B`. Over `𝒯_1` and over the middle part of the handle we argue as in 4.11. Over the lower part of the chimney `f_4` is defined, or `y` belongs to the part `{u >= 0}` of the shell, where `f_1` is defined. Elsewhere `T_0` coincides with `B̄`, and `y` belongs to the shell.
*`f` is continuous and has property (P).* Again we check that at each boundary point of the domain of one of the functions another one is defined and larger, or that the function is continued by an equal one. For `f_3` and `f_5`, and for the other functions near `𝒯_1`, this was done in 4.11. `f_2` and `f_4` continue each other over `{L-a_4 < t < L-a_3}`, and `f_4` is defined on `T'` on both sides of `{h = 0}`. The other boundary points of the domain of `f_4` are the points of the edge and of `T` with `u = 0`, and the points of `T'` near the edge with `u >= 0`; there `f_1` is larger by (1) and (4'). `f_1`: at `b = -d_1` and at the end `u = -u_1` of the gate `f_4` is defined, and it is larger by (3), (2) and (4').
*The blocked levels.* The interval `I_0`, the surface `Σ` and the sets `O'`, `𝒦` are chosen in `𝒯_1` as in 4.11, and `G = f_3`. So (Z3) holds, and the values of `f̃` in `G(I_0)` are attained only over `I_0`. All values of `f̃` lie between `f_2(t_c)` and `f_3(t_c)`: the upper bound is proved as in 4.11. For the lower bound we have `f_2(t_c) = -λ(L-t_5) < -λC_2 = -εu_1/16`, while `f_2 > f_2(t_c)` for `t > t_c`, `f_4 >= -εu_1/16`, and at the points where neither `f_2` nor `f_4` is defined, `f̃ > 0` by (1), (5) and (7). This proves (Z1) and (Z2). So we have the objects in (Z0)-(Z3), and the proof in Section 4.10 applies. ∎ (case (a))

**Curved leaves at the edge.** In case (b) we need functions whose level sets in `T` are not planes. On the edge of `N_0` the last term of (4.5) must then pay for `D²ζ`. This is possible, because the principal curvature `ϑ'` of the edge in the direction `∂_s` is as large as we like: *in the proof of Lemma 4.9 the constant `C_0 = 2C_K+C_K²/c_0` can be replaced by any larger constant.* (The proof uses only `C_0 >= 2C_K+C_K²/c_0`. In Sections 4.8-4.11 the edge profile enters only through the statements of Lemma 4.9 and the formulas in its proof; so all results remain true.)

**Lemma 4.22.** *Let `T`, `T^+`, `N_0` be as in Lemma 4.9, and let `ζ` be a smooth function on an open set `𝒪 ⊂ T^+` with `dζ ≠ 0` and `tr_{ker dζ}D²ζ >= 0`. Let `𝒲_0` be an open subset of `∂T` such that the points `q+ϱn(q)`, `q ∈ 𝒲_0`, `0 <= ϱ <= δ`, belong to `𝒪` and satisfy*

    <∇ζ,n> <= -c_7 < 0,      |D²ζ| <= K_1.

*If `C_0 > C_K+K_1/c_7`, then `ζ∘ξ` has property (P) on the interior of the set of all points of `N_0` over `𝒪` which belong to one of the faces, or to the edge and have their foot point in `𝒲_0`.*

*Proof.* Let `f = ζ∘ξ`. On the faces `A = 0`, and Lemma 4.11(ii) applies. Consider a point of the edge with the parameter `s ∈ [0,δ]` and with `ξ = q+ϱ(s)n`. We write `ϑ = ϑ(s)`, `κ = cos ϑ`, `ζ_n = <∇ζ,n>`, `∇ζ = Pv+ζ_nn` with `P >= 0` and a unit vector `v ⊥ n`; let `v^⊥` be a unit vector orthogonal to `n` and `v`. The tangent space of `N_0` is spanned by `v, v^⊥` and `∂_s`; and `dξ(v) = v`, `dξ(v^⊥) = v^⊥`, `dξ(∂_s) = κn`. So `df = P<v,·>+κζ_n<∂_s,·>`. Let `𝗐 = (P²+κ²ζ_n²)^{1/2} = |df|`. By (4.5), with `ν_0(ζ) = ζ_n sin ϑ`, for every plane `Π` in this tangent space

    tr_ΠHess f = Σ_e D²ζ(dξ(e),dξ(e)) + |ζ_n| sin ϑ tr_ΠA      (`e` = orthonormal basis of `Π`).                    (4.45)

*The case `𝗐 > 0`, `Π = ker df`.* Then `Π` has the orthonormal basis `v^⊥`, `e = (κζ_nv-P∂_s)/𝗐`. We have `dξ(e) = κ(ζ_nv-Pn)/𝗐 = μ_1ŵ`, where `ŵ = (ζ_nv-Pn)/|∇ζ|` is a unit vector, `v^⊥` and `ŵ` span `ker dζ`, and

    1-μ_1² = 1-κ²(P²+ζ_n²)/𝗐² = P² sin²ϑ/𝗐².

On the vectors orthogonal to `n`, `A` is `sin ϑ` times the shape operator of a parallel surface of `∂T`, whose eigenvalues satisfy `|κ_i^*| <= C_K` and `κ_1^*+κ_2^* >= c_0 > 0` (proof of Lemma 4.9); and `A(∂_s,∂_s) = ϑ' >= C_0 sin ϑ`, `A(∂_s,v') = 0` for `v' ⊥ n`. So

    A(v^⊥,v^⊥)+A(e,e) = A(v^⊥,v^⊥)+A(v,v)+(P²/𝗐²)(ϑ'-A(v,v)) >= (P²/𝗐²)(C_0-C_K) sin ϑ.

With (4.45) we get

    tr_ΠHess f >= tr_{ker dζ}D²ζ - (1-μ_1²)D²ζ(ŵ,ŵ) + |ζ_n|(P² sin²ϑ/𝗐²)(C_0-C_K) >= (P² sin²ϑ/𝗐²)[c_7(C_0-C_K)-K_1] >= 0.

The set `{𝗐 > 0}` is open; so by the second case of Lemma 4.11(ii), `f` has property (P) there.
*The case `𝗐 = 0`.* Then `P = 0` and `κ = 0`; so `sin ϑ = 1`, and `ker dζ` is spanned by `v` and `v^⊥`. By (4.5), `Hess f` is on this plane equal to `D²ζ+|ζ_n|A`. So it has there a trace of at least `|ζ_n|c_0 > 0`, and its two eigenvalues are at least `-K_1-|ζ_n|C_K`. Further `Hess f(∂_s,∂_s) = |ζ_n|ϑ' >= |ζ_n|C_0 > |ζ_n|C_K+K_1`, and `Hess f(∂_s,v') = 0` for `v' ⊥ n`. Hence the sum of any two eigenvalues of `Hess f` is positive. By continuity this remains true in a neighbourhood of the point; there `tr_ΠHess f > 0` for all planes `Π`, and the first case of Lemma 4.11(ii) applies. As property (P) is local, the lemma is proved. ∎

**The exit on a bar.** Let `Y = 400` and

    U_0 = x²-2-h,      U_± = 6+x²/4-d(±y-Y,h-8),      V_± = ±x-3.9+y²/(10Y²),
    U = max_ε(U_0,U_+,U_-,V_+,V_-),      𝖷_0 = {|y| <= Y+2, U <= 0}

with a small number `ε ∈ (0,1/100)`; `U` is considered only at points where both distances are positive (where `U <= 0` they are at least `6`). So `𝖷_0` is a trough `{h >= x²-2}`; it is covered by a roof `{h <= 2-x²/4}` for `|y| >= Y+1`; the roof is bent upwards near `|y| = Y`, and becomes the pair of walls `{|y| = Y-6-x²/4}` of a high shaft.

    ζ_a = Y-24-|y|   for `|y| > Y-1`,      ζ_c = (h-11)/2   for `h > 10`,
    ζ_b = -(12-h-x²/400)/G(y),   G(y) = (Y²-y²)/(2Y),   for `|y| < Y-1/4` and `h < 11`.                    (4.46)

The level sets of `ζ_a` and `ζ_c` are planes; those of `ζ_b` are the graphs `h = 12-x²/400-σG(y)`, `σ > 0`, whose closures all contain the two curves `{y = ±Y, h = 12-x²/400}`.

**Lemma 4.23.** *If `ε` is small enough, there are a number `Y_1 > Y+2` and a closed connected set `𝖷 ⊂ {|y| <= Y_1+1}` with `𝖷 ∩ {|y| <= Y+2} = 𝖷_0` and with the following properties.*

*(i) `𝖷` contains the part `{x²+h² <= 1, |y| <= Y_1+1}` of the bar, and coincides with it for `|y| >= Y_1`. For every `h'` the set `𝖷 ∩ {h <= h'}` is compact.*

*(ii) In `{|y| < Y_1+1}` the boundary of `𝖷` is a smooth surface with positive mean curvature with respect to the outer normal `n`.*

*(iii) `𝖷 ∩ {h >= 14} = Q_𝖷 × [14,∞)`, where `Q_𝖷 ⊂ R²` is a compact convex disc whose boundary is smooth with positive curvature, and `|Q_𝖷| < 6200`.*

*(iv) On `𝖷` we have: `h <= 2.35` where `|y| >= Y-1`; `ζ_b > ζ_a` where `|y| = Y-1`, and `ζ_a > ζ_b` where `|y| = Y-1/4`; `ζ_b > ζ_c` where `h = 10`, and `ζ_c > ζ_b` where `h = 11`; and `-15 < ζ_b < 0` where `|y| <= Y-1` and `h <= 11`.*

*(v) `ζ = ζ_a, ζ_b, ζ_c` satisfies `dζ ≠ 0` and `tr_{ker dζ}D²ζ >= 0` on the part of `𝖷` where it is defined. On the corresponding part of the boundary of `𝖷`, `<∇ζ_a,n> <= 0`, `<∇ζ_c,n> <= 0`, and `<∇ζ_b,n> <= -c_7` with a constant `c_7 > 0`.*

The constants `ε, Y_1, c_7` are absolute; the inequalities in (iv) and for `ζ_b` in (v) are strict on compact sets (also if `|y| < Y-1/4`, `h < 11` are replaced by `<=`), so they remain true in a neighbourhood. If `ζ_𝖷` denotes the maximum of those of the functions `ζ_a,ζ_b,ζ_c` that are defined at a point, then by (iv) `ζ_𝖷` is continuous near `𝖷`, and at each boundary point of the domain of one of them another one is defined and larger.

*Proof.* *Facts about `𝖷_0`.* Where `U <= 0`, all five arguments are `<= 0`. So on `𝖷_0`

    x² <= h+2,      |x| <= 3.9,      d(±y-Y,h-8) >= 6+x²/4.                    (4.47)

(1) *If `|y| >= Y-1`, then `h <= 2.35`.* Let `y > 0`. The points `(1,0)` and `(y-Y,0)`, if `y-Y >= 1`, belong to `𝖱`. If `h < 8`, then `36 <= d² <= 4+(8-h)²`, so `8-h >= 32^{1/2} > 5.65`. If `h >= 8`, then `(y-Y,h-8)` has at most the distance `2` from `𝖱`, a contradiction.
(2) *If `h >= 9`, then `φ = π/2`, `k_d = 0` and `U_± = 6+x²/4±y-Y`; if `±y >= Y+1`, then `φ = 0`, `k_d = 0` and `U_± = x²/4-2+h`.* This follows from (4.43).
(3) *Activity.* At a point with `U = 0` the largest argument is at least `-ε`; so every argument that is `< -3ε` is inactive. `V_±` is inactive for `h <= 12`, since `|x| <= 14^{1/2} < 3.75` and `V_± < 3.75-3.9+0.102`. `U_0` is inactive for `h >= 14`, since `U_0 <= 3.9²-16 < -0.7`. If `U_+` is active, then `d(y-Y,h-8) <= 6+x²/4+3ε < 10`, so `y > Y-10`; similarly for `U_-`. So `U_+` and `U_-` are not both active, and the same is true for `V_+` and `V_-`.
(4) *The bar.* Let `x²+h² <= 1`. As `𝖱 ⊂ [0,∞)²`, `d(±y-Y,h-8) >= 8-h`; so `U_± <= x²/4-2+h <= -1`. Further `U_0 <= x²-2+(1-x²)^{1/2} <= -3/4` and `V_± < -2` for `|y| <= Y+2`. Hence `U <= -3/4+ε < 0`, and this part of the bar lies in the interior of `{U <= 0}`.
(5) *`𝖷_0` is connected.* Let `(x,y,h) ∈ 𝖷_0`. As `U` is a convex even function of `x`, the segment from this point to `(0,y,h)` belongs to `𝖷_0`. From there we go to the bar on the line `{x = 0, y = const}`. If `h > 1`, the functions `U_±`, `V_±` do not increase on this way, and `U_0 = -2-h <= -3`; so `U` remains `<= 0` where `U_0` is inactive, and `U <= -3+3ε` where it is active. If `h < -1`, then `U_0 <= 0` is decreasing on this way, and it is the only active function, since `U_± <= -2+h`.

*The mean curvature of `{U = 0}`.* Let `q = ∇U = Σp_i∇u_i` as in (4.40); `p_0, p_±` are the weights of `U_0, U_±`. We have

    ∇U_0 = (2x,0,-1),  D²U_0 = 2∂_x⊗∂_x;      ∇U_+ = (x/2,sin φ,cos φ),  D²U_+ = ½∂_x⊗∂_x-k_de⊗e,  e = (0,cos φ,-sin φ);

for `U_-` the sign of the `y`-components is reversed; `∇V_± = (±1,y/(5Y²),0)`, `D²V_± = (5Y²)^{-1}∂_y⊗∂_y`.
*Let `h >= 9`.* By (2) `D²U_± = ½∂_x⊗∂_x` and `∇U_± = (x/2,±1,0)`; so all five functions are convex. We may assume `y >= 0`; so `U_-` is inactive. By (4.41)

    tr(𝒞(q)D²U) >= (2p_0+½p_+)|q×∂_x|²+(5Y²)^{-1}(1-p_0-p_+)|q×∂_y|².

If `p_0+p_+ > 0`, then `|q×∂_x|² = q_y²+q_h² >= p_+²+p_0² > 0`. Otherwise `q = ∇V_±`, and `|q×∂_y| >= 1`. So the mean curvature is positive.
*Let `h <= 9`.* We may assume `y >= 0`; so only `U_0` and `U_+` can be active, `p_0+p_+ = 1`, and `x² <= 11`. For `q = ∇U_0` we have `tr(𝒞(q)D²U_0) = 2|q×∂_x|² = 2`. For `q = ∇U_+` we have `|q×∂_x| = 1` and `q ⊥ e`, so

    tr(𝒞(q)D²U_+) = ½-k_d(1+x²/4) >= ½-(1+x²/4)/(6+x²/4) = (2-x²/8)/(6+x²/4) > 0.07.                    (4.48)

`∇U_0` and `∇U_+` *are linearly independent where `U_0 = U_+ = 0`:* otherwise `sin φ = 0`, `cos φ = 1` and `x/2 = -2x`, so `x = 0`; but for `φ = 0` the nearest point lies on `{v_2 = 0}`, so `U_+ = x²/4-2+h`, and `U_0 = U_+ = 0` implies `x² = 16/5`. Now suppose that there are `ε_j -> 0` and points `z_j` with `h <= 9`, `y >= 0` on the surfaces `{U = 0}` for `ε = ε_j` at which `tr(𝒞(q_j)D²U) <= 0`. If only one of the functions is active, this contradicts the formulas above; so both are active, and `z_j` lies in a compact set. We can assume `z_j -> z` and `p_+ -> p_∞`. If `p_∞ = 0`, then `q_j -> ∇U_0(z)`, and by (4.41) the limit inferior of `tr(𝒞(q_j)D²U)` is at least `2`. If `p_∞ = 1`, it is at least `0.07` by (4.48). If `0 < p_∞ < 1`, then `U_0(z) = U_+(z) = 0`, and `D²U` contains, in addition to the terms in (4.40), the term `ε_j^{-1}𝗆''(∇U_0-∇U_+)⊗(∇U_0-∇U_+)`, where `𝗆''` is bounded from below by a positive constant, because `𝗆' = p_0` converges to `1-p_∞ ∈ (0,1)`. Its contribution is `ε_j^{-1}𝗆''|q_j×(∇U_0-∇U_+)|² = ε_j^{-1}𝗆''|∇U_0×∇U_+|² -> ∞`. This is a contradiction in all cases. So the mean curvature is positive, and `q ≠ 0`, if `ε` is small enough. We fix such an `ε`.

*The rest of `𝖷`.* Let `Y+1 <= y <= Y+2`. By (2) `U_+ = x²/4-2+h`; so `max(U_0,U_+) >= ½(U_0+U_+) = 5x²/8-2`, while `V_± <= |x|-3.9+0.102` and `U_- <= 6+x²/4-2Y`. For all `x` these are smaller than `5x²/8-2` by more than `1 > 2ε`. So `V_±` and `U_-` are inactive on this whole slice, also where `U < 0`; and the same holds for `y < 0`, with `U_+` and `U_-` exchanged. Hence for `Y+1 <= |y| <= Y+2` we have `𝖷_0 = {(x,h) ∈ J}` with `J = {max_ε(x²-2-h, x²/4-2+h) <= 0}`. This is a compact convex disc with smooth boundary, whose curvature is positive, since the mean curvature of `{U = 0}` is positive; by (4) the closed unit disc lies in its interior. So its support function (with respect to `0`) satisfies `p_J > 1`. Let `χ: [0,1] -> [0,1]` be a smooth nondecreasing function with `χ = 0` near `0` and `χ = 1` near `1`; and for `l_J > 0`, `Y_1 = Y+2+l_J`, `Y+2 <= |y| <= Y_1`, let `J_y` be the convex disc with the support function `p_J-χ((|y|-Y-2)/l_J)(p_J-1)`. Its boundary is smooth with positive curvature, `J_y` contains the unit disc, and it does not increase with `|y|`. Let `J_y` be the unit disc for `|y| >= Y_1`, and

    𝖷 = 𝖷_0 ∪ {Y+2 <= |y| <= Y_1+1, (x,h) ∈ J_y}.

If `l_J` is large enough, the mean curvature of the wall is positive also for `Y+2 <= |y| <= Y_1`, because it differs from the curvature of `∂J_y` by `O(1/l_J)`. This proves (ii) and, together with (4) and (5), (i) and the connectedness.
*(iii)* For `h >= 14` the functions `U_±` and `V_±` do not depend on `h`, and `𝖷 = {max_ε(U_+,U_-,V_+,V_-) <= 0} = Q_𝖷 × [14,∞)`: where one of these two conditions holds, we have `|x| <= 3.9`, so `U_0 < -0.7`; so `U_0` is inactive, or both functions are negative. `Q_𝖷` is compact and convex, because these four functions are convex functions of `(x,y)`; by (ii) its boundary is smooth with positive curvature. As `|x| <= 3.9` and `|y| <= Y-6` on `Q_𝖷`, `|Q_𝖷| <= 7.8·788 < 6200`.
*(iv)* The first claim is (1). Let `|y| <= Y-1`, `h <= 11`. By (4.47) `h >= -2` and `x² <= 13`, so `0 < 12-h-x²/400 <= 14`; and `G(y) >= G(Y-1) > 0.99`. So `-15 < ζ_b < 0`. For `|y| = Y-1`, `ζ_a = -23`. For `|y| = Y-1/4` we have `h <= 2.35`, so `ζ_b <= -(12-2.35-0.02)/0.25 < -38`, while `ζ_a = -23.75`. For `h = 10`, `|y| <= Y-6` by (2) and (4.47), so `G >= 6·794/800 > 5.9` and `ζ_b >= -2/5.9 > -1/2 = ζ_c`. For `h = 11`, `ζ_c = 0`.
*(v)* For the affine functions `ζ_a, ζ_c` only the signs have to be checked. By (4.40), or by the monotonicity of `J_y`, `<n,∂_y>` has for `|y| > Y-1` the sign of `y`, or it is zero: `±∂_yU_± = sin φ >= 0`, and `V_±` is inactive by (1) and (3). For `h > 10` we have `∂_hU = -p_0 <= 0`. This gives the claims for `ζ_a` and `ζ_c`.
*The leaves of `ζ_b`.* Let `ζ_b = -σ`; `σ > 0`. The level set through the given point is the graph `h = ψ(x,y) = 12-x²/400-σG(y)`, and `ζ_b+σ = (h-ψ)/G`. So `tr_{ker dζ_b}D²ζ_b` is a positive multiple of

    -[(1+ψ_x²)ψ_yy+(1+ψ_y²)ψ_xx-2ψ_xψ_yψ_xy] = (1/200)(1+σ²y²/Y²) - (σ/Y)(1+x²/200²) = (1/400)[ 2(1+σ²y²/Y²)-σ(1+x²/200²) ].                    (4.49)

This is positive: if `|y| >= Y/2`, then `2(1+σ²y²/Y²) >= 2(1+σ²/4) >= 2σ`; if `|y| <= Y/2`, then `G >= 150`, so `σ <= 14/150`. And `∂_hζ_b = 1/G > 0`.
*The angle at the wall.* `∇ζ_b` is a positive multiple of `𝗏 = G∇ζ_b = (x/200, -σy/Y, 1)`. We show that `<∇u,𝗏> < -0.06` for every active function `u` at the points of `{U = 0}` with `h <= 11`, `|y| <= Y-1/4`; then this holds for `∇U`, too, and by compactness the claim for `ζ_b` follows. By (3) only `U_0` and `U_±` can be active, and `x² <= 13`. We have `<∇U_0,𝗏> = x²/100-1 < -0.8`. Let `U_+` be active; so `y > Y-10`, and `d = d(y-Y,h-8) <= 6+x²/4+3ε <= 9.3`. Let `h_p` be the second coordinate of the nearest point. By (4.43) `Y-y <= d sin φ` and `12-h = 4-h_p+d cos φ`. As `G = (Y-y)(Y+y)/(2Y)`, and `2y/(Y+y) >= 0.98`,

    σ(y/Y) sin φ = (12-h-x²/400)·(2y/(Y+y))·(sin φ/(Y-y)) >= 0.98(4-h_p+d cos φ-x²/400)/d,

    <∇U_+,𝗏> = x²/400-σ(y/Y) sin φ+cos φ <= 0.02+0.04-0.98(4-h_p)/d.

(Here `12-h-x²/400 > 0`, and `x²/400 <= 0.0325`.) If `h_p <= 1`, the last term is at most `-0.98·3/9.3 < -0.31`. If `h_p > 1`, then `φ = π/2`, and `h_p = h-8 <= 3`; then we can omit the summand `0.02`, which bounds `(1-0.98)cos φ`, and `-0.98/9.3 < -0.105`. So `<∇U_+,𝗏> < -0.06` in both cases. For `U_-` the same follows by symmetry. ∎

**Proof of Theorem 8 in case (b).** Let `𝖷`, `Q_𝖷`, `Y_1` be as in Lemma 4.23, let `Y_c = 1800`, and let `𝖪`, `Q_𝖪`, `h_3` be as in Lemma 4.21. So `|Q_𝖷| < 6200 < 6800 < |Q_𝖪|`. Let

    Y_3 = Y_1+Y_c+7,      Λ_* = Y_3+Y_c+3 = Y_1+3610;

this is an absolute constant. Let `B̄` have a bar of radius `ϱ` and length `2Λ_*ϱ`. By a dilation we can assume `ϱ = 1`, since here no arm in the sense of (E1) is used. As before we assume that the coordinates `(x,y,h)` on the bar `{x²+h² <= 1, |y| < Λ_*}` preserve the orientation. We attach the exit to the part `|y| <= Y_1+1` of the bar, and the chimney to the part `|y-Y_3| <= Y_c+2`. Between them there remains the *collar* `{Y_1+1 < y < Y_1+5}`.

*The manifold `T_0`.* Each disc `{y = const}` of the bar divides the ball `B̄` into two components. So `B̄` without the points of the bar with `|y| <= Y_1+4` consists of two components, the *left part* `B_l`, which contains the points of the bar with `y < -Y_1-4`, and the *right part* `B_r`.
Let `O^θ` be a family of discs as in 4.11 that connects `Q_𝖷` with `Q_𝖪`. For `0 < α < 1` let `L = 16+1/α+h_3+1`, and let the handle `𝖧_0 = {15 < t < L}` consist of the following three parts: `{((x,y),t) : (x,y,t) ∈ 𝖷}` for `t <= 16`; `{x ∈ O^{α(t-16)}}` for `16 <= t <= 16+1/α`; and for `t >= 16+1/α` the set `𝖪 ∩ {0 < h <= h_3+1}`, where the point `(x,y,h)` of `𝖪` corresponds to `((-x,y),L-h)`. In all of them `ℓ = 1`. Remove from `B̄` the points of the bar with `|y| <= Y_1+1/2` and those with `|y-Y_3| <= Y_c+3/2`, and glue in the union of `𝖷 ∩ {h <= 16}`, `𝖧_0`, and `𝖪 ∩ {h <= 0}`, where `𝖪` is translated by `Y_3` in the direction of `y` (we use only the points of `𝖷` with `|y| < Y_1+1`, and those of `𝖪` with `|y| < Y_c+2` before the translation); the first two of these sets are identified over `{15 < t <= 16}`, and the last two fit together along `{h = 0}` in `𝖪`. As in case (a) we get a compact connected oriented flat manifold `T_0 ⊃ B̄` with smooth boundary, which has positive mean curvature for small `α`. Let `T^+, T, N_0, ξ` be as before, with parameters `δ, δ_1` and with an edge profile that will be specified below. This is (Z0).

*The exit.* On the part of the bar with `Y_1 <= y <= Y_1+4` we put `t_1 = Y_1+4-y`. There `T_0` coincides with `B̄`. This part of the bar plays the role of the points with `0 < t_1 <= l`, `l = 2`, of a round end; so `(l_-,l_+) = (0,2)`, `l_c = 3/2`. Let `Θ_r` be a smooth function with `Θ_r' < 0`, and `Θ_l` a smooth function with `Θ_l' > 0`, such that

    Θ_r(y) = 8(Y_1+4-y)-8  for `y >= Y_1+1/2`,      Θ_r(y) = 126+Y-y  for `y <= Y+1`,
    Θ_l(y) = 8(Y_1+4+y)+42  for `y <= -Y_1-1/2`,      Θ_l(y) = 126+Y+y  for `y >= -Y-1`;                    (4.50)

they exist, because `20 < 125` and `70 < 125`. The function `f_3` is defined at all points of `N_0 \ B` over the set `𝒳 ⊂ T^+` which consists of the points near `B_l`, of the points near the bar or near `𝖷 ∩ {h <= 16}` with `|y| < Y_1+4`, and of `{15 < t < 17}`. It is the maximum of those of the following functions that are defined at a point:

  `Θ_r(y)` for `Y-1 < y < Y_1+4`;   `150+ζ_b` and `150+ζ_c` as in (4.46);   `Θ_l(y)` for `-Y_1-4 < y < -Y+1`;
  the constant `50` over `B_l` and for `-Y_1-4 <= y < -Y_1-2`.

Over `{15 < t < 17}`, `f_3 = 150+(t-11)/2`. For `Y-1 < |y| <= Y+1` the functions `Θ_r` and `Θ_l` are equal to `150+ζ_a`.
*`f_3` is continuous and has property (P), if the constant `C_0` in the edge profile is large enough.* At the boundary points of the domains of the single functions another one is larger, by Lemma 4.23(iv), and because `Θ_l(-Y_1-4) = 42 < 50 < 58 = Θ_l(-Y_1-2)`. A constant function has property (P). `Θ_r` is a strictly increasing function of the affine function `-y`, `Θ_l` one of `y`. By Lemma 4.23(v), and since `∂_y` is tangent to the wall of the bar, `<∇(-y),n> <= 0` on the part of the wall where `Θ_r` is defined, and `<∇y,n> <= 0` where `Θ_l` is defined; so these functions have property (P), as in (4.44), and the same is true for `ζ_c` (over `{16 < t < 17}` because of (4.10)). For `ζ_b` we use Lemma 4.22. Here `𝒪 ⊂ T^+` is a small neighbourhood of the compact set `𝖷 ∩ {|y| <= Y-1/4, h <= 11}`, on which `ζ_b` is defined by the same formula, and `𝒲_0` is the part of `∂T` in a smaller neighbourhood of this set. By Lemma 4.23(v) and the remark after this lemma the hypotheses are satisfied for small `δ+δ_1`, with constants `c_7/2` and `K_1` that depend only on `𝖷`; and as the principal curvatures of `∂T_0` are bounded and its mean curvature is bounded from below uniformly for small `α`, also the constants `C_K` and `c_0` in the proof of Lemma 4.9 can be chosen independently of `δ, δ_1, α`. We choose `C_0` accordingly.

*The entrance.* It is constructed as in case (a), with the right part `B_r` in place of `B̄`. The circle `S^2 ∩ {y = Y_1+2}` divides `S^2` into two discs; let `Δ_1` be the one that contains `S^2 ∩ B_l`. So near `Δ_1` we have the points of `S^2` with `0 < t_1 < 2`. The gate, i.e. `Γ_-`, `Δ_-`, `u`, `u_*`, `u_1`, is defined as in case (a) with the part of the bar below the chimney, which is disjoint from `Δ_1`; and also the annulus `𝒜 = S^2 \ (Δ_1 ∪ Δ_-)` and the functions `φ`, `φ̂`, `u` on `∂T`, `b`, the sets `𝒲 ⊂ ∂T` (between the curves `{t_1 = 7/4}` and `Γ_-`, and with the gate) and `𝒰`, and the shell. Let `W ⊂ T^+` consist of the points near `B_r`, of the points near the bar with `0 < t_1 < 2`, of the points near `𝖪 ∩ {h <= 0}`, and of the lower part `{L-h_3-1 < t < L}` of the chimney. As before let `ζ_2` be the affine function of `F^+: W -> R^3` that is equal to `-h` on the bar, `C_2 >= h_3+1` a bound for `|ζ_2|` on `W`, `λ = εu_1/(16C_2)`, and let `f_1` be defined as in 4.11, `f_4 = λζ_2∘ξ` as in case (a), and

  `f_2 = λ(𝔠-L)` at all points of `N_0 \ B` over `{15 < t < L-h_3}`

(with `t-16` in the role of `t` in Lemma 4.12, and `16` added). They have property (P), as in case (a). The parameters are chosen in the following order: `𝖷`, `𝖪` and the discs `O^θ`; `C_K, c_0, K_1, c_7` and then `C_0`; and as before `C_4, ε, u_1`; `δ, δ_1`; `α` with `1/α > C_2`. (Here `ε` is the parameter of `f_1`; the parameter `ε` in Lemma 4.23 is fixed.) There is no function `f_5`. The claims (1)-(3) and (4') hold as in case (a), and instead of (5) we have

  (5') `f_3 = 8t_1-8` for `0 < t_1 < 7/2`; `f_3 > 8` at all points where `f_3` is defined and which do not satisfy `0 < t_1 <= 2`; `f_3 <= 152.5` for `t <= 16`, i.e. on `𝒳` without `{t > 16}`; `|f_1|, |f_4| <= 1`, except that only `f_1 <= 1` holds where `b < -δ`.

For `Θ_r > 8` for `y < Y_1+2`, `max(50,Θ_l) >= 50`, and `150+ζ_b > 135`, `150+ζ_c >= 149.5`; and `Θ_r, Θ_l <= 127` where they are defined, `ζ_b < 0`, and `ζ_c <= 2.5` for `h <= 16`.

*The function `f`.* Let `t_c = 16`, `ω = f_3(t_c)-f_2(t_c) = 152.5+λ(L-16)`, and let `f̃` be the maximum of those of the functions `f_1,…,f_4` that are defined, where `f_2` is omitted for `t < t_c`, and `f_3` for `t > t_c`; and `f = f̃` mod `ω`. Every point of `N_0 \ B` lies over `𝒳`, or over `{t > 16}`, or over the part `{t_1 <= 0}` of the neighbourhoods of the bar and of `B_r`; so at least one function is defined, as in case (a). `f` is continuous and has property (P): the comparisons for `f_1`, `f_2`, `f_4` near the chimney and near `B_r` are the same as in case (a). At `t_1 = 0` the domain of `f_3` ends; there `f_3 = -8`, while `f_4 >= -1` is defined on `T'`, and `f_1 >= -1` on the edge and on `T \ B`. The domain of `f_1` ends at the points over the curve `{t_1 = 7/4}`, and the domain of `f_4` at `t_1 = 2`; there `f_3 >= 6 > 1` is larger.
*The blocked levels.* Let `t_0 = 7/4`, `ϱ_0 = 1/16` and `I_0 = [t_0-2ϱ_0,t_0+2ϱ_0] ⊂ (3/2,2)`. Over `I_0` the manifold `T` is the product of the closed disc of radius `1+δ_1` with an interval, so `N_0` is there the Riemannian product `Σ × I_0`, where `Σ` is the boundary of the plate over this disc (as in 4.11), and `ℓ = 1`. Let `O' = {x²+h² < 1/4}`, let `𝒦` be the interior of the edge of `Σ`, and `G = f_3 = 8t_1-8`. This gives (Z3), and over `I_0` we have `f̃ = f_3 = G(t_1)`, since `f_1, f_4 <= 1 < 4`. By (5') the values in `G(I_0) ⊂ (4,8)` are attained by `f̃` nowhere else: for `t_1 <= 3/2` we have `f̃ <= 4`, over `B_r` and over `{t > 16}` `f̃ <= 1`, and over the rest of `𝒳` `f̃ > 8`. All values lie between `f_2(t_c) = -λ(L-16) < -λC_2` and `f_3(t_c)`, as in case (a). So (Z1) and (Z2) hold, and the proof in Section 4.10 applies. ∎

**Remark (what is still missing for a general body).** In case (b) the part of the body on the left of the exit is arbitrary, and nothing is done there: `f` is constant. On the right of the exit only the chimney and `H > 0` are used. So the bar is needed for two reasons: the exit has to stand at a place where the body is thin in comparison with its length, and the chimney has to be larger than the exit. For a body without a long bar and without an end we do not know where the level sets of `f` can leave the body.

*Numerical check.* `code/neck_check.py` tests with explicit parameters, in floating-point arithmetic (parts B, C, D, L; the identities in part A are checked with sympy, two of them only at sample points): the formulas for the mean curvature of the walls `{U_+ = 0}` and `{x²+s² = 1}`, (4.49), and the projection of the plane in the proof of Lemma 4.22; the mean curvature of `{U = 0}` for two values of `ε` and two shapes of the rounded quadrant (minimum about `10^{-6}` on the almost flat walls of the shaft, which come from `V_±`); the inequalities in Lemma 4.23(iv), (v) (for example `<∇U,𝗏> <= -0.07`; for `ε -> 0` the supremum is about `-0.0709`, at `h = 11`, `x² = 13`); the conclusion of Lemma 4.22 for `ζ_b` on the walls of `𝖷` with `C_0 = 400`, for all angles `ϑ`; and Lemma 4.21 for `Y_c = 4, 8, 12`. The regularised maximum in this script is a similar one, built from a function of one variable. All this is not a part of the proof.

### 4.15 Embedded minimal spheres: every noninjective `F` (Theorem 9)

In the no-horizon condition of the problem *immersed* minimal spheres count. Here we treat the variant in which only *embedded* minimal spheres count; as before, single spheres, with free topology of `M`. (For stable spheres see Theorem 5(ii).) [AJ19, Section 2] also mentions a variant with embedded surfaces that surround `∂M`, but there `M ≅ R^3 \ B`, and the surfaces may have any genus and several components. Then the word "embedded" changes nothing ([J18, item (iv)]), and Theorem 9 says nothing about that condition. (Nor does it say anything about the stronger condition that `M` contains no embedded minimal surface at all, which both papers mention, too.)

**Theorem 9.** *Let `F` be noninjective and `H >= 0`. For every `η > 0`, `A_0 < ∞` and `k ∈ N` the data `(γ,H)` have an exterior `(M,g)` with `m_ADM(g) < η` that has the properties (i)-(iii) of Theorem 5 and in which no embedded minimal sphere, of any area and any index, encloses `∂M`.*

**Corollary.** *Call an exterior e-admissible if no embedded minimal sphere encloses `∂M`, and let `m_e(γ,H)` be the infimum of the masses of the e-admissible exteriors. Let `F` be noninjective. Then either `(γ,H)` has no exterior at all, or `m_e(γ,H) = 0`, and no exterior, static or not, has mass `0`. So with "e-admissible" in place of "admissible" the statement of the problem holds for every noninjective `F`.*

*Proof of the corollary.* If `H >= 0`, then `m_e = 0` by Theorem 9. If `H < 0` somewhere and there is an exterior, then `m_e = 0` by Theorem 4. By Theorem 1 every exterior has positive mass. ∎

Admissible exteriors are e-admissible, so `m_e <= m_B`. For `H >= 0` Theorem 9 gives no information about `m_B`. The corollary remains true if, besides the embedded minimal spheres, also all those immersed ones count that are stable, or have area `<= A_0`, or index `<= k`, with fixed `A_0` and `k`.

*Idea of the proof of Theorem 9.* By the proof of Claim 3 in 4.6 an enclosing minimal sphere has a large area in the pocket, if there are many mouths. So it is enough to have a pocket in which the areas of all embedded minimal spheres are bounded, with a bound that does not depend on the mouths. We put the change of the mean curvature from `H' < 0` to `H` into a thin layer along `∂M`. Then no complete stable minimal surface meets the pocket (Lemma 4.24). The theory of embedded minimal discs and of minimal laminations (Colding-Minicozzi, Meeks-Pérez-Ros, White) shows that without stable surfaces the embedded minimal spheres form a compact set (Lemma 4.27). For immersed discs already the one-sided curvature estimate, a main tool of this theory, is false; an example is the universal cover of the catenoid ([CM5], remark after Theorem I.1.3).

**Known results that are used.** A *minimal lamination* of a 3-manifold is a closed set that is a disjoint union of connected, injectively immersed minimal surfaces, its *leaves*, with a local product structure ([MPR2, Definition 2.2]). A leaf is a *limit leaf* if near one of its points other plaques accumulate at it; this is then so near all of its points. A two-sided minimal surface `S`, which may be noncompact or have a boundary, is *stable* if `∫_S|∇ζ|² - (|A|²+Ric(n,n))ζ² >= 0` for all `ζ ∈ C_c^∞(S \ ∂S)`; a minimal surface that is not known to be two-sided is called stable if its two-sided cover is stable. "Complete" surfaces are connected and have no boundary; they may be compact.

(K1) [RST, Main Theorem]: if `|sec| <= Λ` on a complete 3-manifold, then `|A_S(q)| min(d_S(q,∂S), π/(2√Λ)) <= C` for two-sided stable immersed minimal surfaces `S`, with a universal constant `C`. For complete `S` this means, by [RST, Corollary 1.1]: `|A_S| <= C√Λ` if `S` is not compact, and `|A_S| min(diam S, π/√Λ) <= C` if `S` is compact.

(K2) [MPR1, Theorem 1 and Remark 1; MPR2, Section 7]: the limit leaves of a minimal lamination of a Riemannian 3-manifold, complete or not, are stable, and so are their two-sided covers.

(K3) [MPR2, Theorem 1.1]: a minimal lamination of a punctured ball `B(p,ϱ) \ {p}` with `|A| d(p,·) <= C` near `p` extends to a minimal lamination of `B(p,ϱ)`. [MPR2, Corollary 7.2]: if a connected, injectively immersed stable minimal surface `Λ` in `N` is complete outside a countable closed set of `N` (that is, every divergent path of finite length in `Λ` converges to a point of this set), then its closure is a minimal lamination of `N`, and its metric completion is a leaf of it. (In the paper such surfaces are called embedded, and "complete outside" is defined there only for one point of `R^3`; the definition in brackets is our reading.)

(K4) [Wh, Introduction, Theorem 4 and Remark 7]: let `U` be a small geodesic ball, and let `Σ_j ⊂ U` be embedded minimal surfaces all of whose components are discs, properly embedded in `U`. Then there are a subsequence, a relatively closed set `K ⊂ U` and a minimal lamination `𝓛` of `U \ K` such that `Σ_j -> 𝓛` smoothly on compact subsets of `U \ K`, where the curvatures of the `Σ_j` are bounded, and for every `p ∈ K` there are `p_j ∈ Σ_j` with `p_j -> p` and `|A_{Σ_j}(p_j)| -> ∞`. `U` is covered by open balls `𝔹` such that for `p ∈ K ∩ 𝔹` there is a leaf `L_p` of `𝓛 ∩ 𝔹` for which `D_p = L_p ∪ {p}` is a smooth connected minimal surface, a graph over a plane domain, properly embedded in `𝔹`; and if `q_i -> q` in `K ∩ 𝔹`, then `D_{q_i} -> D_q` smoothly.
This goes back to Colding and Minicozzi. White quotes the existence of `L_p` from their paper *The space of embedded minimal surfaces of fixed genus in a 3-manifold II* (Theorem 5.8 there; we have not opened it) and says that the last statement follows immediately from it. He works in flat `R^3` and says in Remark 7 that his Theorem 4 remains true for small geodesic balls in Riemannian 3-manifolds, with an almost identical proof. [BT, Theorem 3.5, Proposition 3.8] state the convergence `Σ_j -> 𝓛` and the existence of `L_p` for Riemannian 3-manifolds, also with reference to Colding and Minicozzi; but there the ball in which `D_p` is regular may depend on `p`, and the last statement is missing. So for the common ball `𝔹` and for the last statement, with a Riemannian metric, Remark 7 of [Wh] is the only source that we can name.

(K5) Meeks-Yau, quoted from [Co, Lemma 2.1]: let `D̄` be a compact Riemannian 3-manifold with mean convex boundary, `σ ⊂ ∂D̄` a simple closed curve that is contractible in `D̄`. There is a disc of least area in `D̄` with boundary `σ`, and every such disc `T` is contained in `∂D̄` or properly embedded in `D̄`. In the second case `T ∩ ∂D̄ = σ`: if an interior point of `T` were in `∂D̄`, then `T ⊂ ∂D̄` by the strong maximum principle and unique continuation.

(K6) Schoen-Simon, quoted from [BT, Theorem B.1]: for every compact subset of a Riemannian 3-manifold and every `μ < ∞` there are `τ_0 > 0` and `C(μ)` such that for `τ <= τ_0`: if `Σ` is a minimal disc that is properly embedded in the geodesic ball `B(p,2τ)`, `p` in the compact set, and `area(Σ) <= μτ²`, then `|A_Σ| <= C(μ)/τ` on `Σ ∩ B(p,τ)`.

We have compared (K1)-(K4) with the statements in the papers, but we have not checked the proofs there. Of the papers of Colding and Minicozzi on discs, of Meeks and Yau, and of Schoen and Simon we have only seen the quotations named above. So Theorem 9 depends on published theorems that we quote, in particular on (K4) for Riemannian metrics.
Besides, we use the criterion of Fischer-Colbrie and Schoen (a two-sided minimal surface with a positive Jacobi function is stable, and a noncompact stable one without boundary has such a function; the same for operators `-Δ+V` on `R²`) and the maximum principle of Omori (a smooth function that is bounded from above on a complete surface with curvature bounded from below has no positive lower bound for its Laplacian), both well known and used here without having opened a source, and the fact that embedded minimal surfaces with locally bounded curvature, without boundary in the open set considered, converge to a minimal lamination of this set (for a subsequence; [BT, Theorem 3.5]).

**The pocket.** Let `g'` be the metric on `P = B̄` in the proof of Lemma 4.7(2). It induces `γ` on `S^2 = ∂P`, `R(g') > 0`, and its mean curvature `H'` on `S^2` (normal into `P`) satisfies `H' < H`. As `H >= 0`, that proof also gives `H' < 0` everywhere: `H' <= -H-t` outside `O'` and `H' <= -h_0+Ct` on `O'`. We take the parameter `t` there also so small that `tr_Π Hess_{g'}|F|² >= 1` for all planes `Π` (for `δ_F` the trace is `4`). From now on `g'` is fixed.
Extend `g'` to a smooth metric on a 3-sphere `𝕏 ⊃ P`. Let `z` be the signed `g'`-distance from `S^2`, `z > 0` in `P`, and `(x,z)`, `x ∈ S^2`, `|z| < 2z_1`, the corresponding coordinates. Let `ψ = (H-H')/4 > 0`, let `χ(z)` be a cutoff, `χ = 1` for `|z| <= z_1/2`, `χ = 0` for `|z| >= z_1`. Let `ϑ ∈ C^∞(R)` be a function with

    ϑ = -1 on (-∞,-1],   ϑ' > 0 on (-1,-1/2),   ϑ(-1/2) = 2,   ϑ' < 0 on (-1/2,1),   ϑ(0) = 1,   ϑ = 0 on [1,∞),

and `Θ(s) = ∫_0^sϑ`. For small `δ > 0` let

    g_δ = v^4g',   v = v_δ = 1 + δ ψ(x)χ(z)Θ(z/δ)   (v = 1 where χ = 0),
    N_δ = P ∪ C_δ,   C_δ = {-δ <= z <= 0},   h(x,s) = H'(x) + (H(x)-H'(x))ϑ(s).

`v > 0` on `𝕏` for small `δ`, and `|v-1| <= Cδ` on `N_δ`; `|∂v| <= C`, `|∂²v| <= C/δ`; so `|sec(g_δ)| <= C/δ` on `𝕏`. Constants `C` in this section do not depend on `δ` until `δ` is fixed.
For every `x` the function `h(x,·)` vanishes where `ϑ = -H'/(H-H') ∈ (0,1]`, that is, at exactly two points: `s_- ∈ (-1,-1/2)`, where `∂_sh > 0`, and `s_+ ∈ [0,1)`, where `∂_sh < 0`. Between them `h > 0`, outside of `[s_-,s_+]` `h < 0`, and `h = H' < 0` for `s >= 1`.

**Lemma 4.24 (thin layer).** *For all sufficiently small `δ > 0`:*

*(a) `(P,g_δ)` is a pocket as in Lemma 4.7: `R(g_δ) > 0`, and `g_δ` induces `γ` and `H` on `∂P`. The boundary `{z = -δ}` of `N_δ` is strictly mean convex (mean curvature vector into `N_δ`). On `{z >= δ}`, `tr_Π Hess|F|² >= 1/2` for all planes `Π`.*

*(b) No complete two-sided stable immersed minimal surface `S -> N_δ` meets `P`.*

*(c) If `S -> N_δ` is a complete two-sided stable immersed minimal surface and does not meet `P`, then `(x,z) -> x` maps `S` diffeomorphically onto `S^2`.*

*Proof.* (1) *Formulas.* For `g = v^4g'` the mean curvature of `{z = const}` (normal `v^{-2}∂_z`) is `v^{-2}(H'_z + 4∂_zv/v)`, `H'_z` being the one for `g'`; and

    Ric_g(∂_z,∂_z) = Ric_{g'}(∂_z,∂_z) - φ_{zz} + φ_z² - Δφ - |dφ|²,   φ = 2 log v   (Δ, |·| for g').

For `-2δ <= z <= z_1/2` we have `χ = 1`, hence `v = 1+O(δ)`, `∂_zv = ψϑ(z/δ)`, `∂_z²v = ψϑ'(z/δ)/δ`; the other first derivatives of `v` are `O(δ)`, the other second derivatives `O(1)`. So for these `z`

  (4.51)  `{z = δs}` has mean curvature `h(x,s)+O(δ+|z|)`, and exactly `H'+4ψ = H` for `s = 0`;

  (4.52)  `Ric_{g_δ}(∂_z,∂_z) = -4ψϑ'(z/δ)/δ + O(1) = -∂_sh(x,z/δ)/δ + O(1)`.

(2) *Proof of (a).* On `∂P`, `v = 1`; with (4.51) the data are `γ` and `H`. At `z = -δ` the mean curvature is `h(x,-1)+O(δ) = 2H'-H+O(δ) < 0`. For `0 <= z <= δ` we have `ϑ' <= 0 <= ϑ`, and `H'_z < 0` if `δ` is small; so

    -Δ_{g'}v = -ψϑ'(z/δ)/δ - H'_zψϑ(z/δ) + O(δ) >= -Cδ.

On `{z >= δ}` `ϑ(z/δ) = 0` and `v = 1+δΘ(1)ψχ`; so `v-1` is `O(δ)` in `C²` there. Hence `v^5R(g_δ) = -8Δ_{g'}v + R(g')v > 0` on `P` for small `δ`, and on `{z >= δ}` `g_δ` is `C²`-close to `g'`, which gives the last statement.

(3) *A blow-up.* Let `δ_j -> 0`, let `S_j -> N_{δ_j}` be complete two-sided stable immersed minimal surfaces for `g_j = g_{δ_j}`, and let `x_j ∈ S_j` be points with `-δ_j <= z(x_j) <= δ_j`. Let `ĝ_j = δ_j^{-1}g_j`, and let `X ∈ R²` be geodesic normal coordinates of `γ` at the projection of `x_j` to `S^2`, divided by `√δ_j`, and `Z = z/√δ_j`.
By the bounds for `v`, `ĝ_j` converges to the flat metric in `C^1` on compact sets of the coordinates `(X,Z)`, and the curvature of `ĝ_j` is bounded. By (K1), used in the closed manifold `𝕏`, the second fundamental forms of the `S_j` with respect to `ĝ_j` are bounded. (If `S_j` is compact, this needs a positive lower bound for its `ĝ_j`-diameter. If the diameter were less than `1`, `S_j` would lie in the `ĝ_j`-ball of radius `1` about `x_j`. There `ĝ_j` is `C^1`-close to the flat metric; so the function `|X|²+(Z-Z(x_j))²` is strictly convex for large `j`, and it has no maximum on a minimal surface without boundary.) So a subsequence of the pointed surfaces `(S_j,x_j)` converges in `C^{1,α}`, on compact sets for the inner distance, to a complete immersed minimal surface `S_∞` in flat `R^3`. As `Z >= -√δ_j` on `S_j` and `|Z(x_j)| <= √δ_j`, `S_∞` lies in `{Z >= 0}` and contains a point with `Z = 0`. By the maximum principle `S_∞` is the plane `{Z = 0}`.
Hence, for every `R` and all large `j`, `S_j` contains near `x_j` a graph `Z = W_j(X)`, `|X| < R`, and `W_j -> 0` in `C^{1,α}`.

(4) *Proof of (c).* If `S_j ⊂ {z < 0}`, (3) can be used at every point of `S_j`. So for all small `δ` and all surfaces `S` as in (c) the angle between `T_qS` and `T{z = const}` is less than `1/10` for all `q ∈ S`. Then the projection `S -> S^2` is a local diffeomorphism, and the metric of `S` is equivalent to the pulled back metric, which is therefore complete. So the projection is a covering of `S^2`, hence a diffeomorphism.

(5) *Proof of (b), the limit equation.* Suppose that (b) is false for a sequence `δ_j -> 0`, with surfaces `S_j`. If `S_j ⊂ {z >= δ_j}`, then `Δ_{S_j}|F|² >= 1/2` on `S_j` by (a). If `S_j` is compact, this contradicts the maximum principle; otherwise the bounded function `|F|²` on the complete surface `S_j`, whose curvature is bounded by (K1), contradicts the maximum principle of Omori. So, as `S_j` is connected and meets `P`, there is `x_j ∈ S_j` with `0 <= z(x_j) <= δ_j`, and (3) applies. Let `ω_j = W_j/√δ_j`, i.e. `ω_j = z/δ_j` on the graph.
As a graph `z = w(x)` over `S^2` the surface satisfies `v^{-2}(H_{g'}+4∂_νv/v) = 0` with the upper unit normal `ν` and `H_{g'} = -a^{ik}∂_i∂_kw + H' + O(|w|+|∇w|)`. Here `w = δ_jω_j = √δ_jW_j`, `x = √δ_jX`, and `|∇w| = |∇W_j|`; so `w -> 0` and `∇w -> 0`, and (4.51) can be used although `ω_j` is not yet known to be bounded. We get

    a_j^{ik}∂_i∂_kω_j = h(x,ω_j) + ε_j,   a_j^{ik} -> δ^{ik} in C^α,   ε_j -> 0,   uniformly on compact sets of `R²`,

with `ω_j >= -1` and `0 <= ω_j(0) <= 1`. The right side is bounded. By the Harnack inequality for `ω_j+1` and `L^p`-estimates, `ω_j` is bounded in `W^{2,p}` on compact sets, for every `p < ∞`. So a subsequence converges in `C^{1,α}` to a solution `ω` of

  (4.53)  `Δω = h(ω)` on `R²`,   `ω >= -1`,   `0 <= ω(0) <= 1`,   where `h(s) = h(x_∞,s)`.

*Stability.* In the metric `ĝ_j` the second fundamental form of the graph tends to `0` in `L^p` on compact sets, because `W_j = √δ_jω_j` and `ĝ_j` converges to the flat metric in `C^1`; its normal tends to `∂_Z`, and `Ric_{ĝ_j}(∂_Z,∂_Z) = δ_jRic_{g_j}(∂_z,∂_z) -> -h'(ω)` by (4.52). So the stability of `S_j` gives

  (4.54)  `∫_{R²}|∇ζ|² + h'(ω)ζ² >= 0` for all `ζ ∈ C_c^∞(R²)`.

(6) *`ω` is bounded.* Otherwise there are points `p_i` with `m_i = ω(p_i) -> ∞`. Let `ω_i(X) = ω(p_i+√m_i X)/m_i`. Then `Δω_i = h(m_iω_i)` is bounded, `ω_i >= -1/m_i`, `ω_i(0) = 1`. As before a subsequence converges in `C^{1,α}` and weakly in `W^{2,p}` on compact sets to a function `ω_* >= 0` with `ω_*(0) = 1`. Where `ω_* > 0`, `Δω_* = h(∞) = H'(x_∞) < 0`; almost everywhere on `{ω_* = 0}`, `D²ω_* = 0`. So `ω_*` is a nonnegative superharmonic function on `R²`, hence constant, and `Δω_* = 0` near `0`, a contradiction.

(7) *`ω` is constant.* (This is the known classification of bounded stable solutions in the plane.) By (4.54) there is `φ > 0` with `Δφ = h'(ω)φ` on `R²`. As `ω` is bounded, `|∇ω|` is bounded. For a unit vector `e` let `σ = ∂_eω/φ`; `∂_eω` satisfies the same linear equation as `φ`, so `div(φ²∇σ) = 0`, and testing with `ζ²σ` gives `∫ζ²φ²|∇σ|² <= 4∫(∂_eω)²|∇ζ|² <= C∫|∇ζ|²`. With logarithmic cutoff functions `ζ` the right side tends to `0`. So `σ` is constant, for every `e`, and `∇ω = φb` with a constant vector `b`.
Suppose `b ≠ 0`. Then `ω` is a strictly increasing bounded function of `t = <X,b>/|b|` with `ω'' = h(ω)`. Its limits for `t -> ∓∞` are two different zeros of `h`, so they are `s_-` and `s_+`, and `ω' -> 0` there. As `½ω'^2 - ∫_{s_-}^ωh` is constant, `∫_{s_-}^{s_+}h = 0`. But `h > 0` on `(s_-,s_+)`. So `b = 0`, `ω` is a constant `s_0` with `h(s_0) = 0`, and `Δφ = h'(s_0)φ`. If `h'(s_0) < 0`, `φ` would be a positive superharmonic function, hence constant, and `Δφ = 0`, a contradiction. So `h'(s_0) >= 0` and `s_0 = s_- < -1/2`. This contradicts `ω(0) >= 0`. ∎

**The setting for the rest of the proof.** We fix `δ` so small that Lemma 4.24 holds, and write `g = g_δ`, `N = N_δ`; so `R(g) > 0` on `P`. Constants may now depend on `δ`. Distances and balls refer to `(𝕏,g)`. Let `𝒜 ⊂ int P` be a finite set, possibly empty, `s_a = d(·,a)`, and let `r_3 ∈ (0,1)` be so small that the balls `{s_a <= 2r_3}`, `a ∈ 𝒜`, are disjoint, lie in `int P`, that `s_a²` is strictly convex on them, and that (4.2) holds.
For small `r ∈ (0,r_3)` let `P̂_r` be `P` with a half tube at every `a ∈ 𝒜`: as in 4.6 the metric is changed in `{s_a < r}` by Lemma 4.2, a neck is inserted (Lemma 4.3), and we cut at its central sphere and keep the half next to `P`. The other parameters in Lemmas 4.2 and 4.3 are arbitrary; the constants `c_1` and `r̄(𝒜)` below do not depend on them, since the proofs work with sequences of surfaces in manifolds with arbitrary half tubes. So `P̂_r` consists of `P_r = P \ ∪_a{s_a < r}`, with the metric `g`, and of closed half tubes bounded by `{s_a = r}` and by the central sphere, which is totally geodesic. Let `N̂_r = P̂_r ∪ C_δ`. If `𝒜 = ∅`, `P̂_r = P` and `N̂_r = N`.
`N̂_r` is a closed ball without finitely many open balls, so it is simply connected, and its boundary is mean convex. Let `s(q) = min(1, min_a s_a(q))` on `N̂_r ∩ {all s_a >= r}` (`s = 1` if `𝒜 = ∅`).

**Lemma 4.25 (limits of stable discs).** *Let `E ⊂ P` be finite, `𝒜 ⊂ E`, let `r_j -> 0`, `ϱ_j -> 0`, and let `T_j ⊂ N̂_{r_j}` be compact embedded stable minimal discs with `∂T_j ⊂ ∪_{e∈E}B(e,ϱ_j)`. Let `e_0 ∈ E`. Then it is impossible that for every sufficiently small `ρ > 0` the disc `T_j` meets `{d(·,e_0) = ρ}` for all large `j`.*

*Proof.* Suppose that this happens. Let `T_j'` be the part of `T_j` outside the closed half tubes and the balls `B(e,ϱ_j)`, `e ∈ E`. It is a stable surface in the closed manifold `(𝕏,g)`, two-sided because `T_j` is a disc, and its boundary has distance `<= max(r_j,ϱ_j)` from `E`. By (K1), used in `(𝕏,g)`, its second fundamental form is bounded by `C/(d(·,E) - max(r_j,ϱ_j))` near `E`, and bounded on compact subsets of `N \ E`. A subsequence converges on compact subsets of `N \ E` to a minimal lamination `𝒯 ⊂ N` of `𝕏 \ E` with `|A| d(·,E) <= C` near `E`. No leaf touches `{z = -δ}`, by the strict mean convexity; so `𝒯` has a positive distance from `{z = -δ}`. By (K3) `𝒯` extends to a minimal lamination `𝒯̄` of `int N`; it is a compact set, so its leaves are complete. By assumption `𝒯` meets `{d(·,e_0) = ρ}` for all small `ρ`; so `e_0 ∈ 𝒯̄`. Hence a leaf `S` of `𝒯̄` meets `P`. We show that this is impossible.

*Limit leaves.* A limit leaf `S'` of `𝒯̄` is complete, and its two-sided cover is stable by (K2). By Lemma 4.24(b) it does not meet `P`, and by (c) it is a compact graph over `S^2` in `C_δ` (a one-sided `S'` is impossible, because the immersion of its two-sided cover is injective by (c)). In particular `S` is not a limit leaf.

*`S` is compact.* If `S` is not compact, there are points `y_i ∈ S` which leave every compact subset of `S` and converge in `int N`. The leaf `S'` through the limit is a limit leaf; so `S' ⊂ C_δ` is a sphere. The leaves of `𝒯̄` that pass sufficiently close to a point of `S'` are graphs over `S'`: a plaque near `S'` can be continued along all curves of bounded length in `S'` as a graph close to `S'`, and since `S'` is simply connected, the continuation has a single value. So `S` is itself a compact graph over `S'`, a contradiction.

*`S` is stable.* As `S` is compact and not a limit leaf, there is `ε > 0` such that the `ε`-neighbourhood `U_ε` of `S` contains no other point of `𝒯̄`. `S` is two-sided, since it is a closed embedded surface in the ball `int N`; so `U_ε ≅ S × (-ε,ε)`. For small `ρ > 0` let `S_ρ` be `S` without the discs `S ∩ B(e,ρ)`, `e ∈ E`; `S_ρ` is connected. For large `j` the part of `T_j` in `U_ε` over `S_ρ` is not empty, close to `S`, and consists of pieces of graphs with small gradient; as `T_j` is compact and has no boundary there, it is a finite covering of `S_ρ`.
The sheets over each point are ordered by their height, and the monodromy preserves the order; so the covering is trivial, and `T_j` contains a graph over `S_ρ`. These graphs are stable and converge to `S_ρ`; so `S_ρ` is stable. For `ρ -> 0`, with logarithmic cutoff functions at the points of `S ∩ E`, `S` is stable. This contradicts Lemma 4.24(b). ∎

**Lemma 4.26 (no small necks).** *There is `c_1 ∈ (0,1/4)`, depending on `g` and `𝒜`, with the following property. Let `Σ ⊂ P̂_r` be an embedded minimal sphere, not one of the central spheres; let `q ∈ P_r`, `r <= c_1s(q)` (no condition on `r` if `𝒜 = ∅`), `0 < ϱ <= c_1s(q)`, and let `σ ⊂ Σ ∩ B(q,ϱ)` be a simple closed curve. Then `σ` bounds a disc in `Σ ∩ B(q,ϱ)`.*

*Proof.* There is `c_2 ∈ (0,1/4)` such that for all `q ∈ P_r` with `r <= s(q)/4` the ball `B(q,2c_2s(q))` is contained in `N` and disjoint from all `{s_a <= r}`, is a topological ball, and `d(q,·)²` is strictly convex on it. Suppose that the lemma is false for `c_1 = 1/j`, `j = 5,6,…`. Then there are `r_j`, `Σ_j`, `q_j`, `ϱ_j`, `σ_j` with `r_j/s(q_j) -> 0`, `ϱ_j/s(q_j) -> 0`, such that neither of the two closed discs `Δ_j, Δ_j' ⊂ Σ_j` with boundary `σ_j` lies in `B(q_j,ϱ_j)`. We may assume that `σ_j` is smooth. In particular `r_j -> 0`. Let `B_j = B(q_j,c_2s(q_j))`.

(1) *`Δ_j` and `Δ_j'` are not contained in `B_j`.* On a minimal surface in `B_j` the function `d(q_j,·)²` is subharmonic and takes its maximum on the boundary; so `Δ_j ⊂ B_j` would imply `Δ_j ⊂ B(q_j,ϱ_j)`.

(2) *Two discs.* By the maximum principle `Σ_j` does not touch the boundary of `N̂_{r_j}` (a minimal surface that touches a central sphere from one side is the central sphere). As `N̂_{r_j}` is simply connected, `Σ_j` divides it into two parts `D_1, D_2`, and by the theorem of van Kampen both `D̄_i` are simply connected. Their boundaries are mean convex. By (K5) there are discs `T_1 ⊂ D̄_1`, `T_2 ⊂ D̄_2` of least area with boundary `σ_j`. Either `T_i ∩ ∂D̄_i = σ_j`, or `T_i ⊂ ∂D̄_i`; in the second case `T_i` is `Δ_j` or `Δ_j'`. In both cases it is stable (in the second case the second variation is nonnegative for variations into `D_i`, and this is sufficient because first eigenfunctions have a sign).

(3) *One of them leaves `B_j`.* Suppose that `T_1 ∪ T_2 ⊂ B_j`. By (1) neither of them is `Δ_j` or `Δ_j'`; so `T_1 ∪ T_2` is an embedded sphere, it meets `Σ_j` only in `σ_j`, and it bounds a compact region `W ⊂ B_j`, whose interior is connected and has all points of `T_1 ∪ T_2` as boundary points. As `T_i \ σ_j ⊂ D_i`, the interior of `W` meets `D_1` and `D_2`, hence also `Σ_j`, in a point of one of the open discs `Δ_j \ σ_j`, `Δ_j' \ σ_j`. This disc is connected and does not meet `T_1 ∪ T_2`; so it lies in `W ⊂ B_j`, in contradiction to (1).

So for every `j` there is an embedded stable minimal disc `T_j ⊂ N̂_{r_j}`, one of the two, with `∂T_j = σ_j ⊂ B(q_j,ϱ_j)` and `T_j ⊄ B_j`. As `T_j` is connected, it meets `{d(·,q_j) = ρs(q_j)}` for every `ρ ∈ [ϱ_j/s(q_j), c_2)`. We pass to a subsequence for which one of the following cases occurs.

*Case 1: `s(q_j) >= c > 0` for all `j`.* We may assume that `q_j -> e_0 ∈ P \ 𝒜`. Then for every small `ρ > 0`, `T_j` meets `{d(·,e_0) = ρ}` for all large `j`. This contradicts Lemma 4.25 with `E = 𝒜 ∪ {e_0}`.

*Case 2: `s(q_j) -> 0`.* We may assume `λ_j = s(q_j) = s_a(q_j)` for a fixed `a ∈ 𝒜`. Magnify by `1/λ_j` about `a`. As `r_j/λ_j -> 0` and `ϱ_j/λ_j -> 0`, the metrics converge to the flat metric on compact subsets of `R^3 \ {0}`, the points `q_j` (for a subsequence) to a point `q̂` with `|q̂| = 1`, and, by (K1), used for the parts `T_j'` as in the proof of Lemma 4.25, the discs `T_j` to a minimal lamination of `R^3 \ {0,q̂}` with `|A| d(·,{0,q̂}) <= C`. By (K3) it extends to a minimal lamination of `R^3`, and it contains `q̂`, since `T_j` meets `{d(·,q_j) = ρλ_j}` for all `ρ < c_2` and large `j`.
The closure of the leaf through `q̂` is a union of leaves. It is not bounded, because `|X|` cannot have a maximum on it, by the maximum principle. So for large `j` there are points of `T_j` with `s_a >= 3λ_j`, while `s_a < 2λ_j` on `∂T_j`. On `{r_j < s_a <= 2r_3}` the function `s_a²` is strictly convex; so `s_a` has no local maximum on `T_j` in `{3λ_j <= s_a <= r_3}`, and `T_j` meets `{s_a = ρ}` for all `ρ ∈ (3λ_j,r_3)`. This contradicts Lemma 4.25 with `E = 𝒜`, `e_0 = a`. ∎

*Consequence.* We may take `c_1 <= c_2`. Let `Σ`, `r`, `q` be as in the lemma. Then

  (4.55)  for almost all `ϱ ∈ (0,c_1s(q))` every component of `Σ ∩ B(q,ϱ)` is a disc, properly embedded in `B(q,ϱ)`.

Indeed, let `∂B(q,ϱ)` be transverse to `Σ`, and let `Y` be a component. A simple closed curve in `Y` lies in a smaller ball, so it bounds a disc in `Σ ∩ B(q,ϱ)`, which is contained in `Y`. And `Y` is not closed, since `d(q,·)²` is subharmonic on it.

**Lemma 4.27 (compactness).** *Let `r_j -> 0`, and let `Σ_j ⊂ P̂_{r_j}` be embedded minimal spheres, none of them a central sphere. If `𝒜 = ∅`, let more generally `Σ_j ⊂ P` be closed embedded minimal surfaces all of whose components are spheres. After passing to a subsequence there is a closed embedded minimal surface `Σ_∞ ⊂ P`, possibly empty, all of whose components are spheres, such that `Σ_j -> Σ_∞` smoothly and with multiplicity one on compact subsets of `N \ 𝒜`, and `area(Σ_j ∩ P_{r_j}) -> area(Σ_∞)`.*

*Proof.* (1) *The limit.* By (4.55), used for each component of `Σ_j`, every point of `P \ 𝒜` is the centre of arbitrarily small balls `U` such that for all large `j` the components of `Σ_j ∩ U` are discs, properly embedded in `U`. Countably many such balls cover `P \ 𝒜`. By (K4) and a diagonal argument there are, for a subsequence, a relatively closed set `K ⊂ P \ 𝒜` and a minimal lamination `𝓛 ⊂ P` of `int N \ (𝒜 ∪ K)` such that `Σ_j -> 𝓛` smoothly on compact subsets of `int N \ (𝒜 ∪ K)`; and `K`, `𝓛` have the other properties listed in (K4), with leaves `L_p`, discs `D_p = L_p ∪ {p}`, and balls `𝔹`.

(2) *Claim 1: if `p ∈ K`, the leaf of `𝓛` that contains `L_p` is a limit leaf.* Suppose not. Let `B_ρ = B(p,ρ)`, where `ρ > 0` is small, and such that (4.55) holds for `B_ρ` and all `Σ_j` with large `j`; this excludes only a set of measure zero. As `D_p` is properly embedded in `𝔹`, it is near `p` a single disc, transverse to the spheres `∂B_τ`, `τ <= 2ρ`. Let `𝖱_ρ` be the compact annulus `D_p ∩ {ρ/2 <= d(·,p) <= 2ρ}` and `c_ρ = D_p ∩ ∂B_ρ`, a closed curve of length `< 7ρ`. By assumption `𝖱_ρ` has a tubular neighbourhood `𝖴_ρ ≅ 𝖱_ρ × (-ε,ε)`, whose closure contains no other point of `𝓛` and no point of `K`. As in the proof of Lemma 4.25, for large `j` `Σ_j ∩ 𝖴_ρ` is a finite covering of `𝖱_ρ` with an order of the sheets, so it consists of finitely many graphs over `𝖱_ρ`, which are close to `𝖱_ρ`.
Let `p_j ∈ Σ_j`, `p_j -> p`, `|A_{Σ_j}(p_j)| -> ∞`, and let `Y_j` be the component of `Σ_j ∩ B_ρ` that contains `p_j`. It is a disc, and `∂Y_j` is one closed curve in `∂B_ρ`.

*`∂Y_j -> c_ρ`.* Apply (K4) to the discs `Y_j` in `B_ρ`. A subsequence converges to a lamination `𝓛^Y` outside of a set `K^Y ⊂ K` with `p ∈ K^Y`, where `𝓛^Y \ K ⊂ 𝓛`, and there is a leaf `L'` of `𝓛^Y` near `p` such that `L' ∪ {p}` is a smooth minimal surface through `p`. It coincides with `D_p` near `p`: otherwise the two minimal surfaces would intersect along curves through `p`; at a point `q' ≠ p` of such a curve, `q' ∈ L_p` is not in `K`, both surfaces consist near `q'` of plaques of `𝓛`, so they coincide near `q'`, and everywhere near `p` by unique continuation. Thus `𝓛^Y` contains the part of `L_p` near `p`; since it is relatively closed and consists of leaves, it contains the connected set `L_p ∩ B_ρ`.
So for large `j` `Y_j` contains a point of one of the graphs over `𝖱_ρ`, hence the whole part of this graph in `B_ρ`, whose boundary on `∂B_ρ` is a closed curve close to `c_ρ`. As `∂Y_j` is a single closed curve, it is this one, and `length(∂Y_j) < 7ρ` for large `j`.

*Area.* On `B_ρ`, `div_Y(½∇d(·,p)²) >= 2-Cρ²` for every surface `Y`. The first variation formula gives `(2-Cρ²)area(Y_j) <= ρ length(∂Y_j)`, so `area(Y_j) <= 4ρ²` for large `j`. By (K6) with `2τ = ρ` and `μ = 16`, `|A_{Y_j}| <= C/ρ` on `B_{ρ/2}`, with `C` independent of `j`. This contradicts `|A_{Σ_j}(p_j)| -> ∞`.

(3) *Claim 2: let `Λ` be a stable leaf of `𝓛`, and let `β: [0,1) -> Λ` be a path of finite length that converges to a point `q ∈ K`. Then `β(t) ∈ L_q` for all `t` near `1`.* Let `𝔹` be a ball as in (K4) with `q ∈ 𝔹`. The end of `β` lies in one leaf of `𝓛 ∩ 𝔹`. Suppose that this leaf is not `L_q`. The surface `D_q` divides `𝔹` into two parts; let `𝔹^+` be the one that contains the end of `β`. For small `ρ`, `D_q ∩ B(q,ρ)` is a single disc. There are two cases.

*There are points `q_i ∈ K ∩ 𝔹^+` with `q_i -> q`.* The surface `D_{q_i} = L_{q_i} ∪ {q_i}` does not contain `q`, since `q ∈ K`; as it is closed in `𝔹`, `L_{q_i} ≠ L_q`. So `D_{q_i}` and `D_q` are disjoint, `D_{q_i} ⊂ 𝔹^+`, and `D_{q_i} -> D_q` smoothly. Let `B(q,ρ)` be a small ball, and let `t_0` be such that `β(t) ∈ B(q,ρ)` for `t >= t_0`. For large `i` the component of `D_{q_i} ∩ B(q,ρ)` that contains `q_i` is a graph over `D_q ∩ B(q,ρ)`, close to `D_q`, and it separates `β(t_0)` from `q` in `B(q,ρ)`. So `β` intersects `D_{q_i}` after `t_0`. As `β` does not meet `K`, the end of `β` would lie in the leaf `L_{q_i}`. But the closure of `L_{q_i}` in `𝔹` is `D_{q_i}`, which does not contain `q`.

*For some `ρ > 0`, `K ∩ 𝔹^+ ∩ B(q,ρ) = ∅`.* Then `K ∩ (𝔹^+ ∪ D_q) ∩ B(q,ρ) = {q}`, since `D_q \ {q} = L_q` does not meet `K`. Let `𝓛'` be the union of `L_q` and of the closure of `Λ ∩ 𝔹^+` in `𝔹^+`, restricted to `B(q,ρ)`. It is a minimal lamination of `B(q,ρ) \ {q}`: it is relatively closed, it consists of leaves of `𝓛 ∩ 𝔹^+` and of `L_q`, and near a point of `L_q` it is a one-sided part of a lamination chart of `𝓛`.
The leaves in the closure of `Λ` that are different from `Λ` are limit leaves; so all leaves of `𝓛'` in `𝔹^+` are contained in stable leaves of `𝓛`, and they are complete away from `q` and `∂B(q,ρ)`. By (K1) `|A| d(·,q) <= C` on `𝓛'` near `q`. By (K3) `𝓛'` extends across `q`. In a chart of the extended lamination near `q` a connected part of a leaf lies in one plaque, and if its closure contains `q`, this is the plaque through `q`. So the plaque through `q` contains `D_q` near `q` and also the end of `β`, a contradiction.

(4) *`𝓛` has no stable leaf, `K = ∅`, and `𝓛` has no limit leaf.* Suppose that `Λ` is a stable leaf of `𝓛`. Let `Λ̂` be the union of `Λ` and of all `q ∈ K` with `D_q \ {q} ⊂ Λ` near `q`. It is a connected injectively immersed minimal surface in `P`; the added points are isolated in its inner topology. With logarithmic cutoff functions at these points one sees that `Λ̂` is stable.
`Λ̂` is complete outside `𝒜`: let `β` be a path of finite length in `Λ̂`, defined on `[0,1)`. It converges to a point `q ∈ P`. A small change of `β`, which tends to `0` at the end, avoids the added points. If `q ∉ 𝒜 ∪ K`, then `q ∈ 𝓛`, the end of `β` lies in one plaque, and `β` converges in `Λ`. If `q ∈ K`, then by Claim 2 the end of `β` lies in `D_q`, so `β` converges in `Λ̂`. So a divergent path of finite length converges to a point of `𝒜`. By (K3) the metric completion of `Λ̂` is a leaf of a minimal lamination of `int N` that is contained in `P`. It is complete, and it is stable, because it differs from `Λ̂` only by points of `𝒜`. So its two-sided cover contradicts Lemma 4.24(b).
(Instead of the corollary in (K3) one can use (K1) and the theorem there. A divergent path in `Λ̂` that starts at `q` and has finite length ends at a point of `𝒜`, so its length is at least `d(q,𝒜)`. So (K1) for the two-sided cover gives `|A| min(d(·,𝒜),c) <= C` on `Λ̂`. Hence the closure of `Λ̂` in `int N \ 𝒜` is a minimal lamination, in which `Λ̂` is a leaf, and it extends across the points of `𝒜`. The leaf of the extended lamination that contains `Λ̂` is complete, since this lamination is compact, and it differs from `Λ̂` only by points of `𝒜`.)
Limit leaves are stable by (K2). So there are none, and `K = ∅` by Claim 1.

(5) *Multiplicity one.* Now `𝓛` is a minimal lamination of `int N \ 𝒜` without limit leaves. So its leaves are closed in `int N \ 𝒜`, and every compact subset meets only finitely many of them. As `int N \ 𝒜` is simply connected, they are two-sided. Let `Λ` be a leaf and `Ω ⊂ Λ` a compact connected domain. As above, for large `j` `Σ_j` consists near `Ω` of `m_j` disjoint graphs over `Ω`, which converge to `Ω`; `m_j >= 1` does not depend on `Ω` if `j` is large (depending on `Ω`). If `m_j >= 2` for infinitely many `j`, let `u_j > 0` be the difference of the highest and the lowest graph, divided by its value at a fixed point of `Λ`. By the Harnack inequality a subsequence of `u_j` converges on compact sets to a positive Jacobi function on `Λ`. So `Λ` would be stable, in contradiction to (4). Hence `m_j = 1` for large `j`.

(6) *Near the points of `𝒜`.* Let `a ∈ 𝒜`. By (4.2) with `ϱ = r_3/2`, `ϱ' = r_3`, the area of `Σ_j ∩ {r_j < s_a < r_3}` is at most `4` times the area of `Σ_j ∩ {r_3/2 <= s_a < r_3}`, which is bounded by (5). Again by (4.2)

  (4.56)  `area(Σ_j ∩ {r_j < s_a < ϱ}) <= C_9ϱ²` for `r_j < ϱ <= r_3`,

with `C_9` independent of `j`. The same bound holds for `𝓛`. With (5), `area(Σ_j ∩ P_{r_j}) -> area(𝓛)`, which is finite.
We claim that `|A_𝓛| s_a` is bounded near `a`. Let `q ∈ Σ_j`, `λ = s_a(q) <= r_3/2` and `r_j <= c_1λ`. As `λ < 1` and the balls `{s_a <= 2r_3}` are disjoint, `s(q) = λ`. By (4.55) there is `ϱ ∈ (½c_1λ, c_1λ)` such that the component of `Σ_j ∩ B(q,ϱ)` that contains `q` is a disc, properly embedded in `B(q,ϱ)`. It lies in `{r_j < s_a < 2λ}`; so its area is at most `4C_9λ² <= 64C_9c_1^{-2}(ϱ/2)²`, by (4.56). If `λ` is small, (K6) with `2τ = ϱ` gives `|A_{Σ_j}(q)| <= C/λ`, with `C` independent of `j` and `q`. For `j -> ∞` we get `|A_𝓛| s_a <= C` near `a`.
So by (K3) `𝓛` extends across all `a ∈ 𝒜` to a minimal lamination `Σ_∞` of `int N`, contained in `P`. Its leaves are complete. A limit leaf would be stable, in contradiction to Lemma 4.24(b). So all leaves are compact and there are only finitely many: `Σ_∞` is a closed embedded minimal surface. Let `Σ'` be a component. For small `ρ`, `Σ'` without the discs `Σ' ∩ B(a,ρ)`, `a ∈ 𝒜`, is diffeomorphic to a domain in a component of `Σ_j`, `j` large. So `Σ'` arises from a connected domain in a sphere by gluing discs to its boundary curves, and it is a sphere. ∎

**An area bound.** Let `A_*` be the supremum of the areas of all closed embedded minimal surfaces in `P` all of whose components are spheres (`A_* = 0` if there are none). By Lemma 4.27 with `𝒜 = ∅`, `A_* < ∞`. `A_*` depends only on `(P,g)`. Moreover:

  (4.57)  for every finite set `𝒜 ⊂ int P` there is `r̄(𝒜) > 0` such that `area(Σ ∩ P_r) <= A_*+1` for `r <= r̄(𝒜)` and every embedded minimal sphere `Σ ⊂ P̂_r`.

Otherwise there would be a sequence `Σ_j ⊂ P̂_{r_j}`, `r_j -> 0`, with `area(Σ_j ∩ P_{r_j}) > A_*+1`, and Lemma 4.27 would give a surface `Σ_∞` with area `>= A_*+1`, in contradiction to the definition of `A_*`. (For a central sphere the area in question is `0`.) The half tubes may be different for every `j`; so `r̄(𝒜)` does not depend on the other parameters of the half tubes.

**End of the proof of Theorem 9.** We carry out 4.6 with the pocket `(P,g)`, `g = g_δ`. This is possible by Lemma 4.24(a); `P^+` can be a neighbourhood of `P` in `int N`. In 4.6 we use as constant `A_0` the maximum of the given `A_0`, of `8π/R_0` and `(2/R_0)(k/c_0+4π)` (see the end of 4.6), and of `A_*+1`. It depends only on `(P,g)` and the given `A_0`, `k`, and is fixed before `n`.
In the proof of Claim 3 the bound `A_0` is used only for the area of `S_n ∩ P_r` (in (4.2) and for the mass of `V_n`), and the conditions on `r(n)` are satisfied by all smaller `r`. So the same proof, for a sequence of numbers `n` with `r_n <= r(n)` and surfaces `S_n` in `M_{n,r_n}`, shows: if `n` is large and `r <= r(n)`, then `area(S ∩ P_r) > A_0` for every connected closed immersed minimal surface `S` in `M_{n,r}` that encloses `∂M`. In particular these `M_{n,r}` have the properties (i)-(iii) of Theorem 5.
Take such an `n`, let `𝒜` be the set of the points `a_x`, `x ∈ X_n`, and choose `r <= min(r(n), r̄(𝒜))` and then the necks; Claim 1 of 4.6 holds for `r <= r(n)`. Let `Σ` be an embedded minimal sphere in `M_{n,r}`. By Claim 1 it lies in `P̂_r`. By (4.57) `area(Σ ∩ P_r) <= A_*+1 <= A_0`. So `Σ` does not enclose `∂M`. ∎

**Remark (what Theorem 9 does not give).** (1) The proof uses in an essential way that the spheres are embedded: for the least area discs in Lemma 4.26 and for (K4). We do not know a substitute for immersed spheres. An immersed minimal sphere that encloses `∂M` does not give an embedded one in an obvious way. So for the no-horizon condition of the problem, in which immersed minimal spheres count, the case `H >= 0` stays open where it was open before (5.3).
(2) Embedded minimal surfaces of higher genus that enclose `∂M` are not excluded; for them Lemma 4.26 is not available. As in Theorem 5 the central spheres of all necks together enclose `∂M`, and the topology of `M` is free.
(3) In the survey [McC, Section 3.3] it is said, without proof, that an extension with a minimal surface that is not stable should be close in mass to one without this surface, by a perturbation argument. If all enclosing minimal spheres of the exteriors of Theorem 5 could be removed in this way, the statement would follow with immersed spheres for every noninjective `F`. We have no proof of this (there may be infinitely many such spheres, and the perturbation must not create new ones), and we do not use it.

## 5. Relation to the sources, and what remains open

### 5.1 What was known, what is new

- **[AJ19, Theorem 1.2 and Section 4]** (arXiv 1611.08755): for immersions `F` that are injective on the open ball and have *finitely many* double points on `S^2`,
  the infimum of the mass is 0 and is not attained. Their exteriors are diffeomorphic to `R^3 \ B`, contain no immersed minimal surface surrounding the boundary, and satisfy the *relaxed* boundary condition: equal metrics, but only
  `H_∂M <= H` (their (1.3)). On exact equality of the mean curvatures they write (Remark 4.10): "it may be possible with some further work to achieve equality of the mean curvatures",
  and "we do not pursue this further here". Before Conjecture 4.11 they say, without proof, that the argument generalizes to a larger class of immersions at the boundary of the space of embeddings.
- **Exact data with small mass, without a statement on horizons, were known for finitely many double points.** [AJ19, Proposition 3.2] raises the mean curvature of an exterior to any larger function by a conformal factor; if its source is put into a thin layer at `∂M` (as in our 2.8), this costs arbitrarily little mass. So [AJ19, Theorem 4.1 and Proposition 3.2] give exteriors with exactly the data `(γ,H)` and arbitrarily small mass.
  For `H > 0` this also follows from **[J18]** (J. Jauregui, arXiv 1806.08348), Theorem 3: let `Ω` be a compact region with `R >= 0` and boundary mean curvature `H > 0` that embeds isometrically into the interior of a larger region with `R >= 0`. Then every exterior with `R >= 0` and `H_∂M <= H` can be changed, with an arbitrarily small change of the mass, into one that fits *smoothly* to `Ω`.
  It does not follow from the statements there that these exteriors satisfy the no-horizon condition: that the infima for the relaxed and for the exact boundary condition agree is proved in [J18, Theorem 5] for the condition "`∂M` is strictly outward-minimizing" instead (S. McCormick, arXiv 1805.09792, Theorem 4.1, has a similar result under a convexity condition).
- **[A19]** (arXiv 1903.03822) defines `m_B(γ,H)` with the *exact* data in Section 1, (1.3), quotes the result of [AJ19] in the first paragraph of Section 4, and states there Conjecture 4.1. What [AJ19] proves is the relaxed version. Two later papers on Bartnik's conjectures, M. T. Anderson, arXiv 2308.01202 (a remark in Section 3) and Z. An, L.-H. Huang, arXiv 2609.28101 (introduction), refer for this subject only to [AJ19]; we found no further result on immersed boundaries in them.
- **Theorem 1** is essentially known (Remark (ii) after its proof). It is written out here because the target allows arbitrary topology and every order `τ > 1/2`.
- **New in Theorem 2:** the exteriors carry exactly the data `(γ,H)` *and* satisfy the no-horizon condition, as the target requires, and the contact set need not be finite.
  In case (A) every contact set is allowed that is compatible with (a1), it need not be finite, and it may seal cavities if (a2) holds; so for `H > 0` the contact case of the target is settled completely. In case (B) there is no condition on the sign of `H`; the contact set may be any set of zero area that seals no cavity (for instance finitely many arcs), and it may contain flat or curved faces of positive area and seal cavities,
  if these contacts can be pulled apart by infinitesimal rigid motions. For finitely many double points only the combination "exact data and no horizon" is new.
- **Methods for Theorem 2.** Opening the contact and paying with a small conformal factor is the strategy of [AJ19]. The last step 2.8 (raising `H` by a conformal factor) is their Proposition 3.2, with control of the mass added.
  The farthest-point argument 2.9 is their Section 4, Step 5. New are the collar (2.1)-(2.4), which has *exactly* the mean curvature `H` on the contact side, the rigid opening of contacts of positive area, and the comparison in Lemma 2.6(b) by the maximum principle, which replaces their boundary Harnack estimate;
  and in case (A) the structure of the sealed cavities (Lemma 2.8) and the transport of curvature into them (2.12-2.16). (In [AJ19] `Z` is finite, so `S^2 \ Z` is connected and there are no cavities, see 5.2.)
- **Theorem 3 is new as far as we know** (search of arXiv, December 2026): we found no result on nonexistence of exteriors, or on nonattainment, for immersions that overlap in the interior. [AJ19, Conjecture 4.11] and [A19, Conjecture 4.1] include this case, but no part of it was proved.
  Known in this case are: [DS, Theorem 1.4] (see 5.3); [AJ19, Remark 4.4]: either the Bartnik mass is positive, or no minimiser exists, or both; and existence of exteriors for data close to those of [AJ19, Theorem 4.1] by [AJ19, Propositions 3.1 and 3.2], and for all data with `H > 0` and `λ_1(-Δ_γ+K_γ) > 0` by [AJ19, Corollary 3.3].
  Ingredients that are not new: the gluing in Lemma 3.1 (conformal factors that make the jump of the mean curvature strict and `R > 0` near `∂M`, then the local deformation of [BMN]) is the method of [J18]; the discs with variable contact angle (Y. Wu, arXiv 2405.03993, treats manifolds whose whole boundary is mean convex; the additional work here is the localisation in 3.3, where most of `∂M` is not mean convex);
  the stability theorem of [DS], which is the source of the final contradiction. New are the class itself, the localisation, and the construction 3.4, which replaces the uncontrolled outer part of an arbitrary exterior by flat space at the cost of mass `O(ε)`.
- **The sign of `H` in Theorem 3.** On the wall of the tunnel `H_ε = -1/ε < 0`. The target has no sign condition, but the sources usually assume `H > 0`: so do Conjectures I-III of [AJ19], and [A19, Section 1] calls it "common practice to assume" this. Theorem 3 says nothing about `H > 0` and does not contradict the extension conjecture (Conjecture I of [AJ19]).
  A few lines after Conjecture 4.1, [A19] expects that the mass of every body that arises from such immersions "should still be defined and be zero". By Theorem 3 it need not be defined if `H` changes sign.
- **Theorem 4 is new as far as we know (search of arXiv, December 2026), but it depends on the form of the no-horizon condition.** [A19, Section 2] recalls that a body can be hidden behind a horizon ("bag of gold"), so that "only an arbitrarily small mass may be detectable" at infinity; this is the reason for the no-horizon condition ([J18, Section 1] attributes this observation to Bartnik).
  [A19, Remark 2.3] considers a "bag of gold" space with the given data `(γ,H)`, `R >= 0`, and a Schwarzschild metric of arbitrarily small mass outside a compact set, without a construction; Lemma 4.1 together with one neck (and with only one of the two bumps in the definition of `ψ`) gives such spaces whenever `(γ,H)` has an exterior. The point of Theorem 4 is that for data with `H < 0` somewhere the condition that no single immersed minimal 2-sphere surrounds `∂M` does not prevent the hiding, if the topology of `M` is free:
  with two mouths next to points with `H < 0` no connected minimal surface encloses `∂M`. The ingredients are standard: conformal compactification of the end, connected sums with positive scalar curvature (a standard technique; no source is needed here, since Lemmas 4.2 and 4.3 construct the necks explicitly), and barrier functions.
  Other versions of the condition exclude more. [AJ19] requires `M ≅ R^3 \ B` and excludes all immersed compact minimal surfaces that surround `∂M`; the exteriors of Theorem 4 have a handle, so they do not occur there. [J18, "Discussion of condition 𝒩", item (iv)] notes that for the "no surrounding horizons" version (`M` contains no compact minimal surfaces surrounding `∂M`) it does not matter whether the surfaces are taken to be immersed, embedded, stable or topologically spherical, because then there is an outermost minimal surface, and it is a union of stable embedded minimal 2-spheres; so unions are counted there. For single spheres, with free topology of `M`, it does matter: the exteriors of Theorem 4 satisfy the single-sphere condition but not this one.
  So Theorem 4 says nothing about the target for these stronger conditions.
  [A19, Section 1] says that if `H <= 0` then every exterior has a horizon. We understand this for `H <= 0` on all of `∂M` and, unless `M ≅ R^3 \ B`, for horizons that may be disconnected, since minimising area gives a surface that may have several components. (For the data of a flat ball `H > 0` at the farthest point from the origin, so this case does not occur here.)
  In Case I, Theorem 4 covers also the contacts that violate (b1)-(b3), if `H < 0` somewhere.
- **Theorem 5 is new as far as we know, with the same reservation.** It covers every noninjective `F`, but its no-horizon conditions are weaker than the one in PC-006437 and [A19, Section 1], where all immersed minimal 2-spheres that surround `∂M` are excluded: only those that are stable, or have area `<= A_0`, or index `<= k`, count, each of them alone, and the topology of `M` is free.
  By [J18, item (iv)] it would not matter whether "stable" is added if unions of minimal surfaces were counted; the exteriors of Theorem 5 do not satisfy that condition. The ingredients are standard: the doubling argument, the layer of 2.8 (a smooth form of a jump of the mean curvature, as in [AJ19, Proposition 3.2]), a logarithmic cutoff at the mouths, the compactness of stationary integral varifolds of bounded area, and for the index the inequality of [GNS] (A. Grigor'yan, N. Nadirashvili, Y. Sire, arXiv 1406.0317, Theorem 1.1).
  The point is that many mouths are placed like a net close to a piece of `∂M` where `H > 0`: an enclosing connected surface of bounded area would have to follow this piece, and it cannot, since the piece is not minimal. As in Theorem 4, that `F` is not injective is used only through Theorem 1.
- **Theorem 6 is new as far as we know**; like Theorem 4 it needs single spheres and free topology, and in one respect it is weaker than Theorem 4: minimal surfaces of genus `>= 1` that enclose `∂M` are not excluded. But *all* immersed minimal 2-spheres count, without a bound for area or index. As far as we know, it gives the first explicit bodies with interior overlap and `H > 0` for which the target is proved with admissible exteriors in the sense of Section 0.
  Its pocket is a doubled solid torus; doubling along a mean convex boundary is a standard way to get `R >= 0`, and for flat manifolds it can be done explicitly (Lemma 4.9). That a function with mean convex sublevel sets has no maximum on a minimal surface is the usual maximum principle; that the distance to a mean convex boundary gives such a function is standard, too. That the leaves of a slowly varying tube can be made mean convex by a small perturbation, if their area increases (Lemma 4.12), is an elementary perturbation argument. New are, as far as we know, the construction of a circle-valued function of this kind on the pocket (4.9 and 4.11), and the argument that excludes minimal spheres of arbitrary area which pass through the small mouths (Case 3 in 4.10): conservation of the flux of `t`, the logarithmic cutoff at the mouths, and the coarea formula.
- **Theorem 7 is new as far as we know**, with the same reservations as Theorem 6. It covers all bodies with `H > 0` that are close to a body with contacts, whatever their shape. This is the neighbourhood of the class of [AJ19] for which 5.3 (heuristic remark) suggests that the target may fail if only strictly admissible exteriors are considered; so here the form of the no-horizon condition matters. The collar of Section 2, the main sheet with two mouths of 4.5 and the argument of 4.10 are used again.
  New are the pocket in a big tube with exact data and without a special shape of the body, and the correction of the function `t` by Green's functions with poles in the body, which makes the property (P) stable under small changes of the metric.
- **Theorem 8 is new as far as we know**, with the same reservations as Theorem 6. It needs one straight round bar, which is very long (b), or longer than `12` times its radius if the body also has an end that is not too thick (a); there is no condition on the rest of the body except `H > 0`. So it is a further class of examples, which does not contain that of Theorem 6, and not a result for general bodies. New in comparison with Theorem 6 are two explicit flat pieces with mean convex boundary that can be attached to a bar (Lemmas 4.21 and 4.23), the saddle-shaped level sets of the function `ζ_b` in Lemma 4.23, which need a steeper edge profile (Lemma 4.22), and the observation that `f` may be constant over a part of the body.
- **Theorem 9 is new as far as we know** (search of arXiv and of the papers that cite [AJ19], January 2027), with the same reservation as Theorem 5: single spheres, free topology. It is about data with `H >= 0`. Its no-horizon condition is weaker than the one in PC-006437 and [A19, Section 1], and it does not decide the original statement for these data. Embedded surfaces are mentioned as a variant in [AJ19, Section 2] and [J18, "Discussion of condition 𝒩", items (iii), (iv)]. For surfaces that surround `∂M`, unions of surfaces count there, and the word "embedded" changes nothing ([J18, item (iv)]). For the stronger condition that `M` contains no such surface at all, [J18, item (iii)] leaves open whether it changes the class of exteriors. We found no result on the condition that no single embedded minimal sphere encloses `∂M`.
  The construction is that of Theorem 5 with another pocket. New are the thin layer, which has the effect that no complete stable minimal surface meets the pocket (Lemma 4.24), and the area bound (4.57), which does not depend on the mouths. Lemma 4.27 is a compactness statement of a known type. For embedded minimal surfaces of fixed genus it is known that `R > 0` alone is not sufficient for such a statement: [CDL, Theorem 0.2] gives metrics with `R > 0` and embedded minimal surfaces of any fixed genus with unbounded index, which accumulate at a stable sphere; see also [QY, Theorem 1.1].
  The proof of Lemma 4.27 combines published theorems ((K1)-(K6) in 4.15). For limits of minimal surfaces in `R^3`, facts that correspond to the stability of the leaves through the points of `K` and to Claim 2 are in [CM5, Proposition II.3.1].

### 5.2 The class of [AJ19] satisfies the hypotheses of Theorem 2

**Remark.** Let `F` be injective on `B`, and let `S^2 \ Z` be connected (for example `Z` finite). Then `R^3 \ K` is connected. So Theorem 2(B) applies with `k = 0` if also `area(Z) = 0`.

*Proof.* Let `c(p)` be the component of `R^3 \ K` on the outer side of `f(S^2)` at `p ∈ S^2 \ Z`. The map `c` is locally constant (Lemma 2.1(iii)), hence constant. It remains to show that every component `W'` of `R^3 \ K` is some `c(p)`. Let `y ∈ ∂W' ⊂ f(S^2)`. If `y = f(p)`, `p ∉ Z`, then `W' = c(p)`.
If `y = f(p) = f(q)`, `(p,q) ∈ 𝒞`, write the two sheets near `y` as graphs `u_1 <= u_2` as in the proof of Lemma 2.1(iv). Near `y` the set `R^3 \ K` is `{u_1 < z < u_2}`. So `W'` contains a point `(x',z)` of this set, and then the whole segment `{x'} × (u_1(x'),u_2(x'))`.
Its lower end point lies on the first sheet and not on the second one, so it is `f(p')` with `p'` near `p`; and `p' ∉ Z`, since a partner of `p'` would be near `q` (Lemma 2.1(ii),(iii)) and its image would lie on the second sheet. So `W' = c(p')`. ∎

### 5.3 What remains open

*(State before Theorem 3 of `solution.md`. With that theorem nothing is open for admissible exteriors. What is said here about strictly admissible exteriors is unchanged.)*

1. **Case II (`F` not injective on the open ball).** Open are: for admissible exteriors, all `F` with `H >= 0` everywhere that satisfy none of the conditions (a), (b), (c) of Theorem 6 and are covered neither by Theorem 7 nor by Theorem 8; for strictly admissible exteriors, all `F` outside the class of Theorem 3. For weakly admissible and for e-admissible exteriors, and with a bound for the area or the index of the spheres that count, nothing is open (Theorems 4, 5 and 9). For `H > 0` Case II is all that remains of the target, by Theorem 2(A). For strictly admissible exteriors one should not expect `m_B = 0` here: [DS, Theorem 1.4] states that the Bartnik capacity of an admissible domain (one that has an extension in the sense of that paper) is positive unless the domain embeds isometrically in `R^3`.
   (This is no proof that `m_B(γ,H) > 0`: their extensions are smooth across the boundary of the domain and contain no closed minimal surface except possibly their own boundary.) So nonattainment does not follow as in Section 2. If admissible exteriors exist, one has to exclude a static vacuum minimiser of positive mass, and we have no method for that.
   The barrier argument of 4.3 does not extend to `H >= 0`, by the remark at its end; and Theorem 5 does not control minimal spheres of unbounded area. Theorem 9 controls those that are embedded; for minimal spheres with self-intersections the compactness theorems used there are not available (remark at the end of 4.15). Theorem 6 controls all minimal spheres, but it needs a pocket with a circle-valued function `f` that has no local maximum on minimal surfaces (property (P) in 4.8). For a general `F` with `H > 0` we do not know how to find one.
   (The obstacle is the maximum of `f` on `∂M`. Suppose that `f` is smooth with `df ≠ 0` near a local maximum point `p` of `f|_{∂M}`, and that its sublevel sets are mean convex, i.e. `tr_ΠHess f >= 0` for `Π = ker df`. As `Δ_γf = tr_ΠHess f-H<N,∇f>` at `p` and `H(p) > 0`, the normal `N` into the pocket points in the direction of increasing `f`. So just above `p` the level sets of `f` are not cut by the body near `p`: they have to pass over it. The tips of a tube, and the ends in the cases (b) and (c) of Theorem 6, where a handle can be attached, leave room for this; in Theorem 7 the whole body lies in a big tube, where the level sets can pass over its highest point; and at a long straight bar (Theorem 8(b)) the body is so thin in comparison with its length that a wide tube can be attached, in which they pass over the bar. At a general point of `∂M`, if the body does not fit into such a tube, we do not know how to make this room. For a body with `H > 0` this is the only obstacle to the construction in 4.11: apart from the two ends of the handle it uses only `H > 0`, and the end of the handle where the level sets meet the body again can always be placed at an elliptic cap, if the other end is thin enough.)

   For `H >= 0` the first alternative of the target never holds if exteriors with horizons are counted, as in [A19, Conjecture 4.1]: take the pocket `P ≅ B̄` of Lemma 4.7(2), which has `R > 0` everywhere, and join one of its points by one neck (4.2) to an almost flat `R^3`; so the data of every `F` with `H >= 0` (injective or not) have exteriors of arbitrarily small mass that are diffeomorphic to `R^3 \ B`. They contain a minimal sphere, in the neck, that encloses `∂M`.
   For `H > 0` this is the usual doubling argument: the layer of 2.8 can be put directly on the given body, and this works for every compact body `Ω ≅ B̄` with `R >= 0` and `H > 0`. We state it because [A19, (1.4)] and [AJ19, Section 1, after Conjecture I] list the existence of extensions as open even if horizons are allowed, and [A19, Section 2, after Conjecture 2.4] proposes the class of immersed spheres as a testing ground for this question. If `H < 0` somewhere, there may be no exterior at all, by Theorem 3.

   So for `F` of Case II with `H > 0` the target says: there is no admissible exterior, or no static one attains the infimum. Except for the bodies of Theorems 6, 7 and 8 we cannot decide this. Strictly admissible exteriors do exist for small overlaps (a related openness result, for metrics of class `C^{m,α}`, is [AJ19, Proposition 3.1]):

   **Remark.** Let `F` be as in Theorem 2(B) with `Z_0 = ∅` (for example with finitely many contact points: take `Z_i = {p_i}`, `V_i = -ν(p_i)`), and let `F_n -> F` in `C^∞(B̄)`, where `F_n` need not be injective on `B`. Then for large `n` the data of `F_n` have strictly admissible exteriors, and their masses can be chosen to tend to `0`.
   *Proof.* Make the constructions of 2.2 and 2.3 for `F_n` with the same discs, cutoffs and `V_i`, and with `α = 1`; the resulting `Y, P, f_s` and collars converge smoothly to those of `F`. Fix `ε`, then `t`. As `Z_0 = ∅`, the map `F_t` is an embedding of `B̄` (Lemma 2.4). So its analogue for `F_n` is an embedding for `n >= n(t)`, and `M_t` can be formed for `F_n`.
   Its metric is flat over `U ∪ 𝒱_1` and outside the collar, and it converges to `ḡ_t` as `n -> ∞` with `t` fixed; so do the functions `h, G` (in `C^1` up to the boundary, and with the bounds of Lemma 2.6 for slightly larger constants). The maximum of `|f-x_0|` at `p_*` is nondegenerate (its Hessian is negative definite, since `K` lies in a ball of radius `< R_*` that touches it at `y_*`), so for large `n` also `|f_n-x_0|` has only one maximum point. Hence the steps 2.6-2.9 apply for large `n` and give a strictly admissible exterior with mass `<= Cε`. ∎
2. **Case I (contact) when neither (A) nor (B) holds**; for admissible exteriors only if `H >= 0` everywhere and `F` is not as in Theorem 6 or 7. Examples: a ball in a socket that covers a closed hemisphere (then no `V` satisfies `<V,ν> < 0` on the contact face); and a flat and a curved plate that are joined by a pillar and seal a toroidal cavity (Section 0 and the remark at the end of 2.16; the wall of the cavity is connected, so only one rigid motion is available for both rims, and (a2) fails). In both examples `H < 0` somewhere, so by Theorem 4 they are open only for strictly admissible exteriors. For weakly admissible and for e-admissible exteriors nothing is open in Case I either.

We do not know whether the target is true in these cases.

*Heuristic remark (formal asymptotics; not proved, not used anywhere).* Let two sheets of `f(S^2)` with outward mean curvatures `H_1, H_2`, `q = H_1 + H_2 > 0`, overlap by a small depth `d`. Suppose that an exterior separates them by a gap of small width `θ`, with relative sliding `P`. Averaged over the gap, `R >= 0` becomes
`q - Δθ >= ½θ|S|²`, where `S` is the trace-free part of `(γ_2-γ_1-L_Pγ)/2θ`, and to leading order the mass is `(1/8π)∫(q-Δθ)`. (Terms `θK`, `θH_i²` are dropped; this is justified only where `S` is large, that is, where the gap closes while the two metrics differ. Only this regime is used below.) Without `S` this is an obstacle problem for `θ`, and the gap closes along a curve in the limit. With `S`, closing the gap forces the two metrics `γ_1+L_Pγ` and `γ_2` to agree along this curve. If the two pieces of surface which it encloses have different total Gauss curvatures, then by Gauss-Bonnet the geodesic curvatures `k_1, k_2` of the curve in the two metrics do not have the same mean value.
Then at a distance `x` from the curve the two metrics differ by about `bx`, `b = 2(k_2-k_1)`, in the direction of the curve, and by about `-bx` in the normal direction (the trace of the difference is only `O(θ)`). For a gap `θ = w + cx²` this gives `∫½θ|S|² dx = (b²/4)∫x²(w+cx²)^{-1}dx` per unit length of the curve, which is smaller by `πb²√w/(4c^{3/2})` than for `w = 0`.
So opening the gap by `w` lowers the mass by an amount of order `b²√w` and raises it only by an amount of order `w`. So in this model the minimiser keeps a positive gap, and it is static vacuum. This suggests that the target may *fail* for generic small overlaps, if only strictly admissible exteriors are considered. (For admissible exteriors it holds for these small overlaps, by Theorem 4 if `H < 0` somewhere, and by Theorem 7 if `H > 0`, or if `H >= 0` and the body with the contact satisfies (i) or (ii) of that theorem: there the body can be hidden behind two small necks, and the exteriors with a thin gap are not the ones of smallest mass.) A proof would need an existence theorem for mass minimisers with a thin gap, which is not available.

### 5.4 References

The arXiv versions were used; the numbers of theorems and sections refer to them. (Statements and hypotheses of the results that are used in proofs were compared with the sources; their proofs were not checked. The theorems of Meeks-Yau and of Schoen-Simon, and results of Colding and Minicozzi on minimal discs, are quoted in 4.15 from the papers named there; the original papers were not opened. The same holds for two well-known facts that are used in 4.15 without a source, the criterion of Fischer-Colbrie and Schoen for stability and the maximum principle of Omori.)

- [A19] M. T. Anderson, *Recent progress and problems on the Bartnik quasi-local mass*, arXiv 1903.03822.
- [AJ19] M. T. Anderson, J. L. Jauregui, *Embeddings, immersions and the Bartnik quasi-local mass conjectures*, arXiv 1611.08755.
- [BMN] S. Brendle, F. C. Marques, A. Neves, *Deformations of the hemisphere that increase scalar curvature*, arXiv 1004.3088.
- [BT] J. Bernstein, G. Tinaglia, *Topological type of limit laminations of embedded minimal disks*, arXiv 1309.6260.
- [CDL] T. H. Colding, C. De Lellis, *Singular limit laminations, Morse index, and positive scalar curvature*, arXiv math/0208100.
- [CM5] T. H. Colding, W. P. Minicozzi II, *The space of embedded minimal surfaces of fixed genus in a 3-manifold V; Fixed genus*, arXiv math/0509647.
- [Co] B. Coskunuzer, *Embedded Plateau problem*, arXiv 1005.1723.
- [DPM] G. De Philippis, F. Maggi, *Regularity of free boundaries in anisotropic capillarity problems and the validity of Young's law*, arXiv 1402.0549, and *Dimensional estimates for singular sets in geometric variational problems with free boundaries*, arXiv 1407.4834.
- [DS] C. Dong, A. Song, *Stability of Euclidean 3-space for the positive mass theorem*, arXiv 2302.07414.
- [GNS] A. Grigor'yan, N. Nadirashvili, Y. Sire, *A lower bound for the number of negative eigenvalues of Schrödinger operators*, arXiv 1406.0317.
- [J18] J. L. Jauregui, *Smoothing the Bartnik boundary conditions and other results on Bartnik's quasi-local mass*, arXiv 1806.08348.
- [McC] S. McCormick, *An overview of Bartnik's quasi-local mass*, arXiv 2401.05128.
- [MPR1] W. H. Meeks III, J. Pérez, A. Ros, *Limit leaves of a CMC lamination are stable*, arXiv 0801.4345.
- [MPR2] W. H. Meeks III, J. Pérez, A. Ros, *Local removable singularity theorems for minimal laminations*, arXiv 1308.6439.
- [QY] H. Qiu, J. Yin, *A residual counterexample to the Finite Genus Finite Index Conjecture on RP^3*, arXiv 2612.16193.
- [RST] H. Rosenberg, R. Souam, E. Toubiana, *General curvature estimates for stable H-surfaces in 3-manifolds and applications*, arXiv 0902.3572.
- [ST02] Y. Shi, L.-F. Tam, *Positive mass theorem and the boundary behaviors of compact manifolds with nonnegative scalar curvature*, arXiv math/0301047.
- [Wh] B. White, *Curvatures of embedded minimal disks blow up on subsets of C^1 curves*, arXiv 1103.5551.
- For comparison or for the method only: Z. An, L.-H. Huang, *Strict stability of the ADM mass and static vacuum extensions*, arXiv 2609.28101; M. T. Anderson, *The Bartnik quasi-local mass conjectures*, arXiv 2308.01202; R. Buzano, R. Haslhofer, O. Hershkovits, *The moduli space of two-convex embedded spheres*, arXiv 1607.05604; O. Chodosh, N. Edelen, C. Li, *Improved regularity for minimizing capillary hypersurfaces*, arXiv 2401.08028; D. McFeron, G. Székelyhidi, *On the positive mass theorem for manifolds with corners*, arXiv 1104.2258; S. McCormick, *Gluing Bartnik extensions, continuity of the Bartnik mass, and the equivalence of definitions*, arXiv 1805.09792; P. Miao, *Positive mass theorem on manifolds admitting corners along a hypersurface*, arXiv math-ph/0212025; Y. Wu, *Capillary surfaces in manifolds with nonnegative scalar curvature and strictly mean convex boundary*, arXiv 2405.03993.

