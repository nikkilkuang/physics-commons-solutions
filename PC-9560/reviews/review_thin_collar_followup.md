> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Follow-up review: two changes in Section 4 (definition of ℬ_r / (4.13); Remark 5 of Section 4.6) and the summary files

## 1. Times, files, scripts

* Start: Thu Dec 31 08:08:19 UTC 2026. End: Thu Dec 31 08:28:52 UTC 2026 (both from `date -u`).
* Version reviewed (md5): `solution/solution.md` dc05e833…, `solution/parts/04_lower_b.md` 35c7cf3c…, `README.md` 188b9a31…, `solution/novelty.md` 20afb417…, `status.json` 501c0888…. `solution.md` is byte-identical to the concatenation of the five parts. The files did not change during the review.
* Read: `task.md`; all five parts of `solution/` (4.1, 4.2, Step 0 of 4.3, 4.4, 4.5, Remarks 1, 2, 5 of 4.6, Sections 3.2, 3.3 and A.1 line by line; the rest for context); `README.md`, `solution/novelty.md`, `status.json`; `solution/checks/check_thin_collar.py` (read and run: ALL PASS, 5 s);
  `reviews/review_thin_collar.md` with its results file; the heads (45 lines) of the two final reports, `review_strengthened_41i.md` and `review_oneclass_section4.md`, and the verdict lines of the older reports, to compare them with the summary files. Not opened: `log.md`, `plan.md`, `scratch/`. No network.
* Written: this report and `reviews/thin_collar_followup/` (d1–d5, output in `results.txt`: all pass, at most 45 s each). For the record, the first runs of d1, d3 and d4 reported failures that were in my scripts: rounding in the equality case k = 1/(4Λ), a finite-difference derivative and an editing slip, an arbitrary threshold. The versions in the directory are the corrected ones.
* "l. n" is line n of `solution/parts/04_lower_b.md` (line n+387 of `solution.md`) unless another file is named.

## 2. Verdicts

* **Change 1 (upper bound for γ_d dropped): correct.** No step of Proposition 4.6 uses an upper bound for γ_d any more, and φ ≤ 1/(4Λ) holds where (a) is applied. Theorem 4.1(ii), Corollary 4.2(2) with its proof, and (β) agree with the new definition. No correction is required.
* **Change 2 (Remark 5): correct after minor changes.** The statement in bold and its proof are correct. The last sentence, and the two places that repeat it (l. 43, README l. 29), say more than is proved (N1). A small change of the construction closes this; I checked it. No theorem depends on it.
* **Summary files: correct after minor changes.** One overclaim: condition (B) with "width C r^5" is said to give the *limit* (N3). The rest is wording.

## 3. Findings

