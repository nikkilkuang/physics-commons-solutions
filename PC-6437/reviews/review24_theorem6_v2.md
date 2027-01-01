> **Header note (added for the submission).** Report of review 24 of the first run: a fresh-context review by another
> instance of the same AI model (Claude Opus 5.6), not an independent review. It checked Theorem 6 (b), (c) of an
> earlier text, which is now Theorem 6 of the supplement (superseded for the question by Theorem 3 of `solution.md`; not
> part of the claim). It is included because the supplement cites it. Unchanged below the line except that the container
> path of the run folder is removed (`../EDITS.md`). The working folder `reviews/scratch24/` that it names (its frozen
> input and its own scripts) is not included. Its session is
> `../trace/subagents/review24_theorem6_v2-a1e04a5b36e39d7e3/`.

---

# Review 24: Theorem 6 (b), (c) in `scratch24/solution_v2.md`

Object: the frozen copy `reviews/scratch24/solution_v2.md` (2057 lines). Line numbers refer to it.
Read completely: Section 0, Theorem 6 and "What is not covered" (86-121); 4.7-4.10 (1103-1309); 4.11 (1310-1582), line by line and twice; the paragraphs of Section 5 that mention Theorem 6 (2007, 2009, 2022-2025, 2035).
Read as background only: the definitions in Section 0, and 4.1-4.6 as far as 4.10 needs them.
I did not read the earlier review of this section (`review23_theorem6_handles.md`), so that my reading is not anchored on it.

## 1. Verdict

**Correct after minor fixes.**

I found no false step and no gap that needs new mathematics. For all four combinations of arms and round ends in case (b), and for case (c), Section 4.11 delivers (Z0)-(Z3), and 4.10 uses nothing else from 4.11.
Four places need one more clause (issues 1-4). Each of them is a missing smallness condition on a constant, or a comparison that is true but not covered by the lemma that is quoted. All four are repaired by making a constant smaller at a place where this is allowed (in issue 4 also by fixing `t'`); none of them changes the order of the choices. The other issues (5-11) are wording. Issue 12 is about the scripts.

| # | severity | place | subject |
|---|---|---|---|
| 1 | minor | 1327-1334 | `u_1 < min s - l` is needed for (4.9a) and for the gluing |
| 2 | minor | 1430, 1485, 1503 | Lemma 4.13(i) is applied, but only `d_1C_1 <= 1/4` is arranged |
| 3 | minor | 1534 | end `t = 7l/8` of `𝒰` for an arm: no relation between `d_1` and `d_5` |
| 4 | minor | 1473-1477 | `𝒰_5` contains points with `t < 0`; range of the chart |
| 5 | wording | 1403 | "closed `ε_1`-neighbourhoods" |
| 6 | wording | 1396 | "after a translation" |
| 7 | wording | 92 | tip of an arm |
| 8 | wording | 99 | "a neck about an arbitrary curve" |
| 9 | wording | 94 | "every end" |
| 10 | wording | 1521 | `Z_{K_5}(b) <= 1/4` uses `C_4' >= 1` |
| 11 | wording | 4.11 | letters with two meanings |
| 12 | remark | `code/` | what the scripts test and do not test |

## 2. Issues

Quoted passages are literal; `[n]` is the line number.

### Issue 1 (minor): the changed part of the wall must stay in `{t > l}`

> [1327] There are `u_* > 0`, `a_* > 0` and a smooth function `A(q,u) = a_K(q,s(q)-u)` such that in `{|a| <= a_*, |u| <= u_*}` the set `K` is given by `a >= A(q,u)`  
> [1328] For `N >= 2` and `0 < u_1 < u_*`  
> [1334] O_t = K_t  for `0 < t <= l`

*Problem.* `𝒴` differs from `Y` exactly over `s(q)-u_1 < t < s(q)`. So (4.9a), `O_t = K_t` for all `t <= l`, is true only if `u_1 <= min s - l`. For a round end no relation between `u_*` (or `u_1`) and `min s - l` is stated.
The property is used twice: for the gluing of `T_0` (1409: "By (4.9a) and (4.9b) the rest coincides with `𝖧_0` where `0 < t < l` and where `L-l < t < L`"), and near `E_1` for the bounds on `𝒲` in 1426-1428 (distance to `∂B` at most `C_5(u_1²+δ_1)`, `|n-N_B| <= C_5u_1`, with the small `u_1` of `𝒯_2`). The latter needs that the wall of `𝒯_1` is a part of `∂B` for `t < 7l/8`; if the modified zone of `𝒯_1`, with its fixed `u_1`, reached this range, these bounds would fail.
For `𝒯_2` one can read the condition into "so small that everything above holds" (1503). For `𝒯_1`, whose `u_1` is fixed once and for all in 1402, it is said nowhere.
For arms and in case (c) it is automatic: `min s - l >= 3l_a/16 > u_*`, and `min s - l >= κR²/32 = u_*`.
*Correction.* In 1327: "There are `u_* ∈ (0, min s - l)`, `a_* > 0` ...". Then `u_1 < u_*` suffices everywhere, also for the change by `ε_1`, which is supported in `{u < u_1}`.

### Issue 2 (minor): the hypothesis `d'C' <= 1/4` of Lemma 4.13(i)

> [1430] Let `d_1C_1 <= 1/4`.  
> [1485] let `d', H', c' > 0` and `C' >= 1` with `d'C' <= 1/4`, and suppose that on `𝒲'` we have `|S| <= C'` and `tr S >= H'`  
> [1485] Let `φ'` be a smooth function of these points of `T^+` with `|Dφ'|, |D²φ'| <= C'`  
> [1503] Then we choose `C_4` and `ε` such that Lemma 4.13(i) applies to `𝒲' = 𝒲` and `φ' = φ̂+u_1/2`

*Problem.* In the lemma one constant `C'` bounds `S` and the derivatives of `φ'`. For `φ' = φ̂+u_1/2` one needs `C' >= max(C_1,C_3)`; so the lemma asks for `d_1 max(C_1,C_3) <= 1/4`, but only `d_1C_1 <= 1/4` is arranged. The choice of `C_4` and `ε` cannot repair this. The same holds for `d_5` and the bounds of `φ_5` (1477).
*It is not a gap:* `C_3` is a bound on a fixed neighbourhood of `𝒜`, so it stays valid if `d_1` is made smaller. Moreover, `d'C' <= 1/4` is used in the proof only for `|S_b| <= 2C'` and for `1-dκ_i > 0`, that is, only for the bound of `S`.
*Correction.* Either write `d_1 max(C_1,C_3) <= 1/4` in 1430 and add the same for `d_5` in 1477; or replace the hypothesis in 1485 by "`d'|S| <= 1/4` on `𝒲'`".

### Issue 3 (minor): the end `t = 7l/8` of `𝒰`, if `E_1` is an arm

> [1534] At `t = 7l/8`, `f_3` is larger by (5) if `E_1` is a round end, and `f_5` is larger by (7) if `E_1` is an arm.  
> [1515] and `f_5 > f_1` at the points of `𝒰 ∩ 𝒰_5` with `3l/4 <= t < 7l/8`

