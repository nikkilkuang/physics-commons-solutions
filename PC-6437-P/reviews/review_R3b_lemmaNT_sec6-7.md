> **Header note (added for the submission).** It is a report of a reviewing subagent of the follow-up run: the same model as the author, with a fresh context and a brief written by the run, so it is not independent. It reviewed Lemma NT, Sections 6 and 7 (Part B of `solution/solution.md`), in a version before the edits of Section 8 and of Lemma NT′. The run applied its repairs afterwards; the texts in `solution/` are the later ones. The input copies and scratch folders that it names (`reviews/input_*`, `reviews/scratch_*`) are not included; its session, with the brief, is in `trace/subagents/` (see `reviews/README.md`). Changes: container paths only (`EDITS.md`).

---

# Referee report R3b: Lemma NT, Sections 6 and 7 (and the scales of Section 5)

Text: `reviews/input_R3/lemmaNT.md`. Statements of Lemmas 1-8 are taken as given. Scripts: `reviews/scratch_R3b/`.

## 1. Verdict

**Sections 6-7: proved by this text (given the statements of Lemmas 1-8).** No FATAL and no MAJOR issue. Six MINOR remarks; only no. 1 needs an extra argument (supplied below), and it concerns the Remark in Section 8, not Lemma NT itself.

## 2. What was checked, step by step

I derived every step myself before comparing. After that I compared the scales and Sections 6-7 with Sections 3.4-3.6 of `sources/commons/m5950/proof.md`: same structure and same exponents (only `r_1`, `δ_0`, `c_1` are normalised differently), no transcription error.

### Section 5, scales
- Exact rational arithmetic (`exponents.py`): `Md ~ ρ^{-1/2+6a}`, `d/ρ ~ ρ^{-1/2+5a}`, `(Md)^{-1/3}` and `κ^{1/2}` are both `<= Cμ`. Correct. `ρ < r_b < d < r_0 < r_1 < R` holds; the slowest condition is `d < r_0`, i.e. `ρ^{5a}L³ < c_1δ_0`.
- Sources: `B_{3,1}` lies in the dent (`9δ_0d/5 < d`, `4δ_0d/5 < d/2`), the balls of each pair are disjoint, all lie in `z <= -(3/20)δ_0d`, so the slab is free. Correct.
- Order of constants: `δ_0` (its choice uses only Euclidean comparison constants, not those of Lemma 7), then `c_1`, then `c_0, a_0`, then the constants of Lemmas 7-8. No circle.

### Lemma 9, Step 1 (area)
- Outside `G^-`: `<= 1920/M²`. Case `x ∈ B_{2d}`: `dA_{t_0} <= 2dA_0`, so `<= Cd²`.
- Case `w_3(x,0) > 2/5`: the vertical segment of length `(3/20)δ_0d` lies in `M_3` and starts on `∂B_{3,2}`, because `ζ_p = (3/20)δ_0d` off `B_d(p)`; the Fermi volume element is `>= ½dA_0dz`; result `C·d·Cd`.
- Third case: multiply by `v(y)dA_{t_0}dt = v²dV`; result `<= 400·Cd/M <= Cd²` since `Md > 1`.
- The bound is uniform in `t_0`, as needed, because `t_0` is chosen later. Correct.

### Step 2 (slice and thresholds)
- Coarea: `∫I_1 = E_p`, `∫I_2 <= (8/ρ)Cd`, `∫I_{2+i} <= (8/ρ)d²(2a_0/d)C`. All correct (Lemma 3(a) is needed on `{∇w_i = 0}` and is quoted).
- Each of the four exceptional `t`-sets has measure `<= 1/8` (measure 0 if the integral vanishes), so a regular `t_0` exists.
- Gradients of the seven functions: recomputed; constants depend only on `a_0`. With `|V'| <= Cd²` and Cauchy-Schwarz the `L¹` norms are `<= CdN`. All ten threshold intervals have length bounded below by absolute constants (for `v` use `log v`).
- `𝒰̄ ⊂ V'`: every threshold is strictly inside its interval (`c_v > M/4`, `C_v < 8/ρ`, `c_5 > ½`, `c_i^+ < 4a_0²`). `Σ_{t_0}` is a closed surface because `u` is constant on both parts of `∂W` and `0 < t_0 < 1`; so `∂𝒰 ⊂ ∪Γ_m`. Correct.

