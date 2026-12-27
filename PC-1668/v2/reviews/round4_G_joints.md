# Round 4, referee G: do the pieces fit together?

Text reviewed: `/workspace/reviews/solution_as_reviewed_round4.md` (frozen, 925 lines; all line numbers refer to it). Edits: `/workspace/reviews/changes_after_round3.md` (22 changes).
Marks: **[A]** = I checked it by an argument or a calculation by hand; **[N]** = I also tested it with my own script in `/workspace/reviews/scratch_g/`; **[R]** = I only ran the script of the author or compared numbers with their output files.

## 0. Verdict

| Statement | Verdict |
|---|---|
| Theorem A, items 1, 2, 3, 4, 5 | **PASS** (each item) |
| Corollary (Section 1, Section 9) | **PASS** (one sentence on its scope is recommended, F4) |
| Corollary 10.1 | **PASS AFTER MINOR FIXES** (two wording slips, F3 and F5; the proof is complete) |

I looked for a place where the pieces do not fit and did not find one. No finding is FATAL or MAJOR. All findings are MINOR or TYPO, and none changes a statement or a step of the proof of Theorem A.

**Is Theorem A proved unconditionally?** Yes. It follows from this text, the textbook facts listed in Section 11 ("What the proof rests on"), and the two exact computations named there (ring values; Ric = 0 and (2.12) for Kerr). I found no textbook fact in use for Theorem A that is missing from the list. The quoted theorem of Chruściel and Delay is not needed: Appendix A gives all that Sections 6.2–6.4 use. Floating-point results are not used.

## 1. The joints

Every lemma, proposition and numbered formula that is used away from its proof. Formulas that are used only inside the proof where they stand are not listed.

