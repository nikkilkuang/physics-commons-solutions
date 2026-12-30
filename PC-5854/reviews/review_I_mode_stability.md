# Review I — Section 14 (mode stability in the cases used)

Fresh-context referee (AI agent). Work directory: `/workspace/scratch/revI/`. Started 2026-12-30 14:08 UTC, input files checked again 14:42 UTC.
sha256 of `solution/solution.md`, at the start and at the end: `12d351bc203713a246894b67034bd214cc0763bbab6c7c91539977a53338ea03`.
`README.md`: `8f404c73…2fcb`; `check_J_modestability.py`: `df42d881…dea1` (both unchanged). The PDF has the same characters in Section 14 as the Markdown text; I read its pages 19–21.

**Result.** I found no mathematical error and no gap in Section 14. Four sentences need a small change of wording (P1–P4); none of them affects the proof.

## 1. Section 14, line by line (all identities derived again with my own program `sym_check.py`)

| Place | Claim | Verdict and reason |
|---|---|---|
| l. 953–961, Lemma 14.1 | statement; "radiates at both ends" | CORRECT. These are the end columns of PC-980 (R5): ingoing at H⁺, outgoing at infinity. For Im ω > 0 the other solution is larger by e^{2Im d/x} resp. e^{2(Im ω)x}, so "radiates" is the same as "decays". Because the expansions go to all orders, they exclude the other solution also where it is only smaller by x² (s = 1, x → 0) or x^{−2} (s = −1, x → ∞). |
| l. 965, Step 1 | v solves the equation with −s and the same ω, λ | CORRECT. |
| l. 965–966 | form of v; second solutions for s = −1; none of it occurs in v | CORRECT. The powers x^{−½+2iω}e^{−id/x} and x^{−3/2−2iω}e^{−iωx} cancel the two singular orders of the equation. An expansion with finitely many negative powers cannot equal a bounded term without limit, or a term that grows exponentially. |
| l. 966–967 | v = 0 implies u = 0 | CORRECT. The argument uses x = ∞, and this is the right end: if (λ−¼)²+4ω(m−ω) = 0, the map does kill the solution that radiates at H⁺ only. Zeros of k do no harm, as only large x is used. |
| l. 969–980, Step 2 | (14.2), 𝔐, boundary terms, (14.3) | CORRECT. The boundary form is e(x²Φ)′−x²Φe′−b₁Φe; at x = 0 it vanishes since Φ = O(x²), ∂_xΦ = O(1), for real and complex ω; at ∞ by exponential decay. |
| l. 982–983 | extension of G in case (i), smooth on (−1,∞), bounded for \|1+q\| ≥ 1 | CORRECT. Φ = c₀x+c₁+c₂/x+…, so ∂_xⁿΦ = O(x^{−n−1}) for n ≥ 2; n > j gives the j-th derivative; the part with χ is entire in q and bounded for ω Im q ≥ 0. |
| l. 985–986, Step 3 | indices 0, 4iω; G(0) = 0 implies G = 0 | CORRECT. 4iω is an integer only for ω = in/4 with Im ω > 0; then it is −n, the index 0 is the larger one, the holomorphic solution exists, and every other solution is unbounded (with or without a logarithm). |
| l. 986–990 | (14.4) and its sector | CORRECT. In t = q^{1/2} the exponents are ±4i(ωd)^{1/2} and the power is −7/2+4iω; the coefficients are analytic for \|t\| > 1. (2.7.15) is the sector of opening 3π around the direction of fastest decay; the positive axis is at angle π/2 from it. |
| l. 992–996, Step 4 | (14.5), (14.6) | CORRECT. |
| l. 998–1000, case (i) | current at both ends, all signs | CORRECT, also for ω < 0. At q = 0: −2ω²\|G(0)\|². For ωd > 0 the ray iσ(0,∞) is at angle π/4 (in t) from fastest decay, G is bounded there, so only the sign σ occurs, and 𝒥 = +2\|ω\|(ωd)^{1/2}\|c\|². For ωd < 0: 𝒥 = 0. |
| l. 1002–1004, case (ii) | ωd ∉ [0,∞), decay at both ends, (14.7) | CORRECT. |
| l. 1006–1011 | (14.8), μ₁ ≥ 1 for both spins, positivity | CORRECT. The term with s has the factor \|ω\|² and is real, so it drops out of μ₁; hence it does not matter that λ may belong to s = +1. A₀ ≥ (3/2)² since ℓ ≥ 1. |
| l. 1011, remark in brackets | Definition 2.1 reads μ₁ > −1 for s = −1 | CORRECT. The parameter in (2.10) there is λ−(s+½)²−ω²+2mω = μ+1 for s = −1 (and μ−1 for s = 1). See also the side remark in Section 5. |
| l. 1013–1014, Step 5 | from G = 0 on (0,∞) to u = 0 | CORRECT in both cases. |
| l. 1016 | 𝔐G = 2idΦ(0) | CORRECT; confirmed with my own quadrature for seven values (errors at most 3·10^{−8}; for one of them, where e_q decays slowly, this needs the integral up to x = 70, cut at x = 45 it gives 6·10^{−5}). |
| l. 940; 949; 950; 963 | sentences about the scope, the places of use, the method, the script | SMALL FIX, see P1–P4. |

