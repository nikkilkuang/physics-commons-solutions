# Referee report: Sections 4 and 5 of `extension.md` (slow orbits for large alpha, Proposition 5.1) and `check_tail_family.py`

Scope: (4.1)–(4.24), Lemmas 4.1–4.5, (5.1)–(5.27), Lemma 5.2, Steps 1–5, the conclusion for ϑ = 0 and ϑ = 1, and the program `check_tail_family.py`. From Section 3 only (3.1), (3.11), (3.12) were used. Own code is in `reviews/ext_A/`. SHA-256 of the files reviewed: `extension.md` f80f6c38…, `check_tail_family.py` e4d94b3f….

## 1. Verdict

**Yes. Proposition 5.1, with Lemmas 4.1–4.5, is proved by the text together with the program.** I found no error and no gap in the argument. Every finding below concerns wording, missing documentation, or an optional simplification; none changes a formula or a number.

Basis for this verdict:

* I re-derived every step by hand. All inequalities point in the right direction, the cases z ≤ 2a and z > 2a, g₁ < 0, X₂ < 0, c = 0 and c = 1 are covered, and nothing is circular. (4.5) is a hypothesis of "good orbit"; Lemma 4.5(b) improves it to a strict inequality, which is a normal bootstrap.
* I compared the program with the text formula by formula. It evaluates what the text defines or errs on the safe side.
* I verified Lemma 4.1 a second time with my own interval code: no Arb, no function of the author, different step numbers, and no use of the monotonicity of Φ, 𝔽, ℓ in c except in the boxes that contain c = 0. All ▸ conditions hold in all eight windows (5507 boxes).
* About 2000 computed orbits, and the exact worst case over all data of the linear problem, violate none of the inequalities.

Tightest places (exact value / bound obtained by the program):

| condition | exact | program |
|---|---|---|
| (5.24) < 1, window III, c = 0.32 | 0.872 | 0.958 |
| (4.23) < 0.03, window I, c near 0 | 0.0191 | 0.0216 |
| (5.27) > 0, window I, c near 0 | 0.360 | 0.320 |
| (5.5) q_a < 1, window I, c near 0 | 0.788 | 0.909 |

These are real but not alarming margins.

## 2. Findings

None of the findings breaks the proof.

| # | Place | Finding | Severity |
|---|---|---|---|
| F1 | 4.3, "Rounding" | List of replaced numbers is incomplete | unclear wording |
| F2 | Lemma 4.1 | The statement is about the exact numbers, the program verifies the rounded ones | unclear wording |
| F3 | 4.3 / Lemma 4.1 | The text does not say how the integrals are bounded or how boxes with c = 0 are treated | missing documentation |
| F4 | Step 4, Step 5, list before (5.27) | The case P − a < z + a is not mentioned | harmless case, half a sentence |
| F5 | (4.19)–(4.21), (5.12), (5.13), (5.20) | Conventions for c = 0 are implicit | unclear wording |
| F6 | 4.3 | "numbers that depend only on c and a₀" is not accurate | cosmetic |
| F7 | Sections 4–6 | Notation collisions | cosmetic |
| F8 | Windows VII/VIII, (5.16), (5.17) | The split at a = 5.8 and the number θ are not needed | optional simplification |

**F1. Incomplete list in "Rounding".** The program also replaces these numbers by bounds, and the list does not name them: Φ(y₀) (lower bound `F0`); b, β, δ(t), W₊(t), ℛ(t), r, 1/m, Φ(ρ−a₀), Φ(ρ−2a₀), x₁, κ₀, χ, κ and the factor 1+δ_z p²/(4c) (upper bounds). I checked each one. Φ(y₀) is used only as a lower bound of F(a), in (5.9), (5.16) and (5.27); all the others enter monotonically in the safe direction. *Suggestion:* add "and the numbers computed from them; Φ(y₀) is replaced by a lower bound".

**F2. What Lemma 4.1 asserts.** As worded, the lemma says that the ▸ inequalities hold for the exact numbers. The program proves them for the rounded numbers, and that is what the proofs need. Two of the conditions do not pass from the rounded to the exact numbers: the alternative g₁ ≤ 0 in (4.19), because the program knows only a lower bound of g₁, and θ > 0 in (5.17), because it knows only an upper bound of θ. This is not a gap, since the proofs of Lemma 4.4 and Step 4 work with the rounded numbers. The exact statements also hold numerically: g₁ ≤ −0.185 wherever X₂ < 0.05, and θ ≥ 0.218. In addition ρ, d₀, v₀ and N are chosen, so the statement is existential. *Suggestion:* "For every c there are numbers ρ, d₀, v₀, N and bounds in the sense of 'Rounding' for which all inequalities marked ▸ are true."

**F3. Evaluation is not described in the text.** Section 3 has such a paragraph (3.6); Section 4 does not, and a reader has to extract the following from comments in the code. All of it is correct:

* (4.21), (4.23), (5.5) are upper sums with 300 steps. They use that the first entry of the maximum in B is largest at the left end of a step and the second at the right end, that h̄ and W₊ increase and δ decreases, and the primitive −ℓ(e^{−pt}) in (4.23).
* Boxes that contain c = 0: the last term of (4.11) is dropped (it is ≥ 0); ℛ is replaced by p/(4(1−δ)) ≥ δ when 2δ < 1; the program requires 2ς₀ ≤ 1−c, δ_z = 0, x₁ = 1, and that D is used only for arguments ≥ 0.
* If a comparison is undecided for a box, the less favourable branch is taken, e.g. in (4.9) and for x₁.

**F4. The case P − a < z + a.** The list before (5.27) splits [−a, P−a] as if P−a ≥ z+a. This is not proved and not mentioned. It does no harm. By g₁ > −a₀ we have P−a > 2a. If P−a < z+a, the integral simply stops earlier inside [2a, z+a]; the bound there is for ∫G|ξ|, or the integrand is ≥ 0 on [2a, 2a+v₀]. The same remark applies to ∫_{z+a}^{P−a} in Step 5. Numerically P−2a−z ≥ 0 for all my orbits, with equality at c = 1, so the boundary case does occur. *Suggestion:* "If P−a < z+a, the last item is absent and the one before it is shorter."

**F5. Conventions for c = 0.**

* D(v) = v/c is undefined for c = 0, v < 0. (4.19) excludes this in Lemma 4.4, but for (5.20) and (5.22) one also needs v₅ ≥ 0. The program enforces it, and v₅ ≈ 10.5 at c = 0. The text should say that −X₂−D(v₅) < 0 includes v₅ ≥ 0 if c = 0.
* The factor 1+δ_z p²/(4c) has the form 1+0/0 at c = 0 and should be defined as 1.

**F6.** θ depends on a₁, and m, H_*, … depend on the chosen ρ and d₀. "Depend only on c, the window and the chosen ρ, d₀" would be accurate.

**F7. Notation.** θ in (5.17) and ϑ ∈ {0,1} appear in the same formula (5.16). w is a number in (4.24) and a variable in the proof of Lemma 4.3(c). x₁ is a number in (5.18) and an orbit in Section 6. d(t), d₀, D, 𝔡(a), δ(t), δ′, δ_z are easy to confuse.

**F8. Windows VII and VIII can be merged.** With the single window 0.9 ≤ c ≤ 1, a₀ = 4.8, a₁ = ∞, and without (5.17) (κ₀ = 1/m, χ = 1), all conditions still hold:

| check of the merged window | min of (5.27) | max of (5.24) |
|---|---|---|
| exact numbers, 101 values of c | 0.246 | 0.736 |
| my interval code, 1000 boxes, all verified | 0.217 | 0.760 |
| the author's `chain(c0, c1, 4.8, None)`, 100 boxes, no failure | 0.090 | 0.862 |

So (5.17), the special values of κ₀ and χ, the paragraph "Window VII" in Step 4 and the only finite a₁ could be deleted. This would also remove half of F2. It is optional; the present version is correct.

## 3. What was checked, and how

Abbreviations: **H** re-derived by hand; **CA** computer algebra (`sym.py`); **N** tested numerically on computed orbits or by direct evaluation; **R** verified with my own interval arithmetic (`myrig.py`); **P** program line compared with the formula.

| Item | Checks | Remarks |
|---|---|---|
| (4.1)–(4.4), ∂_c f_c < 0, monotonicity of Φ, 𝔽, ℓ in c | H, CA, P | `Functions.enclose` uses exactly these facts, with arguments in the admissible range |
| (4.5), (4.6), meaning of a good orbit | H, N | |
| Windows cover (3.1) | H, P | common end points included; same doubles and same η as in `certify_family.py` |
| (4.7)–(4.12), (4.14) | H, P, N, R | see "Program against text" below |
| (4.13) | H, CA, P, R | the second alternative is used only for c > 0 |
| "Rounding" | H | each number separately; F1, F2 |
| Lemma 4.1 | P, R | all ▸ conditions, all eight windows |
| Lemma 4.2, (4.15)–(4.17) | H, CA, N | 40-digit arithmetic, 9 values of c per window, a up to a₀+60; also X₂′ ≥ (4.16), A₀′ ≥ 2−c+𝔡, g₁′ ≥ 𝔡, and the formula for y²𝔡 |
| Lemma 4.3 (a)–(f), (4.18) | H, N | (c) Chebyshev inequality used in the right direction |
| (4.19), Lemma 4.4, (4.20) | H, N, P | |
| (4.21)–(4.24) | H, P, N, R | |
| Lemma 4.5 (a)–(d) | H, N | (b) by CA as well |
| (5.1)–(5.3) | H, N | (5.2), (5.3) checked for ξ = ∂x/∂a |
| (5.4), Lemma 5.2(a) | H, N, P | |
| (5.5), (5.6) | H, CA, N, P, R | pointwise bound G(a−t)/F(a) ≤ ℛ(t) tested |
| (5.7), (5.8) | H, N, P, R | z ≤ 2a−d₀ tested |
| (5.9) | H, N, P, R | |
| Step 1, (5.10) | H, N, worst case | exchange of the order of integration re-derived |
| Step 2, (5.11) | H, N, worst case | |
| Step 3, (5.12)–(5.15) | H, N, worst case, P, R | part z > 2a: see below |
| Step 4, (5.16), (5.17) | H, CA, N, worst case, P, R | |
| Step 5, (5.18)–(5.23) | H, N, worst case for 𝒥 and for ξ on [−3a,−2a], P, R | includes the growth argument F(a)·(5.23) ≤ γ₃F̂, tested up to a = 40 |
| (5.24), (5.25), "then N₂ ≤ N" | H, N, P, R | slope of Ψ₁ ≤ Ψ₀(1) also tested for N far above the fixed point, where β > 1 |
| (5.26), sign of ξ on [2a, 2a+v₀] | H, N, P, R | |
| (5.27), each item of the list | H, N, worst case, P, R | |