| # | Statement | Place of use | Hypotheses hold? | Reason |
|---|---|---|---|---|
| 1 | (2.1)–(2.3): Ψ and Φ, J = −2M/√g, ρ = H/√g | l.294 (Lemma 4.1), l.354 (Lemma 4.3), l.579–581 (6.7), l.684 (A.1) | yes | Pointwise algebra for any metric. In 4.3 it is used at the corrected data (g′, K′) with √g′, which is right. In 4.1 and (6.7) the factor 1/√g is not differentiated, because the lower orders of Φ vanish there. [A][N g3] |
| 2 | (2.4)–(2.6): Kerr slice for general (m, a) | l.205 (U_ε), 412, 490, 565, 592–594, 660 | yes | Used for (1, 3/5) and (1−ε, (3/5)/(1−ε)). Smooth on r ≥ r_a, because the horizon radius decreases in ε. [A][N g1, g7] |
| 3 | (2.7)–(2.9): Green identity | l.132, 144, 297, 427, 514–524, 838–840 | yes | Bilinear identity on any smooth background, for any smooth (N, Y). In Lemma 5.2 it is used with the complex pair (f, X)e^{−inφ}: allowed, it is linear in (N, Y). In Lemma 6.1 on r ≥ r_a, where u′ is smooth; ∂_zB^z gives nothing at the poles, since B is a smooth vector density. [A][R check 2] |
| 4 | (2.10): KIDs k_1, k_2 with their signs | l.138, 286, 300, 354, 514–520, 582 | yes | Always the KIDs of the reference m = 1, also in tube 2 and at r = r_b, where the base data are U_ε. This is consistent, because all derivatives of Φ are taken at U_*. The passage k_a = (N_a, Y_a) → e_a = (−Y_a, N_a) has the right sign; with the wrong sign the pairing with P_0(Q,h) is 7·10⁻³ instead of 10⁻⁹. [A][N g3] |
| 5 | (2.11): charges 𝒫 | l.369, 463–470, 515, 543, 352–358, 582 | yes | Normalisation 1/16π for both entries agrees in 5.5, 6.1, 4.5 and (6.8). Region of integration not stated (F6). [A][N g1] |
| 6 | Lemma 2.1 | l.463 (V⁽²⁾), l.545 (W) | yes | V⁽²⁾ has compact support in the tube. W = 𝔟⁻¹(b+w) − 𝔟⁻¹(b) is smooth on the closed shell and flat on ∂Ω by Prop. 4.2. Both times DΦ is taken at U_*. [A] |
| 7 | 𝗃 = −ma (2.3) | l.206, 518, 565, 642 | yes | Holds for all (m, a); m_εa_ε = 3/5 exactly, so 𝔉_2 = 16π ∂_ε𝗃 = 0. [A][N g1: second charge below 10⁻¹²] |
| 8 | 2.2 "Across S": smooth in s, S totally geodesic | l.563, 598, 609, 653–663 | yes | All these uses are in the region where the data are exact Kerr with m = 1. [A] |
| 9 | Lemma B.1 | l.156 (Lemma 2.2(i)) | yes | Any open piece of a spacelike hypersurface is allowed. For t = 0 and t = ηf the hypersurface is acausal in {r > r_+}: level sets of time functions. [A][N g7] |
| 10 | Ric = 0 and (2.12) for general (m, a) | l.107, 159–162 | yes | Exact computation. I repeated it with my own code in exact rational arithmetic at 6 random rational points (m, a, r, z): Ric = 0, invariants = Re W_1 and ±Im W_1. [N g10][R check 11] |
| 11 | Lemma 2.2 | l.299 (Lemma 4.1) | yes | U = Ω is open and connected, 0 < a < m. The KID must be smooth; this is shown first (bootstrap, l.297–299). The pair is (N, −Y): sign right. [A] |
| 12 | Lemma 2.2 | l.628 (Lemma 8.1) | yes | U = {r > r_b} in the graph t = ηf, connected, in Kerr(m_ε, a_ε), and 0 < a_ε < m_ε by the bound on ε in Section 3. The lemma is stated for hypersurfaces of the exterior, not only for t = 0. [A] |
| 13 | Section 3: supports, 𝒞, x, (3.1) | l.270, 283, 515, 538, 577, 675 | yes | r_1 − ℓ ≥ 1.8026 > 1.8015, r_2 + ℓ ≤ 20.21 < 21; T_1 ⊂ {χ = 0}, T_2 ⊂ {χ = 1}; 𝒞 is compact in Ω; 0 < x ≤ 1/2. True for every ℓ ≤ 10⁻³. [A][N g7] |
| 14 | CD Theorems 5.9 and 3.6 | l.328–345 (first proof only) | yes | Table H1–H17 checked against pp. 4–6, 10–18, 20–22, 25–27, 58–62, 77–78 of the source. Not needed for the theorem. [A] |
| 15 | Lemma 4.1: 𝒦_0 = span{e_1, e_2} | l.352–358, 584, 688, 724, 742, 780 | yes | Appendix A needs the kernel of T_0 in 𝔥 = H¹×H²; this equals the closure of C_c^∞ (cut-offs χ_0(jx)), so it is the space of the lemma. [A] |
| 16 | Prop. 4.2, item 1 = (4.1) | l.356 (Lemma 4.3) | yes | The metric ĝ that identifies vectors with covectors (g_b in the first proof, g_* in the second) need not be g′: the integrand ψ²(ĝ(Y′,Y′)+N′²) is ≥ 0 for every ĝ. [A] |
| 17 | Prop. 4.2, existence and item 2 | l.538–540 | yes | b_{ε,ξ} is smooth on the closed shell, its C⁶ distance to b_* is O(√ε), supp Ψ(b) ⊂ 𝒞, and Ψ(b) = O(ε) in C³; all uniform for ξ ∈ Q. The correction is added to (K, g), not to (g, P); (6.4) takes this into account. [A] |
| 18 | Prop. 4.2, item 3 | l.551 | yes | ξ ↦ b_{ε,ξ} ∈ C⁶ is continuous (√ξ_i ≥ 1/√2), Φ uses two derivatives. Used only for Brouwer; 6.4 does not need it. [A] |
| 19 | Prop. 4.2, item 4 | l.567 (item 5) | yes | b_{ε,ξ} is bounded in every C^m, uniformly in ε and ξ ∈ Q, so also at the unknown ξ(ε). ε_0 does not depend on k, since δ and R are fixed in the norms C⁶ (C⁴) and H⁵×H⁶ only. [A] |
| 20 | Lemma 4.3 | l.563, 581 | yes | Needs 𝒫(Φ(U)) = 0 with the integral over all of Ω. This is what (2) computes: Φ(U_{ε,ξ}) is not compactly supported, but it is O(ψ²). No closeness of g′ is needed. [A] |
| 21 | (5.3)–(5.6) | l.455, 468–470 | yes | At U_*, background (2.4) with only P^{rφ}, P^{zφ}; S_n has support in supp b and C^j bounds uniform in n. [A][R check 4] |
| 22 | Lemma 5.2, (5.7) | l.455–456 | yes | S_n ∈ C_c^∞; n ≥ n_0; the closed rectangle lies in r > r_+, off the axis. L has real coefficients, so the real part may be taken. [A][R check 5] |
| 23 | (5.1), (5.13)–(5.16) | l.483 | yes | Same norm H¹×L² in (5.13) and (5.16), constant independent of n. [A] |
| 24 | Prop. 5.1 | l.501–504 | yes | Used twice (b_1, s = +1; b_2, s = −1), with one n above both thresholds. n is chosen after the profiles, on which the error O(1/n) depends. [A] |
| 25 | (5.17), table of 5.7 | l.499, 505 | yes | Exact: κ_1+κ_2 = −81379095/816291593 < −1/11. Worst case over all tolerances: κ̂_1+κ̂_2 ∈ [−0.122, −0.077]. [N g8, exact rationals] |
| 26 | (5.18), (5.19) | l.536, 547, 555, 577–585 | yes | DΦ_*V_2 = 0 holds at U_*, while the base data in tube 2 are U_ε. The cross term is O(√ε·ε) = O(ε^{3/2}) and is listed (l.546). det[q_1 q_2] ≠ 0. [A][N g1] |
| 27 | Lemma 6.1 | l.545, 581–582 | yes | χ(U_ε−U_*) = εχu′ + O(ε²) in every C^k on the bounded shell. [A][N g1: charge/ε = −0.99912, −0.999912, −0.9999912 for ε = 10⁻², 10⁻³, 10⁻⁴] |
| 28 | (6.1), (2.6) | l.565 (E, P) | yes | Applied with m = 1−ε. K = O(r⁻³), so P = 0; m = E. [A] |
| 29 | Lemma A.1 (a) with j = 0, 2, (b), (c) | l.716, 719 (Lemma A.2) | yes | (a), (b): support in 0 < x < x_0; (c): compact support in Ω. (N, 0) and (∇N, 2) are the needed cases. The error terms have the factor x_0⁴ and are absorbed. [A: (A.2), (A.3) and the absorption redone] |
| 30 | Lemma A.2 | l.744 (Riesz) | yes | For all y ∈ 𝔥 orthogonal to 𝒦_0, by density. The test functions are extended to all of 𝔥 because f ⊥ 𝒦_0 and T_0e_a = 0. [A] |
| 31 | (A.3), (A.5)–(A.7) | l.751–761, 770–776, 791–809 | yes | (A.5) in every C^m, uniform in p; (A.3) for g_*∘κ_p, whose derivatives are bounded uniformly. Near the poles charts of S² are used, not (z, φ). [A] |
| 32 | Lemma A.3 | l.782–784 (proof of 4.2), l.583–585 (6.4) | yes | L_0 at the fixed Kerr data. In 6.4 the 𝒦_0 part is covered by the two amplitudes, by (6.8). Orders in the regularity step (j = 1,…,4) checked. [A][N g8] |
| 33 | Lemma A.4 | l.335 (F_b, b ∈ C⁶), 577 (6.4), 782 | yes | In 6.4: (τ, ξ) ↦ b(τ, ξ) ∈ C⁴ is smooth, and the argument τ²y lies in the ball for bounded y and small τ. [A] |
| 34 | (A.10) for ℒ_{p,u} | l.799, 805 | yes | Now at (b, u) instead of (b_*, 0). The difference is O(δ+R) as a form on H¹_0×H²_0, because c_q ∈ C^{2−q}. The condition is imposed once and does not depend on m. [A][N g8: index conditions for m = 4,…,11] |
| 35 | (A.12) | l.341, 345, 572 | yes | With Φ_φP_b^* instead of T_0: the coefficients are controlled in C⁴ by b ∈ C⁶. The factor ψφ^{−5/2} is bounded. [A] |
| 36 | A.5, (A.14) | l.345 (first proof), 563, 567, 586 | yes | First proof: 𝗄 built with g_b. 6.4: 𝗄 = 0 and the element is εy(τ), small in H⁵×H⁶. Count of derivatives: C^{m+6} is more than enough. [A] |
| 37 | (7.1)–(7.3) | l.602, 609–615, 624, 660–669 | yes | (7.3) needs g in C¹ and K in C⁰; available are C² bounds O(√ε) on the closed shell, exact Kerr outside. It holds after the change in Section 8 for small η(ε). [A] |
| 38 | 7.2, 7.3 | item 3 (l.617), l.624, l.669 | yes | In Section 10 with ŝ instead of r. ŝ is smooth across the last leaf, because S_{η,s} = S_{r_++s²} near s_c. [A] |
| 39 | Section 8 (new data) | items 1, 2, 3, 5 for the data of item 4 | yes | Changed only for 23 < r < 24; item 2 then on r ≥ 24, as item 4 says; item 5 since η(ε) → 0. [A] |
| 40 | Norms of Section 9 | item 5 (l.49, 568), l.642 | yes | r^{1+j} for g and r^{2+j} for K: finite for the difference of two Kerr slices, and → 0. [A] |
| 41 | Theorem A | Corollary, l.635–636 | yes | 9/10 + 1/10 = 1 > (1−ε)²; branch slack 12/5 > 0. [A][N g4] |
| 42 | Theorem A | Corollary 10.1, l.668 | yes | Σ_η = Σ_0 outside −s_c < s < s_c, and r_+ + s_c² < r_a. So the two pieces agree on an open set, and the change is disjoint from the shell and from the change of Section 8. [A] |
| 43 | (7.1) and the isometry (t,φ) → (−t,−φ) | l.660–663 | yes | 𝗁 recomputed independently: difference to the formula is 0; 0.4346 at the equator, 0.4216 at the poles. 𝓑f = 0 because f is axisymmetric. [A][N g7][R check 9] |

