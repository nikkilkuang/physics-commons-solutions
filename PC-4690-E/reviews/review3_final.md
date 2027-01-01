# Referee report on `extension.md` (Theorem E)

Material: `reviews/ext_material_D/` (`extension.md`, SHA-256 `c5a90df4…`; line numbers below refer to this file). My programs, copies and outputs: `reviews/ext_D/`.

## 1. Verdicts

**Given Proposition 3.3, Proposition 5.1 and Lemmas 4.1 to 4.5, Theorem E is proved by this text: yes.**

**Changed places in Sections 4 and 5: correct.** In detail:

| Place | Verdict |
|---|---|
| Table of the windows (4.3) | Equal to `WINDOWS` in the program. With `LEVELS` = (3.1) every c in [0,1] lies in a window with a_0 = a_0(c), also at the common end points (left value). Nothing in the text still refers to the old division. |
| "Rounding" | True, and it describes the program. Two sentences are not literally right (F5, F6); no inequality depends on them. |
| "Evaluation" | True, and it describes the program. One detail is missing (F7). |
| "The case c = 0" | True, and it describes the program. One condition is missing in the list (F7). |
| Step 4, (5.16), (5.17) | Correct, including the cases P−a < z+a and P−2a < z+a. |
| Start of the proof of Step 5 (Π_1 for ϑ = 0) | Correct. |
| List before (5.27), paragraph after it | Every item is correct for z ≤ 2a and for z > 2a; the paragraph covers the case P−a < z+a. |
| `check_tail_family.py` | Evaluates (5.12) to (5.27) as written. In (5.12) it drops the two positive parts; they are zero by (5.25), which it checks, and the text says so. |

The only mathematical error I found is in a remark in Section 8; nothing depends on it (F1). I found no gap in the proof. F2 is an elementary assertion that is used without a proof. All other findings concern wording, notation or the description of files and programs.

## 2. Findings

