> **Header note (added for the submission).** The follow-up run's main text as of 14:27:56 UTC on 2027-01-01. The run built it from a header, its three drafts (Parts A, B and C: Theorem P, the no-touching lemma, Theorem Q) and its list of references. It has the edits listed in `EDITS.md`: Theorems 2 and 3 and the weak reading are attributed to our earlier submission #18047; credit to #16152 for the method of Theorem Q; the convention of reading (U) for non-orientable exteriors; the constant `ε_*` is not computed; the run's reviews are described as not independent, with the text each one saw; two passages of ours, marked in the text (a citation of the maximum principle in Part B, Section 8, and the credit paragraph in Part C). The files that the text names and that are not included (`contact_case.md`, the run's `sources/`, the first run's folder `prior/`) are cited through #18047 or the Notes of the submission.

---

# PC-006437 in the strong readings: overlap costs mass, contact does not

**Claim: partial result.** For every noninjective immersion `F` with `H > 0` we decide whether the exact-data Bartnik infimum is zero or positive, in two strong readings of the no-horizon condition. Together with the contact case, which is the result of our earlier submission #18047, this settles the question of PC-006437 (answer: yes) for all `F` that are injective on the open ball and have `H > 0` (more generally, under (A) or (B) of #18047). For `F` that overlap in the interior we prove that the infimum is positive, with a lower bound of the right order whose absolute constant is not computed; whether it is attained by a static vacuum exterior remains **open**.

## 1. Results

### 1.1 Setting and the two readings

`B` is the open unit ball of `R^3`, `F: B̄ -> R^3` a smooth immersion which is not injective on `B̄`, `b = F^*δ`, `γ` the induced metric on `∂B`, `H` the mean curvature of `∂B` in `(B̄,b)` with respect to the outer normal (`H = 2` for the round unit ball). An *exterior* of `(γ,H)` is a smooth connected AF 3-manifold `(M,g)` with one end, `∂M = ∂B`, complete up to the boundary, with `R >= 0`, `R ∈ L^1`, which has exactly the boundary metric `γ` and exactly the mean curvature `H` with respect to the normal that points into `M`. A closed immersed surface in `M`, connected or not, *encloses* `∂M` if every path in `M` from `∂M` to infinity meets it.

- **Reading (S)**: `M ≅ R^3 \ B`, and no closed immersed minimal surface, of any genus, connected or not, encloses `∂M`.
- **Reading (U)**: `M` has any topology (orientable or not), and no finite union of immersed minimal spheres encloses `∂M`. An immersed minimal sphere is a minimal immersion `S² -> M`; if `M` is not orientable, this includes a minimal immersion that covers a one-sided minimal projective plane twice (Part A, Section 0). The non-orientable case of Theorem P is proved with this convention (Part A, Section 4).

`m_S(F)`, `m_U(F)` are the infima of the ADM mass over the exteriors that satisfy (S), (U) (`+∞` if there are none). Exteriors with (S) satisfy (U), so `m_U(F) <= m_S(F)`.

*Case I (contact):* `F` is injective on the open ball, but not on its boundary. *Case II (overlap):* `F` is not injective on the open ball.

### 1.2 Theorems

**Theorem 1 (rigidity; known; all exteriors).** *Every exterior of a noninjective `F` has positive mass.* So an infimum `0` is never attained.

**Theorem P (overlap; readings (S) and (U)).** *Let `F` be an immersion, with any sign of `H`. Let `r > 0` be such that the inner normal exponential map of `∂B` in `(B̄,b)` is a diffeomorphism on `∂B × [0,r]`; let `N_r` be the smallest integer such that any two points of `B^r = {dist_b(·,∂B) >= r}` can be joined by `N_r` steps of `b`-length `<= r/4` with end points in `B^r`; and let*

    h_r(F) = sup{ min(r, dist_b(p,∂B), dist_b(q,∂B)) : p,q ∈ B, p ≠ q, F(p) = F(q) }

*be the depth of the overlap (`0` if `F` is injective on `B`). Then every exterior that satisfies (S) or (U) has*

    m_ADM(g) >= ε_* h_r(F)² / (N_r⁴ r) ,

*with an absolute constant `ε_* > 0`. Hence `m_S(F) >= m_U(F) > 0` for every `F` of Case II.*

`ε_*` is absolute, but it is not computed: it depends on the constants `δ_0`, `c_1` of Lemma 8 of Part B and on the constant of [DS, Proposition "regular subregion"], which are not explicit.