*Where the operators are taken.* Three data sets occur, and they are kept apart correctly. (i) At the Kerr reference U_*, b_*: all Taylor expansions of Φ in Sections 5 and 6, the KIDs, the charges, T_0, P_0^*, L_0. (ii) At the base data b: F(b, y), the nonlinear charts 𝒩_p, and in the first proof also P_b^*, π_b and (4.2). (iii) At the corrected data b + w: only Ψ(b+w) and the measure in Lemma 4.3. Vectors and covectors are identified by g_* in Appendix A and by g_b in the first proof; (4.1) allows both.

*Smallness and uniformity.* b − b_*: C⁶ on the closed shell. Ψ(b): C³ on 𝒞. w: C², then every C^m by interpolation. (7.3): C¹ of g, C⁰ of K. Free parameters at each use: ξ ∈ Q in 6.2–6.3 (uniform), k in item 5 (constants depend on k, ε_0 does not), p in A.3–A.5 (uniform), h in the difference quotients (uniform), the latitude z in Section 10 (compact).

*End-to-end test of the signs and normalisations [N g1].* My own second-order jet code, thicker tubes (r = 1.86 ± 0.03 and 20.2 ± 0.6), raw waves with n = 400. I evaluated ε⁻¹𝒫(Φ(U_* + A_{ε,ξ})) directly, without using (1), (2) or Lemma 6.1, and compared with (2). At ξ = (1.3, 0.7), ε = 10⁻³: (1.19688, −19.03558), formula (2): (1.19687, −19.03558). At ξ = (0.5, 1.5): (−1.99469, 31.72597), formula: (−1.99478, 31.72597). At ξ = (1, 1): 4.8·10⁻⁵, 2.3·10⁻⁵, 2.1·10⁻⁵ for ε = 10⁻³, 10⁻⁴, 10⁻⁵ (floor from finite n), second entry below 10⁻¹¹. So (2.11), (5.1), (5.18), (5.19), (6.2) and Lemma 6.1 fit together in sign and factor. This test does not contain the solver.

