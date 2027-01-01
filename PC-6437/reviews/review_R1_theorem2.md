> **Header note (added for the submission).** Report of review R1 of the follow-up run: a fresh-context review by
> another instance of the same AI model (Claude Opus 5.6), not an independent review. It checked Theorem 2 (cases (A)
> and (B), and the corollary for `H > 0`) of the earlier text of `../solution/strict_v2.md` (the first run's draft); the
> follow-up run applied its minor points with `../code/fix_strict_v2.py`. Unchanged below the line. Its line numbers
> refer to its frozen input `input_R1/theorem2_text.md` (with `input_R1/theorem1_rigidity.md`), which is not included
> (earlier texts of the parts of `strict_v2.md` that it names). The scripts of `input_R1/` are byte-identical to the
> scripts of the same names in `../code/` (`jets.py` before the sanitising of its docstring, `../EDITS.md`). Its working
> folder `scratch_R1/` is not included. Its session is
> `../trace/followup/subagents/review_R1_theorem2-afcc8810eb13c4c1d/`.

---

# Referee report R1: Theorem 2 (contact case, exact data)

Reviewed: `input_R1/theorem2_text.md` (Sections 0, 2, 4) and `input_R1/theorem1_rigidity.md`. "l. n" is line n of the first file, "T1 l. n" line n of the second. My scripts and their outputs are in `scratch_R1/`. Theorem 3 was not part of this review.

## 1. Verdict

| Part | Verdict |
|---|---|
| Theorem 2, case (A) | **proved by this text** |
| Theorem 2, case (B) | **proved by this text** |
| Corollary: every `F` injective on the open ball, not on its boundary, with `H > 0` | **proved by this text** |

I found no FATAL and no MAJOR problem. There are 8 MINOR remarks (Section 2). None of them changes the statement of Theorem 1 or 2, or a constant in the proofs. Four places where the reader has to supply a short argument are written out in Section 3.

The verdict rests on standard elliptic theory (`L^p` and Schauder estimates, Sobolev and Moser, Harnack, Hopf lemma, strong maximum principle), on the Jordan-Brouwer theorem, and on [ST02, Theorem 3.1]. I compared the statement of that theorem with the arXiv source; I did not check its proof.

**Where I expected a gap, and why there is none**

1. *Contact points where the sheets of `f_t` still touch (Lemma 2.5).* Only the collars separate the sheets there. This is enough: near such a point `y` the set `𝒪` contains the inner sides of both sheets, so it is a full neighbourhood of `y` in `R^3`, and `M_t` is a smooth manifold there. `∂M_t` lies behind each sheet at depth about `tα`.
2. *Uniformity as `t -> 0` of `G <= C_1 t h` (Lemma 2.6(b)).* `h` is exponentially small in the closing slits, so no lower bound by `ϱ` is available there. The text needs such a bound only on `𝒳`, where `h >= c_1ϱ` holds uniformly, and uses the maximum principle everywhere else. This is correct.
3. *Circular constants in case (A).* The curvature deficit `C_0'` on the cavity walls and the comparison constant `C_1'` must not depend on the weights `λ_j`, which are chosen from them. They do not (table in item 7).
4. *Sealed cavities.* The function `h` cannot repair curvature in a sealed cavity. The balance (2.6) against all affine functions is the right solvability condition, and (a2) is exactly its dual form.
5. *Raising `H` to the exact value (2.8).* The conformal factor must have normal derivative exactly `ψ`, keep `R >= 0`, cost little mass and keep the gradient bound near `y_*`. The profile `ω` with `-ω' >= ω`, together with the small correction `C_2κG^*`, does all of this.

## 2. Problems by severity

### FATAL
None.

### MAJOR
None.

### MINOR

**M1. Five of the seven check scripts cannot be run.** L. 150, 358 and 403 cite `collar_local_test.py`, `collar_global_test.py`, `collar_rigid_test.py`, `collar_global_rigid_test.py` and `collar_kappa_test.py`. Each stops with `ModuleNotFoundError: No module named 'jets'`, because `jets.py` is not in the package. *Fix:* add the file. No proof depends on it; I repeated these checks with my own code (Section 5).

**M2. Infinite families of spheres.** L. 25-27: "Let `𝒩` be any no-horizon condition that is satisfied by all strictly admissible exteriors, for example ... '`∂M` is not enclosed by a family of immersed minimal spheres'". The union of an infinite family is not a closed immersed surface, so strict admissibility does not literally imply this. *Fix:* write "finite family", or add argument A4 below, which covers infinite families for the exteriors constructed here.

**M3. At a contact, `H(p)+H(q)` is never negative.** L. 516: "Then `H(p)+H(q) <= 0` at some contact, or (a2) fails". In Lemma 2.1(iv), `u_2-u_1 >= 0` has a minimum at the contact, so its Hessian is `>= 0` and `H(p)+H(q) = a^{ij}∂_ij(u_2-u_1) >= 0` always. So (a1) only excludes contacts at which this Hessian vanishes. *Fix:* write "`= 0`" in l. 516 and state the inequality in Lemma 2.1. This also shows the reader how weak (a1) is.

**M4. "`S_2 ⊃ 𝒱_2`" has no reason in case (B).** L. 245 uses it, and it needs `U ∩ 𝒱_2 = ∅`. In case (A) this is stated (l. 415); in case (B) it is not. *Fix:* add to l. 172: "`U ∩ 𝒱 = ∅`, because `Y = ν` near `𝒱`, `Y = 0` near `Ū_*`, and `𝒩 ⊂ O_1 ∪ … ∪ O_k` does not meet `𝒱^+`".

**M5. Continuity of `n(y)`.** L. 312: "the unit normal of `Γ` ... that points from the one component to the other; it is continuous". The reason is missing. *Fix:* argument A2.

**M6. The gluing in Lemma 2.5 should be shown to be Hausdorff.** L. 193 allows `r_1 <= r_0`, and l. 195 says "This is a smooth manifold". *Fix:* take `r_1 < r_0` and add argument A1.

**M7. Two ends in the positive mass theorem with corners.** T1 l. 53: "([ST02] writes the proof for one end and adds: 'the proof for the general case is similar'. We need two ends only if `M` is not orientable, see 1.2.)" The quotation is right and the theorem is stated for finitely many ends, so the use is legitimate. But a nonorientable exterior then rests on a proof that is only indicated. *Fix (optional):* argument A3 reduces this case to one end.

**M8. Wording.** The letter `Q` is a rectangle in 2.11 and a function in 2.5 and 2.15, and the paragraph on letters (l. 297) does not mention it. L. 440, "For small `t`, `g^{ϱϱ} >= 1/2`": in this chart `g^{ϱϱ} = 1 + |d_xI|² >= 1` for every `t`.

## 3. Arguments I had to add

**A1 (Lemma 2.5, Hausdorff).** Let `r_1 < r_0`. Suppose glued points with parameters `(x_n,r_n)` converge in `S^2×[0,1)` and also in `𝒪`. The first convergence gives `x_n -> x`, `r_n -> r ∈ [-r_1,0)`. So the limit in `𝒪` is `E(x,r) ∈ D_t`. Since `𝒪 ∩ D_t = E(S^2×(-r_1,0))` and `E` is injective on `S^2×(-r_0,0)`, we get `r > -r_1`. So both limits lie in the glued region and are identified.

**A2 (Lemma 2.8(ii), continuity of `n`).** Let `y ∈ Γ`, and let `V^-(y) ⊂ W_a`, `V^+(y) ⊂ W_b`, `a ≠ b`. For `y' ∈ Γ` near `y` the two sides at `y'` are, near `y'`, contained in `V^-(y)` and `V^+(y)`. So the ordered pair of components is locally constant along `Γ`, hence constant, and `n(y')` is the normal of `Γ` pointing from `Q^-` to `Q^+`, which is continuous.

**A3 (Theorem 1, `X` not orientable, with the one-ended theorem only).** Let `X̂` have the ends `E_1, E_2` and the lifted metric `Ĝ`, which is `v⁴δ` near each end with `v` Euclidean harmonic. Let `u` be the `Ĝ`-harmonic function with `u -> 1` in `E_1`, `u -> 0` in `E_2`; `0 < u < 1`.
- `u⁴Ĝ` has scalar curvature `u^{-4}R(Ĝ) >= 0`. As `u` is `C^1` across the corners, the mean curvatures from the two sides still agree.
- In `E_2` the function `uv` is positive, Euclidean harmonic and tends to 0. So its Kelvin transform extends smoothly and positively over the point at infinity, and `u⁴Ĝ` extends smoothly over this added point.
- The result is complete, orientable and has one end, so its mass is `>= 0`. With `u = 1 - c/|x| + …`, `c > 0`, in `E_1`, this mass is `m(Ĝ) - 2c`. Hence `m(Ĝ) >= 2c > 0`.

**A4 (Lemma 2.7, infinite families).** The proof of Lemma 2.7 uses only that `S` is a closed immersed minimal surface that meets the ray from `y_*`. So it shows that *no* closed immersed minimal surface of `(M_t,g³)` meets this ray. An infinite family that encloses `∂M_t` would have a member that meets it.

## 4. Log of the verification, items 1-9

**Method.** I read every line of Sections 0 and 2 and of the proof of Theorem 1, and re-derived the formulas and estimates by hand. The collar formulas, the tensor in Lemma 2.10, the bounds in Lemmas 2.11 and 2.12 and the estimate in Lemma 2.6(b) were also tested numerically on examples (Section 5).

### Item 1. Definitions and statement
- (A) and (B) are unambiguous. (b2) is symmetric in `(p,q)` because `ν(q) = -ν(p)`.
- *Sign of `H`.* `A_σ` is taken for `(∂_σ - tP)/(tα)`, which points into `M`; this is the convention of l. 19 (`H = 2` for the exterior of the unit ball). At `σ = 1` the same normal is the outward normal of `f_t`, as the gluing needs.
- *The conclusion is what is proved:* boundary metric exactly `γ` (all conformal factors are 1 on `∂M_t`); mean curvature exactly `H` (2.8); `M_t ≅ R^3 \ B` (Lemma 2.5); `R >= 0` with compact support, hence in `L^1`; AF of order 1 after the rescaling in l. 246; no closed immersed minimal surface, connected or not, encloses the boundary (Lemma 2.7); mass `<= Cε`.
- Examples (1)-(4) for (B) and the sufficient conditions for (a2) in l. 48 are correct.

### Item 2. Lemma 2.1
- (i), (ii), (iii), (v) are correct.
- (iv): with the stated orientations `H(p)+H(q) = a^{ij}∂_ij(u_2-u_1)` at a contact. If this is positive, some `∂_ij(u_2-u_1)` is nonzero, so `{∂_i(u_2-u_1) = 0}` is a `C^1` curve near the point and contains all nearby contacts. Compactness gives finitely many arcs.
- The lemma says that `Z` *lies in* finitely many arcs, not that it *is* such a union. `Z` may be a Cantor set on an arc. The later sections use it correctly in this form.

### Item 3. Lemma 2.2
- *Order of choices:* a bound `‖α-1‖_{C^1} <= C` is fixed first. It gives `C` in `R_0 >= 2M_0 - C`; then `M_0` is chosen; then `n`, so that `C M_0 area(U_n)^{1/4} <= 1/2`. There is no circularity.
- *Independence of `M_0`:* `r` contains `α` only through `αH`, so `‖r‖_{W^{1,4}} <= C`; then `∇Ψ` is bounded in `W^{2,4} ⊂ C^1`.
- *Stream functions:* `r = 0` on each disc, so `∇Ψ` is divergence free there, and the disc is simply connected. Extension with cutoffs gives disjoint supports. `P` is smooth and vanishes on the closed discs.
- The components of `S^2 \ 𝒮` are discs because `𝒮` is connected; this is where (b3) is used.
- Properties 1-4 are compatible: the supports of `θ`, `1-η_2`, `ζ_1`, `η_1` and `β_0` fit together.

### Item 4. The collar
- (2.2) follows from `R = 2K - H² - |A|² - 2N(H) - 2Δu/u` with lapse `u = tα` and `N = (∂_σ - tP)/(tα)`.
- *End conditions:* `σ²-σ` and `b_σ` vanish at `σ = 0, 1`, so the metrics there are `γ` and `γ^t`. Differentiating (2.3) gives `H_0 = H` and `A_1 = A^t` exactly.
- *Bounded curvature:* `b_σ = O(t²)`, and `H_σ = H` at `t = 0` for all `σ` because `tr T = 0` there. So `∂_σH_σ = O(t)`, and the factor `1/t` in (2.2) is harmless.
- *(2.4):* with `p = σ²-σ`, `H_σ = H - (t/2α)pp'|T|² + O(t²)` and `(pp')' = 6σ²-6σ+1 >= -1/2`. The term `(2/α)(-Δα) = 4M_0/α >= 2M_0` dominates near `Z_0`.
- `C^{1,1}` match at `σ = 1`: the first and second fundamental forms agree, so in normal coordinates the two metrics differ by `O(r²)`.

### Item 5. Lemmas 2.4 and 2.5
- *At `Z_+`:* I recomputed the two bounds. The gap is at least `t(4-2-o(1)) > 0`. The tangential shift of size `O(t)` changes `u_1, u_2` only by `o(t)`, because their gradients vanish at the contact.
- *At `Z_0`:* `F_t = F` near `Z_0`, so the contact pairs are exactly the old ones. See point 1 in Section 1. `k = k_1 + k_2` with disjoint supports near `y`, and each `k_i` is `C^{1,1}`.
- `M_t ≅ R^3 \ B` follows from the isotopy of embedded balls given in l. 196.

### Item 6. Sections 2.5-2.9
- *Chart:* the curves `s -> (φ_s(x), s/t)` are orthogonal to the levels and have speed `α`. This gives the stated form of the metric. The Lipschitz bound is uniform in `t` because `∂_σγ_σ = O(t)`.
- *Lemma 2.6(a):* Harnack on a fixed compact connected subset of `W_0`, then the Hopf lemma with constants that depend only on `Λ_1, ρ_1, c`.
- *Lemma 2.6(b):* `l <= 9Lt²` and `l <= 6Ltϱ` are right, and `G <= Θ + C't Q`, `Q <= Ch`, `Θ <= (6L/c_1)th` follow as stated.
- *2.6:* `8εΔφ = 2C_0χ_t`; `h/2 <= φ <= h`; `H(g¹) = H - 4εN(φ) < H`; `m = 2(1-ε)εa_φ`. All correct.
- *2.7:* the commutator estimate for the mollifier is right, since `𝖠(g¹)` is Lipschitz and `∂²g¹` is bounded. The correction `ϑ_j` restores `R >= 0`.
- *2.8:* `ω(0) = 1` and `-ω' = ω/(1-τ)² >= ω`. So `ψ_κω(1/κ - |Δϱ|) >= 0`, the remaining error is at most `C_2κξ_3`, and `-Δ(C_2κG^*)` absorbs it. `N(v) = ψ` exactly, and the cost in mass is `O(κ)`.
- *Lemma 2.7:* at a farthest point `2/r_S <= 4C_5ε/(1+r_S²)`, which is false for small `ε`.
  - A surface that touches the boundary at `y_*` is covered: it is smooth up to `y_*`, and the comparison with the sphere is the same.
  - A disconnected surface is covered: some component meets the ray, and only the sheet through the farthest point is used.

### Item 7. Case (A)
- *Lemma 2.8:*
  - Two-sided points form a compact 1-manifold that is isolated from the rest of `f(Z)`.
  - The sphere `Ŝ` is embedded, meets `f(S^2)` exactly in `Γ`, and separates the two local sides. So every edge is a bridge and the graph is a tree.
  - (iv) uses `Δf = -Hν` and the strong maximum principle; the open-closed argument is complete.
- *Lemma 2.9:* the separation argument is correct. The dual object is exactly a function `U` as in (a2).
- *Lemma 2.10:* `∂_i∂_jk_ij = 2ρ`, and near the wall `δ + t𝔥_j = (1-tsμ/J)ds² + (1+tsμ/J)γ_s`. So the wall has metric `γ` and second form `A + ½tμγ`. Both uses of compactly supported primitives are justified by the balance condition.
- *Lemma 2.11:* `μ̂` is a derivative in `n` of a bounded function with support of width `O(ℓ)`, so its `W^{-1,4}` norm is `O(sup|λ_j| ℓ^{1/4})`. `-Δα - μ = 2M_0η >= 0` on `S^2 \ S_out`.
- *Lemma 2.12:* `tr Â_σ = H + tσμ`, `b = 0`, `T_t` is trace-free, and the only new term in the limit is `-2μ/α`.
- *Lemma 2.13:* the lower bound (2.10) has a constant `c_1'` that comes from a fixed flat problem on `W_j^*`. Convergence in `C^1` in the chart is enough, because both functions vanish at `ϱ = 0`.
- *2.16:* in the cavities `8ΔΦ + Rw >= -8Λ_0tρ'_j + tρ_{j,ℓ} >= (-8+10)Λ_0tρ'_j >= 0`.
- *Order of the constants.* There is no circularity:

| Step | Fixed | Depends on |
|---|---|---|
| 1 | discs `𝒱…`, tubes `𝒯_j^±`, `ρ'_j`, `λ'_j` | `f` |
| 2 | `C_*`, then `C_0'` (the term `-Δα-μ >= 0` is dropped) | step 1 |
| 3 | `M_0`, `U_0` | step 2 |
| 4 | `S_i'`, `W_j^*`, `c_1'`, `C_1' = 12/c_1' + 1` | steps 1, 3 |
| 5 | `Λ_0 = C_0'C_1' + 1`, `λ_j = 20Λ_0λ'_j` | steps 1, 2, 4 |
| 6 | `ℓ`; then `μ, α, P, P', ρ_{j,ℓ}, 𝔥_j, C_7` | step 5 |
| 7 | `C_0, C_1, t_0, t_1` | step 6 |
| 8 | `ε`, then `t <= c_4ε`, then the mollification index, then `κ` | step 7 |

  The constants that depend on `λ_j, ℓ` enter the final inequalities only through `C_0C_1t <= ε`, `C_1C_7t <= Λ_0/4` and `C_1Λ_0t <= 1/4` (l. 454), and `t` is chosen after them.
- *Independent consistency check of the mechanism.* For a flat domain with an edge `Γ`, fixed boundary metric and affine `u`, the first variation is `∫δR u = 2∫δH u + 2∮_Γδθ u`, with `H` for the inner normal and `δθ` the change of the interior edge angle (signs checked on a small ball of constant curvature and on a prism over a geodesic triangle). As `ℓ -> 0` the source `μ` acts on the cavity like `δθ = tλ_j`. With `δR = 2tρ_j` this gives (2.6), with the signs of the text.

### Item 8. Corollary for `H > 0`
- (a1) is trivial.
- For (a2): `W_j` is a nonempty open set contained in `conv Γ_j` by Lemma 2.8(iv), so `Γ_j` is not planar. Let `U` be as in (a2), with `u_0 = 0`. If `u_{π(j)} = 0`, then `u_j` vanishes on the nonplanar curve `Γ_j`, so `u_j = 0`. Induction from the root of the tree gives `U = 0`.
- Lemma 2.8(iv) needs only `H >= 0` on the walls of the cavities in `𝒲_j`.

### Item 9. Theorem 1
- *Order `τ > 1/2`:* [ST02] needs decay `O(1/|x|)` in dimension 3. (1.4) reduces to metrics `v⁴δ` near infinity. The estimates `‖e_ρ‖_{3/2} = O(ρ^{-τ'})` and `‖e_ρ‖_{6/5} = O(ρ^{1/2-τ'})` are right and use exactly `τ' > 1/2`.
- *Arbitrary topology:* [ST02] asks for an orientable manifold, and spin is automatic in dimension 3. The nonorientable case uses the double cover (M7, A3).
- *Corner:* the glued metric is smooth on both sides and Lipschitz, with equal mean curvatures, because the data are matched exactly. `v ∈ C^1` keeps this under the conformal changes.
- *Mass zero:* the steps `R = 0`, `Ric = 0`, equality of the second fundamental forms (a holomorphic quadratic differential on `S^2` vanishes), triviality of the deck group by volume growth, and `Φ = S_0∘F` are correct.

### Section 4 of the text
The numbers and contents of [AJ19, Theorems 1.2, 4.1; Propositions 3.1, 3.2; Corollary 3.3; Remarks 4.4, 4.10; Conjecture 4.11] and [J18, Theorems 3, 5; Section 5] agree with the arXiv sources. The two quotations in l. 487-488 are verbatim. [AJ19, Proposition 3.2] covers every `H_0 >= H-μ`, for some function `μ > 0` that depends on the data, so l. 489 is right.

## 5. Numerical checks

These support single formulas and estimates; they are not part of the proof.

| Script | What it tests | Result |
|---|---|---|
| supplied `check_collar_formula.py` | (2.2), exact arithmetic | difference 0 in 3 trials |
| supplied `sealed_cavity_example.py` | example (2) in l. 475-477 | PASS |
| supplied `collar_*_test.py` (5) | collar, Lemma 2.12 | do not run (M1) |
| `collar_many.py` | direct 3D curvature against (2.2), end data, limits (2.4) and `R_0-2μ/α`; 12 random patches per part | (2.2) to `2e-11` relative; end data to `7e-15`; error of the limits linear in `t` |
| `collar_referee.py`, part (IV) | flat pieces `exp(sV)(f+sν)`, 2 patches | `R` about `1e-13`, `T = 0`, `b = 0` |
| `wall_tensor_referee.py` | Lemma 2.10 near the wall | second form `A + ½tμγ` to `1e-16`; `R = O(t²)` where `θ = -2s`; sign of `∫μu = ∫ρu` confirmed on the unit ball for `u = 1` |
| `caseA_axisym.py` | Lemmas 2.11, 2.12 on a body with a sealed cavity (two plates and a pillar) | see below |
| `slit_pde.py` | `G <= C_1th` as a slit of width `2t` closes | see below |
| `enneper_referee.py` | example (2), independent code | `H = s(Δw+\|A\|²w) + O(s²)`; positive on both walls at 300 random points for `s` from `1e-3` to `1e-6`; `Γ` not planar |

*`caseA_axisym.py`, with `M_0 = 2`, `λ` from -20 to 80.* `-Δα-μ >= 0` on the cavity wall. The minimum of `R_0-2μ/α` on the wall is -78.149 for every `λ` and `ℓ`, so it does not depend on them, as claimed for `C_0'`. On `S_out` it decreases to about `-3e5`, which is allowed. At finite `t` (separate run with a wider `U_0`; there `α` lies in [0.65, 1.24]) the curvature converges to this limit linearly in `t`, with a constant that grows with `|λ|`. So on `U_ℓ` it is positive only for small `t` (for `λ = 20`, `ℓ = 2e-3`: at `t = 1e-6`, not at `1e-5`), in agreement with `t_0 = t_0(λ,ℓ)`.

*`slit_pde.py`, `t` from 0.1 to 0.001, three grids.* `G/(th)` in the slit tends to 0, although `h` there falls to about `1e-47`. The supremum over `M_t` stays bounded: 1.43 at `t = 0.1`, 2.12 at `t = 0.001` on the finest grid. It is attained at the boundary near the edge of the source, where the expected limit is about 2.6. For `t <= 0.005` its value still depends on the grid.

*Corrections to my own runs.*
- A first version of the slit test computed `h` as a difference and was dominated by rounding errors in the slit; the table uses a direct solution.
- In the first collar run one patch had `H = -0.067`, and my test data divide by `H`. I then fixed the rule `|H| >= 0.5` and repeated the test with 12 patches per part. About half of the random draws are rejected by this rule.
- A first parameter set in `caseA_axisym.py` (`M_0 = 12`) violates `α >= 1/2`; it is kept in the output, and a note in the script says so.

## 6. Not checked

- The proofs inside [ST02], [AJ19] and [J18]. I did not open [A19], [DS] or McCormick's paper, so the statements about them in Section 4 are unchecked.
- Theorem 3 and its proof. `solution.md` and the earlier review cited in l. 479 are not in the package; the statement in l. 479 on cavities with `H > 0` everywhere is not used in any proof.
- The heuristic remark at the end of 4.2, which the text itself marks as not proved and not used.
- The full system of Lemma 2.13 (`h, φ', G_0, G_1, Q` on `M_t` with a sealed cavity) was verified by hand only, not numerically.
