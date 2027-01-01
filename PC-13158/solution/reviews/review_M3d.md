# Review M3d: exact constants of the flow of V

**(a) Verdict.** Lukyanov's amplitudes are translated correctly, and k₅, k₆, k₇, r₄, r₆, r₈ are right. A different derivation gives the k's to 50 digits, my own series gives the r's, and poles of λ₊ that the author did not use confirm k₆. The spin-2 explanation of the x_t difference is also right, but that difference hid a real omission in the dimer formulas (finding 1). Nothing FATAL.

**(b) Findings**

**MAJOR 1. Q^T, Q^W lack a term r₁/(w−1)** (4.3; `at7.py` line 27). The code subtracts this pole and leaves it to the free ℓ⁻⁴ amplitudes w₅₁, w₅₁′. Away from w = 1 the term goes as g²(ℓ)b/ℓ², not ℓ⁻⁴. Section 4 does not mention this.
- *r₁ (T, W):* (0.0547, −2.734) for x_t on the KT side and x_plaq on the Potts side.
- *Evidence:* isotropic six-vertex model, where spin 2 is forbidden (same Bethe roots, g_a, u_a; b_T, b_W reversed). Exact minus theory for x_t at N = 128, in units of g²/N²:

| w | chain | isotropic, author's Q | isotropic, r₁ restored |
|---|---|---|---|
| 0.42 | −9.8 | −0.57 | −0.17 (mostly g⁶) |
| 0.6 | −13.2 | −0.485 | −0.041 |
| 0.75 | −19.3 | −0.486 | −0.008 |

- *Size in the dimer fits:* x_t at ℓ = 16: −8·10⁻⁴, +4.5·10⁻⁴, +6.7·10⁻⁴ (ξ = 0.001, 0.02, 0.05); x_plaq at ℓ = 20: 10⁻⁴ (ξ = 3.5). If ℓ⁻⁴, ℓ⁻⁶, ℓ⁻⁸ amplitudes absorb it, the bias of x_t is ≲1.5·10⁻⁵ (rough one-level estimate).
- *Fix:* use [r₁g²b − its value at 20·(ℓ/20)⁻⁴]/(w−1), as already done for D_j at w = 2, and refit.

**MAJOR 2. The test does not reach the couplings where the constants matter.** Section 4.6 has g ≤ 0.17; the fits at ξ ≤ 0.05 have g(16) = 0.32–0.38. There k₈, k₉ are not negligible: with couplings fixed at ℓ = 20 and ξ = 0.001 they shift x_p(∞) by −2.5·10⁻⁴ and x_t(16) by +2.4·10⁻⁴ (k₆, k₇: +1.4·10⁻³ in x_p(∞)).
*Fix:* include them; they follow from the same input. k₈ = (11+88ζ(3)+24ζ(5))/384 = 0.368925, k₉ = (7+128ζ(3)+48ζ(5))/256 = 0.822796 (by PSLQ), r₁₀ = −85.2683.

**MINOR 3. "Status" gives wrong support for (3).** Independence of G₀ also holds for the wrong k₆ = 1/8 (`ttbar.txt`), so it supports nothing. The vanishing first coefficient tests only order s.
*Better support:* the unused conditions S_n g_a^{2n} = −4/n, n ≥ 5. At n = 24 they fail by 2.5·10⁻⁴, 1·10⁻⁵, 2·10⁻⁷, 5·10⁻⁹ as the flow is extended to k₇, k₉, k₁₁, k₁₃. An odd s³ term that shifts k₆ by −0.014 makes this stall at 3·10⁻⁶.

**MINOR 4. First table of 4.6.** Rows "x_t", "x_p" are x_j − c/12. At w = 0.09, N = 128, x_p itself is off by +1.0·10⁻⁷, not −1.5·10⁻⁸. "At most 1.4·10⁻⁸" holds only for the listed w (w = 0.03: 3.5·10⁻⁸ for x_t).

**MINOR 5. Second table.** The pole at w = 1/3 disappears by construction: r₆ is defined by cancelling it. Only the small h is informative. This table fits four parameters per level; only the first is parameter-free. W₄ is hardly tested (b_W/b_T ≤ 0.008).

**MINOR 6. Scheme not stated.** The constants are unique only if (i) g has first-order matrix element 1/√2 at every w, (ii) the flow coefficients do not depend on w, (iii) the level coefficients are regular at w = 0 and 1/n.

**MINOR 7. Table 4.4, k₅ from the Potts point.** "0.39–0.41 (highest degree)" omits 0.483 (range to w = 0.45); all fits span 0.39–0.68.

**(c) Checked**

| item | result |
|---|---|
| g_a, u_a, s, β² | agree; g² tables = Lukyanov's δ^cos to 7 digits |
| k₄–k₇, regular map from Lukyanov's flow (input: λ, evenness in s) | 1/8, 3/8, −0.1771459597, −0.5210838387 |
| 1/\|w_UV\| = 1/w_IR + 1 | right (k₅ = 3/8 also needs the 1/8) |
| r₄, r₆, r₈ (same pole condition, own series) | 8.00997998, −17.1001904, 37.8040592 |
| own Bethe ansatz | six-vertex = brute force (N = 8, 10); first table reproduced; second at w = 0.28, 0.36 |
| k₆ = k₇ = 0, w = 0.03, N = 2048 | x_t error −1.3·10⁻⁶ instead of 3.5·10⁻⁸ |
| k₆ fitted directly to levels (h, h₈, c free) | unusable: shifts of −0.28 to +0.23, degenerate with h g⁶ |

**(d) Not checked.** Dimer fits, error budget, γ and g₁₂ terms, fourth-order integrals (only through the levels), Lukyanov's derivation, the size of the spin-2 term. D, H, Q come from the author's tables. Dimer sizes use the fitted couplings in `snap9/record7/xi_*.json`, outside the frozen copy. Scripts: `reviews/scratch_M3d/my/`.
