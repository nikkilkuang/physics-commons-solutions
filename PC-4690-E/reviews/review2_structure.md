# Review 2 of `extension.md`: structure, transfer from [S], continuation, literature

Scope: Sections 0, 1, 2, Lemma 3.1, Corollary 3.4, Sections 6, 7, 8, and every statement of [S] = `solution.md` that they use.
Taken as given: Proposition 3.3, Lemmas 4.1–4.5, Proposition 5.1. No network access. Own scripts are in `reviews/ext_C/`.

## 1. Verdict

**Given Propositions 3.3 and 5.1 (and Lemmas 4.2–4.5, which Section 6 also uses), Theorem E is proved: yes.**

I found no error and no gap in the proof of Theorem E itself. The logical chain is complete:

* Proposition 3.3 + Lemma 3.1 ⇒ Corollary 3.4 (curve on (π/2, a_*], P' > 0, good orbit at a_*).
* Proposition 5.1 + Lemmas 4.3, 4.5 + [S, Lemma 3.1] ⇒ Propositions 6.1, 6.2 (curve on [a_*, ∞), P' ≠ 0). Lemmas 4.2, 4.3, 4.5 ⇒ Lemma 6.3.
* Section 7 joins the two pieces to one C¹ curve. P' is continuous, positive at a_* and has no zero beyond a_*, so P' > 0 everywhere ⇒ Proposition 2.2.
* Proposition 2.2 + [S, Lemmas 2.2–2.4, 3.1, Theorem 7.1, Section 8], all valid for f_c ⇒ Theorem E, for every c ∈ [0,1], including c = 0 and c = 1, non-existence for μ ≤ μ_k^*, components, closures at the Hopf points and absence of isolas.

There is no circularity: [S, Lemma 3.1], used in the compactness step of Section 6, does not depend on the slow curve.
The argument is pointwise in c. No uniformity in c and no limit c → 0 is needed in Sections 2, 6, 7. In particular every finished strip of the certificate proves Theorem E for the c in that strip.

Repairs are needed only in side remarks (F2–F4), in wording, and for the missing output of the computation (F1).

## 2. Findings

Severity: **A** error that breaks the proof; **B** gap that can be filled; **C** unclear or inaccurate wording; **D** cosmetic.

**A: none.**

**F1 (B, formal; must be done before the theorem is claimed). Section 3.6 "Result", Section 9.**
The text says "`certify_family.py` verifies all conditions … So Proposition 3.3 is proved", but the table is still the placeholder `@@TABLE@@`; also `@@TIME@@`, `@@STRIPS@@`, `@@PLANTS@@`. As it stands the text asserts a result that it does not show. Until the run has finished and the final covering test in `all_strips` has passed for all seven parts, Theorem E is proved only for the c in finished strips.

**F2 (B, side claim, not used for Theorem E). Section 8, "Limits", second item; Section 1.3, first row of the table and last paragraph.**
"Section 2 holds for all real-analytic f with f(0)=0, f'>0, f'(0)=1" and "only f'>0 and the analyticity of f are used" are not proved by the text. Lemma 2.1 (analyticity of the periodic *solutions*) uses (1.2), that is, the constant Schwarzian derivative. Section 1.3 does not list this use.
*Repair.* Let K = x(ℝ) and |f^{(j)}(ξ)| ≤ C j! R^{-j} for ξ ∈ K, j ≥ 0. With M_n = sup|x^{(n)}|/n!, (n+1)M_{n+1} is at most μ times the n-th Taylor coefficient of C/(1−(u−M_0)/R) if u has the coefficients M_0,…,M_n. Compare with the analytic solution of u' = μC/(1−(u−M_0)/R), u(0)=M_0. The rest of Section 2 then holds as claimed.

**F3 (B, side claim). Section 0, second bullet; Section 8, "c = 1".**
"The whole of Theorem E for c=1 follows from known results and Cooke's rescaling." What is quoted is existence of the period-4 orbit and uniqueness of the slow orbit. Theorem E also says that there is *no* slow orbit for α ≤ π/2; otherwise Cooke's rescaling would give further orbits for every k. Nothing quoted covers this, and I cannot see from the text whether Nussbaum's theorem contains it.
*Repair.* Use your own Section 2 with the Kaplan–Yorke family as X_α. For u' = −tanh v, v' = tanh u, the polar angle on the level curve of log cosh u + log cosh v has the speed cos²θ·g(ρcosθ) + sin²θ·g(ρsinθ), g(s) = tanh(s)/s. This decreases as ρ grows, so the period T_1(r) increases strictly from 2π to ∞. With α = T_1(r)/4 and P = 4α all of Proposition 2.2 holds. So for c = 1 Theorem E has a short proof without a computer and without Nussbaum's theorem. I checked numerically that T_1 increases and that this family agrees with the solutions of the delay equation (8 digits, `t12.py`). This is worth adding.

**F4 (B, small, in a remark). Section 8, "So N = #{k : μ_k^* < μ}".**
The crossing argument alone does not give the count; the starting value and the absence of roots from infinity are missing.
*Repair.* If Re λ ≥ 0 then |λ| = μe^{−Re λ} ≤ μ, so no roots come from infinity. For μ < π/2 this gives |Im λ| < π/2 and Re λ = −μe^{−Re λ}cos(Im λ) < 0, a contradiction. So N = 0 for μ < π/2. The result is right (Lambert W, 1512 values of μ in (0, 40], no mismatch).

**F5 (C). Section 2, proof of Theorem E: "uses the following facts and no others".**
The list for [S, Theorem 7.1] is not complete. Step 3 also uses f_c(u) ≠ 0 for u ≠ 0 (to get x'(σ(s)) = x̂'(s) ≠ 0), and Step 2 uses the Jordan curve theorem and the continuity of winding numbers. All are available. Section 1.3 says "only P' > 0 is used", but (ii) and (iii) of Proposition 2.2 are used as well.

**F6 (C). Corollary 3.4: "that proof uses only that y(·) is a C¹ function of the parameter in C¹ and lies in C²".**
[S, Proposition 6.1, Step 1] also uses that y depends *continuously in C²* on the parameter; otherwise the derivative of the shifted profile need not be continuous with values in C¹. It is true here: y' = −τ^{-1} y(·−ω)(1+y)(1−cy) by (3.2), and the right-hand side is continuous in the parameter with values in C¹. One sentence is enough.

**F7 (C). (3.2).**
"Let X be a SOPS … y(θ) = √s Σ … , z_{±1} = 1" reads as a statement about every SOPS. It would need that the first Fourier coefficient of f_c(X) is not zero, and a time shift. Neither is proved, and neither is needed, since only Lemma 3.1 (from zeros of H to solutions) is used. Write "we look for y in the form", as in [S, Section 4.1].

**F8 (C). Proposition 3.3, mode ω.**
Lemma 3.1 needs ω > 0, but σ_e > 0 is not stated. It follows from (ii) and (iv): ω = a_*τ > 0 at σ_e. Say so.

**F9 (C). Introduction: "Sections 4 and 5 there [of S] … does not transfer; it is replaced by new estimates".**
The text does use the *proofs* of [S, Lemmas 4.2, 4.3, 4.4], [S, Propositions 5.3, 5.4] and [S, Proposition 6.1, Step 1]. State this list in the introduction. A reader has to substitute f_c for e^x−1 in several pages of another text that is itself a separate submission. I recommend stating and proving the transferred part once for general f, as a theorem "slow curve with (i)–(iii) ⇒ Theorem E". This would also cover F2 and F3.

**F10 (C). Section 0, third bullet.**
"Conjectured … for all decreasing feedback functions with negative Schwarzian derivative" is wider than the conjecture as quoted in Section 8, which is for S-maps (one of the limits f(±∞) finite) and for unstable K. Section 8 is precise; Section 0 should follow it.

**F11 (C). Section 8, remark on Conjecture 1(a).**
The logic is right and the dependence on a quoted, unchecked theorem is stated clearly. Two points:
(i) At μ = π/2 the equilibrium is not hyperbolic. Check that the form quoted in [LR, Section 2] has no hyperbolicity assumption. For μ < π/2 the general Poincaré–Bendixson theorem is enough: if 0 lies in the ω-limit set, then the solution tends to 0 because 0 is asymptotically stable; otherwise the ω-limit set is a periodic orbit, which Theorem E excludes.
(ii) For the food-limited equation say "every positive solution".

**F12 (C). Section 8, damping.**
Cooke's rescaling replaces a by (1−kT)a *and* f by (1−kT)f. The text mentions only a. The conclusion is right.

**F13 (D). Notation.**
In (6.1) the letter π is the unknown period, while π = 3.14… is used in Section 7 and in Theorem E. Also: x_1 is an orbit in Proposition 6.1 and a number in (5.18); a_1 is the end of a window and a parameter value; 𝒥 is a number in (5.18) and an interval in Section 6; T is the least period and the cell variable.

**F14 (D).**
* Contents line: "7 Proof of Theorem E"; Section 7 is "Proof of Proposition 2.2", and Theorem E is proved in Section 2. "Sections 3 to 6 prove this proposition" should be "3 to 7".
* The convention 1/c = ∞ for c = 0 appears only in Section 4.1 but is needed in Lemma 3.1 and its proof. For κ = 0 in the example, 1/κ needs the same convention.
* x_μ in Theorem E depends on k.
* 𝒢 in (6.1) also has the zeros X ≡ 0; "periodic solution" was defined as nonconstant.
* Example: "this is (1.3)" holds after the substitution w = ±Bu.
* References: Nussbaum 1979. From memory the pages are 25–54, not 25–34. Please check.

**F15 (D, outside my part).**
For c = 0 the function D(v) in Section 4.5 is undefined for v < 0. In Lemma 4.4 this case is excluded by (4.19). In (5.22) it is excluded only if (5.20) is read as requiring v_5 ≥ 0 when c = 0. The program enforces this; the text should say it.

## 3. What was checked, and how

H = re-derived by hand line by line; C = computer algebra (`alg1.py`); N = own numerical test.

### Statements of `extension.md`

| Statement | Result | How |
|---|---|---|
| Lemma 1.1, (1.1), (1.2), scaling to general f, AB = f'(0) | correct | H, C (both cases c_1 ≤ c_2 and c_1 > c_2) |
| Food-limited example, μ = rh/(1+κ), c = min(κ,1/κ), κ ≤ 1 and κ > 1 | correct | H, C |
| Definitions of Section 1.2 | complete, consistent with [S, 1.1] | read against [S] |
| Theorem E: consistency of (a), (b), (c), count, c = 0, c = 1 | consistent | H; N: random Newton searches at 6 pairs (c, μ) and, just below Hopf points, at 12 further pairs found only orbits predicted by Theorem E (`t4.py`, `t4b.py`, `t11.py`) |
| Lemma 2.1 | correct | H |
| Section 2, recalled content | correct | H; N: 24 cases (c ∈ {0, 0.3, 0.7, 1}, α ∈ {1.8, 3}, k = 0, 1, 2): rescaled orbit against direct time integration (error ≤ 2·10⁻¹¹), winding number 1, 2k zeros in (t_0−1, t_0), k < 1/T < k+½; no self-intersection (tested for k = 1); nesting of the curves for increasing α (`t3.py`) |
| Proof of Theorem E from Proposition 2.2, (2.2) | correct (wording F5) | H |
| (3.3), (3.7) as far as used | correct | H; N on 15 orbits, \|H_k\| ≤ 4·10⁻¹³ for the lower half of the modes (`t9.py`) |
| Lemma 3.1 (a), (b), both modes | correct | H |
| Lemma 3.2 as a transfer of [S, 4.3, 4.4] | correct | H |
| Corollary 3.4 | correct (F6, F8) | H; N: at a_0(c) for 18 values of c the defect is ≤ 0.0135 < η = 0.03, and P' ≥ 4 along the computed curve (`t6.py`) |
| "The orbit at a_* is a good orbit" (3.12) ⇒ (4.5), (4.6), max x = x(a) | correct | H, N |
| Edge a_* = a_0(c), common end points of parts, windows against parts | consistent; both programs use the same closed intervals and the same double-precision numbers | H; read `LEVELS`, `WINDOWS`, the end of a strip, the covering tests |
| (6.1), its derivative, Fredholm index, kernel ⇒ (5.2) with ϑ = 0 | correct | H; N: finite differences for 4 orbits (`t5.py`) |
| (5.2) with ϑ = 1, Π_1 = P'(a); (5.3) | correct | H; N for 4 orbits (errors of the size of the difference quotient) |
| Proposition 6.1 (a), (b), (c), also at the edge a_1 = a_0(c) | correct | H |
| Proposition 6.2, compactness (new argument with Π⁰ closed and [S, Lemma 3.1]) and continuation | correct | H; N: bounds for z, A, P on 29 orbits (`t7.py`) |
| Lemma 6.3 | correct | H, all four ranges of s, c = 0 included; N: the minimum grows with a for all tested c (a up to 40) |
| Section 7, gluing and sign of P' | correct | H; N: difference quotients of P from a_0(c) up to a ≈ 15 (c = 0: 6; c = 0.01: 9) for 11 values of c are positive, smallest 4.000, close to 2+c+1/c at the end for c ≥ 0.05 (`t10.py`) |
| P ≈ (2+c+1/c)α in Section 1.3 | correct | H, N |
| Section 8: dλ/dμ, N, h(x) > 1, supercritical direction, μ ≤ π/2, damping | correct (F3, F4, F11, F12) | H, C, N (`t8.py`); own expansion P'(π/2+) = 2πB/(πB/2 − (1−c)²/5), B = 3(1−c)²/5 + c, agrees with the Newton solution to 5 digits and is ≥ 4 |
| Section 8: wording of the literature | careful: proved, quoted and not opened are separated, except F3, F10 | wording only |

### Statements of [S] that are used

| Statement | Valid for f_c? | What I looked for |
|---|---|---|
| [S, Lemma 2.2] | yes | no f in it; all cases of the order m of the zero re-derived |
| [S, Lemma 2.3] with the converse (Cooke) | yes | only f_c(0) = 0, f_c' > 0 and analyticity; f_c' → 0 at ±∞ does no harm, since g > 0 is needed only pointwise |
| [S, Lemma 2.4] | yes | same; almost-periodicity argument re-derived |
| [S, Lemma 3.1] and the sets Π^k | yes | only continuity of f and Lemma 2.3(a) |
| [S, Lemma 4.2], proof for V_ω | yes | independent of f; composition with ω = ατ is C¹ |
| [S, Lemmas 4.3, 4.4] | yes | only H ∈ C¹, centres C¹ in the parameter, block structure and mirror symmetry of A; a slope v̄ that depends on T is allowed; common edges with different E are fine |
| [S, Proposition 5.3] | yes | Φ instead of exp: superposition operator C¹, compactness, index; no use of a > 3 except through the lemma on (5.2) |
| [S, Proposition 5.4] | yes | compactness is replaced by the new argument; the "section" argument does not involve f |
| [S, Lemma 5.5] | replaced by Lemma 6.3 | – |
| [S, Proposition 6.1, Step 1] | yes | f_c^{-1} smooth on (−1, 1/c); L' > 0 and P' > 4 are not needed; see F6 |
| [S, Theorem 7.1] | yes | all three steps re-derived; only *strict* monotonicity of P is used, not P' ≥ 4; no convexity, no unboundedness, no α > 3 |
| [S, Section 8] | yes | P > 2π follows from P' > 0 and P → 2π; (8.2) replaced by (2.2); the argument at the Hopf points re-derived |

Two findings of the searches needed a second look. In `t4.py` two solutions with 1/T = 0.4113 and 0.1499 appeared at c = 0.5, μ = 15, which would contradict Theorem E. They are 3-fold and 15-fold covers of the k = 1 and k = 2 orbits (1.2339/3 and 2.2492/15) that were not resolved on the coarse grid. Checked directly in `t4c.py`: Newton's method started at these covers gives the same two values of 1/T on the coarse grid, and on finer grids the solutions are periodic with a third and a fifteenth of the period up to 10⁻¹¹. The repeated search with covers reduced (`t4b.py`) found no further orbit.

## 4. What I did not check

* Proposition 3.3 and Lemma 4.1 (the computations), the formulas of Sections 3.4–3.6, and the programs, apart from the interface named above. I did not run the programs of the author.
* Lemmas 4.2–4.5 and Section 5 were taken as given. I read these proofs once, following the steps by hand, and found only F15. I tested numerically (`t7.py`) the inequalities for λ, t_0, X_2 in Lemma 4.2, all parts of Lemma 4.3, (4.18), and that the defect is below η, but not the number 𝔢_* of Lemma 4.5(b). This does not replace the work of the other referees.
* The literature. I could not open any reference. Whether the quotations from [LR], [KS], [K], [LPRTT], [BR2], [BJ] are exact, and whether there is further literature on 0 < c < 1, is not checked. The page numbers in F14 are from memory.
* [S, Sections 4.3, 4.4, 5.1, 5.2, 5.5, 9], which the new text does not use.
* The numerical searches are not exhaustive: they use coarse grids, and for small c they missed the slow orbit at large μ because of its sharp profile. They support Theorem E but prove nothing.
