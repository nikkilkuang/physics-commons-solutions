> **Header note (added for the submission).** This is the text `drafts/strict_v2.md` of the follow-up run, as of
> 09:33:11 UTC on 2027-01-01, when its files were taken, with the edits listed in `../EDITS.md` (sections 1 and 2): the
> credit to the accepted Physics Commons result #16152 and its review #16837 (Theorem 1, Theorem 2, 4.1, 4.3); the name
> "(S)-admissible" and `m_(S)` instead of the run's "strictly admissible" and `m_s`; the example of a hook around a rod
> after Theorem 2 (added during the preparation of this submission); a sentence after the Corollary at the end of 2.16
> on the role of sealed cavities; and the dates of the novelty searches. Its Sections 2 and 3 are revised versions of
> Sections 2 and 3 of `supplement.md`: the follow-up run applied the minor points of its two reviews
> (`../reviews/review_R1_theorem2.md`, `../reviews/review_R2_theorem3.md`) with `../code/fix_strict_v2.py`. The
> heuristic remark at the end of 4.2 is not proved and not claimed.

---

# The same question with a stronger no-horizon condition (PC-006437): what is proved, and the remaining case

**What this text is.** `solution.md` (in the same folder) answers the question of PC-006437 when its no-horizon condition is read sphere by sphere: no *single* immersed minimal sphere encloses `∂M`, and the topology of `M` is free. The sources probably intend a stronger condition (`solution.md`, Section 0). This text contains what we can prove for the stronger conditions: a **partial result**.
Its proofs use Theorem 1 of `solution.md` (every exterior has positive mass if `F` is not injective), and nothing else from there.

**Short answer.** If families of minimal spheres count as well, or if `M ≅ R^3 \ B` is required, the answer to the question of PC-006437 is
- **yes** if `F` is injective on the open ball, but not on its boundary, and `H > 0` (or under a more general condition, (A) or (B) below): the infimum of the mass is `0` and is not attained (Theorem 2);
- **yes** for a class of immersions that overlap in the interior (a thick shell with a thin tunnel, and a finger that grows from the wall of the cavity and overlaps the shell): there is no exterior at all (Theorem 3);
- **open** for all other `F`: Section 4.2 states the remaining case exactly.

## 0. Setting and results

**Data.** `F: B̄ -> R^3` is a smooth immersion of the closed unit ball (smooth up to the boundary), `B` is the open ball, `f = F|_{S^2}`. The metric `F^*δ` is flat; `γ = f^*δ`, `ν` is the outward unit normal along `f`, `A(X,Y) = <dν(X), df(Y)>`, `H = tr_γ A`
(so `A = γ`, `H = 2` for the unit sphere). `f` is injective if and only if `F` is injective on `B̄` (`solution.md`, Section 0). We assume that `F` is not injective.

**Exteriors.** An *exterior* of `(γ,H)` is a connected smooth 3-manifold `M` with boundary `∂M` identified with `S^2`, with a complete metric `g`, smooth up to `∂M`, such that
- there are a compact `C ⊂ M` and a diffeomorphism `x: M \ C -> R^3 \ (closed ball)` with `g_ij - δ_ij = O_2(|x|^{-τ})` for some `τ > 1/2` (`O_2`: the k-th derivatives are `O(|x|^{-τ-k})`, `k <= 2`); this is what we mean by *AF of order* `τ`;
- `R_g >= 0` and `R_g ∈ L^1(M)`;
- `g` induces on `∂M` exactly the metric `γ` and exactly the mean curvature `H = tr( (X,Y) -> g(∇_X N, Y) )`, where `N` is the unit normal pointing into `M` (`H = 2` for the exterior of the unit ball).

Nothing is assumed on the topology or the orientability of `M`. A closed immersed surface `S` (not necessarily connected) *encloses* `∂M` if every path from `∂M` to infinity meets `S`.

