> **Header note (added for the submission).** It is a report of a reviewing subagent of the follow-up run: the same model as the author, with a fresh context and a brief written by the run, so it is not independent. It reviewed Lemma NT′ (Part B, Section 8) and Theorem P, Sections 0-2 (Part A). The run applied its repairs afterwards; the texts in `solution/` are the later ones. The input copies and scratch folders that it names (`reviews/input_*`, `reviews/scratch_*`) are not included; its session, with the brief, is in `trace/subagents/` (see `reviews/README.md`). Changes: container paths only (`EDITS.md`).

---

# Referee report R5: Lemma NT′ (lemmaNT.md, Section 8) and Theorem P, Sections 0-2

Files: `reviews/input_R5/lemmaNT.md`, `theoremP.md`, `issue5950_proof.md` (only Lemmas 4.3 and 4.5).
Scripts: `reviews/scratch_R5/` (`t1` to `t5`). They are floating-point tests, except `t4` (exact rationals) and the counting part of `t3`. They support the derivations and do not replace them.

## 1. Verdict

| Part | Verdict |
|---|---|
| (1) Lemma NT′, Step 1 (`b_1 = 0`, several components), given Sections 0-7 | **proved by this text** |
| (1) Lemma NT′, Step 2 (covering) and last statement | **proved by this text** (Issue 1: one reference covers only minimal boundaries; this is the only case Theorem P uses) |
| (2) Hypothesis (E), (S) ⇒ (E), (U) ⇒ (E) | **proved** (immediate) |
| (3) Theorem P, Section 2 (Lemma NT as quoted, Lemma 2, Steps 1-5) | **proved by this text** |
| Lemma 1 (smoothing) | **proved by this text**; nothing in it uses `M = R^3 \ B` |

I was asked to find a gap. I found none: no FATAL and no MAJOR issue. Four MINOR issues are in Section 3; none changes a statement or a constant.

## 2. What was checked, and how

### 2.1 Lemma NT′, Step 1: is the list of changes complete?

I listed every place in Sections 0-7 where `S`, its connectedness, its topology or the closedness of `Σ_t` enters (text search plus reading), and redid each of these steps with `u = 1` on `S_1`, `∂_υu = 0` on `S'`.

| Place | What is used | With `S'` |
|---|---|---|
| Lemma 1(i) | `{w=1}` connected | `{w=1} = S_1`. A component of `{w>=t}` that misses `S_1` has boundary in `Σ_t ∪ S'`, so its energy is 0. Same for `{w<=t}`. Mayer-Vietoris over Q as before. "`S` is a sphere" is never used. |
| Lemma 1(ii) | Neumann data on `S` | `S` was never assumed connected here. |
| (1.1) | `H_{P_1} >= 0`, `χ <= 2` | `P_1` may have any number of components; the bound does not see how many. |
| (1.2) | `P_1 = ∅` | Needs the extension; see below. |
| Lemma 4, barrier `h` | `u <= 1` on `∂D`, shell in `int D` | True also where `D` touches `S_2`, because only values on `∂D` enter. |
| Lemma 4, (2.4) | `C² <= \|S\|∫_Sv²` | The flux through `S'` is 0, so `C² <= \|S_1\|∫_{S_1}v²`. |
| Lemma 4, Hadamard | Green's formula for `u_{ρ_a}, u_{ρ_b}` | The term on `S'` vanishes, since both functions are Neumann there. |
| (2.2) | `-∫_SH_Sv <= 0` | `S_1` (as `P_+`) and `S'` (as `P_1`) both have the right sign; the number 28 is unchanged. |
| Lemma 5 | only the shell | Unchanged. |
| Lemma 6 | the flow leaves `W` only through `S`, at `t = 1` | `X_u` is tangent to `S'`, so curves from `Σ_0` never reach it. `u < 1` on `S'` by Hopf, so `Φ(x,1) ∈ S_1`. Points of `Σ_{t_0} ∩ S'` are a null set outside `G^-`. |
| Lemma 7 (5.1), (5.2) | Neumann data on `S` | Unchanged for several components. |
| (5.5) | `∂_υw_i = 0` and `ν = υ` at the end point | The end point lies on `S_1`; both hold. |
| Lemma 8 | local in `D_{1-ρ}` | Unchanged. |
| Section 6, Steps 2-3 | `Σ_{t_0}` closed, `∂𝒰 ⊂ ∪Γ_m` | Fails in general; the text repairs it correctly (below). |
| Section 7 | functions on `Σ_0` | Unchanged. |