*Problem.* (7) speaks only about `𝒰 ∩ 𝒰_5`. The text does not relate `d_1` and `d_5`. If `d_1 > d_5`, the end `t = 7l/8` of `𝒰` contains points of `T'` with `-d_1 < b <= -d_5`, and there `f_5` is not defined.
*The assertion that is needed is still true.* `ε_5l <= d_5/120` (from `ε_5(|φ_5|+1) <= d_5/8` on `𝒰_5`, since `φ_5` comes close to `l_a-l/2 >= 15l`) and `ε(C_3+1) <= ε_5l/32`; hence `f_1 = b+ε(φ̂+u_1/2) <= -d_5/2 < -εu_1/16 <= f_4`, and `f_4` is defined there, because `t < l_+`. (Also confirmed numerically, `r24_model_d1.py`.)
A second small point at the same place: `𝒰` ends at the *foot points* with `t = 7l/8`, whereas `f_3`, `f_4` and (5) use the height of the point itself. The two heights differ by up to `Cd_1` on `T'` (for round ends the normals are not horizontal). One needs that the heights stay in `(3l/4, l_+)`.
*Correction.* In 1430 require also `d_1 <= l/16`, and `d_1 <= d_5` if `E_1` is an arm (`d_5` depends only on `O, k, l_a`; so this is not circular).

### Issue 4 (minor): `𝒰_5` contains points with `t < 0`

> [1473] Near the wall of `𝒯_1` over `{0 < t < l_a}` let  
> [1475] φ_5(q-a n(q),t) = t-l/2+a-a_K(q,η(t)).  
> [1477] Let `𝒰_5 ⊂ N_0 \ B` be defined like `𝒰`, with `𝒲_5, d_5` in place of `𝒲, d_1`.

*Problem.* "Like `𝒰`" means: by the foot point, which lies in `𝒲_5`, i.e. over `{0 < t < l_a}`. Where the wall tapers (`∂_ta_K > 0`), the inward normal has a negative `t`-component. So a point of `T'` at the depth `d < d_5` over a foot point with small `t` has the height `t-O(ε_*d)`, which can be negative, down to about `-Cε_*d_5`. There `φ_5` needs the chart and `a_K` for negative `t`. They exist for `t > -t'` only (1314), and `t'` is just "small", with no relation to `Cε_*d_5`.
*It is not a gap:* for `t < 0` the estimate of (7), `f_5 <= ε_5(t-l/2)+ε_5Cd+δ-d`, only becomes better, and `f_4` is defined there.
*Correction.* Fix `t' = l_a/16` for arms (1314 already says that the constants are uniform for `t' <= l_a/2`) and add `Cε_*d_5 <= l_a/16` to the conditions on `ε_*`; this condition, too, depends only on `O, k, l_a`. Or restrict `𝒰_5` to the points whose own height lies in `(0,l_a)`; then "At `t = 0`" in 1538 is literally right and nothing else changes.

### Issue 5 (wording): "closed `ε_1`-neighbourhoods"

> [1403] and for `u <= 0` its cross-sections are replaced by their closed `ε_1`-neighbourhoods

The definition in the same paragraph is: `ã` is replaced by `ã-ε_1` for `u <= 0`. This is the `ε_1`-neighbourhood only if `ã = 0` there, i.e. for a round end. For an arm the new section is `{a >= a_K(q,η(t))-ε_1}`, measured along the normals of `∂O` and not of the section. Nothing depends on it: the sections still do not grow with `t_2`, and their area becomes larger.
*Correction:* "for `u <= 0` the wall is moved outwards by `ε_1` along the normals of `∂O`".

### Issue 6 (wording): the translation of `Q_2`

> [1396] We choose the origin in the interior of `Q_1` and, after a translation, also in the interior of `Q_2`.

`Q_2` is the last section of `𝒯_2`, whose coordinate `x` is fixed by the chart of `E_2`. A translation of `Q_2` is a translation of `x` in all of `𝒯_2`; afterwards `ℓ = 1-k·(x-x_0)`, which is not literally of the form in (4.3)/(4.8). Everything that is used survives (metric `|dx|²+ℓ²dt²`, totally geodesic leaves, `ℓ >= q_0`, (4.9a), (4.9b), (4.10g)), but the reader has to notice it.
*Correction:* say so in one sentence; or avoid it: write `Q_2 = x_0+Q_2'` with the origin in the interior of `Q_2'`, take `h_2` for `Q_2'`, and put `O^θ = p(θ)+(𝖺(θ)/|Q^{σ(θ)}|)^{1/2}Q^{σ(θ)}` with a smooth `p`, `p = 0` for `θ <= 1/3` and `p = x_0` for `θ >= 2/3`. The areas are the same, `v >= 0` for `θ <= 1/3` and `θ >= 2/3` still holds, and (4.10) holds with `θ_0 = 1/6`.

### Issue 7 (wording, Section 0): the tip of an arm

> [92] In both cases the *tip*, i.e. the part behind these cross-sections or behind this curve, may have any shape inside the tube.

For an arm, (E1) requires `K ∩ {t >= l_a} ⊂ K_{l_a} × [l_a,t_+]`: the tip has to lie in the continuation of the last section, which can be smaller than the tube. The proof needs this (the tube (4.9b) has the final section `K_{η_∞}`, not `Ō`). 1123 states it correctly.
*Correction:* add "(for an arm: inside the continuation of its last cross-section)".

### Issue 8 (wording, Section 0): thin necks

> [99] and of a neck about an arbitrary curve

A neck of radius `ϱ` about a curve of curvature `|k|` has `H > 0` only if `|k| < 1/(2ϱ)`. 1156 says "of a thin neck about an arbitrary curve". The same remark applies to "round arms about arbitrary curves" in 99, where 1125 has the condition.
*Correction:* "a thin neck", "sufficiently thin round arms".

### Issue 9 (wording, Section 0): caps for every end

> [94] (Such caps exist for every `F` and every end.)

By 1145 a cap that is disjoint from a given end exists after the end has been made slightly shorter. For the given end itself this is not shown.
*Correction:* "(Such caps exist for every `F` and every end, if the end is made slightly shorter.)"

### Issue 10 (wording): a constant in (5)

> [1521] `Z_{K_ε}(b), Z_{K_5}(b) <= 1/4`

From (4.10h) and `(2δ+b')K <= 3/4`, `Z_K(b) <= δ+2(δ+b') <= 2(2δ+b') <= 3/(2K)`. So one needs `K_ε, K_5 >= 6`. For `K_ε = C_4/ε²` this follows from `C_4 >= 1` and `ε <= 1/8`; for `K_5 = C_4'/ε_5²` from `ε_5 <= 1/8`, if `C_4' >= 1`. The text says `C_4 >= 1` (1463), but not `C_4' >= 1`.
*Correction:* "with constants `C_4, C_4' >= 1`".

### Issue 11 (wording): letters with two meanings inside 4.11

`N` (number in the logarithmic cutoff, unit normal of the leaves and `N = c'`, besides `N_B`, `N_K`, `N_0`, `N^α`); `K` (the body in the tube, and the constant in `Z_K`); `η` (mass bound in the theorem, function in the tube of an arm); `χ_1` (cutoff in case (a) of 4.9, cutoff for `ε_1`); `V` (cap, vector field in 4.10); `C'` and `C_4'`, `d'`, `b'`, `t'` next to derivatives. I found no place where this leads to an error. The most disturbing one is `K` in 1330-1350 against `K_ε`, `K_5`, `Z_K`.

### Issue 12 (remark): the two scripts

Both run without errors here (`two_ends_check.py`: parts A-E "ALL PASS"; `handle_check.py`: "ALL PASS", 13 s), and the numbers in 1581 agree with their output. They test what 1581 says. What they do not test:
- Part A: one leaf, `θ = 0.45`, where `χ_0 = 1`, and an edge profile that is a half circle, not the one of Lemma 4.9. The transition `0 < χ_0 < 1` and the regions near `θ_0` are not tested.
- Part B: only constant `k`.
- Parts D and E: `f_1` near the gate, and `f_5` alone. Nothing tests (4)-(6), the comparison of `f_5` with `f_1`, the ends of the domains of the `f_i` (the maximum structure), or (Z2).
- The header and part (3) of `handle_check.py` belong to an older version (the header mentions a "Lemma 4.13 (bodies that can be closed by a straight handle)" and `solution.md`); part (3) is not used in the present text.
My own scripts (Section 4) cover these points.

