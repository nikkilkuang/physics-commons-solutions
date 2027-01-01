> **Header note (added for the submission).** It is a report of a reviewing subagent of the follow-up run: the same model as the author, with a fresh context and a brief written by the run, so it is not independent. It reviewed Theorem Q, its Corollary and the Example (Part C), with Section 2.2 of the source [MOT]. The run applied its repairs afterwards; the texts in `solution/` are the later ones. The input copies and scratch folders that it names (`reviews/input_*`, `reviews/scratch_*`) are not included; its session, with the brief, is in `trace/subagents/` (see `reviews/README.md`). Changes: container paths only (`EDITS.md`).

---

# Referee report R7: Theorem Q (mass `<= C d²` for small overlaps), its Corollary and Example

Object: `reviews/input_R7/theoremQ.md` (line numbers below refer to this file). Theorem P is taken as given. Source checked: [MOT], `MaoOhTao_2308.13031_main.tex`, Section 2.2.

## 1. Verdict

**Proved after minor repairs.**

I looked for a gap in every step and found none that affects Theorem Q, the Corollary or the conclusion of the Example. No FATAL issue, no MAJOR issue, seven MINOR issues. Three of them should really be repaired:

- the bound "`s_d` is bounded in `C^3`, uniformly in `d`" is true, but the text gives no reason for it, and the constant `C_2` rests on it (issue 1);
- the third property of the neighbourhoods `𝒰_i` is false as printed; a slightly weaker property is true, is what the argument proves, and is enough (issue 2);
- a tube closed by "smooth strictly convex caps" does not exist; other end pieces do the job (issue 3).

## 2. What I checked, and how

Scripts and outputs are in `reviews/scratch_R7/` (each runs in less than 30 s). "Correct" means that I redid the derivation.

**2.1 Step 0: correct.**
- `F_0` is open near interior points. So an interior point and a boundary point with the same image would give two interior points with the same image.
- Two one-sided neighbourhoods with disjoint interiors have opposite normals, and three cannot exist. So `Z_0` consists of pairs, and `w_1 <= w_2`.
- Near `F_0(p)`, `p ∈ ∂B \ Z_0`, the set `K_0` is the image of one small one-sided neighbourhood (compactness). So the component on the outer side is well defined and locally constant. A component whose boundary lies in a finite set would be the complement of a finite set. So `R^3 \ K_0` is connected.

**2.2 Step 1: correct.**
- `F_0(x) - F_0(x') = 2A_1d n_i + e`, `|e| <= 2C_1d`, and `(2A_1-2C_1)d <= z-z' <= 2C_1d`. This is impossible for `A_1 > 2C_1`. The sign of `X` is right: both sheets are moved inwards. The remaining gap is at least `(2A_1-4C_1)d = 2d`.
- `R^3 \ int K_d ≅ R^3 \ B`: the flow argument and the star-shaped small ball are correct; no Schoenflies theorem is needed. (The larger ball on which `G_d` is an embedding depends on `d`. This is harmless, since it is used only for the topology.)

**2.3 Step 2: correct with the repaired property of `𝒰_i` (issues 2, 5).**
- *Exactness on `K_d`.* Let `y = G_d(x)`, `x ∈ B̄`. If `y ∈ G_d(𝒰_i)`, the repaired property shows that the two meanings of `G_d^{-1}(y)` agree. If `x ∈ 𝒯_i`, then `ζ_i = 1`; if not, `dX(x) = 0` and both sides are `δ`. This includes boundary points. Since `g'_d` is smooth on `R^3`, all derivatives agree at `∂K_d` too.
- *Thin gap.* Near the contact point `χ_i = 1`, so `k_d = 0` on both sheets and in the gap. The cut-off `ζ_i` acts only near `𝒯_i`, where the gap has a width `>= c > 0` independent of `d`.
- *Where `g'_d` is not flat.* Only in `∪G_d(Q_i)`. `Q_i` is compact and `F_0(Q_i) ∩ K_0 = ∅`, so the distance to `K_d` is `>= c` for small `d`.
- *Formulas.* `Ψ_d^*δ - δ = -A_1dL_Yδ + A_1²d²(DY)^T DY` exactly, `Y = X∘G_d^{-1}`. `L` is the linearised scalar curvature, `L(L_Yδ) = 0`, and `∫ℓL(k) = 0` for affine `ℓ`, because `k^{(1)}_d` is smooth with compact support on all of `R^3`, including the interior of `K_d` (`check1_algebra.py`).

