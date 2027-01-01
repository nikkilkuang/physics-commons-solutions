> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 2 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Adversarial review 2: Section 3.3 and Appendix A (modules (I1)-(I7))

Started Fri Jan 1 06:23 UTC 2027; first version 06:41 UTC; corrected version Fri Jan  1 06:46:27 UTC 2027 (`date -u`). The reviewer is an AI agent.

**Correction.** The first version gave wrong line numbers in C1, C2, C3, D1, D2 and for the end of the appendix (I had not checked them against the file). They are corrected here and were compared with the reviewed text by a script. The quoted sentences, the findings and the verdict are unchanged. One sentence of the verdict was too strong for (I3) and (I6) and is corrected.

Text: `solution/solution.md` (sha256 `77f8835b004f...`), l. 297-331 and l. 870-1071. **All line numbers refer to this version.** The appendix is identical to `solution/parts/05_appendix_modules.md` (sha256 `6b81b0337850...`).
Compared with: [B] = `sources/gh/pc9558/proof.md` (Sections 3-8) and the TeX sources of 2002.01534 [HKK], 0711.4139 [Ei1], 1206.2553 [Ei2], 1205.4301 [EM], 0708.4252 [AM], 1204.0278 [EGP], 0805.4454, 1508.01896 [ADGP], 0808.2614 [CM], 2302.07414.

## 1. Verdict

**No finding of class A. No finding of class B.** I tried to break every step and did not succeed. Four remarks of class C (Section 3).
(I1), (I2), (I4), (I7) are proved completely in the text. (I3) uses in addition the Bogovskii-type operator of [CM], and (I6) the output of (I5). (I5) is correct relative to the cited theorems; its hypotheses match what these theorems require.

**Current version.** `solution.md` was changed at 06:42:03 UTC, after the first version of this report (now sha256 `739376e0b23c...`). I compared Sections 3.3, 3.4 and Appendix A of both versions word by word. C1-C4 have been applied, and the new wording is correct. There are two other changes: "in g and in K" in the explanation of (I1), which agrees with K̃ in A.1, and in Section 3.4, Steps 2 and 3, the rates with which (I3) is used (q_1 ∈ (½,¾], then ¾), which lie in the range q ∈ (½,1) of (I3). The verdict therefore holds for the current version too.

## 2. My doubts, formed from the document alone, and what became of them

| # | doubt | result |
|---|---|---|
| D1 | M̃ non-orientable: the orientation cover has two copies of the end, so H_2(M_*,∂M_*) = 0 could fail | Settled before (`review_appendix_modules.md`, B1); the extra cut is now in l. 964-966. Re-checked: the outside has one end, b_1 does not increase, and b_1 = 0 with one end gives H_2(M_*,∂M_*;Z) = H^1(N,S²) = 0 |
| D2 | MITS in the outer boundary are only weak barriers | Settled before (`review_final_complete.md`, finding 1; `review_A4_repair.md`). Re-checked in the source: [AM, Thm 5.1] has θ⁺ ≤ 0 inside and θ⁺ > 0 outside, as l. 968 says. K+ηζg gives θ⁺ = 2η for the normal out of the region and H_in−tr_ΣK = −2η, so the component stays of type ∂_- |
| D3 | [HKK, Thm 1.2] might need the DEC, or a rate that ḡ_n does not have | No. The theorem needs: orientable, one end, H_2(M,∂M;Z) = 0, boundary empty or MOTS/MITS, q > 1/2, μ,J ∈ L¹. The authors say that no energy condition is needed, and their Section 6 uses none. For k = 0, 2(μ−\|J\|) = R |
| D4 | The outer boundary term in [HKK] is computed in harmonic coordinates, so the metric must be δ+O_2 in the coordinates (u_n^i) | True, and Step 5 proves u_n^i = Y^i + O_3(1), which is what this needs |
| D5 | k and κ̊ jump across the corner; a derivative of a jump could enter J | It does not. In (A.1) ∂_sk cancels, and ∂_s acts only on γ, P, ω. Confirmed numerically (Section 6) |
| D6 | Sign of the blow-up: does f → +∞ belong to ∂_+? | Yes. Near f = +∞, ∇f/√(1+\|∇f\|²) tends to the normal out of U_0, so H_out = trK, i.e. H_in+trK = 0. This is [Ei2, Prop. 7(c)], and it fits the barrier H_out−trK' ≥ 2η in Step 3 |
| D7 | The Jang surfaces could be approached from both sides | Harmless, see C1 |
| D8 | The complement of the trapped region can have more than two components | Harmless, see C2 |
| D9 | The cushions could have the wrong sign and destroy ρ_0 ≥ 2\|j_0\| | c = −8·4π(0.7)²(w_3'−w_1')(0.7) is ≤ 0 and \|c\| ≤ 6.81π < 8π; the margin 16πη_0−8πη_0 is right |
| D10 | Factor 8π between [B] and this text | All formulas converted correctly, see Section 4, last item |