## 3. Answers to the twelve questions

"Yes" means: I derived the statement myself and it agrees with the text. The derivations are given in short form.

### Question 1: ends. Yes; definitions and examples are correct

*Well defined.* (E1) refers to the constant `ε_*`, which is a function of `O, k, l_a` only (question 7), so there is no circle. (E2) uses that `Γ` divides the open disc `S²∩E`. The proof of "open disc" (1414) uses only that `{t = l}` is a properly embedded disc of `B̄`, not `Y`; so this is not circular either.

*Round arm.* `a_K = 0`; (4.4) for a disc of radius `ϱ` is `|k| < 1/(2ϱ)`.

*More than a half ball.* `a_K = ϱ-(ϱ²-(t-t_s)²)^{1/2}`; contact at `t = t_s`; `∂_t²a_K = 1/ϱ` there; on `Y` the normal has the `t`-component `(t-t_s)/ϱ ∈ (-1,0)`, so it is negative and the normal is not a multiple of `∂_t`; the sections are round discs.
Section 0 (99) says "half ball" without "more than". This is right for noninjective `F` with `H > 0`, by the following argument, which the text does not give. Let `{|x| <= ϱ, t = 0}` be the flat face of a half ball in `B̄`. If a point with `|x| < ϱ` of the face were in `S²`, `S²` would lie below the face there and touch it, so `H <= 0`, a contradiction. Along the circle `|x| = ϱ`, `S²` is a smooth graph with `∂_t²a_K = 1/ϱ > 0`. So the body continues to `-t' < t <= 0` with disc sections that become thinner downwards. This gives an end with `s = t'`. The closures of two disjoint half balls are disjoint, unless the faces coincide; then `B̄` is a round ball and `F` is injective.

*Convex tips.* `N_{K'}` is a diffeomorphism onto `S²`, so the silhouette is a smooth closed curve. `v_+` is concave with boundary values `s`; `v_+ ≠ 0` (at a point of the upper graph with `t = 0` the assumption `<N,∂_t> < 0` fails) and `v_+ > 0` somewhere, so `v_+ > 0` on `Ō`, and `min v_+ = min s` by concavity. `h_O` is the restriction of `h_{K'}` to the equator, and `h_O''+h_O > 0` is the restriction of the positive definite Hessian; so `∂O` is smooth with positive curvature. On `Γ`, `∂_t` is tangent to `∂K'` and `∂_t²a_K = II(∂_t,∂_t) > 0`. On `Y \ Γ` only the minimum of `v_-` has `N = -∂_t`, and it lies at `t < 0`. All conditions of (E2) hold with any `l < min v_+`. Numerically confirmed for a tilted ellipsoid (`r24_examples.py`).

*Neck.* From `r'' = θ(1+r'²)/r`: `(log(1+r'²))' = 2θr'/r`, so `1+r'² = (r/ϱ)^{2θ}`, and `H = 1/(r(1+r'²)^{1/2})-r''/(1+r'²)^{3/2} = (1-θ)/(r(1+r'²)^{1/2})`. The unit sphere has `1+r'² = r^{-2}`; so the contact is at `r^{1+θ} = ϱ^θ`, `ϱ < r < 1`, with `r' > 0`, i.e. on the side of the equator that faces the neck. More than a half ball remains. `H` is affine and decreasing in `r''`, and it is positive for both one-sided values of `r''` at a junction, so `r''` can be smoothed there.

*Stability.* `∂_tb'(q,s'(q)) = 0` gives `s'_q = -b'_{qt}/b'_{tt}`, `m' = b'_q`, `m'' = b'_{qq}-(b'_{qt})²/b'_{tt}`. For `F` itself `m = 0`; the expression is continuous in the 2-jet of `b'`, so `m` is small in `C²`. So `∂O'` has positive curvature and satisfies (4.4). `b' >= m` near `Γ`, and away from `Γ` the body keeps a positive distance from the wall; so the contact is exactly the new curve and nondegenerate. The conditions on `Y` and on the sections are open on compact parts, and near `Γ` the sign of `<N,∂_t>` is the sign of `∂_tb'`, which is the sign of `t-s'(q)`. The statement about caps is also right. The formula for `m''` was tested numerically.

### Question 2: tubes of the ends. Yes, with issue 1

*(4.9).* The mean curvature of a graph over `∂O × R` is affine in the second derivatives of `ã`. For `ã = dã = 0` the second fundamental form with respect to `n` is `κ_O dq²-ℓ(k·n)dt²+D²ã`, and its trace with respect to `dq²+ℓ²dt²` is `κ_O-k·n/ℓ+ã_qq+ℓ^{-2}ã_tt`. Sign: for a sphere `ã` is convex and the curvature positive; so `+` is right. The coefficients depend smoothly on `(ã,dã)`, which gives the bound for `𝓔`. Numerically, with non-constant `k(t)`: error `≈ 14(|ã|+|dã|)` for `|D²ã| ~ 1`.

*Cutoff.* With `μ = m(1+N^{-1}log(u/u_1))`: `uμ' = m'/N`, `u²μ'' = (m''/N-m')/N`. So `ū' = μ+uμ' ∈ [0,1+2/N]`, `u|ū''| = |2uμ'+u²μ''| <= C/N`. As `|A_u(q,ū)| <= Cū <= Cu`,
`∂_u²A_1 = A_uu ū'²+A_u ū'' >= -C/N`.
Further `A_{1,q}, A_{1,qq} = O(u²)`, `A_{1,qu} = A_qu ū' = O(u)`, `A_{1,u} = O(u)`, and `ã_qq = A_{1,qq}+2s'A_{1,qu}+s'²A_{1,uu}+s''A_{1,u}`, `ã_tt = A_{1,uu}`. Hence `ã_qq+ℓ^{-2}ã_tt >= -C/N-Cu` and `H >= 2c_4-C/N-Cu_1`.
Both parameters are needed: in my example `N = 2` gives `min H = -1.9` (for `A ≈ u²/2`) and `-28.7` (for `A ≈ 6u²`) for every small `u_1`, while `N >= 5` gives `+0.41`.

*Containment.* `𝒯` is closed in `{t > 0}`, so the points of `K∩{t > 0}` outside of `𝒯` form a relatively open set. It is also closed: a limit point in `𝒯` would lie on `𝒴`, and near `𝒴` we have `K ⊂ 𝒯`. `K∩{t > 0}` is connected and its part `{t <= l}` belongs to `𝒯`. So the set is empty. (Independent of issue 1, since `A_1 <= A`.)

*Sections.* `t` is a proper submersion of `𝒴` onto `(0,∞)`; so all level sets are single closed curves; `<N,∂_t> <= 0` gives `O_{t'} ⊂ O_t`.

*Size of the shell.* `0 <= A-A_1 <= A <= Cu_1²` for `0 <= u <= u_1`, and `A <= Cu_1²` for `-u_1 <= u <= 0`; the gradients of `A`, `A_1` are `<= Cu_1`. Numerically `(shell)/u_1² <= 1.2` and `|n-N_B|/u_1 <= 5.7` for `u_1 = 10^{-1},...,10^{-5}`.

*Arm (4.9b).* `η(t) <= t` and `∂_ta_K >= 0` give `K_t ⊂ K_{η(t)}` for `t <= l_a`; for `t >= l_a`, `K_t ⊂ K_{l_a} ⊂ K_{η_∞} ⊂ O_t`. The 2-jet of `a_K(q,η(t))` is `<= Cε_*` with `C` depending on `l_a`. The sections shrink with `t` for `t < 3l_a/4` and are constant afterwards; this is why `l_- = 3l_a/4` in (4.10f).