So the list in Section 8 is complete. Two entries need an argument:
- **(1.2) with a Neumann part.** I get `∫wΔφ = ∫_{P_+}(∂_υφ - φv) + ∫_{P_0}φv + ∫_{P_1}w∂_υφ`. On `P_1`, `∂_υφ = (v²/φ)(κ - H_{P_1})` with `κ = II(τ,τ)` the geodesic curvature with the Gauss-Bonnet sign. In the limit `∫_{P_+}v² - ∫_{P_0}v² <= ∫_0^1 2πtχ(Σ_t)dt <= 2π`. This agrees with the text.
  - *Test `t1`:* `S²×[0,L]` minus small balls (`R = 2`, minimal boundary spheres), with one or two Neumann spheres, so that level sets are spheres, discs or annuli. (1.1) and (1.2), written as identities with the Euler characteristic term, hold with errors `<= 2e-6` in five configurations.
- **`𝒰̄ ∩ S' = ∅`.** On `Σ_{t_0} ∩ S'` the vectors `ν, ∇w_1, ∇w_2` lie in one plane, so `∇^Tw_1 ∧ ∇^Tw_2 = 0`. The lower bound `(9/100)a_0⁴` follows pointwise from the inequalities that define `𝒰̄`, so it would also hold at boundary points. Contradiction. Hence the left end points of the curves in `𝒰 ∩ {w_2 = q}` lie on the `Γ_m`, and the count `𝒩_2` stands.

*`D` touches `S_2` (test `t2`).* Flat unit ball touching a larger Neumann sphere from inside, `u = 1` on a small sphere elsewhere, `ρ = 1/16 … 0.002`. The flux identity holds to 8 digits and Hadamard's formula to about 5, `ρ·max v_0 <= 0.08`, the extended (1.2) holds (with the explicit extra term, since `H_{S_1} < 0` in this flat model), and `C(ρ)` stays bounded. So contact with `S_2` produces no blow-up, and the lemma rightly claims nothing about `S_2`.

The exponents of Sections 5-7 were recomputed (`t4`); they do not depend on `S'`.

### 2.2 Lemma NT′, Step 2

- *Class and cycle.* All `S_j` are spheres, so `H_2(Ω) -> H_2(Ω,∂Ω)` is onto, and `H_2(Ω,∂Ω) ≅ H^1(Ω) ≠ 0`. Barrier: see Issue 1.
- *`T_1`.* Components of `∂Ω` vanish in `H_2(Ω,∂Ω)`, and so does a separating surface. So some component is interior and non-separating. It minimises area in its class, so it is stable, and (H4) makes it a sphere.
- *`b_1` drops by one.* `0 = H_1(T_1 ⊔ T_1) -> H_1(Ω_cut) -> H_1(Ω) -> Q -> 0`.
- *(H4) is inherited*, because `int Ω_cut ⊂ int Ω`.
- *`T_j` may cut through `D`.* This is allowed: `D` is simply connected, so it lifts to a ball `D̃` that runs through finitely many copies of `P`. This is why `K_n` must be large.
- *Covering of `N`.* `N \ ∪T_j` is connected because `P` is. Theorem P needs the covering over `N` (the neighbourhood `U` in Step 4 leaves `Ω_i`), and the text provides it.
- *`K_n`.* Copies of `P` glued along a finite tree, so `b_1(K_n) = 0`. Counted for `𝔽_1, 𝔽_2, 𝔽_3` and `n <= 3` (`t3`): always one gluing fewer than copies. The boundary consists of copies of the `S_j` (`H >= 0`) and of `T_j^±` (`H = 0` for both normals). The other lifts of `S_1` are Neumann components. (H3) holds for `D̃ ⊂ K_n`.
- *`n -> ∞`.* Restriction shows that the energies increase with `n`; they are `< 1/4`, so the limit has energy `<= 1/4` (Fatou). `t3` shows this for the handle `S²×S¹`.
- *Last statement.* `q̃` lies on exactly one boundary component; the computation of Section 0 applies there.

