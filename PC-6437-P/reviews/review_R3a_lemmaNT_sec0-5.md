> **Header note (added for the submission).** It is a report of a reviewing subagent of the follow-up run: the same model as the author, with a fresh context and a brief written by the run, so it is not independent. It reviewed Lemma NT, Sections 0-5 (Part B of `solution/solution.md`), in a version before the edits of Section 8 and of Lemma NT′. The run applied its repairs afterwards; the texts in `solution/` are the later ones. The input copies and scratch folders that it names (`reviews/input_*`, `reviews/scratch_*`) are not included; its session, with the brief, is in `trace/subagents/` (see `reviews/README.md`). Changes: container paths only (`EDITS.md`).

---

# Referee report R3a: Lemma NT, Sections 0-5 (Lemmas 1-8)

File reviewed: `reviews/input_R3/lemmaNT.md` (332 lines; "l." = line number there).
Scope: Sections 0-5. Sections 6-8 were read only to see which statements of Lemmas 1-8 are used, and in which form.

## 1. Verdict

**Sections 0-5: proved by this text.** I found no FATAL and no MAJOR issue. There are seven MINOR remarks; none of them changes a statement, an exponent or a constant.

I was asked to find a gap and tried to produce one. Section 5 of this report lists the places where I expected one and why each holds. All derivations were redone by hand. The numerical tests are floating-point sanity checks (except T1, which is exact), not proofs.

## 2. What was checked, lemma by lemma

### Section 0 (statement, conventions, "in particular D and S are disjoint")
- **Deduction of disjointness: correct.** If `q ∈ D∩S`, then `q ∈ ∂D`, and in Fermi coordinates of `∂D` (metric extended across `S`) `S` is a graph `h >= 0` near `q` with `h(q)=0`. Hence `dh(q)=0` and `h <= A|y-q|²`. Cauchy-Schwarz on the normal segments gives `C(ρ) >= c∫dA/(ρ+A|y-q|²) -> ∞`, which contradicts `C(ρ) < 1/4`.
- Numerical check: for the unit ball touching a sphere of radius `R_0` from inside, `dC/dlog(1/ρ)` converges to `π/A` to 6 digits for `R_0 = 1.5, 2, 5`.
- **Touching case of (H3): harmless everywhere.**
  - Only `D_{1-ρ} ⊂ int D` and the open shell `1-ρ < |X| < 1` are used; neither meets `S`.
  - `u_ρ <= h` on the shell needs only `u_ρ <= 1` on `∂D`.
  - Lemma 5 stays inside `|X| < 1`.
  - All sources lie in `{z < 0}`.
  - No step uses `Ω \ D` or a positive distance from `∂D` to `S`.
- (0.1) is the exact negation of the claim; the scaling remark is right. (0.2) holds with absolute constants because `h_ab = (1+z/s)²·(round metric of radius s)`, `s ∈ [15/16,1)`.

### Lemma 1 (connected level sets)
- Re-derived. Each component of `{w >= t}` must meet `{w=1}`, and each component of `{w <= t}` must meet `{w=0}` (energy identity, Neumann part included). Both sets are connected, so `P` and `Q` are connected. Mayer-Vietoris over Q with `H_1(Ω;Q)=0` gives `H̃_0(Σ_t)=0`.
- Case (ii) with boundary is fine: `∇w` is tangent to `S`, so `t` is also regular for `w|_S`, and `Σ_t` is orthogonal to `S`.
- "`S` is a sphere" is not needed, only "`S` connected".
- This is shorter than the source's argument (which caps `S` with a ball), and it is valid.

### Lemma 2 (Stern / BKKS)
- Re-derived: Gauss equation, Bochner, `∂_υv = -H_υ v` on both `P_0` and `P_+`, `∂_υφ = -φ^{-1}v² II(ν,ν)` on `P_1`, `κ = <∇_ττ,-υ> = II(τ,τ)`, the two-set argument with `𝒜, ℬ`, and the limits `ε -> 0`, `|𝒜| -> 0`. All signs are right.
- Numerical checks:
  - T1, exact rational arithmetic, three random curved metrics: the pointwise formula for `Δφ` (l. 47) agrees to all 20 digits printed.
  - T2, unit ball with Neumann condition and two inner Dirichlet balls (the structure of the `w_i`): `½∫|∇²w|²/v = 28.92283`, and `∫2πχ(Σ_t)dt - ∫_{P_1}Hv + ∫_{P_0∪P_+}∂_υv = 28.92283`.
  - T3, eccentric spheres, including touching ones: (1.1) and (1.2) in their equality form agree to 10 digits.
  - T8, Schwarzschild annulus with minimal boundary: (1.1) `6.41141 = 6.41141`; (1.2) `4.680 <= 2π`.

