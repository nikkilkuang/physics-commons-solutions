# Final review 7: Section 7.6 "All three radii resonant" (Lemma 7.6, Proposition 7.7) of `solution_reviewed_v6.md`

**The reviewer is an AI agent with a fresh context, not a human referee.** Started 2026-12-31 08:08 UTC; end time at the bottom.
Line numbers ("l.") refer to the frozen file `reviews/solution_reviewed_v6.md` (at 08:50 UTC `solution/solution.md` was identical to it); "README" is `README.md` as I read it at 08:47 UTC. The working files were revised from 09:00 UTC on; see Section 8. Notation as in the manuscript: p = d−2, b_n = J_n or j_n, z_1 < z_2 < … the positive zeros of b_1. Scripts r1–r12 are in `reviews/scratch_final7/`.

## 1. Verdicts

* **(a) Lemma 7.6: PASS.** I re-derived every line and found no gap.
* **(b) Proposition 7.7: PASS WITH FIXES.** The statement is true as written, and I found no gap in the proof. The fixes are a disclosure that belongs next to the statement (F1), an addition that the summaries need (F3), and one wrong phrase that is not used (F5). F7 and F8 are clarifications.
* **(c) Summaries: PASS WITH FIXES** (F1–F4). Some sentences are stronger than the stated proposition (F1–F3), and the lists of open cases are incomplete (F2).

## 2. Findings, most serious first

### F1. λ = 1 is an exceptional value of Proposition 7.7 for every S ≥ z_2, and this is said nowhere
*Place:* l. 628–632 (statement, definition of Λ_4(S)), l. 606, 662–663; summaries l. 36, 724, 730; README l. 9, 57.

*What is wrong.* For λ = 1 the recurrences give (l+p)b_l + s b_l' = s b_{l−1} and l b_l − s b_l' = s b_{l+1}. So if n ≥ 2 and b_{n−1}(s) = 0, then s is n-resonant and ℓ_{n−2}(s) is the line Q = 0. This line is the same for all such s. Hence λ = 1 belongs to the set of Lemma 7.6 (with the orders n and l = n−2) as soon as [1/S, S] contains two zeros of b_{n−1}. This happens first for n = 2, that is for
S ≥ z_2 = 7.01559 (d = 2), S ≥ z_2 = 7.72525 (d = 3).
In words: for λ = 1 *all* balls with b_1(s) = 0 share the two zonal static fields 1 and ρ^{−(2+p)}Z_2. For S < z_2, λ = 1 is not in Λ_4(S) (r3; Arb, zeros listed in floating point).

*Why it matters.* The proposition stays true, because it only says that Λ_4(S) is finite. But λ = 1 is the classical case, and the text stresses that Λ(S) does *not* contain 1 (l. 29, README l. 8), so a reader will assume the same for Λ_4(S). For S ≥ z_2 the proposition says nothing about λ = 1, and there the sentences "a resonance does not provide a third domain" (l. 724) and "a resonance does not supply a third domain with a different radius" (README l. 9) are not proved. This is not a matter of better estimates in the same argument: r6 gives concentric balls with radii z_j + O(ε²), j = 1, 2, 3, for which the phases α and the numbers N_0 agree up to errors that tend to 0 with ε, and which have the same limit plane V = span(1, ρ^{−(2+p)}Z_2). So the static limits give no contradiction.
I do *not* claim that the conclusion is false for λ = 1. A short floating-point search for an exact pair near z_1, z_2 (d = 2, r9) found none; this proves nothing.
The stored check uses S = 7, just below both thresholds. With S = 8, l ≤ 4 the author's own program prints (n, l, λ) = (2, 0, 1.0) for d = 3.

*Proposed fix.* After Proposition 7.7 (or in remark (1)): "Λ_4(S) contains λ = 1 as soon as [1/S, S] contains two zeros of b_1 (S ≥ 7.0156 for d = 2, S ≥ 7.7253 for d = 3): for λ = 1 all balls with b_1(s) = 0 share the static fields 1 and ρ^{−(2+p)}Z_2, because (2+p)b_2 + s b_2' = s b_1 and b_0' = −b_1." Add a short parenthesis with the two thresholds in l. 36, 724, 730 and README l. 9, 57. See also O2 in Section 3.
(L. 55(ii) and the sentence on λ = 1 in l. 730 are right for S ≥ z_2 and slightly too weak for S < z_2, where 7.7 does apply to λ = 1.)

