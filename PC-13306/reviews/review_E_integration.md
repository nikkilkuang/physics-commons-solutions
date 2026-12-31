# Review E: integration of Section 8, new explicit datum in Corollary 8.2(c)

Reviewed file: `drafts/solution_v3_reviewed_by_E.md`, sha256 `25e9c1cb64bedf7fcec892f5804091940a5c857e705113bdc8a3f070d70f6426` (same value at the start, 17:39 UTC, and at the end, 18:09 UTC, 2026-12-31, `date -u`).
Also reviewed: `drafts/README_candidate.md` (sha256 `c7c56831...`), `drafts/status_candidate.json` (`440c933e...`), both unchanged during the review.
Scripts: `scratch_revE/`. Order of work: Corollary 8.2(c) from the text alone, then the diffs, then `reviews/review_D_error_control.md`.

## (i) Verdict

Corollary 8.2(c) is proved as stated, with one datum for all α ∈ (0,1/6] and all θ₁θ₂ > 0. I found no error in the proof of Proposition 8.1 or in the changed passages of Section 8 (two small omissions: objections 7 and 8).
The candidate may replace the delivered text once objections 1–4 are repaired. They concern evidence, provenance and files; no objection touches the truth of a statement or the validity of a proof.

## (ii) Objections

### Must fix (all outside the proofs)

**1. Section 6, item 10 ("An independent code of reviewer D") and last paragraph ("The four reviewers wrote independent codes: ... D for ... item 10").**
D's code for item 10 is not independent in its main part. The docstring of `scratch_revD/nonlinear_pairing.py` says: "The nonlinear solver is adapted from num/two_patches.py (same discretisation); everything concerning psi is my own." Node map, quadrature corrections and filter are those of the authors.
*Repair, item 10:* "A code of reviewer D with its own dual function and pairing (the contour-dynamics solver is adapted from `num/two_patches.py`) gives ...". *Last paragraph:* "Reviewers A–D wrote their own codes: ..., D for (8.4), for (8.7) as an exact identity at finite δ (agreement to 1e-10), for item 8, and for the dual function and the pairing in item 10 (not for the solver)". ("Four reviewers" is also out of date once this report is counted.)
The other claims of independence that I checked are correct, judging by headers and imports of the scripts (D: `check_stepA.py`, `check_87.py`, `defect_clean.py`; A: `nonlinear_own.py`; C: `c5_fronts.py`).

**2. `status_candidate.json`, field "verified": "the only edit to solution.md since review C is one sentence in Section 6 about who computed what".**
This was true for the delivered file. It is false for the candidate, which adds Section 8, two paragraphs in Section 0, items 8–12 and changes in Sections 2, 4.2, 6 and 7. "After the last review" in the same sentence is also out of date.
*Repair:* "After review C the proof in Sections 1–4 was re-derived once more (16:33–16:37Z), no error found; since then Sections 1–4 have received only two pointer sentences (end of Section 2, end of 4.2)." The diff of the delivered file against the candidate confirms the two sentences. For the step from review C to the delivered file I rely on `log.md`, because the version confirmed by C (`92e7b071...`) is not stored.