### Step 3 (flat metric, components, shadows, shifts)
- Wedge identity verified by hand and numerically; `¼ - (2/5)² = 9/100`; eigenvalues of the Gram matrix in `[9a_0²/800, 8a_0²]`. (6.3) is correct; `|𝒰|_{g^*} <= 4a_0²d^{-2}|V'| <= C`, and the Dirichlet integral changes by a factor `<= (6400/9)^{1/2} < 27`.
- Components: `X_1w_1 = 1`, so no component is a circle. The left limit exists (bounded field near the compact set `𝒰̄`), lies in `∂𝒰`, and determines the component by uniqueness for the ODE of `X_1`. Only left ends are counted, so sharing a right end does no harm. `q -> #(Γ_m ∩ 𝒰̄ ∩ {w_2=q})` is measurable (area formula), and `∫𝒩_2 <= (2a_0/d)CdN`. Correct.
- Shadow: length `<= 2σ` per component, `σN ~ ρ^{1/4-7a/2}`. Shift: `Ψ^1_ξ` is injective and preserves `dA_{g^*}`, so `|H_s| <= 4σ²δ_j^{-2}∫|∇log v|²`, exponent `3/10-12a`. `H_σ` is relatively closed in `𝒰`, so both sets are Borel. Transfer to `Σ_0`: `dA_0 <= 2dA_{t_0} <= Cd²dA_{g^*}`. Correct.

### Step 4 (eight removed sets)

| set | inequality used | area / d² | checked |
|---|---|---|---|
| 1 `S_d(p)`; rest off `G` | good point; (4.2), `v_0 >= M` | `ρ^{1/10}`; `ρ^{1-12a}` | yes |
| 2 `Z_0` | Lemma 3(b), (5.8) | `μ^{1/5} = ρ^{1/100}` | yes |
| 3 `Z_e` | Chebyshev, (5.8) | `ρ^{1/40-1/100}` | yes |
| 4 `Z_L` | Lemma 3(b), (6.1) | `KΛ_g^{-2} = ρ^{39a}` | yes |
| 5 `Z_f` | (5.4) | `(Md)^{-1}` | yes |
| 6 `Z_{fl}` | (4.1), (5.1), (4.2) | `(Md)^{-1}` | yes |
| 7 `Z_v` | (4.2), (4.3) | `ρ^{3/10-12a}` | yes |
| 8 `Z_{sh}` | Step 3 | `ρ^{1/4-4a}` | yes |

- Radii for Lemma 3(b): `r = r_b`, `s = d/8`; `r_b + d/8 < d/4` and `4r_b < d/8` hold because `c_1δ_0 < 10^{-4}`. So (5.8) is used only inside `|x| < d/4`.
- Smallest exponent is `39a = 0.0039`, the next one `1/100`. Correct.
- For `Z_{fl}` one needs `|∇w_i| <= 6a_0/(5d)` on the whole tube; this is available because `Z_f` is removed first. No circular order.
- Image in `𝒰`: `d|∇w_i|/a_0 ∈ [0.824,1.191]`, `q_3 >= 0.804a_0⁴` at `t=0` and `>= 0.604a_0⁴ > c_3` at `t_0`, `w_3 >= 0.65 > c_5`, `s_i <= 0.002025a_0² < a_0²/400`, `v ∈ (M/2,4/ρ)`. All conditions of `𝒰` hold. (6.4): `2.4a_0/(Md) < σ = 4a_0/(Md)`.
- Map `𝐰_0`: image radius `0.855 > 0.778` (half diagonal), `0.525 < 0.55` (half side), bi-Lipschitz constants `0.92` and `1.08`. Correct.
- (6.5): the area formula on `K_g` (injectivity holds there) gives `|𝐰_0(𝒟_0∩K_g)| >= |Q^*| - Cd^{-2}|𝒟_0\K_g| - Cμ^{1/5}`, and the image lies within `ρ^{1/100}` of `Q^*`. Correct.