### Question 3: Lemma 4.12 and the family `O^θ`. Yes

*Signs.* The wall `{x ∈ ∂O^{αt}}` moves outwards with speed `αv` in `t`; so its outer normal is `(n,-αv)/(1+α²v²)^{1/2}`, and `ν_0(t) = sin ϑ <∂_t,n_wall> = -α v sin ϑ (1+O(α²))`. With `D²t = 0` and (4.5), `Hess t = -ν_0(t)A = α v sin ϑ (1+O(α²)) A`. It is `>= 0` where the section grows; so growing sections are the good direction for `t`.
*First variation.* The surfaces `Σ_θ` move with normal velocity `<(v n,0),ν_0> = v sin ϑ`, and `d|Σ_θ|/dθ = ∫ v sin ϑ tr A_θ` for the convention `A = <Dν_0,·>`, `tr A > 0` for spheres. This is `∫P_θ`.
*Area.* Two faces `|O|+δ_1|∂O|+πδ_1²` and the edge `∫_0^δ(|∂O|+2π(δ_1+ϱ(s)))ds`; so `|Σ_θ| = 2|O|+(2δ_1+δ)|∂O|+const`. The spectral solver confirms `∫P_θ = 2|O|'+(2δ_1+δ)|∂O|'` to `1e-9`.
*Trace.* For fixed `c` the coefficient `χ_0(αc)` is a constant; `tr_Π Hess w_θ = Δ_{Σ_θ}w_θ+O(α)` for `Π = TΛ_c`, which is `O(α)`-close to `TΣ_θ`. So
`tr_Π Hess ψ_c = α[P^Π+χ_0(avg P_θ-P_θ+O(α))]`, `P^Π = P_θ+O(α)`, as claimed.
*Transition.* If `χ_0 < 1`, then `v >= 0` at all heights within `Cα` of `c` (this uses `2θ_0` in (4.10) against `3θ_0/2` in the definition of `χ_0`), so `P^Π = -α^{-1}ν_0(t)tr_ΠA >= 0` exactly, and `tr >= αχ_0(avg P_θ-Cα)`. For `χ_0 = 0` it is `αP^Π >= 0`; for `χ_0 > 0` we have `θ_0 < θ < 1-θ_0`, where `avg P_θ` is bounded below. In the numerical test the minimum over a leaf in the transition is exactly `χ_0 avg P_θ` (attained on the faces).
*Order.* First `δ+δ_1` small, depending on `inf 2|O|'` and `sup |∂O|'` over `[θ_0,1-θ_0]`; then `w_θ` and the constants `C` are fixed; then `α`. This is the order in the text. It is really needed: for my ellipses with a smaller growth of the area (factor `1.03²` instead of `1.10²`) and `δ = 0.24`, `avg P` is negative at `θ = 0.45`.
*From `ψ_c` to `𝔠`.* `c ↦ c-αχ_0(αc)w_{αc}(p)` has the derivative `1+O(α²)`; so the `Λ_c` form a smooth foliation. `𝔠-c = ϖ(ψ_c-c)` with `ϖ > 0`; on the common kernel at a point of `Λ_c`, `Hess 𝔠 = ϖ Hess ψ_c`. So Lemma 4.11(ii), second case, applies.
*Family.* `v >= 0` for `θ <= 1/3` and `θ >= 2/3` (scaling about an interior point with a nondecreasing factor), and `d|O^θ|/dθ = 𝖺' > 0` on `(0,1)`. So (4.10) holds with `θ_0 = 1/6`: `2θ_0 = 1/3`. The combination of support functions stays smooth and convex because radii of curvature are averaged.

### Question 4: the solid torus `T_0`. Yes, with issues 1, 5, 6

*Orientation.* `(x,t_1)` preserves and `(x,t_2)` reverses the orientation; so `(x,L-t_2)` preserves it, and the glued manifold is oriented.
*Gluing.* The remaining part of `B̄` and `𝖧_0` are glued along the open sets over `{0 < t < l}` and `{L-l < t < L}`, where both have the same sections and the same metric. The result is Hausdorff (points that cannot be separated would need a sequence in the overlap with `t -> 0` in the first piece and `t -> l` in the second) and compact. `B̄` embeds: the tips lie in `𝖧_0` over `t < t_5-1` and over `t > L-t_6+1`, which are disjoint.
*Shift by `ε_1`.* The change of `ã` is `ε_1(1-χ_1(u/u_1))`, with derivatives `<= Cε_1/u_1² <= Cu_1`. So the mean curvature changes by `O(u_1)`, the shell by `ε_1 <= u_1³` and the angle by `Cu_1²`. For `0 < u < u_1` the sections of `𝒯_2` need not be monotone in `t = L-t_2` in the good direction; `f_2` is not used on the edge there. For `u <= 0` the wall is vertical (round end), or its sections do not grow with `t_2` (arm). The area of `Q_2` becomes strictly larger.
*Mean curvature.* `∂T_0` consists of parts of `∂B` (`H > 0`), of the walls of `𝒯_1`, `𝒯_2` (question 2), and of the wall over the middle part, whose mean curvature is `κ_{∂O^θ}+O(α)`.
*Independence of `α`.* For `α -> 0` the middle part converges locally, uniformly in `θ`, to cylinders over the compact family `O^θ`. So the bounds of the second fundamental form, the lower bound of the mean curvature and the width of the normal neighbourhood are uniform; hence `δ_*` and the profile can be fixed before `α`.
*`T_0` contains `B̄`,* since `𝒯_i ⊃ K_i ∩ {t_i > 0}`; and `B̄ ⊂ int T` for `δ_1 > 0`. This is (Z0).

### Question 5: `φ`, `φ̂`, (4.10b)-(4.10e), `ζ_2`, (4.10g). Yes

*`φ`.* `𝒜` is an open annulus. In the two collars the prescribed functions have closed level curves parallel to the ends, `u` increases from the end at `E_2`, and `t` increases towards the end at `E_1`. The compact annulus between the collars is a product, so there is an interpolation without critical points if `c_1 > u_*`. Since `φ` has no critical points, its minimum over the part outside of `{u < u_*}` is `u_*`.
*(4.10c).* `∇(φ∘π_B) ⊥ N_B` and `∇ρ_B = -N_B`. So `<∇φ̂,n> = <∇(φ∘π_B),n-N_B>-<N_B,n> <= -1+Cu_1`, and `|∇^Tφ̂| >= |∇(φ∘π_B)|-C|n-N_B| >= 2c_3-Cu_1`. Numerically, in a curved tube with a contact curve of variable height: `<∇φ̂,n> <= -0.847` for `u_1 = 10^{-2}` and `-> -1`; `|∇^Tφ̂| >= 0.744`; for `u_1 = 0.1` both fail; so "small `u_1`" is not only a formality.
*(4.10d).* On `𝒰∩T` the point lies between `∂B` and `∂T`; `d <= C_5(u_1²+δ_1)`.
*(4.10e).* `|ξ(y)-q|` is `|b|` on `T'`, `b-δ` on `T`, and `ϱ(s') <= min(s',δ-s') <= |b|` on the edge. `dist(q,∂B) <= C_5(u_1²+δ_1)`. So `π_B(ξ(y))` and `q` are `C(|b|+u_1²+δ_1)`-close, and also `|ρ_B(ξ(y))| <= C(|b|+u_1²+δ_1)`. `φ = u` for `-u_*/2 < u < u_*`, `φ >= u_*` elsewhere, `u` and `φ` are Lipschitz. This gives both inequalities; the upper one only for `u < 0`, as stated. Numerically both quotients are `<= 1.06`.
*`ζ_2`.* `F^+` is well defined: `W` is a neighbourhood of the connected set `T_m` with two simply connected tubes attached, and two local isometries that agree on an open set agree. `ζ_2(x,t_m) = 0`, because `F^+(x,t_m)-c(t_m) ⊥ N(t_m)`; `∂_tζ_2 = ℓ<N(t),N(t_m)>`, `|N'| = |k|`, `|t-t_m| <= l/2`; so `<N(t),N(t_m)> >= 1-1/32`, and the quotient in (4.10g) is `>= (31/32)q_0`. `D²ζ_2 = 0`, since `ζ_2` is an affine function of a local isometry. `|ζ_2| <= C_2` on `W`, because `W` involves only bounded ranges of `t`.