*Cross references [N g2].* No duplicate tag, no reference to a missing equation, section or lemma, no leftover of the old tag (A.15).

## 2. The order of the choices

| Step | Object | Depends on | Comment |
|---|---|---|---|
| 0 | M, a; U_*, b_*, k_a, e_a | – | |
| 1 | r_a, r_b, r_1, r_2, s_i | step 0 | exact numbers |
| 2 | χ | step 1 | not named in the paragraph (F2) |
| 3 | 𝒞 | step 1, 2 | contains the tubes for every ℓ ≤ 10⁻³, so it does not depend on ℓ |
| 4 | x, φ, ψ; χ_0 | step 1 | |
| 5 | Appendix A: x_0, Ω′, θ (A.2); charts, λ, ρ_0, p_j (A.3); then R, then δ, then C of Prop. 4.2 | b_*, Ω, x, 𝒞 | R and δ are made smaller finitely often: Lemma A.4, contraction, the one condition in A.5. None of these depends on m, k, ℓ, n or ε |
| 5′ | First proof only: k = 2, s = 1, t = 1/2; C_1, C_2, R_1 = min{R, 1/(2C_1C_2)}, δ | same | not needed |
| 6 | ℓ → b_1, b_2 → n_0, n → V_1, V_2, κ̂_i, c, 𝔏 | step 0, 1; each on the ones before | n_0 of Lemma 5.2 depends on the rectangle only, the constant in O(1/n) of (1) also on the profile. So n has to come after the profiles, as it does |
| 7 | Q = [1/2, 3/2]² | – | |
| 8 | ε_0 | steps 0–7 | bounds: a_ε < m_ε and smoothness on r ≥ r_a (Section 3); C⁶ distance ≤ δ and g > 0 (6.2); error ≤ 1/2 in (6.5) (6.3), or τ_0² from the implicit function theorem at (0, (1,1), y_0) (6.4); (7.3) on the closed shell (7.1). All uniform in ξ ∈ Q |
| 9 | C_m, O_k(√ε) | step 8 and m or k | no new bound on ε |
| 10 | κ(r), f; then η(ε) in Section 8 | κ, f on r_b only; η on ε | chosen last; η(ε) → 0 |
| 11 | s_c, v, f, χ_1, η_1, η_0 in Section 10 | Kerr reference and r_a only | not on ε: (η, ε) range over a rectangle, as claimed |