### Step 5 (slices, jump lemma, medians)
- Jump lemma re-proved: each index `j` is used at most once because `r_m = max J̄_{j_m}` increases strictly; the gaps `(r_m,p_{m+1})` are disjoint and miss `J̄`. So arbitrarily interlaced pieces are allowed. 60000 random interlaced examples: no violation, ratio 1 attained (`jump_lemma.py`).
- `n <= 𝒩_1(s)`; the cost per component is `4δ_j + ∫_{γ_j}|∇log v|`; `Nδ_j ~ ρ^{1/10+5a/2}`; `Λ_g·ρ^{39a} = ρ^{19a}`. Correct. Crossing between sheets is paid by the Lipschitz bound of `g̃` on `A_g`; this is exactly where (6.1) is needed.
- Medians: `A^±` have area `>= c(c_0c_1)²`; the bad pairs `(s_1,q_2) ∉ A_g` have measure `<= |I_s||I_q||Q^*\A_g|`; Fubini gives the lemma. It works for any choice of medians. Correct. `step5_replay.py` (synthetic data, several sheets): no violation.

### Section 7
- *Disc and (7.1).* `|A| >= 3r_1²/(16L²)`; telescoping gives `C/L²`; level gap `1/(20L)`, energy `C/L⁴`, so `log(|B|/V) >= cL² - log 2`. Correct.
- *Grid, (7.2).* `9/640 > 1/128`; `e^{-cL²} ≪ ρ^{10a}L⁶`; the median is `>= log M_0` because `v_0 >= M_0` on more than half of `Q_n`. Correct.
- *(7.3).* Level gap² `= (2^{1/2}-1)²/K`; logarithms `L/10 + C`; overlap `C(d/h_g)²` is absolute. Correct.
- *(7.4).* `k_0 ≈ 32/(c_1δ_0)`; distance `>= (9/10)^{1/2}·4d > 3d`; (5.2) is valid for all `p`, good or bad, as needed. Correct.
- *(7.5).* The three squares lie within `0.279r_b < r_b/2` of the good vertex. A triangle with three bad vertices and none in `T` is constant. `#𝓘·ρ^{38a} = ρ^{26a}`. Correct.
- *Exceptional angles.* Outer circle `C/K`, bad triangles `Cρ^{4a}L⁴`; the inner circle needs no exception. Correct.
- *Final inequality.* `(½aL)²/(2aL) = aL/8`, so `(2π-1)aL/8 <= C_9`. Correct.

### Use of Lemmas 1-8
Used only as stated: 3(a)-(d); (2.1), (2.2); Lemma 5 with (3.1); (4.1)-(4.3) and 6(b); (5.1), (5.2), (5.4); (5.6)-(5.8). (2.3) enters only through Lemma 5; (5.3) and (5.5) only through Lemma 8.

### Constants and "small ρ"
- Chain: `δ_0, c_1, c_0, a_0` -> Lemmas 5-8 -> `C_6, θ` -> Lemma 9 -> `C_8`, `c` in (7.1) -> `k_0` -> `C_9` -> `ε_0`. None depends on `ρ, p, t_0, Q, Q'` or `(Ω,g)`. `t_0` and `K_g` depend on `p`; no constant does.
- I listed all "small ρ" conditions of Sections 5-7 (`small_rho.py`). Each has the form `L >= const`, so there is no two-sided window and no circular use.