### Question 6: Lemma 4.13. Yes, with issue 2 for its application

*Hessian of `b`.* With `d` = distance to `∂T`, `S = Dn` (positive for a ball), the surface at depth `d` has the shape operator `S(1-dS)^{-1}` with respect to `n`, and `Hess d = -S(1-dS)^{-1}`. So `Hess b = -Hess d = S(1-dS)^{-1}` on `T'` and `Hess b = Hess d = -S(1-dS)^{-1}` on `T`. On the edge `g_0 = ds'²+γ((1+ϱS)·,(1+ϱS)·)`, `ϱ' = cos ϑ`; so `Hess s' = cos ϑ S(1+ϱS)^{-1}` and `Hess b = -Hess s'`. The three formulas agree where the patches meet (`ϑ = π` at `T'`, `ϑ = 0` at `T`).
*(4.10j).* `ξ` maps the surfaces `{b = const}` isometrically to parallel surfaces of `∂T`; so the tangential part of `∇(φ'∘ξ)` is `∇^Tφ'`, and `∇f = X∂_b+Pv`. The vectors `v^⊥` and `e_2 = (Xv-P∂_b)/(X²+P²)^{1/2}` are an orthonormal basis of `ker df`. `Hess b(e_2,e_2) = X²<S_bv,v>/(X²+P²)`, hence `tr_Π Hess b = tr S_b-P²<S_bv,v>/(X²+P²)`; `db²(e_2,e_2) = P²/(X²+P²)`; the last two terms are (4.5) for `ζ = φ'`. This is (4.10j). It agrees with a direct computation on `N_0 ⊂ R^4` (Christoffel symbols, 60 digits, 12 random cases for each of the three patches) with relative errors `<= 1.4e-28`.
*Constants.* `εC' <= 1/2` gives `1/2 <= X <= 5/2`. For `b <= 0`: `tr S_b = Σκ_i/(1-dκ_i) >= Σκ_i >= H'`, and `Z_K'P²|S_b|/(X²+P²) <= 2·ε²C'²·2C'·4 = 16ε²C'³`; so (4.10j) is at least `H'-16ε²C'³-2εC'`. For `b >= 0`: the second term is at least `Kε²c'²/(9+1/4) >= C_4'c'²/10`; the first is at least `-2(4C'+2C') = -12C'`, the third at least `-2εC' >= -1`, the last is `>= 0`. So `C_4' = 130C'/c'²` is enough. It depends only on `C', c'`, not on `H'`.
*The sign of the last term.* `ν_0(φ') = sin ϑ<∇φ',n> <= 0` on the edge and `tr_ΠA >= 0`. This is where `<∇φ̂,n> <= 0` is used; it would fail for `φ` instead of `φ̂ = φ∘π_B+ρ_B` if `n ≠ N_B`.

*(ii), `f_4`.* Defined only on `T'`, where `A = 0`; `Hess f_4 = λD²ζ_2 = 0`.
*(ii), `f_2`, `f_3`.* The leaves are totally geodesic for `|dx|²+ℓ²dt²`, so `D²t` vanishes on pairs of vectors tangent to a leaf (`∇dt = -(d_xℓ⊗dt+dt⊗d_xℓ)/ℓ-(∂_tℓ/ℓ)dt²`; every term contains `dt`). For `Π = ker d(t∘ξ)`, `dξ(Π)` is tangent to a leaf, and `tr_Π Hess(t∘ξ) = -ν_0(t)tr_ΠA`. So exactly `<∂_t,n> <= 0` is needed on the edge, and nothing on the faces. I went through all places where the edge belongs to the domain of `f_2` or `f_3`:

| part of the edge | function | why `<∂_t,n> <= 0` |
|---|---|---|
| `E_1` round, `0 < t <= t_5` | `f_3` | sections of `𝒯_1` grow (4.9a) |
| `E_1` arm, `3l_a/4 < t <= t_5` | `f_3` | sections constant (4.9b) |
| `t_5-1 < t`, `θ <= θ_0`; `θ >= 1-θ_0` | `f_2`, `f_3` | `v >= 0` by (4.10); `f_3` only up to `t_5+1`, i.e. `θ < α < θ_0` |
| `θ_0 < θ < 1-θ_0` | `f_2` | not needed, Lemma 4.12 |
| `t >= L-t_6`, `u < 0`, `E_2` round | `f_2` | wall vertical, also after the shift by `ε_1` |
| same, `E_2` arm | `f_2` | sections do not grow with `t_2` |
| same, `E_2` cap | `f_2` | `∂_tr̃ >= 0` |

Along a normal of `∂T_0`: `d/dσ<N,n> = <∇_nN,n>`, and `∇_nN = <n,N>∇_NN`, because `N` is parallel along the leaves; so `<N,n>` satisfies a linear homogeneous equation and keeps its sign. For an arm `E_1`, points of the edge with height `> l_-` over a foot point with `t < l_-` do not occur for small `δ+δ_1`, since `η'` vanishes to infinite order at `3l_a/4`.

### Question 7: order of the choices. No circular dependence

*Arm constants (only if `E_1` is an arm).* `(O,k,l_a)` → extension of `k`, `c_4` in (4.8) for this end → for all `ε_*` below a first bound: `C_6`, `d_5`, and the constants `H' = c_4/2`, `C'`, `c'` of `𝒲_5`, `φ_5` → `C_4'`, `ε_5` → `K_5 = C_4'/ε_5²` → `ε_*` (`C_6ε_*K_5 <= 1/4`, `C_6ε_* < d_5/4`, mean convexity of the wall, convexity of `K_{η_∞}`, and issue 4).
So `ε_*` depends on `O, k, l_a` only. Three points that could spoil this do not:
- `l` is common to both ends and depends on `E_2`. It enters `φ_5` only through `-l/2`, `0 < l <= l_a/16`, so `|φ_5|` is bounded in terms of `O, l_a`; and no condition on `ε_*` in (7) involves `l` (there `d`, `δ`, `δ_1` are compared with `ε_5l`, but not `ε_*`).
- `c_4` has to be the constant of `E_1` alone. This is so in (4.8); 1402 declares only `l` and `q_0` to be common.
- The shift by `t'` replaces `(k,l_a)` by `(k(·+t'),l_a-t')`; the infimum over `0 <= t' <= l_a/2` is positive by compactness (1314).

