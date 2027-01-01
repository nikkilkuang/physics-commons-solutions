> **Header note (added for the submission).** It is a report of a reviewing subagent of the follow-up run: the same model as the author, with a fresh context and a brief written by the run, so it is not independent. It reviewed an earlier form of Theorem P (a "volume" version of Section 3 of Part A, later replaced; the run's file of that version is not included). The run applied its repairs afterwards; the texts in `solution/` are the later ones. The input copies and scratch folders that it names (`reviews/input_*`, `reviews/scratch_*`) are not included; its session, with the brief, is in `trace/subagents/` (see `reviews/README.md`). Changes: container paths only (`EDITS.md`).

---

# Referee report R4 on `theoremP.md` (Theorem P)

## 1. Verdict

**Proved by this text (given Lemma NT and [DS]).** I found no FATAL and no MAJOR issue. Six MINOR issues (one imprecise citation, one ambiguity in the reading of (S), wording) are listed in Section 3, with repairs. None of them changes the statement or a constant.

I looked for an error in every step named in the request. Below, "checked" means that I redid the derivation and compared.

## 2. What was checked, and how

### 2.0 Facts (0.1)-(0.3)
- `dist_b(E(y,t),∂B) = t` for `t <= r`: a minimising path to `∂B` is a straight segment that meets `∂B` orthogonally, so `E(y,t) = E(y',t')` with `t' <= t`, and injectivity gives `t' = t`. So the two descriptions of `B^a` agree, also for `a = r`. `B^a` is `B̄` minus an open collar, hence compact, path-connected, diffeomorphic to `B̄`.
- (0.2): `F∘exp_c` is affine and isometric on the ball of radius `s < r <= dist(c,∂B)`, so `exp_c` is injective there. Every point at distance `<= s` is reached by a straight segment (minimising paths stay away from `∂B`). `D_s(c) ⊂ B^{r-s}` is the triangle inequality.
- (0.3), and the strict version used in Lemma 2 (`dist(x_1,∂B) > a_i` implies `dist(x_1,c_1) < r - a_i`): correct.
- `V > 0` iff `F` is not injective on the open ball: correct (`F` is a local diffeomorphism).

### 2.1 Lemma 1
- `m(1) = 1`, `m'(1) = 1`, `m' <= Cm''` on `(-1,1/2]`: checked by hand and numerically (`C ≈ 1.48`, attained at `s = 1/2`).
- The formulas `R = R(γ_t) - |A|² - (tr A)² - 2∂_t tr A`, `∂_t tr A = ½tr ∂_t²γ - 2|A|²`, `R(φ⁴g) = φ^{-5}(-8Δφ + Rφ)`: derived, and tested with 50-digit arithmetic on a non-diagonal metric depending on all variables (errors `< 1e-23`; `curvature_formulas.py`).
- `tr_{γ_0}K_0 = 2H_+ - 2H_- = 0`, because both mean curvatures refer to `∂_t`, which is the outer normal of `B` and points into `M`. So `η^{-1}m''·tr K_t = O(1)` and `|R(g^η)| <= C_1` uniformly in `η`.
- Signs: `-8Δφ_δ = +8κ_3δΔΞ_δ`. In `|t| <= η` this is `>= 8C_1 > C_1 >= |R(g^η)φ_δ|`. For `t >= η`: `m'·κ_1q + δ^{-1}m''|∇P|² >= 0`, and `> 0` up to `{|x| = 2ϱ_0}` because `m'(P/δ) >= ½`. For `t <= -η`: `m''(c_0²/δ - C) >= 0`, and `> 0` exactly where `Ξ_δ > 0`.
- Constants: `C_1` depends on `γ^±`; `c_2` on `c_0` and `m''`; then `κ_3 = C_1/c_2`. No circularity here.
- The metric *is* exactly flat on `K_δ ⊃ B^{C_0δ}`, to infinite order at `∂K_δ`, since `m` vanishes to infinite order at `-1`.
- I tested an explicit corner with a nonzero trace-free jump `K_0` (flat slab / Kasner-type side with `R > 0`), for `δ = 1e-2, 1e-3, 1e-4`: `R(g^η)` stays in `[-0.65, 16.2]` for `η = 1e-1 … 1e-4`, `R(ĝ_δ) >= 0` at all grid points, `= 0` on `K_δ`, and `> 0` at all grid points with `P/δ > -0.97` (closer to `K_δ` the values are positive by the formula but below the numerical resolution; `lemma1_corner.py`).
- Mass: with `φ_∞ = 1-κ_3δ` and `x' = φ_∞²x` I get `m(ĝ_δ) = φ_∞²m(g) + 2κ_3δaφ_∞`, which agrees with the text. The expansion of `ξ` and the decay of `ĝ_δ` (exponent `min(τ,1) > 1/2`) are standard. `R(ĝ_δ) ∈ L^1` since `q` has compact support.
- Mean curvature of the spheres: `H_ĝ = φ^{-2}(H_g + 4∂_nφ/φ)`, and the second term is `O(δ|x|^{-1-τ'})`. Positive for all `ϱ >= ϱ_0` if `δ_0` is small. (Order of choices: issue 3.)

### 2.2 Lemma 2
- *Existence*: `∫_{Ω∩{|x|>ϱ_0}} div n > 0` shows that cutting at `{|x| = ϱ_0}` lowers the perimeter; then `BV` compactness. Correct.
- *Density argument*: for almost every `t`, `P(D_t\Ω_i) = |∂D_t\Ω_i| + |∂Ω_i∩int D_t| <= 2v'(t)`. I get `v(3r/4) >= πr³/384`; with `vol(D_{r/2}) = πr³/6` and the scale-invariant relative isoperimetric inequality, `c_4` is absolute. Conclusion `D_t ⊂ Ω_i` for some `t > r/2`: correct, so the obstacle is not active and `D_{r/2}(x_0) ⊂ int Ω_i`.
- *Topology*: both modifications only delete boundary components, so minimality is kept. Mayer-Vietoris gives `S_i` connected and `b_1(Ω_i) = 0`. Torus case: `R = 0` along `S_i` forces `S_i ⊂ K_{δ_i}`, where `ĝ_i = b` with all derivatives; then `F|_{S_i}` is a closed minimal immersion into `R^3`, which is impossible. Correct.
- *Moving balls*: all `D(σ)` are closed round flat balls of radius `s ∈ [r/2, r)` inside `B^{a_i} ⊂ K_{δ_i}`. At the first contact `D(σ) ⊂ Ω_i` and `int D(σ) ∩ S_i = ∅`, which is hypothesis (H3) in `lemmaNT.md`. `|S_i| < ε_1²r² <= 4ε_1²s² <= ε_0²s²`, since `r <= 2s`. The scaled form quoted in Section 2 agrees with the statement in `lemmaNT.md`. Lemma NT is applied to the smooth metric `ĝ_i`; its curvature blows up like `1/δ_i` in the layer, but this is harmless because `ε_0` is absolute. Since `D(2)` contains `x_1` in its interior, every point of `S_i` with `dist > a_i` is excluded.
- *Limit*: `ĝ_i -> ḡ` uniformly gives `P_ḡ(Ω) <= liminf P_{ĝ_i}(Ω_i) <= P_ḡ(Ω')` for every bounded `Ω' ⊃ D_{r/2}(x_0)`. `Ω ⊃ B`, so `S ⊂ M`. `S ≠ ∅` because `Ω` is bounded with positive volume.
- *Contact with the corner*: this is the place where `H_- = H_+` is really used, and it is correct. Competitors may cut into `B`, because `Ω` only has to contain `D_{r/2}(x_0)`, so variations of both signs are allowed. At `w = 0` one has `∇w = 0`, `a^±(y,εχ,ε∇χ) = a(y,0,0) + ε a_t^±(y,0,0)χ + O(ε²)`, and `a_t^+(y,0,0) = a_t^-(y,0,0) = H(det γ_0)^{1/2}`. (For `ζ ≠ 0` the two derivatives differ if `K_0 ≠ 0`, but this case does not occur on `{w = 0}`.) With the Lipschitz bound of `a`, dominated convergence gives the weak Euler-Lagrange equation of `a^+`, hence smoothness. The preceding step (`S ∈ C^{1,α}` at the corner) is true but the citation is imprecise (issue 1).
- *Enclosure*: a path starts in `∂M ⊂ Ω̄` and leaves the bounded set `Ω`, so it meets `∂Ω = S`. This contradicts (S).
- The remark on spheres: correct, given uniform `C^{1,α}` estimates near `∂B`; a way to avoid them is in issue 2.

### 2.3 Dong-Song, Section 3 (read critically)
- *Quotation*: correct. With `ε = 10^{-8}`, `100√ε = 10^{-2}` and `C_a = C·ε^{-4}`. Hypotheses: `(N,ĝ_δ)` is smooth, complete, orientable, AF with one end, `R >= 0`, `R ∈ L^1`. All satisfied.
- *Smallness of the mass* is never used in the proof of the proposition. All constants come from the `BV`-Sobolev inequality in `R^3`, the capacity of the unit ball, and `∫|∇F|² <= Cm`. `F` is scale invariant, so the bound `|∂E| <= Cm²/ε⁴` scales correctly. `C_a` is absolute.
- I re-derived: `S_t ∩ ∂M_ext = ∅` (on `∂M_ext` the three gradients lie in a plane, so the Gram matrix is singular and `F >= 1`); the isoperimetric inequality for the multiplicity function `χ` (`χ^{3/2} >= χ`; no injectivity needed; the Jacobian factor is `<= 1.05 < 2`); both cases of the capacity-volume lemma, including the normalisations `s_0 - 5ε/2 >= ε/2` and `7ε/2 - s_0 >= ε/2`; the coarea step `Cm²/ε³ -> Cm²/ε⁴`; and the final selection of `Y` and `E`. All correct up to details (issue 5).
- The mass inequality (3.1) is quoted from [BKKS]. I tested constant and Neumann condition on Schwarzschild: the integral is `12πm`. The level sets that meet the horizon have `χ = 0` for a range of `t` of length `m`, which accounts for exactly the missing `4πm` (`schwarzschild_check.py`).

### 2.4 Section 3
- *3.2*: `∂Z ⊂ ∂E ∪ (∂D_s ∩ E)`, and `E` contains the end, so `Z` is compact. `ε_*` is defined by `C_a(2ε_*)² + 4C_a'(2ε_*)³ = ε_1²`. All four constants are absolute, so **`ε_*` is absolute**. (3.3) and (3.4) follow. Parts of `B` outside `N_ext` belong to `W` and are covered by (3.4).
- *3.3*: `∇^b e_a = 0` gives `|dp_{ja}| <= |D²u_j|`. In the layer the difference of the connections is bounded by Lemma 1(b) and the layer has volume `O(δ)`; this constant depends on `(M,g)` but is absorbed by `δ^{1/2}`. Cauchy-Schwarz, the jump terms `2|∂E∩B|` and `1·|∂E∩B|`, the median form of the Poincaré inequality, and the trace inequality are correct. The truncation at height 1 uses the length unit of `B`, which is allowed because `C_F` may depend on `(B̄,b)`.
- *3.4*: `{ω >= ½} ⊂ ∪{|f_j| >= ¼}` (`½/√3 = 0.289 > ¼`). On `G` no truncation is active, so the trace of `f_j` on `∂B∩∂G` is that of `w_j - c_j`. (3.6) and (3.7) are correct.
- *3.5*: `κ(X,Y) = ∫_0^1 h(Φ_σ)det(U-T, dΦ_σX, dΦ_σY)dσ`, so `|κ| <= |U-T|·max(|dU|,|dT|)²`; no derivative of `h` enters. `u` is smooth on `Ē` and `T` on `B̄`, so Gauss-Green on the finite-perimeter set `G` applies. Orientation: `E` is connected and `det du ≠ 0`, so the sign is constant; a reflection of `F` changes neither `b` nor `V`. At a point of `B^{r/2}∩E` with `|p-A| <= 10^{-2}`, `A` is within `2·10^{-2}` of `SO(3)`, so `det A ∈ (0.94,1.07)`. Area formula, `N_U <= 1`, and `(a-1)_+ <= (a-b)_+ + |b-c| + (c-1)_+` give `½V <= C_Fμ`. I tested the inequality `∫|N_U-N_T| <= C∫_{∂G}|U-T|` on an overlapping cylinder sector (the left side is at most about 0.09 times `∫_{∂G}|U-T|`; `multiplicity_toy.py`).
- *Dependence of constants*:

| constant | depends on |
|---|---|
| `ε_0, c_4, ε_1 = min(ε_0/2, √c_4), C_a, C_a', ε_*` | nothing |
| `C_F, c_F', c_F` | `(B̄,b)`, `r` (volume, relative isoperimetric, `BV`-Poincaré and trace constants of `B`) |
| `C_0, δ_0, ϱ_0, δ_1`, "small `δ`" | `(M,g)`, `F`, `x_0`; they disappear as `δ -> 0` with `(M,g)` fixed |

So the claimed dependence is right.

### 2.5 Tests against examples
- *Rescaling* `F -> λF`: `m, r -> λm, λr`, `V -> λ³V`, `c_F -> λ^{-5}c_F`. Consistent.
- *Tiny overlap* of depth `h` of two round convex pieces (`1/R_0 = 1/R_1 + 1/R_2`): `V = πR_0h²` to leading order, so the theorem gives `m >= c h⁴`. The heuristic lower bound from `∫|∇²w|² <= Cm` and `W^{2,2} ⊂ C^0` is `m >~ h²`. So the theorem is weaker than what one expects, and no conflict arises.
- *Self-contact without overlap* (`V = 0`): the bound is 0. This agrees with the known examples with mass zero (the Anderson-Jauregui type quoted in [DS]).
- *Dumbbell with a neck of radius `ϱ_n`*: `r <= ϱ_n`. Separating one bell from `E` needs `|∂E| >= cϱ_n²`, that is `m >= cϱ_n`, of the same order as the term `ε_*r`. Consistent, and it explains the minimum.
- *Body hidden behind a small horizon*: this violates (S), and Lemma 2 is exactly the step that fails. Consistent.
- *Plausibility of the use of Lemma NT*: flat ball `D`, and a second conformally flat ball with a small horizon `S` at distance `h` from `D`. The corner condition `H_- >= H_+` forces `h >= 0.37|S|^{1/4}`, much more than `|S|^{1/2}` (`stress_tests.py`). No conflict. This is a test, not a proof.

## 3. Issues

**1. MINOR. Section 2, Step 3, "By the regularity theory of almost minimal boundaries [T], `S` is a surface of class `C^{1,α}` near `p`".** The almost-minimality that is derived refers to the metric frozen at the *variable* centre `x`. Tamanini's theorem is for one fixed Euclidean metric, and for `x ≠ p` the difference between the metrics frozen at `x` and at `p` is `O(|x-p|)`, not `O(ϱ)`. The result is true for Lipschitz metrics (Almgren, Bombieri, Schoen-Simon, Duzaar-Steffen), but [T] does not state it.
*Repair (elementary)*: since `Ω ⊃ B` and every competitor that contains `B` has its perimeter in `M`, `Ω` solves near `p` the obstacle problem with obstacle `B` for a *smooth* extension `g^+` of `g`. `∂B` has bounded mean curvature, so `Ω` is a `Λ`-minimiser for `g^+`; hence `S` is `C^{1,α}`, and `C^{1,1}` by obstacle theory. Then continue as in the text.

**2. MINOR. Section 0, reading (S), and the end of Lemma 2: surfaces that touch `∂M`.** The surface `S` produced by Lemma 2 may touch `∂M`, or contain pieces of it. The contradiction needs (S) to forbid such surfaces too. The definition "`S ⊂ M`" covers them, but this should be said explicitly, because (S) is often stated for the interior only.
*Strengthening that removes the question*: Lemma NT gives more than `D∩S = ∅`, namely the capacity bound `C(ρ) < 1/4` for all `ρ ∈ (0,1/16)`. Suppose `p ∈ S∩∂M`, and let `c = E(p,r)`, `s_i = r - a_i`.
   - By Step 2, `D_{s_i}(c) ⊂ Ω_i` and its interior does not meet `S_i`, so Lemma NT applies to it. Let `u_i` be the capacity potential between `D_{(1-ρ)s_i}(c)` and `S_i`, extended by 0 and 1. Then `∫|∇u_i|² < s_i/4` for every `ρ ∈ (0,1/16)`.
   - A weak limit `u` has `∫|∇u|²_ḡ <= r/4`, `u = 0` on `D_{(1-ρ)r}(c)`, `u = 1` a.e. outside `Ω`.
   - `S` is smooth near `p` and tangent there to `∂B` and to `∂D_r(c)`. So radial segments of length `<= ρr + A|y-p|²` join the two sets, and `∫|∇u|² >= c_1∫_{|y-p|<c_1}dA(y)/(ρr + A|y-p|²) -> ∞` as `ρ -> 0` (`c_1, A > 0` independent of `ρ`). Contradiction.

   So `S ∩ ∂M = ∅`, and the theorem holds if (S) only forbids embedded minimal spheres in the *interior* of `M`. Moreover, by uniform density estimates `S_i -> S` in the Hausdorff distance, so for large `i` the surfaces `S_i` lie in a fixed compact subset of the interior of `M`, and there `ĝ_i -> g` smoothly. So the remark on spheres then needs no uniform `C^{1,α}` estimate near the corner.

**3. MINOR. Section 1, Step 2, first sentence ("Let `ϱ_0` be so large that (c) holds for the metrics below").** As written this is circular: the metrics depend on `q`, `κ_1`, `ξ`, and these depend on `ϱ_0`.
*Repair*: choose `ϱ_0` from `g` alone such that `H_g({|x| = ϱ}) >= 1/ϱ` for `ϱ >= ϱ_0`; then `q, κ_1, ξ, P, κ_2, κ_3`; and at the end `δ_0` so small that `8κ_3δ_0 sup_{|x|>=ϱ_0}|x||∇ξ| < 1`.

**4. MINOR. Section 2, end of the proof: "(`S` is a union of spheres: each component is a closed stable minimal surface…)".** Stability and `R >= 0` also allow tori with `R = 0` along them. That these do not occur follows only from the convergence `S_i -> S` in the remark. The sentence is not used; delete it or refer to the remark.

**5. MINOR. Section 3.1, details of the quotation.** (a) The integral in (3.1) is over the regular set of `u_j` ([DS, Prop. 2.1]); harmless, since `|∇u_j| >= 0.98` on `E`. (b) [DS] asserts without proof that `Y_2` can be replaced by a smooth interior domain with `Area(∂Y_3) <= 2Area(∂Y_2)`. What is needed is only a universal factor. Take for `Y_2` the unbounded component of `R^3 \ u(S_{τ_0})`, where the multiplicity is 1, and apply the coarea formula to the distance from `u(S_{τ_0})`; this gives the factor `2+o(1)` against `Area(u(S_{τ_0}))`. (c) The rearranged function in the capacity lemma of [DS] is admissible because the inverse of a strictly increasing absolutely continuous function with derivative `> 0` a.e. is absolutely continuous; [DS] does not say this. A footnote would help, since Theorem P needs `C_a` to be absolute.

**6. MINOR. Section 3.2-3.3, choice of `c_F'`.** Later steps silently use further consequences of "`m <= c_F'`": `m_δ <= 2c_F'`, `vol(B∩E) >= ½vol(B)` (for the medians), `m_δ² <= C_Fm_δ^{1/2}`, and a lower bound of `vol(B^{r/2}∩E)` (for the choice of the point in 3.5). All hold if `c_F'` is small depending on `(B̄,b)` and `r`; list them where `c_F'` is fixed.

## 4. What was not checked

- **Lemma NT** was taken as given, as instructed. I compared only its statement (and hypotheses) with the quoted scaled form. Step 2 of Lemma 2, and with it the theorem, depends on it.
- The theorem of Bray-Kazaras-Khuri-Stern and the existence of the exterior region with the Neumann harmonic functions: used as quoted (only the Schwarzschild test above).
- Standard theorems: regularity of minimisers, [SY, FCS], the positive mass theorem, expansion of harmonic functions on AF ends, `BV` inequalities on smooth domains. In issues 1 and 5 I name literature from memory, without looking it up.
- The later sections of [DS] (Gromov-Hausdorff convergence, Bartnik capacity); they are not used here.
- Sharpness of the exponent 2 and numerical values of `ε_*`, `c_F`.

Scratch files: `reviews/scratch_R4/` (`curvature_formulas.py`, `lemma1_corner.py`, `schwarzschild_check.py`, `multiplicity_toy.py`, `stress_tests.py`; `lemma1_check.py` is a slow symbolic attempt that I stopped, superseded by `curvature_formulas.py`).

Independence: while reading the output of my own background jobs, a wildcard also printed the beginning of the transcript of another referee (his task description for Lemma NT, Sections 6-7). It contained no findings, and I did not use it.