### Does the argument prove too much?
Gap model `v_0 = 1/(ρ+θ)`, where `H_S >= 0` means `Δθ <= 2`:
- **T1**, flat ball touching a larger flat ball from inside (`R = 0`, `H_S > 0`; touching does occur): `C(ρ) ≈ (2π/k)L` with `k < 1` the relative curvature. So `C(ρ) <= 1/4` fails, (2.2) becomes `O(L)`, and the last line reads `aL <= C·L`. No contradiction, as it must be.
- **T2**, sphere of radius `η ≈ 1/(8πL)` touching the ball from outside in flat space (`|S|` tiny; touching does occur): (2.1), (2.3), (3.1) and `ρ <= 32|S|` all hold. Only (2.2) fails: `½∫|∇²u|²/v ≳ 4πL`, produced by `-∫_S H_Sv` with `H_S = -2/η < 0`.
- So the contradiction really needs `C(ρ) <= 1/4` (in (2.2) and for the outer circle; in `∫ψ² <= r_1²` it is only a normalisation) and `H_S >= 0`.
- Independent check: if `Δθ <= 2`, Jensen gives `C(ρ) >= 2π log(1 + r²/(2(ρ+θ_min)))`. With `r` fixed, `C(ρ) <= 1/4` forces `ρ+θ_min >= cr²`, while (2.3) forces `ρ+θ_min <= ρL²`; impossible for small `ρ`. So the conclusion is true in the model for a separate reason.

## 3. Issues

1. **MINOR (outside Lemma NT).** *Section 8, Remark (several boundary spheres).* "The same proof works" omits a step. If `∂_υu = 0` on `S_2,…,S_k`, then `Σ_{t_0}` has boundary on these surfaces. Components of `𝒰 ∩ {w_2 = q}` could then end on `∂Σ_{t_0}` instead of on a `Γ_m`, and the count `𝒩_2` in Step 3 would fail.
   *Repair:* at `y ∈ Σ_{t_0} ∩ S_j` the vectors `∇u, ∇w_1, ∇w_2` are all tangent to `S_j`, so `∇^Tw_1` and `∇^Tw_2` are parallel there and `∇^Tw_1 ∧ ∇^Tw_2 = 0`. On `𝒰̄` one has `d⁴|∇^Tw_1∧∇^Tw_2|² >= (9/100)a_0⁴`. Hence `𝒰̄ ∩ ∂Σ_{t_0} = ∅` and Step 3 is unchanged. Add this line if the Remark is used for reading (U).
2. **MINOR.** *Section 6, Step 3, "different components have different limits".* True, but no reason is given. *Repair:* uniqueness for the ODE of `X_1`, which is smooth near `𝒰̄`; only the limits for `w_1 -> α` are counted. Also say that `Σ_{t_0}` is closed (this is what fails in issue 1).
3. **MINOR.** *Section 6, Step 4, properties of `x ∈ G_w`.* `|∇e_i| <= θa_0/d` is used as `<= a_0/(40d)`, which needs `θ = 1/(100C_6) <= 1/40`. *Repair:* state "we may assume `C_6 >= 1`".
4. **MINOR.** *Section 6, Step 4, definitions.* (a) `𝒟_0 = (𝐰^{ref})^{-1}(Q^*)` must be taken in `B_{r_b}`: `𝐰^{ref}` is defined on `|x| <= d/4`, but injectivity is shown only on `B_{r_b}`. (b) Say explicitly that `G_w` is `B_{r_b}` minus the sets 1-5.
5. **MINOR.** *Section 7, Steps 1 and 2.* Lemma 3(c) is stated for plane discs with Lebesgue measure but applied to geodesic discs of `Σ_0` with `dA_0`. Harmless: in normal coordinates areas and energies change by a bounded factor. One sentence suffices.
6. **MINOR (wording).** *Section 7, Step 3.* "`G̃(r,θ)` decreases from … to …": the function need not be monotone; only the two end values are used.

## 4. Not checked

- The proofs of Lemmas 1-8. I read them and noticed nothing wrong, but I did not referee them. My verdict is conditional on their statements.
- The Remark in Section 8 beyond issue 1, the external references, and the correctness of #5950 as a whole.
- No explicit value of `ε_0`. The argument gives an absolute but extremely small one: `L` must exceed a constant of order `k_0²/a` times the constant of Lemma 9.
- The numerical scripts support the algebra, the exponents and the logic only. They do not simulate the PDE at the scales of the proof (`L ≳ 10^5`), which is out of reach.