**3. Copies in `solution/code/` are missing (D's objection 7, still open).**
Section 6 of the candidate says that the scripts and outputs have "a copy next to this file in `solution/code/`", and the README says the same. 15 files of `num/` are not there: `check_explicit_datum.py`, `check_exponents.py`, `dual_function.py`, `duality_defect.py`, `lambda_finite_gap.py`, `pairing_nonlinear.py`, and `out_check_explicit_datum.txt`, `out_check_exponents.txt`, `out_dual_function.txt`, `out_duality_defect.txt`, `out_lambda_finite_gap.txt`, `out_pairing_a.txt` to `out_pairing_d.txt`.
*Repair:* copy them in the same step that replaces `solution.md`.

**4. Replacement step for `status.json`.**
I ran both apply scripts on copies. `apply_section8.py` reproduces the candidate byte for byte. `apply_section8_readme.py --write`, applied to the present `status.json` (17:39Z), leaves the open issue "In progress: a second proof ... Not part of the claim yet" in the file. That contradicts the new headline.
*Repair:* delete that entry. (The same script, edited at 17:49, adds two command lines to the README that are not in the candidate I was given. I compared them with `out_tp_a16_1m1_1e-3.txt` and `out_tp_a10_11_1e-4.txt`; they are correct.)

### Minor

**5. Section 6, item 10: "The deviations come from the rotation of the pair in physical time".** This is at most part of the explanation, and the next sentence speaks against it: in coordinates along the tangent the deviation is still 1.138 (δ = 1e-4, τ = 8), and for δ = 1e-5 and 1e-6 it is larger than in the fixed frame in 7 of 8 entries.
In a linear strip model, the extra drift β′(t)δ^(2α) caused by the rotation gives only 18–39 % of the tangent-frame values at δ = 1e-5 and 1e-6. If one adds the finite-gap error of Λ₂ and the stretching along the contact, which closes the gap (stored minimal gap 0.82δ at δ = 1e-4, τ = 8), the model gives 81–92 % (`e3_rotation.py`, `e5_strain.py`).
*Repair:* "The deviations are effects of the motion of the pair in physical time, mainly its rotation and the stretching along the contact, which closes the gap: at δ = 1e-4, τ = 8 (t = 0.37) the tangent at c(t) has turned by 0.86 rad and the minimal gap is 0.82δ."

**6. Section 6, item 8, two numbers.**
- "at −0.056 / −0.083": the second value is −0.083544 (stored: −0.0835), so it rounds to −0.084.
- The values at δ = 1e-8 are not converged to two digits. With 14, 16, 20 inner nodes I get −4.58, −4.06, −3.74e-4 for α = 0.05, θ = (1,1). The changes are up to about 20 % for α = 0.05, 10 % for α = 0.1 and 5 % for α = 1/6 (`e6_noise.py`; D had reported this effect for the old version). *Repair:* say so, or quote δ = 1e-7, where the values are stable to 1 %: 0.5–1.3e-3, 2.9–7.0e-4, 0.9–2.1e-4.

**7. "How to read" (Section 0) and the list at the start of Section 8.** The list of what the second proof uses omits hypothesis (H0), which (Q0) refers to and which is stated in Section 2. *Repair:* add "hypothesis (H0) of Section 2". Apart from this the list is accurate, and each proof is complete, with Theorem 1.6 of [JZ] used in part (a) of both.

**8. Proof of Corollary 8.2(a), (b).** The new condition δ^(2/3) ≤ r₀ in (Q) is not checked where Proposition 8.1 is applied. *Repair:* in (a) "δ^(2/3) ≤ r₀/2 for small δ"; in (b) "δ_k^(2/3) ≤ x_k/4 ≤ r₀/32 ≤ r₀/4 by (4.2)".

**9. Section 6, item 12, and README: "all comparisons of powers of δ used in Section 8".** The script does not contain δ^(α/2)log(1/δ) ≤ δ^(α/3) and δ^(1/4) ≤ δ^(α/3) (first claim of (8.5)), δ^(1/6) ≤ δ^α and δ^(2α) ≤ δ^α (end of C(3)), α < 1/4 in the far integral of C(3), 3/2 ≥ 5/4 in (Q2) and 3/4 ≥ 2/3 in (Q3) for part (b). All are true. *Repair:* "all comparisons ... except a few obvious ones", or add them.

**10. Section 6, item 11: "the hypotheses of Corollary 8.2(c)".** Part (c) has no hypotheses; meant are those of 8.2(b) for the datum of (c). The script tests admissibility and (Q2), prints the ratios for (Q1) and (Q3), and does not test (Q0), although its output line reads "admissible and (Q): True". *Repair:* "admissibility and (Q1)–(Q3) for the datum of Corollary 8.2(c)".

**11. README, Limitations: "for α = 1/6 the condition of Corollary 8.2(b) first holds at x₈".** This is true for ε₂ = 1/4 only; for ε₂ < 0.096 it fails at k = 8. *Repair:* add "(ε₂ = 1/4)", as in Section 7 of the solution.

**12. README, Method: the pairing "would have to be large at time 0 and small at the final time".** Proved is |P(0)| ≥ 4c₂M − (small) and |P(τ₁)| ≤ 2c₂M. *Repair:* "although it would have to drop to about half its size or less".

**13. `status_candidate.json`, wording about reviews D and E.** "passed reviews A, B, C, D and E" and "the repaired and integrated text ... checked by a fifth, E" can be read as if every reviewer had checked everything. *Repair:* "Sections 1–4 passed reviews A, B, C; Section 8 passed review D (first version) and review E (new datum, changed passages, integration; Sections 1–4 not re-refereed)".

**14. Section 7, first paragraph.** "There are two proofs: ..." stands between the sentences on part (b) and part (a) and reads as if it concerned (b) only. Move it to the end of the paragraph.

## (iii) Re-derived and confirmed

**Corollary 8.2(c), from scratch**
- *Normal form.* f₁⁰ = −(1−√(1−x²)), f₂⁰ = 1−√(1−x²), Ω₁ below, Ω₂ above. The slope at x = 1/17 is 1/√288 = 0.0589 ≤ 1/16, so r₀ = 1/34 is allowed.
- *Gap.* g = 2x²/(1+√(1−x²)), hence x² ≤ g ≤ 2x². With s = √(1−x²), g ≤ x²(1+x²) is equivalent to s(1−s)(2+s) ≥ 0. Both hold on |x| ≤ 1.
- *Admissibility.* 2^(-16) ≤ 1/272; x_k² ≤ x_k/4; δ_k^(2/3) ≤ 2x_k^(4/3) ≤ x_k/4 for x_k ≤ 2^(-9); (1−2x_k^(1/3))² ≥ 0.903 ≥ (2/3)(1+x_k²).
- *Section 4.2 without the first perturbation.* ε₁ enters only through g^♯ ≥ ε₁x² (positivity of the gap, (Q1)) and through a term in the box bound of (Q0) that is now absent. (4.1) holds because g = O(x²).
- *(Q0)–(Q3) at x_k.* Box: 12/128 + 1/181 + 1/128 = 0.107 ≤ 1/8. (Q1): x_k² ≤ δ_k. (Q2): 2/3 − 1/8 > 1/2. (Q3): {|x−x_k| ≤ δ_k^(3/4)} ⊂ (0,2x_k) meets no other bump. A₀ and r₀/4 = 1/136 do not depend on k.
- *Scales.* ω_k ≤ Cx_k^(1/2), so ω_k^(-1/4) ≥ cx_k^(-1/8), which exceeds δ_k^(-α²/10) ≤ x_k^(-1/180) for large k. b_kΛ_k ≥ ½ε₂2^(2^(k+3)α²/5−k) → ∞ for every α > 0. In my computation b_kΛ_k ≥ 1 holds from k = 8, 10, 12, 17 on for α = 1/6, 1/10, 1/20, 1/100 (ε₂ = 1/4).
- *The pair.* The bumps lie in (0,2^(-15)), have disjoint supports not containing 0, and Σβ_k ∈ H². The gap is positive for 0 < |x| ≤ r₀/2 and 0 at x = 0, so the interiors are disjoint and the curves touch. The H²-distance is ≤ C(φ)ε₂. The dependence of ε₂ on φ alone is correct (for the touching pair and non-existence every ε₂ ≤ 1/4 works).
- *Uniformity.* ε_*, C_* depend on α, θ, φ, r₀, A₀ only, so for fixed α, θ they are the same for all k. α and θ enter only through the index from which Proposition 8.1 applies. The datum depends on neither.
- *Logic of (b).* Intervals of length C_*δ_k^(2α) log Λ_k → 0, bounds Λ_k → ∞; a solution on [0,T) has bounded Ḣ² norm on [0,T/2] by Definition 1.5. Correct.
- Multiprecision check of all these conditions for k ≤ 10, written before I opened the authors' script (`e1_datum.py`).
- *Test in the geometry of (c)* (`e8_touching_dP.py`, own code): two touching unit circles, bump at x_k, base point x_k, δ = g(x_k). dP/dτ at τ = 0 is computed from the full contour velocity of both circles. It tends to 0 with local exponents decreasing to 0.38 (α = 1/6) and 0.23 (α = 0.1) at δ = 1e-7 (2α = 0.333, 0.2), for θ = (1,1), (1,2), (2,1), (−1,−3). With the wrong sign of λ₂^∞ it is 0.43, with 𝒜 instead of 𝒜^⊤ 0.0135, against 5.6e-4 (δ = 1e-6, θ = (1,2)).

**Section 8 against the version refereed by D**
- I checked every changed line. The changes are correct; the only inaccuracies are the incomplete list (objection 7 above) and the new condition that is not verified (objection 8 above). They answer D's objections 1–6 and 8. Of D's objection 7 the text part is done, the copies are not (objection 3 above). No dangling reference, no leftover notation.
- Since (c) rests on it, I also went through Section 8.2 line by line: (8.1)–(8.9), (B1)–(B5), all four parts of (8.8), Step D, and the derivation of (3.6), (3.12) and (8.7) with their signs. No error found.
- All comparisons of exponents, including those missing in the script, hold on the whole interval (0,1/6], not only at 600 points (exact, `e7_exponents.py`).

**Numbers in Section 6, items 8–12**
- I compared every number with the stored outputs, mostly by script (`e2_numbers.py`). The only wrong digit is in objection 6. The numbers quoted from D agree with review D.
- From copies I reran `duality_defect.py`, `dual_function.py`, `check_explicit_datum.py`, `check_exponents.py` and all four `pairing_nonlinear.py` runs: all printed values identical to the stored ones.
- D's slope coefficients (0.0298, 0.0435): I get 0.0298, 0.0436. D's two runs at δ = 1e-6, repeated from a copy, agree with the quoted ranges.

**Insertions in Sections 0, 2, 4.2, 7; README; status.** No contradiction with the old text and no overclaim about what is proved, apart from the objections above. The description of the rate as very weak is accurate.

## (iv) Not checked

- Sections 1–4 as a whole, and the proof of Theorem 1.6 and of (1.8) in [JZ].
- Items 1–7 of Section 6, Section 5, novelty, references, `plan.md` and `log.md` (read only for the history of edits).
- The size of C_* and ε_*. No computation reaches the scales where Proposition 8.1 applies; the numerical tests check signs, limits and rates only.
- D's scripts other than `nonlinear_pairing.py` were read in part, not rerun.
- The linear model in objection 5 is a plausibility check, not a proof; its stretching rate was read off from the stored minimal gaps.

Rule slip: one run (`e8_touching_dP.py`, 65 s) used more than 8 threads for part of the time, because I had not capped the BLAS threads.
