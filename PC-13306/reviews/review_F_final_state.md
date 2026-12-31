# Review F: final state of `solution/solution.md`

Reviewer: fresh context, no part in the work. Started 2026-12-31 18:28 UTC. Version 1 of this report: 18:45 UTC, written before I opened `reviews/`, `log.md`, `plan.md` or any other `scratch_rev*` folder. This is the final version (time at the end).

Text reviewed: `solution/solution.md`, 662 lines, md5 `326a802b4010621f1ef578cb084e0b4a`, sha256 `4724607671dd7ddc...`, identical to `drafts/solution_v7_given_to_F.md`. [JZ] = arXiv:2509.01687, [HSZ] = arXiv:1904.13380. Line numbers are lines of the Markdown file. My scripts and their outputs (`o_*.txt`) are in `scratch_revF/`.

## 1. Verdict

I tried to break the proofs and did not succeed. **I found no gap.**

| Statement | Result |
|---|---|
| Part (a), norm inflation | proved, given Theorem 1.6 of [JZ] as stated there |
| Part (b), non-existence | proved, without Theorem 1.6 of [JZ]. It answers the question of `task.md`: local existence fails |
| Proposition 2.1 | proved |
| Proposition 8.1 | proved |
| Corollary 8.2 (a), (b), (c) | proved; (a) again given Theorem 1.6 of [JZ] |

There is no MUST FIX item. The four objections below are MINOR. None of them concerns the correctness of a proof; the first asks for a pointer inside a proof, the other three are about status texts and one rounded number.

README.md and status.json claim nothing mathematical that is stronger than what is proved. One sentence in status.json about reproduction was not covered by the record when it was written (objection 2).

## 2. Objections

**1. MINOR (readability). Line 542, Step (B4) of Section 8.**
(B4) uses |c| ≤ UT ≤ r/4 and gives no reason. The list of smallness conditions in line 531 has only UT + 2δ^(1/2) ≤ r/2, which does not give it. The reason is in (B2), line 536: 2UT ≤ ε₀ℓ₀/4 with ε₀ = 1/32 and ℓ₀ ≤ r₁/4 = r/2, hence UT ≤ r/512.
*Repair:* write "UT ≤ r/4, by (B2)".
(Version 1 of this report called this a missing condition. That was wrong: the condition is there, only the pointer is missing.)

**2. MINOR. status.json, field "verified"; README.md, line 53 and list of commands.**
The sentence "All outputs in num/ reproduced from a clean copy of the scripts, every number identical" (18:28Z) was not covered by the record at that time:
- `num/` holds 15 outputs of `two_patches.py`; `scratch_repro/rerun_long.py` repeats 13 of them. Missing were `out_tp_a10_11_1e-4_ref05.txt` and `out_tp_a16_1m1_1e-3_ref2.txt`, and also `out_check_published_band.txt`. (`log.md`, 17:57Z, says "all 13 stored" runs; 18:10Z says "every output".) Reruns of these three appeared in `scratch_repro/` at 19:06Z, during this review and not from me; they are identical.
- Still open: the outputs of `duality_defect`, `check_explicit_datum` and `check_exponents` in `scratch_repro/` belong to older versions of the scripts and differ from those in `num/`. That the new versions were rerun is stated only in `log.md` (18:14Z).
- Still open: the README does not list the commands of the two `two_patches.py` runs named above.

I have rerun every script behind the 33 files `num/out_*.txt` from my own copy. All 33 are identical, apart from timing lines and thread counts (`scratch_revF/compare_all.py`, `scratch_revF/o_compare_all.txt`). So the sentence is true now. Nothing in `solution.md` quotes the two runs.
*Repair:* say in README line 53 that three outputs in `scratch_repro/` belong to earlier script versions (or replace them), and refer to `scratch_revF/rerun/` for a complete reproduction. Add the two commands:
`python3 two_patches.py 0.1 1 1 1e-4 0.1 8 2 0.5` and `python3 two_patches.py $A 1 -1 1e-3 0.1 4 3 2 0.1`.

**3. MINOR. status.json, field "verified".**
"The repairs made after review E are wording, two small conditions in the proof of Corollary 8.2 and numerical remarks, as listed in that report." This is incomplete. Not in report E are: item 13 of Section 6 with `num/check_published_band.py`, and in Section 7 the exact list of what (b) uses from [JZ], the sentence on (a) without Theorem 1.6, and the separate item "Constants and rates". I have read and checked all of them and have no objection to their content.
*Repair:* reword, and update the first entry of "open_issues", README line 3 and the README file table after this review.

