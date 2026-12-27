# Referee report A (round 1): the projected solver near the Kerr slice

**Document:** `/workspace/reviews/solution_as_reviewed_round1.md` (read-only snapshot, 782 lines). All line numbers refer to it.
**Step examined:** the projected solver of the vacuum constraints near a fixed Kerr slice on the annulus {r_a <= r <= r_b}, modulo the two-dimensional kernel, with control of the dependence on the base data (Sections 2.1-2.4, Lemma 2.2 with Appendix B, Sections 4.1-4.5, Appendix A, Section 6.4).
**Source:** Chruściel-Delay, gr-qc/0301073v2, cited as "CD"; page numbers are those of the extracted pages.

## 1. Verdict in brief

**PASS AFTER MINOR FIXES.** I looked for a fatal or major gap in this step and did not find one. There are nine findings: five MINOR, four TYPO. None of them breaks the theorem.

- The most substantive one is F1. The *first* proof of Proposition 4.2 uses the Hölder part of the source with "s = t = 1". The argument given in the source does not cover that case.
- The *second* proof (Appendix A) does not use that part of the source. Together with Section 6.4 it is a complete proof of the step, up to one-line clarifications.

"CORRECT" below means that I re-derived the statement myself, or compared it with the source, and found it right. Scripts named in the tables are my own, in `/workspace/reviews/scratch_a/` (Section 5).

## 2. Items checked

### 2.1 Section 2, Lemma 2.2, Appendix B, Section 3

| # | Location | What I did | Verdict |
|---|---|---|---|
| 1 | §2.1, (2.1)-(2.3), l. 59-72 | By hand: tr P = -2√g tr K, \|P\|², H = √g ρ, M_j = -½√g J_j. Numerically for random non-vacuum data (`a1_green`) | CORRECT |
| 2 | §2.2, (2.4)-(2.6), l. 76-82 | By hand: identity for D, 2NK = -(dβ⊗η+η⊗dβ), tr K = 0, smoothness at the axis. Constraints vanish to 1e-15 at 3 points (`a3_kid`) | CORRECT |
| 3 | §2.3, (2.7)-(2.9), l. 91-101 | By hand; then numerically with an explicit E^{ij} for random non-vacuum data and random (N,Y,h,p): residual <= 4e-15 | CORRECT |
| 4 | §2.3, KIDs and signs, (2.10), l. 103-107 | By hand (∂_t g = -𝒟, ∂_t P = 𝒜). P_0^* e_1 = P_0^* e_2 = 0 to 1e-12; the opposite sign of Y fails at order one (`a3_kid`) | CORRECT |
| 5 | (2.11), Lemma 2.1, p = -ma, l. 109-120 | By hand, including P^r_φ = -D²(1-z²)∂_rβ/(2Σ²) and its limit | CORRECT |
| 6 | Lemma 2.2 (i)-(iii), l. 124-140 | By hand. (2.12) recomputed at 4 points to 12 digits (`a4_weyl`). Independent count: formal power-series solutions of P_0^*(Y,N)=0 on the slice at 3 points have 1-jet spaces of dimension 10, 4, 2, 2 at orders 2, 3, 4, 5; at orders 4 and 5 the singular values show a gap of more than 10 orders of magnitude (`a3_kid`, `a3b_digits`). Hypotheses also hold for the second use, l. 555 | CORRECT |
| 7 | Appendix B, l. 724-741 | By hand: gauge choice for ∇_nξ, wave equation for h, h_ij = 0, (∇_n h)_ij = 0 from 𝒜 = 0, remaining components, uniqueness | CORRECT, except one sentence that is UNCLEAR (F9) |
| 8 | §3: x, φ = x², ψ = e^{-1/x}, set 𝒞, tubes, l. 147-164 | By hand: 𝒯_1 ⊂ [1.8026, 1.8047], 𝒯_2 < 21, Δ(r_a) = 0.0016 > 0, r_a < 2 (so the ergoregion is met) | CORRECT |

### 2.2 Section 4.1: the quotation