No object is chosen in terms of a later one. Every "for small ε" is uniform where it has to be (ξ ∈ Q, because ξ(ε) is not known in advance; the order k in item 5). The paragraph "Order of the choices" (l.530–531) is **correct**. It is not quite complete: it does not name χ, and it says nothing about Section 10 (F2).

## 3. The edits

For each edit I redid the argument or computation. All 22 are present in the frozen text [N g6]. All new statements are true. In two places the text around an edit does not fully follow it (F1, F3).

| Change | New statement | True? | What I did |
|---|---|---|---|
| 1 | Status; "two exact computer calculations" | yes | They are those of l.890. |
| 2 | Sets described by r alone lie in M_+ | yes, one slip | I went through all such sets, about 45 [N g9]. l.669 does not follow the convention (F3). |
| 3 | List of local symbols (h, η, t, c_q) | yes, two gaps | P and p in Section 4 (F1); η in Section 10 (F5). |
| 4 | Weighted Hölder norm; C^∞ | yes | Compared with pp. 58 and 27 of the source. |
| 5 | (CD B.1) and footnote 15 | yes | Compared with p. 60; λφ(p) < x(p) for small λ. |
| 6 | (O3) not needed; "both in the present setting" | yes | A.5 uses no Hölder space. |
| 7 | Closures H̊ equal the full spaces | yes | φ^i∇^{(i)}χ_0(jx) is bounded for φ = x². |
| 8 | Order of the choices | yes, short | Section 2 above; F2. |
| 9 | 6.4 also uses (A.12) | yes | Needed for "w = O(ε) in C²". |
| 10 | Typesetting | yes | |
| 11 | η(ε) → 0, so item 5 holds | yes | On the shell nothing changes; for r ≥ r_b the change is ≤ C_kη in C^k, with C_k uniform in ε. |
| 12 | Section 9 refers to Section 8 | yes | |
| 13 | r is a label on M_K in Section 10 | yes | Consistent with the embedding of l.655–656. |
| 14 | Leaves {s′ = s + (1−χ_1(s))σ_η} | yes | s = 0: S_η. Near s_c: S_{r_++s²}. η = 0: S_{r_++s²}. Derivative in s: 1 − χ_1′σ_η > 0 for small η. Smooth in (η, s). |
| 15 | 𝗏 = const is the cut to first order | yes | v = √Σ makes v(n+ν) proportional to ∂_V in Kruskal form, so V = const to first order. |
| 16 | Tag (A.13a) | yes | All references follow. |
| 17 | dt − ηdf is timelike, uniformly; no reduction step for Theorem A | yes | N⁻² = 1 + 2mr(r²+a²)/(ΣΔ) > 1, f has compact support in r. On a grid the value stays below −1.08 on the support even for η = 1. |
| 18 | Numbers of the evidence; C⁹ profile; range of the solver error | yes | Compared with the output files; the profile is cos¹⁰, which is C⁹. [R] |
| 19 | Added textbook facts | yes | They are what the reduction step in B.1 uses. |
| 20 | "what is needed in place of" | yes | More accurate than before. |
| 21 | Literature | yes for what I could check | Green et al. (introduction) and Hirsch–Huang (Theorem 7 and the paragraph after it) compared with the local sources. Czimek–Rodnianski and Huang–Schoen–Wang agree with my knowledge of the abstracts; Xu not checked. |
| 22 | Wording | yes | |