| No. | Place | Explanation | Severity | Suggested repair |
|---|---|---|---|---|
| F1 | Section 8, "Limits", 2nd bullet, line 972: "For other *f* with negative Schwarzian derivative … the equation for y = f(x) is then not polynomial" | False in general. If f' = Q(f) with a polynomial Q, then y' = −μ y(t−1) Q(y) is polynomial, and Sf = QQ'' − Q'²/2 at y = f(x). This is constant iff Q''' = 0. Example: f' = (1−f²)(1+f²/4), f(0) = 0. This f is analytic on ℝ with values in (−1,1), f' > 0, f'(0) = 1, and Sf = −3/2 − 3y² + (9/8)y⁴ + y⁶/4 ≤ −3/2, not constant. The conclusion of the sentence (the proof does not carry over as it stands) remains right, because (3.2)–(3.6) are written for the cubic equation and Sections 4, 5 use (4.3). | error (in a remark, no consequence) | "the equation for y = f(x) is in general not polynomial, and never of the form (3.2): f' = Q(f) with deg Q ≤ 2 holds only if Sf is constant" |
| F2 | Section 1.2, line 56: "It is determined by μ and its history" | Used (the least period must be a function on Π in Lemma 2.5, and orbits are defined through histories) but not proved. Integrating (2.1) gives uniqueness only for t ≥ −1. | unclear | Add: if x, y are periodic solutions with the same history, they agree on [−1,∞). A period T of x is then a period of y there, hence on ℝ because y is periodic; so x(t) = x(t+nT) = y(t+nT) = y(t) for all t. |
| F3 | (3.1), line 259, and Prop. 3.3, line 352: "let the mode be that of (3.1)" | At the common end point c = 0.34 only a_0(c) is fixed by "the value of the left part"; the mode is not (ω on the left, α on the right). Harmless: the strips of both parts contain c = 0.34, and Corollary 3.4 works in both modes. | unclear | "At a common end point a_0(c) **and the mode** are those of the left part." |
| F4 | Section 1.2, Theorem E(a), line 66: "The set Π of all periodic orbits" | Π was defined as a set of points (μ, history); an orbit is a subset of Π. | cosmetic | "The set Π of all points on periodic orbits" |
| F5 | "Rounding", lines 550–555, against Lemma 4.3(d), line 625: "moreover δ_z < t_0 ≤ a by A_0 > 0" | The statement δ_z < t_0 is not of the kind that survives when δ_z is replaced by a larger number, and the program does not check δ_z < a_0. The text uses only z < 3a (Step 3, Prop. 6.2), and this follows from the unrounded numbers: z−2a ≤ −X_2(a)/λ(a) < t_0(a) ≤ a. (In the data δ_z ≤ 0.047.) | unclear | In (d) write "z−2a ≤ (−X_2(a))⁺/λ(a) < t_0(a) ≤ a by A_0(a) > 0; this does not use the rounded δ_z". |
| F6 | "Rounding", line 555: "because they are used only as lower or as upper bounds" | Not literally true for g_1 in the first part of (4.19), where g_1 ≤ 0 is a hypothesis of the proof of Lemma 4.4. The proof is still right: z > 2a gives X_2(a) < 0, so the replaced X_2 is negative, so (4.19), checked for the replaced numbers, gives g_1 ≤ 0 for the replaced g_1, and this is the one that occurs in (4.20). Also v_5 (rounded down in the program, line 239) is missing in the list. | unclear | Add: "(4.19) is checked for the replaced numbers, and only this is used"; add v_5 to the first list. |
| F7 | "The case c = 0", line 561; "Evaluation", line 559 | For the interval that contains 0 the program also requires the *first* condition of (4.13), since the second one contains 1/c (program lines 153–159); the list omits this. In (5.5) the program takes −t at the left and h̄ at the right end of a step (line 210); the text names only the monotonicity of h̄, W_+, δ. | cosmetic | Add both. |
| F8 | Notation | F̂ has two meanings inside Section 5: sup of F on [−a, v−a] in the proof of Lemma 5.2(a), line 713, and Φ(a_0−ℓ(1)+ℓ(ε_0)) in (5.19), line 811; the second one is in the list of "Rounding". κ: food-limited example, Section 3.4, and the list before (5.27). b: min(z−a, a) in the proof of 4.3(c), ∫G\|ξ\| in 5.2, the supremum in 6.2. η: time shift (2.3, 2.4), a zero (2.5), 0.03 (3.3 ff.). 𝓘: 3.3 and 6.1. N: 2.2, the cutoff, (5.25), and the number of roots in Section 8. The program calls ν_1 "x_1" (lines 237, 250, 251). | cosmetic | Rename at least F̂ in the proof of Lemma 5.2(a), and ν_1 in the program. |
| F9 | Section 1.1, Example, line 50: "The right-hand side belongs to 𝒮" | The right-hand side is −r(…), a decreasing function. The element of 𝒮 is u ↦ (e^u−1)/(1+κe^u). | cosmetic | "The function f(u) = … belongs to 𝒮" |
| F10 | "What the proof uses", line 84 | The list of external inputs omits the standard facts on ordinary differential equations: analytic solutions (Lemma 2.1), uniqueness (Lemma 3.1(a)), smooth dependence on initial values (Remark 2.7). | cosmetic | Add it. |
| F11 | Section 9, line 981 | "the tests also need scipy": `check_algebra.py` also needs sympy (named only in the table). `summary.py` (it prints the table of Section 3.6) and `make_figure_extension.py` (Figure 1; needs matplotlib) are not mentioned. | cosmetic | Complete the list. |
| F12 | Section 9, line 990 | `tail_output.txt` has one line per window, not "every box"; only `tail.json` has all 997 boxes. | cosmetic | Correct the sentence. |

## 3. What I checked and how

### By hand, line by line