### F2. The lists of open cases omit the exceptional λ; some headlines omit the restriction on λ
*Place:* l. 662 (remark (1)), l. 730 (parenthesis), README l. 57; headlines l. 606, l. 724 (first clause), README l. 9 (last sentence).

*What is wrong.* If all three radii are close to resonant values, 7.7 leaves open: (i) three domains near one and the same resonant sphere; (ii) far fields without the symmetry; (iii) symmetric far fields, different resonant radii, λ ∈ Λ(S) ∪ Λ_4(S). The lists name only (i) and (ii). L. 731 adds λ ∈ Λ(S). So λ ∈ Λ_4(S) \ Λ(S) is missing, in particular λ = 1 (F1). The README sentence on "the finitely many exceptional λ" does not cover it either: it describes Λ(S), and for λ ∈ Λ_4(S) \ Λ(S) it would be wrong, because Theorem A(a) still applies if one radius is non-resonant.
L. 606, the first clause of l. 724 and the last sentence of README l. 9 state the result without the restriction on λ. L. 724 also omits "with a different radius". README l. 9 does not say that the finite set depends on the range of the radii.
L. 36 and l. 55(iii) are accurate.

*Why it matters.* Wording only, but these are the places where a reader looks for the exact scope.

*Proposed fix.*
* l. 662, 730, README l. 57: add "and, for symmetric far fields, different resonant radii at the finitely many λ ∈ Λ_4(S) (among them λ = 1 if S ≥ 7.0156 for d = 2, S ≥ 7.7253 for d = 3)".
* l. 606: "We show that, for all λ outside a finite set, a resonance does not help …".
* l. 724: "For λ outside a finite set (depending on S) a resonance does not provide a third domain with a different radius in the situation of [WY]: …".
* README l. 9: "… outside a further finite set that depends on the range of the radii …" and "So for these λ a resonance does not supply …".

### F3. "One and the same resonant sphere" includes the centres; the proposition states only the radii
*Place:* l. 662, 730; README l. 9, 57, against the statement in l. 628.

*What is wrong.* 7.7 says |s_j − s_*| < σ and allows "any centre". Three spheres with equal radii and different centres would satisfy it.

*Why it matters.* The summaries are true, but they are stronger than the stated proposition. The proof gives the missing part: Steps 1–5 show a_1 = a_2 = a_3 and do not use the assumption that the claim fails.

*Proposed fix.* Add to the conclusion of 7.7 "and the centres of the three spheres have mutual distances < σ". In l. 633 let the negation read "no resonant radius … or two centres have distance ≥ σ", and note after Step 5 that the second case is now excluded.

### F4. Table in 8.3: Proposition 7.7 says nothing about a resonance at a matched triple
*Place:* l. 710, last clause ("for symmetric far fields and almost all λ it is excluded by Proposition 7.7").

*What is wrong.* The row is about a resonance at a radius r_j of a *matched triple*. If such a triple has radii in [1/S, S], then λ ∈ Λ_3(S) ⊂ Λ(S), and exactly these λ are excluded in the hypothesis of 7.7. The clause is true only because for almost all λ there is no matched triple at all. Also, 7.7 concerns the case that all three radii are near resonant values, not one of them.

*Why it matters.* Wording only; no proof uses it, and the text says that these rows are counts, not theorems.

*Proposed fix.* Replace the clause by "at matched triples with r_3 < z_16 it does not occur (Proposition 5.1)".

### F5. "The Q-parts of the series converge uniformly for |x| ≥ T/2" is false for d = 2, l = 0
*Place:* l. 646. *What is wrong:* q_0 → log ρ only on bounded sets; q_0 tends to 0 at infinity while log ρ is unbounded. For l ≥ 1 and for d = 3 the claim is right. *Why it matters:* wording only; Steps 3 and 4 use the convergence only on T/2 < |x| < T. *Proposed fix:* write "for T/2 ≤ |x| ≤ T".