## 4. Compatibility

No contradiction found. Numbers from g4: Ω_H = 1/6, c = 10.03.

* **Positive mass theorem.** m = 1 − ε > 0. No conflict.
* **Penrose inequality without J.** Not violated: (1−ε)² ≥ 0.9 for ε < 0.05.
* **Area theorem, first law, superradiance.** The inner wave has angular momentum −1 (usual sign) and energy −0.14679 per unit. So E − Ω_H J = +0.0199 > 0: it is just inside the bound that the area theorem sets, |E|/|J| < Ω_H = 0.1667. Heuristic bookkeeping, not a proof: if the inner wave falls in and the outer one escapes, then for ε = 10⁻³: M_f = 0.998528, J_f = 0.589969, A_f/16π = 0.900418 ≥ 0.9, radiated energy 4.7·10⁻⁴ > 0. For ε = 10⁻²: 0.985276, 0.499693, 0.901527, 4.7·10⁻³. The area grows and the Bondi mass falls, as they must.
* **Why it fails only with rotation.** κ < 0 needs the ergoregion. For a = 0 the mechanism is absent, and nothing in the text says otherwise.
* **Axisymmetric inequality.** The waves depend on φ as cos nφ, so the data are not axisymmetric. No conflict. The bounds A ≥ 8π|J| and m ≥ √|J| hold with room.
* **Canonical energy (Hollands–Wald).** Positivity for Kerr is a statement about axisymmetric perturbations. Green–Hollands–Ishibashi–Wald say themselves that a perturbation of negative energy with respect to T^a exists where T^a is spacelike.
* **Rigidity and minimisers.** The development is not stationary, so uniqueness of Kerr does not apply. Hirsch–Huang, Theorem 7, points in the same direction: Kerr data with a boundary on the horizon do not minimise the mass.