*All other constants.* `F`, the ends, `t'`, `l`, `u_*`, `q_0`, `N`, and `u_1` for `𝒯_1` → `𝒜`, `φ`, `φ̂`, `C_3`, `c_3`, `C_2` → `H_0`, `C_1`, `C_5`, `d_1` (uniform for small `u_1, ε_1, δ, δ_1`) → `C_4`, `ε` → `K_ε` → `u_1` → `ε_1` → `Q_2`, `O^θ`, `θ_0` → `λ` → `δ, δ_1` → `α` → `L`, `ω`, `t_0`, `ϱ_0`.
Each constant depends only on earlier ones. The two places where one might suspect a circle: `ε` needs `C_5` and `d_1`, which must not depend on `u_1`; they do not, because the second fundamental form of `𝒴` is bounded independently of `u_1` (1342) and the surfaces `𝒲` converge in `C^1` (confirmed numerically down to `u_1 = 10^{-5}`: `|S| <= 7.1`, all quotients bounded). And `δ` depends on `O^θ`, hence on `ε_1`, but nothing before depends on `δ`.
The hypothesis `δ, b' < d'/2` of Lemma 4.13 is not mentioned in the choices, but follows: `C_5u_1² <= ε²/(4C_4) <= d_1/1000`, and `C_6ε_* < d_5/4`.

### Question 8: the comparisons (1)-(7). All correct

I use `C_3, C_5 >= 1`, `ε(C_3+C_5+1) <= min(d_1/8,1/4)`, `C_5u_1 <= ε/128`, `C_5(δ+δ_1) <= εu_1/128`. First, `C_5(b_1+u_1²+δ_1) <= u_1/160`: indeed `C_5u_1² <= εu_1/128`, `C_5δ_1, C_5δ <= εu_1/128`, and `C_5b_1 <= εu_1/128+C_5(εu_1/64)`, `εC_5 <= 1/4`.
And `Z_{K_ε}(b) <= δ+2b_1 = 3δ+2C_5u_1²+2C_5δ_1 <= (5/128)εu_1 < εu_1/16` for `0 <= b <= b_1`.

1. `b >= -δ`, `u >= -u_1/8`: `f_1 >= -δ+ε(3u_1/8-u_1/160) >= 0.36 εu_1`. Claimed: `εu_1/8`.
2. `-u_1 < u <= -3u_1/4`. For `b >= 0`: `f_1 <= (5/128)εu_1+ε(-u_1/4+u_1/160) <= -0.20 εu_1`. For `b = -d <= 0`: `Z(b) <= δ-d` and `εC_5d <= d/4`; so `f_1 <= δ-3d/4-0.24 εu_1`. Claimed: `-εu_1/8`.
3. `-d_1 < b <= -d_1/2`: `Z(b) = b`, `f_1 <= -d_1/2+d_1/8 = -3d_1/8`. Claimed: `-d_1/4`.
4. `|f_4| <= λC_2 = εu_1/16`; `|f_2| <= λq_0C_2/4 <= εu_1/64` where `t > L-C_2`. There `𝔠 = t`, because `1-θ < αC_2 < θ_0`; the condition `θ_0q_0/(4α) > C_2` (1507) gives this.
5. `f_3(l_-) = -8`, `f_3(l_c) = 16·(3/4)-8 = 4`, `f_3(l_+) = 8`. The bounds by `1` follow from `Z <= 1/4` (issue 10), `ε(C_3+u_1/2) <= 1/4`, `ε_5|φ_5| <= 1/8`, `λC_2 <= 1`.
6. For `t > t_m`: `f_4 >= λq_0(t-t_m)/2 > λq_0(t-t_m)/4 = f_2`; for `t < t_m` both are negative and the order is reversed. The gap at the two ends `t = L-l/4`, `t = L-3l/4` is at least `λq_0l/16`.
7. Near the wall, for `t < l`: `f_5 = ε_5(t-l/2)+O(δ+δ_1)`, so `<= -ε_5l/4+...` for `t <= l/4` and `>= ε_5l/4-...` for `t >= 3l/4`. For `l <= t < l_+`, `b >= -δ`: `a >= ã-O(δ+δ_1)`, so `f_5 >= ε_5l/2-O(δ+δ_1)`. On `T'` at depth `d`: `f_5 <= ε_5(t-l/2)+d/4+δ-d+O(δ_1)`. For `f_5-f_1`: if `b <= -δ` the terms `Z` cancel and `f_5-f_1 >= ε_5l/4-ε(C_3+u_1/2)-O(δ+δ_1) >= (7/32)ε_5l-...`; if `b >= -δ` one loses at most `εu_1/16+2δ`. Claimed: `ε_5l/8`. Finally `ε_5l/8 > εu_1/16`, since `ε(C_3+1) <= ε_5l/32` and `u_1 <= C_3`. For `b <= -d_5/2`: `f_5 <= -d_5/2+d_5/8`.
   Only the domain of the last comparison is too small (issue 3).

### Question 9: the function `f`. Yes; the maximum structure is right in all cases (issues 3, 4)

*At least one function is defined at every point.*
- `T'`: `f_4` over `T_m`, over `{0 < t < l_+}` and over `{t > L-3l/4}`; `f_3` over `{l_- < t < t_c}`; `f_2` over `{t_c < t < L-l/4}`. These sets cover `T'`.
- Edge: `f_1` if the foot point is in `𝒲`. Otherwise the foot point has `t >= 7l/8` on the side of `E_1`, or `u <= -u_1` on the side of `E_2`. On the first side: `f_3` for `t > l_-`, and for an arm `f_5` for `t < l_a`; `l_- < 7l/8` for a round end. On the second side: `f_2`, since `u < 0`.
- `T \ B`: over `{t_i <= l}` (arms: `{t_1 <= l_a}`) the sections of the body are discs, so there is only the thin layer next to `∂T`, which is in `𝒰` or `𝒰_5`. *Dents* of the tips lie over `{t_1 > l}` (arm: `{t_1 > l_a}`) and `{t_2 > l}`. There `f_3` is defined at all points of `T \ B` with `l_- < t < t_c`, and `f_2` at all points with `t > t_c` that are not in the part `{u >= 0}` of the shell. A dent of `E_2` can reach down to `t_2` slightly above `l`, i.e. to heights `t > L-s(q)`; it is not in the shell if `d_1` is small compared with the thickness of the body between the dent and `Y`. `d_1` may depend on the body, so this is allowed; it is contained in "the points of `T \ B̄` near `𝒲` lie between `∂B` and `∂T`" (1435).

*Ends of the domains.* All of them, with the function that is defined there and larger:

| `f_i` ends at | patch | larger function | reason |
|---|---|---|---|
| `f_1`: `b = -d_1` | `T'` | `f_2` (over `t <= L-3l/4` near `E_2`), else `f_4` | (3), (4) |
| `f_1`: `u = -u_1` | `T'`, edge, `T` | `f_2` | (2), (4) |
| `f_1`: foot at `t = 7l/8` | `T'`, edge, `T` | `f_3` (round), `f_5` (arm); arm and `b <= -d_5`: `f_4` | (5), (7), issue 3 |
| `f_1`: `d = d_1` on `T` | - | - | such points lie in `B` |
| `f_2`: `t = L-l/4` | `T'` | `f_4` | (6) |
| `f_2`: `b -> 0-`, `u >= 0` | `T'` | `f_1` | (1), (4) |
| `f_2`: `u = 0` | edge, `T` | `f_1` | (1), (4) |
| `f_3`: `t = l_-` | `T'` | `f_4` | (5) |
| `f_3`: `t = l_-` | edge, `T` | `f_1` (round), `f_5` (arm) | (5) |
| `f_4`: `t = l_+` | `T'` | `f_3 = 8` | (5) |
| `f_4`: `t = L-3l/4` | `T'` | `f_2` | (6) |
| `f_4`: `b -> 0-`, `u > 0` | `T'` | `f_1` | (1), (4) |
| `f_4`: `b -> 0-`, `7l/8 <= t < l_+` | `T'` | `f_3` (round), `f_5` (arm) | (5), (7) |
| `f_5`: foot at `t = 0` | edge, `T` | `f_1 > 0 > f_5` | (1), (7) |
| `f_5`: foot at `t = 0` | `T'` | `f_4 >= -εu_1/16 > f_5` | (4), (7) |
| `f_5`: `t = l_+ = l_a` | all | `f_3` | (5) |
| `f_5`: `b = -d_5` | `T'` | `f_4` | (7), (4) |
| `f_5`: `d = d_5` on `T` | - | - | such points lie in `B`, by (4.10i) and `C_6ε_* < d_5/4` |

