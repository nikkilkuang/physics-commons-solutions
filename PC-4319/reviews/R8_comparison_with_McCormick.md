Wed Dec 30 16:37:05 UTC 2026 (report finished; review started Wed Dec 30 15:43:41 UTC 2026)

# Review R8: comparison of `solution_v9.md` with S. McCormick, arXiv:2612.13691v1 ([McC])

Text under review: `reviews/solution_v9.md` (610 lines). Line numbers "l. n" refer to it.
I read both texts completely before looking at anything else. Of the other files in the run folder I opened only, at the very end, the LaTeX sources of arXiv:2610.34555 and arXiv:2303.07361, to check two sentences in l. 504. I did not open `log.md`, `plan.md`, `README.md`, `status.json`, other reviews or the programs in `solution/code/`.

## 1. Verdicts

- **A (credit).** All numbers are right, and every cited statement contains what is credited to it. The credit is not complete: two steps of Section 10, which is declared to have "no counterpart in [McC]", do have one, about ten smaller counterparts are not named although l. 5 promises "all", and attributions that [McC] gives to third parties are not passed on. Nothing about [McC] is badly misdescribed.
- **B (deviations).** I found 27 places where the proof deviates from [McC]. The text justifies all of them. Two deviations (other cut-off radius, other weight exponent) are correct but are neither declared nor explained.
- **C (hidden dependence).** None found: no step uses something that is proved only in [McC], no step needs axial symmetry, and all constants that must be uniform in m and s are uniform.
- **D (dropped precautions).** The text drops seven precautions of [McC] (|ν| < 1/20, r_1 = m^(2/5), the reflections, normal coordinates, the divergence-free first-order term, the parity argument, the change of gauge by an isomorphism). None of them is needed in the new setting.

No FATAL and no MAJOR finding; 7 MINOR (Findings 1–7) and 2 TYPO (Findings 8, 9). The theorem is not affected by any of them.

## 2. Findings

**Finding 1 (MINOR, credit), l. 385, l. 491, l. 498.**
"(This section has no counterpart in [McC], whose solutions have an axial Killing field.)" and the table row "| Section 10 | – | new |".
This is not exact. Two steps of Section 10 have a counterpart in [McC]:

- *Lemma 10.1, first half (l. 393–395).* [McC, proof of Corollary 5.2] has the same computation: S is totally geodesic, R = 6, the Gauss equation gives Ric(n,n) = 3 - K, and the quadratic form is the integral of |∇ψ|² + (K - 3)ψ², positive for K > 3 ("strictly stable"). The function f = K(N) restricted to S solves Δ_S f = (K_S - 3) f, so it is a Jacobi function of S, and "f = 0 on S" says that a strictly stable S has no Jacobi functions. The hypothesis K_S > 3 is the stability criterion of [McC].
- *(10.3) (l. 403).* [McC, (33)], in the proof of Proposition 5.19, shows by the same comparison of curve lengths that distances between horizons, divided by D, converge to Euclidean distances.

The conclusion (no Killing field, finite isometry group), the second half of Lemma 10.1, (10.2), (10.4) and the rest are new.
*Repair:* replace l. 385 by "The result has no counterpart in [McC]. The quadratic form in Lemma 10.1 is the stability form of [McC, proof of Corollary 5.2], and (10.3) is the analogue of [McC, (33)]." Change row l. 491 accordingly.

**Finding 2 (MINOR, credit), l. 5 and table l. 471–491.**
"'cf. [McC, …]' names it at each statement, and Section 12 lists all counterparts and what is new here."
"All" is not true. These counterparts are not named anywhere:

| In the text | In [McC] |
|---|---|
| static triple, (1.1) (l. 11) | (3) and Definition 2.1 (regular static initial data set) |
| Theorem 1.2, parts 1, 2, 5 | Theorem A, Theorem 5.1 (i)–(iii) |
| 2.2, the models S⁴ and X_S (l. 58–65) | Sections 4.1 and 5.3 |
| (3.2) and (4.1) (l. 93, l. 138) | (10) and (11); (4.1) is (11) with the curvature written out |
| self-adjointness at a Ricci-flat metric (l. 115) | proof of Proposition 5.11 (the argument of Lemma 3.4 for the functional ∫R(g) V dμ_g at the Ricci-flat metric g_in) |
| regularity of modes at the horizon (l. 170–172) | Lemma 4.3 (only its formula (13) is named) |
| 5.1: scale D, positions R = sD, fixed compact interval I (l. 207); "d/ds(s - s^-2) ≥ 1" (l. 375) | Section 5.1, z_a = Dζ_a and D = (m/K)^(1/3); the set Z in Section 5.2; Lemma 5.3 (Hess ≤ -diag μ, used in the same way in Section 5.7) |
| (5.1) and "the same τ-period 8πm for all s" (l. 209, l. 220, l. 328) | (22): the surface gravities, not the masses, are fixed, so that the function spaces do not depend on the positions (also end of Section 2.3 and proof of Proposition 5.13) |
| Proposition 6.1, Step 1 (l. 289) | Lemma A.2 with condition (BG), and (28) |
| Proposition 8.2 (l. 345) contains the value of γ | Lemma 5.16 and Remark 5.17, besides Proposition 5.15 |
| Lemma 10.1 and (10.3) | see Finding 1 |

The most important ones are (22), which is an idea of the method and not a formality, and Section 5.1.
*Repair:* add these rows, or write "the main counterparts" in l. 5.

**Finding 3 (MINOR, credit), l. 500 together with l. 495.**
"That small black holes at the vertices of a regular polygon should give further solutions is said, without proof, in [McC, Remark 5.18]."
The remark says more: equal masses, a polygon "of the appropriate size", centred at the centre of de Sitter space, "with the axial symmetry used here replaced by a dihedral symmetry". So the reduction by a finite symmetry group and the single size parameter, listed as new in l. 495, are suggested there for polygons. New are the proof, condition (A2), and the Platonic solids.
*Repair:* quote the remark completely.

**Finding 4 (MINOR, credit), l. 92, l. 125, l. 167–185, l. 496.**
[McC] attributes several ingredients to others, and the text takes over the ingredients without the attributions. DeTurck, Ebin, Besse, Regge–Wheeler and Zerilli do not occur in the text.

- l. 92, the gauge term: [McC, Section 3.2] credits DeTurck's trick and the slice condition of Ebin.
- (4.3), l. 167: [McC, Section 4.2] credits Regge–Wheeler and Zerilli. The odd modes, called "new" in l. 481–482, are also part of that classical decomposition; [McC] says so and discards them by symmetry. They are new only relative to the proof in [McC].
- l. 496, "the background kernel without excluding Killing fields by symmetry" is listed as new. [McC, Introduction and Section 4.1] says that the rigidity of the round S⁴ is known (Besse, *Einstein Manifolds*, Chapter 12), where no axial symmetry is assumed. New is only the short argument for div k = 0.

*Repair:* one sentence with these four attributions, and "new relative to the proof in [McC]" in l. 481–482 and l. 493.

**Finding 5 (MINOR, undeclared deviation), l. 45, l. 207, l. 483, l. 484.**
"ν := -1/10" and "r_1 = m^{1/2}". [McC] has ν in (-1/20, 0), with the remark that |ν| < 1/20 is needed for Proposition 5.15, and r_1 = m^(2/5), with the remark that this exponent makes the errors smaller than the leading term. The present ν violates the restriction of [McC], and the text does not mention either difference. A reader who compares the two proofs must suspect an error here. There is none (see row 5 of the table in Section 3).
*Repair:* add to l. 207: "In [McC] r_1 = m^{2/5} and |ν| < 1/20. With r_1 = m^{1/2} the terms J_3 and ∫⟨Zu, η_aT_a⟩ are O(m^{5/3-|ν|}), so |ν| ≤ 1/6 is enough."

**Finding 6 (MINOR), l. 497 (also l. 489).**
"the approximate solution is explicit […], so no Green tensor is needed, and no parity argument enters the error estimates".
The sentence presents the absence of a parity argument as a consequence of the explicit metric. It is not. The terms that [McC] removes by parity contribute at most O(1)·m r_1^-2·r_1³ = m r_1 = O(m^(7/5)) (the quadratic term e^(2)) and m² r_1^-4·m r_1^-2·r_1³ = O(m^(9/5)) (the term e_in). Both are within the error O(m^(7/5)) of [McC, Proposition 5.15], so the parity argument can be omitted there as well.
*Repair:* "so no Green tensor is needed. A parity argument is not needed either: the terms concerned are bounded directly."