**Problems (wording only).**
- **P1 (Section 13, l. 940), "Section 14 contains a proof for exactly these cases".** The words before it describe the whole hypothesis of the cited theorem: for Im ω > 0, every λ with Im(λω̄) < 0. Lemma 14.1(ii) is only for eigenvalues of A(ω) and of its compressions, and the proof needs μ₁ ≥ 0, not μ₁ > −1. Read literally the sentence claims more than is proved, and the rest does not follow in the same way: for s = −1 and −1 < μ₁ < 0, Im(ω̄V) in (14.8) is negative for some q if \|ω\| is small. Repair: "Section 14 contains a proof for the cases in which PC-980 uses it: real ω ∉ {0, m/2} with any real λ, and Im ω > 0 with λ an eigenvalue of A(ω) or of a compression of it".
- **P2 (l. 949), "(i) in its Lemma A7".** Not the complete list. (i) is also used in Lemma C1(f) and Lemma C2(b), there for every real λ and for compressed eigenvalues, and at real frequencies in Part II, Sections 2 and 3. No gap, since (i) allows every real λ. Repair: name these places.
- **P3 (l. 963), "All identities used below are checked in `check_J_modestability.py`".** (14.6) is not checked there; J9 tests only its consequence for real ω, numerically. It is one line of the product rule and correct. Repair: add it to the script or say "except (14.6)". Also, the header of J4 says (14.4), it should be (14.5).
- **P4 (l. 950), "The method is that of its Section 3".** The transformation is in Section 3 of the paper; the current with a sign is in its Section 4.2; Step 1 is the Teukolsky–Starobinsky identity, which the paper uses for the same purpose (its Sections 2.3 and 4.3). Repair: say so.
- Cosmetic: the list of contents (l. 6–9) ends with Section 13; l. 919 "(exact, or at random points with 40 digits …)" does not describe J8, J9 (double precision); the copy given to me has no log of check_J in `solution/data/`; README l. 5 should say that reviews A–H are older than Section 14; σ (3.2) and c₁ (3.1) are used again in Section 14 with another meaning, but are missing in the list of letters.

## 2. Coverage

I searched all of PC-980 for the theorem and for every place where a Wronskian has to be nonzero. Uses in the parts that are used here: Lemma A7 (real eigenvalues: (i)); A8(a) through A7; C1(f) and C2(b) (every real λ: (i)); Part II, Sections 2 and 3, real kernel at bounded scale (i); Part II, Section 3, "the finite-dimensional kernel is causal": eigenvalues of A_n(z) = P_nA(z) on V_n, V_n spanned by the first n eigenfunctions of A(m/2), at real z (i) and at Im z > 0 (ii). This is exactly the operator PA(ω)P of (ii). The supporting notes there, Section 5.1 (l. 1507–1513), only check the hypothesis of the theorem, for eigenvalues of A(ω); this is inside (ii) too.
For Jordan blocks PC-980 integrates the scalar kernel around the eigenvalues, so it needs only the scalar statement at the eigenvalues. (R54) = C2(c) and C3 inherit these uses. No use of the theorem: A9 and A2–A6 (direct estimates), (448), B1–B5 (explicit Wronskians), Proposition 68, (R53), (R56), (R5). So "the proof here does not depend on that paper" is justified.

## 3. The script

7 seconds, ALL PASS. J1–J9 compute what the header says (except the number (14.4) in J4). They cover Step 1 (J1), Step 2 (J2, J3, J8), Step 3 (J5) and Step 4 (J4, J6, J7, J9), but not (14.6). I changed one coefficient or sign in six places (one at a time); the script reported FAIL each time. The errors of J8 are at most 9.3·10^{−7}, as the text says.

## 4. Own numerics (own code: end series, integration along the axis or a rotated contour)