## 3. Findings of class C

**C1. l. 1007, (J2).** "f → +∞ or f → −∞ uniformly at each of them". If U_0 lay on both sides of some Σ_i, f could tend to +∞ on one side and to −∞ on the other. This is excluded only in Step 4 (every Σ_i separates 𝒬, and U_0 is connected). No gap: that argument uses only H_2(𝒬;Z) = 0.
Replacement: "f → +∞ or f → −∞ uniformly at each of them, from each side on which U_0 lies (by Step 4 there is only one such side)".

**C2. l. 964 ("keep the outside") and l. 962 ("the side with the smaller first Betti number").** The complement of the outermost MOTS can have further components that contain no end, for example around a boundary component of type ∂_-.
Replacement: "keep the component that contains the chosen copy of the end", and for the covers "of the two components that contain a copy of the end, keep the one with the smaller first Betti number". The count is unchanged: H_1(Σ;R) = 0, so the b_1 of all components add up to at most b_1 of the cover.

**C3. l. 977.** "outside a compact subset of {|Y| < 4R_3/5}": here {|Y| < c} must mean the complement of {|Y| ≥ c}, including the part of the manifold outside the chart. The convention is stated only in l. 361, for other sets. Add "(= complement of {|Y| ≥ 4R_3/5})".

**C4. l. 331.** The list says that [HKK, Prop. 2.1] uses [ADGP, Theorem 1.2] "and its proof". That theorem is for a connected boundary that is a strictly stable MOTS (a remark there says that collections of outermost MOTS and MITS can be treated along the same lines). What is used here is the positive scalar curvature metric on the domain of the Jang graph, whose boundary surfaces need not be outermost. In [HKK] this is a "reorganization of the arguments", given in outline. Suggested: "the argument in the proof of [ADGP, Theorem 1.2], as reorganized in [HKK]".

## 4. Steps checked completely and found correct