| No. | Location | Severity | Problem | Correction |
|---|---|---|---|---|
| N1 | 4.6, Remark 5, last sentence (l. 434): "What is open for rule (b) is only whether all these horizons can cross or touch S_r"; same claim in l. 43 ("so only horizons that cross or touch S_{r_n} are the problem") and README l. 29 ("what is missing is the exclusion of horizons that cross or touch S_r") | missing justification (overstatement) | The inference needs: a horizon of X^♯ that stays in X away from S_r is a horizon of X. But X^♯ contains X_η = (X,u_η⁴g,u_η²K), not X, and the conformal factor changes X everywhere. If X obeys rule (b), a horizon of X_η far from S_r contradicts nothing. d3 has an example (K = 0, R ≥ 0, spherical): X obeys rule (b), X_η for η = 0.01 contains minimal spheres away from ∂X (its mass is not small; it only shows that the inference is not valid as it stands). For fixed X a compactness argument as η → 0 would be needed; none is given. | Glue X itself, see Section 4. Then every horizon of X^♯ around S_{r−δ} meets the thin collar of S_r if X obeys rule (b), and the sentence is justified. (Or add the limit argument η → 0.) |
| N2 | Remark 5 (l. 431–434); l. 43; README l. 29 | wording | (i) "after X has been extended by the shell … and the corner has been smoothed" omits the conformal change of X (with Section 4 the phrase becomes right). (ii) l. 43: "with δ_n = O(r_n⁵) … always" can be read as "for every such δ_n"; proved is δ_n = 2C(ε/4,3)r_n⁵ and n large. (iii) It is not said on what r_3 depends. (iv) README: "too small mass" is not explained. (v) "was glued to X_η, …, to a smooth data set" is hard to parse. | (i) see N1. (ii) "with δ_n = 2C(ε/4,3)r_n⁵, then for large n there is a horizon …". (iii) "r_3(ε) depends only on ε and on (g,K) near p; only η and the width of the collar depend on X". (iv) "for small r, every exterior with mass below (1-eps) times the limit value". (v) "was glued to X_η …; the result is a smooth data set with the DEC". |
| N3 | README l. 11, 14, 15; `status.json`, `headline` and `novelty`; `solution/novelty.md` l. 34 | error in the summaries (overclaim; `solution.md` is right) | README and `status.json` say that the infimum *tends to* √(μ²−\|J\|²) if the metric is controlled in a collar of width C r^5; `novelty.md` describes (B) in the same way. Corollary 4.2(2) needs a width h(r) with h(r)/r⁵ → ∞. For a constant C only liminf ≥ (1−ε)√(μ²−\|J\|²) is proved, for those ε with C ≥ C(ε,Λ), and C(ε,Λ) = C_*(Λ)C_ε grows like ε^{-4}. The bracket in README l. 15 hints at this but does not say it; `status.json` has no such hint. | README (B): "… in a collar of S_r of width h(r), h(r) <= r/4, h(r)/r^5 -> infinity (a width C(eps,Lambda) r^5 is enough for the lower bound with the factor 1-eps)", and "h(r)" for "C r^5" in the rest of the item. The same in the headline and in `novelty` of `status.json` and in `novelty.md`. |
| N4 | README l. 14 | wording | "for a fixed constant Lambda": the theorem has Λ ≥ 3. For Λ < 2 the class is empty for small r, because H = 2/r+O(r) on S_r. "regular" does not say that the normal exponential map is injective. | "for a fixed constant Lambda >= 3, the normal exponential map of S_r is a diffeomorphism up to distance h(r), the metrics of the parallel surfaces are >= …". |
| N5 | README l. 27 | wording | "Exteriors X_n …, whose masses violate the lower bound would have to satisfy both": true only for exteriors that obey rule (b), and for a fixed factor 1−ε. | "Exteriors X_n of S_{r_n} that obey rule (b) and whose masses stay below (1-eps) times the limit value, for a fixed eps > 0, would have to satisfy both …". |
| N6 | README, `novelty.md`, `status.json` | wording | (A), (B) in the summaries are the classes 𝒜_r(c), ℬ_r(Λ,h); in `solution.md` (A), (B) are the alternatives of Theorem 3.1; "class_B" in the file name in README l. 41 is by its description a third thing. V in README l. 13 is not defined. "controlled metric" in `status.json` is not explained. | One sentence in README: "(A), (B) are the classes A_r(c), B_r(Lambda,h) of Section 4.1, not the alternatives (A), (B) of Theorem 3.1; the file name uses an older numbering." "V = 4 pi/3". In `status.json`: "(parallel surfaces: metric >= 1/Lambda times that of S_r, mean curvature <= Lambda/r)". |
| N7 | `status.json`, `verified` | wording (stale) | "13 scripts …, last run 07:31 UTC", but `check_thin_collar.py` was changed at 08:07. | Update the time. (I ran the new version: ALL PASS.) |
| O1 | (4.13) | optional | (4.13) implies an upper bound: the eigenvalues l_1 ≤ l_2 of γ_d relative to γ_0 satisfy l_1l_2 = (J_d/J_0)² ≤ e^{2Λd} and l_1 ≥ 1/Λ, so γ_d ≤ √e Λγ_0 for d ≤ 1/(4Λ). | A half sentence would show at once why nothing is lost. |
| O2 | Corollary 4.2(2) | optional | The restriction h(r) ≤ r/4 is now only technical: without the upper bound, the exteriors of Theorem 2.1 lie in ℬ_r(3,Ar) for every fixed A and small r. (F1 of the previous report used the dropped bound at this point.) | "h(r) = O(r)" instead of "h(r) ≤ r/4", if wanted. |
| O3 | `check_thin_collar.py`, line 89 | optional | The test "1.1 Lam <= 2 Lam" belongs to the dropped hypothesis. | Delete it. |

## 4. Repair for N1: gluing without changing X

