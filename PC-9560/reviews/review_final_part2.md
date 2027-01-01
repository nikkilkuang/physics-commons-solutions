> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Final review, part 2: Section 4 (lower bound for rule (b), classes A and B)

**Verdict: correct after minor changes.**
(A) errors that affect a stated result: none found. (B) gaps in a proof: none found. (C) presentation: five points (C1–C5), the most
important being that `status.json` states class B without the bound on ∇Rm. (D) six remarks.

Object: `solution/solution.md`, Section 4 (4.1–4.6), version of 2026-12-31 00:27 UTC; `README.md` and `status.json` (00:28/00:29 UTC) as far as
they summarise rule (b). Started 00:29 UTC, first version of this report 00:42 UTC (its header says 00:43; the file time is 00:41:56), final version 01:09 UTC (from `date -u`). The earlier reports in `reviews/` were
read only after the findings and the verdict had been written down (01:07 UTC); they led to no change except the note on the origin of (C1) and the comparison below. Scripts: `reviews/final_checks_2/`.

## Findings

### (A) none

### (B) none

### (C) presentation

**(C1) Section 4.3, Step 2, the parenthesis after (4.7)**: "(in the cited paper N points into the set, so A has the opposite sign there)". The conclusion is wrong.
In arXiv:1710.08067 (Section 2, notation) N points into E *and* A(X_1,X_2) = ⟨∇_{X_1}X_2,N⟩ = −⟨∇_{X_1}N,X_2⟩. Both signs differ from the text (N out of Ω, A(X,X) = ⟨∇_XN,X⟩), so A is the *same* tensor, and
q = II(ν̄,ν̄)/sinγ + cotγ A(n,n) is literally the formula of the paper. The formula used in the text is right (rederived by hand; confirmed numerically by r6, part (iii)); a reader who believes the parenthesis would put a wrong sign in front of cotγ A(n,n).
*Repair:* "(in the cited paper N points into the set and A(X,X) = ⟨∇_XX,N⟩, so A is the same tensor as here)".
(Origin, seen afterwards: remark C1 of `review_localised_lemma.md` is right; it warns against combining the paper's *definition* of A with the N of this text. The parenthesis shortens this incorrectly.)

**(C2) `README.md`, paragraph "Open"**: "exteriors that leave every class B (no collar of width ~ r^3, or curvature >> r^-6 in it)". The third way to leave class B is missing: |∇Rm| >> r^-9 in the collar (it is in (α) of Section 4.1).
As it stands, the open case is described as smaller than it is. *Repair:* "(no collar of width ~ r^3, or in it curvature >> r^-6 or its first derivative >> r^-9)".

**(C3) `status.json`, headline.** (i) Class B is described by "metric curvature <= Lambda r^-6 in a collar of width r^3/Lambda" only. The theorem also assumes |∇Rm| ≤ Λ r^-9, and the proof uses it (bound of ∇A_0 by the Codazzi equation, and of ∂_xγ_d, in the proof of (4.13)). So this is an overclaim. The theorem is stated correctly in `solution.md` and in the result list of `README.md`; therefore (C) and not (A), but it should be corrected before anything is made public.
(ii) Class A is described with "c(r) -> 0"; the statement that the limit over the class *equals* √(μ²−|J|²) needs also r^-3 c(r) → ∞ (Corollary 4.2(2)), otherwise the exteriors of Theorem 2.1 need not belong to the class. `README.md` has the word "slowly"; `status.json` and `solution/novelty.md` (item 2) do not.
*Repair:* "(B: |D^j Rm| <= Lambda r^(-6-3j), j = 0,1, in a normal collar …)" and "c(r) -> 0 with r^-3 c(r) -> infinity".

**(C4) `README.md` (class A: "no condition on the topology"; class B: "any topology") and `status.json` ("all maximal exteriors of any topology").** This is true in the reading of rule (b) fixed in Section 0, where the forbidden closed surface may be disconnected. If the surface has to be connected, the theorem
needs H_1(X;Z_2) = 0 (Sections 0, 4.1, Lemma 4.3(c)); `task.md` leaves both readings possible. Section 4.1 says this clearly, the public summary does not mention it at all.
*Repair:* one sentence: "Closed surfaces are not assumed connected; if rule (b) is read for connected surfaces only, H_1(X;Z_2) = 0 has to be added to both classes."

**(C5) Symbols with two meanings.** c_ε is 4π∫ζ_ε s² ds in Section 2 and (1360 C_ε)^{-1/2} in Theorem 4.1; E_ε is an energy in Theorem 2.1 and a region in the proof of Lemma 4.3(b); V is 4π/3 (Section 0, also in Theorem 4.1 and in the first lines of 4.5), a component of W in 4.3 and a region in the proof of Claim 1 in 4.5.
No formula becomes wrong, but c_ε is part of the statement of the main theorem. *Repair:* rename at least the c_ε of Theorem 4.1 (for example c_*(ε)); a half sentence is enough for the others.

### (D) remarks

* (D1) 4.6, Remark 3: Theorem 4.1 is stated for ε ∈ (0,1/4), so ε = 1/k is allowed for k ≥ 5 only. For k ≤ 4 use ε = 1/5 (or start with k = 5).
* (D2) 4.6, Remark 2: "E∩G has boundary area O(r⁶)": G is not defined here; it is the region G_n bounded by the surface Γ_n of Theorem 3.1 in 4.5.
* (D3) 4.6, Remark 5. The argument is correct as far as it goes, it is clearly marked as evidence, and nothing depends on it. Three clarifications would help. (i) K_in contains a filling of ∂X, so the spacetime has to contain a fill-in of ∂X, not only the development of X; this is a real restriction. (ii) Lemma 4.3(a) needs E bounded;
  this holds if X together with such a filling is a Cauchy surface (then J^±(K_in)∩X is compact). (iii) The last conclusion "an exterior that obeys rule (b) and has a mass below the bound of Theorem 4.1 cannot have a development of this kind" does not use the mass: *no* exterior that obeys rule (b) has such a development. The small mass
  only makes the existence of the neck T̂ plausible (Theorem 3.1(B)). It would be clearer to say this.
* (D4) 4.6, Remark 4: the wording is fair, and the example is right (own check r5). One could add that [E1], in its introduction, quotes the same nonexistence statement as established (its reference [K09]). It is cited only there and in the bibliography, so nothing that Section 4 takes from [E1] depends on it.
* (D5) 4.3, (4a): the case without caps (𝒞 = ∅) is not mentioned. It needs no separate treatment (then D^♭ = ∅ because |D^♭| ≤ (38/37)s, so Γ_0 = ∅ and (4.11) with f = 0 is already the contradiction), but half a sentence would spare the reader the question.
* (D6) `solution/checks/gah_minkowski.py`, which README lists as a check, writes `gah_profile.npz` into `solution/checks/`; so running the checks changes a file of the repository (with the same content).

## What was checked, and how

### By hand (every step rederived; result: correct)

* **4.1:** R ≥ −(2/3)(tr K)² from the DEC; monotonicity of both classes; Corollary 4.2 (membership of the exteriors of Theorem 2.1, scaling |∇^jRm| ≤ C r^{-j}); "What is not covered" is exactly what remains of a sequence that violates the bound: (α) for every Λ, (β) with c = c_ε.
* **Logical chain.** Theorem 3.1(B) gives A_0 ≤ C_ε r⁴; (h1)–(h4) of Proposition 4.4 hold with ϱ_0 = r²/c_ε, κ = c_ε r^{-2}; the hull is then a closed minimal surface in int X; Lemma 4.3(a) with U = X∖E_0 gives the forbidden surface. 4.5 uses Theorem 3.1(B), Lemma 4.3(b) with K' = K+ψg, and rule (b) once. Every hypothesis is verified where a statement is applied.
* **Order of the choices.** Step 3: q, ϱ, c_0, s_0 are fixed before σ → 0; η and Ω come next, then δ' → 0. Step 4: "small σ" is uniform in η, Ω because s ≥ s_0; μ is chosen (Fubini, Markov) before λ. 4.5: ϱ_1(Λ), then R(ε,Λ), then n. No circularity.
* **Lemma 4.3:** hypotheses of [E1, Theorems 1.1, 5.1] (H ≤ |tr K| allowed at ∂_2Ω, C² boundary, no connectedness), no contact with ∂X in (b), calibration for the regularized regions, submodularity, limit ε → 0, orientation double cover (uniqueness of the outermost region, second application of Theorem 1.1), parity argument in (c).
* **4.3, Steps 0–2:** (4.1), 0 ≤ H_T ≤ C_1, (4.2), connectedness, (4.3), (4.4) (commutator estimate, needs p > 4), (4.5), semicontinuity; no tangential contact of W with S_σ (since |cosγ| < 1); (4.6), (4.7) with all signs.
* **Lemma 4.5:** (L1)–(L4), boundary terms, zeros of ∇v, corners, part (d) (constants 27/8 and 4/3, Morrey, barrier e^{αz}).
* **Step 3, (3a)–(3g)**, and **Step 4, (4a)–(4g):** Γ^♭ consists of embedded 2-spheres (two-sided also in non-orientable X), Γ_0, F_0 and its trace; the set identity Γ_0+∂F+Γ^# = S_σ+∂(Y+Ω+F_0+F) and the lower bound in (4.11); structure of minimizers with both types of curves (nested traces and Hopf's lemma for equal types, wedge argument with γ, γ_- > π/2 for different types); (4d); h_τ and its sign; both inequalities (4.12); choice of μ; (∗); final numbers.
* **4.5:** units, (4.13), (4.14), Claims 1 and 2, projection argument (factor 2).
* **4.6:** Remarks 1–5; for Remark 5 the signs H + tr K ≤ 0 on ∂J^+, H − tr K ≤ 0 on ∂J^-, and the creases.

### By own scripts (`reviews/final_checks_2/`, written from the text; each about a minute or less)

| script | what | result |
|---|---|---|
| `r1_constants.py` | all constants of Steps 3, 4 and of 4.1, 4.4 in interval arithmetic | all hold; (4g): upper bound ≤ 0.182 s (sharp 0.1805 s), lower bound ≥ 0.2244 s; c_ε = 2.88·10⁻¹⁴/m_* for ε = 0.1, J = 0 |
| `r2_parity.py` | the two mod-2 identities of (4b) and P_{1,1}(f) ≥ \|Γ_0+∂F\| on 4000 random cubical complexes | hold always (random f are far from equality in the inequality) |
| `r3_contact_family.py` | explicit family with R = 0, flat S, H_S > 0: when does the least-area enclosure touch S? | first contact at H_S√A_0 = 24.06; Prop. 4.4 only speaks about values < 9.5·10⁻⁵: consistent (tests the statement, not the proof) |
| `r4_graph_formula.py` | formula for W·H[v] before (4.14), three random metrics | agrees to more than 20 digits |
| `r5_gah_example.py` | Remark 4 with own w and χ: h null, H = \|tr_SK\| ≥ 0, change of sign of tr_SK, smooth join, acausality on 281 profile points | confirmed; max \|Δt\|/\|Δx\| = 0.957 (the bottom cap only in the last test, otherwise by symmetry) |
| `r6_priced_domes.py` | minimal discs with free boundary and price λ in the family of r3 (curves of the first type only): Young's law, (4.12), (4.7) with φ = 1 | first variation to 1.3·10⁻⁶; (4.12) holds on all 420 discs with 0.02 < λ < 0.98, all on the branch on which \|D\| decreases with λ (quotient of the two sides between 1.08 and 2.0); second derivative of P agrees with (4.7) to 1.4·10⁻⁵ on 21 discs |

### Authors' scripts for Section 4

Run, all exit 0, each well under a minute: `check_contact`, `check_second_variation`, `check_cutoff`, `check_null_cone_sign`, `gah_symbolic`, `gah_minkowski`, `gah_slice_check`. All files named in Section 4 exist.

### Quotations compared with the sources on disk

arXiv:0805.4454 (Definition 1.1, Theorems 1.1, 5.1), 0711.4139 (Theorem A.1, Remark A.3), 1402.0549 (Theorem 1.10, Lemmas 2.8, 6.1), 1407.4834 (Theorem 1.5), 1710.08067 (second variation formula; see (C1)), 0910.5042 (theorem with E > |P|, consequence for Minkowski space, inequality (6), boundary condition), 2405.03993, PC-9558, PC-6431:
numbers, content and descriptions correct except for (C1). arXiv:2601.07140 was not on disk; fetched from arXiv (two requests, `final_checks_2/arxiv_2601.07140/`): Theorems 1.1–1.3 are local interior/Dirichlet/Neumann C^{1,β} estimates, and their structure condition holds for 𝑎(t) = ε²+t², as stated.

## Comparison with the earlier reports (read after the findings above were fixed)

`review_lower_b_i.md`, `review_lower_b_ii.md`, `review_fixes_section4.md`, `review_localised_contact.md`, `review_localised_lemma.md`, `review_nosphere_part1.md`, `review_nosphere_part2.md`: no contradiction to my results. Wherever they rederive the same step ((4.7), (4.11), (4.12), (∗), (4.14), Claims 1 and 2) they get the same signs and constants.
Their request to mention ∇Rm in the description of the uncovered case was carried out in Section 4.1, but not in `README.md` (this is (C2)). Surfaces with boundary curves of both types, which my scripts do not contain, were tested there (c2, c6, c7, c10); I read the description, I did not rerun the scripts.

## Not checked

* Proofs of Section 3 and Appendix A (other reviewer), the scripts for Sections 1–3, statements of README about the history of the reviews.
* The scripts of earlier reviewers were not rerun; in particular the numerical global slice (c3, c5) of Remark 4 was not repeated.
* The published version of Khuri's note (title and volume agree with the bibliography of [E1]) and the search for an erratum.
* Surfaces with boundary curves of *both* types were checked by hand only; r6 has only the first type.
* The proofs of the quoted theorems (existence, regularity) were not re-derived.

## Files touched

Written by me: this report and `reviews/final_checks_2/`. One other file was changed by my running an authors' script: `gah_minkowski.py` (about 00:37 UTC) rewrote `solution/checks/gah_profile.npz`; it was rewritten again at 00:40:25 by another process. Its content is identical (maximal difference 0) to the older copy `scratch/gah/profile.npz`.
