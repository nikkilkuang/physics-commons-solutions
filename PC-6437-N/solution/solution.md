> **Header note (added for the submission).** The follow-up run's main text in its final form (2027-01-02), built by the run from a header, its drafts (Parts A-I) and its list of references. It has the edits listed in `EDITS.md`: the claim paragraph says that the new results are conditional and leads with their rigidity form; the results of our earlier issues #18047 (Theorems 1, 2, 3, the weak reading) and #18133 (Theorems P, Q, the dichotomy) are marked as theirs and are not claimed again; Parts A-C are the text of #18133's materials (its two marks of added passages now name #18133, and an internal file path is replaced); the run's reviews are described in three sentences, as not independent; two labels of ours (the local form of a compactness theorem in Part E and the localisation of Part E in Section I.8 are argued, not written out; the second is repeated where Corollary C (e) is stated) and the list of the uses of the lower bound for the lapse after Lemma E.2, marked in the text; a classical identity is called classical; two references that were not opened are removed; long paragraphs are split. Paths `code/...` are relative to `solution/`. The files that the text names and that are not included (`contact_case.md`, `comparison_16152.md`, `novelty_check.md`, the run's reviews and sources, the first run's folder) are cited through #18047, #18133 or the Notes of the submission.

---

# PC-006437 in the strong readings: for small overlaps near nondegenerate contacts, a static vacuum exterior could attain the infimum only with exponentially large boundary curvature

**Claim: partial result, conditional.** New here, relative to our accepted issues #18047 and #18133 and to the accepted issue #16152, in the two strong readings (S) and (U) of the no-horizon condition and with exact data, are Theorems N, N⁺, N⁺⁺, S and C with their corollaries (Parts D-I; item 1 below). They are a-priori estimates for static vacuum exteriors of small mass: they exclude attainment of the infimum by static vacuum exteriors of natural classes, but they do not decide attainment for any `F`. Their constants are not explicit, because the proofs are by contradiction.

*Rigidity form.* Let `F_0` be injective on the open ball, but not on `B̄`, with `H > 0` and nondegenerate contacts. Every static vacuum exterior with (S) or (U) of an `F` near `F_0`, with small positive mass `m`, has `∫_{∂M}u|S|² log(1 + |S|) >= 4π - ε` (Theorem N⁺⁺ (a)), `∫_{∂M}u|S|² <= Cm^{1/2}` and `‖A_M‖_{L^q(∂M)} >= exp(cm^{-1/2})` (Theorem N⁺⁺ (b)); there is no such exterior with `u >= θ` on `∂M` (Theorem N⁺). Item 1 states the consequences for the exteriors that attain the infimum, together with Theorems S and C:

1. *Overlaps (main result, Theorems N⁺ and N⁺⁺, readings (S) and (U)).* For small overlaps `F_d -> F_0` (in `C^∞`, `|F_d - F_0|_{C^3} <= C_1d`, depth `>= c_1d`) near a contact immersion `F_0` with `H > 0` and nondegenerate contacts, the exact-data Bartnik infimum is positive, of the order `d²` (Theorems P and Q of #18133), and it is not attained by any static vacuum exterior `(M,g,u)` whose boundary has second fundamental form or Ricci curvature (of `g`) below `exp(c/d)` (Theorem N⁺⁺).
   - It is also not attained if `u >= θ` on `∂M`, for every fixed `θ > 0` and `d < d_θ` (Theorem N⁺; it is enough that this holds at the points of `∂M` whose distance in `M` from the contact points is less than a fixed `ι > 0`, for `d < d(θ,ι)`: Corollary C (e) [Label added during the preparation of this submission: argued, not written out in full; Section I.8, Step 2.]), or if `∂M` keeps the distance `exp(-c/d)` from itself in the sense of Theorem N⁺⁺ (c).
   - In a static vacuum exterior that attains the infimum, the energy `∫_{∂M}u|S|²` (`S` is the difference of the second fundamental forms of `∂M` in `M` and in the body) must be concentrated at the contact points: the part outside a fixed neighbourhood of them is an arbitrarily small fraction of it for small `d` (Theorem C; also for finitely many degenerate contacts).
   - If `F_d` and the exterior have a reflection symmetry that exchanges the two points of each contact pair (for example the bent tube), this is impossible if near one curve on `∂M` in the middle of the body, far away from the contact points, `u >= θ`, or `|A_M| <= exp(K/d)` with any fixed `K`, or `∂M` is separated from itself at a fixed scale; so for small `d` no static vacuum exterior with this symmetry and one of these properties attains the infimum (Theorem S and Corollary C, reading (S)).
2. *Value of the infimum (not new here: Theorems P, Q and the dichotomy are the results of #18133, Theorems 2 and 3 those of #18047).* For every noninjective `F` with `H > 0` the infimum is `0` if and only if `F` is injective on the open ball. If `F` overlaps in the interior, it is positive, with a lower bound in terms of the depth, which has the right order for the small overlaps of Theorem Q.

Theorem 2 of #18047, with Theorem 1, settles the question of PC-006437 (answer: yes) for all `F` with `H > 0` that are injective on the open ball; in the weak reading of #18047 (no *single* immersed minimal sphere encloses `∂M`, free topology) the question is answered for all `F` (Section 1.3). For the small overlaps of item 1 it remains **open** whether the infimum can be attained by a static vacuum exterior that has all of the following properties: exponentially large curvature somewhere on the boundary, a lapse that is small at a boundary point close, in `M`, to a contact point, a boundary that is not `exp(-c/d)`-separated, and an energy that is concentrated at the contact points (Section 1.7). For all other overlaps nothing is proved about attainment, except for the class of Theorem 3, which has no exterior (answer: yes), and for what Theorem C and Corollary C (a)-(c) say about small overlaps with `H > 0` and finitely many contacts (which may be degenerate there).

*Relation to our earlier issues.* Theorems 1, 2 and 3 are the results of our accepted issue #18047 (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437), Theorems P, Q and the dichotomy those of our accepted issue #18133 (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/fd5fb3c2e11177b51d84eb3d39d0afee7d2949dc/PC-6437-P), which says that attainment in the overlap case stays open. They are restated here because Theorems N⁺ and N⁺⁺ build on them; the proofs of Theorem 1 (`theorem1.md`) and of Theorems P and Q (Parts A-C) are included as in #18133, those of Theorems 2 and 3 are in #18047. **Not contained in any Commons issue: Theorems N, N⁺, N⁺⁺, S and C** (Parts D-I).

## 1. Results

### 1.1 Setting and the two readings

`B` is the open unit ball of `R^3`, `F: B̄ -> R^3` a smooth immersion which is not injective on `B̄`, `b = F^*δ`, `γ` the induced metric on `∂B`, `H` the mean curvature of `∂B` in `(B̄,b)` with respect to the outer normal (`H = 2` for the round unit ball). An *exterior* of `(γ,H)` is a smooth connected asymptotically flat (AF) 3-manifold `(M,g)` with one end (in coordinates `x` at infinity `|∂^l(g_{ij}-δ_{ij})| <= C|x|^{-τ-|l|}` for `|l| <= 2`, with some `τ > 1/2`), `∂M = ∂B`, complete up to the boundary, with `R >= 0`, `R ∈ L^1`, which has exactly the boundary metric `γ` and exactly the mean curvature `H` with respect to the normal that points into `M`. A closed immersed surface in `M`, connected or not, *encloses* `∂M` if every path in `M` from `∂M` to infinity meets it.

- **Reading (S)**: `M ≅ R^3 \ B`, and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M`.
- **Reading (U)**: `M` has any topology (orientable or not), and no finite union of immersed minimal spheres encloses `∂M`. An immersed minimal sphere is a minimal immersion `S² -> M`; if `M` is not orientable, this includes a minimal immersion that covers a one-sided minimal projective plane twice.

`m_S(F)`, `m_U(F)` are the infima of the ADM mass over the exteriors that satisfy (S), (U) (`+∞` if there are none). Exteriors with (S) satisfy (U), so `m_U(F) <= m_S(F)`.

*Case I (contact):* `F` is injective on the open ball, but not on its boundary. *Case II (overlap):* `F` is not injective on the open ball.

An exterior is *static vacuum* if there is a smooth `u > 0` on `M`, up to the boundary, with `∇²u = u Ric`, `Δu = 0` and `u -> 1` at infinity.

### 1.2 Theorems

**Theorem N⁺ (small overlaps: no attainment if the lapse is bounded below; readings (S) and (U)).** *Let `F_0` be injective on the open ball, but not on `B̄`, with `H > 0`, and suppose that every contact is nondegenerate: if `p ≠ q` are points of `∂B` with `F_0(p) = F_0(q)`, then the sum `A_{F_0}(p) + A_{F_0}(q)` of the second fundamental forms (on the common tangent plane, each with respect to its own outer normal) is positive definite. Let `θ ∈ (0,1)`. There are `m_0 > 0` and a `C^∞` neighbourhood of `F_0` such that for every `F` in it: every static vacuum exterior with (S) or (U), with mass `<= m_0` and with `u >= θ` on `∂M` is flat. If `F` is not injective, there is no such exterior.*

**Corollary N⁺.** *Let `F_d -> F_0` in `C^∞` be as in Theorem Q, with overlap of depth `>= c_1d` and a limit `F_0` as in Theorem N⁺. Then `cd² <= m_S(F_d) <= Cd²` for small `d`, and for every `θ > 0` there is `d_θ > 0` such that for `0 < d < d_θ` the infimum `m_S(F_d) > 0` is not attained by any static vacuum (S)-exterior with `u >= θ` on `∂M`.* So if it is attained by static vacuum (S)-exteriors `(M_d,g_d,u_d)` for a sequence `d -> 0`, then `min_{∂M_d}u_d -> 0`.

**Theorem N⁺⁺ (static vacuum exteriors of small mass have exponentially large curvature on the boundary; readings (S) and (U)).** *Let `F_0` be as in Theorem N⁺. In the following `(M,g,u)` is a static vacuum exterior with (S) or (U), of an `F` near `F_0`, of positive mass `m = m_ADM(g)` (for noninjective `F` the mass is always positive), and `S = A_M - A_F` is the difference of the second fundamental forms of `∂M` in `M` and in `(B̄,F^*δ)`.*
(a) *For every `ε > 0`, if `m <= m_0(ε)` and `F` belongs to a neighbourhood `𝒱_ε` of `F_0`, then* `∫_{∂M}u|S|² log(1 + |S|) >= 4π - ε`.
(b) *For all `q ∈ (2,∞]` and `p ∈ (1,∞]` there are constants `C, c, m_0 > 0` and a neighbourhood `𝒱` of `F_0` such that for `m <= m_0`, `F ∈ 𝒱`*

    ∫_{∂M}u|S|² <= C m^{1/2} ,    ‖A_M‖_{L^q(∂M)} >= exp( c m^{-1/2} ) ,    ‖Ric_g(ν,·)‖_{L^p(∂M)} >= exp( c m^{-1/2} ) .

(c) *For such `m` and `F`, `∂M` is not `exp(-c m^{-1/2})`-separated.* Here `∂M` is called `ι`-separated if two points of `∂M` with `d_M(x,y) < ι` satisfy `d_{∂M}(x,y) <= 2d_M(x,y)`, and the normal geodesics of `∂M` of length `< ι` minimise the distance to `∂M`.

**Corollary N⁺⁺.** *Let `F_d` be as in Corollary N⁺, `ε > 0`. There are `c > 0`, `d_1 > 0` such that for every `d < d_1` the infimum `m_S(F_d) > 0` is not attained by any static vacuum (S)-exterior that has at least one of these properties: `∫_{∂M}u|S|² log(1 + |S|) <= 4π - ε`; `max_{∂M}|A_M| < exp(c/d)`; `max_{∂M}|Ric_g| < exp(c/d)`; `∂M` is `exp(-c/d)`-separated.* This is a statement about every individual `F_d` with `d < d_1`. Corollaries N⁺ and N⁺⁺ are also true for `m_U(F_d)` and (U)-exteriors, `M` orientable or not. The question of PC-006437 is not settled for `F_d`, because exteriors with larger curvature on `∂M` are not excluded. (We do not know an example of a static vacuum exterior as in Theorem N⁺⁺; the theorem gives necessary conditions.)

*Examples for `F_0`:* a round tube, bent along a circle, whose two strictly convex ends touch; or a tube whose round end touches its own side (Part E, 0.1).

**Theorem N (the same with a bound for `A_M`; readings (S) and (U)).** *Let `F_0` be as in Theorem N⁺, and let `Λ > 0`. There are `m_0 > 0` and a `C^∞` neighbourhood of `F_0` such that for every `F` in it every static vacuum exterior with (S) or (U), with `|A_M| <= Λ` on `∂M` (second fundamental form of `∂M` in `M`) and with mass `<= m_0` is flat; if `F` is not injective, there is no such exterior.* This follows from Theorem N⁺ and Lemma 6 of Part D, and also from Theorem N⁺⁺. Part D contains a separate, shorter proof under the additional pinching condition `0 < κ_1 <= κ_2 < 3κ_1` for the principal curvatures at the contact points.

(In Parts D, E and F only the following is used of (S) or (U): `M` is orientable and no finite union of disjoint embedded stable minimal spheres encloses `∂M`. Part G treats exteriors with (U) that are not orientable.)

**Theorem S (exteriors with a reflection symmetry; reading (S)).** *Let `Q` be the reflection of `R^3` in a plane, `q: B̄ -> B̄` a smooth involution whose fixed point set is a properly embedded disc with boundary `c ⊂ ∂B`, and `F_0` an immersion with `F_0∘q = Q∘F_0` and `H > 0` that is injective on the open ball and has a finite nonempty set of contacts `F_0(p_i^+) = F_0(p_i^-)`, `p_i^- = q(p_i^+)` (they may be degenerate). There is `ϱ_0 > 0`, and for all `ϱ ∈ (0,ϱ_0]` and `ι, θ ∈ (0,1]` there are `m_0, c_S > 0` and a `C^∞` neighbourhood `𝒱` of `F_0` such that the following holds for every `F ∈ 𝒱` with `F∘q = Q∘F`. Let `(M,g,u)` be a static vacuum exterior of `F` with (S) and mass `<= m_0`, such that `q|_{∂M}` extends to an isometry of `(M,g)`. Let `P_ϱ ⊂ ∂M` be the union of the discs of radius `ϱ` around the points `p_i^±`. "`∂M` is `ι`-separated at `x`" means that the two conditions in the definition in Theorem N⁺⁺ (c) hold for this `x` and all `y ∈ ∂M`.*
(a) *Suppose that one of the following two conditions holds: `u >= θ` at all points of `∂M` with distance `<= ϱ` from `c`; or `∂M` is `ι`-separated at all these points. Then* `∫_{∂M\P_ϱ}u|S|² >= c_S∫_{∂M}u|S|²`.
(b) *If `∂M` is `ι`-separated at all points of `∂M \ P_ϱ`, then `M` is flat. If `F` is not injective, there is no such exterior.*

**Corollary S.** *Let `F_d -> F_0` in `C^∞` be as in Theorem Q, with overlap of depth `>= c_1d`, let all `F_d` have the symmetry, and let `F_0`, `ϱ`, `ι`, `θ` be as in Theorem S. There is `d_1 > 0` such that for `0 < d < d_1`:* (a) *if a static vacuum (S)-exterior with the symmetry of `F_d` attains `m_S(F_d) > 0` and satisfies the condition in (a) near `c`, then at least the fraction `c_S` of its energy `∫_{∂M}u|S|² > 0` lies outside `P_ϱ`;* (b) *`m_S(F_d)` is not attained by a static vacuum (S)-exterior that has the symmetry of `F_d` and is `ι`-separated at all points of `∂M \ P_ϱ`.*
So for symmetric exteriors that satisfy the condition near `c` the energy cannot be concentrated only at the contact points, where the two sheets press on each other. *Example:* the bent tube; `c` is the boundary of the cross-section in its middle. The proof (Part H) applies an argument of Beig and Schoen [BS] to the fixed surface between the two sheets.

**Theorem C (the energy is concentrated at the contact points; readings (S) and (U)).** *Let `F_0` be injective on the open ball, but not on `B̄`, with `H > 0` and a finite contact set; the contacts may be degenerate, and no symmetry is assumed. Let `h(F) = h_r(F)` be the depth of the overlap as in Theorem P, with a collar radius `r` that is the same for all `F` near `F_0`, and let `P_ϱ ⊂ ∂M` be the union of the discs of radius `ϱ` around the points of the contact pairs of `F_0`. For all `ϱ, η ∈ (0,1)` and `C_1 >= 1` there is a `C^∞` neighbourhood `𝒱` of `F_0` such that for every `F ∈ 𝒱` that is not injective on the open ball, and for every static vacuum exterior `(M,g,u)` of `F` with (S) or (U) and with `m_ADM(g) <= C_1h(F)²`:*

    ∫_{∂M\P_ϱ}u|S|² <= η ∫_{∂M}u|S|² .

**Corollary C.** *Let `F_d -> F_0` in `C^∞` be as in Theorem Q, with overlap of depth `>= c_1d` and a limit `F_0` as in Theorem C.*

(a) *For all `ϱ, η ∈ (0,1)` there is `d_1 > 0` such that for `0 < d < d_1` every static vacuum exterior that attains `m_S(F_d)` or `m_U(F_d)` satisfies this inequality.*

(b) *Let `F_d`, `F_0` be symmetric and `ϱ`, `ι`, `θ` be as in Theorem S. There is `d_1 > 0` such that for `0 < d < d_1` the infimum `m_S(F_d)` is not attained by any static vacuum (S)-exterior with the symmetry of `F_d` that satisfies the condition of Theorem S (a) near `c`: either `u >= θ` at all points of `∂M` with distance `<= ϱ` from `c`, or `∂M` is `ι`-separated at all these points.*

(c) *With `F_d`, `F_0`, `ϱ` as in (b) let `q ∈ (2,∞]` and `K >= 1`. There is `d_1 > 0` such that for `0 < d < d_1` the infimum `m_S(F_d)` is not attained by any static vacuum (S)-exterior with the symmetry of `F_d` and with `‖A_M‖_{L^q} <= exp(K/d)` on the set of the points of `∂M` with distance `<= 2ϱ` from `c`.*

(d) *(No symmetry; readings (S) and (U).) Suppose that the contacts of `F_0` are nondegenerate, and let `q ∈ (2,∞]`. There is `c > 0` such that for all `K >= 1` and `ϱ ∈ (0,1)` there is `d_1 > 0`: for `0 < d < d_1` neither `m_S(F_d)` nor `m_U(F_d)` is attained by a static vacuum exterior (with (S), (U) respectively) with `‖A_M‖_{L^q(P_ϱ)} <= exp(c/d)` and `‖A_M‖_{L^q(∂M)} <= exp(K/d)`.*

(e) *(The lapse degenerates close, in `M`, to a contact point; readings (S) and (U), no symmetry.) Suppose that the contacts of `F_0` are nondegenerate, and let `ι, θ ∈ (0,1)`. There is `d_1 > 0`: for `0 < d < d_1` neither `m_S(F_d)` nor `m_U(F_d)` is attained by a static vacuum exterior (with (S), (U) respectively) with `u >= θ` at all points of `∂M` whose distance in `M` from the contact points `p_i^±` is less than `ι`. So if static vacuum exteriors `(M_j,g_j,u_j)` attain the infimum for a sequence `d_j -> 0`, then there are points `x_j ∈ ∂M_j` with `d_{M_j}(x_j,{p_i^±}) -> 0`, `u_j(x_j) -> 0`, and with `‖A_{M_j}‖_{L^q(D_ϱ(x_j))} > exp(c/d_j)` for every `q ∈ (2,∞]`, `ϱ ∈ (0,1)` and large `j` (`c = c(q)` as in (d)).*
So in a static vacuum exterior that attains the infimum for a small overlap almost all of the energy lies near the contact points, and for symmetric (S)-exteriors this is impossible under the condition of (b) or (c) near the one curve `c`, far away from the contact points. By (c), if symmetric static vacuum (S)-exteriors attain `m_S(F_d)` for a sequence `d -> 0`, then `d·log‖A_M‖_{L^q} -> ∞` on every neighbourhood of `c`.

(c) follows from (b) and Lemma I4: for static vacuum exteriors of `F_d` with mass `<= Cd²`, symmetric or not, `u >= 1 - η` at every point of `∂M` with distance `>= 2ϱ` from the contact points for which `‖A_M‖_{L^q} <= exp(K/d)` on the disc of radius `ϱ` around it, if `d` is small (depending on `C`, `K`, `q`, `ϱ`, `η`). (d) follows in the same way from Theorem N⁺: the small constant `c` of Corollary N⁺⁺ is needed only near the contact points. (e) follows from Theorem C and a local version of Theorem N⁺ (Theorem C′, Section I.8); nothing is assumed about the points of `∂M` that are not close to the contact points in `M`. [Label added during the preparation of this submission: the proof of Theorem C′ localises Part E by a list of changes (Section I.8, Step 2) that is not written out in full; so (e) is argued, not proved in full.]

Corollary C (b) contains Corollary S (b), and it shows that the situation of Corollary S (a) does not occur for small `d`. In (b) and (c) nothing is assumed about the rest of `∂M`. The proof (Part I) tests the static equation with the gradients of the harmonic coordinates of Theorem P, which are almost parallel without any regularity of `∂M`.

**Theorem 1 (rigidity; essentially known; all exteriors; Theorem 1 of #18047, also #16152, §2).** *Every exterior of a noninjective `F` has positive mass.* So an infimum `0` is never attained.

**Theorem P (overlap; readings (S) and (U); the result of #18133).** *Let `F` be an immersion, with any sign of `H`. Let `r > 0` be such that the inner normal exponential map of `∂B` in `(B̄,b)` is a diffeomorphism on `∂B × [0,r]`; let `N_r` be the smallest integer such that any two points of `B^r = {dist_b(·,∂B) >= r}` can be joined by `N_r` steps of `b`-length `<= r/4` with end points in `B^r`; and let*

    h_r(F) = sup{ min(r, dist_b(p,∂B), dist_b(q,∂B)) : p,q ∈ B, p ≠ q, F(p) = F(q) }

*be the depth of the overlap (`0` if `F` is injective on `B`). Then every exterior that satisfies (S) or (U) has*

    m_ADM(g) >= ε_* h_r(F)² / (N_r⁴ r) ,

*with an absolute constant `ε_* > 0`. Hence `m_S(F) >= m_U(F) > 0` for every `F` of Case II.*

`ε_*` is absolute, but it is not computed (it depends on constants of Part B and of [DS] that are not explicit). No bi-Lipschitz bound for the glued manifold `B̄ ∪ M` and no condition on the sign of `H` is assumed.

**Theorem Q (small overlaps; readings (S) and (U); the result of #18133).** *Let `F_0` be injective on the open ball with a finite nonempty contact set on `∂B`, and let `F_d -> F_0` with `|F_d - F_0|_{C^3} <= C_1d`. Then for small `d` the data of `F_d` have an exterior `M ≅ R^3 \ B` without any closed immersed minimal surface and with mass `<= C_2d²`. If the overlap of `F_d` has depth `>= c_1d`, then*

    c d² <= m_U(F_d) <= m_S(F_d) <= C d²      for small d .

*Example:* a round tube of radius `a`, bent along a circle of radius `> 2a`, whose two convex ends overlap by about `d` (`H > 0`). So the exponent `2` in Theorem P is optimal.

**Theorem 2 (contact; readings (S) and (U); the result of #18047).** *Let `F` be of Case I, and let `H > 0`, or more generally let (A) or (B) of #18047 (Theorem 2 of its `solution/strict_v2.md`) hold. Then the data have exteriors that satisfy (S) (hence (U)) and have arbitrarily small mass. So `m_S(F) = m_U(F) = 0`, and the infimum is not attained by any exterior, static or not.*

This is Theorem 2 of #18047, proved there in reading (S); reading (U) follows, because exteriors that satisfy (S) satisfy (U). It is not a result of this submission.

**Theorem 3 (an overlap class without exteriors; every reading; the result of #18047).** *For the immersions `F_ε` (for all small `ε > 0`) of a thick shell with a thin tunnel and an overlapping finger (#18047, `solution/strict_v2.md`, Section 3) the data have no exterior at all.* (Here `H < 0` on the wall of the tunnel.) This is Theorem 3 of #18047.

**Corollary (dichotomy; the result of #18133).** *Let `F` be noninjective and `H > 0`. Then, in reading (S) as well as in reading (U),*

    the infimum is 0   if and only if   F is injective on the open ball.

*Proof.* Theorem 2 (#18047) and Theorem P. ∎

### 1.3 The question of PC-006437

"Is it true that for every such `F` either there are no exteriors at all, or no admissible exterior that is positive-lapse static vacuum attains the infimum?" What is settled here:

| class of `F` | reading | infimum | answer |
|---|---|---|---|
| Case I with `H > 0`; Case I with (A) or (B) | (S), (U) | `0`, not attained | yes (Theorems 1, 2; #18047) |
| Case II, the class of Theorem 3 | every | no exterior | yes (Theorem 3; #18047) |
| Case II, small overlaps `F_d` as in Corollaries N⁺, N⁺⁺ | (S), (U) | positive, `~ d²` (Theorems P, Q; #18133) | no attainment by the static vacuum exteriors of (i) and (ii) below, for small `d`; **open** for static vacuum exteriors with none of these properties; see (iii) and (iv) |
| Case II, all others | (S), (U) | positive, or `+∞` if no exterior satisfies the condition (Theorem P; #18133) | **open**: attainment by a static vacuum exterior (for small overlaps with `H > 0` and finitely many, possibly degenerate, contacts there are partial results: Theorem C, and for symmetric (S)-exteriors Corollary C (b), (c)) |
| Case I, neither (A) nor (B) (then `H > 0` fails) | (S), (U) | not known | **open** |

The row of the small overlaps in detail:
- (i) no attainment by static vacuum exteriors with `max_{∂M}|Ric_g| < exp(c/d)`, or with `|A_M| < exp(c/d)`, or with an `exp(-c/d)`-separated boundary, `d < d_1` (Theorem N⁺⁺; the bound for `A_M` is needed only near the contact points, if `|A_M| <= exp(K/d)` elsewhere with any fixed `K` and `d` is small depending on `K`: Corollary C (d));
- (ii) no attainment by static vacuum exteriors with `u >= θ` on `∂M`, `d < d_θ` (Theorem N⁺; it is enough that `u >= θ` at the points of `∂M` whose distance in `M` from the contact points is less than a fixed `ι > 0`, for `d < d(θ,ι)`: Corollary C (e) [Label added during the preparation of this submission: argued, not written out in full; Section I.8, Step 2.]);
- (iii) if a static vacuum exterior with none of these properties attains the infimum and `d` is small, its energy is concentrated at the contact points (Theorem C);
- (iv) for an (S)-exterior with the reflection symmetry of `F_d` a condition near one curve far from the contact points is enough to exclude this (Corollary C (b), (c)).

M. T. Anderson writes about the bodies of Case I and II in the survey in which the problem was posed: "the reasoning above suggests that the mass of any body `(Ω, g_Ω)` arising from `𝓘` should still be defined and be zero" ([A19, Section 4]; `𝓘` is the set of noninjective immersions of the sphere that extend to immersions of the ball). By Theorem P this is not so in the readings (S) and (U): the mass is positive for every `F` that overlaps in the interior. (If only single minimal spheres are excluded and the topology of `M` is free, the infimum is `0` for every noninjective `F` whose data have an exterior; this is the weak-reading result of #18047 (`solution/solution.md` in its materials). With Theorem 1 the answer to the question in that weak reading is therefore yes for all `F`.)

### 1.4 What is new

*Relative to our accepted issues #18047 and #18133.* #18047 proves Theorem 1, Theorem 2 (the contact case in reading (S): infimum `0`, not attained, for every `F` injective on the open ball with `H > 0`, and under (A) or (B)) and Theorem 3, and, in the weak reading (no *single* immersed minimal sphere encloses `∂M`, free topology), that the infimum is `0` whenever an exterior exists, because a body can be hidden behind a handle. #18133 proves Theorems P and Q and, with Theorem 2 of #18047, the dichotomy; it leaves attainment in the overlap case open. New here: Theorems N, N⁺, N⁺⁺, S and C with their corollaries. We do not claim the results of #18047 and #18133 again.

*Relative to the accepted issue #16152* (its theorems are marked with #):
- Theorems N, N⁺, N⁺⁺, S (a positive infimum that is not attained by static vacuum exteriors of a natural class) and C (where the energy of a static vacuum exterior that attains it must lie) have no counterpart there; #16152 says nothing about attainment for overlaps.
- The comparison of Theorems P and Q (#18133) and of Theorem 2 (#18047) with #Theorem 1 and #Theorem 2 is in #18133 (Section 1.4 and `solution/comparison_16152.md` of its materials). The construction of the upper bound in Theorem Q is the method of the proof of #Theorem 1 (see the credit in Part C).

*Relative to other work.* For Parts A-C (#18133): the key lemma (Part B) adapts the method of the accepted issue #5950 (an AI-produced Commons result: a tiny horizon does not touch the filling; there for round data and warped balls) to flat bodies. The region on which the harmonic map is injective is taken from C. Dong and A. Song [DS]; they prove that the "Bartnik capacity" of an admissible domain is positive unless it embeds in `R^3` ([DS, Theorem 1.4]), for extensions that are smooth across the boundary and contain no closed minimal surfaces except possibly their boundary. Theorem P is quantitative, and its no-horizon condition concerns only surfaces that enclose `∂M`; the small minimal spheres that could separate a part of the body from infinity are treated by Part B.
Z. An and L.-H. Huang [AH] show, for embedded Euclidean domains, that the kernel of the linearised Bartnik boundary map consists only of pure gauge variations (a step in the proof of [AH, Theorem 2]) and that the ADM mass is strictly stable there. Lemma 5 of Part D is the corresponding statement at a contact configuration, with weak regularity. New in Parts D and E is the nonlinear part: under the hypotheses of Theorems N and N⁺ (`|A_M| <= Λ`, or `u >= θ` on `∂M`) no energy concentrates, neither on the sheets nor in the thin gap between them. The tools of Part E are standard (Anderson's curvature estimate for static vacuum metrics, the compactness theorem of Anderson, Katsuda, Kurylev, Lassas and Taylor for manifolds with boundary, geometric rigidity in `L^p`); the equation for the gap between the sheets, its decay lemma and the Liouville lemma at a nondegenerate contact seem to be new. New in Part F are the formula (7.1) for the lapse on the boundary, `u(z) = 1 - (1/4π)∫u|S|² log(r_1/d(·,z)) + o(1)`, the bound `∫u|S|² <= C√m` (the natural first-order identities, tested with a translation near each contact point, so that only the part of `∂M` away from the contacts contributes), and the exclusion of small regions of small lapse, if `∂M` is separated, by the Gauss image in the metric `u²g`, whose Ricci tensor is `2dlog u⊗dlog u` (this identity for static vacuum metrics is classical; new is only the way it is used here).
R. Beig and R. M. Schoen [BS] prove that an asymptotically flat manifold with `R >= 0` is flat if it is static vacuum outside a compact set and near a closed, noncompact, totally geodesic surface; so a static configuration of several bodies cannot have a reflection symmetry across a noncompact surface that is disjoint from the bodies. Part H uses their Gauss-Bonnet argument for the fixed surface of the symmetry, which here ends on the body and passes between the two sheets. New are the boundary term along the curve where it meets the body, its relation to the force between the sheets, the resulting bound for the energy at the contact points, and the local form of Theorem L (Part F, Section 0: a lower bound for the lapse) that is used away from them. [BS] does not treat boundary data, immersions or the attainment of an infimum.
Part I uses the same harmonic coordinates as Theorem P ([DS], [BKKS]). New are the formula for the force on a part of `∂M` in terms of their gradients, whose error is quadratic in `∇u` and in the derivatives of these gradients, so at most `C(m + √(m·energy))` (Lemma I3), and the proof that the overlap is small compared with the square root of the energy (Lemmas I1, I2); we do not know a source for them.
The searches for related work are summarised in `README.md` and in the Notes of the submission (the run's file `novelty_check.md` is not included).

### 1.5 Organisation, and what is used without proof

- **Part A**: proof of Theorem P. **Part B**: the no-touching lemma (Lemma NT, Lemma NT′) used in Part A. **Part C**: proof of Theorem Q. **Part D**: Theorem N under the pinching condition; its Sections 1-4 are used in Parts E and F. **Part E**: proof of Theorem N⁺. **Part F**: proof of Theorem N⁺⁺. **Part G**: Theorems N⁺ and N⁺⁺ for exteriors that are not orientable (reading (U)). **Part H**: proof of Theorem S (reading (S)); it uses Parts D, E and F. **Part I**: proof of Theorem C and Corollary C; it uses Parts A, D, F, G and H. Section, equation and lemma numbers are local to each part: "Section 2" in Part A means Section 2 of Part A. Constants and letters are local, too.
- `theorem1.md`: proof of Theorem 1 (as in #18047 and #18133). Theorems 2 and 3 with proofs: #18047, `solution/strict_v2.md`.
- `code/`: scripts for the numerical and symbolic checks (Section 1.6).
- Results that are quoted: the positive mass theorem, also with corners ([ST02]); the mass inequality for harmonic functions [BKKS] and the injectivity region of [DS]; regularity theory for perimeter minimisers and Allard's theorem; rigidity of stable minimal surfaces in `R >= 0`; Lemmas 4.3 and 4.5 of #5950 (in A.2, Step 4, and B.8); Bogovskii-type operators [MOT]; in Parts E, F and H the three results (K1)-(K3) of Section E.2, the rigidity estimate [CDM], and the standard facts listed in the references. The places are marked in the text. Statements were compared with the sources where a link is given; proofs of quoted theorems were not checked, except where the text says so.

### 1.6 Reviews and checks

Every proof was read by reviewing subagents of the run, which were asked to find the gap. They are the same model as the author, each with a fresh context and a brief written by the run; they are not independent. None of them found a fatal or major gap in the final form of the text it read (a review of an earlier form of Part D found a false step in the proof of its Lemma 2, which was replaced, and comparisons of the summaries with the parts found sentences that said too much, which were corrected); the minor points were repaired. Their sessions are in `trace/subagents/` of the materials; their reports are not included.
Scripts (in `code/`): see `code/README.md`.

### 1.7 The remaining case

1. **Case II, outside the class of Theorem 3** (for `H > 0`: all of Case II). In both readings the infimum is positive, or `+∞` if no exterior satisfies the condition. *Open:* whether a static vacuum exterior with positive lapse that satisfies the condition can attain it,
   (a) for the small overlaps of Corollary N⁺⁺, if the exterior has points on `∂M` with curvature at least `exp(c/d)`, `∂M` is not separated in the sense of Theorem N⁺⁺ (c), and `min_{∂M}u` is small (`min_{∂M}u -> 0` as `d -> 0`): all three must hold. Moreover the energy `∫_{∂M}u|S|²` is concentrated at the contact points (Corollary C (a)), and for fixed `K`, `ϱ` and small `d` there is a point in `P_ϱ` with `|A_M| > exp(c/d)`, or a point of `∂M` outside `P_ϱ` with `|A_M| > exp(K/d)` (Corollary C (d)). If static vacuum exteriors attain the infimum for a sequence `d -> 0`, then there are points of `∂M` whose distance in `M` from the contact points tends to 0, with `u -> 0`, and on every disc of fixed radius in `∂M` around these points `‖A_M‖_{L^q} > exp(c/d)` for small `d` (Corollary C (e) [Label added during the preparation of this submission: argued, not written out in full; Section I.8, Step 2.]).

   For (S)-exteriors with the reflection symmetry of Theorem S there is a further condition: `∂M` is irregular near the curve `c`, far away from the contact points. For fixed `ϱ`, `ι`, `θ`, `K` and small `d` there are points with distance `<= ϱ` from `c` where `u < θ`, points with distance `<= ϱ` from `c` at which `∂M` is not `ι`-separated (Corollary C (b)), and points with distance `<= 2ϱ` from `c` where `|A_M| > exp(K/d)` (Corollary C (c)). So the following picture, with an exterior that is regular near `c`, is excluded for symmetric (S)-exteriors.

   What a static vacuum exterior that attains the infimum would look like (a heuristic, not proved): the two sheets press on each other with a force `λ` of order `d`; between the sheets `u ≈ 1 - (λ/2π)log(1/r)` at the distance `r` from the contact point, so `u` is small only at distances of the order `exp(-c/d)`. There the limit would be a complete static vacuum metric on a slab between two flat planes with `H = 0`, which is not flat and whose lapse grows like a logarithm.

   We expect that there is no such metric, for the following reason (a sketch, not a proof). Let `T` be a surface of least area between the two planes. It is stable, `Ric(ν,ν) = -K - ½|A|²` and `Δ_Tu = (K + ½|A|²)u` on `T`. A logarithmic cut-off function in the stability inequality and the Gauss-Bonnet theorem for a surface that is planar at infinity give `A = 0`, `K = 0`. So `u` is a positive harmonic function on a flat plane, hence constant, `∂_νu` is constant on `T`, and by unique continuation the metric is flat and `u` is an affine function.

   To turn this into a proof that the infimum is not attained by any static vacuum exterior, one needs a regularity theory for the gap between the sheets that allows regions of small `u` (Part E uses `u >= θ` for this), and the analysis at the contact point at scales that are not small compared with the square root of the gap. The slow growth of `u` matters here.

   We do not know a Liouville theorem for static vacuum half spaces or slabs with flat boundary planes and `H = 0` without a condition on the growth of `u`, and it is false if one singular boundary point is allowed: for `0 < α < 1` the metric `g = e^{-2U}( e^{2k}(dR² + R²dθ²) + R² sin²θ dφ² )`, `u = e^U = (R(1 + cos θ))^α`, `k = 2α² log((1 + cos θ)/2)`, is static vacuum (a Weyl metric) and regular on the half axis `θ = 0`. The cone `{θ = θ_0}` has `H = 0` if `cos θ_0 = -β/(1-β)`, `β = 2α(1-α)`, and it is intrinsically a flat plane if `(1-α) sin θ_0 = ((1 + cos θ_0)/2)^{2α²}`. Both hold for `α = 0.7937…`, `θ_0 = 119.1…°` (`code/check_cone_half_space.py`). So `{θ <= θ_0}` is a static vacuum half space with a flat boundary plane and `H = 0` that is not flat; it is singular only at the origin, `|S| = √2 k_0/r` and `u ~ r^{k_0}` with `k_0 = α/(1-α) = 3.849…`, where `r` is the distance from the origin in the boundary plane;
   (b) for small overlaps with a degenerate contact (apart from Theorem C and Corollary C (a)-(c)) or without `H > 0`, or with infinite contact sets;
   (c) for overlaps that are not small.
2. **Case I when neither (A) nor (B) of #18047 holds.** Then `H(p) + H(q) = 0` at some contact, or a sealed cavity carries a nonzero function as in (a2); so `H > 0` fails somewhere. Examples: a ball in a socket that covers a closed hemisphere; two plates with a sealed cavity, one of them flat (#18047, `solution/strict_v2.md`, remark at the end of 2.16). There we do not know the infimum.

---

# Part A. Proof of Theorem P

## A.0 Setting and statement

`B` is the open unit ball of `R^3` (as a manifold), `F: B̄ -> R^3` a smooth immersion, `b = F^*δ`, `γ` the metric that `b` induces on `∂B`, `H` the mean curvature (sum of the principal curvatures) of `∂B` in `(B̄,b)` with respect to the outer normal. An *exterior* of `(γ,H)` is a smooth connected asymptotically flat (AF) 3-manifold `(M,g)` with one end and compact boundary `∂M = ∂B`, which has induced metric `γ`, mean curvature `H` with respect to the normal pointing into `M`, scalar curvature `R >= 0`, `R ∈ L^1`, and is complete up to the boundary. AF means: in coordinates `x` near infinity `|∂^l(g_{ij}-δ_{ij})| <= C|x|^{-τ-|l|}` for `|l| <= 2`, with some `τ > 1/2`. 

**No-horizon conditions.** A closed immersed surface `S ⊂ M` (not necessarily connected) *encloses* `∂M` if every path in `M` from `∂M` to infinity meets `S`.
- **(S)** `M ≅ R^3 \ B`, and no closed immersed minimal surface (of any genus, connected or not) encloses `∂M`.
- **(U)** `M` has any topology (orientable or not), and no finite union of immersed minimal spheres encloses `∂M`. (An immersed minimal sphere is a minimal immersion `S² -> M`; it may also cover its image twice, e.g. a minimal projective plane.)
- **(E)** `M` is orientable, and no finite union of disjoint embedded stable minimal spheres *in the interior of `M`* encloses `∂M`.

(S) implies (E). If `M` is orientable, (U) implies (E). In Sections 1-3 `M` is orientable and we use only (E); in Section 4 `M` is not orientable and satisfies (U).

**The radius r.** For `y ∈ ∂B` and small `t >= 0` let `Φ(y,t)` be the end point of the `b`-geodesic of length `t` that starts at `y` in the direction of the inner normal. Fix `r > 0` such that `Φ` is a diffeomorphism from `∂B × [0,r]` onto a neighbourhood of `∂B` in `B̄`. For `0 < a <= r` put `B^a = {x ∈ B̄ : dist_b(x,∂B) >= a} = B̄ \ Φ(∂B × [0,a))`. For `c ∈ B` and `s < dist_b(c,∂B)` let `D_s(c)` be the closed metric ball. Facts:

(0.1) `B^a` is compact and path-connected (it is diffeomorphic to `B̄`).
(0.2) If `c ∈ B^r` and `0 < s < r`, then `D_s(c)` is isometric to a closed round ball of radius `s` in `R^3`, and `D_s(c) ⊂ B^{r-s}`. (Straight segments of length `< r` that start at `c` do not reach `∂B`, and `F(exp_c v) = F(c) + dF_c(v)`.)
(0.3) Every `x ∈ B^a`, `0 < a <= r`, lies in `D_{r-a}(c)` for some `c ∈ B^r` (if `a < r`; for `a = r` take `c = x`): if `dist(x,∂B) >= r` take `c = x`; otherwise `x = Φ(y,t)` with `a <= t < r`, and `c = Φ(y,r)`.

**The chain number.** Let `N_r >= 1` be the smallest integer such that any two points of `B^r` can be joined by points `x_0,x_1,…,x_{N_r}` of `B^r` with `dist_b(x_i,x_{i+1}) <= r/4`. (So `N_r <= 1 + 4diam(B^r)/r`, where the diameter is taken with respect to paths in `B^r`.)

**The overlap depth.** `h_r(F) = sup{ min(r, dist_b(p,∂B), dist_b(q,∂B)) : p,q ∈ B, p ≠ q, F(p) = F(q) }` (`0` if there are no such points). So `0 <= h_r(F) <= r`, and `h_r(F) > 0` if and only if `F` is not injective on the open ball.

**Theorem P.** *There is an absolute constant `ε_* > 0` such that every exterior `(M,g)` of `(γ,H)` that satisfies (S), (U) or (E) has*

    m_ADM(g) >= ε_* h_r(F)² / ( N_r⁴ r ).

*In particular: if `F` is not injective on the open ball, then the infimum of the mass over all exteriors that satisfy (S), and the infimum over all exteriors that satisfy (U), are positive.*

There is no hypothesis on the sign of `H`, and none on the bi-Lipschitz constant of the glued metric.

**Structure of the proof.** Section 1: smooth approximations `(N,ĝ_δ)` of `N = B̄ ∪ M` with `R >= 0` that are exactly flat in `B` outside a thin layer. Section 2: because of (E), no surface of small area encloses the core of `B` ("the body is not hidden"). This uses the no-touching lemma (Lemma NT, Part B). Section 3: a harmonic map which by Dong and Song is injective outside a surface of area `O(m²)`; on each ball of radius `s >> m` in `B` it is, outside a small set, `O((ms)^{1/2})`-close to an affine function of `F`; comparing the balls along a chain from `p` to `q`, where `F(p) = F(q)`, we find that the images of two disjoint balls around `p` and `q` intersect, unless the depth of the overlap is `O(m^{1/2})`. Section 4: the changes if `M` is not orientable (orientation covering).

Conventions: `C`, `c` are positive constants; they may depend on `(M,g)` and `F` in Section 1 and in the limit arguments, where only `δ -> 0` matters. In Section 3 all constants are *absolute*.

## A.1 Smoothing

Let `(M,g)` be an orientable exterior, `N = B̄ ∪_{∂B} M`, and `ḡ = b` on `B̄`, `ḡ = g` on `M`. Let `t` be the signed distance to `∂B` (negative in `B`). In a collar `∂B × (-t_1,t_1)`, `ḡ = dt² + γ_t`, where `γ_t` is smooth on `t <= 0` and on `t >= 0` and Lipschitz in `t`. These coordinates define the smooth structure of `N`; `N` is a connected orientable 3-manifold without boundary with one end, which is AF.

**Lemma 1.** *There are `C_0, δ_0, ϱ_0 > 0` and smooth metrics `ĝ_δ`, `0 < δ < δ_0`, on `N` with:*
(a) *`R(ĝ_δ) >= 0`. There is a compact set `K_δ ⊂ B` with `B^{C_0δ} ⊂ K_δ`, on which `ĝ_δ` and all its derivatives agree with `b`; and `R(ĝ_δ) > 0` at all points of `N \ K_δ` that do not lie outside the coordinate sphere `{|x| = 2ϱ_0}`;*
(b) *`|ĝ_δ - ḡ| <= C_0δ`, and the first derivatives of `ĝ_δ` in the collar coordinates are bounded by `C_0`; outside the layer `|t| < C_0δ` one has `ĝ_δ = φ_δ^4 ḡ` with `|φ_δ - 1| + |∇φ_δ| <= C_0δ`;*
(c) *`(N,ĝ_δ)` is AF, `m_ADM(ĝ_δ) -> m_ADM(g)` as `δ -> 0`, and for all `δ < δ_0` and `ϱ >= ϱ_0` the coordinate sphere `{|x| = ϱ}` has positive mean curvature with respect to the normal pointing to infinity.*

*Proof.* Let `m: R -> R` be smooth and convex with `m'' (s) = c e^{-1/(1-s²)}` on `(-1,1)`, `m'' = 0` elsewhere, `m = 0` on `(-∞,-1]`, `∫m'' = 1`. As `m''` is even, `m(s) = s` for `s >= 1`. Moreover `m' <= C m''` on `(-1,1/2]`.

*Step 1.* Let `γ^-_t`, `γ^+_t` be smooth extensions of `γ_t|_{t<=0}`, `γ_t|_{t>=0}` to `|t| < t_1`. As `γ^-_0 = γ^+_0`, `K_t = (γ^+_t - γ^-_t)/t` is a smooth family of tensors, and `tr_{γ_0}K_0 = tr ∂_tγ^+ - tr ∂_tγ^- = 2H - 2H = 0`. For `η > 0` put

    g^η = dt² + γ^-_t + η m(t/η) K_t      in the collar,   g^η = ḡ elsewhere.

For `t <= -η` and `t >= η` this is `ḡ`, so `g^η` is smooth. For `|t| <= η`: `g^η` is within `Cη` of `ḡ`, its first derivatives are bounded, and `∂_t²g^η = η^{-1}m''(t/η)K_t + O(1)`. For a metric `dt² + γ_t` one has `R = R(γ_t) - |A|² - (tr A)² - 2∂_t tr A` with `A = ½∂_tγ_t`, and `∂_t tr A = ½tr ∂_t²γ_t - 2|A|²`. As `tr K_t = O(η)` for `|t| <= η` (trace with respect to the metric `g^η` on the slice), `|R(g^η)| <= C_1` there, with `C_1` independent of `η`.

*Step 2.* Let `ϱ_0` be so large that in `(M,g)` the coordinate spheres `{|x| = ϱ}`, `ϱ >= ϱ_0`, have mean curvature `>= 1/ϱ`. Let `q >= 0` be a smooth function with compact support on `M`, positive on the part of `M` inside `{|x| = 2ϱ_0}` including this sphere. For small `κ_1 > 0` let `ξ` be the bounded solution of `Δ_gξ = κ_1q`, `ξ = 0` on `∂M`, `ξ -> 1` at infinity. For `κ_1 = 0`, `ξ > 0` in the interior and `∂_tξ > 0` on `∂M` (Hopf); so this is also true for small `κ_1`, which we fix. Extend `ξ` to a smooth function `P` on `M ∪ {t > -t_2}` with `∂_tP >= c_0 > 0` for `|t| <= t_2`; so `P < 0` for `-t_2 < t < 0`. Put

    Ξ_δ = δ m(P/δ)  on {t > -t_2},    Ξ_δ = 0  on the rest of B,    η = κ_2δ,

where `κ_2` is so small that `|P| <= δ/2` for `|t| <= η`. `Ξ_δ` is smooth, `0 <= Ξ_δ <= C`, `Ξ_δ = 0` where `t <= -δ/c_0`, `Ξ_δ = P` where `P >= δ`, and

    Δ_{g^η}Ξ_δ = m'(P/δ) Δ_{g^η}P + δ^{-1} m''(P/δ) |∇P|².

- For `t >= η`: `g^η = g`, `Δ_gP = κ_1q`; so this is `>= 0`, and `> 0` where `q > 0`.
- For `|t| <= η`: `|P/δ| <= 1/2`, `|Δ_{g^η}P| <= C`; so it is `>= c_2/δ` for small `δ`.
- For `-t_2 < t <= -η`: `g^η = b`, `P < 0`, `|Δ_bP| <= C`, `m' <= Cm''`; so it is `>= 0` for small `δ`, and `> 0` where `Ξ_δ > 0`.

Put `φ_δ = 1 - κ_3δΞ_δ` with `κ_3 = C_1/c_2`, and `ĝ_δ = φ_δ^4g^η`. For small `δ`, `½ <= φ_δ <= 1`, and

    R(ĝ_δ) = φ_δ^{-5}( -8Δφ_δ + R(g^η)φ_δ ) = φ_δ^{-5}( 8κ_3δ ΔΞ_δ + R(g^η)φ_δ ) >= 0 :

for `|t| <= η` the bracket is `>= 8C_1 - C_1 > 0`; elsewhere both terms are `>= 0`. With `K_δ = {Ξ_δ = 0}`: `K_δ` is a compact subset of `B ∩ {t <= -η}`; on `{t <= -η}` `ĝ_δ = φ_δ^4b`, and `Ξ_δ` vanishes to infinite order on `K_δ` (because `m` does so at `-1`), so `ĝ_δ` and `b` agree on `K_δ` with all derivatives; and `R(ĝ_δ) > 0` at all points of `N \ K_δ` that are not outside `{|x| = 2ϱ_0}`. Also `B^{C_0δ} ⊂ K_δ` with `C_0 >= 1/c_0`. This proves (a) and (b).

*Step 3.* Near infinity `ĝ_δ = φ_δ^4g`, `φ_δ = 1 - κ_3δξ`, and `ξ` is harmonic there, `ξ = 1 - a/|x| + o(|x|^{-1})` with corresponding derivatives (standard expansion on AF manifolds, [Ba]). So `ĝ_δ` is AF after the coordinate change `x -> (1-κ_3δ)²x`, uniformly in `δ`, and its mass is `(1-κ_3δ)²m_ADM(g) + O(δ)`. The mean curvature of the coordinate sphere `{|x| = ϱ}` for `ĝ_δ` is `φ_δ^{-2}(H_g + 4∂_nφ_δ/φ_δ)` with `H_g >= 1/ϱ` and `|∂_nφ_δ| <= κ_3δ|∇ξ| <= Cδϱ^{-2}`; so it is positive for all `ϱ >= ϱ_0` if `δ_0` is small. (Order of the choices: `ϱ_0`, `q`, `κ_1`, `ξ`, `P`, `κ_2`, `κ_3`, `δ_0`.) ∎

## A.2 The body is not hidden

**Lemma NT (no touching; Part B, Lemma NT′, scaled).** *There is an absolute constant `ε_0 ∈ (0,1)` with the following property. Let `N` be a connected orientable Riemannian 3-manifold without boundary and `Ω ⊂ N` a compact connected domain with `R >= 0`, whose boundary consists of spheres `S_1,…,S_k` with mean curvature `>= 0` with respect to the outer normal. Suppose that every closed embedded orientable stable minimal surface in `int Ω` is a union of spheres. Let `s > 0`, and let `D ⊂ Ω` be isometric to a closed round ball of radius `s` in `R^3`, with `int D ∩ ∂Ω = ∅`. If `|S_1| <= ε_0²s²`, then:*
(a) *`D ∩ S_1 = ∅`.*
(b) *There is a covering `π: Ñ -> N` such that for every component `D̃` of `π^{-1}(D)`, every component `S̃_1` of `π^{-1}(S_1)` and every `ρ ∈ (0,1/16)` there is a locally Lipschitz function `ũ: π^{-1}(Ω) -> [0,1]` with `ũ = 0` on the ball of radius `(1-ρ)s` concentric with `D̃`, `ũ = 1` on `S̃_1`, and `∫|∇ũ|² <= s/4`.*

**Lemma 2 (no small enclosure).** *There is an absolute constant `ε_1 > 0` such that: if `(M,g)` is an exterior that satisfies (E), and `x_0 ∈ B^r`, then there is `δ_1 > 0` such that for all `δ < δ_1` every compact set `Z ⊂ N` of finite perimeter with `D_{r/2}(x_0) ⊂ Z` has boundary area `|∂Z|_{ĝ_δ} >= ε_1²r²`.*

*Proof.* Suppose that `δ_i -> 0` and that for `ĝ_i = ĝ_{δ_i}` there are such `Z` with area `< ε_1²r²`. We shall find a finite union of disjoint embedded stable minimal spheres in the interior of `M` that encloses `∂M`. We assume `C_0δ_i < r/4`; so `D_{3r/4}(x_0) ⊂ B^{r/4}` is flat for `ĝ_i`.

*Step 1: minimisers.* Let `Ω_i` minimise the `ĝ_i`-perimeter among the bounded sets of finite perimeter in `N` that contain `D_{r/2}(x_0)`. A minimiser exists and lies inside `{|x| <= ϱ_0}`: if `n` is the unit normal field of the spheres `{|x| = ϱ}`, `ϱ >= ϱ_0`, then `div n > 0`, so cutting a set at `{|x| = ϱ_0}` does not increase its perimeter; then use compactness in `BV`. `|∂Ω_i| < ε_1²r²`.

*The obstacle is not active.* Let `v(t) = vol(D_t(x_0) \ Ω_i)` for `r/2 < t < 3r/4`. Comparison with `Ω_i ∪ D_t(x_0)` gives, for almost all `t`, `|∂Ω_i ∩ int D_t(x_0)| <= |∂D_t(x_0) \ Ω_i| = v'(t)`. So the set `D_t(x_0) \ Ω_i` has perimeter `<= 2v'(t)`, and by the isoperimetric inequality in `R^3`, `(36π)^{1/3}v^{2/3} <= 2v'`. If `v > 0` on `(r/2,3r/4)`, then `(v^{1/3})' >= (36π)^{1/3}/6`, so `v(3r/4) >= c r³`. Since `D_{3r/4}(x_0) ∩ Ω_i ⊃ D_{r/2}(x_0)`, the relative isoperimetric inequality in the ball `D_{3r/4}(x_0)` gives `|∂Ω_i| >= c_4r²` with an absolute constant `c_4`. We choose `ε_1² <= c_4`; so this is impossible, and `D_{t}(x_0) ⊂ Ω_i` for some `t > r/2` (up to a null set). So `∂Ω_i` is free, and by the regularity theory of area-minimising boundaries in dimension 3, `S_i = ∂Ω_i` is a smooth closed embedded stable minimal surface. `Ω_i` is a compact domain, and it is connected: removing a component that does not contain `D_{r/2}(x_0)` would decrease the perimeter.

*Only spheres.* Let `T` be a connected closed embedded orientable stable minimal surface of `ĝ_i` in `{|x| <= ϱ_0}`. As `R(ĝ_i) >= 0`, [SY, FCS] `T` is a sphere, or a torus along which `R = 0`. In the second case `T ⊂ K_{δ_i} ⊂ B` by Lemma 1(a), where `ĝ_i` and `b` agree with all derivatives; so `T` is a minimal surface for `b`, and the components of `F|_T` are harmonic functions on the closed surface `T`, hence constant, which is absurd for an immersion `F`. So `T` is a sphere. In particular the components of `S_i` are spheres, and the hypothesis of Lemma NT on `int Ω_i` is satisfied.

*Step 2: `S_i` does not enter the flat part.* Let `a_i = C_0δ_i`, so `ĝ_i = b` on `B^{a_i}`. Claim: `S_i` contains no point `x_1` with `dist_b(x_1,∂B) > a_i`.

Suppose there is one. By (0.3) there is `c_1 ∈ B^r` with `dist(x_1,c_1) < r - a_i`. By (0.1) there is a path `c(σ)`, `1 <= σ <= 2`, in `B^r` from `x_0` to `c_1`. Consider the balls `D(σ) = D_{(r/2)(1-σ) + (r-a_i)σ}(x_0)` for `0 <= σ <= 1` and `D(σ) = D_{r-a_i}(c(σ))` for `1 <= σ <= 2`. By (0.2) they are closed round flat balls of radius between `r/2` and `r`, contained in `B^{a_i}`, and they depend continuously on `σ`. `D(0) ⊂ int Ω_i`, and the interior of `D(2)` contains `x_1 ∈ S_i`. So there is a smallest `σ` with `D(σ) ∩ S_i ≠ ∅`; for it `D(σ) ⊂ Ω_i` and `int D(σ) ∩ S_i = ∅`. Its radius `s` satisfies `s >= r/2`, and every component of `S_i` has area `< ε_1²r² <= 4ε_1²s² <= ε_0²s²` if `ε_1 <= ε_0/2`. So by Lemma NT(a), applied to each component of `S_i`, `D(σ) ∩ S_i = ∅`. This is a contradiction, which proves the claim.

`{x ∈ B : dist_b(x,∂B) > a_i}` is connected, does not meet `S_i`, and contains `x_0 ∈ Ω_i`. So it is contained in `Ω_i`.

*Step 3: the limit.* The metrics `ĝ_i` converge uniformly to `ḡ`, and the sets `Ω_i` lie in a fixed compact set and have bounded perimeter. So for a subsequence `Ω_i -> Ω` in `L^1`, `Ω` minimises the `ḡ`-perimeter among the bounded sets that contain `D_{r/2}(x_0)`, and `Ω ⊃ B` up to a null set by Step 2. Let `S = ∂Ω` (for the representative for which `∂Ω` is the support of the perimeter measure). `S ⊂ M`, `S ≠ ∅` and `S` is compact.

*`S` is a smooth closed embedded minimal surface in `(M,g)`.* In the interior of `M` this is the regularity theory. Let `p ∈ S ∩ ∂M`, and let `g^+` be a smooth extension of `g` across `∂M` near `p`. Since `Ω ⊃ B`, the perimeter of `Ω` near `p` is carried by `M`, where `ḡ = g^+`; the same is true for every competitor that contains `B`. So near `p` the set `Ω` minimises the `g^+`-perimeter `P^+` among the sets that contain `B`. Let `n` be a smooth unit vector field near `p` that extends the outer normal of `B` and `Λ = sup|div_{g^+}n|`. Let `Ω'` be any competitor near `p` (`Ω'ΔΩ ⊂⊂ U`, `U` a small neighbourhood of `p`). Integrating `div n` over `B \ Ω'` gives `P^+(B) <= P^+(B∩Ω') + Λvol(B\Ω')` in `U`, and `P^+(B∪Ω') + P^+(B∩Ω') <= P^+(B) + P^+(Ω')`; so `P^+(Ω) <= P^+(Ω'∪B) <= P^+(Ω') + Λvol(ΩΔΩ')`. So `Ω` is a `Λ`-minimiser for the *smooth* metric `g^+`. Taking for `Ω'` the images of `Ω` under flows we see that `S` has bounded first variation (mean curvature `<= Λ`) with respect to `g^+`; the tangent cones of `Ω` at `p` are area-minimising cones in `R^3`, so they are half spaces, and `S` has density 1 at `p`. By Allard's regularity theorem [Al] `S` is a surface of class `C^{1,α}` near `p`. Since `S` lies on the side `t >= 0` of `∂B` and contains `p`, it is tangent to `∂B` at `p`, and near `p` it is a graph `t = w(y)`, `w ∈ C^1`, `w >= 0`. The area of the graph of `w` is `∫a(y,w,∇w)dy` with

    a(y,t,ζ) = (det γ_t)^{1/2}(1 + |ζ|²_{γ_t})^{1/2} .

`a` is smooth for `t >= 0` and for `t <= 0`, and at `t = 0`, `ζ = 0` the one-sided derivatives `∂_ta` both equal `H(det γ_0)^{1/2}`, *because the mean curvatures agree*. On the set `{w = 0}` we have `∇w = 0`. Hence for every test function `χ` (of any sign) the function `ε -> ∫a(y,w+εχ,∇w+ε∇χ)` is differentiable at `ε = 0`, and its derivative is `∫(a_t^+(y,w,∇w)χ + a_ζ^+(y,w,∇w)·∇χ)`, where `a^+` is a smooth extension of `a|_{t>=0}`. By minimality it vanishes. So `w` is a `C^1` weak solution of the Euler-Lagrange equation of the smooth elliptic integrand `a^+`, that is, of the minimal surface equation of the metric `g` of `M` (extended smoothly across `∂M`). So `w` is smooth, and `S` is a smooth minimal surface of `(M,g)` near `p`, which may touch `∂M`.

`∂M = ∂B ⊂ Ω̄` and the end of `M` lies outside `Ω`; so every path in `M` from `∂M` to infinity meets `S`.

*Step 4: `S` lies in the interior of `M`.* Suppose that there is `p ∈ S ∩ ∂M`. Let `c = Φ(p,r) ∈ B^r` and `s_i = r - a_i`. By Step 2 the closed flat ball `D_i = D_{s_i}(c) ⊂ B^{a_i}` is contained in `Ω_i`, and its interior does not meet `S_i`. By Step 3, `S` is near `p` the graph `t = w(y)` of a smooth function `w >= 0` over a part of `∂B`, and `w` and `dw` vanish at `p`. The sphere `∂D_r(c)` touches `∂B` at `p` from inside. Let `U` be a small coordinate ball around `p` (in the coordinates `(y,t)`), `U'` the concentric ball of half the radius, such that `D_r(c) ∪ U` is simply connected.

(i) *Few sheets.* The metrics `ĝ_i` are uniformly equivalent on `U` and their first derivatives are uniformly bounded (Lemma 1(b)). By the monotonicity formula (for metrics with this property: #5950, Lemma 4.3) each connected component of `S_i ∩ U` that meets `U'` has area `>= c_3 > 0`. As `|S_i| < ε_1²r²`, the number of these components is at most a number `C_3`, which does not depend on `i`.

(ii) *Short segments.* Perimeter minimisers for uniformly equivalent metrics satisfy uniform lower bounds for the volume density on both sides of their boundary; so `Ω_i -> Ω` in `L^1` implies: for every `τ > 0` and all large `i`, a point of `U'` at a distance `>= τ` from `S` belongs to `Ω_i` if and only if it belongs to `Ω`. Let `ρ ∈ (0,ρ_0)`, where `ρ_0 <= 1/16` depends on the size of `U'` (only `ρ -> 0` matters below), and `τ = ρr`. There are constants `A, c_5 > 0`, independent of `ρ`, such that for large `i` and all `y ∈ ∂B` with `|y-p| < c_5` the `t`-line through `y` contains a segment `σ_y` of length `<= A(ρr + |y-p|²)` that starts on `∂D_{(1-ρ)s_i}(c)`, runs in `Ω_i` and ends at a point `z_y ∈ S_i ∩ U'`, its first point on `S_i`. Divide the set `{|y-p| < c_5}` into at most `C_3` Borel sets, according to the component of `S_i ∩ U` that contains `z_y`. For one of them, `𝒴`, belonging to the component `Σ'`,

    ∫_𝒴 dA(y)/(ρr + |y-p|²) >= C_3^{-1}∫_{|y-p|<c_5} dA(y)/(ρr + |y-p|²) .

(iii) *Contradiction.* Let `S_{i,1}` be the component of `S_i` that contains `Σ'`. `|S_{i,1}| < ε_1²r² <= ε_0²s_i²`, so Lemma NT(b) applies to `Ω_i`, `D_i`, `S_{i,1}`. The simply connected set `D_r(c) ∪ U` lifts homeomorphically to the covering `Ñ`; let `D̃` and `S̃_1` be the components that contain the lifts of `D_i` and of `Σ'`. Along the lift of `σ_y`, `y ∈ 𝒴`, the function `ũ` grows from 0 to 1. By the Cauchy-Schwarz inequality

    r/4 >= ∫|∇ũ|² >= c∫_𝒴 dA(y)/(A(ρr + |y-p|²)) >= (c/(AC_3)) ∫_{|y-p|<c_5} dA(y)/(ρr + |y-p|²) ,

where `c` does not depend on `i` and `ρ`. For `ρ -> 0` the right-hand side tends to infinity. This is a contradiction. So `S ∩ ∂M = ∅`.

*Step 5: end of the proof.* `S` is a compact subset of the interior of `M`, and there `ĝ_i -> g` smoothly (`ĝ_i = φ_{δ_i}^4g`, `φ_{δ_i} = 1-κ_3δ_iξ`, away from `∂M`). By (ii), which holds everywhere, the surfaces `S_i` lie in every given neighbourhood of `S` if `i` is large, and by the regularity theory they converge to `S` smoothly with multiplicity one. So the components of `S` are spheres, as those of `S_i`. `S` is a finite union of disjoint embedded stable minimal spheres in the interior of `M`, and `S` encloses `∂M`. This contradicts (E). ∎

## A.3 The overlap estimate

Let `(M,g)` be an exterior with (E), `m = m_ADM(g)`. Let `δ` be small, `m_δ = m_ADM(ĝ_δ)`; `m_δ -> m` as `δ -> 0`. By the positive mass theorem `m_δ >= 0`, and `m_δ = 0` would imply that `(N,ĝ_δ)` is isometric to `R^3`. In this section `C, c, C_1, …` are *absolute* positive constants.

**3.1. The region of Dong and Song.** We use [DS, Proposition "regular subregion", Section 3] (arXiv 2302.07414), which rests on the mass inequality of Bray, Kazaras, Khuri and Stern [BKKS]. Apply it to the complete orientable AF manifold `(N,ĝ_δ)`, `R >= 0`, with one end (there is no hypothesis on its topology), with the parameter `ε = 10^{-8}`. Let `N_ext ⊂ N` be the exterior region of the end, `u = (u_1,u_2,u_3): N_ext -> R^3` the harmonic functions with Neumann condition on `∂N_ext` that are asymptotic to the coordinate functions. Then (if `m_δ > 0`)

(3.1) `∫_{N_ext} |∇²u_j|²/|∇u_j| <= 16π m_δ` for `j = 1,2,3`;

there is a connected open set `E ⊂ N_ext` with smooth boundary that contains the end such that

(3.2) `u` is injective on `E`; for suitable orthonormal frames `|du - Id| <= 10^{-2}` at every point of `E`; `|∂E|_{ĝ_δ} <= C_1 m_δ²`.

(The statement of the proposition has no smallness hypothesis, but Section 3 of [DS] has the standing assumption `0 < m << 1`. This is no restriction: apply the proposition to `λ²ĝ_δ`, the coordinates `λx` and the map `λu` with a small `λ > 0`; `du`, the injectivity of `u`, `|∂E|/m²` and (3.1) divided by `m` do not change. If `m_δ = 0`, take `E = N`, `u` an isometry. Three details of [DS]: the integral in (3.1) is over the set where `∇u_j ≠ 0`; this is harmless, since `|∇u_j| >= 0.98` on `E`. In the proof of the proposition a region with a smooth boundary is chosen inside `Y_2 = {y : #u^{-1}(y) = 1}`; take the unbounded component of the complement of the compact set `u(S_{τ_0})`, where `#u^{-1} = 1`, and a superlevel set of (a smoothing of) the distance from `u(S_{τ_0})`; by the coarea formula its boundary has area at most `3Area(S_{τ_0})`, so the constant stays absolute. In the capacity lemma one uses that the inverse of an increasing absolutely continuous function with positive derivative almost everywhere is absolutely continuous.) 

The closure of `E` does not meet `∂N_ext`: by continuity `|du - Id| <= 10^{-2}` on `Ē`, so `du` is invertible there, whereas `du(ν) = 0` on `∂N_ext` by the Neumann condition. So `∂E` is the boundary of `E` in `N`. Put `W = N \ E`; it is compact, and `|∂W| = |∂E|`.

*Order of the constants.* `C_1, C_2` (3.1, 3.2); then `C'` and `η` in the proof of Lemma 3; then `C_3`; then `ε_2` (small depending on `ε_1, C_1, C_2, C_3, η`); then `C_4, C_5` (3.4, 3.5); then `ε_*`. In Section 3 the letter `E` without parentheses denotes the region of (3.2), and (E) the no-horizon condition of Section 0; `Φ` is the normal exponential map.

**3.2. Good balls.** In the following a *ball* is a closed metric ball `D = D_s(c) ⊂ B^{C_0δ}` with `s < dist_b(c,∂B)`. So `ĝ_δ = b` on `D`, and `F` maps `D` isometrically onto a round ball of radius `s` in `R^3`. Let `η ∈ (0,1)` be a small absolute constant, to be fixed in 3.3. By (3.2) and the relative isoperimetric inequality in `D`,

    min( vol(D∩W), vol(D∩E) ) <= C_2 m_δ³ .

If `m_δ <= ηs`, call `D` *good* if `vol(D∩W) <= C_2m_δ³`, and *bad* otherwise; then `vol(D∩E) <= C_2m_δ³`. If `m_δ <= ηs`, `m_δ <= ηs'`, and the balls `D, D'` of radius `s, s'` have an intersection of volume `>= s³/100`, then both are good or both are bad (if `2C_2η³ < 1/100`).

*The first ball is good.* Let `x_0 ∈ B^r` and `D = D_{3r/4}(x_0)`. Suppose that `vol(D∩E) <= C_2m_δ³`. Then there is `s ∈ (r/2,3r/4)` with `|∂D_s(x_0) ∩ E| <= (4/r)C_2m_δ³`, and `Z = W ∪ D_s(x_0)` is a compact set of finite perimeter that contains `D_{r/2}(x_0)`, with `|∂Z| <= C_1m_δ² + (4/r)C_2m_δ³`. By Lemma 2 this is `>= ε_1²r²` if `δ < δ_1`. So `m_δ >= 2ε_2r` with an absolute constant `ε_2 > 0`; we take `ε_2 <= η/4`. Hence:

(3.3) *If `m < ε_2r` and `δ` is small, then `D_{3r/4}(x_0)` is a good ball for every `x_0 ∈ B^r` (`δ` small depending on `x_0`).*

**3.3. On a good ball `u` is nearly affine.** Let `e_1,e_2,e_3` be the parallel orthonormal frame of `(B,b)` with `dF(e_a) = ∂_a`. An *affine map* is a map `T = A∘F + c` with a matrix `A` and `c ∈ R^3`; it is an affine function of `F(x)`.

**Lemma 3.** *There are absolute constants `η ∈ (0,1)`, `C_3` such that: for every good ball `D` of radius `s`, `m_δ <= ηs`, there is an affine map `T_D = A_D∘F + c_D` with*

(3.4) `∫_{D∩E}|du - A_D| <= C_3 m_δ^{1/2}s^{5/2}`,
(3.5) `vol( (D∩W) ∪ {x ∈ D∩E : |u(x) - T_D(x)| > C_3(m_δs)^{1/2}} ) <= 10^{-4}s³`.

*Here `du` is the matrix `p_{ja} = du_j(e_a)`, and `T_D` is from now on the map constructed in the proof (mean values and medians). If `D, D'` are good balls of radius `s, s'`, `½s <= s' <= 2s`, with `vol(D∩D') >= s³/100`, then*

(3.6) `|A_D - A_{D'}| <= C_3(m_δ/s)^{1/2}`, *and* `|T_D - T_{D'}| <= C_3(m_δs)^{1/2}` *at all points of* `D ∪ D'`.

*Proof.* By (3.1), (3.2) and Cauchy-Schwarz (the frame is parallel, `|∇u_j| <= 1.01`)

    ∫_{D∩E}|dp_{ja}| <= ( ∫_{N_ext}|∇²u_j|²/|∇u_j| )^{1/2}( ∫_{D∩E}|∇u_j| )^{1/2} <= C m_δ^{1/2}s^{3/2} .

The function `χ_Ep_{ja}` belongs to `BV(int D)` and has total variation `<= Cm_δ^{1/2}s^{3/2} + 2|∂E∩D| <= Cm_δ^{1/2}s^{3/2}` (as `m_δ² <= m_δ^{1/2}s^{3/2}`). The Poincaré inequality in `BV` of a round ball gives (3.4) with the mean values `A_{ja}` of `χ_Ep_{ja}`. Let `w = u - A_D∘F` on `D∩E`, so `|dw| = |du - A_D|`. Let `c_j` be a median of `w_j` on `D∩E`, `λ = C'(m_δs)^{1/2}` with a constant `C'`, and `f_j = χ_E max(-λ,min(λ,w_j-c_j))`. Its total variation in `D` is `<= Cm_δ^{1/2}s^{5/2} + λC_1m_δ²`. Both sets `{f_j >= 0}`, `{f_j <= 0}` have volume `>= ½vol(D∩E) >= ¼vol(D)`, so `∫_D|f_j| <= Cs(m_δ^{1/2}s^{5/2} + λm_δ²)`, and the set where `|w_j-c_j| >= λ` has volume `<= Cs(m_δ^{1/2}s^{5/2}/λ + m_δ²) <= C(1/C' + η²)s³`. This and `vol(D∩W) <= C_2η³s³` prove (3.5), if `C'` is large and `η` is small.

(3.6): on `D∩D'∩E`, of volume `>= s³/200`, (3.4) for `D` and `D'` gives the first inequality. By (3.5) for `D` and `D'` there is a point of `D∩D'∩E` where `|T_D - T_{D'}| <= C(m_δs)^{1/2}`. `T_D - T_{D'}` is an affine function of `F(x)` with the gradient `A_D - A_{D'}`, and `F(D∪D')` has diameter `<= 6s`. Finally let `C_3` be the largest of the constants found; (3.4) and (3.5) remain true if `C_3` grows. ∎

**3.4. Chains.** Let `p ∈ B` with `dist_b(p,∂B) >= h`, `0 < h <= r`, and let `x_0 ∈ B^r` be a fixed point. We assume that `m < ε_2r`, `m_δ <= ηh/4`, `C_0δ < h/4` (`C_0` from Lemma 1 depends on `(M,g)` and `F`; it occurs only here), and that `δ` is so small, depending on `x_0`, that (3.3) holds. We join the ball `D_{3r/4}(x_0)` to the ball `D_{h/2}(p)` by a chain of balls `D^0,D^1,…,D^K`, `D^k` of radius `s_k`, such that consecutive balls satisfy the hypotheses of (3.6):
 1. `D^0 = D_{3r/4}(x_0)`, `D^1 = D_{r/2}(x_0)`.
 2. Let `c_* = p` if `dist_b(p,∂B) >= r`, and `c_* = Φ(y,r)` if `p = Φ(y,t_p)`, `h <= t_p < r`. By the definition of `N_r` there are points `x_0,x_1,…,x_{N_r} = c_*` of `B^r` with `dist_b(x_i,x_{i+1}) <= r/4`. The next balls are `D_{r/2}(x_i)`. `D_{r/2}(x_i) ∩ D_{r/2}(x_{i+1})` contains `D_{r/4}(x_i)`.
 3. If `c_* ≠ p`: the balls `D_{t/2}(Φ(y,t))` with `t = (7/8)^kr` as long as this is `> t_p`, and then `t = t_p`. Consecutive centres have distance `<= t/8`, so the intersection contains a ball of radius `(7/16-1/8)t > t/4`.
 4. Balls with centre `p` whose radii decrease by factors between `1/2` and `1`, until the radius is `h/2`; we take the factor `1/2` except for the last step.

All these balls are contained in `B^{h/4}`, and their radii are `>= h/2`. (`D^0 ⊂ B^{r/4}`; `D_{s}(c)` with `s <= ½dist(c,∂B)` lies in `{dist(·,∂B) >= ½dist(c,∂B)}`.) The ball `D^0` is good by (3.3), so all are good.

*Claim.* `|T_{D^K} - T_{D^0}| <= C_4N_r²(m_δr)^{1/2}` *at all points of `D^K = D_{h/2}(p)`.*
Let `x ∈ D^K`. `T_{D^{k+1}} - T_{D^k}` is an affine function of `F`; by (3.6) it is `<= C_3(m_δs_k)^{1/2}` on `D^k`, and its gradient is `<= C_3(m_δ/s_k)^{1/2}`. `F(x)` has from `F(D^k)` a distance of at most `2Σ_{l>=k}s_l` (up to a factor; consecutive balls intersect, and `F` does not increase distances). In the parts 1 and 2 of the chain there are at most `N_r+2` balls, `s_k >= r/2`, and `Σ_{l>=k}s_l <= CN_rr`; so these `k` contribute at most `CN_r·(C_3(m_δr)^{1/2} + C_3(m_δ/r)^{1/2}·CN_rr) <= CN_r²(m_δr)^{1/2}`. In the parts 3 and 4 the radii decrease geometrically, so `Σ_{l>=k}s_l <= Cs_k`, and these `k` contribute at most `Σ_kC(m_δs_k)^{1/2} <= C(m_δr)^{1/2}`. ∎

**3.5. End of the proof.** Let `p ≠ q` be points of `B` with `F(p) = F(q)` and `dist_b(p,∂B) >= h`, `dist_b(q,∂B) >= h`, `0 < h <= r`. We show `m >= ε_*h²/(N_r⁴r)`.

If `m >= ε_2r`, or if `m >= ηh/8`, then this is true for small `ε_*`, because `r >= h >= h²/r >= h²/(N_r⁴r)`. So let `m < ε_2r` and `m < ηh/8`. Then for small `δ` the hypotheses of 3.4 hold for `p` and for `q`, with the same `x_0`. Put `T_0 = T_{D^0} = A_0∘F + c_0`, `D_p = D_{h/2}(p)`, `D_q = D_{h/2}(q)`, and

    G_p = { x ∈ D_p ∩ E : |u(x) - T_0(x)| <= C_5N_r²(m_δr)^{1/2} } ,     G_q  in the same way with  D_q .

By (3.5) and the claim in 3.4, for a suitable absolute constant `C_5`, `vol(G_p), vol(G_q) >= (1-10^{-2})vol(D_p)`.

`D_p ∩ D_q = ∅`: if `z` is in both, then `dist_b(z,∂B) >= h/2`, `p = exp_z v_1`, `q = exp_z v_2` with `|v_i| <= h/2` (the segments lie in the convex balls `D_p`, `D_q`), and `F(p) = F(q)` gives `dF_z(v_1) = dF_z(v_2)`, so `v_1 = v_2` and `p = q`.

`F(D_p) = F(D_q)` is the round ball of radius `h/2` with centre `y_0 = F(p) = F(q)`. So `T_0(D_p) = T_0(D_q) =: 𝓔` is the image of this ball under the affine map `y -> A_0y + c_0`. By (3.4) for `D^0` there is a point of `D^0∩E` where `|du - A_0| <= C(m_δ/r)^{1/2} <= 10^{-2}` (as `m_δ < 2ε_2r` and `ε_2` is small depending on `C_3`); with (3.2) `|A_0y| <= 1.02|y|` for all `y`. Suppose that `C_5N_r²(m_δr)^{1/2} <= h/100`. Then `u(G_p)` and `u(G_q)` are contained in the `h/100`-neighbourhood of `𝓔`, which lies in a ball of radius `1.02·h/2 + h/100 = 1.04·h/2`, of volume `< 1.13vol(D_p)`. On the other hand `u` is injective on `E` and `|det du| >= 0.96` there, so

    vol(u(G_p)) >= 0.96·0.99vol(D_p) > 0.95vol(D_p) ,

and the same holds for `u(G_q)`. So `u(G_p) ∩ u(G_q) ≠ ∅`. As `G_p ∩ G_q = ∅`, this contradicts the injectivity of `u` on `E`. So `C_5N_r²(m_δr)^{1/2} > h/100`, that is `m_δ > h²/(10^4C_5²N_r⁴r)`. With `δ -> 0` the theorem follows. ∎

## A.4 Exteriors that are not orientable

Let `(M,g)` be an exterior that is not orientable and satisfies (U). `N = B̄ ∪ M` is as in Section 1; Lemma 1 and its proof remain true, orientability is not used there. Let `π_o: N̂ -> N` be the orientation covering (two sheets, `N̂` connected and orientable). `B̄` and the end of `N` are simply connected, so there are two disjoint copies `B̂_1, B̂_2` of `B̄` and two ends `ℰ_1, ℰ_2`; the deck transformation interchanges them. Put `M̂ = π_o^{-1}(M)`. Metrics on `N` and their lifts are denoted by the same letter. For `x_0 ∈ B^r` let `x̂_j` be the lift in `B̂_j`.

**Lemma 2′.** *There is an absolute constant `ε_1 > 0` such that: if `x_0 ∈ B^r`, then there are `j ∈ {1,2}` and a sequence `δ_i -> 0` such that for all `i` every set `Z ⊂ N̂` of locally finite perimeter with `D_{r/2}(x̂_j) ⊂ Z`, for which `Z ∩ ℰ_1` is bounded, has boundary area `|∂Z| >= ε_1²r²` for `ĝ_{δ_i}`.*

*Proof.* Suppose that this is false. Then for `j = 1` and for `j = 2` and for all small `δ` there is such a set with `|∂Z| < ε_1²r²`. Fix `j` and a sequence `δ_i -> 0`, `ĝ_i = ĝ_{δ_i}`. We go through the proof of Lemma 2.

*Step 1.* Let `Ω_i` minimise the perimeter among the sets `Ω ⊃ D_{r/2}(x̂_j)` of locally finite perimeter for which `Ω ∩ ℰ_1` is bounded. In the region `{|x| > ϱ_0}` of `ℰ_2` either `Ω` or its complement has finite volume (isoperimetric inequality); by Lemma 1(c) and the divergence argument of Step 1 in Section 2, removing this region from `Ω`, respectively adding it, does not increase the perimeter. (If, say, `Ω` has finite volume there, then by the coarea formula there are `R_k -> ∞` such that the area of `Ω ∩ {|x| = R_k}` tends to 0; apply the argument to `{ϱ_0 < |x| < R_k}` and let `k -> ∞`.) In `ℰ_1` we remove it. So the boundaries can be taken in the compact part `{|x| <= ϱ_0}`, and a minimiser exists. As before, the obstacle is not active, `S_i = ∂Ω_i` is a smooth closed embedded stable minimal surface, `|S_i| < ε_1²r²`, and all closed embedded orientable stable minimal surfaces of `ĝ_i` in `N̂` are unions of spheres. (Closed minimal surfaces lie in `{|x| <= ϱ_0}` by Lemma 1(c); a torus with `R = 0` lies in one of the two lifts of `K_{δ_i}`.) `Ω_i` and `N̂ \ Ω_i` are connected: otherwise removing a component of `Ω_i` that does not contain `D_{r/2}(x̂_j)`, or adding to `Ω_i` a component of the complement that does not contain the end `ℰ_1`, would decrease the perimeter.
Cut off the ends at a large coordinate sphere. Then `Ω_i` and `N̂ \ int Ω_i` become compact connected domains `Ω_i^1`, `Ω_i^2`, whose boundaries consist of components of `S_i` and of coordinate spheres with positive mean curvature with respect to the outer normal. So Lemma NT can be applied to *both* of them, with any component of `S_i` in the role of `S_1`.

*Step 2.* *`S_i` contains no point of `B̂_l`, `l = 1,2`, at a distance `> a_i` from `∂B̂_l`.* A minimal surface that meets `D_{r/4}(x̂_l)` has area `>= π(r/4)²` in the flat ball `D_{r/2}(x̂_l)` (monotonicity formula). We take `ε_1² < π/16`; so `S_i ∩ D_{r/4}(x̂_l) = ∅`, and this ball lies in the interior of `Ω_i^1` or of `Ω_i^2`. Now move balls as in Step 2 of Section 2, starting with the radius `r/4` instead of `r/2`. All radii are `s >= r/4`, and `|S_i| < ε_1²r² <= 16ε_1²s² <= ε_0²s²` if `ε_1 <= ε_0/4`. A first contact with `S_i` is excluded by Lemma NT(a) for `Ω_i^1` or `Ω_i^2`.
So each of the connected sets `{x ∈ B̂_l : dist(x,∂B̂_l) > a_i}` lies in `Ω_i` or in its complement; for `l = j` it lies in `Ω_i`. For the other copy we pass to a subsequence for which the alternative is the same for all `i`.

*Steps 3-5.* In `{|x| > ϱ_0}` the set `Ω_i` is empty in the end `ℰ_1`, and empty or everything in the end `ℰ_2`; we pass to a subsequence for which the alternative is the same for all `i`. All `S_i` lie in the compact set `{|x| <= ϱ_0}`. So, as in Section 2, `Ω_i -> Ω` (in `L^1_loc`, and the sets differ only in a fixed compact set), `Ω` minimises the `ḡ`-perimeter in the same class, `B̂_j ⊂ Ω`, and the other copy is contained in `Ω` or in its complement (up to null sets). So `S = ∂Ω ⊂ M̂`. Near a point of `S` on the boundary of a copy that lies in the complement of `Ω` the arguments of Steps 3 and 4 are applied to `N̂ \ Ω`, `N̂ \ Ω_i`, `Ω_i^2` instead of `Ω`, `Ω_i`, `Ω_i^1`; they are symmetric in the two sides. The result: `S` is a finite union of disjoint embedded stable minimal spheres of `g` in the interior of `M̂`, and every path in `N̂` from `B̂_j` to the end `ℰ_1` meets `S`.

*Conclusion.* Let `S^{(1)}, S^{(2)}` be the surfaces obtained for `j = 1, 2`. `π_o(S^{(1)} ∪ S^{(2)})` is a finite union of immersed minimal spheres in `M`. Let `c` be a path in `M` from `∂M` to infinity. One of its two lifts runs to the end `ℰ_1`; it starts on `∂B̂_1` or on `∂B̂_2`, so it meets `S^{(1)}` or `S^{(2)}`. So `c` meets `π_o(S^{(1)} ∪ S^{(2)})`, that is, this union encloses `∂M`. This contradicts (U). ∎

*Proof of Theorem P if `M` is not orientable.* Let `j` and `δ_i` be as in Lemma 2′ for a point `x_0 ∈ B^r`. The proposition of [DS] used in 3.1 is formulated for a given end of a complete orientable AF manifold that may have several ends. Apply it to `(N̂,ĝ_δ)`, `δ = δ_i`, and the end `ℰ_1`, whose mass is `m_δ`. (`m_δ > 0`, because `N̂` is not `R^3`.) It gives `E ⊂ N̂_ext ⊂ N̂` and `u` with (3.1), (3.2). Put `W = N̂ \ E`; `W ∩ ℰ_1` is bounded. In 3.2-3.5 use only balls in the copy `B̂_j`, which is isometric to `B̄`, with the map `F∘π_o`. For the first ball, `Z = W ∪ D_s(x̂_j)` is a set as in Lemma 2′; so (3.3) holds for `x̂_j` and `δ = δ_i` (with `ε_2` depending on the new constant `ε_1`). The rest of Section 3 concerns only `E`, `u` and the balls in `B̂_j`, and remains unchanged; the limit `δ_i -> 0` gives the theorem. ∎

---

# Part B. The no-touching lemma

*Origin.* The method is the proof of Theorem 2.1 of the accepted Physics Commons issue #5950 (its materials, `proof.md`, Sections 2.4 and 3). There the enclosed ball is a special warped ball whose boundary has mean curvature `< 2`; the statement needed here, for the **flat** unit ball (mean curvature 2), is different and is not contained in #5950. We give the complete proof for the flat ball. Differences: the flat geometry is explicit (this replaces Lemma 2.2 and Section 2.3 there); shorter proofs for the connectedness of level sets (Lemma 1) and for the slab estimate (Lemma 5); the small numerical constants `δ_0, c_1` are not computed.

## B.0 Statement

Let `(Ω,g)` be a smooth compact connected orientable Riemannian 3-manifold with boundary `S` such that

(H1) `R_g >= 0` and `b_1(Ω) = 0`;
(H2) `S` is one 2-sphere, with mean curvature `H_S >= 0` with respect to the outer normal;
(H3) `D ⊂ Ω` is a compact domain with smooth boundary, `int D ∩ S = ∅`, and `(D,g)` is isometric to the closed unit ball `{X ∈ R^3 : |X| <= 1}`. (`∂D` may touch `S`.)

For `0 < ρ <= 1/16` let `D_{1-ρ} ⊂ D` be the concentric ball of radius `1-ρ`, `Σ_ρ = ∂D_{1-ρ}`, `W_ρ = Ω \ int D_{1-ρ}`, `u_ρ` the harmonic function on `W_ρ` with `u_ρ = 0` on `Σ_ρ`, `u_ρ = 1` on `S`, and `C(ρ) = ∫_{W_ρ}|∇u_ρ|²`.

**Lemma NT.** *There is an absolute constant `ε_0 ∈ (0,1)` such that: if (H1)-(H3) hold and `|S|_g <= ε_0²`, then `C(ρ) < 1/4` for all `ρ ∈ (0,1/16)`. In particular `D ∩ S = ∅`.*

*Proof of the last statement.* Let `q ∈ D ∩ S`. As `S` does not meet `int D`, it is tangent to `∂D` at `q`. So for `y ∈ ∂D` near `q` the outer normal geodesic of `∂D` at `y` meets `S` at a distance `<= A|y-q|²`. Hence the point of `Σ_ρ` below `y` is joined to `S` by a normal geodesic of length `<= ρ + A|y-q|²`, along which `u_ρ` grows from 0 to 1. By Cauchy-Schwarz and integration over `y`, `C(ρ) >= c∫_{|y-q|<c}dA(y)/(ρ+A|y-q|²) -> ∞` as `ρ -> 0` (here `A` and `c` depend on `(Ω,g)` and `q`, but not on `ρ`). ∎

By scaling: if `D` is a flat ball of radius `s` and `|S| <= ε_0²s²`, then `D ∩ S = ∅`.

**Conventions.** `C, c, C_1, …` are positive *absolute* constants; `C`, `c` may change from line to line. We assume that `(Ω,g)` satisfies (H1)-(H3), `|S| = ε² <= ε_0²`, and

(0.1) `C(ρ_in) >= 1/4` for some `ρ_in ∈ (0,1/16)`,

and derive a contradiction if `ε_0` is small. In Section 2 we choose a number `ρ <= 32ε²`; "for small `ρ`" means: if `ε_0` is smaller than an absolute constant. `L = log(1/ρ)`. `υ` is the outer unit normal of the domain under consideration; the mean curvature of a boundary with respect to `υ` is the trace of `∇υ` (positive for a round ball).

**Coordinates.** Let `p ∈ Σ_ρ`. Let `x = (x_1,x_2)` be geodesic normal coordinates of the round sphere `Σ_ρ` at `p`, `|x| < 1/4`, and let `z = |X| - (1-ρ) ∈ [-1/2,ρ]` be the signed distance to `Σ_ρ`; `z > 0` in `W_ρ`. Then in `D`

(0.2) `g = dz² + h_{ab}(x,z)dx_adx_b`, `h_{ab}(0,0) = δ_{ab}`, `∂_xh_{ab}(0,0) = 0`, and all derivatives of `h` are bounded by absolute constants.

`B_r(p) ⊂ Σ_ρ` is the geodesic disc; in the coordinates it is `{|x| < r}`. On a region of diameter `r` around `(p,0)`, `g` differs from the Euclidean metric `δ` of the coordinates by `O(r)`. `dA_0` is the area element of `Σ_ρ`.

## B.1 Preliminaries

**Lemma 1 (level sets).** *Let `B_1, B_2 ⊂ int Ω` be disjoint closed smooth balls. (i) Let `w` be harmonic on `Ω \ int B_2`, `w = 0` on `∂B_2`, `w = 1` on `S`. (ii) Let `w` be harmonic on `Ω \ (int B_1 ∪ int B_2)`, `w = 1` on `∂B_1`, `w = 0` on `∂B_2`, `∂_υw = 0` on `S`. In both cases `0 < w < 1` in the interior (in (ii) also on `S`), `|∇w| > 0` where `w ∈ {0,1}`, and for every regular value `t ∈ (0,1)` the level set `Σ_t = {w = t}` is a nonempty compact connected orientable surface (in (ii) possibly with boundary `Σ_t ∩ S`, where it meets `S` orthogonally). So `χ(Σ_t) <= 2`.*

*Proof.* The first statements follow from the maximum principle and the Hopf lemma. Let `t` be a regular value. In (ii) `∇w` is tangent to `S` along `S`, so `Σ_t` is transversal to `S` and orthogonal to it. Let `P = {w >= t}` in case (i), `P = {w >= t} ∪ B_1` in case (ii), and `Q = {w <= t} ∪ B_2`. Then `P ∪ Q = Ω`, `P ∩ Q = Σ_t`. Let `P'` be a component of `{w >= t}`. If `P'` does not meet `{w = 1}` (that is `S`, respectively `∂B_1`), then `∫_{P'}|∇w|² = ∫_{∂P'}(w-t)∂_υw = 0` (divergence theorem on a Lipschitz domain; in case (ii) `P'` has edges along `Σ_t ∩ S`), because `w = t` on the part of `∂P'` in `Σ_t` and `∂_υw = 0` on the rest; so `∇w = 0` on `P'`; but `P'` contains points of `Σ_t`, or else it is a component of the connected domain of `w`; both are impossible. As `{w = 1}` is connected, `P` is connected; in the same way `Q` is connected. `Σ_t` has collars on both sides (in case (ii) given by the flow of a field that is tangent to `S`); the Mayer-Vietoris sequence with rational coefficients `H_1(Ω) -> H̃_0(Σ_t) -> H̃_0(P) ⊕ H̃_0(Q) = 0` and `b_1(Ω) = 0` show that `Σ_t` is connected (it is nonempty since `Ω` is connected). `Σ_t` is oriented by `∇w`. ∎

**Lemma 2 (Stern; Bray-Kazaras-Khuri-Stern).** *Let `(M_*,g)` be compact with `R >= 0` and boundary `P_0 ⊔ P_+ ⊔ P_1`, `w` harmonic, `w = 0` on `P_0`, `w = 1` on `P_+`, `∂_υw = 0` on `P_1`; let the mean curvature of `P_1` with respect to `υ` be `>= 0`, and `χ(Σ_t) <= 2` for all regular `t ∈ (0,1)`. Let `v = |∇w|`. Then*

(1.1) `½∫_{v>0}|∇²w|²/v <= 4π + ∫_{P_0∪P_+}∂_υv`, *and* `∂_υv = -H_υ v` *on* `P_0 ∪ P_+`, *where* `H_υ` *is the mean curvature with respect to* `υ`.

(1.2) *If* `P_1 = ∅` *and* `H_υ >= 0` *on* `P_+`, *then* `∫_{P_+}v² <= ∫_{P_0}v² + 2π`.

*Proof.* Where `v > 0` put `ν = ∇w/v`; let `K`, `II`, `H` be the Gauss curvature, second fundamental form and mean curvature (with respect to `ν`) of the level set. `II = v^{-1}∇²w|_{TΣ}`, `H = -v^{-1}∇²w(ν,ν) = -v^{-1}∂_νv`, `∇v = ∇²w(ν,·)`; so `v²(|II|²-H²) = |∇²w|² - 2|∇v|²`. (On `P_+`, `υ = ν`; on `P_0`, `υ = -ν`; this gives `∂_υv = -H_υv`.) With the Gauss equation `R - 2Ric(ν,ν) = 2K + |II|² - H²`: `Ric(∇w,∇w) = ½v²(R-2K) + |∇v|² - ½|∇²w|²`. Let `φ = (v²+ε²)^{1/2}`. By Bochner's formula `Δφ = φ^{-1}(|∇²w|² + Ric(∇w,∇w) - |∇v²|²/(4φ²))`. As `|∇v²| <= 2v|∇²w|`, everywhere `Δφ >= φ^{-1}Ric(∇w,∇w) >= -C_*v` (`C_*` depends on `(M_*,g)`), and where `v > 0`

    Δφ = ½φ^{-1}( |∇²w|² + v²(R-2K) ) + ε²φ^{-3}|∇v|² >= ½φ^{-1}|∇²w|² - φ^{-1}v²K .

Let `𝒜 ⊂ [0,1]` be relatively open and contain `0`, `1` and all critical values of `w` and of `w|_{P_1}` (a null set by Sard), `ℬ = [0,1] \ 𝒜`. Integrate `Δφ` over `M_*`, use the first inequality on `w^{-1}(𝒜)`, the second one on `w^{-1}(ℬ)`, and the coarea formula:

    ∫_ℬ∫_{Σ_t}(v/φ)( |∇²w|²/(2v²) - K ) dA dt <= ∫_{P_0∪P_+∪P_1}∂_υφ + C_*∫_𝒜|Σ_t|dt .

On `P_1`: `<∇w,υ> = 0` gives `∇²w(∇w,υ) = -II_{P_1}(∇w,∇w)`, so `∂_υφ = -φ^{-1}v²II_{P_1}(ν,ν)` where `v > 0`, and `|∂_υφ| <= C_*v` everywhere. If `τ` is the unit tangent of `∂Σ_t`, then the geodesic curvature of `∂Σ_t` in `Σ_t` (with the sign of the Gauss-Bonnet formula) is `κ = <∇_ττ,-υ> = II_{P_1}(τ,τ) = H_{P_1} - II_{P_1}(ν,ν)`. So by the coarea formula on `P_1` (where `|∇(w|_{P_1})| = v`), `∫_{P_1}∂_υφ <= ∫_ℬ∫_{∂Σ_t}(v/φ)(κ - H_{P_1})ds dt + C_*∫_𝒜|∂Σ_t|dt`. Let `ε -> 0` with `𝒜` fixed (`v` is bounded below on `w^{-1}(ℬ)` and on `P_0 ∪ P_+`), use Gauss-Bonnet `∫_{Σ_t}K + ∫_{∂Σ_t}κ = 2πχ(Σ_t) <= 4π` and `H_{P_1} >= 0`, and then let `|𝒜| -> 0`. This gives (1.1).

For (1.2) use Green's formula `∫wΔφ = ∫_{P_+}(∂_υφ - φv) + ∫_{P_0}φv` and the same lower bounds of `Δφ`, multiplied by `w ∈ [0,1]` (`w = t` on `Σ_t`): `∫_{P_+}φv - ∫_{P_0}φv <= ∫_{P_+}∂_υφ + ∫_ℬ t∫_{Σ_t}(v/φ)K dA dt + C_*∫_𝒜|Σ_t|dt`. In the limit, with `∂_υv <= 0` on `P_+`, the right-hand side is `<= ∫_0^1 4πt dt = 2π`. ∎

**Lemma 3 (real analysis).** (a) *If `w` is `C²`, then `∇²w = 0` almost everywhere on `{∇w = 0}`.*
(b) *For `f ∈ L^1(B_{r+s}) `, `B_ϱ = B_ϱ(0) ⊂ R²`, let `𝓜_sf(x) = sup_{0<ϱ<s}|B_ϱ|^{-1}∫_{B_ϱ(x)}|f|`, `x ∈ B_r`. Then `|{x ∈ B_r : 𝓜_sf > λ}| <= 25λ^{-1}∫_{B_{r+s}}|f|`. If `4r < s` and `f` is Lipschitz on `B_{r+s}`, then `|f(x)-f(y)| <= C_6|x-y|(𝓜_s|∇f|(x) + 𝓜_s|∇f|(y))` for `x,y ∈ B_r`, with an absolute constant `C_6 >= 1`.*
(c) *For smooth `f` on a closed disc `B̄_r ⊂ R²` and `a < b` let `V(t) = |B_r ∩ {f < t}|`. If `V(a) > 0` and `V(b) < |B_r|`, then*

    (b-a)² <= C_7 ( ∫_{B_r}|∇f|² )( log(|B_r|/V(a)) + log(|B_r|/(|B_r|-V(b))) ) .

(d) *Let `q_1 <= q_2`, let `J = J_1 ∪ … ∪ J_n ⊂ [q_1,q_2]` be measurable, `J_j ≠ ∅`, `q_1,q_2 ∈ J`, and let `h: J -> R` be Lipschitz with constant `Λ`. Then `|h(q_2)-h(q_1)| <= Σ_j osc_{J_j}h + Λ|[q_1,q_2] \ J|`.*

*Proof.* (a), (b) are standard ((b): Vitali covering lemma; Hajłasz's inequality). (c) Let `μ = min(V,|B_r|-V)`, `I(t) = ∫_{f=t}|∇f|`. By the relative isoperimetric inequality in the disc, Cauchy-Schwarz and the coarea formula, `cμ <= (length{f=t})² <= I(t)∫_{f=t}|∇f|^{-1} <= I(t)V'(t)` for almost every `t ∈ (a,b)`. So `(b-a)² <= ∫_a^bI·∫_a^bI^{-1} <= ∫|∇f|²·c^{-1}∫_a^bV'/μ`, and `∫_a^bV'/μ <= Φ(V(b)) - Φ(V(a))` with `Φ' = 1/min(s,|B_r|-s)`, which is at most the sum of the two logarithms. (d) Extend `h` to the closure. Let `p_0 = q_1` and, given `p_m ∈ J̄`, choose among the `J̄_j` that contain `p_m` one with maximal `r_m = max J̄_j`. If `r_m < q_2`, let `p_{m+1}` be the smallest point of `∪{J̄_j ∩ [r_m,q_2] : max J̄_j > r_m}`. Then `(r_m,p_{m+1})` does not meet `J̄`, the `r_m` increase strictly, so each index is used at most once and the procedure ends at `q_2`. Add `|h(r_m)-h(p_m)| <= osc_{J_{j_m}}h` and `|h(p_{m+1})-h(r_m)| <= Λ(p_{m+1}-r_m)`. ∎

## B.2 Choice of ρ

**Lemma 4.** *For small `ε_0` there is `ρ ∈ [ρ_in,1/16]`, `ρ <= 32ε²`, such that with `u = u_ρ`, `v = |∇u|`, `v_0 = v|_{Σ_ρ}`:*

(2.1) `1/8 <= C(ρ) = ∫_{Σ_ρ}v_0 dA_0 <= 1/4`, `0 < v_0 < 2/ρ`;
(2.2) `∫_{W_ρ∩{v>0}}|∇²u|²/v <= 28`;
(2.3) `∫_{Σ_ρ}v_0² dA_0 >= 1/(4ρL²)`.

*Proof.* Let first `ρ ∈ (0,1/16]` be arbitrary. On the shell `1-ρ <= |X| <= 1` in `D` the harmonic function `h = (1/(1-ρ) - 1/|X|)/(1/(1-ρ) - 1)` vanishes on `Σ_ρ` and equals `1 >= u_ρ` on `∂D`. So `u_ρ <= h` there and `0 < v_0 <= h' = 1/(ρ(1-ρ)) < 2/ρ`. By Green's formula `C(ρ) = ∫_Sv = ∫_{Σ_ρ}v_0`. By Lemma 1(i) and (1.2), `∫_Sv² <= ∫_{Σ_ρ}v_0² + 2π <= (2/ρ)C(ρ) + 2π`. So `C(ρ)² <= |S|∫_Sv² <= ε²(2C(ρ)/ρ + 2π)` and therefore

(2.4) `C(ρ) <= 2ε²/ρ + (2π)^{1/2}ε`.

Hadamard's formula: `C` is continuously differentiable on `[ρ_in,1/16]` and `-C'(ρ) = ∫_{Σ_ρ}v_0² dA_0`. (The functions `u_ρ` are bounded in `C^{2,α}` near `Σ_ρ`, uniformly for `ρ ∈ [ρ_in,1/16]`. For `ρ_a < ρ_b` Green's formula on `W_{ρ_a}` gives `C(ρ_a) - C(ρ_b) = ∫_{Σ_{ρ_a}}u_{ρ_b}|∇u_{ρ_a}|`, and `u_{ρ_b} = (ρ_b-ρ_a)|∇u_{ρ_a}| + O((ρ_b-ρ_a)²)` on `Σ_{ρ_a}`.)

Let `ε_0` be so small that `(2π)^{1/2}ε_0 <= 1/16`, `32ε_0² < 1/16`. By (2.4) `C(1/16) < 1/8`, while `C(ρ_in) >= 1/4`. So there are `ρ_in <= ρ_1 < ρ_2 < 1/16` with `C(ρ_1) = 1/4`, `C(ρ_2) = 1/8`, and by (2.4) `1/16 <= 2ε²/ρ_2`, that is `ρ_2 <= 32ε²`. We have

    ∫_{ρ_1}^{ρ_2}( ∫_{Σ_s}v_0² )ds = 1/8 > 1/(4 log(1/ρ_2)) > ∫_{ρ_1}^{ρ_2} ds/(4s log²(1/s)) ,

so there is `ρ ∈ [ρ_1,ρ_2]` with (2.3); (2.1) holds since `C` is decreasing. Finally (1.1), with `∂_υv = -H_Sv <= 0` on `S` and `∂_υv = (2/(1-ρ))v_0` on `Σ_ρ`, gives `½∫|∇²u|²/v <= 4π + 3C(ρ) < 14`. ∎

From now on `ρ, u, v, v_0` are as in Lemma 4, `Σ_0 := Σ_ρ`, `W := W_ρ`, and `r_1 := ½ρ^{1/2}`.

## B.3 The energy of ψ = (ρv_0)^{1/2}

**Lemma 5.** `0 < ψ < 2^{1/2}`, `½r_1² <= ∫_{Σ_0}ψ² <= r_1²`, `∫_{Σ_0}ψ^4 >= r_1²/L²`, *and*

(3.1) `∫_{Σ_0}|∇v_0|²/v_0 dA_0 <= 4C_1/ρ`, *equivalently* `∫_{Σ_0}|∇ψ|²dA_0 <= C_1`.

*Proof.* The first three statements are (2.1) and (2.3), since `r_1² = ρ/4`. Let `x_0 ∈ Σ_0`, `s = 1-ρ`, and let `𝓑_a^+` be the set of points of `D \ D_s` at distance `< a` from `x_0`.

*(i) `|∇u| <= Cv_0(x_0)` and `u <= Cρv_0(x_0)` on `𝓑^+_{ρ/4}`.* Let `q = -x_0` be the antipodal point of `Σ_0` and `I(X) = q + 4s²(X-q)/|X-q|²` the inversion that fixes `x_0`. It maps `Σ_0` to the tangent plane `Π` at `x_0`, and the outside of `Σ_0` to the half space `E^+` of `Π` that contains `q`. For `|Y-x_0| < ρ/2`, `Y ∈ E^+`: `|I(Y)-x_0| = 2s|Y-x_0|/|Y-q| < ρ`, so `I(Y)` lies in the shell, and the Kelvin transform `û(Y) = (2s/|Y-q|)u(I(Y))` is a positive harmonic function on the half ball `{Y ∈ E^+ : |Y-x_0| < ρ/2}` that vanishes on `Π`. By the explicit Poisson kernel of the half ball, `c ≤ û(Y)/(dist(Y,Π)·m) ≤ C` for `|Y-x_0| <= 3ρ/8`, with a number `m > 0` (an integral of `û` over the spherical part). So `û(Y) <= C dist(Y,Π)|∇û(x_0)|`. By odd reflection in `Π` and interior estimates, `|∇û| <= C|∇û(x_0)|` for `|Y-x_0| <= ρ/3`. As `I` is, up to a factor `1+O(ρ)`, an isometry near `x_0`, the claim follows.

*(ii)* By the reflection principle for the sphere, `ũ(X) = -(s/|X|)u(s²X/|X|²)` extends `u` to a harmonic function on `{|X-x_0| < ρ/2}` (for `|X| < s`, `|X-x_0| < ρ/2` the reflected point lies in the shell). For `|X| < s` the chain rule gives `|D²ũ(X)| <= C(|D²u| + |∇u| + u)(X*)`, `X* = s²X/|X|²`, and `X -> X*` changes distances to `x_0` and volumes only by factors `1+O(ρ)`. The components of `D²ũ` are harmonic. So by the mean value property on `{|X-x_0| < ρ/8}` and (i)

    |D²u(x_0)|² <= Cρ^{-3}∫_{𝓑^+_{ρ/4}(x_0)}(|D²u|² + |∇u|² + u²) <= Cρ^{-3}∫_{𝓑^+_{ρ/4}(x_0)}|D²u|² + Cv_0(x_0)² .

On `Σ_0`, where `u = 0`, `∇_τv_0 = D²u(τ,n)` for tangent vectors `τ` (`n = X/|X|`). Divide by `v_0(x_0)` and use `v_0(x_0)^{-1} <= C|∇u|^{-1}` on `𝓑^+_{ρ/4}(x_0)` where `∇u ≠ 0`, and Lemma 3(a):

    |∇v_0(x_0)|²/v_0(x_0) <= Cρ^{-3}∫_{𝓑^+_{ρ/4}(x_0)∩{v>0}}|∇²u|²/v + Cv_0(x_0) .

Integrate over `x_0 ∈ Σ_0`; by Fubini, (2.2) and (2.1), the result is `<= Cρ^{-3}·ρ²·28 + C <= 4C_1/ρ`. ∎

## B.4 Flow tubes

On `W^+ = W ∩ {v > 0}` let `X_u = ∇u/v²`; along its integral curves `u` grows with speed 1, and their velocity is `1/v`. `Σ_t = {u = t}`, `dA_t` its area element, `ν = ∇u/v`.

**Lemma 6.** (a) *For `x ∈ Σ_0` let `Φ(x,t)` be the integral curve of `X_u` with `Φ(x,0) = x`. Let `G ⊂ Σ_0` be the set of all `x` for which `Φ(x,t)` exists for `0 <= t <= 1` and `½v_0(x) < v(Φ(x,t)) < 2v_0(x)` for all these `t`. `G` is open; for `x ∈ G`, `Φ(x,1) ∈ S`. On `G × [0,1]`, `Φ` is a smooth embedding, and*

(4.1) `Φ^*(v²dV) = v_0(x)dA_0(x)dt`, `Φ_t^*(v dA_t) = v_0dA_0` *for `t ∈ [0,1]`;*

(4.2) `∫_{Σ_0\G}v_0² <= 120`, `∫_G ( ∫_0^1|∇²u|²v^{-4}(Φ(x,t))dt ) v_0(x)²dA_0(x) <= 60`;

(4.3) `sup_t|log v(Φ(x,t)) - log v_0(x)|² <= ∫_0^1|∇²u|²v^{-4}(Φ(x,t))dt` *for `x ∈ G`.*

(b) *Let `t_0 ∈ (0,1)` be a regular value of `u`. For `y ∈ Σ_{t_0}` follow the integral curve backwards, and let `G^- ⊂ Σ_{t_0}` be the set of all `y` whose backward curve reaches `Σ_0` with `½v(y) < v < 2v(y)` along the curve. Then `∫_{Σ_{t_0}\G^-}v²dA_{t_0} <= 120`, and with `Φ^-(y,t)`, `0 <= t <= t_0`, the curve through `y`, parametrised by the value `t` of `u`, `(Φ^-)^*(v²dV) = v(y)dA_{t_0}(y)dt`, `(Φ_0^-)^*(v_0dA_0) = v dA_{t_0}`.*

*Proof.* Extend `g` and `u` smoothly across `S`; as `∇u ≠ 0` on `S`, `W = {u <= 1}` near `S`, so the flow is defined up to `t = 1` and a little beyond. As long as `v >= ½v_0(x)`, the curve stays in a compact subset of `W^+`; so for `x ∈ Σ_0 \ G` there is a first `t_x ∈ (0,1]` with `v(Φ(x,t_x)) ∈ {½v_0(x),2v_0(x)}`. The 2-form `ω = ι_{∇u}dV` is closed (`Δu = 0`), `ι_{X_u}ω = 0`; so `ω` is invariant under the flow. `ω|_{Σ_t} = v dA_t` and `du∧ω = v²dV`; this is (4.1), which also holds on the flow domain `{(x,t) : x ∈ Σ_0\G, t < t_x}`. Along a curve `∂_tv = v^{-1}∇²u(ν,ν)`, so `|∂_tv^{1/2}| <= ½|∇²u|v^{-3/2}` and `|∂_t log v| <= |∇²u|v^{-2}`; the second inequality gives (4.3). For `x ∈ Σ_0\G`: `(1/16)v_0(x) <= |v^{1/2}(t_x) - v_0^{1/2}|² <= ¼∫_0^{t_x}|∇²u|²v^{-3}dt`. Multiply by `16v_0(x)`, integrate and use (4.1) and (2.2): `∫_{Σ_0\G}v_0² <= 4∫|∇²u|²/v <= 112`. On `G`, `v_0²v^{-4} <= 2v_0v^{-3}`; so the second integral in (4.2) is `<= 2·28`. (b) is proved in the same way. ∎

## B.5 Scales and three auxiliary harmonic functions

Let `a = 10^{-4}`. `δ_0 ∈ (0,1/100)` and `c_1 ∈ (0,1/100)` are absolute constants that are fixed in the proof of Lemma 8 (first `δ_0`, then `c_1`). The constants `C` in Lemma 7 and in (5.8) depend on `δ_0`; Step 3 of the proof of Lemma 8, where `δ_0` and `c_1` are chosen, uses none of them, only estimates for harmonic functions in Euclidean domains. Put

    K = ρ^{-a},   M = 1/(Kρ),   R = Kr_1,   r_b = ρ^{5a}r_1,   d = r_b/(c_1δ_0),   r_0 = r_1/L³,
    κ = ρ^{1/10},   μ = ρ^{1/20},   δ_j = ρ^{7/20},   Λ_g = ρ^{-20a} .

Recall `r_1 = ½ρ^{1/2}`. So for small `ρ`: `ρ < r_b < d < r_0 < r_1 < R < 10^{-3}`, and `Md = cρ^{-1/2+6a} > 1`, `d/ρ = cρ^{-1/2+5a}`.

**Good points.** `p ∈ Σ_0` is *good* if `|S_d(p)| <= κd²`, where `S_d(p) = {x ∈ B_d(p) : v_0(x) < M}`; otherwise it is *bad*.

**The sources.** In the coordinates `(x,z)` at `p` let
- `B_{1,1}, B_{1,2}` be the closed coordinate balls of radius `½δ_0d` with centres `(∓δ_0d,0,-δ_0d)`; `B_{2,1}, B_{2,2}` the same with centres `(0,∓δ_0d,-δ_0d)`;
- `B_{3,1}` the closed coordinate ball of radius `(4/5)δ_0d` with centre `(0,0,-δ_0d)`;
- `B_{3,2}` the ball `D_{1-ρ}` with a dent at `p`: `B_{3,2} = D_{1-ρ} \ {(x,z) : x ∈ Σ_0, -ζ_p(x) < z <= 0}` (global Fermi coordinates of `Σ_0`), where `ζ_p` is smooth, `ζ_p = d` on `B_{d/2}(p)`, `ζ_p = (3/20)δ_0d` outside `B_d(p)`, `(3/20)δ_0d <= ζ_p <= d`, `|∇ζ_p| <= C`, `|∇²ζ_p| <= C/d`.

These are smooth closed balls in `int D_{1-ρ}`; `B_{i,1} ∩ B_{i,2} = ∅`; all of them lie in `{z <= -(3/20)δ_0d}`, so the slab `{-δ_0d/10 <= z <= 0}` is free; their boundaries have mean curvature `O(1/d)`. Let `M_i = Ω \ (int B_{i,1} ∪ int B_{i,2})` and let `w_i = w_{i,p}` be the harmonic function on `M_i` with `w_i = 1` on `∂B_{i,1}`, `w_i = 0` on `∂B_{i,2}`, `∂_υw_i = 0` on `S`.

**Lemma 7.** *For small `ρ`, all `p ∈ Σ_0` and `i = 1,2,3`:*

(5.1) `0 <= w_i <= 1`, `∫_{M_i}|∇w_i|² <= Cd`, `∫_{|∇w_i|>0}|∇²w_i|²/|∇w_i| <= C`.
(5.2) *If `p_1,…,p_k ∈ Σ_0` have mutual distances `>= 3d`, then `Σ_a w_{3,p_a} <= 1` on `W`; so the sets `W ∩ {w_{3,p_a} > ½}` are disjoint.*
(5.3) *With `Q_d = B_d(p) × [-δ_0d/10,0]`:* `∫_{B_d(p)}|∇w_i|²dA_0 <= C`, `∫_{Q_d}|∇w_i|³ <= C`, `∫_{Q_d}|∇²w_i|^{3/2} <= C`.
(5.4) `∫_{G∩{v_0>=M}} sup_{0<=t<=1}| |∇w_i|^{1/2}(Φ(x,t)) - |∇w_i|^{1/2}(x) |² dA_0(x) <= C/M`.
(5.5) *If `p` is good, then `∫_{B_d(p)}|∂_zw_i|dA_0 <= Cdμ`.*

*Proof.* (5.1) The function `w_i` minimises the energy among all functions on `M_i` with the same values on `∂B_{i,1} ∪ ∂B_{i,2}` (free values on `S`). A cut-off function that is 1 on `B_{i,1}` and 0 outside the concentric ball of radius `(9/10)δ_0d` (this ball lies in `{z <= -δ_0d/10}` and does not meet `B_{i,2}`) has energy `<= Cd`. By Green's formula `∫_{∂B_{i,1}}|∇w_i| = ∫_{∂B_{i,2}}|∇w_i| = ∫|∇w_i|² <= Cd`. By Lemma 1(ii) the level sets have `χ <= 2`, so (1.1) with `P_1 = S`, `P_+ = ∂B_{i,1}`, `P_0 = ∂B_{i,2}` gives the last bound: the boundary terms are `<= (C/d)·2Cd`.

(5.2) For `a ≠ b`, `B_{3,1}(p_b) ⊂ int B_{3,2}(p_a)`: its points have `x` at distance `< d` from `p_b`, so at distance `> d` from `p_a`, where `ζ_{p_a} = (3/20)δ_0d`, and `z <= -δ_0d/5`. Extend `w_{3,p_a}` by 0 to `B_{3,2}(p_a)`; on `Ω' = Ω \ ∪_b int B_{3,1}(p_b)` the extension is weakly subharmonic (its gradient jumps up across `∂B_{3,2}(p_a)`), with Neumann condition on `S`. So `Σ = Σ_aw_{3,p_a}` is subharmonic on `Ω'`, and it equals 1 on each `∂B_{3,1}(p_b)`. Testing with `(Σ-1)_+` gives `∫|∇(Σ-1)_+|² <= 0`, hence `Σ <= 1` on `Ω' ⊃ W`.

(5.3) The integrals are invariant under scaling; scale by `d^{-1}`. On the fixed cylinder `Q = B_1×[-δ_0/10,0]` the scaled metric is `O(d)`-close to the Euclidean one, `∫_Q|∇w_i|² <= C` and `∫_Q|∇²w_i|²/|∇w_i| <= C`. The function `f = |∇w_i|^{1/2}` (as a limit of `(|∇w_i|²+ε²)^{1/4}`) satisfies `|∇f|² <= ¼|∇²w_i|²/|∇w_i|`, so it is bounded in `H^1(Q)`, hence in `L^6(Q)`; this is the second bound. The trace of `f` on `{z=0}`: `∫_{B_1}f^4(·,0) <= C∫_Qf^4 + 4∫_Qf³|∂_zf| <= C`; this is the first bound. The third one is Hölder's inequality: `∫|∇²w_i|^{3/2} <= (∫|∇²w_i|²/|∇w_i|)^{3/4}(∫|∇w_i|³)^{1/4}`, with Lemma 3(a).

(5.4) With `f` as before, `|∂_tf(Φ(x,t))| <= |∇f|/v`. So the left-hand side is `<= ∫_{G∩{v_0>=M}}∫_0^1|∇f|²v^{-2}dt dA_0 <= M^{-1}∫∫|∇f|²v^{-2}v_0dt dA_0 <= M^{-1}∫_W|∇f|²dV <= C/M` by (4.1) and (5.1).

(5.5) Let `Λ = (Md)^{1/3} > 1`, and divide `B_d(p)` into
`E_1 = S_d(p)`; `E_2 = (B_d(p)\S_d(p)) \ G`; and in `B_d(p) ∩ G \ S_d(p)`: `E_3 = {|∇w_i|(x) > Λ/(4d)}`, `E_4 = {|∇w_i|(x) <= Λ/(4d), sup_t|∇w_i|(Φ(x,t)) > Λ/d}`, `E_5` = the rest. 
`|E_1| <= κd²` and `|E_2| <= 120/M²` by (4.2); so with (5.3) and Cauchy-Schwarz `∫_{E_1∪E_2}|∇w_i| <= Cd(κ^{1/2} + (Md)^{-1})`. `∫_{E_3}|∇w_i| <= (4d/Λ)∫|∇w_i|² <= Cd/Λ`. On `E_4` the square root of `|∇w_i|` changes by at least `½(Λ/d)^{1/2}`, so `|E_4| <= Cd/(ΛM)` by (5.4), and `∫_{E_4}|∇w_i| <= C|E_4|^{1/2} = Cd(ΛMd)^{-1/2}`. 
On `E_5` consider `<∇w_i,ν>` along `Φ(x,·)`. At `t = 0` it is `∂_zw_i(x)`. At `t = 1` the point lies on `S`, `ν = υ`, and it is `∂_υw_i = 0`. As `|∇ν| <= |∇²u|/v`, its `t`-derivative is at most `|∇²w_i|/v + (Λ/d)|∇²u|/v²`. So

    ∫_{E_5}|∂_zw_i|² <= 2∫_{E_5}∫_0^1|∇²w_i|²v^{-2}dt dA_0 + 2(Λ/d)²∫_{E_5}∫_0^1|∇²u|²v^{-4}dt dA_0 .

By `v_0 >= M`, (4.1) and `|∇²w_i|² <= (Λ/d)|∇²w_i|²/|∇w_i|` on the tubes over `E_5` the first term is `<= CΛ/(Md)`; by (4.2) the second one is `<= C(Λ/d)²M^{-2}`. So `∫_{E_5}|∂_zw_i| <= Cd(Λ/(Md))^{1/2} = Cd(Md)^{-1/3}`. All terms are `<= Cd((Md)^{-1/3} + κ^{1/2}) <= Cdμ`, because `(Md)^{-1/3} = cρ^{1/6-2a}` and `κ^{1/2} = ρ^{1/20}`. ∎

**Lemma 8 (comparison with half-space functions).** *There are an absolute constant `c_0 > 0` and a choice of the absolute constants `δ_0, c_1` such that with `a_0 = c_0/δ_0` the following holds for small `ρ` and every good `p`. There are functions `w_i^{ref}` on `{|x| <= d/4, -δ_0d/10 <= z <= 0}`, smooth up to the boundary, with `∂_zw_i^{ref} = 0` on `z = 0`, such that for `e_i = w_i - w_i^{ref}`:*

(5.6) *for `i = 1,2` and `|x| <= r_b`: `|∇w_i^{ref}(x,0) + (a_0/d)∂_{x_i}| <= a_0/(40d)`, and the same with the metric `g` and with `∂_{x_1},∂_{x_2}` replaced by their Gram-Schmidt orthonormalisation `ê_1,ê_2`;*
(5.7) *`w_3^{ref}(x,0) >= 17/20` for `|x| <= r_b`;*
(5.8) *`d^{-2}∫_{|x|<d/4}|e_i(x,0)|dx <= Cμ^{1/2}` and `d^{-1}∫_{|x|<d/4}|∇e_i(x,0)|dx <= Cμ^{1/5}` (`∇` includes `∂_z`).*

*Proof.* Scale by `1/d`: `X = (Y,Z) = (x/d,z/d)`, `ĝ = d^{-2}g`, which is `O(d)`-close to the Euclidean metric in `C³` on `B^- = {|X| < ½, Z < 0}`. Denote the scaled functions and balls by the same letters. Let `𝒟_i = B^- \ (B_{i,1} ∪ B_{i,2})` for `i = 1,2`, `𝒟_3 = B^- \ B_{3,1}` (`B_{3,2}` does not meet `B^-`, as `ζ_p = d` on `B_{d/2}(p)`), `Γ = {|Y| < ½, Z = 0}`, `Γ' = ∂𝒟_i \ Γ`.

*Step 1.* Let `w_i^{ref}` minimise the `ĝ`-energy on `𝒟_i` among the functions with the values of `w_i` on `Γ'`. So `0 <= w_i^{ref} <= 1`, it is harmonic, `∂_Zw_i^{ref} = 0` on `Γ`, and its energy is `<= C`. By Green's formula and (5.5), since `|e_i| <= 1`, `∫_{𝒟_i}|∇e_i|² = ∫_Γe_i∂_Zw_i <= Cμ`; by Poincaré's inequality (`e_i = 0` on `Γ'`) `‖e_i‖_{L²} <= Cμ^{1/2}`. Near the slab `Q_0 = {|Y| <= ¼, -δ_0/10 <= Z <= 0}`, `w_i^{ref}` is bounded in `C³` (Neumann regularity; `Q_0` has a positive distance from `Γ'`); so by (5.3) `‖D²e_i‖_{L^{3/2}(Q_0)} <= C`. For almost every `Y` and `Z ∈ [-s,0]`, `|e_i(Y,0)| <= |e_i(Y,Z)| + ∫_{-s}^0|∂_Ze_i|` and `|∇e_i(Y,0)| <= |∇e_i(Y,Z)| + ∫_{-s}^0|D²e_i|`. Averaging over `Z ∈ [-s,0]` and integrating over `Y`: with `s = δ_0/10`, `∫|e_i(Y,0)| <= Cμ^{1/2}`; with `s = μ^{3/5}`, `∫|∇e_i(Y,0)| <= Cs^{-1/2}‖∇e_i‖_{L²} + Cs^{1/3}‖D²e_i‖_{L^{3/2}} <= C(s^{-1/2}μ^{1/2} + s^{1/3}) = 2Cμ^{1/5}`. This is (5.8).

*Step 2.* Let `w_i^0` be the function defined in the same way with the Euclidean metric. Then `‖∇(w_i^{ref}-w_i^0)‖_{L²} <= Cd` and, by Neumann regularity near `Q_0`, `‖w_i^{ref}-w_i^0‖_{C^1(Q_0)} <= Cd`. So it suffices to prove (5.6), (5.7) for `w_i^0` with the constants `1/50` and `9/10`.

*Step 3.* Reflect `w_i^0` evenly in `{Z=0}`: a Euclidean harmonic function `w̃_i`, `0 <= w̃_i <= 1`, on `B_{1/2}(0)` minus the balls and their mirror images.

`i = 1` (`i = 2` follows by a rotation). Let `U_1 ⊂ R^3` be the union of the closed balls of radius `½` with centres `(-1,0,-1)`, `(-1,0,1)`, `U_2` its mirror image in `{X_1 = 0}`. These four balls are disjoint, lie in `B_2(0)` and do not meet `B_{9/10}(0)` (`2^{1/2} - ½ > 9/10`). Let `w^∞` be the harmonic function outside `U_1 ∪ U_2` that is 1 on `∂U_1`, 0 on `∂U_2` and tends to 0 at infinity; `0 <= w^∞ <= C/|X|`. By symmetry `∇w^∞(0) = -c_0∂_{X_1}`. `c_0 > 0`: the function `w^∞(X_1,X_2,X_3) - w^∞(-X_1,X_2,X_3)` is harmonic and positive on `{X_1 < 0} \ U_1` and vanishes on `{X_1 = 0}`; apply the Hopf lemma at 0.
Let `g_b ∈ [0,1]` be the boundary values of `w̃_1` on `∂B_{1/2}(0)`, `𝓗` their harmonic extension to `B_{1/2}(0)`, `ḡ = 𝓗(0)`. On `B_{1/2}(0) \ δ_0(U_1∪U_2)` we have `w̃_1 = w_{dip} + ḡh_0 + (𝓗 - ḡ - r̃)`, where the harmonic functions `w_{dip}, h_0, r̃` have the boundary values: `w_{dip} = 1` on `δ_0∂U_1`, 0 on `δ_0∂U_2` and on `∂B_{1/2}`; `h_0 = 0` on `δ_0∂(U_1∪U_2)`, 1 on `∂B_{1/2}`; `r̃ = 𝓗 - ḡ` on `δ_0∂(U_1∪U_2)`, 0 on `∂B_{1/2}`. `h_0` is even in each variable, so `∇h_0(0) = 0`. By the maximum principle `|w_{dip} - w^∞(·/δ_0)| <= Cδ_0`; `|𝓗-ḡ| <= C|X|`, so `|𝓗-ḡ-r̃| <= Cδ_0` on `B_{9δ_0/10}(0)`. The gradient estimate on this ball gives `|∇w̃_1(0) + (c_0/δ_0)∂_{Y_1}| <= C`, with `C` independent of `δ_0`; this is `<= a_0/100` if `δ_0` is small enough. Fix `δ_0`. As `0 <= w̃_1 <= 1` on `B_{9δ_0/10}(0)`, `|D²w̃_1| <= C/δ_0²` on `B_{δ_0/10}(0)`, so for `|Y| <= c_1δ_0` the gradient differs from `∇w̃_1(0)` by at most `Cc_1/δ_0 <= a_0/100` if `c_1` is small enough. Since `r_b/d = c_1δ_0`, this proves (5.6) (the passage to `g` and to `ê_i` costs `O(d)a_0/d`).

`i = 3`. Let `q_± = (0,0,±δ_0)`. Compare `w̃_3` with the harmonic function `β = (3/5)( (4δ_0/5)/|X-q_-| + (4δ_0/5)/|X-q_+| ) - 4δ_0`. On `∂B_{4δ_0/5}(q_-)` the distance to `q_+` is `>= (6/5)δ_0`, so `β <= (3/5)(1+2/3) - 4δ_0 < 1 = w̃_3`; the same on `∂B_{4δ_0/5}(q_+)`; on `∂B_{1/2}(0)`, `|X-q_±| > ¼`, so `β < (3/5)(32/5)δ_0 - 4δ_0 < 0 <= w̃_3`. So `w̃_3 >= β`, and for `|Y| <= c_1δ_0`, `w̃_3(Y,0) >= (24/25)/(1+c_1) - 4δ_0 >= 9/10` if `δ_0, c_1` are small. ∎

`δ_0, c_1, c_0, a_0` are now fixed absolute constants. Note `a_0r_b/d = c_0c_1`.

## B.6 Oscillation of log v_0 on good discs

Let `g_0 = log max(v_0,M)`, a Lipschitz function on `Σ_0`. By (3.1)

(6.1) `∫_{Σ_0}|∇g_0|²dA_0 <= M^{-1}∫|∇v_0|²/v_0 <= 4C_1/(Mρ) = 4C_1K`.

For a Borel set `Q ⊂ Σ_0` of positive area let `med_Q` be the median of `g_0` on `Q`: both `{g_0 <= med_Q}` and `{g_0 >= med_Q}` contain at least half of the area of `Q`. For `p ∈ Σ_0` let

(6.2) `E_p = ∫_{W∩{w_{3,p}>½}∩{v>0}}|∇²u|²/v dV <= 28`.

**Lemma 9.** *For small `ρ`, every good `p`, and all Borel sets `Q, Q' ⊂ B_{r_b/2}(p)` with area `>= r_b²/128`:* `|med_Q - med_{Q'}| <= CE_p^{1/2} + Cρ^{19a}`.

*Proof.* Coordinates `(x,z)` at `p`; `w_i = w_{i,p}`; `f_i = |∇w_i|^{1/2}`.

**Step 1 (area).** *For every regular value `t_0 ∈ (0,1)` of `u` the set `V_{t_0} = {y ∈ Σ_{t_0} : M/4 < v < 8/ρ, w_3 > ½}` has area `<= Cd²`.* Use Lemma 6(b). The part outside `G^-` has area `<= 120·16/M² <= Cd²`. Let `y ∈ V_{t_0} ∩ G^-` and `x = Φ_0^-(y)`; `dA_{t_0}(y) = (v_0(x)/v(y))dA_0(x) <= 2dA_0(x)`. 
 - The `y` with `x ∈ B_{2d}(p)` have area `<= Cd²`. 
 - If `x ∉ B_{2d}(p)` and `w_3(x,0) > 2/5`: as `w_3 = 0` at `(x,-(3/20)δ_0d) ∈ ∂B_{3,2}`, `(2/5)² <= (3/20)δ_0d∫_{-3δ_0d/20}^0|∂_zw_3(x,z)|²dz`; integration over `x` and (5.1) show that the area of these `x` is `<= Cd·Cd`. 
 - If `w_3(x,0) <= 2/5`, then `w_3` changes by more than `1/10` along the curve from `y` to `x`, so `1/100 <= ∫_0^{t_0}|∇w_3|²v^{-2}dt`; multiply by `v(y)dA_{t_0}(y)`, `v(y) > M/4`: the area of these `y` is `<= 100(4/M)∫_W|∇w_3|² <= Cd/M <= Cd²`.

**Step 2 (choice of `t_0` and of an open set `𝒰 ⊂ Σ_{t_0}`).** Consider for `t ∈ (0,1)`

    I_1(t) = ∫_{Σ_t∩{w_3>½}}|∇²u|²/v² dA_t,   I_2(t) = ∫_{Σ_t∩{v<=8/ρ}}|∇w_3|²dA_t,
    I_{2+i}(t) = ∫_{Σ_t∩{v<=8/ρ, |∇w_i|<=2a_0/d}} d²|∇²w_i|²dA_t   (i = 1,2).

By the coarea formula (`∫_0^1∫_{Σ_t}f dA_tdt = ∫fv dV`), (5.1) and Lemma 3(a): `∫_0^1I_1 = E_p`, `∫_0^1I_2 <= Cd/ρ`, `∫_0^1I_{2+i} <= (8/ρ)d²(2a_0/d)C = Cd/ρ`. So there is a regular value `t_0` of `u` with `I_1(t_0) <= 8E_p` and `I_2(t_0), I_3(t_0), I_4(t_0) <= Cd/ρ`. On `Σ_{t_0}` put

    q_i = d²|∇w_i|²,   q_3 = d⁴( |∇w_1|²|∇w_2|² - <∇w_1,∇w_2>² ),   s_i = d²<∇w_i,ν>²   (i = 1,2)

and `V' = V_{t_0} ∩ {q_1 < 4a_0², q_2 < 4a_0²}`. On `V'` the tangential gradients of the seven functions `log v, w_3, q_1, q_2, q_3, s_1, s_2` are bounded by `C( |∇²u|/v + |∇w_3| + d|∇²w_1| + d|∇²w_2| )`. With `N = (d/ρ)^{1/2} + 1`, Step 1 and Cauchy-Schwarz, their `L^1(V')`-norms are `<= CdN`. By the coarea formula on `Σ_{t_0}` and Sard's theorem we can choose regular values

    c_v ∈ (M/4,M/2), C_v ∈ (4/ρ,8/ρ) for v;  c_5 ∈ (½,3/5) for w_3;  c_i^- ∈ (a_0²/4,a_0²/2), c_i^+ ∈ (2a_0²,4a_0²) for q_i;
    c_3 ∈ (a_0⁴/4,a_0⁴/2) for q_3;  c_{4,i} ∈ (a_0²/400,a_0²/100) for s_i      (i = 1,2)

such that the corresponding ten level curves `Γ_1,…,Γ_{10}` satisfy `Σ_m length(Γ_m ∩ V') <= CdN`. Let

    𝒰 = { y ∈ Σ_{t_0} : c_v < v < C_v, w_3 > c_5, c_i^- < q_i < c_i^+, q_3 > c_3, s_i < c_{4,i} (i = 1,2) } .

Then `𝒰̄ ⊂ V'` is compact and `∂𝒰 ⊂ ∪Γ_m`.

**Step 3 (flat coordinates on 𝒰, shadows, shifts).** Let `𝐰 = (w_1,w_2)|_{Σ_{t_0}}` and let `∇^Tw_i` be the tangential part of `∇w_i`. On `𝒰̄`: `d|∇w_i| <= 2a_0`, `d|<∇w_i,ν>| <= a_0/10`, and `|∇w_1∧∇w_2|² = |∇^Tw_1∧∇^Tw_2|² + |<∇w_1,ν>∇^Tw_2 - <∇w_2,ν>∇^Tw_1|²`; so `d⁴|∇^Tw_1∧∇^Tw_2|² >= (¼ - (2/5)²)a_0⁴ = (9/100)a_0⁴`. So the Gram matrix `(d²<∇^Tw_i,∇^Tw_j>)` has trace `<= 8a_0²` and determinant `>= (9/100)a_0⁴`, hence eigenvalues in `[ca_0²,8a_0²]`. So `𝐰` is a local diffeomorphism near `𝒰̄`, and the flat metric `g^* = 𝐰^*(ds²+dq²)` satisfies

(6.3) `c a_0²d^{-2}h <= g^* <= 9a_0²d^{-2}h` (`h` = induced metric of `Σ_{t_0}`), so `|𝒰|_{g^*} <= C`, `∫_𝒰|∇log v|²_{g^*}dA_{g^*} <= CI_1(t_0) <= CE_p`.

Let `X_1, X_2` be the vector fields near `𝒰̄` with `d𝐰(X_1) = ∂_s`, `d𝐰(X_2) = ∂_q`, and `Ψ^1_ξ, Ψ^2_ξ` their flows. For `q ∈ R` the components of `𝒰 ∩ {w_2 = q}` are integral curves of `X_1`, parametrised by `w_1 ∈ (α,β) ⊂ [0,1]`; the limit for `w_1 -> α` exists and lies on `∂𝒰 ∩ {w_2 = q}`, and different components have different limits (uniqueness for the differential equation of `X_1`, which is smooth near `𝒰̄`; `Σ_{t_0}` is a closed surface; a component may share its other end with another one, but we count only the limits for `w_1 -> α`). So the number of components is at most `𝒩_2(q) = Σ_m#(Γ_m ∩ 𝒰̄ ∩ {w_2 = q})`, and by the coarea formula on the curves `Γ_m`, `∫𝒩_2(q)dq <= (2a_0/d)CdN = CN`. In the same way the number of components of `𝒰 ∩ {w_1 = s}` is at most `𝒩_1(s)`, `∫𝒩_1(s)ds <= CN`.

Let `σ = 4a_0/(Md) = cρ^{1/2-6a}`. *Shadow:* `H_σ ⊂ 𝒰` is the set of `y` for which `Ψ^1_ξ(y)` does not stay in `𝒰` for `|ξ| <= σ`. On each component it has `g^*`-length `<= 2σ`; so `|H_σ|_{g^*} <= 2σ∫𝒩_2 <= CσN <= Cρ^{1/4-4a}`. *Shift:* `H_s` is the set of `y ∈ 𝒰\H_σ` with `sup_{|ξ|<=σ}|log v(Ψ^1_ξ(y)) - log v(y)| > δ_j`. As the square of this supremum is `<= 2σ∫_{-σ}^{σ}|∇log v|²_{g^*}(Ψ^1_ξ(y))dξ`, `|H_s|_{g^*} <= δ_j^{-2}4σ²∫_𝒰|∇log v|²_{g^*} <= Cσ²δ_j^{-2} <= Cρ^{3/10-12a}`. Let `V_σ, V_s` be the corresponding sets for `Ψ^2`. Let `Z_{sh}` be the set of `x ∈ G ∩ B_{r_b}(p)` with `v_0(x) >= M` and `Φ_{t_0}(x) ∈ H_σ ∪ H_s ∪ V_σ ∪ V_s`. By (4.1) and (6.3), `|Z_{sh}| <= Cd²ρ^{1/4-4a}`.

**Step 4 (the good part of the disc).** Let `𝐰_0(x) = (w_1,w_2)(x,0)`, `𝐰^{ref}(x) = (w_1^{ref},w_2^{ref})(x,0)`, `B_{r_b} = {|x| < r_b}`, and `θ = 1/(100C_6)`, where we may assume `C_6 >= 1`, so `θ <= 1/40`. Remove from `B_{r_b}`:
 1. `S_d(p)` (area `<= κd²`), and `B_{r_b} \ (G ∪ S_d(p))` (area `<= 120/M²`, by (4.2));
 2. `Z_0 = {𝓜_{d/8}(|∇e_1|+|∇e_2|)(x) > θa_0/d}` where `∇e_i` is taken at `z = 0` (area `<= Cd²μ^{1/5}`, by Lemma 3(b) and (5.8));
 3. `Z_e = {|e_1| > ρ^{1/100} or |e_2| > ρ^{1/100} or |e_3| > 1/10 at (x,0)}` (area `<= Cd²μ^{1/2}ρ^{-1/100}`);
 4. `Z_L = {𝓜_{d/8}(|∇g_0|²)(x) > (Λ_g/d)²}` (area `<= Cd²KΛ_g^{-2} = Cd²ρ^{39a}`, by (6.1));
 5. `Z_f = {x ∈ G, v_0(x) >= M : sup_t|f_i(Φ(x,t))-f_i(x)| > (1/15)(a_0/d)^{1/2} for i = 1 or 2}` (area `<= Cd/M = Cd²/(Md)`, by (5.4));
 6. from the remaining set `G_w` (`B_{r_b}` minus the sets in 1-5): `Z_{fl}`, the set of `x` for which one of `|w_3(Φ_{t_0}(x)) - w_3(x,0)| > 1/10`, `|q_3(Φ_{t_0}(x)) - q_3(x,0)| > a_0⁴/5`, `d|<∇w_i,ν>(Φ_{t_0}(x)) - <∇w_i,ν>(x,0)| > a_0/50` (`i` = 1 or 2) holds;
 7. `Z_v = {x ∈ G, v_0(x) >= M : |log v(Φ_{t_0}(x)) - log v_0(x)| > δ_j}` (area `<= 60/(M²δ_j²) = Cd²ρ^{3/10-12a}`, by (4.2), (4.3));
 8. `Z_{sh}` (area `<= Cd²ρ^{1/4-4a}`).

*Properties of `x ∈ G_w`.* By continuity `|∇e_i(x,0)| <= θa_0/d`; with (5.6), `d∇w_i(x,0) = -a_0ê_i + O(a_0/20)`, and `d|<∇w_i,ν>(x,0)| = d|∂_ze_i| <= a_0/40`, since `∂_zw_i^{ref} = 0`. So `d|∇w_i|(x,0) ∈ [19/20,21/20]a_0` and `q_3(x,0) >= ((361/400)² - (41/400)²)a_0⁴ > (4/5)a_0⁴`. As `x ∉ Z_f`, `d|∇w_i| ∈ [4/5,6/5]a_0` along the whole curve `Φ(x,t)`. Also `v ∈ (M/2,4/ρ)` along the curve, by `M <= v_0 < 2/ρ`. So for `i = 1,2`

(6.4) `|w_i(Φ_{t_0}(x)) - w_i(x,0)| <= ∫_0^1|∇w_i|/v dt <= (6a_0/(5d))(2/M) < σ`.

The `t`-derivatives of `w_3`, `q_3`, `d<∇w_i,ν>` along the curves are bounded by `|∇w_3|/v`, `Cd(|∇²w_1|+|∇²w_2|)/v`, `d|∇²w_i|/v + 2a_0|∇²u|/v²`. As in (5.5), (4.1), (5.1), (4.2) and `v_0 >= M` give `|Z_{fl}| <= C(d/M + M^{-2}) <= Cd²/(Md)`. 
For `x ∈ G_w \ Z_{fl}` and `y = Φ_{t_0}(x)`: `w_3(y) >= 17/20 - 1/10 - 1/10 > 3/5`, `q_3(y) > (3/5)a_0⁴`, `d|<∇w_i,ν>(y)| <= (1/40+1/50)a_0 < a_0/20`, `q_i(y) ∈ [16/25,36/25]a_0²`; so `y ∈ 𝒰`.

All removed sets have area `<= Cd²ρ^{39a}` (the other exponents are at least `1/200`). Let `K_g` be a compact subset of the remaining set with `|B_{r_b} \ K_g| <= Cd²ρ^{39a}`, and `A_g = 𝐰_0(K_g)`.

*The map `𝐰_0` on `K_g`.* By (5.6) the differential of `𝐰^{ref} + (a_0/d)x` has norm `<= 2^{1/2}a_0/(40d) < a_0/(20d)`; so `(19/20)(a_0/d)|x-y| <= |𝐰^{ref}(x)-𝐰^{ref}(y)| <= (21/20)(a_0/d)|x-y|` on `B_{r_b}`, and `𝐰^{ref}(B_{9r_b/10})` contains the disc of radius `(19/20)(9/10)c_0c_1 = (171/200)c_0c_1` around `𝐰^{ref}(0)`. Let `Q^* = I_s × I_q` be the closed square with centre `𝐰^{ref}(0)` and side `(11/10)c_0c_1`; its half diagonal is `< (4/5)c_0c_1`. So `𝒟_0 = {x ∈ B_{r_b} : 𝐰^{ref}(x) ∈ Q^*} ⊂ B_{9r_b/10}` and `𝐰^{ref}: 𝒟_0 -> Q^*` is a diffeomorphism. Conversely, if `x ∈ B_{r_b/2} ∩ K_g`, then `|𝐰^{ref}(x)-𝐰^{ref}(0)| <= (21/40)c_0c_1`, so `𝐰_0(x) ∈ Q^*` for small `ρ` (`x ∉ Z_e`).
For `x,y ∈ K_g`, Lemma 3(b) gives `|e_i(x,0)-e_i(y,0)| <= 2C_6θ(a_0/d)|x-y| = (a_0/(50d))|x-y|`. So `¾(a_0/d)|x-y| <= |𝐰_0(x)-𝐰_0(y)| <= (5/4)(a_0/d)|x-y|`; `𝐰_0: K_g -> A_g` is bi-Lipschitz. Also `|g_0(x)-g_0(y)| <= 2C_6(Λ_g/d)|x-y|` (as `x,y ∉ Z_L`); so the function `g̃ = g_0∘(𝐰_0|_{K_g})^{-1}` on `A_g` is Lipschitz with constant `C Λ_g`.

(6.5) `|Q^* \ A_g| <= Cρ^{39a}`.

Indeed `𝐰_0(𝒟_0∩K_g)` lies in the `ρ^{1/100}`-neighbourhood of `Q^*`, and `|det d𝐰_0 - det d𝐰^{ref}| <= (C/d)(|∇e_1|+|∇e_2|)`. So by the area formula and (5.8): `|Q^* \ A_g| <= |Q^*| + Cρ^{1/100} - ∫_{𝒟_0∩K_g}|det d𝐰_0| <= Cρ^{1/100} + Cd^{-2}|𝒟_0\K_g| + Cd^{-1}∫_{𝒟_0}(|∇e_1|+|∇e_2|) <= Cρ^{39a}`.

**Step 5 (slices).** Let `s ∈ I_s` with `𝒩_1(s) < ∞`, and `q_1 <= q_2` in `I_q` with `(s,q_1),(s,q_2) ∈ A_g`. Let `J = {q ∈ [q_1,q_2] : (s,q) ∈ A_g}`. For `q ∈ J` let `x = (𝐰_0|_{K_g})^{-1}(s,q)`, `y = Φ_{t_0}(x) ∈ 𝒰 \ (H_σ∪H_s)`. By (6.4) `|w_1(y)-s| < σ`; so `ỹ(q) = Ψ^1_{s-w_1(y)}(y)` is a point of `𝒰 ∩ {w_1 = s}`, and since `x ∉ Z_v`, `y ∉ H_s`, `g_0(x) = log v_0(x)`:

    |log v(ỹ(q)) - g̃(s,q)| <= 2δ_j .

Divide `J` into the sets `J_j` of those `q` for which `ỹ(q)` lies in the `j`-th component `γ_j` of `𝒰 ∩ {w_1 = s}`. Then `osc_{J_j}g̃(s,·) <= 4δ_j + ∫_{γ_j}|∇log v|_{g^*}`, and Lemma 3(d) gives

    |g̃(s,q_2)-g̃(s,q_1)| <= Φ_1(s) := 4𝒩_1(s)δ_j + ∫_{𝒰∩{w_1=s}}|∇log v|_{g^*} + CΛ_g|{q ∈ I_q : (s,q) ∉ A_g}| .

By the coarea formula on `(𝒰,g^*)` (where `|∇w_1|_{g^*} = 1`), (6.3) and (6.5)

    ∫_{I_s}Φ_1 ds <= CNδ_j + |𝒰|_{g^*}^{1/2}( ∫_𝒰|∇log v|²_{g^*} )^{1/2} + CΛ_g ρ^{39a} <= CE_p^{1/2} + Cρ^{19a} ,

because `Nδ_j <= Cρ^{7/20-1/4}`. In the same way, with `Ψ^2, V_σ, V_s`: for almost every `q ∈ I_q` and all `(s_1,q),(s_2,q) ∈ A_g ∩ Q^*`, `|g̃(s_1,q)-g̃(s_2,q)| <= Φ_2(q)` with `∫_{I_q}Φ_2 <= CE_p^{1/2} + Cρ^{19a}`.

Let `med_Q >= med_{Q'}`. Let `A^+ = 𝐰_0(Q ∩ K_g ∩ {g_0 >= med_Q})`, `A^- = 𝐰_0(Q' ∩ K_g ∩ {g_0 <= med_{Q'}})`. Both are subsets of `A_g ∩ Q^*`, and their areas are `>= c`: the sets in `B_{r_b/2}` have area `>= r_b²/256 - Cd²ρ^{39a} >= cd²`, and `|det d𝐰_0| >= ½a_0²d^{-2}` on `K_g`. The set of `((s_1,q_1),(s_2,q_2)) ∈ A^+×A^-` with `(s_1,q_2) ∉ A_g` has measure `<= C|Q^*\A_g| <= Cρ^{39a}`. So for a set of pairs of measure `>= c` we have `(s_1,q_2) ∈ A_g` and

    0 <= med_Q - med_{Q'} <= g̃(s_1,q_1) - g̃(s_2,q_2) <= Φ_1(s_1) + Φ_2(q_2) .

Integration over these pairs proves the lemma. ∎

## B.7 Conclusion

**Step 1 (a disc on which v_0 is almost `1/ρ`).** Let `A = {x ∈ Σ_0 : ψ(x) >= 1/(2L)}`. By Lemma 5, `∫_{Σ_0\A}ψ^4 <= (1/(4L²))∫ψ² <= r_1²/(4L²)`, so `∫_Aψ^4 >= ¾r_1²/L²`, and as `ψ^4 < 4`, `|A| >= (3/16)r_1²/L²`. By Lemma 5 and Vitali's covering lemma on the sphere `Σ_0`, the set of `x` for which `sup_{0<r<1/20}|B_r(x)|^{-1}∫_{B_r(x)}|∇ψ|² > C_8L²/r_1²` has area `< |A|` if `C_8` is a large absolute constant. Fix `p_0 ∈ A` outside this set. For `r <= r_0 = r_1/L³` the mean value of `|∇ψ|` over `B_r(p_0)` is `<= CL/r_1`; adding the differences of the mean values over the discs of radius `2^{-k}r_0` (Poincaré inequality) we find that `ψ(p_0)` differs from the mean value of `ψ` on `B_{r_0}(p_0)` by at most `Cr_0L/r_1 = C/L² <= 1/(10L)`; so this mean value is `>= 2/(5L)`, and the area of `B_{r_0}(p_0) ∩ {ψ < 3/(10L)}` is at most `(C/L)|B_{r_0}| <= ½|B_{r_0}|`. Apply Lemma 3(c) to `ψ` on `B_{r_0}(p_0)` (in normal coordinates of `Σ_0` at the centre; for discs of radius `< 1/10` this changes areas and energies only by factors between `9/10` and `11/10`; the same remark applies below) with the levels `1/(4L)` and `3/(10L)`. Since `∫_{B_{r_0}}|∇ψ|² <= CL²r_0²/r_1² = C/L^4`, we get with `M_0 = 1/(16L²ρ)`, so that `{v_0 < M_0} = {ψ < 1/(4L)}`:

(7.1) `|B_{r_0}(p_0) ∩ {v_0 < M_0}| <= Ce^{-cL²}|B_{r_0}(p_0)|` .

**Step 2 (grid).** Let `x` be normal coordinates of `Σ_0` at `p_0`; for `|x| <= 4R` the metric lies between `(9/10)|dx|²` and `(11/10)|dx|²`. In this section `|·|` of a set of coordinates is the Euclidean area. Let `h_g = r_b/8`, `p_n = h_gn` for `n ∈ 𝓘 = {n ∈ Z² : |h_gn| < 2R}`, `Q_n` the closed square with centre `p_n` and side `h_g`, `m_n = med_{Q_n}` and `G_n = max(m_n, log(2M))`. The area of `Q_n` is `>= (9/10)h_g² > r_b²/128`. `#𝓘 <= C(R/r_b)² = Cρ^{-12a}`.

(7.2) *If `Q_n ⊂ {|x| < r_0}`, then `G_n >= log M_0`.* Indeed `|Q_n|/|B_{r_0}| >= c(r_b/r_0)² = cρ^{10a}L^6`, which for small `ρ` is much larger than `e^{-cL²}`; by (7.1) `v_0 >= M_0` on more than half of `Q_n` (note `M_0 > M`).

*Bad squares.* Let `T = {n ∈ 𝓘 : p_n is bad and m_n > log(2M)}`. For `n ∈ T` use Lemma 3(c) for `ψ` on `B_d(p_n)` with the levels `K^{-1/2}` and `2^{1/2}K^{-1/2}`; note `{ψ < K^{-1/2}} = {v_0 < M}` and `{ψ >= 2^{1/2}K^{-1/2}} = {v_0 >= 2M}`. The first set has area `> κd²`, because `p_n` is bad; the second one contains at least half of `Q_n ⊂ B_d(p_n)`, so its area is `>= c r_b² = c d²`. Hence `c/K <= C(∫_{B_d(p_n)}|∇ψ|²)(log(1/κ) + C)`, that is, `∫_{B_d(p_n)}|∇ψ|² >= c/(KL)`. Each point lies in at most `C(d/h_g)² = C` of these discs; so by (3.1)

(7.3) `#T <= CKL` .

*Sum of the energies.* Let `k_0` be an integer `>= 4d/h_g`, `k_0 <= C`. Divide `𝓘` into `k_0²` classes according to `n mod k_0`. If `n ≠ n'` are in the same class, then `|p_n-p_{n'}| >= 4d`, so their distance in `Σ_0` is `>= 3d`. By (5.2) and (2.2) `Σ E_{p_n} <= 28` in each class, hence

(7.4) `Σ_{n∈𝓘}E_{p_n} <= 28k_0² = C` .

**Step 3 (an `H^1`-function on a disc of radius `R`).** Divide the squares with vertices `p_n` into two triangles each, by parallel diagonals, and let `G̃` be the continuous function on `{|x| <= R}` that is affine on each triangle and has the values `G_n` at the vertices `p_n`. Call a triangle *bad* if one of its vertices belongs to `T`. On a triangle `Δ` that is not bad:
 - if its three vertices are bad points, then `m_n <= log(2M)` for all of them, so `G̃ = log(2M)` is constant on `Δ`;
 - otherwise one vertex `p_n` is a good point. The three squares belonging to the vertices of `Δ` lie in `B_{r_b/2}(p_n)` (Euclidean distances from `p_n` are `<= (3/2)2^{1/2}h_g < (3/10)r_b`). By Lemma 9 the values of `G̃` at the vertices differ by at most `CE_{p_n}^{1/2} + Cρ^{19a}`, so `∫_Δ|∇G̃|²dx <= C(E_{p_n} + ρ^{38a})`.

Since each vertex belongs to six triangles, by (7.4)

(7.5) `Σ_{Δ not bad}∫_Δ|∇G̃|²dx <= C + C#𝓘ρ^{38a} <= C_9` .

Now consider the rays `θ = const` between `|x| = r_0/2` and a radius `R' ∈ [R/2,R]`:
 - *Inner circle.* By (7.2) `G̃ >= log M_0` on `|x| = r_0/2` (`h_g ≪ r_0`).
 - *Outer circle.* If `m_n > log(2M)`, then `v_0 >= 2M` on at least half of `Q_n`. By (2.1) `|{v_0 >= 2M}| <= C(ρ)/(2M) <= Kρ/8 = ½Kr_1²`. So the number of these `n` is `<= CKr_1²/h_g²`, and the union of all triangles that have such a vertex has area `<= CKr_1²`. So there is `R' ∈ [R/2,R]` such that the set of angles `θ` for which the point `(R',θ)` lies in this union has measure `<= CKr_1²/R² = C/K`. For all other `θ`, `G̃(R',θ) = log(2M)`.
 - *Bad triangles* that meet `{|x| >= r_0/2}` are contained in discs of radius `2h_g` around points `p_n`, `n ∈ T`, `|p_n| >= r_0/4`. They are seen from 0 under an angle `<= Ch_g/r_0` each. By (7.3) the set of `θ` whose ray meets a bad triangle has measure `<= CKLr_b/r_0 = CKρ^{5a}L^4 = Cρ^{4a}L^4`.

For small `ρ` the exceptional angles have measure `< 1`. For every other `θ` the function `r -> G̃(r,θ)` is `>= log M_0` at `r = r_0/2` and equals `log(2M)` at `r = R'`, and the ray runs in triangles that are not bad. For small `ρ`

    log(M_0/(2M)) = log(K/(32L²)) = aL - log(32L²) >= ½aL,     log(2R'/r_0) <= log(2KL³) = aL + log(2L³) <= 2aL .

By Cauchy-Schwarz `∫_{r_0/2}^{R'}|∂_rG̃|²r dr >= (½aL)²/(2aL) = aL/8`. Integrate over the good angles and compare with (7.5): `aL/8·(2π-1) <= C_9`. So `L = log(1/ρ) <= C`. But `ρ <= 32ε² <= 32ε_0²`. If `ε_0` is smaller than an absolute constant, this is a contradiction. So (0.1) is impossible, and Lemma NT is proved. ∎

## B.8 Several boundary components and free topology

**Lemma NT′.** *Let `N` be a connected orientable Riemannian 3-manifold without boundary and `Ω ⊂ N` a compact connected domain with smooth boundary `S = S_1 ⊔ … ⊔ S_k`. Suppose that `R >= 0` on `Ω`, that all components of `S` have mean curvature `>= 0` with respect to the outer normal, that `S_1` is a sphere with `|S_1| <= ε_0²` (`ε_0` is the constant fixed in the proof of Lemma NT), that `D ⊂ Ω` satisfies (H3), and that*

(H4) *either `b_1(Ω) = 0`; or `S_1,…,S_k` are spheres and every closed embedded orientable stable minimal surface in `int Ω` is a union of spheres.*

*Then there is a covering `π: Ñ -> N` (the identity if `b_1(Ω) = 0`) with the following property. Let `D̃` be a component of `π^{-1}(D)`, `S̃_1` a component of `π^{-1}(S_1)`, `ρ ∈ (0,1/16)`. Then there is a locally Lipschitz function `ũ: π^{-1}(Ω) -> [0,1]` with `ũ = 0` on `D̃_{1-ρ}`, `ũ = 1` on `S̃_1` and `∫|∇ũ|² <= 1/4`. In particular `D ∩ S_1 = ∅`.*

*Proof. Step 1: `b_1(Ω) = 0`.* Let `S' = S_2 ⊔ … ⊔ S_k`. Let `u_ρ` be the harmonic function on `W_ρ` with `u_ρ = 0` on `Σ_ρ`, `u_ρ = 1` on `S_1`, `∂_υu_ρ = 0` on `S'`, and `C(ρ) = ∫_{W_ρ}|∇u_ρ|²`. We show `C(ρ) < 1/4` for all `ρ ∈ (0,1/16)`; then `ũ = u_ρ`, extended by 0 to `D_{1-ρ}`, has the required properties. The proof of Lemma NT applies with the following changes (`|S|` is replaced by `|S_1|` everywhere).
 - *Lemma 1.* In (i) the condition on `w` is `w = 1` on `S_1` and `∂_υw = 0` on `S'`; in (ii) it is `∂_υw = 0` on all of `S`. The proof is the same: `{w = 1}` is connected, the set `P` and the set `Q` are connected, and `b_1(Ω) = 0`. The level sets may now have a boundary on `S'` also in case (i); `χ(Σ_t) <= 2` holds.
 - *Lemma 2.* (1.1) has been proved with a Neumann part `P_1` whose mean curvature is `>= 0`. (1.2) remains true in this situation: Green's formula has the additional term `∫_{P_1}w∂_υφ`, and as in the proof of (1.1) it is at most `∫_ℬ t∫_{∂Σ_t}(v/φ)(κ-H_{P_1})ds dt + C_*∫_𝒜|∂Σ_t|dt`; so the right-hand side of the estimate for `∫_{P_+}φv - ∫_{P_0}φv` tends to at most `∫_0^1 t(∫_{Σ_t}K + ∫_{∂Σ_t}κ)dt = ∫_0^1 2πtχ(Σ_t)dt <= 2π`.
 - *Lemma 4.* The shell `1-ρ < |X| < 1` lies in `int D` and does not meet `S`, and `u_ρ <= 1` on `∂D`; so `u_ρ <= h` and `v_0 < 2/ρ` as before. Green's formula gives `C(ρ) = ∫_{S_1}v = ∫_{Σ_ρ}v_0`. With (1.2) we get (2.4) with `ε² = |S_1|`. Hadamard's formula (its boundary term on `S'` vanishes, as `∂_υu_ρ = 0` there) and (2.1)-(2.3) follow as before; in (1.1), `P_+ = S_1`, `P_1 = S'`.
 - *Lemma 5* is local in `D`. *Lemma 6:* `∇u` is tangent to `S'`, so `S'` is invariant under the flow of `X_u`, and the integral curves that start on `Σ_0` do not meet `S'`; for `x ∈ G`, `Φ(x,1) ∈ S_1`. A backward curve that starts on `Σ_{t_0} ∩ S'` stays in `S'` and does not reach `Σ_0`; so these points do not belong to `G^-`.
 - *Lemmas 7 and 8.* `w_i` has Neumann data on all components of `S`; (1.1) is used with `P_1 = S`. In (5.5), at `t = 1` the curve is at a point of `S_1`, where `∂_υw_i = 0` and `ν = υ`. The rest is local in `D`.
 - *Section 6.* The surface `Σ_{t_0}` may have boundary curves, all on `S'`. But `𝒰̄` does not meet them: at a point of `Σ_{t_0} ∩ S'` the vectors `∇u, ∇w_1, ∇w_2` are tangent to `S'`; so `∇^Tw_1` and `∇^Tw_2` are orthogonal to `ν` in a plane that contains `ν`, hence parallel; whereas `d⁴|∇^Tw_1∧∇^Tw_2|² >= (9/100)a_0⁴` on `𝒰̄`. So again `∂𝒰 ⊂ ∪Γ_m`, and Steps 2-5 are unchanged.
 - *Section 7* uses only functions on `Σ_0` and the facts (2.1), (2.2), (2.3) (through Lemma 5), (3.1), (5.2) and Lemma 9.

*Step 2: `b_1(Ω) > 0`.* This is the method of #5950, Lemma 4.5. The following cutting step applies to every compact connected orientable Riemannian manifold `Ω` with `R >= 0` and `b_1(Ω) > 0`, whose boundary consists of spheres with mean curvature `>= 0` and which satisfies the second alternative of (H4); it need not be a domain in `N`. Since `H_1(∂Ω;Z) = 0` and `H_2(Ω,∂Ω;Z) ≅ H^1(Ω;Z) ≠ 0`, there is a class in `H_2(Ω;Z)` whose image in `H_2(Ω,∂Ω;Z)` is not zero. It contains a cycle of least area whose support is a disjoint union of closed embedded orientable stable minimal surfaces, each of which lies in `int Ω` or is a component of `∂Ω`. (`∂Ω` is a barrier, because its mean curvature is `>= 0`. In detail, as in #5950, Lemma 4.5: for `g_n = (1+p/n)⁴g`, `p` smooth, `p = 0` and `∂_υp = 1` on `∂Ω`, the boundary has mean curvature `H_{∂Ω} + 4/n > 0`, so there is a `g_n`-least cycle in `int Ω`. Extend `g` and `p` smoothly to an open manifold that contains `Ω` (add a collar to `∂Ω`); there the supports of these cycles are closed stable minimal surfaces with bounded area, so the curvature estimates for stable surfaces hold up to `∂Ω`, and a subsequence converges to a `g`-least cycle, which consists of closed embedded minimal surfaces in `Ω`. [Added during the preparation of our submission #18133: the two maximum principles used here are those of B. White [Wh], as applied in #5950, Lemma 4.5. For `g_n` the boundary is strongly 2-convex, and a cycle of least `g_n`-area minimises area to first order, so its support does not meet `∂Ω` [Wh, Theorem 1]; and a stationary integral varifold in a manifold whose boundary is mean convex and connected either does not meet the boundary or contains all of it, with vanishing mean curvature there, and it splits into a part on the boundary and a part disjoint from it [Wh, Theorem 4], applied to each component `S_j` as in #5950, Lemma 4.5.] If one of them, `T`, touches `S_j`, then near the point `T` lies at a distance `f >= 0` inside `S_j`, and `Δf + b·∇f + cf = -H_{S_j} <= 0`, `f = 0` at one point; so `f ≡ 0` and `T = S_j` by the strong maximum principle.) At least one component `T_1` is not homologous to zero relative to `∂Ω`; so `T_1 ⊂ int Ω`, and `T_1` does not separate `Ω`. By (H4) `T_1` is a sphere. Cutting `Ω` along `T_1` gives a compact connected manifold whose boundary consists of spheres with mean curvature `>= 0`, whose first Betti number is `b_1(Ω) - 1` (Mayer-Vietoris), and which satisfies the second alternative of (H4). After `l = b_1(Ω)` steps we have disjoint minimal spheres `T_1,…,T_l ⊂ int Ω` such that `Ω` cut along them is a connected manifold `P` with `b_1(P) = 0`.
Cut `N` along `T_1,…,T_l`. The result `N_c ⊃ P` is connected; its boundary consists of two copies `T_j^±` of each `T_j`. Let `𝔽` be the free group with the generators `e_1,…,e_l`, and let `Ñ` be the quotient of `𝔽 × N_c` in which `(w,x) ∈ {w}×T_j^+` is identified with `(we_j,x) ∈ {we_j}×T_j^-`. The projection `π: Ñ -> N` is a connected covering, and `π^{-1}(Ω)` is the quotient of `𝔽 × P`. Let `K_n` be the image of `{w : word length <= n} × P`. It is compact and connected, `K_n ⊂ K_{n+1}`, every compact subset of `π^{-1}(Ω)` lies in the interior of some `K_n` relative to `π^{-1}(Ω)`, and `b_1(K_n) = 0`: `K_n` is obtained by gluing copies of `P` one after the other along one sphere each. The boundary of `K_n` consists of copies of the `S_j` and of the `T_j`, all with mean curvature `>= 0`.
`D` and `S_1` are simply connected, so `π` maps `D̃` and `S̃_1` isometrically onto `D` and `S_1`. For large `n`, `D̃` lies in the interior of `K_n` relative to `π^{-1}(Ω)`, and `S̃_1 ⊂ ∂K_n`. Step 1 for the domain `K_n ⊂ Ñ` gives functions `u^{(n)}` on `K_n` with values in `[0,1]`, `u^{(n)} = 0` on `D̃_{1-ρ}`, `u^{(n)} = 1` on `S̃_1`, and energy `< 1/4`. By the elliptic estimates, up to the boundary, a subsequence converges locally uniformly to a function `ũ` with the required properties.

*The last statement.* Suppose `q ∈ D ∩ S_1`. Choose `D̃` and `q̃ ∈ D̃` with `π(q̃) = q`, and let `S̃_1` be the component of `π^{-1}(S_1)` that contains `q̃`. Near `q̃` no other component of the boundary of `π^{-1}(Ω)` is present, and the computation in Section 0 gives `∫|∇ũ|² -> ∞` as `ρ -> 0`, a contradiction. ∎

## B.9 Where the hypotheses are used (Lemma NT)

- `b_1(Ω) = 0` and `S` connected: Lemma 1. (In Lemma NT′ only `S_1` has to be connected, and `H >= 0` is used on all components.)
- `R >= 0`, `H_S >= 0`: Lemma 2 (for `u`: (1.2) and the boundary term on `S`; for `w_i`: the Neumann boundary `P_1 = S`).
- `|S| <= ε_0²`: only (2.4), which makes `ρ` small.
- Flatness of `D`: upper bound of `v_0` (Lemma 4), Lemma 5, and the coordinates (0.2) up to depth `d ≪ 1` below `Σ_ρ`; the sources of `w_1, w_2` and `B_{3,1}` lie at depth `≈ δ_0d`.
- The layer `0 < z < ρ` is the only part of `W` near `Σ_0` that is known to be flat; above it nothing is known about `(Ω,g)` except `R >= 0`.

---

# Part C. Proof of Theorem Q

Notation as in Part A, Section 0: `F: B̄ -> R^3` smooth immersion, `b = F^*δ`, `(γ,H)` the data of `F` on `∂B`, exteriors, conditions (S), (U), the numbers `r`, `N_r`, `h_r(F)`.

## C.1 Statement

**Theorem Q.** *Let `F_0: B̄ -> R^3` be a smooth immersion that is injective on the open ball, and suppose that the contact set `Z_0 = {p ∈ ∂B : F_0(p) = F_0(q) for some q ≠ p}` is finite and not empty. Let `F_d`, `0 < d <= d_0`, be smooth immersions with `|F_d - F_0|_{C^3(B̄)} <= C_1 d`. Then there are `d_1 > 0` and `C_2` such that for `0 < d < d_1` the data of `F_d` have an exterior `(M,g_d)` with*

    M ≅ R^3 \ B ,     m_ADM(g_d) <= C_2 d² ,

*in which there is no closed immersed minimal surface at all. In particular `(M,g_d)` satisfies (S) and (U).*

There is no hypothesis on the sign of `H`.

*Credit.* [Added during the preparation of our submission #18133.] The construction in C.2 follows the proof of Theorem 1 of the accepted Physics Commons issue #16152 (its §3 and §§4.1-4.3): a locally rigid separation of the sheets with fixed support; the first-order moments vanish, so that the mass is `O(t²)` (its (8)-(9)); the supported right inverse of the double divergence of [MOT]; and the `|x|²` test for closed minimal surfaces (its §4.3). Here it is applied to `C³`-perturbations `F_d` that overlap. `F_0` satisfies condition (1) of #16152 with `A = 0` and `c = -A_1n_i` near `p_i` (Step 1).

**Corollary (two-sided bound).** *Suppose in addition that `h_r(F_d) >= c_1 d` for small `d`, with a fixed `r` and some `c_1 > 0`. Let `m(d)` be the infimum of the mass over the exteriors of the data of `F_d` that satisfy (S), or over those that satisfy (U). Then `c_2 d² <= m(d) <= C_2 d²` for small `d`, with `c_2 > 0`.*

*Proof.* The upper bound is Theorem Q. For small `d` the normal exponential map of `F_d^*δ` is a diffeomorphism on `∂B × [0,r]` for a fixed small `r`, and `N_r(F_d)` is bounded, because `F_d -> F_0` in `C^2`; so the lower bound is Theorem P. (`h_r(F_d) -> 0`, because `F_0` is injective on the open ball; so for small `d` it does not depend on the choice of `r`.) ∎

**Example (bent tube, `H > 0`).** *The body.* Let `0 < 2a < ϱ`. Consider an arc of a circle of radius `ϱ`, whose axis is the line `𝔞`, and continue it at both ends by congruent short plane curves whose curvature decreases smoothly from `1/ϱ` to `0` and which are straight at the end. Let `T` be the tube of radius `a` about this curve, closed at the ends by two congruent caps: surfaces of revolution about the straight end pieces, whose profile curve has positive curvature beyond the junction. The arc is chosen so that `T` is symmetric with respect to a plane `Π ⊃ 𝔞` that lies between the two ends, and so that the tangents of the end pieces make an angle `< π/2` with the normal of `Π`. `T` is the image of a ball under an immersion.
*Curvature.* The tube has the principal curvatures `1/a` and `κ cos θ/(1 + aκ cos θ) >= -1/(ϱ-a) > -1/a` (`0 <= κ <= 1/ϱ` the curvature of the centre line), and the caps are convex; so `H > 0` everywhere.
*The contact.* Let `n_Π` be the normal of `Π` that points from one end, `T_1`, to the other one, `T_2`. On the curved and straight end pieces of the tube the normal of `∂T` is orthogonal to the tangent of the centre line, so it is never `n_Π`; the normals of the cap of `T_1` cover the open hemisphere around the tangent of the centre line exactly once. So there is exactly one point of `∂T_1` with the outward normal `n_Π`. Now let the length `L` of the circular arc vary: if `L` grows by `d`, the ends are rotated about `𝔞` by the angle `d/(2ϱ)` towards `Π`. Let `L_0` be the length for which the ends touch `Π`. The two halves of the body lie on different sides of `Π`, apart from the middle cross-section of the tube and the contact; so the ends touch `Π`, and each other, in exactly one point `y`, and there is no other contact. This gives `F_0`. Let `F_d(x)` be the point `F_0(x)` rotated about `𝔞` by the angle `dα(x)/(2ϱ)`, where `α` is a smooth function on `B̄` that is `±1` on the preimages of the two ends and depends only on the position along the arc between them. So `F_d` is smooth in `(d,x)`, and its image is the tube with `L = L_0 + d`.
*The depth.* The centre line of an end runs outside the circle; so the distance `|y|_*` of `y` from `𝔞` is `>= ϱ-a >= ϱ/2`. Near `y` the surface of each cap has moved by `|y|_*d/(2ϱ) + O(d²) >= d/4 - O(d²)` in the direction of its outward normal at `y`. So `y` is the image of two different points of the ball whose distances from `∂B` are `>= d/5` for small `d`; hence `h_r(F_d) >= d/5`, and

    c d² <= m(d) <= C d²       for small `d`.

This is the class "bent tube whose rounded ends overlap". The same holds for two sheets that touch in one point and are pushed into each other by `d`: `F_d = F_0 + dχn`, where `p_1, p_2` are the two preimages of the contact point, `n` is the outward normal at `p_1`, `χ = 1` near `p_1` and `χ = 0` near `p_2`.

## C.2 Proof of Theorem Q

`C`, `c` are positive constants that do not depend on `d`; "small `d`" means `0 < d < d_1` with a suitable `d_1`, which may become smaller from step to step.

**Step 0: the contact set and the complement.** Write `K_0 = F_0(B̄)`. Interior points are not mapped to `F_0(∂B)`: if `F_0(x) = F_0(q)`, `x ∈ B`, `q ∈ ∂B`, then points of `B` near `q` have the same images as points near `x`. So `F_0^{-1}(F_0(x)) = {x}` for all `x ∈ B̄ \ Z_0`. Let `Z_0 = {p_1,…,p_k}` and let `n_i` be the outward unit normal of `F_0` at `p_i`. If `F_0(p_i) = F_0(p_j) = y`, `i ≠ j`, then the images of small one-sided neighbourhoods of `p_i` and `p_j` have disjoint interiors, so `n_j = -n_i`, and for the same reason `y` has no third preimage. So `Z_0` consists of pairs. In coordinates `(ξ,z)` at `y` with the `z`-axis in the direction of `n_i`, the images of small neighbourhoods of `p_i` and of `p_j` in `B̄` are, near `y`,

    {z <= w_1(ξ)}  and  {z >= w_2(ξ)},     w_1 <= w_2 smooth,  |∇w_1| <= 1 .

*`R^3 \ K_0` is connected.* `∂B \ Z_0` is connected, and the component of `R^3 \ K_0` that lies on the outer side of `F_0(p)` is locally constant in `p ∈ ∂B \ Z_0`. Every component of `R^3 \ K_0` has boundary points in `F_0(∂B \ Z_0)` (a nonempty open set in `R^3` whose boundary is contained in the finite set `F_0(Z_0)` is the complement of a finite set, which is impossible here because `K_0` has interior points). So there is only one.

**Step 1: an embedding near `F_d`.** Let `χ_i ∈ C^∞(B̄)`, `0 <= χ_i <= 1`, be functions with disjoint supports contained in small neighbourhoods of the `p_i`, `χ_i = 1` in a neighbourhood `𝒪_i` of `p_i`, and `χ_i(x) = χ_i(x/|x|)` for `|x|` near 1. Put

    X = -Σ_i χ_i n_i : B̄ -> R^3,      G_d = F_d + A_1 d X,      A_1 = 2C_1 + 1.

*For small `d`, `G_d: B̄ -> R^3` is an embedding.* `G_d -> F_0` in `C^1`, so `G_d` is an immersion and is injective on all balls of a fixed small radius. If the claim is false, there are `d -> 0` and `x ≠ x'` with `G_d(x) = G_d(x')`; for a subsequence `x -> x_∞`, `x' -> x'_∞`, `x_∞ ≠ x'_∞`, `F_0(x_∞) = F_0(x'_∞)`. So, for some pair, `x_∞ = p_i`, `x'_∞ = p_j`, and finally `X(x) = -n_i`, `X(x') = -n_j = n_i`. Hence

    F_0(x) - F_0(x') = 2A_1 d n_i + e,   |e| <= 2C_1 d .

Write `F_0(x) = (ξ,z)`, `F_0(x') = (ξ',z')` in the coordinates of Step 0. Then `|ξ-ξ'| <= 2C_1d` and `z - z' >= (2A_1-2C_1)d`, but also `z - z' <= w_1(ξ) - w_2(ξ') <= w_1(ξ) - w_1(ξ') <= 2C_1d`. So `A_1 <= 2C_1`, a contradiction.

Write `K_d = G_d(B̄)`. *`R^3 \ int K_d ≅ R^3 \ B`.* `G_d` extends to an embedding of a slightly larger ball. So for `0 < ρ <= 1` the sets `G_d({|x| <= ρ})` are moved into each other by the flow of a vector field with compact support, and `R^3 \ int K_d ≅ R^3 \ int G_d({|x| <= ρ})`. For small `ρ` the set `G_d({|x| <= ρ})` is star-shaped with respect to `G_d(0)`, with a smooth boundary that is transversal to the rays; so the complement of its interior is diffeomorphic to `R^3 \ B`.

**Step 2: a metric that is right on `K_d`.** We look for a metric on `R^3` that equals `(G_d^{-1})^*F_d^*δ` on `K_d`. Extend `F_d` to `B_{1+ε} = {|x| < 1+ε}` by a linear extension operator, so that the `C^3` bound remains true (with another constant `C_1`; `A_1` is not changed), where `ε` is so small that the extended `F_0` is an immersion on the closure of `B_{1+ε}`; extend `χ_i` by `χ_i(x) = χ_i(x/|x|)`, `X` by the same formula as before, and `G_d = F_d + A_1dX`. Let `𝒯_i = supp dχ_i ∩ B̄`. It is compact and contains no point of `Z_0`.

*There are neighbourhoods `𝒰_i` of `𝒯_i` in `B_{1+ε}`, with disjoint closures and `𝒰_i ∩ supp χ_j = ∅` for `j ≠ i`, such that for small `d >= 0` (with `G_0 = F_0`):*

(2.1) *if `x ∈ 𝒰̄_i`, `x' ∈ B̄ ∪ ∪_j𝒰̄_j` and `G_d(x) = G_d(x')`, then `x = x'`.*

Otherwise, for neighbourhoods that shrink to the `𝒯_i` and `d -> 0`, there are `x` in the closure of the neighbourhood of `𝒯_i` and `x' ≠ x`, either in the closure of the neighbourhood of some `𝒯_j`, or in `B̄`, with `G_d(x) = G_d(x')`. In the limit `F_0(x_∞) = F_0(x'_∞)` with `x_∞ ∈ 𝒯_i`, `x'_∞ ∈ B̄`. As `x_∞ ∉ Z_0`, `x'_∞ = x_∞`; this contradicts the injectivity of `G_d` on small balls.
So `G_d^{-1}` is well defined on `K_d ∪ ∪_iG_d(𝒰_i)`.

Let `ζ_i ∈ C_c^∞(𝒰_i)`, `0 <= ζ_i <= 1`, `ζ_i = 1` in a neighbourhood of `𝒯_i`. On `G_d(𝒰_i)` let `Ψ_d = F_d∘G_d^{-1} = id - A_1d X∘G_d^{-1}`, and define on `R^3`

    k_d = Σ_i (ζ_i∘G_d^{-1}) (Ψ_d^*δ - δ)   on ∪G_d(𝒰_i),     k_d = 0 elsewhere,      g'_d = δ + k_d .

Since `X` is constant where `dχ_i = 0` (locally), `Ψ_d^*δ - δ` vanishes outside `G_d(supp dχ_i)`. Hence:
 - `g'_d = (G_d^{-1})^*F_d^*δ` on `K_d`. (At points of `K_d` that do not belong to `∪G_d(𝒯_i)` both sides are `δ`; at points of `G_d(𝒯_i)`, `ζ_i = 1`.)
 - `g'_d` is flat outside `∪_iG_d(Q_i)`, where `Q_i` is the intersection of `supp dχ_i` and the closure of `{0 < ζ_i < 1}`. `Q_i` is a compact subset of `𝒰_i`, and `Q_i ∩ B̄ = ∅`, since `supp dχ_i ∩ B̄ = 𝒯_i` and `ζ_i = 1` near `𝒯_i`.
 - `k_d = d k^{(1)}_d + O(d²)` in `C²`, where `k^{(1)}_d = -A_1Σ_i(ζ_i∘G_d^{-1})L_{X∘G_d^{-1}}δ`; and `|k^{(1)}_d - k^{(1)}_0|_{C²} <= Cd`, because `G_d^{-1} - F_0^{-1} = O(d)` in `C^3`.

With `L(k) = ∂_i∂_jk_ij - Δ tr k`, the linearisation of the scalar curvature at `δ`, we get `R(g'_d) = d f_d + O(d²)`, `f_d = L(k^{(1)}_d)`, and `|f_d - f_0| <= Cd`. Both `f_d` and `R(g'_d)` are supported in `∪G_d(Q_i)`. `f_0` is smooth, and for every affine function `ℓ` on `R^3`

    ∫ ℓ f_0 dx = ∫ <k^{(1)}_0, ∇²ℓ - (Δℓ)δ> dx = 0 .

**Step 3: removing the first order term.**

**Lemma Q1.** *Let `𝒱 ⊂ R^3` be a connected union of finitely many open balls. For every `f ∈ C_c^∞(𝒱)` with `∫ℓf = 0` for all affine `ℓ` there is a symmetric tensor field `s ∈ C_c^∞(𝒱)` with `L(s) = f`.*

*Proof.* By [MOT, Lemmas 2.2 and 2.3 and the proof of Lemma 2.2] there is a symmetric tensor field `S ∈ C_c^∞(𝒱)` with `∂_i∂_jS_ij = f`. (Lemma 2.3 gives `S` for an open set that is star-shaped with respect to a ball. Lemma 2.2 is stated for an annulus, but its proof shows: if two open sets have a common point and the statement is true for both of them, then it is true for their union.) Put `s = S - ½(tr S)δ`. Then `L(s) = f - ½Δtr S + ½Δtr S = f`. ∎

`∪F_0(Q_i)` is a compact subset of the connected open set `R^3 \ K_0` (Step 2 with `d = 0`: `F_0(Q_i) ∩ F_0(B̄) = ∅`). So there is a connected union `𝒱` of finitely many open balls with `∪F_0(Q_i) ⊂ 𝒱`, `𝒱̄ ∩ K_0 = ∅` (cover the set and finitely many paths that connect its points). For small `d` also `∪G_d(Q_i) ⊂ 𝒱` and `𝒱̄ ∩ K_d = ∅`. Let `s_0 ∈ C_c^∞(𝒱)` be a tensor as in Lemma Q1 for `f = f_0`; it does not depend on `d`. Put

    g''_d = δ + k_d - d s_0 .

Then `g''_d = g'_d` outside `𝒱`, in particular on `K_d`; `R(g''_d) = 0` outside `𝒱`; and `|R(g''_d)| <= C_3d²` in `𝒱`, because `R(g''_d) = dL(k^{(1)}_d - s_0) + O(d²) = d(f_d - f_0) + O(d²)`.

**Step 4: nonnegative scalar curvature.** Let `𝒦` be a compact neighbourhood of `K_0` with smooth boundary, `𝒦 ∩ 𝒱̄ = ∅`, such that `R^3 \ 𝒦` is connected. (Take a small smooth neighbourhood of `K_0` that does not meet `𝒱̄` and a path from `𝒱` to infinity in `R^3 \ K_0`, and add the bounded components of its complement.) For small `d`, `K_d ⊂ int 𝒦`. Let `𝒮 = ∪_iF_0(supp ζ_i)`; for small `d` the metric `g''_d` equals `δ` outside `𝒱` and a given neighbourhood of `𝒮`. Let `q_0 >= 0` be a smooth function with compact support on `R^3 \ int 𝒦` which is 1 on `𝒱̄` and in a neighbourhood of `𝒮 \ int 𝒦`. Let `ξ` be the bounded solution of

    Δξ = κq_0  on R^3 \ 𝒦,    ξ = 0 on ∂𝒦,    ξ -> 1 at infinity.

For `κ = 0`, `ξ > 0` and the derivative of `ξ` at `∂𝒦` in the direction of the normal that points out of `𝒦` is positive. So this is also true for a small `κ > 0`, which we fix. Let `ξ_1 = min_{𝒱̄} ξ > 0`, and let `ϑ: R -> R` be smooth, convex, nondecreasing, `ϑ = 0` on `(-∞,ξ_1/3]`, `ϑ' > 0` on `[ξ_1/2,∞)`. Then `v = ϑ(ξ)`, extended by 0 to `𝒦`, is smooth on `R^3`, vanishes in a neighbourhood of `𝒦`, and

    Δ_{g''_d}v = ϑ'(ξ)Δ_{g''_d}ξ + ϑ''(ξ)|∇ξ|² >= 0 ,     Δ_{g''_d}v >= c_5 > 0 on 𝒱̄ :

on the supports of `k_d` and `s_0`, as far as `ξ` is defined there, we have `q_0 = 1` and `Δ_{g''_d}ξ >= κ - Cd > 0`; elsewhere `g''_d = δ` near the point and `Δξ = κq_0 >= 0`. Put

    φ_d = 1 - A_2d²v,   A_2 = C_3/(4c_5),     g_d = φ_d⁴g''_d .

For small `d`, `½ <= φ_d <= 1` and `R(g_d) = φ_d^{-5}(8A_2d²Δ_{g''_d}v + R(g''_d)φ_d) >= 0`: on `𝒱̄` the bracket is `>= 2C_3d² - C_3d²`, and elsewhere both terms are `>= 0`.

**Step 5: conclusion.** `φ_d = 1` near `K_d`. So `G_d` is an isometry from `(B̄,F_d^*δ)` onto `(K_d,g_d)`. Let `M = R^3 \ int K_d` with the metric `g_d`. `g_d` is smooth on `R^3`; so the induced metric and the mean curvature of `∂M` in `(M,g_d)` are, under `G_d`, exactly the data of `F_d`. By Step 1, `M ≅ R^3 \ B`.

*Mass.* For large `|x|`, `g_d = φ_d⁴δ`, `ξ` is harmonic, `ξ = 1 - a/|x| + O(|x|^{-2})` with a constant `a` and corresponding derivatives. So `φ_d = φ_∞ + A_2d²ϑ'(1)a/|x| + O(d²|x|^{-2})`, `φ_∞ = 1 - A_2d²ϑ(1)`. After the change of coordinates `x -> φ_∞²x` this is an AF metric with `R = O(|x|^{-4})`, so `R ∈ L^1`, and the mass `2A_2d²ϑ'(1)aφ_∞ <= C_2d²`.

*No closed minimal surfaces.* `g_d - δ` is `O(d)` in `C^1` on every bounded set, and for large `|x|` `g_d = φ_d⁴δ` with `|dφ_d| <= Cd²|x|^{-2}`. So the Christoffel symbols satisfy `|Γ||x| <= Cd` on `R^3`, and the Hessian of `|x|²` for `g_d` is `>= (2 - Cd)δ > 0`. If `Σ` is a closed immersed minimal surface in `(R^3,g_d)`, then `Δ_Σ|x|²`, the trace of this Hessian on `TΣ`, is positive on `Σ`; but its integral over `Σ` is 0. So there is none, and `(M,g_d)` satisfies (S) and (U). ∎

*Remark.* The last argument also covers closed immersed minimal surfaces of `(M,g_d)` that touch `∂M`, since `g_d` is smooth on all of `R^3`.

---

# Part D. Theorem N under the pinching condition

Reading: (S). Of the no-horizon condition only (E) of Theorem P is used: *`M` is orientable, and no finite union of disjoint embedded stable minimal spheres in the interior of `M` encloses `∂M`*. (S) implies (E), and (U) implies (E) if `M` is orientable. So Theorem N holds for every orientable exterior with (E). (Exteriors with (U) that are not orientable are treated in Part G, for the stronger Theorems N⁺ and N⁺⁺.)

## D.0 Statement

### D.0.1 Notation
As in Part A: `B` is the open unit ball, `F: B̄ -> R^3` a smooth immersion, `b = F^*δ`, `Σ = ∂B = ∂M`, `γ` and `H` the metric and the mean curvature that `b` induces on `Σ` (outer normal `n`), `A_F` its second fundamental form, `A_F(X,Y) = b(∇_Xn,Y)`, `H = tr A_F`. `(M,g)` is an exterior of `(γ,H)`, `N = B̄ ∪ M`, `ν` the unit normal of `Σ` that points into `M`, `A_M(X,Y) = g(∇_Xν,Y)`, and

    S = A_M - A_F ,        tr_γ S = 0 .

An exterior is *static vacuum* if there is a smooth `u > 0` on `M` (up to the boundary), `u -> 1` at infinity, with

(0.1)  `∇²u = u Ric_g`,  `Δ_g u = 0`   (so `R_g = 0`).

`u_ν` is the normal derivative of `u` on `Σ`; `∇`, `Δ_Σ`, `div` without index on `Σ` belong to `γ`.

### D.0.2 Hypotheses on F_0
`F_0: B̄ -> R^3` is a smooth immersion, injective on the open ball `B` but not on `B̄`, with

(H1) `H > 0` on `Σ`;
(H2) the contact set `{y ∈ R^3 : #(F_0^{-1}(y) ∩ Σ) >= 2}` is finite: `y_1,…,y_k`, and `F_0^{-1}(y_i) = {p_i^+,p_i^-}`;
(H3) at each `p_i^±` both principal curvatures `κ_1 <= κ_2` of `A_{F_0}` satisfy `0 < κ_1`, `κ_2 < 3κ_1`.

(At a contact point the two sheets have opposite outer normals, because `F_0` is injective on `B`. (H3) holds for example if the sheets are round caps near `y_i`. Condition `κ_2 < 3κ_1` is the same as `H > 2(κ_2 - κ_1)`.)

**Theorem N.** *Let `F_0` satisfy (H1)-(H3) and let `Λ > 0`. There are `m_0 > 0` and a neighbourhood `𝒱` of `F_0` in `C^∞(B̄,R^3)` such that the following holds for all `F ∈ 𝒱`: every static vacuum exterior `(M,g,u)` of `F` with (S), `|A_M| <= Λ` on `∂M`, and `m_ADM(g) <= m_0` is flat, `u = 1`. If `F` is not injective, there is no such exterior at all.*

**Corollary N.** *Let `F_d`, `0 < d < d_0`, be a family as in Theorem Q whose limit `F_0` satisfies (H1)-(H3), with `F_d -> F_0` in `C^∞` and `h_r(F_d) >= c_1d`. Then `m_S(F_d)`, the infimum of the mass over all (S)-exteriors, is positive for small `d`, `cd² <= m_S(F_d) <= Cd²`; and for every `Λ` there is `d_Λ > 0` such that for `0 < d < d_Λ` no static vacuum (S)-exterior of `F_d` with `|A_M| <= Λ` on `∂M` attains it.*

So if for a sequence `d -> 0` the infimum is attained by static vacuum exteriors `(M_d,g_d,u_d)`, then `max_{∂M_d}|A_{M_d}| -> ∞`: the second fundamental form of the boundary in the exterior is unbounded.

*The hypothesis is weaker than a bound for the curvature.* If `|Rm_g| <= Λ` at the points of `∂M`, then `|div S| = |Ric(ν,·)^T| <= CΛ` (Lemma 1), and since `div` is elliptic and injective on trace-free symmetric 2-tensors on a 2-sphere, `|S| <= CΛ` with a constant that depends only on a `C^{1,α}` bound for `γ`. So `|A_M| <= C(Λ+1)`.

*Example.* The bent tube of Theorem Q with end caps that are exactly round near the contact point: a cap is a piece of a round sphere for polar angles `<= θ_1` (measured from the end tangent of the tube) and is joined smoothly to the tube beyond `θ_1`, where `θ_1` is larger than the angle between the end tangent and the normal of the plane of symmetry. Then `κ_1 = κ_2` at `p_1^±`, and (H1)-(H3) hold. The script `code/check_theoremN_example_caps.py` constructs such a tube (radius 1, distance 2.5 of the centre line of the tube from the centre of curvature, cap radius 0.986, round up to 60°, contact at the polar angle 39.2°, `H >= 1/3` on the tube and `H >= 1` on the caps).

*What the hypothesis covers and what it excludes.* If `e` is a constant vector, then `div( uS(e^T) - u_νe^T + <e,n>∇u ) = ½u|S|²<e,n>` on `Σ` (from (1.1), (1.2)). So an exterior of `F_d` that is bent by an amount of order `d` needs a contact force of order `d` near `p_1^±`, that is `∫u|S|² ~ d`. On the overlap disc, whose area is of order `d`, this means `|S| ~ 1`; then `|Ric(ν,·)| = |div S| ~ d^{-1/2}`. This regime (bounded `A_M`, unbounded curvature) is covered by Theorem N: the cancellation of the two sheets in Section 6 removes the cubic term, and then (H3) in Step 4 and Step 5 of Section 5 exclude it. Not covered are exteriors with `max|A_M| -> ∞`, where the force is concentrated on a set of area `o(d)`.

## D.1 Exact identities on Σ

Let `(M,g,u)` be a static vacuum exterior of `F`, `w = u - 1`, and

    𝒦 = ½|S|² + <S,A_F> .

**Lemma 1.** *On `Σ`:*

(1.1) `div(uS) = d(u_ν) - A_F(∇u,·)` ,
(1.2) `Δ_Σ u + H u_ν = u𝒦` ,
(1.3) `Ric(ν,ν) = -𝒦`,  `u Ric(ν,X) = d(u_ν)(X) - A_M(∇u,X)` *for `X` tangent to `Σ`.*

*If `H > 0`:*

(1.4) `∫_M |∇w|² + ∫_Σ |∇w|²/H = ½∫_Σ w² Δ_Σ(1/H) - ∫_Σ wu𝒦/H .`

*For every Lipschitz function `χ` on `M` that is constant near infinity:*

(1.5) `∫_M χu|Ric|² + ∫_Σ χHu_ν²/u = ∫_Σ χ{ 2u_ν 𝒦 - u_ν|∇u|²/u² + A_M(∇u,∇u)/u } + ∫_Σ u_ν<∇χ,∇u>/u - ∫_M Ric(∇u,∇χ) .`

*Proof.* Codazzi's equation in `(M,g)` and in `(B̄,b)`: `div A_M - dH = Ric(ν,·)`, `div A_F - dH = 0`. So `div S = Ric(ν,·)`. For tangent `X`, `∇²u(ν,X) = X(u_ν) - A_M(∇u,X)`. With (0.1) this is the second equation (1.3), and `div(uS) = u div S + S(∇u,·) = d(u_ν) - A_M(∇u,·) + S(∇u,·)`, which is (1.1). Gauss' equation: `R_g = 0 = 2Ric(ν,ν) + 2K - H² + |A_M|²`, and the same for `b` with `Ric = 0`; so `Ric(ν,ν) = -½(|A_M|² - |A_F|²) = -𝒦`. Finally `0 = Δ_gu = Δ_Σu + Hu_ν + ∇²u(ν,ν)` and `∇²u(ν,ν) = -u𝒦`; this is (1.2).

(1.4): Multiply (1.2) by `w/H` and integrate over `Σ`:
`∫wu_ν = ∫wu𝒦/H - ∫(w/H)Δ_Σw = ∫wu𝒦/H + ∫|∇w|²/H - ½∫w²Δ_Σ(1/H)`. As `w` is harmonic, `w = O(|x|^{-1})`, `|∇w| = O(|x|^{-2})`, we have `∫_M|∇w|² = -∫_Σ wu_ν`.

(1.5): `X = Ric(∇u,·)` satisfies `div X = <Ric,∇²u> = u|Ric|²`, because `div Ric = ½dR = 0`; and `|X| = O(|x|^{-5})`. So `∫_Mχu|Ric|² = -∫_Σχ<X,ν> - ∫_M<X,∇χ>`. By (1.3) `<X,ν> = -𝒦u_ν + u^{-1}(<∇u_ν,∇u> - A_M(∇u,∇u))`, and by (1.2)

    -∫_Σχu^{-1}<∇u_ν,∇u> = ∫_Σu_ν div(χu^{-1}∇u) = ∫_Σχu_ν( -Hu_ν/u + 𝒦 - |∇u|²/u² ) + ∫_Σu_ν<∇χ,∇u>/u . ∎

## D.2 Almost parallel fields

In this section `F_j -> F_0` in `C^∞(B̄)`, `F_0` as in 0.2, and `(M_j,g_j)` is an exterior of `F_j` with (S) (static or not) and `m_j = m_ADM(g_j) -> 0`. We write `N_j = B̄ ∪ M_j`, `ḡ_j = F_j^*δ` on `B̄`, `ḡ_j = g_j` on `M_j`. There is a common collar radius `r > 0` for all `F_j`, `j` large (Part A, Section 0). `C` denotes constants that do not depend on `j`.

**2.1. Choice of the smoothing.** Let `ĝ_j = ĝ_{δ_j}` be the metric of Lemma 1 of Part A for a number `δ_j > 0`, and `m̂_j = m_ADM(ĝ_j)`. We take `δ_j` so small that the following holds (each condition is true for all small `δ`, with `j` fixed; `μ_j -> 0` is a given sequence of positive numbers, which we may choose as small as we like depending on `(M_j,g_j)`):
(a) `m̂_j <= m_j + μ_j`, `|ĝ_j - ḡ_j| <= μ_j`;
(b) `∫_A|Γ(ĝ_j) - Γ(ḡ_j)|² <= μ_j²(1 + vol(A))` for every measurable `A ⊂ N_j` of finite volume (difference of the Levi-Civita connections; by Lemma 1(b) of Part A it is bounded in the layer `|t| < C_0δ_j`, and `O(δ_j)` outside);
(c) the conclusion of Lemma 2 of Part A holds for `ĝ_j` and one fixed point `x_0 ∈ B^r`.

If `m_j > 0` we take `μ_j <= m_j²`. (If `m_j = 0`, then by Theorem 1 `F_j` is injective on `B̄` and `M_j` is isometric to `R^3 \ F_j(B)`; this case is not needed.) `m̂_j > 0`: otherwise `ĝ_j` is flat, `N_j` is isometric to `R^3` for every small `δ`, and letting `δ -> 0` we get `m_j = 0`.

**2.2. The harmonic map.** Let `ℓ = ℓ_j: N_ext -> R^3` be the harmonic map of Section 3.1 of Part A for `ĝ_j` (Neumann condition on `∂N_ext`, asymptotic to the coordinates), so

(2.1) `∫_{N_ext}|∇²ℓ_a|²/|∇ℓ_a| <= 16π m̂_j`,  `a = 1,2,3`.

Put `P_{ac} = <∇ℓ_a,∇ℓ_c> - δ_{ac}`, `f = |P|` (Euclidean norm of the matrix `P`). `f -> 0` at infinity. For `0 < τ <= 0.3` let `G_τ` be the component of `{f < τ}` that contains the end. On `G_{0.3}` the differential `dℓ` is invertible, `0.7 <= |dℓ(X)|²/|X|² <= 1.3`, and

(2.2) `∫_{G_{0.3}}|∇f|² <= C∫_{G_{0.3}}Σ_a|∇²ℓ_a|² <= C m̂_j` .

`Ḡ_τ` does not meet `∂N_ext`, because there `dℓ` is not invertible. `∂G_τ ⊂ {f = τ}` is compact, and for almost all `τ` it is a smooth surface; let `a(τ)` be its area. Let `h_τ(y) = #( G_τ ∩ ℓ^{-1}(y) )`.

**Lemma 2.** *For every `t ∈ (0,0.2]` there is a constant `C_t` (depending only on `t`) with*

(2.3) `vol(G_{0.2} \ G_t) <= C_t m̂_j³` ,  `∫_{R^3}|h_t - 1| dy <= C_t m̂_j³` ,

*and `a(τ) <= C_t m̂_j²` for some `τ ∈ (t/2,t)`. Moreover every set `A ⊂ G_{0.2}` with compact closure in `G_{0.3}` and finite perimeter satisfies `vol(A)^{2/3} <= C|∂A|`. So (all norms with respect to `ĝ_j`)*

(2.4) `‖q‖_{L^6} <= C‖∇q‖_{L^2}` *for every Lipschitz function `q` on `N_j` with `q = 0` outside `G_{0.2}` and `q -> 0`, `|q| = O(|x|^{-1})`, `|∇q| = O(|x|^{-2})` at infinity.*

*Proof.* Let `τ <= 0.3` be a regular value. `ℓ` is proper on `Ḡ_τ` (it is asymptotic to the coordinates) and a local diffeomorphism. So `h_τ` is finite and locally constant on `R^3 \ ℓ(∂G_τ)`, and `h_τ = 1` outside a compact set, because `ℓ` is a diffeomorphism from a neighbourhood of infinity onto a neighbourhood of infinity and maps the rest to a bounded set. `h_τ` is a function of bounded variation with `|Dh_τ|(R^3) <= Ca(τ)`. By the Sobolev inequality in `BV(R^3)` and because `h_τ` has integer values,

(2.5) `∫|h_τ - 1| <= ∫|h_τ - 1|^{3/2} <= C a(τ)^{3/2}` .

So for `τ_1 < τ_2`, since the Jacobian of `ℓ` lies between two positive absolute constants,

(2.6) `vol(G_{τ_2} \ G_{τ_1}) <= C∫(h_{τ_2} - h_{τ_1}) <= C( a(τ_1)^{3/2} + a(τ_2)^{3/2} )` .

For `τ_1 < τ < τ_2`, `∂G_τ ⊂ G_{τ_2} \ G_{τ_1}`. By the coarea formula, Cauchy-Schwarz, (2.2) and (2.6)

(2.7) `∫_{τ_1}^{τ_2}a(τ)dτ <= ∫_{G_{τ_2}\G_{τ_1}}|∇f| <= C m̂_j^{1/2}( a(τ_1)^{3/2} + a(τ_2)^{3/2} )^{1/2}` .

For `0 < s < t/4` put `φ(s) = ∫_{3t/4-s}^{3t/4+s}a(τ)dτ`. By the coarea formula `φ` is finite, because `{f >= t/2}` is compact in `Ḡ_{0.3}`. It is absolutely continuous and nondecreasing, and `φ'(s) = a(3t/4-s) + a(3t/4+s)` for almost all `s`. For almost all `s` both numbers `3t/4 ± s` are regular values, and (2.7) gives

    φ(s) <= C m̂_j^{1/2}( a(3t/4-s)^{3/2} + a(3t/4+s)^{3/2} )^{1/2} <= C m̂_j^{1/2} φ'(s)^{3/4} .

Suppose that `φ(t/8) > 0`. Then `φ > 0` on `[t/8,t/4)`, and `(φ^{-1/3})' = -(1/3)φ^{-4/3}φ' <= -c m̂_j^{-2/3}` almost everywhere there, with an absolute constant `c > 0`. We integrate from `t/8` to `s` and let `s -> t/4`; since `φ^{-1/3} >= 0`, this gives `φ(t/8)^{-1/3} >= c m̂_j^{-2/3}t/8`, so

    φ(t/8) <= C t^{-3} m̂_j² ,

whatever the value of `φ(t/4)` is. So there is a regular value `τ ∈ (5t/8,7t/8)` with `a(τ) <= Ct^{-4}m̂_j²`. The same argument on `(0.2,0.3)` gives a regular value `τ' ∈ (0.2,0.3)` with `a(τ') <= C m̂_j²`. As `G_τ ⊂ G_t ⊂ G_{0.2} ⊂ G_{τ'}`, (2.3) follows from (2.6) and (2.5) (`h_τ <= h_t <= h_{τ'}`).

For `A` put `k(y) = #(A ∩ ℓ^{-1}(y))`. Then `|Dk|(R^3) <= C|∂A|`, and `vol(A) <= C∫k <= C∫k^{3/2} <= C|∂A|^{3/2}`. This isoperimetric inequality implies `‖q'‖_{L^{3/2}} <= C‖∇q'‖_{L^1}` for Lipschitz functions `q'` with compact support in `G_{0.3}`, and (2.4) follows in the usual way with `q' = |q|^4` and a cut-off at infinity. ∎

**2.3. The fields.** Let `ζ: [0,∞) -> [0,1]` be smooth, `ζ = 1` on `[0,0.1]`, `ζ = 0` on `[0.2,∞)`. Put `χ_j = ζ(f)` on `G_{0.2}`, `χ_j = 0` on the rest of `N_j`; this is a Lipschitz function. Let

    X_a = χ_j ∇ℓ_a ,  a = 1,2,3    (X_a = 0 where χ_j = 0).

**Lemma 3.** *For a subsequence, and after composing `ℓ_j` with a Euclidean isometry of `R^3`, we have:*
(i) *`|X_a| <= 1.2`, `∫_{N_j}( |∇χ_j|² + |∇X_a|² ) <= C m̂_j` for `ĝ_j`; for the connection of `ḡ_j`, `∫_A|∇X_a|² <= C m_j(1 + vol(A))` for every measurable `A ⊂ N_j`.*
(ii) *On `B`: `min(f,0.2) -> 0` in `H^1(B)`, and `‖χ_j - 1‖_{H^1(B)} + ‖χ_j - 1‖_{L^4(Σ)} <= C m_j^{1/2}`. There are `b_j`-parallel vector fields `c_a^j` on `B̄` (`b_j = F_j^*δ`) with `‖X_a - c_a^j‖_{H^1(B)} + ‖X_a - c_a^j‖_{L^4(Σ)} <= C m_j^{1/2}`, and `c_a^j -> e_a := (dF_0)^{-1}(∂_a)` uniformly.*
(iii) *`χ_j -> 1`, `X_a -> e_a` in `L^2(Σ)`, and `χ_j^kΦ(ℓ_j) -> Φ∘F_0` in `L^2(Σ)` for all `Φ ∈ C_c(R^3)`, `k = 1,2` (the function is 0 where `χ_j = 0`). More precisely there are affine maps `𝖤_j` of `R^3`, `𝖤_j -> id`, with `‖χ_j min(1,|ℓ_j - 𝖤_j∘F_j|)‖_{L^4(Σ)} + ‖χ_j min(1,|ℓ_j - 𝖤_j∘F_j|)‖_{L^2(B)} <= C m_j^{1/2}`.*
(iv) *For `t > 0`, `vol(G_{0.2} \ G_t) -> 0`. For `Φ ∈ C_c(R^3)`: `∫_{M_j∩G_{0.2}}Φ(ℓ_j)dvol -> ∫_{W_0}Φ dy`, where `W_0 = R^3 \ F_0(B̄)`.*

*Proof.* (i) `∇X_a = ζ'(f)∇f⊗∇ℓ_a + χ_j∇²ℓ_a`, so this follows from (2.2) and 2.1(b) (`μ_j <= m_j²`).

(ii) Let `D = D_{3r/4}(x_0) ⊂ B^{r/4}`, a flat round ball. Let `t ∈ (0,0.2]` and let `τ ∈ (t/2,t)` be as in Lemma 2. By the relative isoperimetric inequality in `D`, `vol(D∩G_τ)` or `vol(D\G_τ)` is `<= Ca(τ)^{3/2} <= C_tm̂_j³`. Suppose that this is true for `D∩G_τ` and infinitely many `j`. Then there is `s ∈ (r/2,3r/4)` such that the area of `∂D_s(x_0)∩G_τ` is `<= C_tm̂_j³/r`, and `Z = (N_j \ G_τ) ∪ D_s(x_0)` is a compact set of finite perimeter that contains `D_{r/2}(x_0)`, and `|∂Z| <= C_tm̂_j² + C_tm̂_j³/r -> 0`. This contradicts Lemma 2 of Part A, whose constant is absolute ((S) implies (E)). So `vol(D\G_t) -> 0` for every `t`: the function `f̃ = min(f,0.2)` on `G_{0.2}`, `f̃ = 0.2` elsewhere, tends to 0 in measure on `D`. As `∫_B|∇f̃|² <= Cm̂_j`, the Poincaré inequality on `B` gives `f̃ -> 0` in `H^1(B)`. `χ_j = ζ(f̃)` is 1 on `D∩G_{0.1}`, and `vol(D \ G_{0.1}) <= Cm̂_j³`; with `∫_B|∇χ_j|² <= Cm̂_j` the Poincaré inequality and the trace inequality `‖q‖_{L^4(Σ)} <= C‖q‖_{H^1(B)}` (`H^1(B) -> H^{1/2}(Σ) ⊂ L^4(Σ)`) give the estimate for `χ_j - 1`.
Write `X_a = Σ_c X_a^c E_c` on `B` with the `b_j`-parallel frame `E_c = (dF_j)^{-1}(∂_c)`. By (i), `‖dX_a^c‖_{L^2(B)} <= Cm_j^{1/2}`. By the Poincaré and the trace inequality on `B` there are constants `o_{ac}` (they depend on `j`) with `‖X_a^c - o_{ac}‖_{H^1(B)} + ‖X_a^c - o_{ac}‖_{L^4(Σ)} <= Cm_j^{1/2}`; put `c_a^j = Σ_co_{ac}E_c`. Since `ĝ_j(X_a,X_c) = χ_j²(δ_{ac} + P_{ac}) -> δ_{ac}` in measure on `B`, the matrices `(o_{ac})` converge for a subsequence to an orthogonal matrix. Composing `ℓ_j` with an orthogonal map we may assume that this is the unit matrix. (`f`, `G_τ`, `h_τ` up to the motion, (2.2) and Lemma 2 do not change.)

(iii) The first two statements follow from (ii). Let `ψ = arctan`. Let `L_j^a = Σ_co_{ac}F_j^c` with the constants of (ii), so `dL_j^a` is dual to `c_a^j`. The functions `q = χ_jψ(ℓ_j^a - L_j^a - c)`, `c ∈ R`, satisfy on `B` `dq = ψ dχ_j + ψ'·( χ_jdℓ_j^a - dL_j^a + (1-χ_j)dL_j^a )`, whose norm in `L^2(B)` is `<= Cm_j^{1/2}` by (i), (ii). Choose `c = c_j^a` such that `∫_Bq = 0`. Then `‖q‖_{H^1(B)} + ‖q‖_{L^4(Σ)} <= Cm_j^{1/2}`. Composing `ℓ_j` with a translation (by a vector that depends on `j`) we get `c_j = 0`. As `(o_{ac}) -> Id`, the last statement of (iii) is true with `𝖤_j(y)^a = Σ_co_{ac}y^c`. So `ℓ_j -> F_0` in measure on `B` and on `Σ` (on the sets where `χ_j > 0`, whose complements have measure tending to 0). Now the rest of (iii) is clear, because all functions are bounded.

(iv) The first statement is (2.3). By (2.3), `∫_{G_{0.2}}Φ(ℓ_j)|det dℓ_j|dvol = ∫h_{0.2}Φ dy -> ∫_{R^3}Φ dy`; with `|Φ|` replaced by a function `>= 1` on a given ball we see that `vol(G_{0.2}∩{|ℓ_j| <= ϱ}) <= C(ϱ)`. On `G_t`, `|det dℓ_j| = 1 + O(t)`; with the first statement we get `∫_{G_{0.2}}Φ(ℓ_j)dvol -> ∫_{R^3}Φ dy`. Since `ℓ_j -> F_0` in measure on `B`, and `F_0` is injective on `B` and isometric for `b_0`, `∫_{B∩G_{0.2}}Φ(ℓ_j)dvol -> ∫_BΦ(F_0)dvol_{b_0} = ∫_{F_0(B)}Φ dy`. `F_0(Σ)` is a null set. The difference is (iv) (the volume forms of `ĝ_j` and `ḡ_j` differ by a factor `1 + O(μ_j)`). ∎

**Lemma 4 (weak limits).** *Let `w_j ∈ C^1(M_j)` with `|w_j| <= C`, `∫_{M_j}|∇w_j|² <= C`, `‖w_j‖_{H^1(Σ)} <= C`, `w_j = O(|x|^{-1})`, `|∇w_j| = O(|x|^{-2})` at infinity, and `w_j -> v` in `L^2(Σ)`. Then for a subsequence there is `V ∈ L^6(W_0)` with `∇V ∈ L^2(W_0)` such that for all `Y = (Y^1,Y^2,Y^3) ∈ C_c^∞(R^3,R^3)`*

(2.8) `∫_{M_j} χ_jY^a(ℓ_j)<∇w_j,X_a> dvol -> ∫_{W_0}<∇V,Y> dy` ,
(2.9) `∫_{W_0}<∇V,Y> dy = -∫_Σ v <Y∘F_0,n> dA - ∫_{W_0}V div Y dy` .

*If moreover `w_j` is harmonic and its normal derivatives `w_{j,ν}` tend to `p` weakly in `L^2(Σ)`, then*

(2.10) `∫_{W_0}<∇V,∇φ> dy = -∫_Σ p φ∘F_0 dA`  *for all `φ ∈ C_c^∞(R^3)`.*

*Proof.* Extend `w_j` to `B` by the `b_0`-harmonic function with the same values on `Σ`; it is bounded by `C` and has energy `<= C‖w_j‖²_{H^{1/2}(Σ)} <= C`. By (2.4) for `q = χ_jw_j` (after approximation), `‖χ_jw_j‖_{L^6} <= C( ‖∇w_j‖_{L^2} + C‖∇χ_j‖_{L^2} ) <= C`. So the linear functionals `Ω_j(φ) = ∫_{M_j}χ_jw_jφ(ℓ_j)` and `Θ_j(Y)`, the left side of (2.8), satisfy

    |Ω_j(φ)| <= C( ∫_{M_j∩G_{0.2}}|φ(ℓ_j)|^{6/5} )^{5/6} ,   |Θ_j(Y)| <= C( ∫_{M_j∩G_{0.2}}|Y(ℓ_j)|² )^{1/2} ,

and by Lemma 3(iv) the right sides tend to `C‖φ‖_{L^{6/5}(W_0)}` and `C‖Y‖_{L^2(W_0)}`. So for a subsequence `Ω_j(φ) -> ∫_{W_0}Vφ`, `Θ_j(Y) -> ∫_{W_0}<θ,Y>` with `V ∈ L^6(W_0)`, `θ ∈ L^2(W_0)`, for all `φ`, `Y` that are smooth with compact support in `R^3`. Integration by parts in `M_j` (metric `g_j`; the outer normal of `M_j` is `-ν`) gives

    Θ_j(Y) = -∫_Σ w_jχ_jY^a(ℓ_j)<X_a,ν> - ∫_{M_j} w_j{ Y^a(ℓ_j)<∇χ_j,X_a> + χ_j∂_cY^a(ℓ_j)<∇ℓ_c,X_a> + χ_jY^a(ℓ_j)div X_a } .

The integrals extend over sets of bounded volume (proof of Lemma 3(iv)). So by Lemma 3(i) the first and the third term of the bracket contribute `o(1)`. `χ_j<∇ℓ_c,X_a> = χ_j²(δ_{ac} + P_{ac})`, and `P_{ac} -> 0`, `χ_j -> 1` in measure on these sets by Lemma 3(iv). So the second term contributes `Ω_j(div Y) + o(1)`. With Lemma 3(iii) we get `∫<θ,Y> = -∫_Σv<Y∘F_0,n> - ∫_{W_0}V div Y`. For `Y` with support in `W_0` this says `θ = ∇V`. This proves (2.8), (2.9).
If `w_j` is harmonic, `∫_{M_j}<∇w_j,∇(χ_j²φ(ℓ_j))> = -∫_Σw_{j,ν}χ_j²φ(ℓ_j)`. The left side is `2∫χ_jφ(ℓ_j)<∇w_j,∇χ_j> + Θ_j(∇φ) -> ∫_{W_0}<∇V,∇φ>`, the right side tends to `-∫_Σpφ∘F_0` by Lemma 3(iii). ∎

## D.3 Linear rigidity

For embedded domains (no contact points) the statement of the next lemma is known, for smooth data: An and Huang show in the proof of [AH, Theorem 2] that the kernel of the linearised Bartnik boundary map at a Euclidean exterior domain consists only of pure gauge variations. The main idea is the same there and here: extend the deformation into the flat body and use the coercivity of `∫|∇h|²` on `R^3`. New here is the contact case, with data that are only in `H^1 × L^2 × L^2`.

**Lemma 5.** *Let `F_0` be as in 0.2 (only (H2) and the injectivity on `B` are used here), `v ∈ H^1(Σ)`, `p ∈ L^2(Σ)`, and let `T ∈ L^2(Σ)` be a trace-free symmetric 2-tensor on `Σ`, such that weakly on `Σ`*

(3.1) `div T = dp - A_F(∇v,·)` ,   (3.2) `Δ_Σ v + H p = <T,A_F>`

*(`γ`, `A_F`, `H` of `F_0`). Suppose that there is `V ∈ L^6(W_0)`, `∇V ∈ L^2(W_0)`, with (2.9) and (2.10). Then `v = 0`, `p = 0`, `T = 0`.*

*Proof.* `W_0` is connected: `F_0(B̄)` is a ball with finitely many pairs of boundary points identified, so `Ȟ²(F_0(B̄)) = 0`, and by Alexander duality `R^3 \ F_0(B̄)` is connected. Functions on `R^3` are restricted to `Σ` by composition with `F_0`. `∇v` is the tangential gradient; `∂V := ∇v + pn ∈ L^2(Σ)` (with values in `R^3`). For symmetric 2-tensors `h` on `R^3`, smooth with compact support, let

(3.3) `𝓔(h) = -∫_{W_0} ∂_aV ∂_bh_{ab} dy - ∫_Σ { (∂V)_a h_{ab} n_b + <T,h^T> } dA` ,

where `h^T` is the restriction of `h` to tangent vectors of `Σ`. (For smooth `V` this is `∫_{W_0}<∇²V,h> - ∫_Σ<T,h^T>`.) `|𝓔(h)| <= C‖∇h‖_{L^2}` by the trace inequality on `B` and the Sobolev inequality. So `𝓔` extends continuously to `D^{1,2}` (the completion of `C_c^∞` for `‖∇h‖_{L^2}`), and (3.3) remains true there.

*(a) `𝓔` is trace-free:* for `h = φδ`, `𝓔(h) = -∫_{W_0}<∇V,∇φ> - ∫_Σpφ = 0` by (2.10), as `T` is trace-free.

*(b) `𝓔` is divergence-free:* let `h_{ab} = ½(∂_aξ_b + ∂_bξ_a)`, `ξ ∈ C_c^∞(R^3,R^3)`. Then `∂_bh_{ab} = ∂_a div ξ - ½(curl curl ξ)_a`. By (2.10) and by (2.9) with `Y = curl curl ξ`, `div Y = 0`,

    -∫_{W_0}∂_aV∂_bh_{ab} = ∫_Σp div ξ - ½∫_Σv n·curl curl ξ .

`n·curl Ψ = div_Σ(Ψ×n)` and `(curl ξ×n)_a = n_b(∂_bξ_a - ∂_aξ_b)`, so the last term is `½∫_Σ<∇v, curl ξ×n> = ½∫_Σ(∇v)_an_b(∂_bξ_a - ∂_aξ_b)`. Hence

    𝓔(h) = ∫_Σp( div ξ - n_an_b∂_aξ_b ) - ∫_Σ(∇v)_an_b∂_aξ_b - ∫_Σ<T,h^T> .

Write `ξ = ξ^T + ξ^nn` on `Σ`. Then `div ξ - n_an_b∂_aξ_b = div_Σξ^T + Hξ^n`, `(∇v)_an_b∂_aξ_b = <∇v,∇ξ^n> - A_F(∇v,ξ^T)`, `h^T = ½L_{ξ^T}γ + ξ^nA_F`. So by (3.1), (3.2)

    𝓔(h) = ∫_Σ{ p div_Σξ^T + A_F(∇v,ξ^T) } + <div T,ξ^T> + ∫_Σ{ Hpξ^n - <∇v,∇ξ^n> - ξ^n<T,A_F> } = 0 .

*(c)* Let `h ∈ D^{1,2}` be the solution of `∫<∇h,∇k> = 𝓔(k)` for all `k ∈ D^{1,2}` (Riesz). By (a), `tr h ∈ D^{1,2}` is harmonic, so `tr h = 0`. By (b), `div h ∈ L^2` is harmonic, so `div h = 0`. On the open set `F_0(B)` we have `Δh = 0`, because `𝓔(k) = 0` for `k` with support in `F_0(B)`. So there the linearised Ricci tensor `½( -Δh - ∇²tr h + L_{div h}δ )` vanishes, and in dimension 3 also the linearised curvature tensor. `F_0(B)` is diffeomorphic to a ball, so `h = L_Zδ` there, i.e. `h_{ab} = ∂_aZ_b + ∂_bZ_a`. We regard `h` and `Z` on `B` by means of the isometry `F_0: (B,b_0) -> F_0(B)`. `h ∈ H^1(B)`, so `Z ∈ H^2(B)` (the second derivatives of `Z` are linear combinations of the first derivatives of `h`), `div Z = ½tr h = 0`, and `ΔZ = div h - ∇div Z = 0`.

*(d) `𝓔(h) = 0`.* By (3.3) for `h` and `div h = 0`,

    𝓔(h) = -∫_Σ{ h(∇v,n) + p h(n,n) + <T,h^T> } .

On `Σ`: `h^T = L_{Z^T}γ + 2Z^nA_F`; `h(n,n) = 2n_an_b∂_aZ_b = -2(div_ΣZ^T + HZ^n)`, because `div Z = 0`. By (3.1), (3.2)

    -∫_Σ<T,h^T> = 2<div T,Z^T> - 2∫_ΣZ^n<T,A_F> = -2∫_Σp div_ΣZ^T - 2∫_ΣA_F(∇v,Z^T) + 2∫_Σ<∇v,∇Z^n> - 2∫_ΣHpZ^n .

The terms with `p` cancel, and with `<∇v,∇Z^n> - A_F(∇v,Z^T) = (∇v)_an_b∂_aZ_b`

    𝓔(h) = ∫_Σ{ 2(∇v)_an_b∂_aZ_b - (∇v)_an_b(∂_aZ_b + ∂_bZ_a) } = ∫_Σ(∇v)_an_b(∂_aZ_b - ∂_bZ_a) = -∫_Σ<∇v,Ψ×n> ,   Ψ = curl Z .

`Ψ ∈ H^1(B)` and `curl Ψ = ∇div Z - ΔZ = 0`. So `Ψ = ∇ψ` with `ψ ∈ H^2(B)`, and `Ψ×n = ∇ψ×n` is the tangential gradient of `ψ|_Σ` rotated by a right angle. So `∫_Σ<∇v,∇ψ×n> = 0` (for smooth functions `v, ψ` by the divergence theorem on `Σ`, in general by density). (The traces of `∇Z` belong to `H^{1/2}(Σ)`; the integrations by parts on `Σ` used above hold for smooth `Z` and by density for `Z ∈ H^2(B)`: every term is continuous in `Z ∈ H^2(B)` for fixed `v ∈ H^1`, `p, T ∈ L^2`, and (3.1), (3.2) may be tested with `Z^T, Z^n ∈ H^1(Σ)`.)

*(e)* So `‖∇h‖²_{L^2} = 𝓔(h) = 0`, `h = 0` and `𝓔 = 0`. Testing with `h` supported in `W_0` we get `∇²V = 0` in `W_0`. So `V` is affine on the connected set `W_0`, and `V ∈ L^6(W_0)`, so `V = 0`. By (2.10) `p = 0` and by (2.9) `v = 0` (`W_0` and the contact points: `F_0^{-1}` of a neighbourhood of a point `F_0(y)`, `y` not a contact point, is a neighbourhood of `y` in `B̄`, so the functions `φ∘F_0` and the fields `Y∘F_0` are dense in `L^2(Σ)`). Finally `∫_Σ<T,h^T> = 0` for all `h ∈ C_c^∞`, so `T = 0` for the same reason. ∎

## D.4 Static exteriors: estimates on Σ

From now on the exteriors `(M_j,g_j,u_j)` are static vacuum, not flat, `|A_{M_j}| <= Λ` on `∂M_j = Σ`, and `m_j -> 0`. So `|S_j| <= C` and `|𝒦_j| <= C`; in Sections 4-6 the constants `C` may depend on `Λ` and `F_0`. Since `M_j` is not flat, `m_j > 0` (positive mass theorem with corners and its rigidity, Theorem 1). `S_j`, `𝒦_j`, `∂_νu_j` are the quantities of Section 1 for `(M_j,g_j,u_j)`; `w_j = u_j - 1`.

**4.1. The mass.** *`16πm_j = ∫_Σ u_j|S_j|²<F_j,n> dA`, so `m_j <= C∫_Σu_j|S_j|²`.*
Proof. Let `ξ = F_j` be the position vector along `Σ`, `ξ = ξ^T + ξ^nn`. `∇_Xξ = dF_j(X)` gives `∇_Xξ^T = X - ξ^nA_F(X)`, `∇ξ^n = A_F(ξ^T)`. With (1.1), (1.2)

    div( uS(ξ^T) - u_νξ^T + ξ^n∇u )
      = { ξ^T(u_ν) - A_F(∇u,ξ^T) - ξ^nu<S,A_F> } - { ξ^T(u_ν) + u_ν(2 - ξ^nH) } + { A_F(ξ^T,∇u) + ξ^n(u𝒦 - Hu_ν) }
      = -2u_ν + ½u|S|²ξ^n .

So `∫_Σu_ν = ¼∫_Σu|S|²ξ^n`. `u` is harmonic, so `∫_Σu_ν` is the flux at infinity. This flux is `4πm_ADM` (well known; the formula `m = (1/4π)∫_{∂M}∂_νu` stands in the Introduction of Anderson's survey [A2], after Conjecture I; an argument: at infinity `u = 1 - c/|x| + O_2(|x|^{-1-ε})`, so the flux is `4πc`, and `m_ADM = -(1/8π)lim∫_{|x|=R}(Ric - ½Rg)(x^i∂_i,ν)` with `Ric = u^{-1}∇²u`, whose integrand is `-2cR^{-2}(1+o(1))`; so `m_ADM = c`). ∎

**4.2. Maximum principle.** *`sup_{M_j}|w_j| = max_Σ|w_j|`*, because `w_j` is harmonic and tends to 0 at infinity.

**4.3. Weak form of the Ricci tensor.** *Let `X, Y` be Lipschitz vector fields on `N_j`, `Y` with compact support. Then (metric `ḡ_j`)*

(4.1) `∫_{N_j}( div X div Y - tr(∇X∘∇Y) ) = ∫_{M_j}Ric(X,Y) - ∫_ΣS_j(X^T,Y^T)` .

Proof. On a smooth piece with outer normal `n_o`, `div X div Y - ∇_iX^k∇_kY^i = Ric(X,Y) + ∇_i(Y^idiv X) - ∇_k(Y^i∇_iX^k)`. For the normal `ν` of `Σ` and the second fundamental form `A = ∇ν`,

    <Y,ν>div X - <∇_YX,ν> = Y^νdiv_ΣX^T + HX^νY^ν - Y^T(X^ν) + A(X^T,Y^T) ,

which depends only on the values on `Σ`. It enters with the sign `+` from `B` and with the sign `-` from `M_j`. As `H` is the same on both sides, `-(A_M - A_F)(X^T,Y^T)` remains. This proves (4.1) for fields that are smooth in the smooth structure of `N_j` (the traces on `Σ` from the two sides are equal). Lipschitz fields are limits of such fields in `H^1_loc(N_j)`, and all terms of (4.1) are continuous in this topology (for the term on `Σ` by the trace theorem). ∎

**Lemma 6.** *For `j -> ∞`: `u_j -> 1` in `C^1(Σ)`, `sup_{M_j}|w_j| -> 0`, and `S_j -> 0`, `∂_νu_j -> 0` in `L^q(Σ)` for every `q < ∞`. Moreover `u_j` is bounded in `W^{2,q}(Σ)` for every `q < ∞`.*

*Proof.* It is enough to find such a subsequence of every subsequence.
*Bounds.* Write `u = u_j`, `ω = ∂_νu_j`. We use: for a function `ω` on `Σ` and `1 < q < ∞`, `‖ω - ω̄‖_{L^q} <= C_q‖dω‖_{W^{-1,q}}`, where `ω̄` is the mean value. By (1.1), `dω = div(uS) + A_F(∇u,·)`; the right side is bounded in `W^{-1,q}(Σ)` by `C_q‖u‖_{L^q}`, because `|S| <= C` and `‖∇u‖_{W^{-1,q}} <= C‖u‖_{L^q}`. (1.2) multiplied by `1/H` and integrated gives

(4.2) `∫_Σ ω = ∫_Σ u𝒦/H - ∫_Σ uΔ_Σ(1/H)` ,

so `|ω̄| <= C‖u‖_{L^2}`. Hence `‖ω‖_{L^q} <= C_q( ‖u‖_{L^q} + ‖u‖_{L^2} )`. For `q = 2`: `Δ_Σu = u𝒦 - Hω` is bounded in `L^2` by `C‖u‖_{L^2}`, so `‖u‖_{W^{2,2}} <= C‖u‖_{L^2}` and `sup_Σu <= C‖u‖_{L^2}`. Using this for all `q` we get

(4.3) `‖u_j‖_{W^{2,q}(Σ)} + ‖∂_νu_j‖_{L^q(Σ)} <= C_q‖u_j‖_{L^2(Σ)}` ,  `q < ∞` .

*Limits.* Put `s_j = 1/max(1,‖u_j‖_{L^2(Σ)}) ∈ (0,1]`, `û_j = s_ju_j`. For a subsequence `s_j -> s`, `û_j -> û` in `C^1(Σ)`, `∂_νû_j ⇀ p̂` weakly in `L^2(Σ)`, and `û_jS_j ⇀ Ŝ` weakly in `L^2(Σ)`. By (1.4) `∫_{M_j}|∇w_j|² <= C‖w_j‖_{L^2(Σ)}(‖w_j‖_{L^2(Σ)} + ‖u_j‖_{L^2(Σ)})`, so the functions `s_jw_j = û_j - s_j` satisfy the hypotheses of Lemma 4 with `v = û - s`, `p = p̂` (`|s_jw_j| <= C` on `M_j` by 4.2). Let `V` be the limit function.
*The static equation.* Let `φ ∈ C_c^∞(R^3)` and `a,c ∈ {1,2,3}`. Apply (4.1) to `X = X_a` and `Y = ũ_jφ(ℓ_j)X_c`, where `ũ_j = û_j` on `M_j` and `ũ_j` is the `b_j`-harmonic extension of `û_j|_Σ` on `B`. The left side is at most `C‖∇X_a‖_{L^2(supp Y)}‖∇Y‖_{L^2}`, and it tends to 0 by Lemma 3(i), since `supp Y` has bounded volume and `‖∇Y‖_{L^2} <= C`. On `M_j`, `û_jRic = ∇²û_j`, and an integration by parts gives

    ∫_{M_j}Ric(X_a,Y) = -∫_Σφ(ℓ_j)<X_a,ν>X_c(û_j) - ∫_{M_j}X_c(û_j)div(φ(ℓ_j)X_a) - ∫_{M_j}φ(ℓ_j)<∇_{X_a}X_c,∇û_j> .

The last integral tends to 0. `div(φ(ℓ_j)X_a) = χ_j∂_bφ(ℓ_j)(δ_{ab} + P_{ab}) + φ(ℓ_j)div X_a`, so by (2.8) with `Y = (∂_aφ)∂_c` the second integral tends to `-∫_{W_0}∂_cV∂_aφ`. In the integrals over `Σ` (here and in the term `-∫_ΣS_j(X_a^T,Y^T)` of (4.1)) the factors `∂_νû_j` and `û_jS_j` converge weakly in `L^2(Σ)`, and by Lemma 3(iii) the remaining factors are bounded and converge strongly. So in the limit, with `∂V = ∇û + p̂n` on `Σ`,

(4.4) `-∫_Σφ n_a(∂V)_c dA - ∫_{W_0}∂_cV∂_aφ dy = ∫_Σ φ Ŝ(∂_a^T,∂_c^T) dA`  *(φ stands for `φ∘F_0`)*.

For `φ ∈ C_c^∞(W_0)` this says `∂_a∂_cV = 0`. So `V` is affine on the connected set `W_0`, and `V ∈ L^6`, so `V = 0`. By (2.9), (2.10) `û = s` and `p̂ = 0`. If `s = 0`, then `s_j = 1/‖u_j‖_{L^2(Σ)}` for large `j`, and `‖û‖_{L^2(Σ)} = 1`, a contradiction. So `s > 0`, and `u_j = û_j/s_j -> 1` in `C^1(Σ)`, `∂_νu_j ⇀ 0` weakly in `L^2(Σ)`. Now (4.4) says `∫_ΣφŜ(∂_a^T,∂_c^T) = 0` for all `φ, a, c`. The functions `φ∘F_0` are dense in `L^2(Σ)` (proof of Lemma 5, (e)), so `Ŝ = 0` and `S_j ⇀ 0` weakly in `L^2(Σ)`.
*Strong convergence.* By (4.2), since `𝒦_j = <S_j,A_F> + ½|S_j|²`,

    ½∫_Σ u_j|S_j|²/H = ∫_Σ ∂_νu_j + ∫_Σ u_jΔ_Σ(1/H) - ∫_Σ u_j<S_j,A_F>/H -> 0 + ∫_ΣΔ_Σ(1/H_{F_0}) - 0 = 0 .

So `S_j -> 0` in `L^2(Σ)`, and because of `|S_j| <= C` in every `L^q(Σ)`, `q < ∞`. Then `d(∂_νu_j) -> 0` in `W^{-1,q}(Σ)` by (1.1), and the mean values tend to 0; so `∂_νu_j -> 0` in `L^q(Σ)`. The statement about `sup_{M_j}|w_j|` follows from 4.2. ∎

## D.5 Proof of Theorem N

Suppose that the first statement of Theorem N is false. Then there are `F_j -> F_0` in `C^∞` and static vacuum exteriors `(M_j,g_j,u_j)` of `F_j` with (S) that are not flat, `|A_{M_j}| <= Λ` on `∂M_j`, `m_j -> 0`. (“Not flat” is the negation of the conclusion: on a flat exterior (0.1) gives `∇²u = 0`, so `|∇u|` is constant; it tends to 0 at infinity, so `u` is constant, `u = 1`.) So we are in the situation of Section 4. We pass to subsequences without mention. Norms without index are norms of `L^2(Σ)`. Let

    ω_j = ∂_νu_j ,   δ_j² = ‖S_j‖² + ‖w_j‖² ,   v_j = w_j/δ_j ,   T_j = u_jS_j/δ_j ,   p_j = ω_j/δ_j .

(`δ_j` has nothing to do with the smoothing parameter of 2.1, which does not occur any more.) `δ_j > 0`, because `m_j > 0` and 4.1. By Lemma 6, `δ_j -> 0`, and by 4.1

(5.1) `m_j <= Cδ_j²` .

**Step 1: bounds.** As `𝒦_j = <S_j,A_F + ½S_j>`, equations (1.1), (1.2), (1.4) give

(5.2) `div T_j = dp_j - A_F(∇v_j,·)` ,  `Δ_Σv_j + Hp_j = <T_j,A_F + ½S_j>` ,
(5.3) `∫_{M_j}|∇v_j|² + ∫_Σ|∇v_j|²/H = ½∫_Σv_j²Δ_Σ(1/H) - ∫_Σv_j<T_j,A_F + ½S_j>/H <= C` .

(`A_F`, `H` belong to `F_j`.) So `v_j` is bounded in `H^1(Σ)`. By (5.2) `p_j` and `dp_j` are bounded in `H^{-1}(Σ)`; hence `p_j` is bounded in `L^2(Σ)`. Then `Δ_Σv_j` is bounded in `L^2(Σ)`, so `v_j` is bounded in `H^2(Σ)` and in `C^0(Σ)`, and `|v_j| <= C` on `M_j` by 4.2. For `2 <= q < ∞`

(5.4) `‖S_j‖_{L^q(Σ)} + ‖ω_j‖_{L^q(Σ)} <= C_qδ_j^{2/q}` ,  `‖∇w_j‖_{L^q(Σ)} <= C_qδ_j` ,  `sup_{M_j}|w_j| <= Cδ_j` .

(For `S_j` because `|S_j| <= C` and `‖S_j‖ <= δ_j`; for `∇w_j` because `v_j` is bounded in `H^2(Σ)`; for `ω_j` because `dω_j = div(u_jS_j) + A_F(∇w_j,·)` and the mean value of `ω_j` is at most `C‖ω_j‖ <= Cδ_j`.) In the interior we have

(5.5) `∫_{M_j}|∇²u_j|² <= Cδ_j²` ,  `∫_{M_j}|∇u_j|⁴ <= Cδ_j³` .

The first estimate follows from (1.5) with `χ = 1`: for large `j`, `½ <= u_j <= 2`, and the right side is at most `C( ‖ω_j‖‖S_j‖ + ‖ω_j‖‖∇w_j‖²_{L^4(Σ)} + ‖∇w_j‖² ) <= Cδ_j²`. For the second one integrate `div(w|∇u|²∇u) = |∇u|⁴ + w<∇|∇u|²,∇u>` over `M_j` (`u = u_j`, `w = w_j`; the field is `O(|x|^{-7})`):

    ∫_{M_j}|∇u|⁴ <= sup|w| ( ∫_Σ|∇u|³ + 2∫_{M_j}|∇²u||∇u|² ) <= sup|w|∫_Σ|∇u|³ + ½∫_{M_j}|∇u|⁴ + 2 sup|w|²∫_{M_j}|∇²u|² ,

and `∫_Σ|∇u|³ <= C( ‖ω_j‖³_{L^3} + ‖∇w_j‖³_{L^3} ) <= Cδ_j²` (here `∇u` is the full gradient).

**Step 2: the weak limit is zero.** Let `v_j -> v` in `H^1(Σ)` and uniformly, `p_j ⇀ p`, `T_j ⇀ T` weakly in `L^2(Σ)`. Since `<T_j,S_j> -> 0` in `L^1(Σ)`, (5.2) shows that `(v,p,T)` satisfies (3.1), (3.2) for `F_0`. Lemma 4, applied to `v_j`, gives `V` with (2.9), (2.10). By Lemma 5, `v = 0`, `p = 0`, `T = 0`. So `v_j -> 0` in `H^1(Σ)` and uniformly, and by (5.3)

(5.6) `∫_{M_j}|∇v_j|² -> 0` .

**Step 3: `p_j -> 0` strongly away from the contact points.** Let `y ∈ Σ` be different from all `p_i^±`. Choose `z ∈ C_c^∞(R^3,R^3)` with support in so small a ball around `F_0(y)` that `<z∘F_0,n> >= 0` on `Σ` and `> 0` at `y` (e.g. a cut-off function times the constant vector `n(y)`). Let `Z = Σ_az^a(ℓ_j)χ_jX_a`, a Lipschitz field on `N_j`. Integrate the identity

    div( ½|∇v|²Z - Z(v)∇v ) = ½|∇v|²div Z - <∇_{∇v}Z,∇v>      (v = v_j harmonic)

over `M_j`:

(5.7) `∫_Σ{ ½Z^νp_j² + p_jZ^T(v_j) - ½Z^ν|∇v_j|² } = ∫_{M_j}{ ½|∇v_j|²div Z - <∇_{∇v_j}Z,∇v_j> }` ,

where on the left `∇` is the tangential gradient. We have `|∇Z| <= C + C(|∇χ_j| + Σ_a|∇X_a|)`, and `supp Z` has bounded volume. So by Lemma 3(i), (5.1), (5.5) and (5.6) the right side is at most

    C∫_{M_j}|∇v_j|² + C m_j^{1/2} ( ∫_{M_j}|∇v_j|⁴ )^{1/2} <= o(1) + C δ_j·δ_j^{-2}·δ_j^{3/2} -> 0 .

On the left the second and the third term tend to 0, because `∇v_j -> 0` in `L^2(Σ)`. So `∫_ΣZ^νp_j² -> 0`. Let `Z' = Σ_az^a(𝖤_j∘F_j)c_a^j` with `𝖤_j`, `c_a^j` as in Lemma 3; `Z' -> z∘F_0` uniformly on `Σ`. By Lemma 3(ii), (iii), `‖Z - Z'‖_{L^4(Σ)} <= Cm_j^{1/2}`. So by (5.1), (5.4)

    ∫_Σ|Z - Z'|p_j² <= ‖Z - Z'‖_{L^4(Σ)} δ_j^{-2}‖ω_j‖²_{L^{8/3}(Σ)} <= C δ_j·δ_j^{-2}·δ_j^{3/2} -> 0 .

Hence `∫_Σ<z∘F_0,n>p_j² -> 0`. It follows that

(5.8) `p_j -> 0` in `L^2(Σ \ U)` *for every neighbourhood `U` of the set of the points `p_i^±`.*

**Step 4: strong convergence at the contact points.** In (1.5) let `χ = 1`; drop the first integral, which is `>= 0`, and divide by `δ_j²`:

    ∫_ΣHp_j²/u_j <= ∫_Σ{ 2p_ju_j^{-1}<T_j,A_F> + p_ju_j^{-1}<T_j,S_j> - ω_j|∇v_j|²/u_j² + A_M(∇v_j,∇v_j)/u_j } .

The third term tends to 0 because `ω_j -> 0` in `L^2` and `∇v_j` is bounded in `L^4`; the fourth because `∇v_j -> 0` in `L^2`; `u_j -> 1` uniformly, and `<T_j,A_F>`, `<T_j,S_j>` are bounded in `L^2`. So with (5.8)

(5.9) `∫_{U_j}Hp_j² <= 2∫_{U_j}p_j<T_j,A_F> + ∫_{U_j}p_j<T_j,S_j> + o(1)`

for every sequence of sets `U_j ⊂ Σ` that contain a fixed neighbourhood of the contact points. The second integral on the right is of the same order as the other terms, because `|S_j|` need not be small. But the contributions of the two sheets at a contact point almost cancel. In Section 6 we prove:

**Proposition 7.** *For every small `ϱ > 0` and every large `j` (depending on `ϱ`) there are neighbourhoods `U_{j,ϱ}` of the set of contact points in `Σ`, which contain all discs `D_{ϱ/2}(p_i^±)` and are contained in the union of the discs `D_{2ϱ}(p_i^±)`, such that*

(5.10) `limsup_{j->∞} | ∫_{U_{j,ϱ}} p_j<T_j,S_j> dA | <= C ϱ^{1/2}` ,

*where `C` does not depend on `ϱ`.*

We continue with the first integral on the right of (5.9), `U_j = U_{j,ϱ}`. By (5.8) we may replace `U_{j,ϱ}` by the union of the discs `D_ϱ(p_i^±)`.
Let `q` be one of the points `p_i^±`, `κ_1 <= κ_2` the eigenvalues of `A_0 = A_{F_0}(q)`. Take normal coordinates `x` of `γ_0` at `q` on the disc `D_{2ϱ}`, `ϱ` small, and a cut-off function `η ∈ C_c^∞(D_{2ϱ})`, `η = 1` on `D_ϱ`. Let `f = ηp_j`, and let `τ` be the trace-free part (for the Euclidean metric of the coordinates) of `ηT_j`; `‖ηT_j - τ‖ <= C(ϱ² + o(1))`. The first equation (5.2) becomes `∂_bτ_{ab} = ∂_af + ∂_bQ_{ab} + r_a` with `‖Q‖ <= C(ϱ² + o(1))`, where `r` has support in `D_{2ϱ}` and consists of products of `T_j`, `p_j`, `∇v_j` with smooth functions; so `r -> 0` weakly in `L^2` and strongly in `H^{-1}` (`ϱ` fixed, `j -> ∞`). A trace-free symmetric matrix `N` of size 2 is determined by `Ne`, `|e| = 1`: if `Ne = αe + βe^⊥`, then `N = α(e⊗e - e^⊥⊗e^⊥) + β(e⊗e^⊥ + e^⊥⊗e)`. So for the Fourier transforms, with `e = ξ/|ξ|`,

    τ^(ξ) = f^(ξ)( e⊗e - e^⊥⊗e^⊥ ) + R(ξ) ,   |R(ξ)| <= 2|Q^(ξ)| + 2|r^(ξ)|/|ξ| .

`‖R‖_{L^2({|ξ| >= 1})} <= C(ϱ² + o(1))`. For `|ξ| <= 1`, `f^` and `τ^` tend to 0 uniformly as `j -> ∞`, because `p_j, T_j ⇀ 0` and the supports lie in a fixed compact set. By Plancherel's theorem

    ∫f<τ,A_0>dx <= (κ_2-κ_1)∫f²dx + C(ϱ² + o(1)) ,

since `<e⊗e - e^⊥⊗e^⊥,A_0> = A_0(e,e) - A_0(e^⊥,e^⊥) <= κ_2 - κ_1`. As `A_F = A_0 + O(ϱ) + o(1)`, `H = κ_1 + κ_2 + O(ϱ) + o(1)` and `dA = (1 + O(ϱ²))dx` on `D_{2ϱ}`, (5.9), (5.10) (and (5.8) on `D_{2ϱ} \ D_{ϱ/2}`) give

    Σ_q ( κ_1(q) + κ_2(q) - 2(κ_2(q) - κ_1(q)) ) ∫_{D_ϱ(q)}p_j² <= Cϱ^{1/2} + o(1) .

By (H3) the coefficients `3κ_1 - κ_2` are positive. With (5.8) we get `limsup_j‖p_j‖² <= C'ϱ^{1/2}` for every small `ϱ`, where `C'` does not depend on `ϱ`. So `p_j -> 0` in `L^2(Σ)`.

**Step 5: contradiction.** By (5.2), `div T_j -> 0` in `H^{-1}(Σ)`. Since `div` is elliptic and has no kernel on trace-free symmetric tensors on the sphere, `‖T_j‖ <= C‖div T_j‖_{H^{-1}(Σ)} -> 0`. So `‖S_j‖/δ_j -> 0` (`u_j -> 1`), and `‖w_j‖/δ_j = ‖v_j‖ -> 0`. This contradicts the definition of `δ_j`. So the first statement of Theorem N is true.

A flat exterior has `m = 0`, and by Theorem 1 it exists only if `F` is injective on `B̄`. This is the second statement. ∎

**Proof of Corollary N.** By Theorem Q and Theorem P, `cd² <= m_S(F_d) <= Cd²`. Let `𝒱`, `m_0` be as in Theorem N for `F_0` and `Λ`. For small `d`, `F_d ∈ 𝒱`, `Cd² < m_0`, and `F_d` is not injective. So `F_d` has no static vacuum (S)-exterior with `|A_M| <= Λ` on `∂M` and mass `<= Cd²`; in particular none with mass `m_S(F_d)`. ∎

## D.6 The two sheets at a contact point: proof of Proposition 7

We keep the situation of Section 5. It is enough to treat one contact point; we write `p^±` for `p_i^±` and choose the coordinates of `R^3` such that `y_i = 0`, `n(p^+) = e_3`, `n(p^-) = -e_3` (for `F_0`). `y' = (y_1,y_2)`. Let `E_a = (dF_j)^{-1}∂_a`, the `b_j`-parallel fields on `B̄`; `E_a = ∇F_j^a`.

**6.1. Notation.** There are `ϱ_0, c_1 ∈ (0,1)`, which depend only on `F_0`, such that for large `j` the set `F_j^{-1}({|y'| <= 3ϱ_0, |y_3| <= c_1})` consists of two disjoint compact neighbourhoods `V^±` of `p^±` in `B̄`, and `F_j` maps them diffeomorphically onto

    { |y'| <= 3ϱ_0 , -c_1 <= y_3 <= h^+(y') }   and   { |y'| <= 3ϱ_0 , h^-(y') <= y_3 <= c_1 } ,

where the functions `h^± = h_j^±` converge in `C^∞` to functions `h_0^±` with `h_0^±(0) = 0`, `dh_0^±(0) = 0`, `h_0^+ <= h_0^-`; `|h^±| <= c_1/4`. For `0 < ϱ <= ϱ_0` let `Σ^±_{3ϱ} = {x ∈ Σ ∩ V^± : |F_j'(x)| < 3ϱ}`. On `Σ^±_{3ϱ}`, `n = ±E_3 + O(ϱ)`, and in the coordinates `x̂ = F_j'(x)` the metric is `δ_{ab} + O(ϱ²)`. Here and below `O(ϱ)` stands for quantities that are bounded by `Cϱ` for all `j >= j(ϱ)`, with `C` independent of `ϱ` and `j`.
For points `x,z` of `V^+` (or of `V^-`) let `|x-z| = |F_j(x)-F_j(z)|`. For `0 < r <= r_0` let `Ω_r(x)` be the set of the points `z ∈ B` near `x` with `|F_j(z)-F_j(x)| < r`. We fix `r_0` (depending only on `F_0`) so small that for all `x ∈ V^±`, `r <= r_0` the domain `Ω_r(x)` is star-shaped with respect to a ball of radius `r/8` (centred at a distance about `r/2` from `x` on the inner side of `Σ`, or at `x` if `x` is far from `Σ`); so the Poincaré inequality holds on `Ω_r(x)` with the constant `Cr`, uniformly in `x`, and `|Ω_r(x)| >= cr³`. We choose `ϱ_0`, `c_1` so small that the diameters of `V^±` are at most `r_0/4`.

**Lemma 8 (Lipschitz coordinates).** *There is `ε_1 > 0`, and for every `ε ∈ (0,ε_1)` there is `j(ε)`, such that for `j >= j(ε)` there are a set `𝒢 ⊂ V^+ ∪ V^-` and a map `L: V^+ ∪ V^- -> R^3` with*
(i) *`vol((V^+∪V^-) \ 𝒢) <= C_εδ_j⁴` and `area(Σ ∩ (V^+∪V^-) \ 𝒢) <= C_εδ_j^{8/3}`;*
(ii) *`𝒢 ⊂ {x ∈ G_{0.2} : f(x) < 0.1}`, so `χ_j = 1` near every point of `𝒢`, and `|∇ℓ_a - E_a| <= Cε` on `𝒢`;*
(iii) *`L = ℓ_j` on `𝒢`; `|L - F_j| <= Cε`; and `L - F_j` is Lipschitz with the constant `Cε` on `V^+` and on `V^-`.*

*Proof.* Let `f̃ = min(f,0.2)` on `G_{0.2}`, `f̃ = 0.2` on the rest of `N_j`; this function is continuous. Let `X_a^c` be the components of `X_a` with respect to `E_c`, and `Q² = |∇χ_j|² + |∇f̃|² + Σ|dX_a^c|²` on `B`. By Lemma 3(i), (2.2) and (5.1), `∫_BQ² <= Cm_j <= Cδ_j²`. Put

    𝒢 = { x ∈ V^+∪V^- : ∫_{Ω_r(x)}Q² <= ε²r^{3/2} for all 0 < r <= r_0 } .

(i) For large `j` the condition is true for `r = r_0`, and for each `x ∉ 𝒢` there is `r_x < r_0` with `∫_{Ω_{r_x}(x)}Q² > ε²r_x^{3/2}`. By Vitali's covering lemma, applied in `R^3` to the balls with the centres `F_j(x)`, for `V^+` and `V^-` separately, there are disjoint sets `Ω_{r_i}(x_i)` of this kind such that the complement of `𝒢` is covered by the balls with the same centres and the radii `5r_i`. So `Σr_i^{3/2} <= Cε^{-2}δ_j²`, and `Σr_i³ <= (Σr_i^{3/2})² <= C_εδ_j⁴`, `Σr_i² <= (Σr_i^{3/2})^{4/3} <= C_εδ_j^{8/3}`.
(ii) Let `x ∈ 𝒢` and let `q` be one of the functions `χ_j`, `f̃`, `X_a^c`; let `q_r` be its mean value on `Ω_r(x)` and `q_∞ = 1, 0, δ_{ac}`, respectively. By the Poincaré inequality

(6.1) `( |Ω_r(x)|^{-1}∫_{Ω_r(x)}|q - q_r|² )^{1/2} <= Cr( r^{-3}∫_{Ω_r(x)}Q² )^{1/2} <= Cε r^{1/4}` ,

so `|q_r - q_{r/2}| <= Cεr^{1/4}`, and by summation `|q_r - q_{r_0}| <= Cε`. By Lemma 3(ii), `q_{r_0} -> q_∞` for `j -> ∞`, uniformly in `x`. So `|q_r - q_∞| <= Cε` for all `r <= r_0`, `j >= j(ε)`. Since `f̃` is continuous, `f̃(x) <= Cε < 0.1`. Hence `x ∈ G_{0.2}`, `f(x) < 0.1`, `χ_j = ζ(f) = 1` near `x`, the functions `X_a^c` are continuous at `x`, and `|X_a^c(x) - δ_{ac}| <= Cε`.
(iii) Let `D_a = ℓ_a - F_j^a` on `G_{0.2} ∩ (V^+∪V^-)`, `x ∈ 𝒢`, `r <= r_0`, and for `c ∈ R` let `q^{(c)} = χ_jψ_r(D_a - c)` with `ψ_r(s) = r arctan(s/r)` (`q^{(c)} = 0` where `χ_j = 0`). Then `|∇q^{(c)}| <= 2r|∇χ_j| + |X_a - E_a| + C|1 - χ_j| + Cμ_j` (the gradients `∇ℓ_a`, `∇χ_j` belong to `ĝ_j`, and `E_a` to `b_j`; the last term accounts for this, and `μ_j <= m_j² <= ε` for `j >= j(ε)`; the same remark applies to the functions `q` in the proof of Lemma 3(iii)). By (6.1) and the estimates after it, the quadratic mean of the right side over `Ω_r(x)` is at most `Cε`. Choose `c = d_r(x)` such that the mean value of `q^{(c)}` on `Ω_r(x)` vanishes. By the Poincaré inequality the quadratic mean of `q^{(c)}` is at most `Cεr`. So for given `θ ∈ (0,1)` we have outside a subset of `Ω_r(x)` of measure `<= θ|Ω_r(x)|`: `χ_j >= ½`, `|q^{(c)}| <= C_θεr`, and hence `|D_a - d_r(x)| <= C_θεr` if `ε` is small. We fix `θ` so small that for all `x,z ∈ V^+` (or `V^-`) and `r' ∈ [r/2,r]` with `Ω_{r'}(z) ⊂ Ω_r(x)` the corresponding subsets of full measure up to `θ` intersect. This gives `|d_r(x) - d_{r/2}(x)| <= Cεr`. Since `D_a` is continuous at `x` and `χ_j = 1` near `x`, `d_r(x) -> D_a(x)` for `r -> 0`. So `|d_r(x) - D_a(x)| <= Cεr`. Now let `x,z ∈ 𝒢` be two points of `V^+` (or of `V^-`), `r = |x-z| <= r_0/4`. `Ω_r(z) ⊂ Ω_{2r}(x)`, so `|d_r(z) - d_{2r}(x)| <= Cεr`, and `|D_a(x) - D_a(z)| <= Cε|x-z|`. Moreover `|D_a(x)| <= |d_{r_0}(x)| + Cε <= Cε` for large `j`, because `χ_jmin(1,|ℓ_j - F_j|) -> 0` in `L^2(B)` by Lemma 3(iii) (`𝖤_j -> id`). A Lipschitz function on a subset can be extended with the same constant and the same bounds (McShane). Let `L = F_j + (` extension of `D)`. ∎

**6.2. The choice of ε.** From now on `ϱ ∈ (0,ϱ_0]` is small, `ε = ϱ²`, and `j` is large depending on `ϱ`; `𝒢`, `L` belong to this `ε`. Let `λ^±` be the first two components of `L`, restricted to `Σ^±_{3ϱ}`. In the coordinates `x̂ = F_j'(x)` the map `λ^±` is the identity plus a map that is bounded by `Cϱ²` and Lipschitz with the constant `Cϱ²`. So for small `ϱ`, `λ^±` is a bi-Lipschitz map onto its image, which contains `D_{2ϱ} = {x' ∈ R² : |x'| < 2ϱ}`. Let `σ^±: D_{2ϱ} -> Σ^±_{3ϱ}` be its inverse. Under `σ^±`, `dA = (1 + O(ϱ²))dx'`, and almost everywhere on `Σ^±_{3ϱ}`

(6.2) `dλ^±_b = dF_j^b + O(ϱ²)` ,  `b = 1,2`, where `dF_j^b(X) = <E_b^T,X>` for tangent vectors `X` of `Σ`.

On `𝒢 ∩ Σ^±_{3ϱ}`, `λ^± = ℓ' := (ℓ_1,ℓ_2)` (`ℓ = ℓ_j`).

**Lemma 9 (length of the fibres).** *For `x' ∈ D_{2ϱ}` let `𝓁_j(x')` be the measure of the fibre of `ℓ'` in the interior of `M_j` over `x'`:*

    𝓁_j(x') = ∫_{|s| < c_1/2} #{ z ∈ int M_j ∩ G_{0.2} : ℓ(z) = (x',s) } ds .

*There is a set `𝓑 = 𝓑_j ⊂ D_{2ϱ}` of measure `<= C_ϱδ_j⁴` such that `𝓁_j <= Cϱ²` on `D_{2ϱ} \ 𝓑`.*

*Proof.* `#{z ∈ N_j ∩ G_{0.2}: ℓ(z) = y} = h_{0.2}(y)`, and by (2.3), (5.1) `∫|h_{0.2} - 1| <= Cδ_j⁶`. So outside a set of measure `<= C_ϱδ_j⁶` of points `x'` we have `∫_{|s|<c_1/2}h_{0.2}(x',s)ds <= c_1 + ϱ²`. From this we subtract the part of the fibre that lies in `B`. `L` is on `V^±` the map `F_j` followed by a perturbation of the identity which is bounded by `Cϱ²` and has the Lipschitz constant `Cϱ² < 1`. So `L` is injective on `V^+` and on `V^-`, and `L(V^±)` contains all points of `F_j(V^±)` whose distance from the boundary of `F_j(V^±)` is larger than `Cϱ²` (Brouwer). So for `|x'| < 2ϱ` the set `{s : |s| < c_1/2, (x',s) ∈ L(V^+) ∪ L(V^-)}` has measure `>= c_1 - max(0,h^-(x') - h^+(x')) - Cϱ² >= c_1 - Cϱ²` for `j >= j(ϱ)`. By Lemma 8(i) `L((V^+∪V^-)\𝒢)` has volume `<= C_ϱδ_j⁴`; so outside a set of measure `<= C_ϱδ_j⁴` its intersection with the line over `x'` has length `<= ϱ²`. On `𝒢`, `L = ℓ_j` and `𝒢 ⊂ G_{0.2} ∩ B̄`; `ℓ(Σ ∩ 𝒢)` is a null set. So outside these exceptional sets `𝓁_j(x') <= c_1 + ϱ² - (c_1 - Cϱ²) + ϱ²`. ∎

**Lemma 10.** *Let `q_j = ω_j∘σ^+ + ω_j∘σ^-` on `D_{2ϱ}`. Then `limsup_{j->∞} δ_j^{-2}∫_{D_{2ϱ}}q_j² dx' <= Cϱ`.*

(On both sheets `ν` points into `M_j`. So `ω_j∘σ^+` and `-ω_j∘σ^-` are the derivatives of `u_j` in nearly the same direction, at the two ends of a short fibre.)

*Proof.* On `G_{0.2} ∩ M_j` let `Y` be the vector field with `ι_Y dvol = dℓ_1∧dℓ_2` (metric `g_j`; the orientation of `N_j` is the one for which `ℓ_j` preserves the orientation on `G_{0.2}`). Then

    div Y = 0 ,   Y(ℓ_1) = Y(ℓ_2) = 0 ,   |Y| <= C ,   |∇Y| <= C( |∇²ℓ_1| + |∇²ℓ_2| ) .

(Here `∇` belongs to `g_j`. The Hessian of `ℓ_i` for the metric `ĝ_j`, for which `ℓ_i` is harmonic, differs from it by at most `|Γ(ĝ_j) - Γ(ḡ_j)||∇ℓ_i|`, and the integral of the square of this difference is `O(μ_j²)` by 2.1(b). So the bounds of Section 2 for the Hessians hold for both metrics.)

Let `θ ∈ C_c^∞((-c_1/2,c_1/2))` with `θ = 1` on `[-c_1/3,c_1/3]`, and let `ψ` be a Lipschitz function on `R²` with support in `D_{2ϱ}`. `Y(ψ(ℓ')) = 0`. So the divergence theorem for the field `χ_jψ(ℓ')θ(ℓ_3)Y(u_j)Y` on `M_j` gives (`u = u_j`, `χ = χ_j`)

(6.3) `-∫_Σχψ(ℓ')θ(ℓ_3)Y(u)<Y,ν>dA = ∫_{M_j}ψ(ℓ'){ χθ(ℓ_3)( ∇²u(Y,Y) + <∇_YY,∇u> ) + Y(u)( θ(ℓ_3)Y(χ) + χθ'(ℓ_3)Y(ℓ_3) ) }dvol` .

(6.3) is true for all bounded Borel functions `ψ` with support in `D_{2ϱ}`: approximate `ψ` boundedly and almost everywhere by Lipschitz functions; `ℓ'` is a submersion on `M_j ∩ G_{0.2}`, and `<Y,ν>dA` is the pull-back of `dx_1∧dx_2` by `ℓ'|_Σ`; so preimages of null sets do not contribute.
Let `K >= 1`, and let `ψ = q_j` on the set of the points of `D_{2ϱ} \ 𝓑` with `|q_j| <= K`, `ψ = 0` elsewhere. `‖ψ‖_{L^2} <= ‖q_j‖_{L^2} <= Cδ_j`, `|ψ| <= K`.

*The right side of (6.3).* By the change of variables `y = ℓ(z)` and Lemma 9,

    ∫_{M_j∩G_{0.2}∩{|ℓ_3|<c_1/2}} ψ(ℓ')² dvol <= C∫ψ²𝓁_j dx' <= Cϱ²‖ψ‖²_{L^2} .

So the right side is at most

    Cϱ‖ψ‖_{L^2}( ‖∇²u_j‖_{L^2(M_j)} + ‖∇u_j‖_{L^2(M_j)} ) + CK‖∇u_j‖_{L^2(M_j)} ( ∫( χ_j²Σ_a|∇²ℓ_a|² + |∇χ_j|² ) )^{1/2} ,

where the last integral extends over the part of `M_j` with `|ℓ'| <= 2ϱ`, `|ℓ_3| <= c_1/2`, `χ_j > 0`, which has bounded volume. By (5.5), (5.6), Lemma 3(i) and (5.1) this is `<= Cϱδ_j² + C_Ko(δ_j²)`.

*The left side of (6.3).* Let `Σ_*` be the set of the points of `Σ` with `χ_j > 0`, `|ℓ'| < 2ϱ`, `|ℓ_3| < c_1/2`. A point of `Σ_*` that does not belong to `V^+∪V^-` satisfies `|ℓ_j - F_j| >= min(ϱ_0,c_1/2)`. Since `𝖤_j -> id`, the set of these points with `χ_j >= ½` has area `<= Cm_j²` by Lemma 3(iii), and the set of those with `χ_j < ½` has area `<= Cm_j²` by Lemma 3(ii) (norms of `L^4(Σ)`); `m_j² <= Cδ_j⁴`. The points of `Σ_* ∩ (V^+∪V^-) \ 𝒢` form a set of area `<= C_ϱδ_j^{8/3}` by Lemma 8(i). The remaining points belong to `𝒢 ∩ (Σ^+_{3ϱ}∪Σ^-_{3ϱ})`, because there `|F_j'| <= |ℓ'| + Cϱ² < 3ϱ`. The contribution of the two exceptional sets is at most `CK∫|∇u_j| <= CKδ_j(C_ϱδ_j^{8/3})^{1/2} = o(δ_j²)`, and for the same reason we may afterwards integrate over the whole sets `Σ^±_{3ϱ}` with `ψ(λ^±)` in place of `ψ(ℓ')`. On `𝒢 ∩ Σ^±_{3ϱ}`: `χ_j = 1`, `θ(ℓ_3) = 1`, `Y = E_3 + O(ϱ)`, `ν = n = ±E_3 + O(ϱ)`; so `Y(u)<Y,ν> = ω_j + O(ϱ)( |ω_j| + |∇_Σu_j| )`. Hence the left side of (6.3) is

    -Σ_±∫_{Σ^±_{3ϱ}}ψ(λ^±)ω_j dA + O(ϱ)‖ψ‖_{L^2}( ‖ω_j‖ + ‖∇_Σu_j‖ ) + o(δ_j²) = -∫_{D_{2ϱ}}ψq_j dx' + O(ϱ)δ_j² + o(δ_j²) .

Together: `∫ψq_j = ∫_{{|q_j| <= K} \ 𝓑}q_j² <= Cϱδ_j² + C_{K,ϱ}o(δ_j²)`. By (5.4) `∫q_j⁴ <= C‖ω_j‖⁴_{L^4(Σ)} <= Cδ_j²`. So `∫_{|q_j|>K}q_j² <= CK^{-2}δ_j²` and `∫_𝓑q_j² <= |𝓑|^{1/2}(∫q_j⁴)^{1/2} <= C_ϱδ_j³`. Let first `j -> ∞` and then `K -> ∞`. ∎

**Lemma 11.** *Let `s^±` be the symmetric matrices `s^±_{ab} = (u_jS_j)(E_a^T,E_b^T)∘σ^±`, `a,b ∈ {1,2}`, on `D_{2ϱ}`. Then `limsup_{j->∞} δ_j^{-2}∫_{D_ϱ}|s^+ + s^-|² dx' <= Cϱ`.*

*Proof.* Let `𝒮 = s^+ + s^-`, `T̃ = u_jS_j`. Let `ξ = (ξ_1,ξ_2) ∈ H^1_0(D_{2ϱ},R²)`. On `Σ^±_{3ϱ}` put `Ξ = Σ_{a=1,2}(ξ_a∘λ^±)E_a^T`; this field belongs to `H^1` and has support in the closure of `σ^±(D_{2ϱ})`. By (1.1), for both sheets

    ∫_Σ<T̃,∇Ξ> = ∫_Σω_j div Ξ + ∫_ΣA_F(∇u_j,Ξ) .

`∇_XE_a^T = -<E_a,n>A_F(X)`, because `E_a` is parallel. With (6.2) and `<E_a^T,E_b^T> = δ_{ab} - <E_a,n><E_b,n> = δ_{ab} + O(ϱ²)`

    <T̃,∇Ξ> = Σ_{a,b}(∂_bξ_a)∘λ^± T̃(E_a^T,E_b^T) - Σ_a(ξ_a∘λ^±)<E_a,n><T̃,A_F> + O(ϱ²)|(∂ξ)∘λ^±||T̃| ,
    div Ξ = (div ξ)∘λ^± - Σ_a(ξ_a∘λ^±)<E_a,n>H + O(ϱ²)|(∂ξ)∘λ^±| .

We add the equations of the two sheets and change the variables:

(6.4) `| ∫_{D_{2ϱ}}( Σ_{a,b}∂_bξ_a𝒮_{ab} - q_j div ξ )dx' | <= ( Cϱ + o(1) )δ_j‖∂ξ‖_{L^2}` .

Here the terms with undifferentiated `ξ_a` are integrals over `Σ` of `ξ_a∘λ^±` times `δ_j` times one of the functions `<E_a,n><T_j,A_F>`, `<E_a,n>Hp_j`, `A_F(∇v_j,E_a^T)`. These functions tend to 0 weakly in `L^2(Σ)`, and the functions `ξ_a∘λ^±`, extended by 0, are bounded in `H^1(Σ)` by `C‖∂ξ‖_{L^2}`; because of the compact embedding of `H^1(Σ)` in `L^2(Σ)` the integrals are `o(δ_j)‖∂ξ‖_{L^2}`, uniformly in `ξ`.

Let `𝒮^0` be the trace-free part of `𝒮`. Since `Σ_{a=1}^3E_a^T⊗E_a^T` is the inverse metric of `Σ` and `tr T̃ = 0`, `|tr s^±| = |T̃(E_3^T,E_3^T)∘σ^±| <= Cϱ²|T̃∘σ^±|`, so `‖𝒮 - 𝒮^0‖_{L^2} <= Cϱ²δ_j`. Let `η ∈ C_c^∞(D_{2ϱ})`, `0 <= η <= 1`, `η = 1` on `D_ϱ`, `|∇η| <= C/ϱ`, and `N = η𝒮^0`, extended by 0 to `R²`. There is a function `ζ: R² -> R²` with

    ∂_aζ_b + ∂_bζ_a - δ_{ab}div ζ = N_{ab} ,   ‖∂ζ‖_{L^2(R²)} <= C‖N‖_{L^2} ,   ‖ζ‖_{L^2(D_{2ϱ})} <= Cϱ‖N‖_{L^2} :

with `z = x_1 + ix_2` the equation is `2∂_{z̄}(ζ_1+iζ_2) = N_{11} + iN_{12}`, which is solved by the Cauchy transform. In (6.4) let `ξ = ηζ`; `‖∂ξ‖_{L^2} <= C‖N‖_{L^2}`. Since `𝒮` is symmetric, `Σ∂_bζ_a𝒮_{ab} = ½<N,𝒮^0> + ½div ζ tr 𝒮`, and `η<N,𝒮^0> = |N|²`. So

    ½∫|N|² <= ( C‖q_j‖_{L^2(D_{2ϱ})} + (Cϱ + o(1))δ_j )‖N‖_{L^2} + | ∫_{D_{2ϱ}}Σζ_a∂_bη 𝒮_{ab}dx' | .

The last integral is a sum of integrals over `Σ^±_{3ϱ}` of `(ζ_a∂_bη)∘λ^± T̃(E_a^T,E_b^T)` with respect to the measure `(1 + O(ϱ²))dA`. The error term is at most `Cϱ²·ϱ^{-1}‖ζ‖_{L^2(D_{2ϱ})}‖T̃‖ <= Cϱ²δ_j‖N‖_{L^2}`, and the integral with respect to `dA` is `o(δ_j)‖N‖_{L^2}` for fixed `ϱ`, because `(ζ_a∂_bη)∘λ^±` is bounded in `H^1(Σ)` by `C_ϱ‖N‖_{L^2}` and `T_j ⇀ 0`. So `‖N‖_{L^2} <= C‖q_j‖_{L^2(D_{2ϱ})} + (Cϱ + o(1))δ_j`, and the assertion follows from Lemma 10. ∎

**Proof of Proposition 7.** Let `U_{j,ϱ}` be the union of the sets `σ^+(D_ϱ) ∪ σ^-(D_ϱ)` for all contact points. By 6.2 it has the required position. `p_j<T_j,S_j> = δ_j^{-2}ω_ju_j|S_j|²`, and `|u_jS_j|²∘σ^± = (1 + O(ϱ))|s^±|²`, because `|T̃|² = Σ_{a,b=1}^3T̃(E_a^T,E_b^T)²` and `|E_3^T| = O(ϱ)`. Put `ω^± = ω_j∘σ^±`. Since `|S_j| <= C`, `∫_Σ|ω_j||S_j|² <= C‖ω_j‖‖S_j‖ <= Cδ_j²`. So for one contact point

    ∫_{σ^+(D_ϱ)∪σ^-(D_ϱ)}p_j<T_j,S_j>dA = δ_j^{-2}∫_{D_ϱ}( ω^+|s^+|² + ω^-|s^-|² )dx' + O(ϱ) + o(1) ,
    ω^+|s^+|² + ω^-|s^-|² = q_j|s^-|² + ω^+<s^+ + s^-,s^+ - s^-> .

As `|s^±| <= C`, the last integral is at most `C‖q_j‖_{L^2(D_ϱ)}‖s^-‖_{L^2} + C‖ω^+‖_{L^2}‖s^+ + s^-‖_{L^2(D_ϱ)} <= (Cϱ^{1/2} + o(1))δ_j²` by Lemmas 10 and 11. ∎

---

# Part E. Proof of Theorem N⁺

Reading: (S). Of the no-horizon condition only (E) of Part A is used (`M` orientable, no finite union of disjoint embedded stable minimal spheres in the interior of `M` encloses `∂M`), as in Theorem N. (For exteriors with (U) that are not orientable see Part G.) Notation, identities (1.1)-(1.5), Lemmas 1-6, Sections 4.1-4.3 and formula (4.2) are those of Part D; they are quoted as "N.(1.1)", "Lemma N.5", and so on. The quoted parts of Part D use neither its pinching condition (H3), which occurs only in Step 4 of Section 5 there, nor the bound `Λ`. Lemmas, formulas and sections without the letter N belong to this part.

## E.0 Statement

### E.0.1 Hypotheses on F_0
`F_0: B̄ -> R^3` is a smooth immersion, injective on the open ball `B` but not on `B̄`, with

(H1) `H > 0` on `Σ`;
(H2) *nondegenerate contact:* if `p ≠ q` are points of `Σ` with `F_0(p) = F_0(q)`, then the sum `Ĝ = A_{F_0}(p) + A_{F_0}(q)` is positive definite. (Both forms are regarded as quadratic forms on the common tangent plane `dF_0(T_pΣ) = dF_0(T_qΣ)`.)

At a contact point the two sheets have opposite outer normals, because `F_0` is injective on `B`; so they are tangent, and a contact point has exactly two preimages. Near `F_0(p)` the sheets are graphs over the common tangent plane, and the distance between them is `½Ĝ(x,x) + O(|x|³)`. So contact points are isolated, and there are finitely many, `y_1,…,y_k`, with `F_0^{-1}(y_i) = {p_i^+,p_i^-}`. In particular (H2) of Theorem N holds; the pinching condition (H3) of Theorem N is not assumed.

*Examples.* Two strictly convex caps (any principal curvatures `> 0`). The round end cap of a tube of radius `a` that touches the side of the tube (principal curvatures `0, 1/a`).

**Theorem N⁺.** *Let `F_0` satisfy (H1), (H2), and let `θ ∈ (0,1)`. There are `m_0 > 0` and a neighbourhood `𝒱` of `F_0` in `C^∞(B̄,R^3)` such that for all `F ∈ 𝒱`: every static vacuum exterior `(M,g,u)` of `F` with (S), with `m_ADM(g) <= m_0` and with*

    u >= θ   on ∂M

*is flat, `u = 1`. If `F` is not injective, there is no such exterior.*

**Corollary N⁺.** *Let `F_d`, `0 < d < d_0`, be a family as in Theorem Q whose limit `F_0` satisfies (H1), (H2), with `F_d -> F_0` in `C^∞` and `h_r(F_d) >= c_1d`. Then `cd² <= m_S(F_d) <= Cd²` for small `d`, and for every `θ > 0` there is `d_θ > 0` such that for `0 < d < d_θ` the infimum `m_S(F_d)` is not attained by any static vacuum (S)-exterior with `u >= θ` on `∂M`.* So if it is attained by static vacuum (S)-exteriors `(M_d,g_d,u_d)` for a sequence `d -> 0`, then `min_{∂M_d}u_d -> 0`.

*Relation to Theorem N.* If `|A_M| <= Λ` on `∂M`, `F` is close to `F_0` and the mass is small, then `u >= ½` on `∂M` by Lemma N.6. (The proof of Lemma N.6 uses only (H1) and the finiteness of the contact set.) So Theorem N⁺ contains Theorem N, without the pinching condition (H3).

### E.0.2 The contradiction sequence
Suppose that the first statement is false. Then there are `F_j -> F_0` in `C^∞` and static vacuum exteriors `(M_j,g_j,u_j)` of `F_j` with (S), not flat, with `m_j = m_ADM(g_j) -> 0` and `u_j >= θ` on `Σ`. By the maximum principle `u_j >= θ` on `M_j`. We work with this sequence up to the end; we pass to subsequences without mention, and we often omit the index `j`. `C, c > 0` are constants that do not depend on `j`; they may depend on `F_0` and `θ`. `o(1)` is a quantity that tends to 0 for `j -> ∞`. As before `w = u - 1`, `ω = u_ν`, `S = A_M - A_F`, `𝒦 = ½|S|² + <S,A_F>`; `∇` without index on `Σ` is the tangential gradient. `m_j > 0` by Theorem 1.

## E.1 Estimates without a bound for the second fundamental form

**Lemma 1.** *(i) `sup_{M_j}u_j <= C`. (ii) `∫_Σ( |S_j|² + ω_j² + |∇u_j|² + w_j² )dA =: δ_j² -> 0`. (iii) `m_j <= Cδ_j²` and `∫_{M_j}|∇w_j|² <= Cδ_j²`. (iv) `v_j = w_j/δ_j`, `p_j = ω_j/δ_j`, `T_j = u_jS_j/δ_j` tend to 0 weakly in `L^2(Σ)`, `∇v_j -> 0` weakly in `L^2(Σ)`, and `v_j -> 0` strongly in `L^2(Σ)`.*

*Proof.* *Step 1: bounds after a normalisation.* Let `s = s_j = 1/max(1,‖u_j‖_{L^1(Σ)})`, `û = su`, `ω̂ = sω`. Since `𝒦 >= ¼|S|² - |A_F|²`, N.(4.2) and `∫_Σω = 4πm_j` (N.4.1) give

(1.1) `∫_Σ û|S|² <= C` .

So `ûS` and `û𝒦` are bounded in `L^1(Σ)`, hence in `W^{-1,q}(Σ)` for `1 < q < 2`. By N.(1.1) and Codazzi's equation `div A_F = dH`

(1.2) `dω̂ = div(ûS) + div(ûA_F) - û dH` ,

so `dω̂` is bounded in `W^{-2,q}(Σ)`, and since the mean value of `ω̂` tends to 0, `ω̂` is bounded in `W^{-1,q}(Σ)`. By N.(1.2) `Δû = û𝒦 - Hω̂` is bounded in `W^{-1,q}(Σ)`, so `û` is bounded in `W^{1,q}(Σ)` for every `q < 2` and in `L^p(Σ)` for every `p < ∞`. By Hölder's inequality `‖ûS‖_{L^q} <= (∫û|S|²)^{1/2}(∫û^{q/(2-q)})^{(2-q)/2q} <= C_q` for `q < 2`, and by (1.2) `‖ω̂‖_{L^q} <= C_q`, `1 < q < 2`. Since

    Δû >= û(½|S|² - |S||A_F|) - H|ω̂| >= -½|A_F|²û - H|ω̂| ,

and the right side is bounded in `L^q`, `q > 1`, we get `sup_Σû <= C`. Now `|ûS|² <= Cû|S|²`, so `ûS` is bounded in `L^2(Σ)`, by (1.2) `ω̂` is bounded in `L^2(Σ)`, and `∫|∇û|² = -∫û(û𝒦 - Hω̂) <= C`. By N.(1.4), multiplied by `s²`, `∫_{M_j}|∇û|² <= C`.

*Step 2: limits.* For a subsequence `s_j -> s_∞`, `û_j -> û_∞` weakly in `H^1(Σ)` and strongly in `L^p(Σ)`, `p < ∞`, `ω̂_j ⇀ p̂`, `û_jS_j ⇀ Ŝ` weakly in `L^2(Σ)`. The argument "The static equation" in the proof of Lemma N.6 applies word for word (it uses only that the factors `∇û_j`, `ω̂_j`, `û_jS_j` converge weakly in `L^2(Σ)`, `|û_j| <= C` and `∫_{M_j}|∇û_j|² <= C`), and gives `û_∞ = s_∞`, `p̂ = 0`, `Ŝ = 0`. If `‖u_j‖_{L^1} > 1` for infinitely many `j`, then `s_∞|Σ| = lim‖û_j‖_{L^1} = 1`; otherwise `s_∞ = 1`. So `s_∞ > 0`. Hence `sup_Σu_j <= C`, which is (i) by the maximum principle, `u_j -> 1` in `L^p(Σ)`, and `ω_j ⇀ 0`, `u_jS_j ⇀ 0` weakly in `L^2(Σ)`. By N.(4.2)

    ½∫_Σu_j|S_j|²/H = 4πm_j + ∫_Σu_jΔ_Σ(1/H) - ∫_Σu_j<S_j,A_F>/H -> 0 .

Since `u_j >= θ`, `S_j -> 0` in `L^2(Σ)`. By (1.2) (with `s = 1`) and `u_j -> 1` in `L^2`, `dω_j -> 0` in `H^{-1}(Σ)`, so `ω_j -> 0` in `L^2(Σ)`. Finally `∫|∇u_j|² = -∫w_j(u_j𝒦_j - Hω_j) -> 0`. This proves (ii).

*Step 3: (iii), (iv).* `m_j <= Cδ_j²` by N.4.1. By N.(1.4) `∫_{M_j}|∇w_j|² <= C∫w_j² + C sup|w_j|∫|S_j|² + C‖w_j‖‖S_j‖ <= Cδ_j²`. So `v_j` is bounded in `H^1(Σ)`, and `p_j`, `T_j` are bounded in `L^2(Σ)`. Let `v, p, T` be weak limits of a subsequence. By N.(1.1), N.(1.2)

(1.3) `div T_j = dp_j - A_F(∇v_j,·)` ,  `Δ_Σv_j + Hp_j = <T_j,A_F> + ½<T_j,S_j>` ,

and `<T_j,S_j> -> 0` in `L^1(Σ)`. So `(v,p,T)` satisfies the linear equations of Lemma N.5 for `F_0`. To get the function `V` of Lemma N.5 we apply Lemma N.4 to `v_j`. Here `|v_j| <= C` is not known, only `sup_{M_j}|v_j| <= C/δ_j <= Cm_j^{-1/2}`. This is sufficient: in the proof of Lemma N.4 the bound for the function is used in two places. (a) `‖v_j∇χ_j‖_{L^2} <= Cm_j^{-1/2}‖∇χ_j‖_{L^2} <= C` by Lemma N.3(i), and the same on `B` for the harmonic extension. So `χ_jv_j` is bounded in `L^6`. (b) The term with `∇χ_j` in the integration by parts is at most `C sup|v_j| ‖∇χ_j‖_{L^2} vol(G_{0.2}\G_{0.1})^{1/2} <= C m_j^{3/2}` by N.(2.3). In the other terms only `χ_jv_j` occurs. So Lemma N.5 gives `v = 0`, `p = 0`, `T = 0`. ∎

*Aim.* We shall prove that the convergence in (iv) is strong, `∫_Σ( |T_j|² + p_j² + |∇v_j|² + v_j² ) -> 0`. This contradicts the definition of `δ_j` and proves the first statement of Theorem N⁺. By Lemma 1(iv) the energy `δ_j^{-2}( |S_j|² + ω_j² + |∇u_j|² )dA` can only be lost by concentration; Sections 2-5 show that this does not happen.

*Notation.* `e = |S|² + ω² + |∇_Σu|²` on `Σ`. `D_r(x)` is the geodesic disc of `(Σ,γ_j)`, `B_r(x)` the ball in `(M_j,g_j)`; `⨍` denotes mean values. For `x ∈ Σ`, `r > 0`

(1.4) `E(x,r) = ∫_{Σ∩B_r(x)}e dA + r^{-1}∫_{M_j∩B_r(x)}|∇u|²dvol` .

(`Σ∩B_r(x)` contains `D_{r'}(x)` for all `r' < r`, and also the points of a second sheet of `Σ` at a distance `< r` from `x`.) The two terms scale in the same way: if all lengths are multiplied by a constant, `E` does not change. By Lemma 1

(1.5) `∫_Σe dA -> 0` ,  `E(x,r) <= C(1 + r^{-1})δ_j²` .

## E.2 Regularity at the scale of the gap

**2.1. The gap.** For `y ∈ Σ` let `c_y(s) = exp_y(sν)` be the normal geodesic in `M_j`, and let `a(y) = a_j(y) ∈ (0,∞]` be the largest number such that `c_y(s)` exists and lies in the interior of `M_j` for `0 < s < a(y)`. If `a(y) < ∞`, then `c_y(a(y)) ∈ Σ` (a normal geodesic can leave the interior only through `Σ`, because `M_j` is complete up to the boundary). `a` is lower semicontinuous. Fix `c_1 = 1/100` and a number `r_0 ∈ (0,1)` that depends only on `F_0` (so small that on discs of radius `10r_0` the metrics `γ_j` are close to flat metrics), and let for `x ∈ M_j`

(2.1) `G(x) = G_j(x) = min{ r_0 , inf_{y∈Σ}( a(y) + c_1d_M(x,y) ) } > 0` .

`G` is Lipschitz with the constant `c_1` for the distance `d_M` of `M_j`, so also for the distance of `Σ`; on `Σ` `G <= a`. For `x ∈ Σ` and `R > 0` let `𝒞_R(x) = {c_y(s) : y ∈ D_R(x), 0 <= s < R}`.

**Lemma 2.** *There is `c_0 ∈ (0,¼)`, and for every `η > 0` there is `j(η)`, such that for `j >= j(η)`, `x ∈ Σ`, `R = c_0G(x)`:*
(i) *`(y,s) -> c_y(s)` is a diffeomorphism from `D_R(x) × [0,R)` onto `𝒞_R(x)`, and `𝒞_R(x) ∩ Σ = D_R(x)`;*
(ii) *`G(x)²|Rm| + G(x)|∇u| <= η` on `𝒞_R(x)`, and `G(x)|S| <= η` on `D_R(x)`.*

*Proof.* We use three known results.

(K1) *Interior estimate* (M. T. Anderson [A01, Theorem 0.2], applied to the static space-time `-u²dt² + g`): there is an absolute constant `K` with `|Rm|(q) <= K d(q,∂M)^{-2}` for every static vacuum `(M,g,u)`. With the gradient estimate for positive harmonic functions (Cheng-Yau) `|∇log u|(q) <= K'd(q,∂M)^{-1}`.

(K2) *Compactness* (Anderson, Katsuda, Kurylev, Lassas, Taylor [AKKLT, Theorems 3.1.1 and 3.2.1]): for Riemannian manifolds with boundary, bounds for `|Ric_M|`, `|Ric_{∂M}|`, the Lipschitz norm of the mean curvature `H`, and lower bounds for the injectivity radius of `∂M`, for the width of normal collars, and for the injectivity radius at interior points `q` on the scale `min(1,d(q,∂M))` give a lower bound for the radius of charts (harmonic in the interior, boundary harmonic at the boundary) in which the metric is bounded in `C^{1,α}`, `α < 1`; hence pointed precompactness in `C^{1,α'}` for `α' < α`. Theorem 3.2.1 is stated for compact manifolds. We use it in the following local form: if the bounds hold at all points of a ball `B_{2λ}(p)`, where for the injectivity radius at an interior point `q` only `inj(q) >= c min(1,d(q,∂M))` is required, then the charts exist at the points of `B_λ(p)`, with a radius that depends also on `λ` (so the radius may depend on the distance from the base point, which is enough for pointed precompactness). This is proved as in [AKKLT, Section 3.2]: one chooses a point `q ∈ B_{2λ}(p)` at which the quotient of the harmonic radius and of the distance to the complement of `B_{2λ}(p)` is (almost) minimal, and rescales so that the harmonic radius at `q` is 1; if the quotient tends to 0, the harmonic radius is `>= ½` on larger and larger balls around `q`, and the limit is `R^3` or a half space as in [AKKLT, Lemma 3.2.2] (if the distance of `q` from `∂M` tends to `∞` in the new scale, then so does the injectivity radius), which is a contradiction for the same reason as there. [Label added during the preparation of this submission: this local form of (K2) is an adaptation of [AKKLT, Section 3.2] that is sketched here, not proved in full.]

(K3) *Unique continuation* for the Cauchy problem for harmonic functions with respect to a metric of class `C^{0,1}`.

*Step 1: a regularity scale.* Fix `η ∈ (0,1/100)`. For `x ∈ Σ` let `ρ(x) = ρ_j(x)` be the supremum of the numbers `r ∈ (0,r_0]` such that (i) holds with `R = r` and

(2.2) `r²|Rm| + r|∇log u| <= η` on `𝒞_r(x)` ,  `r|S| <= η` on `D_r(x)` .

If these conditions hold for `r`, they hold for all smaller numbers; `ρ(x) > 0`. We claim that `ρ_j >= c(η)G_j` on `Σ` for large `j`, with `c(η) > 0`. Otherwise there are (for a subsequence) points `p_j ∈ Σ` with `ρ_j(p_j)/G_j(p_j) -> 0` and `ρ_j(p_j)/G_j(p_j) <= 2 inf_Σ ρ_j/G_j`. We multiply all lengths by `ρ_j(p_j)^{-1}` and keep the notation. So `ρ_j(p_j) = 1`, `G_j(p_j) -> ∞`, the factor `ρ_j(p_j)^{-1}` tends to `∞`, and for every `λ`

    ρ_j(x) >= ½G_j(x)/G_j(p_j) >= ½( 1 - c_1λ/G_j(p_j) ) >= ¼    for x ∈ Σ, d_M(x,p_j) <= λ, j >= j(λ) ,
    a_j(x) >= G_j(x) -> ∞    uniformly for these x .

Since `F_j -> F_0` in `C^∞` and the scaling factor tends to `∞`, the discs `(D_λ(p_j),γ_j)` converge in `C^∞` to flat discs, and `A_{F_j}`, `H_j` and their derivatives tend to 0. The integral `∫_Σ( |S|² + ω² + |∇u|² )dA` is invariant under scaling and tends to 0 by Lemma 1.

*Step 2: bounded geometry.* Let `q ∈ M_j`, `d(q,p_j) <= λ`, `t = d(q,Σ)`, and let `x ∈ Σ` be a nearest point. Then `d(x,p_j) <= 2λ`, and the minimal geodesic from `x` to `q` is normal to `Σ` at `x`, so `q = c_x(t)`. If `t < ¼`, then `q ∈ 𝒞_{1/4}(x)` and `|Rm|(q) <= 16η`, `|∇log u|(q) <= 4η`. If `t >= ¼`, `|Rm|(q) <= 16K`, `|∇log u|(q) <= 4K'` by (K1). On `D_{1/4}(x)` `|S| <= 4η`. In the normal collars `𝒞_{1/4}(x)` the metric is `ds² + γ_s` with `∂_sγ_s = 2A_s`, `∂_sA_s = A_s² - R_s`, `R_s = <R(·,∂_s)∂_s,·>`, so it is uniformly equivalent to the product metric with constants close to 1. So a shortest path of length `< 1/8` that starts at `x` stays in `𝒞_{1/4}(x)`; hence, if `c_y(s) = c_{y'}(s')` with `s,s' < 1/16`, then `y' ∈ 𝒞_{1/4}(y) ∩ Σ = D_{1/4}(y)` and `(y,s) = (y',s')` by (i): the normal collar of width `1/16` is embedded. Moreover balls with centre at the distance `t <= ¼` from `Σ` and radius `t` have volume `>= ct³`, and by the theorem of Cheeger, Gromov and Taylor the injectivity radius at such points is `>= ct`; at the other points of `B_λ(p_j)` it is bounded below by a constant that depends on `λ`, by volume comparison. So (K2) applies. For a subsequence `(M_j,g_j,p_j)` converges in `C^{1,α'}`, uniformly on bounded sets, to a complete connected manifold `(M_∞,g_∞,p_∞)` with boundary.

*Step 3: the limit is flat, and the curvature tends to 0 up to the boundary.* Let `û_j = u_j/u_j(p_j)`. By the Codazzi equation (proof of Lemma N.1), `div S_j = Ric(ν,·)^T` is bounded on bounded subsets of `Σ`, and `S_j` is bounded and trace-free. `div` is elliptic on trace-free symmetric 2-tensors in dimension 2. So `S_j` is bounded in `W^{1,q}_{loc}` for all `q < ∞`, and since `S_j -> 0` in `L^2`, `S_j -> 0` in `C^α_{loc}(Σ)`, `α < 1`. By N.(1.1) the normal derivatives `∂_νû_j`, which are bounded, are bounded in `W^{1,q}_{loc}(Σ)`; as `ω_j -> 0` in `L^2` and `u_j >= θ`, they tend to 0 in `C^α_{loc}(Σ)`. By N.(1.2) `Δ_Σû_j -> 0` in `C^α_{loc}(Σ)`, and as `∇_Σu_j -> 0` in `L^2`, `û_j -> 1` in `C^{2,α}_{loc}(Σ)`. By Schauder's estimates at the boundary for `Δ_{g_j}û_j = 0` in the charts of (K2), `û_j` is bounded in `C^{2,α}` up to the boundary on bounded sets, and converges there in `C^2`, for a subsequence, to a function `û_∞`, which is harmonic for `g_∞` with `û_∞ = 1`, `∂_νû_∞ = 0` on `∂M_∞`. (Each component of `∂M_∞` is a limit of discs of `Σ`, so this holds on all of `∂M_∞`, with a constant `> 0` instead of 1 on other components.) By (K3) `û_∞ = 1`. So `∇²û_j -> 0` and `Ric_{g_j} = û_j^{-1}∇²û_j -> 0` uniformly on bounded sets up to the boundary, and the same is true for `Rm` (dimension 3). Hence `g_∞` is flat, and `∂M_∞` is totally geodesic, because `A_{M_j} = A_{F_j} + S_j -> 0`.

*Step 4: the limit is a half space.* In Fermi coordinates of `∂M_∞` a flat metric with totally geodesic boundary is a product metric. So the double `X` of `M_∞` across `∂M_∞` is a smooth complete flat manifold. Let `Σ_1` be the component of `∂M_∞` that contains `p_∞`. It contains the limit of the discs `(D_λ(p_j),γ_j)`, `λ -> ∞`, so there is a local isometry `R² -> Σ_1`, which is onto because `R²` is complete; it is injective, because the distance in `(Σ,γ_j)` of two points of `D_λ(p_j)` is almost equal to the distance in the limit disc. As `a_j -> ∞` uniformly on bounded sets, the normal geodesics `c_y` of `Σ_1 = R²` in `M_∞` are defined on `[0,∞)`; they do not meet `∂M_∞` for `s > 0` (at a first meeting point the geodesic would either leave `M_∞`, which is excluded by `a_j -> ∞`, or be tangent to `∂M_∞`, and then it would be contained in the totally geodesic boundary for all `s`, but at `s = 0` it is normal). So `Φ(y,s) = c_y(s)` is a local isometry of the half space `R² × [0,∞)` into `M_∞`, and by reflection it extends to a local isometry `R^3 -> X`, which is a covering map because `R^3` is complete. The preimage of `∂M_∞` is `R² × {0}`, and `Φ` is injective there. So a deck transformation is the identity on `R² × {0}`, and hence it is trivial. So `Φ` is an isometry of the half space onto `M_∞`.

*Step 5: contradiction.* By Steps 3, 4 the maps `(y,s) -> c_y(s)` on `D_3(p_j) × [0,3)` converge to the identity of the half space; they are local diffeomorphisms with differential close to an isometry and injective for large `j`, `c_y(s) ∉ Σ` for `0 < s < 3`, and (2.2) holds with `r = 2`. So `ρ_j(p_j) >= 2` for large `j`, a contradiction to `ρ_j(p_j) = 1`.

*Step 6: the constant `c_0`.* Let `c_0 = ½c(1/200)`. Then (i) holds with `R = c_0G(x)` for large `j`. Suppose that (ii) is false for some `η > 0`, for points `x_j ∈ Σ` and infinitely many `j`. Multiply lengths by `G_j(x_j)^{-1}`. On `𝒞_{2c_0}(x_j)` the curvature, `∇log u` and `S` are bounded, and the argument of Step 3, applied on this set (now the scaling factor need not tend to `∞`; the limit Cauchy data on `D_{2c_0}` are those of a flat ball with `u` constant) gives `û_j -> 1` in `C^2`, `Ric -> 0`, `S_j -> 0` uniformly on `𝒞_{c_0}(x_j)`, a contradiction (`u_j <= C`). ∎

*Remark.* In Step 3 we have used the lower bound `u_j >= θ` in order to get that `S_j`, `∂_νû_j`, `∇_Σû_j` tend to 0 in `L^2`. [Added during the preparation of this submission: the lower bound `u_j >= θ` (on `M_j`, by the maximum principle) is also used in Lemma 1 (ii), in Lemmas 4, 5 and 7, in Proposition 11 (`c_∞ >= θ`), in Lemma 12 and in Section 6. Section I.8, Step 2, says how these uses are localised for Corollary C (e).]

**2.2. Tight points.** We call `y ∈ Σ` *tight* if `a(y) = G(y) < r_0`. If `G(x) < r_0`, then the infimum in (2.1) is attained, because `a` is lower semicontinuous. Every point `y` at which it is attained is tight, and

(2.3) `a(y) <= G(x)` ,  `d_M(x,y) <= G(x)/c_1` .

Indeed, if `G(y) < a(y)`, there is `y' ∈ Σ` with `a(y') + c_1d_M(y,y') < a(y)`, and then `a(y') + c_1d_M(x,y') < a(y) + c_1d_M(x,y) = G(x)`, a contradiction. For `κ < r_0` the set of the tight points with `a <= κ` is compact (`a` is lower semicontinuous, `G` is continuous, `G <= a`).

For a set `D ⊂ Σ` on which `a` is finite let `𝒮(D) = {(x,s) : x ∈ D, 0 <= s <= a(x)}`, `Φ(x,s) = c_x(s)` and `σ(x) = c_x(a(x)) ∈ Σ` (the foot point of `x`).

**Lemma 3.** *For every `ε > 0` there are `κ_ε > 0` and `j_ε` with the following property. Let `j >= j_ε`, let `y ∈ Σ` be tight, `τ = a_j(y) < κ_ε`, `D = D_{30τ}(y)`, with geodesic normal coordinates `x` at `y`. Then:*
(i) *`a_j` is finite and smooth on `D`, and there is `l ∈ R²`, `|l| <= c_1 + ε`, with `|a_j(x) - τ - l·x| <= ετ`, `|∇a_j(x) - l| <= ε` on `D`;*
(ii) *`Φ` is a local diffeomorphism on `𝒮(D)`, `B_{20τ}(y) ⊂ Φ(𝒮(D))`, `Φ^*g_j = ds² + γ_s` with `|γ_s - γ_0| <= ε`, and `σ` is a diffeomorphism from `D` onto an open subset of `Σ`;*
(iii) *`τ²|Rm| + τ|∇u_j| + τ|A_s| <= ε` on `𝒮(D)` (`A_s = ½∂_sγ_s`), and `τ|S_j| <= ε` on `D ∪ σ(D)`;*
(iv) *for every point `q = c_y(s)`, `0 <= s <= τ`, there are at most two pairs `(y',s')` with `y'` tight, `0 <= s' <= a_j(y')` and `c_{y'}(s') = q`.*

*Proof.* Suppose that this is false for some `ε`. Then there are (for a subsequence) tight points `y_j` with `τ_j = a_j(y_j) -> 0` for which one of the statements is false. We multiply lengths by `τ_j^{-1}`. Since `G_j(y_j) = 1`, `G_j >= 0.55` on `B_{45}(y_j)`. By Lemma 2, (K1) and (K2) (the assumptions of (K2) are verified as in Step 2 of the proof of Lemma 2, with the collars `𝒞_{c_0/2}(x)`), and since `A_{F_j} -> 0`, the balls `B_{44}(y_j)` converge in `C^{1,α'}` to a ball in a manifold `X` with boundary; as in Step 3 of that proof `û_j -> 1` in `C^2`, `X` is flat with totally geodesic boundary, `Rm -> 0`, `∇u_j -> 0` and `S_j -> 0` uniformly. Let `y_∞` be the limit of `y_j`, and `Σ_1` the component of `∂X` through `y_∞`. It contains a flat disc of radius 40 (the limit of `D_{40}(y_j)`, embedded as in Step 4).
*The sheet above `y_∞`.* The geodesic `c_∞(s)`, `0 <= s <= 1`, the limit of `c_{y_j}`, starts at `y_∞` normally to `Σ_1`, and `c_∞(1) ∈ ∂X`. If it meets `∂X` at some `s_1 ∈ (0,1)`, it is tangent to `∂X` there, and if it is tangent to `∂X` at `s_1 ∈ (0,1]`, it is contained in the totally geodesic boundary, also for `s = 0`, a contradiction. So `c_∞(s)` lies in the interior of `X` for `0 < s < 1` and meets `∂X` transversally at `s = 1`. By the implicit function theorem the limit function `a_∞` of `a_j` is smooth near `y_∞`, and since `X` is flat and `∂X` totally geodesic, it is affine: `a_∞(x) = 1 + l·x`. Since `y_j` is tight, `a_j(x) >= G_j(x) >= 1 - c_1d(x,y_j)`; so `|l| <= c_1`. The same argument shows that the set of the numbers `ϱ <= 40` such that `a_∞ = 1 + l·x` on the disc of radius `ϱ` is open and closed in `(0,40]` (note that `0.6 <= 1 + l·x <= 1.4`). The normal geodesics converge in `C^1` together with their variations (Jacobi fields), because the metrics converge in `C^{1,α'}` and the curvature tends to 0. So (i) is true for large `j`, `Φ` is a local diffeomorphism on `𝒮(D_{30})`, and `γ_s -> γ_0`, `A_s -> 0`.
In the limit `Φ: 𝒮_∞ = {|x| <= 30, 0 <= s <= 1 + l·x} -> X` is a local isometry, and every path in `X` of length `< 25` with initial point `Φ(x_1,s_1)`, `|x_1| <= 1`, can be lifted to `𝒮_∞`. So `B_{20}(y_∞) ⊂ Φ(𝒮_∞)`. `σ` is in the limit a local isometry from the convex flat disc with the metric `|dx|² + (l·dx)²` into the flat boundary, and the corresponding piece of `(Σ,γ_j)` is contained in a disc that converges to a plane disc; so `σ` is the restriction of an injective affine map. This gives (ii) and (iii).
(iv) Let `q̃ = (x_1,s_1)` be a point of `𝒮_∞` with `Φ(q̃) = q`. If `(y',s')` is a pair as in (iv), `s' <= a_j(y') <= 1.5` (since `d(y',y_j) <= s' + 1`, and `a_j(y') = G_j(y')`), then the segment from `q` to `y'` lifts to a straight segment in `𝒮_∞` that starts at `q̃` and ends on the boundary of `𝒮_∞`, orthogonally to it. There are only two such segments, one for each of the two faces. In `M_j`, for large `j`, different pairs are separated by a distance `>= c`, because `Φ` is a local diffeomorphism with uniform constants near `y'`. So there are not more than two pairs. So all statements are true for large `j`, a contradiction. ∎

If `y` is a minimum point in (2.1) for some `x ≠ y`, then `a` has a definite slope at `y`:

(2.4) *There are `κ_1 > 0` and `j_1` such that for `j >= j_1`: if `x ∈ Σ`, and the infimum in (2.1) for `x` is attained at `y ≠ x`, and `a_j(y) < κ_1`, then `|∇a_j(y)| >= c_1/2`.*

*Proof.* Let `τ = a_j(y)`, `d = d_M(x,y) > 0`, and apply Lemma 3 at `y` with `ε = c_1/100`. Suppose that `|∇a_j(y)| < c_1/2`; then `|l| <= c_1/2 + ε`. We have `a(x) >= G(x) = τ + c_1d`, and `a(z) + c_1d_M(x,z) >= τ + c_1d` for all `z ∈ Σ`.
*Case `d > 10τ`.* Let `q` be the point of a shortest path from `y` to `x` with the distance `10τ` from `y`. By Lemma 3(ii) `q = Φ(z,s)` with `d_Σ(z,y) <= 10.5τ`, `0 <= s <= 1.2τ`. So `d_M(x,z) <= d - 8.8τ` and `a(z) <= τ + (c_1/2 + 2ε)10.5τ + ετ`, hence `a(z) + c_1d_M(x,z) <= τ + c_1d + (5.25c_1 + 22ε - 8.8c_1)τ < τ + c_1d`, a contradiction.
*Case `d <= 10τ`.* A shortest path from `y` to `x` can be lifted to a path in `𝒮(D_{12τ}(y))` with the initial point `(y,0)` (proof of Lemma 3). It ends at `(x,0)` or at `(z,a(z))` with `x = σ(z)`, and the metric on `𝒮(D)` is almost flat. In the first case `d_Σ(x,y) <= (1+ε)d` (for large `j`), so `a(x) <= τ + (|l| + ε)(1+ε)d < τ + c_1d` by the estimate for `∇a_j` in Lemma 3(i), a contradiction. In the second case let `h = d_Σ(z,y)`. In the flat limit the distance from `σ(z)` to the first sheet along the normal of the second sheet is at most `(1 + |l|²)a(z)`; so `a(x) <= (1 + c_1² + ε)( τ + (c_1/2 + 2ε)h + ετ )`. On the other hand `x` has the height `a(z) >= 0.8τ`, so `d >= (1-ε)(h² + 0.64τ²)^{1/2} >= (1-ε)(0.8h + 0.48τ)`. So `a(x) < τ + c_1d`, a contradiction. ∎

*Large discs.* Lemma 3(ii) describes only the ball of radius `20a_j(y)`. Let now `y ∈ Σ`, `ϱ > 0` be such that all points of `D_{2ϱ}(y)` are tight with `a_j < κ_ε`, where `ε` is small and `j >= j_ε`. Then

(2.5) `B_ϱ(y) ⊂ Φ( 𝒮(D_{(1+ε)ϱ}(y)) )` ,  `Σ∩B_ϱ(y) ⊂ D_{(1+ε)ϱ}(y) ∪ σ( D_{(1+ε)ϱ}(y) )` .

Indeed, by Lemma 3 (applied at all points of `D_{2ϱ}(y)`) `Φ` is a local diffeomorphism on `𝒮(D_{2ϱ}(y))` that maps the two faces into `Σ` and the interior into the interior of `M_j`, and `Φ^*g_j = ds² + γ_s` with `|γ_s - γ_0| <= ε`. So a path in `M_j` of length `< ϱ` that starts at `y` has a lift with the initial point `(y,0)`, and the lift moves in the horizontal direction by at most `1 + ε` times its length. Moreover, by Lemma 3(iv), `σ` is at most 2 to 1 on the set of the tight points with `a_j < κ_ε`, and it changes areas only by factors close to 1; so `∫_U f∘σ dA <= 3∫_Σf dA` for measurable `f >= 0` and every set `U` of such points.

## E.3 The thin parts of M_j

**3.1. Formulas.** Let `U ⊂ Σ` be open, and let all points of `U` be tight with `a_j < κ_ε`, `j >= j_ε` (Lemma 3; `ε > 0` is small, its value is fixed when it is needed). On `𝒮(U)` we use the metric `Φ^*g = ds² + γ_s`. Let `A_s = ½∂_sγ_s`, `H_s = tr_{γ_s}A_s`, `R_s(X,Y) = <R(X,∂_s)∂_s,Y>`. `A_0 = A_M = A_F + S`. Then

(3.1) `∂_sA_s = A_s² - R_s` ,  `∂_sH_s = -|A_s|² - Ric(∂_s,∂_s)` .

Let `γ_*` be the metric `x -> γ_{a(x)}(x)` on `U`; `∇_*`, `div_*`, `|·|_*` belong to `γ_*`, and `A_a`, `H_a` are the values of `A_s`, `H_s` at `s = a(x)`. Then `σ^*γ = γ_* + da²`. Let `W = (1 + |∇_*a|_*²)^{1/2}`. The unit normal of `Σ` at `σ(x)` that points into `M` is `W^{-1}(-∂_s + ∇_*a)`. Hence

(3.2) `div_*( W^{-1}∇_*a ) = H∘σ + W H_a - W^{-1}A_a(∇_*a,∇_*a)` ,

(3.3) `W σ^*A_M = ∇²_{γ_s}a|_{s=a(x)} - A_a - da⊗A_a(∇_*a,·) - A_a(∇_*a,·)⊗da` .

*Proof.* Let `f = s - a(x)`. The normal is `-∇f/|∇f|` and `|∇f|² = 1 + |da|²_{γ_s}`. So `σ^*A_M = -∇²f/|∇f|` on vectors tangent to `{f = 0}`, and the components of `∇²f` are `A_s - ∇²_{γ_s}a` (horizontal), `A_s(∇a,·)` (mixed), 0 (vertical). This is (3.3). For (3.2) we write `H∘σ = div(-∇f/|∇f|) = div_{γ_s}(W_s^{-1}∇_{γ_s}a) - W_s^{-1}H_s - ∂_sW_s^{-1}` at `s = a(x)`, with `W_s² = 1 + |da|²_{γ_s}`, `∂_sW_s^{-1} = W_s^{-3}A_s(∇a,∇a)`, and replace the derivatives in `div_{γ_s}` at fixed `s` by derivatives of the composed function: with `μ_s` the area density of `γ_s`, `∂_ia·∂_s( μ_sW_s^{-1}γ_s^{ik}∂_ka ) = μ_s( H_sW_s^{-1}|da|² - 2W_s^{-1}A_s(∇a,∇a) + W_s^{-3}|da|²A_s(∇a,∇a) )`. The sum gives (3.2). (Both formulas were checked with exact rational arithmetic for a polynomial metric, `code/check_slab.py`.) ∎

*The static equation on the fibres.* `∂_s` is a geodesic field, so `Ric(∂_s,∂_s) = u^{-1}∂_s²u`. At `s = 0`, `∂_su = ω`. At `s = a(x)`, `∂_su = -W^{-1}ω∘σ + W^{-2}<∇_*a,∇(u∘σ)>_*`. So

(3.4) `∫_0^aRic(∂_s,∂_s)ds = ∫_0^a(∂_su/u)²ds - W^{-1}(ω/u)∘σ + W^{-2}<∇_*a,∇log(u∘σ)>_* - ω/u` .

*Estimates on the fibres.* Let `Q(x) = ∫_0^{a(x)}|Rm|ds`. By (3.1) and Lemma 3(iii) (`a|A_s| <= 2ε`, and `a|S| <= 2ε` on `U` and `σ(U)`)

(3.5) `|A_s - A_0| <= Cε|A_0| + CQ` ,  `|∇u|(x,s) <= |∇u|(x,0) + CQ(x)` ,  `|∇u|²(x,0) = |∇_Σu|² + ω² <= e` ,

because `|∇_{∂_s}∇u| <= |∇²u| = u|Ric|`. In dimension 3 `|Rm| <= C|Ric|`, and `Q² <= C a∫_0^a|Ric|²ds`.

**Lemma 4 (weighted estimate for the curvature).** *Let `U` be as above (with a small absolute constant `ε`), let `D_{2R}(x_0) ⊂ U`. Let*

    ϵ = sup_{D_{2R}(x_0)} ( a + |∇a| + a/R + a(|S| + |ω| + |∇_Σu|) + a(|S| + |ω| + |∇_Σu|)∘σ ) .

*Then*

(3.6) `∫_{D_R(x_0)}Q² dA <= C∫_{𝒮(D_R(x_0))}a|Ric|²dvol <= Cϵ∫_{D_{2R}(x_0)}( e + e∘σ )dA + C R^{-2}(sup_{D_{2R}(x_0)}a)∫_{𝒮(D_{2R}(x_0))}|∇u|²dvol` .

*Proof.* We use N.(1.5) on `𝒮(D_{2R}(x_0))` instead of `M`, with `χ(x,s) = a(x)η(x)²`, where `η` is a cut-off function, `η = 1` on `D_R(x_0)`, `η = 0` near `∂D_{2R}(x_0)`, `|∇η| <= 2/R`. (N.(1.5) comes from the divergence theorem for the field `χRic(∇u,·)` and an integration by parts on the boundary; it holds on `𝒮(D_{2R}(x_0))` with the metric `Φ^*g`, and the boundary consists of `D_{2R}(x_0)` and `σ(D_{2R}(x_0))`.) So

    ∫_𝒮χu|Ric|² + ∫_ΣχHω²/u = ∫_Σχ{ 2ω𝒦 - ω|∇u|²/u² + A_M(∇u,∇u)/u } + ∫_Σω<∇χ,∇u>/u - ∫_𝒮Ric(∇u,∇χ) ,

`∫_Σ` over both pieces. We have `θ <= u <= C`, `χ <= a`, `|∇χ| <= |∇a| + 4a/R`, `|𝒦| <= ½|S|² + C|S|`, `|A_M| <= |S| + C`. So the absolute value of the integrals over `Σ` on the right side is at most `Cϵ∫_{D_{2R}(x_0)}(e + e∘σ)`. The second term on the left is `>= 0`. In the last integral `|∇χ| = 2χ^{1/2}|∇χ^{1/2}|` and `|∇χ^{1/2}|² <= ½η²|∇a|²/a + 2a|∇η|²`, so

    |∫_𝒮Ric(∇u,∇χ)| <= ¼∫_𝒮χu|Ric|² + 2∫_𝒮η²|∇a|²a^{-1}|∇u|²/u + 8∫_𝒮a|∇η|²|∇u|²/u .

On a fibre `|∇u|²(x,s) <= 2|∇u|²(x,0) + 2a∫_0^au²|Ric|²ds`, and `u` is constant up to a factor `1 + Cε` (Lemma 3(iii)). So the second integral is at most `C∫η²|∇a|²e dA + 5 sup|∇a|²·∫_𝒮χu|Ric|²`; here `|∇a| <= 2c_1 = 1/50`, and the last term is absorbed. The third integral is at most `CR^{-2}(sup a)∫_𝒮|∇u|²`. ∎

*Remark.* We shall use (3.6) also after a multiplication of all lengths by a factor `>= 1`, with `ϵ` computed in the new scale. This is possible with the same constant, because then `|A_F|` and `H`, the only quantities that are not controlled by `e`, become smaller.

**3.2. Small slopes.**

**Lemma 5.** *For every `ε > 0` there are `κ(ε) > 0` and `j(ε)` such that for `j >= j(ε)`: every `x ∈ Σ` with `G_j(x) < κ(ε)` is tight, `a_j = G_j` is smooth near `x`, and `|∇a_j(x)| < ε`.*

*Proof.* It is enough to prove this for `0 < ε <= ε_1`, where `ε_1 <= c_1/4` is a small number, which depends only on `F_0` and `θ`. Let `B_j` be the set of the tight points `y` with `a_j(y) <= κ'` and `|∇a_j(y)| >= ε`, where `κ' < κ_1` is so small that Lemma 3 holds for `a_j(y) <= κ'` with some small parameter in place of `ε`; `B_j` is compact. We claim that `min_{B_j}a_j` is bounded below by some `κ'' ∈ (0,κ')` for large `j`. This implies the lemma with `κ(ε) = κ''`: let `G_j(x) < κ''`, and let `y` be a point at which the infimum in (2.1) is attained. `y` is tight, `a_j(y) <= G_j(x) < κ''`, so `y ∉ B_j` and `|∇a_j(y)| < ε <= c_1/4`. By (2.4) `y = x`.

Suppose that the claim is false. Then, for a subsequence, `τ_j := min_{B_j}a_j = a_j(y_j) -> 0`, `y_j ∈ B_j`. We multiply lengths by `τ_j^{-1}` and keep the notation, so `a_j(y_j) = 1`. Let `U_j = {x ∈ Σ : G_j(x) < 1}`. The argument above (with 1 instead of `κ''`, which is `τ_j` in the old scale) shows that all points of `U_j` are tight, `a_j = G_j` and `|∇a_j| < ε` on `U_j`. It follows that

(3.7) `z ∈ U_j  ⇒  D_ϱ(z) ⊂ U_j` for `ϱ = (1 - a_j(z))/ε` ,

because on a shortest geodesic of `Σ` that starts at `z` the function `G_j = a_j` is, as long as it is `< 1`, at most `a_j(z) + ε·(distance)`.

*The limit is a wedge.* By Lemma 3 at `y_j`, in normal coordinates at `y_j`, `a_j -> 1 + l·x` in `C^1` on `|x| <= 30`, for a subsequence, `|l| >= ε`. Points with `1 + l·x < 1` belong to `U_j` for large `j`; so `|l| <= ε`. Hence `|l| = ε`, and we can choose the coordinates with `l = (-ε,0)`. By applying Lemma 3 a finite number of times at points of `U_j` we see that for all `δ > 0`, `a_j -> 1 - εx_1` in `C^1` on the set

    { x : |x| <= 2/ε , 5 <= x_1 <= ε^{-1} - δ } .

Let `e_0 = (ε^{-1},0)`, `ϱ = 1/(8ε)`. By (3.7), applied to the points `z = e_0 - (δ,0)` (where `a_j(z) -> εδ`), `D_{4ϱ}(e_0) ⊂ U_j` for large `j`. Since `|∇a_j| < ε` there, `a_j -> a_∞` uniformly on `D_{4ϱ}(e_0)` (for a subsequence), `a_∞ >= 0`, `a_∞ <= 1`,

(3.8) `a_∞(e_0) = 0` ,  `a_∞(x) = ε(ε^{-1} - x_1)` for `x_1 < ε^{-1}` .

*An elliptic inequality for `a_j`.* On `D_{4ϱ}(e_0)` the points are tight, `a_j` is smooth and positive, and in the old scale `a_j <= τ_j -> 0`. So Lemma 3 holds at these points with parameters `ε_j -> 0`. (3.2), `H_a = H + ∫_0^a∂_sH_sds`, (3.1), (3.4) give

    div_*( W^{-1}∇_*a_j ) <= f_j := |H∘σ| + 2|H| + C( |ω| + |ω∘σ| + |∇(u∘σ)| ) + |A_a||∇_*a_j|² .

(The terms `-∫|A_s|²` and `-∫(∂_su/u)²` are `<= 0`.) The operator on the left side is uniformly elliptic in divergence form, with constants close to 1. We estimate `f_j` in `L²(D_ϱ(e_0))`. In the new scale the functions `H` and `A_F` are multiplied by `τ_j`, so they tend to 0 uniformly; `∫(ω² + |∇u|² + |S|²)dA` is invariant under scaling and tends to 0, also for the terms with `∘σ`, by the last remark of 2.2. By (3.5) `|A_a| <= 2|A_0| + CQ`. So

    limsup_j ‖f_j‖_{L²(D_ϱ(e_0))} <= Cε² limsup_j ‖Q‖_{L²(D_ϱ(e_0))} .

For `Q` we use Lemma 4 with `R = ϱ`. The first term on the right side of (3.6) tends to 0. For the second term let `η` be a cut-off function with `η = 1` on `D_{2ϱ}(e_0)`, `η = 0` outside `D_{4ϱ}(e_0)`, `|∇η| <= 1/ϱ`. From `∫_𝒮div(η²u∇u) = -∫_Ση²uω` we get

    ½∫_𝒮η²|∇u|² <= 2∫_𝒮u²|∇η|² + ∫_Ση²u|ω| <= Cϱ^{-2}·ϱ² sup a + o(1) <= C + o(1) .

So `limsup‖Q‖²_{L²(D_ϱ(e_0))} <= Cϱ^{-2} = Cε²`, and `limsup ϱ‖f_j‖_{L²(D_ϱ(e_0))} <= Cϱε³ <= Cε²`. By the weak Harnack inequality for nonnegative supersolutions (a standard result; in dimension `n = 2`, with the `L^1` mean on the left and the inhomogeneous term in `L^2`) [citation of a source that was not opened replaced during the preparation of this submission]

    ϱ^{-2}∫_{D_{ϱ/2}(e_0)}a_j dx <= C( inf_{D_{ϱ/4}(e_0)}a_j + ϱ‖f_j‖_{L²(D_ϱ(e_0))} ) .

For `j -> ∞` the left side tends to a number `>= c > 0` by (3.8), where `c` does not depend on `ε` (`εϱ = 1/8`), and the limsup of the right side is at most `C(0 + Cε²)`. For `ε <= ε_1` this is a contradiction. ∎

**3.3. Only contact pairs.**

**Lemma 6.** *For every `ϱ > 0` there are `κ > 0` and `j_0` such that for `j >= j_0` and `x ∈ Σ` with `G_j(x) < κ`: `x ∈ D_ϱ(p_i^+)` and `σ(x) ∈ D_ϱ(p_i^-)`, or `x ∈ D_ϱ(p_i^-)` and `σ(x) ∈ D_ϱ(p_i^+)`, for some `i ∈ {1,…,k}`.*

*Proof.* Otherwise there are, for a subsequence, `x_j ∈ Σ` with `G_j(x_j) -> 0`, `x_j -> x_∞`, `σ(x_j) -> z_∞`, such that `(x_∞,z_∞)` is not one of the pairs `(p_i^±,p_i^∓)`. Let `ε > 0` be small and `r ∈ (0,1)`, `r <= κ(ε)/(2c_1)`. By Lemma 5, for large `j`, all points of `D_r(x_j)` are tight, `|∇a_j| < ε`, and `a_j <= a_j(x_j) + εr <= 2εr` on `D_r(x_j)`. By Lemma 3(iv) `Φ: 𝒮(D_r(x_j)) -> M_j` is at most 2 to 1. We use the map `ℓ_j`, the function `f` and the fields `X_a` of Section 2 of Part D. Let `f̃ = min(f,0.2)` on `G_{0.2}` and `f̃ = 0.2` on the rest of `N_j`, a continuous function. By N.(2.2), Lemma N.3(i), (ii), `f̃ -> 0` in `L^2(Σ)` and

    ∫_{D_r(x_j)}( ∫_0^{a_j}( |∇f̃| + Σ_a|∇X_a| )ds )² dA <= C sup a_j·∫_{Φ(𝒮(D_r(x_j)))}( |∇f̃|² + Σ_a|∇X_a|² ) <= C m_j -> 0 .

So there are sets `D_j' ⊂ D_{εr}(x_j)` whose complements in `D_{εr}(x_j)` have measure tending to 0, such that for `x ∈ D_j'`: `f̃ <= 0.05` on the whole fibre `c_x([0,a_j(x)])`, so the fibre is contained in `G_{0.2} ∩ {f < 0.1}`, where `χ_j = 1` and `X_a = ∇ℓ_a`, and `|ℓ_j(σ(x)) - ℓ_j(x)| <= 1.2a_j(x) <= 2.4εr`; `|<∂_s,X_a>(c_x(a_j(x))) - <∂_s,X_a>(x)| <= ε`; and, by Lemma N.3(iii), `|ℓ_j - F_j| <= εr` and `|X_a - e_a| <= ε` at `x` and at `σ(x)` (`σ` changes areas only by factors close to 1). So for `x ∈ D_j'`

    |F_j(σ(x)) - F_j(x)| <= 5εr ,

and since `d(x,x_j) <= εr`, `d(σ(x),σ(x_j)) <= 2εr`, we get `|F_0(z_∞) - F_0(x_∞)| <= 8εr` for `j -> ∞`. As `ε` is arbitrary, `F_0(z_∞) = F_0(x_∞)`. At `x`, `∂_s = ν = n` is the outer normal of `B̄`, and at `σ(x)` `∂_s = -n + O(ε)`. So `|n_0(x) + n_0(σ(x))| <= Cε`, where `n_0 = dF_0(n)` is the outer normal of `F_0` in `R^3`, and for `j -> ∞`, `ε -> 0`, `n_0(z_∞) = -n_0(x_∞)`. So `z_∞ ≠ x_∞`, and `(x_∞,z_∞)` is a contact pair, a contradiction. ∎

Let `ϱ_1 > 0` be so small that the discs `D_{2ϱ_1}(p_i^±)` are disjoint, and `κ_2 ∈ (0,ϱ_1/40]` such that Lemma 6 holds with `ϱ = ϱ_1`. Then for `x ∈ Σ` with `G_j(x) < κ_2` the sheet `D_{30a(x)}(x)` and the sheet of `σ(x)` are disjoint, and `Φ` is injective on the union of the fibres over the points `x ∈ D_{ϱ_1}(p_i^+)` with `G_j(x) < κ_2`, for every `i`. (If `c_x(s) = c_{x'}(s')`, `x ≠ x'`, then by the proof of Lemma 3(iv) the two segments end on different faces, so `x'` is near `σ(x) ∈ D_{ϱ_1}(p_i^-)`.)


**3.4. The equation of the gap function.** Let `U` be as in 3.1, and let

    𝔪 = e + e∘σ + Q² + |A_F|² + |A_F|²∘σ    on U .

All terms of the next formulas have the same behaviour under scaling, so the formulas are true, with the same constants, after multiplication of all lengths by a constant. By Lemma 3(iii) `a𝔪^{1/2} <= C`, `|∇a| <= 1`.

**Lemma 7.** *For all Lipschitz functions `φ` with compact support in `U`*

(3.9) `∫_U W^{-1}<∇_*a,∇_*φ>_* dμ_* = -∫_Uφ(H + H∘σ)dA + ∫_Uφ(aV + Y)dA + ∫_U<∇φ,Z>dA` ,

*where `μ_*` is the area of `γ_*`, and `V, Y`, `Z` are functions and a vector field with*

(3.10) `|V| <= C𝔪` ,  `|Y| <= C|∇a|𝔪^{1/2}` ,  `|Z| <= Ca𝔪^{1/2}` .

*There is a second representation of this kind with the better estimates*

(3.11) `|V| <= C𝔪` ,  `|Y| <= C|∇a|²𝔪^{1/2} + C|∇a|(Q + a𝔪)` ,  `|Z| <= Ca(Q + a𝔪)` .

*Proof.* Let `ℓ = log u`. We multiply (3.2) by `φ`, integrate with respect to `μ_*`, and insert `H_a = H - ∫_0^a|A_s|²ds - ∫_0^aRic(∂_s,∂_s)ds` and (3.4). By (3.5) `|A_s| <= C𝔪^{1/2}` and `|∇u|(x,s) <= C𝔪^{1/2}` on the fibre over `x`. So `dμ_* = (1 + O(a𝔪^{1/2}))dA`. We write `≈` for equality up to terms of the form `∫φ(aV + Y)dA` with `|V| <= C𝔪`, `|Y| <= C|∇a|²𝔪^{1/2}`. Then

    -∫W^{-1}<∇_*a,∇_*φ>dμ_* ≈ ∫φ(H + H∘σ)dA + I ,
    I = ∫φ( W(ω/u) + (ω/u)∘σ - W^{-1}<∇_*a,∇_*(ℓ∘σ)>_* )dμ_* .

The divergence theorem for `φ∇ℓ` on `𝒮(U)` and `Δℓ = -|∇ℓ|²` give

(3.12) `∫_Uφ(ω/u)dA + ∫_Uφ((ω/u)∘σ)W dμ_* = ∫_{𝒮(U)}φ|∇ℓ|²dvol - ∫_{𝒮(U)}<∇φ,∇ℓ>dvol` .

The first integral on the right side is of the form `∫φaV`. So

    I ≈ -∫_{𝒮(U)}<∇φ,∇ℓ>dvol - ∫φW^{-1}<∇_*a,∇_*(ℓ∘σ)>_*dμ_* .

Both integrands are estimated by (3.5), which gives (3.9), (3.10). For (3.11) let `ℓ^+ = ℓ|_Σ`. The horizontal derivatives of `ℓ` satisfy `|∂_kℓ(x,s) - ∂_kℓ^+(x)| <= C∫_0^a( |Ric| + |∇ℓ|² + |A_s||∇ℓ| )ds <= C(Q + a𝔪)`, because `∇²ℓ = Ric - dℓ⊗dℓ`. So up to a term `∫<∇φ,Z>` as in (3.11)

    -∫_{𝒮(U)}<∇φ,∇ℓ>dvol = -∫a<∇φ,∇ℓ^+>dA = ∫φ( aΔ_Σℓ^+ + <∇a,∇ℓ^+> )dA ,

and `Δ_Σℓ^+ = 𝒦 - Hω/u - |∇_Σℓ|² = O(𝔪)` by N.(1.2). The derivative of `ℓ∘σ` is `∂_kℓ(x,a) + ∂_sℓ∂_ka`. So `<∇a,∇ℓ^+>dA - W^{-1}<∇_*a,∇_*(ℓ∘σ)>_*dμ_*` is at most `C( |∇a|(Q + a𝔪) + |∇a|²𝔪^{1/2} )dA`. ∎

Note that in (3.11) all terms that are linear in `∇u`, `ω` or `S` have cancelled, apart from terms with the additional factors `|A_F|`, `|∇a|²`; what remains is the integral `Q` of the curvature, which will be estimated by Lemma 4.

**3.5. Pointwise estimates at the scale of the gap.** In Lemma 2 and Lemma 3 the metric is controlled at the scale `G(x)`, and the equations for `u` and `S` are elliptic. This gives estimates in terms of the energy.

**Lemma 8.** *There are `c ∈ (0,c_0/2)`, `C` and `j_0` such that for `j >= j_0`, `x ∈ Σ`, `G = G_j(x)`, on the set of the points of `M_j` with distance `<= cG` from `x`:*

(3.13) `G(|S| + |ω| + |∇u|) + G²(|∇S| + |∇ω| + |Rm|) + G³|∇Rm| <= C E(x,G/2)^{1/2}`

*(the terms with `S, ω` on `Σ`). If `x` is tight and `a(x)` is small (`a(x) < κ` for some fixed `κ`), then*

(3.14) `a(|S| + |ω| + |∇u| + Q) + a²(|∇S| + |∇ω| + |Rm|) + a³|∇Rm| <= C E(x,2a)^{1/2} ,  a = a(x) ,`

*on the fibre over `x` and on the two discs `D_{ca}(x)`, `σ(D_{ca}(x))`.*

*Proof.* Multiply lengths by `G^{-1}`. By Lemma 2, `|Rm|`, `|S|`, `|∇u|` are bounded near `x`, and by (K2) there are boundary harmonic charts of a fixed size around `x` in which the metric is bounded in `C^{1,α}`. Let `𝐞 = E(x,½)^{1/2}`, `ū` the mean value of `u` on a half ball around `x`. We use on `Σ`

(3.15) `Δ_Σu = u(½|S|² + <S,A_F>) - Hω` ,  `div(uS) = dω - A_F(∇u)` ,

and in the interior `Δu = 0`, `Ric = u^{-1}∇²u`. These equations are homogeneous in `(∇u,ω,S)`. In each step the domain becomes smaller. (1) `|Δ_Σu| <= C(|S| + |ω|)`, so `‖u - ū‖_{W^{2,2}(Σ)} <= C𝐞`. As `W^{2,2} ⊂ W^{5/3,3}` in dimension 2, `‖u - ū‖_{W^{2,3}(M)} <= C𝐞` (boundary regularity for the Dirichlet problem), so `‖ω‖_{W^{2/3,3}(Σ)} <= C𝐞`, and `‖ω‖_{L^q(Σ)} <= C_q𝐞` for all `q < ∞`. (2) `div` is elliptic on trace-free symmetric tensors, so by (3.15) `‖S‖_{L^q} <= C_q𝐞`. (3) By (3.15) `u - ū` is bounded in `W^{2,q}(Σ)`, hence in `W^{2,q}(M)`, so `ω ∈ C^α`, `S ∈ C^α`, `u - ū ∈ C^{2,α}(Σ)`, and by Schauder's estimates `‖u - ū‖_{C^{2,α}(M)} <= C𝐞`. So `‖Ric‖_{C^α} <= C𝐞`. (4) In the harmonic charts the metric satisfies an elliptic system with right side `Ric`, with boundary conditions given by `γ`, `H` ([AKKLT, Section 2]); now it is bounded in `C^{2,α}`, and by the same steps `S, ω ∈ C^{1,α}(Σ)`, `u - ū ∈ C^{3,α}(M)`, with norms `<= C𝐞`. This proves (3.13). For a tight point we apply this at `x` and at `σ(x)` (`0.99a(x) <= G(σ(x)) <= 1.01a(x)`, by the Lipschitz bound for `G` and by Lemma 3, so the ball with centre `σ(x)` and radius `G(σ(x))/2` is contained in `B_{2a}(x)`), and use interior estimates for the harmonic function `u - ū` in between (Lemma 3). ∎

So for a tight point `y` with small `a(y)`: if `E(y',r) <= Nr^{2β}` for all `y' ∈ Σ∩B_{4a(y)}(y)` and `r <= 4a(y)`, with `β < 1`, then `Q² <= CNa^{2β-2}` near `y`, and

(3.16) `∫_{D_r(y)}Q²dA <= CNr^{2β}`   for `0 < r <= c a(y)` .

## E.4 Decay of the energy where the gap is large compared with the square of the scale

Let `β' ∈ (0,1)` be a fixed number; its value is chosen in Section 5. If lengths are multiplied by `t^{-1}`, the fixed smooth quantities of `F_j` become small: `|A_F| <= Ct`, `|∇^kA_F| <= C_kt^{k+1}`, and the metric `γ_j` in normal coordinates is `δ + O(t²)` in `C^k` on discs of a fixed size.

**4.1. Two inequalities.**

**Lemma 9.** *Let `0 < β < 1`, let `D ⊂ R²` be a disc of radius `R`, and let `𝔫 >= 0` be a function on `D` with `∫_{D∩D_r(y)}𝔫 <= Nr^{2β}` for `y ∈ D`, `0 < r <= R`. Then `∫_D f²𝔫 <= C_βN R^{2β}∫_D( |∇f|² + R^{-2}f² )` for `f ∈ H^1(D)`.*

*Proof.* Let `R = 1`, and `2/(1+β) < q < 2`. `|f(x)| <= C∫_D|∇f|(y)|x-y|^{-1}dy + C‖f‖_{L^1}`. Let `g = |∇f|`, and choose `λ` with `2/q - 1 < λ < β`. By Hölder's inequality `( ∫g(y)|x-y|^{-1}dy )^q <= C∫g(y)^q|x-y|^{-λq}dy`, because `(1-λ)q/(q-1) < 2`. By Minkowski's inequality in `L^{2/q}(𝔫dx)`

    ( ∫( ∫g|x-y|^{-1}dy )²𝔫dx )^{q/2} <= C∫g(y)^q( ∫|x-y|^{-2λ}𝔫(x)dx )^{q/2}dy <= C N^{q/2}∫g^q ,

since `2λ < 2β`. With `‖g‖_{L^q} <= C‖g‖_{L²}` the claim follows. ∎

We shall use the following fact about functions `L ∈ H^1` on discs (Moser-Trudinger): for every `p` there is `ε_p > 0` such that `⨍_D exp(p|L - L̄|) <= 2` if `∫_D|∇L|² <= ε_p` (`L̄` the mean value); and if the energies tend to 0, `⨍_Dexp(p|L_j - L̄_j|) -> 1`. Moreover, if `D_δ(y_1), D_δ(y_2) ⊂ D_1`, then

(4.1) `|L̄_{D_δ(y_1)} - L̄_{D_δ(y_2)}| <= C( log(1/δ) )^{1/2}( ∫_{D_2}|∇L|² )^{1/2}`   (`0 < δ <= ½`),

because the difference is `∫<∇L,∇Ψ>` with a function `Ψ` whose energy is `<= C log(1/δ)`.

**4.2. Mean values of the gap.** For `y ∈ Σ` let `m_y(t) = ⨍_{D_t(y)}G_j dA`.

*The logarithm of the gap.* Let `D_{2t}(y)` consist of tight points with `a_j < κ_ε`, multiply lengths by `t^{-1}`, let `κ > 0`, `L = log(a + κt)` (in the old scale this is `log(a + κt²)` up to a constant), and let `η` be a cut-off function with support in `D_2(y)`. We insert `φ = η²/(a + κt)` in (3.9), (3.10). As `a <= a + κt`, we get

(4.2) `∫η²|∇L|² dA <= C∫|∇η|²dA + C∫_{supp η}𝔪 dA + C∫η² t/(a + κt)dA` .

*The energy `∫𝔪`.* If in addition `a <= ε_6` on `D_8(y)` (new scale), then

(4.3) `∫_{D_2(y)}𝔪 dA <= C( ε_6² + t² ) + o(1)` ,

where `o(1) -> 0` for `j -> ∞`, uniformly in `y`, `t`. For `e`, `e∘σ` this is (1.5) and the last remark of 2.2, and `|A_F|² <= Ct²`. For `Q²` we use Lemma 4 with `R = 2`, and for the last term in (3.6)

(4.4) `∫_{𝒮(D_4(y))}|∇u|² <= C sup_{D_8(y)}a + o(1)` ;

this follows from `∫_𝒮div(η²u∇u) = -∫_Ση²uω` and `u <= C`, as in the proof of Lemma 5.

**Lemma 10.** *There are `K_1 >= 1`, `t_0 > 0`, `C` and `j_0` such that for `j >= j_0`, `y ∈ Σ`, `0 < t <= t_0`: if `m_y(t) >= K_1t²`, then*

(4.5) `m_{y'}(t') >= C^{-1}(t'/t)^{1/2}m_y(t)`   *for `y' ∈ D_{3t/4}(y)`, `0 < t' <= t/2`.*

*Proof.* Let `δ`, `ε_6`, `κ^{-1}` be small positive numbers, chosen in this order of dependence below, `K_1 = κ²`, `ε_5 = ε_6/32`, and `t_0 <= c_0κ(ε_5)/100` with `κ(·)` from Lemma 5 and `c_0` from Lemma 2.
*Case A: `G(z) >= ε_6t` for some `z ∈ D_{8t}(y)`.* If `G(z) >= κ(ε_5)/2`, then `|G - G(z)| <= 16c_1t <= ½G(z)` on `D_{8t}(y)`. If `G(z) < κ(ε_5)/2`, then `G < κ(ε_5)` on `D_{8t}(y)`, so by Lemma 5 `|∇G| < ε_5` and `|G - G(z)| <= 16ε_5t <= ½G(z)`. So `G` is constant on `D_{8t}(y)` up to the factor 3, and (4.5) is trivial.
*Case B: `G < ε_6t` on `D_{8t}(y)`.* By Lemma 5 all points are tight. We multiply lengths by `t^{-1}`; then the hypothesis is `⨍_{D_1(y)}a >= K_1t`. Let `L = log(a + κt)`. By (4.2), (4.3) `∫_{D_{3/2}(y)}|∇L|² <= C`. For `y' ∈ D_1(y)` we use (4.2) with the cut-off function `η = 1` on `D_δ(y')`, `η = log(√δ/|x|)/log(1/√δ)` on `D_{√δ}(y')\D_δ(y')`. So

    ∫_{D_δ(y')}|∇L|² <= C( 1/log(1/δ) + ε_6² + t_0² + κ^{-1} ) + o(1) ,

which is as small as we like. So `⨍_{D_δ(y')}(a + κt) <= 2exp(L̄_{D_δ(y')})`. We cover `D_1(y)` by discs `D_δ(y_i)`, `y_i ∈ D_1(y)`, with bounded overlap. With (4.1) and Jensen's inequality we get for `y' ∈ D_{3/4}(y)`

    ⨍_{D_1(y)}(a + κt) <= C max_i⨍_{D_δ(y_i)}(a + κt) <= C exp( C(log(1/δ))^{1/2} ) ⨍_{D_δ(y')}(a + κt) .

Fix `δ` so small that the constant on the right side is `<= δ^{-1/2}/4`, and then `κ` such that `κ^{-1} <= δ`. As `κt <= κ^{-1}⨍_{D_1(y)}a`, we obtain `⨍_{D_δ(y')}a >= 3δ^{1/2}⨍_{D_1(y)}a`, in the old scale

    m_{y'}(δt) >= 3δ^{1/2}m_y(t) >= 3δ^{1/2}K_1t² >= K_1(δt)² .

So we can repeat this with `y'` in place of `y` and `δt` in place of `t` (Case A or Case B). This gives (4.5) for `t' = δ^nt`; for the other `t'` use `m_{y'}(t') >= (t''/t')²m_{y'}(t'')` for `t'' <= t'`. ∎

*The second sheet.* Let `t <= t_0` and `m_y(t) >= K_1t²`. Then (4.5) is true, with another constant, for all `y' ∈ Σ∩B_{t/2}(y)`. Indeed, if `G(y) >= κ(ε_5)/2`, then `Σ∩B_{t/2}(y) ⊂ D_{3t/4}(y)` by Lemma 2(i), because `t <= t_0`. If `G(y) < κ(ε_5)/2`, then all points of `D_{8t}(y)` are tight with slopes `< ε_5`, so by (2.5) `Σ∩B_{t/2}(y) ⊂ D_{3t/4}(y) ∪ σ(D_{3t/4}(y))`, `G∘σ = G(1 + O(c_1))`, and `σ` is almost an isometry.


**4.3. Compactness in thin slabs.** We consider the following situation.

(TS) `z_j ∈ Σ`, `t_j -> 0`, `h_j -> 0`, `e_j -> 0` are positive numbers, `t_j <= Ch_j`. Lengths are multiplied by `t_j^{-1}`; then all points of `D_4(z_j)` are tight, `sup_{D_4(z_j)}|∇a_j| -> 0`, and in normal coordinates at `z_j`

(4.6) `α_j := a_j/h_j -> α_∞` uniformly on `D_4`, `α_∞` continuous and `> 0`, `∫_{D_4}|∇α_j|² <= C`;

(4.7) `E(y,r) <= Ce_j²r^{2β'}` for `y ∈ D_4(z_j) ∪ σ(D_4(z_j))`, `0 < r <= 1`.

On `D_4` let `T_j^+ = u_jS_j/e_j`, `p_j^+ = ω_j/e_j`, `v_j = (u_j - c_j)/e_j` with the mean value `c_j` of `u_j` on `D_3`, and `T_j^- = σ^*(u_jS_j)/e_j`, `p_j^- = (ω_j/e_j)∘σ`. The metrics `γ_j`, `σ^*γ_j` tend to the flat metric uniformly on `D_4`, the first one in `C^∞`. In this section `o(1)` is uniform on `D_3`.

*First consequences.* By Lemma 8 `a(|S| + |ω| + |∇u| + Q) <= Ce_jh_j^{β'}` on `D_3` and on `σ(D_3)`. By Lemma 4 (in which now `ϵ -> 0`, `sup a <= Ch_j`, and the last integral is at most `CE`) and (3.16)

(4.8) `∫_{D_3}Q²dA = o(1)e_j²` ,  `∫_{D_r(y)}Q²dA <= Ce_j²r^{2β'}`  for `y ∈ D_3`, `0 < r <= 1/8` .

So `∫_{𝒮(D_3)}|∇u|² <= C∫_{D_3}a(e + Q²) = o(1)e_j²`.

**Proposition 11.** *In the situation (TS), for a subsequence:*
(i) *`v_j -> v` uniformly and strongly in `H^1(D_2)`, `v` is harmonic; `(u_j∘σ - u_j)/e_j -> 0` uniformly, and also `∇_Σ(u_j∘σ)/e_j -> ∇v` strongly in `L²(D_2)`.*
(ii) *`T_j^± ⇀ T^±`, `p_j^± ⇀ p^±` weakly in `L²(D_3)`, with `div T^± = dp^±`, `p^+ + p^- = 0`, and `T^±` trace-free (flat metric).*
(iii) *If `T^+ + T^- = 0`, then `T_j^± -> T^±`, `p_j^± -> p^±` strongly in `L²(D_2)`, and `div div(α_∞T^+) = 0` on `D_2`.*

*Proof.* (i) By N.(1.2) `Δ_Σv_j = g_j`, `|g_j| <= C(|S_j| + t_j)|T_j^+| + Ct_j|p_j^+|`, so `∫_{D_r(y)}|g_j| <= o(1)r^{β'}`. By (4.7) and Morrey's lemma `v_j` is bounded in `C^{0,β'}(D_3)`. So `v_j -> v` uniformly, `v` is harmonic, and `∫η²|∇(v_j-v)|² -> 0` for cut-off functions `η`, because `v_j - v -> 0` uniformly and `g_j` is bounded in `L^1`. On a fibre `|u_j(x,s) - u_j(x,0)| <= Ca(|∇u| + Q) = o(1)e_j`. The same argument on the sheet `σ(D_4)` gives the last statement.
(ii) The equation for `T^±` is N.(1.1), since `A_{F_j} -> 0`. (The weak limits can be computed in normal coordinates of the second sheet: `σ^*γ_j` tends uniformly to the flat metric, so `σ` tends uniformly to an isometry, `dσ` is bounded, and by the rigidity theorem quoted in Step 2 below `dσ` converges in `L^p` for every `p < ∞`; and `φ∘σ^{-1}` converges uniformly for every test function `φ`.) For `φ ∈ C_c^1(D_3)`

    ∫φω_jdA + ∫φ(ω_j∘σ)W dμ_* = -∫_{𝒮}<∇φ,∇u_j>dvol = O( ∫|∇φ|a(e^{1/2} + Q)dA ) = O(h_je_j) ,

so `p^+ + p^- = 0`.
(iii) *Step 1: a flat reference.* By (4.6) there is a point `z = z_j' ∈ D_1(z_j)` with `|∇a_j(z)| <= Ch_j`. Let `n = n_j` be the outer normal of `F_j` along `Σ`. Let `𝖤` be a rigid motion of `R^3` (orientation preserving) which maps the point `F_j(σ(z))` to `F_j(z) + a_j(z)n(z)`, the tangent plane of `F_j(Σ)` at `F_j(σ(z))` to the plane spanned by the vectors `dF_j(X) + a_jdn(X) + da_j(X)n`, `X ∈ T_zΣ`, and the outer normal there to the normal of this plane that points to `F_j(z)`. Such a motion is unique up to a rotation around this normal, by an angle `ϑ ∈ R/2πZ` which will be chosen in Step 2. The principal curvatures of `F_j` are `O(t_j)`. So for `x ∈ D_3` the straight line `s -> F_j(x) + sn(x)` meets the piece of `𝖤F_j(Σ)` near `𝖤F_j(σ(z))` in one point

    F_j(x) + a_0(x)n(x) = 𝖤F_j(σ_0(x)) ,

and `a_0(z) = a_j(z)`, `da_0(z) = da_j(z)`; hence

(4.9) `|a_0| + |da_0| <= Ch_j` ,  `|∇^ka_0| <= C_kt_j` (`k >= 2`) on `D_3` .

The formulas of 3.1 hold for this configuration with `R = 0`, `S = 0`, with `a_0, σ_0` in place of `a_j, σ`, and with the metrics `γ^f_s = γ_j((1 + sA_F)·,(1 + sA_F)·)`, `A^f_s = ½∂_sγ^f_s`. In particular `g_0 := σ_0^*γ_j = γ^f_{a_0} + da_0²`. We choose linear coordinates in which `g_0(z) = δ`; then `|g_0 - δ| + |∂g_0| + |∂²g_0| <= Ch_j²` (recall `t_j <= Ch_j`).

*Step 2: the map `ψ = σ_0^{-1}∘σ: D_3 -> Σ`.* `ψ(z) = z`. Let `h'' = σ^*γ_j - σ_0^*γ_j`, so

(4.10) `ψ^*g_0 = g_0 + h''` .

`h'' -> 0` uniformly. By the rigidity theorem of Friesecke, James and Müller, in the version for `L^p`, `1 < p < ∞` ([CDM, Theorem 1.1]), `∇ψ` is close to a constant rotation in `L^p(D_3)`. If the angle `ϑ` of Step 1 is changed, this rotation changes by an angle which differs from `±ϑ` by a constant and a small error. So we can choose `ϑ` such that the matrix `⨍_{D_3}∇ψdx` is symmetric and positive definite; then `∇ψ -> 1` in `L^p(D_3)`. We claim that for `2 < p < ∞`

(4.11) `‖ψ - id‖_{W^{1,p}(D_3)} <= C_p‖h''‖_{L^p(D_3)}` ,  `‖∇ψ - 1‖_{L²(D_3)} <= C‖h''‖_{L²(D_3)} + Ch_j²‖h''‖_{L^4(D_3)}` .

Let `O = g_0^{1/2}`. By (4.10) `R̂ = O(ψ)∇ψO^{-1}` satisfies `dist(R̂,SO(2)) <= C|h''|`; here `det ∇ψ > 0`, because `M_j` is orientable and `𝖤` preserves the orientation, so that `σ` and `σ_0` both reverse the orientation of `Σ`. Since `|∂O| + |O - 1| <= Ch_j²`,

    |∇ψ - R̂| <= C|O(ψ) - O| + C|OR̂ - R̂O| <= Ch_j²( |ψ - id| + |R̂ - 1| ) ,

so `dist(∇ψ,SO(2)) <= C|h''| + Ch_j²( |ψ - id| + |∇ψ - 1| )`. Hence there is a rotation `R_0` with `‖∇ψ - R_0‖_{L^p} <= C_p( ‖h''‖_{L^p} + h_j²‖ψ - id‖_{W^{1,p}} )`; as `⨍∇ψ` is symmetric, `|R_0 - 1|` has the same bound; and `‖ψ - id‖_{W^{1,p}} <= C_p‖∇ψ - 1‖_{L^p}`, because `ψ(z) = z` and `p > 2`. This proves (4.11); for `p = 2` we use the bound for `‖ψ - id‖_{W^{1,4}}` in the term with `h_j²`.

*Step 3: comparison of `a_j` and `a_0`.* Let `𝔟 = a_j - a_0` and `X_j = sup_{D_3}( |𝔟| + |d𝔟| )`. Let `B_s = A_s - A^f_s`. From (3.1) for both families, `B_0 = S` and `a(|A_s| + |A_F|) = o(1)` we get

(4.12) `|B_s - S| <= o(1)|S| + CQ` .

Hence, with `γ_a - γ^f_a = 2∫_0^aB_sds` and `da_j² - da_0² = d𝔟⊗da_j + da_0⊗d𝔟`,

(4.13) `h'' = 2aS + O( o(1)a|S| + aQ + t_j|𝔟| + (|da_j| + |da_0|)|d𝔟| )` ,  `sup_{D_3}|h''| <= Ce_jh_j^{β'} + o(1)X_j` .

Now we subtract from (3.3) the same formula for the flat configuration. With (4.12) and (4.11) this gives

(4.14) `∇²_{γ_j}𝔟 = S + σ^*S + 𝓡` ,

    |𝓡| <= o(1)( |S| + |S∘σ| + |𝔟| + |d𝔟| ) + CQ + Ct_j( |∇ψ - 1| + |ψ - id| ) + C|da_j|a^{-1}E(y,2a)^{1/2} .

Explanation: the difference `σ^*A_F - σ_0^*A_F` is at most `Ct_j( |∇ψ - 1| + |ψ - id| )`; `A_a - A^f_{a_0} = S + O(o(1)|S| + Q + t_j²|𝔟|)`; the terms with `W - 1` and `da⊗A_a(∇a)` have factors `|da_j| = o(1)`; finally `∇²_{γ_s}a_j|_{s=a_j} - ∇²_{γ^f_s}a_0|_{s=a_0} - ∇²_{γ_j}𝔟` is a difference of Christoffel symbols applied to `da_j`, `da_0`, and by (3.14) it is at most `C|da_j|∫_0^a( |∇_hB_s| + t_j|B_s| )ds + o(1)(|𝔟| + |d𝔟|)`, where `∇_h` is the horizontal derivative and `a²|∇_hB_s| <= CE(y,2a)^{1/2}` at the points over `y`.
We estimate the `L²` norm of the right side of (4.14) on `D_r(y)∩D_3`, `y ∈ D_3`. By (4.7), (4.8) `S + σ^*S` and `Q` contribute at most `Ce_jr^{β'}`. With `1 - 2/p = β'` and (4.11), (4.13), `‖∇ψ - 1‖_{L²(D_r(y)∩D_3)} <= Cr^{β'}‖∇ψ - 1‖_{L^p(D_3)} <= Cr^{β'}( e_jh_j^{β'} + o(1)X_j )`. The last term of `|𝓡|` is at most `C|da_j|a^{β'-1}e_j`; since `a >= ch_j`, its norm is at most `o(1)h_j^{β'-1}re_j <= o(1)r^{β'}e_j` for `r <= h_j`, and for `r >= h_j` at most `Ch_j^{β'-1}e_j‖da_j‖_{L²(D_4)} <= Ch_j^{β'}e_j <= Cr^{β'}e_j`. So

    ‖∇²𝔟‖_{L²(D_r(y)∩D_3)} <= C( e_j + o(1)X_j )r^{β'}   for all y ∈ D_3, 0 < r <= 1 .

By Morrey's lemma `d𝔟` has the Hölder seminorm `<= C(e_j + o(1)X_j)` with the exponent `β'`. Since `𝔟(z) = 0`, `d𝔟(z) = 0`, we get `X_j <= C(e_j + o(1)X_j)`, so `X_j <= Ce_j`, and `𝔟/e_j` is bounded in `C^{1,β'}(D_3)`. Moreover `𝓡/e_j -> 0` in `L²(D_3)`, by (4.8) and the estimates above. So `∇²𝔟/e_j` tends weakly in `L²(D_3)` to `c_∞^{-1}(T^+ + T^-) = 0`, where `c_∞ = lim u_j` (by (i) and `e_j -> 0`, `u_j` tends to a constant `c_∞ >= θ` on `D_3`, for a subsequence). The limit of `𝔟/e_j` in `C^1(D_3)` is therefore affine, and it vanishes together with its derivative at the limit of the points `z`. So

(4.15) `sup_{D_3}( |𝔟| + |d𝔟| ) = o(1)e_j` .

*Step 4: linearisation.* By (4.6), (4.9) `‖da_j‖_{L²(D_3)} + ‖da_0‖_{L²(D_3)} <= Ch_j`. With (4.8), (4.15) and `t_j <= Ch_j`, (4.13) gives

(4.16) `h'' = 2aS + o(1)e_jh_j` in `L²(D_3)` ,  `‖h''‖²_{L^4(D_3)} <= sup|h''|·‖h''‖_{L²(D_3)} = o(1)e_j²h_j` .

So by (4.11) `‖ψ - id‖²_{W^{1,4}(D_3)} = o(1)e_j²h_j`, `‖∇ψ - 1‖_{L²(D_3)} <= C‖h''‖_{L²} + Ch_j²·o(1)e_jh_j^{1/2} <= Ce_jh_j`, and `ξ_j = (ψ - id - τ_j)/(e_jh_j)`, with the mean value `τ_j` of `ψ - id` on `D_3`, is bounded in `H^1(D_3)`. In (4.10) we expand `ψ^*g_0 - g_0 = 2sym∇(ψ - id) + O( h_j²(|ψ-id| + |∇ψ-1|) + |ψ-id|² + |∇ψ-1|² )`. Hence

(4.17) `sym∇ξ_j = α_jS_j/e_j + o(1) = α_jT_j^+/u_j + o(1)` in `L²(D_3)` .

*Step 5: strong convergence.* Let `ξ_j -> ξ` weakly in `H^1(D_3)` and strongly in `L²(D_3)`. Then `sym∇ξ = α_∞T^+/c_∞`, and `div ξ_j -> 0` strongly in `L²(D_3)`, `div ξ = 0`, because `T_j^+` is trace-free for `γ_j`. For `φ ∈ C_c^∞(D_3)`, by N.(1.1)

    ∫φα_j|T_j^+|²/u_j = ∫φ<T_j^+,sym∇ξ_j> + o(1) = -∫T_j^+(∇φ,ξ_j) + ∫p_j^+( <∇φ,ξ_j> + φdiv ξ_j ) + o(1)
                     -> -∫T^+(∇φ,ξ) + ∫p^+<∇φ,ξ> = ∫φ<T^+,sym∇ξ> = ∫φα_∞|T^+|²/c_∞ .

Since `α_j/u_j -> α_∞/c_∞ > 0` uniformly, `T_j^+ -> T^+` strongly in `L²(D_2)`; in fact on every disc inside `D_3`. So `dp_j^+ = div T_j^+ + o(1)` converges strongly in `H^{-1}`, and `p_j^+ -> p^+` strongly in `L²(D_2)`. The two sheets have the same role: the gap function of the second sheet satisfies `a_j∘σ = a_j(1 + o(1))` by Lemma 3, and it is bounded in `H^1` after division by `h_j`, by (3.9) with `φ = η²a_j`. So the same is true for `T_j^-`, `p_j^-`. Finally `div div(α_∞T^+) = c_∞div div sym∇ξ = c_∞Δdiv ξ = 0`. ∎


**4.4. The decay lemma.**

**Lemma 12.** *For every `β' ∈ (0,1)` there are `C`, `j_0` such that for `j >= j_0`: if `x ∈ Σ`, `0 < s <= t_0` and `m_x(s) >= K_1s²` (`t_0`, `K_1` as in Lemma 10), then*

(4.18) `E(y,t) <= C(t/s)^{2β'}E(x,s)`   *for `y ∈ Σ∩B_{s/4}(x)`, `0 < t <= s/4`.*

*Proof.* Suppose that this is false. Then for every `k` there are `j = j_k >= k`, `x_k`, `s_k` as in the lemma and a pair `(y,t)` for which (4.18) is false with `C = k`. Let `d(y) = s_k/2 - d_M(x_k,y)` and

    𝒬(y,t) = (d(y)/t)^{2β'}(d(y)/s_k)E(y,t) ,   y ∈ Σ∩B_{s_k/2}(x_k) , 0 < t <= d(y)/2 .

`𝒬` is at most `(d(y)/t)^{2β'+1}E(x_k,s_k)`, since `B_t(y) ⊂ B_{s_k}(x_k)`. For fixed `k`, `E(y,t) = O(t²)`, so `sup 𝒬 < ∞`; let `(y_k,t_k)` be a pair with `𝒬(y_k,t_k) >= ½sup 𝒬`. The pair for which (4.18) is false with `C = k` belongs to the domain of `𝒬` if `k >= 512`: since `E(y,t) <= (s/t)E(x,s)`, it satisfies `(t/s)^{1+2β'} < 1/k`, so `t < s/8 <= d(y)/2`. Hence `sup 𝒬 >= c kE(x_k,s_k)`, and so `d(y_k)/t_k -> ∞`. Multiply lengths by `t_k^{-1}` and let `e_k² = E(y_k,1)` (new scale), `L_k = d(y_k)/(2t_k) -> ∞`. Since `d >= d(y_k)/2` on the ball with centre `y_k` and radius `L_k`,

(4.19) `E(y,r) <= Cr^{2β'}e_k²`   for `y ∈ Σ∩B_{L_k}(y_k)`, `0 < r <= L_k/2` .

Note that `t_k -> 0`. By Lemma 10 and the remark after it, `m_{y_k}(t_k) >= c(t_k/s_k)^{1/2}K_1s_k²`; so in the old scale

(4.20) `m_{y_k}(t_k)/t_k² -> ∞` .

We write `j` for the index. `e_j <= C`: the integral of `e` tends to 0 by (1.5), and from `∫_Mdiv(η²u∇u) = -∫_Ση²uω` and `θ <= u <= C` we get `∫_{M∩B_1(y_j)}|∇u|² <= C vol(B_2(y_j)) + o(1) <= C` (the volume is bounded, as the following description of `B_2(y_j)` shows). Let `c_j` be the mean value of `u_j` on `D_1(y_j)`, `V_j = (u_j - c_j)/e_j` on `M_j`, `v_j = V_j|_Σ`, `p_j = ω_j/e_j`, `T_j = u_jS_j/e_j`. By N.(1.1), N.(1.2)

(4.21) `div T_j = dp_j + O(t_j|∇v_j|)` ,  `Δ_Σv_j = g_j` ,  `|g_j| <= C(|S_j| + t_j)|T_j| + Ct_j|p_j|` .

By (4.19) `v_j` is bounded in `C^{0,β'}` on bounded subsets of each sheet, and as in the proof of Proposition 11(i) a subsequence converges uniformly and in `H^1` on bounded sets to a harmonic function `v` on `R²` with `|v(x) - v(0)| <= C|x|^{β'}`. So `v` is constant, and

(4.22) `∇_Σv_j -> 0` in `L²` on bounded subsets of `Σ` (on both sheets, if there are two).

For a subsequence `G_j(y_j)/t_j` (old scale) has a limit `τ_0 ∈ [0,∞]`. We show in all cases that `E(y_j,1)/e_j² -> 0`. This is a contradiction.

*Case I: `τ_0 = ∞`.* By Lemma 2 and (K2), `(M_j,y_j)` with the new scale converges in `C^{1,α'}` on bounded sets to the half space, with `Σ` converging to the boundary plane. By (4.19) `∫_{B_λ}|∇V_j|² <= Cλ^{1+2β'}e_j²/e_j²` for every `λ`, so for a subsequence `V_j -> V` weakly in `H^1` and strongly in `L²` on bounded sets, `V = v = 0` on the boundary (the mean value of `v_j` on `D_1` is 0), and `∫<∇V,∇φ> = -∫pφ` with the weak limit `p` of `p_j`. `V` is harmonic; after an odd reflection it is harmonic in `R^3`, and `|∇V(q)|² <= Cλ^{-3}∫_{B_λ(q)}|∇V|² <= Cλ^{2β'-2} -> 0`. So `V = 0` and `p = 0`. For a cut-off function `η`

(4.23) `∫_Mη²|∇V_j|² = -∫_M2ηV_j<∇η,∇V_j> - ∫_Ση²p_jv_j -> 0` .

Let `Z = η∂_s`, where `s` is the distance from `Σ`; this field is smooth on bounded sets for large `j`, and `|∇Z| <= C`. From `div( ½|∇V|²Z - Z(V)∇V ) = ½|∇V|²div Z - <∇_{∇V}Z,∇V>` we get `½∫_Ση( p_j² - |∇_Σv_j|² ) = O( ∫_{supp η}|∇V_j|² )` (up to the sign of the left side), so by (4.22), (4.23) `p_j -> 0` in `L²` on bounded sets. Let `T` be the weak limit of `T_j`. It is trace-free on `R²` with `div T = 0`, so `T_{11} - iT_{12}` is holomorphic, and `∫_{D_λ}|T|² <= Cλ^{2β'}`; so `T = 0` by the mean value property. For trace-free tensors with compact support in `R²`, `‖T'‖_{L²} <= C‖div T'‖_{H^{-1}}` (Fourier transform). We apply this to `ηT_j`: `div(ηT_j) = ηdp_j + T_j(∇η) + o(1) -> 0` in `H^{-1}`, because `p_j -> 0` strongly and `T_j ⇀ 0`. So `T_j -> 0` in `L²` on bounded sets. Together: `E(y_j,1)/e_j² -> 0`.

*Case II: `0 < τ_0 < ∞`.* In the old scale `G_j(y_j) -> 0`. By Lemma 5, for every `λ` all points of `D_λ(y_j)` are tight and the slopes `|∇a_j|` tend to 0, so `a_j -> τ_0` uniformly on `D_λ(y_j)`. By Lemma 3, `𝒮(D_λ(y_j))` with the metric `Φ^*g_j` converges in `C^{1,α'}` to the flat slab `{|x| < λ} × [0,τ_0]`, and by (2.5) its image contains `B_{λ/2}(y_j)`. We argue as in Case I. `V_j -> V`, `V = 0` for `s = 0`, `V = c'` for `s = τ_0` with a constant `c'` by (4.22), and `∫_{|x|<λ}|∇V|² <= Cλ^{1+2β'}`. The function `V - c's/τ_0` is harmonic, vanishes on both faces and has polynomial growth; the coefficients `f_k(x)` of its expansion with respect to `sin(kπs/τ_0)` satisfy `Δf_k = (kπ/τ_0)²f_k` and have polynomial growth, so they are 0. Hence `V = c's/τ_0`, and `p = c'/τ_0` on the first sheet. By (4.19) `∫_{D_λ}p² <= Cλ^{2β'}`, `β' < 1`, so `c' = 0`. Now (4.23) (with `v_j -> 0` uniformly on both faces), the identity for `Z` (with a cut-off function in the variable `s`, for each face separately) and the argument for `T_j` on each of the two sheets give `E(y_j,1)/e_j² -> 0`.

*Case III: `τ_0 = 0`.* Again, by Lemma 5, for every `λ` all points of `D_λ(y_j)` are tight for large `j`, and

(4.24) `sup_{D_λ(y_j)}( |∇a_j| + a_j ) -> 0`   (new scale).

By Lemma 4 and (4.4), and since by (3.14) and Lemma 3 `ϵ -> 0` there, `∫_{D_λ(y_j)}Q² -> 0`. So `∫_{D_λ(y_j)}𝔪 -> 0`, and `∫_{𝒮(D_λ(y_j))}|∇u|² <= C∫a(e + Q²) -> 0`; in particular `e_j -> 0`. Let

    h_j = ⨍_{D_1(y_j)}a_jdA -> 0 ,  α_j = a_j/h_j .

In the new scale (4.20) says `t_j/h_j -> 0`.

*Claim: `α_j -> 1` uniformly on bounded sets, and `∇α_j -> 0` in `L²` on bounded sets.* Choose `κ_j -> ∞` with `κ_jt_j/h_j -> 0`, and `L_j = log(a_j + κ_jt_j)`. Let `1 < λ < R`. In (4.2) (with `κ_j` in place of `κ`, and discs of radius `R` in place of `D_2`) let `η = 1` on `D_λ(y_j)`, `η = log(R/|x|)/log(R/λ)` for `λ <= |x| <= R`:

    ∫_{D_λ(y_j)}|∇L_j|² <= C/log(R/λ) + C∫_{D_R(y_j)}𝔪 + CR²/κ_j .

Let first `j -> ∞`, then `R -> ∞`: the left side tends to 0. By the Moser-Trudinger inequality `(a_j + κ_jt_j)/h_j -> 1` in `L^p(D_λ)` for all `p < ∞` (the normalisation follows from `⨍_{D_1}α_j = 1`, `κ_jt_j/h_j -> 0`), so `α_j -> 1` in `L^p(D_λ)`. By (4.19), by Lemma 4 for `ca(y) <= r` and (3.16) for `r <= ca(y)`, and by `|A_F| <= Ct_j`

(4.25) `∫_{D_r(y)}𝔪 dA <= ζ_j²r^{2β'}`   for `y ∈ D_λ(y_j)`, `0 < r <= 1`, with `ζ_j² = C_λ(e_j² + t_j²) -> 0` .

Divide (3.9) by `h_j`. The functions `α_j` satisfy, for `φ` with support in `D_λ(y_j)`,

(4.26) `|∫W^{-1}<∇_*α_j,∇_*φ>dμ_*| <= C∫|φ|( t_j/h_j + α_j𝔪 + |∇α_j|𝔪^{1/2} ) + C∫|∇φ|α_j𝔪^{1/2}` .

Let `φ = η²(α_j - 1)`. By (4.25) and Lemma 9, `∫η²(α_j-1)²𝔪 <= Cζ_j²‖η(α_j-1)‖²_{H^1}`. So all terms with `𝔪` can be absorbed up to terms that tend to 0, and we get `∫_{D_λ}|∇α_j|² -> 0` for every `λ`. Now let `y ∈ D_λ(y_j)`, `0 < R' <= 1`, and compare `α_j` on `D_{R'}(y)` with the harmonic function with the same boundary values. By (4.26) and Lemma 9, for `0 < r < R'`

    ∫_{D_r(y)}|∇α_j|² <= C( (r/R')² + o(1) )∫_{D_{R'}(y)}|∇α_j|² + Cζ_j²R'^{2β'}( 1 + ‖α_j‖²_{H^1(D_{λ+1})} ) + C(t_j/h_j)²R'^{2} ;

here we used that the mean values of `α_j` on the discs `D_{R'}(y)` are bounded by `C(1 + log(1/R'))`, and therefore we replace `β'` by a slightly smaller number `β''`. The standard iteration lemma gives `∫_{D_r(y)}|∇α_j|² <= o(1)r^{2β''}` for `0 < r <= 1`. By Morrey's lemma the Hölder seminorms of `α_j` tend to 0. This proves the claim.

So for every `z_j ∈ D_λ(y_j)` the situation (TS) holds, with `α_∞ = 1`. Let `T^±`, `p^±` be the weak limits on `R²`, as in Proposition 11(ii). `T^+ + T^-` is trace-free and divergence-free on `R²`, and `∫_{D_λ}|T^±|² <= Cλ^{2β'}` by (4.19); so `T^+ + T^- = 0`, as in Case I. By Proposition 11(iii) `T_j^± -> T^±`, `p_j^± -> p^±` strongly in `L²` on bounded sets, and `div div T^+ = 0`. So `Δp^+ = div div T^+ = 0`, and `∫_{D_λ}(p^+)² <= Cλ^{2β'}` gives `p^+ = 0`. Then `div T^+ = 0` and `T^+ = 0`, and the same for the second sheet. With (4.22) and `∫_{𝒮(D_λ)}|∇u|² = o(1)e_j²` we get `E(y_j,1)/e_j² -> 0`. ∎

*Remark.* (4.18) holds in particular for every `x` with `G_j(x) >= κ > 0` and `s <= s(κ)`, because then `G_j >= κ/2` near `x`.

**Lemma 13 (Harnack inequality for the gap).** *Let `β'' < β'`. There are `K_2 >= K_1`, `t_2 ∈ (0,t_0]` and `C` such that for `j >= j_0`, `0 < s <= t_2` and `m_x(s) >= K_2s²`: `C^{-1}m_x(s) <= G_j <= Cm_x(s)` on `D_{s/16}(x)`. If, in addition, the points of `D_{8s}(x)` are tight and `m_x(s) <= s/K_2`, then for `h = m_x(s)/s`*

(4.27) `|∇a_j| <= Ch^{β''}` ,  `a_j(|S| + |ω| + |∇u| + Q) <= Ch^{β'}`   on `D_{s/16}(x)` ,

*and for the lengths multiplied by `s^{-1}`, `∫_{D_r(y)}|∇(a_j/h)|² <= Cr^{2β''}` for `y ∈ D_{1/16}(x)`, `0 < r <= 1/16`.*

*Proof.* We use the two cases of the proof of Lemma 10 (with `y = x`, `t = s`), but with new numbers `δ, ε_6, κ^{-1}`, which are chosen below and may depend on the constant of Lemma 12 (where `t_0`, `K_1` keep their values), and with `t_2 <= c_0κ(ε_6/32)/100` in place of `t_0`. In Case A `G` is constant on `D_{8s}(x)` up to the factor 3, and `m_x(s) >= ½ε_6s`, which is impossible in the second part of the lemma if `K_2 > 2/ε_6`. So let Case B hold, `a_j < ε_6s`. Multiply lengths by `s^{-1}`; let `α = a_j/h`, `⨍_{D_1(x)}α = 1`, `s/h <= 1/K_2`, `h <= ε_6`. As in Lemma 10, `L = log(a_j + κs)` has energy `<= C` on `D_{3/2}(x)` and small energy on the discs `D_δ(y')`, `y' ∈ D_1(x)`, if `δ, κ^{-1}, ε_6` are small. So for given `p` and suitable fixed `δ`, `κ`: `α + κs/h` and its inverse are bounded in `L^p(D_{1/2}(x))`. By Lemma 12 (`E(x,s) <= C`), Lemma 4 and (3.16), (4.25) holds with `ζ² = C(E(x,s) + s²)` for `y ∈ D_{1/8}(x)`, `r <= 1/8`; and `ζ²` is as small as we like, by (1.5), (4.4), if `ε_6` and `t_2` are small. So we have (4.26) (with `s/h` in place of `t_j/h_j`), and as in the proof of the claim `∫_{D_r(y)}|∇α|² <= Cr^{2β''}`; so `α` is bounded in `C^{0,β''}(D_{1/16}(x))`. Let `p > 2/β''` and let `α(y) = ϱ` for some `y ∈ D_{1/16}(x)`. On the disc of radius `r = (ϱ + κ/K_2)^{1/β''}` around `y`, `α + κs/h <= C(ϱ + κ/K_2)`, and the bound for the inverse in `L^p` gives `r²(ϱ + κ/K_2)^{-p} <= C`, so `ϱ + κ/K_2 >= c`. For `K_2 >= 2κ/c` we get `ϱ >= c/2`.
The second estimate (4.27) follows from (3.14) and (4.18). For the first one let `r = ca_j(y)` (new scale). By (3.3), (3.14) `r|∇²a_j| <= C( E(y,2a_j(y))^{1/2} + a_js ) <= Ch^{β'}` on `D_r(y)`, and `⨍_{D_r(y)}|∇a_j|² <= Ch²r^{2β''-2} <= Ch^{2β''}`. ∎

## E.5 The contact points

Let `(p^+,p^-) = (p_i^+,p_i^-)` be a contact pair, `Ĝ = A_{F_0}(p^+) + A_{F_0}(p^-)` with the eigenvalues `0 < g_1 <= g_2`, and

(5.1) `s_1 = (1 + 3g_1/g_2)^{1/2} ∈ (1,2]` ,  `0 < β < s_1 - 1` ,  `β < β' < 1` , `β < β'' < β'`.

(For several pairs we take the smallest `s_1`.) Let `ϱ_1` be as at the end of Section 3.3. For a subsequence one of two things happens:

(A) `G_j >= κ` on `D_{ϱ_1}(p^+) ∪ D_{ϱ_1}(p^-)` with some `κ > 0` that does not depend on `j`;
(B) `min G_j -> 0` on this set.

In Case (A) there is nothing to do in this section. In Case (B) the minimum of `G_j` on `D_{ϱ_1}(p^+)` tends to 0 (if `G_j(x)` is small for `x` near `p^-`, then by Lemma 3 `G_j(σ(x)) <= 2G_j(x)`, and `σ(x)` is near `p^+`). Let `x_* = x_{*,j}` be a point where it is attained. By Lemma 6, `x_* -> p^+`. So for large `j` `x_*` is an interior minimum, `x_*` is tight, and

(5.2) `a_* := a_j(x_*) = G_j(x_*) -> 0` ,  `∇a_j(x_*) = 0` ,  `a_j >= a_*` near `x_*` .

Let `x` be normal coordinates of `(Σ,γ_j)` at `x_*`; we write `|x|` for the distance from `x_*`, and identify quadratic forms on `T_{x_*}Σ` and `T_{p^+}Σ`. For small `R_0` and `j >= j(R_0)` the points of `D_{4R_0}(x_*)` are tight, `a_j` is smooth there, and `sup|∇a_j|` is as small as we like if `R_0` is small (Lemma 5, because `G_j <= a_* + 4c_1R_0`). We also take `4R_0 <= t_2` (Lemma 13, for the fixed number `β''`). In this section `C` does not depend on `R_0`, unless it is said so.

**5.1. The gap at a fixed scale.**

**Lemma 14.** *For small `R_0`, `a_j -> a^{(0)}` uniformly on `D_{2R_0}(p^+)`, where `a^{(0)}` is the gap function of `F_0`: `F_0(x) + a^{(0)}(x)n_0(x)` is the point of the second sheet on the normal line of the first sheet. In particular `a^{(0)}(x) = ½Ĝ(x,x) + O(|x|³)`.*

*Proof.* `a_j` and `σ_j` are uniformly Lipschitz; let `a_∞`, `σ_∞` be limits of a subsequence. As in the proof of Lemma 6, for `x` outside a set whose measure tends to 0, the fibre over `x` is contained in `G_{0.2} ∩ {f < 0.1}`, `<∂_s,∇ℓ_a>` differs on it by `o(1)` from its value at `x`, which is `n_0^a(x) + o(1)`, and `ℓ_j - F_j = o(1)` at both end points. So `F_0(σ_∞(x)) - F_0(x) = a_∞(x)n_0(x)` for almost all `x`, and by continuity for all `x`. Since `σ_∞(x)` is near `p^-`, this is the definition of `a^{(0)}`. The last statement follows from (3.3) for the flat configuration. ∎

**5.2. An upper bound.**

**Lemma 15.** *`a_j(x) <= C(|x|² + a_*)` for `|x| <= R_0`, `j >= j(R_0)`. More generally, if `x ∈ D_{R_0}(x_*)` and `0 < s <= 2R_0`, then*

(5.3) `a_j(x) <= C( ⨍_{D_s(x)}a_jdA + s² )` .

*Proof.* (5.3): let `t_1 ∈ (0,s]` be the largest number with `m_x(t_1) >= K_2t_1²`; it exists, because `m_x(t) -> a_j(x) > 0` for `t -> 0`. By Lemma 13 `a_j(x) <= Cm_x(t_1)`. If `t_1 < s`, then `m_x(t_1) = K_2t_1² <= K_2s²`; if `t_1 = s`, we have the first term in (5.3). Next, for `t <= 3R_0` let `m(t) = m_{x_*}(t)`. If `m(t) >= K_2t²`, then `a_* >= C^{-1}m(t)` by Lemma 13. So `m(t) <= C(t² + a_*)` in all cases. Let `s = |x| + a_*^{1/2}` in (5.3); `D_s(x) ⊂ D_{2s}(x_*)`, so `⨍_{D_s(x)}a_j <= 5m(2s) <= C(s² + a_*)`. ∎

**5.3. The shape of the gap.**

**Lemma 16.** *For every `ε' > 0` there are `R_0 > 0` and `j_0` such that for `j >= j_0`, `|x| <= R_0`*

(5.4) `| a_j(x) - a_* - ½Ĝ(x,x) | <= ε'( a_* + |x|² )` .

*Proof.* *Step 1: compactness.* Let `r_j -> 0`, `r_j >= a_*^{1/2}`, and `α_j(y) = r_j^{-2}a_j(r_jy)`, `|y| <= R_0/r_j`. We claim that for a subsequence

(5.5) `α_j -> α_∞` locally uniformly on `R²` ,  `α_∞(y) = α_0 + ½Ĝ'(y,y)` ,  `α_0 = lim a_*/r_j² ∈ [0,1]` ,  `Ĝ' >= 0` , `tr Ĝ' = tr Ĝ` .

By Lemma 15 `α_j <= C(1 + |y|²)`. We multiply lengths by `r_j^{-1}`; the gap is then `r_jα_j`. We divide (3.9) by `r_j`. On `D_λ` the function `(H + H∘σ)/r_j` is the old sum of the mean curvatures at `x` and `σ(x)`, and it tends uniformly to `tr Ĝ`. On `D_λ` the slopes and the gap tend to 0 in the new scale, so `∫_{D_λ}𝔪 -> 0` by (1.5), Lemma 4 and (4.4). The terms with `V, Y, Z` are at most `C∫|φ|(α_j𝔪 + |∇α_j|𝔪^{1/2}) + C∫|∇φ|α_j𝔪^{1/2}`. With `φ = η²α_j` we see that `α_j` is bounded in `H^1(D_λ)`, because `α_j` is bounded there. So `α_j -> α_∞` weakly in `H^1` and strongly in `L²`, and for fixed `φ` the terms with `𝔪` tend to 0. Hence `Δα_∞ = tr Ĝ`, and `0 <= α_∞ <= C(1 + |y|²)`. So `α_∞` is a polynomial of degree `<= 2`.
The convergence is locally uniform: if `α_∞(y_0) > 0`, choose `s > 0` with `⨍_{D_s(y_0)}α_∞ > K_2s²`. For large `j` Lemma 13 applies to the disc with radius `sr_j`, and gives a uniform Hölder bound for `α_j` near `y_0`. If `α_∞(y_0) = 0`, then `α_∞ <= C|y-y_0|²`, because `α_∞ >= 0` is a quadratic polynomial, and by (5.3) `sup_{D_{s/2}(y_0)}α_j <= C( ⨍_{D_s(y_0)}α_j + s² ) <= Cs²` for `j >= j(s)`. Now `α_j(0) = a_*/r_j²` is the minimum of `α_j` on every `D_λ`; so `α_∞(0) = α_0` is the minimum of `α_∞`, and `α_∞` has no linear part. This proves (5.5).

*Step 2: mean values of the second derivatives.* Let `φ ∈ C_c^∞((1,2))`, `φ_r(x) = r^{-2}φ(|x|/r)`, normalised by `∫φ_rdx = 1`, and let `𝖡_j(r) = ∫a_j∇²φ_rdx`, a symmetric matrix. If `a_j` is a polynomial of degree 2, `𝖡_j(r) = ∇²a_j`. So `𝖡_j(r_j) -> Ĝ'` in the situation of (5.5), and by Lemma 14 `𝖡_j(r) = Ĝ + O(r) + o(1)` for fixed `r` (`o(1)` for `j -> ∞`). We claim: for every `ε_8 ∈ (0,g_1/4)` there is `R_0` such that for large `j`

(5.6) `|𝖡_j(r) - Ĝ| <= ε_8`   for `a_*^{1/2} <= r <= R_0` .

Let `r_1` be the smallest number in `[a_*^{1/2},R_0]` such that (5.6) holds for `r_1 <= r <= R_0`; for small `R_0` and large `j` (5.6) holds with `ε_8/2` on `[R_0/4,R_0]`, by Lemma 14. Let `r ∈ [r_1,R_0/4]` and `𝖠_r = {r/2 <= |x| <= 6r}`. Then

(5.7) `a_j >= cr²` on `𝖠_r` , with `c > 0` depending only on `g_1`, `g_2`,

for large `j`, if `R_0` is small: for `r` in a fixed interval `[r',R_0]` this is Lemma 14, and for `r = r_j -> 0` it follows from (5.5), since `Ĝ' = lim𝖡_j(r_j) >= (g_1/2)·Id`. So by (5.7) and Lemma 15, for a small number `c'` and every `x ∈ 𝖠_r`, Lemma 13 applies to the disc `D_{c'r}(x)`, with `h <= Cr`. This gives

(5.8) `|∇a_j| <= Cr^{β''}` ,  `a_j(|S| + |ω| + |∇u| + Q) <= Cr^{β'}`   on `𝖠_r` ,

and on the other sheet. `∫_{𝒮(𝖠_r)}|∇u|² <= C∫_{𝖠_r}a_j(e + Q²) <= Cr²∫_{𝖠_r}e + Cr^{2β'}` by (5.8). Lemma 4 with `R = c'r/32` gives (with a slightly smaller annulus on the left side, for which we write again `𝖠_r`)

(5.9) `∫_{𝖠_r}Q²dA <= Cr^{β''}∫_{𝖠_r}(e + e∘σ)dA + Cr^{2β'}` ,  `∫_{𝖠_r}|∇a_j|² <= Cr⁴` ;

the last estimate is the bound for `α_j` in `H^1`.
Let `Ψ_r = (1/2π)log|x| * (φ_r - φ_{2r})`. This function is radial, constant for `|x| <= r` and 0 for `|x| >= 4r`, and `|∇^kΨ_r| <= C_kr^{-k}`. So `φ^{ik} = ∂_i∂_kΨ_r` has support in `{r <= |x| <= 4r}`, and `∫φ^{ik}dx = 0`. We have

    𝖡_j(r)_{ik} - 𝖡_j(2r)_{ik} = ∫a_j∂_i∂_kΔΨ_rdx = -∫<∇a_j,∇φ^{ik}>dx .

We compare the last integral with (3.9), where we use the representation (3.11). The errors are:
- `∫φ^{ik}(H + H∘σ)dA = O(r)`, because `H + H∘σ` varies on `𝖠_r` by `O(r)` and `∫φ^{ik}dx = 0`, `dA = (1 + O(r²))dx`;
- the difference between `∫W^{-1}<∇_*a_j,∇_*φ^{ik}>dμ_*` and `∫<∇a_j,∇φ^{ik}>dx` is at most `Cr^{-3}∫_{𝖠_r}|∇a_j|( |∇a_j|² + a_j𝔪^{1/2} + r² ) <= C(r^{1+β''} + r + r²)`, by (5.8), (5.9) and `∫𝔪 <= C`;
- the term with `V`: `Cr^{-2}∫_{𝖠_r}a_j𝔪 <= C∫_{𝖠_r}(e + e∘σ + Q²)dA + Cr²`;
- the term with `Y`: `Cr^{-2}∫_{𝖠_r}( |∇a_j|²𝔪^{1/2} + |∇a_j|(Q + a_j𝔪) ) <= C( r^{β''} + (∫_{𝖠_r}Q²)^{1/2} )`;
- the term with `Z`: `Cr^{-3}∫_{𝖠_r}a_j(Q + a_j𝔪) <= C( (∫_{𝖠_r}Q²)^{1/2} + r )`.
By (5.9) and Cauchy-Schwarz the sum over `r = 2^{-k}r'`, `r' ∈ [R_0/4,R_0/2]`, `r >= r_1`, of all errors is at most `C( R_0^{β''/2} + ∫_Σe dA )`. So for small `R_0` and large `j` `|𝖡_j(r) - Ĝ| <= ¾ε_8` for `r_1 <= r <= R_0`. By continuity `r_1 = a_*^{1/2}`. This proves (5.6).

*Step 3: conclusion.* Suppose that (5.4) is false for some `ε'` and for every `R_0`. Then there are `x_j -> 0` (for `|x_j| >= c > 0` use Lemma 14) for which it is false. Let `r_j = max(|x_j|,a_*^{1/2})`. By (5.5) and (5.6) (for every `ε_8`) `Ĝ' = Ĝ`, and `α_j - a_*/r_j² - ½Ĝ(y,y) -> 0` uniformly for `|y| <= 1`. This is a contradiction. ∎


**5.4. A Liouville lemma.**

**Lemma 17.** *Let `0 < g_1 <= g_2`, `α_0 >= 0`, `α(y) = α_0 + ½(g_1y_1² + g_2y_2²)`, and let `s_1`, `β` be as in (5.1). Let `T ∈ L²_{loc}(R²)` be a trace-free symmetric 2-tensor and `p ∈ L²_{loc}(R²)`, with*

(5.10) `div T = dp` ,  `div div(αT) = 0` ,  `∫_{|y|<λ}( |T|² + p² ) <= Cλ^{2β}` for `λ >= 1` .

*Then `T = 0`, `p = 0`.*

*Proof.* `T`, `p` are tempered distributions. Let `F = p̂` on `R² \ {0}`, `e = ξ/|ξ|`. The first equation says `T̂ξ = Fξ`; since `T̂` is trace-free and symmetric, `T̂ = FΠ`, `Π = 2e⊗e - 1`. The second equation is `Σ_{ab}ξ_aξ_b( α_0 - ½Σ_kg_k∂_k² )(FΠ_{ab}) = 0`. From `Πξ = ξ` and `|ξ|` -homogeneity: `ξ·(∂_kΠ)ξ = 0`, `ξ·(∂_k²Π)ξ = -4(1 - e_k²)`. So on `R² \ {0}`

(5.11) `Σ_kg_k∂_k²F - 4|ξ|^{-2}( g_1e_2² + g_2e_1² )F - 2α_0F = 0` .

The coefficients are smooth on `R² \ {0}`, so `F` is smooth there. Let `ξ_k = g_k^{1/2}η_k`, `η = |η|(cos ϑ, sin ϑ)`, `D(ϑ) = g_1cos²ϑ + g_2sin²ϑ`. Then `|ξ|² = |η|²D`, `g_1e_2² + g_2e_1² = g_1g_2/D`, and (5.11) becomes

(5.12) `𝓛F := Δ_ηF - |η|^{-2}q(ϑ)F - 2α_0F = 0` ,  `q = 4g_1g_2/D²` .

*Positive supersolutions.* Let `P = D^{1/2}`. A computation gives `P'' = ( g_1g_2D^{-2} - 1 )P`. So `-P'' + qP = ( 1 + 3g_1g_2D^{-2} )P >= s_1²P`, because `D <= g_2`. Hence `U_± = |η|^{±s_1}P(ϑ)` satisfy `𝓛U_± <= 0` on `R² \ {0}`. If `α_0 > 0`, then also `U = e^{c|η|}` satisfies `𝓛U <= 0` for a small `c > 0`: `𝓛U = ( c² + c|η|^{-1} - q|η|^{-2} - 2α_0 )U`, `q >= q_0 > 0`, and `c|η|^{-1} <= q_0|η|^{-2} + c²/(4q_0)`.

*Bounds for `F`.* For `μ > 0` let `p^μ(y) = p(μy)`; its Fourier transform is `μ^{-2}F(·/μ)` on `R² \ {0}`. For `μ >= 1` (5.10) gives `∫_{|y|<λ}|p^μ|² <= Cμ^{2β-2}λ^{2β}` for `λ >= 1`. So `p^μ` is bounded by `Cμ^{β-1}` in a weighted `L²` space, and `F(·/μ)` is bounded by `Cμ^{1+β}` in a negative Sobolev space on `{½ < |ξ| < 2}`. It satisfies (5.11) with `α_0/μ²` in place of `α_0`. By interior elliptic estimates

(5.13) `|F(ξ)| <= C|ξ|^{-1-β}` for `0 < |ξ| <= 1` .

For `μ <= 1`, `∫_{|y|<λ}|p^μ|² <= Cμ^{-2}λ^{2β}` for `λ >= 1`, so if `α_0 = 0`, then `|F(ξ)| <= C|ξ|^{-1}` for `|ξ| >= 1`. If `α_0 > 0`, interior estimates on discs of radius `½` give `|F(ξ)| <= C(1+|ξ|)^N` for `|ξ| >= 1` with some `N`.

*`F = 0`.* Since `s_1 > 1 + β`, `|F| = o(U_-)` for `η -> 0`. For `|η| -> ∞`, `|F| = o(U_+)` if `α_0 = 0`, and `|F| = o(U)` if `α_0 > 0`. Let `U' = U_- + U_+` or `U' = U_- + U`, respectively. For every `ε > 0` the functions `εU' ± Re F`, `εU' ± Im F` are `>= 0` near 0 and near infinity, and `𝓛(εU' ± Re F) <= 0`; the zero order coefficient of `𝓛` is negative. So these functions are `>= 0` by the maximum principle. With `ε -> 0` we get `F = 0`.
So `p̂` and `T̂ = FΠ` have support in `{0}`; `p` and `T` are polynomials. As `∫_{|y|<λ}(|T|² + p²) <= Cλ^{2β}` with `β < 1`, they are 0. ∎

(`code/check_liouville.py` verifies (5.11), (5.12) and the formula for `P''` symbolically.)

**5.5. Decay of the energy near the contact point.** Let `ε' = min(½,g_1/4)`; then (5.4) gives `½a_* + ¼g_1|x|² <= a_j(x) <= 2a_* + g_2|x|²` on `D_{R_0}(x_*)`. We fix `R_0` as in Lemma 16 for this `ε'` (and also small enough for (5.14) below). Let `r_i = 2^ia_*^{1/2}`, `0 <= i <= N`, where `N = N_j` is the largest number with `r_N <= R_0/2`; `A_0 = {|x| < r_0}`, `A_i = {r_{i-1} <= |x| < r_i}` for `i >= 1`, and

    E_i = ∫_{A_i}( e + e∘σ )dA + r_i^{-1}∫_{𝒮(A_i)}|∇u|²dvol .

From now on constants may depend on `R_0`. We have

(5.14) `E_i <= Cδ_j²`   for `0 <= i <= N-1` .

For the integrals over `Σ` this is the definition of `δ_j`. Let `J_i = ∫_{𝒮(A_i)}|∇u|²`. `a_j <= Cr_i²` on `A_i`, so `J_i <= Cr_i²∫_{A_i}(e + Q²)`, and by Lemma 4, applied to discs of radius `cr_i`, `∫_{A_i}Q² <= C∫_Σe + C( J_{i-1} + J_i + J_{i+1} )` (`J_{-1} = 0`). So `J_i <= Cr_i²( δ_j² + J_{i-1} + J_i + J_{i+1} )` for `i <= N-1`, where `C` does not depend on `R_0`, and `J_N <= ∫_{M_j}|∇u|² <= Cδ_j²`. For small `R_0` we obtain `max_{i<=N-1}J_i <= Cδ_j²`, and then `J_i <= Cr_i²δ_j²`.

**Proposition 18.** *There are `C` and `j_0` such that `E_i <= C(r_i/R_0)^{2β}δ_j²` for `0 <= i <= N-1`, `j >= j_0`. So for `0 < ϱ <= R_0/8`*

(5.15) `limsup_{j->∞} δ_j^{-2}∫_{D_ϱ(x_*)}( e + e∘σ )dA <= Cϱ^{2β}` .

*Proof.* Let `i_j` be an index at which `2^{-2βi}E_i`, `0 <= i <= N-1`, is maximal. If `r_{i_j} >= c > 0` for all `j`, then `E_i <= 2^{2β(i-i_j)}E_{i_j} <= C(r_i/c)^{2β}δ_j²` by (5.14), and the claim is true. Suppose that, for a subsequence, `ρ_j = r_{i_j} -> 0`. Let `e_j² = E_{i_j}`, so `e_j -> 0`. We multiply lengths by `ρ_j^{-1}`, with the coordinates `y = x/ρ_j`. By Lemma 16 (for every `ε'`)

    α_j(y) = ρ_j^{-2}a_j(ρ_jy) -> α_∞(y) = α_0 + ½Ĝ(y,y)   locally uniformly on R² ,

with `α_0 = lim a_*/ρ_j²`, which is `4^{-i}` if `i_j = i` for infinitely many `j`, and 0 if `i_j -> ∞`. Let `Ω = {α_∞ > 0}`, which is `R²` if `α_0 > 0` and `R² \ {0}` if `α_0 = 0`. Since `E_i <= 2^{2β(i-i_j)}e_j²`, the energy satisfies, for every `λ > 0` if `α_0 = 0`, and for `λ >= 1` if `α_0 > 0`,

(5.16) `∫_{|y|<λ}( e + e∘σ )dA <= Cλ^{2β}e_j²` ,   `∫_{𝒮({λ/2<|y|<λ})}|∇u|² <= Cλ^{1+2β}e_j²` ,

for large `j`. Let `z ∈ Ω`. There is `s > 0` such that Lemmas 12 and 13 can be applied to the disc with centre `z` and radius `s` (new scale), because `α_∞ > 0` near `z`, and the mean value of the gap in the old scale is `>= cρ_j²`, which is `>= K_2(sρ_j)²` for small `s`. With (5.16) we get `E(y,r) <= C_zr^{2β'}e_j²` for the points `y` of both sheets near `z` and `r <= s/4`. So after a multiplication of the lengths by a constant that depends on `z`, the situation (TS) of 4.3 holds near `z`, with `t_j = h_j = ρ_j` up to constants; (4.6) follows from Lemma 16 and the bound for `α_j` in `H^1` (Lemma 13). Hence by Proposition 11, for a subsequence, on `Ω`:

    u_jS_j/e_j ⇀ T^+ ,  ω_j/e_j ⇀ p^+ ,  σ^*(u_jS_j)/e_j ⇀ T^- ,  (ω_j/e_j)∘σ ⇀ p^-   weakly in L²_{loc}(Ω) ,

`div T^± = dp^±`, `p^+ + p^- = 0`, and `∇_Σu_j/e_j -> ∇v` strongly in `L²_{loc}(Ω)`, `Δv = 0`. By (5.16) the limits belong to `L²_{loc}(R²)`, and `∫_{|y|<λ}( |T^±|² + (p^±)² + |∇v|² ) <= Cλ^{2β}` for `λ >= 1`. If `α_0 = 0`, the equations extend from `R² \ {0}` to `R²`: let `η_ϱ` be a cut-off function that is 1 on `|y| < ϱ`, 0 for `|y| > 2ϱ`, `|∇^kη_ϱ| <= Cϱ^{-k}`; for a test function `φ` the terms with derivatives of `η_ϱ` are at most `Cϱ^{-1}∫_{|y|<2ϱ}( |T^±| + |p^±| + |∇v| ) -> 0`.
`T^+ + T^-` is trace-free and divergence-free on `R²`, and the growth condition with `β < 1` gives `T^+ + T^- = 0`, as in Case I of the proof of Lemma 12. In the same way `∇v = 0`. By Proposition 11(iii) the convergence is strong in `L²_{loc}(Ω)`, and `div div(α_∞T^+) = 0` on `Ω`; if `α_0 = 0`, this also extends to `R²`, because `ϱ^{-2}∫_{|y|<2ϱ}|α_∞T^+| <= C∫_{|y|<2ϱ}|T^+| -> 0`. By Lemma 17 `T^+ = 0`, `p^+ = 0`, so also `T^- = 0`, `p^- = 0`. The closure of the set `A_{i_j}/ρ_j` is the compact set `{½ <= |y| <= 1} ⊂ Ω`, or `{|y| <= 1}` if `i_j = 0`, and then `α_0 = 1`, `Ω = R²`. So `E_{i_j}/e_j² -> 0`; for the integrals of `|∇u|²` over the slab this is the remark after (4.8). This contradicts `E_{i_j} = e_j²`. ∎

## E.6 Conclusion

**6.1. Strong convergence.** Let `v_j, p_j, T_j` be as in Lemma 1, and `μ_j = δ_j^{-2}( |S_j|² + ω_j² + |∇u_j|² )dA`, `μ_j(Σ) <= 1`. Let `ϱ > 0` be small, and let `Σ_ϱ` be the complement in `Σ` of the discs `D_ϱ(p_i^±)` for those contact pairs for which Case (B) holds. For these pairs `x_{*,j} -> p_i^+`, `σ(x_{*,j}) -> p_i^-`, and `σ` is almost an isometry near `x_{*,j}`; so by (5.15), applied with `2ϱ`,

(6.1) `limsup_{j->∞} μ_j(Σ \ Σ_ϱ) <= Cϱ^{2β}` .

By Lemma 6 and the definition of Case (A) there is `κ(ϱ) > 0` with `G_j >= κ(ϱ)` on `Σ_ϱ` for large `j`. So Lemma 12 applies to the discs with centre `x ∈ Σ_ϱ` and a fixed radius `s = s(ϱ)`, and by (1.5)

(6.2) `μ_j(D_t(y)) <= C_ϱt^{2β'}`   for `y ∈ Σ_ϱ`, `0 < t <= t(ϱ)` .

(a) *`∫_Σ|w_j|dμ_j -> 0`.* On `Σ \ Σ_ϱ` we use `|w_j| <= C` and (6.1). On `Σ_ϱ` Lemma 9 and (6.2) give `∫_{Σ_ϱ}w_j²dμ_j <= C_ϱ‖w_j‖²_{H^1(Σ)} -> 0`. (Lemma 9 is applied to the restriction of `μ_j` to `Σ_ϱ`. For a centre `y ∉ Σ_ϱ` the set `D_r(y)∩Σ_ϱ` is empty or contained in `D_{2r}(y')` with some `y' ∈ Σ_ϱ`.) So `limsup∫|w_j|dμ_j <= Cϱ^{2β}` for every `ϱ`.

(b) *`∇_Σv_j -> 0` in `L²(Σ)`, `∇v_j -> 0` in `L²(M_j)`.* By N.(1.2)

    ∫_Σ|∇v_j|² = -∫_Σv_j( u_j𝒦_j - Hω_j )/δ_j <= C‖v_j‖_{L²}( ‖S_j‖_{L²} + ‖ω_j‖_{L²} )/δ_j + C∫_Σ|w_j||S_j|²/δ_j² -> 0 ,

since `v_j -> 0` in `L²(Σ)` (Lemma 1(iv)) and by (a). In the same way N.(1.4), divided by `δ_j²`, gives `∫_{M_j}|∇v_j|² -> 0`.

(c) *`p_j -> 0` in `L²(Σ)`.* Let `x ∈ Σ_ϱ` and `c = c_0κ(ϱ)`. By Lemma 2 the normal exponential map gives Fermi coordinates on `𝒞_c(x)`, and `|A_s| <= C_ϱ` there. Let `Z = η∂_s` with a cut-off function `η >= 0`, `η = 1` near `D_{c/4}(x)`, with support in `𝒞_{c/2}(x)`. As in Case I of the proof of Lemma 12, `∫_Ση( p_j² - |∇_Σv_j|² ) = O( C_ϱ∫_{M_j}|∇v_j|² ) -> 0`. So `p_j -> 0` in `L²(Σ_ϱ)`. With (6.1), `limsup‖p_j‖²_{L²(Σ)} <= Cϱ^{2β}` for every `ϱ`.

(d) *`T_j -> 0` in `L²(Σ)`.* By N.(1.1) `div T_j = dp_j - A_{F_j}(∇v_j,·) -> 0` in `H^{-1}(Σ)`. `div` is elliptic and injective on trace-free symmetric tensors on the sphere `(Σ,γ_j)`, with uniform estimates, since `γ_j -> γ_0`. So `T_j -> 0` in `L²(Σ)`.

Now `|S_j| <= |u_jS_j|/θ`, so `1 = δ_j^{-2}∫_Σ( |S_j|² + ω_j² + |∇u_j|² + w_j² ) <= θ^{-2}‖T_j‖² + ‖p_j‖² + ‖∇v_j‖² + ‖v_j‖² -> 0`, a contradiction. This proves the first statement of Theorem N⁺.

**6.2. The second statement.** If `(M,g,u)` is flat with `u = 1`, then `m_ADM(g) = 0`, and by Theorem 1 `F` is injective on `B̄`. So for noninjective `F ∈ 𝒱` there is no static vacuum exterior with (S), `u >= θ` on `∂M` and mass `<= m_0`. ∎

**6.3. Proof of Corollary N⁺.** The estimates `cd² <= m_S(F_d) <= Cd²` are Theorem P and Theorem Q. Let `θ > 0` (we may assume `θ < 1`), and let `m_0`, `𝒱` be as in Theorem N⁺ for `F_0`, `θ`. For small `d`, `F_d ∈ 𝒱`, `Cd² <= m_0`, and `F_d` is not injective, because `h_r(F_d) > 0`. So by Theorem N⁺ there is no static vacuum (S)-exterior of `F_d` with `u >= θ` on `∂M` and mass `<= Cd²`, in particular none with mass `m_S(F_d)`. ∎

---

# Part F. Proof of Theorem N⁺⁺

Reading: (S), and as in Theorems N and N⁺ only (E) is used: *`M` is orientable, and no finite union of disjoint embedded stable minimal spheres in the interior of `M` encloses `∂M`*. (For exteriors with (U) that are not orientable see Part G.) Notation, identities N.(1.1)-N.(1.5), N.(4.1), N.(4.2) and Lemmas N.1-N.6 are those of Part D; "Lemma 1⁺", "Lemma 2⁺", "(K1)⁺"-"(K3)⁺" are Lemmas 1, 2 and the facts (K1)-(K3) of Part E (Theorem N⁺). Lemmas and formulas without such a mark belong to this part.

## F.0 Statement

`F_0: B̄ -> R³` is a smooth immersion that is injective on `B`, but not on `B̄`, and satisfies (H1), (H2) of Theorem N⁺: `H > 0`, and all contacts are nondegenerate. Theorem N⁺ says that static vacuum exteriors of small mass near `F_0` are flat if `u >= θ` on `∂M`. Here the lower bound for `u` is replaced by other conditions. Those in (b) and (c) concern only `(M,g)`, and they become weaker and weaker as the mass tends to 0.

**Definition.** Let `ι ∈ (0,1]`. The boundary of an exterior `(M,g)` is *`ι`-separated* if
(s1) `d_{∂M}(x,y) <= 2d_M(x,y)` for all `x,y ∈ ∂M` with `d_M(x,y) < ι`;
(s2) for all `x ∈ ∂M` the normal geodesic `c_x(s) = exp_x(sν)` exists for `0 <= s < ι`, and `d_M(c_x(s),∂M) = s`.

(`d_{∂M}` is the distance in `(∂M,γ)`. (s1) says that two points of `∂M` that are close in `M` are close in `∂M`; (s2) says that the normal geodesics of length `< ι` minimise the distance to `∂M`, so `∂M` has a collar of width `ι`. For every exterior there is some `ι > 0` with this property, and if `∂M` is `ι`-separated, it is `ι'`-separated for `ι' <= ι`.)

**Theorem N⁺⁺.** *Let `F_0` satisfy (H1), (H2). In the following, `(M,g,u)` is a static vacuum exterior of `F` with (S), `m = m_ADM(g) > 0` and `S = A_M - A_F` on `∂M`.*

(a) *For every `ε > 0` there are `m_0 > 0` and a neighbourhood `𝒱` of `F_0` in `C^∞(B̄,R³)` such that for all `F ∈ 𝒱` and all `(M,g,u)` with `m <= m_0`*

    ∫_{∂M}u|S|² log( 1 + |S| ) dA >= 4π - ε .

(b) *For all `q ∈ (2,∞]` and `p ∈ (1,∞]` there are constants `C, c, m_0 > 0` and a neighbourhood `𝒱` of `F_0` such that for all `F ∈ 𝒱` and all `(M,g,u)` with `m <= m_0`*

    ∫_{∂M}u|S|² dA <= C m^{1/2} ,    ‖A_M‖_{L^q(∂M)} >= exp( c m^{-1/2} ) ,    ‖Ric_g(ν,·)‖_{L^p(∂M)} >= exp( c m^{-1/2} ) .

(c) *There are `c, m_0 > 0` and a neighbourhood `𝒱` of `F_0` such that for all `F ∈ 𝒱` and all `(M,g,u)` with `m <= m_0` the boundary `∂M` is not `exp( -c m^{-1/2} )`-separated.*

*If `F` is not injective, every exterior of `F` has positive mass (Theorem 1); so then (a)-(c) hold for all static vacuum exteriors of `F` with (S) and mass `<= m_0`.*

**Corollary N⁺⁺.** *Let `F_d`, `0 < d < d_0`, be a family as in Corollary N⁺, and `ε > 0`. There are `c > 0` and `d_1 > 0` such that for every `d ∈ (0,d_1)` the infimum `m_S(F_d)`, which is positive, is not attained by any static vacuum (S)-exterior `(M,g,u)` of `F_d` that has at least one of the following properties:*
- `∫_{∂M}u|S|² log(1 + |S|) dA <= 4π - ε` ;
- `max_{∂M}|A_M| < exp( c/d )` ,  *or*  `max_{∂M}|Ric_g| < exp( c/d )` ;
- *`∂M` is `exp( -c/d )`-separated.*

(The size `exp(c/d)` is the one that a heuristic argument suggests: the two sheets press on each other with a force `λ` of the order `d`, so `u ≈ 1 - (λ/2π)log(1/r)` at the distance `r` from the contact point, and this is small only for `r` of the order `exp(-c/d)`.)

*Proof.* By Corollary N⁺ `0 < m_S(F_d) <= C_1d²`. Let `d` be so small that `F_d` belongs to the neighbourhoods `𝒱` of the theorem, and `C_1d² <= m_0`. Let `(M,g,u)` be a static vacuum (S)-exterior of `F_d` with the mass `m = m_S(F_d)`. Then `m^{-1/2} >= C_1^{-1/2}/d`, and (b) for `q = p = ∞` gives `max|A_M| >= exp( c/d )`, `max|Ric_g| >= max|Ric_g(ν,·)| >= exp( c/d )` with a new constant `c`. By (c) `∂M` is not `exp( -c/d )`-separated, because a boundary that is `ι`-separated is `ι'`-separated for `ι' <= ι`. For the first property we use (a) with `ε/2`. ∎

So a static vacuum (S)-exterior that attains `m_S(F_d)` for small `d` must have curvature at least `exp(c/d)` at some point of `∂M`, and, besides, either two points of `∂M` at a distance below `exp(-c/d)` in `M` whose distance in `∂M` is more than twice as large, or a normal geodesic of `∂M` of length below `exp(-c/d)` that does not minimise the distance to `∂M` (because of a focal point or of another part of `∂M`). 

*Remarks.* 1. We do not know an example of a nonflat static vacuum exterior as in the theorem. The theorem gives necessary conditions; the aim is to show that there is none.
2. (b) and (c) use the static equation; they are false for other exteriors of small mass. Let `F ∈ 𝒱` be injective on `B̄`, `M = R³ \ F(B)`, `g = φ⁴δ`, `φ = (1 + a)^{-1}(1 + N)`, where `N` is the Newton potential of a small smooth radial density `>= 0` with support in a shell around `F(B̄)` and `a` is the constant value of `N` inside the shell. Then `g = δ` near `∂M`, so the data are exact, `S = 0` and `Ric_g = 0` on `∂M`, and `∂M` is `ι`-separated with a fixed `ι`. The scalar curvature is `>= 0`, the mass is positive and as small as we like, and there is no closed minimal surface, because the spheres `|x| = r` are strictly mean convex.

We write

    Λ_1 = Λ_1(M,g,u) = ∫_{∂M}u|S|² dA .

(a) and (b) are proved in Section 7 from Lemma 1, Lemma 2(i), Proposition 11 (only for (b)) and Theorem N⁺; Sections 3-5 are not needed for them. (c) is proved in Section 6 from Proposition 11, Theorem N⁺ and the following theorem.

**Theorem L (a lower bound for the lapse).** *Let `F_0` satisfy (H1), (H2), and let `0 < c_* < 4π`, `0 < θ < 1 - c_*/4π`. There are `m_0 > 0` and a neighbourhood `𝒱` of `F_0` in `C^∞(B̄,R^3)` such that for all `F ∈ 𝒱`: if `(M,g,u)` is a static vacuum exterior of `F` with (S), `m_ADM(g) <= m_0`, and if `∂M` is `ι`-separated for some `ι ∈ (0,1]` with*

(0.1)  `ι >= exp( -c_*/Λ_1 )` ,

*then `u >= θ` on `∂M`.* (If `Λ_1 = 0`, (0.1) is the condition `ι > 0`.) *So, by Theorem N⁺, `M` is flat if `m_0` and `𝒱` are small enough.*

*Why `4π`.* The mean value of `u` on circles of radius `r` in `∂M` has the derivative `(1/2π)∫_{D_r}Δ_{∂M}u <= Λ_1/4π + O(r)` with respect to `log r`. So at the radius `exp(-c_*/Λ_1)` it is at least `1 - c_*/4π - o(1)`. If `|S| <= exp(c_*/Λ_1)`, the mean values do not change much below this radius; this is the idea of (a) and (b). For Theorem L the work consists in the exclusion of regions that are much smaller than `ι` and in which `u` is much smaller than this mean value ("one-sided cores", Section 4).

**The sequences.** All proofs are by contradiction, with a fixed sequence:

(0.2) `F_j -> F_0` in `C^∞`, `(M_j,g_j,u_j)` static vacuum exteriors of `F_j` with (S), `m_j = m_ADM(g_j) -> 0`, not flat.

Then `m_j > 0`, and `Λ_{1,j} > 0` by N.4.1 (Section D.4, 4.1). (If `m_j = 0`, then by Theorem 1 `M_j` is flat, `u_j = 1`, `S_j = 0`.) For the proof of Theorem L (the end of Section 2 from (2.3) on, and Sections 3-5) we assume moreover that the theorem is false for `c_*`, `θ` and that (0.2) is a sequence of counterexamples: there are `ι_j ∈ (0,1]` such that `∂M_j` is `ι_j`-separated, `ι_j >= exp(-c_*/Λ_{1,j})` and `min_Σu_j < θ`.
We pass to subsequences without mention and often omit `j`. `Σ = ∂M_j`, `w = u - 1`, `ω = u_ν`, `S = A_M - A_F`, `𝒦 = ½|S|² + <S,A_F>`, `∇` on `Σ` is the tangential gradient `∇_Σ` if nothing else is said. `C, c > 0` and the constants with an index (`c_5`, `k_7`, …) do not depend on `j`; they depend on `F_0`, `c_*`, `θ` and possibly on the sequence, which is fixed. `o(1) -> 0` for `j -> ∞`.

## F.1 Estimates that do not need a lower bound for the lapse

**Lemma 1.** *For every sequence (0.2): (i) `sup_{M_j}u_j <= C`. (ii) `ε_j² := ∫_Σ( u_j|S_j|² + ω_j² + |∇u_j|² + w_j² )dA -> 0`. So `Λ_{1,j} <= ε_j² -> 0` and `∫_Σ|u_jS_j|² <= Cε_j²`.* (Neither the separation nor `min_Σu_j < θ` is used.)

*Proof.* In the proof of Lemma 1⁺, Step 1 and the part of Step 2 before the words "Since `u_j >= θ`" do not use `u >= θ` (and the parts of Section 4 of Part D that are quoted there do not use a bound for `|A_M|`). They give (i), `u_j -> 1` in `L^p(Σ)` for `p < ∞`, and (from N.(4.2)) `∫_Σu_j|S_j|² -> 0`. So `∫|u_jS_j|² <= C∫u_j|S_j|² -> 0`. By N.(1.1) and `div A_F = dH`, `dω_j = div(u_jS_j) + div(u_jA_{F_j}) - u_jdH_j -> 0` in `H^{-1}(Σ)`; the mean value of `ω_j` is `4πm_j/|Σ| -> 0`; so `ω_j -> 0` in `L²(Σ)`. By N.(1.2) `∫|∇u_j|² = -∫w_j(u_j𝒦_j - H_jω_j) <= C∫( u_j|S_j|² + |u_jS_j| + |w_jω_j| ) -> 0`. ∎

## F.2 Mean values on circles

Let `r_1 ∈ (0,1/10)` be small (depending on `F_0` only), so that on the discs `D_{8r_1}(z)` of `(Σ,γ_j)`, `j` large, there are geodesic polar coordinates, `γ_j = ds² + 𝔤²dφ²`, `|𝔤 - s| <= Cs³`, and that on them the estimates for the Laplace operator that are used below hold with the constants of the flat disc up to a factor 2. For `z ∈ Σ`, `0 < s <= 8r_1` let

    U(z,s) = (1/2π)∫_0^{2π}u(s,φ)dφ ,   Λ(z,s) = ∫_{D_s(z)}u|S|² dA ,   K(z,s) = Λ(z,s)/U(z,s) .

(These are continuous functions of `(z,s)`, and `U(z,s) -> u(z)` for `s -> 0`.) By N.(1.2)

(2.1) `Δ_Σu = ½u|S|² + 𝔮` ,  `𝔮 = u<S,A_F> - Hω` ,  `∫_{D_s(z)}|𝔮|dA <= Cε_js` ,  `‖𝔮‖_{L²(Σ)} <= Cε_j` .

**Lemma 2.** *For every sequence (0.2): let `z, x ∈ Σ`, and in (i)-(iii) `0 < t' < t <= 4r_1`.*
(i) `|U(z,t) - U(z,t') - (1/4π)∫_{t'}^tΛ(z,s)ds/s| <= Cε_jt` . *So `U(z,t') <= U(z,t) + Cε_jt`.*
(ii) *If `K(z,s) <= k` for `t' <= s <= t`, `k <= 2`, then `U(z,t') >= (t'/t)^{k/4π}( U(z,t) - Cε_jt )`.*
(iii) `sup_{D_t(z)}u <= C( U(z,2t) + ε_jt )` .
(iv) *There are `c_4 ∈ (0,1)`, `C_4` such that for `ρ <= r_1`, `d_Σ(x,z) <= ρ`, `ρ/16 <= t <= ρ`: `U(x,t) >= c_4U(z,2ρ) - C_4( Λ(z,4ρ) + ε_jρ )` .*
(v) *If `t <= r_1` and `d := d_Σ(x,z) + |t' - t| <= t/4`, then `|U(x,t) - U(z,t')| <= C (d/t)( U(z,4t) + Λ(z,4t) + ε_jt )` .*

*Proof.* (i) `s∂_sU = (1/2π)∮_{∂D_s}∂_nu dl + 𝔯'`, `|𝔯'| <= Cs²∮_{∂D_s}|∇u|dl`, and `∮_{∂D_s}∂_nu = ∫_{D_s}Δ_Σu`. So by (2.1) `s∂_sU = Λ/4π + 𝔯`, `|𝔯| <= Cε_js + Cs²∮_{∂D_s}|∇u|dl`, and `∫_0^t|𝔯|ds/s <= Cε_jt + Ct∫_{D_t}|∇u| <= Cε_jt`. (ii) follows from `∂_{log s}( s^{-k/4π}U ) <= s^{-k/4π}|𝔯|` and `∫_{t'}^t(t'/s)^{k/4π}|𝔯|ds/s <= C(t'/t)^{k/4π}ε_jt`, because `k/4π < ½`.
For (iii)-(v) we write on a disc `D ⊂ Σ` with centre `z`

(2.2) `u = h - N_1 - N_2` ,  `Δ_Σh = 0` , `h = u` on `∂D` ;  `-Δ_ΣN_1 = ½u|S|²` , `-Δ_ΣN_2 = 𝔮` , `N_1 = N_2 = 0` on `∂D` .

`h >= 0` and `N_1 >= 0`. Let `G_D` be Green's function of `D`.
(iii) Let `D = D_{2t}(z)`. By the bounds for the Poisson kernel `h <= CU(z,2t)` on `D_t(z)`, and `|N_2| <= sup_x‖G_D(x,·)‖_{L²(D)}‖𝔮‖_{L²} <= Ctε_j`. So `u <= h + |N_2|` gives (iii).
(iv), (v) Let `D = D_{4R}(z)`, `R = ρ` in (iv) and `R = t` in (v). By the bounds for the Poisson kernel `cU(z,4R) <= h <= CU(z,4R)` on `D_{3R}(z)`, `|∇h| <= CR^{-1}U(z,4R)` there. The mean value of `N_1` on `∂D_t(x)` is `∫½u|S|²(y)Ḡ_x(y)dA(y)`, where `Ḡ_x(y)` is the mean value of `G_D(·,y)` on `∂D_t(x)`; `0 <= Ḡ_x <= C` for `t >= R/16`, and the derivatives of `Ḡ_x(y)` with respect to `x` and to `t` are at most `C/t` (derivatives of a single layer potential with a smooth density on a circle). The same holds for `N_2`, with `∫_D|𝔮| <= Cε_jR`. This gives (v), and (iv) with `U(z,4ρ) >= U(z,2ρ) - Cε_jρ`. ∎

**The top scale.** From here to the end of Section 5 we consider the contradiction sequence for Theorem L (Section 0). Let `θ_1 = ½(1 - c_*/4π) ∈ (0,½)` and `τ_j = c_3ι_j`, where `c_3 = r_1/100`. For every `c_2 ∈ (0,1)` and `j >= j(c_2)`

(2.3) `U(z,t) >= 2θ_1 - o(1) >= θ_1`   for `z ∈ Σ`, `c_2ι_j <= t <= r_1` ;  so `K(z,t) <= Λ_{1,j}/θ_1 -> 0` for these `t`.

Indeed `|U(z,r_1) - 1| <= C‖w‖_{H^1(Σ)} -> 0` by the trace theorem, and by Lemma 2(i) and (0.1)

    U(z,t) >= U(z,r_1) - (Λ_{1,j}/4π)log(r_1/t) - Cε_j >= 1 - o(1) - (Λ_{1,j}/4π)( log(1/c_2) + c_*/Λ_{1,j} ) = 1 - c_*/4π - o(1) .

*Consequence of (ii).* If `z ∈ Σ`, `0 < s <= τ_j` and `K(z,t) <= 2` for `s <= t <= τ_j`, then, since `2/4π < 1/6`,

(2.4) `U(z,t) >= ½θ_1(t/τ_j)^{1/6}` and `ε_jt <= o(1)(t/τ_j)^{5/6}U(z,t)`   for `s <= t <= τ_j` .

So the errors `ε_jt` are negligible in comparison with `U(z,t)`.

## F.3 Regularity where the flux is small

For `η ∈ (0,1/100]` and `y ∈ Σ` let `ρ_η(y) = ρ_{j,η}(y)` be the supremum of the numbers `r ∈ (0,r_1]` such that, with `𝒞_r(y) = {c_{y'}(s) : y' ∈ D_r(y), 0 <= s < r}`,
(i) `(y',s) -> c_{y'}(s)` is a diffeomorphism from `D_r(y) × [0,r)` onto `𝒞_r(y)`, and `𝒞_r(y) ∩ Σ = D_r(y)`;
(ii) `r²|Rm| + r|∇log u| <= η` on `𝒞_r(y)`, `r|S| <= η` on `D_r(y)`.
(`∇` in (ii) is the gradient in `M`.) `ρ_η(y) > 0`, and (i), (ii) hold for all `r < ρ_η(y)`. If `d_Σ(y,y') <= δ < r`, then `𝒞_{r-δ}(y') ⊂ 𝒞_r(y)`, so `ρ_η(y') >= ρ_η(y) - δ`: `ρ_η` is Lipschitz with constant 1, and for fixed `j` it has a positive minimum on `Σ`.

**Lemma 3.** *There is `c_5 ∈ (0,1)`, and for every `η ∈ (0,1/100]` there are `k(η) ∈ (0,1)` and `j(η)` such that: if `j >= j(η)`, `x ∈ Σ`, `0 < r <= τ_j`, and for all `y ∈ D_r(x)`, `0 < t <= r`*

(3.1) `K(y,t) <= k(η)` ,  `∫_{D_t(y)}( |ω| + |∇_Σu| )dA <= k(η) t U(y,t)` ,

*then `ρ_η >= c_5r` on `D_{r/2}(x)`.*

*Proof.* *Step 1.* We first prove this for `η = η_0 := 1/200` with some constant `2c_5` in place of `c_5`. Otherwise there are (for a subsequence of `j`) `x_j`, `r_j`, for which (3.1) holds with constants `k_j -> 0`, and points of `D_{r_j/2}(x_j)` at which `ρ_{η_0}/r_j -> 0`. Choose `p_j ∈ D_{r_j}(x_j)` at which the quotient `ρ_{η_0}(y)/(r_j - d_Σ(y,x_j))` is minimal (the quotient is continuous on `D_{r_j}(x_j)` and tends to `∞` at the boundary). Multiply lengths by `ρ_{η_0}(p_j)^{-1}`. In the new scale `ρ_{η_0}(p_j) = 1`, `L_j := r_j - d_Σ(p_j,x_j) -> ∞`, hence also `ι_j -> ∞`, and the scaling factor tends to `∞`. Let `λ > 0`. By (s1) every point of `Σ` whose distance from `p_j` in `M_j` is `<= λ` belongs to `D_{2λ}(p_j)`, and there `ρ_{η_0} >= ½(L_j - 2λ)/L_j >= ¼` for large `j`. So the geometry of `M_j` is bounded near `p_j` as in Step 2 of the proof of Lemma 2⁺, and for a subsequence `(M_j,p_j)` converges in `C^{1,α'}` on bounded sets to a complete connected manifold `(M_∞,p_∞)` with boundary. By (s1) the whole boundary is the limit of the discs `D_λ(p_j)`, `λ -> ∞`. These discs converge in `C^∞` to flat discs, and `A_F`, `H` with their derivatives tend to 0. So `∂M_∞` is isometric to `R²` (embedded, because distances in `Σ` converge).

Let `û_j = u_j/u_j(p_j)`, `ω̂_j = ω_j/u_j(p_j)`. `log û_j` is bounded in `C^1` on bounded sets, by (ii) and by the interior estimate (K1)⁺. By (3.1), for fixed `y`, `t`: `∫_{D_t(y)}û_j|S_j|² -> 0`, `∫_{D_t(y)}( |ω̂_j| + |∇_Σû_j| ) -> 0`. So `S_j -> 0` in `L²_{loc}(Σ)`, `ω̂_j -> 0` in `L^1_{loc}(Σ)`, `û_j -> 1` uniformly on bounded subsets of `Σ`. Now Step 3 of the proof of Lemma 2⁺ applies: `S_j`, `ω̂_j` tend to 0 and `û_j -> 1` in `C^α_{loc}`, `C^α_{loc}`, `C^{2,α}_{loc}(Σ)` (there `ω̂_j` and `∇_Σû_j` are small in `L²_{loc}`; here we know this only in `L^1_{loc}`, but `S_j`, `div S_j = Ric(ν,·)^T` and `∇û_j` are bounded, so N.(1.1), N.(1.2) give bounds in `W^{1,q}_{loc}` for `ω̂_j` and `∇_Σû_j`, and by interpolation the smallness in `L^1_{loc}` is enough); by Schauder's estimates up to the boundary and unique continuation `û_j -> 1` in `C^2` on bounded sets of `M_j`, `Ric_{g_j} = û_j^{-1}∇²û_j -> 0` uniformly on bounded sets. So `M_∞` is flat and `∂M_∞` is totally geodesic.

*`M_∞` is a half space.* In `M_j`, `d(c_x(s),Σ) = s` for `s < ι_j`, by (s2). So `Φ(x,s) = c_x(s)`, `x ∈ R² = ∂M_∞`, `s >= 0`, is a local isometry from the half space into `M_∞`, and `d(Φ(x,s),∂M_∞) = s`. It is injective: let `q = Φ(x,s) = Φ(x',s')`. Then `s = s'`. If `s > 0` and `x ≠ x'`, the two segments from `q` to `∂M_∞` have different directions at `q`, so the path from `Φ(x,s+1)` along the first geodesic to `q` and then along the second one to `x'`, which has length `s + 1`, has a corner at an interior point and can be shortened; this contradicts `d(Φ(x,s+1),∂M_∞) = s + 1`. It is surjective: a path in `M_∞` that starts at a point of the image can be lifted, because the half space is complete and `Φ` maps boundary to boundary and interior to interior. So `Φ` is an isometry, and as in Step 5 of the proof of Lemma 2⁺ we get `ρ_{η_0}(p_j) >= 2` for large `j`, a contradiction. We may assume that `c_5 <= 1/8`.

*Step 2.* For `η ∈ [η_0,1/100]` we have `ρ_η >= ρ_{η_0}`, and Step 1 is enough. Let `η < η_0`, and suppose that the lemma is false for `η` with the constant `c_5` of Step 1. Then there are `x_j`, `r_j` with (3.1) for `k_j -> 0`, and `y_j ∈ D_{r_j/2}(x_j)` with `ρ_η(y_j) < c_5r_j`, while `ρ_{η_0}(y_j) >= 2c_5r_j`. Multiply lengths by `r_j^{-1} >= 1`. (These factors may be bounded; then the discs in `Σ` do not become flat and `A_F` does not tend to 0. As in Step 6 of the proof of Lemma 2⁺ we only use that `û_j -> 1`. (3.1) holds for the centres in `D_{2c_5r_j}(y_j) ⊂ D_{r_j}(x_j)`.) On `𝒞_r(y_j)`, `r < 2c_5`, curvature, `∇log u` and `S` are bounded, and by (3.1), as in Step 1, `S_j -> 0`, `ω̂_j -> 0`, `û_j = u_j/u_j(y_j) -> 1` there, first on `Σ` and then, by the same regularity estimates and unique continuation, `û_j -> 1` in `C^2` and `Rm -> 0` uniformly on `𝒞_{c_5}(y_j)`. So (ii) holds for `r = c_5` (new scale) and large `j`, a contradiction. ∎

**Lemma 4 (small radii).** *There are `C` and `k_0 ∈ (0,1)` with the following property. Let `y ∈ Σ`, `0 < t <= T/4`, `T <= τ_j`, `k ∈ (0,k_0]`, `Y ∈ [1,∞]`, and suppose*
(a) `K(y,t') <= 2` *for `t <= t' <= T`, and `K(y,t') <= k` for `t <= t' <= min(Yt,T)`;*
(b) `∫_{D_{T}(y)}( |ω| + |∇_Σu| )dA <= k^{1/2}TU(y,T)` ,  `ε_jT <= k U(y,T)` .
*Then `∫_{D_t(y)}( |ω| + |∇_Σu| )dA <= C( k^{1/2} + Y^{-1/2} ) t U(y,t)`.*

*Proof.* By Lemma 2(ii) and (b), if `k_0` is small, for `t <= t' <= T`: `U(y,t') >= ½(t'/T)^{1/6}U(y,T)`, so `ε_jt' <= 2(t'/T)^{5/6}kU(y,t')`, and then `U(y,t) >= ½(t/t')^{1/6}U(y,t')`. Let `t_i = min(2^it,T)`, `K_i = K(y,t_i)`; so `K_i <= k` if `2^i <= Y`, and `K_i <= 2` for all `i`. We use (2.2) on `D = D_{T}(y)`, and `|∇G_D(x,y')| <= C|x-y'|^{-1}`. Since `∫_{D_t(y)}|x-y'|^{-1}dA(x) <= C min( t , t²/d_Σ(y,y') )`,

    ∫_{D_t(y)}|∇N_1| <= C t Σ_{i>=1}2^{-i}Λ(y,t_i) <= C t Σ_i2^{-i}K_iU(y,t_i) <= C t U(y,t)Σ_i2^{-5i/6}K_i <= C t U(y,t)( k + Y^{-5/6} ) ,

    ∫_{D_t(y)}|∇N_2| <= C t Σ_i2^{-i}∫_{D_{t_i}(y)}|𝔮| <= C tε_jt log(2T/t) <= C k t U(y,t) .

(The sums are over `i >= 1` with `t_{i-1} < T`.) In the same way, with `t = T`, `∫_D|∇N_1| + ∫_D|∇N_2| <= CT( Λ(y,T) + ε_jT )`. `h` is harmonic, so `|∇h| <= CT^{-2}∫_D|∇h|` on `D_{T/2}(y)`, and `∫_D|∇h| <= ∫_D( |∇u| + |∇N_1| + |∇N_2| ) <= C( k^{1/2} + K(y,T) )TU(y,T)`. So `∫_{D_t(y)}|∇h| <= C(t/T)( k^{1/2} + K(y,T) )t U(y,T) <= C(t/T)^{5/6}( k^{1/2} + K(y,T) )tU(y,t)`; if `K(y,T) > k`, then `T > Yt`, and the bound is `C( k^{1/2} + Y^{-5/6} )tU(y,t)`.

For `ω` we use N.(1.1), `dω = div(uS) + A_F(∇u,·)`, and the inequality `‖ω - ω̄‖_{L²(D')} <= C‖dω‖_{H^{-1}(D')}` on discs `D'` (`ω̄` is the mean value). With Lemma 2(iii), for `t_i <= T/2`

(3.2) `‖ω - ω̄_i‖_{L²(D_{t_i}(y))} <= C( ‖uS‖_{L²(D_{t_i}(y))} + t_iε_j ) <= C K_i^{1/2}U(y,2t_i) + Ct_iε_j` ,

`ω̄_i` the mean value on `D_{t_i}(y)`; here `‖uS‖²_{L²(D_{t_i})} <= sup_{D_{t_i}}u·Λ(y,t_i)`, and `ε_jt_i <= CU(y,2t_i)`. So `|ω̄_i - ω̄_{i+1}| <= Ct_i^{-1}( K_{i+1}^{1/2}U(y,2t_{i+1}) + t_iε_j )`. We sum from `t` up to the largest `t_i <= T/4`; the mean value on a disc of a radius between `T/8` and `T/2` is at most `CT^{-2}∫_D|ω| <= Ck^{1/2}T^{-1}U(y,T)`. The result is

    t|ω̄_0| <= C U(y,t)Σ_i2^{-5i/6}K_i^{1/2} + Ctε_jlog(2T/t) + C(t/T)^{5/6}k^{1/2}U(y,t) <= C( k^{1/2} + Y^{-5/6} )U(y,t) ,

and with (3.2) for `i = 0` the lemma follows. ∎

## F.4 No one-sided cores

**Proposition 5.** *There is `k_{**} ∈ (0,1)` such that for every `k_* ∈ (0,k_{**}]` there is `j(k_*)` with*

    K(z,t) < k_*   for all z ∈ Σ, 0 < t <= τ_j, j >= j(k_*) .

The proof fills this section. `k_*` is fixed; in the course of the proof we assume several times that it is smaller than some constant that depends only on `F_0`, `c_*`, `θ`. Then `j` is large, depending on `k_*`; in this section `o(1)` may depend on `k_*`, but `C, c` do not. Let `c_4` be as in Lemma 2(iv), and

    c_6 = c_4/100 ,   L = exp( c_6/k_* ) .

**4.1. The choice of the core.** Note first: *if `K(z,s) >= k_*` and `K(z,t) <= 2` for `s <= t <= τ_j`, then `s/τ_j -> 0`*, because `k_* <= Λ(z,s)/U(z,s) <= 2θ_1^{-1}Λ_{1,j}(τ_j/s)^{1/6}` by (2.4).
Let `𝓑_j` be the set of all pairs `(z,s)`, `z ∈ Σ`, `0 < s <= τ_j/L`, with

(4.1) `K(z,s) = k_*` ;  `K(z,t) <= k_*` for `s <= t <= Ls` ;  `K(z,t) <= 2 - (s/t)^{1/4}` for `s <= t <= τ_j` .

Suppose that Proposition 5 is false for `k_*`. Then for infinitely many `j` there are `z ∈ Σ`, `t <= τ_j` with `K(z,t) >= k_*`. By (2.3) `K(z,τ_j) -> 0`, so there is a largest `s ∈ [t,τ_j)` with `K(z,s) = k_*`, and `K(z,·) <= k_* <= 1` on `[s,τ_j]`. So `s/τ_j -> 0`, and `(z,s) ∈ 𝓑_j` for large `j`. Hence `𝓑_j ≠ ∅`. For fixed `j`, `U >= min_Σu_j > 0`. So we can choose `(z,s) = (z_j,s_j) ∈ 𝓑_j` with

(4.2) `U_* := U(z,s) <= 2 inf{ U(z',s') : (z',s') ∈ 𝓑_j }` .

We write `|x| = d_Σ(x,z)`. By the remark above `s/τ_j -> 0`, so `Ls/τ_j -> 0`, and by (2.4) `ε_jt <= o(1)U(z,t)` for `s <= t <= Ls`. By Lemma 2(i), (ii), since `L^{-k_*/4π} = e^{-c_6/4π}`,

(4.3) `(1 - c_6)U(z,t) <= U_* <= (1 + o(1))U(z,t)` ,  `Λ(z,t) <= k_*U(z,t) <= 2k_*U_*`   for `s <= t <= Ls` .

**Lemma 6 (no second core nearby).** *If `k_*` is small and `j` large, then for `x ∈ Σ` with `16s <= |x| <= L^{1/2}s`:*

    K(x,t) < k_*  for 0 < t <= |x|/16 ,   U(x,t) >= ½c_4U_*  for |x|/16 <= t <= Ls/4 .

*Proof.* Let `ρ = |x|`. The second statement: Lemma 2(iv) with `max(ρ,t)` in place of `ρ` and (4.3) give `U(x,t) >= (c_4 - o(1) - 2C_4k_*)U_* >= ½c_4U_*`, if `k_*` is small.
Suppose that the first statement is false, and let `t_2` be the largest number in `(0,ρ/16]` with `K(x,t_2) >= k_*`. The discs `D_s(z)` and `D_{t_2}(x)` are disjoint and contained in `D_{2ρ}(z)`, and `s <= 2ρ <= Ls`. So by (4.1), (4.3)

    k_*U(z,s) + k_*U(x,t_2) <= Λ(z,s) + Λ(x,t_2) <= Λ(z,2ρ) <= k_*U(z,2ρ) <= k_*(1 - c_6)^{-1}U_* ,

(4.4) `U(x,t_2) <= 2c_6U_*` .

Since `U(x,ρ/16) >= ½c_4U_*`, `t_2 < ρ/16`, and so `K(x,t_2) = k_*`, `K(x,·) <= k_*` on `[t_2,ρ/16]`. By Lemma 2(ii) `U(x,t_2) >= (16t_2/ρ)^{k_*/4π}( ½c_4 - o(1) )U_*`. Hence `(16t_2/ρ)^{k_*/4π} <= 5c_6/c_4 < e^{-1}`,

    16t_2/ρ <= e^{-4π/k_*} ,   t_2 <= L^{1/2}e^{-4π/k_*}s <= e^{-12/k_*}s ,   Lt_2 <= ρ/16 .

*We claim that `(x,t_2) ∈ 𝓑_j`.* The first two conditions in (4.1) and `t_2 <= τ_j/L` are clear. The third one, for `t_2 <= t <= τ_j`:
- For `t <= ρ/16` `K(x,t) <= k_* <= 1`. For `ρ/16 <= t <= Ls/4`, `D_t(x) ⊂ D_{t+ρ}(z)`, so `K(x,t) <= 2k_*U_*/(½c_4U_*) = 4k_*/c_4 <= 1`.
- For `Ls/4 <= t <= τ_j/2` we have `ρ/t <= 4L^{-1/2} <= ¼` and `t + ρ <= τ_j`. It is important here that all errors carry the factor `ρ/t`; an error `o(1)U` would not be good enough for `t` near `τ_j`. By Lemma 2(v) (with `t' = t + ρ`; `d = 2ρ`, and we take `L` so large that `2ρ <= t/4`), by `K(z,·) <= 2` on `[t+ρ,4t]` (by (4.1), and by (2.3) for radii `>= τ_j`), by `ε_jt <= CU(z,4t)` ((2.4), or (2.3) if `4t >= τ_j`) and Lemma 2(ii), `|U(x,t) - U(z,t+ρ)| <= C(ρ/t)U(z,t+ρ)`. So, by the third condition for `(z,s)`,

      K(x,t) <= Λ(z,t+ρ)/U(x,t) <= ( 1 + Cρ/t )( 2 - (s/(t+ρ))^{1/4} ) <= 2 + 2Cρ/t - 0.8(s/t)^{1/4} .

  Here `ρ/t = (s/t)^{1/4}·ρs^{-1/4}t^{-3/4} <= 3L^{-1/4}(s/t)^{1/4}`, and `(t_2/t)^{1/4} <= e^{-3/k_*}(s/t)^{1/4}`. So for small `k_*`, `K(x,t) <= 2 - 0.5(s/t)^{1/4} <= 2 - (t_2/t)^{1/4}`.
- For `τ_j/2 <= t <= τ_j` `K(x,t) -> 0` by (2.3).
So `(x,t_2) ∈ 𝓑_j`. By (4.4) and `2c_6 < ½` this contradicts (4.2). ∎

**4.2. Regularity around the core.**

**Lemma 7.** *For every `η ∈ (0,1/100]` there is `k_7(η) > 0` such that for `k_* <= k_7(η)` and large `j`: `ρ_η(x) >= c_7|x|` for all `x ∈ Σ` with `64s <= |x| <= ½L^{1/2}s`, where `c_7 = c_5/128`. Moreover for `2s <= t <= 2L^{1/2}s`*

(4.5) `∫_{D_t(z)}( |ω| + |∇_Σu| )dA <= Ck_*^{1/2}tU_*` .

*Proof.* (4.5): Lemma 4 with centre `z`, `T = τ_j`, `k = k_*`, `Y = ½L^{1/2}`. (a) holds by (4.1), and (b) for large `j`, because `∫_{D_{τ_j}}( |ω| + |∇_Σu| ) <= Cτ_jε_j` and `U(z,τ_j) >= θ_1`. `Y^{-1/2} <= k_*^{1/2}` for small `k_*`, and `U(z,t) <= 2U_*`.
Now let `64s <= |x| <= ½L^{1/2}s`, `r = |x|/128`, `y ∈ D_r(x)`, `0 < t <= r`, and `T = |y|/16`; then `t <= T/4`. By Lemma 6 `K(y,·) < k_*` on `(0,T]` and `U(y,T) >= ½c_4U_*`. By (4.5) `∫_{D_T(y)}( |ω| + |∇_Σu| ) <= Ck_*^{1/2}|y|U_* <= C'k_*^{1/2}T U(y,T)`, and `ε_jT <= o(1)U_* <= k_*U(y,T)` for large `j`. So Lemma 4 with centre `y`, `k = Ck_*`, `Y = ∞` gives (3.1) for `y`, `t` with the constant `Ck_*^{1/2}`. This is `<= k(η)` for small `k_*`, and Lemma 3 gives `ρ_η(x) >= c_5r`. ∎

So for these `x` `|x|( |S| + |∇log u| ) <= 2η/c_7` at `x`. We fix `η = c_7/40`, and `k_* <= k_7(c_7/40)` from now on. Then `|x||∇log u| <= η/c_7 = 1/40` at these `x` by (ii) in the definition of `ρ_η`, so `log u` varies by at most `1/10` on a circle `|x| = t` with `64s <= t <= ½L^{1/2}s`, so it differs by at most `1/10` from `log U(z,t)`, and by (4.3)

(4.6) `½U_* <= u <= 2U_*`   on `{x ∈ Σ : 64s <= |x| <= ½L^{1/2}s}` .

**4.3. The geometry around the core.** Let `R³_+ = R² × [0,∞)`, and for `λ > 1` let `𝒜(λ) = {q ∈ R³_+ : 1/λ <= |q| <= λ}`. Points of `R²` are also regarded as points of `Σ` by means of geodesic normal coordinates at `z`.

**Lemma 8.** *For all `λ > 1`, `δ > 0` there is `k_8(λ,δ) > 0` such that for `k_* <= k_8`, large `j` and every `ρ` with `L^{1/8}s <= ρ <= L^{3/8}s` there is a `C^{2}` embedding `Ψ = Ψ_ρ: 𝒜(λ) -> M_j` with `Ψ(𝒜(λ) ∩ R²) ⊂ Σ` and `Ψ(𝒜(λ) \ R²) ⊂ int M_j`, such that*
(i) *`ρ^{-2}Ψ^*g_j` is `δ`-close to the Euclidean metric in `C^1`, and `ρ|∇log u| <= δ` on the image;*
(ii) *`Ψ(x)` is `δ`-close in `C^1` to `ρx` for `x ∈ 𝒜(λ) ∩ R²` (lengths in `Σ` measured in the unit `ρ`), and `d_{M_j}(Ψ(x,t),c_{ρx}(ρt)) <= δρ` for `(x,t) ∈ 𝒜(λ)` with `|x| >= δ`.*

*Consequence.* Let `λ = 2^6`, `δ` small, and let `ρ, ρ' ∈ [L^{1/8}s,L^{3/8}s]` with `1/8 <= ρ'/ρ <= 8`. Then `Ψ_{ρ'}^{-1}∘Ψ_ρ` is defined on `𝒜(7)` and `Cδ`-close in `C^0` to `q -> (ρ/ρ')q`. Indeed, by (ii) `Ψ_ρ(q)` and `Ψ_{ρ'}((ρ/ρ')q)` have a distance `<= Cδρ` in `M_j` (every point with `|x| < 8δ` is at a distance `<= 16δ` from points with `|x| >= 8δ`), and a path of length `<= Cδρ` in `M_j` that starts in `Ψ_{ρ'}(𝒜(60))` can be lifted to `𝒜(64)`, because `Ψ_{ρ'}` is an almost isometric embedding that maps `𝒜(64)∩R²` to `Σ` and the rest to the interior.

*Proof.* Suppose that this is false for some `λ`, `δ`. Then there are `k_*^{(n)} -> 0`, and for each `n` arbitrarily large `j` and a radius `ρ` for which it is false; we choose `j = j_n` so large that `s/τ_j -> 0`, `Ls/τ_j -> 0` for `n -> ∞` and that Lemmas 6, 7 hold for `k_*^{(n)}`, `j_n`, with `η = η_n -> 0` in Lemma 7. Note that `L = L_n -> ∞`. Multiply lengths by `ρ^{-1}`. Then `s -> 0`, `ι_j -> ∞`, and by Lemma 7 for all `x ∈ Σ` in a region `{δ_n <= |x| <= 1/δ_n}`, `δ_n -> 0`, `1/δ_n < ι_j`,

(4.7) `ρ_{η_n}(x) >= c_7|x|` ,  so  `|x|²|Rm| + |x||∇log u| <= Cη_n` on `𝒞_{c_7|x|}(x)` ,  `|x||S| <= Cη_n` .

The discs `D_λ(z)` converge in `C^∞` (in normal coordinates) to flat discs, `A_F -> 0`. Let `p = p_n ∈ Σ`, `|p| = 1`, and for `δ' > 0` let `M^{δ'}` be the component of `{q ∈ M_j : d_M(q,z) > δ'}` that contains `p`. By (s1) `½|x| <= d_M(x,z) <= |x|` for the points `x ∈ Σ` with `|x| < ι_j`; so `M^{δ'}` contains `{x ∈ Σ : 2δ' < |x| < 1/δ_n}` for small `δ'`, and every point of `Σ∩M^{δ'}` at a bounded distance from `z` satisfies `|x| > δ'`.
*The curvature is bounded on `M^{δ'}`.* Let `q ∈ M^{δ'}`, `t = d(q,Σ)`. If `t >= c_7δ'/8`, then (K1)⁺ gives a bound for `|Rm|` and `|∇log u|` at `q`. If `t < c_7δ'/8`, then the nearest point `x ∈ Σ` has `|x| >= d(x,z) >= δ'/2`, `q = c_x(t)`, and (4.7) applies. By (4.7) the volumes of small balls with centres near the points `x ∈ Σ`, `|x| >= δ'`, are bounded below; by volume comparison along paths in `M^{δ'/2}` we get lower bounds for the volumes of balls of radius `cδ'`, and so for the injectivity radius in the interior, at all points which can be joined to `p` in `M^{δ'}` by a path of a bounded length. We apply (K2)⁺ in its local form to the balls `B_{δ'/4}(q)`, `q ∈ M^{δ'}`; they lie in `M^{δ'/2}`, because a path of length `< δ'/4` that starts at `q` stays in `{d_M(·,z) > ¾δ'}`. The points which can be joined to `p` in `M^{δ'}` by a path of length `<= λ'` are covered by a number of such balls that depends only on `δ'`, `λ'` (by the lower bounds for the volumes and volume comparison, following the paths). So for a subsequence the manifolds `M^{δ'}` with their inner metrics converge in `C^{1,α'}` near `p`, for all `δ' = 1/2,1/4,…` and all `λ'` simultaneously. The union of the limits is a connected manifold `M_∞`, with boundary `∂M_∞ = R² \ {0}` (by (s1) there are no other boundary points), and `d_M(·,z)` converges to a function `d_0 > 0` on `M_∞` which is Lipschitz with constant 1. For `δ' > 0` and `λ' < ∞` the set of the points of `M_∞` which can be joined to `p` by a path of length `<= λ'` in `{d_0 >= δ'}` has compact closure in `M_∞`.
*`M_∞` is flat.* `û = u/u(p)` is bounded, with its inverse, on compact subsets of `M_∞`. By (4.7), `S -> 0`, `ω/u -> 0`, `∇_Σlog u -> 0` uniformly on compact subsets of `R² \ {0}`. As in the proof of Lemma 3, `û -> 1` in `C²` and `Rm -> 0` uniformly on compact subsets of `M_∞`, and `∂M_∞` is totally geodesic. In particular `∇log u -> 0`.
*`M_∞` is isometric to `R³_+ \ {0}`.* By (s2), `d_M(c_x(t),Σ) = t` for `x ∈ Σ`, `t < ι_j`. So `d_M(c_x(t),z) >= max( t , ½|x| - t ) >= ¼|x|`, and `Φ(x,t) = c_x(t)` is in the limit a local isometry `Φ: (R² \ {0}) × [0,∞) -> M_∞` with

(4.8) `lim d_{M_j}(Φ(x,t),Σ) = t` ,  `d_0(Φ(x,t)) >= t` .

`Φ` is injective, by the same argument as in the proof of Lemma 3: if `Φ(x,t) = Φ(x',t')`, then `t = t'` by (4.8), and if `x ≠ x'`, then the path from `Φ(x,t+1)` to `Φ(x,t)` and then to `x'` can be shortened in `M_∞`, in contradiction to (4.8) for `t + 1`.
`Φ` extends over the axis: let `h > 0` and `q_ε = Φ((ε,0),h)`. The points `q_ε` can be joined to `p` by paths of bounded length in `{d_0 >= min(¼,h)}` (along `∂M_∞`, then along `t -> Φ((1,0),t)`, and then at the height `h`; `d_0(Φ(x,t)) >= ¼|x|`), and `d(q_ε,q_{ε'}) <= |ε - ε'|`. So `q_ε` converges for `ε -> 0` to a point `q_0 ∈ M_∞`, and by (4.8) `q_0` is an interior point. Let `B_r(q_0)`, `r < h/2`, be isometric to a Euclidean ball. For small `r' > 0` `Φ` maps the connected set `W = {(x,t) : 0 < |x| < r', |t - h| < r'}` into `B_r(q_0)`. A local isometry from a connected open subset of `R³` into `R³` is the restriction of a rigid motion. So `Φ|_W` extends to an isometric embedding of a neighbourhood of `(0,h)`. In this way `Φ` extends to a local isometry `Φ: R³_+ \ {0} -> M_∞`, which is injective because it is a local homeomorphism and injective on a dense open set whose complement is the axis.
`Φ` is surjective: let `β` be a path of finite length in `M_∞` which starts at a point of the image. `d_0 >= δ' > 0` on `β`. Consider a maximal lift of `β`. If it does not exist for the whole time, then it converges to a point of `R³_+`, and this can only be the point `0`. But for `q ∈ R³_+ \ {0}` with `|q|` small, `Φ(q)` has a distance `<= 2|q|` from a boundary point `x` with `|x| <= |q|`, so `d_0(Φ(q)) <= 3|q|`; a contradiction.
So for large `n` there are embeddings `Ψ: 𝒜(λ) -> M_j`, close to `Φ` (that is, `Ψ(x,t)` is close to `c_x(t)` if `|x|` is not small), with (i), (ii). This is a contradiction. (The surjectivity of `Φ` is not needed for this.) ∎

**4.4. A good radius.** From now on `λ = 2^6`. For given `k_*`, `j` and `ρ` we choose `Ψ_ρ` such that Lemma 8 holds with a number `δ = δ(k_*,j,ρ)` that is at most twice the infimum of the possible numbers plus `1/j`. By Lemma 8 `δ` is smaller than any given absolute constant if `k_*` is small and `j` large, and it tends to 0 (uniformly in `ρ`) if `k_* -> 0` and `j >= j(k_*)` is large enough. Let `𝒜_ρ = Ψ_ρ(𝒜(2)) ⊂ M_j`.

**Lemma 9.** *For every `c_0 ∈ (0,1)` there is `k_9(c_0) > 0` such that for `k_* <= k_9(c_0)` and large `j` there is a radius `ρ ∈ [L^{1/8}s,L^{3/8}s]` with*

(4.9) `∫_{{ρ/4 <= |x| <= 4ρ}}( |S|² + ω²/u² + |∇_Σlog u|² )dA <= k_*^{3/2}` ,   `ρ^{-1}∫_{𝒜_ρ}|∇log u|²dvol <= c_0k_*` .

*Proof.* *Step 1: the data on annuli.* Let `T = ½L^{1/2}s`, `ρ_i = 2^iL^{1/8}s` for `i ∈ Z`, `A_i = {x ∈ Σ : ρ_i/8 <= |x| <= 8ρ_i}`, `A_i' = {ρ_i/4 <= |x| <= 4ρ_i}`, `I_0 = {i : 0 <= i <= log_2L^{1/4}}`, and

    e_i = U_*^{-1}∫_{A_i}u|S|²dA ,   q_i = Σ_{i' : s <= ρ_{i'} <= T}2^{-|i-i'|/4}e_{i'} .

By (4.3) `Σ_{i'}e_{i'} <= 7U_*^{-1}Λ(z,Ls) <= Ck_*`, so `Σ_iq_i <= Ck_*`. We claim that for `i ∈ I_0`

(4.10) `∫_{A_i'}( |S|² + ω²/u² + |∇_Σlog u|² )dA <= C( q_i + k_*² + L^{-1/4} ) + o(1)` .

The term with `S` is clear by (4.6).
*`ω`.* Let `ω̄_i` be the mean value of `ω` on `A_i`. As in (3.2), by N.(1.1) and (4.6) `‖ω - ω̄_i‖_{L²(A_i)} <= C( U_*e_i^{1/2} + ρ_iε_j )` if `A_i ⊂ {64s <= |x| <= T}`. So `|ω̄_i - ω̄_{i+1}| <= Cρ_i^{-1}( U_*(e_i + e_{i+1})^{1/2} + ρ_iε_j )`. Let `i_1` be the largest index with `8ρ_{i_1} <= T`. By (4.5) `|ω̄_{i_1}| <= Cρ_{i_1}^{-1}k_*^{1/2}U_*`. Since `ρ_i/ρ_{i_1} <= CL^{-1/8}` for `i ∈ I_0`,

    ρ_i|ω̄_i| <= C U_*Σ_{i'>=i}2^{i-i'}e_{i'}^{1/2} + CL^{-1/8}U_* + o(1)U_* ,

and by the Cauchy-Schwarz inequality `∫_{A_i}ω² <= CU_*²( q_i + L^{-1/4} + o(1) )`.
*`∇_Σu`.* We use (2.2) on `D = D_T(z)`. On `D_{T/2}(z)` `|∇h| <= CT^{-1}U_*`. `‖∇N_2‖_{L²(D)} <= CT‖𝔮‖_{L²} <= CTε_j <= o(1)U_*`. For `x ∈ A_i'` the part of `|∇N_1(x)| <= C∫_Du|S|²(y)d_Σ(x,y)^{-1}dA(y)` that comes from `{|y| <= ρ_i/8}` is `<= Cρ_i^{-1}k_*U_*`, and the part from `{|y| >= 8ρ_i}` is `<= CΣ_{i'>=i}ρ_{i'}^{-1}U_*e_{i'}`. For the part from `A_i` we have `u|S|² <= CU_*ρ_i^{-2}` by Lemma 7, so its norm in `L²(A_i)` is at most `Cρ_i‖u|S|²‖_{L²(A_i)} <= CU_*e_i^{1/2}`. Together (`e_{i'} <= C`) `∫_{A_i'}|∇_Σu|² <= CU_*²( k_*² + q_i + L^{-1/4} + o(1) )`. This proves (4.10).

*Step 2: many good annuli.* The number of the indices `i ∈ I_0` with `q_i > k_*^{7/4}` is at most `Ck_*^{-3/4}`, and `I_0` has at least `ck_*^{-1}` elements. So there is an interval `I ⊂ I_0` with at least `ck_*^{-1/4}` elements and `q_i <= k_*^{7/4}` for `i ∈ I`. For small `k_*` and large `j` the first inequality in (4.9) holds for `ρ = ρ_i`, `i ∈ I`, by (4.10), because `L^{-1/4} = e^{-c_6/4k_*}`.

*Step 3: the energy in `M_j`.* Let `D_i = ρ_i^{-1}∫_{𝒜_{ρ_i}}|∇log u|²dvol`; `D_i <= C` by Lemma 8(i). Suppose that the lemma is false for some `c_0`. Then there are `k_* -> 0` and arbitrarily large `j` with `D_i > c_0k_*` for all `i ∈ I`. There is `i ∈ I` with `i ± 3 ∈ I` such that `D_{i'} <= 2D_i` for `|i' - i| <= 3`: otherwise we start in the middle of `I` and go from `i` to an index `i'`, `|i' - i| <= 3`, with `D_{i'} > 2D_i`, and so on; this is possible `n >= |I|/10` times, and gives `2^nc_0k_* <= C`, which is false for small `k_*`, since `n >= ck_*^{-1/4}`. Fix this `i`, let `ρ = ρ_i` and consider on `𝒜(7)` (lengths multiplied by `ρ^{-1}`)

    V = D_i^{-1/2}( log u∘Ψ_ρ - const ) ,   ∫_{𝒜(2)}|∇V|² = 1 ,   ∫_{𝒜(7)}|∇V|² <= C .

For the last inequality we use that by the consequence of Lemma 8(ii) `Ψ_ρ(𝒜(7))` is covered by the sets `𝒜_{ρ_{i'}}`, `|i' - i| <= 3`, if `δ` is small (`i ± 3 ∈ I_0`, so Lemma 8 holds for these seven radii); this gives the bound `Σ_{|i'-i|<=3}2^{i'-i}D_{i'}/D_i <= 32`. `V` satisfies `ΔV = -<∇log u,∇V>`. We let `k_* -> 0`, `j -> ∞`. By Lemma 8 (with `δ -> 0`) the metrics converge to the Euclidean metric in `C^1` and `∇log u -> 0` uniformly; for a subsequence and a suitable choice of the constants `V -> V_∞` weakly in `H^1(𝒜(7))` and strongly in `L²(𝒜(7))`, and the traces converge strongly in `L²`. By the first inequality in (4.9), which holds for `ρ = ρ_i` by Step 2, the traces on `{¼ < |x| < 4} ⊂ R²` satisfy `∫( |∇_ΣV|² + |∂_νV|² ) <= k_*^{3/2}/(c_0k_*) -> 0`. So `V_∞` is harmonic in the interior of `𝒜(4)`, constant on `{¼ < |x| < 4}`, with vanishing normal derivative there. Hence `V_∞` is constant, and we can choose the constants such that `V_∞ = 0`. With a cut-off function `χ`, `χ = 1` on `𝒜(2)`, `χ = 0` outside `𝒜(3)`,

    ∫χ²|∇V|² = ∫χ²V<∇log u,∇V> - 2∫χV<∇χ,∇V> - ∫_{R²}χ²V∂_νV dA -> 0 ,

a contradiction to `∫_{𝒜(2)}|∇V|² = 1`. ∎

**4.5. The Gauss image of a curve around the core.**

**Lemma 10.** *There is an absolute constant `C_9` with the following property. Let `c ⊂ Σ` be a closed curve of class `C²` that bounds a disc `D ⊂ Σ`, with outer normal `n` in `Σ`, and let `𝖲 ⊂ M` be an embedded closed disc of class `C²` with `∂𝖲 = c`. Let `ℓ = log u` and*

    𝔞 = C_9∫_𝖲|∇ℓ|²dA ,   𝔩 = ∮_c( |A_F| + |S| + 2|ω/u| )dl + 𝔞 .

*If `𝔩 <= 1`, then the distance of the number `∮_c∂_nℓ dl - ∫_DK_γdA` from the set `2πZ` is at most `𝔩² + 𝔞`.*

*Proof.* Let `ĝ = u²g`. By the formula for conformal changes in dimension 3 and `∇²u = uRic`, `Δu = 0`,

(4.11) `Ric_ĝ = Ric - ( ∇²ℓ - dℓ⊗dℓ ) - ( Δℓ + |∇ℓ|² )g = 2dℓ⊗dℓ` ,

because `∇²ℓ = Ric - dℓ⊗dℓ` and `Δℓ = -|∇ℓ|²`. So in dimension 3 `|Rm_ĝ|_ĝ <= C|dℓ|²_ĝ`, and for the area form of `𝖲`, `|Rm_ĝ|_ĝ dÂ <= C|∇ℓ|²dA`: the integral of the curvature of `ĝ` over `𝖲` is `<= C∫_𝖲|∇ℓ|²dA`.
*A frame.* Let `∇̂` be the connection of `ĝ` on the bundle `TM|_𝖲`. We identify `𝖲` with the closed unit disc, and take an orthonormal frame `E_1,E_2,E_3` of `(TM|_𝖲,ĝ)` which is parallel along the radii. The connection form `𝐚` of this frame has no radial component, and `∂_r𝐚_φ` is the component `(r,φ)` of the curvature. So `∮_c|𝐚| <= ∫_𝖲|Rm_ĝ|_ĝdÂ <= 𝔞`, if `C_9` is large.
*The Gauss image.* The unit normal `ν̂ = u^{-1}ν` of `Σ` along `c`, written in this frame, is a closed curve `N: c -> S²`. Its second fundamental form with respect to `ĝ` is `Â = u( A_M + (ω/u)γ )`. So the length of `N` is at most `∮_c|Â(t̂,·)|_ĝdl̂ + ∮_c|𝐚| <= ∮_c( |A_F| + |S| + 2|ω/u| )dl + 𝔞 = 𝔩`.
*The holonomy.* The plane bundle `TΣ|_c = N^*TS²` has two connections: the one of `(Σ,u²γ)`, which is the projection of `∇̂ = d + 𝐚`, and the one of the round sphere, which is the projection of `d`. Their difference is a 1-form with values in `so(2)` of norm `<= |𝐚|`. So their holonomy angles along `c` differ (modulo `2π`) by at most `𝔞`. The holonomy angle of the sphere along the closed curve `N` of length `<= 𝔩 <= 1` is at most `𝔩²` in absolute value: in geodesic polar coordinates `(r,φ)` at a point of `N` the connection form is `(1 - cos r)dφ`, its norm is `<= r`, and `r <= 𝔩/2` on `N`. On the other hand the holonomy angle of `(Σ,u²γ)` along `c` is, modulo `2π` and up to the sign, the total geodesic curvature of `c` for `u²γ`, which is `∮_c( k_γ + ∂_nℓ )dl = 2π - ∫_DK_γdA + ∮_c∂_nℓ dl` by the Gauss-Bonnet theorem for `(D,γ)`. ∎

*Remark.* The point is that `Ric_ĝ` is quadratic in `∇ℓ`. In the flat half space the function `ℓ = κlog|x|` on the boundary plane would require a cone with the total curvature `-2πκ` around the core, but the Gauss image of a curve along which the second fundamental form is small encloses only a quadratically small area.

**4.6. End of the proof of Proposition 5.** Fix `c_0 = c_0(F_0,c_*,θ)` below, let `k_* <= k_9(c_0)`, and take `ρ` as in Lemma 9, `Ψ = Ψ_ρ`. For `r ∈ [¾,5/4]` let `𝖲_r = Ψ({q ∈ R³_+ : |q| = r})`, `c_r = ∂𝖲_r ⊂ Σ`. By Lemma 8(ii) `c_r` bounds a disc `D ⊂ Σ` with `D_s(z) ⊂ D ⊂ D_{2ρ}(z)`. By Fubini's theorem and (4.9) we can choose `r` such that

(4.12) `ρ∮_{c_r}( |S|² + ω²/u² + |∇_Σℓ|² )dl <= Ck_*^{3/2}` ,   `∫_{𝖲_r}|∇ℓ|²dA <= Cc_0k_*` .

*The flux.* By (2.1), (4.1), (4.3)

    ∮_{c_r}∂_nu dl = ∫_DΔ_Σu dA = ½∫_Du|S|²dA + ∫_D𝔮 ,   ½k_*U_* - o(1)U_* <= ∮_{c_r}∂_nu dl <= 2k_*U_* .

Let `ū` be the value of `u` at a point of `c_r`; by (4.3) and the choice of `η` after Lemma 7 `½U_* <= ū <= e^{1/10}(1 - c_6)^{-1}U_* <= (5/4)U_*`. By (4.12) `|log u - log ū| <= ∮_{c_r}|∇_Σℓ| <= Ck_*^{3/4}` on `c_r`, and so `|∮_{c_r}∂_nℓ dl - ū^{-1}∮_{c_r}∂_nu dl| <= Ck_*^{3/4}∮_{c_r}|∇_Σℓ|dl <= Ck_*^{3/2}`. Hence

(4.13) `(2/5)k_* - Ck_*^{3/2} - o(1) <= ∮_{c_r}∂_nℓ dl <= 4k_* + Ck_*^{3/2}` .

*The contradiction.* In Lemma 10 `𝔞 <= CC_9c_0k_*`, and by (4.12) and `ρ -> 0` `𝔩 <= Cρ + Ck_*^{3/4} + 𝔞 <= C( k_*^{3/4} + c_0k_* ) + o(1)`, `∫_D|K_γ| <= Cρ² = o(1)`. For small `k_*` the number `∮∂_nℓ - ∫_DK_γ` lies in `[-1,1]`, so its distance from `2πZ` is its absolute value, and Lemma 10 gives

    (2/5)k_* - Ck_*^{3/2} - o(1) <= 𝔩² + 𝔞 <= C( k_*^{3/2} + c_0²k_*² ) + C_{10}c_0k_* + o(1) ,

where `C_{10}` and the other constants `C` depend only on `F_0`, `c_*`, `θ`. We choose `c_0 = 1/(10C_{10})`, and then `k_{**}` so small that for `k_* <= k_{**}` all smallness assumptions above are satisfied and the terms with `k_*^{3/2}`, `k_*²` are together less than `k_*/10`. For `j -> ∞` we get `(2/5)k_* <= (1/10 + 1/10)k_*`, a contradiction. ∎

## F.5 Proof of Theorem L

By Proposition 5, `sup{ K(z,t) : z ∈ Σ, 0 < t <= τ_j } =: k_j -> 0`. Let `y ∈ Σ`, `0 < t <= τ_j/4`. Lemma 4 with `T = τ_j`, `Y = ∞` and `k = max( k_j , ε_j/θ_1² )^{1/2}`, which tends to 0, can be applied for large `j`: then `k <= k_0`, and (b) holds because `∫_{D_{τ_j}(y)}( |ω| + |∇_Σu| ) <= Cτ_jε_j`, `U(y,τ_j) >= θ_1` by (2.3), and `Cε_j <= (ε_j/θ_1²)^{1/4}θ_1 <= k^{1/2}θ_1`, `ε_jτ_j <= ε_j^{1/2} <= kθ_1`. So (3.1) holds for all `y ∈ Σ`, `0 < t <= r := τ_j/4` with constants that tend to 0. Lemma 3 gives for every `η ∈ (0,1/100]` and large `j`: `ρ_η >= c_5τ_j/4` on `Σ`. So `|∇log u| <= 4η/(c_5τ_j)` on `Σ`, and with `t = c_5τ_j/8 = (c_5c_3/8)ι_j`, by (2.3) for `c_2 = c_5c_3/8`,

    u(x) >= e^{-η}U(x,t) >= e^{-η}( 2θ_1 - o(1) ) = e^{-η}( 1 - c_*/4π - o(1) )   for all x ∈ Σ .

For small `η` and large `j` the right side is larger than `θ`, in contradiction to `min_Σu_j < θ`. This proves Theorem L. ∎

## F.6 `Λ_1 <= C√m`; proof of Theorem N⁺⁺ (c)

**Proposition 11.** *Let `F_0` satisfy (H1), (H2). There are `C`, `m_0 > 0` and a neighbourhood `𝒱` of `F_0` such that `Λ_1(M,g,u) <= C m_ADM(g)^{1/2}` for every static vacuum exterior `(M,g,u)` of some `F ∈ 𝒱` with (S) and `m_ADM(g) <= m_0`.*

(No lower bound for `u` and no separation is assumed. Heuristically the two sheets at a contact point press on each other with a force of the order `Λ_1`, and by N.4.1 the mass is of the order `dΛ_1` for an overlap of depth `d`. With `m ~ d²` this gives `Λ_1 ~ √m`. So we expect that the exponent is the right one.)

If `m_ADM(g) = 0`, then `Λ_1 = 0`. If the proposition is false, there is a sequence (0.2) with `Λ_{1,j} >= j m_j^{1/2}`. So it is enough to show that `Λ_{1,j} <= Cm_j^{1/2}` for every sequence (0.2), with a constant `C` that does not depend on `j`. We may pass to subsequences. We write `m = m_j`.

**6.1. An identity on `Σ`.** Let `V: Σ -> R³` be smooth, `F = F_j`, `φ = <V,n>`, where `n = dF(ν)` is the unit normal of `F`, and for tangent vectors `X, Y` of `Σ`

    V_*(X,Y) = <D_XV,dF(Y)> ,   𝔑(X) = <D_XV,n> .

*Then*

(6.1) `½∫_Σφu|S|²dA = ∫_Σ( ω tr V_* - u<S,V_*> - 𝔑(∇u) )dA` .

*Proof.* Let `V = dF(Z) + φn` with a tangent field `Z`. Then `<∇_XZ,Y> = V_*(X,Y) - φA_F(X,Y)` and `dφ = 𝔑 + A_F(Z,·)`. With N.(1.1) and N.(1.2)

    div( uS(Z,·) - ωZ + φ∇u )
      = { dω(Z) - A_F(∇u,Z) + u<S,V_*> - φu<S,A_F> } - { dω(Z) + ω( tr V_* - φH ) } + { 𝔑(∇u) + A_F(Z,∇u) + φ( u𝒦 - Hω ) }
      = u<S,V_*> - ω tr V_* + 𝔑(∇u) + ½φu|S|² .

We integrate over `Σ`. ∎ (For `V = F` this is the proof of N.4.1.)

*The choice of `V`.* The contact pairs of `F_0` are isolated by (H2), so there are finitely many; let `P_0 ⊂ Σ` be the finite set of all points that belong to a contact pair, and `n_0` the normal of `F_0`. Let `ϱ_0 > 0` be so small that the discs `D_{2ϱ_0}(p)`, `p ∈ P_0`, in `(Σ,γ_0)` are disjoint and `<n_0(x),n_0(p)> >= ¾` for `x ∈ D_{2ϱ_0}(p)`. Let `η ∈ C^∞(Σ)`, `0 <= η <= 1`, `η = 1` on the discs `D_{ϱ_0}(p)`, `η = 0` outside the discs `D_{2ϱ_0}(p)`, and

    V = η n_0(p) + (1 - η)n_0   on D_{2ϱ_0}(p), p ∈ P_0 ;   V = n_0   on the rest of Σ .

`V` does not depend on `j`. It is constant on each disc `D_{ϱ_0}(p)`, and `<V,n_0> >= ¾`. So `φ_j = <V,n_j> >= ½` for large `j`, and (6.1) gives after an integration by parts in the last term

(6.2) `Λ_{1,j} <= 4∫_Σ( ωα_j + wβ_j - u<S,τ_j> )dA` ,  `α_j = tr V_*` , `β_j = div_{γ_j}𝔑` , `τ_j` *the symmetric part of* `V_*` (for `F_j`).

`α_j`, `β_j`, `τ_j` are bounded in `C^k(Σ)` for every `k`, and they vanish outside the compact set `Σ' = Σ \ ∪_{p∈P_0}D_{ϱ_0}(p)` (`D_{ϱ_0}(p)` open), *which contains no contact point*. So Proposition 11 follows from

**Lemma 11a.** *There are a subsequence of the given sequence (0.2), a number `j_0` and a constant `C` such that for all `j >= j_0` of this subsequence, all `α, β ∈ C^∞(Σ)` and all smooth symmetric 2-tensors `τ` on `Σ`, with support in `Σ'` and with norms `<= 1` in `C^6`, `|∫_Σ( ωα + wβ + u<S,τ> )dA| <= Cm^{1/2}`. (So `α, β, τ` may depend on `j`, as in (6.2). The subsequence, `j_0` and `C` may depend on the given sequence; this is enough for the proof by contradiction.)*

6.2-6.5 are the proof of this lemma.

**6.2. The almost parallel fields.** We use Section 2 of Part D: `N_j = B̄ ∪ M_j`, the map `ℓ`, the functions `P_{ac}`, `f = |P|`, `χ = ζ(f)`, the set `G_{0.2}`, the fields `X_a = χ∇ℓ_a`, and the affine maps `𝖤 = 𝖤_j`, `𝖤(y)^a = Σ_co_{ac}y^c + const`, of Lemma N.3(iii). (Lemma N.3 holds for a subsequence, and after `ℓ` has been composed with an isometry of `R³`.) `𝖤_j -> id`. Let `Y_j = 𝖤F_j(B̄)`, and `c_a = Σ_co_{ac}(dF_j)^{-1}(∂_c)` on `B̄`. Known facts:

(6.3) `|X_a| <= 1.2` ,  `∫_{N_j}( |∇X_a|² + |∇χ|² ) <= Cm` ,  `‖χ - 1‖_{L^4(Σ)} + ‖χ - 1‖_{L²(B)} + ‖X_a - c_a‖_{L^4(Σ)} + ‖X_a - c_a‖_{L²(B)} <= Cm^{1/2}` ,

(6.4) `‖χmin(1,|ℓ - 𝖤F_j|)‖_{L^4(Σ)} + ‖χmin(1,|ℓ - 𝖤F_j|)‖_{L²(B)} <= Cm^{1/2}` ,  `vol( G_{0.2}∩{ℓ ∈ K} ) <= C( |K| + m³ )`  for measurable `K ⊂ R³` ,

(6.5) `‖χf‖_{L^6(N_j)} <= Cm^{1/2}` ,  so  `|(o_{ac})(o_{ac})^T - 1| <= Cm^{1/2}` ,

(6.6) `|w| <= C` ,  `‖∇w‖_{L²(M_j)} + ‖ω‖_{L²(Σ)} + ‖uS‖_{L²(Σ)} + ‖∇_Σw‖_{L²(Σ)} <= C` ,  `‖χw‖_{L^6(M_j)} <= C` .

*On (6.3).* In Lemma N.3(i) the integral of `|∇X_a|²` for the connection of `ḡ_j` is bounded by `Cm(1 + vol A)` on sets `A`. The factor comes from Section D.2, 2.1(b), and it is not necessary: by the construction in the proof of Lemma 1 of Theorem P, `ĝ_δ = φ_δ^4g` with `|∇φ_δ| <= C_0δ(1 + |x|)^{-2}` in `M_j` outside a layer of thickness `C_0δ`; so `∫_{N_j}|Γ(ĝ_δ) - Γ(ḡ_j)|² -> 0` for `δ -> 0` (`j` fixed), and we can choose `δ_j` such that this integral is `<= m²`.
The second part of (6.4) follows from N.(2.3), because `|det dℓ|` is bounded from below on `G_{0.2}`. (6.5) is N.(2.4) with N.(2.2), applied to `q = max(χf - ε,0)`, which has compact support because `f -> 0` at infinity; then `ε -> 0`. Its second part follows from `<X_a,X_c> = χ²(δ_{ac} + P_{ac})` on `B` and (6.3). In (6.6) `∫_{M_j}|∇w|² = -∫_Σwω`; the last estimate is in the proof of Lemma N.4, and the others are Lemma 1.

For `ζ ∈ C_c(R³)` let

    𝖶(ζ) = ∫_{M_j}χ²wζ(ℓ)dvol   (the integrand is 0 where χ = 0) .

*Points of `M_j` that `ℓ` maps into the body.* Let `q: R³ -> [0,1]` be a Lipschitz function with support in a fixed ball. Then

(6.7) `∫_{M_j}χq(ℓ)dvol <= ∫_{R³}q dy - ∫_Bq(𝖤F_j)dvol_{b_j} + Cm^{1/2}(1 + Lip q)` .

Indeed, if `h(y)` is the number of points of `G_{0.2}∩ℓ^{-1}(y)`, then `∫_{N_j}χq(ℓ)|det dℓ| <= ∫hq <= ∫q + Cm³` by N.(2.3); `|det dℓ| >= 1 - Cf` and (6.5) give `∫_{N_j}χq(ℓ)dvol <= ∫q + Cm^{1/2}`; and `∫_Bχq(ℓ)dvol >= ∫_Bq(𝖤F_j)dvol_{b_j} - Cm^{1/2}(1 + Lip q)` by (6.3), (6.4). If `q` has support in `𝖤F_j(B)`, then `∫_Bq(𝖤F_j)dvol_{b_j} >= ∫q(𝖤y)dy >= (1 - Cm^{1/2})∫q`, because `F_j` takes every value in `F_j(B)` at least once; so then

(6.8) `∫_{M_j}χq(ℓ)dvol <= Cm^{1/2}(1 + Lip q)` .

**6.3. The static equation in a weak form.** Let `φ = (φ^{ab})` be a symmetric matrix of functions in `C_c²(R³)`. We write `∂φ` for the vector field `(∂_aφ^{ab})_b` and `∂∂φ = ∂_a∂_bφ^{ab}`. By the divergence theorem (the outer normal of `M_j` is `-ν`), used twice,

(6.9) `𝖶(∂∂φ) = ∫_{M_j}φ^{ab}(ℓ)∇²w(X_a,X_b) + ∫_Σ( φ^{ab}(ℓ)<X_a,ν><∇w,X_b> - wχ(∂φ)^b(ℓ)<X_b,ν> ) + 𝔢` ,

    𝔢 = ∫_{M_j}{ χP_{ac}∂_cφ^{ab}(ℓ)<∇w,X_b> + φ^{ab}(ℓ)( <∇w,X_b>div X_a + <∇w,∇_{X_a}X_b> ) } - ∫_{M_j}w{ (∂φ)^b(ℓ)( <∇χ,X_b> + χdiv X_b ) + χ²P_{bc}∂_c(∂φ)^b(ℓ) } ,

because `dℓ_c(X_a) = χ(δ_{ac} + P_{ac})`. (`ℓ`, `∇ℓ_a`, `P_{ac}` belong to the smoothed metric `ĝ_j` of N.2.1, and `div`, `∇²`, `ν`, `Ric`, `dvol` to `g_j`; (6.9) is exact in this sense. The matrices `<X_a,X_c>` for `ĝ_j` and for `ḡ_j` differ by `O(μ_j) = O(m²)`.) Since `∇²w = uRic`, the first integral in (6.9) can be expressed with the weak form N.(4.1) of the Ricci tensor. Let `û = u` on `M_j`, and on `B` let `û` be the `b_j`-harmonic function with the boundary values `u`; so `|û| <= C`, `‖∇û‖_{L²(N_j)} <= C`. N.(4.1) for `X = X_a`, `Y = Y_a = φ^{ab}(ℓ)ûX_b` (sum over `b`; `Y_a` has compact support) gives

(6.10) `|∫_{M_j}φ^{ab}(ℓ)uRic(X_a,X_b) - ∫_Σφ^{ab}(ℓ)uS(X_a^T,X_b^T)| <= CΣ_a‖∇X_a‖_{L²}‖∇Y_a‖_{L²} <= Cm^{1/2}‖∇Y‖_{L²}` .

*(A) Test functions near `Σ`.* Let `φ` have support in a fixed ball, and `‖φ‖_{C²} <= 1`. Then `|𝔢| <= Cm^{1/2}` by (6.3)-(6.6) and Hölder's inequality, and `‖∇Y‖_{L²} <= C`. On `Σ` we replace `X_a` by `c_a` and `φ(ℓ)` by `φ(𝖤F_j)`; by (6.3), (6.4), (6.6) the error is `<= Cm^{1/2}`. We use this for `φ^{ab}(𝖤y) = Σ_{c,d}(o^{-1})_{ca}(o^{-1})_{db}ψ^{cd}(y)` with a given symmetric matrix `ψ`. Then `φ^{ab}(𝖤F_j)c_a⊗c_b = ψ^{cd}(F_j)(dF_j)^{-1}(∂_c)⊗(dF_j)^{-1}(∂_d)`, and by (6.5) the derivatives `∂φ`, `∂∂φ` at `𝖤y` are, up to errors `O(m^{1/2})`, `o^{-T}`-images of `∂ψ`, respectively equal to `∂∂ψ`, at `y`. The result is: *for every symmetric matrix `ψ` of functions in `C_c²(R³)` with support in a fixed ball*

(6.11) `𝖶( (∂∂ψ)∘𝖤^{-1} ) = ∫_Σ{ u S_{ab}ψ^{ab} + ψ^{ab}n_a(∇w)_b - w(∂ψ)^bn_b }dA + O( m^{1/2}‖ψ‖_{C²} )` ,

*where `ψ` and its derivatives are taken at `F_j(x)`, `n = n_j`, and `S`, `∇w = ∇_Σw + ων` are regarded as tensors in `R³` by means of `dF_j` (`S(n,·) = 0`).*

*(B) Test functions away from the body, at all scales.* *Let `c_0 > 0` be fixed. There is `C = C(c_0)` such that for large `j`: if `κ >= c_0`, `φ` has support in a ball of radius `κ`, `dist(supp φ,Y_j) >= c_0`, and `|∇^kφ| <= κ^{-k}` for `k <= 2`, then*

(6.12) `|𝖶(∂∂φ)| <= Cκ^{1/2}m^{1/2}` .

Let `A = {χ > 0, ℓ ∈ supp φ}`; `vol(A) <= Cκ³` by (6.4). On `Σ∩A` we have `|ℓ - 𝖤F_j| >= c_0`. By (6.3), (6.4) the area of `Σ∩A` is at most `Cm²`. So by (6.6) the integrals over `Σ` in (6.9), (6.10) are at most `Cm`. By Hölder's inequality with (6.3), (6.5), (6.6) the terms in `𝔢` are, in the order in which they stand, at most

    Cκ^{-1}‖χP‖_{L^6}‖∇w‖_{L²}vol(A)^{1/3} ,   C‖∇w‖_{L²}‖∇X‖_{L²} ,   Cκ^{-1}‖∇χ‖_{L²}vol(G_{0.2}\G_{0.1})^{1/2} + Cκ^{-1}‖χw‖_{L^6}‖∇X‖_{L²}vol(A)^{1/3} ,   Cκ^{-2}‖χw‖_{L^6}‖χP‖_{L^6}vol(A)^{2/3} ,

which is `<= Cm^{1/2}`. Finally `‖∇Y‖_{L²} <= C( κ^{-1}vol(A)^{1/2} + 1 ) <= Cκ^{1/2}`. This proves (6.12).

**6.4. `w` is small away from the body.** *Let `K ⊂ R³ \ F_0(B̄)` be compact. There is `C = C(K)` such that for large `j`*

(6.13) `|𝖶(ζ∘𝖤^{-1})| <= Cm^{1/2}‖ζ‖_{C²}`   for all `ζ ∈ C_c²(R³)` with support in `K` .

*Proof.* Let `R_0 >= 4` with `F_0(B̄) ⊂ B_{R_0/16}(0)`, and let `y_1 ∈ R³`, `|y_1| = R_0`, `e = y_1/R_0`. `F_0(B̄)` is homeomorphic to a closed ball in which finitely many pairs of boundary points are identified; so its complement is connected (Alexander duality), and by compactness there are `c_0 ∈ (0,¼)` and `L_0` such that every point of a neighbourhood of `K` can be joined to `y_1` by a path of length `<= L_0` on which the distance to `F_0(B̄)` is at least `4c_0`. For large `j` its distance to `Y_j` is at least `3c_0`, and `Y_j ⊂ B_{R_0/8}(0)`.
Let `φ_* >= 0` be a smooth radial function with support in `B_{c_0}(0)` and integral 1, and `w̄(y) = 𝖶( φ_*(· - y) )`. By (6.12) with `κ = c_0`

(6.14) `|∇²w̄(y)| <= Cm^{1/2}`   if `dist(y,Y_j) >= 2c_0` .

*The point `y_1`.* We show that `|w̄(y_1)| + |∇w̄(y_1)| <= Cm^{1/2}`. Let `χ_1 >= 0` be a smooth function on `S²` with support in `{<θ,e> > ½}` and integral 1, and

    k^{ab}(v) = χ_1(v/|v|)v^av^b|v|^{-3} .

*`∂_a∂_bk^{ab} = δ_0` in the sense of distributions:* for `g ∈ C_c^∞(R³)`, in polar coordinates `v = rθ`,

    ∫k^{ab}∂_a∂_bg dv = ∫_{S²}χ_1(θ)∫_0^∞r ∂_r²( g(rθ) )dr dθ = ∫_{S²}χ_1(θ)g(0)dθ = g(0) .

Let `ζ_1` be `φ_*(· - y_1)` or one of its first derivatives, and `φ^{ab} = k^{ab}*ζ_1`. Then `∂∂φ = ζ_1`, `|∇^kφ(y)| <= C(1 + |y - y_1|)^{-1-k}` for `k <= 2`, and `<y,e> >= R_0 - c_0` on the support of `φ`, so its distance to `Y_j` is at least `R_0/4 >= c_0`. Let `1 = Σ_{i>=0}ϑ_i` be a partition of unity, `supp ϑ_0 ⊂ B_2(y_1)`, `supp ϑ_i ⊂ {2^{i-1} <= |y - y_1| <= 2^{i+1}}`, `|∇^kϑ_i| <= C2^{-ik}`. By (6.12), applied to `c2^iϑ_iφ` with `κ = 2^{i+1}`, `|𝖶(∂∂(ϑ_iφ))| <= C2^{-i}2^{i/2}m^{1/2}`. For `I >= 1` the function `ζ_I = Σ_{i<=I}∂∂(ϑ_iφ) - ζ_1` has support in `{2^{I-1} <= |y - y_1| <= 2^{I+1}}`, and `|ζ_I| <= C2^{-3I}`. So by (6.4) `|𝖶(ζ_I)|` is at most `C` times the supremum of `|w|` on `{χ > 0, |ℓ - y_1| >= 2^{I-1}}`, and this tends to 0 for `I -> ∞` and fixed `j`, because `ℓ` is bounded on bounded sets and `w -> 0` at infinity. Hence `|𝖶(ζ_1)| <= CΣ_i2^{-i/2}m^{1/2} <= Cm^{1/2}`.
*The other points.* We integrate (6.14) along the paths and get `|w̄| <= Cm^{1/2}` on a neighbourhood of `K`, for large `j`.
*Conclusion.* Let `𝒩(y) = -1/(4π|y|)`. The function `η_* = 𝒩 - 𝒩*φ_*` is integrable and vanishes outside `B_{c_0}(0)`, because `φ_*` is radial, and `Δη_* = δ_0 - φ_*`. For `ζ' = ζ∘𝖤^{-1}` we have `ζ' = φ_**ζ' + Δ(η_**ζ')`, `𝖶(φ_**ζ') = ∫w̄ζ'dy`, and (6.12) for `φ^{ab} = δ^{ab}η_**ζ'` (`κ` a fixed number, the distance of the support to `Y_j` is at least `2c_0`) gives `|𝖶(Δ(η_**ζ'))| <= Cm^{1/2}‖ζ‖_{C²}`. ∎

**6.5. Proof of Lemma 11a.** For `x ∈ Σ`, `s ∈ R` let `𝖢_j(x,s) = F_j(x) + sn_j(x)`, and `𝖢_0(x,s) = F_0(x) + sn_0(x)`. `F_0` is injective on `B`, and no point of `F_0(B)` belongs to `F_0(∂B)` (otherwise `F_0` would not be injective on `B`, because it is an open map there). A point `F_0(x)`, `x ∈ Σ'`, is not a contact point, so it has no other preimage. So by compactness there is `s_0 > 0` such that `𝖢_0` is a diffeomorphism from a neighbourhood of `Σ'×[-s_0,s_0]` onto an open subset of `R³`, and

    𝖢_0( Σ'×[-s_0,0) ) ⊂ F_0(B) ,   𝖢_0( Σ'×(0,s_0] )∩F_0(B̄) = ∅ ,   F_0(x) ∉ 𝖢_0( Σ'×[-s_0,s_0] ) for x ∈ Σ \ Σ' .

(The last statement follows from the first two, from `F_0(∂B) ∩ F_0(B) = ∅`, and for `s = 0` from the fact that the points of `Σ'` are not contact points.)

For large `j`, `𝖢_j` is a diffeomorphism from a neighbourhood of `Σ'×[-s_0,s_0]`, too, and *`F_j(x) ∈ 𝖢_j( Σ'×[-s_0,s_0] )` only for `x ∈ Σ'`.* (Near `Σ'` this follows from the injectivity of `𝖢_j`; for the other `x`, `F_0(x)` has a positive distance from the compact set `𝖢_0( Σ'×[-s_0,s_0] )`.)
We construct `ψ` for (6.11). In the image of `𝖢_j` let `n = n_j(x)` at the point `𝖢_j(x,s)`; this is the gradient of the function `s`, so `D_nn = 0`. Let `J(x,s) = 1 + sH + s²det A_F` be the Jacobian determinant of `𝖢_j`, so `div n = ∂_slog J`. For a function `p(x,s)`

(6.15) `∂(p n⊗n) = J^{-1}∂_s(Jp) n` ,   `∂∂(p n⊗n) = J^{-1}∂_s²(Jp)` .

Let `τ̃` be the symmetric matrix function that is constant along the normals, `τ̃(𝖢_j(x,s)) = ` the tensor `τ(x)`, regarded as a tensor in `R³` by means of `dF_j` (`τ̃(n,·) = 0`). Let `p` be the solution of

    ∂_s²(Jp) = -J ∂∂τ̃ ,   p = α  and  ∂_s(Jp) = -β + <τ,A_F>  for s = 0 ,

and `ψ = κ_0(s/s_0)( p n⊗n + τ̃ )`, where `κ_0: R -> [0,1]` is a smooth function with `κ_0 = 1` on `[-½,½]` and `κ_0 = 0` outside `[-¾,¾]`; `ψ = 0` outside `𝖢_j( Σ'×[-s_0,s_0] )`. Then `ψ` is bounded in `C^4` by a constant that does not depend on `j`, `α`, `β`, `τ`.
*The boundary terms.* On `Σ'` we have `s = 0`, `S_{ab}ψ^{ab} = <S,τ>`, `ψ^{ab}n_a(∇w)_b = αω`. Since `n_b∂_aτ̃^{ab} = ∂_a(τ̃^{ab}n_b) - τ̃^{ab}∂_an_b = -<τ,A_F>`, by (6.15) `(∂ψ)^bn_b = -β + <τ,A_F> - <τ,A_F> = -β`. On `Σ \ Σ'` all these terms vanish. So (6.11) says

(6.16) `∫_Σ( u<S,τ> + ωα + wβ )dA = 𝖶( (∂∂ψ)∘𝖤^{-1} ) + O(m^{1/2})` .

*The right side.* By the choice of `p`, `∂∂ψ = 0` for `|s| <= s_0/2`. So `∂∂ψ = ζ_+ + ζ_-`, where `ζ_±` has support in `𝖢_j( Σ'×±[s_0/2,¾s_0] )` and is bounded in `C²`. The sets `𝖢_0( Σ'×[s_0/4,s_0] )` and `𝖢_0( Σ'×[-s_0,-s_0/4] )` are compact subsets of the open sets `R³ \ F_0(B̄)` and `F_0(B)`. So for large `j` the support of `ζ_+` lies in a compact neighbourhood `K ⊂ R³ \ F_0(B̄)` of the first set, and (6.13) gives `|𝖶(ζ_+∘𝖤^{-1})| <= Cm^{1/2}`. In the same way the support of `ζ_-` lies in a compact neighbourhood of the second set, and a neighbourhood of this compact set is contained in `F_j(B)` for large `j`; so there is a function `q: R³ -> [0,1]` with a fixed Lipschitz constant and with support in `𝖤F_j(B)` such that `q = 1` on the support of `ζ_-∘𝖤^{-1}`, and by (6.8) `|𝖶(ζ_-∘𝖤^{-1})| <= C∫_{M_j}χq(ℓ) <= Cm^{1/2}`. This proves Lemma 11a, and with (6.2) Proposition 11. ∎

**6.6. Proof of Theorem N⁺⁺ (c).** Let `c_* = 2π`, let `C` be the constant of Proposition 11, and `c = 2π/C`. Let `(M,g,u)` be a static vacuum exterior of `F` with (S), `0 < m = m_ADM(g) <= m_0`, and suppose that `∂M` is `ι`-separated for `ι = exp(-c m^{-1/2})`. By Proposition 11 `c_*/Λ_1 >= (2π/C)m^{-1/2}`, so (0.1) is true. If `m_0` and `𝒱` are small enough, Theorem L, applied with `θ = 1/3 < 1 - c_*/4π = 1/2`, gives `u >= 1/3` on `∂M`, and by Theorem N⁺ `M` is flat, in contradiction to `m > 0`. ∎

## F.7 Proof of Theorem N⁺⁺ (a), (b)

This section does not use the condition of separation and is independent of Sections 3-5. Part (a) uses only Lemma 1, Lemma 2(i) and Theorem N⁺. Part (b) uses also Proposition 11, Codazzi's equation, and the `L^p`-estimate for the elliptic operator `div` on trace-free symmetric 2-tensors.

**Lemma 12 (representation of the lapse on the boundary).** *For every sequence (0.2), uniformly for `z ∈ Σ`,*

(7.1) `u_j(z) = 1 - (1/4π)∫_{D_{r_1}(z)}u_j|S_j|²(y) log( r_1/d_Σ(y,z) ) dA(y) + o(1)` .

*Proof.* In Lemma 2(i) let `t = r_1` and `t' -> 0` (`j` fixed). `U(z,t') -> u_j(z)`, and by Fubini's theorem

    ∫_0^{r_1}Λ(z,s)ds/s = ∫_{D_{r_1}(z)}u_j|S_j|²(y)∫_{d_Σ(y,z)}^{r_1}ds/s dA(y) = ∫_{D_{r_1}(z)}u_j|S_j|² log( r_1/d_Σ(·,z) )dA .

So `u_j(z) = U(z,r_1) - (1/4π)∫_{D_{r_1}(z)}u_j|S_j|²log( r_1/d_Σ(·,z) )dA + O(ε_j)`, and `|U(z,r_1) - 1| <= C‖w_j‖_{H^1(Σ)} <= Cε_j` by the trace theorem. ∎

**Proposition 13.** *For every sequence (0.2)*

(7.2) `min_Σu_j >= 1 - (1/4π)∫_{∂M_j}u_j|S_j|² log( 1 + |S_j| ) dA - o(1)` .

*Proof.* Let `z ∈ Σ`, `d(y) = d_Σ(y,z)`, `f = u_j|S_j|²`, and let `0 < a < 2` and `0 < ϱ < r_1` be fixed. On `D_{r_1}(z) \ D_ϱ(z)` we have `log(r_1/d) <= log(r_1/ϱ)`, so this part of the integral in (7.1) is at most `Λ_{1,j}log(r_1/ϱ) = o(1)`. On `D_ϱ(z)` we use Young's inequality `st <= s log⁺s + e^t` (`s >= 0`, `t ∈ R`) with `s = f(y)`, `t = a log(r_1/d(y))`:

    a∫_{D_ϱ(z)}f log( r_1/d )dA <= ∫_Σf log⁺f dA + ∫_{D_ϱ(z)}( r_1/d )^a dA <= ∫_Σf log⁺f dA + C_aϱ^{2-a} .

By Lemma 1(i) `log⁺f <= C + 2log(1 + |S_j|)`, so `∫_Σf log⁺f <= CΛ_{1,j} + 2E_j`, `E_j = ∫_Σu_j|S_j|²log(1 + |S_j|)dA`. Together, uniformly in `z`,

    u_j(z) >= 1 - E_j/(2πa) - C_aϱ^{2-a}/(4πa) - o(1) .

If `E_j -> ∞` for a subsequence, there is nothing to prove for it, since `u_j > 0`. If `E_j` is bounded, let first `j -> ∞`, then `ϱ -> 0`, then `a -> 2`. ∎

**Proof of Theorem N⁺⁺ (a).** If (a) is false for some `ε ∈ (0,4π)`, there is a sequence (0.2) with `E_j < 4π - ε` for all `j`. By Proposition 13 `u_j >= ε/8π` on `∂M_j` for large `j`. By Theorem N⁺ with `θ = ε/8π`, `M_j` is flat for large `j`. This contradicts (0.2). ∎

**Proof of Theorem N⁺⁺ (b).** The bound `Λ_1 <= C_{11}m_ADM(g)^{1/2}` is Proposition 11. Let `m_0`, `𝒱` be so small that (a) holds with `ε = 2π`, that `Λ_1 <= 1`, and that `u <= C` with a constant that depends only on `F_0` (this is possible by Lemma 1(i), by contradiction). As `m_ADM(g) > 0`, we have `Λ_1 > 0` (N.4.1). Let `2 < q < ∞`, `κ_q = 1 - 2/q`. By Jensen's inequality for the probability measure `Λ_1^{-1}u|S|²dA` and the concave function `log`, and since `|S|²(1 + |S|)^{q-2} <= 2^q(1 + |S|^q)` and `u <= C`,

    2π <= ∫_{∂M}u|S|² log(1 + |S|) <= (Λ_1/(q-2)) log( Λ_1^{-1}∫_{∂M}u|S|²(1 + |S|)^{q-2} ) <= (Λ_1/(q-2))( q log⁺‖S‖_{L^q} + log(1/Λ_1) + C_q ) .

`Λ_1(log(1/Λ_1) + C_q) <= π(q-2)` if `m_0` is small enough (depending on `q`). So `log‖S‖_{L^q(∂M)} >= πκ_q/Λ_1 >= (πκ_q/C_{11})m_ADM(g)^{-1/2}`. Since `|A_F| <= C`, the same holds for `A_M` with a smaller constant, if `m_0` is small enough. For `q = ∞` this is also true, because `‖S‖_{L^4} <= C‖S‖_{L^∞}`.
*The Ricci curvature.* By Codazzi's equation (proof of Lemma N.1) `div S = Ric_g(ν,·)^T`. The operator `div` on trace-free symmetric 2-tensors on the sphere `(Σ,γ)` is elliptic and injective. So for `1 < p < 2`, `1/q = 1/p - ½`, by Sobolev's inequality `‖S‖_{L^q(Σ)} <= C_p‖S‖_{W^{1,p}(Σ)} <= C_p'‖Ric_g(ν,·)‖_{L^p(Σ)}`, with constants that do not depend on `F` near `F_0`. So the bound for `‖S‖_{L^q}` gives the one for `‖Ric_g(ν,·)‖_{L^p(∂M)}`, for `1 < p < 2`; for `p >= 2` we use Hölder's inequality. ∎

*Remark (concentration).* Let (0.2) be a sequence as above, `0 < c_* < 4π`, and `s_j = exp(-c_*/Λ_{1,j})`. Then there are points `z_j ∈ ∂M_j` with

    ∫_{D_{s_j}(z_j)}u_j|S_j|² log( s_j/d_Σ(·,z_j) )dA >= 4π - c_* - o(1) .

Indeed, let `z_j` be a minimum point of `u_j` on `∂M_j`. By Theorem N⁺ `u_j(z_j) -> 0`, so the integral in (7.1) for `z = z_j` is `4π - o(1)`; and it is at most `∫_{D_{s_j}(z_j)}u_j|S_j|²log( s_j/d_Σ(·,z_j) )dA + Λ_{1,j}log( r_1/s_j )`, where `Λ_{1,j}log(r_1/s_j) = c_* + o(1)`. So a part of the second fundamental form is concentrated at points, at scales below `exp(-c_*/Λ_{1,j})`.

---

# Part G. Exteriors that are not orientable: Theorems N⁺ and N⁺⁺ in reading (U)

Reading: (U). Parts D, E and F treat exteriors `M` that are orientable and satisfy (E). If `M` is orientable, (U) implies (E). Here we show that the theorems are also true for exteriors with (U) that are not orientable.

**Theorem G.** *Theorems N⁺, N⁺⁺ and L remain true if "with (S)" is replaced by "with (U)" (`M` of any topology, orientable or not). Corollaries N⁺ and N⁺⁺ remain true if `m_S(F_d)` is replaced by `m_U(F_d)` and "(S)-exterior" by "(U)-exterior"; and `cd² <= m_U(F_d) <= m_S(F_d) <= Cd²`.*

The proofs of Theorems N⁺, N⁺⁺ and L are proofs by contradiction with a sequence `(M_j,g_j,u_j)`. After passing to a subsequence either all `M_j` are orientable, and nothing has to be changed, or no `M_j` is orientable. We treat the second case. The orientability of `M_j` and the condition (E) were used at the following places:

1. in Section D.2 (the almost parallel fields), through Lemma 2 of Part A and through the harmonic map of Section A.3.1;
2. in Step 2 of the proof of Proposition 11 (iii) in Section E.4.3: `σ` reverses the orientation of `Σ`;
3. in the corollaries, through the lower bound of Theorem P; this theorem is proved for (U) in Section A.4.

All other arguments of Sections D.1, D.3, D.4 (4.1-4.3 and Lemma N.6 with its proof; Parts E and F use from this proof N.(4.2) and the paragraph "The static equation"), E and F are of the following kinds, and do not need an orientation of `M_j`: identities and elliptic estimates on the sphere `Σ` and on discs of `Σ`; the divergence theorem on `M_j`, on `N_j` and on the slabs `𝒮(U)` (it is true for densities, in particular N.(4.1)); local estimates in `M_j`, and the compactness theorem (K2), where the limit spaces are found by covering arguments that do not use an orientation; arguments in `R³` and for `F_0`; properties of the objects `ℓ_j, f, G_τ, χ_j, X_a` that are stated in Section D.2. ((K1) can be applied to the orientation covering of `M_j`: `|Rm|`, `|∇log u|` and the distance to the boundary do not change, because paths can be projected and lifted. The argument of Lemma 10 of Part F takes place in the bundle `TM|_𝖲` over a disc `𝖲`, which is trivial, and its conclusion does not depend on the choice of an orientation.) Theorem 1 (an exterior of mass 0 is flat) holds for all exteriors; for exteriors that are not orientable it says that the mass is positive, since `R³ \ F(B)` is orientable. (That case of Theorem 1 uses the positive mass theorem with corners for two ends. For (U)-exteriors one can avoid it: see the remark after Lemma G2.)

(Theorem N is contained in Theorem N⁺, see "Relation to Theorem N" in Section E.0.1; so Sections D.5 and D.6 need not be considered.)

## G.1 The almost parallel fields

Let `(M,g) = (M_j,g_j)` be an exterior of `F_j` that is not orientable and satisfies (U), and `N = B̄ ∪ M`. As in Section A.4 let `π_o: N̂ -> N` be the orientation covering, `𝔱` its deck transformation, `B̂_1, B̂_2` the two copies of `B̄`, `ℰ_1, ℰ_2` the two ends; `𝔱` interchanges the copies and the ends. Let `x_0 ∈ B^r`, and let `l ∈ {1,2}` and the sequence `δ_i -> 0` be as in Lemma 2′ of Section A.4. We take for the number `δ_j` in D.2.1 a member of this sequence that is so small that (a) and (b) there and the condition in F.6.2, "On (6.3)", hold (they hold for all small `δ`; orientability is not used in Lemma 1 of Part A). Condition (c) is replaced by the conclusion of Lemma 2′:

(c′) every set `Z ⊂ N̂` of locally finite perimeter with `D_{r/2}(x̂_l) ⊂ Z`, for which `Z ∩ ℰ_1` is bounded, has boundary area `>= ε_1²r²` for `ĝ_j`.

Let `m̂_j` be the mass of `ĝ_j`; it is the mass of the end `ℰ_1` of `(N̂,ĝ_j)`. `m̂_j > 0`, because `N̂` has two ends and so is not `R³`.

We write `ℰ_1`, `ℰ_2` also for the two components of `{|x| > ϱ}`, where `ϱ >= ϱ_0` (Lemma 1(c) of Part A) is as large as needed; "a set contains `ℰ_1`" means that it contains this component for large `ϱ`. By the maximum principle no compact minimal surface meets `{|x| > ϱ_0}`. Let `N̂_ext` be the exterior region of the end `ℰ_1` for `ĝ_j`. By definition it is the metric closure of the component of `N̂ \ 𝒯` that contains `ℰ_1`, where `𝒯` is the trapped region in the sense of Huisken and Ilmanen (see [BKKS], proof of Proposition 2.1 of the arXiv version): the union of `K_1` and of the bounded components of `N̂ \ K_1`, where `K_1` is the closure of the union of all compact immersed minimal surfaces. Let `N̂°_ext` be the component of `N̂ \ 𝒯` that contains `ℰ_1`; this is also the component of `N̂ \ K_1` that contains `ℰ_1`. (The metric closure `N̂_ext` may have two boundary points over the same point of `N̂`. Lemma G1 concerns only the open set `N̂°_ext ⊂ N̂`, and the sets `Ĝ_τ` used below lie in it, together with their closures.)

**Lemma G1.** *`N̂°_ext ∩ 𝔱(N̂°_ext) = ∅`. So `π_o` is injective on `N̂°_ext`.*

*Proof.* `𝔱` is an isometry of `ĝ_j`, and `𝒯` is defined by the metric. So `𝔱(𝒯) = 𝒯`, and `𝔱` permutes the components of `N̂ \ 𝒯`. `𝔱(N̂°_ext)` is the component that contains `ℰ_2`. It is different from `N̂°_ext`: among the sets `Ω ⊂ N̂` of locally finite perimeter for which `Ω∩ℰ_1` and `ℰ_2 \ Ω` are bounded there is one of least perimeter, as in Step 1 of the proof of Lemma 2′ (Section A.4); its boundary is a closed embedded minimal surface, which is not empty because `N̂` is connected, and every path in `N̂` from `ℰ_1` to `ℰ_2` meets it. So `K_1` separates `ℰ_1` from `ℰ_2`. (This is also contained in the theorem of Huisken and Ilmanen, quoted in [BKKS], that `N̂_ext` is diffeomorphic to `R³` minus finitely many disjoint balls.) Different components are disjoint. If `x ≠ x'` are points of `N̂°_ext` with `π_o(x) = π_o(x')`, then `x' = 𝔱(x)`, a contradiction. ∎

Let `ℓ = ℓ_j: N̂_ext -> R³` be the harmonic map of D.2.2 for `(N̂,ĝ_j)` and the end `ℰ_1`; (2.1) of Part D holds, because the mass inequality of [BKKS] is true for every end of a complete orientable AF manifold with `R >= 0`. Let `P`, `f` and `Ĝ_τ` (`0 < τ <= 0.3`) be as there, that is, `Ĝ_τ` is the component of `{f < τ} ⊂ N̂_ext` that contains `ℰ_1`. The closure of `Ĝ_τ` is contained in `N̂°_ext`, because `dℓ` is invertible on it and is not invertible at the points of `∂N̂_ext` (Neumann condition). So by Lemma G1 `π_o` maps a neighbourhood of the closure of `Ĝ_{0.3}` diffeomorphically, and isometrically for `ĝ_j`, onto an open subset of `N`. We put

    G_τ = π_o(Ĝ_τ) ⊂ N ,

and we transport `ℓ`, `P`, `f`, `∇ℓ_a` to `G_{0.3}` by this isometry, without a change of notation. `G_τ` is an open subset of `N` that contains the end of `N`, and its boundary is the image of the boundary of `Ĝ_τ`. Then `χ_j = ζ(f)` on `G_{0.2}`, `χ_j = 0` on the rest of `N`, and `X_a = χ_j∇ℓ_a` are Lipschitz on `N`.

**Lemma G2.** *With these definitions all statements of Section D.2, from (2.2) on, are true for `N_j = B̄ ∪ M_j`: (2.2), Lemma N.2, Lemma N.3, Lemma N.4.* (The statement that the closure of `G_τ` does not meet `∂N_ext` is replaced by: the closure of `G_{0.3}` is contained in `π_o(N̂°_ext)`.)

*Proof.* (2.2), (2.3), (2.4) and Lemma N.2 concern only the sets `G_τ`, `τ <= 0.3`, the metric `ĝ_j` and the map `ℓ` on them, and functions that vanish outside `G_{0.2}`. So they follow from the same statements for `Ĝ_τ ⊂ N̂`, whose proof uses nothing but (2.1) and the properties of `ℓ` near the end. The same is true for Lemma N.3 (i).

(ii) Let `D = D_{3r/4}(x_0)`, `D̂ = D_{3r/4}(x̂_l) ⊂ B̂_l`, `t ∈ (0,0.2]`, and let `τ ∈ (t/2,t)` be as in Lemma N.2. By the relative isoperimetric inequality in `D̂`, `vol(D̂∩Ĝ_τ)` or `vol(D̂\Ĝ_τ)` is at most `C_tm̂_j³`. If this holds for `D̂∩Ĝ_τ`, there is `s ∈ (r/2,3r/4)` such that the area of `∂D_s(x̂_l)∩Ĝ_τ` is at most `C_tm̂_j³/r`. The set `Z = (N̂ \ Ĝ_τ) ∪ D_s(x̂_l)` has locally finite perimeter, `Z ∩ ℰ_1` is bounded, `D_{r/2}(x̂_l) ⊂ Z`, and `|∂Z| <= C_tm̂_j² + C_tm̂_j³/r`. For large `j` this contradicts (c′). So `vol(D̂\Ĝ_t) -> 0` for every `t`. As `π_o(D̂∩Ĝ_t) ⊂ D∩G_t`, we get `vol(D\G_t) -> 0`. The rest of the proof of (ii) takes place in `B ⊂ N` and remains unchanged, with `f̃ = min(f,0.2)` on `G_{0.2}`, `f̃ = 0.2` on the rest of `N`.

(iii), (iv) and Lemma N.4 follow from (i), (ii), (2.3), (2.4) and the divergence theorem, as before; the multiplicity `h_τ(y) = #(G_τ∩ℓ^{-1}(y))` is the same for `G_τ` and `Ĝ_τ`, because `π_o: Ĝ_τ -> G_τ` is bijective. ∎

Sections D.3 and D.4 (4.1-4.3), E and F use the objects of Section D.2 only through these statements and their proofs; the additional facts in F.6.2 ((6.3)-(6.8)) follow from (2.1)-(2.4), from Lemma F.1 (for (6.6)), from the choice of `δ_j`, and from the construction of the smoothing, which is local; the points of `G_{0.2}∩ℓ^{-1}(y)` are counted in `N_j`.

*Remark (the mass is positive).* Let `M` be an exterior with (U) that is not orientable. Suppose that its mass is 0, and let `δ_i -> 0` be the sequence of Lemma 2′. The masses of the metrics `ĝ_{δ_i}` on `N̂` tend to 0. As in the proof of Lemma G2 (ii), now for the fixed manifold `N̂`, the functions `f̂_i = min(f_i,0.2)` on `Ĝ_{0.2}`, `f̂_i = 0.2` on the rest of `N̂`, tend to 0 in measure on `D_{3r/4}(x̂_l)`, hence by Lemma G1 to `0.2` in measure on its image under `𝔱`, while `∫_{N̂}|∇f̂_i|² -> 0`. This contradicts the Poincaré inequality on a fixed compact connected domain of `N̂`, on which the metrics `ĝ_{δ_i}` are uniformly equivalent. So the mass is positive.

## G.2 The orientation of the foot point map

We use the notation of Part E: the gap function `G_j(x)` of E.(2.1) (not to be confused with the sets `G_τ`), tight points, `a_j`, `σ`, the fibres `c_x([0,a_j(x)])`.

**Lemma G3.** *Let `(M_j,g_j,u_j)` be a sequence as in Section E.0.2, where `M_j` is not orientable and satisfies (U). There are `κ > 0` and `j_0` such that for `j >= j_0` and every `x ∈ Σ` with `G_j(x) < κ` the local diffeomorphism `σ` reverses the orientation of `Σ` near `x`.*

*Proof.* Otherwise there are, for a subsequence, points `x_j ∈ Σ` with `G_j(x_j) -> 0` near which `σ` preserves the orientation. (By Lemma 5 of Part E `x_j` is tight, and by Lemma 3 (ii) there `σ` is a local diffeomorphism near `x_j`.) Fix a small `ε > 0` and `r` as in the proof of Lemma 6 of Part E. For large `j` all points of the disc `D_r(x_j)` are tight, so `σ` is a local diffeomorphism on this connected set and preserves the orientation on all of it. The proof of Lemma 6 (up to the definition of `D_j'`; it uses Lemmas 3 and 5 of Part E and Section D.2, so it is valid here by Lemma G2) gives sets `D_j' ⊂ D_{εr}(x_j)` such that the measure of `D_{εr}(x_j) \ D_j'` tends to 0 and `f̃ <= 0.05` on the whole fibre `c_x([0,a_j(x)])` for `x ∈ D_j'`.

*The lift of a fibre.* Let `x ∈ D_j'`. The fibre lies in `G_{0.2}`, and `π_o: Ĝ_{0.2} -> G_{0.2}` is a homeomorphism. So the fibre has a lift `ĉ_x` in `Ĝ_{0.2}`, from a point `x̂` over `x` to a point `ŷ` over `y = σ(x)`. We claim that, for `x` outside a set whose measure tends to 0, both `x̂` and `ŷ` lie in `∂B̂_l`, where `l = l(j)` is the index of (c′). Let `f̂ = min(f,0.2)` on `Ĝ_{0.2}` and `f̂ = 0.2` on the rest of `N̂`, and let `l'` be the other index. By the proof of Lemma G2 (ii) and the Poincaré inequality on `B̂_l`, `f̂ -> 0` in `L²(B̂_l)`. By Lemma G1 at most one of two points `x̂ ∈ B̂_l`, `𝔱(x̂) ∈ B̂_{l'}` lies in `Ĝ_{0.2}`; so `f̂ = 0.2` on `B̂_{l'}` outside a set whose volume tends to 0. Since `∫_{B̂_{l'}}|∇f̂|² <= Cm̂_j -> 0`, `f̂ -> 0.2` in `H^1(B̂_{l'})`, and by the trace theorem `f̂ -> 0.2` in `L²(∂B̂_{l'})`. So the set `T_j` of the points `z ∈ Σ` whose lift in `∂B̂_{l'}` belongs to `{f̂ <= 0.05}` has measure tending to 0. If `x̂ ∈ ∂B̂_{l'}`, then `x ∈ T_j`, because `f(x̂) = f̃(x) <= 0.05`; if `ŷ ∈ ∂B̂_{l'}`, then `σ(x) ∈ T_j`. As `σ` changes areas only by factors close to 1 and is at most 2 to 1 on the tight points with small `a_j` (remark after E.(2.5)), the claim follows.

*Conclusion.* Let `x ∈ D_j'` be a point with `x̂, ŷ ∈ ∂B̂_l`. Let `c'` be a path in `Σ` from `y = σ(x)` to `x`. Its lift in the sphere `∂B̂_l` that starts at `ŷ` ends at `x̂`. So the closed curve `c_x·c'` in `N` has a closed lift to the orientation covering; this means that the transport of orientations of `N` along `c_x·c'` is trivial. Let `(e_1,e_2)` be a basis of `T_xΣ`, and let `o` be the orientation of `T_xN` for which `(e_1,e_2,ν)` is positive. We transport `o` along the fibre `c_x`. At `s = 0`, `∂_s = ν`, and for every `s` the basis `(dΦ(e_1),dΦ(e_2),∂_s)` at `c_x(s)` is positive, because `Φ(x,s) = c_x(s)` is a local diffeomorphism. At the end point `dσ(e_i) = dΦ(e_i) + da_j(e_i)∂_s`, so `(dσ(e_1),dσ(e_2),∂_s)` is positive. The normal `ν` at `σ(x)` that points into `M_j` satisfies `<ν,∂_s> < 0` (E.3.1); so `(dσ(e_1),dσ(e_2),ν)` is negative for the transported orientation. Along `c'` the normal field `ν` of `Σ` is continuous; so the transport of orientations along `c'` maps positive bases of the form `(e,e',ν)` to bases of the same form, with `(e,e')` transported in the surface `Σ`. As the total transport is trivial, `(dσ(e_1),dσ(e_2))` and `(e_1,e_2)` define opposite orientations of the sphere `Σ`. So `σ` reverses the orientation near `x`, a contradiction. ∎

In Step 2 of the proof of Proposition 11 (iii) in E.4.3 the points of `D_4(z_j)` are tight and `a_j -> 0` there (situation (TS)). So by Lemma G3 `σ` reverses the orientation of `Σ` on `D_4(z_j)` for large `j`; so does `σ_0`, because the rigid motion `𝖤` preserves the orientation. Hence `det∇ψ > 0`, as before. The rest of Part E remains unchanged. In Part F the map `σ` does not occur, except through Theorem N⁺.

*Remark (a second way).* Step 2 of the proof of Proposition 11 (iii) can also be done without Lemma G3. On the connected disc `D_4(z_j)` the local diffeomorphism `σ` either reverses or preserves the orientation of `Σ`. In the second case one takes for `𝖤` an orientation reversing isometry of `R³` with the same prescribed values. The second fundamental form with respect to the transported outer normal is again `A_F`, so the formulas of E.3.1 and E.(4.9)-(4.14) are unchanged; `σ_0` then preserves the orientation, and `det∇ψ > 0`. Nothing else in E.4.3 depends on the sign of `det 𝖤`.

## G.3 The corollaries

By Theorem P, which is true for (U), and by Theorem Q, `cd² <= m_U(F_d) <= m_S(F_d) <= Cd²` for small `d` (an exterior with (S) satisfies (U)). Let `(M,g,u)` be a static vacuum (U)-exterior of `F_d` with the mass `m_U(F_d)`. Then `m_ADM(g) <= Cd²`, and the proofs of Corollaries N⁺ and N⁺⁺ apply word for word, with Theorems N⁺ and N⁺⁺ for (U). ∎

---

# Part H. Exteriors with a reflection symmetry: no condition at the contact points

Reading: (S). N.(1.1), Lemma N.4, … are the formulas and lemmas of Part D, Lemma 1⁺, (K1)⁺, … those of Part E, F.(2.3), Lemma F.3, … those of Part F.

## H.0 Statement

Theorem N⁺⁺ leaves open whether the curvature of a static vacuum exterior can concentrate at exponentially small scales. The natural place for this are the contact points, where the two sheets press on each other (Section 1.7, 1(a), contains a heuristic description). Here we consider exteriors with the reflection symmetry which, for example, the bent tube has. We show: under a condition on `∂M` near one curve `c`, which is far away from the contact points, the energy `∫_{∂M}u|S|²` cannot be concentrated *only* at the contact points; a fixed fraction of it lies away from them. If `∂M` is separated from itself at a fixed scale away from the contact points, then there is no such exterior at all. No condition at the contact points is needed. (In Part I it is shown that in an exterior that attains the infimum for a small overlap the energy *is* concentrated at the contact points. So for such exteriors the situation of Theorem S(a) does not occur.)

**Symmetric immersions.** Let `Q` be the reflection of `R³` in a plane `Π`, and let `q: B̄ -> B̄` be a smooth involution whose fixed point set is a disc `D_0`, properly embedded in `B̄`, with boundary `c = D_0 ∩ Σ`. An immersion `F: B̄ -> R³` is called *symmetric* if `F∘q = Q∘F`. We fix `q` and `Q`, and a symmetric immersion `F_0` that is injective on `B`, but not on `B̄`, and satisfies (H1), (H2) of Section D.0.2: `H > 0`, and the contact set is finite, `F_0(p_i^+) = F_0(p_i^-) = y_i`, `i = 1,…,k`. *The contacts may be degenerate*; the condition (H2) of Theorem N⁺ is not needed here. We assume that the contact pairs satisfy

(H4) `p_i^- = q(p_i^+)` for `i = 1,…,k` .

*Example.* A round tube, bent along a circle, whose two ends touch in one point, and the tubes `F_d` with overlapping ends (Part C; the ends need not be strictly convex at the contact point). `Π` is the plane that contains the axis of the circle and bisects the arc, and `D_0` is the cross-section in the middle of the tube. (In the formula for `F_d` in Part C one has to choose the function `α` odd, `α∘q = -α`.)

A static vacuum exterior `(M,g,u)` of a symmetric `F` is called *symmetric* if `(M,g)` has an isometry `𝔮` with `𝔮 = q` on `∂M = ∂B`.

**Local separation.** Let `Σ' ⊂ ∂M`. We say that `∂M` is *`ι`-separated at the points of `Σ'`* if (s1) of Section F.0 holds for all `x ∈ Σ'`, `y ∈ ∂M`, and (s2) for all `x ∈ Σ'`.

**Theorem S.** *Let `F_0` be as above. There is `ϱ_0 > 0`, and for all `ϱ ∈ (0,ϱ_0]` and `ι, θ ∈ (0,1]` there are `m_0 > 0`, `c_S > 0` and a neighbourhood `𝒱` of `F_0` in `C^∞(B̄,R³)` with the following properties. Let `F ∈ 𝒱` be symmetric, let `(M,g,u)` be a symmetric static vacuum exterior of `F` with (S) and `m_ADM(g) <= m_0`, and let `P_ϱ = ∪_i( D_ϱ(p_i^+) ∪ D_ϱ(p_i^-) )`.*
(a) *Suppose that on the neighbourhood `{x ∈ ∂M : d_{∂M}(x,c) <= ϱ}` of the curve `c` one of the following two conditions holds: `u >= θ`; or `∂M` is `ι`-separated at its points. Then*

(0.1) `∫_{∂M\P_ϱ}u|S|²dA >= c_S∫_{∂M}u|S|²dA` .

(b) *If `∂M` is `ι`-separated at the points of `∂M \ P_ϱ`, then `M` is flat. If `F` is not injective on `B̄`, there is no such exterior.*

Nothing is assumed about `u`, `S`, pairs of points and normal geodesics in the discs `D_ϱ(p_i^±)`. In (b) nothing is assumed about `u` and about the curvature anywhere; but (s1) for `x ∈ ∂M \ P_ϱ` and all `y ∈ ∂M` contains the assumption that the discs do not come close, in `M`, to the rest of `∂M`. In (a) the only condition is one near the curve `c`, which for the bent tube is the boundary of the cross-section in the middle of the tube. (If `M` is flat, both sides of (0.1) vanish: then `m_ADM(g) = 0`, `u = 1`, so `div S = 0` by N.(1.1), and a trace-free symmetric tensor with divergence 0 on a sphere vanishes. In (b) `ι` has to be smaller than the gap between the two sheets at the distance `ϱ` from the contact points, which is `O(ϱ²)`; for larger `ι` no exterior satisfies the hypothesis.)

**Corollary S.** *Let `F_d -> F_0` in `C^∞` be a family as in Theorem Q, with overlap of depth `>= c_1d`, that consists of symmetric immersions, with a limit `F_0` as above, and let `ϱ ∈ (0,ϱ_0]`, `ι, θ ∈ (0,1]`. There are `d_1 > 0`, `c_S > 0` such that for `0 < d < d_1`:*
(a) *if a symmetric static vacuum (S)-exterior of `F_d` attains `m_S(F_d) > 0` and satisfies the condition of Theorem S(a) near `c`, then `S ≠ 0` and (0.1) holds;*
(b) *`m_S(F_d)` is not attained by any symmetric static vacuum (S)-exterior whose boundary is `ι`-separated at the points of `∂M \ P_ϱ`.*

*Proof.* `0 < m_S(F_d) <= Cd²` (Theorems P and Q), and `F_d` is not injective. If `S = 0`, then `m_ADM(g) = 0` by N.4.1. Apply Theorem S. ∎

So for symmetric exteriors which satisfy the condition near `c` the energy `∫u|S|²` cannot be concentrated only at the contact points. If symmetric exteriors `(M_d,g_d)` attain `m_S(F_d)` for a sequence `d -> 0`, then also the separation of their boundaries does not get lost only near the contact points: for every fixed `ϱ ∈ (0,ϱ_0]` and `d -> 0` there are points `x ∈ ∂M_d \ P_ϱ`, `y ∈ ∂M_d` whose distance in `M_d` tends to 0, while their distance in `∂M_d` is more than twice as large, or there are normal geodesics that start in `∂M_d \ P_ϱ`, whose lengths tend to 0, and that do not minimise the distance to the boundary.

*Remark (mirror images).* The data `(γ,H)` of a symmetric `F_d` are invariant under `q`. So, if `(M,g,u)` is a static vacuum (S)-exterior that attains `m_S(F_d)`, then so is its mirror image: the same manifold, with the identification of `∂M` with `∂B` composed with `q`. An isometry between the two that respects the identifications of the boundary is an isometry `𝔮` of `(M,g)` with `𝔮 = q` on `∂M`. So Corollary S says: if, for some `d < d_1`, `m_S(F_d)` is attained by a static vacuum (S)-exterior whose boundary is `ι`-separated at the points outside the discs `D_ϱ(p_i^±)`, then it is attained by at least two different ones, which are mirror images of each other.

*Idea.* Beig and Schoen [BS] proved that an asymptotically flat manifold with `R >= 0` is flat if it is static vacuum outside a compact set and near a closed noncompact totally geodesic surface; so a static configuration of several bodies has no reflection symmetry in a noncompact surface that is disjoint from the bodies. We use their argument for the fixed surface `T̂` of the symmetry. `T̂` meets the body in `D_0`, and it passes between the two sheets. The argument gives the sign of an integral along the curve `c = T̂ ∩ Σ` (Lemma H1). On the other hand this integral is, up to quadratic terms on `c`, the total force on one half of the body (Lemma H2). The force at the contact points has the opposite sign, so it is at most of the order of the energy away from the contact points.

## H.1 The fixed surface

In this section `F` is symmetric and `(M,g,u)` is a symmetric static vacuum exterior of `F` with (S). `n` is the outer normal of `F` along `Σ`, `ν` the normal of `Σ` that points into `M`, `A_F = ∇n`, `A_M = ∇ν`, `S = A_M - A_F`, `ω = ∂_νu`, `w = u - 1`, as before; `t` is the unit tangent vector of `c`, and `ds` its length element.

*The curve `c`.* At a fixed point `x` of `q`, `dF∘dq = Q∘dF`; so `dq_x` has the eigenvalues `1, 1, -1`, and `dF(T_xD_0)` is the direction of `Π`. `q` interchanges the two components `B^1, B^2` of `B \ D_0`, because it interchanges the two sides of `D_0`. Let `Σ^1, Σ^2` be the corresponding components of `Σ \ c`. `F(D_0) ⊂ Π`. At a point of `c` `q` preserves `T_xΣ` and `n`. So `Σ` is orthogonal to `D_0` along `c`, and the vector of `T_xΣ` that is orthogonal to `t` is mapped by `dF` to a normal vector of `Π`.

**Lemma H1.** *(i) `𝔮² = id` and `u∘𝔮 = u`. (ii) Let `T` be the component of the fixed point set of `𝔮` that contains `c`. `T` is a totally geodesic surface, closed in `M`, with boundary `∂T = T ∩ Σ = c`, orthogonal to `Σ` along `c`, and not compact. (iii)*

(1.1) `0 <= ∫_T|∇_Tlog u|²dA_T <= ∫_c( S(t,t) + ω/u )ds` .

*Proof.* (i) `𝔮²` is an isometry of the connected manifold `M` which is the identity on `Σ` and preserves `ν`; so it is the identity. `f = u - u∘𝔮` satisfies `∇²f = fRic` and tends to 0 at infinity. `∇f` tends to 0, too. Let `f^*(r) = sup{|f(x)| : |x| >= r}`. Since `|Ric| <= Cr^{-2-τ}`, integration along the rays from infinity gives `|∇f| <= Cr^{-1-τ}f^*(r)` (the Christoffel symbols are `O(r^{-1-τ})`, and we use Gronwall's inequality) and then `f^*(r) <= Cr^{-τ}f^*(r)`. So `f = 0` for large `|x|`. Along every curve `(f,∇f)` satisfies a homogeneous linear system of ordinary differential equations; so `f = 0` on `M`.

(ii) The components of the fixed point set of the isometry `𝔮` are totally geodesic submanifolds. At a point of `c` `d𝔮` has the eigenvalue `-1` on the normal of `c` in `Σ` and the eigenvalue `1` on `t` and `ν`. So `T` is a surface, which contains the directions `t` and `ν` along `c`. A fixed point of `𝔮` on `Σ` is a fixed point of `q`, so it belongs to `c`. This proves everything but the last statement.
Let `N = B̄ ∪ M`, `𝔮̂ = q ∪ 𝔮: N -> N`, a homeomorphism, and `T̂ = D_0 ∪ T`, a connected embedded surface without boundary, closed in `N`. Suppose that `T` is compact. By (S) `N` is homeomorphic to `R³`. So `N \ T̂` has exactly two components, one bounded and one unbounded, and every point of `T̂` belongs to the boundary of both. `𝔮̂` maps `T̂` to itself; so it maps the unbounded component to itself. But near an interior point of `D_0` the map `q` interchanges the two sides of `D_0`, a contradiction.

(iii) Let `ν_T` be a unit normal of `T` (locally). Since `u∘𝔮 = u`, `∂_{ν_T}u = 0` on `T`. As `T` is totally geodesic and `R = 0`, the Gauss equation gives `Ric(ν_T,ν_T) = -K`, `K` the curvature of `T`. So

(1.2) `Δ_Tu = Δu - ∇²u(ν_T,ν_T) = -uRic(ν_T,ν_T) = Ku` ,  `Δ_Tlog u = K - |∇_Tlog u|²` .

*The ends of `T`.* `T` is not compact and is closed in `M`, so it is unbounded in the end of `M`. We claim: there are `σ`, `k' >= 1` and an integer `k'' >= k'` such that `T ∩ {|x| >= σ}` is diffeomorphic to `C_σ × [σ,∞)`, where `C_s = T ∩ {|x| = s}` consists of `k'` circles, such that the length of `C_s` is at most `Cs`, and such that the total geodesic curvature of `C_s` in `T` tends to `2πk''` for `s -> ∞`. (This is contained in [BS, Proposition 2.1]; we give the argument, because our `T` has the boundary `c`, and [BS] use a faster decay of `g`.) We may assume that the decay exponent `τ` of `g` is `< 1`. Let `𝗇` be the Euclidean unit normal of `T` in the coordinates at infinity, `A_δ` its Euclidean second fundamental form, `r = |x|`, and let `x^T` be the tangential part of `x`. `T` is totally geodesic for `g`, so `|A_δ| <= Cr^{-1-τ}`. On `T`, with the metric `δ_T` induced by `δ`, `½∇²r² = δ_T ± <x,𝗇>A_δ` is positive definite for `r >= σ`, `σ` large. So all critical points of `r` on `T ∩ {r >= σ}` are nondegenerate minima. Hence, when `s >= σ` grows, different components of the compact sets `T_s = T \ {r > s}` are never joined, and every critical point creates a new component. As `T` is connected, `T_s` is connected and there are no critical points with `r > σ`. This gives the first statement. Along the curves in `T` that are orthogonal to the `C_s` and parametrised by `r`, `|d<x,𝗇>/dr| = |A_δ(x^T,x^T)|r/|x^T|² <= Cr^{-τ}`; so `|<x,𝗇>| <= Cr^{1-τ}`, `|∇_Tr|² = 1 - <x,𝗇>²/r² = 1 + O(r^{-2τ})`, and the geodesic curvature of `C_s` in `(T,δ_T)` is `∇²r(t',t')/|∇_Tr| = s^{-1}(1 + O(s^{-2τ}))`, `t'` the unit tangent vector of `C_s`. So the length `L(s)` of `C_s` satisfies `L'(s) = s^{-1}L(s)(1 + O(s^{-2τ}))`. Hence `L(s)/s` has a limit `ℓ < ∞`, and the total geodesic curvature of `C_s` tends to `ℓ`, for `δ_T` and therefore also for the metric induced by `g`. The geodesic curvature of the closed curves `s^{-1}C_s` in the unit sphere is `O(s^{-τ})`, their length is bounded, and the length of each component is at least `2π - o(1)` by Fenchel's theorem, since its curvature in `R³` is `1 + o(1)`; so for a subsequence each of the `k'` components converges to a great circle that is traversed at least once. So `ℓ = 2πk''`, `k'' >= k'`. (In fact `k'' = k'`, because `T` is embedded; we do not need this.)
Now `χ(T_s) = χ(T)`; `K = -Ric(ν_T,ν_T) = O(r^{-2-τ})` is integrable on `T`, because `L(s) <= Cs`; and `∫_{C_s}|∇u| <= Cs^{-1-τ}L(s) -> 0`.
The normal of `c` in `T` that points into `T` is `ν`, and the geodesic curvature of `c` with respect to it is `<∇_tt,ν> = -A_M(t,t)`. So by the Gauss-Bonnet theorem

    ∫_TK dA_T = 2πχ(T) - 2πk'' + ∫_cA_M(t,t)ds .

In the same way, for the flat and totally geodesic disc `D_0` of `(B̄,F^*δ)`, whose inner normal along `c` is `-n`, `0 = 2π - ∫_cA_F(t,t)ds`. `χ(T̂) = χ(T) + χ(D_0) = χ(T) + 1`, and `χ(T̂) <= 1`, because `T̂` is a connected noncompact surface. Together

    ∫_TK dA_T = 2π( χ(T̂) - k'' ) + ∫_cS(t,t)ds <= ∫_cS(t,t)ds .

By (1.2) and `∫_TΔ_Tlog u = -∫_cω/u ds` we get `∫_T|∇_Tlog u|² = ∫_TK + ∫_cω/u ds`. This is (1.1). ∎

**Lemma H2 (the force on one half).** *Let `e` be a unit normal vector of `Π` such that `e`, regarded as a tangent vector of `Σ` along `c` (by means of `dF`), points into `Σ^1`. Let `e^T`, `e^n = <e,n>` be the tangential and the normal component of `e` along `Σ`. Then*

(1.3) `½∫_{Σ^1}u|S|²e^n dA = ∫_c( uS(t,t) + ω )ds` ,

(1.4) *for every measurable `U ⊂ Σ^1` with `e^n <= -½` on `U`:* `¼∫_Uu|S|²dA <= ½∫_{Σ^1\U}u|S|²dA - ∫_cw( S(t,t) + ω/u )ds` .

*(1.5) Let `ξ` be a Lipschitz function on `Σ^1 ∪ c` with `ξ = 1` on `c`, `0 <= ξ <= 1`, `|∇ξ| <= C_ξ`, and let `u >= θ' > 0` on `supp ξ`. Then* `|∫_cw( S(t,t) + ω/u )ds| <= C∫_{supp ξ}( w² + |S|² + ω² + |∇_Σu|² )dA` *with a constant `C` that depends only on `C_ξ`, `θ'` and `sup u`.*

*Proof.* `e` is constant, so `∇_Xe^T = -e^nA_F(X)`, `∇e^n = A_F(e^T)`. Let `X = uS(e^T) - ωe^T + e^n∇_Σu`. By N.(1.1) and N.(1.2)

    div X = { e^T(ω) - A_F(∇_Σu,e^T) - e^nu<S,A_F> } - { e^T(ω) - ωe^nH } + { A_F(e^T,∇_Σu) + e^n(u𝒦 - Hω) } = ½u|S|²e^n .

Along `c` `e^n = 0`, and `e^T = e = -η`, where `η` is the outer normal of `Σ^1` along `c`. So `<X,η> = -uS(η,η) + ω = uS(t,t) + ω`, because `tr S = 0`. The divergence theorem gives (1.3). The right side of (1.3) is `∫_c(S(t,t) + ω/u) + ∫_cw(S(t,t) + ω/u)`, and the first integral is `>= 0` by (1.1). So

    ½∫_{Σ^1}u|S|²e^n dA >= ∫_cw( S(t,t) + ω/u )ds .

As `e^n <= -½` on `U` and `|e^n| <= 1`, this implies (1.4).
(1.5): let `Y = u^{-1}X`. Then `<Y,η> = S(t,t) + ω/u` on `c`, `|Y| <= C(|S| + |ω| + |∇_Σu|)` where `u >= θ'`, and `div Y = ½|S|²e^n - <∇_Σlog u,Y>`. So

    ∫_cw( S(t,t) + ω/u )ds = ∫_{Σ^1}div(ξwY)dA = ∫_{Σ^1}{ w<∇ξ,Y> + ξ<∇w,Y> + ξw( ½|S|²e^n - <∇_Σlog u,Y> ) }dA ,

and `|w| <= C`. ∎

*Remark.* In Newtonian terms `∫_c(S(t,t) + ω/u)ds >= 0` says that two bodies which are mirror images of each other attract each other; so the force between the two halves that is transmitted through the cross-section `D_0` of the body has a definite sign. (1.3) is the balance of forces for the half `B^1`: at a contact point `n = -e`, and the sheets push each other apart.

## H.2 A local form of Theorem L

For an open set `Σ' ⊂ Σ` and `r > 0` let `Σ'_r = {x ∈ Σ : D_r(x) ⊂ Σ'}` (discs for the metric `γ_j` in question). `𝒞_r(x)` and `ρ_η` are as in Section F.3.

**Proposition H3.** *Let `(M_j,g_j,u_j)` be a sequence F.(0.2), `ι ∈ (0,1]`, `r' ∈ (0,1)`, and let `Σ' ⊂ Σ` be an open set such that `∂M_j` is `ι`-separated at the points of `Σ'` for all `j`. Then `u_j -> 1`, `S_j -> 0`, `ω_j -> 0`, `∇_Σu_j -> 0` uniformly on `Σ'_{r'}`, and there are `r_2 > 0`, `C` (which do not depend on `j`) such that for large `j` and `x ∈ Σ'_{r'}` the normal exponential map is a diffeomorphism from `D_{r_2}(x) × [0,r_2)` onto `𝒞_{r_2}(x)`, `𝒞_{r_2}(x) ∩ Σ = D_{r_2}(x)`, and `|Rm| + |A_s| <= C` on `𝒞_{r_2}(x)` (`A_s` is the second fundamental form of the surfaces at the distance `s` from `Σ`).*

*Proof.* We go through the proof of Theorem L (Sections F.2-F.5) for `c_* = 2π`, so `θ_1 = ¼`. (Sections F.1-F.5, and the Lemmas N.1-N.5, 1⁺, (K1)⁺-(K3)⁺, the part "The static equation" of the proof of Lemma N.6, and the steps of the proof of Lemma 2⁺ that are used there, do not use that the contacts are nondegenerate; they use `H > 0` and that the contact set is finite.) `ι_j` is replaced by the fixed number `ι' = min(ι,r')`, and `τ_j` by `τ = c_3ι'`; note that `c_3 = r_1/100 < 1/1000`. Since `Λ_{1,j} -> 0`, F.(0.1) is true for `ι'` and large `j`. The assumption `min_Σu_j < θ` is used only in the last lines of Section F.5.

*Section F.2* does not use the separation. F.(2.3), F.(2.4) hold for all `z ∈ Σ`.

*Lemma F.3* holds for `0 < r <= τ` and all `x ∈ Σ` with `D_{2r}(x) ⊂ Σ'`; as `2τ < r'/500`, these are at least all `x ∈ Σ'_{r'/8}`. All points of `Σ` and all normal geodesics that are considered in its proof start in `D_{2r}(x)`: (s1) is used for pairs `(p,y)` with `p ∈ D_r(x)`, `y ∈ ∂M`, and (s2) for points of `D_r(x)`. *Lemma F.4* does not use the separation.

*Proposition F.5* is replaced by the following statement: *for every `k_* ∈ (0,k_{**}]` there is `j(k_*)` such that `K(z,t) < k_*` for `z ∈ Σ'_{r'/2}`, `0 < t <= τ`, `j >= j(k_*)`.* Suppose that this is false for `k_*`. Let `𝓑_j` be the set of pairs of Section F.4.1 (with `z ∈ Σ` and `τ` in place of `τ_j`). As in F.4.1 there are for infinitely many `j` pairs `(z_0,s_0) ∈ 𝓑_j` with `z_0 ∈ Σ'_{r'/2}`, and `s_0 -> 0` for `j -> ∞`. We replace the choice F.(4.2) by the following one. If `(z_i,s_i) ∈ 𝓑_j` has been chosen, and if there is a pair `(z',s') ∈ 𝓑_j` with

(2.1) `d_Σ(z',z_i) <= L^{1/2}s_i` ,  `s' <= e^{-12/k_*}s_i` ,  `U(z',s') < ½U(z_i,s_i)` ,

then let `(z_{i+1},s_{i+1})` be such a pair; otherwise we stop. Since `U >= min_Σu_j > 0`, the procedure stops after finitely many steps, with a pair `(z,s) ∈ 𝓑_j` for which no pair (2.1) exists. Since `e^{-12/k_*} <= ½`, `d_Σ(z,z_0) <= 2L^{1/2}s_0 -> 0`. So `D_{r'/4}(z) ⊂ Σ'` for large `j`.
F.(4.2) is used only in the proof of Lemma F.6: there it is shown that, if the lemma is false, there is a pair `(x,t_2) ∈ 𝓑_j` with `d_Σ(x,z) <= L^{1/2}s`, `t_2 <= e^{-12/k_*}s` and `U(x,t_2) <= 2c_6U_* < ½U_*`, `U_* = U(z,s)`. This contradicts the choice of `(z,s)`. In the rest of Section F.4 discs of radii up to `τ` occur only in estimates on `Σ`, which do not use the separation (F.(4.5), Lemma F.4, the third condition in F.(4.1)). The separation is used only at distances from `z` that are at most `Ls` in `Σ`, or `CL^{1/2}s` in `M_j`, and `Ls -> 0`: (s1) for pairs `(p,y)`, `p ∈ D_{Ls}(z)`, `y ∈ ∂M`, and (s2) for points of `D_{Ls}(z)`. So the proof remains valid and leads to a contradiction.

*Section F.5.* So `sup{ K(z,t) : z ∈ Σ'_{r'/2}, 0 < t <= τ } -> 0`. As in F.5, Lemma F.4 (with `T = τ`, `Y = ∞`) shows that F.(3.1) holds for `y ∈ Σ'_{r'/2}`, `0 < t <= τ/4` with constants that tend to 0. If `x ∈ Σ'_{r'}`, then `D_{τ/4}(x) ⊂ Σ'_{r'/2}`. So Lemma F.3 with `r = τ/4` gives for every `η ∈ (0,1/100]` and large `j`: `ρ_η(x) >= c_5τ/4` for `x ∈ Σ'_{r'}`. Let `r_3 = c_5τ/8`. By the definition of `ρ_η`, `|S| + |∇log u| <= 2η/r_3` at `x`, and `|Rm| <= η/r_3²` on `𝒞_{r_3}(x)`. As `η` is arbitrary and `u_j <= C`, `S_j`, `ω_j`, `∇_Σu_j` tend to 0 uniformly on `Σ'_{r'}`. `|log u_j - log U(x,r_3)| <= η` at `x`; and `U(x,r_3) -> 1` uniformly by Lemma F.2(i), because `U(·,r_1) -> 1`, `Λ_{1,j} -> 0`, `ε_j -> 0`. So `u_j -> 1` uniformly on `Σ'_{r'}`. The bound for `A_s` follows from `∂_sA_s = A_s² - R_s`, `A_0 = A_F + S`, if `r_2 <= r_3` is small. ∎

## H.3 Proof of Theorem S

*The number `ϱ_0`.* `F_0` is injective on `B`. If `x ∈ B^1` and `F_0(x) ∈ Π`, then `F_0(q(x)) = QF_0(x) = F_0(x)` and `q(x) ∈ B^2`, a contradiction. So `F_0(B^1)` lies in one of the two open half spaces bounded by `Π`, and the vector `e` of Lemma H2 (for `F_0`) points into it. By (H4) `F_0(p_i^±) ∈ Π` and `p_i^± ∉ c`; let the notation be such that `p_i^+ ∈ Σ^1`, `p_i^- ∈ Σ^2`. The function `<F_0 - F_0(p_i^+),e>` is `>= 0` on the closure of `B^1` and vanishes at the boundary point `p_i^+ ∈ Σ^1`. So its differential there is a negative multiple of `n`, that is,

(3.1) `n_{F_0}(p_i^+) = -e` .

Let `ϱ_0 ∈ (0,½)` be so small that the discs `D_{6ϱ_0}(p_i^±)` are disjoint from each other and from `{x ∈ Σ : d_Σ(x,c) <= 2ϱ_0}`, and that `e^n <= -3/4` on `D_{6ϱ_0}(p_i^+)` for `F_0`.

Suppose that (a), or the first statement of (b), is false for some `ϱ <= ϱ_0` and `ι`, `θ`. Then there is a sequence F.(0.2) with symmetric `F_j -> F_0` and symmetric exteriors `(M_j,g_j,u_j)`, which are not flat, `m_j -> 0`, such that one of the following is true.
*Case (a):* `∫_{Σ\P_ϱ}u_j|S_j|²dA <= j^{-1}∫_Σu_j|S_j|²dA` for all `j`; and either `u_j >= θ` on `{d_Σ(x,c) <= ϱ}` for all `j`, or `∂M_j` is `ι`-separated at the points of this set for all `j`.
*Case (b):* `∂M_j` is `ι`-separated at the points of `Σ' = Σ \ ∪_i( D̄_ϱ(p_i^+) ∪ D̄_ϱ(p_i^-) )` for all `j`.
From now on the discs `D_r(p_i^±)`, the sets `P_r` and the distance from `c` are those of the fixed metric `γ_{F_0}`. (This is possible, and the boundaries of the discs do not matter: we may replace `ϱ` by a number that is larger by a factor `<= 6/5` for the discs, and by one that is smaller by such a factor for the neighbourhood of `c`.) The vector `e` and the components `Σ^1, Σ^2` are the same for all large `j`. Let

    ε_j² = ∫_Σ( u_j|S_j|² + ω_j² + |∇_Σu_j|² + w_j² )dA ,   v_j = w_j/ε_j ,  p_j = ω_j/ε_j ,  T_j = u_jS_j/ε_j .

`ε_j > 0`, and by Lemma F.1 `ε_j -> 0`, `u_j <= C`. We pass to subsequences. (`P_r` is defined as in the theorem, for every `r > 0`.)

*Step 1: weak limits.* `v_j` is bounded in `H^1(Σ)`, `p_j` and `T_j` are bounded in `L²(Σ)`; `m_j <= C∫u_j|S_j|² <= Cε_j²` (N.4.1). By N.(1.4) `∫_{M_j}|∇w_j|² <= C( ‖w_j‖² + sup|w_j|∫u_j|S_j|² + ‖w_j‖‖u_jS_j‖ ) <= Cε_j²`. By N.(1.1), N.(1.2)

(3.2) `div T_j = dp_j - A_{F_j}(∇v_j,·)` ,  `Δ_Σv_j + Hp_j = <T_j,A_{F_j}> + u_j|S_j|²/(2ε_j)` ,

and `∫u_j|S_j|²/ε_j <= ε_j -> 0`. So Step 3 of the proof of Lemma 1⁺ applies word for word (`ε_j` in place of `δ_j`): `v_j -> 0` strongly in `L²(Σ)`, and `∇v_j`, `p_j`, `T_j` tend to 0 weakly in `L²(Σ)`. Since `w_j` is harmonic and `O(|x|^{-1})`,

(3.3) `∫_{M_j}|∇v_j|² = -∫_Σv_jp_j dA -> 0` .

*Step 2: strong convergence away from the contact points.* We show that in both cases

(3.4) `∫_{Σ\P_{5ϱ}}( u_j|S_j|² + ω_j² + |∇_Σu_j|² + w_j² )dA = o(ε_j²)` ,  and `u_j >= θ' := min(θ,½)` on `{x ∈ Σ : d_Σ(x,c) <= ϱ/2}` for large `j` .

*Case (a).* `∫_{Σ\P_ϱ}|T_j|² <= sup u_j·ε_j^{-2}∫_{Σ\P_ϱ}u_j|S_j|² <= C/j -> 0`. Let `ζ ∈ C^∞(Σ)` be a cut-off function, `ζ = 1` on `Σ \ P_{3ϱ}`, `ζ = 0` on `P_{2ϱ}`. By (3.2)

    d(ζp_j) = p_jdζ + div(ζT_j) - T_j(∇ζ,·) + ζA_{F_j}(∇v_j,·) -> 0   in H^{-1}(Σ) ,

because `ζT_j -> 0` in `L²(Σ)`, and the other terms tend to 0 weakly in `L²(Σ)`. The mean value of `ζp_j` tends to 0, too; so `ζp_j -> 0` in `L²(Σ)`. By (3.2)

    ∫ζ²|∇v_j|² = -2∫ζv_j<∇ζ,∇v_j> - ∫ζ²v_j( <T_j,A_{F_j}> - Hp_j ) - ½∫ζ²w_ju_j|S_j|²/ε_j² -> 0 ,

because `v_j -> 0` in `L²(Σ)`, `|w_j| <= C`, and `ε_j^{-2}∫_{Σ\P_ϱ}u_j|S_j|² -> 0`. This is the first part of (3.4). The second part is an assumption, or, if `∂M_j` is `ι`-separated at the points of `{d_Σ(x,c) <= ϱ}`, it follows from Proposition H3 with `Σ' = {d_Σ(x,c) < ϱ}` and `r' = ϱ/3`; for large `j`, `Σ'_{ϱ/3}` contains the points with `d_Σ(x,c) <= ϱ/2`.

*Case (b).* By Proposition H3 with `r' = ϱ/2` (`Σ'_{ϱ/2} ⊃ Σ \ P_{2ϱ}` for large `j`): `w_j -> 0` uniformly on `Σ \ P_{2ϱ}`, and there are normal collars of a fixed width `r_2`, with bounded geometry, at the points of this set. Let `ζ ∈ C^∞(Σ)` be a cut-off function, `ζ = 1` on `Σ \ P_{3ϱ}`, `ζ = 0` on `P_{2ϱ}`. By (3.2)

    ∫ζ²|∇v_j|² = -2∫ζv_j<∇ζ,∇v_j> - ∫ζ²v_j( <T_j,A_{F_j}> - Hp_j ) - ½∫ζ²w_ju_j|S_j|²/ε_j² -> 0 ,

because `v_j -> 0` in `L²(Σ)`, the other factors in the first two integrals are bounded in `L²(Σ)`, and `w_j -> 0` uniformly on `supp ζ`, while `∫u_j|S_j|²/ε_j² <= 1`. Let `x ∈ Σ \ P_{4ϱ}`, and let `Z = ζ_x∂_s` with a cut-off function `0 <= ζ_x <= 1`, `ζ_x = 1` on `D_{r_2/4}(x)`, with support in `𝒞_{r_2/2}(x)`; we may assume `r_2 <= ϱ`, so `D_{r_2/2}(x) ⊂ Σ \ P_{3ϱ}`. Integrating `div( ½|∇v|²Z - Z(v)∇v ) = ½|∇v|²div Z - <∇_{∇v}Z,∇v>` (`v = v_j` is harmonic) over `M_j` we get

    ½|∫_Σζ_x( p_j² - |∇_Σv_j|² )dA| <= C∫_{M_j}|∇v_j|² -> 0 .

Since `|∇_Σv_j| -> 0` in `L²(Σ \ P_{3ϱ})`, and `Σ \ P_{4ϱ}` is covered by a finite number of discs `D_{r_2/4}(x)`, whose number does not depend on `j`, we get `p_j -> 0` in `L²(Σ \ P_{4ϱ})`. Let now `ζ = 1` on `Σ \ P_{5ϱ}`, `ζ = 0` on `P_{4ϱ}`. By (3.2)

    div(ζT_j) = T_j(∇ζ,·) + d(ζp_j) - p_jdζ - ζA_{F_j}(∇v_j,·) -> 0   in H^{-1}(Σ) ,

since `ζp_j -> 0` in `L²`, and the other terms tend to 0 weakly in `L²`. `div` is elliptic and injective on trace-free symmetric tensors on the sphere; so `ζT_j -> 0` in `L²(Σ)`. As `u_j >= ½` on `Σ \ P_{2ϱ}` for large `j`, this proves (3.4).

*Step 3: the contact points.* We apply Lemma H2 to `(M_j,g_j,u_j)` with `U = ∪_iD_{5ϱ}(p_i^+) ⊂ Σ^1`; for large `j`, `e^n <= -½` on `U`. Let `ξ` be a cut-off function, `ξ = 1` on `c`, with support in `{x ∈ Σ^1∪c : d_Σ(x,c) <= ϱ/2} ⊂ Σ \ P_{5ϱ}`. There `|S_j|² <= u_j|S_j|²/θ'`. By (1.4), (1.5) and (3.4)

    ¼∫_Uu_j|S_j|²dA <= ½∫_{Σ^1\U}u_j|S_j|²dA + C∫_{supp ξ}( w_j² + |S_j|² + ω_j² + |∇_Σu_j|² )dA = o(ε_j²) .

`u_j` and `S_j` are invariant under `q`, and `q(p_i^+) = p_i^-`. So the same is true for the discs `D_{5ϱ}(p_i^-)`, and with (3.4)

(3.5) `∫_Σu_j|S_j|²dA = o(ε_j²)` .

*Step 4: contradiction.* By (3.5) and `u_j <= C`, `T_j -> 0` strongly in `L²(Σ)`. By (3.2) `dp_j -> 0` in `H^{-1}(Σ)` (`A_{F_j}(∇v_j,·) -> 0` there, because `v_j -> 0` in `L²`), and the mean value of `p_j` is `4πm_j/(ε_j|Σ|) <= Cε_j`; so `p_j -> 0` in `L²(Σ)`. By (3.2) and (3.5)

    ∫_Σ|∇v_j|² = -∫_Σv_j( <T_j,A_{F_j}> - Hp_j )dA - ½∫_Σw_ju_j|S_j|²/ε_j² dA -> 0 .

So `1 = ε_j^{-2}∫_Σ( u_j|S_j|² + ω_j² + |∇_Σu_j|² + w_j² )dA -> 0`, a contradiction. This proves (a) and the first statement of (b). If `M` is flat, then `m_ADM(g) = 0`, and by Theorem 1 `F` is injective on `B̄`. ∎

*Remark (the general case).* The symmetry of `M` is used only for Lemma H1 and for the passage from `p_i^+` to `p_i^-` in Step 3, that is, essentially for a surface `T` between the two sheets on which the Gauss-Bonnet theorem gives (1.1). For a static vacuum exterior without symmetry a stable minimal surface between the sheets would be a substitute for `T`; we do not know how to find one and how to control it. Away from the contact points the hypothesis of separation at a fixed scale is used only in Proposition H3.

---

# Part I. The energy of an exterior that attains the infimum is concentrated at the contact points

Reading: (S) and (U). Sections I.1-I.5 treat orientable exteriors; as in Parts D-F only (E) is used there. Exteriors with (U) that are not orientable are treated in Section I.6. Corollary C(b), (c) is for reading (S), (d) and (e) for (S) and (U). N.(1.1), Lemma N.3, … are the formulas and lemmas of Part D, F.(6.3), … those of Part F, H.(3.2), … those of Part H; "P.3.4" is Section 3.4 of the proof of Theorem P.

## I.0 Statement

Let `F_0: B̄ -> R³` be a smooth immersion that is injective on `B`, but not on `B̄`, with `H > 0` and with a finite contact set, `F_0(p_i^+) = F_0(p_i^-) = y_i`, `i = 1,…,k` ((H1), (H2) of Section D.0.2). *The contacts may be degenerate*, and no symmetry is assumed. As in Part H, `P_ϱ = ∪_i( D_ϱ(p_i^+) ∪ D_ϱ(p_i^-) ) ⊂ ∂M`. Let `r > 0` be a common collar radius for all immersions near `F_0`, and let `h(F) = h_r(F)` be the overlap depth of Theorem P; `h(F) > 0` if and only if `F` is not injective on `B`.

**Theorem C.** *Let `ϱ, η ∈ (0,1)` and `C_1 >= 1`. There is a neighbourhood `𝒱` of `F_0` in `C^∞(B̄,R³)` with the following property. Let `F ∈ 𝒱` be not injective on `B`, and let `(M,g,u)` be a static vacuum exterior of `F` with (S) or (U) (`M` orientable or not) such that `m_ADM(g) <= C_1h(F)²`. Then*

(0.1) `∫_{∂M\P_ϱ}u|S|²dA <= η∫_{∂M}u|S|²dA` .

Nothing is assumed about `u`, about the curvature, or about the separation of `∂M`.

**Corollary C.** *Let `F_d -> F_0` in `C^∞` be a family as in Theorem Q, with overlap of depth `>= c_1d`, and with a limit `F_0` as above.*
(a) *For all `ϱ, η ∈ (0,1)` there is `d_1 > 0` such that for `0 < d < d_1` every static vacuum exterior of `F_d` that attains `m_S(F_d)` satisfies (0.1). The same is true for `m_U(F_d)`.*
(b) *Let `F_d`, `F_0` be symmetric as in Corollary S, and let `ϱ ∈ (0,ϱ_0]`, `ι, θ ∈ (0,1]`. There is `d_1 > 0` such that for `0 < d < d_1` the infimum `m_S(F_d)` is not attained by any symmetric static vacuum (S)-exterior that satisfies the condition of Theorem S(a) near the curve `c`, that is: `u >= θ` on `{x ∈ ∂M : d_{∂M}(x,c) <= ϱ}`, or `∂M` is `ι`-separated at the points of this set.*
(c) *In the situation of (b) let `q ∈ (2,∞]`, `K >= 1`. There is `d_1 > 0` such that for `0 < d < d_1` the infimum `m_S(F_d)` is not attained by any symmetric static vacuum (S)-exterior with `‖A_M‖_{L^q} <= exp(K/d)` on `{x ∈ ∂M : d_{∂M}(x,c) <= 2ϱ}`.* (Proof: Section I.7.)
(d) *(No symmetry.) Suppose that the contacts of `F_0` are nondegenerate, and let `q ∈ (2,∞]`. There is `c > 0` such that for all `K >= 1`, `ϱ ∈ (0,1)` and `0 < d < d_1(K,ϱ)` neither `m_S(F_d)` nor `m_U(F_d)` is attained by a static vacuum exterior (with (S), (U) respectively) with `‖A_M‖_{L^q(P_ϱ)} <= exp(c/d)` and `‖A_M‖_{L^q(∂M)} <= exp(K/d)`.* (Proof: Section I.7.)
(e) *(The lapse degenerates close, in `M`, to a contact point; readings (S) and (U), no symmetry.) Suppose that the contacts of `F_0` are nondegenerate, and let `ι, θ ∈ (0,1)`. There is `d_1 > 0`: for `0 < d < d_1` neither `m_S(F_d)` nor `m_U(F_d)` is attained by a static vacuum exterior (with (S), (U) respectively) with `u >= θ` at all points of `∂M` whose distance in `M` from the contact points `p_i^±` is less than `ι`. So if static vacuum exteriors `(M_j,g_j,u_j)` attain the infimum for a sequence `d_j -> 0`, then there are points `x_j ∈ ∂M_j` with `d_{M_j}(x_j,{p_i^±}) -> 0`, `u_j(x_j) -> 0`, and with `‖A_{M_j}‖_{L^q(D_ϱ(x_j))} > exp(c/d_j)` for every `q ∈ (2,∞]`, `ϱ ∈ (0,1)` and large `j` (`c = c(q)` as in (d)).* (Proof: Section I.8.)

*Proof.* (a) By Theorems P and Q, `0 < m_S(F_d) <= Cd² <= Cc_1^{-2}h(F_d)²`; the same is true for `m_U`. Apply Theorem C. (b) Let `c_S` be the constant of Theorem S(a), and let `d` be so small that `F_d ∈ 𝒱` and `m_S(F_d) <= m_0` there, and that (a) is true for `ϱ` and `η = c_S/2`. Suppose that such an exterior attains `m_S(F_d)`, and let `Λ = ∫_{∂M}u|S|²dA`. Then `c_SΛ <= ∫_{∂M\P_ϱ}u|S|²dA <= ½c_SΛ`, so `Λ = 0`, and `m_ADM(g) = 0` by N.4.1. This contradicts `m_S(F_d) > 0`. ∎

So in a static vacuum exterior that attains the infimum for a small overlap almost the whole energy `∫u|S|²` lies in small discs around the contact points, where the two sheets press on each other. For symmetric exteriors Theorem S(a) says that this is impossible if the boundary is regular near the one curve `c`, which for the bent tube is the boundary of the cross-section in the middle of the tube, far away from the contact point.

*Idea.* By the static equation, the force `½∫ρu|S|²n dA` on a part of `∂M` (`ρ` a cut-off function) is an integral over the region where `ρ` changes, and the integrand is *quadratic* in `∇u` and in the derivatives of three almost parallel vector fields (Lemma I3). Such fields exist on all of `B̄ ∪ M`: the gradients of the harmonic map that was used for Theorem P. They are controlled by the mass alone, without any regularity of `∂M`. So the force is at most `C(m + √mε)`, `ε²` the total energy on `∂M`. If `ρ` is a function of the position in `R³`, this gives no information at a contact point, where two points with opposite normals have the same position; but away from the contact points it bounds the energy. Since `m <= C_1h²`, it remains to see that `h = o(ε)` (Lemma I2): if the normalised data tend to 0 weakly, then the harmonic map is a rigid motion up to `o(ε)`, and a rigid motion does not remove an overlap.

## I.1 The sequence

Suppose that Theorem C is false for `ϱ, η, C_1`. Then there are `F_j -> F_0` in `C^∞`, not injective on `B`, and static vacuum exteriors `(M_j,g_j,u_j)` of `F_j` with (S) or (U) such that `m_j <= C_1h_j²`, `h_j = h(F_j)`, and

(1.1) `∫_{Σ\P_ϱ}u_j|S_j|²dA > η∫_Σu_j|S_j|²dA` .

`h_j -> 0`, because `F_0` is injective on `B` (and the `F_j` are injective on balls of a fixed radius). So `m_j -> 0`; and `m_j > 0` by Theorem P. After passing to a subsequence either all `M_j` are orientable, or none of them is. Until the end of Section I.5 we suppose that they are orientable. So this is a sequence F.(0.2). (Here and in the parts of Parts D-F that are quoted below the contacts may be degenerate; only `H > 0` and the finiteness of the contact set are used.) We pass to subsequences and often omit `j`. Let `ε_j`, `v_j`, `p_j`, `T_j` be as in Section H.3, and `Λ_j = ∫_Σu_j|S_j|²dA`. Step 1 of H.3 uses neither the symmetry nor the cases (a), (b) there. It gives

(1.2) `ε_j -> 0`, `u_j <= C`, `m_j <= Cε_j²`; `v_j -> 0` in `L²(Σ)`; `∇_Σv_j`, `p_j`, `T_j` tend to 0 weakly in `L²(Σ)`; `∫_{M_j}|∇w_j|² = o(ε_j²)` .

Moreover

(1.3) `ε_j² <= CΛ_j` :

otherwise `Λ_j = o(ε_j²)` for a subsequence; this is H.(3.5), and Step 4 of H.3, which uses only H.(3.2), H.(3.5) and (1.2), leads to a contradiction.

Let `û_j = u_j` on `M_j`, and on `B` let `û_j` be the `b_j`-harmonic function with the boundary values `u_j`. Then `0 < û_j <= C`, and

(1.4) `‖∇û_j‖_{L²(N_j)} <= Cε_j` ,

because `‖∇û_j‖_{L²(B)} <= C‖w_j‖_{H^1(Σ)} <= Cε_j`.

*The almost parallel fields.* Let `ℓ = ℓ_j`, `P_{ac}`, `f = |P|`, `χ = ζ(f)`, `G_{0.2}`, `X_a = χ∇ℓ_a`, `c_a = c_a^j` and the affine maps `𝖤 = 𝖤_j -> id` be as in Section N.2 and F.6.2. As `ζ` is constant on `[0,0.1]` and `0` on `[0.2,∞)`, `χ` and `X_a` are smooth on `N_j`. By F.(6.3)-(6.5) and Lemma N.3(ii)

(1.5) `|X_a| <= 1.2` ,  `∫_{N_j}( |∇X_a|² + |∇χ|² ) <= Cm_j` ,  `‖χf‖_{L^6(N_j)} <= Cm_j^{1/2}` ,

(1.6) `‖X_a - c_a‖ + ‖χ - 1‖ + ‖χmin(1,|ℓ - 𝖤F_j|)‖ <= Cm_j^{1/2}`  in `L²(B)` and in `L^4(Σ)` ,  `‖X_a - c_a‖_{H^1(B)} + ‖χ - 1‖_{H^1(B)} <= Cm_j^{1/2}` .

Hence

(1.7) `vol( B ∩ {χ < 1} ) <= Cm_j³` ,

because on this set `|χ - 1| >= ½` or `χf >= 0.05`, and the sixth powers of the norms of `χ - 1` in `L^6(B)` and of `χf` in `L^6` are `<= Cm_j³`. (As in F.6.2, `ℓ`, `∇ℓ_a`, `P_{ac}` belong to the smoothed metric `ĝ_j`, everything else to `ḡ_j`; the smoothing parameter can be chosen, for given `j`, such that all errors that come from the difference of the two metrics and of their connections are `<= m_j²`, and, if `h_j > 0`, such that `C_0δ_j < h_j/8` with the constant `C_0` of Lemma 1 of Part A for `(M_j,g_j)` and `F_j`; this is possible, because `h_j` depends only on `F_j`. The last condition is used only in Lemma I2. We do not mention these errors any more.)

## I.2 The normalised connection tends to 0

**Lemma I1.** *For a subsequence, `ε_j^{-1}∇X_a -> 0` weakly in `L²(B)` for `a = 1,2,3`. So there are `b_j`-parallel fields `c'_a = c'^j_a` on `B̄` with `c'_a -> e_a` and `‖X_a - c'_a‖_{L²(B)} = o(ε_j)`.*

*Proof.* By Lemma N.3(iv) and its proof, for `Φ ∈ C_c(R³)`

(2.1) `∫_{N_j∩G_{0.2}}Φ(ℓ) -> ∫_{R³}Φdy` ,  `∫_{M_j∩G_{0.2}}Φ(ℓ) -> ∫_{W_0}Φdy` ,  `vol(G_{0.2}\G_{0.1}) -> 0` ,  `W_0 = R³ \ F_0(B̄)` .

For `Y ∈ C_c^∞(R³)` put `Θ_{a;bc}(Y) = ε_j^{-1}∫_{N_j}Y(ℓ)<∇_{X_c}X_a,X_b>dvol` (the integrand is 0 where `χ = 0`). By (1.5), (2.1) and `m_j <= Cε_j²`, `limsup|Θ_{a;bc}(Y)| <= C‖Y‖_{L²(R³)}`. So for a subsequence there are `θ_{a;bc} ∈ L²(R³)` with `Θ_{a;bc}(Y) -> ∫Yθ_{a;bc}dy` for all `Y`.
The following terms tend to 0 (for fixed `Y`): `ε_j^{-1}∫|Y(ℓ)||∇χ| <= Cε_j^{-1}m_j^{1/2}vol(G_{0.2}\G_{0.1})^{1/2}`, in the same way `ε_j^{-1}∫_{{χ<1}}|Y(ℓ)||∇X|`, and `ε_j^{-1}∫|Y(ℓ)|χf(|∇X| + χf) <= Cε_j^{-1}m_j`. We call them negligible.

(i) *`θ_{a;bc} = θ_{a;cb}`.* `<∇_{X_c}X_a,X_b> = X_c(χ)<∇ℓ_a,X_b> + χ∇²ℓ_a(X_c,X_b)`; the first term is negligible.

(ii) *`Σ_cθ_{a;cc} = 0`* (this is not needed below)*.* `Σ_cX_c⊗X_c` differs from `χ²g^{-1}` by `O(χ²f)`. So `Σ_c<∇_{X_c}X_a,X_c> = χ²div X_a + O(χf|∇X|)`, and `div X_a = <∇χ,∇ℓ_a>`, because `ℓ_a` is harmonic. All this is negligible.

(iii) *There are `k_{ab} ∈ L^6(R³)` with `∂_ck_{ab} = θ_{a;bc} + θ_{b;ac}` in the sense of distributions on `R³`.* Let `G_{ab} = <X_a,X_b> - χ²δ_{ab} = χ²P_{ab}`. By (1.5), (2.1) and `m_j <= Cε_j²`, for a subsequence `ε_j^{-1}∫_{N_j}χY(ℓ)G_{ab} -> ∫Yk_{ab}` with `k_{ab} ∈ L^6(R³)`. Now `<∇_{X_c}X_a,X_b> + <∇_{X_c}X_b,X_a> = X_c(G_{ab}) + 2χX_c(χ)δ_{ab}`, and `X_c`, `G_{ab}` are Lipschitz on `N_j`; so

    Θ_{a;bc}(Y) + Θ_{b;ac}(Y) = o(1) - ε_j^{-1}∫_{N_j}G_{ab}{ X_c(Y(ℓ)) + Y(ℓ)div X_c }dvol .

The last term is negligible, and `X_c(Y(ℓ)) = χ∂_cY(ℓ) + χΣ_dP_{cd}∂_dY(ℓ)`, where the second part is negligible, too. So the right side tends to `-∫k_{ab}∂_cY`.

(iv) *`Σ_c∂_cθ_{a;bc} = 0` in the sense of distributions on `R³`.* We use the weak form N.(4.1) of the Ricci tensor for `X = X_a` and the field `𝖸 = Y(ℓ)ûX_b`, and divide by `ε_j`. `∇𝖸 = ûd(Y(ℓ))⊗X_b + Y(ℓ)dû⊗X_b + Y(ℓ)û∇X_b`. So

    tr(∇X_a∘∇𝖸) = û<∇_{X_b}X_a,∇(Y(ℓ))> + O( |∇X|(|∇û| + |∇X|) ) ,

and `ε_j^{-1}∫|∇X|(|∇û| + |∇X|) <= Cε_j^{-1}m_j^{1/2}(ε_j + m_j^{1/2}) -> 0`. By N.(2.4), (1.4), (1.5) `‖χ(û - 1)‖_{L^6(N_j)} <= C(‖∇û‖_{L²} + ‖∇χ‖_{L²}) -> 0`, and `û` is bounded; so we may replace `û` by 1 in the first term, and `∇(Y(ℓ)) = Σ_d∂_dY(ℓ)∇ℓ_d` by `Σ_d∂_dY(ℓ)X_d` (the difference is negligible). Hence `ε_j^{-1}∫tr(∇X_a∘∇𝖸) -> Σ_d∫∂_dYθ_{a;db}dy`. The function `div X_a = <∇χ,∇ℓ_a>` vanishes outside `G_{0.2}\G_{0.1}`, so `ε_j^{-1}∫|div X_a div𝖸| <= Cε_j^{-1}‖∇χ‖_{L²}( vol(G_{0.2}\G_{0.1})^{1/2} + ‖∇û‖_{L²} + ‖∇X‖_{L²} ) -> 0`. The right side of N.(4.1), divided by `ε_j`, is

    ε_j^{-1}∫_{M_j}Y(ℓ)∇²w(X_a,X_b)dvol - ∫_ΣY(ℓ)T_j(X_a^T,X_b^T)dA ,

because `uRic = ∇²w`. On `Σ`, `Y(ℓ)X_a⊗X_b` converges in `L²(Σ)` (Lemma N.3(iii)), and `T_j -> 0` weakly; so the second term tends to 0. Since `∇²w(X_a,X_b) = X_a<∇w,X_b> - <∇w,∇_{X_a}X_b>`, the first term is

    -∫_ΣY(ℓ)<X_a,ν>( p_j<ν,X_b> + <∇_Σv_j,X_b> )dA - ε_j^{-1}∫_{M_j}{ <∇w,X_b>div(Y(ℓ)X_a) + Y(ℓ)<∇w,∇_{X_a}X_b> }dvol -> 0 ,

by (1.2). So `Σ_d∫∂_dYθ_{a;db} = 0` for all `Y`, and (iv) follows with (i).

By (iii) and (iv), `Δk_{ab} = 0` on `R³`; as `k_{ab} ∈ L^6(R³)`, `k_{ab} = 0`. So `θ_{a;bc} = -θ_{b;ac}`, and with (i): `θ_{a;bc} = -θ_{b;ac} = -θ_{b;ca} = θ_{c;ba} = θ_{c;ab} = -θ_{a;cb} = -θ_{a;bc}`. So `θ = 0`.

Let `ψ ∈ C_c^∞(B)`. `F_0` is a diffeomorphism from `B` onto the open set `F_0(B)`; let `Y = ψ∘F_0^{-1}` on `F_0(B)`, `Y = 0` elsewhere. By (2.1) `∫_{M_j∩G_{0.2}}Y(ℓ)² -> 0`, so `M_j` contributes `o(1)` to `Θ_{a;bc}(Y)`. On `B`, `Y(ℓ) -> ψ` and `X_b -> e_b` in measure (Lemma N.3), and all these functions are bounded. So `ε_j^{-1}∫_Bψ<∇_{e_c}X_a,e_b> -> ∫Yθ_{a;bc} = 0`. As `ε_j^{-1}∇X_a` is bounded in `L²(B)`, this proves the first statement. By (1.6) `ε_j^{-1}(X_a - c_a)` is bounded in `H^1(B)`; for a subsequence it converges weakly in `H^1(B)` and strongly in `L²(B)`, and the limit is parallel. This is the second statement. ∎

## I.3 The overlap is small compared with the energy

**Lemma I2.** *`h_j = o(ε_j)`, so `m_j = o(ε_j²)`, for the subsequence of Lemma I1.*

*Proof.* Suppose that `h_j >= κ_0ε_j` for infinitely many `j`, `κ_0 ∈ (0,1]`. Let `h' = h_j/2`; there are `p ≠ q` in `B` with `F_j(p) = F_j(q)` and distances `>= h'` from `∂B`. Let `L = (L^1,L^2,L^3)`, `L^a` an affine function of `F_j` whose gradient is `c'_a`; the constant terms are chosen below.

*Balls of a fixed size.* *For every `t > 0`, `vol{x ∈ B : χ(x) = 0 or |ℓ(x) - L(x)| > tε_j} -> 0`.* Let `q_a = ε_jχarctan( (ℓ_a - L^a)/ε_j )`; we choose the constant term of `L^a` such that `∫_Bq_a = 0`. Then `|dq_a| <= 2ε_j|∇χ| + |X_a - χc'_a|`, so `‖dq_a‖_{L²(B)} = o(ε_j)` by (1.5), Lemma I1 and (1.7), and the Poincaré inequality gives `‖q_a‖_{L²(B)} = o(ε_j)`. This proves the claim.

*Small balls.* We use P.3.1-P.3.4 for the metric `ĝ_j` (the map `u` there is `ℓ`, and `m_δ` is `m̂_j <= 2m_j`): the region `E`, on which `ℓ` is injective, the good balls `D` and the affine maps `T_D = A_D∘F_j + c_D`. Let `s_0 ∈ (0,r/2)` be fixed. If `dist(p,∂B) >= s_0`, let `D_* = D_{s_0/2}(p)`; otherwise `p = Φ(y,t_p)` with `h' <= t_p < s_0`, and we put `D_* = D_{s_0/2}(Φ(y,s_0))`. For large `j`, `m̂_j` is as small as we like compared with `h'`, since `m_j <= C_1h_j²` and `h_j -> 0`; so the chains of P.3.4 from the first ball to `D_{h'/2}(p)` consist of good balls, and we may insert `D_*` in the chain. As in the proof of the claim in P.3.4, the part of the chain from `D_*` to `D_{h'/2}(p)`, whose radii decrease geometrically, gives

    |T_{D_{h'/2}(p)} - T_{D_*}| <= C(m_js_0)^{1/2}   on D_{h'/2}(p) ,

with a constant that does not depend on `s_0` and `j`. Next, `|T_{D_*} - L| = o(ε_j)` on `D_*` and on `D_{h'/2}(p)`, for fixed `s_0`: `A_{D_*}` is the mean value of `dℓ` (extended by 0 outside `E`) over `D_*`, `|dℓ| <= 1.01` on `E`, and the volumes of `D_*\E` and of `D_*∩{χ < 1}` are `<= Cm_j³` (P.3.2 and (1.7)), so `|A_{D_*} - dL| = o(ε_j)` by Lemma I1; and `c_{D_*}` is a median of `ℓ - A_{D_*}∘F_j` on `D_*∩E`, which differs from the constant term of `L` by `o(ε_j)` by the first part of the proof. Together, on `D_{h'/2}(p)`

    |T_{D_{h'/2}(p)} - L| <= o(ε_j) + C(m_js_0)^{1/2} <= o(1)h_j/κ_0 + C(C_1s_0)^{1/2}h_j .

We fix `s_0` such that the last term is `<= h_j/1000`. By P.(3.5) `|ℓ - T_{D_{h'/2}(p)}| <= C(m_jh')^{1/2} = o(h_j)` on `D_{h'/2}(p)∩E` outside a set of volume `<= 10^{-4}(h'/2)³`. So for large `j`, `|ℓ - L| <= h_j/500 = h'/250` on a subset of `D_{h'/2}(p)∩E` whose volume is at least `0.99vol(D_{h'/2}(p))`, and the same is true for `q`. Now the end of P.3.5, with `L` in place of `T_0` and `h'` in place of `h`, shows that `ℓ` is not injective on `E`, a contradiction. (`D_{h'/2}(p)` and `D_{h'/2}(q)` are disjoint, have the same image under `F_j`, hence under `L`, and the differential of `L` is close to an isometry.) So `h_j = o(ε_j)`, and `m_j <= C_1h_j²`. ∎

## I.4 The force on a part of the boundary

For a vector field `Z` along `Σ` with values in `TN_j` let `𝖷(Z) = uS(Z^T) - ωZ^T + Z^n∇_Σu`, where `Z = Z^T + Z^nν`. If `e` is a constant vector of `R³`, regarded as a field along `Σ` by means of `dF_j`, then by the proof of Lemma H2

(4.1) `div 𝖷(e) = ½u|S|²<e,n>` .

**Lemma I3.** *Let `ρ_* ∈ C_c^∞(R³)`. Then* `|∫_Σ(ρ_*∘F_j)u_j|S_j|²n_j dA| <= C( m_j + m_j^{1/2}ε_j )` *with a constant that depends on `ρ_*`, but not on `j`.* (The condition `m_j <= C_1h_j²` is not needed for this lemma.)

*Proof.* We fix the orientation of `N_j` for which `F_j` preserves the orientation. Let `(a,b,c)` be a cyclic permutation of `(1,2,3)`, and on `M_j` and on `B̄`

    Z = X_a × X_b ,   κ = ½( <∇X_a,X_b> - <∇X_b,X_a> )  (a 1-form) ,   α = <∇u × Z, · >  (on M_j) .

Let `ρ_0 ∈ C_c^∞(R³)`, `ρ = ρ_0(ℓ)` on `G_{0.3}`. The constants `C` below depend on `ρ_0` only through `‖ρ_0‖_{C²}`. All forms below contain `X_a` or `X_b` as a factor and are extended by 0 outside `G_{0.2}`; `|∇ρ| <= C` on `G_{0.3}`, and the supports are compact, because `ℓ` is proper on the closure of `G_{0.2}`. We write `O(·)` for terms that are bounded by a constant times the argument.

*The differentials.* For a 2-form `β` let `β(Y,Y') = <W,Y × Y'>`; then `dρ∧β = <∇ρ,W>dvol`. Since `dκ(Y,Y') = <R(Y,Y')X_a,X_b> + O(|∇X|²|Y||Y'|)`, and in dimension 3 `<R(Y,Y')A,A'> = (Ric - ½Rg)(Y × Y',A × A')`, we have with `R = 0`

(4.2) `dρ∧dκ = { Ric(Z,∇ρ) + O(|∇X|²) }dvol`  on `M_j` ,   `dρ∧dκ = O(|∇X|²)dvol`  on `B` .

`dα` corresponds to `curl(∇u × Z) = ∇u div Z - Z Δu + ∇_Z∇u - ∇_{∇u}Z`, so

(4.3) `dρ∧dα = { ∇²u(Z,∇ρ) + O(|∇u||∇X|) }dvol`  on `M_j` .

`∇²u = uRic`, and `|κ| <= C|∇X|`. Hence

    d( (α - uκ)∧dρ ) = dρ∧( dα - udκ ) - du∧κ∧dρ = O( |∇u||∇X| + u|∇X|² )dvol   on M_j ,
    d( -ûκ∧dρ ) = -dû∧κ∧dρ - ûdρ∧dκ = O( |∇û||∇X| + û|∇X|² )dvol   on B .

*Stokes' theorem.* We integrate the first line over `M_j` and the second over `B`. `Σ` is the boundary of `M_j` with the outer normal `-ν`, and the boundary of `B` with the outer normal `ν`. Let `κ^M`, `κ^B` be the restrictions of `κ` to `Σ` from the two sides. So by (1.4), (1.5)

(4.4) `|∫_{(Σ,-ν)}( α - u(κ^M - κ^B) )∧dρ| <= C∫_{N_j}( |∇û||∇X| + |∇X|² )dvol <= C( m_j^{1/2}ε_j + m_j )` .

*The integrand on `Σ`.* For a tangent vector `t` of `Σ` and a field `X = X^T + X^nν` that is smooth on both sides and continuous across `Σ`,

    ∇^M_tX - ∇^B_tX = X^nS(t) - S(t,X^T)ν = ( ν × S(t) ) × X .

So `(κ^M - κ^B)(t) = <(ν × S(t)) × X_a,X_b> = <ν × S(t),Z>`. For a 1-form `β` on `Σ`, `β∧dρ` is, for the orientation given by `-ν`, equal to `β(ν × ∇_Σρ)dA`. Since `S` is symmetric and trace-free, `ν × S(ν × t) = S(t)`. Therefore

    α(ν × ∇_Σρ) = <∇u × Z,ν × ∇_Σρ> = ω<Z^T,∇_Σρ> - Z^n<∇_Σu,∇_Σρ> ,
    u(κ^M - κ^B)(ν × ∇_Σρ) = uS(∇_Σρ,Z^T) ,

and the integrand in (4.4) is `-<𝖷(Z),∇_Σρ>dA`. So

(4.5) `|∫_Σ<𝖷(Z),∇_Σρ>dA| <= C( m_j^{1/2}ε_j + m_j )` .

*Replacing `X_a` by `c_a` and `ℓ` by `𝖤F_j`.* `<𝖷(Z),∇_Σρ>` is linear in `Z⊗∇_Σρ`, with coefficients that are bounded by `C(u|S| + |ω| + |∇_Σu|)`, whose norm in `L²(Σ)` is `<= Cε_j`. `∇_Σρ = Σ_d∂_dρ_0(ℓ)∇_Σℓ_d`. By (1.6) the norm in `L²(Σ)` of the difference between `Z⊗∇_Σρ` and `(c_a × c_b)⊗Σ_d∂_dρ_0(𝖤F_j)c_d^T` is at most

    C‖ |1 - χ| + Σ_d|X_d - c_d| + χmin(1,|ℓ - 𝖤F_j|) ‖_{L²(Σ)} <= Cm_j^{1/2} .

`c_d` is the gradient of `𝖤^d∘F_j`, so the last sum is `∇_Σ(ρ_0∘𝖤∘F_j)`; and `e = c_a × c_b` is a constant vector of `R³` (by means of `dF_j`). With (4.5) and (4.1)

    |½∫_Σ(ρ_0∘𝖤∘F_j)u|S|²<e,n>dA| = |∫_Σ<𝖷(e),∇_Σ(ρ_0∘𝖤∘F_j)>dA| <= C( m_j^{1/2}ε_j + m_j ) .

We take `ρ_0 = ρ_*∘𝖤^{-1}`, which is bounded in `C²` independently of `j`. The three vectors `e` that belong to the three cyclic permutations tend to the standard basis. ∎

## I.5 End of the proof of Theorem C

For large `j`, `Σ\P_ϱ` is contained in the compact set `K = {x ∈ Σ : x ∉ D_{ϱ/2}(p_i^±) for all i}` (discs for the metric `γ_{F_0}`). Let `z ∈ K`. The point `F_0(z)` has no other preimage in `B̄`: `F_0(B)∩F_0(∂B) = ∅`, since `F_0` is injective and open on `B`; and `z` is not a contact point. So there is `r_z > 0` such that `<n_0(x),n_0(z)> > ¾` for all `x ∈ Σ` with `|F_0(x) - F_0(z)| < 3r_z`. Let `ρ_z ∈ C_c^∞(R³)`, `0 <= ρ_z <= 1`, `ρ_z = 1` on the ball with centre `F_0(z)` and radius `r_z`, `ρ_z = 0` outside the ball with radius `2r_z`. For large `j`, `<n_j,n_0(z)> >= ½` on the support of `ρ_z∘F_j`. So by Lemma I3 and Lemma I2

    ½∫_Σ(ρ_z∘F_j)u_j|S_j|²dA <= |∫_Σ(ρ_z∘F_j)u_j|S_j|²n_jdA| <= C( m_j + m_j^{1/2}ε_j ) = o(ε_j²) .

A finite number of the balls with centre `F_0(z)` and radius `r_z/2` covers `F_0(K)`; so for large `j` the sum of the corresponding functions `ρ_z∘F_j` is `>= 1` on `K`, and with (1.3) `∫_Ku_j|S_j|²dA = o(ε_j²) = o(Λ_j)`. This contradicts (1.1). ∎

*Remark (a form without the hypothesis on the mass).* The hypothesis `m <= C_1h²` is used only in Lemma I2. Without it the argument proves: *for every `ϱ ∈ (0,1)` there are `m_0, C_ϱ > 0` and a neighbourhood `𝒱` of `F_0` such that for every `F ∈ 𝒱` and every static vacuum exterior `(M,g,u)` of `F` with (S) or (U), and with `m = m_ADM(g) <= m_0`*

(5.1) `∫_{∂M\P_ϱ}u|S|²dA <= C_ϱ( m + (mΛ)^{1/2} )` ,  `Λ = ∫_{∂M}u|S|²dA` .

Otherwise there are `F_j -> F_0` and such exteriors with `m_j -> 0`, for which the left side is larger than `j` times the bracket on the right; let the `M_j` be orientable (for the other case see Section I.6). Then `S_j ≠ 0`, so `M_j` is not flat, `m_j > 0` by Theorem 1, and this is a sequence F.(0.2). (1.2), (1.3) and Lemma I3 hold for a subsequence, and the covering argument above gives `∫_Ku_j|S_j|²dA <= C( m_j + m_j^{1/2}ε_j ) <= C( m_j + (m_jΛ_j)^{1/2} )`, a contradiction. By N.4.1 `m <= CΛ`. So the energy away from the contact points is a small part of the whole if `m` is small compared with `Λ`; Lemmas I1 and I2 show that this is the case if `m <= C_1h²` and `F` is close to `F_0`.

## I.6 Exteriors with (U) that are not orientable

Suppose now that no `M_j` is orientable. We use the notation of Section G.1: the orientation covering `π_o: N̂ -> N_j` with the deck transformation `𝔱`, the copies `B̂_1, B̂_2` of `B̄`, the index `l` of the condition (c′) and the other index `l'`, the sets `Ĝ_τ` and `G_τ = π_o(Ĝ_τ)`, and the objects `ℓ, P, f` on `G_{0.3}` and `χ, X_a` on `N_j`. By Lemma G2 the statements of Section D.2 hold for `N_j`. By the introduction of Part G and the paragraph after Lemma G2 the same is true for the other statements of Parts D-F that are quoted above. Steps 1 and 4 of H.3 use, besides identities and estimates on `Σ` and the divergence theorem on `M_j`, only Lemma F.1 and Step 3 of the proof of Lemma 1⁺ (with Lemmas N.4 and N.5), which are valid by Lemma G2 and the introduction of Part G. The identity (4.1) holds at every point of `Σ` by N.(1.1) and N.(1.2), for every static vacuum exterior. Theorem P is true for (U). So Section I.1 remains valid (the numbers `δ_j` belong to the sequence of Lemma 2′ of Section A.4, and the conditions after (1.7) can be satisfied, because they hold for all small `δ`).

*The other copy.* Let `f̂ = min(f,0.2)` on `Ĝ_{0.2}` and `f̂ = 0.2` on the rest of `N̂`. As in the proof of Lemma G3, `f̂ = 0.2` on `B̂_{l'}` outside a set whose volume tends to 0, and `∫_{B̂_{l'}}|∇f̂|² <= Cm_j`. (This part of that proof uses only Lemma G1, Lemma G2 with the proof of (ii), and N.(2.2); it needs neither a lower bound for `u_j` nor the condition that the contacts are not degenerate.) So by the Poincaré inequality (for functions that vanish on more than half of a ball) and the trace inequality

(6.1) `‖0.2 - f̂‖_{L²(∂B̂_{l'})} <= Cm_j^{1/2}` .

By Lemma G1 every point of `G_{0.2}` has exactly one lift in `Ĝ_{0.2}`. Let `B^- ⊂ B∩G_{0.2}` and `Σ^- ⊂ Σ∩G_{0.2}` be the sets of the points whose lift in `Ĝ_{0.2}` lies in `B̂_{l'}`.

*Lemma I1.* The proof uses scalar products, the statements of Section D.2 and the identity N.(4.1) for densities, but no orientation. It remains valid.

*Lemma I2.* The first part of the proof (balls of a fixed size) concerns functions on `B ⊂ N_j` and remains valid. For the second part we use, as in Section A.4, the region `E ⊂ N̂` for the end `ℰ_1`, and we take all balls in the copy `B̂_l`, with the map `F_j∘π_o`; the first ball of the chains has the centre `x̂_l` over the point `x_0` of (c′). It is shown in Section A.4 that Sections A.3.2-A.3.5 remain valid. On `E` we have `|dℓ - Id| <= 10^{-2}`, so `f < 0.1`; since `E` is connected and contains the end `ℰ_1`, it follows that `E ⊂ Ĝ_{0.1}`. So for a ball `D ⊂ B̂_l` the points of `π_o(D∩E)` do not belong to `B^-`, and at these points `χ = 1`, and `ℓ` and `X_a = ∇ℓ_a` are the values at the lift in `D∩E`. Therefore the estimates of the mean value `A_{D_*}` and of the median `c_{D_*}` follow from Lemma I1 and from the first part of the proof, as before, because they concern only points of `D_*∩E`, apart from a set of volume `<= Cm_j³`. So the lemma remains true.

*Lemma I3.* All differential forms in the proof vanish outside `G_{0.2}`, and `G_{0.3}` is diffeomorphic, by `π_o`, to an open subset of the orientable manifold `N̂`. We orient `N̂` such that `F_j∘π_o` preserves the orientation on `B̂_l`; this gives an orientation of `G_{0.3}`, and we apply Stokes' theorem on `G_{0.3}∩M_j` and on `G_{0.3}∩B` with this orientation. The identities at points and the estimates (4.2)-(4.4) remain true. `𝔱` reverses the orientation of `N̂` and interchanges `B̂_l` and `B̂_{l'}`. So at the points of `B^-` and `Σ^-` the orientation of `G_{0.3}` is the opposite of the standard one, for which `F_j` preserves the orientation, and at the other points of `B∩G_{0.2}` and `Σ∩G_{0.2}` it is the standard one. The integrand `<𝖷(Z),∇_Σρ>` in (4.5) is linear in `Z = X_a × X_b`, and it depends on the orientation only through this vector product. So, if we now define `Z` along `Σ` with the standard orientation, we get (4.5) with an additional factor `-1` in the integrand on `Σ^-`. There the integrand is at most `C( u|S| + |ω| + |∇_Σu| )χ`, and `χ = ζ(f) <= C(0.2 - f)`, because `ζ(0.2) = 0`. By (6.1) the integral over `Σ^-` is at most `Cε_jm_j^{1/2}`; so (4.5) is also true without the factor. The rest of the proof remains unchanged.

Section I.5 does not use an orientation. So Theorem C, Corollary C(a) and (5.1) are true for all static vacuum exteriors with (U) as in these statements. ∎

## I.7 The lapse away from the contact points, and Corollary C (c), (d)

Here the distances, the discs `D_ϱ(z)` and the norms on `∂M` are those of the metric `γ`, and `F_0` is as in Theorem C.

**Lemma I4.** *Let `q ∈ (2,∞]`, `K >= 1`, `ϱ, η ∈ (0,1)`. There are `m_0 > 0` and a neighbourhood `𝒱` of `F_0` in `C^∞` with the following property. Let `F ∈ 𝒱`, let `(M,g,u)` be a static vacuum exterior of `F` with (S) or (U) (`M` orientable or not) and with mass `m ∈ (0,m_0]`, and let `z ∈ ∂M` be a point whose distance from every point `p_i^±` is at least `2ϱ`. If*

(7.1) `‖A_M‖_{L^q(D_ϱ(z))} <= exp( K m^{-1/2} )` ,

*then `u(z) >= 1 - η`.*

*Proof.* We may assume `q < ∞`: if (7.1) holds for `q = ∞`, then it holds for `q = 4` and `K + 1`, if `m` is small. Suppose that the lemma is false. Then there are `F_j -> F_0`, static vacuum exteriors `(M_j,g_j,u_j)` of `F_j` with `m_j > 0`, `m_j -> 0`, and points `z_j ∈ Σ` as in the lemma, for which (7.1) holds and `u_j(z_j) < 1 - η`. This is a sequence F.(0.2); that the contacts may be degenerate does not matter for the statements that we quote (see Section I.1), and for exteriors with (U) that are not orientable see Part G and Section I.6. Let `f_j = u_j|S_j|²`, `Λ_j = ∫_Σf_jdA`. By Lemma F.1 `u_j <= C` and `Λ_j -> 0`. So by (5.1)

(7.2) `∫_{Σ\P_ϱ}f_jdA <= C_ϱ( m_j + (m_jΛ_j)^{1/2} ) = o( m_j^{1/2} )` .

The disc `D_ϱ(z_j)` does not meet `P_ϱ`. Let `r_1` be the radius in Lemma F.12 and `r = min(ϱ,r_1)`. The representation F.(7.1) of the lapse is valid here: its proof uses only Lemma F.1 and Lemma F.2 (i), that is, the equation for `Δ_Σu` on the sphere `Σ`, and nothing about the contacts. It says

    1 - u_j(z_j) = (1/4π)∫_{D_{r_1}(z_j)}f_j log( r_1/d_Σ(·,z_j) )dA + o(1) .

We show that the integral tends to 0; this is a contradiction. Let `L = (2K+1)q/(q-2)` and `δ_j = exp( -Lm_j^{-1/2} )`.

- On `D_{r_1}(z_j) \ D_r(z_j)` the logarithm is at most `log(r_1/r)`; so this part is `<= CΛ_j = o(1)`.
- On `D_r(z_j) \ D_{δ_j}(z_j)` the logarithm is at most `log(r_1/δ_j) <= Lm_j^{-1/2}`. So by (7.2) this part is at most `Lm_j^{-1/2}·o( m_j^{1/2} ) = o(1)`.
- On `D_{δ_j}(z_j)` we use Hölder's inequality with the exponents `q/2` and `q' = q/(q-2)`. We have `f_j <= C|S_j|² <= C( 1 + |A_{M_j}|² )`, and `∫_{D_δ}( log(r_1/d_Σ(·,z_j)) )^{q'}dA <= C∫_0^δ( log(r_1/s) )^{q'}s ds <= C_qδ` for `δ <= r_1/2`. So by (7.1) this part is at most

      C( 1 + ‖A_{M_j}‖²_{L^q(D_ϱ(z_j))} )( C_qδ_j )^{(q-2)/q} <= C_q exp( 2Km_j^{-1/2} )exp( -(2K+1)m_j^{-1/2} ) -> 0 . ∎

So for every fixed `K`: if `m <= m_0(K)`, the lapse can be smaller than `1 - η` at a boundary point `z` with distance `>= 2ϱ` from the contact points only if `‖A_M‖_{L^q(D_ϱ(z))} > exp( Km^{-1/2} )`. (For points `z` near the contact points (7.2) is not available. If the contacts are nondegenerate, we have instead the bound `∫_{∂M}u|S|²dA <= Cm^{1/2}` of Theorem N⁺⁺ (b); with it the same proof works for all `z ∈ ∂M`, but only with one small constant `c = c(q,η) > 0` in place of `K`. Heuristically the order `m^{1/2}` of this bound is the right one, see Section F.6.)

**Corollary C (c).** *Let `F_d`, `F_0` be symmetric as in (b), and let `ϱ ∈ (0,ϱ_0]`, `q ∈ (2,∞]`, `K >= 1`. There is `d_1 > 0` such that for `0 < d < d_1` the infimum `m_S(F_d)` is not attained by any symmetric static vacuum (S)-exterior with*

(7.3) `‖A_M‖_{L^q({x ∈ ∂M : d_{∂M}(x,c) <= 2ϱ})} <= exp( K/d )` .

*Proof.* Suppose that such an exterior attains `m = m_S(F_d)`. By Theorems P and Q `0 < m <= C_2d²`, `C_2 >= 1`; so `exp(K/d) <= exp( K'm^{-1/2} )` with `K' = KC_2^{1/2}`. Let `z ∈ ∂M`, `d_{∂M}(z,c) <= ϱ`. By the choice of `ϱ_0` in Section H.3, and since `γ_{F_d} -> γ_{F_0}`, for small `d` the distance of `z` from the points `p_i^±` is at least `2ϱ`; and `D_ϱ(z)` is contained in the set in (7.3). So by Lemma I4, with `K'` and `η = ½`, `u(z) >= ½` if `d` is small. So this exterior satisfies the condition of (b) with `θ = ½`, and for small `d` this contradicts (b). ∎

So, if symmetric static vacuum (S)-exteriors attain `m_S(F_d)` for a sequence `d -> 0`, then `d·log‖A_M‖_{L^q} -> ∞` on every fixed neighbourhood of the curve `c`, for every `q > 2`. This holds also for small neighbourhoods of `c`, which are far away from the contact points.

**Corollary C (d) (no symmetry).** *Suppose that the contacts of `F_0` are nondegenerate (as in Theorem N⁺), and let `F_d -> F_0` in `C^∞` be as in Theorem Q, with overlap of depth `>= c_1d`. Let `q ∈ (2,∞]`. There is `c > 0` such that for all `K >= 1` and `ϱ ∈ (0,1)` there is `d_1 > 0` with the following property. For `0 < d < d_1` the infimum `m_S(F_d)` is not attained by any static vacuum (S)-exterior, and `m_U(F_d)` is not attained by any static vacuum (U)-exterior, with*

(7.4) `‖A_M‖_{L^q(P_ϱ)} <= exp( c/d )` and `‖A_M‖_{L^q(∂M)} <= exp( K/d )` .

*Proof.* We may assume `q < ∞`: for `q = ∞` take half of the constant `c` that belongs to `q = 4`, and apply the case `q = 4` with `K + 1` instead of `K`; the factor `|∂M|^{1/4}` is absorbed if `d` is small. By Theorem Q the infimum `m` satisfies `m <= C_2d²` for small `d`, `C_2 >= 1`; it is positive by Theorem P. By Proposition F.11 (for (U) see Theorem G) a static vacuum exterior that attains it satisfies `Λ = ∫_{∂M}u|S|²dA <= C_{11}m^{1/2} <= C_3d`, `C_3 = C_{11}C_2^{1/2}`, if `d` is small. Put `L_0 = π/C_3` and `c = L_0(q-2)/(4q)`; these numbers do not depend on `K` and `ϱ`.
Suppose that for some `K`, `ϱ` there are `d_j -> 0` and exteriors `(M_j,g_j,u_j)` of `F_{d_j}` that attain the infimum and satisfy (7.4). This is a sequence F.(0.2) (for exteriors with (U) see Part G). We show that `u_j >= ½` on `∂M_j` for large `j`. Then, by Theorem N⁺ with `θ = ½`, `M_j` is flat, which contradicts `m_j > 0`.
(i) *Points `z ∉ P_{ϱ/2}`.* The distance of `z` from the points `p_i^±` is at least `2·(ϱ/4)`, and `exp(K/d_j) <= exp( KC_2^{1/2}m_j^{-1/2} )`. So Lemma I4 (with `ϱ/4`, `KC_2^{1/2}` and `η = ½`) gives `u_j(z) >= ½` for large `j`.
(ii) *Points `z ∈ P_{ϱ/2}`.* Then `D_{ϱ/2}(z) ⊂ P_ϱ`. Let `r = min(ϱ/2,r_1)` and `δ_j = exp(-L_0/d_j)`. We use F.(7.1) at the point `z` and divide the disc `D_{r_1}(z)` as in the proof of Lemma I4. The part outside `D_r(z)` gives `o(1)`. The part `D_r(z) \ D_{δ_j}(z)` gives at most `(1/4π)(L_0/d_j)Λ_j <= L_0C_3/4π = ¼`. By Hölder's inequality and (7.4) the part `D_{δ_j}(z)` gives at most

    C( 1 + ‖A_{M_j}‖²_{L^q(P_ϱ)} )( C_qδ_j )^{(q-2)/q} <= C_q exp( (2c - L_0(q-2)/q)/d_j ) = C_q exp( -2c/d_j ) -> 0 .

So `u_j(z) >= ¾ - o(1)`, uniformly for `z ∈ P_{ϱ/2}`. ∎

In Corollary N⁺⁺ the bound `exp(c/d)` was needed on the whole of `∂M`. Now let static vacuum exteriors `(M_j,g_j,u_j)` attain the infimum for a sequence `d_j -> 0`, with nondegenerate contacts of `F_0`, and let `q > 2` and `ϱ ∈ (0,1)` be fixed. Then, after passing to a subsequence, `‖A_{M_j}‖_{L^q(P_ϱ)} > exp( c/d_j )` for all `j`, with a constant `c` that does not depend on `ϱ`; or `d_j·log‖A_{M_j}‖_{L^q(∂M_j\P_ϱ)} -> ∞`. (If the first inequality fails for all large `j`, then (d) gives `‖A_{M_j}‖_{L^q(∂M_j\P_ϱ)} >= exp(K/d_j) - exp(c/d_j)` for every `K > c` and large `j`.)

## I.8 A condition near the contact points only: Corollary C (e)

In this section `d_M` is the distance in `(M,g)`; discs in `∂M = Σ` and `P_ϱ` are those of `γ`. "E.(2.1)", "Lemma E.2", … are the formulas and lemmas of Part E. [Label added during the preparation of this submission: Theorem C′, and with it Corollary C (e), is argued, not proved in full: Step 2 of the proof localises Sections E.2-E.5 by a list of changes that is not written out.]

**Theorem C′.** *Let `F_0` satisfy (H1), (H2) of Part E (`H > 0`, nondegenerate contacts), with the contact pairs `(p_i^+,p_i^-)`, `i = 1,…,k`, and let `ι, θ ∈ (0,1)`, `C_1 >= 1`. There is a neighbourhood `𝒱` of `F_0` in `C^∞` with the following property. If `F ∈ 𝒱` is not injective on `B`, then there is no static vacuum exterior `(M,g,u)` of `F` with (S) or (U), with `m_ADM(g) <= C_1h(F)²` and with*

(8.1) `u(x) >= θ` for all `x ∈ ∂M` with `d_M(x,{p_1^±,…,p_k^±}) < ι` .

Nothing is assumed about the other points of `∂M`. The distance in (8.1) is the distance in `M`; so (8.1) is a condition on all parts of `∂M` that come close to the contact points in `M`.

**Corollary C (e).** *Let `F_d -> F_0` in `C^∞` be as in Theorem Q, with overlap of depth `>= c_1d`, where `F_0` is as in Theorem C (in particular `H > 0`) and has nondegenerate contacts.*
(1) *For all `ι, θ ∈ (0,1)` there is `d_1 > 0` such that for `0 < d < d_1` neither `m_S(F_d)` nor `m_U(F_d)` is attained by a static vacuum exterior (with (S), (U) respectively) that satisfies (8.1).*
(2) *Let static vacuum exteriors `(M_j,g_j,u_j)` of `F_{d_j}` attain `m_S(F_{d_j})`, or `m_U(F_{d_j})`, for a sequence `d_j -> 0`. Then there are points `x_j ∈ ∂M_j` with*

(8.2) `d_{M_j}(x_j,{p_1^±,…,p_k^±}) -> 0` ,  `u_j(x_j) -> 0` ,

*and for all `q ∈ (2,∞]`, `ϱ ∈ (0,1)` and `j >= j(q,ϱ)` also `‖A_{M_j}‖_{L^q(D_ϱ(x_j))} > exp( c_q/d_j )`, where `c_q = L_0(q-2)/(4q)` for `q < ∞` is the constant in the proof of Corollary C (d), and `c_∞ = c_4/2`.* *Hence for all `ι, θ, ϱ ∈ (0,1)` and `q ∈ (2,∞]` there is `d_1 > 0` such that for `0 < d < d_1` every static vacuum exterior (with (S), (U) respectively) that attains `m_S(F_d)` or `m_U(F_d)` has a point `x ∈ ∂M` with `d_M(x,{p_1^±,…,p_k^±}) < ι`, `u(x) < θ` and `‖A_M‖_{L^q(D_ϱ(x))} > exp( c_q/d )`* (otherwise a sequence of counterexamples with `d_j -> 0` contradicts the first part of (2)).

*Proof of Corollary C (e) from Theorem C′.* (1) If such an exterior attains the infimum `m`, then `0 < m <= Cd² <= C_1h(F_d)²` with `C_1 = max(1,Cc_1^{-2})` (Theorems P, Q). For small `d` this contradicts Theorem C′. (2) Let `n >= 2`. By (1) with `θ = ι = 1/n` there is `j_n` such that for `j >= j_n` (8.1) is false: there is a point `x ∈ ∂M_j` with distance `< 1/n` from `{p_i^±}` in `M_j` and with `u_j(x) < 1/n`. We may take `j_n` strictly increasing, and choose such a point `x_j` for `j_n <= j < j_{n+1}` (and `x_j ∈ ∂M_j` arbitrary for `j < j_2`). This gives (8.2). The `(M_j,g_j,u_j)` form a sequence F.(0.2), and `Λ_j = ∫_{∂M_j}u_j|S_j|²dA <= C_3d_j` by Proposition F.11 (for (U) see Part G, Theorem G, and Section I.6). For the last statement we may assume `q < ∞`: if it fails for `q = ∞`, then `‖A_{M_j}‖_{L^4(D_ϱ(x_j))} <= C exp(c_4/(2d_j)) <= exp(c_4/d_j)` for infinitely many `j`. Suppose that `‖A_{M_j}‖_{L^q(D_ϱ(x_j))} <= exp(c_q/d_j)` for infinitely many `j`. Part (ii) of the proof of (d) can be applied to any point `z ∈ ∂M_j` in place of a point of `P_{ϱ/2}`, with the disc `D_ϱ(z)` in place of `D_{ϱ/2}(z) ⊂ P_ϱ` and `r = min(ϱ,r_1)`: it uses only F.(7.1) at `z`, `Λ_j <= C_3d_j`, and the bound for `A_M` on this disc. So `u_j(x_j) >= ¾ - o(1)` for these `j`, in contradiction to (8.2). ∎

*Remark.* (8.1) holds for example if for some `ϱ ∈ (0,1)` `u >= θ` on `P_ϱ` and if the points of `∂M \ P_ϱ` have at least the distance `ι` in `M` from `P_{ϱ/2}` (which is possible only for `ι <= ϱ/2`, if `P_ϱ ≠ ∂M`).

*Proof of Theorem C′.* Suppose that the theorem is false. Then there are `F_j -> F_0`, not injective on `B`, and static vacuum exteriors `(M_j,g_j,u_j)` of `F_j` with (8.1) and `m_j <= C_1h(F_j)² -> 0`; `m_j > 0` by Theorem P. This is a sequence F.(0.2). (For exteriors with (U), orientable or not, see Part G and Section I.6.) As before `w = u - 1`, `ω = u_ν`, `S = A_M - A_F`; let `Λ_j = ∫_Σu_j|S_j|²dA > 0` and, as in Lemma F.1,

    δ_j² = ∫_Σ( u_j|S_j|² + ω_j² + |∇_Σu_j|² + w_j² )dA -> 0 ,   u_j <= C .

Also `∫_{M_j}|∇u_j|² = -∫_Σw_jω_j <= δ_j²`.

**Step 1: `δ_j² <= CΛ_j`.** Otherwise `Λ_j/δ_j² -> 0` for a subsequence. Let `v_j = w_j/δ_j`, `p_j = ω_j/δ_j`, `T_j = u_jS_j/δ_j`. Then `‖T_j‖²_{L²} <= CΛ_j/δ_j² -> 0`. By N.4.1 `m_j <= CΛ_j`. Step 3 of the proof of Lemma E.1 uses `u >= θ` only for the boundedness of `T_j` and for `<T_j,S_j> -> 0` in `L¹(Σ)`; here `∫|<T_j,S_j>| = Λ_j/δ_j -> 0`. So it gives `v_j -> 0` in `L²(Σ)` and `∇v_j, p_j ⇀ 0` weakly in `L²(Σ)`. By N.(1.1) `dp_j = div T_j + A_F(∇v_j,·) -> 0` in `H^{-1}(Σ)`, and the mean value of `p_j` is `4πm_j/(|Σ|δ_j) -> 0`; so `p_j -> 0` in `L²(Σ)`. By N.(1.2)

    ∫_Σ|∇v_j|² = -∫_Σv_j( ½<T_j,S_j> + <T_j,A_F> - Hp_j )dA <= CΛ_j/δ_j² + o(1) -> 0 ,

because `|v_j<T_j,S_j>| = |w_j|u_j|S_j|²/δ_j²`. So `1 = δ_j^{-2}∫_Σ( u_j|S_j|² + ω_j² + |∇u_j|² + w_j² ) -> 0`, a contradiction.

**Step 2: decay near the contact points.** *There are `β > 0` and `C` (which may depend on the sequence) such that for a subsequence and for all small `ε > 0`*

(8.3) `limsup_{j->∞} δ_j^{-2}∫_{P_ε}u_j|S_j|²dA <= Cε^{2β}` .

This is the result of Sections E.2-E.5. We show that these sections are local. [Label added during the preparation of this submission: this step is argued by the list of changes (a)-(f) below, not written out in full.] Let `ϱ = ι/2`, and for `0 < t <= 1` let `𝒰(t) = {q ∈ M_j : d_M(q,P_{ϱ/2}) < tι/2}`, `𝒰 = 𝒰(1)`. Since `d_M <= d_{∂M}` on `∂M`, the points of `𝒰` have distance `< ι/4 + ι/2 < ι` from `{p_i^±}` in `M_j`; so by (8.1) `u_j >= θ` on `Σ∩𝒰`. With `e = |S|² + ω² + |∇_Σu|²` and `E(x,r)` as in E.(1.4)

(8.4) `∫_{Σ∩𝒰}e dA <= θ^{-1}δ_j² -> 0` ,  `E(x,r) <= C(1 + r^{-1})δ_j²` if `B_r(x) ⊂ 𝒰` .

This replaces E.(1.5). The lower bound for `u` is used in Sections E.2-E.5 only at boundary points that lie in the region under consideration, and in the slabs `𝒮(D)` and the collars `𝒞_{c_0G(x)}(x)` over such points, where `u` is constant on each fibre up to a factor close to 1 (Lemmas E.2 (ii), E.3 (iii)). The bound `u <= C` holds on `M_j`. The constants of Sections E.2-E.5 (`r_0`, `κ(ε)`, `t_0`, `K_1`, …) now depend also on `ι`. The facts about the harmonic map that are used (Section 2 of Part D, Lemma N.3) do not need a lower bound for `u`. The following changes are needed.

(a) *The function `G`.* On `𝒰` let, instead of E.(2.1),

    G(x) = min{ r_0 , c_1d_M(x,M_j\𝒰) , inf_{y∈Σ}( a(y) + c_1d_M(x,y) ) } ,   r_0 <= c_1ι/100 .

Here `c_1 = 1/100` as in Part E. `G > 0` on `𝒰`, `G` has the Lipschitz constant `c_1`, and `G <= a` on `Σ∩𝒰`. Points `y ∉ 𝒰` do not matter in the infimum, because `c_1d_M(x,y) >= c_1d_M(x,M_j\𝒰)` for them. On `𝒰(¾)` the second term is `>= c_1ι/8 > r_0`, so there `G` is the function of Part E.

(b) *Lemma E.2 holds for `x ∈ Σ∩𝒰`.* In Step 1 of its proof the points `p_j` are chosen in `Σ∩𝒰`, with `ρ_j(p_j)/G_j(p_j) <= 2 inf_{Σ∩𝒰}ρ_j/G_j`. (For fixed `j` the function `ρ_j` is bounded below by a positive number.) After multiplication of all lengths by `ρ_j(p_j)^{-1}` we have `G_j(p_j) -> ∞`, hence `d_M(p_j,M_j\𝒰) -> ∞`. So for every `λ` the ball `B_λ(p_j)` is contained in `𝒰` for large `j`; there `u_j >= θ` on `Σ`, `a_j >= G_j -> ∞`, and `∫e -> 0`. Steps 2-5 concern only such balls. In Step 6 the sets `𝒞_{2c_0}(x_j)` (lengths multiplied by `G_j(x_j)^{-1}`) are contained in `𝒰`.

(c) *Section E.2.2.* If `x ∈ Σ∩𝒰(½)` and `G(x) < r_0`, the infimum is attained at a point `y` with `d_M(x,y) <= r_0/c_1 <= ι/100`; so `y ∈ 𝒰(¾)`, `y` is tight, and Lemma E.3, E.(2.3), E.(2.4) hold with the same proofs, which concern balls `B_{45a(y)}(y) ⊂ 𝒰`. The same is true for E.(2.5), if `D_{2ϱ'}(y) ⊂ 𝒰(½)` and `ϱ'` is small compared with `ι`. In the last remark of Section E.2.2 we use the form `∫_Uf∘σ dA <= 3∫_{σ(U)}f dA`, which is what its proof gives. If `U ⊂ 𝒰(½)` and `a_j < ι/100` on `U`, then `σ(U) ⊂ Σ∩𝒰`; so for `f = e` the right side is at most `3θ^{-1}δ_j²` by (8.4).

(d) *Section E.3.* Lemmas E.4, E.7, E.8, E.9 are statements about a given disc; they hold if the disc and the slab over it lie in `𝒰`. *Lemma E.5 holds for `x ∈ Σ∩𝒰(¼)`.* In its proof the minimum of `a_j` over the set of all tight points with `a_j <= κ'`, `|∇a_j| >= ε` must be replaced by a weighted minimum. Let `B_j` be the set of the tight points `y ∈ Σ∩𝒰(½)` with `a_j(y) <= κ'`, `|∇a_j(y)| >= ε`, and `D(y) = min{ 1 , d_M(y,M_j\𝒰(½)) }` (so `D >= ι/16` on `𝒰(3/8)`). We claim that `a_j` is bounded below on `B_j∩𝒰(3/8)` by some `κ'' > 0`; this implies the lemma as in Part E, because the point `y` at which the infimum for `x ∈ 𝒰(¼)` is attained belongs to `𝒰(3/8)` (we take `κ'' <= c_1ι/100`). If the claim is false, then (for a subsequence) `μ_j = inf_{B_j}a_j/D -> 0`. The infimum is attained at some `y_j ∈ B_j`, because for fixed `j` `a_j` has a positive lower bound and `D -> 0` at the boundary of `𝒰(½)`. In the old scale `a_j(y_j) = μ_jD(y_j) <= μ_j -> 0`. Multiply lengths, also `D`, by `a_j(y_j)^{-1}`. Then `a_j(y_j) = 1`, `D(y_j) = μ_j^{-1} -> ∞`, `D` has the Lipschitz constant 1, and for `y ∈ B_j` with `d_M(y,y_j) <= λ`

    a_j(y) >= D(y)/D(y_j) >= 1 - λμ_j .

Let `λ = 100/ε` and `U_j = {x ∈ Σ : d_M(x,y_j) < λ/2, G_j(x) < 1 - 2λμ_j}`. For `x ∈ U_j` the infimum is attained at a point `y` with `d_M(x,y) <= 1/c_1 = 100 < λ/2` (`ε < ½`) and `a_j(y) <= G_j(x) < 1 - λμ_j`. So `D(y) >= μ_j^{-1} - λ > 0`, `y ∈ 𝒰(½)`, `y` is tight with `a_j(y) <= κ'` in the old scale, and `y ∉ B_j`. Hence `|∇a_j(y)| < ε`, and `y = x` by E.(2.4). So all points of `U_j` are tight, `a_j = G_j` and `|∇a_j| < ε` on `U_j`, and for `z ∈ U_j` with `d_M(z,y_j) <= λ/4` the disc `D_r(z)` with `r = min( (1 - 2λμ_j - a_j(z))/ε , λ/4 )` is contained in `U_j`. Since `λμ_j -> 0`, and the points that occur in the rest of the proof have distance `<= 2/ε < λ/4` from `y_j`, this rest is unchanged.

*Lemma E.6 holds for `x ∈ Σ∩𝒰(1/8)`*, with the same proof: it uses Lemma E.5 on `D_r(x_j)` with `r <= min( κ(ε)/(2c_1) , ι/16 )`, which is contained in `𝒰(¼)`, and the harmonic map. It holds also for points of `Σ∩𝒰(1/8)` that are far away, in `Σ`, from the contact points, because the pairs `(p_i^±,p_i^∓)` are the only contact pairs of `F_0` on `Σ`; so for these points `G_j >= κ`.

(e) *Section E.4.* Lemmas E.10, E.12, E.13 hold for `x, y ∈ Σ∩𝒰(1/16)`, if `t_0` is small compared with `ι`: in the proofs only points with distance `<= 10t_0` from the given point occur, and E.(1.5) is used only in the form (8.4). Proposition E.11 is a statement about discs on which (TS) holds. If no `M_j` is orientable, Step 2 of its proof uses Lemma G3, which is needed only for `x ∈ Σ∩𝒰(1/8)`. Its proof holds for these `x` (with `r` small compared with `ι`), because it uses Lemmas E.3, E.5, E.6 only near `x_j`. One can also use the second way at the end of Section G.2, which needs no lower bound for `u`.

(f) *Section E.5.* Let `ϱ_1 <= ϱ/8` and `4R_0 < ϱ_1`. All points `x` in this section lie in the discs `D_{ϱ_1}(p_i^±) ⊂ P_{ϱ/2} ⊂ 𝒰(1/16)`, and the slabs over them have a height that tends to 0 with `R_0`. In Step 2 of the proof of Lemma E.16 and in the proof of E.(5.14) the integral `∫_Σe dA` can be replaced by `∫_{D_{4R_0}(x_*)}(e + e∘σ)dA`, because only annuli around `x_*` and their images under `σ` occur; by (8.4) it is at most `Cδ_j² -> 0`. Moreover `J_N <= ∫_{M_j}|∇u_j|² <= δ_j²`. So Lemmas E.14-E.16 and Proposition E.18 hold with the present `δ_j`.

In Case (B) of Section E.5, E.(5.15) with `2ε` in place of `ϱ`, `ε <= R_0/16`, gives (8.3) for the discs around `p_i^±` (`x_{*,j} -> p_i^+`, `σ(x_{*,j}) -> p_i^-`, and `σ` is almost an isometry near `x_{*,j}`). In Case (A) `G_j >= κ > 0` on `D_{ϱ_1}(p_i^±)`, and Lemma E.12 with a fixed radius `s <= min(t_0,ϱ_1)`, `K_1s² <= κ`, and (8.4) gives `∫_{D_ε(p_i^±)}e dA <= C_s ε^{2β'}δ_j²`. As `u|S|² <= Ce`, this proves (8.3).

**Step 3: conclusion.** Let `ε > 0`. By Theorem C with `ε` in place of `ϱ` and `η = ½`, for large `j`

    Λ_j <= 2∫_{P_ε}u_j|S_j|²dA <= 2( Cε^{2β} + o(1) )δ_j² <= C'( ε^{2β} + o(1) )Λ_j ,

by (8.3) and Step 1, where `C'` does not depend on `ε`. Since `Λ_j > 0`, this is a contradiction if `ε` is small. ∎

So, if for a sequence `d_j -> 0` of small overlaps with nondegenerate contacts static vacuum exteriors attain the infimum, then there are points `x_j ∈ ∂M_j` whose distance in `M_j` from the contact points tends to 0 and at which the lapse tends to 0; nothing is assumed about `∂M_j`. (We do not claim that `u_j(p_i^±) -> 0`, nor that these points converge to contact points in `∂M`: they may lie on a part of `∂M_j` that is far away in `∂M_j`.)

---

# References

Opened by the run or by our first run on PC-6437 (arXiv versions; the run's copies of the sources are not part of this submission):

- [A19] M. T. Anderson, *Recent progress and problems on the Bartnik quasi-local mass*, arXiv 1903.03822, <https://arxiv.org/abs/1903.03822>. Source of the problem (Section 4).
- [A2] M. T. Anderson, *The Bartnik quasi-local mass conjectures*, arXiv 2308.01202, <https://arxiv.org/abs/2308.01202>. The well-known mass formula in Part D, 4.1, stands in its Introduction (after Conjecture I).
- [AH] Z. An, L.-H. Huang, *Strict Stability of the ADM Mass and Static Vacuum Extensions*, arXiv 2609.28101, <https://arxiv.org/abs/2609.28101>. A step in the proof of its Theorem 2 (the kernel of the linearised Bartnik boundary map at an embedded Euclidean domain consists of pure gauge variations) is the embedded case of Lemma 5 of Part D (for comparison; not used).
- [AJ19] M. T. Anderson, J. L. Jauregui, *Embeddings, immersions and the Bartnik quasi-local mass conjectures*, arXiv 1611.08755, <https://arxiv.org/abs/1611.08755>. Section 4 (the proof of its Theorem 1.2 and its Remark 4.4) is the argument of Theorem 1 in `theorem1.md`; its convention on surrounding horizons is reading (S).
- [DS] C. Dong, A. Song, *Stability of Euclidean 3-space for the positive mass theorem*, arXiv 2302.07414, <https://arxiv.org/abs/2302.07414>. Section 3 is used in Part A, Section 3; Theorem 1.4 is quoted for comparison. It builds on the proof of the positive mass theorem in [BKKS], which uses level sets of harmonic maps, a method of D. Stern (see the introduction of [DS]).
- [MOT] Y. Mao, S.-J. Oh, Z. Tao, *Initial data gluing in the asymptotically flat regime via solution operators with prescribed support properties*, arXiv 2308.13031, <https://arxiv.org/abs/2308.13031>. Lemmas 2.2, 2.3 are used in Part C.
- [ST02] Y. Shi, L.-F. Tam, *Positive mass theorem and the boundary behaviors of compact manifolds with nonnegative scalar curvature*, arXiv math/0301047, <https://arxiv.org/abs/math/0301047>. Used in `theorem1.md`.
- [A01] M. T. Anderson, *On stationary vacuum solutions to the Einstein equations*, arXiv gr-qc/0001091, <https://arxiv.org/abs/gr-qc/0001091>. Theorem 0.2, in the form of its Theorem 3.1 (`|Ric| <= K/ρ²` on the orbit space), is used in Parts E and F, (K1).
- [AKKLT] M. Anderson, A. Katsuda, Y. Kurylev, M. Lassas, M. Taylor, *Boundary regularity for the Ricci equation, geometric convergence, and Gel'fand's inverse boundary problem*, arXiv math/0211376, <https://arxiv.org/abs/math/0211376>. Used in Part E, (K2) and Lemma 8, and in Part F, Lemmas 3 and 8.
- [CDM] S. Conti, G. Dolzmann, S. Müller, *Korn's second inequality and geometric rigidity with mixed growth conditions*, arXiv 1203.1138, <https://arxiv.org/abs/1203.1138>. Theorem 1.1 (and the text before it: for one exponent `p = 2` it is due to Friesecke, James and Müller, for `1 < p < ∞` to Conti and Schweizer) is used in Part E, Proposition 11.
- [BS] R. Beig, R. M. Schoen, *On static n-body configurations in relativity*, arXiv 0811.1727, <https://arxiv.org/abs/0811.1727>. The argument of its Theorem 2.2 is used in Part H, Lemma H1.
- Physics Commons issue #16152 (accepted) with its materials, <https://github.com/OpenRSI-Foundation/physics-commons/issues/16152>; review issue #16837. Compared in Section 1.4 and, for Theorems P, Q and 2, in #18133 (`solution/comparison_16152.md` of its materials).
- Physics Commons issue #5950 (accepted, problem PC-6431) with its materials, <https://github.com/OpenRSI-Foundation/physics-commons/issues/5950>. Its Theorem 2.1 is the model of Part B; its Lemmas 4.3 and 4.5 are quoted in Parts A and B. It is an AI-produced and AI-checked Commons result.
- [Wh] B. White, *The maximum principle for minimal varieties of arbitrary codimension*, arXiv 0906.0189, <https://arxiv.org/abs/0906.0189>. Theorems 1 and 4 are used in Part B, Section 8.
- Physics Commons issues #18047 (accepted), <https://github.com/OpenRSI-Foundation/physics-commons/issues/18047>, materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437, and #18133 (accepted), <https://github.com/OpenRSI-Foundation/physics-commons/issues/18133>, materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/fd5fb3c2e11177b51d84eb3d39d0afee7d2949dc/PC-6437-P: our earlier submissions on PC-6437 (Theorems 1, 2, 3 and the weak reading; Theorems P, Q and the dichotomy). The references of Theorems 2 and 3 are listed in #18047, `solution/strict_v2.md`, Section 4.
- [BKKS] H. Bray, D. Kazaras, M. Khuri, D. Stern, *Harmonic functions and the mass of 3-dimensional asymptotically flat Riemannian manifolds*, arXiv 1911.06754, <https://arxiv.org/abs/1911.06754>. Theorem 1.2 (the mass inequality on the exterior region with Neumann conditions), used as quoted in [DS] and #5950; Proposition 2.1 and its proof (the definition of the exterior region), used in Part G.

Standard results used without opening a source: [Ba] expansion of harmonic functions on AF manifolds; [SY, FCS] rigidity of stable minimal surfaces in `R >= 0` (Schoen-Yau, Fischer-Colbrie-Schoen); [Al] Allard's regularity theorem and the regularity of perimeter minimisers in dimension 3; the positive mass theorem; the isotopy extension argument in Part C; `BV` Poincaré, trace and isoperimetric inequalities; Hopf's lemma and elliptic regularity; in Part E: the weak Harnack inequality for nonnegative supersolutions, and the `L^p` and Schauder estimates; the gradient estimate of Cheng and Yau for positive harmonic functions; the injectivity radius estimate of Cheeger, Gromov and Taylor and the volume comparison theorem; the Moser-Trudinger inequality; Morrey's lemma and the iteration lemma of Campanato's method; unique continuation for the Cauchy problem of second order elliptic equations with Lipschitz coefficients; in Part F also: estimates for Green's function and the Poisson kernel of a disc; the inequality `‖f - f̄‖_{L²} <= C‖∇f‖_{H^{-1}}` on discs and annuli (Nečas); the formula for the Ricci tensor of a conformal metric; the Gauss-Bonnet theorem; Alexander duality; the inequalities of Jensen and Young.