**Finding 7 (MINOR), l. 3, l. 11, l. 31.**
"All n+1 horizons are nondegenerate." The word is not defined in the text. In [McC, Definition 2.1] it includes that V²dτ² + g extends smoothly across the horizon. The proof gives this (Lemma 3.2: g is a smooth *regular* metric), but the theorem does not say it.
*Repair:* in part 2 of the theorem: "the metric N²dτ² + h extends smoothly across S_c (τ of period 2π) and across S_a (τ of period 8πm), that is, all horizons are nondegenerate in the sense of [McC, Definition 2.1]".

**Finding 8 (TYPO), l. 185.** "(4.6) is the case I=G=0 of the equations in [McC, Appendix C]". Add "with M = 1, Λ = 0"; Appendix C is for all M and Λ.

**Finding 9 (TYPO), l. 203, l. 483.** "there it is built from Green tensors". [McC] does not use this term in the printed text. Add "(the tensors Θ_a of [McC, Lemma 5.5])", so that the reader finds them.

### Check of every citation (question A1)

I recomputed all theorem and equation numbers from the LaTeX source with my own counter (`numbering.py`). They agree with the plain text of the PDF.

| Line | Cited | Number | Content |
|---|---|---|---|
| 51 | Sections 2.2, 3.1, 3.2, 5.2 | right | right for 2.1, 2.3, 2.4; for 2.2 see Finding 2 |
| 92 | (8) | right | same operator |
| 97 | Lemma 3.2 | right | same symbol, same proof |
| 105 | Proposition 3.3 | right | same statement and proof |
| 109 | Lemma 3.4 | right | same functional; the text gives the operator Z explicitly |
| 117 | Proposition 3.7(b), Lemma A.1 | right | background; (c), (d) of A.1 cover the glued metric |
| 125 | "O(2)-symmetric tensors" | – | right (convention of Section 3.1; the proofs of Lemma 5.9 and Lemmas A.3–A.6 do not use it) |
| 127 | Lemma A.5(b) | right | right |
| 131 | Lemma 5.9 | right | right (with A.5(a), named in the table) |
| 135 | Proposition 4.1 | right | right (removed point: A.7, named in the table) |
| 148, 160 | Proposition 5.10(a), (b) | right | right |
| 152 | Lemmas A.6, A.8 | right | right |
| 185 | (12)–(14), Appendix C | right | right; compared term by term with (36)–(38), (40); Finding 8 |
| 187 | Lemma 4.4, Propositions 4.5–4.7, 5.10(b) | right | right; the constants c_1, c_2 and the formula for b are the same |
| 203 | Section 5.2 | right | right; Finding 9 |
| 271 | (26), (27) | right | right |
| 285, 315, 320 | Proposition 5.11, Lemma 5.12, Proposition 5.13 | right | right |
| 340, 345 | Lemma 5.14, Proposition 5.15 | right | right; for 345 add Lemma 5.16 |
| 373 | Section 5.7, Corollary 5.2 | right | right (Corollary 5.2 for the curvatures in part 5) |
| 385 | "no counterpart" | – | not exact, Finding 1 |
| 427, 467, 514 | Appendix C | right | right (Christoffel symbols, all M and Λ) |
| 460 | Appendix A | right | right |
| 469 | version, O(2), holes on the axis | – | right |
| 471–490 | table | all right | contents right; gaps in Finding 2 |
| 489 | O(m^(2/5)), J_1, J_2, J_3 | right | right ((31) and the table after it) |
| 500 | Remark 5.18 | right | incomplete, Finding 3 |

Consistency test of the main formula: for two equal holes the formula of [McC, Remark 5.17] and Proposition 8.2 agree. With σ = 1/4 and ζ = 4^(-1/3) s both give 16πD(s - s^-2).

## 3. Deviations from [McC] (question B)

"Hand" means that I redid the computation or the argument myself, step by step, without a program. Programs are in `reviews/scratch_R8/`.