`t = L` is not an end for `f_2`: on `T'` it has ended before, on the edge and on `T` all points near `t = L` have `u > 0`. The ends `t = t_5-1` of `f_2` and `t = t_5+1` of `f_3` are cut off at `t_c`. Near `t_c`, `f = f_3` for `t <= t_c` and `f = f_2+ω` for `t >= t_c`; this is continuous and strictly increasing in `t`, and no other function is defined there.

*The four combinations.* The type of `E_1` enters only through `(l_-,l_+)`, `f_5` and the rows "round/arm"; the type of `E_2` only through the wall for `u < 0` (question 6) and the choice of `s`. No row depends on both. So the combinations need no separate argument.

*(P) and (Z1).* At a point `y` where `f_i` ends, `f̃` is near `y` the maximum of the functions that are defined at `y`, because the inequality is strict at `y` and the functions are continuous up to there. So Lemma 4.11(i) gives (P). All inequalities are strict on compact sets, the formulas extend across `∂B` (the distance `d` up to `d_1`, `b` up to `b_1` plus a small number; `(2δ+b')K <= 3/4 < 1` leaves room in (4.10h)), and so (Z1) holds in a neighbourhood of `P_0`.

*Numerical test* (`r24_model.py`): complete rotationally symmetric bodies with straight axis, with deep bores along the axis in both tips, and parameters chosen exactly in the order of the text. `(E_2,E_1)` = round/round (radii 1/1 and 1/0.7), round/arm, arm/round, arm/arm, cap/ball of radius 0.005. For every pair of neighbouring mesh points of `N_0 \ B` where a function is defined at only one of the two, I check that another function is defined at both and is larger. 52000-59000 points and 3600-4400 such pairs per model: 0 violations, also if `f_4` is replaced by `±λC_2` away from `E_2` (to imitate a bent body). The program lists which end occurs on which patch and which function wins; all rows of the table occur, with the predicted winner or with a third function that is still larger. The sub-case `b <= -d_5` of issue 3 needs `d_1 > d_5`; it is tested in `r24_model_d1.py` (two models, 0 violations, `f_4-f_1 >= d_5` at the 400 points checked). As a control, a gate that is cut at `u = -u_1/4` gives 87 violations.

### Question 10: the blocked levels, (Z2) and (Z3). Yes

*Upper part.* For `t >= l_c` and `t < t_c`: `f̃ = f_3 >= 4`, strictly increasing in `t`, because the others are `<= 1`. Outside `{l_c <= t < t_c}`: `f̃ <= 4`, since `f_1,f_4,f_5 <= 1`, `f_3 <= 4` for `t <= l_c`, and `f_2 <= λq_0(l/2+1)/4 < 1`.
*Lower bound.* `t_m-t_c = 1/α+t_6-l/2 > 1/α`; so `f_2(t_c) < -λq_0/(4α) < -λC_2`. For `t > t_c` and `f_2` defined: `𝔠 > t_c`, `f_2 > f_2(t_c)`. On `T'` where `f_2` is not used: `f_4 >= -λC_2` or `f_3 >= 4`. On the edge and on `T` where `f_2` is not used: `f_1 >= εu_1/8` where the foot point is in `𝒲` with `u >= 0`; for an arm `f_5 > 0` for `3l/4 <= t < l_a`; for a round end `f_3 >= 4` for `t >= 3l/4`.
So `f̃` takes values in `[f_2(t_c),f_3(t_c)]`, an interval of length `ω`, and the values in `(4,f_3(t_c))` only over `{l_c < t < t_c}`, where `f̃ = f_3(t)`. This is (Z2) for every `I_0 ⊂ (l_c,t_c)`; `G(I_0)` is shorter than `f_3(t_c)-4 < ω`.
*Position of `t_0`.* Round end: `l_c = 3l/4 < l < min s_1 <= max s_1 < t_0`; for `t > max s_1` the wall is vertical with `O_t = Ō`. Near the highest point of `Γ_1` the body is `{a >= A(q,u)}` with `A = O(u²)`, so it has interior points slightly above `max s_1`. Arm: `l_c = l_a-l_a/16 = 15l_a/16 < t_0 < l_a`; the wall is vertical for `t >= 3l_a/4`, and the sections of the body are discs close to `Q_1`. So `O' × I_0 ⊂ B` exists in both cases, for small `ϱ_0`.
*Product structure.* Over `I_0` the wall is vertical, so `T` is `(Q_1)_{δ_1} × I_0` with `|dx|²+ℓ²dt²`, `n` is horizontal, and `N_0 = Σ × I_0` with `h+ℓ²dt²`. The edge of `Σ` does not meet `B̄` and has `R(g_0) > 0` by (4.6). This is (Z3).
*Use in 4.10.* I went through 4.10 again. The steps (1)-(7) use `f` only through (Z1), (Z2), and the geometry only over `Σ × I_0`. Nothing there assumes that `f` is smooth, or that `N_0` is a product outside of `I_0`.

### Question 11: case (c). Yes

*Constants.* `κ|x| <= |∇U| < 1` gives `κR <= 1`; `r_2² = R²κ/(2κ') <= R²/2`, so `κ²r_2² <= 1/2` and `a/(r_2-a) = κ²r_2²/(5-κ²r_2²) <= κ²r_2²/4` (this needs only `κ²r_2² <= 1`). Hence `β² = a/((r_2-a)r_2²) <= κ²/4`.
*`w`.* `z'` is decreasing and `βs` increasing, equal at `r_2`; so the integrand in (4.10l) is `>= 0`, `w <= U`, and `w = U`, `∇w = ∇U` at `|x| = r_2` (`C^{1,1}`). `D²y = D²U-β >= κ/2`, `∇y(0) = 0`; so `y_r >= κ|x|/2 > 0` and `w` increases along rays. `U <= κ'r_2²/2 = κR²/4` for `|x| <= r_2`; so above this height the sections of `T_-` and `V` agree.
*Mean curvature.* The body is above the graph, so the outer normal points down and `H = div(∇w/(1+|∇w|²)^{1/2})`, which is the bracket formula: `(1+|P|²)tr M-M(P,P) = tr M+M(P^⊥,P^⊥)`. The part `D²y` contributes `>= κ/2+κ/2 = κ` already in the trace. The radial part contributes `z''(1+p_θ²)+(z'/s)(1+p_r²)`, and with `p_r >= z' > 0`, `z'' = -½a^{1/2}(s-a)^{-3/2}` and `(z'/s)(1+z'²) = a^{1/2}(s-a)^{-3/2}` this is at least `½a^{1/2}(s-a)^{-3/2}(1-p_θ²) > 0`. For `s -> a`: `(1+|P|²)^{-3/2} ~ ((s-a)/a)^{3/2}`, so `H -> (1-p_θ²)/(2a)`.
The strict positivity up to the edge uses `sup|p_θ| < 1` on the compact set `|x| <= r_2`, which holds.
*Test.* 24 random non-radial caps with cubic and quartic terms, `κ'/κ` between 3.5 and 11: `min H/κ = 2.2` over `a < |x| < r_2`, the limit formula up to `5·10^{-9}`, `U-w > 0`, `∂_tr > 0`, equal sections above `κR²/4`.
*Smoothing.* `r` is `C^{1,1}` (near `|x| = a` it solves `|x| = a+(τ_+)²/(4a)`), nondecreasing in `t_V`. For given `(r,∇r)` the mean curvature is affine in `D²r`; so for the convolution it is an average of values `>= c > 0` up to `O(ε)` (oscillation of the coefficients times `sup|D²r|`). `|r_ε-r| <= Cε²` because the kernel is symmetric and `D²r` is bounded. In the zone where `χ` varies, `r` is smooth and `∂_tr > 0`, and the convergence is in `C²`. `r̃ >= r` by the shift. Test: `|r_ε-r| <= 0.03 ε²/a`, `min H/κ = 1.89` for three values of `ε`, `∂_tr̃ >= 0`.
*Reduction to (b).* What is used of `E_2` in 4.11: the tube contains the body part and coincides with it for `t_2 <= l`, also for `|u| <= u_*`; its wall is mean convex; the sections do not grow with `t_2` for `u < 0`; the last section is convex with positive curvature and has a larger area than `Q_1`; `S²∩E_2` is a disc on which `u` has no critical points for `|u| < u_*`. All this holds with `s = κR²/16`, `u_* = l_max = κR²/32`: `|u| <= u_*` means `κR²/32 <= t_2 <= 3κR²/32 < κR²/8`, where the tube is the cap. `|Q_1| <= |O| < πa_-² <= |Q_2| = πa_+²`. At points of `T'` near the edge with `L-t < 3l/4 < s/2` we have `u > 0`, so `f_1` is available. `ζ_2 = t-t_m`, since the metric is `|dx|²+dt²`. The gate has a wall that is not vertical, which matters only for `f_2`, and there `<∂_t,n> <= 0` is enough.
`E_1` may be an arm or a round end; nothing changes. The example (`a_- = 0.0056678`, `1/a_- = 176.4 < 177`) is right.