Here a > |b|, so for small r the DEC is strict on B̄_r. This makes the conformal factor u_η unnecessary. Let s be the signed distance to S_r, s > 0 in X, and let t > 0 be small. As in the proof of (I1) in A.1 replace ds by N ds, with

    N = 1−e_1e^{−1/(s+t)} for −t < s ≤ 0 (in the ball),     N = 1−e_2e^{−1/(t−s)} for 0 ≤ s < t (in X),     0 < e_2 < e_1.

* γ, P, ω on S_r do not change; H becomes H_- = H_r/N(0−) on the side of the ball and H_+ = H_r/N(0+) on the side of X. So H_- > H_+.
* By (A.1), R changes to R_γ+N^{-2}(R−R_γ)+2N^{-3}N'H, the K-terms of μ do not change, and |J̃−J| ≤ C|N−1|. In the ball all changes are O(e_1), so the DEC stays strict if e_1 is small.
  In X we have N' > 0 and 1−N = (t−s)²N' ≤ t²N', so 16π(μ−|J|) grows by at least N'(2 min H−Ct²) > 0 for 0 ≤ s < t, if t is small (depending on X). So the DEC becomes strict near ∂X.
* (I2) applies. It gives smooth DEC data that agree with (g,K) on B_{r−t} and **with X itself** at distance ≥ t from ∂X. With X^♯ as before, m(X^♯) = m(X), and the proof in the remark goes through (even with ε/2 instead of ε/4 in the definition of δ).
* Let X obey rule (b). Then every closed generalized horizon Σ of X^♯ that strictly encloses S_{r−δ} meets {|s| ≤ t}. Otherwise each component of Σ lies in the unchanged part of the shell or in X∖{s ≤ t}. The first is impossible: where |x| is maximal on it, H_Σ ≥ H_{S_{|x|}} > |tr_ΣK|. So Σ ⊂ X∖{s ≤ t} is a horizon of X that strictly encloses ∂X, against rule (b).

Proposed last sentences: "So for r < r_3(ε), after the shell has been added and the corner has been smoothed in an arbitrarily thin collar of S_r, there is a horizon around B_{r−δ}. If X obeys rule (b), every such horizon meets this collar. What is open for rule (b) is only whether this can happen."
I checked the formulas by computer algebra for a general metric and K, and the whole construction in an example with K ≠ 0 where X is a vacuum slice, so that the DEC of X is nowhere strict (d4).

## 5. What I recomputed

**Change 1.** Which bound each step uses (d1 tests them on extreme matrices):

| step | needed | source |
|---|---|---|
| γ_d ≥ (2Λ)^{-1}δ, J ≥ (2Λ)^{-1}, all d < h_0 | lower bound | 0.9/Λ ≥ 1/(2Λ) |
| J ≤ 2Λ for d ≤ 1/(4Λ) | H_d ≤ Λ, γ_0 ≤ 1.1δ | ∂_dJ = H_dJ, so J ≤ 1.1e^{1/4} < 1.42 ≤ 2Λ |
| (4.14), (4.16): \|dφ\|² in γ_φ ≤ 2Λ\|∂φ\|² | lower bound | |
| (4.14), (4.16): J(x,φ), Vol(U∩V) ≤ 2Λ\|U∩V\| | J ≤ 2Λ at heights ≤ φ | φ ≤ 1/(4Λ) |
| (4.15), (4.17) | no bound | the length in (4.17) is taken in γ_σ |
| perimeter of U_σ in the x-plane ≤ (2Λ)^{1/2}·(length in γ_σ) | lower bound | |
| (4.18) and the same argument in (c): Jacobian of the projection ≤ 1/J ≤ 2Λ | lower bound | also for d > 1/(4Λ) |