**Program against text.**

* Point comparison: for each of the 1096 boxes of the author's run I evaluated the text's numbers at three values of c (3288 points). All 25 recorded numbers lie on the safe side.
* Convergence: with boxes of width 10⁻¹⁰ and 6000 steps the program's numbers converge to mine (relative difference below 0.5 %). The one exception is q_a at c = 0 (1.8 %), which is the deliberate over-estimate for boxes containing c = 0 (F3). It is also the limit for c → 0+: ℛ(t) is discontinuous at c = 0, and q_a jumps from 0.775 to 0.788. Both values are valid bounds, so this is harmless.
* Soundness of the code: every ▸ condition of the text has a `need`, except the second one in (5.26), which is tested in the loop that chooses v₀. NaN and unbounded balls propagate through `arb.min`/`arb.max` and make comparisons False, so a failure cannot be hidden. Failed boxes are bisected and reported. The covering of the windows and of (3.1) is checked at the end.
* My interval code is not vacuous: with a₀ lowered to 3.7 in window III, or to 3.2 in window I, it reports failures.

**Orbits.** Own integrator (6th order, periods reproducible to about 10⁻¹¹ for moderate a; P = 4a at c = 1).

* 345 + 1660 orbits in all windows, a up to 40 (up to 9 or 16 for small c), plus 12 orbits with c ≤ 0.1 and a far above a₀. No inequality is violated.
* For Steps 1–4: the true ξ = ∂x/∂a, and random and constant data on [−2a,−a], for ϑ = 0 and 1.
* Worst case: because the estimates are linear in ξ on [−2a,−a], I computed the exact maximum over all data with sup|ξ| ≤ N for 132 orbits. It stays below β, n_a, n_b, 𝒥. The smallest possible value of ∫Gξ/F(a) is ≥ 1.26, while (5.27) gives ≥ 0.36.
* For c ≤ 1 my orbits all have z ≤ 2a, so the branch z > 2a never occurs in them. I tested it with c slightly above 1 at a = a₀, where z > 2a. The estimates hold there too; only t₀(a) ≤ a fails, which is where c ≤ 1 is used, and the bound χ where the condition θ > 0 itself fails.

**False alarms in my own tests**, recorded for completeness: an apparent violation of Step 4 at c = 0, a = 9 came from a finite-difference step that was too large (P′ ≈ 8100), and one of Lemma 4.3(f) at c = 0.01, a = 40 from an under-resolved grid. Both disappear with finer steps.

**The author's tests**, run only after I had formed my opinion: `check_algebra.py`, `recompute_tail.py` and `compare_tail.py` give the results stated in Section 9. `plant_tail.py` I stopped after 6 of 14 planted errors; all six were found.

## 4. Not checked

* Section 3 and `certify_family.py`. That the curve reaches a good orbit, (3.12) and Corollary 3.4, is taken as given.
* Sections 6 to 8, the derivation in Section 6 that Proposition 5.1 applies to P′(a) (I only confirmed that (5.2) is the correct equation for ∂x/∂a), and the claims on novelty and literature.
* `solution.md`, apart from the definitions.
* The correctness of Arb/python-flint beyond simple tests of min, max, union and comparisons.
* My interval code assumes that numpy's exp and log are accurate to well within the 18 ulp by which every operation is widened. It is an independent confirmation, not a formally certified proof.
* The orbit tests are floating-point evidence at finitely many (a, c). For a → ∞ I rely on the monotonicity arguments, which I checked by hand.