- Wronskian r of the two radiating solutions, scaled to be of order 1, 0 only for a mode. Real ω, eigenvalues of A(ω), s = ±1, m = 0, 1, ±2, 5: min r = 0.13 (534 cases, ωd > 0), 0.086 (186 cases, ωd < 0). Any real λ in [−30, 40]: min 0.082 for ωd > 0 (474 cases); for ωd < 0 (223 cases) it becomes exponentially small as λ → −∞ (2.6·10^{−8} at λ = −28), but stays nonzero well above the error. Im ω > 0, λ an eigenvalue of A(ω), of a random compression or of the compression of PC-980: 2052 cases, min r = 0.24, min μ₁ = 1.006.
- Zeros in the upper half-plane by the argument principle (\|ω\| ≤ 1.5 to 2, without half-discs of radius 0.02 at 0 and m/2): 0 in seven cases with compressions of dimension 1 or 2, s = ±1, m = 1, 2; 3 in a control case with an inadmissible λ. So the test can see modes.
- Step 1: the map implies Wr_{s=1} = (ω/d)²Wr_{s=−1} for every λ; true to 2·10^{−11}.
- Real test of Steps 2–4: for other λ solutions that radiate at both ends do exist. I computed them. Real ω (8 pairs (ω,m), both signs of ω and of ωd; a ninth pair, (1.7, 2), gave no converged value): none is real, and ω Im λ > 0 for all, as the current demands. Im ω > 0: 434 found, all with μ₁ < −1.7, so none with μ₁ ≥ 0. For eleven of them I computed G on a contour through the saddle point: 𝔐G = 0 to 3·10^{−9} or better, G regular at q = 0; ωd < 0: the predicted decay; ωd > 0: the wrong exponential tends to 0 like q^{−1/2}, the relative size of the error term; the integrated current identity holds to 5·10^{−5} or better, and (14.7) to 3·10^{−9} (five cases). Also for ω = i/4, i/2, 3i/4 (4iω an integer).
- Step 3: the solution that decays on iσ(0,∞), continued to q ≈ +200, contains the other exponential with a coefficient below 3·10^{−11} (seven cases, both signs of ω). The solution that is regular at q = 0 has \|c_{−σ}\|² = \|c_σ\|²+\|ω\|/(ωd)^{1/2} for real λ (error ≤ 5·10^{−11}), and c_{−σ} = 0 (to 10^{−12}) exactly at the complex λ of the radiating solutions.

## 5. The other changed sentences

Section 13 l. 920 and 934 and the four places in README.md: correct, and not more than is proved. l. 940: P1. The relation to arXiv:1910.02854 is described fairly (known result, same method, not claimed as new), with the additions of P4. For readers who compare: the potential printed in Prop. 3.1 of the paper has another ω²-coefficient than (14.8). I derived the potential from the paper's own operator and got (14.8); all other terms agree. So this is a misprint there, not an error here (the printed one would tend to 2ω² at infinity, against statement 4 of the same proposition).

Side remark on the paper; nothing has to be changed here. Its Section 4.2 uses, for Im ω > 0, that the part of Ṽ without ω, m, λ has one sign (Remark 3.2 (iii)). For s = −1, \|a\| = M it has not: times (x²+2)² it is −q(2q⁴+15q³+24q²−4q−24)/(q²+4q+6)², q = x−2, positive for q < 0.847 and negative beyond (derived from (14.8), equal to the printed one). Example: ω = 0.05i with their λ = 0.1 is admissible by Definition 2.1, but Im(ω̄Ṽ) < 0 at q = 0.3. In that normalization the argument covers every ω only if μ₁ ≥ −⅓, not μ₁ > −1. This does not concern PC-980 (μ₁ ≥ 1), and I do not say that the theorem is false there: for \|a\| < M the printed terms with s cancel for s = −1, and Section 4.4 of the paper gets \|a\| = M from \|a\| < M by continuity (I checked neither proof); in 3357 random cases with s = −1, −1 < μ₁ < 0 I saw no mode (min r = 0.007). It is a reason to keep the bracket in l. 1011 and to correct P1.

## Not verified

Sections 1–12 (outside my task); the lemmas of PC-980 beyond the question where the theorem is used; the proof of the DLMF theorem (I compared the statement with the page). My numerics are samples in double precision, not proofs.

**Lemma 14.1 is proved: yes.**
**Cases (i) and (ii) cover every use of arXiv:1910.02854 in the parts of PC-980 that are used: yes.**
**The changed sentences claim no more than is proved: no, but only through the wording of one sentence (P1, Section 13, l. 940); with the repair given there: yes.**