### 2.3 Section 0

(0.1)-(0.3) were re-derived; they are correct, also in the strict form used in Step 2 (`dist(x_1,∂B) > a_i` gives `dist(x_1,c_1) < r - a_i`).

(E) forbids a subclass of the surfaces forbidden in (S) and in (U): a finite disjoint union of embedded spheres is a closed immersed minimal surface and a finite union of immersed minimal spheres. `R^3 \ B` is orientable. Since `M` is connected, the empty union does not enclose `∂M`.

*Example.* If the body sits in a handle between two small necks, neither neck encloses `∂M`, but their union does. So the word "union" in (U) and (E) is needed, and the text has it.

### 2.4 Lemma 1

Re-derived: `tr_{γ_0}K_0 = 2H - 2H = 0`; `|R(g^η)| <= C_1`; the three sign cases for `ΔΞ_δ`; `8κ_3c_2 = 8C_1 > C_1`; `ĝ_δ = b` to infinite order on `K_δ`; mass `φ_∞²m + 2κ_3δaφ_∞` with `φ_∞ = 1-κ_3δ`; positive mean curvature for `ϱ >= ϱ_0`. The order of the constants is now free of circularity.

Used about `M`: connected (maximum principle, Hopf), orientable, one AF end with compact complement, `∂M = ∂B` connected. Nothing else. `R > 0` on all of `M` inside `{|x| = 2ϱ_0}` also covers handles, which is what "Only spheres" needs.

### 2.5 Section 2

- **Lemma NT as quoted.** It is the second alternative of (H4) with `H = 0`. Under `g -> s^{-2}g`, `|S_1| <= ε_0²s²` and energy `<= s/4` are the right scaled forms.
- **Step 1.** Cutting at `{|x| = ϱ_0}` lowers the perimeter. Density argument: `v(3r/4) >= πr³/384`, so `c_4` is absolute. Connectedness of `Ω_i`: correct.
- **Only spheres.** Stability with `f = 1` gives `½∫(R+|II|²) <= 2πχ(T)`. A torus has `R = 0`, so it lies in `K_{δ_i}`, and `F|_T` would be a closed minimal immersion into `R^3`. The argument covers every `T ⊂ int Ω_i`, as (H4) requires, and not only `S_i`.
- **Step 2.** All balls lie in `B^{a_i} ⊂ K_{δ_i}` and have radius `s ∈ [r/2, r)`. At the first contact `D(σ) ⊂ Ω_i` and `int D(σ) ∩ S_i = ∅`. `r² <= 4s²` gives the area condition for each component. Contact with several components at once is excluded one component at a time.
- **Step 3.** The `Λ`-minimality was re-derived: `|∂B \ Ω'| <= |∂Ω' ∩ B| + Λvol(B\Ω')`, submodularity, and `B\Ω' ⊂ Ω\Ω'`. The competitor `Ω' ∪ B` is measured by `g^+` and by `ḡ` alike. So `Ω` is a `Λ`-minimiser of a *smooth* metric, and Allard applies. This repairs Issue 1 of report R4.
  - Two-sided variation: on `{w=0}` one has `∇w = 0`, and only there is `a_t^+ = a_t^-`. Test `t5`, trace-free jump of the second fundamental form, contact set of positive measure, `χ` of both signs: the one-sided derivatives agree in the limit if `H_- = H_+`, and differ if `H_- > H_+`.
- **Step 4.**
  - (i) `c_3` comes from #5950, Lemma 4.3, whose proof I re-derived. It uses only first derivatives of the metric, which are uniform by Lemma 1(b). So `C_3` is independent of `i` and `ρ`.
  - (ii) Density bounds on both sides give the Hausdorff statement. Start height `>= -C(ρr + |y-p|²)` and end height `<= w(y) + Cρr` give the length bound. `y -> z_y` is Borel (first hitting time of a closed set).
  - (iii) `D_r(c) ∪ U` is simply connected, so one lift carries `D_i`, all `σ_y` and `Σ'` at the same time. So all `y ∈ 𝒴` see the same pair `D̃, S̃_1`. The pigeonhole over sheets is needed, since different sheets may belong to different lifts, and it is done. For fixed `ρ` one takes `i` large; `c, A, C_3` depend on neither, and the integral is `π log(1 + c_5²/(ρr))`.