No bi-Lipschitz bound for the glued manifold `B̄ ∪ M` and no condition on the sign of `H` is assumed.

**Theorem Q (small overlaps; readings (S) and (U)).** *Let `F_0` be injective on the open ball with a finite nonempty contact set on `∂B`, and let `F_d -> F_0` with `|F_d - F_0|_{C^3} <= C_1d`. Then for small `d` the data of `F_d` have an exterior `M ≅ R^3 \ B` without any closed immersed minimal surface and with mass `<= C_2d²`. If the overlap of `F_d` has depth `>= c_1d`, then*

    c d² <= m_U(F_d) <= m_S(F_d) <= C d²      for small d .

*Example:* a round tube of radius `a`, bent along a circle of radius `> 2a`, whose two convex ends overlap by about `d` (`H > 0`). So the exponent `2` in Theorem P is optimal.

**Theorem 2 (contact; readings (S) and (U); the result of #18047).** *Let `F` be of Case I, and let `H > 0`, or more generally let (A) or (B) of #18047 (Theorem 2 of its `solution/strict_v2.md`) hold. Then the data have exteriors that satisfy (S) (hence (U)) and have arbitrarily small mass. So `m_S(F) = m_U(F) = 0`, and the infimum is not attained by any exterior, static or not.*

This is Theorem 2 of #18047 (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437), proved there in reading (S); reading (U) follows, because exteriors that satisfy (S) satisfy (U). It is not a result of this submission.

**Theorem 3 (an overlap class without exteriors; every reading; the result of #18047).** *For the immersions `F_ε` of a thick shell with a thin tunnel and an overlapping finger (#18047, `solution/strict_v2.md`, Section 3) the data have no exterior at all.* (Here `H < 0` on the wall of the tunnel.) This is Theorem 3 of #18047.

**Corollary (dichotomy).** *Let `F` be noninjective and `H > 0`. Then, in reading (S) as well as in reading (U),*

    the infimum is 0   if and only if   F is injective on the open ball.

*Proof.* Theorem 2 (#18047) and Theorem P. ∎

### 1.3 The question of PC-006437

"Is it true that for every such `F` either there are no exteriors at all, or no admissible exterior that is positive-lapse static vacuum attains the infimum?" What is settled here:

| class of `F` | reading | infimum | answer |
|---|---|---|---|
| Case I with `H > 0`; Case I with (A) or (B) | (S), (U) | `0`, not attained | yes (Theorems 1, 2; #18047) |
| Case II, the class of Theorem 3 | every | no exterior | yes (Theorem 3; #18047) |
| Case II, all others, in particular all with `H > 0` | (S), (U) | positive (Theorem P); `~ d²` for small overlaps of depth `d` (Theorem Q) | **open**: attainment by a static vacuum exterior |
| Case I, neither (A) nor (B) (then `H > 0` fails) | (S), (U) | not known | **open** |

M. T. Anderson writes about the bodies of Case I and II in the survey in which the problem was posed: "the reasoning above suggests that the mass of any body `(Ω, g_Ω)` arising from `𝓘` should still be defined and be zero" ([A19, Section 4]; `𝓘` is the set of noninjective immersions of the sphere that extend to immersions of the ball). By Theorem P this is not so in the readings (S) and (U): the mass is positive for every `F` that overlaps in the interior. (If only single minimal spheres are excluded and the topology of `M` is free, the infimum is `0` for every noninjective `F` whose data have an exterior; this is the weak-reading result of #18047, `solution/solution.md` in its materials.)

### 1.4 What is new

*Relative to our accepted issue #18047* (materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437): it proves Theorem 1, Theorem 2 (the contact case in reading (S): infimum `0`, not attained, for every `F` injective on the open ball with `H > 0`, and under (A) or (B)) and Theorem 3, and, in the weak reading (no *single* immersed minimal sphere encloses `∂M`, free topology), that the infimum is `0` whenever an exterior exists, because a body can be hidden behind a handle. It leaves interior overlaps with `H > 0` in reading (S) open. New here: Theorems P and Q, and, with Theorem 2 of #18047, the dichotomy. (The reviews of Theorems 2 and 3, R1 and R2, are part of #18047.)

*Relative to the accepted issue #16152* (`comparison_16152.md` gives the details; its theorems are marked with #):
- #Theorem 2 bounds the distance of two points with the same image by `C_bΛ^{11}√m` if `B̄ ∪ M` has global coordinates in which the metric is `Λ`-bi-Lipschitz to `δ`. As `Λ` is not controlled by the data `(γ,H)`, this gives no positive lower bound for the infimum. Theorem P has no such hypothesis; its bound depends only on `F`, has the same exponent (`depth <= C√m`), and is valid for all exteriors that satisfy (S) or (U).
- #Theorem 1 gives infimum `0` for contact immersions that can be opened by locally rigid fields. Theorem 2 (#18047) covers all contact immersions with `H > 0`, for example a hook around a rod, where no such field exists.
- Theorem Q (two-sided bound) has no counterpart there as a statement. But the construction of its upper bound is the method of the proof of #Theorem 1 (#16152, §3 and §§4.1-4.3): a locally rigid separation of the sheets with fixed support; the first-order moments vanish, so that the mass is `O(t²)` (#16152, (8)-(9)); the supported right inverse of the double divergence of [MOT]; and the `|x|²` test for closed minimal surfaces of #16152, §4.3. Here it is applied to `C³`-perturbations that overlap. `F_0` satisfies condition (1) of #16152 with `A = 0` and `c = -A_1n_i` near `p_i` (Part C, Step 1).

*Relative to other work.* The key lemma (Part B) adapts the method of the accepted Physics Commons issue #5950 (an AI-produced result; a tiny horizon does not touch the filling; there for round data and warped balls) to flat bodies. The region on which the harmonic map is injective is taken from C. Dong and A. Song [DS]; they prove that the "Bartnik capacity" of an admissible domain is positive unless it embeds in `R^3` ([DS, Theorem 1.4]), for extensions that are smooth across the boundary and contain no closed minimal surfaces except possibly their boundary. Theorem P is quantitative, and its no-horizon condition concerns only surfaces that enclose `∂M`; the minimal surfaces that can pass through the body are excluded by Part B.
The novelty check of 2027-01-01 is in `novelty_check.md`.

### 1.5 Organisation, and what is used without proof

- **Part A**: proof of Theorem P. **Part B**: the no-touching lemma (Lemma NT, Lemma NT′) used in Part A. **Part C**: proof of Theorem Q. Section, equation and lemma numbers are local to each part: "Section 2" in Part A means Section 2 of Part A. Constants and letters are local, too.
- `theorem1.md`: proof of Theorem 1 (the first run's proof, as in #18047; also #16152, §2). Theorems 2 and 3 with proofs: #18047, `solution/strict_v2.md`.
- `comparison_16152.md`, `novelty_check.md`; `code/`: scripts for the numerical and symbolic checks (Section 1.6).
- Results that are quoted: the positive mass theorem, also with corners ([ST02]); the mass inequality for harmonic functions [BKKS] and the injectivity region of [DS]; regularity theory for perimeter minimisers and Allard's theorem; rigidity of stable minimal surfaces in `R >= 0`; Bogovskii-type operators [MOT]. The places are marked in the text. Statements were compared with the sources where a link is given; proofs of quoted theorems were not checked, except where the text says so.

### 1.6 Reviews and checks

Every proof was read by reviewing subagents of the run, which were asked to find the gap. They are the same model as the author, each with a fresh context; they are not independent. Theorem P: R4 reviewed an earlier form (a "volume" version of Section 3), R5 Sections 0-2, R6 the statement and Section 3, R8a Section 4 (exteriors that are not orientable). Lemma NT: R3a (Sections 0-5) and R3b (Sections 6-7), on a text before the edits of Section 8 and Lemma NT′; Lemma NT′ (Section 8): R5 and R8a. Theorem Q: R7. (Theorems 2 and 3 were reviewed by R1 and R2 as part of #18047.) None of these reviews found a fatal or major gap; the minor points were repaired. The final texts of Parts A-C (unchanged since 14:02 UTC on 2027-01-01) had no further review by the run. Verdicts and repairs: `reviews/`.
Scripts (in `code/`): see `README.md`, "How to reproduce".

### 1.7 The remaining case

1. **Case II, outside the class of Theorem 3** (for `H > 0`: all of Case II). In both readings the infimum is positive, or `+∞` if no exterior satisfies the condition. *Open:* whether, for some such `F`, a static vacuum exterior with positive lapse that satisfies the condition attains it. We have no method for this question and claim nothing about it.
2. **Case I when neither (A) nor (B) of #18047 holds.** Then `H(p) + H(q) = 0` at some contact, or a sealed cavity carries a nonzero function as in (a2); so `H > 0` fails somewhere. Examples: a ball in a socket that covers a closed hemisphere; two plates with a sealed cavity, one of them flat (#18047, `solution/strict_v2.md`, remark at the end of 2.16). There we do not know the infimum.

*Formal picture for small overlaps (a heuristic; not proved, not used, and not part of the claim).* Let two sheets of `∂B` with outward mean curvatures `H_1, H_2`, `q = H_1 + H_2 > 0`, overlap by a small depth, and let an exterior separate them by a gap of width `θ`. Let `D` be the trace-free part of half the difference of the two face metrics, after a relative sliding. Averaged over the gap, `R >= 0` becomes `μ := q - Δθ >= |D|²/(2θ)`, and to leading order the mass is `(1/8π)∫μ`. If `D = 0` is possible (sheets that are mirror images of each other), this is an obstacle problem: the gap closes on a disc, and the infimum of the model is not attained. If the sheets have different Gauss curvatures, `D ≠ 0` is forced, and the model keeps a small positive gap `θ ≈ |D|²/(2q)`, with a positive Lagrange multiplier in the place of the lapse. So the answer may depend on the overlap: "yes" for symmetric ones and "no" for generic ones. A proof in either direction would need estimates up to `∂M` for static metrics or for minimising sequences in such gaps.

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

*Origin.* The method is the proof of Theorem 2.1 of the accepted Physics Commons issue #5950 (file `sources/commons/m5950/proof.md`, Sections 2.4 and 3). There the enclosed ball is a special warped ball whose boundary has mean curvature `< 2`; the statement needed here, for the **flat** unit ball (mean curvature 2), is different and is not contained in #5950. We give the complete proof for the flat ball. Differences: the flat geometry is explicit (this replaces Lemma 2.2 and Section 2.3 there); shorter proofs for the connectedness of level sets (Lemma 1) and for the slab estimate (Lemma 5); the small numerical constants `δ_0, c_1` are not computed.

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

*Step 2: `b_1(Ω) > 0`.* This is the method of #5950, Lemma 4.5. The following cutting step applies to every compact connected orientable Riemannian manifold `Ω` with `R >= 0` and `b_1(Ω) > 0`, whose boundary consists of spheres with mean curvature `>= 0` and which satisfies the second alternative of (H4); it need not be a domain in `N`. Since `H_1(∂Ω;Z) = 0` and `H_2(Ω,∂Ω;Z) ≅ H^1(Ω;Z) ≠ 0`, there is a class in `H_2(Ω;Z)` whose image in `H_2(Ω,∂Ω;Z)` is not zero. It contains a cycle of least area whose support is a disjoint union of closed embedded orientable stable minimal surfaces, each of which lies in `int Ω` or is a component of `∂Ω`. (`∂Ω` is a barrier, because its mean curvature is `>= 0`. In detail, as in #5950, Lemma 4.5: for `g_n = (1+p/n)⁴g`, `p` smooth, `p = 0` and `∂_υp = 1` on `∂Ω`, the boundary has mean curvature `H_{∂Ω} + 4/n > 0`, so there is a `g_n`-least cycle in `int Ω`. Extend `g` and `p` smoothly to an open manifold that contains `Ω` (add a collar to `∂Ω`); there the supports of these cycles are closed stable minimal surfaces with bounded area, so the curvature estimates for stable surfaces hold up to `∂Ω`, and a subsequence converges to a `g`-least cycle, which consists of closed embedded minimal surfaces in `Ω`. [Added during the preparation of this submission: the two maximum principles used here are those of B. White [Wh], as applied in #5950, Lemma 4.5. For `g_n` the boundary is strongly 2-convex, and a cycle of least `g_n`-area minimises area to first order, so its support does not meet `∂Ω` [Wh, Theorem 1]; and a stationary integral varifold in a manifold whose boundary is mean convex and connected either does not meet the boundary or contains all of it, with vanishing mean curvature there, and it splits into a part on the boundary and a part disjoint from it [Wh, Theorem 4], applied to each component `S_j` as in #5950, Lemma 4.5.] If one of them, `T`, touches `S_j`, then near the point `T` lies at a distance `f >= 0` inside `S_j`, and `Δf + b·∇f + cf = -H_{S_j} <= 0`, `f = 0` at one point; so `f ≡ 0` and `T = S_j` by the strong maximum principle.) At least one component `T_1` is not homologous to zero relative to `∂Ω`; so `T_1 ⊂ int Ω`, and `T_1` does not separate `Ω`. By (H4) `T_1` is a sphere. Cutting `Ω` along `T_1` gives a compact connected manifold whose boundary consists of spheres with mean curvature `>= 0`, whose first Betti number is `b_1(Ω) - 1` (Mayer-Vietoris), and which satisfies the second alternative of (H4). After `l = b_1(Ω)` steps we have disjoint minimal spheres `T_1,…,T_l ⊂ int Ω` such that `Ω` cut along them is a connected manifold `P` with `b_1(P) = 0`.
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

*Credit.* [Added during the preparation of this submission.] The construction in C.2 follows the proof of Theorem 1 of the accepted Physics Commons issue #16152 (its §3 and §§4.1-4.3): a locally rigid separation of the sheets with fixed support; the first-order moments vanish, so that the mass is `O(t²)` (its (8)-(9)); the supported right inverse of the double divergence of [MOT]; and the `|x|²` test for closed minimal surfaces (its §4.3). Here it is applied to `C³`-perturbations `F_d` that overlap. `F_0` satisfies condition (1) of #16152 with `A = 0` and `c = -A_1n_i` near `p_i` (Step 1).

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

# References

Opened in the run or in the first run (arXiv versions; the run's copies of the sources are not part of this submission):

- [A19] M. T. Anderson, *Recent progress and problems on the Bartnik quasi-local mass*, arXiv 1903.03822, <https://arxiv.org/abs/1903.03822>. Source of the problem (Section 4).
- [AJ19] M. T. Anderson, J. L. Jauregui, *Embeddings, immersions and the Bartnik quasi-local mass conjectures*, arXiv 1611.08755, <https://arxiv.org/abs/1611.08755>.
- [DS] C. Dong, A. Song, *Stability of Euclidean 3-space for the positive mass theorem*, arXiv 2302.07414, <https://arxiv.org/abs/2302.07414>. Section 3 is used in Part A, Section 3; Theorem 1.4 is quoted for comparison.
- [MOT] Y. Mao, S.-J. Oh, Z. Tao, *Initial data gluing in the asymptotically flat regime via solution operators with prescribed support properties*, arXiv 2308.13031, <https://arxiv.org/abs/2308.13031>. Lemmas 2.2, 2.3 are used in Part C.
- [ST02] Y. Shi, L.-F. Tam, *Positive mass theorem and the boundary behaviors of compact manifolds with nonnegative scalar curvature*, arXiv math/0301047, <https://arxiv.org/abs/math/0301047>. Used in `theorem1.md`.
- Physics Commons issue #16152 (accepted) with its materials, <https://github.com/OpenRSI-Foundation/physics-commons/issues/16152>; review issue #16837. Compared in `comparison_16152.md`.
- Physics Commons issue #5950 (accepted, problem PC-6431) with its materials, <https://github.com/OpenRSI-Foundation/physics-commons/issues/5950>. Its Theorem 2.1 is the model of Part B; its Lemmas 4.3 and 4.5 are quoted in Parts A and B. It is an AI-produced and AI-checked Commons result.
- Physics Commons issue #18047 (accepted; our earlier submission on PC-6437), materials: https://github.com/nikkilkuang/physics-commons-solutions/tree/7baffbc23a6dfa07228c05f193ad04ddd76f0d55/PC-6437. Theorems 1, 2 and 3 and the weak reading; the references of Theorems 2 and 3 are listed in its `solution/strict_v2.md`, Section 4.

Opened during the preparation of this submission (not by the run):

- [BKKS] H. Bray, D. Kazaras, M. Khuri, D. Stern, *Harmonic functions and the mass of 3-dimensional asymptotically flat Riemannian manifolds*, arXiv 1911.06754, <https://arxiv.org/abs/1911.06754>. Theorem 1.2 (the mass inequality on the exterior region with Neumann conditions), used through [DS].
- [Wh] B. White, *The maximum principle for minimal varieties of arbitrary codimension*, Comm. Anal. Geom. 18 (2010), arXiv 0906.0189, <https://arxiv.org/abs/0906.0189>. Theorems 1 and 4, cited in Part B, Section 8.

Quoted through [DS] or #5950, original not opened: D. Stern, *Scalar curvature and harmonic maps to S^1*, arXiv 1908.09754.

Standard results used without opening a source: [Ba] expansion of harmonic functions on AF manifolds; [SY, FCS] rigidity of stable minimal surfaces in `R >= 0` (Schoen-Yau, Fischer-Colbrie-Schoen); [Al] Allard's regularity theorem and the regularity of perimeter minimisers in dimension 3; the positive mass theorem; the isotopy extension argument in Part C; `BV` Poincaré, trace and isoperimetric inequalities; Hopf's lemma and elliptic regularity.