### Lemma 3 (real analysis)
- (a)-(d) re-derived. In (c), `V' >= ∫_{f=t}|∇f|^{-1}` a.e. and monotonicity of `Φ∘V` give the two logarithms in all three cases. In (d), the intervals `(r_m,p_{m+1})` are disjoint and miss `J̄`, and each index is used once. 20000 random tests of (d): no violation.

### Lemma 4 (choice of ρ)
- `h'(1-ρ) = 1/(ρ(1-ρ)) < 2/ρ`; (2.4) follows from `C² <= ε²(2C/ρ+2π)`. At `ρ=1/16` this gives `C < 1/8`, and at `ρ_2` it gives `ρ_2 <= 32ε²`.
- Hadamard formula: sign and derivation are right (Green's formula on `W_{ρ_a}`; the error is `O((ρ_b-ρ_a)²)` with constants depending on `Ω, ρ_in`, which is enough for differentiability). Numerically `-C'` and `∫v_0²` agree up to a relative error of 4e-6.
- Selection: `1/8 > 1/(4log(1/ρ_2))` needs `ρ_2 < e^{-2}`, which holds; `d/ds (1/log(1/s)) = 1/(s log²(1/s))`.
- (2.2): on `Σ_ρ` the outer normal of `W_ρ` is `-∂_r`, so `∂_υv = +2v_0/(1-ρ)`, and `4π + 3/4 = 13.32 < 14`.

### Lemma 5 (energy of ψ)
- The inversion fixes `x_0`, maps `Σ_0` to `Π` and the outside into `E^+`. The half ball of radius `ρ/2` goes into the shell, and `𝓑^+_{ρ/4}` goes into `|Y-x_0| < ρ/3`. Kelvin weight, odd reflection in the sphere, `∇_τv_0 = D²u(τ,n)`, Fubini factor `ρ²` and the final power `ρ^{-1}` are all right.
- The half-ball kernel divided by `Y_3ζ_3` lies between 0.0128 and 182 for `|Y| <= 3/4` of the radius, so the Harnack constant is absolute.
- Tests on eccentric spheres (also touching) and on random positive harmonic functions give bounded ratios (`<= 3.6`).

### Lemma 6 (flow tubes)
- `ω = ι_{∇u}dV` is closed and flow-invariant, and `du∧ω = v²dV`; so (4.1) holds.
- Constants: `min((1-2^{-1/2})², (2^{1/2}-1)²) = 0.0858 >= 1/16`, hence `4·28 = 112 <= 120`. On `G`, `v_0²v^{-4} <= 2v_0v^{-3}`, hence `2·28 = 56 <= 60`. (4.3) is Cauchy-Schwarz. Part (b) is identical with `v(y)` in place of `v_0(x)`.
- Numerically, `∫|∇²u|²/v` computed through (4.1) reproduces the volume integral to 5-6 digits.

### Section 5, definitions
- For each `i`, `B_{i,1}` and `B_{i,2}` are disjoint. The `i=1,2` balls occupy `z/(δ_0d) ∈ [-3/2,-1/2]`. `B_{3,1}` occupies `[-9/5,-1/5]` and lies inside the dent, because `9δ_0/5 < 1` and `4δ_0/5 < 1/2`.
- All sources lie in `z <= -(3/20)δ_0d`, and the slab `-δ_0d/10 <= z <= 0` is free.
- Boundaries are smooth with `|H| <= C(δ_0)/d`, uniformly in `p` by the rotational symmetry of `D`.
- Order of scales and all exponents (`Md`, `d/ρ`, `(Md)^{-1/3} <= Cρ^{1/20}`, `κ^{1/2} = μ`) are right.

### Lemma 7
- (5.1): the cut-off is admissible (it lives in the flat part and is free on `S`). The flux equals the energy, which is `<= Cd`. Boundary terms are `<= (C/d)·2Cd`. `H_S >= 0` is used with the correct sign.
- (5.2): inclusion `B_{3,1}(p_b) ⊂ int B_{3,2}(p_a)`, subharmonicity of the extension by 0, and the test function `(Σ-1)_+` are right.
- (5.3): all three integrals are scale invariant; `f = |∇w_i|^{1/2} ∈ H¹ ⊂ L⁶`; the trace and Hölder exponents (4/3, 4) are right.
- (5.4): right, including the factor `1/M` from `1 <= v_0/M`.
- (5.5): each of `E_1,…,E_5` recomputed. At `t=1` one has `ν = υ`, so the Neumann condition applies. `|∇ν| <= |∇²u|/v`. The second term on `E_5` is `<= CΛ²/(Md)² <= CΛ/(Md)`.
- T13, finite elements for `w_3` in a flat geometry where `D` touches `S` (`R_0=2`, `p` = touching point, `d = 10ρ^{1/2}`, `ρ = 1e-4 … 1e-7`): energy`/d` and `∫_{B_d}|∇w_3|²` stay constant (0.83 and 2.05); `d^{-1}∫|∂_zw_3|` decreases 0.032, 0.010, 0.0032, 0.0010, well below the bound.

### Lemma 8
- Step 1: `∫|∇e_i|² = ∫_Γ e_i∂_Zw_i` in weak form (no regularity needed at the edge of `Γ`). The Poincaré constant is absolute: extend by 0 into the balls and reflect evenly, which gives the Dirichlet eigenvalue of `B_{1/2}`. `Q_0` has distance `>= δ_0/10` from `Γ'`, so Neumann regularity applies. `s = μ^{3/5}` balances `s^{-1/2}μ^{1/2} = s^{1/3} = μ^{1/5}`.
- Step 2: right, because `ĝ = dZ² + h` has the same normal derivative on `Γ` as the Euclidean metric.
- Step 3: the decomposition has the right boundary values on all pieces; `∇h_0(0) = 0` by symmetry; the error constant does not depend on `δ_0`.
- `c_0 > 0` is right (Hopf). Numerically `c_0 = 0.42937`, direction `-∂_{X_1}`.
- Comparison function `β`: `(3/5)(1+2/3) = 1` and `(3/5)(32/5) = 3.84 < 4`; right.
- The choice of constants is not circular: `δ_0` must satisfy `C <= c_0/(100δ_0)`, then `c_1 <= c_0/(100C')`, with `C, C'` from Euclidean estimates that do not involve Lemma 7.
- Explicit test with `δ_0 = c_1 = 10^{-3}`: the worst case over all boundary data in [0,1] of the relative error in (5.6) is 0.003 (allowed 0.02). `w̃_3 >= 0.985` at `|Y| = 0.01δ_0` (needed 0.9).
- T13 (same geometry as under Lemma 7): `w_3^{ref}(p) = 0.98`; the two quantities in (5.8) decrease from 6e-4 to 2e-5 and from 7e-3 to 2e-4.

## 3. Issues

No FATAL issue. No MAJOR issue.

1. **MINOR. Section 5, l. 141 and Lemma 7: the constants depend on `δ_0`, which is not yet fixed there.** Examples: `H(∂B_{i,1}) ≈ 4/(δ_0d)`, and the Sobolev/trace constants of `B_1×[-δ_0/10,0]`. This is harmless, since Step 3 of Lemma 8 uses none of them, but the reader has to verify that. *Repair:* say so in one sentence, or fix numbers. The source uses `δ_0 = c_1 = 10^{-5}` with explicit estimates: `520/3 < 250 = 1/(400δ_0) < a_0/100` and `180c_1 < 1/400`, with `c_0 >= 3/(8·2^{1/2})`.
2. **MINOR. Lemma 6(a), l. 113: "`G` is open" and "smooth embedding on `G×[0,1]`" at `t=1`.** There the flow reaches `∂W = S`. *Repair:* extend `g, u` smoothly across `S`; since `∇u ≠ 0` on `S`, `W = {u <= 1}` locally.
3. **MINOR. Lemma 3(b), l. 58: add "`C_6 >= 1`".** Section 6 uses `θ = 1/(100C_6)` and needs `a_0/40 + θa_0 <= a_0/20` and `θ <= 1/40`.
4. **MINOR. Lemma 1(ii), l. 37: `P'` has edges along `Σ_t∩S`.** *Repair:* note that the divergence theorem is used on a Lipschitz domain and that the collars of `Σ_t` are taken tangent to `S`.
5. **MINOR. Section 0, l. 17: `A` and `c` depend on `(Ω,g)` and `q`**, whereas l. 21 declares `c` absolute. Only independence of `ρ` is needed. *Repair:* say so.
6. **MINOR (cosmetic). Lemma 4, l. 81:** the condition `32ε_0² < e^{-2}` already follows from `32ε_0² < 1/16`.
7. **MINOR, outside my scope. Section 8, Remark (several boundary spheres): one step is missing.** If `u` has Neumann data on `S_2,…,S_k`, then `Σ_{t_0}` has boundary on these components, and "`∂𝒰 ⊂ ∪Γ_m`" (Section 6, Step 2) is no longer automatic. It is still true: on `Σ_{t_0}∩S_j` the vectors `ν, ∇w_1, ∇w_2` are tangent to `S_j`, so `∇^Tw_1` and `∇^Tw_2` are parallel. This contradicts `d⁴|∇^Tw_1∧∇^Tw_2|² >= (9/100)a_0⁴` on `𝒰̄`, so `𝒰̄∩∂Σ_{t_0} = ∅`. *Repair:* add this sentence if the Remark is used. Note also that the Remark gives `D∩S_1 = ∅` only for the small component `S_1`. The extension of (1.2) to a Neumann part is right (derived; numerically `-1.68856` against `-1.68857` in equality form).

## 4. Dependence of the constants

| Constant | Depends on |
|---|---|
| 28, 120, 60 | nothing |
| `C_1` (3.1) | half-ball kernel, interior estimates, 28 |
| `C_6, C_7` | nothing |
| `c_0` | fixed Euclidean problem |
| `δ_0`, then `c_1` | `c_0` and Euclidean estimates |
| `C` in (5.1)-(5.5), (5.8) | `δ_0` only |
| "small ρ" | `a, δ_0, c_1` |
| `C_*` (Lemma 2), `C^{2,α}` bound (Hadamard) | `(Ω,g)`, `ρ_in`; they disappear in the limits and enter no later estimate |

No constant called absolute depends on `ρ`, `p` or `(Ω,g)`. Above `Σ_0` only `R >= 0`, `H_S >= 0`, `b_1 = 0` and the connectedness of `S` enter, through Lemmas 1 and 2.

## 5. Where I expected a gap, and why there is none

- Hidden use of the unknown geometry in `W` for the `w_i`: it enters only through (1.1) and the Dirichlet principle.
- Gauss-Bonnet for level sets of `w_i` that meet `S`: sign and boundary term verified analytically and numerically (T2).
- Critical points of `u` or `w_i`: handled by Lemma 3(a), by `G`, and by the regularisation `(|∇w|²+ε²)^{1/4}`.
- Mixed Dirichlet/Neumann edge in Lemma 8: only weak formulations are used there, and regularity is used only near `Q_0`.
- Form in which the lemmas are used later: Sections 6-7 use (1.1)-(1.2) through (2.2), (2.4), (5.1); further (2.1)-(2.3), (3.1), (4.1)-(4.3), Lemma 6(b), (5.1), (5.2), (5.4), (5.6)-(5.8) and Lemma 3(a)-(d). In each case the form used is the form proved, including `∇e_i` containing `∂_z`, the radius `d/4 >= r_b + d/8` for the maximal function, and the separation `>= 3d` in (5.2).
- Comparison with the source (`sources/commons/m5950/proof.md`, Sections 2.3-3.4): no hypothesis was lost. Mean curvature `< 2` is not used there in Lemmas 3.1-3.5 beyond an upper bound for `|H|`. The extra assumption there, `F_top ⊂ int Ω`, is not needed here.

## 6. What I did not check

- Sections 6-7 were not refereed. I read them and noticed no error, but this is not a verification. Section 8 was checked only for Issue 7.
- Standard facts were taken as known: Hopf lemma, Sard, coarea formula, Vitali, Hajłasz, relative isoperimetric inequality, Dirichlet/Neumann regularity, existence for the mixed problems.
- (5.5), (5.7), (5.8) were tested numerically only for `i=3`, in one flat touching geometry, with `δ_0 = 0.1` (larger than the text allows). There `|S|` is not small and (2.1), (2.2) do not hold with the stated constants. A geometry satisfying all hypotheses and (0.1) with small `ρ` cannot be tested, since the lemma says that none exists.
- I did not compute `ε_0`, and I did not check how Lemma NT is applied elsewhere ("reading (U)").

Scripts (all in `reviews/scratch_R3a/`): `t1` pointwise identity; `t2` Neumann version of (1.1), with `t12_run.txt` for the extension of (1.2); `t3` eccentric spheres; `t4`, `t4b`, `t9` Lemma 5 and source geometry; `t5`, `t6`, `t11` constants of Lemma 8; `t7` flow tubes; `t8` Schwarzschild, Lemma 3(d), exponents; `t10` touching capacity; `t13` finite elements for `w_3`.
