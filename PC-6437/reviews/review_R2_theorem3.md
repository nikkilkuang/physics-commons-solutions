> **Header note (added for the submission).** Report of review R2 of the follow-up run: a fresh-context review by
> another instance of the same AI model (Claude Opus 5.6), not an independent review. It checked Theorem 3 of the
> earlier text of `../solution/strict_v2.md` (the first run's draft); the follow-up run applied its minor points with
> `../code/fix_strict_v2.py`. Unchanged below the line except that the container path of the run folder is removed
> (`../EDITS.md`). Its line numbers refer to its frozen input `input_R2/theorem3_text.md`, which is not included
> (earlier texts of the parts of `strict_v2.md` that it names). The scripts of `input_R2/` are byte-identical to the
> scripts of the same names in `../code/`. Its working folder `scratch_R2/` is not included. Its session is
> `../trace/followup/subagents/review_R2_theorem3-a52f6a2db8a28bea7/`.

---

# Review R2: Theorem 3 ("an overlap class with no exterior at all")

Text: `reviews/input_R2/theorem3_text.md` (Sections 0, 3, 4). Own scripts and outputs: `reviews/scratch_R2/r2_*`.

## Verdict

**Proved by this text**, relative to the cited theorems (Brendle-Marques-Neves Thm 5; De Philippis-Maggi 1402.0549 Thm 1.10 + Lemma 6.1 and 1407.4834 Thm 1.5; Dong-Song Thm 1.3; the positive mass theorem). I tried to break every step and did not find a gap.

- FATAL: none.
- MAJOR: none.
- MINOR: nine points, all wording or one-line additions. None of them changes a statement or a constant that is used later.

The proofs of the cited theorems were not checked. Their statements and hypotheses were compared with the LaTeX sources.

---

## Problems by severity

### FATAL
None.

### MAJOR
None.

### MINOR

**m1. `O_ε` must be removed from one sheet only (3.4).** "`P_1 = V_- \ (S_- ∪ int O_ε)`". `O_ε` is a subset of `R^3`, but `V_- = (R^3 \ U_-^ε) ∪ J` is only immersed, and the text itself says (Setup of 3.3) that the image of the finger "may enter `B_1`". If `O_ε` is read as `F_V^{-1}(O_ε)`, a piece of the finger is removed as well, `∂P_1` is not `Y_-^1 ∪ 𝒮_ε`, and `V_ε ⊂ P_1` fails.
*Fix:* say that `O_ε`, `𝒮_ε` and the rays `R_x` are taken in the sheet `R^3 \ U_-^ε`, not in `J`. With this reading everything in 3.4 is correct.

**m2. Definition of `ε_1` (Lemma 3.2, step 6).** "`ε < ε_1 := 1/(7C_2)`". The lemma also uses the earlier smallness conditions (`∂B_ε \ B_{1/4}` independent of `ε`; injectivity of `(p,t) -> p - tν(p)` for `t <= 7ε`; `H_Y < 0` over `B_{3/4} \ B_{1/2}`, which needs the `O(ε)` closeness of `Y` and `∂B_ε`).
*Fix:* `ε_1 := min(1/(7C_2), these thresholds)`; all are class constants.

**m3. Uniform equivalence on the unbounded set (3.5(a)).** "(The metrics are uniformly equivalent to the flat one on these sets.)" For `{|x| > ϱ_0}` the convergence `ω_{ε_j} -> 1` is only known on compact sets.
*Fix:* not needed in this form. Since `u >= 1` and `w >= 1`, we have `ω_j >= 1`, so the flat perimeter is `<= area_{g_j}(∂Z_j)`, and (a) can be done with flat volumes. (Or: `w` is harmonic on `{|x| >= ϱ_0}`, `w -> 1` at infinity, so `sup w <= max(1, max_{|x|=ϱ_0} w) -> 1`.)

**m4. Boundedness of `q_Q` (Lemma 3.3, step 1, case B).** "a bounded integer valued function `q_Q`" is asserted. `spt S_0` and `T` may intersect badly, so `N \ (spt S_0 ∪ T)` may have infinitely many components.
*Fix (one sentence):* `k̂ = k̃ + q_Q∘pr` is locally constant off `pr^{-1}(spt S_0)`; `N_c \ spt S_0` has finitely many components `G_i`, whose closures have finite intrinsic diameter; a path of length `<= L` in `G_i`, lifted from a fixed point, stays in a compact part of `Ñ` and hence in finitely many copies, so `k̃`, and with it `q_Q`, varies by a bounded amount on `G_i`.

**m5. Star-shapedness of `𝒮_{1,ε}` ("By (3.8) `𝒮_{1,ε}` is star-shaped").** (3.8) gives `<n_O,x-p> > 0`, which is a local statement; injectivity of `x -> (x-p)/|x-p|` and "`R_x` does not meet `O_ε` again" need a word.
*Fix:* for the profile curve in polar coordinates `(ϱ,ϑ)` about `p`, `<n_O,x-p> = ϱ²|dϑ/ds|` up to a fixed sign, so `ϑ` is strictly monotone on the arc and the top; the directions of the points of part 1 (angles from the upward axis `> 137.8°`) are not directions of arc points except near the common end point. So every ray through `𝒮_1` meets `𝒮` once. (Or: the circle touches the axis at `p`, so a ray from `p` meets it in exactly one more point.) Checked numerically, too.

**m6. Order of choices in step 2 of Lemma 3.2 (dependence of the constants on `N`).** The order of choices is correct (`ε`, then `ς` and `N = N_ς`, then `z_*`, which depends on `N`), but it is only implicit ("`C(N)` independent of `z_*`").
*Fix:* state the order once. In particular `z_*` and the normal collar that contains `T` depend on the uncontrolled geometry of `N` near `∂M`; this is harmless, because nothing later depends on `1 - b(z_*)` (in (3.7) both `H_W/sin θ` and `∂_ν̄b/sin²θ` carry the same factor `1/sin θ >= 1`).

**m7. Step 7 of Lemma 3.2.** "A curve in `X` from `W` to a point where `h ≠ 0` has to enter `S` through the points of depth 0". *Fix:* say that the depth, extended by 0 off `S`, is a Lipschitz function on `X` with constant `<= 1`, also along `Y` where `χ -> 0` (because `t <= 6εχ`). Then the claim is immediate.

**m8. Lemma 3.3, step 2.** The sentence "equal to `P` away from `∂D`" should be complemented by: the rounding takes place in `{|z| < 4.5ε}`, so `P_1 ⊂ P_2`, which is what allows one to use (3.9) on `P_2`. (True, since `∂D ⊂ {|z| <= z_*} ⊂ {|z| < 4ε}` and the waist is at `4.7ε`.)

**m9. Scope (optional).** The proof gives more than is stated: Lemma 3.1 only uses `H_∂M <= H_ε` (strictness comes from the conformal factors). So there is also no exterior with equal metrics and `H_∂M <= H_ε`. This is worth one line, because by the conformal trick quoted in 4.1 ("raises the mean curvature of an exterior to any larger function") the two statements must stand or fall together.

---

## Log of the verification

### Item 1. The class (S1)-(S5)

- `ρ_1` exists: an even mollifier supported in `[-1,1]` reproduces `1` for `|t| <= 9` and `|t|/10` for `|t| >= 11`; `ρ_1'' <= 0.1`, `ρ_1 <= 1.1` on `[9,11]`, so `ρ_1ρ_1'' < 1`. By convexity `ρ_1 >= max(1,|t|/10)` and `ρ_1 - tρ_1' >= 0`, so `D_ε ⊂ D_0` and `D_ε` increases as `ε` decreases to `0`. Hence `int D_0 = ∪ int D_ε`, and (S5) gives two points of `int B_ε` with the same image for small `ε`.
- Example: `B̄_1` lies in the ball of radius 15 and is at distance `>= 5` from the cavity ball, so (S1) holds with exact cones. `sup r/|z|` on the cavity ball is `4/√84 = 0.4364 < 1/2` (S3). The capsule has distance `>= 8.5` from `B̄_1` and meets the left wall in a disc (S4). Its tip overlaps the shell in a set of volume `≈ 0.67` (S5). `D_ε` is a ball with an unknotted blind hole, hence a ball; attaching `J` along a boundary disc keeps this. (`J` has a cuspidal edge along the rim of the disc if `∂(D_0 ∪ J)` is smooth; this is harmless, `J` is only used as a topological ball.)
- So the `F_ε` are smooth immersions of a closed ball, smooth up to the boundary, not injective on the open ball. The class is not empty. Script `r2_example.py`.

### Item 2. Lemma 3.1

- **[BMN].** Source, Theorem 5 (label `thm.B`): `M` compact, `g - g̃ = 0` at each point of `∂M`, `H_g - H_g̃ > 0`; then `R_ĝ >= min{R_g,R_g̃} - ε` pointwise, `ĝ = g` outside `U`, `ĝ = g̃` near `∂M`. Mean curvature vector `= -H ν` with `ν` outward, so `H > 0` for a ball. This is what the text quotes.
- Signs: on the collar `[0,κ)×S²` the outward normal at `t = 0` is `-∂_t`, so `H(g_1) = -H_N(g_1) > -u^{-2}(H+4∂_ν log u) = H(g_2)`. Correct, with `g = g_1` (kept outside), `g̃ = g_2` (kept near the boundary). Cross-check: the mean curvature of the slices drops from the body value to the smaller value on the side of `M`, which is the good sign for `R`.
- Compactness: at `t = κ'` the metric `(1+c(κ'-t))g_1` has mean curvature `H_{g_1} - c` with respect to `∂_t`. So both boundary components satisfy the hypothesis. `R_g̃` is irrelevant away from the two boundary components, since `ĝ = g_1` there.
- The function `v_1`: `χ_1`, `ζ` exist by minimising the Dirichlet integral (Sobolev inequality on the AF manifold `M`), Hopf gives `∂_Nχ_1 <= -c`. Then `v_1 = ψ_0∘f` on `∂M`, `Δv_1 = -f_1`, `∂_Nv_1 <= C - Λc`. Correct. `v_1 + Λ = O_2(|x|^{-a})`, `a > 1/2`, so the rescaled metric is AF of order `> 1/2`, `R ∈ L¹`.
- Nonorientable `M`: the orientation cover is connected, has two boundary spheres with the same data and two ends. `N` then contains two copies of the body; only one is used later, the other one lies in the smooth interior of `X` and plays no role. Correct.
- `Δψ_0 = -3(1+|x|²)^{-5/2}` checked by CAS.

### Item 3. Lemma 3.2

*Steps 1, 2.*
- `𝓕(Ω) = ∫(1+<V_b,ν_Ω>) + ∫(h - div V_b)`: recomputed, signs correct. Lower semicontinuity (Reshetnyak on the open set `int X_c`) and compactness are fine.
- `(3.1)`: `div n = ρ''/(1+ρ'²)^{3/2} - 1/(ρ(1+ρ'²)^{1/2})` by CAS; `-9.95/|z|` on the cones.
- `ξ = cos α N_Y - sin α e` on `Y^+`, `<ξ,N_Y> = b`; `∂_s(1+|∇(τ∘π)|²)^{-1/2} = cos α sin²α A_Y(e,e)`; on the flat cylinder `div ξ = -cos α(1/ε - π/2a)`: all confirmed (`r2_symbolic.py`, sections 2, 3). In the metric `u⁴δ` one has `|∇^Yτ| = tan α` because `u` depends only on `z` on `W`. `cos α >= 1/2` gives a bound `-c` independent of `z_*`; `τ`, `∇τ`, `∇²τ` are bounded independently of `z_*` since `|tan α| <= √3`.
- The comparison `𝓕(Ω\T) - 𝓕(Ω) <= ∫_{Ω∩T}(div ξ - h)`: recomputed, correct. The barrier works on all of `Y` except `W ∩ {|z| <= z_*}`: outside `B_{3/4}` because `|h| = C_1+1 > H_Y`, over `B_{3/4}` because `H_Y < 0`. For `Y_-` the functional of the complement has `(-b,-h)`; correct.

*Step 3.*
- [DPM] sources: 1402.0549, Theorem 1.10 (almost-minimisers of `∫Φ + ∫σ`, `σ` Lipschitz, strict bounds; `M ∩ ∂H` is the relative boundary of the contact set; `C^{1,1/2}` up to an `H^{n-2}`-null set); Lemma 6.1 (reduction to `σ = 0` with a new elliptic integrand); 1407.4834, Theorem 1.5 (`H^{n-3}`-null for `σ = 0`, so empty for `n = 3`). The combination used is legitimate. For the area of a Riemannian metric in a flattening chart `σ = bΦ(x,n_0)` and `Φ` is even, so the condition is `|b| < 1`. Since `M ∩ ∂H` is the relative boundary of the contact set, tangential touching from inside is excluded, which is needed for `D ∩ Y = ∂D`.
- Young's law there, `∇Φ(ν_E)·n_0 = σ`, gives `<ν,N> = -b`, i.e. `cos θ = -b` in (3.4).

*Step 4, (3.4)-(3.7).* Recomputed by hand: `D_sν = -∇φ + A(V^T)`, `V^T = φ cot θ η`, `N = cos θ ν - sin θ η`. This gives (3.5); `η = (cos θ ν - N)/sin θ` gives `k_g = cot θ A(e,e) - A_W(e,e)/sin θ` and (3.6). Independent tests:
- exactly solvable examples: horizontal disc in the unit ball (`F'' = -2π`), spherical cap over a plane with `h = const` under homothety: agreement as symbolic identities;
- own code `r2_second_variation_3d.py`: wall, surface, `b`, `h` and variation without any symmetry in flat space, exact `t`-derivatives of the integrands: `d²𝓕 = 5.741790784302`, formula the same, difference `< 2·10^{-15}`; (3.6) pointwise to `10^{-15}`. (A first version with a cone point at the centre disagreed; that was an error of my test surface, not of the formula.)
- The script of the text (curved metric, axisymmetric base) runs and gives relative errors `<= 7.3·10^{-11}`.
- Bracket: `k_g + (-(1+o(1))/ε + π/8ε)/sin θ <= k_g - 0.6/ε`, since `1-π/8 = 0.6073`. Correct for all `θ`, also if `b(z_*)` is close to 1.

*Steps 5-7.*
- Weighted length: second variation recomputed by hand and tested with 40 digits for a general metric, weight and curved free boundary (`r2_weighted_length.py`): difference `3·10^{-37}`. The boundary term is `-k_g w(0)ψ(0)²` with the sign of the text.
- Insertion: `-∫w''ψ² = w'(0)ψ(0)² + 2∫w'ψψ'`, `w'(0) = (k_g-κ_b)w(0)`, so the `k_g` terms cancel. `sup_y(χ'^2+χχ'y-¾χ²y²) = (4/3)χ'^2`. With the linear cutoff: `0.6/ε <= 4/(9ε) + C_2`; `0.6-4/9 = 0.1556 > 1/7`. Correct.
- The minimising curve touches `∂D` only at its start, since otherwise a later part is a shorter competitor (`w > 0`).
- Not circular: `|∂_νh| <= C_2/ε` holds everywhere, and only afterwards one concludes `h = 0` near `D`. Then `φ = 1` and Gauss-Bonnet give `χ(D) > 0`, so `D` is a disc and `∂D` is the essential curve of step 5.

### Item 4. Section 3.4 and Lemma 3.3

*Closing surface.*
- Own ODE solution: `z_1 = -8.00247`, `β_0 = -0.10048`, `a_1 = 11.1171`, `z_c = 3.0583`, steepest slope `1.10608`; where `<x,n_O> <= 0`, `H_O <= -0.0100`. All claimed inequalities hold. The interval script of the text runs and passes.
- (3.8) by CAS. `H_O <= 0` on part 1, `H_O = 0` on the top, `<x,n_O> = z_c+a_1 > 0` there.
- `P` is smooth at the waist circle: `r(z) = 1` to infinite order at `z = -4.7`, and `X_-` lies on the axis side of `W`.

*(3.9).* `dA = ϱ³/<n_O,x-p> dω` and Cauchy-Schwarz give the factor `sup q_0|x-p|²/<n_O,x-p> = sup(3.8) = 3/4`. In the metric `u⁴δ` with `1 <= u <= 1+ς`: left side `<= (1+ς)²·`flat, right side `>=` flat. The rays have `r >= 0.904|z| + 2.765ε`, so they miss the tunnel, the cone and, by (S3), cavity and slab. Own finite element computation of the best constant: `0.53` on the domain of all rays through `𝒮`, `0.60` on the domain of the rays through arc and top only; so `0.85` has a wide margin (`r2_trace.py`, `r2_trace_arc_only.py`).

*Step 1.* Case A: two sides, because `D` is connected, two-sided and properly embedded. Case B: `N \ T` is connected, `Ñ` is the infinite cyclic cover, `∪_{k<=0}N_T^{(k)}` has the single boundary sphere `T^-` of copy 0, and removing `int B_-^{♭(0)}` leaves `D ∪ Y_-'`. `k̃ >= -1` implies `k̂ >= -q_1-1`, and `k̂ >= -q_1-1` implies `k̃ >= -2q_1-1`. So `E` contains copies `0,-1`, `S_1` is compact, is a union of components of lifts of `spt S_0` (the jump of `k̂` is constant on components), and is disjoint from copy 0. `q_Q = 0` near the ends, so finitely many full ends remain. Correct with m4.

*Step 2.* `X_-` has the edge angle `θ` or `π-θ`, in `(0,π)`. The envelope of inner balls of radius `r_0` is a tube with `H_∂ >= 1/r_0 - C(P)`; mollification of a `C^{1,1}` surface with `H_∂ >= 0` a.e. gives `>= -σ`. Correct.

*Step 3.* Order of choices (`r_0`, then `C(P)`, `a_0`, then `σ`, then `P_2`, `q`, `f`) is consistent. `0.85+0.05 = 0.9`, so the quadratic part is `>= 0.1‖∇φ‖²`. `w = |w|` by uniqueness, `w >= 1` by the strong maximum principle and `∂_nw = qw > 0`. New mean curvature `>= 3σw^{-2}`. Energy: `‖∇φ‖ <= 10((∫q)^{1/2}+ε) <= Cε^{1/2}`. Fluxes: `Φ_i >= 0` needs `a > 1/2` only; `ΣΦ_i = ∫f + ∫qw`. Mass `2ς + Φ_1/2π <= Cε`, with a universal constant, independent of `M`: the unknown geometry of `X_-` enters only through terms multiplied by `σ` and `f`. Consistency check of the signs in (3.9)-(3.11): in the model with `M` flat, `D` the flat disc at `z = 0` and `σ = f = ς = 0`, a boundary element computation (`r2_flat_model_bem.py`) gives `1.8 <= w <= 2.2` on `∂P` and a mass of about `42.6ε`. The Penrose inequality requires at least `sqrt(A/16π)` for the minimal enclosing area `A`, and an enclosing surface that I found gives the upper bound `42.44ε` for this number. So there is no contradiction, but the margin is thin: `0.18ε`, i.e. 0.4%. The discretisation error of each value is 0.1-0.2%; the difference of the two is stable under refinement (`0.1745, 0.1753, 0.1757`). This is a test of the signs, not a proof of anything.

*Step 4.* `R_g̃ = 2K + 4Λ`, `H_g̃ = 0` at `t = 0` (CAS); `H_{w⁴g} > 0 = H_g̃` is the hypothesis of [BMN]. `g̃` is even in `t`, so the double is smooth.

*Convergence.* `w` is harmonic for a smoothly convergent metric on `V_ε`, `‖∇w‖ -> 0`, `‖w-1‖_{L^6} -> 0` near infinity, `int V_0` connected. Correct.

### Item 5. Section 3.5

- **[DS]**, Theorem 1.3 of the source: complete AF 3-manifolds (by their definition smooth, orientable, connected, *finitely many ends*, order `> 1/2`, two derivatives, `R ∈ L¹`), `R >= 0`, mass of *one* end `-> 0`. No assumption on the topology or on the other ends. Conclusion: open `Z_i` with smooth compact boundary, `area(∂Z_i) -> 0`, the end is in the complement, pointed measured GH convergence of `(M_i\Z_i, d̂_i, p_i)` to `R^3` *for any choice of `p_i`*, `d̂_i` the length metric inside `M_i\Z_i`. The text quotes it correctly and `𝒫_j` satisfies the hypotheses.
- (a): see m3; with `ω_j >= 1` and the relative isoperimetric inequalities it is correct.
- (b): added argument for the measure of bad pairs: write `x = y-sω`, `x' = y+s'ω` with `y ∈ ∂Z_j`; `dx dx' = (s+s')²|<ω,n>| dA(y) dω ds ds'`, so the measure is `<= Cϱ⁴ area(∂Z_j)`. A segment that starts outside the open set `Z_j` and avoids `∂Z_j` stays in `D_j`. Uniformity over `x,x' ∈ 𝒢_j` is clear: choose `x''` in `B_{r_j}(x')` with `r_j -> 0` slowly.
- (c), (d): correct. One `L ∈ Iso(R^3)` for the whole chain, since consecutive maps agree on an open set. `y_* ∉ B_{4ϱ}(x_*)` is automatic, because `F_V` is injective on embedded balls. The contradiction uses only that `F_V` is not injective on `int V_0`, so it also covers a finger that overlaps itself.

### Item 6. Consistency with existence results; role of `H < 0`

- **`H > 0`.** Exteriors always exist: change `(B̄,F^*δ)` conformally to `R > 0`, keeping the metric on the boundary and the outward mean curvature near `H`; then lower the outward mean curvature to `-H` by [BMN]. This needs `H > -H`. One obtains a compact `P` that induces `(γ,H)` with respect to the normal into `P`; a small neck to an almost flat `R^3` gives an exterior (with a horizon). On the tunnel wall `H = -1/ε`, and [BMN] would have to *raise* the outward mean curvature from `-1/ε` to `1/ε`. So the construction fails exactly where Theorem 3 needs it to fail. No contradiction.
- **Where `H < 0` is used:** (i) barrier over `B_{3/4}`; (ii) `H_W/sin θ` in (3.6), the source of `κ_b`; (iii) `H_∂ = 1/ε > 0` on the strip of `W`; (iv) `H_O <= 0` on the neck of the closing surface. The length of the tunnel (`|z| <= 9ε`) is also used.
- **Test case.** For a hole with a thin lip (length much smaller than the radius) the lip has `H > 0`; (i)-(iii) fail there, as they must. And a body with an almost closed cavity always has `H < 0` somewhere on the cavity wall, so the class never meets the case `H >= 0`.
- **Openness.** According to the remark on small overlaps in 4.2, exteriors exist for fixed `ε` and very small overlap. (That remark rests on the proof of Theorem 2, which I have not seen.) This does not contradict Theorem 3, in which the overlap is fixed and `ε -> 0`: `ε_0` depends on `(D_0,J,F_0)` and has to tend to 0 with the size of the overlap.
- **Limit `ε = 0`.** The statement becomes: the cavity wall with the finger has no fill-in with `R >= 0` and matching data, which is the rigidity case of the positive mass theorem with corners. Theorem 3 is its stable version with an opening of capacity `O(ε)`. The mass `O(ε)` is what one expects.
- **Same data from an embedding?** An embedded sphere with the data `(γ_ε,H_ε)` would have a flat exterior. It does not exist: on `S²` the pair `(γ,H)` determines the immersion up to rigid motions (the difference of two second fundamental forms is a holomorphic quadratic differential).

---

## Attempts to break the proof that did not succeed

1. Wild geometry of `N` next to `∂M` (the [BMN] collar has thickness `e^{-λ²}`): affects only `T` and `z_*`; all estimates for `D` use data on the body side of `W`, where the metric is `u⁴δ`, and `R >= 0`.
2. `D` enters the slab, i.e. the body, or comes close to the finger or to a second copy of the body through `M`: allowed; the depth stays `< 3ε`, `D ∩ Y = ∂D`, and `V_ε` lies in `P_1`, which is disjoint from `D`.
3. Hidden mass, further ends or topology on the side `X_-`: they stay in `P`, and the bound of the mass of the end of `P_1` does not see them. This is used correctly, and it is why the multi-end version of [DS] is needed.
4. `D` non-separating: case B is needed and is correct.
5. Circular choice of `ς`, `z_*`, `σ`, `r_0`, `f`: none found.
6. The finger image inside `B_1` or inside `O_ε`: only the wording m1.
7. `𝒬'` cut off by `Z_j`: excluded by (a), because `𝒬'` reaches into `{|x| > ϱ_0}`.

## Not checked

- Proofs of the cited theorems.
- The novelty claim and the statements about [AJ19], [J18], [A19] and `solution.md` in Section 4 (sources not in the allowed list). The proof of Theorem 3 does not use them. The existence statement for `H >= 0` was only checked by the sketch in item 6 (for `H > 0`).
- Theorem 2, and the remark on small overlaps in 4.2, which uses its proof.