**Corollary and the problem (lines 2–20 of the task).** (1.1) is the inequality of the problem, and the branch condition is the same. The data satisfy all hypotheses: vacuum, so the dominant energy condition holds and q = 0; one connected S; θ_+ = 0 ≥ θ_−; outermost; strictly area-minimising. "Future" is met with θ_− = 0, and in the strict sense by Corollary 10.1. So the Corollary is the negation of "J makes this a bound" for every J that is determined by the fields or jets at S and has the Kerr–Newman value on horizon sections of Kerr–Newman. It does not treat a J that also uses the exterior of S; the text should say so (F4). For the angular momentum of the designated end the same data are a counterexample, since it is also 3/5.

## 5. Findings

No FATAL finding. No MAJOR finding. "Effect" means effect on Theorem A, the Corollary and Corollary 10.1.

| # | Line | Severity | Finding | Effect | Repair |
|---|---|---|---|---|---|
| F1 | 188–189 against 295, 352 | MINOR | Section 2.5 says that P without indices in Section 4 is the operator, "not the momentum", and that p is a variation in Sections 2 and 5. In the proof of Lemma 4.1, "(h,p) of (g,P)", and in Lemma 4.3, "(g′,P′)", they are the momentum and its variation. One line later, P(Q,h) is the operator. | none | Add in l.189: "except in the pairs (g,P), (g′,P′) and the variation (h,p) in the proofs of Lemmas 4.1 and 4.3". |
| F2 | 530–531 | MINOR | The paragraph is correct but does not name χ, on which the constants in (6.3) and (2) depend, and it does not cover Section 10. | none | Begin with "χ, x and 𝒞 were fixed in Section 3." End with "In Section 10, s_c, f, χ_1 and η_0 depend only on the Kerr reference and r_a, not on ε." |
| F3 | 669 (with 33–34) | MINOR | "the change is made in {r < r_a}". By the convention of l.33–34 this set lies in M_+. But Σ_η differs from Σ_0 for −s_c < s < s_c, that is, also on S and in part of M_−. The conclusion (ε_0 is not affected) is true, because no bound on ε involves M_− ∪ S ∪ {r < r_a}. | none | Write "in M_− ∪ S ∪ {r < r_a}". Also weaken "throughout" in l.34 to "unless another space is named" (l.152, 628, 671, 830 use such sets in a hypersurface or in spacetime). |
| F4 | 65–69, 919–924 | MINOR | The Corollary is about J determined at S. Section 13 does not list this as a limitation, although the problem asks for "a geometric J" without this restriction. | none on the Corollary as stated | New item in Section 13: "The Corollary excludes every J that is determined by the fields or jets at S. It does not exclude a J that also depends on the exterior." Optional: "The angular momentum of the designated end is 3/5 as well (item 2), so (1.1) fails for that choice too." |
| F5 | 649 (with 624) | MINOR | η is the parameter of Corollary 10.1, and item 4, which is claimed there, uses the different parameter η(ε) of Section 8. | none; the two changes have disjoint supports | Add "(item 4 with the graph parameter η(ε) of Section 8, which is not the η here)", or rename one of them. |
| F6 | 138 | MINOR | (2.11) gives the measure but not the region. In 4.5 and 6.2 the residual is not compactly supported and the region matters (Ω). | none | "The integral is over the region under consideration, in Sections 4.5 and 6 over Ω." |
| F7 | 340–345 | MINOR | First proof only: (4.2) is applied to y_j′ = π_by_j, which needs ‖y_j′‖ ≤ R_1. True for small δ, since ‖y_j‖ ≤ C‖Ψ(b_j)‖ and ‖y_j′−y_j‖ → 0, but not said. | none; the second proof does not use this | Add "For small δ, ‖y_j‖ ≤ R_1/2, so ‖y_j′‖ ≤ R_1 for large j." |
| F8 | 612, 615 | TYPO | ∂*E, n_E and 𝓗² are not defined. 𝓗 is also the density (2.2), and 𝓗⁺ the horizon (l.656). | none | "∂*E: reduced boundary, n_E: its outward normal, 𝓗²: Hausdorff measure." |
| F9 | 209 | TYPO | I_ε is defined and never used. | none | Delete it, or use it in (6.2). |
| F10 | 366 | TYPO | U_e is used before it is defined (l.380, 462). | none | "in Φ(U_e), where U_e = (g_e, P_e) is the path of Section 5.1". |
| F11 | 283, 602, 693–719 | TYPO | x_0 is a lower bound of x on 𝒞, a point of ∂E, and the width of the boundary layer. | none | Rename the first two. |
| F12 | 675 | TYPO | The integral that is called the norm of L²_ψ is the square of the norm. | none | "squared norm". |
| F13 | 5, 863–872, 898–900, 908, 924 | TYPO | Remarks on the process ("earlier package", "in this run", "an AI reviewer", `reviews/`) are not part of a journal text. | none | Move them to a cover note. |

