# Second referee report on part G (Theorem G: part 1 (b), part 3, the fixes, G.5, summary texts)

Started Wed Dec 30 19:01 UTC 2026 (time stamps from `date -u`; end time at the bottom). Fresh reader, no previous knowledge of the project.

**Reviewed** (unchanged during the review; line numbers refer to these versions):
`scratch/draft_G/G_families.md` (md5 e3a386b2…, "the draft"), `scratch/draft_G/thmG_families.py` (md5 9aad7078…), `scratch/edits/apply_G2.py` (md5 c0e55aa4…), and the orientation sentences in `C_rigidity.md` (md5 5e68cbd2…, line 16) and `D_zero_dipole_nogo.md` (md5 03f72239…, line 6).
**Read for it:** parts C, D, F, section 0, 99_reproduce, `README.md`, `README_codes.md`, `status.json`, `review_G_1.md`, and the diff against `scratch/before_G_fixes/G_families.md`.
**Own scripts and all outputs:** `scratch/referee_G2/`: `own/` (my code; it imports nothing of the authors), `their/` (copies of the authors' scripts, with outputs), `sim/` (a private copy of the documents on which I ran `apply_G2.py`).

## 1. Verdicts

| item | verdict |
|---|---|
| Fixes for the 13 old issues | **correct after minor fixes.** All 13 are worked in correctly. The orientation that is now fixed in D.1 has a consequence for the table in F.5 that is not stated there (issue 4). |
| Part 1 (b), proof G.2 Step 5 | **correct.** The proof is complete. Issues 6 and 7 ask for half-sentences only. |
| Part 3, proof G.4 | **correct.** The branch is constructed, the arithmetic is right, all cases are covered. Issues 8, 9 are wording; 5, 14, 15 are improvements. |
| G.5 | **correct after minor fixes.** All 90 entries of the new table are confirmed to five decimals with independent code. Issues 3, 5, 13. |
| Summary sentences | **correct after minor fixes** as far as `apply_G2.py` changes them (issues 2, 10, 11). **But one sentence that it leaves unchanged claims more than is proved as soon as part 3 belongs to Theorem G (issue 1, `00_header.md`, line 19).** |

No error in the mathematics of the draft. One [must fix], in the summary.

## 2. Issues

1. **[must fix] `00_header.md`, line 19 (row λ≠0, column "locally AdS5"); not touched by `apply_G2.py`.**
   The text says: with only U(1)² symmetry the conjecture is true if the near-horizon geometry is homogeneous (…) "or one of the inhomogeneous ones of Theorem G, assuming (R2)". After the extension this includes the magnetic family of part 3. For that family nothing is proved about locally AdS5 ends: Theorem F, part 2, needs *all* modes to be gauge modes, and N₀ has the even modes (n,ℓ)=(2,8) and (28,174). The draft itself says this correctly (lines 24 and 203).
   The sentence was inexact before, too: it omits "all but countably many members" and the C³ hypothesis of Theorem F, part 2.
   *Suggestion:* "With only U(1)² symmetry, assuming (R2): true if the near-horizon geometry is homogeneous, for all but countably many values of 𝓑²/|Λ| (Corollary F1 (III)); for |λ|=1, and for |λ|<4 outside a countable set, also for all but countably many members of the families of Theorem G, part 2, if the conformal metric ϱ²g is of class C³. Otherwise open."
   The same distinction is missing in four other places:
   * `00_header.md`, line 43, "What is not settled", (1): for locally AdS5 ends Theorem G excludes only families of part 2.
   * `README.md`, line 20, "in these two cases": add "and for the magnetic family of Theorem G, part 3".
   * `F_global_rings.md`, line 331, F.7 (c): "families to which Theorem G applies" (for locally AdS5 ends: part 2 only).
   * `status.json`, second entry of `open_issues`, "in the same two cases": as for the README.

2. **[minor] `apply_G2.py`, line 16 (new bullet in section 0): two conditions are missing.** "so that locally AdS5 ends are excluded, too (assuming (R2))" should read "so that for all but countably many members locally AdS5 ends are excluded, too (assuming (R2) and a conformal metric ϱ²g of class C³)". The C³ condition was issue 1 of the first report. The theorem has it now, the summary does not.

3. **[minor] G.5, line 222: the ranges are those over the 48 nodes, not over the S².** Some extreme values are attained at the poles, which are not nodes. The true ranges are: s=0.02: Γ∈[0.3232,0.3262], |k|²/Γ∈[0.980,1.008]; s=0.05: Γ∈[0.3218,0.3293], |k|²/Γ∈[0.951,1.021]. First table: 0.1981 → 0.1980 (σ=+1, s=0.04) and 0.3095 → 0.3096 (σ=−1, s=0.10). Correct the numbers or write "at the nodes".

4. **[minor] F.5, lines 215–218 of `F_global_rings.md`: the sign of the magnetic field is not stated, and it is opposite to the one used in G.5.** Since D.1 now fixes the orientation, the rows "with dipole, λ=1, T=−0.4" and "λ=1/2, T=+0.4" are those with c<0 (equivalently: c>0 and −λ). For λ≠0 this matters. The 5D residual cannot show it, because F∧F=0. My values for c>0 in the orientation of D.1:

   | T | λ | odd | even |
   |---|---|---|---|
   | −0.4 | −1 (= rows "λ=1" of F.5) | 1.0286, 1.9390, 2.9131, 4.1009, 5.0127 | 1.1306, 1.9889, 2.9910, 3.9783, 5.0274 |
   | −0.4 | +1 | 0.9567, 2.0852, 2.9805, 4.1009, 5.0127 | 0.9682, 2.0617, 2.9910, 4.1070, 5.0254 |
   | +0.4 | −1/2 (= rows "λ=1/2" of F.5) | 1.0737, 1.8948, 2.9915, 4.0660, 4.9976 | 1.0873, 1.9352, 3.0119, 3.9194, 4.9794 |
   | +0.4 | +1/2 | 0.8299, 1.8948, 2.9915, 4.0978, 4.9976 | 0.9864, 2.0365, 3.0152, 4.0296, 5.0270 |

   *Fix:* one sentence in F.5: "in these rows c<0 in the orientation of D.1". The conclusions of F.5 are not affected.

5. **[minor] G.4, line 186, and G.5, line 236: the family has a second reflection, and with it the example for Z⁻ is misleading.**
   𝓡₂: (x,φ,z)↦(−x,φ,z) with 𝗌=−1 (the second reflection of F.4) is a reflection of all N_s, for every λ. The hypothesis of part 1 (b) holds for it, too, for the same λ: a mode that is odd under 𝓡₂ has odd ℓ in the first sector ((P1)–(P3): no solution), or even ℓ in the second one. There (CS) has no solution for any ℓ, and (CS0), Hn=−2μh or H(n+1)=2μh, has none if μh=0 or μh∉ℚ.
   So N_s is excluded unless s lies in *both* exceptional sets. The member of line 236 (λ=−1, odd exponent 5 at s≈0.0016) belongs to the second sector, so this mode is even under 𝓡₂. For this member I find no 𝓡₂-odd exponent at an integer n≤6 apart from the gauge modes at n=1 (smallest distance 0.0003, at n=4). Hence "Z⁻ is not empty" is true for 𝓡, but this member is not an example of a geometry that escapes the method (the same kind of remark as old issue 8).
   *Fix:* in G.4: "The N_s have a second common reflection, 𝓡₂: (x,φ,z)↦(−x,φ,z), 𝗌=−1. The hypothesis of 1 (b) holds for it as well, for the same λ; so N_s is excluded unless s belongs to the exceptional sets of both reflections." In G.5, after "passes through n=5": "(this mode is even under 𝓡₂; for this member there is numerically no integer exponent n≤6 with a mode that is odd under 𝓡₂, except the gauge modes at n=1)".

6. **[minor] Theorem G, part 1 (b), line 17: say what happens to the tilt.** The reader wonders whether "of the form 𝖦(f₀)" is a restriction. For k∦v it is not: R̂*h=h forces φ²∘𝓡=φ², so 𝖦(φ²) is even. For k∥v and φ²∘𝓡=−φ² (the zero-dipole horizons, F.5) the tilt is odd, and (b) does not apply as it stands. *Fix:* add "(If k∦v, then φ²∘𝓡=φ², so the tilt 𝖦(φ²) is even and the form 𝖦(f₀) is no restriction. If k∥v, the tilt can be odd; then (b) does not apply.)"

7. **[wording] Step 5, lines 71–73.** Three half-sentences are missing. The statements are true; I checked them.
   * Replacing φ¹ by φ¹−(ε₂a/2)φ² changes ∂₂, hence e₂ and the spaces 𝒱ⁱ. The family stays real-analytic and 𝒦_n does not change.
   * "maps solutions to solutions" is not what is used. For 𝖣₁𝓡̂=𝓡̂𝖣₁ one needs that the field-equation operators themselves are equivariant: (Ric−…)[R̂*g,𝗌R̂*F]=R̂*(Ric−…)[g,F], and the Maxwell–CS expression gets R̂* and the factor 𝗌.
   * R̂ does not touch (v,r), so 𝓡̂ preserves the form (C6), and the identification (G3) is 𝓡̂-equivariant.

8. **[wording] G.4, line 179 (and G.3, line 123): the compactness is asserted without the reason.** The reason in line 123 is that 𝓡_U, 𝓡_Π vanish at X₀. It does not carry over to the last equation of (G19) (nor to that of (G12)), because 𝓡_Ω=−2P₈≠0 (𝓡_Ψ≠0) at X₀: there the variation of θ^{-1} (and of P) contributes, too. The claim is true. Add: "the variations of θ^{-1} and P enter only under ∫₀^x, which gains a derivative, so these terms are compact as well; the terms with ĉ have rank one".

9. **[wording] Lines 195 and 201: "It is also positive for j≤−13, since b≥(3−j)/6" (and "for j≤−11, since m≥(3−j)/12") is not a proof.** One needs the value at the end point and the position of the vertex. With J=−j:
   * (G20) at b=(J+3)/6 is (J−3)(J+9)(3J²+18J−713)/48, positive for J≥13. The vertex is J(J²+31)/(4(3J²−152)), which is <(J+3)/6 for J≥13.
   * (G21) at m=(J+3)/12 is (J+3)²(J²+6J−151)/64, positive for J≥11. The vertex is J(J²−5)/(24(J²−38)), which is <(J+3)/12 for J≥11.

10. **[wording] `apply_G2.py`, line 30 (README, method): "excludes integer exponents"** is true for part 2 only. In the magnetic family n=2 and n=28 occur. Write "excludes integer exponents (or at least odd modes of integer order)".

11. **[wording] `apply_G2.py`, lines 15 and 18.** Line 15: "a common reflection symmetry" → "a common reflection symmetry that exchanges the poles of the S²". Line 18: "the version with only the odd modes and the magnetic family" reads as if the new version dealt only with odd modes; write "the later additions, parts 1 (b) and 3, in `review_G2_1.md`". "All fifteen reports …, and all changes they asked for are made" becomes true only after the changes above are made. The count 14+1 is right.

12. **[wording] Run times.** `num`: the docstring says 3 to 8 minutes for each s, `README_codes.md` about one minute; I measured 27 s. `cas`: docstring about 1 minute; measured 6 s. `mag`: 5 to 7 minutes of CPU time for each s, so 10 to 14 minutes for each λ.

13. **[wording] G.5, line 236.** The table entry 5.03104 (λ=0, s=0.05, even) is one of the exponents that the script finds at N=56 only. Say so. My code confirms the value at both of my resolutions.

14. **[optional] Line 20.** √(96/19)=4√114/19, so the condition is simply "λ=0 or λ∉ℚ√114". It does not depend on the sign of λ, so the family with c<0 is covered as well. The exceptional set is countable, but dense in ℝ; you say this for 𝒫, so say it here, too.

15. **[optional, would strengthen part 3] Locally AdS5 ends seem to be within reach.** By (G5) it is enough to show for each n separately that m_n(N_s) has its smallest possible value (1 for n=1, 0 for n≥2) for one s. At N₀ this fails only for n=2 and n=28. Both modes lie in the first sector, which does not contain λ. Numerically both exponents leave the integers at first order: n=2−0.048s and n=28−0.69s. A rigorous first-order computation of these two numbers (integrals of products of three Legendre polynomials or their derivatives) would give (i), (ii) of part 1 (a) for all but countably many s, and so the statement about locally AdS5 ends for part 3.

## 3. What I verified, and how

### a. Part 1 (b): is the proof complete? Yes. (by hand; two points also with own code)

* *Normal form.* 𝓡²=1 gives a(ε₁+ε₂)=0. For ε₂=−ε₁ the coordinate φ¹−(ε₂a/2)φ² is mapped to ε₁ times itself. So 𝓡 is a product (φ²,p)↦(±φ²,𝓡₀p) with a smooth involution 𝓡₀.
* *Action.* R̂ fixes v, r and maps e₂ to ±e₂ and TS² to TS². So 𝓡̂ acts on 𝒱⁰, 𝒱¹ (also on 𝒱¹₀ for n=1) and 𝒱².
* *Commutation.* 𝖣₀𝓡̂=𝓡̂𝖣₀ uses 𝗌²=1. 𝖣₁𝓡̂=𝓡̂𝖣₁ holds for both signs, including the CS term: ⋆(F∧F) gets the sign of the orientation, which is 𝗌, as does ∇·F. For λ=0 both signs are allowed.
  *Numerical test* on U(1)²-invariant fields (`own/commute.py`; s=0.05, λ=1 and 0, n=1, 2, all 20 equations and 14 amplitudes with first and second derivatives, four pairs of points ±x): max|𝖣₁𝓡̂−𝓡̂𝖣₁|=0 for 𝓡 with 𝗌=+1 and for 𝓡₂ with 𝗌=−1. With the wrong 𝗌 it is 2.0.
* *Inner products.* The rotations and 𝓡₀ generate a compact group whose action does not contain s. Averaging gives invariant inner products and an invariant measure that do not depend on s, so Steps 2 and 3 apply on the odd subspace.
* *Cohomology.* 𝓡̂ is an involution, so the odd part of a quotient is the quotient of the odd parts. The representative of the form (C6) of an odd class is odd for n≥2 by uniqueness. For n=1 this holds modulo an odd 𝖦(f₀). So m_n⁻ is what the draft says.
* *Conclusion.* The rank argument (G5) applies to the odd part. The last sentence is Theorem F, part 1 (b), and Corollary F8, used correctly. The hypothesis k∦v is not needed.

### b. G.4 Step 1: is the branch constructed? Yes. (by hand; own solver and own tensor code)

* *By hand:* (G18) from (D5), (D6). λ drops out because Φ=β=0. The constraint, (G9), the smoothness at the poles (ς, κ), S¹×S², k∦v, q≠0, and the non-homogeneity (div h=−ΔU and 𝖥). The base point b=19/72, Γ₀=35/108, θ₀=1/36. The equivalence with (G19), the spaces and parities, 𝓕(X₀,0)=0 (𝖵[P₈]=−P₈'/72), Fredholm index 0 (reason in issue 8), injectivity (right side 144ḃP₈), regularity, analyticity in s as a map into C⁴ and C³ (p≥6), W not constant for s≠0. All right.
* *Own solver of (G19)* (`own/bg2.py`): Newton residual ≤4·10⁻¹⁵. The smallest singular value of the discretised D_X𝓕 is 0.096 at s=0 and 0.095 at s=0.02, ±0.05. c=0.16647723 (s=0), 0.16647638 (0.02), 0.16646989 (0.05), 0.16646717 (−0.05). ∫c/(ΓP)dx=3.17008 at s=0.02. The authors' script gives c=0.16647638, q=3.17008.
* *Full 5D equations, own tensor code:* for s=0.02 and ±0.05 and λ=0, 1, −1 the Einstein residual is ≤9.5·10⁻¹⁰ and the Maxwell–CS residual ≤6·10⁻¹⁶.

### c. Arithmetic of Step 3: right. (by hand; own code from (C3), `own/arith2.py`)

* (P1)–(P3), (G20), (G21) are exact identities with (C3) at H=72/19. All factorisations and the discriminants 937, 4609, 1529 are right. The positivity is proved for all j (issue 9).
* Double loop over n≤300, ℓ≤2000: (P1) only (2,8), (P2) none, (P3) only (28,174); (CS) at λ=0 none. For n≤20000 and *all* ℓ, (P1)–(P3) solved as quadratic equations for Y: the same two solutions.
* q(hm)=A+μh·m·B, B=2H(m²−1)−2K, and A=−4K if B=0: confirmed. So an irrational μh excludes (CS) for all n≥1, ℓ≥1.
* *Coverage:* all n≥1 and all odd ℓ≥1, including ℓ=1 and n=1 (a≥3, b≥3; m=n≥1 or m=−(n+1)≤−2). Even ℓ is covered as well by (G20), (G21).
* *Use of C.4:* right for n=1 and for λ=0. No pivot contains μ, h²≠4, and for n=1 the gauge mode accounts for the kernel.
  *Independent numerical check* of the kernels at the throat (own operator, harmonics of degree ℓ; `own/harm.py`): for ℓ≤60, n≤11 and λ=0, 1, −1, ½ the only kernels are the gauge mode at n=1 and (2,8) in the first sector. At (28,174) the nullity is 1, at the neighbours n±1, ℓ±1 it is 0 (`own/byproducts.py`).

### d. "Every rational λ", countability: right. (by hand)

(μh)²=96λ²/19, and 96·19=1824 is not a square. So μh is irrational for every rational λ≠0, |λ|=1 included, and λ=0 is treated separately. The exceptional set is contained in ℚ√114∖{0}, so it is countable.

### e. The tables of G.5: right.

* *New table, own independent discretisation* (`own/modes2.py`: covariant linearisation, Legendre–Galerkin with explicit regularity at the poles, K=80 and 100; eigenvalues of random compressions, refined with the smallest singular value). **All 90 entries (9 rows, both parities) agree in all five printed decimals**, with the stated parity and the stated sign of λ. I count 124 to 128 exponents for each parity in (0.4,5.6).
  At s=0 (λ=0, ±1) my list in (0.4,5.6) consists, apart from the gauge modes at n=1, exactly of the roots of (C3), the root 1.18634 of (CS0) for λ=1, and the ℓ=0 root 0.76564 of the first sector. The same holds for the second sector with λ=±2, ±5, 1/3, 0.866 in (0.4,4.6). One value of my list at K=80 only (0.9918, odd, s=0.05) was spurious: I checked the singular values there; the true ones are 0.98791 and 0.98981 (`own/near1.py`).
* *First table:* the 20 entries at s=0 recomputed with my own formula. The row σ=+1, s=0.02, rerun with the changed script, is unchanged.
* *Authors' script:* `cas`: ALL OK. `mag -1 0.02` reproduces the row; residuals 2·10⁻⁹ and 1·10⁻⁸; 124+3 even and 125+4 odd exponents. For λ=0, s=0.05: 116+8 and 119+8. This agrees with "115 to 125" and "3 to 11". At N=56 it still misses 5.26219, 5.59427 (even) and 5.42822 (odd); it lists nothing spurious.
* The odd exponent for λ=−1 is 5.00021 at s=0 and crosses 5 at s≈0.0016, as stated.

### f. Summary sentences (`apply_G2.py`)

I ran the script on a private copy: every replacement text matches exactly once (section 0: 5, 99_reproduce: 3, README_codes: 1, README: 4).

| statement | follows? |
|---|---|
| row λ=0, global AdS5: "Also true for all but countably many members of a curve of inhomogeneous …" | yes |
| row λ≠0, global AdS5: "for every rational λ (…) and all other λ outside a countable set" | yes |
| row λ≠0, locally AdS5 (not changed by the script) | **no, issue 1** |
| bullet: "if the members have a common reflection symmetry, it is enough to consider the odd modes" | yes (issue 11) |
| bullet: "the conclusion holds for λ=0, for every rational λ, and for all other λ outside a countable set" | yes |
| bullet: "for them all modes are controlled, so that locally AdS5 ends are excluded, too" | yes, with the two conditions of issue 2 |
| README item 4 | yes |
| README method; review sentence; run times | wording, issues 10 to 12 |
| 99_reproduce, README_codes | yes |

### The 13 old issues

| old | where now | worked in correctly? |
|---|---|---|
| 1 (C³) | line 16 | yes; missing in the summary (issue 2) |
| 2 (orientation) | line 105; C.1 line 16; D.1 line 6 | yes, see below; consequence for F.5 (issue 4) |
| 3 (Pell) | line 238 | yes |
| 4 (derivatives) | line 58 | yes; I recounted: C⁴ for g, C³ for F |
| 5 (𝒫 dense, no open interval) | lines 23–24 | yes |
| 6 (L=5, 7, 9) | line 156 | yes; formulas for ν, μσ and the derivative verified |
| 7, 8 | lines 219, 220 | yes |
| 9, 10 | lines 4, 19 | yes |
| 11 (symbols) | throughout | yes |
| 12 | lines 98, 122 | yes |
| 13 | README_codes line 27, 99_reproduce | yes |

*Orientation, checked with own symbolic code* (`own/orient.py`): (C2), type II with h=+2μ𝓑, solves the Maxwell–CS equation only for ε^{vrzθφ}<0. (D3), (D4) hold at first order in Φ only for ε^{vrxφ¹φ²}<0, for both σ. The two frames in line 105 have the same orientation, and part E uses the opposite one, as C.1 now says. My exponents at λ=±1 match (C3) for c>0 only with h/𝓑=−√H.

## 4. What I did not check

* The proofs of parts C, D and F, including Theorem F, Corollary F8 and the exact elimination behind the table in C.4, are taken as given. I checked C.4 only numerically, in the ranges stated above.
* The old Steps 1–4 of G.2 and the old part of G.3 were read, but checked only where the text changed.
* First table of G.5: I did not recompute the rows with s≠0 with my own code (the first referee did). I reran one of them with the authors' script.
* The numbers of exponents "115 to 125" and "3 to 11" were checked for two of the six runs of `mag`.
* The first-order slopes in issue 15 and the values in issues 4 and 5 are numerical.
* Literature and novelty.

*Rule violation to report:* one of my first runs (about 110 s, near 19:15 UTC) used many BLAS threads, because numpy was imported before the limit was set. From then on every script ran with one thread, and at most three processes at a time.

Finished: Wed Dec 30 19:54:07 UTC 2026 (`date -u`).