### Question 12: the statements in Section 0 and Section 5

They agree with what is proved, up to issues 7-9. In detail:
- *Theorem 6 (a), (b), (c), conclusion* (86-96): the same as in 4.7. "No immersed minimal sphere encloses `∂M`" is Claim 4 and the paragraph after it; "no exterior attains it" is Theorem 1 and needs `F` noninjective, which is assumed.
- *"there is, apart from `H > 0`, no condition on the rest of the body, and in (b) there is no condition on the size of the two ends"* (99): right.
- *"So (b) holds for every body with `H > 0` and with two round arms, ..., or with two disjoint half balls"* (99): right, also for exact half balls (question 1).
- *`C²`-open sets* (100): right; it follows from the stability of round ends, the bent dumbbell and openness of `H > 0`. It is correctly not claimed for arms.
- *Attaching bars* (100): marked as a remark that depends on arXiv 1607.05604 and is not used. I did not check that paper.
- *Restrictions* (102, 1147, 2007): "surfaces of genus `>= 1` are not excluded", "additional handles", "two disjoint spheres enclose together" are stated. No overstatement.
- *What is not covered* (111-121): the open cases are described correctly, given the other theorems. The example "two arms which taper quickly" (115) is consistent with (E1): shortening `l_a` does not reduce the slope `∂_ta_K`.
- *5.1* (2007) and *5.3, item 1* (2022-2025): consistent with 4.11. The remark on the obstacle is right: at a local maximum `p` of `f|_{∂M}`, `0 >= Δ_γf = tr_Π Hess f-H<N,∇f>`, so `H<N,∇f> >= 0`, and `N` points towards larger `f`. "Apart from the two ends of the handle it uses only `H > 0`" is right.
- Novelty ("new as far as we know") is not something I can check here.

## 4. What was checked, and how

*By hand:* every formula and every inequality in 4.11, in the order of the text, and once more against the list of the twelve questions; Lemmas 4.9-4.11 and 4.10 for what they need from (Z0)-(Z3); all examples in 4.7; the four combinations of ends; all cross references used in 4.7-4.11, Section 0 and Section 5 (every label exists, lemma numbers are unique).

*Numerically, with my own scripts* (all in `reviews/scratch24/`, outputs in `out/`; run with `python3 -I`; none of them uses the scripts in `code/`):

| script | time | what it tests | result |
|---|---|---|---|
| `r24_formulas.py` | 38 s | (4.9) with non-constant `k(t)`, elliptic `O`; wall of a round end with the logarithmic cutoff; (4.10j) against Christoffel symbols of `N_0 ⊂ R^4` (sympy/mpmath, 60 digits) | error of (4.9) `≈ 14(abs(ã)+abs(dã))`; `min H = 0.41` for `N >= 5`, negative for `N = 2`; (4.10j) relative error `<= 1.4e-28` |
| `r24_slowtube.py` | 39 s | Lemma 4.12 for the ellipse with axes 1.25, 0.8 and the turned ellipse enlarged by 1.10, family and edge profile exactly as in the text; `tr_Π Hess ψ_c` from the embedding in `R^4` | for `α = 10^{-3}, 10^{-4}`: `>= 0` on 16 leaves (rounding `3e-18`), `-> avg P_θ` where `χ_0 = 1`, `= χ_0 avg P_θ` at the minimum in the transition; for the leaves of `t`: down to `-451`. For `α = 10^{-2}` it is still negative (`-0.28`) |
| `r24_cap.py` | 83 s | (4.10k), (4.10l) and the smoothing for 24 random non-radial caps | question 11 |
| `r24_gate.py` | 11 s | gate in a tube about a helix, elliptic `O`, contact height variable: (4.10c), (4.10e), size of shell and angle, bounds of `S`, for `u_1 = 10^{-1},...,10^{-5}` | constants bounded for `u_1 -> 0`; for `u_1 = 0.1` the claims fail, as they may |
| `r24_model.py` | 11 s | the whole function `f` on six complete models, parameters in the order of the text: maximum structure, (Z2), (P) of `f_1`, `f_5`, mean convexity of `∂T` | 0 violations; the control with a shortened gate gives 87 |
| `r24_model_d1.py` | 9 s | the same with `d_1 > d_5` (issue 3) | 0 violations |
| `r24_examples.py` | 2 s | neck identities (sympy); example of case (a) (`min H = 3.7500`, axis `6.6736`); tilted ellipsoid as a convex tip; formula for `m''` | all confirmed |
| `r24_quotes.py` | 0 s | the quotations in Section 2 are literal | yes |

`r24_cap.py` needs a little more than a minute; the others less.

*Limits of these tests.* The global model is rotationally symmetric with a straight axis; the effect of a bent axis is only imitated by replacing `f_4` by `±λC_2`. The slow middle part is tested separately and is not part of the global model, which uses `𝔠 = t` near the ends, as in the text. Floating-point tests at finitely many points do not prove anything; I used them to look for wrong signs and wrong orders of magnitude, and found none.

*Scripts of the author:* I read and ran both; see issue 12.

## 5. What was not checked

- The cited gluing theorem (arXiv 1607.05604), used only in a remark; novelty claims and statements about the literature; the interpretation of PC-006437.
- Theorem 1 and Sections 1-3; 4.12-4.13 (Theorem 7).
- The proofs in 4.1-4.6 (necks, main sheet, Claim 1, Lemmas 4.2 and 4.3, (4.2)). I used their statements as given.
- Tapering arms that are not rotationally symmetric: I checked them by hand only. Part E of `two_ends_check.py` contains a numerical test for `f_5` alone.
- The comparison (7) in a curved tube, and the maximum structure in a curved tube, numerically.