| # | Location | What I did | Verdict |
|---|---|---|---|
| 9 | CD Theorem 5.9, l. 176-186 | Token-by-token comparison with the TeX source (`a10_quote`) and reading of p. 25 | CORRECT, word for word; only typesetting differs |
| 10 | CD Corollary 5.11, l. 188-191 | Same, p. 27 | CORRECT, word for word |
| 11 | CD Proposition 5.10, paraphrase, l. 193-197 | Compared with pp. 26-27 | CORRECT as a paraphrase. The printed text gives no relation between s and t; see F1 |
| 12 | Definitions quoted from CD (2.2), (2.4), (2.9), (A.1), p. 58; CD Prop. 3.3 | Compared; CD (2.4) checked to be the adjoint of CD (2.2) (`a1_green`) | CORRECT |
| 13 | Sign of the weight, l. 199-202 | CD Theorem 3.9 (p. 14) has Φψ²ΦP^* and ψ^{-2}; Theorem 5.9 has e^{-2s/x} and e^{2s/x}. So ψ = e^{-s/x}. With e^{+s/x} the Kerr KIDs would not lie in the weighted space and 𝒦_0 would be 0 | CORRECT: the document is right and the sentence before CD Theorem 5.9 is a slip |
| 14 | Standing assumptions of the source | Read CD Sections 2, 3, 5, Appendices A, B, G | GAP (F2): some are not mentioned; all hold except one, which is not established for s = t (F1) |

### 2.3 Section 4.2: the table H1-H16

Every theorem, page and equation number in the table is right. The hypotheses:

| Row | What I checked | Verdict |
|---|---|---|
| H1 | Compact, two boundary spheres. CD itself applies the theorem to the annulus Γ(1,4) (pp. 36-37), so a disconnected boundary is intended; the boundary estimates are local | CORRECT |
| H2 | n = 3, k_0 = 2 | CORRECT |
| H3 | Kerr slice is vacuum; no cosmological constant in CD (2.1) | CORRECT |
| H4, H5 | CD Def. 5.3 (p. 22) with g_M = g_*: the difference is 0, g_* is smooth up to r = r_a because r_a > r_+ | CORRECT |
| H6, H7, H8 | Ric, ∇∇x, K_*, ∇K_* bounded on the closed annulus, multiplied by positive powers of x | CORRECT |
| H9, H10 | Norm comparisons C⁵×C⁶ and C³×C² on 𝒞 | CORRECT |
| H11, H12 | The hypotheses as printed hold (compact support). The *use* made of the conclusion with s = t = 1 is not covered by the source's argument | GAP (F1) |
| H13 | See Lemma 4.1 below | CORRECT |
| H14 | CD Cor. 2.4, Lemma B.1, pp. 61-62, Def. 4.1 b), Lemma 4.3 say what is claimed | CORRECT as far as it goes; GAP: assumptions missing (F2) |
| H15 | No hypothesis on N²-\|Y\|² anywhere in CD Theorems 3.6, 3.9, 5.9; only the Riemannian metric, K and P^* enter. Meeting the ergoregion is harmless | CORRECT |
| H16 | CD Prop. G.1 (pp. 77-78) gives existence and ‖δx‖ <= C‖δf‖, but neither uniqueness nor continuity | CORRECT |

### 2.4 Sections 4.3-4.5 and the use in Section 6

| # | Location | What I did | Verdict |
|---|---|---|---|
| 15 | Lemma 4.1, l. 228-237 | By hand: pairing and sign of Y, bootstrap for H¹_loc × H²_loc kernel elements, cut-off argument for e_a in the closure space | CORRECT |
| 16 | (4.1), l. 241-243 | By hand from CD (5.11) | CORRECT |
| 17 | (O1)-(O3), l. 245-251 | Compared with pp. 19, 26, 37, 57 | CORRECT. On p. 57 the source uses continuity without proof |
| 18 | Prop. 4.2, statement, l. 255-261 | Norms: item 2 is C² by C³; item 3 is C⁶ to C²; item 4 loses 6 derivatives. All consistent with both proofs | CORRECT |
| 19 | Prop. 4.2, first proof, l. 263-278 | By hand: (4.2), continuity argument, moving projection π_b | GAP (F1, F3, F4); each has a one-line repair |
| 20 | Prop. 4.2, second proof, l. 280-281, 694-701 | See Appendix A below | CORRECT |
| 21 | Lemma 4.3, l. 285-293 | By hand, including that √g' of the *corrected* metric appears and ĝ only needs to be positive | CORRECT |
| 22 | Is w(b) defined on the data of Section 6? l. 463-481 | b_{ε,ξ} is smooth on the closed annulus, O(√ε) in C⁶ uniformly in ξ (n, V_1, V_2 are fixed), and supp Ψ(b) ⊂ 𝒞 | CORRECT |

### 2.5 Appendix A