**4. MINOR. Line 420 (Section 6, item 6) with line 381 (Section 5). Not part of the proof.**
Section 5 says that for θ₁ ≠ θ₂ the linearised flow is bounded uniformly in t and in n ≥ n₀. Item 6 gives "the threshold n₀ of Section 5" as 9.2, 59, 553. The exact thresholds are 9.238, 59.048 and 552.822, and the statement holds only above them. At n = 59 with θ = (1,1.1) one still has s² = +2.1e-4 > 0, so the linear flow grows exponentially (slowly: rate 0.003 per unit of time).
*Repair:* "the thresholds are 9.24, 59.05, 552.8, so one can take n₀ = 10, 60, 553".

## 3. The step I consider the weakest

- *Inside the proof:* the quadratic term, that is (3.13c) (lines 263-268) and part (3) of (8.8) (lines 595-602). The far part Q^far(X) is not small by itself; with slopes of order one away from the contact it can grow like δ^(2α−1/2). Only the difference Q^far(X) − Q^far(0) enters, because ∫ψ' = 0, and it tends to 0 only like δ^(2α) and δ^(1/6). I recomputed every exponent there by hand and tested the full sum numerically (Section 4.3, second and third check). It holds.
- *Outside the proof:* part (a) rests on Theorem 1.6 of a preprint that nobody here has re-proved. Part (b) does not.

## 4. What I checked, and how