| No. | Deviation | Decision | How checked |
|---|---|---|---|
| 1 | Finite group G with (A1), (A2) instead of O(2) | justified | hand; polygons and solids satisfy (A1), (A2) |
| 2 | Only de Sitter background, equal masses, n ≥ 3 | restriction, no gap | reading |
| 3 | "Static triple" instead of Definition 2.1 | justified by (2.2) and Lemma 3.2; see Finding 7 | hand |
| 4 | Norm: coordinate distance, cap 1 instead of δ, balls of radius c_0 w with c_0 ≤ 1/16, parallel transport | justified in Step 1 of Proposition 6.1 | hand; e.g. dist(5/4, 1) = 0.19 and dist(3/2, 2) = 0.28 exceed 2c_0 ≤ 0.125 |
| 5 | ν = -1/10 (McC: abs. value < 1/20) and r_1 = m^(1/2) (McC: m^(2/5)) | correct, but not declared (Finding 5) | all exponents recomputed: J_3 and Z-term 5/3 - \|ν\| = 1.567; J_2: 3/2 + \|ν\|/6; J_1: 3/2, 11/6 and 2 (log); all ≥ 3/2, needed is > 4/3. The conditions m/r_1 → 0 and r_1/D → 0 hold |
| 6 | Global isotropic coordinates instead of normal coordinates of g_ext | justified. A linear term l_1 z\|dz\|² of the spatial metric appears that [McC] avoids; by Lemma 8.1 it exerts no force | Lemma 8.1 for all 28 affine monomials, error 3e-13 (`lemma81n.py`); J_1 below |
| 7 | First-order term ĥ in isotropic form, not divergence free | harmless: only DEin is applied to it, never L_fl | hand |
| 8 | (5.1)–(5.3): matched constants A, B, μ, μ_±, period 8πm for all s | justified | hand, and as assertions in `glued.py` |
| 9 | Explicit outer metric instead of Green tensors; Lemmas 5.1, 5.2 | justified | the two formulas for Ein+3g by brute force, symbolically for arbitrary u, P (`conformal_brute.py`); formula for F and one-centre identity by hand; suprema by sampling at random points: 5.1(a),(b) and 5.2(b),(c),(d) for 3, 5, 6, 12 holes, m = 1e-9, 1e-12, 1e-15, s = 1/2, 1, 2 (`errbounds.py`); 5.1(c) for 3, 6, 20 holes, m = 1e-10, 1e-13 (`lem51c.py`); first derivatives of E for 3 and 6 holes, s = 1/2, 2 (`derivE.py`). All bounded, no growth as m → 0. In `errbounds.log` the values for 5.1(a) at m = 1e-15 are larger because of rounding; with 60 digits they are not (`lem51a_mp.py`) |
| 10 | div k = 0 on de Sitter space with a point removed, without a symmetry that excludes Killing fields | justified: Lie_ω g = 0, and then ∫\|ω\|² = -(1/2)∫⟨k, Lie_ω g⟩ = 0 | hand; numerically, all solutions of L_0 k = 0 of type l ≤ 3, even and odd, that are regular at the horizon grow at least like 1/\|x\| at x = 0 (`kerneldS.py`) |
| 11 | tr k = 0 by Bochner's formula instead of the spectrum of S⁴ | justified | hand |
| 12 | Limit set Q not on a line | justified; Lemma 4.1 and Proposition 4.2 do not see the position | hand |
| 13 | 1-forms on Schwarzschild: explicit fundamental solution, all directions v; rotations excluded by growth | justified | hand; numerically for l ≤ 3 only dφ_v grows more slowly than r, rotations grow exactly like r (`kernel1form.py`) |
| 14 | Mode equations for all Y, derived from Gauss, Codazzi, Riccati | justified | (4.5)–(4.7) by brute force for nine harmonics with l ≤ 3, orders 0 to 3 (`modes.py`); (A.2)–(A.5) for one set of non-axisymmetric test functions N, u, ρ of (r, θ, φ) at one point with 40 digits, (A.7) for three harmonics (`appA.py`); (A.6) by hand |
| 15 | Odd modes, l = 1 and l ≥ 2 | justified | hand; numerically no odd solution decays, l ≤ 4 (`kernelS.py`) |
| 16 | Even modes l = 0, 1, ≥ 2 on Schwarzschild | as in [McC]; the constant for l = 0 is computed directly instead of from the mass derivative of log κ | eliminations with sympy (`elim.py`); numerically exactly one regular decaying solution, for l = 1, rate r^-2, l ≤ 4 |
| 17 | Kernel in Case C is three-dimensional, reduced by (A2); the n orthogonality integrals are equal | justified | hand |
| 18 | One number λ, invariant tensor Θ, index 0 - 1 + 1 | justified | hand |
| 19 | Lemma 3.4 with P = L - Z/2 | same as [McC, Lemma A.1(d)], since (L + L*)/2 = L - Z/2 | hand |
| 20 | No isomorphism ξ ↦ div(Lie_ξ g) and no infinitesimal rigidity | justified: the text works with the kernel of L itself | hand |
| 21 | Lemma 7.1 by scaling | justified | hand |
| 22 | Continuity of λ in s: diffeomorphisms F_s, comparison of fixed points in the norm of s | justified, more detailed than [McC] | hand |
| 23 | Lemma 8.1 for any direction p | justified | as row 6 |
| 24 | Proposition 8.2: expansion about g_in instead of flat space, no parity argument | justified | hand; J_1 with the cut-offs of the text for the regular 3-, 4-, 7-gon, tetrahedron, cube, icosahedron, dodecahedron, m = 1e-9, 1e-11, 1e-13, s = 1/2, 1, 2: the deviation from -16πB M_* γ/A is at most 0.17 m^(3/2) and decreases relative to m^(3/2) (`glued.py`). J_2 and J_3 by hand only |
| 25 | One parameter and the intermediate value theorem | justified: continuity on all of I, signs -7/2 and +7/4 | hand |
| 26 | Part 5: max N → 1, Gauss curvatures | justified | hand |
| 27 | Section 10: transverse Killing fields, rescaled limit, finite isometry group, spacetime Killing fields | justified | hand, every formula; see Finding 1 for the credit |