| # | Location | What I did | Verdict |
|---|---|---|---|
| 23 | A.1, (A.1), density, kernel, l. 598-609 | By hand; first row of (A.1) also numerically | CORRECT, except one identification that is UNCLEAR (F6) |
| 24 | Lemma A.1 (a), l. 613, 619-620 | By hand; used for (N, j=0) and (∇N, j=2) | CORRECT |
| 25 | Lemma A.1 (b), (A.2), l. 614, 622-626 | By hand; (A.2) numerically to 1e-15 | CORRECT |
| 26 | Lemma A.1 (c), (A.3), l. 615, 628-630 | By hand; (A.3) numerically to 1e-15 | CORRECT |
| 27 | Lemma A.2, Step 1, l. 634-637 | By hand; all powers of x and the absorption of the x_0⁴ terms | CORRECT |
| 28 | Lemma A.2, Steps 2-3, (A.4), l. 639-644 | By hand: commutator, interpolation, Rellich, limit in 𝒦_0^⊥. Supporting numerics: Galerkin eigenvalues of L_0 (Section 5) | CORRECT |
| 29 | (A.5), l. 648-650 | By hand: 1/x∘κ_p - 1/x(p) and all its derivatives | CORRECT |
| 30 | Covering, l. 651-652 | By hand | GAP (F5) |
| 31 | (A.6), l. 652-653 | By hand; correct once the covering is available | CORRECT |
| 32 | (A.7) and mapping properties, l. 655-658 | By hand; remainders divided by φ(p) stay bounded for x(p) = 0.5, 0.3, 0.1, 0.05 (`a2b_scaling_posdef`) | CORRECT |
| 33 | Lemma A.3, range, injectivity, weak solution, l. 662-665 | By hand | CORRECT |
| 34 | (A.8), (A.9), uniform Gårding inequality, l. 667-671 | By hand; the coupling of ∂N̂ and ∂Ŷ has the harmless factor φ(p) | CORRECT |
| 35 | Difference quotients and Sobolev indices, (A.10), l. 671-673 | By hand: ∂^γ f̂ ∈ H^{-1}×H^{-2} for \|γ\| <= 4 exactly when f̂ ∈ H³×H², giving H⁵×H⁶ | CORRECT |
| 36 | Surjectivity onto 𝒵, l. 674-675 | By hand | CORRECT |
| 37 | Lemma A.4: homogeneity of Ψ, (A.11), l. 683-688 | By hand; (A.11) numerically at an off-centre chart point, 3 seeds, 5 settings, relative error <= 2.3e-15 | CORRECT |
| 38 | Lemma A.4: algebra property, C⁴ in b, ℓ² summation, derivatives in b, l. 689-692 | By hand; the sentence on F_b also (its coefficients contain Ric(g_b), ∇K_b, in C⁴ for b ∈ C⁶) | CORRECT |
| 39 | Contraction, bound, Lipschitz estimate, l. 694-699 | By hand; constants depend only on b_*, Ω, x, 𝒞 because the operator is fixed | CORRECT |
| 40 | (A.12), l. 699-701 | By hand; both rows give ψφ^{-\|α\|-1/2}; ψφ^{-5/2} <= 21.1 | CORRECT |
| 41 | A.5, (A.13) and structure, l. 705-711 | By hand; affine/quadratic structure confirmed numerically (`a9_structure`) | CORRECT |
| 42 | A.5, bootstrap, l. 713-714 | By hand: starts at C^{3,1/2}×C^{4,1/2}, so the equation holds classically; at level l the J row is in C^{l+2,1/2} and the ρ row in C^{l+1,1/2}, exactly what is needed to gain one derivative; ellipticity uniform because the symbol of T_p is block triangular and injective uniformly in p | CORRECT. The source's warning (pp. 14-15, 18) that the bootstrap fails in Sobolev spaces does not apply: the base data are smooth and the start is a Hölder space |
| 43 | A.5, (A.14), extension by 0, smallness, l. 714-717 | By hand: smallness is used only in C⁴ and H⁵×H⁶, once; (A.14) gives a C^∞ extension by 0; b ∈ C^{m+6} is more than enough | CORRECT |
| 44 | A.6, l. 719-722 | Compared with what is used | GAP (F8): list incomplete |

### 2.6 Section 6.4