**2.4 Step 3 and [MOT]: correct, with issues 1 and 6.**
- The quotation is right: Lemma 2.2 (annulus), Lemma 2.3 (star-shaped with respect to a ball), properties (S1)-(S3), here with `s' = 5`. [MOT] has only harmless misprints (a sign in the decomposition of `f`; "(S1)" for "(S2)").
- I re-derived `∂_i∂_jΨ^{ij}(·,y) = δ_y - 4η - (x-y)·∇η`, which gives `∂_i∂_jS^{ij} = f` exactly when `f` is orthogonal to affine functions. Numerical test: `check2_bogovskii.py`.
- `supp Sf` lies in the union of the segments from `supp f` to `supp η`, so it is a compact subset of the domain. The kernel is `κ(y,ω)ω^iω^j/|z|` plus a smooth function, so the order is `-2`.
- The union step works even if the two sets have a disconnected intersection. So a ring-shaped `𝒱` is no topological obstruction; the affine functions are the only one. This matters, because `𝒱` is typically a ring around the contact point. In `check5_twosheets.py` I use an explicit solution supported in such a ring.
- `s = S - ½(tr S)δ` gives `L(s) = f`; `H^5 ⊂ C^3` in dimension 3.
- `R(g''_d) = 0` outside `𝒱`, because `supp s_d` is compact in `𝒱`. In `𝒱`, `R(g''_d) = L(O(d²)) + O(d²)`.

**2.5 Step 4: correct.**
- `𝒦` exists as described, and `R^3 \ 𝒦` connected is needed for `ξ > 0`. Positivity for small `κ`: Hopf near `∂𝒦`, `ξ -> 1` at infinity, compactness in between.
- For small `d`, `supp(g''_d - δ) \ int 𝒦` lies in `{q_0 = 1}` (compactness), so `Δ_{g''_d}ξ >= κ - Cd` there.
- Signs: `-8Δφ_d = +8A_2d²Δv`, and `8A_2c_5 = 2C_3`. So the bracket is `>= C_3d²` on `𝒱̄`, and `R(g''_d) = 0` elsewhere. `v = 0` near `𝒦 ⊃ K_d`, so the metric near `K_d` is not changed.

**2.6 Step 5: correct.**
- The metric is smooth across `∂K_d` and is exactly `(G_d^{-1})^*F_d^*δ` on `K_d`. The outer normal of `K_d` is the normal pointing into `M`. So `(γ,H)` are the data of `F_d`, with the right sign.
- Mass: `(f + b/|x|)^4δ` has mass `2bf`, which gives `2A_2d²ϑ'(1)aφ_∞`. Checked numerically in a radial model, together with `R >= 0` (`check6_conformal.py`).
- `Hess|x|² = 2δ_ij - 2Γ^k_ij x_k >= (2-Cd)δ`. So there is no closed immersed minimal surface, orientable or not, touching `∂M` or not. (S) and (U) follow.

**2.7 Order of the choices: no circularity, nothing depends on `d`.** `A_1, χ_i, ε, 𝒰_i, ζ_i, Q_i` → `𝒱` → `𝒦, 𝒮, q_0` → `κ, ξ` → `ξ_1, ϑ, v` → `c_5`. Separately `𝒱`, `C_1` → `C_3` (this needs issue 1). Then `A_2`, `C_2`, `d_1`.

**2.8 Corollary: correct.**
- `F_d(Φ_d(y,t)) = F_d(y) - t n_d(y)`, so `F_d -> F_0` in `C^2` gives `Φ_d -> Φ_0` in `C^1`. So a fixed `r` is admissible for small `d`, the sets `B^r` are images of each other under diffeomorphisms close to the identity, and `N_r(F_d)` is bounded.
- `h_r(F_d) -> 0` by compactness, and `h_{r'} = min(r', h_∞)` with `h_∞` independent of `r'`. So the choice of `r` does not matter.