* **Sections 1 and 2**, for general real-analytic f with f(0) = 0, f' > 0, f'(0) = 1. Lemma 1.1 (both cases, converse, the transformation to (1.3), the food-limited example). Definitions and Theorem E: it is well posed, apart from F2 and F4, and its parts say what the introduction claims. Lemma 2.1 (majorant). Lemma 2.2: all cases, also zeros of even and odd order and the double zero. Lemmas 2.3 to 2.5. Theorem 2.6, part 1 (density of the coincidences α+mP(α) = α̂+nP̂, the two cases for the Jordan curves, the limit at α_0, equality of the orbits) and part 2. Remark 2.7. Hypotheses: analyticity enters through Lemmas 2.1, 2.2 (and the isolated zeros of g' in Remark 2.7); f' > 0 through g > 0 in (2.2) and the sign of f; P' > 0 in Step 1 of part 1, in (2.5), and as P > 2π in the proof of (a); f'(0) = 1 only in the position of the Hopf points (and as g(0) = 1 in Remark 2.7).
* **Sections 3.1 to 3.3:** Lemma 3.1, Lemma 3.2(a)–(c), Corollary 3.4 (both modes, the C¹ statement for the shifted profile, the limits, the one-sided derivative at a_*).
* **Sections 4 and 5:** every proof twice, including the direction of rounding of every number, against the program.
* **Sections 6 and 7:** C¹ property of 𝒢, (6.2), index 0, the equation for ξ with ϑ = 0 and ϑ = 1, compactness, the argument with sections, Lemma 6.3, the gluing at a_*.
* **Section 8:** the count of the roots of λ+μe^{−λ} = 0, and h(x) = 1+(1−c)x/2+O(x²).
* **Claims:** apart from F1, Sections 0 and 8 do not claim more than is proved, taking the quoted literature as given.

### Computer algebra and high precision

* (3.3) against a discrete Fourier transform of (3.2): 1.4·10⁻⁴⁰. (3.5), (3.6) in both modes against difference quotients: ≤ 1.1·10⁻²³. (3.7): residual 2·10⁻⁴³ for c = 0, 0.3, 1. (`own/check_sec3.py`)
* 46 identities of Sections 1, 4, 5, 6 and 8, among them Lemma 1.1, (1.2), (4.2)–(4.4), (4.9) = (4.15), (4.16), (4.17) and its second form, (4.22), (5.6), r_0, s_0, k_1, the passage from (6.2) to (5.2), dλ/dμ: all correct (`own/check_sym.py`, `own/check_sym2.py`). The example in F1: `own/remark8.py`.
* All 82 formula numbers are unique and every reference inside the text has a target (`own/refs.py`).

### Numerically, with my own programs written from the text

* **All inequalities marked ▸** in double precision with outward margins (not ball arithmetic), 2000 intervals per unit of c, 600 steps: true on all of [0,1]. Smallest values of (5.27) in windows I–VII: 0.358, 0.651, 0.374, 0.448, 0.563, 0.521, 0.199. Largest values of (5.24): 0.211, 0.205, 0.884, 0.684, 0.501, 0.529, 0.775. (`own/own_tail.py`)
* For all 997 stored boxes, at 5 values of c each, my numbers lie on the safe side of the stored bounds (`own/cmp_stored.py`). The boxes cover [0,1] with the right a_0(c) (`own/coverage.py`).
* **241 orbits** (all windows, 7 values of c, 4–5 values of a): 73 statements of Lemmas 4.2–4.5, 5.2, Steps 1–5, (5.17), (5.21)–(5.23), every item of the list before (5.27). None violated (`own/run_orbits.py`).
* **ϑ = 0:** Proposition 5.1 says that there is nothing to observe here, so I tested (5.10), (5.11), (5.13), (5.16), the integral behind (5.18), and (5.21) with random histories of ξ, 84 parameter pairs × 25 histories. All quotients ≤ 1 (`own/theta0.py`).
* **Case z > 2a:** none of the computed orbits reaches it (the extreme case is z = 2a at c = 1), so neither the author's tests nor my test with orbits exercise it. I used artificial pasts that satisfy Lemma 4.5; 173 of 2800 have z > 2a, but only with z−2a ≤ 0.0012. Lemma 4.3(a)–(e), Lemma 5.2(b),(c), (5.11), Step 3 and the items on [2a, z+a] hold (`own/zlarge.py`).

### Reproduction (from a copy)

| Command | Result |
|---|---|
| `check_tail_family.py 1000 4` (full) | VERIFIED, 997 boxes, 39 s of CPU time; JSON byte-identical to `data_extension/tail.json` |
| `certify_family.py all part.json 4 0/40` | VERIFIED for 12 strips, 937 cells, 448 s; equal to the stored entries except for the times |
| `summary.py` on the stored `strips.json` | reproduces the table of Section 3.6 (479 strips, 35031 cells, max Z 0.972, min margin 0.0167, 10.3 h) |
| `check_algebra.py`, `recompute_tail.py`, `compare_tail.py`, `recompute_curve.py`, `sample_cells.py`, `sample_increments.py`, `compare_strips.py` | run; results as stated in Section 9 |
| `plant_tail.py` | 14 of 14 errors noticed |
| `plant_curve.py 2 "(3.19)"` | 2 of 2 noticed; the other 19 not run |

## 4. What I did not check

* Proposition 3.3: Sections 3.4–3.6 and `certify_family.py` were only read for the interface, and only 12 of 479 strips were recomputed, with the author's program.
* Statements about the literature, including the quoted propositions in Section 8.
* 19 of the 21 errors in `plant_curve.py`.
* The correctness of Arb, python-flint, numpy and the BLAS library.
* The case z > 2a with z−2a close to the permitted δ_z (up to 0.047) was checked by hand only.