### Question C, details

- *Uniformity.* I followed the constants through (5.6), Lemmas 5.1 and 5.2, Step 1 (bounded geometry of the rescaled balls), Step 2, the contradiction argument (sequences m_j → 0 and arbitrary s_j in I), Lemma 7.1, the radius C_1ε_m and the bounds for J_1 to J_3. All are uniform in s in [1/2, 2] and in m < m_0. In the continuity proof the neighbourhood of s_0 depends on m, which is allowed, and C_2 does not. c_* is independent of a, m and s.
- *Axial symmetry.* The places where [McC] uses it are: exclusion of ∂_φ (Lemma 3.5), absence of odd modes, one translation per hole, Θ_a and γ_a along the axis, parity. In the text they are replaced by rows 10, 13, 15, 17, Lemma 5.1(b) (by (A2)) and row 24.
- *Results proved only in [McC].* None is used. Every "cf." is accompanied by a proof.

### Question D, details

- |ν| < 1/20 and r_1 = m^(2/5): replaced by values that satisfy the conditions of the present estimates (row 5).
- Reflections in O(2): used in [McC] to make ξ ↦ div(Lie_ξ g_0) injective and to exclude the odd modes. The text never inverts this operator (row 20) and treats the odd modes (row 15).
- Normal coordinates of g_ext ("the only term of degree one is γ_a x³"): not needed, because Lemma 8.1 gives zero for the spatial linear term (row 6).
- Shift of the isotropic radius by m_a/2 (ĥ divergence free): needed in [McC] for the construction of Θ_a (Lemma 5.5), which does not occur here.
- Parity: see Finding 6.
- Isomorphism of the gauge operator (Proposition 3.7(a)): not needed (row 20).
- Kept: -1 < ν < 0, the exact surface gravities at all horizons (periods 2π and 8πm), m/r_1 → 0, r_1/D → 0, a compact parameter set away from collisions, smallness of g - g̃ independent of g̃.

## 4. What I did not check

- I could not render the PDF (no tool available). I used the plain text and the LaTeX source.
- The proof of [McC] as a whole, in particular the parts not used here (Schwarzschild–de Sitter background, Theorem B, Propositions 5.19 and 5.20).
- J_2, J_3, the constant of Proposition 6.1 and the nonlinear solution: by hand only, not numerically.
- Bounds for derivatives of E of order 2 and higher (only orders 0 and 1 were sampled).
- Section 11: none of the scripts and none of the numbers, including those attributed to reviews R6 and R7.
- The textbook facts of Section 12 in their primary sources. I also did not open Besse's book: that the rigidity of S⁴ is found there is taken from [McC], and that no symmetry is assumed there is from memory (Finding 4).
- Of the other sources only two sentences of l. 504: the condition d³ = 2mℓ² for equal masses in arXiv:2610.34555 and the equation for central configurations in arXiv:2303.07361 are quoted correctly. I did not check the statements about arXiv:2612.44998 and arXiv:2612.32747, nor whether other papers contain parts of the argument.
- All numerical tests are in floating point without error bounds. My first version of `kernelS.py` had a programming error (terms of order zero were lost); I noticed it from impossible growth rates and corrected it. The results above are from the corrected version.