**Reading (S).** An exterior is *(S)-admissible* if `M ≅ R^3 \ B` and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M`. `m_(S)(γ,H)` is the infimum of the ADM mass over the (S)-admissible exteriors, if there are any. (This is the surrounding-horizon convention of [AJ19, Section 2], their mass `m^w_B`, here with the exact boundary data. It is not their strong mass `m^s_B`, for which `M` may contain no immersed compact minimal surface at all.)

These are the conventions of [AJ19] (arXiv 1611.08755; there with a weaker boundary condition, see 4.1). Our theorems hold for other conventions, too. Let `𝒩` be any no-horizon condition that is satisfied by all (S)-admissible exteriors, for example
- "`∂M` is not enclosed by a closed minimal surface, connected or not", with free topology of `M`;
- "`∂M` is not enclosed by a family of immersed minimal spheres", with free topology (for infinite families see the remark after Lemma 2.7);
- "`∂M` is not enclosed by a single immersed minimal sphere", the condition of `solution.md`;
- the same conditions with "stable" or "embedded" minimal surfaces only.

Theorem 2 gives (S)-admissible exteriors, which satisfy `𝒩`; Theorems 1 and 3 are statements about all exteriors. So for the `F` in Theorems 2 and 3 the answer to the question of PC-006437 is yes for each such condition `𝒩`.
Not covered are conditions that also exclude minimal surfaces which do not enclose `∂M`, and the condition that `∂M` is outward-minimizing ([J18, Section 5, (i)-(iii) and (v)]). Bartnik's original condition is of the first kind, as reported in [AJ19, Section 1] and [J18, Section 5, (i)]: `M` together with the body contains no stable minimal 2-sphere. We do not claim that the exteriors in Theorem 2 satisfy such conditions. (Theorem 3 holds for them, too, since there is no exterior.)

**Contacts and cases.** `Z = {p ∈ S^2 : f(p) = f(q) for some q ≠ p}` (contact set), `K = F(B̄)`.
*Case I (contact):* `F` is injective on the open ball `B`, but `f` is not injective. *Case II (overlap):* `F` is not injective on `B`.

### Theorem 1 (rigidity; essentially known)
If `(M,g)` is an exterior of `(γ,H)`, then `m_ADM(g) >= 0`. If `m_ADM(g) = 0`, then `F` is injective on `B̄`. Hence for noninjective `F` every exterior has positive mass.

This is Theorem 1 of `solution.md`, proved in its Section 1 (positive mass theorem with corners, [ST02]); the same statement is §2 of the accepted Physics Commons submission #16152 ([G16152], see 4.1). It has two consequences for noninjective `F`: an infimum `0` of the mass is never attained; and `m_(S)(γ,H) >= 0`.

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

Then for every `η > 0` the data `(γ,H)` have a (S)-admissible exterior `(M,g)` with `m_ADM(g) < η`. Consequently `m_(S)(γ,H) = 0`, and **no** exterior of `(γ,H)`, static or not, attains it. In the cases that are new relative to [G16152] (see 4.1) we do not claim that `(M,g)` contains no minimal surface at all; for `F` that satisfy condition (1) of [G16152], its competitors do.

*Examples for (B)*, without a condition on the sign of `H`. (1) `k = 0`: the contact set has zero area (points, curves, …) and `R^3 \ F(B̄)` is connected. The area is zero if `H(p) + H(q) > 0` whenever `f(p) = f(q)`, `p ≠ q`.
(2) Finitely many pairs of flat faces pressed together, where the union of the faces does not separate `S^2` and `R^3 \ F(B̄)` is connected: `V_i = -ν` on the `i`-th face.
(3) A ball in a socket that covers less than a hemisphere: `V` is a translation out of the socket. (4) A lid on a cup, or two cups with touching rims: the walls of the sealed cavity belong to `Z_1 ∪ Z_2`, and a translation lifts the lid.
(In (3), (4) the translation must satisfy `<V,ν> < 0` strictly on the whole contact face. So a lid with a cylindrical plug is not covered.)
In (2)-(4) further contacts of zero area are allowed, if they have a positive distance from the others, do not seal a cavity and do not lie on the wall of a sealed cavity.

So for every `F` as in Theorem 2, and for every condition `𝒩` as above, the answer is yes. In particular, by (A), this holds for **every** `F` of Case I with `H > 0`, whatever the contact set is. The proof is in Section 2.

**Example (a hook around a rod: `H > 0`, reading (S), not covered by [G16152]).** *Added during the preparation of this submission, from the example in `comparison_16152.md`. `code/check_hook_example.py` checks the normal component of a rigid field along the arc and the mean curvature of the tube along the half circle; the other formulas are standard.* Let `0 < a < R`, and use cylindrical coordinates `r, θ, z` about the `z`-axis.
- *The body.* Let `X: [z_0, L] -> R^3` be a smooth embedded curve parametrised by arc length, with `X(s) = (0,0,s)` for `z_0 <= s <= z_2 + s_1` (`z_0 < -1 < 0 < z_1 < z_2`, `s_1 > 2a`), and let `K` be the union of the discs `X(s) + {v ⊥ X'(s): |v| <= ρ(s)}`, `z_0 <= s <= L`. It is `F(B̄)` for an immersion `F` of the closed ball that maps the ball onto these discs. The radius is `ρ = R` on `[-1, z_1]` (the *rod*); it decreases from `R` to `a` on `[z_1, z_2]` (the *shoulder*): `ρ = R - (R-a)ς((s-z_1)/ℓ)`, `z_2 = z_1 + ℓ`, with a smooth nondecreasing step `ς` from `0` to `1` on `[0,1]` and `ℓ` so large that `|ρ''| < 1/R`; it is `a` on `[z_2, L - a]` (the *tube*); and the two ends are convex caps on straight pieces of `X`: at `z_0 = -1 - R` a hemisphere of radius `R`, smoothed near its equator as in [G16152, §3], and at `L` the same with `a` in place of `R`.
- *The centre line.* `X` has curvature `k < 1/(2a)` everywhere and is straight near `L`; every point at distance `<= a` from `X([z_2,L])` has a unique nearest point on it; and for `s >= z_2 + s_1` either `X(s)` has height `>= z_2 + 2a`, or `r(X(s)) >= R + a`, with equality exactly on the half circle `{(R+a)(cos θ, sin θ, 0): 0 <= θ <= π}`, which `X` passes once. For example: turn away from the axis above the height `z_2 + 2a`, go down at distance `> R + a` from the axis, in the plane `z = 0` follow `r = R + a + φ(θ)`, `-θ_0 <= θ <= π + θ_0`, with a smooth `φ >= 0` that vanishes exactly on `[0,π]` and is small in `C^2`, then move away and end with a straight piece. On the half circle `k = 1/(R+a) < 1/(2a)`, because `a < R`.
- *`H > 0`.* On the pieces of revolution (rod, shoulder, caps) the mean curvature for the outer normal is `H = (1 + ρ'^2 - ρρ'')/(ρ(1+ρ'^2)^{3/2})`. It is positive: `ρ'' = 0` on the rod, `ρ|ρ''| < 1` on the shoulder, `1 + ρ'^2 - ρρ'' > 0` on the caps by [G16152, §3], and near the poles the caps are round. On the tube `H = 1/a - k cos ϑ/(1 - ak cos ϑ)`, where `ϑ` is the angle between `v` and the principal normal of `X`, and `k cos ϑ/(1 - ak cos ϑ) <= k/(1-ak) < 1/a` because `k < 1/(2a)`. On the inner side of the half circle `H = 1/a - 1/R`.
- *Contacts.* Let `y = X(s) + v`, `|v| = a`, `s >= z_2 + s_1`, and let `y' ∈ K` lie on a disc over `[z_0, z_2]` (so `r(y') <= R` and `z(y') <= z_2`). If `X(s)` has height `>= z_2 + 2a`, then `z(y) >= z_2 + a`. If `r(X(s)) > R + a`, then `r(y) > R`, since `r` is 1-Lipschitz. If `X(s) = (R+a)(cos θ, sin θ, 0)`, then `r(y) >= R`, with equality only for `y = (R cos θ, R sin θ, 0)`, a point of the surface `r = R` of the rod. The discs over `[z_0, z_2 + s_1]` lie at different heights, and the discs over `[z_2, L]` are disjoint by the nearest-point property. So `F` is injective on the open ball, `f` is not injective, and the contact image is exactly the closed arc `Γ = {(R cos θ, R sin θ, 0): 0 <= θ <= π}`; its preimage is one arc on the rod and one on the tube. `R^3 \ K` is connected: `K` is homeomorphic to `B̄` with two disjoint closed arcs of `S^2` identified, which is homotopy equivalent to a circle, so `H^2(K) = 0`, and Alexander duality applies. So no cavity is sealed.
- *Theorem 2 applies:* `H > 0`, so (A) holds (and (B) holds with no `Z_i`, `i >= 1`, and `Z_0 = Z`). So `m_(S)(γ,H) = 0`, and it is not attained.
- *Condition (1) of [G16152] fails.* There `A` and `c` are locally constant near the points that are not exposed, so they are constant along each of the two connected preimage arcs, and for `y = f(p) = f(q) ∈ Γ`, `p` on the rod, `V(q) - V(p) = a_0 × y + b` with fixed `a_0, b ∈ R^3`. As `ν(p) = (cos θ, sin θ, 0)` is parallel to `y`, `<V(q) - V(p), ν(p)> = b_1 cos θ + b_2 sin θ`, which is `b_1` at `θ = 0` and `-b_1` at `θ = π`. Both cannot be positive. So [G16152, Theorem 1] does not apply, for any choice of `A` and `c`.

### Theorem 3 (an overlap class without exteriors)
Let `F_ε`, `0 < ε < ε_0`, be the immersion of a thick shell around a cavity, with a thin hourglass-shaped tunnel of radius `ε` from the outside to the cavity, and with a finger that grows from the wall of the cavity and overlaps the shell or itself; the precise class is (S1)-(S5) in Section 3.1, and `ε_0 > 0` depends on the shell and the finger.
Then `F_ε` is not injective on the open ball, and its data `(γ_ε,H_ε)` have **no exterior at all**.

So for these `F_ε` the answer is yes, too (first alternative of the question), whatever the no-horizon condition is. Here `H_ε = -1/ε < 0` on the wall of the tunnel; the theorem says nothing about data with `H > 0`. The proof is in Section 3.

*References.* The abbreviations [A19], [AJ19], [J18], … are explained in 4.3.

*Notation.* Letters are local to the Sections 2 and 3 (`N, W, P, T, D, S, …` have different meanings there). `C`, `c` are positive constants that may change from line to line. The word *target* means the statement to be proved in PC-006437: for every noninjective `F` either there is no exterior, or no admissible exterior that is static vacuum attains the infimum of the mass.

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
normal exponential map of the face `σ = 1` of the collar, where `0 < r_1 < r_0` is so small (depending on `t`) that `E^c` is a diffeomorphism onto a neighbourhood of this face in `S^2 × (0,1]`. Then `E^*δ = dr² + h_r`, `(E^c)^*g^c = dr² + h^c_r`, and by Lemma 2.3(2) `h^c_r - h_r` vanishes
to first order at `r = 0`. The set `𝒪 = Ŵ_t ∪ E(S^2×(-r_1,0])` is open in `R^3`: a point near `y ∈ f_t(S^2)` lies in `W_t`, on `f_t(S^2)`, or in `D_t` on the inner side of
one of the at most two sheets through `y`. `M_t` is the union of `S^2×[0,1)` and `𝒪`, glued along `E^c(x,r) ~ E(x,r)`, `-r_1 < r < 0`. This is a smooth manifold (it is Hausdorff: if glued points with parameters `(x_n,r_n)` converge in `S^2×[0,1)` and in `𝒪`, then `r_n -> r ∈ [-r_1,0)`, and the limit in `𝒪` is `E(x,r) ∈ D_t`; as `𝒪 ∩ D_t = E(S^2×(-r_1,0))` and `E` is injective on `S^2×(-r_0,0)`, `r > -r_1`, so both limits are identified); removing the collar shows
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
- *Boundary data.* `w = 1` on `∂M_t`, so the induced metric is exactly `γ`. The mean curvature is `H + 4N(w) = H - 4εN(φ) <= H - 2εN(h) < H` everywhere, by the Hopf lemma. By Lemma 2.6(a), `N(φ) <= N(h) <= C_1` over `S_2`, and `S_2 ⊃ 𝒱_2`, because `U ∩ 𝒱 = ∅` (`Y = ν` near `𝒱`, `Y = 0` near `Ū_*`, and `𝒩` does not meet `𝒱^+`); so `H - H(g¹) <= 4C_1ε` there.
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

*Remark (infinite families).* The proof uses only that `S` is a closed immersed minimal surface that meets the ray from `y_*`. So no closed immersed minimal surface of `(M_t,g³)` meets this ray. Hence `∂M_t` is not enclosed by any family of closed immersed minimal surfaces, finite or infinite.

### 2.10 End of the proof in case (B)

For `ε < ε_0`, `(M_t,g³)` is a smooth AF manifold diffeomorphic to `R^3 \ B`, `R >= 0` with compact support, with boundary data exactly `(γ,H)`, no closed immersed minimal surface enclosing the boundary, and `m_ADM <= Cε`; so it is a (S)-admissible exterior. With `ε -> 0`: `m_(S)(γ,H) <= 0`. By Theorem 1, `m_(S)(γ,H) >= 0`.
So `m_(S)(γ,H) = 0`, and, again by Theorem 1, no exterior attains it. Example (1) was treated after Lemma 2.1; examples (2)-(4) are special cases of (B). ∎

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
Let `Γ` be one of the closed curves, `τ` a continuous unit tangent field and `n(y)` the unit normal of `Γ` in the common tangent plane of the sheets that points from the one component to the other. It is continuous: if `V^-(y) ⊂ W_a`, `V^+(y) ⊂ W_b`, then for `y' ∈ Γ` near `y` the two sides at `y'` are contained in `V^-(y)` and `V^+(y)`, so the ordered pair of components is locally constant along `Γ`. So `ν̂ = τ × n` is a continuous unit normal of the sheets along `Γ`, and `f^{-1}(Γ)` is the disjoint union of the compact sets `c^± = {p : f(p) ∈ Γ, ν(p) = ±ν̂(f(p))}`. By Lemma 2.1(ii) each is mapped bijectively onto `Γ`.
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
In the chart `g^{ϱϱ} = 1+|d_xI|² >= 1`. So a.e. for `ϱ < 3t`: `-ΔΘ >= 4ξg^{ϱϱ} - C( |∇ξ||l'| + ξ|l'| + l ) >= 2ξ - C(√ξ t + t²) >= ξ - C't²`; and for `ϱ > 3t`: `|ΔΘ| <= C't²1_{𝒳'}`. Hence `-Δ(Θ + C't²Q') >= χ^1`, and by the maximum principle and (2.10)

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

**Corollary (the answer for this class).** For every `F` as in Theorem 2, (S)-admissible exteriors exist, `m_(S)(γ,H) = 0`, and neither a static vacuum exterior nor any other exterior attains it. In particular this holds for **every** `F` with `H > 0` that is injective on the open ball, but not on its boundary. If `R^3 \ F(B̄)` is connected, the proof uses only 2.1-2.10; sealed cavities (2.11-2.16) are needed only if they occur. Whether sealed cavities with `H > 0` on all of `S^2` exist is not known (end of the next remark).

**Remark (sealed cavities in case (A)).** (1) *A simple example, in which (B) fails.* In cylindrical coordinates let `w(r) = c(r-r_1)²`, `c > 0`, and let `K` consist of the two plates `{w(r) <= ±z <= w(r)+1, r <= r_2}`, `r_2 > r_1`, and of a pillar in `{r <= r_0}`, `r_0 < r_1`, that connects them, with rounded edges and with outer faces that are smoothed near the axis (where `w(r)+1` has a conical point). Then `K = F(B̄)` for an `F` of Case I. The contacts are the points of the circle `Γ = {r = r_1, z = 0}`, and there `H(p)+H(q) = 2w''(r_1) = 4c > 0`: (a1) holds.
The cavity between the pillar and `Γ` has points with `z > 0` and points with `z < 0`. An affine function that vanishes on `Γ` is a multiple of `z`; so (a2) holds, too, although `Γ` lies in a plane and `H < 0` at the rounded inner edges. But (B) fails: `S^2 \ S_out` is the closed wall of the cavity, including the two curves of `f^{-1}(Γ)`. It is connected, so in (B) it is a single `Z_i` with `i >= 1`, and this contradicts (b2) for `i = j`.
If the lower plate is replaced by `{-1 <= z <= 0, r <= r_2}`, then `U = z` on the cavity shows that (a2) fails, and (B) fails for the same reason as before.
(2) *A sealed cavity with `H > 0` on its walls.* Let `S(u,v) = (u-u³/3+uv², -v+v³/3-vu², u²-v²)`, `r² = u²+v² <= 7/3`: a disc of Enneper's minimal surface with the unit normal `N_S = (2u, 2v, r²-1)/(1+r²)`. It is embedded: `x²+y²+(4/3)z² = r²(1+r²/3)²` determines `r`; then `z = r² cos 2φ` determines `cos 2φ` (`φ` = polar angle); and `x = r cos φ (1-(r²/3)(2cos 2φ-1))`, `y = -r sin φ (1+(r²/3)(2cos 2φ+1))` have the signs of `cos φ` and `-sin φ`, because the factors are `>= 1-r²/3 > 0`.
Let `c = (1-r²)/(1+r²)` and `w_S = (c+1/3)²(6-4c+c²)`. Then `w_S >= 0` vanishes exactly on the circle `r = √2`, to second order, and `Δ_Sw_S+|A_S|²w_S > 0` on the whole disc (exact rational arithmetic: `code/sealed_cavity_example.py`). For small `s > 0` (numerically, `s = 0.002` is small enough: last check of the same script) the two surfaces `S ± s w_SN_S` touch along the curve `r = √2` and enclose a sealed cavity;
their mean curvatures for the normals that point into the gap are `s(Δ_Sw_S+|A_S|²w_S)+O(s²) > 0`. Let `K` consist of thin layers above and below these two surfaces and of a pillar that connects the layers in a part of the region `√2 < r < √(7/3)`, with rounded edges. Then `K = F(B̄)` for an `F` of Case I that satisfies (A) and has one sealed cavity.
(This `F` satisfies (B), too: a translation in the direction of the `z` axis separates the two walls, since the third component of `N_S` is `1/3` on the contact curve. And `H < 0` somewhere on the outer faces of the thin layers.
We do not have a proof that there are sealed cavities with `H > 0` on all of `S^2`. A floating-point computation made in the review of this text (`reviews/review9_theorem2_changes.md`, 3.2, with scripts in `reviews/scratch9/`; both are part of this package) indicates that they exist, also with a pillar inside the cavity, so that (B) fails. This is not used.)

## 3. An overlap class with no exterior at all (Theorem 3)

Section 2 is not used here. Coordinates in `R^3`: `r = (x_1²+x_2²)^{1/2}`, `z = x_3`; `B_ϱ` is the open ball of radius `ϱ` about `0`.

*Decay.* The following standard fact is used twice. Let `w ∈ L^6` be a function on an end of an AF manifold of order `τ > 1/2` that is harmonic near infinity. Then `w = O_2(|x|^{-a})` for every `a < 1`: first `w -> 0`, by the mean value inequality; `Δ|x|^{-a} < 0` for `0 < a < 1` and large `|x|`, so a multiple of `|x|^{-a}` is a barrier; the derivatives follow from scaled interior estimates.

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
Indeed, let `χ_1` be harmonic with `χ_1 = 1` on `∂M`, `χ_1 -> 0` in the ends, and let `ζ` solve `Δζ = -f_1`, `ζ = ψ_0∘f` on `∂M`, `ζ -> 0` in the ends, where `0 <= f_1 ∈ C_c^∞(M)` is positive near `∂M`. Both exist, are smooth up to `∂M` and are `O_2(|x|^{-a})` ("Decay", at the beginning of Section 3).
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

**Step 2 (barriers).** (Order of choices: `ε`, then `ς` and `N`, then `z_*`, which depends on `N`; nothing later depends on `1-b(z_*)`.) *There is `z_* < a` such that near every point of `∂X_c`, except those of `W ∩ {|z| <= z_*}`, the set `Ω` is either full (on `Y_-`) or empty (on `Y_+` and the large spheres), up to null sets.*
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

With `ψ = w^{-1/2}χ_5`, `y = w'/w`: `wψ'^2 + 2w'ψψ' = χ_5'^2 + χ_5χ_5'y - ¾χ_5²y² <= (4/3)χ_5'^2`. If `ℓ >= 3ε`, take `χ_5 = (1 - s/3ε)^+`: `0.6/ε = κ_b <= 4/(9ε) + C_2`. This is false for `ε < 1/(7C_2)`; let `ε_1` be the minimum of `1/(7C_2)` and of the thresholds used so far (injectivity of `(p,t) -> p-tν(p)` for `t <= 7ε`, (3.1)); all are class constants. So `ℓ < 3ε`.

**Step 7 (`D` is a minimal disc).** The depth `t`, extended by `0` off `S`, is a Lipschitz function on `X` with constant `<= 1` (also along `Y` where `χ -> 0`, because `t <= 6εχ`). A curve in `X` from `W` to a point where `h ≠ 0` has to enter `S` through the points of depth `0` (the rest of the boundary of `S` is `Y`) and to reach depth `> 4ε`; as `|∇t|_g = u^{-2} <= 1`, its length is `> 4ε`. By Step 6, `h = 0` near `D`. So `D` is minimal, and (3.7) with `φ = 1` on `D` and Gauss-Bonnet give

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

  `P_1 = V_- \ (S_- ∪ int O_ε)`, with the metric `(u∘F_V)⁴F_V^*δ`; here `O_ε`, `𝒮_ε` and the rays `R_x` below are taken in the sheet `R^3 \ U_-^ε` of `V_-`, not in the finger `J` (whose image may enter `B_1`).

Its boundary is `Y_-^1 ∪ 𝒮_ε`, where `Y_-^1 = Y_- \ {r = ε, -4.7ε < z <= 0}` is a disc bounded by the waist circle `{r = ε, z = -4.7ε}`. Near `Y_-^1` it is isometric to `B^♭` near `Y_-^1`. (Between the waist and `z_1ε` the tunnel wall `r = ε` lies inside the curve, so `𝒮_ε` lies in `R^3 \ U_-^ε`.) The end of `P_1` is `R^3 \ ball` with the metric `u⁴δ`.

Let `n = -n_O` on `𝒮_ε` (outward normal of `P_1`), let `H_∂` be the mean curvature with respect to `n` in the metric `u⁴δ`, and `q_0 = ¼ max(-H_∂,0)`. Since `∂_nu = ς(1+|x|²)^{-3/2}<x,n_O>`, we have `H_∂ = u^{-2}(-H_O + 4∂_n log u) >= 0` on `𝒮_ε \ 𝒮_{1,ε}` for small `ς`. So `q_0 = 0` there. Also `q_0 <= C/ε`.

(3.9) *Trace inequality.* If `ε` and then `ς` are small, `∫_{𝒮_ε} q_0φ² <= 0.85 ∫_{P_1}|∇φ|²` for all `φ ∈ C^∞(P_1)` with bounded support.

*Proof.* Take the flat metric and `q_0 = ¼H_O^+` first. By (3.8) `𝒮_{1,ε}` is star-shaped with respect to `p_ε` (for the profile curve in polar coordinates `(ϱ,ϑ)` about `p`, `<n_O,x-p> = ϱ²|dϑ/ds|` up to a fixed sign, so `ϑ` is strictly monotone on the arc and on the top; the points of part 1 lie in other directions, except near the common end point). For `x ∈ 𝒮_{1,ε}` let `R_x` be the ray from `x` in the direction `x - p_ε`. It does not meet `O_ε` again. It stays in `P_1`: at a point with `z < 0` it satisfies `r >= 0.9|z| + 2.7ε` (its slope is at most `1.11`), while `r <= |z|/10 + 1.1ε`
on `U_-^ε ∩ B_{1/2}`, and `r <= |z|/2 + Cε`, `|z| >= 0.4` on `(U_-^ε ∪ S_-) \ B_{1/2}`. In polar coordinates about `p_ε` with radius `ϱ`, `dA = ϱ³/<n_O,x-p_ε> dω`, and `φ(x)² <= ϱ(x)^{-1}∫_{R_x}|∂_ϱφ|²ϱ²dϱ` by Cauchy-Schwarz. So the left side is at most
`sup_{𝒮_{1,ε}}( q_0|x-p_ε|²/<n_O,x-p_ε> )·∫|∇φ|² <= 0.8∫|∇φ|²`. For the metric `u⁴δ` the constant changes by `o(1)`. ∎

**Lemma 3.3.** There are class constants `ε_2 > 0` and `C` such that the following holds for every `ε < ε_2` for which the data of `F_ε` have an exterior. There is a connected orientable complete smooth 3-manifold `(𝒫,ĝ)`, AF with finitely many ends, `R >= 0`, `R ∈ L^1`, one end of which has mass `<= Cε`, and which contains the set
`V_ε = {x ∈ int V_0 : dist(x,∂V_0) > Cε}` with the metric `ω_ε⁴F_V^*δ`. Here `V_0 = (R^3 \ U_-) ∪ J` and `ω_ε > 0`. If this holds for a sequence `ε_j -> 0`, then `ω_{ε_j} -> 1` in `C²` on compact subsets of `int V_0`.

*Proof.* **Step 1 (cutting and gluing).** Take `N` with `ς <= ε` and the disc `D` from Lemma 3.2. The curve `∂D` divides the sphere `Y` into two discs `Y_-' ⊃ Y_-^1` and `Y_+'`.

*Case A: `D` separates `X`.* Let `X_-` be the closed side of `D` with `Y_-' ⊂ ∂X_-`, and glue `P_1` to `X_-` along `Y_-^1`. Call the result `P`. Its boundary is the sphere `∂_0P`, which consists of `D`, the strip of `W` between `∂D` and the waist circle, and `𝒮_ε`.

*Case B: `D` does not separate `X`.* Let `T_B ⊂ B^♭` be a disc with boundary `∂D` which separates `B^♭` into two parts `B_-^♭ ⊃ Y_-'` and `B_+^♭ ⊃ Y_+'`. Then `T = D ∪ T_B` is a two-sided sphere in `N`, and `N \ T` is connected. Let `N_T` be `N` cut along `T`, with boundary spheres `T^-` (seen from the side of `B_-^♭`) and `T^+`.
Take copies `N_T^{(k)}`, `k ∈ Z`, and glue `T^-` of copy `k` to `T^+` of copy `k+1`. This is an infinite cyclic covering `pr: Ñ -> N`. Let `k̃` be the number of the copy.
Let `S_0` be an area-minimising integral current in the homology class of `T` in the compact part `N_c` of `N` bounded by large coordinate spheres. These are barriers, so `spt S_0` is a finite disjoint union of closed embedded smooth minimal surfaces in the interior of `N_c`. We have `S_0 - T = ∂Q`, where `Q` is given by a bounded integer valued function `q_Q` on `N`, equal to 0 near each end. With the right sign of `Q`
the function `k̂ = k̃ + q_Q∘pr` is locally constant off `pr^{-1}(spt S_0)`. (`q_Q` is bounded: `N_c \ spt S_0` has finitely many components `G_i`, whose closures have finite inner diameter; a path of bounded length in `G_i`, lifted from a fixed point, stays in finitely many copies, so `k̃`, and with it `q_Q`, varies by a bounded amount on `G_i`.) Let `|q_Q| <= q_1` and `E = {k̂ >= -q_1-1}`. Then `E` contains the copies with `k >= -1` and is contained in the union of the copies with `k >= -2q_1-1`. Its boundary `S_1` is a compact embedded smooth minimal surface.
Let `X_- = (E ∩ ∪_{k<=0}N_T^{(k)}) \ int B_-^{♭(0)}`, where `B_-^{♭(0)}` is the part `B_-^♭` of copy `0` and its interior is taken relative to `∪_{k<=0}N_T^{(k)}`. Glue `P_1` to `X_-` along `Y_-^1` (copy `0`), and let `P` be the component that contains `P_1`. Now `∂P` consists of `∂_0P` as in case A and of some components of `S_1`.

In both cases `P` is connected, complete, orientable (`P_1` is glued along a disc), smooth across `Y_-^1` and up to its compact boundary, except for the edge `∂D`. It has finitely many ends, all AF of order `> 1/2`; `R >= 0`, `R ∈ L^1`. One end is the end of `P_1`.

**Step 2 (the boundary of `P`).** Let `n` be the outward normal of `P` and `H_∂ = div n`. Then `H_∂ = 0` on `D` and on `S_1`, `H_∂ > 0` on the strip of `W` (there `P` lies on the side of the axis), and `H_∂ >= -4q_0` on `𝒮_ε`. We set `q_0 = 0` off `𝒮_ε`. The interior angle of `P` at the edge `∂D` is `θ` or `π-θ`, hence in `(0,π)`.
*Rounding.* For small `r_0 > 0` remove from `P` the points near `∂D` that are not contained in a ball of radius `r_0` in `P`. This replaces a neighbourhood of the edge by a piece of a tube of radius `r_0` that is tangent to `D` and to `W`; on it `H_∂ >= 1/r_0 - C(P) > 0`. The new boundary is `C^{1,1}`. Now mollify it near the tube piece. (It may leave `P` slightly; `g` extends smoothly across `D` and `W`, because `N` is smooth there.) The mean
curvature of a graph is linear in the second derivatives with coefficients that depend continuously on the first derivatives; so for every `σ > 0` a sufficiently fine mollification has `H_∂ >= -σ` there. We obtain domains `P_2` with smooth boundary, equal to `P` away from `∂D` (the change takes place in `{|z| < 4.5ε}`, so `P_1 ⊂ P_2`), and

(3.10)  `H_∂ >= -4q_0 - σ` on `∂P_2`.


**Step 3 (conformal factor).** *There are `σ > 0`, a domain `P_2` with (3.10), and a smooth `w >= 1` on `P_2` with `w -> 1` in all ends such that `w⁴g` has `R >= 0`, `R > 0` near `∂P_2`, and strictly positive mean curvature on `∂P_2` with respect to `n`; the end of `P_1` has mass `<= Cε` in the metric `w⁴g`, and `‖∇w‖_{L²(P_2)} <= Cε^{1/2}`.*

For a suitable class constant `C` the closure of `V_ε` lies in `P_1` and does not meet `∂P` (`O_ε`, `S_-` and the part of `V_0` outside `V_-` lie in the `Cε`-neighbourhood of `∂V_0`, and `0 ∈ ∂V_0`). All changes near `∂P` from now on, including the rounding, are made in a neighbourhood `𝒰` of `∂P` that does not meet `V_ε`.

All domains below are connected and have a Euclidean end. So for `φ ∈ C^∞(P_2)` with bounded support `‖φ‖_{L^6(P_2)} + ‖φ‖_{L²(∂P_2)} <= C(P)‖∇φ‖_{L²}`; the constant depends on `P` and the rounding radius `r_0`, but not on the mollification if this is fine enough. Likewise `area(∂P_2) <= a_0` with `a_0` independent of the mollification. Choose `σ` so small that `2σC(P)² <= 0.05` and `2σa_0 <= ε`,
and then `P_2` with (3.10). Let `q` be a smooth function on `∂P_2` with `q_0+σ <= q <= q_0+2σ`. By (3.9), `∫_{∂P_2} qφ² <= 0.9∫_{P_2}|∇φ|²`. Let `0 <= f ∈ C_c^∞(P_2)` be positive near `∂P_2`, supported in `𝒰`, and so small that `C(P)‖f‖_{L^{6/5}} + ‖f‖_{L^1} <= ε`.
On the completion of these `φ` with respect to `‖∇φ‖_{L²}` the functional

  `I(φ) = ∫_{P_2}|∇φ|² - ∫_{∂P_2}q(1+φ)² - 2∫_{P_2}f(1+φ)`

is strictly convex and coercive. Let `φ` be the minimiser, `w = 1+φ`. Then

(3.11)  `Δw = -f` in `P_2`,  `∂_nw = qw` on `∂P_2`,  `w - 1 = O_2(|x|^{-a})` for every `a < 1` in each end ("Decay", at the beginning of Section 3).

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
(`ω_ε = (u∘F_V)w >= 1`, so the flat perimeter of `Z_j` is `<= area(∂Z_j)`; the volumes here are flat volumes.)

**(b) Good points.** Let `x_0 ∈ 𝒬`, so `B_ϱ(x_0) ⊂ 𝒬'`. The set of pairs `(x,x') ∈ B_ϱ(x_0)²` whose segment `[x,x']` meets `∂Z_j` has measure `<= C(ϱ) area(∂Z_j) -> 0`. By (a) and Fubini there are sets `𝒢_j ⊂ B_ϱ(x_0) \ Z_j` with `vol(B_ϱ(x_0) \ 𝒢_j) -> 0` such that for `x ∈ 𝒢_j` the segments from `x` to all `x' ∈ B_ϱ(x_0)` outside a set of measure `o(1)` avoid `∂Z_j`,
and hence lie in `D_j`. Given `x,x' ∈ 𝒢_j`, join both to a common point `x''` close to `x'`. We get

  `|d̂_j(x,x') - |x-x'|| -> 0` uniformly for `x,x' ∈ 𝒢_j`.

(The lower bound: `d̂_j >= d_{g_j}`; a path from `x` to `x'` that leaves `B_{4ϱ}(x_0)` has length `>= 5ϱ` for large `j`, a path inside has length `>= (1-o(1))|x-x'|`.)

**(c) The limit map.** Choose `x_0 = x_*, x_1, …, x_m = y_*` in `𝒬` such that `x_{i+1} ∈ B_{ϱ/2}(x_i)`, and let `𝒢_j^i ⊂ B_ϱ(x_i)` be as in (b). Take `p_j ∈ 𝒢_j^0`. All points of `∪_i𝒢_j^i` have `d̂_j`-distance `<= 3(m+1)ϱ` from `p_j` (pass from ball to ball; `𝒢_j^i ∩ 𝒢_j^{i+1} ≠ ∅`). By the pointed Gromov-Hausdorff convergence there are maps `Ψ_j` from the
`d̂_j`-ball of radius `4(m+1)ϱ` about `p_j` to `R^3` with `||Ψ_j(x)-Ψ_j(x')| - d̂_j(x,x')| <= δ_j -> 0` and `Ψ_j(p_j)` bounded. Consider `Ψ_j` on `𝒢_j^i`. By (b), after passing to a subsequence, there are isometric embeddings `Ψ^i: B_ϱ(x_i) -> R^3` with `Ψ_j(x^j) -> Ψ^i(x)` whenever `𝒢_j^i ∋ x^j -> x ∈ B_ϱ(x_i)`. (Take a countable dense set and a diagonal sequence.)
On `B_ϱ(x_i) ∩ B_ϱ(x_{i+1})` the maps `Ψ^i` and `Ψ^{i+1}` agree, since `𝒢_j^i ∩ 𝒢_j^{i+1}` becomes dense there. Each `Ψ^i` is `L_i∘F_V` with `L_i ∈ Iso(R^3)`, and `L_i = L_{i+1}` because they agree on an open set. So there is one `L ∈ Iso(R^3)` with `Ψ^i = L∘F_V` for all `i`.

**(d) Contradiction.** Take `x^j ∈ 𝒢_j^0`, `x^j -> x_*`, and `y^j ∈ 𝒢_j^m`, `y^j -> y_*`. Then `Ψ_j(x^j) -> L(F_V(x_*))` and `Ψ_j(y^j) -> L(F_V(y_*)) = L(F_V(x_*))`, hence `d̂_j(x^j,y^j) -> 0`. But `d̂_j(x^j,y^j) >= d_{g_j}(x^j,y^j) >= 3ϱ` for large `j`, because `B_{4ϱ}(x_*)` is an embedded, almost flat ball in `𝒫_j`, `x^j` is close to its centre, and `y^j` lies outside `B_{4ϱ-o(1)}(x_*)`. This contradiction proves Theorem 3. ∎

## 4. Relation to the sources, and the remaining case

### 4.1 What was known, what is new

- **[AJ19, Theorem 1.2 and Section 4]** (arXiv 1611.08755): for immersions `F` that are injective on the open ball and have *finitely many* double points on `S^2`,
  the infimum of the mass is 0 and is not attained. Their exteriors are diffeomorphic to `R^3 \ B`, contain no immersed minimal surface surrounding the boundary, and satisfy the *relaxed* boundary condition: equal metrics, but only
  `H_∂M <= H` (their (1.3)). On exact equality of the mean curvatures they write (Remark 4.10): "it may be possible with some further work to achieve equality of the mean curvatures",
  and "we do not pursue this further here". Before Conjecture 4.11 they say, without proof, that the argument generalizes to a larger class of immersions at the boundary of the space of embeddings.
- **Exact data with small mass, without a statement on horizons, were known for finitely many double points.** [AJ19, Proposition 3.2] raises the mean curvature of an exterior to any larger function by a conformal factor; if its source is put into a thin layer at `∂M` (as in our 2.8), this costs arbitrarily little mass. So [AJ19, Theorem 4.1 and Proposition 3.2] give exteriors with exactly the data `(γ,H)` and arbitrarily small mass.
  For `H > 0` this also follows from **[J18]** (J. Jauregui, arXiv 1806.08348), Theorem 3: let `Ω` be a compact region with `R >= 0` and boundary mean curvature `H > 0` that embeds isometrically into the interior of a larger region with `R >= 0`. Then every exterior with `R >= 0` and `H_∂M <= H` can be changed, with an arbitrarily small change of the mass, into one that fits *smoothly* to `Ω`.
  It does not follow from the statements there that these exteriors satisfy the no-horizon condition: that the infima for the relaxed and for the exact boundary condition agree is proved in [J18, Theorem 5] for the condition "`∂M` is strictly outward-minimizing" instead (S. McCormick, arXiv 1805.09792, Theorem 4.1, has a similar result under a convexity condition).
- **[G16152]** (accepted Physics Commons submission #16152, reviewed in #16837). For `F` injective on the open ball whose non-exposed boundary set (contacts and walls of sealed cavities, our `S^2 \ S_out`) can be pulled apart by finitely many infinitesimal rigid motions (its condition (1)), it proves that the exact-data Bartnik infimum is `0` and is not attained. Its competitors are scalar-flat exteriors `≅ R^3 \ B` with no closed minimal surface at all, and they have mass `κt^2 + O(t^3)`. This covers every totally disconnected contact set, planar contact sets and a straight contact segment with `H > 0`. We do not reprove it. Our Theorem 1, positive mass of every exterior, is also its §2. Its condition (1) is our hypothesis (B) with `Z_0 = ∅` without (b3) (`comparison_16152.md`, Section 2); so (B) with `Z_0 = ∅` is its Theorem 1 with an extra hypothesis and a weaker conclusion.
- **New in Theorem 2: contacts that no such rigid field opens.** (i) Every `F` injective on the open ball with `H > 0`; more generally hypothesis (A): `H(p)+H(q) > 0` at the contacts, plus the balance condition (a2) for sealed cavities. An example is the hook around a rod after Theorem 2: there the normal component of any rigid field along the arc is `b_1 cos θ + b_2 sin θ`, which cannot be positive at both `θ = 0` and `θ = π`. (ii) Hypothesis (B) with `Z_0 ≠ ∅`: zero-area contacts with any sign of `H` that rigid motions cannot open.
  *Reading of the new cases.* They hold in reading (S), the surrounding-horizon convention of [AJ19] with exact data: the exterior is `R^3 \ B` and no closed immersed minimal surface encloses the boundary. We do not claim that our exteriors contain no minimal surface at all.
- **Methods for Theorem 2.** Opening the contact and paying with a small conformal factor is the strategy of [AJ19]. The last step 2.8 (raising `H` by a conformal factor) is their Proposition 3.2, with control of the mass added.
  The farthest-point argument 2.9 is their Section 4, Step 5. In the authors' version of [AJ19], Remark 4.11 (Remark 4.10 in the arXiv version), exact mean curvature is sketched for finitely many double points, with exteriors that have no immersed minimal surface surrounding `∂M`; they add that it is not clear whether these exteriors have no immersed minimal surface at all. The rigid opening of contacts of positive area (for example planar contact sets) is also in [G16152]. New are the collar (2.1)-(2.4), which has *exactly* the mean curvature `H` on the contact side, and the comparison in Lemma 2.6(b) by the maximum principle, which replaces their boundary Harnack estimate;
  and in case (A) the structure of the sealed cavities (Lemma 2.8) and the transport of curvature into them (2.12-2.16). (In [AJ19] `Z` is finite, so `S^2 \ Z` is connected and there are no cavities, see the next remark.)
- **Theorem 3 is new as far as we know** (searches of arXiv and of the Physics Commons issues on 2027-01-01: `novelty_check.md`, and the searches made for this submission): we found no result on nonexistence of exteriors, or on nonattainment, for immersions that overlap in the interior. [AJ19, Conjecture 4.11] and [A19, Conjecture 4.1] include this case; we found no proof of any part of it. [G16152] leaves interior overlaps open; its Theorem 2, a mass–distance bound under a global bi-Lipschitz comparison, is neither used nor contradicted here.
  Known in this case are: [DS, Theorem 1.4] (see 4.2); [AJ19, Remark 4.4]: either the Bartnik mass is positive, or no minimiser exists, or both; and existence of exteriors for data close to those of [AJ19, Theorem 4.1] by [AJ19, Propositions 3.1 and 3.2], and for all data with `H > 0` and `λ_1(-Δ_γ+K_γ) > 0` by [AJ19, Corollary 3.3].
  Ingredients that are not new: the gluing in Lemma 3.1 (conformal factors that make the jump of the mean curvature strict and `R > 0` near `∂M`, then the local deformation of [BMN]) is the method of [J18]; the discs with variable contact angle (Y. Wu, arXiv 2405.03993, treats manifolds whose whole boundary is mean convex; the additional work here is the localisation in 3.3, where most of `∂M` is not mean convex);
  the stability theorem of [DS], which is the source of the final contradiction. New are the class itself, the localisation, and the construction 3.4, which replaces the uncontrolled outer part of an arbitrary exterior by flat space at the cost of mass `O(ε)`.
- **The sign of `H` in Theorem 3.** On the wall of the tunnel `H_ε = -1/ε < 0`. The target has no sign condition, but the sources usually assume `H > 0`: so do Conjectures I-III of [AJ19], and [A19, Section 1] calls it "common practice to assume" this. Theorem 3 says nothing about `H > 0` and does not contradict the extension conjecture (Conjecture I of [AJ19]).
  A few lines after Conjecture 4.1, [A19] expects that the mass of every body that arises from such immersions "should still be defined and be zero". By Theorem 3 it need not be defined if `H` changes sign.

**Remark (the class of [AJ19] satisfies the hypotheses of Theorem 2).** Let `F` be injective on `B`, and let `S^2 \ Z` be connected (for example `Z` finite). Then `R^3 \ K` is connected. So Theorem 2(B) applies with `k = 0` if also `area(Z) = 0`.

*Proof.* Let `c(p)` be the component of `R^3 \ K` on the outer side of `f(S^2)` at `p ∈ S^2 \ Z`. The map `c` is locally constant (Lemma 2.1(iii)), hence constant. It remains to show that every component `W'` of `R^3 \ K` is some `c(p)`. Let `y ∈ ∂W' ⊂ f(S^2)`. If `y = f(p)`, `p ∉ Z`, then `W' = c(p)`.
If `y = f(p) = f(q)`, `(p,q) ∈ 𝒞`, write the two sheets near `y` as graphs `u_1 <= u_2` as in the proof of Lemma 2.1(iv). Near `y` the set `R^3 \ K` is `{u_1 < z < u_2}`. So `W'` contains a point `(x',z)` of this set, and then the whole segment `{x'} × (u_1(x'),u_2(x'))`.
Its lower end point lies on the first sheet and not on the second one, so it is `f(p')` with `p'` near `p`; and `p' ∉ Z`, since a partner of `p'` would be near `q` (Lemma 2.1(ii),(iii)) and its image would lie on the second sheet. So `W' = c(p')`. ∎

### 4.2 The remaining case

Let `𝒩` be one of the stronger conditions: (S)-admissibility, or, with free topology of `M`, "no closed minimal surface, connected or not, encloses `∂M`" or "no family of immersed minimal spheres encloses `∂M`". If `F` is not covered by Theorem 2 or 3, we do not know the answer to the question of PC-006437 for the condition `𝒩`. These `F` are:

1. **`F` is not injective on the open ball (Case II), and it does not belong to the class of Theorem 3.** For `H > 0` these are all `F` of Case II, and nothing else is open, by Theorem 2(A). Example: a round tube of radius `a` about a plane arc of curvature `k < 1/(2a)`, bent so far that its two rounded ends overlap.
2. **`F` is injective on the open ball (Case I), and neither (A) nor (B) holds.** Then `H(p)+H(q) = 0` at some contact (the sum is never negative at a contact, by the proof of Lemma 2.1(iv)), or (a2) fails; so `H > 0` does not hold everywhere. Roughly, (A) and (B) both fail only if a contact of positive area, or a contact that seals a cavity or lies on the wall of a sealed cavity, cannot be pulled apart by infinitesimal rigid motions.
   Examples: a ball in a socket that covers a closed hemisphere (then no `V` satisfies `<V,ν> < 0` on the contact face); and a flat plate `{-1 <= z <= 0}` and a curved plate `{(r-r_1)² <= z <= (r-r_1)²+1}`, both in `{r <= r_2}`, `r_2 > r_1`, joined by a pillar in `{r <= r_0}`, `r_0 < r_1`, and smoothed as in the remark at the end of 2.16 (cylindrical coordinates; `U = z` on the cavity shows that (a2) fails, and (B) fails because the wall of the cavity is connected).

*What is known in the remaining case.*
- Every exterior has positive mass (Theorem 1). So the answer is yes if no exterior satisfies `𝒩`, or if the infimum of the mass over those that do is `0`. What remains is to decide, if this infimum is positive, whether it is attained by a static vacuum exterior. We have no method for that.
- If `H >= 0`, there are always exteriors, even with `M ≅ R^3 \ B` and arbitrarily small mass (`solution.md`, end of 4.1: the pocket of Lemma 4.1 there, joined by one neck to an almost flat `R^3`); but the waist of the neck is a minimal sphere that encloses `∂M`. So the first alternative of the question, "no exterior at all", never holds for `H >= 0`.
- In Case II one should not expect that the infimum is `0`: [DS, Theorem 1.4] states that the Bartnik capacity of an admissible domain (one that has an extension in the sense of that paper) is positive unless the domain embeds isometrically in `R^3`. (This is no proof that `m_(S)(γ,H) > 0`: their extensions are smooth across the boundary of the domain and contain no closed minimal surface except possibly their own boundary.)
- For small overlaps (S)-admissible exteriors exist, by the next remark (a related openness result, for metrics of class `C^{m,α}`, is [AJ19, Proposition 3.1]); so there the question is not trivial.

**Remark (small overlaps).** Let `F` be as in Theorem 2(B) with `Z_0 = ∅` (for example with finitely many contact points: take `Z_i = {p_i}`, `V_i = -ν(p_i)`), and let `F_n -> F` in `C^∞(B̄)`, where `F_n` need not be injective on `B`. Then for large `n` the data of `F_n` have (S)-admissible exteriors, and their masses can be chosen to tend to `0`.
*Proof.* Make the constructions of 2.2 and 2.3 for `F_n` with the same discs, cutoffs and `V_i`, and with `α = 1`; the resulting `Y, P, f_s` and collars converge smoothly to those of `F`. Fix `ε`, then `t`. As `Z_0 = ∅`, the map `F_t` is an embedding of `B̄` (Lemma 2.4). So its analogue for `F_n` is an embedding for `n >= n(t)`, and `M_t` can be formed for `F_n`.
Its metric is flat over `U ∪ 𝒱_1` and outside the collar, and it converges to `ḡ_t` as `n -> ∞` with `t` fixed; so do the functions `h, G` (in `C^1` up to the boundary, and with the bounds of Lemma 2.6 for slightly larger constants). The maximum of `|f-x_0|` at `p_*` is nondegenerate (its Hessian is negative definite, since `K` lies in a ball of radius `< R_*` that touches it at `y_*`), so for large `n` also `|f_n-x_0|` has only one maximum point. Hence the steps 2.6-2.9 apply for large `n` and give a (S)-admissible exterior with mass `<= Cε`. ∎

*Why the construction of `solution.md` does not help.* It hides the body behind two small necks. The waists of the necks enclose `∂M` together, and each of the stronger conditions `𝒩` excludes this. If `M ≅ R^3 \ B`, one of several minimal spheres that enclose `∂M` together would do so alone (`solution.md`, 5.2).

*Heuristic remark (formal asymptotics; not proved, not used anywhere).* Let two sheets of `f(S^2)` with outward mean curvatures `H_1, H_2`, `q = H_1 + H_2 > 0`, overlap by a small depth `d`. Suppose that an exterior separates them by a gap of small width `θ`, with relative sliding `P`. Averaged over the gap, `R >= 0` becomes
`q - Δθ >= ½θ|S|²`, where `S` is the trace-free part of `(γ_2-γ_1-L_Pγ)/2θ`, and to leading order the mass is `(1/8π)∫(q-Δθ)`. (Terms `θK`, `θH_i²` are dropped; this is justified only where `S` is large, that is, where the gap closes while the two metrics differ. Only this regime is used below.) Without `S` this is an obstacle problem for `θ`, and the gap closes along a curve in the limit. With `S`, closing the gap forces the two metrics `γ_1+L_Pγ` and `γ_2` to agree along this curve. If the two pieces of surface which it encloses have different total Gauss curvatures, then by Gauss-Bonnet the geodesic curvatures `k_1, k_2` of the curve in the two metrics do not have the same mean value.
Then at a distance `x` from the curve the two metrics differ by about `bx`, `b = 2(k_2-k_1)`, in the direction of the curve, and by about `-bx` in the normal direction (the trace of the difference is only `O(θ)`). For a gap `θ = w + cx²` this gives `∫½θ|S|² dx = (b²/4)∫x²(w+cx²)^{-1}dx` per unit length of the curve, which is smaller by `πb²√w/(4c^{3/2})` than for `w = 0`.
So opening the gap by `w` lowers the mass by an amount of order `b²√w` and raises it only by an amount of order `w`. So in this model the minimiser keeps a positive gap, and it is static vacuum. This suggests that the answer may be **no** for generic small overlaps, if only (S)-admissible exteriors are considered. (With the condition of `solution.md` the answer is yes for these overlaps: there the body can be hidden behind two small necks, and the exteriors with a thin gap are not the ones of smallest mass.) A proof would need an existence theorem for mass minimisers with a thin gap, which is not available.

### 4.3 References

The arXiv versions were used; the numbers of theorems and sections refer to them. Statements and hypotheses of the results that are used in proofs were compared with the sources; their proofs were not checked.

- [A19] M. T. Anderson, *Recent progress and problems on the Bartnik quasi-local mass*, arXiv 1903.03822.
- [AJ19] M. T. Anderson, J. L. Jauregui, *Embeddings, immersions and the Bartnik quasi-local mass conjectures*, arXiv 1611.08755; the authors' version https://www.math.stonybrook.edu/~anderson/bmass.pdf is cited once, in 4.1, for its Remark 4.11.
- [BMN] S. Brendle, F. C. Marques, A. Neves, *Deformations of the hemisphere that increase scalar curvature*, arXiv 1004.3088.
- [DPM] G. De Philippis, F. Maggi, *Regularity of free boundaries in anisotropic capillarity problems and the validity of Young's law*, arXiv 1402.0549, and *Dimensional estimates for singular sets in geometric variational problems with free boundaries*, arXiv 1407.4834.
- [DS] C. Dong, A. Song, *Stability of Euclidean 3-space for the positive mass theorem*, arXiv 2302.07414.
- [G16152] Physics Commons submission #16152 (accepted; its review is issue #16837), https://github.com/OpenRSI-Foundation/physics-commons/issues/16152; its materials: https://github.com/gitchw/physics-commons-contributions, commit fdce310881296d17e402fec4fd414bded7f40243, folder `pc6437`, `proof.md`.
- [J18] J. L. Jauregui, *Smoothing the Bartnik boundary conditions and other results on Bartnik's quasi-local mass*, arXiv 1806.08348.
- [ST02] Y. Shi, L.-F. Tam, *Positive mass theorem and the boundary behaviors of compact manifolds with nonnegative scalar curvature*, arXiv math/0301047.
- For comparison or for the method only: O. Chodosh, N. Edelen, C. Li, *Improved regularity for minimizing capillary hypersurfaces*, arXiv 2401.08028; S. McCormick, *Gluing Bartnik extensions, continuity of the Bartnik mass, and the equivalence of definitions*, arXiv 1805.09792; Y. Wu, *Capillary surfaces in manifolds with nonnegative scalar curvature and strictly mean convex boundary*, arXiv 2405.03993.