* Constraint in (a): φ_τ ≤ τ < k_j ≤ k = Λρ² ≤ 1/(4Λ) and k < h_0; ρ_j ≤ ρ ≤ 1/(2Λ) ≤ ½. Part (c) uses only the argument of (4.18).
* Constants from the two remaining hypotheses only, without the simplifications 4^j, 8^j, for Λ from 1 to 10⁶ and ρ down to 10^{-12}/(2Λ): recursion with the C_5 of the text, condition on |U_σ|, induction, and part (c) hold. C_5(3) = 1.673·10⁶, δ_1(3) = 1.363·10^{-18}, C_*(3) = 2.377·10^{20}, as stated.
* Second, independent argument: by O1 the new proposition follows from the old one as a black box, with Λ' = √e Λ, h_0' = min(h_0,1/(4Λ)) and C_*^{new}(Λ) = 4ΛC_*^{old}(√e Λ).
* d2: (4.14)–(4.18) and all quantities of part (b), j = 0..4, on an exact calibrated minimizer that touches S, in anisotropic collars with H_d = Λ, γ_d ≥ Λ^{-1}γ_0 sharp and γ_d = 1.65Λγ_0 in one direction, so that the dropped bound fails; 120 functions φ without symmetry. No violation.
* Theorem 4.1(ii): in rescaled units h_0 = C(ε,Λ)r⁴ ≥ C_*(Λ)A_0, H_d ≤ Λ, γ_d ≥ Λ^{-1}γ_0; right. Corollary 4.2(2): h(r) ≥ C(ε,Λ)r⁵ for small r and monotonicity in h; X_{r,ε} ∈ ℬ_r(3,r/4) needs only (1+d)² ≥ 1/3 and 2/(1+d) ≤ 2 < 3, up to O(r²). (β) is the exact negation of the metric conditions for X_n that obey rule (b). No leftover of the old bound in Sections 3 and 4 or in the summary files.

**Change 2.**
* (3.6), H̃ = H+4∂_νu and (3.7) recomputed by hand and tested (d5). So X_η has strict DEC, the data (γ_r,H_η,P_r,ω_r) with H_η < H_r, rate min(q,¾) > ½, μ,J ∈ L¹, and (E_η,P_η) → (E,P).
* (I1) is applied to (B̄_r,g,K): H_r > 0, DEC, U as thin as we like. (I2) is applied with (1−c)H_r > H_η and strict DEC near S_r on both sides. Right. The result is smooth, connected, complete, one-ended, with DEC, and equals (g,K) for |x| ≤ r−δ/2. So X^♯ ∈ 𝒳_{r−δ}.
* A curve from S_{r−δ} of length < δ/2 stays in {|x| < r−δ/2}. So the δ/2-neighbourhood of ∂X^♯ is a shell of geodesic spheres, and X^♯ ∈ ℬ_{r−δ}(3,δ/2) for small r if it obeys rule (b), by l. 20 with r−δ in place of r and δ/2 ≤ (r−δ)/4.
* δ/2 = C(ε/4,3)r⁵ ≥ C(ε/4,3)(r−δ)⁵, so X^♯ lies in the class of Theorem 4.1(ii) at the radius r−δ; ε/4 and Λ = 3 are admissible. If r⁴ ≤ ε/(24C(ε/4,3)), then 3δ/r ≤ ε/4 and (1−ε/4)(1−δ/r)³ ≥ (1−ε/4)² > 1−ε/2 > 1−¾ε. Right.
* r_3(ε) = min{threshold of Prop. 3.6, r_2(ε/4,3), threshold for the membership in ℬ, (ε/(24C(ε/4,3)))^{1/4}} does not depend on X.

**Summary files.** Apart from N3–N7 and README l. 29 (N1, N2) the statements agree with `solution.md`: the upper bound; rule (a); condition (A) with constants and dimensions (c is a length²; |Rm| ≤ (c²/6)r^{-6} gives R ≥ −c²r^{-6}); the case μ = |J|; the two readings of rule (b); the open case. What is said about the earlier reviews agrees with the verdicts in the reports. `status.json` is valid JSON.

## 6. Not checked

* Taken as given: Theorem 3.1, Lemma 4.3, Step 0 (apart from its independence of (h1)–(h4)), (I1), (I2). Not reviewed: Theorem 2.1, Steps 1–4 of 4.3, Section 4.4, Remarks 3 and 4, (I3)–(I7).
* The compactness argument η → 0, which is the alternative repair for N1, was not worked out.
* Prior art, citations and the search record (no network); statements of the summary files about `plan.md`, `log.md` and `scratch/`; the other 12 check scripts were not run.
* d1–d5 are numerical or computer-algebra tests of formulas and examples; they support the arguments above but do not replace them. The mollification in d4 was tested only in rotational symmetry; in general it is (I2).