**2.9 Example: the conclusion is correct after issues 3 and 4.** The curvatures of the tube and `H >= 1/a - 1/(ϱ-a) > 0` are right. The rotation moves `y` at a right angle to `Π` by `|y|_*d/(2ϱ) + O(d²) >= d/4 - O(d²)`, so depth `>= d/5` is right. The second example (`F_d = F_0 + dχn`) is right, with depth `d/2 - O(d²)`.

**2.10 Tests and attempts at counterexamples.**
- *Two sheets* (`check5_twosheets.py`): paraboloids that touch in one point, one pushed into the other by `d`. `G_d` separates them by `5d`; on both bodies the metric equals the pulled back flat metric up to rounding errors (2500 sample points each, at 989 of which it differs from `δ`; `check7_testpower.py`); the gap is flat. `max|R(g')|/d -> 1260`, and `max|R(g'')|/d² -> 1.5·10^7`, a bounded (large) constant. `check4_localmodel.py` does the same for one sheet with a generic perturbation `F_d`.
- *Could Theorem P contradict Theorem Q?* Only if `h_r(F_d)` could be much larger than `d`. It cannot. If `F_d(p) = F_d(q)`, `p ≠ q`, both at depth `h`, then the flat balls of radius about `h` around `p` and `q` are disjoint. `F_0` is injective on `B`, so `|F_0(p)-F_0(q)| >= 2h(1-Cd)`. But this distance is `<= 2C_1d`. So `h_r(F_d) <= C_1d(1+O(d))`.
- *Constant family `F_d = F_0`.* The theorem gives exteriors of arbitrarily small mass for a body that only touches itself. This agrees with Theorem P (`h_r = 0`).

## 3. Issues

1. **MINOR, the most important one. Step 3, line 70: "it is bounded in `C^3`, uniformly in `d`".**
   Lemma Q1 gives `|s_d|_{C^3} <= C|f_d|_{C^3}`, but no bound for `f_d` is stated. The text only says that `k^{(1)}_d` is bounded in `C^3` (line 58), which bounds `f_d = L(k^{(1)}_d)` only in `C^1`. Even a direct count from the hypothesis (`G_d^{-1}` in `C^5`, `k^{(1)}_d` in `C^4`) gives `f_d` only in `C^2`. So, as written, `C_3`, `A_2` and `C_2` might depend on `d` through sixth derivatives of `F_d`. The claim is true. *Repair*, any one of:
   - (a) Since `L(L_Yδ) = 0`, with `K = L_Yδ`, `Y = X∘G_d^{-1}`, `ζ̃ = ζ_i∘G_d^{-1}`:
     `L(ζ̃K) = 2∂_iζ̃ ∂_jK_ij + K_ij∂_i∂_jζ̃ - 2∂_mζ̃ ∂_m tr K - (Δζ̃) tr K`.
     So `f_d` contains at most second derivatives of `G_d^{-1}`, and the `C^5` bound gives `|f_d|_{C^3} <= C`.
   - (b) Use (S3) with `s' = 4`: `|S|_{H^4} <= C|f|_{H^2}`, `H^4 ⊂ C^2`. Only the `C^2` bound of `s_d` is used later.
   - (c) Use one fixed tensor `s_0` with `L(s_0) = f_0 = L(k^{(1)}_0)` and put `g''_d = δ + k_d - ds_0`. As `k^{(1)}_d - k^{(1)}_0 = O(d)` in `C^2`, again `R(g''_d) = O(d²)` with support in `𝒱`. Then Lemma Q1 is needed only as an existence statement for one `f`, and `C^3`-closeness of `F_d` and `F_0` is enough. (My numerical tests use this version.)

2. **MINOR. Step 2, line 49: "`G_d(𝒰̄_i) ∩ G_d(B̄ \ 𝒰_i) = ∅`" is false for every admissible choice of `𝒰_i`.**
   `B̄` is connected and `𝒰_i ∩ B̄` is a nonempty, proper, relatively open subset. So there is a point `x ∈ B̄ ∩ ∂𝒰_i`, and `G_d(x)` lies in both sets. In the proof, "`x' ≠ x`" is not justified in this case. *Repair:* state instead "if `x ∈ 𝒰̄_i`, `x' ∈ B̄ ∪ ⋃_j𝒰̄_j` and `G_d(x) = G_d(x')`, then `x = x'`" (with disjoint `𝒰̄_i`). This is what the limit argument proves, and it is all that is used (well-defined `G_d^{-1}`, exactness on `K_d`, `F_0(Q_i) ∩ K_0 = ∅`).