### F6. The check program does not see λ = 1 for d = 2
*Place:* `code/check_resonant_radii.py`, part (5), and l. 755.
*What is wrong:* the program looks only for sign changes. For d = 2, (n, l) = (2, 0), λ = 1 is a double zero without a sign change (r7: minimum 1.1e−16), so it is missed for every S. For d = 2 the case n = 0 is skipped (it matters for S ≥ z_2). The printed λ are midpoints of a grid, although three decimals are shown: for (0, 3), d = 3 it prints 91.366, the root is 89.340. The header still says "Proposition 7.6".
*Why it matters:* the proof does not use the program, and for S = 7, l ≤ 8 its list is complete (it agrees with r7). But with S = 7 the value λ = 1 of F1 cannot show up.
*Proposed fix:* refine the roots, detect local minima, include n = 0 for d = 2, and store a run with S = 8.

### F7. Which Λ(S) is meant in Proposition 7.7 if S ≤ 51?
*Place:* l. 628 together with l. 30 ("For S ≤ 51, (ii) can be omitted").
*What is wrong:* Step 6 ends with "they are a matched triple and λ ∈ Λ_3(S)", which is a contradiction only for the full set Λ(S) = Λ_1(S) ∪ Λ_3(S). With the reduced set of l. 30 one needs Proposition 5.1 and Theorem 4.1 at this point, and 7.7 would no longer be "proved analytically" (l. 52).
*Why it matters:* clarity only. *Proposed fix:* write "Λ(S) = Λ_1(S) ∪ Λ_3(S) (the full set, also for S ≤ 51)".

### F8. "Symmetric about the incident direction" depends on the origin
*Place:* l. 628, 630. *What is wrong:* a common translation by b multiplies the far field by e^{ikb·(e−θ)}. So three domains with a common axis parallel to e that does not pass through the origin have a far field that is not invariant. *Why it matters:* clarity only. Statement and l. 630 are correct as written, because "these rotations" fix the origin; they are only slightly narrower than necessary, and a reader may think of any axis parallel to e. *Proposed fix:* "… symmetric about the incident direction, possibly after a common translation of the three domains".

## 3. Optional improvements (not needed for correctness; my own arguments, not refereed)

**O1. The second part of Λ_4(S), the numbers m/d_m(s) with b_1(s) = 0, can be dropped.** In Step 5 let all W ∈ V be polynomials. Then W_0^* is a constant, and Step 3 gives N_0 ≤ C (d = 3), N_0 ≤ C|ℓ| (d = 2). Use (7.6) for N_1 with l = 1 if |cos α| ≥ 1/√2 and with l = 2 otherwise: this gives N_1 ≥ cε². So |P_l^{(1)}| ≤ C_l(ε^{l−2} + ε^{2l−2}|ℓ|) → 0 for l ≥ 3, and W_1^* has degree m ≤ 2. The case m = 1 is impossible as in the text. For m = 2 use s b_2' = s b_1 − d·b_2: at b_1(s_1) = 0 we get 2b_2 − λs b_2' = (2 + λd)b_2 ≠ 0. So m = 2 is impossible too.
Then Λ_4(S) is just the set of Lemma 7.6 with L = L_S, and the common centre (F3) follows for *every* λ > 0. For S = 7 this removes 11 values for each d, down to 1.043 (d = 2) and 1.058 (d = 3). Numerical test at these very λ, for d = 2 also at radii with α ≈ π/2, where N_1 is only of order ε²: r11.

**O2. λ = 1 can be saved for a slightly larger range.** Let λ = 1, b_1(s) = 0 and V = span(1, ρ^{−(2+p)}Z_2). The proof of Lemma 3.3 works with these two limit fields instead of E_0, E_1. The field 1 gives the form −∫κw, so the normalized limit κ_* lies in the span of the H_n with b_n(s) = 0. The second field gives Π_n(Z_2κ_*) = 0 whenever b_n(s) ≠ 0. If N is the largest order in κ_*, then Π_{N+2}(Z_2Π_Nκ_*) ≠ 0, hence b_{N+2}(s) = b_N(s) = 0 and, by the recurrence, b_{N+1}(s) = 0, which is impossible. So two domains near the same sphere of radius z_j coincide. Below the second zero of b_2 (8.4172 for d = 2, 9.0950 for d = 3) r3 finds no other coincidence at λ = 1, and only z_1, z_2 are available for three radii; so, given this computation, 7.7 extends to λ = 1 there. Three *different* zeros of b_1 (S ≥ 10.17 resp. 10.90) and the coincidences (n, n−2) with n ≥ 3 remain open.