| # | Location | What I did | Verdict |
|---|---|---|---|
| 45 | (6.6), smoothness into 𝒳, l. 505-508 | By hand: G = ψ^{-2}Ψ(b_{τ,ξ}) + F(b_{τ,ξ}, τ²y), with G = ∂_τG = 0 at τ = 0 | CORRECT |
| 46 | Linearization (6.7), l. 509-511 | By hand: second-order Taylor coefficient; the mixed term V_1V_2 vanishes (disjoint supports) | CORRECT |
| 47 | (6.8), l. 511-512 | By hand, factor 16π and sign; input P(DΦ_*[χu']) = (-1, 0) recomputed as a bulk integral: -1.0000000000 and -5e-18 (`a5_charge`) | CORRECT |
| 48 | Isomorphism, implicit function theorem, l. 513-515 | By hand: block triangular, det[q_1 q_2] = -(e_1+e_2) ≠ 0, L_0: 𝒴 → 𝒵 | CORRECT |
| 49 | Regularity of the solution, l. 515-516, 717 | By hand | UNCLEAR as written (F7); correct once clarified |

## 3. Findings

### F1. "s = t = 1" is not covered by the source's argument. MINOR
**Location:** §4.2, l. 206; rows H11, H12, l. 221-222; used in the first proof of Prop. 4.2, l. 263-264.

**What is wrong.** The document uses CD Corollary 5.11 for the solution of CD Theorem 5.9 with ψ = e^{-1/x}, and with the same exponent for the Hölder weight.
- The source obtains Hölder regularity from its estimate (5.13), which is (B.4). Write ω for the weight of the Hölder space in which the potentials (Y,N) are estimated. Then (B.4) needs (Y,N) in L² with weight ωφ^{-n/2} = ωx^{-3}. To reach the claimed space for the correction, ω must be ψ²e^{t/x}.
- Theorem 5.9 only gives (Y,N) in L²_ψ. The inclusion requires x^{-3}e^{t/x} <= C e^{s/x}, that is, t < s. For s = t it fails by the factor x^{-3} (`a13_weights`).
- The source avoids this by changing the weight in the theorem. See the remark before (5.13) on p. 26 and, in the parallel Proposition 5.7, "(with s = t+n)" on p. 25. But then the weight in the projection changes too: (4.1) would hold with x⁶e^{-2/x} in place of ψ² = e^{-2/x}.
- The document's own (A.14) shows the same loss: it gives |δK| <= C x^{-1}e^{-1/x}, not x²e^{-1/x}.

In fairness, the printed text of the source gives no relation between s and t, so the document follows the letter of the statement. What is missing is the proof.

**Why it matters.** It is a real gap in the *first* proof. It does not affect the theorem. Only "smooth, and flat at ∂Ω" is used, and A.5 proves exactly that without the source. The quoted conclusion may well be true for s = t: in my toy computation the correction decays like ψ² times a power of x, much faster than claimed (`a12_decay`).

**Repair.** Take s = 1 and t = 1/2 in l. 206. With this choice all weight conditions of CD Prop. 3.16 hold; more generally t in [1/2, 1) works, while for t < 1/2 the source's condition (3.25) fails. Alternatively, delete the reference to CD Corollary 5.11 in the first proof and cite Section A.5 for smoothness and flatness.

### F2. Standing assumptions of the source are not listed. MINOR (completeness)
**Location:** §4.2, especially row H14, l. 224.

**What is missing.** The table claims to list the hypotheses, but does not name:
- CD (A.2), p. 58 (required up to order k+4 in CD Theorem 3.6), and (B.1)-(B.3), pp. 60-61;
- for the Hölder part, CD (3.15)-(3.18), (3.20), (3.25) and the weighted elliptic regularity condition, Definition 3.12, pp. 15-17.

**Why it matters.** Exposition only, with one exception: Definition 3.12 is exactly the condition that is not established for s = t (F1). I checked that the others hold for φ = x², ψ = e^{-1/x} and the smooth Kerr data.

**Repair.** One more row in the table, with t = 1/2.

### F3. The constant in (4.2) ignores the norm of the projection. MINOR
**Location:** l. 270-273.

**What is wrong.** C_2 is the Lipschitz constant of DF_b, but (4.2) needs that of Df_b = π_b DF_b. The projection π_b is orthogonal in L²_ψ(g_b), not in H³×H², so its norm there can exceed 1. With R_1 = min{R, 1/(2C_1C_2)} the factor 1/(2C_1) in (4.2) does not follow.

**Why it matters.** A constant only; the first proof is otherwise unaffected.

**Repair.** Let C_2 be the Lipschitz constant of π_bDF_b, or put sup_b ‖π_b‖ into R_1. It is finite and uniform near b_*.

### F4. The solution of CD Theorem 5.9 is not shown to lie in the uniqueness ball. MINOR
**Location:** l. 267, 273-274.

**What is missing.** (4.2) gives uniqueness and the bound for y(b) only if ‖y(b)‖ <= R_1. The quoted theorem only says "close to zero". Without the bound, y(b) is not shown to be the solution to which the estimate and the continuity argument apply.

**Why it matters.** Item 2 and item 3 of Prop. 4.2 in the first proof rest on it. The second proof does not.

**Repair.** Cite the bound ‖δx‖ <= C‖δf‖ of CD Proposition G.1 (p. 78), or run the contraction directly in 𝒴_b.

### F5. The covering claim is justified only within a single chart. MINOR
**Location:** l. 651-652.

**What is wrong.** The balls κ_p(B_ρ) are defined in "a chart around p". Suppose the 1/8-balls of q and p_j meet, but are taken in different charts whose transition map has distortion L. Then q is only known to be within (1+L)/8 of p_j, in units of λφ. This is less than 1/2 only if L < 3. So a maximal disjoint family need not have covering 1/2-balls. The reason given ("φ changes by a bounded factor close to 1") does not address this.

**Why it matters.** (A.6) is used in Lemma A.3 and Lemma A.4. The defect is technical and disappears with a suitable choice of charts.

**Repair.** Choose the maximal family separately in each of the finitely many charts, or fix charts with L <= 2.

### F6. Covectors and vectors are identified without saying so. TYPO
**Location:** l. 598-609; used at l. 604 (T_0^*T_0), 679 and 694-695 (π on 𝒳). First stated at l. 705.

**What is missing.** The first component of Ψ is a covector field, while 𝒦_0 and y consist of vector fields. T_0^*, π and 𝒳 = 𝒦_0 ⊕ 𝒵 need the identification by g_*.

**Repair.** One sentence in A.1.

### F7. In Section 6.4, Section A.5 must be applied to εy(τ), not to y(τ). TYPO
**Location:** l. 515-516 and l. 717.

**What is unclear.** A.5 needs a *small* element of H⁵×H⁶. The y(τ) of Section 6.4 is only bounded, and y_0 = -L_0^{-1}ψ^{-2}Θ(1,1) may be very large. The correction is w = ψ²ΦT_0(εy(τ)), and εy(τ) is small, so the argument does apply.

**Repair.** Say this in l. 717.

### F8. The list of textbook facts is incomplete. TYPO
**Location:** l. 719-722.

**What is missing.** Existence, uniqueness and domain of dependence for linear wave equations (Appendix B), and the interpolation inequality between C^k norms (l. 497-498). The list does include Brouwer's theorem, which is also used outside Appendix A.

**Repair.** Add them.

### F9. Patching of local Killing fields. TYPO
**Location:** l. 730.

**What is unclear.** "By the uniqueness part, local extensions agree on overlaps" holds on those components of the overlap that meet U. For a general spacelike U that is not acausal, two domains of dependence may also overlap away from U.

**Why it matters.** It does not affect the document. Lemma 2.2 is applied twice: to the slice t_BL = 0 (Lemma 4.1) and to the graph t = ηf with small η (Lemma 8.1, l. 555). Both are level sets of time functions, t and t-ηf, hence acausal, and no patching is needed. Only the general statement of Lemma B.1 needs it.

**Repair.** Take the local neighbourhoods inside a tubular neighbourhood of U.

## 4. Points I expected to fail, and why they do not

- **Uniformity in the base data.** In Appendix A the linear operator is fixed at b_*. Only F depends on b, and Lemma A.4 controls it in C⁴.
- **Loss of regularity.** The source warns that smallness may depend on the number of derivatives (Remark 3.15). In A.5 smallness is needed only for uniform ellipticity, which is a C⁰ condition on the coefficients.
- **Hidden third kernel element.** Excluded by Lemma 2.2, by the independent jet count, and consistent with the eigenvalue computation below.
- **Size of ψ^{-2} on 𝒞.** x can be as small as 0.0005 there, so ψ^{-2} is about e^{4000}. This is a finite constant. It makes ε_0 extremely small, but the theorem makes no claim about its size.

## 5. Numerical evidence

| Script | What it tests | Result |
|---|---|---|
| `a1_green` | (2.3), (2.7)-(2.9), (A.1) first row, CD (2.4) as adjoint of CD (2.2), (A.2), (A.3); random non-vacuum data | residuals <= 4e-15 |
| `a2b_scaling_posdef` (cleaner rerun of `a2_scaling`) | (A.11) and the remainders in (A.7) | relative error <= 2.3e-15; remainders/φ(p) bounded |
| `a3_kid`, `a3b_digits` | constraints, kernel elements, independent KID count | dimension 2 |
| `a4_weyl` | (2.12) | 12 digits |
| `a5_charge` | Lemma 6.1 as a bulk integral | (-1.0000000000, -5e-18) |
| `a8_chunk`, `a8b_control` | smallest eigenvalues of L_0 on the actual annulus, by azimuthal number m, cut off at small x | see below |
| `a9_structure` | orders and structure claimed in A.5 | confirmed to 1e-15 |
| `a10_quote` | quotation of CD Theorem 5.9 and Corollary 5.11 | only formatting differences |
| `a11_toy_solver`, `a12_decay` | the whole projected iteration in a toy case | see below |
| `a13_weights` | weight conditions of the source for several t | F1 |
| `author_copy/` | the author's check_kerr, check_appendix, check_kid, check_flux, as they were early in my review | every line printed True |

**Eigenvalues.**
- For m = 0, two eigenvalues tend to 0 as the cut-off moves from x = 0.09 to 0.06 (2.9e-10 to 1.9e-13, and 3.4e-9 to 1.3e-10). The third stays near 6e-8.
- For m = 1 the smallest is 4.25e-9 and 4.06e-9 at the two cut-offs, on converged meshes. For m = 2 and 3 it is 5.5e-7 and 2.5e-6.
- As a control, for a = 0 an additional zero appears at m = 1, as it must (a Schwarzschild rotation).
- This agrees with a kernel of dimension exactly 2 and with Lemma A.2. Galerkin values are upper bounds, so this is evidence and not a proof.

**Toy run.** Spherically symmetric, K = 0, Schwarzschild base, one-dimensional kernel, mass changed from 1 to 1-ε, for ε = 0.01, 0.005, 0.0025.
- The iteration with the *fixed* operator L_0 converges geometrically, with a factor proportional to ε (about 0.003 at ε = 0.01).
- The result satisfies R = cψ²N_0 as a differential equation, not only in the weak form. The relative error in the weighted L² norm is 3.5e-6 and 9.7e-8 on two meshes, for all three ε.
- The remaining charge is -0.009992, -0.004998, -0.002500, that is, -ε + O(ε²), as Section 6 predicts.
- Early versions of this run failed. The causes were in my own discretization (an under-resolved defining function, rounding at a cut-off too close to the boundary, and wrong end conditions), not in the method.

The files `a6*`, `a7*`, `a11_debug*`, `a11_d2*` and `a2_warn` are superseded or diagnostic versions and should not be cited.

## 6. What I did not check

- Section 5 (the waves and formula (1)) and the numbers e_1, e_2; I used only (5.1), (5.18), (5.19) as input. The flux proof of Lemma 6.1; I checked only its value. Sections 7-10.
- Morrey's book. I relied on the standard Douglis-Nirenberg interior estimates as known facts.
- The full proofs of CD Theorem 3.6 and CD Proposition G.1. I read them and checked their hypotheses, but did not re-derive them. Appendix A does not use them.
- Quantitative values of δ, R or ε_0. The eigenvalue computation covers |m| <= 3 and low angular degree only, with a cut-off. The toy run tests neither K ≠ 0, nor a two-dimensional kernel, nor non-radial data.
- The live file `/workspace/solution/solution.md` and the current state of `/workspace/solution/verify/`. Both were changed by someone else during my review, so this report concerns the snapshot only. I did not read the other reports in `/workspace/reviews/`.
- The file `solution_as_reviewed_round2.md`, which appeared while I was working. I have not opened it, so I do not know whether it already addresses any of the findings.

Working rules: some eigenvalue runs took longer than the requested minute (up to about two and a half minutes), with never more than two processes at a time.

## 7. Final verdict

**PASS AFTER MINOR FIXES.** Appendix A gives a complete and correct construction of the projected solver, with constants uniform in the base data, a Lipschitz bound, and smoothness up to and across the boundary. Section 6.4 uses it correctly. The first proof of Proposition 4.2, which relies on the published theorem, needs F1, F3 and F4 repaired; each repair takes one or two lines, and the theorem does not depend on that proof.