### 4.1 Definition 1.5 and Theorem 1.6 (TeX source and PDF text)
- From Definition 1.5 the proof uses only: z_iᵗ ∈ PSC(ℝ²), continuity in d_F, (1.7) at every t (one-sided at the end points), and the Ḣ² bound on compact intervals. It uses neither non-crossing, nor area conservation, nor (1.9), nor uniqueness. Remark 1 after Definition 1.5 indeed imposes no condition on touches or crossings.
- The evolution equation (3.3) follows from (1.7) at each single t, including t = 0. The o(h) is not uniform in t, and uniformity is not needed.
- Orientation, the signs σ₁ = −1, σ₂ = +1, and (1.1') against (1.5): recomputed. The sign printed in (1.6) of [JZ] is indeed inconsistent with (1.5).
- (1.8) has no second alternative, so the case Tₙ ≤ 1/n in 4.1 is covered.
- Remark in Section 0: (1.11) contains 2Q, the self-distance term and the distances for λ' ∉ Σ^λ, nothing else. T₀ in (5.1) and M₀ depend only on α, |θ|, the area bound and L(z⁰). The Remark is a correct reading.
- The statement in Section 7 on the Hausdorff metric agrees with Remark 2 after Theorem 1.6.

### 4.2 By hand, line by line, twice
- *Section 3:* all constants of Lemma 3.1; Lemmas 3.2-3.6; (3.5), (3.6) with B_ik and S_i; the gap equation and (3.9); positivity near c(t) by backward characteristics; (3.12) with every power of δ; (3.13a-c); the weak limit including τ = 0 and τ₁; the signs of 𝒜, N² = −s²Id, the cosh bound, (3.17). The gap lemma does not assume that the curves stay ordered.
- *Section 4.1:* the field V, containment, (H0)-(H3), the final alternative.
- *Section 4.2:* (4.1), (4.2) for all small x_k, uniform H²-closeness over all admissible sequences, (H0)-(H3) for the sequence in the Claim. The quantifiers are right: ξ_n depends on x₁,…,x_{n−1} but not on the continuation, so there is no circularity. The last step excludes every T > 0.
- *Section 8:* (Q0)-(Q3); (8.1)-(8.9); (B1)-(B5); the four parts of (8.8); Step D; Corollary 8.2 (a), (b), (c) with all numerical constants; the second proof.
- *Section 5:* the limit factor, the nilpotent case, both conserved forms.

### 4.3 Own computations
| Check | Result | Script |
|---|---|---|
| (3.6) with B_ik, S_i and an exterior field that is not divergence-free; α = 1/6, θ = (1,0.7) | differences ≤ 2.3e-10 | `t1_36.py` |
| Limit of dI_i/dτ, from undifferentiated velocities of two arcs with bumps, against (3.12)+(3.13) | at δ = 1e-7, α = 1/6, θ = (1,1.5): −0.10597 / −1.64729, predicted −0.10587 / −1.64508. The difference decays like δ^(2α). Also α = 0.1, θ = (1,1), and θ = (1,−1) | `t3_limit.py` |
| dP/dτ for the arcs of item 8, by my own evaluation of the differentiated formula (3.12)/(8.7) | tends to 0 with exponents 0.10, 0.20, 0.33-0.35 = 2α. Agrees with the authors' values within 0.3 % at δ = 1e-7 | `t8_defect.py` |
| Full nonlinear evolution of two periodic fronts (own code, graph form, α = 1/6, θ = (1,2), δ = 1e-7, b = 0.5) | at τ = 12, t = 0.056: curvature norms divided by b are 54.844 / 38.790; linear prediction 54.842 / 38.792. At δ = 1e-3 it is 110.7 / 39.5, so nonlinear effects are visible there. Twice as many nodes: the largest deviation from the linear value at τ = 3 falls from 0.6 % to 0.06 % | `t9_front.py` |
| The same, θ = (1,1), δ = 1e-6, τ = 16 | 29.580 / 29.600; linear 29.584 / 29.601 | `t9_front.py` |
| The same, θ = (1,−1), δ = 1e-6, up to τ = 24 | no growth: 0.630 / 0.777 at τ = 24; linear 0.630 / 0.777 | `t9_front.py` |
| p − q and a against quadrature (α = 0.05, 0.1, 1/6) | at least 10 digits | `t2_strip.py` |
| 29 comparisons of powers of δ in Section 8, my own list, exact on all of (0,1/6] | none fails | `t6_exp.py` |
| Datum of Corollary 8.2(c), k = 1,…,10 | admissible. b_kΛ_k ≥ 1 from k = 8, 10, 12, 17 on, for α = 1/6, 1/10, 1/20, 1/100. Box sum 0.1071 ≤ 1/8 | `t5_datum.py` |
| Section 5: thresholds, limit factors, growth for θ₁ = θ₂, conserved forms | as stated, except objection 4 | `t7_sec5.py` |

### 4.4 Passages that no reviewer had seen
I compared `drafts/solution_v3_reviewed_by_E.md` with the current file word by word, with the escapes undone.
- *Sections 1-5:* only one inserted space in the formula for S_i and one in the formula for e_i. Both formulas are correct.
- *"How to read":* "(H0) of Section 2" is right. The list of what the second proof uses is complete.
- *Item 8:* the numbers agree with the stored output and with my own evaluation. The sentence on quadrature errors is right: at δ = 1e-8 the authors' values are off by at most 13 %, 9 % and 3 % for α = 0.05, 0.1, 1/6 (text: up to about 20, 10, 5 %).
- *Items 10-12:* agree with the stored outputs and with reports D and E.
- *Item 13:* confirmed with my own code and with [HSZ], pp. 24-25. Limits 0.6392323 (printed 0.63923), 0.7112846 (printed 0.71129; their formula (4.5) has the root 0.7112846) and 0.5175595 (printed 0.51756); for α = 1/6 I get 0.680955.
- *Paragraph on the reviewers' codes:* agrees with reports A-E.
- *Section 7:* correct, including the new sentence on (a) without Theorem 1.6.
- *The two new conditions in the proof of Corollary 8.2:* correct. δ_k^(2/3) ≤ x_k/4 ≤ r₀/32 < r₀/4 follows from (4.2) and x_k ≤ r₀/8.
- *Rendering:* no `_`, `*` or `|` of a formula is lost, and there are no false links (`render.py`).

### 4.5 README.md and status.json
- "Since then [16:37Z] Sections 1-4 have received only two pointer sentences": confirmed by comparison with `drafts/solution_v2_before_section8.md` (besides the Markdown escapes and the two inserted spaces). The small clarifications made between review C and that version are correct too, including the remark on 1/4 ≤ α < 1/2 in line 268.
- The fourth search lists 146 distinct papers, 13 of them marked: confirmed in `src/search/`.
- Titles and authors of the ten papers, the quotations from 2509.01687, 2611.31923 and 2612.35286, and the two Physics Commons entries: agree with the downloaded files. My search for contact words in the ten full texts found no result on same-sign exterior contacts; [JZ] has the heuristic and excludes the case.
- Reproduction: all 33 outputs in `num/` rerun from my own copy, all identical (see objection 2). `solution/code/` equals `num/`.
- Section 6, all items: the numbers in the text agree with the stored outputs, except the rounding in objection 4.

## 5. What changed after I read the reviews, the log and the plan
- The verdict did not change.
- Objections 2 and 3 are new. They come from comparing `log.md` with `scratch_repro/` and with report E.
- I added my own evaluation of item 8, because report E mentions quadrature errors there.
- Not caused by the reviews, but by my second pass through the text: objection 1 became weaker (see there), and objection 4 is new.

## 6. What I did not check
- The proof of Theorem 1.6 of [JZ], and the proofs of Proposition 4.7, Lemma 5.1 and Proposition 5.2 there, which the Remark in Section 0 quotes.
- Novelty beyond the downloaded files. I made no new search.
- The size of C_*, ε_* and of the j in Proposition 2.1. The text says that they are not computed.
- The reviewers' own scripts. I compared what the text says about them with their reports only.
- Wall times, and statements in `log.md` about what was read or re-derived and when.

Finished: Thu Dec 31 19:17:24 UTC 2026. I changed no file except this report and files in `scratch_revF/`.