## 4. Steps that I re-derived, and how

"By hand" means that I derived the step again and compared it with the text.

| step | how | result |
|---|---|---|
| (7.5), also at b_l(s) = 0 and for d = 2, l = 0 | by hand; r1 against the transmission conditions | correct (error 1e−41) |
| Lemma 7.6, d = 2, n = 0 | by hand: the quadratic in λ and its non-vanishing | correct |
| Lemma 7.6, d_n' < 0, σ_j, σ_j(ζ_m) = ζ_{m+j}, finitely many j | by hand (τ as a covering of the projective line); r1 for the formula of d_n' | correct |
| Lemma 7.6, functions R_i and R_i(0) | by hand; r1 with sympy, n ≤ 6, i ≤ 9 | correct, no exception |
| Lemma 7.6, g_j ≢ 0 for l ≥ 1; for l = 0, n ≥ 2; for l = 0, n = 1 | by hand; r1 for both closed forms and for the case n = 1 | correct (errors ≤ 3e−21) |
| Step 1: far field not 0, closures intersect, centres bounded | by hand; the symmetry is used for 2\|a_1\| ≤ C | correct |
| Step 2: principal axes, coefficient bounds, (7.6), (7.7), bounded extensions | by hand; r4 (balls), r8 (non-circular domains, d = 2) | correct, apart from F5 |
| Step 3: N_0 ≥ c or c/\|ℓ\|; N_0 ≤ Cε^{−M}, also for constant W_0^* | by hand; r4 | correct |
| Step 4: N_1 ≥ cε^{M+2}, growing orders ≤ L_S | by hand (parity of two consecutive orders); r4 | correct |
| Step 5: one singular point, on the axis; polynomial case | by hand | correct; see O1 |
| Step 6: two occurring orders, use of Lemma 7.6, N_1 ≥ cε, only orders 0 and 1, b_1(s_j) ≠ 0 | by hand | correct |
| Step 6: Lemma 3.3 used within its hypotheses | I re-read Lemma 3.3 and its proof. It allows μ_n(s) = 0 for n ≥ 2 and b_n(s) = 0 for n ≠ 1; (I_s) comes from λ ∉ Λ_1(S), which needs that s is compatible and b_1(s) ≠ 0 | correct |
| Step 7: Theorem A(a) with K = [s−η, s+η] ∩ [1/S, S] | by hand; the non-resonant radii form an open set | correct |
| Remark (1): two resonance multipoles for a non-symmetric far field | by hand; r8, part B | correct |
| Remark (2): two domains, only λ ∉ Λ_4(S) needed | by hand, Steps 1–6 for two domains | correct |

**Degenerate cases.**
* *N_1/N_0 → 0:* allowed and covered by Step 4. In r4 (d = 3, exact 0-resonance, ε = 1e−4) N_0 = 2.5e4 and N_1 = 3.4e−6. N_1/N_0 → ∞ cannot occur, because N_0 ≥ N_1 by definition.
* *Pure resonance fields; order 0 for d = 2:* Step 3 treats both, including constant W_0^*.
* *Radii that converge to each other; two equal and one different:* only the limits s_j matter. Equal limits are handled by Lemma 3.3 (Step 6) or Step 7.
* *b_n(s) = 0:* then ℓ_n(s) is the line spanned by (1, −s^{2n+p}) (for d = 2, n = 0: by (−log s, 1)), so s is not n-resonant. *b_1(s) = 0:* Steps 5 and 6. *b_0(s) = 0:* for λ = 1 such s is 1-resonant and is excluded in Step 6; otherwise it needs no special treatment.
* *Centres off the axis:* excluded by Steps 1 and 5.
* *λ = 1:* F1.

**Statement against proof.** The order of the quantifiers, S → Λ_4(S) → λ → σ → (δ, q_0) → (q, k, e), is what the proof by contradiction gives. "One resonant radius" is justified by Step 7. L. 630 agrees with the [WY] source: the text there says that the domains are symmetric about (d = 2), or rotationally invariant about (d = 3), the incident axis.