- **Step 5.** `S` has positive distance from `∂M`, so the convergence is smooth near `S`. No area is lost: `P_ḡ(Ω) <= liminf P_{ĝ_i}(Ω_i) <= lim P_{ĝ_i}(Ω) = P_ḡ(Ω)`. So the multiplicity is one and the components are spheres. `S` is stable because `Ω` minimises.

`ε_1 = min(ε_0/2, c_4^{1/2})` is absolute. `δ_1`, `c_3`, `C_3`, `A`, `c_5` depend on `(M,g)` and `p`, and are used only inside the contradiction.

## 3. Issues

No FATAL issue. No MAJOR issue.

**1. MINOR. lemmaNT.md, Section 8, Step 2, "a detailed proof … is in #5950, Lemma 4.5".** That lemma treats *minimal* boundary spheres; Lemma NT′ allows `H >= 0`. Theorem P uses only minimal ones, so nothing there is affected.
*Repair:* with `g_m = (1+ϱ_P/m)^4g` (`ϱ_P = 0`, `∂_υϱ_P = 1` on `∂Ω`) the boundary has mean curvature `H + 4/m > 0`, so the `g_m`-least cycle stays in `int Ω`. Curvature estimates for stable surfaces hold up to `∂Ω` after extending the metric, so the limit consists of closed embedded minimal surfaces in `Ω`. If one of them, `T`, touches `S_j`, write it as `t = -f` over `S_j` with `f >= 0`. Then `Δf + b·∇f + cf = -H_{S_j} <= 0` and `f = 0` at one point, so `f ≡ 0`, `T = S_j` (and `H_{S_j} ≡ 0`).

**2. MINOR (wording). lemmaNT.md, Section 8, "`ε_0` from Lemma NT".** Lemma NT only asserts that some `ε_0` exists. Say: "`ε_0` is the constant fixed in the proof of Lemma NT". This is legitimate, because all numbers that enter its choice (`2π` in (1.2), 28, 120, 60, `C_1, …, C_9`) are unchanged.

**3. MINOR (wording). lemmaNT.md, Section 8, Step 1, last bullet.** Section 7 also uses (2.3), through `∫ψ⁴ >= r_1²/L²` in Lemma 5. It is covered by the bullet on Lemma 4; add it to the list. In the same bullet on Lemma 4, one could add that the boundary term on `S'` in Hadamard's formula vanishes.

**4. MINOR (wording). theoremP.md, Section 2, Step 4(ii), "Let `ρ ∈ (0,1/16)` …, `z_y ∈ S_i ∩ U'`".** `z_y` lies within `Cρr` of `S`, so `z_y ∈ U'` only if `ρ` is small compared with the size of `U'`.
*Repair:* "Let `ρ ∈ (0,ρ_0)`, where `ρ_0 <= 1/16` depends on `U'`". Only `ρ -> 0` is used.

## 4. What was not checked

- Theorem P, Section 3 (including its use of [DS] and [BKKS] on manifolds with handles). I only verified that Lemma 2 is stated in the form in which Section 3.2 quotes it.
- Sections 0-7 of lemmaNT.md as a whole were taken as given, as instructed. I re-derived the steps in the table of Section 2.1 and re-read the rest; the steps that are local in `D` were not refereed again line by line.
- Standard theorems, used as known: interior regularity of minimising boundaries, Allard, [SY, FCS], curvature estimates for stable surfaces, White's maximum principle (as cited in #5950), expansion of harmonic functions on AF ends. The rest of #5950 was not checked.
- No example satisfies all hypotheses of Lemma NT′ together with (0.1); the lemma says that none exists. So the tests check formulas and constructions, not the final contradiction. I did not compute `ε_0`.

I read the earlier reports R3a, R3b and R4, which are in the same folder, to see what had changed since. The derivations above are my own.