* **(I1).** (A.1) derived from the Gauss, Codazzi and Riccati equations. R_g̃ = R_γ+N^{-2}(R_g−R_γ)+2N^{-3}N'H; K-terms of μ unchanged; N−1 = (s+s_2)²N'; 2(2/3)³ = 16/27 > 1/2; the constant is independent of η, s_2.
* **(I2).** λ(1−λ) ≤ φ; weights θ, 1−θ; jump term 2(H_-−H_+)φ_σ+O(σφ_σ); bilinear identity; convexity; smoothness of the glued data; region σ ≤ |s| ≤ s_0.
* **(I3).** Lemma 3.4 (all index identities), (A.2) with [CM, Thm 3.2, Cor. 3.3, 3.4, Rem. 3.5 (covers W^{s,p})], cushions, (A.3), (A.4) with all powers of Λ, correction term, final inequality (uses 2q > 1), support, strictness exactly for 9Λ/20 < |x| < 9Λ/10, u_3' ≥ 0.
* **(I4).** The boost is a Lorentz map; (E,P) = γ'm_0(1,v') including the sign for K = 𝐠(𝐃n,·); bend; lower bound of the metric.
* **(I5), Step 1.** [HKK, Prop. 2.1] and its proof compared line by line: b_1(cover) = 2b_1−1; Mayer-Vietoris; one of the two sides has b_1 ≤ b_1−1. Roles of MOTS and MITS for both sides of a cut. No cut surface meets {|Y| ≥ 4R_3/5}. π is proper, finite-to-one, and an isometry over the end. [AM, Thm 7.3, Rem. 7.4]: the outermost MOTS is smooth, stable and homologous to the outer boundary. Error control over finitely many steps.
* **(I5), Steps 2-3.** 𝖧(b_Λ), Q'/Q ≥ 3/(20ϱ), sub- and supersolutions near ∂_±, S_L; f^- ≤ f^+; sliding argument; [Ei1, Section 3] with p = −K' (its ∂_1Ω is ∂_+, its ∂_2Ω is ∂_-); distance ≥ δ_0 of the limit from ∂M_*×R is stated at the end of the proof of [Ei1, Thm 3.1]; [Ei2, Props 6, 7]; {|Y| ≥ R_3} ⊂ U_0; f = O_4(|Y|^{-1/2}); energy m_3.
* **(I5), Step 4.** [Ei2, Prop. 9] with strict DEC near ∂U_0 gives ∫R > 0 on each Σ_i; all exact sequences; M_n ≅ 𝒬̂ minus a ball.
* **(I5), Step 5.** Cancellation of the |Y|^{-2} terms, superharmonic Φ_±, uniform bounds, energy decay on the cylinders, |∇̄u^i| → 0.
* **(I5), Step 6.** R_ḡ = 16πμ'−16πJ'(w)+|h−K'|²+2|q|²−2div q agrees with [Ei2, (2.25) of Schoen-Yau as quoted there]. With a = χ|q|φ^{1/2}, b = χ|∇φ|φ^{-1/2}, c = |∇χ|φ^{1/2}: 2a²+¾b²+6c²−2ab−4ac = 2(a−(b+2c)/2)²+(b/2−2c)² ≥ 0. Only the plain Kato inequality is used; the factor ¼ is 1−¾. The boundary term at infinity is O(L^{-2}); the end terms are ≤ C∫_{C_n}|∇u_n| → 0; Fatou.
* **(I6).** |∇̄F|² ≤ 20FΣ|∇̄²u^i|²; 𝖣 ≤ 24000πtm_3; area formula and BV inequality with constant ½; 4(5/8)³ = 0.977 < 1; choice of θ_0 and θ(σ) ∈ (0,5t); 𝖺 ≤ 27^{3/2}𝖣²t^{-4}; 2·27^{3/2}(24000π)² = 1.595·10¹² < 2·10¹². The level set is compact, because F → 0 in the flat end and F → 3 on the cylinders; the case 𝖺 = 0 is covered.
* **(I7).** ∇ζ = 0 a.e. off the tube around ∂Z, 5/2 → 3 by mollification, regular value in (¼,¾), Z ⊂ int Z', Z' smooth and compact.
* **Normalisation.** [B] has 2μ_B = R+(trK)²−|K|², J_B = divK−d trK, so 2μ_B = 16πμ and J_B = 8πJ. Checked with this: (3.6) (derived by hand), (A.1), (A.3), (A.4) (fluxes 16πE, 8πP), ρ_* = 16π(μ'−|J'|), the Schoen-Yau identity, the constant 16π in [HKK, Thm 1.2].

## 5. Not checked

* The proofs of the cited theorems. In particular the first step of the proof of [HKK, Prop. 2.1] (positive scalar curvature on the compactified Jang domain) is itself only an outline there.
* Sections 3.1, 3.2, 3.4 and 4, except for the formulas (3.4), (3.6), Lemma 3.4 and a quick comparison of the hypotheses of (I3), (I5), (I6) with their use in Steps 3 and 4.
* Steps 1 and 4 of (I5) (topology) were checked by hand only. I made no numerical tests of my own for (I3), (I4) and the Jang equation; the authors' script `solution/checks/check_modules.py`, which covers some of their formulas, was run and gives ALL PASS.
* Other changes of `solution.md` at 06:42 UTC, outside Sections 3.3, 3.4 and Appendix A.

## 6. Independent scripts (`reviews/adversarial_2/`, a few seconds each)

* `corner_I2.py`: (I2) for data on (−1,1)×T² with jumps in II, k and κ̊, exact derivatives of the mollified fields. sup|E_0|/(σφ_σ+σ) and sup|E_1|/(σφ_σ+σ) stay bounded for σ = 10^{-2}, ..., 10^{-5} (four random data sets; values 74-168 and 12-24). Fields depend on s only, so tangential derivatives are not tested.
* `hkk_normalisation.py`: on (R³,ψ⁴δ), m = 0.7, ∫(|∇²u|²/|∇u|+R|∇u|) = 0.99985·16πm, integrated up to radius 3960 (the missing tail is of order m/3960 = 1.8·10^{-4}). Equality is expected there, because the level sets are discs. This confirms the constant 16π and the factor of R. It also recomputes the constants of A.2, A.5 and the two squares of Step 6.