3. **MINOR. Example, line 19: "closed at the ends by two congruent smooth strictly convex caps".**
   Such a smooth surface does not exist. On the inner half of every cross-section circle the tube has Gauss curvature `cos θ/(a(ϱ+a cos θ)) < 0`. By continuity of the second fundamental form, a smoothly attached cap is not convex near that part of the junction. So either `F_0` is not smooth, or "by strict convexity … exactly one point" has no basis. *Repair:*
   - Continue the centre line at both ends by congruent short plane pieces whose curvature `κ` decreases smoothly from `1/ϱ` to `0` and which are then straight. Close the tube by caps of revolution about the straight ends, with a smooth profile curve of positive curvature beyond the junction.
   - The tube has principal curvatures `1/a` and `κcos θ/(1+aκcos θ) >= -1/(ϱ-a)`. So `H > 0` everywhere.
   - Along a short end piece the tangent `T` of the centre line satisfies `<T,n_Π> > 0`, and the normal of the tube is orthogonal to `T`. So the outward normal `n_Π` occurs only on the cap, and there exactly once. Hence there is exactly one contact point.
   - `|y|_* >= ϱ-a` remains true. `check3_example.py` builds such a piece (`ϱ = 1`, `a = 0.45`): `H >= 0.40`, one contact point, depth`/d = 0.461 = |y|_*/(2ϱ)`.

4. **MINOR. Example, line 19: the hypothesis `|F_d - F_0|_{C^5} <= C_1d` is not verified.**
   *Repair:* let `α ∈ C^∞(B̄)` be `±1` on the preimages of the two end pieces and a monotone function of the angle on the tube. Let `F_d(x)` be `F_0(x)` rotated about the axis by the angle `dα(x)/(2ϱ)`. This is smooth in `(d,x)`, equals `F_0` for `d = 0`, and has the image `T_{L_0+d}`.

5. **MINOR. Step 2, lines 47-57: two smallness conditions are not stated.**
   (i) `ε` must be so small that the extended `F_0` is an immersion on the closure of `B_{1+ε}`; otherwise `G_d` need not be injective on small balls there. (ii) `𝒰_i` must not meet `supp χ_j` for `j ≠ i`; otherwise `X` need not be locally constant on `𝒰_i \ supp dχ_i`, and flatness outside `∪G_d(Q_i)` can fail. *Repair:* say so; both are obtained by shrinking.

6. **MINOR. Lemma Q1, lines 66-68: the constant for all `f ∈ C_c^∞(𝒱)`.**
   The union step of [MOT] multiplies `f` by a partition of unity on `U_1 ∪ U_2`, whose derivatives are unbounded near `∂U_1 ∩ ∂U_2`. So (S3) for the union is not quite "straightforward" there (it needs an argument of Hardy type). *Repair:* state the lemma for `f` with support in a fixed compact set `𝒞 ⊂ 𝒱`, with `C = C(𝒱,𝒞)`. Then the cut-off functions have bounded derivatives, and the recursion works with compact sets. For small `d` all `f_d` have support in such a set. Repair 1(c) also removes this point.

7. **MINOR, wording.**
   - Line 84: "where `g''_d ≠ δ`" should be "on the supports of `k_d` and `s_d`", because `Δ_{g''_d}` also contains first derivatives of the metric. The choice of `q_0` covers this.
   - Line 92: say that `R = O(|x|^{-4})` gives `R ∈ L^1`, which is part of the definition of an exterior.

## 4. What I did not check

- Theorem P and everything it rests on. The lower bound in the Corollary and in the Example is conditional on it.
- In [MOT]: the operators `T`, property (S4), and everything outside Section 2.2. For (S3) I checked the structure and order of the kernel, and then used standard `L²` theory.
- Standard facts used without proof: Seeley-type extension operators, the Dirichlet problem in exterior domains, the Hopf lemma, and the expansion of harmonic functions at infinity.
- I read `check_theoremQ.py` but did not run it. Its identities are covered by my `check1_algebra.py`, which uses general instead of diagonal metrics.
- No numerical test of the complete construction on a whole bent tube; only local models (Steps 1-3), a radial model (Steps 4-5) and the geometry of the end pieces.