## 6. Cold read

I read the text three times from beginning to end. I would stop at these places, and at no others:

1. l.138: integral over which region? (F6)
2. l.189, then l.295–296: which P? (F1)
3. l.209: what is I_ε for? (F9)
4. l.366: what is U_e? (F10)
5. l.344–345: why may (4.2) be applied to y_j′? (F7)
6. l.602, then l.693: x_0 again, with another meaning (F11)
7. l.612–615: ∂*E, n_E, 𝓗² (F8)
8. l.649: is this the η of Section 8? (F5)
9. l.669: the change also reaches M_− (F3)

No reference says something else than what it is cited for, as far as I could check. No statement is stronger than what is proved. Steps that look like gaps at first sight but are closed: δ does not depend on ℓ, because 𝒞 contains the tubes for every ℓ ≤ 10⁻³ (l.215, 531); DΦ_*V_2 = 0 at U_* although the base data there are U_ε (l.546); ĝ ≠ g′ in Lemma 4.3 (l.357); no loss of ε_0 with k (l.568, 799); f ⊥ 𝒦_0 needed to test with all of 𝔥 (l.745).

## 7. How it was checked, and what was not checked

**By argument:** all of Sections 1–10 and Appendices A and B, line by line, including (2.7)–(2.9), R1–R6, Lemma 5.2, Lemma 6.1, (2), (6.6)–(6.8), Lemmas A.1–A.4, (A.10)–(A.14), the bootstrap of A.5, the product rule of A.6, Lemma B.1 and the two variations in Section 10.

**With my own scripts** (`/workspace/reviews/scratch_g/`, each under 10 seconds): g1 end-to-end charges; g2 references; g3 signs of the KIDs in the source's form; g4 compatibility numbers; g5 symbols; g6 presence of the edits; g7 content of edits 8, 14, 17 and 𝗁; g8 index conditions and exact slack of 5.7; g9 sets described by r; g10 Ric = 0 and (2.12) at random rational points.

**Only run, not audited:** `verify/run.sh` in a private copy: "ALL CHECKS PASSED: 54 statements tested", 29 s, output equal to the recorded one except for a timing line.

**Not checked:**
* the code of the `check_*.py` scripts; the evidence programs were not run again, only their output files were compared with Section 11;
* the listed textbook facts, taken as known;
* the printed version of Chruściel–Delay; the arXiv listing data in l.903; the paper by Xu; the local copies of the related abstracts;
* statements about earlier review rounds, the earlier package and its files;
* the solver at the actual Kerr data numerically. A folder `verify/evidence_kerr_solver/` appeared while I was working. The frozen text does not mention it, it was still being written, and I did not open its files;
* the size of ε_0 and n (the text does not quantify them either).
