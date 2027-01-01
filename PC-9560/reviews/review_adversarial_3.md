> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Adversarial review 3: Section 4 of solution/solution.md

Date: Fri Jan  1 06:40:26 UTC 2027 (started 06:23:30 UTC; version of `solution.md` with time stamp 06:21 of the same day, 151407 bytes).
Scope: Theorem 4.1, Corollary 4.2, Lemma 4.3, Proposition 4.4, Lemma 4.5, Proposition 4.6, Remarks 1, 5, 6 of 4.6. Theorem 3.1, Theorem 2.1, (I1), (I2) were taken as given.
Scripts: `reviews/adversarial_3/` (`constants.py`, `identities.py`, `growth_attack.py`, `lemma45_radial.py`, `remark6_dec.py`; `runs/` has copies and outputs of four of the document's own check scripts). No existing file was changed.

## 1. Verdict

**I could not break the proof. No finding of grade A. One finding of grade B (a missing reference for a known error in the printed proof of a quoted theorem; the theorem survives and nothing in Section 4 changes). Four wording points (C).**

Every inequality of Steps 0–4 of Prop. 4.4, of Lemma 4.5 and of Prop. 4.6 was re-derived by hand, and the constants were recomputed. The final contradictions have room: (3g) gives y ≥ 1.234 y_* where > y_* is needed; (4g) would still work with any decay rate ≥ 0.39/ϑ in place of 1.385/ϑ. So a small slip in one constant would not matter.

"Could not break" is relative to the quoted theorems (list in Section 5), which I did not re-prove.

## 2. Findings

### F1 (B, minor). Section 4.2, Lemma 4.3(a): [E1] is quoted without the published correction of its proof

*Sentences.* "Apply [E1, Theorem 1.1] to Ω = U∩{|x| < ϱ} …" and "… apply [E1, Theorem 5.1] to π^{-1}(Ω)."

*Problem.* Lemma 4.3(a) is the only source of horizons in Section 4, so Theorem 4.1 depends on [E1] (arXiv:0805.4454) completely. The proof printed there uses the differential inequality (2) for 1/v (to get the stability inequality (3)), [E2, Lemma 2.1] (gradient estimate) and [E2, Lemma 2.3] (the limits of the graphs are graphs or cylinders). Eichmair–Metzger, arXiv:1205.4301, last remark of Appendix A "Remark on the Interior gradient estimate", say that inequality (6) of [E2] (arXiv:0711.4139) is flawed (a gradient term is missing), and that it "was carried over as (2)" in Eichmair's paper of 2010, which is [E1]; "That inequality should be replaced" by their formula for Δ̄w.
The error is relevant here, because |tr_ν K|_ε depends on the normal; for right sides that do not depend on the normal the missing term vanishes. The document knows the correction (Section 3.3 and Appendix A, "[EM] … a correction to the gradient estimate in [Ei1]"), but mentions it only for [Ei1] = [E2], not for [E1], and not in Section 4.

*Why it is harmless.* The same remark shows that the corrected inequality still implies the stability inequality (3) of [E1], and that the change in Lemmas 2.1 and 2.3 of [E2] does not affect their proofs. In the source of [E1] I found no other use of the wrong inequality. So [E1, Theorems 1.1 and 5.1] stand.

*Repair.* Add in 4.2 after the definition of [E1], [E2]:
> The differential inequality (2) in [E1] and (6) in [E2] lacks a gradient term. This is corrected in Eichmair–Metzger, arXiv:1205.4301, Appendix A (last remark): the stability inequality (3) of [E1] and Lemmas 2.1 and 2.3 of [E2], which are what the proofs of [E1, Theorems 1.1 and 5.1] use, remain true.

Earlier reports compared the statements of [E1] with the source, but I found no mention of this point there.

### F2 (C). Lemma 4.3(a), hypothesis

*Sentence.* "Let U ⊂ int X be open, U ⊃ {|x| > ϱ} for some ϱ, ∂U = Γ a closed C² surface in int X, and H_Γ ≤ |tr_ΓK| for the normal pointing into U."
*Problem.* If U lies on both sides of a component of Γ (for example U = an exterior region minus a closed surface), ∂U = Γ holds, but "the normal pointing into U" is not defined and [E1, Theorem 1.1] does not apply. All uses are fine: U = X∖E_0 lies on one side of T, and Remark 1 states the condition for (b⁺).
*Repair.* "… ∂U = Γ a closed C² surface in int X such that U lies on one side of Γ, and …".

### F3 (C). Prop. 4.4, (3c)

*Sentence.* "Let Ω be the part of Y over D_ϱ."
*Problem.* T can have further sheets above D_ϱ. The estimates of s, t, |𝒲| are for the piece below the sheet through q.
*Repair.* "Near q let T' be the graph d = u'(x), and let Ω := {(x,d) : x ∈ D_ϱ, −σ ≤ d ≤ u'(x)}."

### F4 (C). Prop. 4.4, (4f)

*Sentence.* "… and −∂_μ²g has integral ≤ 0.3·1.03s < 0.31s over (0.7,λ_1)×(μ_1,λ_1)."
*Problem.* ∂_μg can jump, so −∂_μ²g is only the density of the absolutely continuous part. The inequality is right, but the reason is not given here (it is given for s^+ in (4g)).
*Repair.* Add "(the derivative, which exists almost everywhere, of a nonincreasing function has an integral at most equal to its total decrease)".

### F5 (C). Section 4.6, Remark 5

*Sentence.* "Replace ds by N ds, where …" followed by "This does not change γ, P, ω on S_r".
*Problem.* True only if ds is replaced in K as well; if only g were changed, ω = K(ν,·) would get the factor 1/N(0±), which differs on the two sides, and (I2) could not be applied. The proof of (I1) in A.1, to which the text refers, does replace it in both.
*Repair.* "Replace ds by N ds in g and in K, where …".

## 3. My list of doubts, and how each was settled (by my own derivation, before I opened earlier reports)

| Doubt | Result |
|---|---|
| (4.1) at the outer face of the collar; minimizers leave every large ball | fine: competitors contain {d ≤ −σ_0+ϵ}; calibration by the spheres for \|x\| ≥ ϱ_∞ |
| Order of limits in Step 1: do the o(1) depend on η, λ, μ, Ω, f? | no: they are δ_σ, κ_σ²−κ², and σ²ℓ_T ≤ Cσ\|W_J\| with C from the fixed field Z_0; they are compared with s ≥ s_0, x ≥ ε_1√s_0, and c_0, s_0 do not depend on σ |
| (4.4): uniform commutator estimate | exponent 1−4/p > 0 for p > 4; terms with derivatives of the ψ_i tend to 0, because Σψ_i = 1 |
| A tangential contact of W with S_σ from inside (S_σ is not a barrier for X_σ) | excluded by [1402.0549, Thm 1.10]: M∩∂H is the boundary of the trace; uses \|cosγ\| < 1, hence λ, μ < 1 in (4c) |
| Jump of f at a boundary curve from a negative to a positive value (both prices on one curve) | impossible: two disjoint wedges with angles > π/2 in a half-space; so each curve has one type, and all m_i sheets at it have the same type |
| Mod-2 argument when Γ_0, T', 𝒲 overlap in positive area, or F_0 crosses T' | fine: identity of reduced boundaries mod null sets; the set N_σ∪(Y+Ω+F_0+F) is bounded and contains N_σ |
| (4e): does f∘ψ_τ^{-1}+h_τ really transport Γ_0+Df, with the sign −h_τ? | yes: if Γ_0 moves in the direction N_0, the swept points leave the N_0 side, so h_τ = −1 there |
| Sign of the second variation on curves of the first type (N points into {f ≥ k}) | invariant under (γ,N,φ) → (π−γ,−N,−φ); both types cost +3ℓ/sinγ |
| Closed Σ_i, one-sided Σ_i, non-orientable X | closed ones are not moved; N is the direction of 𝐦_f, so Σ_i is two-sided; χ ≤ 1 if ∂Σ_i ≠ ∅ |
| (4d) for nested or complementary discs | fine: Σ\|Δ_j\| < 1, \|S_σ\| ≥ 11.9, \|D_k\| ≤ 1.5A_0 |
| Lemma 4.5 (d): bound for ∂_nv_ε uniform in ε | fine: the constants in the estimate for log(v+ε) and the ellipticity 1 ≤ a ≤ 3 do not depend on ε; 𝒟 is fixed before ε → 0 |
| Lemma 4.5 at zeros of ∇v, at corners | the fields are Lipschitz and vanish on {∇v = 0}, so (L4) reads 0 ≤ 9ε²φ_0'² there; all terms vanish near Γ |
| Prop. 4.6: points of T∩S in (4.15); only an upper bound for H_d | U and V have the common outer normal −∂_d = −n there, flux −1, as used; a lower bound for H_d is never needed |
| Remark 5: X has only the non-strict DEC and arbitrary K near ∂X | fine: in A.1 no term with N' appears in J; the gain 2N^{-3}N'H ≥ 2N'H dominates C(1−N) ≤ Ct²N' |
| Remark 6: can a horizon hide in the folds? | no: it has to cross the axis {y' = 0, y_3 > 1}, where nothing is folded, and has H > 2/5 > \|tr K\| at the maximum of φ; r does not depend on ρ, η, n, A_* |

Afterwards I looked at the earlier reports. They had settled most of these points in the same way (`review_nosphere_part1/2`, `review_localised_*`, `review_thin_collar*`, `review_remark6`, `review_oneclass_section4`, `review_last_changes`). A keyword search found neither F1 nor F2–F5 in them (`review_last_changes` raised the point of F2 only for rule (b⁺)).

## 4. Steps checked completely and found correct

* **Lemma 4.3.** (a): hypotheses and conclusions of [E1, 1.1 and 5.1] read in the source (barrier H ≤ |tr K| not strict, disconnected boundaries allowed, uniqueness of the outermost region, hence invariance under the deck transformation); Σ ≠ ∅, Σ ⊂ int X, Σ separates. (b): parity argument.
* **Prop. 4.4, Step 0, 1:** (4.1)–(4.5), connectedness, A_σ ≤ A_0, |S_σ| and (h2) for S_σ, X_σ(ϱ_0) ⊂ {−σ ≤ d ≤ 0}∪X(ϱ_0).
* **Step 2:** semicontinuity; n = cosγ ν̄+sinγ N̄, N = sinγ ν̄−cosγ N̄, and k_g+q = H_{∂G}/sinγ (also symbolically); all signs in (4.6), (4.7). Theorem and lemma numbers in 1402.0549 (1.10, 2.8, 6.1) and the statement of 1407.4834 agree with the sources.
* **Step 3:** (4.8); convexity of G; (3c) including its independence of σ; (3d); the third term of Q (⟨Z_0,n⟩ ≥ √3/2−1/5 ≥ ½); G'' ≥ x²/Q_1 with the test parameter τ = hx'/Q_1; monotonicity in x; (4.10); (3g). Not moving the components that do not meet S_σ, and the caps, is legitimate.
* **Step 4:** (4a) (spheres, wedge angles γ_S or π−γ_S, the case without caps); (4b) both halves of (4.11): 2η_1+β_1 = 0.009132/ϑ, 4η_1+β_1 = 0.011632/ϑ; (4c); (4d); (4e); (4f) (average 30.9ϑs < 31ϑs on the μ-interval, |I_0| ≤ 10^{-4}/ϑ², q_i ≤ 6.791ϑ+3.01u_i, both cases of (∗)); (4g).
  Extremal profile allowed by (4.11) and (∗): ∫s^+ ≤ 0.1724s for ϑ = 1, where ≥ 0.2585s is required; the gap is ≥ 0.086/ϑ for all ϑ tested up to 1000 (`growth_attack.py`).
* **Lemma 4.5:** (L1)–(L4), (L3) symbolically from the jets (residual 0), boundary identities on ∂_1V and ∂_2V, the two Young inequalities, the barrier. 400 random rotationally symmetric collars (p = 4 solution in closed form, ε → 0): largest J/(8|V|/ϱ_0²) = 0.31. The hypotheses of 2601.07140, Theorems 1.1–1.3 (local; C^{1,α} boundary; Dirichlet, Neumann) are satisfied.
* **Prop. 4.6:** (4.14)–(4.18); J bounds; Fubini step and choice of τ; β_{j+1} ≤ C_5 8^{3j/2}β_j^{3/2}; induction with δ_1 ≤ C_5^{-2}8^{-6}; final choice C_* = 12Λ³/δ_1 (gives A_0 ≥ (3/2)A_0).
* **Theorem 4.1, Corollary 4.2:** units (κ = cr^{-2}, ϱ_0 = r²/c, κ_*²A_0 ≤ 17c²C_ε; h_0 = C_*C_εr⁴); A_0 ≤ C_εr⁴ from (B); order of constants (ε, c or Λ, then r; σ → 0 depends on X, but the thresholds do not); monotonicity of the classes; functions c(r), also if c(r) → 0; X_{r,ε} ∈ 𝒜_r(c(r)) and ∈ ℬ_r(3,r/4); reading for connected surfaces; (α), (β) are the exact negation.
* **Remark 1:** (b⁺) ⇒ (b), (b⁺) ⇒ (a), X_{r,ε} obeys (b⁺). **Remark 5:** choice of N, H_- > H_+, hypotheses of (I2), X^♯ ∈ ℬ_{r−δ}(3,δ/2), horizons meet the collar, last parenthesis (with A_* = ½C_{ε/4}r⁴).
* **Remark 6:** (i) G_ij formula; DEC at t = 0 from the full 4-dimensional Einstein tensor at 193 random jets with strict DEC (no violation, `remark6_dec.py`); openness in t. (ii) |df| < 1, smoothness, area of S'. (iii) 1−ρ²/2+ρ⁴/16 < (1−ρ²/8)², cap area < 3.3ρ², H > 0.498 for the level surfaces, compactness of Σ'. X' ∈ 𝒳_r, and the consequences for 𝒜_r, ℬ_r, (α), (β).
* The document's scripts `check_contact.py`, `check_cutoff.py`, `check_thin_collar.py`, `check_folded_slice.py` end without a failure (run from copies).

## 5. Not checked

* Theorem 3.1, Theorem 2.1, Appendix A except A.1 (read only as far as Remark 5 uses it).
* Proofs of the quoted theorems: [E1], [E2], 1402.0549, 1407.4834, 2601.07140, Reshetnyak, Alexandrov. For F1 I read the correction and its stated consequences, not every line of the repaired proof of [E1].
* Remarks 2–4 of 4.6 beyond a quick reading (the linearized equation and the growth κ^{-1}log κ in Remark 2 are right); statements about PC-6431, PC-11052, [B] and about 2405.03993.
* The reviewers' older numerical tests of (4.6), (4.7), (4.12) were not rerun.