## 5. Numerical checks (own code; floating point unless stated)

| script | content | result |
|---|---|---|
| `author_check_rerun.txt`, `author_check_S8_L4.txt` | the author's program with `7 8` and with `8 4` | first run identical to the stored output (32 s); second run shows λ = 1 for d = 3 |
| r1 | formulas of Lemma 7.6 | all correct |
| r2 | first list of the λ of Lemma 7.6 (sign changes only) | superseded by r7 |
| r3 | λ = 1: all coincidences for S = 7, 7.7, 12, 20 (Arb enclosures; zeros listed in floating point) | only those of F1 (l = n−2); none for S = 7 (both d) and S = 7.7 (d = 3) |
| r4 | principal axes for balls near n-resonances, ε = 1e−2, 1e−4 | (7.6), (7.7) to 1e−60; N_0, N_1 and limits as in the proof |
| r5, r6 | λ = 1: common static fields at z_j; balls with radii z_j + O(ε²) | F1; relative far-field difference to the first ball at ε = 1e−4: 5e−7 and 1.4e−6 (d = 2), 1.3e−10 and 4.1e−10 (d = 3) |
| r7 | full set Λ_4(S) including double zeros | S = 7: 19 + 11 values (d = 2), 23 + 11 (d = 3); S = 8: λ = 1 appears for both d |
| r8 | d = 2, non-circular domains (n = 1, 2) and a split resonance without symmetry | (7.6), (7.7) hold up to truncation; remark (1) confirmed |
| r9 | λ = 1, d = 2: least-squares search for an exact pair near z_1, z_2 | none found (residual stagnates); inconclusive |
| r10 | abandoned attempt at a better starting guess for r9 | does not run to the end; nothing depends on it |
| r11 | O1 at the λ = m/d_m(z_1), m/d_m(z_2), m ≤ 13 | N_1/ε² bounded below; growing part of W_1 of order ≥ 3 tends to 0 |
| r12 | the author's new list for S = 8, l ≤ 8 (file of 09:01 UTC) against r7 | all 18 (d = 2) and 28 (d = 3) values agree |

## 6. Not checked

* Lemmas 3.4, 3.5, 5.2, 5.3, Theorem C, Theorem 4.1, Proposition 5.1 and its certificate: used as stated. Theorem B, Proposition 6.1, Section 8.2 and Proposition 8.1 are outside this review.
* The facts of Section 1.4 (Schauder estimates, (RN)), used as stated.
* Completeness of the list of zeros in r3 and of the lists in r7: these are floating-point enumerations.
* Whether two or three domains with the same far field exist at λ = 1 near different zeros of b_1.
* r8 tests non-circular domains only for d = 2.

## 7. Sources opened and housekeeping

I opened the frozen manuscript, `README.md`, `task.md`, `code/check_resonant_radii.py` with its stored output, lines of `code/INDEX.md`, and the [WY] TeX file `sources/src_2612.38270v2/x/single-plane-wave-II.tex` (the lines on the symmetry of the domains). I did not open earlier review reports, `log.md` or `plan.md`. A process listing at 08:47 UTC showed me part of a script of another review that was running (on the solutions of (3.7)); it has no relation to the findings above.
I changed no file outside `reviews/final_review_7.md` and `reviews/scratch_final7/`, except for one empty temporary file in `/tmp`, which I deleted again.

## 8. Status of the findings in the working copy at 09:02 UTC

`solution/solution.md`, `README.md` and the check program were revised while I was finishing; the changes address points of my interim report of 08:44. I looked only at the passages named above. This is not a review of the new version.

* **Resolved:** F1 (new remark (3); I checked its formula ℓ_l(s) = span(b_{l−1}(s), s^{2l+p}b_{l+1}(s)) for λ = 1 by hand), F3, F4, F5, F6 (r12), F7, F8.
* **F2, mostly resolved:** the lists of open cases are now complete. Three headlines still lack the restriction on λ: the introduction of 7.6 (now l. 623), the first clause of l. 742 (there also "with a different radius" is missing), and the last sentence of README l. 9.
* **New in this final report:** O1 and O2.

Finished: 2026-12-31 09:02 UTC.
